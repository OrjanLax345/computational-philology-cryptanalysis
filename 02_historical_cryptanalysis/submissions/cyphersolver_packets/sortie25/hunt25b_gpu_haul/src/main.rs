mod cpu_24c;

use bytemuck::{Pod, Zeroable};
use serde::Deserialize;
use std::collections::HashMap;
use std::fs::{self, File};
use std::io::Write;
use std::path::Path;
use std::time::Instant;
use wgpu::util::DeviceExt;

const WG_SIZE: u32 = 32;

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct HomParams {
    n_tok: u32, n_sym: u32, is_24: u32, allow_null: u32,
    iters: u32, step_offset: u32, total_iters: u32, num_chains: u32,
    seed: u32, num_replicas: u32, do_init: u32, do_polish: u32,
    t_min: f32, t_max: f32, tg_scale: f32, tg_offset: f32,
    w_mono: f32, w_null_pen: f32, max_null_frac: f32, w_div: f32,
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct HomState {
    best_score: f32, cur_score: f32, best_tg: f32, rng: u32,
    best_map: [u32; 32], cur_map: [u32; 32],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct PgParams {
    n_len: u32, mode: u32, period: u32, iters: u32,
    step_offset: u32, total_iters: u32, num_chains: u32, seed: u32,
    num_replicas: u32, do_init: u32, do_polish: u32, _pad0: u32,
    t_min: f32, t_max: f32, tg_scale: f32, tg_offset: f32,
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct PgState {
    best_score: f32, cur_score: f32, rng: u32, _pad0: u32,
    best_sq: [u32; 7], cur_sq: [u32; 7],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct PaParams {
    n_len: u32, key_len: u32, mode: u32, iters: u32,
    step_offset: u32, total_iters: u32, num_chains: u32, seed: u32,
    num_replicas: u32, do_init: u32, do_polish: u32, _pad0: u32,
    t_min: f32, t_max: f32, tg_scale: f32, tg_offset: f32,
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
struct PaState {
    best_score: f32, cur_score: f32, rng: u32, _pad0: u32,
    best_key: [u32; 7], cur_key: [u32; 7], best_alpha: [u32; 7], cur_alpha: [u32; 7],
}

fn unpack_bytes(w: &[u32], len: usize) -> Vec<u8> {
    (0..len).map(|i| ((w[i >> 2] >> ((i & 3) * 8)) & 0xff) as u8).collect()
}

struct LmPack {
    tag: String,
    is_24: bool,
    tg_i8: Vec<i8>,
    tg_buf: wgpu::Buffer,
    tg_scale: f32,
    tg_offset: f32,
    uni_p: [f32; 26],
    uni_buf: wgpu::Buffer,
    qg: Vec<f32>,
}

struct Gpu24C {
    device: wgpu::Device, queue: wgpu::Queue, info: wgpu::AdapterInfo,
    h_bgl: wgpu::BindGroupLayout, h_pipe: wgpu::ComputePipeline,
    pg_bgl: wgpu::BindGroupLayout, pg_pipe: wgpu::ComputePipeline,
    pa_bgl: wgpu::BindGroupLayout, pa_pipe: wgpu::ComputePipeline,
}

impl Gpu24C {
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
            label: Some("homophonic_forge"), required_features: wgpu::Features::empty(),
            required_limits: limits, experimental_features: wgpu::ExperimentalFeatures::disabled(),
            memory_hints: wgpu::MemoryHints::Performance, default_queue: Default::default(), trace: wgpu::Trace::Off,
        }).await.unwrap();

        let e = |b: u32, ty: wgpu::BufferBindingType| wgpu::BindGroupLayoutEntry {
            binding: b, visibility: wgpu::ShaderStages::COMPUTE,
            ty: wgpu::BindingType::Buffer { ty, has_dynamic_offset: false, min_binding_size: None }, count: None,
        };
        let mk_pipe = |lbl: &str, wgsl: &str, bgl: &wgpu::BindGroupLayout| {
            let sh = device.create_shader_module(wgpu::ShaderModuleDescriptor {
                label: Some(lbl), source: wgpu::ShaderSource::Wgsl(wgsl.into()),
            });
            let pl = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
                label: Some(lbl), bind_group_layouts: &[Some(bgl)], immediate_size: 0,
            });
            device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
                label: Some(lbl), layout: Some(&pl), module: &sh, entry_point: Some("main"),
                compilation_options: Default::default(), cache: None,
            })
        };
        let h_bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("h_bgl"),
            entries: &[
                e(0, wgpu::BufferBindingType::Uniform),
                e(1, wgpu::BufferBindingType::Storage { read_only: true }),
                e(2, wgpu::BufferBindingType::Storage { read_only: true }),
                e(3, wgpu::BufferBindingType::Storage { read_only: true }),
                e(4, wgpu::BufferBindingType::Storage { read_only: false }),
                e(5, wgpu::BufferBindingType::Storage { read_only: true }),
            ],
        });
        let h_pipe = mk_pipe("homophonic", include_str!("homophonic.wgsl"), &h_bgl);

        let pg_bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("pg_bgl"),
            entries: &[
                e(0, wgpu::BufferBindingType::Uniform),
                e(1, wgpu::BufferBindingType::Storage { read_only: true }),
                e(2, wgpu::BufferBindingType::Storage { read_only: true }),
                e(3, wgpu::BufferBindingType::Storage { read_only: false }),
            ],
        });
        let pg_pipe = mk_pipe("polygraphic", include_str!("polygraphic.wgsl"), &pg_bgl);
        let pa_bgl = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("pa_bgl"),
            entries: &[
                e(0, wgpu::BufferBindingType::Uniform),
                e(1, wgpu::BufferBindingType::Storage { read_only: true }),
                e(2, wgpu::BufferBindingType::Storage { read_only: true }),
                e(3, wgpu::BufferBindingType::Storage { read_only: false }),
            ],
        });
        let pa_pipe = mk_pipe("polyalpha", include_str!("polyalpha.wgsl"), &pa_bgl);
        Self { device, queue, info, h_bgl, h_pipe, pg_bgl, pg_pipe, pa_bgl, pa_pipe }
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
    fn run_hom(
        &self, tokens: &[u32], n_sym: usize, sym_fixed: &[u32], lm: &LmPack,
        allow_null: bool, w_mono: f32, w_null_pen: f32, max_null_frac: f32, w_div: f32,
        chains: u32, total_iters: u32, chunk_iters: u32, reps: u32, seed: u32, do_polish: bool, top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, Vec<u8>)>) {
        let t_buf = self.upload_u32("htok", tokens);
        let f_buf = self.upload_u32("hfix", sym_fixed);
        let st_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("hst"), contents: bytemuck::cast_slice(&vec![HomState::zeroed(); chains as usize]),
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
        });
        let mut p = HomParams {
            n_tok: tokens.len() as u32, n_sym: n_sym as u32, is_24: u32::from(lm.is_24), allow_null: u32::from(allow_null),
            iters: 0, step_offset: 0, total_iters, num_chains: chains, seed, num_replicas: reps,
            do_init: 1, do_polish: 0, t_min: 0.008, t_max: 0.45, tg_scale: lm.tg_scale, tg_offset: lm.tg_offset,
            w_mono, w_null_pen, max_null_frac, w_div,
        };
        let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("hp"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("hbg"), layout: &self.h_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: t_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: lm.tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: f_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: st_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 5, resource: lm.uni_buf.as_entire_binding() },
            ],
        });
        let n_wg = (chains + WG_SIZE - 1) / WG_SIZE;
        let t0 = Instant::now(); let mut max_cm = 0.0f64; let mut done = 0u32;
        if total_iters == 0 {
            self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.h_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
        } else {
            while done < total_iters {
                let it = (total_iters - done).min(chunk_iters);
                p.iters = it; p.step_offset = done; p.do_init = u32::from(done == 0);
                p.do_polish = u32::from(do_polish && done + it >= total_iters);
                self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.h_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
                self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
                max_cm = max_cm.max(tc.elapsed().as_secs_f64() * 1000.0);
                done += it;
            }
        }
        let sec = t0.elapsed().as_secs_f64().max(1e-9);
        let sts: Vec<HomState> = self.read_buf(&st_buf, chains as usize);
        let mut cands: Vec<(f32, Vec<u8>)> = sts.iter().map(|s| (s.best_tg, unpack_bytes(&s.best_map, n_sym))).collect();
        cands.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        cands.truncate(top_n);
        (sec, chains as u64 * total_iters.max(1) as u64, max_cm, cands)
    }

    #[allow(clippy::too_many_arguments)]
    fn run_pg(
        &self, ct: &[u8], mode: u32, period: usize, lm: &LmPack,
        chains: u32, total_iters: u32, chunk_iters: u32, reps: u32, seed: u32, do_polish: bool, top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, [u8; 25])>) {
        let ct_u32: Vec<u32> = ct.iter().map(|&x| x as u32).collect();
        let c_buf = self.upload_u32("pgct", &ct_u32);
        let st_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("pgst"), contents: bytemuck::cast_slice(&vec![PgState::zeroed(); chains as usize]),
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
        });
        let mut p = PgParams {
            n_len: ct.len() as u32, mode, period: period as u32, iters: 0, step_offset: 0, total_iters,
            num_chains: chains, seed, num_replicas: reps, do_init: 1, do_polish: 0, _pad0: 0,
            t_min: 0.008, t_max: 0.45, tg_scale: lm.tg_scale, tg_offset: lm.tg_offset,
        };
        let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("pgp"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("pgbg"), layout: &self.pg_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: c_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: lm.tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: st_buf.as_entire_binding() },
            ],
        });
        let n_wg = (chains + WG_SIZE - 1) / WG_SIZE;
        let t0 = Instant::now(); let mut max_cm = 0.0f64; let mut done = 0u32;
        if total_iters == 0 {
            self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.pg_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
        } else {
            while done < total_iters {
                let it = (total_iters - done).min(chunk_iters);
                p.iters = it; p.step_offset = done; p.do_init = u32::from(done == 0);
                p.do_polish = u32::from(do_polish && done + it >= total_iters);
                self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.pg_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
                self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
                max_cm = max_cm.max(tc.elapsed().as_secs_f64() * 1000.0);
                done += it;
            }
        }
        let sec = t0.elapsed().as_secs_f64().max(1e-9);
        let sts: Vec<PgState> = self.read_buf(&st_buf, chains as usize);
        let mut cands: Vec<(f32, [u8; 25])> = sts.iter().map(|s| {
            let v = unpack_bytes(&s.best_sq, 25); let mut a = [0u8; 25]; a.copy_from_slice(&v); (s.best_score, a)
        }).collect();
        cands.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        cands.truncate(top_n);
        (sec, chains as u64 * total_iters.max(1) as u64, max_cm, cands)
    }

    #[allow(clippy::too_many_arguments)]
    fn run_pa(
        &self, ct: &[u8], kl: usize, mode: u32, lm: &LmPack,
        chains: u32, total_iters: u32, chunk_iters: u32, reps: u32, seed: u32, do_polish: bool, top_n: usize,
    ) -> (f64, u64, f64, Vec<(f32, Vec<u8>, [u8; 26])>) {
        let ct_u32: Vec<u32> = ct.iter().map(|&x| x as u32).collect();
        let c_buf = self.upload_u32("pact", &ct_u32);
        let st_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("past"), contents: bytemuck::cast_slice(&vec![PaState::zeroed(); chains as usize]),
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_SRC,
        });
        let mut p = PaParams {
            n_len: ct.len() as u32, key_len: kl as u32, mode, iters: 0, step_offset: 0, total_iters,
            num_chains: chains, seed, num_replicas: reps, do_init: 1, do_polish: 0, _pad0: 0,
            t_min: 0.008, t_max: 0.45, tg_scale: lm.tg_scale, tg_offset: lm.tg_offset,
        };
        let p_buf = self.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("pap"), contents: bytemuck::bytes_of(&p), usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
        });
        let bg = self.device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("pabg"), layout: &self.pa_bgl,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: p_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: c_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: lm.tg_buf.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: st_buf.as_entire_binding() },
            ],
        });
        let n_wg = (chains + WG_SIZE - 1) / WG_SIZE;
        let t0 = Instant::now(); let mut max_cm = 0.0f64; let mut done = 0u32;
        if total_iters == 0 {
            self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
            let mut enc = self.device.create_command_encoder(&Default::default());
            { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.pa_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
            self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
        } else {
            while done < total_iters {
                let it = (total_iters - done).min(chunk_iters);
                p.iters = it; p.step_offset = done; p.do_init = u32::from(done == 0);
                p.do_polish = u32::from(do_polish && done + it >= total_iters);
                self.queue.write_buffer(&p_buf, 0, bytemuck::bytes_of(&p));
                let tc = Instant::now();
                let mut enc = self.device.create_command_encoder(&Default::default());
                { let mut cp = enc.begin_compute_pass(&Default::default()); cp.set_pipeline(&self.pa_pipe); cp.set_bind_group(0, &bg, &[]); cp.dispatch_workgroups(n_wg, 1, 1); }
                self.queue.submit(Some(enc.finish())); let _ = self.device.poll(wgpu::PollType::wait_indefinitely());
                max_cm = max_cm.max(tc.elapsed().as_secs_f64() * 1000.0);
                done += it;
            }
        }
        let sec = t0.elapsed().as_secs_f64().max(1e-9);
        let sts: Vec<PaState> = self.read_buf(&st_buf, chains as usize);
        let mut cands: Vec<(f32, Vec<u8>, [u8; 26])> = sts.iter().map(|s| {
            let av = unpack_bytes(&s.best_alpha, 26); let mut a = [0u8; 26]; a.copy_from_slice(&av);
            (s.best_score, unpack_bytes(&s.best_key, kl), a)
        }).collect();
        cands.sort_by(|a, b| b.0.partial_cmp(&a.0).unwrap_or(std::cmp::Ordering::Equal));
        cands.truncate(top_n);
        (sec, chains as u64 * total_iters.max(1) as u64, max_cm, cands)
    }
}

