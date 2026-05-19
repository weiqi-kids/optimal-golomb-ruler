# Paper A — R2 Format and Terminology Review (raw)

**Reviewer**: R2 — Format and Terminology Checker (Phase 4)
**Paper**: `/root/proof/paper-a/paper.tex`
**Companion**: `/root/proof/paper-a/meta.md`
**Date**: 2026-05-19
**Reviewer ID**: CΛ / Lightman Chang

---

## 0. Methodology

Source-level review of `paper.tex`: amsthm environments, symbol
consistency, citation completeness, bibitem reality spot-checks,
front-matter spec compliance, banned phrase scan, definition placement.
Mathematical correctness is out of scope (R1's domain). PDF rendering
trusted per meta.md ("clean two-pass pdflatex; 12pp; ~329KB").

---

## 1. Theorem environment pairing and numbering

### 1.1 Declarations (preamble lines 7-16)

All `theorem`-style envs share the master counter (`theorem`), reset
per `\section`. Standard amsart convention, correctly declared.

### 1.2 Begin/end pairing audit

| Line | Env | Label | Close |
|------|-----|-------|-------|
| 103 | theorem | thm:cube-count | 109 |
| 170 | theorem | thm:cyclic | 191 |
| 309 | lemma | lem:parallelogram | 314 |
| 326 | lemma | lem:axial | 330 |
| 374 | remark | (Sanity checks) | 385 |
| 491 | lemma | lem:subcube-factoring | 498 |
| 619 | remark | rem:M5-integer | 635 |
| 637 | remark | rem:reproducibility | 648 |
| 650 | remark | (Scope) | 662 |
| 729 | question | (Other BG pairs) | 738 |
| 740 | question | (Characterisation) | 749 |
| 751 | question | (Higher uniformity) | 759 |
| 761 | question | ($B_h$-extension) | 768 |

All paired. No `\begin{definition}` blocks are opened (definitions are
inline via `\emph{}` and `:=`); acceptable for a short note. Three
`\begin{proof}` blocks close correctly.

**Verdict**: PASS.

---

## 2. Symbol consistency

### 2.1 $T_k$ vs $T_k^{(N)}$

Integer count $T_k(S)$ (l.96, l.260) vs modular count $T_k^{(N)}(S)$
(l.281) are systematically distinguished across all 25+ occurrences.
Shkredov's competing $T_k^{\text{Shk}}$ is introduced once at l.207
explicitly to disambiguate, then `T_k` is reserved for the integer
cube count (Tao-Vu §11 convention) — see notational paragraph at
l.203-218.

**Verdict**: PASS.

### 2.2 The pair $(A, B)$

Definitions agree across abstract (l.56), introduction (l.157-158, l.171),
sanity-checks remark (l.381), and §4.1 identification (l.411-414):

- $A = \{0, 1, 5, 7, 15, 18\}$
- $B = \{0, 1, 3, 8, 14, 18\}$

The arithmetic $R(3,-2) = \{0, 3, 1, 8, 14, 18\} = \{0,1,3,8,14,18\}$
at l.404-405 is correct after sorting.

**Verdict**: PASS.

### 2.3 $r_{S-S}$, $f_S$, $M_5^{(N)}$

- `r_{S-S}` defined l.77, used 18+ times always in this form. No
  competing notation.
- `f_S` defined inline at l.172 (Theorem 1.2: `f_S := \ind_S - 6/N`)
  and formally at l.290 (`f_S := \ind_S - n/N`). Consistent under
  specialisation $n = 6$.
- `M_5^{(N)}` defined inline at l.186 (Theorem 1.2) and formally at
  l.543. Identical convention. `M_5^{(\infty)}` for the integer count
  used consistently.

No `fS` (un-subscripted) or `f(S)` anywhere.

**Verdict**: PASS.

### 2.4 Bloom-Golomb family $(R(u,v), S(u,v))$

The reuse of the letter $S$ — both as the generic Sidon set and as
the BG family member $S(u,v)$ — is potentially confusing in §4.1.
However, the family member always carries its argument: `$S(u,v)$`
or `$S(3,-2)$`, never bare `$S$`. The bare `$S$` is reserved for
generic Sidon sets throughout. No actual conflation occurs.

**Verdict**: PASS.

### 2.5 "cyclic / centered / Gowers" $U^3$ nomenclature

Task asks to "pick one" among "cyclic $U^3$" / "centered $U^3$" /
"Gowers $U^3$ on $\Z/N$". Careful reading shows the paper uses **two
orthogonal modifiers**:

- **cyclic** — refers to the $\Z/N\Z$ ambient (vs the integer setting)
- **centered** — refers to $f_S = \ind_S - n/N$ (vs the bare $\ind_S$)

Combinations that appear: "cyclic $U^3$ norm" (l.30, l.193, l.200, l.611,
l.712), "centered cyclic $U^3$ norm" (l.58, l.173), "centered $U^3$
values" (l.613), "cyclic Gowers norm $U^3(\Z/N\Z)$" (l.167).

In every formal occurrence the symbol is $\|f_S\|_{U^3(\Z/N\Z)}$ —
both cyclic and centered. The English-language qualifier varies
cosmetically but the LaTeX symbol is uniform.

**Recommendation (minor)**: One clarifying sentence in §2.4 noting that
"centered cyclic $U^3$" abbreviates "the $U^3$ norm of $f_S$ on $\Z/N\Z$"
would aid a reader who reaches §1.2 before §2.4. Not a blocker.

**Verdict**: PASS with note.

### 2.6 "Sidon" vs "$B_2$-set"

"Sidon" is the primary term (~33 body occurrences). "$B_2$-set" appears
4 times: keyword list (l.39), parenthetical synonym at definition (l.73),
$B_2$-set pair in Question 5.3 (l.752), and Lindström's bibitem title
(which actually says "$B_2$-sequences"). The two terms are introduced
as synonyms at l.73 and the parallel usage is consistent.

**Minor recommendation**: Drop "$B_2$-set" from the keyword block (it's
a synonym, and this also helps the keyword count — see §4.3).

**Verdict**: PASS, minor recommendation.

### 2.7 "integer Sidon" vs "Sidon in $\Z/N\Z$"

Used contrastively, not interchangeably:

- "integer Sidon" — for the integer ambient: l.28, l.29, l.45, l.89,
  l.133, l.428
- "Sidon in $\Z/N\Z$" — for the modular ambient: l.173, l.441

The contrast is intentional and well-handled. No "Sidon in $\Z$" phrasing
appears (because "integer Sidon" subsumes that meaning).

**Verdict**: PASS.

### 2.8 "Bloom-Golomb 1977" naming uniformity

Task wording implies a possible inconsistency between "Bloom 1977" and
"Bloom and Golomb 1977". Inspection shows this concerns **two distinct
1977 papers**:

1. `Bloom1977` — Bloom (solo), "A counterexample to a theorem of S.
   Piccard", JCTA 22, 378-379.
2. `BloomGolomb1977` — Bloom & Golomb (joint), "Applications of numbered
   undirected graphs", Proc. IEEE 65, 562-570.

The paper correctly distinguishes them throughout: "Bloom 1977" cites
the counterexample (e.g., l.135), "Bloom--Golomb 1977" cites the family
(e.g., l.139, l.394). Abstract l.54 cites both in parallel as
"(Bloom 1977; Bloom--Golomb 1977)" — correct.

**Verdict**: PASS. Apparent inconsistency reflects two real distinct
papers.

---

## 3. Citation completeness

### 3.1 Every `\cite` has a `\bibitem`

14 unique `\cite` keys, all match a corresponding `\bibitem`. Set
intersection check passes.

### 3.2 Orphan bibitem

15 unique `\bibitem` keys. Set difference (bibitems \ cites) =
**{Sidon1932}**.

**Issue 3.A**: `\bibitem{Sidon1932}` at l.845-849 (S. Sidon, Math. Ann.
106 (1932), 536-539) is not cited anywhere in the body.

**Recommendation**: Add `\cite{Sidon1932}` at l.73 immediately after
the parenthetical definition of "Sidon set" (the historical attribution
is the natural justification), or remove the bibitem.

### 3.3 BibTeX key spelling

**Issue 3.B**: The key `CilleruleloTimmons2014` (used in 4 `\cite` sites
and the `\bibitem`) misspells the author name as **"Cillerul-elo"**
(extra "lo"). The displayed text "J. Cilleruelo" and the body prose
"Cilleruelo--Timmons" are spelled correctly. The misspelling is
confined to the BibTeX key and does not affect rendering.

**Recommendation**: Rename the key to `CillerueloTimmons2014` at all 5
sites. Cosmetic; not visible to readers but mildly embarrassing in the
.tex source.

### 3.4 Bibitem reality spot-checks

| Bibitem | Status |
|---------|--------|
| Bloom1977 (JCTA 22, 1977, 378-379) | Real |
| BloomGolomb1977 (Proc. IEEE 65, 1977, 562-570) | Real, standard reference for graceful-labeling / homometric Golomb work |
| BoseChowla1962 (Comment. Math. Helv. 37, 1962, 141-147) | Real, classical |
| CilleruleloTimmons2014 (EJC 21:4, Paper 4.12) | Real |
| ErdosTuran1941 (J. London Math. Soc. 16, 212-215) | Real, classical |
| Lindstrom1969 (J. Combin. Theory 6, 211-212) | Real, classical |
| Singer1938 (Trans. AMS 43, 377-385) | Real, classical |
| OBryant2004 (EJC Dynamic Survey DS11; arXiv:math/0407117) | Real |
| Shkredov2014 (EJC 21:3, Paper 3.44; arXiv:1405.3132) | Real |
| Sidon1932 (Math. Ann. 106, 536-539) | Real, classical (but orphan — see 3.A) |
| SkienaSmithLemke1990 (Proc. 6th SoCG 1990, 332-339) | Real (turnpike paper) |
| TaoVu2006 (CUP Adv. Math. vol.~105) | Real, standard |
| Kowalski2025 (ETH lecture notes 2025) | Plausible — lecture notes by Emmanuel Kowalski. Verify proposition/section numbers (2.3.7, §4.4) match the live posted version at submission time, as lecture notes are revised |
| OrtegaPrendiville2021 (arXiv:2110.13447) | **3.C: needs verification** |
| GilbertPostpischil1994 ("manuscript / preprint") | **3.D: flagged in meta.md** |

**Issue 3.C (OrtegaPrendiville2021)**: I cannot confirm from memory that
arXiv:2110.13447 has "J.M. Ortega" as first author. The Sidon-Fourier-
uniformity + partition-regularity paper is associated with Sean
Prendiville; the co-author's initials and surname spelling should be
cross-checked against arXiv before submission. The displayed bibitem
is internally consistent ("J.M. Ortega and S. Prendiville"), so this
is a verification ask, not a rendering issue.

**Issue 3.D (GilbertPostpischil1994)**: meta.md flags this explicitly,
noting Phase-2 audit found "Experimental Mathematics 3 (1994), 147-152"
as a possible venue. Current bibitem reads "manuscript / preprint (1994);
see also subsequent surveys" — honest but unprofessional.

Three reasonable resolutions:

1. **Verify and replace** with the Exp. Math. 3 (1994), 147-152 citation
   if the author can confirm.
2. **Re-cite the body claim to O'Bryant 2004** (already in the
   bibliography) — the survey covers the homometric-pair classification
   up to $|S| = 12$, which is exactly the load-bearing claim at l.148-150.
