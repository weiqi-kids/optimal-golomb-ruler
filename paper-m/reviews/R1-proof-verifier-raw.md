# Paper M — Reviewer R1 (Proof Verifier) Raw Report

**Paper.** "Gap-sequence invariants of Sidon sets: an order-sensitive escape
from autocorrelation that cannot match Lindström" (CΛ / Lightman Chang).
**File.** `/root/proof/paper-m/paper.tex` (1209 lines).
**Reviewer.** R1 — Proof Verifier (strict math).
**Date.** 2026-05-19.
**Mandate.** Re-derive each step; verify quantifiers, induction, classical
citations, numerical claims, English precision, enthymemes. Be ruthless;
the central negative result is Theorem 4.4.

All numerical checks below were performed in exact arithmetic (Python
`fractions.Fraction` and exact integer Bose–Chowla over $\F_{p^2}$).

---

## 1. Top-level summary

The paper has two main contributions:

- **Theorem 3.1 (`thm:escape`).** $M_2$ separates the Bloom–Golomb
  homometric pair $A,B$ at $94$ vs $82$, hence $M_2$ is not a function of
  $\rss$.
- **Theorem 4.4 (`thm:M2-failure`).** Any size bound combining the
  distinct-positive-integer lower bound on $M_2$ with the trivial
  $M_2 \le N^2$ gives $k \le (3N^2)^{1/3} = O(N^{2/3})$, strictly weaker
  than Erdős–Turán.

The main theorem (4.4) is **mathematically correct**. The escape theorem
(3.1) is correct in its principal numerical claim ($M_2(A)=94$, $M_2(B)=82$)
and in the structural conclusion that $m_6, m_8, G_k$ also disagree.

However, the paper contains a non-trivial set of **arithmetic and formula
errors in subsidiary lemmas** (Lemmas 3.3 and 3.4 of Section 3, the proof
of Theorem 3.1 itself) that need correction before publication. None of
these errors propagates to the main negative theorem.

A summary table of issues is at the end of this report.

---

## 2. Section 3 — Escape from the autocorrelation kernel

### 2.1 Theorem 3.1 (escape)

**Claim verified (PASS):**

- $A = \{0,1,5,7,15,18\}$, $B = \{0,1,3,8,14,18\}$ are both Sidon.
- Gap sequences: $g(A) = (1,4,2,8,3)$, $g(B) = (1,2,5,6,4)$.
- $M_2(A) = 1 + 16 + 4 + 64 + 9 = 94$. ✓
- $M_2(B) = 1 + 4 + 25 + 36 + 16 = 82$. ✓
- Multisets of nonzero differences: 30 values each, identical, every
  count equal to 1. ✓ (homometric and Sidon.)
- $G_k(A) = \{1,2,3,4,8\} \ne \{1,2,4,5,6\} = G_k(B)$. ✓

**Errors in the proof text (FAIL — must fix):**

1. Line 369 (proof of Thm 3.1):
   > "with mean $\bar s = 46/6 = 23/3$ for **both** sets"

   This is **false**. $\sum A = 46$, so $\bar s(A) = 23/3$. But
   $\sum B = 44$, so $\bar s(B) = 22/3 \ne 23/3$. The English is wrong;
   the two sets have different means.

   Despite this misstatement, the centered moments $m_4(A)$ and $m_4(B)$
   are both equal to $177970/9$ — this *is* a real coincidence, but
   it occurs because each set is centered at *its own* mean, not at a
   shared mean.

2. Lines 370–372 numerical values are wrong:

   The paper claims (proof of Thm 3.1):
   - $m_6(A) = 14977552/9$
   - $m_8(A) = 4163351568.27\ldots/27$

   Direct exact computation (each set centered at its own mean):

   - $m_6(A) = 404393894/243 \approx 1664172.4033$.
     Paper's claim $14977552/9 = 404393904/243 \approx 1664172.4444$
     differs by $10/243$. **Off by 10/243.**
   - $m_8(A) = 337231557910/2187 \approx 154198243.214$.
     Paper's claim $\approx 154198206.232$ is off by about $36.98$.
     **Numerator does not reduce to the stated decimal.**

   The paper's claimed $m_8(B) \approx 182561620.99$ does match my
   computation ($399262265110/2187 \approx 182561620.992$).
   The $m_6(B)$ numerator $16086352/9 = 434331504/243$ vs my
   $434331494/243$ also differs by 10/243.

