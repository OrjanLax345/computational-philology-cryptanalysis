mod cpu_stage2;

use bytemuck::{Pod, Zeroable};
use serde::{Deserialize, Serialize};
use std::collections::HashSet;
use std::fs::{self, File};
use std::io::Write;
use std::time::Instant;
use wgpu::util::DeviceExt;

const WG_SIZE: u32 = 32;
const MAX_CT: usize = 400;

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct Params {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    mode: u32,
    n_nulls: u32,
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    use_bigram: u32,
    do_init: u32,
    do_polish: u32,
    t0: f32,
    t1: f32,
    _pad0: f32,
    _pad1: f32,
    msg_off: [[u32; 4]; 2],
    msg_len: [[u32; 4]; 2],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct ChainState {
    best_score: f32,
    cur_score: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: [u32; 6],
    best_ord: [u32; 6],
}

fn unpack_ord(packed: &[u32; 6], k: usize) -> Vec<u8> {
    (0..k)
        .map(|i| ((packed[i >> 2] >> ((i & 3) * 8)) & 0xff) as u8)
        .collect()
}

fn pack_ct(msgs: &[Vec<u8>]) -> ([u32; MAX_CT], [[u32; 4]; 2], [[u32; 4]; 2]) {
    let mut flat = [0u32; MAX_CT];
    let mut off = [[0u32; 4]; 2];
    let mut len = [[0u32; 4]; 2];
    let mut pos = 0usize;
    assert!(msgs.len() <= 8, "Too many messages");
    for (i, m) in msgs.iter().enumerate() {
        assert!(m.len() <= 272, "Single message exceeds wg_mid 272B cap: {}", m.len());
        off[i >> 2][i & 3] = pos as u32;
        len[i >> 2][i & 3] = m.len() as u32;
        for &b in m {
            flat[pos] = b as u32;
            pos += 1;
        }
    }
    assert!(pos <= MAX_CT, "Total CT len {} exceeds {}", pos, MAX_CT);
    (flat, off, len)
}

#[derive(Deserialize)]
struct CorporaFile {
    positive_controls: PosControls,
    targets: Targets,
}
#[derive(Deserialize)]
struct PosControls {
    key_dec21: KeyDec21,
    alachi_266: Alachi266,
}
#[derive(Deserialize)]
struct KeyDec21 {
    width: usize,
    nulls: usize,
    order_0based: Vec<u8>,
    parts: Vec<String>,
}
#[derive(Deserialize)]
struct Alachi266 {
    width: usize,
    nulls: usize,
    order_0based: Vec<u8>,
    ct: String,
}
#[derive(Deserialize)]
#[allow(non_snake_case)]
struct Targets {
    dec20_clean3: TargetSpec,
    dec20_4_raw: TargetSpec,
    dec20_4_dropP: TargetSpec,
    dec20_4_dropX: TargetSpec,
    shd_ghdh_fr3: TargetSpec,
    alachi_114: TargetSpec,
}
#[derive(Deserialize)]
struct TargetSpec {
    parts: Vec<String>,
}

struct GpuCtx {
    device: wgpu::Device,
    queue: wgpu::Queue,
    info: wgpu::AdapterInfo,
    limits: wgpu::Limits,
    bgl: wgpu::BindGroupLayout,
    pipe: wgpu::ComputePipeline,
}

impl GpuCtx {
    async fn new() -> Self {
        let instance = wgpu::Instance::new({
            let mut d = wgpu::InstanceDescriptor::new_without_display_handle();
            d.backends = wgpu::Backends::VULKAN;
            d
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
        let info = adapter.get_info();
        let limits = adapter.limits();
        let (device, queue) = adapter
            .request_device(&wgpu::DeviceDescriptor {
                label: Some("rx5700xt_ubchi"),
                required_features: wgpu::Features::empty(),
                required_limits: limits.clone(),
                memory_hints: wgpu::MemoryHints::Performance,
                ..Default::default()
            })
            .await
            .expect("request_device failed");

        let shader = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("ubchi_wgsl"),
            source: wgpu::ShaderSource::Wgsl(include_str!("ubchi.wgsl").into()),
        });
        let bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("ubchi_bgl"),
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
                        ty: wgpu::BufferBindingType::Storage { read_only: true },
                        has_dynamic_offset: false,
                        min_binding_size: None,
                    },
                    count: None,
                },
                wgpu::BindGroupLayoutEntry {
                    binding: 3,
                    visibility: wgpu::ShaderStages::COMPUTE,
                    ty: wgpu::BindingType::Buffer {
                        ty: wgpu::BufferBindingType::Storage { read_only: true },
                        has_dynamic_offset: false,
                        min_binding_size: None,
                    },
                    count: None,
                },
                wgpu::BindGroupLayoutEntry {
                    binding: 4,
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
            label: Some("ubchi_pl"),
            bind_group_layouts: &[Some(&bgl)],
            immediate_size: 0,
        });
        let pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("ubchi_pipe"),
            layout: Some(&pl),
            module: &shader,
            entry_point: Some("main"),
            compilation_options: Default::default(),
            cache: None,
        });

        Self { device, queue, info, limits, bgl, pipe }
    }

    #[allow(clippy::too_many_arguments)]
    fn run_sa(
        &self,
        msgs: &[Vec<u8>],
        bg_buf: &wgpu::Buffer,
        tg_buf: &wgpu::Buffer,
        k: usize,
        mode: u32,
        n_nulls: u32,
        use_bigram: bool,
        chains: u32,
        total_iters: u32,
        chunk_iters: u32,
        seed: u32,
        do_polish: bool,
        top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, Vec<u8>)>) {
        let (ct_flat, msg_off, msg_len) = pack_ct(msgs);
        let ct_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("ct_buf"),
            contents: bytemuck::cast_slice(&ct_flat),
            usage: wgpu::BufferUsages::STORAGE,
        });
        let chain_bytes = (chains as usize) * std::mem::size_of::<ChainState>();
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
            label: Some("ubchi_bg"),
            layout: &self.bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: param_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: bg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: chain_buf.as_entire_binding() },
            ],
        });

        let (t0_sa, t1_sa) = if use_bigram { (0.12f32, 0.002f32) } else { (0.28f32, 0.004f32) };
        let wgs = chains.div_ceil(WG_SIZE);
        let t_all = Instant::now();
        let mut max_chunk_ms = 0.0f64;
        let mut step = 0u32;

        while step < total_iters || (step == 0 && total_iters == 0) {
            let iters = if total_iters == 0 { 0 } else { chunk_iters.min(total_iters - step) };
            let is_init = if step == 0 { 1u32 } else { 0u32 };
            let is_last = step + iters >= total_iters;
            let p = Params {
                k: k as u32,
                iters,
                step_offset: step,
                total_iters: total_iters.max(1),
                mode,
                n_nulls,
                num_msgs: msgs.len() as u32,
                num_chains: chains,
                seed,
                use_bigram: u32::from(use_bigram),
                do_init: is_init,
                do_polish: u32::from(is_last && do_polish),
                t0: t0_sa,
                t1: t1_sa,
                _pad0: 0.0,
                _pad1: 0.0,
                msg_off,
                msg_len,
            };
            self.queue.write_buffer(&param_buf, 0, bytemuck::bytes_of(&p));
            let tc = Instant::now();
            let mut enc = self.device.create_command_encoder(&Default::default());
            {
                let mut pass = enc.begin_compute_pass(&Default::default());
                pass.set_pipeline(&self.pipe);
                pass.set_bind_group(0, &bg, &[]);
                pass.dispatch_workgroups(wgs, 1, 1);
            }
            if is_last {
                enc.copy_buffer_to_buffer(&chain_buf, 0, &staging_buf, 0, chain_bytes as u64);
            }
            self.queue.submit(Some(enc.finish()));
            self.device.poll(wgpu::PollType::wait_indefinitely()).expect("poll failed");
            let cm = tc.elapsed().as_secs_f64() * 1000.0;
            if cm > max_chunk_ms {
                max_chunk_ms = cm;
            }
            step += iters;
            if total_iters == 0 {
                break;
            }
        }

        let slice = staging_buf.slice(..);
        let (tx, rx) = std::sync::mpsc::channel();
        slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
        self.device.poll(wgpu::PollType::wait_indefinitely()).expect("map poll failed");
        rx.recv().unwrap().expect("map failed");
        let raw = slice.get_mapped_range().expect("get_mapped_range failed");
        let states: &[ChainState] = bytemuck::cast_slice(&raw);

        let mut idxs: Vec<usize> = (0..states.len()).collect();
        idxs.sort_unstable_by(|&a, &b| {
            states[b].best_score.partial_cmp(&states[a].best_score).unwrap_or(std::cmp::Ordering::Equal)
        });
        let mut seen = HashSet::new();
        let mut out = Vec::with_capacity(top_n);
        for &idx in idxs.iter().take((top_n * 8).max(256).min(idxs.len())) {
            let ord = unpack_ord(&states[idx].best_ord, k);
            if seen.insert(ord.clone()) {
                out.push((states[idx].best_score, ord));
            }
            if out.len() >= top_n {
                break;
            }
        }
        drop(raw);
        staging_buf.unmap();
        let dt = t_all.elapsed().as_secs_f64();
        let evals = (chains as u64) * (total_iters as u64);
        (dt, evals, max_chunk_ms, out)
    }

    fn upload_f32(&self, label: &str, data: &[f32]) -> wgpu::Buffer {
        self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some(label),
            contents: bytemuck::cast_slice(data),
            usage: wgpu::BufferUsages::STORAGE,
        })
    }
}

