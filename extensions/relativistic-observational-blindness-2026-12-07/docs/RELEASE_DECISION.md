# Release Decision

**Nothing has been pushed, merged, tagged, released or deposited.** This is a
recommendation for the author's decision.

## Recommendation: **PROCEED**

Three rounds of correction are complete. The round-3 gate was the residual statement error
in Theorem 8.6(i) — which contradicted the manuscript's own Theorem 12.2 — now corrected,
together with the smooth optical-compensation corollary that closes a previously open
question. The round-2 corrections were:

1. **§11.2** — the non-sequitur is retracted and replaced by the **optical compensation
   theorem**, with coefficients `5909/70`, `36217/420`, difference `−109/60`, all exact
   over ℚ.
2. **§12** — `O₂ ≡ O₄` replaces the false completeness claim, `O₃ ≤ O₄` is removed, and
   `O₁₀` is introduced as the genuine two-spectra observer.

The rigidity theorem is strengthened (support restriction removed; exact deficit identity;
Poincaré bound), the nonconstant-existence argument is now a proof, and all memory,
scattering, derivative-count, admissible-class and bibliographic corrections are applied.

**No proof blocker remains.** The outstanding items are secondary and are stated as open:
the smooth extension of optical compensation, the optimality of the Poincaré constant,
extension of rigidity past the endpoint jet, and stable recovery in Theorem 10.1. Per the
brief, publication is not delayed for these.

## Candidate release

**Repository:** `https://github.com/innerlightr-wq/sturmian-horizon-focusing`
**Version:** `v1.1.0` — a **minor** bump: `v1.0.0` and the published horizon manuscript
are unchanged and nothing in them is retracted.
**Title:** *v1.1.0 — Sharp Boundary Observational Ambiguity in Exact Relativistic Plane
Waves*

Form: a **separately versioned extension**, as

```
extensions/relativistic-observational-blindness-2026-12-07/
```

preserving `extensions/horizon-observational-blindness-2026-12-06/` unchanged and leaving
the remote branch `feature/balance-contrast-bound` untouched and unmerged.

**The new manuscript receives its own distinct Zenodo record and DOI** — it is a different
paper from the antecedent, not a new version of it.

## Archival package

```
~/Downloads/relativistic-observational-blindness-v1.1.0/
```

containing the manuscript PDF and LaTeX source, the reproducibility archive, exact
certificates, verification scripts, the Lean formalizations, `SHA256SUMS.txt`,
`RELEASE_NOTES.md`, `REPRODUCIBILITY.md`, `ZENODO_METADATA.md` and
`ZENODO_DESCRIPTION.txt`.

## Licensing

Unchanged and consistent with the repository: **software MIT**; **manuscript,
documentation, figures and author-owned research data CC BY 4.0**.

## Webhook

Checked **read-only** via the GitHub API: the repository has **no webhooks**. It was not
changed, and must not be. The author deposits to Zenodo manually.

## What the release must carry prominently

1. The **attribution** to Holland–Sparling (Thm 7 for the residual group; Thm 8 as a
   separate, broader classification result), and to classical Krein-string theory for
   Steps 1–3 of the fibre theorem.
2. The **DOI correction**: `10.5281/zenodo.24909194` belongs to the author's Boolean
   solution-space paper, and the earlier citation of it for the horizon antecedent is
   withdrawn.
3. The **Tourigny** attribution for arXiv:1101.2989.
4. The **four retractions** — the optical-split conclusion, the `O₄` completeness claim,
   the `O₃ ≤ O₄` implication, and the singleton-fibre assertion in Theorem 8.6(i) — all
   stated in the manuscript body, not only in a changelog.

If these are not carried prominently, the release should not go out.

## Pre-release checklist

- [x] 73/73 new assertions; 269/269 across all three campaigns
- [x] two runs byte-identical (5/5 logs)
- [x] clean-extraction test from two working directories
- [x] 15 Lean theorems, 0 `sorry`, **no `sorryAx`** (audit inlined)
- [x] manuscript compiles clean, 27 pages, no undefined references or citations
- [x] corrected content ink-checked in the PDF
- [x] both earlier campaigns preserved, manifests verify
- [x] published `v1.0.0` repository clean and untouched
- [x] webhook status confirmed unchanged (none)
- [ ] **author approval** — required before any push, merge, tag, release or deposit
- [ ] manuscript read by the author
- [ ] AI-assistance disclosure reviewed by the author
