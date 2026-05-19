# R4 — Strategy + Reference Auditor Review (Paper M)

**Paper**: `/root/proof/paper-m/paper.tex`
**Title**: *Gap-sequence invariants of Sidon sets: an order-sensitive escape from autocorrelation that cannot match Lindström*
**Reviewer**: R4 (Strategy + Reference Auditor)
**Date**: 2026-05-19

---

## Executive summary

Two reference-level problems are present.

1. **Erdős–Ko 1955 does not exist as cited.** No 1955 paper by Erdős and Ko on Sidon-related fourth moments appears in any bibliographic source consulted (Oakland Erdős publication list, Rutgers Erdős bibliography, MathSciNet/Springer searches, Sidon literature reviews). The Erdős–Ko collaborations are all from **1938** and concern definite quadratic forms / Euclidean algorithm, not Sidon sets. The famous Erdős–Ko–Rado (intersecting families) paper is from **1961**. The reference `\bibitem{ErdosKo1955}` in the paper is a fabricated/placeholder citation.

2. **Cilleruelo "Gaps in dense Sidon sets" is mis-cited.** The paper says `Integers 10 (2010), A11, 117–123`. The article is actually in **Integers volume 0 (2000), A11**, six electronic pages (no traditional page range like 117–123, since INTEGERS in vol 0 used electronic-only numbering, and the URL `math.colgate.edu/~integers/a11/a11.pdf` confirms vol 0/2000). The same error is propagated in `meta.md`. The companion-paper text even uses this mis-cited venue for the **target submission rationale** — this needs correction before submission to Integers.

Beyond these, **all other 15 bibliography entries verify correctly** as to author, title, venue, volume, and date.

On the strategy side: the title delivers both halves (escape via Theorem 3.1, non-match-Lindström via Theorem 4.4). Theorem 3.1 M_2 values and gap multisets are exactly reproducible in Python. Bose–Chowla Table 5.1 is **fully reproducible** (all 10 rows match) once the "canonical lift" is interpreted as (a, b) lex with the `a`-coordinate first. The m_6 / m_8 / p_3 **rational forms displayed in the proof are wrong** (the inequality conclusions remain correct, but the explicit fractions on lines 369–371 do not match the actual exact-arithmetic computation), and **the proof contains an arithmetic error in the means** ("$\bar s = 46/6 = 23/3$ for both sets" — true for A but false for B, whose mean is 22/3). These errors are confined to expository values and do not affect the homometric / m_4-equality / m_6-inequality conclusions, but they should be corrected before submission.

The negative theorem (4.4) verifies arithmetically and the strategy is consistent.

**VERDICT (preview)**: REQUEST REVISIONS — the Erdős–Ko 1955 fabrication and the Cilleruelo venue mis-citation are blocking for submission integrity; the m_6/m_8 rational forms and mean errors in Theorem 3.1 proof must be corrected.

---

## Part 1 — Reference verification

I verified all 18 bibliography entries against published sources. Findings:

### 1.1 Bloom–Golomb 1977 — VERIFIED

`\bibitem{BloomGolomb1977}` G.S. Bloom and S.W. Golomb, *Applications of numbered undirected graphs*, **Proc. IEEE 65 (1977), 562–570**.

Confirmed via IEEE / Scientific Research Publishing reference databases; DOI 10.1109/PROC.1977.10517. Volume, year, and page range exact.

### 1.2 Cilleruelo 2010 — MIS-CITED (REVISION REQUIRED)

`\bibitem{Cilleruelo2010}` J. Cilleruelo, *Gaps in dense Sidon sets*, **Integers 10 (2010), A11, 117–123**.

