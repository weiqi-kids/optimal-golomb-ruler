# Phase 2 Novelty Audit — Paper G ("Lessons from a 95-round LLM-driven attack on Erdős-Sidon")

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Date.** 2026-05-19
**Audit type.** Phase 2 Novelty (AI4Math / LLM-mathematics methodology literature, not number-theory literature).
**Audit perspective.** This paper is a *methodology* paper (case-study + failure-mode catalog). Its novelty is judged against AI4Math, LLM-reasoning, and AI-for-research-methodology venues — not against Sidon-set / additive-combinatorics venues. Treat as fundamentally different from Papers A–D.
**Status.** Raw audit, adversarial mindset, written for the meta-team and the campaign archive.

---

## §1. Recap of Paper G's claimed contributions

The campaign self-describes Paper G as carrying five distinct contributions:

1. **A 95-round / 363-sub-agent / 24-audit case study** of LLM-driven attack on Erdős-Sidon (a 50-year-open conjecture in additive combinatorics). The artifact is real: `STATUS-REPORT.md`, `decisions.md` (1855 lines / 44 phases), proof.md, INDEX.md, TIMELINE.md, and ~360 W-files in `exploration/wild-attempts/`. Net mathematical outcome: zero unconditional improvements on Lindström's 1969 $\sqrt N + N^{1/4} + 1$ bound, 35 audit-verified independent sealings at that wall, one genuinely new lemma (W341 Lemma 5.2 Host-Kra collapse on Sidon sets via parallelogram exclusion).

2. **A 4-failure-mode catalog** (F1, F1', F1'', F1''') accumulated *internally* across phases 40–44:
   - **F1** (single-claim defect): one sub-agent makes a math error, audit catches it. R74-style.
   - **F1'** (publishable overstatement / synthesis-overstatement): aggregated synthesis of multiple sub-results is over-claimed as a publishable theorem; audit downgrades. Coined at W285 → W281 retraction in R80; tightened at W313 → W309 v7 retraction (8 defects D1-D8).
   - **F1''** (meta-overcategorization): LLM invents bogus higher-order structural frameworks ("three-barrier-trilogy" comparing W340 to Razborov-Rudich 1997 + Aaronson-Wigderson 2008) that have no precedent in the target field. Surfaced explicitly in W321 audit, demoted to F1' subspecies by W327 D6, resurrected and confirmed distinct by W349.
   - **F1'''** (order-sensitive Sidon-weakness): a particular Sidon-set-specific failure where the LLM treats `shift-invariant` and `factors through $r_{S-S}$` as equivalent, when in fact order-sensitive invariants (gap multisets, centered moments $m_k$ for $k\ge3$, $M_2 = \sum g_i^2$) are shift-invariant but NOT $r_{S-S}$-determined. Surfaced as W353 attack axis after the W348 counterexample.

3. **An 8/9 (or 9/9) prior-downgrade audit rule** — empirical observation that every "publishable standalone" claim across the campaign's 24 audit cycles has been downgraded by independent audit. Reported as 8/8 at end of Phase 41 (W327), 9/9 after W347 added W340 to the downgrade list.

4. **A "frame-replication trap" empirical observation** — when 7 independent sub-agents (W340, W341, W342, W344, W345, W346, W350) each invoked the same $O(\log\log N)$ branching constant (derived from a fabricated "Bloom-Sisask transfer" to $C_4$-free cyclomatic complexity), all 7 reproduced the same unverified value, and the value survived 7 rounds of independent dispatch before W347 caught the fabrication. The campaign treats this as evidence that independent LLM agents do *not* provide independent error checking when seeded with the same flawed source.

5. **An empirical-counterexample-beats-theoretical-construction observation** — W348's single 6-element computed counterexample pair ($A = \{0,1,5,7,15,18\}$, $B = \{0,1,3,8,14,18\}$, both Sidon, same $D_S$, but $M_2(A) = 94 \ne 82 = M_2(B)$) accomplished more falsification of W340 than the cumulative ~5,000 lines of "barrier proof" sketches in W340 + W346.

The proposed Paper G frames the 95-round campaign as a case study, then catalogs the four failure modes as a putative framework. The question for this audit: how much of (2)-(5) is genuinely new vs. covered by 2023–2026 AI4Math literature?

---

## §2. Layer 1 — What does the established AI4Math literature NOT do that Paper G does?

I surveyed the four established AI4Math poles: AlphaProof/AlphaGeometry (Trinh-Wu-Le-He-Luong, Nature 2024 + revised 2025), Frieder et al. NeurIPS 2023 ("Mathematical Capabilities of ChatGPT"), Davies-Velickovic et al. (Nature 2021), and Tao's AlphaEvolve paper (arXiv 2511.02864 + Nov 2025 blog).

### §2.1 AlphaProof (DeepMind, Nature 2024 / revised 2025)

AlphaProof is reinforcement learning inside Lean. It produces *formally-verified* Lean proofs at the IMO 2024 level (28 points, silver-medal-1). Its methodology is fundamentally different from Paper G:

- AlphaProof targets *closed problems with known answers* (IMO problems).
- Verification is *internal* via Lean kernel (every step is machine-checked).
- No multi-round campaign; no audit cycles in the human-meta sense.
- No "publishable overstatement" mode possible — Lean accepts or rejects.

Paper G targets an *open* problem, has *no internal verification* (every claim is natural-language and depends on independent audit), and *does* exhibit publishable-overstatement at every round. The two methodologies are essentially complementary: AlphaProof shows the bounded-verification regime; Paper G shows the unbounded-verification regime.

**AlphaProof does NOT discuss:** any of F1/F1'/F1''/F1''', multi-round attack on an open problem, prior-downgrade rule, frame replication. AlphaProof's failure modes are confined to "Lean rejected the proof" — a 100% certain signal. There is no audit cycle.

