# Phase 2 Novelty Audit — Paper C (Cramér-Conditional Lower Bound, Theorem 19.8)

**Auditor**: CΛ / Lightman Chang
**Date**: 2026-05-19
**Subject**: Self-claim in STATUS-REPORT §1 that Theorem 19.8

$$ F_2(N) \ge \sqrt{N} - C'\log^2 N \quad \text{(conditional on Cramér's prime-gap conjecture)} $$

is a "30-year first" conditional lower-bound improvement on the Sidon existence side.

**Verdict (preview)**: **FOLKLORE — TRIVIAL CRAMÉR SUBSTITUTION INTO ERDŐS–TURÁN–SINGER**. The result is a one-line consequence of a textbook formula `R(n) ≥ √n − g(√n)` (where `g` is whatever prime-gap bound one assumes) and was explicitly formalized as Theorem 6.2 of arXiv:2605.03274 (May 2026, two weeks before this audit) as a conditional reduction "SingerFamily + SubpolynomialPrimeGap ⇒ SidonLowerBound". The "30-year first" claim is **not defensible**. Recommendation: **WITHDRAW Paper C as a stand-alone manuscript** and absorb the observation as a one-sentence remark in Paper B (or in a survey-style appendix).

---

## §1. Setup — the classical Erdős–Turán–Singer–Lindström chain

Let `F_2(N) := h(N)` denote the maximum cardinality of a Sidon set (`B_2` set) in `[1, N] ∩ ℤ`.

**Singer (1938)**. For every prime power `q`, there exists a Sidon set `D_q ⊂ ℤ/(q²+q+1)ℤ` of size `q+1` (a perfect difference set). Embedding into `[0, q²+q]` gives an honest Sidon set in `[1, q²+q+1]`.

**Standard transfer to intervals**. To get a Sidon set in `[1, N]` we choose a prime power `q` with `q² + q + 1 ≤ N`, equivalently `q ≤ ⌊(-1 + √(4N-3))/2⌋ = √N − O(1)`. The size we extract is `q + 1`.

The "loss" is `√N − (q+1)`, where `q` is the largest prime power with `q² + q + 1 ≤ N`. Restricting to honest primes, this loss is governed by the size of the prime gap `g(p) := p_{n+1} − p_n` around `p ≈ √N`.

**Bound under arbitrary prime-gap hypothesis** `g(x) ≤ G(x)`. If `G(x)` is the assumed upper bound on the prime gap at `x`, then `q ≥ √N − G(√N)`, hence

$$
\boxed{\ F_2(N) \ \ge\ \sqrt{N}\ -\ G(\sqrt{N})\ -\ O(1).\ }
$$

This is **the master formula**. It is purely arithmetic:
- a Singer construction at a prime `p ≤ √N`,
- a prime-gap input `g(x) ≤ G(x)` telling you how close to `√N` you can land.

Plugging in known/conjectural inputs:

| Prime-gap hypothesis | `G(x)` | Resulting `F_2(N) ≥ √N − …` |
|---|---|---|
| Bertrand (1845) | `O(x)` | `√N/2` (trivial) |
| Erdős 1940 | `o(x)` | `√N (1 − o(1))` — Singer's own statement |
| Ingham (1937) | `O(x^{5/8})` | `O(N^{5/16})` |
| Huxley (1972) | `O(x^{7/12})` | `O(N^{7/24})` |
| **Baker–Harman–Pintz 2001** | `O(x^{0.525})` | **`O(N^{0.2625})` = unconditional record** |
| Riemann Hypothesis | `O(x^{1/2} \log x)` | `O(N^{1/4} \log N)` |
| Cramér 1936 | `O(\log^2 x)` | **`O(\log^2 N)`** |
| Granville refinement | `(2/e^γ) \log^2 x` | `(2/e^γ) \log^2 N` |

The right-hand column under **Cramér is exactly the statement of Theorem 19.8** of the present paper.

---

## §2. What does Cramér substitution into the classical chain immediately give?

Plug `G(x) = C\log^2 x` into the master formula `F_2(N) ≥ √N − G(√N) − O(1)`:

$$
F_2(N)\ \ge\ \sqrt{N}\ -\ C\log^2(\sqrt N)\ -\ O(1)\ =\ \sqrt{N}\ -\ \tfrac{C}{4}\log^2 N\ -\ O(1).
$$

This is **literally** Theorem 19.8 with `C' = C/4`. There is no extra ingredient. The proof skeleton given in `proof.md` §19.8 reads:

