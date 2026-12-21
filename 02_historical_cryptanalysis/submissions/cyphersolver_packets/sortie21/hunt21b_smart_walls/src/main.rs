mod cpu_21b;

use bytemuck::{Pod, Zeroable};
use serde::{Deserialize, Serialize};
use std::collections::HashSet;
use std::fs::{self, File};
use std::io::{Read, Write};
use std::path::Path;
use std::time::Instant;
use wgpu::util::DeviceExt;

const WG_SIZE: u32 = 32;
const MAX_UBCHI_CT: usize = 400;
const MAX_ADFGX_CT: usize = 512;

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct CribParams {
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
    msg_off: [[u32; 4]; 2],
    msg_len: [[u32; 4]; 2],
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

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct CoupledParams {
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
    mode: u32,
    poly_passes: u32,
    top_n_sym: u32,
    _pad0: u32,
    t_min: f32,
    t_max: f32,
    tg_scale: f32,
    tg_offset: f32,
    alpha_ic: f32,
    _pad1: f32,
    msg_off: [[u32; 4]; 2],
    msg_len: [[u32; 4]; 2],
    fixed_sq: [[u32; 4]; 7],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct CoupledState {
    best_score: f32,
    cur_score: f32,
    best_ic: f32,
    best_tg: f32,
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

fn pack_crib(crib: &[u8]) -> [[u32; 4]; 6] {
    let mut arr = [[0u32; 4]; 6];
    for (i, &ch) in crib.iter().take(24).enumerate() {
        arr[i >> 2][i & 3] = ch as u32;
    }
    arr
}

fn pack_sq(sq: &[u8; 25]) -> [[u32; 4]; 7] {
    let mut arr = [[0u32; 4]; 7];
    for (i, &ch) in sq.iter().enumerate() {
        arr[i >> 2][i & 3] = ch as u32;
    }
    arr
}

#[derive(Deserialize)]
struct Corpora21B {
    ubchi_dt: UbchiDtCorp,
    adfgx_mar13_1918: AdfgxCluster,
    adfgx_mar29_key2: AdfgxCluster,
    adfgx_mar29_solved_control: Mar29Solved,
}
#[derive(Deserialize)]
struct UbchiDtCorp { positive_controls: PosControls, targets: Targets }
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
struct Mar29Solved { key_ranks_1based: Vec<usize>, grid: String, msgs: Vec<SolvedMsg> }
#[derive(Deserialize)]
struct SolvedMsg { ct: String }

struct GpuForge {
    device: wgpu::Device,
    queue: wgpu::Queue,
    info: wgpu::AdapterInfo,
    limits: wgpu::Limits,
    u_bgl: wgpu::BindGroupLayout,
    u_crib_pipe: wgpu::ComputePipeline,
    u_kw_pipe: wgpu::ComputePipeline,
    a_bgl: wgpu::BindGroupLayout,
    a_sa_pipe: wgpu::ComputePipeline,
    a_kw_pipe: wgpu::ComputePipeline,
}

impl GpuForge {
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
                label: Some("gpu_forge_21b"),
                required_features: wgpu::Features::empty(),
                required_limits: wgpu::Limits::default().using_resolution(limits.clone()),
                experimental_features: wgpu::ExperimentalFeatures::disabled(),
                memory_hints: wgpu::MemoryHints::Performance,
                default_queue: Default::default(),
                trace: wgpu::Trace::Off,
            })
            .await
            .expect("request_device failed");

        let mk_bgl = |lbl: &str| {
            let e = |binding: u32, ty: wgpu::BufferBindingType| wgpu::BindGroupLayoutEntry {
                binding,
                visibility: wgpu::ShaderStages::COMPUTE,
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
        let u_bgl = mk_bgl("u_bgl");
        let u_sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("ubchi_crib"),
            source: wgpu::ShaderSource::Wgsl(include_str!("ubchi_crib.wgsl").into()),
        });
        let u_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("u_pl"),
            bind_group_layouts: &[Some(&u_bgl)],
            immediate_size: 0,
        });
        let u_crib_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("u_crib_pipe"),
            layout: Some(&u_pl),
            module: &u_sh,
            entry_point: Some("main_crib"),
            compilation_options: Default::default(),
            cache: None,
        });
        let u_kw_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("u_kw_pipe"),
            layout: Some(&u_pl),
            module: &u_sh,
            entry_point: Some("main_kw"),
            compilation_options: Default::default(),
            cache: None,
        });

        let a_bgl = mk_bgl("a_bgl");
        let a_sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("adfgx_coupled"),
            source: wgpu::ShaderSource::Wgsl(include_str!("adfgx_coupled.wgsl").into()),
        });
        let a_pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("a_pl"),
            bind_group_layouts: &[Some(&a_bgl)],
            immediate_size: 0,
        });
        let a_sa_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("a_sa_pipe"),
            layout: Some(&a_pl),
            module: &a_sh,
            entry_point: Some("main"),
            compilation_options: Default::default(),
            cache: None,
        });
        let a_kw_pipe = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
            label: Some("a_kw_pipe"),
            layout: Some(&a_pl),
            module: &a_sh,
            entry_point: Some("main_kw"),
            compilation_options: Default::default(),
            cache: None,
        });

        Self { device, queue, info, limits, u_bgl, u_crib_pipe, u_kw_pipe, a_bgl, a_sa_pipe, a_kw_pipe }
    }

    fn upload_u32(&self, lbl: &str, data: &[u32]) -> wgpu::Buffer {
        self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some(lbl),
            contents: bytemuck::cast_slice(data),
            usage: wgpu::BufferUsages::STORAGE,
        })
    }

    fn read_buf<T: Pod>(&self, src: &wgpu::Buffer, count: usize) -> Vec<T> {
        let bytes = (count * std::mem::size_of::<T>()) as u64;
        let rb = self.device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("rb"),
            size: bytes,
            usage: wgpu::BufferUsages::MAP_READ | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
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
        drop(data);
        rb.unmap();
        out
    }

    #[allow(clippy::too_many_arguments)]
    fn run_ubchi_crib(
        &self,
        msgs: &[Vec<u8>],
        tg_buf: &wgpu::Buffer,
        tg_scale: f32,
        tg_offset: f32,
        k: usize,
        mode: u32,
        n_nulls: u32,
        crib: &[u8],
        crib_w: f32,
        crib_exact_bonus: f32,
        num_chains: u32,
        total_iters: u32,
        chunk_iters: u32,
        num_replicas: u32,
        seed: u32,
        do_polish: bool,
        top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, f32, u32, Vec<u8>)>) {
        let (flat, moff, mlen) = pack_msgs::<MAX_UBCHI_CT>(msgs);
        let ct_buf = self.upload_u32("u_ct", &flat);
        let init_st = vec![UbchiState::zeroed(); num_chains as usize];
        let st_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("u_st"),
            contents: bytemuck::cast_slice(&init_st),
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
        });
        let dummy_kw = self.upload_u32("dkw", &[0u32; 6]);
        let dummy_sc = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("dsc"),
            contents: bytemuck::cast_slice(&[0f32; 1]),
            usage: wgpu::BufferUsages::STORAGE,
        });
        let mut p = CribParams {
            k: k as u32,
            iters: 0,
            step_offset: 0,
            total_iters,
            mode,
            n_nulls,
            num_msgs: msgs.len() as u32,
            num_chains,
            seed,
            do_init: 1,
            do_polish: 0,
            num_replicas,
            crib_len: crib.len() as u32,
            _pad0: 0,
            t_min: 0.008,
            t_max: 0.45,
            tg_scale,
            tg_offset,
            crib_w,
            crib_exact_bonus,
            msg_off: moff,
            msg_len: mlen,
            crib: pack_crib(crib),
        };
        let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("u_p"),
            contents: bytemuck::bytes_of(&p),
            usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("u_bg"),
            layout: &self.u_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: st_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: dummy_kw.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 5, resource: dummy_sc.as_entire_binding() },
            ],
        });
        let n_wg = (num_chains + WG_SIZE - 1) / WG_SIZE;
        let t0 = Instant::now();
        let mut max_chunk_ms = 0.0f64;
        let mut done = 0u32;
        if total_iters == 0 {
            self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.u_crib_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish()));
            let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
        } else {
            while done < total_iters {
                let it = (total_iters - done).min(chunk_iters);
                p.iters = it;
                p.step_offset = done;
                p.do_init = u32::from(done == 0);
                p.do_polish = u32::from(do_polish && done + it >= total_iters);
                self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.u_crib_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
                self.queue.submit(Some(enc.finish()));
                let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
                max_chunk_ms = max_chunk_ms.max(tc.elapsed().as_secs_f64() * 1000.0);
                done += it;
            }
        }
        let sec = t0.elapsed().as_secs_f64().max(1e-9);
        let states: Vec<UbchiState> = self.read_buf(&st_buf, num_chains as usize);
        let mut cands: Vec<(f32, f32, u32, Vec<u8>)> = states
            .iter()
            .map(|s| (s.best_score, s.best_lm, s.best_crib_hits, unpack_ord(&s.best_ord, k)))
            .collect();
        cands.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        cands.truncate(top_n);
        let evals = num_chains as u64 * total_iters.max(1) as u64;
        (sec, evals, max_chunk_ms, cands)
    }

    #[allow(clippy::too_many_arguments)]
    fn sweep_ubchi_batch(
        &self,
        msgs: &[Vec<u8>],
        tg_buf: &wgpu::Buffer,
        tg_scale: f32,
        tg_offset: f32,
        k: usize,
        mode: u32,
        n_nulls: u32,
        packed_keys: &[u32],
        n_keys: usize,
        top_k: usize,
    ) -> (f64, Vec<(f32, usize)>) {
        if n_keys == 0 { return (0.0, Vec::new()); }
        let (flat, moff, mlen) = pack_msgs::<MAX_UBCHI_CT>(msgs);
        let ct_buf = self.upload_u32("ukw_ct", &flat);
        let dummy_st = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("dst"),
            contents: bytemuck::bytes_of(&UbchiState::zeroed()),
            usage: wgpu::BufferUsages::STORAGE,
        });
        let chunk_cap = 262_144usize;
        let t0 = Instant::now();
        let mut top: Vec<(f32, usize)> = Vec::new();
        let mut off = 0usize;
        while off < n_keys {
            let cnt = (n_keys - off).min(chunk_cap);
            let kw_buf = self.upload_u32("ukw_k", &packed_keys[off * 6..(off + cnt) * 6]);
            let sc_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
                label: Some("ukw_s"),
                size: (cnt * 4) as u64,
                usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
                mapped_at_creation: false,
            });
            let p = CribParams {
                k: k as u32, iters: 0, step_offset: 0, total_iters: 0, mode, n_nulls,
                num_msgs: msgs.len() as u32, num_chains: cnt as u32, seed: 0, do_init: 0, do_polish: 0,
                num_replicas: 1, crib_len: 0, _pad0: 0, t_min: 0.0, t_max: 0.0,
                tg_scale, tg_offset, crib_w: 0.0, crib_exact_bonus: 0.0,
                msg_off: moff, msg_len: mlen, crib: [[0; 4]; 6],
            };
            let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
                label: Some("ukw_p"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM,
            });
            let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: Some("ukw_bg"),
                layout: &self.u_bgl,
                entries: &[
                    wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 3, resource: dummy_st.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 4, resource: kw_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 5, resource: sc_buf.as_entire_binding() },
                ],
            });
            let n_wg = ((cnt as u32) + WG_SIZE - 1) / WG_SIZE;
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.u_kw_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish()));
            let scores: Vec<f32> = self.read_buf(&sc_buf, cnt);
            for (i, &s) in scores.iter().enumerate() {
                if top.len() < top_k {
                    top.push((s, off + i));
                    if top.len() == top_k { top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal)); }
                } else if s > top[top_k - 1].0 {
                    top[top_k - 1] = (s, off + i);
                    top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
                }
            }
            off += cnt;
        }
        top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        (t0.elapsed().as_secs_f64().max(1e-9), top)
    }

    #[allow(clippy::too_many_arguments)]
    fn run_adfgx_coupled(
        &self,
        msgs: &[Vec<u8>],
        tg_buf: &wgpu::Buffer,
        tg_scale: f32,
        tg_offset: f32,
        k: usize,
        mode: u32,         // 0=fixed_sq, 1=coupled_german_tg, 2=fast_rank
        fixed_sq: Option<&[u8; 25]>,
        poly_passes: u32,
        top_n_sym: u32,
        alpha_ic: f32,
        num_chains: u32,
        total_iters: u32,
        chunk_iters: u32,
        num_replicas: u32,
        seed: u32,
        do_polish: bool,
        top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, f32, f32, Vec<u8>)>) {
        let (flat, moff, mlen) = pack_msgs::<MAX_ADFGX_CT>(msgs);
        let ct_buf = self.upload_u32("a_ct", &flat);
        let init_st = vec![CoupledState::zeroed(); num_chains as usize];
        let st_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("a_st"),
            contents: bytemuck::cast_slice(&init_st),
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
        });
        let dummy_kw = self.upload_u32("adkw", &[0u32; 6]);
        let dummy_sc = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("adsc"), contents: bytemuck::cast_slice(&[0f32; 1]), usage: wgpu::BufferUsages::STORAGE,
        });
        let sq_pack = fixed_sq.map(pack_sq).unwrap_or([[0; 4]; 7]);
        let mut p = CoupledParams {
            k: k as u32, iters: 0, step_offset: 0, total_iters,
            num_msgs: msgs.len() as u32, num_chains, seed, num_replicas,
            do_init: 1, do_polish: 0, mode, poly_passes, top_n_sym, _pad0: 0,
            t_min: if mode == 0 { 0.008 } else { 0.006 },
            t_max: if mode == 0 { 0.45 } else { 0.25 },
            tg_scale, tg_offset, alpha_ic, _pad1: 0.0,
            msg_off: moff, msg_len: mlen, fixed_sq: sq_pack,
        };
        let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("a_p"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("a_bg"),
            layout: &self.a_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: st_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: dummy_kw.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 5, resource: dummy_sc.as_entire_binding() },
            ],
        });
        let n_wg = (num_chains + WG_SIZE - 1) / WG_SIZE;
        let t0 = Instant::now();
        let mut max_chunk_ms = 0.0f64;
        let mut done = 0u32;
        if total_iters == 0 {
            self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.a_sa_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish()));
            let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
        } else {
            while done < total_iters {
                let it = (total_iters - done).min(chunk_iters);
                p.iters = it;
                p.step_offset = done;
                p.do_init = u32::from(done == 0);
                p.do_polish = u32::from(do_polish && done + it >= total_iters);
                self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.a_sa_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
                self.queue.submit(Some(enc.finish()));
                let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
                max_chunk_ms = max_chunk_ms.max(tc.elapsed().as_secs_f64() * 1000.0);
                done += it;
            }
        }
        let sec = t0.elapsed().as_secs_f64().max(1e-9);
        let states: Vec<CoupledState> = self.read_buf(&st_buf, num_chains as usize);
        let mut cands: Vec<(f32, f32, f32, Vec<u8>)> = states
            .iter()
            .map(|s| (s.best_score, s.best_ic, s.best_tg, unpack_ord(&s.best_ord, k)))
            .collect();
        cands.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        cands.truncate(top_n);
        let evals = num_chains as u64 * total_iters.max(1) as u64;
        (sec, evals, max_chunk_ms, cands)
    }

    #[allow(clippy::too_many_arguments)]
    fn sweep_adfgx_batch(
        &self,
        msgs: &[Vec<u8>],
        tg_buf: &wgpu::Buffer,
        tg_scale: f32,
        tg_offset: f32,
        k: usize,
        mode: u32,
        fixed_sq: Option<&[u8; 25]>,
        packed_keys: &[u32],
        n_keys: usize,
        top_k: usize,
    ) -> (f64, Vec<(f32, usize)>) {
        if n_keys == 0 { return (0.0, Vec::new()); }
        let (flat, moff, mlen) = pack_msgs::<MAX_ADFGX_CT>(msgs);
        let ct_buf = self.upload_u32("akw_ct", &flat);
        let dummy_st = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("adst"), contents: bytemuck::bytes_of(&CoupledState::zeroed()), usage: wgpu::BufferUsages::STORAGE,
        });
        let sq_pack = fixed_sq.map(pack_sq).unwrap_or([[0; 4]; 7]);
        let chunk_cap = 262_144usize;
        let t0 = Instant::now();
        let mut top: Vec<(f32, usize)> = Vec::new();
        let mut off = 0usize;
        while off < n_keys {
            let cnt = (n_keys - off).min(chunk_cap);
            let kw_buf = self.upload_u32("akw_k", &packed_keys[off * 6..(off + cnt) * 6]);
            let sc_buf = self.device.create_buffer(&wgpu::BufferDescriptor {
                label: Some("akw_s"),
                size: (cnt * 4) as u64,
                usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
                mapped_at_creation: false,
            });
            let p = CoupledParams {
                k: k as u32, iters: 0, step_offset: 0, total_iters: 0,
                num_msgs: msgs.len() as u32, num_chains: cnt as u32, seed: 0, num_replicas: 1,
                do_init: 0, do_polish: 0, mode, poly_passes: 0, top_n_sym: 14, _pad0: 0,
                t_min: 0.0, t_max: 0.0, tg_scale, tg_offset, alpha_ic: 0.0, _pad1: 0.0,
                msg_off: moff, msg_len: mlen, fixed_sq: sq_pack,
            };
            let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
                label: Some("akw_p"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM,
            });
            let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: Some("akw_bg"),
                layout: &self.a_bgl,
                entries: &[
                    wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 1, resource: ct_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 2, resource: tg_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 3, resource: dummy_st.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 4, resource: kw_buf.as_entire_binding() },
                    wgpu::BindGroupEntry { binding: 5, resource: sc_buf.as_entire_binding() },
                ],
            });
            let n_wg = ((cnt as u32) + WG_SIZE - 1) / WG_SIZE;
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.a_kw_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish()));
            let scores: Vec<f32> = self.read_buf(&sc_buf, cnt);
            for (i, &s) in scores.iter().enumerate() {
                if top.len() < top_k {
                    top.push((s, off + i));
                    if top.len() == top_k { top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal)); }
                } else if s > top[top_k - 1].0 {
                    top[top_k - 1] = (s, off + i);
                    top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
                }
            }
            off += cnt;
        }
        top.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        (t0.elapsed().as_secs_f64().max(1e-9), top)
    }
}

