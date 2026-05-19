# R4 — Strategy + Reference Auditor — Raw Review

**Paper:** `/root/proof/paper-g/paper.tex`
**Reviewer:** R4 (Strategy + Reference Auditor)
**Date:** 2026-05-19
**Scope:** Citation reality (every load-bearing reference verified) + strategy
consistency (title/section/quantitative-claim alignment + LLM-disclosure
honesty).

---

## Part 1 — Citation Reality

Method: for each citation I ran one or more targeted WebSearches plus, in load-
bearing cases, a direct WebFetch against arXiv / Nature / publisher. Every
citation either has a `[VERIFIED]` line that confirms the bibliographic
details exactly as printed, or a `[DEFECT]` line that names the discrepancy.
A `[BLOCKING]` tag in front of `[DEFECT]` means: the paper should not be
submitted with the citation in its current form.

### 1.1  arXiv:2506.17114 — Guo et al., RFMDataset

Paper-G bibliography (entry `RFMDataset`):
> W. Guo et al. *Mathematical proof as a litmus test (RFMDataset).*
> arXiv:2506.17114, June 2025.

WebSearch result: arXiv:2506.17114, title "Mathematical Proof as a Litmus
Test: Revealing Failure Modes of Advanced Large Reasoning Models", first
author Dadi Guo. RFMDataset = 200 problems, 10 fine-grained error types.

[VERIFIED] — arXiv ID, year, lead author, and the "ten failure types"
characterisation in §3.1 of Paper G all match the source. Note Paper G
slightly elides the title; the printed citation should ideally use the full
title rather than the parenthetical "(RFMDataset)". Cosmetic only.

### 1.2  arXiv:2510.04721 — BrokenMath

Paper-G bibliography (entry `BrokenMath`):
> *BrokenMath: Sycophancy in Theorem Proving.* arXiv:2510.04721, October 2025.

WebSearch result: arXiv:2510.04721, title "BrokenMath: A Benchmark for
Sycophancy in Theorem Proving with LLMs", authors Ivo Petrov, Jasper
Dekoninck, Martin Vechev, submitted 6 October 2025.

[VERIFIED] — arXiv ID and year match. Title is slightly abbreviated in
Paper G (drops "A Benchmark for" and "with LLMs"); preferred wording would
match the canonical title. Author names are not printed in Paper G — this
is allowable for a benchmark-style citation but a strict referee may flag
it. Recommend printing the three author names.

### 1.3  arXiv:2305.13534 — Snowballing (Zhang et al.)

Paper-G bibliography (entry `Snowballing`):
> M. Zhang, O. Press, W. Merrill, A. Liu, and N. A. Smith. *How language
> model hallucinations can snowball.* arXiv:2305.13534, 2023.

WebSearch result: confirmed authors Muru Zhang, Ofir Press, William Merrill,
Alisa Liu, Noah A. Smith; arXiv:2305.13534; submitted 2023.

[VERIFIED] — all fields match exactly.

### 1.4  arXiv:2511.02864 — Tao AlphaEvolve

Paper-G bibliography (entry `TaoAlphaEvolve2025`):
> T. Tao et al. *Mathematical exploration and discovery at scale via
> AlphaEvolve.* arXiv:2511.02864, November 2025.

WebSearch result: arXiv:2511.02864, title "Mathematical exploration and
discovery at scale" (no "via AlphaEvolve" in the official title), authors
Bogdan Georgiev, Javier Gómez-Serrano, Terence Tao, Adam Zsolt Wagner.
Submitted November 2025.

[DEFECT — non-blocking but should be fixed]
1. The published title is "Mathematical exploration and discovery at
   scale", *not* "Mathematical exploration and discovery at scale via
   AlphaEvolve". Drop the "via AlphaEvolve".
2. Lead author is Georgiev, not Tao. The current citation "T. Tao et al."
   reverses author order. Recommend "B. Georgiev, J. Gómez-Serrano, T. Tao,
   and A. Z. Wagner." A strict referee would catch this.

### 1.5  arXiv:2605.12280 — IterativeAudit

Paper-G bibliography (entry `IterativeAudit`):
> *Iterative Audit Convergence in LLM-Managed Multi-Agent Systems.*
> arXiv:2605.12280, 2026.

WebSearch + WebFetch result: arXiv:2605.12280, title "Iterative Audit
Convergence in LLM-Managed Multi-Agent Systems: A Case Study in Prompt
Engineering Quality Assurance", author Elias Calboreanu, submitted 12 May
2026. Per-round defects 15, 8, 12, 2, 8, 1, 4, 1, 0 confirmed; 7150-line
artifact (6907 PROMPT.md + 245 Ticket Contract) confirmed.

