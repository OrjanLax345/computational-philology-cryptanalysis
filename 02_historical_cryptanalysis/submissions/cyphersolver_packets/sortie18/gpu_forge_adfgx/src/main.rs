mod cpu_stage2;

use bytemuck::{Pod, Zeroable};
use serde::Serialize;
use std::collections::HashSet;
use std::fs::File;
use std::io::Write;
use std::time::Instant;
use wgpu::util::DeviceExt;

const WG_SIZE: u32 = 64;
const MAX_CT: usize = 384;

// Real 13 March 1918 ADFGX intercepts (verified 4/4 "Not deciphered" in raw HTML)
// Lengths: [184, 66, 50, 82] = 382 chars = 191 pairs
const REAL_CTS: [&str; 4] = [
    "FGGXDDXDGXDXGDDGDDXXXFXAFAAFAXXXGAXXDXGAGFXFGXAFXXFAFXXGDFXDXAFFXGAAFAXGGAXXGDXDXGGFXFAGXADFXAADGGGDDGAGFFXGXDFGDGGGFFXDADFDAGFFDDDXDGDGGGDDGFDAFGXFFXDAGFGGDXGGGFFDAXAFDFDFXGFFXAFXGXXX",
    "AGAAGXXGDGXDAXAGDFAXAAGAGGXFAFXAXAAXDGXAADGAGDFXGGDAGFXGDXAFXGFGGF",
    "AGDAGGFDAGXAGAGDFGAGXDDGAFGADAFAGFAFXAGXDAGAXAGGFG",
    "AFADGFXGFGAGGFFDADFXFFGFDGFXXADGAGAFFGGDFADFAAGXDGAADAXAFDAGDGAXGGDXGDAXFADAFXGXAX",
];

// Same 4 German calibration plaintexts [92, 33, 25, 41] -> [184, 66, 50, 82] ADFGX chars as Hunt 12B
const CALIB_PTS: [&str; 4] = [
    "OBERSTLEUTNANTFREIHERRVDERGOLTZUNDMAJORGRAFJOLFSMEELTREFFENMITSTABAMACHTUNDZWANZIGSTENJULIIN",
    "ABNAHMEDESANGEKOMMENENTRANSPORTES",
    "FAHRENWEITERNACHTIFLISBEI",
    "GENERALSTABPOLITIKBERLINUNDANGRIFFGEGENWO",
];

