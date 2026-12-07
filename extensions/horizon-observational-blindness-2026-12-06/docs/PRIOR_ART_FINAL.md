# Final prior-art audit

Bounded and focused, as the brief requires. **No exhaustive general survey was
attempted.**

## Sources read in this campaign

| source | level | what it establishes | bearing |
|---|---|---|---|
| Y. Tourigny, *Continued fraction solution of Krein's inverse problem*, **Inverse Problems 27** (2011) 085008, `doi:10.1088/0266-5611/27/8/085008`, arXiv:1101.2989 | abstract | **Stieltjes' continued fraction solves the inverse problem in the purely discrete (point-mass) case**; the paper adapts it beyond that | **Our reconstruction (Thm 7.1) IS this machinery.** No originality claimed. |
| H. P. W. Gottlieb, *Isospectral strings*, **Inverse Problems 18** (2002) 971–978, `doi:10.1088/0266-5611/18/4/302` | abstract | transformations giving new density functions **isospectral** to a given string, **Dirichlet** case, **continuous densities**, group-theoretic framework | Adjacent but distinct: constructs isospectral *families* for the **spectrum** under **Dirichlet** data; does **not** treat the mixed Dirichlet–Neumann endpoint function, point masses, or **bounds on moment differences**. |
| W. Rundell, P. E. Sacks, *An inverse eigenvalue problem for a vibrating string with two Dirichlet spectra*, **SIAM J. Appl. Math. 73** (2013) 1020–1037, `doi:10.1137/120896426` | abstract + summary | the Dirichlet spectrum alone is insufficient; they **add known mass-densities and re-measure** the Dirichlet spectrum, and show how to choose the added masses to reconstruct the original density | **The strategy behind our two-window recovery is theirs.** We modify the system (extend the window by a stress-free interval) and re-measure. **No originality claimed for the strategy.** |
| T. Jacobson, *Thermodynamics of spacetime*, **Phys. Rev. Lett. 75** (1995) 1260 | abstract | the local Rindler / Clausius derivation of the Einstein equation | the bridge we **assume** |
| trace-map / layered-media literature | search-level | cyclic exchange preserves the **monodromy trace**; reversal reciprocity | **the closest prior art**; see below |

## The four priority questions

**1. Has the exact sharp midpoint-second-moment ambiguity been derived previously for
binary point-mass strings?** **Not located in the literature reviewed.** Gottlieb
constructs isospectral partners but does not bound how much they can differ in any
moment; the inverse-spectral literature addresses uniqueness, not sharp ambiguity
constants.

**2. Has the corresponding bounded-density, fixed-mass ambiguity theorem appeared?**
**Not located in the literature reviewed.** The bathtub principle and rearrangement are
classical, and sharp moment bounds for strings exist in the spectral setting, but the
combination with an exact boundary-value collision was not found.

**3. Has the palindromic-block exchange family been formulated in this boundary-value
setting?** **Not located in the literature reviewed.** Cyclic-exchange invariance of
the **trace** is classical; the `D(N)` lemma and the palindromic-block-word condition
for the **boundary value** were not found.

**4. Has the composite-length positive-ambiguity result been established for an
equivalent discrete-string model?** **Not located in the literature reviewed.**

## The separation that must stay in the manuscript

> Cyclic exchange of blocks preserves the **monodromy trace**, hence the Floquet
> discriminant. The observer here reads the endpoint boundary value `(M_f)_22`, the
> solution of a mixed Dirichlet–Neumann boundary-value problem, and cyclic exchange does
> **not** preserve it: only **20 of 3 487** binary conjugate pairs to `n = 9` are
> degenerate for it. **Within the cyclic-exchange family, our criterion is a strictly
> stronger requirement than equality of the discriminant.**

The manuscript states this twice (introduction and prior-art section) and deliberately
does **not** claim that endpoint equivalence refines spectral equivalence as relations
on arbitrary profiles — that comparison is not made.

## Limitations of this audit

Targeted English-language queries plus abstract-level reads of four papers. **No
full-text reading, no monograph consultation, no citation-graph traversal, no systematic
database querying.** The phrase used throughout the manuscript is **"not located in the
literature reviewed"**, never "original".

**A reviewer with access to the inverse-spectral monograph literature could plausibly
locate a closer antecedent, particularly for the discrete case.** That residual risk is
carried into `RELEASE_DECISION.md` and is the reason the recommendation is conditional.

## Strongest defensible contribution

The **combination**, as a sharp specialisation to horizon endpoint observation:

1. the exchange criterion as a **boundary-value** condition, and the palindromic-block
   family it generates;
2. **sharp** ambiguity moduli with matching extremisers, discrete and continuous;
3. the **composite-length** construction and the resulting prime/composite dichotomy;
4. the **geometric-mean deficit** identity;
5. the **non-compositionality** obstruction.

Not the transfer-matrix identities, not inverse-string uniqueness, not the bathtub
principle, not the re-measurement strategy.
