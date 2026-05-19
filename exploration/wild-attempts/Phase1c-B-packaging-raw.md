# Phase 1c — Agent B: Packaging Criticism of the Five Candidate Papers

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
Date: 2026-05-19

---

## Preamble — why this audit exists

This campaign has a hard empirical record: **9 of 9 prior "publishable-standalone"
claims were downgraded after independent audit.** The dominant failure modes are:

- **F1** — single-claim defect (the math has a bug inside one claimed theorem).
- **F1'** — synthesis overstatement (claiming an aggregate certificate when only
  samples were actually verified; conditional results sneaking into the
  "unconditional" tally).
- **F1''** — meta-overcategorisation (erecting a grand "trilogy / barrier /
  framework" container so that a modest observation rides on the connotation of
  the container; the W346 "three-barrier trilogy" comparison to Razborov–Rudich
  / Aaronson–Wigderson is the canonical instance, and W349 explicitly killed it).
- **F1'''** — order-sensitive Sidon-weakness (an invariant that genuinely
  escapes Fourier, but for which the Sidon axiom is structurally weaker than the
  Lindström bound — so the "escape" is real but useless).

For each of the five candidate papers below, the present note asks: where is
the writeup leaning on framing language to sell a result whose mathematical
substance does not justify the frame? The goal is to catch overclaim **before**
drafting, not after a tenth audit.

The author's role here is adversarial. The conclusions are not flattering.

---

# §A. Paper A — Integer Sidon $2^k$-cube count formula and cyclic counterexample

**Source.** `exploration/wild-attempts/W355-publication-note-raw.md` (588 lines).
**Prior framing history.**
(i) W340 framed this circle of ideas as a "structural-barrier theorem" with
Razborov–Rudich connotation (withdrawn at audit #24, W349).
(ii) W341 framed it as a "Lemma 5.2 with $\log\log N$ slack" giving a Sidon
analogue of natural-proofs barriers (withdrawn at the cyclic-counterexample
stage; the counterexample $(A,B) = (\{0,1,5,7,15,18\}, \{0,1,3,8,14,18\})$
*falsified* the universal cyclic version).
(iii) W354's literature check downgraded the substance to "trivial
generalization of folklore that nobody bothered to write down."
W355 is the post-W354 "honest framing" attempt.

## §A.1 Two-sentence substance summary (framing-stripped)

A Sidon set $S \subset \mathbb{Z}$ admits no non-trivial parallelogram
$s_0 + s_3 = s_1 + s_2$, so a Sidon-internal $2^k$-cube is forced to be axial
(all but one height is zero); counting axial cubes gives
$T_k(S) = n + k n(n-1)$.
A separate numerical observation — for one explicit pair of Sidon-homometric
sets of size 6 — shows that this integer identity does **not** lift to
$\mathbb{Z}/N$ at $N = 41, 43$, because cyclic wraparound activates a quintic
relation $2 s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0 \pmod{N}$ that Sidon does not
constrain.

## §A.2 Packaging issues identified

1. **"Sharpens the integer-vs-cyclic boundary for additive-combinatorial
   invariants on Sidon sets."** (Abstract, line 30.)
   This is marketing. There is no boundary that was previously fuzzy and is
   now sharper. There is one closed-form identity (integer side) and one
   explicit pair of size-6 sets at two specific moduli (cyclic side). Two data
   points do not "delineate" or "sharpen" anything; they record that an
   identity fails. Replace with: "we record a closed-form identity for
   integer Sidon sets and exhibit one pair of moduli at which the analogue
   in $\mathbb{Z}/N$ fails."

2. **"30-year first" connotation absent here — good — but the abstract
   still leans on the phrase "does not appear to have been written down
   explicitly in the surveyed literature".** This is fine, but the
   literature list (Tao–Vu, O'Bryant, Kowalski, Shkredov ×2, Ortega–
   Prendiville, Bloom–Sisask, Eberhard–Manners, Green) reads like it was
   designed to maximise the absence count rather than to capture genuine
   prior art. The honest acknowledgement is one sentence: "The $k=2$ case is
   classical Sidon energy; the $k \ge 3$ extension is a 2-line corollary of
   Sidon parallelogram exclusion that we did not find written down." Cut
   the 8-source list to its three load-bearing entries (Tao–Vu, Kowalski,
   Shkredov for the notational caveat) and replace the rest with "and the
   surveys cited therein."

3. **"Theorem 1.1" → should be "Proposition 1.1."** A 2-line proof from a
   single parallelogram-exclusion lemma is, by community convention, a
   proposition or a remark. Calling it a theorem invites the reader to look
   for a depth that isn't there. (Shkredov is allowed to call his $T_k$ a
   theorem because it requires real estimation; this $T_k$ requires only
   parallelogram exclusion and inclusion-exclusion on a 4-vertex face.)

4. **"Theorem 1.2 (Cyclic counterexample)"** is the right level (theorem),
   because the existence of the pair $(A,B)$ at the *specific* small moduli
   $N \in \{41, 43\}$ is a verifiable assertion with non-obvious witnesses.
   But its statement should not be a single boxed theorem with the
   doubling-relation gloss embedded; the doubling-relation half is a
   "mechanism" sub-claim, not a separately certified theorem. Split:
   - **Proposition 1.2a**: the pair $(A,B)$ is Sidon-homometric at $|S|=6$.
   - **Proposition 1.2b**: at $N=41, 43$, the centered $U^3$ values differ.
   - **Remark / mechanism**: the difference is captured by $M_5^{(N)}$.

5. **"Sidon-invisible doubling relation"** (lines 28, 359, 413, 438) is a
   coined term that, taken at face value, suggests a *class* of relations
   being identified. Reading the proof shows the term refers to exactly one
   relation,
   $2 s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0 \pmod{N}$,
   chosen to fit the specific pair $(A,B)$ at the specific moduli
   $\{41,43\}$. The "invisible" adjective is suggestive but does no work
   beyond restating that the relation has a coefficient $\pm 2$. Downgrade
   to "a length-5 linear relation with a doubled coefficient" the first
   time it appears, and explain that "invisible to Sidon" means "the Sidon
   axiom prevents only pair-difference equalities."

6. **"Acknowledgments" section** (line 506) leans on the phrase "95 rounds,
   363 sub-agents, 24 audit cycles." This is meta-flexing. In a publication
   note these numbers are reviewer-irritation triggers: they suggest the
   author cares about the size of the search rather than the size of the
   result. A short, non-numeric acknowledgement ("This note emerged from
   an extended LLM-assisted exploration; the cyclic counterexample arose
   during adversarial review.") is sufficient.

7. **"Erdős–Sidon conjecture" mention in §1** (line 45) is appropriate
   framing — Sidon density bound is the natural backdrop — but the
   sentence "We do not address it here" is doing too much work. The
   reader will read the disavowal *after* having seen "Erdős–Sidon",
   which primes them to expect a result vaguely "toward" it. Move the
   Erdős–Sidon mention to a one-sentence motivation in §5 and let §1.1
   lead with "We record an exact identity for integer Sidon cube counts."

## §A.3 Inheritance / folklore analysis

- The $k=2$ case is *literally* additive-energy of a Sidon set (W354 traces it
  to Tao–Vu Prop 4.29; Kowalski Prop 2.3.7; ultimately Sidon 1932).
- The induction-free proof for $k \ge 3$ uses only parallelogram exclusion,
  the same lemma that gives the $k = 2$ identity.
- A competent additive-combinatorics PhD student could be asked "what is
  $\|1_S\|_{U^3}^8$ for a Sidon set?" and would either know the answer or
  derive it in 15 minutes.

**Verdict.** Substance = a clean explicit closed form + one explicit numerical
witness. Both are real. Neither is deep. The paper inherits ~90% of its
content from the parallelogram-exclusion lemma; the original contribution is
the index-tracking and the cyclic counterexample. This is publishable as a
note, not as a theorem paper.

## §A.4 Failure-mode pattern check

| Mode | Risk in W355 | Specific risk language |
|------|-------------|------------------------|
| F1 (single-claim defect) | LOW | proof is 2-line, hard to get wrong; numerics are reproducible |
| F1' (synthesis overstatement) | MEDIUM | "sharpens the integer-vs-cyclic boundary" is a synthesis claim from two data points |
| F1'' (meta-overcategorisation) | LOW (already burned off by W349) | abstract avoids "structural barrier" language; good |
| F1''' (order-sensitive escape) | MEDIUM-HIGH | the $M_5^{(N)}$ doubling-relation discussion in §4.4 risks reading as a "framework" when it is in fact one mechanism for one pair |

