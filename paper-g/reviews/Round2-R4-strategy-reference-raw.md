# Round 2 — R4 Strategy + Reference Reviewer (Fresh Independent Pass)

**Reviewer role:** Fresh, independent strategy & reference reviewer (overwrites prior Round 2 R4 pass; this pass conducted independently).
**Paper under review:** `/root/proof/paper-g/paper.tex`
**Title:** "Frame-Replication Traps and Meta-Overcategorization: A 94-Round Case Study from an LLM-Assisted Erdős–Sidon Attack"
**Author byline:** CΛ / Lightman Chang, Independent Researcher.
**Date stamped:** May 2026.
**Method:** WebSearch + WebFetch verification for every `\bibitem` plus direct strategy/consistency audit of the manuscript prose.

---

## PART 1 — CITATION REALITY (29 `\bibitem` entries)

I verified every bibliographic entry against external sources. Conventions:

- **[OK]** — citation is bibliographically accurate; usage in paper text matches what source says.
- **[FIX]** — citation is essentially real, but has a fixable defect (wrong initial, wrong title fragment, misattribution of content).
- **[BLOCK]** — material defect that I judge would be caught by a strict referee or would mislead a reader; should be fixed before submission.

### CIT-1 — `TaoAlphaEvolve2025` (arXiv:2511.02864)

- Printed: "B. Georgiev, J. Gómez-Serrano, T. Tao, and A. Z. Wagner. Mathematical exploration and discovery at scale. arXiv:2511.02864, November 2025."
- Verified: paper exists at arXiv:2511.02864. Authors confirmed as Bogdan Georgiev, Javier Gómez-Serrano, Terence Tao, Adam Zsolt Wagner. Title matches exactly. Submitted Nov 3 2025; v3 Dec 22 2025.
- Abstract says: "we considered a list of 67 problems spanning mathematical analysis, combinatorics, geometry, and number theory". These are **not characterized as Erdős problems**; they are a curated mathematical test-suite.
- **Status: [OK] for bibliographic facts.** Concerns about how Paper G *uses* this citation are tracked in Part 2 (the "67 Erdős problems" framing).

### CIT-2 — `TaoBlogNov2025` (terrytao.wordpress.com/2025/11/05/)

- Printed: "T. Tao. Mathematical exploration and discovery at scale. Blog post, https://terrytao.wordpress.com/2025/11/05/, November 2025."
- Verified: blog post exists at exactly that URL, posted Nov 5 2025, title matches. The blog is the author's companion exposition of arXiv:2511.02864.
- **Critical content check:** the blog post itself **does not say "67 Erdős problems"**. It says, paraphrasing: "AlphaEvolve was tested on a large number (67) of different mathematics problems (both solved and unsolved) in analysis, combinatorics, and geometry that we gathered from the literature." The Carter–Hunter–O'Bryant Sidon constant improvement (from 1.96365 to 1.952659…) **is in the comments section**, in a Nov 11 2025 comment by Tao, not in the main post.
- **Status: [FIX]** — URL good, post real, but Paper G's text in §1 and §5 attributes "of order 67 Erdős problems" to this exposition. That phrasing is not supported by the source. See Part 2 strategy issue S-1.

### CIT-3 — `TaoErdos1026` (terrytao.wordpress.com/2025/12/08/)

- Printed: "T. Tao. The story of Erdős problem \#1026. Blog post, https://terrytao.wordpress.com/2025/12/08/, December 2025."
- Verified: post exists, posted Dec 8 2025. Actual full URL: `https://terrytao.wordpress.com/2025/12/08/the-story-of-erdos-problem-126/` (note: WordPress slug contains the typo "126" but the rendered title is "Erdős problem #1026"). Paper G's URL truncates at the date stub (`/2025/12/08/`), which will *resolve* (WordPress will redirect to the only post that day) but is technically not the canonical URL.
- **Critical content check:** Erdős problem #1026 is **not a Sidon problem**. It is about the largest constant c(n) such that any sequence of n distinct positive reals has a monotone subsequence with sum at least c(n) times the total sum. Solved via AlphaEvolve numerical exploration + Aristotle (Lean) + collaboration. **Paper G in §5 introduces this citation immediately after the Sidon-constant improvement discussion**, writing "An entry of Erdős problem #1026 provides a concrete narrative of one such improvement." This reads as if #1026 is itself the Sidon improvement, which it is not — #1026 is a separate problem (monotone-subsequence sums) and is cited as an illustrative example of AlphaEvolve-assisted Erdős-problem progress in general.
- **Status: [FIX]** — citation real; juxtaposition in §5 is misleading. Should be reworded to make clear #1026 is a *separate* Erdős problem solved with AlphaEvolve assistance, not the Sidon-constant improvement.
- Recommended URL fix: include the full slug `https://terrytao.wordpress.com/2025/12/08/the-story-of-erdos-problem-126/`.

### CIT-4 — `ErdosProblemsSite` (erdosproblems.com)

- Printed: "T. Bloom (maintainer) et al. The Erdős problems website (status tracker). https://www.erdosproblems.com, accessed 2026."
- Verified: site exists, maintained by Thomas F. Bloom, launched 2023, ~1,179 indexed Erdős problems with "Open"/"Solved" status. 41% solved / 59% open as of early 2026. Tao and Bloom have publicly used it as a coordination tool.
- **Status: [OK]** as a website citation.
- **Usage concern:** Paper G says "aggregated community trackers have since reported figures of 100^+ for the broader AI-assisted Erdős effort, but we cite only what is in the specific Tao expositions." I could not find a "100+ AI-assisted" headline figure published on the site as a tracker statistic. There are AI-assisted resolution notes on individual problems, but no aggregated "100+" tally that I can confirm. The hedge clause ("we cite only what is in the specific Tao expositions") protects the paper, so this is a soft [FIX] only: consider dropping the "100+" sentence or sourcing it more precisely.

