export type TravelMode = "MOTORCYCLE" | "TRAIN" | "FLIGHT" | "FERRY" | "ROAD";

export interface PathVertex {
  lon: number;
  lat: number;
  mode: TravelMode;
}

export interface TimelineMilestone {
  name: string;
  lat: number;
  lon: number;
  dx: number;
  dy: number;
  color: string;
  hitFrame: number;
  dwellFrames: number;
  region: string;
  mode: TravelMode;
  priority: number;
  preferLeft: boolean;
  needsGeocode?: boolean;
}

export interface TimelineFrameSample {
  f: number;
  pathIdx: number;
  camLon: number;
  camLat: number;
  camZoom: number;
  padTop: number;
  padBot: number;
  finaleBoost: number;
  showBeacon: boolean;
  dateStr: string;
  monthLabel: string;
  cumKm: number;
  mode: TravelMode;
  cityLabel: string;
  banner: string;
}

export interface TimelineStats {
  totalKm: number;
  trainKm: number;
  motoKm: number;
  flightKm: number;
  flightCount: number;
  tripsCount: number;
  activeDays: number;
  minDate: string;
  maxDate: string;
  routeHeadline: string;
}

export const OUTRO_DURATION_SEC = 2.5;

export interface ParsedTimelineModel {
  title: string;
  fps: number;
  durationSec: number;
  totalFrames: number;
  journeyFrames: number;
  outroStartFrame: number;
  outroFrames: number;
  path: PathVertex[];
  milestones: TimelineMilestone[];
  frames: TimelineFrameSample[];
  stats: TimelineStats;
  overviewCenter: [number, number];
  overviewZoom: number;
}

export interface ParseOptions {
  title?: string;
  startDate?: string;
  endDate?: string;
  durationSec?: number;
  privacyCap?: boolean;
}

export interface CompactTimelineData {
  __compact: true;
  pointTs: Float64Array;
  pointLat: Float32Array;
  pointLon: Float32Array;
  pointCount: number;
  activities: RawActivity[];
  visits: RawVisit[];
  memoryWindows: Array<[number, number]>;
  memoryTripCount: number;
}

function isCompactTimelineData(v: unknown): v is CompactTimelineData {
  return Boolean(v && typeof v === "object" && (v as CompactTimelineData).__compact === true);
}

export function extractCompactTimelineData(raw: unknown): CompactTimelineData {
  let cap = 4096;
  let pointTs = new Float64Array(cap);
  let pointLat = new Float32Array(cap);
  let pointLon = new Float32Array(cap);
  let pointCount = 0;

  const pushPoint = (ts: number, lat: number, lon: number, forceKeep = false) => {
    if (!forceKeep && pointCount > 0) {
      const prevIdx = pointCount - 1;
      if (
        Math.abs(ts - pointTs[prevIdx]) < 300_000 &&
        haversineKm(pointLat[prevIdx], pointLon[prevIdx], lat, lon) < 0.15
      ) {
        return;
      }
    }
    if (pointCount >= cap) {
      const nextCap = cap * 2;
      const nextTs = new Float64Array(nextCap);
      const nextLat = new Float32Array(nextCap);
      const nextLon = new Float32Array(nextCap);
      nextTs.set(pointTs);
      nextLat.set(pointLat);
      nextLon.set(pointLon);
      pointTs = nextTs;
      pointLat = nextLat;
      pointLon = nextLon;
      cap = nextCap;
    }
    pointTs[pointCount] = ts;
    pointLat[pointCount] = lat;
    pointLon[pointCount] = lon;
    pointCount += 1;
  };

  const activities: RawActivity[] = [];
  const visits: RawVisit[] = [];
  const memoryWindows: Array<[number, number]> = [];
  let memoryTripCount = 0;

  let segments: unknown[] = [];
  if (Array.isArray(raw)) {
    segments = raw;
  } else if (raw && typeof raw === "object") {
    const obj = raw as Record<string, unknown>;
    if (Array.isArray(obj.semanticSegments)) {
      segments = obj.semanticSegments;
    } else if (Array.isArray(obj.timelineObjects)) {
      segments = obj.timelineObjects;
    } else if (Array.isArray(obj.locations)) {
      const locs = obj.locations as Array<Record<string, unknown>>;
      for (let i = 0; i < locs.length; i++) {
        const loc = locs[i];
        const ll = parseCoordObj(loc);
        const tsStr =
          typeof loc.timestamp === "string"
            ? loc.timestamp
            : typeof loc.timestampMs === "string"
              ? new Date(Number(loc.timestampMs)).toISOString()
              : "";
        const ts = Date.parse(tsStr);
        if (ll && Number.isFinite(ts)) {
          pushPoint(ts, ll[0], ll[1], i === 0 || i === locs.length - 1);
        }
      }
    }
  }

  for (let si = 0; si < segments.length; si++) {
    const item = segments[si];
    if (!item || typeof item !== "object") continue;
    const seg = item as Record<string, unknown>;
    const segStart = Date.parse(String(seg.startTime ?? ""));
    const segEnd = Date.parse(String(seg.endTime ?? ""));

    if (seg.timelineMemory) {
      memoryTripCount += 1;
      if (Number.isFinite(segStart) && Number.isFinite(segEnd)) {
        memoryWindows.push([segStart, Math.max(segStart, segEnd)]);
      }
    }

    if (Array.isArray(seg.timelinePath)) {
      const pathArr = seg.timelinePath as Array<Record<string, unknown>>;
      for (let pi = 0; pi < pathArr.length; pi++) {
        const p = pathArr[pi];
        const ll = parseLatLngString(p.point) ?? parseCoordObj(p);
        const ts = Date.parse(String(p.time ?? seg.startTime ?? ""));
        if (ll && Number.isFinite(ts)) {
          pushPoint(ts, ll[0], ll[1], pi === 0 || pi === pathArr.length - 1);
        }
      }
    }

    if (seg.activity && typeof seg.activity === "object") {
      const a = seg.activity as Record<string, unknown>;
      const top = (a.topCandidate as Record<string, unknown> | undefined) ?? {};
      const mode = mapActivityMode(top.type);
      const distKm = (typeof a.distanceMeters === "number" ? a.distanceMeters : 0) / 1000;
      const startLL = parseCoordObj(a.start);
      const endLL = parseCoordObj(a.end);
      if (Number.isFinite(segStart) && Number.isFinite(segEnd)) {
        activities.push({
          st: segStart,
          et: Math.max(segStart, segEnd),
          mode,
          distKm,
          startLL,
          endLL,
        });
      }
    } else if (seg.visit && typeof seg.visit === "object" && Number.isFinite(segStart)) {
      const v = seg.visit as Record<string, unknown>;
      const top = (v.topCandidate as Record<string, unknown> | undefined) ?? {};
      const ll = parseCoordObj(top.placeLocation);
      if (ll) {
        const etMs = Number.isFinite(segEnd) ? Math.max(segStart, segEnd) : segStart;
        visits.push({
          st: segStart,
          et: etMs,
          hours: Math.max(0, (etMs - segStart) / 3600000),
          lat: ll[0],
          lon: ll[1],
        });
        if (pointCount === 0) {
          pushPoint(segStart, ll[0], ll[1], true);
        }
      }
    }
  }

  return {
    __compact: true,
    pointTs: pointTs.subarray(0, pointCount),
    pointLat: pointLat.subarray(0, pointCount),
    pointLon: pointLon.subarray(0, pointCount),
    pointCount,
    activities,
    visits,
    memoryWindows,
    memoryTripCount,
  };
}

const MONTH_ABBR = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"];

interface CityRef {
  name: string;
  lat: number;
  lon: number;
  region: string;
}