const DE_QUAD_PATH: &str = "de_quad.bin";
const DE_NOSP_PATH: &str = "de_nosp_quad.bin";

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct Params {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    metric: u32,
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    t0: f32,
    t1: f32,
    total_pairs: f32,
    bi_weight: f32,
    msg_off: [u32; 4],
    msg_len: [u32; 4],
    msg_rows: [u32; 4],
    msg_rem: [u32; 4],
    do_init: u32,
    do_polish: u32,
    _pad0: u32,
    _pad1: u32,
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct ChainState {
    best_score: f32,
    best_ic: f32,
    best_aux: f32,
    cur_score: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: [u32; 6],
    best_ord: [u32; 6],
}

fn unpack_ord(packed: &[u32; 6], k: usize) -> Vec<u8> {
    let mut out = Vec::with_capacity(k);
    for i in 0..k {
        let w = packed[i >> 2];
        let sh = (i & 3) * 8;
        out.push(((w >> sh) & 0xff) as u8);
    }
    out
}

fn pack_ct(msgs: &[Vec<u8>], k: usize) -> ([u32; MAX_CT], [u32; 4], [u32; 4], [u32; 4], [u32; 4], f32) {
    let mut flat = [0u32; MAX_CT];
    let mut off = [0u32; 4];
    let mut len = [0u32; 4];
    let mut rows = [0u32; 4];
    let mut rem = [0u32; 4];
    let mut pos = 0usize;
    let mut pairs = 0usize;
    for (i, m) in msgs.iter().enumerate() {
        off[i] = pos as u32;
        len[i] = m.len() as u32;
        rows[i] = (m.len() / k) as u32;
        rem[i] = (m.len() % k) as u32;
        for &b in m {
            flat[pos] = b as u32;
            pos += 1;
        }
        pairs += m.len() / 2;
    }
    assert!(pos <= MAX_CT, "Total ciphertext > MAX_CT");
    (flat, off, len, rows, rem, pairs as f32)
}

fn plant_synthetic(pts: &[&str], k: usize, seed: u32) -> (Vec<Vec<u8>>, Vec<u8>, [u8; 25]) {
    let mut rng = cpu_stage2::Rng(seed);
    let mut alpha25 = [0u8; 25];
    let mut p = 0;
    for i in 0..26u8 {
        if i != 9 {
            alpha25[p] = i;
            p += 1;
        }
    }
    rng.shuffle_u8(&mut alpha25);
    let mut rmap = [0u8; 26];
    let mut cmap = [0u8; 26];
    for i in 0..25 {
        rmap[alpha25[i] as usize] = (i / 5) as u8;
        cmap[alpha25[i] as usize] = (i % 5) as u8;
    }
    rmap[9] = rmap[8];
    cmap[9] = cmap[8];

    let mut tord: Vec<u8> = (0..k as u8).collect();
    rng.shuffle_u8(&mut tord);

    let mut msgs = Vec::with_capacity(pts.len());
    for pt in pts {
        let mut inter = Vec::with_capacity(pt.len() * 2);
        for b in pt.bytes() {
            if b.is_ascii_uppercase() {
                let x = (b - b'A') as usize;
                inter.push(rmap[x]);
                inter.push(cmap[x]);
            }
        }
        let mut enc = vec![0u8; inter.len()];
        cpu_stage2::col_enc_u8(&inter, &tord, k, &mut enc);
        msgs.push(enc);
    }
    (msgs, tord, alpha25)
}

fn shuffle_msgs(msgs: &[Vec<u8>], seed: u32) -> Vec<Vec<u8>> {
    msgs.iter()
        .enumerate()
        .map(|(idx, m)| {
            let mut copy = m.clone();
            let mut rng = cpu_stage2::Rng(seed.wrapping_mul(1009).wrapping_add((idx as u32 + 1) * 7919));
            rng.shuffle_u8(&mut copy);
            copy
        })
        .collect()
}

struct GpuCtx {
    device: wgpu::Device,
    queue: wgpu::Queue,
    adapter_info: wgpu::AdapterInfo,
    limits: wgpu::Limits,
    bgl: wgpu::BindGroupLayout,
    adfgx_pipe: wgpu::ComputePipeline,
    probe_pipe: wgpu::ComputePipeline,
    probe_bgl: wgpu::BindGroupLayout,
}

impl GpuCtx {
    async fn new() -> Self {
        let instance = wgpu::Instance::new({
            let mut desc = wgpu::InstanceDescriptor::new_without_display_handle();
            desc.backends = wgpu::Backends::VULKAN;
            desc
        });
        let adapter = instance
            .request_adapter(&wgpu::RequestAdapterOptions {
                power_preference: wgpu::PowerPreference::HighPerformance,
                compatible_surface: None,
                force_fallback_adapter: false,
                apply_limit_buckets: false,
            })
            .await
            .expect("No Vulkan GPU adapter found");
        let adapter_info = adapter.get_info();
        let limits = adapter.limits();
        let (device, queue) = adapter
            .request_device(&wgpu::DeviceDescriptor {
                label: Some("rx5700xt_forge"),
                required_features: wgpu::Features::empty(),
                required_limits: limits.clone(),
                memory_hints: wgpu::MemoryHints::Performance,
                ..Default::default()
            })
            .await
            .expect("request_device failed");

        // Probe pipeline
        let probe_shader = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("probe_wgsl"),
            source: wgpu::ShaderSource::Wgsl(include_str!("probe.wgsl").into()),
        });
        let probe_bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("probe_bgl"),
            entries: &[
                wgpu::BindGroupLayoutEntry {
                    binding: 0,
                    visibility: wgpu::ShaderStages::COMPUTE,
                    ty: wgpu::BindingType::Buffer {
                        ty: wgpu::BufferBindingType::Storage { read_only: true },
                        has_dynamic_offset: false,
                        min_binding_size: None,
                    },
                    count: None,
                },
                wgpu::BindGroupLayoutEntry {
                    binding: 1,
                    visibility: wgpu::ShaderStages::COMPUTE,
                    ty: wgpu::BindingType::Buffer {
                        ty: wgpu::BufferBindingType::Storage { read_only: false },
                        has_dynamic_offset: false,
                        min_binding_size: None,
                    },
                    count: None,
                },
            ],
        });
        let probe_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("probe_pl"),
            bind_group_layouts: &[Some(&probe_bgl)],
            immediate_size: 0,
        });
        let probe_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("probe_pipe"),
            layout: Some(&probe_pl),
            module: &probe_shader,
            entry_point: Some("main"),
            compilation_options: Default::default(),
            cache: None,
        });

        // ADFGX SA pipeline
        let adfgx_shader = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("adfgx_wgsl"),
            source: wgpu::ShaderSource::Wgsl(include_str!("adfgx.wgsl").into()),
        });
        let bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("adfgx_bgl"),
            entries: &[
                wgpu::BindGroupLayoutEntry {
                    binding: 0,
                    visibility: wgpu::ShaderStages::COMPUTE,
                    ty: wgpu::BindingType::Buffer {
                        ty: wgpu::BufferBindingType::Uniform,
                        has_dynamic_offset: false,
                        min_binding_size: None,
                    },
                    count: None,
                },
                wgpu::BindGroupLayoutEntry {
                    binding: 1,
                    visibility: wgpu::ShaderStages::COMPUTE,
                    ty: wgpu::BindingType::Buffer {
                        ty: wgpu::BufferBindingType::Storage { read_only: true },
                        has_dynamic_offset: false,
                        min_binding_size: None,
                    },
                    count: None,
                },
                wgpu::BindGroupLayoutEntry {
                    binding: 2,
                    visibility: wgpu::ShaderStages::COMPUTE,
                    ty: wgpu::BindingType::Buffer {
                        ty: wgpu::BufferBindingType::Storage { read_only: false },
                        has_dynamic_offset: false,
                        min_binding_size: None,
                    },
                    count: None,
                },
            ],
        });
        let pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("adfgx_pl"),
            bind_group_layouts: &[Some(&bgl)],
            immediate_size: 0,
        });
        let adfgx_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("adfgx_pipe"),
            layout: Some(&pl),
            module: &adfgx_shader,
            entry_point: Some("main"),
            compilation_options: Default::default(),
            cache: None,
        });

        Self {
            device,
            queue,
            adapter_info,
            limits,
            bgl,
            adfgx_pipe,
            probe_pipe,
            probe_bgl,
        }
    }

    fn run_probe(&self) -> (usize, usize, f64) {
        let n: usize = 16_384;
        let input: Vec<u32> = (0..n as u32)
            .map(|i| i.wrapping_mul(1_315_423_911) ^ 0xDEAD_BEEF)
            .collect();
        let input_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("probe_in"),
            contents: bytemuck::cast_slice(&input),
            usage: wgpu::BufferUsages::STORAGE,
        });
        let output_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("probe_out"),
            size: (n * 4) as u64,
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
            mapped_at_creation: false,
        });
        let staging_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("probe_stage"),
            size: (n * 4) as u64,
            usage: wgpu::BufferUsages::MAP_READ | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("probe_bg"),
            layout: &self.probe_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: input_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: output_buf.as_entire_binding() },
            ],
        });
        let t0 = Instant::now();
        let mut enc = self.device.create_command_encoder(&Default::default());
        {
            let mut pass = enc.begin_compute_pass(&Default::default());
            pass.set_pipeline(&self.probe_pipe);
            pass.set_bind_group(0, &bg, &[]);
            pass.dispatch_workgroups((n as u32) / WG_SIZE, 1, 1);
        }
        enc.copy_buffer_to_buffer(&output_buf, 0, &staging_buf, 0, (n * 4) as u64);
        self.queue.submit(Some(enc.finish()));
        let slice = staging_buf.slice(..);
        let (tx, rx) = std::sync::mpsc::channel();
        slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
        self.device.poll(wgpu::PollType::wait_indefinitely()).expect("poll failed");
        rx.recv().unwrap().expect("map failed");
        let data = slice.get_mapped_range().expect("get_mapped_range failed");
        let got: &[u32] = bytemuck::cast_slice(&data);
        let mut mismatches = 0usize;
        for i in 0..n {
            let mut x = input[i].wrapping_mul(747_796_405).wrapping_add(2_891_336_453);
            x = ((x >> ((x >> 28) + 4)) ^ x).wrapping_mul(277_803_737);
            x = (x >> 22) ^ x;
            let expected = x ^ (i as u32).wrapping_mul(0x9e37_79b9);
            if got[i] != expected {
                mismatches += 1;
            }
        }
        let ms = t0.elapsed().as_secs_f64() * 1000.0;
        drop(data);
        staging_buf.unmap();
        (n, mismatches, ms)
    }

    /// Runs `waves` independent batches of `chains_per_wave` chains, each running `total_iters` SA steps
    /// in chunks of `chunk_iters` (TDR-safe!). Returns (elapsed_sec, total_evals, max_chunk_ms, top_unique_cands).
    #[allow(clippy::too_many_arguments)]
    fn run_adfgx_sa(
        &self,
        msgs: &[Vec<u8>],
        k: usize,
        metric: u32,
        bi_weight: f32,
        waves: usize,
        chains_per_wave: u32,
        total_iters: u32,
        chunk_iters: u32,
        base_seed: u32,
        do_polish: bool,
        top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, f32, Vec<u8>)>) {
        let (ct_flat, msg_off, msg_len, msg_rows, msg_rem, total_pairs) = pack_ct(msgs, k);
        let ct_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("ct_buf"),
            contents: bytemuck::cast_slice(&ct_flat),
            usage: wgpu::BufferUsages::STORAGE,
        });
        let chain_bytes = (chains_per_wave as usize) * std::mem::size_of::<ChainState>();
        let chain_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("chain_buf"),
            size: chain_bytes as u64,
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
            mapped_at_creation: false,
        });
        let staging_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("staging_buf"),
            size: chain_bytes as u64,
            usage: wgpu::BufferUsages::MAP_READ | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });
        let param_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("param_buf"),
            size: std::mem::size_of::<Params>() as u64,
            usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("adfgx_bg"),
            layout: &self.bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: param_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: chain_buf.as_entire_binding() },
            ],
        });

        let (t0_sa, t1_sa) = match metric {
            0 => (0.004f32, 0.0001f32),
            1 => (0.020f32, 0.0005f32),
            _ => (0.080f32, 0.0010f32),
        };
        let workgroups = chains_per_wave.div_ceil(WG_SIZE);

        let mut all_top: Vec<(f32, f32, Vec<u8>)> = Vec::new();
        let mut seen: HashSet<Vec<u8>> = HashSet::new();
        let mut max_chunk_ms = 0.0f64;
        let t_all = Instant::now();

        for wave in 0..waves {
            let wave_seed = base_seed.wrapping_add((wave as u32).wrapping_mul(1_000_003));
            let mut step = 0u32;
            while step < total_iters || (step == 0 && total_iters == 0) {
                let iters = if total_iters == 0 {
                    0
                } else {
                    chunk_iters.min(total_iters - step)
                };
                let is_init = if step == 0 { 1u32 } else { 0u32 };
                let is_last = step + iters >= total_iters;
                let polish_flag = if is_last && do_polish { 1u32 } else { 0u32 };
                let p = Params {
                    k: k as u32,
                    iters,
                    step_offset: step,
                    total_iters: total_iters.max(1),
                    metric,
                    num_msgs: msgs.len() as u32,
                    num_chains: chains_per_wave,
                    seed: wave_seed,
                    t0: t0_sa,
                    t1: t1_sa,
                    total_pairs,
                    bi_weight,
                    msg_off,
                    msg_len,
                    msg_rows,
                    msg_rem,
                    do_init: is_init,
                    do_polish: polish_flag,
                    _pad0: 0,
                    _pad1: 0,
                };
                self.queue.write_buffer(&param_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                {
                    let mut pass = enc.begin_compute_pass(&Default::default());
                    pass.set_pipeline(&self.adfgx_pipe);
                    pass.set_bind_group(0, &bg, &[]);
                    pass.dispatch_workgroups(workgroups, 1, 1);
                }
                if is_last {
                    enc.copy_buffer_to_buffer(&chain_buf, 0, &staging_buf, 0, chain_bytes as u64);
                }
                self.queue.submit(Some(enc.finish()));
                self.device.poll(wgpu::PollType::wait_indefinitely()).expect("chunk poll failed");
                let cm = tc.elapsed().as_secs_f64() * 1000.0;
                if cm > max_chunk_ms {
                    max_chunk_ms = cm;
                }
                step += iters;
                if total_iters == 0 {
                    break;
                }
            }

            // Read back wave results
            let slice = staging_buf.slice(..);
            let (tx, rx) = std::sync::mpsc::channel();
            slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
            self.device.poll(wgpu::PollType::wait_indefinitely()).expect("readback poll failed");
            rx.recv().unwrap().expect("map failed");
            let raw = slice.get_mapped_range().expect("get_mapped_range failed");
            let states: &[ChainState] = bytemuck::cast_slice(&raw);

            // Sort indices by best_score descending (only inspect top candidates to deduplicate cleanly)
            let mut idxs: Vec<usize> = (0..states.len()).collect();
            idxs.sort_unstable_by(|&a, &b| {
                states[b]
                    .best_score
                    .partial_cmp(&states[a].best_score)
                    .unwrap_or(std::cmp::Ordering::Equal)
            });
            let scan_lim = idxs.len().min(top_n.saturating_mul(8).max(256));
            for &idx in &idxs[..scan_lim] {
                let st = &states[idx];
                let ord = unpack_ord(&st.best_ord, k);
                if seen.insert(ord.clone()) {
                    all_top.push((st.best_score, st.best_ic, ord));
                }
                if all_top.len() >= top_n * 3 {
                    break;
                }
            }
            drop(raw);
            staging_buf.unmap();
        }

        all_top.sort_unstable_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        all_top.truncate(top_n);
        let dt = t_all.elapsed().as_secs_f64();
        let evals = (waves as u64) * (chains_per_wave as u64) * (total_iters as u64);
        (dt, evals, max_chunk_ms, all_top)
    }
}

