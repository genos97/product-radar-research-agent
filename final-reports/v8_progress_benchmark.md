# V8 Honest Progress Benchmark (`v8_run_501` to `v8_run_503` vs V7 `v7_run_401` to `v7_run_404`)

> [!IMPORTANT]
> **Executive Verdict:** V8 made real architectural gains over V7 — breaking free of the 16 hard-coded vertical buckets, expanding from single-mode complaint scraping into 5 distinct active signal modes (`M1`, `M3`, `M4`, `M7`, `M8`) plus `M5` trend priors, verifying `0` anchoring hits and `0` PII findings, and deploying a deterministic CapCut/Canva 1-tap kill gate. **However, V8 output quality is not yet superior to V7 on real-world investability.** Conflated clusters, hardcoded TAM lookups, synthetic `money_weight=5.0` inflation on non-paying `M4`/`M8` rows, a stale-audit lookup bug that wrongly `PARKED` 14 theses in `v8_run_503`, and free real-world incumbents (`Watchdog`, `Zoho Invoice`, `Shopify Protect`, `FFmpeg`) expose clear gaps that V8.1 must fix before autonomous promotion.

---

## 1. Side-by-Side Metric Table (Observed From Live Files)

| Metric | V7 (`v7_run_404`, Final) | V8 (`v8_run_501`) | V8 (`v8_run_502`) | V8 (`v8_run_503`) | Honest Read |
|---|---:|---:|---:|---:|---|
| **Evidence rows (`metrics.json` raw JSONL lines)** | `1,160` | `128` | `240` | `340` | V8 `metrics.json` counts raw append-only JSONL lines (rev 1 + rev 2) |
| **Evidence rows (deduplicated unique latest IDs)** | `1,160` | `64` | `120` | `170` | V8 has **6.8x fewer** unique evidence rows than V7 |
| **Active evidence-emitting sources** | `13` | `9` to `10` | `10` | `10` (`17` allowed in `v8/sources.json`) | 6 allowed V8 sources emitted `0` rows (`india_rbi_rss`, `sebi_rss`, `ashby_boards`, `github_repos`, `app_store_in_rss`, `hn_algolia`) |
| **Active signal modes (unique IDs in ledger)** | `1` (`M7` complaint mining + `7` `remoteok_jobs`) | `5` (`M1`, `M3`, `M4`, `M7`, `M8`) | `5` | `5` (`M1=24`, `M3=13`, `M4=24`, `M7=88`, `M8=21`) | **Real V8 win** — plus `M5` aggregate trend priors in `v8/demand_priors.json` (`0` evidence rows) |
| **Explicit `money.basis_quote` rows (unique IDs)** | `82 / 1,160` (`7.07%`) | — | — | `27 / 170` (`15.88%`) | Higher raw rate, **driven heavily by 13 `M3` job-post `'hiring'` tags** |
| **Direct customer spend/loss (`pays_tool` + `loses_money`)** | `74 / 1,160` (`6.38%`); commercial rate `6.90%` (`80/1,160`) | — | — | `14 / 170` (`8.24%`: `10 pays_tool`, `4 loses_money`) | Slightly higher % than V7, far smaller absolute sample (`14` vs `74`) |
| **Cluster `money_attached_share` (`money_weight >= 3.0`)** | N/A | `96.77%` (`30/31`) | `100.0%` (`53/53`) | `100.0%` (`71/71`) | **Inflated**: includes `44` `self_built_workaround` rows (`24 M4` + `20 M8`) with **0** `money.basis_quote` strings |
| **Unmatched % (`metrics.json`, over raw lines)** | N/A (bucketed into 16) | `58.59%` | `57.92%` | `56.47%` | Formula tracks `(340 - 148) / 340 = 0.5647` |
| **Unmatched % (`open_cluster_summary.json`, eligible)** | N/A | `5.36%` | `2.91%` | `0.00%` | All `148` eligible clustered rows assigned cleanly by `v8_run_503` |
| **Clusters / Leads (cumulative)** | `8` curated candidates (`RANKED=2`, `PARKED=5`, `KILLED=1`) | `9` clusters / `2` leads | `20` clusters / `7` leads | `34` clusters / `14` leads | Cumulative count across runs |
| **Multi-mode lead rate (`metrics.json`)** | `0%` (single-mode) | `22.22%` (`2/9`) | `35.00%` (`7/20`) | `41.18%` (`14/34`) | **Real V8 win** — every promoted LEAD combines >=2 modes |
| **Novel clusters outside old 16** | `0` (locked to 16) | `9 / 9` (`100%`) | `11 / 11` (`100%`) | `14 / 14` (`100%`) | **Partial caveat**: noise rows (Federal Register, GitLab jobs) inflate TF-IDF distance |
| **`novelty_mean`** | N/A | `0.9285` | `0.9269` | `0.9276` | Flat near `0.93` across all 3 runs |
| **Theses total & state split (`metrics.json`)** | `8` candidates | `6` (`KILLED=6`) | `20` (`R=6, S=4, P=2, K=8`) | `26` (`R=2, S=4, P=14, K=6`) | `v8_run_503` `PARKED` spike caused by stale `f8_audits.json` bug (see Section 4) |
| **Ceiling mix (`lifestyle` / `venture`)** | Not computed | `3 / 3` | `6 / 14` | `8 / 18` | **Caveat**: hardcoded `buyer_count_cited * acv_usd_est` lookup by `buyer_type` |
| **MAP-Elites archive cells filled** | N/A | `4` | `10` | `14` (`16` merged dups) | Clean diversity archive across `(buyer, pain, business_model)` |
| **Order-swap consistency (`judge_report.json`)** | LLM pairwise (v7) | `1.0` (`0` bouts) | `1.0` (`8` bouts) | `1.0` (`4` bouts) | **Caveat**: deterministic Python tuple compare (`ka > kb`), not semantic LLM swap |
| **Market-reality kill (`FREEMIUM_CAPCUT_1TAP_KILL`)** | Not present | Fired (`4` killed) | Fired (`6` killed) | Fired (`6` killed) | Triggered by `3` real YouTube DIY titles (`M8YT1-001` to `M8YT1-003`) |
| **Red-Team P0 kills (`f7a_results.json`)** | `1` upheld P0 (`V7-CAND-401-04`) | `2` (`501-005`, `501-006`) | `2` (`502-015`, `502-016`) | `0` new (`4` audited) | Deterministic check template, no live web counter-evidence in `v8/redteam/*.md` |
| **Quote-in-snapshot verification** | Pass (`purity=1.0`) | `1.0` (`6/6` audits pass) | `1.0` (`12/12` pass) | `1.0` (`4/4` new pass) | `170/170` unique V8 evidence rows have `quote_in_snapshot: true` |
| **PII scan (`runs/v8_run_*/pii_scan.json`)** | `0` findings | `0` (`106` files) | `0` (`199` files) | `0` (`275` files) | Clean across all 3 runs |
| **`owner_agreement` (Harness2 k=2, `answer_free`)** | Manual review | `null` (`BASE` kept) | `null` (`BASE` kept) | `null` (`BASE` kept) | Pending human blind labels from `v8_vs_v7_blind_comparison.md` |

