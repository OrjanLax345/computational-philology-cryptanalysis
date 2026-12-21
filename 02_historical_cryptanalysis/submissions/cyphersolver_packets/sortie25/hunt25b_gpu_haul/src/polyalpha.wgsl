// Hunt 24C — Kernel 3: polyalpha.wgsl (Vigenere / Beaufort / Autokey / Quagmire III GPU Solver!)
//
// Modes:
//   0 = Vigenere    (P = (C - K) mod 26)
//   1 = Beaufort    (P = (K - C) mod 26)
//   2 = Autokey     (P_i = (C_i - K_i) mod 26 for i<L, else (C_i - P_{i-L}) mod 26)
//   3 = QuagmireIII (P = A[(A_inv[C] - K) mod 26], keyed 26-letter alphabet A!)
//
// Total LDS = 1,792 B (1.75 KB per wave32 WG)!

const WG_SIZE: u32 = 32u;
const K_STRIDE: u32 = 7u; // up to 28 bytes (L <= 24 or keyed alpha len=26!)

struct PaParams {
    n_len: u32,
    key_len: u32,
    mode: u32,        // 0=Vig, 1=Beau, 2=Autokey, 3=QuagmireIII
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    num_chains: u32,
    seed: u32,
    num_replicas: u32,
    do_init: u32,
    do_polish: u32,
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
};

struct PaState {
    best_score: f32,
    cur_score: f32,
    rng: u32,
    _pad0: u32,
    best_key: array<u32, 7>,
    cur_key: array<u32, 7>,
    best_alpha: array<u32, 7>,
    cur_alpha: array<u32, 7>,
};

@group(0) @binding(0) var<uniform> params: PaParams;
@group(0) @binding(1) var<storage, read> ct_data: array<u32>;
@group(0) @binding(2) var<storage, read> tg_i8_packed: array<u32>;
@group(0) @binding(3) var<storage, read_write> chains: array<PaState>;