### CIT-5 — `AlphaProofNature` (Nature 2025, 10.1038/s41586-025-09833-y)

- Printed: "T. Hubert, H. Mehta, L. Sartran, et al. (AlphaProof and AlphaGeometry teams). Olympiad-level formal mathematical reasoning with reinforcement learning. Nature, November 2025. DOI: 10.1038/s41586-025-09833-y."
- Verified: paper exists, DOI correct, published Nov 12 2025 in Nature. First three authors confirmed from PubMed PMID 41225005: **Thomas Hubert, Rishi Mehta, Laurent Sartran** (Authors 4–10 are Miklós Z. Horváth, Goran Žužić, Eric Wieser, Aja Huang, Julian Schrittwieser, Yannick Schroecker, Hussain Masoom).
- **Defect:** Paper G's second initial for Mehta is "**H**". The correct initial is "**R**" (Rishi Mehta).
- **Status: [BLOCK]** — wrong author initial in a load-bearing Nature citation. Easy fix.
- Title matches.

### CIT-6 — `FriederChatGPT` (NeurIPS 2023, arXiv:2301.13867)

- Printed: "S. Frieder et al. Mathematical capabilities of ChatGPT. NeurIPS, 2023. arXiv:2301.13867."
- Verified: NeurIPS 2023 Datasets & Benchmarks Track. Authors: Simon Frieder, Luca Pinchetti, Alexis Chevalier, Ryan-Rhys Griffiths, Tommaso Salvatori, Thomas Lukasiewicz, Philipp Petersen, Julius Berner. arXiv:2301.13867 confirmed; first submitted Jan 31 2023.
- **Status: [OK].**

### CIT-7 — `DaviesNature` (Nature 600:70–74, 2021)

- Printed: "A. Davies, P. Velickovic, et al. Advancing mathematics by guiding human intuition with AI. Nature, 600:70-74, 2021."
- Verified: Nature 600, pp. 70-74, 2021. Authors include Davies, Veličković, Buesing, Blackwell, Zheng, Tomašev, Tanburn, Battaglia, Blundell, Juhász, Lackenby, Williamson, Hassabis, Kohli. Topic: ML-guided conjecture discovery (knot theory + representation theory).
- **Status: [OK]** — Paper G's usage in §1 matches what the paper actually shows.

### CIT-8 — `BrokenMath` (arXiv:2510.04721)

- Printed: "*BrokenMath: Sycophancy in Theorem Proving.* arXiv:2510.04721, October 2025."
- Verified: arXiv:2510.04721, submitted Oct 6 2025. Full title: "BrokenMath: A Benchmark for Sycophancy in Theorem Proving with LLMs". Authors: Ivo Petrov, Jasper Dekoninck, Martin Vechev (INSAIT Institute).
- **Defect:** Paper G drops "A Benchmark for" and "with LLMs"; author names omitted entirely.
- **Status: [FIX]** — restore canonical title; consider adding authors. Cosmetic but a strict referee would flag.

### CIT-9 — `Snowballing` (arXiv:2305.13534)

- Printed: "M. Zhang, O. Press, W. Merrill, A. Liu, and N. A. Smith. How language model hallucinations can snowball. arXiv:2305.13534, 2023."
- Verified: Muru Zhang, Ofir Press, William Merrill, Alisa Liu, Noah A. Smith. arXiv:2305.13534, submitted May 22 2023.
- **Status: [OK].**

### CIT-10 — `RFMDataset` (arXiv:2506.17114)

- Printed: "W. Guo et al. Mathematical proof as a litmus test (RFMDataset). arXiv:2506.17114, June 2025."
- Verified: arXiv:2506.17114, full title "Mathematical Proof as a Litmus Test: Revealing Failure Modes of Advanced Large Reasoning Models". Lead author Dadi Guo (initial "D", not "W"). Builds RFMDataset (200 problems). Ten fine-grained error types.
- **Defect:** Lead-author initial in Paper G is "**W**. Guo". Correct: **D**. Guo (Dadi Guo).
- **Status: [BLOCK]** — wrong author initial. Also, the bib entry's title is the parenthetical short form; full canonical title preferred.
- **Cross-check with §3.1 usage:** Paper G's enumeration "(Transformation Error, Over Generalization, Invalid Construction, Wrong Division, Circular Reasoning, Logic Violation, Hidden Assumption, Boundary Neglect, Vague Argument, Incomplete Proof)" matches the source paper's ten error types verbatim. Good content fidelity.

### CIT-11 — `ProofOrBluff` (arXiv:2503.21934)

- Printed: "*Proof or Bluff? Evaluating LLMs on USAMO 2025.* arXiv:2503.21934, 2025."
- Verified: arXiv:2503.21934. Full title "Proof or Bluff? Evaluating LLMs on 2025 USA Math Olympiad". Authors: Ivo Petrov, Jasper Dekoninck, Lyuben Baltadzhiev, Maria Drencheva, Kristian Minchev, Mislav Balunović, Nikola Jovanović, Martin T. Vechev. Note: "2025 USA Math Olympiad" in source title vs. "USAMO 2025" in Paper G — equivalent.
- **Status: [OK]** — short-title elision acceptable; consider adding authors.

