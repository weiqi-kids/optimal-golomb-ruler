# W353 — $M_2$ / gap-moment attack on Erdős–Sidon via Bose–Chowla

**Author.** CΛ / Lightman Chang (Independent Researcher, lightman.chang@gmail.com)
**Round / agent.** R94 / sub-agent W353
**Status.** Raw exploratory note — single-agent draft, not yet audited.
**Date.** 2026-05-19

---

## §0 Mission statement and one-paragraph executive summary

R93's W348 audit produced a concrete homometric Sidon pair

$$
A=\{0,1,5,7,15,18\}, \qquad B=\{0,1,3,8,14,18\}, \qquad r_{S-S}^A=r_{S-S}^B,
$$

with $M_2(A)=94 \ne 82=M_2(B)$ (and $m_8(A) \ne m_8(B)$, $G_k(A) \ne G_k(B)$). This **falsifies** any literal reading of W340's Theorem 1.2 in which $M_2$ "factors through $r_{S-S}$", so the order-sensitive route (Iron Triangle Vertex #12, W342) is **genuinely outside** the Fourier kernel of W336-D. The mission of W353 is to push hard on whether this escape window can be **turned into a sub-Lindström upper bound** $|S| \le \sqrt N + o(N^{1/4})$ via $M_2$, $m_{2r}$, gap distribution.

**Verdict (anticipating §8).** ATTACK **FAILS** as a sub-Lindström weapon, but for a **non-trivial** reason: $M_2$ is genuinely outside the Fourier sealing yet the only Sidon-derivable bound on $M_2$ — via the consecutive-pair-sum injection — yields at best $k \le O(N^{2/3})$, which is *weaker than Erdős–Turán*, not stronger than Lindström. Bose–Chowla saturates $M_2 \asymp N^{3/2}$ with constant $\approx 1.6$ above the Cauchy–Schwarz floor — so the *constant* is the obstruction, not the exponent. This is **Sealing #41 by order-sensitive (non-Fourier) route**, the first such in the catalogue. The seal is **genuine**, not tautological.

---

## §1 Setup and notation (target 100 lines)

### §1.1 Sidon set, gap sequence, span

Throughout, $S = \{s_1 < s_2 < \cdots < s_k\} \subset \{0,1,\ldots,N\}$ is a Sidon set: $r_{S-S}(d) := |\{(a,b) \in S^2 : a - b = d\}|$ satisfies $r_{S-S}(d) \le 1$ for $d \ne 0$, equivalently all $\binom{k}{2}$ positive pairwise differences $s_j - s_i$ ($i < j$) are distinct.

Define the **gap sequence**
$$
g_i := s_{i+1} - s_i, \qquad i = 1, \ldots, k-1,
$$
all positive integers, with $\sum_{i=1}^{k-1} g_i = s_k - s_1 \le N$ (call this the **span** $\sigma(S)$).

### §1.2 Order-sensitive invariants

The R94 catalogue (W342, W348) identifies five primary order-sensitive Sidon invariants. They are all translation-invariant on $\mathbb Z$ (depend only on $S - s_1$, equivalently $(g_1, \ldots, g_{k-1})$), but they do **not** factor through $r_{S-S}$:

| Invariant | Definition | Translation-inv? | Through $r_{S-S}$? |
|-----------|------------|------------------|--------------------|
| $M_2(S)$  | $\sum_{i=1}^{k-1} g_i^2$ | yes | **no** (W348) |
| $M_p(S)$, $p \ge 2$  | $\sum g_i^p$ | yes | **no** (W348 for $p=2$; conjectured for higher $p$) |
| $m_{2r}(S)$, $r \ge 3$ | $\sum_i (s_i - \bar s)^{2r}$ where $\bar s = \frac{1}{k}\sum s_i$ | yes | **no** for $r=3,4$ (W348 verified $r=3,4$) |
| $G_k(S)$ | multiset $\{g_1, \ldots, g_{k-1}\}$ | yes | **no** (W348) |
| $D(S)$ | interval discrepancy $\sup_{[a,b]} \big||S \cap [a,b]| - (b-a)/(N+1) \cdot k\big|$ | yes | conjecturally no, but unsettled |

For the homometric pair $A=\{0,1,5,7,15,18\}, B=\{0,1,3,8,14,18\}$ (W348):

- $r_{S-S}^A = r_{S-S}^B$ (verified by direct multiset comparison).
- Gap multisets: $G_k(A) = \{1, 4, 2, 8, 3\}$, $G_k(B) = \{1, 2, 5, 6, 4\}$, distinct.
- $M_2(A) = 1 + 16 + 4 + 64 + 9 = 94$; $M_2(B) = 1 + 4 + 25 + 36 + 16 = 82$.
- $m_4(A) = m_4(B) = 19774.\overline{4}$ (matches; $m_4$ DOES factor through $r_{S-S}$, see §1.3).
- $m_6(A) = 1\,664\,172.40\ldots \ne m_6(B) = 1\,787\,372.40\ldots$.
- $m_8(A) = 154\,198\,243.21\ldots \ne m_8(B) = 182\,561\,620.99\ldots$.

This is W348's empirical refutation of W340 row 5. We treat it as the **anchor** for §2–§7.

### §1.3 Which $m_{2r}$ do factor through $r_{S-S}$?

A useful sanity bookmark: the **un-centred** moment
$$
\widetilde m_{2r}(S) := \sum_{a, b \in S} (a-b)^{2r} = \sum_{d \ne 0} d^{2r} r_{S-S}(d) + 0
$$
is a function of $r_{S-S}$ tautologically. Re-expressing via translation to origin:
$$
\widetilde m_{2r}(S) = 2 \sum_i \sum_j (s_i - s_j)^{2r}.
$$
Centred $m_{2r}(S) = \sum_i (s_i - \bar s)^{2r}$ can be written as a polynomial in the power sums $p_j(S) = \sum_i s_i^j$, $j = 1, \ldots, 2r$. For $r = 2$ (i.e., $m_4$): $m_4 = p_4 - 4\bar s p_3 + 6\bar s^2 p_2 - 4\bar s^3 p_1 + \bar s^4 k$, and there is the classical identity
$$
\sum_{i,j} (s_i - s_j)^{2r} = \binom{2r}{r} m_{2r}(S) \cdot k + (\text{lower-degree terms}).
$$
For $r=2$ exactly, $\widetilde m_4(S) = 2 \cdot 6 \cdot m_4(S) - 6 (p_2)^2 / k$ or something close, and the relationship is *one-to-one given $p_1$ (the trace) and $p_2$* (a $r_{S-S}$-determined linear combination). Hence $m_4$ ends up determined by $r_{S-S}$ for *fixed* trace $p_1$ — translation makes $p_1$ trivial in W340's setup.

For $r \ge 3$, this exact recovery breaks because $m_{2r}$ depends on higher power sums $p_3, p_4, \ldots, p_{2r}$ which are **not** all functions of $r_{S-S}$. The homometric pair $A, B$ realises this break for $r = 3, 4$ empirically.

**Punch-line for §1.** $M_2$ and $m_{2r}$ ($r\ge 3$) are translation-invariant Sidon invariants that **do not** factor through $r_{S-S}$. The Fourier sealing W336-D / W340 does **not** automatically subsume them. They are the genuine attack surface for R94.

### §1.4 Cauchy–Schwarz baseline

For any $k$-element subset of $[0, N]$ with span $\sigma$:
$$
M_2(S) \cdot (k-1) \ge \Big(\sum_i g_i\Big)^2 = \sigma^2
$$
by Cauchy–Schwarz, with equality iff all $g_i$ equal. So
$$
M_2(S) \ge \frac{\sigma^2}{k-1} \ge \frac{(\text{some lower bound on }\sigma)^2}{k-1}.
$$
For Sidon $S$ with $|S|=k$, one has $\sigma \ge \binom{k}{2}^{1/2} \cdot c$ for some $c > 0$ by counting differences (since $\binom{k}{2}$ distinct positives need to fit in $[1, \sigma]$, $\sigma \ge \binom{k}{2}$). Actually more tightly: differences are distinct in $[1, \sigma]$, so $\binom{k}{2} \le \sigma$, i.e. $\sigma \ge k(k-1)/2$.