fn plant_synthetic(len_vec: &[usize], lm_stream_seed: u32, k: usize, n_nulls: usize, mode: u32, src_msgs: &[Vec<u8>]) -> (Vec<Vec<u8>>, Vec<u8>) {
    // Generate realistic German/French planted plaintexts directly from shuffled/rotated real German prose slice!
    // Wait: use deterministic realistic German military phrases matching exact message lengths!
    const DE_CORPUS: &[u8] = b"KAVALLERIEKORPSXFROMMELXGEHTXZWEIUNDZWANZIGSTENXNICHTXNACHXRZECZYCAXSONDERNXTOMASZOWXUEBERSCHREITETXDORTXPILICAXWIRKTXGEMEINSAMXMITXHEERESGRUPPEXDREIXAUFXSUEDUFERXZURXENTLASTUNGXUNDXSCHUTZXUNSERERXRECHTENXARMEEFLANKEXBALDXMITXVERBINDUNGAUFNEHMENXTAKTISCHESXHANDELNXUNDXUNTERKUNFTXABNAHMEDESANGEKOMMENENTRANSPORTESXERFORDERLICHXANGRIFFXGEGENXSTELLUNGXBEIXNORDENXUNDXSUEDENXOBERSTLEUTNANTXFREIHERRXDERXGOLTZXUNDXMAJORXGRAF";
    let mut rng = cpu_stage2::Rng(lm_stream_seed);
    let mut tord: Vec<u8> = (0..k as u8).collect();
    rng.shuffle_u8(&mut tord);
    let _ = src_msgs;
    let mut out = Vec::new();
    let mut cursor = (lm_stream_seed as usize) % 60;
    for &ct_len in len_vec {
        let pt_len = if mode == 0 { ct_len } else { ct_len - n_nulls };
        let mut pt = Vec::with_capacity(pt_len);
        for _ in 0..pt_len {
            pt.push(DE_CORPUS[cursor % DE_CORPUS.len()] - b'A');
            cursor += 1;
        }
        let ct = if mode == 0 {
            let mut e = vec![0u8; pt.len()];
            cpu_stage2::col_enc(&pt, &tord, k, &mut e);
            e
        } else {
            let nulls = vec![b'H' - b'A'; n_nulls];
            cpu_stage2::ubchi_enc_exact(&pt, &nulls, &tord, k)
        };
        out.push(ct);
    }
    (out, tord)
}

