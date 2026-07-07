# Claude Science for Non-Life-Sciences Verticals — Requirements Framework

**Status:** Draft v0.1 — discovery framework, not yet a build spec
**Purpose:** Capture the analysis of adapting Claude Science's workbench capabilities to oil & gas, finance, and retail simulation/experiment workloads, structured to drive follow-on requirements discovery and a coded prototype.
**Audience:** Solution-accelerator engineering + domain SMEs for effective challenge.
**Owner:** Paul (solution accelerator practice)
**Last updated:** 2026-07-05

---

## 1. Document purpose and scope

### 1.1 Intent
This document converts an exploratory conversation into a structured framework for discovery and definition. It is deliberately requirements-shaped — capabilities to validate, questions to resolve, and stubs to acknowledge — rather than a finished technical design. It should be read as the input to a scoping/discovery phase, at the end of which one use case is selected and promoted to a full accelerator spec.

### 1.2 In scope
- The transferable Claude Science capability set (the "chassis") that is industry-agnostic.
- Three candidate prototype use cases (oil & gas, finance, retail), each grounded in a real, publicly available dataset and real open-source tooling.
- A feature-coverage matrix mapping each use case to the capabilities it exercises.
- A discovery backlog of open questions per use case.

### 1.3 Out of scope (and why)
- Life-science-specific content that does **not** transfer (see §2.3). Explicitly excluded so discovery does not waste effort trying to repurpose it.
- Production hardening, security review, licensing/commercial review of Claude Science beta terms. Flagged in the risk register (§9) but not defined here.
- Any trade execution, order routing, or investment-recommendation capability in the finance use case. This framework covers analytics, risk, and model-validation workloads only.

---

## 2. Product context and the transferability thesis

### 2.1 What Claude Science is
Claude Science is an AI workbench for computational research, launched in beta (June 30, 2026) for Pro, Max, Team, and Enterprise plans on macOS and Linux. Key framing for this effort: **it is not a new or biology-tuned model.** It runs the same Claude models already available (including Opus 4.8) with no special access or gating. It is an orchestration + environment + compute-management layer on top of existing models, built on the earlier Claude for Life Sciences (October 2025).

**Implication:** repurposing the workbench to non-bio verticals is architecturally reasonable, because the value is in the chassis, not in a locked model. The trade-off is that a non-bio user forgoes all the pre-loaded domain content and must bring their own connectors, skills, and viewers.

### 2.2 Transferable capabilities (the chassis) — capabilities to exercise
These are industry-agnostic and constitute the feature inventory the prototype must exercise.

| ID | Capability | Description |
|----|-----------|-------------|
| F1 | Coordinating agent + sub-agent orchestration | Generalist coordinator that spins up and delegates to specialist sub-agents; supervisor pattern. |
| F2 | Reviewer / critic agent (actor-critic) | Background reviewer flags untraceable numbers, incorrect citations, and figures that don't match their underlying code; self-corrects before results surface. |
| F3 | Reproducibility / audit packages | Every artifact bundles the exact code, the environment it ran in, a plain-language description, and the conversation that produced it; reproducible months later. |
| F4 | Local-infrastructure execution | Runs on laptop / Linux box / remote server over SSH / HPC login node; sensitive data need not leave existing systems. |
| F5 | On-demand compute scaling | Drafts a job plan, asks before reaching new resources, submits to HPC over SSH or Modal; scales from one GPU to hundreds. |
| F6 | Session memory + forking | Running session holds context in memory (load large datasets once); fork to compare approaches without losing the thread. |
| F7 | Custom connectors (BYO) | Connect to models, datasets, and pipelines you already trust via MCP-style connectors; future sessions inherit them. |
| F8 | Custom skills (BYO) | Save any pipeline as a reusable skill; inherited automatically by future sessions. |
| F9 | Native artifact rendering + plain-language figure editing | Renders artifacts natively; annotate in-line and the agent edits its own generating code. |
| F10 | Report/manuscript authoring | Write results in Markdown/LaTeX alongside the analysis that produced them. |

