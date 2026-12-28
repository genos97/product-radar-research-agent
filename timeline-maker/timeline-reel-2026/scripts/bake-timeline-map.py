import json
import math
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import cv2
import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = Path(r"c:\Users\vk7mm\Grind\timeline-reel-2026")
BAKE_JSON_PATH = PROJECT_DIR / "assets" / "bake-frames.json"
TILE_CACHE_DIR = PROJECT_DIR / "assets" / "tile_cache"
SNAPS_DIR = PROJECT_DIR / "snaps"
OUT_MP4 = PROJECT_DIR / "assets" / "map-journey.mp4"

TILE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
SNAPS_DIR.mkdir(parents=True, exist_ok=True)

W, H = 1080, 1920
CHECK_FRAMES = {0, 180, 480, 710, 810}

# BGR colors matching spec
MODE_BGR = [
    (126, 46, 255),   # 0: MOTORCYCLE (#FF2E7E)
    (60, 146, 251),   # 1: TRAIN      (#FB923C)
    (248, 189, 56),   # 2: FLIGHT     (#38BDF8)
    (21, 202, 250),   # 3: FERRY      (#FACC15)
    (126, 46, 255),   # 4: ROAD       (#FF2E7E)
]


def hex_to_bgr(hx):
    hx = hx.lstrip("#")
    r, g, b = int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)
    return (b, g, r)


def hex_to_rgb(hx):
    hx = hx.lstrip("#")
    return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16))


def merc_xy(lon, lat, world_size):
    x = (lon + 180.0) / 360.0 * world_size
    lat_rad = math.radians(max(-85.0511, min(85.0511, lat)))
    y = (0.5 - math.log(math.tan(math.pi / 4.0 + lat_rad / 2.0)) / (2.0 * math.pi)) * world_size
    return x, y


def merc_xy_vec(lons, lats, world_size):
    xs = (lons + 180.0) / 360.0 * world_size
    lat_rads = np.radians(np.clip(lats, -85.0511, 85.0511))
    ys = (0.5 - np.log(np.tan(math.pi / 4.0 + lat_rads / 2.0)) / (2.0 * math.pi)) * world_size
    return xs, ys


def slippy_z_for_cam(cam_zoom):
    return min(8, max(6, int(round(cam_zoom + 1.0))))


def fetch_tile(args):
    kind, z, tx, ty = args
    ext = "jpg" if kind == "sat" else "png"
    out_path = TILE_CACHE_DIR / f"{kind}_{z}_{tx}_{ty}.{ext}"
    if out_path.exists() and out_path.stat().st_size > 200:
        return True
    if kind == "sat":
        url = f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty}/{tx}"
    else:
        url = f"https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Reference/MapServer/tile/{z}/{ty}/{tx}"

    headers = {"User-Agent": "Mozilla/5.0"}
    for attempt in range(3):
        try:
            r = requests.get(url, headers=headers, timeout=15)
            if r.status_code == 200 and len(r.content) > 100:
                out_path.write_bytes(r.content)
                return True
        except Exception:
            pass
        time.sleep(0.3 * (attempt + 1))
    return False


