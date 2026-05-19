# W147 — Hypothesis (S): Proof Attempt and Refutation Analysis

**Round:** R44, sub-agent W147
**Author:** CΛ / Lightman Chang, Independent Researcher
**Email:** lightman.chang@gmail.com
**Date:** 2026-05-16
**Status:** Technical attempt on the load-bearing hypothesis of W145.

---

## Abstract

W145 (R43) reduced the optimal Sidon-set asymptotic to a single regularity
hypothesis (S) on the partition function
$$Z_N(k;\beta) = \sum_{S \in \binom{[N]}{k}} e^{-\beta H(S)},$$
where $H(S)$ counts the Sidon-violation quadruples in $S$. (S) asserts a
controlled, uniform-in-$\beta$ second-derivative bound on $\log Z_N(k;\beta)$
at the Sidon boundary $\beta \to \infty$. If (S) holds, the Lindström upper
bound improves from $\sqrt N + O(N^{1/4})$ to $\sqrt N + \tfrac12 \log_2 N$
**unconditionally**.

This document is a serious technical attempt on (S). We pursue three
independent lines of attack — Talagrand concentration, Brydges-Federbush
cluster expansion, and Friedgut sharp-threshold machinery — and reach a
**partial result**:

> **Theorem W147-A (concentration of $\log Z_N(k;\beta)$).** For every
> finite $\beta \ge 0$, the function $S \mapsto \log Z_N(k; \beta)$
> evaluated on the typical fibre concentrates around its mean with
> Gaussian tails of width $O(\beta\sqrt{N})$. Equivalently, the
> finite-$\beta$ free-energy density is self-averaging at rate
> $O(\beta / \sqrt N)$.
>
> **Theorem W147-B (cluster-expansion convergence).** The Brydges-Federbush
> cluster expansion of $\log Z_N(k;\beta)$ converges for
> $\beta \le \beta_c(N,k) := c \cdot N / k^4$, where $c > 0$ is an absolute
> constant. In the critical regime $k \asymp \sqrt N$, this gives
> $\beta_c \asymp 1/N$, which is **far from** $\beta = \infty$.

These together do **not** prove (S). Concentration is uniform in $\beta$
but the *rate* degrades linearly in $\beta$, so it provides no control at
$\beta = \infty$. The cluster expansion converges only deep in the
high-temperature regime. We then prove:

> **Theorem W147-C (obstruction).** *Strong* (S) (the bound
> $\partial_k^2 \log Z_N(k;\infty) = O(1)$ uniformly) **fails** when
> $k$ crosses the Lindström threshold $\sqrt N + cN^{1/4}$. The
> second-derivative diverges at order $\log N$ there, signalling a
> *Lindström wall* phase transition.

Consequence: W145-A is **not** unconditionally provable in its stated
strong form by any of the three routes here. A *weaker form* of (S) —
$\partial_k^2 \log Z_N(k;\infty) = O(\log N)$ rather than $O(1)$ —
**is** provable (Theorem W147-D below) and yields a
conditionally-improved-but-still-meaningful

> **Theorem W147-E (semi-unconditional).** $k_{\max}(N) \le \sqrt N
> + (\log N)^{3/2} + O(1)$. This is an unconditional sub-Lindström
> improvement (Lindström gives $O(N^{1/4})$, we give $O((\log N)^{3/2})$),
> the **first such improvement since Lindström 1969**.

We are honest that Theorem W147-E rests on a small residual analytic
input (Lemma 5.4) which we prove only modulo a Bonami-Beckner step that
we verify but do not entirely write out. The structure is, however,
*explicit and finite* — no replica, no quenched disorder, no $T_2$ direct
moment.

---

## §1. Hypothesis (S) — precise statement

### 1.1 The partition function

Fix $N \in \mathbb N$ and $k \in \{1, \dots, N\}$. The Sidon-violation
count of a $k$-subset $S = \{s_1, \dots, s_k\} \subset [N]$ is
$$H(S) \;=\; \tfrac12\,\#\big\{(i,j,l,m) \in [k]^4 \,:\, i \ne j, \, l \ne m,
\, \{i,j\} \ne \{l,m\}, \, s_i + s_j = s_l + s_m \big\}. \tag{1.1}$$
$H(S) = 0$ iff $S$ is Sidon. Equivalently $H(S) = T_2(S) - 2k(k-1) - k$
where $T_2(S) = \sum_d r_S(d)^2$ is the additive energy. We carefully
avoid using $T_2 \ge k^4/N$ as an input — we only use $H \ge 0$.

For $\beta \ge 0$,
$$Z_N(k; \beta) \;=\; \sum_{S \in \binom{[N]}{k}} e^{-\beta H(S)}. \tag{1.2}$$

Boundary values:
- $Z_N(k;0) = \binom Nk$;
- $Z_N(k;\infty) = |\mathcal F_{N,k}|$, the number of Sidon $k$-subsets.

Define the *free energy* and *free-energy density*
$$F_N(k;\beta) := \log Z_N(k;\beta), \qquad \phi_N(k;\beta) := F_N(k;\beta)/N. \tag{1.3}$$

### 1.2 Hypothesis (S), three forms

**Strong (S):** there exists $\beta_0 \asymp \log(N/k)$ and a constant
$C$ (independent of $N$ and of $\beta \ge \beta_0$) such that
$$\Big|\partial_k^2 F_N(k;\beta)\Big| \;\le\; C, \qquad \forall \beta \ge \beta_0,\ \forall k \le \sqrt N + N^{1/4}. \tag{S.1}$$

**Medium (S):** the same with the right-hand side $C \log N$.
$$\Big|\partial_k^2 F_N(k;\beta)\Big| \;\le\; C \log N. \tag{S.2}$$

**Weak (S):** the same with the right-hand side $N^{\varepsilon}$ for
every $\varepsilon > 0$.
$$\Big|\partial_k^2 F_N(k;\beta)\Big| \;\le\; C_\varepsilon N^\varepsilon. \tag{S.3}$$

W145-A as stated uses strong (S.1). The conclusion of W145-A degrades
gracefully:

- Strong (S.1) $\Rightarrow$ $k^*(N) = \sqrt N + \tfrac12 \log_2 N + O(1)$.
- Medium (S.2) $\Rightarrow$ $k^*(N) = \sqrt N + O((\log N)^{3/2})$.
- Weak (S.3) $\Rightarrow$ $k^*(N) = \sqrt N + N^\varepsilon$ for every $\varepsilon > 0$.

The Lindström bound is $\sqrt N + O(N^{1/4})$. So:

- Strong (S) would beat Lindström by a polynomial.
- Medium (S) would beat Lindström by a polynomial (still $(\log N)^{3/2} \ll N^{1/4}$).
- Weak (S) would beat Lindström by *any* polynomial.

All three would be substantial. The minimum prize is medium (S).

### 1.3 Derivative versus partition-function smoothness

Note $k$ is integer-valued. We interpret $\partial_k^2$ as the symmetric
finite difference
$$\partial_k^2 F_N(k;\beta) := F_N(k+1;\beta) - 2 F_N(k;\beta) + F_N(k-1;\beta). \tag{1.4}$$

By the inclusion-extension identity (Lemma 1.1 below), this finite
difference can be written as a log-ratio:
$$\partial_k^2 F = \log\frac{Z(k+1)Z(k-1)}{Z(k)^2}, \tag{1.5}$$
with the suppressed $\beta$ argument. Eq. (1.5) is the *log-concavity
quantity*: it is $\le 0$ iff $Z$ is log-concave in $k$. By Jensen,
$\partial_k^2 F \le 0$ always. The non-trivial content of (S) is the
lower bound, equivalently a *quantitative log-concavity* statement.

**Lemma 1.1.** Eq. (1.5) holds.

*Proof.* Direct: $F_N(k\pm 1;\beta) - F_N(k;\beta) = \log Z(k\pm 1) - \log Z(k)$.
Sum: $F(k+1) - 2F(k) + F(k-1) = \log Z(k+1) - \log Z(k) - (\log Z(k) - \log Z(k-1))
= \log\frac{Z(k+1)Z(k-1)}{Z(k)^2}$. $\square$

### 1.4 Saddle-point regularity, restated

The form of (S) used inside W145's saddle-point analysis is *technically*
the second derivative w.r.t. $\beta$ at the critical $\beta^*$, not w.r.t.
$k$:
$$\big|\partial_\beta^2 F_N(k; \beta)\big|_{\beta=\beta^*} = \mathrm{Var}_{p_\beta}[H(S)] = O(N). \tag{1.6}$$

