# Scalar Curvature Blindness (VSI)

Script: `code/cpCD1.py` (11/11), checkpoint C.

## What vanishes

For **both** classes — isotropic null radiation and vacuum — verified symbolically for
general `f`:

```
R = 0 ,   R_ab R^ab = 0 ,   R_abcd R^abcd = 0   (Kretschmann)
```

identically, even though `R_uu = εf ≠ 0` in the isotropic case and the Weyl tensor has
8 nonzero components in the vacuum case.

## Attribution

This is the classical **VSI** (vanishing scalar invariants) property of pp-waves: every
scalar *polynomial* curvature invariant, including those built with covariant
derivatives, vanishes. It is attributed to the established VSI literature and is **not
claimed here**. The campaign's contribution is not the VSI property but the fact that it
composes with an *independent* second blindness (the endpoint-area reflection symmetry)
to leave two non-isometric spacetimes indistinguishable to the combined data set.

## The caveat that must be stated

**Non-polynomial invariants need not vanish.** Coley, Hervik and Pelavas, *Nonvanishing
local scalar invariants even in VSI spacetimes with all polynomial curvature scalar
invariants vanishing*, Class. Quantum Grav. **26**, 055016 (2009), construct exactly
such invariants. Cartan invariants obtained from the Karlhede algorithm likewise do not
vanish and in fact **solve** the equivalence problem for vacuum pp-waves (Milson,
McNutt, Coley, arXiv:1209.5081).

Therefore every statement in this campaign about scalar blindness is scoped to
**polynomial** invariants, and the non-isometry of the witnesses is established by a
separate argument that does not rely on scalar invariants at all.

## What is NOT claimed

Vanishing curvature scalars **do not** imply flatness or the absence of physically
observable gravity. In both spacetimes:

- the curvature **tensor** is nonzero;
- the parallel-frame tidal matrix along the focusing ray is nonzero and would be
  measured by a freely falling detector;
- the Jacobi transfer matrix separates the witness pair.

Only the polynomial scalar invariants and the endpoint area coincide.
