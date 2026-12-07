# Two-window recovery

## The identity

Extend the observation window to the left by a **known stress-free interval** of length
`d > 0`, so `f = 0` on `[-d, 0]`. There `psi'' = 0`, so `psi` is affine:

```
psi_f(-d; eps) = psi_f(0; eps) - d psi'_f(0; eps) ,
psi'_f(0; eps) = [ psi_f(0; eps) - psi_f(-d; eps) ] / d .
```

**Verified exactly** on 3 276 (word, offset) pairs over `Q[eps]`, together with
`psi'(-d) = psi'(0)` — free flight does not change the derivative.

## Handling the squaring

We observe area responses, not `psi`. Each observation gives the **square** of an
entire function of `eps` that equals `1` at `eps = 0`. If `g^2 = G` with `g` entire and
`g(0) = 1`, then `g` is the unique such square root — the only alternative is `-g`, with
value `-1` at `eps = 0`. For point pulses `g` is a **polynomial**, and its coefficients
follow recursively from those of `G`, so no analytic-branch or caustic-free hypothesis
is needed in the discrete case.

**Verified**: the polynomial square root recovers `psi(0;.)` and `psi(-d;.)` exactly on
1 092 words over a three-letter alphabet, `n = 1..6`.

## The theorem

> **Two complete amplitude-resolved endpoint-area response functions, measured at
> starting locations separated by a known stress-free interval, determine the centred
> positive point-pulse train uniquely — its count, its spacing and its ordered masses.**

**Verified**: full reconstruction of 1 092 words from the **two area responses alone**,
with no derivative measured.

### Assumptions, stated

- Strictly positive point masses on **equally spaced centred slots**.
- Neumann terminal data `(1, 0)` at `L`.
- The offset `d` known and nonzero.
- **Two full amplitude-indexed functions**, not two scalar area measurements at a single
  amplitude.
- Stress-free terminal padding beyond the last pulse is **not** identifiable from
  Neumann terminal data; the centred-slot convention is what removes that freedom, and
  it is assumed.

> **No claim is made that gravitational observations provide this access.** This is a
> mathematical identifiability statement.

## Interpretation: changing the observation geometry

The first observer is blind to certain source differences. Moving the boundary
introduces sensitivity to transfer-matrix entries that were previously invisible —
specifically `M_21`, which the endpoint readout `M_22` does not see. This is an exact
model of how **additional context can expose a hidden distinction**, and it complements
the embedding obstruction, which describes how context can also *create* visibility for
a difference that was invisible in isolation.

## Attribution

The **strategy** — restore identifiability by modifying the system and re-measuring —
is classical. Rundell and Sacks recover a string density by adding known masses and
re-measuring the Dirichlet spectrum (*SIAM J. Appl. Math.* **73** (2013), 1020–1037,
`doi:10.1137/120896426`). **No originality is claimed for the strategy**, only for this
instance of it in the horizon boundary-value setting, where the modification is a
stress-free extension of the window rather than an added mass.

## Conditioning

`psi'(0)` is recovered as a **difference quotient**, so independent measurement errors
in the two area responses are amplified by `1/d`. The trade-off is explicit: a short
offset perturbs the geometry least and conditions the recovery worst.

**Exact identifiability is not stable numerical reconstruction**, and no stability claim
is made.