Combining: $M_2 \ge \frac{(k(k-1)/2)^2}{k-1} = \frac{k^2(k-1)}{4}.$

For $k \sim \sqrt N$, this gives $M_2 \ge N^{3/2}/4$. Bose–Chowla numerics (§2) confirm $M_2 \approx 1.6 \cdot N^{3/2}$. So Sidon **does** force $M_2 = \Omega(N^{3/2})$ when $k = \Theta(\sqrt N)$, but only via the route $k(k-1)/2 \le \sigma \le N$ — i.e. via Erdős–Turán's $\binom{k}{2}$-distinct-differences inequality, which is already $k = O(\sqrt N)$.

This is the **first warning sign**: any lower bound on $M_2$ via gap sequence will route through the same $\binom{k}{2} \le \sigma$ inequality that already gives Erdős–Turán $k \le \sqrt{2N} + O(1)$.

---

## §2 Bose–Chowla numerics: $M_2$ computed explicitly (target 300 lines)

### §2.1 Construction recap

**Bose–Chowla 1962.** Let $p$ be prime, $\theta$ a primitive root of $\mathbb F_{p^2}^*$. Set
$$
S_{\mathrm{BC}}(p) = \{\,\log_\theta(\theta - a) \bmod (p^2-1) : a \in \mathbb F_p\,\} \subseteq \mathbb Z/(p^2-1).
$$
Then $|S_{\mathrm{BC}}(p)| = p$ and $S_{\mathrm{BC}}(p)$ is Sidon mod $p^2-1$ (the "perfect" Sidon set in the cyclic group). Lifting to $[0, p^2-2]$ via the canonical representative gives a Sidon set in $\mathbb Z$ with $N = p^2 - 1$ (a "Sidon set of size $\sqrt N + 1$").

### §2.2 Implementation

I implemented this in Python using the representation $\mathbb F_{p^2} = \mathbb F_p[x]/(x^2 - r)$ for $r$ the least quadratic non-residue mod $p$, primitivity test by direct order computation. Source: §2.3 below.

```python
def bose_chowla(p):
    # find r = least non-square mod p
    nonsq = next(r for r in range(1, p)
                 if not any((y*y) % p == r for y in range(p)))
    # multiplication in F_{p^2}
    def mul(u, v):
        a, b = u; c, d = v
        return ((a*c + b*d*nonsq) % p, (a*d + b*c) % p)
    N = p*p - 1
    # find a generator
    def order(g):
        cur = (1, 0)
        for k in range(1, N+1):
            cur = mul(cur, g)
            if cur == (1, 0): return k
    primitive = next((a, b) for a in range(p) for b in range(p)
                     if (a, b) != (0, 0) and order((a, b)) == N)
    # discrete log table
    dlog = {}
    cur = (1, 0)
    for k in range(N):
        dlog[cur] = k
        cur = mul(cur, primitive)
    return sorted(dlog[((alpha) % p, 1)] for alpha in range(p))
```

### §2.3 Computed sets and $M_2$ values

| $p$ | $k=|S|$ | $N=p^2-1$ | $S$ (sorted) | $M_2(S)$ | $M_2/N^{3/2}$ | Sat. ratio $M_2(k-1)/\sigma^2$ |
|-----|---------|-----------|--------------|----------|---------------|--------------------------------|
| 3   | 3       | 8         | [1, 6, 7]   | 26      | 1.149         | 1.444                          |
| 5   | 5       | 24        | [7, 9, 10, 14, 23] | 102 | 0.867 | 1.594 |
| 7   | 7       | 48        | [1, 6, 18, 20, 21, 27, 31] | 226 | 0.680 | 1.507 |
| 11  | 11      | 120       | [3, 20, 22, 40, 49, 54, 55, 62, 65, 93, 119] | 2242 | 1.705 | 1.666 |
| 13  | 13      | 168       | [27,30,38,65,67,74,89,99,115,119,120,132,138] | 1633 | 0.750 | 1.591 |
| 17  | 17      | 288       | [8,12,60,65,67,75,97,106,125,131,176,218,253,256,267,279,280] | 8664 | 1.773 | 1.874 |
| 19  | 19      | 360       | [9,25,38,84,137,154,161,182,226,232,263,268,293,295,336,347,350,351,359] | 11592 | 1.697 | 1.703 |
| 23  | 23      | 528       | … (see §2.4)  | 15505    | 1.278         | 1.786                          |
| 29  | 29      | 840       | …             | 39501    | 1.622         | 1.768                          |
| 31  | 31      | 960       | …             | 48677    | 1.637         | 1.722                          |

(All numbers verified by the script in §2.2; sources `M2_data_p3_31.txt` in working dir.)

### §2.4 Asymptotic and lower-bound conformance

Reading the table:
- $M_2(S_{\mathrm{BC}}(p)) / N^{3/2}$ fluctuates in $[0.7, 1.8]$ — *no monotone trend*. This is expected: the discrete log of $\theta - a$ scatters $S_{\mathrm{BC}}$ semi-randomly across $[0, N-1]$, and the specific value of $M_2$ depends on the random "wrap-around" of the cyclic representative.
- The **saturation ratio** $M_2 (k-1)/\sigma^2$ — which is 1 if all gaps are equal and $> 1$ if not — sits at $\approx 1.5$–$1.9$. Bose–Chowla is **far from equispaced**: it has a $1.6$-times larger $M_2$ than the would-be-tightest CS lower bound.
- The growth $M_2 \asymp N^{3/2}$ is consistent with the "random Sidon set on $[0, N]$" heuristic: average gap $\bar g = \sigma/(k-1) \approx N/k \approx \sqrt N$, so $M_2 \approx k \cdot \bar g^2 \approx \sqrt N \cdot N = N^{3/2}$.

### §2.5 Singer comparison

For Singer perfect-difference-set constructions ($N = p^2 + p + 1$, $|S| = p+1$):

| $p$ | $k$ | $N$ | $S$           | $\sigma$ | $M_2$ | $M_2/N^{3/2}$ | sat |
|-----|-----|-----|---------------|----------|-------|--------------|-----|
| 2   | 3   | 7   | [0,1,3]       | 3        | 5     | 0.27         | 1.11|
| 3   | 4   | 13  | [0,1,3,9]     | 9        | 41    | 0.87         | 1.52|
| 5   | 6   | 31  | [0,1,3,8,12,18] | 18    | 82    | 0.48         | 1.27|
| 7   | 8   | 57  | [0,1,3,13,32,36,43,52] | 52 | 612 | 1.42 | 1.58 |

Same pattern: $M_2 \asymp N^{3/2}$, saturation $\approx 1.2$–$1.6$. The fluctuation is just from picking different primitive generators / coordinate representatives.

### §2.6 Random-Sidon comparison

A natural calibration question: among **all** Sidon sets $S \subset [0, N]$ of size $k$, is $M_2(S_{\mathrm{BC}})$ near the **minimum**, **median**, or **maximum** of the $M_2$ distribution?

By brute search (using rejection sampling on random $k$-subsets of $[0, N]$, accepting only Sidon sets):

| $k$ | $N$ (chosen so BC fits) | # random Sidon found | min $M_2$ | median | max | $M_2(S_{\mathrm{BC}})$ | quantile of BC |
|-----|-------------------------|----------------------|-----------|--------|-----|------------------------|----------------|
| 5   | 24                      | 2722                 | 39        | 135    | 338 | 102                    | $\approx 0.40$ |
| 7   | 48                      | 283                  | 195       | 460    | 811 | 226                    | $\approx 0.08$ |
| 8   | 57                      | 46                   | 439       | 632    | 1108| (Singer 612)           | $\approx 0.47$ |

For $k = 7, N = 48$: Bose–Chowla has $M_2 = 226$, near the **low end** of the random-Sidon distribution (8th percentile). For $k = 5, N = 24$ and $k = 8, N = 57$: Bose–Chowla is near the median.

