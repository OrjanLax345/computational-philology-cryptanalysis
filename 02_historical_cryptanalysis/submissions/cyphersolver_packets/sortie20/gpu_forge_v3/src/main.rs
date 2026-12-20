mod cpu_v3;

use bytemuck::{Pod, Zeroable};
use serde::{Deserialize, Serialize};
use std::collections::HashSet;
use std::fs::{self, File};
use std::io::{BufRead, BufReader, Write};
use std::path::Path;
use std::time::Instant;
use wgpu::util::DeviceExt;

const WG_SIZE: u32 = 32;
const MAX_UBCHI_CT: usize = 400;
const MAX_ADFGX_CT: usize = 512;

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct UbchiParams {
    k: u32,
    iters: u32,
    step_offset: u32,
    total_iters: u32,
    mode: u32,
    n_nulls: u32,
    num_msgs: u32,
    num_chains: u32,
    seed: u32,
    use_homotopy: u32,
    do_init: u32,
    do_polish: u32,
    num_replicas: u32,
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
    lam_start: f32,
    lam_end: f32,
    msg_off: [[u32; 4]; 2],
    msg_len: [[u32; 4]; 2],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct UbchiState {
    best_score: f32,
    cur_score: f32,
    cur_raw_lm: f32,
    best_raw_lm: f32,
    rng: u32,
    dist_k1k2: u32,
    cur_k1: [u32; 6],
    cur_k2: [u32; 6],
    best_k1: [u32; 6],
    best_k2: [u32; 6],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct AdfgxParams {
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
    w_bi: f32,
    _pad0: f32,
    msg_off: [[u32; 4]; 2],
    msg_len: [[u32; 4]; 2],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct AdfgxState {
    best_score: f32,
    cur_score: f32,
    best_ic: f32,
    best_bi_ic: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: [u32; 6],
    best_ord: [u32; 6],
}

fn unpack_ord(p: &[u32; 6], k: usize) -> Vec<u8> {
    (0..k).map(|i| ((p[i >> 2] >> ((i & 3) * 8)) & 0xff) as u8).collect()
}

fn pack_msgs<const N: usize>(msgs: &[Vec<u8>]) -> ([u32; N], [[u32; 4]; 2], [[u32; 4]; 2]) {
    let mut flat = [0u32; N];
    let mut off = [[0u32; 4]; 2];
    let mut len = [[0u32; 4]; 2];
    let mut pos = 0usize;
    assert!(msgs.len() <= 8);
    for (i, m) in msgs.iter().enumerate() {
        off[i >> 2][i & 3] = pos as u32;
        len[i >> 2][i & 3] = m.len() as u32;
        for &b in m { flat[pos] = b as u32; pos += 1; }
    }
    assert!(pos <= N, "CT len {} > {}", pos, N);
    (flat, off, len)
}

#[derive(Deserialize)]
struct Corpora20B {
    ubchi_dt: UbchiDtCorp,
    adfgx_mar13_1918: AdfgxCluster,
    adfgx_mar29_key2: AdfgxCluster,
    adfgx_mar29_solved_control: Mar29Solved,
}
#[derive(Deserialize)]
struct UbchiDtCorp {
    positive_controls: PosControls,
    targets: Targets,
}
#[derive(Deserialize)]
struct PosControls { key_dec21: KeyDec21, alachi_266: Alachi266 }
#[derive(Deserialize)]
#[allow(dead_code)]
struct KeyDec21 { width: usize, nulls: usize, order_0based: Vec<u8>, parts: Vec<String> }
#[derive(Deserialize)]
#[allow(dead_code)]
struct Alachi266 { width: usize, nulls: usize, order_0based: Vec<u8>, ct: String }
#[derive(Deserialize)]
#[allow(non_snake_case)]
struct Targets {
    dec20_clean3: TargetParts,
    dec20_4_raw: TargetParts,
    shd_ghdh_fr3: TargetParts,
    alachi_114: TargetParts,
}
#[derive(Deserialize)]
struct TargetParts { parts: Vec<String> }
#[derive(Deserialize)]
struct AdfgxCluster { cts: Vec<String> }
#[derive(Deserialize)]
struct Mar29Solved { width: usize, key_ranks_1based: Vec<usize>, msgs: Vec<SolvedMsg> }
#[derive(Deserialize)]
struct SolvedMsg { ct: String }

struct GpuForge {
    device: wgpu::Device,
    queue: wgpu::Queue,
    info: wgpu::AdapterInfo,
    limits: wgpu::Limits,
    u_bgl: wgpu::BindGroupLayout,
    u_sa_pipe: wgpu::ComputePipeline,
    u_kw_pipe: wgpu::ComputePipeline,
    a_bgl: wgpu::BindGroupLayout,
    a_sa_pipe: wgpu::ComputePipeline,
    a_kw_pipe: wgpu::ComputePipeline,
}

impl GpuForge {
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
                label: Some("rx5700xt_forge_v3"),
                required_features: wgpu::Features::empty(),
                required_limits: limits.clone(),
                memory_hints: wgpu::MemoryHints::Performance,
                ..Default::default()
            })
            .await
            .expect("request_device failed");

        let mk_entry = |binding: u32, ty: wgpu::BufferBindingType| wgpu::BindGroupLayoutEntry {
            binding,
            visibility: wgpu::ShaderStages::COMPUTE,
            ty: wgpu::BindingType::Buffer { ty, has_dynamic_offset: false, min_binding_size: None },
            count: None,
        };

        // Ubchi v3 pipelines
        let u_sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("ubchi_v3_wgsl"),
            source: wgpu::ShaderSource::Wgsl(include_str!("ubchi_v3.wgsl").into()),
        });
        let u_bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("u_bgl"),
            entries: &[
                mk_entry(0, wgpu::BufferBindingType::Uniform),
                mk_entry(1, wgpu::BufferBindingType::Storage { read_only: true }),
                mk_entry(2, wgpu::BufferBindingType::Storage { read_only: true }),
                mk_entry(3, wgpu::BufferBindingType::Storage { read_only: false }),
                mk_entry(4, wgpu::BufferBindingType::Storage { read_only: true }),
                mk_entry(5, wgpu::BufferBindingType::Storage { read_only: false }),
            ],
        });
        let u_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("u_pl"),
            bind_group_layouts: &[Some(&u_bgl)],
            immediate_size: 0,
        });
        let u_sa_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("u_sa_pipe"), layout: Some(&u_pl), module: &u_sh,
            entry_point: Some("main"), compilation_options: Default::default(), cache: None,
        });
        let u_kw_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("u_kw_pipe"), layout: Some(&u_pl), module: &u_sh,
            entry_point: Some("main_kw"), compilation_options: Default::default(), cache: None,
        });

        // ADFGX v3 pipelines
        let a_sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("adfgx_v3_wgsl"),
            source: wgpu::ShaderSource::Wgsl(include_str!("adfgx_v3.wgsl").into()),
        });
        let a_bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("a_bgl"),
            entries: &[
                mk_entry(0, wgpu::BufferBindingType::Uniform),
                mk_entry(1, wgpu::BufferBindingType::Storage { read_only: true }),
                mk_entry(2, wgpu::BufferBindingType::Storage { read_only: false }),
                mk_entry(3, wgpu::BufferBindingType::Storage { read_only: true }),
                mk_entry(4, wgpu::BufferBindingType::Storage { read_only: false }),
            ],
        });
        let a_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("a_pl"),
            bind_group_layouts: &[Some(&a_bgl)],
            immediate_size: 0,
        });
        let a_sa_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("a_sa_pipe"), layout: Some(&a_pl), module: &a_sh,
            entry_point: Some("main"), compilation_options: Default::default(), cache: None,
        });
        let a_kw_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("a_kw_pipe"), layout: Some(&a_pl), module: &a_sh,
            entry_point: Some("main_kw"), compilation_options: Default::default(), cache: None,
        });

        Self { device, queue, info, limits, u_bgl, u_sa_pipe, u_kw_pipe, a_bgl, a_sa_pipe, a_kw_pipe }
    }

    fn upload_u32(&self, label: &str, data: &[u32]) -> wgpu::Buffer {
        self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some(label), contents: bytemuck::cast_slice(data), usage: wgpu::BufferUsages::STORAGE,
        })
    }

    #[allow(clippy::too_many_arguments)]
    fn run_ubchi_v3(
        &self,
        msgs: &[Vec<u8>],
        tg_buf: &wgpu::Buffer,
        tg_scale: f32,
        tg_offset: f32,
        k: usize,
        mode: u32,
        n_nulls: u32,
        chains: u32,
        total_iters: u32,
        chunk_iters: u32,
        use_homotopy: bool,
        num_replicas: u32,
        seed: u32,
        do_polish: bool,
        top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, Vec<u8>)>) {
        let (ct_flat, msg_off, msg_len) = pack_msgs::<MAX_UBCHI_CT>(msgs);
        let ct_buf = self.upload_u32("u_ct", &ct_flat);
        let chain_bytes = (chains as usize) * std::mem::size_of::<UbchiState>();
        let chain_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("u_chain"), size: chain_bytes as u64,
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });
        let staging_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("u_stage"), size: chain_bytes as u64,
            usage: wgpu::BufferUsages::MAP_READ | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false,
        });
        let dummy_kw = self.upload_u32("u_dkw", &[0u32; 6]);
        let dummy_sc = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("u_dsc"), size: 16,
            usage: wgpu::BufferUsages::STORAGE, mapped_at_creation: false,
        });
        let param_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("u_param"), size: std::mem::size_of::<UbchiParams>() as u64,
            usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("u_bg"), layout: &self.u_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: param_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: chain_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: dummy_kw.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 5, resource: dummy_sc.as_entire_binding() },
            ],
        });

        let (t_min, t_max) = (0.004f32, 0.28f32);
        let wgs = chains.div_ceil(WG_SIZE);
        let t_all = Instant::now();
        let mut max_chunk_ms = 0.0f64;
        let mut step = 0u32;
        let mut chunk_idx = 0u32;
        let mut pt_rng = cpu_v3::Rng(seed ^ 0xA5A5_1234);

        while step < total_iters || (step == 0 && total_iters == 0) {
            let iters = if total_iters == 0 { 0 } else { chunk_iters.min(total_iters - step) };
            let is_init = step == 0;
            let is_last = step + iters >= total_iters;
            let do_pt_swap = num_replicas > 1 && !is_last && total_iters > 0;
            let p = UbchiParams {
                k: k as u32, iters, step_offset: step, total_iters: total_iters.max(1),
                mode, n_nulls, num_msgs: msgs.len() as u32, num_chains: chains, seed,
                use_homotopy: u32::from(use_homotopy), do_init: u32::from(is_init),
                do_polish: u32::from(is_last && do_polish), num_replicas, _pad0: 0,
                t_min, t_max, tg_scale, tg_offset, lam_start: 0.08, lam_end: 1.80,
                msg_off, msg_len,
            };
            self.queue.write_buffer(&param_buf, 0, bytemuck::bytes_of(&p));
            let tc = Instant::now();
            let mut enc = self.device.create_command_encoder(&Default::default());
            {
                let mut pass = enc.begin_compute_pass(&Default::default());
                pass.set_pipeline(&self.u_sa_pipe);
                pass.set_bind_group(0, &bg, &[]);
                pass.dispatch_workgroups(wgs, 1, 1);
            }
            if is_last || do_pt_swap {
                enc.copy_buffer_to_buffer(&chain_buf, 0, &staging_buf, 0, chain_bytes as u64);
            }
            self.queue.submit(Some(enc.finish()));
            self.device.poll(wgpu::PollType::wait_indefinitely()).expect("poll failed");
            let cm = tc.elapsed().as_secs_f64() * 1000.0;
            if cm > max_chunk_ms { max_chunk_ms = cm; }

            if do_pt_swap {
                // Replica exchange across adjacent temperature pairs on chunk boundary!
                let slice = staging_buf.slice(..);
                let (tx, rx) = std::sync::mpsc::channel();
                slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
                self.device.poll(wgpu::PollType::wait_indefinitely()).expect("pt poll");
                rx.recv().unwrap().expect("pt map");
                let raw = slice.get_mapped_range().expect("pt range");
                let mut states: Vec<UbchiState> = bytemuck::cast_slice(&raw).to_vec();
                drop(raw);
                staging_buf.unmap();

                let nr = num_replicas as usize;
                let ratio = t_max / t_min;
                let inv_t: Vec<f32> = (0..nr)
                    .map(|r| 1.0 / (t_min * ratio.powf(r as f32 / (nr - 1).max(1) as f32)))
                    .collect();
                let parity = (chunk_idx & 1) as usize;
                let mut swapped = false;
                for ladder in 0..(states.len() / nr) {
                    let base = ladder * nr;
                    let mut r = parity;
                    while r + 1 < nr {
                        let a = base + r;
                        let b = base + r + 1;
                        let delta = (states[b].cur_score - states[a].cur_score) * (inv_t[r] - inv_t[r + 1]);
                        if delta >= 0.0 || pt_rng.next_f64() < (delta as f64).exp() {
                            // Exchange active chain state (keep each slot's best record untouched!)
                            let tmp_cs = states[a].cur_score;
                            let tmp_rm = states[a].cur_raw_lm;
                            let tmp_k1 = states[a].cur_k1;
                            let tmp_k2 = states[a].cur_k2;
                            states[a].cur_score = states[b].cur_score;
                            states[a].cur_raw_lm = states[b].cur_raw_lm;
                            states[a].cur_k1 = states[b].cur_k1;
                            states[a].cur_k2 = states[b].cur_k2;
                            states[b].cur_score = tmp_cs;
                            states[b].cur_raw_lm = tmp_rm;
                            states[b].cur_k1 = tmp_k1;
                            states[b].cur_k2 = tmp_k2;
                            swapped = true;
                        }
                        r += 2;
                    }
                }
                if swapped {
                    self.queue.write_buffer(&chain_buf, 0, bytemuck::cast_slice(&states));
                }
            }

            step += iters;
            chunk_idx += 1;
            if total_iters == 0 { break; }
        }

        let slice = staging_buf.slice(..);
        let (tx, rx) = std::sync::mpsc::channel();
        slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
        self.device.poll(wgpu::PollType::wait_indefinitely()).expect("final poll");
        rx.recv().unwrap().expect("final map");
        let raw = slice.get_mapped_range().expect("final range");
        let states: &[UbchiState] = bytemuck::cast_slice(&raw);

        let mut idxs: Vec<usize> = (0..states.len()).collect();
        idxs.sort_unstable_by(|&a, &b| {
            states[b].best_raw_lm.partial_cmp(&states[a].best_raw_lm).unwrap_or(std::cmp::Ordering::Equal)
        });
        let mut seen = HashSet::new();
        let mut out = Vec::with_capacity(top_n);
        for &idx in idxs.iter().take((top_n * 8).max(256).min(idxs.len())) {
            let ord = unpack_ord(&states[idx].best_k1, k);
            if seen.insert(ord.clone()) {
                out.push((states[idx].best_raw_lm, ord));
            }
            if out.len() >= top_n { break; }
        }
        drop(raw);
        staging_buf.unmap();
        let dt = t_all.elapsed().as_secs_f64();
        let evals = (chains as u64) * (total_iters as u64);
        (dt, evals, max_chunk_ms, out)
    }

    fn sweep_ubchi_keywords(
        &self,
        msgs: &[Vec<u8>],
        tg_buf: &wgpu::Buffer,
        tg_scale: f32,
        tg_offset: f32,
        k: usize,
        mode: u32,
        n_nulls: u32,
        packed_keys: &[u32], // 6 u32s per key
        n_keys: usize,
    ) -> (f64, Vec<(f32, usize)>) {
        if n_keys == 0 { return (0.0, vec![]); }
        let (ct_flat, msg_off, msg_len) = pack_msgs::<MAX_UBCHI_CT>(msgs);
        let ct_buf = self.upload_u32("ukw_ct", &ct_flat);
        let dummy_ch = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("ukw_dch"), size: std::mem::size_of::<UbchiState>() as u64,
            usage: wgpu::BufferUsages::STORAGE, mapped_at_creation: false,
        });
        let batch_max = 65_536usize;
        let t0 = Instant::now();
        let mut best: Vec<(f32, usize)> = Vec::new();
        for start in (0..n_keys).step_by(batch_max) {
            let count = (n_keys - start).min(batch_max);
            let kw_buf = self.upload_u32("ukw_keys", &packed_keys[start * 6..(start + count) * 6]);
            let sc_bytes = (count * 4) as u64;
            let sc_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
                label: Some("ukw_sc"), size: sc_bytes,
                usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC, mapped_at_creation: false,
            });
            let st_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
                label: Some("ukw_st"), size: sc_bytes,
                usage: wgpu::BufferUsages::MAP_READ | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false,
            });
            let p = UbchiParams {
                k: k as u32, iters: 0, step_offset: 0, total_iters: 1, mode, n_nulls,
                num_msgs: msgs.len() as u32, num_chains: count as u32, seed: 0,
                use_homotopy: 0, do_init: 0, do_polish: 0, num_replicas: 1, _pad0: 0,
                t_min: 0.01, t_max: 0.1, tg_scale, tg_offset, lam_start: 0.0, lam_end: 0.0,
                msg_off, msg_len,
            };
            let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
                label: Some("ukw_p"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM,
            });
            let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: Some("ukw_bg"), layout: &self.u_bgl,
                entries: &[
                    wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 3, resource: dummy_ch.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 4, resource: kw_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 5, resource: sc_buf.as_entire_binding() },
                ],
            });
            let mut enc = self.device.create_command_encoder(&Default::default());
            {
                let mut pass = enc.begin_compute_pass(&Default::default());
                pass.set_pipeline(&self.u_kw_pipe);
                pass.set_bind_group(0, &bg, &[]);
                pass.dispatch_workgroups((count as u32).div_ceil(WG_SIZE), 1, 1);
            }
            enc.copy_buffer_to_buffer(&sc_buf, 0, &st_buf, 0, sc_bytes);
            self.queue.submit(Some(enc.finish()));
            let slice = st_buf.slice(..);
            let (tx, rx) = std::sync::mpsc::channel();
            slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
            self.device.poll(wgpu::PollType::wait_indefinitely()).expect("kw poll");
            rx.recv().unwrap().expect("kw map");
            let raw = slice.get_mapped_range().expect("kw range");
            let scs: &[f32] = bytemuck::cast_slice(&raw);
            for (i, &s) in scs.iter().enumerate() {
                if best.len() < 16 || s > best.last().unwrap().0 {
                    best.push((s, start + i));
                    best.sort_unstable_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
                    best.truncate(16);
                }
            }
            drop(raw);
            st_buf.unmap();
        }
        (t0.elapsed().as_secs_f64(), best)
    }

    #[allow(clippy::too_many_arguments)]
    fn run_adfgx_v3(
        &self,
        msgs: &[Vec<u8>],
        k: usize,
        w_ic: f32,
        w_ent: f32,
        w_bi: f32,
        chains: u32,
        total_iters: u32,
        chunk_iters: u32,
        num_replicas: u32,
        seed: u32,
        do_polish: bool,
        top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, f32, f32, Vec<u8>)>) {
        let (ct_flat, msg_off, msg_len) = pack_msgs::<MAX_ADFGX_CT>(msgs);
        let ct_buf = self.upload_u32("a_ct", &ct_flat);
        let chain_bytes = (chains as usize) * std::mem::size_of::<AdfgxState>();
        let chain_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("a_ch"), size: chain_bytes as u64,
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });
        let staging_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("a_st"), size: chain_bytes as u64,
            usage: wgpu::BufferUsages::MAP_READ | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false,
        });
        let dummy_kw = self.upload_u32("a_dkw", &[0u32; 6]);
        let dummy_sc = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("a_dsc"), size: 16, usage: wgpu::BufferUsages::STORAGE, mapped_at_creation: false,
        });
        let param_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("a_p"), size: std::mem::size_of::<AdfgxParams>() as u64,
            usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("a_bg"), layout: &self.a_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: param_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: chain_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: dummy_kw.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: dummy_sc.as_entire_binding() },
            ],
        });

        let (t_min, t_max) = if w_ent > 0.0 { (0.0005f32, 0.025f32) } else { (0.0001f32, 0.006f32) };
        let wgs = chains.div_ceil(WG_SIZE);
        let t_all = Instant::now();
        let mut max_chunk_ms = 0.0f64;
        let mut step = 0u32;
        let mut chunk_idx = 0u32;
        let mut pt_rng = cpu_v3::Rng(seed ^ 0x5151_9999);

        while step < total_iters || (step == 0 && total_iters == 0) {
            let iters = if total_iters == 0 { 0 } else { chunk_iters.min(total_iters - step) };
            let is_init = step == 0;
            let is_last = step + iters >= total_iters;
            let do_pt_swap = num_replicas > 1 && !is_last && total_iters > 0;
            let p = AdfgxParams {
                k: k as u32, iters, step_offset: step, total_iters: total_iters.max(1),
                num_msgs: msgs.len() as u32, num_chains: chains, seed, num_replicas,
                do_init: u32::from(is_init), do_polish: u32::from(is_last && do_polish),
                t_min, t_max, w_ic, w_ent, w_bi, _pad0: 0.0, msg_off, msg_len,
            };
            self.queue.write_buffer(&param_buf, 0, bytemuck::bytes_of(&p));
            let tc = Instant::now();
            let mut enc = self.device.create_command_encoder(&Default::default());
            {
                let mut pass = enc.begin_compute_pass(&Default::default());
                pass.set_pipeline(&self.a_sa_pipe);
                pass.set_bind_group(0, &bg, &[]);
                pass.dispatch_workgroups(wgs, 1, 1);
            }
            if is_last || do_pt_swap {
                enc.copy_buffer_to_buffer(&chain_buf, 0, &staging_buf, 0, chain_bytes as u64);
            }
            self.queue.submit(Some(enc.finish()));
            self.device.poll(wgpu::PollType::wait_indefinitely()).expect("a poll");
            let cm = tc.elapsed().as_secs_f64() * 1000.0;
            if cm > max_chunk_ms { max_chunk_ms = cm; }

            if do_pt_swap {
                let slice = staging_buf.slice(..);
                let (tx, rx) = std::sync::mpsc::channel();
                slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
                self.device.poll(wgpu::PollType::wait_indefinitely()).expect("apt poll");
                rx.recv().unwrap().expect("apt map");
                let raw = slice.get_mapped_range().expect("apt range");
                let mut states: Vec<AdfgxState> = bytemuck::cast_slice(&raw).to_vec();
                drop(raw);
                staging_buf.unmap();
                let nr = num_replicas as usize;
                let ratio = t_max / t_min;
                let inv_t: Vec<f32> = (0..nr)
                    .map(|r| 1.0 / (t_min * ratio.powf(r as f32 / (nr - 1).max(1) as f32)))
                    .collect();
                let parity = (chunk_idx & 1) as usize;
                let mut swapped = false;
                for ladder in 0..(states.len() / nr) {
                    let base = ladder * nr;
                    let mut r = parity;
                    while r + 1 < nr {
                        let a = base + r;
                        let b = base + r + 1;
                        let delta = (states[b].cur_score - states[a].cur_score) * (inv_t[r] - inv_t[r + 1]);
                        if delta >= 0.0 || pt_rng.next_f64() < (delta as f64).exp() {
                            let tc_s = states[a].cur_score;
                            let tc_o = states[a].cur_ord;
                            states[a].cur_score = states[b].cur_score;
                            states[a].cur_ord = states[b].cur_ord;
                            states[b].cur_score = tc_s;
                            states[b].cur_ord = tc_o;
                            swapped = true;
                        }
                        r += 2;
                    }
                }
                if swapped {
                    self.queue.write_buffer(&chain_buf, 0, bytemuck::cast_slice(&states));
                }
            }

            step += iters;
            chunk_idx += 1;
            if total_iters == 0 { break; }
        }

        let slice = staging_buf.slice(..);
        let (tx, rx) = std::sync::mpsc::channel();
        slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
        self.device.poll(wgpu::PollType::wait_indefinitely()).expect("a fin poll");
        rx.recv().unwrap().expect("a fin map");
        let raw = slice.get_mapped_range().expect("a fin range");
        let states: &[AdfgxState] = bytemuck::cast_slice(&raw);

        let mut idxs: Vec<usize> = (0..states.len()).collect();
        idxs.sort_unstable_by(|&a, &b| {
            states[b].best_score.partial_cmp(&states[a].best_score).unwrap_or(std::cmp::Ordering::Equal)
        });
        let mut seen = HashSet::new();
        let mut out = Vec::with_capacity(top_n);
        for &idx in idxs.iter().take((top_n * 8).max(256).min(idxs.len())) {
            let ord = unpack_ord(&states[idx].best_ord, k);
            if seen.insert(ord.clone()) {
                out.push((states[idx].best_score, states[idx].best_ic, states[idx].best_bi_ic, ord));
            }
            if out.len() >= top_n { break; }
        }
        drop(raw);
        staging_buf.unmap();
        let dt = t_all.elapsed().as_secs_f64();
        let evals = (chains as u64) * (total_iters as u64);
        (dt, evals, max_chunk_ms, out)
    }

    fn sweep_adfgx_keywords(
        &self,
        msgs: &[Vec<u8>],
        k: usize,
        w_ic: f32,
        w_ent: f32,
        w_bi: f32,
        packed_keys: &[u32],
        n_keys: usize,
    ) -> (f64, Vec<(f32, usize)>) {
        if n_keys == 0 { return (0.0, vec![]); }
        let (ct_flat, msg_off, msg_len) = pack_msgs::<MAX_ADFGX_CT>(msgs);
        let ct_buf = self.upload_u32("akw_ct", &ct_flat);
        let dummy_ch = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("akw_dch"), size: std::mem::size_of::<AdfgxState>() as u64,
            usage: wgpu::BufferUsages::STORAGE, mapped_at_creation: false,
        });
        let batch_max = 65_536usize;
        let t0 = Instant::now();
        let mut best: Vec<(f32, usize)> = Vec::new();
        for start in (0..n_keys).step_by(batch_max) {
            let count = (n_keys - start).min(batch_max);
            let kw_buf = self.upload_u32("akw_k", &packed_keys[start * 6..(start + count) * 6]);
            let sc_bytes = (count * 4) as u64;
            let sc_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
                label: Some("akw_sc"), size: sc_bytes,
                usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC, mapped_at_creation: false,
            });
            let st_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
                label: Some("akw_st"), size: sc_bytes,
                usage: wgpu::BufferUsages::MAP_READ | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false,
            });
            let p = AdfgxParams {
                k: k as u32, iters: 0, step_offset: 0, total_iters: 1,
                num_msgs: msgs.len() as u32, num_chains: count as u32, seed: 0, num_replicas: 1,
                do_init: 0, do_polish: 0, t_min: 0.001, t_max: 0.01, w_ic, w_ent, w_bi, _pad0: 0.0,
                msg_off, msg_len,
            };
            let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
                label: Some("akw_p"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM,
            });
            let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: Some("akw_bg"), layout: &self.a_bgl,
                entries: &[
                    wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 2, resource: dummy_ch.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 3, resource: kw_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 4, resource: sc_buf.as_entire_binding() },
                ],
            });
            let mut enc = self.device.create_command_encoder(&Default::default());
            {
                let mut pass = enc.begin_compute_pass(&Default::default());
                pass.set_pipeline(&self.a_kw_pipe);
                pass.set_bind_group(0, &bg, &[]);
                pass.dispatch_workgroups((count as u32).div_ceil(WG_SIZE), 1, 1);
            }
            enc.copy_buffer_to_buffer(&sc_buf, 0, &st_buf, 0, sc_bytes);
            self.queue.submit(Some(enc.finish()));
            let slice = st_buf.slice(..);
            let (tx, rx) = std::sync::mpsc::channel();
            slice.map_async(wgpu::MapMode::Read, move |r| { let _ = tx.send(r); });
            self.device.poll(wgpu::PollType::wait_indefinitely()).expect("akw poll");
            rx.recv().unwrap().expect("akw map");
            let raw = slice.get_mapped_range().expect("akw range");
            let scs: &[f32] = bytemuck::cast_slice(&raw);
            for (i, &s) in scs.iter().enumerate() {
                if best.len() < 16 || s > best.last().unwrap().0 {
                    best.push((s, start + i));
                    best.sort_unstable_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
                    best.truncate(16);
                }
            }
            drop(raw);
            st_buf.unmap();
        }
        (t0.elapsed().as_secs_f64(), best)
    }
}