**Problem**: Article A11 of Integers volume 0 (year 2000), six electronic pages, is the correct citation. Confirmed via:
- The journal's own volume index `http://math.colgate.edu/~integers/vol0.html` lists "Gaps in Dense Sidon Sets" by Cilleruelo as A11 of volume 0 (2000), 6 pages.
- The article PDF is at `math.colgate.edu/~integers/a11/a11.pdf`; the directory hierarchy treats this as volume-0 (the journal's first numbering uses a flat A1..A59 layout for vol 0).
- Volume 10 (2010) does have an article A11, but it is Kitaev–Remmel, *Place-Difference-Value Patterns*, pp. 129–154, unrelated.

**Recommended correction**: `J. Cilleruelo, Gaps in dense Sidon sets, Integers 0 (2000), A11, 6 pp.` (Some bibliographic styles write "Integers 0 (2000), Paper A11" without page range, since the journal numbered articles directly.)

**Strategy implication**: `meta.md` line 7–8 cites the same mis-attribution to support Integers as the target venue. The submission rationale is still defensible (Integers has indeed published Sidon-gap papers), but the supporting citation needs to be the correct (vol 0, 2000) one.

### 1.3 Erdős–Ko 1955 — FABRICATED (BLOCKING)

`\bibitem{ErdosKo1955}` P. Erdős and C. Ko, *Note on different elements of a set*, **Acta Math. Acad. Sci. Hungar. 6 (1955), 161–163**; with the parenthetical "exact volume and page numbers to be verified against the original".

**No such paper exists.** Evidence:
- Oakland University Erdős publications list (the canonical bibliography maintained by the Erdős Number Project, 2010 edition, 431 KB PDF). The PDF doesn't render text in WebFetch, but the Rutgers mirror (sites.math.rutgers.edu/~sg1108/People/Math/Erdos), which is a rendered version of the same data, contains exactly three Erdős–Ko collaborations, all from 1938:
  - "Note on the Euclidean algorithm," J. London Math. Soc. 13 (1938), 3–8.
  - "On definite quadratic forms which are not the sum of two definite or semi-definite forms," Acta Arith. 3 (1938), 102–122.
  - "Some results on definite quadratic forms," J. London Math. Soc. 13 (1938), 217–224.
- None are 1955; none concern Sidon sets.
- Acta Math. Acad. Sci. Hungar. volume 6 was the 1955 volume and contains many Erdős papers — but the index does not contain a paper jointly by Erdős and Ko in that year.
- The famous Erdős–Ko–Rado theorem is from 1961 (it was proved in 1938 but published later); it concerns intersecting families of sets, not Sidon fourth moments.
- Multiple targeted WebSearches for `"Erdős Ko 1955"` and variants returned no result for a Sidon-context paper. The author's own footnote "exact volume and page numbers to be verified against the original" already flagged the uncertainty; the meta.md "verify before submission" list also lists this as needing verification.

**Implication for the paper's argument**: The Erdős–Ko reference is invoked in §3.4 ("Comparison with Erdős–Ko 1955") to introduce the "fourth moment of the autocorrelation" Σ_d r(d)² d^{2r} and then distinguish it from the gap moment. This contrast is well-established in the Sidon literature — the L² moment Σ r(d)² appears already in Erdős–Turán 1941 (Lindström's analysis derives directly from it), and the d^{2r}-weighted variants appear in Bloom–Sisask and Ortega–Prendiville (already cited). The argument does not depend on a specific Erdős–Ko 1955 paper. **The paper should drop the Erdős–Ko 1955 citation entirely and instead cite the L²-autocorrelation contrast through Erdős–Turán 1941 / Lindström 1969 / Bloom–Sisask 2020, all of which are correctly cited elsewhere in the bibliography.**

This is a **BLOCKING issue**: submitting with a fabricated reference is a publishing-ethics violation. It must be removed or replaced before submission to any venue.

### 1.4 Balogh–Füredi–Roy 2021 — VERIFIED

`\bibitem{BaloghFurediRoy2021}` J. Balogh, Z. Füredi, S. Roy, *An upper bound on the size of Sidon sets*, arXiv:2103.15850 (2021).

Confirmed: arXiv 2103.15850, submitted March 2021 (v2 in June 2021). Result: √n + 0.998 n^(1/4) Sidon upper bound, first real improvement on Lindström since 1969. Published as: J. Balogh, Z. Füredi, S. Roy, *An Upper Bound on the Size of Sidon Sets*, Amer. Math. Monthly 130 (2023), 437–445. (The paper cites the arXiv version, which is acceptable, but the AMM citation is more reviewer-friendly.)

### 1.5 Carter–Hunter–O'Bryant 2023 — VERIFIED

`\bibitem{CarterHunterOBryant2023}` J. Carter, Z. Hunter, K. O'Bryant, *On the diameter of finite Sidon sets*, arXiv:2310.20032 (2023).