const WORLD_CITIES: CityRef[] = [
  { name: "Bengaluru", lat: 12.9716, lon: 77.5946, region: "KARNATAKA" },
  { name: "Nandi Hills", lat: 13.3702, lon: 77.6835, region: "KARNATAKA" },
  { name: "Lepakshi", lat: 13.8027, lon: 77.6094, region: "ANDHRA PRADESH" },
  { name: "Mysuru", lat: 12.2958, lon: 76.6394, region: "KARNATAKA" },
  { name: "Coorg", lat: 12.4244, lon: 75.7382, region: "KARNATAKA" },
  { name: "Kannur", lat: 11.8745, lon: 75.3704, region: "KERALA COAST" },
  { name: "Chikmagalur", lat: 13.3161, lon: 75.7720, region: "WESTERN GHATS" },
  { name: "Kudremukh", lat: 13.2200, lon: 75.3300, region: "WESTERN GHATS" },
  { name: "Udupi", lat: 13.3409, lon: 74.7421, region: "KARNATAKA COAST" },
  { name: "Yercaud", lat: 11.7753, lon: 78.2093, region: "TAMIL NADU" },
  { name: "Kodaikanal", lat: 10.2381, lon: 77.4892, region: "TAMIL NADU" },
  { name: "Madurai", lat: 9.9252, lon: 78.1198, region: "TAMIL NADU" },
  { name: "Rameswaram", lat: 9.2876, lon: 79.3129, region: "TAMIL NADU" },
  { name: "Dhanushkodi", lat: 9.1775, lon: 79.4182, region: "LAND'S END" },
  { name: "Tiruvannamalai", lat: 12.2253, lon: 79.0747, region: "TAMIL NADU" },
  { name: "Chennai", lat: 13.0827, lon: 80.2707, region: "TAMIL NADU" },
  { name: "Hyderabad", lat: 17.3850, lon: 78.4867, region: "TELANGANA" },
  { name: "Goa", lat: 15.2993, lon: 74.1240, region: "KONKAN" },
  { name: "Pune", lat: 18.5204, lon: 73.8567, region: "MAHARASHTRA" },
  { name: "Lonavala", lat: 18.7557, lon: 73.4091, region: "MAHARASHTRA" },
  { name: "Mumbai", lat: 19.1200, lon: 72.9100, region: "MAHARASHTRA" },
  { name: "Alibaug", lat: 18.6414, lon: 72.8722, region: "KONKAN COAST" },
  { name: "Bhopal", lat: 23.2599, lon: 77.4126, region: "MADHYA PRADESH" },
  { name: "Jaipur", lat: 26.9124, lon: 75.7873, region: "RAJASTHAN" },
  { name: "Agra", lat: 27.1767, lon: 78.0081, region: "UTTAR PRADESH" },
  { name: "Delhi", lat: 28.6139, lon: 77.2090, region: "NORTH INDIA" },
  { name: "Chintamani", lat: 13.4020, lon: 78.0551, region: "KARNATAKA" },
  { name: "Mangalore", lat: 12.9141, lon: 74.8560, region: "KARNATAKA COAST" },
  { name: "Gokarna", lat: 14.5479, lon: 74.3188, region: "KARNATAKA COAST" },
  { name: "Murudeshwar", lat: 14.0940, lon: 74.4899, region: "KARNATAKA COAST" },
  { name: "Karwar", lat: 14.8185, lon: 74.1240, region: "KARNATAKA COAST" },
  { name: "Hampi", lat: 15.3350, lon: 76.4600, region: "KARNATAKA" },
  { name: "Hubli", lat: 15.3647, lon: 75.1240, region: "KARNATAKA" },
  { name: "Belgaum", lat: 15.8497, lon: 74.4977, region: "KARNATAKA" },
  { name: "Mahabaleshwar", lat: 17.9307, lon: 73.6477, region: "MAHARASHTRA" },
  { name: "Nashik", lat: 19.9975, lon: 73.7898, region: "MAHARASHTRA" },
  { name: "Shirdi", lat: 19.7645, lon: 74.4762, region: "MAHARASHTRA" },
  { name: "Aurangabad", lat: 19.8762, lon: 75.3433, region: "MAHARASHTRA" },
  { name: "Kolhapur", lat: 16.7050, lon: 74.2433, region: "MAHARASHTRA" },
  { name: "Ratnagiri", lat: 16.9902, lon: 73.3120, region: "KONKAN COAST" },
  { name: "Wayanad", lat: 11.6854, lon: 76.1320, region: "KERALA" },
  { name: "Kozhikode", lat: 11.2588, lon: 75.7804, region: "KERALA COAST" },
  { name: "Munnar", lat: 10.0889, lon: 77.0595, region: "KERALA" },
  { name: "Alleppey", lat: 9.4981, lon: 76.3388, region: "KERALA" },
  { name: "Varkala", lat: 8.7379, lon: 76.7163, region: "KERALA COAST" },
  { name: "Kanyakumari", lat: 8.0883, lon: 77.5385, region: "LAND'S END" },
  { name: "Ooty", lat: 11.4102, lon: 76.6950, region: "NILGIRIS" },
  { name: "Pondicherry", lat: 11.9416, lon: 79.8083, region: "EAST COAST" },
  { name: "Mahabalipuram", lat: 12.6208, lon: 80.1945, region: "TAMIL NADU" },
  { name: "Thanjavur", lat: 10.7870, lon: 79.1378, region: "TAMIL NADU" },
  { name: "Trichy", lat: 10.7905, lon: 78.7047, region: "TAMIL NADU" },
  { name: "Vellore", lat: 12.9165, lon: 79.1325, region: "TAMIL NADU" },
  { name: "Tirupati", lat: 13.6288, lon: 79.4192, region: "ANDHRA PRADESH" },
  { name: "Visakhapatnam", lat: 17.6868, lon: 83.2185, region: "ANDHRA PRADESH" },
  { name: "Vijayawada", lat: 16.5062, lon: 80.6480, region: "ANDHRA PRADESH" },
  { name: "Surat", lat: 21.1702, lon: 72.8311, region: "GUJARAT" },
  { name: "Vadodara", lat: 22.3072, lon: 73.1812, region: "GUJARAT" },
  { name: "Dwarka", lat: 22.2442, lon: 68.9685, region: "GUJARAT" },
  { name: "Somnath", lat: 20.8880, lon: 70.4012, region: "GUJARAT" },
  { name: "Bhuj", lat: 23.2420, lon: 69.6669, region: "KUTCH" },
  { name: "Jodhpur", lat: 26.2389, lon: 73.0243, region: "RAJASTHAN" },
  { name: "Jaisalmer", lat: 26.9157, lon: 70.9083, region: "RAJASTHAN" },
  { name: "Pushkar", lat: 26.4897, lon: 74.5511, region: "RAJASTHAN" },
  { name: "Indore", lat: 22.7196, lon: 75.8577, region: "MADHYA PRADESH" },
  { name: "Ujjain", lat: 23.1765, lon: 75.7885, region: "MADHYA PRADESH" },
  { name: "Gwalior", lat: 26.2183, lon: 78.1828, region: "MADHYA PRADESH" },
  { name: "Nagpur", lat: 21.1458, lon: 79.0882, region: "MAHARASHTRA" },
  { name: "Bhubaneswar", lat: 20.2961, lon: 85.8245, region: "ODISHA" },
  { name: "Puri", lat: 19.8135, lon: 85.8312, region: "ODISHA" },
  { name: "Darjeeling", lat: 27.0410, lon: 88.2663, region: "WEST BENGAL" },
  { name: "Gangtok", lat: 27.3389, lon: 88.6065, region: "SIKKIM" },
  { name: "Shillong", lat: 25.5788, lon: 91.8933, region: "MEGHALAYA" },
  { name: "Amritsar", lat: 31.6340, lon: 74.8723, region: "PUNJAB" },
  { name: "Dharamshala", lat: 32.2190, lon: 76.3234, region: "HIMACHAL" },
  { name: "Srinagar", lat: 34.0837, lon: 74.7973, region: "KASHMIR" },
  { name: "Haridwar", lat: 29.9457, lon: 78.1642, region: "UTTARAKHAND" },
  { name: "Mussoorie", lat: 30.4598, lon: 78.0644, region: "UTTARAKHAND" },
  { name: "Nainital", lat: 29.3919, lon: 79.4542, region: "UTTARAKHAND" },
  { name: "Ayodhya", lat: 26.7922, lon: 82.1998, region: "UTTAR PRADESH" },
  { name: "Prayagraj", lat: 25.4358, lon: 81.8463, region: "UTTAR PRADESH" },
  { name: "Patna", lat: 25.5941, lon: 85.1376, region: "BIHAR" },
  { name: "Ranchi", lat: 23.3441, lon: 85.3096, region: "JHARKHAND" },
  { name: "Port Blair", lat: 11.6234, lon: 92.7265, region: "ANDAMAN" },
  { name: "Kolkata", lat: 22.5726, lon: 88.3639, region: "WEST BENGAL" },
  { name: "Kochi", lat: 9.9312, lon: 76.2673, region: "KERALA" },
  { name: "London", lat: 51.5072, lon: -0.1276, region: "UK" },
  { name: "Paris", lat: 48.8566, lon: 2.3522, region: "FRANCE" },
  { name: "Lyon", lat: 45.7640, lon: 4.8357, region: "FRANCE" },
  { name: "Zurich", lat: 47.3769, lon: 8.5417, region: "SWITZERLAND" },
  { name: "Geneva", lat: 46.2044, lon: 6.1432, region: "SWITZERLAND" },
  { name: "Milan", lat: 45.4642, lon: 9.1900, region: "ITALY" },
  { name: "Rome", lat: 41.9028, lon: 12.4964, region: "ITALY" },
  { name: "Venice", lat: 45.4408, lon: 12.3155, region: "ITALY" },
  { name: "Florence", lat: 43.7696, lon: 11.2558, region: "ITALY" },
  { name: "Munich", lat: 48.1351, lon: 11.5820, region: "GERMANY" },
  { name: "Berlin", lat: 52.5200, lon: 13.4050, region: "GERMANY" },
  { name: "Amsterdam", lat: 52.3676, lon: 4.9041, region: "NETHERLANDS" },
  { name: "Brussels", lat: 50.8503, lon: 4.3517, region: "BELGIUM" },
  { name: "Madrid", lat: 40.4168, lon: -3.7038, region: "SPAIN" },
  { name: "Barcelona", lat: 41.3874, lon: 2.1686, region: "SPAIN" },
  { name: "Vienna", lat: 48.2082, lon: 16.3738, region: "AUSTRIA" },
  { name: "Prague", lat: 50.0755, lon: 14.4378, region: "CZECHIA" },
  { name: "Lisbon", lat: 38.7223, lon: -9.1393, region: "PORTUGAL" },
  { name: "New York", lat: 40.7128, lon: -74.006, region: "USA" },
  { name: "San Francisco", lat: 37.7749, lon: -122.4194, region: "USA" },
  { name: "Los Angeles", lat: 34.0522, lon: -118.2437, region: "USA" },
  { name: "Chicago", lat: 41.8781, lon: -87.6298, region: "USA" },
  { name: "Seattle", lat: 47.6062, lon: -122.3321, region: "USA" },
  { name: "Austin", lat: 30.2672, lon: -97.7431, region: "USA" },
  { name: "Miami", lat: 25.7617, lon: -80.1918, region: "USA" },
  { name: "Toronto", lat: 43.6532, lon: -79.3832, region: "CANADA" },
  { name: "Tokyo", lat: 35.6762, lon: 139.6503, region: "JAPAN" },
  { name: "Kyoto", lat: 35.0116, lon: 135.7681, region: "JAPAN" },
  { name: "Osaka", lat: 34.6937, lon: 135.5023, region: "JAPAN" },
  { name: "Seoul", lat: 37.5665, lon: 126.9780, region: "SOUTH KOREA" },
  { name: "Sydney", lat: -33.8688, lon: 151.2093, region: "AUSTRALIA" },
  { name: "Melbourne", lat: -37.8136, lon: 144.9631, region: "AUSTRALIA" },
  { name: "Singapore", lat: 1.3521, lon: 103.8198, region: "SINGAPORE" },
  { name: "Dubai", lat: 25.2048, lon: 55.2708, region: "UAE" },
  { name: "Bangkok", lat: 13.7563, lon: 100.5018, region: "THAILAND" },
  { name: "Naples", lat: 40.8518, lon: 14.2681, region: "ITALY" },
  { name: "Amalfi Coast", lat: 40.6333, lon: 14.6029, region: "ITALY" },
  { name: "Santorini", lat: 36.3932, lon: 25.4615, region: "GREECE" },
  { name: "Athens", lat: 37.9838, lon: 23.7275, region: "GREECE" },
  { name: "Washington DC", lat: 38.9072, lon: -77.0369, region: "USA" },
  { name: "Key West", lat: 24.5551, lon: -81.7800, region: "USA" },
  { name: "Cozumel", lat: 20.4230, lon: -86.9223, region: "MEXICO" },
  { name: "Cartagena", lat: 10.3910, lon: -75.4794, region: "COLOMBIA" },
  { name: "Lima", lat: -12.0464, lon: -77.0428, region: "PERU" },
  { name: "Cusco", lat: -13.5319, lon: -71.9675, region: "PERU" },
  { name: "Machu Picchu", lat: -13.1631, lon: -72.5450, region: "PERU" },
  { name: "Rio de Janeiro", lat: -22.9068, lon: -43.1729, region: "BRAZIL" },
  { name: "Buenos Aires", lat: -34.6037, lon: -58.3816, region: "ARGENTINA" },
  { name: "Montevideo", lat: -34.9011, lon: -56.1645, region: "URUGUAY" },
  { name: "Cape Town", lat: -33.9249, lon: 18.4241, region: "SOUTH AFRICA" },
  { name: "Mt. Fuji", lat: 35.3606, lon: 138.7274, region: "JAPAN" },
  { name: "Hiroshima", lat: 34.3853, lon: 132.4553, region: "JAPAN" },
  { name: "Ahmedabad", lat: 23.0225, lon: 72.5714, region: "GUJARAT" },
  { name: "Udaipur", lat: 24.5854, lon: 73.7125, region: "RAJASTHAN" },
  { name: "Varanasi", lat: 25.3176, lon: 82.9739, region: "UTTAR PRADESH" },
  { name: "Lucknow", lat: 26.8467, lon: 80.9462, region: "UTTAR PRADESH" },
  { name: "Chandigarh", lat: 30.7333, lon: 76.7794, region: "NORTH INDIA" },
  { name: "Shimla", lat: 31.1048, lon: 77.1734, region: "HIMACHAL" },
  { name: "Manali", lat: 32.2432, lon: 77.1892, region: "HIMACHAL" },
  { name: "Leh", lat: 34.1526, lon: 77.5771, region: "LADAKH" },
  { name: "Rishikesh", lat: 30.0869, lon: 78.2676, region: "UTTARAKHAND" },
  { name: "Coimbatore", lat: 11.0168, lon: 76.9558, region: "TAMIL NADU" },
  { name: "Thiruvananthapuram", lat: 8.5241, lon: 76.9366, region: "KERALA" },
  { name: "Guwahati", lat: 26.1445, lon: 91.7362, region: "ASSAM" },
  { name: "Reykjavik", lat: 64.1466, lon: -21.9426, region: "ICELAND" },
  { name: "Banff", lat: 51.1784, lon: -115.5708, region: "CANADA" },
  { name: "Dubrovnik", lat: 42.6507, lon: 18.0944, region: "CROATIA" },
  { name: "Zermatt", lat: 46.0207, lon: 7.7491, region: "SWITZERLAND" },
  { name: "Interlaken", lat: 46.6863, lon: 7.8632, region: "SWITZERLAND" },
  { name: "Ubud", lat: -8.5069, lon: 115.2625, region: "BALI" },
  { name: "Queenstown", lat: -45.0312, lon: 168.6626, region: "NEW ZEALAND" },
  { name: "Auckland", lat: -36.8509, lon: 174.7645, region: "NEW ZEALAND" },
  { name: "Ushuaia", lat: -54.8019, lon: -68.3030, region: "ARGENTINA" },
  { name: "Cairo", lat: 30.0444, lon: 31.2357, region: "EGYPT" },
  { name: "Marrakech", lat: 31.6295, lon: -7.9811, region: "MOROCCO" },
  { name: "Istanbul", lat: 41.0082, lon: 28.9784, region: "TURKEY" },
  { name: "Cappadocia", lat: 38.6431, lon: 34.8289, region: "TURKEY" },
  { name: "Hong Kong", lat: 22.3193, lon: 114.1694, region: "HONG KONG" },
  { name: "Taipei", lat: 25.0330, lon: 121.5654, region: "TAIWAN" },
  { name: "Hanoi", lat: 21.0278, lon: 105.8342, region: "VIETNAM" },
  { name: "Ho Chi Minh City", lat: 10.8231, lon: 106.6297, region: "VIETNAM" },
  { name: "Phuket", lat: 7.8804, lon: 98.3923, region: "THAILAND" },
  { name: "Chiang Mai", lat: 18.7883, lon: 98.9853, region: "THAILAND" },
  { name: "Kuala Lumpur", lat: 3.1390, lon: 101.6869, region: "MALAYSIA" },
  { name: "Vancouver", lat: 49.2827, lon: -123.1207, region: "CANADA" },
  { name: "Montreal", lat: 45.5017, lon: -73.5673, region: "CANADA" },
  { name: "Boston", lat: 42.3601, lon: -71.0589, region: "USA" },
  { name: "Las Vegas", lat: 36.1699, lon: -115.1398, region: "USA" },
  { name: "Honolulu", lat: 21.3069, lon: -157.8583, region: "USA" },
  { name: "Mexico City", lat: 19.4326, lon: -99.1332, region: "MEXICO" },
  { name: "Cancun", lat: 21.1619, lon: -86.8515, region: "MEXICO" },
  { name: "Santiago", lat: -33.4489, lon: -70.6693, region: "CHILE" },
  { name: "Bogota", lat: 4.7110, lon: -74.0721, region: "COLOMBIA" },
  { name: "Edinburgh", lat: 55.9533, lon: -3.1883, region: "UK" },
  { name: "Dublin", lat: 53.3498, lon: -6.2603, region: "IRELAND" },
  { name: "Stockholm", lat: 59.3293, lon: 18.0686, region: "SWEDEN" },
  { name: "Oslo", lat: 59.9139, lon: 10.7522, region: "NORWAY" },
  { name: "Copenhagen", lat: 55.6761, lon: 12.5683, region: "DENMARK" },
  { name: "Nice", lat: 43.7102, lon: 7.2620, region: "FRANCE" },
  { name: "Budapest", lat: 47.4979, lon: 19.0402, region: "HUNGARY" },
  { name: "Seville", lat: 37.3891, lon: -5.9845, region: "SPAIN" },
  { name: "Porto", lat: 41.1579, lon: -8.6291, region: "PORTUGAL" },
  { name: "Kalyan", lat: 19.2403, lon: 73.1305, region: "MAHARASHTRA" },
  { name: "Tumakuru", lat: 13.3379, lon: 77.1173, region: "KARNATAKA" },
];

