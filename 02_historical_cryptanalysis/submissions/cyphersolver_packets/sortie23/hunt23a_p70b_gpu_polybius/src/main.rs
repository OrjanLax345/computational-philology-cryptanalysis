mod cpu_23a;

use bytemuck::{Pod, Zeroable};
use serde::Deserialize;
use std::collections::HashSet;
use std::fs::{self, File};
use std::io::Write;
use std::time::Instant;
use wgpu::util::DeviceExt;

const WG_SIZE: u32 = 32;
const MAX_CT: usize = 512;

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct S1Params {
    k: u32, iters: u32, step_offset: u32, total_iters: u32,
    num_msgs: u32, num_chains: u32, seed: u32, num_replicas: u32,
    do_init: u32, do_polish: u32, t_min: f32, t_max: f32,
    w_ic: f32, w_ent: f32, _pad0: f32, _pad1: f32,
    msg_off: [[u32; 4]; 2], msg_len: [[u32; 4]; 2],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct S1State {
    best_score: f32, cur_score: f32, best_ic: f32, rng: u32,
    cur_ord: [u32; 6], best_ord: [u32; 6],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct PolyParams {
    k: u32, num_msgs: u32, num_cands: u32, cand_offset: u32,
    restarts: u32, steps: u32, seed: u32, _pad0: u32,
    t_min: f32, t_max: f32, tg_scale: f32, tg_offset: f32,
    msg_off: [[u32; 4]; 2], msg_len: [[u32; 4]; 2],
}

fn pack_msgs(msgs: &[Vec<u8>]) -> ([u32; MAX_CT], [[u32; 4]; 2], [[u32; 4]; 2]) {
    let mut flat = [0u32; MAX_CT]; let mut off = [[0u32; 4]; 2]; let mut len = [[0u32; 4]; 2];
    let mut pos = 0usize;
    for (i, m) in msgs.iter().enumerate() {
        off[i >> 2][i & 3] = pos as u32; len[i >> 2][i & 3] = m.len() as u32;
        for &b in m { flat[pos] = b as u32; pos += 1; }
    }
    assert!(pos <= MAX_CT);
    (flat, off, len)
}

#[derive(Deserialize)]
struct Corpora {
    adfgx_mar13_1918: Cluster,
    adfgx_mar29_key2: Cluster,
    adfgx_mar29_solved_control: Mar29Solved,
}
#[derive(Deserialize)]
struct Cluster { cts: Vec<String> }
#[derive(Deserialize)]
struct Mar29Solved { key_ranks_1based: Vec<usize>, msgs: Vec<SolvedMsg> }
#[derive(Deserialize)]
struct SolvedMsg { ct: String }

struct Gpu23A {
    device: wgpu::Device, queue: wgpu::Queue, info: wgpu::AdapterInfo,
    s1_bgl: wgpu::BindGroupLayout, s1_pipe: wgpu::ComputePipeline,
    p_bgl: wgpu::BindGroupLayout, p_pipe: wgpu::ComputePipeline,
}

impl Gpu23A {
    async fn new() -> Self {
        let inst = wgpu::Instance::new(wgpu::InstanceDescriptor {
            backends: wgpu::Backends::VULKAN, ..wgpu::InstanceDescriptor::new_without_display_handle()
        });
        let adapter = inst.request_adapter(&wgpu::RequestAdapterOptions {
            power_preference: wgpu::PowerPreference::HighPerformance, compatible_surface: None,
            force_fallback_adapter: false, apply_limit_buckets: false,
        }).await.unwrap();
        let info = adapter.get_info();
        let limits = adapter.limits();
        let (device, queue) = adapter.request_device(&wgpu::DeviceDescriptor {
            label: Some("gpu_polybius_23a"), required_features: wgpu::Features::empty(),
            required_limits: limits, experimental_features: wgpu::ExperimentalFeatures::disabled(),
            memory_hints: wgpu::MemoryHints::Performance, default_queue: Default::default(), trace: wgpu::Trace::Off,
        }).await.unwrap();

        let e = |b: u32, ty: wgpu::BufferBindingType| wgpu::BindGroupLayoutEntry {
            binding: b, visibility: wgpu::ShaderStages::COMPUTE,
            ty: wgpu::BindingType::Buffer { ty, has_dynamic_offset: false, min_binding_size: None }, count: None,
        };
        let s1_bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("s1bgl"),
            entries: &[
                e(0, wgpu::BufferBindingType::Uniform),
                e(1, wgpu::BufferBindingType::Storage { read_only: true }),
                e(2, wgpu::BufferBindingType::Storage { read_only: false }),
            ],
        });
        let s1_sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("s1"), source: wgpu::ShaderSource::Wgsl(include_str!("adfgx_s1.wgsl").into()),
        });
        let s1_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("s1pl"), bind_group_layouts: &[Some(&s1_bgl)], immediate_size: 0,
        });
        let s1_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("s1p"), layout: Some(&s1_pl), module: &s1_sh, entry_point: Some("main"),
            compilation_options: Default::default(), cache: None,
        });

        let p_bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("pbgl"),
            entries: &[
                e(0, wgpu::BufferBindingType::Uniform),
                e(1, wgpu::BufferBindingType::Storage { read_only: true }),
                e(2, wgpu::BufferBindingType::Storage { read_only: true }),
                e(3, wgpu::BufferBindingType::Storage { read_only: true }),
                e(4, wgpu::BufferBindingType::Storage { read_only: false }),
            ],
        });
        let p_sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("p"), source: wgpu::ShaderSource::Wgsl(include_str!("adfgx_gpu_polybius.wgsl").into()),
        });
        let p_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("ppl"), bind_group_layouts: &[Some(&p_bgl)], immediate_size: 0,
        });
        let p_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("pp"), layout: Some(&p_pl), module: &p_sh, entry_point: Some("main"),
            compilation_options: Default::default(), cache: None,
        });
        Self { device, queue, info, s1_bgl, s1_pipe, p_bgl, p_pipe }
    }

    fn upload_u32(&self, lbl: &str, data: &[u32]) -> wgpu::Buffer {
        self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some(lbl), contents: bytemuck::cast_slice(data), usage: wgpu::BufferUsages::STORAGE,
        })
    }

    fn read_buf<T: Pod>(&self, src: &wgpu::Buffer, count: usize) -> Vec<T> {
        let bytes = (count * std::mem::size_of::<T>()) as u64;
        let rb = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("rb"), size: bytes,
            usage: wgpu::BufferUsages::MAP_READ | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false,
        });
        let mut enc = self.device.create_command_encoder(&Default::default());
        enc.copy_buffer_to_buffer(src, 0, &rb, 0, bytes);
        self.queue.submit(Some(enc.finish()));
        let slice = rb.slice(..);
        let (tx, rx) = std::sync::mpsc::channel();
        slice.map_async(wgpu::MapMode::Read, move |r| { tx.send(r).unwrap(); });
        let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
        rx.recv().unwrap().unwrap();
        let data = slice.get_mapped_range().unwrap();
        let out = bytemuck::cast_slice(&data).to_vec();
        drop(data); rb.unmap(); out
    }

    fn collect_s1_20k(&self, msgs: &[Vec<u8>], k: usize, n_rounds: u32, chains: u32, iters: u32, seed_base: u32) -> (f64, u64, f64, Vec<(f32, [u32; 6])>) {
        let (flat, moff, mlen) = pack_msgs(msgs);
        let ct_buf = self.upload_u32("s1ct", &flat);
        let mut seen = HashSet::<u64>::with_capacity(40_000);
        let mut pool = Vec::<(f32, [u32; 6])>::new();
        let t0 = Instant::now();
        let mut tot_ev = 0u64;
        let mut max_cm = 0.0f64;

        for rnd in 0..n_rounds {
            let st_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
                label: Some("s1st"), contents: bytemuck::cast_slice(&vec![S1State::zeroed(); chains as usize]),
                usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
            });
            let mut p = S1Params {
                k: k as u32, iters: 0, step_offset: 0, total_iters: iters, num_msgs: msgs.len() as u32,
                num_chains: chains, seed: seed_base + rnd * 97, num_replicas: 16, do_init: 1, do_polish: 0,
                t_min: 0.0005, t_max: 0.015, w_ic: 1.0, w_ent: 0.05, _pad0: 0.0, _pad1: 0.0, msg_off: moff, msg_len: mlen,
            };
            let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
                label: Some("s1p"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
            });
            let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: Some("s1bg"), layout: &self.s1_bgl,
                entries: &[
                    wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 2, resource: st_buf.as_entire_binding() },
                ],
            });
            let n_wg = (chains + WG_SIZE - 1) / WG_SIZE;
            let mut done = 0u32;
            while done < iters {
                let it = (iters - done).min(800);
                p.iters = it; p.step_offset = done; p.do_init = u32::from(done == 0);
                p.do_polish = u32::from(done + it >= iters);
                self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.s1_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
                self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
                max_cm = max_cm.max(tc.elapsed().as_secs_f64() * 1000.0);
                done += it;
            }
            tot_ev += chains as u64 * iters as u64;
            let sts: Vec<S1State> = self.read_buf(&st_buf, chains as usize);
            for s in sts {
                if seen.insert(cpu_23a::hash_ord(&s.best_ord)) { pool.push((s.best_score, s.best_ord)); }
            }
        }
        pool.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        pool.truncate(20_000);
        (t0.elapsed().as_secs_f64().max(1e-9), tot_ev, max_cm, pool)
    }

    #[allow(clippy::too_many_arguments)]
    fn run_gpu_polybius_batch(
        &self, msgs: &[Vec<u8>], tg_buf: &wgpu::Buffer, tg_scale: f32, tg_offset: f32,
        k: usize, cands: &[[u32; 6]], restarts: u32, steps: u32, chunk_cands: usize, seed: u32,
    ) -> (f64, u64, f64, Vec<f32>) {
        let (flat, moff, mlen) = pack_msgs(msgs);
        let ct_buf = self.upload_u32("pct", &flat);
        let mut flat_k = Vec::with_capacity(cands.len() * 6);
        for c in cands { flat_k.extend_from_slice(c); }
        let k_buf = self.upload_u32("pk", &flat_k);
        let sc_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("psc"), size: (cands.len() * 4) as u64,
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC, mapped_at_creation: false,
        });
        let mut p = PolyParams {
            k: k as u32, num_msgs: msgs.len() as u32, num_cands: 0, cand_offset: 0,
            restarts, steps, seed, _pad0: 0, t_min: 0.008, t_max: 0.30, tg_scale, tg_offset, msg_off: moff, msg_len: mlen,
        };
        let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("pp"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("pbg"), layout: &self.p_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: k_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: sc_buf.as_entire_binding() },
            ],
        });
        let t0 = Instant::now();
        let mut max_cm = 0.0f64;
        let mut off = 0usize;
        while off < cands.len() {
            let cnt = (cands.len() - off).min(chunk_cands);
            p.cand_offset = off as u32; p.num_cands = cnt as u32;
            self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
            let n_wg = ((cnt as u32) + WG_SIZE - 1) / WG_SIZE;
            let tc = Instant::now();
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.p_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
            max_cm = max_cm.max(tc.elapsed().as_secs_f64() * 1000.0);
            off += cnt;
        }
        let sec = t0.elapsed().as_secs_f64().max(1e-9);
        let scores: Vec<f32> = self.read_buf(&sc_buf, cands.len());
        let evals = cands.len() as u64 * restarts as u64 * steps as u64;
        (sec, evals, max_cm, scores)
    }
}