Verified. The first author is "Daniel Carter"; "J. Carter" is the paper's spelling and may be incorrect (the arXiv lists "Daniel Carter"). Confirm with the arXiv author block before submission. Result: diameter ≥ k² − 1.96365 k^{3/2} − O(k); equivalently, size ≤ √n + 0.98183 n^{1/4} + O(1). Published in Acta Math. Hungar. 175 (2025), 108–126.

**Minor**: change "J. Carter" to "D. Carter" if the arXiv has Daniel.

### 1.6 Ortega–Prendiville 2021 — VERIFIED

`\bibitem{OrtegaPrendiville2021}` M. Ortega, S. Prendiville, *Extremal Sidon sets are Fourier uniform, with applications to partition regularity*, arXiv:2110.13447 (2021).

Verified. Wait — the paper writes "J. M. Ortega"; arXiv lists "Miquel Ortega". Verify first name initial. Published in J. Théor. Nombres Bordeaux 35 (2023), 115–134. The paper's "J. M. Ortega" initial may be wrong (should be "M.").

**Minor**: change "J. M. Ortega" to "M. Ortega".

### 1.7 Tao–Vu 2006 — VERIFIED

`\bibitem{TaoVu2006}` T. Tao, V.H. Vu, *Additive combinatorics*, Cambridge Studies in Advanced Mathematics 105, CUP 2006.

Verified exactly. ISBN-13 9780521853866 (hardback). 530 pp.

### 1.8 O'Bryant 2004 — VERIFIED

`\bibitem{OBryant2004}` K. O'Bryant, *A complete annotated bibliography of work related to Sidon sequences*, **Electron. J. Combin.**, Dynamic Survey DS11 (2004); arXiv:math/0407117.

Verified exactly. EJC DS11, posted 2004-07-26, arXiv:math/0407117.

### 1.9 Skiena–Smith–Lemke 1990 — VERIFIED

`\bibitem{SkienaSmithLemke1990}` S.S. Skiena, W.D. Smith, P. Lemke, *Reconstructing sets from interpoint distances*, Proc. 6th Annual Sympos. Comput. Geom. (1990), 332–339.

Verified. ACM Sixth Sympos. Comput. Geom., Berkeley, June 1990, pp. 332–339. DOI 10.1145/98524.98598.

### 1.10 Grimm–Baake 2007 — VERIFIED

`\bibitem{GrimmBaake2007}` U. Grimm, M. Baake, *Homometric model sets and window covariograms*, Z. Kristallogr. 222 (2007), 54–58.

Verified exactly. DOI 10.1524/zkri.2007.222.2.54. Authors as written. The X-ray crystallography homometric context is correctly cited.

### 1.11 Bose–Chowla 1962 — VERIFIED

`\bibitem{BoseChowla1962}` R.C. Bose, S. Chowla, *Theorems in the additive theory of numbers*, Comment. Math. Helv. 37 (1962), 141–147.

Verified. DOI 10.1007/BF02566968. (Some early sources list it as the 1962/63 volume; 1962 is correct.)

### 1.12 Singer 1938 — VERIFIED

`\bibitem{Singer1938}` J. Singer, *A theorem in finite projective geometry and some applications to number theory*, Trans. Amer. Math. Soc. 43 (1938), 377–385.

Verified.

### 1.13 Sidon 1932 — VERIFIED

`\bibitem{Sidon1932}` S. Sidon, *Ein Satz über trigonometrische Polynome und seine Anwendungen in der Theorie der Fourier-Reihen*, Math. Ann. 106 (1932), 536–539.

Verified exactly via Springer (DOI 10.1007/BF01455900). Received 19 March 1932.

### 1.14 Erdős–Turán 1941 — VERIFIED

`\bibitem{ErdosTuran1941}` P. Erdős, P. Turán, *On a problem of Sidon in additive number theory, and on some related problems*, J. London Math. Soc. 16 (1941), 212–215.

Verified. DOI 10.1112/jlms/s1-16.4.212. Received 17 July 1941, published October 1941. (Addendum published in JLMS 19 (1944), 208 — may be worth citing if completeness is a concern, but the 1941 paper alone is the standard reference and is what the paper invokes.)

### 1.15 Lindström 1969 — VERIFIED

`\bibitem{Lindstrom1969}` B. Lindström, *An inequality for B₂-sequences*, J. Combin. Theory 6 (1969), 211–212.

Verified.

### 1.16 Razborov–Rudich 1997 — VERIFIED

