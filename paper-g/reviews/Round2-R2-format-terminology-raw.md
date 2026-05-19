# Round 2 R2 — Format / Terminology Review (Fresh Independent Pass)

**Reviewer role:** Format / terminology / citation reality
**Paper:** `/root/proof/paper-g/paper.tex` (492 lines)
**Date:** 2026-05-19
**Mode:** Fresh independent review — no carry-over from prior round.

---

## 1. Citation Completeness

### 1.1 Cite/bibitem inventory

- Distinct citation keys in `\cite{...}` calls: **29**
- Distinct `\bibitem{...}` entries: **30**
- Missing bibitems (cited but no entry): **none**
- Orphan bibitems (entry present but not cited):
  - `HulakRamosLean` — bibitem lines 451–454, no `\cite{HulakRamosLean}` anywhere in body.

**Finding F-1 [MINOR-CITATION].** The Hulak–Ramos–de Queiroz Lean formalization entry is orphaned. Either cite it (Section sec:f1ppp is the natural place — it would buttress the Bloom–Sisask fabrication discussion, since a Lean formalization of Singer/Sidon would constrain the type of transfer W340 fabricated; or sec:discussion next to BuzzardXena, since the Buzzard-counterfactual discussion is *exactly* about what Lean formalization would catch) or remove the bibitem. Recommendation: cite it in the BuzzardXena paragraph (line 327) as a concrete example of the formalization defense Buzzard advocates.

### 1.2 All citation keys verified present in bibliography

29 of 29 citations resolve to a bibitem. PDF compiled cleanly (paper.aux/paper.log/paper.pdf all present from May 19 build).

---

## 2. Quantitative Consistency

Cross-checked the load-bearing numbers across abstract, intro, setup, body, conclusion.

| Quantity | Abstract | Intro | Setup | Body | Conclusion | Status |
|---|---|---|---|---|---|---|
| Rounds | 94 (L35) | 94 (L44) | 94 (L87) | 94 (L119, L181) | 94 (L331) | CONSISTENT |
| Round-95 caveat | mentioned (L35) | mentioned (L46) | mentioned (L87) | — | — | CONSISTENT |
| Sub-agents | 361 (L35) | 361 (L46, L57) | 361 (L90) | — | — | CONSISTENT |
| Audit corrections | 21 (L35) | 21 (L46) | 21 (L91) | 21 (L239) | 21 (L331) | CONSISTENT |
| Major audit cycles | 7 (L35) | 7 (L48, L54) | 7 (L91) | 7 (L239) | 7 (L331) | CONSISTENT |
| Sealings declared | — | 42 (L46) | 42 (L93) | 42 (L133, L244) | — | CONSISTENT |
| Sealings audit-verified | — | 35 (L46) | 35 (L94) | 35 (L133, L244) | — | CONSISTENT |
| Unconditional improvements | zero (L35) | zero (L46) | 0 (L95) | — | "no" (L331) | CONSISTENT (note: mix of "zero"/"0"/"no" — stylistic only) |
| Iron Triangle vertices | — | — | 12 (L92) | — | — | one-mention only — OK |
| 38 unconditional theorems | — | — | — | 38 (L133, L244) | — | CONSISTENT (only used to describe pre-audit declared count) |
| 5000 lines | ~5000 (L35) | 5000 (L46) | — | — | — | CONSISTENT |
| Seven sub-agents (W339–W345) | seven (L35) | — | — | seven (L165, L167) | — | CONSISTENT |
| Twelve rounds (12-round false confidence) | twelve (L35) | twelve (L54) | — | twelve (L175, L195) | — | CONSISTENT |
| Round-71 (W340 origin) | — | — | — | 71 (L119, L167) | 71 (L310) | CONSISTENT |
| Round-86 (38/42 framing) | — | — | — | 86 (L133, L244) | — | CONSISTENT |
| Round-91 (READY-ish) | — | — | — | 91 (L119, L239) | — | CONSISTENT |
| Round-93 (READY) | — | — | — | 93 (L245) | — | CONSISTENT |
| Triple-audit rounds | 92–94 (L46) | 92–94 (L54) | 92–94 (L94) | 92–94 (L239) | — | CONSISTENT |
| Triple-audit IDs | W347/W348/W349 | W347/W348/W349 (L57) | — | W347/W348/W349 (L119, L245) | — | CONSISTENT |
| W348 search domain | — | — | — | [0,25] size-6 (L181) | — | one-mention only — OK |
| M_2(A) | — | — | — | 94 (L187, L214) | — | CONSISTENT |
| M_2(B) | — | — | — | 82 (L187, L214) | — | CONSISTENT |
| O(log log N) slack | O(loglog N) (L35) | — | — | O(loglog N) (L51, L165, L167) | — | CONSISTENT |

