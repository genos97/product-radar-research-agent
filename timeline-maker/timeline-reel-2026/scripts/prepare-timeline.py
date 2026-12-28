import json
import math
import os
from datetime import datetime

TIMELINE_PATH = r"C:\Users\vk7mm\Downloads\Timeline.json"
OUT_BAKE_JSON = r"c:\Users\vk7mm\Grind\timeline-reel-2026\assets\bake-frames.json"
OUT_TELEMETRY_JS = r"c:\Users\vk7mm\Grind\timeline-reel-2026\assets\telemetry-data.js"

FPS = 30
JOURNEY_FRAMES = 750   # 0.0s .. 25.0s
ZOOMOUT_FRAMES = 78    # 25.0s .. 27.6s (750 .. 828)
TOTAL_FRAMES = 960     # 0.0s .. 32.0s (0 .. 959)

MONTH_ABBR = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

CITIES = [
    ("Bengaluru", 12.9716, 77.5946, "KARNATAKA"),
    ("Nandi Hills", 13.3702, 77.6835, "KARNATAKA"),
    ("Lepakshi", 13.8027, 77.6094, "ANDHRA PRADESH"),
    ("Mysuru", 12.2958, 76.6394, "KARNATAKA"),
    ("Coorg", 12.4244, 75.7382, "KARNATAKA"),
    ("Kannur", 11.8745, 75.3704, "KERALA COAST"),
    ("Chikmagalur", 13.3161, 75.7720, "WESTERN GHATS"),
    ("Kudremukh", 13.2200, 75.3300, "WESTERN GHATS"),
    ("Udupi", 13.3409, 74.7421, "KARNATAKA COAST"),
    ("Yercaud", 11.7753, 78.2093, "TAMIL NADU"),
    ("Kodaikanal", 10.2381, 77.4892, "TAMIL NADU"),
    ("Madurai", 9.9252, 78.1198, "TAMIL NADU"),
    ("Rameswaram", 9.2876, 79.3129, "TAMIL NADU"),
    ("Dhanushkodi", 9.1775, 79.4182, "LAND'S END"),
    ("Tiruvannamalai", 12.2253, 79.0747, "TAMIL NADU"),
    ("Pune", 18.5204, 73.8567, "MAHARASHTRA"),
    ("Mumbai", 19.1900, 72.9700, "MAHARASHTRA"),
    ("Alibaug", 18.6500, 72.8800, "KONKAN COAST"),
    ("Bhopal", 23.2599, 77.4126, "MADHYA PRADESH"),
    ("Agra", 27.1767, 78.0081, "UTTAR PRADESH"),
    ("Delhi NCR", 28.6139, 77.2090, "NORTH INDIA"),
]

# 12 curated milestone pins with [dx, dy] label offset so none collide on full-India view
MILESTONES_SPEC = [
    {"name": "Bengaluru",      "lat": 12.9716, "lon": 77.5946, "dx": 14,  "dy": -10, "color": "#FF2E7E"},
    {"name": "Kannur",         "lat": 11.8745, "lon": 75.3704, "dx": -14, "dy": 18,  "color": "#FF2E7E"},
    {"name": "Rameswaram",     "lat": 9.2876,  "lon": 79.3129, "dx": 14,  "dy": 8,   "color": "#FB923C"},
    {"name": "Yercaud",        "lat": 11.7753, "lon": 78.2093, "dx": 14,  "dy": -6,  "color": "#FF2E7E"},
    {"name": "Chikmagalur",    "lat": 13.3161, "lon": 75.7720, "dx": -14, "dy": -14, "color": "#FF2E7E"},
    {"name": "Kodaikanal",     "lat": 10.2381, "lon": 77.4892, "dx": -14, "dy": 14,  "color": "#FF2E7E"},
    {"name": "Udupi",          "lat": 13.3409, "lon": 74.7421, "dx": -14, "dy": 4,   "color": "#FF2E7E"},
    {"name": "Tiruvannamalai", "lat": 12.2253, "lon": 79.0747, "dx": 14,  "dy": 14,  "color": "#FF2E7E"},
    {"name": "Pune",           "lat": 18.5204, "lon": 73.8567, "dx": 14,  "dy": 10,  "color": "#FB923C"},
    {"name": "Mumbai",         "lat": 19.1900, "lon": 72.9700, "dx": -14, "dy": -14, "color": "#38BDF8"},
    {"name": "Alibaug",        "lat": 18.6500, "lon": 72.8800, "dx": -14, "dy": 12,  "color": "#FACC15"},
    {"name": "Delhi",          "lat": 28.6139, "lon": 77.2090, "dx": 14,  "dy": -6,  "color": "#FB923C"},
]