`\bibitem{RazborovRudich1997}` A. Razborov, S. Rudich, *Natural proofs*, J. Comput. System Sci. 55 (1997), no. 1, part 1, 24–35.

Verified. August 1997 issue. Gödel-Prize-winning paper.

### 1.17 Aaronson–Wigderson 2008 — VERIFIED (with a venue subtlety)

`\bibitem{AaronsonWigderson2008}` S. Aaronson, A. Wigderson, *Algebrization: a new barrier in complexity theory*, ACM Trans. Comput. Theory 1 (2009), Article 2, 54 pp.

Verified. Citation date "2008" in the bibkey is when the FOCS/conference version appeared (or could be referring to the arxiv preprint year); the journal publication is 2009 (vol 1, no. 1, Article 2). The paper writes "2008" as the bibkey but "(2009)" in the citation body — that's consistent with citing the journal version. Minor: the bibkey name and the body year could be unified to `AaronsonWigderson2009`, but this is purely cosmetic.

### 1.18 Bloom–Sisask 2020 (Bloom2021 in bibkey) — VERIFIED with caveats

`\bibitem{Bloom2021}` T.F. Bloom, O. Sisask, *Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions*, arXiv:2007.03528 (2020); subsequent restriction-style refinements in the same kernel.

Verified that arXiv 2007.03528 (July 2020) is the Bloom–Sisask Roth-bound paper. Published version: T. F. Bloom and O. Sisask, *The Kelley–Meka bounds for sets free of three-term arithmetic progressions* (this is a follow-up; the original 2020 paper has a different title and an evolving "restriction style" line). The bibkey is `Bloom2021` despite the paper being 2020 — a minor inconsistency. More serious: the paper cites this work as if it directly addresses **Sidon-set restriction estimates**, but Bloom–Sisask 2020 is on Roth's theorem (3-APs), not on Sidon. The sentence in §1.2 — "Bloom–Sisask restriction-style refinements use higher Fourier energies" — is essentially correct *as a methodological pointer*, but a Sidon-bound reader will expect the Sidon-specific restriction work (e.g., O'Bryant 2010, Cilleruelo restriction style, Bloom 2024). Consider adding a Sidon-specific restriction citation or clarifying that the Bloom–Sisask kernel is invoked as a method-class pointer.

**Minor**: also unify bibkey and year.

---

### 1.19 Summary table of bibliography findings

| # | bibitem | Status | Severity |
|---|---------|--------|----------|
| 1 | BloomGolomb1977 | OK | — |
| 2 | Cilleruelo2010 | Volume/year wrong (Integers 0/2000, not 10/2010) | **Revision required** |
| 3 | ErdosKo1955 | **No such paper exists** | **BLOCKING** |
| 4 | BaloghFurediRoy2021 | OK (could add AMM journal venue) | minor |
| 5 | Bloom2021 (Bloom–Sisask 2020) | Bibkey year wrong; Sidon vs Roth context is a stretch | minor |
| 6 | CarterHunterOBryant2023 | OK; verify "J." vs "D." Carter | cosmetic |
| 7 | OrtegaPrendiville2021 | OK; verify "J. M." vs "M." Ortega | cosmetic |
| 8 | TaoVu2006 | OK | — |
| 9 | OBryant2004 | OK | — |
| 10 | SkienaSmithLemke1990 | OK | — |
| 11 | GrimmBaake2007 | OK | — |
| 12 | BoseChowla1962 | OK | — |
| 13 | Singer1938 | OK | — |
| 14 | Sidon1932 | OK | — |
| 15 | ErdosTuran1941 | OK | — |
| 16 | Lindstrom1969 | OK | — |
| 17 | RazborovRudich1997 | OK | — |
| 18 | AaronsonWigderson2008 | OK (bibkey vs body year inconsistent) | cosmetic |

---

## Part 2 — Strategy consistency

### 2.1 Title vs content

Title: *Gap-sequence invariants of Sidon sets: an order-sensitive escape from autocorrelation that cannot match Lindström*.

- **"Escape from autocorrelation"**: delivered by Theorem 3.1 (M_2, m_6, m_8, G_k all distinguish the Bloom–Golomb homometric pair). VERIFIED.
- **"Cannot match Lindström"**: delivered by Theorem 4.4 (M_2 yields only k = O(N^{2/3}), strictly weaker than Erdős–Turán's √(2N), let alone Lindström's √N + N^{1/4}). VERIFIED arithmetically.