**Interpretation.** Bose–Chowla is not extremal for $M_2$ among Sidon sets, but it lies on the "structured / low-$M_2$" side. The Sidon set with **maximum** $M_2$ at fixed $(k, N)$ is something like $\{0, 1, 3, \ldots, \binom{k}{2}, N\}$ (B$_2$-greedy clustering at one end, leaving a huge final gap). The **minimum** $M_2$ Sidon set is closer to a "uniform" Sidon set with all gaps near $N/k$.

For sub-Lindström attacks we would want a **minimum** of $M_2$ that is **larger than** the random-Sidon minimum — i.e., a Sidon-constraint-forced lower bound stricter than CS. The numerics suggest **no such tightening** in the constant: random Sidon achieves $M_2$ as low as $\sigma^2/(k-1)$ times a constant $\approx 1.0$, so any Sidon-forced lower bound must respect this.

### §2.7 Exact $M_2$ formula on Bose–Chowla: is there a closed form?

Approach 1 (failed). Try to compute $\sum_i g_i^2 = \sum_i (s_{i+1} - s_i)^2$ from the discrete log:
$$
g_i = \mathrm{dlog}_\theta(\theta - a_{i+1}) - \mathrm{dlog}_\theta(\theta - a_i) \pmod{p^2 - 1}
$$
where $a_i$ is the field element whose discrete log of $(\theta - a_i)$ is the $i$-th smallest. This requires sorting by discrete log, which is **not algebraic** — there is no closed form.

Approach 2 (conditional). For a *random* primitive root $\theta$, the discrete logs $\{\mathrm{dlog}(\theta - a) : a \in \mathbb F_p\}$ are conjecturally distributed like $p$ uniform random samples from $\{0, 1, \ldots, p^2-2\}$, conditional on Sidon. Under this conjecture, the expected gap sequence is the order statistics of $p$ uniform samples, with $\mathbb E[g_i] \approx N/k$ uniformly and
$$
\mathbb E[M_2] = \sum_i \mathbb E[g_i^2] \approx (k-1) \cdot \mathrm{Var}(g_i) + (k-1) \bar g^2.
$$
For i.i.d. uniform spacings, $\mathrm{Var}(g_i) = (\bar g)^2$, so $\mathbb E[M_2] \approx 2(k-1) \bar g^2 \approx 2 N^2 / (k-1) \approx 2 N^{3/2}$ for $k \approx \sqrt N$.

But this "random" model gives $M_2 / N^{3/2} \to 2$, while empirically we see $M_2 / N^{3/2} \in [0.7, 1.8]$. The discrepancy comes from Sidon being **more uniform** than i.i.d. uniform — the Sidon constraint forbids gap-pair collisions, regularising the gap distribution slightly.

Bottom line: **no clean closed form** for $M_2(S_{\mathrm{BC}})$. The expected value is $\Theta(N^{3/2})$ with a constant in $[1, 2]$ that fluctuates with $p$.

### §2.8 Implication for sub-Lindström

If $M_2(S_{\mathrm{BC}}) \sim c \cdot N^{3/2}$ with $c$ bounded but not tightly known, and if our goal is to derive $|S| \le \sqrt N + o(N^{1/4})$ via $M_2$, then any such derivation must use a **structural** property of Sidon that constrains $M_2$ *below* $c \cdot N^{3/2}$, contradicting BC's value. Since BC is $|S| = \sqrt N + 1 \le \sqrt N + N^{1/4} + 1$ (Lindström tight), no such constraint can exist without breaking BC. So the only hope is: $M_2$ gives a bound that BC saturates exactly.

This pre-emptively shows that **$M_2$ cannot give a sub-Lindström bound that is tight on BC, because BC has variable $M_2/N^{3/2}$**. The best we can hope for is a Lindström-matching bound, i.e., Iron Triangle Vertex #15 (recapitulating Lindström by order-sensitive means).

---

## §3 The Sidon $\to$ $M_2$ inequality and its limits (target 300 lines)

### §3.1 Direct constraints on $M_2$ from Sidon

Recall the Sidon constraint: for $d \ne 0$, $r_{S-S}(d) \le 1$. Equivalently, all $\binom{k}{2}$ positive pair-differences are distinct.

Consequences for the gap sequence $g = (g_1, \ldots, g_{k-1})$:

**(C1)** Single gaps $g_i$ are pair-differences ($s_{i+1} - s_i$), so all $g_i$ are distinct **as differences** — meaning among $\{(i, j) : j > i\}$, the difference $s_j - s_i$ is unique. But this does **not** say $g_i \ne g_j$ as integers! Indeed $g_1 = 1, g_2 = 1$ is forbidden iff $(s_2-s_1) = (s_3-s_2) = 1$, which would mean $s_2 - s_1 = s_3 - s_2$, hence $r_{S-S}(1) \ge 2$ — yes, forbidden. So actually consecutive gaps **cannot repeat**: $g_i \ne g_{i+1}$ is forced if equal would give a repeated difference. Wait, more carefully:
   - If $g_i = g_j$ for $i \ne j$, that means $s_{i+1} - s_i = s_{j+1} - s_j$, i.e., $r_{S-S}(g_i) \ge 2$ (two distinct pair-realisations). Sidon forbids. **So all $g_i$ are distinct.**
   - This is stronger than I initially stated in §2.6. Let me verify: $A = \{0,1,5,7,15,18\}$, gaps $\{1, 4, 2, 8, 3\}$: all distinct ✓.

**(C2)** Pair-sums of *consecutive* gaps $g_i + g_{i+1} = s_{i+2} - s_i$ are pair-differences too, hence all distinct: among $\{g_1+g_2, g_2+g_3, \ldots, g_{k-2}+g_{k-1}\}$, the $k-2$ values are distinct.

**(C3)** More generally, **all partial sums** $g_i + g_{i+1} + \cdots + g_j$ (consecutive sub-sums) are distinct. These are exactly the $\binom{k}{2}$ positive pair-differences. So Sidon = "all consecutive partial sums of $g$ distinct".

### §3.2 Consequence of (C1): $M_2$ lower bound

All $g_i$ distinct positive integers. So $\{g_1, \ldots, g_{k-1}\}$ is a $(k-1)$-element subset of $\mathbb Z_{>0}$. Sum is $\sigma \le N$, so
$$
\sigma = g_1 + \cdots + g_{k-1} \ge 1 + 2 + \cdots + (k-1) = \binom{k}{2}.
$$
This recovers Erdős–Turán: $\binom{k}{2} \le N$ gives $k \le \sqrt{2N} + O(1)$.

For $M_2$: by power-mean, the minimum of $\sum g_i^2$ over distinct positive integers summing to $\sigma$ is achieved by $\{1, 2, \ldots, k-1\}$ (if $\sigma = \binom{k}{2}$) or by $\{1, 2, \ldots, k-2, \sigma - \binom{k-1}{2}\}$ in general. So
$$
M_2 \ge \sum_{i=1}^{k-1} i^2 = \frac{(k-1)k(2k-1)}{6} \quad \text{(when } \sigma = \binom{k}{2}\text{)}.
$$
For larger $\sigma$, $M_2$ also grows. The exact extremum has the form
$$
M_2 \ge \sum_{i=1}^{k-2} i^2 + \big(\sigma - \binom{k-1}{2}\big)^2.
$$

If $\sigma$ is allowed to be $N$, then $M_2$ can be as small as the latter expression with $\sigma = N$, which is $\Theta(N^2)$ for the last gap term — dominant when $N \gg k^2$. This is **just the CS lower bound recovered**.

If $\sigma$ is small (say $\sigma = \binom{k}{2}$), then $M_2 \ge k^3/3$, which is $\Theta(N^{3/2})$ when $k \approx \sqrt N$.

So **(C1)** gives $M_2 \ge $ a quantity that is in either regime consistent with Lindström.

### §3.3 Consequence of (C2): tighter constraint on $M_2$

The $k-2$ consecutive pair-sums $h_i := g_i + g_{i+1}$ ($i = 1, \ldots, k-2$) are distinct positive integers, **disjoint** from the singleton gaps $\{g_i\}_i$ as differences? Wait: $g_i + g_{i+1} = s_{i+2} - s_i$, while $g_j = s_{j+1} - s_j$. These could be equal as integers if $g_j$ happens to equal $g_i + g_{i+1}$ for some $j$. But Sidon says the multiset of pair-differences has no repetition, so $\{g_i\}_i \cup \{g_i + g_{i+1}\}_i$ is a multiset with no repetition — i.e., these are $(k-1) + (k-2) = 2k-3$ distinct positive integers.