### 2.3 Life-science-locked (NOT transferable — do not attempt to repurpose)
- **~60 pre-configured connectors** are biology databases (UniProt, PDB, Ensembl, Reactome, ClinVar, ChEMBL, GEO). Replaced wholesale by F7 custom connectors.
- **NVIDIA BioNeMo integration** (Evo 2, Boltz-2, OpenFold3) — genomics/protein foundation models. No analog.
- **Native scientific viewers** (3D protein structures, genome browser tracks, chemical structures) — hard-coded renderers; the render *capability* (F9) is general but these specific viewers are not.
- **Pre-built domain skills** for genomics, single-cell, proteomics, structural biology, cheminformatics. Replaced by F8 custom skills.

### 2.4 Strategic note
For non-bio verticals, the "day-one advantage" a biologist gets (60 databases + bio models + viewers) does not exist. The accelerator argument must therefore rest on **F2 + F3 + F5** — the reviewer, the audit/reproducibility packaging, and managed compute scaling — since those are (a) fully transferable and (b) the pieces hardest and most expensive to reproduce in a hand-rolled LangGraph build. This should be the load-bearing value story in every use case.

---

## 3. Common reference architecture

All three use cases share one topology, deliberately, so a single architectural narrative can be told three ways:

```
Coordinator (F1)
   ├── Domain worker sub-agent(s)      → parameterize / prepare
   ├── Compute-fanout sub-agent (F5)   → dispatch N jobs to Modal/HPC (F4)
   ├── Aggregation/analysis sub-agent  → collect + compute results
   └── Reviewer / validator (F2)       → GATE: reconcile every reported
                                          number to source-of-truth before
                                          results surface
Outputs → reproducibility package (F3) + report (F10)
```

**Load-bearing invariant:** the reviewer/validator (F2) sits as a gate on all surfaced results and is the recognizable analog of a function each industry currently staffs by hand — reserves audit (O&G), model validation / effective challenge (finance), metric reconciliation / finance sign-off (retail).

---

## 4. Candidate prototype use cases

Each use case is grounded so it survives contact with a domain expert. "Stub register" items are the parts that may be invented or coarsened without undermining credibility.

### 4.1 UC-1 — Oil & Gas: ensemble reservoir history matching

**Real-world anchor.** Equinor **Volve** field dataset (publicly released 2018, open license — full production history, well logs, seismic, reservoir models from a decommissioned North Sea field). Alternative anchor: **Norne** benchmark (Equinor/OPM), which ships a published initial ensemble built for history-matching research.

**Connectors (F7).**
- OPM **Flow** simulator wrapped as an MCP tool: takes an Eclipse-format `.DATA` deck + parameter overrides, returns summary vectors. (Open source; ships SPE1/SPE9/Norne decks.)
- `lasio` connector for LAS well-log ingestion.
- Production-history connector reading Volve summary/CSV files.
- OSDU-shaped subsurface metadata connector (stubbed against a local schema) to mirror how a major organizes data.

**Sub-agent topology (F1).**
- Deck-parameterization agent (perturbs permeability/porosity multipliers, fault transmissibilities, rel-perm endpoints, aquifer strength).
- Ensemble-runner agent (fans N realizations to compute, collects summary vectors) — exercises F5/F6.
- History-match agent (assimilation update).
- Reviewer agent (F2): verifies each reported match-quality metric traces to an actual run; blocks hallucinated recovery figures.

**Modeling approach.** Monte Carlo prior ensemble → **ES-MDA** (Ensemble Smoother with Multiple Data Assimilation); reference implementation to emulate/wrap is Equinor's open-source **ERT**. Add **Arps decline-curve analysis** as a saved skill (F8) for the forecasting leg.

**Stub register.** Coarsened geological grid; reduced realization count (50–100 credible for a demo vs. thousands in production).

**Value story.** "A defensible history match of Volve where every recovery figure traces to the exact deck, parameters, and environment that produced it." For an **SEC reserves reporting** audience, the audit trail (F3) is the pitch, not speed.

