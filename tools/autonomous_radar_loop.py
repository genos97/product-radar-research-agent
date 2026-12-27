"""
Product Radar v3 — Autonomous Self-Improving Turbo Discovery Workflow
Runs Cycles start_cycle .. start_cycle + max_cycles - 1 continuously.
Each cycle:
  0. Applies concrete upgrades from the previous cycle's Meta-Self-Critic (for c >= 4)
  1. Hunts non-cliché shifts & mines verbatim buyer complaints (mine_b2b_ecosystems.py + mine_switching_and_spend.py + search_web/obscura)
  2. Early Kill-Check (5 Hard Gates A-E + verify_trends_and_killcheck.py)
  3. Parallel 3-Specialist Evaluation (Competitor/Wedge, Distribution/Attention, Commercial/MoR)
  4. Independent Fatal Flaw Critic + Live URL Audit + Master Catalog Update
  5. Locked Scalar Evaluator (evaluate_cycle_metrics.py -> autoresearch_results.tsv) + Independent Meta-Self-Critic
"""

import json

DOMAIN_THEMES = {
    3: "Atlassian Cloud Paid Apps (Jira/Confluence/JSM) + WordPress/WooCommerce Real 1-3 Star Paid Plugin Reviews + Mozilla AMO / Browser Extensions",
    4: "AI-Coding / MCP / Vibe-Coding / DevOps & GitHub Actions Ecosystem Pain (excluding FlakeGuard & VaultFill) + Paid Developer Tool Pricing Backlash",
    5: "Paid E-Commerce Seller Ops (Shopify / Amazon / Etsy paid apps & fees) + Paid Spreadsheet/Notion/Gumroad Templates Ready for SaaS Conversion",
    6: "Agency / Marketing Ops / Analytics / Video & Podcast Production Tools + Private-Equity Acquisition Pricing Rug-Pulls + Seat-Tax Unbundling",
    7: "Self-Serve Document/PDF/Data-Cleanup/Migration Tools + EU Accessibility (EAA/WCAG) & Compliance Micro-Tools + Google Play Prosumer/Field-Service Paid Apps",
}

BASE = r"c:\Users\vk7mm\Grind\startup-research"
AGENTS_DIR = r"C:\Users\vk7mm\.gemini\config\plugins\product-radar\agents"

UPGRADE_SCHEMA = {
    "type": "object",
    "properties": {
        "cycle": {"type": "integer"},
        "clean_pct": {"type": "number"},
        "survivors_count": {"type": "integer"},
        "top_defects": {"type": "array", "items": {"type": "string"}},
        "new_open_source_resources": {"type": "array", "items": {"type": "string"}},
        "concrete_upgrades_for_next_cycle": {"type": "array", "items": {"type": "string"}},
        "next_cycle_focus": {"type": "string"},
    },
    "required": ["cycle", "top_defects", "new_open_source_resources", "concrete_upgrades_for_next_cycle", "next_cycle_focus"],
}


async def safe_agent(coro, label, fallback=None):
    try:
        return await coro
    except BudgetExceeded:
        raise
    except Exception as e:
        log(f"[WARN] {label} failed: {e}")
        return fallback