TRIP_BANNERS = {
    "Kannur": "KANNUR COASTAL RIDE · 746 KM",
    "Dhanushkodi": "DHANUSHKODI · LAND'S END",
    "Rameswaram": "RAMESWARAM EXPRESS · 1,213 KM",
    "Yercaud": "YERCAUD HAIRPINS · 459 KM",
    "Chikmagalur": "CHIKMAGALUR HILLS · 550 KM",
    "Kodaikanal": "KODAIKANAL RIDE · 870 KM",
    "Udupi": "KUDREMUKH → UDUPI · 936 KM",
    "Tiruvannamalai": "TIRUVANNAMALAI RIDE · 449 KM",
    "Alibaug": "MANDWA FERRY → ALIBAUG",
    "Delhi NCR": "DELHI NCR FINALE · 1,750 KM NORTH",
}


def parse_ll(s):
    if not s:
        return None
    parts = s.replace("°", "").strip().split(",")
    if len(parts) != 2:
        return None
    return float(parts[0]), float(parts[1])


def hav(lat1, lon1, lat2, lon2):
    R = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2.0 * R * math.asin(math.sqrt(min(1.0, a)))


def iso_to_ts(s):
    return datetime.fromisoformat(s).timestamp()


def map_mode(raw_type):
    if raw_type == "FLYING":
        return "FLIGHT"
    if raw_type in ("IN_TRAIN", "IN_SUBWAY"):
        return "TRAIN"
    if raw_type == "IN_FERRY":
        return "FERRY"
    if raw_type in ("IN_PASSENGER_VEHICLE", "IN_BUS"):
        return "ROAD"
    return "MOTORCYCLE"


def nearest_city(lat, lon):
    best = min(CITIES, key=lambda c: hav(lat, lon, c[1], c[2]))
    d = hav(lat, lon, best[1], best[2])
    return best[0], best[3], d


def ease_in_out_cubic(x):
    if x < 0.5:
        return 4 * x * x * x
    return 1 - ((-2 * x + 2) ** 3) / 2


