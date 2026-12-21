mod cpu_22b;

use bytemuck::{Pod, Zeroable};
use serde::{Deserialize, Serialize};
use std::collections::HashSet;
use std::fs::{self, File};
use std::io::{BufRead, BufReader, Read, Write};
use std::path::Path;
use std::time::Instant;
use wgpu::util::DeviceExt;

const WG_SIZE: u32 = 32;
const MAX_ADFGVX_CT: usize = 2048;
const MAX_UBCHI_CT: usize = 1024;
const MAX_MSGS: usize = 16;

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct AdfgvxParams {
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
    _pad0: u32,
    _pad1: u32,
    t_min: f32,
    t_max: f32,
    w_ic: f32,
    w_ent: f32,
    tg_scale: f32,
    tg_offset: f32,
    _pad2: f32,
    _pad3: f32,
    msg_off: [[u32; 4]; 4],
    msg_len: [[u32; 4]; 4],
    fixed_sq: [[u32; 4]; 9],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct AdfgvxState {
    best_score: f32,
    cur_score: f32,
    best_ic: f32,
    best_ent: f32,
    rng: u32,
    _pad0: u32,
    cur_ord: [u32; 6],
    best_ord: [u32; 6],
}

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
    do_init: u32,
    do_polish: u32,
    num_replicas: u32,
    crib_len: u32,
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
    crib_w: f32,
    crib_exact_bonus: f32,
    msg_off: [[u32; 4]; 4],
    msg_len: [[u32; 4]; 4],
    crib: [[u32; 4]; 6],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct UbchiState {
    best_score: f32,
    cur_score: f32,
    best_lm: f32,
    best_crib_hits: u32,
    rng: u32,
    _pad0: u32,
    cur_ord: [u32; 6],
    best_ord: [u32; 6],
}

fn unpack_ord(p: &[u32; 6], k: usize) -> Vec<u8> {
    (0..k).map(|i| ((p[i >> 2] >> ((i & 3) * 8)) & 0xff) as u8).collect()
}

fn pack_msgs_16<const N: usize>(msgs: &[Vec<u8>]) -> ([u32; N], [[u32; 4]; 4], [[u32; 4]; 4], usize) {
    let mut flat = [0u32; N];
    let mut off = [[0u32; 4]; 4];
    let mut len = [[0u32; 4]; 4];
    let mut pos = 0usize;
    let mut used = 0usize;
    for m in msgs.iter().take(MAX_MSGS) {
        if pos + m.len() > N { break; }
        off[used >> 2][used & 3] = pos as u32;
        len[used >> 2][used & 3] = m.len() as u32;
        for &b in m { flat[pos] = b as u32; pos += 1; }
        used += 1;
    }
    (flat, off, len, used)
}

fn pack_sq36(sq: &[u8; 36]) -> [[u32; 4]; 9] {
    let mut arr = [[0u32; 4]; 9];
    for (i, &ch) in sq.iter().enumerate() { arr[i >> 2][i & 3] = ch as u32; }
    arr
}

fn pack_crib(crib: &[u8]) -> [[u32; 4]; 6] {
    let mut arr = [[0u32; 4]; 6];
    for (i, &ch) in crib.iter().take(24).enumerate() { arr[i >> 2][i & 3] = ch as u32; }
    arr
}

struct GpuForge22 {
    device: wgpu::Device,
    queue: wgpu::Queue,
    info: wgpu::AdapterInfo,
    limits: wgpu::Limits,
    a_bgl: wgpu::BindGroupLayout,
    a_sa_pipe: wgpu::ComputePipeline,
    a_fsq_pipe: wgpu::ComputePipeline,
    a_kw_pipe: wgpu::ComputePipeline,
    u_bgl: wgpu::BindGroupLayout,
    u_sa_pipe: wgpu::ComputePipeline,
    u_kw_pipe: wgpu::ComputePipeline,
}

impl GpuForge22 {
    async fn new() -> Self {
        let instance = wgpu::Instance::new(wgpu::InstanceDescriptor {
            backends: wgpu::Backends::VULKAN,
            ..wgpu::InstanceDescriptor::new_without_display_handle()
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
                label: Some("adfgvx_forge"),
                required_features: wgpu::Features::empty(),
                required_limits: limits.clone(),
                experimental_features: wgpu::ExperimentalFeatures::disabled(),
                memory_hints: wgpu::MemoryHints::Performance,
                default_queue: Default::default(),
                trace: wgpu::Trace::Off,
            })
            .await
            .expect("request_device failed");

        let mk_bgl = |lbl: &str| {
            let e = |binding: u32, ty: wgpu::BufferBindingType| wgpu::BindGroupLayoutEntry {
                binding, visibility: wgpu::ShaderStages::COMPUTE,
                ty: wgpu::BindingType::Buffer { ty, has_dynamic_offset: false, min_binding_size: None },
                count: None,
            };
            device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
                label: Some(lbl),
                entries: &[
                    e(0, wgpu::BufferBindingType::Uniform),
                    e(1, wgpu::BufferBindingType::Storage { read_only: true }),
                    e(2, wgpu::BufferBindingType::Storage { read_only: true }),
                    e(3, wgpu::BufferBindingType::Storage { read_only: false }),
                    e(4, wgpu::BufferBindingType::Storage { read_only: true }),
                    e(5, wgpu::BufferBindingType::Storage { read_only: false }),
                ],
            })
        };
        let a_bgl = mk_bgl("a_bgl");
        let a_sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("adfgvx"), source: wgpu::ShaderSource::Wgsl(include_str!("adfgvx.wgsl").into()),
        });
        let a_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("a_pl"), bind_group_layouts: &[Some(&a_bgl)], immediate_size: 0,
        });
        let mk_p = |pl: &wgpu::PipelineLayout, sh: &wgpu::ShaderModule, ep: &str| {
            device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
                label: Some(ep), layout: Some(pl), module: sh, entry_point: Some(ep),
                compilation_options: Default::default(), cache: None,
            })
        };
        let a_sa_pipe = mk_p(&a_pl, &a_sh, "main_sa");
        let a_fsq_pipe = mk_p(&a_pl, &a_sh, "main_fixed_sq");
        let a_kw_pipe = mk_p(&a_pl, &a_sh, "main_kw");

        let u_bgl = mk_bgl("u_bgl");
        let u_sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("ubchi_open"), source: wgpu::ShaderSource::Wgsl(include_str!("ubchi_open.wgsl").into()),
        });
        let u_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("u_pl"), bind_group_layouts: &[Some(&u_bgl)], immediate_size: 0,
        });
        let u_sa_pipe = mk_p(&u_pl, &u_sh, "main_sa");
        let u_kw_pipe = mk_p(&u_pl, &u_sh, "main_kw");

        Self { device, queue, info, limits, a_bgl, a_sa_pipe, a_fsq_pipe, a_kw_pipe, u_bgl, u_sa_pipe, u_kw_pipe }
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

    #[allow(clippy::too_many_arguments)]
    fn run_adfgvx_sa(
        &self, msgs: &[Vec<u8>], tg_buf: &wgpu::Buffer, tg_scale: f32, tg_offset: f32,
        k: usize, fixed_sq: Option<&[u8; 36]>, num_chains: u32, total_iters: u32, chunk_iters: u32,
        num_replicas: u32, seed: u32, do_polish: bool, top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, f32, Vec<u8>)>) {
        let (flat, moff, mlen, used) = pack_msgs_16::<MAX_ADFGVX_CT>(msgs);
        let ct_buf = self.upload_u32("act", &flat);
        let st_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("ast"), contents: bytemuck::cast_slice(&vec![AdfgvxState::zeroed(); num_chains as usize]),
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
        });
        let d_kw = self.upload_u32("dkw", &[0u32; 6]);
        let d_sc = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("dsc"), contents: bytemuck::cast_slice(&[0f32; 1]), usage: wgpu::BufferUsages::STORAGE,
        });
        let is_fsq = fixed_sq.is_some();
        let mut p = AdfgvxParams {
            k: k as u32, iters: 0, step_offset: 0, total_iters, num_msgs: used as u32, num_chains, seed, num_replicas,
            do_init: 1, do_polish: 0, _pad0: 0, _pad1: 0,
            t_min: if is_fsq { 0.008 } else { 0.0005 },
            t_max: if is_fsq { 0.45 } else { 0.015 },
            w_ic: 1.0, w_ent: 0.05, tg_scale, tg_offset, _pad2: 0.0, _pad3: 0.0,
            msg_off: moff, msg_len: mlen, fixed_sq: fixed_sq.map(pack_sq36).unwrap_or([[0; 4]; 9]),
        };
        let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("ap"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("abg"), layout: &self.a_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: st_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: d_kw.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 5, resource: d_sc.as_entire_binding() },
            ],
        });
        let pipe = if is_fsq { &self.a_fsq_pipe } else { &self.a_sa_pipe };
        let n_wg = (num_chains + WG_SIZE - 1) / WG_SIZE;
        let t0 = Instant::now();
        let mut max_cm = 0.0f64;
        let mut done = 0u32;
        if total_iters == 0 {
            self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
        } else {
            while done < total_iters {
                let it = (total_iters - done).min(chunk_iters);
                p.iters = it; p.step_offset = done; p.do_init = u32::from(done == 0);
                p.do_polish = u32::from(do_polish && done + it >= total_iters);
                self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
                self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
                max_cm = max_cm.max(tc.elapsed().as_secs_f64() * 1000.0);
                done += it;
            }
        }
        let sec = t0.elapsed().as_secs_f64().max(1e-9);
        let sts: Vec<AdfgvxState> = self.read_buf(&st_buf, num_chains as usize);
        let mut cands: Vec<(f32, f32, Vec<u8>)> = sts.iter().map(|s| (s.best_score, s.best_ic, unpack_ord(&s.best_ord, k))).collect();
        cands.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        cands.truncate(top_n);
        (sec, num_chains as u64 * total_iters.max(1) as u64, max_cm, cands)
    }

    fn sweep_adfgvx_batch(&self, msgs: &[Vec<u8>], tg_buf: &wgpu::Buffer, k: usize, packed_keys: &[u32], n_keys: usize, top_k: usize) -> (f64, Vec<(f32, usize)>) {
        if n_keys == 0 { return (0.0, Vec::new()); }
        let (flat, moff, mlen, used) = pack_msgs_16::<MAX_ADFGVX_CT>(msgs);
        let ct_buf = self.upload_u32("akwct", &flat);
        let d_st = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("dst"), contents: bytemuck::bytes_of(&AdfgvxState::zeroed()), usage: wgpu::BufferUsages::STORAGE,
        });
        let chunk_cap = 262_144usize;
        let t0 = Instant::now();
        let mut top: Vec<(f32, usize)> = Vec::new();
        let mut off = 0usize;
        while off < n_keys {
            let cnt = (n_keys - off).min(chunk_cap);
            let kw_buf = self.upload_u32("akwk", &packed_keys[off * 6..(off + cnt) * 6]);
            let sc_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
                label: Some("akws"), size: (cnt * 4) as u64,
                usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC, mapped_at_creation: false,
            });
            let p = AdfgvxParams {
                k: k as u32, iters: 0, step_offset: 0, total_iters: 0, num_msgs: used as u32, num_chains: cnt as u32,
                seed: 0, num_replicas: 1, do_init: 0, do_polish: 0, _pad0: 0, _pad1: 0,
                t_min: 0.0, t_max: 0.0, w_ic: 1.0, w_ent: 0.05, tg_scale: 1.0, tg_offset: 0.0, _pad2: 0.0, _pad3: 0.0,
                msg_off: moff, msg_len: mlen, fixed_sq: [[0; 4]; 9],
            };
            let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
                label: Some("akwp"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM,
            });
            let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: Some("akwbg"), layout: &self.a_bgl,
                entries: &[
                    wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 3, resource: d_st.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 4, resource: kw_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 5, resource: sc_buf.as_entire_binding() },
                ],
            });
            let n_wg = ((cnt as u32) + WG_SIZE - 1) / WG_SIZE;
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.a_kw_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish()));
            let sc: Vec<f32> = self.read_buf(&sc_buf, cnt);
            for (i, &s) in sc.iter().enumerate() {
                if top.len() < top_k { top.push((s, off + i)); if top.len() == top_k { top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal)); } }
                else if s > top[top_k - 1].0 { top[top_k - 1] = (s, off + i); top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal)); }
            }
            off += cnt;
        }
        top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        (t0.elapsed().as_secs_f64().max(1e-9), top)
    }

    #[allow(clippy::too_many_arguments)]
    fn run_ubchi_sa(
        &self, msgs: &[Vec<u8>], tg_buf: &wgpu::Buffer, tg_scale: f32, tg_offset: f32,
        k: usize, mode: u32, n_nulls: u32, crib: &[u8], crib_w: f32,
        num_chains: u32, total_iters: u32, chunk_iters: u32, num_replicas: u32, seed: u32, top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, f32, u32, Vec<u8>)>) {
        let (flat, moff, mlen, used) = pack_msgs_16::<MAX_UBCHI_CT>(msgs);
        let ct_buf = self.upload_u32("uct", &flat);
        let st_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("ust"), contents: bytemuck::cast_slice(&vec![UbchiState::zeroed(); num_chains as usize]),
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
        });
        let d_kw = self.upload_u32("udkw", &[0u32; 6]);
        let d_sc = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("udsc"), contents: bytemuck::cast_slice(&[0f32; 1]), usage: wgpu::BufferUsages::STORAGE,
        });
        let mut p = UbchiParams {
            k: k as u32, iters: 0, step_offset: 0, total_iters, mode, n_nulls, num_msgs: used as u32, num_chains,
            seed, do_init: 1, do_polish: 0, num_replicas, crib_len: crib.len() as u32, _pad0: 0,
            t_min: 0.008, t_max: 0.45, tg_scale, tg_offset, crib_w, crib_exact_bonus: if crib.is_empty() { 0.0 } else { 1.0 },
            msg_off: moff, msg_len: mlen, crib: pack_crib(crib),
        };
        let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("up"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("ubg"), layout: &self.u_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: st_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: d_kw.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 5, resource: d_sc.as_entire_binding() },
            ],
        });
        let n_wg = (num_chains + WG_SIZE - 1) / WG_SIZE;
        let t0 = Instant::now();
        let mut max_cm = 0.0f64;
        let mut done = 0u32;
        if total_iters == 0 {
            self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.u_sa_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
        } else {
            while done < total_iters {
                let it = (total_iters - done).min(chunk_iters);
                p.iters = it; p.step_offset = done; p.do_init = u32::from(done == 0); p.do_polish = u32::from(done + it >= total_iters);
                self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.u_sa_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
                self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
                max_cm = max_cm.max(tc.elapsed().as_secs_f64() * 1000.0);
                done += it;
            }
        }
        let sec = t0.elapsed().as_secs_f64().max(1e-9);
        let sts: Vec<UbchiState> = self.read_buf(&st_buf, num_chains as usize);
        let mut cands: Vec<(f32, f32, u32, Vec<u8>)> = sts.iter().map(|s| (s.best_score, s.best_lm, s.best_crib_hits, unpack_ord(&s.best_ord, k))).collect();
        cands.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        cands.truncate(top_n);
        (sec, num_chains as u64 * total_iters.max(1) as u64, max_cm, cands)
    }

    #[allow(clippy::too_many_arguments)]
    fn sweep_ubchi_batch(&self, msgs: &[Vec<u8>], tg_buf: &wgpu::Buffer, tg_scale: f32, tg_offset: f32, k: usize, mode: u32, n_nulls: u32, packed_keys: &[u32], n_keys: usize, top_k: usize) -> (f64, Vec<(f32, usize)>) {
        if n_keys == 0 { return (0.0, Vec::new()); }
        let (flat, moff, mlen, used) = pack_msgs_16::<MAX_UBCHI_CT>(msgs);
        let ct_buf = self.upload_u32("ukwct", &flat);
        let d_st = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("udst"), contents: bytemuck::bytes_of(&UbchiState::zeroed()), usage: wgpu::BufferUsages::STORAGE,
        });
        let chunk_cap = 262_144usize;
        let t0 = Instant::now();
        let mut top: Vec<(f32, usize)> = Vec::new();
        let mut off = 0usize;
        while off < n_keys {
            let cnt = (n_keys - off).min(chunk_cap);
            let kw_buf = self.upload_u32("ukwk", &packed_keys[off * 6..(off + cnt) * 6]);
            let sc_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
                label: Some("ukws"), size: (cnt * 4) as u64,
                usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC, mapped_at_creation: false,
            });
            let p = UbchiParams {
                k: k as u32, iters: 0, step_offset: 0, total_iters: 0, mode, n_nulls, num_msgs: used as u32, num_chains: cnt as u32,
                seed: 0, do_init: 0, do_polish: 0, num_replicas: 1, crib_len: 0, _pad0: 0,
                t_min: 0.0, t_max: 0.0, tg_scale, tg_offset, crib_w: 0.0, crib_exact_bonus: 0.0,
                msg_off: moff, msg_len: mlen, crib: [[0; 4]; 6],
            };
            let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
                label: Some("ukwp"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM,
            });
            let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: Some("ukwbg"), layout: &self.u_bgl,
                entries: &[
                    wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 3, resource: d_st.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 4, resource: kw_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 5, resource: sc_buf.as_entire_binding() },
                ],
            });
            let n_wg = ((cnt as u32) + WG_SIZE - 1) / WG_SIZE;
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.u_kw_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish()));
            let sc: Vec<f32> = self.read_buf(&sc_buf, cnt);
            for (i, &s) in sc.iter().enumerate() {
                if top.len() < top_k { top.push((s, off + i)); if top.len() == top_k { top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal)); } }
                else if s > top[top_k - 1].0 { top[top_k - 1] = (s, off + i); top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal)); }
            }
            off += cnt;
        }
        top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        (t0.elapsed().as_secs_f64().max(1e-9), top)
    }
}

