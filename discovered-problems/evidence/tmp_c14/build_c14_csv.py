import csv, glob, json, os, re, html
from collections import Counter

TMP_DIR = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\tmp_c14"
OUT_CSV = r"c:\Users\vk7mm\Grind\startup-research\discovered-problems\evidence\cycle_14_signals.csv"

BANNED_SUBSTRINGS = [
    "vertexaisearch.cloud.google.com",
    "show hn",
    "launch hn",
    "gmail",
    "booking.com",
    "tiktok",
    "imovie",
    "5 stars",
    "4 stars",
    "thank you for the extraordinary",
    "works perfect",
    "best wordpress management plugin",
    "easy to use, great support",
    "critpath ai is a web-based",
    "poe2-assistant",
    "formir3d",
    "super_bobbys_world",
    "plurimath/omml",
    "vista-7-how-to-get-glass-color",
    "difference-between-rest-and-webservices",
    "implications-of-android-multiple-user-support",
    "lumen-passport-return-500",
    "mybatis-spring-integration",
    "how-to-solve-json-loading-issue",
    "outlook-delete-email-after-is-saved",
    "nice product and support it great",
    "company-changes but better support",
    "very quick response time, effective and friendly",
    "software-factory-all-in-one",
    "olivias-garden-foundation",
    "ender-via/giasu",
    "soundcalcs",
    "gitoro.com",
    "we are happy to announce",
    "check out our new",
]

# For HN/SE rows, require at least one relevant keyword in the quote so fuzzy matches are dropped
RELEVANT_KEYWORDS = [
    "postman", "bruno", "insomnia", "smartsheet", "clickup", "bitbucket", "atlassian", "jira", "confluence",
    "bending spoons", "evernote", "meetup", "vimeo", "wetransfer", "freshbooks", "harvest",
    "eu ai act", "article 50", "c2pa", "digital product passport", "ppwr", "declaration of conformity",
    "pay transparency", "gender pay", "salary range", "pay gap", "learndash", "memberpress",
    "solidwp", "managewp", "automatewoo", "woocommerce", "kadence", "zephyr", "gliffy", "eazybi",
    "table filter", "rich filter", "space sync", "elements connect", "clone plus", "planyway"
]

def clean_text(s):
    if not s:
        return ""
    s = html.unescape(s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"&#x27;", "'", s)
    s = re.sub(r"&#x2F;", "/", s)
    s = re.sub(r"&quot;", '"', s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def is_valid(channel, platform, target, url, quote, date_str):
    low = (url + " " + quote).lower()
    for b in BANNED_SUBSTRINGS:
        if b in low:
            return False
    if len(quote) < 40:
        return False
    if date_str and re.match(r"20(0\d|1\d|2[0-3])-", date_str):
        return False
    if platform in ("hacker_news", "stackexchange_stackoverflow"):
        if not any(k in quote.lower() for k in RELEVANT_KEYWORDS):
            return False
    return True

rows = []
seen = set()

def add_row(channel, platform, target, url, date_str, engagement, rating, spend, quote):
    url = (url or "").strip()
    quote = clean_text(quote)[:295]
    date_str = (date_str or "").strip()
    if not url or not quote:
        return
    if not is_valid(channel, platform, target, url, quote, date_str):
        return
    key = (url, quote[:70].lower())
    if key in seen:
        return
    seen.add(key)
    rows.append({
        "channel": channel,
        "source_platform": platform,
        "target_product_or_topic": target,
        "url": url,
        "date": date_str,
        "installs_or_engagement": engagement,
        "rating_or_score": rating,
        "spend_signal": spend,
        "verbatim_quote": quote,
    })

for path in sorted(glob.glob(os.path.join(TMP_DIR, "*.json"))):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        for r in data:
            add_row(
                r.get("channel", "Channel 1"),
                r.get("source_platform", ""),
                r.get("target_product_or_topic", ""),
                r.get("url", ""),
                r.get("date", ""),
                r.get("installs_or_engagement", ""),
                r.get("rating_or_score", ""),
                r.get("spend_signal", ""),
                r.get("verbatim_quote", ""),
            )
    elif isinstance(data, dict):
        topic = data.get("topic") or data.get("query") or ""
        for r in data.get("results", []):
            if "source_platform" in r:
                add_row(
                    "Channel 1",
                    r.get("source_platform", ""),
                    r.get("target_product", topic),
                    r.get("url", ""),
                    r.get("date", ""),
                    r.get("installs_or_engagement", ""),
                    r.get("rating", ""),
                    r.get("spend_signal", ""),
                    r.get("verbatim_quote", ""),
                )
            else:
                src = r.get("source", "hacker_news")
                eng = r.get("engagement", 0)
                add_row(
                    "Channel 2",
                    src,
                    topic,
                    r.get("url", ""),
                    r.get("date", ""),
                    f"{eng} pts" if "hacker" in src else f"score {eng}",
                    r.get("scope", "comment"),
                    "switching_or_spend_backlash",
                    r.get("snippet", ""),
                )

# Balance rows across targets (max 6 per target) so we get 55-70 diverse, ultra-clean rows
balanced = []
target_counts = Counter()
for r in rows:
    t = r["target_product_or_topic"]
    if target_counts[t] < 6:
        balanced.append(r)
        target_counts[t] += 1

final_rows = balanced[:75]
print(f"Total clean valid rows: {len(rows)}, Balanced kept: {len(final_rows)}")
print("By platform:", Counter(r["source_platform"] for r in final_rows))
print("By target:", Counter(r["target_product_or_topic"] for r in final_rows))

with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "signal_id",
            "channel",
            "source_platform",
            "target_product_or_topic",
            "url",
            "date",
            "installs_or_engagement",
            "rating_or_score",
            "spend_signal",
            "verbatim_quote",
        ],
    )
    writer.writeheader()
    for i, r in enumerate(final_rows, 1):
        r["signal_id"] = f"C14-SIG-{i:03d}"
        writer.writerow(r)