def main():
    print("Loading", TIMELINE_PATH)
    with open(TIMELINE_PATH, encoding="utf-8") as f:
        data = json.load(f)

    segs = data.get("semanticSegments", [])
    memories = [s for s in segs if "timelineMemory" in s]

    raw_path = []
    activities = []
    flights = []
    ferries = []

    dist_by_type = {}
    for s in segs:
        if "timelinePath" in s:
            for p in s["timelinePath"]:
                ll = parse_ll(p.get("point"))
                t_iso = p.get("time", s["startTime"])
                if ll:
                    raw_path.append((t_iso, iso_to_ts(t_iso), ll[0], ll[1]))
        elif "activity" in s:
            a = s["activity"]
            tc = a.get("topCandidate", {}).get("type", "UNKNOWN")
            dm = a.get("distanceMeters") or 0.0
            dist_by_type[tc] = dist_by_type.get(tc, 0.0) + dm / 1000.0
            st_iso, et_iso = s["startTime"], s["endTime"]
            st_ts, et_ts = iso_to_ts(st_iso), iso_to_ts(et_iso)
            sll = parse_ll(a.get("start", {}).get("latLng"))
            ell = parse_ll(a.get("end", {}).get("latLng"))
            activities.append((st_ts, et_ts, tc, dm / 1000.0, sll, ell, st_iso, et_iso))
            if tc == "FLYING" and sll and ell:
                flights.append((st_ts, et_ts, sll, ell, st_iso, et_iso))
            elif tc == "IN_FERRY" and sll and ell:
                ferries.append((st_ts, et_ts, sll, ell, st_iso, et_iso))

    raw_path.sort(key=lambda x: x[1])
    activities.sort(key=lambda x: x[0])
    flights.sort(key=lambda x: x[0])
    ferries.sort(key=lambda x: x[0])

    # Conservative GPS outlier filter: drop isolated out-and-back spikes (>100km & >1200km/h)
    cleaned_path = []
    dropped_outliers = 0
    for i, pt in enumerate(raw_path):
        if 0 < i < len(raw_path) - 1:
            prev_pt = cleaned_path[-1]
            next_pt = raw_path[i + 1]
            d1 = hav(prev_pt[2], prev_pt[3], pt[2], pt[3])
            d2 = hav(pt[2], pt[3], next_pt[2], next_pt[3])
            d_direct = hav(prev_pt[2], prev_pt[3], next_pt[2], next_pt[3])
            dt1 = max(1.0, pt[1] - prev_pt[1])
            dt2 = max(1.0, next_pt[1] - pt[1])
            if d1 > 100 and d2 > 100 and d_direct < 50 and (d1 / (dt1 / 3600.0) > 1200 or d2 / (dt2 / 3600.0) > 1200):
                dropped_outliers += 1
                continue
        cleaned_path.append(pt)

    # Remove timelinePath points strictly inside flight windows and inject curved great-circle arcs
    flight_windows = [(f[0], f[1]) for f in flights]
    base_events = []
    for t_iso, ts, lat, lon in cleaned_path:
        in_flight = any(fw[0] <= ts <= fw[1] for fw in flight_windows)
        if not in_flight:
            base_events.append((t_iso, ts, lat, lon, None))

    for idx, (st_ts, et_ts, sll, ell, st_iso, et_iso) in enumerate(flights):
        # Alternate subtle lateral curvature so the 6 BOM<->BLR flights fan out cleanly
        curve_dir = 1.0 if idx % 2 == 0 else -1.0
        curve_mag = (0.28 + 0.14 * (idx // 2)) * curve_dir
        dlat = ell[0] - sll[0]
        dlon = ell[1] - sll[1]
        norm = math.hypot(dlat, dlon) or 1.0
        perp_lat = -dlon / norm
        perp_lon = dlat / norm
        n_arc = 40
        for k in range(n_arc + 1):
            u = k / n_arc
            ts = st_ts + u * (et_ts - st_ts)
            lat = sll[0] + u * dlat + math.sin(math.pi * u) * curve_mag * perp_lat
            lon = sll[1] + u * dlon + math.sin(math.pi * u) * curve_mag * perp_lon
            dt_iso = datetime.fromtimestamp(ts, tz=datetime.fromisoformat(st_iso).tzinfo).isoformat()
            base_events.append((dt_iso, ts, lat, lon, "FLIGHT"))

    for st_ts, et_ts, sll, ell, st_iso, et_iso in ferries:
        n_ferry = 10
        for k in range(n_ferry + 1):
            u = k / n_ferry
            ts = st_ts + u * (et_ts - st_ts)
            lat = sll[0] + u * (ell[0] - sll[0])
            lon = sll[1] + u * (ell[1] - sll[1])
            dt_iso = datetime.fromtimestamp(ts, tz=datetime.fromisoformat(st_iso).tzinfo).isoformat()
            base_events.append((dt_iso, ts, lat, lon, "FERRY"))

    base_events.sort(key=lambda x: x[1])

    # Tag each point with activity mode via binary/pointer scan
    act_ptr = 0
    n_act = len(activities)
    tagged = []
    for t_iso, ts, lat, lon, forced_mode in base_events:
        mode = forced_mode
        if mode is None:
            while act_ptr < n_act and activities[act_ptr][1] < ts:
                act_ptr += 1
            if act_ptr < n_act and activities[act_ptr][0] <= ts <= activities[act_ptr][1]:
                mode = map_mode(activities[act_ptr][2])
            else:
                mode = "MOTORCYCLE"
        tagged.append((t_iso, ts, lat, lon, mode))

    # Interpolate large non-flight gaps (>18km) at ~10km spacing so train routes never jump
    dense = [tagged[0]]
    for i in range(1, len(tagged)):
        prev = dense[-1]
        cur = tagged[i]
        d = hav(prev[2], prev[3], cur[2], cur[3])
        if d > 18.0 and cur[4] != "FLIGHT":
            steps = max(2, int(math.ceil(d / 10.0)))
            for s in range(1, steps):
                u = s / steps
                ts = prev[1] + u * (cur[1] - prev[1])
                lat = prev[2] + u * (cur[2] - prev[2])
                lon = prev[3] + u * (cur[3] - prev[3])
                dt_iso = datetime.fromtimestamp(ts, tz=datetime.fromisoformat(prev[0]).tzinfo).isoformat()
                dense.append((dt_iso, ts, lat, lon, cur[4]))
        dense.append(cur)

    # Lightly simplify stationary/micro-jitter (<0.25km & same mode & <20min) to keep JSON snappy
    pts = [dense[0]]
    for i in range(1, len(dense)):
        prev = pts[-1]
        cur = dense[i]
        d = hav(prev[2], prev[3], cur[2], cur[3])
        dt = cur[1] - prev[1]
        if d < 0.25 and cur[4] == prev[4] and dt < 1200 and i < len(dense) - 1:
            continue
        pts.append(cur)

    # Compute segment distances, weights, and cumulative real-scaled km
    n_pts = len(pts)
    seg_dists = [0.0] * n_pts
    seg_weights = [0.0] * n_pts
    total_path_km = 0.0

    for i in range(1, n_pts):
        d = hav(pts[i - 1][2], pts[i - 1][3], pts[i][2], pts[i][3])
        dt_h = min(4.0, max(0.0, (pts[i][1] - pts[i - 1][1]) / 3600.0))
        mode = pts[i][4]
        lat, lon = pts[i][2], pts[i][3]
        cname, _, cdist = nearest_city(lat, lon)

        # Weighting: compress home commutes, showcase iconic road/rail trips & Delhi finale
        boost = 1.0
        if cname in ("Kannur", "Coorg", "Rameswaram", "Dhanushkodi", "Chikmagalur", "Kodaikanal", "Udupi", "Kudremukh", "Yercaud", "Tiruvannamalai"):
            boost = 1.55
        elif cname in ("Delhi NCR", "Agra", "Bhopal", "Alibaug"):
            boost = 1.75
        elif mode == "FLIGHT":
            boost = 1.35
        elif cdist < 25 and cname in ("Bengaluru", "Mumbai"):
            boost = 0.65

        w = (0.012 * dt_h + 0.85 * math.sqrt(max(0.01, d))) * boost
        seg_dists[i] = d
        seg_weights[i] = w
        total_path_km += d

    cum_w = [0.0] * n_pts
    cum_raw_km = [0.0] * n_pts
    for i in range(1, n_pts):
        cum_w[i] = cum_w[i - 1] + seg_weights[i]
        cum_raw_km[i] = cum_raw_km[i - 1] + seg_dists[i]

    total_w = cum_w[-1]
    auth_total_km = round(sum(dist_by_type.values()))  # 26,675 km

    # Sample 751 frames (0..750) across cum_w
    journey_samples = []
    p_ptr = 0
    for f in range(JOURNEY_FRAMES + 1):
        target_w = (f / JOURNEY_FRAMES) * total_w
        while p_ptr < n_pts - 2 and cum_w[p_ptr + 1] < target_w:
            p_ptr += 1
        pt = pts[p_ptr]
        t_iso, ts, lat, lon, mode = pt
        dt_obj = datetime.fromisoformat(t_iso)
        month_idx = dt_obj.month - 2  # Feb=0 .. Dec=10
        date_str = f"{MONTH_ABBR[dt_obj.month - 1]} {dt_obj.day:02d}"
        month_label = f"{MONTH_ABBR[dt_obj.month - 1]} 2026"
        cname, cregion, cdist = nearest_city(lat, lon)
        city_label = f"{cname.upper()} · {cregion}" if cdist < 90 else cregion
        cum_km = round((cum_raw_km[p_ptr] / (total_path_km or 1.0)) * auth_total_km)
        banner = TRIP_BANNERS.get(cname, "") if cdist < 45 else ""
        journey_samples.append({
            "f": f,
            "pathIdx": p_ptr,
            "lat": round(lat, 5),
            "lon": round(lon, 5),
            "mode": mode,
            "dateStr": date_str,
            "monthIdx": month_idx,
            "monthLabel": month_label,
            "cumKm": cum_km,
            "cityName": cname,
            "cityLabel": city_label,
            "banner": banner,
        })

    # Compute desired camera targets with 25km dead-zone + distance-aware zoom
    raw_cam = []
    anchor_lat, anchor_lon = journey_samples[0]["lat"], journey_samples[0]["lon"]
    for s in journey_samples:
        d_anchor = hav(anchor_lat, anchor_lon, s["lat"], s["lon"])
        if d_anchor > 25.0:
            anchor_lat, anchor_lon = s["lat"], s["lon"]

        mode = s["mode"]
        cname = s["cityName"]
        if cname in ("Delhi NCR", "Agra", "Bhopal"):
            z = 5.55
        elif mode == "FLIGHT":
            z = 5.95
        elif mode == "TRAIN":
            z = 6.35
        elif cname in ("Rameswaram", "Dhanushkodi"):
            z = 6.95
        elif cname in ("Kannur", "Coorg", "Chikmagalur", "Kodaikanal", "Udupi", "Kudremukh", "Yercaud", "Tiruvannamalai"):
            z = 7.45
        else:
            z = 7.10

        raw_cam.append((anchor_lon, anchor_lat, min(8.2, z)))

    # Gaussian smoothing (sigma = 22 frames) over 0..750
    sigma = 22.0
    radius = 60
    smooth_cam = []
    for f in range(len(raw_cam)):
        w_sum = 0.0
        lon_sum = 0.0
        lat_sum = 0.0
        z_sum = 0.0
        for k in range(max(0, f - radius), min(len(raw_cam), f + radius + 1)):
            g = math.exp(-0.5 * ((k - f) / sigma) ** 2)
            w_sum += g
            lon_sum += raw_cam[k][0] * g
            lat_sum += raw_cam[k][1] * g
            z_sum += raw_cam[k][2] * g
        smooth_cam.append((lon_sum / w_sum, lat_sum / w_sum, min(8.2, z_sum / w_sum)))

    # Build all 960 camera frames
    bake_frames = []
    last_lon, last_lat, last_z = smooth_cam[-1]
    india_lon, india_lat, india_z = 76.35, 19.15, 4.92

    for f in range(TOTAL_FRAMES):
        if f <= JOURNEY_FRAMES:
            s = journey_samples[f]
            clon, clat, cz = smooth_cam[f]
            bake_frames.append({
                "f": f,
                "pathIdx": s["pathIdx"],
                "camLon": round(clon, 5),
                "camLat": round(clat, 5),
                "camZoom": round(cz, 4),
                "padTop": 440,
                "padBot": 720,
                "finaleBoost": 0.0,
                "showBeacon": True,
            })
        elif f <= JOURNEY_FRAMES + ZOOMOUT_FRAMES:
            u = ease_in_out_cubic((f - JOURNEY_FRAMES) / ZOOMOUT_FRAMES)
            clon = last_lon + (india_lon - last_lon) * u
            clat = last_lat + (india_lat - last_lat) * u
            cz = last_z + (india_z - last_z) * u
            pad_top = round(440 + (280 - 440) * u)
            pad_bot = round(720 + (460 - 720) * u)
            bake_frames.append({
                "f": f,
                "pathIdx": n_pts - 1,
                "camLon": round(clon, 5),
                "camLat": round(clat, 5),
                "camZoom": round(cz, 4),
                "padTop": pad_top,
                "padBot": pad_bot,
                "finaleBoost": round(u, 4),
                "showBeacon": False,
            })
        else:
            u_hold = (f - (JOURNEY_FRAMES + ZOOMOUT_FRAMES)) / max(1, TOTAL_FRAMES - 1 - (JOURNEY_FRAMES + ZOOMOUT_FRAMES))
            bake_frames.append({
                "f": f,
                "pathIdx": n_pts - 1,
                "camLon": india_lon,
                "camLat": india_lat,
                "camZoom": round(india_z + 0.10 * u_hold, 4),
                "padTop": 280,
                "padBot": 460,
                "finaleBoost": 1.0,
                "showBeacon": False,
            })

    # Find first-reached frame for each of the 12 milestones
    milestones = []
    for m in MILESTONES_SPEC:
        hit_f = 0
        best_d = 999999.0
        for s in journey_samples:
            d = hav(m["lat"], m["lon"], s["lat"], s["lon"])
            if d < 35.0:
                hit_f = s["f"]
                break
            if d < best_d:
                best_d = d
                hit_f = s["f"]
        milestones.append({**m, "hitFrame": hit_f, "hitSec": round(hit_f / FPS, 2)})

    # Compact vertex array: [lon, lat, modeCode] where 0=MOTORCYCLE, 1=TRAIN, 2=FLIGHT, 3=FERRY, 4=ROAD
    mode_code_map = {"MOTORCYCLE": 0, "TRAIN": 1, "FLIGHT": 2, "FERRY": 3, "ROAD": 4}
    compact_path = [[round(p[3], 5), round(p[2], 5), mode_code_map.get(p[4], 0)] for p in pts]

    bake_payload = {
        "fps": FPS,
        "totalFrames": TOTAL_FRAMES,
        "path": compact_path,
        "milestones": milestones,
        "frames": bake_frames,
    }
    with open(OUT_BAKE_JSON, "w", encoding="utf-8") as f:
        json.dump(bake_payload, f, separators=(",", ":"))

    active_days = len({p[0][:10] for p in raw_path})
    stats = {
        "totalKm": auth_total_km,
        "trainKm": round(dist_by_type.get("IN_TRAIN", 0) + dist_by_type.get("IN_SUBWAY", 0)),
        "motoKm": round(dist_by_type.get("MOTORCYCLING", 0)),
        "flightKm": round(dist_by_type.get("FLYING", 0)),
        "flightCount": len(flights),
        "tripsCount": len(memories),
        "activeDays": active_days,
    }

    telemetry_frames = [
        [
            s["dateStr"],
            s["monthIdx"],
            s["monthLabel"],
            s["cumKm"],
            s["mode"],
            s["cityLabel"],
            s["banner"],
        ]
        for s in journey_samples
    ]
    telemetry_payload = {
        "fps": FPS,
        "journeyFrames": JOURNEY_FRAMES,
        "stats": stats,
        "milestones": milestones,
        "frames": telemetry_frames,
    }
    with open(OUT_TELEMETRY_JS, "w", encoding="utf-8") as f:
        f.write("window.__TIMELINE_DATA = ")
        json.dump(telemetry_payload, f, separators=(",", ":"))
        f.write(";\n")

    print(f"OUTLIERS_DROPPED: {dropped_outliers}")
    print(f"PATH_VERTICES: {len(compact_path)}")
    print(f"BAKE_JSON_BYTES: {os.path.getsize(OUT_BAKE_JSON)}")
    print(f"TELEMETRY_JS_BYTES: {os.path.getsize(OUT_TELEMETRY_JS)}")
    print(f"MIN_ZOOM: {min(x['camZoom'] for x in bake_frames):.2f}, MAX_ZOOM: {max(x['camZoom'] for x in bake_frames):.2f}")
    print("STATS:", stats)
    print("MILESTONES:")
    for m in milestones:
        print(f"  {m['name']:15s} -> f={m['hitFrame']:3d} ({m['hitSec']:5.2f}s)")


if __name__ == "__main__":
    main()
