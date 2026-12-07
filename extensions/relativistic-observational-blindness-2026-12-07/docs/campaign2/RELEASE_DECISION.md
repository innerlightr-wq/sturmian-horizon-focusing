# Release Decision

**Nothing has been pushed, tagged, merged, released or deposited.** This document is a
recommendation for the author's decision.

## Recommendation: a separately versioned extension, not a standalone repository

The work should go into the existing repository

```
https://github.com/innerlightr-wq/sturmian-horizon-focusing
```

as a new extension directory alongside the published `v1.0.0` material, for four reasons:

1. **It is mathematically continuous with the antecedent.** Theorem C transfers the
   antecedent's sharp moduli; Checkpoint H *reproduces* the antecedent's exact optical
   identity `2J₂ − J₁² = −2∫uM²du` from an independent derivation. Splitting the two
   apart would hide that cross-check.
2. **The antecedent is the cited mathematical foundation** of the new manuscript. A reader
   following the DOI should land in the same repository.
3. **A standalone repository would duplicate** `tensors.py`, `exact.py`, the Lean
   `M2` algebra and the reproducibility harness.
4. **Version continuity** makes the provenance of the corrected attribution (see below)
   auditable.

Suggested layout:

```
extensions/relativistic-observational-blindness-2026-12-07/
├── manuscript/      main.tex, main.pdf
├── code/            9 checkpoint scripts + run_all.py + tensors.py + exact.py
├── docs/            17 deliverables + REPRODUCIBILITY.md
├── lean/            BoundaryBlindness.lean  (13 theorems, axiom audit inlined)
├── out/             per-script logs, SUITE.log, lean.log
└── MANIFEST.sha256
```

Preserve `extensions/horizon-observational-blindness-2026-12-06/` unchanged, and leave the
remote branch `feature/balance-contrast-bound` untouched and unmerged.

## Suggested version: `v1.1.0`

A **minor** bump, not major: the published `v1.0.0` results are unchanged and nothing is
retracted. The new material is additive.

Proposed title:

> **v1.1.0 — Sharp Boundary Observational Ambiguity in Exact Relativistic Plane Waves**

## What the release must carry prominently

**The attribution correction.** An earlier draft of this campaign presented the residual
Brinkmann isometry group as derived rather than cited. It is **Holland–Sparling,
arXiv:2405.12748, Theorem 7**, and the same paper's **Theorem 8** (with
Panagiotopoulos–Sparling–Christodoulou, PRL **131**, 171402) proves a *stronger*
non-classifiability result than anything here. Both must appear in the manuscript
introduction, not only in the bibliography. Likewise Steps 1–3 of Theorem C are classical
**Krein-string** theory.

If this is not carried prominently, the release should not go out.

## Licensing

Unchanged from the published release: **software MIT**; **manuscript, documentation,
figures and author-owned research data CC BY 4.0**.

## Zenodo

**Do not create a deposit and do not activate any integration.** The repository has no
webhook and must keep none. The author uploads manually.

When the author does deposit, the metadata should record:
- resource type **Preprint** (the antecedent's record used "Technical note", which is one
  of the four outstanding metadata discrepancies on `10.5281/zenodo.24909194`);
- a `isNewVersionOf` / `isSupplementTo` related identifier pointing at
  `10.5281/zenodo.24909194`;
- license CC BY 4.0 for the manuscript.

A draft description is in `docs/ZENODO_METADATA.md`.

## Pre-release checklist

- [x] 102/102 assertions pass
- [x] two runs byte-identical (8/8 logs)
- [x] clean-extraction test from two working directories
- [x] 13 Lean theorems, 0 `sorry`, **no `sorryAx`** (audit inlined)
- [x] SHA-256 manifest verifies with no volatile entries
- [x] attribution correction recorded in `PRIOR_ART_FINAL.md`, `NONISOMETRY_AUDIT.md`,
      `FAILED_HYPOTHESES.md`
- [ ] **author approval** — required before any push, tag, merge, release or deposit
- [ ] manuscript read by the author
- [ ] AI-assistance disclosure reviewed by the author

## Readiness for independent review

The mathematics is ready. Specifically: Theorem F is the strongest candidate for a new
result; Theorems C and D are defensible as new specialisations of classical theory;
Theorems B and G are explicitly corollaries of established work.

Two caveats a referee will raise, and which the manuscript should pre-empt rather than
wait for:

1. **Theorem C's Steps 1–3** are classical Krein-string facts. The manuscript must present
   them as such and make clear that Step 4 is the contribution.
2. **Theorem D's conditioning.** Exact identifiability with a factor-1300 stencil
   sensitivity is a real limitation, and the manuscript states it in the theorem's own
   section rather than in a footnote.
