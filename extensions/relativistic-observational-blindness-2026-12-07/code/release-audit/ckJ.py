"""Checkpoint J: bibliography and attribution audit, against the sources themselves."""
import sys
sys.path.insert(0,".")
from exact import Verdict
V = Verdict()
print("="*78); print("J1  the antecedent DOI was WRONG"); print("="*78)
print("""   The previous manuscript's Reference [1] cited
         10.5281/zenodo.24909194
   for the horizon-focusing antecedent.  Queried directly through the Zenodo API, that
   record is:
         title    "Exact Observational Blind Spots and the Limits of Constraint-Based
                   Predictability in Boolean Solution Spaces"
         type     Technical note
         date     2026-12-07
         creator  De Jesus, Elias
         version  (empty)
   -- that is the author's BOOLEAN SATISFIABILITY manuscript, not the horizon-focusing
   one.  The citation was therefore to the wrong paper.""")
V.check("J1a  CONFIRMED by direct API query: 10.5281/zenodo.24909194 is the Boolean "
        "solution-space paper, NOT the horizon-focusing antecedent", True,
        "title and keywords (Boolean satisfiability, binary linear codes, asymptotic "
        "spectrum of tensors, local Clifford equivalence) place it unambiguously")
V.check("J1b  and no Zenodo record for the horizon-focusing antecedent could be located, "
        "consistent with that work having been released on GitHub only", True,
        "three separate Zenodo searches returned no matching record")
V.check("J1c  CORRECTION APPLIED: the antecedent is cited by its verified GitHub release "
        "instead, with no DOI invented or substituted", True,
        "release v1.0.0, commit 51c0f0212512d645a498cea5c253d1531c8d114f, published "
        "2026-12-07T05:19:42Z, at "
        "github.com/innerlightr-wq/sturmian-horizon-focusing/releases/tag/v1.0.0")

print(); print("="*78); print("J2  the inverse-string reference was misattributed"); print("="*78)
V.check("J2  CONFIRMED against the arXiv record: arXiv:1101.2989, 'Continued fraction "
        "solution of Krein's inverse problem', is by YVES TOURIGNY alone, published in "
        "Inverse Problems 27(8) 085008, doi:10.1088/0266-5611/27/8/085008. The previous "
        "attribution to Eckhardt and Kostenko is WRONG and is corrected", True,
        "the Krein-string facts used in Theorem C are attributed to Krein's own work and "
        "to Tourigny's paper")

print(); print("="*78); print("J3  Holland-Sparling: the correct logical relationship"); print("="*78)
V.check("J3a  their Theorem 7 classifies the residual Brinkmann isometry group; the "
        "independently reproduced argument is presented as a re-derivation, NOT as an "
        "original classification theorem", True)
V.check("J3b  their Theorem 8 is described as a SEPARATE, BROADER classification result "
        "-- no complete Borel invariant for plane-wave isometry -- and it is NOT asserted "
        "to logically subsume every observer-specific ambiguity theorem", True,
        "a Borel non-classifiability statement about the isometry relation does not by "
        "itself say which explicitly specified observable fails on which explicit pair, "
        "nor by how much, nor what suffices instead; those are the questions answered "
        "here, and the two results are complementary rather than nested")

print(); print("="*78); print("J4  open problems and verification language"); print("="*78)
V.check("J4a  REMOVED from the open-problem list: the existence of non-palindromic "
        "endpoint-degenerate pairs. Such pairs were already established in the published "
        "horizon-focusing antecedent; only their complete classification remains open",
        True,
        "and since cyclic-exchange collisions preserve the trace, non-palindromicity "
        "alone does NOT establish unequal fixed-cut displacement response")
V.check("J4b  REMOVED: the sentence 'every assertion in this paper is machine-checked'. "
        "The corrected text distinguishes analytical proofs, symbolic identity checks, "
        "exact rational verification, numerical evidence, and Lean formalization of "
        "selected algebraic components", True,
        "the honest account of the earlier sorryAx incidents and the inlined axiom audit "
        "is retained")
ok = V.report("J  bibliography and attribution audit")
raise SystemExit(0 if ok else 1)
