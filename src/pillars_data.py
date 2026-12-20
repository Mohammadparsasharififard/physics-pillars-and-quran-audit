"""
PHYSICS PILLARS — the quantitative evidence table + key figures
================================================================
Status levels (honest taxonomy — science never "proves" a framework,
it fails to falsify it while alternatives die):
  ESTABLISHED  = every precision test passed; alternatives excluded
  INFERRED     = multi-probe consistency at high significance; the
                 entity's microphysical identity remains unknown
  OPEN         = active frontier problem

All numbers below are from the sources in docs/07_references.md
(verified via arXiv/PRD/PRL/Nobel prize pages; see audit trail).

Run:  python3 src/pillars_data.py
Writes: results/pillars_evidence.csv + 4 physics figures
"""

import csv
import os

import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
RES = os.path.join(ROOT, "results")
FIG = os.path.join(ROOT, "figures")

E = [  # pillar, observation, value, precision/significance, status, source
    # --- GRAVITY ------------------------------------------------------
    ("gravity", "Mercury perihelion precession", "42.98''/century (GR) vs 43.1(5) observed",
     "0.3%", "ESTABLISHED", "Einstein 1915; modern ephemerides"),
    ("gravity", "Light deflection (modern VLBI)", "1.75'' at limb",
     "0.02%", "ESTABLISHED", "1919 Eddington -> modern radio astrometry"),
    ("gravity", "Gravitational redshift (Pound-Snider)", "predicted 4.9e-14 fractional shift",
     "1%", "ESTABLISHED", "Pound & Rebka 1959/60, Pound & Snider 1964"),
    ("gravity", "Shapiro delay (Cassini)", "200 us at superior conjunction",
     "2.3e-5", "ESTABLISHED", "Bertotti et al. 2003"),
    ("gravity", "Hulse-Taylor binary orbital decay", "Pobs = -2.4(1)e-12 s/s vs GR -2.4025e-12",
     "0.2% over 30 yr", "ESTABLISHED", "1993 Nobel; ~0.2% agreement"),
    ("gravity", "GW150914 black-hole merger", "strain 1.0e-21, 36+29 -> 62 Msun, 3.0(5) Msun c^2 radiated",
     "5.1 sigma detection", "ESTABLISHED", "LIGO 2016; 2017 Nobel"),
    ("gravity", "EHT ring images M87* / Sgr A*", "42 uas ring, 6.5e9 Msun / 4.3e6 Msun",
     "image-plane consistency", "ESTABLISHED", "EHT 2019 / 2022"),
    ("gravity", "GP-B geodetic effect", "6601.8(18.3) vs 6606.6 mas/yr",
     "0.3%", "ESTABLISHED", "Everitt et al. 2011"),
    # --- QUANTUM ------------------------------------------------------
    ("quantum", "Loophole-free Bell inequality violation", "CHSH S = 2.23(8), no local hidden variables",
     "2.9 sigma first run; >5 sigma replications", "ESTABLISHED", "Hensen et al. 2015; BIG Bell Test 2018 (100k human randomizers)"),
    ("quantum", "Electron magnetic moment a_e", "a_e measured to 0.13 ppt; agrees with QED 10-loop calc",
     "1.3e-13", "ESTABLISHED", "Fan, Gabrielse et al. 2023"),
    ("quantum", "Muon g-2 (Fermilab 2023 vs SM 2020 white paper)", "a_mu = 116592059(22)e-11 (0.20 ppm)",
     "4.2 sigma vs data-driven SM; lattice shifts it", "OPEN", "Muon g-2 2023; BMW lattice 2021; CMD-3 2023"),
    ("quantum", "Optical clock frequency comparisons", "fractional instability 1e-18",
     "1e-18", "ESTABLISHED", "NIST/JILA 2015+"),
    ("quantum", "Casimir force", "measured, agrees with theory within 5-15%",
     "~5%", "ESTABLISHED", "Lamoreaux 1997"),
    ("quantum", "Programmable quantum processors", "53-433 qubit devices; quantum advantage tasks",
     "engineering", "ESTABLISHED", "Google 2019; IBM 2022+"),
    # --- DARK MATTER --------------------------------------------------
    ("dark matter", "CMB acoustic peaks (Planck 2018)", "Omega_c h^2 = 0.1200(12) with Omega_b h^2 = 0.02237(15)",
     "detection ~100 sigma vs zero", "INFERRED", "Planck 2018 VI, arXiv:1807.06209"),
    ("dark matter", "BBN vs CMB baryon consistency", "eta = 6.1e-10 from D/H; matter is ~5.5x baryonic",
     "two independent probes agree on Omega_b", "INFERRED", "Cooke et al. 2018; Planck"),
    ("dark matter", "Galaxy rotation curves flat to 30+ kpc", "v ~ 220 km/s flat where Keplerian predicts fall-off",
     "thousands of galaxies", "INFERRED", "Rubin & Ford 1970; Begeman 1989"),
    ("dark matter", "Bullet Cluster lensing-gas offset", "lensing mass separated from baryonic gas",
     "8 sigma", "INFERRED", "Clowe et al. 2006"),
    ("dark matter", "Direct detection (LZ 4.2 tonne-year)", "sigma_SI < 2.2e-48 cm^2 at 40 GeV/c^2 (90% CL)",
     "no signal (null)", "OPEN", "LZ, PRL 135, 011802 (2025), arXiv:2410.17036"),
    ("dark matter", "MOND / modified gravity alternative", "fits rotation curves; fails clusters, CMB, GW170817 (c_g = c)",
     "excluded as full replacement", "OPEN", "see docs/03; TeVeS ruled out 2017"),
    # --- DARK ENERGY --------------------------------------------------
    ("dark energy", "SNe Ia cosmic acceleration", "discovered 1998/99; Pantheon+ 1550 SNe",
     ">>10 sigma today", "INFERRED", "Riess 1998; Perlmutter 1999; 2011 Nobel"),
    ("dark energy", "DESI DR2 BAO (14M+ galaxies, 3 yr)", "w0 > -1, wa < 0 quadrant preferred over Lambda",
     "3.1 sigma (BAO+CMB); 2.8-4.2 sigma with SNe", "OPEN", "DESI 2025, PRD 112, 083515; arXiv:2503.14738"),
    ("dark energy", "Hubble tension", "H0 = 67.36(54) CMB vs 73.04(104) SH0ES",
     ">5 sigma discrepancy", "OPEN", "Planck 2018; Riess et al. 2022"),
    ("dark energy", "Quantum-field estimate of Lambda", "naive QFT vacuum energy ~120 orders too large",
     "10^120 discrepancy", "OPEN", "the cosmological constant problem"),
]