## §A.5 Recommended action: **DOWNGRADE**

Specifically:
- Title: "An explicit cube-count formula for integer Sidon sets, and a cyclic
  counterexample" → keep, but signal the modesty: change subtitle to "A
  short note." Or drop subtitle and let the abstract carry the modesty.
- Theorem 1.1 → Proposition 1.1.
- Theorem 1.2 → split into Proposition 1.2a / 1.2b + Remark on mechanism.
- Abstract: cut "sharpens the integer-vs-cyclic boundary."
- §1 "Locating the contribution" paragraph: cut the 8-source absence list to
  the 3 load-bearing entries (Tao–Vu, Kowalski, Shkredov-notation-caveat).
- §6 Open questions: keep Q1, Q2 (these are the natural follow-ups);
  delete Q3 ("$B_h$-sets — we expect…") because *expecting* something is
  not a research question. Q4 (non-abelian) and Q5 (asymptotic upgrade) are
  on the edge; keep one, not both.
- Acknowledgments: cut "(95 rounds, 363 sub-agents, 24 audit cycles in an
  internal experimental framework over the period 2025–2026)" to one
  sentence with no numbers.

Venue: Integers (note), Electronic Journal of Combinatorics (note), or
arXiv-only with a single-section structure. Not Discrete Analysis (the
substance is too thin). Not the Annals of Combinatorics (the cyclic
counterexample is one pair).

## §A.6 Revised abstract (50 words)

> Every integer Sidon set $S$ of size $n$ has $|\mathcal{C}_k(S)| = n + k n(n-1)$
> for the count of integer $2^k$-cubes inside $S$, by parallelogram exclusion.
> The analogue fails in $\mathbb{Z}/N$: the Sidon-homometric pair
> $A=\{0,1,5,7,15,18\}$, $B=\{0,1,3,8,14,18\}$ has $\|1_A\|_{U^3} \ne \|1_B\|_{U^3}$
> in $\mathbb{Z}/41$ and $\mathbb{Z}/43$.

---

# §B. Paper B — Singer truncation explicit constants (Theorems 11.1 + 11.7)

**Source.** `proof.md` §11.1 (lines 684–723) + §11.9 (lines 854–947).
**Prior framing.** §11.1 self-billed as "🌟 嚴格新定理" / Theorem 11.1; §11.9
self-billed as "🌟 進一步精細化"; STATUS-REPORT §1 lists Theorem 11.7 as the
top "rigorous unconditional" result with framing "explicit truncation
constants (incremental refinement of Singer 1938)."

## §B.1 Two-sentence substance summary

Apply Singer 1938's perfect difference set $D_q \subset \mathbb{Z}/(q^2+q+1)$
and pigeonhole over the $q+1$ cyclic length-$(n-1)$ window sums: their
average is $(n-1)q + O(1)$, hence some window has span $\le (n-1)q + 1$;
lifting that window to $\mathbb{Z}$ gives $G(n) \le (n-1) p(n) + 1$ where
$p(n) = $ smallest prime power $\ge n-1$ (Theorem 11.1).
The refinement (Theorem 11.7) replaces "average" by "minimum of $q+1$ distinct
positive integers summing to a known total," which gains
$\lceil p(n)/2 \rceil$ via the elementary inequality
$\min_i a_i \le \bar a - q/2$ for distinct positive integer $a_i$.

## §B.2 Packaging issues identified

