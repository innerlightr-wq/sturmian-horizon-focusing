# Release decision

> **BASELINE DOCUMENT, 8 December 2026 (pre-integration).** Figures below describe the
> 14-page / 84-assertion / 16-theorem baseline. The integration pass supersedes them:
> see `REVISION_REPORT.md`, `CLAIM_EVIDENCE_ATTRIBUTION.md` and `RECOMMENDATION.md`.
> The calibration constant `176` quoted below **STANDS**: an intermediate revision of this
> project changed it to `352`, and that change is **withdrawn** (`CORRECTION_LEDGER.md`,
> entries E1 and F1). What was wrong was one inequality inside the derivation, not the
> constant.

## Verdict: **PROCEED** with the unconditional limits paper, subject to author approval

A retained classification conjecture is compatible with proceeding, and the conditions for
that are met: the abstract and conclusions state its status accurately, and the established
results stand independently of it.

Nothing has been pushed, merged, tagged, published or deposited, and no external metadata was
modified during this campaign.

## Why PROCEED rather than HOLD

Every principal result in the paper is unconditional:

| result | status |
|---|---|
| second-order count identity | proved |
| fourth-order ordering statistic `G` | **proved** (three independent routes) |
| `Delta''` and `Delta^{(4)}` coefficients | proved |
| prefix-history decoder `S_{u1}=S_u`, `S_{u0}!=S_u` | **proved** |
| finite-horizon guarantee `eta < delta_N/4` | proved; formalised in Lean |
| gate-calibration tolerance | proved |
| `delta_N -> 0` and the fixed state distance | **proved** |
| terminal invariances (leading/trailing local runs, reversal) | proved |
| palindromic half of (H-RSF) | **proved here** |

Exactly **one** statement is conditional — the forward implication of the terminal fibre
classification — and it is labelled as such in the abstract, in the theorem statement, in
`CLASSIFICATION_STATUS.md` and in the claim-evidence map. The paper is organized so that
Sections 3–7 do not reference it.

## Required editorial conditions, all already applied

1. **The `5.734e-09` figure does not appear in the manuscript**, abstract, conclusions or any
   metadata draft. Its calculation and correction live in `CORRECTION_LEDGER.md` and
   `PRECISION_AUDIT.md`.
2. **Corrected phrasing throughout**: "leading and trailing runs of local pulses" rather than
   "the 1-blocks are invisible"; "invariant under reversal of the pulse order" rather than
   "the direction of time is lost"; and an explicit note that reversing the order of unchanged
   pulses differs from undoing the evolution with inverse gates, since
   `M_{rev(w)} = M_w^T`, not `M_w^{-1}`.
3. **"`V_1` is injective" never appears unqualified**: the domain (stripped cores) and the
   proof status (finite computational evidence, verified to length 16) are stated wherever it
   is used, together with the counterexample on unrestricted words.
4. **Attribution up front.** Haah's Theorem 2 is identified as supplying the full-matrix
   uniqueness and leading-coefficient recovery that the decoder uses; Beinert–Plonka supply
   the trivial-ambiguity classification and the complex count; Horodecki supplies the score
   formula. "Not located in the literature reviewed" is never used as evidence of originality.
5. **Scope statements present** for: a computed score versus a measured Bell value; the
   ensemble observation protocol; identifiability versus estimation; the four meanings of
   `delta_N`; physical reach; and which quantities are calculated, formal, or would need an
   estimation protocol.

## Verification performed

| item | result |
|---|---|
| assertions | **84/84 pass**, 6 scripts, strict runner (per-script and total counts enforced) |
| determinism | two full passes, byte-identical logs (`out/determinism.txt`) |
| independent routes | fourth moment by exact Laurent moment, path sum, and closed form; score by `chi` and by concurrence |
| Lean | **16 theorems, 0 errors, 0 `sorryAx`**, core only, axiom audit inlined, scope limits stated in the header |
| manuscript | 14 pages, 0 undefined references, 0 missing citations, no overfull box above 20pt, PDF text checked for silent content loss |
| manifest | generated **after** the final build; verifies |
| clean extraction | suite runs from `code/`, from an unrelated working directory, and from a fresh archive extraction |
| external repos | `~/GitHub/sturmian-horizon-focusing` unchanged: `main=ee338b2`, tags `v1.1.0`/`v1.0.0`, 0 uncommitted |
| earlier campaigns | Campaign I and II manifests verify with 0 mismatches; neither modified |

## What is NOT recommended

- Not a standalone publication on quantum foundations. The honest framing is a **limits**
  paper about an exactly solvable model.
- Not any claim that the model bears on Bell-locality, superluminal signalling, quantum
  gravity or the measurement problem, nor that exact injectivity implies unlimited
  information recovery from one quantum system.
- Not an experimental proposal: no measurement model is supplied anywhere.

## Open items, carried forward and unactioned

- Three Zenodo metadata observations on `10.5281/zenodo.24950033` and four on
  `10.5281/zenodo.24909194`, both awaiting the author's decision.
- Wiring the SAT concept DOI `10.5281/zenodo.24909193` into the SAT repo would need a
  `v0.4.2`; outside this campaign.
- The stale manifest in the earlier release-audit workspace is documented read-only in
  `inputs/INPUT_STATE.txt` and deliberately **not** rewritten. The published release carries
  the newer files and is correct.

## Suggested next mathematical steps

1. The non-palindromic half of (H-RSF) — now the only open half.
2. (H-SCI) on stripped cores; the natural `V_1`-only decoder is blocked because peeling a
   core's last letter needs `V_2`.
3. The sixth-order statistic, and whether the even-moment tower separates cores up to reversal
   unconditionally.
4. An asymptotic rate for `delta_N`, which the all-exchange family suggests is Diophantine in
   the continued fraction of `pi/theta_0`.