---

## 2. Anti-Anchoring & Kill-Rigor Verification

- **Anti-anchoring check (PASSED):** Scanned `runs/v8_run_501/plan.json` to `runs/v8_run_503/plan.json`, all 3 `fetch_log.jsonl` files, and all `340` lines of `v8/evidence.jsonl` for `timeline reel`, `map reel`, `travel map`, `route map`, `geolayer`, and `animated map`. Result: **`0` hits**. (Only match inside `tools/v8/` is the negative guardrail text in `harness2_engine.py`: `"Enforce anti-anchoring (no map/timeline circling) and zero PII."`)
- **`FREEMIUM_CAPCUT_1TAP_KILL` verification (PASSED with caveat):** Exactly `3` real YouTube DIY evidence rows matched `CAPCUT_KILL_PAT`:
  - `EV-v8_run_501-M8YT1-001` (`335,821` views: `"I Created 32 Social Media Posts in 10 Minutes Using Claude + Canva"`)
  - `EV-v8_run_501-M8YT1-002` (`507,773` views: `"How To Edit Reels Like A PRO in CapCut"`)
  - `EV-v8_run_501-M8YT1-003` (`159,809` views: `"How to Create Free 2D Animated Explainer Videos for Your Business using Canva"`)
  - **Caveat:** Miner boilerplate appended to every `yt_outlier_diy` quote contains the word `"free"` (`"faster no-code/free generator alternative"`), so any title mentioning `CapCut` or `Canva` within 40 characters of that boilerplate trips the regex automatically. It worked directionally on these 3 video tutorials, yet needs matching strictly against the video title (excluding boilerplate) in V8.1.

