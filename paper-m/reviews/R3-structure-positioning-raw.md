# Paper M — R3 Review: Structure, Positioning, Split

**Reviewer**: R3 (Phase 4b, structure / positioning / split)
**Paper**: `/root/proof/paper-m/paper.tex`
**Companion**: `/root/proof/paper-m/meta.md`
**Date**: 2026-05-19
**Reviewer model**: Claude Opus 4.7 (1M context), independent of R1/R2/R4

---

## 0. One-paragraph summary

Paper M is a **Type-C negative-result note** (~17 pp.) on Sidon sets in `[0, N]`.
It (i) records that the 1977 Bloom–Golomb homometric Sidon pair `A = {0,1,5,7,15,18}`
and `B = {0,1,3,8,14,18}` separates on `M_2`, `m_6`, `m_8`, and the gap multiset
(Theorem 3.1, "escape" theorem); (ii) proves that any size bound from gap-distinctness
plus the trivial `M_2 ≤ N^2` yields only `k = O(N^{2/3})`, strictly weaker than
Erdős–Turán (Theorem 4.4, the "main negative" theorem); (iii) tabulates `M_2` on
Bose–Chowla sets for `p ∈ {3,…,31}` with empirical saturation `M_2 ≍ 1.6 N^{3/2}`
(Table 5.1); (iv) generalises (ii) to higher moments (§6); (v) names the combined
behaviour as "order-sensitive Sidon-weakness" (Conjecture 6.1) and frames it as a
diagnostic for future invariant-search efforts.

This review evaluates: main-result focus, positioning safety, the folklore problem,
the Bose–Chowla numerics' contribution, Discussion economy, target-venue fit, and
the three most likely additive-combinatorics referee objections.

---

## 1. Main-result focus

### 1.1. Two candidate main theorems

The paper contains two clearly billed centrepieces:

- **Theorem 3.1 (`thm:escape`)** — explicit `M_2(A) = 94 ≠ 82 = M_2(B)` and
  centered-moment discrepancies on the Bloom–Golomb 1977 pair.
- **Theorem 4.4 (`thm:M2-failure`)** — `k ≤ (3 N^2)^{1/3}` from (L)+(U), strictly
  weaker than `√(2N)`.

The introduction (lines 161–175) advertises Theorem 4.4 as "the main negative theorem"
and presents Theorem 3.1 as a discrepancy observation. The Abstract is more even-handed
and reads them as a coupled pair ("escape … paired with structural weakness").

### 1.2. Verdict on focus

The paper has correctly identified Theorem 4.4 as the Main, but the framing is not
yet tight. **Theorem 3.1 is observational**: given a 49-year-old pair, compute
`∑ g_i^2` and `∑ (s_i - s̄)^{2r}` on it. That is a calculator exercise, not a
theorem in the structural sense. The right billing is:

- Main Theorem = Theorem 4.4 (impossibility / negative).
- Theorem 3.1 → demote to **Proposition 3.1** ("Observation on the Bloom–Golomb pair")
  or keep as Theorem but explicitly bill it as "an enabling observation, not the
  main result", with a single sentence to that effect at the start of §3 and at
  Theorem 3.1's statement.

**Current state**: borderline. Reader of the Introduction comes away with
"Theorem 4.4 is the main result"; reader of the Abstract gets "two co-equal
contributions". The Abstract is the dominant signal at submission, and that
co-equal billing is **scope creep** for a Type-C paper. In a negative-result note
the impossibility *is* the result; the example that motivates it is supporting.

> **BLOCKING (low severity)**: Re-bill Theorem 3.1 as a **Proposition** or
> **Observation**, or insert one sentence at lines 53–60 of the abstract clarifying
> "the main contribution is the negative theorem (§4); the discrepancy observation
> (§3) is its motivating preamble". Currently the Abstract pitches them as
> co-equal, which an additive-combinatorics referee will read as overclaim.

### 1.3. Numerics (§5) status

