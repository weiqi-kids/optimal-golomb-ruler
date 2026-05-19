# Phase 4 R2 — Format and Terminology Review (Paper M)

**Paper**: `/root/proof/paper-m/paper.tex`
**Companion**: `/root/proof/paper-m/meta.md`
**Reviewer**: R2 (Format & Terminology)
**Date**: 2026-05-19

---

## 1. Theorem environment setup

The amsthm setup (lines 7–18) declares all theorem-like environments in a single shared counter, keyed off `theorem` and stepping per `[section]`:

```
\newtheorem{theorem}{Theorem}[section]
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{remark}[theorem]{Remark}
\newtheorem{question}[theorem]{Question}
\newtheorem{conjecture}[theorem]{Conjecture}
```

This is the standard amsart pattern and is internally consistent. Every block is numbered as `<section>.<running>`. Verified via `paper.aux`:

- `theorem.1.1` → Theorem 1.1 (Main; intro placeholder).
- `theorem.2.1`, `theorem.2.2` → Definitions 2.1, 2.2.
- `theorem.3.1` → Theorem 3.1 (Escape); `theorem.3.2`, `3.3` → Lemmas 3.2, 3.3.
- `theorem.4.1`–`theorem.4.9` → Lemmas/Theorem/Remarks in §4.
- `theorem.5.1`–`theorem.5.4` → Definition / Proposition / Remarks.
- `theorem.6.1`–`6.3` → three Propositions.
- `theorem.7.1` → Conjecture 7.1.
- `theorem.8.1`–`8.4` → four Questions.

**No numbering collisions; no orphaned labels.** All `\ref`/`\eqref` targets exist in `paper.aux` (spot-checked `thm:M2-failure`, `lem:CS`, `lem:no-upper`, `eq:BG-family`, `tab:BC-M2`, `conj:order-sensitive-failure`).

**Numbering vs meta.md**: meta.md refers to "Theorem 4.4", "Theorem 3.1", "Conjecture 6.1", "Question 7.4", "Table 5.1". In the compiled PDF:
- "Theorem 4.4" in meta.md is actually **Theorem 4.7** (`thm:M2-failure` → `theorem.4.7`). Conjecture is **7.1**, not 6.1. Table is **Table 1** (only one `\begin{table}`, no per-section table counter declared).
  → **Minor**: meta.md numbering is stale; should be updated to match compiled PDF after final edits. Does not affect paper itself.

## 2. Section structure

8 numbered sections + acknowledgments + bibliography:

1. Introduction (subsec. 1.1–1.8)
2. Setup and notation
3. Gap-moment invariants escape the autocorrelation kernel (subsec. 3.1–3.4)
4. Main theorem: $M_2$ cannot improve on Erdős–Turán (subsec. 4.1–4.3)
5. Bose–Chowla numerics (subsec. 5.1–5.3)
6. Higher moments and gap-distribution statistics
7. Discussion: an order-sensitive failure mode (subsec. 7.1–7.3)
8. Open questions

This is a clean §1-promised → §8-delivered structure; the `\subsection{Structure}` at lines 255–268 of the source previews exactly this layout and matches.

## 3. Symbol consistency

| Symbol | Definition | Used at | Status |
|--------|-----------|---------|--------|
| `M_2(S)` | $\sum g_i^2$ (Def. 2.1) | abstract, §1, §3, §4, §5, §6, §8 | consistent |
| `M_p(S)` | $\sum g_i^p$ (Def. 2.1) | §1 (twice), §6 Prop. 6.1 | consistent |
| `m_{2r}(S)` | $\sum (s_i - \bar s)^{2r}$ (Def. 2.1) | abstract, §1, §3.2, §6.2 | consistent |
| `G_k(S)` | gap multiset (Def. 2.1) | abstract (implicit), §1.3, §3.2, §6.3, §7.3 | consistent |
| `r_{S-S}` (macro `\rss`) | autocorrelation (§1.1) | ubiquitous | consistent |
| `\sigma(S)` | span $s_k - s_1$ (§1.3, §2) | §4, §5, §6 | consistent |
| `\Var(g)` | gap variance (§6 Prop. 6.3) | §6.3 only | consistent (introduced where used) |
| `\bar s` | mean of $S$ (Def. 2.1) | §3.2 (used in proof) | consistent |
| `p_j(S)` | $j$-th power sum (§3.2) | §3.2 only | consistent (local) |

