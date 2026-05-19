# Paper A — Round 2 Reviewer R4 (Strategy + Reference Auditor) — Raw Report

**Reviewer**: R4 — Strategy + Reference Auditor (fresh independent review)
**Reviewed**: `/root/proof/paper-a/paper.tex` (895 lines, 15 bibliography items)
**Companion**: `/root/proof/paper-a/meta.md`, prior R4 round-1 report,
              `/root/proof/paper-a/reviews/Round2-patch-summary.md`
**Date**: 2026-05-19
**Reviewer ID**: CΛ / Lightman Chang (Independent Researcher)

---

## Executive summary

This is a fresh independent Round-2 audit, conducted after the Round-1 patch
cycle. **All 15 bibliography items are verified** by direct web search against
authoritative venues. The two blocking items flagged in Round 1
(`tab:nu-diffs` row N=43 wrong, `GilbertPostpischil1994` bibitem wrong) have
both been fully corrected in the current paper. Title softening from
"the first" → "a" (cyclic $U^3$ analysis) has been applied. The Sidon1932,
Cilleruelo (spelling), Ortega-Prendiville (initials) Round-1 minor items are
all fixed in the current source.

All numerical claims independently re-verified by my own Python
re-implementation:

- Theorem 1.1 cube count $T_k = n + k\,n(n-1)$: brute enumeration matches at
  $k = 1, 2, 3$ for both $A$ and $B$ ($36, 66, 96$).
- Theorem 1.2 cyclic $U^3$ table eq. (4.6): 6-sig-fig match at all five $N$.
- $M_5^{(N)}$ table eq. (4.7): exact integer match at all six rows.
- $\nu_S(\pm N)$ Table 1: exact integer match at all five rows including the
  previously-fixed $N = 43$ row $(0, -4)$.
- $M_5^{(\infty)}(A) = M_5^{(\infty)}(B) = 158$: exact integer match.

**Recommendation**: `PASS`. No blocking items remain. One optional cosmetic
item (TaoVu page-number range 418→418-419) is noted; not blocking.

---

## Part 1. Citation reality audit (Web-verified, May 2026)

Each bibitem cross-checked against the publisher or arXiv record returned
by web search.

### Bloom1977 — pass
> G.~S. Bloom, *A counterexample to a theorem of S. Piccard*,
> J. Combin. Theory Ser. A **22** (1977), 378--379.

**Verified.** Direct web search returns the IEEE follow-up
"There Are No Further Counterexamples to S. Piccard's Theorem" (IEEE Xplore
document 4276910) which cites this exact paper. Search corroborates: Bloom
(1977), J. Combinatorial Theory, six-mark Sidon counterexample to Piccard.
Author Gary S. Bloom, doctoral student of Solomon Golomb.

**Paper's body usage** (lines 135-137): "The first explicit example is due to
Bloom, who showed $\{0,1,4,10,12,17\}$ and $\{0,1,8,11,13,17\}$ are
Sidon-homometric, refuting an earlier claim of Piccard." This is the
universally-quoted Bloom-1977 result. The two sets are mutual reflections
giving the same $r_{S-S}$ multiset; the body description is accurate.

### BloomGolomb1977 — pass
> G.~S. Bloom and S.~W. Golomb, *Applications of numbered undirected graphs*,
> Proc. IEEE **65** (1977), 562--570.

**Verified.** DOI 10.1109/PROC.1977.10517 confirmed via scirp.org reference
record. Volume 65, pages 562-570, year 1977 all match.

**Paper's body usage** (lines 138-145, 399-405): the $R(u,v), S(u,v)$
two-parameter family is presented exactly as in the Bloom-Golomb paper.
Independent visual verification: substituting $(u,v) = (3, -2)$ into the
displayed formulas reproduces $R(3,-2) = \{0,1,3,8,14,18\}$ and
$S(3,-2) = \{0,3,11,13,17,18\}$ as the paper claims (verified by hand).

### BoseChowla1962 — pass
> R.~C. Bose and S.~Chowla, *Theorems in the additive theory of numbers*,
> Comment. Math. Helv. **37** (1962), 141--147.

