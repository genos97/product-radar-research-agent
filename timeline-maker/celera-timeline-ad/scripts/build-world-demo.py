import json
import math
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path

import cv2
import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = Path(r"c:\Users\vk7mm\Grind\celera-timeline-ad")
OUT_JSON = PROJECT_DIR / "assets" / "demo-world-traveler-Timeline.json"
OUT_STATS = PROJECT_DIR / "assets" / "world-stats.json"
TILE_CACHE_DIR = PROJECT_DIR / "assets" / "world_tile_cache"
SNAPS_DIR = PROJECT_DIR / "snaps_bake"
OUT_MP4 = PROJECT_DIR / "assets" / "video" / "ad-master-map.mp4"

TILE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
SNAPS_DIR.mkdir(parents=True, exist_ok=True)
OUT_MP4.parent.mkdir(parents=True, exist_ok=True)

W, H = 1080, 1920
FPS = 30
TOTAL_FRAMES = 870   # 29.0s
ZOOMOUT_START = 642  # 21.4s
ZOOMOUT_END = 696    # 23.2s
DWELL_FRAMES = 8     # snappy 0.27s micro-dwell at key stops
CHECK_FRAMES = {45, 130, 520, 615, 740}

# BGR colors: ROAD=#FF2E7E, TRAIN=#FB923C, FLIGHT=#38BDF8, FERRY=#FACC15
MODE_BGR = [
    (126, 46, 255),   # 0: ROAD
    (60, 146, 251),   # 1: TRAIN
    (248, 189, 56),   # 2: FLIGHT
    (21, 202, 250),   # 3: FERRY / SHIP
]

MODE_CODE = {
    "IN_PASSENGER_VEHICLE": 0,
    "IN_TRAIN": 1,
    "FLYING": 2,
    "IN_FERRY": 3,
}

STOP_META = {
    "LONDON":       ("UK", "TRAIN"),
    "PARIS":        ("FRANCE", "TRAIN"),
    "ZURICH":       ("SWISS ALPS", "TRAIN"),
    "MILAN":        ("ITALY", "TRAIN"),
    "VENICE":       ("ITALY", "TRAIN"),
    "ROME":         ("ITALY", "TRAIN"),
    "NAPLES":       ("ITALY", "ROAD"),
    "AMALFI":       ("AMALFI COAST", "ROAD"),
    "SANTORINI":    ("GREECE", "SHIP"),
    "ATHENS":       ("GREECE", "SHIP"),
    "BARCELONA":    ("SPAIN", "FLIGHT"),
    "MADRID":       ("SPAIN", "TRAIN"),
    "LISBON":       ("PORTUGAL", "TRAIN"),
    "NEW YORK":     ("USA", "FLIGHT"),
    "WASHINGTON DC":("USA", "TRAIN"),
    "MIAMI":        ("USA", "FLIGHT"),
    "KEY WEST":     ("FLORIDA KEYS", "ROAD"),
    "COZUMEL":      ("CARIBBEAN", "SHIP"),
    "CARTAGENA":    ("COLOMBIA", "SHIP"),
    "LIMA":         ("PERU", "FLIGHT"),
    "CUSCO":        ("ANDES", "TRAIN"),
    "MACHU PICCHU": ("PERU", "TRAIN"),
    "RIO":          ("BRAZIL", "FLIGHT"),
    "BUENOS AIRES": ("ARGENTINA", "FLIGHT"),
    "MONTEVIDEO":   ("URUGUAY", "SHIP"),
    "CAPE TOWN":    ("SOUTH AFRICA", "FLIGHT"),
    "DUBAI":        ("UAE", "FLIGHT"),
    "SINGAPORE":    ("SINGAPORE", "SHIP"),
    "TOKYO":        ("JAPAN", "FLIGHT"),
    "MT. FUJI":     ("JAPAN", "ROAD"),
    "HAKONE":       ("JAPAN", "ROAD"),
    "KYOTO":        ("JAPAN", "SHINKANSEN"),
    "OSAKA":        ("JAPAN", "SHINKANSEN"),
    "HIROSHIMA":    ("JAPAN", "SHINKANSEN"),
    "MIYAJIMA":     ("JAPAN", "SHIP"),
}

DWELL_STOPS = {
    "PARIS", "ZURICH", "ROME", "SANTORINI", "LISBON",
    "NEW YORK", "MIAMI", "COZUMEL", "CARTAGENA",
    "MACHU PICCHU", "RIO", "SINGAPORE", "TOKYO", "KYOTO",
}

MARQUEE_PINS = [
    {"name": "PARIS",        "lat": 48.8566,  "lon": 2.3522,    "dx": -14, "dy": -24, "color": "#FB923C"},
    {"name": "ROME",         "lat": 41.9028,  "lon": 12.4964,   "dx": 14,  "dy": 16,  "color": "#FACC15"},
    {"name": "NEW YORK",     "lat": 40.7128,  "lon": -74.0060,  "dx": 14,  "dy": -16, "color": "#38BDF8"},
    {"name": "MIAMI",        "lat": 25.7617,  "lon": -80.1918,  "dx": 14,  "dy": 10,  "color": "#FF2E7E"},
    {"name": "MACHU PICCHU", "lat": -13.1631, "lon": -72.5450,  "dx": 14,  "dy": 14,  "color": "#FB923C"},
    {"name": "SINGAPORE",    "lat": 1.3521,   "lon": 103.8198,  "dx": -14, "dy": 18,  "color": "#FACC15"},
    {"name": "TOKYO",        "lat": 35.6762,  "lon": 139.6503,  "dx": -14, "dy": -20, "color": "#FB923C"},
]