fn load_keywords_by_len(path: &str, min_k: usize, max_k: usize) -> Vec<Vec<String>> {
    let mut by_k: Vec<Vec<String>> = vec![Vec::new(); max_k + 1];
    if !Path::new(path).exists() { return by_k; }
    let f = File::open(path).unwrap();
    for line in BufReader::new(f).lines().map_while(Result::ok) {
        let w = line.trim();
        let len = w.len();
        if len >= min_k && len <= max_k && w.bytes().all(|b| b.is_ascii_uppercase()) {
            by_k[len].push(w.to_string());
        }
    }
    by_k
}

fn plant_ubchi_syn(len_vec: &[usize], seed: u32, k: usize, n_nulls: usize) -> (Vec<Vec<u8>>, Vec<u8>) {
    const DE_CORPUS: &[u8] = b"KAVALLERIEKORPSXFROMMELXGEHTXZWEIUNDZWANZIGSTENXNICHTXNACHXRZECZYCAXSONDERNXTOMASZOWXUEBERSCHREITETXDORTXPILICAXWIRKTXGEMEINSAMXMITXHEERESGRUPPEXDREIXAUFXSUEDUFERXZURXENTLASTUNGXUNDXSCHUTZXUNSERERXRECHTENXARMEEFLANKEXBALDXMITXVERBINDUNGAUFNEHMENXTAKTISCHESXHANDELNXUNDXUNTERKUNFTXABNAHMEDESANGEKOMMENENTRANSPORTESXERFORDERLICHXANGRIFFXGEGENXSTELLUNGXBEIXNORDENXUNDXSUEDENXOBERSTLEUTNANTXFREIHERRXDERXGOLTZXUNDXMAJORXGRAF";
    let mut rng = cpu_v3::Rng(seed);
    let mut tord: Vec<u8> = (0..k as u8).collect();
    rng.shuffle_u8(&mut tord);
    let mut cursor = (seed as usize) % 60;
    let mut out = Vec::new();
    for &ct_len in len_vec {
        let pt_len = ct_len - n_nulls;
        let pt: Vec<u8> = (0..pt_len).map(|i| DE_CORPUS[(cursor + i) % DE_CORPUS.len()] - b'A').collect();
        cursor += pt_len;
        let nulls = vec![b'H' - b'A'; n_nulls];
        out.push(cpu_v3::ubchi_enc_exact(&pt, &nulls, &tord, k));
    }
    (out, tord)
}

