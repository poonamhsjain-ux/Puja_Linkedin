"""Visuals for the smearing post. All curves are computed here from a 2D tight-binding
metal (t = 1 eV, t' = -0.3 eV, 0.8 electrons per site incl. spin): a model, labelled as such."""
import sys, json
from pathlib import Path
import numpy as np
from scipy.special import erf
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import viz
from viz import BLUE, RED, GREEN, PURPLE, NAVY, GOLD
viz.setup()
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 15, "axes.labelsize": 15, "legend.fontsize": 12.5})
OUT = Path(__file__).resolve().parent
T, TP, NEL = 1.0, -0.3, 0.8          # eV, eV, electrons per site (2 spins)

def bands(n):
    k = (np.arange(n) + 0.5) / n * 2 * np.pi - np.pi        # MP-style grid, no k on BZ edge
    kx, ky = np.meshgrid(k, k)
    return (-2 * T * (np.cos(kx) + np.cos(ky)) - 4 * TP * np.cos(kx) * np.cos(ky)).ravel()

SQ = np.sqrt(np.pi)
def occ(x, kind):
    if kind == "gauss": return 0.5 * (1 - erf(x))
    if kind == "mp1":   return 0.5 * (1 - erf(x)) - x * np.exp(-x * x) / (2 * SQ)
    if kind == "fd":    return 0.5 * (1 - np.tanh(x / 2))
def ent(x, kind):   # dimensionless entropy per state, F = E - sigma * sum(S)
    if kind == "gauss": return np.exp(-x * x) / (2 * SQ)
    if kind == "mp1":   return (1 - 2 * x * x) * np.exp(-x * x) / (4 * SQ)
    if kind == "fd":
        f = np.clip(occ(x, "fd"), 1e-300, 1 - 1e-16)
        return -(f * np.log(f) + (1 - f) * np.log(1 - f))

def solve(e, sigma, kind):
    lo, hi = e.min() - 5, e.max() + 5
    for _ in range(80):
        mu = 0.5 * (lo + hi)
        n = 2 * occ((e - mu) / sigma, kind).mean()
        lo, hi = (mu, hi) if n < NEL else (lo, mu)
    x = (e - mu) / sigma
    E = 2 * (occ(x, kind) * e).mean()
    F = E - sigma * 2 * ent(x, kind).mean()
    return E, F, mu

# Reference: dense mesh, tiny Gaussian sigma, (E+F)/2
e_ref = bands(1600)
E0, F0, mu0 = solve(e_ref, 0.004, "gauss"); REF = 0.5 * (E0 + F0)

# 1) energy error vs sigma on a dense mesh
e = bands(800); sig = np.linspace(0.02, 0.5, 25)
res = {k: np.array([solve(e, s, k)[:2] for s in sig]) for k in ("gauss", "mp1", "fd")}
viz.lineplot([
    dict(x=sig, y=(res["gauss"][:, 1] - REF) * 1000, label="Gaussian, F", color=BLUE),
    dict(x=sig, y=(res["mp1"][:, 1] - REF) * 1000, label="Methfessel-Paxton, F", color=RED, lw=5),
    dict(x=sig, y=(0.5 * res["gauss"].sum(1) - REF) * 1000, label="Gaussian, σ→0", color=GOLD, ls=(0, (2, 1.4)), lw=2.6),
    dict(x=sig, y=(res["fd"][:, 1] - REF) * 1000, label="Fermi-Dirac, F", color=PURPLE, lw=2.2),
], OUT / "viz_energy_vs_sigma.png", xlabel="SIGMA (eV)", ylabel="Error (meV/site)",
   ylim=(-60, 8), hlines=[(0, "#8a93a8")], legend="top", size=(5.3, 2.75))

# 2) occupation functions
x = np.linspace(-3, 3, 400)
viz.lineplot([
    dict(x=x, y=occ(x, "fd"), label="Fermi-Dirac", color=PURPLE, lw=2.4),
    dict(x=x, y=occ(x, "gauss"), label="Gaussian", color=BLUE),
    dict(x=x, y=occ(x, "mp1"), label="Methfessel-Paxton (N=1)", color=RED),
], OUT / "viz_occupations.png", xlabel="(ε − μ) / σ", ylabel="Occupation f", ylim=(-0.15, 1.15),
   hlines=[(0, "#8a93a8"), (1, "#8a93a8")], legend="top", size=(5.3, 2.75))

# 3) k-mesh convergence at two sigmas (Gaussian, sigma->0 energy)
ns = np.array([8, 12, 16, 24, 32, 48, 64, 96, 128])
conv = {}
for s in (0.05, 0.2):
    conv[s] = np.array([abs(0.5 * sum(solve(bands(n), s, "gauss")[:2]) - 0.5 * sum(solve(e_ref, s, "gauss")[:2])) * 1000 for n in ns])
viz.lineplot([
    dict(x=ns[conv[0.05] > 1e-3], y=conv[0.05][conv[0.05] > 1e-3], label="SIGMA = 0.05 eV", color=BLUE, marker="o"),
    dict(x=ns[conv[0.2] > 1e-3], y=conv[0.2][conv[0.2] > 1e-3], label="SIGMA = 0.2 eV", color=RED, marker="o"),
], OUT / "viz_kconv.png", xlabel="k-mesh (n × n)", ylabel="k-error (meV/site)", logy=True, ylim=(5e-3, 12),
   hlines=[(1, GREEN)], legend="top", size=(5.3, 2.75))

# 4) 3D band surface with the Fermi level
viz.surface3d(lambda X, Y: -2 * T * (np.cos(X) + np.cos(Y)) - 4 * TP * np.cos(X) * np.cos(Y),
              OUT / "viz_fermi_surface.png", xlim=(-np.pi, np.pi), ylim=(-np.pi, np.pi), n=140,
              cmap="blue", plane=mu0, contour=mu0, elev=30, azim=-60, size=(4.6, 3.4))

# 5) hero: fcc Al ball-and-stick
from ase.build import bulk
viz.ball_and_stick(bulk("Al", "fcc", a=4.05, cubic=True).repeat((2, 2, 1)), OUT / "viz_al.svg",
                   rot="-15x,25y", scale=34, cell=False)

json.dump({"mu0": mu0, "ref": REF,
           "gauss_F_err_meV_at_0.2": float((res["gauss"][sig.searchsorted(0.2), 1] - REF) * 1000),
           "gauss_mid_err_meV_at_0.2": float((0.5 * res["gauss"][sig.searchsorted(0.2)].sum() - REF) * 1000),
           "mp1_F_err_meV_at_0.2": float((res["mp1"][sig.searchsorted(0.2), 1] - REF) * 1000),
           "sigma_at_0.2": float(sig[sig.searchsorted(0.2)]),
           "kconv_0.05": dict(zip(ns.tolist(), conv[0.05].round(3).tolist())),
           "kconv_0.2": dict(zip(ns.tolist(), conv[0.2].round(3).tolist()))},
          open(OUT / "viz_numbers.json", "w"), indent=1)
print(open(OUT / "viz_numbers.json").read())