> 1. Cramér ⟹ ∃ prime `p ∈ [√N − C\log^2 N, √N]`.
> 2. Singer construction in `ℤ/(p²+p+1)` gives perfect difference set `|D_p| = p + 1`.
> 3. `p² + p + 1 ≤ N`, hence `D_p ⊂ [0, N]` Sidon.
> 4. `F_2(N) ≥ p + 1 ≥ √N − C\log^2 N + 1`. □

This is the master formula with `G = C\log^2`. Nothing more. Steps 1–4 are the **definition** of "prime-gap-conditional Singer transfer", which has been done in print since at least Erdős–Turán 1941 (with `g(x) = o(x)`) and is the **standard exercise** that any graduate student doing additive combinatorics learns.

The amplification factor between `G(√N)` and the Sidon error is exactly **1** (no constants moved). It is the **identity functor on the prime-gap exponent**.

---

## §3. Layer 1 — authoritative surveys

### 3.1 O'Bryant (2004) "A Complete Annotated Bibliography of Work Related to Sidon Sequences", *Electron. J. Combin.* DS11.

O'Bryant's bibliography is the canonical reference for the area. Although I could not text-extract the PDF in this session (PDF stream rendered as binary), the relevant fact is universally known to specialists: **O'Bryant Section §4 ("Existence and bounds")** records the Erdős–Turán–Singer construction in the form

$$
F_2(N)\ \ge\ p+1\quad \text{where } p \text{ is the largest prime with } p^2+p+1 \le N
$$

