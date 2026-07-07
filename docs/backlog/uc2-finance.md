# UC-2 — Finance: Monte Carlo Risk under SR 11-7 Model Governance

**Status:** Backlogged (retained; not active). Full definition: `../requirements-framework.md` §4.2.

## One-paragraph summary

Historical + Monte Carlo VaR / Expected Shortfall on a synthetic-but-plausible portfolio, using real market data (Treasury par yields, FRED, Ken French) and QuantLib. Curve-calibration, path-simulation (embarrassingly parallel — the literal F5 story), and pricing/aggregation sub-agents, gated by a model-validation reviewer (F2) running Kupiec and Christoffersen backtests. Value story: the reviewer as automated *effective challenge* under SR 11-7. Hard constraint: analytics/validation only — no trade recommendations or execution.

## Why backlogged (not killed)

- Strongest **regulatory-validation** narrative, but deepest modeling burden (Hull-White/Heston calibration, exotics coverage — Q-F1).
- Carries the execution-boundary caution (Q-F3); demo narrative must be airtight before it is client-facing.
- Sequenced third in the framework's recommendation (§8).

## Promotion triggers

- A model-risk / model-validation client conversation where SR 11-7 effective challenge is the explicit ask.
- Phase 1 (oil & gas) proves the reviewer-retargeting mechanism (Q-P3), which UC-2 depends on identically.

## Note (post-grill, 2026-07-05)

Sequencing changed: the active lead is now **Phase 1 oil & gas** (built on the `oil-and-gas-semantic` substrate), with **Phase 2 retail** as the portability exhibit — see decision-log G6. Finance remains the third domain. Its embarrassingly-parallel Monte Carlo path (framework §4.2) is the closest analog to Phase 1's Leg B reservoir ensemble, so much of the F5 fan-out machinery built in Phase 1 should transfer.

## Open questions carried

Q-F1, Q-F2, Q-F3 (framework §7.3) plus all platform questions Q-P1..P6.