VERDICTS = {
    "gravity": ("ESTABLISHED as classical GR",
                "every weak- and strong-field test passed (43''/century to "
                "10^-21 strain); open frontiers: quantum gravity, singularities"),
    "quantum": ("ESTABLISHED (most precisely tested framework in physics)",
                "Bell nonlocality loophole-free; a_e to 1.3e-13; open: muon g-2 "
                "status, interpretation (philosophy, not physics)"),
    "dark matter": ("INFERRED — the evidence is overwhelming, the identity is not known",
                    "CMB+BBN+clusters+lensing agree to sub-percent on Omega_c "
                    "h^2 = 0.120(1); LZ/PandaX/XENONnT null so far; MOND fails "
                    "clusters+CMB"),
    "dark energy": ("INFERRED acceleration; microphysics OPEN",
                    "SNe+BAO+CMB require it at >>10 sigma; DESI DR2 hints "
                    "w0 > -1 / wa < 0 (2.8-4.2 sigma) — the first serious "
                    "crack in pure Lambda; Lambda QFT problem open"),
    "quran-numerics": ("NO STATISTICAL CODE DETECTED",
                       "of 18 famous claimed counts, 5 verify exactly "
                       "(dunya=akhirah=115, shaytan-complex 88, seven-heavens "
                       "7, quran 70, plus the structural bismillah count) and "
                       "13 do not reproduce; the text contains 1,973 "
                       "equal-count word pairs among its top-500 forms, so the "
                       "published hits are a ~0.25% survivor-biased sample; "
                       "the 32:5 speed-of-light construction misses c by +3.8% "
                       "to +25% under all natural conventions"),
}