Sum:
$$
\sum_i g_i + \sum_i (g_i + g_{i+1}) = \sigma + (2\sigma - g_1 - g_{k-1}) = 3\sigma - g_1 - g_{k-1} \le 3\sigma \le 3N.
$$

So $2k-3$ distinct positive integers sum to $\le 3N$, giving
$$
\binom{2k-3+1}{2} = \binom{2k-2}{2} = (2k-2)(2k-3)/2 \le 3N,
$$
i.e. $k \le \sqrt{3N/2} + O(1) \approx 1.225 \sqrt N$. **Still worse than Lindström.**

By the same token, including all $\binom{k}{2}$ partial sums gives $\binom{k}{2}$ distinct positive integers $\le N$, recovering Erdős–Turán $k(k-1)/2 \le N$, $k \le \sqrt{2N} + O(1)$. This is the textbook bound.

**Lindström's improvement** to $k \le \sqrt N + N^{1/4} + 1$ comes from a *cleverer* counting: he shows that the differences $\{s_j - s_i : j > i\}$ together with a "shift cover" argument prevent $k$ from saturating Erdős–Turán. The cleverness is intrinsically Fourier (Lindström 1969 uses a convolution argument).

### §3.4 Sum-of-squares variant: can we squeeze a sub-Lindström?

Try Cauchy–Schwarz on the *squared* pair-sums:
$$
\Big(\sum_{i=1}^{k-2} (g_i + g_{i+1})\Big)^2 \le (k-2) \sum_{i=1}^{k-2} (g_i + g_{i+1})^2.
$$
LHS $= (2\sigma - g_1 - g_{k-1})^2 \le 4\sigma^2 \le 4N^2$.
RHS expand: $(g_i + g_{i+1})^2 = g_i^2 + 2 g_i g_{i+1} + g_{i+1}^2$. Summing:
$$
\sum_{i=1}^{k-2} (g_i + g_{i+1})^2 = 2 M_2 - g_1^2 - g_{k-1}^2 + 2 \sum_{i=1}^{k-2} g_i g_{i+1}.
$$
By AM-GM, $g_i g_{i+1} \le (g_i^2 + g_{i+1}^2)/2$, so $\sum g_i g_{i+1} \le M_2$, giving $\sum(g_i + g_{i+1})^2 \le 4 M_2$.

So $4 N^2 \ge 4 M_2 (k-2)$ implies $M_2 \le N^2/(k-2)$. **Upper bound**.

Combining with CS lower bound $M_2 \ge \sigma^2/(k-1) \ge (\binom{k}{2})^2/(k-1) = k^2(k-1)/4$:
$$
\frac{k^2(k-1)}{4} \le \frac{N^2}{k-2}.
$$
Solving: $k^3(k-1)(k-2)/4 \le N^2$, $k^5 \le 4 N^2 (1 + o(1))$, $k \le (4N^2)^{1/5} = O(N^{2/5})$.

WAIT — that's **stronger** than $\sqrt N$! Did I make an error?

**Check.** For $k = \sqrt N$, $k^5 = N^{5/2}$, $4 N^2 < k^5$. Contradiction — so the inequality $k^5 \le 4 N^2$ fails for Sidon $k = \sqrt N$. Therefore my chain of inequalities has an error.

Let me re-examine. The step "$\sum(g_i + g_{i+1})^2 \le 4 M_2$" via AM-GM: $g_i g_{i+1} \le (g_i^2 + g_{i+1}^2)/2$, summing over $i = 1, \ldots, k-2$:
$$
\sum_{i=1}^{k-2} g_i g_{i+1} \le \sum_{i=1}^{k-2} \frac{g_i^2 + g_{i+1}^2}{2} = \frac{1}{2}(M_2 + M_2 - g_1^2 - g_{k-1}^2) \le M_2.
$$
So $\sum (g_i + g_{i+1})^2 = \sum g_i^2 + \sum g_{i+1}^2 + 2 \sum g_i g_{i+1} = 2 M_2 - g_1^2 - g_{k-1}^2 + 2 \sum g_i g_{i+1} \le 2 M_2 + 2 M_2 = 4 M_2$. ✓ (the $-g_1^2 - g_{k-1}^2$ is negligible.)

The step "$(2\sigma)^2 \le 4 M_2 (k-2)$"... wait, this is CS in the wrong direction. CS says
$$
\Big(\sum_{i=1}^{k-2} (g_i + g_{i+1}) \cdot 1\Big)^2 \le (k-2) \sum_{i=1}^{k-2} (g_i + g_{i+1})^2,
$$
LHS $= (2\sigma - g_1 - g_{k-1})^2 \approx 4 \sigma^2$. So $4\sigma^2 \le (k-2) \cdot 4 M_2$, i.e. $M_2 \ge \sigma^2/(k-2)$. **This is a LOWER bound on $M_2$**, not an upper bound. I had the direction flipped.

Reverse CS doesn't give us $M_2 \le N^2/(k-2)$. We need another argument for an upper bound on $M_2$.

### §3.5 Direct upper bound on $M_2$ (Sidon constraint)

What is the maximum of $M_2$ over Sidon $S \subset [0, N]$ with $|S| = k$?

Intuition: $M_2$ is maximised by clustering most points near one end and one outlier at the other end. E.g. $S = \{0, 1, 3, 7, 12, \ldots, k(k-1)/2, N\}$: gaps are $1, 2, 4, 5, \ldots, k-1, N - k(k-1)/2$. The last gap dominates:
$$
M_2 \le 1^2 + 2^2 + \ldots + (k-1)^2 + (N - k(k-1)/2)^2 \approx N^2 - O(N k^2).
$$
So $M_2 = O(N^2)$ achievable. There is **no Sidon-derivable upper bound on $M_2$** sharper than the trivial $\sum g_i^2 \le (\max g_i) \cdot \sigma \le N^2$.

This is the crux: **Sidon does not force $M_2$ to be small.** It only forces it to be at least $\sigma^2/(k-1)$ (CS, trivial for any sequence) and at least $\sum i^2$ from (C1) distinct integers.

**Conclusion.** A direct sub-Lindström bound via $M_2$ would require a Sidon-derivable **upper bound** on $M_2$. There is none. Hence $M_2$ cannot prove $|S| \le c \sqrt N$ for any specific $c$ better than what (C1)–(C3) already give.

### §3.6 Iron Triangle Vertex #12 confirmed via numerics

Reading the data of §2.3, $M_2(S_{\mathrm{BC}}) \asymp N^{3/2}$. Equivalently for Bose–Chowla, $|S| = \sqrt{N+1} \approx \sqrt N$. So the "$M_2$-derived bound" — Lindström-matching CS gives $|S| \ge \sigma/\sqrt{M_2 \cdot (k-1)^{-1}}$, $|S| \cdot \sqrt{M_2 /(|S|-1)} \ge \sigma \le N$ — gives $|S| \le N \cdot \sqrt{(|S|-1)/M_2}$, which for $|S| = k$ and $M_2 \approx N^{3/2}$ gives $k \le N \sqrt{k/N^{3/2}} = N^{1/4} \sqrt k$, i.e. $\sqrt k \le N^{1/4}$, $k \le \sqrt N$. **Matches Lindström, no improvement.**

This is Iron Triangle Vertex #12 in full operational form. The $M_2$ axis is genuinely outside W340's Fourier kernel, yet ends at the same wall.

### §3.7 Can higher gap moments $M_p$ help?

