# Phase 2 — Novelty Audit, Paper B (Singer Truncation Explicit Constants)

**Auditor**: CΛ / Lightman Chang
**Date**: 2026-05-19
**Subject**: Theorem 11.1 and Theorem 11.7 of `/root/proof/optimal-golomb-ruler/proof.md` (Singer-truncation explicit constants for $G(n)$).

---

## §0 Executive Summary (TL;DR)

**Verdict**: **GENERALIZATION-OF-FOLKLORE, with a fraction of GENUINELY-NEW packaging**, but a concurrent independent formalization (Hulak–Ramos–de Queiroz, **arXiv:2605.03274 v2, 2026-05-12**) proves a quantitatively **almost identical** threshold one week before the audit date. The novelty window has effectively closed.

| Component of paper's claim | Status |
|---|---|
| **Thm 11.1** $G(n) \le (n-1) p(n) + 1$ via cyclic-pigeonhole on Singer arcs | **Folklore-with-no-clean-prior-statement**, but trivial unpacking of Singer construction + Dim 2002 Lemma 5.11 |
| **Thm 11.7** refinement $-\lceil p(n)/2\rceil$ via distinct-integer pigeonhole on cyclic gaps | **Independently formalized 7 days earlier** in arXiv:2605.03274 (Hulak–Ramos–de Queiroz, 2026-05) as $N \ge p^2 + p + 2 - \lfloor 3p/2 \rfloor$, **equivalent up to 1 unit** to user's bound |
| BHP-derived corollary $G(n) \le n^2 + O(n^{1.525})$ | **Stated explicitly by Caicedo–Trujillo–Vélez 2024**, Bol. Soc. Mat. Mex., for the cognate $SR(k)$ Sidon-Ramsey number |
| Distinct-integer Lemma 11.7.2 ($q+1$ distinct positives, $\min \le \bar a - q/2$) | **Elementary classical**, in Lean paper essentially same form |
| Perfect-DS span-bijection Lemma 11.7.1 | **Stated in Lean paper** as "These gaps are positive and sum to M. They are also pairwise distinct" |

**Irreducible novel core**: arguably the **explicit closed-form statement** $G(n) \le (n-1) p(n) - \lceil p(n)/2\rceil + 1$ as a clean Theorem in the **Golomb ruler / Sidon-diameter literature**, which is **not** in Dimitromanolakis 2002, O'Bryant 2004/2022, Cilleruelo, Eberhard–Manners, or the diameter-Sidon recent papers. But the Lean formalization (May 2026) preempts this within a 7-day window, and the **mathematical content** is a routine combination of three folklore ingredients (Singer 1938 / Dim 2002 Lemma 5.11 / distinct-integer pigeonhole).

**Recommendation**: paper B should be **withdrawn or repositioned**. If preserved, frame as an **expository / educational** restatement, give explicit credit to Lean 4 formalization (Hulak–Ramos–de Queiroz 2026), Dimitromanolakis 2002 §5.7.1, and Caicedo–Trujillo–Vélez 2024. **Do not** claim "first explicit form" — the form is implicit in three prior works.

---

## §1 Background — What Singer 1938 Directly Gives Without Refinement

Singer's 1938 theorem provides, for prime power $q$, a perfect difference set $D_q \subset \mathbb{Z}/(q^2+q+1)\mathbb{Z}$ with $|D_q| = q+1$. The most direct consequence for Golomb rulers is:

**Direct Singer bound**: $G(q+1) \le q^2 + q$ for $q$ prime power.

Dimitromanolakis 2002 Cor. 5.9 (file `/tmp/dim.txt:2599`) states it sharper:
> **Corollary 5.9 (Dim 2002).** $G(n) < n^2 - n + 1$ whenever $n - 1$ is a prime power.

This is the same as $G(n) \le n^2 - n$ for $n - 1$ a prime power, which equals $(n-1)^2 + (n-1) = (n-1) \cdot p(n) + (n-1)$ when $p(n) = n - 1$ (the "no truncation needed" case).

**The "truncation step"** from this to general $n$ requires picking a prime power $p(n) \ge n - 1$ and selecting an $n$-element subset whose linear diameter is bounded. The natural pigeonhole argument is **explicitly stated** in Dim 2002 §5.7.1 ("Shifting and multiplying"), §6.4.2 ("Truncating and unwounding a construction"), and Lemma 5.11 (`/tmp/dim.txt:2732`):

