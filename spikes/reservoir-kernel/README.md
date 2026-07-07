# Spike artifact — reservoir kernel (S4b)

Validated Phase-0 prototype of the **Leg-B B3 reservoir engine** (spec C3). Not yet the built connector — it graduates to `connectors/reservoir_sim/` during the Phase-1 build.

## What it is

`kernel.py` — a ~120-line 2D two-phase incompressible **IMPES** reservoir simulator (five-spot waterflood, TPFA pressure solve via `scipy.sparse`, upwind fractional-flow saturation). One `simulate()` call = one ensemble realization with drawn uncertain parameters → oil-rate time series + EUR.

## Why it exists

Spike **S4b** (see `docs/decision-log.md`) had to settle whether Leg B's remote-compute fan-out is honest or theatrical (AC-5 / F5). Answer: **honest at ≥128²**.

| Grid | Time/realization |
|------|------------------|
| 32² | 0.28 s (sub-second — theater) |
| 64² | 1.1 s |
| **128²** | **5.7 s** (seconds-scale) |
| 256² | 32.7 s |

Linear in step count → runtime is a controllable dial. Physics sanity-checked: monotonic oil decline, water breakthrough, stable recovery factor across seeds.

## Run it

```bash
uv run --with numpy --with scipy python bench.py
```

## Known build-time TODO (not a bug)

The inter-realization EUR spread is currently narrow (~0.01) and recovery high (~0.78). Before this becomes the C3 connector, widen the higher-impact uncertain parameters (mobility ratio, residual saturation, injected PV, stopping time) so the ensemble yields a credible P10/P50/P90.

## Engine choice (decision G10 / S4)

This numpy kernel is the **validated primary** — thin, no external dependency, direct runtime control. `TPFA-ResSim` (pure numpy/scipy, MIT, git-installable) remains an option for extra physics credibility at the cost of a maintained external dep.