fn plant_adfgx_syn(len_vec: &[usize], seed: u32, k: usize) -> (Vec<Vec<u8>>, Vec<u8>) {
    const DE_CORPUS: &[u8] = b"OBERSTLEUTNANTFREIHERRVDERGOLTZUNDMAJORGRAFJOLFSMEELTREFFENMITSTABAMACHTUNDZWANZIGSTENJULIINABNAHMEDESANGEKOMMENENTRANSPORTESFAHRENWEITERNACHTIFLISBEIGENERALSTABPOLITIKBERLINUNDANGRIFFGEGENWOSTELLUNGDERDIVISIONENBEITOMASZOWUNDPILICARICHTUNGNOYONAUSGEFUHRT";
    let mut rng = cpu_v3::Rng(seed);
    let mut alpha25 = [0u8; 25];
    let mut p = 0;
    for i in 0..26u8 { if i != 9 { alpha25[p] = i; p += 1; } }
    rng.shuffle_u8(&mut alpha25);
    let mut rmap = [0u8; 26];
    let mut cmap = [0u8; 26];
    for i in 0..25 { rmap[alpha25[i] as usize] = (i / 5) as u8; cmap[alpha25[i] as usize] = (i % 5) as u8; }
    rmap[9] = rmap[8]; cmap[9] = cmap[8];
    let mut tord: Vec<u8> = (0..k as u8).collect();
    rng.shuffle_u8(&mut tord);
    let mut cursor = (seed as usize) % 40;
    let mut out = Vec::new();
    for &ct_len in len_vec {
        let p_len = ct_len / 2;
        let mut inter = Vec::with_capacity(p_len * 2);
        for i in 0..p_len {
            let x = (DE_CORPUS[(cursor + i) % DE_CORPUS.len()] - b'A') as usize;
            inter.push(rmap[x]); inter.push(cmap[x]);
        }
        cursor += p_len;
        let mut enc = vec![0u8; inter.len()];
        cpu_v3::col_enc(&inter, &tord, k, &mut enc);
        out.push(enc);
    }
    (out, tord)
}