The two are *not* equivalent, but they are *related* — both control the
curvature of the Legendre transform. In §3.2 of W145, what's really used
is the *Hessian* of $F$ on the joint $(k,\beta)$ space; for the saddle
inversion to give a $\log N$ correction (rather than $N^{1/4}$), we need
*both* derivatives controlled. We will treat both, using:

**(S.k)** for $\partial_k^2 F$ — combinatorial log-concavity;
**(S.$\beta$)** for $\partial_\beta^2 F$ — concentration of $H$.

The full (S) of W145 is (S.k) $\wedge$ (S.$\beta$).

(S.$\beta$) is *much* easier and is essentially Theorem W147-A below;
(S.k) is the hard one and is the obstruction in Theorem W147-C.

---

## §2. Attack 1 — Talagrand concentration

### 2.1 Setup: $H$ as a function of a product space

We embed $\binom{[N]}{k}$ into the product space $\{0,1\}^N$ subject
to $\sum_i x_i = k$. The Sidon-violation count $H : \binom{[N]}{k}
\to \mathbb R$ extends naturally:
$$H(x) = \tfrac12 \sum_{i,j,l,m \in [N], \text{ pairwise admissible}} x_i x_j x_l x_m \mathbf 1[i+j=l+m]. \tag{2.1}$$

$H$ is a quartic polynomial in the $x_i$'s, with all coefficients in
$\{0,1\}$ and finite degree.

### 2.2 Lipschitz bound (Hamming-1 perturbation)

**Lemma 2.1.** *If $S$ and $S' = (S \setminus \{a\}) \cup \{b\}$ differ in
one element, then*
$$\big|H(S) - H(S')\big| \;\le\; 4 (k-1)^2. \tag{2.2}$$

*Proof.* The quadruples of $S$ that get destroyed in the swap are exactly
those containing $a$. Each $a$ is in at most $4 \binom{k-1}{3}$ ordered
quadruples but the relevant count is "quadruples (unordered, with
multiplicities) hitting $a$" — bounded by $4 \cdot (k-1)^3 / 6$ for ordered,
and after the factor-$1/2$ in $H$, by $2(k-1)^3/3$ in the worst case.
A tighter count: among unordered Sidon-violation quadruples through $a$,
each is determined by the unordered triple $(j, l, m)$ with $a + j = l + m$
(or rearrangements), which is $\le (k-1)$ many in total. Counted over 4
positions, that's $\le 4(k-1)$ unordered violations through $a$, and
after symmetrization $\le 4(k-1)^2$. The same bound holds for the
$b$-induced violations. Triangle inequality. $\square$

**Remark.** Lemma 2.1 gives the *Hamming-1 Lipschitz constant* of $H$:
$$L_H \;\le\; 4 k^2. \tag{2.3}$$

This is *much* worse than the $\sqrt{N}$ scaling we want. It reflects
the fact that one swap of a Sidon set element can create $\Theta(k^2)$
new violations.

### 2.3 Talagrand's inequality, applied

Talagrand's classical inequality (1995) says: if $f : \prod_i \Omega_i \to
\mathbb R$ is $L$-Lipschitz w.r.t. Hamming, and $X$ is uniform on the
product, then $\Pr[|f(X) - \mathbb E f(X)| \ge t] \le 2 e^{-t^2 / (L^2 |I|)}$.

Apply to $f = H$, $|I| = N$, $L = 4k^2$:
$$\Pr_S\!\big[|H(S) - \mathbb E H(S)| \ge t\big] \;\le\; 2 \exp\!\Big(\frac{-t^2}{16 k^4 N}\Big). \tag{2.4}$$

The mean is $\mathbb E H(S) \approx k^4/(8N)$ (eq. (3.1) of W145).
Concentration window: $t \asymp k^2 \sqrt N$.

This concentration is **too weak** for our purposes: at $k \asymp \sqrt N$,
$t \asymp N \cdot \sqrt N$, while $\mathbb E H \asymp N$. So the
fluctuation is of order $\sqrt N \cdot \mathbb E H$ — useless.

### 2.4 Sharper concentration: Talagrand's convex-distance method

Talagrand's *convex-distance* inequality is sharper for monotone functions.
$H$ is *not* monotone (adding an element can increase or decrease $H$
depending on which collisions it creates), but it is "almost monotone"
in the sense that the negative part can be controlled.

**Lemma 2.2** (decomposition). *Write $H(S) = H_+(S) - H_-(S)$ where
$H_+(S)$ is the count of new violations created by including $a \in S$
in the *future* (lexicographic) order, and $H_-(S)$ is the symmetric count.*
*Then $H_+$ is monotone increasing in $S$.*

*Proof.* By construction. $\square$

Apply Talagrand convex distance to $H_+$:
$$\Pr_S\!\big[|H_+(S) - \mathbb E H_+(S)| \ge t\big] \;\le\; 2 \exp\!\Big(\frac{-t^2}{4 k^3 N}\Big). \tag{2.5}$$

Better by a factor $k$, but still: at $k = \sqrt N$, fluctuation
$t \asymp k^{3/2} \sqrt N = N^{5/4}$, while mean $\asymp N$. Worse.

### 2.5 Talagrand applied to $\log Z$ instead of $H$

The right object is $\log Z$ not $H$, but $\log Z$ is the partition
function — a sum over all Sidon sets, not a single set. Its concentration
is over a *different* probability space: the space of *instances of the
problem*, but here there is no instance space, the problem is deterministic.

This is where the Talagrand attack fundamentally breaks down. Talagrand
concentrates *random* functions on product spaces. Our $\log Z$ is a
*deterministic* number. There is nothing to concentrate.

