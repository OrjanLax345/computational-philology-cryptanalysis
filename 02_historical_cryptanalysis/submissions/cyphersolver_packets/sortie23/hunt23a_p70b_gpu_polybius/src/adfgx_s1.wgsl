// Hunt 23A — Stage 1 ADFGX IC + NegEnt Parallel Tempering SA (5.13 KB / 5,248 B LDS, RDNA 1 wave32!)
const WG_SIZE: u32 = 32u;
const MAX_CT_U32: u32 = 128u; // 512 chars
const P_STRIDE: u32 = 6u;
const H_STRIDE: u32 = 25u;

struct S1Params {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    num_replicas: u32,
    do_init: u32,
    do_polish: u32,
    t_min: f32,
    t_max: f32,
    w_ic: f32,
    w_ent: f32,
    _pad0: f32,
    _pad1: f32,
    msg_off: array<vec4<u32>, 2>,
    msg_len: array<vec4<u32>, 2>,
};

struct S1State {
    best_score: f32,
    cur_score: f32,
    best_ic: f32,
    rng: u32,
    cur_ord: array<u32, 6>,
    best_ord: array<u32, 6>,
};

@group(0) @binding(0) var<uniform> params: S1Params;
@group(0) @binding(1) var<storage, read> ct_data: array<u32>;
@group(0) @binding(2) var<storage, read_write> chains: array<S1State>;

var<workgroup> wg_ct: array<u32, 128>;
var<workgroup> wg_ord: array<u32, 192>;
var<workgroup> wg_cs: array<u32, 192>;
var<workgroup> wg_hist: array<u32, 800>;

