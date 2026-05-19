# Paper A: Explicit cube-count formula for integer Sidon sets

**Title**: An explicit cube-count formula for integer Sidon sets and a cyclic $U^3$ analysis of a classical Bloom--Golomb pair

**Author**: Lightman Chang (Independent Researcher, lightman.chang@gmail.com)

**Target venues** (priority order):
1. **Integers** (electronic journal) -- best fit, modest novelty acceptable
2. **Electronic Journal of Combinatorics Notes** -- good fit
3. **Journal of Integer Sequences** -- feasible
4. **Discrete Mathematics** (short note) -- possible

**MSC 2020**:
- Primary: 11B83 (Special sequences and polynomials) and 11B30 (Arithmetic combinatorics; higher degree uniformity)
- Secondary: 05B10 (Difference sets)

**Submission strategy**:
1. arXiv preprint first (math.CO primary + math.NT cross-list)
2. After 1-2 weeks of feedback, submit to Integers
3. If rejected: try EJC Notes, then JIS

**What user must add before submission**:
- Gilbert--Postpischil 1994 citation has been updated (Round 2 patch A-M4)
  to the verified form: Peter Gilbert and Eric Postpischil, "There are no
  new homometric Golomb ruler pairs with 12 marks or less", Experimental
  Mathematics 3 (1994), no. 2, 147--152. No further action required.
- Acknowledgements: institutional support if any
- Funding statement (if any)
- Compliance with arXiv preprint server policy on LLM-assisted writing
- Optional: cite Erickson--Jones 2024 (arXiv:2412.08997) if cyclic-$\Z_n$
  homometric context section is expanded
- Optional: cite Rosenblatt--Seymour 1982 if a paragraph on the $\Z[x]$
  factorisation theory of homometric pairs is added

**Phase 2 novelty assessment**: 55% net novelty (downgraded from 75% after
Bloom--Golomb 1977 discovery). The novel contributions are:
- Theorem 1.1 (explicit closed form $T_k = n + k\,n(n-1)$ for $k \ge 3$):
  ~70% first explicit, two-line proof from parallelogram exclusion
- Theorem 1.2 (cyclic $U^3$ analysis of the Bloom--Golomb $(3,-2)$ pair via
  doubling-relation count $M_5^{(N)}$): ~80% novel

**Phase 1c-A maturity at draft submission**: 75% (A-G1 and A-G2 closed
partially -- see below)
**Phase 1c-B packaging**: DOWNGRADE applied throughout (no
"sharpens the integer-vs-cyclic boundary" language; no Phase-2 numerical
flexing in acknowledgments; neutral framing)

**A-G1 / A-G2 closure status** (numbering matches paper.tex / paper.aux):
- A-G1 (sub-cube enumeration): Partial. Lemma 4.1 (sub-cube factoring,
  `lem:subcube-factoring`) is stated and proved -- it shows every
  non-wraparound contribution to $P_T^{(N)}$ factors through $r_{S-S}$
  via the polynomial structure of the affine constraints, isolating
  wraparound as the only source of discrepancy. Full algebraic enumeration
  of every $T \subseteq \{0,1\}^3$ contribution is left as follow-up
  (acknowledged explicitly in Remark 4.4, `Scope of \S 4.4.1`).
  The reproducibility script (Remark 4.3, `rem:reproducibility`) certifies
  the numerical identities of Theorem 1.2.
- A-G2 (integer identity for $M_5^{(\infty)}$): Remark 4.2
  (`rem:M5-integer`) records that $M_5^{(\infty)}(A) = M_5^{(\infty)}(B)
  = 158$ by direct enumeration of $S^5$, and explains why a closed-form
  polynomial identity in $\{r_{S-S}(d)\}_d$ does not follow from naive
  convolution: the rearrangement $(s_1 - s_2) + (s_1 - s_3) = s_4 - s_5$
  has $s_1$ shared between the two left-hand summands. (Round 2 patch
  A-C2 replaced the earlier incorrect explicit formula that evaluated
  to 1308 instead of 158.) Closed-form derivation in terms of $r_{S-S}$
  moments together with the shared-variable corrections is left to
  follow-up.

**Both A-G1 and A-G2 are honestly disclosed as numerical-only at their
deepest level**; the paper is explicit that the algebraic completion is
follow-up work. This is acceptable for the chosen "short note" venues
(Integers, EJC Notes) where the substance threshold is lower than for
Annals-level outlets.

**Compile output** (post Round 2 patch):
- PDF size: 339,604 bytes (~332 KB)
- Pages: 12
- Body words (extracted via pdftotext, excluding bibliography): ~5,522
  (LaTeX-source word count slightly lower; the difference is display-math
  expansion)
- Compilation: clean two-pass pdflatex (0 errors); only cosmetic float
  specifier and hyperref-Unicode warnings (do not affect output)
- amsart class, MSC2020 keywords + 11B83 / 11B30 / 05B10 classification

**Key novel contribution emphasized in title and abstract**:
"a cyclic $U^3$ analysis of a classical Bloom--Golomb pair"
(softened from "the first" to "a" in Round 2 patch A-m7, since priority
of the cyclic $U^3$ observation on this pair has not been independently
verified.)

**Citations to Bloom 1977 and Bloom--Golomb 1977**:
- Abstract: mentioned explicitly
- Introduction \S 1.2: full paragraph identifying $(A,B)$ as $(R(3,-2),
  \refl_{18}\,S(3,-2))$
- \S 4.1: rederives the identification with explicit computation
- \S 5.2: relationship-to-literature paragraph
- Bibliography: items [Bloom1977] and [BloomGolomb1977], first two entries