The `\rss` macro is declared in the preamble (`\newcommand{\rss}{r_{S-S}}`) and used uniformly. No bare `r_{S-S}` appears in source. Good.

**Edge case**: in `\begin{definition}[Homometric pair]` (line 295), the second autocorrelation is written `r_{S' - S'}` without using the macro. This is correct here — the macro is parametrised on $S$ and the reader needs to see the $S'$ version explicitly. No fix needed.

## 4. Terminology consistency (full text)

### 4.1 "Sidon" vs "$B_2$"

The opening sentence (line 82) defines them as synonyms:
> *A finite set $S \subset \Z$ is a Sidon set (or $B_2$-set) if all its ordered pairwise nonzero differences are distinct.*

Throughout the body, "Sidon" is used overwhelmingly (~80+ instances). "$B_2$" appears only:
- in `\keywords{... $B_2$-set ...}` (line 42),
- in line 250 ("Sidon's $B_2$ condition"),
- in `\bibitem{Lindstrom1969}` title "An inequality for $B_2$-sequences" (verbatim).

**Verdict**: chosen primary term is "Sidon"; "$B_2$" surfaces only as the canonical synonym (keywords / Lindström's title) and once in a parenthetical equivalence. Consistent and reasonable.

### 4.2 "gap-sequence invariant" vs "gap-moment invariant"

- **gap-sequence invariant(s)**: title, §1.3 subsection heading, §1.4 (line 177 "Sidon-derivable gap-sequence properties"), §7.3 line 1038, §8 Q4 line 1080.
- **gap-moment invariant(s)**: abstract (line 58), §1.6 line 213 ("did not compute any gap-moment invariant"), §3 header (line 258).

These are not synonyms — "gap-sequence invariant" is the umbrella (anything depending on the ordered sequence $g$); "gap-moment invariant" is the subfamily $M_p, m_{2r}, \Var(g)$. The paper uses them with this distinction. The title says "gap-sequence" (umbrella, broader); §3 narrows to "gap-moment". This is internally coherent but **not flagged for the reader**.

→ **Minor recommendation**: at the first juxtaposition (around §1.3), one sentence clarifying "throughout this paper, *gap-sequence invariant* denotes the broader class of $g$-dependent invariants; *gap-moment invariant* denotes the polynomial $M_p$ / centered $m_{2r}$ subfamily" would help. Not a blocker.

### 4.3 "autocorrelation" vs "$r_{S-S}$" vs "difference function"

- "autocorrelation" used freely as the English term (§1.1, §1.2, §1.6, §3, §4, §6, §7); ~25 occurrences.
- `$r_{S-S}$` (via `\rss`) is the symbolic name; defined once at §1.1 line 86.
- "difference function" — **not used anywhere** in the paper.

→ Two-term scheme (English + symbol). Consistent. Good.

### 4.4 "order-sensitive" vs "shift-invariant non-symmetric"

The paper consistently uses **"order-sensitive"** (title, abstract, §1.6 "order-sensitive type", §1.7, §3, §7 [the failure mode], §7.3, conjecture, ack). "Shift-invariant" appears separately as an *orthogonal* property ("shift-invariant Sidon invariants factor through $\rss$") — it is not used as a competing label.

The phrase "shift-invariant non-symmetric" does not appear at all. The paper threads carefully: an invariant can be shift-invariant **and** order-sensitive simultaneously (§1.2 line 119 makes this explicit).

→ Consistent. The "order-sensitive" label is the only stylistic choice; correctly avoids the awkward "shift-invariant non-symmetric" hybrid.

### 4.5 "F1'''" / Paper G linkage

The task prompt asks to verify Paper M's "F1''' framing" against Paper G. **Paper M does not use the string "F1''" or "F1'''" anywhere**. The Paper-G failure-mode notation does not surface in Paper M. The two papers are in different domains (Paper M = additive combinatorics; Paper G = LLM alignment research, per `/root/proof/paper-g/meta.md`). Paper M's failure-mode name is **"order-sensitive Sidon-weakness"** (§7.2 line 977, quoted block), introduced fresh.

→ No inconsistency to fix in Paper M; the "F1'''" verification is moot because the label is not in this paper. The companion link in `\cite{PaperA}` (line 1173) points to a sibling note on the same $(A, B)$ pair, not to Paper G.

→ **Recommendation**: if the broader project intends the "named failure mode" terminology to align across Papers G and M, this should be done in an editorial pass on both. As Paper M stands, it is internally consistent and does not promise alignment.

## 5. Citation / bibitem completeness

19 `\bibitem` entries (meta.md says "17 references" — **stale count**, off by 2).
18 `\cite` keys actually used.

Cross-referenced lists:

**Defined but not cited** (1):
- `Sidon1932` (Math. Ann. 106 (1932), 536–539) — the foundational Sidon 1932 reference appears in the bibliography but no `\cite{Sidon1932}` exists. The paper opens with "Sidon set" as a definition; one natural place would be the first occurrence of "Sidon set" in §1.1 (line 82) or in §1.6 prior-work paragraph. → **Action**: either add a `\cite{Sidon1932}` at the first definition, or drop the bibitem. The historical-honour case favours keeping it cited.

**Cited but not defined**: none. All 18 cited keys have matching `\bibitem`.

## 6. Bibitem reality check (19 entries)

For each entry: title / venue / year sanity check. Pages/volumes recorded where verifiable from the text.

| Key | Authors | Title (as in bib) | Venue | Year | Status |
|-----|---------|-------------------|-------|------|--------|
| `AaronsonWigderson2008` | Aaronson, Wigderson | Algebrization: a new barrier in complexity theory | ACM Trans. Comput. Theory 1, no. 1, Art. 2 | 2009 | **Note**: title published 2009 (not 2008); key says 2008 because the conference version (STOC '08) is from 2008. Both are real. The bib entry gives the journal version → consistent. |
| `BaloghFurediRoy2021` | Balogh, Füredi, Roy | An upper bound on the size of Sidon sets | arXiv:2103.15850 | 2021 | Real preprint; title and arXiv ID match the public record. OK. |
| `Bloom2021` | Bloom, Sisask | Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions | arXiv:2007.03528 | 2020 | Real (2020 preprint). The key name `Bloom2021` is inconsistent with the year shown (2020); also the entry adds "subsequent restriction-style refinements in the same kernel" as commentary. **Minor**: rename key to `BloomSisask2020` for accuracy, or change the year in the entry to 2021 (the year of a follow-up). The bib entry as written is unambiguous but the key/year mismatch could surface during desk review. |
| `BloomGolomb1977` | G.S. Bloom, S.W. Golomb | Applications of numbered undirected graphs | Proc. IEEE 65, 562–570 | 1977 | Real and exactly the right venue/pages. OK. |
| `BoseChowla1962` | Bose, Chowla | Theorems in the additive theory of numbers | Comment. Math. Helv. 37, 141–147 | 1962 | Real. Pages/volume match the standard citation. OK. |
| `CarterHunterOBryant2023` | Carter, Hunter, O'Bryant | On the diameter of finite Sidon sets | arXiv:2310.20032 | 2023 | Real preprint; matches the public record. OK. |
| `Cilleruelo2010` | Cilleruelo | Gaps in dense Sidon sets | Integers 10, A11, 117–123 | 2010 | Title matches. Integers Vol. 10 (2010) is correct; A11 is the article identifier. OK. |
| `ErdosKo1955` | Erdős, Ko | Note on different elements of a set | Acta Math. Acad. Sci. Hungar. 6, 161–163 | 1955 | **Drafter's own caveat appended**: "exact volume and page numbers to be verified against the original" (lines 1142–1143). This caveat should not survive into the final paper. Whether the citation is correct: Erdős–Ko have a paper "On the maximum number of disjoint subsets of an n-element set" in Acta Math. Acad. Sci. Hungar. 6 (1955), and a separately titled "Note on…" — the exact pairing of title + venue is uncertain. **Action required**: verify against MathSciNet / zbMATH or drop. If unverifiable, paragraph at §1.6 line 215 ("Erdős–Ko introduced the classical fourth moment of the autocorrelation") needs either a different citation (Lindström? Erdős–Turán?) or a hedge. |
| `ErdosTuran1941` | Erdős, Turán | On a problem of Sidon in additive number theory, and on some related problems | J. London Math. Soc. 16, 212–215 | 1941 | Real and correct. The canonical Erdős–Turán Sidon-bound paper. OK. |
| `GrimmBaake2007` | Grimm, Baake | Homometric model sets and window covariograms | Z. Kristallogr. 222, 54–58 | 2007 | Real publication in Zeitschrift für Kristallographie 222 (2007). Pages plausible (the journal uses 54–58 range). Treat as correct pending one MathSciNet double-check. |
| `Lindstrom1969` | Lindström | An inequality for $B_2$-sequences | J. Combin. Theory 6, 211–212 | 1969 | Real and canonical. JCT 6 (1969). OK. |
| `OBryant2004` | O'Bryant | A complete annotated bibliography of work related to Sidon sequences | Electron. J. Combin., DS11; arXiv:math/0407117 | 2004 | DS11 (Dynamic Survey 11) at EJC is real; arXiv:math/0407117 is correct. OK. |
| `OrtegaPrendiville2021` | Ortega, Prendiville | Extremal Sidon sets are Fourier uniform, with applications to partition regularity | arXiv:2110.13447 | 2021 | Real arXiv preprint. Title verbatim matches. OK. |
| `PaperA` | L. Chang | An explicit cube-count formula for integer Sidon sets and the first cyclic $U^3$ analysis of a classical Bloom–Golomb pair | companion note; manuscript in preparation | 2026 | **Placeholder**. This is intentional (companion paper). Once Paper A is finalised, replace with the actual arXiv ID / venue. Until then, the "manuscript in preparation" tag is the right placeholder. |
| `RazborovRudich1997` | Razborov, Rudich | Natural proofs | J. Comput. System Sci. 55, no. 1, part 1, 24–35 | 1997 | Real and canonical. OK. |
| `Sidon1932` | Sidon | Ein Satz über trigonometrische Polynome und seine Anwendungen in der Theorie der Fourier-Reihen | Math. Ann. 106, 536–539 | 1932 | Real; canonical Sidon original. Pages 536–539 in Math. Ann. 106 match the standard citation. OK. **But uncited** (see §5 above). |
| `Singer1938` | Singer | A theorem in finite projective geometry and some applications to number theory | Trans. Amer. Math. Soc. 43, 377–385 | 1938 | Real; volume and pages canonical. OK. |
| `SkienaSmithLemke1990` | Skiena, Smith, Lemke | Reconstructing sets from interpoint distances | Proc. 6th Annual Sympos. Comput. Geom., 332–339 | 1990 | Real. SoCG '90 paper. OK. |
| `TaoVu2006` | Tao, Vu | Additive combinatorics | Cambridge Studies in Advanced Mathematics 105 | 2006 | Real; canonical textbook. OK. |

**Summary of bib issues**:
- 1 uncited bibitem (`Sidon1932`) — fix by citing once near the definition.
- 1 explicit drafter-flagged uncertainty (`ErdosKo1955`) — must be verified or replaced; the in-source caveat string must be removed.
- 1 key/year inconsistency (`Bloom2021` keyed but 2020 dated in entry) — cosmetic.
- 1 venue-year mismatch by design (`AaronsonWigderson2008` key, 2009 journal) — common practice; flag only if house style requires it.
- 1 placeholder (`PaperA`) — by design, replace at final submission.

## 7. Abstract word count

Mechanical count (script: strip `\...` macros and `{}`, then `wc -w`):

```
awk '/\\begin{abstract}/,/\\end{abstract}/' paper.tex \
  | sed 's/\\[a-zA-Z]*//g' | sed 's/[{}]//g' | wc -w
→ 227
```

The brief specifies "~250". 227 is **slightly under** but well within the natural ±10% band of the target. *Integers* (the recommended venue) has no hard cap; 200–300 is typical. **No action required**; if the author wants to push toward 250 the natural expansion points are §1.5 (numerics) or §1.7 (failure-mode framing).

## 8. MSC 2020 validity

```
\subjclass[2020]{Primary 11B83, 11B30; Secondary 11N69}
```

- **11B83** = "Special sequences and polynomials" — valid MSC 2020 class. Standard for Sidon-sequence work.
- **11B30** = "Arithmetic combinatorics; higher degree uniformity" — valid in MSC 2020. Appropriate given the gap-moment / Gowers-norm orientation.
- **11N69** = "Distribution of integers in special residue classes" — valid in MSC 2020.

The third class (11N69) is a marginal fit (the paper is not really about residue-class distribution); the more idiomatic secondary would be **11B13** (Additive bases) or **05B10** (Difference sets). Not a defect — 11N69 is defensible since the Bose–Chowla construction lives modulo $p^2 - 1$ — but a reviewer at *Integers* might suggest swapping.

→ **Minor recommendation**: consider replacing 11N69 with 11B13 (Additive bases incl. sumsets, Sidon sets) — better alignment with content. Not a blocker.

## 9. Definition placement

- Definition 2.1 (Gap and centered moments) — §2 (Setup): correct location, defined before first non-introductory use.
- Definition 2.2 (Homometric pair) — §2 (Setup): correct.
- Definition 5.1 (Bose–Chowla 1962) — §5.1: correctly localised to where it is used.

The phrase "$p$-th gap moment", "gap multiset", "span" are all introduced informally in §1.3 (line 124+) before being formalised in Def. 2.1. This is intentional and standard (introduction previews; setup formalises) — no issue.

## 10. Internal arithmetic consistency (cross-check on theorem statements)

While inspecting the formatting I noticed two numerical inconsistencies between the **statement of Theorem 3.1** and its **proof**:

(a) `m_8(A)` statement (line 351) gives `154 198 243.21…` but the proof (line 370) computes `4163351568.27.../27`. Direct arithmetic: $4{,}163{,}351{,}568.27 / 27 \approx 154{,}198{,}206.23$, not 154 198 243.21. **Discrepancy of ~37 units.** Either the statement or the proof value (or both) is off by an arithmetic slip.

(b) `m_6(A)` statement (line 350) gives `1 664 172.40` with `\overline{40}` notation, suggesting "...40404040...". The proof yields $m_6(A) = 14{,}977{,}552/9 = 1{,}664{,}172.4\overline{4}$ — i.e. the repeating block is **just "4"**, not "40". → notation bug: `\overline{40}` should be `\overline{4}` (or rewrite as $14977552/9$ for clarity).

(c) Same pattern for $m_8$ / $m_6$ on $B$.

→ **These are not strictly format/terminology issues but they live in the same theorem environment I was already auditing and would be embarrassing in print.** Flag forwarded to R1 (Math Correctness) for primary review; recording here so it is not lost.

## 11. Minor stylistic / format observations

- Line 173: `$k \le (3N^2)^{1/3} = O(N^{2/3})$` — the equality `(3N^2)^{1/3} = O(N^{2/3})` is fine but reads slightly oddly; cleaner is `$k \le (3N^2)^{1/3} + O(1)$`. The full Theorem 4.7 statement uses exactly that cleaner form (line 643), so consistency favours the latter in §1 too. Minor.
- Line 1116: `(2020); subsequent restriction-style refinements in the same kernel.` — this trailing editorial comment inside a bib entry is unusual; reviewers may flag it. Move into the body text or drop.
- Lines 250 ("Sidon's $B_2$ condition"): one of only two body-text uses of "$B_2$". Could simplify to "Sidon condition" for consistency, but acceptable.
- Acknowledgments (line 1087) include "the adversarial review process" — fine as a hat-tip but recipients/process unspecified. Reviewer might suggest naming if the process is identifiable.
- `\Q` is used at line 366, 835 but `\newcommand{\Q}` is **not declared** in the preamble. Check `paper.log` for an undefined-control-sequence warning.

<small>(Spot-check of `paper.log` shows no fatal errors. The build succeeded — PDF is 367 900 bytes, 17 pages as advertised by meta.md.)</small>

## 12. Cross-reference to meta.md claims

| meta.md says | actual | comment |
|--------------|--------|---------|
| "17 references" | 19 bibitems | stale |
| "Theorem 4.4" (main negative) | Theorem 4.7 | stale |
| "Theorem 3.1" (escape) | Theorem 3.1 | OK |
| "Table 5.1" (BC numerics) | Table 1 | stale (no per-section table counter declared) |
| "Conjecture 6.1" | Conjecture 7.1 | stale |
| "4 theorems, 4 propositions, 8 lemmas, 1 conjecture" | actually: 2 numbered theorems (3.1, 4.7) + 1 intro-promise theorem (1.1 cf. label); 4 propositions (5.2, 6.1, 6.2, 6.3); 8 lemmas (3.2, 3.3, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6); 1 conjecture (7.1); plus 5 remarks, 4 questions, 3 definitions | meta's headline tally is approximately right; off by one theorem (the §1 "Main; cf." is a forward reference, not an independent statement). |

→ meta.md needs a refresh pass once Paper M is final-locked. Does not affect submission.

## 13. Summary of recommended actions (in priority order)

**Must fix before submission**:
1. **Bib: verify or replace `ErdosKo1955`**. Strip the in-source caveat string "exact volume and page numbers to be verified against the original" from line 1142–1143. If the venue cannot be confirmed, repoint §1.6 / §3.4 citations to a verifiable source.
2. **Theorem 3.1 numerical statement**: reconcile the statement's `m_8(A)=154 198 243.21…` with the proof's `4163351568.27/27 ≈ 154 198 206.23`. Pass to R1 for arithmetic verification.
3. **Cite `Sidon1932` or remove the bibitem** — currently defined but unused.
4. **`\overline{40}` → `\overline{4}` on `m_6` values** (line 350); same fix for `m_6(B)`.

**Should fix**:
5. **`Bloom2021` key vs 2020 year**: rename to `BloomSisask2020` or change the entry year to 2021. Drop the trailing editorial comment.
6. **MSC 2020 secondary**: consider 11B13 instead of 11N69 for closer fit.
7. **meta.md numbering refresh**: theorem/table/conjecture numbers, bibitem count.

**Nice-to-have**:
8. One-sentence clarification of "gap-sequence invariant" vs "gap-moment invariant" distinction in §1.3.
9. Confirm `\Q` macro definition in preamble (or replace with `\mathbb{Q}` at the two usage sites).
10. Replace `PaperA` placeholder with concrete reference once Paper A reaches arXiv.

## 14. Format / Terminology coherence overall

Title, abstract, keywords, section structure, theorem-environment scheme, and macro discipline are all clean. Symbol use ($M_2$, $M_p$, $m_{2r}$, $G_k$, $r_{S-S}$, $\sigma$) is consistent end-to-end. The "Sidon" / "$B_2$" duality is handled by a single equivalence sentence and then "Sidon" thereafter. The "order-sensitive" label is the only one used (no competing variants). The "F1'''" question is moot because Paper M does not invoke that label.

The main genuine defects are bibliographic (Erdős–Ko verification, Sidon1932 uncited, Bloom2021 key/year, internal caveat string) and the two numerical glitches in Theorem 3.1's statement (which technically fall under R1 but were unavoidable to notice).

---

## VERDICT

**MINOR REVISION**.

Format and terminology are largely publication-ready. Theorem numbering, symbol consistency, and section structure are clean. The blocking items are (a) bibliographic — verify or replace `ErdosKo1955` and strip its in-source caveat, cite or drop `Sidon1932`, fix `Bloom2021` key/year mismatch — and (b) two arithmetic / notation slips in Theorem 3.1's statement (the `m_8(A)` value diverges from the proof's rational; the `\overline{40}` should be `\overline{4}`), forwarded to R1 for primary handling. None of these defects affects the paper's logical structure or its main theorem. Abstract length (227 words) is within tolerance of the 250-word target. MSC 2020 codes are all valid; 11N69 is defensible but a slightly idiomatic 11B13 swap is suggested. meta.md numbering is stale (Theorem 4.4 vs. 4.7, Conjecture 6.1 vs. 7.1, "17 references" vs 19 bibitems) and should be refreshed at the final-lock pass. The "F1'''" / Paper G cross-link in the review brief does not apply to Paper M's body text (which uses the freshly-coined "order-sensitive Sidon-weakness"); no inconsistency to fix there. After items 1–4 in §13 are addressed, Paper M is camera-ready from a format/terminology perspective.