fn rng_next(s: ptr<function, u32>) -> u32 {
    let old = *s; *s = old * 747796405u + 2891336453u;
    let w = ((old >> ((old >> 28u) + 4u)) ^ old) * 277803737u;
    return (w >> 22u) ^ w;
}
fn rng_f32(s: ptr<function, u32>) -> f32 { return f32(rng_next(s) >> 8u) * (1.0 / 16777216.0); }
fn get_ct(pos: u32) -> u32 { return (wg_ct[pos >> 2u] >> ((pos & 3u) * 8u)) & 0xffu; }
fn get_ord(pb: u32, i: u32) -> u32 { return (wg_ord[pb + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn set_ord(pb: u32, i: u32, v: u32) { let wi = pb + (i >> 2u); let sh = (i & 3u) * 8u; wg_ord[wi] = (wg_ord[wi] & ~(0xffu << sh)) | (v << sh); }
fn get_cs(pb: u32, i: u32) -> u32 { return (wg_cs[pb + (i >> 2u)] >> ((i & 3u) * 8u)) & 0xffu; }
fn set_cs(pb: u32, i: u32, v: u32) { let wi = pb + (i >> 2u); let sh = (i & 3u) * 8u; wg_cs[wi] = (wg_cs[wi] & ~(0xffu << sh)) | (v << sh); }
fn swap_ord(pb: u32, a: u32, b: u32) { let va = get_ord(pb, a); let vb = get_ord(pb, b); set_ord(pb, a, vb); set_ord(pb, b, va); }
fn save_ord(pb: u32) -> array<u32, 6> { var o: array<u32, 6>; for (var w = 0u; w < 6u; w = w + 1u) { o[w] = wg_ord[pb + w]; } return o; }
fn load_ord(pb: u32, s: array<u32, 6>) { for (var w = 0u; w < 6u; w = w + 1u) { wg_ord[pb + w] = s[w]; } }
fn msg_off_i(i: u32) -> u32 { let v = params.msg_off[i >> 2u]; let l = i & 3u; if (l==0u){return v.x;} if (l==1u){return v.y;} if (l==2u){return v.z;} return v.w; }
fn msg_len_i(i: u32) -> u32 { let v = params.msg_len[i >> 2u]; let l = i & 3u; if (l==0u){return v.x;} if (l==1u){return v.y;} if (l==2u){return v.z;} return v.w; }

fn eval_ic_ent(pb: u32, hb: u32, k: u32) -> vec2<f32> {
    for (var i = 0u; i < 25u; i = i + 1u) { wg_hist[hb + i] = 0u; }
    var ic_sum = 0u; var tot = 0u;
    for (var mi = 0u; mi < params.num_msgs; mi = mi + 1u) {
        let moff = msg_off_i(mi); let n = msg_len_i(mi);
        let rows = n / k; let rem = n - rows * k;
        var pos = 0u;
        for (var j = 0u; j < k; j = j + 1u) { let c = get_ord(pb, j); set_cs(pb, c, pos); pos = pos + rows + select(0u, 1u, c < rem); }
        var have = 0u; var prev = 0u;
        for (var r = 0u; r < rows; r = r + 1u) {
            let ro = moff + r;
            for (var c = 0u; c < k; c = c + 1u) {
                let s = get_ct(ro + get_cs(pb, c));
                if (have == 0u) { prev = s; have = 1u; }
                else {
                    if (prev < 5u && s < 5u) { let d = prev * 5u + s; let h = wg_hist[hb + d]; ic_sum = ic_sum + h; wg_hist[hb + d] = h + 1u; tot = tot + 1u; }
                    have = 0u;
                }
            }
        }
        for (var c = 0u; c < rem; c = c + 1u) {
            let s = get_ct(moff + rows + get_cs(pb, c));
            if (have == 0u) { prev = s; have = 1u; }
            else {
                if (prev < 5u && s < 5u) { let d = prev * 5u + s; let h = wg_hist[hb + d]; ic_sum = ic_sum + h; wg_hist[hb + d] = h + 1u; tot = tot + 1u; }
                have = 0u;
            }
        }
    }
    let fu = f32(tot);
    let ic = select(0.0, (2.0 * f32(ic_sum)) / (fu * (fu - 1.0)), tot > 1u);
    var neg_ent = 0.0;
    if (params.w_ent > 0.0 && tot > 0u) {
        var ent = 0.0; let inv = 1.0 / fu;
        for (var i = 0u; i < 25u; i = i + 1u) { let h = wg_hist[hb + i]; if (h > 0u) { let p = f32(h) * inv; ent = ent - p * log(p); } }
        neg_ent = -ent;
    }
    return vec2<f32>(params.w_ic * ic + params.w_ent * neg_ent, ic);
}

fn mutate(pb: u32, k: u32, rng: ptr<function, u32>) {
    let mv = rng_next(rng) % 12u;
    let a = rng_next(rng) % k; var b = rng_next(rng) % k; if (a == b) { b = (a + 1u) % k; }
    if (mv < 6u) { swap_ord(pb, a, b); }
    else if (mv < 8u) {
        let tmp = get_ord(pb, a);
        if (a < b) { for (var i = a; i < b; i = i + 1u) { set_ord(pb, i, get_ord(pb, i + 1u)); } }
        else { var i = a; while (i > b) { set_ord(pb, i, get_ord(pb, i - 1u)); i = i - 1u; } }
        set_ord(pb, b, tmp);
    } else if (mv < 10u) {
        var lo = min(a, b); var hi = max(a, b);
        while (lo < hi) { swap_ord(pb, lo, hi); lo = lo + 1u; hi = hi - 1u; }
    } else {
        let bl = 1u + (rng_next(rng) % max(1u, k / 3u)); let sp = k - bl + 1u;
        let p1 = rng_next(rng) % sp; let p2 = rng_next(rng) % sp;
        if (p1 != p2) { for (var i = 0u; i < bl; i = i + 1u) { swap_ord(pb, p1 + i, p2 + i); } }
    }
}

@compute @workgroup_size(32)
fn main(@builtin(global_invocation_id) gid: vec3<u32>, @builtin(local_invocation_id) lid: vec3<u32>) {
    let ti = lid.x;
    for (var wi = ti; wi < MAX_CT_U32; wi = wi + WG_SIZE) {
        wg_ct[wi] = ct_data[wi*4u] | (ct_data[wi*4u+1u] << 8u) | (ct_data[wi*4u+2u] << 16u) | (ct_data[wi*4u+3u] << 24u);
    }
    workgroupBarrier();
    let cid = gid.x; if (cid >= params.num_chains) { return; }
    let k = params.k; let pb = ti * P_STRIDE; let hb = ti * H_STRIDE;
    var st = chains[cid]; var rng = st.rng; var pbest = st.best_ord;
    if (params.do_init != 0u) {
        rng = (cid + 1u) * 747796405u ^ params.seed * 2654435761u ^ 0x9e3779b9u;
        let _w = rng_next(&rng);
        for (var wi = 0u; wi < 6u; wi = wi + 1u) { wg_ord[pb + wi] = 0u; }
        for (var i = 0u; i < k; i = i + 1u) { set_ord(pb, i, i); }
        var i = k; while (i > 1u) { i = i - 1u; let j = rng_next(&rng) % (i + 1u); swap_ord(pb, i, j); }
        let r = eval_ic_ent(pb, hb, k);
        st.cur_score = r.x; st.best_score = r.x; st.best_ic = r.y; pbest = save_ord(pb);
    } else { load_ord(pb, st.cur_ord); }
    var cur = st.cur_score; var best = st.best_score; var bic = st.best_ic;
    let nr = max(params.num_replicas, 1u);
    let temp = params.t_min * pow(params.t_max / max(params.t_min, 1e-7), f32(cid % nr) / max(f32(nr - 1u), 1.0));
    for (var it = 0u; it < params.iters; it = it + 1u) {
        let old = save_ord(pb); mutate(pb, k, &rng);
        let r = eval_ic_ent(pb, hb, k); let diff = r.x - cur;
        if (diff >= 0.0 || rng_f32(&rng) < exp(diff / max(temp, 1e-7))) {
            cur = r.x;
            if (r.x > best) { best = r.x; bic = r.y; pbest = save_ord(pb); }
        } else { load_ord(pb, old); }
    }
    if (params.do_polish != 0u) {
        load_ord(pb, pbest); var imp = true; var g = 0u;
        while (imp && g < 10u) {
            imp = false; g = g + 1u;
            for (var i = 0u; i < k; i = i + 1u) { for (var j = i + 1u; j < k; j = j + 1u) {
                swap_ord(pb, i, j); let r = eval_ic_ent(pb, hb, k);
                if (r.x > best + 1e-7) { best = r.x; bic = r.y; imp = true; } else { swap_ord(pb, i, j); }
            }}
        }
        pbest = save_ord(pb);
    }
    st.cur_score = cur; st.best_score = best; st.best_ic = bic; st.rng = rng; st.cur_ord = save_ord(pb); st.best_ord = pbest;
    chains[cid] = st;
}
