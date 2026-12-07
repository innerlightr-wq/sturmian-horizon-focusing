# Vacuum Weyl Blindness

Scripts: `code/cpCD1.py`, `code/cpD.py` (12/12).

## The vacuum endpoint observer

In the anisotropic vacuum class the endpoint area is `A = ψ₊(0)ψ₋(0)` with
`ψ₋(ε) = ψ₊(−ε)`, so the vacuum observer reads only the **even part** of
`ψ(0;·)`:

```
A_f(0;ε) = ψ(0;ε) ψ(0;−ε)
```

Results, all exact over `ℚ`:

- **D2.** Every one of the 16 established endpoint-degenerate pairs (`n = 2..8`, binary
  alphabet) also has identical `ψ₋(0;ε)` for every `ε`, hence identical vacuum endpoint
  area. The degeneracies transfer.
- **D4.** The vacuum area response is an **even** polynomial in `ε` of degree `2n` with
  top coefficient `(−1)^n (J_n/2^n)²` — the *square* of the top Volterra moment. Over
  3279 words on a 3-letter alphabet, `n = 1..7`.
- **D4b.** Since `J_n = (h^n/2)∏w_i > 0` for positive masses, its square still determines
  `∏w_i`, hence the high-mass count. Step 1 of the sharp theorem survives the loss of
  the odd powers of `ε`.
- **D3.** The sharp constants are **unchanged**: `ω = (a−b)h²n⌊n²/16⌋` for the vacuum
  area observer at every even `n` tested, exhaustive `2^n` censuses `n = 2..12`.
- **D4c.** Every composite-length construction transfers, with the same second-moment
  gap `2(a−b)h²mjkℓ(m−ℓ)`; 54 cases with `n ≤ 12`.

## A refutation of my own hypothesis

**D3b.** I expected the vacuum observer to be *strictly coarser* than the Ricci endpoint
observer, since it discards the odd part of `ψ(0;·)`. **This is false.** It has exactly
the same degenerate fibres at every `n` tested.

The reason, and the supporting fact D3c: `ψ(0;ε) > 0` for every `ε ≤ 0` and every
nonnegative point-pulse word (1092 words, `n = 1..6`), so `ψ(0;·)` has no nonpositive
root. All its roots `r_i` are therefore positive, and
`A = ∏(1 − ε²/r_i²)` determines them. Discarding the odd part loses nothing for
nonnegative sources.

**Consequence (D3d):** every sharp modulus, every degeneracy family and the whole
composite-length theorem transfer verbatim to the vacuum class. This is why the campaign
can speak of a single result covering both physical realisations.

## Perturbative structure

**D5.** First order cancels exactly:
`A_f(0;ε) = 1 + (ε²/4)(2J₂ − J₁²) + O(ε⁴)` — the vacuum area response is **second**
order while the shear is first order.

**D5b, the exact optical identity:**
```
2J₂ − J₁²  =  −2 ∫₀^L t M(t)² dt ,     M(t) = ∫_t^L f
```
So the vacuum area deficit is the **integrated square of the optical shear**, and is
never positive: the wave always focuses, at second order, regardless of the profile.

**D5c, scope.** At weak drive the shear is `O(ε)` while the area response is `O(ε²)`:
curvature can be large relative to what the area observer detects. This is a statement
about perturbative **orders of different observables**, and is *not* a statement about
different rates of physical time.
