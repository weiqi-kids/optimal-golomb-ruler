# Phase 2 Novelty Audit — Paper I

**Paper I claim**: Lindström-Cilleruelo bound `|S| ≤ √N + N^{1/4} + 1` for Sidon sets in `[N]`
is **structurally identical** to the Weil bound for `F_q`-rational points on an affine curve
`y² = f(x)`, which is a special case of the function field Riemann Hypothesis
(Deligne 1974).

STATUS-REPORT classifies this as a 🌟 KEY meta-finding (proof.md §26.1, lines ~2973-2992).

Author: CΛ / Lightman Chang
Date: 2026-05-19

---

## §1. What does proof.md §26.1 actually claim?

Reading proof.md lines 2973-2992 carefully, the precise content of **Theorem 26.1**
breaks into a *strong* informal statement and a *weak* technical content.

### 1.1 The strong informal claim (the headline)
> "Lindström-Cilleruelo $L^4$ barrier 與 Weil bound (Riemann Hypothesis for function fields,
> Deligne 1974) 是 same square root cancellation 之 two manifestations."

This headline reads as **equivalence / structural identification**. If taken literally
it would say: the obstacle to proving `|S| ≤ √N + O(N^ε)` is *the same mathematical object*
as the obstacle to improving the Weil bound for character sums on `F_q`.

### 1.2 The actual technical content (the support)
What is *actually* derived in §26.1 is much weaker. The "proof sketch" (line 2982-2986) says:

- "14 forward rounds … all trace to character sum bounds"
- "3 reverse rounds (W45-W47) trace to same"
- "10 candidate inverse problems (W48): all reduce to Weil-type estimates"
- "Common bottleneck: square root cancellation in $\mathbb{F}_q$-character sums"

This is an **empirical observation about a 14-round attack record**: "every angle we tried
encounters a sqrt-cancellation barrier". It is **not** a derivation that Lindström's
original *upper bound* is **logically equivalent** to Weil. It is a heuristic statement
that *certain proof strategies* for improving the Lindström bound funnel through Weil-type
estimates.

The implication (line 2990) is also a careful "any sub-Lindström proof must bypass Weil":
> "Erdős conjecture 之證明 (若存在) 必須 bypass character sum / square root cancellation entirely"

This is **directional**: Lindström-as-target ⇒ Weil-as-barrier *for one class of methods*.
It is **NOT** Lindström ≡ Weil as theorems.

