// Hunt 19A — RX 5700 XT WGSL Compute Kernel for Double Columnar Transposition & WWI Ubchi
//
// Native RDNA1 wave32 (workgroup_size = 32), total LDS = 14,112 B (<= 32,768 B Vulkan limit):
//   wg_ct:   100 u32s  =   400 B  (packed u8, up to 400 total chars across <= 5 messages)
//   wg_ord:   32*6 u32 =   768 B  (packed u8, k <= 24)
//   wg_cs:    32*12 u32= 1,536 B  (packed u16 -> handles single msg len > 255, e.g., ALACHI 266!)
//   wg_mid:   32*68 u32= 8,704 B  (packed u8, max single msg = 272 chars)
//   wg_bg:   676 f32s  = 2,704 B  (26x26 bigram log10 LUT in LDS)
// L2-resident storage buffer:
//   tg_data: 17,576 f32s = 70,304 B (26x26x26 trigram log10 LUT)

const WG_SIZE: u32 = 32u;
const MAX_CT_U32: u32 = 100u; // 400 bytes
const P_STRIDE: u32 = 6u;     // 24 bytes (k <= 24)
const CS_STRIDE: u32 = 12u;   // 24 u16s (k <= 24, len <= 65535)
const MID_STRIDE: u32 = 68u;  // 272 bytes per message
const BG_LEN: u32 = 676u;     // 26*26

struct Params {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    mode: u32,        // 0 = single col_dec, 1 = double col_dec (same key, n_nulls trailing drop after pass 1)
    n_nulls: u32,
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    use_bigram: u32,  // 0 = trigram (70 KB L2), 1 = bigram (2.7 KB LDS)
    do_init: u32,
    do_polish: u32,
    t0: f32,
    t1: f32,
    _pad0: f32,
    _pad1: f32,
    msg_off: array<vec4<u32>, 2>, // supports up to 8, we use 0..5
    msg_len: array<vec4<u32>, 2>,
};

struct ChainState {
    best_score: f32,
    cur_score: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: array<u32, 6>,
    best_ord: array<u32, 6>,
};

@group(0) @binding(0)
var<uniform> params: Params;

@group(0) @binding(1)
var<storage, read> ct_data: array<u32>; // unpacked 0..25, len <= 400

@group(0) @binding(2)
var<storage, read> bg_data: array<f32>; // len 676

@group(0) @binding(3)
var<storage, read> tg_data: array<f32>; // len 17576

@group(0) @binding(4)
var<storage, read_write> chains: array<ChainState>;

var<workgroup> wg_ct: array<u32, 100>;
var<workgroup> wg_ord: array<u32, 192>;   // 32 * 6
var<workgroup> wg_cs: array<u32, 384>;    // 32 * 12 (u16 packed)
var<workgroup> wg_mid: array<u32, 2176>;  // 32 * 68
var<workgroup> wg_bg: array<f32, 676>;

fn rng_next(state: ptr<function, u32>) -> u32 {
    let old = *state;
    *state = old * 747796405u + 2891336453u;
    let word = ((old >> ((old >> 28u) + 4u)) ^ old) * 277803737u;
    return (word >> 22u) ^ word;
}

fn rng_f32(state: ptr<function, u32>) -> f32 {
    return f32(rng_next(state) >> 8u) * (1.0 / 16777216.0);
}

fn get_ct(pos: u32) -> u32 {
    return (wg_ct[pos >> 2u] >> ((pos & 3u) * 8u)) & 0xffu;
}

fn get_mid(mbase: u32, pos: u32) -> u32 {
    return (wg_mid[mbase + (pos >> 2u)] >> ((pos & 3u) * 8u)) & 0xffu;
}

fn set_mid(mbase: u32, pos: u32, val: u32) {
    let wi = mbase + (pos >> 2u);
    let sh = (pos & 3u) * 8u;
    wg_mid[wi] = (wg_mid[wi] & ~(0xffu << sh)) | (val << sh);
}

fn get_ord(pbase: u32, idx: u32) -> u32 {
    return (wg_ord[pbase + (idx >> 2u)] >> ((idx & 3u) * 8u)) & 0xffu;
}

fn set_ord(pbase: u32, idx: u32, val: u32) {
    let wi = pbase + (idx >> 2u);
    let sh = (idx & 3u) * 8u;
    wg_ord[wi] = (wg_ord[wi] & ~(0xffu << sh)) | (val << sh);
}

