# Product Radar v4 — Step 0 Inventory & Forensic Verification (`v4_step0_inventory.md`)

**Date:** 2026-12-26  
**Scope:** Step 0 ONLY of the Product Radar v4 migration plan. Zero v4 code built; zero v3 files deleted or modified.

---

## Executive Status Banner (`a`–`k`)

| Item | Claim / Question Checked | Verdict | Summary |
|---|---|---|---|
| **a** | Ratchet rule in `evaluate_cycle_metrics.py` & post-C8 change | **`confirmed`** | `sources >= 4` added to L94 after Cycle 8; Cycles 5 (`src=3`) & 8 (`src=2`) were labelled `IMPROVED` under old rule. |
| **b** | `autoresearch_results.tsv` vs. `ARCHITECTURE_AND_LOOP_BREAKDOWN.md` §8A | **`confirmed`** | All 13 rows (`Cycles 2–14`) match cell-for-cell; 2 of 12 labelled cycles (`C5`, `C8`) fail the current §8B-5 rule. |
| **c** | `prev_critique` in Python memory & `cycle_13_meta_critique.md` | **`confirmed`** | `prev_critique` lives in RAM (`autonomous_radar_loop.py` L51, L277–288); `cycle_13_meta_critique.md` is **`not found`** (`False`). |
| **d** | Ecosystem breakdown of all 16 catalog items | **`contradicted`** | `ARCHITECTURE` §8B-1 claimed `12 of 16` Shopify/Atlassian; actual count in `master_product_catalog.csv` is **`11 of 16`** (`7` Shopify + `4` Atlassian/Jira) + `5` other. |
| **e** | Every ban-list, regex, and price floor in miners | **`confirmed`** | Cataloged across all 4 Python tools (`mine_b2b_ecosystems.py` 690L, `mine_switching_and_spend.py` 325L, `mine_marketplace_gaps.py` 302L, `verify_trends_and_killcheck.py` 274L). |
| **f** | Both §1.2-5 explanations for false `100%` clean% | **`confirmed`** | `is_clean_row()` misses `/pull/` URLs (5 C14 rows) & `"i started this"` (1 C14 row); Cycle 3 hit `98.4%` before Phase 0 existed. |
| **g** | `evidence/cycle_NN_signals.csv` for Cycles 2–14 & raw snapshots | **`confirmed`** | All 13 CSVs exist (`910` total rows); zero raw HTML snapshots exist on disk. |
| **h** | Antigravity limits (runtime, `parallel()`, models, path locks) | **`confirmed`** *(partial)* | `parallel()` confirmed; only Gemini model family exposed; no hard `run_workflow` cap documented; per-path locks partially possible via `PreToolUse` `hooks.json`. |
| **i** | v1 files `evidence_run1..6.csv` location & 971-row count | **`confirmed`** | All 6 files exist at `c:\Users\vk7mm\Grind\evidence_run1..6.csv`, summing to exactly **`971` rows**; `INS-035`, `AUT-033`, `AUT-035`, `AGR-032` located. |
| **j** | Provisional per-source `on_topic` & `money_signal` rates | **`confirmed`** *(PROVISIONAL)* | 335 sampled rows labeled across 17 `source_platform` keys (`Atlassian Paid` 100%/90%, `Shopify` 100%/30%, `HN` 23.3%/13.3%, `VSCode`/`WP Plugins` 0%/0%). |
| **k** | Which copy of agent instruction files Antigravity loads | **`confirmed`** *(w/ contradiction)* | Antigravity + `autonomous_radar_loop.py` L25 load `C:\Users\vk7mm\.gemini\config\plugins\product-radar\agents\`, **contradicting** L69 instructing Phase 0 to edit `.agents/agents/`. |

---

## 1. Personal-Data Pattern Scan (Step 0.1 — Paths & Row Numbers ONLY)

> **Privacy Rule Enforced:** Zero matched PII values are printed or stored in this file.  
> **Scope Note:** `startup-research/vendor-refs/` (third-party open-source GitHub repositories) was excluded from Scope A.

### Scope A: `c:\Users\vk7mm\Grind\startup-research\` (`376` files scanned; `31` flagged lines)
- **Curated `cycle_02..14_signals.csv`:** **0 flagged rows** (clean on per-cell scan).
- **Flagged raw JSON caches & markdown files (`31` lines):**
  1. `competitor-research/competitor_intelligence.md` | line `193` | `handle_at`
  2. `discovered-problems/evidence/raw_c3_sw_jira.json` | line `112` | `handle_at`
  3. `discovered-problems/evidence/raw_c3_wp_yoast.json` | line `114` | `handle_at`
  4. `discovered-problems/evidence/raw_c12/gh_issues.json` | line `184` | `handle_at`
  5. `discovered-problems/evidence/raw_c12/hn_targeted.json` | line `196` | `handle_at`
  6. `discovered-problems/evidence/raw_c12/sw_shopify_loyalty.json` | line `31` | `handle_at`
  7. `discovered-problems/evidence/raw_c2/mkt_shopify.json` | line `563` | `handle_at`
  8. `discovered-problems/evidence/raw_c2/sw_mailchimp.json` | line `40` | `handle_at`
  9. `discovered-problems/evidence/raw_c7/sw_docparser.json` | line `31` | `handle_at`
  10. `discovered-problems/evidence/raw_c7/sw_pandadoc.json` | line `22` | `handle_at`
  11. `discovered-problems/evidence/tmp_c13/gh_targeted_c13.json` | lines `175` (`phone`), `189` (`handle_at`), `301` (`handle_at`), `378` (`email`)
  12. `discovered-problems/evidence/tmp_c13/hn_more.json` | line `42` | `email`
  13. `discovered-problems/evidence/tmp_c13/hn_supplement_c13.json` | line `824` | `email`
  14. `discovered-problems/evidence/tmp_c13/hn_targeted_c13.json` | lines `328`, `632`, `640`, `648`, `728`, `752` | `email`
  15. `discovered-problems/evidence/tmp_c13/sw2_webflow.json` | line `31` | `handle_at`
  16. `discovered-problems/evidence/tmp_c14/sw_postman.json` | line `130` | `email`
  17. `opportunities/rejected/cycle_04_rejected.md` | line `20` | `handle_at`
  18. `opportunities/rejected/cycle_11_rejected.md` | line `8` | `handle_at`
  19. `opportunities/shortlisted/cycle_04_competitor_wedge.md` | lines `84`, `89`, `93` | `handle_at`
  20. `opportunities/shortlisted/cycle_04_critic_report.md` | lines `49`, `51` | `handle_at`

### Scope B: `c:\Users\vk7mm\Grind\evidence_run1..6.csv` (`13` flagged rows + `AGR-032` note)
- `evidence_run1.csv`: row `25` (`SBF-024`, `handle_at`), row `61` (`RTL-023`, `handle_at`), row `67` (`RTL-029`, `handle_at`), row `71` (`RTL-033`, `handle_at`), row `105` (`ECM-031`, `handle_at`), row `113` (`ECM-039`, `handle_at`), row `141` (`LOG-027`, `handle_at`), row `146` (`LOG-032`, `handle_at`).
- `evidence_run2.csv`: row `40` (`CON-039`, `handle_at`), row `41` (`CON-040`, `handle_at`), row `146` (`AUT-033`, `vehicle_reg_india`), row `148` (`AUT-035`, `vehicle_reg_india`). *(Note: row `181`, `AGR-032`, exists in `evidence_run2.csv` and did not trigger regexes—owner should manually inspect row `181` if it contains an unformatted personal name.)*
- `evidence_run3.csv`: row `108` (`INS-035`, `pan_india`).

---

## 2. Frozen Copy Verification (Step 0.2)

- **Destination:** `c:\Users\vk7mm\Grind\startup-research_v3_frozen\` (sibling directory, outside `startup-research/`).
- **Copy Method:** `robocopy` (`ROBOCOPY_EXIT: 1`, success).
- **Read-Only Verification:** `4,457` of `4,459` files marked `+R` (`IsReadOnly = True`). The 2 non-readonly files are Windows `>260`-char MAX_PATH files inside `vendor-refs/autocontext/autocontext/benchmarks/skill_reuse/results/...` where `attrib` hits MAX_PATH. All v3 data, tools, audits, instructions, and reports are `100%` read-only.

---

## 3. Forensic Verification Details (`a`–`k`)

### (a) Ratchet Rule in `evaluate_cycle_metrics.py` — **`confirmed`**
- File: `c:\Users\vk7mm\Grind\startup-research\tools\evaluate_cycle_metrics.py` L92–97:
  `elif sources >= 4 and clean_pct >= prev_clean and (survivors >= prev_surv or clean_pct >= prev_clean + 15.0):`
- `sources >= 4` was patched after Cycle 8's critique. Consequently, Cycles 2–8 ran under the pre-C9 formula (without `sources >= 4`), while Cycles 9–14 ran under the post-C9 formula.

### (b) `autoresearch_results.tsv` vs. `ARCHITECTURE_AND_LOOP_BREAKDOWN.md` §8A — **`confirmed`**
All 13 rows (`Cycles 2–14`) in `autoresearch_results.tsv` match §8A cell-for-cell. Recomputing under both formulas confirms Claude's audit:
- **Cycle 5** (`src=3`, `clean=100.0`, `surv=2`, `top=82.2`): logged `IMPROVED` under pre-C9; fails post-C9 (`REGRESSED` because `src < 4`).
- **Cycle 8** (`src=2`, `clean=100.0`, `surv=1`, `top=81.9`): logged `IMPROVED` under pre-C9; fails post-C9 (`REGRESSED` because `src < 4`).
- Cycles 7 (`top: 73.6 -> 71.3`) and 11 (`top: 74.6 -> 71.7`) were labelled `IMPROVED` because the ratchet never inspects `top_score_100`.

### (c) `prev_critique` Memory & `cycle_13_meta_critique.md` — **`confirmed`** (`cycle_13_meta_critique.md` **`not found`**)
- `autonomous_radar_loop.py`: `prev_critique` is held in Python RAM (`L51`, `L53`, `L56`, `L58`, `L83`, `L151`, `L268`, `L277`, `L279`, `L287–288`).
- `c:\Users\vk7mm\Grind\startup-research\audits\cycle_13_meta_critique.md`: **`not found`** (`os.path.exists == False`). Cycle 13 logged to `autoresearch_results.tsv`, but its markdown audit file was never written.

### (d) Ecosystem Breakdown of All 16 Catalog Items — **`contradicted`**
`ARCHITECTURE_AND_LOOP_BREAKDOWN.md` §8B-1 stated `"12 of 16 catalog products = Shopify or Atlassian/Jira"`. Actual count in `final-reports/master_product_catalog.csv` (L2–17) is **`11 of 16`** (`7` Shopify + `4` Atlassian/Jira):
- **Shopify (7):** `C4-CAND-09` (L7), `C5-CAND-01` (L8), `C5-CAND-07` (L9), `C7-CAND-02` (L11), `C8-CAND-05` (L12), `C9-CAND-07` (L13), `C10-CAND-09` (L14).
- **Atlassian/Jira (4):** `C3-CAND-01` (L3), `C3-CAND-03` (L4), `C11-CAND-10` (L16), `C13-CAND-09` (L17).
- **Other (5):** `C2-CAND-07` MailPatch / Email QA SaaS (L2), `C3-CAND-07` WooStripe / WooCommerce (L5), `C4-CAND-02` GitHub Actions macOS Runner (L6), `C6-CAND-01` Vimeo Refugee Video Hosting (L10), `C11-CAND-11` EU CRA Compliance SaaS (L15).

### (e) Miner Ban-Lists, Regexes & Price Floors — **`confirmed`**
1. **`mine_b2b_ecosystems.py` (690 lines):**
   - `BANNED_CONSUMER_GIANTS` (L31–39): drops consumer/enterprise giants (`gmail`, `booking.com`, `tiktok`, `shipbob`, `pirate ship`, `veeqo`, `easyship`, `shippo`, `netsuite`, `sps commerce`, etc.).
   - `BANNED_FREEMIUM_WP_SLUGS` (L41–46): drops 16 massive `$0` WP plugins (`elementor`, `wordpress-seo`, `jetpack`, `wpforms-lite`, `google-site-kit`, `woocommerce`, etc.).
   - `NOISE_COMPLAINT_RE` (L68–71) & `PLATFORM_API_BOUNDARY_RE` (L79–84): drops spam-email complaints and unsolvable Apple Pay post-purchase / 100-variant / Hubdoc flags.
   - `FREE_CORE_ANCHOR_RE` (L74–77), `FREE_LITE_RE` (L242), `MONTHLY_PRICE_RE`/`YEARLY_PRICE_RE` (L255–256): enforces `min_paid >= $29/mo` or `>=$290/yr` on Shopify (`L563–570`) and paid-gate on WP/AMO (`L381`).
   - `cap_source_share(0.35)` (L100, L623), `cap_platform_share(atlassian, 0.20)` (L652), `cap_platform_share(wp_reviews, 0.15)` (L653), `--max-age-days 540` (L233, L621), `is_catalog_duplicate` (L188), `gplay` hard-disabled (L642).
2. **`mine_switching_and_spend.py` (325 lines):** `SELF_PROMO_MARKERS` (L38), `PROMO_NOISE_RE` (L43), `INTENT_MARKERS` (L69), `--max-rows-per-query 4`, `--max-rows-per-entity 3`.
3. **`mine_marketplace_gaps.py` (302 lines):** `--min-installs 10000`, `--max-rating 3.8`, `--stale-days 365` (L252–254).
4. **`verify_trends_and_killcheck.py` (274 lines):** `STOPWORDS` (L35), `DELISTED_RE` (L133), `FREE_ANCHOR_RE` (L137), `MONTHLY_PRICE_RE`/`YEARLY_PRICE_RE` (L141–145), `evaluate_kill_check()` (L190: `AUTO_REJECT` on `0` autocomplete without `>=5` paid reviews `>=$29`, declining HN without paid backing, `<$29` or `$0` core anchor, or delisted URL).

### (f) Cycle 14 False `100%` Cleanliness Explanations — **`confirmed`**
- `evaluate_cycle_metrics.py` `is_clean_row()` (L22–41) does **not** check `"/pull/" in url` and does **not** match `"i started this"` or `"adds "`.
- In `cycle_14_signals.csv`: `C14-SIG-005` (L6), `C14-SIG-007` (L8), `C14-SIG-008` (L9), `C14-SIG-009` (L10), `C14-SIG-010` (L11) all have `/pull/` GitHub PR URLs, and `C14-SIG-055` (L56) says `"To be honest, I started this..."`.
- Cycle 3 already scored `98.4%` before Phase 0 existed (`cycle >= 4`), confirming both blind-spot and early-filter explanations.

### (g) `cycle_02..14_signals.csv` & Raw Snapshots — **`confirmed`**
All 13 files exist (`158, 64, 75, 60, 75, 60, 61, 59, 68, 64, 52, 57, 57` = **`910` rows** total) with uniform 10-column schema. Zero raw HTML snapshots exist on disk.

### (h) Antigravity Limits — **`confirmed`** *(partial)*
- **Workflow runtime / agent caps:** No hard runtime or agent cap documented in `run-workflow/SKILL.md`; Batch 1 ran `1h29m15s`; `with_budget(max_agents=14, max_seconds=1200)` was set inside `autonomous_radar_loop.py` L289–290.
- **`parallel()`:** Confirmed (`run-workflow/SKILL.md` L64).
- **Model families:** Only Gemini family models are exposed (`invoke_subagent`: Neon, Carbon, Helium, Hydrogen, Orchestrator; `run_workflow`: `inherit`, `flash_lite`, `flash`, `pro`). Cross-family model isolation is **not** natively available inside Antigravity.
- **Per-path write permissions:** Supported partially via `PreToolUse` in `hooks.json` (`agy-customizations/docs/hooks.md` L152–240), though user/workspace hooks fail open on malformed output and shell `run_command` writes still require `F0` hash verification.

### (i) v1 `evidence_run1..6.csv` Location & Row Count — **`confirmed`**
Located at `c:\Users\vk7mm\Grind\evidence_run1..6.csv` (`189 + 184 + 180 + 176 + 141 + 101 = 971` rows). `AUT-033`, `AUT-035`, `INS-035`, and `AGR-032` all exist (see Scope B above).

### (j) Provisional Per-Source Labeling (`335` Sampled Rows Across `910` v3 Rows) — **`PROVISIONAL`**

| source_platform | v3 Total | Sampled `n` | `on_topic` % (PROVISIONAL) | `money_signal` % (PROVISIONAL) | `promo` | `filler` | `off_topic` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `shopify_app_store` | 199 | 30 | **100.0%** | **30.0%** | 0 | 0 | 0 |
| `hacker_news` | 195 | 30 | **23.3%** | **13.3%** | 3 | 16 | 4 |
| `atlassian_marketplace_paid` | 138 | 30 | **100.0%** | **90.0%** | 0 | 0 | 0 |
| `app_store_us` | 78 | 30 | **70.0%** | **13.3%** | 0 | 0 | 9 |
| `wordpress_reviews_rss` | 63 | 30 | **100.0%** | **16.7%** | 0 | 0 | 0 |
| `google_play_reviews` | 57 | 30 | **90.0%** | **26.7%** | 0 | 2 | 1 |
| `vscode_marketplace` | 52 | 30 | **0.0%** | **0.0%** | 0 | 30 | 0 |
| `github_issues` | 33 | 30 | **53.3%** | **0.0%** | 2 | 12 | 0 |
| `wordpress_reviews` | 20 | 20 | **100.0%** | **50.0%** | 0 | 0 | 0 |
| `wordpress_org_reviews` | 15 | 15 | **100.0%** | **20.0%** | 0 | 0 | 0 |
| `chrome_web_store` | 13 | 13 | **100.0%** | **0.0%** | 0 | 0 | 0 |
| `apple_app_store` | 12 | 12 | **91.7%** | **0.0%** | 0 | 1 | 0 |
| `wordpress_plugins` | 10 | 10 | **0.0%** | **0.0%** | 0 | 10 | 0 |
| `mozilla_amo_reviews` | 10 | 10 | **100.0%** | **0.0%** | 0 | 0 | 0 |
| `xero_app_store` | 10 | 10 | **100.0%** | **20.0%** | 0 | 0 | 0 |
| `stackexchange_stackoverflow` | 4 | 4 | **25.0%** | **0.0%** | 0 | 3 | 0 |
| `wordpress_support_forum` | 1 | 1 | **100.0%** | **0.0%** | 0 | 0 | 0 |

### (k) Agent Instruction Copy Loaded by Antigravity — **`confirmed`** *(with Contradiction)*
- `GetAllPlugins` RPC loads `C:\Users\vk7mm\.gemini\config\plugins\product-radar\agents\*.md` (verified live).
- `autonomous_radar_loop.py` L25 sets `AGENTS_DIR = r"C:\Users\vk7mm\.gemini\config\plugins\product-radar\agents"`, **contradicting** L69 which told Phase 0 to edit `.agents/agents/`.