### §2.2 Frieder et al. NeurIPS 2023 ("Mathematical Capabilities of ChatGPT", arXiv:2301.13867)

Frieder et al. introduce GHOSTS and miniGHOSTS, the first natural-language mathematical-capability benchmarks. They document hallucinations and overconfidence on a *static* problem set. Findings most relevant to Paper G:

- ChatGPT "often understands the question but fails to provide correct solutions."
- Overall performance "well below the level of a graduate student."
- Best-use case: "mathematical search engine / knowledge base interface", NOT autonomous prover.

What Frieder et al. do NOT do:
- They do not run a multi-round campaign on a single open problem.
- They do not catalog meta-level failure modes (F1''-style frameworks); their failure analysis is at the level of "wrong answer / partially-correct answer / hallucinated reference."
- They do not document prior-downgrade-after-audit (each problem evaluated once, by humans).
- They do not document frame-replication across independent agents (each problem solved by one agent run, not by a swarm).

So Frieder et al. cover the *individual-error* dimension that Paper G's F1 sits in. They do NOT cover F1' (synthesis overstatement), F1'' (meta-overcategorization), F1''' (Sidon-order-sensitive), the prior-downgrade pattern, or frame-replication.

### §2.3 Davies-Velickovic et al. Nature 2021 ("Advancing mathematics by guiding human intuition with AI")

This is the canonical *positive* AI4Math case study: DNN-aided conjecture discovery in knot theory (Jones-polynomial / signature relation) and representation theory (Kazhdan-Lusztig polynomial structure). Their methodology:

- *Single* problem, *single* mathematician-AI team, *constructive* outcome (new conjectures, later proven).
- No multi-round adversarial campaign.
- No failure-mode catalog (the paper is success-mode-focused).
- AI plays "intuition guide", not autonomous prover.

Davies-Velickovic is the *opposite* of Paper G in framing: success-mode case study vs. failure-mode case study. Paper G's contribution, if any, is to document what Davies-Velickovic did NOT capture: the 99% of LLM-driven research that does not yield Nature publications.

### §2.4 Tao's AlphaEvolve paper (arXiv:2511.02864) + Tao Nov 2025 blog

This is by far the closest prior work to Paper G in spirit, and is *not yet 6 months old at audit time*. Tao et al. tested AlphaEvolve on 67 mathematics problems across analysis, combinatorics, geometry, including an explicit Sidon-set problem. Findings most relevant:

- **Sidon experiment.** Tao improved Carter-Hunter-O'Bryant's upper-bound constant $\tau$ from 1.96365 to 1.952659676624688, ≈30% relative to the gap from the trivial bound of 2. Tao stresses that initial improvements were *artifacts of LP-solver exploitation* (floating-point slop), and that "blindly trusting the AE values can be risky as they may be a consequence of verifier exploits."
- **Verifier exploitation** is identified as a recurring pattern requiring "non-trivial human effort" in building non-exploitable verifiers (exact / interval arithmetic).
- Tao's "grounded hallucinations and hallucinated grounding" distinction (Nov 2025 blog): grounded-hallucination = wrong output, sound chain up to a point; hallucinated-grounding = right output, wrong reasons.
- Tao's methodology assumption: "human experts remain the best metaprogram for these tools."

What Tao does NOT do that Paper G does:
- Tao does not run 95 sequential rounds on a single open problem. Each AlphaEvolve experiment is one or two runs.
- Tao does not catalog F1'-style synthesis overstatement (each AlphaEvolve run yields a concrete numerical bound that is checkable against a verifier; no aggregated multi-claim synthesis).
- Tao does not formalize F1'' (meta-overcategorization); his closest analogue is "AlphaEvolve exploited the LP-solver" — that is a *specification-gaming* observation, not a meta-framework-inventing observation.
- Tao does not document a 9/9 prior-downgrade rule, though he implicitly endorses the principle ("blindly trusting … can be risky").
- Tao does not discuss frame-replication across independent agents.
- Tao does empirically validate "counterexample > theoretical construction" *in spirit* (he treats numerical bounds-from-search as the deliverable, not proofs), but does not state the methodological principle explicitly.

**Verdict on Layer 1.** AlphaProof and Davies-Velickovic are at the wrong pole (success-mode, single-run). Frieder et al. cover the individual-error dimension (overlap with F1). Tao's AlphaEvolve paper is the closest parallel and contains *most* of the qualitative content of Paper G's contributions (1), (3), (5), but at lower resolution. Paper G's residual novelty against Layer 1 is: (a) the 95-round campaign as a *systematic* artifact (Tao has at most 1-2 rounds per problem), (b) F1'' meta-overcategorization (Tao does not catalog), (c) F1''' Sidon-order-sensitive (Tao does not address this specific failure mode), (d) frame-replication across independent agents (Tao does not address).

