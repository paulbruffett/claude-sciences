# Claude Science — Non-Bio Accelerator (two-domain capability demo)

An internal **capability-validation demo** of Claude Science's transferable chassis — the always-on reviewer (F2), reproducibility packaging (F3), and managed remote compute (F5) — for practitioners. It teaches what Claude Science does that **base Claude Code does not**, and proves the chassis is industry-agnostic by demonstrating it across **two domains**.

## The arc

| Phase | Domain | Reuse | Role |
|-------|--------|-------|------|
| **1 (active)** | Oil & gas | Builds on the existing `~/code/oil-and-gas-semantic` substrate | High-reuse lead: governed reconciliation + remote-compute reservoir simulation |
| **2 (planned)** | Retail (M5) | Reuses only the *pattern* | The portability exhibit — same chassis, fresh domain |
| Backlog | Finance (SR 11-7) | — | Retained; strongest regulatory-validation narrative |

**Why this shape:** the practice's real semantic-layer investment already exists, in oil & gas (`oil-and-gas-semantic`: an OSDU/PDM synthetic-data generator with co-generated gold answers, a governed OSI v1.0 semantic layer, an LPG knowledge layer, and a provenance-emitting reference agent). Leading there maximizes reuse; retail then proves portability. This overturns the framework's original "lead with retail" recommendation on new evidence — see decision **G6** in `docs/decision-log.md`.

## What the Phase-1 demo shows (two legs, one thesis)

- **Leg A — Governance (F1/F2/F7).** Claude Science runs a *fallible LLM agent* over the governed metrics; the reviewer reconciles every surfaced number against the governed metric **and** the co-generated gold, and blocks drift before it reaches you. Base Claude Code would just hand you the number.
- **Leg B — Simulation (F5/F2/F3).** A lightweight reservoir ensemble → probabilistic reserves (P10/P50/P90), fanning realizations to **Modal** (local fallback); the reviewer traces every reserves figure to a realization that actually ran — the reserves-audit exhibit.

The **portable capability** carried into Phase 2 is **governed-metric reconciliation** (gold answers are a Phase-1-only bonus of synthetic data).

## What this repo is (and is not)

It holds **accelerator assets Claude Science consumes** — MCP connectors, custom skills, a demo runbook — and **consumes `oil-and-gas-semantic` as a path dependency** (no vendoring). It does **not** contain agents, orchestration, or a review loop — those are the chassis being demonstrated. If we find ourselves writing agent plumbing, we are rebuilding the platform we're trying to sell.

## Repo map

```
CONTEXT.md                       # ubiquitous-language glossary (domain model)
docs/
├── requirements-framework.md    # v0.1 discovery framework (all three use cases)
├── decision-log.md              # grill outcomes G1–G12 + Phase-0 spike memos
├── feature-map.md               # F1–F10 inventory + prompt-vs-infra analysis + findings ledger
├── phase0-spike-plan.md         # prioritized probes to run before building
├── phase1-oil-gas/
│   └── spec.md                  # ACTIVE build spec ← start here
├── phase2-retail/
│   └── README.md                # planned portability exhibit (thin, by design)
└── backlog/
    └── uc2-finance.md           # retained, not active
spikes/
└── reservoir-kernel/            # validated S4b prototype (Leg-B engine) → graduates to connectors/
```

Build code directories (`connectors/`, `skills/`, `pyproject.toml`) are created during the build, after the Phase-0 spike. Target layout: `docs/phase1-oil-gas/spec.md` §6. The one exception is `spikes/reservoir-kernel/`, a validated Phase-0 artifact.

## Status and next actions

1. **Now:** Phase-0 spike (`spec.md` §5) — resolve **Q-P3** (reviewer retargeting to OSI metrics + gold), **Q-P2** (connector authoring), **Q-P4** (Modal), **Q-B3** (wrappable reservoir-sim library?), **Q-P1** (repro package) against the beta. Branch selection, not go/no-go (G4).
2. **Phase 1 build:** two legs per the spec (milestones M0–M5).
3. **Phase 2:** stand up retail once Phase 1 lands.