async def run_cycle(cycle, prev_critique):
    c_str = f"{cycle:02d}"
    default_theme = DOMAIN_THEMES.get(cycle, (prev_critique or {}).get("next_cycle_focus") or "High-WTP B2B/Prosumer Paid Ecosystem Gaps & Pricing Rug-Pulls")

    # ── Phase 0: Apply Self-Critique Upgrades (c >= 4) ──
    if cycle >= 4 and prev_critique:
        phase(f"Cycle {cycle}: 0. Apply Self-Critique Upgrades")
        upgrades_json = json.dumps(prev_critique, indent=2)
        res0 = await safe_agent(
            agent(
                f"""Apply the previous cycle's Meta-Self-Critic upgrades BEFORE Cycle {cycle} begins.
Previous Meta-Critique JSON:
{upgrades_json}

Instructions:
1. Read `c:\\Users\\vk7mm\\Grind\\startup-research\\audits\\cycle_{cycle-1:02d}_meta_critique.md`.
2. Implement up to 2 concrete, safe improvements in `c:\\Users\\vk7mm\\Grind\\startup-research\\tools\\` (e.g., tighter noise filters, new unblocked endpoint, or better query heuristics) or `.agents/agents/` — NEVER touch `evaluate_cycle_metrics.py` (locked evaluator) and NEVER write product app code.
3. Run `python -m py_compile` on any edited `.py` file to verify zero syntax errors.
4. Call `finish` with a 1-paragraph summary of what was upgraded and verified.""",
                schema={"type": "string"},
                role=f"C{cycle} Self-Upgrade Applier",
                type_name="self",
            ),
            f"C{cycle} Upgrade",
            "Skipped upgrade",
        )
        log(f"Cycle {cycle} Phase 0: {res0}")

    # ── Phase 1: Ecosystem Shift Hunting & Signal Mining ──
    phase(f"Cycle {cycle}: 1. Shift Hunting & Signal Mining")
    shift_prompt = f"""Read `{AGENTS_DIR}\\ecosystem-shift-hunter.md`, `{BASE}\\discovered-problems\\tested_topics_memory.json`, and `{BASE}\\final-reports\\master_product_catalog.csv`.
Target Domain Theme for Cycle {cycle}: {default_theme}
Also consider any Meta-Self-Critic guidance: {json.dumps((prev_critique or {}).get('next_cycle_focus', ''))}.

Use `search_web` if needed to spot fresh 2025-2026 pricing rug-pulls, paid add-on pain, or regulatory deadlines in this theme.
Return 6-8 concrete, non-cliché search queries (avoiding ALL killed_topics, surviving_topics, and master_product_catalog.csv entries, and excluding $0 freemium categories, physical 3PLs, and enterprise ERPs) plus 10-12 candidate problem directions. Call `finish`."""

    shift_targets = await safe_agent(
        agent(
            shift_prompt,
            schema={
                "type": "object",
                "properties": {
                    "queries": {"type": "array", "items": {"type": "string"}},
                    "rationale": {"type": "string"},
                },
                "required": ["queries", "rationale"],
            },
            role=f"C{cycle} Ecosystem Shift Hunter",
            type_name="self",
        ),
        f"C{cycle} Shift Hunter",
        {"queries": ["jira automation", "confluence export", "woocommerce subscriptions", "github actions"], "rationale": "fallback"},
    )
    queries = (shift_targets or {}).get("queries", [])[:6]
    log(f"Cycle {cycle} Queries: {queries}")

    signals_csv = rf"{BASE}\discovered-problems\evidence\cycle_{c_str}_signals.csv"
    miner_prompt = f"""Read `{AGENTS_DIR}\\signal-miner.md` and `{BASE}\\discovered-problems\\tested_topics_memory.json`.
Execute the v3 Python miners via `run_command` for these queries: {json.dumps(queries)}
- Run `python mine_b2b_ecosystems.py --query "<q>" --sources atlassian,wp_reviews,amo,gplay --exclude-memory "..\\discovered-problems\\tested_topics_memory.json" --out-json ...`
- Run `python mine_switching_and_spend.py --topic "<q>" --sources hn,stackexchange --exclude-memory "..\\discovered-problems\\tested_topics_memory.json" --out-json ...`
- Optionally supplement with `obscura` or `search_web` for Chrome/Shopify/Gumroad paid gaps.
Merge 40-80 CLEAN verbatim buyer-complaint rows into `{signals_csv}` with columns:
`signal_id,channel,source_platform,target_product_or_topic,url,date,installs_or_engagement,rating_or_score,spend_signal,verbatim_quote`
STRICT BANS: zero marketing blurbs, zero Show HN self-promos, zero consumer giants (Gmail/Booking/TikTok/iMovie), zero vertexaisearch redirects.
Group signals into 10-12 distinct candidate problem clusters (each with ID `C{cycle}-CAND-01`..`12`, problem summary, primary URLs, and existing spend signal) and call `finish`."""

    mined = await safe_agent(
        agent(
            miner_prompt,
            schema={
                "type": "object",
                "properties": {
                    "signals_count": {"type": "integer"},
                    "candidates": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "name": {"type": "string"},
                                "summary": {"type": "string"},
                                "urls": {"type": "array", "items": {"type": "string"}},
                            },
                            "required": ["id", "name", "summary"],
                        },
                    },
                },
                "required": ["signals_count", "candidates"],
            },
            role=f"C{cycle} Signal Miner",
            type_name="self",
        ),
        f"C{cycle} Signal Miner",
        {"signals_count": 0, "candidates": []},
    )
    candidates = (mined or {}).get("candidates", [])
    log(f"Cycle {cycle} Mined: {(mined or {}).get('signals_count', 0)} signals, {len(candidates)} candidates")
    if not candidates:
        return prev_critique

    # ── Phase 2: Early Kill-Check (5 Hard Gates) ──
    phase(f"Cycle {cycle}: 2. Early Kill-Check (5 Hard Gates)")
    rejected_md = rf"{BASE}\opportunities\rejected\cycle_{c_str}_rejected.md"
    kill_prompt = f"""Read `{AGENTS_DIR}\\early-kill-checker.md`, `{BASE}\\instructions\\rejection-criteria.md`, and `{BASE}\\instructions\\research-standards.md`.
Screen these {len(candidates)} Cycle {cycle} candidates against ALL 5 Hard Gates (A-E) and live incumbent pricing/changelogs (run `verify_trends_and_killcheck.py` + `search_web`!):
{json.dumps(candidates, indent=2)}

Write ALL killed candidates to `{rejected_md}` with exact failed Gate(s), canonical URL, and kill reason.
Advance ONLY the 4-6 strongest Gate-passing candidates (zero quota padding). Call `finish`."""

    gate_res = await safe_agent(
        agent(
            kill_prompt,
            schema={
                "type": "object",
                "properties": {
                    "killed_count": {"type": "integer"},
                    "survivors": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "name": {"type": "string"},
                                "wedge": {"type": "string"},
                                "urls": {"type": "array", "items": {"type": "string"}},
                            },
                            "required": ["id", "name", "wedge"],
                        },
                    },
                },
                "required": ["killed_count", "survivors"],
            },
            role=f"C{cycle} Early Kill-Checker",
            type_name="self",
        ),
        f"C{cycle} Early Kill-Checker",
        {"killed_count": len(candidates), "survivors": []},
    )
    survivors = (gate_res or {}).get("survivors", [])[:6]
    log(f"Cycle {cycle} Gate Survivors: {len(survivors)} (killed {(gate_res or {}).get('killed_count', 0)})")

    if survivors:
        # ── Phase 3: Parallel Specialist Evaluation ──
        phase(f"Cycle {cycle}: 3. Parallel Specialist Evaluation")
        cw_path = rf"{BASE}\opportunities\shortlisted\cycle_{c_str}_competitor_wedge.md"
        da_path = rf"{BASE}\opportunities\shortlisted\cycle_{c_str}_distribution_attention.md"
        cm_path = rf"{BASE}\opportunities\shortlisted\cycle_{c_str}_commercial_mor.md"

        surv_json = json.dumps(survivors, indent=2)
        specs = [
            (
                f"C{cycle} Competitor & Wedge",
                f"Read `{AGENTS_DIR}\\competitor-wedge-analyst.md`. Evaluate these candidates across all 3 competitive layers using `search_web` for live pricing and reviews:\n{surv_json}\nWrite your full dossier to `{cw_path}` and call `finish`.",
            ),
            (
                f"C{cycle} Distribution & Attention",
                f"Read `{AGENTS_DIR}\\distribution-attention-architect.md`. Evaluate these candidates (15s silent demo storyboard, K>0 loop, ASO/SEO pull, <3 min onboarding):\n{surv_json}\nWrite your full dossier to `{da_path}` and call `finish`.",
            ),
            (
                f"C{cycle} Commercial & MoR",
                f"Read `{AGENTS_DIR}\\commercial-mor-analyst.md`. Evaluate these candidates (WTP proof, bottom-up TAM/SAM/SOM, churn cliff, Day-1 MoR via Paddle/Polar/Dodo/Shopify/Atlassian — note Lemon Squeezy wound down):\n{surv_json}\nWrite your full dossier to `{cm_path}` and call `finish`.",
            ),
        ]
        await parallel(specs, lambda s: safe_agent(agent(s[1], schema={"type": "string"}, role=s[0], type_name="self"), s[0], "failed"))

        # ── Phase 4: Independent Fatal Flaw Critic & Master Catalog ──
        phase(f"Cycle {cycle}: 4. Fatal Flaw Critic & Master Catalog")
        critic_path = rf"{BASE}\opportunities\shortlisted\cycle_{c_str}_critic_report.md"
        report_path = rf"{BASE}\final-reports\cycle_{c_str}_product_radar_report.md"
        scorecard_path = rf"{BASE}\final-reports\cycle_{c_str}_scorecard.csv"

        critic_prompt = f"""Read `{AGENTS_DIR}\\fatal-flaw-critic.md`, `{BASE}\\instructions\\scoring-framework.md`, `{cw_path}`, `{da_path}`, and `{cm_path}`.
1. Run an independent zero-sycophancy Fatal Flaw teardown using `search_web` to verify whether incumbents already bundled this, APIs forbid it, or margins/distribution fail.
2. Write `{critic_path}`, append any P0 kills to `{rejected_md}`, and update `{BASE}\\discovered-problems\\tested_topics_memory.json` (adding all tested topics and mined URLs).
3. Run a quick Python HTTP check on all URLs you cite in the final report (never use vertexaisearch redirects).
4. Score survivors using the exact v2/v3 formula (`1.5*Dem + 1.5*Att + 1.5*Dist + 1.2*Wedge + 1.0*Sev + 1.0*Freq + 0.8*Conv + 0.5*Tech + 0.5*Price + 0.5*Time`).
5. Write `{report_path}` and `{scorecard_path}` (columns: `id,concept,verdict,score_100,evidence_confidence,dem_15,att_15,dist_15,wedge_12,sev_10,freq_10,conv_8,tech_5,price_5,time_5,est_som_arr,mor_stack`).
6. For any survivor with `verdict` NOT containing `REJECT` and `score_100 >= 70`, append it to `{BASE}\\final-reports\\master_product_catalog.csv` and `{BASE}\\final-reports\\master_product_catalog.md` (avoiding duplicates).
Call `finish` with a concise summary."""

        await safe_agent(
            agent(critic_prompt, schema={"type": "string"}, role=f"C{cycle} Fatal Flaw Critic & Publisher", type_name="self"),
            f"C{cycle} Fatal Flaw Critic",
            "Critic failed",
        )
    else:
        # Write empty scorecard so evaluator runs cleanly
        scorecard_path = rf"{BASE}\final-reports\cycle_{c_str}_scorecard.csv"
        await safe_agent(
            agent(
                f"Write an empty header-only CSV to `{scorecard_path}` with header `id,concept,verdict,score_100,evidence_confidence,dem_15,att_15,dist_15,wedge_12,sev_10,freq_10,conv_8,tech_5,price_5,time_5,est_som_arr,mor_stack` and update `{BASE}\\discovered-problems\\tested_topics_memory.json` with these tested topics: {json.dumps([c.get('name') for c in candidates])}. Call `finish`.",
                schema={"type": "string"},
                role=f"C{cycle} Empty Scorecard Logger",
                type_name="self",
            ),
            f"C{cycle} Empty Logger",
            "done",
        )

    # ── Phase 5: Independent Meta-Self-Critic & Ratchet ──
    phase(f"Cycle {cycle}: 5. Meta-Self-Critic & Ratchet")
    meta_path = rf"{BASE}\audits\cycle_{c_str}_meta_critique.md"
    meta_prompt = f"""Read `{AGENTS_DIR}\\meta-self-critic.md`.
Forget that you ran Cycle {cycle}. Audit Cycle {cycle} with cold, fresh eyes:
1. Run via `run_command`:
   `python {BASE}\\tools\\evaluate_cycle_metrics.py --cycle {cycle} --signals-csv "{signals_csv}" --scorecard-csv "{BASE}\\final-reports\\cycle_{c_str}_scorecard.csv" --catalog-csv "{BASE}\\final-reports\\master_product_catalog.csv" --candidates-screened {len(candidates)} --gate-pass-count {len(survivors)}`
2. Inspect `{signals_csv}`, `{rejected_md}`, `{BASE}\\final-reports\\cycle_{c_str}_scorecard.csv`, and `{BASE}\\audits\\autoresearch_results.tsv`.
3. Search GitHub or web (`search_web`) for 1-2 open-source tools, APIs, or agent skills that directly fix Cycle {cycle}'s #1 bottleneck.
4. Write `{meta_path}` with measured defects, new resources, and concrete upgrades for Cycle {cycle+1}.
5. Call `finish` matching the exact JSON schema."""

    next_critique = await safe_agent(
        agent(meta_prompt, schema=UPGRADE_SCHEMA, role=f"C{cycle} Meta-Self-Critic", type_name="self"),
        f"C{cycle} Meta-Self-Critic",
        prev_critique,
    )
    log(f"Cycle {cycle} Meta-Critique: {json.dumps(next_critique)}")
    return next_critique