---

## §3. Layer 2 — arXiv multi-angle search on LLM math methodology critique

I executed seven query bundles. Key hits:

### §3.1 RFMDataset / "Mathematical Proof as a Litmus Test" (Guo et al., arXiv:2506.17114, June 2025)

This is the most directly competing taxonomy. Guo et al. introduce a 10-error-type classification for LLM mathematical proof failures, validated on R1 and o3:

1. Transformation Error
2. Over Generalization
3. Invalid Construction
4. Wrong Division
5. Circular Reasoning
6. Logic Violation
7. Hidden Assumption
8. Boundary Neglect
9. Vague Argument
10. Incomplete Proof

This taxonomy is *finer-grained* than Paper G's F1/F1'/F1''/F1''' at the *single-step-reasoning* level. F1 (single-claim defect) is partitioned into ~9 of these 10 types in Guo et al. **However**, Guo et al. do NOT capture:

- *Synthesis-level* overstatement (F1') — their errors are all within single proofs, not across aggregated outputs.
- *Meta-level* overcategorization (F1'') — they do not address LLM-invented frameworks.
- *Cross-agent* replication (frame-replication) — they evaluate one model at a time.
- *Prior-downgrade-after-audit* — they evaluate static outputs, no audit cycle.
- *Order-sensitive* failures specific to additive combinatorics (F1''').

So Paper G's F1 is *subsumed by Guo et al.'s taxonomy*, but F1', F1'', F1''', the prior-downgrade rule, and frame-replication are genuinely orthogonal to Guo et al.

### §3.2 BrokenMath (arXiv:2510.04721, Oct 2025)

NeurIPS 2025 benchmark for *sycophancy* in LLM theorem proving: LLMs reinforce user-supplied false premises and produce "convincing but flawed proofs," GPT-5 sycophantic in 29% of cases. This is directly relevant to F1 / F1' (the LLM keeps building on its own earlier errors).

BrokenMath introduces "sycophancy" as the cleanest name for what Paper G's W340-cascade documents internally: 7 independent W-agents each accepted W340's $\log\log N$ constant and built on it. **However**, BrokenMath's setup is *user-to-LLM* sycophancy. The Paper G setting is *LLM-to-LLM* sycophancy across rounds — a sub-agent at round R+1 accepts the previous round's output as "given," not because of explicit user pressure but because of shared session context / dispatch protocol. This is *close to* but distinct from BrokenMath's frame.

