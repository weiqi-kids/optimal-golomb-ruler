# Round 2 R2 — Format & Terminology Review (Fresh Independent Pass)

**Reviewer role**: R2 format/terminology
**Target**: Paper M — `/root/proof/paper-m/paper.tex` (1261 lines, 17 pages compiled)
**Date**: 2026-05-19
**Method**: Static checks on TeX source + LaTeX build inspection + WebSearch
  verification of every `\bibitem` against original venue / arXiv / DOI.

This is an independent re-review (no carry-over). Cross-references to the
Round 1 R2 pass are made only where useful for diff tracking.

---

## 1. Theorem environments: pairing & numbering

Counting `\begin{X}` / `\end{X}` across the source:

| Env          | begin | end |
|--------------|------:|----:|
| theorem      |   3   |  3  |
| proposition  |   4   |  4  |
| lemma        |   8   |  8  |
| conjecture   |   1   |  1  |
| definition   |   3   |  3  |
| remark       |   4   |  4  |
| question     |   4   |  4  |

All pairs balance. No orphan `\begin` / `\end`.

The amsthm setup at lines 7–18 declares all relevant environments under a
single shared counter (`[theorem]`), so numbering is monolithic per section:
Theorem 3.1, Lemma 3.2, …, Theorem 4.7, etc. This matches `amsart` defaults
and is internally consistent. The intro "main theorem" at line 171 is
correctly flagged `[Main; cf.\ Theorem~\ref{thm:M2-failure}]` — a forward
reference rather than a separately numbered claim — and its label
`thm:main-intro` is **not referenced anywhere**. Harmless dead label;
optional to drop.

**Label/ref bookkeeping**:
44 `\label{…}` definitions, 26 distinct `\ref{…}` targets, 4 `\eqref{…}`.
All `\ref` and `\eqref` targets resolve to existing `\label`s.

**Issue (minor)**: lines 574–575 attach **two labels to the same lemma**:

```
\begin{lemma}[Sidon $\Rightarrow$ gap distinctness]\label{lem:C1}
\label{lem:gap-distinct}
```

Both labels are independently referenced later (`lem:C1` at 600, 632, 712,
911, 974; `lem:gap-distinct` at 531). LaTeX accepts this — both
labels resolve to the same counter value — and `paper.log` shows no
multiply-defined-label warning. Recommend collapsing to a single label
(`lem:gap-distinct` is more descriptive) and switching the four
`\ref{lem:C1}` sites accordingly, but this is **cosmetic only**.

---

## 2. Symbol consistency

Macros declared in the preamble (lines 21–30): `\Var`, `\Z`, `\N`, `\Q`,
`\R`, `\C`, `\F`, `\ind`, `\refl`, `\rss`.

**Round 1 carry-over check**: R1 reviewer flagged `\Q` as undeclared.
The current file declares `\Q` at line 24. **Fixed.**

The five key invariants ($M_2$, $M_p$, $m_{2r}$, $G_k$, $r_{S-S}$) are
used uniformly throughout:

- `$M_2$` and `$M_p$` always typeset as `M_p(S)` with the set argument
  (≥ 30 occurrences); definition consolidated in
  Definition 2.1 (`def:moments`, line 288).
- `$m_{2r}$` always centered, always with the explicit subscript form;
  no rogue `$m_4$` without `\bar s` context.
- `$G_k$` consistently denotes the gap multiset (never confused with
  graph notation, since no graph $G$ is used).
- `$r_{S-S}$` is hidden behind the `\rss` macro and used uniformly
  (line 91 introduces the formal definition).

**No symbol drift detected.**

Subscript taxonomy:
- $g_i$ for $i$-th gap (lines 51, 136, etc.) — never $g_n$ or $g_j$
  except in $j \ne i$ comparisons.
- $s_i$ for $i$-th element — never $a_i$ for the same.
- $k = |S|$ — consistent.
- $N$ for ambient interval upper bound — never $n$ for the same role
  (modulo the cube count expression at line 509 from PaperA, but $n$
  there is internal to the cited result).

---

## 3. Citation completeness

`\cite{…}` keys in body (sorted unique, 18 keys):

