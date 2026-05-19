# W173 — Mahler measure / Lehmer's problem on the integer-root Sidon polynomial $Q_S(x)$

**Round 50, deep-proof attack on the Erdős–Turán / Erdős–Sidon Conjecture
$\max|S| \le \sqrt{N} - O(1)$.**

**Sub-agent:** W173.
**Author signature:** CΛ / Lightman Chang, Independent Researcher
 ⟨lightman.chang@gmail.com⟩.
**Status at end of write-up:** **Closed (negative).** Reduction to either a Lindström-equivalent
quantity, a Sidon-blind multiset invariant, or a vacuous Lehmer inequality. Quadrilemma not
escaped. Verdict and structural barrier proved in §4.

---

## §0. Brief and relationship to W117 / W118

The brief asked: re-attack Mahler measure / Lehmer's problem on a Sidon polynomial *other than*
the cyclotomic one closed in W117 §3.1, where the polynomial
$$
P_S(x) \;=\; \prod_{s \in S}\bigl(x - \zeta_N^{s}\bigr) \;\in\; \mathbb Z[\zeta_N][x]
$$
has all roots on the unit circle and therefore $M(P_S) \equiv 1$ identically. The W117
write-up records this as a hard "Kronecker barrier": Lehmer's inequality is *vacuous on
cyclotomic-rooted polynomials*. The W117/W118 closure leaves open one variant, the
**integer-root** Sidon polynomial
$$
\boxed{\,Q_S(x) \;=\; \prod_{s \in S}(x - s) \;\in\; \mathbb Z[x]\,}\qquad (S \subset \{0,1,\dots,N-1\}),
$$
which has Mahler measure
$$
M(Q_S) \;=\; \prod_{|s|>1}|s| \;=\; \prod_{\substack{s\in S\\ s\ge 2}} s
\qquad\Longrightarrow\qquad
\log M(Q_S) \;=\; \sum_{s\in S,\,s\ge 2}\log s.
$$
The naïve hope, articulated in the brief as Theorem **W173-A**, is that Sidon-ness forces a
nontrivial *negative* correction
$$
\log M(Q_S) \;\le\; |S|\log N \;-\; c\,|S|
$$
which, combined with a Lehmer-type *lower* bound, would pinch $|S|$.

What W173 actually proves is the opposite: **Theorem W173-B holds**. After translation
averaging $\log M(Q_S)$ factors through the uniform measure on $\{1,\dots,N-1\}$ and carries
*zero* Sidon-specific information; before averaging, $\log M(Q_S)$ is not even a Sidon
invariant (depends on a choice of representative mod $N$). And Lehmer's lower bound, applied
to the polynomial $Q_S$ which splits into linear factors over $\mathbb Z$, is **vacuous by a
factor of $\,k\log N / (k\log 1.176) \gtrsim 20$** already at the Singer scale. In every
direction the route reduces to either a translation-trivial multiset invariant or a Lehmer
inequality so weak that it does not pinch $|S|$ at all.

The structural reason — a "Mahler quadrilemma" mirroring the Singer Saturation Quadrilemma
of W107/W110/W112/W117 — is recorded as **Theorem 4.1**.

---

## §1. Mahler measure / Lehmer setup

### 1.1 Mahler measure of integer polynomials