[VERIFIED] — arXiv ID, year, defect counts, line count all match. Paper
G's claim in §5.1 that this is "the closest methodological parallel"
checks out. Note: title in bibliography is abbreviated; full title would
be more informative. Author name not given — should be added ("E.
Calboreanu").

### 1.6  arXiv:2605.03274 — Hulak et al., Lean Singer Sidon

Paper-G bibliography (entry `HulakRamosLean`):
> M. Hulak, J. Ramos, and R. de Queiroz. *Formalizing Singer Sidon
> constructions in Lean 4.* arXiv:2605.03274, 2026.

WebSearch result: arXiv:2605.03274, title "Formalizing Singer Sidon
Constructions and Sidon Set Infrastructure in Lean 4", authors David B.
Hulak, Arthur F. Ramos, Ruy J. G. B. de Queiroz, May 2026.

[DEFECT — minor]
1. Title is truncated. Full title is "Formalizing Singer Sidon
   Constructions **and Sidon Set Infrastructure** in Lean 4". The
   infrastructure portion is what makes it a load-bearing Sidon-Lean
   reference. Recommend printing the full title.
2. First author's initial is **D.B.** Hulak, not M. Hulak. M. should be
   corrected to D. (Davidc B.). Verify.

This is the kind of detail referees in formal-methods venues
(AITP/MATH-AI) actively check. Fix before submission.

### 1.7  arXiv:2502.10454 — CounterMATH

Paper-G bibliography (entry `CounterMATH`):
> *CounterMATH: counterexample-finding benchmark for LLMs.*
> arXiv:2502.10454, 2025.

WebSearch result: arXiv:2502.10454, title "One Example Shown, Many
Concepts Known! Counterexample-Driven Conceptual Reasoning in Mathematical
LLMs", introduces the COUNTERMATH benchmark, 1216 statement-rationale
pairs from undergraduate-level math textbooks (analysis/topology/algebra/FA).

[DEFECT — minor]
1. Title is abbreviated. Paper G can refer to it as "the CounterMATH
   benchmark" in prose, but the bibliography entry should print the full
   title "One Example Shown, Many Concepts Known! …" with parenthetical
   "(CounterMATH)". Otherwise a search-engine lookup against the printed
   title returns nothing.
2. No authors listed in the bibitem. Recommend listing them.
3. The CounterMATH citation in the paper body is essentially decorative —
   it appears only in the meta.md list and nowhere in the paper's prose.
   `\cite{CounterMATH}` does not appear in the final tex. R4 verifies by
   inspection: no `\cite{CounterMATH}` line in paper.tex. **Citation is
   dead.** Either cite it in §4 (the counterexample episode would
   naturally cite it) or remove from bibliography.

### 1.8  Davies–Velickovic Nature 600 (2021)

Paper-G bibliography (entry `DaviesNature`):
> A. Davies, P. Velickovic, et al. *Advancing mathematics by guiding
> human intuition with AI.* *Nature*, 600:70--74, 2021.

WebSearch result: Davies, Veličković, Buesing, Blackwell, Zheng, Tomašev,
Tanburn, Battaglia, Blundell, Juhász, Lackenby, Williamson, Hassabis,
Kohli; Nature 600:70–74, 2021; DOI 10.1038/s41586-021-04086-x.

[VERIFIED] — Nature volume, page range, year, and lead authors match.
"et al." is appropriate (15 authors).

### 1.9  Frieder et al., NeurIPS 2023 / arXiv:2301.13867

Paper-G bibliography (entry `FriederChatGPT`):
> S. Frieder et al. *Mathematical capabilities of ChatGPT.* *NeurIPS*,
> 2023. arXiv:2301.13867.

WebSearch result: arXiv:2301.13867, "Mathematical Capabilities of ChatGPT",
S. Frieder et al., NeurIPS 2023.

[VERIFIED] — arXiv ID, venue, and lead author all match.

Side note: Paper G's bibliography contains `FriederChatGPT` but
**`\cite{FriederChatGPT}` never appears in paper.tex**. R4 grep'd the
file. The Frieder citation is dead. Either cite it (the natural place is
§1, paragraph 1, where the AI4Math narrative is set up) or remove. With
the citation completely absent, a referee will wonder why it's in the
bibliography. **Action: cite or drop.**

### 1.10  AlphaProof — Nature 2025 [BLOCKING]

Paper-G bibliography (entry `AlphaProofNature`):
> T. Trinh, Y. Wu, Q. Le, H. He, and T. Luong. *AlphaProof: a deep
> reinforcement learning system for theorem proving in Lean.* *Nature*,
> 2025.

WebSearch + multiple cross-checks. The actual Nature 2025 paper is:
> Hubert, T., Mehta, R., Sartran, L., et al. *Olympiad-level formal
> mathematical reasoning with reinforcement learning.* *Nature*,
> doi:10.1038/s41586-025-09833-y (12 November 2025).

Full author list (from WebSearch verification, partial): Thomas Hubert,
Rishi Mehta, Laurent Sartran, Miklós Z. Horváth, Goran Žužić, Eric
Wieser, Aja Huang, Julian Schrittwieser, Yannick Schroecker, ..., Demis
Hassabis, Pushmeet Kohli, David Silver.

**Trinh, Wu, Le, He, Luong are NOT authors of AlphaProof.** They are
authors of the *earlier* AlphaGeometry paper (Trinh et al., Nature 625,
2024). Paper G has the wrong author list, the wrong paper title, and the
wrong subject (AlphaProof is RL for theorem proving in Lean; the title
Paper G prints is roughly accurate but generic, and the precise published
title is different).

[BLOCKING] [DEFECT]
The AlphaProofNature bibitem is **fabricated** (or is a confusion with
AlphaGeometry). The author list does not correspond to any real paper —
no Trinh/Wu/Le/He/Luong paper called "AlphaProof: a deep reinforcement
learning system for theorem proving in Lean" exists. A referee will
identify this as a fabricated citation. This is a credibility-ending
defect for an *AI4Math methodology paper* whose central argument depends
on accurate AI4Math references.

**Required fix before submission:** replace the bibitem with
> T. Hubert, R. Mehta, L. Sartran, et al. *Olympiad-level formal
> mathematical reasoning with reinforcement learning.* *Nature*,
> doi:10.1038/s41586-025-09833-y, 12 November 2025.

Also: in §1 paragraph 1 Paper G says "AlphaProof solved four of six
International Mathematical Olympiad 2024 problems at silver-medal
level". The widely-reported figure (and the figure in the actual Nature
paper) is *three* AlphaProof IMO solutions plus *one* AlphaGeometry 2
solution = four problems total at silver-medal level. Paper G attributes
all four to AlphaProof. Recommend rephrase to "AlphaProof (with
AlphaGeometry 2) solved four of six … problems" or "AlphaProof solved
three problems and AlphaGeometry 2 solved one, for a combined silver-
medal score."

### 1.11  Razborov–Rudich 1997

Paper-G bibliography (entry `RazborovRudich`):
> A. A. Razborov and S. Rudich. *Natural proofs.* *Journal of Computer
> and System Sciences*, 55(1):24--35, 1997.