#[derive(Serialize)]
struct BenchRow {
    label: String,
    k: usize,
    mode: u32,
    n_nulls: u32,
    use_bigram: bool,
    gpu_evals: u64,
    gpu_sec: f64,
    gpu_evals_per_sec: f64,
    gpu_max_chunk_ms: f64,
    cpu_evals: u64,
    cpu_sec: f64,
    cpu_evals_per_sec: f64,
    speedup: f64,
}

#[derive(Serialize)]
struct RunRow {
    label: String,
    lm: String,
    k: usize,
    mode: u32,
    n_nulls: u32,
    use_bigram: bool,
    chains: u32,
    iters: u32,
    total_evals: u64,
    gpu_sec: f64,
    gpu_eps: f64,
    max_chunk_ms: f64,
    stage2_sec: f64,
    top_tg: f32,
    best_qg: f64,
    true_qg: Option<f64>,
    exact_key_match: Option<bool>,
    mc_mean: f64,
    mc_sd: f64,
    mc_z: f64,
    mc_beat_10k: usize,
    rt_exact: usize,
    rt_total: usize,
    key_order_0based: Vec<u8>,
    nulls: Vec<String>,
    pts: Vec<String>,
}

fn check_parity(
    ctx: &GpuCtx,
    msgs: &[Vec<u8>],
    bg: &[f32],
    tg: &[f32],
    bg_buf: &wgpu::Buffer,
    tg_buf: &wgpu::Buffer,
    label: &str,
) -> (usize, f32) {
    let mut max_diff = 0.0f32;
    let mut checked = 0usize;
    for &(k, mode, n_nulls, use_bg) in &[
        (14usize, 0u32, 0u32, false),
        (18, 1, 3, false),
        (18, 1, 3, true),
        (22, 1, 0, false),
    ] {
        if msgs.len() == 1 && msgs[0].len() == 266 && k != 22 {
            continue;
        }
        if msgs.len() > 1 && k == 22 && msgs[0].len() < 80 {
            continue;
        }
        let (_dt, _ev, _cm, cands) = ctx.run_sa(
            msgs, bg_buf, tg_buf, k, mode, n_nulls, use_bg, 64, 0, 0, 777 + k as u32, false, 64,
        );
        for &(gpu_sc, ref ord) in &cands {
            let cpu_sc = if use_bg {
                cpu_stage2::score_bg(msgs, ord, k, mode, n_nulls as usize, bg)
            } else {
                cpu_stage2::score_tg(msgs, ord, k, mode, n_nulls as usize, tg)
            };
            let diff = (gpu_sc - cpu_sc).abs();
            if diff > max_diff {
                max_diff = diff;
            }
            checked += 1;
        }
    }
    println!("PARITY [{}]: checked={} keys, max_abs_diff={:.2e}", label, checked, max_diff);
    assert!(max_diff < 1e-4, "GPU/CPU parity failed on {}: {}", label, max_diff);
    (checked, max_diff)
}