fn load_lm_24a(gpu: &Gpu24C, lm_dir: &str, name: &str, is_24: bool) -> Option<LmPack> {
    let man_p = format!("{}/HUNT24A_MANIFEST.json", lm_dir);
    let bg_p = format!("{}/{}_bg_f32.bin", lm_dir, name);
    let i8_p = format!("{}/{}_tg_i8.bin", lm_dir, name);
    let qg_p = format!("{}/{}_qg_f32.bin", lm_dir, name);
    if !Path::new(&man_p).exists() || !Path::new(&bg_p).exists() || !Path::new(&i8_p).exists() || !Path::new(&qg_p).exists() { return None; }
    let man: serde_json::Value = serde_json::from_str(&fs::read_to_string(&man_p).unwrap()).unwrap();
    let meta = man.get("profiles").or_else(|| man.get("models")).or_else(|| man.get("language_models")).and_then(|m| m.get(name))?;
    let scale = meta.get("tg_i8_scale").or_else(|| meta.get("scale")).or_else(|| meta.get("tg_i8").and_then(|x| x.get("scale"))).and_then(|v| v.as_f64())? as f32;
    let offset = meta.get("tg_i8_offset").or_else(|| meta.get("offset")).or_else(|| meta.get("tg_i8").and_then(|x| x.get("offset"))).and_then(|v| v.as_f64())? as f32;
    let bg = cpu_24c::load_f32_bin(&bg_p, 26 * 26);
    let mut uni_p = [0.0f32; 26];
    let mut usum = 0.0f64;
    for a in 0..26 {
        let mut rs = 0.0f64;
        for b in 0..26 { rs += 10.0f64.powf(bg[a * 26 + b] as f64); }
        uni_p[a] = rs as f32;
        usum += rs;
    }
    for a in 0..26 { uni_p[a] = (uni_p[a] as f64 / usum.max(1e-12)) as f32; }
    let uni_buf = gpu.device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
        label: Some("uni_p"), contents: bytemuck::cast_slice(&uni_p), usage: wgpu::BufferUsages::STORAGE,
    });
    let (tg_i8, pk) = cpu_24c::load_i8_bin_packed(&i8_p);
    let qg = cpu_24c::load_f32_bin(&qg_p, cpu_24c::QG_SIZE);
    let tg_buf = gpu.upload_u32(name, &pk);
    println!("Loaded 24A LM [{:6}]: scale={:.6} offset={:.6} is_24={} pE={:.3}", name, scale, offset, is_24, uni_p[4]);
    Some(LmPack { tag: name.to_string(), is_24, tg_i8, tg_buf, tg_scale: scale, tg_offset: offset, uni_p, uni_buf, qg })
}

