# Bounded recommendation

## What this pass produced

A 25-page manuscript (from 14), 163 computational assertions in 12 scripts (from 84 in 6),
36 Lean theorems with 0 `sorryAx` (from 16), and the deliverables listed in
`REVISION_REPORT.md`. Two substantive corrections, one closed gap, and four new
sections/propositions.

## My recommendation: this is ready to circulate for comment, not to deposit

**Reasons to be comfortable with it.** The unconditional core is now clearly separated from
the conditional part by an explicit dependency map, and the conditional part is one
implication of one theorem. The physical model is no longer only a sector model: the two
gates are named and the correspondence is proved, which was the largest gap. The operational
meaning of history recovery is stated as a protocol with its circularity resolved and its
cost quantified, and the three claims it would be easy to overstate — nondisturbing
monitoring, device independence, mixed states — are each explicitly disclaimed. Attribution
is at theorem level, and the one place transcendence is used is isolated together with a
statement of why no measurement inherits it.

**Reasons not to deposit yet.**

1. **The factor-2 error found this pass was in a published-looking constant and in the
   unsafe direction.** It survived the previous campaign's own audit. That is evidence about
   the error rate in the analytic estimates specifically — the parts that are neither exact
   arithmetic nor Lean-checked. The remaining un-Lean'd analytic steps are
   `||dW_k/dx|| <= 11`, `|dchi| <= 4|dV_1|`, the product-rule bound `11N`, and the Hoeffding
   assembly. I re-derived all of them this pass and they are correct, but one independent
   reader on those four lines would be worth more than another computational pass.

2. **Claim 20 is verified, not proved.** "Every internal local pulse is visible to O4" is
   exhaustive only to core length 12. It is stated with that qualification, so nothing is
   overclaimed, but a general proof is plausibly within reach (it should follow from the
   degree law plus the leading-coefficient formula) and would remove the asymmetry with the
   exact statement of item (i) beside it.

3. **(H-RSF) and (H-SCI) remain open**, and `eq:fibre` is the result most likely to be the
   reason someone reads the paper. The brief is explicit that resolving them is not required,
   and the manuscript labels them correctly — but a reader who wants "the classification"
   will find a conditional theorem.

## What I would do next, in order

1. Have the four analytic estimate lines in `prop:gate` and `prop:shots` read by someone
   else, or formalize the product-rule bound.
2. Attempt the general proof of internal-pulse visibility (claim 20).
3. Only then consider a deposit, and decide separately whether the conditional fibre theorem
   belongs in the abstract.

## Actions deliberately NOT taken

No push, no merge, no tag, no GitHub release, no Zenodo record, no change to any external
metadata, no webhook change. No DOI is invented or cited for this work. The five prior
campaigns, their manifests, the OU workspaces and both repositories are untouched; the OU
manuscript and its remaining revision work were not opened for editing in this pass.
`inputs/INITIAL_STATE.txt` records the pre-pass state of all of them.

## Licensing

Software MIT. Manuscript, documentation, figures and author-owned research data: CC BY 4.0.
