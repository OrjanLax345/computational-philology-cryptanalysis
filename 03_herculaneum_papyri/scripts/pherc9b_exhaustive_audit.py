import urllib.request, json, os, sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

Image.MAX_IMAGE_PIXELS = None
BASE_DIR = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\herculaneum"
META_PATH = os.path.join(BASE_DIR, "metadata.json")
TIF_DIR = os.path.join(BASE_DIR, "fullres_tifs")
OUT_DIR = os.path.join(BASE_DIR, "pherc9b_exhaustive")
os.makedirs(TIF_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)
S3 = "https://vesuvius-challenge-open-data.s3.amazonaws.com/"

ALREADY_READ_5 = {
    "20250919125754": "C1",
    "20250919132115": "C2",
    "20250919064353": "C4",
    "20250919130642": "C5",
    "20250919131642": "C6",
}


def norm_u8(arr):
    fg = arr[arr > 0.02]
    if len(fg) < 100:
        return np.clip(arr * 255.0, 0, 255).astype(np.uint8)
    lo, hi = np.percentile(fg, 2), np.percentile(fg, 99.6)
    return np.clip((arr - lo) / max(1e-5, hi - lo) * 255.0, 0, 255).astype(np.uint8)


def interior_pcorr(x, y):
    mask = (x > 0.015) & (y > 0.015)
    mask = ndimage.binary_erosion(mask, iterations=5)
    if mask.sum() < 200:
        mask = np.ones_like(x, dtype=bool)
    vx = x[mask] - x[mask].mean()
    vy = y[mask] - y[mask].mean()
    denom = float(np.sqrt(np.dot(vx, vx) * np.dot(vy, vy))) + 1e-9
    return round(float(np.dot(vx, vy) / denom), 4)