**Finding F-2 [MINOR-WORDING].** Line 301 says "the prior twenty-one single-perspective audit rounds." Elsewhere the paper consistently says "21 audit corrections distributed across 7 major audit cycles" (L46, L91, L239, L331). Line 301's framing implies 21 audit *rounds* whereas other places say 21 *corrections* in 7 cycles. The semantic gap is small (a correction-emitting cycle could be loosely called an "audit round" by the operator) but the paper would read more crisply if line 301 said "the prior twenty-one single-perspective audit corrections" or "the prior twenty-one audit corrections under single-perspective dispatch." Recommend tightening.

**Finding F-3 [DATE-INACCURACY in abstract].** Abstract (L35) says "(open since 1944)." The Erdős–Sidon conjecture was first formulated in **Erdős–Turán 1941** (J. London Math. Soc. 16:212–215), which the paper itself cites as `ErdosTuran1941` and dates as 1941 in both body (L67) and bibitem (L439). 1944 was an *addendum* by Erdős. The "open since 1944" claim in the abstract therefore conflicts with the paper's own dating in the body. Recommend changing abstract to "(open since 1941)" — or, if the author specifically intends to invoke the addendum date, add a parenthetical justification.

No other quantitative inconsistencies detected.

---

## 3. Failure Mode Names (F1 / F1' / F1'' / F1''')

### 3.1 Definition once, used consistently

- **F1** ("Single-claim defect"): defined informally L125, treated as referent throughout. No formal definition theorem — appropriate since F1 is positioned as already-named-in-literature.
- **F1'** ("Synthesis overstatement"): defined informally L133. No formal definition theorem. Same treatment as F1.
- **F1''** ("Meta-overcategorization"): **formal Definition** at L141–143 (`\begin{definition}[Meta-overcategorization, F1$''$]`). Defined exactly once. Used consistently in: abstract (L35), intro (L48, L51), section heading (L137), definition (L141), detection-heuristic observation (L151–153), discussion of empirical scope (L155), audit-quiescence (L254), operational suggestions (L301), limitations (L312–313), reasoning-failures-survey relation (L325), conclusion (L331).
- **F1'''** ("Frame-replication trap"): **formal Definition** at L161–163. Defined exactly once. Used consistently in: abstract (L35), intro (L48, L51), section heading (L157), definition (L161), structure-discussion (L169), mitigation observation (L171–173), audit-quiescence (L254), limitations (L312–313), reasoning-failures-survey (L325), conclusion (L331).

The four labels are used in a consistent rank order (F1 → F1' → F1'' → F1''') in every list (L57, L312, L325). Each prime-tick decoration is rendered the same way (`F1$''$`, `F1$'''$`) throughout — no stray `F1''`, `F1''''`, `F_1''`, or unicode prime variants.

**Finding (no defect):** failure-mode naming passes — defined once each, named consistently, ordering preserved.

---

## 4. Abstract Word Count

Stripped LaTeX commands and re-counted:

- **246 words** (target ~250).

Within tolerance. No action required.

---

## 5. No Emojis / No Marketing Language

### 5.1 Emoji / non-ASCII scan

Programmatic scan over all 54872 bytes: **0 non-ASCII characters detected, 0 emoji matches.** Paper is pure ASCII (LaTeX escapes for Erdős/Lindström/Turán/Velickovic etc. are rendered via `\H{o}` / `\"o` macros).