fn load_lm_bundle(lm_dir: &str, prefix: &str, fb_dir: &str, fb_prefix: &str) -> (Vec<i8>, Vec<u32>, f32, f32, Vec<f32>, String) {
    let i8_p = format!("{}/{}_tg_i8.bin", lm_dir, prefix);
    let qg_p = format!("{}/{}_qg_f32.bin", lm_dir, prefix);
    let man_p = format!("{}/HUNT20A_MANIFEST.json", lm_dir);
    if Path::new(&i8_p).exists() && Path::new(&qg_p).exists() && Path::new(&man_p).exists() {
        let man: serde_json::Value = serde_json::from_str(&fs::read_to_string(&man_p).unwrap()).unwrap();
        let sub = if prefix.contains("xsp") { "xsp" } else { "nosp" };
        let fname = format!("{}_tg_i8.bin", prefix);
        let meta = &man["language_models"][sub][&fname];
        let scale = meta["scale"].as_f64().unwrap() as f32;
        let offset = meta["offset"].as_f64().unwrap() as f32;
        let (vals, packed) = cpu_21b::load_i8_bin_packed(&i8_p);
        let qg = cpu_21b::load_f32_bin(&qg_p, cpu_21b::QG_SIZE);
        println!("Loaded WWI LM [{}]: scale={:.6} offset={:.6}", prefix, scale, offset);
        return (vals, packed, scale, offset, qg, format!("wwi_{}", sub));
    }
    let tg_p = format!("{}/{}_tg.bin", fb_dir, fb_prefix);
    let qg_name = if fb_prefix == "de_nosp" { "de_quad.bin".to_string() } else { format!("{}_quad.bin", fb_prefix) };
    let qg_p2 = format!("{}/{}", fb_dir, qg_name);
    let tg_f32 = cpu_21b::load_f32_bin(&tg_p, cpu_21b::TG_SIZE);
    let (vals, packed, scale, offset) = cpu_21b::quantize_tg_f32_to_i8(&tg_f32);
    let qg = cpu_21b::load_f32_bin(&qg_p2, cpu_21b::QG_SIZE);
    println!("Loaded fallback LM [{}]: scale={:.6} offset={:.6}", fb_prefix, scale, offset);
    (vals, packed, scale, offset, qg, format!("book_{}", fb_prefix))
}