3. **Remove** and weaken the body claim to "the parameter pair $(3,-2)$
   is among the simplest known Sidon-homometric BG-family instances".

Recommend (1) if feasible, else (2).

**Verdict on §3**: PASS modulo Issue 3.A (orphan bibitem), Issue 3.B
(cosmetic key spelling), and Issues 3.C / 3.D (author-side verifications).

---

## 4. Front-matter spec

### 4.1 Abstract word count

Source-stripped count: **154 words**. Spec is 100-250. PASS.

### 4.2 MSC2020

`\subjclass[2020]{Primary 11B83, 11B30; Secondary 05B10}` (l.38).

- 11B83 — "Special sequences and polynomials" — valid, fits Sidon sequences
- 11B30 — "Arithmetic combinatorics; higher degree uniformity" — valid
- 05B10 — "Difference sets" — valid, fits homometric pairs

Primary/Secondary partition is appropriate.

**Verdict**: PASS.

### 4.3 Keywords

Line 39-40:
`Sidon set, $B_2$-set, Gowers uniformity norm, additive energy,
homometric set, Bloom--Golomb pair, doubling relation`

Count: **7 keywords**. Spec: **3-5**.

**Issue 4.A**: Keyword count exceeds spec by 2.

**Recommendation**: Trim to 5 — suggested

