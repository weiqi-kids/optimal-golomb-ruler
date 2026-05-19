# Round 2 R2 Format / Terminology Review (Fresh Independent)

**Paper**: `/root/proof/paper-a/paper.tex`
**Reviewer role**: R2 — Format and terminology
**Date**: 2026-05-19
**Mode**: Fresh independent review (no carry-over from prior R2)

---

## 1. Scope

This review verifies, on the freshly read source `paper.tex`:

1. Theorem environment pairing
2. Symbol consistency
3. Citation completeness (`\cite` ↔ `\bibitem` bijection)
4. Abstract word count (target: 100–250)
5. MSC2020 codes validity
6. Keywords count (target: 3–5)
7. Definition placement
8. Banned phrases (`clearly`, `obviously`, `trivially` without justification)
9. Full-text terminology consistency
10. Bibitem reality check (WebSearch verification of every entry)

---

## 2. Theorem-environment pairing

`paper.tex` declares (lines 6–16) the AMS-thm environments:
- `theorem`, `proposition`, `lemma`, `corollary` (plain style)
- `definition`, `remark`, `question` (definition style)

All declared environments share counter `theorem` (so 1.1, 1.2, … run continuously inside each section). No `definition` environments are actually invoked in the body — paragraphs that define terminology use inline `\emph{...}` plus `:=` (e.g., `\emph{Sidon set}` on line 73, `\emph{integer $2^k$-cube in $S$}` on line 92, `\emph{homometric}` on line 247, `\emph{degenerate}` on line 266, `\emph{axial}` on line 267, `\emph{doubling relation}` on line 550). This is conventional `amsart` short-note style and is acceptable.

Begin / end audit (from `grep`):

| Env | begin count | end count | matched |
|---|---|---|---|
| theorem | 2 | 2 | yes |
| lemma | 3 | 3 | yes |
| proof | 3 | 3 | yes |
| remark | 4 | 4 | yes |
| question | 4 | 4 | yes |
| proposition | 0 | 0 | yes |
| corollary | 0 | 0 | yes |
| definition | 0 | 0 | yes |

Both `\begin{theorem}` carry `\label{thm:cube-count}` (line 103) and `\label{thm:cyclic}` (line 170). Both lemmas `lem:parallelogram` (l. 316) and `lem:axial` (l. 333) are referenced (l. 358, l. 476). `lem:subcube-factoring` (l. 502) is referenced l. 540, l. 676, l. 694. All three remarks with labels (`rem:M5-integer` l. 646, `rem:reproducibility` l. 663, scope-remark with no label l. 675) — `rem:M5-integer` referenced l. 588, `rem:reproducibility` referenced l. 468, l. 686. Verdict: clean.

Each `\begin{proof}` is closed; the proof of Theorem 1.1 uses the optional argument `[Proof of Theorem~\ref{thm:cube-count}]` (l. 357) which is the AMS-thm idiom for proofs separated from their statement.

**Pairing result: PASS.**

---

## 3. Symbol consistency

Math operators and shorthands (lines 19–26):
- `\E`, `\Prob`, `\Z`, `\N`, `\R`, `\C`, `\ind`, `\refl`.

Spot checks:
- `\ind` (indicator) used uniformly: `\ind_A`, `\ind_B`, `\ind_S` (l. 58, l. 100, l. 282–285, l. 297, l. 305, l. 493, l. 519). No `1_S` or `\mathbf{1}_S` mixed in.
- `\Z/N\Z` used uniformly (l. 58, l. 167, l. 173, l. 269, l. 271, l. 277, l. 287, l. 297, l. 446, l. 453, l. 496, l. 519); never `\mathbb Z_N` or `\Z_N`.
- `\refl_{18}` is the only use of `\refl` (l. 418, l. 420); declaration is on l. 26. Consistent.
- `T_k(S)`, `T_k^{(N)}(S)`, `T_k^{\text{Shk}}(A)` — the three flavours are distinct and the paper explicitly disambiguates them in §1.3 (l. 211–224). The convention used throughout for "the cube count" is `T_k(S)`. No accidental overload.
- `r_{S-S}` (autocorrelation) — defined once (l. 77), reused throughout (l. 64, l. 112, l. 247, l. 421, l. 434, l. 508, l. 535, l. 559, l. 658, l. 695). No spelling variant.
- `M_5^{(N)}(S)`, `M_5^{(\infty)}(S)`, `\nu_S(v)`, `\nu_S(\pm N)` — all defined (l. 186–187, l. 564–565, l. 600) and used consistently.
- `L(s)`, coefficient vector `(2, -1, -1, -1, 1)` (l. 552, l. 555). Consistent.
- `f_S := \ind_S - n/N` — defined on l. 297; appears earlier as `\ind_S - 6/N` (l. 171, l. 452) where $n=6$ is fixed. Both are correct (specialisation of $n=6$). Acceptable.
- `n := |S|` (l. 245, l. 313, l. 245 again). Consistent.
- `D := \max S - \min S = 18` — used on l. 605 ad-hoc; not declared elsewhere as a named symbol but the parameter is recalled inline. Acceptable.