fn lcg(s: &mut u64) -> u64 { *s = s.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407); *s >> 33 }

fn plant_hom_syn(pt_str: &str, is_24: bool, n_null: usize, n_rare: usize, ordered: bool, seed: u64) -> (Vec<u32>, usize, Vec<u32>, Vec<u8>) {
    let pt = cpu_24c::parse_letters_26(pt_str, is_24);
    let alpha: Vec<u8> = (0u8..26).filter(|&c| !is_24 || (c != 9 && c != 21)).collect();
    let mut rng = seed;
    // Build 2-homophone slots for top frequent letters so total active homophones ~40-45
    let mut sym_let = Vec::<u8>::new();
    for &ch in &alpha {
        sym_let.push(ch);
        if matches!(ch, 4 | 19 | 0 | 14 | 8 | 13 | 18 | 7 | 17 | 3 | 11 | 2 | 20) && sym_let.len() + alpha.len() < 46 {
            sym_let.push(ch);
        }
    }
    let mut freq_map: HashMap<u8, Vec<usize>> = HashMap::new();
    for (s, &ch) in sym_let.iter().enumerate() { freq_map.entry(ch).or_default().push(s); }
    let mut full_let = sym_let.clone();
    for _ in 0..n_null { full_let.push(cpu_24c::CH_NULL); }
    let n_base = full_let.len();
    for _ in 0..n_rare { full_let.push(cpu_24c::CH_MASK); }
    if !ordered {
        for i in (1..n_base).rev() { let j = (lcg(&mut rng) as usize) % (i + 1); full_let.swap(i, j); }
    }
    // Rebuild reverse lookup
    freq_map.clear();
    let mut null_syms = Vec::new();
    for (s, &ch) in full_let[..n_base].iter().enumerate() {
        if ch < 26 { freq_map.entry(ch).or_default().push(s); } else if ch == cpu_24c::CH_NULL { null_syms.push(s); }
    }
    let mut tokens = Vec::new();
    for (i, &ch) in pt.iter().enumerate() {
        if !null_syms.is_empty() && (lcg(&mut rng) % 14) == 0 {
            tokens.push(null_syms[(lcg(&mut rng) as usize) % null_syms.len()] as u32);
        }
        if n_rare > 0 && i > 0 && i % (pt.len() / n_rare.max(1)).max(1) == 0 && (i / (pt.len() / n_rare.max(1)).max(1)) <= n_rare {
            let rs = n_base + ((i / (pt.len() / n_rare.max(1)).max(1)) - 1).min(n_rare - 1);
            tokens.push(rs as u32);
        }
        let choices = &freq_map[&ch];
        tokens.push(choices[(lcg(&mut rng) as usize) % choices.len()] as u32);
    }
    let mut sym_fixed = vec![0u32; full_let.len()];
    for s in n_base..full_let.len() { sym_fixed[s] = 1; }
    (tokens, full_let.len(), sym_fixed, full_let)
}