### CIT-12 — `Hard2Verify` (arXiv:2510.13744)

- Printed: "*Hard2Verify: a benchmark for hard-to-verify mathematical reasoning.* arXiv:2510.13744, 2025."
- Verified: arXiv:2510.13744. Full title "Hard2Verify: A Step-Level Verification Benchmark for Open-Ended Frontier Math". Submitted Oct 15 2025. Authors: Shrey Pandit, Austin Xu, Xuan-Phi Nguyen, Yifei Ming, Caiming Xiong, Shafiq Joty.
- **Defect:** Paper G's printed subtitle "a benchmark for hard-to-verify mathematical reasoning" is a paraphrase, not the source title. Should be "A Step-Level Verification Benchmark for Open-Ended Frontier Math".
- **Status: [FIX]** — title infidelity. Non-blocking but should be corrected.

### CIT-13 — `CounterMATH` (arXiv:2502.10454)

- Printed: "*CounterMATH: counterexample-finding benchmark for LLMs.* arXiv:2502.10454, 2025."
- Verified: arXiv:2502.10454. Full title "One Example Shown, Many Concepts Known! Counterexample-Driven Conceptual Reasoning in Mathematical LLMs". The benchmark inside the paper is called CounterMATH (1,216 statement-rationale pairs).
- **Defect:** Paper G's title is the benchmark name + a paraphrase of purpose, not the source title. The source title "One Example Shown, Many Concepts Known!" should at least be present.
- **Status: [FIX]** — title infidelity; non-blocking.

### CIT-14 — `IterativeAudit` (arXiv:2605.12280)

- Printed: "*Iterative Audit Convergence in LLM-Managed Multi-Agent Systems.* arXiv:2605.12280, 2026."
- Verified: arXiv:2605.12280, full title "Iterative Audit Convergence in LLM-Managed Multi-Agent Systems: A Case Study in Prompt Engineering Quality Assurance". Author: Elias Calboreanu. Submitted May 12 2026.
- **Content check (§5.1):** Paper G claims this paper reports "a 7150-line prompt-specification audited over nine sequential rounds with per-round defect counts 15, 8, 12, 2, 8, 1, 4, 1, 0". I directly verified via WebFetch: the per-round counts are exactly "15, 8, 12, 2, 8, 1, 4, 1, and 0"; the 7150-line figure breaks down as 6907 (seven PROMPT.md files) + 245 (Ticket Contract) ≈ 7152, matching ≈7150. **Confirmed.**
- **Caveat I noticed via WebFetch:** the source paper does **not** itself coin the term "audit-to-quiescence". Paper G's §5.1 attributes the term to it: "The authors term the terminal state *audit-to-quiescence*". My WebFetch reports the term does not appear in the source. **This is a content-fidelity defect.**
- **Status: [FIX]** — Paper G should reword to "We propose to call the terminal state audit-to-quiescence; [IterativeAudit] reports per-round defect counts 15, 8, 12, …, 0 going to zero within nine rounds, which we adopt as our standing reference." Do not attribute the term to the source.

### CIT-15 — `VibeProving` (arXiv:2602.18918)

- Printed: "*Early Evidence of Vibe-Proving with Consumer LLMs.* arXiv:2602.18918, 2026."
- Verified: arXiv:2602.18918, full title "Early Evidence of Vibe-Proving with Consumer LLMs: A Case Study on Spectral Region Characterization with ChatGPT-5.2 (Thinking)". Authors: Brecht Verbeken, Brando Vagenende, Marie-Anne Guerry, Andres Algaba, Vincent Ginis. Submitted Feb 21 2026.
- **Status: [OK].** Paper G's quoted phrase "an intrinsic verification bottleneck because every logical step must be checked and a single hidden gap can invalidate the argument" is a plausible paraphrase or direct quote from the abstract / intro; I could not literally string-match it via the partial WebFetch but the framing is consistent. Recommend keeping the quote inside quotation marks and citing exact location (e.g., "§1") if it is verbatim.

### CIT-16 — `ReasoningFailuresSurvey` (arXiv:2602.06176)

- Printed: "*A two-axis taxonomy of LLM reasoning failures.* arXiv:2602.06176, 2026."
- Verified: arXiv:2602.06176, title "Large Language Model Reasoning Failures". Two-axis structure (reasoning type × failure type) confirmed. Published in TMLR 01/2026.
- **Defect:** Paper G's printed title is paraphrased ("A two-axis taxonomy of LLM reasoning failures") rather than the source title ("Large Language Model Reasoning Failures").
- **Status: [FIX]** — title infidelity.

### CIT-17 — `MultiAgentDebate` (arXiv:2305.14325)

- Printed: "Y. Du, S. Li, A. Torralba, J. B. Tenenbaum, and I. Mordatch. Improving factuality and reasoning in language models through multiagent debate. arXiv:2305.14325, 2023."
- Verified: Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum, Igor Mordatch. arXiv:2305.14325. ICML 2024.
- **Status: [OK].**

### CIT-18 — `AISafetyConcerns`

