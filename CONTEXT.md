# CONTEXT — UC-3 Claude Science Retail Accelerator

Glossary of canonical terms. Definitions only — no implementation detail.

## Terms

**Chassis** — The industry-agnostic Claude Science capability set (F1–F10 in the requirements framework): orchestration, reviewer, reproducibility packaging, local execution, compute scaling, session memory, custom connectors, custom skills, rendering, report authoring. The thing being demonstrated; not something we build.

**Capability validation demo** — The purpose of the v1 build: an internal demonstration that teaches practice practitioners what Claude Science can do, how it differs from base Claude Code, and what extending it across domains looks like. Not a client sales demo; not (yet) a reusable client asset.

**Two-domain arc** — The demo's thesis (G6): the same Claude Science chassis (F2 reviewer, F3 reproducibility, F5 compute) demonstrated across *two* domains — Phase 1 oil & gas (high reuse of the existing substrate), Phase 2 retail (M5, the portability exhibit) — so "the chassis is industry-agnostic" is *proven*, not asserted.

**Base collateral (oil & gas)** — The mature, tested substrate in `~/code/oil-and-gas-semantic`: a deterministic OSDU/PDM synthetic-data generator with co-generated gold answers, a governed OSI v1.0 semantic layer (MetricFlow-validated, DuckDB reference-compiled), an LPG knowledge layer, and a provenance-emitting reference agent. The Claude Science demo *consumes* this; it does not rebuild it.

**OSI (Open Semantic Interchange)** — The neutral semantic-layer format the base collateral authors metrics in (v1.0). MetricFlow is its reference validation engine; DuckDB is the neutral reference-compile engine. This is the real answer to spec D1 (supersedes "dbt MetricFlow").

**Gold answer** — A deterministic correct answer co-generated with the synthetic data, so data and truth never drift. In the Claude Science demo this is the strongest available source of truth for the F2 reviewer gate — it makes "reconcile every surfaced number / catch the discrepancy" rigorous rather than scripted.

**Differentiation baseline** — What Claude Science is compared *against* when arguing its value. For the practice audience this is **base Claude Code** (which already has MCP connectors, skills, and sub-agents), not a hand-rolled LangGraph build. The differentiators relative to that baseline: reviewer-as-gate (F2), reproducibility packaging (F3), managed compute scaling (F5), session memory/forking (F6).

**Prompt/harness-level** — A Claude Science capability that a Claude-Code-fluent team could replicate in an afternoon-to-a-week using base Claude Code's own MCP/skills/sub-agents/prompts. If a feature is here, demonstrating it does *not* prove Claude Science's value — it is effectively "Claude with extra steps." Contrast **infrastructure-level**. (Analysis in `docs/feature-map.md`.)

**Infrastructure-level** — A Claude Science capability that requires real engineering a prompt cannot fake: reproducible compute-environment capture (F3), managed compute provisioning (F5), session-state snapshotting (F6), or an un-bypassable gate wired into the execution path (F2, if real). These are the genuine buy-vs-build propositions; the demo exists to isolate and prove them.

**Reference example** — The quality bar for the v1 build: what Anthropic's life-sciences samples are to the platform, this repo is for retail — a credible, self-explanatory industry port a practitioner can study and imitate. Sits above "toy demo," below "client-deliverable accelerator."

**Leg A (governance leg)** — The retrieval half of the Phase-1 oil & gas demo: an LLM agent answers a business question over the governed OSI metrics; the F2 reviewer reconciles every surfaced number against the governed metric and the co-generated gold, blocking hallucinated or mis-selected figures. Exercises F1/F2/F7. The deterministic `oag-answer` baseline is its oracle.

**Leg B (simulation leg)** — The compute half of the Phase-1 oil & gas demo: a lightweight numerical reservoir ensemble → probabilistic reserves (P10/P50/P90 EUR), fanning N realizations to remote compute, history-matched to the substrate's synthetic production; the F2 reviewer gates every reserves figure to an actual realization that ran (the reserves-audit exhibit). Exercises F5/F2/F3. New accelerator code — the substrate has no simulator.

**Realization** — One member of the reservoir ensemble: a single simulation run with one draw of uncertain parameters. F5's honesty depends on each realization being expensive enough (real seconds) that fanning them to remote compute genuinely matters.

**Governed metric** — A metric whose definition is owned by a semantic layer and signed off by finance; agents may *query* it but never re-derive it from raw tables.

**Reconciliation gate** — The check that every number in a surfaced report traces to a trusted source, enforced *before* results reach the reader. The load-bearing value story.

**Governed-metric reconciliation** — The *portable* form of the reconciliation gate (G12): the reviewer checks the agent's surfaced numbers against finance-signed governed metrics. Works in any domain with a semantic layer; the industry-agnostic through-line of the two-domain arc. Contrast **gold-answer reconciliation** — checking against a co-generated deterministic gold oracle — which is stronger but only available where data is synthetic/deterministic (Phase 1 oil & gas), so it is bonus rigor, not the transferable capability.

**Accelerator asset** — Something this repo ships that Claude Science consumes: a connector, a skill, a data-prep script, a runbook. Explicitly excludes agent/orchestration code (that is the chassis).