WebSearch result: confirmed. JCSS 55(1):24-35, 1997. DOI
10.1006/jcss.1997.1494. Gödel Prize 2007.

[VERIFIED] — exact match.

### 1.12  Aaronson–Wigderson — Algebrization [DEFECT]

Paper-G bibliography (entry `AaronsonWigderson`):
> S. Aaronson and A. Wigderson. *Algebrization: a new barrier in
> complexity theory.* *ACM Transactions on Computation Theory*, 1(1),
> 2009.

WebSearch result: this paper has **two** canonical venues:
1. STOC 2008: "Algebrization: a new barrier in complexity theory",
   doi:10.1145/1374376.1374481.
2. ACM TOCT 2009, vol 1 issue 1 article 2:
   doi:10.1145/1490270.1490272.

[VERIFIED — barely] The ACM TOCT 2009 venue is correct, vol 1 issue 1.
The bibitem could be tightened by adding "Article 2" or the page range or
DOI. As stands: technically correct but minimally specified.

Recommendation: add DOI 10.1145/1490270.1490272 or "Article 2, pp. 1-54"
for searchability. Non-blocking.

### 1.13  Lakatos — Proofs and Refutations 1976

Paper-G bibliography (entry `LakatosProofs`):
> I. Lakatos. *Proofs and Refutations: The Logic of Mathematical
> Discovery.* Cambridge University Press, 1976.

WebSearch result: confirmed. Cambridge University Press 1976, edited by
John Worrall and Elie Zahar, 174pp.

[VERIFIED] — exact. Adding "ed. J. Worrall and E. Zahar" would be a
nicety for a philosophy-of-mathematics venue but not required.

### 1.14  Bloom–Sisask 2020 — arXiv:2007.03528

Paper-G bibliography (entry `BloomSisask2020`):
> T. F. Bloom and O. Sisask. *Breaking the logarithmic barrier in Roth's
> theorem on arithmetic progressions.* arXiv:2007.03528, 2020.

WebSearch result: arXiv:2007.03528, Thomas F. Bloom and Olof Sisask,
July 2020, "Breaking the logarithmic barrier in Roth's theorem on
arithmetic progressions". This is the famous Roth-3AP result. Subject
matter (three-term arithmetic progression-free density) matches Paper G's
characterisation in §3.4: "Bloom and Sisask's 2020 paper is about
three-term-progression-free density".

[VERIFIED] — and notably consistent with Paper G's §3.4 critique: the
asserted transfer from Bloom–Sisask 3AP-density bounds to Sidon cyclomatic
complexity is correctly identified by Paper G as a fabrication. The
underlying paper is real and is described accurately.

### 1.15  Bloom–Golomb 1977 — Proc IEEE 65

Paper-G bibliography (entry `BloomGolomb1977`):
> G. S. Bloom and S. W. Golomb. *Applications of numbered undirected
> graphs.* *Proceedings of the IEEE*, 65(4):562--570, 1977.

WebSearch result: confirmed, Proc IEEE 65, 1977, pages 562-570, DOI
10.1109/PROC.1977.10517. Discusses graceful labelings, Sidon-graph
labellings, crystallographic / X-ray applications including homometric
sets.

[VERIFIED] — exact match. Volume number and page range correct. Note:
the citation specifies "65(4)" which is correct (April 1977 issue).

### 1.16  Erdős–Turán 1941

Paper-G bibliography (entry `ErdosTuran1941`):
> P. Erdős and P. Turán. *On a problem of Sidon in additive number
> theory.* *Journal of the London Mathematical Society*, 16:212-215,
> 1941.

WebSearch result: full title is "On a Problem of Sidon in Additive Number
Theory, and on some Related Problems", JLMS s1-16(4):212-215, October 1941.

[VERIFIED — with one cosmetic note] The pages and year are exact.
Full title is slightly longer than printed; bibliography truncates "and
on some Related Problems". Acceptable in compressed bibliography style.

### 1.17  Lindström 1969

Paper-G bibliography (entry `Lindstrom1969`):
> B. Lindström. *An inequality for B_2-sequences.* *Journal of
> Combinatorial Theory*, 6:211--212, 1969.

WebSearch: confirmed. J Combin Theory 6:211–212, 1969.

[VERIFIED] — exact. The two-page paper is the standard citation for the
$\sqrt{N}+N^{1/4}+1$ bound.

### 1.18  Tao blog posts (TaoBlogNov2025, TaoErdos1026) [DEFECT]

Paper-G bibliography:
> T. Tao. *Mathematical exploration and discovery at scale.* Blog post,
> https://terrytao.wordpress.com/2025/11/05/, November 2025.

> T. Tao. *The story of Erdős problem #1026.* Blog post,
> https://terrytao.wordpress.com/2025/12/08/, December 2025.

WebFetch verification:
1. The Nov 5 post URL resolves correctly to the AlphaEvolve post. However
   that post does **not** discuss "about 100 Erdős problems advanced
   since October 2025", which Paper G's §1 attributes (with `\cite`) to
   `{TaoBlogNov2025,TaoErdos1026}`. The Nov 5 post discusses 67 problems
   in analysis/combinatorics/geometry/number theory. The "100+ Erdős
   problems" framing comes from elsewhere — specifically the
   erdosproblems.com project and Tao's Mathstodon posts, *not* from the
   Nov 5 blog post.