async def main():
    start_cycle = int(args.get("start_cycle", 3))
    max_cycles = int(args.get("max_cycles", 6))
    prev_critique = None
    if start_cycle >= 4:
        prev_critique = {
            "cycle": start_cycle - 1,
            "next_cycle_focus": "Read startup-research/audits/cycle_{0:02d}_meta_critique.md for exact upgrades and next_cycle_focus. Enforce >=4 distinct B2B sources (Atlassian, WordPress Reviews RSS, Mozilla AMO, Google Play Prosumer, Trustpilot/G2, HN, GitHub) and zero repeats from master_product_catalog.csv or tested_topics_memory.json.".format(start_cycle - 1),
        }

    for c in range(start_cycle, start_cycle + max_cycles):
        log(f"=== STARTING AUTONOMOUS CYCLE {c} ===")
        try:
            prev_critique = await with_budget(
                lambda: run_cycle(c, prev_critique),
                max_agents=14,
                max_seconds=1200,
            )
        except BudgetExceeded as be:
            log(f"[BUDGET] Cycle {c} hit boundary: {be}")
        except Exception as e:
            log(f"[ERROR] Cycle {c} failed: {e}")

    return f"Completed autonomous batch Cycles {start_cycle}..{start_cycle + max_cycles - 1}"


await main()
