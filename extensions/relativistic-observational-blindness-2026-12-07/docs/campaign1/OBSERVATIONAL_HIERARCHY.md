# The Observational Hierarchy

Script: `code/cpFGH.py` (checkpoint G2), `code/cpEG.py` (checkpoint G1).

## The lattice

| level | observable | witness 1 | witness 2 |
|---|---|---|---|
| `O₀` | all polynomial scalar curvature invariants | agree (all vanish), `0` | agree |
| `O₁` | endpoint area at one amplitude | agree | agree |
| `O₂` | endpoint area at **all** amplitudes | agree, `1.59×10⁻¹³` | agree |
| `O₃` | endpoint area **and** normal derivative `ψ'(0)` | **separate**, `9.64×10⁻²` | agree |
| `O₄` | full transverse Jacobi matrix `Φ(L,0)` | separate, `2.18×10⁻²` | agree |
| `O₅` | fixed-amplitude full transfer matrix (adds `I = ∫ψ⁻²`) | separate | agree, `0.00×10⁰` |
| `O₆` | area history `A(u)` on all of `[0,L]` | separate | **separate** |
| `O₇` | the profile `f` / the metric | separate | separate |

**Witness 1** = the half-shift sandwich pair `f_A = g·g^rev`, `f_B = g^rev·g`.
**Witness 2** = the fixed-amplitude pair of `FIXED_AMPLITUDE_NONIDENTIFIABILITY.md`.

The two witnesses place their first strict step at **different levels**, which is what
makes the inclusions strict with explicit certificates rather than merely plausible.

## The two key facts

**G2a/G2b — the amplitude sweep buys nothing.** Witness 1 survives the entire
all-amplitude area response (`1.59×10⁻¹³`) and is separated only when the normal
derivative is added (`9.64×10⁻²`), a ratio of `6.1×10¹¹`. So `O₂ ⊊ O₃` strictly. This
is the content of the result being *exact* rather than perturbative: there is no
amplitude at which the degeneracy breaks.

**G1 — the hierarchy terminates, and `O₆ = O₇`.** With `A = ψ²`, exactly:

```
−A''/A + (A')²/(2A²)  =  −2ψ''/ψ  =  R_uu
```

verified symbolically. The full area history determines the source **pointwise**, with
no quadrature and no inverse problem.

## The central structural point of the campaign

`G1` is the statement that bounds the whole result from above, and it should be read
before any of the blindness statements:

> The ambiguity is **not** a failure of the area observable in general. An observer with
> the area at every intermediate `u` reconstructs the stress profile exactly. The
> blindness is a property of **endpoint data alone**.

So this work is about *what two cross-sections can and cannot carry*. It is **not** a
limit on curvature reconstruction from complete histories, and it is not a claim that
general relativity fails to determine curvature from observation. Any such reading is
incorrect.

## Recursive structure (G2, brief item 2)

Each level is obtained from the previous one by adding exactly one datum, and each
addition has a precise cost:

- `O₀ → O₁`: adding any non-polynomial information at all (the polynomial invariants are
  identically zero and carry nothing).
- `O₁ → O₂`: the full amplitude family — **no gain** on witness 1.
- `O₂ → O₃`: the normal derivative — breaks witness 1.
- `O₃ → O₅`: the interior integral `∫ψ⁻²` — still no gain on witness 2.
- `O₅ → O₆`: interior access at all `u` — completes the problem.

The only step that is *complete* is the last, and the only step that is *free* is the
second.