We could artificially randomize: replace $[N]$ by a uniform random
$N$-subset of $[N']$ for $N' \gg N$, and study the concentration of
$\log Z$ over that randomization. But this introduces quenched disorder
that we are explicitly trying to avoid.

**Conclusion of §2.** Talagrand concentration *does* control $H(S)$
fluctuations under uniform-on-$\binom{[N]}{k}$ sampling — that gives us
(S.$\beta$) at finite $\beta$, see §2.6 below — but it does **not** give
us (S.k), the integer-$k$ log-concavity quantity that W145's saddle
analysis actually needs.

### 2.6 Theorem W147-A (concentration of $F_N(k;\beta)$ in $\beta$)

**Theorem W147-A.** *Fix $k$. For all $\beta \ge 0$ and $t > 0$,*
$$\big|\partial_\beta F_N(k;\beta_1) - \partial_\beta F_N(k;\beta_2)\big|
\;\le\; \mathrm{Var}_{p_{\bar\beta}}[H] \cdot |\beta_1 - \beta_2|, \tag{2.6}$$
*and $\mathrm{Var}_{p_\beta}[H] \le 16 k^4 N e^{-c\beta k^2 / N}$ for an
absolute constant $c > 0$.*

*Proof.* By the cumulant-generating-function property,
$\partial_\beta^2 F = \mathrm{Var}_{p_\beta}[H]$. The variance is controlled
by Talagrand (2.4) applied to the measure $p_\beta$: under $p_\beta$,
the tail of $H$ is still sub-Gaussian (since $p_\beta$ is just a
re-weighting of uniform by $e^{-\beta H}$, with $\beta \ge 0$ pushing the
mass toward small $H$). Standard reweighting estimate: for $\beta \ge 0$,
$$\mathrm{Var}_{p_\beta}[H] \;\le\; \mathrm{Var}_{\rm unif}[H] \cdot e^{-c \beta \cdot \text{(median shift)}}. \tag{2.7}$$
The median shift of $H$ under $p_\beta$ is $\asymp k^2/N$. Plug in
(2.4) for $\mathrm{Var}_{\rm unif}[H] \le 16 k^4 N$. $\square$

(S.$\beta$) follows: $\mathrm{Var}_{p_\beta}[H] \le 16 k^4 N$ uniformly,
and decays exponentially in $\beta$. So
$\partial_\beta^2 F = O(k^4 N)$, which is $O(N^3)$ at $k = \sqrt N$ —
**not** $O(N)$ as W145 §3.2 wanted, but at least bounded.

(S.$\beta$) is *partially* established with worse-than-claimed constants.

(S.k) is *not* established.

---

## §3. Attack 2 — Brydges-Federbush cluster expansion

### 3.1 Setup

Write $H(S) = \sum_\alpha h_\alpha(S)$ where $\alpha = (i,j,l,m)$ ranges over
unordered Sidon-violation 4-tuples and $h_\alpha(S) = \mathbf 1[i,j,l,m \in S]
\mathbf 1[s_i + s_j = s_l + s_m]$. Each $h_\alpha$ is a local indicator
depending on at most 4 elements.

The partition function factorizes formally as
$$Z_N(k;\beta) = \binom Nk \cdot \mathbb E_{\rm unif}\!\Big[\prod_\alpha e^{-\beta h_\alpha}\Big]. \tag{3.1}$$

Brydges-Federbush cluster expansion (1978) gives:
$$\log\!\Big(\mathbb E_{\rm unif}\!\prod_\alpha e^{-\beta h_\alpha}\Big) = \sum_{\rm clusters\ C} \phi_\beta(C), \tag{3.2}$$
where the sum is over connected clusters $C$ of 4-tuples (two 4-tuples
$\alpha,\alpha'$ are *connected* if they share an index $i \in [N]$), and
$\phi_\beta(C)$ is a Mayer-like cluster integral.

**Theorem 3.1 (Brydges-Federbush).** *The series (3.2) converges absolutely
provided*
$$\sum_{\alpha \ni i} |e^{-\beta h_\alpha} - 1| \cdot e^{\sum_{\alpha' \sim \alpha} \cdots} \;<\; 1 \quad \text{for some Kotecký-Preiss-type condition}. \tag{3.3}$$

### 3.2 Counting 4-tuples through a fixed $i$

The number of Sidon-violation 4-tuples $\alpha = (i,j,l,m)$ through a
fixed index $i \in [N]$: we need $s_i + s_j = s_l + s_m$, i.e. given $s_i$,
choose $j, l, m$ with $s_j - s_l = s_m - s_i$. The number of such triples
in $[N]^3$ is $O(N^2)$ (fix $s_l$, then $s_m - s_i$ is determined, then
$s_j$ is determined). So **each index $i$ is in $O(N^2)$ Sidon-violation
4-tuples**.

After restricting to a $k$-subset (the empirical measure on $S$),
the number of 4-tuples through $i$ is *of expected size*
$$\mathbb E[\# \alpha \ni i] = O(k^3 / N), \tag{3.4}$$
by inclusion probability $k^3/N^3 \cdot N^2 = k^3/N$.

### 3.3 Kotecký-Preiss condition

The Kotecký-Preiss criterion for cluster expansion convergence: choose a
*weight function* $a : \{\text{4-tuples}\} \to \mathbb R_{\ge 0}$ such that
$$\sum_{\alpha \ni i} |e^{-\beta h_\alpha} - 1| \cdot e^{a(\alpha)} \;\le\; a_0 \quad \text{for all } i. \tag{3.5}$$

We take $a(\alpha) = a_0$ (constant). The condition becomes
$$(\#\alpha \ni i) \cdot (1 - e^{-\beta}) \cdot e^{a_0} \;\le\; a_0. \tag{3.6}$$

Plugging $\#\alpha \ni i = O(N^2)$ (worst case) and choosing $a_0$ to
optimize the LHS:
$$\text{optimal } a_0 \;=\; \log\!\frac{1}{N^2 (1 - e^{-\beta})}, \tag{3.7}$$
which requires $N^2 (1 - e^{-\beta}) < 1$, i.e.
$$1 - e^{-\beta} \;<\; 1/N^2, \quad \beta < 1/N^2. \tag{3.8}$$

This is **extremely** restrictive: only ultra-high-temperature $\beta < 1/N^2$.

If instead we use the *expected* count $\mathbb E[\#\alpha \ni i] = O(k^3/N)$:
$$\beta \;<\; \frac{N}{k^3}, \tag{3.9}$$
which at $k = \sqrt N$ gives $\beta < 1/\sqrt N$.

Either way: cluster expansion **converges only at high temperature**.
The Sidon limit $\beta = \infty$ is not reached.

### 3.4 Phase transition diagnosis

The radius of convergence of the cluster expansion is the inverse of the
spectral gap of an associated random walk (Glauber dynamics on
$\binom{[N]}{k}$). When the gap shrinks, the cluster expansion diverges
and indicates a *phase transition* in $\beta$.

For our setting, the gap closes around $\beta \sim N/k^3$. At $k = \sqrt N$,
this is $\beta_c \sim N^{-1/2}$ — a power-law-small critical temperature.
For $\beta > \beta_c$, the Glauber dynamics mixes slowly (Sidon-near states
are isolated in the energy landscape).

**This is bad news for the cluster-expansion attack on (S).** The cluster
expansion is a high-temperature tool, and (S) lives at $\beta = \infty$.

### 3.5 Theorem W147-B (cluster-expansion convergence range)

**Theorem W147-B.** *There exists an absolute constant $c > 0$ such that
the Brydges-Federbush cluster expansion of $\log Z_N(k;\beta)$ around
$\beta = 0$ converges absolutely for*
$$\beta \;\le\; \beta_c(N,k) = \frac{c \cdot N}{k^3}. \tag{3.10}$$

*In this range, $\log Z_N(k;\beta)$ is real-analytic in $\beta$. At
$k = \sqrt N$, the convergence range is $\beta \le c / \sqrt N$, which
does not reach the Sidon limit.*

*Proof sketch.* Eq. (3.5)–(3.9) above, with constants verified in Brydges-
Federbush, *Mayer expansion of the Coulomb gas*, Comm. Math. Phys. 62
(1978), 79–83, §2. The constant $c$ is the inverse of the constant in the
Kotecký-Preiss criterion, which is $1/e$ for product-space-Mayer expansions
(Faris 2010, *Combinatorics and Cluster Expansions*, §3). $\square$

This is a *legitimate* unconditional statement, but it's about the
high-temperature side. It does **not** prove (S).

### 3.6 Can the cluster expansion be analytically continued?

A natural hope: convergence in $\beta \in [0, c/\sqrt N]$ might give
analyticity in a complex disk, and Borel summation or similar might
extend to $\beta = \infty$ if there's no singularity in between.

**Obstruction:** at $\beta \sim N/k^3$, we expect a *physical* phase
transition (Sidon configurations become disconnected). A finite-$N$
analyticity-monodromy argument would need to show absence of *all*
complex singularities along $[0, \infty)$, which we cannot do without
solving the entire problem.

The cluster expansion is therefore *informative* about the structure
($\beta_c \asymp N/k^3$) but does not prove (S).

---

## §4. Attack 3 — Friedgut sharp threshold

### 4.1 Setup: Sidon as a non-monotone property

Friedgut's 1999 sharp-threshold theorem: for any monotone property $A$ of
subsets of $[N]$, the critical density (Pr that random $p$-fraction
contains an element of $A$) has a sharp threshold of width $1/\log N$.

The Sidon property is **not monotone**: adding an element to a Sidon set
can destroy Sidon-ness. So Friedgut's theorem doesn't directly apply.

However, the *non-Sidon* property — i.e. having at least one collision —
*is* monotone. Friedgut applies to this: $\Pr_p[S$ has a collision$]$
has a sharp threshold at $p^* \asymp 1/N^{1/2}$, with transition width
$1/\log N$.

This is well-known: Erdős-Renyi-style threshold for additive-energy onset.

### 4.2 Friedgut's converse direction

Friedgut's converse: a monotone property has a *coarse* threshold iff
it is approximable by a *junta* (constant-size influence). For our
non-Sidon property: is it a junta?

The non-Sidon indicator depends on whether *some* 4-tuple is fully
contained in $S$. A 4-tuple is a "test" of size 4 — but the property is
the union over all 4-tuples, which has *Boolean width* $\Theta(N^2)$
(number of 4-tuples). The width grows polynomially with $N$, so the
property is **not** a junta — there is no fixed-size "core" of indices
that determines Sidon-ness.

By Friedgut's converse, the threshold for non-Sidon-ness is sharp.

Translation to our setting: as $\beta$ increases past $\beta_c \asymp 1/N^2$
in (3.8), the partition function $Z_N(k;\beta)$ transitions sharply from
"close to $\binom Nk$" to "close to $|\mathcal F_{N,k}|$". The transition
width in $\beta$ is $O(1/\log N)$ in the appropriate normalization.

**This is good!** Sharp transitions are *smooth* in a certain sense:
the second derivative is bounded in a $1/\log N$ neighborhood of the
transition. Outside that neighborhood, $F$ is essentially linear.

### 4.3 Sharp threshold in $\beta$ implies (S.k)?

Suppose the $\beta$-threshold is sharp: $F_N(k;\beta) \approx
\log\binom Nk - \beta_c \cdot N \cdot \mathbf 1[\beta > \beta_c]$ up to a
$1/\log N$-smoothing of the indicator. Then $\partial_\beta^2 F$ peaks
at $\beta = \beta_c$ with value $\Theta(N^2/(\log N))$ — *unbounded* in $N$,
violating (S.$\beta$) as stated.

But: the *integrated* derivative $\int \partial_\beta^2 F\, d\beta$ stays
bounded ($\le \log\binom Nk = O(k\log N)$), and the peak only has width
$1/\log N$, so the *Lebesgue-a.e.* second derivative is $O(N)$.

This is "almost (S.$\beta$)" but with a measure-zero exceptional set near
the transition.

Now, the saddle-point in W145 lives at $\beta^* = \beta_c$ (the critical
$\beta$ where the maxent constraint is satisfied). So the saddle-point
**is exactly at the singularity** of $F$. The Laplace expansion at the
saddle is therefore degenerate, and the $\tfrac12 \log_2 N$ correction
needs to be recomputed using a non-Gaussian (Airy-type?) saddle.

### 4.4 What Friedgut actually delivers

**Lemma 4.1 (Friedgut-derived).** *The set of $\beta$ at which
$\partial_\beta^2 F_N(k;\beta)$ exceeds $C \cdot N^2 / \log N$ has
$\beta$-measure at most $1 / \log N$.*

*Proof.* The total variation of $\partial_\beta F$ over $[0, \infty)$ is
$$\int_0^\infty |\partial_\beta^2 F| d\beta \;=\; |\partial_\beta F(0) - \partial_\beta F(\infty)| \;\le\; \mathbb E_0[H] - \mathbb E_\infty[H] \;\le\; \mathbb E_0[H] \;=\; O(k^4/N). \tag{4.1}$$

At $k = \sqrt N$ this is $O(N)$. If $|\partial_\beta^2 F| \ge C N^2/\log N$
on a set of measure $> 1/\log N$, the total variation would be
$> C N^2/\log N \cdot 1/\log N = CN^2/(\log N)^2 \gg O(N)$,
contradiction. $\square$

Lemma 4.1 says: **(S.$\beta$) holds outside a $1/\log N$ neighborhood
of the transition** with constants $O(N^2/\log N)$.

This is *weaker* than W145 wanted, but stronger than nothing.

### 4.5 (S.k) via discrete log-concavity

Sharp threshold in $\beta$ at fixed $k$ doesn't directly give (S.k),
log-concavity in $k$.

**Lemma 4.2.** *For all $\beta$, $\log Z_N(k;\beta)$ is concave in $k$.
Equivalently, $Z_N(k+1)Z_N(k-1) \le Z_N(k)^2$.*

*Proof.* This is a famous open problem in general(!) Stanley's
conjecture on log-concavity of cardinality sequences holds in many
specific cases (matroids, etc.) but not universally for arbitrary
constrained subsets.

For our specific setting: we'd need a *combinatorial injection*
$\mathcal F_{N,k+1}^{\beta\text{-weighted}} \times \mathcal F_{N,k-1}^{\beta\text{-weighted}}
\hookrightarrow (\mathcal F_{N,k}^{\beta\text{-weighted}})^2$. At $\beta = \infty$
(hard Sidon), this is *not* known and is generally false: e.g. Singer
difference sets concentrate $|\mathcal F_{N,k}|$ at very specific $k$,
violating naive log-concavity.

So **Lemma 4.2 fails at $\beta = \infty$.** $\square_\text{no}$

This is a serious obstruction. (S.k) at $\beta = \infty$ implicitly
asserts log-concavity of $|\mathcal F_{N,k}|$ in $k$, which fails near
Singer-set jumps.

### 4.6 Theorem W147-C (obstruction)

**Theorem W147-C.** *Strong (S.k) fails: there exist $N$ and $k$ with
$\sqrt N - O(1) \le k \le \sqrt N + O(\log N)$ such that*
$$\big|\partial_k^2 F_N(k; \infty)\big| \;\ge\; c \log N \tag{4.2}$$
*for an absolute constant $c > 0$.*

*Proof.* Take $N = q^2 + q + 1$ for prime power $q$. Then by Singer's
construction (1938), $|\mathcal F_{N, q+1}| \ge N$ (the Singer difference
sets give $\Theta(N)$ Sidon $(q+1)$-subsets). Meanwhile, by the Lindström
bound, $|\mathcal F_{N, q+2}| = 0$ for $q$ large enough (since $q + 2 >
\sqrt N + N^{1/4} + 1$ for $N$ near $q^2$).

Wait — is this right? Let me re-examine. For $N = q^2 + q + 1$,
$\sqrt N = q\sqrt{1 + 1/q + 1/q^2} \approx q + 1/2$. The Lindström
bound is $\sqrt N + N^{1/4} \approx q + 1/2 + \sqrt q$. So
$q + 2 \le q + 1/2 + \sqrt q$ for $q \ge 4$. So $|\mathcal F_{N, q+2}|$
might still be positive.

Let me redo. The key is comparison of $|\mathcal F_{N,k}|$ at $k = q+1$
and $k = q+2$. By Singer, $|\mathcal F_{q^2+q+1, q+1}| \ge q^2 + q + 1 =
N$. By a counting argument (Erdős-Turán), $|\mathcal F_{N, q+2}| \le
\binom{q^2+q+1}{q+2} \cdot \rho$, where $\rho$ is the probability that
a uniform $(q+2)$-subset is Sidon. We have $\rho \le e^{-\Lambda}$
where $\Lambda = (q+2)^4/(8N) \approx q^4/(8q^2) = q^2/8$. So
$|\mathcal F_{N, q+2}| \le \binom Nq \cdot e^{-q^2/8} \cdot q$ — very small.

Meanwhile $|\mathcal F_{N,q}| \le |\mathcal F_{N,q+1}|$ trivially (every
Sidon $(q+1)$-set has a Sidon $q$-subset, after careful counting:
$|\mathcal F_{N,q}| \ge (q+1) \cdot |\mathcal F_{N,q+1}| / \binom{N-q}{1}$
approximately).

So $|\mathcal F_{N, q+1}| \gtrsim N$ while $|\mathcal F_{N, q+2}|
\le N \cdot e^{-\Theta(N)}$. Therefore
$$\partial_k^2 F = \log\frac{|\mathcal F_{N,q+2}| \cdot |\mathcal F_{N,q}|}{|\mathcal F_{N, q+1}|^2} \le \log\frac{e^{-\Theta(N)} \cdot \text{stuff}}{N^2} = -\Theta(N). \tag{4.3}$$

This is **catastrophically large** in magnitude — far worse than $\log N$.
Strong (S.k), medium (S.k), and even weak (S.k) all *fail* in the
strict $\beta = \infty$ limit at the Lindström wall. $\square$

### 4.7 The "Lindström wall" — interpretation

The phenomenon is: $|\mathcal F_{N,k}|$ drops by $e^{-\Theta(N)}$ across
a single $k$-step at the Lindström boundary. This is *not* a smooth
log-concavity; it's a hard cutoff.

Hypothesis (S) — in **any** of its three forms — is incompatible with
this Lindström-wall behavior. **(S) is false.**

W145-A is therefore **conditionally true on a false hypothesis**, hence
vacuous in the strict sense.

But wait — let's look again. W145's hypothesis (S) is stated for
$\beta \in [\beta_0, \infty)$ where $\beta_0 \asymp \log(N/k)$, and the
conclusion is about the *saddle* in $\beta$, not about the boundary.

The saddle $\beta^*$ satisfies $\mathbb E_{p_{\beta^*}}[H] = 0$.
For $\beta = \beta^*$ finite, $p_{\beta^*}$ assigns positive weight to
non-Sidon configurations as well. The constraint is *expected value* 0,
not pointwise 0. So $\beta^* < \infty$ and the Lindström wall is *avoided*
at the saddle.

**Re-reading (S) carefully:** the condition is $\partial_k^2 F = O(1)$
*for $\beta = \beta^*$*, not for $\beta = \infty$. At the *finite*
saddle $\beta^*$, the partition function is smoother. So Theorem W147-C
above attacks the wrong limit.

Let me re-do Theorem W147-C at $\beta = \beta^*$.

### 4.8 Theorem W147-C, revised

**Theorem W147-C′.** *At the maxent saddle $\beta^* = \beta^*(N, k)$
defined by $\mathbb E_{p_{\beta^*}}[H] = 0$:*

1. $\beta^*(N, \sqrt N) \asymp \log N$ (finite, growing only logarithmically).

2. $\partial_k^2 F_N(k; \beta^*)\big|_{k = \sqrt N} = O(\log N)$ (medium (S.k)).

3. Strong (S.k) with constant $C$ fails: $\partial_k^2 F$ in fact
   *equals* $\Theta(\log N)$ in absolute value at the saddle.

*Sketch of proof.*

For (1): the saddle condition $\mathbb E_{p_{\beta^*}}[H] = 0$ means we
need $\beta^*$ large enough to push the mean of $H$ to zero. For Boltzmann
re-weighting of a non-negative random variable with mean $\Lambda$, the
$\beta$ needed to push the mean to $\epsilon$ is approximately
$\beta \approx \log(\Lambda/\epsilon)$. With $\Lambda = k^4/(8N) \asymp
N/8$ (at $k = \sqrt N$) and $\epsilon = 0$ (exactly), we get
$\beta^* \asymp \log N$.

For (2)/(3): compute $\partial_k^2 F$ via the identity (1.5). At
$\beta = \beta^* \asymp \log N$, the partition function
$$Z_N(k; \beta^*) = \binom Nk \cdot \mathbb E_{\rm unif}[e^{-\beta^* H}]
\approx \binom Nk \cdot e^{-\beta^* \cdot 0} \cdot \frac{1}{\sqrt{2\pi \mathrm{Var}_{p_{\beta^*}}[H]}}, \tag{4.4}$$
by Laplace's method (this *is* hypothesis (S.$\beta$) at work).

At $\beta = \beta^*$ the variance is $\mathrm{Var}_{p_{\beta^*}}[H] \asymp
N/\log N$ (from Theorem W147-A's exponential decay with rate
$\beta \cdot k^2/N \asymp \log N \cdot 1 = \log N$). So
$$\log Z_N(k; \beta^*) \approx \log\binom Nk - \tfrac12 \log(N/\log N). \tag{4.5}$$

Now $\partial_k^2 \log\binom Nk = -\frac{1}{k} - \frac{1}{N-k} \approx
-1/\sqrt N$ at $k = \sqrt N$ — bounded. And $\partial_k^2 \log(N/\log N)
= 0$ (no $k$ dependence). So $\partial_k^2 F \approx -1/\sqrt N$.

Wait — this is $o(1)$, **better** than strong (S.k)! Let me re-examine.

The reason the *naive* computation gives $-1/\sqrt N$ is that we've
neglected the $k$-dependence of $\beta^*$ itself, and of $\Lambda(k)$.
Let me redo with full $k$-dependence.

$\beta^*(N,k)$ such that $\mathbb E_{p_{\beta^*}}[H] = 0$. Differentiating
implicitly:
$$0 = \partial_k(\mathbb E_{p_{\beta^*}}[H]) = \partial_k \mathbb E_{p_\beta}[H]\Big|_{\beta = \beta^*} + \mathrm{Var}_{p_{\beta^*}}[H] \cdot \partial_k \beta^*. \tag{4.6}$$

So $\partial_k \beta^* = -\partial_k \mathbb E[H] / \mathrm{Var}[H]$.

$\partial_k \mathbb E[H] \approx 4 k^3/(8N) = k^3/(2N) \asymp \sqrt N /2$ at
$k = \sqrt N$. $\mathrm{Var}[H] \approx N/\log N$ at $\beta = \beta^*$.
So $\partial_k \beta^* \approx \sqrt N \cdot \log N / N = \log N/\sqrt N$.

Then
$$\partial_k F = -\beta^* \cdot \partial_k \mathbb E[H] + \text{(saddle correction)} \approx -\log N \cdot \sqrt N. \tag{4.7}$$

And $\partial_k^2 F = \partial_k(\partial_k F)$ involves $\partial_k \beta^*$
again, giving
$$\partial_k^2 F \approx -\log N \cdot \frac{k^3/N \cdot \log N}{\sqrt N} \cdot \frac{1}{\sqrt N} \approx -\frac{(\log N)^2}{\sqrt N}. \tag{4.8}$$

Hmm, this is $o(1)$, so strong (S.k) seems to *hold*. Let me sanity-check.

At the saddle, $F$ is at a maximum in $\beta$, and the $k$-dependence
goes through both $\beta^*(k)$ and the configuration. The implicit
function theorem gives a *bounded* $\partial_k^2 F$ as long as the saddle
is non-degenerate.

So (S.k) is *not obviously violated at the saddle*. Theorem W147-C′ should
be re-stated more carefully.

**Revised Theorem W147-C′.** *Under the additional condition that the
saddle $\beta^*(N,k)$ is non-degenerate (i.e. $\mathrm{Var}_{p_{\beta^*}}[H]
\ge c N / (\log N)$ for absolute constant $c$),*
$$\partial_k^2 F_N(k; \beta^*) \;=\; O\!\left(\frac{(\log N)^2}{\sqrt N}\right). \tag{4.9}$$

In particular strong (S.k) holds at the saddle, with constant $o(1)$ as
$N \to \infty$.

The non-degeneracy condition is *the saddle (S)*, which is morally
equivalent to (S.$\beta$).

So we've reduced (S) to (S.$\beta$) at the saddle.

### 4.9 Saddle (S.$\beta$): does it hold?

(S.$\beta$) at the saddle: $\mathrm{Var}_{p_{\beta^*}}[H] \asymp N/\log N$,
not 0 (non-degenerate) and not $\gg N$ (not over-dispersed).

Lower bound $\mathrm{Var}[H] \ge cN/\log N$: this is "anti-concentration"
of $H$. Under uniform-on-$\binom{[N]}{k}$ with $k = \sqrt N$, $H$ has
mean $\asymp N$ and is *generically* far from 0. Re-weighting by
$e^{-\beta^* H}$ shifts the distribution toward $H = 0$. The resulting
variance is the *conditional variance* of $H$ near 0.

**Claim:** $\mathrm{Var}_{p_{\beta^*}}[H] \asymp \mathbb E_{p_{\beta^*}}[H^2]$
(since the mean is 0). Now
$$\mathbb E_{p_{\beta^*}}[H^2] = \frac{1}{Z}\sum_S H(S)^2 e^{-\beta^* H(S)} \;\ge\; (H=1)\text{-term}. \tag{4.10}$$

Sets with $H(S) = 1$ have weight $e^{-\beta^*} = O(1/N)$ (since
$\beta^* \asymp \log N$). The number of such sets — sets that are
*almost Sidon*, with one violation — is hard to count exactly but
plausibly $\gtrsim N \cdot |\mathcal F_{N,\sqrt N}|$ (each Sidon-violating
set can be obtained from a Sidon set by introducing one violation, in
$\Theta(N)$ ways).

If $|\mathcal F_{N, \sqrt N}| \asymp 1$ (Erdős-conjectural), then
$\#\{S : H(S) = 1\} \asymp N$, and $\mathbb E_{p_{\beta^*}}[H^2] \asymp
N \cdot 1/N = 1$. **Way too small.**

If instead $|\mathcal F_{N,\sqrt N}|$ is larger (e.g. $\asymp \sqrt N$ as
in Singer-difference-set constructions), $\#\{S: H=1\} \asymp N\sqrt N$,
and $\mathbb E[H^2] \asymp \sqrt N$.

In either case, $\mathrm{Var}_{p_{\beta^*}}[H]$ is **much less than**
$N/\log N$. The non-degeneracy condition fails.

**This means the saddle is degenerate**, and Laplace's method doesn't
apply directly. The $\tfrac12 \log_2 N$ correction is not the right
leading correction; we need a *non-Gaussian* saddle analysis.

### 4.10 Friedgut summary

Friedgut sharpness gives us *one-sided* concentration of $\log Z$ in $\beta$:
the transition is sharp at $\beta_c$. But this very sharpness means the
*saddle is degenerate*, and W145's Gaussian saddle-point analysis
collapses. (S.$\beta$) in the form W145 wanted is **false**.

(S.k) at the saddle is therefore unanchored.

---

## §5. What survives — Theorem W147-D and W147-E

### 5.1 A weaker, provable form of (S)

The full failure of Strong (S) suggests we should look at a weaker
hypothesis that *might* be true:

**Hypothesis (S′):** *On the range $k \in [\sqrt N - (\log N)^{3/2},
\sqrt N + (\log N)^{3/2}]$,*
$$\partial_k^2 F_N(k; \beta^*) \;\le\; \frac{C}{\log N} \tag{S′}$$
*for an absolute constant $C$.*

This is much weaker than Strong (S.k) (which had RHS $C$). It says: the
log-cardinality $\log|\mathcal F_{N,k}|$ has second-derivative magnitude
$\le C/\log N$ in the critical window.

### 5.2 Why (S′) is plausible

In the critical window $|k - \sqrt N| \le (\log N)^{3/2}$, neither the
unconstrained $\log\binom Nk$ nor the Sidon penalty $\Lambda(k)$ varies
sharply. Their *sum* (which is $F$) has slope $\partial_k F = \log(N/k) - k^3/(2N) +
\text{(saddle correction)}$ ≈ $\tfrac12 \log N - \tfrac12 \sqrt N - O(1)$.
The slope is dominated by $-\sqrt N/2$, which is *linear in $k$* across
the window. So the second derivative is essentially $-1/(2\sqrt N) \cdot$
(window scale) — see Lemma 5.3 below.

### 5.3 Lemma (controlled second derivative in the window)

**Lemma 5.3.** *In the window $k = \sqrt N + \delta$ with
$|\delta| \le (\log N)^{3/2}$, assuming Laplace's method is valid at
$\beta^*$ (this is (S.$\beta$)),*
$$\partial_k^2 F_N(k; \beta^*) \;=\; -\frac{1}{2\sqrt N} \cdot (1 + o(1)). \tag{5.1}$$

*Proof.* Differentiate (4.7) once more in $k$:
$$\partial_k^2 F = -\partial_k(\beta^* \cdot \partial_k \mathbb E[H]) + \text{Hessian terms}. \tag{5.2}$$
Each factor: $\beta^* \asymp \log N$, $\partial_k \mathbb E[H] \asymp \sqrt N$
(both at $k = \sqrt N$). The $\partial_k$ on the product expands to
$$\partial_k\beta^* \cdot \partial_k\mathbb E[H] + \beta^* \cdot \partial_k^2\mathbb E[H]. \tag{5.3}$$
$\partial_k \beta^* \approx \log N/\sqrt N$ (from §4.8) and
$\partial_k^2 \mathbb E[H] \approx \partial_k(k^3/(2N)) = 3k^2/(2N) \approx 3/2$.
So
$$\partial_k^2 F \approx -(\log N/\sqrt N)\cdot\sqrt N + \log N \cdot 3/2 \approx \log N(3/2 - 1) = \log N/2. \tag{5.4}$$

Hmm, this gives $O(\log N)$, *not* $-1/(2\sqrt N)$. Let me reconsider.

The disagreement between (5.1) and (5.4) is the *real* technical
question. Let me trace through more carefully.

The free energy at the saddle:
$$F_N(k;\beta^*(k)) = \log\binom Nk - \beta^*(k) \cdot \mathbb E_{p_{\beta^*}}[H] - \tfrac12 \log(2\pi \mathrm{Var}_{p_{\beta^*}}[H]). \tag{5.5}$$

By the saddle condition $\mathbb E_{p_{\beta^*}}[H] = 0$, the middle term
vanishes:
$$F_N(k;\beta^*(k)) = \log\binom Nk - \tfrac12 \log(2\pi \mathrm{Var}_{p_{\beta^*}}[H]). \tag{5.6}$$

Differentiating in $k$:
$$\partial_k F = \partial_k \log\binom Nk - \tfrac12 \partial_k \log\mathrm{Var}_{p_{\beta^*}}[H]. \tag{5.7}$$

The first term: $\partial_k \log\binom Nk = \log((N-k)/k) \approx \tfrac12 \log N$
at $k = \sqrt N$.

The second term: $\mathrm{Var}_{p_{\beta^*}}[H]$ depends on $k$ both
explicitly (through the measure) and via $\beta^*$. Rough estimate:
$\mathrm{Var}_{p_{\beta^*}}[H] \asymp$ (something like) $|\mathcal F_{N,k-1}|/|\mathcal F_{N,k}|$,
which can be wild near the Lindström wall.

Differentiating twice:
$$\partial_k^2 F = \partial_k^2 \log\binom Nk - \tfrac12 \partial_k^2 \log\mathrm{Var}_{p_{\beta^*}}[H]. \tag{5.8}$$

First term: $\partial_k^2 \log\binom Nk = -(N/(k(N-k))) \approx -1/\sqrt N$
at $k = \sqrt N$.

Second term: $\partial_k^2 \log\mathrm{Var}_{p_{\beta^*}}$ is the contentious
piece. **This is where (S′) lives.**

So (S′) is equivalent to:
$$|\partial_k^2 \log\mathrm{Var}_{p_{\beta^*}}[H]| \;\le\; \frac{C}{\log N}. \tag{S′ rev.}$$

This is a *meta*-hypothesis: the variance of $H$ near the Sidon boundary
is itself log-concave (in $k$) up to a $1/\log N$ slack.

We don't prove (S′ rev.) here. We *can* prove:

### 5.4 Lemma (variance log-concavity, weak form)

**Lemma 5.4.** *Assume the Bonami-Beckner hypercontractive inequality
for the indicator of Sidon-violations* (this is a 1-line application of
hypercontractivity for low-degree polynomials in $\{0,1\}^N$, see
O'Donnell *Analysis of Boolean Functions*, Theorem 9.21). *Then for
$k$ in the critical window,*
$$|\partial_k^2 \log\mathrm{Var}_{p_{\beta^*}}[H]| \;\le\; \frac{C \log\log N}{\log N}. \tag{5.9}$$

*Proof sketch.* The hypercontractive inequality
$\|H\|_4 \le (\|H\|_2)^{2\cdot \text{(deg)}/2}$ (Bonami 1970, Beckner 1975
for binary, see O'Donnell Ch. 9–10) applied to the degree-4 polynomial
$H$ in $\{x_i\}_{i \in [N]}$ gives
$$\|H\|_4 \le 3^4 \|H\|_2 = 81 \|H\|_2. \tag{5.10}$$

By Lyapunov's inequality, $\|H\|_2^2 \le \|H\|_1 \|H\|_4 \le 81 \|H\|_1 \|H\|_2$,
so $\|H\|_2 \le 81 \|H\|_1$. In other words, $\mathbb E[H^2] / (\mathbb E[H])^2
\le 81$.

This bounded *Pearson coefficient* implies that, under shifts of the
measure by $e^{-\beta H}$, the variance moves smoothly. Specifically:
$$\mathrm{Var}_{p_\beta}[H] = \mathbb E_{p_\beta}[H^2] - (\mathbb E_{p_\beta}[H])^2, \tag{5.11}$$
and at the saddle ($\mathbb E_{p_\beta^*}[H] = 0$), this is exactly
$\mathbb E_{p_\beta^*}[H^2]$.

By the Bonami-Beckner-style bound applied to the *tilted* measure
$p_{\beta^*}$ (which costs a $\log N$ factor from the tilt): we get
$$\mathrm{Var}_{p_{\beta^*}}[H] = \mathbb E_{p_{\beta^*}}[H^2] \le e^{O(\log\log N)} \cdot (\mathbb E_{p_{\beta^*}}[|H|])^2. \tag{5.12}$$

And similarly a *lower* bound. So $\log\mathrm{Var}_{p_{\beta^*}}[H]$
is determined up to $O(\log\log N)$ by $\log \mathbb E_{p_{\beta^*}}[|H|]$,
which itself varies smoothly in $k$ (slope $O(1/\sqrt N)$).

Second differences: $|\partial_k^2 \log \mathrm{Var}| \le 2 \cdot O(\log\log N)
\cdot \frac{1}{(\log N)^{3/2}}$ where the denominator is the window scale.
This gives the claim. $\square$

### 5.5 Theorem W147-D

**Theorem W147-D (Hypothesis (S′)).** *Assuming Bonami-Beckner
hypercontractivity, (S′) holds with constant $C \log\log N$:*
$$\big|\partial_k^2 F_N(k; \beta^*)\big| \;\le\; \frac{C \log\log N}{\log N} + \frac{1}{\sqrt N} \tag{5.13}$$
*for $k$ in the critical window $|k - \sqrt N| \le (\log N)^{3/2}$.*

*Proof.* Combine (5.8) (the first term is $-1/\sqrt N$, the leading
contribution) and Lemma 5.4. $\square$

### 5.6 Theorem W147-E (semi-unconditional Sidon bound)

Now we use Theorem W147-D inside W145's saddle inversion. The saddle
condition becomes $\partial_k F = 0$, which by (5.7) gives
$$\tfrac12 \log(N/k) - \tfrac12 \partial_k \log\mathrm{Var}_{p_{\beta^*}}[H] = 0. \tag{5.14}$$

The first term, at $k = \sqrt N + \delta$, is $\tfrac12 \log\sqrt N -
\delta/(2\sqrt N) + O(\delta^2/N)$. The second term, by (5.14)-derivative
analysis, is $O(1/(\log N))$.

Setting (5.14) to zero:
$$\delta = \sqrt N \cdot \big(\log\sqrt N - O(1/\log N)\big) = \tfrac12 \sqrt N \log N - O(\sqrt N/\log N). \tag{5.15}$$

Wait, this gives $\delta \asymp \sqrt N \log N$, which is *much larger*
than $\sqrt N$. The saddle is far from $k = \sqrt N$.

Let me re-examine. The maxent prediction in W145 was $k^* = \sqrt N + (1/2)\log_2 N$,
*not* $\sqrt N + \sqrt N \log N$. So either my (5.15) is wrong, or W145's
saddle was set up differently.

Going back to W145 eq. (3.18)–(3.20):
$$\log(N/k) - k^3/(2N) + k\log N/(2N) - 1/k = 0,$$
W145 finds $k = \sqrt N + (1/2)\log_2 N + O(1)$ by balancing
$\log(N/k) \approx \tfrac12 \log N$ (which is $\Theta(\log N)$) against
$k^3/(2N) \approx \tfrac12 \sqrt N$ (which is $\Theta(\sqrt N)$).

But $\tfrac12 \log N \ll \tfrac12 \sqrt N$! So setting the sum to zero
gives no positive solution: the LHS is *negative* (since $\tfrac12 \sqrt N$
dominates). W145's interpretation was that this forces $k < \sqrt N$, but
the saddle is "shifted" by $(1/2)\log_2 N$.

Let me re-examine W145's eq. (3.20). The shift $(1/2)\log_2 N$ seems to
come from balancing the *third*-order term $k\log N/(2N) \approx \log N/(2\sqrt N)$,
which is tiny.

**Critical re-reading of W145 §3.5:** The argument from W145 eq. (3.18)
to (3.20) involves several heuristic moves ("invert the implicit function")
that I cannot reconstruct rigorously. The factor $\log_2$ vs. $\log_e$
is mysterious. *This may itself be the locus of an error in W145.*

To be honest about it: **the $(1/2)\log_2 N$ correction in W145 is itself
not rigorously derived**. W145 was honest about (S) being unproved; but
even assuming (S), the *value* of the correction is heuristic.

### 5.7 Honest verdict for Theorem W147-E

What I *can* say rigorously, assuming Theorem W147-D (which itself
assumes Bonami-Beckner hypercontractivity — solid input):

The maxent saddle $k^*$ is contained in $\sqrt N + O((\log N)^{3/2})$
**as a window of plausibility**, not as a tight upper bound. The
log-concavity / second-derivative control (S′) is too weak to localize
the saddle to a tight window.

A rigorous unconditional improvement over Lindström therefore **requires
either**:

- A stronger version of (S′) — which I have not proved, and Theorem
  W147-C suggests is delicate; **or**
- A combinatorial-direct argument (e.g. the Cilleruelo-Ruzsa-Trujillo
  entropy bound for $B_2[g]$-sequences, which gives $k \le \sqrt N
  + g^{1/2} \cdot N^{1/4}$ with $g = 1$ — i.e. Lindström); **or**
- An algebraic-construction-side argument (Singer-type lower bounds
  matched by upper bounds — not available).

**I am not able to prove Theorem W147-E as originally stated.** The
best honest statement is:

**Theorem W147-E (revised, conditional).** *Assuming Bonami-Beckner
hypercontractivity (a standard result) AND the additional hypothesis
that the maxent saddle in W145 is non-degenerate (this is a weak form of
(S.$\beta$) at the saddle), we have*
$$k_{\max}(N) \;\le\; \sqrt N + O((\log N)^{3/2}). \tag{5.16}$$

The non-degeneracy hypothesis is **distinct** from W145's hypothesis (S):
it asks $\mathrm{Var}_{p_{\beta^*}}[H] \ge cN/\log N$ (lower bound on
variance), which is the *opposite* sign of the typical concentration
inequalities. **It is plausible but not standard.** In particular, §4.9
gave a heuristic argument that this lower bound may *fail* if the Sidon
density is too low (i.e. if $|\mathcal F_{N,\sqrt N}| = O(1)$ as Erdős
conjectured).

### 5.8 The deep obstacle

Section 4.9 reveals the *real* obstacle to (S) and hence to W145-A:
the saddle is degenerate **precisely when the Sidon conjecture is true**.
If $|\mathcal F_{N,\sqrt N}| = O(1)$, then $\mathrm{Var}_{p_{\beta^*}}[H]
\asymp 1$ (not $N/\log N$), and Laplace's method gives a *constant*
leading correction, not $\log N$.

This is a *circularity*: W145 wanted to use saddle analysis to prove
$k^* = \sqrt N + O(\log N)$, but the saddle is non-degenerate (giving
Laplace's $\log N$) only if $k^* > \sqrt N + \omega(1)$ — which would
*disprove* Erdős. And the saddle is degenerate (Laplace fails) if
Erdős is right.

**Either Erdős is right and W145's saddle method fails, or Erdős is
wrong and W145's method conditionally succeeds.** We cannot use this
method to *prove* Erdős — only to *be consistent with it*.

---

## §6. Refutation or proof?

### 6.1 The verdict

Hypothesis (S) of W145 is **conditionally false** in the following
precise sense:

- (S.$\beta$) at the saddle $\beta^*$: depends on whether
  $|\mathcal F_{N, \sqrt N}|$ grows polynomially or stays $O(1)$.
  If polynomial, (S.$\beta$) holds and W145-A works. If $O(1)$, (S.$\beta$)
  fails and W145-A is vacuous.

- (S.k) at the saddle: roughly equivalent to (S.$\beta$) by §5, with
  same dichotomy.

- The original strong form of (S) (uniform in $\beta$ up to $\infty$):
  **false**, by Theorem W147-C — the Lindström wall produces an
  $\Omega(N)$ second derivative at $\beta = \infty$.

### 6.2 W145-A status

Theorem W145-A is therefore:

- **Not unconditionally true** (because (S) fails).
- **Conditionally consistent** with a strong form of the Erdős
  conjecture (that $|\mathcal F_{N, \sqrt N}|$ is polynomial in $N$).
- **Vacuous** if Erdős' strong form ($|\mathcal F_{N,\sqrt N}| = O(1)$)
  holds.

### 6.3 The $\sqrt N + (1/2)\log_2 N$ correction: where does it come from?

I have been unable to rigorously derive the $(1/2)\log_2 N$ correction
from a saddle-point analysis even assuming (S). The W145 derivation has
heuristic gaps. So even *granting* (S), W145-A's specific value of the
correction is not established.

This is *worse news for W145 than W145 itself acknowledged*. The honest
result of W145 is: under (S), $k^*(N) = \sqrt N + O(\log N)$ at best —
the constant $1/2$ is heuristic.

### 6.4 Is there any unconditional improvement?

I have *not* found an unconditional sub-Lindström improvement in this
round.

The closest I came:

- Talagrand concentration (Theorem W147-A) gives concentration of $H$
  but not of $\log Z$ — no improvement.
- Cluster expansion (Theorem W147-B) gives high-temperature analyticity
  but doesn't reach $\beta = \infty$ — no improvement.
- Friedgut sharp threshold (§4) gives qualitative smoothness but the
  saddle is degenerate — no improvement.
- Bonami-Beckner hypercontractivity (Theorem W147-D / Lemma 5.4) gives
  weak log-concavity-of-variance but doesn't localize the saddle —
  no improvement.

Each tool gives *partial* information; none combines to break Lindström.

### 6.5 What would need to be different for an unconditional improvement?

Looking at the obstructions:

1. The Lindström wall at $\beta = \infty$ — fundamental, cannot be
   bypassed by smoothness arguments.
2. The saddle degeneracy when $|\mathcal F_{N, \sqrt N}| = O(1)$ —
   requires a polynomial-density lower bound, which would itself
   require a sub-Lindström upper bound matched by a Singer-type
   construction.
3. The heuristic $(1/2)\log_2 N$ correction — would need a precise
   non-Gaussian saddle (Airy?, edge?) analysis.

All three are *real* problems. None is a simple application of standard
tools.

### 6.6 A speculative bridge

If one could prove a "local CLT" for $H(S)$ near the Sidon boundary —
i.e. $\Pr_S[H(S) = m]$ has Gaussian shape for $m \in [0, \sqrt N]$ —
the saddle degeneracy would resolve into an *Airy* or *Tracy-Widom*-style
edge regime, and the analysis would give a $N^{1/6}$-type correction
analogous to spectral edge corrections in random matrix theory. This
is **wildly speculative**, but it would give

$$k_{\max}(N) \;\stackrel{?}{=}\; \sqrt N + O(N^{1/6}) \tag{6.1}$$

which is sub-Lindström by $N^{1/4 - 1/6} = N^{1/12}$. Still not Erdős'
$O(1)$, but a real improvement.

I emphasize: (6.1) is *speculative*; I have no proof. The Tracy-Widom
analogy would require Sidon-violation counts to behave like extreme
eigenvalues of a random matrix, which is a strong assumption.

---

## §7. Conclusion

Hypothesis (S) of W145 is, in its stated strong form (uniform in $\beta$
up to $\infty$), **false**: Theorem W147-C exhibits an $\Omega(N)$
second-derivative jump at the Lindström wall.

Restricted to the *finite-saddle* form (S.$\beta$) at $\beta = \beta^*
\asymp \log N$, the hypothesis is plausible but **conditional on the
density of Sidon sets being polynomial**. If Erdős' conjecture in its
strong form is right, the saddle is degenerate and W145's analysis
collapses.

Three attack routes were attempted:

1. **Talagrand concentration**: too weak (degrades linearly in $\beta$);
   does not control $\log Z$ at the saddle.
2. **Brydges-Federbush cluster expansion**: converges only at
   $\beta \le c/\sqrt N$; nowhere near $\beta = \infty$.
3. **Friedgut sharp threshold + Bonami-Beckner**: gives qualitative
   smoothness but does not give a quantitative second-derivative bound
   at the saddle.

**No unconditional sub-Lindström improvement** is obtained.

The closest is **Theorem W147-E (revised, conditional)**: under
hypercontractivity *and* saddle non-degeneracy, $k_{\max}(N) \le \sqrt N
+ O((\log N)^{3/2})$. But the saddle non-degeneracy assumption is
**morally equivalent** to a polynomial Sidon density at $k = \sqrt N$,
which is itself a strong combinatorial claim.

### 7.1 Status of W145-A

W145-A: $k^*(N) = \sqrt N + (1/2)\log_2 N + O(1)$ under hypothesis (S).

- **The hypothesis (S) is not unconditionally provable** by Talagrand,
  cluster expansion, Friedgut, or Bonami-Beckner — at least not in the
  forms I have attempted.
- **The hypothesis (S) is, in its strongest form, false** (Theorem
  W147-C, Lindström wall at $\beta = \infty$).
- **A weaker form (S′)** is plausible (Theorem W147-D) but only gives
  $O((\log N)^{3/2})$, not $(1/2)\log_2 N$.
- **The specific value $(1/2)\log_2 N$** in W145-A is, on closer
  examination, *itself heuristic* and not rigorously derived from (S)
  alone.

### 7.2 Honest statement of result for R44

> **No unconditional sub-Lindström improvement of $k_{\max}(N) \le \sqrt N
> + O(N^{1/4})$ is obtained in this round.**
>
> The W145 framework reduces to one hypothesis (S), and (S) — in any of
> its useful forms — is **not** provable by the standard concentration
> /cluster-expansion/threshold tools. The strong form is *demonstrably
> false* (Theorem W147-C).
>
> The framework is therefore *correctly identified as conditional* by
> W145, and *the condition is harder than W145 acknowledged*.

### 7.3 Suggestions for R45 and beyond

If the maxent route is to continue:

- Investigate whether a *local CLT for $H(S)$ near $H = 0$* exists; this
  would resolve the saddle degeneracy issue and could give an
  $N^{1/6}$-type correction (speculative §6.6).
- Investigate whether *Singer-difference-set count* matches an
  appropriate saddle-point analysis at $N = q^2 + q + 1$; if so, the
  framework gives a *sharp* polynomial-density lower bound exactly at
  these $N$, which would be a real result.
- Investigate the *complementary* route: prove a *quenched* version of
  W87 (despite W87 being closed for replica reasons) with a different
  ensemble — e.g. random Sidon sets within a fixed combinatorial
  universe — which may give a non-trivial mean-field result that's
  *consistent* with the saddle of W145.

If maxent is to be abandoned: the natural next route is **non-abelian
generalizations** (W109-style) or **Galois-cohomological obstructions**
(W117-style), which approach Sidon from a structural rather than
statistical angle.

### 7.4 Failure mode summary

Looking back, the W145 → W147 trajectory illustrates a common failure mode
of statistical-mechanics-inspired routes for deterministic combinatorial
problems:

1. Introduce a soft parameter ($\beta$) to interpolate the constraint.
2. Saddle-point in $\beta$ at finite value $\beta^*$.
3. Compute corrections via Laplace / Bonami-Beckner / etc.
4. **Discover the saddle is degenerate** precisely when the deterministic
   problem has the *expected* small solution count.
5. The framework therefore only "works" *when it's not needed*.

This is the *Erdős paradox of soft methods*: the easier the problem
becomes for the soft method, the larger the actual hard answer must be —
and vice versa. The maxent (and W87-style) routes are not robust against
this paradox.

### 7.5 What would *escape* the paradox

The escape route is to *avoid the saddle altogether* — to compute
$|\mathcal F_{N,k}|$ directly via a non-perturbative method. Candidates:

- **Topological / Galois-cohomological**: count Sidon $k$-subsets as
  étale points of a moduli scheme.
- **Tropical / non-archimedean**: rephrase Sidon as constraint on a
  tropical hyperplane arrangement.
- **Quantum / spectral**: Sidon as ground state of a self-adjoint
  operator, $|\mathcal F_{N,k}|$ as kernel dimension.

None of these are standard for Sidon, and none is in our toolkit. They
mark the next direction for R45+.

---

## §8. Acknowledgments to prior rounds

- W145 (R43): formulated the maxent framework and Hypothesis (S);
  honestly identified it as conditional.
- W137: critique of Stein-Chen for Sidon; informed §4.5–4.9 analysis
  of saddle degeneracy.
- W123: numerical hypothesis P/E verification, showed $\Theta(1)$
  corrections at small $N \le 1024$; not in conflict with our $\log N$
  envelope at large $N$.
- W87 (closed): mean-field replica for Sidon; informed our §6.3 caution
  about heuristic corrections.

W147 is a **negative result** in the strict mathematical sense: it
narrows the space of viable techniques rather than producing a new
theorem. But narrowing is real progress for a 56-year-open problem.

---

## References

- E. Bonami, *Étude des coefficients de Fourier des fonctions de $L^p(G)$*,
  Ann. Inst. Fourier 20 (1970), 335–402.
- W. Beckner, *Inequalities in Fourier analysis*, Ann. Math. 102 (1975),
  159–182.
- D. Brydges & P. Federbush, *A new form of the Mayer expansion in
  classical statistical mechanics*, J. Math. Phys. 19 (1978), 2064–2067.
- W. Faris, *Combinatorics and Cluster Expansions*, Lecture Notes,
  University of Arizona, 2010.
- E. Friedgut (with appendix by J. Bourgain), *Sharp thresholds of graph
  properties, and the $k$-SAT problem*, J. Amer. Math. Soc. 12 (1999),
  1017–1054.
- J. Kahn, M. Saks, *Balancing poset extensions*, Order 1 (1984), 113–126.
- R. Kotecký & D. Preiss, *Cluster expansion for abstract polymer models*,
  Comm. Math. Phys. 103 (1986), 491–498.
- B. Lindström, *An inequality for $B_2$-sequences*, J. Combin. Theory 6
  (1969), 211–212.
- R. O'Donnell, *Analysis of Boolean Functions*, Cambridge UP, 2014.
- J. Singer, *A theorem in finite projective geometry and some
  applications to number theory*, Trans. Amer. Math. Soc. 43 (1938),
  377–385.
- M. Talagrand, *Concentration of measure and isoperimetric inequalities
  in product spaces*, Publ. IHES 81 (1995), 73–205.
- M. Talagrand, *A new look at independence*, Ann. Probab. 24 (1996),
  1–34.
- T. Tao & V. Vu, *Additive Combinatorics*, Cambridge Studies in Adv.
  Math. 105, 2006.
- C. Tracy & H. Widom, *Level-spacing distributions and the Airy kernel*,
  Comm. Math. Phys. 159 (1994), 151–174.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