fn load_lm_bundle(lm_dir: &str, prefix: &str, fb_dir: &str, fb_prefix: &str) -> (Vec<i8>, Vec<u32>, f32, f32, Vec<f32>) {
    let i8_p = format!("{}/{}_tg_i8.bin", lm_dir, prefix);
    let qg_p = format!("{}/{}_qg_f32.bin", lm_dir, prefix);
    let man_p = format!("{}/HUNT20A_MANIFEST.json", lm_dir);
    if Path::new(&i8_p).exists() && Path::new(&qg_p).exists() && Path::new(&man_p).exists() {
        let man: serde_json::Value = serde_json::from_str(&fs::read_to_string(&man_p).unwrap()).unwrap();
        let sub = if prefix.contains("xsp") { "xsp" } else { "nosp" };
        let meta = &man["language_models"][sub][format!("{}_tg_i8.bin", prefix)];
        let scale = meta["scale"].as_f64().unwrap() as f32;
        let offset = meta["offset"].as_f64().unwrap() as f32;
        let (vals, packed) = cpu_22b::load_i8_bin_packed(&i8_p);
        let qg = cpu_22b::load_f32_bin(&qg_p, cpu_22b::QG_SIZE);
        println!("Loaded WWI LM [{}]: scale={:.6} offset={:.6}", prefix, scale, offset);
        return (vals, packed, scale, offset, qg);
    }
    let tg_p = format!("{}/{}_tg.bin", fb_dir, fb_prefix);
    let qg_name = if fb_prefix == "de_nosp" { "de_quad.bin".to_string() } else { format!("{}_quad.bin", fb_prefix) };
    let tg_f32 = cpu_22b::load_f32_bin(&tg_p, cpu_22b::TG_SIZE);
    let (vals, packed, scale, offset) = cpu_22b::quantize_tg_f32_to_i8(&tg_f32);
    let qg = cpu_22b::load_f32_bin(&format!("{}/{}", fb_dir, qg_name), cpu_22b::QG_SIZE);
    println!("Loaded fallback LM [{}]: scale={:.6} offset={:.6}", fb_prefix, scale, offset);
    (vals, packed, scale, offset, qg)
}

