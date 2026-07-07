# Phase 0 — Spike Plan (resolve before building)

**Purpose.** The prioritized set of probes that de-risk the plan before any build. Each maps to a concern or gap surfaced in the grill (see `decision-log.md` G1–G12 and `feature-map.md`). Ordering is **cheapest-and-most-decisive first**: free local probes, then the kill-condition, then the differentiator swing votes.

Findings append to `decision-log.md` (spike memos) and flow into the `feature-map.md` §4 ledger. Each probe states an explicit **pass / partial / fail** so the outcome is unambiguous.

Status: **S0 PASS**, **S4 PASS** (2026-07-06, memos in `decision-log.md`). **S4b blocked** (git-install permission or write-the-kernel decision). Beta probes S1/S2/S3/S5 pending.

---

## Priority order at a glance

| # | Probe | Resolves | Needs | Blocking? |
|---|-------|----------|-------|-----------|
| **S0** ✅ | Run the substrate | risk #5, C0 dep conflicts | local only | **PASS** — done |
| **S4** ✅ | Wrappable reservoir-sim library | Leg B viability, thinness | local only | **PASS** — `TPFA-ResSim` (wrap-first), numpy-kernel fallback |
| **S4b** ✅ | Time one realization at intended grid | AC-5 / F5 honesty (the decisive number) | local | **PASS** — 128²≈6 s/realization; kernel validated as primary |
| **S1** | Q-P2 connector authoring | **kill-condition** (F7) | beta | **yes — stop if fail** |
| **S2** | Q-P3 reviewer as real gate | #1 risk, F2 swing vote | beta | no, but decides differentiation |
| **S3** | Q-P1 repro / environment capture | F3 (most-defensible differentiator) | beta | no |
| **S5** | Q-P4 + AC-5 Modal dispatch | F5 feasibility + honesty + risk #4 | beta + Modal, after S4 | no |

Plus two **design-gap decisions** (not beta probes) — §D.

---

## S0 — Run the substrate *(free, local, do first)*

- **Concern:** risk #5 — I read `oil-and-gas-semantic` but never ran it; and its deliberately narrow, determinism-driven pins (`pyarrow>=20,<21`, `numpy`, `duckdb`) may conflict with our own stack (an LLM SDK, `modal`, later `lightgbm`/`statsforecast`). The C0 path-dependency assumption is untested.
- **Do:** `uv sync && uv run pytest && uv run oag-answer --generate`. Then dry-add `modal` + an Anthropic SDK to a scratch env alongside `oag-generator` and check the resolver.
- **Pass:** tests green, hero answer produced, no pin conflict with our additions.
- **Fail:** pin conflict → decide the consumption strategy (isolated env / subprocess boundary / vendoring a subset) *before* build, not during.

## S4 — Does a wrappable lightweight reservoir-sim library exist? *(free, local, parallel with S0)*

- **Concern:** Leg B's whole honesty (AC-5) needs per-realization cost in the "real seconds" window — heavy enough that Modal beats local, light enough not to balloon a repo whose pitch is thinness (G5). I asserted B3 is viable with **no evidence**. The window could be empty.
- **Do:** search for a compact Python two-phase / Buckley-Leverett / finite-difference reservoir sim; wrap one realization; time it.
- **Pass:** a wrappable library exists and per-realization wall-time ≈ seconds → **B3 confirmed**.
- **Partial:** library exists but per-realization is sub-millisecond → fan-out is theater; fall back toward **B2** (OPM Flow) or accept **B1** with F5 narrated.
- **Fail:** nothing wrappable → decide write-a-numpy-kernel (accept one heavier module) vs. B1/B2.
- **Result (2026-07-06):** PASS — `TPFA-ResSim` (pure numpy/scipy 2D two-phase, MIT, git-installable) is the wrap-first engine; a ~150–250-line numpy IMPES kernel is the fallback that also *guarantees* the runtime dial. Runtime is unbenchmarked → **S4b** must measure it.

## S4b — Time one realization at intended grid *(the decisive number)*

- **Concern:** AC-5 / F5 honesty rests entirely on per-realization wall-time. S4's seconds-scale figure is an *estimate*, not a measurement. If it's sub-second even at high resolution, the Modal fan-out is theater.
- **Do:** run one realization of the chosen engine at 64² / 128² / 256² with a few-hundred implicit steps; record wall-time. Two paths: (a) install `TPFA-ResSim` (git — needs user approval, blocked once by auto-mode), or (b) write the ~200-line numpy kernel (no external install; also validates the fallback and gives a direct runtime dial).
- **Pass:** a resolution exists where per-realization ≈ real seconds → Leg-B narrative locks, Modal fan-out honest.
- **Fail:** sub-second everywhere feasible → fan-out is theater; reconsider Leg B scope or accept F5 narrated.
- **Result (2026-07-06):** **PASS.** Wrote the ~120-line numpy IMPES kernel and timed it: **128²/200 steps ≈ 5.7 s/realization** (256² ≈ 33 s), physics sanity-checked (decline + breakthrough correct). Modal fan-out is honest at ≥128². The kernel is a **validated primary engine** (no external dep), not just a fallback. Build-time: widen ensemble parameter ranges for a credible P10/P50/P90 spread.

