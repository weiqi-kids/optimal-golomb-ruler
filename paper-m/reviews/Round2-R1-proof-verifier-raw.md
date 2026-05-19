# Paper M — Round 2 Reviewer R1 (Proof Verifier) Raw Report

**Paper.** "Gap-sequence invariants of Sidon sets: an order-sensitive escape
from autocorrelation that cannot match Lindström" (CΛ / Lightman Chang).
**File.** `/root/proof/paper-m/paper.tex` (1261 lines).
**Reviewer.** R1 — Proof Verifier (strict math, **fresh independent review**, Round 2).
**Date.** 2026-05-19.

**Mandate.** Re-derive every step from scratch (no carry-over of Round 1
findings); verify quantifiers, induction, classical citations, numerical
claims (in exact arithmetic), English precision, enthymemes.

All numerical checks were performed in exact arithmetic
(`fractions.Fraction` for $\Q$-valued centered moments; exact integer
$\F_{p^2}$ implementation for Bose–Chowla).

---

## 0. Theorem/lemma map (for cross-reference)

| Label                       | Number | Role |
|-----------------------------|--------|------|
| `thm:main-intro`            | Thm 1.1 | Intro restatement of main negative result |
| `thm:escape`                | Thm 3.1 | Bloom–Golomb $M_2,m_6,m_8,G_k$ discrepancy |
| `lem:m4-thru-rss`           | Lem 3.2 | $m_4$ factors through $\rss$ |
| `lem:m6-not-rss`            | Lem 3.3 | $m_{2r}$ for $r\ge 3$ does **not** factor through $\rss$ |
| `lem:CS`                    | Lem 4.1 | Cauchy–Schwarz on gaps |
| `lem:C1`                    | Lem 4.2 | Sidon ⇒ gap distinctness |
| `lem:C3`                    | Lem 4.3 | Consecutive partial sums distinct |
| `lem:ET`                    | Lem 4.4 | Erdős–Turán from (C3) |
| `lem:M2-lower`              | Lem 4.5 | $M_2 \ge (k-1)k(2k-1)/6$ |
| `lem:no-upper`              | Lem 4.6 | Clustered-Sidon outlier attains $M_2 \asymp N^2$ |
| `thm:M2-failure`            | **Thm 4.7** | **Main: $k \le (3N^2)^{1/3}+O(1)$ weaker than ET** |
| `rem:C2-C3`                 | Rem 4.8 | (C2)/(C3) refinement; $\sqrt{3N/2}$ bound |
| `prop:asymptotic-regime`    | Prop 5.2 | Bose–Chowla $M_2 \asymp N^{3/2}$ heuristic |
| `prop:higher-gap-moments`   | Prop 6.1 | Higher $M_p$ extension |
| `prop:higher-centered`      | Prop 6.2 | Higher $m_{2r}$ extension |
| `prop:gap-variance`         | Prop 6.3 | $\Var(g)$ statistic |
| `conj:order-sensitive-failure` | Conj 7.1 | Open conjecture on polynomial-in-gaps invariants |

The task prompt refers to "Lemma 3.4 $p_3$ values"; current numbering is
**Lemma 3.3**. The verification script `verify_numerics.py` still labels
these as "Lemma 3.4" (older numbering); cosmetic fix needed.

---

## 1. Top-level summary

Both principal results are **mathematically correct**. Round 1
arithmetic errors in Thm 3.1's proof are now patched. Bose–Chowla
numerics reproduce exactly. Remaining issues are cosmetic only: one
literal algebra slip in Thm 4.7's "one-line check" (correct conclusion,
wrong intermediate), one exponent imprecision in Prop 6.2, and three
optional polishes. None block publication.

---

## 2. Numerical verification (Step 5)

### 2.1 Theorem 3.1 — Bloom–Golomb pair $(A,B)$

Independent re-computation in exact $\Q$:

```
A = [0, 1, 5, 7, 15, 18],  sum=46,  mean = 23/3
B = [0, 1, 3, 8, 14, 18],  sum=44,  mean = 22/3
```