---

## 3. Live Web Market-Reality Audit Verdict (9 Top V8 Theses)

Independent `search_web` pricing and free-default audits were saved to `v8/theses/<thesis_id>_audit.json`:

| Thesis ID | Pipeline State (`503`) | Explicit `money.basis_quote` | Live-Search 5-Gate Freemium | Recommended Verdict | Decisive Market Reality Finding |
|---|---|---:|---|---|---|
| `V8-THESIS-v8_run_503-004` | `RANKED` (`$14.4M/yr`) | `0 / 17` | `1.5/5 FAIL` | **`PARK`** | Conflates PDF/UA a11y + Indian GST + Terraform/Commerce noise; `Zoho Invoice` is `$0` forever; `PDFix Lite` & `CommonLook Validator` are `$0` |
| `V8-THESIS-v8_run_503-003` | `STAIR-STEP` (`$8.1M/yr`) | `0 / 17` | `1.5/5 FAIL` | **`KILL`** | Duplicate of `503-004`; private compliance PDFs have zero watermark-viral hook |
| `V8-THESIS-v8_run_503-004-EV-INVERT` | `STAIR-STEP` (`$14.4M/yr`) | `0 / 17` | `2.5/5 COND. FAIL` | **`NARROW_AND_TEST`** | Real gap only after stripping GST/noise: SMB tier below `CommonLook` (`~$500` to `$1,443+/yr`) and `PDFix Enterprise` (`~EUR 1,000/yr`) |
| `V8-THESIS-v8_run_503-006` | `RANKED` (`$14.4M/yr`) | **`8 / 28`** | `1.5/5 FAIL` | **`NARROW_AND_TEST`** | Best explicit spend evidence (`Loox EUR 362.31/$399.99`, `Omnisend $750`, `Bold double-charge`, `Privy $45+`), but mislabelled `leads_crm` consumer `$12/yr`; **`Watchdog: App Spend Audit` is `$0` free**, `AppTrim` is `$9` / `$15/mo` |
| `V8-THESIS-v8_run_503-005` | `STAIR-STEP` (`$8.1M/yr`) | `8 / 28` | `1.5/5 FAIL` | **`KILL`** | Duplicate of `503-006` with inferior watermark-viral model on private invoices |
| `V8-THESIS-v8_run_503-006-EV-INVERT` | `STAIR-STEP` (`$14.4M/yr`) | **`8 / 28`** | `3/5 BORDERLINE` | **`NARROW_AND_TEST`** | **Sharpest V8 angle**: post-migration double-bill check + switching checklist to `Judge.me` (`$0/$15/mo`), `Shopify Subscriptions` (`$0`), `Shopify Email` (`10k` free/mo) |
| `V8-THESIS-v8_run_502-005` | `PARKED` (`503`) | `4 / 27` | `0.5/5 FAIL` | **`KILL`** | Square refund-fee retention is contractual policy; `Chargeflow` is `$0` upfront (`25%` fee); `Shopify Protect` is `$0` free; mixes B2C `MakeMyTrip` refund delays |
| `V8-THESIS-v8_run_502-001` | `PARKED` (`503`) | `4 / 10` (`3` GitLab jobs) | `1/5 FAIL` | **`KILL`** | `40%` noise (GitLab DevSecOps hiring + HUD HR notice); bank/UPI apps cancel ECS/AutoPay free; external SaaS cannot overturn KYC/ESP bans |
| `V8-THESIS-v8_run_501-005` | `PARKED` (`503`) | `0 / 3` | `2.5/5 MICRO-TOOL` | **`PARK`** | Real gap (CapCut/Canva/Clipchamp lack free automated batch intro-stitch), but `FFmpeg` CLI is `$0` lossless and evidence base is only `n=3` |

---

## 4. Honest Remaining Gaps (What V8 Got Wrong)