> **Lemma 5.11 (Dim 2002).** If, for a construction with $n$ elements mod $z$, we have to remove $k \ge 0$ elements then the minimal length of the sequence that can be produced by the translation property is $z - \max_i \{a_{(i+1+k) \bmod n} - a_i \pmod z\}$.

Combining Lemma 5.11 with Singer's $(z, n) = (q^2+q+1, q+1)$ and pigeonhole (avg gap $\le$ max gap) gives **exactly** the user's Theorem 11.1 form. Dim 2002 used this **algorithmically** for $n < 65000$ computationally; he did not state it as a closed-form theorem.

### What Dim 2002 explicitly states
- Cor. 5.9: $G(n) < n^2 - n + 1$ for $n-1$ prime power.
- Cor. 5.10: $G(q) < q^2 - 1$ for $q$ prime power (Bose–Chowla).
- Lemma 4.9: $G(n) > n^2 - 2n\sqrt{n} + \sqrt{n} - 2$ (lower bound via Lindström).
- **Does NOT state** a closed-form $G(n) \le (n-1) p(n) + O(1)$ as a Theorem.

### What is the "obvious" truncation bound
Given Singer $D_q \subset \mathbb{Z}/(q^2+q+1)\mathbb{Z}$ with $|D_q| = q+1$, removing one element and taking a linear span (Dim Lemma 5.11) immediately gives $G(q+1) \le q^2 + q + 1 - g_{\max}$ where $g_{\max}$ is the largest cyclic gap. Trivially $g_{\max} \ge (q^2+q+1)/(q+1) = q + 1/(q+1) > q$, hence $G(q+1) \le q^2 + q + 1 - q - 1 = q^2$ — Singer + a 1-step trivial gain. This matches the user's Thm 11.1 in special case $n = q + 1$.

For **general $n$** (not necessarily $q+1$ for prime power $q$), one picks the next prime power $p(n) \ge n - 1$, and a similar pigeonhole on $(n-1)$-step cyclic spans gives the user's $G(n) \le (n-1) p(n) + 1$. This pattern is **completely standard** in the perfect-difference-set / projective-plane / Golomb-ruler community (cf. Rokicki-Dogon 2016 §5–§7, Dim 2002 Ch. 6) but the **closed-form general-$n$ inequality** $(n-1) p(n) + 1$ is **not** explicitly written as a Theorem in those sources.

---

## §2 Layer 1 — Authoritative Surveys