#[derive(Deserialize)]
struct TargetPack {
    davison1584_control: Option<TargetEntry>,
    targets: Vec<TargetEntry>,
}
#[derive(Deserialize)]
struct TargetEntry {
    id: String,
    language: String,
    cipher_hypothesis: String,
    tokens: Vec<String>,
    #[serde(default)]
    is_24: bool,
    #[serde(default)]
    rare_codeword_threshold: Option<usize>,
    #[serde(default)]
    fixed_glosses: HashMap<String, String>,
    #[serde(default)]
    force_mask_tokens: Vec<String>,
    #[serde(default)]
    variants: Option<Vec<String>>,
}

fn encode_string_tokens(
    raw: &[String],
    mask_thresh: Option<usize>,
    fixed_glosses: &HashMap<String, String>,
    force_mask: &[String],
    is_24: bool,
) -> (Vec<u32>, usize, Vec<u32>, Vec<String>) {
    let mut counts: HashMap<String, usize> = HashMap::new();
    for t in raw { if t != "/" && t != "|" && t != "?" { *counts.entry(t.clone()).or_default() += 1; } }
    let mut vocab: Vec<String> = counts.keys().cloned().collect();
    // Sort numerically if numeric, else lexicographically (preserves ordered-key structure!)
    vocab.sort_by(|a, b| {
        match (a.parse::<i64>(), b.parse::<i64>()) {
            (Ok(x), Ok(y)) => x.cmp(&y),
            _ => a.cmp(b),
        }
    });
    let idx_map: HashMap<String, u32> = vocab.iter().enumerate().map(|(i, s)| (s.clone(), i as u32)).collect();
    let toks: Vec<u32> = raw.iter().map(|t| if t == "/" || t == "|" || t == "?" { 255u32 } else { idx_map[t] }).collect();
    let sym_fixed: Vec<u32> = vocab.iter().map(|s| {
        if let Some(gl) = fixed_glosses.get(s) {
            if gl.eq_ignore_ascii_case("NULL") {
                return 126u32;
            }
            if let Some(b) = gl.bytes().next() {
                let u = b.to_ascii_uppercase();
                if u.is_ascii_uppercase() {
                    let mut c = u - b'A';
                    if is_24 { if c == 9 { c = 8; } else if c == 21 { c = 20; } }
                    return 100u32 + c as u32;
                }
            }
        }
        if force_mask.contains(s) { return 1u32; }
        if let Some(th) = mask_thresh { u32::from(counts[s] <= th) } else { 0u32 }
    }).collect();
    (toks, vocab.len(), sym_fixed, vocab)
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mode = args.get(1).map(|s| s.as_str()).unwrap_or("all");
    let lm_dir = args.get(2).map(|s| s.as_str()).unwrap_or("../hunt24a_historical_lms");
    let tp_path = args.get(3).map(|s| s.as_str()).unwrap_or("../hunt24b_target_pack/hunt24b_targets.json");
    pollster::block_on(run(mode, lm_dir, tp_path));
}