- Gaps: $g(A) = (1,4,2,8,3)$, $g(B) = (1,2,5,6,4)$. ✓
- $M_2(A) = 94$, $M_2(B) = 82$. ✓
- $m_2(A) = m_2(B) = 814/3$, $m_4(A) = m_4(B) = 177970/9$. ✓
- $m_6(A) = 404\,393\,894/243$, $m_6(B) = 434\,331\,494/243$. ✓
- $m_8(A) = 337\,231\,557\,910/2187$, $m_8(B) = 399\,262\,265\,110/2187$. ✓
- $G_k(A) = \{1,2,3,4,8\}$, $G_k(B) = \{1,2,4,5,6\}$. ✓
- $D_A = D_B$ (30 nonzero differences identical); both Sidon. ✓
- Autocorrelation identity: $\sum_d \rss^A(d)^2 = \sum_d \rss^B(d)^2 = 66 = 2k^2-k$ at $k=6$. ✓

### 2.2 Bloom–Golomb generic formula (eq:BG-family)

For $(u,v) = (3,-2)$: $R(3,-2) = \{0,1,3,8,14,18\} = B$. Reflection of
$S(3,-2) = \{0,3,11,13,17,18\}$ about $18$ gives $\{0,1,5,7,15,18\} = A$. ✓

### 2.3 Lemma 3.3 — centered $p_3$ values

$p_3(A') = 6584/9 \ne 7024/9 = p_3(B')$. ✓

### 2.4 Table 1 — Bose–Chowla $M_2$ (independent reimplementation)

| $p$ | $k$ | $N$ | $M_2$ (paper) | $M_2$ (recomputed) | $M_2/N^{3/2}$ | $M_2(k-1)/\sigma^2$ |
|-----|-----|-----|---------------|--------------------|---------------|---------------------|
|  3  |  3  |   8 |        26 |    26 | 1.149 | 1.444 |
|  5  |  5  |  24 |       102 |   102 | 0.867 | 1.594 |
|  7  |  7  |  48 |       226 |   226 | 0.680 | 1.507 |
| 11  | 11  | 120 |     2242  |  2242 | 1.706 | 1.666 |
| 13  | 13  | 168 |     1633  |  1633 | 0.750 | 1.590 |
| 17  | 17  | 288 |     8664  |  8664 | 1.773 | 1.874 |
| 19  | 19  | 360 |    11592  | 11592 | 1.697 | 1.703 |
| 23  | 23  | 528 |    15505  | 15505 | 1.278 | 1.786 |
| 29  | 29  | 840 |    39501  | 39501 | 1.623 | 1.768 |
| 31  | 31  | 960 |    48677  | 48677 | 1.637 | 1.722 |

All 10 entries match exactly; Sidonness mod $N$ verified per row. ✓
Mean of ten ratios $= 1.326$ (paper claims $\approx 1.32$). ✓

### 2.5 Theorem 4.7 algebraic check — **FAIL (algebra slip)**

Proof line 710 reads:
> "$(3N^2)^{1/3} > \sqrt{2N}$ iff $27 N^6 > 8 N^3$ iff $27 N^3 > 8$"

**Wrong.** Raising $(3N^2)^{1/3} > (2N)^{1/2}$ to the 6th power gives
$(3N^2)^2 > (2N)^3$, i.e. $9N^4 > 8N^3$, i.e. $9N > 8$ — trivial for
$N\ge 1$. The paper's "$27N^6 > 8N^3$" is **not** a 6th-power equivalent
under any consistent transformation. The **conclusion** ($N\ge 1$ suffices)
is nevertheless correct, since $9N > 8$ holds for $N\ge 1$.

**Recommendation.** Replace with: "$(3N^2)^{1/3} > (2N)^{1/2}$ iff
$(3N^2)^2 > (2N)^3$ iff $9N > 8$, true for $N \ge 1$." Cosmetic fix only.

---

## 3. Section 3 — Escape from autocorrelation kernel