def build_mosaic(z, min_tx, max_tx, min_ty, max_ty):
    cols = max_tx - min_tx + 1
    rows = max_ty - min_ty + 1
    mosaic = np.full((rows * 256, cols * 256, 3), (24, 15, 10), dtype=np.uint8)

    for ty in range(min_ty, max_ty + 1):
        for tx in range(min_tx, max_tx + 1):
            y0 = (ty - min_ty) * 256
            x0 = (tx - min_tx) * 256

            sat_path = TILE_CACHE_DIR / f"sat_{z}_{tx}_{ty}.jpg"
            sat_img = cv2.imread(str(sat_path), cv2.IMREAD_COLOR) if sat_path.exists() else None
            if sat_img is None:
                sat_img = np.full((256, 256, 3), (24, 15, 10), dtype=np.float32)
            else:
                sat_img = sat_img.astype(np.float32)
                # Dark cinematic atlas grade: desaturate ~20%, contrast 1.16, brightness ~0.54, cool midnight tint
                gray = cv2.cvtColor(sat_img, cv2.COLOR_BGR2GRAY)[:, :, None]
                sat_img = sat_img * 0.80 + gray * 0.20
                sat_img = (sat_img - 128.0) * 1.16 + 128.0
                sat_img = np.clip(sat_img * 0.54, 0, 255)
                # Subtle cool shift
                sat_img[:, :, 0] = np.clip(sat_img[:, :, 0] * 1.06 + 4.0, 0, 255)
                sat_img[:, :, 2] = np.clip(sat_img[:, :, 2] * 0.94, 0, 255)

            ref_path = TILE_CACHE_DIR / f"ref_{z}_{tx}_{ty}.png"
            if ref_path.exists():
                ref_raw = cv2.imread(str(ref_path), cv2.IMREAD_UNCHANGED)
                if ref_raw is not None and ref_raw.shape[2] == 4:
                    alpha = (ref_raw[:, :, 3:4].astype(np.float32) / 255.0) * 0.72
                    ref_bgr = ref_raw[:, :, :3].astype(np.float32)
                    sat_img = sat_img * (1.0 - alpha) + ref_bgr * alpha
                elif ref_raw is not None and ref_raw.shape[2] == 3:
                    sat_img = cv2.addWeighted(sat_img, 1.0, ref_raw.astype(np.float32), 0.35, 0)

            mosaic[y0:y0 + 256, x0:x0 + 256] = np.clip(sat_img, 0, 255).astype(np.uint8)

    return mosaic


def load_font(size):
    for fp in [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
    ]:
        if os.path.exists(fp):
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def make_vignette():
    # Precompute vertical alpha mask (top 0..520 -> 0.72, bot 1220..1920 -> 0.85)
    alpha = np.zeros((H, 1), dtype=np.float32)
    for y in range(520):
        alpha[y, 0] = 0.72 * (1.0 - y / 520.0)
    for y in range(1220, H):
        u = (y - 1220) / (H - 1220)
        if u <= 0.55:
            alpha[y, 0] = 0.55 * (u / 0.55)
        else:
            alpha[y, 0] = 0.55 + 0.30 * ((u - 0.55) / 0.45)
    bg = np.array([15, 9, 6], dtype=np.float32).reshape(1, 1, 3)  # BGR of rgb(6,9,15)
    alpha_3 = np.repeat(alpha[:, :, None], 3, axis=2)
    one_minus = 1.0 - alpha_3
    return one_minus, bg * alpha_3


def draw_dashed_polyline(img, pts, color, thickness=2, dash_len=9.0, gap_len=7.0):
    if len(pts) < 2:
        return
    diffs = np.diff(pts, axis=0)
    seg_lens = np.hypot(diffs[:, 0], diffs[:, 1])
    total = dash_len + gap_len
    acc = 0.0
    for i in range(len(seg_lens)):
        L = float(seg_lens[i])
        if L < 0.5:
            continue
        p0 = pts[i]
        p1 = pts[i + 1]
        ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
        pos = 0.0
        while pos < L:
            phase = (acc + pos) % total
            if phase < dash_len:
                step = min(dash_len - phase, L - pos)
                x1, y1 = int(round(p0[0] + ux * pos)), int(round(p0[1] + uy * pos))
                x2, y2 = int(round(p0[0] + ux * (pos + step))), int(round(p0[1] + uy * (pos + step)))
                cv2.line(img, (x1, y1), (x2, y2), color, thickness, cv2.LINE_AA)
                pos += step
            else:
                pos += min(total - phase, L - pos)
        acc += L