---

### 4.2 UC-2 — Finance: Monte Carlo risk under SR 11-7 model governance

**Real-world anchor.** No proprietary market data needed. Yield curve from **U.S. Treasury par yields** (Treasury.gov) + **FRED** (SOFR/rates); risk-factor history from **Ken French data library** or Stooq/Yahoo equity series; all machinery through **QuantLib** (canonical open-source quant library). Portfolio (vanilla + a few exotics + a bond ladder) may be invented; the pricing/risk machinery is real.

**Connectors (F7).**
- QuantLib MCP tool: instrument construction, curve bootstrapping, pricing.
- FRED + Treasury curve connectors.
- Positions connector reading a stubbed portfolio blotter (CSV).
- CCAR/DFAST scenario connector loading the Fed's published *severely adverse* macro scenario (real, downloadable).

**Sub-agent topology (F1).**
- Curve/calibration agent (bootstraps discount + forward curves; calibrates Hull-White short-rate or Heston vol).
- Path-simulation agent (correlated risk-factor paths, farmed to compute) — exercises F5; Monte Carlo is embarrassingly parallel, making the "one GPU to hundreds" story literal.
- Pricing/aggregation agent (reprices book per path; aggregates VaR / Expected Shortfall).
- Model-validation reviewer agent (F2): runs backtests; refuses to surface a number it can't reconcile.

**Modeling approach.** Historical + Monte Carlo **VaR / Expected Shortfall**, gated by **Kupiec POF** and **Christoffersen conditional-coverage** backtests; **Hull-White** for rates, **GBM/Heston** for equity underlyings; optional **CVA/exposure** leg for the XVA angle. Framed against **SR 11-7** (Fed/OCC model risk management), with a gesture to **FRTB** for market-risk capital.

**Stub register.** Synthetic portfolio/blotter; simplified correlation structure; demo-scale path counts.

**Value story.** "Every risk number carries independent validation and full lineage — the reviewer agent is the second-line defense model-validation teams staff by hand." Maps to the *effective challenge* requirement in SR 11-7. **Constraint:** analytics/validation only — no trade recommendations or execution.

---

### 4.3 UC-3 — Retail: hierarchical demand + MMM on M5 (recommended lead candidate)

**Real-world anchor.** **M5 Forecasting** dataset (Walmart; ~3,000 products × 10 stores across CA/TX/WI; prices, calendar, SNAP events; 42,840 hierarchical series with a known competition-winning solution). Recognized retail-forecasting benchmark. Also the use case that exercises the practice's existing semantic-layer work most directly.