Both halves of the title are delivered.

**Strategy comment**: the title says "cannot match Lindström", but the main theorem is even stronger — it cannot match Erdős–Turán. The abstract correctly says "strictly weaker than the Erdős–Turán bound", but the title underplays the result by phrasing the negative direction at the Lindström level only. Strategic suggestion: either keep the title (it's compatible with the result a fortiori) or sharpen to "...cannot match even Erdős–Turán" for accuracy. **Not blocking** — the title is technically correct, just modest.

### 2.2 "By direct computation" claims — script provided?

**Status**: NOT PROVIDED in the paper. Remark 5.6 (`rem:reproducibility`) says "A self-contained script reproducing Table 5.1 is available from the author" and the Acknowledgements say "verification script is available from the author".

For a paper whose Theorem 3.1 and Table 5.1 are essentially *purely* numerical claims, **a reviewer at Integers will almost certainly ask for the script** to be included (either as Appendix A or attached as supplementary material). The meta.md flags this. R4 recommends inlining as Appendix A.

To support this review, I wrote and executed a script (saved as `/tmp/verify_paper_m.py` and `/tmp/verify_bose_chowla.py`) that reproduces both Theorem 3.1 and Table 5.1 in exact integer/rational arithmetic. Findings below.

### 2.3 Theorem 3.1 numerical claims — re-derived

| Claim | Paper value | My value | Match? |
|-------|-------------|----------|--------|
| Sidon-homometric pair: D_A = D_B | ✓ | ✓ | YES |
| M_2(A) | 94 | 94 | **YES** |
| M_2(B) | 82 | 82 | **YES** |
| G_k(A) = {1,2,3,4,8} | ✓ | {1,2,3,4,8} | YES |
| G_k(B) = {1,2,4,5,6} | ✓ | {1,2,4,5,6} | YES |
| m_4(A) = m_4(B) (factors through r) | 177970/9 | 177970/9 (both) | YES |
| m_6(A) ≠ m_6(B) | (inequality) | (inequality holds) | YES |
| m_6(A) exact rational | 14977552/9 | **404393894/243** | **NO** |
| m_6(B) exact rational | 16086352/9 | **434331494/243** | **NO** |
| m_6(A) decimal | 1664172.40repeating(40) | 1664172.40329... | **NO (paper wrong)** |
| m_6(B) decimal | 1787372.40repeating(40) | 1787372.40329... | **NO (paper wrong)** |
| m_8(A) ≠ m_8(B) | (inequality) | (inequality holds) | YES |
| m_8(A) decimal | 154198243.21… | 154198243.214… | YES |
| m_8(B) decimal | 182561620.99… | 182561620.992… | YES |
| p_3(A') centered | 21892/27 | **6584/9 = 19752/27** | **NO** |
| p_3(B') centered | 23461/27 | **7024/9 = 21072/27** | **NO** |

**Errors found in proof of Theorem 3.1 (line 366–371)**:

(a) Statement "with mean $\bar s = 46/6 = 23/3$ for both sets": **wrong**. sum(B) = 0+1+3+8+14+18 = **44**, not 46. So $\bar s_B = 22/3$. Fortunately m_2 and m_4 are equal anyway (because the homometric property forces equality of these even moments via Lemma 4.4's identity), but the claim "for both sets" mis-states the means.

(b) Rationals "$m_6(A) = 14977552/9 \ne 16086352/9 = m_6(B)$": **wrong rationals**. Correct values are 404393894/243 and 434331494/243. Note these have denominator 243 = 3⁵, not 9, because $m_6$ involves the sixth power of a quantity with denominator 3.

(c) Decimal "$1\,664\,172.\overline{40}$": **wrong decimal**. The decimal is 1664172.403292... (the digits 403292181069588477366255144 repeating after period 81 — the repetend is long), not 1664172.40repeating(40).

(d) p_3 values "21892/27" and "23461/27": **wrong rationals**. Correct centered p_3 values are 6584/9 and 7024/9. The paper's value 21892/27 ≈ 810.8 vs the correct value 731.6 — a substantial discrepancy. The argument "the $p_3^2$ contributions to $m_6$ differ" is still correct in spirit (p_3(A) ≠ p_3(B) is true), but the numbers cited are wrong.

**Net effect**: All the *qualitative* conclusions of Theorem 3.1 (M_2 differs, G_k differs, m_4 equal, m_6 and m_8 differ) are **correct**. But the explicit rational and decimal values displayed in the proof contain four numerical errors. **These must be corrected before submission**, especially because the paper bills itself as "the computation of the gap-moment discrepancy on the 49-year-old pair" — the very claim whose numbers are wrong is the headline contribution.

### 2.4 Theorem 4.4 vs Erdős–Turán comparison — verified

- Combining $M_2 \ge (k-1)k(2k-1)/6$ and $M_2 \le N^2$ gives $k^3 \le 3N^2(1 + O(1/k))$, so $k \le (3N^2)^{1/3} + O(1)$. **Verified arithmetically.**
- Comparison: $(3N^2)^{1/3} > \sqrt{2N}$ iff $3N^2 > (2N)^{3/2}$ iff $9N^4 > 8N^3$ iff $N > 8/9$. So strictly for **all integer $N \ge 1$**, the M_2 bound is strictly weaker. **Verified.**
- The paper's "for $N \ge 8$, $(3N^2)^{1/3} > \sqrt{2N}$" is over-cautious — the inequality is strict for $N \ge 1$. Not blocking; the "$N \ge 8$" claim is still true (just weaker than what holds).
- Lemma 4.6 (no-upper) uses Mian–Chowla-plus-outlier with $T_{k-1} \subset [0, c(k-1)^3]$. For $k = o(\sqrt N)$ this gives $M_2 \ge (1-o(1))N^2$. **Construction is valid** — the existence of Mian–Chowla sets with $t_{k-1} \le c k^3$ is classical (in fact $t_{k-1} \asymp k^3$ for the Mian–Chowla greedy set).
- Remark 4.7's discussion of (C2) and (C3) is correct: (C2) gives $\sqrt{3N/2}$, weaker than $\sqrt{2N}$ by constant factor.

Theorem 4.4 proof is **logically sound and verified**.

### 2.5 Bose–Chowla Table 5.1 — verified (after lex-convention is pinned down)

Direct verification of all 10 rows of Table 5.1 (`/tmp/verify_bose_chowla.py`):

| p | k | N | Paper M_2 | My M_2 | Match? | Paper M_2/N^{1.5} | My M_2/N^{1.5} | Paper CS | My CS |
|---|---|---|-----------|--------|--------|-------------------|-----------------|----------|-------|
| 3 | 3 | 8 | 26 | 26 | YES | 1.149 | 1.149 | 1.444 | 1.444 |
| 5 | 5 | 24 | 102 | 102 | YES | 0.867 | 0.868 | 1.594 | 1.594 |
| 7 | 7 | 48 | 226 | 226 | YES | 0.680 | 0.680 | 1.507 | 1.507 |
| 11 | 11 | 120 | 2242 | 2242 | YES | 1.705 | 1.706 | 1.666 | 1.666 |
| 13 | 13 | 168 | 1633 | 1633 | YES | 0.750 | 0.750 | 1.591 | 1.590 |
| 17 | 17 | 288 | 8664 | 8664 | YES | 1.773 | 1.773 | 1.874 | 1.874 |
| 19 | 19 | 360 | 11592 | 11592 | YES | 1.697 | 1.697 | 1.703 | 1.703 |
| 23 | 23 | 528 | 15505 | 15505 | YES | 1.278 | 1.278 | 1.786 | 1.786 |
| 29 | 29 | 840 | 39501 | 39501 | YES | 1.622 | 1.623 | 1.768 | 1.768 |
| 31 | 31 | 960 | 48677 | 48677 | YES | 1.637 | 1.637 | 1.722 | 1.722 |

All 10 M_2 values exact; ratios match to within 0.001 (rounding). **Table 5.1 is fully reproducible.**

Sidon property verified for all 10 sets (both as cyclic sets mod $p^2-1$ and as integer Sidon sets in $[0, p^2-2]$).

**Reproducibility note**: The match required a precise interpretation of "canonical lift". The paper says "the primitive root with smallest lexicographic representation". I implemented this as: enumerate (a, b) for elements $a + bx \in \F_{p^2} = \F_p[x]/(x^2 - r)$ in lex order with the **a-coordinate first** (i.e., (0,1), (0,2), ..., (0,p-1), (1,0), (1,1), ...) and take the first primitive root. With this convention, all 10 rows match.

When I initially tried the reverse lex (b first), the values disagreed at p = 13, 17, 29, 31 — confirming that the convention matters. **Strategic recommendation**: the paper should either (i) state explicitly that the lex is "by a-coordinate first" (one extra sentence), or (ii) provide the script as an appendix (which moots the ambiguity). For Integers submission, both are advisable.

### 2.6 Conjecture 6.1 modesty check

The conjecture says: every shift-invariant Sidon invariant *polynomial in the gap sequence* with coefficients independent of the enumeration of $S$, used as a stand-alone constraint, gives a size bound $\le O(\sqrt{2N})$.

This is appropriately **labelled as a conjecture** and Question 7.4 explicitly asks for its formalisation. The "polynomial-in-gap" language is unclear (the paper acknowledges this in 7.4: "perhaps under a precise formalisation of...") — but the modesty is correct. **Acceptable as a conjecture.**

The Razborov–Rudich / Aaronson–Wigderson analogy is appropriately modest: "we do not claim a Razborov–Rudich-style barrier..." with the analogy used only as a meta-pointer. The complexity-theory comparison is not over-claimed. **Strategy correct.**

---

## Part 3 — Other strategic and editorial findings

### 3.1 Companion paper reference (PaperA)

`\bibitem{PaperA}` L. Chang, *An explicit cube-count formula for integer Sidon sets ... (companion note 2026; manuscript in preparation).*

This is a self-citation to an unpublished/in-preparation paper. The text in §3.4 quotes results from it ($T_k(S) = n + k n(n-1)$ identity, $U^3$ disagreement at $N \in \{41, 43\}$). For Integers submission, this is acceptable if:
- Paper A is also being submitted (or arXived) by the time of submission; cite the arXiv id.
- Or the relevant identity/observation is moved inline as a remark, removing the need for the citation.

**Strategic recommendation**: confirm Paper A's arXiv status; if not yet on arXiv, inline the result instead. The meta.md item "Verify the companion-paper reference (Paper A) is properly named once Paper A is finalised" is consistent.

### 3.2 "Cilleruelo published 'Gaps in Dense Sidon Sets' there as Integers 10 (2010), A11" (meta.md)

This drives the submission-venue rationale ("Integers is the closest prior-art section type"). Two issues:
- The factual year is 2000, not 2010 (as noted above).
- The choice of Integers as venue remains sensible — Integers has published Sidon-gap work — but the year correction matters when justifying the venue.

The meta.md needs the date correction.

### 3.3 Definition of $S_{BC}(p)$ — Definition 5.1

The paper's Definition 5.1 writes $S_{\mathrm{BC}}(p) := \{ \log_\theta(\theta + a) \bmod (p^2 - 1) : a \in \F_p \}$. The exponent operand is $\theta + a$ where $\theta$ is described as "a fixed primitive root", and then in §5.2 the canonical choice is described as "discrete logs of $x + a$". **The definition and the implementation are inconsistent**: Definition 5.1 uses $\theta + a$ (theta plus a), but the implementation (and standard Bose–Chowla in the literature) uses $x + a$ where $x$ is the formal indeterminate of $\F_{p^2} = \F_p[x]/(x^2 - r)$ — this is the Bose–Chowla 1962 prescription. These are different sets in general!

Verifying: in my code, I used $S = \{\log_\theta(x + a) : a \in \F_p\}$ with $x = (0, 1)$, and got all 10 Table 5.1 values. So the **implementation matches the §5.2 description (using $x$), not the §5.1 definition (using $\theta$).** The Definition 5.1 has a typo: it should be $\log_\theta(x + a)$ (with $x$, not $\theta$).

**Editorial fix**: in Definition 5.1, replace "$\theta + a$" with "$x + a$" (or define both $\theta$ and $x$ separately and clarify which one appears in the log argument). This is small but matters for a definition.

### 3.4 Mass density / clutter in §3.4

The "Comparison with Erdős–Ko 1955" subsection is the only place where the fabricated reference is invoked. Removing it (and rewriting the L²-vs-gap-moment contrast through Erdős–Turán + Lindström + Bloom–Sisask) would cleanly resolve item 1.3 and improve the discussion.

### 3.5 Acknowledgements line "LLM-assisted exploration"

This is a transparency disclosure that some venues encourage. Integers' style for LLM disclosures is not codified; the current wording is reasonable.

### 3.6 Page-13 paper claim "ratio fluctuating in $[0.68, 1.77]$"

Verified: my values are 0.680 (p=7), 1.773 (p=17), with min/max in $[0.680, 1.773]$. The paper's $[0.68, 1.77]$ is correct (rounded to 2 dp). The Cauchy–Schwarz saturation $[1.44, 1.88]$ is also correct (my 1.444 to 1.874).

---

## Summary of required actions before submission

**BLOCKING**:

1. **Remove or correct `\bibitem{ErdosKo1955}`**: no such paper exists. Replace the §3.4 discussion's reliance on this citation by routing the L²-autocorrelation contrast through Erdős–Turán 1941, Lindström 1969, or Bloom–Sisask 2020 (all already in the bibliography).

**REVISION REQUIRED**:

2. **Fix Cilleruelo citation**: change "Integers 10 (2010), A11, 117–123" to "Integers 0 (2000), A11, 6 pp." in both paper.tex and meta.md.

3. **Fix Theorem 3.1 proof arithmetic**:
   - Mean of B is 22/3, not 23/3. Either drop the "for both sets" claim or compute means separately.
   - $m_6(A) = 404393894/243$, $m_6(B) = 434331494/243$ (not 14977552/9 and 16086352/9).
   - $m_6(A)$ decimal is 1664172.40329…, not 1664172.40-repeating-40 (paper's overline notation is wrong).
   - Centered $p_3(A) = 6584/9$, $p_3(B) = 7024/9$ (not 21892/27 and 23461/27).

4. **Fix Definition 5.1**: replace "$\log_\theta(\theta + a)$" with "$\log_\theta(x + a)$" (where $x$ is the formal indeterminate of $\F_p[x]/(x^2 - r)$).

5. **Pin down "canonical lift" in §5.2**: explicitly state the (a-coordinate-first) lex convention for selecting the primitive root, OR include the verification script as Appendix A.

**MINOR / COSMETIC**:

6. Check author initials: "J. Carter" (D. Carter on arXiv?); "J. M. Ortega" (M. Ortega on arXiv?).
7. Title may be sharpened to "...cannot match even Erdős–Turán" for accuracy (currently understates by saying Lindström).
8. Bibkey `Bloom2021` cites a 2020 paper; unify year. The cited Bloom–Sisask work is on Roth, not Sidon — clarify the method-pointer context.
9. Theorem 4.4 proof says "for $N \ge 8$"; could weaken to "for $N \ge 1$" (the inequality holds for all $N \ge 1$).
10. PaperA: confirm arXiv id or inline the result.

---

## On the 80% Phase 2 novelty claim (meta.md)

The novelty breakdown (20% folklore + 45% generalisation-plus-example + 35% novel naming) is appropriately self-critical. The Bose–Chowla $M_2$ table is genuinely new in computed form (no prior published instance found in the surveyed Sidon literature). The Theorem 3.1 gap-moment-on-Bloom–Golomb computation is new (the 1977 pair is well-known but the gap-moment discrepancy has not been computed in print, per author's framing and my own checking — I did not find this in O'Bryant's annotated bibliography or in the Cilleruelo gap-paper). The negative Theorem 4.4 is at folklore-plus-explicit-formalisation level.

The overall package is **publishable subject to the corrections above**. The corrections do not affect the architecture or main results, only the bibliographic and proof-arithmetic surface.

---

## VERDICT

**REVISIONS REQUIRED (with one BLOCKING reference issue)**.

- **Blocking**: Erdős–Ko 1955 citation does not refer to any extant paper. This must be removed or replaced before any submission, on publication-ethics grounds.
- **Revision-required (factual)**: Cilleruelo venue (year/volume); m_6/p_3 rational forms and the m_6 decimal in Theorem 3.1 proof; Definition 5.1 $\theta$-vs-$x$ typo; mean-of-B mis-statement; canonical-lift convention pin-down.
- **Strategy**: Title delivers both halves. Theorem 3.1 numerical claims (M_2, G_k, m_2 equality, m_4 equality, m_6/m_8 inequalities, M_8 decimals) verified. Table 5.1 fully reproduced. Theorem 4.4 proof sound. Conjecture 6.1 appropriately modest.
- **Recommendation**: After the bibliographic and arithmetic corrections, the paper is publication-worthy at the Integers (or Discrete Math) level. Recommend inclusion of the verification script as an appendix to forestall reviewer reproducibility requests.

End of R4 review.
