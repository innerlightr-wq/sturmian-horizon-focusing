#!/usr/bin/env python3
"""One figure: the q = 65 and q = 84 cases, forward and reversed."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import model, words
from predict import D_integer, weights

fig, ax = plt.subplots(2, 2, figsize=(10.2, 6.4), sharey="row")
for row, N in enumerate((65, 84)):
    w0 = words.one_c_beta(N)
    for col, (tag, w) in enumerate((("forward", w0), ("reversed", w0[::-1]))):
        a = ax[row][col]
        c, L = model.slot_centres(N)
        amps = np.array([model.A1_AMP if s else model.A0_AMP for s in w])
        M0, M1 = model.moments(w)
        lam_bar, mid = M1/M0, -L/2
        hh, ha, D, C = weights(w)
        a.vlines(c, 0, amps, color="tab:blue" if col == 0 else "tab:orange", lw=1.1)
        a.axvline(mid, color="0.45", ls="--", lw=1.2)
        a.axvline(lam_bar, color="tab:red", lw=1.6)
        a.set_xlim(-L-0.5, 0.5); a.set_ylim(0, 3.45)
        a.text(0.5, 0.965, f"$q={N}$, {tag}", transform=a.transAxes, ha="center", va="top",
               fontsize=10, weight="bold")
        a.text(0.5, 0.80,
               r"$\bar\lambda=%.3f$,  midpoint $-L/2=%.1f$" "\n"
               r"$H_{\rm heat}=%.1f$,  $H_{\rm area}=%.1f$" "\n"
               r"$D=2M_1+LM_0=%s$,   $C=%+.5f$" % (lam_bar, mid, hh, ha, ("0" if abs(D)<1e-9 else "%+.0f" % D), C),
               transform=a.transAxes, ha="center", va="top", fontsize=8.4,
               bbox=dict(fc="white", ec="0.8", alpha=0.92, pad=2.6))
        a.set_xlabel(r"affine parameter $\lambda$   ($P$ at $\lambda=0$)", fontsize=9)
        if col == 0:
            a.set_ylabel("pulse amplitude", fontsize=9)
        a.tick_params(labelsize=8); a.grid(alpha=0.22, lw=0.5)
ax[0][0].plot([], [], color="tab:red", lw=1.6, label=r"energy centroid $\bar\lambda=M_1/M_0$")
ax[0][0].plot([], [], color="0.45", ls="--", lw=1.2, label=r"window midpoint $-L/2$")
ax[0][0].legend(fontsize=7.8, loc="lower left", framealpha=0.92)
fig.suptitle(r"$D=0$ exactly when the energy centroid sits at the window midpoint."
             "\n"
             r"Even convergent index ($q=65$): centroid on the midpoint, $D=0$, reversal changes "
             r"nothing.   Odd index ($q=84$): $D=\mp(q-1)=\mp83$, reversal flips the sign.",
             fontsize=10.2)
fig.tight_layout(rect=(0, 0, 1, 0.945))
fig.savefig("figure.png", dpi=170, bbox_inches="tight")
print("wrote figure.png")