§5 (Bose–Chowla `M_2 ≍ 1.6 N^{3/2}` table) is correctly billed as **empirical
illustration**, not as a contribution. Proposition 5.2 (asymptotic regime) and
Remark 5.3 (no construction-free upper bound) properly downgrade the table to
"consistent with heuristic", not "theorem about Bose–Chowla". This is the right
level of restraint.

### 1.4. Higher moments (§6) and Conjecture 6.1

§6 (Propositions 6.1–6.3) extends Theorem 4.4 to `M_p`, `m_{2r}`, `Var(g)` by
obvious modifications using Lemma 4.6. Slightly indulgent at three propositions
for what is essentially one corollary; consider merging.

> **SUGGESTION**: Compress §6 (Propositions 6.1–6.3) into a single "Theorem 6.1
> (extensions)" with three numbered items. Reduces apparent theorem count from
> 4 to 2, sharpening the Main–Supporting hierarchy.

Conjecture 6.1 (lines 1026–1034) is correctly billed as a conjecture (not as
"Theorem 6.1"), and §7 Question 7.4 explicitly asks for its formalisation. The
phrasing "polynomial in the gap sequence … without joint use of `r_{S-S}`" is
necessarily informal; this is honestly acknowledged in §7.

---

## 2. Positioning safety

### 2.1. Bloom–Golomb 1977 attribution

`\cite{BloomGolomb1977}` invoked on lines 152, 210, 234, 326, 342. Attribution
honest: Introduction line 152 says "The pair `(A, B)` has been known since
Bloom–Golomb 1977"; line 154 says "what we add is the computation of the
gap-moment discrepancy on the 49-year-old pair, which appears never to have been
recorded"; §1.6 says Bloom–Golomb "did not compute any gap-moment invariant on
it". Paper does not claim discovery of the pair, only the `M_2` computation.
**PASS** (same caveat as Paper A is respected).

### 2.2. Cilleruelo 2010 delimitation

Line 213: "Cilleruelo studied gap sequences for Sidon, but for the `L^∞`
statistic `max_i g_i`, not for any `L^p` moment". This is the correct
delimitation — Cilleruelo's *Gaps in Dense Sidon Sets* (Integers 10 (2010), A11)
is on the maximum gap, which is the `L^∞` end of the same gap-sequence language;
Paper M's `M_2` is the `L^2` end. Without this delimitation a referee could
object "Cilleruelo already did gap-sequence statistics". **PASS**.

> **SUGGESTION**: Make the contrast explicit — "Cilleruelo proves a lower bound
> on the maximum gap, complementary to but disjoint from the `L^2` moment
> treated here."

### 2.3. Erdős–Ko 1955 distinction

§3.4 (lines 452–474) carefully distinguishes the gap moment `∑ g_i^{2r}` from the
autocorrelation moment `∑_d r_{S-S}(d) d^{2r}` that Erdős–Ko 1955 introduced. This
is exactly the right delimitation for any referee who knows Erdős–Ko and might
otherwise object "you're recycling Erdős–Ko". The distinction is precise:
`r_{S-S}`-moments are functions of `r_{S-S}` by construction (so they live in the
autocorrelation kernel); gap moments are not.

However: the Erdős–Ko citation itself flags the venue with uncertainty —
"Acta Math. Acad. Sci. Hungar. 6 (1955), 161–163; exact volume and page numbers
to be verified against the original" (lines 1142–1143). This is flagged in
meta.md as a known item for pre-submission verification. **Not blocking for R3**
but R4 (reference auditor) will catch it; should be resolved before submission.

### 2.4. F1''' framing — "named failure mode" vs Razborov–Rudich