3. The abstract gives $m_6(A) = 1664172.\overline{40}$ (a repeating-40
   decimal). My exact value $404393894/243 \approx 1664172.403292\ldots$
   is not periodic-40. The abstract's decimal representation is wrong.

**Conclusion on Thm 3.1.** Principal claim ($M_2(A) \ne M_2(B)$) is
correct. Auxiliary numerics ($m_6, m_8$ exact rationals) contain
arithmetic errors of order $10/243$ in $m_6$ and $\sim 37$ in $m_8$.
The statement of Lemma 3.4 still holds with corrected numerics
(my verification confirms $m_6(A) \ne m_6(B)$, $m_8(A) \ne m_8(B)$).

### 2.2 Lemma 3.3 (`lem:m4-thru-rss`) — formula is **incorrect**

The lemma states:

  $$m_4 = \frac{1}{k} \sum_d \rss(d) d^4 - \frac{3}{k^3}
          \Bigl(\sum_d \rss(d)\,d^2\Bigr)^2.$$

**This formula is wrong.** Numerical test on $S = \{0,1,3,7,12\}$:

- Direct: $m_4 = 456762/125 \approx 3654.10$
- Paper formula: $-503652/125 \approx -4029.22$  ← **negative**, absurd.

Re-deriving from the proof's own setup (binomial expansion gives
$\sum_{i,j}(s_i-s_j)^4 = 2kp_4 - 8p_1p_3 + 6p_2^2$, and
$\sum_{i,j}(s_i-s_j)^4 = \sum_{d \ne 0} \rss(d) d^4$ — note: this is
**not** $2\sum_{d>0}$ as equation (3.4) writes, but $\sum_{d \ne 0}$):

With $p_1 = 0$:
- $2kp_4 + 6p_2^2 = \sum_d \rss(d) d^4$
- $2kp_2 = \sum_d \rss(d) d^2$

Solving:

  $$m_4 = p_4 = \frac{1}{2k} \sum_d \rss(d)\,d^4
                 \;-\; \frac{3}{4 k^3}
                 \Bigl(\sum_d \rss(d)\,d^2\Bigr)^2.$$

Tested numerically: matches direct $m_4$ exactly.

So **the paper's coefficient of the first term is off by a factor of 2,
and the second-term coefficient is off by a factor of 4.** The
*qualitative* conclusion of Lemma 3.3 — that $m_4$ is a function of
$\rss$ alone — is unaffected (it is), but the displayed formula must
be corrected.

The auxiliary identity in equation (3.4),
"$\sum_{a,b} (a-b)^{2r} = 2 \sum_{d \ne 0} \rss(d) d^{2r}$",
has the wrong factor of 2: the LHS = RHS without the doubling, because
the autocorrelation $\rss(d)$ already counts ordered pairs.

### 2.3 Lemma 3.4 (`lem:m6-not-rss`)

The lemma is **qualitatively correct**: $m_{2r}$ for $r \ge 3$ depends
on $p_3$, which is not recoverable from $\rss$.

But the explicit $p_3$ values in the proof are wrong:

> "for the centered $A' := A - 23/3$ and $B' := B - 23/3$,
> $p_3(A') = 21892/27 \ne 23461/27 = p_3(B')$"