def fetch_tif(rel_path, local_path):
    if os.path.exists(local_path) and os.path.getsize(local_path) > 50_000:
        return local_path
    req = urllib.request.Request(S3 + rel_path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        b = r.read()
    with open(local_path, "wb") as f:
        f.write(b)
    return local_path


def run_all_18():
    data = json.load(open(META_PATH, encoding="utf-8"))
    sample = data["samples"]["PHerc0009B"]
    segs = sample["segments"]

    jobs = []
    for seg_id, sg in sorted(segs.items()):
        p24 = pv4 = pa3 = None
        for it in (sg.get("data") or []):
            if isinstance(it, dict) and it.get("type") == "ink-detection":
                for o in it.get("origins", []):
                    p = o.get("path", "")
                    if not p.endswith(".tif"):
                        continue
                    if "2.401um" in p:
                        p24 = p
                    elif "reader-v4" in p and not pv4:
                        pv4 = p
                    elif "argus-v3" in p and not pa3:
                        pa3 = p
        if p24 or pv4 or pa3:
            bbox = ((sg.get("creation") or {}).get("metadata") or {}).get("bbox")
            jobs.append((seg_id, p24, pv4, pa3, bbox))

    print(f"Auditing ALL {len(jobs)} ink segments of PHerc. 9B (2.401um x reader-v4 x argus-v3)...")

    results = []
    thumb_items = []
    for idx, (seg_id, p24, pv4, pa3, bbox) in enumerate(jobs, 1):
        alias = ALREADY_READ_5.get(seg_id, f"W{idx:02d}")
        cached_24 = os.path.join(TIF_DIR, f"9B_{alias}__2um.tif") if seg_id in ALREADY_READ_5 else os.path.join(OUT_DIR, f"{seg_id}_2um.tif")
        tmp_v4 = os.path.join(OUT_DIR, f"{seg_id}_v4.tif")
        tmp_a3 = os.path.join(OUT_DIR, f"{seg_id}_a3.tif")

        prunable = []
        try:
            if p24 and not os.path.exists(cached_24):
                fetch_tif(p24, cached_24)
                if seg_id not in ALREADY_READ_5:
                    prunable.append(cached_24)
            if pv4:
                fetch_tif(pv4, tmp_v4)
                prunable.append(tmp_v4)
            if pa3:
                fetch_tif(pa3, tmp_a3)
                prunable.append(tmp_a3)

            im24 = Image.open(cached_24).convert("L")
            sc = min(1.0, 2200.0 / max(im24.size))
            wsz = (int(im24.size[0] * sc), int(im24.size[1] * sc))
            um_w = 2.401 / sc

            a24 = np.asarray(im24.resize(wsz, Image.Resampling.LANCZOS), dtype=np.float32) / 255.0
            av4 = np.asarray(Image.open(tmp_v4).convert("L").resize(wsz, Image.Resampling.LANCZOS), dtype=np.float32) / 255.0 if os.path.exists(tmp_v4) else a24
            aa3 = np.asarray(Image.open(tmp_a3).convert("L").resize(wsz, Image.Resampling.LANCZOS), dtype=np.float32) / 255.0 if os.path.exists(tmp_a3) else a24

            mask = (a24 > 0.06) | (av4 > 0.06) | (aa3 > 0.06)
            ys, xs = np.where(mask)
            if len(ys) < 100:
                y0, y1, x0, x1 = 0, a24.shape[0], 0, a24.shape[1]
            else:
                y0, y1 = max(0, int(ys.min()) - 20), min(a24.shape[0], int(ys.max()) + 20)
                x0, x1 = max(0, int(xs.min()) - 20), min(a24.shape[1], int(xs.max()) + 20)

            c24, cv4, ca3 = a24[y0:y1, x0:x1], av4[y0:y1, x0:x1], aa3[y0:y1, x0:x1]
            w_mm = round((x1 - x0) * um_w / 1000.0, 2)
            h_mm = round((y1 - y0) * um_w / 1000.0, 2)

            # 1D FFT interline pitch (3.5 - 9.0 mm) on 3-model consensus
            n24 = norm_u8(c24).astype(np.float32) / 255.0
            nv4 = norm_u8(cv4).astype(np.float32) / 255.0
            na3 = norm_u8(ca3).astype(np.float32) / 255.0
            cons3 = 0.55 * ((n24 * nv4 * na3 + 1e-9) ** (1.0 / 3.0)) + 0.45 * n24

            prof = cons3.mean(axis=1)
            prof -= prof.mean()
            spec = np.abs(np.fft.rfft(prof * np.hanning(len(prof)))) ** 2
            freqs = np.fft.rfftfreq(len(prof))
            fm = (freqs >= um_w / 9000.0) & (freqs <= um_w / 3500.0)
            if np.any(fm):
                band_s = spec[fm]
                band_f = freqs[fm]
                pk = int(np.argmax(band_s))
                pitch_mm = round((1.0 / float(band_f[pk])) * um_w / 1000.0, 2)
                fft_snr = round(float(band_s[pk] / (np.median(band_s) + 1e-12)), 2)
            else:
                pitch_mm, fft_snr = None, 0.0

            r_24_v4 = interior_pcorr(c24, cv4)
            r_24_a3 = interior_pcorr(c24, ca3)
            r_v4_a3 = interior_pcorr(cv4, ca3)
            ink_frac = round(float((cons3 > 0.28).mean()), 4)

            # 3D radial depth proxy (bbox center y)
            y_mid = round((bbox[0][1] + bbox[1][1]) * 0.5, 1) if bbox else None

            rec = {
                "seg_id": seg_id,
                "alias": alias,
                "previously_read": seg_id in ALREADY_READ_5,
                "w_mm": w_mm,
                "h_mm": h_mm,
                "y_mid_vox": y_mid,
                "pitch_mm": pitch_mm,
                "fft_snr": fft_snr,
                "r_24_v4": r_24_v4,
                "r_24_a3": r_24_a3,
                "r_v4_a3": r_v4_a3,
                "ink_frac": ink_frac,
            }
            results.append(rec)
            print(f"  [{idx:2d}/18] {seg_id} ({alias:<3}) {w_mm:5.1f}x{h_mm:5.1f}mm y={str(y_mid):>6} pitch={str(pitch_mm):>5}mm fft={fft_snr:5.1f} r24v4={r_24_v4:.2f} rv4a3={r_v4_a3:.2f} ink={ink_frac:.3f}")

            plate = norm_u8(ndimage.gaussian_filter(cons3, sigma=0.65))
            if seg_id not in ALREADY_READ_5:
                plate_path = os.path.join(OUT_DIR, f"9B_{seg_id}_3model.png")
                Image.fromarray(plate).save(plate_path, optimize=True)
                # Also save side-by-side Recto vs Mirrored-Verso inspection plate for top candidates
                if r_24_v4 >= 0.45 and fft_snr >= 8.0:
                    mir_path = os.path.join(OUT_DIR, f"9B_{seg_id}_recto_vs_verso.png")
                    p_rgb = Image.fromarray(plate).convert("RGB")
                    m_rgb = p_rgb.transpose(Image.FLIP_LEFT_RIGHT)
                    comb = Image.new("RGB", (p_rgb.width * 2 + 20, p_rgb.height + 42), (16, 16, 20))
                    comb.paste(p_rgb, (0, 42))
                    comb.paste(m_rgb, (p_rgb.width + 20, 42))
                    dr = ImageDraw.Draw(comb)
                    dr.text((10, 12), f"PHerc. 9B {seg_id} NORMAL (RECTO) | pitch={pitch_mm}mm | r24v4={r_24_v4:.2f}", fill=(160, 240, 255))
                    dr.text((p_rgb.width + 30, 12), f"HORIZONTAL MIRROR (VERSO / BLEED-THROUGH CHECK)", fill=(255, 200, 140))
                    comb.save(mir_path, optimize=True)
                    rec["recto_verso_plate"] = mir_path
                rec["plate_path"] = plate_path
                thumb_items.append((rec, plate))
        finally:
            for pf in prunable:
                if os.path.exists(pf):
                    try: os.remove(pf)
                    except Exception: pass

    out_json = os.path.join(BASE_DIR, "pherc9b_18wrap_audit.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    # Render contact atlas of ALL 13 newly inspected UHD wraps
    if thumb_items:
        thumb_items.sort(key=lambda x: (x[0]["r_24_v4"] * math.log1p(x[0]["fft_snr"])), reverse=True)
        cols = 4
        rows = math.ceil(len(thumb_items) / cols)
        tw, th, hdr = 420, 360, 46
        canvas = Image.new("RGB", (cols * tw, rows * (th + hdr) + 42), (14, 14, 18))
        draw = ImageDraw.Draw(canvas)
        draw.text((12, 10), f"PHerc. 9B — All {len(thumb_items)} Remaining Wraps (2.401um x reader-v4 x argus-v3 Fusion)", fill=(255, 225, 130))
        for i, (rec, plate) in enumerate(thumb_items):
            r, c = i // cols, i % cols
            x0, y0 = c * tw, 42 + r * (th + hdr)
            im = Image.fromarray(plate).convert("RGB")
            im.thumbnail((tw - 10, th - 8), Image.BILINEAR)
            canvas.paste(im, (x0 + 5, y0 + hdr + 4))
            draw.rectangle([x0 + 2, y0 + 2, x0 + tw - 2, y0 + th + hdr - 2], outline=(75, 80, 95), width=1)
            draw.text((x0 + 8, y0 + 5), f"#{i+1} {rec['seg_id']} | {rec['w_mm']}x{rec['h_mm']}mm | y={rec['y_mid_vox']}", fill=(170, 235, 255))
            draw.text((x0 + 8, y0 + 23), f"pitch={rec['pitch_mm']}mm fft={rec['fft_snr']:.1f} r24v4={rec['r_24_v4']:.2f} rv4a3={rec['r_v4_a3']:.2f}", fill=(220, 220, 200))
        atlas_path = os.path.join(OUT_DIR, "pherc9b_remaining13_uhd.png")
        canvas.save(atlas_path, optimize=True)
        print(f"Saved 13-wrap remaining UHD atlas to {atlas_path}")

    pitches = [r["pitch_mm"] for r in results if r["pitch_mm"] and r["fft_snr"] >= 8.0]
    if pitches:
        print(f"\nPHerc. 9B interline pitch across all wraps with FFT>=8 (n={len(pitches)}): min={min(pitches)}mm, median={np.median(pitches):.2f}mm, max={max(pitches)}mm")


if __name__ == "__main__":
    run_all_18()
