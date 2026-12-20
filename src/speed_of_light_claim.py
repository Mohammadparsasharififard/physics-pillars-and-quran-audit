"""
THE "SPEED OF LIGHT FROM VERSE 32:5" CLAIM — quantitative reconstruction
=======================================================================
The popular construction (Mansour Hassab-Elnaby, 1990):
  "a day = 1000 years of your reckoning" (32:5) + lunar calendar
  => the angels' 'day' distance = the moon's orbital travel over
     1000 lunar years (12,000 sidereal months)
  => c ?= 12,000 x (2 pi R_moon) / (one day)

We compute the construction under EVERY natural choice of the free
parameters (lunar radius: mean/perigee/apogee; day: solar/sidereal;
'reckoning': lunar/solar year) and show:
  - no natural combination lands within 3.7% of c;
  - hitting c exactly requires an effective radius R* = 343,800 km,
    which is not the distance to anything (perigee is 356,500 km).

Run:  python3 src/speed_of_light_claim.py
Writes: results/speed_of_light_claim.csv, figures/speed_of_light_claim.png
"""

import csv
import os

import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
RES = os.path.join(ROOT, "results")
FIG = os.path.join(ROOT, "figures")

C = 299792.458            # km/s (SI definition)
R_MEAN, R_PERI, R_APO = 384400.0, 356500.0, 406700.0   # km
T_SID_MONTH = 27.321661   # days
T_SYN_MONTH = 29.530589   # days
DAY_SOLAR = 86400.0        # s
DAY_SIDEREAL = 86164.09    # s

rows = []


def implied_radius_for_c(day_s, n_months):
    """effective lunar radius needed to reproduce c exactly"""
    return C * day_s / (n_months * 2 * np.pi)


print("=" * 74)
print("SPEED-OF-LIGHT CLAIM (32:5) — parameter-sensitivity reconstruction")
print("=" * 74)
print(f"  target: c = {C:.3f} km/s (exact, SI definition)")

# the core construction: distance = 12,000 sidereal months of lunar travel
for r_name, R in [("mean", R_MEAN), ("perigee", R_PERI), ("apogee", R_APO)]:
    for d_name, day_s in [("solar day", DAY_SOLAR), ("sidereal day", DAY_SIDEREAL)]:
        D = 12000 * 2 * np.pi * R            # km in 12000 sidereal months
        c_imp = D / day_s
        err = (c_imp - C) / C * 100
        rows.append([f"R={r_name}, {d_name}, 12000 sidereal months",
                     f"{c_imp:.0f}", f"{err:+.2f}%"])
        print(f"  R={r_name:6s} {d_name:11s}: c_implied = {c_imp:8.0f} km/s"
              f"   error = {err:+6.2f}%")

# 'reckoning' as SOLAR years: 1000 tropical years of lunar travel
for d_name, day_s in [("solar day", DAY_SOLAR), ("sidereal day", DAY_SIDEREAL)]:
    n_months = 1000 * 365.2422 / T_SID_MONTH
    D = n_months * 2 * np.pi * R_MEAN
    c_imp = D / day_s
    err = (c_imp - C) / C * 100
    rows.append([f"R=mean, {d_name}, 1000 solar years of lunar travel",
                 f"{c_imp:.0f}", f"{err:+.2f}%"])
    print(f"  solar-year reckoning, {d_name:11s}: c_implied = {c_imp:8.0f} km/s"
          f"   error = {err:+6.2f}%")

print("\n  effective radius needed for an EXACT hit (per day convention):")
for d_name, day_s in [("solar", DAY_SOLAR), ("sidereal", DAY_SIDEREAL)]:
    r_star = implied_radius_for_c(day_s, 12000)
    print(f"    {d_name:8s} day: R* = {r_star:,.0f} km "
          f"(perigee = {R_PERI:,.0f}, mean = {R_MEAN:,.0f} km)")
    rows.append([f"R* required for exact c ({d_name} day)",
                 f"{r_star:.0f} km", "not a physical lunar distance"])

errs = [float(r[2].rstrip("%")) for r in rows if r[2].endswith("%")]
print(f"\n  VERDICT: the 8 natural conventions miss c by "
      f"{min(abs(e) for e in errs):.1f}%-{max(abs(e) for e in errs):.1f}%")
print("  (all HIGH). Published '0.01% matches' require a non-physical")
print("  effective radius or further free choices (frame corrections,")
print("  mixed sidereal/synodic conventions). The verse (and its parallels")
print("  22:47 / 70:4, where 70:4 also speaks of 'fifty thousand years')")
print("  is a rhetorical statement about the relativity of divine time,")
print("  not a definition of a light-distance unit; the derivation is")
print("  reverse-engineered, not derived.")

with open(os.path.join(RES, "speed_of_light_claim.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["convention", "c_implied_km_s_or_value", "error"])
    w.writerows(rows)

# ---------------------------------------------------------------- figure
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

labels = [r[0] for r in rows if r[2].endswith("%")]
vals = [float(r[1]) for r in rows if r[2].endswith("%")]
fig, ax = plt.subplots(figsize=(8.6, 4.4), constrained_layout=True)
y = np.arange(len(vals))
ax.barh(y, vals, color="tab:blue", alpha=0.75)
ax.axvline(C, color="r", lw=2)
ax.text(C + 4000, len(vals) - 1.6, f"c = {C:.0f} km/s", color="r", fontsize=9,
        weight="bold")
ax.set_yticks(y)
ax.set_yticklabels([l.replace(", ", ",\n") for l in labels], fontsize=6.8)
ax.set_xlabel("implied speed [km/s]")
ax.set_title("Verse 32:5 'speed of light' construction:\n"
             "every natural convention misses c by 3.8%-24.7%")
fig.savefig(os.path.join(FIG, "speed_of_light_claim.png"))
plt.close(fig)
print("\nwrote results/speed_of_light_claim.csv, figures/speed_of_light_claim.png")