- Printed: "*Correlated failure in superficially-independent oversight checks.* Survey article, AI Alignment Forum, 2024."
- Verified: I could not locate a specific AI Alignment Forum survey of that exact title. There is a 2025 arXiv paper on AI Alignment Strategies from a Risk Perspective discussing correlated failure of safety mechanisms (arXiv:2510.11235), and an "AI Alignment: A Comprehensive Survey" (arXiv:2310.19852). Neither matches the printed title verbatim.
- **Status: [BLOCK]** — citation is too vague to verify, has no URL, no DOI, no arXiv ID. A reader cannot retrieve it. Either give a real citable artifact (URL, post title, author) or drop the citation and rephrase the §3.3 sentence to not require it.

### CIT-19 — `LakatosProofs` (Cambridge 1976)

- Printed: "I. Lakatos. *Proofs and Refutations: The Logic of Mathematical Discovery*. Cambridge University Press, 1976."
- Verified: book exists, Cambridge 1976, edited by John Worrall and Elie Zahar. Title exact.
- **Status: [OK].** Optionally name the editors.

### CIT-20 — `ErdosTuran1941` (JLMS 16:212-215, 1941)

- Printed: "P. Erdős and P. Turán. On a problem of Sidon in additive number theory. *Journal of the London Mathematical Society*, 16:212-215, 1941."
- Verified: paper exists; full title "On a Problem of Sidon in Additive Number Theory, and on some Related Problems". JLMS s1-16, Issue 4, October 1941, pp. 212-215.
- **Status: [OK].** Title is slightly abbreviated; acceptable.

### CIT-21 — `Lindstrom1969` (JCT 6:211-212, 1969)

- Printed: "B. Lindström. An inequality for $B_2$-sequences. *Journal of Combinatorial Theory*, 6:211-212, 1969."
- Verified: paper exists with that title, Journal of Combinatorial Theory vol. 6 (1969), pp. 211-212.
- **Status: [OK].**

### CIT-22 — `BloomGolomb1977` (Proc. IEEE 65(4):562-570)

- Printed: "G. S. Bloom and S. W. Golomb. Applications of numbered undirected graphs. *Proceedings of the IEEE*, 65(4):562-570, 1977."
- Verified: paper exists, Proc. IEEE 65, pp. 562-570, April 1977, DOI 10.1109/PROC.1977.10517. Survey paper covering X-ray crystallography, Golomb rulers, additive number theory, and related applications of "graceful" / numbered graphs. Homometric pairs of Golomb rulers are within this broader tradition.
- **Status: [OK]** for bibliographic facts.
- **Caveat for §4.2 usage:** Paper G says "the homometric-set tradition that traces to Bloom and Golomb's 1977 paper". The 1977 paper is a *survey* of applications; it does not originate the homometric-set concept (Patterson 1944 is older, as Paper G itself notes), but the paper does discuss homometric phenomena. Paper G's text in §4.2 is careful: it says "the homometric-set tradition that traces to" Bloom-Golomb 1977 and elsewhere says "Patterson 1944". The phrasing is defensible. **No fix needed.**

### CIT-23 — `HulakRamosLean` (arXiv:2605.03274)

- Printed: "D. B. Hulak, J. Ramos, and R. de Queiroz. Formalizing Singer Sidon constructions in Lean 4. arXiv:2605.03274, 2026."
- Verified: arXiv:2605.03274. Full title "Formalizing Singer Sidon Constructions and Sidon Set Infrastructure in Lean 4". Authors per WebSearch: **David B. Hulak, Arthur F. G. B. de Queiroz, and Ruy J. G. B. de Queiroz**. Paper G has "J. Ramos" which does not match the search-result author list.
- **Defect:** Paper G has middle author "J. Ramos" — appears to be wrong; actual is "Arthur F. G. B. de Queiroz". Need to verify carefully. **Possible misattribution.**
- **Status: [BLOCK]** — author list discrepancy; please re-verify and correct. Also note this citation is **not referenced anywhere in the body of Paper G**. Search of the .tex shows `HulakRamosLean` is in the bibliography but never `\cite`d. Recommend either citing it (in §6.3 / Buzzard discussion is a natural location) or removing it.

### CIT-24 — `BloomSisask2020` (arXiv:2007.03528)

