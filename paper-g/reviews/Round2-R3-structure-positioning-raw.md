# Paper G — Round 2 R3 Review: Structure & Positioning (raw)

**Reviewer role.** R3, fresh independent structure/positioning review for workshop submission.
**Paper.** `/root/proof/paper-g/paper.tex` (492 lines, 7 numbered sections + Artifact + Acknowledgements, ~30 bib items).
**Title.** "Frame-Replication Traps and Meta-Overcategorization: A 94-Round Case Study from an LLM-Assisted Erdős–Sidon Attack."
**Author.** CΛ / Lightman Chang (Independent).
**Venue assumption.** Workshop format (NeurIPS MATH-AI / AAAI Math Reasoning / AITP class).

I have read the paper end-to-end once and re-read §1, §3, §7, §8, the abstract, and the acknowledgements again for cross-section consistency. This review is independent of R1/R2/R4 in the same round.

---

## 1. Main contribution focus — is the headline consistent?

### What the paper says the headline is

I traced the "headline" claim across four locations:

- **Abstract (line 35):** "Its headline contribution is the isolation of two LLM-math failure modes that we believe are not directly captured in the existing AI4Math literature" — meta-overcategorization (F1″) and frame-replication trap (F1‴). The artifact and the (A,B) counterexample and audit-to-quiescence failure are explicitly demoted to "secondary contributions" / "motivating contrast."
- **§1 Introduction (line 48):** "Our **headline contribution** is the isolation and naming of two LLM-math failure modes …: meta-overcategorization (F1″) and the frame-replication trap (F1‴). The remaining material … is supporting context for the headline naming, not a claim of co-equal novelty." — explicit demotion language, matches abstract.
- **§3 W340 Episode (lines 117–175):** This is where F1″ and F1‴ are defined and developed. F1 and F1′ are explicitly treated as subsumed-by-prior-work referents (§3.1 line 129, §3.2 line 135). The section's structure is correctly proportioned: F1 gets ~5 lines, F1′ gets ~5 lines, F1″ gets ~17 lines with a Definition box and an Observation, F1‴ gets ~17 lines with a Definition box and an Observation.
- **§8 Conclusion (line 331):** "We name two failure modes we believe are not directly captured in existing AI4Math literature: meta-overcategorization (F1″) … and the frame-replication trap (F1‴)." — verbatim consistent with abstract and §1.

**Verdict on consistency.** The four locations agree. The paper has a single, repeated headline ("we name F1″ and F1‴") and is disciplined about demoting the (A,B) counterexample, the audit-to-quiescence observation, and the contrarian-Tao positioning to secondary status. This is a substantial improvement over the typical case-study draft, where everything-is-the-headline.

### One residual tension

The abstract's last sentence (line 35) says "The artifact is the contribution: we release the 361-sub-agent transcript as a case-study record of what an LLM-driven attack on an open conjecture looks like in negative space." This sentence reads as if the artifact were the contribution, while the prior sentence said the failure-mode naming is the headline. Workshop reviewers will notice the seam.

**Suggested fix.** Change "The artifact is the contribution" to "The artifact supports the contribution" or "The campaign transcript is released as evidence for the failure-mode catalogue." This is a one-word edit that removes the only consistency wobble I found.

---

## 2. Scope creep — too many themes for a workshop paper?

### What the paper covers

Counting distinct themes the paper introduces:

1. F1 (single-claim defect) — explicitly subsumed-by-prior-work referent.
2. F1′ (synthesis overstatement) — explicitly subsumed-by-prior-work referent.
3. F1″ (meta-overcategorization) — novel naming, primary headline.
4. F1‴ (frame-replication trap) — novel naming, primary headline.
5. The (A,B) counterexample story (§4) — Lakatos corollary.
6. The tradition-bounded counterexample-search heuristic (§4.4) — operational.
7. The audit-to-quiescence-failure conjecture (§5) — distinct claim about an open-conjecture audit dynamics.
8. The contrarian position vs. Tao AlphaEvolve (§6) — positioning material.
9. The four operational suggestions (§7.1) — methodology-lite.
10. Six explicit limitations (§7.2).
11. The vibe-proving / reasoning-failures-survey embedding (§7.4).

That is eleven distinct themes in a workshop paper.

### Is that too many?