#[derive(Serialize)]
struct BenchRow {
    k: usize,
    gpu_chains: u32,
    gpu_iters: u32,
    gpu_evals: u64,
    gpu_sec: f64,
    gpu_evals_per_sec: f64,
    gpu_max_chunk_ms: f64,
    gpu_best_ic: f32,
    cpu_chains: usize,
    cpu_iters: usize,
    cpu_evals: u64,
    cpu_sec: f64,
    cpu_evals_per_sec: f64,
    cpu_best_ic: f32,
    speedup_gpu_over_cpu: f64,
}

#[derive(Serialize)]
struct AttackRow {
    label: String,
    k: usize,
    metric: u32,
    chains: u64,
    iters_per_chain: u32,
    total_evals: u64,
    gpu_sec: f64,
    stage2_sec: f64,
    max_chunk_ms: f64,
    top_score: f32,
    top_ic: f32,
    selected_ic: f32,
    selected_bigram_ic: f64,
    selected_de25_ll: f64,
    best_qg: f64,
    true_ic: Option<f64>,
    true_bigram_ic: Option<f64>,
    true_qg: Option<f64>,
    exact_key_match: Option<bool>,
    key_1based: Vec<u8>,
    pts: Vec<String>,
    roundtrip_exact: usize,
    roundtrip_total: usize,
}

