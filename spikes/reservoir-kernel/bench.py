"""S4b: time one realization vs grid size, and sanity-check the physics.

Run: `uv run --with numpy --with scipy python bench.py` (or in any env with numpy+scipy).
Recorded results are in docs/decision-log.md (spike memo S4b).
"""
import time
from kernel import simulate

print("== Sanity check (64x64, 200 steps) ==")
t, oil, cum, eur, wcf = simulate(nx=64, ny=64, n_steps=200, seed=1)
print(f"  recovery factor (EUR/PV) = {eur:.3f}   final water cut = {wcf:.3f}")
print(f"  oil rate monotonic-ish decline: first={oil[0]:.3g} peak_early={oil[:20].max():.3g} last={oil[-1]:.3g}")
print(f"  oil rate in [0, Q]? min={oil.min():.3g} (should be >=0)")

print("\n== Realization variability (5 seeds, 64x64) ==")
eurs = [simulate(nx=64, ny=64, n_steps=200, seed=s)[3] for s in range(5)]
print("  EURs:", [f"{e:.3f}" for e in eurs], f"  spread={max(eurs)-min(eurs):.3f}")

print("\n== Runtime vs grid (n_steps=200, median of 3) ==")
for nx in (32, 64, 128, 256):
    ts = []
    for r in range(3):
        t0 = time.perf_counter()
        simulate(nx=nx, ny=nx, n_steps=200, seed=r)
        ts.append(time.perf_counter() - t0)
    ts.sort()
    print(f"  {nx:>3}x{nx:<3} ({nx*nx:>6} cells): {ts[1]*1000:8.1f} ms/realization")

print("\n== Runtime vs n_steps at 128x128 ==")
for ns in (100, 300, 600):
    t0 = time.perf_counter()
    simulate(nx=128, ny=128, n_steps=ns, seed=0)
    print(f"  n_steps={ns:>4}: {(time.perf_counter()-t0)*1000:8.1f} ms")