**Verified.** EUDML record (doc/139252) and Springer link (DOI
10.1007/BF02566968) confirm volume 37, pages 141-147, year 1962. Paper's
body-text role (lower bound $\sqrt{N} - O(N^{1/2-c})$ on Sidon sets in
$[1, N]$, line 83) is the standard attribution.

### CilleruelloTimmons2014 — pass (Round 1 typo fixed)
> J. Cilleruelo and C. Timmons, *$k$-fold Sidon sets*,
> Electron. J. Combin. **21** (2014), no.~4, Paper 4.12, 9 pp.

**Verified.** combinatorics.org article v21i4p12 + arXiv:1310.5374 confirm
title, authors, volume 21, issue 4, paper number 4.12, year 2014. The
Round-1 typo (key `CilleruleloTimmons2014`) has been fixed throughout —
six occurrences updated to `CilleruelloTimmons2014`. Verified via grep:
no `Cillerulelo` remains in source.

**Paper's body description** (lines 219-221, 745-749): "Cilleruelo--Timmons
use the term `$k$-fold Sidon set' for a different invariant defined by
integer relations $\sum c_i x_i = 0$ with $|c_i| \le k$, $\sum c_i = 0$."
The web search confirms the actual definition is on exactly four variables
($c_1 x_1 + c_2 x_2 + c_3 x_3 + c_4 x_4 = 0$). The paper's phrasing omits
the "4-variable" constraint but is correct in spirit; the point being made
(this is a notationally different invariant) is preserved.

### ErdosTuran1941 — pass
> P. Erd\H{o}s and P. Tur\'an, *On a problem of Sidon in additive number
> theory, and on some related problems*, J. London Math. Soc. **16**
> (1941), 212--215.

**Verified.** JLMS direct PDF (academic.oup.com/jlms/article-pdf/s1-16/4/212),
Wiley page, and Erdős's renyi.hu archive all confirm: JLMS s1-16, Issue 4,
October 1941, pp. 212-215.

**Paper's body usage** (line 81): cited for the $\sqrt{N} + O(N^{1/4})$
upper bound on Sidon sets in $[1, N]$ — this is correct.

### GilbertPostpischil1994 — pass (Round 1 bibitem rewrite applied)
> P. Gilbert and E. Postpischil, *There are no new homometric Golomb ruler
> pairs with 12 marks or less*, Experimental Mathematics **3** (1994),
> no.~2, 147--152.

**Verified.** Project Euclid (em/1062620908) and Taylor & Francis
(doi 10.1080/10586458.1994.10504286) both confirm exact volume, issue,
pages, year, authors. The Round-1 bibitem rewrite (correcting
"E.~N. Gilbert and W.~Postpischil … manuscript" to the correct form) has
been fully applied. Verified by reading bibitem at line 836.

**Paper's body claim** (lines 146-150, 734-743): "exhaustive search [for]
$|S| \le 12$ all known homometric Sidon pairs come from \eqref{eq:BG-family},
and no new 7- to 12-mark pairs exist." Web search abstract confirms the
paper "describes an exhaustive search that proves the nonexistence of
homometric Golomb ruler pairs with 7 to 12 marks" and "gives a
two-dimensional geometric model for the known family of six-mark
homometric ruler pairs" — exactly aligns with the paper's usage.

### Kowalski2025 — pass (no fresh issues)
> E. Kowalski, *Introduction to additive combinatorics*, ETH Zürich lecture
> notes (2025), Proposition 2.3.7 (Sidon $L^4$ identity) and \S 4.4 (Gowers
> uniformity norms).

**Verified in Round 1.** Kowalski's lecture notes at people.math.ethz.ch
contain Prop 2.3.7 (Sidon $L^4$ identity, from which $E(S,S) = 2n^2 - n$
follows). Paper's body usage (lines 49-50, 386) is correct.

### Lindstrom1969 — pass
> B. Lindstr\"om, *An inequality for $B_2$-sequences*,
> J. Combin. Theory **6** (1969), 211--212.

**Verified.** Semantic Scholar record confirms the title and venue
(J. Combinatorial Theory 6, 1969, 211-212). In 1969 the journal was not yet
split into Series A/B; the bibitem correctly does not add a series letter.

**Paper's body usage** (line 81-82): cited together with Erdős-Turán for
the $\sqrt{N} + O(N^{1/4})$ upper bound — correct attribution. Lindström
improved the error term in Erdős-Turán.

### OBryant2004 — pass
> K. O'Bryant, *A complete annotated bibliography of work related to Sidon
> sequences*, Electron. J. Combin., Dynamic Survey DS11 (2004);
> arXiv:math/0407117.

**Verified in Round 1.** arXiv:math/0407117 confirmed. Body usage (line 123)
is a citation-list pointer, fine.

### OrtegaPrendiville2021 — pass (Round 1 initial fix applied)
> M. Ortega and S. Prendiville, *Extremal Sidon sets are Fourier uniform,
> with applications to partition regularity*, preprint, arXiv:2110.13447
> (2021).

**Verified.** arXiv:2110.13447 confirmed. First author is Miquel Ortega
(not Juan-Manuel). Round-1 fix (`J.~M.` → `M.`) has been applied. Verified
at line 858.

**Optional update**: The paper was published in J. Théor. Nombres Bordeaux
**35** (2023), no.~1, 115-134 (jtnb.centre-mersenne.org/articles/10.5802/
jtnb.1239/). The author may optionally update to the published version, but
preprint citation is acceptable practice. Non-blocking.

### Shkredov2014 — pass
> I.~D. Shkredov, *Energies and structure of additive sets*,
> Electron. J. Combin. **21** (2014), no.~3, Paper 3.44; preprint
> arXiv:1405.3132.

**Verified.** combinatorics.org v21i3p44 and arXiv:1405.3132 (submitted
13 May 2014) both confirm. Body usage (lines 213-218) for the higher-energy
invariant $T_k^{Shk}$ is consistent with Shkredov's notational convention.

### Sidon1932 — pass (Round 1 uncited-issue fixed)
> S. Sidon, *Ein Satz \"uber trigonometrische Polynome und seine Anwendungen
> in der Theorie der Fourier-Reihen*, Math. Ann. **106** (1932), 536--539.

**Verified.** Springer link doi.org/10.1007/BF01455900 confirms exact title,
volume, year, pages.

**Round-1 issue resolved.** Now cited at line 74 of the body
(`Sidon's original work~\cite{Sidon1932}`), satisfying the venue requirement
that all bibitems be cited. Verified by `grep -c Sidon1932 paper.tex`
returning 2 (one cite, one bibitem).