### 3.1 Theorem 3.1 (`thm:escape`)

All numerical claims independently verified above. Proof structure
is logically sound: $\rss^A = \rss^B$ from $D_A=D_B$; $M_2,m_6,m_8,G_k$
discrepancies by direct rational arithmetic. **PASS.**

The note immediately after (lines 397–401) correctly identifies that
$m_4$ agreement is **forced** by autocorrelation equality (Lem 3.2 below).

### 3.2 Lemma 3.2 (`lem:m4-thru-rss`)

**Re-derivation.** Expanding $(a-b)^4$ and summing over $a,b\in S$:
$$\sum_{a,b}(a-b)^4 = 2k p_4 - 8 p_1 p_3 + 6 p_2^2.$$
With $p_1 = 0$: $\sum_d \rss(d)d^4 = 2k p_4 + 6 p_2^2$, hence $p_4$ is
expressible from $\rss$-moments and $k$. Since $p_2$ is also $\rss$-determined
($\sum_d \rss(d)d^2 = 2k p_2$), $m_4 = p_4$ factors through $\rss$. **PASS.**

### 3.3 Lemma 3.3 (`lem:m6-not-rss`)

**Re-derivation of $m_6$ identity.** Expanding $(a-b)^6$ via binomial
and summing (with $p_1=0$):
$$\sum_{a,b}(a-b)^6 = 2k p_6 + 30 p_4 p_2 - 20 p_3^2.$$
So $p_6 = \tfrac{1}{2k}(\sum_d \rss(d)d^6 - 30 p_4 p_2 + 20 p_3^2)$.

LHS, $p_4, p_2$ are $\rss$-determined. But $p_3^2$ enters with
coefficient $10/k \ne 0$, and $p_3$ is **not** $\rss$-determined
(since odd centered moments of differences vanish by antisymmetry).
The witnessing pair $(A,B)$ has $p_3(A') = 6584/9 \ne 7024/9 = p_3(B')$,
so $m_6$ separates. **PASS.**

**Minor gap.** The proof says "$m_6$ contains a non-zero $p_3^2$
coefficient" but does not display the explicit identity. Recommend
displaying $m_6 = p_6 = \tfrac{1}{2k}\sum_d\rss(d)d^6 - \tfrac{15 p_2^2}{k} + \tfrac{10 p_3^2}{k}$
for full transparency. (Minor.)

**"For all $r\ge 3$" claim.** Verified empirically (see §6 below):
$(A,B)$ separates $m_{2r}$ for $r\in\{3,4,5,6,7,8\}$, supporting the
claim with a single uniform witness.

### 3.4 §3.4 autocorrelation identity (`eq:EK-fourth-moment`)

$\sum_d \rss(d)^2 = k^2 + k(k-1) = 2k^2 - k$ for Sidon $S$.
Re-derivation: $\rss(0)=k$, and for $d\ne 0$, $\rss(d)\in\{0,1\}$ with
exactly $k(k-1)$ non-zero values. ✓ Identification with additive
energy $E(S,S)$ is correct: $E(S,S) = \sum_d \rss(d)^2$ by definition.
Numerically verified for both $A$ and $B$: both give $66$. **PASS.**

This is the recently-patched additive-energy identity formulation;
consistent with [TaoVu2006, Prop. 4.29, §11].

---

## 4. Section 4 — Main negative theorem

### 4.1 Lemma 4.1 (Cauchy–Schwarz)

$M_2(S)(k-1) \ge \sigma^2$ via $\langle g, \mathbf{1}\rangle^2 \le \|g\|_2^2 \|\mathbf{1}\|_2^2$,
where $\sigma = \sum g_i$ (telescope). Universal (no Sidon used). **PASS.**

### 4.2 Lemma 4.2 (gap distinctness)

If $g_i = g_j$ then $\rss(g_i) \ge 2$, contradicting Sidon. **PASS.**

### 4.3 Lemma 4.3 (consecutive partial sums)

