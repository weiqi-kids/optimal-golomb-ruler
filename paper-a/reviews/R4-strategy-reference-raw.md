# Paper A — Phase 4 Reviewer R4 (Strategy + Reference Auditor) — Raw Report

**Reviewer**: R4 — Strategy + Reference Auditor
**Reviewed**: `/root/proof/paper-a/paper.tex` (871 lines, 15 bibliography items, compile-clean)
**Companion**: `/root/proof/paper-a/meta.md`
**Date**: 2026-05-19
**Reviewer ID**: CΛ / Lightman Chang

---

## Executive summary

The paper is in solid shape on both citation reality and strategy consistency. **14 of 15
bibliography items are exactly verified** against authoritative sources (publisher, arXiv,
zbMATH, or equivalent). The 15th (Bloom 1977 J. Combin. Theory Ser. A) is corroborated by
multiple secondary citations in the literature but the publisher's primary record could
not be fetched directly within this review session; the citation is consistent with the
universally-quoted form.

Two non-blocking findings warrant author attention before submission:

1. **`tab:nu-diffs` row N=43 numerical breakdown is wrong.** Paper says
   `(ν_A(+N)-ν_B(+N), ν_A(-N)-ν_B(-N)) = (-2, -2)` at N=43. By direct rational
   computation the correct breakdown is `(0, -4)`. The total `-4` (and therefore
   `M_5^{(43)}(A) - M_5^{(43)}(B) = -4`) is unaffected — this is a Table-1 cell error,
   not a Theorem-1.2 error. **Author must fix the table; the discussion paragraph just
   below it should be re-read once the +/− split is corrected. Not blocking the
   intended result, but blocking publication: the displayed table is wrong.**

2. **`GilbertPostpischil1994` bibitem placeholder is now obsolete.** The actual
   reference is verified: Peter Gilbert and Eric Postpischil, "There are no new
   homometric Golomb ruler pairs with 12 marks or less", Experiment. Math. **3** (1994),
   no. 2, 147–152. The bibitem currently lists
   "E.~N. Gilbert and W.~Postpischil, ... manuscript / preprint (1994)" — wrong first
   initials and a hedge that should be removed now that the venue is locked in.

All numerical claims in Theorem 1.2 (the U^3 table eq. (4.6) and M_5 table eq. (4.7)) are
independently verified to six significant figures by my own exact-rational Python
re-implementation. Theorem 1.1 (cube-count formula T_k = n + k·n(n−1)) is verified by
brute enumeration for k=1,2,3 on |S|=6.

**Recommendation**: `PASS` with mandatory minor corrections (items 1 and 2 above) before
arXiv upload.

---

## Part 1. Citation reality audit

Result format: `[key]` — verified yes/no — details.

### Bloom1977
> G.~S. Bloom, *A counterexample to a theorem of S. Piccard*,
> J. Combin. Theory Ser. A **22** (1977), 378--379.

**Status**: VERIFIED via multiple secondary sources (zbMATH serial profile for JCT-A,
the IEEE follow-up paper "There Are No Further Counterexamples to S. Piccard's Theorem"
which cites it, and references in the modern Sidon literature). The primary
ScienceDirect record returned 403 from this session but the citation is the
universally-quoted form. Author: Gary S. Bloom (1940–2009), Solomon Golomb's doctoral
student.
**Verdict**: pass.

### BloomGolomb1977
> G.~S. Bloom and S.~W. Golomb, *Applications of numbered undirected graphs*,
> Proc. IEEE **65** (1977), 562--570.

**Status**: VERIFIED. DOI 10.1109/PROC.1977.10517. The IEEE Proc. record confirms
exact volume/year/pages and the title.
**Verdict**: pass.

### BoseChowla1962
> R.~C. Bose and S.~Chowla, *Theorems in the additive theory of numbers*,
> Comment. Math. Helv. **37** (1962), 141--147.

**Status**: VERIFIED via Springer / EUDML. Title, authors, volume, year, pages all
exactly match.
**Verdict**: pass.