fn get_cs(csbase: u32, idx: u32) -> u32 {
    return (wg_cs[csbase + (idx >> 1u)] >> ((idx & 1u) * 16u)) & 0xffffu;
}

fn set_cs(csbase: u32, idx: u32, val: u32) {
    let wi = csbase + (idx >> 1u);
    let sh = (idx & 1u) * 16u;
    wg_cs[wi] = (wg_cs[wi] & ~(0xffffu << sh)) | (val << sh);
}

fn swap_ord(pbase: u32, a: u32, b: u32) {
    let va = get_ord(pbase, a);
    let vb = get_ord(pbase, b);
    set_ord(pbase, a, vb);
    set_ord(pbase, b, va);
}

fn save_ord(pbase: u32) -> array<u32, 6> {
    var out: array<u32, 6>;
    for (var wi = 0u; wi < 6u; wi = wi + 1u) {
        out[wi] = wg_ord[pbase + wi];
    }
    return out;
}

fn load_ord(pbase: u32, src: array<u32, 6>) {
    for (var wi = 0u; wi < 6u; wi = wi + 1u) {
        wg_ord[pbase + wi] = src[wi];
    }
}

fn msg_off_i(i: u32) -> u32 {
    let v = params.msg_off[i >> 2u];
    let lane = i & 3u;
    if (lane == 0u) { return v.x; }
    if (lane == 1u) { return v.y; }
    if (lane == 2u) { return v.z; }
    return v.w;
}

fn msg_len_i(i: u32) -> u32 {
    let v = params.msg_len[i >> 2u];
    let lane = i & 3u;
    if (lane == 0u) { return v.x; }
    if (lane == 1u) { return v.y; }
    if (lane == 2u) { return v.z; }
    return v.w;
}

fn fill_cs(pbase: u32, csbase: u32, k: u32, rows: u32, rem: u32) {
    var pos = 0u;
    for (var j = 0u; j < k; j = j + 1u) {
        let c = get_ord(pbase, j);
        set_cs(csbase, c, pos);
        pos = pos + rows + select(0u, 1u, c < rem);
    }
}

