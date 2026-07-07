"""Compact 2D two-phase (oil/water) incompressible IMPES reservoir kernel.

One call = one ensemble realization: draw uncertain parameters, simulate a
water-flood five-spot, return the oil-production time series and EUR. This is the
Leg-B B3 primary engine prototype (spec C3) — the classic TPFA / IMPES scheme
(Aarnes & Lie, "Intro to Reservoir Simulation with MRST"), which TPFA-ResSim also
descends from.

Validated in Phase-0 spike S4b (decision-log): ~120 lines, no external simulator
dependency, ~6 s per realization at 128x128 — seconds-scale, so the Modal fan-out
(F5) is honest, not theatrical. Physics sanity-checked: monotonic oil decline,
water breakthrough, stable recovery factor across seeds.

Build-time TODO before it becomes the connector (C3): widen the uncertain-parameter
ranges (mobility ratio, residual saturation, injected PV, stopping time) so the
ensemble produces a credible P10/P50/P90 EUR spread — the spread here is currently
narrow (see bench.py output in the S4b memo).
"""
from __future__ import annotations
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve


def corey(sw, swc, sor, muw, muo, nw=2.0, no=2.0):
    """Corey relative permeabilities -> phase mobilities and water fractional flow."""
    s = np.clip((sw - swc) / (1.0 - swc - sor), 0.0, 1.0)
    lw = s**nw / muw                 # water mobility  krw/muw
    lo = (1.0 - s)**no / muo         # oil mobility    kro/muo
    lt = lw + lo
    return lw, lo, lt, lw / lt       # fw = lw/lt


def face_trans(K, nx, ny, dx, dy, dz):
    """Geometric TPFA transmissibility on interior faces (harmonic K averaging)."""
    tx = np.zeros((nx - 1, ny))      # x-faces between (i,j) and (i+1,j)
    ty = np.zeros((nx, ny - 1))      # y-faces between (i,j) and (i,j+1)
    tx[:, :] = (dy * dz / dx) * 2.0 * K[:-1, :] * K[1:, :] / (K[:-1, :] + K[1:, :])
    ty[:, :] = (dx * dz / dy) * 2.0 * K[:, :-1] * K[:, 1:] / (K[:, :-1] + K[:, 1:])
    return tx, ty


def simulate(nx=64, ny=64, n_steps=200, seed=0, total_pv=1.0):
    """Simulate a five-spot water-flood; return (t, oil_rate, cum_oil, EUR, wcut_final)."""
    rng = np.random.default_rng(seed)
    dx = dy = 10.0                    # m
    dz = 10.0
    V = dx * dy * dz                  # cell bulk volume
    muw, muo = 1.0, 5.0               # cP-ish (unfavourable M ~ 5)
    swc, sor = 0.15, 0.20
    # --- uncertain parameters (this is what an ensemble member varies) ---
    poro = float(np.clip(rng.normal(0.22, 0.03), 0.10, 0.35))
    # log-normal permeability field, spatially smoothed a little for realism
    logk = rng.normal(np.log(100.0), 0.8, size=(nx, ny))         # ~100 mD median
    logk = 0.25 * (logk + np.roll(logk, 1, 0) + np.roll(logk, 1, 1) + np.roll(logk, -1, 0))
    K = np.exp(logk)                                             # mD (relative units)
    nw = float(rng.uniform(1.8, 2.6))
    no = float(rng.uniform(1.8, 2.6))

    inj = (0, 0)                      # five-spot: injector corner
    prod = (nx - 1, ny - 1)          # producer opposite corner
    inj_k = inj[0] + inj[1] * nx
    prod_k = prod[0] + prod[1] * nx

    pv_total = poro * V * nx * ny     # total pore volume
    Q = pv_total / total_pv / n_steps # per-step injected volume so total_pv PV over run
    Qrate = Q                         # volumetric well rate (per step, dt folded in)

    txg, tyg = face_trans(K, nx, ny, dx, dy, dz)
    N = nx * ny
    idx = np.arange(N).reshape(nx, ny, order="F")
    ax, bx = idx[:-1, :].ravel(order="F"), idx[1:, :].ravel(order="F")
    ay, by = idx[:, :-1].ravel(order="F"), idx[:, 1:].ravel(order="F")

    sw = np.full((nx, ny), swc)       # start at connate water
    cum_oil = 0.0
    t = np.zeros(n_steps)
    oil_rate = np.zeros(n_steps)
    wcut = np.zeros(n_steps)

    for step in range(n_steps):
        lw, lo, lt, fw = corey(sw, swc, sor, muw, muo, nw, no)
        ltx = 0.5 * (lt[:-1, :] + lt[1:, :])          # face total mobility (x)
        lty = 0.5 * (lt[:, :-1] + lt[:, 1:])          # face total mobility (y)
        cx = (txg * ltx).ravel(order="F")
        cy = (tyg * lty).ravel(order="F")
        # assemble symmetric 5-point pressure system  div(lt K grad p) = q
        rows = np.concatenate([ax, bx, ax, bx, ay, by, ay, by])
        cols = np.concatenate([bx, ax, ax, bx, by, ay, ay, by])
        data = np.concatenate([-cx, -cx, cx, cx, -cy, -cy, cy, cy])
        A = sp.coo_matrix((data, (rows, cols)), shape=(N, N)).tocsr()
        q = np.zeros(N)
        q[inj_k] = Qrate
        q[prod_k] = -Qrate
        A[0, 0] *= 2.0                                # Aarnes/Lie pin: kill the nullspace
        p = spsolve(A, q)
        P = p.reshape(nx, ny, order="F")

        # interior water fluxes, upwind fractional flow
        fx = txg * ltx * (P[:-1, :] - P[1:, :])       # x-face total flux (a->b)
        fy = tyg * lty * (P[:, :-1] - P[:, 1:])
        fwx = np.where(fx >= 0, fw[:-1, :], fw[1:, :])
        fwy = np.where(fy >= 0, fw[:, :-1], fw[:, 1:])
        Fwx, Fwy = fx * fwx, fy * fwy                 # water flux per face

        dW = np.zeros((nx, ny))                       # net water outflow per cell
        np.add.at(dW, (slice(0, nx - 1), slice(None)), Fwx)
        np.add.at(dW, (slice(1, nx), slice(None)), -Fwx)
        np.add.at(dW, (slice(None), slice(0, ny - 1)), Fwy)
        np.add.at(dW, (slice(None), slice(1, ny)), -Fwy)
        # wells: injector adds water (fw=1); producer removes water at its own fw
        well_w = np.zeros((nx, ny))
        well_w[inj] += Qrate
        well_w[prod] -= Qrate * fw[prod]

        sw = sw + (well_w - dW) / (poro * V)
        sw = np.clip(sw, swc, 1.0 - sor)

        oil = Qrate * (1.0 - fw[prod])                # oil produced this step
        cum_oil += oil
        t[step] = (step + 1) / n_steps                # in PV injected
        oil_rate[step] = oil
        wcut[step] = fw[prod]

    eur = cum_oil / pv_total                          # recovery factor (frac of PV)
    return t, oil_rate, cum_oil, eur, float(wcut[-1])