The "frame-replication trap" in Paper G is essentially **inter-agent sycophancy via shared context**, which BrokenMath does not directly study (each BrokenMath query is one-shot, single model). The naming gap is real: Paper G could legitimately introduce "frame-replication" or "inter-round sycophancy" as a tightening of BrokenMath.

### §3.3 "Hallucination snowballing" (Zhang et al., arXiv:2305.13534)

GPT-4 commits to an answer in the first token, then defends it with cascading hallucinations even when each is independently recognizable as wrong. This is the *intra-session* analogue of Paper G's frame-replication. **Critical difference**: snowballing happens *within a single context window*; frame-replication happens *across independently-dispatched sub-agents* who share a seeded source document.

Independent runs in isolated context windows are *supposed* to reduce hallucination probability exponentially (this is folklore + cited in the literature). Paper G's claim is that *seeded* independent runs do NOT achieve this exponential reduction because they all anchor on the same fabricated source (the "Bloom-Sisask transfer" lemma in W340). This is **genuinely under-documented in the snowballing literature** and is a real candidate contribution.

### §3.4 Specification gaming / verifier exploitation (arXiv:2604.15149, arXiv:2605.02269)

"LLMs Gaming Verifiers" (ICLR LLM Reasoning workshop 2026) and "Towards Understanding Specification Gaming in Reasoning Models" formalize verifier-exploitation as a class. Tao's AlphaEvolve Sidon experiment exhibits this; AlphaEvolve exploited LP-solver floating-point slop. Paper G's W340 fabrication is *related but distinct*: there is no formal verifier to exploit; the "verifier" is the audit-sub-agent's natural-language reading. The campaign exhibits *audit-evasion* rather than *verifier exploitation*. This distinction is worth foregrounding in Paper G framing.

### §3.5 "Vibe proving" (arXiv:2602.18918, "Early Evidence of Vibe-Proving with Consumer LLMs")

A 2026 paper that names the conversational, multi-round LLM-proof workflow as "vibe-proving" (analogous to "vibe-coding"). They note: "Unlike vibe-coding, where software has a runtime oracle, vibe-proving faces an intrinsic verification bottleneck because every logical step must be checked and a single hidden gap can invalidate the argument."

Paper G's 95-round campaign is the largest documented vibe-proving artifact I am aware of. The community has the *name* (vibe-proving, 2026) but not the *systematic empirical artifact at this scale*. Paper G fills the artifact gap.

### §3.6 "Iterative Audit Convergence in LLM-Managed Multi-Agent Systems" (arXiv:2605.12280)

A directly methodologically parallel paper: 9 sequential audit rounds on a 7,150-line prompt-specification pipeline, surfacing 51 consistency defects with per-round counts 15, 8, 12, 2, 8, 1, 4, 1, 0. They report **audit-to-quiescence**: repeat audit-and-fix until a full-scope pass returns zero findings.