const MODE_COLORS: Record<TravelMode, string> = {
  MOTORCYCLE: "#FF2E7E",
  TRAIN: "#FB923C",
  FLIGHT: "#38BDF8",
  FERRY: "#FACC15",
  ROAD: "#FF2E7E",
};

function haversineKm(lat1: number, lon1: number, lat2: number, lon2: number): number {
  const R = 6371;
  const p1 = (lat1 * Math.PI) / 180;
  const p2 = (lat2 * Math.PI) / 180;
  const dp = ((lat2 - lat1) * Math.PI) / 180;
  const dl = ((lon2 - lon1) * Math.PI) / 180;
  const a = Math.sin(dp / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(Math.min(1, a)));
}

function parseLatLngString(raw: unknown): [number, number] | null {
  if (typeof raw !== "string") return null;
  const cleaned = raw.replace(/°/g, "").replace(/^geo:/i, "").trim();
  const parts = cleaned.split(",").map((s) => Number(s.trim()));
  if (parts.length < 2 || !Number.isFinite(parts[0]) || !Number.isFinite(parts[1])) {
    return null;
  }
  const [lat, lon] = parts;
  if (lat < -90 || lat > 90 || lon < -180 || lon > 180) return null;
  return [lat, lon];
}

function parseCoordObj(obj: unknown): [number, number] | null {
  if (!obj || typeof obj !== "object") return null;
  const o = obj as Record<string, unknown>;
  if (typeof o.latLng === "string") return parseLatLngString(o.latLng);
  if (typeof o.latitudeE7 === "number" && typeof o.longitudeE7 === "number") {
    return [o.latitudeE7 / 1e7, o.longitudeE7 / 1e7];
  }
  if (typeof o.lat === "number" && typeof o.lng === "number") {
    return [o.lat, o.lng];
  }
  return null;
}