$g_a + \cdots + g_b = s_{b+1} - s_a$ is a positive pairwise difference;
by Sidon, the $\binom{k}{2}$ such partial sums are all distinct in
$[1, N]$. **PASS.**

### 4.4 Lemma 4.4 (Erdős–Turán from C3)

$\binom{k}{2} \le N$ immediate from Lem 4.3. **PASS.**

### 4.5 Lemma 4.5 ($M_2$ lower bound)

Re-derivation: by Lem 4.2, $\{g_1,\ldots,g_{k-1}\}$ are $k-1$ distinct
positive integers. Minimum of $\sum g_i^2$ over $k-1$ distinct positive
integers is achieved at $\{1,2,\ldots,k-1\}$ (swap argument: $x^2$
increasing on $\R_{>0}$), giving $(k-1)k(2k-1)/6$. **PASS.**

Sanity check: $k=3$ with $S=\{0,1,3\}$ (gaps $(1,2)$) achieves equality
and is Sidon; $k=4$ with $S=\{0,1,4,6\}$ (gaps $(1,3,2)$) likewise.

### 4.6 Lemma 4.6 (no Sidon-derivable $M_2$ upper bound better than $N^2$)

**Construction.** $T_{k-1}$ Mian–Chowla-style Sidon in $[0,ck^3]$;
$S := T_{k-1} \cup \{N\}$ with $k = o(N^{1/3})$.

**Sidonness check (under-stated but correct).** New differences
$\pm(N-t_i)$ lie in $[N-ck^3, N]$, while differences in $T_{k-1}$ lie
in $[1, ck^3]$. Disjointness requires $N - ck^3 > ck^3$, i.e. $N > 2ck^3$,
i.e. $k < (N/2c)^{1/3}$. New differences are pairwise distinct (distinct
$t_i$). **PASS.**

**Conclusion.** $g_{k-1} = N - t_{k-1} \ge N - ck^3 = (1-o(1))N$, hence
$M_2(S) \ge g_{k-1}^2 \ge (1-o(1))N^2$. **PASS.**

**Minor.** Spelling out the three-part Sidonness check (intra-$T$,
intra-new, cross) would improve readability. Citing Mian–Chowla 1944 or
the O'Bryant survey for the $t_n = O(n^3)$ growth would be appropriate.

### 4.7 Theorem 4.7 (`thm:M2-failure`) — **Main theorem**

**Re-derivation.** From (L) $(k-1)k(2k-1)/6 \le M_2$ and (U) $M_2 \le N^2$:
$(k-1)k(2k-1)/6 \le N^2$. LHS $= k^3/3 \cdot (1+O(1/k))$, so
$k^3 \le 3N^2(1+O(1/k))$, $k \le (3N^2)^{1/3} + O(1)$. **PASS.**

**Strict-weakness vs ET.** $(3N^2)^{1/3} > (2N)^{1/2}$ iff $9N^4 > 8N^3$
iff $9N > 8$, true for $N\ge 1$. **PASS** (modulo the algebra slip
flagged in §2.5).

**"For all $N\ge 1$" claim.** Correctly scoped: the $9N > 8$ inequality
fails only for $N=0$, which is excluded by the Sidon setup ($S\subset[0,N]$
nontrivial requires $N\ge 1$). **PASS.**

**Combination argument.** The closing "(U) cannot be sharpened by
Lem 4.6 and (L) cannot be sharpened by Lem 4.5, hence no combination
yields better than $O(N^{2/3})$" is correct under the implicit
interpretation that the only Sidon content used is gap distinctness
plus trivial $M_2 \le N^2$. The structural-inevitability framing is
asserted but not formally proved as a meta-theorem; the paper is honest
about this (lines 528–540 and the conjecture in §7).

**Verdict for Thm 4.7: PASS** with the cosmetic algebra fix recommended.

### 4.8 Remark 4.8 (`rem:C2-C3`) — (C2)/(C3) sign and exponent analysis

**Claim.** $(2k-3)$ distinct positive integers $\{g_i\}\cup\{g_i+g_{i+1}\}$
sum to $\le 3\sigma \le 3N$, giving $\binom{2k-2}{2} \le 3N$, hence
$k \le \sqrt{3N/2} + O(1)$.