fn build_windows_compact(txt: &str, k: usize, cap: usize) -> (Vec<u32>, Vec<String>, usize) {
    let mut seen = HashSet::<u64>::with_capacity(cap.min(1_200_000));
    let mut packed = Vec::<u32>::new();
    let mut phrases = Vec::<String>::new();
    let mut raw_w = 0usize;
    let mut compact = Vec::<u8>::with_capacity(txt.len());
    let mut ws = Vec::<usize>::new();
    let mut in_w = false;
    for &b in txt.as_bytes() {
        if b.is_ascii_uppercase() {
            if !in_w { ws.push(compact.len()); in_w = true; }
            compact.push(b);
        } else { in_w = false; }
    }
    for &p in &ws {
        if p + k > compact.len() { break; }
        raw_w += 1;
        let sl = &compact[p..p + k];
        let o = cpu_22b::keyword_to_order(sl);
        if seen.insert(cpu_22b::hash_packed_ord(&o)) {
            packed.extend_from_slice(&o);
            phrases.push(String::from_utf8_lossy(sl).to_string());
            if phrases.len() >= cap { return (packed, phrases, raw_w); }
        }
    }
    let mut i = 0usize;
    while i + k <= compact.len() && phrases.len() < cap {
        raw_w += 1;
        let sl = &compact[i..i + k];
        let o = cpu_22b::keyword_to_order(sl);
        if seen.insert(cpu_22b::hash_packed_ord(&o)) {
            packed.extend_from_slice(&o);
            phrases.push(String::from_utf8_lossy(sl).to_string());
        }
        i += 1;
    }
    (packed, phrases, raw_w)
}