Both definitions are conceptually muddled: $B' := B - 23/3$ does *not*
center $B$ (whose mean is $22/3$). With this offset, I compute
$p_3(A') = 6584/9 = 19752/27 \ne 21892/27$ (paper),
$p_3(B') = 4580/9 = 13740/27 \ne 23461/27$ (paper).

The genuine fact is: $p_3(A) - p_3(B)$ on any common reference frame
is nonzero, and this is the mechanism that makes $m_6$ differ.
The proof's chosen numerical illustration is incorrectly computed.

### 2.4 Equation (3.4)

> $\sum_{a,b \in S}(a-b)^{2r} = 2 \sum_{d \ne 0} \rss(d)\,d^{2r}$

**Factor of 2 spurious.** The autocorrelation $\rss(d)$ already counts
all ordered pairs $(a,b)$ with $a - b = d$. So $\sum_{i,j}(s_i-s_j)^{2r}
= \sum_d \rss(d) d^{2r}$, no factor of 2.
This is the root cause of the wrong coefficients in Lemma 3.3.

---

## 3. Section 4 — The main negative theorem (Theorem 4.4)

### 3.1 Lemma 4.1 / `lem:CS` (Cauchy–Schwarz baseline)

**Verified.** Standard CS with vectors $g$ and $\mathbf{1}$:
$\sigma^2 = (\sum g_i)^2 \le (\sum g_i^2)(k-1) = M_2 \cdot (k-1)$.
Equality iff all $g_i$ equal. ✓ No issues.

### 3.2 Lemma 4.2 / `lem:gap-distinct` (C1)

**Verified.** If $g_i = g_j$ then $\rss(g_i) \ge 2$, contradicting Sidon. ✓

### 3.3 Lemma 4.3 / `lem:C3` (consecutive partial sums distinct)

**Verified.** Each consecutive partial sum $g_a + \cdots + g_b$
equals the pairwise difference $s_{b+1} - s_a$; there are
$\binom{k}{2}$ such partial sums, and Sidon makes them distinct
positive integers $\le \sigma \le N$. ✓

### 3.4 Lemma 4.4 / `lem:ET` (Erdős–Turán from C3)

**Verified trivially.** $\binom{k}{2}$ distinct positive integers in
$[1, N]$ gives $\binom{k}{2} \le N$, hence $k \le \sqrt{2N} + O(1)$.

### 3.5 Lemma 4.5 / `lem:M2-lower` (lower bound on $M_2$)

**Verified.** Distinct positive integers $g_1, \ldots, g_{k-1}$
minimise $\sum g_i^2$ when they are $\{1, 2, \ldots, k-1\}$, giving
$M_2 \ge \sum_{i=1}^{k-1} i^2 = (k-1)k(2k-1)/6$. Standard
rearrangement / sum-of-squares of distinct positive integers. ✓

### 3.6 Lemma 4.6 / `lem:no-upper` — **THE KEY LEMMA**

**Claim.** For every $k \ge 2$ and every $N \ge \binom{k}{2}$, there
is a Sidon $S \subset [0, N]$ with $|S| = k$ and $M_2(S) \ge (1-o(1))N^2$,
uniformly for $k = o(\sqrt N)$.

**Construction.** Take Mian–Chowla greedy Sidon $T_{k-1}$ in $[0, ck^3]$,
set $S := T_{k-1} \cup \{N\}$.

**Verification of construction (PASS, with one minor pedagogical issue):**

I implemented the construction directly:

```
K=10, T-span=80, N=10^4   → M_2=98 705 072, M_2/N^2 = 0.98705
K=10, T-span=80, N=10^6   → M_2/N^2 = 0.99987
K=20, T-span=474, N=10^6  → M_2/N^2 = 0.99920
K=30, T-span=1311, N=10^6 → M_2/N^2 = 0.99769
```

Each $S$ is verified Sidon by direct check. $M_2/N^2 \to 1$ as
$N \to \infty$ holding $k$ fixed. ✓

**Minor issue (range of $k$).** Mian–Chowla satisfies $t_{k-1} \le c k^3$
for some absolute $c$ (and empirically $t_k / k^3 \to $ small constant
as $k$ grows; my computation shows $t_K / K^3 \approx 0.04$–$0.1$ for
$K \le 50$). For the saturating estimate
$g_{k-1} = N - t_{k-1} \ge (1-o(1))N$ to hold, we need
$k^3 = o(N)$, i.e., $k = o(N^{1/3})$ — which is **stronger** than
the stated $k = o(\sqrt N)$.

If one wants uniformity on the full $k = o(\sqrt N)$ range, the right
construction is Bose–Chowla (or Singer) $T_{k-1}$ in $[0, O((k-1)^2)]$,
which gives $t_{k-1} = O(k^2) = o(N)$ for $k = o(\sqrt N)$. This is the
sharpening that makes the stated range correct.

The paper's chosen Mian–Chowla witness still works for **all** $k$ up
to $k = o(N^{1/3})$ — which is more than enough to kill any
Sidon-derivable upper bound on $M_2$ better than $\Omega(N^2)$, because
the impossibility argument only needs the existence of *some* Sidon
set with $M_2 \asymp N^2$, not at every $k$ simultaneously.

**Recommendation.** Either (a) replace the Mian–Chowla appeal by
Bose–Chowla and recover the full $k = o(\sqrt N)$ range; or
(b) state Lemma 4.6 with the corrected range $k = o(N^{1/3})$ and
verify that the smaller range still suffices for Theorem 4.4 (it does).

**Verdict on Lemma 4.6.** The construction is valid and the conclusion
$M_2 \ge (1-o(1))N^2$ is correct. The range hypothesis is
slightly mis-stated but the lemma's purpose — to show that no
non-trivial Sidon-derivable upper bound on $M_2$ exists — is fully
established.

### 3.7 Theorem 4.4 / `thm:M2-failure` — the main negative result

**Combining (L) and (U):**

  $$(k-1)k(2k-1)/6 \le M_2(S) \le N^2.$$

Asymptotic: $(k-1)k(2k-1)/6 = k^3/3 \cdot (1 + O(1/k))$, so
$k^3 \le 3N^2 (1 + O(1/k))$, hence $k \le (3N^2)^{1/3} + O(1)$. ✓

**Verification of $(3N^2)^{1/3} > \sqrt{2N}$:**

$(3N^2)^{1/3} \ge \sqrt{2N}$ iff $3N^2 \ge (2N)^{3/2}$ iff
$3N^{1/2} \ge 2^{3/2}$ iff $N \ge 8/9$.
For every $N \ge 1$ (a fortiori $N \ge 8$), the inequality holds. ✓

The paper writes the inequality chain as
"iff $N^{1/2} \ge (8/9)^{1/2}$ iff $N \ge 8/9$", which is correct
because $2^{3/2}/3 = \sqrt{8/9}$. Unusual presentation but valid.

**Numerical check at $N = 18$ (Bloom–Golomb ambient):**
$(3 \cdot 324)^{1/3} = 972^{1/3} \approx 9.906$; $\sqrt{36} = 6$.
So $M_2$-method allows $k \le 9.9$, Erdős–Turán allows $k \le 6$.
Confirms the bound is strictly weaker. ✓

**Logical structure of the impossibility argument.**

The theorem says: any size bound derivable purely from inequalities of
form $M_2 \ge f_1(k)$ (Sidon-derived lower bound) plus $M_2 \le f_2(N)$
(Sidon-derived upper bound) is at best $k \le (3N^2)^{1/3}$.

- The optimal Sidon-derived $f_1$ is the one in Lemma 4.5 (sharp by
  the construction $g = (1,2,\ldots,k-1)$ — which is itself a permutation
  attainable on a Sidon set, e.g., $\{0,1,3,6,10,\ldots\}$).
- The optimal Sidon-compatible $f_2$ is the trivial $N^2$, sharp by
  Lemma 4.6.

Hence the implied $k$-bound is $k \le (3N^2)^{1/3}$, **strictly weaker**
than Erdős–Turán's $\sqrt{2N}$. ✓

**Status of Theorem 4.4: PASS.** The proof is sound, the central
negative claim of the paper is correctly established.

### 3.8 Remark 4.7 — (C2) and (C3) don't help

The remark says: applying (C2) to the $2k-3$ values
$\{g_i\} \cup \{g_i + g_{i+1}\}$ gives a bound $k \le \sqrt{3N/2} + O(1)$
which is "weaker than Erdős–Turán's $\sqrt{2N}$ by a constant factor".

**Two issues:**

1. *Distinctness step uses (C3), not (C2).* (C2) only asserts the
   pair-sums $g_i + g_{i+1}$ are distinct *among themselves*. To
   guarantee the union $\{g_i\} \cup \{g_i + g_{i+1}\}$ has $2k-3$
   distinct elements, one needs that no $g_i$ equals some
   $g_j + g_{j+1}$, which is precisely a (C3) statement (all consecutive
   partial sums of lengths 1 and 2 are distinct, since both are
   pairwise differences in $S$).

2. *Direction of the inequality.* The paper writes
   "$k \le \sqrt{3N/2} + O(1)$, which is again weaker than Erdős–Turán's
   $\sqrt{2N}$ by a constant factor."

   But $\sqrt{3N/2} \approx 1.225\sqrt{N} < \sqrt{2N} \approx 1.414\sqrt{N}$.
   So $\sqrt{3N/2}$ is a **stronger upper bound on $k$**, not weaker.

   The English is wrong in both directions: it uses (C2) for what is
   really a (C3) argument, and it claims weakness for what is in fact
   strength (relative to Erdős–Turán).

   The intended message — that the argument routes through the same
   distinct-positive-integers counting and is bounded by Erdős–Turán
   from below — is correct in spirit, but the displayed bound
   $\sqrt{3N/2}$ is actually *stronger* than $\sqrt{2N}$.

   The deeper truth: this restricted (C3)-style argument only uses
   pairwise differences of "small" gap (lengths 1 and 2), not all of
   them. Using *all* consecutive partial sums (full (C3)) recovers
   Erdős–Turán exactly, and there is no further improvement available
   from the *gap-sum subset* alone.

**Impact.** The remark contains a genuine sign/direction error in its
comparison sentence. The remark's *conclusion* — that (C2)/(C3)-based
gap-language arguments cannot do better than the global Erdős–Turán
$\sqrt{2N}$ — is itself correct, because any partial-sum-based bound is
weaker than the full $\binom{k}{2} \le N$. But the comparison as
written is mathematically inverted.

This should be fixed: either delete the misleading sentence or replace
with "comparable to, but not stronger than, Erdős–Turán by a constant
factor."

---

## 4. Section 5 — Bose–Chowla numerics (Table 5.1)

**Computed independently** using $\F_{p^2} = \F_p[x]/(x^2 - r)$ with
$r$ the least quadratic non-residue mod $p$, primitive root selected
by smallest lex representation, and $\log_\theta(x + a)$ tabulated by
discrete logarithm.

| $p$ | $k$ | $N$ | $M_2$ paper | $M_2$ mine | $M_2/N^{3/2}$ paper | mine   | CS-ratio paper | mine   |
|----:|----:|----:|----------:|----------:|--------------------:|-------:|---------------:|-------:|
|   3 |   3 |   8 |        26 |        26 |               1.149 | 1.1490 |          1.444 | 1.4444 |
|   5 |   5 |  24 |       102 |       102 |               0.867 | 0.8675 |          1.594 | 1.5938 |
|   7 |   7 |  48 |       226 |       226 |               0.680 | 0.6796 |          1.507 | 1.5067 |
|  11 |  11 | 120 |      2242 |      2242 |               1.705 | 1.7055 |          1.666 | 1.6662 |
|  13 |  13 | 168 |      1633 |      1633 |               0.750 | 0.7499 |          1.591 | 1.5905 |
|  17 |  17 | 288 |      8664 |      8664 |               1.773 | 1.7727 |          1.874 | 1.8737 |
|  19 |  19 | 360 |     11592 |     11592 |               1.697 | 1.6971 |          1.703 | 1.7033 |
|  23 |  23 | 528 |     15505 |     15505 |               1.278 | 1.2780 |          1.786 | 1.7862 |
|  29 |  29 | 840 |     39501 |     39501 |               1.622 | 1.6225 |          1.768 | 1.7677 |
|  31 |  31 | 960 |     48677 |     48677 |               1.637 | 1.6365 |          1.722 | 1.7216 |

**All 10 entries of Table 5.1 are verified exactly.** Every $M_2$
column matches; the rounded ratios match to displayed precision. The
canonical-lift convention is reproducible.

The empirical observation $M_2 \asymp 1.6 N^{3/2}$ is correctly stated
as a working value with the ratio fluctuating in $[0.68, 1.77]$. ✓

The sets I produce are Sidon (verified by direct check of pairwise
differences for each entry). ✓

### Proposition 5.4 (`prop:asymptotic-regime`)

Claim: $M_2(S_{BC}(p)) \ge \sigma^2/(k-1) \ge (N-1)^2/(p-1) \sim N^{3/2}$.

CS gives $M_2 \cdot (k-1) \ge \sigma^2$. For Bose–Chowla,
$\sigma \le N - 1$ trivially; the **lower bound** $\sigma \ge N - O(N/p^2)$
claimed in the proof requires that the canonical lift puts the
maximum element near $N$ and the minimum near $0$. This is an
empirical / heuristic claim about the canonical Bose–Chowla lift,
not a theorem. The numerical table is consistent (every observed
$\sigma$ is close to $N$), and the proposition is stated as conditional
on the empirical regime, so this is acceptable. ✓

---

## 5. Section 5/6 — Higher moments (Propositions 5.1, 5.2, 5.3)

### Proposition 5.1 (`prop:higher-gap-moments`)

Claim: $M_p(S) \ge \sum_{i=1}^{k-1} i^p \sim k^{p+1}/(p+1)$; combined
with $M_p \le N^p$ gives $k \le ((p+1)N^p)^{1/(p+1)} = O(N^{p/(p+1)})$,
strictly weaker than $\sqrt{2N}$ for every $p \ge 2$ because
$p/(p+1) \ge 2/3 > 1/2$.

**Verification:**
- Lower bound by the same sum-of-$p$th-powers-of-distinct-positive-integers
  argument as Lemma 4.5. ✓
- Upper bound $M_p \le N^p$: max single gap $\le N$, so each
  $g_i^p \le N^p$; weak, but valid as a Sidon-compatible bound, with
  the Mian–Chowla-plus-outlier saturating $M_p \ge (1-o(1))N^p$
  (same construction as Lemma 4.6, but power $p$). ✓
- Arithmetic: $k^{p+1}/(p+1) \le N^p$ ⇒ $k \le ((p+1)N^p)^{1/(p+1)}$. ✓

Proposition 5.1 is correct.

### Proposition 5.2 (`prop:higher-centered`)

Claim: $m_{2r}$ for $r \ge 3$ does not factor through $\rss$ (by
Lemma 3.4), no non-trivial Sidon-derivable upper bound exists, and
$m_{2r}$ does not yield ET-matching size bound.

**Verification.** The proof relies on Lemma 3.4 (qualitative claim
correct, even if its illustrative $p_3$ numerics are wrong) and on
the same Mian–Chowla outlier construction (outlier contributes
$(N - \bar s)^{2r} \approx N^{2r}$ to $m_{2r}$). The arithmetic
$\bar s \approx N/k$ and the bound $k \bar s^{2r} \le N^{2r}/k^{2r-1}$
are correct. ✓

### Proposition 5.3 (`prop:gap-variance`)

Claim: $\Var(g) \ge \frac{1}{12}k^2 - O(k)$ (variance of distinct
positive integers $\{1, \ldots, k-1\}$ is $((k-1)^2 - 1)/12$, and
the minimum over distinct-positive-integer multisets), Bose–Chowla
satisfies $\Var(g) \approx 0.6(N/k)^2 \approx 0.6 N$ at $k \sim \sqrt N$.

**Verification at $p = 11$:** $M_2 = 2242$, $k - 1 = 10$,
$\sigma = 116$, so $\Var(g) = 2242/10 - (116/10)^2 = 224.2 - 134.56
= 89.64$. The paper's heuristic $0.6 \cdot N = 72$ at $N = 120$ is
about 20% off — but this is a stylized empirical claim, not an
exact identity. ✓

The qualitative conclusion (variance does not improve over Erdős–Turán)
follows from $\Var(g) \le M_2 / (k-1)$ and the same impossibility
argument as Theorem 4.4. ✓

---

## 6. Section 6 — Discussion

No mathematical claims to verify. The proposed name "order-sensitive
Sidon-weakness" and the explicit disavowal of a Razborov–Rudich
barrier are accurate.

Conjecture 6.1 (the open conjecture extending to all polynomial-in-gap
invariants) is appropriately marked as conjectural; no claim of proof.

---

## 7. Quantifier / induction / citation audit

- **Quantifiers.** Theorem 4.4 quantifies "for every Sidon $S \subset
  [0,N]$", and the impossibility is on bounds derivable from (L)+(U).
  Quantifiers are tight and correctly used.

- **Induction.** No induction appears; all arguments are direct.

- **Cited classical results.** Erdős–Turán $\sqrt{2N}+O(1)$,
  Lindström $\sqrt N + N^{1/4}+1$, Bose–Chowla constructions,
  Bloom–Golomb 1977 homometric pair: all classical citations are
  in their standard form and correctly applied.

- **Enthymemes detected:**
  - Implicit: the lower-bound minimisation of $\sum_i g_i^2$ over
    distinct positive integer sequences (Lemma 4.5) uses a rearrangement
    argument that the paper sketches in one sentence. Formally complete,
    but readers unfamiliar with the inequality may want a one-line
    justification (the function $i \mapsto i^2$ is convex and
    increasing, so the minimum of $\sum f(g_i)$ over distinct positive
    integers is attained at $\{1, \ldots, k-1\}$).
  - In Remark 4.7, the "C2" label is loose; the argument uses C3 (see
    §3.8 above).

---

## 8. English-precision issues

- "with mean $\bar s = 46/6 = 23/3$ for both sets" (proof of Thm 3.1):
  **factually wrong** for $B$.
- Remark 4.7 "weaker than Erdős–Turán's $\sqrt{2N}$ by a constant
  factor": direction is inverted.
- Equation (3.4) factor of 2: spurious.
- Lemma 3.3 formula: coefficients off by 2 and 4 respectively.

These are all in subsidiary lemmas. The main Theorem 4.4 statement and
proof are precise.

---

## 9. Issues catalogue

| # | Severity | Location | Issue |
|--:|:--------:|:---------|:------|
| 1 | major | Lemma 3.3 (lem:m4-thru-rss) | Displayed formula wrong by factors 1/2 and 1/4. Qualitative conclusion still holds. |
| 2 | major | Eq (3.4) | Spurious factor of 2; LHS already counts ordered pairs. Causes issue #1. |
| 3 | major | Proof of Thm 3.1 | "mean $\bar s = 46/6$ for both sets" — wrong for $B$ (mean is $44/6 = 22/3$). |
| 4 | major | Proof of Thm 3.1 | $m_6(A) = 14977552/9$ off by $10/243$; correct value is $404393894/243$. |
| 5 | major | Proof of Thm 3.1 | $m_8(A) \approx 154198206$ off by ~37; correct value $\approx 154198243$. |
| 6 | minor | Abstract | $m_6(A) = 1664172.\overline{40}$ — periodic decimal not as claimed. |
| 7 | major | Proof of Lemma 3.4 | $p_3(A')$, $p_3(B')$ numbers do not match direct computation under stated offset. |
| 8 | minor | Lemma 4.6 statement | "uniform for $k = o(\sqrt N)$" actually requires $k = o(N^{1/3})$ with stated Mian–Chowla construction; Bose–Chowla replacement fixes this. |
| 9 | major | Remark 4.7 | (a) Uses C3 implicitly while labeling C2. (b) Sign error: $\sqrt{3N/2}$ is **stronger**, not weaker, than $\sqrt{2N}$. |
| 10 | minor | Theorem 4.4 proof inequality "$N \ge 8/9$" | Algebra correct but presented unusually; readability issue only. |

None of issues 1–10 affects the **statement** or **proof** of the
main negative result (Theorem 4.4). They are all in supporting
material (Section 3 lemmas, Remark 4.7, the construction range in
Lemma 4.6).

---

## 10. Central claim assessment

**Theorem 4.4 is correctly proved.** The argument:

1. (L) Sidon ⇒ gaps are distinct positive ints ⇒ $M_2 \ge (k^3/3)(1+o(1))$.
2. (U) Mian–Chowla-plus-outlier ⇒ $M_2$ can reach $(1-o(1))N^2$, so
   the trivial $M_2 \le N^2$ is sharp.
3. Combining: $k \le (3N^2)^{1/3} + O(1) > \sqrt{2N}$.

is mathematically sound and the construction in (U) does what the
lemma claims. The supporting Bose–Chowla numerics are exactly
reproduced.

The paper's central thesis — that the gap-moment programme cannot
match Erdős–Turán via the natural (L)+(U) combination — is
correctly established.

---

## 11. Recommendation

The paper's main results (Theorems 3.1 and 4.4, Table 5.1, and
Propositions 5.1–5.3) are correct. However, the manuscript needs
**multiple substantive corrections** to Section 3 (Lemma 3.3 formula,
Equation 3.4 factor, proof of Theorem 3.1 numerics, proof of Lemma 3.4
illustrative numerics) and to Remark 4.7 (C2/C3 labeling and the
sign error in the comparison sentence).

After these corrections, the paper would be ready for publication.
The corrections are all of the "arithmetic fix" or "wording fix"
variety; none requires re-proving a theorem.

---

VERDICT: **FAIL** (require revision before PASS).

The main theorem (4.4) and main empirical result (Table 5.1) are
correct. But the paper contains too many subsidiary arithmetic and
sign errors (issues #1–9 above, of which #1, #2, #3, #4, #5, #7, #9
are major) for the document to ship as written. A revised version
that corrects these would receive a PASS.

— CΛ / Lightman Chang