#[derive(Serialize)]
struct NullRow {
    seed: u32,
    k: usize,
    top_ic: f32,
    gpu_sec: f64,
    max_chunk_ms: f64,
}

#[derive(Serialize)]
struct RawReport {
    adapter_name: String,
    adapter_backend: String,
    adapter_device_type: String,
    adapter_vendor: u32,
    adapter_device: u32,
    adapter_driver: String,
    adapter_driver_info: String,
    max_workgroup_storage_size: u32,
    probe_n: usize,
    probe_mismatches: usize,
    probe_ms: f64,
    parity_max_abs_diff: f32,
    parity_checked_keys: usize,
    real_ct_lengths: Vec<usize>,
    benchmarks: Vec<BenchRow>,
    calibration: Vec<AttackRow>,
    real_assault_metric0: Vec<AttackRow>,
    real_assault_metric1: Vec<AttackRow>,
    null10_metric0: Vec<NullRow>,
}

fn check_gpu_parity(ctx: &GpuCtx, msgs: &[Vec<u8>]) -> (usize, f32) {
    let mut max_diff = 0.0f32;
    let mut checked = 0usize;
    let msg_refs: Vec<&[u8]> = msgs.iter().map(|v| v.as_slice()).collect();
    for &k in &[10usize, 14, 16, 17, 19, 21, 23] {
        let (_dt, _ev, _cm, cands) = ctx.run_adfgx_sa(
            msgs, k, 0, 0.0, 1, 64, 0, 0, 12345 + k as u32, false, 64,
        );
        for &(_sc, gpu_ic, ref ord) in &cands {
            let cpu_ic = cpu_stage2::eval_trans_ic_fast(&msg_refs, ord, k);
            let diff = (gpu_ic - cpu_ic).abs();
            if diff > max_diff {
                max_diff = diff;
            }
            checked += 1;
        }
    }
    println!("GPU/CPU PARITY CHECK: checked={} keys, max_abs_diff={:.2e}", checked, max_diff);
    assert!(max_diff < 1e-5, "GPU/CPU IC parity failed: {}", max_diff);
    (checked, max_diff)
}

