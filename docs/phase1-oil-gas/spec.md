# Phase 1 Build Spec — Oil & Gas: Claude Science on the Governed Base Collateral

**Status:** Draft v0.2 — rewritten after grill session (decisions G1–G12 in `../decision-log.md`).
**Use case:** UC-1 (framework §4.1), reframed as the Phase-1 leg of the two-domain arc.
**Parent:** `../requirements-framework.md`; grill outcomes in `../decision-log.md`; vocabulary in `../../CONTEXT.md`.

## 0. What this is, in one paragraph

An internal **capability-validation demo** (G1) that teaches practitioners what Claude Science's chassis does that **base Claude Code does not** (G2): the always-on reviewer (F2), reproducibility packaging (F3), and managed remote compute (F5). It is built **on top of the existing `~/code/oil-and-gas-semantic` substrate** (G7) — a mature, tested reference-collateral project (OSDU/PDM synthetic-data generator with co-generated gold answers, a governed OSI v1.0 semantic layer, an LPG knowledge layer, and a provenance-emitting reference agent). We do not rebuild any of that; we consume it as a path dependency and demonstrate the chassis on top. Phase 1 is oil & gas because that is where the practice's real semantic investment already lives; **Phase 2 is retail (M5)** — the portability exhibit that proves the chassis is industry-agnostic (G6).

## 1. Thesis and audience

- **Audience (G1):** practice practitioners + a few trusted technical clients who will poke at it. Success = a skeptic agrees the reviewer gate and managed compute are real and expensive to hand-roll.
- **Differentiation baseline (G2):** base Claude Code (which already has MCP connectors, skills, sub-agents). The demo must make the *delta* legible — F2/F3/F5 — not re-show what base Claude Code already does.
- **Quality bar (G5):** a **reference example**, analogous to Anthropic's life-sciences samples — credible and interesting as an industry port. Simplicity is the default posture, loosened where complexity buys demo robustness. What never loosens: **no orchestration/agent-framework code** (we would be rebuilding the platform we're selling — XC-4).
- **Two-domain arc (G6):** Phase 1 oil & gas (high reuse), Phase 2 retail (M5). The arc *proves* "industry-agnostic," rather than asserting it.

## 2. The two legs (one thesis)

Phase 1 exercises the chassis through two complementary legs sharing one data substrate.

| Leg | Exercises | Workload | Reviewer (F2) gates against | Remote compute (F5) |
|-----|-----------|----------|------------------------------|---------------------|
| **A — Governance** (G8) | F1 / F2 / F7 | An **LLM agentic variant** answers a business question over the governed OSI metrics | governed metric **+** co-generated gold | none (local query) |
| **B — Simulation** (G9–G11) | **F5** / F2 / F3 | A **reservoir ensemble → probabilistic reserves** (P10/P50/P90 EUR), history-matched to the substrate's production | every reserves figure ↔ an **actual realization that ran** | **Modal fan-out** of N realizations |

**Why two legs.** Leg A alone is governed *retrieval* — base Claude Code plus an MCP server can approximate it, so it under-demonstrates the differentiator. Leg B makes **F5 honest** (real remote compute, not narration) and gives the reviewer a second, domain-real thing to gate: the **reserves-audit** exhibit — *"every recovery figure traces to the exact realization, deck, and environment that produced it"* (the SEC-reserves pitch, framework §4.1).

### 2.0 Session forking beat (F6, G13)

Load the substrate dataset **once** into session memory, then **fork** to run the deterministic baseline (the oracle) and the fallible LLM agentic variant on the *same* question, side by side. This exercises F6 (memory + forking) and makes the Leg-A story visceral: the fork shows the LLM's answer diverging from the oracle *before* the reviewer gates it. A demo beat + runbook step, not new code.

### 2.1 Leg A detail — LLM agent gated by gold (G8)

The substrate's `oag-answer` is a **deterministic semantic baseline** — it *cannot* be wrong, so re-running it demonstrates nothing. Instead:

- Claude Science runs an **LLM-driven agentic variant** (the open agent layer, substrate ADR 0005) over the same base collateral. Being an LLM, it is *fallible*: it may author ad-hoc SQL instead of selecting the governed metric, pick `expected_gas` when asked about oil, or surface a plausible-but-unreconciled number.
- The **F2 reviewer reconciles** every surfaced number against (a) the governed OSI metric definition and (b) the co-generated gold answer, and **blocks drift** before it reaches the reader.
- The deterministic baseline + gold is the **oracle**, not a competitor to the demo.
- **The money shot (G2):** base Claude Code hands you the LLM's number; Claude Science reconciles it against governed truth and blocks the bad one — automatically.

### 2.2 Leg B detail — reservoir ensemble → probabilistic reserves (G9–G11)

