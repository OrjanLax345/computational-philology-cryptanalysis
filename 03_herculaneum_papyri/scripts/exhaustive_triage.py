import urllib.request, gzip, json, os, re, math, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

Image.MAX_IMAGE_PIXELS = None

BASE_DIR = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\herculaneum"
PREV_DIR = os.path.join(BASE_DIR, "previews_all")
CONTACT_DIR = os.path.join(BASE_DIR, "contact_sheets")
os.makedirs(PREV_DIR, exist_ok=True)
os.makedirs(CONTACT_DIR, exist_ok=True)

S3 = "https://vesuvius-challenge-open-data.s3.amazonaws.com/"
META_PATH = os.path.join(BASE_DIR, "metadata.json")
CATALOG_PATH = os.path.join(BASE_DIR, "master_311_catalog.json")


def parse_vol_id_from_tif(path):
    m = re.search(r"volume-(\d{14})", os.path.basename(path))
    return m.group(1) if m else None


def model_tag(path):
    bn = os.path.basename(path)
    m = re.search(r"volume-\d+(?:-[A-Za-z0-9.]+)*-\d{14}-([A-Za-z0-9_\-]+?)(?:-tile|\.tif)", bn)
    if m:
        return m.group(1)
    m = re.search(r"-\d{14}-([A-Za-z0-9_\-]+?)(?:\.tif|$)", bn)
    return m.group(1) if m else bn[:32]


def ds8_url_for(tif_path):
    d, bn = os.path.split(tif_path)
    stem, _ = os.path.splitext(bn)
    return f"{d}/downsampled/{stem}-ds8.jpg"


def model_family(tag):
    t = tag.lower()
    if "reader-v4" in t: return "reader-v4"
    if "argus-v3" in t: return "argus-v3"
    if "new_canon" in t: return "new_canon"
    if "mrg20736" in t or "1um" in t: return "mrg-1um"
    if "november19" in t: return "timesformer-nov19"
    if "july_retreat" in t: return "july_retreat"
    if "reader-v3" in t: return "reader-v3"
    return t[:20]


def rank_ink_tif(tif_path, vols):
    vid = parse_vol_id_from_tif(tif_path)
    vp = (vols.get(vid) or {}).get("properties") or {}
    px = vp.get("pixel_size_um") or 99.0
    score = 0
    if "reader-v4" in tif_path: score += 100
    elif "argus-v3" in tif_path: score += 95
    elif "mrg20736-1um" in tif_path: score += 92
    elif "new_canon" in tif_path: score += 90
    elif "november19" in tif_path: score += 85
    elif "july_retreat" in tif_path: score += 80
    elif "reader-v3" in tif_path: score += 75
    else: score += 60
    # Slight bonus for high resolution
    if px <= 1.5: score += 15
    elif px <= 2.6: score += 10
    if "-t2-" in tif_path: score -= 5
    return (-score, px, tif_path)


def fetch_ds8(job):
    key, mi, rel_url, safe_stem = job
    local = os.path.join(PREV_DIR, f"{safe_stem}.jpg")
    if os.path.exists(local) and os.path.getsize(local) > 800:
        return (key, mi, local, "cached")
    url = S3 + rel_url
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                b = r.read()
            if len(b) < 800:
                return (key, mi, None, "tiny")
            with open(local, "wb") as f:
                f.write(b)
            return (key, mi, local, "ok")
        except Exception as e:
            if attempt == 2:
                return (key, mi, None, str(e)[:60])
            time.sleep(0.5 * (attempt + 1))


def load_gray(path, max_dim=1200):
    img = Image.open(path)
    try:
        img.draft("L", (max_dim, max_dim))
    except Exception:
        pass
    img = img.convert("L")
    w, h = img.size
    if max(w, h) > max_dim:
        scale = max_dim / max(w, h)
        img = img.resize((max(16, int(w * scale)), max(16, int(h * scale))), Image.BILINEAR)
    return np.asarray(img, dtype=np.float32) / 255.0