The paper proposes the term *order-sensitive Sidon-weakness* (lines 245, 977) and
explicitly disclaims any Razborov–Rudich-style implication in both Introduction
(line 246: "we do **not** claim a Razborov–Rudich-style barrier") and Discussion
(line 993: "The failure mode is **not** a Razborov–Rudich-style structural
barrier"). Aaronson–Wigderson analogy (line 998) similarly hedged. This is the
right level of modesty for a Type-C note. **PASS**.

Residual risk: the term "named failure mode" itself carries weight; a skeptical
referee reads "this author thinks they've identified a barrier comparable to
Razborov–Rudich". The disclaimer work is done, but the **term** advertises more
than the **result** supports.

> **SUGGESTION**: In §6.2, soften "named failure mode" → "diagnostic label for
> the catalogue of would-be invariants". Label is descriptive, not a barrier.

---

## 3. Folklore test

### 3.1. Is Theorem 4.4 essentially Cauchy–Schwarz + trivial `N^2`?

**Answer**: Yes. The proof (lines 649–672) is:
1. `M_2 ≥ ∑_{i=1}^{k-1} i^2 ~ k^3 / 3` from gap distinctness (Lemma 4.5).
2. `M_2 ≤ N^2` trivially (sharp by Lemma 4.6).
3. Solve `k^3 / 3 ≤ N^2` → `k ≤ (3N^2)^{1/3}`.

This is **two lines of arithmetic** plus the construction of Lemma 4.6 (Mian–Chowla
plus an outlier). Every additive-combinatorics expert would recognise this as
folklore-level *if* they thought about the question. The substantive content is:

- The **question** (does the `L^2` gap moment give a Sidon bound?) is the
  contribution, not the proof.
- The Mian–Chowla-plus-outlier construction (Lemma 4.6) is short but slightly
  more than trivial.

### 3.2. Has the paper preempted "this is folklore"?

The Introduction and Discussion both acknowledge the elementary nature:

- Line 488–497 (§4 opening): "The argument proceeds in three steps. First we
  record the elementary lower bound … Second we enumerate the Sidon-derivable
  constraints … Third we combine these with the trivial upper bound."
- meta.md, line 17–19: "20% folklore (Cauchy–Schwarz + trivial bound combination
  is elementary) / 45% generalization-plus-example / 35% genuinely novel".

The folklore charge is **partially preempted**, but the paper's defence is "the
question is new" rather than "the proof is non-trivial". This is the right
defence for a Type-C note, but it needs to be **explicit in the manuscript**.