#[derive(Serialize)]
struct UbchiRun {
    label: String,
    lm: String,
    k: usize,
    mode: u32,
    n_nulls: u32,
    homotopy: bool,
    replicas: u32,
    chains: u32,
    iters: u32,
    total_evals: u64,
    gpu_sec: f64,
    gpu_eps: f64,
    max_chunk_ms: f64,
    best_qg: f64,
    true_qg: Option<f64>,
    exact_key: Option<bool>,
    rt_exact: usize,
    rt_total: usize,
    pts: Vec<String>,
}

#[derive(Serialize)]
struct AdfgxRun {
    label: String,
    k: usize,
    w_ic: f32,
    w_ent: f32,
    w_bi: f32,
    replicas: u32,
    chains: u32,
    iters: u32,
    total_evals: u64,
    gpu_sec: f64,
    gpu_eps: f64,
    max_chunk_ms: f64,
    top_ic: f32,
    top_bi_ic: f32,
    best_qg: f64,
    true_ic: Option<f32>,
    true_bi_ic: Option<f32>,
    exact_key: Option<bool>,
    pts: Vec<String>,
}

#[derive(Serialize)]
struct KwResultRow {
    target: String,
    k_range: String,
    keys_tested: usize,
    gpu_sec: f64,
    keys_per_sec: f64,
    top_word: String,
    top_k: usize,
    top_score: f32,
    top_qg: f64,
}

