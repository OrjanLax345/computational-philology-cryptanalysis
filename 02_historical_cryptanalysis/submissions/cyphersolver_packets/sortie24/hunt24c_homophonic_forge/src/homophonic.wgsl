// Hunt 24C — Kernel 1: homophonic.wgsl (Flagship Early-Modern 1500-1899 GPU Homophonic Solver!)
//
// Features:
//   - S <= 128 unique symbols, N <= 4,096 tokens (streamed via L0/L1/L2 cache!)
//   - 24-letter (I=J, U=V folded) OR 26-letter alphabet (uses alpha_len / allowed mask)
//   - Auto-NULL slot (26) with soft null-fraction penalty (w_null_pen)
//   - Hard-locked masked rare-codeword slot (27, skips cleanly without polluting frequencies)
//   - Optional soft monotonic ordered-key bonus (w_mono) for 1-part alphabetical nomenclators
//   - 3 smart moves: (1) single-sym reassign, (2) 2-sym swap, (3) swap ALL homophones of 2 letters!
//   - Parallel Tempering ladder (cid % num_replicas)
//
// Total LDS (WG_SIZE = 32, RDNA 1 wave32):
//   wg_map: 32 * 32 u32 = 4,096 B (128 packed u8 symbol -> letter/NULL/MASK per thread)
//   TOTAL = 4,096 B (4.0 KB -> MAXIMUM RDNA 1 occupancy!)

const WG_SIZE: u32 = 32u;
const MAP_STRIDE: u32 = 32u; // 32 * 4 = 128 bytes (S <= 128)
const CH_NULL: u32 = 26u;
const CH_MASK: u32 = 27u;

struct HomParams {
    n_tok: u32,
    n_sym: u32,
    is_24: u32,          // 1 = fold J(9)->I(8), V(21)->U(20) (24-letter early-modern alphabet)
    allow_null: u32,     // 1 = allow assigning active symbols to CH_NULL (26)
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    num_chains: u32,
    seed: u32,
    num_replicas: u32,
    do_init: u32,
    do_polish: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
    w_mono: f32,         // soft monotonic bonus per ordered adjacent active symbol pair
    w_null_pen: f32,     // penalty per null token fraction above max_null_frac
    max_null_frac: f32,  // free null fraction allowance (e.g. 0.05..0.12)
    w_div: f32,          // unigram KL-divergence penalty weight (w_kl in log10 units!)
};

struct HomState {
    best_score: f32,
    cur_score: f32,
    best_tg: f32,
    rng: u32,
    best_map: array<u32, 32>,
    cur_map: array<u32, 32>,
};

@group(0) @binding(0) var<uniform> params: HomParams;
@group(0) @binding(1) var<storage, read> tokens: array<u32>;       // N <= 4096 (0..S-1; 255 = slot break)
@group(0) @binding(2) var<storage, read> tg_i8_packed: array<u32>; // 17,576 B packed u32 (L0/L1/L2 cached!)
@group(0) @binding(3) var<storage, read> sym_fixed: array<u32>;    // S entries: 0=free, 1=masked rare codeword, 100..126=pinned letter/NULL
@group(0) @binding(4) var<storage, read_write> chains: array<HomState>;
@group(0) @binding(5) var<storage, read> uni_p: array<f32>;        // 26 language unigram probabilities (sum=1)

var<workgroup> wg_map: array<u32, 1024>; // 32 threads * 32 u32

fn rng_next(s: ptr<function, u32>) -> u32 {
    let old = *s; *s = old * 747796405u + 2891336453u;
    let w = ((old >> ((old >> 28u) + 4u)) ^ old) * 277803737u;
    return (w >> 22u) ^ w;
}
fn rng_f32(s: ptr<function, u32>) -> f32 { return f32(rng_next(s) >> 8u) * (1.0 / 16777216.0); }
fn tg_i8(idx: u32) -> i32 {
    let w = tg_i8_packed[idx >> 2u];
    return bitcast<i32>(w << ((3u - (idx & 3u)) * 8u)) >> 24u;
}

fn get_map(mb: u32, s: u32) -> u32 {
    return (wg_map[mb + (s >> 2u)] >> ((s & 3u) * 8u)) & 0xffu;
}
fn set_map(mb: u32, s: u32, v: u32) {
    let wi = mb + (s >> 2u);
    let sh = (s & 3u) * 8u;
    wg_map[wi] = (wg_map[wi] & ~(0xffu << sh)) | (v << sh);
}
fn rand_letter(rng: ptr<function, u32>) -> u32 {
    var l = rng_next(rng) % select(26u, 24u, params.is_24 != 0u);
    if (params.is_24 != 0u) {
        if (l >= 9u) { l = l + 1u; }  // skip J(9)
        if (l >= 21u) { l = l + 1u; } // skip V(21)
    }
    return l;
}