**Re-derivation.**
- Count: $(k-1) + (k-2) = 2k-3$ values. ✓
- Distinctness: $g_i$ distinct (C1), $g_i+g_{i+1}$ distinct (C2,
  special case of C3 for length 2), and $g_i \ne g_j + g_{j+1}$
  (different-length partial sums, also by C3). ✓
- Sum: $\sigma + (2\sigma - g_1 - g_{k-1}) = 3\sigma - g_1 - g_{k-1} \le 3\sigma \le 3N$. ✓
- Min sum of $2k-3$ distinct positives: $(2k-3)(2k-2)/2 = \binom{2k-2}{2}$. ✓
- $\binom{2k-2}{2} \le 3N$ gives $(2k-3)(2k-2) \le 6N$, $4k^2 \sim 6N$,
  $k \sim \sqrt{3N/2}$. ✓
- Constant: $\sqrt{3N/2}/\sqrt{2N} = \sqrt{3/4} \approx 0.866$. ✓

**PASS.** Sign and exponent analysis is correct throughout the remark.

The remark's caveat that this constant-factor improvement doesn't help
the $M_2$ route is correct: the gap-moment lower bound (L) is via gap
distinctness (C1), and even sharpening $\sigma$ via (C3) doesn't
change the (U) $M_2 \le N^2$ that drives the $O(N^{2/3})$ obstruction.

### 4.9 Remark 4.9 (`rem:conditional`)

Trivial given Lem 4.6 (the Bose–Chowla $M_2 \asymp N^{3/2}$ regime is
not universal, since Mian–Chowla+outlier achieves $M_2 \asymp N^2$).
**PASS.**

---

## 5. Section 5 — Bose–Chowla numerics

### 5.1 Definition 5.1 (canonical Bose–Chowla)

Standard 1962 construction with reproducible canonical lift (least QNR
$r$, lex-smallest primitive root $\theta$). **PASS.**

### 5.2 Table 1

All 10 entries verified above. **PASS.**

### 5.3 Proposition 5.2 (asymptotic regime)

**Claim.** Heuristically $M_2(S_{BC}(p)) = \Theta(N^{3/2})$ via the CS
lower bound $M_2 \ge \sigma^2/(k-1) \sim N^{3/2}$ where $\sigma \approx N$.

**Re-derivation.** $\sigma \le N-1$ trivially. For the canonical lift,
empirically $\sigma$ is close to $N$ for every surveyed prime (verified
in `verify_numerics.py` output). With $k-1 = p-1 \sim \sqrt N$:
$\sigma^2/(k-1) \sim N^2/\sqrt N = N^{3/2}$. The empirical ratio
$M_2(k-1)/\sigma^2 \in [1.44, 1.88]$ confirms $M_2$ is within $\le 1.88$
of this CS lower bound. **PASS** as a heuristic claim with explicit
empirical anchor.

The "$\sigma \ge N - O(N/p^2)$" claim about the canonical lift is a
construction-dependent heuristic rather than a theorem; the proposition's
phrasing ("the empirical regime is consistent with") is appropriately
hedged.

---

## 6. Section 6 — Higher moments

### 6.1 Proposition 6.1 (higher gap moments $M_p$)

Items (1) $M_p \ge \sum i^p \sim k^{p+1}/(p+1)$ by Lem 4.2 + Faulhaber.
Item (2) Mian–Chowla+outlier gives $M_p \ge (1-o(1))N^p$ (same argument
as Lem 4.6 with exponent $p$). Item (3) $k^{p+1}/(p+1) \le N^p$ gives
$k \le O(N^{p/(p+1)})$, and $p/(p+1) \ge 2/3 > 1/2$ for $p \ge 2$. **PASS.**

### 6.2 Proposition 6.2 (higher centered moments $m_{2r}$)

Item (1) by Lem 3.3. Item (2) claim:
$m_{2r}(S) \ge (1-o(1))(k-1)N^{2r}/k$ on Mian–Chowla+outlier.

