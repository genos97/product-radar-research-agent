import { describe, expect, it, vi } from "vitest";
import {
  buildDemoTimelineData,
  detectTimelineGuidePlatform,
  enrichMilestoneNames,
  extractCompactTimelineData,
  parseTimelineJson,
} from "../src/timeline/parser.ts";
import type {
  BillingStore,
  TimelineConsumeResult,
  TimelineUsageState,
} from "../../supabase/functions/_shared/billing/types.ts";
import { handleTimelineBilling } from "../../supabase/functions/timeline-billing/handler.ts";

describe("Timeline JSON parser", () => {
  it("parses Android semanticSegments demo and respects privacy zoom cap", () => {
    const demo = buildDemoTimelineData();
    const model = parseTimelineJson(demo, { durationSec: 15, privacyCap: true });
    expect(model.outroFrames).toBe(75);
    expect(model.outroStartFrame).toBe(450);
    expect(model.totalFrames).toBe(525);
    expect(model.path.length).toBeGreaterThan(20);
    expect(model.stats.totalKm).toBeGreaterThan(1000);
    expect(model.stats.flightCount).toBe(1);
    for (const f of model.frames) {
      expect(f.camZoom).toBeLessThanOrEqual(7.8);
    }
  });

  it("parses iOS direct-array and legacy Takeout E7 formats", () => {
    const iosArray = [
      {
        startTime: "2026-03-01T10:00:00Z",
        endTime: "2026-03-01T12:00:00Z",
        timelinePath: [
          { point: "12.9716°, 77.5946°", time: "2026-03-01T10:00:00Z" },
          { point: "18.5204°, 73.8567°", time: "2026-03-01T12:00:00Z" },
        ],
      },
    ];
    const m1 = parseTimelineJson(iosArray, { durationSec: 12 });
    expect(m1.stats.totalKm).toBeGreaterThan(500);

    const legacy = {
      locations: [
        { latitudeE7: 129716000, longitudeE7: 775946000, timestamp: "2026-04-01T08:00:00Z" },
        { latitudeE7: 190760000, longitudeE7: 728777000, timestamp: "2026-04-01T12:00:00Z" },
      ],
    };
    const m2 = parseTimelineJson(legacy, { durationSec: 12 });
    expect(m2.stats.totalKm).toBeGreaterThan(700);
  });

  it("parses a non-India European timeline accurately with city milestones and dates", () => {
    const europe = {
      semanticSegments: [
        {
          startTime: "2025-05-10T08:00:00Z",
          endTime: "2025-05-12T18:00:00Z",
          timelinePath: [
            { point: "48.8566°, 2.3522°", time: "2025-05-10T08:00:00Z" },
            { point: "47.3769°, 8.5417°", time: "2025-05-12T18:00:00Z" },
          ],
          activity: {
            distanceMeters: 490000,
            topCandidate: { type: "IN_TRAIN" },
            start: { latLng: "48.8566°, 2.3522°" },
            end: { latLng: "47.3769°, 8.5417°" },
          },
        },
        {
          startTime: "2025-06-20T09:00:00Z",
          endTime: "2025-08-18T17:00:00Z",
          timelinePath: [
            { point: "45.4642°, 9.1900°", time: "2025-06-20T09:00:00Z" },
            { point: "41.9028°, 12.4964°", time: "2025-08-18T17:00:00Z" },
          ],
          activity: {
            distanceMeters: 575000,
            topCandidate: { type: "IN_PASSENGER_VEHICLE" },
            start: { latLng: "45.4642°, 9.1900°" },
            end: { latLng: "41.9028°, 12.4964°" },
          },
        },
      ],
    };
    const m = parseTimelineJson(europe, { durationSec: 15, title: "Europe 2025" });
    expect(m.outroFrames).toBe(75);
    expect(m.totalFrames).toBe(525);
    expect(m.stats.minDate).toBe("2025-05-10");
    expect(m.stats.maxDate).toBe("2025-08-18");
    expect(m.stats.totalKm).toBe(1065);
    expect(m.milestones.map((x) => x.name)).toContain("Paris");
    expect(m.milestones.map((x) => x.name)).toContain("Rome");
  });

  it("inserts micro-dwell pauses at visited global stops with region and mode metadata", () => {
    const world = {
      semanticSegments: [
        {
          startTime: "2026-03-10T09:00:00Z",
          endTime: "2026-03-10T18:00:00Z",
          timelinePath: [
            { point: "36.3932°, 25.4615°", time: "2026-03-10T09:00:00Z" },
            { point: "37.9838°, 23.7275°", time: "2026-03-10T18:00:00Z" },
          ],
          activity: {
            distanceMeters: 230000,
            topCandidate: { type: "IN_FERRY" },
            start: { latLng: "36.3932°, 25.4615°" },
            end: { latLng: "37.9838°, 23.7275°" },
          },
        },
        {
          startTime: "2026-07-08T07:00:00Z",
          endTime: "2026-07-08T12:00:00Z",
          timelinePath: [
            { point: "-13.1631°, -72.5450°", time: "2026-07-08T07:00:00Z" },
            { point: "-34.6037°, -58.3816°", time: "2026-07-08T12:00:00Z" },
          ],
          activity: {
            distanceMeters: 2800000,
            topCandidate: { type: "FLYING" },
            start: { latLng: "-13.1631°, -72.5450°" },
            end: { latLng: "-34.6037°, -58.3816°" },
          },
        },
      ],
    };
    const m = parseTimelineJson(world, { durationSec: 15, title: "World 2026" });
    const names = m.milestones.map((x) => x.name);
    expect(names).toContain("Santorini");
    expect(names).toContain("Machu Picchu");
    expect(names).toContain("Buenos Aires");

    const santorini = m.milestones.find((x) => x.name === "Santorini")!;
    expect(santorini.dwellFrames).toBeGreaterThanOrEqual(8);
    expect(santorini.region).toBe("GREECE");
    // Verify pathIdx stays anchored during the dwell window
    const holdStart = m.frames[santorini.hitFrame].pathIdx;
    const holdMid = m.frames[santorini.hitFrame + Math.floor(santorini.dwellFrames / 2)].pathIdx;
    expect(holdMid).toBe(holdStart);
  });

  it("marks neighboring coastal cities (<50km) and >15 visited destinations without capping at 10", () => {
    const stops: Array<{ lat: number; lon: number; date: string; hours: number }> = [
      { lat: 12.9716, lon: 77.5946, date: "2026-02-15", hours: 48 }, // Bengaluru
      { lat: 18.5204, lon: 73.8567, date: "2026-02-27", hours: 24 }, // Pune
      { lat: 19.1200, lon: 72.9100, date: "2026-03-01", hours: 36 }, // Mumbai
      { lat: 18.6414, lon: 72.8722, date: "2026-03-04", hours: 18 }, // Alibaug (<50km from Mumbai)
      { lat: 12.4244, lon: 75.7382, date: "2026-03-19", hours: 6 },  // Coorg
      { lat: 11.8745, lon: 75.3704, date: "2026-03-20", hours: 40 }, // Kannur
      { lat: 9.9252, lon: 78.1198, date: "2026-05-01", hours: 12 },  // Madurai
      { lat: 9.2876, lon: 79.3129, date: "2026-05-02", hours: 24 },  // Rameswaram
      { lat: 9.1775, lon: 79.4182, date: "2026-05-03", hours: 4 },   // Dhanushkodi (17km from Rameswaram)
      { lat: 11.7753, lon: 78.2093, date: "2026-06-06", hours: 18 }, // Yercaud
      { lat: 13.3161, lon: 75.7720, date: "2026-06-27", hours: 30 }, // Chikmagalur
      { lat: 10.2381, lon: 77.4892, date: "2026-09-11", hours: 48 }, // Kodaikanal
      { lat: 13.2200, lon: 75.3300, date: "2026-09-30", hours: 24 }, // Kudremukh
      { lat: 13.3409, lon: 74.7421, date: "2026-10-02", hours: 28 }, // Udupi
      { lat: 12.9141, lon: 74.8560, date: "2026-10-03", hours: 8 },  // Mangalore (<50km from Udupi)
      { lat: 12.2253, lon: 79.0747, date: "2026-12-04", hours: 16 }, // Tiruvannamalai
      { lat: 28.6139, lon: 77.2090, date: "2026-12-14", hours: 96 }, // Delhi
    ];
    const segs: Array<Record<string, unknown>> = [];
    for (let i = 0; i < stops.length; i++) {
      const s = stops[i];
      const stIso = `${s.date}T08:00:00Z`;
      const etIso = new Date(Date.parse(stIso) + s.hours * 3600000).toISOString();
      segs.push({
        startTime: stIso,
        endTime: etIso,
        visit: {
          topCandidate: {
            placeLocation: { latLng: `${s.lat}°, ${s.lon}°` },
          },
        },
      });
      if (i + 1 < stops.length) {
        const n = stops[i + 1];
        // Add an intermediate pass-by highway point near Lepakshi on the way to Delhi
        const midLat = i === stops.length - 2 ? 13.8027 : (s.lat + n.lat) * 0.5;
        const midLon = i === stops.length - 2 ? 77.6094 : (s.lon + n.lon) * 0.5;
        segs.push({
          startTime: etIso,
          endTime: `${n.date}T08:00:00Z`,
          timelinePath: [
            { point: `${s.lat}°, ${s.lon}°`, time: etIso },
            { point: `${midLat}°, ${midLon}°`, time: new Date(Date.parse(etIso) + 3600000).toISOString() },
            { point: `${n.lat}°, ${n.lon}°`, time: `${n.date}T08:00:00Z` },
          ],
        });
      }
    }
    const m = parseTimelineJson({ semanticSegments: segs }, { durationSec: 24 });
    const names = m.milestones.map((x) => x.name);
    expect(names.length).toBeGreaterThanOrEqual(16);
    expect(names).toContain("Udupi");
    expect(names).toContain("Mangalore");
    expect(names).toContain("Rameswaram");
    expect(names).toContain("Dhanushkodi");
    expect(names).toContain("Mumbai");
    expect(names).toContain("Alibaug");
    expect(names).toContain("Chikmagalur");
    expect(names).toContain("Kodaikanal");
    expect(names).toContain("Kannur");
    expect(names).toContain("Delhi");
    expect(names).not.toContain("Lepakshi");
    expect(m.overviewZoom).toBeGreaterThan(4.5);
    expect(m.stats.routeHeadline).toContain("DELHI");
  });

  it("marks all 30 multi-continent stops, ignores pass-bys & GPS outlier spikes, and never fires banners early", () => {
    const stops: Array<{ name: string; lat: number; lon: number; hours: number }> = [
      { name: "London", lat: 51.5072, lon: -0.1276, hours: 36 },
      { name: "Paris", lat: 48.8566, lon: 2.3522, hours: 30 },
      { name: "Nice", lat: 43.7102, lon: 7.262, hours: 20 },
      { name: "Milan", lat: 45.4642, lon: 9.19, hours: 24 },
      { name: "Zermatt", lat: 46.0207, lon: 7.7491, hours: 18 },
      { name: "Zurich", lat: 47.3769, lon: 8.5417, hours: 16 },
      { name: "Munich", lat: 48.1351, lon: 11.582, hours: 24 },
      { name: "Budapest", lat: 47.4979, lon: 19.0402, hours: 24 },
      { name: "Dubrovnik", lat: 42.6507, lon: 18.0944, hours: 18 },
      { name: "Istanbul", lat: 41.0082, lon: 28.9784, hours: 30 },
      { name: "Cappadocia", lat: 38.6431, lon: 34.8289, hours: 24 },
      { name: "Dubai", lat: 25.2048, lon: 55.2708, hours: 24 },
      { name: "Mumbai", lat: 19.076, lon: 72.8777, hours: 36 },
      { name: "Alibaug", lat: 18.6414, lon: 72.8722, hours: 14 },
      { name: "Udupi", lat: 13.3409, lon: 74.7421, hours: 18 },
      { name: "Mangalore", lat: 12.9141, lon: 74.856, hours: 12 },
      { name: "Bengaluru", lat: 12.9716, lon: 77.5946, hours: 48 },
      { name: "Kochi", lat: 9.9312, lon: 76.2673, hours: 20 },
      { name: "Bangkok", lat: 13.7563, lon: 100.5018, hours: 28 },
      { name: "Hanoi", lat: 21.0278, lon: 105.8342, hours: 24 },
      { name: "Singapore", lat: 1.3521, lon: 103.8198, hours: 24 },
      { name: "Ubud", lat: -8.5069, lon: 115.2625, hours: 36 },
      { name: "Tokyo", lat: 35.6762, lon: 139.6503, hours: 48 },
      { name: "Kyoto", lat: 35.0116, lon: 135.7681, hours: 24 },
      { name: "Osaka", lat: 34.6937, lon: 135.5023, hours: 18 },
      { name: "Sydney", lat: -33.8688, lon: 151.2093, hours: 30 },
      { name: "Queenstown", lat: -45.0312, lon: 168.6626, hours: 24 },
      { name: "Banff", lat: 51.1784, lon: -115.5708, hours: 30 },
      { name: "New York", lat: 40.7128, lon: -74.006, hours: 36 },
      { name: "Ushuaia", lat: -54.8019, lon: -68.303, hours: 24 },
    ];
    const segs: Array<Record<string, unknown>> = [];
    let t = Date.parse("2026-01-05T08:00:00Z");
    for (let i = 0; i < stops.length; i++) {
      const s = stops[i];
      const stIso = new Date(t).toISOString();
      const etIso = new Date(t + s.hours * 3600000).toISOString();
      segs.push({
        startTime: stIso,
        endTime: etIso,
        visit: { topCandidate: { placeLocation: { latLng: `${s.lat}°, ${s.lon}°` } } },
      });
      t += s.hours * 3600000;
      if (i + 1 < stops.length) {
        const n = stops[i + 1];
        const travelEnd = t + 4 * 3600000;
        const pts: Array<{ point: string; time: string }> = [
          { point: `${s.lat}°, ${s.lon}°`, time: new Date(t).toISOString() },
        ];
        // Pass-by Lyon between Paris & Nice
        if (s.name === "Paris") {
          pts.push({ point: "45.7640°, 4.8357°", time: new Date(t + 2 * 3600000).toISOString() });
        }
        // Pass-by Cairo between Istanbul & Cappadocia? No, between Cappadocia & Dubai
        if (s.name === "Cappadocia") {
          pts.push({ point: "30.0444°, 31.2357°", time: new Date(t + 2 * 3600000).toISOString() });
        }
        // GPS outlier spike (Antarctica/Hawaii jump) during Bengaluru->Kochi
        if (s.name === "Bengaluru") {
          pts.push({ point: "21.3069°, -157.8583°", time: new Date(t + 60000).toISOString() });
        }
        pts.push({ point: `${n.lat}°, ${n.lon}°`, time: new Date(travelEnd).toISOString() });
        segs.push({
          startTime: new Date(t).toISOString(),
          endTime: new Date(travelEnd).toISOString(),
          timelinePath: pts,
        });
        t = travelEnd;
      }
    }
    const m = parseTimelineJson({ semanticSegments: segs }, { durationSec: 24 });
    const names = m.milestones.map((x) => x.name);
    for (const s of stops) {
      expect(names).toContain(s.name);
    }
    expect(names).not.toContain("Lyon");
    expect(names).not.toContain("Cairo");
    expect(names).not.toContain("Honolulu");

    // Banner never triggers before milestone hitFrame
    for (const ms of m.milestones) {
      if (ms.hitFrame > 0) {
        const earlyBanner = m.frames[ms.hitFrame - 1]?.banner ?? "";
        expect(earlyBanner).not.toBe(`${ms.name.toUpperCase()} REACHED`);
      }
    }
  });

  it("detects all 10 Europe stays on iOS 0-visit continuous walking timeline", () => {
    const cities = [
      { name: "London", lat: 51.5072, lon: -0.1276 },
      { name: "Paris", lat: 48.8566, lon: 2.3522 },
      { name: "Brussels", lat: 50.8503, lon: 4.3517 },
      { name: "Amsterdam", lat: 52.3676, lon: 4.9041 },
      { name: "Berlin", lat: 52.52, lon: 13.405 },
      { name: "Munich", lat: 48.1351, lon: 11.582 },
      { name: "Zurich", lat: 47.3769, lon: 8.5417 },
      { name: "Milan", lat: 45.4642, lon: 9.19 },
      { name: "Florence", lat: 43.7696, lon: 11.2558 },
      { name: "Rome", lat: 41.9028, lon: 12.4964 },
    ];
    const segs: Array<Record<string, unknown>> = [];
    let t = Date.parse("2026-04-01T08:00:00Z");
    for (let i = 0; i < cities.length; i++) {
      const c = cities[i];
      // 3 hours stationary walking/wandering inside each city (no visit objects)
      const path = [];
      for (let h = 0; h <= 3; h++) {
        path.push({
          point: `${(c.lat + h * 0.002).toFixed(4)}°, ${(c.lon + h * 0.002).toFixed(4)}°`,
          time: new Date(t + h * 3600000).toISOString(),
        });
      }
      segs.push({
        startTime: new Date(t).toISOString(),
        endTime: new Date(t + 3 * 3600000).toISOString(),
        timelinePath: path,
        activity: { topCandidate: { type: "WALKING" }, distanceMeters: 4000 },
      });
      t += 3.5 * 3600000;
      if (i + 1 < cities.length) {
        const n = cities[i + 1];
        segs.push({
          startTime: new Date(t).toISOString(),
          endTime: new Date(t + 1800000).toISOString(),
          timelinePath: [
            { point: `${c.lat}°, ${c.lon}°`, time: new Date(t).toISOString() },
            { point: `${n.lat}°, ${n.lon}°`, time: new Date(t + 1800000).toISOString() },
          ],
        });
        t += 1800000;
      }
    }
    const m = parseTimelineJson({ semanticSegments: segs }, { durationSec: 20 });
    const names = m.milestones.map((x) => x.name);
    for (const c of cities) {
      expect(names).toContain(c.name);
    }
  });

  it("detects stays on monotonic 0-visit Legacy Takeout locations export", () => {
    const stops = [
      { name: "Bengaluru", lat: 12.9716, lon: 77.5946 },
      { name: "Mysuru", lat: 12.2958, lon: 76.6394 },
      { name: "Coorg", lat: 12.4244, lon: 75.7382 },
      { name: "Mangalore", lat: 12.9141, lon: 74.856 },
      { name: "Udupi", lat: 13.3409, lon: 74.7421 },
    ];
    const locations: Array<Record<string, unknown>> = [];
    let t = Date.parse("2026-07-01T09:00:00Z");
    for (const s of stops) {
      for (let h = 0; h < 4; h++) {
        locations.push({
          latitudeE7: Math.round((s.lat + h * 0.001) * 1e7),
          longitudeE7: Math.round((s.lon + h * 0.001) * 1e7),
          timestamp: new Date(t + h * 3600000).toISOString(),
        });
      }
      t += 5 * 3600000;
    }
    const m = parseTimelineJson({ locations }, { durationSec: 15 });
    const names = m.milestones.map((x) => x.name);
    for (const s of stops) {
      expect(names).toContain(s.name);
    }
  });

  it("enriches unlisted coordinates via reverse-geocode and syncs frame banners, cityLabel, and routeHeadline", async () => {
    const segs = [
      {
        startTime: "2026-08-01T08:00:00Z",
        endTime: "2026-08-02T08:00:00Z",
        visit: { topCandidate: { placeLocation: { latLng: "48.2082°, 16.3738°" } } }, // Vienna
      },
      {
        startTime: "2026-08-02T08:00:00Z",
        endTime: "2026-08-02T11:00:00Z",
        timelinePath: [
          { point: "48.2082°, 16.3738°", time: "2026-08-02T08:00:00Z" },
          { point: "47.5622°, 13.6493°", time: "2026-08-02T11:00:00Z" },
        ],
      },
      {
        startTime: "2026-08-02T11:00:00Z",
        endTime: "2026-08-03T11:00:00Z",
        visit: { topCandidate: { placeLocation: { latLng: "47.5622°, 13.6493°" } } }, // Hallstatt (unlisted)
      },
    ];
    const m = parseTimelineJson({ semanticSegments: segs }, { durationSec: 15 });
    const unlisted = m.milestones.find((x) => x.needsGeocode);
    expect(unlisted).toBeDefined();

    const fetchSpy = vi.spyOn(globalThis, "fetch").mockResolvedValue({
      ok: true,
      json: async () => ({
        city: "Hallstatt",
        locality: "Hallstatt",
        principalSubdivision: "Upper Austria",
        countryName: "Austria",
      }),
    } as Response);

    try {
      const changed = await enrichMilestoneNames(m);
      expect(changed).toBe(true);
      expect(unlisted!.name).toBe("Hallstatt");
      expect(unlisted!.needsGeocode).toBe(false);
      expect(m.stats.routeHeadline).toBe("VIENNA → HALLSTATT");
      const hitFr = m.frames[unlisted!.hitFrame];
      expect(hitFr.banner).toBe("HALLSTATT REACHED");
      expect(hitFr.cityLabel).toBe("HALLSTATT · UPPER AUSTRIA");
    } finally {
      fetchSpy.mockRestore();
    }
  });

  it("detects guide default platform from user agent", () => {
    expect(detectTimelineGuidePlatform("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X)")).toBe("iphone");
    expect(detectTimelineGuidePlatform("Mozilla/5.0 (iPad; CPU OS 17_5 like Mac OS X)")).toBe("iphone");
    expect(detectTimelineGuidePlatform("Mozilla/5.0 (Linux; Android 15; Pixel 9)")).toBe("android");
    expect(detectTimelineGuidePlatform("Mozilla/5.0 (Windows NT 10.0; Win64; x64)")).toBe("android");
  });

  it("compacts and parses a heavy 50,000-point 25-city 365-day timeline within 2500ms and caps render vertices <= 3500", () => {
    const cities = [
      { lat: 12.9716, lon: 77.5946 },
      { lat: 18.5204, lon: 73.8567 },
      { lat: 19.076, lon: 72.8777 },
      { lat: 23.0225, lon: 72.5714 },
      { lat: 26.9124, lon: 75.7873 },
      { lat: 28.6139, lon: 77.209 },
      { lat: 27.1767, lon: 78.0081 },
      { lat: 25.3176, lon: 82.9739 },
      { lat: 22.5726, lon: 88.3639 },
      { lat: 17.385, lon: 78.4867 },
      { lat: 13.0827, lon: 80.2707 },
      { lat: 9.9312, lon: 76.2673 },
      { lat: 25.2048, lon: 55.2708 },
      { lat: 41.0082, lon: 28.9784 },
      { lat: 48.8566, lon: 2.3522 },
      { lat: 51.5072, lon: -0.1276 },
      { lat: 52.3676, lon: 4.9041 },
      { lat: 52.52, lon: 13.405 },
      { lat: 47.3769, lon: 8.5417 },
      { lat: 45.4642, lon: 9.19 },
      { lat: 41.9028, lon: 12.4964 },
      { lat: 1.3521, lon: 103.8198 },
      { lat: 13.7563, lon: 100.5018 },
      { lat: 35.6762, lon: 139.6503 },
      { lat: 37.5665, lon: 126.978 },
    ];
    const segs: Array<Record<string, unknown>> = [];
    const baseMs = Date.parse("2025-01-01T00:00:00Z");
    const stepMs = (364 * 24 * 3600 * 1000) / 50_000;
    const ptsPerLeg = Math.floor(50_000 / (cities.length - 1));
    let ptIdx = 0;

    for (let c = 0; c < cities.length - 1; c++) {
      const a = cities[c];
      const b = cities[c + 1];
      const visitStart = baseMs + ptIdx * stepMs;
      const visitEnd = visitStart + 12 * 3600 * 1000;
      segs.push({
        startTime: new Date(visitStart).toISOString(),
        endTime: new Date(visitEnd).toISOString(),
        visit: {
          topCandidate: {
            placeId: `ChIJ_MOCK_${c}`,
            probability: 0.99,
            placeLocation: { latLng: `${a.lat}°, ${a.lon}°` },
          },
          hierarchyLevel: 0,
        },
      });

      const legPath: Array<Record<string, unknown>> = [];
      for (let k = 0; k < ptsPerLeg; k++) {
        const u = k / ptsPerLeg;
        const ts = baseMs + ptIdx * stepMs;
        legPath.push({
          point: `${(a.lat + (b.lat - a.lat) * u).toFixed(5)}°, ${(a.lon + (b.lon - a.lon) * u).toFixed(5)}°`,
          time: new Date(ts).toISOString(),
        });
        ptIdx += 1;
      }
      segs.push({
        startTime: legPath[0].time,
        endTime: legPath[legPath.length - 1].time,
        timelinePath: legPath,
        activity: {
          distanceMeters: 650_000,
          topCandidate: { type: c % 4 === 0 ? "FLYING" : "IN_TRAIN", probability: 0.95 },
          start: { latLng: `${a.lat}°, ${a.lon}°` },
          end: { latLng: `${b.lat}°, ${b.lon}°` },
        },
        rawSignals: [{ wifiScan: { devicesRecords: [{ mac: 123456, rawRssi: -62 }] } }],
      });
    }

    const t0 = performance.now();
    const compact = extractCompactTimelineData({ semanticSegments: segs });
    const model = parseTimelineJson(compact, { durationSec: 24, privacyCap: true });
    const elapsedMs = performance.now() - t0;

    expect(elapsedMs).toBeLessThan(2500);
    expect(model.path.length).toBeLessThanOrEqual(3500);
    expect(model.totalFrames).toBe(795);
    expect(model.stats.totalKm).toBeGreaterThan(10_000);
    expect(model.stats.activeDays).toBeGreaterThanOrEqual(300);
    expect(model.milestones.length).toBeGreaterThanOrEqual(20);
  });
});