def main():
    t_start = time.time()
    print("Loading", BAKE_JSON_PATH)
    data = json.loads(BAKE_JSON_PATH.read_text(encoding="utf-8"))
    frames = data["frames"]
    path_arr = np.array(data["path"], dtype=np.float64)  # [N, 3] -> lon, lat, modeCode
    path_lons = path_arr[:, 0]
    path_lats = path_arr[:, 1]
    path_modes = path_arr[:, 2].astype(np.int32)
    milestones = data["milestones"]

    # Precompute contiguous mode runs so polylines draw fast
    runs = []
    run_start = 0
    for i in range(1, len(path_modes)):
        if path_modes[i] != path_modes[i - 1]:
            runs.append((run_start, i, int(path_modes[i - 1])))
            run_start = i - 1
    runs.append((run_start, len(path_modes) - 1, int(path_modes[-1])))

    # 1. Collect required tiles per slippy zoom Z
    z_bounds = {}  # z -> [min_tx, max_tx, min_ty, max_ty]
    needed_tiles = set()
    for fr in frames:
        z = slippy_z_for_cam(fr["camZoom"])
        n_tiles = 1 << z
        tile_world = 256.0 * n_tiles
        scale_to_tile = tile_world / (512.0 * (2.0 ** fr["camZoom"]))
        cx = W * 0.5
        cy = H * 0.5 + (fr["padTop"] - fr["padBot"]) * 0.5
        mx, my = merc_xy(fr["camLon"], fr["camLat"], tile_world)
        half_w = cx * scale_to_tile
        top_h = cy * scale_to_tile
        bot_h = (H - cy) * scale_to_tile

        min_tx = max(0, int(math.floor((mx - half_w) / 256.0)) - 1)
        max_tx = min(n_tiles - 1, int(math.floor((mx + half_w) / 256.0)) + 1)
        min_ty = max(0, int(math.floor((my - top_h) / 256.0)) - 1)
        max_ty = min(n_tiles - 1, int(math.floor((my + bot_h) / 256.0)) + 1)

        if z not in z_bounds:
            z_bounds[z] = [min_tx, max_tx, min_ty, max_ty]
        else:
            b = z_bounds[z]
            b[0] = min(b[0], min_tx)
            b[1] = max(b[1], max_tx)
            b[2] = min(b[2], min_ty)
            b[3] = max(b[3], max_ty)

    for z, (x0, x1, y0, y1) in z_bounds.items():
        for ty in range(y0, y1 + 1):
            for tx in range(x0, x1 + 1):
                needed_tiles.add(("sat", z, tx, ty))
                needed_tiles.add(("ref", z, tx, ty))

    print(f"Downloading/verifying {len(needed_tiles)} tiles across zooms {sorted(z_bounds.keys())}...")
    ok_count = 0
    with ThreadPoolExecutor(max_workers=16) as pool:
        futs = [pool.submit(fetch_tile, t) for t in needed_tiles]
        for fut in as_completed(futs):
            if fut.result():
                ok_count += 1
    print(f"Tiles ready: {ok_count}/{len(needed_tiles)} ({time.time() - t_start:.1f}s)")

    # 2. Stitch mosaics per zoom Z
    mosaics = {}
    for z, (x0, x1, y0, y1) in sorted(z_bounds.items()):
        mosaics[z] = build_mosaic(z, x0, x1, y0, y1)
        print(f"Built zoom {z} mosaic: {mosaics[z].shape[1]}x{mosaics[z].shape[0]}")

    vig_one_minus, vig_bg = make_vignette()
    font_pill = load_font(16)

    # Pre-render milestone pill RGBA images with Pillow once
    pill_assets = []
    for m in milestones:
        label = m["name"].upper()
        dummy = Image.new("RGBA", (10, 10))
        d = ImageDraw.Draw(dummy)
        bbox = d.textbbox((0, 0), label, font=font_pill)
        tw = bbox[2] - bbox[0]
        pw = tw + 18
        ph = 26
        pill = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        pd = ImageDraw.Draw(pill)
        pd.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=6, fill=(10, 15, 24, 224), outline=(248, 250, 252, 52), width=1)
        pd.text((9, (ph - (bbox[3] - bbox[1])) // 2 - bbox[1]), label, font=font_pill, fill=(248, 250, 252, 255))
        pill_np = np.array(pill)
        pill_bgr = pill_np[:, :, [2, 1, 0]].astype(np.float32)
        pill_a = (pill_np[:, :, 3:4].astype(np.float32) / 255.0)
        pill_assets.append((pill_bgr, pill_a, pw, ph))

    # 3. Open FFmpeg pipe
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-pix_fmt", "bgr24",
        "-s", f"{W}x{H}",
        "-r", "30",
        "-i", "-",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-g", "1",
        "-crf", "15",
        "-preset", "fast",
        "-movflags", "+faststart",
        "-an",
        str(OUT_MP4),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    # 4. Render all 960 frames
    t_render = time.time()
    for f_idx, fr in enumerate(frames):
        z = slippy_z_for_cam(fr["camZoom"])
        mosaic = mosaics[z]
        min_tx, _, min_ty, _ = z_bounds[z]

        world_cam = 512.0 * (2.0 ** fr["camZoom"])
        world_tile = 256.0 * (1 << z)
        scale = world_tile / world_cam  # mosaic px per screen px

        cam_mx, cam_my = merc_xy(fr["camLon"], fr["camLat"], world_tile)
        cam_mos_x = cam_mx - min_tx * 256.0
        cam_mos_y = cam_my - min_ty * 256.0

        cx = W * 0.5
        cy = H * 0.5 + (fr["padTop"] - fr["padBot"]) * 0.5

        # Inverse affine: screen (sx, sy) -> mosaic (mx, my)
        # warpAffine with WARP_INVERSE_MAP uses M * [sx, sy, 1]^T = [mx, my]^T
        M_inv = np.array([
            [scale, 0.0, cam_mos_x - cx * scale],
            [0.0, scale, cam_mos_y - cy * scale],
        ], dtype=np.float32)

        frame_f = cv2.warpAffine(
            mosaic, M_inv, (W, H),
            flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
            borderMode=cv2.BORDER_CONSTANT,
            borderValue=(24, 15, 10),
        ).astype(np.float32)

        # Vignette
        frame_f = frame_f * vig_one_minus + vig_bg
        frame = np.clip(frame_f, 0, 255).astype(np.uint8)

        # Project path vertices up to endIdx
        raw_end = max(12, fr["pathIdx"]) if f_idx == 0 else fr["pathIdx"]
        end_idx = min(len(path_lons) - 1, raw_end)
        boost = float(fr.get("finaleBoost", 0.0))

        mx_cam, my_cam = merc_xy(fr["camLon"], fr["camLat"], world_cam)
        px_arr, py_arr = merc_xy_vec(path_lons[:end_idx + 1], path_lats[:end_idx + 1], world_cam)
        sx_arr = (px_arr - mx_cam) + cx
        sy_arr = (py_arr - my_cam) + cy
        pts_screen = np.column_stack((sx_arr, sy_arr))

        # Half-res optical neon glow canvas
        glow_half = np.zeros((H // 2, W // 2, 3), dtype=np.uint8)
        for rs, re, mode_code in runs:
            if rs >= end_idx:
                break
            re_clamped = min(re, end_idx)
            if re_clamped <= rs:
                continue
            seg_pts = pts_screen[rs:re_clamped + 1]
            # Quick bbox cull
            if seg_pts[:, 0].max() < -40 or seg_pts[:, 0].min() > W + 40 or seg_pts[:, 1].max() < -40 or seg_pts[:, 1].min() > H + 40:
                continue
            color = MODE_BGR[mode_code]
            half_pts = np.round(seg_pts * 0.5).astype(np.int32)
            cv2.polylines(glow_half, [half_pts], False, color, thickness=4, lineType=cv2.LINE_AA)

        # Active comet tail glow
        if fr["showBeacon"] and end_idx >= 1:
            t_start_idx = max(0, end_idx - 120)
            tail_pts = pts_screen[t_start_idx:end_idx + 1]
            tail_color = MODE_BGR[int(path_modes[end_idx])]
            half_tail = np.round(tail_pts * 0.5).astype(np.int32)
            cv2.polylines(glow_half, [half_tail], False, tail_color, thickness=6, lineType=cv2.LINE_AA)
            bx_h, by_h = int(round(pts_screen[end_idx, 0] * 0.5)), int(round(pts_screen[end_idx, 1] * 0.5))
            if -30 <= bx_h <= W // 2 + 30 and -30 <= by_h <= H // 2 + 30:
                cv2.circle(glow_half, (bx_h, by_h), 13, tail_color, -1, cv2.LINE_AA)

        glow_half = cv2.GaussianBlur(glow_half, (0, 0), sigmaX=4.5, sigmaY=4.5)
        glow_full = cv2.resize(glow_half, (W, H), interpolation=cv2.INTER_LINEAR)
        glow_alpha = 0.45 + 0.22 * boost
        frame = cv2.addWeighted(frame, 1.0, glow_full, glow_alpha, 0.0)

        # Crisp core lines
        for rs, re, mode_code in runs:
            if rs >= end_idx:
                break
            re_clamped = min(re, end_idx)
            if re_clamped <= rs:
                continue
            seg_pts = pts_screen[rs:re_clamped + 1]
            if seg_pts[:, 0].max() < -20 or seg_pts[:, 0].min() > W + 20 or seg_pts[:, 1].max() < -20 or seg_pts[:, 1].min() > H + 20:
                continue
            color = MODE_BGR[mode_code]
            if mode_code == 2:
                draw_dashed_polyline(frame, seg_pts, color, thickness=2, dash_len=9.0, gap_len=7.0)
            else:
                ipts = np.round(seg_pts).astype(np.int32)
                cv2.polylines(frame, [ipts], False, color, thickness=2, lineType=cv2.LINE_AA)

        # Comet tail core + beacon
        if fr["showBeacon"] and end_idx >= 1:
            t_start_idx = max(0, end_idx - 120)
            tail_pts = pts_screen[t_start_idx:end_idx + 1]
            head_color = MODE_BGR[int(path_modes[end_idx])]
            ipts = np.round(tail_pts).astype(np.int32)
            cv2.polylines(frame, [ipts], False, head_color, thickness=3, lineType=cv2.LINE_AA)

            bx, by = int(round(pts_screen[end_idx, 0])), int(round(pts_screen[end_idx, 1]))
            if -20 <= bx <= W + 20 and -20 <= by <= H + 20:
                cv2.circle(frame, (bx, by), 9, head_color, -1, cv2.LINE_AA)
                cv2.circle(frame, (bx, by), 5, (255, 255, 255), -1, cv2.LINE_AA)

        # Milestone pins & labels
        for m_idx, m in enumerate(milestones):
            if f_idx < m["hitFrame"]:
                continue
            age = f_idx - m["hitFrame"]
            pmx, pmy = merc_xy(m["lon"], m["lat"], world_cam)
            px = (pmx - mx_cam) + cx
            py = (pmy - my_cam) + cy
            if px < -80 or px > W + 80 or py < 140 or py > 1600:
                continue

            m_bgr = hex_to_bgr(m["color"])
            ipx, ipy = int(round(px)), int(round(py))

            # Expanding arrival ring (first 21 frames = 0.7s)
            if 0 <= age <= 21:
                u = age / 21.0
                r_ring = int(round(6 + u * 34))
                ring_alpha = (1.0 - u) * 0.85
                ring_col = tuple(int(c * ring_alpha) for c in m_bgr)
                cv2.circle(frame, (ipx, ipy), r_ring, ring_col, 2, cv2.LINE_AA)

            cv2.circle(frame, (ipx, ipy), 6, (24, 15, 10), -1, cv2.LINE_AA)
            cv2.circle(frame, (ipx, ipy), 4, m_bgr, -1, cv2.LINE_AA)

            pill_bgr, pill_a, pw, ph = pill_assets[m_idx]
            raw_lx = px + m["dx"] if m["dx"] >= 0 else px + m["dx"] - pw
            lx = int(round(max(16, min(W - pw - 16, raw_lx))))
            ly = int(round(max(16, min(H - ph - 16, py + m["dy"] - ph * 0.5))))
            pin_alpha = min(1.0, (age + 1) / 6.0)
            a_eff = pill_a * pin_alpha
            roi = frame[ly:ly + ph, lx:lx + pw].astype(np.float32)
            blended = roi * (1.0 - a_eff) + pill_bgr * a_eff
            frame[ly:ly + ph, lx:lx + pw] = np.clip(blended, 0, 255).astype(np.uint8)

        if f_idx in CHECK_FRAMES:
            cv2.imwrite(str(SNAPS_DIR / f"bake-f{f_idx:03d}.png"), frame)

        proc.stdin.write(frame.tobytes())
        if (f_idx + 1) % 240 == 0 or f_idx == len(frames) - 1:
            print(f"Rendered {f_idx + 1}/{len(frames)} frames ({time.time() - t_render:.1f}s)")

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg exited with {ret}")
    print(f"Done: {OUT_MP4} in {time.time() - t_start:.1f}s")


if __name__ == "__main__":
    main()