fn load_qg_path() -> &'static str {
    if std::path::Path::new(DE_QUAD_PATH).exists() {
        DE_QUAD_PATH
    } else {
        DE_NOSP_PATH
    }
}

fn run_attack_row(
    ctx: &GpuCtx,
    msgs: &[Vec<u8>],
    label: &str,
    k: usize,
    metric: u32,
    bi_weight: f32,
    waves: usize,
    chains_per_wave: u32,
    total_iters: u32,
    chunk_iters: u32,
    seed: u32,
    top_n: usize,
    qg: &[f32],
    sa_restarts: usize,
    sa_iters: usize,
    true_ord: Option<&[u8]>,
    true_pts: Option<&[&str]>,
) -> AttackRow {
    let (gpu_sec, total_evals, max_chunk_ms, cands) = ctx.run_adfgx_sa(
        msgs, k, metric, bi_weight, waves, chains_per_wave, total_iters, chunk_iters, seed, true, top_n,
    );
    let top_score = cands[0].0;
    let top_ic = cands[0].1;

    let t2 = Instant::now();
    let (best_qg, _idx, sel_ic, sel_bi, sel_ll, sel_ord, pts, mp) =
        cpu_stage2::stage2_decode_top(msgs, k, &cands, qg, seed ^ 0x5A5A_5A5A, sa_restarts, sa_iters);
    let stage2_sec = t2.elapsed().as_secs_f64();

    let (rt_ok, rt_tot) = cpu_stage2::verify_roundtrip(msgs, &pts, &sel_ord, k, &mp);

    let (true_ic, true_bi, true_qg, exact_match) = if let Some(to) = true_ord {
        let (tic, tbi, _tne, _tll) = cpu_stage2::eval_trans_all_metrics(msgs, to, k);
        let tqg = true_pts.map(|tps| {
            // Compute quadgram score directly on the true plaintexts
            let mut sum = 0.0f64;
            let mut w = 0usize;
            for pt in tps {
                let bytes: Vec<usize> = pt.bytes().filter(|b| b.is_ascii_uppercase()).map(|b| (b - b'A') as usize).collect();
                if bytes.len() < 4 { continue; }
                let mut h = (bytes[0] * 26 + bytes[1]) * 26 + bytes[2];
                for &ch in &bytes[3..] {
                    h = (h * 26 + ch) % cpu_stage2::QSIZE;
                    sum += qg[h] as f64;
                    w += 1;
                }
            }
            sum / w.max(1) as f64
        });
        (Some(tic), Some(tbi), tqg, Some(sel_ord == to))
    } else {
        (None, None, None, None)
    };

    let key_1based: Vec<u8> = sel_ord.iter().map(|&x| x + 1).collect();
    println!(
        "  [{}] k={:2} m={} {}ch x {}it ({:.2}M) gpu={:.2}s ({:.1}M/s) chunk={:.0}ms st2={:.2}s topIC={:.4} selIC={:.4} biIC={:.5} QG={:.4} rt={}/{}",
        label, k, metric, (waves as u64 * chains_per_wave as u64), total_iters,
        total_evals as f64 / 1e6, gpu_sec, (total_evals as f64 / gpu_sec) / 1e6,
        max_chunk_ms, stage2_sec, top_ic, sel_ic, sel_bi, best_qg, rt_ok, rt_tot
    );
    let _ = std::io::stdout().flush();

    AttackRow {
        label: label.to_string(),
        k,
        metric,
        chains: waves as u64 * chains_per_wave as u64,
        iters_per_chain: total_iters,
        total_evals,
        gpu_sec,
        stage2_sec,
        max_chunk_ms,
        top_score,
        top_ic,
        selected_ic: sel_ic,
        selected_bigram_ic: sel_bi,
        selected_de25_ll: sel_ll,
        best_qg,
        true_ic,
        true_bigram_ic: true_bi,
        true_qg,
        exact_key_match: exact_match,
        key_1based,
        pts,
        roundtrip_exact: rt_ok,
        roundtrip_total: rt_tot,
    }
}