**Connectors (F7).**
- **Governed semantic layer as a connector** — expose dbt MetricFlow / Snowflake Cortex Analyst / Databricks so the agent pulls *governed* metrics rather than re-deriving them. (This is the practice's text-to-metric accelerator becoming the data-access skill.)
- **Neo4j** connector as product/supplier/substitution graph.
- Nixtla `statsforecast` / `hierarchicalforecast` + **LightGBM** as modeling tools.
- **PyMC-Marketing** (or Meta **Robyn**) for MMM; **OR-Tools/PuLP** + **SimPy** for inventory/network.

**Sub-agent topology (F1).**
- Forecasting agent (hierarchical LightGBM + statistical baselines; MinT reconciliation).
- MMM agent (adstock + Hill-saturation; Bayesian elasticities).
- Inventory-optimization agent (newsvendor / (s,S) policy; discrete-event sim).
- Reconciliation reviewer (F2): checks every reported lift/forecast against governed semantic-layer metrics so nothing drifts from finance-signed-off numbers.

**Modeling approach.** **Hierarchical forecasting with MinT reconciliation** (LightGBM won M5 — defensible); **Bayesian MMM** with adstock + saturation + price elasticities; **newsvendor / discrete-event** inventory leg via SimPy.

**Stub register.** M5 has prices and events but **no paid-media spend** — synthesize a plausible spend table for the MMM leg and flag it openly.

**Value story.** "Forecast, marketing attribution, and inventory recommendation — all reconciled to your governed metrics, with the reviewer enforcing reconciliation automatically." For a retail analytics leader burned by three teams reporting three revenue numbers, *governed reconciliation as a gate* is the hook — and the hardest piece to reproduce in a hand-rolled build.

---

## 5. Feature-coverage matrix

Confirms each candidate exercises most/all of the transferable chassis. ● = central to the use case; ○ = exercised but secondary; — = not exercised.

| Feature | F1 orch. | F2 reviewer | F3 audit | F4 local infra | F5 compute scale | F6 session/fork | F7 connectors | F8 skills | F9 render/edit | F10 report |
|---------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| UC-1 O&G | ● | ● | ● | ● | ● | ● | ● | ● | ○ | ● |
| UC-2 Finance | ● | ● | ● | ● | ● | ○ | ● | ○ | ○ | ● |
| UC-3 Retail | ● | ● | ● | ○ | ● | ○ | ● | ● | ○ | ● |

**Observations for discovery:**
- F2/F3 are central (●) in all three — this is the differentiator and should anchor demo scripting.
- F9 (native rendering) is the weakest fit everywhere (generic charting, no domain viewers). Do not over-invest; it is where the life-sci product is strongest and the non-bio adaptation is thinnest.
- F5 is central everywhere — every use case has a genuine parallelizable compute story, validating the "run simulations on remote compute" original premise.

---

## 6. Cross-cutting requirements

- **XC-1 (F2 as gate).** The reviewer/validator must sit as a hard gate on surfaced results in all use cases; no headline number reaches the report without a reconciliation/trace check. This is the primary acceptance criterion for "credible to industry experts."
- **XC-2 (F3 completeness).** Every surfaced figure/table must carry a reproducibility package (code + environment + description + conversation). Discovery must confirm what the beta emits by default vs. what must be augmented.
- **XC-3 (data locality).** Prototype must demonstrate data staying local (F4) end-to-end for at least one use case, since data residency is a real buying criterion in all three verticals.
- **XC-4 (build-vs-buy framing).** Each accelerator must articulate why Claude Science beats a hand-rolled LangGraph equivalent — the honest answer is the managed compute-orchestration + audit plumbing (F3/F5), not the model.

---

## 7. Discovery backlog (open questions to resolve before build)

### 7.1 Platform / product (all use cases)
- Q-P1: What exactly does the beta emit in a reproducibility package, and can F3 packaging be triggered on non-bio artifacts (arbitrary matplotlib/plotly figures, tables)?
- Q-P2: How are custom connectors (F7) authored/registered in Claude Science today — MCP server URL, local tool wrapper, both? What are the auth patterns?
- Q-P3: Can the reviewer agent (F2) be pointed at a *custom* source-of-truth (a governed metric, a simulator summary vector) rather than literature citations? This is the single most important open question — the entire value story depends on it.
- Q-P4: Modal + SSH/HPC compute submission — what are the cost, quota, and data-egress characteristics for a demo?
- Q-P5: Beta licensing/commercial terms for building a client-facing accelerator on top; admin toggle requirements for Team/Enterprise.
- Q-P6: macOS/Linux-only beta — impact on the target client environment.

### 7.2 UC-1 Oil & Gas
- Q-O1: Volve vs. Norne — which gives the cleaner history-matching demo with the least data wrangling?
- Q-O2: OPM Flow packaging on Modal/HPC — containerization and runtime per realization.
- Q-O3: ERT/ES-MDA — wrap the library directly, or reimplement a minimal smoother for demo clarity?

### 7.3 UC-2 Finance
- Q-F1: QuantLib coverage vs. what must be hand-built for the exotic legs.
- Q-F2: Which SR 11-7 validation artifacts (backtest reports, benchmarking) most resonate with a model-validation SME — confirm with a domain reviewer.
- Q-F3: Confirm the no-execution / no-recommendation boundary is airtight in the demo narrative.

### 7.4 UC-3 Retail (recommended lead)
- Q-R1: Which semantic-layer target (dbt MetricFlow vs. Cortex Analyst vs. Databricks) makes the strongest connector demo and reuses the most existing accelerator work?
- Q-R2: Synthetic media-spend generation for MMM — method and how to disclose it credibly.
- Q-R3: Scope — is a single-vertical slice (forecast + reconcile) enough for v1, deferring MMM + inventory to v2?

---

## 8. Recommended sequencing and selection criteria

**Selection criteria for the lead prototype:**
1. Maximizes reuse of existing practice assets (semantic layer, Neo4j, text-to-metric).
2. Exercises F2/F3 (the differentiators) most legibly.
3. Lowest data-wrangling overhead to first credible demo.
4. Broadest client-conversation surface area.

**Recommendation:** lead with **UC-3 Retail**. It scores highest on (1) — it directly reuses the governed semantic-layer / text-to-metric work — and the reconciliation-as-gate story is the cleanest expression of F2. UC-1 is the strongest *audit-trail* narrative (best for a reserves/compliance audience) and is the recommended second. UC-2 is the strongest *regulatory-validation* narrative but carries the most modeling depth and the execution-boundary caution; sequence it third.

**Suggested phasing:**
- Phase 0 — Discovery: resolve Q-P1..P6 (esp. Q-P3) with a thin spike before committing to a use case.
- Phase 1 — Lead prototype (UC-3): forecast + governed-metric reconciliation slice exercising F1/F2/F3/F5/F7.
- Phase 2 — Extend UC-3 (MMM + inventory) and/or stand up UC-1 as the audit-trail counterpart.

---

## 9. Assumptions, stubs, and risk register

**Assumptions.**
- A1: Claude Science custom connectors (F7) can wrap arbitrary local CLIs/libraries (OPM Flow, QuantLib) — to be confirmed in Q-P2.
- A2: The reviewer (F2) can be retargeted to custom sources-of-truth — to be confirmed in Q-P3. **If false, the core value story weakens materially and this framework needs revision.**

**Consolidated stub register.**
- UC-1: coarsened grid; 50–100 realizations; stubbed OSDU metadata schema.
- UC-2: synthetic portfolio/blotter; simplified correlations; demo-scale paths.
- UC-3: synthesized media-spend table for MMM.

**Risks.**
- R1 (product): Q-P3 resolves negatively → reviewer can't gate on custom truth. Mitigation: validate in Phase 0 spike before any build commitment.
- R2 (commercial): beta terms restrict client-facing accelerator use. Mitigation: resolve Q-P5 early.
- R3 (build-vs-buy): a domain SME concludes a plain LangGraph build is equivalent. Mitigation: lead every narrative with F3/F5 managed plumbing (XC-4), not the model.

---

## Appendix A — Glossary
- **ES-MDA** — Ensemble Smoother with Multiple Data Assimilation (history matching).
- **ERT** — Ensemble Reservoir Tool (Equinor, open source).
- **MinT** — Minimum Trace reconciliation for hierarchical forecasts.
- **MMM** — Marketing Mix Modeling.
- **VaR / ES** — Value at Risk / Expected Shortfall.
- **SR 11-7** — Fed/OCC supervisory guidance on model risk management.
- **CCAR/DFAST** — Comprehensive Capital Analysis and Review / Dodd-Frank Act Stress Testing.
- **FRTB** — Fundamental Review of the Trading Book.

## Appendix B — Source basis
Product capability claims derive from Anthropic's Claude Science announcement and product page (June 30, 2026) and contemporaneous coverage (TechCrunch, MIT Technology Review, Quartz, Bloomberg, STAT). Verify current beta behavior directly during Phase 0 discovery, as beta features change.

---
*End of framework v0.1. Next action: Phase 0 discovery spike focused on Q-P3 (reviewer retargeting) and Q-P2 (connector authoring).*