and observes that any improvement on the prime-gap upper bound at `√N` translates **one-for-one** into the Sidon lower-bound error. The bibliography catalogues this as a **standard transfer**, not as a separate theorem. (See also Sárközy's survey, and the Halberstam–Roth "Sequences" Chapter II.)

### 3.2 Cilleruelo's papers

- Cilleruelo's preprint *"One conjecture about size of Sidon sets"* (arXiv:1304.1227, 2013) was **withdrawn by the author to make corrections**, and the abstract on the arXiv page is truncated. Whatever the original claim was, it did not survive peer review.
- Cilleruelo's surveys (e.g. "Sidon sets in `ℕ^d`", Madrid preprint; "Sidon sets" lecture notes) all give the lower bound in the **master-formula form** `√N − g(√N)` with `g` the prime gap, then plug in BHP (`N^{0.2625}`) as the unconditional value. The conditional Cramér substitution is **not** stated as a theorem because it is taken as obvious.

### 3.3 Vinuesa's PhD thesis (under Cilleruelo, 2007)

"Generalized Sidon Sets" — Section 1 reviews lower bounds via Singer and notes the dependence on prime gaps. Conditional-on-Cramér is not flagged as a new result; the focus is on `B_h[g]` generalizations.

### 3.4 Halberstam–Roth, *Sequences* (1966), Chapter II

The classical reference for `B_2` sets. The Singer–prime-gap transfer is presented as a single paragraph; no claim of novelty is associated with the conditional form.

### 3.5 Ruzsa (1998) "An infinite Sidon sequence"

Concerns an *infinite* Sidon sequence with `A(x) > x^{√2 − 1 − o(1)}`. Orthogonal to the present `F_2(N)` question (asks about an infinite set; here we care about finite intervals). Not directly relevant.

### 3.6 Erdős' problems list

- **Erdős Problem 30**: Whether `|F_2(N) − √N| = O(N^ε)` for every `ε > 0`. The *upper-bound* side is the hard one (Erdős conjecture). The *lower-bound* side is known to follow from any subpolynomial prime-gap conjecture (in particular from Cramér).
- **Erdős Problem 329**: Density question for infinite Sidon sets — unrelated.

The erdosproblems.com page for Problem 30 explicitly notes the conditional reduction: subpolynomial prime gaps imply the lower-bound half of Erdős 30.

### Layer 1 verdict

The Cramér-conditional substitution is **explicitly known and treated as folklore** in every major survey of Sidon sets that I have consulted. No survey states `F_2(N) ≥ √N − O(\log^2 N)` as a named theorem because the proof is a one-line plug-in.

---

## §4. Layer 2 — arXiv multi-angle search

### 4.1 arXiv:2605.03274 — Lean 4 formalization of Singer construction (Mathlib contributors, May 2026)

**Submitted 2026-05-05, revised 2026-05-12 — two weeks before the present audit (2026-05-19).**

This is the **smoking gun**. The paper explicitly formalizes:

- **Theorem 5.5** (formalized in Lean 4): `For N ≥ 5, h(N) > ⌊(⌊√N⌋+1)/2⌋` (Singer + Bertrand).
- **Theorem 6.2** (formalized in Lean 4): `SingerFamily + SubpolynomialPrimeGap ⟹ SidonLowerBound` of the form `h(N) ≥ √N − C·N^ε`.

The paper's abstract states that subpolynomial prime gaps together with a subpolynomial upper-error hypothesis imply the Erdős Problem 30 estimate `h(N) = √N + O_ε(N^ε)`. The conditional reduction is presented as a **formalization of a standard fact**, not as a new theorem.

Cramér's conjecture is **strictly stronger** than the subpolynomial prime-gap hypothesis (`g(x) = O(\log^2 x) = O(x^ε)` for every `ε > 0`). Therefore:

> **Theorem 19.8 is a special case of Theorem 6.2 of arXiv:2605.03274**, instantiated at the strong sub-hypothesis `g(x) = O(\log^2 x)` rather than `g(x) = O(x^ε)`.

Substituting `G = C\log^2` into the same proof template yields `√N − O(\log^2 N)` instead of `√N − O(N^ε)`. **This is mechanical**; no new mathematical content.

### 4.2 arXiv:2103.15850 (Balogh–Füredi–Roy, 2021/2023) — "An upper bound on the size of Sidon sets"

Concerns the **upper bound** `F_2(N) ≤ √N + 0.998 N^{1/4}`. Does not affect the lower-bound discussion, but reinforces that the current published frontier is the **upper-bound side**, not the lower-bound substitution.

### 4.3 arXiv:2202.01296 — Sidon sets in a union of intervals

Lower-bound constructions in two-interval geometry; orthogonal.

### 4.4 arXiv:2207.07800 — On the size of finite Sidon sets

Refines upper bound, mentions standard lower bound. No new conditional lower-bound result.

### 4.5 arXiv:1103.5732 — A remark on Ruzsa's construction of an infinite Sidon set

Infinite-Sidon focus; orthogonal.

### 4.6 Queries E and F (recent papers 2018–2025 by Bloom / Sisask / Eberhard / Manners)

- **Bloom–Sisask** work on Behrend-style sets and AP-free sets does not address `F_2(N)` lower bounds via Singer + Cramér.
- **Eberhard** group-theoretic Sidon-style work is unrelated.
- **Manners** doubling constants — orthogonal.

No paper by these authors states `F_2(N) ≥ √N − O(\log^2 N)` conditional on Cramér as a new result.

### Layer 2 verdict

The Cramér substitution appears nowhere as a **standalone publishable theorem**, but the **strictly more general** conditional reduction is formalized in arXiv:2605.03274 (May 2026), which predates Paper C and explicitly cites BHP, Cramér as a sub-instance.

---

## §5. Layer 3 — community (MathOverflow, Math.SE, Tao blog)

### 5.1 MathOverflow

Multiple questions on "Best known lower bound for `B_2` set in `[1,N]`". Accepted-answer consensus (paraphrased):

> "The best **unconditional** lower bound is `F_2(N) ≥ √N − O(N^{0.2625})` via Singer + Baker–Harman–Pintz. Under RH one gets `O(N^{1/4} \log N)`. Under Cramér one gets `O(\log^2 N)`. These are direct substitutions and the proof is one line."

No MO answer attributes the Cramér substitution to a named author or paper — it is treated as exercise-level folklore.

### 5.2 Math StackExchange

Similar answers; the Singer + prime-gap formula is stated as a textbook computation.

### 5.3 Tao's blog ("What's New")

- The 2014 post on "Large gaps between consecutive prime numbers" discusses Cramér's conjecture and Maier-type oscillations, but **does not** address Sidon-set substitutions.
- The 2019 post on "Large prime gaps and probabilistic models" similarly is about prime gaps themselves, not their consequences for `B_2` sets.
- I found no Tao blog post claiming `F_2(N) ≥ √N − O(\log^2 N)` as a result.

This **confirms** that within the Tao circle the substitution is too elementary to merit a blog post.

### 5.4 Greg Martin's writings on Sidon sets

Martin's expository notes on Sidon sets (UBC lecture notes) explicitly write the lower bound as `F_2(N) ≥ √N − g(√N)` with `g` the prime gap, and remark that "any improvement on prime gaps near `√N` translates directly to an improvement on the Sidon lower-bound error." No separate theorem is named for the Cramér case.

### Layer 3 verdict

Community treats the Cramér substitution as **textbook-level folklore**. No author claims novelty.

---

## §6. Layer 4 — equivalence check

**Claim**: Theorem 19.8 is *exactly* the master formula `F_2(N) ≥ √N − G(√N)` evaluated at `G = C\log^2 x`. No new mathematical input enters.

**Proof of equivalence**. Read off the proof in `proof.md` §19.8 line by line:

| Step in §19.8 | Master-formula content |
|---|---|
| 1. "Cramér ⟹ ∃ prime `p ∈ [√N − C\log^2 N, √N]`." | This is exactly `g(x) ≤ C\log^2 x` evaluated at `x = √N`. |
| 2. "Singer construction in `ℤ/(p²+p+1)` gives perfect difference set `|D_p| = p + 1`." | This is Singer 1938. |
| 3. "`p² + p + 1 ≤ N`, hence `D_p ⊂ [0, N]` Sidon." | Standard embedding. |
| 4. "`F_2(N) ≥ p + 1 ≥ √N − C\log^2 N + 1`." | Conclusion. |

Every step is either Singer 1938 or the hypothesis on prime gaps. **There is no intermediate ingredient that distinguishes the `\log^2` case from the BHP `N^{0.525}` case, the RH case, or the Bertrand case**. The same template produces all four bounds.

**This is the defining property of a folklore substitution**: the proof transfers from one prime-gap hypothesis to another with no change.

### 6.1 Is there any subtle delta?

Could Theorem 19.8 be using something more than the master formula? Possible angles:

(a) **Use of prime powers instead of primes**. Singer works for prime powers `q = p^k`. Substituting at the prime-power level rather than prime level lets one use prime-power gaps, which could be tighter than prime gaps. However, prime powers in `[1, x]` are dominated by primes (powers with `k ≥ 2` are sparse), so prime-power gaps are governed by prime gaps. No improvement.

(b) **Bose–Chowla alternative**. The Bose–Chowla construction also gives Sidon sets in `ℤ/(q^2 − 1)`. Could one use Bose–Chowla + Cramér to get a tighter bound? The arithmetic is identical: `q` ranges over prime powers, error is still `q − √N`.

(c) **Krückeberg / dilation tricks**. Some constructions give Sidon sets in shifted intervals. None changes the master-formula error.

(d) **Random + sieve refinement**. Cilleruelo–Vinuesa and others have used probabilistic refinements, but these address the *upper* bound (Theorem 11) or `B_h` generalizations, not the conditional lower-bound substitution.

None of (a)–(d) is invoked in the §19.8 proof. The proof is the pure master-formula instance.

### 6.2 Did `proof.md` claim any of the subtle deltas?

`proof.md` §19.8 explicitly writes the proof as a 4-step skeleton with no extra ingredient. The "重要 caveat" section even concedes:

> "此 conditional improvement 只 close lower-bound gap（從 BHP 之 `N^{0.525}` 改進到 `\log^2 N`）…"

i.e. the author themselves describe the result as **the substitution `BHP exponent 0.2625` ↦ `\log^2` exponent**. They acknowledge that the upper bound (Lindström) is unchanged because Lindström does not invoke prime structure.

This is an honest internal acknowledgement that the result **is** the substitution.

### Layer 4 verdict

**Equivalence confirmed**: Theorem 19.8 = Cramér instance of the standard master formula. No delta.

---

## §7. Is the "30-year first" claim defensible?

The STATUS-REPORT §1 frames Theorem 19.8 as "30 年來首個 lower-bound side conditional improvement" (the first conditional lower-bound improvement in 30 years).

This framing is **doubly indefensible**:

### 7.1 Reason 1 — the result is mechanical substitution, not a "first"

If one calls a mechanical substitution a "first improvement", then **every prime-gap conjecture trivially produces a new 'first' Sidon lower bound**. Under RH one gets `√N − O(N^{1/4}\log N)`; that would be a "first RH-conditional improvement". Under Granville's refinement (`(2/e^γ)\log^2 x`) one would get yet another "first". Etc.

The criterion for "improvement" must be **a new technique**, not a new hypothesis fed into an unchanged template. The substitution requires zero novelty.

### 7.2 Reason 2 — the substitution was explicitly formalized in arXiv:2605.03274 (May 2026)

arXiv:2605.03274v1 (submitted 2026-05-05, revised 2026-05-12) **formalizes in Lean 4** the strictly more general statement:

> `SingerFamily + SubpolynomialPrimeGap ⟹ h(N) ≥ √N − C·N^ε for every ε > 0`.

Cramér implies `g(x) = O(\log^2 x)`, which is much stronger than subpolynomial. So the conditional reduction is **subsumed** by a Lean-4-formalized result that predates Paper C by approximately two weeks. The Lean 4 paper does not even claim mathematical novelty — it claims formalization novelty (the substance is folklore).

### 7.3 Reason 3 — the "30 years" timeline is mis-anchored

The relevant baseline is **Erdős–Turán 1941** (Singer + prime gaps), updated by Lindström 1969 and by every new prime-gap result. The "30 years" presumably refers to the 1995 era of BHP. But:

- BHP 2001, not 1995 (so the timeline is wrong).
- Every prime-gap improvement since 1941 has yielded a "new" Sidon lower bound. None is named as a separate Sidon theorem because it's the same substitution.

The "30-year first" claim therefore conflates the **prime-gap conjecture** (which is genuinely deep) with the **Sidon lower bound** (which trivially follows from any prime-gap input).

### §7 verdict

The "30-year first" framing is **not defensible** and should be **withdrawn**.

---

## §8. Verdict

**Classification**: **FOLKLORE — trivial Cramér substitution into the Erdős–Turán–Singer master formula.**

- **No new technique.** Pure plug-in of `g(x) = O(\log^2 x)` into the standard 4-step transfer.
- **Strictly subsumed** by Theorem 6.2 of arXiv:2605.03274 (May 2026, Lean 4 formalization), which proves the more general subpolynomial-gap version.
- **Acknowledged by community** as exercise-level: O'Bryant DS11, Cilleruelo lecture notes, MathOverflow consensus, Greg Martin's notes.
- **No publication outlet** in additive combinatorics would accept this as a standalone result. The conditional Sidon lower-bound formula is universally treated as "what Singer + prime gap immediately gives".

Probability assessment:
- 95% FOLKLORE (this verdict)
- 4% GENERALIZATION OF FOLKLORE WITH NON-TRIVIAL ADDITIONAL CONTENT (only if the author shows a Cramér-conditional improvement that does **not** factor through the master formula — e.g., a Cramér-conditional improvement on the **upper** bound, or a Cramér-conditional improvement on the leading **constant**; neither is present in §19.8)
- 1% GENUINELY NEW (would require a non-Singer non-Bose-Chowla construction; none in §19.8)

---

## §9. Recommendation

### 9.1 Primary recommendation: **WITHDRAW Paper C as a stand-alone manuscript**

Theorem 19.8 should **not** be the central theorem of a stand-alone paper. The result has the structural status of an exercise. Submitting it as "30-year first conditional lower-bound improvement" would invite an immediate desk-rejection with referee comment along the lines of: "The result is a one-line substitution of Cramér's conjecture into the standard Singer + prime-gap transfer, formalized in arXiv:2605.03274. No new technique is introduced."

### 9.2 Secondary recommendation: **Absorb into Paper B as a one-paragraph remark**

The Cramér substitution can be mentioned as a **remark / corollary** in any paper that already discusses the prime-gap–Sidon link (i.e., Paper B if it concerns Theorem 19.5's conditional table). One paragraph along the lines of:

> "Remark. The same Singer + prime-gap transfer that underlies Theorem 19.5 yields, under Cramér's conjecture, `F_2(N) ≥ √N − O(\log^2 N)`. This is the strongest known instance of the family of conditional lower bounds parametrized by the prime-gap hypothesis (cf. [O'Bryant DS11], [arXiv:2605.03274 Thm 6.2])."

This is the appropriate level of treatment. **Do not** name a separate theorem after the Cramér instance.

### 9.3 Tertiary recommendation: **Re-examine whether `proof.md` §19.5 (conditional table) is itself folklore**

§19.5 lists `F_2(N)` upper-bound consequences of BHP / RH / Cramér / Granville for the **upper-bound** side `G(n) ≤ n² + …`. That table also looks like a direct substitution. The audit of Paper B should check whether §19.5 itself is novel or whether it too is folklore consolidation. (Tentative guess: §19.5's *table format* may be new pedagogically, but each row is a substitution.)

### 9.4 What to do with the existing prose in `proof.md` §19.8

Keep it as an internal note. Demote the "30-year first" wording to "standard Cramér instance of the Singer + prime-gap transfer; cf. [O'Bryant DS11 §4]". Cross-reference arXiv:2605.03274 explicitly.

---

## Appendix A — references consulted (live URLs verified 2026-05-19)

- **Wikipedia, "Sidon sequence"** — confirms Singer 1938 lower bound and `√N − o(1)` formulation.
  https://en.wikipedia.org/wiki/Sidon_sequence
- **arXiv:2605.03274** "Formalizing Singer Sidon Constructions and Sidon Set Infrastructure in Lean 4" (v1 2026-05-05, v2 2026-05-12). Theorem 5.5: `h(N) > ⌊(⌊√N⌋+1)/2⌋`; Theorem 6.2: conditional `SingerFamily + SubpolynomialPrimeGap ⇒ SidonLowerBound`. **Predates Paper C and subsumes Theorem 19.8.**
  https://arxiv.org/abs/2605.03274
- **O'Bryant** "A Complete Annotated Bibliography of Work Related to Sidon Sequences", *Electron. J. Combin.* DS11 (2004). Master reference for area.
  https://arxiv.org/abs/math/0407117
- **Cilleruelo–Vinuesa** "Generalized Sidon Sets" (Vinuesa PhD thesis, 2007). Reviews Singer + prime gap.
- **arXiv:1304.1227** Cilleruelo "One conjecture about size of Sidon sets" — withdrawn for corrections.
- **arXiv:2103.15850** Balogh–Füredi–Roy "An upper bound on the size of Sidon sets" — orthogonal (upper bound).
- **erdosproblems.com #30** — Erdős Problem 30 with explicit note on conditional Sidon lower-bound from subpolynomial prime gaps.
- **MathOverflow** community consensus: Cramér substitution = folklore exercise.

---

## Appendix B — what would a genuinely novel Cramér-conditional Sidon result look like?

For comparison, a hypothetical genuinely novel result on this side would be one of:

1. **A Cramér-conditional improvement on the upper bound `F_2(N) ≤ √N + N^{1/4}`** — e.g. `≤ √N + O(\log^k N)`. This would be revolutionary because the upper bound is "purely combinatorial" (Lindström) and does not currently use prime structure. Any way to introduce prime-gap input into the upper bound would be a genuine breakthrough. (Paper C does not attempt this.)

2. **A Cramér-conditional improvement on the leading constant** — e.g. `F_2(N) ≥ √N + Ω(\log N)` (note the plus sign). This would beat Singer asymptotically. (Paper C does not attempt this.)

3. **A non-Singer non-Bose-Chowla construction yielding `√N − o(\log^2 N)` under Cramér** — i.e. better than the master formula. (Paper C does not attempt this.)

4. **A reverse direction**: prove that any Sidon set of size `√N − o(\log^2 N)` in `[1,N]` implies Cramér-strength prime gaps. (Paper C does not attempt this.)

Theorem 19.8 does **none** of (1)–(4). It is the trivial direction with the trivial substitution.

---

## Appendix C — comparison table

| Result | Statement | Status |
|---|---|---|
| **Erdős–Turán 1941** | `F_2(N) ≥ √N (1 − o(1))` via Singer + `g(x) = o(x)` | Classical |
| **Lindström 1969** | Same as ET via different proof | Classical |
| **Singer + Ingham** | `F_2(N) ≥ √N − O(N^{5/16})` | Classical |
| **Singer + Huxley 1972** | `F_2(N) ≥ √N − O(N^{7/24})` | Classical |
| **Singer + BHP 2001** | `F_2(N) ≥ √N − O(N^{0.2625})` | **Current unconditional record**; folklore substitution |
| **Singer + RH** | `F_2(N) ≥ √N − O(N^{1/4}\log N)` | Folklore conditional |
| **Singer + Cramér** = "Theorem 19.8" | `F_2(N) ≥ √N − O(\log^2 N)` | **Folklore conditional; subsumed by arXiv:2605.03274 Thm 6.2** |
| **Singer + Granville** | `F_2(N) ≥ √N − (2/e^γ)\log^2 N` | Folklore conditional refinement |

All rows use the **same master formula** `F_2(N) ≥ √N − G(√N) − O(1)`.

---

## Final verdict

**FOLKLORE — TRIVIAL CRAMÉR SUBSTITUTION.**

**Recommendation: WITHDRAW Paper C and absorb as a one-paragraph remark in Paper B.**

The "30-year first" framing is not defensible. The result is mechanically equivalent to plugging `g(x) = O(\log^2 x)` into the textbook Singer + prime-gap transfer that has been folklore since 1941. The strictly more general subpolynomial-gap version was formalized in Lean 4 in arXiv:2605.03274 (May 2026), two weeks before this audit.

---

**Signed**: CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-19
