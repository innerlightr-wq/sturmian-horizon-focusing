# Jacobson Thermodynamic Scope

Script: `code/cpFGH.py` (8/8), checkpoint F.

## The result

Jacobson's Clausius relation `δS = δQ/T` for local Rindler horizons uses the heat flux
with the **affine** weight:

```
δQ  ∝  ∫ λ T_ab k^a k^b
```

For the half-shift witness pair that weighted integral **agrees**:

```
total integrated curvature     M₀ = 0.296261892565   (both)
affine-weighted flux           0.148130946282  vs  0.148130946282
                               difference 2.50×10⁻¹⁵
```

The reason is structural: both profiles are palindromes about `L/2`, so they share the
total mass **and** the first moment. Separation appears only at the **second** affine
moment — `0.0923869323` vs `0.0947258420`, difference `2.339×10⁻³` — which the Clausius
relation does not use.

Since the endpoint area is also shared, the horizon **entropy change** is shared. So:

> Two non-isometric exact solutions can share the entropy change, the affine-weighted
> heat flux, and the endpoint area.

The thermodynamic bookkeeping is blind to the pair as well. This is a genuine extension
of the blindness, not a restatement of it, because it follows from the first-moment
coincidence rather than from the transfer-matrix reflection symmetry.

## Scope — stated explicitly and not exceeded

The above does **not** say:

- that the Einstein field equation fails — it holds **exactly** in both spacetimes and
  is what generated them;
- that Jacobson's thermodynamic derivation is invalid or incomplete;
- anything about a **microscopic origin of gravity**;
- anything about entanglement equilibrium, nonequilibrium corrections (Eling–Guedens–
  Jacobson), or quantum gravity.

Checkpoints F1, F3 and F4 of the brief were therefore scoped to this statement rather
than developed into interpretation. The brief's instruction not to force a connection to
quantum gravity is honoured: there is no such connection here, and a negative/limitative
reading is the correct one.

## What a reader should take from it

The interesting content is **where** the separation lives: at the second affine moment.
The Clausius relation integrates the flux against a linear weight, and a linear weight
cannot see a reflection about the midpoint. That is the same structural fact — invariance
under reflection — that produces the endpoint-area blindness in the first place, now
appearing in a thermodynamic rather than optical observable.