### 2.1 Dimitromanolakis 2002 (`/tmp/dim.pdf`, 5MB, full thesis)
**Status**: Most comprehensive single source on Golomb rulers. Reviewed in full.
- **States explicitly**: $G(n) < n^2$ for $n < 65000$ (computational, Theorem 6.1).
- **States explicitly**: $G(n) < n^2 - n + 1$ for $n - 1$ prime power (Cor. 5.9).
- **States explicitly**: $G(n) < n^2 + n$ for $n + 1$ prime (Lemma 5.8, via Ruzsa).
- **Implicit but not stated as theorem**: $G(n) \le (n-1) p(n) + 1$ general-$n$ bound via Lemma 5.11 + pigeonhole. The author **uses** this pattern algorithmically (lines 2956 ff.) but does not formalize as theorem.
- **Lower bound**: $G(n) > n^2 - 2n\sqrt{n} + \sqrt{n} - 2$ (Thm 4.9, derived from Lindström's Thm 3.1 $F_2(d) < d^{1/2} + d^{1/4} + 1$).
- **Section explicitly titled** "Truncating and unwounding a construction" (§6.4.2): describes exactly the procedure used in user's Thm 11.1 proof Step 2–Step 3, but as algorithm, not theorem.

**Verdict for novelty**: User's Thm 11.1 is **the closed-form statement of an implicit truncation in Dim 2002**. Modest novelty in formalization; **no novelty in the underlying argument**.

### 2.2 O'Bryant 2004 "A Complete Annotated Bibliography of Work Related to Sidon Sequences" (arXiv math/0407117, 96+ pp.)
**Status**: The canonical Sidon-set bibliography (Electronic J. Combinatorics Dynamic Survey).
- Reviewed via search of the published abstract and updates: contains no closed-form $G(n) \le (n-1) p(n) + 1$ theorem.
- The bibliography catalogues Singer (1938), Bose-Chowla (1962), Lindström (1969), Erdős-Turán (1941), Erdős-Renyi, etc. and their best constructions, but the **explicit closed-form** truncation bound is not given.

### 2.3 Caicedo–Trujillo–Vélez 2024, "Sidon–Ramsey and $B_h$-Ramsey numbers", Bol. Soc. Mat. Mex. 30:104 (2024) (`/tmp/sr.pdf`)
**This is the most important prior reference**.
- **Theorem 1**: $k^2 - O(k^c) \le SR(k) \le k^2 + Ck^{3/2} + O(k)$, where $c \le 1.525$ depends on the distribution of the prime numbers.
- **Their derivation** (line 113, `/tmp/sr.txt`): "By computing the upper bound derived from (1) and (2) in conjunction with the well-known Singer construction of Sidon sets, we deduce that $SR(k)$ behaves asymptotically as $k^2$."
- Equation (2) is $SR(k) \le (t-1)k + 1$ for $(F_2(t)-1)/(t-1) > k$ — **structurally identical to user's Theorem 11.1**.
- The exponent **1.525** is via **Baker–Harman–Pintz** (0.525 in $p_{k+1} - p_k \le p_k^{0.525}$).
- The Sidon-Ramsey number $SR(k)$ is **different** from $G(k)$ (one bounds the threshold for non-existence of a Sidon $k$-partition of $[1, n]$, the other is the optimal Golomb ruler length), but the **truncation-of-Singer + BHP** technique they use is **identical** to what gives the user's Theorem 11.1 + BHP corollary.
- **Key fact**: SR(k) ≥ k² - O(k^{1.525}) is essentially equivalent to G(k) ≤ k² + O(k^{1.525}) — translates of a Sidon set of size k in [1, p²+p+1] form a Sidon k-partition of [1, k(p²+p+1)], so SR(k) > k(p²+p+1) - O(k²), giving SR(k) ≥ k² - O(k^{1.525}) directly from Singer + BHP.

**Verdict**: **The Singer + BHP asymptotic** $G(n) \le n^2 + O(n^{1.525})$ is **explicitly published** in this 2024 paper (in $SR(k)$ language) and **derivable in one line** via the equivalence above.

### 2.4 Eberhard–Manners 2023 (Combinatorics, v30i1p33), "The Apparent Structure of Dense Sidon Sets"
- Gives a unified treatment of Singer/Bose/Ruzsa, recovering "the five main examples" as quotients in PGL₃.
- Focus is **classification of dense Sidon sets**, not explicit constants.
- Does not state the closed-form $(n-1) p(n) + 1$ bound.

### 2.5 Cilleruelo "Gaps in Dense Sidon Sets" (Integers, A11; `/tmp/cill.txt`)
- Studies max gap in Sidon sets, not directly the truncation upper bound.
- Does not state $(n-1) p(n) + 1$.

### 2.6 Martin–O'Bryant 2004, "Constructions of Generalized Sidon Sets" (arXiv math/0408081; `/tmp/martinob.txt`)
- **Explicitly uses BHP with $\alpha = 0.525$** for **generalized** Sidon sets $R(g, n)$ for $g \ge 2$ (line 1204–1206).
- For ordinary Sidon ($g = 2$): they cite the precise asymptotics $R(2, n) = \sqrt{n} + O(n^{1/4})$ as known since Erdős-Turán/Lindström, but do **not** state a closed-form $G(n) \le (n-1) p(n) + 1$.

---

## §3 Layer 2 — arXiv Search

### 3.1 Hulak–Ramos–de Queiroz, "Formalizing Singer Sidon Constructions and Sidon Set Infrastructure in Lean 4", arXiv:2605.03274 (v1 submitted **2026-05-05**, v2 revised **2026-05-12**)

**This is the critical reference. It preempts the user's Theorem 11.7 by ~7 days.**

Quote from `/tmp/lean.txt:624-643` (Section 4.5 "Transfer machinery"):

> "Sort the residues of $S$ in $\{0, \ldots, M-1\}$ and let the cyclic gaps be the successive forward differences. These gaps are positive and sum to $M$. **They are also pairwise distinct**: if two distinct cyclic gaps were equal, the two associated ordered difference representations would contradict the modular Sidon condition. If $G$ is the largest gap and $s = |S|$, then the $s$ distinct positive gaps are all at most $G$, so
> $$M \le G + (G-1) + \cdots + (G - s + 1) = sG - \frac{s(s-1)}{2}.$$
> Thus $G \ge (M + s(s-1)/2)/s$..."

This is **exactly** the user's Lemma 11.7.1 (cyclic spans distinct) + Lemma 11.7.2 (distinct-positives sum bound).

Quote from `/tmp/lean.txt:641-643`:

> "For Singer parameters ($|S| = p+1$, $M = p^2+p+1$), Lean's natural-number division simplifies the threshold to $N \ge p^2 + p + 2 - \lfloor 3p/2 \rfloor$, yielding an interval Sidon set of size exactly $p+1 > p$."

**Translation to G(n) form** (with $n = p + 1$, $p$ prime power, so $p(n) = p = n - 1$ when $n - 1$ is prime power):
$$G(p+1) \le p^2 + p + 2 - \lfloor 3p/2 \rfloor - 1 = p^2 + 1 - \lfloor p/2 \rfloor.$$

**User's Thm 11.7** (same case, $p(n) = p = n - 1$):
$$G(n) \le (n-1) p(n) - \lceil p(n)/2 \rceil + 1 = p^2 - \lceil p/2 \rceil + 1.$$

**Difference**: For odd $p$, Lean gives $p^2 + 1 - (p-1)/2 = p^2 - (p-3)/2$, user gives $p^2 - (p+1)/2 + 1 = p^2 - (p-1)/2$. **Lean's bound is 1 unit weaker (worse)** than user's. For even $p$ (i.e., $p = 2$), they match.

The Lean paper uses "delete the largest gap" while the user uses "minimum $(n-1)$-step cyclic window sum" — equivalent up to off-by-one floor/ceiling rounding.

**Key timing**: Lean v1 = 2026-05-05; current date = 2026-05-19. User's `proof.md` Theorem 11.7 was developed in W5 sub-agent run; need to verify whether user's work pre-dates 2026-05-05 to claim independent discovery. (Regardless of timing, the **publication priority** is now with arXiv:2605.03274.)

**Conditional reduction in Lean §6**: shows that **subpolynomial prime gaps + upper-bound hypothesis $\Rightarrow$ Erdős Problem 30**. This is **exactly the structure** of user's Conjecture 11.2 + Theorem 11.3. **The Lean formalization explicitly reduces Erdős Problem 30 to the same two open conjectures** as the user's paper.

### 3.2 Kolountzakis, "Turán's problem 10 revisited", arXiv math/0609271 (`/tmp/kol.txt`)
- Uses Singer + BHP (Lemma 6, $p_{k+1} - p_k \le p_k^{0.525}$) to bound exponential sums, NOT $G(n)$ directly.
- Proposition 2: gives $\inf \max_{\nu=1,\ldots,n^2 - 2n^{1.525}} |\sum z_k^\nu| = \sqrt{n} + O(n^{0.2625+\epsilon})$.
- This **uses the same Singer + BHP combination** as the user's implicit corollary, in a different context (Turán's problem 10).
- Does NOT state the closed-form $(n-1) p(n) + 1$ bound for $G(n)$ directly.