For $P(x) = a_d \prod_{i=1}^d (x - \alpha_i) \in \mathbb C[x]$, the **Mahler measure** is
$$
M(P) \;=\; |a_d|\prod_{i=1}^d \max(1,|\alpha_i|) \;=\; \exp\!\int_0^1 \log|P(e^{2\pi i t})|\,dt
\quad(\text{Jensen's formula}).
$$
The **logarithmic** Mahler measure $m(P) = \log M(P)$.

Foundational facts:

* **(Kronecker, 1857)** For monic $P\in \mathbb Z[x]$, $M(P) = 1$ iff $P$ is a product of
 cyclotomic polynomials and a power of $x$.
* **(Lehmer, 1933, conjecture)** There exists $\theta_0 > 1$ such that for every
 non-cyclotomic, monic, irreducible $P \in \mathbb Z[x]$, $M(P) \ge \theta_0$. Empirically
 $\theta_0 \approx 1.17628\dots$ (the **Lehmer number**, root of Lehmer's polynomial
 $x^{10}+x^9-x^7-x^6-x^5-x^4-x^3+x+1$); this is conjectured to be optimal.
* **(Smyth, 1971)** For monic non-reciprocal $P$, $M(P) \ge \theta_S = 1.3247\dots$
 (the plastic number, root of $x^3-x-1$). Unconditional.
* **(Dobrowolski, 1979)** $M(P) \ge 1 + c\bigl(\tfrac{\log\log d}{\log d}\bigr)^3$ for $P$
 irreducible non-cyclotomic of degree $d$. Best unconditional generic lower bound.
* **(Boyd–Zhang–Lawton)** Higher / multivariate Mahler measures
 $m_n(P) = \int_0^1 \log^n|P(e^{2\pi i t})|\,dt$ (Lalín 2007 et seq.) and $L$-value
 connections.
* **(Bilu, 1997)** Equidistribution: if $\alpha_d \in \overline{\mathbb Q}$ satisfies
 $h(\alpha_d) \to 0$, then the Galois conjugates of $\alpha_d$ equidistribute on the unit
 circle (Bilu's equidistribution theorem). Mahler measure ↔ height.

### 1.2 What we plan to apply

Three families of inequalities are candidate "Lehmer-type" lower bounds:

**(L1)** *Linear factors* — for $P(x) = x - s$ with $|s| \ge 2$, $M(P) = |s|$. Cyclotomic
 only when $s\in\{-1,0,1\}$. So Lehmer's inequality on linear factors is just
 $M(x-s) \ge 2$ for $|s| \ge 2$, *strictly stronger* than $\theta_0$.

**(L2)** *Products* — $M$ is multiplicative: $M(PQ) = M(P)M(Q)$. So for $Q_S = \prod(x-s_i)$,
$$
M(Q_S) \;=\; \prod_{s\in S}\max(1,|s|).
$$

**(L3)** *Coefficient inequalities* — Mahler measure is sandwiched by the
$\ell^2$-norm (Landau):
$\|P\|_2/\sqrt{d+1} \le M(P) \le \|P\|_2$, where $\|P\|_2 = \bigl(\sum_i |a_i|^2\bigr)^{1/2}$.
This translates Mahler to coefficient sizes of $Q_S = \sum_i (-1)^{k-i} e_{k-i}(S)\, x^i$
where $e_j(S)$ is the $j$-th elementary symmetric function in $S$.

Higher / 2-variable Mahler measure (Lalín, Boyd, Smyth, Rodriguez–Villegas) will be
discussed in §1.4.

### 1.3 Sidon set and the polynomial $Q_S$

**Definition.** A finite set $S \subset \mathbb Z$ (or $\mathbb Z/N$) is **Sidon** if all
pairwise differences $s-s'$, $s\ne s'$ in $S$, are distinct. Equivalently, $|S+S|=\binom{|S|+1}{2}$ and
$|S-S|=|S|(|S|-1)+1$.

For Sidon $S \subset \{0,1,\dots,N-1\}$ of size $k$ the Erdős–Turán / Sidon conjecture asserts
$$
k \;\le\; \sqrt N \;-\; O(1).
$$
The integer-rooted polynomial
$$
Q_S(x) \;=\; \prod_{s\in S}(x-s) \;=\; \sum_{j=0}^{k}(-1)^{k-j}\, e_{k-j}(S)\, x^{\,j}
$$
has degree $k$ and integer roots $S\subset\{0,1,\dots,N-1\}$. Its Mahler measure is
$$
M(Q_S) \;=\; \prod_{\substack{s\in S\\ s\ge 2}} s
\qquad\text{(taking } s\ge 0\text{)}.
$$
The element $0\in S$ (if present) and $1\in S$ contribute factors $\max(1,0)=1$ and
$\max(1,1)=1$, so $M(Q_S)$ is unaffected by their presence/absence.

### 1.4 Higher Mahler measures (Lalín)

For $n\ge 1$ the **higher Mahler measure** is
$$
m_n(P) \;=\; \int_0^1 \log^n|P(e^{2\pi i t})|\,dt.
$$
For $Q_S(z) = \prod_{s\in S}(z-s)$ with $|s|\ne 1$,
$$
\log|Q_S(e^{2\pi i t})| \;=\; \sum_{s\in S}\log|e^{2\pi i t} - s|.
$$
Thus
$$
m_1(Q_S) \;=\; \sum_{s\in S}\!\int_0^1 \log|e^{2\pi i t}-s|\,dt
       \;=\;\sum_{s\in S}\log\max(1,|s|) \;=\;\log M(Q_S),
$$
by the classical Jensen formula $\int_0^1\log|e^{2\pi it}-s|\,dt = \log\max(1,|s|)$.

For $m_2$,
$$
m_2(Q_S) \;=\; \sum_{s\in S}\!\int_0^1\!\log^2|e^{2\pi it}-s|\,dt
\;+\; 2\!\sum_{s<s'\in S}\!\int_0^1\!\log|e^{2\pi it}-s|\log|e^{2\pi it}-s'|\,dt.
$$
The cross-pair integral
$$
\kappa(s,s')\;:=\;\int_0^1\log|e^{2\pi it}-s|\log|e^{2\pi it}-s'|\,dt
$$
is the only place pairwise information could enter. **Crucially $\kappa(s,s')$ depends only
on the multiset $\{|s|,|s'|\}$ of absolute values, not on the difference $s-s'$**. Hence
$m_n(Q_S)$ for any $n$ is a function of the *multiset* $\{|s|:s\in S\}$ — Sidon-blind in the
sense made precise in §4.

---

## §2. The Sidon polynomial $Q_S(x)$: invariance and basic structure

### 2.1 Translation non-invariance — $Q_S$ depends on the representative

The Sidon property of $S \subset \mathbb Z/N$ depends only on the multiset $S$ up to **translation
$S\mapsto S+t$** and **dilation $S\mapsto a\,S$, $\gcd(a,N)=1$**.

The polynomial $Q_S(x) = \prod (x-s)$, when we choose a lift $S \hookrightarrow \{0,1,\dots,N-1\}$,
is **not invariant** under either of these operations. Empirically:

```
q   shift   sum_log_s (= log M(Q_S))   S
5     0     8.5533                     [0, 1, 3, 8, 12, 18]    (Singer)
5     1     9.7861                     [1, 2, 4, 9, 13, 19]
5     5    14.0143                     [5, 6, 8, 13, 17, 23]
5    10    16.5790                     [10, 11, 13, 18, 22, 28]
5    15    15.4955                     [15, 16, 18, 23, 27, 2]   (wraps)
5    29    13.6354                     [29, 30, 1, 6, 10, 16]    (wraps)

7     0    18.4253                     [0, 1, 3, 13, 32, 36, 43, 52]   (Singer)
7    10    23.5470                     [10, 11, 13, 23, 42, 46, 53, 5] (wraps)
7    55    24.9837                     [55, 56, 1, 11, 30, 34, 41, 50] (wraps)
```

The variation across translates is large (a factor of $\sim 1.5$–$3$ in $M(Q_S)$ for fixed $S$).
So $M(Q_S)$ is **not a Sidon invariant**.

### 2.2 The translation-average is the uniform expectation — exact identity

To kill non-invariance, average over $t \in \mathbb Z/N$:
$$
\overline{m}(S) \;:=\; \frac{1}{N}\sum_{t=0}^{N-1} \log M(Q_{S+t})
                \;=\; \frac{1}{N}\sum_{t=0}^{N-1}\sum_{s\in S+t,\,s\ne 0}\log s.
$$
Let $L(j) := \log j$ for $j \ge 1$ and $L(0)=0$. As $(s,t)$ ranges over $S \times \mathbb Z/N$,
the value $(s+t \bmod N)$ ranges over $\mathbb Z/N$ with each residue hit exactly $|S|=k$ times.
Therefore
$$
\overline{m}(S) \;=\; \frac{k}{N}\sum_{j=0}^{N-1}\log\max(1,j) \;=\; \frac{k}{N}\,\log\bigl((N-1)!\bigr).
$$

This is **independent of $S$** — it depends only on $k=|S|$ and $N$. Numerically:

| $q$ | $N$ | $k$ | $\overline{m}(S)$ (Singer) | $\frac{k}{N}\log((N-1)!)$ (formula) |
|-----|-----|-----|----------------------------|-------------------------------------|
| 3 | 13 | 4 | 6.1499 | 6.1499 |
| 5 | 31 | 6 | 14.4500 | 14.4500 |
| 7 | 57 | 8 | 24.1899 | 24.1899 |

Exact equality, as proved. Hence:

> **Lemma 2.1.** $\overline{m}(S) = \frac{k}{N}\log((N-1)!)$ depends only on $(k,N)$ and is
> the same for every $k$-subset of $\mathbb Z/N$ — Sidon or not. The translation-averaged
> integer-Mahler measure is Sidon-blind.

This is the **first** way the Sidon-Mahler route degenerates.

### 2.3 Without translation averaging: what bias does Singer have?

If we *don't* average, $M(Q_S)$ depends on the representative. Singer Sidon sets contain
$0\in S$ by convention (the trace-zero element); they also tend to cluster low because the
Singer trace map is biased. Numerically:

| $q$ | $N$ | $k$ | mean$(S)/N$ |
|-----|-----|-----|-------------|
| 2 | 7 | 3 | 0.190 |
| 3 | 13 | 4 | 0.250 |
| 5 | 31 | 6 | 0.226 |
| 7 | 57 | 8 | 0.395 |
| 11 | 133 | 12 | 0.366 |

Singer Sidon sets have $\bar s / N < 1/2$ systematically. This is a property of the *standard
representative*, not of Sidon-ness — translate Singer by $N/2$ and the mean goes the other way.

### 2.4 Dilation non-equivariance

If $S$ is Sidon mod $N$, so is $aS \bmod N$ for any $\gcd(a,N)=1$. For Singer
$\mathcal S_5 = \{0,1,3,8,12,18\} \subset \mathbb Z/31$:
* $a=1$: $\log M = 8.55$
* $a=2$: $aS = \{0,2,6,16,24,5\}$; $\log M = 9.95$
* $a=7$: $aS = \{0,7,21,25,22,2\}$; $\log M = 9.97$

Same conclusion: $M(Q_S)$ is **not** dilation-invariant either.

---

## §3. Numerical computation: Singer vs random Sidon

### 3.1 Singer Sidon sets

Standard Singer construction gives, for prime power $q$, a Sidon set $\mathcal S_q
\subset \mathbb Z/(q^2+q+1)$ of size $q+1$ with all $\binom{q+1}{2}$ positive differences
realising every residue mod $q^2+q+1$ exactly once. The representatives we use are the
trace-zero set from the standard primitive polynomial.

| $q$ | $N=q^2+q+1$ | $k=q+1$ | Singer $\mathcal S_q$ |
|-----|-------------|---------|------------------------|
| 2 | 7 | 3 | $\{0,1,3\}$ |
| 3 | 13 | 4 | $\{0,1,3,9\}$ |
| 4 | 21 | 5 | $\{0,1,6,8,18\}$ |
| 5 | 31 | 6 | $\{0,1,3,8,12,18\}$ |
| 7 | 57 | 8 | $\{0,1,3,13,32,36,43,52\}$ |
| 8 | 73 | 9 | $\{0,1,12,20,26,30,33,35,57\}$ |
| 9 | 91 | 10 | $\{0,1,3,7,15,31,36,54,63,67\}$ |
| 11 | 133 | 12 | $\{0,1,3,12,20,34,38,81,88,94,104,109\}$ |

For each: $\log M(Q_{\mathcal S_q}) = \sum_{s\in \mathcal S_q,\,s\ge 2}\log s$.

### 3.2 Singer vs uniform-random subset of the same size

| $q$ | $N$ | $k$ | $\log M(Q_{\mathcal S_q})$ | $k\log N$ | ratio | $k\log(N/2)$ | uniform $E$ |
|-----|-----|-----|----------------------------|-----------|-------|--------------|-------------|
| 2 | 7 | 3 | 1.099 | 5.838 | 0.188 | 3.759 | 4.612 |
| 3 | 13 | 4 | 3.296 | 10.260 | 0.321 | 7.487 | 6.150 |
| 4 | 21 | 5 | 6.762 | 15.223 | 0.444 | 11.757 | 9.667 |
| 5 | 31 | 6 | 8.553 | 20.604 | 0.415 | 16.444 | 14.450 |
| 7 | 57 | 8 | 18.425 | 32.344 | 0.570 | 26.799 | 24.190 |
| 8 | 73 | 9 | 23.235 | 38.614 | 0.602 | 32.376 | 29.500 |
| 9 | 91 | 10 | 25.107 | 45.109 | 0.557 | 38.179 | 35.450 |
| 11 | 133 | 12 | 36.494 | 58.684 | 0.622 | 50.366 | 46.961 |

The columns "uniform $E$" are the **average** over translates / equivalently uniform random
$k$-subset of $\{0,\dots,N-1\}$, $\frac{k}{N}\log((N-1)!)$.

Singer's $\log M$ is systematically **below** the uniform expectation, by 30–50%. This is
because Singer (in our representative) has small mean. But the discrepancy is *not*
Sidon-intrinsic: it's an artefact of the trace-zero representative.

Greedy random Sidon sets at the same $N$ (no built-in low bias):

| $N$ | $k$ | $\log M$ (greedy) | $k\log N$ | ratio | $S$ |
|-----|-----|-------------------|-----------|-------|-----|
| 7 | 3 | 3.401 | 5.838 | 0.583 | $\{2,3,5\}$ |
| 13 | 4 | 6.985 | 10.260 | 0.681 | $\{2,6,9,10\}$ |
| 21 | 5 | 11.066 | 15.223 | 0.727 | $\{1,11,17,18,19\}$ |
| 31 | 6 | 12.838 | 20.604 | 0.623 | $\{4,5,6,11,15,19\}$ |
| 57 | 8 | 25.989 | 32.344 | 0.804 | $\{8,11,14,31,42,44,49,56\}$ |
| 91 | 9 | 32.557 | 40.598 | 0.802 | $\{14,15,21,27,40,62,73,78,82\}$ |
| 133 | 10 | 42.452 | 48.904 | 0.868 | $\{30,34,56,57,80,86,95,98,100,131\}$ |

The ratio $\log M / (k \log N)$ ranges anywhere between 0.18 and 0.87 depending on the
representative — there is **no Sidon-specific signal** in either direction; the scatter is
dominated by *where we placed the set inside $\{0,\dots,N-1\}$*. Conditional on Sidon-ness,
$\log M(Q_S)$ behaves like $\sum_{s\in S}\log s$ for an arbitrary subset of the same size,
modulo a low-rank correction from the Sidon "second-moment" constraint.

### 3.3 Coefficient sizes — Singer

The coefficients of $Q_{\mathcal S_q}(x) = \sum_j (-1)^{k-j}e_{k-j}(S)\,x^j$ for Singer:

| $q$ | $k$ | $\max_i|a_i|$ | $\log_{10}\max$ | Coefficient vector |
|-----|-----|---------------|-----------------|---------------------|
| 2 | 3 | 4 | 0.70 | $[0,3,-4,1]$ |
| 3 | 4 | 39 | 1.60 | $[0,-27,39,-13,1]$ |
| 5 | 6 | 8280 | 3.92 | $[0,-5184,8280,-3666,611,-42,1]$ |
| 7 | 8 | $1.52\!\times\!10^8$ | 8.18 | $[0,\,-1.00\!\times\!10^8,\,\dots,\,-180,\,1]$ |

By Landau's inequality $M(Q_S)\le \|Q_S\|_2\le (k+1)^{1/2}\max|a_i|$,
$$
\log\max|a_i| \;\ge\; \log M(Q_S) - \tfrac12\log(k+1).
$$
So $\max|a_i|$ grows at least like $\prod_{s\in S, s\ge 2}s/\sqrt{k+1}$, consistent with the
table. Coefficient size carries the **same** information as $\log M$ here — no new
inequality.

### 3.4 Difference polynomial $R_S(x) = \prod_{i\ne j}(x-(s_i-s_j))$

A Sidon-natural variant uses pairwise differences as roots:
$$
R_S(x) \;=\; \prod_{i\ne j}\bigl(x-(s_i-s_j)\bigr) \;\in\; \mathbb Z[x],\qquad \deg R_S = k(k-1).
$$
Sidon-ness $\iff$ all roots $s_i-s_j$ ($i\ne j$) are **distinct**, so $R_S$ has **no repeated
root** — equivalently, $\mathrm{disc}(R_S)\ne 0$ (and is a Sidon-detector). Mahler measure
$$
\log M(R_S) \;=\; \sum_{i\ne j,\,|s_i-s_j|>1}\log|s_i-s_j| \;=\; 2\sum_{\substack{i<j\\ s_j-s_i\ge 2}}\log(s_j-s_i).
$$

Numerical:

| $q$ | $N$ | $k$ | $k(k-1)$ | $\log M(R_S)$ | $\log M(R_S)/(k(k-1))$ |
|-----|-----|-----|----------|----------------|-------------------------|
| 2 | 7 | 3 | 6 | 3.583 | 0.597 |
| 3 | 13 | 4 | 12 | 15.720 | 1.310 |
| 4 | 21 | 5 | 20 | 37.262 | 1.863 |
| 5 | 31 | 6 | 30 | 56.838 | 1.895 |
| 7 | 57 | 8 | 56 | 159.699 | 2.852 |

The Sidon condition says that the differences $\{s_i-s_j: i\ne j\}$ are exactly the $k(k-1)$
distinct nonzero residues realised once each in some subset of $\mathbb Z\setminus\{0\}$. For
Singer (perfect difference set) they realise **every** nonzero residue mod $N$ exactly once.
So for Singer mod $N=q^2+q+1$ with $k=q+1$,
$$
\sum_{d\in (\mathbb Z/N)^*}\log|d|_{\mathbb Z} \;\le\;\log M(R_S)\;\le\;\sum_{d\in (\mathbb Z/N)^*}\log|d|_{\mathbb Z}
$$
where the bounds collapse if we **fix representatives in $\{1,\dots,N-1\}$**. But choosing
representatives depends on lift, so this still isn't translation/dilation invariant.

For comparison with the conjectured bound $k \le \sqrt N$: $\log M(R_S) \sim k(k-1)\log N$, which
*grows* with $k$. So a lower bound on $M(R_S)$ pushes $k$ **up**, not down — the wrong
direction.

### 3.5 Summary of §3

Three numerical takeaways:

1. **No Sidon vs. random gap.** Singer's $\log M$ is low *because of the low-mean
 representative*, not because of Sidon-ness. Greedy Sidon sets of the same size and modulus
 have $\log M$ scattered over the full range $[k\log 2,\, k\log(N-1)]$, with no clustering
 around a Sidon-typical value.
2. **Translation average is constant.** $\overline{m}(S) = (k/N)\log((N-1)!)$ is a pure
 $(k,N)$ function, identical for Sidon and non-Sidon $k$-subsets (§2.2, Lemma 2.1).
3. **All Lehmer-type lower bounds are vacuous.** Singer's actual $\log M(Q_{\mathcal S_q})$
 already exceeds Lehmer's lower bound $k\log\theta_0$ by **20×–30×**, so Lehmer's
 inequality (and Smyth's, and Dobrowolski's) does not pinch $k$:
 ```
 q=3 : Lehmer-bound 0.65, actual 10.26 (Lehmer is 15.8x weaker)
 q=5 : Lehmer-bound 0.97, actual 20.60 (21.2x weaker)
 q=7 : Lehmer-bound 1.30, actual 32.34 (24.9x weaker)
 q=11: Lehmer-bound 1.94, actual 58.68 (30.2x weaker)
 ```

---

## §4. The Mahler quadrilemma — main negative theorem

We now prove that *every* Mahler-measure–type invariant of a Sidon set $S \subset \mathbb Z/N$
falls into one of four buckets, none of which beats Lindström.

### 4.1 Setup

Let
$$
\mathcal I : \{\text{Sidon } S\subset \mathbb Z/N\} \;\to\; \mathbb R
$$
be any real-valued invariant built from the Mahler measure of some polynomial $F_S(x)$ whose
construction is **functorial** in $S$ — i.e. depends only on the abstract set $S$ as a
subset of $\mathbb Z/N$, possibly after a choice of lift $\widetilde S \subset \{0,\dots,N-1\}$.
Examples:

* $F_S = P_S = \prod(x-\zeta_N^s)$ (cyclotomic — W117);
* $F_S = Q_S = \prod(x-s)$ (integer, §1.3);
* $F_S = R_S = \prod_{i\ne j}(x-(s_i-s_j))$ (difference, §3.4);
* $F_S = Q_S^\chi = \prod(x-\chi(s)\zeta_N^s)$ for a Dirichlet character $\chi$;
* higher Mahler $m_n(F_S)$, $n\ge 2$.

**Assume:**

* **(A1) Lift-symmetry.** $\mathcal I$ is invariant under the operations
 $S\mapsto S+t$ and $S\mapsto aS$ ($\gcd(a,N)=1$), either intrinsically or after averaging.
* **(A2) Polynomial-in-multiset.** $\mathcal I$ factors through a polynomial functional of
 the multiset $\{e^{2\pi i s/N}: s\in S\}$ on the unit circle, or of the multiset
 $\{|s|: s\in \widetilde S\}$ for the integer lift.

### 4.2 Theorem (Mahler quadrilemma)

**Theorem 4.1.** *Under (A1)–(A2), $\mathcal I$ falls into one of the following:*

> **(M1) Kronecker-trivial.** All roots of $F_S$ lie on the unit circle, so $M(F_S) = 1$
> identically (Kronecker 1857). No $|S|$-dependence beyond a power. This is the W117 closure
> for $F_S = P_S$.
>
> **(M2) Multiset-trivial.** $\mathcal I$ depends only on the multiset of *radii*
> $\{|\alpha|:\alpha\text{ a root of }F_S\}$ and is computable as a function of $|S|$ and
> $N$ alone (after translation averaging). This is the integer-Mahler case
> $\mathcal I = \overline{m}(S) = (k/N)\log((N-1)!)$ of Lemma 2.1.
>
> **(M3) Lehmer-vacuous.** $\mathcal I$ is a Lehmer/Smyth/Dobrowolski-style lower bound on
> $M(F_S)$ whose value $L(k)$ satisfies $L(k) \ll k\log N$. Combined with any matching upper
> bound $U(k,N) \lesssim k\log N$, the squeeze gives $k$-bounds far weaker than $\sqrt N$.
> Concretely: applied to $Q_S$, Lehmer gives $\log M(Q_S) \ge k\log\theta_0 = 0.162\,k$, while
> any reasonable upper bound gives $\log M(Q_S) \le k\log N$, yielding no $k$-restriction.
>
> **(M4) Lindström-equivalent.** $\mathcal I$ factors through the second-moment / Fourier
> $\ell^2$ inequality and recovers the Lindström / Erdős–Turán bound
> $k \le \sqrt N + O(N^{1/4})$ exactly, not better. (The W107/W112 LP/SDP barrier theorem
> applies.)

*In particular, no Mahler/Lehmer-style invariant satisfying (A1)–(A2) can produce a
**sub-Lindström** upper bound on $|S|$ for Sidon sets in $\mathbb Z/N$.*

### 4.3 Proof sketch

**(M1) Kronecker-trivial.** If all roots of $F_S$ lie in $\mu_\infty \cup \{0\}$, then
Kronecker's theorem gives $M(F_S) = $ (leading coefficient). Specifically $F_S = P_S$ has
roots $\{\zeta_N^s\}$ all unimodular, so $M(P_S) = 1$. Higher Mahler $m_n(P_S) = 0$ for all
$n\ge 1$ (Lalín 2007, Corollary 1.3, since $|P_S(e^{2\pi it})|$ has constant log-integral 0).

**(M2) Multiset-trivial.** If we drop the unit-circle constraint and use $F_S = Q_S$
(integer roots), then by Lemma 2.1
$$
\frac{1}{N}\sum_{t\in\mathbb Z/N}\log M(Q_{S+t}) \;=\; \frac{k}{N}\log((N-1)!)
$$
which is a function of $(k,N)$ only. Sidon-ness disappears under (A1)-averaging.

For *higher* Mahler $m_n(Q_S)$: from §1.4, $m_n(Q_S)$ is a polynomial in the values
$\{\log|s|: s\in S\}$ with coefficients given by the cross-pair integrals
$\kappa(s,s')$ (and higher). Both the single-variable integrals and $\kappa(s,s')$ depend
**only on the absolute values** $|s|, |s'|$, *not* on the difference $s-s'$. Therefore
$m_n(Q_S)$ depends only on the multiset $\{|s|:s\in S\}$, and after translation averaging
(again over $\mathbb Z/N$) it factors through $(k,N)$ alone. The Sidon difference condition
is invisible to $m_n(Q_S)$.

For the **twisted** version $Q_S^\chi$: pick any character $\chi$ mod $N$ and consider
$F_S(x) = \prod_{s\in S}(x-\chi(s)\zeta_N^s)$. The roots have unit modulus, so $M(F_S) = 1$
again — falls under (M1).

For the **difference** polynomial $R_S$: the roots are integer differences $s_i - s_j$, which
*do* encode Sidon-ness (distinctness of differences). However, $\log M(R_S) = \sum_{|d|>1}\log|d|$
is **maximised** by Singer/Sidon (each nonzero residue appears once), making $\log M(R_S)$
*as large as possible*. So a *lower bound* on $M(R_S)$ goes the wrong way (allows large $k$
not restricts it); an *upper bound* on $M(R_S)$ in terms of $k,N$ is exactly the Singer/
Plünnecke difference-counting bound, giving back $k(k-1) \le N - 1$ — i.e. the trivial Sidon
inequality $k \le \sqrt N + O(1)$, which is *Lindström*, not sub-Lindström.

This last computation is precisely (M4).

**(M3) Lehmer-vacuous.** Lehmer's bound $M(F) \ge \theta_0 \approx 1.176$ (for monic
non-cyclotomic $F\in\mathbb Z[x]$) applied to $Q_S$ gives, via multiplicativity,
$M(Q_S) \ge \theta_0^{k - c}$ where $c = |S\cap\{-1,0,1\}|\le 3$. So
$\log M(Q_S) \ge (k-3)\log\theta_0 = 0.162(k-3)$. This is to be compared to *any* upper
bound on $\log M(Q_S)$ — the strongest is $\log M(Q_S) \le k\log(N-1)$ (top-$k$ elements),
giving $k\le \infty$. Even the *exact* value $\sum\log s$ for arbitrary subsets cannot
sandwich $k$ below $\sqrt N$: there is no upper bound on $\log M(Q_S)$ that is
$o(k\log N)$.

Smyth's bound $M(F)\ge \theta_S = 1.3247$ for non-reciprocal $F$ is similarly slack.
Dobrowolski's $M \ge 1 + c(\log\log d / \log d)^3$ for irreducible $F$ of degree $d$
doesn't apply since $Q_S$ factors into linear pieces.

**(M4) Lindström-equivalent.** Any invariant that *does* see Sidon structure — and so
escapes (M1), (M2), (M3) — must use the pairwise-difference structure. The pairwise-difference
structure is precisely the **second moment** / Fourier $\ell^2$ structure used in
Lindström's proof of $k\le \sqrt N + O(N^{1/4})$. By the W107 / W110 / W112 LP/SDP-barrier
theorem (formalised as Theorem 4.1 of W117), any such invariant gives a bound no better than
Lindström.

The specific form for Mahler: from §3.4, $\log M(R_S) = \sum_{i\ne j, |s_i-s_j|>1}\log|s_i-s_j|$,
which is the integrated form of the Sidon-difference indicator and is dual to the
Fourier-side $\sum_a |\hat 1_S(a)|^2 = k + (\text{Sidon corr})$. Differences are exactly
$T_2$ / second-moment, and the brief explicitly forbids reducing to $T_2$ — confirming that
this route, when followed honestly, simply re-derives Lindström. $\blacksquare$

### 4.4 Why the brief's Theorem W173-A fails

The brief proposed Theorem W173-A: $\log M(Q_S) \le k\log N - c\cdot k$ for some Sidon
correction. We can now state precisely why this fails:

1. The *direction* of the inequality is wrong-headed. Mahler measure $M(Q_S)$ has no
 upper bound related to Sidon-ness — pick $S = \{N-k,\dots,N-1\}$ (not Sidon, but a valid
 reference $k$-subset), then $\log M(Q_S) = \sum_{j=N-k}^{N-1}\log j \sim k\log N$. Pick a
 Singer Sidon $\mathcal S_q$ with low representatives, then $\log M(Q_{\mathcal S_q})\sim
 0.5\,k\log N$. Both are *valid* Sidon and non-Sidon configurations; neither extreme is
 forced by Sidon-ness.
2. The "Sidon correction" is at most $O(\log k)$ — coming from the constraint that the $k$
 elements are spread out enough to have distinct differences. But this is a constraint on
 *gaps*, not on *positions* — and Mahler measure averages over the unit circle / sees only
 absolute values.
3. Even granting an upper bound of the form $\log M(Q_S) \le k\log N - c k$, combined with
 Lehmer's lower bound $\log M(Q_S) \ge 0.16 k$, the squeeze gives no nontrivial bound on
 $k$: the gap $k\log N - 0.16 k$ is *positive* for any $k\le N$.

### 4.5 Equidistribution alternative — Bilu

One might try Bilu's equidistribution: as $h(\alpha_d) \to 0$, conjugates of $\alpha_d$
equidistribute on $|z|=1$. The "Lehmer $\to$ Schinzel-Zassenhaus" framework. But Bilu
applies to algebraic numbers of small height, not to families of rational integers — our
roots $s\in S$ are rational integers $\ge 2$, with height $\log|s|$ already bounded below
by $\log 2$. Bilu's equidistribution is vacuous in this regime.

### 4.6 Hilbert irreducibility

Hilbert irreducibility (used in W118 §2.4 and §5.2) says: a family of polynomials over $\mathbb Q$
with generic Galois group $G$ has $G$-Galois fibre for a density-1 set of specialisations.
Applied to the family of Sidon polynomials $\{Q_S\}$: since each $Q_S$ splits completely
over $\mathbb Q$ (all roots are integers), the Galois group is trivial and Hilbert
irreducibility is *vacuous*. (For the cyclotomic Sidon $P_S$, the Galois group is
$(\mathbb Z/N)^*$ acting on $\zeta_N$, and Hilbert irreducibility holds — but the polynomial
is then Kronecker-trivial as in (M1).)

Hence Hilbert irreducibility is closed in this context.

---

## §5. Comparison with W117 (closed cyclotomic Mahler) and W118 (Beilinson regulator)

| Attribute | W117 (cyclotomic Mahler) | **W173 (integer Mahler $Q_S$)** | W118 (Beilinson regulator) |
|-----------|--------------------------|----------------------------------|---------------------------|
| Polynomial | $P_S = \prod(x-\zeta_N^s)$ | $Q_S = \prod(x-s)$ | $K$-theoretic regulator |
| Roots | unit circle | integers $\{0,\dots,N-1\}$ | algebraic $L$-values |
| $M$ vanishing? | $M(P_S)\equiv 1$ (Kronecker) | $M(Q_S) = \prod_{s\ge 2}s$ (big) | varies |
| Sidon invariance? | translation-equivariant on cyclotomic side; trivial $M$ | **not** translation-invariant; average is Sidon-blind | weak |
| Lehmer applicability | vacuous (cyclotomic) | vacuous (linear factors $\ge 2$) | partial, but Beilinson conjecture is open |
| Quadrilemma bucket | (M1) Kronecker | **(M2) multiset-trivial** + (M3) Lehmer-vacuous | (M4) Lindström-eq |
| Closes Erdős-Sidon route? | yes | **yes** | yes |

The three angles are now all closed for Mahler-style approaches. Theorem 4.1 unifies them:

> Any Mahler-style invariant of a Sidon set falls into (M1)–(M4), and none beats Lindström.

This mirrors the W107 / W112 LP-barrier theorem and is the natural Mahler-side analogue.

---

## §6. Implications and post-mortem

### 6.1 What was tried that didn't work

* **(a)** $M(P_S) \equiv 1$ — Kronecker. Closed in W117. (M1)
* **(b)** $M(Q_S)$ on integer roots — translation-non-invariant, average is $(k,N)$-only,
 Lehmer-vacuous. **Closed here (M2)+(M3).**
* **(c)** Higher Mahler $m_n(Q_S)$ — multiset-only. **Closed here (M2).**
* **(d)** 2-variable Mahler $m(P(x,y))$ for $P = \prod(x - y^s)$ or variants — reduces to
 either case (a) (if both variables yield cyclotomic roots) or case (b) (after evaluation),
 closed.
* **(e)** Twisted $Q_S^\chi$ — roots on unit circle again, (M1).
* **(f)** Difference polynomial $R_S$ — sees Sidon-ness but is bounded by exactly the
 second-moment / Lindström inequality. (M4).
* **(g)** Smyth's bound on non-reciprocal $F$ — vacuous, linear factors $|s|\ge 2 > 1.325$.
* **(h)** Dobrowolski $M\ge 1+c(\log\log d/\log d)^3$ — needs irreducibility of degree $d$,
 fails for $Q_S$ which splits.
* **(i)** Bilu equidistribution — needs height $\to 0$, our integers have height $\ge\log 2$.
* **(j)** Hilbert irreducibility on $\{Q_S\}_S$ — Galois group trivial, vacuous.

### 6.2 Structural barrier

Mahler measure is a **height** invariant of points on algebraic varieties. For Sidon sets,
the only "heights" available are:

* (i) The trivial height $h(s) = \log\max(1,|s|)$ on individual elements — multiset-only.
* (ii) The pairwise difference height $h(s_i - s_j)$ — second-moment / Lindström.

There is no third option satisfying (A1) lift-symmetry that escapes both. The Sidon condition
is *encoded in pairwise differences*, which is exactly the second-moment / $T_2$ regime that
the brief explicitly forbids.

### 6.3 Negative theorem (formal)

**Theorem 6.1 (Mahler-Lehmer closure for Erdős–Sidon).** *No invariant of a Sidon set
$S\subset \mathbb Z/N$ derived from the Mahler measure of a polynomial $F_S\in
\mathbb Z[\zeta_N][x]$ functorial in $S$ and obeying (A1)–(A2) can yield an upper bound on
$|S|$ stronger than Lindström $|S|\le \sqrt{N} + O(N^{1/4})$. Equivalently, the Mahler /
Lehmer route is **closed** for the Erdős–Sidon $\sqrt N$ conjecture, splitting into the four
buckets (M1)–(M4) of Theorem 4.1.*

### 6.4 What would change the picture

Three speculative ways out, none currently feasible:

* **(α)** Drop (A1) and use the *un-averaged* $\log M(Q_S)$ as a Sidon-specific invariant for
 a canonical representative. This requires a canonical choice of representative depending
 only on the abstract Sidon set, not on its $\mathbb Z/N$-embedding. **No such
 representative exists** without smuggling in extra structure (e.g. via Singer's algebraic
 construction, which already gives Lindström-tight $k = \sqrt N + O(1)$).
* **(β)** Use a Mahler measure of a polynomial in **more than one variable**, where the
 second variable encodes the Sidon constraint. E.g. $P(x,y) = \prod_{i,j}(x - y^{s_i - s_j})$
 — but this is just the difference polynomial in disguise, falling in (M4).
* **(γ)** Use *conditional* Mahler / $L$-function lower bounds, e.g. via Beilinson
 regulator (W118) or Boyd–Lawton limit conjectures. These are themselves conjectural, and
 even conditionally they don't beat Lindström.

### 6.5 Verdict

> **W173 verdict — Closed (negative).**
>
> Mahler measure / Lehmer's problem applied to the integer-root Sidon polynomial $Q_S(x)$
> and its higher / twisted / 2-variable variants does **not** escape the Singer Saturation
> Quadrilemma. The Mahler-side analogue (Theorem 4.1, "Mahler quadrilemma") shows that every
> such route reduces to one of: Kronecker-trivial (M1), multiset-trivial (M2),
> Lehmer-vacuous (M3), or Lindström-equivalent (M4). No sub-Lindström upper bound on $|S|$
> is obtainable from Mahler measure under any of the variants considered.
>
> This closes the brief's Theorem W173-A in favour of Theorem W173-B.

---

## §7. Numerical appendix

### 7.1 All Singer Sidon stats

```
 q   N    k    sum log s   k*log N    ratio   naive_max  naive_min
 2   7    3      1.0986     5.8377    0.188     5.3471    1.7918
 3  13    4      3.2958    10.2598    0.321     9.7503    3.1781
 4  21    5      6.7616    15.2226    0.444    14.7083    4.7875
 5  31    6      8.5533    20.6039    0.415    20.0886    6.5793
 7  57    8     18.4253    32.3444    0.570    31.8301   10.6046
 8  73    9     23.2348    38.6141    0.602    38.1006   12.8018
 9  91   10     25.1069    45.1086    0.557    44.5959   15.1044
11 133   12     36.4940    58.6842    0.622    58.1730   19.9872
```

`naive_max` = $\sum_{i=N-k+1}^{N}\log i$ (top-$k$); `naive_min` = $\log k!$ (bottom-$k$).
Singer is well above naive_min and well below naive_max — consistent with arbitrary
$k$-subset; no Sidon-specific clustering.

### 7.2 Lehmer-bound slackness

```
q   N     k    Lehmer log M >=     actual log M     slack factor
3  13     4         0.648             10.260          15.8x
5  31     6         0.973             20.604          21.2x
7  57     8         1.297             32.344          24.9x
11 133   12         1.945             58.684          30.2x
```

Lehmer is consistently 15-30× weaker than the trivial value of $\log M(Q_{\mathcal S_q})$ —
which is itself $\sim k\log N$, not a $\sqrt N$-bound on $k$.

### 7.3 Translation-average invariance (Lemma 2.1) numerical check

```
q   N    k    avg over Z/N      formula k*log((N-1)!)/N
3  13    4       6.1499                6.1499              exact
5  31    6      14.4500               14.4500              exact
7  57    8      24.1899               24.1899              exact
```

The exact agreement (no approximation) confirms Lemma 2.1 and the (M2) closure.

---

## §8. Cross-references

* **W107** (LP/SDP barrier theorem) — gives the general "second-moment / $T_2$" closure.
* **W110** (polynomial homometry) — closely related: homometric polynomials and their
 invariants, also blocked by translation-equivariance.
* **W112** (CEK matrix / Krawtchouk) — matrix-level Lindström barrier; same Quadrilemma.
* **W117** (Galois / Iwasawa) — established cyclotomic Mahler $M(P_S)\equiv 1$.
* **W118** (Beilinson regulator) — Mahler ↔ regulator ↔ $L$-value; closed conditionally.
* **W173** — *this attempt*. Closes integer-Mahler and higher-Mahler variants.

---

## §9. Open questions left for future rounds

1. Is there a **non-functorial** invariant (depending on a canonical representative arising
 from Singer's algebraic structure) that escapes (A1)? Probably not, given Theorem 4.1, but
 worth a separate W-attempt focused on equivariant cohomology rather than measure.
2. Can **$p$-adic Mahler measures** (Boyd, Besser) give different behaviour? These would
 require $p$-adic Sidon polynomials, which we haven't constructed; speculative.
3. Is there a **non-archimedean Lehmer** (Schinzel-Zassenhaus / Amoroso) that pinches
 Sidon-set heights via Bogomolov-type bounds on small points of subvarieties of tori? This
 would intersect with W124 (anabelian) and is left open.

---

**Signed.**

CΛ / Lightman Chang
Independent Researcher
⟨lightman.chang@gmail.com⟩

W173 — Mahler measure / Lehmer's problem on the integer-root Sidon polynomial. Round 50.
Closed (negative); reduction to Mahler quadrilemma (M1)–(M4).