def hav(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2.0 * r * math.asin(math.sqrt(min(1.0, a)))


def fmt_ll(lat, lon):
    return f"{lat:.6f}°, {lon:.6f}°"


def hex_to_bgr(hx):
    hx = hx.lstrip("#")
    return (int(hx[4:6], 16), int(hx[2:4], 16), int(hx[0:2], 16))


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
    return min(5, max(2, int(round(cam_zoom + 1.0))))


def ease_in_out_cubic(x):
    if x < 0.5:
        return 4 * x * x * x
    return 1 - ((-2 * x + 2) ** 3) / 2


def ease_out_back(t):
    x = max(0.0, min(1.0, t))
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * ((x - 1.0) ** 3) + c1 * ((x - 1.0) ** 2)


def build_itinerary():
    return [
        # --- ACT 1: EUROPE (f 0..186, 0.0-6.2s) ---
        ("IN_TRAIN", [(51.5074, -0.1278, "LONDON"), (51.083, 1.15, None), (50.951, 1.858, None), (48.8566, 2.3522, "PARIS")], "2026-01-12T08:30:00+00:00", 2.5, 0.0),
        ("IN_TRAIN", [(48.8566, 2.3522, None), (47.322, 5.041, None), (47.3769, 8.5417, "ZURICH")], "2026-01-24T09:15:00+01:00", 4.1, 0.0),
        ("IN_TRAIN", [(47.3769, 8.5417, None), (46.55, 8.62, None), (45.4642, 9.1900, "MILAN"), (45.4408, 12.3155, "VENICE")], "2026-02-06T08:00:00+01:00", 5.8, 0.0),
        ("IN_TRAIN", [(45.4408, 12.3155, None), (44.4949, 11.3426, None), (43.7696, 11.2558, None), (41.9028, 12.4964, "ROME")], "2026-02-19T10:00:00+01:00", 3.8, 0.0),
        ("IN_PASSENGER_VEHICLE", [(41.9028, 12.4964, None), (40.8518, 14.2681, "NAPLES"), (40.6333, 14.6029, "AMALFI")], "2026-03-04T09:30:00+01:00", 3.5, 0.0),
        ("IN_FERRY", [(40.6333, 14.6029, None), (38.80, 16.90, None), (37.20, 20.80, None), (36.3932, 25.4615, "SANTORINI"), (37.9838, 23.7275, "ATHENS")], "2026-03-18T14:00:00+02:00", 18.0, 0.0),
        ("FLYING", [(37.9838, 23.7275, None), (41.3874, 2.1686, "BARCELONA")], "2026-04-02T11:20:00+02:00", 3.1, 2.2),
        ("IN_TRAIN", [(41.3874, 2.1686, None), (40.4168, -3.7038, "MADRID"), (38.7223, -9.1393, "LISBON")], "2026-04-16T08:45:00+02:00", 9.5, 0.0),

        # --- ACT 2: ATLANTIC & CARIBBEAN (f 186..414, 6.2-13.8s) ---
        ("FLYING", [(38.7223, -9.1393, None), (40.7128, -74.0060, "NEW YORK")], "2026-05-03T10:30:00+01:00", 7.8, 5.5),
        ("IN_TRAIN", [(40.7128, -74.0060, None), (39.9526, -75.1652, None), (38.9072, -77.0369, "WASHINGTON DC")], "2026-05-14T09:00:00-04:00", 3.0, 0.0),
        ("FLYING", [(38.9072, -77.0369, None), (25.7617, -80.1918, "MIAMI")], "2026-05-25T13:15:00-04:00", 2.7, 2.0),
        ("IN_PASSENGER_VEHICLE", [(25.7617, -80.1918, None), (24.5551, -81.7800, "KEY WEST"), (25.7617, -80.1918, None)], "2026-06-03T08:30:00-04:00", 7.2, 0.0),
        ("IN_FERRY", [(25.7617, -80.1918, None), (23.60, -84.20, None), (20.4230, -86.9223, "COZUMEL"), (16.50, -82.40, None), (10.3910, -75.4794, "CARTAGENA")], "2026-06-15T16:00:00-05:00", 42.0, 0.0),

        # --- ACT 3: SOUTH AMERICA -> SINGAPORE -> JAPAN (f 414..642, 13.8-21.4s) ---
        ("FLYING", [(10.3910, -75.4794, None), (-12.0464, -77.0428, "LIMA")], "2026-06-28T11:00:00-05:00", 3.6, -2.5),
        ("IN_TRAIN", [(-12.0464, -77.0428, None), (-13.5319, -71.9675, "CUSCO"), (-13.1631, -72.5450, "MACHU PICCHU")], "2026-07-08T07:00:00-05:00", 5.2, 0.0),
        ("FLYING", [(-13.1631, -72.5450, None), (-22.9068, -43.1729, "RIO")], "2026-07-21T12:40:00-03:00", 4.6, 3.2),
        ("FLYING", [(-22.9068, -43.1729, None), (-34.6037, -58.3816, "BUENOS AIRES")], "2026-08-05T15:10:00-03:00", 3.2, -2.0),
        ("IN_FERRY", [(-34.6037, -58.3816, None), (-34.9011, -56.1645, "MONTEVIDEO"), (-34.6037, -58.3816, None)], "2026-08-18T09:00:00-03:00", 6.0, 0.0),
        ("FLYING", [(-34.6037, -58.3816, None), (-33.9249, 18.4241, "CAPE TOWN")], "2026-09-04T20:00:00+02:00", 8.5, -5.5),
        ("FLYING", [(-33.9249, 18.4241, None), (25.2048, 55.2708, "DUBAI")], "2026-09-20T22:15:00+04:00", 9.4, 5.2),
        ("FLYING", [(25.2048, 55.2708, None), (1.3521, 103.8198, "SINGAPORE")], "2026-10-08T09:30:00+08:00", 7.3, -4.0),
        ("IN_FERRY", [(1.3521, 103.8198, None), (1.1200, 104.0500, None), (1.3521, 103.8198, None)], "2026-10-19T14:00:00+08:00", 2.5, 0.0),
        ("FLYING", [(1.3521, 103.8198, None), (35.6762, 139.6503, "TOKYO")], "2026-11-02T08:00:00+09:00", 6.8, 4.5),
        ("IN_PASSENGER_VEHICLE", [(35.6762, 139.6503, None), (35.3606, 138.7274, "MT. FUJI"), (35.2324, 139.1069, "HAKONE")], "2026-11-15T08:30:00+09:00", 3.2, 0.0),
        ("IN_FERRY", [(35.2324, 139.1069, None), (35.1950, 139.0250, None), (35.2324, 139.1069, None)], "2026-11-16T11:00:00+09:00", 1.2, 0.0),
        ("IN_TRAIN", [(35.2324, 139.1069, None), (35.1709, 136.8815, None), (35.0116, 135.7681, "KYOTO"), (34.6937, 135.5023, "OSAKA"), (34.3853, 132.4553, "HIROSHIMA")], "2026-12-01T09:00:00+09:00", 4.5, 0.0),
        ("IN_FERRY", [(34.3853, 132.4553, None), (34.2960, 132.3198, "MIYAJIMA")], "2026-12-16T10:30:00+09:00", 1.0, 0.0),
    ]


def map_act_with_dwell(start_frame, end_frame, idx_start, idx_end, dwell_events):
    total_f = end_frame - start_frame
    stops = [ev for ev in dwell_events if idx_start <= ev["pathIdx"] <= idx_end]
    stops.sort(key=lambda e: e["pathIdx"])
    dwell_f = min(DWELL_FRAMES, max(4, (total_f // max(1, len(stops) * 4)))) if stops else 0
    travel_f = max(1, total_f - dwell_f * len(stops))
    idx_span = max(1, idx_end - idx_start)

    segs = []
    cur_f = start_frame
    prev_idx = idx_start
    for ev in stops:
        leg_idx = ev["pathIdx"] - prev_idx
        leg_f = max(0, int(round((leg_idx / idx_span) * travel_f)))
        if leg_f > 0:
            segs.append((cur_f, cur_f + leg_f, False, prev_idx, ev["pathIdx"], None))
            cur_f += leg_f
        d_end = min(end_frame, cur_f + dwell_f)
        segs.append((cur_f, d_end, True, ev["pathIdx"], ev["pathIdx"], ev))
        ev["hitFrame"] = cur_f
        ev["dwellFrames"] = d_end - cur_f
        cur_f = d_end
        prev_idx = ev["pathIdx"]

    if cur_f < end_frame:
        segs.append((cur_f, end_frame, False, prev_idx, idx_end, None))

    out = {}
    for s_f, e_f, is_d, i0, i1, _ in segs:
        span = max(1, e_f - s_f)
        for f in range(s_f, e_f):
            u = (f - s_f) / span
            if is_d:
                out[f] = (i0, 0.16 * math.sin(math.pi * u))
            else:
                out[f] = (int(round(i0 + u * (i1 - i0))), 0.0)
    return out


def generate_timeline_and_bake_data():
    legs = build_itinerary()
    segments = []
    path_pts = []
    city_events = []
    mode_km = {"FLIGHT": 0.0, "TRAIN": 0.0, "SHIP": 0.0, "ROAD": 0.0}
    total_km = 0.0

    mode_to_stat = {"FLYING": "FLIGHT", "IN_TRAIN": "TRAIN", "IN_FERRY": "SHIP", "IN_PASSENGER_VEHICLE": "ROAD"}
    mode_to_color = {"FLYING": "#38BDF8", "IN_TRAIN": "#FB923C", "IN_FERRY": "#FACC15", "IN_PASSENGER_VEHICLE": "#FF2E7E"}

    for leg_idx, (mode, wps, start_iso, hours, curve_mag) in enumerate(legs):
        t0 = datetime.fromisoformat(start_iso)
        t1 = t0 + timedelta(hours=hours)
        end_iso = t1.isoformat()
        mcode = MODE_CODE[mode]

        leg_verts = []
        if mode == "FLYING" and len(wps) == 2:
            p0, p1 = wps[0], wps[1]
            dlat, dlon = p1[0] - p0[0], p1[1] - p0[1]
            norm = math.hypot(dlat, dlon) or 1.0
            perp_lat, perp_lon = -dlon / norm, dlat / norm
            for k in range(49):
                u = k / 48.0
                lat = p0[0] + u * dlat + math.sin(math.pi * u) * curve_mag * perp_lat
                lon = p0[1] + u * dlon + math.sin(math.pi * u) * curve_mag * perp_lon
                leg_verts.append((lat, lon))
        else:
            for j in range(len(wps) - 1):
                a, b = wps[j], wps[j + 1]
                dist = hav(a[0], a[1], b[0], b[1])
                n_sub = max(8, min(28, int(dist / 35.0) + 6))
                for k in range(n_sub):
                    u = k / n_sub
                    leg_verts.append((a[0] + u * (b[0] - a[0]), a[1] + u * (b[1] - a[1])))
            leg_verts.append((wps[-1][0], wps[-1][1]))

        leg_km = sum(hav(leg_verts[j][0], leg_verts[j][1], leg_verts[j + 1][0], leg_verts[j + 1][1]) for j in range(len(leg_verts) - 1))
        total_km += leg_km
        mode_km[mode_to_stat[mode]] += leg_km

        tp_items = []
        n_v = len(leg_verts)
        for k, (lat, lon) in enumerate(leg_verts):
            u = k / max(1, n_v - 1)
            dt = t0 + timedelta(seconds=u * hours * 3600.0)
            path_pts.append((lon, lat, mcode, dt))
            if k % max(1, n_v // 10) == 0 or k == n_v - 1:
                tp_items.append({"point": fmt_ll(lat, lon), "time": dt.isoformat()})

        for wp in wps:
            if wp[2]:
                best_k = min(range(n_v), key=lambda kk: hav(leg_verts[kk][0], leg_verts[kk][1], wp[0], wp[1]))
                global_idx = len(path_pts) - n_v + best_k
                region, mlabel = STOP_META.get(wp[2], ("WORLD", mode_to_stat[mode]))
                city_events.append({
                    "pathIdx": global_idx,
                    "name": wp[2],
                    "region": region,
                    "modeLabel": mlabel,
                    "lat": wp[0],
                    "lon": wp[1],
                    "color": mode_to_color[mode],
                    "isDwell": wp[2] in DWELL_STOPS,
                    "hitFrame": 0,
                    "dwellFrames": DWELL_FRAMES,
                })

        segments.append({
            "startTime": start_iso,
            "endTime": end_iso,
            "activity": {
                "start": {"latLng": fmt_ll(wps[0][0], wps[0][1])},
                "end": {"latLng": fmt_ll(wps[-1][0], wps[-1][1])},
                "distanceMeters": round(leg_km * 1000.0, 1),
                "topCandidate": {"type": mode, "probability": 0.96},
            },
        })
        segments.append({"startTime": start_iso, "endTime": end_iso, "timelinePath": tp_items})

    segments.append({
        "startTime": "2026-01-12T00:00:00+00:00",
        "endTime": "2026-12-18T23:59:59+00:00",
        "timelineMemory": {"trip": {"distanceFromOriginKms": round(total_km)}},
    })

    OUT_JSON.write_text(json.dumps({"semanticSegments": segments}, indent=2), encoding="utf-8")
    stats = {
        "total_km": round(total_km),
        "trips": len(legs),
        "days": 341,
        "continents": 4,
        "file_mb": round(OUT_JSON.stat().st_size / (1024 * 1024), 2),
        "mode_km": {k: round(v) for k, v in mode_km.items()},
    }
    OUT_STATS.write_text(json.dumps(stats, indent=2), encoding="utf-8")

    n_pts = len(path_pts)
    act1_end_idx = next(c["pathIdx"] for c in city_events if c["name"] == "LISBON")
    act2_end_idx = next(c["pathIdx"] for c in city_events if c["name"] == "CARTAGENA")

    dwell_list = [c for c in city_events if c["isDwell"]]
    f_map = {}
    f_map.update(map_act_with_dwell(0, 186, 0, act1_end_idx, dwell_list))
    f_map.update(map_act_with_dwell(186, 414, act1_end_idx, act2_end_idx, dwell_list))
    f_map.update(map_act_with_dwell(414, ZOOMOUT_START, act2_end_idx, n_pts - 1, dwell_list))

    for ce in city_events:
        if not ce["isDwell"]:
            ce["hitFrame"] = next((f for f in range(ZOOMOUT_START) if f_map[f][0] >= ce["pathIdx"]), ZOOMOUT_START - 1)
            ce["dwellFrames"] = 6

    frame_specs = []
    cam_lat, cam_lon, cam_zoom = path_pts[0][1], path_pts[0][0], 4.45
    z_start_lat, z_start_lon, z_start_zoom = cam_lat, cam_lon, cam_zoom

    for f in range(TOTAL_FRAMES):
        if f < ZOOMOUT_START:
            p_idx, zoom_push = f_map[f]
            if f < 186:
                base_zoom = 4.45
            elif f < 414:
                base_zoom = 2.65 if path_pts[p_idx][2] == 2 else 3.85
            else:
                cur_lon, cur_mode = path_pts[p_idx][0], path_pts[p_idx][2]
                base_zoom = 4.75 if (cur_lon > 95 and cur_mode != 2) else (2.35 if cur_mode == 2 else 4.15)
            target_zoom = base_zoom + zoom_push
            t_lon, t_lat = path_pts[p_idx][0], path_pts[p_idx][1]
            alpha = 0.16 if f > 0 else 1.0
            cam_lon += (t_lon - cam_lon) * alpha
            cam_lat += (t_lat - cam_lat) * alpha
            cam_zoom += (target_zoom - cam_zoom) * 0.09
            finale_boost = 0.0
            show_beacon = True
        elif f < ZOOMOUT_END:
            p_idx = n_pts - 1
            if f == ZOOMOUT_START:
                z_start_lat, z_start_lon, z_start_zoom = cam_lat, cam_lon, cam_zoom
            u = (f - ZOOMOUT_START) / float(ZOOMOUT_END - ZOOMOUT_START)
            eu = ease_in_out_cubic(u)
            cam_lat = z_start_lat + (13.0 - z_start_lat) * eu
            cam_lon = z_start_lon + (24.0 - z_start_lon) * eu
            cam_zoom = z_start_zoom + (1.52 - z_start_zoom) * eu
            finale_boost = eu
            show_beacon = u < 0.20
        else:
            p_idx = n_pts - 1
            u_hold = (f - ZOOMOUT_END) / float(TOTAL_FRAMES - 1 - ZOOMOUT_END)
            cam_lat = 13.0 - 1.0 * u_hold
            cam_lon = 24.0 - 4.0 * u_hold
            cam_zoom = 1.52 + 0.14 * u_hold
            finale_boost = 1.0
            show_beacon = False

        frame_specs.append({
            "pathIdx": p_idx,
            "camLat": cam_lat,
            "camLon": cam_lon,
            "camZoom": cam_zoom,
            "finaleBoost": finale_boost,
            "showBeacon": show_beacon,
        })

    print("Stop timestamps (s):", [(c["name"], round(c["hitFrame"] / FPS, 2)) for c in dwell_list])
    return path_pts, frame_specs, city_events


def fetch_tile(args):
    kind, z, tx, ty = args
    ext = "jpg" if kind == "sat" else "png"
    out_path = TILE_CACHE_DIR / f"{kind}_{z}_{tx}_{ty}.{ext}"
    if out_path.exists() and out_path.stat().st_size > 200:
        return True
    url = (
        f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty}/{tx}"
        if kind == "sat"
        else f"https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Reference/MapServer/tile/{z}/{ty}/{tx}"
    )
    headers = {"User-Agent": "Mozilla/5.0"}
    for attempt in range(3):
        try:
            r = requests.get(url, headers=headers, timeout=15)
            if r.status_code == 200 and len(r.content) > 100:
                out_path.write_bytes(r.content)
                return True
        except Exception:
            pass
        time.sleep(0.25 * (attempt + 1))
    return False


def build_mosaic(z, min_tx, max_tx, min_ty, max_ty):
    cols, rows = max_tx - min_tx + 1, max_ty - min_ty + 1
    mosaic = np.full((rows * 256, cols * 256, 3), (24, 15, 10), dtype=np.uint8)
    for ty in range(min_ty, max_ty + 1):
        for tx in range(min_tx, max_tx + 1):
            y0, x0 = (ty - min_ty) * 256, (tx - min_tx) * 256
            sat_path = TILE_CACHE_DIR / f"sat_{z}_{tx}_{ty}.jpg"
            sat_img = cv2.imread(str(sat_path), cv2.IMREAD_COLOR) if sat_path.exists() else None
            if sat_img is None:
                sat_img = np.full((256, 256, 3), (24, 15, 10), dtype=np.float32)
            else:
                sat_img = sat_img.astype(np.float32)
                gray = cv2.cvtColor(sat_img, cv2.COLOR_BGR2GRAY)[:, :, None]
                sat_img = sat_img * 0.80 + gray * 0.20
                sat_img = (sat_img - 128.0) * 1.16 + 128.0
                sat_img = np.clip(sat_img * 0.52, 0, 255)
                sat_img[:, :, 0] = np.clip(sat_img[:, :, 0] * 1.06 + 4.0, 0, 255)
                sat_img[:, :, 2] = np.clip(sat_img[:, :, 2] * 0.94, 0, 255)
            ref_path = TILE_CACHE_DIR / f"ref_{z}_{tx}_{ty}.png"
            if ref_path.exists():
                ref_raw = cv2.imread(str(ref_path), cv2.IMREAD_UNCHANGED)
                if ref_raw is not None and len(ref_raw.shape) == 3 and ref_raw.shape[2] == 4:
                    alpha = (ref_raw[:, :, 3:4].astype(np.float32) / 255.0) * 0.72
                    sat_img = sat_img * (1.0 - alpha) + ref_raw[:, :, :3].astype(np.float32) * alpha
            mosaic[y0:y0 + 256, x0:x0 + 256] = np.clip(sat_img, 0, 255).astype(np.uint8)
    return mosaic


def load_font(size):
    for fp in [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\calibrib.ttf"]:
        if os.path.exists(fp):
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def make_pill_asset(label, color_hex, font_pill, ph=40):
    dummy = Image.new("RGBA", (10, 10))
    d = ImageDraw.Draw(dummy)
    bbox = d.textbbox((0, 0), label, font=font_pill)
    tw = bbox[2] - bbox[0]
    pw = tw + 44
    pill = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=10, fill=(6, 9, 15, 234), outline=(248, 250, 252, 72), width=2)
    r, g, b = hex_to_rgb(color_hex)
    pd.ellipse([12, ph // 2 - 5, 22, ph // 2 + 5], fill=(r, g, b, 255))
    pd.text((31, (ph - (bbox[3] - bbox[1])) // 2 - bbox[1]), label, font=font_pill, fill=(248, 250, 252, 255))
    pill_np = np.array(pill)
    return pill_np[:, :, [2, 1, 0]].astype(np.float32), pill_np[:, :, 3:4].astype(np.float32) / 255.0, pw, ph


def make_spotlight_asset(name, region, mode_label, color_hex, font_title, font_sub):
    title = name.upper()
    sub = f"{region} · {mode_label}"
    dummy = Image.new("RGBA", (10, 10))
    d = ImageDraw.Draw(dummy)
    tb = d.textbbox((0, 0), title, font=font_title)
    sb = d.textbbox((0, 0), sub, font=font_sub)
    cw = max(tb[2] - tb[0], sb[2] - sb[0]) + 52
    ch = 92
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    r, g, b = hex_to_rgb(color_hex)
    cd.rounded_rectangle([1, 1, cw - 2, ch - 2], radius=14, fill=(6, 9, 15, 244), outline=(r, g, b, 248), width=3)
    cd.text((26, 15 - sb[1]), sub, font=font_sub, fill=(r, g, b, 255))
    cd.text((26, 43 - tb[1]), title, font=font_title, fill=(248, 250, 252, 255))
    c_np = np.array(card)
    return c_np[:, :, [2, 1, 0]].astype(np.float32), c_np[:, :, 3:4].astype(np.float32) / 255.0, cw, ch


def alpha_blend_rgba(frame, bgr, alpha, x, y):
    fh, fw = frame.shape[:2]
    ah, aw = bgr.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(fw, x + aw), min(fh, y + ah)
    if x1 <= x0 or y1 <= y0:
        return
    sx0, sy0 = x0 - x, y0 - y
    sx1, sy1 = sx0 + (x1 - x0), sy0 + (y1 - y0)
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    a = alpha[sy0:sy1, sx0:sx1]
    b = bgr[sy0:sy1, sx0:sx1]
    frame[y0:y1, x0:x1] = np.clip(roi * (1.0 - a) + b * a, 0, 255).astype(np.uint8)


def make_vignette():
    alpha = np.zeros((H, 1), dtype=np.float32)
    for y in range(520):
        alpha[y, 0] = 0.72 * (1.0 - y / 520.0)
    for y in range(1220, H):
        u = (y - 1220) / (H - 1220)
        alpha[y, 0] = 0.55 * (u / 0.55) if u <= 0.55 else 0.55 + 0.30 * ((u - 0.55) / 0.45)
    bg = np.array([15, 9, 6], dtype=np.float32).reshape(1, 1, 3)
    alpha_3 = np.repeat(alpha[:, :, None], 3, axis=2)
    return 1.0 - alpha_3, bg * alpha_3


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
        p0, p1 = pts[i], pts[i + 1]
        ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
        pos = 0.0
        while pos < L:
            phase = (acc + pos) % total
            if phase < dash_len:
                step = min(dash_len - phase, L - pos)
                cv2.line(img, (int(round(p0[0] + ux * pos)), int(round(p0[1] + uy * pos))),
                         (int(round(p0[0] + ux * (pos + step))), int(round(p0[1] + uy * (pos + step)))),
                         color, thickness, cv2.LINE_AA)
                pos += step
            else:
                pos += min(total - phase, L - pos)
        acc += L


def main():
    t0 = time.time()
    path_pts, frames, city_events = generate_timeline_and_bake_data()

    path_lons = np.array([p[0] for p in path_pts], dtype=np.float64)
    path_lats = np.array([p[1] for p in path_pts], dtype=np.float64)
    path_modes = np.array([p[2] for p in path_pts], dtype=np.int32)

    runs = []
    rs = 0
    for i in range(1, len(path_modes)):
        if path_modes[i] != path_modes[i - 1]:
            runs.append((rs, i, int(path_modes[i - 1])))
            rs = i - 1
    runs.append((rs, len(path_modes) - 1, int(path_modes[-1])))

    z_bounds = {}
    needed_tiles = set()
    for fr in frames:
        z = slippy_z_for_cam(fr["camZoom"])
        n_tiles = 1 << z
        tile_world = 256.0 * n_tiles
        scale_to_tile = tile_world / (512.0 * (2.0 ** fr["camZoom"]))
        cx, cy = W * 0.5, H * 0.5
        mx, my = merc_xy(fr["camLon"], fr["camLat"], tile_world)
        half_w, half_h = cx * scale_to_tile, cy * scale_to_tile
        min_tx = max(0, int(math.floor((mx - half_w) / 256.0)) - 1)
        max_tx = min(n_tiles - 1, int(math.floor((mx + half_w) / 256.0)) + 1)
        min_ty = max(0, int(math.floor((my - half_h) / 256.0)) - 1)
        max_ty = min(n_tiles - 1, int(math.floor((my + half_h) / 256.0)) + 1)
        if z not in z_bounds:
            z_bounds[z] = [min_tx, max_tx, min_ty, max_ty]
        else:
            b = z_bounds[z]
            b[0], b[1] = min(b[0], min_tx), max(b[1], max_tx)
            b[2], b[3] = min(b[2], min_ty), max(b[3], max_ty)

    for z, (x0, x1, y0, y1) in z_bounds.items():
        for ty in range(y0, y1 + 1):
            for tx in range(x0, x1 + 1):
                needed_tiles.add(("sat", z, tx, ty))
                needed_tiles.add(("ref", z, tx, ty))

    with ThreadPoolExecutor(max_workers=24) as pool:
        list(pool.map(fetch_tile, needed_tiles))

    mosaics = {z: build_mosaic(z, x0, x1, y0, y1) for z, (x0, x1, y0, y1) in sorted(z_bounds.items())}
    vig_one_minus, vig_bg = make_vignette()

    font_pill = load_font(24)
    font_marquee = load_font(26)
    font_spot_title = load_font(42)
    font_spot_sub = load_font(20)

    regional_pills = [make_pill_asset(ce["name"], ce["color"], font_pill, ph=40) for ce in city_events]
    spot_cards = [make_spotlight_asset(ce["name"], ce["region"], ce["modeLabel"], ce["color"], font_spot_title, font_spot_sub) for ce in city_events]
    marquee_pills = [make_pill_asset(m["name"], m["color"], font_marquee, ph=42) for m in MARQUEE_PINS]

    ffmpeg_cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-g", "1", "-crf", "16", "-preset", "fast",
        "-movflags", "+faststart", "-an", str(OUT_MP4),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    for f_idx, fr in enumerate(frames):
        z = slippy_z_for_cam(fr["camZoom"])
        mosaic = mosaics[z]
        min_tx, _, min_ty, _ = z_bounds[z]

        world_cam = 512.0 * (2.0 ** fr["camZoom"])
        world_tile = 256.0 * (1 << z)
        scale = world_tile / world_cam

        cam_mx, cam_my = merc_xy(fr["camLon"], fr["camLat"], world_tile)
        cam_mos_x, cam_mos_y = cam_mx - min_tx * 256.0, cam_my - min_ty * 256.0
        cx, cy = W * 0.5, H * 0.5

        M_inv = np.array([[scale, 0.0, cam_mos_x - cx * scale], [0.0, scale, cam_mos_y - cy * scale]], dtype=np.float32)
        frame_f = cv2.warpAffine(mosaic, M_inv, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                                 borderMode=cv2.BORDER_CONSTANT, borderValue=(24, 15, 10)).astype(np.float32)
        frame = np.clip(frame_f * vig_one_minus + vig_bg, 0, 255).astype(np.uint8)

        end_idx = min(len(path_lons) - 1, max(8, fr["pathIdx"]) if f_idx == 0 else fr["pathIdx"])
        boost = float(fr["finaleBoost"])

        mx_cam, my_cam = merc_xy(fr["camLon"], fr["camLat"], world_cam)
        px_arr, py_arr = merc_xy_vec(path_lons[:end_idx + 1], path_lats[:end_idx + 1], world_cam)
        pts_screen = np.column_stack(((px_arr - mx_cam) + cx, (py_arr - my_cam) + cy))

        glow_half = np.zeros((H // 2, W // 2, 3), dtype=np.uint8)
        for rs_i, re_i, mc in runs:
            if rs_i >= end_idx:
                break
            re_c = min(re_i, end_idx)
            if re_c <= rs_i:
                continue
            seg = pts_screen[rs_i:re_c + 1]
            if seg[:, 0].max() < -40 or seg[:, 0].min() > W + 40 or seg[:, 1].max() < -40 or seg[:, 1].min() > H + 40:
                continue
            cv2.polylines(glow_half, [np.round(seg * 0.5).astype(np.int32)], False, MODE_BGR[mc], thickness=4, lineType=cv2.LINE_AA)

        if fr["showBeacon"] and end_idx >= 1:
            t_s = max(0, end_idx - 70)
            tail = pts_screen[t_s:end_idx + 1]
            tc = MODE_BGR[int(path_modes[end_idx])]
            cv2.polylines(glow_half, [np.round(tail * 0.5).astype(np.int32)], False, tc, thickness=6, lineType=cv2.LINE_AA)
            bx_h, by_h = int(round(pts_screen[end_idx, 0] * 0.5)), int(round(pts_screen[end_idx, 1] * 0.5))
            if -30 <= bx_h <= W // 2 + 30 and -30 <= by_h <= H // 2 + 30:
                cv2.circle(glow_half, (bx_h, by_h), 14, tc, -1, cv2.LINE_AA)

        glow_half = cv2.GaussianBlur(glow_half, (0, 0), sigmaX=4.5, sigmaY=4.5)
        glow_full = cv2.resize(glow_half, (W, H), interpolation=cv2.INTER_LINEAR)
        frame = cv2.addWeighted(frame, 1.0, glow_full, 0.48 + 0.26 * boost, 0.0)

        for rs_i, re_i, mc in runs:
            if rs_i >= end_idx:
                break
            re_c = min(re_i, end_idx)
            if re_c <= rs_i:
                continue
            seg = pts_screen[rs_i:re_c + 1]
            if seg[:, 0].max() < -20 or seg[:, 0].min() > W + 20 or seg[:, 1].max() < -20 or seg[:, 1].min() > H + 20:
                continue
            if mc == 2:
                draw_dashed_polyline(frame, seg, MODE_BGR[mc], thickness=2, dash_len=9.0, gap_len=7.0)
            else:
                cv2.polylines(frame, [np.round(seg).astype(np.int32)], False, MODE_BGR[mc], thickness=3, lineType=cv2.LINE_AA)

        if fr["showBeacon"] and end_idx >= 1:
            t_s = max(0, end_idx - 70)
            tail = pts_screen[t_s:end_idx + 1]
            hc = MODE_BGR[int(path_modes[end_idx])]
            cv2.polylines(frame, [np.round(tail).astype(np.int32)], False, hc, thickness=3, lineType=cv2.LINE_AA)
            bx, by = int(round(pts_screen[end_idx, 0])), int(round(pts_screen[end_idx, 1]))
            if -20 <= bx <= W + 20 and -20 <= by <= H + 20:
                cv2.circle(frame, (bx, by), 10, hc, -1, cv2.LINE_AA)
                cv2.circle(frame, (bx, by), 5, (255, 255, 255), -1, cv2.LINE_AA)

        if f_idx < ZOOMOUT_START:
            # Show only 5 most recent visited pins to keep map clean & uncluttered
            visited = [(c_idx, ce) for c_idx, ce in enumerate(city_events) if f_idx >= ce["hitFrame"]]
            recent_set = set(c_idx for c_idx, _ in visited[-5:])
            drawn_boxes = []
            active_spots = []

            for c_idx, ce in visited:
                age = f_idx - ce["hitFrame"]
                pmx, pmy = merc_xy(ce["lon"], ce["lat"], world_cam)
                px, py = (pmx - mx_cam) + cx, (pmy - my_cam) + cy
                if px < 40 or px > W - 40 or py < 300 or py > 1360:
                    continue
                spot_win = ce["dwellFrames"] + 14
                if ce["isDwell"] and age <= spot_win:
                    active_spots.append((c_idx, ce, px, py, age, spot_win))
                    continue

                if c_idx not in recent_set:
                    continue

                m_bgr = hex_to_bgr(ce["color"])
                ipx, ipy = int(round(px)), int(round(py))
                cv2.circle(frame, (ipx, ipy), 7, (6, 9, 15), -1, cv2.LINE_AA)
                cv2.circle(frame, (ipx, ipy), 5, m_bgr, -1, cv2.LINE_AA)

                pill_bgr, pill_a, pw, ph = regional_pills[c_idx]
                lx = int(round(max(40, min(W - pw - 40, px + 14))))
                ly = int(round(max(500, min(1140 - ph, py - ph * 0.5))))
                if any(not (lx + pw + 10 < bx0 or lx > bx1 + 10 or ly + ph + 10 < by0 or ly > by1 + 10) for (bx0, by0, bx1, by1) in drawn_boxes):
                    continue
                drawn_boxes.append((lx, ly, lx + pw, ly + ph))
                alpha_blend_rgba(frame, pill_bgr, pill_a * min(1.0, (age + 1) / 6.0), lx, ly)

            for c_idx, ce, px, py, age, spot_win in active_spots:
                m_bgr = hex_to_bgr(ce["color"])
                ipx, ipy = int(round(px)), int(round(py))
                if 0 <= age <= 22:
                    u1 = age / 22.0
                    cv2.circle(frame, (ipx, ipy), int(round(8 + u1 * 62)), tuple(int(c * (1.0 - u1) * 0.9) for c in m_bgr), 3, cv2.LINE_AA)
                if 4 <= age <= 26:
                    u2 = (age - 4) / 22.0
                    w_col = int(255 * (1.0 - u2) * 0.72)
                    cv2.circle(frame, (ipx, ipy), int(round(6 + u2 * 44)), (w_col, w_col, w_col), 2, cv2.LINE_AA)

                cv2.circle(frame, (ipx, ipy), 11, m_bgr, -1, cv2.LINE_AA)
                cv2.circle(frame, (ipx, ipy), 5, (255, 255, 255), -1, cv2.LINE_AA)

                c_bgr, c_a, cw, ch = spot_cards[c_idx]
                pop_s = 0.72 + 0.28 * ease_out_back(age / 7.0) if age < 7 else 1.0
                fade_a = max(0.0, (spot_win - age) / 9.0) if age > spot_win - 9 else min(1.0, (age + 1) / 4.0)
                sw, sh = max(2, int(round(cw * pop_s))), max(2, int(round(ch * pop_s)))
                sbgr = cv2.resize(c_bgr, (sw, sh), interpolation=cv2.INTER_LINEAR)
                sa = cv2.resize(c_a, (sw, sh), interpolation=cv2.INTER_LINEAR)[:, :, None] * fade_a

                card_x = int(round(max(110, min(W - sw - 110, px - sw * 0.5))))
                card_y = int(round(max(540, min(1040, py - sh - 28))))
                alpha_blend_rgba(frame, sbgr, sa, card_x, card_y)
        else:
            fade_in = min(1.0, (f_idx - ZOOMOUT_START) / 18.0)
            for m_idx, m in enumerate(MARQUEE_PINS):
                pmx, pmy = merc_xy(m["lon"], m["lat"], world_cam)
                px, py = (pmx - mx_cam) + cx, (pmy - my_cam) + cy
                if px < 20 or px > W - 20 or py < 160 or py > 1650:
                    continue
                m_bgr = hex_to_bgr(m["color"])
                ipx, ipy = int(round(px)), int(round(py))
                cv2.circle(frame, (ipx, ipy), 7, (6, 9, 15), -1, cv2.LINE_AA)
                cv2.circle(frame, (ipx, ipy), 5, m_bgr, -1, cv2.LINE_AA)
                pill_bgr, pill_a, pw, ph = marquee_pills[m_idx]
                raw_lx = px + m["dx"] if m["dx"] >= 0 else px + m["dx"] - pw
                lx = int(round(max(16, min(W - pw - 16, raw_lx))))
                ly = int(round(max(16, min(H - ph - 16, py + m["dy"] - ph * 0.5))))
                alpha_blend_rgba(frame, pill_bgr, pill_a * fade_in, lx, ly)

        if f_idx in CHECK_FRAMES:
            cv2.imwrite(str(SNAPS_DIR / f"f{f_idx:03d}.png"), frame)
        proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg exited with {ret}")
    print(f"Done baking {OUT_MP4} in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