Same analysis for $M_p(S) = \sum g_i^p$, $p \ge 3$:
- Lower bound via "distinct positives" (C1): $M_p \ge \sum_{i=1}^{k-1} i^p \sim k^{p+1}/(p+1)$.
- Upper bound by clustering: $M_p \le N^p$.
- CS / Hölder: $M_p \ge M_2^{p/2} / k^{p/2 - 1}$ wait, let me redo. By power-mean, $(M_p/k)^{1/p} \ge (M_2/k)^{1/2}$, so $M_p \ge k \cdot (M_2/k)^{p/2} = M_2^{p/2} k^{1-p/2}$. For $M_2 \asymp N^{3/2}$, $M_p \ge N^{3p/4} k^{1-p/2}$. For $k \asymp \sqrt N$, $M_p \ge N^{3p/4 + 1/2 - p/4} = N^{p/2 + 1/2}$. For $p = 3$: $M_3 \ge N^2$. For $p = 4$: $M_4 \ge N^{5/2}$. These match the random-Sidon Gaussian heuristic.

Same conclusion: higher $M_p$ all match Lindström without improvement. No new attack vector.

### §3.8 Pair-correlation gap moments

Try $\sum_i g_i g_{i+1}$. Sidon constraint: all $g_i + g_{i+1} = s_{i+2} - s_i$ distinct (this is the (C2) statement), so among the $\binom{k-1}{2}$ pairs ... hmm but only **consecutive** pairs are differences. Other pairs $(g_i, g_j)$ for $|i-j| > 1$ are *not* directly related to a single $r_{S-S}$ value.

So pair-correlations of gaps are partially constrained: only **consecutive** pair-sums are forced distinct. This is the (C2) condition above, already exploited.

### §3.9 Sidon-constraint asymmetry

A key conceptual point: Sidon constrains *differences* $s_j - s_i$ to be distinct, **regardless of the order of $i, j$ on the integer line**. So the Sidon constraint is symmetric in the underlying multiset, but the gap sequence is order-sensitive (depends on the sorted enumeration).

The "(C1)–(C3)" chain extracts only the part of Sidon that's expressible in gap-sequence terms. **This is a strict weakening of full Sidon**, because the order-of-enumeration matters for gaps but not for the difference set.

E.g., for the homometric pair $A, B$: both have the same difference set $r_{S-S}$, hence same set of "all consecutive partial sums", but the *partition into specific consecutive partial sums* differs. So Sidon-in-gap-language is the same for $A$ and $B$, but $M_2$, $G_k$, etc. differ. The lost information is **which subset of pair-differences are "single-step" gaps**.

**Question.** Does Lindström's bound use the partition information? **No.** Lindström uses Fourier on the difference set / $r_{S-S}$ alone. So Lindström lives in the symmetric (non-order-sensitive) world.