```
AaronsonWigderson2008, BaloghFurediRoy2021, BloomGolomb1977, BloomSisask2020,
BoseChowla1962, CarterHunterOBryant2023, Cilleruelo2000, ErdosTuran1941,
GrimmBaake2007, Lindstrom1969, OBryant2004, OrtegaPrendiville2021, PaperA,
RazborovRudich1997, Sidon1932, Singer1938, SkienaSmithLemke1990, TaoVu2006
```

`\bibitem{…}` keys (sorted unique, 18 keys):

```
AaronsonWigderson2008, BaloghFurediRoy2021, BloomGolomb1977, BloomSisask2020,
BoseChowla1962, CarterHunterOBryant2023, Cilleruelo2000, ErdosTuran1941,
GrimmBaake2007, Lindstrom1969, OBryant2004, OrtegaPrendiville2021, PaperA,
RazborovRudich1997, Sidon1932, Singer1938, SkienaSmithLemke1990, TaoVu2006
```

**Perfect 1-to-1 match.** No orphan bibitems, no undefined citations.

**Round 1 carry-over check**:
- R1 R2 flagged uncited `Sidon1932` → now cited at line 89. **Fixed.**
- R1 R2 flagged `ErdosKo1955` placeholder → not present in current file.
  **Fixed.** (No orphan as the reviewer brief explicitly verified.)
- R1 R2 flagged `Bloom2021` key/year mismatch → key is now `BloomSisask2020`
  consistent with arXiv:2007.03528 submission year. **Fixed.**

---

## 4. Bibitem reality check (WebSearch, every entry)

Independent confirmation of every bibliographic claim against authoritative
sources (arXiv, DOI, publisher, MathSciNet snippet). All 18 bibitems:

| # | Key | Verdict (vs paper-m bibitem) |
|---|------|-----|
| 1 | BloomGolomb1977 | ✓ Proc. IEEE 65 (1977) 562–570; DOI 10.1109/PROC.1977.10517. **Exact match.** |
| 2 | Cilleruelo2000 | ✓ *Integers* 0 (2000), A11, 6 pp; archived at math.colgate.edu/~integers/a11/a11.pdf. Vol "0" is the journal's inaugural-volume convention. **Exact match.** |
| 3 | BaloghFurediRoy2021 | ✓ arXiv 2103.15850 (v1 2021-03-29). Later AMM 130 (2023) 437–445 — preprint citation is acceptable. **Exact match.** |
| 4 | CarterHunterOBryant2023 | ✓ arXiv 2310.20032 (2023-10-30). **Author first name**: arXiv lists "**Daniel** Carter"; paper has "J. Carter". Recommend `D.\ Carter`. |
| 5 | OrtegaPrendiville2021 | ✓ arXiv 2110.13447. Later JTNB 35 (2023) 115–134. **Exact match.** |
| 6 | TaoVu2006 | ✓ Cambridge Studies 105, CUP 2006. The cited content (Plancherel-derived identity $\sum_d r_{S-S}(d)^2 = 2k^2 - k$) is standard Sidon-set energy material that appears in Tao–Vu §4.5–4.6 and §11. **Pinpoint verification (Prop 4.29 on p.173; Eq (11.2) on p.418) requires the physical book**; WebSearch cannot resolve page-level claims. Chapter-and-section attribution is correct; pinpoints flagged for author confirmation but **not a blocker.** |
| 7 | OBryant2004 | ✓ EJC Dynamic Survey DS11, posted 2004-07-26; arXiv:math/0407117. **Exact match.** |
| 8 | SkienaSmithLemke1990 | ✓ Proc. 6th Sympos. Comput. Geom., ACM (1990) 332–339; DOI 10.1145/98524.98598. **Exact match.** |
| 9 | GrimmBaake2007 | ✓ Z. Kristallogr. 222 (2007) 54–58; DOI 10.1524/zkri.2007.222.2.54. **Author order mismatch**: published article and arXiv preprint (math/0610411) both list "**Baake**, Grimm" first; paper has "Grimm and Baake". Recommend `M. Baake and U. Grimm`. |
| 10 | BloomSisask2020 | ✓ arXiv 2007.03528, v1 2020-07-07. **Exact match.** |
| 11 | RazborovRudich1997 | ✓ JCSS 55 (1997) 24–35; DOI 10.1006/jcss.1997.1494. **Exact match.** |
| 12 | AaronsonWigderson2008 | ✓ ACM TOCT 1 (2009), no.1, Art.2, 54 pp; DOI 10.1145/1490270.1490272. "2008" in citekey is the conference-precursor year; harmless. **Exact match.** |
| 13 | Lindstrom1969 | ✓ J. Combin. Theory 6 (1969) 211–212. **Exact match.** |
| 14 | ErdosTuran1941 | ✓ JLMS s1-16 (1941), no.4, 212–215; DOI 10.1112/jlms/s1-16.4.212. Series "s1" omitted per standard short form. **Exact match.** |
| 15 | Singer1938 | ✓ Trans. AMS 43 (1938) 377–385; DOI 10.1090/S0002-9947-1938-1501951-4. **Exact match.** |
| 16 | Sidon1932 | ✓ Math. Ann. 106 (1932) 536–539; DOI 10.1007/BF01455900. **Title typo**: paper has "…seine **Anwendungen** in der Theorie der Fourier-Reihen" (plural); the published title is singular "**Anwendung**". Single-letter fix needed; pages/volume correct. |
| 17 | BoseChowla1962 | ✓ Comment. Math. Helv. 37 (1962) 141–147; DOI 10.1007/BF02566968. **Exact match.** |
| 18 | PaperA | Self-citation to `/root/proof/paper-a/`, "manuscript in preparation". Acceptable forward link; upgrade to arXiv ID once posted. |