var<workgroup> wg_key: array<u32, 224>;
var<workgroup> wg_al: array<u32, 224>;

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
fn get_k(b: u32, i: u32) -> u32 { return (wg_key[b + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn set_k(b: u32, i: u32, v: u32) { let wi = b + (i >> 2u); let sh = (i & 3u) * 8u; wg_key[wi] = (wg_key[wi] & ~(0xffu << sh)) | (v << sh); }
fn get_a(b: u32, i: u32) -> u32 { return (wg_al[b + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn set_a(b: u32, i: u32, v: u32) { let wi = b + (i >> 2u); let sh = (i & 3u) * 8u; wg_al[wi] = (wg_al[wi] & ~(0xffu << sh)) | (v << sh); }
fn save7(arr_is_a: bool, b: u32) -> array<u32, 7> {
    var o: array<u32, 7>;
    for (var w = 0u; w < 7u; w = w + 1u) { o[w] = select(wg_key[b + w], wg_al[b + w], arr_is_a); }
    return o;
}
fn load7(arr_is_a: bool, b: u32, s: array<u32, 7>) {
    for (var w = 0u; w < 7u; w = w + 1u) { if (arr_is_a) { wg_al[b + w] = s[w]; } else { wg_key[b + w] = s[w]; } }
}

fn eval_pa(b: u32) -> f32 {
    let n = params.n_len;
    let kl = params.key_len;
    var tg_sum = 0i; var tg_cnt = 0u;
    var p2 = 0u; var p1 = 0u;
    var ring: array<u32, 24>;
    var inv_a: array<u32, 26>;
    if (params.mode == 3u) {
        for (var i = 0u; i < 26u; i = i + 1u) { inv_a[get_a(b, i)] = i; }
    }
    for (var i = 0u; i < n; i = i + 1u) {
        let c = ct_data[i];
        let ki = i % kl;
        var ch = 0u;
        if (params.mode == 0u) {
            ch = (c + 26u - get_k(b, ki)) % 26u;
        } else if (params.mode == 1u) {
            ch = (get_k(b, ki) + 26u - c) % 26u;
        } else if (params.mode == 2u) {
            let kv = select(ring[ki], get_k(b, i), i < kl);
            ch = (c + 26u - kv) % 26u;
            ring[ki] = ch;
        } else {
            let pos = (inv_a[c] + 26u - get_k(b, ki)) % 26u;
            ch = get_a(b, pos);
        }
        if (i >= 2u) { tg_sum = tg_sum + tg_i8((p2 * 26u + p1) * 26u + ch); tg_cnt = tg_cnt + 1u; }
        p2 = p1; p1 = ch;
    }
    return select(-10.0, (f32(tg_sum) / f32(tg_cnt)) * params.tg_scale + params.tg_offset, tg_cnt > 0u);
}

@compute @workgroup_size(32)
fn main(@builtin(global_invocation_id) gid: vec3<u32>, @builtin(local_invocation_id) lid: vec3<u32>) {
    let cid = gid.x; if (cid >= params.num_chains) { return; }
    let b = lid.x * K_STRIDE; let kl = params.key_len;
    var st = chains[cid]; var rng = st.rng;

    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        for (var w = 0u; w < 7u; w = w + 1u) { wg_key[b + w] = 0u; wg_al[b + w] = 0u; }
        for (var i = 0u; i < kl; i = i + 1u) { set_k(b, i, rng_next(&rng) % 26u); }
        for (var i = 0u; i < 26u; i = i + 1u) { set_a(b, i, i); }
        if (params.mode == 3u) {
            var i = 26u;
            while (i > 1u) { i = i - 1u; let j = rng_next(&rng) % (i + 1u); let va = get_a(b, i); let vb = get_a(b, j); set_a(b, i, vb); set_a(b, j, va); }
        }
        let sc = eval_pa(b);
        st.cur_score = sc; st.best_score = sc; st.best_key = save7(false, b); st.best_alpha = save7(true, b);
    } else { load7(false, b, st.cur_key); load7(true, b, st.cur_alpha); }

    var cur = st.cur_score; var best = st.best_score; var bk = st.best_key; var ba = st.best_alpha;
    let nr = max(params.num_replicas, 1u);
    let temp = params.t_min * pow(params.t_max / max(params.t_min, 1e-7), f32(cid % nr) / max(f32(nr - 1u), 1.0));
    for (var it = 0u; it < params.iters; it = it + 1u) {
        let do_alpha = params.mode == 3u && (rng_next(&rng) % 2u) == 0u;
        let oldk = save7(false, b); let olda = save7(true, b);
        if (do_alpha) {
            let a = rng_next(&rng) % 26u; var c = rng_next(&rng) % 26u; if (a == c) { c = (a + 1u) % 26u; }
            let va = get_a(b, a); let vc = get_a(b, c); set_a(b, a, vc); set_a(b, c, va);
        } else {
            let p = rng_next(&rng) % kl; set_k(b, p, rng_next(&rng) % 26u);
        }
        let sc = eval_pa(b);
        let diff = sc - cur;
        if (diff >= 0.0 || rng_f32(&rng) < exp(diff / max(temp, 1e-7))) {
            cur = sc;
            if (sc > best) { best = sc; bk = save7(false, b); ba = save7(true, b); }
        } else { if (do_alpha) { load7(true, b, olda); } else { load7(false, b, oldk); } }
    }
    if (params.do_polish != 0u) {
        load7(false, b, bk); load7(true, b, ba);
        for (var ps = 0u; ps < 3u; ps = ps + 1u) {
            for (var p = 0u; p < kl; p = p + 1u) {
                var bv = get_k(b, p);
                for (var v = 0u; v < 26u; v = v + 1u) {
                    set_k(b, p, v); let sc = eval_pa(b);
                    if (sc > best + 1e-6) { best = sc; bv = v; }
                }
                set_k(b, p, bv);
            }
        }
        bk = save7(false, b); ba = save7(true, b);
    }
    st.cur_score = cur; st.best_score = best; st.rng = rng;
    st.cur_key = save7(false, b); st.cur_alpha = save7(true, b); st.best_key = bk; st.best_alpha = ba;
    chains[cid] = st;
}