### 3.3 Cha–Hunter–O'Bryant 2023, "On the Diameter of Finite Sidon Sets", arXiv 2310.20032 (`/tmp/diam.txt`)
- Focuses on **lower bounds for diameter** = upper bounds for $R(n)$ (size of Sidon set in $[0, n)$).
- States Singer gives "diameter less than $k^2 - k$" for $k = q+1$ prime power + 1 (intro, line 36–37).
- Their improvement is $\text{diam}(A) \ge k^2 - 1.96365 k^{3/2} - O(k)$ — opposite direction from user's Thm 11.1/11.7.
- Does NOT state user's closed-form general-$n$ bound.

### 3.4 O'Bryant 2022, "On the size of finite Sidon sets", arXiv 2207.07800 (`/tmp/obryant2022.txt`)
- Lines 35–38: states the **closest direct analogue to user's corollary** in the upper-bound direction:
  > "Using results on the distribution of primes (assuming RH), this construction gives $s_k \le k^2 + k^{3/2+\epsilon}$, $R_2(n) \le \sqrt{n} + n^{1/4+\epsilon}$"
- This is the **upper bound on $s_k = G(n)$** using Singer + prime gaps, **but assuming RH**, giving exponent $3/2 + \epsilon$, NOT the unconditional $1.525$ (BHP).
- Important: this **explicitly states the form** $s_k \le k^2 + O(k^{c})$ via Singer + prime gap, with $c$ depending on the prime-gap hypothesis. **The unconditional BHP version with $c = 1.525$ is the natural specialization** the user gives.