with open(os.path.join(RES, "pillars_evidence.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["pillar", "observation", "value",
                "precision/significance", "status", "source"])
    w.writerows(E)
    for k, (v, note) in VERDICTS.items():
        w.writerow([k, "VERDICT", v, note, "", ""])

print("=" * 74)
print("PILLARS EVIDENCE TABLE (full table: results/pillars_evidence.csv)")
print("=" * 74)
for k, (v, note) in VERDICTS.items():
    print(f"\n  {k.upper()}\n    status: {v}\n    {note}")

# =======================================================================
# figures
# =======================================================================
import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
    if os.path.exists(f):
        fm.fontManager.addfont(f)
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "figure.dpi": 170, "savefig.dpi": 170,
                     "axes.grid": True, "grid.alpha": 0.3})

# ---- 1. Hubble tension -------------------------------------------------
r = np.linspace(60, 80, 600)
fig, ax = plt.subplots(figsize=(7.6, 4.2), constrained_layout=True)
ax.plot(r, np.exp(-(r - 67.36) ** 2 / (2 * 0.54 ** 2)) / 0.54, "b",
        lw=2, label="Planck 2018 CMB+ΛCDM: 67.36 ± 0.54")
ax.plot(r, np.exp(-(r - 73.04) ** 2 / (2 * 1.04 ** 2)) / 1.04, "r",
        lw=2, label="SH0ES 2022 (Cepheids+SNe Ia): 73.04 ± 1.04")
ax.fill_between(r, 0, np.exp(-(r - 73.04) ** 2 / (2 * 1.04 ** 2)) / 1.04,
                color="r", alpha=0.12)
ax.fill_between(r, 0, np.exp(-(r - 67.36) ** 2 / (2 * 0.54 ** 2)) / 0.54,
                color="b", alpha=0.12)
ax.set_xlabel("H$_0$ [km/s/Mpc]")
ax.set_ylabel("probability density")
ax.set_title("The Hubble tension: >5σ between early- and late-universe H$_0$")
ax.legend(fontsize=8, loc="upper left")
ax.set_xlim(62, 78)
fig.savefig(os.path.join(FIG, "hubble_tension.png"))
plt.close(fig)

# ---- 2. dark energy equation of state ----------------------------------
fig, ax = plt.subplots(figsize=(7.2, 5.0), constrained_layout=True)
ax.axhline(0, color="k", lw=0.8)
ax.axvline(-1, color="k", lw=0.8)
ax.add_patch(plt.Rectangle((-1, -2.5), 1.5, 2.5, fc="tab:green", alpha=0.14,
                           hatch="//"))
ax.scatter([-1], [0], s=120, color="k", zorder=5, marker="*")
ax.annotate("ΛCDM: $w_0=-1$, $w_a=0$\n(cosmological constant)", xy=(-1, 0),
            xytext=(-2.75, 1.15), fontsize=9,
            arrowprops=dict(arrowstyle="->"))
ax.annotate("DESI DR2 favored quadrant\n$w_0 > -1$, $w_a < 0$\n"
            "(dark energy weakening with time)\n3.1σ (BAO+CMB)\n"
            "2.8–4.2σ (with SNe Ia)", xy=(-0.2, -1.4), xytext=(-0.28, -2.35),
            fontsize=8.5, color="darkgreen")
