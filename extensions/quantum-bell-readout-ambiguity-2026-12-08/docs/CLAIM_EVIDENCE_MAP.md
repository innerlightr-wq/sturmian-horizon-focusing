# Claim–evidence map

> **BASELINE DOCUMENT, 8 December 2026 (pre-integration).** Figures below describe the
> 14-page / 84-assertion / 16-theorem baseline. The integration pass supersedes them:
> see `REVISION_REPORT.md`, `CLAIM_EVIDENCE_ATTRIBUTION.md` and `RECOMMENDATION.md`.
> The calibration constant `176` quoted below **STANDS**: an intermediate revision of this
> project changed it to `352`, and that change is **withdrawn** (`CORRECTION_LEDGER.md`,
> entries E1 and F1). What was wrong was one inequality inside the derivation, not the
> constant.

Each principal manuscript statement, with its **assumptions**, **proof or conditional
dependency**, **computational evidence**, **attribution** and **formal-verification
coverage**.

Statuses: **P** proved here · **P(ext)** proved given a quoted external theorem ·
**C** conditional on a stated hypothesis · **V** exhaustive/sampled computation, no proof ·
**N** numerical corroboration of an exact statement proved elsewhere.

| # | manuscript statement | assumptions | status | evidence | attribution | Lean |
|---|---|---|---|---|---|---|
| 1 | Lemma 1.2 formal unitarity `M_w(1/T)^T M_w(T) = I` | none | **P** | 3.0b, 6.0.3 | ours (elementary) | — |
| 2 | Prop. 1.5 `S_w = 2 sqrt(1+p^2(1-chi^2))` | pure state | **P(ext)** | 3.0 (concurrence route, 40 digits) | **Horodecki 1995** | — |
| 3 | `S_* = 2 sqrt(1+p^2) <= 2 sqrt 2`, equality iff `p=1` | `0<=p<=1` | **P** | 8.3.1 | classical (Tsirelson) | — |
| 4 | Lemma 2.1 `W_j(z^2) = z^{m_j} E_{P}(z)^{m_j}` | none | **P** | 8.1.1, 8.1.2 | correspondence to **Haah 2019** | — |
| 5 | Thm 3.1 `sum_e c_e = -1`, odd moments vanish | none | **P** | 6.0.2, 2.3.4 | ours | `no_sign_flip` |
| 6 | **Thm 3.1 `sum_e e^2 c_e = -49 n_0^2`** | none | **P** | Campaign II B1; reused 4.2 | **candidate contribution** | `continuation_separates` |
| 7 | Rem. 3.2 `n_1` absent because unitarity discards component 2 | none | **P** | Campaign II B1.4 | ours | — |
| 8 | Def. 4.1 the two forms of `G` agree | Lagrange identity | **P** | 2.0.1 | classical identity | `lagrange_two`, `lagrange_three` (instances) |
| 9 | **Thm 4.2 `sum_e e^4 c_e = -2401 n^4 - 71148 G(w)`** | none | **P** | 2.1.1–2.1.3, 2.2.1 (exh. `\|w\|<=11`), 2.2.2 (path sum), 2.2.3 (6 rate pairs) | **candidate contribution** | partial: the coefficient algebra only |
| 10 | Thm 4.2 the `alpha_1, alpha_2, alpha_3` coefficients | none | **P** | 2.3.1, 2.3.2, 2.3.3 | ours | — |
| 11 | Thm 4.2 `O(x^6)` remainder from self-reciprocity | none | **P** | 2.3.4 | ours | — |
| 12 | Rem. 4.3 Taylor vs Laurent statements kept apart | integer exponents for the latter | **P** | 2.2.3 note | ours | — |
| 13 | Prop. 4.4 `G` invariant under leading/trailing `1`-runs and reversal | none | **P** | 2.4.1–2.4.4 | ours | `G_shift_two`, `G_reflect_two` (instances) |
| 14 | Prop. 4.5 `G` not a function of the counts | none | **V** | 2.4.5 | ours | — |
| 15 | Prop. 4.5 `0000110`/`0001010` share `(n_0,n_1,G)`, differ in `chi` | none | **V** | 2.4.6, 2.4.7 | ours | — |
| 16 | `G >= 0`, `= 0` iff all `ell_j` equal | none | **P** | 2.0.2 | classical (Cauchy–Schwarz) | `G_nonneg_two/three`, `G_zero_iff_two` |
| 17 | Cor. 5.1 `Delta''(0) = -392 p^2 n_0^2` | none | **P** | 3.1 (num.), 3.3 (symbolic) | application | `second_order_combination` |
| 18 | Cor. 5.1 `Delta^{(4)}(0) = 32p^2a^4n^4 + 96p^2a^2b^2G` | none | **P** | 3.2 (num.), 3.3 (symbolic) | application | `fourth_order_combination` |
| 19 | Cor. 5.1 `d^2 Delta/ds^2 = -(98/25) p^2 n_0^2` | `x = s/10` | **P** | 3.4 | application | — |
| 20 | Rem. 5.2 unsquared deficit coefficient is `-98 p^2 n_0^2` | none | **P** | 3.5 | ours | — |
| 21 | eq. (23) `G` from `Delta^{(4)}(0)` | `p`, calibration, `n_0` known | **P** | 3.2 | ours | — |
| 22 | Scope 5.3 identifiability is not estimation | — | scope | 3.6 | — | — |
| 23 | Lemma 6.1 `chi_{u1} = chi_u` and `V_{1,u1} = V_{1,u}` | none | **P** | 4.1, 6A.1 | ours | — |
| 24 | **Thm 6.2 decoder: `S_{u1}=S_u`, `S_{u0}!=S_u`** | `0<p<=1`, `t` transcendental | **P(ext)** | 4.1–4.5 (exh. `\|w\|<=11`, 40 digits) | **candidate contribution** | `continuation_separates`, `no_sign_flip`, `radicand_strict_anti` |
| 25 | Cor. 6.3 extends to `p=1`, fails at `p=0` | — | **P** | 4.6, 4.7 | ours | — |
| 26 | Scope 6.4 the ensemble protocol | — | scope | — | — | — |
| 27 | Prop. 7.2 `delta_N > 0`, non-increasing | finite horizon | **P** | 4.8, 4.9 (exh. `N<=13`) | ours | `margin_pos`, `margin_antitone` |
| 28 | **Thm 7.4 `eta < delta_N/4` suffices** | exact gate model | **P** | 4.10 (adversarial signs) | classical thresholding | **`threshold_decoding`** |
| 29 | Prop. 7.5 `eps < delta_N/(176 p^2 N)` | — | **P** | 7.6 | application | — |
| 30 | **Thm 7.6 `S_n`, the difference formula, (i)(ii)(iii)** | `pi` irrational; Weyl density | **P(ext)** | 5.1.1, 5.1.2, 5.2.1–5.2.3 | **candidate contribution** | — |
| 31 | **Thm 7.7 `D = sqrt(p(2-p)) \|sin(theta_0/2)\|`, const. in `n`** | none | **P** | 5.3.1, 5.3.2 (4 values of `p`, 50 digits) | **candidate contribution** | — |
| 32 | Cor. 7.8 small score change with fixed state change | — | **P** | 5.3.2 + 5.2.2 | ours | — |
| 33 | Rem. 7.9 compatibility with exact decoding | — | **P** | 5.3.3 | ours | — |
| 34 | Prop. 7.10(a) faithfulness not open in the angles | `s` odd | **P** | 5.4.1, 5.4.2 | ours | — |
| 35 | Prop. 7.10(b) finite-set faithfulness stable | finite word set | **P** | 5.4.3, 5.4.4 | classical (continuity) | — |
| 36 | Lemma 8.1 `M_{rev(w)} = M_w^T`, `chi_{rev(c)} = chi_c` | core domain | **P** | Campaign II C5.1–C5.3; 6D.2 | ours | — |
| 37 | Thm 8.2 terminal invariances; `(n_0, m, r, G)` determined | nonempty core for `r` | **P** | Campaign II C2, C3; 2.4 | ours | — |
| 38 | Scope 8.3 corrected wording | — | scope | — | — | — |
| 39 | (H-RSF) conventions: field, associate, multiplicity, empty core | — | **P**/**V** | 6B.1–6B.5 (`\|core\|<=11`) | ours | — |
| 40 | Rem. 8.6 (H-SCI) false on unrestricted words | none | **P** | 6A.1, 6A.2 | ours | — |
| 41 | (H-SCI) on stripped cores | — | **V** | 6A.3 (`\|core\|<=16`) | candidate contribution | — |
| 42 | Prop. 8.7 counting conventions (N1)–(N5); counts 4/2 and 2/1 | (H-RSF) | **P** given (H-RSF) | 6C.1, 6C.2 | **Beinert–Plonka Prop. 2.1** for the quotient; Fejér–Riesz for the count | — |
| 43 | **Thm 8.8 `S_w=S_v <=> core up to reversal`** | (H-RSF non-pal.), (H-SCI) | **C** (`<=` is **P**) | Campaign II C6; 6E.2 | candidate contribution | — |
| 44 | **Prop. 8.9 palindromic half of (H-RSF) is a theorem** | core domain | **P** | 6E.1 (`\|core\|<=12`) | **candidate contribution (new here)** | — |
| 45 | Conj. 8.10 all-length classification | — | conjecture | Campaign II census | candidate contribution | — |
| 46 | Rem. 8.11 realizers vs spectral factors | — | **P** | 6D.1 | ours | — |
| 47 | Rem. 8.12 what `Q` buys: `2^25` complex vs 4 rational | — | **V** | 8.2.2, 8.2.3 | **Beinert–Plonka Cor. 3.5** quoted; the contrast is ours | — |
| 48 | Scope 9.1 physical reach | — | scope | — | — | — |
| 49 | Scope 9.2 calculated / formal / estimated | — | scope | — | — | — |

## Conditional dependencies, in one place

Exactly **one** manuscript statement is conditional: **#43**, the forward implication of the
terminal classification, which needs the non-palindromic half of (H-RSF) *and* (H-SCI).
Everything else — #1–#42 and #44–#47 — is unconditional or explicitly labelled as
computational evidence. In particular the moment identities (#6, #9), the decoder (#24), the
guarantee (#28) and the instability (#30, #31) do **not** depend on either hypothesis.

## Formal-verification coverage

16 Lean theorems, no imports, 0 errors, 0 `sorryAx`, each depending only on
`[propext, Quot.sound]` (one also on `Classical.choice`). Coverage is **partial by design**:
the threshold guarantee (#28) is formalised in full; the `G` identities and invariances are
formalised as **explicit instances** for two and three exchange pulses, labelled as such and
**not** presented as the general-`n` theorem; the coefficient algebra of #17/#18 is
formalised with denominators cleared. Not formalised, and therefore established only in the
written proof: the fourth-moment identity itself, the path-sum derivation, evenness of
`chi(e^{ix})`, all transcendence inputs, the irrationality of `pi` and Weyl density,
Fejér–Riesz, (H-RSF), (H-SCI), and every statement about quantum states or measurement. The
Lean file's header lists this explicitly.