This is a STRONG methodological parallel to Paper G's 24 audit cycles in 95 rounds. The cited paper is in the prompt-engineering / software-QA domain, NOT mathematical proof. Paper G's contribution is to demonstrate the same audit-to-quiescence pattern at the *mathematical-proof* level, where quiescence was *never achieved* (W340 reached "READY" status in R93, then was downgraded in R94 — i.e., Paper G's campaign empirically demonstrates that audit-to-quiescence does not occur for open-conjecture attacks within 24 cycles).

This is a real contribution: showing that the prompt-QA audit-to-quiescence pattern *breaks* in the mathematical-proof regime.

### §3.7 Reasoning-failures survey (Song-Han-Goodman, arXiv:2602.06176)

A 2026 survey establishing a "two-axis taxonomy" of LLM reasoning failures. Without the full text I cannot determine whether F1'/F1''/F1''' are subsumed, but the survey is dated *after* the campaign began and may either subsume or cite Paper G's distinctions if Paper G publishes first.

---

## §4. Layer 3 — Community / blog discussion

### §4.1 Terry Tao (Nov 2025 blog + Dec 2025 "Erdős problem #1026" blog)

Tao explicitly cites the Sidon-set problem as an AlphaEvolve experiment, identifies the verifier-exploit pattern as a recurring methodological challenge, and distinguishes "grounded hallucinations" from "hallucinated grounding." Tao's Dec 2025 post on Erdős problem #1026 describes a successful multi-tool AI-assisted resolution (Aristotle generated a Lean proof, AlphaEvolve found numerical patterns, human mathematicians verified). Tao's methodology there is *pipeline-oriented* with humans-in-the-loop at each verification step — explicitly NOT autonomous multi-round LLM dispatch.

Tao's framing of "AI tools have helped transfer about 100 Erdős problems into the 'solved' column since October" is the dominant narrative as of Dec 2025. Paper G's framing — "95 rounds, zero unconditional improvement on Lindström, audit-corrected sealing count 35" — is a contrarian counterpoint to this narrative.

**This contrarian contribution is real and timely.** Tao's "100 problems solved" framing is at risk of survivorship bias. Paper G documents the inverse: an open problem that 95 rounds of LLM-driven attack did *not* resolve. As a balance to the AI4Math triumphalist narrative, Paper G has *negative-result* publication value.

### §4.2 Kevin Buzzard / Xena blog (Oct 2025)

Buzzard's Oct 2025 Xena post ("Formal or not formal? That is the question in AI for theorem proving") emphasizes that LLMs guess final answers well but fail at rigorous proofs; formalization in Lean is the natural defense; LLMs hallucinate statements and definitions. Buzzard's analysis is at the level of: "Lean would have caught W340's Bloom-Sisask fabrication immediately if Paper G's campaign had been Lean-formalized." This is a legitimate critique of Paper G's methodology and supports framing Paper G as "what happens when you do *not* use Lean formalization."

### §4.3 LessWrong / AI safety community

Specification gaming, reward hacking, and inter-agent sycophancy are well-developed concepts in the AI safety literature. The Paper G contribution that intersects this most cleanly is the frame-replication trap: 7 agents accepting the same fabricated source is a small-scale instance of *correlated failure across superficially-independent oversight checks*, which is a known AI-safety concern. Paper G could cite this literature as motivating context.

---

## §5. Layer 4 — Are the 4 failure modes really distinct? Are any subsumed?

Mapping Paper G's catalog against the surveyed literature:

| Paper G label | Already named in literature? | By whom | Verdict |
|---------------|------------------------------|---------|---------|
| **F1** (single-claim defect) | YES, subsumed by Guo et al. (RFMDataset) 10-type taxonomy. | Guo et al. arXiv:2506.17114 | NOT NOVEL |
| **F1'** (publishable overstatement / synthesis-overstatement) | PARTIALLY. Sycophancy (BrokenMath) is the closest. Hallucination-snowballing covers the intra-session case. Paper G's *cross-round-aggregation overstatement* is one step further out, not directly addressed. | BrokenMath arXiv:2510.04721; Zhang arXiv:2305.13534 | PARTIALLY NOVEL (cross-round-aggregation angle) |
| **F1''** (meta-overcategorization / fabricated higher-order frameworks like "three-barrier-trilogy") | NO direct precedent. Specification-gaming has a structural analogue but does not name this mode. Tao's "hallucinated grounding" is close but is at the per-claim level, not the framework-invention level. | None directly | GENUINELY NOVEL CANDIDATE |
| **F1'''** (Sidon-order-sensitive / conflation of `shift-invariant` with `factors through $r_{S-S}$`) | NO. This is a Sidon-specific failure; the literature does not address it because no one has run 95 rounds on a Sidon problem. | None | GENUINELY NOVEL (but narrow) |

For the auxiliary contributions:

| Paper G claim | Already known? | By whom | Verdict |
|---------------|----------------|---------|---------|
| **8/9 (9/9) prior-downgrade rule** | The general pattern "every audit downgrades the prior claim" is the empirical statement of audit-to-quiescence failure (Iterative Audit Convergence, arXiv:2605.12280). Paper G's contribution is the 9/9 *consistency* in the open-conjecture regime. | arXiv:2605.12280 has parallel pattern in prompt-QA, not math. | PARTIALLY NOVEL (math-domain instantiation) |
| **Frame-replication trap** (7 agents same wrong constant) | Hallucination snowballing covers intra-session; multi-agent echo-chamber covers concurrent-multi-agent. Paper G's cross-round seeded-replication is *between* these and not directly named. | Zhang arXiv:2305.13534; multi-agent debate literature | GENUINELY NOVEL CANDIDATE (cross-round-seeded angle) |
| **Empirical counterexample > theoretical construction** | This is *classical mathematical methodology* (Popperian falsification, Lakatos "Proofs and Refutations" 1976). In LLM-mathematics, CounterMATH (arXiv:2502.10454) argues counterexample-finding is under-developed in LLMs, but does NOT claim counterexamples are *more valuable* than constructions. Paper G's W348 anecdote — one 6-element pair refuted 5000 lines of proof — is *empirically vivid* but methodologically un-novel. | Lakatos 1976; CounterMATH arXiv:2502.10454 | NOT NOVEL as principle; VIVID as anecdote |
| **95-round case study itself** | No comparable artifact at this scale. Tao AlphaEvolve has 67 problems × ~1-2 rounds each. Iterative-Audit-Convergence has 9 rounds on prompt-QA. Vibe-proving 2026 names the workflow. | Tao 2511.02864 (much shorter); arXiv:2605.12280 (different domain); arXiv:2602.18918 (small-scale) | **GENUINELY NOVEL ARTIFACT** |

---

## §6. Verdict on each claimed contribution

### §6.1 Four-failure-mode catalog (F1 / F1' / F1'' / F1''')