fn plant_adfgx_syn(lens: &[usize], seed: u32, k: usize) -> (Vec<Vec<u8>>, Vec<u8>, [u8; 25]) {
    let text = "ZUFUENFVIEREINSXANHEERESGRUPPEKRONPRINZISTGEDRAHTETXABNAHMEDESANGEKOMMENENTRANSPORTESFAHRENWEITERNACHTIFLISBEIGENERALSTABPOLITIKBERLINUNDANGRIFFGEGENWESTSTELLUNGDERDIVISIONVORGESEHENXBEFEHLFOLGTMORGENFRUEHMITVERSTAERKTERARTILLERIEUNDKAVALLERIEKORPSBEITOMASZOW";
    let pt = cpu_21b::parse_letters(text);
    let mut rng = seed;
    let next_u = |s: &mut u32| -> u32 {
        let old = *s; *s = old * 747796405u32 + 2891336453u32;
        let w = ((old >> ((old >> 28) + 4)) ^ old) * 277803737u32; (w >> 22) ^ w
    };
    let mut sq = [0u8; 25];
    let mut idx = 0;
    for ch in 0u8..26 { if ch != 9 { sq[idx] = ch; idx += 1; } } // drop J
    for i in (1..25).rev() { let j = (next_u(&mut rng) as usize) % (i + 1); sq.swap(i, j); }
    let mut inv = [(0u8, 0u8); 26];
    for r in 0..5 { for c in 0..5 { inv[sq[r * 5 + c] as usize] = (r as u8, c as u8); } }
    inv[9] = inv[8]; // J -> I
    let mut ord: Vec<u8> = (0..k as u8).collect();
    for i in (1..k).rev() { let j = (next_u(&mut rng) as usize) % (i + 1); ord.swap(i, j); }
    let mut out = Vec::new();
    let mut off = 0usize;
    for &ln in lens {
        let n_pt = ln / 2;
        let mut mid = Vec::with_capacity(ln);
        for i in 0..n_pt { let (r, c) = inv[pt[(off + i) % pt.len()] as usize]; mid.push(r); mid.push(c); }
        off += n_pt;
        out.push(cpu_21b::col_enc(&mid, &ord, k));
    }
    (out, ord, sq)
}

#[derive(Serialize)]
struct Strike1ARow {
    label: String, mode: String, k: usize, total_evals: u64, gpu_sec: f64, gpu_eps: f64,
    max_chunk_ms: f64, best_qg: f32, exact_key: Option<bool>, pts: Vec<String>,
}