fn shuffle_msgs_adj_matched(msgs: &[Vec<u8>], seed: u32) -> Vec<Vec<u8>> {
    msgs.iter()
        .enumerate()
        .map(|(idx, m)| {
            let target_adj = m.windows(2).filter(|w| w[0] == w[1]).count();
            let mut copy = m.clone();
            let mut rng = cpu_stage2::Rng(seed.wrapping_mul(1307).wrapping_add((idx as u32 + 1) * 8191));
            // Rejection-free MCMC / greedy exact-match swap keeping exact multiset & hitting exact adj_same
            rng.shuffle_u8(&mut copy);
            let mut cur_adj = copy.windows(2).filter(|w| w[0] == w[1]).count();
            let n = copy.len();
            let mut steps = 0usize;
            while cur_adj != target_adj && steps < 50_000 {
                steps += 1;
                let a = (rng.next_u32() as usize) % n;
                let b = (rng.next_u32() as usize) % n;
                if a == b || copy[a] == copy[b] {
                    continue;
                }
                copy.swap(a, b);
                let new_adj = copy.windows(2).filter(|w| w[0] == w[1]).count();
                if new_adj.abs_diff(target_adj) <= cur_adj.abs_diff(target_adj) {
                    cur_adj = new_adj;
                } else {
                    copy.swap(a, b);
                }
            }
            // Randomize further while strictly preserving adj_same == target_adj
            for _ in 0..5_000 {
                let a = (rng.next_u32() as usize) % n;
                let b = (rng.next_u32() as usize) % n;
                if a == b || copy[a] == copy[b] {
                    continue;
                }
                copy.swap(a, b);
                let new_adj = copy.windows(2).filter(|w| w[0] == w[1]).count();
                if new_adj == target_adj {
                    cur_adj = new_adj;
                } else {
                    copy.swap(a, b);
                }
            }
            assert_eq!(cur_adj, target_adj, "Failed to match adj_same");
            copy
        })
        .collect()
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mode = args.get(1).map(|s| s.as_str()).unwrap_or("probe");
    pollster::block_on(async_main(mode));
}