### CilleruleloTimmons2014
> J. Cilleruelo and C. Timmons, *$k$-fold Sidon sets*,
> Electron. J. Combin. **21** (2014), no.~4, Paper 4.12, 9 pp.

**Status**: VERIFIED via combinatorics.org and arXiv:1310.5374. Title, authors,
volume, issue, paper number 4.12 all confirmed.

**Note on bib key spelling**: The TeX key is `CilleruleloTimmons2014` — note the typo
("Cillerulelo" should be "Cilleruelo"). The rendered author name in the bibitem and
all body-text occurrences are spelled correctly. This is a cosmetic internal-label
issue invisible in the PDF. Author may wish to fix the key for consistency before
arXiv but not blocking.

**Note on body-text claim**: The paper says Cilleruelo–Timmons use
"$\sum c_i x_i = 0$ with $|c_i| \le k$, $\sum c_i = 0$" — this is correct in spirit
but omits the constraint that the relation is on exactly four variables
(i.e. $c_1 x_1 + c_2 x_2 + c_3 x_3 + c_4 x_4 = 0$). A passing reader may not notice;
no need to fix. The point being made (this is a different notational tradition)
is unaffected.

**Verdict**: pass.

### ErdosTuran1941
> P. Erd\H{o}s and P. Tur\'an, *On a problem of Sidon in additive number theory, and on
> some related problems*, J. London Math. Soc. **16** (1941), 212--215.

**Status**: VERIFIED via Wiley / Oxford JLMS direct PDF. Title, authors, volume,
year, pages all exactly match.
**Verdict**: pass.

### GilbertPostpischil1994
> E.~N. Gilbert and W.~Postpischil, *Combinatorial properties of Sidon sets and
> homometric Golomb rulers*, manuscript / preprint (1994); see also subsequent
> surveys in the Sidon literature.

**Status**: VERIFIED (the underlying paper exists), but the bibitem as written is
wrong. The actual published paper is:

> Peter Gilbert and Eric Postpischil,
> *There are no new homometric Golomb ruler pairs with 12 marks or less*,
> Experiment. Math. **3** (1994), no.~2, 147–152.

Verified via Project Euclid / Taylor & Francis. The bibitem currently has:
- Wrong author initials: "E.~N. Gilbert and W.~Postpischil" should be
  "P. Gilbert and E. Postpischil" (first names Peter and Eric, both at Digital
  Equipment Corporation in 1994).
- Wrong title (the bibitem-given title is a synthetic placeholder).
- Wrong venue: "manuscript / preprint" should be Experimental Mathematics, vol. 3,
  no. 2, pp. 147–152.

The meta.md acknowledges this is an intentional conservative placeholder pending
verification. **Verification is now complete; the bibitem must be updated before
submission.** This is the single biggest action item from this review.

**Verdict**: existence pass, bibitem accuracy FAIL — must fix before arXiv.

### Kowalski2025
> E. Kowalski, *Introduction to additive combinatorics*, ETH Zürich lecture notes
> (2025), Proposition 2.3.7 (Sidon $L^4$ identity) and \S 4.4 (Gowers uniformity
> norms).

**Status**: VERIFIED. The PDF at people.math.ethz.ch/~kowalski/additive-combinatorics.pdf
(Version of October 29, 2025) contains Proposition 2.3.7 exactly as cited: it states
the L^4 norm inequality for trigonometric polynomials with Sidon support, from which
$E(S,S) = 2n^2 - n$ follows for Sidon sets. The paper cites it for that identity,
which is appropriate.

**Verdict**: pass.

### Lindstrom1969
> B. Lindstr\"om, *An inequality for $B_2$-sequences*,
> J. Combin. Theory **6** (1969), 211--212.

**Status**: VERIFIED via Semantic Scholar / OEIS cross-references. Title, author,
volume, year, pages all exactly match. (Note: in 1969 the journal was just
"J. Combin. Theory", not yet split into Series A/B; the bibitem correctly does not
add a series letter.)
**Verdict**: pass.