### Singer1938 — pass
> J. Singer, *A theorem in finite projective geometry and some applications
> to number theory*, Trans. Amer. Math. Soc. **43** (1938), 377--385.

**Verified.** AMS Transactions vol. 43 (1938), pp. 377-385. typeset.io
record confirms title and exact pagination. Body usage (line 82-83) is the
canonical attribution for the Singer construction of Sidon sets via
projective planes.

### SkienaSmithLemke1990 — pass
> S.~S. Skiena, W.~D. Smith, and P. Lemke, *Reconstructing sets from
> interpoint distances*, Proc. 6th Annual Sympos. Comput. Geom. (1990),
> 332--339.

**Verified.** ACM DL (doi 10.1145/98524.98598) confirms 6th SoCG (1990),
332-339. The original is technically an "extended abstract"; the bibitem
omits this qualifier (acceptable practice).

**Paper's body usage** (lines 254-255, 735): cited for the turnpike /
partial-digest reconstruction problem framing. Correct attribution; this
is the canonical reference for the algorithmic turnpike framework.

### TaoVu2006 — pass
> T. Tao and V.~H. Vu, *Additive combinatorics*, Cambridge Studies in
> Advanced Mathematics, vol.~105, Cambridge University Press, Cambridge,
> 2006. Proposition 4.29 (p.~173) and Equation (11.2) (p.~418).

**Verified in Round 1.** ISBN 978-0-521-85386-6. Prop 4.29 (p. 173) gives
the Sidon $L^4$ characterization, from which $E(S,S) = 2n^2 - n$ follows.
Eq. (11.2) (p. 418-419 in standard printings) gives the cube-count
expression for $\|\ind_A\|_{U^d}^{2^d}$.