1. **Stale `f8_audits.json` bug wrongly `PARKED` 14 theses in `v8_run_503`:** `tools/v8/judge.py` evaluates `audit_map.get(tid, {"verdict": "fail"})`, and `runs/v8_run_503/f8_audits.json` only audited the 4 newly minted `503` theses. As a result, 12 carried-over `501/502` theses (including `502-001`, `502-005`, `501-005`) flipped to `PARKED` with `audit=fail` even though their `v8/audit/*.json` files actually recorded `verdict: "pass"` and `quote_in_snapshot_rate: 1.0`. Separately, the 2 `EV-INVERT` children (`502-001-EV-INVERT`, `502-002-EV-INVERT`) and the 2 new `503` `EV-INVERT` children have no audit JSON files in `v8/audit/` at all.
2. **Generic `F4c` synthesis titles, wedges, and channels:** All cross-cluster theses repeat templated titles (`"Cross-Sector <Noun> Automation & Proof Engine (<model>)"`), identical wedges (`"2-week 1-feature ... tool shipping instant automated output"`), and identical channels (`"YouTube Shorts / Reels silent demo + targeted founder communities (20 buyers in 14d)"`), even when the underlying data is private B2B billing audits or enterprise PDF/UA compliance.
3. **Hardcoded TAM ceilings drive `RANKED` vs `STAIR-STEP`:** `consumer_viral_freemium / saas` always receives `1,200,000 * $12 = $14.4M/yr` (`venture`), while `prosumer_creator / viral_freemium` always receives `450,000 * $18 = $8.1M/yr` (`lifestyle`), and `business_smb` receives `$43.2M/yr` or `$90.0M/yr`. That single lookup explains why `503-004` (`RANKED`) beat `503-003` (`STAIR-STEP`) on the **exact same 17 evidence IDs**.
4. **Synthetic `money_weight=5.0` inflation on `M4` and `M8`:** `open_cluster_summary.json` reports `100%` money attachment (`71/71`), yet `44` of those `71` rows are `self_built_workaround` (`npm`, StackOverflow, YouTube tutorials) with **zero** explicit `money.basis_quote`. Real paid-customer evidence (`pays_tool + loses_money`) is only `14 / 170` unique rows (`8.24%`).
5. **Cross-mode clustering noise (`M1` Federal Register, `M3` GitLab jobs):** Unrelated regulatory notices (FDA debarment, HUD HRSD, GENIUS Act stablecoin, Commerce AI Exports) and GitLab DevSecOps hiring posts attached directly to commercial Shopify, GST, and refund clusters — distorting `novelty_score` and mislabelling Shopify billing shock as `leads_crm`.
6. **Noisy `M5` trend priors:** `v8/demand_priors.json` currently stores mainstream consumer trends (e.g., celebrity names, sports drafts, weather, calendars, unrelated regional words) with little filtering for commercial or prosumer pain.
7. **Deterministic judge & red-team stubs:** `order_swap_consistency: 1.0` comes from a deterministic Python tuple sort (`ka > kb`), not independent LLM semantic comparison; `v8/redteam/*.md` uses templated rows with no live web competitor evidence.
8. **6 allowed V8 sources produced `0` rows:** `india_rbi_rss`, `sebi_rss`, `ashby_boards`, `github_repos`, `app_store_in_rss`, and `hn_algolia` contributed nothing to `v8/evidence.jsonl` across `501` to `503`.
9. **Pending human calibration (`owner_agreement: null`):** Harness2 k=2 remained stuck on `BASE` (`adopted: false`) because no owner blind judgments exist yet. Complete `final-reports/v8_vs_v7_blind_comparison.md` to calibrate V8.1.

---

## 5. V8.1 Priority Fixes (In Order)

1. Load cumulative `v8/audit/*.json` inside `judge.py` (and audit `EV-INVERT` children on creation) to eliminate false `PARKED` flips.
2. Separate `explicit_money_quote_count` from `workaround_proxy_count` — forbid `RANKED` status when `explicit pays_tool + loses_money == 0`.
3. Add domain-compatibility gating before cross-mode cluster joins so Federal Register / FDA / HUD notices and generic hiring posts stop attaching to Shopify/GST clusters.
4. Replace `F4c` boilerplate titles/wedges/pricing with cluster-grounded naming + bottom-up cited buyer/ACV ranges (and fix `CAPCUT_KILL_PAT` to ignore miner boilerplate).
5. Add automated live-incumbent checking (free defaults like `Watchdog`, `Zoho Invoice`, `Shopify Protect`, `FFmpeg`) directly into Red Team (`F7a`) before thesis promotion.
6. Score `final-reports/v8_vs_v7_blind_comparison.md` to populate `owner_agreement` and unlock real Harness2 k=2 selection.