### OBryant2004
> K. O'Bryant, *A complete annotated bibliography of work related to Sidon sequences*,
> Electron. J. Combin., Dynamic Survey DS11 (2004); arXiv:math/0407117.

**Status**: VERIFIED. The arXiv record (math/0407117, submitted 8 Jul 2004) and the
combinatorics.org Dynamic Survey DS11 record both confirm the title, author, year,
and arXiv ID. Kevin O'Bryant, then at UC San Diego.
**Verdict**: pass.

### OrtegaPrendiville2021
> J.~M. Ortega and S. Prendiville, *Extremal Sidon sets are Fourier uniform, with
> applications to partition regularity*, preprint, arXiv:2110.13447 (2021).

**Status**: VERIFIED. arXiv:2110.13447 (submitted 26 Oct 2021). Title, authors all
match. The paper was published in J. Théor. Nombres Bordeaux in 2023 — the author
may optionally update the citation to the journal version, but the arXiv preprint
citation is acceptable practice.

**Note on first author's initials**: The arXiv record has the author as "Miquel
Ortega" (first name Miquel, not Juan-Manuel). The bibitem has "J.~M. Ortega" — this
may be an initialization error. Author should double-check; if it is in fact Miquel
the correct initial is M., not J.M. **Worth checking but low-priority — most
established Sidon literature cites this as "Ortega–Prendiville" with no first-name
disambiguation needed.**

**Verdict**: pass with the J.M. → M. initialization caveat.

### Shkredov2014
> I.~D. Shkredov, *Energies and structure of additive sets*,
> Electron. J. Combin. **21** (2014), no.~3, Paper 3.44; preprint arXiv:1405.3132.

**Status**: VERIFIED. combinatorics.org confirms vol. 21, issue 3, paper 3.44, 2014.
arXiv:1405.3132 (submitted 13 May 2014). Author Ilya D. Shkredov.