For a **regular workshop paper** (4–6 pages typical, 8 pages max), this is at the upper edge but not over it. Each theme is short — F1/F1′ are paragraphs, the operational suggestions are a four-item list, the limitations are a six-item list. The two headline failure modes (F1″, F1‴) get the most space and that's appropriate.

For a **strict short-paper** workshop (4 pages including refs), this would not fit. The paper as drafted appears to be targeting the 6–8 page workshop band; at 11pt with 1in margins, ~492 LaTeX lines, it likely compiles to ~10–12 pages of body which is **over** the typical workshop ceiling.

### Specific scope-creep observations

- **§5 (audit-to-quiescence failure)** is the weakest fit for the "headline = F1″/F1‴" framing. It introduces a third novel claim (the conjecture, line 253) that is *not* mentioned in the abstract's headline sentence and that has its own evidentiary structure (compare to arXiv:2605.12280 baseline). The paper would be tighter if §5 were either (a) folded into a single observation in §3 about how F1″/F1‴ explain audit non-convergence, or (b) explicitly elevated to a third headline contribution and the abstract updated.
- **§6 (contra-Tao positioning)** is the second-weakest fit. The contrarian framing is interesting and well-handled (see §3 below), but it is positioning, not contribution. A 5–6 line paragraph in §1 or §8 plus the §6.5 caveat would do the same work as the current full section.
- **§7.4 (vibe-proving)** is a one-paragraph community-positioning embed. It's fine where it is but adds bibliographic surface area (the VibeProving and ReasoningFailuresSurvey references appear only here).

### Net assessment

The paper has scope creep at the **section level** but not at the **headline level**. The headline is clean and consistent. The body is slightly bloated for a workshop. **Mild trim suggested**, but the paper is structurally publishable as-is for a generous workshop length cap.

---

## 3. Positioning vs Tao AlphaEvolve — honest contrarian framing or marketing?

This is the single most consequential positioning question for the paper, because the contrarian frame is the most attention-grabbing element and also the most attackable.

### What the paper claims

§1 (line 42) and §6 (lines 261–289) frame the paper as a "counterpoint" / "contrarian counterpoint" to Tao's late-2025 AlphaEvolve exposition. The specific framing is:

- AlphaEvolve advanced ~67 Erdős problems (the paper carefully cites Tao's specific figure, not the "100+" community figure — good practice, line 263).
- Our campaign advanced **zero** on the Lindstrøm-gap question, despite scale.
- Therefore: the public narrative is selection-on-success, and we contribute a fully-reported negative case.

### Is the framing honest?

I find it **substantially honest** for these reasons:

1. **Explicit different-problem caveat (§6.1, lines 267–271).** The paper distinguishes the Carter–Hunter–O'Bryant constant-improvement problem (numerical optimisation, verifier present) from the Lindstrøm-gap asymptotic-structural problem (no verifier). This is the single most important caveat against the contrarian framing being unfair, and the paper makes it before any reviewer needs to.
2. **Explicit different-stack caveat (§6.5, line 287–289).** The paper explicitly names the stack difference (Gemini + evolutionary search + numerical verifier vs. Claude Opus 4.7 + agent-spawn-and-audit + no verifier) and explicitly disclaims general-LLM-stack conclusions. The §6.5 paragraph is, to my eye, the single best-written paragraph in the paper from a defensive-positioning standpoint.
3. **"Complementary, not contradictory" framing (§6.4, lines 283–285).** The paper does not assert Tao is wrong. It asserts the report's evidentiary scope is narrower than the public framing sometimes suggests. This is a defensible weaker claim.
4. **Cites Tao's own caveat material.** The paper cites Tao's identification of verifier exploitation as a known methodological challenge (§6.2, lines 273–277) and uses it to ground the absence-of-verifier-vs-verifier-exploitation duality. This is engaging with Tao's actual evidentiary structure rather than caricaturing it.

### Where it tips toward marketing

There are two places where the contrarian framing benefits from sharper marketing language than the evidence strictly supports:

- **Abstract (line 35):** "As a motivating contrast we position the report against Tao's late-2025 expositions advancing dozens of Erdős problems with AlphaEvolve." — This is fine.
- **§8 Conclusion (line 333):** "We frame the campaign as a contrarian counterpoint to the dominant AI4Math success-narrative of late 2025, in particular to the November 2025 expositions advancing dozens of Erdős problems via AlphaEvolve and related systems: the Lindstrøm-gap question, structurally different from the constant-improvement Sidon sub-problem that AlphaEvolve attacked, did not yield in this campaign." — Slightly more aggressive. The phrase "dominant AI4Math success-narrative" is a rhetorical lift; the actual narrative is more nuanced.

### Net assessment

The contrarian framing is **honest, with mild rhetorical lift in the conclusion** but with proper caveats up-front and a model-citation discipline that is better than typical. A hostile reviewer can still claim the framing oversells, but the §6.5 caveat (line 287–289) pre-empts the strongest version of the objection. **No structural change recommended**; one or two sentences in §8 could be softened if a reviewer pushes.

---

## 4. Different-stack / different-attack-mode caveat — preempted?

This is partially covered above in §3 but deserves its own bullet because it is the most likely workshop reviewer comment.

### The objection in its strongest form

"You ran one model (Claude Opus 4.7) with one harness (Claude Code agent-spawn) on one problem (Lindstrøm gap) and concluded that LLM-driven attacks on asymptotic-gap problems fail. AlphaEvolve uses a different model, a different outer-loop method (evolutionary search), and a different verification regime (numerical verifier on a constant-optimisation sub-problem). Your negative result tells us nothing about LLM capability in general."

### Is it preempted?

Yes, in **three independent places**:

1. **§6.1 (lines 267–271).** Acknowledges the different-problem nature (asymptotic-structural vs. numerical-optimisation).
2. **§6.5 (lines 287–289).** Acknowledges the different-stack nature and explicitly disclaims general-LLM-stack conclusions: *"the contrarian framing is offered only as a sceptical complement to the dominant success narrative, not as a general claim that LLM-driven attacks on asymptotic-gap problems cannot succeed. A controlled cross-stack comparison would require running multiple stacks on the same problem with matched compute budgets, which is outside the present scope."*
3. **§7.2 Limitations (lines 311 and 313 — items 3 and 5).** Model-version effects and catalogue incompleteness explicitly named.

The §6.5 paragraph is sufficient to disarm the strongest form of the objection. A reviewer who insists on raising it anyway has not read §6.5.

### Net assessment

**Well-preempted.** The defensive scaffolding is in place. The remaining residual is that a hostile reviewer will say "you preempt the objection but you don't actually address it" — i.e., they will demand a cross-stack comparison. The paper's response (§6.5: "outside the present scope") is the correct workshop response.

---

## 5. Workshop venue prediction

Three plausible target venues, in decreasing fit:

### NeurIPS MATH-AI Workshop — best fit

- The workshop explicitly invites work on LLM-driven mathematics, failure modes, and benchmarks. The paper is in their stated area.
- The contrarian-counterpoint-to-AlphaEvolve framing is on-trend for late-2025/2026 NeurIPS workshops; AlphaEvolve is a NeurIPS-adjacent system and a contrarian case study is a natural workshop slot.
- The 6–8 page workshop format will fit the paper with mild trimming (see §2 above).
- The audience is ML researchers who will be receptive to the multi-agent-failure-modes naming (F1″, F1‴) and will mostly not care about the additive-combinatorics depth.
- **Estimated acceptance probability: moderate (30–45%).** The main risk is the n=1 objection (see §6 below). The audience will see the negative-result framing as either refreshing (positive) or as an anecdote (negative); it depends heavily on the area chair.

### AAAI Math Reasoning Workshop — secondary fit

- Similar profile but typically less heavy on the LLM-failure-mode-naming agenda; more on benchmarks and methods.
- The paper's lack of a benchmark contribution (it is purely descriptive) makes it a worse fit than NeurIPS MATH-AI.
- **Estimated acceptance probability: low-to-moderate (20–35%).**

### AITP (AI for Theorem Proving) — poor fit

- AITP is heavily focused on formal-system integration (Lean, Coq, HOL Light, Isabelle, etc.). The paper's explicit non-formalisation (§7.4 line 327, "Our campaign was not Lean-formalised") is a feature for the paper's argument but a bug for AITP's reviewer pool.
- The Buzzard reference (§7.4 line 327) acknowledges the Lean-as-defense argument, which AITP reviewers will read as "you know what you should have done and you didn't."
- **Estimated acceptance probability: low (10–20%).**

### Recommendation

**NeurIPS MATH-AI** is the primary venue. AAAI Math Reasoning is a viable backup. AITP would be a misfire.

---

## 6. Top-3 reviewer objections at workshop

Predicting in order of likelihood:

### Objection #1 (90% likely): n=1 single campaign anecdote

This is the single most predictable workshop objection. The paper itself anticipates it (§7.2 item 1, line 309): *"This is a single campaign on a single problem with a single LLM stack (Claude Opus 4.7 within Claude Code). We do not have cross-campaign evidence for any of the named failure modes. The case-study mode of inference is the most we claim."*

**Defensive scaffolding present:**
- Limitation explicitly named.
- "Case study" framing in title, abstract, §1.
- §7 ("We do not extract a methodology from n=1") is explicit.

**Residual weakness:** Workshop reviewers vary widely on whether they accept case-study contributions at all. Reviewers from CS-theory tradition will accept; reviewers from empirical-ML tradition may not. The paper does the maximum it can to disarm the objection without changing the underlying evidentiary structure.

**Predicted reviewer text:** "Interesting observations but n=1 makes the failure-mode taxonomy speculative. Would be strengthened by a second campaign or a meta-analysis of multiple campaigns."

**Defensibility:** Medium-high. Paper can respond that the case-study category is well-established in the existing AI4Math literature (Frieder et al., BrokenMath, Proof-or-Bluff are all individual-campaign reports) and that the failure-mode naming is offered as a contribution to an evolving open taxonomy (§7.2 item 5 line 313 makes this explicit).

### Objection #2 (75% likely): Post-hoc nature of failure-mode labels

The paper anticipates this (§7.2 item 4, line 312): *"The four labels F1 / F1′ / F1″ / F1‴ were formulated after the campaign as descriptors of the patterns we observed, not as pre-registered hypotheses to be tested by the campaign."*

**Defensive scaffolding present:**
- Limitation explicitly named.
- Pre-registration call-back in §7.1 item 1 ("Pre-register publication thresholds") implicitly contrasts with the paper's own post-hoc nature.

**Residual weakness:** The F1″/F1‴ distinction is sharp and well-grounded in the W340 episode, but a sceptical reviewer can still ask "did you produce these labels because they're the joints of the phenomenon or because they happen to fit your one episode?" The paper's answer is "we don't know, future work needed" — which is honest but unsatisfying.

**Predicted reviewer text:** "The four failure-mode labels are clean post-hoc descriptors of one campaign but it is unclear whether they generalise. F1″ in particular feels like a label for what happened with W340 specifically; would it apply to any other case study?"

**Defensibility:** Medium. The paper's response is essentially "wait for follow-on work" (§7.2 item 5). A more defensible response would be a quick literature scan checking whether F1″ / F1‴ pattern-match to any *prior* reported cases in the AI4Math literature; the paper does not do this comprehensively, which is a missed opportunity. The closest the paper gets is the AISafetyConcerns citation (§3.3 line 155) and the snowballing/BrokenMath/MultiAgentDebate triangulation (§3.4 line 175).

### Objection #3 (65% likely): Artifact release plan completeness

The paper says (§9 Artifact, line 337): *"Release plan and licensing terms are deferred to a companion artifact submission. The transcript includes the W340 lineage, the W347/W348/W349 triple-audit, the (A,B) counterexample search trace, and the campaign-wide decisions log."*

**Defensive scaffolding present:** The artifact is named as the supporting evidence for the case-study contribution (multiple times in §1, §6, §8).

**Residual weakness:**
- "Deferred to a companion artifact submission" is a red flag for workshop reviewers, especially for a paper whose abstract says "The artifact is the contribution" (line 35).
- No explicit URL, repository, license, or release timeline. No statement of what redactions (if any) will apply. No statement of the artifact format (markdown? JSON? raw transcripts?).
- Reproducibility statement (§7.2 item 6, line 314) acknowledges the transcript-inspection mode but does not commit to a release date or platform.

**Predicted reviewer text:** "The artifact is central to the paper's contribution but no concrete release plan is provided. What is the expected URL? What is the license? Will personally identifying information be redacted? Will the artifact be available at submission time, at acceptance time, or only later?"

**Defensibility:** Low-to-medium. The paper has the most work to do here. **This is the single most actionable area for revision.**

### Other objections worth flagging (lower probability but credible)

- **Objection #4 (40%):** F1″ overlaps with existing AI safety literature on specification gaming / sycophancy more than the paper admits. The AISafetyConcerns citation (line 155, ref 19) is one line and the paper does not engage with the deeper Goal-Misgeneralisation / Specification-Gaming literature (DeepMind, Krakovna et al.).
- **Objection #5 (35%):** F1‴ overlaps with the multi-agent debate literature (cited, ref 18) and with research on prompt-injection and supply-chain attacks more than the paper admits. The "frame-replication" name is new but the *phenomenon* (shared-source contamination across nominally-independent oracles) is well-known in the AI-safety oversight literature; the paper does not engage with that lineage.
- **Objection #6 (25%):** The (A,B) counterexample, while vivid, is "retroactively identified in Bloom–Golomb 1977" — i.e., it's a fifty-year-old object. A reviewer may push back on the §4 framing as overstating campaign-internal novelty.

---

## 7. Limitations section honesty

§7.2 (lines 306–315) lists six limitations:

1. n=1.
2. Operator effects.
3. Model-version effects.
4. **Post-hoc nature of failure-mode labels.**
5. **Catalogue incompleteness.**
6. Reproducibility-in-strict-sense not practical at this scale.

I find this **above the typical workshop-paper bar for honesty**. Specifically:

- Items 4 and 5 (post-hoc labels, catalogue incompleteness) are the two items that most papers in this space *omit*. The paper not only includes them but uses precise language ("formulated after the campaign as descriptors … not as pre-registered hypotheses"; "should be read as additions to an evolving open catalogue rather than as a closed taxonomy"). This is genuinely good practice.
- The "What the campaign was not" subsection (§7.3, line 317–319) is unusual in workshop papers and is excellent practice. It enumerates **specifically what the paper does not claim**: no proof, no construction, no bound, no Lean formalisation, no barrier theorem, no controlled comparison. The list directly heads off over-reading.
- Item 2 (operator effects) is rarely admitted in LLM-driven research papers and is admitted here.

### What is missing or weak

- **Selection-bias-on-failure-mode-naming** is not explicitly listed. The paper says "we observed these failure modes" without acknowledging that we may have observed them *because we were looking for them*. The F1″ label was crystallised after the round-94 triple-audit, which itself was tasked with looking for framing claims (§3.3 line 147). A reviewer may push back here.
- **No discussion of the meta-controller's role in producing the failure modes.** The campaign was driven by the author. Some of the "frame replication" may be the meta-controller's own framing leaking into the sub-agent prompts. The paper says "operator effects" generically (item 2) but does not engage with the specific mechanism.

### Net assessment

**Above-average honesty for a workshop paper.** The limitations section is one of the paper's strongest defensive elements. Minor improvements possible (selection-bias-on-naming, meta-controller-as-cause) but not blocking.

---

## 8. Overall tone — case study not framework?

### What the paper says it is

- Title: "A 94-Round Case Study."
- Abstract line 35: "we release the 361-sub-agent transcript as a case-study record."
- §1 line 43: "It is a structured case study."
- §7 line 293: "We do not extract a methodology from n=1."
- §7.4 line 323: "the largest documented vibe-proving artifact … we provide a worked instance at unusual scale."
- §8 line 335: "The case study is offered as record."

The case-study framing is **maintained consistently** across all eight major sections.

### Where the framing slips

A few places where the language drifts toward framework-claim:

- **§3.3 F1″ Observation (line 152):** "A meta-overcategorization claim is detectable by the heuristic: …" — this is a generalisation, not a case-study observation. It is framed as a deployable heuristic. Mild slip.
- **§3.4 F1‴ Observation (line 172):** "In a multi-agent LLM-driven campaign, any load-bearing quantitative claim must be re-derivable …" — similarly, this is a deployable rule, not a case-study observation. Mild slip.
- **§5.3 Observation (line 253):** "For an LLM-driven campaign targeting an open mathematical conjecture, iterative audit cycles will fail to reach quiescence within any practical horizon …" — explicitly framed as a *conjecture*, which is honest, but the conjecture itself is a general claim about LLM-driven campaigns, not a case-study observation. Moderate slip.
- **§7.1 Operational suggestions (line 297–304):** Four deployable suggestions. The paper headers this with "For practitioners running multi-agent LLM-driven campaigns on open conjectures:" — general advice, not case-study.

The case-study framing is **mostly maintained but with several deployable-heuristic and conjecture-shaped slips**. None of these are dishonest — the paper is upfront that it offers "operational suggestions" — but a strict reviewer will note the tension between "case study" and "deployable heuristic for practitioners."

### Net assessment

**Case-study framing is dominant and honest, with mild slippage in §3.3, §3.4, §5.3, and §7.1.** The slippage is the necessary consequence of trying to make a case study useful to other practitioners; one cannot offer takeaways without generalising at least a little. A reviewer who insists on full case-study purity could push back, but they would be unreasonable. **No structural change recommended.**

---

## 9. Cross-section consistency checks

I verified the following internal consistencies:

- **361 sub-agents.** Appears in abstract, §1 (line 46), §2.3 (line 90), §7.2 item 6 (line 314), §8 (implicit), §9 (line 339), Acknowledgements (line 343). Consistent.
- **94 rounds.** Appears in title, abstract, §1, §2.3, §8. Consistent. NB: abstract says "round 94 is the final round with closed-out audit findings; round 95 was in progress at draft time but did not change the inventory" (line 35) — this is a careful, defensible framing.
- **21 audit corrections / 7 major audit cycles.** Appears in abstract, §1 (line 46), §2.3 (line 91), §5.2 (line 239), §8 (line 331). Consistent.
- **42 declared / 35 audit-verified sealings.** Appears in abstract, §1 (line 46), §2.3 (line 93–94), §5.2 (line 244). Consistent.
- **W340 / W347 / W348 / W349.** W340 appears throughout §3. W347/W348/W349 appear in §3.3 (line 147), §3 intro (line 119), §5.2 (line 245), §9. Consistent.
- **(A,B) = ({0,1,5,7,15,18}, {0,1,3,8,14,18}).** Verified in §4.1 (line 186), §4.3 examples (line 202–215). Consistent.
- **MEMORY anchor: R91 / 91 rounds / 349 sub-agents / 21 audits / 35 sealings.** The paper reports 94 rounds / 361 sub-agents / 21 audits / 35 sealings. The 91→94 and 349→361 deltas reflect post-R91 campaign progress (see §1 line 46 explicit note "audited at round 91 and again at round 94"). Internally consistent with the paper; external consistency with MEMORY anchor is preserved with the round 91–94 audit-update language.

No numerical or attribution inconsistencies found.

---

## 10. Title evaluation

**Current title:** "Frame-Replication Traps and Meta-Overcategorization: A 94-Round Case Study from an LLM-Assisted Erdős–Sidon Attack."

### What works

- Names the two headline failure modes upfront. Reader knows what the paper is about within the first ten words.
- "94-Round Case Study" sets scale and genre expectation.
- "LLM-Assisted Erdős–Sidon Attack" places the paper in two communities (AI4Math, additive combinatorics).
- 22 words / ~150 characters — borderline long but workshop-acceptable.

### What might be cut

- "94-Round" is precise but possibly bait. A reviewer who skim-reads may infer the paper is about scale-as-a-result, not about failure-mode naming. The headline contribution is the naming, not the scale. **Suggestion:** consider "A Case Study from a 94-Round …" or simply drop "94-Round" and rely on the abstract for scale claims.
- "LLM-Assisted" is slightly soft. The campaign was LLM-driven, not LLM-assisted (the LLM was the primary agent, not an assistant to a human prover). **Suggestion:** "LLM-Driven."

### Net

Title is workable. Two minor word-choice improvements possible.

---

## 11. Bibliography health (positioning-relevant only)

I am not auditing the full bibliography (that is R4's role) but flag positioning-relevant items:

- **TaoAlphaEvolve2025, TaoBlogNov2025, TaoErdos1026:** Specific Tao citations are correctly disaggregated (paper, blog, problem narrative). The paper's discipline about citing only what is in the specific exposition (not the broader "100+" figure) is good practice.
- **ErdosProblemsSite:** Cited as community tracker with explicit "we cite only what is in the specific Tao expositions" disclaimer (line 263). Good practice.
- **VibeProving, ReasoningFailuresSurvey, IterativeAudit, HulakRamosLean, SpecGamingLLMs:** Five 2026 arXiv items. R4 should verify these exist; from a positioning standpoint they look plausible (they fit the "late-2025 / early-2026 LLM-math methodology" wave).
- **AISafetyConcerns:** Listed as "Survey article, AI Alignment Forum, 2024" — this is unusually informal for a bib entry. Workshop reviewers will notice. Either replace with a peer-reviewed citation (Krakovna et al. specification gaming examples list; Hendrycks et al. concrete problems in AI safety) or remove. **R4 should flag.**
- **BloomGolomb1977:** Critical citation for §4.2 (the retroactive identification). R4 should verify.
- **BloomSisask2020:** Critical citation for §3.4 (the fabricated transfer lemma). R4 should verify; the paper claims the transfer "does not exist in their work" (line 167) — this is a strong negative claim that needs to be defensible.

---

## 12. Summary of recommended structural / positioning changes

In decreasing priority:

1. **High priority — Artifact release plan (§9).** Currently "deferred to a companion artifact submission." For a paper whose abstract says "the artifact is the contribution," this is the single weakest defensive element. Add: target URL or platform (GitHub repo / Zenodo DOI), license (CC-BY-4.0 suggested for transcripts), redaction policy (any?), release date (at submission, at acceptance, or earlier?).
2. **High priority — Abstract last sentence (line 35).** Soften "The artifact is the contribution" to "The artifact supports the case-study contribution" or equivalent. Removes the only abstract-vs-§1 wobble.
3. **Medium priority — §5 (audit-to-quiescence failure) framing.** Either fold into §3 as an observation about F1″/F1‴ dynamics, or elevate to a third headline claim in the abstract. The current middle-ground is the single biggest scope-creep risk.
4. **Medium priority — §6 (contra-Tao positioning) length.** Section §6 is currently five subsections. The §6.5 caveat is the strongest part; §6.1–§6.4 could be compressed to one or two paragraphs without loss.
5. **Low priority — Title.** Consider dropping "94-Round" or replacing "LLM-Assisted" with "LLM-Driven."
6. **Low priority — F1″ literature engagement.** A single AISafetyConcerns citation is thin for the claim that F1″ is novel. One or two additional citations to specification-gaming / Goodhart-style oversight literature would harden the novelty claim.
7. **Low priority — Selection-bias-on-naming admission.** Add as a seventh limitation in §7.2 or as a sentence in item 4 (post-hoc nature).

---

## 13. What the paper does unusually well (positioning standpoint)

To balance the critique:

- **Demotion language is consistent and effective.** Multiple sections explicitly demote F1, F1′, (A,B) counterexample, audit-quiescence, and contra-Tao positioning to "secondary / supporting / motivating contrast." This is rare and good.
- **Caveats are front-loaded, not buried.** §6.1 (different problem), §6.5 (different stack), §7.2 (six limitations), §7.3 (what the campaign was not). The defensive scaffolding is structurally placed where reviewers will read it.
- **Tone is honest about negative result.** "Zero unconditional improvements" is in the abstract, §1, §2.3, §6, §8. No attempt to oversell the campaign's positive content.
- **Author identity / institutional context.** Independent Researcher signature; no claim of institutional backing; explicit "without institutional affiliation" in Acknowledgements (line 343). This matches author byline norm.
- **LLM-assistance disclosure.** §10 (Acknowledgements, lines 341–343) explicitly and unusually fully discloses LLM use in the campaign, the audits, *and the drafting of the paper itself*. This is workshop-best-practice and is rare.

---

## Recommendation

**Conditional accept with revisions** at a workshop venue (NeurIPS MATH-AI preferred). The paper has:

- A clean, consistent, well-positioned headline contribution (F1″ + F1‴) that is repeated faithfully across abstract, §1, §3, §8.
- Properly-demoted secondary material that does not compete with the headline.
- Strong defensive scaffolding around the n=1, post-hoc, and different-stack objections.
- An honest limitations section above workshop average.
- One genuinely weak element (artifact release plan) and several minor wobbles (abstract last sentence, §5 framing, §6 length, title precision).

The paper is structurally ready for workshop submission. The revisions are localised and not architectural.

**VERDICT: ACCEPT-WITH-REVISIONS** (workshop venue).