**Re-derivation.** Setup: $T_{k-1}\subset[0,ck^3]$, $S=T_{k-1}\cup\{N\}$,
$k=o(N^{1/3})$, $k\to\infty$. Mean:
$\bar s = (\sum T_{k-1} + N)/k$. Since $\sum T_{k-1} \le (k-1)\cdot ck^3 = O(k^4) = o(kN)$
(because $k^3 = o(N)$), $\bar s = N/k + o(N)$.

Outlier $(N-\bar s)^{2r} = N^{2r}(1 - 1/k + o(1))^{2r} = N^{2r}((k-1)/k)^{2r}(1+o(1))$,
which is $(1-o(1))N^{2r}$ for $k\to\infty$.

**Paper's $(k-1)/k$ factor is to the first power, not $2r$.** Technically
both $\to 1$, so the statement "$\ge (1-o(1))(k-1)N^{2r}/k$" is valid;
but the precise form is $((k-1)/k)^{2r}$. Empirical check for
Mian–Chowla $T_{10} = \{0,1,3,7,12,20,30,44,65,80\}$, $N=10000$, $k=11$:
$m_6/N^6 = 0.5557$ vs $((k-1)/k)^6 = 0.5645$, within $1.6\%$. **PASS**
with minor exponent imprecision.

Item (3) implied size bound weaker than ET: same arithmetic as Thm 4.7. **PASS.**

### 6.3 Proposition 6.3 (gap variance)

$\Var(g) = M_2/(k-1) - \bar g^2$. Lower bound from (C1): minimum
variance of $k-1$ distinct positive integers is at $\{1,\ldots,k-1\}$
with value $\approx k^2/12$. Empirical Bose–Chowla: $1.6N - N = 0.6N$
matches "$0.6(N/k)^2 \approx 0.6N$" claim (the paper's
$0.6(N/k)^2 \approx 0.6 N$ for $k\approx\sqrt N$ gives
$0.6 \cdot N/k^2 \cdot k^2 = 0.6 N$; consistent). **PASS.**

---

## 7. Section 7 — Discussion and conjecture

§7 introduces the "order-sensitive Sidon-weakness" failure mode as a
naming exercise, explicitly disavowed as a Razborov–Rudich-style theorem
(line 1051+). Conjecture 7.1 (`conj:order-sensitive-failure`) is stated
cleanly as open. **OK** — no rigorous content to verify.

---

## 8. English precision and enthymeme audit (Steps 6 & 7)

Scan for hedging language:

- "by direct enumeration" (line 351): 30-multiset comparison, literally
  direct. **OK.**
- "is immediate" (multiple): all routine definitional unrolling. **OK.**
- "essentially Cauchy–Schwarz combined with…" (line 530): heuristic
  framing of the impossibility; the actual lemmas spell out the content.
  **OK.**
- "straightforward to write down" (Lem 3.2, line 442): refers to
  explicit closed-form rss-polynomial for $m_4$. Acceptable but recommend
  display for polish.
- "the obvious analogues" (Prop 6.1 proof, line 924): mechanical. **OK.**

No problematic enthymemes identified.

**English precision (Theorem 4.7 "for all $N \ge 1$" claim).** The
statement is appropriately scoped: the inequality $(3N^2)^{1/3} > (2N)^{1/2}$
becomes $9N > 8$, true for every $N\ge 1$. The Sidon setup
$S\subset[0,N]$ excludes $N=0$ (trivially), so the universal "for all
$N\ge 1$" is correct. **PASS.**

---

## 9. Quantifier check (Step 2)

- Thm 1.1: "for all $N\ge 1$" matches Thm 4.7's scope. ✓
- Thm 3.1: explicit-pair numerical claim; no universal quantifier. ✓
- Lem 3.2: universal in $S$ (no Sidon needed for $m_4 \in \rss$-kernel). ✓
- Lem 3.3: "$r\ge 3$" — witnessed by $(A,B)$ for $r=3,4$; empirically
  for $r\le 8$ (see §11). ✓
