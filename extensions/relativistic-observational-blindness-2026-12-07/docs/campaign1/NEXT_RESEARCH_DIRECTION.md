# Next Research Direction

Ranked by expected value, with the reason each is or is not worth doing. No new campaign
is initiated here.

## 1. Non-palindromic witnesses (highest value, cheapest)

Theorem B currently needs `f_A` palindromic, because that is what shrinks the orbit to a
single point. The half-shift construction *produces* palindromes, so the hypothesis and
the witness are coupled. **Question:** are there degenerate pairs with the same support in
which *neither* profile is a palindrome?

Why it matters: it would decouple Theorem B's hypothesis from the construction, and it
would break the `c₁₁ = c₂₂` coincidence — so the resulting pair would share the endpoint
area while differing in **displacement** memory as well as velocity memory. That is a
strictly stronger blindness statement than anything established here.

Why it is cheap: the exchange criterion `P₁₂Q₂₁ = P₂₁Q₁₂` (Lean: `M2.exchange`) is a
single polynomial condition. Searching for non-palindromic solutions is a finite algebra
problem on words, and the existing exact-rational machinery already handles it.

## 2. Closing exhaustiveness beyond n = 9

The palindromic-block-word theorem is verified exhaustive to `n = 9`. The three
exceptions at `n = 8` that originally broke the arbitrary-power family show the structure
is not obvious. A proof — or a counterexample at `n = 10..12` — would settle whether the
palindromic classification is complete.

## 3. The constant-curvature degeneracy as a theorem

`E2g2` found that for a constant-curvature base the first-order constraints
`δM₀` and `δI` are **exactly** proportional, with ratio `ω²`, because
`((ln ψ₀)')' = −ω²ψ₀⁻²`. This was discovered as a solver obstruction and verified
numerically to `2.2×10⁻¹⁶`. It should be a clean lemma with a one-line proof, and it
plausibly generalises: *which* bases make `k` prescribed constraint functionals
degenerate? That is a question about the Sturm–Liouville structure, not about relativity,
and may be the most portable finding in the campaign.

## 4. Second-moment separation as the general obstruction

Three independent observables in this campaign separate the witnesses **at the second
moment and not before**: the profile itself (`μ₂`), the Clausius heat flux (second affine
moment), and the hierarchy step `O₂ → O₃`. This is unlikely to be coincidence —
reflection about the midpoint kills all odd-weighted functionals. Formulating "an
observable built from weights of degree ≤ 1 cannot separate a reflection pair" as a
general lemma would unify `B3d`, `F2` and `G2a` and would predict in advance which
observables are blind.

**This is the most likely route to a genuinely new theorem**, and it is a statement about
moment functionals, independent of the GR setting.

## 5. Finite-scale Penrose transfer (low value, high cost)

Showing that a family of non-plane-wave spacetimes has both matching Penrose limits and
matching finite-scale boundary observables. (ii) does not follow from (i), and there is no
indication it holds. Recorded for completeness; **not recommended**.

## Explicitly not pursued

- The **odd-prime injectivity conjecture** remains open and was deliberately not made a
  priority, per the brief.
- Any extension toward quantum gravity, Bell inequalities, incircle geometry or emergent
  spacetime. There is no connection to force and none is sought.