fn load_lm_bundle(
    lm_dir: &str,
    prefix: &str,
    fallback_dir: &str,
    fallback_prefix: &str,
) -> (Vec<i8>, Vec<u32>, f32, f32, Vec<f32>, String) {
    let i8_p = format!("{}/{}_tg_i8.bin", lm_dir, prefix);
    let qg_p = format!("{}/{}_qg_f32.bin", lm_dir, prefix);
    let man_p = format!("{}/HUNT20A_MANIFEST.json", lm_dir);
    if Path::new(&i8_p).exists() && Path::new(&qg_p).exists() && Path::new(&man_p).exists() {
        let man: serde_json::Value = serde_json::from_str(&fs::read_to_string(&man_p).unwrap()).unwrap();
        let sub = if prefix.contains("xsp") { "xsp" } else { "nosp" };
        let fname = format!("{}_tg_i8.bin", prefix);
        let meta = &man["language_models"][sub][&fname];
        let scale = meta["scale"].as_f64().unwrap_or_else(|| panic!("Missing scale for {}/{}", sub, fname)) as f32;
        let offset = meta["offset"].as_f64().unwrap_or_else(|| panic!("Missing offset for {}/{}", sub, fname)) as f32;
        let (vals, packed) = cpu_v3::load_i8_bin_packed(&i8_p);
        let qg = cpu_v3::load_f32_bin(&qg_p, cpu_v3::QG_SIZE);
        println!("Loaded WWI Domain LM [{}]: scale={:.6} offset={:.6}", prefix, scale, offset);
        return (vals, packed, scale, offset, qg, format!("wwi_{}", sub));
    }
    // Fallback: quantize f32 trigram bin cleanly on the fly!
    let tg_p = format!("{}/{}_tg.bin", fallback_dir, fallback_prefix);
    let qg_name = if fallback_prefix == "de_nosp" { "de_quad.bin" } else { &format!("{}_quad.bin", fallback_prefix) };
    let qg_p2 = format!("{}/{}", fallback_dir, qg_name);
    let tg_f32 = cpu_v3::load_f32_bin(&tg_p, cpu_v3::TG_SIZE);
    let (vals, packed, scale, offset) = cpu_v3::quantize_tg_f32_to_i8(&tg_f32);
    let qg = cpu_v3::load_f32_bin(&qg_p2, cpu_v3::QG_SIZE);
    println!("Loaded fallback book LM [{}]: quantized i8 scale={:.6} offset={:.6}", fallback_prefix, scale, offset);
    (vals, packed, scale, offset, qg, format!("book_{}", fallback_prefix))
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mode = args.get(1).map(|s| s.as_str()).unwrap_or("bench");
    let lm_dir = args.get(2).map(|s| s.as_str()).unwrap_or("../hunt20a_wwi_domain_lm");
    let fb_dir = args.get(3).map(|s| s.as_str()).unwrap_or("../../sortie19/hunt19a_gpu_ubchi_dt/lms");
    pollster::block_on(async_main(mode, lm_dir, fb_dir));
}