ax.set_xlim(-3, 0.5)
ax.set_ylim(-2.5, 2)
ax.set_xlabel("$w_0$ (dark-energy equation of state today)")
ax.set_ylabel("$w_a$ (its time-derivative parameter)")
ax.set_title("Dark energy after DESI DR2 (PRD 112, 083515, 2025)\n"
             "schematic of the constraint quadrant — not a posterior reproduction")
fig.savefig(os.path.join(FIG, "dark_energy_w0wa.png"))
plt.close(fig)

# ---- 3. precision tests + inference significance -----------------------
tests = [
    ("Mercury perihelion (GR)", 1e-3), ("Light deflection (VLBI)", 1e-4),
    ("Shapiro delay (Cassini)", 2.3e-5), ("Hulse-Taylor decay", 2e-3),
    ("GW150914 waveform (amp.)", 1e-1), ("GP-B geodetic", 3e-3),
    ("Electron g-2 $a_e$", 1.3e-13), ("Optical clock comparison", 1e-18),
]
infer = [
    ("SNe Ia acceleration (now)", 10), ("CMB $\\Omega_c$ detection", 100),
    ("Bullet Cluster offset", 8), ("Hubble tension", 5),
    ("DESI DR2 evolving $w$", 3.1), ("LZ WIMP detection signal", 0),
]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.4, 4.6), constrained_layout=True)
y = np.arange(len(tests))
a1.barh(y, [-np.log10(t) for _, t in tests], color="tab:blue", alpha=0.8)
a1.set_yticks(y)
a1.set_yticklabels([t for t, _ in tests], fontsize=8)
for i, (_, t) in enumerate(tests):
    a1.text(-np.log10(t) + 0.1, i, f"{t:g}", va="center", fontsize=7)
a1.set_xlabel("agreement: −log₁₀(relative precision)")
a1.set_title("ESTABLISHED pillars: precision tests passed")
a1.set_xlim(0, 21)
y2 = np.arange(len(infer))
cols = ["tab:green" if s >= 8 else "tab:orange" if s >= 3 else "tab:gray"
        for _, s in infer]
a2.barh(y2, [s for _, s in infer], color=cols, alpha=0.85)
a2.set_yticks(y2)
a2.set_yticklabels([t for t, _ in infer], fontsize=8)
for i, (_, s) in enumerate(infer):
    a2.text(s + 1.5, i, (f"{s:g}σ" if s > 0 else "null"), va="center", fontsize=7.5)
a2.set_xlabel("significance [σ]")
a2.set_title("INFERRED/OPEN: dark matter & dark energy")
a2.set_xlim(0, 115)
fig.savefig(os.path.join(FIG, "pillars_precision.png"))
plt.close(fig)

# ---- 4. rotation curve schematic ---------------------------------------
r_kpc = np.linspace(0.5, 32, 400)
v_flat = 220.0 * np.clip(r_kpc / 8.0, 0, 1) ** 0.5          # rises then flat
v_flat = np.where(r_kpc < 8, 220 * (r_kpc / 8.0), 220.0)     # solid-body core
v_kep = 220.0 * np.sqrt(8.0 / r_kpc)                        # Keplerian from 8 kpc
fig, ax = plt.subplots(figsize=(7.4, 4.4), constrained_layout=True)
ax.plot(r_kpc, v_flat, "b", lw=2.2,
        label="observed HI/Hα rotation curves: flat to 30+ kpc")
ax.plot(r_kpc, v_kep, "r--", lw=1.8,
        label="Keplerian expectation from visible mass (v ∝ r$^{-1/2}$)")
ax.set_xlabel("radius [kpc]")
ax.set_ylabel("rotation velocity [km/s]")
ax.set_title("The dark-motivation of flat rotation curves\n"
             "(schematic after Rubin & Ford 1970; Begeman 1989, NGC 3198)")
ax.legend(fontsize=8)
ax.set_ylim(0, 280)
fig.savefig(os.path.join(FIG, "rotation_curve_schematic.png"))
plt.close(fig)

print("\nwrote 4 figures: hubble_tension, dark_energy_w0wa, "
      "pillars_precision, rotation_curve_schematic")