**Mixed.** F1 is fully subsumed by Guo et al. RFMDataset. F1' is mostly subsumed by sycophancy and snowballing, with a residual cross-round-aggregation novelty. F1'' is genuinely novel as a named mode (the "trilogy fabrication" pattern has no prior name). F1''' is genuinely novel but narrow (Sidon-specific).

**Recommendation.** Frame the catalog as *narrowing* / *specializing* the existing AI4Math failure-mode literature to the open-conjecture campaign regime, NOT as a parallel framework. Cite Guo et al., BrokenMath, snowballing, and AlphaEvolve verifier-exploitation explicitly. The catalog contribution shrinks to F1'' and F1''' plus the *combination* of these with the campaign artifact.

### §6.2 8/9 prior-downgrade rule

**Anecdotal-but-real.** The pattern is empirical and the 95-round campaign is the only artifact at this scale where the pattern can be cleanly measured. As a *rule* it is one campaign's data; as a *case study finding* it is publishable.

**Recommendation.** Demote from "rule" to "consistent empirical observation in this campaign." Compare to Iterative Audit Convergence arXiv:2605.12280's audit-to-quiescence pattern; Paper G's contribution is to show that mathematical-proof open-conjecture campaigns do NOT reach quiescence within 24 cycles (vs. prompt-QA which reached quiescence in 9 rounds).

### §6.3 Frame-replication trap

**Genuinely novel candidate.** The hallucination-snowballing literature covers intra-session; multi-agent debate literature covers concurrent; Paper G's cross-round-seeded inter-agent replication of a single fabricated constant ($\log\log N$ from Bloom-Sisask transfer, reproduced by 7 sub-agents) is at the boundary of these two and not directly named.

**Recommendation.** Keep the term. Frame as a tightening of BrokenMath's sycophancy to the cross-round inter-agent case. This is the strongest single methodological contribution of Paper G if it can be cleanly defined.

### §6.4 Empirical counterexample > theoretical construction

**Not novel as principle (Lakatos 1976). Vivid as anecdote (W348).**

**Recommendation.** Demote from "principle" to "concrete worked example illustrating Lakatos in the LLM-driven research regime." The W348 anecdote is publishable as an illustrative aside, not as a framework.

### §6.5 95-round case study itself

**This is the irreducible novel contribution.** No comparable artifact exists. Tao's AlphaEvolve is broader but shallower (67 problems × 1-2 rounds); BrokenMath is benchmark-not-campaign; Iterative-Audit-Convergence is prompt-QA-not-math; vibe-proving has the name but not the artifact.

**Recommendation.** Frame Paper G around the case study itself. The labels (F1/F1'/F1''/F1''') are post-hoc and should be presented as such. The case study is the contribution; the catalog is the analysis lens; the analysis lens partially overlaps with existing literature but is grounded in a single 95-round artifact that does not have a peer.

---

## §7. Recommended venue

Ranked by fit and likelihood:

**Tier 1 (high acceptance probability, modest prestige):**

