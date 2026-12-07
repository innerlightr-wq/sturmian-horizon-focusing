# Claim–evidence map — final release

Final-audit runs `20261206-224838` / `20261206-225020`: **33 assertions, 33 PASS,
0 FAIL**; `cpB` and `cpCD` byte-identical across the two runs, `cpI` assertion lines
byte-identical. Prior campaigns re-run: **Campaign I 69/69**, **Campaign II 62/62**.
Repository baseline **65/65** at `c7a05a2`. Lean: **16 theorems, 0 sorry, no sorryAx**.
Manuscript: **12 pages**, 0 errors, 0 undefined references, 0 overfull boxes.

**Total across the three campaigns: 164 assertions, 0 failures.**

| claim | evidence | classification |
|---|---|---|
| composite gap `2(a-b)h^2 m j k l(m-l)` | `cpB` B — 630 exact rational points | **potentially original sharp theorem** |
| `h^2` scaling | `cpB` Bb | proved |
| the pairs are exact all-orders collisions | `cpB` B(collision) — 54 pairs | consequence of the arbitrary-power theorem |
| bound `2(a-b)h^2 m floor(d^2/4) floor(m^2/4)`, matching the proposed table | `cpB` B1 — `n = 9,15,21,25,27,35` | **potentially original** |
| `d = 2` recovers the sharp even-length constant | `cpB` B1b — `m = 1..39` | proved |
| bound equals the exhaustive modulus at every available census | `cpB` B1c — `n = 4,6,8,9,10,12` | computational finding (evidence of sharpness, **not** a proof) |
| every composite `n` has positive ambiguity | `cpB` B(theorem) — `n = 4..60` | **theorem**, every alphabet `a > b > 0` |
| prime-length injectivity, `{1,2}` | `cpB` B2(2) — exhaustive `2^n`, `n = 3,5,7,11,13` | **computational finding** |
| prime-length injectivity, `{1,3},{2,5},{3,7}` | `cpB` B2(2b) | **computational finding** |
| prime-length injectivity in general | — | **OPEN CONJECTURE** |
| `F(fbar) = [a+b-fbar-ab/fbar]/(4(a-b))` | `cpCD` C — 35 exact points | proved |
| **deficit** `(fbar-sqrt(ab))^2/(4(a-b)fbar)` | `cpCD` C — 24 **exact** points with rational `sqrt(ab)` | **potentially original** |
| optimiser without differentiation | `cpCD` C | direct consequence |
| `F_max = (u-v)/4 = (1/4)tanh((1/4)ln(a/b))` | `cpCD` C1 — six `(a,b)` | direct consequence |
| periodic mollification preserves bounds, mass, symmetry, exactness; converges | `cpCD` C3, C3c | **valid new application** |
| monotone convergence | `cpCD` C3b | **observed for this kernel only, not claimed** |
| `psi(-d) = psi(0) - d psi'(0)` | `cpCD` D — 3 276 pairs | proved |
| polynomial square root recovers `psi` from `dA` | `cpCD` D(sign) — 1 092 words | proved |
| **two-window identifiability** | `cpCD` D1 — 1 092 words reconstructed from two **area** responses | **valid new application**; strategy classical |
| assumptions and conditioning | `cpCD` D1b, D3 | stated, no stability claimed |
| caustic-free condition `\|eps\| L M_0 < 1` | `cpI` I1 — 240 random profiles; I1b non-vacuous | direct consequence |
| homogenisation bound, constant `<= 0.454` | `cpI` I2 | classical technique, specialised |
| balanced homogenises, clumped does not | `cpI` I2b | computational finding |
| negative findings preserved | `cpI` I2c | **refuted, not resurrected** |
| midpoint vs centroid moments differ equally within a fibre | `cpI` I3 — 44 within-fibre pairs | proved |

Carried over and re-verified: all of Campaign I (69) and Campaign II (62).

## Deliberately unresolved, and recorded as such

- **Prime-length injectivity** — open conjecture; evidence is finite in both length and
  alphabet.
- **Sharpness of the composite bound for odd composite `n`** — no matching upper bound.
- **Complete classification of the exchange criterion** — the census covers
  cyclic-exchange pairs, one alphabet, `n <= 9`; non-conjugate collisions unsearched.
- **Uniqueness for continuous densities** — cited to the classical theory.
- **Conditioning of either reconstruction** — identifiability only.
- **Half-window stress in general** — proved on the palindromic subclass only.
