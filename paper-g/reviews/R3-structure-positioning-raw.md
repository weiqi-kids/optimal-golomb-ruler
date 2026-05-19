# R3 — Structure, Positioning, Split (Paper G)

**Reviewer**: Phase 4 R3 (structure / positioning / venue fit)
**Paper**: `/root/proof/paper-g/paper.tex` (493 lines, ~6,218 words, 15 pp.)
**Date**: 2026-05-19
**Brief**: workshop AI4Math case study — F1'' / F1''' / audit-to-quiescence
/ contrarian-vs-Tao framing on a 95-round Erdős–Sidon campaign

---

## 0. Scope of this review

R3 does not re-litigate mathematical correctness of the $(A,B)$
counterexample (that is R1/R2 territory). R3 evaluates:

- Section architecture (does the paper have one center of gravity, or
  several?).
- Honesty of the Tao-AlphaEvolve contrarian framing.
- Scope creep risk (does the paper bite off too much for a workshop?).
- Venue fit and acceptance probability.
- Likely top-3 reviewer objections at NeurIPS MATH-AI 2026.
- Limitations-section honesty.
- Tone (over-confidence about "general LLM-math methodology").

---

## 1. Main contribution focus — is F1'' + F1''' really *the* claim?

### 1.1 What the abstract and intro promise

Abstract sentence-level inventory:
- Sentence 1: scale + scope statement (95 rounds, 363 sub-agents, 0
  unconditional improvements).
- Sentence 3+: "We isolate and name two failure modes": F1'' and F1'''.
- Sentence 6: $(A,B)$ counterexample as a vivid anchor.
- Sentence 7: audit-to-quiescence failure as a *further* observation.
- Sentence 8: contrarian positioning vs Tao.
- Sentence 9: artifact (the 363-sub-agent transcript) as "the
  contribution".

The abstract claims **five things** as contributions:
1. F1'' naming.
2. F1''' naming.
3. The empirical counterexample.
4. Audit-to-quiescence failure observation.
5. The transcript artifact.

Plus the contrarian framing as a sixth angle.

### 1.2 Intro section §1 paragraph A/B/C/D structure

§1 explicitly enumerates **four claim groups**:
- (A) Two failure modes (F1'' + F1''').
- (B) Audit-to-quiescence failure at 24 cycles.
- (C) The $(A,B)$ empirical anchor.
- (D) Contrarian framing vs Tao.

This is honest in that the paper does *announce* its multi-contribution
structure. But it is also a warning sign: a workshop paper that lists
four contribution groups in its intro will draw at least one reviewer
complaint of "pick one." Particularly at NeurIPS MATH-AI where the
expected paper shape is **one named failure mode + benchmark instance**
(BrokenMath, RFMDataset, Hard2Verify, CounterMATH all follow this
shape).

### 1.3 Verdict on "is F1'' + F1''' the contribution"

**Inconsistent.** The abstract says "We isolate and name two failure
modes" as the headline, but the structure of §3–§7 treats (B), (C), (D)
as co-equal contribution chapters rather than as supporting evidence
*for* (A). Specifically:

- §3 (W340 + four failure modes, 1.5 pages) — F1'' + F1''' material.
- §4 ($(A,B)$ counterexample, 1.5 pages) — methodologically interesting
  but does *not* directly support F1'' or F1'''; it supports a *separate*
  observation about tradition-bounded counterexample search.
- §5 (audit-to-quiescence failure, 1 page) — a separate conjecture.
- §6 (contrarian vs Tao, 1 page) — a positioning chapter.

If F1'' + F1''' were truly the headline, §3 should occupy 50%+ of the
paper body. Current allocation gives §3 ~20%.

### 1.4 Diagnosis: this is *three* small papers wrapped as one

Reading the structure end-to-end, the paper appears to be:
- A small case-study paper on F1''/F1''' (§3, the actual headline).
- A small methodology paper on tradition-bounded counterexample search
  (§4, with the Lakatos corollary).
- A small position paper on audit-to-quiescence + contrarian-vs-Tao
  (§5 + §6).

This is borderline scope creep. See §3 below for the split
recommendation.

---

## 2. Positioning vs Tao AlphaEvolve — honest or marketing?

### 2.1 The asymmetry the paper claims

§6.1 ("Different problems, different LLM-tractability") argues:
- Tao's AlphaEvolve target: Carter–Hunter–O'Bryant constant problem
  (numerical optimisation with a verifier).
- Paper G's target: Lindström-gap problem (structural-asymptotic, no
  verifier).

