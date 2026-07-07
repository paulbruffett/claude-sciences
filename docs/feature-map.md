# Claude Science — Feature Map & Differentiation Analysis

**Purpose.** Enumerate what we believe Claude Science's capabilities are, map how the Phase-1 demo exercises each, and record — feature by feature — whether the capability is a genuine differentiator or "base Claude Code with extra steps." Built so **Phase-0 spike findings map straight back in** (the Findings ledger, §4).

**Provenance & caveat.** This inventory is inferred from `requirements-framework.md` §2.2, which is itself drawn from Anthropic's Claude Science announcement (June 30, 2026) and press coverage (framework Appendix B). **None of it has been observed behaving.** Every "what tests it" is *what would demonstrate the feature if the platform works as advertised* — which is precisely what Phase 0 confirms or refutes. Treat every pre-spike confidence rating as provisional.

**The honest starting point.** By Anthropic's own description (framework §2.1), Claude Science "is not a new or biology-tuned model… it is an orchestration + environment + compute-management layer on top of existing models." So *literally, it is Claude with extra steps.* That is the accurate description, not a criticism — and it is exactly the framework's risk **R3** ("a domain SME concludes a plain LangGraph build is equivalent"). This document exists to answer the sharper question below, feature by feature.

---

## 1. The analytical lens: prompt-level vs infrastructure-level

"Extra steps" is not the useful question. The useful question is **which extra steps are cheap to replicate and which are genuinely expensive to build and maintain.**

- **Prompt/harness-level** — reproducible in an afternoon-to-a-week with base Claude Code (MCP, skills, sub-agents, prompts). If a capability is here, it is *effectively identical to what a Claude-Code-fluent team already has*. Demonstrating it does not prove Claude Science's value.
- **Infrastructure-level** — requires real engineering that a prompt cannot fake: reproducible compute-environment capture, managed compute provisioning (credentials/quota/retry), session-state snapshotting, or an un-bypassable gate wired into the execution path. If a capability is here, it is a genuine buy-vs-build proposition (framework XC-4).

**The demo's real job** is therefore *not* "show that Claude Science does things" — it is to **isolate the two-or-three infrastructure-level features and prove them specifically, while openly conceding the prompt-level ones are the same as base Claude Code.** A legitimate, valuable Phase-0 outcome is: *"for a Claude-Code-fluent team, buy it for F3 (and F5/F2 if they hold); the rest is extra steps."*

---

## 2. Feature inventory (F1–F10)

| # | Capability | How Phase 1 exercises it | Observable that tests it | Tier | Delta vs base Claude Code |
|---|-----------|--------------------------|--------------------------|------|---------------------------|
| **F1** | Coordinator + sub-agent orchestration | Coordinator delegates to Leg-A answer agent, Leg-B ensemble agent, reviewer | It actually spins up + delegates to sub-agents | Prompt | **None** — base CC has sub-agents |
| **F2** | Reviewer / critic (actor-critic) | Leg A: reconcile LLM numbers vs governed metric **+** gold, block planted drift. Leg B: trace every reserves figure to a realization that ran | The planted-drift catch (AC-1); the reserves trace | **Swing** (see §3) | **Differentiator #1 IF a real gate**; else prompt-level critic |
| **F3** | Reproducibility / audit packages | Every surfaced figure ships code + **environment** + conversation; cold re-run reproduces | AC-2 cold re-run reproduces the report | Infra | **Differentiator** — environment capture is real plumbing |
| **F4** | Local-infrastructure execution | Substrate + DuckDB + local sim run on-machine; data local except approved Modal | AC-3: demo runs fully local if Modal declined | Prompt | **None** — base CC runs local |
| **F5** | On-demand compute scaling | Leg B fans N realizations to **Modal**, ask-before-dispatch, scale one→hundreds | AC-5: per-realization cost makes Modal beat local | Infra (partial) | **Differentiator for *managed* dispatch**; writing Modal code is prompt-level |
| **F6** | Session memory + forking | Load dataset once into memory, then **fork baseline vs LLM agent** on one question (G13) | The fork runs both on shared context; the LLM's divergence is visible | Infra | Mild differentiator — state snapshotting is real |
| **F7** | Custom connectors (BYO) | C3 reservoir-sim MCP server; semantic layer as MCP connector (§5) | Q-P2: connectors authored + queried in-session | Prompt | **None** — same MCP mechanism base CC uses |
| **F8** | Custom skills (BYO) | C1 (LLM-agent), C2 (reconcile-report), C4 (ensemble fan-out) | Skills authored + inherited by a later session | Prompt | **≈ None** — base CC has skills; "auto-inherited" may differ slightly |
| **F9** | Native rendering + plain-language figure edit | Reserves fan charts (P10/P50/P90), forecast plots; annotate → agent edits its code | A figure edited by instruction, not by hand | Prompt | **None for us** — generic charting; the bio viewers were the delta and we don't get them |
| **F10** | Report / manuscript authoring | Final two-leg report in Markdown alongside the analysis | The report artifact, tied to F3 lineage | Prompt | **≈ None** — base CC writes Markdown; co-location with F3 lineage is the only edge |