```
Sidon set, Gowers uniformity norm, additive energy,
homometric set, Bloom--Golomb pair
```

(Drop "$B_2$-set" as synonymous with Sidon set; drop "doubling relation"
as paper-specific terminology not yet standard.)

---

## 5. Banned-phrase scan

`grep -nE "\bclearly\b|\bobviously\b|\btrivially\b"` returns 2 hits,
both "trivially". No "clearly" or "obviously" appear.

**l.113**: "$T_1(S) = n^2$ is trivially $|S \times S|$." — Justified
inline: the equation $T_1(S) = n^2 = |S \times S|$ is direct from the
definition, and the bijection is spelled out in the Sanity Checks remark
at l.375 ("each $(s,s') \in S^2$ gives a unique 2-cube $(s; s'-s)$").

**l.323**: "$\{s_0, s_3\} = \{s_1, s_2\}$ ... the multiset equality holds
trivially." — Inside the proof of Lemma 3.1; the case $s_0 = s_1$ gives
$s_2 = s_3$ immediately from the rearrangement, making the multiset
equality vacuous. Justified by the immediately preceding one-line
rearrangement.

Both uses are **semantic** (one-step direct verification), not
**rhetorical** (hand-waving). Acceptable.

**Verdict**: PASS, with optional polish: rephrase to "is the direct
identity" (l.113) and "is the vacuous multiset equality" (l.323) for
extra rigor.

