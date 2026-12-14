import urllib.request, json, os, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

Image.MAX_IMAGE_PIXELS = None
BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\herculaneum"
CAT_PATH = os.path.join(BASE, "master_311_catalog.json")
OUT_DIR = os.path.join(BASE, "pherc0172_edition")
TMP_DIR = os.path.join(BASE, "tmp_0172")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TMP_DIR, exist_ok=True)
S3 = "https://vesuvius-challenge-open-data.s3.amazonaws.com/"

# 8 radially ordered, spatially distinct high-yield wraps (outer -> inner)
TARGETS = [
    ("20250926122938", "W01_outer6751", 6751, False),
    ("20250926113336", "W02_outer6578", 6578, False),
    ("20251109232817", "W03_outer6398", 6398, False),
    ("20251113152136", "W04_mid6046",   6046, False),
    ("20251111210734", "W05_mid5940",   5940, False),
    ("20251110135803", "W06_mid5886",   5886, False),
    ("20251110110112", "W07_mid5863",   5863, False),
    ("20251115002748", "W08_inner5153", 5153, True),
]


def fetch_tif(rel, loc):
    req = urllib.request.Request(S3 + rel, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        with open(loc, "wb") as f:
            while True:
                b = r.read(1024 * 1024)
                if not b:
                    break
                f.write(b)
    return loc


def norm_u8(arr):
    fg = arr[arr > 0.02]
    if len(fg) < 100:
        return np.clip(arr * 255.0, 0, 255).astype(np.uint8)
    lo, hi = np.percentile(fg, 4), np.percentile(fg, 99.5)
    return np.clip((arr - lo) / max(1e-5, hi - lo) * 255.0, 0, 255).astype(np.uint8)


def interior_corr(x, y):
    m = (x > 0.02) & (y > 0.02)
    m = ndimage.binary_erosion(m, iterations=5)
    if m.sum() < 200:
        m = np.ones_like(x, dtype=bool)
    vx = x[m] - x[m].mean()
    vy = y[m] - y[m].mean()
    return round(float(np.dot(vx, vy) / (np.sqrt(np.dot(vx, vx) * np.dot(vy, vy)) + 1e-9)), 4)


def run():
    cat = json.load(open(CAT_PATH, encoding="utf-8"))["segments"]
    summary = []

    for seg_id, alias, span_x, is_pano in TARGETS:
        item = cat[f"PHerc0172__{seg_id}"]
        models = item["models"][:2]
        print(f"=== FUSING {alias} ({seg_id}, span_x={span_x}) ===", flush=True)
        prunable = []
        arrays = []
        try:
            max_dim = 4800 if is_pano else 2600
            base_sz = None
            base_um = None
            for mi, m in enumerate(models):
                loc = os.path.join(TMP_DIR, f"{alias}__m{mi}.tif")
                fetch_tif(m["tif"], loc)
                prunable.append(loc)
                im = Image.open(loc).convert("L")
                if base_sz is None:
                    sc = min(1.0, max_dim / max(im.size))
                    base_sz = (int(im.size[0] * sc), int(im.size[1] * sc))
                    base_um = 7.91 / sc
                arr = np.asarray(im.resize(base_sz, Image.Resampling.LANCZOS), dtype=np.float32) / 255.0
                arrays.append(arr)

            # Crop to active union
            union = (arrays[0] > 0.04) | (arrays[1] > 0.04)
            ys, xs = np.where(union)
            y0, y1 = max(0, int(ys.min()) - 12), min(arrays[0].shape[0], int(ys.max()) + 12)
            x0, x1 = max(0, int(xs.min()) - 12), min(arrays[0].shape[1], int(xs.max()) + 12)
            a0, a1 = arrays[0][y0:y1, x0:x1], arrays[1][y0:y1, x0:x1]
            r01 = interior_corr(a0, a1)

            # Local background subtraction (removes uneven hazy illumination across columns!)
            n0 = norm_u8(a0).astype(np.float32) / 255.0
            n1 = norm_u8(a1).astype(np.float32) / 255.0
            bg0 = ndimage.gaussian_filter(n0, sigma=24.0)
            bg1 = ndimage.gaussian_filter(n1, sigma=24.0)
            c0 = np.clip(n0 - 0.65 * bg0, 0.0, 1.0)
            c1 = np.clip(n1 - 0.65 * bg1, 0.0, 1.0)
            # Consensus geometric + mean blend
            fused = 0.68 * np.sqrt(c0 * c1) + 0.32 * (c0 + c1) * 0.5
            fused = ndimage.gaussian_filter(fused, sigma=0.55)
            u8 = norm_u8(fused)
            u8 = np.clip(((u8.astype(np.float32) / 255.0) ** 0.88) * 255.0, 0, 255).astype(np.uint8)

            w_mm = round(u8.shape[1] * base_um / 1000.0, 1)
            h_mm = round(u8.shape[0] * base_um / 1000.0, 1)

            # Save full plate
            hdr = 44
            plate = Image.new("RGB", (u8.shape[1], u8.shape[0] + hdr), (10, 10, 14))
            plate.paste(Image.fromarray(u8).convert("RGB"), (0, hdr))
            dr = ImageDraw.Draw(plate)
            dr.text((12, 12), f"PHerc. 172 (On Vices Bk 1) | {alias} | seg={seg_id} | {w_mm}x{h_mm}mm | r={r01:.2f} (timesformer x july_retreat)", fill=(175, 240, 255))
            full_path = os.path.join(OUT_DIR, f"{alias}_full.png")
            plate.save(full_path, optimize=True)

            # Save RGB agreement map
            r_ch = norm_u8(c0)
            g_ch = norm_u8(c1)
            b_ch = ((r_ch.astype(np.uint16) + g_ch.astype(np.uint16)) // 2).astype(np.uint8)
            rgb_im = Image.fromarray(np.stack([r_ch, g_ch, b_ch], axis=-1))
            rgb_im.thumbnail((1600, 1400), Image.BILINEAR)
            rgb_path = os.path.join(OUT_DIR, f"{alias}_rgb.png")
            rgb_im.save(rgb_path, optimize=True)

            # For panorama, slice into 4 zoomed column panels; for 2-column sheets, save left/right halves if wide!
            crops = []
            if is_pano:
                tile_w = int(u8.shape[1] * 0.28)
                xs_starts = np.linspace(0, u8.shape[1] - tile_w, 4, dtype=int)
                for ti, xs0 in enumerate(xs_starts, 1):
                    sub = u8[:, xs0:xs0 + tile_w]
                    cpath = os.path.join(OUT_DIR, f"{alias}_col{ti}.png")
                    cim = Image.fromarray(sub).convert("RGB")
                    out = Image.new("RGB", (cim.width, cim.height + 34), (10, 10, 14))
                    out.paste(cim, (0, 34))
                    ImageDraw.Draw(out).text((10, 9), f"{alias} Panel {ti}/4 (seg={seg_id}, r={r01:.2f})", fill=(255, 225, 130))
                    out.save(cpath, optimize=True)
                    crops.append(cpath)

            summary.append({
                "alias": alias, "seg_id": seg_id, "span_x": span_x, "r01": r01,
                "w_mm": w_mm, "h_mm": h_mm, "full_plate": full_path, "rgb_plate": rgb_path, "crops": crops
            })
            print(f"  SAVED {alias}: {w_mm}x{h_mm}mm r={r01:.2f} crops={len(crops)}", flush=True)
        finally:
            for pf in prunable:
                if os.path.exists(pf):
                    try: os.remove(pf)
                    except Exception: pass

    with open(os.path.join(BASE, "pherc0172_fuse_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"DONE: Fused {len(summary)}/8 distinct PHerc. 172 wraps!", flush=True)


if __name__ == "__main__":
    run()