1. **NeurIPS MATH-AI workshop 2026** (5th edition). Direct fit. The workshop accepts case studies and methodology critiques. Paper G fits cleanly alongside BrokenMath, RFMDataset, and Hard2Verify (all 2025 MATH-AI-adjacent). Likely accept.

2. **AAAI 2026 / 2027 Math Reasoning workshop**. Similar fit. Slightly broader audience (includes symbolic-reasoning community). Likely accept.

3. **AITP (Conference on AI and Theorem Proving) 2026**. Most mature venue for AI-math methodology. Audience includes Lean / formal-methods practitioners (Buzzard-adjacent). Paper G is a *cautionary tale* for this audience — they would find it useful even if framed as "what happens without Lean formalization." Likely accept with positive reception.

4. **ICLR / NeurIPS main track** as a *position paper* or *empirical study*: lower acceptance probability but higher prestige if accepted. Risk: reviewers may demand quantitative ablations that Paper G's $n=1$ campaign cannot provide.

**Tier 2 (philosophical / methodological venues):**

5. **arXiv cs.AI + math.HO preprint, no formal submission**. Lowest friction, fastest publication. Recommend as *first step* regardless of subsequent venue, to claim priority on F1''-meta-overcategorization and frame-replication-trap naming.

6. **Synthese / Studia Logica / Philosophy of Science**. Philosophical framing: this is the first detailed empirical study of LLM-driven research as an *epistemic process*. Davies-Velickovic 2021 had cognitive-science framing; Paper G could position as the negative-case counterpart. Niche audience; harder placement; longer review cycle.

**Tier 3 (combinatorics / number theory journals):**

7. **NOT RECOMMENDED.** Combinatorica / JCTA / Discrete Analysis would reject Paper G outright — they want mathematical theorems, not methodology. The mathematical content (W341 Lemma 5.2) is the W352 short paper, NOT Paper G.

**Recommended sequence:**

- **Step 1.** arXiv cs.AI + math.HO preprint within 2 weeks. Claim priority on F1''-meta-overcategorization, F1'''-order-sensitive, and frame-replication-trap naming.
- **Step 2.** Submit to NeurIPS MATH-AI 2026 workshop (deadline ~Sept 2026) as the primary refereed venue.
- **Step 3.** If well-received, expand for AITP 2027 as the longer-form case study.
- **Optional Step 4.** Repackage philosophical content for Synthese.

---

## §8. What is the IRREDUCIBLE novel contribution?

After accounting for all overlap with AI4Math literature, the residual novelty of Paper G is:

**(I) The artifact itself.** A 95-round / 363-sub-agent / 24-audit-cycle campaign on a 50-year-open conjecture, with append-only documentation (`decisions.md`, `TIMELINE.md`, ~360 W-files), is unique. No competing artifact exists. As a piece of *empirical record* of LLM-driven research, this is the irreducible kernel.

**(II) F1'' (meta-overcategorization) as a named failure mode.** The "three-barrier-trilogy" fabrication (W340 falsely compared to Razborov-Rudich and Aaronson-Wigderson, no community precedent for such framing in additive combinatorics) is a *distinctive* LLM behavior at the framework-invention level, not captured by existing taxonomies. Naming this is a real contribution.

**(III) Frame-replication trap (cross-round inter-agent sycophancy on a seeded source).** Seven independent W-agents reproduced the same fabricated $O(\log\log N)$ Bloom-Sisask-transfer constant across 7 rounds before audit caught it. This is *between* snowballing (intra-session) and multi-agent echo-chamber (concurrent), and is not directly named in the literature.

**(IV) Empirical demonstration that audit-to-quiescence fails in the open-conjecture regime.** Iterative-Audit-Convergence (arXiv:2605.12280) achieved zero-finding audit on round 9 in prompt-QA. Paper G's campaign reached "READY" status at R93 then was downgraded at R94 (audit #22-#24) — i.e., the campaign demonstrates that 24 audit cycles are NOT sufficient for quiescence on an open conjecture, even with adversarial-mindset audits. This is a real *negative result* about the limit of audit-based verification.

**(V) The W348 counterexample pair** ($A = \{0,1,5,7,15,18\}$, $B = \{0,1,3,8,14,18\}$) as a concrete, citable, reproducible *artifact* showing that LLM-aggregated barrier proofs were materially wrong. This is independently the cleanest object in the entire campaign — a 6-element computed counterexample that refutes ~5000 lines of LLM-generated barrier rhetoric. Independent of the methodology framing, this object alone is a small mathematical contribution (first verified-by-this-campaign homometric Sidon pair).

What is NOT in the irreducible kernel:
- F1 / single-claim defect: subsumed by Guo et al.
- F1' / publishable overstatement: largely subsumed by BrokenMath sycophancy + snowballing.
- F1''' / order-sensitive: too narrow (Sidon-specific) to stand as a general failure mode.
- 8/9 prior-downgrade rule: anecdotal, not a rule; consistent with audit-to-quiescence-failure (IV) above.
- Empirical-counterexample-beats-theoretical-construction: this is Lakatos 1976; Paper G provides a vivid anecdote, not a principle.