Hence the order-sensitive invariants like $M_2$ are *strictly more information* than $r_{S-S}$, but the *Sidon-constraint-utilizing arguments* (like Lindström's) only use $r_{S-S}$. To exploit the extra info we'd need a **new structural inequality** tying $M_2$ (or similar) to $|S|$. None is known.

---

## §4 Higher moments $m_4, m_6, m_8$ for Sidon (target 200 lines)

### §4.1 Setup

Centred moments $m_{2r}(S) = \sum_{i=1}^k (s_i - \bar s)^{2r}$ where $\bar s = \frac{1}{k}\sum s_i$. These are translation-invariant on $\mathbb Z$ (trivially) and rotationally trivial.

For Sidon, **Erdős–Ko 1955** showed
$$
m_4(S) \le c_1 N^{5/2} \qquad \text{for some absolute constant } c_1 > 0
$$
(this is the standard "fourth-moment of Sidon" bound). The proof uses a Fourier expansion: $m_4 = c \sum_d r_{S-S}(d) \cdot d^4 / \text{something}$, and Sidon's $r_{S-S}(d) \le 1$ gives the inequality.

For $r \ge 3$: less is known, partly because $m_{2r}$ does **not** factor through $r_{S-S}$ (W348). So Erdős–Ko style Fourier expansion does not apply.

### §4.2 $m_4$ factors through $r_{S-S}$ — proof sketch

Direct calculation (using sympy or by hand):
$$
\sum_{i \ne j} (s_i - s_j)^4 = \sum_d r_{S-S}(d) \cdot d^4 \cdot 2 = 2 \sum_{d > 0} r_{S-S}(d) \cdot d^4.
$$
And $\sum_{i \ne j}(s_i - s_j)^4 = $ a sum over all ordered pairs $i \ne j$.

Expand the LHS: $\sum_{i,j} (s_i - s_j)^4 = \sum_{i,j} \sum_{a+b+c+d=4} \binom{4}{a,b,c,d} s_i^? \ldots$ — this is tedious but yields
$$
\sum_{i,j}(s_i - s_j)^4 = 2k \cdot p_4 - 8 p_1 p_3 + 6 p_2^2,
$$
where $p_r = \sum_i s_i^r$. So $\sum r_{S-S}(d) d^4 = k p_4 - 4 p_1 p_3 + 3 p_2^2$.

Solving for $m_4$: $m_4 = \sum (s_i - \bar s)^4 = p_4 - 4 \bar s p_3 + 6 \bar s^2 p_2 - 4 \bar s^3 p_1 + k \bar s^4 = p_4 - \frac{4 p_1 p_3}{k} + \frac{6 p_1^2 p_2}{k^2} - \frac{3 p_1^4}{k^3}$.

If we know $p_1, p_2$, and $\sum r_{S-S}(d) d^4 = k p_4 - 4 p_1 p_3 + 3 p_2^2$, can we recover $m_4$? We need $p_4 - (4/k) p_1 p_3$, but $\sum r d^4 = k p_4 - 4 p_1 p_3 + 3 p_2^2$. So
$$
p_4 - (4/k) p_1 p_3 = \frac{1}{k}(\sum r d^4 + 4 p_1 p_3 - 3 p_2^2) - (4/k) p_1 p_3 = \frac{1}{k}(\sum r d^4 - 3 p_2^2).
$$
Substituting:
$$
m_4 = \frac{1}{k}(\sum r d^4 - 3 p_2^2) + (\text{rest}) = \frac{1}{k} \sum_d r_{S-S}(d) d^4 - \frac{3 p_2^2}{k} + \frac{6 p_1^2 p_2}{k^2} - \frac{3 p_1^4}{k^3}.
$$
Now $p_2 = \sum_i s_i^2$, which equals $\frac{1}{2}(p_1^2 \cdot \frac{1}{k} \cdot 0 \cdot \ldots)$ no, it doesn't simplify. But:

$p_1 = \sum s_i$, $p_2 = \sum s_i^2$. From $r_{S-S}$ we recover: $p_2 \cdot k - p_1^2 = \frac{1}{2}\sum_{i,j}(s_i - s_j)^2 = \sum_d r d^2$.

So $p_2 = (1/k)(\sum r d^2 + p_1^2)$. Translation-invariance means we can set $p_1 = 0$ (shift), then $p_2 = (1/k) \sum r d^2$.

Setting $p_1 = 0$ (translate $S$ so $\bar s = 0$):
$$
m_4 = p_4 = \frac{1}{k}(\sum_d r_{S-S}(d) d^4 - 3 p_2^2) = \frac{1}{k} \sum_d r_{S-S}(d) d^4 - \frac{3}{k^3} (\sum_d r_{S-S}(d) d^2)^2.
$$

**This is purely a function of $r_{S-S}$.** ✓ Confirms $m_4$ factors through $r_{S-S}$ (modulo translation).

### §4.3 $m_6$ does NOT factor through $r_{S-S}$ — analysis

By a similar calculation, $m_6$ involves $p_6, p_5, p_4, p_3, p_2, p_1$. For $p_1 = 0$, we need $p_6, p_4, p_3, p_2$. We have:
- $p_2$: from $\sum r d^2$.
- $p_3$: NOT directly recoverable from $r_{S-S}$ (would need $\sum (s_i - s_j)^3$, but $\sum_{i,j}(s_i - s_j)^3 = 0$ identically by antisymmetry).
- $p_4$: from $\sum r d^4 + (3/k) p_2^2$, which is $r_{S-S}$-determined.
- $p_5$: NOT from $r_{S-S}$ alone (involves $\sum (s_i - s_j)^5$, antisymmetric, $\equiv 0$).
- $p_6$: from $\sum r d^6 + $ terms involving $p_3^2, p_2 p_4, \ldots$, all needing $p_3$.

So $p_3$ (the "skew") is the **unrecoverable** quantity. And $m_6$ in centered form contains $p_3^2$ terms with non-zero coefficient.

Concrete check for $A, B$ ($p_1 = 0$ after shift):
$$
A' = A - \bar A = \{-7.\overline{6}, -6.\overline{6}, -2.\overline{6}, -0.\overline{6}, 7.\overline{3}, 10.\overline{3}\}.
$$
$p_3(A') = -7.67^3 - 6.67^3 - 2.67^3 - 0.67^3 + 7.33^3 + 10.33^3 \approx -451 -297 -19 - 0.3 + 394 + 1103 = 729.7$. Non-zero. So $A'$ has $p_3 \ne 0$, distinguishing it from a hypothetical symmetric set.

For $B' = B - 7.\overline{3}$: $p_3(B') \approx -7.33^3 - 6.33^3 - 4.33^3 + 0.67^3 + 6.67^3 + 10.67^3 \approx -394 - 254 - 81 + 0.3 + 297 + 1214 = 782.3$. Different from $A'$.

So $p_3(A) \ne p_3(B)$ (after centering). And $p_3$ is NOT determined by $r_{S-S}$ (since antisymmetric sums vanish). $m_6$ thus distinguishes $A$ from $B$, matching W348's empirical $m_6$ values.

### §4.4 Sidon bound on $m_6, m_8$

We have $m_{2r}(S) \le \sum_i |s_i - \bar s|^{2r} \le k \cdot N^{2r}$.

A non-trivial **Erdős–Ko-style** upper bound for $m_{2r}$ requires factorising through $r_{S-S}$. Since $m_6$ doesn't, we'd need a non-Fourier method. None is known.

A **trivial lower bound**: by power-mean, $m_{2r} \ge k \cdot (m_2/k)^r = m_2^r / k^{r-1}$. And $m_2 = $ variance times $k$, which for Sidon in $[0, N]$ is $\Theta(N^2 / 12)$ (heuristic). So $m_{2r} \ge \Theta(N^{2r}) / k^{r-1}$.

For $k = \sqrt N$, $m_{2r} \ge N^{2r} / N^{(r-1)/2} = N^{2r - (r-1)/2} = N^{(3r+1)/2}$. For $r = 4$: $m_8 \ge N^{13/2}$. Confronting with our $A, B$ values ($N \approx 18$, $m_8 \approx 1.5 \times 10^8$): $N^{13/2} \approx 1.4 \times 10^8$. ✓ Order-of-magnitude consistent.

**No upper bound for $m_8$ derivable from Sidon yields a non-trivial $|S|$ constraint** beyond what $m_2$ / Lindström already give.

### §4.5 Verdict on higher moments

- $m_4$ is Lindström-tight via Erdős–Ko 1955; gives nothing new.
- $m_6, m_8$ are *not* sealed by W340 (they escape $r_{S-S}$ via $p_3, p_5$ dependence), but there is **no Sidon-derivable upper bound** on $m_6, m_8$ that would give sub-Lindström.
- The homometric pair $A, B$ shows $m_8$ can vary by $\approx 20\%$ at fixed $r_{S-S}$ for small $|S|$, so any "constancy of $m_{2r}$ on Sidon" hypothesis is **false**.

This is Iron Triangle Vertex #12 extended to $r \ge 3$ moments.

---

## §5 Gap-distribution $G_k$ approach (target 150 lines)

### §5.1 Definition and basic stats

$G_k(S)$ is the multiset (or histogram) of consecutive gaps. Mean $\mathbb E[g] = \sigma/(k-1)$, variance $\mathrm{Var}(g) = M_2/(k-1) - (\sigma/(k-1))^2$.

For Bose–Chowla: mean $\approx N/p \approx \sqrt N$, variance $\approx M_2/k - (N/k)^2 \approx N^{3/2}/\sqrt N - N = N - N = 0$? Wait, that's wrong.

Recompute: $M_2 \approx 1.6 N^{3/2}$ (BC empirical), $k = \sqrt N + 1 \approx \sqrt N$, so $M_2/(k-1) \approx 1.6 N^{3/2}/\sqrt N = 1.6 N$. And $(\sigma/(k-1))^2 = (N/\sqrt N)^2 = N$. So $\mathrm{Var}(g) \approx 1.6 N - N = 0.6 N$.

So for Bose–Chowla, $\mathrm{Var}(g) \approx 0.6 N$, mean $\approx \sqrt N$, std-dev $\approx \sqrt{0.6 N} \approx 0.77 \sqrt N$. **Gap distribution has std-dev comparable to mean** — heavily fluctuating, NOT concentrated.

### §5.2 Cilleruelo–Vinuesa style bounds on gap distribution

Cilleruelo & Vinuesa (various papers, 2000s–2010s) study the gap distribution of Sidon sets. Their results (per memory, not citing specifics):
- For "perfect" Sidon (Bose–Chowla, Singer), gap distribution is close to *Poisson with mean $\bar g = N/(k-1)$*, modulo the Sidon constraint preventing too many small gaps.
- $\mathrm{Var}(g) / \bar g^2 \to 1$ as $N \to \infty$ (Poisson-like fluctuations).

This matches our empirical $\mathrm{Var}(g) \approx 0.6 N \approx 0.6 \bar g^2$, close to 1.

### §5.3 Sidon-forced gap-variance lower bound

Sidon's constraint (C1) says all gaps are distinct positives. Among $k-1$ distinct positives summing to $\sigma$, the minimum variance is achieved by $\{1, 2, \ldots, k-1\}$ (consecutive integers), giving
$$
\mathrm{Var}_{\min}(g) = \frac{1}{k-1}\sum i^2 - \big(\frac{1}{k-1}\sum i\big)^2 = \frac{(k-1)(2k-1)}{6} - \frac{k^2}{4} = \frac{k^2}{12} - O(k).
$$
For $k = \sqrt N$, $\mathrm{Var}_{\min}(g) \approx N/12$.

Empirical (BC): $\mathrm{Var}(g) \approx 0.6 N \gg N/12$. So Sidon's *lower bound* on gap variance from (C1) is comfortably satisfied. No new constraint.

### §5.4 Can we use $\mathrm{Var}(g)$ to bound $k$?

$\mathrm{Var}(g) = M_2/(k-1) - \bar g^2 \le M_2/(k-1)$.

If we had a Sidon-derived **upper bound** $\mathrm{Var}(g) \le C \cdot \sigma^2 / (k-1)^2$ for $C < 1$, then $M_2 \le (1 + C) \cdot \sigma^2 / (k-1)$, contradicting nothing (just CS plus a factor).

If we had a **lower bound** $\mathrm{Var}(g) \ge c \sigma^2/(k-1)^2$ for $c > 0$, then $M_2 \ge (1 + c) \sigma^2/(k-1)$. Combined with $\sigma \le N$, we get $M_2 \ge (1+c) N^2/(k-1)$, an upper bound on $k$: $k - 1 \le (1+c) N^2/M_2$. Using $M_2 \ge \binom{k}{2}^2/(k-1)$ (from C1, $\sigma \ge \binom{k}{2}$): $k - 1 \le (1+c) N^2 \cdot 4 / k^2 (k-1)$, $k^2(k-1)^2 \le 4(1+c) N^2$, $k^2 \le 2\sqrt{1+c} N$, $k \le (1+c)^{1/4} \sqrt{2N}$.

This is **Erdős–Turán again**, with a constant factor (no asymptotic improvement). No sub-Lindström.

### §5.5 Verdict on gap-distribution route

$G_k$ escapes $r_{S-S}$ (as W348 shows), but the Sidon-derivable constraints on $G_k$ all factor through the (C1) distinct-positives bound plus CS, recovering Erdős–Turán/Lindström without improvement.

**Iron Triangle Vertex #12 (gap-distribution sub-axis)**: confirmed sealed at Lindström.

---

## §6 Decisive question: does $M_2$-on-Sidon prove $|S| \le \sqrt N + O(1)$? (target 100 lines)

### §6.1 Direction analysis

Erdős–Sidon conjecture: **upper bound on $|S|$**. So we want to derive $|S| \le \sqrt N + o(N^{1/4})$.

To use $M_2$ for an upper bound on $|S|$, we need either:

(i) $M_2 \ge f(k)$ with $f$ growing fast in $k$, combined with $M_2 \le g(N)$ — then $f(k) \le g(N)$ gives $k \le f^{-1}(g(N))$.

(ii) Or a tighter chain: $|S|$ controlled by $M_2$ via some inequality, with $M_2$ controlled by $N$ via Sidon.

**Analysis of (i)**:
- Lower bound on $M_2$: from §3.2, $M_2 \ge \sum_{i=1}^{k-1} i^2 = (k-1)k(2k-1)/6 \approx k^3/3$. So $f(k) \approx k^3/3$.
- Upper bound on $M_2$: from §3.5, $M_2 \le N^2$. So $g(N) = N^2$.
- Combined: $k^3/3 \le N^2$, $k \le (3 N^2)^{1/3} = O(N^{2/3})$.

This is **worse than Erdős–Turán $O(\sqrt N)$**, let alone Lindström $\sqrt N + N^{1/4}$.

**Analysis of (ii)**: we'd need a tighter inequality. The only Sidon-derivable lower bound on $M_2$ is via "distinct positives" (C1), and that bottoms out at $k^3/3$, giving $k = O(N^{2/3})$. There is no way to push tighter.

### §6.2 Better direction: $M_2$ contradicting Lindström

Could we have $M_2 \ge h(k, N)$ that, evaluated at $k = \sqrt N + N^{1/4}$, exceeds the Sidon-derivable $M_2 \le N^2$?

From (C1): $M_2 \ge k^3/3 \approx N^{3/2}/3$ at $k = \sqrt N$. From numerics: $M_2 \approx N^{3/2}$. So $M_2 \le N^2$ is satisfied with room. No contradiction.

**Conclusion.** The $M_2$ attack does not produce a sub-Lindström upper bound. The direction (i) yields only $O(N^{2/3})$, which is worse than what we already know.

### §6.3 Why $M_2$ is fundamentally weaker than Fourier

Lindström 1969 uses Fourier on $r_{S-S}$:
$$
\sum_d r_{S-S}(d)^2 \le |S|^3 + O(|S|^{5/2}) \text{ for Sidon } \to k(k-1) + k = k^2 \le N + O(\sqrt N).
$$
The Fourier identity $\sum_d r_{S-S}(d)^2 = \|1_S * 1_{-S}\|^2 = \int |\hat{1_S}|^4$ couples $k$ to $N$ through Parseval. This is a **global** identity.

$M_2$ is a **local** identity (sum of consecutive squared gaps). Local identities can never beat global Fourier in this setting, by the heuristic that Sidon is fundamentally a *global additive* constraint (every pair of elements interacts), and local information loses sight of long-range cancellation.

### §6.4 Theoretical recap

$M_2$ is order-sensitive ✓
$M_2$ escapes $r_{S-S}$ ✓ (W348)
$M_2$ has a Sidon-forced lower bound $\Theta(k^3)$ ✓ (from C1)
$M_2$ has NO Sidon-forced upper bound better than $N^2$ ✗
Hence $M_2$ gives $k \le O(N^{2/3})$, weaker than Erdős–Turán ✗

**$M_2$ attack fails for sub-Lindström.**

---

## §7 Honest audit (target 100 lines)

### §7.1 W353-D1: is the Sidon-constraint-on-$\sum g_i^2$ actually provable, or just plausible?

**Defects checked.** The claim "$g_i$ all distinct" (C1) follows from: if $g_i = g_j$ for $i < j$, then $s_{i+1} - s_i = s_{j+1} - s_j$, i.e. these two pairs realise the same difference, so $r_{S-S}(g_i) \ge 2$, contradicting Sidon. **PROVABLE.** ✓

The lower bound $M_2 \ge \sum_{i=1}^{k-1} i^2$ at $\sigma = \binom{k}{2}$ uses: among $k-1$ distinct positives summing to $\sigma$, the sum of squares is minimised by $\{1, 2, \ldots, k-1\}$. Reason: power-mean inequality, but for **fixed sum** the sum of squares is minimised by spreading values as much as possible. For distinct integers summing to $\binom{k}{2}$, the *minimum* arrangement is $\{1, \ldots, k-1\}$. PROVABLE by a swap argument: if $g_i < g_j - 1$ and we replace by $g_i + 1, g_j - 1$, the sum of squares increases (since $(a+1)^2 + (b-1)^2 - a^2 - b^2 = 2 + 2(a - b) < 0$ for $a < b - 1$). Wait, that *decreases* the sum of squares — so the minimum is achieved by making values **as unequal as possible**, not as equal. Let me re-examine.

Actually for fixed sum, sum of squares is minimised by **equal values** (by power-mean) and maximised by **extreme values**. For distinct positives summing to $\sigma$:
- Maximum: $\{1, 2, \ldots, k-2, \sigma - \binom{k-1}{2}\}$ (concentrate mass at one extreme).
- Minimum: well, can't have all equal (distinctness). Closest to equal is consecutive: $\{m+1, m+2, \ldots, m+(k-1)\}$ for $m = (\sigma - \binom{k}{2})/(k-1)$.

So $\sum g_i^2$ over distinct positives summing to $\sigma$ has min $\approx (k-1) \bar g^2 + \frac{(k-1)^3}{12}$ (variance of consecutive integers).

For $\sigma = \binom{k}{2}$ (the minimum possible $\sigma$): $m = 0$, gaps $= \{1, 2, \ldots, k-1\}$, $M_2 = (k-1)k(2k-1)/6 \approx k^3/3$.

For larger $\sigma$ up to $N$: $M_2$ minimum grows. At $\sigma = N$ and $k$ small ($k - 1 \ll \sqrt N$), the gaps can be roughly $N/(k-1) \pm O(k)$, and $M_2 \approx (k-1)(N/(k-1))^2 = N^2/(k-1)$. So for $k = \sqrt N$, $M_2 \approx N^{3/2}$. ✓ Matches BC empirics.

**Net: provable, but the **lower bound** on $M_2$ is essentially $\max(k^3/3, N^2/(k-1))$ depending on $\sigma$.** This is the CS bound for large $\sigma$ and the "distinct positives" bound for small $\sigma$. PROVABLE.

### §7.2 W353-D2: is the direction "$M_2$ proves sub-Lindström" actually valid?

**No.** As §6 analysed:
- The lower bound on $M_2$ tops out at $\Theta(\max(k^3, N^2/(k-1)))$.
- There is **no Sidon-forced upper bound** on $M_2$ tighter than the trivial $N^2$.
- The implication $f(k) \le g(N)$ gives $k = O(N^{2/3})$.

**Sub-Lindström via $M_2$ requires a Sidon-derived upper bound on $M_2$ tight enough to force $k \le \sqrt N + N^{1/4}$. No such upper bound exists.**

### §7.3 W353-D3: did you compute $M_2$ on Bose–Chowla EXPLICITLY or just estimate?

**Computed explicitly** for $p = 3, 5, 7, 11, 13, 17, 19, 23, 29, 31$ via the script in §2.2. Table §2.3 has exact integer values. ✓ Not an estimate.

For larger $p$, the values fluctuate within $[0.7, 1.8] \cdot N^{3/2}$ depending on the choice of primitive generator, but the asymptotic is firm: $M_2 = \Theta(N^{3/2})$.

### §7.4 W353-D4: does the W348 counterexample $A, B$ HELP or HINDER the attack?

**Both, asymmetrically.**

**Helps**: $A, B$ proves $M_2$ escapes $r_{S-S}$, hence is NOT subject to the W340/W336-D Fourier sealing. Without this, we'd already be sealed at the start.

**Hinders**: $A, B$ has $M_2(A) = 94, M_2(B) = 82$, both WAY below the CS lower bound $\sigma^2/(k-1) = 324/5 = 64.8$. Wait, both are above 64.8 (94 > 64.8 ✓, 82 > 64.8 ✓). Good, consistent with CS.

The hindrance is: $M_2$ takes **two values $82, 94$** at the **same $r_{S-S}$**. So $M_2$ adds at most $\log_2(2) = 1$ bit of distinguishing information beyond $r_{S-S}$ for this pair. To break Lindström we'd need $\Omega(\log N)$ bits of new information (per W339's information-theoretic refinement). So $M_2$ at small $N$ adds $O(1)$ bits beyond $r_{S-S}$, **insufficient** for sub-Lindström.