fn rand_perm_packed(k: usize, rng: &mut u64) -> [u32; 6] {
    let mut o: Vec<u8> = (0..k as u8).collect();
    for i in (1..k).rev() {
        *rng = rng.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
        let j = ((*rng >> 33) as usize) % (i + 1);
        o.swap(i, j);
    }
    cpu_23a::pack_ord(&o)
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let lm_dir = args.get(1).map(|s| s.as_str()).unwrap_or("../../sortie20/hunt20a_wwi_domain_lm");
    let corp_p = args.get(2).map(|s| s.as_str()).unwrap_or("../../sortie20/hunt20b_gpu_forge_v3/hunt20b_corpora.json");
    pollster::block_on(run(lm_dir, corp_p));
}

async fn run(lm_dir: &str, corp_p: &str) {
    let gpu = Gpu23A::new().await;
    println!("GPU: {:?} | backend={:?}", gpu.info.name, gpu.info.backend);

    let man: serde_json::Value = serde_json::from_str(&fs::read_to_string(format!("{}/HUNT20A_MANIFEST.json", lm_dir)).unwrap()).unwrap();
    let meta = &man["language_models"]["nosp"]["wwi_de_nosp_tg_i8.bin"];
    let tg_sc = meta["scale"].as_f64().unwrap() as f32;
    let tg_off = meta["offset"].as_f64().unwrap() as f32;
    let (_dn_i8, dn_pk) = cpu_23a::load_i8_bin_packed(&format!("{}/wwi_de_nosp_tg_i8.bin", lm_dir));
    let dn_qg = cpu_23a::load_f32_bin(&format!("{}/wwi_de_nosp_qg_f32.bin", lm_dir), cpu_23a::QG_SIZE);
    let tg_buf = gpu.upload_u32("dn_i8", &dn_pk);
    println!("Loaded WWI LM [wwi_de_nosp]: scale={:.6} offset={:.6}", tg_sc, tg_off);

    let corp: Corpora = serde_json::from_str(&fs::read_to_string(corp_p).unwrap()).unwrap();
    let mar29_sol: Vec<Vec<u8>> = corp.adfgx_mar29_solved_control.msgs.iter().map(|m| cpu_23a::parse_adfgx_q(&m.ct)).collect();
    let mar29_k2: Vec<Vec<u8>> = corp.adfgx_mar29_key2.cts.iter().map(|s| cpu_23a::parse_adfgx_q(s)).collect();
    let mar13: Vec<Vec<u8>> = corp.adfgx_mar13_1918.cts.iter().map(|s| cpu_23a::parse_adfgx_q(s)).collect();
    let m29_ord: Vec<u8> = {
        let mut p: Vec<(usize, usize)> = corp.adfgx_mar29_solved_control.key_ranks_1based.iter().enumerate().map(|(i, &r)| (r, i)).collect();
        p.sort(); p.into_iter().map(|(_, i)| i as u8).collect()
    };

    let mut tot_s1_evals = 0u64;
    let mut tot_s2_evals = 0u64;
    let mut max_cm = 0.0f64;

    // 1. CALIBRATION (a): Plant true key among 19,999 random decoys -> prove GPU Stage 2 ranks TRUE KEY #1/20,000!
    println!("\n=== CALIB (a): PLANTED TRUE KEY + 19,999 DECOYS -> GPU DEEP POLYBIUS (4x1250=5,000 steps/cand) ===");
    let mut rng = 0x20262301u64;
    let mut planted = Vec::with_capacity(20_000);
    for _ in 0..20_000 { planted.push(rand_perm_packed(19, &mut rng)); }
    let true_slot = 13_337usize;
    planted[true_slot] = cpu_23a::pack_ord(&m29_ord);
    let (ps, pev, pcm, pscores) = gpu.run_gpu_polybius_batch(&mar29_sol, &tg_buf, tg_sc, tg_off, 19, &planted, 4, 1250, 2048, 42);
    tot_s2_evals += pev; max_cm = max_cm.max(pcm);
    let true_tg = pscores[true_slot];
    let rank = 1 + pscores.iter().filter(|&&x| x > true_tg).count();
    let mut order: Vec<(f32, usize)> = pscores.iter().enumerate().map(|(i, &s)| (s, i)).collect();
    order.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
    let top_c: Vec<(f32, [u32; 6])> = order.iter().take(64).map(|&(s, i)| (s, planted[i])).collect();
    let (bq, _btg, bord, bpts) = cpu_23a::stage3_qg_polish(&mar29_sol, 19, &top_c, &dn_qg, 777);
    let planted_exact = bord == m29_ord;
    println!("  Planted 20,000 cands: {:.2}s ({:.1}M poly evals/s, chunk={:.0}ms) true_slot={} true_tg={:.4} RANK={}/20000 top_tg={:.4} S3_QG={:.4} EXACT={}",
        ps, (pev as f64/ps)/1e6, pcm, true_slot, true_tg, rank, order[0].0, bq, planted_exact);
    println!("  pt0={}", bpts[0]);

    let cal_a = serde_json::json!({
        "n_cands": 20000, "restarts": 4, "steps": 1250, "poly_evals": pev, "sec": ps,
        "poly_eps": pev as f64/ps, "max_chunk_ms": pcm, "true_slot": true_slot,
        "true_tg": true_tg, "true_rank": rank, "top_tg": order[0].0,
        "stage3_qg": bq, "exact_key": planted_exact, "pts": bpts,
    });

    // 2. CALIBRATION (b): BLIND Stage 1 (top 20,000 unique) -> GPU Stage 2 (5,000 steps/cand) -> Stage 3 QG on POS_MAR29_5m_k19!
    println!("\n=== CALIB (b): BLIND 20,000-CANDIDATE GPU-FLIPPED PIPELINE ON POS_MAR29_5m_k19 ===");
    let (s1s, s1e, s1c, s1p) = gpu.collect_s1_20k(&mar29_sol, 19, 3, 16_384, 12_000, 1000);
    tot_s1_evals += s1e; max_cm = max_cm.max(s1c);
    let s1k: Vec<[u32; 6]> = s1p.iter().map(|r| r.1).collect();
    let (min_h, exact_in_s1) = cpu_23a::min_hamming_to_true(&s1k, 19, &m29_ord);
    let (s2s, s2e, s2c, s2sc) = gpu.run_gpu_polybius_batch(&mar29_sol, &tg_buf, tg_sc, tg_off, 19, &s1k, 4, 1250, 2048, 101);
    tot_s2_evals += s2e; max_cm = max_cm.max(s2c);
    let mut ord2: Vec<(f32, usize)> = s2sc.iter().enumerate().map(|(i, &s)| (s, i)).collect();
    ord2.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
    let top128: Vec<(f32, [u32; 6])> = ord2.iter().take(128).map(|&(s, i)| (s, s1k[i])).collect();
    let (bq2, btg2, bord2, bpts2) = cpu_23a::stage3_qg_polish(&mar29_sol, 19, &top128, &dn_qg, 888);
    let ex2 = bord2 == m29_ord;
    println!("  S1: {} uniq ({:.1}M, {:.2}s, {:.0}ms) min_hamming_to_true={}/19 exact_in_20k={:?}",
        s1k.len(), s1e as f64/1e6, s1s, s1c, min_h, exact_in_s1);
    println!("  S2+S3: {:.2}s ({:.1}M poly/s, {:.0}ms) topTG={:.4} S3_QG={:.4} EXACT={} pt0={}",
        s2s, (s2e as f64/s2s)/1e6, s2c, btg2, bq2, ex2, bpts2[0]);

    let cal_b = serde_json::json!({
        "s1_uniq": s1k.len(), "s1_evals": s1e, "s1_sec": s1s, "s1_max_chunk_ms": s1c,
        "min_hamming_to_true": min_h, "exact_in_s1_20k": exact_in_s1,
        "s2_evals": s2e, "s2_sec": s2s, "s2_eps": s2e as f64/s2s, "s2_max_chunk_ms": s2c,
        "top_tg": btg2, "stage3_qg": bq2, "exact_key": ex2, "pts": bpts2,
    });

    // 3. LIVE ASSAULTS: T5_MAR29_KEY2 (w=14,16..23) & T6_MAR13_ADFGX (w=15..23)
    println!("\n=== LIVE ASSAULT: GPU-FLIPPED 20,000-CANDIDATE DEEP POLYBIUS POLISH ===");
    let mut live_rows = Vec::new();
    for (tgt, ms, ks) in [
        ("T5_MAR29_KEY2", &mar29_k2, vec![14usize, 16, 17, 18, 19, 20, 21, 22, 23]),
        ("T6_MAR13_ADFGX", &mar13, (15usize..=23).collect()),
    ] {
        for k in ks {
            let (s1s, s1e, s1c, s1p) = gpu.collect_s1_20k(ms, k, 2, 16_384, 12_000, 2000 + k as u32 * 11);
            tot_s1_evals += s1e; max_cm = max_cm.max(s1c);
            let s1k: Vec<[u32; 6]> = s1p.iter().map(|r| r.1).collect();
            let (s2s, s2e, s2c, s2sc) = gpu.run_gpu_polybius_batch(ms, &tg_buf, tg_sc, tg_off, k, &s1k, 4, 1250, 2048, 3000 + k as u32);
            tot_s2_evals += s2e; max_cm = max_cm.max(s2c);
            let mut ordl: Vec<(f32, usize)> = s2sc.iter().enumerate().map(|(i, &s)| (s, i)).collect();
            ordl.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
            let top128: Vec<(f32, [u32; 6])> = ordl.iter().take(128).map(|&(s, i)| (s, s1k[i])).collect();
            let (bq, btg, _bord, bpts) = cpu_23a::stage3_qg_polish(ms, k, &top128, &dn_qg, 4000 + k as u64);
            println!("  [{:16} w={:2}] uniq={:5} S1={:.1}s S2={:.2}s ({:.0}ms) topTG={:.4} S3_QG={:.4} pt0={}",
                tgt, k, s1k.len(), s1s, s2s, s2c, btg, bq, &bpts[0][..bpts[0].len().min(48)]);
            let _ = std::io::stdout().flush();
            live_rows.push(serde_json::json!({
                "target": tgt, "k": k, "s1_uniq": s1k.len(), "s1_evals": s1e, "s1_sec": s1s, "s1_max_chunk_ms": s1c,
                "s2_evals": s2e, "s2_sec": s2s, "s2_eps": s2e as f64/s2s, "s2_max_chunk_ms": s2c,
                "top_tg": btg, "stage3_qg": bq, "pts": bpts,
            }));
        }
    }

    let out = serde_json::json!({
        "hardware": {
            "gpu_name": gpu.info.name, "backend": format!("{:?}", gpu.info.backend),
            "vendor_hex": format!("0x{:04x}", gpu.info.vendor), "device_hex": format!("0x{:04x}", gpu.info.device),
            "driver_info": gpu.info.driver_info,
            "total_s1_sa_evals": tot_s1_evals, "total_s2_polybius_evals": tot_s2_evals,
            "max_single_dispatch_chunk_ms": max_cm,
        },
        "calib_planted_20k": cal_a,
        "calib_blind_mar29_20k": cal_b,
        "live_20k": live_rows,
    });
    let mut f = File::create("strike2_gpu_polybius.json").unwrap();
    f.write_all(serde_json::to_string_pretty(&out).unwrap().as_bytes()).unwrap();
    println!("\nWROTE strike2_gpu_polybius.json | S1={} | S2={} | MAX_CHUNK={:.1}ms", tot_s1_evals, tot_s2_evals, max_cm);
}