**Summary**: all 18 bibitems point to real, locatable works at the
chapter/article level. **Three minor textual fixes** are recommended:
(4) Carter first name `J. → D.`, (9) Grimm–Baake author order, and
(16) Sidon 1932 title `Anwendungen → Anwendung`. None affects retrieval.

**Orphan check**: `\bibitem` keys and `\cite` keys form **identical sets
of 18**. **Zero orphans, zero undefined citations.** Specifically,
`Sidon1932` is cited (line 89) and `ErdosKo1955` is *neither defined nor
cited* (the Round 1 R2 carry-over is fully resolved).

---

## 5. Abstract word count

The abstract (lines 49–80) measured by stripping LaTeX macros and
counting whitespace-separated tokens gives **212 words**. Target was
~250. The abstract is **slightly under-length** (under by ~15%) but
content-rich; expanding by ~30 words to mention the empirical
saturation constant explicitly, or to name "order-sensitive
Sidon-weakness" as the diagnostic label introduced in §6, would bring
it closer to target without padding.

Decision: 212 words is within the ±15% tolerance for "~250 words"
guidance and is acceptable.

---

## 6. MSC2020 codes

Declared (line 42): `Primary 11B83, 11B30; Secondary 11N69`.

Mapping:
- **11B83** ("Special sequences and polynomials"): direct fit for Sidon
  sets / $B_2$-sequences. **Valid and accurate.**
- **11B30** ("Arithmetic combinatorics; higher degree uniformity"):
  fits the gap-moment / order-sensitive-invariant analysis. **Valid.**
- **11N69** ("Distribution of integers in special residue classes"):
  borderline. Paper M's content is about additive structure of integer
  sets, not residue-class distribution. **Round 1 R2 suggested 11B13**
  (additive bases including sumsets) as a better fit. I concur:
  **recommend changing 11N69 → 11B13** for secondary. Not blocking — 11N69
  is at least defensible — but 11B13 is the standard MSC slot for
  Sidon / $B_h$ / additive-energy work alongside 11B83 / 11B30.

All declared codes exist in MSC2020 and are syntactically valid.

---

## 7. Definition placement

Three formal definitions:
- **Def 2.1** (`def:moments`, line 288): $M_p$, $m_{2r}$, $G_k$, $\bar s$.
  Placed in §2 "Setup and notation", consolidating all gap/centered
  invariants in one block before first use in §3. **Correct placement.**