#[derive(Serialize)]
struct Strike1BRow {
    label: String, k: usize, mode: u32, poly_passes: u32, top_n_sym: u32, alpha_ic: f32,
    chains: u32, iters: u32, total_evals: u64, gpu_sec: f64, gpu_eps: f64, max_chunk_ms: f64,
    top_score: f32, top_ic: f32, top_tg: f32, best_qg: f32, true_ic: Option<f32>,
    exact_key: Option<bool>, solved_sq: String, pts: Vec<String>,
}

#[derive(Serialize)]
struct Strike3Row {
    label: String, target: String, crib: String, k: usize, crib_w: f32,
    total_evals: u64, gpu_sec: f64, gpu_eps: f64, max_chunk_ms: f64,
    best_crib_hits: u32, best_lm: f32, best_qg: f32, exact_key: Option<bool>,
    rt_exact: usize, rt_total: usize, pts: Vec<String>,
}

#[derive(Serialize)]
struct BookSweepRow {
    target: String, stream: String, k: usize, unique_keys: usize, raw_windows: usize,
    gpu_sec: f64, keys_per_sec: f64, top_score: f32, top_qg: f32, top_phrase: String,
    top_pt_preview: String,
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mode = args.get(1).map(|s| s.as_str()).unwrap_or("strike13");
    let lm_dir = args.get(2).map(|s| s.as_str()).unwrap_or("../../sortie20/hunt20a_wwi_domain_lm");
    let fb_dir = args.get(3).map(|s| s.as_str()).unwrap_or("../../sortie19/hunt19a_gpu_ubchi_dt/lms");
    let d1_dir = args.get(4).map(|s| s.as_str()).unwrap_or("../hunt21a_forensics_corpora");
    pollster::block_on(async_main(mode, lm_dir, fb_dir, d1_dir));
}