> **BLOCKING (medium severity)**: Add a short paragraph (3–4 sentences) at the
> start of §4 that says explicitly: "The proof is elementary —
> Cauchy–Schwarz, distinctness of positive integers, and a single outlier
> construction. Our contribution is the identification of the question (is the
> `L^2` gap-moment language strong enough to give a Sidon bound?) and the
> systematic working-out that it is not. The elementary nature of the proof is
> a feature, not a bug: it shows that the obstruction is intrinsic to the
> language, not an artefact of insufficiently clever analysis." This preempts
> the "this is folklore" objection (Objection #1 in §7 below).

### 3.3. Lemma 4.6 (Mian–Chowla-plus-outlier)

**Standard or novel?**: The construction `T_{k-1} ∪ {N}` with `T_{k-1}` a
Mian–Chowla greedy Sidon set in `[0, c k^3]` is a **standard trick** — the
"tight cluster + one outlier" pattern is folklore in additive combinatorics
whenever one shows a moment-style upper bound cannot hold (analogous
constructions appear in Plünnecke–Ruzsa-tightness arguments). The paper does
not claim novelty; the contribution is the *use* of the construction as the
(U)-saturating witness for `M_2` on Sidon sets, not the construction itself.
**Standard but not folklore-by-name** — no specific prior citation says "this
is exactly Lemma X of Smith 1973".

> **SUGGESTION**: After Lemma 4.6, add one sentence noting the cluster-plus-
> outlier trick is standard in moment-style impossibility arguments. Forestalls
> "you should cite X" objection.

---

## 4. Bose–Chowla numerics

### 4.1. Is the empirical `M_2 ≍ 1.6 N^{3/2}` the actual contribution?

**No, and the paper correctly does not present it as such.** Numerics billed as
illustration: Abstract is descriptive ("observe the saturation"); §1.5 says
"numerics confirm the heuristic regime"; §5 is "Empirical anchor", not Theorem,
and Propositions 5.2/5.3 framed as "consistent with" and "no construction-free
upper bound implied". Right level of restraint. **PASS**.

### 4.2. Conjecture for `lim_{p→∞} M_2(S_BC)/N^{3/2}`?

**No, and handled correctly.** Question 7.3 explicitly asks whether the ratio
converges. Numerics show range `[0.68, 1.77]`, mean `~1.32`, working value `~1.6`
for `p ≥ 11`. Offering a precise conjecture without more data would be
overreach; framing as open question is right. **PASS**.

### 4.3. Constant `1.6` consistency

Abstract and §1.5 say "`M_2 ≍ 1.6 N^{3/2}`" while §5.3 clarifies the range is
`[0.68, 1.77]` with mean `1.32` and "working value `1.6` for `p ≥ 11`". The "1.6"
is therefore a small-sample heuristic.

> **SUGGESTION**: In Abstract line 69, rephrase to "`M_2 = Θ(N^{3/2})` with
> constant approximately `1.6` for `p ≥ 11`". Matches §5.3's actual data and
> avoids implying `1.6` is a stable asymptotic constant.

---

## 5. Discussion (§6) quality

### 5.1. Length

§6 (Discussion) runs from line 933 to line 1043 = **111 lines of LaTeX** ≈
**~1.3 pages typeset**. This is below the 1.5-page R3 guideline. **PASS**.

### 5.2. Razborov–Rudich comparison

Two mentions:
- Line 246–249 (Introduction).
- Line 993–1001 (Discussion §6.2).

In both places the paper **explicitly disclaims** the analogy beyond a surface
level. The Razborov–Rudich reference functions as "this is the kind of thing we
are **not** doing", which is the right rhetorical use. **PASS**, with the
SUGGESTION from §2.4 above to soften "named failure mode" → "diagnostic label"
to remove any residual implication of barrier-level claim.

### 5.3. Open Problems precision

§7 lists four questions:
- 7.1 (Joint `M_2` + autocorrelation bound) — precise, well-posed.
- 7.2 (Other Bloom–Golomb pairs) — precise, easy to check, would be a natural
  follow-up.
- 7.3 (Bose–Chowla constant) — precise, computable.
- 7.4 (Formalisation of Conjecture 6.1) — admittedly open-ended.

These are appropriately scoped for a Type-C note. **PASS**.

### 5.4. Conjecture 6.1 formal status

The conjecture is **stated but not provably formalised** (Question 7.4 admits
this). For a Type-C paper this is acceptable; the conjecture is offered as a
guide to future work, not as a theorem-in-disguise. The hedge "without joint use
of `r_{S-S}`" is the unformalisable part — a referee will note this, but the
paper has already noted it. **PASS** with no action required.

---

## 6. Introduction four-paragraph structure

Introduction has eight subsections (§1.1 Sidon/Erdős–Sidon context; §1.2
folklore-through-`r_{S-S}`; §1.3 gap invariants + Theorem 3.1; §1.4 negative
theorem; §1.5 numerics; §1.6 position vs prior; §1.7 failure mode; §1.8
roadmap). Heavier than canonical four-paragraph structure. Acceptable for
Type-C but on the heavy side.

> **SUGGESTION**: Merge Introduction §1.4 + §1.5 since the numerics are the
> empirical witness to the negative theorem. Possibly also merge §1.7 into §1.4
> or §1.8. Current eight-subsection Introduction is over-structured for a 17-page
> note. **Not blocking.**

---

## 7. Abstract / Introduction consistency

Abstract claims supported: escape (Theorem 3.1, OK); main negative (Theorem 4.4,
OK); Bose–Chowla saturation (Table 5.1, with caveat per §4.3); "named failure
mode" (§6.2, with SUGGESTION per §2.4). No false causality, no overclaim.
Internal cross-references consistent (Theorem `thm:escape`, Theorem
`thm:M2-failure`; Introduction's `thm:main-intro` is a restated form of
`thm:M2-failure`). **PASS** with SUGGESTIONS noted.

---

## 8. Target venue

### 8.1. Integers

**Why Integers fits**: Cilleruelo's "Gaps in Dense Sidon Sets" (Integers 10
(2010), A11) is direct prior-art comparison — same venue, same gap-sequence
theme, same Sidon context. Integers regularly publishes Type-C negative-result
notes; 17 pp. is within typical range; MSC 11B83/11B30/11N69 squarely in scope.