async fn async_main(mode: &str) {
    let ctx = GpuCtx::new().await;
    let info = &ctx.adapter_info;
    println!(
        "GPU SELECTED: {:?} | backend={:?} | type={:?} | vendor=0x{:04x} device=0x{:04x} | driver={:?} ({:?})",
        info.name, info.backend, info.device_type, info.vendor, info.device, info.driver, info.driver_info
    );
    println!(
        "LIMITS: max_wg_x={} max_wg_storage={}B max_storage_buf={}B",
        ctx.limits.max_compute_workgroup_size_x,
        ctx.limits.max_compute_workgroup_storage_size,
        ctx.limits.max_storage_buffer_binding_size
    );

    let (probe_n, probe_mismatches, probe_ms) = ctx.run_probe();
    println!("VRAM PROBE: n={} mismatches={} elapsed={:.2}ms", probe_n, probe_mismatches, probe_ms);
    assert_eq!(probe_mismatches, 0, "VRAM probe failed!");
    if mode == "probe" {
        return;
    }

    let real_msgs: Vec<Vec<u8>> = REAL_CTS.iter().map(|s| cpu_stage2::parse_adfgx(s)).collect();
    let real_lens: Vec<usize> = real_msgs.iter().map(|m| m.len()).collect();
    println!("REAL 1918-03-13 CT lengths: {:?} (total {} chars)", real_lens, real_lens.iter().sum::<usize>());
    assert_eq!(real_lens, vec![184, 66, 50, 82]);

    let (parity_checked, parity_diff) = check_gpu_parity(&ctx, &real_msgs);
    if mode == "parity" {
        return;
    }

    if mode == "adjnull" {
        let qg = cpu_stage2::load_quadgrams(load_qg_path());
        println!("\n=== REAL 13 MAR 1918 (metric=2 pure NegEnt, k=17,19,21,23,24) ===");
        let mut real_m2 = Vec::new();
        for &k in &[17usize, 19, 21, 23, 24] {
            let row = run_attack_row(
                &ctx, &real_msgs, "REAL_M2", k, 2, 0.0,
                1, 65_536, 30_000, 1_000, 20264000 + k as u32,
                256, &qg, 12, 12_000, None, None,
            );
            real_m2.push(row);
        }
        println!("\n=== 10-SEED ADJ_SAME-MATCHED NULL CONTROL (exact [39,8,3,9] lag-1 repeats, df=9, 65536x30k) ===");
        let mut adjnull10 = Vec::new();
        for s_idx in 0..10u32 {
            let seed = 201 + s_idx;
            let shuf = shuffle_msgs_adj_matched(&real_msgs, seed);
            for &k in &[17usize, 19, 21, 23] {
                let (dt, _ev, max_cm, cands) = ctx.run_adfgx_sa(
                    &shuf, k, 0, 0.0, 1, 65_536, 30_000, 1_000,
                    20265000 + seed * 37 + k as u32, true, 16,
                );
                println!("  [ADJNULL seed={}] k={:2} topIC={:.4} dt={:.2}s max_chunk={:.0}ms", seed, k, cands[0].1, dt, max_cm);
                let _ = std::io::stdout().flush();
                adjnull10.push(NullRow { seed, k, top_ic: cands[0].1, gpu_sec: dt, max_chunk_ms: max_cm });
            }
        }
        let out_obj = serde_json::json!({
            "real_m2": real_m2,
            "adjnull10_metric0": adjnull10,
        });
        let mut f = File::create("gpu_adjnull.json").unwrap();
        f.write_all(serde_json::to_string_pretty(&out_obj).unwrap().as_bytes()).unwrap();
        println!("\nWROTE gpu_adjnull.json");
        return;
    }

    // Benchmark GPU vs 24-core Ryzen 9 3900X CPU (same SA kernel, pure IC)
    let mut benchmarks = Vec::new();
    println!("\n=== BENCHMARK: RX 5700 XT GPU vs 24-core Ryzen 9 3900X CPU ===");
    for &k in &[17usize, 19, 21, 23] {
        let gpu_chains = 65_536u32;
        let gpu_iters = 2_000u32;
        let gpu_chunk = 500u32;
        // Warmup short dispatch once on first k
        if k == 17 {
            let _ = ctx.run_adfgx_sa(&real_msgs, k, 0, 0.0, 1, 1024, 200, 200, 7, false, 8);
        }
        let (gpu_sec, gpu_evals, max_cm, cands) = ctx.run_adfgx_sa(
            &real_msgs, k, 0, 0.0, 1, gpu_chains, gpu_iters, gpu_chunk, 42 + k as u32, false, 16,
        );
        let gpu_eps = gpu_evals as f64 / gpu_sec;

        let cpu_chains = 480usize;
        let cpu_iters = 20_000usize;
        let (cpu_sec, cpu_evals, cpu_best) = cpu_stage2::bench_cpu_sa(&real_msgs, k, cpu_chains, cpu_iters);
        let cpu_eps = cpu_evals as f64 / cpu_sec;
        let speedup = gpu_eps / cpu_eps;
        println!(
            "  k={:2}: GPU {:.1}M evals/s ({:.2}s, max_chunk={:.0}ms, topIC={:.4}) | CPU-24t {:.1}M evals/s ({:.2}s, topIC={:.4}) | SPEEDUP={:.2}x",
            k, gpu_eps / 1e6, gpu_sec, max_cm, cands[0].1, cpu_eps / 1e6, cpu_sec, cpu_best, speedup
        );
        benchmarks.push(BenchRow {
            k,
            gpu_chains,
            gpu_iters,
            gpu_evals,
            gpu_sec,
            gpu_evals_per_sec: gpu_eps,
            gpu_max_chunk_ms: max_cm,
            gpu_best_ic: cands[0].1,
            cpu_chains,
            cpu_iters,
            cpu_evals,
            cpu_sec,
            cpu_evals_per_sec: cpu_eps,
            cpu_best_ic: cpu_best,
            speedup_gpu_over_cpu: speedup,
        });
    }
    if mode == "bench" {
        let mut f = File::create("bench_raw.json").unwrap();
        f.write_all(serde_json::to_string_pretty(&benchmarks).unwrap().as_bytes()).unwrap();
        return;
    }

    let qg_path = load_qg_path();
    println!("\nLoading German quadgrams: {}", qg_path);
    let qg = cpu_stage2::load_quadgrams(qg_path);

    // Budget parameters (tuned cleanly for TDR-safe ~100-400ms chunks; configurable via env/mode)
    let (cal_waves, cal_ch, cal_it, cal_chunk, real_waves, real_ch, real_it, real_chunk, top_n, sa_r, sa_i) =
        if mode == "quick" {
            (1usize, 8_192u32, 4_000u32, 1_000u32, 1usize, 8_192u32, 4_000u32, 1_000u32, 64usize, 12usize, 12_000usize)
        } else {
            // FULL SORTIE 18 RX 5700 XT BUDGET (~230-245M evals/s, ~270ms TDR-safe chunks):
            //   Calibration: 65,536 chains x 20,000 iters = 1.31B evals/width (~13.6x Hunt 12B's restarts!)
            //   Real + 10-seed null: 65,536 chains x 30,000 iters = 1.97B evals/width (6.8x Hunt 12B's evals!)
            (1usize, 65_536u32, 20_000u32, 1_000u32, 1usize, 65_536u32, 30_000u32, 1_000u32, 256usize, 12usize, 12_000usize)
        };

    // 1. SYNTHETIC CALIBRATION FIRST (k = 14, 16, 17, 19, 21)
    let mut calibration = Vec::new();
    println!("\n=== SYNTHETIC CALIBRATION [184, 66, 50, 82] (metric=0 IC & metric=1 IC+NegEnt) ===");
    for &k in &[14usize, 16, 17, 19, 21] {
        let (syn_msgs, true_ord, _sq) = plant_synthetic(&CALIB_PTS, k, 20260313 + (k as u32) * 97);
        let r0 = run_attack_row(
            &ctx, &syn_msgs, "CALIB_M0", k, 0, 0.0,
            cal_waves, cal_ch, cal_it, cal_chunk, 20261800 + k as u32,
            top_n, &qg, sa_r, sa_i, Some(&true_ord), Some(&CALIB_PTS),
        );
        calibration.push(r0);
        let r1 = run_attack_row(
            &ctx, &syn_msgs, "CALIB_M1", k, 1, 0.05,
            cal_waves, cal_ch, cal_it, cal_chunk, 20261900 + k as u32,
            top_n, &qg, sa_r, sa_i, Some(&true_ord), Some(&CALIB_PTS),
        );
        calibration.push(r1);
    }

    // 2. REAL 1918-03-13 ASSAULT (metric=0 pure IC across k=14..23, heavy on 17,19,21,23)
    let mut real_m0 = Vec::new();
    println!("\n=== REAL 13 MAR 1918 ASSAULT (metric=0 pure 25-sym IC) ===");
    for &k in &[14usize, 15, 16, 17, 18, 19, 20, 21, 22, 23] {
        let is_odd_hi = matches!(k, 17 | 19 | 21 | 23);
        let (wv, ch, it) = if is_odd_hi {
            (real_waves, real_ch, real_it)
        } else {
            (cal_waves, cal_ch, cal_it)
        };
        let row = run_attack_row(
            &ctx, &real_msgs, "REAL_M0", k, 0, 0.0,
            wv, ch, it, real_chunk, 20262000 + k as u32,
            top_n, &qg, sa_r, sa_i, None, None,
        );
        real_m0.push(row);
    }

    // 3. REAL 1918-03-13 ASSAULT (metric=1 composite IC + 0.05*NegEnt on k=17,19,21,23)
    let mut real_m1 = Vec::new();
    println!("\n=== REAL 13 MAR 1918 ASSAULT (metric=1 composite IC + 0.05*NegEnt) ===");
    for &k in &[17usize, 19, 21, 23] {
        let row = run_attack_row(
            &ctx, &real_msgs, "REAL_M1", k, 1, 0.05,
            real_waves, real_ch, real_it, real_chunk, 20262100 + k as u32,
            top_n, &qg, sa_r, sa_i, None, None,
        );
        real_m1.push(row);
    }

    // 4. 10-SEED SHUFFLED NULL CONTROL (exact same per-message A,D,F,G,X counts & EXACT SAME GPU budget!)
    let mut null10 = Vec::new();
    if mode != "nocontrol" {
        println!("\n=== 10-SEED SHUFFLED NULL CONTROL (df=9, k=17,19,21,23, metric=0) ===");
        let n_seeds = if mode == "quick" { 3u32 } else { 10u32 };
        for s_idx in 0..n_seeds {
            let seed = 101 + s_idx;
            let shuf = shuffle_msgs(&real_msgs, seed);
            for &k in &[17usize, 19, 21, 23] {
                let (dt, _ev, max_cm, cands) = ctx.run_adfgx_sa(
                    &shuf, k, 0, 0.0,
                    real_waves, real_ch, real_it, real_chunk,
                    20263000 + seed * 31 + k as u32, true, 16,
                );
                println!(
                    "  [NULL seed={}] k={:2} topIC={:.4} dt={:.2}s max_chunk={:.0}ms",
                    seed, k, cands[0].1, dt, max_cm
                );
                let _ = std::io::stdout().flush();
                null10.push(NullRow {
                    seed,
                    k,
                    top_ic: cands[0].1,
                    gpu_sec: dt,
                    max_chunk_ms: max_cm,
                });
            }
        }
    }

    let report = RawReport {
        adapter_name: info.name.clone(),
        adapter_backend: format!("{:?}", info.backend),
        adapter_device_type: format!("{:?}", info.device_type),
        adapter_vendor: info.vendor,
        adapter_device: info.device,
        adapter_driver: info.driver.clone(),
        adapter_driver_info: info.driver_info.clone(),
        max_workgroup_storage_size: ctx.limits.max_compute_workgroup_storage_size,
        probe_n,
        probe_mismatches,
        probe_ms,
        parity_max_abs_diff: parity_diff,
        parity_checked_keys: parity_checked,
        real_ct_lengths: real_lens,
        benchmarks,
        calibration,
        real_assault_metric0: real_m0,
        real_assault_metric1: real_m1,
        null10_metric0: null10,
    };

    let out_name = if mode == "quick" { "gpu_run_quick.json" } else { "gpu_run_full.json" };
    let mut f = File::create(out_name).expect("Cannot create output JSON");
    f.write_all(serde_json::to_string_pretty(&report).unwrap().as_bytes()).unwrap();
    println!("\nWROTE {}", out_name);
}