function mapActivityMode(rawType: unknown): TravelMode {
  const t = typeof rawType === "string" ? rawType.toUpperCase() : "";
  if (t.includes("FLY")) return "FLIGHT";
  if (t.includes("TRAIN") || t.includes("SUBWAY") || t.includes("TRAM") || t.includes("RAIL")) {
    return "TRAIN";
  }
  if (t.includes("FERRY") || t.includes("BOAT")) return "FERRY";
  if (t.includes("PASSENGER_VEHICLE") || t.includes("CAR") || t.includes("BUS")) return "ROAD";
  return "MOTORCYCLE";
}

function nearestCity(lat: number, lon: number): { name: string; region: string; distKm: number } {
  let best = WORLD_CITIES[0];
  let bestDist = Infinity;
  for (const c of WORLD_CITIES) {
    const d = haversineKm(lat, lon, c.lat, c.lon);
    if (d < bestDist) {
      bestDist = d;
      best = c;
    }
  }
  return { name: best.name, region: best.region, distKm: bestDist };
}

function easeInOutCubic(x: number): number {
  return x < 0.5 ? 4 * x * x * x : 1 - ((-2 * x + 2) ** 3) / 2;
}

function formatDateLabels(tsMs: number): { dateStr: string; monthLabel: string; isoDate: string } {
  const d = new Date(tsMs);
  const m = d.getUTCMonth();
  const day = String(d.getUTCDate()).padStart(2, "0");
  const yr = d.getUTCFullYear();
  const isoDate = d.toISOString().slice(0, 10);
  return {
    dateStr: `${MONTH_ABBR[m]} ${day}`,
    monthLabel: `${MONTH_ABBR[m]} ${yr}`,
    isoDate,
  };
}

interface RawPoint {
  ts: number;
  lat: number;
  lon: number;
  forcedMode?: TravelMode;
}

interface RawActivity {
  st: number;
  et: number;
  mode: TravelMode;
  distKm: number;
  startLL: [number, number] | null;
  endLL: [number, number] | null;
}

interface RawVisit {
  st: number;
  et: number;
  hours: number;
  lat: number;
  lon: number;
}

function mercYNorm(lat: number): number {
  const clamped = Math.max(-85.0511, Math.min(85.0511, lat));
  const rad = (clamped * Math.PI) / 180;
  return 0.5 - Math.log(Math.tan(Math.PI / 4 + rad / 2)) / (2 * Math.PI);
}

function invMercYNorm(yNorm: number): number {
  return (2 * (Math.atan(Math.exp((0.5 - yNorm) * 2 * Math.PI)) - Math.PI / 4) * 180) / Math.PI;
}