fn eval_hom(mb: u32) -> vec2<f32> {
    var tg_sum = 0i;
    var tg_cnt = 0u;
    var null_cnt = 0u;
    var let_cnt = 0u;
    var run = 0u;
    var p2 = 0u;
    var p1 = 0u;
    var lcnt: array<u32, 26>;
    if (params.w_div > 0.0) {
        for (var c = 0u; c < 26u; c = c + 1u) { lcnt[c] = 0u; }
    }
    let n = params.n_tok;
    for (var i = 0u; i < n; i = i + 1u) {
        let tk = tokens[i];
        if (tk >= params.n_sym) {
            run = 0u;
        } else {
            let ch = get_map(mb, tk);
            if (ch < 26u) {
                if (run >= 2u) {
                    tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch);
                    tg_cnt = tg_cnt + 1u;
                }
                p2 = p1; p1 = ch; run = run + 1u;
                let_cnt = let_cnt + 1u;
                if (params.w_div > 0.0) { lcnt[ch] = lcnt[ch] + 1u; }
            } else if (ch == CH_NULL) {
                null_cnt = null_cnt + 1u;
            } else {
                // CH_MASK (rare codeword): breaks trigram run cleanly
                run = 0u;
            }
        }
    }
    let tg = select(-10.0, (f32(tg_sum) / f32(tg_cnt)) * params.tg_scale + params.tg_offset, tg_cnt > 0u);
    var sc = tg;

    // Soft null-fraction penalty (zero free cheating!)
    if (params.allow_null != 0u) {
        let tot = max(let_cnt + null_cnt, 1u);
        let nf = f32(null_cnt) / f32(tot);
        sc = sc - params.w_null_pen * max(0.0, nf - params.max_null_frac);
    }

    // Soft monotonic order bonus for 1-part alphabetical nomenclators
    if (params.w_mono > 0.0) {
        var asc = 0u;
        var pairs = 0u;
        var prev_l = 99u;
        for (var s = 0u; s < params.n_sym; s = s + 1u) {
            if (sym_fixed[s] == 0u) {
                let l = get_map(mb, s);
                if (l < 26u) {
                    if (prev_l < 26u) {
                        pairs = pairs + 1u;
                        if (l >= prev_l) { asc = asc + 1u; }
                    }
                    prev_l = l;
                }
            }
        }
        if (pairs > 0u) { sc = sc + params.w_mono * (f32(asc) / f32(pairs)); }
    }

    // Exact unigram KL-divergence penalty D_KL(q || p) in log10 units (kills mode collapse!)
    if (params.w_div > 0.0 && let_cnt > 0u) {
        let inv_l = 1.0 / f32(let_cnt);
        let inv_ln10 = 0.43429448;
        var kl = 0.0;
        for (var c = 0u; c < 26u; c = c + 1u) {
            let cnt = lcnt[c];
            if (cnt > 0u) {
                let q = f32(cnt) * inv_l;
                let p = max(uni_p[c], 0.0001);
                kl = kl + q * log(q / p) * inv_ln10;
            }
        }
        sc = sc - params.w_div * max(kl, 0.0);
    }

    return vec2<f32>(sc, tg);
}

fn save_map(mb: u32) -> array<u32, 32> {
    var o: array<u32, 32>;
    let ns_w = (params.n_sym + 3u) >> 2u;
    for (var w = 0u; w < ns_w; w = w + 1u) { o[w] = wg_map[mb + w]; }
    return o;
}
fn load_map(mb: u32, s: array<u32, 32>) {
    let ns_w = (params.n_sym + 3u) >> 2u;
    for (var w = 0u; w < ns_w; w = w + 1u) { wg_map[mb + w] = s[w]; }
}