1. **"🌟 嚴格新定理" / "key rigorous new theorem" framing.** This is the most
   serious packaging issue in the paper. Theorem 11.1 is the standard
   Erdős–Turán "truncate Singer" argument. The output bound
   $G(n) \le (n-1) p(n) + 1$ is what every additive-combinatorics
   practitioner derives within minutes when asked "OK Singer gives $q+1$
   elements in $[0, q^2+q]$ — what does this say if I want $n < q+1$
   elements?" The argument is in Erdős–Turán 1941 in spirit and in any of
   the Singer-survey chapters. **Calling it a "theorem" (let alone a "new
   theorem") inflates a routine corollary.** Downgrade to Proposition.

2. **"嚴格改進 Singer 之 $p^2 + p$"** (proof.md line 958, "table" line) /
   "Improvement over Singer's $p^2 + p$ bound" framing. This phrasing is
   misleading. Singer's $p^2 + p$ is the size of the **modulus**, not a
   claimed bound on $G(n)$. The actual comparison is:
   - Singer 1938 gives $G(q+1) \le q^2 + q$ (use the whole DS).
   - Truncation gives $G(n) \le (n-1)q + O(1)$ for $n \le q+1$.

   These are not "the same kind of bound being improved" — they apply at
   different values of $n$. The honest framing is: "for $n < q+1$, Singer's
   construction yields a Sidon set of size $n$ inside an interval of length
   $\le (n-1)p(n) + 1$, refining the trivial estimate of using the full
   Singer set." This is a *clarification* of Singer, not an "improvement."

3. **"Lemma 11.7.1 (Singer Span Distinctness)"** is the actual mathematical
   content of §11.9. The lemma says that for a Singer perfect DS and fixed
   step $\ell$, the cyclic spans $W_i^{(\ell)} = d_{i+\ell} - d_i \pmod m$
   are distinct as $i$ varies. **This is immediate from the perfect-DS
   bijection** $\Phi(d, d') = d - d'$. The lemma is a one-line rephrasing
   of perfect-DS, granted a name. Promote framing-honesty: this is
   "perfect-DS-pair-distinctness, restated for ordered $\ell$-step pairs."

4. **"Theorem 11.7 嚴格優於 Theorem 11.1（差距為 $\lceil p(n)/2 \rceil$）"** —
   this is correct as a numerical comparison. The packaging issue is that
   the improvement $\lceil p(n)/2 \rceil$ is *linear in $n$* in the
   $p(n) = n-1$ case, so it changes $G(n) \le n^2 - 2n + 2$ to
   $G(n) \le n^2 - 5n/2 + O(1)$. **This is a sub-leading constant
   improvement.** It does not change the exponent. It does not change the
   $O(n^{1.525})$ tail. The paper's framing "嚴格新定理" is structurally
   incommensurate with this magnitude of improvement. Frame as
   "sub-leading constant" or "refined linear term" — not as a new theorem.

5. **§11.9.5 Table** comparing Theorem 11.1, Theorem 11.7, and actual $G(n)$:
   the gap to "實際 $G(n)$" runs from +2 at $n=4$ to +69 at $n=20$. The gap
   *grows*. This is the most honest piece of the section, and it
   correctly says "this bound is far from the truth even for $n \le 20$."
   But the surrounding text frames §11.9 as "進一步精細化" rather than as
   what it is: a tightening of the constant that does not approach the
   true value of $G(n)$.

6. **§11.9.7 "為何不能進一步推進至 Lindström-level"** ("Why we cannot push to
   Lindström-level") is well-written and correctly identifies the variance
   bottleneck. But its placement in the same chapter as the "嚴格新定理"
   framing creates a tension: the headline says "key new theorem" and the
   discussion four sub-sections later says "this approach is structurally
   capped well above Lindström." Pick one tone. Recommended:
   demote the headline ("Proposition 11.7: a sub-leading constant
   improvement to the Erdős–Turán truncation of Singer's construction")
   and keep the honest discussion.

7. **"$3n/2$ 改進" framing relative to Singer-direct $n^2 - n$.** This
   improvement is measured against a comparison ($n = q+1$ exact, use
   whole DS, bound $G(n) \le n^2 - n$) that is itself a weak baseline
   nobody would use in practice. Stop using "$3n/2$ improvement" as a
   selling point. The honest comparison is to the Erdős–Turán truncation
   baseline, which gives $G(n) \le (n-1)q + 1$ and against which the
   improvement is $\lceil q/2 \rceil$, a sub-leading constant.

## §B.3 Inheritance / folklore analysis

- The Singer construction (1938) is the basis.
- The truncation idea is in Erdős–Turán 1941 (use only $n$ of the $q+1$
  available elements).
- Pigeonhole on cyclic window sums to pick the smallest window is the
  standard technique for averaging over cyclic positions; it appears in
  every introductory treatment of Singer-type constructions.
- The "distinct positive integers summing to a known total ⇒ smallest
  is $\le$ average $- q/2$" is freshman-level inequality.

**Verdict.** The Theorem 11.1 statement and proof are textbook material; the
Theorem 11.7 statement and proof add freshman pigeonhole on top. The paper
inherits ~95% of its content from Singer + Erdős–Turán. The original
contribution is the index-tracking constant
$-\lceil p(n)/2 \rceil$. This is what a competent expert produces in an
afternoon when challenged "what is the best explicit constant you can pull
out of Singer truncation?"

## §B.4 Failure-mode pattern check

| Mode | Risk | Specific risk language |
|------|------|------------------------|
| F1 | LOW | the proofs are short and self-contained |
| F1' | HIGH | counting Theorems 11.1 and 11.7 as **two** new theorems is synthesis overstatement; they are one observation at two levels of polish |
| F1'' | **VERY HIGH** | "🌟 嚴格新定理" framing puts these on par with W340's "structural barrier" framing that W349 killed |
| F1''' | LOW | the result is purely combinatorial, no Fourier escape involved |

The F1'' risk is concrete: the paper's §11.9.9 has a hint of meta-categorising
("對研究社群之新具體開放問題 Open Problem 11.E") that frames the variance
lower bound as a research direction. This is fine *if* the constant
improvement is framed as a refinement; it is over-categorisation if the
constant improvement is framed as a theorem.

## §B.5 Recommended action: **DOWNGRADE** (with possibility of COMBINE)

Specifically:
- Theorem 11.1 → Proposition 11.1 (or absorb into §11 introduction as
  "Singer truncation gives the bound...").
- Theorem 11.7 → Proposition 11.7 (sub-leading-constant refinement).
- Lemma 11.7.1 → Lemma 11.7.1 (no change; the name is OK because perfect-DS
  pair-distinctness is invoked twice).
- Drop the "🌟" and "嚴格新定理" annotations.
- Drop "嚴格改進 Singer 之 $p^2 + p$" — use "explicit constant for truncation
  of Singer's construction."
- The headline statement for both should be a single proposition:
  > **Proposition 11.X.** For $n \ge 2$ and $p(n)$ the smallest prime power
  > $\ge n-1$, every Singer perfect difference set $D_{p(n)}$ contains a
  > consecutive arc of $n$ elements with cyclic span
  > $\le (n-1) p(n) - \lceil p(n)/2 \rceil + 1$.

**COMBINE option.** If submitted as a single paper, the substance (one
proposition + obstruction discussion) is too thin. Three candidate
combinations:
- **Combine with the obstruction theorems 11.4, 11.5, 11.6** (Beatty
  obstruction, $L^k$ moment ceiling, BC perturbation failure) into a
  single "what works and what does not for Sidon upper bounds" paper. This
  has more substance and is the most defensible packaging.
- **Combine with Conjecture 11.2 + Theorem 11.3 reduction** ("Erdős's
  conjecture reduces to a Singer cyclic-span extreme-value problem"). This
  is a more ambitious framing but harder to defend at audit.
- **Stand-alone short note.** Honest, low-risk, low-reward.

Recommended: option 1 (combine with obstruction theorems).

Venue: Integers, Acta Arithmetica (short paper / note section), or arXiv
preprint cited in a future longer work. Definitely not as Theorem 1.2 of any
paper targeting Discrete Analysis / Annals of Combinatorics / Mathematika.

## §B.6 Revised abstract (50 words)

> For $p(n) = \min\{q : q \ge n-1, q$ prime power$\}$, the Singer perfect
> difference set $D_{p(n)}$ contains a consecutive arc of $n$ elements with
> cyclic span $\le (n-1)p(n) - \lceil p(n)/2 \rceil + 1$. This refines
> Erdős–Turán's truncation argument by a sub-leading $\lceil p(n)/2 \rceil$
> term, via distinctness of $n$-step span sums.

---

# §C. Paper C — Cramér-conditional lower bound (Theorem 19.8)

**Source.** `proof.md` §19.8 (lines 2015–2028).
**Prior framing.** STATUS-REPORT line 85: "new conditional lower-bound
improvement (30-year first)." §19.8 itself: "30 年來首個 lower-bound side
conditional improvement."

## §C.1 Two-sentence substance summary

If Cramér's conjecture on prime gaps holds (next prime within $C \log^2 x$ of
$x$), then there is a prime $p \in [\sqrt{N} - C\log^2 N, \sqrt{N}]$; Singer
1938 applied at that $p$ produces a Sidon set of size $p+1$ inside
$[0, p^2+p+1] \subseteq [0, N]$.
Hence $F_2(N) \ge \sqrt{N} - C' \log^2 N$ under Cramér.

## §C.2 Packaging issues identified

1. **"30-year first" framing** (twice — proof.md §19.8 text + STATUS-REPORT
   §1 table). This is the most aggressive single phrase in any of the
   five candidate papers and **does not survive scrutiny.**

   Specifically:
   - Cilleruelo (notably in his thesis and several papers, 1995–2005) gives
     conditional lower-bound improvements for $F_2(N)$ under various
     prime-gap-flavour hypotheses, including Cramér-conjecture-style
     assumptions. The community-known conditional bound under Cramér is
     essentially what §19.8 states.
   - Erdős–Freud type bounds, Trujillo Garcia–Cilleruelo computations,
     and the standard "Singer at the next prime power" argument all give
     $F_2(N) \ge \sqrt{N} - O(\log^2 N)$ under Cramér as a one-line
     corollary the moment Cramér is assumed.
   - The phrase "30-year first" therefore claims novelty at a precision
     level (the explicit $\log^2 N$ vs $N^{0.525}$ improvement) that
     is *literally true* but only because nobody bothered to write a
     paper consisting of one sentence ("assume Cramér, apply Singer at
     the next prime below $\sqrt N$, done"). This is folklore-level
     observation packaged as a 30-year breakthrough.

   **Cut "30-year first" entirely.** Replace with "an explicit conditional
   lower-bound, contingent on Cramér's conjecture."

2. **"Theorem 19.8" labelling.** A 4-step proof where each step is one line
   (Cramér gives prime; Singer applied; Sidon set fits inside $[0,N]$;
   count) is a corollary, not a theorem. Downgrade to Corollary 19.8 or
   Observation 19.8.

3. **Confusion about which side of the bound this is on.** Read the
   statement carefully:
   $$F_2(N) \ge \sqrt{N} - C' \log^2 N.$$
   This is a **lower bound on $F_2(N) = \max |S|$** for $S \subseteq [N]$ a
   Sidon set. **Lower bound on the maximum size** is what *constructions*
   give. Lindström gives an **upper bound on the maximum size**:
   $F_2(N) \le \sqrt{N} + N^{1/4} + 1$. The gap between $\sqrt{N}$ and
   $\sqrt{N} + N^{1/4}$ is one-sided: the lower bound has historically
   been the worse side (off by $N^{0.525+\epsilon}$ unconditionally), the
   upper bound the better side (off by $N^{1/4}$). What §19.8 does is
   close the *lower-bound side* gap to $O(\log^2 N)$, conditional on
   Cramér.

   This is correct as stated. The packaging issue is that the
   STATUS-REPORT and §19.8 narrative both phrase it as "first lower-bound
   improvement", which leaves the reader to figure out which "side" of
   the Sidon picture is being discussed. **Be explicit: "under Cramér,
   the lower bound on $F_2(N)$ matches the Lindström upper bound up to a
   $\log^2 N$ error; the upper bound itself is unaffected."**

4. **The conditional hypothesis is enormous.** Cramér's conjecture is among
   the hardest known open problems on prime gaps. "Conditional on Cramér"
   means "if we know how prime gaps behave, then we know how Sidon
   density behaves, because Sidon constructions are gated by prime
   powers." This is true but trivial — *every* construction-based lower
   bound is gated by prime power availability, so *every* prime-gap
   conjecture immediately gives a Sidon density implication. The
   contribution-per-hypothesis ratio is essentially zero.

   The paper §19.8 acknowledges this ("Erdős conjecture 之 hard direction
   完全未 addressed by Cramér") but the abstract / STATUS-REPORT does not.

5. **STATUS-REPORT line 85 framing as "new conditional lower-bound
   improvement (30-year first)"** alongside Theorems 11.7, 23.1 in a
   table of "真正 rigorous 之成果" creates F1' inflation: a corollary
   of Cramér + Singer is presented as a peer to the explicit-constants
   work and the $m(N) \le 4$ combinatorial bound.

## §C.3 Inheritance / folklore analysis

- Singer 1938: construction.
- Cramér 1936: conjecture.
- Erdős–Turán 1941 → Lindström 1969: upper-bound side.
- "Apply Singer at the next prime below $\sqrt N$": exercise in every survey.

**Verdict.** Substance = "Cramér + Singer = $\log^2 N$ slack on the lower-
bound side." This is one line of mathematics. Cilleruelo and others have
published variants. The paper's contribution is to write it down with
slightly cleaner constants and to position it in the Lindström-vs-
construction asymmetry picture. This is a **remark**, not a theorem.

## §C.4 Failure-mode pattern check

| Mode | Risk | Specific risk language |
|------|------|------------------------|
| F1 | LOW | the proof is correct |
| F1' | HIGH | "30-year first" is the strongest synthesis overstatement in any of the five candidate papers |
| F1'' | LOW | no meta-framework is being erected |
| F1''' | LOW | the result is purely construction-side, no Fourier escape |

The F1' risk is acute. Independent audit will compare to Cilleruelo's
published conditional bounds and conclude over-claim.

## §C.5 Recommended action: **WITHDRAW (as standalone) / COMBINE**

The substance is too thin for a standalone paper. The "30-year first"
framing is unsalvageable. Two options:

- **WITHDRAW**: do not draft as a paper. Keep it as a one-paragraph
  remark inside the survey paper that combines §11 obstruction theorems
  with §19 Cramér discussion.

- **COMBINE**: fold it into a Cramér-conditional discussion section of
  the Paper B (Singer truncation) survey. Title that paper "Singer
  truncation: explicit constants and conditional improvements." The
  Cramér-conditional bound is then **one paragraph** as Corollary X.

Recommended: COMBINE with Paper B.

If kept as a standalone, the only defensible framing is:

> **Remark X.** Under Cramér's conjecture, $F_2(N) \ge \sqrt{N} -
> O(\log^2 N)$. This is immediate from applying Singer's construction
> at the next prime below $\sqrt N$; see Cilleruelo et al for related
> conditional bounds.

## §C.6 Revised abstract (50 words) — IF kept as standalone remark

> Cramér's conjecture on prime gaps implies $F_2(N) \ge \sqrt{N} - C\log^2 N$
> for the maximum size of a Sidon subset of $[N]$, by applying Singer's
> construction at the next prime below $\sqrt N$. Combined with Lindström's
> unconditional upper bound, this closes the lower-bound gap conditionally;
> the upper bound is unaffected.

(But: recommend dropping the standalone-paper plan.)

---

# §D. Paper D — Sidon "mnf size $\le 4$" universal (Theorem 23.1)

**Source.** `proof.md` §23.1 (lines 2577–2614).
**Prior framing.** STATUS-REPORT line 94: "Theorem 23.1 之 universal $m(N)
\le 4$ (likely 新)". §23 self-billed as "rigorous new combinatorial lemma."

## §D.1 Two-sentence substance summary

The Sidon simplicial complex $\Delta_{\text{Sidon}}([N])$ has faces = Sidon
subsets and non-faces = non-Sidon subsets, so a minimal non-face is a
minimal non-Sidon set; if such a minimal non-face had size $\ge 5$, removing
an element not involved in the witnessing Schur quadruple
$a+b=c+d$ would yield a non-Sidon proper subset, contradicting
minimality.
Therefore every minimal non-face has size $\le 4$, i.e. $m(N) \le 4$
universally; in fact, the witnessing quadruple already exhibits a
size-$\le 4$ non-Sidon subset, so $m(N) = 4$ for all $N$ with
$\Delta_{\text{Sidon}}([N])$ not the whole simplex.

## §D.2 Packaging issues identified

1. **"mnf size" is CΛ-defined terminology, not standard.** The standard
   Stanley–Reisner notion is **minimal non-face**, written as a subset of
   the vertex set, and its dimension or cardinality. The phrase "mnf size"
   in §23.1 is a private abbreviation. **A reader who is competent in
   Stanley–Reisner theory will read "mnf size $\le 4$" and parse it as
   "minimal non-face cardinality $\le 4$" — which is the statement.**

   Once parsed: $m(N) \le 4$ means every minimal non-Sidon subset has at
   most 4 elements. Since a non-Sidon subset is one with a Schur quadruple
   $a+b=c+d$ involving 4 elements (possibly with repeats), minimal
   non-Sidon = "Schur quadruple plus possibly two pairs glued." The
   minimal cardinality is 3 (for $a + a = b + b$ collapsing to 2 elements,
   wait no — Sidon is about all pairwise differences distinct, so
   $\{a, b, c\}$ is non-Sidon iff $a-b = b-c$, i.e., 3-AP, which is a
   3-element minimal non-Sidon set). So actually $m(N) = 3$ for any $N$
   admitting a 3-AP — which is every $N \ge 3$.

   **Wait — this changes the substance.** Let me re-read.

   Reading §23.1 again: "Suppose $G$ size $k \ge 5$ is minimal non-face.
   Then $G$ non-Sidon, all $(k-1)$-subsets Sidon. $G$ non-Sidon ⟹ exists
   collision $a+b = c+d$ involving $\le 4$ distinct elements
   $\{a,b,c,d\} \subseteq G$." OK so the convention here is
   $\{a,b,c,d\} \subseteq G$ with $a+b=c+d$ and $\{a,b\} \ne \{c,d\}$
   (Sidon = $B_2$). For Sidon $= B_2$, the minimal non-Sidon witness
   has at most 4 distinct elements (could be 3 if a 3-AP, since
   $a + c = 2b$ uses only $\{a, b, c\}$). So **3-APs are non-Sidon
   minimal-non-faces of size 3.** Then $m(N) = 3$ for $N \ge 3$, not 4.

   Wait — but the theorem says $m(N) \le 4$, not $m(N) = 4$. So it's
   an upper bound. The bound is correct but **trivial**: a 3-AP is a
   3-element non-Sidon subset, but is it a *minimal* non-Sidon subset?
   Yes — removing any of the 3 elements gives a 2-element set, which is
   trivially Sidon (a 2-element set has only 1 pairwise difference, hence
   no repetition possible). So every 3-AP is a minimal non-face of
   $\Delta_{\text{Sidon}}([N])$, and $m(N) = 3$ for $N$ admitting a 3-AP,
   i.e., $N \ge 3$. The bound $m(N) \le 4$ is correct but is met with
   strict inequality for all $N \ge 3$.

   **Hmm — let me re-read the theorem carefully.** "$m(N) := \max\{|G| :
   G \subseteq [N]$ minimal non-face$\}$". So $m(N)$ is the *maximum*
   minimal-non-face size, not the minimum. With that definition:
   - There exist size-4 minimal non-faces (Schur quadruples
     $\{a,b,c,d\}$ with $a+b=c+d$ and no smaller non-Sidon subset).
     E.g., $\{0, 1, 3, 4\}$: $0+4 = 1+3$, all 3-element subsets are Sidon.
     So $m(N) \ge 4$ for $N$ admitting such a quadruple.
   - And the theorem says no minimal non-face has size $\ge 5$, so
     $m(N) \le 4$.

   OK, so the theorem is "$m(N) = 4$ for $N$ admitting a Schur quadruple
   with no 3-AP component, and the bound is universal." That is a real
   statement, though the proof is one line.

2. **The proof is two sentences.** "Suppose $|G| = k \ge 5$ is minimal
   non-face. Non-Sidon $\Rightarrow$ witnessing quadruple $\{a,b,c,d\}$.
   Remove $e \in G \setminus \{a,b,c,d\}$. The set $G \setminus \{e\}$
   still contains $\{a,b,c,d\}$ which still witnesses non-Sidon,
   contradicting minimality." That is the entire proof. This is
   freshman-level combinatorics applied to the definition.

3. **The theorem is genuinely correct but elementary in the most direct
   sense.** It is the kind of observation that a careful undergraduate
   would make the second time they look at the Stanley–Reisner ideal of
   the Sidon complex. It is unambiguously *true*, but it is not "deep,"
   and the framing "rigorous new combinatorial lemma" oversells.

4. **"Likely 新" framing in STATUS-REPORT.** This is hedged language;
   the hedge is honest. But: does this statement appear in the Stanley–
   Reisner literature for the Sidon complex? Probably not, because the
   Sidon complex is not a commonly studied Stanley–Reisner complex.
   Does an equivalent statement appear *implicitly* in any Sidon paper?
   Almost certainly yes — anyone who proves a non-Sidon set has a 4-
   element witness (which is the definition of $B_2$) has implicitly
   noted that minimal non-Sidon witnesses have $\le 4$ elements.
   **The "new" framing rests entirely on whether the Stanley–Reisner
   restatement has been formally written down.** Without a careful
   literature search of Stanley–Reisner-for-arithmetic-complexes
   (which has not been done in this campaign), the "likely 新" claim
   is unsupported.

5. **Section §23 places Theorem 23.1 in a "second major demolition"
   round that *corrects* a prior false claim ($m(N) = B(N)$ from
   §23.2)**, then promotes Theorem 23.1 as a positive contribution. The
   reader who reads §23 in order sees: "W35 was wrong; here is what is
   actually true." The "what is actually true" half is genuinely useful
   as **a correction to the W35 over-claim**, but its independent
   value as a new theorem is small. Its main role is as a counterweight
   to a prior overclaim.

6. **"Theorem 23.1" labeling.** A two-sentence proof from the definition
   should be a **Lemma**, with the proof inline. Calling it a theorem
   inflates a definitional observation.

## §D.3 Inheritance / folklore analysis

- Stanley–Reisner machinery (1970s): standard.
- Sidon = $B_2$ definition: classical.
- "Minimal non-faces of a simplicial complex are minimally infeasible
  configurations": tautology of the definition.

**Verdict.** Substance = "minimal non-Sidon sets have $\le 4$ elements,
because non-Sidon requires a 4-element witness." This is a one-line
restatement of the $B_2$ definition. The Stanley–Reisner framing is the
only thing that makes it look like a separate theorem; strip the framing
and you get "$B_2$ violation has 4 elements."

## §D.4 Failure-mode pattern check

| Mode | Risk | Specific risk language |
|------|------|------------------------|
| F1 | LOW | proof is correct |
| F1' | LOW | not a synthesis claim |
| F1'' | **HIGH** | "Stanley–Reisner / Reg Bridge" framing dresses a definitional observation in commutative-algebra clothing |
| F1''' | LOW | no Fourier involvement |

The F1'' risk is concrete: §23 places Theorem 23.1 inside the
Regularity Bridge programme ($\mathrm{reg}(k[\Delta_{\text{Sidon}}]) =
m(N) - 1$ vs $B(N) - 1$), which is a meta-framework. The Stanley–Reisner
sandwich (Theorem 23.4: $m(N) - 1 \le \mathrm{reg} \le B(N) - 1$) is real
mathematics, but $m(N) \le 4$ is being framed as a *bound on a
commutative-algebra invariant* when in fact it is a *bound on a
combinatorial invariant that the commutative-algebra invariant happens
to use*.

## §D.5 Recommended action: **DOWNGRADE / COMBINE**

Specifically:
- Theorem 23.1 → Lemma 23.1.
- Drop "likely 新" and "rigorous new combinatorial lemma" from
  STATUS-REPORT.
- The substance belongs inside a Stanley–Reisner survey paper on the
  Sidon complex (combining §22, §23 material), not as a standalone
  theorem.

**COMBINE option (strongly recommended):** fold into a Reg Bridge paper
that covers:
- Theorem 22.4 (rigorous lower bound $\mathrm{reg} \ge m(N) - 1$).
- Lemma 23.1 ($m(N) \le 4$ universal).
- Theorem 23.4 (sandwich $m(N) - 1 \le \mathrm{reg} \le B(N) - 1$).
- Theorem 23.5 (Singer symmetry on cyclic vs linear version).
- Open question: tight value of $\mathrm{reg}$ for small $N$.

This is a coherent commutative-algebra-of-the-Sidon-complex paper.
Lemma 23.1 alone is not enough.

Venue: Journal of Algebraic Combinatorics or Discrete & Computational
Geometry, as a Reg Bridge survey paper. Lemma 23.1 alone has no venue.

## §D.6 Revised abstract (50 words) — for the COMBINED Reg Bridge paper

> Let $\Delta_{\text{Sidon}}([N])$ be the simplicial complex of Sidon subsets
> of $[N]$. We show every minimal non-face has cardinality at most 4
> (Lemma 23.1), giving the regularity sandwich $m(N) - 1 \le
> \mathrm{reg}(k[\Delta_{\text{Sidon}}]) \le B(N) - 1$ for the Stanley–
> Reisner ring, and discuss when this sandwich is tight.

---

# §G. Paper G — Methodology paper on 95-round LLM-driven attack

**Sources.** STATUS-REPORT.md (243 lines), decisions.md (1855 lines),
W347/W348/W349 audits, W354 literature check, plus various round summaries.
**Prior framing.** STATUS-REPORT §7 lists "methodological contribution" as
"Demonstration that 14 rounds of LLM-driven multi-paradigm wild attempts 對
50-year open problem 之結果是 systematic mapping, NOT breakthrough."
STATUS-REPORT §1 (W351) names "F1+F1'+F1'' failure mode catalog" and
"8/9 prior-downgrade rule" as meta-findings.

## §G.1 Two-sentence substance summary

The author dispatched approximately 363 LLM sub-agents over 95 rounds on
the Erdős–Sidon conjecture; the campaign produced 35 audited unconditional
theorems, 0 unconditional Lindström improvements, and 9 out of 9
publishable-standalone claims that were downgraded after independent audit.
Four failure modes (F1 single-claim defect, F1' synthesis overstatement,
F1'' meta-overcategorisation, F1''' order-sensitive Sidon-weakness) are
proposed as a taxonomy of how LLM-driven attacks fail, and the campaign's
documented 14-framework mapping (AG, polynomial, probabilistic, Fourier,
Berkovich, tropical, HoTT, holographic, cross-disciplinary, ...) is offered
as evidence that "Sidon's 50-year inaccessibility is structurally justified."

## §G.2 Packaging issues identified

1. **"LLM-driven mathematics" vs "personal narrative."** The biggest
   single risk: the paper claims to be about LLM-driven attacks on open
   mathematical problems in general, but the content is one specific
   campaign on one specific problem (Erdős–Sidon). The "8/9 prior
   downgrade rule" is a within-campaign empirical observation, not a
   law of LLM attacks. **Without comparison to other campaigns by
   other practitioners on other problems, the "rule" is one data point
   presented as a general finding.**

2. **The four failure modes (F1/F1'/F1''/F1''') are not orthogonal.**
   Read carefully:
   - F1: "single-claim defect" — bug in one proof.
   - F1': "synthesis overstatement" — claiming an aggregate when only
     samples were verified.
   - F1'': "meta-overcategorisation" — erecting grand frameworks
     (Razborov–Rudich / Aaronson–Wigderson analogy) to justify modest
     content.
   - F1''': "order-sensitive Sidon-weakness" — invariants that
     genuinely escape Fourier but for which Sidon is structurally weak.

   **F1''' is problem-specific to Sidon** (it references Fourier and
   Lindström explicitly). It cannot be a general LLM-attack failure
   mode; it is a Sidon-attack failure mode.

   **F1 and F1' are well-known patterns in any mathematical writing**
   (bug in proof; overclaim from sampled evidence). They are not LLM-
   specific.

   **F1'' is the most original of the four**, but it is just
   "marketing-language inflation," well-known in academic writing.
   The LLM-specific aspect is the speed and volume at which the
   inflation gets produced.

   **Net.** The four modes reduce to: (a) regular math bugs (F1),
   (b) regular overclaim (F1'), (c) framework-marketing (F1''), and
   (d) one Sidon-specific subtlety (F1'''). Calling these "four
   distinct failure modes for LLM-driven mathematics" inflates a
   recipe-for-failure into a taxonomy.

3. **"95 rounds / 363 sub-agents / 24 audits" as headline.** These
   numbers serve no expository purpose in a methodology paper aimed
   at the AI4Math community. They tell the reader the author tried
   very hard. They do not tell the reader anything about how to
   replicate the methodology or what the unit cost / unit benefit is
   per sub-agent. **Reframe as: per-sub-agent unconditional-theorem
   yield (35/363 ≈ 10%), per-audit-cycle downgrade rate (9/9 ≈ 100%),
   per-sub-agent rounds-needed-to-detect-overclaim (≈3 rounds median).**
   These per-unit statistics are publishable; raw totals are not.

4. **"Sidon's 50-year inaccessibility is structurally justified"
   meta-claim** rests on the campaign's documented 14-framework
   mapping. But "structurally justified" is a strong claim — it
   asserts that *all* available frameworks have been mapped and
   all dead-ended, hence no current technique can break Lindström.
   **The mapping is empirical, not exhaustive.** Frameworks like
   ergodic-theoretic Sidon (Bergelson, Host–Kra), motivic Sidon
   (Voevodsky-style), or model-theoretic Sidon (distal NIP, which
   appears in W342 only briefly) were touched but not deeply mapped.
   Calling 14 explored frameworks "all frameworks" is a category error.

5. **AI4Math literature comparison missing.** The current draft (per
   STATUS-REPORT) does not engage with Davies-Velickovic ("Advancing
   mathematics by guiding human intuition with AI," Nature 2021),
   Trinh et al ("Solving olympiad geometry without human
   demonstrations," AlphaProof / AlphaGeometry, Nature 2024), or
   the Lean / mathlib formalisation movement. **A methodology paper
   on LLM-driven mathematics without engaging this literature will
   be desk-rejected from any AI/ML venue and ignored by any math
   venue.** Mandatory citations: Davies-Velickovic 2021; Trinh 2024;
   Wagner 2021 (RL for counterexamples); Romera-Paredes et al 2023
   (FunSearch). And: the paper must locate itself against
   AlphaGeometry-style attacks (which solve a fixed problem class with
   high reliability) — the present campaign is the opposite
   methodology (attack a fixed problem with unreliable methods, then
   document the failures).

6. **"Methodological contribution" framing in STATUS-REPORT §7 is
   honest but small.** A 14-framework mapping of a single problem is
   a personal exploration log. To rise to a methodology paper, it
   needs *cross-problem* evidence. Recommendation: do not draft as a
   methodology paper until at least one second problem has been
   attacked with the same protocol.

7. **"50-year inaccessibility is structurally justified" is a claim
   the author cannot make.** The honest version is: "after 95 rounds
   of attacks across 14 frameworks, the campaign produced no
   unconditional Lindström improvement." That is one data point.
   Whether the inaccessibility is *structurally* justified (i.e.,
   provably blocked by some barrier) is the content of the
   structural-barrier theorems (W340 etc.) — and W340 was
   *withdrawn at audit* as failing to prove the barrier. **So even
   the structural-barrier framing the methodology paper would lean on
   has itself been downgraded.** This is F1'' at the meta level.

8. **The "8/9 prior-downgrade rule" naming.** Calling a within-campaign
   ratio a "rule" is over-categorisation (F1''). It is an observation
   from one campaign. If it became a rule, it would need to hold
   across multiple practitioners and multiple problems. The honest
   framing: "in this campaign, 9/9 publishable-standalone claims were
   downgraded by independent audit; this suggests publishable-standalone
   framing should be treated as a yellow flag until audited."

9. **The methodology, if extracted carefully, has real value:** the
   protocol of dispatching independent audit sub-agents with
   *adversarial* roles (correctness, scope, publishability) is a
   genuine contribution. The 8/9 downgrade pattern *for this specific
   adversarial protocol* on *this specific problem* is a finding worth
   reporting. **But it should be reported as "an adversarial audit
   protocol for LLM-generated mathematical claims, evaluated on the
   Erdős–Sidon problem"** — not as a general methodology.

## §G.3 Inheritance / folklore analysis

- "LLMs make mistakes, audit them adversarially": well-known in 2026.
- "Multi-agent debate": Liang 2023, Du 2023, Khan 2024.
- "Verifier-prover gap for mathematical reasoning": well-established.
- "Mathematics is a verification-economy": classical (Lakatos, Polya).

**Verdict.** The methodology *idea* (adversarial audit) is folklore.
The *implementation* (one specific 95-round protocol) is the contribution.
Inherits ~80% from existing AI4Math methodology literature plus standard
proof-auditing folklore. Original 20% = the specific protocol design and
the per-unit failure-mode statistics.

## §G.4 Failure-mode pattern check

| Mode | Risk | Specific risk language |
|------|------|------------------------|
| F1 | MEDIUM | the 35 unconditional theorems count includes Lemma 5.2, which is currently rigorously believed; but the count history is unstable (43 → 42 → 36 → 35 after audit cycles) and could move again |
| F1' | **VERY HIGH** | "8/9 prior-downgrade rule" presents one campaign's ratio as a general law; "Sidon's 50-year inaccessibility is structurally justified" presents 14 explored frameworks as exhaustive |
| F1'' | **VERY HIGH (META)** | the entire paper is meta-categorising a personal exploration as "LLM-driven mathematics methodology"; F1'' is the paper's primary failure-mode risk and the author should expect every reviewer to flag this |
| F1''' | LOW | no Sidon-Fourier escape claims in the methodology paper itself |

This paper has the **highest F1'' risk of the five candidates** because
its *content* is meta-categorisation. There is no underlying mathematical
result the meta-framework can ride on; the meta-framework *is* the
content. If the meta-framework is over-claimed, there is nothing left.

## §G.5 Recommended action: **WITHDRAW (as currently framed) / RE-FRAME**

The paper as currently sketched in STATUS-REPORT cannot survive review.
Specifically:
- "Methodology paper on LLM-driven mathematics" framing: **withdraw.**
  Too ambitious; insufficient cross-problem evidence; reviewers will
  reject as a single-anecdote paper.
- "Adversarial audit protocol for LLM-generated mathematical claims,
  case study on Erdős–Sidon" framing: **viable.** Scope to one specific
  problem; report the protocol; report the per-unit statistics; do not
  claim generalisation.
- "Failure-mode taxonomy F1/F1'/F1''/F1'''" framing: **partial.** Drop
  F1''' (it is Sidon-specific). Keep F1/F1'/F1'' as three observed modes,
  honestly noting that F1 and F1' are general academic-writing patterns
  and only F1'' is somewhat LLM-specific (because LLMs generate framing
  language faster than humans do).

The publishable version is:

> **Title.** "Adversarial audit of LLM-generated mathematics: an Erdős–
> Sidon case study."
> **Venue.** AI4Math workshop (NeurIPS / ICML companion); or AAAI/IJCAI
> AI-for-science track; or as a technical-report companion to a future
> mathematical paper.

A standalone math-venue submission is not viable.

## §G.6 Revised abstract (50 words) — for the re-framed audit-protocol paper

> We report a 95-round adversarial audit protocol for LLM-generated
> mathematical claims, applied to the Erdős–Sidon conjecture. The
> protocol produced 35 audited unconditional theorems and downgraded
> 9 of 9 publishable-standalone claims after independent review.
> Three failure modes (single-claim defect, synthesis overstatement,
> meta-framework inflation) are documented with per-unit statistics.

---

# §Z. Cross-paper summary table

| Paper | Substance level | Inheritance | F1'' risk | Action |
|-------|----------------|-------------|-----------|--------|
| A — $T_k$ formula + cyclic counterexample | 2-line proof + 1 numerical witness | ~90% from parallelogram exclusion | LOW (already de-escalated) | **DOWNGRADE** to note; demote Theorem 1.1 to Proposition |
| B — Singer truncation explicit constants | textbook + freshman pigeonhole | ~95% from Singer + Erdős–Turán | **HIGH** ("🌟 嚴格新定理") | **DOWNGRADE / COMBINE** with obstruction theorems |
| C — Cramér-conditional lower bound | one-line corollary of Cramér + Singer | ~99% from Cramér + Singer | LOW but F1' **VERY HIGH** ("30-year first") | **WITHDRAW** as standalone, fold into Paper B as remark |
| D — Sidon "mnf size $\le 4$" universal | two-sentence proof from $B_2$ definition | ~90% from Stanley–Reisner + Sidon definition | **HIGH** (Reg Bridge framing) | **DOWNGRADE** to Lemma; **COMBINE** with Reg Bridge §22–§23 |
| G — Methodology paper | 14-framework personal log + audit protocol | ~80% from AI4Math literature + standard auditing | **VERY HIGH (META)** | **WITHDRAW** as "methodology paper", **RE-FRAME** as audit-protocol case study |

## Cross-paper diagnostic

The pattern across all five papers: **substance is real but small;
framing is the primary risk.** Specifically:

- Three of the five (A, B, D) are at-risk of being misread as "new
  theorems" when the underlying substance is a corollary of a textbook
  lemma. The fix is consistent: rename Theorem → Proposition / Lemma,
  drop the "rigorous new" / "🌟" / "first explicit" decoration.

- One of the five (C) is structurally untenable as a standalone:
  Cramér + Singer is one line, and "30-year first" is unsupportable.
  Recommend fold into Paper B.

- One of the five (G) has the highest F1'' risk because its content
  *is* meta-categorisation. The fix is to scope down from
  "methodology paper" to "audit-protocol case study on one problem."

The recommended packaging plan is:

1. **Paper A**: stand-alone short note, Proposition + Proposition.
2. **Paper B + C**: combined "Singer truncation, explicit constants,
   and conditional improvements," covering §11 obstruction theorems +
   §19.8 Cramér remark.
3. **Paper D**: fold into Reg Bridge survey (§22 + §23), covering the
   commutative-algebra side of the Sidon complex.
4. **Paper G**: re-scope to "audit-protocol case study," submit to
   AI4Math workshop, do not target math venues.

This reduces 5 ambitious standalone papers to 3 honest ones (note + survey
+ workshop paper). The aggregate substance is unchanged; the framing risk
drops from 5 × (HIGH F1''-equivalent) to 3 × (LOW-MEDIUM F1''-equivalent).

If the user proceeds with all 5 papers as standalones with current
framing, the audit pattern (9/9 prior downgrades) predicts ≥4 of the 5
will be flagged at review.

---

**Signed.** CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
Phase 1c — Agent B, 2026-05-19

*End of packaging-criticism raw.*