fn eval_all(pbase: u32, csbase: u32, mbase: u32, k: u32) -> f32 {
    var total_sc = 0.0;
    var total_w = 0u;
    let nm = params.num_msgs;
    let mode = params.mode;
    let n_nulls = params.n_nulls;
    let use_bg = params.use_bigram != 0u;

    for (var mi = 0u; mi < nm; mi = mi + 1u) {
        let moff = msg_off_i(mi);
        let n = msg_len_i(mi);

        if (mode == 0u) {
            // Single columnar decrypt directly from wg_ct -> rolling scorer (zero modulo!)
            let rows = n / k;
            let rem = n - rows * k;
            fill_cs(pbase, csbase, k, rows, rem);
            var p0 = 0u;
            var p1 = 0u;
            var cnt = 0u;
            var msc = 0.0;
            for (var r = 0u; r < rows; r = r + 1u) {
                let r_off = moff + r;
                for (var c = 0u; c < k; c = c + 1u) {
                    let ch = get_ct(r_off + get_cs(csbase, c));
                    if (use_bg) {
                        if (cnt >= 1u) {
                            msc = msc + wg_bg[p1 * 26u + ch];
                        }
                    } else {
                        if (cnt >= 2u) {
                            msc = msc + tg_data[(p0 * 26u + p1) * 26u + ch];
                        }
                    }
                    p0 = p1;
                    p1 = ch;
                    cnt = cnt + 1u;
                }
            }
            for (var c = 0u; c < rem; c = c + 1u) {
                let ch = get_ct(moff + rows + get_cs(csbase, c));
                if (use_bg) {
                    if (cnt >= 1u) {
                        msc = msc + wg_bg[p1 * 26u + ch];
                    }
                } else {
                    if (cnt >= 2u) {
                        msc = msc + tg_data[(p0 * 26u + p1) * 26u + ch];
                    }
                }
                p0 = p1;
                p1 = ch;
                cnt = cnt + 1u;
            }
            let min_n = select(2u, 1u, use_bg);
            if (cnt > min_n) {
                total_sc = total_sc + msc;
                total_w = total_w + (cnt - min_n);
            }
        } else {
            // Double columnar / Ubchi same-key decrypt:
            // Pass 1: wg_ct -> wg_mid (packed u8)
            let rows1 = n / k;
            let rem1 = n - rows1 * k;
            fill_cs(pbase, csbase, k, rows1, rem1);
            var o = 0u;
            for (var r = 0u; r < rows1; r = r + 1u) {
                let r_off = moff + r;
                for (var c = 0u; c < k; c = c + 1u) {
                    set_mid(mbase, o, get_ct(r_off + get_cs(csbase, c)));
                    o = o + 1u;
                }
            }
            for (var c = 0u; c < rem1; c = c + 1u) {
                set_mid(mbase, o, get_ct(moff + rows1 + get_cs(csbase, c)));
                o = o + 1u;
            }
            if (o <= n_nulls + 3u) {
                return -10.0;
            }
            let mlen = o - n_nulls;
            // Pass 2: wg_mid[0..mlen] -> rolling scorer (zero modulo!)
            let rows2 = mlen / k;
            let rem2 = mlen - rows2 * k;
            fill_cs(pbase, csbase, k, rows2, rem2);
            var p0 = 0u;
            var p1 = 0u;
            var cnt = 0u;
            var msc = 0.0;
            for (var r = 0u; r < rows2; r = r + 1u) {
                for (var c = 0u; c < k; c = c + 1u) {
                    let ch = get_mid(mbase, get_cs(csbase, c) + r);
                    if (use_bg) {
                        if (cnt >= 1u) {
                            msc = msc + wg_bg[p1 * 26u + ch];
                        }
                    } else {
                        if (cnt >= 2u) {
                            msc = msc + tg_data[(p0 * 26u + p1) * 26u + ch];
                        }
                    }
                    p0 = p1;
                    p1 = ch;
                    cnt = cnt + 1u;
                }
            }
            for (var c = 0u; c < rem2; c = c + 1u) {
                let ch = get_mid(mbase, get_cs(csbase, c) + rows2);
                if (use_bg) {
                    if (cnt >= 1u) {
                        msc = msc + wg_bg[p1 * 26u + ch];
                    }
                } else {
                    if (cnt >= 2u) {
                        msc = msc + tg_data[(p0 * 26u + p1) * 26u + ch];
                    }
                }
                p0 = p1;
                p1 = ch;
                cnt = cnt + 1u;
            }
            let min_n = select(2u, 1u, use_bg);
            if (cnt > min_n) {
                total_sc = total_sc + msc;
                total_w = total_w + (cnt - min_n);
            }
        }
    }

    if (total_w == 0u) {
        return -10.0;
    }
    return total_sc / f32(total_w);
}

fn mutate_lasry(pbase: u32, k: u32, rng: ptr<function, u32>) {
    let mv = rng_next(rng) % 12u;
    let a = rng_next(rng) % k;
    var b = rng_next(rng) % k;
    if (a == b) {
        b = (a + 1u) % k;
    }
    if (mv < 5u) {
        // Swap
        swap_ord(pbase, a, b);
    } else if (mv < 8u) {
        // Insert/shift
        let tmp = get_ord(pbase, a);
        if (a < b) {
            for (var i = a; i < b; i = i + 1u) {
                set_ord(pbase, i, get_ord(pbase, i + 1u));
            }
        } else {
            var i = a;
            while (i > b) {
                set_ord(pbase, i, get_ord(pbase, i - 1u));
                i = i - 1u;
            }
        }
        set_ord(pbase, b, tmp);
    } else if (mv < 10u) {
        // Reverse segment
        var lo = min(a, b);
        var hi = max(a, b);
        while (lo < hi) {
            swap_ord(pbase, lo, hi);
            lo = lo + 1u;
            hi = hi - 1u;
        }
    } else if (mv == 10u) {
        // Block swap (critical for double transposition!)
        let max_len = max(1u, k / 3u);
        let blen = 1u + (rng_next(rng) % max_len);
        let span = k - blen + 1u;
        let p1 = rng_next(rng) % span;
        let p2 = rng_next(rng) % span;
        if (p1 != p2) {
            for (var i = 0u; i < blen; i = i + 1u) {
                swap_ord(pbase, p1 + i, p2 + i);
            }
        }
    } else {
        // Cyclic rotation
        let sh = 1u + (rng_next(rng) % (k - 1u));
        let old = save_ord(pbase);
        for (var i = 0u; i < k; i = i + 1u) {
            let src_i = (i + sh) % k;
            let val = (old[src_i >> 2u] >> ((src_i & 3u) * 8u)) & 0xffu;
            set_ord(pbase, i, val);
        }
    }
}