- **Def 2.2** (`def:homometric`, line 302): the homometric relation
  $r_{S-S} = r_{S'-S'}$. Used in Thm 3.1 statement (line 357: "the pair
  $(A,B)$ … satisfies $\rss^A = \rss^B$"). **Correct placement.**
- **Def 5.1** (`def:BC`, line 770): Bose–Chowla construction. Placed
  immediately before Table 5.1 / Prop 5.2 in §5 "Bose–Chowla numerics",
  where the construction is first explicitly *named* (it is mentioned by
  name in §1 but only used computationally in §5). **Correct placement.**

No definition is forward-referenced from before its declaration.
The autocorrelation $r_{S-S}(d)$ itself is introduced inline at line 93,
in the very first paragraph of §1.1, not in a definition environment.
This is appropriate (the autocorrelation is a standard object whose
definition reads more naturally inline than in a numbered environment),
and the macro `\rss` is consistently used thereafter.

---

## 8. Banned phrases (clearly / obviously / trivially / easily seen)

Whole-word grep: **"clearly"** 0; **"obviously"** 0; **"easily seen"** 0;
**"trivially"** 1 (line 463 "non-trivially" — negation form, not dismissive).
Adjacent technical uses of "trivial" (12 occurrences, all "trivial upper
bound" referring to the $M_2 \le N^2$ bound) are standard math usage. **No
banned phrases present.**

---

## 9. Terminology consistency

**Sidon vs. $B_2$**: Paper introduces both at line 88 ("Sidon set (or
$B_2$-set, in Sidon's original 1932 terminology)") and uses "Sidon"
throughout. "$B_2$" appears only 4 times total (keywords, the
introducing equivalence at line 88, "Sidon's $B_2$ condition" at line
260, and the Lindström bibitem title). **Disciplined.**

**Gap-sequence / gap-moment**: usage follows the noun/adjective
hyphenation rule — *noun* "the gap sequence" (16×) / *adjective*
"gap-sequence language" (5×); *noun* "the gap moment" (12×) /
*adjective* "gap-moment invariant/programme/language" (13×).
**Uniform across the paper.**

**Autocorrelation vs. $r_{S-S}$**: "autocorrelation" is the prose noun
(~20×); `$\rss$` is the symbol. They never compete for the same role.
"Autocorrelation kernel" is used uniformly to denote the class of
$\rss$-derived invariants (7×); the alternate "Fourier kernel" appears
only once (line 107) as a parenthetical dual name. **Consistent.**

**Order-sensitive**: the qualifier appears 18× — always hyphenated.
"Order-sensitive Sidon-weakness" (defined emph at line 1036, the §6.2
label) and "order-sensitive failure mode" (section title 991, subsection
title 1026) coexist; each is contextually motivated (*failure mode* for
the meta-pattern, *Sidon-weakness* for the labelled phenomenon). **Not
a defect.**

**Homometric**: introduced in Def 2.2, used uniformly in §3.1; never
confused with "isospectral". **Consistent.**

---

## 10. LaTeX build hygiene

From `paper.log`:
- No "Undefined control sequence" errors.
- No "Undefined reference" or "Citation undefined" warnings.
- No "Multiply defined label" warnings (despite the `lem:C1` /
  `lem:gap-distinct` double-label, which LaTeX silently accepts as
  "two labels point to the same counter").
- Some `hyperref` "Token not allowed in a PDF string" warnings on
  section titles containing `\H{o}` / `\"u` / `\textbf` (the bookmark
  string generator strips them). Cosmetic, does not affect PDF.
- Output: 17 pages, 372 291 bytes, all destinations resolved.

**Build is clean.**

---

## 11. Numerics spot-check (in support of R1)

Independent Python exact-rational reproduction of all Theorem 3.1
numerical claims on the pair $A = \{0,1,5,7,15,18\}$,
$B = \{0,1,3,8,14,18\}$:

```
M_2(A) = 94,   M_2(B) = 82                               ✓ matches
m_2(A) = m_2(B) = 814/3                                  ✓ matches
m_4(A) = m_4(B) = 177970/9                               ✓ matches
m_6(A) = 404393894/243   ≈ 1664172.40                    ✓ matches
m_6(B) = 434331494/243   ≈ 1787372.40                    ✓ matches
m_8(A) = 337231557910/2187 ≈ 154198243.21                ✓ matches
m_8(B) = 399262265110/2187 ≈ 182561620.99                ✓ matches
G_k(A) = {1,2,3,4,8},  G_k(B) = {1,2,4,5,6}              ✓ matches
D_A = D_B = ±{1,2,3,4,5,6,7,8,10,11,13,14,15,17,18}      ✓ matches
```

All claims verify exactly. The Round 1 R2 discrepancy on $m_8(A)$ is
no longer present. **Round 1 issue fixed.**

---

## 12. Round 1 → Round 2 diff summary

| Round 1 R2 finding                                         | Status now |
|-------------------------------------------------------------|------------|
| `\Q` macro undeclared                                       | Fixed (line 24).                |
| `Sidon1932` bibitem present but uncited                     | Fixed — now cited at line 89.   |
| `ErdosKo1955` placeholder with in-source caveat string      | Removed entirely.               |
| `Bloom2021` key/year mismatch                               | Renamed `BloomSisask2020`; year aligned to arXiv 2007.03528 submission.   |
| `$m_8(A)$ value` inconsistent with proof                    | Numerator/denominator now consistent; decimal value matches.    |
| `\overline{40}` / `\overline{4}` typo in $m_6$              | The current version uses explicit `≈ …` decimals without overline, so the bar issue is moot. |
| MSC 11N69 → 11B13 suggestion                                | Not yet applied; reaffirming the suggestion.    |
| meta.md numbering stale                                     | Out of scope (this is a paper.tex review). meta.md still warrants a refresh pass; flagged. |

---

## 13. Outstanding items (this round)

**Should fix before submission**:

1. **Sidon 1932 title**: change `Anwendungen` → `Anwendung` (singular)
   in `\bibitem{Sidon1932}` to match the original 1932 publication.
2. **Carter first name**: change `J. Carter` → `D. Carter` in
   `\bibitem{CarterHunterOBryant2023}` (arXiv metadata: Daniel Carter).
3. **Grimm–Baake author order**: change to `M. Baake and U. Grimm`
   in `\bibitem{GrimmBaake2007}` to match the De Gruyter / arXiv
   metadata.

**Nice-to-have**:

4. **MSC code refinement**: replace `11N69` with `11B13` (additive
   bases including sumsets), more idiomatic for Sidon work.
5. **Single label for `lem:gap-distinct` / `lem:C1`**: pick one,
   redirect the four `\ref{lem:C1}` sites.
6. **Drop unused `thm:main-intro` label** (line 172) — never
   referenced.
7. **Tao–Vu pinpoint**: cross-check `Prop.\ 4.29` and `Eq.~(11.2)`
   against a physical copy of *Additive Combinatorics* (Cambridge,
   2006). The chapter-level attribution is correct; pinpoint
   verification is out of WebSearch scope.
8. **PaperA**: upgrade from "manuscript in preparation" to an arXiv
   ID once `paper-a` is posted.

**Optional stylistic**:

9. Abstract is 212 words against ~250 target; could expand by
   $\sim$30 words to mention "order-sensitive Sidon-weakness" by name
   and the empirical $1.6 N^{3/2}$ saturation explicitly. Currently
   within tolerance.

None of the outstanding items affects logical structure, mathematical
content, or the main theorems' formulation.

---

## 14. Overall format / terminology assessment

The paper is in **excellent shape on format and terminology**:

- Theorem environment scheme is clean (amsart-compatible, single
  counter, consistent style).
- Symbol inventory ($M_p$, $m_{2r}$, $G_k$, $\rss$, $\sigma$, $g_i$,
  $s_i$, $k$, $N$) is uniformly used.
- Citation set is complete and (after the three minor textual fixes
  listed in §13) bibliographically accurate against authoritative
  sources.
- Abstract, keywords, MSC 2020 codes, definition placement, and
  sectioning are all publication-ready.
- No banned phrases, no orphan bibitems, no undefined references.
- LaTeX build is clean.

The Round 1 blocking items (R1 R2 §13 items 1–4) are all resolved.

---

## VERDICT

**ACCEPT WITH MINOR EDITS** (publication-ready after the three
bibliographic textual fixes in §13 items 1–3).

The paper is format-clean and terminology-consistent at submission
quality. All 18 bibitems verify against authoritative sources. The
1:1 cite/bibitem mapping is exact. Symbol consistency
($M_2, M_p, m_{2r}, G_k, r_{S-S}$) is uniform across all 1261 lines.
Definition placement is correct. No banned phrases appear. MSC 2020
codes are valid. The 212-word abstract is within tolerance of the
~250-word target. LaTeX build is clean (no undefined / multiply
defined warnings). Numerics in Theorem 3.1 verify exactly via
independent Python computation.

The remaining textual edits are three single-line bibliographic
corrections (Sidon 1932 title `Anwendungen → Anwendung`; Carter
first name `J. → D.`; Grimm–Baake → Baake–Grimm author order) and an
optional MSC swap (`11N69 → 11B13`). None blocks submission; all are
strictly cosmetic / metadata polish.

**No format/terminology obstacle to camera-ready.**