fn load_kw_list(path: &str, k: usize) -> Vec<String> {
    if !Path::new(path).exists() { return Vec::new(); }
    let f = File::open(path).unwrap();
    let mut out = Vec::new();
    for line in BufReader::new(f).lines().flatten() {
        let s: String = line.trim().bytes().filter(|b| b.is_ascii_alphabetic()).map(|b| b.to_ascii_uppercase() as char).collect();
        if s.len() == k { out.push(s); }
    }
    out
}

#[derive(Deserialize)]
struct Stage22Input {
    adfgvx_controls: Vec<AdfgvxControl>,
    adfgvx_halfkeys: Vec<AdfgvxHalfKey>,
    open_adfgvx_clusters: Vec<AdfgvxClusterIn>,
    open_transposition_clusters: Vec<TransClusterIn>,
}
#[derive(Deserialize)]
struct AdfgvxControl { label: String, width: usize, order_0based: Vec<u8>, square_36: String, cts: Vec<String> }
#[derive(Deserialize)]
struct AdfgvxHalfKey { label: String, width: usize, order_0based: Vec<u8>, square_36: String }
#[derive(Deserialize)]
struct AdfgvxClusterIn { label: String, cts: Vec<String>, widths: Vec<usize> }
#[derive(Deserialize)]
struct TransClusterIn { label: String, lang: String, mode: u32, n_nulls: u32, widths: Vec<usize>, cribs: Vec<String>, cts: Vec<String> }

#[derive(Serialize)]
struct ParityOut { adfgvx_ic_max_abs_diff: f32, adfgvx_fsq_max_abs_diff: f32, ubchi_open_max_abs_diff: f32 }

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mode = args.get(1).map(|s| s.as_str()).unwrap_or("full");
    let lm_dir = args.get(2).map(|s| s.as_str()).unwrap_or("../../sortie20/hunt20a_wwi_domain_lm");
    let fb_dir = args.get(3).map(|s| s.as_str()).unwrap_or("../../sortie19/hunt19a_gpu_ubchi_dt/lms");
    let d1_dir = args.get(4).map(|s| s.as_str()).unwrap_or("../../sortie21/hunt21a_forensics_corpora");
    pollster::block_on(async_main(mode, lm_dir, fb_dir, d1_dir));
}