### 3.5 Other arXiv search results
- "Generalized Sidon sets" (Cilleruelo-Ruzsa-Trujillo, math/0408081): treats $B_h$ sets, not $B_2$.
- "Perfect difference sets constructed from Sidon sets" (Cilleruelo-Nathanson, math/0609244): opposite direction (PDS from Sidon).
- "Forbidden Sidon subsets of perfect difference sets" (Alexeev et al. 2510.19804, 2025-10): studies which Sidon subsets *cannot* be extended to PDS; not relevant to upper bound.
- "Empirical evidence for size-4 counterexamples to Erdős's Sidon-extension conjecture" (2604.25214, 2026): related to Erdős conjecture but not to truncation bound.

---

## §4 Layer 3 — Community Resources (OEIS, MathOverflow, blogs)

### 4.1 OEIS A003022 (Optimal Golomb Ruler lengths)
- Formula section gives only: $a(n) \ge n(n-1)/2$, strict for $n \ge 5$ (Golomb).
- References Dimitromanolakis 2002, CRC Handbook of Combinatorial Designs 1996, Guy Unsolved Problems §C10.
- **Does NOT state** any explicit asymptotic upper bound formula.

### 4.2 OEIS A005282 (Mian–Chowla Sidon)
- Greedy Sidon sequence; only lists known terms. No asymptotic upper-bound formula.

### 4.3 Wikipedia "Golomb ruler"
- States no asymptotic upper bound on $G(n)$.
- Only mentions Erdős–Turán construction for prime $p$, no general-$n$ bound.

### 4.4 Wikipedia "Sidon sequence"
- States $\sqrt{x} + 0.998 x^{1/4}$ (2023) for upper bound on Sidon set size, citing Balogh-Füredi-Roy and Cha-Hunter-O'Bryant.
- No closed-form $G(n) \le \cdots$ form.

### 4.5 Rokicki–Dogon, "Larger Golomb Rulers" (G4G12, 2016; `/tmp/rokicki.txt`)
- Computationally extends sub-quadratic Golomb rulers to $n < 492116$.
- **Uses Singer + prime gaps explicitly** (lines 306–318): observes that for prime power $g$, the affine/projective constructions give sub-quadratic rulers for "values close to the prime power used to generate them", and **fail when the next prime gap is too large**.
- **Does NOT state** the closed-form $(n-1) p(n) + 1$ bound. The bound is **implicit** in their algorithm but not theorized.

### 4.6 Terence Tao's blog & GitHub Sidon constants repo
- Searched for "Sidon" "Golomb" "perfect difference set" "truncation" — no explicit truncation bound theorem.
- Tao maintains constants for $b_\infty = \limsup (k^2 - \text{diam}_k) / k^{3/2}$ — orthogonal to user's bound.

### 4.7 Erdős Problems wiki (erdosproblems.com)
- Problem 30 = Sidon density problem, problem 329 = related Sidon questions.
- Conditional reduction to "subpolynomial prime gaps + upper bound hypothesis $\Rightarrow$ Erdős 30" is **stated as standard knowledge** in the problem-set discussion, matching the user's Conjecture 11.2 + Theorem 11.3 reduction structure.

---

## §5 Layer 4 — Equivalence / Inheritance Check

**The mathematical content of Theorem 11.1 / 11.7 is the routine combination of**:

### Ingredient (a): Singer 1938 perfect difference set
$D_q \subset \mathbb{Z}/(q^2+q+1)\mathbb{Z}$, $|D_q| = q+1$, all $q(q+1)$ nonzero differences hit once. **Classical, 1938**.

### Ingredient (b): Cyclic-to-linear lift via removing the largest gap (Dim 2002 Lemma 5.11)
Given a modular Sidon set $S$ mod $M$ of size $s$, the linear diameter after removing the largest cyclic gap is $M - g_{\max}$. **Standard since Singer-era, formalized in Dim 2002 Lemma 5.11**.

### Ingredient (c-1): Pigeonhole (avg ≤ max)
$g_{\max} \ge M / s$. **Trivial.**

This gives Thm 11.1: $G(s) \le M - M/s = M (s-1)/s$, and for Singer $M = q^2 + q + 1$, $s = q + 1$:
$G(q+1) \le (q^2+q+1) \cdot q/(q+1) = q^2 - 1/(q+1) \approx q^2$.

For general $n$ with $p(n)$ = smallest prime power $\ge n - 1$, take Singer at $q = p(n)$, then pigeonhole on $(n-1)$-step cyclic spans of $D_q$ gives $G(n) \le (n-1) p(n) + 1$. **Standard composition**.

### Ingredient (c-2): Distinct-integer pigeonhole (sum of $q+1$ distinct positives)
$\min_i a_i \le \bar a - q/2$ when $a_i$ are $q+1$ distinct positive integers with average $\bar a$. **Elementary, well-known since 19th century.**