- **Engine (G10):** a lightweight numerical reservoir model (single/two-phase finite-difference or Buckley-Leverett), **wrap-first** — wrap a compact existing Python library; fall back to a small numpy kernel only if none fits. Per-realization cost must be **real seconds** so the fan-out is honest, not theatrical. OPM Flow (framework's B2) is the documented credibility-max stretch; Monte Carlo decline curves (B1) the fallback if B3's per-realization cost can't justify remote compute.
- **History-matching target:** the substrate's **synthetic production data** *is* the "history" the ensemble matches against — the two legs share one data foundation. Monte Carlo prior ensemble → optional ES-MDA update (framework §4.1).
- **Compute (G11):** **Modal-primary** (the literal "draft a plan → ask before reaching resources → fan out → scale one-to-hundreds" behavior), **local-multiprocessing fallback** so the demo never hard-fails offline. No HPC available; SSH/HPC path is narrated, not built.
- **Reviewer gate (F2):** every reported reserves figure (P50 EUR, etc.) must trace to a realization that actually ran; hallucinated recovery numbers are blocked.

## 3. Architecture

```
Claude Science coordinator (F1)                         ── provided by platform
   ├── [F6] load dataset once, fork: baseline (oracle) vs LLM agent (G13)
   ├── Leg A: LLM agentic answer via semantic-layer connector (F7)
   │        └── reviewer reconciles vs governed metric + gold (F2)
   └── Leg B: ensemble → probabilistic reserves
            ├── reservoir-sim connector (wrap engine, F7)
            ├── Modal fan-out of N realizations (F5)
            └── reviewer reconciles reserves ↔ actual realizations (F2)

Dependency (path dep, untouched):  ~/code/oil-and-gas-semantic
   oag_generator  → OSDU/PDM synthetic data + gold answers
   oag_semantic   → OSI metrics, DuckDB reference compile, LPG, baseline agent + provenance

We build: the semantic-layer connector, the LLM-agent skill, the reconcile-report skill,
          the reservoir-sim connector, the Modal fan-out skill, and the demo runbook.
We do NOT build: agents/orchestration, the semantic layer's metrics, the generator, the gold oracle.
```

**Load-bearing platform dependency:** the reviewer must be pointable at our custom sources of truth — the OSI metrics and the gold answers (Q-P3). Resolved in Phase 0 as a **branch selection**, not go/no-go (G4).

## 4. Components (everything we write)

| # | Component | Form | Notes |
|---|-----------|------|-------|
| C0 | Substrate consumption | `pyproject.toml` uv path dep on `oag-generator` | No vendoring, no submodule (G7). |
| C1 | Semantic-layer connector | single-file MCP server (F7) | Thin wrapper over `oag_semantic`'s governed-metric access + gold — the "governed semantic layer as a connector" (G14). Makes F7 central to Leg A, not just Leg B. |
| C2 | Leg-A LLM-agent skill | Claude Science skill (F8) | Prompts the agentic variant to answer *through the C1 connector*; emits the substrate's answer-submission schema with provenance. |
| C3 | `reconcile-report` skill | Claude Science skill (F8) | Extract surfaced numbers → query OSI metric + gold → diff → pass/fail table. **Built unconditionally** as the "what the chassis saves you vs base Claude Code" exhibit (G4). |
| C4 | Reservoir-sim connector | single-file MCP server (F7) | Wraps the B3 engine. **Primary: the ~120-line numpy IMPES kernel** (validated S4b: 128²≈6 s/realization, no external dep, direct runtime dial; prototype in `spikes/reservoir-kernel/`). `TPFA-ResSim` remains an option for extra physics credibility at the cost of a maintained external dep. One realization per call, parameter draws in; grid sized ≥128² so the Modal fan-out is honest (AC-5). |
| C5 | Ensemble fan-out skill | Claude Science skill (F5/F8) | Draws parameters, dispatches N realizations to Modal (local fallback), aggregates P10/P50/P90 EUR, history-matches to substrate production. |
| C6 | Reviewer assets | prompt/checklist assets | What the reviewer traces and the tolerance rules, for both legs. Shape depends on Q-P3. |
| C7 | Demo runbook | `demo-script.md` | Beat-by-beat, both legs, incl. the session fork (F6, G13), the planted drift (Leg A), and a reserves-trace check (Leg B). |

Rule of thumb: if a component needs a base class, it is too big — split it or cut it (G5 caveat aside).

## 5. Phase 0 spike (branch selection, before build)

Resolve against the actual beta (Max plan, this machine — G3), in order:

1. **Q-P3** — can the reviewer gate on our custom sources of truth (OSI metrics + gold)? → selects the reviewer branch (G4). Either outcome ships; a negative is documented as a platform finding and the `reconcile-report` skill (C2) becomes the gate.
2. **Q-P2** — how are custom connectors authored/registered (MCP URL, local wrapper, auth)? → determines C3 packaging. **The one true kill-condition:** if custom connectors don't work at all, F7 and the premise collapse.
3. **Q-P4** — Modal cost/quota/egress for the ensemble fan-out (G11).
4. **NEW — Q-B3** — does a wrappable lightweight Python reservoir-sim library exist, or must we write the numpy kernel? Guards the thinness bar (G5) before we commit to writing physics (G10).
5. **Q-P1** — what does a reproducibility package contain for arbitrary (non-bio) artifacts? → how much of the F3 story is native vs. narrated.

Exit criterion: a one-page memo per question in `../decision-log.md`, each marked **confirmed / refuted / partial**, plus the selected Q-P3 branch and the C3 engine choice.

## 6. Target repo layout (post-spike)

```
pyproject.toml            # C0 — uv path dep on ../oil-and-gas-semantic
connectors/
  semantic_layer/
    server.py             # C1 — MCP server over oag_semantic governed metrics + gold (G14)
  reservoir_sim/
    server.py             # C4 — MCP server wrapping the B3 engine (kernel from spikes/)
skills/
  legA-governed-answer/   # C2 — LLM agentic variant via the C1 connector
  reconcile-report/       # C3 — built unconditionally (G4)
  reserves-ensemble/      # C5 — Modal fan-out + aggregation
spikes/
  reservoir-kernel/       # validated S4b prototype → graduates into connectors/reservoir_sim/
docs/
  phase1-oil-gas/spec.md  # this file
  phase1-oil-gas/demo-script.md   # C7
  decision-log.md
  feature-map.md
  phase0-spike-plan.md
CONTEXT.md
```

## 7. Stub register (declared synthetic/coarsened content)

- The substrate's data is **synthetic and deterministic** by design (that is what makes gold answers possible) — disclosed, not a limitation.
- The **planted drift** in Leg A (the LLM answer the reviewer catches) is scripted for the demo — disclosed in the runbook, never passed off as an organic catch.
- Leg B's reservoir model is a **lightweight** stand-in for full numerical simulation (B3, not OPM Flow) — disclosed; the F5 *capability* is what's demonstrated, not simulator fidelity.
- Reduced realization count for a laptop-scale local fallback vs. the Modal fan-out.

## 8. Acceptance criteria

- **AC-1 (XC-1, both legs):** no surfaced number reaches the final report without a reconciliation trace — Leg A to the governed metric + gold, Leg B to an actual realization. The planted Leg-A drift is caught and blocked live.
- **AC-2 (XC-2):** every surfaced figure/table carries a reproducibility package; a cold re-run reproduces the report.
- **AC-3 (XC-3):** the substrate data stays local except for the explicitly approved Modal fan-out; the demo can run fully local if Modal is declined (G11).
- **AC-4 (XC-4):** the repo contains **zero orchestration/agent-framework code** (G5) — the build-vs-buy story is demonstrable by pointing at the file tree.
- **AC-5 (F5 honesty):** Leg B's per-realization cost is high enough that the Modal fan-out measurably beats local — F5 is *shown*, not narrated. If it isn't, the engine choice (G10) is revisited before the demo.
- **AC-6 (differentiation, G2):** the runbook explicitly contrasts each beat with what base Claude Code would do, so the F2/F3/F5 delta is legible.

## 9. Milestones

1. **M0 — Spike memo** (§5): Q-P3/P2/P4/B3/P1 resolved; reviewer branch + engine choice recorded. *(S0/S4/S4b done — local footing + Leg-B engine confirmed; beta probes S1/S2/S3/S5 remain.)*
2. **M1 — Substrate wired:** C0 path dep; semantic-layer connector (C1); deterministic baseline + gold queryable from a Claude Science session; LLM agentic variant (C2) answering the hero question; the F6 baseline-vs-LLM fork (G13).
3. **M2 — Leg A gate:** `reconcile-report` (C3) + reviewer blocking the planted drift against governed metric + gold.
4. **M3 — Leg B local:** reservoir-sim connector (C4, kernel from `spikes/`) + ensemble skill (C5) producing P10/P50/P90 EUR locally, history-matched to substrate production; reserves traced to realizations.
5. **M4 — Leg B remote:** Modal fan-out demonstrated (F5), local fallback verified.
6. **M5 — Demo:** runbook (C7), dry-run of both legs incl. the fork, planted drift + reserves trace, reproducibility re-run (AC-2), base-Claude-Code contrast written (AC-6).

## 10. Cross-references

- Portable capability through-line: **governed-metric reconciliation** (G12) — the mechanism Phase 2 retail inherits.
- Phase 2 retail: `../phase2-retail/README.md`.
- Backlogged: UC-2 finance (`../backlog/uc2-finance.md`).