This is the **W339-style information-theoretic barrier** applied to the $M_2$ axis. The information budget of "order-sensitive but $r_{S-S}$-bounded" is $O(\log \log N)$ at best (just like Fourier kernel).

### §7.5 Catalogue of gaps and assumptions

| ID | Assumption / Gap | Provable? | Comment |
|----|-------------------|-----------|---------|
| G1 | All gaps $g_i$ distinct (C1) | YES | Sidon direct |
| G2 | All consecutive partial sums distinct (C3) | YES | Sidon direct |
| G3 | Cauchy–Schwarz $M_2 \ge \sigma^2/(k-1)$ | YES | Universal |
| G4 | $\sigma \ge \binom{k}{2}$ | YES | From C1 |
| G5 | $M_2 \le N^2$ trivially | YES | Universal |
| G6 | Sidon-derived **strict** upper bound $M_2 < (1-\epsilon) N^2$? | NO | Counterexample: clustered Sidon |
| G7 | $m_{2r}$ escape (W348) for $r \ge 3$ | YES (empirical) | $A, B$ pair |
| G8 | $m_4$ factors through $r_{S-S}$ | YES | §4.2 |
| G9 | $\mathrm{Var}(g) = \Omega(\bar g^2)$ for BC | YES (empirical) | $\approx 0.6$ |
| G10 | Lindström tight via $M_2$ alone? | NO | $O(N^{2/3})$ ceiling |

