#!/usr/bin/env python3
"""balance-figure.png: the budget-contrast frontier, proved range and beyond."""
from fractions import Fraction as F
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from balance import dp_signed_extrema, closed_form, N, K, B_min

TS = list(range(N//2, 171))
B = np.array([t/N for t in TS])
DP = np.array([abs(int(dp_signed_extrema(N, K, F(t, N))[0])) for t in TS], dtype=float)
CF = np.array([max(0, closed_form(N, F(t, N))) for t in TS], dtype=float)
proved = B < 1.0

fig, ax = plt.subplots(figsize=(7.6, 4.9))
ax.step(B[proved], DP[proved], where="post", color="tab:blue", lw=2.0,
        label="exact maximum, integer DP  (proved range $B<1$)")
ax.step(B[~proved], DP[~proved], where="post", color="tab:blue", lw=2.0, ls=(0, (4, 2)),
        label=r"exact maximum, integer DP  (numerical, $B\geq 1$)")
ax.plot(B[proved], CF[proved], color="tab:orange", lw=1.2, ls="--",
        label=r"closed form $2\lfloor NB\rfloor-(N-1)$  (proved)")
ax.plot(B[~proved], CF[~proved], color="tab:orange", lw=1.0, ls=":", alpha=0.75,
        label=r"same expression beyond $B<1$: an upper bound only")
ax.axvline(1.0, color="0.55", lw=1.0)
ax.text(1.005, 4, "end of the proved range", rotation=90, fontsize=7.6, color="0.4",
        va="bottom")

ax.plot([0.5], [1], "o", ms=7, color="tab:red", zorder=5)
ax.annotate("half-pulse design\n" r"$B=\lfloor N/2\rfloor/N=1/2$, max $|\Delta|=1$",
            xy=(0.5, 1), xytext=(0.54, 2.6), fontsize=8, color="tab:red",
            arrowprops=dict(arrowstyle="-", color="tab:red", lw=0.9))
ax.plot([83/84], [83], "s", ms=7, color="tab:green", zorder=5)
ax.annotate("published 84-slot word\n" r"$B=83/84$, max $|\Delta|=83$"
            "\n(optimal on $[83/84,\\,85/84)$)",
            xy=(83/84, 83), xytext=(0.60, 170), fontsize=8, color="tab:green",
            arrowprops=dict(arrowstyle="-", color="tab:green", lw=0.9))

ax.set_xlabel("Maximum allowed prefix imbalance (pulses)", fontsize=10)
ax.set_ylabel("Maximum absolute forward–reverse contrast\n" r"(in units of $h\,\Delta a$)",
              fontsize=10)
ax.set_yscale("log"); ax.set_xlim(0.46, 2.05)
ax.set_title(r"$k=53$ high pulses in $N=84$ slots: how much contrast a delivery budget allows",
             fontsize=10.5)
ax.grid(alpha=0.25, lw=0.5); ax.legend(fontsize=7.8, loc="lower right", framealpha=0.94)
fig.tight_layout()
fig.savefig("balance-figure.png", dpi=170)
print("wrote balance-figure.png")