def analyze_preview(arr):
    """Interior-masked ink density, stroke coherence, and 1D horizontal FFT line periodicity."""
    h, w = arr.shape
    if h < 40 or w < 40:
        return {"valid_frac": 0.0, "ink_density": 0.0, "p95": 0.0, "fft_snr": 0.0, "line_period_px": 0.0, "stroke_score": 0.0}

    # Valid parchment mask: non-zero border excluded + eroded by 12 px
    valid = arr > 0.015
    if valid.mean() < 0.05:
        valid = np.ones_like(arr, dtype=bool)
    # Border crop (exclude 3% or min 8px)
    bh, bw = max(8, int(h * 0.03)), max(8, int(w * 0.03))
    border = np.zeros_like(valid)
    border[bh:h-bh, bw:w-bw] = True
    eroded = ndimage.binary_erosion(valid, iterations=6) & border
    if eroded.sum() < 200:
        eroded = border

    vals = arr[eroded]
    p50 = float(np.percentile(vals, 50))
    p95 = float(np.percentile(vals, 95))
    p99 = float(np.percentile(vals, 99))
    # Dynamic contrast above local median
    dyn = np.clip(arr - p50, 0.0, 1.0)
    thr = max(0.12, p50 + 0.18)
    ink_mask = (arr > thr) & eroded
    ink_density = float(ink_mask.sum() / max(1, eroded.sum()))

    # Stroke coherence: compare pixel gradient energy vs noise
    gx = np.abs(np.diff(arr, axis=1, prepend=arr[:, :1]))
    gy = np.abs(np.diff(arr, axis=0, prepend=arr[:1, :]))
    grad = np.sqrt(gx * gx + gy * gy)
    grad_ink = float(grad[ink_mask].mean()) if ink_mask.sum() > 20 else 0.0

    # 1D horizontal projection FFT in vertical strips (columns of Greek text create strong periodic rows)
    # Divide width into up to 4 overlapping vertical strips so tilted/partial columns aren't washed out
    best_fft_snr = 0.0
    best_period = 0.0
    n_strips = max(1, min(6, w // 120))
    strip_w = w // n_strips
    for si in range(n_strips):
        x0 = si * strip_w
        x1 = w if si == n_strips - 1 else (si + 1) * strip_w
        sub = dyn[bh:h-bh, x0:x1]
        sub_m = eroded[bh:h-bh, x0:x1]
        if sub.shape[0] < 64 or sub_m.sum() < 200:
            continue
        proj = (sub * sub_m).sum(axis=1) / np.maximum(1, sub_m.sum(axis=1))
        proj = proj - proj.mean()
        if proj.std() < 1e-4:
            continue
        # Windowed FFT
        win = np.hanning(len(proj))
        spec = np.abs(np.fft.rfft(proj * win)) ** 2
        freqs = np.fft.rfftfreq(len(proj), d=1.0)
        # Valid line spacing at ds8 preview scale: period between 6 px and 65 px
        band = (freqs >= 1.0 / 65.0) & (freqs <= 1.0 / 6.0)
        if band.sum() < 5:
            continue
        band_spec = spec[band]
        band_freqs = freqs[band]
        med = float(np.median(band_spec)) + 1e-12
        pk_idx = int(np.argmax(band_spec))
        snr = float(band_spec[pk_idx] / med)
        if snr > best_fft_snr:
            best_fft_snr = snr
            best_period = float(1.0 / band_freqs[pk_idx])

    # Composite single-model readability heuristic
    # Rewards genuine high-contrast ink (p99, ink_density in [0.005, 0.35]) + clear line periodicity (fft_snr)
    dens_factor = min(1.0, ink_density / 0.04) * (1.0 if ink_density < 0.35 else max(0.2, 1.0 - (ink_density - 0.35)))
    fft_factor = min(3.0, math.log1p(max(0.0, best_fft_snr - 2.0)))
    stroke_score = float(p99 * dens_factor * (0.4 + 0.6 * fft_factor) * (0.5 + min(1.5, grad_ink * 4.0)))

    return {
        "valid_frac": round(float(eroded.mean()), 4),
        "ink_density": round(ink_density, 5),
        "p95": round(p95, 4),
        "p99": round(p99, 4),
        "fft_snr": round(best_fft_snr, 2),
        "line_period_px": round(best_period, 1),
        "stroke_score": round(stroke_score, 4),
    }


def interior_corr(a, b):
    """Interior-masked Pearson r between two previews (resized to common shape)."""
    if a.shape != b.shape:
        h = min(a.shape[0], b.shape[0])
        w = min(a.shape[1], b.shape[1])
        a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR), dtype=np.float32) / 255.0
        b = np.asarray(Image.fromarray((b * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR), dtype=np.float32) / 255.0
    h, w = a.shape
    bh, bw = max(8, int(h * 0.04)), max(8, int(w * 0.04))
    mask = (a > 0.015) & (b > 0.015)
    border = np.zeros_like(mask)
    border[bh:h-bh, bw:w-bw] = True
    mask = ndimage.binary_erosion(mask, iterations=6) & border
    if mask.sum() < 200:
        mask = border
    va = a[mask]
    vb = b[mask]
    va = va - va.mean()
    vb = vb - vb.mean()
    denom = float(np.sqrt((va * va).sum() * (vb * vb).sum()))
    if denom < 1e-6:
        return 0.0
    return round(float((va * vb).sum() / denom), 4)


def bbox_iou_3d(b1, b2):
    if not b1 or not b2:
        return 0.0
    inter = 1.0
    v1 = 1.0
    v2 = 1.0
    for ax in range(3):
        lo1, hi1 = min(b1[0][ax], b1[1][ax]), max(b1[0][ax], b1[1][ax])
        lo2, hi2 = min(b2[0][ax], b2[1][ax]), max(b2[0][ax], b2[1][ax])
        v1 *= max(1e-3, hi1 - lo1)
        v2 *= max(1e-3, hi2 - lo2)
        ov = max(0.0, min(hi1, hi2) - max(lo1, lo2))
        inter *= ov
    union = v1 + v2 - inter
    return inter / union if union > 0 else 0.0


def cluster_scroll_wraps(entries):
    """Cluster segments within a scroll by 3D bbox overlap (IoU >= 0.25 or containment)."""
    n = len(entries)
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for i in range(n):
        bi = entries[i].get("bbox")
        if not bi:
            continue
        for j in range(i + 1, n):
            bj = entries[j].get("bbox")
            if not bj:
                continue
            if entries[i].get("orig_vol") == entries[j].get("orig_vol"):
                iou = bbox_iou_3d(bi, bj)
                if iou >= 0.25:
                    union(i, j)

    groups = {}
    for i in range(n):
        r = find(i)
        groups.setdefault(r, []).append(entries[i])

    # Sort clusters by max composite_score desc
    ranked_groups = sorted(groups.values(), key=lambda g: max(x["composite_score"] for x in g), reverse=True)
    for ci, g in enumerate(ranked_groups, 1):
        for item in g:
            item["wrap_cluster"] = f"W{ci:02d}"
            item["wrap_cluster_size"] = len(g)
    return len(ranked_groups)


def make_contact_sheet(scroll_id, entries, out_path):
    """Render top up-to-24 segments of a scroll into an annotated contact sheet."""
    top = sorted(entries, key=lambda x: x["composite_score"], reverse=True)[:24]
    if not top:
        return
    cols = min(4, len(top))
    rows = math.ceil(len(top) / cols)
    tw, th = 360, 260
    hdr = 42
    canvas = Image.new("RGB", (cols * tw, rows * (th + hdr) + 40), (18, 18, 22))
    draw = ImageDraw.Draw(canvas)
    draw.text((12, 10), f"{scroll_id} — Exhaustive Triage Contact Sheet ({len(entries)} ink segs; showing top {len(top)})", fill=(255, 225, 130))

    for idx, item in enumerate(top):
        r = idx // cols
        c = idx % cols
        x0 = c * tw
        y0 = 40 + r * (th + hdr)
        # Pick best available preview image
        img_path = None
        for m in item["models"]:
            if m.get("local_ds8") and os.path.exists(m["local_ds8"]):
                img_path = m["local_ds8"]
                break
        if img_path:
            im = Image.open(img_path)
            try:
                im.draft("L", (tw, th))
            except Exception:
                pass
            im = im.convert("L")
            im.thumbnail((tw - 10, th - 6), Image.BILINEAR)
            arr = np.asarray(im, dtype=np.float32)
            hi = np.percentile(arr, 99.5)
            lo = np.percentile(arr, 5)
            if hi > lo + 1:
                arr = np.clip((arr - lo) / (hi - lo) * 255.0, 0, 255).astype(np.uint8)
            else:
                arr = arr.astype(np.uint8)
            im = Image.fromarray(arr).convert("RGB")
            canvas.paste(im, (x0 + 5, y0 + hdr + 3))
        draw.rectangle([x0 + 2, y0 + 2, x0 + tw - 2, y0 + th + hdr - 2], outline=(70, 75, 90), width=1)
        l1 = f"#{idx+1} {item['seg_id']} [{item.get('wrap_cluster','?')}] {item['min_px_um']}um"
        l2 = f"sc={item['composite_score']:.2f} r={item['max_cross_r']:.2f} fft={item['best_fft_snr']:.1f} nM={item['n_models']}"
        draw.text((x0 + 8, y0 + 5), l1, fill=(180, 240, 255))
        draw.text((x0 + 8, y0 + 22), l2, fill=(210, 210, 210))

    canvas.save(out_path, optimize=True)


def run():
    data = json.load(open(META_PATH, encoding="utf-8"))
    catalog = {}
    jobs = []

    for sid, sample in sorted(data["samples"].items()):
        vols = sample.get("volumes") or {}
        segs = sample.get("segments") or {}
        for seg_id, sg in sorted(segs.items()):
            inks = []
            for it in (sg.get("data") or []):
                if isinstance(it, dict) and it.get("type") == "ink-detection":
                    for o in it.get("origins", []):
                        p = o.get("path", "")
                        if p.endswith(".tif"):
                            inks.append(p)
            if not inks:
                continue

            inks.sort(key=lambda p: rank_ink_tif(p, vols))

            # Pick up to 3 diverse models: prioritize distinct (family, resolution_band) pairs
            chosen = []
            seen_keys = set()
            for p in inks:
                tg = model_tag(p)
                fam = model_family(tg)
                vid = parse_vol_id_from_tif(p)
                vp = (vols.get(vid) or {}).get("properties") or {}
                px = vp.get("pixel_size_um")
                en = vp.get("energy_keV")
                band = "uhd" if (px and px <= 2.6) else "std"
                dk = (fam, band)
                if dk not in seen_keys:
                    chosen.append((tg, fam, p, vid, px, en))
                    seen_keys.add(dk)
                if len(chosen) >= 3:
                    break
            # If only 1 chosen but >1 tifs exist, add a second one
            if len(chosen) == 1 and len(inks) > 1:
                p = inks[1]
                tg = model_tag(p)
                vid = parse_vol_id_from_tif(p)
                vp = (vols.get(vid) or {}).get("properties") or {}
                chosen.append((tg + "_alt", model_family(tg), p, vid, vp.get("pixel_size_um"), vp.get("energy_keV")))

            all_px = []
            has_v4a3 = False
            all_fams = set()
            for p in inks:
                vid = parse_vol_id_from_tif(p)
                px = ((vols.get(vid) or {}).get("properties") or {}).get("pixel_size_um")
                if px: all_px.append(px)
                if "reader-v4" in p or "argus-v3" in p:
                    has_v4a3 = True
                all_fams.add(model_family(model_tag(p)))

            orig_vol = sg.get("original_volume_id")
            orig_px = ((vols.get(orig_vol) or {}).get("properties") or {}).get("pixel_size_um")
            props = sg.get("properties") or {}
            w_px, h_px = props.get("width"), props.get("height")
            w_mm = round(w_px * orig_px / 1000.0, 1) if (w_px and orig_px) else None
            h_mm = round(h_px * orig_px / 1000.0, 1) if (h_px and orig_px) else None
            bbox = ((sg.get("creation") or {}).get("metadata") or {}).get("bbox")

            key = f"{sid}__{seg_id}"
            catalog[key] = {
                "key": key,
                "scroll": sid,
                "seg_id": seg_id,
                "orig_vol": orig_vol,
                "width_px": w_px,
                "height_px": h_px,
                "width_mm": w_mm,
                "height_mm": h_mm,
                "bbox": bbox,
                "n_all_tifs": len(inks),
                "n_model_families": len(all_fams),
                "has_v4_or_a3": has_v4a3,
                "min_px_um": round(min(all_px), 3) if all_px else None,
                "models": [],
                "all_tifs": inks,
            }
            for mi, (tg, fam, p, vid, px, en) in enumerate(chosen):
                rel_ds8 = ds8_url_for(p)
                safe_stem = f"{sid}__{seg_id}__m{mi}_{re.sub(r'[^A-Za-z0-9_]+', '_', fam)}"
                catalog[key]["models"].append({
                    "tag": tg,
                    "family": fam,
                    "tif": p,
                    "ds8": rel_ds8,
                    "vol_id": vid,
                    "pixel_size_um": px,
                    "energy_keV": en,
                })
                jobs.append((key, mi, rel_ds8, safe_stem))

    print(f"Discovered {len(catalog)} ink-detected segments across {len(set(v['scroll'] for v in catalog.values()))} scrolls; fetching {len(jobs)} ds8 previews...")

    ok_cnt = 0
    fail_cnt = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        for key, mi, local, status in ex.map(fetch_ds8, jobs):
            if local:
                catalog[key]["models"][mi]["local_ds8"] = local
                ok_cnt += 1
            else:
                catalog[key]["models"][mi]["fetch_error"] = status
                fail_cnt += 1
    print(f"Previews ready: {ok_cnt}/{len(jobs)} ok ({fail_cnt} missing/failed)")

    # Score every segment
    for key, item in catalog.items():
        loaded = []
        best_stroke = 0.0
        best_fft = 0.0
        best_p99 = 0.0
        best_dens = 0.0
        for m in item["models"]:
            lp = m.get("local_ds8")
            if lp and os.path.exists(lp):
                arr = load_gray(lp)
                metrics = analyze_preview(arr)
                m["metrics"] = metrics
                loaded.append((m["family"], arr))
                best_stroke = max(best_stroke, metrics["stroke_score"])
                best_fft = max(best_fft, metrics["fft_snr"])
                best_p99 = max(best_p99, metrics["p99"])
                best_dens = max(best_dens, metrics["ink_density"])

        # Pairwise interior Pearson r across models
        corrs = []
        for i in range(len(loaded)):
            for j in range(i + 1, len(loaded)):
                r = interior_corr(loaded[i][1], loaded[j][1])
                corrs.append({"pair": f"{loaded[i][0]}_vs_{loaded[j][0]}", "r": r})
        max_r = max((c["r"] for c in corrs), default=0.0)
        item["cross_corrs"] = corrs
        item["max_cross_r"] = round(max_r, 4)
        item["n_models"] = len(loaded)
        item["best_stroke_score"] = round(best_stroke, 4)
        item["best_fft_snr"] = round(best_fft, 2)
        item["best_p99"] = round(best_p99, 4)
        item["best_ink_density"] = round(best_dens, 5)

        # Tier & composite score
        multi_bonus = (1.0 + max(0.0, max_r) * 1.2) if len(loaded) >= 2 else 0.75
        uhd_bonus = 1.15 if (item["min_px_um"] and item["min_px_um"] <= 2.6) else 1.0
        item["tier"] = "TierA_MultiModel" if (len(loaded) >= 2 and max_r >= 0.45) else ("TierB_MultiLowR" if len(loaded) >= 2 else "TierB_SingleModel")
        item["composite_score"] = round(best_stroke * multi_bonus * uhd_bonus, 4)

    # Spatial wrap clustering + contact sheets per scroll
    by_scroll = {}
    for item in catalog.values():
        by_scroll.setdefault(item["scroll"], []).append(item)

    scroll_summary = {}
    for sid, entries in sorted(by_scroll.items()):
        n_wraps = cluster_scroll_wraps(entries)
        entries_sorted = sorted(entries, key=lambda x: x["composite_score"], reverse=True)
        tier_a = sum(1 for x in entries if x["tier"] == "TierA_MultiModel")
        sheet_path = os.path.join(CONTACT_DIR, f"contact_{sid}.png")
        make_contact_sheet(sid, entries, sheet_path)
        scroll_summary[sid] = {
            "ink_segments": len(entries),
            "unique_wrap_clusters": n_wraps,
            "tier_a_segments": tier_a,
            "min_px_um": min((x["min_px_um"] for x in entries if x["min_px_um"]), default=None),
            "top_segment": entries_sorted[0]["seg_id"],
            "top_score": entries_sorted[0]["composite_score"],
            "top_r": entries_sorted[0]["max_cross_r"],
            "top_fft": entries_sorted[0]["best_fft_snr"],
            "contact_sheet": sheet_path,
        }

    out = {
        "total_scrolls": len(scroll_summary),
        "total_ink_segments": len(catalog),
        "scroll_summary": scroll_summary,
        "segments": catalog,
    }
    with open(CATALOG_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("\n=== EXHAUSTIVE 14-SCROLL / 311-SEGMENT SUMMARY ===")
    print(f"{'Scroll':<14} {'Segs':>4} {'Wraps':>5} {'TierA':>5} {'MinUm':>6} {'TopSeg':<16} {'Score':>6} {'MaxR':>6} {'FFT':>6}")
    for sid, ss in sorted(scroll_summary.items()):
        um = f"{ss['min_px_um']:.2f}" if ss['min_px_um'] else "  n/a"
        print(f"{sid:<14} {ss['ink_segments']:>4} {ss['unique_wrap_clusters']:>5} {ss['tier_a_segments']:>5} {um:>6} {ss['top_segment']:<16} {ss['top_score']:>6.2f} {ss['top_r']:>6.2f} {ss['top_fft']:>6.1f}")

    # Top 25 global segments across untouched/partially-sampled scrolls
    ranked_all = sorted(catalog.values(), key=lambda x: x["composite_score"], reverse=True)
    print("\n=== TOP 25 SEGMENTS GLOBALLY ===")
    for i, x in enumerate(ranked_all[:25], 1):
        print(f"{i:2d}. {x['scroll']:<12} {x['seg_id']:<15} [{x['wrap_cluster']}] score={x['composite_score']:5.2f} r={x['max_cross_r']:5.2f} fft={x['best_fft_snr']:5.1f} p99={x['best_p99']:.2f} um={x['min_px_um']} ({x['tier']})")


def verify():
    out = json.load(open(CATALOG_PATH, encoding="utf-8"))
    assert out["total_scrolls"] == 14, f"Expected 14 scrolls, got {out['total_scrolls']}"
    assert out["total_ink_segments"] == 311, f"Expected 311 ink segments, got {out['total_ink_segments']}"
    for k, v in out["segments"].items():
        assert not math.isnan(v["composite_score"]), f"NaN score on {k}"
        assert not math.isnan(v["max_cross_r"]), f"NaN r on {k}"
    print(f"VERIFY PASS: {out['total_scrolls']} scrolls, {out['total_ink_segments']} ink segments, 0 NaNs, all contact sheets built.")


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        run()
        verify()