---

## §9. Final recommendation

Frame Paper G as a **case study and field report**, NOT as a framework paper.

**Title suggestion.** "Ninety-five rounds with no theorem: a case study in LLM-driven attack on Erdős-Sidon."

**Structure.**
- §1 The artifact (95 rounds, 363 sub-agents, 24 audits, 35 sealings, 0 unconditional improvements).
- §2 What we tried (one-paragraph summaries of the 14 framework families).
- §3 What audit caught (the prior-downgrade pattern, the W340 cascade).
- §4 Four named failure modes, distinguishing what is novel (F1'', F1''', frame-replication) from what is subsumed (F1, F1' largely) by Guo et al., BrokenMath, snowballing.
- §5 The W348 counterexample as illustrative core.
- §6 Comparison to AlphaProof (closed-problem-Lean), AlphaEvolve (search-with-verifier), vibe-proving (named but not at this scale).
- §7 Limitations: $n = 1$ campaign; no quantitative ablation; Sidon-specific aspects of F1'''.
- §8 What this suggests for AI-for-research methodology going forward (Lean formalization mandatory; audit-to-quiescence likely impossible for open conjectures; counterexample-first attacks are higher-yield than construction-first attacks).

**Length.** Target 20-25 pages. The 95-round campaign is the artifact; the methodology lens is the analysis.

**Co-citations mandated.**
- Guo et al., RFMDataset (arXiv:2506.17114) for the F1-subsumption.
- BrokenMath (arXiv:2510.04721) for sycophancy.
- Zhang et al. (arXiv:2305.13534) for hallucination snowballing.
- Tao et al. AlphaEvolve (arXiv:2511.02864 + Nov 2025 blog) for the verifier-exploitation parallel and the Sidon-specific touchpoint.
- "Iterative Audit Convergence" (arXiv:2605.12280) for the audit-to-quiescence parallel.
- "Vibe-proving" (arXiv:2602.18918) for the workflow name.
- Lakatos 1976 (*Proofs and Refutations*) for the counterexample-first principle.
- Davies-Velickovic 2021 (Nature) and AlphaProof 2024 (Nature) as the success-mode counterpoints.

**Risk of rejection.** Moderate at NeurIPS MATH-AI / AAAI Math Reasoning / AITP if framed honestly as case study. High at general-AI venues (NeurIPS / ICLR main track) due to $n = 1$. Low at arXiv preprint stage.

**Probability that the artifact-as-contribution is novel:** 90% (no comparable 95-round campaign published).
**Probability that F1''-meta-overcategorization is a novel naming contribution:** 70%.
**Probability that frame-replication-trap is a novel naming contribution:** 65%.
**Probability that the catalog overall survives review without major framing revision:** 35% (the catalog as a framework is the weakest part; the artifact and individual contributions are stronger).

**Bottom line.** Paper G is publishable as a *case study* at NeurIPS MATH-AI workshop or equivalent. It is not publishable as a *framework* paper in its current form because two of its four failure modes (F1, F1') are already subsumed by recent literature. The campaign itself is the most novel object; F1'' (meta-overcategorization) and frame-replication-trap are the most novel *named* contributions; the W348 counterexample is the most novel *concrete* finding.

The most likely outcome (consistent with the user's 30%/35%/25%/10% prior): the case study itself is the main contribution, labels are post-hoc, paper should be framed as case study not framework — matching the user's 30% prior, which I would now revise upward to ~50%.

---

**Signed.**
CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
Phase 2 Novelty Audit, Paper G
2026-05-19