**Estimated acceptance probability** (elementary proof + clear positioning +
honest framing + 49-year gap-filling motivation):
- **60% acceptance first round** (minor revision on Erdős–Ko citation, "named
  failure mode" rhetoric).
- **25% major revision** (referee insists on splitting/demoting Theorem 3.1).
- **15% reject** (folklore judgment — most likely objection per §9).

### 8.2. Backup venues

meta.md lists Electronic Journal of Combinatorics (DS-track) and Discrete
Mathematics — appropriate; Discrete Mathematics publishes elementary Sidon notes.

---

## 9. Top 3 reviewer objections

### Objection #1: "This is folklore."

**Probability**: Very high (~70%).
**Form**: "Theorem 4.4's proof is Cauchy–Schwarz + distinctness + an outlier
construction. Every expert knows that gap-language constraints are local and
cannot match the global `\binom{k}{2} ≤ N` counting. This is a well-known
observation that doesn't need a paper."

**Defence strength**: Moderate. The paper's defence is:
1. The question is new (no published paper asks whether `L^2` gap moments give
   Sidon bounds).
2. The Bloom–Golomb pair has been around since 1977 and the `M_2` discrepancy
   has never been recorded.
3. The "named failure mode" framing is the contribution, not the proof.

These defences are valid but the manuscript should make them **explicitly and
upfront**. Currently the folklore preemption is in meta.md but not in the
paper. See BLOCKING in §3.2 of this review.

### Objection #2: "Theorem 3.1 is a calculator exercise."

**Probability**: High (~50%).
**Form**: "The escape theorem (3.1) computes `M_2`, `m_6`, `m_8` on a known
six-element pair. This is arithmetic, not a theorem. Demote to an observation
or example."

**Defence strength**: Moderate. The paper's defence is in lines 154–155
("which appears never to have been recorded") and the framing as "the
observation that motivates the negative theorem". This is the right defence,
but the billing as Theorem (not Observation/Proposition) invites the objection.
See BLOCKING in §1.2 of this review.

### Objection #3: "Conjecture 6.1 is too vague to be productive."

**Probability**: Medium (~30%).
**Form**: "What does 'polynomial in the gap sequence with coefficients
independent of the enumeration' mean precisely? Without a formal definition,
the conjecture is not a mathematical statement."

**Defence strength**: Strong. The paper already acknowledges this in §7
Question 7.4 ("making it formal and provable would require a precise rejection
language for the family of would-be inequalities"). The conjecture is offered
as a research direction, not a precise statement. **No action needed**, but the
phrasing in line 1027 ("polynomial in the gap sequence … with coefficients
independent of the enumeration of `S`") is the weakest part of the paper's
formal language — consider tightening to: "polynomial in the multi-set of
gaps, symmetric under the gap-sequence reversal" or similar, which at least
suggests the right object class.

---

## 10. Split assessment

**10.1. Theorem-ready content in appendix?** No appendix (only acknowledgments
+ bibliography). All theorems in main body.

**10.2. Split into two papers?** No. Theorem 4.4 + Theorem 3.1 + §5 numerics
+ §6 extensions form a coherent single-result note. Splitting (e.g. §3 escape
vs §4 negative) would create two notes each too thin to stand alone.

**10.3. Cross-paper coordination with Paper A**: lines 231–238 and 476–483
cite Paper A (companion on integer cube counts / cyclic `U^3` on same `(A, B)`).
Well-handled: explicit delimitation "orthogonal invariants, different
conclusions"; `\cite{PaperA}` bibitem marked "manuscript in preparation"
(meta.md flags this for pre-submission verification). **PASS**.

---

## 11. Summary of issues

### BLOCKING (must fix before submission)

**B1**. Re-bill Theorem 3.1 (`thm:escape`) as a **Proposition** (or
"Observation"), or insert one sentence in the Abstract clarifying that the
*main contribution* is the negative theorem (§4) and the discrepancy
observation (§3) is its motivating preamble. Currently Abstract pitches them
co-equal, which an additive-combinatorics referee will read as overclaim.
*(Severity: low-medium; rhetorical, not mathematical.)*

**B2**. Add 3–4 sentences at the start of §4 acknowledging explicitly that the
proof is elementary (Cauchy–Schwarz + distinctness + outlier construction) and
explaining why the elementary nature is *a feature* (intrinsic to the
language, not an artefact of analysis). Currently folklore preemption is only
in meta.md.
*(Severity: medium; this is the #1 expected referee objection.)*

### SUGGESTIONS (improve but not blocking)

**S1**. Soften "named failure mode" → "diagnostic label" or "useful pattern
name" in §1.7 and §6.2. The current term carries Razborov–Rudich connotations
that the disclaimers cannot fully neutralise.

**S2**. Compress §6 (Propositions 6.1–6.3) into a single Theorem 6.1 with
three numbered items. Reduces apparent theorem count, sharpens the
Main–Supporting hierarchy.

**S3**. Tweak Abstract's "`M_2 ≍ 1.6 N^{3/2}`" to "`M_2 = Θ(N^{3/2})` with
constant approximately `1.6` for `p ≥ 11`". Matches §5.3's actual data.

**S4**. Consider merging Introduction §1.4 + §1.5 (negative theorem + numerics
anchor) since the numerics are the empirical witness to the negative theorem.

**S5**. After Lemma 4.6 proof, add one sentence noting that the "cluster-plus-
outlier" construction is standard in showing moment-style bounds cannot be
strengthened (analogue to Plünnecke–Ruzsa-tightness constructions).

**S6**. In §1.6 (line 213–215), add explicit phrase: "Cilleruelo proves a lower
bound on the maximum gap, complementary to but disjoint from the `L^2` moment
treated here."

**S7**. Erdős–Ko 1955 citation needs venue verification (already flagged in
meta.md; R4's job to confirm).

**S8**. Tighten Conjecture 6.1's phrase "polynomial in the gap sequence …
with coefficients independent of the enumeration" — currently vague. Consider
"polynomial in the multi-set of gaps, symmetric under gap-sequence reversal".

---

## 12. Recommendation

**Recommendation**: **Minor revision**.

The paper is structurally sound for a Type-C negative-result note. The main
theorem is correctly identified (Theorem 4.4) but underemphasised relative to
Theorem 3.1, which is currently billed as co-equal in the Abstract. The
folklore objection is preempted in meta.md but not in the manuscript — fixing
that is essential. Positioning relative to Bloom–Golomb 1977, Cilleruelo 2010,
Erdős–Ko 1955, and Razborov–Rudich is honest and adequate. Numerics are
correctly billed as illustration. No split recommended.

The two BLOCKING items (B1 rhetorical rebalancing, B2 folklore preemption) are
both fixable in well under a day of revision. The eight SUGGESTIONS are
improvements but not gate-keeping.

**Estimated probability of acceptance at Integers after a Minor revision pass
addressing B1 and B2**: 70–80%.

---

## 13. Summary (2–3 sentences)

Paper M is a structurally clean Type-C negative-result note that correctly
identifies Theorem 4.4 (the impossibility) as the main result but currently
pitches Theorem 3.1 (the Bloom–Golomb `M_2` discrepancy) as co-equal in the
Abstract, which should be rebalanced; the elementary nature of Theorem 4.4's
proof (Cauchy–Schwarz + outlier construction) is acknowledged in meta.md but
not preempted in the manuscript, which is the #1 expected referee objection at
Integers. Positioning relative to Bloom–Golomb 1977, Cilleruelo 2010, and
Razborov–Rudich is honest and the numerics are properly billed as illustration;
no split is needed.

---

**VERDICT: PASS**