Bracket convention: $\{0,1,5,7,15,18\}$ (set with curly braces and comma-separated, no extra spaces inside); $A := \{0,1,5,7,15,18\}$. Consistent.

Bold versus blackboard versus calligraphic:
- $\mathcal{C}_k(S)$ (l. 263), $\mathcal{C}$ for complex conjugation (l. 279). Two different uses of `\mathcal{C}`; context disambiguates ($\mathcal{C}_k$ has subscript, $\mathcal{C}$ never does in the conjugation context). Mild but acceptable double-use.
- $\mathbf{1}$ via `\ind`; no clash.

**Symbol consistency result: PASS.**

---

## 4. Citation completeness (`\cite` ↔ `\bibitem` bijection)

Extraction:

```
\cite{...} labels (15, deduplicated):
Bloom1977, BloomGolomb1977, BoseChowla1962, CilleruelloTimmons2014, ErdosTuran1941,
GilbertPostpischil1994, Kowalski2025, Lindstrom1969, OBryant2004, OrtegaPrendiville2021,
Shkredov2014, Sidon1932, Singer1938, SkienaSmithLemke1990, TaoVu2006

\bibitem{...} labels (15):
[identical set]
```

Bijection holds: every cited key has a bibitem; every bibitem is cited at least once.

Citation count per bibitem (rough audit, grep):

| Key | Sites |
|---|---|
| Sidon1932 | l. 74 |
| ErdosTuran1941 | l. 82 |
| Singer1938 | l. 82 |
| BoseChowla1962 | l. 83 |
| Lindstrom1969 | l. 82 |
| TaoVu2006 | l. 101, l. 116, l. 122, l. 224, l. 271, l. 288, l. 385, l. 748 |
| Kowalski2025 | l. 116, l. 122, l. 386 |
| OBryant2004 | l. 123 |
| OrtegaPrendiville2021 | l. 124 |
| Shkredov2014 | l. 125, l. 215 |
| CilleruelloTimmons2014 | l. 126, l. 219, l. 746 |
| Bloom1977 | l. 135, l. 251, l. 733 |
| BloomGolomb1977 | l. 138, l. 251, l. 400, l. 733 |
| GilbertPostpischil1994 | l. 147, l. 734 |
| SkienaSmithLemke1990 | l. 254, l. 735 |

No dangling citations; no orphan bibitems.

**Cosmetic note (not a defect):** the bibitem key `CilleruelloTimmons2014` (lines 126, 219, 746, 823) uses a *spelling-quirk* with double L (`Cilleruel*l*o`). The displayed author name in the bibitem itself (l. 824) is the correct single-L "Cilleruelo". Because `\cite` and `\bibitem` share the same misspelled key, the LaTeX cross-reference still resolves, and the printed text the reader sees ("Cilleruelo–Timmons") is correct in every body occurrence. This is a private-label typo with no observable effect on the printed paper. Not a failing condition; flagged for an optional later cleanup.

**Citation-completeness result: PASS.**

---

## 5. Abstract word count

Extracted (l. 44–65), stripped of LaTeX macros, counted by `wc -w`:

**226 words.** Within the 100–250 target window.

**Result: PASS.**

---

## 6. MSC2020 codes

`\subjclass[2020]{Primary 11B83, 11B30; Secondary 05B10}` (l. 38).

- **11B83** = "Special sequences and polynomials" — exists in MSC2020; appropriate (Sidon sets are a canonical 11B83 topic).
- **11B30** = "Arithmetic combinatorics; higher degree uniformity (additive combinatorics)" — exists in MSC2020; the Gowers-$U^k$ / cube-count content makes this the central fit.
- **05B10** = "Difference sets (number-theoretic, group-theoretic, etc.)" — exists in MSC2020; appropriate as Sidon sets are a difference-set construction.