export function parseTimelineJson(raw: unknown, opts: ParseOptions = {}): ParsedTimelineModel {
  const contentDurationSec = Math.max(12, Math.min(60, opts.durationSec ?? 24));
  const fps = 30;
  const contentFrames = Math.round(contentDurationSec * fps);
  const journeyFrames = Math.round(contentFrames * 0.78);
  const zoomoutFrames = Math.round(contentFrames * 0.08);
  const outroFrames = Math.round(OUTRO_DURATION_SEC * fps);
  const outroStartFrame = contentFrames;
  const totalFrames = contentFrames + outroFrames;
  const durationSec = Number((totalFrames / fps).toFixed(1));
  const privacyCap = opts.privacyCap ?? true;
  const maxZoomAllowed = privacyCap ? 7.8 : 10.5;

  // 1. Normalize via compact typed-array extractor (drops raw JSON bloat immediately)
  const compact = isCompactTimelineData(raw) ? raw : extractCompactTimelineData(raw);
  const rawPoints: RawPoint[] = new Array(compact.pointCount);
  for (let i = 0; i < compact.pointCount; i++) {
    rawPoints[i] = {
      ts: compact.pointTs[i],
      lat: compact.pointLat[i],
      lon: compact.pointLon[i],
    };
  }
  const activities = compact.activities;
  const rawVisits = compact.visits;
  const memoryWindows = compact.memoryWindows;
  const memoryTripCount = compact.memoryTripCount;

  // Fallback if only activities existed
  if (rawPoints.length === 0 && activities.length > 0) {
    for (const a of activities) {
      if (a.startLL) rawPoints.push({ ts: a.st, lat: a.startLL[0], lon: a.startLL[1], forcedMode: a.mode });
      if (a.endLL) rawPoints.push({ ts: a.et, lat: a.endLL[0], lon: a.endLL[1], forcedMode: a.mode });
    }
  }

  if (rawPoints.length < 2) {
    throw new Error("No valid GPS path points found in this Timeline JSON file.");
  }

  rawPoints.sort((a, b) => a.ts - b.ts);
  activities.sort((a, b) => a.st - b.st);

  const filterStartMs = opts.startDate ? Date.parse(`${opts.startDate}T00:00:00Z`) : -Infinity;
  const filterEndMs = opts.endDate ? Date.parse(`${opts.endDate}T23:59:59Z`) : Infinity;

  const filteredRaw = rawPoints.filter((p) => p.ts >= filterStartMs && p.ts <= filterEndMs);
  const filteredActs = activities.filter((a) => a.et >= filterStartMs && a.st <= filterEndMs);
  const filteredVisits = rawVisits.filter((v) => v.et >= filterStartMs && v.st <= filterEndMs);
  const filteredMemories = memoryWindows.filter(([ms, me]) => me >= filterStartMs && ms <= filterEndMs);
  const activeRaw = filteredRaw.length >= 2 ? filteredRaw : rawPoints;
  const activeActs = filteredRaw.length >= 2 ? filteredActs : activities;
  const activeVisits = filteredRaw.length >= 2 ? filteredVisits : rawVisits;
  const activeMemories = filteredRaw.length >= 2 ? filteredMemories : memoryWindows;
  const activeMinDate = new Date(activeRaw[0].ts).toISOString().slice(0, 10);
  const activeMaxDate = new Date(activeRaw[activeRaw.length - 1].ts).toISOString().slice(0, 10);

  // 2. Conservative GPS outlier filter (drop isolated >100km >1200km/h out-and-back spikes)
  const cleaned: RawPoint[] = [];
  for (let i = 0; i < activeRaw.length; i++) {
    const pt = activeRaw[i];
    if (cleaned.length > 0 && i < activeRaw.length - 1) {
      const prev = cleaned[cleaned.length - 1];
      const next = activeRaw[i + 1];
      const d1 = haversineKm(prev.lat, prev.lon, pt.lat, pt.lon);
      const d2 = haversineKm(pt.lat, pt.lon, next.lat, next.lon);
      const dd = haversineKm(prev.lat, prev.lon, next.lat, next.lon);
      const dt1 = Math.max(0.01, (pt.ts - prev.ts) / 3600000);
      const dt2 = Math.max(0.01, (next.ts - pt.ts) / 3600000);
      if (
        d1 > 80 &&
        d2 > 80 &&
        ((dd < 50 && (d1 / dt1 > 1200 || d2 / dt2 > 1200)) || (d1 / dt1 > 1500 && d2 / dt2 > 1500))
      ) {
        continue;
      }
    }
    cleaned.push(pt);
  }

  // 3. Inject curved great-circle arcs for FLYING and ferries (linear sweep, no O(N*F))
  const flights = activeActs.filter((a) => a.mode === "FLIGHT" && a.startLL && a.endLL);
  const ferries = activeActs.filter((a) => a.mode === "FERRY" && a.startLL && a.endLL);

  const baseEvents: RawPoint[] = [];
  let flPtr = 0;
  for (let i = 0; i < cleaned.length; i++) {
    const p = cleaned[i];
    while (flPtr < flights.length && flights[flPtr].et < p.ts) flPtr++;
    if (flPtr < flights.length && p.ts >= flights[flPtr].st && p.ts <= flights[flPtr].et) {
      continue;
    }
    baseEvents.push(p);
  }

  flights.forEach((fl, idx) => {
    const sll = fl.startLL!;
    const ell = fl.endLL!;
    const dir = idx % 2 === 0 ? 1 : -1;
    const mag = (0.28 + 0.14 * Math.floor(idx / 2)) * dir;
    const dlat = ell[0] - sll[0];
    const dlon = ell[1] - sll[1];
    const norm = Math.hypot(dlat, dlon) || 1;
    const pLat = -dlon / norm;
    const pLon = dlat / norm;
    const steps = 36;
    for (let k = 0; k <= steps; k++) {
      const u = k / steps;
      baseEvents.push({
        ts: fl.st + u * (fl.et - fl.st),
        lat: sll[0] + u * dlat + Math.sin(Math.PI * u) * mag * pLat,
        lon: sll[1] + u * dlon + Math.sin(Math.PI * u) * mag * pLon,
        forcedMode: "FLIGHT",
      });
    }
  });

  ferries.forEach((fe) => {
    const sll = fe.startLL!;
    const ell = fe.endLL!;
    for (let k = 0; k <= 8; k++) {
      const u = k / 8;
      baseEvents.push({
        ts: fe.st + u * (fe.et - fe.st),
        lat: sll[0] + u * (ell[0] - sll[0]),
        lon: sll[1] + u * (ell[1] - sll[1]),
        forcedMode: "FERRY",
      });
    }
  });

  baseEvents.sort((a, b) => a.ts - b.ts);

  // 4. Mode tagging + gap interpolation (>18km non-flight) + micro-jitter simplification
  let actPtr = 0;
  const tagged: Array<{ ts: number; lat: number; lon: number; mode: TravelMode }> = [];
  for (const ev of baseEvents) {
    let mode = ev.forcedMode;
    if (!mode) {
      while (actPtr < activeActs.length && activeActs[actPtr].et < ev.ts) actPtr++;
      if (
        actPtr < activeActs.length &&
        activeActs[actPtr].st <= ev.ts &&
        ev.ts <= activeActs[actPtr].et
      ) {
        mode = activeActs[actPtr].mode;
      } else {
        mode = "MOTORCYCLE";
      }
    }
    tagged.push({ ts: ev.ts, lat: ev.lat, lon: ev.lon, mode });
  }

  const dense: typeof tagged = [tagged[0]];
  for (let i = 1; i < tagged.length; i++) {
    const prev = dense[dense.length - 1];
    const cur = tagged[i];
    const d = haversineKm(prev.lat, prev.lon, cur.lat, cur.lon);
    if (d > 18 && cur.mode !== "FLIGHT") {
      const steps = Math.max(2, Math.ceil(d / 12));
      for (let s = 1; s < steps; s++) {
        const u = s / steps;
        dense.push({
          ts: prev.ts + u * (cur.ts - prev.ts),
          lat: prev.lat + u * (cur.lat - prev.lat),
          lon: prev.lon + u * (cur.lon - prev.lon),
          mode: cur.mode,
        });
      }
    }
    dense.push(cur);
  }

  let pts: typeof tagged = [dense[0]];
  for (let i = 1; i < dense.length; i++) {
    const prev = pts[pts.length - 1];
    const cur = dense[i];
    const d = haversineKm(prev.lat, prev.lon, cur.lat, cur.lon);
    if (d < 0.3 && cur.mode === prev.mode && cur.ts - prev.ts < 1200000 && i < dense.length - 1) {
      continue;
    }
    pts.push(cur);
  }

  // 5. Compute authoritative stats before vertex thinning
  let rawPathKm = 0;
  let actTotalKm = 0;
  let trainKm = 0;
  let motoKm = 0;
  let flightKm = 0;
  for (const a of activeActs) {
    actTotalKm += a.distKm;
    if (a.mode === "TRAIN") trainKm += a.distKm;
    else if (a.mode === "MOTORCYCLE") motoKm += a.distKm;
    else if (a.mode === "FLIGHT") flightKm += a.distKm;
  }
  for (let i = 1; i < pts.length; i++) {
    const d = haversineKm(pts[i - 1].lat, pts[i - 1].lon, pts[i].lat, pts[i].lon);
    rawPathKm += d;
    if (actTotalKm <= 10) {
      if (pts[i].mode === "TRAIN") trainKm += d;
      else if (pts[i].mode === "FLIGHT") flightKm += d;
      else motoKm += d;
    }
  }
  const authTotalKm = Math.round(actTotalKm > 10 ? actTotalKm : rawPathKm || 1);

  const activeDaysSet = new Set<string>();
  for (let i = 0; i < activeRaw.length; i++) {
    activeDaysSet.add(new Date(activeRaw[i].ts).toISOString().slice(0, 10));
  }

  // Progressive radial-distance vertex thinning for heavy timelines (cap <= 3500 vertices)
  const MAX_RENDER_VERTICES = 3500;
  if (pts.length > MAX_RENDER_VERTICES) {
    let tolKm = 0.6;
    for (let pass = 0; pass < 12 && pts.length > MAX_RENDER_VERTICES; pass++) {
      const thinned: typeof tagged = [pts[0]];
      for (let i = 1; i < pts.length - 1; i++) {
        const prev = thinned[thinned.length - 1];
        const cur = pts[i];
        const keep =
          cur.mode !== prev.mode ||
          cur.mode === "FLIGHT" ||
          cur.mode === "FERRY" ||
          cur.ts - pts[i - 1].ts >= 3_600_000 ||
          pts[i + 1].ts - cur.ts >= 3_600_000 ||
          haversineKm(prev.lat, prev.lon, cur.lat, cur.lon) >= tolKm;
        if (keep) thinned.push(cur);
      }
      thinned.push(pts[pts.length - 1]);
      pts = thinned;
      tolKm *= 1.45;
    }
    if (pts.length > MAX_RENDER_VERTICES) {
      const step = Math.ceil(pts.length / MAX_RENDER_VERTICES);
      const strided: typeof tagged = [pts[0]];
      for (let i = 1; i < pts.length - 1; i++) {
        const prev = strided[strided.length - 1];
        const cur = pts[i];
        if (cur.mode !== prev.mode || i % step === 0) {
          strided.push(cur);
        }
      }
      strided.push(pts[pts.length - 1]);
      pts = strided;
    }
  }

  // Distance-weighted timeline on render vertices
  const nPts = pts.length;
  const cumW = new Float64Array(nPts);
  const cumRawKm = new Float64Array(nPts);
  for (let i = 1; i < nPts; i++) {
    const d = haversineKm(pts[i - 1].lat, pts[i - 1].lon, pts[i].lat, pts[i].lon);
    const dtH = Math.min(4, Math.max(0, (pts[i].ts - pts[i - 1].ts) / 3600000));
    const w = 0.012 * dtH + 0.85 * Math.sqrt(Math.max(0.01, d));
    cumW[i] = cumW[i - 1] + w;
    cumRawKm[i] = cumRawKm[i - 1] + d;
  }
  const totalPathKm = cumRawKm[nPts - 1] || 1;

  // 6. Extract ALL real visited places & trip endpoints (no 10-city cap, no 55km cross-city suppression)
  const totalW = cumW[nPts - 1] || 1;
  const findBestPathIdx = (ts: number, lat: number, lon: number): number => {
    const winMs = 18 * 3600 * 1000;
    let lo = 0;
    let hi = nPts - 1;
    const minTs = ts - winMs;
    while (lo < hi) {
      const mid = (lo + hi) >> 1;
      if (pts[mid].ts < minTs) lo = mid + 1;
      else hi = mid;
    }
    let bestIdx = -1;
    let bestScore = Infinity;
    const maxTs = ts + winMs;
    for (let i = lo; i < nPts; i++) {
      if (pts[i].ts > maxTs) break;
      const dt = Math.abs(pts[i].ts - ts);
      const sc = haversineKm(pts[i].lat, pts[i].lon, lat, lon) + dt / (3600000 * 4);
      if (sc < bestScore) {
        bestScore = sc;
        bestIdx = i;
      }
    }
    if (bestIdx >= 0) return bestIdx;
    for (let i = 0; i < nPts; i++) {
      const sc = haversineKm(pts[i].lat, pts[i].lon, lat, lon) + Math.abs(pts[i].ts - ts) / (3600000 * 24);
      if (sc < bestScore) {
        bestScore = sc;
        bestIdx = i;
      }
    }
    return Math.max(0, bestIdx);
  };

  interface RawStopEvent {
    ts: number;
    lat: number;
    lon: number;
    hours: number;
    isEndpoint: boolean;
  }
  const rawStopEvents: RawStopEvent[] = [
    { ts: pts[0].ts, lat: pts[0].lat, lon: pts[0].lon, hours: 24, isEndpoint: true },
  ];

  if (activeVisits.length > 0) {
    const sortedVisits = [...activeVisits].sort((a, b) => a.st - b.st);
    const stays: Array<{ st: number; et: number; hours: number; lat: number; lon: number }> = [];
    for (const v of sortedVisits) {
      let merged = false;
      for (let k = stays.length - 1; k >= Math.max(0, stays.length - 8); k--) {
        const cl = stays[k];
        if (v.st - cl.et < 36 * 3600 * 1000 && haversineKm(cl.lat, cl.lon, v.lat, v.lon) < 10) {
          const w = cl.hours + v.hours;
          if (w > 0) {
            cl.lat = (cl.lat * cl.hours + v.lat * v.hours) / w;
            cl.lon = (cl.lon * cl.hours + v.lon * v.hours) / w;
          }
          cl.hours = w;
          cl.et = Math.max(cl.et, v.et);
          merged = true;
          break;
        }
      }
      if (!merged) {
        stays.push({ st: v.st, et: v.et, hours: v.hours, lat: v.lat, lon: v.lon });
      }
    }
    for (const cl of stays) {
      if (cl.hours >= 1.5) {
        rawStopEvents.push({
          ts: cl.st,
          lat: cl.lat,
          lon: cl.lon,
          hours: cl.hours,
          isEndpoint: cl.hours >= 12,
        });
      }
    }

    // Furthest endpoint of each timelineMemory trip
    for (const [mst, met] of activeMemories) {
      let apex: typeof pts[number] | null = null;
      let maxD = 0;
      for (const p of pts) {
        if (p.ts >= mst && p.ts <= met) {
          const d = haversineKm(p.lat, p.lon, pts[0].lat, pts[0].lon);
          if (d > maxD) {
            maxD = d;
            apex = p;
          }
        }
      }
      if (apex && maxD > 35) {
        rawStopEvents.push({ ts: apex.ts, lat: apex.lat, lon: apex.lon, hours: 3.0, isEndpoint: true });
      }
    }

    // Unlogged turnaround peaks across populated 6-hour buckets (when no timelineMemory windows exist)
    if (activeMemories.length === 0) {
      const buckets = new Map<number, { pt: typeof pts[number]; dist: number }>();
      const sixH = 6 * 3600 * 1000;
      for (const p of pts) {
        const b = Math.floor(p.ts / sixH);
        const d = haversineKm(p.lat, p.lon, pts[0].lat, pts[0].lon);
        const ex = buckets.get(b);
        if (!ex || d > ex.dist) buckets.set(b, { pt: p, dist: d });
      }
      const bList = Array.from(buckets.entries())
        .sort((a, b) => a[0] - b[0])
        .map((e) => e[1]);
      for (let bi = 1; bi < bList.length - 1; bi++) {
        const cur = bList[bi];
        if (cur.dist <= 60) continue;
        if (cur.dist - bList[bi - 1].dist >= 35 && cur.dist - bList[bi + 1].dist >= 35) {
          const covered = rawStopEvents.some(
            (ev) => Math.abs(ev.ts - cur.pt.ts) < 24 * 3600 * 1000 && haversineKm(ev.lat, ev.lon, cur.pt.lat, cur.pt.lon) < 22,
          );
          if (!covered) {
            rawStopEvents.push({ ts: cur.pt.ts, lat: cur.pt.lat, lon: cur.pt.lon, hours: 2.5, isEndpoint: true });
          }
        }
      }
    }
  } else {
    // Fallback for path-only / Takeout / synthetic timelines
    let stayStart = 0;
    let stayAnchorLat = pts[0].lat;
    let stayAnchorLon = pts[0].lon;
    let staySumLat = pts[0].lat;
    let staySumLon = pts[0].lon;
    let stayCount = 1;
    for (let i = 1; i < nPts; i++) {
      if (haversineKm(stayAnchorLat, stayAnchorLon, pts[i].lat, pts[i].lon) <= 12) {
        staySumLat += pts[i].lat;
        staySumLon += pts[i].lon;
        stayCount += 1;
      } else {
        const durMs = pts[i - 1].ts - pts[stayStart].ts;
        if (durMs >= 1.5 * 3600 * 1000) {
          const hrs = durMs / 3600000;
          rawStopEvents.push({
            ts: pts[stayStart].ts,
            lat: staySumLat / stayCount,
            lon: staySumLon / stayCount,
            hours: hrs,
            isEndpoint: hrs >= 12,
          });
        }
        stayStart = i;
        stayAnchorLat = pts[i].lat;
        stayAnchorLon = pts[i].lon;
        staySumLat = pts[i].lat;
        staySumLon = pts[i].lon;
        stayCount = 1;
      }
    }
    const tailDurMs = pts[nPts - 1].ts - pts[stayStart].ts;
    if (tailDurMs >= 1.5 * 3600 * 1000) {
      const hrs = tailDurMs / 3600000;
      rawStopEvents.push({
        ts: pts[stayStart].ts,
        lat: staySumLat / stayCount,
        lon: staySumLon / stayCount,
        hours: hrs,
        isEndpoint: hrs >= 12,
      });
    }

    for (let i = 0; i < activeActs.length; i++) {
      const a = activeActs[i];
      const nextGapH = i + 1 < activeActs.length ? (activeActs[i + 1].st - a.et) / 3600000 : 4;
      const keep = a.mode === "FLIGHT" || a.mode === "FERRY" || nextGapH >= 1.2 || activeActs.length <= 15;
      if (keep) {
        if (a.startLL) rawStopEvents.push({ ts: a.st, lat: a.startLL[0], lon: a.startLL[1], hours: 2.0, isEndpoint: true });
        if (a.endLL) rawStopEvents.push({ ts: a.et, lat: a.endLL[0], lon: a.endLL[1], hours: 3.0, isEndpoint: true });
      }
    }
    for (let i = 1; i < nPts; i++) {
      if (pts[i].ts - pts[i - 1].ts >= 2 * 3600 * 1000 && pts[i].mode !== "FLIGHT") {
        rawStopEvents.push({ ts: pts[i - 1].ts, lat: pts[i - 1].lat, lon: pts[i - 1].lon, hours: 2.0, isEndpoint: false });
      }
    }
    for (let i = 1; i < nPts - 1; i++) {
      const d0 = haversineKm(pts[i - 1].lat, pts[i - 1].lon, pts[0].lat, pts[0].lon);
      const d1 = haversineKm(pts[i].lat, pts[i].lon, pts[0].lat, pts[0].lon);
      const d2 = haversineKm(pts[i + 1].lat, pts[i + 1].lon, pts[0].lat, pts[0].lon);
      if (d1 > 40 && d1 >= d0 && d1 >= d2) {
        rawStopEvents.push({ ts: pts[i].ts, lat: pts[i].lat, lon: pts[i].lon, hours: 2.5, isEndpoint: true });
      }
    }
    if (rawStopEvents.length < 3) {
      for (const c of WORLD_CITIES) {
        let bestI = -1;
        let bestD = Infinity;
        for (let i = 0; i < nPts; i++) {
          const d = haversineKm(pts[i].lat, pts[i].lon, c.lat, c.lon);
          if (d < bestD) {
            bestD = d;
            bestI = i;
          }
        }
        if (bestI >= 0 && bestD <= 32) {
          rawStopEvents.push({ ts: pts[bestI].ts, lat: pts[bestI].lat, lon: pts[bestI].lon, hours: 2.0, isEndpoint: false });
        }
      }
    }
  }
  rawStopEvents.push({
    ts: pts[nPts - 1].ts,
    lat: pts[nPts - 1].lat,
    lon: pts[nPts - 1].lon,
    hours: 4.0,
    isEndpoint: true,
  });

  rawStopEvents.sort((a, b) => a.ts - b.ts);

  interface StopEntry {
    name: string;
    region: string;
    ts: number;
    lat: number;
    lon: number;
    hours: number;
    isEndpoint: boolean;
    needsGeocode: boolean;
  }
  const byCity = new Map<string, StopEntry>();
  for (const ev of rawStopEvents) {
    const c = nearestCity(ev.lat, ev.lon);
    if (c.distKm <= 36) {
      const ex = byCity.get(c.name);
      if (!ex) {
        byCity.set(c.name, {
          name: c.name,
          region: c.region,
          ts: ev.ts,
          lat: ev.lat,
          lon: ev.lon,
          hours: ev.hours,
          isEndpoint: ev.isEndpoint,
          needsGeocode: false,
        });
      } else {
        if (Math.abs(ev.ts - ex.ts) < 36 * 3600 * 1000 && ev.hours > ex.hours) {
          ex.lat = ev.lat;
          ex.lon = ev.lon;
          ex.ts = ev.ts;
        }
        ex.hours += ev.hours;
        ex.isEndpoint = ex.isEndpoint || ev.isEndpoint;
      }
    } else if (ev.hours >= 3.0 || ev.isEndpoint) {
      const nearExisting = Array.from(byCity.values()).some(
        (m) => haversineKm(m.lat, m.lon, ev.lat, ev.lon) < 28,
      );
      if (!nearExisting) {
        const key = `remote_${byCity.size}`;
        byCity.set(key, {
          name: `${Math.abs(ev.lat).toFixed(1)}°${ev.lat >= 0 ? "N" : "S"}, ${Math.abs(ev.lon).toFixed(1)}°${ev.lon >= 0 ? "E" : "W"}`,
          region: "DESTINATION",
          ts: ev.ts,
          lat: ev.lat,
          lon: ev.lon,
          hours: ev.hours,
          isEndpoint: ev.isEndpoint,
          needsGeocode: true,
        });
      }
    }
  }

  // Overview bounds for Mercator overviewZoom (compute before priority scoring)
  let minLat = 90;
  let maxLat = -90;
  let minLon = 180;
  let maxLon = -180;
  for (const p of pts) {
    if (p.lat < minLat) minLat = p.lat;
    if (p.lat > maxLat) maxLat = p.lat;
    if (p.lon < minLon) minLon = p.lon;
    if (p.lon > maxLon) maxLon = p.lon;
  }
  const overviewLon = (minLon + maxLon) * 0.5;
  const overviewLat = invMercYNorm((mercYNorm(minLat) + mercYNorm(maxLat)) * 0.5);
  const fx = Math.max(0.002, (maxLon - minLon) / 360);
  const fy = Math.max(0.002, Math.abs(mercYNorm(minLat) - mercYNorm(maxLat)));
  const overviewZoom = Math.max(
    1.45,
    Math.min(maxZoomAllowed - 0.4, Math.min(Math.log2(780 / (512 * fx)), Math.log2(980 / (512 * fy)))),
  );

  let candidateStops = Array.from(byCity.values()).map((st) => {
    const pathIdx = findBestPathIdx(st.ts, st.lat, st.lon);
    const mode = pts[pathIdx].mode;
    const priority =
      (st.isEndpoint ? 500 : 0) +
      Math.min(300, st.hours * 2) +
      haversineKm(st.lat, st.lon, overviewLat, overviewLon) * 0.4;
    return {
      pathIdx,
      name: st.name,
      region: st.region,
      lat: st.lat,
      lon: st.lon,
      mode,
      color: MODE_COLORS[mode],
      priority,
      preferLeft: st.lon < overviewLon,
      needsGeocode: st.needsGeocode,
    };
  });
  candidateStops.sort((a, b) => a.pathIdx - b.pathIdx);
  if (candidateStops.length > 40) {
    candidateStops = [...candidateStops]
      .sort((a, b) => b.priority - a.priority)
      .slice(0, 40)
      .sort((a, b) => a.pathIdx - b.pathIdx);
  }

  const maxDwellBudget = Math.floor(journeyFrames * 0.32);
  const dwellPerStop =
    candidateStops.length > 0
      ? Math.max(5, Math.min(14, Math.floor(maxDwellBudget / candidateStops.length)))
      : 0;
  const totalDwell = dwellPerStop * candidateStops.length;
  const travelFrames = Math.max(1, journeyFrames - totalDwell);

  // Build piecewise travel + dwell segments
  interface FrameSeg {
    startFrame: number;
    endFrame: number;
    isDwell: boolean;
    startIdx: number;
    endIdx: number;
    stopIdx: number;
  }
  const segs: FrameSeg[] = [];
  let cursorFrame = 0;
  let prevPathIdx = 0;

  for (let sIdx = 0; sIdx < candidateStops.length; sIdx++) {
    const st = candidateStops[sIdx];
    const legW = Math.max(0, cumW[st.pathIdx] - cumW[prevPathIdx]);
    const legFrames =
      sIdx === candidateStops.length - 1 && st.pathIdx >= nPts - 1
        ? Math.max(0, journeyFrames - dwellPerStop - cursorFrame)
        : Math.max(0, Math.round((legW / totalW) * travelFrames));
    if (legFrames > 0) {
      segs.push({
        startFrame: cursorFrame,
        endFrame: cursorFrame + legFrames,
        isDwell: false,
        startIdx: prevPathIdx,
        endIdx: st.pathIdx,
        stopIdx: -1,
      });
      cursorFrame += legFrames;
    }
    const dwellEnd = Math.min(journeyFrames, cursorFrame + dwellPerStop);
    segs.push({
      startFrame: cursorFrame,
      endFrame: dwellEnd,
      isDwell: true,
      startIdx: st.pathIdx,
      endIdx: st.pathIdx,
      stopIdx: sIdx,
    });
    cursorFrame = dwellEnd;
    prevPathIdx = st.pathIdx;
  }
  if (cursorFrame <= journeyFrames) {
    segs.push({
      startFrame: cursorFrame,
      endFrame: journeyFrames + 1,
      isDwell: false,
      startIdx: prevPathIdx,
      endIdx: nPts - 1,
      stopIdx: -1,
    });
  }

  const journeyIdx = new Int32Array(journeyFrames + 1);
  const dwellZoomPush = new Float32Array(journeyFrames + 1);
  const rawCam: Array<[number, number, number]> = [];
  let anchorLat = pts[0].lat;
  let anchorLon = pts[0].lon;
  let segPtr = 0;

  for (let f = 0; f <= journeyFrames; f++) {
    while (segPtr < segs.length - 1 && f >= segs[segPtr].endFrame) segPtr++;
    const seg = segs[segPtr];
    let pIdx = seg.startIdx;
    if (seg.isDwell) {
      pIdx = seg.startIdx;
      const u = (f - seg.startFrame) / Math.max(1, seg.endFrame - seg.startFrame);
      dwellZoomPush[f] = 0.18 * Math.sin(Math.PI * Math.min(1, u));
    } else {
      const span = Math.max(1, seg.endFrame - seg.startFrame);
      const u = Math.max(0, Math.min(1, (f - seg.startFrame) / span));
      const w0 = cumW[seg.startIdx];
      const w1 = cumW[seg.endIdx];
      const targetW = w0 + u * (w1 - w0);
      let lo = seg.startIdx;
      let hi = seg.endIdx;
      while (lo < hi) {
        const mid = (lo + hi + 1) >> 1;
        if (cumW[mid] <= targetW) lo = mid;
        else hi = mid - 1;
      }
      pIdx = lo;
    }
    journeyIdx[f] = pIdx;
    const pt = pts[pIdx];
    if (dwellZoomPush[f] > 0 || haversineKm(anchorLat, anchorLon, pt.lat, pt.lon) > 25) {
      anchorLat = pt.lat;
      anchorLon = pt.lon;
    }
    const z =
      pt.mode === "FLIGHT" ? 5.8 : pt.mode === "TRAIN" ? 6.4 : Math.min(maxZoomAllowed, 7.25);
    rawCam.push([anchorLon, anchorLat, Math.min(maxZoomAllowed, z + dwellZoomPush[f])]);
  }

  // Dwell-weighted Gaussian smooth (sigma=11, rad=28) so camera centers cleanly on every endpoint
  const smoothCam: Array<[number, number, number]> = [];
  const sigma = 11;
  const rad = 28;
  for (let f = 0; f < rawCam.length; f++) {
    let ws = 0;
    let lo = 0;
    let la = 0;
    let zs = 0;
    for (let k = Math.max(0, f - rad); k <= Math.min(rawCam.length - 1, f + rad); k++) {
      let g = Math.exp(-0.5 * ((k - f) / sigma) ** 2);
      if (dwellZoomPush[k] > 0) g *= 2.2;
      ws += g;
      lo += rawCam[k][0] * g;
      la += rawCam[k][1] * g;
      zs += rawCam[k][2] * g;
    }
    smoothCam.push([lo / ws, la / ws, Math.min(maxZoomAllowed, zs / ws)]);
  }

  const offsets: Array<[number, number]> = [
    [16, -12],
    [-16, 16],
    [16, 14],
    [-16, -14],
  ];
  const milestones: TimelineMilestone[] = candidateStops.map((st, idx) => {
    const dwellSeg = segs.find((s) => s.isDwell && s.stopIdx === idx);
    const off = offsets[idx % offsets.length];
    return {
      name: st.name,
      lat: st.lat,
      lon: st.lon,
      dx: off[0],
      dy: off[1],
      color: st.color,
      hitFrame: dwellSeg ? dwellSeg.startFrame : 0,
      dwellFrames: dwellPerStop,
      region: st.region,
      mode: st.mode,
      priority: st.priority,
      preferLeft: st.preferLeft,
      needsGeocode: st.needsGeocode,
    };
  });

  // Build final frame samples
  const frames: TimelineFrameSample[] = [];
  const [lastLon, lastLat, lastZ] = smoothCam[smoothCam.length - 1];
  let cachedCityLat = NaN;
  let cachedCityLon = NaN;
  let cachedCityRes = { name: "", region: "", distKm: Infinity };
  for (let f = 0; f < totalFrames; f++) {
    if (f <= journeyFrames) {
      const idx = journeyIdx[f];
      const pt = pts[idx];
      if (!Number.isFinite(cachedCityLat) || haversineKm(cachedCityLat, cachedCityLon, pt.lat, pt.lon) >= 5) {
        cachedCityLat = pt.lat;
        cachedCityLon = pt.lon;
        cachedCityRes = nearestCity(pt.lat, pt.lon);
      }
      const c = cachedCityRes;
      const lbl = formatDateLabels(pt.ts);
      const cam = smoothCam[f];
      let hitMilestone: TimelineMilestone | undefined;
      for (let mi = milestones.length - 1; mi >= 0; mi--) {
        const m = milestones[mi];
        if (m.hitFrame > 0 && f >= m.hitFrame && f <= m.hitFrame + (m.dwellFrames || 10) + 14) {
          hitMilestone = m;
          break;
        }
      }
      frames.push({
        f,
        pathIdx: idx,
        camLon: cam[0],
        camLat: cam[1],
        camZoom: cam[2],
        padTop: 120,
        padBot: 580,
        finaleBoost: 0,
        showBeacon: true,
        dateStr: lbl.dateStr,
        monthLabel: lbl.monthLabel,
        cumKm: Math.round((cumRawKm[idx] / totalPathKm) * authTotalKm),
        mode: pt.mode,
        cityLabel: hitMilestone
          ? `${hitMilestone.name.toUpperCase()}${hitMilestone.region ? ` · ${hitMilestone.region}` : ""}`
          : c.distKm < 150
            ? `${c.name.toUpperCase()} · ${c.region}`
            : `${Math.abs(pt.lat).toFixed(1)}°${pt.lat >= 0 ? "N" : "S"}, ${Math.abs(pt.lon).toFixed(1)}°${pt.lon >= 0 ? "E" : "W"}`,
        banner: hitMilestone ? `${hitMilestone.name.toUpperCase()} REACHED` : "",
      });
    } else if (f <= journeyFrames + zoomoutFrames) {
      const u = easeInOutCubic((f - journeyFrames) / Math.max(1, zoomoutFrames));
      const lastPt = pts[nPts - 1];
      const lbl = formatDateLabels(lastPt.ts);
      frames.push({
        f,
        pathIdx: nPts - 1,
        camLon: lastLon + (overviewLon - lastLon) * u,
        camLat: lastLat + (overviewLat - lastLat) * u,
        camZoom: lastZ + (overviewZoom - lastZ) * u,
        padTop: Math.round(120 + (100 - 120) * u),
        padBot: Math.round(580 + (540 - 580) * u),
        finaleBoost: u,
        showBeacon: false,
        dateStr: lbl.dateStr,
        monthLabel: lbl.monthLabel,
        cumKm: authTotalKm,
        mode: lastPt.mode,
        cityLabel: "OVERVIEW",
        banner: "",
      });
    } else if (f < outroStartFrame) {
      const uHold = (f - (journeyFrames + zoomoutFrames)) / Math.max(1, outroStartFrame - 1 - (journeyFrames + zoomoutFrames));
      const lastPt = pts[nPts - 1];
      const lbl = formatDateLabels(lastPt.ts);
      frames.push({
        f,
        pathIdx: nPts - 1,
        camLon: overviewLon,
        camLat: overviewLat,
        camZoom: overviewZoom + 0.08 * uHold,
        padTop: 100,
        padBot: 540,
        finaleBoost: 1,
        showBeacon: false,
        dateStr: lbl.dateStr,
        monthLabel: lbl.monthLabel,
        cumKm: authTotalKm,
        mode: lastPt.mode,
        cityLabel: "OVERVIEW",
        banner: "",
      });
    } else {
      const lastPt = pts[nPts - 1];
      const lbl = formatDateLabels(lastPt.ts);
      frames.push({
        f,
        pathIdx: nPts - 1,
        camLon: overviewLon,
        camLat: overviewLat,
        camZoom: overviewZoom + 0.08,
        padTop: 100,
        padBot: 540,
        finaleBoost: 1,
        showBeacon: false,
        dateStr: lbl.dateStr,
        monthLabel: lbl.monthLabel,
        cumKm: authTotalKm,
        mode: lastPt.mode,
        cityLabel: "OVERVIEW",
        banner: "",
      });
    }
  }

  const firstCity = milestones[0]?.name.toUpperCase() ?? "START";
  let lastMilestone = milestones[milestones.length - 1];
  if (lastMilestone && lastMilestone.name.toUpperCase() === firstCity && milestones.length > 1) {
    lastMilestone = milestones.reduce((best, cur) =>
      haversineKm(cur.lat, cur.lon, milestones[0].lat, milestones[0].lon) >
      haversineKm(best.lat, best.lon, milestones[0].lat, milestones[0].lon)
        ? cur
        : best,
    );
  }
  const lastCity = lastMilestone?.name.toUpperCase() ?? "FINISH";
  const routeHeadline = firstCity !== lastCity ? `${firstCity} → ${lastCity}` : `${firstCity} · ${activeMaxDate.slice(0, 4)}`;

  return {
    title: (opts.title ?? "MY 2026 IN MOTION").trim() || "MY 2026 IN MOTION",
    fps,
    durationSec,
    totalFrames,
    journeyFrames,
    outroStartFrame,
    outroFrames,
    path: pts.map((p) => ({ lon: p.lon, lat: p.lat, mode: p.mode })),
    milestones,
    frames,
    stats: {
      totalKm: authTotalKm,
      trainKm: Math.round(trainKm),
      motoKm: Math.round(motoKm),
      flightKm: Math.round(flightKm),
      flightCount: flights.length,
      tripsCount: Math.max(memoryTripCount, milestones.length),
      activeDays: activeDaysSet.size,
      minDate: activeMinDate,
      maxDate: activeMaxDate,
      routeHeadline,
    },
    overviewCenter: [overviewLon, overviewLat],
    overviewZoom,
  };
}