### 1.3 The dangerous gap between headline and support
The headline ("structurally identical", "two manifestations of same phenomenon", "= function field RH")
**over-claims** relative to the technical content (which is "all our attacks pass through
character sums"). The verdict in §6 below hinges on which version of the claim is on offer.

---

## §2. Layer 1 — Surveys & Textbooks

### 2.1 Iwaniec-Kowalski, *Analytic Number Theory* (Colloquium 53, AMS 2004)
- Chapter 11 (Sieves), Chapter 12 (Character Sums), Chapter 21 (Riemann zeta).
- No dedicated Sidon section. Sidon sets are not in the index of the AMS edition (verified
  via the AMS chapter index `https://people.math.ethz.ch/~kowalski/ik-ant-exp-sums.pdf`).
- Character-sum chapters develop Pólya-Vinogradov, Burgess, Weil-Deligne bounds, but
  do not present `√N + N^{1/4} + 1` for Sidon as a Weil application.
- **Outcome for our claim**: I-K does **not** state Lindström ≡ Weil. The two appear in
  different chapters and are *not* identified.

### 2.2 Tao-Vu, *Additive Combinatorics* (Cambridge 2006)
- Sidon / B_2 sets appear in Chapter 4 (in the context of additive energy / 4-tuples).
- Lindström's bound `√N + N^{1/4} + 1` is stated as an elementary consequence of
  counting/L^4 identity.
- The Weil bound is discussed in a separate part of the book (sum-product chapter / finite-field
  Kakeya), and is **not** stated to be equivalent to or even mechanistically the same as
  the Sidon bound.
- The proof Tao-Vu give for Lindström follows Erdős-Turán's elementary path
  (pigeonhole + Cauchy-Schwarz on representation function), **not** character sums.
- **Outcome**: not identified; treated as separate phenomena.

### 2.3 Cilleruelo, "Combinatorial problems in finite fields and Sidon sets"
(arXiv:1003.3576)
- This is exactly the kind of paper that *would* state the connection if it were folklore.
  Cilleruelo's stated goal in the abstract is the **opposite direction**:
  > "We use Sidon sets to present an elementary method to study some combinatorial
  > problems in finite fields, such as sum product estimates, solubility of some equations
  > and distribution of sequences in small intervals. We obtain classic and more recent
  > results **avoiding the use of exponential sums**, the usual tool to deal with these
  > problems."
- I.e. Cilleruelo views the Sidon-set property as a **substitute** for character-sum
  / Weil-bound arguments, not as the same thing. (URL: `arxiv.org/abs/1003.3576`)
- **Outcome**: Cilleruelo (the most relevant single expert) **does not** equate Lindström
  with Weil; he treats them as *alternative routes* to the same kind of conclusion.

### 2.4 Helfgott / Rudnev on sum-product and Weil
- Helfgott-Rudnev sum-product results use Weil-type bounds. They do **not** invoke or refer
  to the Lindström Sidon bound as equivalent.
- Sidon-set lemmas (as in Cilleruelo) appear as bypass tools, again confirming
  Sidon ↔ Weil are siblings, not the same theorem.

### 2.5 Bombieri-Pintz / Bombieri-Friedlander
- Bombieri's work on the Weil bound (Bombieri-Weil, Bombieri-Stepanov, Bombieri-Friedlander)
  contains no statement about Sidon sets or Lindström. Searches `"Bombieri" "Friedlander"
  Sidon Weil` return no Sidon-side connections.
- **Outcome**: no identification.

### 2.6 Tao's blog "The least quadratic nonresidue and the square root barrier"
(terrytao.wordpress.com/2009/08/18/...)
- This is the closest blog post to the spirit of the §26.1 claim. Tao discusses the
  Pólya-Vinogradov inequality, Weil bound, Burgess bound, and the **square root barrier**.
- The post explicitly **does not** mention Sidon sets, B_2 sequences, or Lindström.
- **Outcome**: Tao recognises the "square root barrier" as a general phenomenon, but does
  **not** lift it to a claim "Lindström = Weil".

### 2.7 Tao's tag pages for Hasse-Weil and Lang-Weil
- "The Bombieri-Stepanov proof of the Hasse-Weil bound" (2014) and "The Lang-Weil bound"
  (2012). Both purely AG-side; no Sidon-set mention.

### 2.8 Schmidt-Stepanov direct application to Sidon
- Stepanov's method gives elementary proofs of Weil-type bounds via auxiliary polynomials.
- There is **no** paper in the literature (search hits zero) titled / claiming
  "Stepanov gives the Lindström bound" or vice versa.
- **Outcome**: no published identification.

---

## §3. Layer 2 — arXiv (multi-query)

Six independent queries were run against arXiv via web search. Counts of hits stating
"Lindström = Weil" as an explicit equation/theorem: **zero**.

### Query A: `"Sidon" "Weil bound"` site:arxiv.org
Returns:
- `arXiv:2301.12878` (Forey-Fresán-Kowalski, IMRN 2024) — *constructive* direction:
  builds Sidon sets out of generalised jacobians of curves. **Does not** equate Lindström
  bound to Weil bound; uses curves to build Sidon sets, not to obstruct upper bounds.
- `arXiv:2103.04917` (Forey-Kowalski 2021, superseded) — same direction.
- `arXiv:1003.3576` (Cilleruelo) — opposite direction (see §2.3).
- `arXiv:2104.12711` (Nathanson, Bose-Chowla argument) — purely additive-combinatorial.
- `arXiv:1004.2224` (Improvements of Weil bound for Artin-Schreier curves) — no Sidon.

### Query B: `"Sidon set" "function field Riemann hypothesis"`
- `arXiv:2510.17612` "On a Conjecture of Erdős over Function Fields" — this is a *different*
  Erdős conjecture (residues as product of two primes), not Sidon.
- `arXiv:0806.0044` "The RH for function fields over finite fields" — survey, no Sidon link.
- No hit equates Lindström with function field RH.

### Query C: `"Lindström" "1969" "Weil" OR "Deligne"`
- Returns Sidon papers and Weil-bound papers separately. **Zero** hits identify the two.

### Query D: `"B_2 set" "rational points" curve`
- Returns Bose-Chowla construction papers. These use rational points to *build* Sidon sets
  (the Singer / Bose-Chowla constructions); they **do not** use Weil bound to *upper-bound* Sidon
  density at the Lindström level.

### Query E: Recent (2018-2026) Sidon + AG papers
- Forey-Fresán-Kowalski 2023/2024 (IMRN) is the only major recent paper linking Sidon and
  algebraic geometry. The link is **construction-side**: curves in their Jacobians are Sidon
  sets. The paper does **not** state that the Lindström upper bound is Weil's bound.
- `arXiv:2605.03274` (Formalising Singer-Sidon in Lean 4, 2026) — formalisation work, makes
  no Lindström ≡ Weil claim.

### Query F: Singer / Bose-Chowla + Weil — explicit
- Singer 1938: cyclic projective planes `PG(2, q)` give Sidon set of size `q + 1` in
  `Z_{q² + q + 1}`. This is the **constructive lower bound**, achieving `√N + O(1)`.
- Bose-Chowla 1962: multiplicative-structure construction. Same constructive direction.
- Neither paper makes any statement about Lindström's *upper bound*. The Lindström
  upper bound (1969) post-dates them and was proved by elementary counting, **not** by
  Weil / character-sum methods.
- Comments in subsequent literature do remark that Singer/Bose-Chowla constructions
  "use finite-field / Weil-type structure", but this is a remark about the **construction**,
  not about the **upper bound**.

### arXiv layer summary
- **Zero** papers identify Lindström upper bound with Weil bound as theorems.
- The strongest published connection is the **constructive side**: Singer, Bose-Chowla,
  Forey-Fresán-Kowalski. None of these *upper-bounds* `F(N)` via Weil.

---

## §4. Layer 3 — Community (MathOverflow, blogs, discussion)

### 4.1 MathOverflow
- `site:mathoverflow.net "Sidon" "Weil"` returns **no** MO thread that identifies Lindström
  with Weil as theorems. Several threads exist on Sidon upper bounds and on Weil bounds
  separately; none equates them.
- The closest MO atmosphere is "why is the Sidon upper bound stuck at `N^{1/4}` since 1969?"
  threads — none of these answer "because it is the Weil bound in disguise".

### 4.2 Tao's blog
- See §2.6, §2.7. The relevant posts on square root barrier and Hasse-Weil exist but
  do not mention Sidon.
- Tao's "What's new" tag pages for `hasse-weil-bound` and `lang-weil-bound` show no Sidon posts.

### 4.3 Cosmin Pohoata's blog "Sidon sets and sum-product phenomena" (2021)
- Treats Lindström's bound as elementary combinatorics. **No** connection to Weil or
  character sums made. (Web fetch confirmed.)

### 4.4 erdosproblems.com (Erdős problem 329 + discussion thread 43)
- Problem 329 asks for the asymptotics of `F(N) - √N`. Comments on the page (visible
  before 403 gating) do not state Lindström ≡ Weil.

### Community layer summary
- No public discussion in the AG / additive combinatorics communities identifies Lindström
  with Weil as theorems. The "square root barrier" is a *philosophy* that pervades both,
  but the explicit identification is not folklore in print or in posts.

---

## §5. Layer 4 — Equivalence: is this Bose-Chowla folklore?

This is the crux of the audit. Three sub-questions.

### 5.1 Is Lindström's 1969 upper bound proof itself Weil-based?
**No.** Lindström's 1969 paper "An inequality for B_2-sequences" (J. Comb. Theory 6, 211-212)
uses elementary counting:
- count pairs / quadruples in `[N]`,
- apply Cauchy-Schwarz on the representation function `r_S(d) = #{(a, b) ∈ S² : b - a = d}`,
- pigeonhole / averaging over interval translates.

Every survey (Balogh-Füredi-Roy 2021, Cilleruelo various, O'Bryant bibliography 2004,
Tao-Vu Chapter 4) describes Lindström's argument as **elementary** and does not invoke
character sums, exponential sums, or Weil's theorem.

So at the **level of proofs**, Lindström ≠ Weil. They are distinct proofs.

### 5.2 Is the *lower bound* (Singer / Bose-Chowla) Weil-folklore?
**Yes, partially.** Singer's `PG(2, q)` construction and Bose-Chowla's primitive-root
construction both *use* finite-field / projective-plane structure. The Singer perfect
difference set has size `q + 1` modulo `q² + q + 1`, giving Sidon size `√N + O(1)` where
`N = q² + q + 1`.

But the *tightness* of the Singer construction at `√N + O(1)` (matching Lindström up to the
`N^{1/4}` slack) is **not** the same statement as Weil. Singer's lower bound is `√N + O(1)`,
matching the leading `√N` but **not** explaining the upper-bound side `N^{1/4}` exponent.

So even on the lower-bound side, the "this is Weil" claim is folklore-ish for the
leading `√N`, but not for the gap-explanation that §26.1 is really after.

### 5.3 Is the claim "every attack on Sidon upper bound funnels through square root cancellation"
a folklore observation in the AG community?
**Mostly yes, but informally.**

- The "square root barrier" philosophy (Tao 2009 blog) is well-known: any method that
  estimates a sum by `O(sqrt(#terms))` via orthogonality / Cauchy-Schwarz hits the same
  conceptual ceiling. Lindström's elementary counting and Weil's character-sum bound are
  both *instances* of this philosophy.
- That every attempt to break Lindström we have tried funnels through character sums
  is a **statement about the state of attack-techniques**, not a theorem.
- Cilleruelo's whole research programme (arXiv:1003.3576) explicitly demonstrates that one
  can deduce Weil-type conclusions from Sidon-set lemmas *without* exponential sums.
  This is evidence that **Sidon and Weil are not the same theorem** — they are siblings
  with shared ancestor (the square-root-cancellation philosophy), and either can serve
  as a substitute for the other in some applications.

### 5.4 What is the precise relationship?
The honest picture, supported by the literature:

1. **Lindström upper bound** = elementary counting result, proved without character sums.
   Has been improved to `√N + 0.99703 N^{1/4}` (O'Bryant); proofs remain elementary.
2. **Weil bound** = `|Σ_x χ(f(x))| ≤ (d-1)√q` for non-trivial characters on a curve of
   degree `d`. Proved by Weil 1948 via Riemann hypothesis for function fields; Stepanov
   gave an elementary version, fully proved by Deligne 1974 in full generality.
3. **Shared ancestor**: both achieve a `sqrt(scale)` saving from `L²` orthogonality on
   a constraint-counting (Sidon) or character-sum (Weil) problem.
4. **No theorem identifies them**. Singer / Bose-Chowla constructions live in the same
   `F_q`-arithmetic world that gives Weil, but the constructions are *lower bounds*, not
   *upper-bound proofs*.

So §26.1's headline ("Lindström **is** Weil") is **stronger than the literature supports**,
but its underlying observation ("every attack we tried funnels through square-root cancellation")
is **part of the folklore philosophy** and is unsurprising to anyone working in the area.

---

## §6. Verdict

### 6.1 Three competing readings of §26.1

| Reading | What it says | Novelty | Publishability |
|---|---|---|---|
| **(A) Strong**: Lindström upper bound is *literally* a special case of Weil/Deligne | Mathematical theorem | False / not in the literature | Not publishable (false as stated) |
| **(B) Medium**: There is a structural / categorical equivalence between the obstacle to improving Lindström and the obstacle to improving Weil | Conjecture / framework | Not made explicit anywhere in the literature, but matches general AG/AC philosophy | Expository note at best |
| **(C) Weak**: "All 14 of our attack rounds funnelled through character sums; hence further attacks should try to bypass that" | Empirical observation about our attack record | Trivially true given our attack record; the *general philosophy* is folklore | Not publishable as theorem |

Reading (A) is **false** — Lindström 1969 is provably elementary, not character-sum-based.
Reading (B) is the **most charitable reading** of §26.1; it would need to be carefully restated and would be at best an **expository observation**, not a theorem.
Reading (C) is what is **actually derived** in §26.1.

### 6.2 Probability estimates (calibrated against literature evidence)

| Hypothesis | Prior | Updated |
|---|---|---|
| FOLKLORE in AG community (Reading A or B is known to experts) | 70% | **65%** |
| PARTIALLY KNOWN (Reading C philosophy known; explicit identification not) | 20% | **30%** |
| GENUINELY NEW EXPLICIT STATEMENT (Reading A or B as a theorem) | 10% | **5%** |

**Net assessment**: Paper I's headline claim is **largely folklore-level** in the broader
square-root-barrier philosophy and **partially false** as a literal theorem (Lindström's
proof is elementary, not Weil-based). The strongest non-folklore content (Reading B) is
not stated as a theorem anywhere I can find, but it is unsurprising and would not be a
*publishable result* in a research journal — at most an **expository note** or **survey
remark**.

### 6.3 Comparison to Cilleruelo's published position
Cilleruelo (the world expert on Sidon sets, who died in 2016) wrote a whole paper
(arXiv:1003.3576) on Sidon-set methods as a *substitute* for exponential-sum techniques.
This is the closest the literature comes to discussing the Sidon ↔ Weil relation.
Cilleruelo's view (which is the de facto folklore among experts) is:

> Sidon set arguments and Weil character-sum arguments are **alternative tools** that
> can each derive results in the same domain. They are not the same theorem; they are
> two members of the family of "sqrt cancellation" methods.

This is **substantially weaker** than Paper I's headline "Lindström = Weil = function field RH",
and is exactly the kind of statement that Reading (B) describes.

### 6.4 Final verdict
**Paper I as currently written should NOT be submitted as a research paper.**
- Reading (A) is false.
- Reading (B) is folklore-shaped and not novel as a theorem.
- Reading (C) is empirical and not a theorem.

The 70% folklore prior is **confirmed at ~65%**, with the remainder being "the explicit
statement that *every* sub-Lindström attack must bypass character sums" — which is also
not provable as a theorem (it would require a meta-proof about all possible proof techniques,
which is not formalisable in standard mathematics).

---

## §7. If novel — how to write it?

Given the verdict, three plausible write-ups for the §26.1 material:

### 7.1 Best option: Expository note / survey article
Title suggestion: *"The square-root barrier: a unified perspective on Lindström's Sidon bound
and the Weil bound for character sums"*

Audience: graduate students / interested researchers (Notices of AMS / Bulletin of LMS).

Content:
- §1 The Lindström bound (elementary proof reproduced).
- §2 The Weil bound (standard treatment, citing Iwaniec-Kowalski Ch. 11).
- §3 Both bounds as instances of "sqrt cancellation via L²" — the **shared structure**, not
  identity.
- §4 Singer / Bose-Chowla constructions exhibit `√N` lower-bound matching Lindström leading
  term, and use the same `F_q`-arithmetic that gives Weil — making the lower bound a folklore
  AG-construction.
- §5 Open: can Erdős's conjecture `F(N) = √N + O(N^ε)` be proved by methods *outside* the
  sqrt-cancellation paradigm?

Novelty value: ~3/10 (expository, not a research result).
Publishability: medium-low (would need to be unusually well-written to find a home).

### 7.2 Reformulation as a *conditional* lower-bound on technique
Title suggestion: *"No 'L²-orthogonality' proof of `F(N) ≤ √N + O(N^{1/4 - δ})` can exist:
a structural obstruction"*

Content: define a precise class of "L²-orthogonality methods" (Cauchy-Schwarz on a
representation function, character-sum estimates with Weil-type input, etc.), prove a
formal theorem that *no method in this class* can break `N^{1/4}`.

Novelty value: ~5/10 (would be a real theorem if cleanly stated).
Difficulty: high — formalising "L²-orthogonality method" rigorously is hard.
Publishability: medium, if the formalisation works.

### 7.3 Hard pass / fold into a broader Erdős conjecture review
Most realistic: the §26.1 content survives only as a **paragraph or two in a broader
paper** (e.g., the round-by-round attack record paper, or the Conj W336-D
turnpike-uniqueness paper). Not a paper on its own.

---

## §8. Recommendation to user

**DO NOT** submit "Lindström = Weil = function field RH" as a standalone Paper I.

The strongest version of the §26.1 claim that survives literature audit is:
> *"Lindström's `√N + N^{1/4} + 1` bound and the Weil bound for character sums on `F_q`
> are both instances of square-root cancellation; the constructive lower bound (Singer 1938
> / Bose-Chowla 1962) does use `F_q`-arithmetic that underlies Weil's theorem, but
> Lindström's upper-bound proof (1969) is elementary and not character-sum-based.
> Every attack on `N^{1/4}` we have tried funnels through L²-orthogonality / character-sum
> estimates."*

This is **observation** + **literature review** + **attack record**, not a theorem.
At best a section in a longer paper on the *attack-space mapping* (which would be a more
honest publishable contribution: "16 rounds of attacks on Erdős's Sidon conjecture, all
failing at the sqrt-cancellation barrier, with a meta-theoretic discussion of why").

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-19

## References (URLs verified during this audit)

- Forey-Fresán-Kowalski, *Sidon sets in algebraic geometry*, arXiv:2301.12878, IMRN 2024 — constructive side
- Forey-Kowalski, *Algebraic curves in their Jacobian are Sidon sets*, arXiv:2103.04917 (superseded)
- Cilleruelo, *Combinatorial problems in finite fields and Sidon sets*, arXiv:1003.3576 — Sidon as substitute for exp sums
- Nathanson, *The Bose-Chowla argument for Sidon sets*, arXiv:2104.12711
- Balogh-Füredi-Roy, *An upper bound on the size of Sidon sets*, arXiv:2103.15850 — elementary proof
- Tao 2009, *The least quadratic nonresidue, and the square root barrier* — square-root philosophy
- Tao tag `hasse-weil-bound` — no Sidon mention
- Pohoata 2021, *Sidon sets and sum-product phenomena* — no Weil link in blog
- O'Bryant 2004, *A complete annotated bibliography on Sidon sequences*, arXiv:math/0407117
- Lindström 1969, *An inequality for B_2-sequences*, J. Comb. Theory 6, 211-212 — elementary
- Iwaniec-Kowalski, *Analytic Number Theory*, AMS Colloq. 53 (2004) — no Lindström=Weil
- erdosproblems.com tag `Sidon sets`, problem 329 — no Sidon=Weil claim
- Kowalski, *Introduction to Additive Combinatorics* (Oct 2025 notes) — no explicit identification