All three codes are valid MSC2020 entries. Ordering follows AMS convention (numerical within Primary, Secondary on a separate clause).

**Result: PASS.**

---

## 7. Keywords

`\keywords{Sidon set, Gowers uniformity norm, additive energy, homometric set, Bloom--Golomb pair}` (l. 39–40).

Count: **5 keywords**. Within 3–5 target. All five are bona fide research keywords, each represents a content axis of the paper (the Sidon hypothesis, the $U^k$ machinery, the $E(S,S)$ baseline, the homometry framing, the specific family).

**Result: PASS.**

---

## 8. Definition placement

No `\begin{definition}` environments. Definitional content sits in §2 "Background and notation" (l. 240–308) with three subsections that fix:
- §2.1 Sidon sets and homometry (l. 243–256)
- §2.2 Integer $2^k$-cubes (l. 258–267)
- §2.3 Gowers $U^k$ norm on $\Z/N\Z$ (l. 269–291)
- §2.4 Centered version (l. 293–308)

The two principal definitions used *before* Background — "Sidon set" (l. 73) and "integer $2^k$-cube" (l. 92) — are introduced inline in §1 (Introduction) at the point of first need and recalled in §2. This is standard short-note practice and is internally consistent: each `\emph{...}`-introduced term is the term used throughout. No term is used before its inline definition. No term is defined twice with conflicting content (the §2 re-introduction of $\mathcal C_k(S)$ on l. 263 is a strict formalisation matching the introductory l. 92).

**Result: PASS.**

---

## 9. Banned phrases

`grep -niE '\b(clearly|obviously|trivially|evidently|of course|easy to see|easily seen)\b'` yields:

| Line | Snippet | Justified? |
|---|---|---|
| 113 | "The $k = 1$ value $T_1(S) = n^2$ is trivially $|S \times S|$." | Yes — the immediately preceding sentence explains the cube data is a tuple $(x; h_1)$, and the proof of Theorem 1.1 reuses this very identification (l. 381–382). The word is doing genuine work as "by inspection $T_1$ equals the cardinality of $S\times S$"; the inspection is one line of algebra given in Remark 3.4. |
| 329 | "and the multiset equality holds trivially." | Yes — in the immediately preceding two lines of the same proof, the rearrangement $s_0 - s_1 = s_2 - s_3$ with the case $s_0 = s_1$ gives $s_2 = s_3$ directly; the equality $\{s_0, s_3\} = \{s_1, s_2\}$ is then $\{s_0, s_3\} = \{s_0, s_3\}$, which is the literal sense of "trivial". |

Both occurrences of "trivially" are accompanied by enough preceding algebra to make the claim rigorous on inspection by a reader who has followed the previous sentence. No occurrence of `clearly`, `obviously`, `evidently`, `of course`, `easy/easily to see/seen`.

**Result: PASS.**

---

## 10. Full-text terminology consistency

### 10.1 Bloom–Golomb vs Bloom

The pair is consistently named:
- "Bloom" alone refers to G. S. Bloom's single 1977 counterexample paper {0,1,4,10,12,17}/{0,1,8,11,13,17} — l. 135, l. 251, l. 733 (each citing `Bloom1977`).
- "Bloom–Golomb" refers to the *two-parameter family* in their joint 1977 IEEE paper — l. 28, 30, 40, 54, 131, 159, 200, 232, 396, 399, 421, 717, 722, 724, 733, 737, 754, 755, 799 (each citing `BloomGolomb1977` where citation appears).
- The "Bloom 1977 counterexample" → "Bloom–Golomb 1977 two-parameter family extending it" distinction is made cleanly on l. 135–139 and again in §5.2 (l. 731–743).

The em-dash variant (`Bloom--Golomb` in LaTeX, rendering as "Bloom–Golomb") is used everywhere; no "Bloom-Golomb" with a single hyphen, no "Bloom Golomb" with a space.

**Consistent.**

### 10.2 Sidon vs $B_2$

"Sidon set" is the primary term, declared as such on l. 73:
> "A finite set $S \subset \Z$ is a \emph{Sidon set} (or $B_2$-set, following Sidon's original work)…"

