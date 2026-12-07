# Prior Art and Originality Audit

Checkpoint I. Searches conducted 7 December 2026. **No claim of exhaustive originality is
made**; the operative phrase throughout is *not located in the literature reviewed*.

## Items located, with their bearing on this campaign

### 1. The equivalence problem for pp-waves is SOLVED

**Milson, McNutt, Coley**, *Invariant classification of vacuum PP-waves*,
arXiv:1209.5081. Abstract: "We solve the equivalence problem for vacuum PP-wave
spacetimes by employing the Karlhede algorithm. Our main result is a suite of Cartan
invariants that allows for the complete invariant classification of the vacuum pp-waves."
Establishes that at most **fourth-order** covariant derivatives of the curvature tensor
are required, and proves this bound **sharp** with explicit examples.

Related: **arXiv:1210.0746** (*Vacuum Plane Waves; Cartan Invariants and physical
interpretation*), **arXiv:2407.18410** (*IDEAL characterization of vacuum pp-waves*),
**arXiv:1208.5027** (*Vacuum Kundt Waves*), **arXiv:1901.02635** (*Differential
invariants of Kundt waves*).

**Bearing:** decisive for attribution. Theorem B of this campaign is an **explicit
elementary instance of a classification that already exists in principle**. No new
classification result is claimed, and this must be stated up front in any manuscript. The
literature also makes clear that the pp-wave family containing mutually non-isometric
subfamilies parametrised by free functions is standard knowledge.

### 2. Non-polynomial invariants need not vanish in VSI spacetimes

**Coley, Hervik, Pelavas**, *Nonvanishing local scalar invariants even in VSI spacetimes
with all polynomial curvature scalar invariants vanishing*, Class. Quantum Grav. **26**,
055016 (2009) (arXiv:0806.2144).

**Bearing:** the exact caveat needed for Checkpoint C. Every scalar-blindness statement
in this campaign is therefore scoped to **polynomial** invariants, and the non-isometry
is established without appeal to scalar invariants at all.

### 3. The closest adjacent work: persistent observables

**Flanagan, Grant, Harte, Nichols**, *Persistent gravitational wave observables:
Nonlinear plane wave spacetimes*, Phys. Rev. D **101**, 104033 (2020)
(arXiv:1912.13449). Verified in the full text (§I): their persistent observables "are
'degenerate' in the linearized, plane wave limit, in the sense that they can be written
in terms of only three functions… One might expect that at higher order these
degeneracies are broken. However, we instead find in this paper that these degeneracies
(or linear relationships between observables) are replaced with nonlinear relationships
between observables." The nonlinear relation they then exhibit is the Wronskian
`W = a(u)ḃ(u) − ȧ(u)b(u)`.

**Bearing, and the key distinction:**

| | their degeneracy | this campaign |
|---|---|---|
| object | relations **among different observables** | **two non-isometric spacetimes** |
| within | a **single** spacetime | a **pair** |
| conclusion | observables are not independent | one observable cannot separate the pair |

These are different notions and must not be conflated. Their Wronskian **is** the
`det Φ = 1` relied on in `GEODESIC_MEMORY.md`, and it is what forces the off-diagonal
product to be shared — so result E1e should be read as a refinement consistent with
their framework, with the Wronskian constraint credited to the classical/their
emphasis. They also note that nonlinear plane waves "always have a nonzero relative
velocity after a burst, often called velocity memory", consistent with `c₂₁ ≠ 0` here.

### 4. Background and framing references

- **Roche, Aazami, Cederbaum**, *Exact Parallel Waves in General Relativity*,
  Gen. Relativ. Gravit. **55** (2023), arXiv:2207.03591 — review of wavelike spacetimes
  with parallel rays: null coordinates, Penrose limits, causality, geodesic
  completeness and **existence of conjugate points**; includes a counterexample to the
  Ehlers–Kundt conjecture.
- **Blau**, *Plane Waves and Penrose Limits* (lecture notes) — §2.2 for the Brinkmann
  near-uniqueness statement, §3.1 for the Heisenberg isometry algebra, §4 for Penrose
  limits. Quoted precisely, including its hedge ("specified **almost** uniquely");
  the residual group is derived in this campaign rather than taken from it.
- **Harte et al.**, arXiv:2407.00174, *Gravitational wave memory and its effects on
  particles and fields* — memory framework.
- **Holland, Sparling**, arXiv:2405.12748 — listed in the brief.
- **Jacobson**, *Thermodynamics of spacetime: the Einstein equation of state* —
  the Clausius relation used in `JACOBSON_THERMODYNAMIC_SCOPE.md`.
- Memory-profile degeneracy in the data-analysis literature (e.g. strain-inversion
  degeneracy) is a *statistical/observational* degeneracy, not an exact geometric one,
  and is a different phenomenon.

## Searches that returned nothing on point

- Inverse recovery of a plane-wave profile from focusing/conjugate-point data; the
  Borg–Levinson literature is about Sturm–Liouville/Schrödinger boundary spectral data
  and was not found applied to this geometric setting.
- "Time-reversed profile gives the same focusing / same conjugate point structure in two
  distinct spacetimes" — no hit.
- Endpoint-area (two-cross-section) observational blindness for plane waves — no hit.
- The Jacobson affine-weighted-flux coincidence between non-isometric solutions — no hit.

## Originality assessment

What is **standard and attributed**: the VSI property; the Rosen/Brinkmann
correspondence; the Penrose limit construction; the Heisenberg isometry algebra; the
solved equivalence problem for vacuum pp-waves; the Wronskian constraint; the existence
of non-isometric pp-wave subfamilies.

What **was not located in the literature reviewed**: the combination of (i) an exact,
all-amplitude, non-perturbative coincidence of a *boundary* observable between (ii) two
*certified non-isometric* exact solutions, together with (iii) the entry-by-entry
identification of which memory components are shared and which are not, (iv) the
fixed-amplitude full-transfer degeneracy and its constant-curvature obstruction, and
(v) the exact interior-reconstruction identity that bounds the result from above.

## Five priority questions, answered

1. **Is the endpoint-area blindness for plane waves known?** Not located. The adjacent
   degeneracy literature concerns relations among observables within one spacetime.
2. **Is the non-isometry of such pairs new?** No — in principle it is settled by the
   Karlhede algorithm. Theorem B is an explicit, self-contained instance; it claims no
   classification priority.
3. **Is the memory decomposition known?** The Wronskian constraint is standard and is
   emphasised by Flanagan–Grant–Harte–Nichols. The specific statement that displacement
   memory is shared *because* the witnesses are palindromes, while velocity memory is
   not, was not located.
4. **Is the Jacobson coincidence known?** Not located.
5. **Is the interior-reconstruction identity known?** The identity is elementary and
   almost certainly appears somewhere in the inverse-problem or optical-scalar
   literature; no priority is claimed for it. It is included because it bounds the scope
   of the campaign's own claims, which is its function here.