**Tally.** Genuine infrastructure-level (the value): **F3, F5 (partial), F6, and F2 *if it's a real gate*.** Everything else — F1, F4, F7, F8, F9, F10 — is prompt-level and effectively base Claude Code. This is why the whole demo is scoped around **F2/F3/F5** and why AC-6 forces a base-CC contrast on every beat.

---

## 3. F2 is the swing vote

F2 decides whether the demo has a headline differentiator or not:

- **Prompt-level reading:** F2 is "spawn a critic sub-agent that checks numbers." Actor-critic is a decades-old pattern; this is a prompt, and base Claude Code does it. If this is what F2 is, Leg A is *extra steps*.
- **Infrastructure-level reading:** F2 is an **un-bypassable gate wired into the surfacing path and auto-linked to the reproducibility trace** — you cannot accidentally skip it and cannot fake it with a prompt.

**Which one it actually is = the single most important Phase-0 finding (Q-P3).** The `reconcile-report` skill (spec C2, decision G4) is built unconditionally precisely as the *control*: it is the prompt-level version. If the platform reviewer is no better than `reconcile-report`, F2 is extra steps — and that is a valid finding, not a failure.

---

## 4. Findings ledger (fill during Phase 0)

Status vocabulary: **DIFFERENTIATOR** (infra-level, confirmed hard to replicate) · **TABLE-STAKES** (prompt-level, = base CC) · **PARTIAL** (some infra value, some prompt) · **GAP** (not exercised) · **UNVERIFIED** (pre-spike).

| # | Pre-spike expectation | Spike question | Finding (observed behavior) | Verdict |
|---|-----------------------|----------------|------------------------------|---------|
| F1 | Table-stakes | — | _TBD_ | UNVERIFIED |
| F2 | Swing — differentiator IF real gate | **Q-P3** | _TBD_ | UNVERIFIED |
| F3 | Differentiator (env capture) | **Q-P1** | _TBD_ | UNVERIFIED |
| F4 | Table-stakes | — | _TBD_ | UNVERIFIED |
| F5 | Partial differentiator (managed dispatch) | **Q-P4**, Q-B3✅, AC-5/S4b✅ | S4/S4b PASS — numpy IMPES kernel, 128²≈6 s/realization → fan-out honest; **only Q-P4 (Modal) + managed-dispatch distinguishability remain** | PARTIAL — workload confirmed, platform pending |
| F6 | Gap unless designed in → **designed in** (G13) | in-session, no spike | _TBD (design done; behavior unverified)_ | UNVERIFIED |
| F7 | Table-stakes; kill-condition if broken | **Q-P2** | _TBD_ | UNVERIFIED |
| F8 | Table-stakes | Q-P2 | _TBD_ | UNVERIFIED |
| F9 | Table-stakes (thin) | — | _TBD_ | UNVERIFIED |
| F10 | Near table-stakes | Q-P1 | _TBD_ | UNVERIFIED |

> As each spike memo lands in `decision-log.md`, copy its one-line result into the Finding cell here and set the Verdict.

---

## 5. Coverage gaps — RESOLVED

1. **F6 (session memory + forking)** — **CLOSED (G13).** Load the substrate dataset once into session memory, then **fork the session to run the deterministic baseline (oracle) against the fallible LLM agent** on the same question. Exercises F6 and reinforces the Leg-A oracle-vs-LLM framing. It is a demo beat / runbook step, not new code.
2. **F7-vs-F8 ambiguity in Leg A** — **CLOSED (G14).** The governed semantic layer is exposed as its **own MCP connector** (thin wrapper over `oag_semantic`), making F7 a clean, central demonstration across both legs rather than resting only on the Leg-B sim connector.

---

## 6. Verdict scaffold (complete after Phase 0)

To be written once the ledger (§4) is filled:

- **Buy Claude Science for:** _(the confirmed infrastructure-level features)_
- **Don't pay for it if you'd only use:** _(the table-stakes features you already have in base Claude Code)_
- **The one thing that decided it:** _(F2 gate reading / F3 env capture / F5 managed dispatch)_

---

## 7. Cross-references

- Build spec: `phase1-oil-gas/spec.md` (legs, components, acceptance criteria).
- Decisions: `decision-log.md` (G1–G12; Phase-0 spike memos append here).
- Vocabulary: `../CONTEXT.md`.
- Source framework: `requirements-framework.md` §2.2 (capability inventory), §5 (original coverage matrix), XC-4 / R3 (the build-vs-buy question this doc operationalizes).