export function buildDemoTimelineData(): Record<string, unknown> {
  // Synthetic multi-mode India journey so visitors can test the studio in 1 click
  const waypoints: Array<{ lat: number; lon: number; date: string; mode: string; km: number }> = [
    { lat: 12.9716, lon: 77.5946, date: "2026-02-20T09:00:00+05:30", mode: "MOTORCYCLING", km: 140000 },
    { lat: 12.4244, lon: 75.7382, date: "2026-03-20T14:00:00+05:30", mode: "MOTORCYCLING", km: 280000 },
    { lat: 11.8745, lon: 75.3704, date: "2026-03-22T11:00:00+05:30", mode: "MOTORCYCLING", km: 340000 },
    { lat: 12.9716, lon: 77.5946, date: "2026-04-10T10:00:00+05:30", mode: "IN_TRAIN", km: 460000 },
    { lat: 9.2876, lon: 79.3129, date: "2026-05-03T16:00:00+05:30", mode: "IN_TRAIN", km: 620000 },
    { lat: 12.9716, lon: 77.5946, date: "2026-06-15T08:00:00+05:30", mode: "FLYING", km: 855000 },
    { lat: 19.0760, lon: 72.8777, date: "2026-07-12T10:00:00+05:30", mode: "IN_FERRY", km: 35000 },
    { lat: 18.6414, lon: 72.8722, date: "2026-07-14T15:00:00+05:30", mode: "MOTORCYCLING", km: 180000 },
    { lat: 18.5204, lon: 73.8567, date: "2026-08-19T12:00:00+05:30", mode: "IN_TRAIN", km: 720000 },
    { lat: 23.2599, lon: 77.4126, date: "2026-10-12T11:00:00+05:30", mode: "IN_TRAIN", km: 690000 },
    { lat: 28.6139, lon: 77.2090, date: "2026-12-16T18:00:00+05:30", mode: "IN_TRAIN", km: 1450000 },
  ];

  const semanticSegments: Array<Record<string, unknown>> = [];
  for (let i = 0; i < waypoints.length - 1; i++) {
    const a = waypoints[i];
    const b = waypoints[i + 1];
    const t0 = Date.parse(a.date);
    const t1 = Date.parse(b.date);
    const pathPts = [];
    for (let k = 0; k <= 8; k++) {
      const u = k / 8;
      pathPts.push({
        point: `${(a.lat + (b.lat - a.lat) * u).toFixed(5)}°, ${(a.lon + (b.lon - a.lon) * u).toFixed(5)}°`,
        time: new Date(t0 + (t1 - t0) * u).toISOString(),
      });
    }
    semanticSegments.push({ startTime: a.date, endTime: b.date, timelinePath: pathPts });
    semanticSegments.push({
      startTime: a.date,
      endTime: b.date,
      activity: {
        distanceMeters: a.km,
        topCandidate: { type: a.mode },
        start: { latLng: `${a.lat}°, ${a.lon}°` },
        end: { latLng: `${b.lat}°, ${b.lon}°` },
      },
    });
  }
  return { semanticSegments };
}