describe("Timeline Reel account gate, 1 free export, and Celera Premium unlimited flow", () => {
  function createMockStore(initialPlan: "free" | "pro" = "free") {
    const usage = new Map<string, TimelineUsageState>();
    let plan = initialPlan;

    const getUsage = (uid: string): TimelineUsageState => {
      if (!usage.has(uid)) usage.set(uid, { free_trial_used: false, total_exports: 0 });
      return usage.get(uid)!;
    };

    const store: BillingStore = {
      async getUserFromAuthHeader(h) {
        return h === "Bearer valid-jwt" ? { id: "user-1", email: "u@celera.cc" } : null;
      },
      async getCurrentEntitlement() {
        return { plan, pro_until: plan === "pro" ? "2027-01-01T00:00:00Z" : null };
      },
      async getLatestManageableSubscription() {
        return null;
      },
      async getSubscriptionByProviderId() {
        return null;
      },
      async upsertSubscription() {},
      async recordPaymentEventIfNew() {
        return true;
      },
      async markPaymentEventProcessed() {},
      async markPaymentEventError() {},
      async redeemPromoCode() {
        return { ok: false, pro_until: null };
      },
      async getTimelineUsage(uid) {
        return { ...getUsage(uid) };
      },
      async consumeTimelineExport(uid): Promise<TimelineConsumeResult> {
        const u = getUsage(uid);
        if (plan === "pro") {
          u.total_exports += 1;
          return { allowed: true, source: "pro", ...u, is_pro: true };
        }
        if (!u.free_trial_used) {
          u.free_trial_used = true;
          u.total_exports += 1;
          return { allowed: true, source: "free_trial", ...u, is_pro: false };
        }
        return { allowed: false, source: "paywall", ...u, is_pro: false };
      },
    };

    return { store, setPlan: (p: "free" | "pro") => (plan = p) };
  }

  it("blocks unauthenticated callers with 401, allows 1 free export, blocks 2nd until Pro, and grants Pro unlimited", async () => {
    const { store, setPlan } = createMockStore("free");

    const call = (body: Record<string, unknown>, auth = "Bearer valid-jwt") =>
      handleTimelineBilling(
        new Request("https://fn.local/timeline-billing", {
          method: "POST",
          headers: { Authorization: auth, "Content-Type": "application/json" },
          body: JSON.stringify(body),
        }),
        store,
      );

    // Unauthenticated -> 401
    const rUnauth = await call({ action: "status" }, "");
    expect(rUnauth.status).toBe(401);

    // Initial status
    const rStatus = await call({ action: "status" });
    expect(rStatus.status).toBe(200);
    expect(await rStatus.json()).toEqual({
      plan: "free",
      pro_until: null,
      free_trial_used: false,
      total_exports: 0,
    });

    // 1st export -> free trial allowed
    const r1 = await call({ action: "authorize_export" });
    expect(r1.status).toBe(200);
    expect(await r1.json()).toEqual({
      allowed: true,
      source: "free_trial",
      free_trial_used: true,
      total_exports: 1,
      is_pro: false,
    });

    // 2nd export -> 402 premium_required
    const r2 = await call({ action: "authorize_export" });
    expect(r2.status).toBe(402);
    expect(await r2.json()).toEqual({
      allowed: false,
      error: "premium_required",
      free_trial_used: true,
      total_exports: 1,
      is_pro: false,
    });

    // Celera Premium unlocks unlimited exports
    setPlan("pro");
    const rPro1 = await call({ action: "authorize_export" });
    expect(rPro1.status).toBe(200);
    expect((await rPro1.json()).source).toBe("pro");

    const rPro2 = await call({ action: "authorize_export" });
    expect(rPro2.status).toBe(200);
    expect((await rPro2.json()).total_exports).toBe(3);
  });
});