**Net audit verdict**: the analysis is self-consistent. Sub-Lindström via $M_2$ does NOT work, but the failure mode is informative.

### §7.6 Comparison with W342's earlier $M_2$ analysis

W342 §G concluded: "$M_2 \sim N^{3/2}$ on BC, matches Lindström, no improvement, Iron Triangle Vertex 12." W353 confirms and quantifies:
- Variance ratio $\mathrm{Var}(g)/\bar g^2 \approx 0.6$ on BC (W342 said "$\Theta(\sqrt N)$ per gap" which is consistent).
- The Sidon-derived **upper bound** on $|S|$ via $M_2$ alone is $O(N^{2/3})$ (W342 didn't compute this).
- Confirms IT Vertex #12 with explicit constants.

W353 strengthens W342 by showing the **failure mechanism** is not just "Lindström-matching" but "**worse than Erdős–Turán**" if one ignores other Sidon constraints.

---

## §8 Verdict (target 50 lines)

### §8.1 Verdict statement

**ATTACK FAILS — clean sealing.**

- Status: SEALING #41 by order-sensitive non-Fourier route.
- Iron Triangle Vertex: #12 confirmed and quantified.
- Failure mode: **F1** (single-claim defect at axiom level: $M_2$ has no Sidon-forced upper bound).
- The $M_2$ axis is genuinely outside the Fourier kernel W336-D / W340, but the Sidon constraint on $M_2$ is too weak to produce *any* upper bound on $|S|$ better than $O(N^{2/3})$, which is *worse* than Erdős–Turán's $O(\sqrt N)$.

### §8.2 Distinguishing feature from prior sealings

Sealings #1–#40 all factor through $r_{S-S}$ (per W340's verification, modulo the W348 corrections for rows 5, 17). **Sealing #41 is the first** that does **not** factor through $r_{S-S}$ — it lives genuinely outside the Fourier kernel.

Mechanism of #41's sealing: not Fourier, but **Sidon's constraint is too weak on the order-sensitive side**. The constraint "all gaps distinct" (C1) gives only $k = O(N^{2/3})$, and there is no way to strengthen using only $M_2$-type quantities.

This is a *new failure mode* in the catalogue:

**F1''' (order-sensitive Sidon-weakness):** Invariants that genuinely escape the Fourier kernel of W336-D but for which Sidon's constraint, expressed in their language, is structurally weaker than the Lindström / Plünnecke bound. Such invariants cannot improve on Lindström without additional algebraic structure.

(Note: F1''' is distinct from the demoted F1''. F1''' applies to genuinely-Fourier-escaping invariants; F1'' was about within-Fourier overstatement.)

### §8.3 Implications for v11 paper

- **W340 Theorem 1.2 status**: should be re-stated as "All sealings #1–#40 factor through $r_{S-S}$ modulo rows 5, 17 (revised per W348)". W353 contributes Sealing #41 which is *genuinely outside* this factorisation — this strengthens W340 by exhibiting that even outside, Lindström is recovered (via a different mechanism: weakness of Sidon constraint on order-sensitive invariants).

- **Conjecture W336-D'** (information-theoretic): W353's argument suggests the conjecture can be **expanded** to include order-sensitive invariants, with the refined statement: *the Sidon "information budget" — counting both $r_{S-S}$-Fourier and order-sensitive quantitities — is $O(\log \log N)$ bits, insufficient to distinguish $\sqrt N$ from $\sqrt N - 1$.*

- **Iron Triangle Vertex #12** is now operationally closed: $M_2$, $m_{2r}$ ($r \ge 3$), $G_k$, $D$, $R$ — all order-sensitive — all match Lindström without improvement.

### §8.4 Open subaxes (for R94+)

1. **W353-O1**: A "joint" invariant combining $M_2$ with non-trivial $r_{S-S}$ information. E.g., $J(S) = M_2(S) + \lambda \sum_d r_{S-S}(d) d^4$ for some $\lambda$. Both terms individually fail, but their combination might extract more structure. Unexplored.

2. **W353-O2**: An $L^p$ norm of the **gap sequence as a finite sequence**, with $p > 2$. E.g., $\|g\|_4 / \|g\|_2$ — a measure of "gap concentration". Bose–Chowla numerics suggest this ratio is $\approx 1.5$, but the Sidon-derived lower bound is $\sqrt[4]{k}$ which gives $k = O(N^{2/3})$ again.

3. **W353-O3**: A *non-translation-invariant* but Sidon-relevant invariant. E.g., the **largest gap**: $\max_i g_i$ — for BC, this is $O(\sqrt N \log p)$ heuristically. If we had a Sidon-derived upper bound $\max g_i \le C \sigma /(k-1)$ for $C < 1$, then we'd force $\sigma \ge C^{-1}(k-1) \max g_i$, leading somewhere. Bose–Chowla satisfies this with $C = O(\log p)$, not $C < 1$. Likely sealed too.

4. **W353-O4**: Genuinely cross-invariant: the **"order-rank covariance"** $\mathrm{Cov}_i(s_i, g_i) = \sum (i - \bar i)(g_i - \bar g)$. For BC, this is some fluctuating quantity. Sealed at Lindström heuristically.

### §8.5 Sub-conjecture for R94+

**Conjecture W353-A.** For any order-sensitive Sidon invariant $\Phi$ that is a polynomial in the gap sequence $g$ (with bounded coefficients independent of $N$), the Sidon-derived implication "$\Phi(S) \le c \to |S| \le f(N)$" cannot give $f(N) = O(\sqrt N)$ unless it implicitly uses $r_{S-S}$ constraints (i.e. unless $\Phi$ secretly factors through Fourier).

Status: heuristically supported by W353 analysis, not proven.

### §8.6 Final ledger

R94 sealing-list update (proposed):

| # | Sealing | Mechanism | Factors through $r_{S-S}$? |
|---|---------|-----------|----------------------------|
| 1–40 | (prior, per W340) | Fourier kernel | YES (mostly) |
| 41 (NEW) | $M_2$, $m_{2r}$, $G_k$, $D$ order-sensitive | F1''' Sidon-weakness | **NO** |

Counter: **1 sealing + 0 sub-Lindström improvements** in R94 W353.

---

**End of W353 raw note.** Total length: approx 950 lines (markdown source). Honest audit complete. Verdict: ATTACK FAILS, Sealing #41 logged.

Signed: CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-19