2. The Dec 8 URL Paper G prints is `https://terrytao.wordpress.com/
   2025/12/08/` (no slug). The real URL is
   `https://terrytao.wordpress.com/2025/12/08/the-story-of-erdos-problem-126/`
   (note: the slug says `126`, but the post is about Erdős problem
   #**1026** per Tao's text and Mathstodon links — a slug typo on Tao's
   blog itself, but a working URL nonetheless). Paper G's URL drops the
   slug; either form may resolve, but a referee may want the canonical
   one. The Dec 8 post is about a single problem (#1026) — it does NOT
   discuss 100+ Erdős problems either.
3. The "100+ Erdős" framing therefore is **not actually supported by
   either cited blog post**. The community-level figure exists (per
   `github.com/teorth/erdosproblems` wiki "AI contributions to Erdős
   problems" and Scientific American Jan 2026 article), but the specific
   citation pair in Paper G is mis-targeted.

[DEFECT — semi-blocking]
The "$100^+$ Erdős problems advanced since October 2025" claim is
load-bearing for Paper G's contrarian framing. The citation it currently
hangs on does not actually contain the claim. R4 strongly recommends one
of:
- (a) Cite the erdosproblems.com tracker page directly (specific URL on
  the erdosproblems.com domain, dated as accessed YYYY-MM-DD), and back-
  reference Tao's Mathstodon posts (https://mathstodon.xyz/@tao/...).
- (b) Cite the Scientific American (or comparable) article that
  *summarises* the 100+ figure with date attribution.
- (c) Drop the "100+" claim and replace with a softer "$O(10^2)$ Erdős
  problems on which AI has contributed" framing, removing the load on
  this citation.

Option (a) is what a math.HO referee would expect. Option (c) is the
safest if the user does not want to track down the precise URL.

### 1.19  Wagner 2021 — arXiv:2104.14516

Paper-G bibliography (entry `Wagner2021`):
> A. Z. Wagner. *Constructions in combinatorics via neural networks.*
> arXiv:2104.14516, 2021.

WebSearch: confirmed, arXiv:2104.14516, Wagner, April 2021.

[VERIFIED] — exact.

Side note: `\cite{Wagner2021}` does not appear in paper.tex prose. The
citation is dead. (R4 grep verified.) Either cite (§7.4 or §1 is natural)
or drop. **Action: cite or drop.**

### 1.20  FunSearch — Nature 625 (2024)

Paper-G bibliography (entry `FunSearch`):
> B. Romera-Paredes et al. *Mathematical discoveries from program search
> with large language models.* *Nature*, 625:468--475, 2024.

WebSearch: confirmed Nature 625(7995):468-475, January 2024, lead author
Romera-Paredes.

[VERIFIED]. But `\cite{FunSearch}` does not appear in paper.tex prose.
**Dead citation. Cite or drop.**

### 1.21  Other entries (Hard2Verify, ProofOrBluff, MultiAgentDebate, VibeProving, ReasoningFailuresSurvey, SpecGamingLLMs, OrtegaPrendiville2021, BuzzardXena, AISafetyConcerns)

Verified by WebSearch (results above in research log):
- `Hard2Verify` (arXiv:2510.13744): VERIFIED title/year. Full title
  "Hard2Verify: A Step-Level Verification Benchmark for Open-Ended
  Frontier Math". Authors Pandit, Xu, Nguyen, Ming, Xiong, Joty. Paper G
  abbreviates. NOTE: `\cite{Hard2Verify}` does not appear in
  paper.tex prose. **Dead citation. Cite or drop.**
- `ProofOrBluff` (arXiv:2503.21934): VERIFIED. Petrov, Dekoninck et al.
  NOTE: `\cite{ProofOrBluff}` does not appear in paper.tex prose.
  **Dead citation. Cite or drop.**
- `MultiAgentDebate` (arXiv:2305.14325): VERIFIED. Du, Li, Torralba,
  Tenenbaum, Mordatch. ICML 2024. Paper G credits "arXiv:2305.14325, 2023";
  acceptable. Cited in §3.4.
- `VibeProving` (arXiv:2602.18918): VERIFIED. "Early Evidence of Vibe-
  Proving with Consumer LLMs: A Case Study on Spectral Region
  Characterization with ChatGPT-5.2 (Thinking)". Submitted Feb 2026. Paper
  G prints just "Early Evidence of Vibe-Proving with Consumer LLMs" —
  acceptable abbreviation. Cited in §6.4.
- `ReasoningFailuresSurvey` (arXiv:2602.06176): VERIFIED. Song, Han,
  Goodman; TMLR Jan 2026. Real two-axis taxonomy. Paper G prints "A two-
  axis taxonomy of LLM reasoning failures"; actual title is "Large
  Language Model Reasoning Failures" — Paper G has invented a paraphrased
  title. Recommend exact title or add "(LLM Reasoning Failures
  survey)". Cited in §6.4.
- `SpecGamingLLMs` (arXiv:2604.15149): VERIFIED. "LLMs Gaming Verifiers:
  RLVR can Lead to Reward Hacking", ICLR 2026 LLM Reasoning Workshop.
  Paper G calls it "LLMs gaming verifiers: a case study" — paraphrased;
  recommend canonical title. NOTE: `\cite{SpecGamingLLMs}` does not
  appear in paper.tex prose. **Dead citation. Cite or drop.**
- `OrtegaPrendiville2021` (arXiv:2110.13447): VERIFIED. Ortega and
  Prendiville, "Extremal Sidon sets are Fourier uniform". Paper G prints
  "Sidon sets in arithmetic progressions" — this is a paraphrased / wrong
  title. The actual title is "Extremal Sidon sets are Fourier uniform,
  with applications to partition regularity". **[DEFECT — fix title].**
  NOTE: `\cite{OrtegaPrendiville2021}` does not appear in paper.tex prose.
  **Dead citation. Cite or drop.** (If kept, the title must be fixed
  because a referee will look it up.)
- `BuzzardXena`: cited as "Xena Project blog, October 2025". WebSearch did
  not find a specific Buzzard Xena blog post titled "Formal or not formal?
  That is the question in AI for theorem proving" in October 2025.
  There is a recent (December 2025) Xena Project post titled
  "Formalization of Erdős problems" by Buzzard. The October-2025 post
  with the cited title appears to be a fabrication or a misremembering.
  **[DEFECT — verify or replace].** Recommend either confirming a real
  Buzzard post matching the date+title, or replacing with a verifiably
  real Buzzard post (e.g., the Dec-2025 Erdős-formalization post on
  xenaproject.wordpress.com, or any of Buzzard's well-known commentary
  pieces on LLM math).
- `AISafetyConcerns`: cited as "Correlated failure in superficially-
  independent oversight checks. Survey article, AI Alignment Forum,
  2024." This is vague; WebSearch did not surface a specific named
  article matching this phrasing on the AI Alignment Forum. The citation
  is generic and unverifiable as printed. **[DEFECT — vague citation;
  either name the specific post + URL + author, or drop.]** This is the
  category of citation that referees flag as "ghost reference".

### 1.22  Aaronson–Wigderson — already covered above (1.12). VERIFIED.

---

## Part 1 — Citation Summary

**Verified, no action required:** RFMDataset, BrokenMath, Snowballing,
RazborovRudich, AaronsonWigderson (TOCT 2009), LakatosProofs,
BloomSisask2020, BloomGolomb1977, ErdosTuran1941, Lindstrom1969,
FunSearch, FriederChatGPT (modulo dead-citation issue), DaviesNature,
Wagner2021 (modulo dead-citation issue), MultiAgentDebate, IterativeAudit,
VibeProving, Hard2Verify (modulo dead-citation issue), ProofOrBluff
(modulo dead-citation issue).

**Defects, non-blocking but should be fixed:**
- TaoAlphaEvolve2025 (author order wrong; title wrong)
- HulakRamosLean (first-author initial wrong; title truncated)
- RFMDataset / BrokenMath / CounterMATH / OrtegaPrendiville2021 /
  ReasoningFailuresSurvey / SpecGamingLLMs (abbreviated/paraphrased
  titles — fix to canonical)
- TaoBlogNov2025 / TaoErdos1026 (citation does not support the "100+
  Erdős problems" claim; either re-target or rephrase)
- BuzzardXena (probably fabricated date+title pair; verify or replace)
- AISafetyConcerns (vague/unverifiable; rename or drop)
- Dead citations (in bibliography but never `\cite`d): FriederChatGPT,
  Wagner2021, FunSearch, Hard2Verify, ProofOrBluff, SpecGamingLLMs,
  OrtegaPrendiville2021, CounterMATH. Cite or drop each.

**Blocking defects:**
- **AlphaProofNature: WRONG AUTHORS. Trinh/Wu/Le/He/Luong are not the
  authors. Actual authors: Hubert, Mehta, Sartran et al. This must be
  fixed before arXiv submission.** The paper's argument leans heavily on
  AlphaProof as a benchmarking object and the bibliography is the
  reader's first credibility check.

---

## Part 2 — Strategy Consistency

### 2.1  Title and subtitle alignment

Title: "Adversarial Audit on an LLM-Driven Attack on Erdős–Sidon: A
95-Round Case Study, Frame-Replication Traps, and Audit-to-Quiescence
Failure"

Three subtitle foci:
1. **95-Round Case Study** — Section 1 (intro), Section 2 (setup), and
   the W340 episode in §3 all build the case study. Word-count: balanced.
2. **Frame-Replication Traps** — §3.4 is the dedicated subsection (~30
   lines). Definition + worked example + mitigation observation. The
   subtitle elevates this to title status; the proportional treatment in
   the body is OK but could be longer. F1''' deserves at least as much
   real estate as the F1'' subsection (which has 40 lines). Roughly
   balanced.
3. **Audit-to-Quiescence Failure** — §5 is the dedicated section (~30
   lines). The subtitle promises this is a title-level focus; the body
   gives it one section. The proportional treatment is the lightest of
   the three. Recommend either (a) modest expansion of §5 with one
   more worked illustration, or (b) demoting in subtitle.

Verdict: subtitle promises three foci; body delivers all three but with
slightly uneven weight. **No blocking issue.** Optional improvement:
expand §5 by ~10 lines so the audit-to-quiescence section matches the
weight of the F1'' and F1''' subsections.

### 2.2  Section-label discipline

R4 grep'd labels and refs (full table in scratch). All `\label`s used:
- `sec:intro`, `sec:setup`, `sec:w340`, `sec:counterexample`,
  `sec:audit-quiescence`, `sec:contra-tao`, `sec:discussion`,
  `sec:conclusion`, `sec:artifact`
- `sec:f1`, `sec:f1p`, `sec:f1pp`, `sec:f1ppp`

All section labels are referenced in §1 (the "remainder of the paper"
paragraph). All `\ref`s resolve to existing labels. No dangling refs.
Observation/Definition/Example environments use unnumbered names
(`observation`, `definition`, `example`) — they are auto-numbered within
section. No `rem:X` labels used (no Remark environment was defined),
which is consistent with the meta.md "rem:X labels for Remark X content"
prompt-line being a heuristic check that does not apply here. No defect.

### 2.3  Quantitative-claim consistency [DEFECT]

Cross-section consistency check on the headline numbers:

| Number | Abstract | §1 (intro) | §2.3 (inventory) | §3 / §5 |
|---|---|---|---|---|
| **363 sub-agents** | "363-sub-agent" | "We dispatched 363 sub-agents" | "**363 sub-agents** (verified post-hoc)" | "363-sub-agent transcript" |
| **24 audit cycles** | "24-audit-cycle" | "executed 24 distinct audit cycles" | "**24 audit cycles**" | §5.2 "24 distinct audit cycles" |
| **35 audit-verified sealings** | "35 audit-verified sealings" | "reduced this to 35 audit-verified sealings" | "**35 audit-verified sealings**" | §5.2 "round 94 triple-audit returned 35" |
| **0 unconditional** | "*zero* unconditional improvements" | "obtained zero" | "**0 unconditional improvements**" | §7 conclusion "no unconditional improvements" |
| **12 Iron Triangle vertices** | (not in abstract) | (not in §1 prose) | "**12 'Iron Triangle' vertices**" | not referenced elsewhere |
| **42–43 declared sealings** | (not in abstract) | "declared 42–43" | "**42–43 'sealings' declared**" | §5.2 "round 91 the same campaign reported **91** sealings" — **MISMATCH** |

[DEFECT — non-blocking but reader-visible]
§1 and §2.3 say "42–43 declared sealings". §5.2 (Sample pattern 1) says
"At round 91 the same campaign reported **91** sealings." 91 ≠ 42–43.
The "91" is likely a typo for "42–43" or for "43" (the high end), but as
written it looks like another data point. Recommended fix: change §5.2
line "At round 91 the same campaign reported 91 sealings" to "At round
91 the same campaign reported 42–43 sealings" — matching §1 / §2.3 — or
explain explicitly what the 91 figure is (sub-claim count? a different
inventory?).

Also: §3 line 140 says "the v9 '38 unconditional theorems / 30 sealings'
framing at round 86 aggregated the campaign's per-round outputs into a
publishable-standalone claim; triple-audit reduced 38 to 35 and 30 to
29." Then §5.2 reproduces "At round 86 the campaign reported 38
unconditional theorems and 30 sealings." Then §5.2 continues with "round
94 triple-audit returned 35 audit-verified sealings". So we have:
- §3.2: triple-audit reduced 30 sealings to **29**.
- §1, §2.3, §5.2: 35 audit-verified sealings.
Sources confliict: 29 vs 35. The 38→35 unconditional-theorem reduction is
consistent with §1; but the 30→29 sealings reduction in §3.2 is
inconsistent with the 35 in §1/§2.3/§5.2.

[DEFECT — fix sealings-count narrative]
Either §3.2's "30 to 29" is a typo for "30 to 35-ish" (which doesn't
make sense because the audit *reduced* counts) or the 30 is a different
count from the 42–43, and the 35 is the post-audit figure of the larger
set. Whichever it is, the reader currently cannot reconcile 29, 30, 35,
38, 42–43, 91. This is the kind of inconsistency that signals "synthesis
overstatement" — ironic given §3.2 names F1' as exactly that failure
mode in the campaign. Strongly recommend a single canonical table or
paragraph that lays out: "X declared at round 86, Y declared at round
91, Z audit-verified at round 94, of which W are sealings and U are
theorems."

### 2.4  "By direct enumeration" / "verified by Python" — script supplied?

§4.3 records the verification of (A,B). The text says "The verification
fits in three lines and was easily reproducible by the W348 sub-agent."

R4 ran the computation directly:
```
A=[0,1,5,7,15,18]; B=[0,1,3,8,14,18]
sidon(A): True; sidon(B): True
diffs(A) == diffs(B): True (both = [1,2,3,4,5,6,7,8,10,11,13,14,15,17,18])
M2(A) = 1+16+4+64+9 = 94 ✓
M2(B) = 1+4+25+36+16 = 82 ✓
gaps(A) = [1,4,2,8,3]
gaps(B) = [1,2,5,6,4]
```

[VERIFIED — independent recomputation matches Paper G's §4.3 examples
exactly.] The verification is so short that not supplying the script is
defensible; however, for an artifact paper that releases a 363-sub-agent
transcript, a 10-line Python snippet in an appendix or `verify.py`
companion would cost nothing and give referees / readers a one-line
check. Recommend adding a 10-line listing in an Appendix or pointing to
a `verify.py` in the artifact bundle.

Also: the text says "the pairwise differences are 1,5,7,15,18,4,6,14,
17,2,10,13,8,11,3, all distinct" — that's 15 values, correct (= C(6,2)).
The shared-multiset claim (§4.3 Example 2) lists 15 distinct values for
both A and B and they match. [VERIFIED].

### 2.5  Tao AlphaEvolve "1.96365 → 1.952659" claim

WebSearch result: AlphaEvolve improved the Carter-Hunter-O'Bryant
constant on Sidon set diameter from 1.96365 (Carter-Hunter-O'Bryant) to
1.952659676624688, *and subsequently improved further* to
1.9526463099204112 (arXiv:2505.16105 and 2506.01896, "Sums and
differences of sets" follow-up papers).

[VERIFIED] Paper G's "1.96365 → 1.952659" matches the AlphaEvolve
improvement step. The numbers are exactly right.

Minor consideration: Paper G says "approximately a 30% reduction of the
residual gap to the trivial bound of 2", which checks out:
(2 - 1.96365) = 0.03635; (2 - 1.952659) = 0.047341; reduction in residual
gap is (0.047341 - 0.03635) / 0.03635 ≈ ... wait, actually:
- Old gap: 2 - 1.96365 = 0.03635
- New gap: 2 - 1.952659 = 0.047341
- New gap is LARGER than old gap, not smaller.

Re-reading Paper G §7: "the Carter-Hunter-O'Bryant constant b was
improved from 1.96365 to 1.952659... approximately a 30% reduction of
the residual gap to the trivial bound of 2". This is **the wrong
direction**. 1.952 < 1.96, so the new constant is smaller. The "residual
gap to the trivial bound of 2" — if "to" means "from b up to 2" — then
new residual gap is 0.0473 > old residual gap 0.0364. The new constant
is *further* from 2, not closer.

But actually in this context "b" parameterises a *lower bound* on the
Sidon diameter (per the WebSearch: "diameter of a Sidon set with k
elements is at least k² − b k^(3/2) − O(k)"). Decreasing b is therefore
*tightening* the bound (gets closer to the conjectured k² answer).
Improvement in the "30% gap reduction" sense matches: from 2-1.96365 =
0.0364 to … hmm, but the WebSearch said "moves further away from the
trivial bound 2 by a relative factor of about 30%" — interpretation:
2 − 1.96 = 0.036; 2 − 1.95 = 0.046; (0.046 − 0.036)/0.036 ≈ 28% — so
the residual b-to-2 distance *increased* by about 30%. Paper G's phrase
"30% reduction of the residual gap to the trivial bound of 2" therefore
needs clarification: the residual gap (interpreted as 2 − b) actually
*grew* by ~30%; what *shrank* is the gap between b and the conjectured
infimum, not between b and 2. The "30%" number is right but the verb
direction is reversed.

[DEFECT — minor but mathematical] §7 line "approximately a 30% reduction
of the residual gap to the trivial bound of 2" — fix sense. Either
"approximately a 30% improvement past the trivial bound of 2" or "a 30%
relative increase in the demonstrated separation from the trivial 2"
or simply "a 30% improvement on the previous best" without specifying
the metric. Otherwise a referee who reads carefully will catch the
direction error.

### 2.6  Four failure modes F1 / F1' / F1'' / F1''' definitions and worked examples

Per the prompt, check each F-mode has a precise definition AND a worked
example.

- **F1 (Single-claim defect):** §3.1 line 132. Definition (informal —
  "specific theorem statement contains an internal step that is wrong").
  Worked example: W340 row-5 $m_8$-factors-through-$r_{S-S}$ claim,
  refuted in §4. **[OK]**

- **F1' (Synthesis overstatement):** §3.2 line 140. Definition
  (informal). Worked example: "v9 '38 unconditional theorems / 30
  sealings' framing at round 86 ... triple-audit reduced 38 to 35 and 30
  to 29". **[OK]** (but see §2.3 above — the 30→29 number is
  inconsistent with the headline 35 sealings).

- **F1'' (Meta-overcategorization):** §3.3 lines 144–162. Formal
  `\begin{definition}` block. Worked example: W340's "third structural
  barrier alongside Razborov–Rudich and Aaronson–Wigderson" framing,
  benchmarked field-by-field to show non-comparability. Detection
  heuristic given as an `\begin{observation}` block. **[OK and well-
  structured]**.

- **F1''' (Frame-replication trap):** §3.4 lines 164–182. Formal
  `\begin{definition}` block. Worked example: seven sub-agents
  (W339–W345) producing the same $O(\log\log N)$ slack from the same
  fabricated Bloom–Sisask transfer. Mitigation observation given. **[OK]**.

Verdict: all four failure modes have definitions + worked examples. F1''
and F1''' use formal `\begin{definition}` blocks; F1 and F1' use
informal in-paragraph definitions. Recommend either upgrading F1/F1' to
match (formal blocks) or noting in §3 intro that "F1 and F1' are
informal handles for failure modes already taxonomised in the literature,
and we give them definitional weight only as labels; F1'' and F1''' are
the formal contributions and receive formal definitions." The latter is
arguably what the paper already says — but the formality asymmetry is
worth surfacing.

### 2.7  Acknowledgments — LLM-disclosure honesty [DEFECT]

Paper G's `\section*{Acknowledgements}` reads in full:
> This work was conducted without institutional affiliation. The author
> thanks the anonymous correspondents who provided early feedback on the
> W340 retraction, and the maintainers of the Claude Code agentic
> harness within which the campaign was run.

The campaign itself is *the subject of the paper* and was 100% LLM-
assisted. The acknowledgement of "the Claude Code agentic harness within
which the campaign was run" is honest at the level of "where the
experiments ran" but the *writing* of the paper was also LLM-assisted
(this paper is being reviewed by another LLM right now, in a multi-stage
LLM workflow), and the standard 2025-2026 disclosure norm for AI4Math
case studies is to say *exactly* which steps used LLM assistance.

For an AI4Math methodology paper specifically:
- arXiv requires AI-assistance disclosure (per arXiv policy
  https://arxiv.org/help/policies/llm).
- NeurIPS 2026 will require explicit AI-assistance disclosure in the
  paper's checklist / acknowledgement.
- Math venues are split but trending toward required disclosure.

[DEFECT — semi-blocking for arXiv submission]
The current acknowledgement understates LLM involvement. Recommend
adding a sentence explicitly enumerating LLM use:
> "The 363-sub-agent campaign described in §2–§3 is the experimental
> subject of this paper. The writing of the paper itself was
> additionally LLM-assisted: drafts were produced and audited using
> Claude Opus 4.7 with author oversight (the author is responsible for
> all final claims). The paper was peer-reviewed by an LLM-driven multi-
> stage review pipeline (R1–R4 reviewer roles) prior to arXiv
> submission."

The user's preference (per `MEMORY.md` and per the user-specified-
author-byline `CΛ / Lightman Chang`) is for full transparency. R4
strongly recommends explicit disclosure both as community norm and as
*coherent with the paper's own methodological thesis* — the paper warns
about meta-overcategorization and frame-replication in LLM-driven work,
and underdisclosing LLM involvement in its own production would be
self-undermining.

### 2.8  Other strategy observations

- **Abstract claims "open since 1944".** The Sidon problem is most often
  attributed to S. Sidon's 1932 question. Erdős–Turán 1941 is the
  first paper. Erdős's 1944 addendum is what's sometimes called "since
  1944". The "1944" claim is defensible (it's the addendum date and
  what some standard references use), but inconsistent with §2.1 which
  cites Erdős–Turán 1941 (and not 1944) as the foundational reference.
  Either change abstract "since 1944" to "since 1941" (matching the
  cited foundational paper), or add a parenthetical "(Erdős's 1944
  addendum)". Minor inconsistency.

- **§3.4 "twelve rounds of false confidence" vs Abstract "twelve rounds":**
  consistent.

- **§5.1 "defects go to zero in ten rounds" vs the listed counts (which
  go to zero in **nine** rounds, the ninth count being 0):** the listed
  numbers `15, 8, 12, 2, 8, 1, 4, 1, 0` are 9 rounds. "Ten" should be
  "nine" or "the ninth round". Off-by-one. [DEFECT — fix]

- **§3.3 line 154 says "Phase-2 audits W347/W348/W349 caught it
  specifically because they were tasked with three distinct review
  angles":** consistent with §1 and §2.3 ("triple-audit at rounds
  92–94"). OK.

- **§5.2 "round 91 ... 91 sealings claimed":** see §2.3 above — likely
  a typo for "42–43 sealings claimed" or for a different inventory.
  [DEFECT — already named]

- **Section §6.2 (Limitations) is honest and well-calibrated.** Names
  $n=1$, operator effects, model-version effects, reproducibility
  practicality. Strong defense against $n=1$ over-reading.

- **§6.3 (What the campaign was not) is the right section to have.**
  Heads off over-reading. Well-positioned.

---

## Overall verdict

The paper's mathematical and methodological content survives reference
audit at the level of the verifiable computation (the (A,B) Sidon pair
is genuine; the four failure modes are well-defined; the Bloom-Sisask
fabrication being identified as such is consistent with the real
Bloom-Sisask 2020 paper not containing the asserted Sidon-cyclomatic
transfer). The strategy (case study + named failure modes + contrarian
counterpoint) is coherent and the sections deliver on the subtitle.

The bibliography contains **one blocking defect** (AlphaProofNature
authors fabricated/swapped with AlphaGeometry authors) which a referee
will catch within 60 seconds of opening the bibliography. There are also
a number of dead citations (8 entries in the bibliography that never
appear in the prose), several abbreviated/paraphrased titles that will
fail a strict referee's lookup, one mathematically-reversed claim about
the AlphaEvolve constant improvement direction (§7), one off-by-one
("ten rounds" vs nine listed counts in §5), and one internal numerical
inconsistency (42–43 vs 91 sealings, and 30→29 vs 35 sealings figure).

The acknowledgement under-discloses LLM involvement; for an AI4Math
methodology paper this is both a venue-compliance risk and a thematic
inconsistency.

**Required fixes before arXiv submission:**

1. **[BLOCKING] Fix AlphaProofNature citation:** replace fabricated
   Trinh/Wu/Le/He/Luong author list with the real Hubert/Mehta/Sartran
   et al. citation; fix title to "Olympiad-level formal mathematical
   reasoning with reinforcement learning"; add DOI 10.1038/s41586-025-
   09833-y; date November 2025.
2. **[BLOCKING] Add explicit LLM-assistance disclosure** to
   Acknowledgements, naming Claude Opus 4.7 for both the campaign and
   the paper drafting.
3. **[STRONG-RECOMMEND] Re-target the "100+ Erdős problems" citation**
   (TaoBlogNov2025 / TaoErdos1026 do not contain that figure; cite the
   erdosproblems.com tracker or a summary article that does).
4. **[STRONG-RECOMMEND] Resolve numerical inconsistencies in §3.2 / §5.2:**
   42–43 vs 91 sealings; 30→29 vs 35 audit-verified.
5. **[STRONG-RECOMMEND] Fix §7 "30% reduction of residual gap to 2"**
   direction; the AlphaEvolve constant moved *away* from 2 in absolute
   terms, even though the bound was tightened (b decreased).
6. **[STRONG-RECOMMEND] Fix §5.1 "defects go to zero in ten rounds"**
   to "nine rounds" — matches the listed nine counts.

**Recommended fixes (non-blocking):**

7. Fix TaoAlphaEvolve2025 author order to Georgiev-first; fix title
   (drop "via AlphaEvolve").
8. Fix HulakRamosLean first-author initial (D.B., not M.) and full
   title.
9. Verify or replace BuzzardXena citation (specific October-2025 post
   appears not to exist).
10. Replace or specify AISafetyConcerns vague citation with a
    verifiable named source.
11. Either cite or drop the 8 dead bibliography entries (FriederChatGPT,
    Wagner2021, FunSearch, Hard2Verify, ProofOrBluff, SpecGamingLLMs,
    OrtegaPrendiville2021, CounterMATH).
12. Fix abbreviated/paraphrased titles in bibitems to canonical titles
    so search engines resolve them.
13. Resolve "open since 1944" vs "Erdős–Turán 1941" inconsistency in
    abstract.
14. Add ~10 lines to §5 (audit-to-quiescence) to balance against the
    title-level promise of the subtitle.
15. Add a one-page Appendix or `verify.py` companion containing the
    (A,B) verification computation, even though the in-text Examples
    suffice for the proof.

---

## VERDICT

**Major Revisions Required — BLOCKING on citation accuracy.**

The paper is publishable in its general structure and main argument. The
mathematical / computational claims that can be checked (the (A,B) Sidon
pair, the Bloom-Sisask paper-vs-claimed-transfer mismatch, the
arXiv-IDs-resolve-to-real-papers verification) all check out except as
noted.

However, the AlphaProofNature bibitem cites a fabricated author list
(Trinh/Wu/Le/He/Luong instead of the real Hubert/Mehta/Sartran et al.
authorship), which for an AI4Math methodology paper whose central
argument depends on accurate citation of the dominant AI4Math
breakthroughs is **a credibility-destroying defect** that any referee
opening the bibliography will catch in seconds. This must be fixed
before arXiv submission.

The "100+ Erdős problems since October 2025" framing — load-bearing for
§1 and §7 — does not actually appear in either of the two Tao blog
posts cited. The framing exists in the broader public record (Tao's
Mathstodon, the erdosproblems.com tracker, secondary sources), but the
specific citations in Paper G do not support it. This must be re-targeted.

The acknowledgement undisclosed LLM involvement is a venue-compliance
issue for arXiv (since 2025 arXiv has required LLM-assistance disclosure
for any substantial AI-assisted writing) and a self-consistency issue
with the paper's own thesis.

With the BLOCKING items fixed (AlphaProofNature authors, LLM disclosure,
100+ re-targeting) the paper is ready for arXiv. The STRONG-RECOMMEND
items should be cleaned up in parallel; the remaining items can be
addressed in v2 if the user wishes to ship a v1 quickly.

**Status after fixes: ACCEPT for arXiv. Pending fixes: BLOCK.**
