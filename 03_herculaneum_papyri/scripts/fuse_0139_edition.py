import urllib.request, json, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

Image.MAX_IMAGE_PIXELS = None
BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\herculaneum"
CAT_PATH = os.path.join(BASE, "master_311_catalog.json")
OUT_DIR = os.path.join(BASE, "pherc0139_edition")
TMP_DIR = os.path.join(BASE, "tmp_0139")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TMP_DIR, exist_ok=True)
S3 = "https://vesuvius-challenge-open-data.s3.amazonaws.com/"
MAX_TIF_BYTES = 220_000_000

# 9 radially ordered distinct wraps (outer -> inner) at 1.129um x 2.399um
TARGETS = [
    ("20260210000000", "G1_outer3389", 3389),
    ("20260318000000", "G2_outer3120", 3120),
    ("20260206000001", "G3_outer3042", 3042),
    ("20260325000000", "G4_mid2964",   2964),
    ("20260108000000", "G5_mid2828",   2828),
    ("20250831000000", "G6_mid2781",   2781),
    ("20260303000000", "G7_inner2537", 2537),
    ("20250108000005", "G8_inner2387", 2387),
    ("20250108000000", "G9_inner2192", 2192),
]


def head_size(rel):
    try:
        req = urllib.request.Request(S3 + rel, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            cl = r.headers.get("Content-Length")
            return int(cl) if cl else None
    except Exception:
        return None


def fetch_file(rel, loc):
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
    lo, hi = np.percentile(fg, 4), np.percentile(fg, 99.6)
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

    for seg_id, alias, span_x in TARGETS:
        item = cat[f"PHerc0139__{seg_id}"]
        models = item["models"][:2]
        print(f"=== FUSING {alias} ({seg_id}, span_x={span_x}) ===", flush=True)
        prunable = []
        arrays = []
        try:
            base_sz = None
            base_um = None
            for mi, m in enumerate(models):
                sz = head_size(m["tif"])
                if sz is not None and sz <= MAX_TIF_BYTES:
                    loc = os.path.join(TMP_DIR, f"{alias}__m{mi}.tif")
                    fetch_file(m["tif"], loc)
                    prunable.append(loc)
                    ds = 1.0
                    note = f"tif({sz/1e6:.0f}MB)"
                else:
                    loc = m["local_ds8"]
                    ds = 8.0
                    note = f"ds8(tif={sz/1e6:.0f}MB)" if sz else "ds8"
                im = Image.open(loc).convert("L")
                if base_sz is None:
                    sc = min(1.0, 2800.0 / max(im.size))
                    base_sz = (int(im.size[0] * sc), int(im.size[1] * sc))
                    base_um = (m.get("pixel_size_um") or 1.129) * ds / sc
                arr = np.asarray(im.resize(base_sz, Image.Resampling.LANCZOS), dtype=np.float32) / 255.0
                arrays.append(arr)
                print(f"  m{mi}: {m['family']} {note} -> {base_sz}", flush=True)

            # Crop to active ink union (not whole blank papyrus!)
            union = (arrays[0] > 0.05) | (arrays[1] > 0.05)
            ys, xs = np.where(union)
            if len(ys) > 200:
                y0, y1 = max(0, int(ys.min()) - 18), min(arrays[0].shape[0], int(ys.max()) + 18)
                x0, x1 = max(0, int(xs.min()) - 18), min(arrays[0].shape[1], int(xs.max()) + 18)
                a0, a1 = arrays[0][y0:y1, x0:x1], arrays[1][y0:y1, x0:x1]
            else:
                a0, a1 = arrays[0], arrays[1]
            r01 = interior_corr(a0, a1)

            n0 = norm_u8(a0).astype(np.float32) / 255.0
            n1 = norm_u8(a1).astype(np.float32) / 255.0
            bg0 = ndimage.gaussian_filter(n0, sigma=26.0)
            bg1 = ndimage.gaussian_filter(n1, sigma=26.0)
            c0 = np.clip(n0 - 0.55 * bg0, 0.0, 1.0)
            c1 = np.clip(n1 - 0.55 * bg1, 0.0, 1.0)
            fused = 0.65 * np.sqrt(c0 * c1) + 0.35 * (c0 + c1) * 0.5
            fused = ndimage.gaussian_filter(fused, sigma=0.55)
            u8 = norm_u8(fused)
            u8 = np.clip(((u8.astype(np.float32) / 255.0) ** 0.88) * 255.0, 0, 255).astype(np.uint8)

            # Tight vertical trim to text-bearing band if strip is mostly empty top/bottom
            row_e = (u8 > 55).mean(axis=1)
            active_rows = np.where(row_e > 0.006)[0]
            if len(active_rows) > 120:
                ry0 = max(0, int(active_rows[0]) - 25)
                ry1 = min(u8.shape[0], int(active_rows[-1]) + 25)
                u8 = u8[ry0:ry1, :]

            w_mm = round(u8.shape[1] * base_um / 1000.0, 1)
            h_mm = round(u8.shape[0] * base_um / 1000.0, 1)

            hdr = 44
            plate = Image.new("RGB", (u8.shape[1], u8.shape[0] + hdr), (10, 10, 14))
            plate.paste(Image.fromarray(u8).convert("RGB"), (0, hdr))
            ImageDraw.Draw(plate).text(
                (12, 12),
                f"PHerc. 139 (On Gods Bk 8) | {alias} | seg={seg_id} | {w_mm}x{h_mm}mm | r={r01:.2f} (1.129um mrg-1um x 2.399um new_canon)",
                fill=(175, 240, 255),
            )
            full_path = os.path.join(OUT_DIR, f"{alias}_full.png")
            plate.save(full_path, optimize=True)

            summary.append({
                "alias": alias, "seg_id": seg_id, "span_x": span_x, "r01": r01,
                "w_mm": w_mm, "h_mm": h_mm, "full_plate": full_path
            })
            print(f"  SAVED {alias}: {w_mm}x{h_mm}mm r={r01:.2f}", flush=True)
        finally:
            for pf in prunable:
                if os.path.exists(pf):
                    try: os.remove(pf)
                    except Exception: pass

    with open(os.path.join(BASE, "pherc0139_fuse_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"DONE: Fused {len(summary)}/9 distinct PHerc. 139 wraps!", flush=True)


if __name__ == "__main__":
    run()