After this, the paper uses **"Sidon set"** throughout. `B_2` appears only in (a) the aliasing parenthetical on l. 73, and (b) the open-question heading in `\begin{question}[$B_h$-extension…]` on l. 786 (which uses $B_h$ for the generalisation). There is no oscillation between the two terms in expository text.

`B_2`-set is the older Sidon-original convention; declaring it as an alias once and never switching back is the right move.

**Consistent.**

### 10.3 cyclic vs centered $U^3$

Two distinct concepts:
- **cyclic** = "on $\Z/N\Z$" (i.e., the *modular* domain, as opposed to integer domain).
- **centered** = "$f_S = \ind_S - n/N$" (i.e., the indicator with its mean subtracted off).

Their combination "centered cyclic $U^3$" (l. 58, l. 173) is the operative norm. Spot check:
- The bare adjective "cyclic" appears on l. 30, 58, 167, 199, 206, 237, 711, 737 — each refers to the modular setting.
- "centered" appears on l. 58, 173, 293, 295 — each refers to the mean-subtracted indicator.
- L. 440 "*cyclic* rotations" is a different sense (rotation of a tuple, not modular setting) and is unambiguous in context.

No clash. The §2.4 heading "Centered version" (l. 293) and the §2.3 heading "Gowers $U^k$ norm on $\Z/N\Z$" (l. 269) make the orthogonality explicit.

**Consistent.**

### 10.4 Numerical parameter consistency

| Parameter | Stated as | Sites |
|---|---|---|
| $A$ | $\{0,1,5,7,15,18\}$ | l. 56, 157, 171, 387, 417 |
| $B$ | $\{0,1,3,8,14,18\}$ | l. 56, 171, 411 |
| $R(3,-2)$ | $\{0,1,3,8,14,18\}$ | l. 154, 410–411 |
| $S(3,-2)$ | $\{0,3,11,13,17,18\}$ | l. 155, 412–413 |
| $\refl_{18}(S(3,-2))$ | $\{0,1,5,7,15,18\}$ | l. 417 |
| $T_k(A) = T_k(B)$ | $6 + 30k$ | l. 165, 437 |
| $T_3(A) = T_3(B)$ | $96$ | l. 388, 390 |
| $E(S,S)$ on Sidon $S$ | $2n^2 - n$ | l. 49, 117, 218, 383 |
| modular $N$ list | $\{37, 41, 43, 47, 53\}$ | l. 59, 175, 181, 190, 459–464, 568–578, 619–625 |
| differ at | $N \in \{41, 43\}$ | l. 59, 181, 460–461, 575–576, 719, 724 |
| coincide at | $N \in \{37, 47, 53\}$ | l. 59, 176, 462–464, 571, 577–578 |
| $M_5^{(N)}(A)-M_5^{(N)}(B)$ at $N=41$ | $+4$ | l. 189, 575, 632 |
| $M_5^{(N)}(A)-M_5^{(N)}(B)$ at $N=43$ | $-4$ | l. 189, 576, 633 |
| $M_5^{(\infty)}(A) = M_5^{(\infty)}(B)$ | $158$ | l. 571, 585, 654 |
| 5-relation coefficients | $(2,-1,-1,-1,1)$ | l. 62, 187, 552, 555 |
| $D := \max S - \min S$ | $18$ | l. 605 |
| diameter / age | "49-year-old" | l. 90, 159 |
| diameter / age | "nearly half a century" | l. 743 |

All numerical claims that recur are stated identically each time. The 1977 → 2026 gap of 49 years is consistent with both "49-year-old" and "nearly half a century" formulations on today's date 2026-05-19.

**Consistent.**

### 10.5 Table cross-reference at $N = 47$

The body text on l. 631–633 states:
> "at $N = 43$ the entire $\pm N$ imbalance is concentrated on the $v = -43$ side, $(0, -4)$, again summing to $-4$; at $N = 47$ the differences $(+2, -2)$ cancel and contribute $0$"

`Table~\ref{tab:nu-diffs}` (l. 611–627) gives row $N=47$: $\nu_A(+47)-\nu_B(+47) = +2$, $\nu_A(-47)-\nu_B(-47) = -2$, $M_5(A)-M_5(B) = 0$. Matches the prose. Good.

Row $N=43$ in the table: $(0,-4) \to -4$. Matches l. 631. Good.