#[allow(clippy::too_many_arguments)]
fn run_stage(
    ctx: &GpuCtx,
    label: &str,
    lm_name: &str,
    msgs: &[Vec<u8>],
    bg_buf: &wgpu::Buffer,
    tg_buf: &wgpu::Buffer,
    qg: &[f32],
    k: usize,
    mode: u32,
    n_nulls: u32,
    use_bigram: bool,
    chains: u32,
    iters: u32,
    chunk_iters: u32,
    seed: u32,
    top_n: usize,
    true_ord: Option<&[u8]>,
    mc_trials: usize,
) -> RunRow {
    let (gpu_sec, total_evals, max_chunk_ms, cands) = ctx.run_sa(
        msgs, bg_buf, tg_buf, k, mode, n_nulls, use_bigram, chains, iters, chunk_iters, seed, true, top_n,
    );
    let gpu_eps = total_evals as f64 / gpu_sec;
    let t2 = Instant::now();
    let (best_qg, top_tg, best_ord, pts, nulls, rt_exact, rt_total) =
        cpu_stage2::stage2_polish_top(msgs, k, mode, n_nulls as usize, &cands, qg);
    let stage2_sec = t2.elapsed().as_secs_f64();

    let (true_qg, exact_key_match) = if let Some(to) = true_ord {
        let tq = cpu_stage2::score_qg(msgs, to, k, mode, n_nulls as usize, qg);
        (Some(tq), Some(best_ord == to))
    } else {
        (None, None)
    };

    let (mc_mean, mc_sd, mc_z, mc_beat_10k) = if mc_trials > 0 {
        cpu_stage2::mc_10k_random_keys(msgs, k, mode, n_nulls as usize, qg, best_qg, mc_trials, seed ^ 0xBEEF)
    } else {
        (0.0, 0.0, 0.0, 0)
    };

    let tag = match (exact_key_match, true_qg) {
        (Some(ex), Some(tq)) => format!(" trueQG={:.4} EXACT={}", tq, ex),
        _ => String::new(),
    };
    println!(
        "  [{}] k={:2} mode={} nulls={} {} {}ch x {}it ({:.1}M) gpu={:.2}s ({:.1}M/s) chunk={:.0}ms st2={:.2}s topTG={:.4} bestQG={:.4} Z={:+.2} ({}/{}) rt={}/{}{}",
        label, k, mode, n_nulls, if use_bigram { "BG" } else { "TG" },
        chains, iters, total_evals as f64 / 1e6, gpu_sec, gpu_eps / 1e6, max_chunk_ms, stage2_sec,
        top_tg, best_qg, mc_z, mc_beat_10k, mc_trials, rt_exact, rt_total, tag
    );
    let _ = std::io::stdout().flush();

    RunRow {
        label: label.to_string(),
        lm: lm_name.to_string(),
        k,
        mode,
        n_nulls,
        use_bigram,
        chains,
        iters,
        total_evals,
        gpu_sec,
        gpu_eps,
        max_chunk_ms,
        stage2_sec,
        top_tg,
        best_qg,
        true_qg,
        exact_key_match,
        mc_mean,
        mc_sd,
        mc_z,
        mc_beat_10k,
        rt_exact,
        rt_total,
        key_order_0based: best_ord,
        nulls,
        pts,
    }
}