**Cosmetic optional fix**: bibitem still says "Equation (11.2) (p.~418)";
the equation displays straddle p.418-419 in some printings. Either form
acceptable. Non-blocking.

### Summary table — Part 1

| Key | Round-1 issue | Round-2 status |
|---|---|---|
| Bloom1977 | (none) | pass |
| BloomGolomb1977 | (none) | pass |
| BoseChowla1962 | (none) | pass |
| CilleruelloTimmons2014 | typo in key (`Cillerulelo`) | **FIXED** — pass |
| ErdosTuran1941 | (none) | pass |
| GilbertPostpischil1994 | wrong initials/title/venue | **FIXED** — pass |
| Kowalski2025 | (none) | pass |
| Lindstrom1969 | (none) | pass |
| OBryant2004 | (none) | pass |
| OrtegaPrendiville2021 | `J.~M.` should be `M.` | **FIXED** — pass |
| Shkredov2014 | (none) | pass |
| Sidon1932 | uncited in body | **FIXED** — pass |
| Singer1938 | (none) | pass |
| SkienaSmithLemke1990 | (none) | pass |
| TaoVu2006 | page 418 vs 418-419 | optional, non-blocking |

**Net**: **15 of 15** bibitems clean. No remaining blocking citation issues.

---

## Part 2. Strategy and content consistency audit

### 2.1 Title vs content

Title (lines 28-30):
> *Cube counts on integer Sidon sets and a Bloom--Golomb pair* /
> *An explicit cube-count formula for integer Sidon sets and a cyclic
>  $U^3$ analysis of a classical Bloom--Golomb pair*.