async fn async_main(run_mode: &str, lm_dir: &str, fb_dir: &str) {
    let gpu = GpuForge::new().await;
    println!(
        "GPU SELECTED: {:?} | backend={:?} | vendor=0x{:04x} device=0x{:04x} | driver={:?}",
        gpu.info.name, gpu.info.backend, gpu.info.vendor, gpu.info.device, gpu.info.driver_info
    );
    println!("LIMITS: max_wg_storage={}B", gpu.limits.max_compute_workgroup_storage_size);

    let corp: Corpora20B = serde_json::from_str(&fs::read_to_string("hunt20b_corpora.json").unwrap()).unwrap();

    let (dx_i8, dx_pk, dx_sc, dx_off, dx_qg, dx_tag) = load_lm_bundle(lm_dir, "wwi_de_xsp", fb_dir, "de_xsp");
    let (_dn_i8, dn_pk, dn_sc, dn_off, dn_qg, dn_tag) = load_lm_bundle(lm_dir, "wwi_de_nosp", fb_dir, "de_nosp");
    let (_fr_i8, fr_pk, fr_sc, fr_off, fr_qg, fr_tag) = load_lm_bundle(lm_dir, "fr", fb_dir, "fr");
    let (_bk_i8, bk_pk, bk_sc, bk_off, bk_qg, _) = load_lm_bundle("__none__", "__none__", fb_dir, "de_xsp");

    let dx_buf = gpu.upload_u32("dx_tg_i8", &dx_pk);
    let dn_buf = gpu.upload_u32("dn_tg_i8", &dn_pk);
    let fr_buf = gpu.upload_u32("fr_tg_i8", &fr_pk);
    let bk_buf = gpu.upload_u32("bk_tg_i8", &bk_pk);

    let dec21_m: Vec<Vec<u8>> = corp.ubchi_dt.positive_controls.key_dec21.parts.iter().map(|s| cpu_v3::parse_letters(s)).collect();
    let al266_m: Vec<Vec<u8>> = vec![cpu_v3::parse_letters(&corp.ubchi_dt.positive_controls.alachi_266.ct)];
    let dec20_c3: Vec<Vec<u8>> = corp.ubchi_dt.targets.dec20_clean3.parts.iter().map(|s| cpu_v3::parse_letters(s)).collect();
    let dec20_4r: Vec<Vec<u8>> = corp.ubchi_dt.targets.dec20_4_raw.parts.iter().map(|s| cpu_v3::parse_letters(s)).collect();
    let ghdh_m: Vec<Vec<u8>> = corp.ubchi_dt.targets.shd_ghdh_fr3.parts.iter().map(|s| cpu_v3::parse_letters(s)).collect();
    let al114_m: Vec<Vec<u8>> = corp.ubchi_dt.targets.alachi_114.parts.iter().map(|s| cpu_v3::parse_letters(s)).collect();
    let mar13_m: Vec<Vec<u8>> = corp.adfgx_mar13_1918.cts.iter().map(|s| cpu_v3::parse_adfgx_q(s)).collect();
    let mar29_k2_m: Vec<Vec<u8>> = corp.adfgx_mar29_key2.cts.iter().map(|s| cpu_v3::parse_adfgx_q(s)).collect();
    let mar29_sol_m: Vec<Vec<u8>> = corp.adfgx_mar29_solved_control.msgs.iter().map(|s| cpu_v3::parse_adfgx_q(&s.ct)).collect();

    // 1. EXACT GPU/CPU PARITY CHECK (both ubchi_v3 i8-LDS AND adfgx_v3 biIC-LDS!)
    let mut u_max_d = 0.0f32;
    let (_dt, _ev, _cm, uc) = gpu.run_ubchi_v3(&dec21_m, &dx_buf, dx_sc, dx_off, 18, 1, 3, 64, 0, 0, false, 1, 42, false, 64);
    for &(gsc, ref ord) in &uc {
        let csc = cpu_v3::score_tg_i8_cpu(&dec21_m, ord, 18, 1, 3, &dx_i8, dx_sc, dx_off);
        let d = (gsc - csc).abs();
        if d > u_max_d { u_max_d = d; }
    }
    println!("PARITY [ubchi_v3 i8-LDS DEC21]: checked={} keys, max_abs_diff={:.2e}", uc.len(), u_max_d);
    assert!(u_max_d < 1e-4);

    let mut a_max_d = 0.0f32;
    let (_dt, _ev, _cm, ac) = gpu.run_adfgx_v3(&mar29_k2_m, 19, 1.0, 0.05, 2.0, 64, 0, 0, 1, 43, false, 64);
    for &(gsc, gic, gbi, ref ord) in &ac {
        let (csc, cic, cbi) = cpu_v3::eval_adfgx_cpu(&mar29_k2_m, ord, 19, 1.0, 0.05, 2.0);
        let d = (gsc - csc).abs().max((gic - cic).abs()).max((gbi - cbi).abs());
        if d > a_max_d { a_max_d = d; }
    }
    println!("PARITY [adfgx_v3 biIC-LDS MAR29-key2 masked '?']: checked={} keys, max_abs_diff={:.2e}", ac.len(), a_max_d);
    assert!(a_max_d < 1e-4);

    // 2. THROUGHPUT BENCHMARK (v3 i8-LDS vs v2 reference)
    println!("\n=== V3 BENCHMARK (i8 ON-CHIP LDS) ===");
    let _ = gpu.run_ubchi_v3(&al114_m, &dx_buf, dx_sc, dx_off, 18, 1, 0, 1024, 100, 100, false, 1, 1, false, 4);
    let (b_al_s, b_al_e, b_al_c, _) = gpu.run_ubchi_v3(&al114_m, &dx_buf, dx_sc, dx_off, 18, 1, 0, 32_768, 2_000, 400, false, 1, 7, false, 8);
    let (b_d21_s, b_d21_e, b_d21_c, _) = gpu.run_ubchi_v3(&dec21_m, &dx_buf, dx_sc, dx_off, 18, 1, 3, 16_384, 2_000, 250, false, 1, 8, false, 8);
    let (b_ad_s, b_ad_e, b_ad_c, _) = gpu.run_adfgx_v3(&mar13_m, 19, 1.0, 0.05, 2.0, 32_768, 2_000, 200, 1, 9, false, 8);
    let (b_ad29_s, b_ad29_e, b_ad29_c, _) = gpu.run_adfgx_v3(&mar29_k2_m, 19, 1.0, 0.05, 2.0, 32_768, 2_000, 200, 1, 10, false, 8);
    let al_eps = b_al_e as f64 / b_al_s;
    let d21_eps = b_d21_e as f64 / b_d21_s;
    let ad13_eps = b_ad_e as f64 / b_ad_s;
    let ad29_eps = b_ad29_e as f64 / b_ad29_s;
    println!("  ubchi_v3 ALACHI114 k=18 n=0 i8-L1/L2: {:.2}M/s ({:.2}s, chunk={:.0}ms) [v2 was 82.42M/s -> {:.2}x]", al_eps/1e6, b_al_s, b_al_c, al_eps/82.42e6);
    println!("  ubchi_v3 DEC21_5p  k=18 n=3 i8-L1/L2: {:.2}M/s ({:.2}s, chunk={:.0}ms) [v2 was 23.37M/s -> {:.2}x]", d21_eps/1e6, b_d21_s, b_d21_c, d21_eps/23.37e6);
    println!("  adfgx_v3 MAR13_4m  k=19 biIC-LDS:    {:.2}M/s ({:.2}s, chunk={:.0}ms)", ad13_eps/1e6, b_ad_s, b_ad_c);
    println!("  adfgx_v3 MAR29_k2  k=19 biIC-LDS:    {:.2}M/s ({:.2}s, chunk={:.0}ms)", ad29_eps/1e6, b_ad29_s, b_ad29_c);
    let _ = std::io::stdout().flush();

    if run_mode == "bench" { return; }

    if run_mode == "ablate_wbi" {
        println!("\n=== ADFGX v3 w_bi ABLATION (0.0 vs 0.25 vs 1.0 vs 4.0) ===");
        let m29_ord: Vec<u8> = {
            let mut pairs: Vec<(usize, usize)> = corp.adfgx_mar29_solved_control.key_ranks_1based.iter().enumerate().map(|(i, &r)| (r, i)).collect();
            pairs.sort();
            pairs.into_iter().map(|(_, i)| i as u8).collect()
        };
        let (syn19, syn19_ord) = plant_adfgx_syn(&[184, 66, 50, 82], 20263019, 19);
        let run_ab = |lbl: &str, ms: &[Vec<u8>], k: usize, w_bi: f32, rep: u32, ch: u32, it: u32, sd: u32, tord: Option<&[u8]>| -> AdfgxRun {
            let (gs, ev, cm, cands) = gpu.run_adfgx_v3(ms, k, 1.0, 0.05, w_bi, ch, it, 250, rep, sd, true, 192);
            let top_ic = cands[0].1;
            let top_bi = cands[0].2;
            let (bqg, _sic, _sbi, bord, pts, _mp) = cpu_v3::stage2_adfgx_polybius(ms, k, &cands, &dn_qg, sd ^ 0x99, 12, 12_000);
            let (tic, tbi, ex) = if let Some(t) = tord {
                let (_s, ic, bi) = cpu_v3::eval_adfgx_cpu(ms, t, k, 1.0, 0.05, w_bi);
                (Some(ic), Some(bi), Some(bord == t))
            } else { (None, None, None) };
            println!("  [{:28}] k={:2} w_bi={:.2} {:.1}M ({:.1}M/s, {:.0}ms) topIC={:.4} biIC={:.5} QG={:.4}{}{}",
                lbl, k, w_bi, ev as f64/1e6, (ev as f64/gs)/1e6, cm, top_ic, top_bi, bqg,
                tic.map(|x| format!(" trueIC={:.4}", x)).unwrap_or_default(),
                ex.map(|x| format!(" EXACT={}", x)).unwrap_or_default()
            );
            let _ = std::io::stdout().flush();
            AdfgxRun { label: lbl.into(), k, w_ic: 1.0, w_ent: 0.05, w_bi, replicas: rep, chains: ch, iters: it, total_evals: ev, gpu_sec: gs, gpu_eps: ev as f64/gs, max_chunk_ms: cm, top_ic, top_bi_ic: top_bi, best_qg: bqg, true_ic: tic, true_bi_ic: tbi, exact_key: ex, pts }
        };

        let mut ab_rows = Vec::new();
        for &wb in &[0.0f32, 0.25, 1.0, 4.0] {
            ab_rows.push(run_ab(&format!("SYN_k19_wbi_{}", wb), &syn19, 19, wb, 8, 16_384, 20_000, 1700 + (wb * 100.0) as u32, Some(&syn19_ord)));
            ab_rows.push(run_ab(&format!("POS_MAR29_k19_wbi_{}", wb), &mar29_sol_m, 19, wb, 8, 16_384, 20_000, 1800 + (wb * 100.0) as u32, Some(&m29_ord)));
        }

        let mut t5_w0 = Vec::new();
        println!("\n=== T5 MAR29_KEY2 @ w_bi=0.0 (IC+0.05*NegEnt+PT) ===");
        for k in [14usize, 16, 17, 18, 19, 20, 21, 22, 23] {
            t5_w0.push(run_ab(&format!("T5_MAR29_KEY2_w0_k{}", k), &mar29_k2_m, k, 0.0, 8, 16_384, 24_000, 1900 + k as u32, None));
        }

        let de_kw_path = format!("{}/wwi_keywords_de.txt", lm_dir);
        let de_by_k = load_keywords_by_len(&de_kw_path, 13, 24);
        let mut kw_w0 = Vec::new();
        for (tgt_name, ms) in [("T5_MAR29_KEY2_w0", &mar29_k2_m), ("T6_MAR13_ADFGX_w0", &mar13_m)] {
            let mut best_sc = f32::NEG_INFINITY;
            let mut best_word = String::new();
            let mut best_k = 0usize;
            let mut best_ord = Vec::new();
            let mut total_k = 0usize;
            let mut total_s = 0.0f64;
            for k in 14usize..=24 {
                let words = &de_by_k[k];
                if words.is_empty() { continue; }
                let mut packed = Vec::with_capacity(words.len() * 6);
                for w in words { packed.extend_from_slice(&cpu_v3::keyword_to_order(w.as_bytes())); }
                let (dt, top) = gpu.sweep_adfgx_keywords(ms, k, 1.0, 0.05, 0.0, &packed, words.len());
                total_k += words.len();
                total_s += dt;
                if let Some(&(s, idx)) = top.first() {
                    if s > best_sc {
                        best_sc = s; best_word = words[idx].clone(); best_k = k;
                        best_ord = unpack_ord(&cpu_v3::keyword_to_order(best_word.as_bytes()), k);
                    }
                }
            }
            let top_qg = if !best_ord.is_empty() {
                cpu_v3::stage2_adfgx_polybius(ms, best_k, &[(best_sc, 0.0, 0.0, best_ord)], &dn_qg, 4243, 16, 15_000).0
            } else { -10.0 };
            println!("  [KW {}] tested={} in {:.3}s ({:.1}M/s) top={:?} (k={}) sc={:.4} QG={:.4}",
                tgt_name, total_k, total_s, (total_k as f64 / total_s.max(1e-6)) / 1e6, best_word, best_k, best_sc, top_qg);
            kw_w0.push(KwResultRow {
                target: tgt_name.into(), k_range: "14..24".into(),
                keys_tested: total_k, gpu_sec: total_s, keys_per_sec: total_k as f64 / total_s.max(1e-6),
                top_word: best_word, top_k: best_k, top_score: best_sc, top_qg,
            });
        }

        let obj = serde_json::json!({
            "ablation_rows": ab_rows,
            "t5_mar29_key2_wbi0": t5_w0,
            "keyword_sweeps_wbi0": kw_w0,
        });
        let mut f = File::create("gpu_v3_wbi_ablation.json").unwrap();
        f.write_all(serde_json::to_string_pretty(&obj).unwrap().as_bytes()).unwrap();
        println!("\nWROTE gpu_v3_wbi_ablation.json");
        return;
    }

    // 3. CALIBRATION & ABLATION (Module 1: Ubchi v3)
    println!("\n=== MODULE 1 CALIBRATION & ABLATION (Standard SA vs Homotopy+PT | Book vs WWI LM) ===");
    let mut ubchi_calib = Vec::new();
    let run_u = |lbl: &str, lm: &str, ms: &[Vec<u8>], tb: &wgpu::Buffer, sc: f32, off: f32, qg: &[f32], k: usize, mode: u32, n: u32, ch: u32, it: u32, ck: u32, hom: bool, rep: u32, sd: u32, tord: Option<&[u8]>| -> UbchiRun {
        let (gs, ev, cm, cands) = gpu.run_ubchi_v3(ms, tb, sc, off, k, mode, n, ch, it, ck, hom, rep, sd, true, 192);
        let (bqg, _stg, bord, pts, _nl, rt_ok, rt_tot) = cpu_v3::stage2_ubchi_polish(ms, k, mode, n as usize, &cands, qg);
        let tqg = tord.map(|t| cpu_v3::score_qg(ms, t, k, mode, n as usize, qg));
        let ex = tord.map(|t| bord == t);
        println!("  [{:28}] k={:2} {:3} rep={} {:.1}M ({:.1}M/s, {:.0}ms) bestQG={:.4} rt={}/{}{}{}",
            lbl, k, if hom { "HOM" } else { "STD" }, rep, ev as f64/1e6, (ev as f64/gs)/1e6, cm, bqg, rt_ok, rt_tot,
            tqg.map(|x| format!(" trueQG={:.4}", x)).unwrap_or_default(),
            ex.map(|x| format!(" EXACT={}", x)).unwrap_or_default()
        );
        let _ = std::io::stdout().flush();
        UbchiRun { label: lbl.into(), lm: lm.into(), k, mode, n_nulls: n, homotopy: hom, replicas: rep, chains: ch, iters: it, total_evals: ev, gpu_sec: gs, gpu_eps: ev as f64/gs, max_chunk_ms: cm, best_qg: bqg, true_qg: tqg, exact_key: ex, rt_exact: rt_ok, rt_total: rt_tot, pts }
    };

    for &k in &[16usize, 18, 20] {
        let (syn, tord) = plant_ubchi_syn(&[74, 59, 73, 99], 20262000 + k as u32, k, 3);
        ubchi_calib.push(run_u(&format!("SYN_4p_k{}_STD_BOOK", k), "book_de_xsp", &syn, &bk_buf, bk_sc, bk_off, &bk_qg, k, 1, 3, 16_384, 16_000, 300, false, 1, 100 + k as u32, Some(&tord)));
        ubchi_calib.push(run_u(&format!("SYN_4p_k{}_HOM_PT_WWI", k), &dx_tag, &syn, &dx_buf, dx_sc, dx_off, &dx_qg, k, 1, 3, 16_384, 20_000, 300, true, 8, 200 + k as u32, Some(&tord)));
    }
    let d21_ord = &corp.ubchi_dt.positive_controls.key_dec21.order_0based;
    ubchi_calib.push(run_u("POS_DEC21_STD_BOOK", "book_de_xsp", &dec21_m, &bk_buf, bk_sc, bk_off, &bk_qg, 18, 1, 3, 16_384, 20_000, 300, false, 1, 301, Some(d21_ord)));
    ubchi_calib.push(run_u("POS_DEC21_STD_WWI", &dx_tag, &dec21_m, &dx_buf, dx_sc, dx_off, &dx_qg, 18, 1, 3, 16_384, 20_000, 300, false, 1, 302, Some(d21_ord)));
    ubchi_calib.push(run_u("POS_DEC21_HOM_PT_WWI", &dx_tag, &dec21_m, &dx_buf, dx_sc, dx_off, &dx_qg, 18, 1, 3, 32_768, 24_000, 250, true, 8, 303, Some(d21_ord)));

    let al266_ord = &corp.ubchi_dt.positive_controls.alachi_266.order_0based;
    ubchi_calib.push(run_u("POS_AL266_HOM_PT_WWI", &dx_tag, &al266_m, &dx_buf, dx_sc, dx_off, &dx_qg, 22, 1, 0, 32_768, 24_000, 300, true, 8, 304, Some(al266_ord)));

    // 4. LIVE MODULE 1 ASSAULT (T1 Dec 20, T2 ALACHI 114, T3 GH-DH FR)
    println!("\n=== MODULE 1 LIVE ASSAULT (Homotopy+PT + WWI Domain LM) ===");
    let mut t1_dec20 = Vec::new();
    for k in 17usize..=20 {
        t1_dec20.push(run_u(&format!("T1_DEC20_CLEAN3_w{}_n3", k), &dx_tag, &dec20_c3, &dx_buf, dx_sc, dx_off, &dx_qg, k, 1, 3, 32_768, 24_000, 350, true, 8, 410 + k as u32, None));
        t1_dec20.push(run_u(&format!("T1_DEC20_4RAW_w{}_n3", k), &dx_tag, &dec20_4r, &dx_buf, dx_sc, dx_off, &dx_qg, k, 1, 3, 32_768, 24_000, 300, true, 8, 420 + k as u32, None));
    }
    let mut t2_al114 = Vec::new();
    for k in 17usize..=22 {
        t2_al114.push(run_u(&format!("T2_AL114_DEX_w{}_n0", k), &dx_tag, &al114_m, &dx_buf, dx_sc, dx_off, &dx_qg, k, 1, 0, 32_768, 24_000, 400, true, 8, 510 + k as u32, None));
    }
    t2_al114.push(run_u("T2_AL114_DENOSP_w22_n0", &dn_tag, &al114_m, &dn_buf, dn_sc, dn_off, &dn_qg, 22, 1, 0, 32_768, 24_000, 400, true, 8, 522, None));

    let mut t3_ghdh = Vec::new();
    for k in 15usize..=22 {
        t3_ghdh.push(run_u(&format!("T3_GHDH_DBL_w{}", k), &fr_tag, &ghdh_m, &fr_buf, fr_sc, fr_off, &fr_qg, k, 1, 0, 16_384, 24_000, 250, true, 8, 610 + k as u32, None));
    }

    // 5. MODULE 2: ADFGX v3 (biIC + IC + NegEnt + Parallel Tempering!)
    println!("\n=== MODULE 2: ADFGX v3 CALIBRATION & LIVE ASSAULT (biIC+IC+NegEnt+PT) ===");
    let mut adfgx_calib = Vec::new();
    let run_a = |lbl: &str, ms: &[Vec<u8>], qg: &[f32], k: usize, w_ic: f32, w_ent: f32, w_bi: f32, rep: u32, ch: u32, it: u32, ck: u32, sd: u32, tord: Option<&[u8]>| -> AdfgxRun {
        let (gs, ev, cm, cands) = gpu.run_adfgx_v3(ms, k, w_ic, w_ent, w_bi, ch, it, ck, rep, sd, true, 192);
        let top_ic = cands[0].1;
        let top_bi = cands[0].2;
        let (bqg, _sic, _sbi, bord, pts, _mp) = cpu_v3::stage2_adfgx_polybius(ms, k, &cands, qg, sd ^ 0x99, 12, 12_000);
        let (tic, tbi, ex) = if let Some(t) = tord {
            let (_s, ic, bi) = cpu_v3::eval_adfgx_cpu(ms, t, k, w_ic, w_ent, w_bi);
            (Some(ic), Some(bi), Some(bord == t))
        } else { (None, None, None) };
        println!("  [{:26}] k={:2} rep={} {:.1}M ({:.1}M/s, {:.0}ms) topIC={:.4} biIC={:.5} QG={:.4}{}{}",
            lbl, k, rep, ev as f64/1e6, (ev as f64/gs)/1e6, cm, top_ic, top_bi, bqg,
            tic.map(|x| format!(" trueIC={:.4}", x)).unwrap_or_default(),
            ex.map(|x| format!(" EXACT={}", x)).unwrap_or_default()
        );
        let _ = std::io::stdout().flush();
        AdfgxRun { label: lbl.into(), k, w_ic, w_ent, w_bi, replicas: rep, chains: ch, iters: it, total_evals: ev, gpu_sec: gs, gpu_eps: ev as f64/gs, max_chunk_ms: cm, top_ic, top_bi_ic: top_bi, best_qg: bqg, true_ic: tic, true_bi_ic: tbi, exact_key: ex, pts }
    };

    for &k in &[17usize, 19, 20, 21, 22] {
        let (syn, tord) = plant_adfgx_syn(&[184, 66, 50, 82], 20263000 + k as u32, k);
        adfgx_calib.push(run_a(&format!("SYN_ADFGX_382_k{}", k), &syn, &dn_qg, k, 1.0, 0.05, 4.0, 8, 16_384, 18_000, 250, 700 + k as u32, Some(&tord)));
    }
    // MAR29 real solved 5-message positive control (382 chars, k=19)!
    let m29_ord: Vec<u8> = {
        let mut pairs: Vec<(usize, usize)> = corp.adfgx_mar29_solved_control.key_ranks_1based.iter().enumerate().map(|(i, &r)| (r, i)).collect();
        pairs.sort();
        pairs.into_iter().map(|(_, i)| i as u8).collect()
    };
    adfgx_calib.push(run_a("POS_MAR29_5m_k19", &mar29_sol_m, &dn_qg, 19, 1.0, 0.05, 4.0, 8, 16_384, 20_000, 250, 799, Some(&m29_ord)));

    // T5: 29 March 1918 Unrecovered 2nd ADFGX Key (no12_25, no14, no74, no1 — 336 pos, 326 known, 10 masked '?')
    let mut t5_mar29 = Vec::new();
    for k in [14usize, 16, 17, 18, 19, 20, 21, 22, 23] {
        t5_mar29.push(run_a(&format!("T5_MAR29_KEY2_w{}", k), &mar29_k2_m, &dn_qg, k, 1.0, 0.05, 4.0, 8, 16_384, 24_000, 250, 800 + k as u32, None));
    }
    // T6: 13 March 1918 ADFGX (4 intercepts, 382 chars) with biIC+IC+NegEnt+PT
    let mut t6_mar13 = Vec::new();
    for k in 17usize..=23 {
        t6_mar13.push(run_a(&format!("T6_MAR13_biIC_w{}", k), &mar13_m, &dn_qg, k, 1.0, 0.05, 4.0, 8, 16_384, 24_000, 250, 900 + k as u32, None));
    }

    // 6. T4: GPU HISTORICAL KEYWORD / PASSPHRASE SWEEP (if Desk 1's dictionaries are present!)
    println!("\n=== T4: GPU HISTORICAL KEYWORD / PASSPHRASE SWEEP ===");
    let mut kw_rows = Vec::new();
    let de_kw_path = format!("{}/wwi_keywords_de.txt", lm_dir);
    let fr_kw_path = format!("{}/wwi_keywords_fr.txt", lm_dir);
    let de_by_k = load_keywords_by_len(&de_kw_path, 13, 24);
    let fr_by_k = load_keywords_by_len(&fr_kw_path, 14, 24);
    let de_tot: usize = de_by_k.iter().map(|v| v.len()).sum();
    let fr_tot: usize = fr_by_k.iter().map(|v| v.len()).sum();
    println!("Loaded keywords: DE={} ({}) | FR={} ({})", de_tot, de_kw_path, fr_tot, fr_kw_path);

    if de_tot > 0 {
        // Control sanity check: verify known solved ALACHI 266 key/passphrase scores top if present, plus run sweep on T1, T2, T5, T6
        for (tgt_name, ms, k_lo, k_hi, is_adfgx, n_nulls, qg_ref, tb, sc, off) in [
            ("T1_DEC20_CLEAN3", &dec20_c3, 14usize, 22usize, false, 3u32, &dx_qg, &dx_buf, dx_sc, dx_off),
            ("T2_ALACHI114", &al114_m, 14, 24, false, 0, &dx_qg, &dx_buf, dx_sc, dx_off),
            ("T5_MAR29_KEY2", &mar29_k2_m, 14, 24, true, 0, &dn_qg, &dx_buf, dx_sc, dx_off),
            ("T6_MAR13_ADFGX", &mar13_m, 14, 24, true, 0, &dn_qg, &dx_buf, dx_sc, dx_off),
        ] {
            let mut best_sc = f32::NEG_INFINITY;
            let mut best_word = String::new();
            let mut best_k = 0usize;
            let mut best_ord = Vec::new();
            let mut total_k = 0usize;
            let mut total_s = 0.0f64;
            for k in k_lo..=k_hi {
                let words = &de_by_k[k];
                if words.is_empty() { continue; }
                let mut packed = Vec::with_capacity(words.len() * 6);
                for w in words {
                    packed.extend_from_slice(&cpu_v3::keyword_to_order(w.as_bytes()));
                }
                let (dt, top) = if is_adfgx {
                    gpu.sweep_adfgx_keywords(ms, k, 1.0, 0.05, 4.0, &packed, words.len())
                } else {
                    gpu.sweep_ubchi_keywords(ms, tb, sc, off, k, 1, n_nulls, &packed, words.len())
                };
                total_k += words.len();
                total_s += dt;
                if let Some(&(s, idx)) = top.first() {
                    if s > best_sc {
                        best_sc = s;
                        best_word = words[idx].clone();
                        best_k = k;
                        let p = cpu_v3::keyword_to_order(best_word.as_bytes());
                        best_ord = unpack_ord(&p, k);
                    }
                }
            }
            let top_qg = if is_adfgx && !best_ord.is_empty() {
                cpu_v3::stage2_adfgx_polybius(ms, best_k, &[(best_sc, 0.0, 0.0, best_ord)], qg_ref, 4242, 16, 15_000).0
            } else if !best_ord.is_empty() {
                cpu_v3::score_qg(ms, &best_ord, best_k, 1, n_nulls as usize, qg_ref)
            } else { -10.0 };
            println!("  [KW {}] tested={} in {:.2}s ({:.1}M/s) top={:?} (k={}) sc={:.4} QG={:.4}",
                tgt_name, total_k, total_s, (total_k as f64 / total_s.max(1e-6)) / 1e6, best_word, best_k, best_sc, top_qg);
            kw_rows.push(KwResultRow {
                target: tgt_name.into(), k_range: format!("{}..{}", k_lo, k_hi),
                keys_tested: total_k, gpu_sec: total_s, keys_per_sec: total_k as f64 / total_s.max(1e-6),
                top_word: best_word, top_k: best_k, top_score: best_sc, top_qg,
            });
        }
    }
    if fr_tot > 0 {
        let mut best_sc = f32::NEG_INFINITY;
        let mut best_word = String::new();
        let mut best_k = 0usize;
        let mut best_ord = Vec::new();
        let mut total_k = 0usize;
        let mut total_s = 0.0f64;
        for k in 14usize..=24 {
            let words = &fr_by_k[k];
            if words.is_empty() { continue; }
            let mut packed = Vec::with_capacity(words.len() * 6);
            for w in words { packed.extend_from_slice(&cpu_v3::keyword_to_order(w.as_bytes())); }
            let (dt, top) = gpu.sweep_ubchi_keywords(&ghdh_m, &fr_buf, fr_sc, fr_off, k, 1, 0, &packed, words.len());
            total_k += words.len();
            total_s += dt;
            if let Some(&(s, idx)) = top.first() {
                if s > best_sc {
                    best_sc = s; best_word = words[idx].clone(); best_k = k;
                    best_ord = unpack_ord(&cpu_v3::keyword_to_order(best_word.as_bytes()), k);
                }
            }
        }
        let top_qg = if !best_ord.is_empty() { cpu_v3::score_qg(&ghdh_m, &best_ord, best_k, 1, 0, &fr_qg) } else { -10.0 };
        println!("  [KW T3_GHDH_FR] tested={} in {:.2}s ({:.1}M/s) top={:?} (k={}) sc={:.4} QG={:.4}",
            total_k, total_s, (total_k as f64 / total_s.max(1e-6)) / 1e6, best_word, best_k, best_sc, top_qg);
        kw_rows.push(KwResultRow {
            target: "T3_GHDH_FR".into(), k_range: "14..24".into(),
            keys_tested: total_k, gpu_sec: total_s, keys_per_sec: total_k as f64 / total_s.max(1e-6),
            top_word: best_word, top_k: best_k, top_score: best_sc, top_qg,
        });
    }

    let out_obj = serde_json::json!({
        "adapter_name": gpu.info.name,
        "adapter_backend": format!("{:?}", gpu.info.backend),
        "adapter_vendor": gpu.info.vendor,
        "adapter_device": gpu.info.device,
        "adapter_driver_info": gpu.info.driver_info,
        "max_wg_storage_size": gpu.limits.max_compute_workgroup_storage_size,
        "lm_tags": { "de_xsp": dx_tag, "de_nosp": dn_tag, "fr": fr_tag },
        "parity": { "ubchi_v3_max_abs_diff": u_max_d, "adfgx_v3_max_abs_diff": a_max_d },
        "benchmarks": {
            "ubchi_v3_al114_k18_n0_eps": al_eps,
            "ubchi_v3_dec21_k18_n3_eps": d21_eps,
            "adfgx_v3_mar13_k19_eps": ad13_eps,
            "adfgx_v3_mar29_k2_k19_eps": ad29_eps,
        },
        "ubchi_calibration": ubchi_calib,
        "t1_dec20": t1_dec20,
        "t2_alachi114": t2_al114,
        "t3_ghdh_fr": t3_ghdh,
        "adfgx_calibration": adfgx_calib,
        "t5_mar29_key2": t5_mar29,
        "t6_mar13": t6_mar13,
        "t4_keyword_sweep": kw_rows,
    });
    let mut f = File::create("gpu_v3_raw.json").unwrap();
    f.write_all(serde_json::to_string_pretty(&out_obj).unwrap().as_bytes()).unwrap();
    println!("\nWROTE gpu_v3_raw.json");
}