async fn run(mode: &str, lm_dir: &str, tp_path: &str) {
    let gpu = Gpu24C::new().await;
    println!("GPU: {:?} | backend={:?}", gpu.info.name, gpu.info.backend);

    let lm_names = [("eme_24", true), ("en_26", false), ("emf_24", true), ("fr_26", false), ("la_24", true), ("emg_26", false), ("emi_24", true), ("it_26", false), ("ems_26", false)];
    let mut lms: HashMap<String, LmPack> = HashMap::new();
    for &(nm, is24) in &lm_names {
        if let Some(p) = load_lm_24a(&gpu, lm_dir, nm, is24) { lms.insert(nm.to_string(), p); }
    }
    assert!(lms.contains_key("eme_24"), "Need eme_24 LM from Hunt 24A in {}", lm_dir);
    let eme = &lms["eme_24"];
    let en26 = lms.get("en_26").unwrap_or(eme);

    let mut tot_gpu_evals = 0u64;
    let mut max_cm = 0.0f64;

    // 1. EXACT GPU/CPU PARITY CHECK ACROSS ALL 3 KERNELS
    let cal_pt = "ITISTHEOPINIONOFTHESECRETARYOFTHECOUNCILTHATTHEQUEENSHOULDSENDANAMBASSADORTOFRANCEANDFLANDERSWITHOUTDELAYTOSECURESUPPORTFORTHEPROTESTANTCAUSEINTHELOWCOUNTRIESANDTOPREVENTANYINVASIONFROMTHEROYALFLEET";
    let (cal_toks, cal_ns, cal_fix, _cal_true_map) = plant_hom_syn(cal_pt, true, 0, 0, false, 111);
    let mut d_hom = 0.0f32;
    let (_, _, _, hc) = gpu.run_hom(&cal_toks, cal_ns, &cal_fix, eme, false, 0.0, 0.0, 0.0, 0.0, 64, 0, 0, 1, 1, false, 64);
    for &(gtg, ref mp) in &hc {
        let ctg = cpu_24c::score_hom_tg_i8_cpu(&cal_toks, mp, cal_ns, &eme.tg_i8, eme.tg_scale, eme.tg_offset);
        d_hom = d_hom.max((gtg - ctg).abs());
    }
    let mut syn_sq = [0u8; 25]; let mut si = 0;
    for c in 0u8..26 { if c != 9 { syn_sq[si] = c; si += 1; } }
    let mut rng = 222u64;
    for i in (1..25).rev() { let j = (lcg(&mut rng) as usize) % (i + 1); syn_sq.swap(i, j); }
    let pf_pt = cpu_24c::parse_letters_26(cal_pt, true);
    let pf_ct = cpu_24c::playfair_enc(&pf_pt, &syn_sq);
    let bf_ct = cpu_24c::bifid_enc(&pf_pt, &syn_sq, 7);
    let (_, _, _, pgc) = gpu.run_pg(&pf_ct, 0, 0, en26, 64, 0, 0, 1, 2, false, 64);
    let mut d_pf = 0.0f32;
    for &(gsc, ref sq) in &pgc {
        let pt_d = cpu_24c::playfair_dec(&pf_ct, sq);
        let mut s = 0i32; let mut cnt = 0;
        for i in 2..pt_d.len() { s += en26.tg_i8[(pt_d[i-2] as usize * 26 + pt_d[i-1] as usize) * 26 + pt_d[i] as usize] as i32; cnt += 1; }
        let csc = (s as f32 / cnt as f32) * en26.tg_scale + en26.tg_offset;
        d_pf = d_pf.max((gsc - csc).abs());
    }
    let vig_key = cpu_24c::parse_letters_26("ELIZABETHAN", false);
    let vig_pt = cpu_24c::parse_letters_26(cal_pt, false);
    let vig_ct: Vec<u8> = vig_pt.iter().enumerate().map(|(i, &c)| (c + vig_key[i % vig_key.len()]) % 26).collect();
    let ak_ct: Vec<u8> = vig_pt.iter().enumerate().map(|(i, &c)| (c + if i < vig_key.len() { vig_key[i] } else { vig_pt[i - vig_key.len()] }) % 26).collect();
    let mut q_alpha: [u8; 26] = core::array::from_fn(|i| i as u8);
    for i in (1..26).rev() { let j = (lcg(&mut rng) as usize) % (i + 1); q_alpha.swap(i, j); }
    let mut q_inv = [0usize; 26]; for (i, &c) in q_alpha.iter().enumerate() { q_inv[c as usize] = i; }
    let qg3_ct: Vec<u8> = vig_pt.iter().enumerate().map(|(i, &c)| q_alpha[(q_inv[c as usize] + vig_key[i % vig_key.len()] as usize) % 26]).collect();
    let (_, _, _, pac) = gpu.run_pa(&vig_ct, 11, 0, en26, 64, 0, 0, 1, 3, false, 64);
    let mut d_pa = 0.0f32;
    for &(gsc, ref ky, ref al) in &pac {
        let pt_d = cpu_24c::polyalpha_dec(&vig_ct, 0, ky, al);
        let mut s = 0i32; let mut cnt = 0;
        for i in 2..pt_d.len() { s += en26.tg_i8[(pt_d[i-2] as usize * 26 + pt_d[i-1] as usize) * 26 + pt_d[i] as usize] as i32; cnt += 1; }
        let csc = (s as f32 / cnt as f32) * en26.tg_scale + en26.tg_offset;
        d_pa = d_pa.max((gsc - csc).abs());
    }
    println!("PARITY: homophonic={:.2e} playfair={:.2e} vigenere={:.2e}", d_hom, d_pf, d_pa);
    assert!(d_hom < 1e-4 && d_pf < 1e-4 && d_pa < 1e-4);

    // 2. CALIBRATIONS ACROSS ALL 3 KERNELS
    println!("\n=== CALIBRATIONS (homophonic + polygraphic + polyalpha) ===");
    let mut calibs = Vec::new();

    let w_kl_hom = 2.5f32;
    // Cal 2: Synthetic Homophonic + 5 nulls + 5 rare codewords (N=400, S=55)
    let long_pt = format!("{}{}", cal_pt, cal_pt);
    let (h_tok, h_ns, h_fix, h_true) = plant_hom_syn(&long_pt[..390], true, 5, 5, false, 2026);
    let (hs, hev, hcm, hcands) = gpu.run_hom(&h_tok, h_ns, &h_fix, eme, true, 0.0, 2.0, 0.14, w_kl_hom, 8192, 10000, 100, 8, 201, false, 128);
    tot_gpu_evals += hev; max_cm = max_cm.max(hcm);
    let (hq, hmp, hpt) = cpu_24c::stage2_hom_qg_polish(&h_tok, h_ns, &h_fix, true, true, 2.0, 0.14, w_kl_hom, &eme.uni_p, &hcands, &eme.qg);
    let hkl = cpu_24c::uni_kl_log10(&hpt, &eme.uni_p);
    let (_, hz, hb) = cpu_24c::mc_verify_hom(&h_tok, &hmp, &h_fix, h_ns, &eme.qg, 10_000, 901);
    let h_acc = h_tok.iter().filter(|&&t| (t as usize) < h_ns && h_true[t as usize] < 26).map(|&t| usize::from(hmp[t as usize] == h_true[t as usize])).sum::<usize>() as f64 / h_tok.iter().filter(|&&t| (t as usize) < h_ns && h_true[t as usize] < 26).count() as f64;
    println!("  [CAL_HOM_NULL_RARE] N={} S={} ({:.1}M/s, {:.0}ms) QG={:.4} KL={:.3} acc={:.1}% mc_z={:+.2} beats={}/10000",
        h_tok.len(), h_ns, (hev as f64/hs)/1e6, hcm, hq, hkl, h_acc*100.0, hz, hb);
    calibs.push(serde_json::json!({"label":"CAL_HOM_NULL_RARE","N":h_tok.len(),"S":h_ns,"eps":hev as f64/hs,"max_chunk_ms":hcm,"qg":hq,"kl_log10":hkl,"char_acc":h_acc,"mc_z":hz,"mc_beats":hb,"pt":cpu_24c::to_ascii_opt(&hpt)}));

    // Cal 3: Short Ordered 1-part nomenclator (w_mono=0.0 vs 0.6)
    let (o_tok, o_ns, o_fix, o_true) = plant_hom_syn(&long_pt[..160], true, 0, 0, true, 3030);
    for wm in [0.0f32, 0.60] {
        let (os, oev, ocm, oc) = gpu.run_hom(&o_tok, o_ns, &o_fix, eme, false, wm, 0.0, 0.0, w_kl_hom, 8192, 10000, 100, 8, 301 + (wm * 100.0) as u32, false, 128);
        tot_gpu_evals += oev; max_cm = max_cm.max(ocm);
        let (oq, omp, opt) = cpu_24c::stage2_hom_qg_polish(&o_tok, o_ns, &o_fix, true, false, 0.0, 0.0, w_kl_hom, &eme.uni_p, &oc, &eme.qg);
        let okl = cpu_24c::uni_kl_log10(&opt, &eme.uni_p);
        let acc = o_tok.iter().map(|&t| usize::from(omp[t as usize] == o_true[t as usize])).sum::<usize>() as f64 / o_tok.len() as f64;
        println!("  [CAL_ORDERED_wmono_{:.2}] N={} S={} ({:.1}M/s, {:.0}ms) QG={:.4} KL={:.3} acc={:.1}%", wm, o_tok.len(), o_ns, (oev as f64/os)/1e6, ocm, oq, okl, acc*100.0);
        calibs.push(serde_json::json!({"label":format!("CAL_ORDERED_wmono_{:.2}", wm),"w_mono":wm,"N":o_tok.len(),"S":o_ns,"eps":oev as f64/os,"max_chunk_ms":ocm,"qg":oq,"kl_log10":okl,"char_acc":acc,"pt":cpu_24c::to_ascii_opt(&opt)}));
    }

    // Cal 4: Playfair + Bifid P=7
    for (lbl, ct, pmode, per) in [("CAL_PLAYFAIR_200", &pf_ct, 0u32, 0usize), ("CAL_BIFID_P7_200", &bf_ct, 1u32, 7usize)] {
        let (ps, pev, pcm, pc) = gpu.run_pg(ct, pmode, per, en26, 8192, 6000, 300, 8, 401 + pmode, true, 96);
        tot_gpu_evals += pev; max_cm = max_cm.max(pcm);
        let (pq, _psq, ppt) = cpu_24c::stage2_pg_qg(ct, pmode, per, &pc, &en26.qg);
        let acc = ppt.iter().zip(pf_pt.iter()).filter(|&(a, b)| a == b).count() as f64 / pf_pt.len() as f64;
        println!("  [{:20}] ({:.1}M/s, {:.0}ms) QG={:.4} acc={:.1}%", lbl, (pev as f64/ps)/1e6, pcm, pq, acc*100.0);
        calibs.push(serde_json::json!({"label":lbl,"eps":pev as f64/ps,"max_chunk_ms":pcm,"qg":pq,"char_acc":acc,"pt":cpu_24c::to_ascii_opt(&ppt)}));
    }

    // Cal 5: L=11 Vigenere, Autokey, Quagmire III
    for (lbl, ct, amode) in [("CAL_VIGENERE_L11", &vig_ct, 0u32), ("CAL_AUTOKEY_L11", &ak_ct, 2u32), ("CAL_QUAGMIRE3_L11", &qg3_ct, 3u32)] {
        let (ch, it) = if amode == 3 { (16384u32, 18000u32) } else { (8192u32, 6000u32) };
        let (as_, aev, acm, ac) = gpu.run_pa(ct, 11, amode, en26, ch, it, 300, 8, 501 + amode, true, 96);
        tot_gpu_evals += aev; max_cm = max_cm.max(acm);
        let (aq, _ak, _aa, apt) = cpu_24c::stage2_pa_qg(ct, amode, 11, &ac, &en26.qg);
        let acc = apt.iter().zip(vig_pt.iter()).filter(|&(a, b)| a == b).count() as f64 / vig_pt.len() as f64;
        println!("  [{:20}] ({:.1}M/s, {:.0}ms) QG={:.4} acc={:.1}%", lbl, (aev as f64/as_)/1e6, acm, aq, acc*100.0);
        calibs.push(serde_json::json!({"label":lbl,"eps":aev as f64/as_,"max_chunk_ms":acm,"qg":aq,"char_acc":acc,"pt":cpu_24c::to_ascii_opt(&apt)}));
    }

    let mut live_results = Vec::new();
    let mut davison_cal = serde_json::json!(null);
    if mode != "calib_only" && Path::new(tp_path).exists() {
        let tp: TargetPack = serde_json::from_str(&fs::read_to_string(tp_path).unwrap()).unwrap();

        // Cal 1: REAL William Davison 1584!
        if let Some(dav) = &tp.davison1584_control {
            let empty_gl = HashMap::new();
            let (dtok, dns, dfix, _dvoc) = encode_string_tokens(&dav.tokens, None, &empty_gl, &[], true);
            let (ds, dev, dcm, dc) = gpu.run_hom(&dtok, dns, &dfix, eme, false, 0.0, 0.0, 0.0, w_kl_hom, 16384, 12000, 250, 8, 601, true, 128);
            tot_gpu_evals += dev; max_cm = max_cm.max(dcm);
            let (dq, dmp, dpt) = cpu_24c::stage2_hom_qg_polish(&dtok, dns, &dfix, true, false, 0.0, 0.0, w_kl_hom, &eme.uni_p, &dc, &eme.qg);
            let dkl = cpu_24c::uni_kl_log10(&dpt, &eme.uni_p);
            let (_, dz, db) = cpu_24c::mc_verify_hom(&dtok, &dmp, &dfix, dns, &eme.qg, 10_000, 602);
            let dstr = cpu_24c::to_ascii_opt(&dpt);
            println!("\n  [CAL_REAL_DAVISON_1584] N={} S={} ({:.1}M/s, {:.0}ms) QG={:.4} KL={:.3} mc_z={:+.2} beats={}/10000\n    pt={}",
                dtok.len(), dns, (dev as f64/ds)/1e6, dcm, dq, dkl, dz, db, &dstr[..dstr.len().min(160)]);
            davison_cal = serde_json::json!({"N":dtok.len(),"S":dns,"eps":dev as f64/ds,"max_chunk_ms":dcm,"qg":dq,"kl_log10":dkl,"mc_z":dz,"mc_beats":db,"pt":dstr});
        }

        // LIVE ASSAULT ON ALL DESK 3 TARGETS!
        println!("\n=== LIVE 1500-1899 TARGET ASSAULT ===");
        for t in &tp.targets {
            let lm = lms.get(&t.language).unwrap_or_else(|| {
                if t.language.starts_with("fr") { lms.get("emf_24").or_else(|| lms.get("fr_26")).unwrap_or(eme) }
                else if t.language.starts_with("la") { lms.get("la_24").unwrap_or(eme) }
                else if t.language.starts_with("de") || t.language.starts_with("emg") { lms.get("emg_26").unwrap_or(eme) }
                else if t.language.starts_with("it") || t.language.starts_with("emi") { lms.get("emi_24").unwrap_or(eme) }
                else if t.language.starts_with("es") || t.language.starts_with("ems") { lms.get("ems_26").unwrap_or(eme) }
                else if t.is_24 { eme } else { en26 }
            });
            let hyp = t.cipher_hypothesis.to_ascii_lowercase();
            println!("\n--- Target {} (lang={}, hyp={}, N={}) ---", t.id, lm.tag, t.cipher_hypothesis, t.tokens.len());

            if hyp.contains("playfair") || hyp.contains("bifid") {
                let joined: String = t.tokens.join("");
                let ct = cpu_24c::parse_letters_26(&joined, true);
                let mut best_row = serde_json::json!({"qg": -10.0});
                let mut best_q = -10.0f32;
                let modes: Vec<(u32, usize, &str)> = if hyp.contains("bifid") {
                    (5usize..=15).map(|p| (1u32, p, "bifid")).collect()
                } else { vec![(0u32, 0usize, "playfair")] };
                for (pm, per, mn) in modes {
                    let (gs, ev, cm, pc) = gpu.run_pg(&ct, pm, per, lm, 8192, 8000, 300, 8, 700 + per as u32, true, 96);
                    tot_gpu_evals += ev; max_cm = max_cm.max(cm);
                    let (q, _sq, pt) = cpu_24c::stage2_pg_qg(&ct, pm, per, &pc, &lm.qg);
                    let (_, z, b) = cpu_24c::mc_verify_letters(&pt, &lm.qg, 10_000, 701 + per as u64);
                    let pstr = cpu_24c::to_ascii_opt(&pt);
                    println!("  [{} p={:2}] ({:.1}M/s, {:.0}ms) QG={:.4} mc_z={:+.2} beats={}/10000 pt={}", mn, per, (ev as f64/gs)/1e6, cm, q, z, b, &pstr[..pstr.len().min(72)]);
                    if q > best_q { best_q = q; best_row = serde_json::json!({"mode":mn,"period":per,"qg":q,"mc_z":z,"mc_beats":b,"pt":pstr,"eps":ev as f64/gs}); }
                }
                live_results.push(serde_json::json!({"id":t.id,"language":lm.tag,"hypothesis":t.cipher_hypothesis,"best":best_row}));
            } else if hyp.contains("vigen") || hyp.contains("autokey") || hyp.contains("beaufort") || hyp.contains("quagmire") || hyp.contains("polyalpha") {
                let joined: String = t.tokens.join("");
                let ct = cpu_24c::parse_letters_26(&joined, false);
                let mut best_row = serde_json::json!({"qg": -10.0});
                let mut best_q = -10.0f32;
                let amodes: &[u32] = if hyp.contains("autokey") { &[2] } else if hyp.contains("quagmire") { &[3] } else { &[0, 1, 2, 3] };
                let mut per_mode = Vec::new();
                for &am in amodes {
                    let mut m_best_q = -10.0f32;
                    let mut m_best_row = serde_json::json!({"qg": -10.0});
                    for kl in 3usize..=20 {
                        let (gs, ev, cm, ac) = gpu.run_pa(&ct, kl, am, lm, 4096, 4000, 300, 8, 800 + am * 31 + kl as u32, true, 48);
                        tot_gpu_evals += ev; max_cm = max_cm.max(cm);
                        let (q, ky, _al, pt) = cpu_24c::stage2_pa_qg(&ct, am, kl, &ac, &lm.qg);
                        if q > m_best_q {
                            let (_, z, b) = cpu_24c::mc_verify_letters(&pt, &lm.qg, 10_000, 801 + am as u64 * 31 + kl as u64);
                            let pstr = cpu_24c::to_ascii_opt(&pt);
                            let kstr: String = ky.iter().map(|&c| (b'A' + c) as char).collect();
                            m_best_q = q;
                            m_best_row = serde_json::json!({"mode":am,"key_len":kl,"key":kstr,"qg":q,"mc_z":z,"mc_beats":b,"pt":pstr,"eps":ev as f64/gs});
                        }
                        if q > best_q {
                            best_q = q;
                            best_row = m_best_row.clone();
                        }
                    }
                    per_mode.push(m_best_row);
                }
                println!("  [POLYALPHA best] {}", best_row);
                live_results.push(serde_json::json!({"id":t.id,"language":lm.tag,"hypothesis":t.cipher_hypothesis,"best":best_row,"per_mode":per_mode}));
            } else {
                // Flagship Homophonic: test (raw no-null), (auto-null), (rare-masked), (soft monotonic ordered), and (gloss-pinned if present)!
                let mut variants = Vec::new();
                let empty_gl = HashMap::new();
                let mut specs: Vec<(&str, Option<usize>, bool, f32, bool)> = vec![
                    ("HOM_STRICT", None, false, 0.0f32, false),
                    ("HOM_AUTONULL", None, true, 0.0, false),
                    ("HOM_RARE_MASK2", t.rare_codeword_threshold.or(Some(2)), false, 0.0, false),
                    ("HOM_ORDERED_MONO", None, true, 0.45, false),
                ];
                if !t.fixed_glosses.is_empty() {
                    specs.push(("HOM_GLOSS_PINNED", None, true, 0.0, true));
                    specs.push(("HOM_GLOSS_MASK2", t.rare_codeword_threshold.or(Some(2)), false, 0.0, true));
                }
                for (vname, mask_th, allow_null, wm, use_gl) in specs {
                    if let Some(ref only) = t.variants {
                        if !only.iter().any(|x| x == vname) { continue; }
                    }
                    let gl = if use_gl { &t.fixed_glosses } else { &empty_gl };
                    let fm: &[String] = if use_gl || vname.contains("MASK") { &t.force_mask_tokens } else { &[] };
                    let (toks, ns, fix, voc) = encode_string_tokens(&t.tokens, mask_th, gl, fm, lm.is_24);
                    if ns > 128 || toks.len() > 4096 { continue; }
                    let (gs, ev, cm, hc) = gpu.run_hom(&toks, ns, &fix, lm, allow_null, wm, 2.0, 0.14, w_kl_hom, 8192, 12_000, 100, 8, 900 + vname.len() as u32 + (u32::from(use_gl) * 77), false, 128);
                    tot_gpu_evals += ev; max_cm = max_cm.max(cm);
                    let (q, mp, pt) = cpu_24c::stage2_hom_qg_polish(&toks, ns, &fix, lm.is_24, allow_null, 2.0, 0.14, w_kl_hom, &lm.uni_p, &hc, &lm.qg);
                    let kl = cpu_24c::uni_kl_log10(&pt, &lm.uni_p);
                    let (_, z, b) = cpu_24c::mc_verify_hom(&toks, &mp, &fix, ns, &lm.qg, 10_000, 950 + vname.len() as u64);
                    let pstr = cpu_24c::to_ascii_opt(&pt);
                    let map_kv: serde_json::Map<String, serde_json::Value> = voc.iter().enumerate().map(|(i, s)| {
                        let c = mp[i];
                        let val = if c < 26 { format!("{}", (b'A' + c) as char) } else if c == 26 { "NULL".into() } else { "MASK".into() };
                        (s.clone(), serde_json::Value::String(val))
                    }).collect();
                    println!("  [{:16}] ({:.1}M/s, {:.0}ms) QG={:.4} KL={:.3} mc_z={:+.2} beats={}/10000 pt={}", vname, (ev as f64/gs)/1e6, cm, q, kl, z, b, &pstr[..pstr.len().min(72)]);
                    variants.push(serde_json::json!({"variant":vname,"N":toks.len(),"S":ns,"use_glosses":use_gl,"eps":ev as f64/gs,"max_chunk_ms":cm,"qg":q,"kl_log10":kl,"mc_z":z,"mc_beats":b,"pt":pstr,"key_map":map_kv}));
                }
                live_results.push(serde_json::json!({"id":t.id,"language":lm.tag,"hypothesis":t.cipher_hypothesis,"variants":variants}));
            }
        }
    }

    let out = serde_json::json!({
        "hardware": {
            "gpu_name": gpu.info.name, "backend": format!("{:?}", gpu.info.backend),
            "vendor_hex": format!("0x{:04x}", gpu.info.vendor), "device_hex": format!("0x{:04x}", gpu.info.device),
            "driver_info": gpu.info.driver_info,
            "parity": { "homophonic_max_abs_diff": d_hom, "playfair_max_abs_diff": d_pf, "vigenere_max_abs_diff": d_pa },
            "total_gpu_evals": tot_gpu_evals, "max_single_dispatch_chunk_ms": max_cm,
        },
        "loaded_lms": lms.keys().cloned().collect::<Vec<_>>(),
        "davison1584_calibration": davison_cal,
        "synthetic_calibrations": calibs,
        "live_results": live_results,
    });
    let mut f = File::create("hunt25b_raw.json").unwrap();
    f.write_all(serde_json::to_string_pretty(&out).unwrap().as_bytes()).unwrap();
    println!("\nWROTE hunt25b_raw.json | GPU_EVALS={} | MAX_CHUNK={:.1}ms", tot_gpu_evals, max_cm);
}
