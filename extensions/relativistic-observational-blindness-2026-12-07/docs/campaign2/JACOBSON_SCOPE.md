# Jacobson's Framework: Precise Scope

Scripts: `code/fpH.py` (H4), `code/fpI.py`.

## What was established

Jacobson's Clausius relation uses the heat flux with the **affine** weight,
`δQ ∝ ∫λ T_ab k^a k^b`. For the half-shift witness pair that weighted integral agrees:

```
affine-weighted flux:   0.148130946283   vs   0.148130946283      difference 1.3×10⁻¹⁵
```

because both profiles are palindromes about `L/2` and so share the total mass **and** the
first moment. Since the endpoint area is also shared, the horizon **entropy change** is
shared. So:

> Two non-isometric exact solutions can share the entropy change, the affine-weighted heat
> flux, and the endpoint area.

Separation appears only at the **second** affine moment, which the Clausius relation does
not use. The structural reason is the same one that produces the endpoint-area blindness:
a *linear* weight cannot see a reflection about the midpoint.

## The relationship between the exact identity and the Clausius relation

The exact integrated optical identity of Checkpoint H,

```
−log A(0) = ∫_0^L u ( R_kk + σ² + ½θ² ) du ,
```

is **not** a finite-window Clausius relation, and the two must not be equated.

| | Jacobson's Clausius relation | the identity above |
|---|---|---|
| horizon | a *small local* Rindler horizon | a *finite* window `[0,L]` |
| weighting | leading-order boost energy | exact affine weight `u` |
| shear | dropped at leading order | present as `∫uσ²` |
| nonlinear expansion | absent | present as `½∫uθ²` |
| status | an equation of state derived from thermodynamics | an exact rearrangement of Raychaudhuri |

The identity contains the nonlinear expansion term `½∫uθ²`, which has **no counterpart**
in the leading-order Clausius balance. Equating them would require a further proof and
**is not done here**.

Note also the finding of `INTEGRATED_OPTICAL_IDENTITIES.md`: in the **vacuum** case the
weighted split is a *tautology*, carrying no information beyond `A(0)`. So the optical
decomposition cannot be used to extract thermodynamic content there.

## The defensible interpretation

> Equal collective area responses can conceal different curvature and optical histories.

That is the whole claim. In particular:

- **Area-associated entropy** is shared by the witness pair, because the endpoint area is.
- **Entropy production** is not computed here and no statement is made about it.

## Explicitly NOT claimed

- No microscopic derivation of gravity.
- No equality of quantum entanglement entropy.
- No contradiction of Jacobson's results, in any of the three papers
  (gr-qc/9504004; Eling–Guedens–Jacobson gr-qc/0602001; Jacobson 1505.04753).
- No statement about non-equilibrium corrections or entanglement equilibrium.
- No connection to quantum gravity. The brief's instruction not to force one is honoured:
  there is no such connection in this material, and a limitative reading is the correct
  one.

**The Einstein field equation holds exactly in both witness spacetimes and is what
generated them.** Nothing here bears on its validity.
