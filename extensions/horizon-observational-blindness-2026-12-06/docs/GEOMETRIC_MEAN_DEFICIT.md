# The exact geometric-mean deficit

## Three equivalent forms

With `fbar = b + (a-b)p = M_0/L` the mean stress:

```
F(p)    = (a-b) p(1-p) / (4[b + (a-b)p])
F(fbar) = (fbar - b)(a - fbar) / (4(a-b) fbar)
        = [ a + b - fbar - ab/fbar ] / (4(a-b))
```

**Confirmed** on 35 exact rational `(a,b,p)` points: all three agree identically.

## The deficit identity

```
F_max - F(fbar) = ( fbar - sqrt(ab) )^2 / ( 4 (a-b) fbar ) ,
      F_max     = (sqrt a - sqrt b) / (4(sqrt a + sqrt b)) .
```

**Proof.** Since `a - b = (sqrt a - sqrt b)(sqrt a + sqrt b)`,

```
F_max = (a + b - 2 sqrt(ab)) / (4(a-b)) ,
```

so

```
F_max - F(fbar) = [ fbar - 2 sqrt(ab) + ab/fbar ] / (4(a-b))
                = [ fbar^2 - 2 sqrt(ab) fbar + ab ] / (4(a-b) fbar)
                = ( fbar - sqrt(ab) )^2 / (4(a-b) fbar) .   ∎
```

**Verified in exact arithmetic**, not numerically: checked at 24 points with `(a,b)`
perfect squares — `(4,1), (9,4), (16,1), (25,9)` — so that `sqrt(ab)` is rational and
the identity is an equality of exact fractions. The cleared polynomial form
`(a + b - 2g) f - ((a+b) f - f^2 - ab) = (f - g)^2` with `g^2 = ab` is formalised in
Lean as `geometric_mean_deficit`.

## What the identity buys

1. **It proves the optimiser without differentiation.** The right-hand side is a square
   over a positive quantity, so it is `>= 0` and vanishes **exactly** when
   `fbar = sqrt(ab)`. No calculus, no second-derivative test, no boundary check.

2. **It quantifies the loss.** The shortfall from maximal ambiguity is exactly
   `(fbar - sqrt(ab))^2 / (4(a-b) fbar)` — quadratic in the displacement of the mean
   stress from the geometric mean, with an explicit coefficient.

3. **The geometric mean is not an assumption.** It arises from the extremal problem.
   Nothing in the set-up normalises anything to `sqrt(ab)`; the optimisation produces it.

## Square-root normalisation

With `u = sqrt a/(sqrt a + sqrt b)` and `v = sqrt b/(sqrt a + sqrt b)`, so `u + v = 1`:

```
F_max = (u - v)/4 = (1/4) tanh( (1/4) ln(a/b) ) .
```

**Confirmed** at `(a,b) = (4,1), (9,4), (16,1), (25,9), (2,1), (3,1)` to machine
precision. The `tanh` form follows from `e^{(1/2)ln(a/b)} = sqrt(a/b)` and
`tanh r = (e^{2r}-1)/(e^{2r}+1)`.

This is an exact correspondence with the square-root asymmetry framework: the maximal
normalised ambiguity is one quarter of the normalised asymmetry of `(sqrt a, sqrt b)`.

> **The logarithmic coordinate `(1/4) ln(a/b)` is an algebraic substitution, not a
> physical relativistic rapidity, and is not interpreted as one.**

## Scope

The optimisation runs over the **fixed-mass classes parameterised by `p`**. It is **not
automatically** a sharp ambiguity theorem for an observer acting on the union of all
masses — in that union, observationally equivalent sources could have different total
masses, and the union class is not treated here.