async fn async_main(run_mode: &str, lm_dir: &str, fb_dir: &str, d1_dir: &str) {
    let gpu = GpuForge22::new().await;
    println!("GPU: {:?} | backend={:?} | max_wg_storage={}B", gpu.info.name, gpu.info.backend, gpu.limits.max_compute_workgroup_storage_size);

    let (dx_i8, dx_pk, dx_sc, dx_off, dx_qg) = load_lm_bundle(lm_dir, "wwi_de_xsp", fb_dir, "de_xsp");
    let (dn_i8, dn_pk, dn_sc, dn_off, dn_qg) = load_lm_bundle(lm_dir, "wwi_de_nosp", fb_dir, "de_nosp");
    let (_fr_i8, fr_pk, fr_sc, fr_off, fr_qg) = load_lm_bundle(lm_dir, "fr", fb_dir, "fr");
    let dx_buf = gpu.upload_u32("dx", &dx_pk);
    let dn_buf = gpu.upload_u32("dn", &dn_pk);
    let fr_buf = gpu.upload_u32("fr", &fr_pk);

    // Quick self-check synthetic parity test (works even before Desk 1 delivers!)
    let syn_sq = cpu_22b::parse_sq_36("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789");
    let syn_ct = vec![cpu_22b::parse_adfgvx_q("ADFGVXAFDXGVADFGVXGGDDVVXXAAFFXGVADFGVXAFDXGVADFGVXGGDDVVXXAAFFXGVADFGVX?FADGXVVXXDFADFGVXADFGVX")];
    let mut d_ic = 0.0f32;
    let (_, _, _, c1) = gpu.run_adfgvx_sa(&syn_ct, &dn_buf, dn_sc, dn_off, 12, None, 64, 0, 0, 1, 7, false, 64);
    for &(gs, gic, ref ord) in &c1 {
        let (cs, cic, _) = cpu_22b::eval_adfgvx_ic_ent_cpu(&syn_ct, ord, 12, 1.0, 0.05);
        d_ic = d_ic.max((gs - cs).abs()).max((gic - cic).abs());
    }
    let mut d_fsq = 0.0f32;
    let (_, _, _, c2) = gpu.run_adfgvx_sa(&syn_ct, &dn_buf, dn_sc, dn_off, 12, Some(&syn_sq), 64, 0, 0, 1, 8, false, 64);
    for &(gs, _, ref ord) in &c2 {
        let cs = cpu_22b::eval_adfgvx_fixed_sq_tg_i8_cpu(&syn_ct, ord, 12, &syn_sq, &dn_i8, dn_sc, dn_off);
        d_fsq = d_fsq.max((gs - cs).abs());
    }
    let syn_u = vec![cpu_22b::parse_letters("KSNEACVNHZOAMIXCFWXEOSXZJXMCATXZASRRZCDNNHHKEXCWGAFZEEDXORNZSTNNUIXTXHVATH")];
    let mut d_u = 0.0f32;
    let (_, _, _, c3) = gpu.run_ubchi_sa(&syn_u, &dx_buf, dx_sc, dx_off, 18, 1, 3, &[], 0.0, 64, 0, 0, 1, 9, 64);
    for &(gs, glm, _, ref ord) in &c3 {
        let (cs, clm, _) = cpu_22b::score_ubchi_crib_cpu(&syn_u, ord, 18, 1, 3, &dx_i8, dx_sc, dx_off, &[], 0.0, 0.0);
        d_u = d_u.max((gs - cs).abs()).max((glm - clm).abs());
    }
    println!("PARITY: adfgvx_ic={:.2e} adfgvx_fsq={:.2e} ubchi_open={:.2e}", d_ic, d_fsq, d_u);
    assert!(d_ic < 1e-5 && d_fsq < 1e-4 && d_u < 1e-4);
    if run_mode == "self_check" { println!("SELF_CHECK_OK"); return; }

    // Load Desk 1's staged Hunt 22B input JSON
    let inp: Stage22Input = serde_json::from_str(&fs::read_to_string("hunt22b_input.json").unwrap()).unwrap();

    // Load German & French bookstreams + keyword dicts
    let mut de_txt = String::new();
    let de_p = format!("{}/wwi_german_bookstream.txt", d1_dir);
    if Path::new(&de_p).exists() { File::open(&de_p).unwrap().read_to_string(&mut de_txt).unwrap(); }
    let mut fr_txt = String::new();
    let fr_p = format!("{}/wwi_french_bookstream.txt", d1_dir);
    if Path::new(&fr_p).exists() { File::open(&fr_p).unwrap().read_to_string(&mut fr_txt).unwrap(); }
    let de_kw_p = format!("{}/wwi_keywords_de.txt", lm_dir);
    let fr_kw_p = format!("{}/wwi_keywords_fr.txt", lm_dir);
    println!("Streams: DE={}B | FR={}B", de_txt.len(), fr_txt.len());

    let mut total_gpu_evals = 0u64;
    let mut total_kw_evals = 0u64;
    let mut max_chunk_ms = 0.0f64;

    // 1. CALIBRATION ON REAL SOLVED 1918 ADFGVX POSITIVE CONTROLS
    println!("\n=== ADFGVX CALIBRATION (Modes A, B, C on Real Solved 1918 Controls) ===");
    let mut calib_rows = Vec::new();
    for ctrl in &inp.adfgvx_controls {
        let ms: Vec<Vec<u8>> = ctrl.cts.iter().map(|s| cpu_22b::parse_adfgvx_q(s)).collect();
        let sq = cpu_22b::parse_sq_36(&ctrl.square_36);
        let k = ctrl.width;
        let tord = &ctrl.order_0based;
        let (_, tic, _) = cpu_22b::eval_adfgvx_ic_ent_cpu(&ms, tord, k, 1.0, 0.05);
        let ttg = cpu_22b::eval_adfgvx_fixed_sq_tg_i8_cpu(&ms, tord, k, &sq, &dn_i8, dn_sc, dn_off);
        let (tqg, tpts) = cpu_22b::score_adfgvx_fixed_sq_qg(&ms, tord, k, &sq, &dn_qg);
        println!("  [CTRL {}] k={} msgs={} chars={} trueIC={:.4} trueTG={:.3} trueQG={:.4} pt0={}",
            ctrl.label, k, ms.len(), ms.iter().map(|m| m.len()).sum::<usize>(), tic, ttg, tqg, &tpts[0][..tpts[0].len().min(60)]);

        // Mode A1: Fixed 6x6 square -> blind GPU SA
        let (gs, ev, cm, cands) = gpu.run_adfgvx_sa(&ms, &dn_buf, dn_sc, dn_off, k, Some(&sq), 8192, 16_000, 1000, 8, 101, true, 128);
        total_gpu_evals += ev; max_chunk_ms = max_chunk_ms.max(cm);
        let tc: Vec<(f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.2.clone())).collect();
        let (aq, ao, apts) = cpu_22b::stage2_fixed_sq_36_polish(&ms, k, &sq, &tc, &dn_qg);
        let a_ex = ao == *tord;
        println!("    ModeA_fixed_sq: {:.1}M ({:.1}M/s, {:.0}ms) QG={:.4} EXACT={}", ev as f64/1e6, (ev as f64/gs)/1e6, cm, aq, a_ex);

        // Mode A2: Fixed transposition -> 24t 36-sym Polybius SA
        let t0 = Instant::now();
        let digs = cpu_22b::adfgvx_digraphs(&ms, tord, k);
        let (pq, pmap) = cpu_22b::solve_polybius36_sa(&digs, &dn_qg, 202, 24, 30_000);
        let ppts = cpu_22b::decode_digs36_ascii(&digs, &pmap);
        let pt_dt = t0.elapsed().as_secs_f64();
        println!("    ModeA_fixed_tr: {:.2}s QG={:.4} pt0={}", pt_dt, pq, &ppts[0][..ppts[0].len().min(60)]);

        // Mode C: Blind 36-bucket IC + 0.05*NegEnt GPU SA
        let (cs, cev, ccm, ccands) = gpu.run_adfgvx_sa(&ms, &dn_buf, dn_sc, dn_off, k, None, 16_384, 24_000, 600, 8, 303, true, 128);
        total_gpu_evals += cev; max_chunk_ms = max_chunk_ms.max(ccm);
        let (cq, cic, co, cpts, _) = cpu_22b::stage2_adfgvx_polybius(&ms, k, &ccands, &dn_qg, 404, 12, 14_000);
        let c_ex = co == *tord;
        println!("    ModeC_blind_IC: {:.1}M ({:.1}M/s, {:.0}ms) topIC={:.4} (true={:.4}) QG={:.4} EXACT={}",
            cev as f64/1e6, (cev as f64/cs)/1e6, ccm, cic, tic, cq, c_ex);

        calib_rows.push(serde_json::json!({
            "label": ctrl.label, "k": k, "n_msgs": ms.len(), "total_chars": ms.iter().map(|m| m.len()).sum::<usize>(),
            "true_ic": tic, "true_tg": ttg, "true_qg": tqg, "true_pt0": tpts[0],
            "mode_a_fixed_sq": { "evals": ev, "sec": gs, "eps": ev as f64/gs, "max_chunk_ms": cm, "best_qg": aq, "exact": a_ex, "pt0": apts[0] },
            "mode_a_fixed_tr": { "sec": pt_dt, "best_qg": pq, "pt0": ppts[0] },
            "mode_c_blind_ic": { "evals": cev, "sec": cs, "eps": cev as f64/cs, "max_chunk_ms": ccm, "top_ic": cic, "best_qg": cq, "exact": c_ex, "pt0": cpts[0] },
        }));
    }

    // 2. LIVE STRIKE 1: UNSOLVED 1918 ADFGVX CLUSTERS (Modes A, B, C)
    println!("\n=== LIVE STRIKE 1: OPEN 1918 ADFGVX CLUSTERS ===");
    let mut adfgvx_live = Vec::new();
    // Pre-cache German book windows for widths 14..24 (cap 500k unique per width -> blazing fast!)
    let kw_de_by_k: Vec<Vec<String>> = (0..=24).map(|k| if k >= 13 { load_kw_list(&de_kw_p, k) } else { Vec::new() }).collect();
    let mut de_win_cache: Vec<Option<(Vec<u32>, Vec<String>, usize)>> = vec![None; 25];
    for k in 14usize..=24 {
        let (mut pk, mut ph, raw_w) = build_windows_compact(&de_txt, k, 500_000);
        for kw in &kw_de_by_k[k] {
            pk.extend_from_slice(&cpu_22b::keyword_to_order(kw.as_bytes()));
            ph.push(kw.clone());
        }
        de_win_cache[k] = Some((pk, ph, raw_w));
    }
    println!("Pre-built German book+kw cache for k=14..24 (~500k+ unique/width).");

    for cl in &inp.open_adfgvx_clusters {
        let ms: Vec<Vec<u8>> = cl.cts.iter().map(|s| cpu_22b::parse_adfgvx_q(s)).collect();
        let tot_ch: usize = ms.iter().map(|m| m.len()).sum();
        println!("\n--- Cluster {} (msgs={}, chars={}, widths={:?}) ---", cl.label, ms.len(), tot_ch, cl.widths);

        // Mode A: ALL 21 solved ADFGVX 6x6 squares + ALL 21 transposition keys!
        let mut best_sq = serde_json::json!({"best_qg": -10.0});
        let mut best_sq_q = -10.0f32;
        for hk in &inp.adfgvx_halfkeys {
            let sq = cpu_22b::parse_sq_36(&hk.square_36);
            for &k in &cl.widths {
                if k < 12 || k > 24 { continue; }
                let (gs, ev, cm, cands) = gpu.run_adfgvx_sa(&ms, &dn_buf, dn_sc, dn_off, k, Some(&sq), 2048, 8_000, 1000, 8, 500 + k as u32, true, 48);
                total_gpu_evals += ev; max_chunk_ms = max_chunk_ms.max(cm);
                let tc: Vec<(f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.2.clone())).collect();
                let (bq, _, pts) = cpu_22b::stage2_fixed_sq_36_polish(&ms, k, &sq, &tc, &dn_qg);
                if bq > best_sq_q {
                    best_sq_q = bq;
                    best_sq = serde_json::json!({"sq_label": hk.label, "k": k, "best_qg": bq, "sec": gs, "pts": pts});
                }
            }
        }
        println!("  [ModeA 21 squares] best QG={:.4} ({:?} k={:?})", best_sq_q, best_sq.get("sq_label"), best_sq.get("k"));

        let mut best_tr = serde_json::json!({"best_qg": -10.0});
        let mut best_tr_q = -10.0f32;
        for hk in &inp.adfgvx_halfkeys {
            let k = hk.width;
            if k < 12 || k > 24 { continue; }
            let digs = cpu_22b::adfgvx_digraphs(&ms, &hk.order_0based, k);
            let (pq, pmap) = cpu_22b::solve_polybius36_sa(&digs, &dn_qg, 700 + k as u64, 16, 18_000);
            if pq > best_tr_q {
                best_tr_q = pq;
                let pts = cpu_22b::decode_digs36_ascii(&digs, &pmap);
                best_tr = serde_json::json!({"tr_label": hk.label, "k": k, "best_qg": pq, "pts": pts});
            }
        }
        println!("  [ModeA 21 keys]    best QG={:.4} ({:?} k={:?})", best_tr_q, best_tr.get("tr_label"), best_tr.get("k"));

        // Mode B: German bookstream + 445k keyword sweep across cluster widths!
        let mut mode_b_rows = Vec::new();
        for &k in &cl.widths {
            if k < 14 || k > 24 { continue; }
            let (pk, ph, raw_w) = de_win_cache[k].as_ref().unwrap();
            let n_k = ph.len();
            let (dt, top) = gpu.sweep_adfgvx_batch(&ms, &dn_buf, k, pk, n_k, 16);
            total_kw_evals += n_k as u64;
            let mut bq = -10.0f32; let mut bph = String::new(); let mut bpts = Vec::new(); let mut bsc = -10.0f32;
            for &(ssc, idx) in &top {
                let ord = unpack_ord(&cpu_22b::keyword_to_order(ph[idx].as_bytes()), k);
                let digs = cpu_22b::adfgvx_digraphs(&ms, &ord, k);
                let (q, mp) = cpu_22b::solve_polybius36_sa(&digs, &dn_qg, 900 + idx as u64, 8, 8_000);
                if q > bq { bq = q; bsc = ssc; bph = ph[idx].clone(); bpts = cpu_22b::decode_digs36_ascii(&digs, &mp); }
            }
            println!("  [ModeB book+kw k={:2}] n={:7} ({:.2}s, {:.1}M/s) top={:?} sc={:.4} QG={:.4}", k, n_k, dt, (n_k as f64/dt)/1e6, bph, bsc, bq);
            mode_b_rows.push(serde_json::json!({"k": k, "keys_tested": n_k, "raw_windows": *raw_w, "sec": dt, "eps": n_k as f64/dt, "top_phrase": bph, "top_ic_score": bsc, "best_qg": bq, "pts": bpts}));
        }

        // Mode C: Blind 36-bucket IC + 0.05*NegEnt GPU SA
        let mut mode_c_rows = Vec::new();
        for &k in &cl.widths {
            if k < 14 || k > 24 { continue; }
            let (cs, cev, ccm, ccands) = gpu.run_adfgvx_sa(&ms, &dn_buf, dn_sc, dn_off, k, None, 16_384, 24_000, 400, 8, 1200 + k as u32, true, 96);
            total_gpu_evals += cev; max_chunk_ms = max_chunk_ms.max(ccm);
            let (cq, cic, _co, cpts, _) = cpu_22b::stage2_adfgvx_polybius(&ms, k, &ccands, &dn_qg, 1300 + k as u32, 12, 12_000);
            println!("  [ModeC blind k={:2}] {:.1}M ({:.1}M/s, {:.0}ms) topIC={:.4} QG={:.4} pt0={}", k, cev as f64/1e6, (cev as f64/cs)/1e6, ccm, cic, cq, &cpts[0][..cpts[0].len().min(50)]);
            mode_c_rows.push(serde_json::json!({"k": k, "evals": cev, "sec": cs, "eps": cev as f64/cs, "max_chunk_ms": ccm, "top_ic": cic, "best_qg": cq, "pts": cpts}));
        }

        adfgvx_live.push(serde_json::json!({
            "label": cl.label, "n_msgs": ms.len(), "total_chars": tot_ch,
            "mode_a_best_sq": best_sq, "mode_a_best_tr": best_tr,
            "mode_b_book_kw": mode_b_rows, "mode_c_blind_ic": mode_c_rows,
        }));
    }

    // 3. LIVE STRIKE 2: TOP UNTOUCHED OPEN CLASSIC UBCHI / ABC / TRANSPOSITION CLUSTERS
    println!("\n=== LIVE STRIKE 2: OPEN PHRASE-KEYED WWI TRANSPOSITION CLUSTERS ===");
    let mut trans_live = Vec::new();
    for tc in &inp.open_transposition_clusters {
        let ms: Vec<Vec<u8>> = tc.cts.iter().map(|s| cpu_22b::parse_letters(s)).collect();
        let tot_ch: usize = ms.iter().map(|m| m.len()).sum();
        let is_fr = tc.lang.to_ascii_lowercase().starts_with("fr");
        let (tb, sc, off, qg_ref, stream_txt, kw_path) = if is_fr {
            (&fr_buf, fr_sc, fr_off, &fr_qg, &fr_txt, &fr_kw_p)
        } else {
            (&dx_buf, dx_sc, dx_off, &dx_qg, &dx_txt_dummy_unused(), &de_kw_p)
        };
        let _ = stream_txt;
        let active_txt = if is_fr { &fr_txt } else { &de_txt };
        println!("\n--- Trans {} (lang={}, mode={}, n_nulls={}, msgs={}, chars={}, widths={:?}) ---",
            tc.label, tc.lang, tc.mode, tc.n_nulls, ms.len(), tot_ch, tc.widths);

        let mut blind_rows = Vec::new();
        let mut book_rows = Vec::new();
        let mut crib_rows = Vec::new();

        for &k in &tc.widths {
            if k < 8 || k > 24 { continue; }
            // Blind GPU SA
            let (gs, ev, cm, cands) = gpu.run_ubchi_sa(&ms, tb, sc, off, k, tc.mode, tc.n_nulls, &[], 0.0, 16_384, 24_000, 250, 8, 2000 + k as u32, 128);
            total_gpu_evals += ev; max_chunk_ms = max_chunk_ms.max(cm);
            let s2_in: Vec<(f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.3.clone())).collect();
            let (bq, _bo, pts, rt_ok, rt_tot) = cpu_22b::stage2_ubchi_polish(&ms, k, tc.mode, tc.n_nulls as usize, &s2_in, qg_ref);
            println!("  [Blind k={:2}] {:.1}M ({:.1}M/s, {:.0}ms) QG={:.4} rt={}/{} pt0={}", k, ev as f64/1e6, (ev as f64/gs)/1e6, cm, bq, rt_ok, rt_tot, &pts[0][..pts[0].len().min(55)]);
            blind_rows.push(serde_json::json!({"k": k, "evals": ev, "sec": gs, "eps": ev as f64/gs, "max_chunk_ms": cm, "best_qg": bq, "rt_exact": rt_ok, "rt_total": rt_tot, "pts": pts}));

            // Bookstream + Keyword Sweep
            let owned_w;
            let (pk, ph, raw_w) = if !is_fr && (14..=24).contains(&k) {
                let c = de_win_cache[k].as_ref().unwrap();
                (&c.0, &c.1, c.2)
            } else {
                let (mut pk0, mut ph0, raw0) = build_windows_compact(active_txt, k, 500_000);
                for kw in load_kw_list(kw_path, k) {
                    pk0.extend_from_slice(&cpu_22b::keyword_to_order(kw.as_bytes()));
                    ph0.push(kw);
                }
                owned_w = (pk0, ph0, raw0);
                (&owned_w.0, &owned_w.1, owned_w.2)
            };
            let n_k = ph.len();
            let (dt, top) = gpu.sweep_ubchi_batch(&ms, tb, sc, off, k, tc.mode, tc.n_nulls, pk, n_k, 16);
            total_kw_evals += n_k as u64;
            let mut kbq = -10.0f32; let mut kbph = String::new(); let mut kbpt = String::new();
            for &(_, idx) in &top {
                let ord = unpack_ord(&cpu_22b::keyword_to_order(ph[idx].as_bytes()), k);
                let q = cpu_22b::score_qg_ubchi(&ms, &ord, k, tc.mode, tc.n_nulls as usize, qg_ref);
                if q > kbq { kbq = q; kbph = ph[idx].clone(); kbpt = cpu_22b::to_ascii_letters(&cpu_22b::ubchi_dec(&ms[0], &ord, k, tc.mode, tc.n_nulls as usize).0); }
            }
            println!("  [Book  k={:2}] n={:7} ({:.2}s, {:.1}M/s) top={:?} QG={:.4}", k, n_k, dt, (n_k as f64/dt)/1e6, kbph, kbq);
            book_rows.push(serde_json::json!({"k": k, "keys_tested": n_k, "raw_windows": raw_w, "sec": dt, "eps": n_k as f64/dt, "top_phrase": kbph, "best_qg": kbq, "pt0": kbpt}));
        }

        // Single-crib Strike 3 sweep on widths 17..20 (when cribs supplied!)
        for (ci, cs) in tc.cribs.iter().take(10).enumerate() {
            let crib = cpu_22b::parse_letters(cs);
            if crib.len() < 5 || crib.len() > 24 { continue; }
            for &k in tc.widths.iter().filter(|&&w| w >= 16 && w <= 21).take(3) {
                let (gs, ev, cm, cands) = gpu.run_ubchi_sa(&ms, tb, sc, off, k, tc.mode, tc.n_nulls, &crib, 6.0, 8192, 12_000, 60, 8, 3000 + ci as u32 * 23 + k as u32, 96);
                total_gpu_evals += ev; max_chunk_ms = max_chunk_ms.max(cm);
                let s2_in: Vec<(f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.3.clone())).collect();
                let (bq, _bo, pts, rt_ok, rt_tot) = cpu_22b::stage2_ubchi_polish(&ms, k, tc.mode, tc.n_nulls as usize, &s2_in, qg_ref);
                println!("  [Crib  k={:2} {:12}] hits={}/{} ({:.0}ms) QG={:.4} rt={}/{}", k, cs, cands[0].2, crib.len(), cm, bq, rt_ok, rt_tot);
                crib_rows.push(serde_json::json!({"k": k, "crib": cs, "evals": ev, "sec": gs, "max_chunk_ms": cm, "best_hits": cands[0].2, "best_qg": bq, "rt_exact": rt_ok, "rt_total": rt_tot, "pts": pts}));
            }
        }

        trans_live.push(serde_json::json!({
            "label": tc.label, "lang": tc.lang, "mode": tc.mode, "n_nulls": tc.n_nulls, "n_msgs": ms.len(), "total_chars": tot_ch,
            "blind": blind_rows, "book_kw": book_rows, "crib": crib_rows,
        }));
    }

    let out = serde_json::json!({
        "hardware": {
            "gpu_name": gpu.info.name, "backend": format!("{:?}", gpu.info.backend),
            "vendor_hex": format!("0x{:04x}", gpu.info.vendor), "device_hex": format!("0x{:04x}", gpu.info.device),
            "driver_info": gpu.info.driver_info,
            "parity": ParityOut { adfgvx_ic_max_abs_diff: d_ic, adfgvx_fsq_max_abs_diff: d_fsq, ubchi_open_max_abs_diff: d_u },
            "total_sa_gpu_evals": total_gpu_evals, "total_kw_book_gpu_evals": total_kw_evals,
            "max_single_dispatch_chunk_ms": max_chunk_ms,
        },
        "adfgvx_calibration": calib_rows,
        "adfgvx_live": adfgvx_live,
        "transposition_live": trans_live,
    });
    let mut f = File::create("hunt22b_raw.json").unwrap();
    f.write_all(serde_json::to_string_pretty(&out).unwrap().as_bytes()).unwrap();
    println!("\nWROTE hunt22b_raw.json | SA_EVALS={} | KW_EVALS={} | MAX_CHUNK={:.1}ms", total_gpu_evals, total_kw_evals, max_chunk_ms);
}

fn dx_txt_dummy_unused() -> String { String::new() }