@compute @workgroup_size(32)
fn main(@builtin(global_invocation_id) gid: vec3<u32>, @builtin(local_invocation_id) lid: vec3<u32>) {
    let cid = gid.x;
    if (cid >= params.num_chains) { return; }
    let ti = lid.x;
    let mb = ti * MAP_STRIDE;
    let ns = params.n_sym;
    var st = chains[cid];
    var rng = st.rng;

    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        for (var w = 0u; w < 32u; w = w + 1u) { wg_map[mb + w] = 0u; }
        for (var s = 0u; s < ns; s = s + 1u) {
            if (sym_fixed[s] == 1u) {
                set_map(mb, s, CH_MASK);
            } else if (sym_fixed[s] >= 100u) {
                set_map(mb, s, sym_fixed[s] - 100u);
            } else if (params.allow_null != 0u && (rng_next(&rng) % 14u) == 0u) {
                set_map(mb, s, CH_NULL);
            } else {
                set_map(mb, s, rand_letter(&rng));
            }
        }
        let r = eval_hom(mb);
        st.cur_score = r.x; st.best_score = r.x; st.best_tg = r.y;
        st.best_map = save_map(mb);
    } else {
        load_map(mb, st.cur_map);
    }

    var cur_score = st.cur_score;
    var best_score = st.best_score;
    var best_tg = st.best_tg;
    var best_map = st.best_map;

    let inv_tot = 1.0 / max(f32(params.total_iters), 1.0);
    let n_rep = max(params.num_replicas, 1u);
    var temp = params.t_max;
    var t_mult = 1.0;
    if (n_rep > 1u) {
        temp = params.t_min * pow(params.t_max / max(params.t_min, 1e-7), f32(cid % n_rep) / max(f32(n_rep - 1u), 1.0));
    } else {
        t_mult = pow(params.t_min / max(params.t_max, 1e-7), inv_tot);
        temp = max(params.t_max * pow(params.t_min / max(params.t_max, 1e-7), f32(params.step_offset) * inv_tot), 1e-7);
    }

    let iters = params.iters;
    for (var it = 0u; it < iters; it = it + 1u) {
        let mv = rng_next(&rng) % 10u;
        var undo_kind = 0u;
        var s1 = 0u; var s2 = 0u; var old_v = 0u;
        var la = 0u; var lb = 0u;

        if (mv < 6u) {
            // Move 1: single-symbol reassignment (letter or NULL)
            s1 = rng_next(&rng) % ns;
            if (sym_fixed[s1] != 0u) { continue; }
            old_v = get_map(mb, s1);
            var nv = rand_letter(&rng);
            if (params.allow_null != 0u && (rng_next(&rng) % 16u) == 0u) { nv = CH_NULL; }
            if (nv == old_v) { continue; }
            set_map(mb, s1, nv);
            undo_kind = 1u;
        } else if (mv < 9u) {
            // Move 2: swap assignments of two free symbols
            s1 = rng_next(&rng) % ns;
            s2 = rng_next(&rng) % ns;
            if (s1 == s2 || sym_fixed[s1] != 0u || sym_fixed[s2] != 0u) { continue; }
            let va = get_map(mb, s1); let vb = get_map(mb, s2);
            if (va == vb) { continue; }
            set_map(mb, s1, vb); set_map(mb, s2, va);
            undo_kind = 2u;
        } else {
            // Move 3: swap ALL homophones of two letters (huge escape move!)
            la = rand_letter(&rng);
            lb = rand_letter(&rng);
            if (la == lb) { continue; }
            for (var s = 0u; s < ns; s = s + 1u) {
                if (sym_fixed[s] == 0u) {
                    let v = get_map(mb, s);
                    if (v == la) { set_map(mb, s, lb); }
                    else if (v == lb) { set_map(mb, s, la); }
                }
            }
            undo_kind = 3u;
        }

        let r = eval_hom(mb);
        let diff = r.x - cur_score;
        var accept = false;
        if (diff >= 0.0) { accept = true; }
        else if (rng_f32(&rng) < exp(diff / max(temp, 1e-7))) { accept = true; }
        if (n_rep == 1u) { temp = max(temp * t_mult, 1e-7); }

        if (accept) {
            cur_score = r.x;
            if (r.x > best_score) { best_score = r.x; best_tg = r.y; best_map = save_map(mb); }
        } else {
            if (undo_kind == 1u) { set_map(mb, s1, old_v); }
            else if (undo_kind == 2u) {
                let va = get_map(mb, s1); let vb = get_map(mb, s2);
                set_map(mb, s1, vb); set_map(mb, s2, va);
            } else {
                for (var s = 0u; s < ns; s = s + 1u) {
                    if (sym_fixed[s] == 0u) {
                        let v = get_map(mb, s);
                        if (v == la) { set_map(mb, s, lb); }
                        else if (v == lb) { set_map(mb, s, la); }
                    }
                }
            }
        }
    }

    if (params.do_polish != 0u) {
        load_map(mb, best_map);
        var imp = true; var guard = 0u;
        let alpha_n = select(26u, 24u, params.is_24 != 0u);
        while (imp && guard < 4u) {
            imp = false; guard = guard + 1u;
            for (var s = 0u; s < ns; s = s + 1u) {
                if (sym_fixed[s] != 0u) { continue; }
                let orig = get_map(mb, s);
                var best_v = orig;
                for (var l = 0u; l < alpha_n; l = l + 1u) {
                    var ch = l;
                    if (params.is_24 != 0u) { if (ch >= 9u) { ch = ch + 1u; } if (ch >= 21u) { ch = ch + 1u; } }
                    if (ch == orig) { continue; }
                    set_map(mb, s, ch);
                    let r = eval_hom(mb);
                    if (r.x > best_score + 1e-6) { best_score = r.x; best_tg = r.y; best_v = ch; imp = true; }
                }
                if (params.allow_null != 0u && orig != CH_NULL) {
                    set_map(mb, s, CH_NULL);
                    let r = eval_hom(mb);
                    if (r.x > best_score + 1e-6) { best_score = r.x; best_tg = r.y; best_v = CH_NULL; imp = true; }
                }
                set_map(mb, s, best_v);
            }
        }
        best_map = save_map(mb);
    }

    st.cur_score = cur_score;
    st.best_score = best_score;
    st.best_tg = best_tg;
    st.rng = rng;
    st.cur_map = save_map(mb);
    st.best_map = best_map;
    chains[cid] = st;
}