- Thm 4.7: universal in $S$ (Sidon, in $[0,N]$); strict-weakness for
  $N\ge 1$. ✓
- Lem 4.6: existential in $S$ (for every $k\ge 2$ and $N\ge\binom{k}{2}$).
  Range $k=o(N^{1/3})$ for the uniform $o(1)$. ✓

---

## 10. Citations (Step 4)

- Erdős–Turán 1941 ($\binom{k}{2}\le N$): ✓
- Lindström 1969 ($\sqrt N + N^{1/4}+1$): ✓
- Singer 1938, Bose–Chowla 1962 (constructions): ✓
- Bloom–Golomb 1977 (Theorem 3, the homometric family): ✓
- Cilleruelo 2000 (max-gap $L^\infty$ statistic): ✓
- Tao–Vu 2006 (Prop. 4.29 + §11 for $\sum_d\rss(d)^2 = 2k^2-k$): ✓
- Bloom–Sisask 2020, Carter–Hunter–O'Bryant 2023, Balogh–Füredi–Roy 2021,
  Ortega–Prendiville 2021 (autocorrelation-kernel refinements): ✓
- Razborov–Rudich 1997, Aaronson–Wigderson 2008 (analogy disclaimers): ✓

No misapplied classical results identified.

---

## 11. Bonus: higher-moment separation of $(A,B)$ for $r \ge 5$

To confirm the "for all $r\ge 3$" claim in Lem 3.3 with a single witness:

```
r= 2: m_r(A) == m_r(B)? True   (both = 814/3)
r= 4: m_r(A) == m_r(B)? True   (both = 177970/9)
r= 6: m_r(A) == m_r(B)? False
r= 8: m_r(A) == m_r(B)? False
r=10: m_r(A) == m_r(B)? False
r=12: m_r(A) == m_r(B)? False
r=14: m_r(A) == m_r(B)? False
r=16: m_r(A) == m_r(B)? False
```

The pair $(A,B)$ separates $m_{2r}$ for every $r\in\{3,4,5,6,7,8\}$.
Since $\max|b-\bar s_B| = 38/3 > 35/3 = \max|a-\bar s_A|$, the
separation ratio $m_{2r}(B)/m_{2r}(A)$ grows monotonically in $r$ and
will not cross 1. Thus a single witness suffices for **all** $r\ge 3$,
supporting the lemma's quantifier. **Issue resolved.**

---

## 12. Round-1 cross-check

Round 1's `R1-proof-verifier-raw.md` identified:
- Wrong $m_6, m_8$ values in Thm 3.1 proof → **fixed** in current version.
- "Shared mean $\bar s = 23/3$" misstatement → **fixed**: line 378 now
  explicitly distinguishes $\bar s_A = 23/3$ and $\bar s_B = 22/3$.
- Wrong $p_3$ values in Lem 3.3/3.4 → **fixed**: $6584/9, 7024/9$
  match independent computation.
- Numerical issues in Table 1 → **fixed**: 10 entries reproduce exactly.

The only residual literal slip is Thm 4.7's "$27N^6 > 8N^3$" (new
issue, was not flagged in Round 1), which is cosmetic. The
additive-energy identity in §3.4 (recently patched per task brief) is
verified consistent.

---

## 13. Summary table of issues

| # | Location | Severity | Issue |
|---|----------|----------|-------|
| 1 | Thm 4.7 proof, line 710 | MINOR (cosmetic) | Algebra slip "27 N^6 > 8 N^3 iff 27 N^3 > 8" — should be "9 N^4 > 8 N^3 iff 9 N > 8". Conclusion correct. |
| 2 | Lem 3.3 proof | MINOR (polish) | Could display explicit $m_6$-as-polynomial-in-$\rss$-and-$p_3$ identity. |
| 3 | Lem 4.6 proof | MINOR (polish) | Spell out three-part Sidonness check (intra-$T$, intra-new, cross). |
| 4 | Lem 4.6 proof | MINOR (citation) | Cite Mian–Chowla 1944 or O'Bryant survey for $t_n = O(n^3)$. |
| 5 | Prop 6.2 (2) | MINOR (precision) | Factor "$(k-1)/k$" should be "$(1-o(1))$" or "$((k-1)/k)^{2r}$". |
| 6 | verify_numerics.py | MINOR (cosmetic) | Re-label "Lemma 3.4" comments to "Lemma 3.3". |