@compute @workgroup_size(32)
fn main(
    @builtin(global_invocation_id) gid: vec3<u32>,
    @builtin(local_invocation_id) lid: vec3<u32>,
) {
    let ti = lid.x;
    // Cooperative load of packed CT (400 B) and bigram LUT (2,704 B)
    for (var wi = ti; wi < MAX_CT_U32; wi = wi + WG_SIZE) {
        let b0 = ct_data[wi * 4u + 0u];
        let b1 = ct_data[wi * 4u + 1u];
        let b2 = ct_data[wi * 4u + 2u];
        let b3 = ct_data[wi * 4u + 3u];
        wg_ct[wi] = b0 | (b1 << 8u) | (b2 << 16u) | (b3 << 24u);
    }
    for (var bi = ti; bi < BG_LEN; bi = bi + WG_SIZE) {
        wg_bg[bi] = bg_data[bi];
    }
    workgroupBarrier();

    let cid = gid.x;
    if (cid >= params.num_chains) {
        return;
    }

    let k = params.k;
    let pbase = ti * P_STRIDE;
    let csbase = ti * CS_STRIDE;
    let mbase = ti * MID_STRIDE;
    var st = chains[cid];
    var rng = st.rng;
    var packed_best = st.best_ord;

    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        for (var wi = 0u; wi < 6u; wi = wi + 1u) {
            wg_ord[pbase + wi] = 0u;
        }
        for (var i = 0u; i < k; i = i + 1u) {
            set_ord(pbase, i, i);
        }
        var i = k;
        while (i > 1u) {
            i = i - 1u;
            let j = rng_next(&rng) % (i + 1u);
            swap_ord(pbase, i, j);
        }
        let sc = eval_all(pbase, csbase, mbase, k);
        st.cur_score = sc;
        st.best_score = sc;
        packed_best = save_ord(pbase);
    } else {
        load_ord(pbase, st.cur_ord);
    }

    var cur_score = st.cur_score;
    var best_score = st.best_score;

    let t0 = params.t0;
    let ratio = params.t1 / max(params.t0, 1e-8);
    let inv_total = 1.0 / max(f32(params.total_iters), 1.0);
    let t_mult = pow(ratio, inv_total);
    var temp = max(t0 * pow(ratio, f32(params.step_offset) * inv_total), 1e-6);
    let iters = params.iters;

    for (var it = 0u; it < iters; it = it + 1u) {
        let old = save_ord(pbase);
        mutate_lasry(pbase, k, &rng);
        let nsc = eval_all(pbase, csbase, mbase, k);
        let diff = nsc - cur_score;
        var accept = false;
        if (diff >= 0.0) {
            accept = true;
        } else if (rng_f32(&rng) < exp(diff / temp)) {
            accept = true;
        }
        temp = max(temp * t_mult, 1e-6);
        if (accept) {
            cur_score = nsc;
            if (nsc > best_score) {
                best_score = nsc;
                packed_best = save_ord(pbase);
            }
        } else {
            load_ord(pbase, old);
        }
    }

    if (params.do_polish != 0u) {
        load_ord(pbase, packed_best);
        var improved = true;
        var guard = 0u;
        while (improved && guard < 15u) {
            improved = false;
            guard = guard + 1u;
            for (var i = 0u; i < k; i = i + 1u) {
                for (var j = i + 1u; j < k; j = j + 1u) {
                    swap_ord(pbase, i, j);
                    let nsc = eval_all(pbase, csbase, mbase, k);
                    if (nsc > best_score + 1e-6) {
                        best_score = nsc;
                        improved = true;
                    } else {
                        swap_ord(pbase, i, j);
                    }
                }
            }
        }
        packed_best = save_ord(pbase);
    }

    st.cur_score = cur_score;
    st.best_score = best_score;
    st.rng = rng;
    st.cur_ord = save_ord(pbase);
    st.best_ord = packed_best;
    chains[cid] = st;
}
