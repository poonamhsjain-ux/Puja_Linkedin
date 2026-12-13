"""Code-built visuals for the square infographics: real plots, 3D surfaces and
ball-and-stick structures, in the house colours of tools/square.css.

Every function writes a transparent PNG (or SVG) into the post folder; embed it in
image.html with <img src="viz_name.png">. Data must be real (computed here, or taken
from a cited source). Anything schematic must be labelled "schematic" or "model".

Quick reference
  setup()                              house matplotlib style (call first)
  surface3d(f, out, ...)               glossy 3D surface z = f(x, y), e.g. a density or a band
  lineplot(series, out, ...)           clean 2D plot of one or more curves, with optional annotations
  dos_plot(energies, dos, out, ...)    filled density-of-states curve with the Fermi level
  ball_and_stick(atoms, out, ...)      shaded ball-and-stick render of an ASE Atoms object (SVG)

Install once per run if missing:  pip install --break-system-packages ase
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, LightSource
import numpy as np

HERE = Path(__file__).resolve().parent
NAVY, BLUE, RED, GREEN, PURPLE, GOLD, INK, MUTED = (
    "#0d1b4c", "#1a4fc4", "#a8201a", "#1e6b3a", "#4b2a8c", "#ffc83d", "#1b1f2a", "#4a5163")
PALETTE = [BLUE, RED, GREEN, PURPLE, "#e08a00", NAVY]

CMAPS = {
    "blue": LinearSegmentedColormap.from_list("hb", ["#0d1b4c", "#1a4fc4", "#7fa6ff", "#e8efff"]),
    "green": LinearSegmentedColormap.from_list("hg", ["#0b3d1f", "#1e8a45", "#6fd08f", "#e6f8ec"]),
    "red": LinearSegmentedColormap.from_list("hr", ["#5a0f0b", "#c0392b", "#f08a7e", "#fdecea"]),
    "bwr": LinearSegmentedColormap.from_list("hbwr", ["#1a4fc4", "#9db8f2", "#ffffff", "#f2a69d", "#c62828"]),
}


def setup():
    oswald = HERE / "fonts" / "Oswald.ttf"
    if oswald.exists():
        font_manager.fontManager.addfont(str(oswald))
    plt.rcParams.update({
        "font.family": ["Inter", "DejaVu Sans"],
        "mathtext.fontset": "dejavuserif",
        "font.size": 13, "axes.labelsize": 14, "axes.titlesize": 15,
        "axes.edgecolor": NAVY, "axes.labelcolor": NAVY, "axes.linewidth": 1.6,
        "xtick.color": NAVY, "ytick.color": NAVY,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": "#dfe6f5", "grid.linewidth": 1,
        "legend.frameon": False, "savefig.transparent": True, "savefig.dpi": 220,
        "lines.linewidth": 3, "lines.solid_capstyle": "round",
    })


def surface3d(f, out, xlim=(-1, 1), ylim=(-1, 1), n=160, cmap="blue", elev=32, azim=-58,
              size=(4.2, 3.4), plane=None, plane_color=GOLD, contour=None, zlim=None):
    """Glossy shaded surface. plane=z draws a translucent horizontal plane (e.g. the Fermi level);
    contour=z also draws the intersection line on the surface."""
    x = np.linspace(*xlim, n); y = np.linspace(*ylim, n)
    X, Y = np.meshgrid(x, y); Z = f(X, Y)
    fig = plt.figure(figsize=size)
    ax = fig.add_subplot(projection="3d")
    ls = LightSource(azdeg=315, altdeg=45)
    cm = CMAPS.get(cmap, cmap)
    norm = (Z - Z.min()) / (np.ptp(Z) or 1)
    rgb = ls.shade_rgb(cm(norm)[..., :3], Z, blend_mode="soft", vert_exag=0.6)
    ax.plot_surface(X, Y, Z, facecolors=rgb, rstride=1, cstride=1, linewidth=0, antialiased=True, shade=False)
    if plane is not None:
        ax.plot_surface(X, Y, np.full_like(Z, plane), color=plane_color, alpha=0.28, linewidth=0, shade=False)
    if contour is not None:
        cs = plt.figure().add_subplot().contour(X, Y, Z, levels=[contour])
        for seg in cs.allsegs[0]:
            ax.plot(seg[:, 0], seg[:, 1], np.full(len(seg), contour) + 0.01 * np.ptp(Z), color=RED, lw=2.6, zorder=10)
        plt.close(cs.axes.figure)
    ax.view_init(elev=elev, azim=azim)
    if zlim: ax.set_zlim(*zlim)
    ax.set_axis_off(); ax.set_box_aspect((1, 1, 0.55))
    fig.subplots_adjust(0, 0, 1, 1)
    fig.savefig(out, transparent=True, bbox_inches="tight", pad_inches=0)
    plt.close(fig)


def lineplot(series, out, xlabel="", ylabel="", size=(4.4, 3.0), xlim=None, ylim=None,
             hlines=(), vlines=(), notes=(), legend="top", logx=False, logy=False, fill=None):
    """series: list of dicts {x, y, label, color, ls, lw, marker}. notes: (x, y, text, color)."""
    fig, ax = plt.subplots(figsize=size)
    for i, s in enumerate(series):
        ax.plot(s["x"], s["y"], label=s.get("label"), color=s.get("color", PALETTE[i % 6]),
                ls=s.get("ls", "-"), lw=s.get("lw", 3), marker=s.get("marker"), ms=s.get("ms", 6),
                markeredgecolor="white", markeredgewidth=1.2, zorder=3)
    if fill:
        ax.axhspan(*fill[:2], color=fill[2] if len(fill) > 2 else "#e6f8ec", zorder=0)
    for y, c in hlines: ax.axhline(y, color=c, lw=1.6, ls="--", zorder=1)
    for x, c in vlines: ax.axvline(x, color=c, lw=1.6, ls="--", zorder=1)
    for x, y, t, c in notes:
        ax.annotate(t, (x, y), fontsize=12, fontweight="bold", color=c)
    if logx: ax.set_xscale("log")
    if logy: ax.set_yscale("log")
    if xlim: ax.set_xlim(*xlim)
    if ylim: ax.set_ylim(*ylim)
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
    if legend == "top" and any(s.get("label") for s in series):
        ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=plt.rcParams["legend.fontsize"],
                  handlelength=1.4, columnspacing=1.2, borderaxespad=0.2)
    elif legend and any(s.get("label") for s in series):
        ax.legend(loc=legend, fontsize=plt.rcParams["legend.fontsize"], handlelength=1.6)
    fig.tight_layout(pad=0.3)
    fig.savefig(out); plt.close(fig)


def dos_plot(energies, dos, out, ef=0.0, size=(4.4, 2.6), color=BLUE, xlabel="Energy (eV)", label=None):
    fig, ax = plt.subplots(figsize=size)
    occ = energies <= ef
    ax.fill_between(energies, dos, where=occ, color=color, alpha=0.75, lw=0)
    ax.fill_between(energies, dos, where=~occ, color=color, alpha=0.22, lw=0)
    ax.plot(energies, dos, color=NAVY, lw=1.8)
    ax.axvline(ef, color=RED, lw=2, ls="--")
    ax.text(ef, ax.get_ylim()[1] * 0.92, " E$_F$", color=RED, fontweight="bold")
    ax.set_xlabel(xlabel); ax.set_ylabel("DOS"); ax.set_yticks([])
    if label: ax.set_title(label, color=NAVY, fontweight="bold")
    fig.tight_layout(pad=0.3); fig.savefig(out); plt.close(fig)


# CPK-like colours and display radii (Angstrom) for ball-and-stick
ELEM = {"H": ("#f2f2f2", 0.31), "C": ("#3d3d3d", 0.55), "N": ("#2f5fd0", 0.52), "O": ("#d42a1e", 0.50),
        "F": ("#59c95e", 0.45), "S": ("#e6c020", 0.65), "P": ("#f08c00", 0.65), "Si": ("#d9b38c", 0.72),
        "Al": ("#9fa6b8", 0.72), "Fe": ("#c46a2c", 0.70), "Ni": ("#5cae6b", 0.68), "Cu": ("#c8803a", 0.70),
        "Ti": ("#9ea3ad", 0.72), "Zn": ("#8f8fc9", 0.68), "Mo": ("#57a3b5", 0.75), "Li": ("#a970e0", 0.62),
        "Na": ("#8a5ce6", 0.75), "Ga": ("#c28f8f", 0.70), "Mg": ("#4fbf4f", 0.70), "Au": ("#e6b422", 0.75),
        "B": ("#f2a3a3", 0.50), "Cl": ("#36c236", 0.62)}


def ball_and_stick(atoms, out, rot="20x,-30y", scale=46, bond_factor=1.15, size=None, bonds=True,
                   cell=False, labels=False):
    """Shaded ball-and-stick SVG of an ASE Atoms object, depth-sorted, with radial-gradient spheres.
    rot: ASE-style rotation string. cell=True draws the unit cell edges."""
    from ase.utils import rotate
    R = rotate(rot)
    pos = atoms.get_positions() @ R.T
    syms = atoms.get_chemical_symbols()
    segs = []
    if cell and atoms.cell.rank == 3:
        c = atoms.cell.array
        corners = np.array([[i, j, k] for i in (0, 1) for j in (0, 1) for k in (0, 1)]) @ c @ R.T
        for a in range(8):
            for b in range(a + 1, 8):
                if bin(a ^ b).count("1") == 1:
                    segs.append(("cell", corners[a], corners[b]))
    allp = pos if not segs else np.vstack([pos] + [np.array([s[1], s[2]]) for s in segs])
    pad = 1.0
    lo = allp[:, :2].min(0) - pad; hi = allp[:, :2].max(0) + pad
    W, H = (hi - lo) * scale
    def xy(p): return (p[0] - lo[0]) * scale, (hi[1] - p[1]) * scale
    items = []
    if bonds:
        from ase.neighborlist import natural_cutoffs, NeighborList
        cut = [c * bond_factor for c in natural_cutoffs(atoms)]
        nl = NeighborList(cut, self_interaction=False, bothways=False, skin=0)
        nl.update(atoms)
        for i in range(len(atoms)):
            for j, off in zip(*nl.get_neighbors(i)):
                if np.any(off):
                    continue
                items.append(((pos[i, 2] + pos[j, 2]) / 2 - 0.3, "bond", i, j))
    for i in range(len(atoms)):
        items.append((pos[i, 2], "atom", i, None))
    items.sort(key=lambda t: t[0])
    defs, body = [], []
    for s in segs:
        (x1, y1), (x2, y2) = xy(s[1]), xy(s[2])
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#8a93a8" stroke-width="2" stroke-dasharray="6 5"/>')
    seen = set()
    for _, kind, i, j in items:
        if kind == "bond":
            (x1, y1), (x2, y2) = xy(pos[i]), xy(pos[j])
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            for (xa, ya), s in (((x1, y1), syms[i]), ((x2, y2), syms[j])):
                col = ELEM.get(s, ("#999", 0.6))[0]
                body.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#2a2f3d" stroke-width="{0.30*scale+3:.1f}" stroke-linecap="round"/>')
                body.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{col}" stroke-width="{0.30*scale:.1f}" stroke-linecap="round"/>')
        else:
            s = syms[i]; col, r = ELEM.get(s, ("#999999", 0.6))
            gid = "g" + s
            if gid not in seen:
                seen.add(gid)
                defs.append(f'<radialGradient id="{gid}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffffff"/>'
                            f'<stop offset="0.25" stop-color="{col}" stop-opacity="0.95"/><stop offset="1" stop-color="{col}" stop-opacity="1"/></radialGradient>'
                            f'<radialGradient id="{gid}s" cx="50%" cy="50%" r="50%"><stop offset="0.75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.35"/></radialGradient>')
            x, y = xy(pos[i]); rr = r * scale
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="url(#{gid})" stroke="#1b1f2a" stroke-width="1.2"/>'
                        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="url(#{gid}s)"/>')
            if labels:
                body.append(f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{max(11, rr*0.7):.0f}" fill="#fff">{s}</text>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}">'
           f'<defs>{"".join(defs)}</defs>{"".join(body)}</svg>')
    Path(out).write_text(svg)
    return W, H