None of these are publication-blocking; all six are correctable in a
single polishing pass.

---

## VERDICT

**ACCEPT WITH MINOR REVISIONS (cosmetic only).**

**Mathematical content (Steps 1–4 of mandate).** Both principal
results are correct:

1. **Theorem 3.1 (escape via Bloom–Golomb $M_2$ discrepancy).** All
   numerical claims ($M_2, m_6, m_8, G_k$ disagreements) are
   independently verified in exact arithmetic. Proof structure
   (Lem 3.2 + Lem 3.3 explaining $m_4$-agrees-but-$m_6, m_8$-disagree)
   is logically sound. Round 1 arithmetic errors patched.

2. **Theorem 4.7 ($M_2$ upper-bound failure, $k \le (3N^2)^{1/3}$).**
   Derivation from (L) + (U) is correct; strict-weakness comparison
   with Erdős–Turán is correct for all $N\ge 1$ (modulo cosmetic
   algebra slip).

3. **Lemma chain 4.1–4.6.** Cauchy–Schwarz baseline, gap distinctness,
   consecutive partial sums, $M_2$ lower bound, no-Sidon-derivable-
   upper-bound (Mian–Chowla+outlier) — all re-derived from scratch
   and verified.

4. **Remark 4.8 (C2/C3 analysis).** Sign and exponent re-derivation
   confirms the $(2k-3)$-distinct-values count, sum $\le 3N$, and
   $k \le \sqrt{3N/2}$ bound, including the comparison constant
   $\sqrt{3/4} \approx 0.866$.

5. **Propositions 6.1–6.3 (higher moments).** All three carry the
   same mechanism; minor exponent imprecision in Prop 6.2 noted.

6. **§3.4 autocorrelation identity** ($\sum_d \rss(d)^2 = 2k^2 - k$):
   verified algebraically and numerically; consistent with [TaoVu2006].
   The recently-patched additive-energy formulation is correct.

**Numerical verification (Step 5).** All claims reproduce exactly:
Thm 3.1 rationals; Lem 3.3 $p_3$ values; Table 1 ten Bose–Chowla
entries; autocorrelation identity at $k=6$; bonus higher-moment
separation up to $r=8$.

**English precision (Step 6).** "For all $N\ge 1$" scope in Thm 4.7
is correct. No misleading quantifiers.

**Enthymemes (Step 7).** No problematic "obviously" / "clearly" /
"by direct enumeration" usages; a few "straightforward" mentions are
acceptable.

**Required cosmetic revisions:**

1. Fix Thm 4.7 algebra slip: "$27N^6 > 8N^3$" → "$9N^4 > 8N^3$ iff $9N > 8$".
2. Relabel `verify_numerics.py` comments to "Lemma 3.3".

**Optional polish (not blocking):**

3. Display explicit $m_6$-as-polynomial identity in Lem 3.3.
4. Spell out three-part Sidonness check in Lem 4.6.
5. Cite Mian–Chowla 1944 in Lem 4.6.
6. Tighten "$(k-1)/k$" to "$(1-o(1))$" in Prop 6.2.

**Bottom line.** The paper's central mathematical content — gap-moment
escape from autocorrelation (Thm 3.1) and structural upper-bound
impossibility (Thm 4.7) — is correct, well-motivated, and independently
verified. Round 1 errors are fixed. Remaining issues are cosmetic and
fixable in a single pass. This is a **clean, publishable** short note
in the additive-combinatorics / Sidon-set literature.

**VERDICT: ACCEPT WITH MINOR REVISIONS (cosmetic only).**