const geocodeCache = new Map<string, { name: string; region: string }>();

async function reverseGeocodePlace(
  lat: number,
  lon: number,
  signal?: AbortSignal,
): Promise<{ name: string; region: string } | null> {
  const key = `${lat.toFixed(2)},${lon.toFixed(2)}`;
  const cached = geocodeCache.get(key);
  if (cached) return cached;

  const fetchJson = async (url: string): Promise<unknown | null> => {
    if (signal?.aborted) return null;
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), 4500);
    const onAbort = () => ctrl.abort();
    signal?.addEventListener("abort", onAbort, { once: true });
    try {
      const res = await fetch(url, { signal: ctrl.signal });
      if (!res.ok) return null;
      return await res.json();
    } catch {
      return null;
    } finally {
      clearTimeout(timer);
      signal?.removeEventListener("abort", onAbort);
    }
  };

  // Primary: BigDataCloud coarse reverse-geocode (~1.1 km rounded coords)
  const bdc = (await fetchJson(
    `https://api.bigdatacloud.net/data/reverse-geocode-client?latitude=${lat.toFixed(2)}&longitude=${lon.toFixed(2)}&localityLanguage=en`,
  )) as { city?: string; locality?: string; principalSubdivision?: string; countryName?: string } | null;

  if (bdc) {
    const rawName = (bdc.city || bdc.locality || bdc.principalSubdivision || "").trim();
    const rawSub = (bdc.principalSubdivision || "").trim();
    const rawCountry = (bdc.countryName || "").trim();
    const region = (rawSub && rawSub.length <= 24 ? rawSub : rawCountry).toUpperCase();
    if (rawName && rawName.length <= 36) {
      const hit = { name: rawName, region };
      geocodeCache.set(key, hit);
      return hit;
    }
  }

  // Fallback: ArcGIS World GeocodeServer (unfiltered so parks/towns resolve)
  const arc = (await fetchJson(
    `https://geocode.arcgis.com/arcgis/rest/services/World/GeocodeServer/reverseGeocode?location=${lon.toFixed(2)},${lat.toFixed(2)}&f=json&langCode=EN`,
  )) as {
    address?: { City?: string; Subregion?: string; PlaceName?: string; District?: string; Region?: string; CntryName?: string };
  } | null;

  const addr = arc?.address;
  if (addr) {
    const rawName = (addr.City || addr.Subregion || addr.PlaceName || addr.District || "").trim();
    const rawReg = (addr.Region || "").trim();
    const rawCnt = (addr.CntryName || "").trim();
    const region = (rawReg && rawReg.length <= 24 ? rawReg : rawCnt).toUpperCase();
    if (rawName && rawName.length <= 36) {
      const hit = { name: rawName, region };
      geocodeCache.set(key, hit);
      return hit;
    }
  }

  return null;
}