fn main() {
    let mode_arg = std::env::args().nth(1).unwrap_or_else(|| "full".to_string());
    pollster::block_on(async_main(&mode_arg));
}

async fn async_main(run_mode: &str) {
    let ctx = GpuCtx::new().await;
    println!(
        "GPU SELECTED: {:?} | backend={:?} | type={:?} | vendor=0x{:04x} device=0x{:04x} | driver={:?} ({:?})",
        ctx.info.name, ctx.info.backend, ctx.info.device_type,
        ctx.info.vendor, ctx.info.device, ctx.info.driver, ctx.info.driver_info
    );
    println!(
        "LIMITS: max_wg_x={} max_wg_storage={}B",
        ctx.limits.max_compute_workgroup_size_x,
        ctx.limits.max_compute_workgroup_storage_size
    );

    let corpora: CorporaFile = serde_json::from_str(
        &fs::read_to_string("hunt19a_corpora.json").expect("Missing hunt19a_corpora.json"),
    )
    .expect("Invalid hunt19a_corpora.json");

    // Load compact LMs via relative ./lms/ paths (zero hardcoded local paths!)
    let de_xsp_bg = cpu_stage2::load_f32_bin("lms/de_xsp_bg.bin", cpu_stage2::BG_SIZE);
    let de_xsp_tg = cpu_stage2::load_f32_bin("lms/de_xsp_tg.bin", cpu_stage2::TG_SIZE);
    let de_xsp_qg = cpu_stage2::load_f32_bin("lms/de_xsp_quad.bin", cpu_stage2::QG_SIZE);

    let de_nosp_bg = cpu_stage2::load_f32_bin("lms/de_nosp_bg.bin", cpu_stage2::BG_SIZE);
    let de_nosp_tg = cpu_stage2::load_f32_bin("lms/de_nosp_tg.bin", cpu_stage2::TG_SIZE);
    let de_nosp_qg = cpu_stage2::load_f32_bin("lms/de_quad.bin", cpu_stage2::QG_SIZE);

    let fr_bg = cpu_stage2::load_f32_bin("lms/fr_bg.bin", cpu_stage2::BG_SIZE);
    let fr_tg = cpu_stage2::load_f32_bin("lms/fr_tg.bin", cpu_stage2::TG_SIZE);
    let fr_qg = cpu_stage2::load_f32_bin("lms/fr_quad.bin", cpu_stage2::QG_SIZE);

    let de_xsp_bg_buf = ctx.upload_f32("de_xsp_bg", &de_xsp_bg);
    let de_xsp_tg_buf = ctx.upload_f32("de_xsp_tg", &de_xsp_tg);
    let de_nosp_bg_buf = ctx.upload_f32("de_nosp_bg", &de_nosp_bg);
    let de_nosp_tg_buf = ctx.upload_f32("de_nosp_tg", &de_nosp_tg);
    let fr_bg_buf = ctx.upload_f32("fr_bg", &fr_bg);
    let fr_tg_buf = ctx.upload_f32("fr_tg", &fr_tg);

    let dec21_msgs: Vec<Vec<u8>> = corpora.positive_controls.key_dec21.parts.iter().map(|s| cpu_stage2::parse_letters(s)).collect();
    let al266_msgs: Vec<Vec<u8>> = vec![cpu_stage2::parse_letters(&corpora.positive_controls.alachi_266.ct)];
    let dec20_c3: Vec<Vec<u8>> = corpora.targets.dec20_clean3.parts.iter().map(|s| cpu_stage2::parse_letters(s)).collect();
    let dec20_4raw: Vec<Vec<u8>> = corpora.targets.dec20_4_raw.parts.iter().map(|s| cpu_stage2::parse_letters(s)).collect();
    let dec20_4dp: Vec<Vec<u8>> = corpora.targets.dec20_4_dropP.parts.iter().map(|s| cpu_stage2::parse_letters(s)).collect();
    let dec20_4dx: Vec<Vec<u8>> = corpora.targets.dec20_4_dropX.parts.iter().map(|s| cpu_stage2::parse_letters(s)).collect();
    let ghdh_msgs: Vec<Vec<u8>> = corpora.targets.shd_ghdh_fr3.parts.iter().map(|s| cpu_stage2::parse_letters(s)).collect();
    let al114_msgs: Vec<Vec<u8>> = corpora.targets.alachi_114.parts.iter().map(|s| cpu_stage2::parse_letters(s)).collect();

    // 1. EXACT GPU/CPU PARITY CHECK (including ALACHI-266 length > 255 u16 cs test!)
    let (p1_n, p1_d) = check_parity(&ctx, &dec21_msgs, &de_xsp_bg, &de_xsp_tg, &de_xsp_bg_buf, &de_xsp_tg_buf, "KEY_DEC21_5part");
    let (p2_n, p2_d) = check_parity(&ctx, &al266_msgs, &de_xsp_bg, &de_xsp_tg, &de_xsp_bg_buf, &de_xsp_tg_buf, "ALACHI266_u16cs");

    // 2. BENCHMARK RX 5700 XT vs 24t Ryzen 9 3900X CPU (same trigram/bigram Ubchi workload)
    println!("\n=== BENCHMARK: RX 5700 XT GPU vs 24t Ryzen 9 3900X CPU ===");
    let mut benchmarks = Vec::new();
    for &(lbl, ref msgs, k, mode, n_nulls, use_bg, g_ch, g_it, g_ck, c_ch, c_it) in &[
        ("DEC21_5part_k18_n3_TG", dec21_msgs.clone(), 18usize, 1u32, 3u32, false, 16_384u32, 2_000u32, 250u32, 240usize, 4_000usize),
        ("DEC21_5part_k18_n3_BG", dec21_msgs.clone(), 18, 1, 3, true, 16_384, 2_000, 250, 240, 4_000),
        ("DEC20_3part_k18_n3_TG", dec20_c3.clone(), 18, 1, 3, false, 32_768, 2_000, 250, 240, 8_000),
        ("ALACHI114_k18_n0_TG", al114_msgs.clone(), 18, 1, 0, false, 32_768, 2_000, 300, 240, 8_000),
    ] {
        // Quick warmup
        if lbl == "DEC21_5part_k18_n3_TG" {
            let _ = ctx.run_sa(msgs, &de_xsp_bg_buf, &de_xsp_tg_buf, k, mode, n_nulls, use_bg, 512, 100, 100, 1, false, 4);
        }
        let (gs, ge, gcm, _) = ctx.run_sa(msgs, &de_xsp_bg_buf, &de_xsp_tg_buf, k, mode, n_nulls, use_bg, g_ch, g_it, g_ck, 42, false, 8);
        let geps = ge as f64 / gs;
        let (cs, ce, _) = cpu_stage2::bench_cpu_n(msgs, k, mode, n_nulls as usize, &de_xsp_bg, &de_xsp_tg, use_bg, c_ch, c_it);
        let ceps = ce as f64 / cs;
        let sp = geps / ceps;
        println!(
            "  {}: GPU {:.2}M/s ({:.2}s, max_chunk={:.0}ms) | CPU-24t {:.2}M/s ({:.2}s) | SPEEDUP={:.2}x",
            lbl, geps / 1e6, gs, gcm, ceps / 1e6, cs, sp
        );
        benchmarks.push(BenchRow {
            label: lbl.to_string(),
            k, mode, n_nulls, use_bigram: use_bg,
            gpu_evals: ge, gpu_sec: gs, gpu_evals_per_sec: geps, gpu_max_chunk_ms: gcm,
            cpu_evals: ce, cpu_sec: cs, cpu_evals_per_sec: ceps, speedup: sp,
        });
    }
    if run_mode == "bench" {
        return;
    }

    // Calibrated TDR-safe chunk tuning from benchmark (~150-350 ms/chunk!)
    // Notice 1-msg or 3-msg runs are super fast; 5-msg runs use smaller chunk_iters!
    let mut cal_rows = Vec::new();
    println!("\n=== CALIBRATION FIRST: SYNTHETIC + REAL POSITIVE CONTROLS ===");
    // (a) Synthetic double-transposition / 3-null Ubchi at 4-part depth [74,59,73,99] (k=14,16,18,20)
    for &k in &[12usize, 14, 16, 18] {
        let (syn, tord) = plant_synthetic(&[74, 59, 73, 99], 20261900 + k as u32, k, 3, 1, &dec21_msgs);
        let row = run_stage(
            &ctx, &format!("SYN_4part_k{}_n3", k), "de_xsp", &syn,
            &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
            k, 1, 3, false, 16_384, 12_000, 150, 1000 + k as u32, 128, Some(&tord), 2_000,
        );
        cal_rows.push(row);
    }
    // (a2) Synthetic single-msg (N=114, 0 nulls) double transposition k=12,14,16
    for &k in &[12usize, 14, 16] {
        let (syn, tord) = plant_synthetic(&[114], 20262900 + k as u32, k, 0, 1, &al114_msgs);
        let row = run_stage(
            &ctx, &format!("SYN_114_k{}_n0", k), "de_xsp", &syn,
            &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
            k, 1, 0, false, 16_384, 12_000, 300, 2000 + k as u32, 128, Some(&tord), 2_000,
        );
        cal_rows.push(row);
    }
    // (b) Real positive controls: KEY_DEC21 (k=18, n=3, 5-part) & ALACHI 266 (k=22, n=0)
    cal_rows.push(run_stage(
        &ctx, "POS_KEY_DEC21_k18_n3", "de_xsp", &dec21_msgs,
        &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
        corpora.positive_controls.key_dec21.width, 1, corpora.positive_controls.key_dec21.nulls as u32,
        false, 16_384, 15_000, 150, 3018, 192, Some(&corpora.positive_controls.key_dec21.order_0based), 2_000,
    ));
    cal_rows.push(run_stage(
        &ctx, "POS_ALACHI266_k22_n0", "de_xsp", &al266_msgs,
        &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
        corpora.positive_controls.alachi_266.width, 1, corpora.positive_controls.alachi_266.nulls as u32,
        false, 16_384, 15_000, 200, 3022, 192, Some(&corpora.positive_controls.alachi_266.order_0based), 2_000,
    ));

    // 3. PRIORITY TARGET 1: Dec 20, 1914 Eastern Front Ubchi Cluster
    let mut t1_rows = Vec::new();
    println!("\n=== TARGET 1: DEC 20, 1914 EASTERN FRONT UBCHI CLUSTER (w=14..20, n_nulls=3) ===");
    for k in 14usize..=20 {
        // Primary: 4-part cluster with go2235 raw79 vs clean3
        t1_rows.push(run_stage(
            &ctx, &format!("T1_DEC20_CLEAN3_w{}_n3", k), "de_xsp", &dec20_c3,
            &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
            k, 1, 3, false, 32_768, 18_000, 250, 4100 + k as u32, 256, None, 10_000,
        ));
        t1_rows.push(run_stage(
            &ctx, &format!("T1_DEC20_4RAW_w{}_n3", k), "de_xsp", &dec20_4raw,
            &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
            k, 1, 3, false, 16_384, 16_000, 200, 4200 + k as u32, 192, None, 10_000,
        ));
    }
    // Check dropP / dropX (79->78 matching declared CHI=78) on w=18, n_nulls=3 + clean3 n_nulls=0..4 at w=18
    for (lbl, ms) in [("T1_DEC20_4DROPP_w18_n3", &dec20_4dp), ("T1_DEC20_4DROPX_w18_n3", &dec20_4dx)] {
        t1_rows.push(run_stage(
            &ctx, lbl, "de_xsp", ms,
            &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
            18, 1, 3, false, 32_768, 18_000, 200, 4318, 256, None, 10_000,
        ));
    }
    for n_nulls in [0u32, 1, 2, 4] {
        t1_rows.push(run_stage(
            &ctx, &format!("T1_DEC20_CLEAN3_w18_n{}", n_nulls), "de_xsp", &dec20_c3,
            &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
            18, 1, n_nulls, false, 16_384, 15_000, 250, 4400 + n_nulls, 192, None, 10_000,
        ));
    }

    // 4. PRIORITY TARGET 2: SHD 1K686 GH-DH (5 Feb 1915, 306 French letters, 3-msg depth)
    let mut t2_rows = Vec::new();
    println!("\n=== TARGET 2: SHD 1K686 GH-DH (FR, 306 letters, single & double k=15..22) ===");
    for k in 15usize..=22 {
        // Double columnar (same key, 0 nulls)
        t2_rows.push(run_stage(
            &ctx, &format!("T2_GHDH_DBL_w{}", k), "fr", &ghdh_msgs,
            &fr_bg_buf, &fr_tg_buf, &fr_qg,
            k, 1, 0, false, 16_384, 16_000, 180, 5100 + k as u32, 192, None, 10_000,
        ));
        // Single columnar check (k=18..22)
        if k >= 18 {
            t2_rows.push(run_stage(
                &ctx, &format!("T2_GHDH_SGL_w{}", k), "fr", &ghdh_msgs,
                &fr_bg_buf, &fr_tg_buf, &fr_qg,
                k, 0, 0, false, 16_384, 16_000, 300, 5200 + k as u32, 192, None, 10_000,
            ));
        }
    }

    // 5. PRIORITY TARGET 3: ALACHI 114 (3 Jul 1918, 114 German letters, 0 nulls, k=13..22)
    let mut t3_rows = Vec::new();
    println!("\n=== TARGET 3: ALACHI 114 (DE_X & DE_NOSP, double k=13..22, 0 nulls) ===");
    for k in 13usize..=22 {
        t3_rows.push(run_stage(
            &ctx, &format!("T3_AL114_DEX_DBL_w{}", k), "de_xsp", &al114_msgs,
            &de_xsp_bg_buf, &de_xsp_tg_buf, &de_xsp_qg,
            k, 1, 0, false, 32_768, 16_000, 300, 6100 + k as u32, 256, None, 10_000,
        ));
        if k == 18 || k == 20 || k == 22 {
            t3_rows.push(run_stage(
                &ctx, &format!("T3_AL114_DENOSP_DBL_w{}", k), "de_nosp", &al114_msgs,
                &de_nosp_bg_buf, &de_nosp_tg_buf, &de_nosp_qg,
                k, 1, 0, false, 16_384, 16_000, 300, 6200 + k as u32, 192, None, 10_000,
            ));
        }
    }

    let out_obj = serde_json::json!({
        "adapter_name": ctx.info.name,
        "adapter_backend": format!("{:?}", ctx.info.backend),
        "adapter_device_type": format!("{:?}", ctx.info.device_type),
        "adapter_vendor": ctx.info.vendor,
        "adapter_device": ctx.info.device,
        "adapter_driver": ctx.info.driver,
        "adapter_driver_info": ctx.info.driver_info,
        "max_workgroup_storage_size": ctx.limits.max_compute_workgroup_storage_size,
        "parity": {
            "dec21_checked": p1_n, "dec21_max_abs_diff": p1_d,
            "al266_checked": p2_n, "al266_max_abs_diff": p2_d,
        },
        "benchmarks": benchmarks,
        "calibration": cal_rows,
        "target1_dec20": t1_rows,
        "target2_ghdh": t2_rows,
        "target3_alachi114": t3_rows,
    });
    let mut f = File::create("gpu_ubchi_raw.json").unwrap();
    f.write_all(serde_json::to_string_pretty(&out_obj).unwrap().as_bytes()).unwrap();
    println!("\nWROTE gpu_ubchi_raw.json");
}