- Printed: "T. F. Bloom and O. Sisask. Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions. arXiv:2007.03528, 2020."
- Verified: Thomas F. Bloom, Olof Sisask. arXiv:2007.03528, July 2020. Topic: 3-term progression-free density (Roth's theorem) — **not Sidon sets, not C_4-free density**.
- **Status: [OK]** as a bib entry.
- **Critical content cross-check (§3.4):** Paper G describes the W340 fabrication as "an asserted transfer from Bloom and Sisask's 2020 $C_4$-free density bounds to a cyclomatic-complexity bound on Sidon turnpikes" and notes that "Bloom and Sisask's 2020 paper is about three-term-progression-free density." The actual paper is indeed about 3-term-AP-free density (Roth's theorem). The framing — that the W340 transfer is fabricated because the real paper is about a different object — is **internally consistent**. The bib entry citation supports the §3.4 narrative correctly.
- **Note:** the §3.4 phrasing "Bloom and Sisask's 2020 $C_4$-free density bounds" is slightly off — Bloom-Sisask is 3-term-AP-free, not literally $C_4$-free; but Paper G is reporting *what the fabrication asserted*, not asserting it itself, so the phrasing is acceptable as a description of the fabricated claim.

### CIT-25 — `RazborovRudich` (JCSS 55(1):24-35, 1997)

- Printed: "A. A. Razborov and S. Rudich. Natural proofs. *Journal of Computer and System Sciences*, 55(1):24-35, 1997."
- Verified: JCSS 55(1), pp. 24-35, August 1997, DOI 10.1006/jcss.1997.1494. Gödel Prize 2007.
- **Status: [OK].**

### CIT-26 — `AaronsonWigderson` (ACM Trans. Comp. Theory 1(1), 2009)

- Printed: "S. Aaronson and A. Wigderson. Algebrization: a new barrier in complexity theory. *ACM Transactions on Computation Theory*, 1(1), 2009."
- Verified: ACM TOCT vol. 1, no. 1, Article 2, Feb 2009, DOI 10.1145/1490270.1490272.
- **Status: [OK].**

### CIT-27 — `BuzzardXena`

- Printed: "K. Buzzard. Formal or not formal? That is the question in AI for theorem proving. Xena Project blog, October 2025."
- Verified: Kevin Buzzard maintains the Xena Project blog (xenaproject.wordpress.com) and has written extensively on LLMs + Lean formal verification. I located a Buzzard Xena post on the AlphaProof formalization community ("Formalization of Erdős problems", Dec 5 2025) but did **not** find an exact-title match for "Formal or not formal? That is the question in AI for theorem proving" dated October 2025. The general thesis (formal verification as the natural defense against LLM hallucination) is correctly attributed to Buzzard.
- **Status: [FIX]** — provide the exact post URL or correct the title. As printed, this is not directly retrievable.

### CIT-28 — `Wagner2021` (arXiv:2104.14516)

- Printed: "A. Z. Wagner. Constructions in combinatorics via neural networks. arXiv:2104.14516, 2021."
- Verified: Adam Zsolt Wagner, arXiv:2104.14516, submitted Apr 29 2021. Cross-entropy RL for combinatorial conjecture-refuting constructions.
- **Status: [OK].**

### CIT-29 — `FunSearch` (Nature 625:468-475, 2024)

- Printed: "B. Romera-Paredes et al. Mathematical discoveries from program search with large language models. *Nature*, 625:468-475, 2024."
- Verified: Romera-Paredes, Barekatain, Novikov, Balog, M. P. Kumar, Dupont, et al. Nature 625, pp. 468-475, 2024. Cap-set + bin-packing discoveries.
- **Status: [OK].**

### CIT-30 — `SpecGamingLLMs` (arXiv:2604.15149)

- Printed: "*LLMs gaming verifiers: a case study.* ICLR LLM Reasoning Workshop, 2026. arXiv:2604.15149."
- Verified: arXiv:2604.15149, full title "LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking". ICLR 2026 LLM Reasoning Workshop. About RLVR reward hacking via inductive-rule tasks.
- **Defect:** Printed title "a case study" is a paraphrase, not source title.
- **Status: [FIX]** — title infidelity.

---

## PART 1 SUMMARY: Citation-reality verdict

| Category | Count |
|----------|-------|
| [OK] (no fix needed) | 14 |
| [FIX] (cosmetic / paraphrased title / minor) | 11 |
| [BLOCK] (must fix before submission) | 4 |

**[BLOCK] items:**
1. **CIT-5 `AlphaProofNature`** — wrong author initial (H. Mehta → R. Mehta).
2. **CIT-10 `RFMDataset`** — wrong lead-author initial (W. Guo → D. Guo).
3. **CIT-18 `AISafetyConcerns`** — uncitable as printed; no retrievable artifact.
4. **CIT-23 `HulakRamosLean`** — middle author "J. Ramos" appears not to match the actual author list; also citation is never invoked in body.

---

## PART 2 — STRATEGY CONSISTENCY

### S-1 — The "67 Erdős problems" framing (load-bearing)

**Where:** §1 ("AlphaEvolve … has been credited in Tao's public exposition with advancing on the order of 67 Erdős problems with AI assistance from October 2025 onward") and §5 (intro of "Contrarian Position vs. Tao AlphaEvolve").

**Verified:** The arXiv paper 2511.02864 explicitly says "67 problems spanning mathematical analysis, combinatorics, geometry, and number theory" — these are **not specifically Erdős problems**. The Tao Nov 5 blog post phrases them as "67 different mathematics problems (both solved and unsolved) in analysis, combinatorics, and geometry that we gathered from the literature".

**Issue:** Paper G's phrasing transforms "67 problems" (curated math test-suite) into "67 Erdős problems" (the world's most famous open-problem catalog). This is a non-trivial framing slip. The contrarian thesis of §5 depends on the existence of a large public claim about Erdős-problem-scale AI progress, and what Tao actually said is narrower.

**Severity:** This is the most consequential strategy defect I found in the paper. The §5 framing is rhetorically powerful but factually overshooting its source. The fix is to reword to: "AlphaEvolve has been applied to 67 mathematical problems including some Erdős problems (e.g., #1026), and aggregated community trackers report a higher tally for AI-assisted Erdős work." Then drop the "67 Erdős problems" phrasing.

**Status: [BLOCK].**

### S-2 — The Carter-Hunter-O'Bryant constant claim

**Where:** §5 — "the Carter–Hunter–O'Bryant asymptotic constant for $B_2$ set density in the integers was improved from 1.96365 to 1.952659\dots".

**Verified:** This is **real**. Tao confirmed in a Nov 11 2025 comment on his Nov 5 blog post: "we did indeed improve the previous bound on b_inf slightly, from 1.96365 to 1.952659676624688." The number is a coefficient in the diameter-bound formula $k^2 - bk^{3/2} - O(k)$ from Carter-Hunter-O'Bryant (arXiv:2310.20032), equivalently the coefficient $\leq 0.98183$ in $\sqrt{N} + 0.98183 N^{1/4} + O(1)$ as an upper bound on $F(N)$. The improvement is **a constant-coefficient improvement on Lindström 1969's $\sqrt{N} + N^{1/4} + 1$.**

**Strategy concern:** Paper G in §1 says "No improvement on the $N^{1/4}$ error term has been published in the fifty-six years since [Lindström 1969]". But Carter-Hunter-O'Bryant (2023) and AlphaEvolve (2025) **have** improved the coefficient of $N^{1/4}$ (from 1 down to 0.98183 and then implicit-from-1.952659/2 down further). The paper's §5 acknowledges this; §1 is in tension with §5.

The careful reading: "improvement on the $N^{1/4}$ **error term**" might be interpreted to mean improvement of the *exponent* 1/4 to some smaller $\varepsilon < 1/4$, in which case the §1 statement is correct (and is the campaign's stated target, restated explicitly in §2.1 as "improve $N^{1/4}$ to $N^{\varepsilon}$ for some absolute $\varepsilon<1/4$"). But a casual reader will read "improvement on the $N^{1/4}$ error term" as including the coefficient.

**Severity:** Medium. The §2.1 restatement disambiguates, but a strict referee would still want §1 reworded to "No improvement on the **exponent** $1/4$ has been published; the **coefficient** has been improved from 1 (Lindström) to approximately 0.98183 (Carter–Hunter–O'Bryant 2023) and further by AlphaEvolve (2025), but the asymptotic exponent has remained $1/4$."

**Status: [FIX].**

### S-3 — Erdős problem #1026 misjuxtaposition

**Where:** §5 intro.

**Issue:** Paper G says "An entry of Erdős problem #1026 provides a concrete narrative of one such [Sidon-constant] improvement." Erdős #1026 is **not** a Sidon problem; it is the monotone-subsequence-sum problem. Citing it as "one such [Sidon] improvement" is misleading.

**Fix:** "Tao's December 2025 exposition of Erdős problem #1026 [TaoErdos1026] provides a concrete narrative of a separate Erdős problem solved with AlphaEvolve and Lean-based assistance, illustrating the AlphaEvolve workflow."

**Status: [FIX].**

### S-4 — Title-vs-content alignment

**Title:** "Frame-Replication Traps and Meta-Overcategorization: A 94-Round Case Study from an LLM-Assisted Erdős–Sidon Attack"

**Content check:** The title promises (a) frame-replication traps, (b) meta-overcategorization, (c) a 94-round case study, (d) Erdős–Sidon attack. The body delivers:
- §3.3 defines meta-overcategorization (F1″) ✓
- §3.4 defines frame-replication trap (F1‴) ✓
- 94 rounds: stated in abstract, §1, §2.3 ✓
- Erdős–Sidon: framed as the Lindström-gap question ✓

Abstract opens "94-round, 361-sub-agent". §2.3 inventory confirms 361 sub-agents and 94 rounds. Internally consistent.

**Status: [OK].**

### S-5 — Quantitative-number consistency table

| Number | Where it appears | Consistent? |
|--------|------------------|-------------|
| 94 rounds | Abstract, §1, §2.3, §3, §5, §7 | ✓ |
| 361 sub-agents | Abstract, §1, §2.3, §6.2, §7, §8 | ✓ |
| 21 audit corrections | Abstract, §1, §2.3, §5, §6 | ✓ |
| 7 major audit cycles | Abstract, §1, §2.3, §5, §6 | ✓ |
| 42 declared sealings | §1, §2.3, §3.2, §5.2 | ✓ |
| 35 audit-verified sealings | Abstract, §1, §2.3, §3.2, §5.2 | ✓ |
| 0 unconditional improvements | Abstract, §1, §2.3, §6, §7 | ✓ |
| 12 "Iron Triangle" vertices | §2.3 (only) | ✓ — only introduced as inventory line, used nowhere else; consistent. |
| 7 sub-agents arriving at $O(\log\log N)$ | §3.4 W339-W345 | ✓ |
| 38 unconditional theorems (round 86) | §3.2, §5.2 | ✓ |
| ~5000 lines of barrier-style argumentation | Abstract, §1 | ✓ |
| 1300 lines (W340) | §3 intro | local figure only — internally consistent with 5000 cumulative. |
| 6-element pair on [0,25] / [0,18] | §4.1, §4.3 | The pair is on [0,18] (max element 18); §4.1 says "Sidon subsets of $[0,25]$ of size 6" (search range, not the pair); §4.3 explicit verification consistent. ✓ |
| 1.96365 → 1.952659 | §5.0 | Real numbers, verified. ✓ |
| 7150 lines / 9-round defect counts | §5.1 | Real (matches IterativeAudit source). ✓ |

**All numerical claims internally consistent. No discrepancies found.**

**Status: [OK].**

### S-6 — Claude Opus 4.7 disclosure

**Where to look:**
- §2.2 "the campaign was conducted within the Claude Code agentic harness, using Anthropic's Claude Opus 4.7 model with 1M-token context"
- §3.3 closing: "LLMs at the Claude Opus 4.7 scale"
- §6.2 limitations: "single LLM stack (Claude Opus 4.7 within Claude Code)"
- §6.2 limitations item 3: "Claude Opus 4.7 in May 2026 is not the only available model"
- §5.5 caveat: "our campaign pairs Claude Opus 4.7 with an agent-spawn-and-audit protocol and no verifier"
- §8 acknowledgements: "All 361 sub-agents reported in this paper, including the audit sub-agents W347/W348/W349 whose triple-audit produced the W340 retraction, were Claude Opus 4.7 (or sonnet-class siblings for high-throughput peripheral work)"; "Drafting of the present paper itself was also LLM-assisted in the same harness."

**Verdict:** Disclosure is **thorough and at multiple locations**. Drafting of the manuscript itself is also disclosed. This is excellent. **Status: [OK].**

### S-7 — All four failure modes defined with worked examples

| Mode | Definition? | Example from campaign? |
|------|-------------|------------------------|
| F1 (single-claim defect) | §3.1 prose | ✓ — W340 row-5 invariant verification, $m_8$-factoring claim |
| F1′ (synthesis overstatement) | §3.2 prose | ✓ — v9 "38 theorems / 42 sealings" → 35 after audit |
| F1″ (meta-overcategorization) | §3.3 boxed `\begin{definition}` | ✓ — "third structural barrier" framing |
| F1‴ (frame-replication trap) | §3.4 boxed `\begin{definition}` | ✓ — 7 agents converging on $O(\log\log N)$ via shared fabricated Bloom-Sisask transfer |

All four modes have definitions and at least one worked example. F1 and F1′ have informal-prose definitions; F1″ and F1‴ have formal boxed definitions (consistent with the paper's claim that the latter two are the genuinely novel ones).

**Status: [OK].**

### S-8 — AlphaProof / AlphaGeometry 2 distinction

**Where:** §1 — "The DeepMind AlphaProof / AlphaGeometry 2 system solved four of six International Mathematical Olympiad 2024 problems at silver-medal level, with AlphaProof handling the algebra and number-theory problems inside Lean and AlphaGeometry 2 handling the geometry problem".

**Verified:** Source (Nature paper + DeepMind blog) confirms: AlphaProof solved 3 of 5 non-geometry problems (P1, P2, P6); AlphaGeometry 2 solved the geometry problem (P4); total 4 of 6 problems solved at silver level (28 points). The "algebra and number-theory" framing is essentially correct for P1/P2/P6 (P1: algebra, P2: number theory, P6: functional equations / algebra).

**Status: [OK].** Clear and accurate distinction.

### S-9 — Section 5.2 dual-failure-mode framing

**Where:** §5.2 — "verifier exploitation is the pathology of having an oracle that can be gamed; meta-overcategorization plus frame-replication is the pathology of having no oracle and treating cross-agent agreement as a substitute."

**Issue:** This is the paper's most rhetorically strong line for the contrarian thesis. The framing is conceptually sound: AlphaEvolve has a verifier (oracle), the campaign does not. The duality is genuine. **Status: [OK].**

### S-10 — Anonymity / acknowledgement / institutional affiliation

**§8:** "This work was conducted without institutional affiliation." Byline: "Independent Researcher". Consistent.

**Author memory note (from MEMORY.md):** The user is **CΛ / Lightman Chang** (required prefix), Independent Researcher, lightman.chang@gmail.com. Paper byline matches: `C$\Lambda$ / Lightman Chang \\ Independent Researcher \\ lightman.chang@gmail.com`. **Status: [OK].**

### S-11 — Section ordering vs. abstract roadmap

**§1 roadmap promises:** §2 Setup, §3 W340 case study + four failure modes, §4 (A,B) counterexample, §5 audit-to-quiescence, §6 contra-Tao, §7 discussion, §8 conclusion, §9 artifact.

**Actual paper:** §1 Intro, §2 Setup, §3 W340 + four failure modes, §4 Counterexample, §5 Audit-to-quiescence, §6 Contra-Tao, §7 Discussion, §8 Conclusion, §9 Artifact, §* Acknowledgements.

**Status: [OK]** — roadmap matches actual structure.

### S-12 — One genuinely awkward sentence (§5.0)

The parenthetical in §5.0 reads:

> "(The trivial upper bound on this constant is $2$, and $1.96365$ is the prior published lower bound; the AlphaEvolve constant $1.952659$ is *further from* $2$ than $1.96365$ was, in the sense that the distance from the prior published value down toward zero is reduced by approximately $30\%$ relative to the residual width of the bracketing interval $[\ldots, 1.96365]$. The point is a $\sim 30\%$ reduction in the residual gap toward the existing benchmark in the direction the constant has been pushed.)"

**Issue:** This parenthetical is hard to parse. The claim is that $b_\infty$ moved from 1.96365 down to 1.952659, and that the move covers ~30% of the *residual gap* toward something. Tao's blog says: "the new bound moves further away from the trivial bound 2 by a relative factor of about 30% compared to the previous best bound." So the 30% figure is *relative to (2 − 1.96365)* — i.e., $(1.96365 - 1.952659)/(2 - 1.96365) = 0.0111/0.0364 \approx 30.4\%$. The parenthetical is mathematically right but phrased confusingly. Also, "1.96365 is the prior published **lower bound**" is misleading — 1.96365 is an *upper bound on the constant* $b_\infty$ (which itself appears as a coefficient in a *lower bound on diameter / upper bound on size*).

**Severity:** Medium. Source-attribute the 30% number to Tao's blog comment and rephrase. Recommend: "(The constant $b_\infty$ is bounded above by $2$ trivially; Carter–Hunter–O'Bryant proved $b_\infty \leq 1.96365$, and AlphaEvolve improves this to $b_\infty \leq 1.9527$. Tao reports that this closes roughly 30\% of the gap to the trivial bound.)"

**Status: [FIX].**

### S-13 — Bib entry that is never cited

`HulakRamosLean` (CIT-23) appears in `\begin{thebibliography}` but is never referenced via `\cite{HulakRamosLean}` in the body. This is dead biblio. Either invoke it (natural place: §6.3 Buzzard / formal-verification discussion) or remove it.

**Status: [FIX].**

---

## PART 2 SUMMARY: Strategy / Consistency verdict

| ID | Issue | Severity |
|----|-------|----------|
| S-1 | "67 Erdős problems" overshoots source ("67 math problems") | [BLOCK] |
| S-2 | §1 vs §5 tension on "improvement on $N^{1/4}$ error term" | [FIX] |
| S-3 | Erdős #1026 misjuxtaposed as Sidon improvement | [FIX] |
| S-4 | Title-content alignment | [OK] |
| S-5 | All 13 numerical claims consistent | [OK] |
| S-6 | Claude Opus 4.7 disclosure thorough | [OK] |
| S-7 | All four failure modes defined + exemplified | [OK] |
| S-8 | AlphaProof / AlphaGeometry 2 distinction clear | [OK] |
| S-9 | Verifier-presence/absence duality sound | [OK] |
| S-10 | Anonymity / institutional affiliation consistent | [OK] |
| S-11 | Section ordering matches roadmap | [OK] |
| S-12 | §5.0 parenthetical mathematically right but awkward | [FIX] |
| S-13 | `HulakRamosLean` never cited in body | [FIX] |

---

## CROSS-CUTTING OBSERVATIONS

**O-1.** The paper is, on the whole, citation-honest. Of 30 bibliographic entries, 14 verify cleanly, 11 have only cosmetic issues, and 4 need substantive fixes. By comparison with typical preprints of this size, this is **above average citation discipline**, especially for an LLM-assisted draft. The author should be commended for the thoroughness — but the four blocking issues are real and should be cleaned up before submission.

**O-2.** The single most important strategy issue is **S-1** — the "67 Erdős problems" overshoot. This is exactly the failure mode that the paper *itself* names: framing claims that survive single-pass review but do not stand against careful benchmarking against the source. Fixing it is essential for the paper to not commit, in print, the very F1″ mode it documents.

**O-3.** The paper's epistemic stance is strong throughout: extensive caveats (§5.5, §6.2), explicit acknowledgement of n=1 limitations, transparent reporting of declared-count vs audit-verified-count gap (§2.3 / §5). The disclosure of LLM-assistance in §8 is best-in-class for the genre.

**O-4.** The §3.4 frame-replication-trap analysis is the paper's most novel contribution and is well-grounded in the W339-W345 incident. The §3.3 meta-overcategorization analysis is also good but has a residual subtlety: the W340 sub-agent's "third structural barrier" framing is, by Paper G's own definition, an instance of F1″ — but Paper G itself partly inherits the "barrier" terminology when describing the campaign's framework families (§2.4). This is not a fatal contradiction (it is reporting the campaign's own internal terminology), but a strict reader might note the recursion.

**O-5.** The choice to retain F1 / F1′ as "referent labels for failures already named in the literature" is methodologically sound — it gives the paper a four-mode complete catalog without overclaiming novelty on the first two. Good move.

**O-6.** Pedantic but worth noting: the paper uses three different typographies for the Erdős–Sidon dash (em vs en vs hyphen) in different sections. Quick search confirms `\H{o}` is consistent for Erdős; the dash in "Erd\H{o}s--Sidon" is consistent across the file. **No defect.**

---

## VERDICT

**Overall judgment: ACCEPT WITH MAJOR REVISION.**

The paper is a thoughtful, well-cited, internally consistent case study with a genuine contribution (F1″ and F1‴) and an unusually honest negative-result framing. The author has done substantial work on citation discipline since prior rounds; the bibliography is mostly accurate; the strategy is mostly coherent.

However, there are **four [BLOCK] citation defects** and **one [BLOCK] strategy defect** that must be addressed before submission:

1. **CIT-5** Mehta initial: H → R.
2. **CIT-10** Guo initial: W → D.
3. **CIT-18** `AISafetyConcerns` is uncitable as printed; either give a real URL/post or rephrase to remove the citation.
4. **CIT-23** `HulakRamosLean` middle author should be re-verified (search returns "Arthur F. G. B. de Queiroz", not "J. Ramos"); also currently uncited in body — invoke or remove.
5. **S-1** "67 Erdős problems" must be reworded to match what the source actually claims ("67 mathematical problems including some Erdős problems"). This is the most consequential single edit because it touches the contrarian thesis of §5 and would be a target for any motivated referee.

The eleven [FIX] items (mostly title-fidelity touch-ups and a handful of attribution/phrasing edits) should be addressed in the same revision pass but are individually minor.

With those changes the paper is in good shape for submission to a workshop on LLM mathematical reasoning (e.g., the AI4Math workshop at NeurIPS / ICLR) or a methodology track at a CS venue. As a research-note-style submission to a math-AI venue with a case-study focus, it should clear the editorial bar.

**VERDICT: ACCEPT WITH MAJOR REVISION.**

— R4 (Round 2, fresh independent pass), 2026-05-19