export async function enrichMilestoneNames(
  model: ParsedTimelineModel,
  signal?: AbortSignal,
): Promise<boolean> {
  const pending = model.milestones.filter((m) => m.needsGeocode);
  if (pending.length === 0) return false;
  let updated = false;
  await Promise.all(
    pending.map(async (m) => {
      const resolved = await reverseGeocodePlace(m.lat, m.lon, signal);
      if (!resolved) return;
      if (resolved.name) {
        m.name = resolved.name;
        updated = true;
      }
      if (resolved.region) {
        m.region = resolved.region;
      }
      m.needsGeocode = false;
    }),
  );

  if (updated) {
    for (const fr of model.frames) {
      if (fr.f > model.journeyFrames) continue;
      let hitMilestone: TimelineMilestone | undefined;
      for (let mi = model.milestones.length - 1; mi >= 0; mi--) {
        const m = model.milestones[mi];
        if (m.hitFrame > 0 && fr.f >= m.hitFrame && fr.f <= m.hitFrame + (m.dwellFrames || 10) + 14) {
          hitMilestone = m;
          break;
        }
      }
      if (hitMilestone) {
        fr.banner = `${hitMilestone.name.toUpperCase()} REACHED`;
        fr.cityLabel = `${hitMilestone.name.toUpperCase()}${hitMilestone.region ? ` · ${hitMilestone.region}` : ""}`;
      }
    }

    const firstCity = model.milestones[0]?.name.toUpperCase() ?? "START";
    let lastMilestone = model.milestones[model.milestones.length - 1];
    if (lastMilestone && lastMilestone.name.toUpperCase() === firstCity && model.milestones.length > 1) {
      lastMilestone = model.milestones.reduce((best, cur) =>
        haversineKm(cur.lat, cur.lon, model.milestones[0].lat, model.milestones[0].lon) >
        haversineKm(best.lat, best.lon, model.milestones[0].lat, model.milestones[0].lon)
          ? cur
          : best,
      );
    }
    const lastCity = lastMilestone?.name.toUpperCase() ?? "FINISH";
    model.stats.routeHeadline =
      firstCity !== lastCity ? `${firstCity} → ${lastCity}` : `${firstCity} · ${model.stats.maxDate.slice(0, 4)}`;
  }

  return updated;
}

export function detectTimelineGuidePlatform(ua?: string): "android" | "iphone" {
  const agent = ua ?? (typeof navigator !== "undefined" ? navigator.userAgent : "");
  return /iPhone|iPad|iPod/i.test(agent) ? "iphone" : "android";
}