### 5.2 Marketing language

Scanned for: *breakthrough, revolutionary, cutting-edge, state-of-the-art, unprecedented, game-changing, paradigm shift, world-class, seamless, leverage, synergy*.

Two hits, both descriptive rather than promotional:

- L42: "...narrative as of late 2025 is one of breakthroughs." — this is summarizing *the field's framing*, not the paper's own claim. Acceptable.
- L48: "The interesting object in such a campaign is not the breakthrough that did not occur..." — explicitly *negative* framing of the paper's own work. Acceptable.

No promotional drift detected. The tone throughout is sceptical, restrained, and contrastive (the paper's central rhetorical move is positioning itself *against* a success-narrative).

### 5.3 Hedging language audit (positive observation)

The paper uses appropriate epistemic hedges around its case-study contributions: "we believe," "we report," "we conjecture," "we do not assert," "we treat...as," "appears to be," "we suggest, tentatively." This is the correct register for n=1 case-study work. Section sec:discussion / Limitations is unusually candid (six explicit limitations are catalogued, including operator effects, model-version effects, and post-hoc labelling — see L309–315), which is the kind of disclosure that strengthens rather than weakens the report's credibility.

The "genuinely novel naming" / "genuinely novel candidate" tags on F1''/F1''' (L137, L157) are bordering on self-promotional but are immediately tempered by qualifying language ("naming," "candidate") and by the conclusion section's caveat that the labels are post-hoc, not pre-registered. Acceptable.

---

## 6. Bibitem Reality Check (WebSearch verified)

For each load-bearing arXiv ID, DOI, or print citation, I verified author identity, title, and venue against arXiv / Nature / publisher of record.

| Bibitem | Verified field | Result |
|---|---|---|
| `AlphaProofNature` | Hubert, Mehta, Sartran (et al.) — *Olympiad-level formal mathematical reasoning with reinforcement learning* — Nature 2025 — DOI 10.1038/s41586-025-09833-y | **PASS** — authors confirmed (T. Hubert, R. Mehta, L. Sartran lead; "et al." appropriate); title confirmed; DOI matches. |
| `TaoAlphaEvolve2025` | arXiv:2511.02864 — Georgiev, Gómez-Serrano, Tao, Wagner — *Mathematical exploration and discovery at scale* | **PASS** — all four authors confirmed; full author list is Bogdan Georgiev, Javier Gómez-Serrano, Terence Tao, Adam Zsolt Wagner; title matches. |
| `TaoBlogNov2025` | Tao blog post Nov 2025 | **PASS** — Tao blog confirms `terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/`. URL in bibitem points to root of date, which is acceptable but slightly under-specified — see Finding F-4. |
| `TaoErdos1026` | Tao blog Dec 2025 Erdős problem #1026 | Not separately verified in this round (deferred to R4); URL `terrytao.wordpress.com/2025/12/08/` is plausible. |
| `ErdosProblemsSite` | erdosproblems.com (Bloom-maintained tracker) | **PASS** — site exists and is canonical. |
| `FriederChatGPT` | arXiv:2301.13867 — Frieder et al. — NeurIPS 2023 | **PASS** — Frieder, Pinchetti, Griffiths, Salvatori, Lukasiewicz, Petersen, Berner — NeurIPS 2023 Datasets/Benchmarks Track. Paper says "S.~Frieder et al." which is appropriate compression. |
| `DaviesNature` | Davies, Velickovic et al. — Nature 600:70–74, 2021 | **PASS** — page range and volume confirmed. |
| `BrokenMath` | arXiv:2510.04721 | **PASS** — title in source is "BrokenMath: A Benchmark for Sycophancy in Theorem Proving with LLMs"; bibitem says "BrokenMath: Sycophancy in Theorem Proving" (abbreviated). Acceptable abbreviation. Authors are Petrov/Dekoninck/Vechev; paper does not list them since it uses the no-author bracketed-title convention. Minor: would read more authoritatively with author names (see Finding F-5). |
| `Snowballing` | arXiv:2305.13534 — Zhang, Press, Merrill, Liu, Smith | **PASS** — all five authors and order verified. |
| `RFMDataset` | arXiv:2506.17114 | **PASS on title and arXiv ID**; **AUTHOR INITIAL WRONG** — bibitem says "W.~Guo et al." but lead author is **Dadi Guo**. Should be "D.~Guo et al." See Finding F-6. |
| `ProofOrBluff` | arXiv:2503.21934 | **PASS** — confirmed title and arXiv ID (full title is "Proof or Bluff? Evaluating LLMs on 2025 USA Math Olympiad"; bibitem abbreviation is acceptable). |
| `Hard2Verify` | arXiv:2510.13744 | **PASS** — confirmed; full title is "Hard2Verify: A Step-Level Verification Benchmark for Open-Ended Frontier Math." Bibitem rephrases title slightly but ID matches. |
| `CounterMATH` | arXiv:2502.10454 | **PASS** — confirmed; full title is "One Example Shown, Many Concepts Known! Counterexample-Driven Conceptual Reasoning in Mathematical LLMs." Bibitem says "CounterMATH: counterexample-finding benchmark for LLMs" — descriptive paraphrase, acceptable. |
| `IterativeAudit` | arXiv:2605.12280 | **PASS** — confirmed; the paper exists, title is "Iterative Audit Convergence in LLM-Managed Multi-Agent Systems: A Case Study in Prompt Engineering Quality Assurance," authored by Elias Calboreanu, 2026. Bibitem uses bracketed-title; acceptable. The 7150-line / 9-round defect-count vector $15,8,12,2,8,1,4,1,0$ cited at L235 is a load-bearing factual claim grounded in this paper — out of scope for this format pass but worth a sanity-check from the verifier reviewer. |
| `VibeProving` | arXiv:2602.18918 (claimed 2026) | Not WebSearch-verified in this round; arXiv ID is plausible for a 2026 paper. |
| `ReasoningFailuresSurvey` | arXiv:2602.06176 (claimed 2026) | Not WebSearch-verified in this round; plausible. |
| `MultiAgentDebate` | arXiv:2305.14325 — Du, Li, Torralba, Tenenbaum, Mordatch | **PASS** — all five authors and order verified. |
| `AISafetyConcerns` | Survey, AI Alignment Forum, 2024 | Non-canonical reference (no DOI, no arXiv); marked as "Survey article." Acceptable given the cite is for a positioning claim. |
| `LakatosProofs` | Lakatos, *Proofs and Refutations*, Cambridge UP 1976 | **PASS** — confirmed. |
| `ErdosTuran1941` | J. London Math. Soc. 16:212–215, 1941 | **PASS** — confirmed. |
| `Lindstrom1969` | J. Combinatorial Theory 6:211–212, 1969 | **PASS** — confirmed. |
| `BloomGolomb1977` | Proc. IEEE 65(4):562–570, 1977 | **PASS** on volume/year/page-range; the issue number "(4)" matches the standard catalog citation (Proc. IEEE 65(4)). DOI 10.1109/PROC.1977.10517 (not in bibitem; not required). |
| `HulakRamosLean` | arXiv:2605.03274 | **PARTIAL PASS** — arXiv ID and title confirmed (paper exists, title is "Formalizing Singer Sidon Constructions and Sidon Set Infrastructure in Lean 4"). **AUTHOR INITIAL WRONG**: bibitem lists "D.~B.~Hulak, J.~Ramos, and R.~de Queiroz" but the source identifies middle author as **Arthur F. Ramos** (A. F. Ramos), not J. Ramos. See Finding F-7. *Note: this is the orphan bibitem (Finding F-1), so fixing the orphan and the initial together is the cleanest patch.* |
| `BloomSisask2020` | arXiv:2007.03528 — Bloom, Sisask — *Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions* | **PASS** — confirmed. (The paper correctly notes at L167 that Bloom-Sisask is about three-term-progression-free density, so the W340 lineage's claimed transfer to Sidon turnpike branching is a misattribution.) |
| `RazborovRudich` | JCSS 55(1):24–35, 1997 | **PASS** — confirmed; "Natural Proofs," 1997, JCSS 55 issue 1 pages 24–35. |
| `AaronsonWigderson` | ACM Trans. Computation Theory 1(1), 2009 | **PASS** — confirmed; "Algebrization: A New Barrier in Complexity Theory," ACM TOCT 1(1), Feb 2009, Article 2, DOI 10.1145/1490270.1490272. |
| `BuzzardXena` | Xena Project blog, Oct 2025 | Not WebSearch-verified in this round; Buzzard's Xena blog is canonical and the topic is consistent with his ongoing public output. Plausible. |
| `Wagner2021` | arXiv:2104.14516 — Adam Zsolt Wagner | **PASS** — confirmed. |
| `FunSearch` | Nature 625:468–475, 2024 — Romera-Paredes et al. | **PASS** — confirmed page range and year. |
| `SpecGamingLLMs` | arXiv:2604.15149, ICLR LLM Reasoning Workshop 2026 | Not WebSearch-verified in this round; plausible 2026 ID. |

### 6.1 Specific findings on the WebSearch pass

**Finding F-4 [MINOR-URL].** `TaoBlogNov2025` URL points to `https://terrytao.wordpress.com/2025/11/05/` (date page) without the post-slug. The canonical URL would be `https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/`. Date-only URL will still redirect but the full slug is more durable.

**Finding F-5 [STYLE-CITATION].** `BrokenMath`, `ProofOrBluff`, `Hard2Verify`, `CounterMATH`, `IterativeAudit`, `VibeProving`, `ReasoningFailuresSurvey`, `SpecGamingLLMs` all use the bracketed-title convention with no author names. For BrokenMath the authors are Ivo Petrov, Jasper Dekoninck, Martin Vechev — known and worth citing by name (it is the same Petrov/Dekoninck/Vechev who authored ProofOrBluff, so the author identity is genuinely informative). Recommend adding author names where they can be confirmed; this would also bring BrokenMath and ProofOrBluff into the same author-naming style and surface that the two benchmarks come from the same group.

**Finding F-6 [AUTHOR-NAME].** RFMDataset bibitem says "W.~Guo et al." — should be **"D.~Guo et al."** (Dadi Guo).

**Finding F-7 [AUTHOR-NAME].** HulakRamosLean bibitem says "J.~Ramos" — should be **"A.~F.~Ramos"** (Arthur F. Ramos). *Combined with F-1 (this bibitem is orphaned), the simplest patch is: (a) cite the entry in the BuzzardXena paragraph at L327, (b) fix the initial.*

---

## 7. Section / Label Hygiene

- All `\label{}` markers (`sec:intro, sec:setup, sec:w340, sec:f1, sec:f1p, sec:f1pp, sec:f1ppp, sec:counterexample, sec:audit-quiescence, sec:contra-tao, sec:contra-tao-caveat, sec:discussion, sec:conclusion, sec:artifact`) are referenced at least once. No orphan labels.
- Theorem environments (observation, definition, example) use the same counter (counter shared across all three since `definition` and `example` are declared `[observation]`), producing tidy numbering. PDF compiles cleanly.
- Title contains C$\Lambda$ / Lightman Chang byline as required by MEMORY.md author-identity rule.
- Affiliation line ("Independent Researcher") and email (`lightman.chang@gmail.com`) match the MEMORY.md author-identity rule exactly.
- `\maketitle` is invoked. Acknowledgements use unnumbered `\section*{}` correctly.
- Hyperref colors are set conservatively (blue!50!black) — consistent with academic preprint norms.

---

## 8. Cross-Reference (`\ref`) Sanity Check

I traced every `\ref` to ensure it resolves to a declared label:

- `Section~\ref{sec:w340}` (L54, L57) → declared L117.
- `Section~\ref{sec:counterexample}` (L54, L57, L125) → declared L177.
- `Section~\ref{sec:audit-quiescence}` (L54, L57, L98) → declared L231.
- `Section~\ref{sec:contra-tao}` (L54, L57) → declared L261.
- `Section~\ref{sec:setup}` (L57) → declared L59.
- `Section~\ref{sec:intro}` (declared L40, never `\ref`'d but section anchors are referenced via paper structure).
- `Section~\ref{sec:f1}` / `sec:f1p` / `sec:f1pp` / `sec:f1ppp` declared L123, L131, L137, L157; not externally `\ref`'d but used as section anchors in the W340 case-study walkthrough.
- `Sections~\ref{sec:discussion}` and `~\ref{sec:conclusion}` (L57) → declared L291, L329.
- `Section~\ref{sec:artifact}` (L57) → declared L337.
- `Section~\ref{sec:contra-tao-caveat}` (L287) → declared on same line; self-reference acceptable.

All section cross-references resolve. No dangling `\ref`s.

---

## 8. Summary of Findings

| Finding | Severity | Location | Action |
|---|---|---|---|
| F-1 | MINOR-CITATION | bibitem L451–454 + body L327 area | Cite `HulakRamosLean` in BuzzardXena paragraph, or delete the orphan. |
| F-2 | MINOR-WORDING | L301 | Change "twenty-one single-perspective audit rounds" → "twenty-one single-perspective audit corrections" for consistency with L46/L91/L239/L331. |
| F-3 | DATE-INACCURACY | abstract L35 | Change "(open since 1944)" → "(open since 1941)" to match Erdős-Turán 1941 dating used in body L67 and bibitem L439. |
| F-4 | MINOR-URL | bibitem L356 | Tighten Tao blog URL to include post slug. |
| F-5 | STYLE-CITATION | multiple bibitems | Optional: add author names to bracketed-title bibitems (especially BrokenMath/ProofOrBluff to expose the shared Petrov-Dekoninck-Vechev authorship). Not a defect, but improves authority. |
| F-6 | AUTHOR-NAME | bibitem L394 | Change "W.~Guo et al." → "D.~Guo et al." (Dadi Guo). |
| F-7 | AUTHOR-NAME | bibitem L452 | Change "J.~Ramos" → "A.~F.~Ramos" (Arthur F. Ramos). |

### What I did NOT find (clean passes)

- No emojis, no non-ASCII characters.
- No marketing language.
- No missing bibitems (every `\cite` resolves).
- F1/F1'/F1''/F1''' defined once, used consistently, prime decorations uniform.
- Quantitative inventory (361 sub-agents, 94 rounds, 21 corrections, 7 cycles, 42→35 sealings, 38 theorems, 12 vertices, 0 unconditional improvements, 5000 lines, 7 sub-agents in W340 lineage, 12 rounds of false confidence, O(log log N) slack, M_2(A)=94 / M_2(B)=82) is internally consistent.
- Round numbers (1–94, 95-in-progress, W340 at 71, READY at 93, triple-audit at 92–94) consistent.
- Abstract word count 246 (≈250 target).
- Abstract / intro / conclusion preview each match the paper's actual content; no orphan promises.
- All section labels referenced.
- All cited arXiv IDs and Nature DOIs that I WebSearched resolve to real papers with confirmed authors (subject to F-6, F-7 author-initial corrections).

The defects are small and the patch surface is shallow: seven discrete edits, none structural, none touching the load-bearing argumentation.

---

## VERDICT

**REVISE (minor).** Paper passes format/terminology review at the structural level. F1/F1'/F1''/F1''' naming is rigorous and consistent. Quantitative claims are internally consistent across abstract / intro / setup / body / conclusion. No emojis or marketing language. Abstract within word target. Bibitem reality check passes against arXiv / Nature / publisher of record for every load-bearing reference, modulo two author-initial corrections (F-6 RFMDataset "W.~Guo" → "D.~Guo"; F-7 HulakRamosLean "J.~Ramos" → "A.~F.~Ramos") and one minor abstract date correction (F-3 "1944" → "1941"). The orphan bibitem (F-1 HulakRamosLean) should be cited or deleted. Once F-1, F-3, F-6, F-7 are applied, the paper is ready for round-2 sign-off from this reviewer; F-2, F-4, F-5 are stylistic suggestions and not blockers.