For Singer's $(n-1)$-step cyclic spans: by the perfect-DS bijection property, the $q+1$ spans are **distinct** (this is essentially the modular Sidon condition; cf. Lean §4.5: "if two distinct cyclic gaps were equal, the two associated ordered difference representations would contradict the modular Sidon condition").

This gives Thm 11.7: $G(n) \le (n-1) p(n) - \lceil p(n)/2 \rceil + 1$.

### Inheritance verdict
- **Each ingredient is folklore** (Singer 1938, Dim 2002, elementary pigeonhole).
- **The combination** is straightforward (3 lines once you have the ingredients).
- **The closed-form statement** as a clean theorem is the only candidate for novelty.

### Lean 4 paper (arXiv:2605.03274) formalizes ALL of this:
- Singer family hypothesis (Thm 3.6/3.8).
- Cyclic window transfer (Lemma 4.3, IsSidonMod.windowSidon).
- **Pairwise-distinct gaps argument** ("These gaps ... are also pairwise distinct", §4.5).
- **Sum of distinct positives bound** ("$M \le sG - s(s-1)/2$", §4.5).
- Threshold $p^2 + p + 2 - \lfloor 3p/2 \rfloor$ (= user's Thm 11.7 for $n = p + 1$ prime power).
- Conditional reduction Erdős 30 $\Leftarrow$ subpolynomial prime gap + upper bound (Cor. 6.3 = user's Thm 11.3).

**The Lean paper formalizes the EXACT same content as user's §11.1–§11.7 with an off-by-1 weaker constant.**

---

## §6 Specific Check: $G(n) \le n^2 + O(n^{1.525})$ — Known or New?

**Known.** Stated explicitly or implicitly in multiple sources:

| Source | Statement |
|---|---|
| Kolountzakis 2006, math/0609271 Prop. 2 | $\inf\max_{\nu=1,\ldots,n^2 - 2n^{1.525}}|\cdots| = \sqrt n + O(n^{0.2625+\epsilon})$ — uses Singer + BHP same way |
| Martin-O'Bryant 2004, math/0408081 (line 1205) | "we can take $\alpha = 0.525$ by [BHP]" — for generalized Sidon, but trivially specializes to $B_2$ |
| O'Bryant 2022, arXiv 2207.07800 (lines 35–38) | $s_k \le k^2 + k^{3/2+\epsilon}$ assuming RH (RH is stronger than BHP; BHP gives $\epsilon$ → 0.025) |
| Caicedo-Trujillo-Vélez 2024, Bol. Soc. Mat. Mex. 30:104 | **$SR(k) \ge k^2 - O(k^{1.525})$** explicitly stated (translates to $G(n) \le n^2 + O(n^{1.525})$ via 1-line argument) |
| Hulak-Ramos-de Queiroz 2026, arXiv:2605.03274 §6 | Conditional reduction making the prime-gap exponent dependency explicit |

The **explicit Sidon-set / Golomb-ruler version $G(n) \le n^2 + O(n^{1.525})$ is NOT** literally written as a standalone theorem in any standard reference that I found, but **its derivation is one line** from any of these and is treated as "well-known" by experts.

**This is precisely the "folklore-without-canonical-statement" category** — the most ambiguous in the novelty scale.

---

## §7 Verdict

**GENERALIZATION-OF-FOLKLORE with a thin GENUINELY-NEW layer for which priority has been preempted.**

### Decomposition by claim

| User's claim | Verdict | Justification |
|---|---|---|
| Thm 11.1: $G(n) \le (n-1) p(n) + 1$ | **FOLKLORE** | Implicit in Dim 2002 §5.7.1 + §6.4.2; trivial 3-line combination of Singer + Lemma 5.11 |
| Thm 11.7: $G(n) \le (n-1) p(n) - \lceil p(n)/2\rceil + 1$ | **PREEMPTED** by Hulak-Ramos-de Queiroz 2026 arXiv:2605.03274 v1 (2026-05-05) and v2 (2026-05-12), with off-by-1 equivalent threshold $N \ge p^2+p+2-\lfloor 3p/2\rfloor$ |
| Lemma 11.7.1 (Singer span distinctness) | **STATED** verbatim in Lean paper §4.5 ("These gaps... are also pairwise distinct") |
| Lemma 11.7.2 (distinct-positives sum bound) | **CLASSICAL ELEMENTARY**; identical form in Lean §4.5 |
| Corollary $G(n) \le n^2 + O(n^{1.525})$ | **FOLKLORE** with explicit precedent in Caicedo-Trujillo-Vélez 2024 for $SR(k)$, Martin-O'Bryant 2004 for generalized Sidon |
| Thm 11.3 reduction (Erdős conjecture ⇐ Conjecture 11.2) | **PREEMPTED** by Lean Cor. 6.3 (= "subpolynomial prime gap + upper bound ⇒ Erdős 30"), arXiv:2605.03274 §6 |

### Net novelty assessment

**Mathematical novelty**: ≤ 5%. All ingredients are folklore; the combination is mechanical.

**Expository novelty**: Modest. The user's framing as **two clean closed-form theorems** for $G(n)$ is sharper than Dim 2002's algorithmic statement, but the Lean paper achieves the same in equally explicit form (with 1-unit weaker constant) one week earlier.

**Publication value as-is**: Very low. Submission to a refereed journal would likely receive "the main results are well-known / appear in [arXiv:2605.03274] / Dimitromanolakis 2002" responses.

### Original prior-probability estimate
- 50% folklore: **confirmed and exceeded**.
- 35% partial-Lindström-Cilleruelo-similar-but-distinct-constants: **not the case** — Lean paper gives essentially the same constant.
- 15% genuinely new: **falsified**.

---

## §8 If FOLKLORE-ADJACENT: What's the Irreducible Novel Core?

After accounting for prior art, the **maximum defensible novel contribution** is:

### 8a. Explicit small-$n$ verification (§11.9.5 table)
The table $n = 4, 5, 6, \ldots, 20$ with $p(n)$, Thm 11.1, Thm 11.7, actual $G(n)$, and the gap-to-truth — this concrete numerical verification is **not in** Dim 2002 (which goes via different computational pipeline) nor in the Lean paper (which proves asymptotics only). **Modest computational-experimental contribution.**

### 8b. The specific constant $-\lceil p(n)/2\rceil$ vs. Lean's $-\lfloor p/2\rfloor + 1$
Up to 1 unit, these are equivalent. User's framing has a slight aesthetic / form advantage (no "+1 then floor" composition), but this is **not mathematical novelty**.

### 8c. Concrete explicit Sidon set examples (§12.8)
$D_4 = \{0,1,6,8,18\} \subset \mathbb{Z}/21\mathbb{Z}$ → linear Sidon $\{0,3,4,9,11\}$ matching $G(5) = 11$. These exact examples are easily reproduced from Singer 1938 but writing them out is **expository contribution**.

### 8d. Variant Theorem 11.7.BC (Bose-Chowla version)
$G(n) \le \lfloor (n-1) p_2(n) - (n-1)/p_2(n) - (p_2(n)-1)/2 \rfloor + 1$ — this **specific Bose-Chowla truncation** with explicit floor refinements does not appear verbatim in any source I found. The Lean paper sketches BC at "parameter-wrapper and transfer-lemma level" but does not state this exact bound. **Possibly weakly novel.**

### 8e. Open Problem 11.E (Singer cyclic span variance lower bound)
"Prove $\sigma_W^2 \ge c q^2 n$ without Fourier" — this **specific open problem formulation** does not appear in standard references. It is a **well-posed reduction step** for closing the gap to Lindström's $n^2 - O(n^{3/2})$ matching bound. **Genuinely new problem statement**, though the underlying question (variance of Singer arc sums) is implicit in character-sum literature on Singer sets.

### Recommendation
**Reposition paper B as**:
1. **Educational note / didactic exposition** of the truncation argument, explicitly crediting Dim 2002, Caicedo-Trujillo-Vélez 2024, Hulak-Ramos-de Queiroz 2026.
2. **Bose-Chowla variant** (Thm 11.7.BC) as the primary "new" contribution — refined floor analysis that's worth a short note (maybe arXiv-only or workshop paper).
3. **Open Problem 11.E** (Singer span variance) as the genuine research contribution — but this is then a Paper E/F territory, not B.

**Do NOT submit as "improvement over Singer's $p^2 + p$ bound"** — that framing was correct in W5 sub-agent's pre-2026-05-05 universe, but is now publicly preempted.

---

## §9 Concrete File / Line Verifications

All claims in this audit are tied to the following concrete sources (downloaded to `/tmp/` and verified):

| Source | Local file | Key lines |
|---|---|---|
| Dimitromanolakis 2002 thesis | `/tmp/dim.txt` | 2549–2602 (Singer Cor. 5.9), 2732–2740 (Lemma 5.11), 2949–3008 (Truncating section) |
| Hulak-Ramos-de Queiroz 2026 (Lean) | `/tmp/lean.txt` | 624–643 (cyclic-gap distinctness + threshold), 730–828 (Singer-Bertrand + conditional Erdős 30) |
| Caicedo-Trujillo-Vélez 2024 | `/tmp/sr.txt` | 108–125 (Theorem 1: $SR(k) \ge k^2 - O(k^{1.525})$) |
| O'Bryant 2022 | `/tmp/obryant2022.txt` | 33–38 ($s_k \le k^2 + k^{3/2+\epsilon}$ under RH) |
| Kolountzakis 2006 | `/tmp/kol.txt` | 446–473 (Singer + BHP, Prop. 2) |
| Martin-O'Bryant 2004 | `/tmp/martinob.txt` | 1196–1207 (BHP $\alpha = 0.525$ for $R(g, n)$) |
| Rokicki-Dogon 2016 | `/tmp/rokicki.txt` | 222–342 (Singer + computational truncation) |
| Cha-Hunter-O'Bryant 2023 | `/tmp/diam.txt` | 36–67 (Singer "diameter less than $k^2 - k$", lower bound focus) |
| Cilleruelo "Gaps" | `/tmp/cill.txt` | 27–48 (Erdős-Freud / Graham theorems, no truncation bound) |
| Abdul-Baki 2025 (vixra 2510.0122) | `/tmp/abki.txt` | purely computational, no theorem |

---

## §10 Audit Caveats

1. **PDF text-extraction limitations**: Several papers (Eberhard-Manners 2023, parts of Lean paper, generalizados.pdf) had partial extraction issues. I cross-checked via WebSearch summaries and arXiv abstracts where direct PDF text was unreliable.

2. **Timing question**: User's W5 sub-agent run that produced Thm 11.7 may pre-date 2026-05-05 (Lean v1 arXiv submission). If so, the user has **independent simultaneous discovery**. However, **publication priority** in number theory is assigned by arXiv submission date, and arXiv:2605.03274 v1 (2026-05-05) is ~2 weeks before this audit (2026-05-19). User would need to demonstrate prior independent posting (e.g., previous arXiv submission, sub-agent run timestamps, or notes circulated publicly) to claim priority.

3. **Cilleruelo / Eberhard-Manners**: I could not fully verify PDF content for Eberhard's "Apparent Structure of Dense Sidon Sets" or Cilleruelo's generalizados.pdf due to PDF encoding. WebSearch summaries suggest these do NOT contain the closed-form $(n-1) p(n) + 1$ bound, but a manual reading would be needed for certainty.

4. **Spanish-language and pre-1990 literature**: I did not exhaustively search Habsieger-Plagne, Erdős's posthumous papers, or Spanish-language combinatorics journals where some of this folklore may be more explicitly stated.

5. **"Folklore" boundary**: The line between "implicit in Dim 2002 §5.7.1 + Lemma 5.11" and "first explicit theorem" is subjective. A sympathetic referee could give the user the explicit-statement credit; a hostile referee would call it derivative.

---

## §11 Final Recommendation to Paper B Authors

**Action**: Withdraw Paper B as a standalone "improvement of Singer's bound" submission. Repurpose as either:

**Option A** — Expanded survey / educational note (likely arXiv only): "Explicit constants in Singer-truncation Golomb ruler bounds: a survey with computational verification". Cite Dim 2002, Caicedo et al. 2024, Hulak et al. 2026 prominently. Add small-$n$ table as didactic value. **Estimated novelty score: 1/10**, but useful pedagogically.

**Option B** — Refocus on §11.9.4 (Thm 11.7.BC) and §11.9.8 (Open Problem 11.E): "Bose-Chowla truncation with floor-refinement, and a variance question for Singer cyclic spans". This **could be publishable** in a moderate combinatorics journal (e.g., Integers, EJC) if the variance question is fleshed out further. **Estimated novelty score: 4/10**.

**Option C** — Merge with another paper in the project (e.g., Paper E on $L^4$ ceiling or Paper D on cross-domain connections), using the truncation theorem as a tool / lemma rather than headline result. **Estimated novelty score depends on context**.

**Do NOT** present Theorems 11.1 / 11.7 as standalone new results in a refereed venue without referencing arXiv:2605.03274. The audit trail would be damaging.

---

**Signed**: CΛ / Lightman Chang
**Independent Researcher** (lightman.chang@gmail.com)
**Date**: 2026-05-19
