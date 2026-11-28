#!/usr/bin/env python3
"""balance-figure.png: the budget-contrast frontier, proved range and beyond.

Both curves are drawn as RIGHT-CONTINUOUS staircases: the value shown at B = t/N holds on
[t/N, (t+1)/N), because N|C_n - n rho| is an integer and the admissible set changes only when
NB crosses an integer.
"""
from fractions import Fraction as F
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from balance import dp_signed_extrema, closed_form, N, K

TS = list(range(N//2, 171))
B = np.array([t/N for t in TS])
DP = np.array([abs(int(dp_signed_extrema(N, K, F(t, N))[0])) for t in TS], dtype=float)
CF = np.array([max(0, closed_form(N, F(t, N))) for t in TS], dtype=float)
pr = [i for i, t in enumerate(TS) if t < N]            # proved range B < 1
nb = [i for i, t in enumerate(TS) if t >= N]           # beyond

fig, ax = plt.subplots(figsize=(7.8, 5.0))
# right-continuous staircases; the proved segments are extended to B = 1 and stop there
ax.step(np.append(B[pr], 1.0), np.append(DP[pr], DP[pr][-1]), where="post",
        color="tab:blue", lw=2.1, label="exact maximum, integer DP  (proved range $B<1$)")
ax.step(B[nb], DP[nb], where="post", color="tab:blue", lw=2.1, ls=(0, (4, 2)),
        label=r"exact maximum, integer DP  (numerical, $B\geq 1$)")
ax.step(np.append(B[pr], 1.0), np.append(CF[pr], CF[pr][-1]), where="post",
        color="tab:orange", lw=1.3, ls="--",
        label=r"closed form $2\lfloor NB\rfloor-(N-1)$  (proved)")
ax.step(B[nb], CF[nb], where="post", color="tab:orange", lw=1.0, ls=":", alpha=0.8,
        label=r"same expression beyond $B<1$: an upper bound only")

ax.axvline(1.0, color="0.55", lw=1.0)
ax.text(0.995, 3.0, "end of the proved range", rotation=90, fontsize=7.4, color="0.4",
        va="bottom", ha="right")
# the proved plateau on [83/84, 1): value 83, open at the right-hand end
ax.plot([83/84, 1.0], [83, 83], color="tab:green", lw=3.2, alpha=0.5, solid_capstyle="butt",
        zorder=1)
ax.plot([1.0], [83], marker="o", ms=7, mfc="white", mec="tab:green", mew=1.6, zorder=6)

# at B = 1: exact 83 against the extrapolated 85
ax.plot([1.0], [83], marker="o", ms=5.5, color="tab:blue", zorder=7)
ax.plot([1.0], [85], marker="^", ms=7, mfc="white", mec="tab:orange", mew=1.6, zorder=7)


ax.plot([0.5], [1], "o", ms=7, color="tab:red", zorder=6)
ax.annotate("half-pulse design\n" r"$B=\lfloor N/2\rfloor/N=1/2$, max $|\Delta|=1$",
            xy=(0.5, 1), xytext=(0.535, 2.7), fontsize=8, color="tab:red",
            arrowprops=dict(arrowstyle="-", color="tab:red", lw=0.9))
ax.plot([83/84], [83], "s", ms=7, color="tab:green", zorder=6)
ax.annotate("published 84-slot word\n" r"$B=83/84$, max $|\Delta|=83$"
            "\n(optimal on $[83/84,\\,85/84)$)",
            xy=(83/84, 83), xytext=(0.50, 150), fontsize=8, color="tab:green",
            arrowprops=dict(arrowstyle="-", color="tab:green", lw=0.9))

ax.set_xlabel("Maximum allowed prefix imbalance (pulses)", fontsize=10)
ax.set_ylabel("Maximum absolute forward–reverse contrast\n" r"(in units of $h\,\Delta a$)",
              fontsize=10)
ax.set_yscale("log"); ax.set_xlim(0.46, 2.05); ax.set_ylim(0.8, 700)
ax.set_title(r"$k=53$ high pulses in $N=84$ slots: how much contrast a delivery budget allows",
             fontsize=10.5)
ax.grid(alpha=0.25, lw=0.5); ax.legend(fontsize=7.6, loc="lower right", framealpha=0.94)

# inset: the plateau and the B = 1 discrepancy, on a linear scale
axi = ax.inset_axes([0.44, 0.40, 0.34, 0.34])
sel = [i for i, t in enumerate(TS) if 80 <= t <= 90]
bi = np.array([TS[i]/N for i in sel]); di = DP[sel]; ci = CF[sel]
axi.step(bi, di, where="post", color="tab:blue", lw=1.8)
axi.step(bi, ci, where="post", color="tab:orange", lw=1.1, ls="--")
axi.plot([83/84, 1.0], [83, 83], color="tab:green", lw=4.0, alpha=0.45, solid_capstyle="butt")
axi.plot([1.0], [83], marker="o", ms=6, mfc="white", mec="tab:green", mew=1.5, zorder=6)
axi.plot([1.0], [83], marker="o", ms=4, color="tab:blue", zorder=7)
axi.plot([1.0], [85], marker="^", ms=6, mfc="white", mec="tab:orange", mew=1.5, zorder=7)
axi.axvline(1.0, color="0.55", lw=0.9)
axi.text(1.013, 82.0, "exact DP 83", fontsize=6.8, color="tab:blue", va="top")
axi.text(1.013, 85.9, "formula 85", fontsize=6.8, color="tab:orange", va="bottom")
axi.text(0.955, 78.9, "plateau 83 on $[83/84,1)$,\nopen circle at $B=1$", fontsize=6.4,
         color="tab:green", ha="left", va="bottom")
axi.set_xlim(0.952, 1.075); axi.set_ylim(78.5, 89.5)
axi.tick_params(labelsize=6.2); axi.grid(alpha=0.25, lw=0.4)
axi.set_title("detail at $B=1$ (linear)", fontsize=7.2, pad=2)
fig.tight_layout()
fig.savefig("balance-figure.png", dpi=170)
print("wrote balance-figure.png")
