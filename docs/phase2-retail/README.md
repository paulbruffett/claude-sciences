# Phase 2 — Retail (M5): the portability exhibit

**Status:** Planned, thinly specified on purpose (G6, G12). Full definition deferred until Phase 1 lands, because Phase 2's shape depends on Phase 1 learnings. Original framing: requirements framework §4.3 (UC-3).

## Role in the two-domain arc

Phase 2 is what makes the demo's thesis *provable* rather than asserted: the **same chassis** (F2 reviewer, F3 reproducibility, F5 compute), pointed at a **completely different domain**, still works. Oil & gas (Phase 1) reuses the practice's existing substrate; retail reuses only the *pattern* — that contrast is the point.

## What carries over, and what doesn't

- **Carries over — the portable capability (G12):** **governed-metric reconciliation.** The reviewer gates the agent's surfaced numbers against finance-signed governed metrics. This is the industry-agnostic through-line.
- **Does NOT carry over:** **gold-answer reconciliation.** M5 is *real* data — there is no co-generated deterministic gold. So the reviewer's source of truth in retail is the **governed semantic layer alone**. (Do not synthesize a retail dataset with gold to force symmetry — it throws away M5's real-benchmark credibility and duplicates the substrate's machinery.)

## Provisional shape (to be firmed up post-Phase-1)

- **Dataset:** real **M5** (Walmart; ~3k products × 10 stores), demo slice TBD (California FOODS is the leading candidate — big enough for fan-out, small enough to iterate).
- **Modeling:** hierarchical forecasting (statistical baselines + LightGBM + MinT reconciliation, the M5-winning family); report **WRMSSE** per the M5 definition on the slice, with the slice-vs-leaderboard comparability caveat disclosed.
- **Governed layer:** a retail semantic layer as the F7 connector (dbt MetricFlow / Cortex / Databricks — decided at Phase-2 kickoff; local-first favored, consistent with Phase 1).
- **Reviewer:** governed-metric gate only (no gold).
- **Compute (F5):** per-series / per-fold training fan-out to Modal, mirroring Phase 1's compute story.
- **Deferred within retail:** MMM and inventory legs (framework §4.3 v2), Neo4j substitution graph.

## Open questions carried

Q-R1 (semantic-layer target), Q-R2 (synthetic media-spend for MMM — only if MMM is pulled in), Q-R3 (slice scope). See framework §7.4.
