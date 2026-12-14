import urllib.request, json, os, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

Image.MAX_IMAGE_PIXELS = None
BASE_DIR = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\herculaneum"
CATALOG_PATH = os.path.join(BASE_DIR, "master_311_catalog.json")
OUT_DIR = os.path.join(BASE_DIR, "exhaustive_plates")
TMP_DIR = os.path.join(BASE_DIR, "tmp_tifs")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TMP_DIR, exist_ok=True)
S3 = "https://vesuvius-challenge-open-data.s3.amazonaws.com/"

MAX_TIF_BYTES = 260_000_000  # 260 MB cap: above this, ds8 is already > 4000-18000 px wide!

TARGETS = [
    ("PHercParis4", "20260623142658", "Paris4_2026_7col", True),
    ("PHercParis4", "20231012184424", "Paris4_2023_2col", True),
    ("PHerc0139",   "20250223000000", "0139_OnGods_A",    True),
    ("PHerc0139",   "20260206000001", "0139_OnGods_B",    True),
    ("PHerc0172",   "20251107110950", "0172_OnVices_A",   True),
    ("PHerc0172",   "20250926153406", "0172_OnVices_B",   True),
    ("PHerc1447",   "20250702235910", "1447_WrapA",       False),
    ("PHerc1447",   "20260928183143", "1447_WrapB",       False),
    ("PHerc0343P",  "20250511003658", "0343P_WrapA",      False),
    ("PHerc0500P2", "20250628074500", "0500P2_TierA",     False),
    ("PHerc1667",   "20251212185248", "1667_InnerA",      False),
    ("PHerc1667",   "20251223230000", "1667_InnerB",      False),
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
    if os.path.exists(loc) and os.path.getsize(loc) > 10_000:
        return loc
    req = urllib.request.Request(S3 + rel, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        with open(loc, "wb") as f:
            while True:
                chunk = r.read(1024 * 1024)
                if not chunk:
                    break
                f.write(chunk)
    return loc


def fetch_best_source(m, tmp_stem):
    """Use native TIFF if <= 260 MB; otherwise use cached ds8 (which is already 4,000-18,000 px wide on multi-gigapixel wraps!)."""
    tif_rel = m["tif"]
    sz = head_size(tif_rel)
    if sz is not None and sz <= MAX_TIF_BYTES:
        loc = os.path.join(TMP_DIR, f"{tmp_stem}.tif")
        fetch_file(tif_rel, loc)
        return loc, 1.0, True, f"native_tif({sz/1e6:.1f}MB)"
    # Use cached ds8 if available!
    ds8_loc = m.get("local_ds8")
    if ds8_loc and os.path.exists(ds8_loc):
        return ds8_loc, 8.0, False, f"ds8_cached(tif={sz/1e6:.0f}MB)" if sz else "ds8_cached"
    # Otherwise fetch ds8
    loc = os.path.join(TMP_DIR, f"{tmp_stem}_ds8.jpg")
    fetch_file(m["ds8"], loc)
    return loc, 8.0, True, f"ds8_dl(tif={sz/1e6:.0f}MB)" if sz else "ds8_dl"


def norm_u8(arr):
    fg = arr[arr > 0.02]
    if len(fg) < 100:
        return np.clip(arr * 255.0, 0, 255).astype(np.uint8)
    lo, hi = np.percentile(fg, 3), np.percentile(fg, 99.6)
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
    # Clean any stale temp files first
    for fn in os.listdir(TMP_DIR):
        try: os.remove(os.path.join(TMP_DIR, fn))
        except Exception: pass

    cat = json.load(open(CATALOG_PATH, encoding="utf-8"))["segments"]
    summary = []

    for sid, seg_id, alias, split_cols in TARGETS:
        key = f"{sid}__{seg_id}"
        item = cat.get(key)
        if not item:
            print(f"[MISS] {key} not in catalog", flush=True)
            continue
        models = item["models"][:3]
        print(f"\n=== FUSING {alias} ({sid} / {seg_id}, {len(models)} models, min_px={item['min_px_um']}um) ===", flush=True)
        prunable = []
        arrays = []
        meta_m = []
        base_size = None
        base_um = None

        try:
            for mi, m in enumerate(models):
                src_path, ds_factor, should_prune, src_note = fetch_best_source(m, f"{alias}__m{mi}")
                if should_prune:
                    prunable.append(src_path)
                im = Image.open(src_path)
                # Use draft decoding on huge JPEGs for speed
                max_dim = 4200 if split_cols else 2600
                if src_path.endswith(".jpg") and max(im.size) > max_dim * 2:
                    try:
                        im.draft("L", (max_dim, max_dim))
                    except Exception:
                        pass
                im = im.convert("L")
                if base_size is None:
                    sc = min(1.0, max_dim / max(im.size))
                    base_size = (max(64, int(im.size[0] * sc)), max(64, int(im.size[1] * sc)))
                    px_um = (m.get("pixel_size_um") or item.get("min_px_um") or 8.0) * ds_factor
                    base_um = px_um / sc
                im_r = im.resize(base_size, Image.Resampling.LANCZOS)
                arr = np.asarray(im_r, dtype=np.float32) / 255.0
                arrays.append(arr)
                meta_m.append(f"{m['family']}({m.get('pixel_size_um')}um,{src_note})")
                print(f"  m{mi}: {m['family']} {src_note} loaded={im.size} -> work={base_size}", flush=True)

            # Auto-crop active union
            union = np.zeros_like(arrays[0], dtype=bool)
            for a in arrays:
                union |= (a > 0.05)
            ys, xs = np.where(union)
            if len(ys) > 200:
                y0, y1 = max(0, int(ys.min()) - 16), min(arrays[0].shape[0], int(ys.max()) + 16)
                x0, x1 = max(0, int(xs.min()) - 16), min(arrays[0].shape[1], int(xs.max()) + 16)
                arrays = [a[y0:y1, x0:x1] for a in arrays]

            normed = [norm_u8(a).astype(np.float32) / 255.0 for a in arrays]
            covs = [a > 0.015 for a in arrays]
            if len(normed) >= 2:
                both = covs[0] & covs[1]
                geom = np.sqrt(np.maximum(0.0, normed[0] * normed[1]))
                if len(normed) >= 3:
                    all3 = both & covs[2]
                    geom3 = np.cbrt(np.maximum(0.0, normed[0] * normed[1] * normed[2]))
                    fused = np.where(all3, 0.65 * geom3 + 0.35 * (normed[0] + normed[1] + normed[2]) / 3.0,
                                     np.where(both, 0.65 * geom + 0.35 * (normed[0] + normed[1]) / 2.0,
                                              np.where(covs[0], normed[0], normed[1])))
                else:
                    fused = np.where(both, 0.65 * geom + 0.35 * (normed[0] + normed[1]) / 2.0,
                                     np.where(covs[0], normed[0], normed[1]))
                r01 = interior_corr(arrays[0], arrays[1])
                r02 = interior_corr(arrays[0], arrays[2]) if len(arrays) >= 3 else None
                r12 = interior_corr(arrays[1], arrays[2]) if len(arrays) >= 3 else None
            else:
                fused = normed[0]
                r01 = r02 = r12 = None

            w_mm = round(fused.shape[1] * base_um / 1000.0, 1)
            h_mm = round(fused.shape[0] * base_um / 1000.0, 1)

            fused_s = ndimage.gaussian_filter(fused, sigma=0.55)
            u8 = norm_u8(fused_s)
            u8 = np.clip(((u8.astype(np.float32) / 255.0) ** 0.90) * 255.0, 0, 255).astype(np.uint8)

            hdr = 48
            plate = Image.new("RGB", (u8.shape[1], u8.shape[0] + hdr), (10, 10, 14))
            plate.paste(Image.fromarray(u8).convert("RGB"), (0, hdr))
            dr = ImageDraw.Draw(plate)
            r_str = f"r01={r01:.2f}" if r01 is not None else "single-model"
            if r12 is not None:
                r_str += f" r02={r02:.2f} r12={r12:.2f}"
            dr.text((12, 8), f"{alias} | {sid} {seg_id} | {w_mm}x{h_mm}mm | {r_str}", fill=(175, 240, 255))
            dr.text((12, 26), f"Models: {', '.join(meta_m)}"[:160], fill=(210, 210, 200))

            full_path = os.path.join(OUT_DIR, f"{alias}_fused.png")
            plate.save(full_path, optimize=True)

            # RGB agreement overlay
            rgb_path = None
            if len(normed) >= 2:
                r_ch = norm_u8(normed[0])
                g_ch = norm_u8(normed[1])
                b_ch = norm_u8(normed[2]) if len(normed) >= 3 else ((r_ch.astype(np.uint16) + g_ch.astype(np.uint16)) // 2).astype(np.uint8)
                rgb_im = Image.fromarray(np.stack([r_ch, g_ch, b_ch], axis=-1))
                rgb_im.thumbnail((1800, 1400), Image.BILINEAR)
                rgb_path = os.path.join(OUT_DIR, f"{alias}_rgb.png")
                rgb_im.save(rgb_path, optimize=True)

            # Crisp zoomed column tiles for wide multi-column wraps
            crops = []
            if split_cols and u8.shape[1] > int(u8.shape[0] * 1.2):
                tile_w = max(650, min(1250, int(u8.shape[0] * 1.1)))
                n_tiles = min(5, max(2, math.ceil(u8.shape[1] / (tile_w * 0.85))))
                xs_starts = np.linspace(0, max(0, u8.shape[1] - tile_w), n_tiles, dtype=int)
                for ti, xs0 in enumerate(xs_starts, 1):
                    sub = u8[:, xs0:xs0 + tile_w]
                    if (sub > 70).mean() < 0.01:
                        continue
                    cpath = os.path.join(OUT_DIR, f"{alias}_tile{ti}.png")
                    cim = Image.fromarray(sub).convert("RGB")
                    c_out = Image.new("RGB", (cim.width, cim.height + 34), (10, 10, 14))
                    c_out.paste(cim, (0, 34))
                    ImageDraw.Draw(c_out).text((10, 9), f"{alias} Tile {ti}/{n_tiles} (x={xs0}..{xs0+tile_w}px, {r_str})", fill=(255, 225, 130))
                    c_out.save(cpath, optimize=True)
                    crops.append(cpath)

            summary.append({
                "alias": alias, "scroll": sid, "seg_id": seg_id, "models": meta_m,
                "w_mm": w_mm, "h_mm": h_mm, "r01": r01, "r02": r02, "r12": r12,
                "fused_plate": full_path, "rgb_plate": rgb_path, "tiles": crops,
            })
            print(f"  SAVED: {alias} ({w_mm}x{h_mm}mm, {r_str}, {len(crops)} zoom tiles)", flush=True)
        except Exception as e:
            print(f"  [ERR] {alias}: {e}", flush=True)
        finally:
            for tf in prunable:
                if os.path.exists(tf):
                    try: os.remove(tf)
                    except Exception: pass

    with open(os.path.join(BASE_DIR, "exhaustive_fuse_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"\nDONE: Fused {len(summary)}/{len(TARGETS)} newly uncovered targets; all raw temp TIFFs pruned.", flush=True)


if __name__ == "__main__":
    run()