This is *materially correct*. The two problems are genuinely
different, even though both are called "Sidon-set problems". The
constant-improvement target is amenable to evolutionary search; the
asymptotic-gap target is not.

### 2.2 The objection the paper preempts

§6.4 ("complementary, not contradictory") explicitly preempts the
"apples to oranges" objection: "We do not claim Tao's report is
wrong. Within its evidentiary scope it is by all available indicators
correct."

This is **the right move**, and it is well-executed.

### 2.3 What the paper does *not* preempt

The deeper objection that a sharp reviewer will raise:

> "You ran *agent-spawn-and-audit* against a problem AlphaEvolve was
> structurally never going to attack. Of course you got zero. Show me
> AlphaEvolve attacking the Lindström gap and failing — *that* would
> be a contrarian data point. Showing your stack failing where their
> stack would also fail is not contrarian, it's just an absence
> result."

This objection is **not preempted in the current draft**. The paper
needs an explicit paragraph in §6 (or §7) acknowledging:

- Different LLM stack (Claude Opus 4.7 + Code agentic harness vs
  Google's Gemini + evolutionary-search wrapper).
- Different attack pattern (agent-spawn-and-audit produces natural-
  language barrier sketches; AlphaEvolve produces candidate
  constructions for a fitness function).
- Different evaluation criteria (proof-style auditability vs numerical
  fitness improvement).
- The campaign was a stress test on agent-spawn-and-audit, not on
  "LLM-driven math in general."

Without this, the contrarian framing reads as **mildly marketing**: an
$n=1$ negative result on a problem the comparison system was never
going to attack does not refute the comparison system's reported
successes.

### 2.4 Verdict on Tao positioning

**Conditionally honest.** §6.1 + §6.4 do important preemptive work,
but the implicit "AlphaEvolve vs our campaign" framing in the title and
abstract is **misleading without an explicit "different stack,
different attack mode" caveat**. Recommend adding a §6.5 or §7.5
("What our comparison to AlphaEvolve does and does not say") of one
paragraph.

### 2.5 Title problem

The title says "Adversarial Audit on an LLM-Driven Attack on
Erdős–Sidon: A 95-Round Case Study, Frame-Replication Traps, and
Audit-to-Quiescence Failure". This packs *three contributions* into
the title and **does not signal F1''**. A workshop reviewer scanning
titles will see "case study + frame-replication + quiescence" and
expect a methodology omnibus, not a focused F1''/F1''' paper.

Recommend retitling to put F1''' first (it is the most clearly novel
of the four). Candidate: "The Frame-Replication Trap in Multi-Agent
LLM Mathematics: A 95-Round Erdős–Sidon Case Study."

---

## 3. Scope creep check

### 3.1 The four contribution groups

| Block | Section | Pages | Defensible standalone? |
|-------|---------|-------|------------------------|
| (A) F1'' + F1''' | §3 | ~1.5 | Yes — clearly the most novel material |
| (B) Audit-to-quiescence | §5 | ~1 | Marginal — has a conjecture but no decisive evidence |
| (C) $(A,B)$ + tradition-bounded search | §4 | ~1.5 | Yes — the Lakatos corollary is a clean named observation |
| (D) Contrarian vs Tao | §6 | ~1 | No — pure positioning, would not stand alone |

### 3.2 What should be cut for a focused workshop paper

For NeurIPS MATH-AI in particular (which prefers focus over breadth):

- **(B) is the most cuttable**. The audit-to-quiescence conjecture is
  honestly framed as a conjecture, but it adds a third meta-claim on
  top of F1''/F1''' that the workshop reviewer is unlikely to fully
  evaluate in ~30 minutes of review time. It also dilutes the F1''
  signal because it overlaps with F1'' (the §5.3 observation
  explicitly cites F1'' and F1''' as drivers of audit-to-quiescence
  failure). **Recommend deferring §5 to a follow-up note**, or
  demoting it to a 2-paragraph subsection inside §3.
- **(D) is the most defensible** to keep at current length because it
  is the *reason* the paper exists as a publishable artifact (the
  contrarian framing is the marketing hook). But it could be
  compressed from ~1 page to ~0.5 page without losing essential
  content.
- **(C) should be kept**. The $(A,B)$ example is the paper's most
  concrete artifact and the only piece a hostile reviewer cannot
  challenge as "vague case-study claim." It is also load-bearing for
  the F1''' narrative (it is *the* refutation that broke W340).

### 3.3 Recommended structural revision

If forced to cut to a tight 8–10 page workshop paper:

- Keep: §1 intro (slightly tightened), §2 setup, §3 F1''/F1'''
  (slightly expanded with worked seven-agent example), §4
  counterexample, §6 contrarian framing (compressed), §7
  discussion/limitations, §8 conclusion, §9 artifact.
- Cut/defer: §5 audit-to-quiescence as a standalone section. Roll its
  one or two strongest observations (declared-count vs audit-verified
  divergence; W340 ready→retracted within one cycle) into §3 as
  *evidence* for the F1'' detection difficulty.

This brings the paper from a 4-contribution omnibus to a focused F1''/
F1''' paper with a contrarian framing.

### 3.4 Verdict on scope

**Mild scope creep.** The paper is technically within workshop page
budget (15 pages, 6218 words) but it is contribution-creep, not page-
creep. A reviewer with 30 minutes per paper will not fully process
four contribution groups; one or two will get short-changed in
review. Recommend deferring §5.

---

## 4. Workshop venue prediction

### 4.1 NeurIPS MATH-AI 2026

**Fit: Strong.**

The reference set of MATH-AI workshop papers is BrokenMath,
RFMDataset, ProofOrBluff, Hard2Verify, CounterMATH — all of which the
paper cites. The paper sits in this lineage as a *qualitative-case-
study* complement to those papers' quantitative-benchmark contributions.

Strengths for MATH-AI:
- Clear AI4Math framing.
- Cites the right reference set (RFMDataset, BrokenMath, snowballing).
- Names two new failure modes — exactly the shape MATH-AI rewards.
- Empirical anchor ($(A,B)$ pair) is concrete and verifiable.

Weaknesses for MATH-AI:
- $n=1$ scale (the workshop has begun to prefer benchmarks at $n\ge
  100$ problems; see CounterMATH).
- No quantitative ablation. The paper acknowledges this in §7
  "Limitations" but cannot fix it.
- F1'' and F1''' are *post-hoc named* (paper acknowledges this
  implicitly but not explicitly — see §6 limitations below).

**Acceptance probability**: 35–45%. The submission would compete
against 200+ submissions for ~30 accepted slots. Position is
favourable as a case-study complement, but the lack of quantitative
ablation will weigh against it. Decision likely hinges on whether the
program chairs *want* a vivid case-study to balance the benchmark-
heavy program; in some years yes, in others no.

### 4.2 AITP 2027

**Fit: Moderate.**

AITP audience overlaps with Buzzard/Lean/mathlib community. Strengths:

- The paper's §7.4 ("Relation to vibe-proving") and the Buzzard
  citation are exactly the right register for AITP.
- The implicit "this would have been caught in Lean" counterfactual
  resonates with AITP's formal-verification-is-the-answer ethos.

Weaknesses:
- AITP papers tend to be technical Lean/Coq contributions or
  ATP-system papers. A case-study without any formalisation will be
  out of register.
- The contrarian-vs-Tao framing has no natural home at AITP.

**Acceptance probability**: 25–35%. Better fit at MATH-AI.

### 4.3 AAAI 2027 Math Reasoning workshop

**Fit: Weak.**

AAAI Math Reasoning is broader (symbolic + neural + LLM); the
audience is closer to general AI than to AI4Math specifically.

Strengths:
- The "failure modes in multi-agent LLM mathematics" framing is
  digestible to a general AI audience.
- The contrarian-vs-Tao framing has more bite at a venue without
  Tao's collaborators in the room.

Weaknesses:
- The Sidon-conjecture detail is opaque to a non-additive-
  combinatorics audience.
- Workshop programs at AAAI tend to demand methodology + benchmark
  combinations, not pure case studies.

**Acceptance probability**: 30–40%.

### 4.4 Recommended venue ordering

1. **NeurIPS MATH-AI 2026** (primary) — best fit.
2. **AAAI 2027 Math Reasoning** (backup if MATH-AI rejects).
3. **AITP 2027** (tertiary; only if the paper is reframed toward
   formal-verification counterfactual).

This matches the meta.md priority ordering. **R3 endorses meta.md's
venue plan.**

---

## 5. Top-3 likely reviewer objections at NeurIPS MATH-AI

### Objection #1: "$n=1$ — how do we know F1'' and F1''' are real and not artefacts of this single campaign?"

This is the **near-certain** top objection. The paper cannot fully
defuse it (it is structurally $n=1$), but it should attempt three
moves:

- Move 1: Acknowledge $n=1$ honestly. **Already done** in §7
  Limitations item 1.
- Move 2: Provide *intra-campaign* replication evidence. The current
  draft argues F1''' from a *single instance* (the seven-sub-agent
  $O(\log\log N)$ convergence in W340 lineage). If the campaign
  produced any *other* frame-replication instance (e.g., a different
  load-bearing lemma replicated across a different sub-agent cluster),
  that should be cited as a second instance to support F1''' as a
  pattern rather than a one-off. **Currently not present**;
  recommend the user check the artifact for a second instance.
- Move 3: Position the case study as an invitation to other campaigns
  to look for the named failure modes. **§7.5/§9 should explicitly
  invite cross-replication** rather than implicitly hope for it.

**Preemption status: partial.** Move 1 is done; Moves 2 and 3 need
work.

### Objection #2: "F1'' and F1''' are *post-hoc named*. How do we know you didn't curve-fit the labels to your data?"

This is the **probable second objection**. The paper does not
acknowledge this directly. The current draft (§7.2 "Operator effects")
acknowledges that the audit cycles reflect one operator's choices, but
does not acknowledge that the failure-mode labels themselves are
post-hoc derived from the campaign's failure trace.

A sharp reviewer will note:
- F1, F1', F1'', F1''' are *named in this paper* — there is no prior
  campaign that used this labelling scheme to predict failure modes
  that then occurred.
- The taxonomy is therefore observational, not predictive.
- The Guo et al. RFMDataset taxonomy (10 single-step failure types)
  was constructed from a corpus; the F1''/F1''' labels are constructed
  from a single campaign log.

The paper should add a §7 limitations entry: "The F1'' and F1'''
labels are post-hoc inductions from this campaign's failure trace.
Whether they predict failure modes in *other* campaigns is an open
empirical question for follow-on work."

**Preemption status: missing.** Recommend addition.

### Objection #3: "Why should we believe the 363-sub-agent transcript is reproducible / inspectable?"

This is the **likely third objection**. Workshop reviewers
increasingly demand artifact availability. The paper §8 "Artifact"
section is currently *one paragraph* and defers release plan and
licensing to "a companion artifact submission." This is too thin.

A sharp reviewer will ask:
- Is the transcript actually being released, or is this a deferred
  promise?
- What format? Raw JSON of agent invocations? Curated markdown?
- Can a third party verify the seven-sub-agent O(log log N)
  convergence claim from the released transcript?
- What is the size of the artifact (lines / tokens / agents)?

The paper needs a §8 that commits to:
- Specific release format (e.g., "we release a public GitHub
  repository containing one markdown file per round, organised under
  `rounds/Rxx.md`").
- Specific release timeline ("upon arXiv posting" or "upon workshop
  acceptance").
- Licensing (CC-BY-4.0, per meta.md).
- Reproducibility caveat: "Re-running the campaign on a different LLM
  stack would not reproduce the *specific* sub-agent outputs but could
  test whether F1'' and F1''' recur."

**Preemption status: weak.** §7.4 ("$n=1$" and "operator effects"
and "the 363-sub-agent transcript is large") addresses reproducibility
indirectly but the §8 commitment is too thin.

### Other objections (less likely but possible)

- "The W340 'third structural barrier' framing is a strawman — no
  serious mathematician would have taken that claim seriously, so
  catching it is not impressive." (Response: the paper acknowledges
  this is exactly the point — that LLMs *do* produce such framings
  and that single-perspective audit *does* miss them.)
- "Bloom–Sisask is about $C_4$-free and three-term-progression-free
  density bounds — the asserted transfer to Sidon turnpikes was
  obviously wrong, why did 7 agents miss it?" (Response: this *is*
  the F1''' phenomenon, and exhibiting it as obviously wrong post-hoc
  is consistent with the paper's claim that it was non-obvious in
  context.)

---

## 6. Limitations section — honest acknowledgement check

The paper §7.2 "Limitations" lists four items:
1. $n=1$ scale.
2. Operator effects (single user / meta-controller).
3. Model-version effects (single LLM stack).
4. Reproducibility (large transcript; inspection-mode rather than
   re-run-mode).

### 6.1 What is acknowledged

- $n=1$: **yes**, explicitly.
- Single problem / single LLM stack: **yes**, explicit.
- Reproducibility: **partial** — inspection-mode reproducibility is
  honestly framed, but the artifact release plan is too thin (see §5
  Objection #3 above).
- 363-sub-agent transcript availability: **partial** — §7.2 says
  "inspection in the sense of reading the transcript and verifying
  the trace of any particular claim is practical and is the form we
  provide", but §8 does not commit to a release channel or format.

### 6.2 What is NOT acknowledged

- **F1''/F1''' labels are post-hoc**. The paper does not explicitly
  acknowledge that the taxonomy was derived from the campaign trace
  rather than predicted before the campaign began. This is the most
  important missing limitation; see §5 Objection #2.
- **Selection effects in the failure-mode catalogue itself**. The
  campaign catalogued failure modes the author noticed. There may be
  other failure modes in the same campaign that were not noticed and
  hence not catalogued. The paper does not name this.
- **Adversarial-audit-protocol design choices**. The triple-audit
  pattern (correctness / scope / publishability) was the *one*
  protocol that broke W340. The paper does not acknowledge that a
  different audit-perspective triple might have surfaced *different*
  failure modes and obscured F1''.
- **The "ground-truth-free" framing in §5.3 contains an unstated
  assumption** that ground truth is binary (exists / doesn't exist).
  In practice the additive-combinatorics community has shared norms
  about what counts as a defensible argument — this is a soft form
  of ground truth that the paper's "no oracle" framing elides. This
  is a candidate item for the §5 limitations rather than §7 but it
  should be acknowledged somewhere.

### 6.3 Verdict on limitations

**Adequate but incomplete.** Recommend adding two items:

- Item 5: "The F1''/F1''' labels are post-hoc inductions from the
  campaign trace. Their predictive validity for other LLM-driven
  campaigns is an open empirical question."
- Item 6: "Failure modes are catalogued by author observation rather
  than by an exhaustive analysis of the 363-sub-agent transcript. The
  catalogue is therefore lower-bound, not exhaustive."

---

## 7. Tone — over-confident claims about "general LLM-math methodology"?

Scanning the paper for tone issues:

### 7.1 Where the tone is **good**

- §1 paragraph (D): "We do not draw a general conclusion from $n=1$."
  Explicit hedging.
- §5.3: "We do not claim audit-to-quiescence failure is universal in
  LLM-driven open-conjecture campaigns." Explicit hedging.
- §7.0: "We do not extract a methodology from $n=1$." Explicit
  hedging.
- §7.2 Limitations: well-structured, honest.
- §7.3 "What the campaign was not": explicit list of negatives.

The paper is **unusually well-hedged** for an AI4Math contribution.
The author clearly understands the criticism and pre-empts it
throughout.

### 7.2 Where the tone is **marginally over-confident**

- Abstract: "We isolate and name two failure modes that we believe
  are not directly captured in the existing AI4Math literature."
  The "believe are not directly captured" is honest, but "isolate and
  name" is slightly stronger than the evidence warrants. Recommend
  softening to "we propose two failure-mode labels."
- §3.3 (F1''): "The empirical observation we draw from the campaign
  is that LLMs at the Claude Opus 4.7 scale produce F1'' readily and
  at low cost." This is a *general* claim about a model family from
  $n=1$ campaign data. Recommend hedging: "In this campaign, LLMs at
  the Claude Opus 4.7 scale produced F1'' readily; whether this
  generalises is open."
- §3.4 (F1''') ending: "The campaign provides a vivid worked example:
  seven agents, one fabricated lemma, twelve rounds of false
  confidence." This sentence is fine but it sits at the boundary of
  "vivid case study" and "general claim about multi-agent dispatch."
  Could be left as-is.
- §5.3 Conjecture statement: "iterative audit cycles will fail to
  reach quiescence within any practical horizon" — phrased as a
  conjecture, but the universal quantifier ("any practical horizon")
  is strong. Recommend softening to "may fail to reach quiescence
  within practical horizons."
- §7.1 "Operational suggestions": four bulleted suggestions are
  reasonable, but they read as more confident than the $n=1$
  evidence warrants. Recommend prefacing the list with: "Tentative
  operational suggestions, drawn from a single campaign and offered
  for follow-up testing rather than as established practice."

### 7.3 Verdict on tone

**Generally honest, with three minor over-confidence touch-ups
recommended**. None of these are deal-breakers; they are polish.

---

## 8. Section-by-section structural assessment

| § | Title | Length | Verdict |
|---|-------|--------|---------|
| Abstract | — | ~250 words | Too many contributions promised; consider trimming to F1'' + F1''' + brief mention of (C) and (D) |
| §1 | Introduction | ~1.5 pp | Honest A/B/C/D framing but oversells four contribution groups; could be tightened by demoting (B) to a subsection later |
| §2 | Setup | ~1 pp | Clean, informative. Keep. |
| §3 | W340 + four failure modes | ~3 pp | The actual core; well-written, but should be the longest section (currently it is) |
| §4 | $(A,B)$ counterexample | ~2 pp | Excellent. Best-anchored section in the paper. |
| §5 | Audit-to-quiescence | ~1.5 pp | Cuttable for workshop version. Conjecture is honest but adds dilution. |
| §6 | Contrarian vs Tao | ~1 pp | Necessary for marketing; compress to 0.5 pp; add explicit "different stack" caveat. |
| §7 | Discussion | ~2 pp | Honest, well-structured. Add 2 missing limitations (post-hoc labels; catalogue incompleteness). |
| §8 | Conclusion | ~0.5 pp | Adequate. |
| §9 | Artifact | ~0.25 pp | Too thin. Needs commitment to format + timeline + license. |
| Bib | — | ~30 items | Looks complete. R3 does not audit bibliography correctness. |

---

## 9. Recommended structural changes (summary)

**Mandatory** (for workshop acceptance):
1. Add 2 limitations items: post-hoc-naming and catalogue-incompleteness.
2. Expand §8 Artifact section to commit to release format, timeline,
   license.
3. Add an explicit "different stack, different attack mode" caveat in
   §6 (Tao positioning).
4. Soften tone in three places (see §7.2 above).

**Strongly recommended**:
5. Retitle to put F1''' first (or at least name F1'' in the title).
6. Demote §5 (audit-to-quiescence) to a §3 subsection; defer the
   stand-alone version to a follow-up note.

**Nice-to-have**:
7. If the artifact contains a second F1''' instance (beyond the
   seven-sub-agent O(log log N) cluster), cite it as evidence of
   pattern.
8. Compress §6 from ~1 pp to ~0.5 pp.

---

## 10. Recommendation + VERDICT

### Recommendation

**Accept with mandatory revisions** for arXiv preprint posting.
**Conditional accept** for NeurIPS MATH-AI 2026 workshop submission,
with the four mandatory revisions in §9 above as preconditions.

The paper occupies a defensible position in the AI4Math literature: a
qualitative case-study complement to the BrokenMath / RFMDataset /
Hard2Verify benchmark wave. The F1''' frame-replication trap is the
single most novel-feeling contribution and is well-supported by the
seven-sub-agent example. The $(A,B)$ counterexample is concrete and
verifiable. The Tao contrarian framing is mostly honest and useful as
triangulation, with one explicit caveat needed about different LLM
stack and different attack mode.

The paper's main structural weakness is contribution creep: it
promises four contribution groups when it should headline two
(F1'' + F1''') and treat the rest as supporting evidence. The audit-
to-quiescence conjecture (§5) is the most cuttable. The Tao framing
(§6) is the most compressible.

The paper's main honesty weakness is the missing acknowledgement that
F1'' and F1''' are *post-hoc* labels derived from a single campaign
trace. This is the most likely top reviewer objection and the easiest
to fix (one sentence in §7 Limitations).

### VERDICT

**B+ as currently drafted; A- with mandatory revisions applied.**

- Novelty: B+ (F1''' is novel; F1'' is borderline; audit-to-quiescence
  is interesting but $n=1$).
- Positioning: B (Tao contrarian framing is honest but title is
  off-target; needs retitling).
- Scope: B− (four contribution groups in a workshop paper is
  contribution creep).
- Limitations honesty: B+ (well-hedged but missing post-hoc-naming
  acknowledgement).
- Venue fit: A− at NeurIPS MATH-AI 2026; B+ at AAAI Math Reasoning;
  B at AITP.
- Acceptance probability at MATH-AI 2026: **35–45%** as-is; **50–60%**
  with mandatory revisions.

**R3 endorses arXiv preprint submission** in the current form (with
the four mandatory revisions inline) as the immediate next step, per
meta.md Step 1. **R3 does not recommend submitting to MATH-AI without
the mandatory revisions in §9.**

---

*End R3 review. ~480 lines.*