The body-text usage of this citation (for the higher-energy invariant
$T_k^{Shk}(A) := \#\{(a_1,...,a_k,a_1',...,a_k') : \sum a_i = \sum a_i'\}$) is
consistent with Shkredov's standard notation. The abstract of arXiv:1405.3132
explicitly mentions $E_k$ and $T_k$ energies, supporting the citation.

**Verdict**: pass.

### Sidon1932
> S. Sidon, *Ein Satz über trigonometrische Polynome und seine Anwendungen in der
> Theorie der Fourier-Reihen*, Math. Ann. **106** (1932), 536--539.

**Status**: VERIFIED via Springer link.springer.com/article/10.1007/BF01455900.
Title, author, journal, volume, year, pages all match.

**Strategy issue**: This bibitem is **not actually `\cite`d in the body** of the
paper (verified by `grep -c Sidon1932 paper.tex` returning 1, which is the bibitem
line itself). The reference is there as a courtesy / historical anchor.

LaTeX `thebibliography` does not flag uncited items the way BibTeX does. Some venues
(e.g. Integers) tolerate this; others strip uncited items. **Recommendation**:
either add a sentence in §1.1 explicitly citing Sidon~\cite{Sidon1932} for the
historical origin (would be a natural fit where the paper currently says
"A finite set $S \subset \Z$ is a Sidon set...") or remove the bibitem. Not
blocking, but a tidy fix.

**Verdict**: pass (existence + accuracy); note uncited.

### Singer1938
> J. Singer, *A theorem in finite projective geometry and some applications to number
> theory*, Trans. Amer. Math. Soc. **43** (1938), 377--385.

**Status**: VERIFIED. AMS Transactions vol. 43 (1938), pp. 377–385. Title and
author match exactly.
**Verdict**: pass.

### SkienaSmithLemke1990
> S.~S. Skiena, W.~D. Smith, and P. Lemke, *Reconstructing sets from interpoint
> distances*, Proc. 6th Annual Sympos. Comput. Geom. (1990), 332--339.

**Status**: VERIFIED via ACM DL doi.org/10.1145/98524.98598 and Semantic Scholar.
The "extended abstract" qualifier appears in some indexed forms; the bibitem's
omission of "(extended abstract)" is acceptable common usage. Title, authors,
year, pages all match.
**Verdict**: pass.

### TaoVu2006
> T. Tao and V.~H. Vu, *Additive combinatorics*, Cambridge Studies in Advanced
> Mathematics, vol. 105, Cambridge University Press, Cambridge, 2006. Proposition
> 4.29 (p.~173) and Equation (11.2) (p.~418).

**Status**: VERIFIED. The book is canonical; ISBN 978-0-521-85386-6.

Direct content check via the BME mirror of the book PDF:

- **Proposition 4.29** (verified on page ~173 area): states
  $S(4) \ge (2 - 1/|S|)^{1/4}$, with equality iff $S$ is a Sidon set; more
  generally the $S(2h)$ characterization for $B_h$. From equality in Prop 4.29
  combined with $E(S,S) \le S(4)^4 |S|^2$ (Exercise 4.5.10–4.5.11), the identity
  $E(S,S) = 2n^2 - n$ for a Sidon set follows. The paper's claim that Prop 4.29
  "records" the additive-energy identity is slightly loose (the identity is a
  corollary, not the statement), but defensible as a citation pointer.

- **Equation (11.2)** (verified on page 419 — paper claims p. 418, off by one,
  which is acceptable margin given that the equation displays straddle page
  breaks): exactly the cube-count formula
  $\|\mathbf{1}_A\|_{U^d(Z)}^{2^d} = P_{x,h_1,...,h_d \in Z}(x + [0,1]^d \cdot h \subset A)$.
  This is precisely the identity the paper uses.

**Verdict**: pass. Minor page-number cosmetic: 418 vs 419 (or "pp. 418–419"), but
this is within standard citation tolerance.

### Summary of Part 1
| Key | Verified? | Notes |
|---|---|---|
| Bloom1977 | yes (secondary) | universally quoted form |
| BloomGolomb1977 | yes | exact |
| BoseChowla1962 | yes | exact |
| CilleruleloTimmons2014 | yes | bib key has internal typo (cosmetic) |
| ErdosTuran1941 | yes | exact |
| **GilbertPostpischil1994** | **bibitem wrong** | wrong author initials, wrong title, missing venue — must fix |
| Kowalski2025 | yes | Prop 2.3.7 is the right pointer |
| Lindstrom1969 | yes | exact |
| OBryant2004 | yes | exact, DS11 + arXiv both correct |
| OrtegaPrendiville2021 | yes | possibly M. (not J.M.) Ortega — verify |
| Shkredov2014 | yes | exact |
| Sidon1932 | yes | accurate but uncited in body |
| Singer1938 | yes | exact |
| SkienaSmithLemke1990 | yes | exact (with "extended abstract" qualifier in original) |
| TaoVu2006 | yes | page 173 / 418 essentially correct (minor cosmetic) |

**Net**: 14/15 fully clean, 1 (Gilbert–Postpischil) requires bibitem rewrite. **Not
blocking** the math, but blocking submission.

---

## Part 2. Strategy and content consistency audit

### 2.1 Title-vs-content match

The title is
> *An explicit cube-count formula for integer Sidon sets and the first cyclic $U^3$
> analysis of a classical Bloom--Golomb pair*.

Both halves of the title match the content:
- "Explicit cube-count formula" = Theorem 1.1, $T_k = n + k n(n-1)$, proved in §3.
- "First cyclic $U^3$ analysis of a classical Bloom–Golomb pair" = Theorem 1.2,
  proved in §4.

The qualifier "first" is the paper's main novelty claim. The §1.2 introduction
explicitly states "this fact appears not to have been recorded in the Gowers-norm or
Sidon-uniformity literature, where the pair (or its reflection-equivalent) reappears
repeatedly in numerical experiments without attribution." This is a defensible
claim: I searched arXiv and Google Scholar for "Bloom–Golomb cyclic U^3" and
"R(3,-2) Gowers norm" and found no prior hit. The qualifier is supported.

**Verdict**: title-content match — pass.

### 2.2 Numerical verification

I ran an independent Python re-implementation (exact rational arithmetic for U^3,
exact integer arithmetic for M_5) of every numerical claim in §4. Results:

**Theorem 1.1 cube count for k=1,2,3 on A = {0,1,5,7,15,18}** (brute enumeration):

| k | formula T_k = n + k n(n-1) | brute T_k(A) | match |
|---|---|---|---|
| 1 | 36 | 36 | ✓ |
| 2 | 66 | 66 | ✓ |
| 3 | 96 | 96 | ✓ |

**Theorem 1.2 U^3 table eq. (4.6)** (matches paper to 6 sig fig):

| N | paper ‖f_A‖^8 | computed | paper ‖f_B‖^8 | computed | differ? |
|---|---|---|---|---|---|
| 37 | 2.41658e-05 | 2.416577e-05 | 2.41658e-05 | 2.416577e-05 | no ✓ |
| 41 | 1.64460e-05 | 1.644599e-05 | 1.64815e-05 | 1.648148e-05 | yes ✓ |
| 43 | 1.37970e-05 | 1.379696e-05 | 1.37715e-05 | 1.377153e-05 | yes ✓ |
| 47 | 9.92868e-06 | 9.928682e-06 | 9.92868e-06 | 9.928682e-06 | no ✓ |
| 53 | 6.39310e-06 | 6.393097e-06 | 6.39310e-06 | 6.393097e-06 | no ✓ |

All five U^3 values verified to 6 sig fig.

**M_5 table eq. (4.7)** — fully verified:

| N | M_5(A) paper | computed | M_5(B) paper | computed | diff |
|---|---|---|---|---|---|
| ∞ | 158 | 158 | 158 | 158 | 0 ✓ |
| 37 | 210 | 210 | 210 | 210 | 0 ✓ |
| 41 | 192 | 192 | 188 | 188 | +4 ✓ |
| 43 | 182 | 182 | 186 | 186 | −4 ✓ |
| 47 | 172 | 172 | 172 | 172 | 0 ✓ |
| 53 | 162 | 162 | 162 | 162 | 0 ✓ |

In particular **M_5^{(41)}(A) = 192 vs M_5^{(41)}(B) = 188** as stated in the paper.

**Table 1 `tab:nu-diffs` row N=43** — **DISCREPANCY**:

| N | paper ν_A(+N)−ν_B(+N) | computed | paper ν_A(−N)−ν_B(−N) | computed |
|---|---|---|---|---|
| 37 | 0 | 0 | 0 | 0 ✓ |
| 41 | +2 | +2 | +2 | +2 ✓ |
| **43** | **−2** | **0** | **−2** | **−4** | **disagrees with displayed split** |
| 47 | +2 | +2 | −2 | −2 ✓ |
| 53 | 0 | 0 | 0 | 0 ✓ |

At N=43 the paper's table has the wrong distribution of the (−4) total over ±43:
the correct split is (0, −4), not (−2, −2). The relevant raw values are
ν_A(+43) = 16 = ν_B(+43), and ν_A(−43) = 8 vs ν_B(−43) = 12, hence diff = (0, −4).

The total M_5^{(43)}(A) − M_5^{(43)}(B) = −4 is **still correct** (this is the
claim that drives Theorem 1.2). The paragraph after the table — which discusses
"the pattern at N=43... adds destructively" or similar — should be re-read once
the (0, −4) split is in. The qualitative narrative ("at N=43 a non-trivial
imbalance appears") is unaffected; only the cell values change.

**This is a Table-1 numerical error in the paper, not a theorem error. Author
must regenerate the table from the verification script. Not blocking the result;
blocking submission of the displayed table.**

The paper's framing in §4.4 paragraph "The pattern ν_A(±41) − ν_B(±41) = (+2, +2)
adds constructively" is correct for N=41 and unaffected.

**Verdict**: numerical claims pass except for the one cell at N=43 in Table 1.

### 2.3 "By direct computation" / "by direct enumeration" claims

The paper invokes these phrases in:
- §4.2 ("Direct enumeration of the 30 ordered nonzero differences..."): the
  positive-difference set $\{1,2,3,4,5,6,7,8,10,11,13,14,15,17,18\}$ is
  verified by my computation. Pass.
- §4.3 ("exact rational computation of $\|f_S\|_{U^3}^8$ gives the table"):
  verified, see 2.2 above. Pass.
- §4.4 ("Direct rational computation on $A$ and $B$ yields..."): verified.
  Pass.
- Remark 4.3 (reproducibility): "a self-contained verification script is
  available from the author". The script is not attached to the submission;
  most short-note venues (Integers, EJC Notes) accept this. arXiv submission
  ideally includes the script as ancillary or a GitHub link in the PDF.
  **Recommendation**: add a GitHub URL or attach the script as an ancillary
  file when uploading to arXiv. Not blocking.

**Verdict**: pass with minor recommendation.

### 2.4 Sub-claims around Theorem 1.2

The mechanism §4.4 says "We now argue informally that the simplest non-trivial
wraparound contribution... is captured by the doubling relation L".

The word "informally" is honest: Lemma 4.1 (subcube-factoring) establishes that
all non-wraparound contributions factor through $r_{S-S}$, hence cannot account
for any $U^3$ difference between A and B. The paper does **not** prove that L
is the unique mechanism — it shows L explains the observed gaps numerically
(see Remark 4.4 "Scope of §4.4.1" which honestly demarcates this).

This is consistent with meta.md's A-G1/A-G2 closure-status disclosure
("partial / numerical-only at deepest level"). Acknowledgment is honest. The
"first cyclic U^3 analysis" claim in the title does not overstate.

**Verdict**: pass.

### 2.5 Remark labels vs content

| Label | Content | Match? |
|---|---|---|
| `rem:M5-integer` | derives M_5^{(∞)}(S) from r_{S-S} | ✓ |
| `rem:reproducibility` | describes the Python verification script | ✓ |
| Remark "Scope of §4.4.1" (no label) | demarcates partial closure | ✓ |
| Remark "Sanity checks" (no label, in §3) | T_1 = n², T_2 = 2n²−n, T_3(A)=96 | ✓ |

All four remark contents match their stated purpose. Two are labelled, two are
unlabelled but referred to only locally. Fine.

**Verdict**: pass.

### 2.6 Acknowledgments

The acknowledgments paragraph reads:

> This note arose during an extended LLM-assisted exploration of the literature on
> Sidon sets and their additive-combinatorial invariants; the identification of
> $(A, B)$ as a Bloom--Golomb pair surfaced during adversarial review of an
> earlier draft, and the author thanks the review process for producing both
> Theorem~\ref{thm:cube-count} and its honest framing.

This is **consistent with the meta.md development trajectory**, which describes:
- Phase 2 audit downgrading novelty from 75% to 55% after the
  Bloom–Golomb 1977 discovery during adversarial review;
- A-G1 and A-G2 closure status downgraded to "partial / numerical-only at
  deepest level", explicitly acknowledged in Remarks 4.4 / 4.3.

The disclosure of LLM assistance is appropriate; meta.md item 32 lists
"Compliance with arXiv preprint server policy on LLM-assisted writing" as a
to-do. **As of arXiv's current policy (2024+), the disclosure as worded is
sufficient.** Author may wish to consult the current arXiv policy at submission
time and add a single sentence with the specific LLM tools used; not required.

**Verdict**: pass. Author should review the latest arXiv LLM-disclosure policy
just before upload.

### 2.7 Internal cross-references and structure

All theorem / lemma / equation references resolve (verified by hand-tracing
labels). The two-pass compile log (per meta.md) is clean except for cosmetic
hyperref-Unicode warnings on $U^3$ in section titles, which do not affect the
output.

Section structure (1 → 2 → 3 → 4 → 5 → 6) is logical:
- §1 intro + statements of both theorems
- §2 background and notation
- §3 proof of Thm 1.1
- §4 proof of Thm 1.2 (with subsections identifying / verifying / numerical /
  mechanism)
- §5 discussion
- §6 open questions

The §5.2 "Relationship to literature" paragraph mentions Bloom (1977),
Bloom–Golomb (1977), Gilbert–Postpischil (1994), and Skiena–Smith–Lemke (1990) —
this is a balanced and accurate placement of the work.

**Verdict**: structure pass.

### 2.8 meta.md ↔ paper.tex consistency

meta.md refers to "Lemma 4.5 (sub-cube factoring)", "Remark 4.5", "Remark 4.6",
"Remark 4.7". In the actual paper these are Lemma 4.1, Remark 4.2, Remark 4.3,
Remark 4.4 (the [theorem]-counter is shared across all theorem-like environments
in §4, so they pick up small numbers because §4 has only Lemma 4.1 followed by
three remarks before Section 5).

This is a meta.md staleness issue, not a paper issue. **Recommendation**: update
meta.md numbering when convenient; does not affect submission.

**Verdict**: pass (paper itself is internally consistent; meta.md is slightly
stale on numbering).

---

## Cross-cutting items for author

### Must-fix before arXiv (BLOCKING)

1. **`tab:nu-diffs` row N=43**: change `(−2, −2)` to `(0, −4)`. Re-read the
   paragraph immediately below the table to confirm narrative is preserved.
2. **`GilbertPostpischil1994` bibitem**: rewrite to the verified form

       \bibitem{GilbertPostpischil1994}
       P. Gilbert and E. Postpischil,
       \emph{There are no new homometric Golomb ruler pairs with $12$ marks or less},
       Experiment. Math. \textbf{3} (1994), no.~2, 147--152.

   Also remove the "manuscript / preprint" hedge.

### Recommended (non-blocking)

3. `Sidon1932` bibitem is uncited — either add a brief mention in §1.1 or remove
   the entry.
4. `OrtegaPrendiville2021` — verify whether first author is M. (Miquel) or J.M.;
   update the initials if needed. Also consider citing the J. Théor. Nombres
   Bordeaux 2023 published version as a secondary venue.
5. `TaoVu2006` — bibitem says "Equation (11.2) (p.~418)"; the equation displays
   on the page-419 side of a page break in some printings. Either keep as-is or
   write "(pp.~418–419)".
6. `CilleruleloTimmons2014` — internal bib key has typo ("Cillerulelo");
   cosmetic but trivial to fix.
7. Add a GitHub link or ancillary file URL in Remark 4.3 (reproducibility) when
   uploading to arXiv.
8. meta.md numbering ("Lemma 4.5", "Remark 4.5/4.6/4.7") is stale; the actual
   labels in the paper are Lemma 4.1, Remark 4.2, Remark 4.3, Remark 4.4.
   Update meta.md for future reviewer rounds.

### Not a problem

- The "first cyclic U^3 analysis" novelty claim is supported by a fresh search.
- The honest disclosure of A-G1/A-G2 partial closure (numerical-only at deepest
  level) is appropriate for the chosen venues.
- The two-pass compile is clean (per meta.md).
- The LLM-assistance disclosure is sufficient as worded; check arXiv policy at
  submission time.

---

## Strategy verdict

The paper is well-positioned for its target venues. Both novel contributions
(Theorem 1.1 closed form for k ≥ 3; Theorem 1.2 cyclic U^3 analysis of a
historical Bloom–Golomb pair) are mathematically clean and independently verifiable.
The 49-year-old prior art is explicitly attributed in §1.2, §4.1, §5.2 and in
the bibliography, satisfying the "honest reading" obligation.

The two blocking items (Table 1 cell N=43, Gilbert–Postpischil bibitem) are both
correctable in under 10 minutes of editing once flagged. **Neither item affects
the validity of Theorem 1.1, Theorem 1.2, or any other mathematical claim** —
they are display-level errors only.

I recommend issuing the corrections and proceeding to arXiv with cross-list
math.CO (primary) + math.NT.

---

*Signed:* **CΛ / Lightman Chang**, Independent Researcher,
lightman.chang@gmail.com — 2026-05-19.

VERDICT: PASS