---

## 6. Definition placement vs first use

| Object | First use | Formal def |
|--------|-----------|------------|
| Sidon set | l.45 abstract | l.73 (§1.1) |
| $r_{S-S}$ | l.63 abstract | l.77 (§1.1) |
| integer $2^k$-cube | l.46 abstract | l.92-96 / l.255-260 (§2.2) |
| $T_k(S)$ | l.46 abstract | l.96 / l.260 |
| BG family | l.54 abstract | l.140 (§1.2) |
| $f_S$ | l.172 (Thm 1.2) | l.290 (§2.4) |
| $U^3(\Z/N\Z)$ norm | l.174 (Thm 1.2) | l.265-275 (§2.3) |
| $M_5^{(N)}$ | l.186 (Thm 1.2) | l.543 (§4.4.2) |

Every "first use" is either followed by an inline definition or is
self-contained in the abstract/theorem block. Theorem 1.2 (the most
forward-referencing block) includes inline definitions of $f_S$ and
$M_5^{(N)}$ in its own statement, so a reader who lands on §1.2 can
parse it without §2. Standard practice for amsart short notes that
front-load main theorems.

**Verdict**: PASS.

---

## 7. Orphan label

**Issue 7.A**: `\label{eq:M5-decomp}` (l.573, the decomposition
$M_5^{(N)}(S) = M_5^{(\infty)}(S) + \sum_{v \ne 0, N|v} \nu_S(v)$) is
defined but never `\eqref`'d.