Row $N=41$ in the table: $(+2,+2) \to +4$. The prose on l. 630–631 says "pattern $\nu_A(\pm 41) - \nu_B(\pm 41) = (+2, +2)$ … explains $M_5^{(41)}(A) - M_5^{(41)}(B) = +4$". Matches.

**Internal consistency of Table 1 vs. prose: PASS.**

---

## 11. Bibitem reality check (WebSearch verification)

Every bibitem was independently verified by WebSearch against title, authors, venue, year, pagination (where claimed). Results:

| Bibitem key | Title (verified) | Authors (verified) | Venue / vol / yr (verified) | Pages | Verdict |
|---|---|---|---|---|---|
| `Bloom1977` | "A counterexample to a theorem of S. Piccard" | G. S. Bloom | J. Combin. Theory Ser. A 22 (1977) | 378–379 | **OK** (per Bloom's IEEE follow-up "There are no further counterexamples to S. Piccard's theorem" and JCTA index) |
| `BloomGolomb1977` | "Applications of numbered undirected graphs" | G. S. Bloom and S. W. Golomb | Proc. IEEE 65 (1977) | 562–570 | **OK** (DOI 10.1109/PROC.1977.10517, IEEE Xplore confirms) |
| `BoseChowla1962` | "Theorems in the additive theory of numbers" | R. C. Bose and S. Chowla | Comment. Math. Helv. 37 (1962) | 141–147 | **OK** (Springer DOI 10.1007/BF02566968 confirms) |
| `CilleruelloTimmons2014` | "$k$-fold Sidon sets" | J. Cilleruelo and C. Timmons | Electron. J. Combin. 21 (2014) no. 4, P4.12 | 9 pp. | **OK** (EJC v21i4p12 confirms; the bibitem key has a spurious double-L but the displayed text "Cilleruelo" is correct) |
| `ErdosTuran1941` | "On a problem of Sidon in additive number theory, and on some related problems" | P. Erdős and P. Turán | J. London Math. Soc. 16 (1941) | 212–215 | **OK** (Oxford Academic confirms vol s1-16, iss 4, pp 212–215) |
| `GilbertPostpischil1994` | "There are no new homometric Golomb ruler pairs with 12 marks or less" | P. Gilbert and E. Postpischil | Experimental Mathematics 3 (1994) no. 2 | 147–152 | **OK** (Project Euclid em/1062620908 and Taylor & Francis 10.1080/10586458.1994.10504286 confirm) |
| `Kowalski2025` | "Introduction to additive combinatorics" (ETH Zürich lecture notes, version of October 29, 2025) | E. Kowalski | unpublished, https://people.math.ethz.ch/~kowalski/additive-combinatorics.pdf | n/a | **OK** (PDF on Kowalski's ETH page; date 2025-10-29 matches "Kowalski2025" key; Prop. 2.3.7 and §4.4 specifically cited in body of paper) |
| `Lindstrom1969` | "An inequality for $B_2$-sequences" | B. Lindström | J. Combin. Theory 6 (1969) | 211–212 | **OK** (frequently cited as J. Combin. Theory 6, 211–212, 1969) |
| `OBryant2004` | "A complete annotated bibliography of work related to Sidon sequences" | K. O'Bryant | Electron. J. Combin., Dynamic Survey DS11 (2004); arXiv:math/0407117 | n/a | **OK** (EJC DS11 + arXiv math/0407117 confirm) |
| `OrtegaPrendiville2021` | "Extremal Sidon sets are Fourier uniform, with applications to partition regularity" | M. Ortega and S. Prendiville | preprint arXiv:2110.13447 (2021) | n/a | **OK** (arXiv 2110.13447 posted 2021-10-27; bibitem correctly notes "preprint"; J. Théor. Nombres Bordeaux 35 (2023), 115–134 is the published version, not yet reflected in the bibitem, but the cited form is the preprint and is correct as stated) |
| `Shkredov2014` | "Energies and structure of additive sets" | I. D. Shkredov | Electron. J. Combin. 21 (2014) no. 3, P3.44; preprint arXiv:1405.3132 | n/a | **OK** (EJC v21i3p44 and arXiv 1405.3132 confirm) |
| `Sidon1932` | "Ein Satz über trigonometrische Polynome und seine Anwendungen in der Theorie der Fourier-Reihen" | S. Sidon | Math. Ann. 106 (1932) | 536–539 | **OK** (Springer DOI 10.1007/BF01455900 confirms vol 106, pp 536–539, received 1932-03-19) |
| `Singer1938` | "A theorem in finite projective geometry and some applications to number theory" | J. Singer | Trans. Amer. Math. Soc. 43 (1938) | 377–385 | **OK** (canonical AMS Trans 43, pp 377–385, 1938) |
| `SkienaSmithLemke1990` | "Reconstructing sets from interpoint distances" | S. S. Skiena, W. D. Smith, and P. Lemke | Proc. 6th ACM Sympos. Comput. Geom. (1990) | 332–339 | **OK** (ACM DOI 10.1145/98524.98598 confirms; dblp confirms the venue and authors; the bibitem lists it as "Proc. 6th Annual Sympos. Comput. Geom." which is the standard short form) |
| `TaoVu2006` | "Additive combinatorics" | T. Tao and V. H. Vu | Cambridge Studies in Advanced Mathematics 105, CUP, 2006 | Prop. 4.29 (p. 173), Eq. (11.2) (p. 418) cited specifically | **OK** (canonical reference; page-specific citations on l. 116 and l. 891 are internally consistent) |

All 15 bibitems point to real publications with the metadata claimed. Two minor optional improvements (not failures):

- `CilleruelloTimmons2014` private label has a spurious double-L; the displayed text is fine.
- `OrtegaPrendiville2021` could optionally be updated to also list the published version "J. Théor. Nombres Bordeaux 35 (2023) no. 1, 115–134" but the preprint citation as given is correct.

**Reality-check result: PASS** (with two cosmetic optional polishes noted for the author).

---

## 12. Other format observations

### 12.1 Title forms

The `\title[short]{long}` uses a short-title for running heads (l. 28) and a long title for the title page (l. 29–30). Both contain "Bloom–Golomb pair"; both reflect the actual contribution. No clash.

### 12.2 Equation numbering

Five labelled equations: `eq:BG-family` (l. 140), `eq:centered-expansion` (l. 299), `eq:L-defn` (l. 551), `eq:M5-decomp` (l. 596), `eq:M5-table` (l. 568), `eq:U3-table` (l. 454). Each is `\eqref`'d at least once. No dangling labels.

### 12.3 Section labels

`sec:background`, `sec:cube-count`, `sec:cyclic`, `sec:discussion`, `sec:open`, plus `ssec:identifying`, `ssec:Sidon-check`, `ssec:numeric`, `ssec:mechanism`, `sssec:subcube`. All are referenced in §1.4 "Structure" (l. 226–238) and at later cross-reference sites. Clean.

### 12.4 Compilation cleanliness

`paper.log` (per `meta.md` l. 81–82) reports clean two-pass `pdflatex` with 0 errors and only cosmetic float-specifier + hyperref-Unicode warnings. PDF is 12 pages, 339,604 bytes. Sanity-checked by inspecting `paper.aux` directly.

### 12.5 LaTeX style nits (not failures)

- `\S\S\ref{...}--\ref{...}` (l. 689) renders as "§§…–…" which is the conventional AMS double-section form. Good.
- `Erd\H{o}s` and `Tur\'an` (l. 81, l. 84) — diacritics handled with the recommended LaTeX accent macros. Consistent.
- `Lindstr\"om` (l. 81 inline; l. 848 bibitem) — diaeresis consistent.

No format issues found.

---

## 13. Summary of findings

- All 10 explicitly requested checks pass.
- All 15 bibitem entries verified against real publications via WebSearch.
- Two cosmetic notes (label typo `CilleruelloTimmons2014`; optional add of published Ortega–Prendiville venue) are flagged for the author's optional cleanup but do not affect correctness or readability.
- No banned-phrase violations.
- Abstract is 226 words (within 100–250).
- Five keywords (within 3–5).
- MSC2020 codes 11B83, 11B30, 05B10 all valid.
- Theorem environment pairing complete; every `\ref` resolves.
- Symbol use is uniform across the text.
- Numerical parameters (sets $A, B$, moduli $N \in \{37,41,43,47,53\}$, counts $M_5^{(N)}$, age "49-year-old") are stated identically at every recurrence.
- Bloom vs Bloom–Golomb, Sidon vs $B_2$, cyclic vs centered: each pair is properly disambiguated and used consistently.

---

## VERDICT: PASS