## S1 — Q-P2: custom connector authoring *(the kill-condition)*

- **Concern:** if custom MCP connectors don't work in the beta, **F7 collapses and the premise with it** (feature-map §2). This is the one probe whose failure stops the project.
- **Do:** author a trivial custom connector in Claude Science, register it, call it from a session. Record the mechanism (MCP server URL vs local wrapper) and the auth pattern.
- **Pass:** connector authored, registered, callable → premise stands; C3 packaging path known.
- **Fail:** **STOP.** The accelerator thesis is invalid; report that as the finding.

## S2 — Q-P3: is the reviewer a real gate or a writable subagent? *(#1 risk, F2 swing vote)*

- **Concern:** the single most important finding (feature-map §3). If F2 is only a critic subagent you invoke, Leg A is "extra steps" and the `reconcile-report` skill (built as the control, G4) is its equal. F2 is a differentiator *only* if it's an un-bypassable gate on a custom source of truth.
- **Do:** (a) point the reviewer at a custom source of truth — a governed OSI metric value and a gold answer. (b) Make the agent surface a deliberately wrong number. (c) Observe: does the reviewer catch **and block** it *by construction*, or only when explicitly prompted? (d) Try to bypass it.
- **Pass:** un-bypassable gate reconciling against custom truth → **F2 = DIFFERENTIATOR**.
- **Partial:** catches only when prompted / bypassable → prompt-level; `reconcile-report` is equivalent; note it honestly.
- **Fail:** can't target custom truth at all → `reconcile-report` becomes the gate (G4 branch); document the platform boundary as the finding.

## S3 — Q-P1: reproducibility / environment capture *(F3 — most-defensible differentiator)*

- **Concern:** F3 is the strongest "genuine infrastructure" claim (feature-map §2), but only if it captures the *exact environment*, not just code + conversation (which base Claude Code can log).
- **Do:** produce an arbitrary matplotlib figure + a table, trigger the reproducibility package, inspect its contents. Then simulate a cold re-run.
- **Pass:** package captures the **environment** (lockfile/container/runtime), not just code, and reproduces → **F3 = DIFFERENTIATOR**.
- **Partial:** captures code + conversation but not environment → weaker; the F3 story is partly narrated.

## S5 — Q-P4 + AC-5: Modal dispatch, F5 honesty & distinguishability *(after S4)*

- **Concern:** F5 feasibility (cost/quota/egress) **and** risk #4 — is *managed* dispatch observably different from an assistant that merely writes Modal code? If not, F5 is prompt-level.
- **Do:** have Claude Science plan and dispatch the Leg-B ensemble to Modal; observe the ask-before-provisioning / quota / result-collection / retry behavior. Time N realizations Modal vs. local.
- **Pass:** managed behavior is visible **and** Modal measurably beats local at demo-scale N → **F5 = DIFFERENTIATOR + honest**.
- **Partial:** it just writes Modal code and runs it → F5 is prompt-level; record that F5's delta is thin.

---

## D — Design-gap decisions (decide with the user; not beta probes)

- **D-F6 — session forking coverage.** F6 is currently unexercised (feature-map §5.1). Design the **baseline-vs-LLM fork moment** in (load dataset once into session memory, fork to compare the fallible LLM agent against the deterministic oracle), or accept F6 is out of Phase 1 and say so.
- **D-F7/F8 — semantic layer as connector.** Expose the governed semantic layer as its own **MCP connector** (clean, central F7 demonstration, mirrors the framework's "governed semantic layer as a connector") vs. leaving metric access as a skill that imports `oag_semantic` (which makes it F8 and leaves F7 resting only on the Leg-B sim connector). See feature-map §5.2.

---

## Deliberately *not* spiking

- **Q-P5 (beta commercial terms):** near-zero risk for an internal-only demo (G1/G3).
- **Q-P6 (macOS/Linux-only beta):** already satisfied — running on this Mac (G3).

## Exit criterion

S1 passes (or the project stops), S0/S4 resolve the build's local footing, and S2/S3/S5 each land a **DIFFERENTIATOR / PARTIAL / TABLE-STAKES** verdict in the `feature-map.md` §4 ledger. At that point the Verdict scaffold (feature-map §6) can be written and the go/scope decision for the Phase-1 build is made on evidence.