async fn async_main(run_mode: &str, lm_dir: &str, fb_dir: &str, d1_dir: &str) {
    let gpu = GpuForge::new().await;
    println!("GPU: {:?} | backend={:?} | max_wg_storage={}B", gpu.info.name, gpu.info.backend, gpu.limits.max_compute_workgroup_storage_size);

    let corp: Corpora21B = serde_json::from_str(&fs::read_to_string("hunt21b_corpora.json").unwrap()).unwrap();
    let (dx_i8, dx_pk, dx_sc, dx_off, dx_qg, dx_tag) = load_lm_bundle(lm_dir, "wwi_de_xsp", fb_dir, "de_xsp");
    let (dn_i8, dn_pk, dn_sc, dn_off, dn_qg, dn_tag) = load_lm_bundle(lm_dir, "wwi_de_nosp", fb_dir, "de_nosp");
    let (_fr_i8, fr_pk, fr_sc, fr_off, fr_qg, fr_tag) = load_lm_bundle(lm_dir, "fr", fb_dir, "fr");

    let dx_buf = gpu.upload_u32("dx_i8", &dx_pk);
    let dn_buf = gpu.upload_u32("dn_i8", &dn_pk);
    let fr_buf = gpu.upload_u32("fr_i8", &fr_pk);

    let dec21_m: Vec<Vec<u8>> = corp.ubchi_dt.positive_controls.key_dec21.parts.iter().map(|s| cpu_21b::parse_letters(s)).collect();
    let dec21_ord = &corp.ubchi_dt.positive_controls.key_dec21.order_0based;
    let al266_m: Vec<Vec<u8>> = vec![cpu_21b::parse_letters(&corp.ubchi_dt.positive_controls.alachi_266.ct)];
    let al266_ord = &corp.ubchi_dt.positive_controls.alachi_266.order_0based;
    let dec20_c3: Vec<Vec<u8>> = corp.ubchi_dt.targets.dec20_clean3.parts.iter().map(|s| cpu_21b::parse_letters(s)).collect();
    let dec20_4r: Vec<Vec<u8>> = corp.ubchi_dt.targets.dec20_4_raw.parts.iter().map(|s| cpu_21b::parse_letters(s)).collect();
    let al114_m: Vec<Vec<u8>> = corp.ubchi_dt.targets.alachi_114.parts.iter().map(|s| cpu_21b::parse_letters(s)).collect();
    let ghdh_m: Vec<Vec<u8>> = corp.ubchi_dt.targets.shd_ghdh_fr3.parts.iter().map(|s| cpu_21b::parse_letters(s)).collect();
    let mar13_m: Vec<Vec<u8>> = corp.adfgx_mar13_1918.cts.iter().map(|s| cpu_21b::parse_adfgx_q(s)).collect();
    let mar29_k2_m: Vec<Vec<u8>> = corp.adfgx_mar29_key2.cts.iter().map(|s| cpu_21b::parse_adfgx_q(s)).collect();
    let mar29_sol_m: Vec<Vec<u8>> = corp.adfgx_mar29_solved_control.msgs.iter().map(|s| cpu_21b::parse_adfgx_q(&s.ct)).collect();
    let m29_sq = cpu_21b::parse_grid_25(&corp.adfgx_mar29_solved_control.grid);
    let m29_ord: Vec<u8> = {
        let mut pairs: Vec<(usize, usize)> = corp.adfgx_mar29_solved_control.key_ranks_1based.iter().enumerate().map(|(i, &r)| (r, i)).collect();
        pairs.sort();
        pairs.into_iter().map(|(_, i)| i as u8).collect()
    };

    // Exact GPU/CPU parity check on BOTH new shaders!
    let crib_cal = cpu_21b::parse_letters("TOMASZOW");
    let mut u_max_d = 0.0f32;
    let (_dt, _ev, _cm, uc) = gpu.run_ubchi_crib(&dec21_m, &dx_buf, dx_sc, dx_off, 18, 1, 3, &crib_cal, 2.0, 1.0, 64, 0, 0, 1, 42, false, 64);
    for &(gsc, glm, ghits, ref ord) in &uc {
        let (csc, clm, chits) = cpu_21b::score_ubchi_crib_cpu(&dec21_m, ord, 18, 1, 3, &dx_i8, dx_sc, dx_off, &crib_cal, 2.0, 1.0);
        u_max_d = u_max_d.max((gsc - csc).abs()).max((glm - clm).abs());
        assert_eq!(ghits as usize, chits, "crib hit mismatch");
    }
    println!("PARITY [ubchi_crib DEC21 w/ TOMASZOW]: checked=64 keys, max_abs_diff={:.2e}", u_max_d);
    assert!(u_max_d < 1e-4);

    let mut a_max_d = 0.0f32;
    let (_dt, _ev, _cm, ac) = gpu.run_adfgx_coupled(&mar29_sol_m, &dn_buf, dn_sc, dn_off, 19, 0, Some(&m29_sq), 0, 14, 0.0, 64, 0, 0, 1, 43, false, 64);
    for &(gsc, _gic, _gtg, ref ord) in &ac {
        let csc = cpu_21b::score_adfgx_fixed_sq_tg_i8_cpu(&mar29_sol_m, ord, 19, &m29_sq, &dn_i8, dn_sc, dn_off);
        a_max_d = a_max_d.max((gsc - csc).abs());
    }
    println!("PARITY [adfgx_coupled fixed_sq MAR29_5m]: checked=64 keys, max_abs_diff={:.2e}", a_max_d);
    assert!(a_max_d < 1e-4);

    if run_mode == "strike13" {
        // --- STRIKE 1A CALIBRATION ---
        println!("\n=== STRIKE 1A CALIBRATION (Half-Reused Keys on POS_MAR29_5m_k19) ===");
        let mut s1a_rows = Vec::new();
        let (gs, ev, cm, cands) = gpu.run_adfgx_coupled(&mar29_sol_m, &dn_buf, dn_sc, dn_off, 19, 0, Some(&m29_sq), 0, 14, 0.0, 8192, 16_000, 1000, 8, 101, true, 128);
        let top_c: Vec<(f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.3.clone())).collect();
        let (bqg, bord, pts) = cpu_21b::stage2_fixed_sq_polish(&mar29_sol_m, 19, &m29_sq, &top_c, &dn_qg);
        let ex = bord == m29_ord;
        println!("  [CAL_1A_FIXED_SQ_MAR29_k19] {:.1}M ({:.1}M/s, {:.0}ms) QG={:.4} EXACT={}", ev as f64/1e6, (ev as f64/gs)/1e6, cm, bqg, ex);
        s1a_rows.push(Strike1ARow { label: "CAL_1A_FIXED_SQ_MAR29_k19".into(), mode: "fixed_sq".into(), k: 19, total_evals: ev, gpu_sec: gs, gpu_eps: ev as f64/gs, max_chunk_ms: cm, best_qg: bqg, exact_key: Some(ex), pts });

        let t_p = Instant::now();
        let digs_m29 = cpu_21b::adfgx_digraphs(&mar29_sol_m, &m29_ord, 19);
        let (pq, pmap) = cpu_21b::solve_polybius_sa_single(&digs_m29, &dn_qg, 102, 24, 25_000);
        let ppts = cpu_21b::decode_digs_ascii(&digs_m29, &pmap);
        println!("  [CAL_1A_FIXED_TR_MAR29_k19] {:.2}s Polybius QG={:.4} pt0={}", t_p.elapsed().as_secs_f64(), pq, ppts[0]);
        s1a_rows.push(Strike1ARow { label: "CAL_1A_FIXED_TR_MAR29_k19".into(), mode: "fixed_tr".into(), k: 19, total_evals: 24 * 25_000, gpu_sec: t_p.elapsed().as_secs_f64(), gpu_eps: (24.0 * 25_000.0) / t_p.elapsed().as_secs_f64().max(1e-6), max_chunk_ms: 0.0, best_qg: pq, exact_key: None, pts: ppts });

        // --- STRIKE 1B: COUPLED-GERMAN-IN-LOOP ADFGX ---
        println!("\n=== STRIKE 1B: COUPLED-GERMAN-IN-LOOP ADFGX (Breaking +25% Fake-IC Wall!) ===");
        let mut s1b_rows = Vec::new();
        let run_1b = |lbl: &str, ms: &[Vec<u8>], k: usize, pp: u32, tn: u32, alpha: f32, ch: u32, it: u32, ck: u32, sd: u32, tord: Option<&[u8]>| -> Strike1BRow {
            let (gs, ev, cm, cands) = gpu.run_adfgx_coupled(ms, &dn_buf, dn_sc, dn_off, k, 1, None, pp, tn, alpha, ch, it, ck, 8, sd, false, 96);
            let s2_in: Vec<(f32, f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.1, r.3.clone())).collect();
            let (bqg, sic, bord, pts, smap) = cpu_21b::stage2_adfgx_polybius(ms, k, &s2_in, &dn_qg, sd ^ 0x77, 12, 12_000);
            let (tic, ex) = if let Some(t) = tord {
                let (_, ic) = cpu_21b::eval_adfgx_ic_ent(ms, t, k, 1.0, 0.05);
                (Some(ic), Some(bord == t))
            } else { (None, None) };
            println!("  [{:28}] k={:2} pp={:2} a={:.2} {:.1}M ({:.2}M/s, {:.0}ms) topTG={:.3} IC={:.4} QG={:.4}{}{}",
                lbl, k, pp, alpha, ev as f64/1e6, (ev as f64/gs)/1e6, cm, cands[0].2, sic, bqg,
                tic.map(|x| format!(" tIC={:.4}", x)).unwrap_or_default(),
                ex.map(|x| format!(" EX={}", x)).unwrap_or_default());
            let _ = std::io::stdout().flush();
            Strike1BRow { label: lbl.into(), k, mode: 1, poly_passes: pp, top_n_sym: tn, alpha_ic: alpha, chains: ch, iters: it, total_evals: ev, gpu_sec: gs, gpu_eps: ev as f64/gs, max_chunk_ms: cm, top_score: cands[0].0, top_ic: sic, top_tg: cands[0].2, best_qg: bqg, true_ic: tic, exact_key: ex, solved_sq: cpu_21b::square_to_str(&smap), pts }
        };

        // Calibrate on SYN_382 k=19 AND REAL POS_MAR29_5m_k19!
        let (syn19, syn19_ord, _syn19_sq) = plant_adfgx_syn(&[184, 66, 50, 82], 20263019, 19);
        s1b_rows.push(run_1b("CAL_1B_SYN19_PURE_TG", &syn19, 19, 28, 16, 0.0, 4096, 4000, 120, 201, Some(&syn19_ord)));
        s1b_rows.push(run_1b("CAL_1B_POS_MAR29_a0.00", &mar29_sol_m, 19, 28, 16, 0.0, 4096, 5000, 100, 202, Some(&m29_ord)));
        s1b_rows.push(run_1b("CAL_1B_POS_MAR29_a0.25", &mar29_sol_m, 19, 28, 16, 0.25, 4096, 5000, 100, 203, Some(&m29_ord)));
        s1b_rows.push(run_1b("CAL_1B_POS_MAR29_a0.50", &mar29_sol_m, 19, 28, 16, 0.50, 4096, 5000, 100, 204, Some(&m29_ord)));

        // Live coupled assaults on MAR29 Key 2 (w=14,16..23) and MAR13 (w=15..23)
        for k in [14usize, 16, 17, 18, 19, 20, 21, 22, 23] {
            s1b_rows.push(run_1b(&format!("T5_MAR29_K2_COUPLED_w{}", k), &mar29_k2_m, k, 28, 16, 0.0, 4096, 5000, 120, 300 + k as u32, None));
        }
        for k in 15usize..=23 {
            s1b_rows.push(run_1b(&format!("T6_MAR13_COUPLED_w{}", k), &mar13_m, k, 28, 16, 0.0, 4096, 5000, 110, 400 + k as u32, None));
        }

        // --- STRIKE 3: BATTLE OF THE PILICA CRIB-CONSTRAINED UBCHI ---
        println!("\n=== STRIKE 3: CRIB-CONSTRAINED UBCHI (Battle of the Pilica) ===");
        let mut s3_rows = Vec::new();
        let run_s3 = |lbl: &str, tgt: &str, ms: &[Vec<u8>], k: usize, n: u32, crib_s: &str, cw: f32, ceb: f32, ch: u32, it: u32, ck: u32, sd: u32, tord: Option<&[u8]>| -> Strike3Row {
            let crib = cpu_21b::parse_letters(crib_s);
            let (gs, ev, cm, cands) = gpu.run_ubchi_crib(ms, &dx_buf, dx_sc, dx_off, k, 1, n, &crib, cw, ceb, ch, it, ck, 8, sd, true, 128);
            let s2_in: Vec<(f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.3.clone())).collect();
            let (bqg, bord, pts, best_ch, rt_ok, rt_tot) = cpu_21b::stage2_ubchi_polish(ms, k, 1, n as usize, &s2_in, &dx_qg, &crib);
            let ex = tord.map(|t| bord == t);
            println!("  [{:28}] k={:2} crib={:10} w={:.1} {:.1}M ({:.1}M/s, {:.0}ms) hits={}/{} lm={:.3} QG={:.4}{}",
                lbl, k, crib_s, cw, ev as f64/1e6, (ev as f64/gs)/1e6, cm, best_ch, crib.len(), cands[0].1, bqg,
                ex.map(|x| format!(" EX={}", x)).unwrap_or_default());
            let _ = std::io::stdout().flush();
            Strike3Row { label: lbl.into(), target: tgt.into(), crib: crib_s.into(), k, crib_w: cw, total_evals: ev, gpu_sec: gs, gpu_eps: ev as f64/gs, max_chunk_ms: cm, best_crib_hits: best_ch as u32, best_lm: cands[0].1, best_qg: bqg, exact_key: ex, rt_exact: rt_ok, rt_total: rt_tot, pts }
        };

        // Calibration curve on REAL POS_KEY_DEC21 (k=18, n=3)
        for &(cw, cs) in &[
            (1.5, "TOMASZOW"), (3.0, "TOMASZOW"), (6.0, "TOMASZOW"),
            (3.0, "VERBINDUNG"), (3.0, "SONDERN"), (3.0, "FROMMEL"), (3.0, "PILICA"),
        ] {
            s3_rows.push(run_s3(&format!("CAL_DEC21_{}_w{:.0}", cs, cw), "POS_KEY_DEC21", &dec21_m, 18, 3, cs, cw, 1.0, 16_384, 16_000, 200, 500 + (cw * 10.0) as u32 + cs.len() as u32, Some(dec21_ord)));
        }

        // Sweep historically attested Dec 19-21, 1914 Eastern Front cribs on Dec 20 CLEAN3 (w=17..20, n=3)
        let cribs = [
            "PILICA", "TOMASZOW", "SPALA", "FROMMEL", "POSEN",
            "KAVALLERIE", "DIVISION", "ANGRIFF", "BEFEHL", "KORPS",
            "REGIMENT", "BRUECKE", "UEBERGANG", "VERBINDUNG", "NACHRICHT",
        ];
        for k in 17usize..=20 {
            for (ci, &cs) in cribs.iter().enumerate() {
                s3_rows.push(run_s3(&format!("T1_DEC20_w{}_{}", k, cs), "T1_DEC20_CLEAN3", &dec20_c3, k, 3, cs, 3.0, 1.0, 8_192, 12_000, 250, 700 + k as u32 * 31 + ci as u32, None));
            }
        }
        // Also top 5 cribs on DEC20_4RAW (w=18,19, n=3)
        for k in [18usize, 19] {
            for (ci, &cs) in ["PILICA", "TOMASZOW", "KAVALLERIE", "DIVISION", "VERBINDUNG"].iter().enumerate() {
                s3_rows.push(run_s3(&format!("T1_4RAW_w{}_{}", k, cs), "T1_DEC20_4RAW", &dec20_4r, k, 3, cs, 3.0, 1.0, 8_192, 12_000, 200, 900 + k as u32 * 17 + ci as u32, None));
            }
        }

        let obj = serde_json::json!({
            "adapter_name": gpu.info.name,
            "adapter_backend": format!("{:?}", gpu.info.backend),
            "adapter_vendor": gpu.info.vendor,
            "adapter_device": gpu.info.device,
            "adapter_driver_info": gpu.info.driver_info,
            "lm_tags": { "de_xsp": dx_tag, "de_nosp": dn_tag, "fr": fr_tag },
            "parity": { "ubchi_crib_max_abs_diff": u_max_d, "adfgx_coupled_fixed_sq_max_abs_diff": a_max_d },
            "strike1a_calibration": s1a_rows,
            "strike1b_coupled": s1b_rows,
            "strike3_crib": s3_rows,
        });
        let mut f = File::create("strike13_raw.json").unwrap();
        f.write_all(serde_json::to_string_pretty(&obj).unwrap().as_bytes()).unwrap();
        println!("\nWROTE strike13_raw.json");
        return;
    }

    if run_mode == "strike3_full" {
        println!("\n=== STRIKE 3 FULL: CRIB-CONSTRAINED UBCHI (TDR-safe chunk=50, calibrated w=6.0) ===");
        let mut s3_rows = Vec::new();
        let run_s3 = |lbl: &str, tgt: &str, ms: &[Vec<u8>], k: usize, n: u32, crib_s: &str, cw: f32, ceb: f32, ch: u32, it: u32, ck: u32, sd: u32, tord: Option<&[u8]>| -> Strike3Row {
            let crib = cpu_21b::parse_letters(crib_s);
            let (gs, ev, cm, cands) = gpu.run_ubchi_crib(ms, &dx_buf, dx_sc, dx_off, k, 1, n, &crib, cw, ceb, ch, it, ck, 8, sd, true, 128);
            let s2_in: Vec<(f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.3.clone())).collect();
            let (bqg, bord, pts, best_ch, rt_ok, rt_tot) = cpu_21b::stage2_ubchi_polish(ms, k, 1, n as usize, &s2_in, &dx_qg, &crib);
            let ex = tord.map(|t| bord == t);
            println!("  [{:30}] k={:2} crib={:11} w={:.1} {:.1}M ({:.1}M/s, {:.0}ms) hits={}/{} lm={:.3} QG={:.4}{}",
                lbl, k, crib_s, cw, ev as f64/1e6, (ev as f64/gs)/1e6, cm, best_ch, crib.len(), cands[0].1, bqg,
                ex.map(|x| format!(" EX={}", x)).unwrap_or_default());
            let _ = std::io::stdout().flush();
            Strike3Row { label: lbl.into(), target: tgt.into(), crib: crib_s.into(), k, crib_w: cw, total_evals: ev, gpu_sec: gs, gpu_eps: ev as f64/gs, max_chunk_ms: cm, best_crib_hits: best_ch as u32, best_lm: cands[0].1, best_qg: bqg, exact_key: ex, rt_exact: rt_ok, rt_total: rt_tot, pts }
        };

        // Full calibration curve on REAL POS_KEY_DEC21 (k=18, n=3) with TDR-safe chunk=50!
        for &(cw, cs) in &[
            (1.5, "TOMASZOW"), (3.0, "TOMASZOW"), (6.0, "TOMASZOW"),
            (6.0, "VERBINDUNG"), (6.0, "SONDERN"), (6.0, "FROMMEL"), (6.0, "PILICA"),
        ] {
            s3_rows.push(run_s3(&format!("CAL_DEC21_{}_w{:.1}", cs, cw), "POS_KEY_DEC21", &dec21_m, 18, 3, cs, cw, 1.0, 16_384, 16_000, 50, 500 + (cw * 10.0) as u32 + cs.len() as u32, Some(dec21_ord)));
        }

        // Sweep Dec 19-21, 1914 Eastern Front cribs on Dec 20 CLEAN3 (w=17..20, n=3) using winning w=6.0!
        let cribs_pilica = [
            "PILICA", "TOMASZOW", "SPALA", "FROMMEL", "POSEN",
            "KAVALLERIE", "DIVISION", "ANGRIFF", "BEFEHL", "KORPS",
            "REGIMENT", "BRUECKE", "UEBERGANG", "VERBINDUNG", "NACHRICHT",
        ];
        for k in 17usize..=20 {
            for (ci, &cs) in cribs_pilica.iter().enumerate() {
                s3_rows.push(run_s3(&format!("T1_DEC20_w{}_{}", k, cs), "T1_DEC20_CLEAN3", &dec20_c3, k, 3, cs, 6.0, 1.0, 8_192, 12_000, 80, 700 + k as u32 * 31 + ci as u32, None));
            }
        }
        // Also top 6 cribs on DEC20_4RAW (w=18,19, n=3)
        for k in [18usize, 19] {
            for (ci, &cs) in ["PILICA", "TOMASZOW", "SPALA", "KAVALLERIE", "DIVISION", "VERBINDUNG"].iter().enumerate() {
                s3_rows.push(run_s3(&format!("T1_4RAW_w{}_{}", k, cs), "T1_DEC20_4RAW", &dec20_4r, k, 3, cs, 6.0, 1.0, 8_192, 12_000, 50, 900 + k as u32 * 17 + ci as u32, None));
            }
        }
        // Bonus: authentic July 1918 Ukraine cribs on ALACHI 114 (w=18..22, n=0)
        let cribs_alachi = ["EICHHORN", "UKRAINE", "HEERESGR", "TRANSPORT", "EISENBAHN", "LUDENDORFF"];
        for k in [18usize, 20, 22] {
            for (ci, &cs) in cribs_alachi.iter().enumerate() {
                s3_rows.push(run_s3(&format!("T2_AL114_w{}_{}", k, cs), "T2_ALACHI114", &al114_m, k, 0, cs, 6.0, 1.0, 8_192, 12_000, 100, 1100 + k as u32 * 13 + ci as u32, None));
            }
        }

        let mut f = File::create("strike3_full.json").unwrap();
        f.write_all(serde_json::to_string_pretty(&serde_json::json!({
            "parity_ubchi_crib_max_abs_diff": u_max_d,
            "rows": s3_rows,
        })).unwrap().as_bytes()).unwrap();
        println!("\nWROTE strike3_full.json");
        return;
    }

    if run_mode == "strike1a_full" {
        let hk_p = format!("{}/known_adfgx_halfkeys.json", d1_dir);
        let hk_val: serde_json::Value = serde_json::from_str(&fs::read_to_string(&hk_p).unwrap()).unwrap();
        let mut squares: Vec<(String, [u8; 25])> = Vec::new();
        let mut keys: Vec<(String, Vec<u8>)> = Vec::new();

        if let Some(arr) = hk_val.get("adfgx_1918_keys").and_then(|v| v.as_array()) {
            for item in arr {
                let lbl = item.get("key_day").and_then(|v| v.as_str()).unwrap_or("adfgx").to_string();
                let sq_s = item.get("square_25").and_then(|v| v.as_str()).unwrap_or("");
                if cpu_21b::parse_letters(sq_s).len() == 25 {
                    let sq = cpu_21b::parse_grid_25(sq_s);
                    if !squares.iter().any(|(_, s)| *s == sq) { squares.push((lbl.clone(), sq)); }
                }
                if let Some(o) = item.get("order_0based").and_then(|v| v.as_array()) {
                    let ord: Vec<u8> = o.iter().map(|x| x.as_u64().unwrap() as u8).collect();
                    if ord.len() >= 10 && ord.len() <= 24 { keys.push((lbl, ord)); }
                }
            }
        }
        if let Some(arr) = hk_val.get("adfgvx_1918_reference_keys").and_then(|v| v.as_array()) {
            for item in arr {
                let lbl = item.get("label").or_else(|| item.get("key_day")).and_then(|v| v.as_str()).unwrap_or("adfgvx").to_string();
                if let Some(o) = item.get("order_0based").and_then(|v| v.as_array()) {
                    let ord: Vec<u8> = o.iter().map(|x| x.as_u64().unwrap() as u8).collect();
                    if ord.len() >= 10 && ord.len() <= 24 && !keys.iter().any(|(_, k)| *k == ord) {
                        keys.push((lbl, ord));
                    }
                }
            }
        }
        println!("\n=== STRIKE 1A FULL HALF-KEY SWEEP: {} unique 5x5 squares, {} unique transpositions ===", squares.len(), keys.len());

        let mut rows = Vec::new();
        for (tgt_name, ms) in [("T5_MAR29_KEY2", &mar29_k2_m), ("T6_MAR13_ADFGX", &mar13_m)] {
            // Fixed square -> single-columnar GPU SA across w=14..24
            for (sname, sq) in &squares {
                let mut best_q = -10.0f32;
                let mut best_k = 0usize;
                let mut best_pts = Vec::new();
                let mut tot_ev = 0u64;
                let mut tot_s = 0.0f64;
                let mut max_cm = 0.0f64;
                for k in 14usize..=24 {
                    let (gs, ev, cm, cands) = gpu.run_adfgx_coupled(ms, &dn_buf, dn_sc, dn_off, k, 0, Some(sq), 0, 14, 0.0, 4096, 12_000, 1000, 8, 1000 + k as u32, true, 64);
                    tot_ev += ev; tot_s += gs; max_cm = max_cm.max(cm);
                    let tc: Vec<(f32, Vec<u8>)> = cands.iter().map(|r| (r.0, r.3.clone())).collect();
                    let (bqg, _ord, pts) = cpu_21b::stage2_fixed_sq_polish(ms, k, sq, &tc, &dn_qg);
                    if bqg > best_q { best_q = bqg; best_k = k; best_pts = pts; }
                }
                println!("  [SQ {} -> {}] best_k={:2} QG={:.4} ({:.1}M evals, {:.2}s) pt0={}", sname, tgt_name, best_k, best_q, tot_ev as f64/1e6, tot_s, best_pts.get(0).map(|s| s.as_str()).unwrap_or(""));
                rows.push(Strike1ARow { label: format!("SQ_{}_ON_{}", sname, tgt_name), mode: "fixed_sq".into(), k: best_k, total_evals: tot_ev, gpu_sec: tot_s, gpu_eps: tot_ev as f64/tot_s.max(1e-6), max_chunk_ms: max_cm, best_qg: best_q, exact_key: None, pts: best_pts });
            }
            // Fixed transposition key -> 24t Polybius quadgram SA
            for (kname, ord) in &keys {
                let t0 = Instant::now();
                let digs = cpu_21b::adfgx_digraphs(ms, ord, ord.len());
                let (bqg, _map) = cpu_21b::solve_polybius_sa_single(&digs, &dn_qg, 7777 + ord.len() as u64, 24, 25_000);
                let pts = cpu_21b::decode_digs_ascii(&digs, &_map);
                let dt = t0.elapsed().as_secs_f64();
                println!("  [TR {} (k={}) -> {}] QG={:.4} ({:.2}s) pt0={}", kname, ord.len(), tgt_name, bqg, dt, pts.get(0).map(|s| s.as_str()).unwrap_or(""));
                rows.push(Strike1ARow { label: format!("TR_{}_ON_{}", kname, tgt_name), mode: "fixed_tr".into(), k: ord.len(), total_evals: 24 * 25_000, gpu_sec: dt, gpu_eps: (24.0 * 25_000.0)/dt.max(1e-6), max_chunk_ms: 0.0, best_qg: bqg, exact_key: None, pts });
            }
        }
        let mut f = File::create("strike1a_full.json").unwrap();
        f.write_all(serde_json::to_string_pretty(&serde_json::json!({ "squares_count": squares.len(), "keys_count": keys.len(), "rows": rows })).unwrap().as_bytes()).unwrap();
        println!("\nWROTE strike1a_full.json");
        return;
    }

    if run_mode == "strike2_book" {
        let de_p = format!("{}/wwi_german_bookstream.txt", d1_dir);
        let fr_p = format!("{}/wwi_french_bookstream.txt", d1_dir);
        println!("\n=== STRIKE 2: MASSIVE SLIDING-WINDOW BOOK SWEEP ===");

        let load_stream = |p: &str| -> String {
            if !Path::new(p).exists() { return String::new(); }
            let mut s = String::new();
            File::open(p).unwrap().read_to_string(&mut s).unwrap();
            s
        };
        let de_txt = load_stream(&de_p);
        let fr_txt = load_stream(&fr_p);
        println!("Loaded streams: DE={} bytes | FR={} bytes", de_txt.len(), fr_txt.len());

        // Helper: collect unique word-aligned AND sliding phrase windows up to cap_per_k per width
        let collect_windows = |txt: &str, k: usize, cap_per_k: usize, include_eisernes: bool| -> (Vec<u32>, Vec<String>, usize) {
            let mut seen = HashSet::<u64>::with_capacity(cap_per_k.min(2_000_000));
            let mut packed = Vec::<u32>::new();
            let mut samples = Vec::<String>::new();
            let mut raw_cnt = 0usize;
            let bytes = txt.as_bytes();
            let mut compact = Vec::<u8>::with_capacity(bytes.len());
            let mut word_starts = Vec::<usize>::new();
            let mut in_word = false;
            for &b in bytes {
                if b.is_ascii_uppercase() {
                    if !in_word { word_starts.push(compact.len()); in_word = true; }
                    compact.push(b);
                } else {
                    in_word = false;
                }
            }
            if include_eisernes {
                for probe in ["EISERNESKREUZ", "DEUTSCHLANDUEBERALLES", "KAISERWILHELM"] {
                    if probe.len() == k {
                        let o = cpu_21b::keyword_to_order(probe.as_bytes());
                        if seen.insert(cpu_21b::hash_packed_ord(&o)) {
                            packed.extend_from_slice(&o);
                            samples.push(probe.to_string());
                        }
                    }
                }
            }
            // Priority 1: word-aligned starts (exact human book-passphrase extraction!)
            for &ws in &word_starts {
                if ws + k > compact.len() { break; }
                raw_cnt += 1;
                let sl = &compact[ws..ws + k];
                let o = cpu_21b::keyword_to_order(sl);
                let h = cpu_21b::hash_packed_ord(&o);
                if seen.insert(h) {
                    packed.extend_from_slice(&o);
                    samples.push(String::from_utf8_lossy(sl).to_string());
                    if samples.len() >= cap_per_k { return (packed, samples, raw_cnt); }
                }
            }
            // Priority 2: arbitrary sliding offset step=1 until cap_per_k
            let mut i = 0usize;
            while i + k <= compact.len() && samples.len() < cap_per_k {
                raw_cnt += 1;
                let sl = &compact[i..i + k];
                let o = cpu_21b::keyword_to_order(sl);
                let h = cpu_21b::hash_packed_ord(&o);
                if seen.insert(h) {
                    packed.extend_from_slice(&o);
                    samples.push(String::from_utf8_lossy(sl).to_string());
                }
                i += 1;
            }
            (packed, samples, raw_cnt)
        };

        let mut rows = Vec::new();
        let cap_u = 1_000_000usize; // 1M UNIQUE column orders per width! (~24 MB packed, ~10ms/width on RX 5700 XT!)
        let cap_a = 262_144usize;   // 262K unique per width for ADFGX coupled freq-rank

        // Calibration: check POS_DEC21 / POS_AL266 phrase presence & sweep DE widths 17..22
        if !de_txt.is_empty() {
            for (tgt_name, ms, ks, mode_u, n_nulls, qg_ref, tb, sc, off, is_adfgx) in [
                ("T1_DEC20_CLEAN3", &dec20_c3, vec![17, 18, 19, 20], 1u32, 3u32, &dx_qg, &dx_buf, dx_sc, dx_off, false),
                ("T2_ALACHI114", &al114_m, vec![17, 18, 19, 20, 21, 22, 23], 1u32, 0u32, &dx_qg, &dx_buf, dx_sc, dx_off, false),
                ("T5_MAR29_KEY2", &mar29_k2_m, vec![15, 16, 17, 18, 19, 20, 21, 22, 23], 2u32, 0u32, &dn_qg, &dn_buf, dn_sc, dn_off, true),
                ("T6_MAR13_ADFGX", &mar13_m, vec![15, 16, 17, 18, 19, 20, 21, 22, 23], 2u32, 0u32, &dn_qg, &dn_buf, dn_sc, dn_off, true),
            ] {
                for k in ks {
                    let cap = if is_adfgx { cap_a } else { cap_u };
                    let (pk, phrases, raw_w) = collect_windows(&de_txt, k, cap, false);
                    let n_u = phrases.len();
                    let (dt, top) = if is_adfgx {
                        gpu.sweep_adfgx_batch(ms, tb, sc, off, k, mode_u, None, &pk, n_u, 16)
                    } else {
                        gpu.sweep_ubchi_batch(ms, tb, sc, off, k, mode_u, n_nulls, &pk, n_u, 16)
                    };
                    let mut best_q = -10.0f32;
                    let mut best_ph = String::new();
                    let mut best_pv = String::new();
                    let mut best_sc = -10.0f32;
                    for &(ssc, idx) in &top {
                        let o = cpu_21b::keyword_to_order(phrases[idx].as_bytes());
                        let ord = unpack_ord(&o, k);
                        let (q, pv) = if is_adfgx {
                            let digs = cpu_21b::adfgx_digraphs(ms, &ord, k);
                            let (qq, mp) = cpu_21b::solve_polybius_sa_single(&digs, qg_ref, 8888, 6, 4000);
                            (qq, cpu_21b::decode_digs_ascii(&digs, &mp)[0].clone())
                        } else {
                            let qq = cpu_21b::score_qg_ubchi(ms, &ord, k, mode_u, n_nulls as usize, qg_ref);
                            let p0 = cpu_21b::to_ascii(&cpu_21b::ubchi_dec(&ms[0], &ord, k, mode_u, n_nulls as usize).0);
                            (qq, p0)
                        };
                        if q > best_q { best_q = q; best_sc = ssc; best_ph = phrases[idx].clone(); best_pv = pv; }
                    }
                    println!("  [BOOK {} k={:2}] uniq={:7} ({:.2}s, {:.2}M/s) top={:?} sc={:.4} QG={:.4}",
                        tgt_name, k, n_u, dt, (n_u as f64/dt)/1e6, best_ph, best_sc, best_q);
                    rows.push(BookSweepRow { target: tgt_name.into(), stream: "DE".into(), k, unique_keys: n_u, raw_windows: raw_w, gpu_sec: dt, keys_per_sec: n_u as f64/dt, top_score: best_sc, top_qg: best_q, top_phrase: best_ph, top_pt_preview: best_pv });
                }
            }
            // Control check on POS_ALACHI_266 (k=22)
            let _ = al266_m.len() + al266_ord.len();
        }
        if !fr_txt.is_empty() {
            for k in 15usize..=23 {
                let (pk, phrases, raw_w) = collect_windows(&fr_txt, k, cap_u, false);
                let n_u = phrases.len();
                let (dt, top) = gpu.sweep_ubchi_batch(&ghdh_m, &fr_buf, fr_sc, fr_off, k, 1, 0, &pk, n_u, 16);
                let mut best_q = -10.0f32;
                let mut best_ph = String::new();
                let mut best_pv = String::new();
                let mut best_sc = -10.0f32;
                for &(ssc, idx) in &top {
                    let o = cpu_21b::keyword_to_order(phrases[idx].as_bytes());
                    let ord = unpack_ord(&o, k);
                    let qq = cpu_21b::score_qg_ubchi(&ghdh_m, &ord, k, 1, 0, &fr_qg);
                    let p0 = cpu_21b::to_ascii(&cpu_21b::ubchi_dec(&ghdh_m[0], &ord, k, 1, 0).0);
                    if qq > best_q { best_q = qq; best_sc = ssc; best_ph = phrases[idx].clone(); best_pv = p0; }
                }
                println!("  [BOOK T3_GHDH_FR k={:2}] uniq={:7} ({:.2}s, {:.2}M/s) top={:?} sc={:.4} QG={:.4}",
                    k, n_u, dt, (n_u as f64/dt)/1e6, best_ph, best_sc, best_q);
                rows.push(BookSweepRow { target: "T3_GHDH_FR".into(), stream: "FR".into(), k, unique_keys: n_u, raw_windows: raw_w, gpu_sec: dt, keys_per_sec: n_u as f64/dt, top_score: best_sc, top_qg: best_q, top_phrase: best_ph, top_pt_preview: best_pv });
            }
        }
        let mut f = File::create("strike2_book.json").unwrap();
        f.write_all(serde_json::to_string_pretty(&serde_json::json!({ "rows": rows })).unwrap().as_bytes()).unwrap();
        println!("\nWROTE strike2_book.json");
    }
}