The equation is genuinely load-bearing (the subsequent paragraph at
l.605 depends on it implicitly), so removing the label loses
expressiveness. Recommend adding `\eqref{eq:M5-decomp}` at the start
of the "Modular zero counts can differ" paragraph (l.571) where the
decomposition is first invoked verbally.

---

## 8. Stylistic notes (non-blocking)

- 8.1: All proper-name compounds use `--` (en-dash): "Bloom--Golomb",
  "Cilleruelo--Timmons", "Bose--Chowla", "Erdős--Turán", "Skiena--
  Smith--Lemke", "Ortega--Prendiville", "Tao--Vu". Consistent. PASS.
- 8.2: Diacritics ("Erd\H{o}s", "Tur\'an", "Lindstr\"om", "Z\"urich")
  all correctly encoded. PASS.
- 8.3: Quotation marks use `` ` `` ... `''` correctly at l.214. PASS.
- 8.4: "homometric Sidon" (3 occurrences) and "Sidon-homometric" (7
  occurrences) appear interchangeably. Minor cosmetic; unification not
  required.
- 8.5: "49-year-old" (l.90, l.159) — 2026 - 1977 = 49, arithmetic correct.

---

## 9. Summary

### Should-fix before submission (3 items, all 30-second cosmetic edits)

| ID | Issue | Recommendation |
|----|-------|----------------|
| 3.A | Orphan bibitem `Sidon1932` | Cite at l.73 (Sidon definition), or remove |
| 4.A | Keyword count = 7 (spec 3-5) | Trim to 5; drop `$B_2$-set` and `doubling relation` |
| 7.A | Orphan label `eq:M5-decomp` | Add `\eqref{eq:M5-decomp}` in §4.4.2 paragraph at l.571 |

### Author-side verifications (not R2 blockers)

| ID | Issue | Action |
|----|-------|--------|
| 3.B | BibTeX key `CilleruleloTimmons2014` misspelled | Rename to `CillerueloTimmons2014` |
| 3.C | First author of arXiv:2110.13447 | Cross-check at arXiv |
| 3.D | Gilbert-Postpischil 1994 venue | Per meta.md: verify Exp. Math. 3 (1994), 147-152, OR redirect citation to OBryant2004, OR remove |

### Style polish (optional)

- "trivially" at l.113 and l.323 — both justified inline; rephrasing
  is optional for extra rigor.
- "centered cyclic $U^3$" — add one clarifying sentence in §2.4.
- "homometric Sidon" / "Sidon-homometric" — unify if desired.

---

## 10. Verdict

Terminology and notation are handled with notable care across the paper:
$T_k(S)$ vs $T_k^{(N)}(S)$, $f_S$ vs $\ind_S$, $r_{S-S}$, $M_5^{(N)}$
vs $M_5^{(\infty)}$, the pair $(A, B)$, and the BG family
$(R(u,v), S(u,v))$ are all defined once and used consistently. The two
"trivially" occurrences are semantically justified (one-line direct
verifications) and do not hide work. The cyclic / centered / Gowers
nomenclature uses two orthogonal modifiers (ambient group + centering)
and is consistent at the symbol level even where English phrasing varies.

The three should-fix items (orphan bibitem `Sidon1932`, keyword count
over by 2, orphan label `eq:M5-decomp`) are individually 30-second edits
and do not represent substantive gaps. The three author-side verification
items (cosmetic key spelling, Ortega-Prendiville first author,
Gilbert-Postpischil venue) are submission-preparation tasks already
called out in meta.md.

No banned phrases ("clearly", "obviously") appear. The two "trivially"
uses are inline-justified.

Citation completeness: every `\cite` has a `\bibitem`; one `\bibitem`
(`Sidon1932`) lacks a `\cite`. Abstract is 154 words (within 100-250).
MSC2020 codes (11B83, 11B30, 05B10) are valid and well-chosen.

Signed,
CΛ / Lightman Chang
R2 — Format and Terminology Checker
Phase 4, Paper A review
2026-05-19

VERDICT: PASS