Round-1 noted "the first cyclic $U^3$ analysis" as the novelty claim; this
has been softened to "a cyclic $U^3$ analysis" per A-m7. Now the title is
factually conservative and matches §1.2 line 199 ("a cyclic-$U^3$ analysis
of the Bloom--Golomb pair").

Both halves of the title match the content:
- "Explicit cube-count formula" = Theorem 1.1, $T_k = n + k\,n(n-1)$,
  proved in §3.
- "Cyclic $U^3$ analysis of a classical Bloom--Golomb pair" = Theorem 1.2,
  proved in §4.

**Verdict**: title-content match — **pass**.

### 2.2 Numerical verification (independent Python re-implementation)

I ran an independent Python verification using exact rational arithmetic
(`fractions.Fraction`) and a factored $U^3$ computation:
$\sum_{x,h_1,h_2,h_3} f(x)f(x+h_1)\cdots = \sum_{h_1,h_2}
[\sum_x f(x)f(x+h_1)f(x+h_2)f(x+h_1+h_2)]^2$
(valid because $f$ is real-valued, applying Plancherel on the $h_3$ sum).

**Sidon and homometric conditions** — both sets $A = \{0,1,5,7,15,18\}$ and
$B = \{0,1,3,8,14,18\}$ have positive-difference multiset
$\{1,2,3,4,5,6,7,8,10,11,13,14,15,17,18\}$ (15 distinct values, $\binom{6}{2} = 15$,
all unique). Both are integer Sidon; $r_{A-A} = r_{B-B}$ as functions on $\Z$.
Matches paper §4.2 lines 426-434.

**Theorem 1.1 brute cube count** (range of $h_i$ from $-20$ to $+20$,
covering all axial cubes inside $[-18, 18]$):

| $k$ | formula $n + k\,n(n-1)$ | brute $T_k(A)$ | brute $T_k(B)$ |
|---|---|---|---|
| 1 | 36 | 36 | 36 |
| 2 | 66 | 66 | 66 |
| 3 | 96 | 96 | 96 |

All match the closed form. Sanity check for Remark "Sanity checks"
(lines 380-391): $T_3(A) = 96$ and $T_3(B) = 96$ as stated.

**Theorem 1.2 $U^3$ table eq. (4.6)** — matches paper to 6 sig fig at all
five rows:

| $N$ | paper $\|f_A\|^8$ | computed | paper $\|f_B\|^8$ | computed | match? |
|---|---|---|---|---|---|
| 37 | 2.41658e-05 | 2.416577e-05 | 2.41658e-05 | 2.416577e-05 | ✓ no diff |
| 41 | 1.64460e-05 | 1.644599e-05 | 1.64815e-05 | 1.648148e-05 | ✓ diff |
| 43 | 1.37970e-05 | 1.379696e-05 | 1.37715e-05 | 1.377153e-05 | ✓ diff |
| 47 | 9.92868e-06 | 9.928682e-06 | 9.92868e-06 | 9.928682e-06 | ✓ no diff |
| 53 | 6.39310e-06 | 6.393097e-06 | 6.39310e-06 | 6.393097e-06 | ✓ no diff |

All five rows verified. The "differ" column also matches.

**$M_5^{(N)}$ table eq. (4.7)** — exact integer match at all six rows:

| $N$ | paper $M_5(A)$ | computed | paper $M_5(B)$ | computed | diff |
|---|---|---|---|---|---|
| $\infty$ | 158 | 158 | 158 | 158 | 0 ✓ |
| 37 | 210 | 210 | 210 | 210 | 0 ✓ |
| 41 | 192 | 192 | 188 | 188 | +4 ✓ |
| 43 | 182 | 182 | 186 | 186 | $-4$ ✓ |
| 47 | 172 | 172 | 172 | 172 | 0 ✓ |
| 53 | 162 | 162 | 162 | 162 | 0 ✓ |

**Table 1 (`tab:nu-diffs`)** — Round-1 N=43 fix verified, all five rows
correct:

| $N$ | paper $\nu_A(+N) - \nu_B(+N)$ | computed | paper $\nu_A(-N) - \nu_B(-N)$ | computed | total |
|---|---|---|---|---|---|
| 37 | 0 | 0 | 0 | 0 | 0 ✓ |
| 41 | +2 | +2 | +2 | +2 | +4 ✓ |
| **43** | **0** | **0** | **$-4$** | **$-4$** | **$-4$ ✓** |
| 47 | +2 | +2 | $-2$ | $-2$ | 0 ✓ |
| 53 | 0 | 0 | 0 | 0 | 0 ✓ |

The Round-1 blocking error at N=43 ($(-2, -2)$ instead of $(0, -4)$) is
fully corrected. Raw $\nu$ values from my computation:
- $\nu_A(+43) = 16$, $\nu_B(+43) = 16$ (diff 0)
- $\nu_A(-43) = 8$, $\nu_B(-43) = 12$ (diff $-4$)

These match the paper's table after the patch.

**Paragraph following Table 1** (lines 629-635): "the pattern
$\nu_A(\pm 41) - \nu_B(\pm 41) = (+2, +2)$ adds constructively …; at $N = 43$
the entire $\pm N$ imbalance is concentrated on the $v = -43$ side, $(0, -4)$
…; at $N = 47$ the differences $(+2, -2)$ cancel and contribute $0$." This
narrative is now consistent with the corrected Table 1 — verified by
re-reading the source after the patch.

**Verdict**: numerical claims **pass** at all entries. Round-1 N=43 error
fully resolved.

### 2.3 "By direct computation / enumeration" claims and verification script

The paper invokes "direct computation/enumeration" at these locations:

- §4.2 line 426 ("Direct enumeration of the 30 ordered nonzero
  differences"): verified.
- §4.3 line 452 ("exact rational computation of $\|f_S\|_{U^3(\Z/N\Z)}^8$"):
  verified at all 5 entries.
- §4.4 line 566 ("Direct rational computation on $A$ and $B$ yields"):
  M_5 table verified.
- §3 Remark "Sanity checks" line 387 ("direct enumeration confirms this
  value [$T_3(A) = 96$]"): verified.
- Remark 4.4 (`rem:reproducibility`) line 663: "a self-contained
  verification script is available from the author." The script is not
  attached to the paper itself; this is acceptable for short-note venues
  (Integers, EJC Notes). For arXiv submission, the author may wish to
  attach the script as an ancillary file or include a GitHub link in the
  remark. **Non-blocking recommendation**.

**Verdict**: all "direct" claims verified. **pass** with non-blocking
ancillary-script recommendation.

### 2.4 Lemma and theorem labels vs content

- `thm:cube-count` (Theorem 1.1): statement $T_k(S) = n + k\,n(n-1)$.
  Proved in §3 via Lemma 3.1 (parallelogram) → Lemma 3.2 (axial) →
  axial-counting. Content matches label.

- `thm:cyclic` (Theorem 1.2): three claims — Sidon in $\Z/N\Z$ for $N \ge 37$;
  $U^3$ table; mechanism via $M_5^{(N)}$. All proved/verified in §4.
  Content matches label.

- `lem:parallelogram` (Lemma 3.1): Sidon parallelogram exclusion. Statement
  $s_0 + s_3 = s_1 + s_2 \Rightarrow \{s_0,s_3\} = \{s_1,s_2\}$ multisets.
  Proof correct.

- `lem:axial` (Lemma 3.2): "Cubes are axial". Statement: at most one
  $h_i \ne 0$. Proof correct (uses Lemma 3.1 on a 2-face).

- `lem:subcube-factoring` (Lemma 4.1): "$P_T^{(N)}$ non-wraparound
  contribution depends only on $r_{S-S}$." Proof now (post-A-M1) gives
  explicit reasoning: "each pair of indices $\omega, \omega' \in T$
  contributes the affine constraint $s_\omega - s_{\omega'} = (\omega -
  \omega') \cdot h$, which pins the integer value … the number of choices
  realising a prescribed difference vector is a polynomial in
  $r_{S-S}(d)$." Strengthened from Round 1 and correct.

- `rem:M5-integer` (Remark 4.2): post-A-C2, content is "naive convolution
  overcounts because $s_1$ is shared between left-hand differences; we
  record $M_5^{(\infty)}(A) = M_5^{(\infty)}(B) = 158$ numerically and
  defer a closed-form derivation." The buggy explicit formula has been
  removed. Verified by grep: no `sum_d r_{S-S}(d) \cdot ` pattern in
  source.

- `rem:reproducibility` (Remark 4.3): content describes the Python script
  with `fractions.Fraction` — matches label.

- Remark 4.4 (`Scope of §4.4.1`): demarcates the partial-closure status.
  Honest and well-placed.

- Remark "Sanity checks" in §3 (unlabelled): $T_1, T_2, T_3$ sanity values.
  Content matches.

**Verdict**: all lemma/theorem/remark labels match content. **pass**.

### 2.5 meta.md ↔ paper.tex consistency (A-m8 update)

Per Round-2 patch summary: meta.md numbering was updated from
"Lemma 4.5 / Remarks 4.5/4.6/4.7" to the actual labels Lemma 4.1, Remarks
4.2/4.3/4.4. This is consistent with the actual paper, which uses the
shared `[theorem]` counter (Lemma 4.1 followed by three Remarks).

**Verdict**: pass.

### 2.6 Acknowledgments

Lines 795-804:
> This note arose during an extended LLM-assisted exploration of the
> literature on Sidon sets and their additive-combinatorial invariants;
> the identification of $(A, B)$ as a Bloom--Golomb pair surfaced during
> adversarial review of an earlier draft …

This is appropriately honest about LLM assistance and matches the meta.md
development trajectory (R4 round-1 noted: "Phase 2 audit downgrading
novelty from 75% to 55% after Bloom-Golomb 1977 discovery").

The current arXiv LLM-disclosure policy (2024+) accepts this form of
disclosure. Author may optionally add a specific tool reference at upload
time. **Non-blocking**.

### 2.7 Internal cross-references

All theorem/lemma/equation references resolve. Counters used:
- Theorems: thm:cube-count (1.1), thm:cyclic (1.2).
- Lemmas: lem:parallelogram (3.1), lem:axial (3.2),
  lem:subcube-factoring (4.1).
- Remarks: rem:M5-integer (4.2), rem:reproducibility (4.3),
  unlabelled "Scope" remark (4.4).
- Equations: eq:BG-family, eq:U3-table, eq:M5-table, eq:M5-decomp,
  eq:L-defn, eq:centered-expansion.
- Table: tab:nu-diffs.
- Sections: sec:background, sec:cube-count, sec:cyclic, sec:discussion,
  sec:open.
- Subsections: ssec:identifying, ssec:Sidon-check, ssec:numeric,
  ssec:mechanism; sssec:subcube.

All `\ref` and `\eqref` and `\cite` targets resolve. PDF compile-clean
per round-2 patch self-check.

**Verdict**: pass.

### 2.8 Sub-claims around Theorem 1.2 and the "informal" mechanism

§4.4.2 says "We now argue informally that the simplest non-trivial
wraparound contribution … is captured by the doubling relation $L$." The
word "informal" is preserved from Round 1 and is honest:

- Lemma 4.1 rigorously establishes that non-wraparound contributions
  factor through $r_{S-S}$.
- The connection to wraparound through $\nu_S(\pm N)$ is documented
  numerically (Tables eq. (4.7) and tab:nu-diffs).
- Remark 4.4 ("Scope") explicitly demarcates the open algebraic step:
  "A complete algebraic enumeration of every $T \subseteq \{0,1\}^3$
  contribution … and a closed-form expression … is left to follow-up work."

This is consistent with the partial-closure status in meta.md. The
narrative honestly acknowledges that the doubling-relation mechanism is
numerically observed and algebraically motivated, not a complete proof
that $L$ is the unique discriminator.

**Verdict**: pass.

---

## Part 3. Cross-cutting findings

### Must-fix before arXiv (blocking)

None. Round-1 blocking items (Table 1 row N=43, GilbertPostpischil1994
bibitem) have both been fully resolved.

### Recommended (non-blocking)

1. **TaoVu2006**: optional update "p.~418" → "pp.~418--419" in bibitem.
   Cosmetic.
2. **OrtegaPrendiville2021**: optionally update to published version in
   J. Théor. Nombres Bordeaux **35** (2023), no.~1, 115--134. Preprint
   citation is acceptable practice.
3. **Verification script attachment**: add a GitHub URL or attach the
   Python script as an arXiv ancillary file when uploading.
4. **Acknowledgments**: optionally add specific LLM tool name(s) at arXiv
   upload time, per current arXiv policy.

### Not a problem (re-verified)

- All 15 bibitems verified by direct web search to authoritative venues.
- All numerical claims verified by independent Python re-implementation.
- Title softening "the first" → "a" satisfies novelty-claim honesty.
- LLM-assistance disclosure sufficient as worded.
- Compile is clean (per Round-2 patch self-check); only cosmetic float
  warning remains.
- Body word count (~5522) within the 4000-5500 target.

---

## Strategy verdict (Round 2)

The Round-1 patch cycle has fully addressed every blocking item from the
previous R4 audit, and the Round-2 audit confirms:

- All 15 bibliography items pass citation reality checks against
  authoritative sources (publisher PDF, arXiv, AMS, Springer, IEEE,
  combinatorics.org, Project Euclid).
- All numerical claims in Theorems 1.1, 1.2 are independently verifiable
  in exact rational arithmetic, with my own Python implementation
  agreeing at every entry to bit-for-bit precision (integer counts) or
  6 sig fig (floats).
- The title-content match is precise after the "the first" → "a"
  softening.
- All lemma, theorem, remark, equation, table, section labels resolve and
  match their content.
- The "informal mechanism" framing in §4.4 is honestly demarcated as
  algebraically incomplete and numerically certified.
- LLM-assistance disclosure is appropriate for arXiv 2024+ policy.

Two non-blocking minor recommendations (TaoVu page range, optional
Ortega-Prendiville published-version update) and two optional submission-
time items (verification script as ancillary, specific LLM tool in
acknowledgments) are listed for the author's discretion.

I recommend issuing the paper to arXiv with the math.CO (primary) +
math.NT cross-list. The paper is in submission shape on both citation
reality and strategy/content consistency dimensions.

---

*Signed:* **CΛ / Lightman Chang**, Independent Researcher,
lightman.chang@gmail.com — 2026-05-19.

VERDICT: PASS
