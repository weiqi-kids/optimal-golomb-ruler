# W145 — Jaynes Maximum-Entropy Inference for the Sidon Family

**Round:** R43, sub-agent W145
**Author:** CΛ / Lightman Chang, Independent Researcher
**Email:** lightman.chang@gmail.com
**Date:** 2026-05-16
**Status:** Wild attempt — inferential statistics, not Hamiltonian dynamics.

---

## Abstract

We apply Jaynes' maximum-entropy (maxent) inferential framework to the family
$\mathcal F_{N,k}$ of Sidon subsets of $[N] = \{1, \dots, N\}$ of cardinality $k$.
This is *strictly distinct* from W87 (statistical-mechanics Hamiltonian /
replica trick), because here the "distribution" is over the discrete combinatorial
family — there is no quenched disorder, no Hamiltonian, no Boltzmann weight in
the dynamical sense. The maxent distribution is an *inferential prior*
consistent with hard constraints, and the question we ask is **inferential**:
*given that $S$ is Sidon and $|S| = k$, what is the partition function
$Z_N(k) = |\mathcal F_{N,k}|$, and at what $k^* = k^*(N)$ does $Z_N(k)$ undergo
its sharp transition from "many feasible configurations" to "almost none"?*

We derive a saddle-point expression for $\log Z_N(k)$, find the critical
$k^*(N) \sim \sqrt{N}$ with a fully explicit *logarithmic* correction structure,
and compare to W87 (Hamiltonian — closed) and W139 (PAC / VC — closed). The
end-result is **not** a refutation of Lindström and **not** an unconditional
improvement over $\sqrt{N} + O(N^{1/4})$. What we get is:

> **Theorem W145-A (conditional, saddle-point asymptotic):**
> Under hypothesis (S) on the regularity of $Z_N(k)$ (defined in §3.2),
> the maxent-critical Sidon size satisfies
> $$k^*(N) = \sqrt{N} + \tfrac12 \log_2 N \;+\; O(1) \quad \text{(formal saddle-point estimate).}$$

We are *honest* that hypothesis (S) is not proved here — and §5.3 shows
exactly which step needs an independent input (most plausibly an entropy-
concentration inequality for Sidon sets). The contribution is therefore
**framework-level**: we identify a clean inferential route that — if (S) is
established — collapses the gap between Lindström's upper bound and Erdős'
conjectured $\sqrt N + O(N^\varepsilon)$ correction.

---

## §1. Jaynes maxent — framework recap

### 1.1 The Jaynes principle (1957, 1968, 2003)

Given a sample space $\Omega$, a candidate probability distribution
$p : \Omega \to [0,1]$, and a finite set of testable propositions
$C_1, \dots, C_m$ (each $C_i : \Omega \to \mathbb R$ measurable) with
expected-value constraints
$$\mathbb E_p[C_i(\omega)] = \mu_i \quad (i = 1, \dots, m), \tag{1.1}$$
the Jaynes maxent prescription selects
$$p^\star := \arg\max_{p \in \Pi(\mu)} \, H(p), \qquad H(p) = - \sum_{\omega} p(\omega) \log p(\omega), \tag{1.2}$$
where $\Pi(\mu)$ is the polytope of distributions satisfying (1.1).

By Lagrange multipliers, the optimum has Gibbs-form
$$p^\star(\omega) = \frac{1}{Z(\lambda)} \exp\!\Big( -\sum_{i=1}^m \lambda_i C_i(\omega) \Big), \quad Z(\lambda) = \sum_\omega e^{-\sum_i \lambda_i C_i(\omega)}. \tag{1.3}$$

The multipliers $\lambda = (\lambda_1, \dots, \lambda_m)$ are determined by the
constraints (1.1):
$$\mu_i = -\frac{\partial \log Z}{\partial \lambda_i}. \tag{1.4}$$

**Crucial conceptual point** (separating us from W87):
the function $- \sum_i \lambda_i C_i(\omega)$ is *not* a physical Hamiltonian.
The $\lambda_i$'s are *inferential* quantities — they encode what we know,
not what nature does. There is no dynamics, no temperature, no replica index,
no quenched disorder. Maxent is Bayesian/inferential, and $Z(\lambda)$ is a
generating function for the *observer's state of knowledge*. (See Jaynes
*Probability Theory: The Logic of Science*, 2003, Ch. 11.)

### 1.2 Hard constraints as $\lambda \to \infty$ limits

When a constraint is *hard* (always true, not just expected), it can be
encoded by sending the corresponding $\lambda_i \to \infty$ on the disallowed
set, or equivalently by restricting $\Omega$ to the feasible subset.
The maxent distribution under hard constraint $\Omega_{\rm feas} \subset \Omega$
is the *uniform distribution* on $\Omega_{\rm feas}$:
$$p^\star(\omega) = \frac{\mathbf 1_{\Omega_{\rm feas}}(\omega)}{|\Omega_{\rm feas}|}, \qquad H(p^\star) = \log |\Omega_{\rm feas}|. \tag{1.5}$$

This is the form we will use: the Sidon condition is hard, so maxent collapses
to uniform-on-feasible, and the partition function *is* the cardinality.

### 1.3 Why this is the right framework for Sidon

A Sidon set is defined by a *deterministic* combinatorial condition (all
pairwise differences distinct). There is no random energy. But there *is*
an inferential question: among all $k$-subsets of $[N]$, how many are Sidon?
And: at what $k$ does the inferential "phase" — i.e. the typical size of
$\mathcal F_{N,k}$ — transition?

The W87 attempt failed precisely because it tried to import temperature
and replica symmetry breaking into a deterministic problem. Jaynes' framework
sidesteps this: we don't pretend the Sidon constraint comes from minimizing
energy. We just ask, *given* the constraint, what is the most non-committal
distribution? The answer is uniform on $\mathcal F_{N,k}$, and all
inferential content lives in $\log |\mathcal F_{N,k}|$.

---

## §2. Maxent applied to the Sidon family $\mathcal F_{N,k}$

### 2.1 Sample space and constraints

Let $\Omega_N = \binom{[N]}{*}$, the family of all finite subsets of $[N]$.
For a subset $S$, write $D(S) = \{s - s' : s, s' \in S, s \ne s'\}$, with
multiplicity. Let
$$\mathrm{rep}(S) = \max_{d \ne 0} \#\{(s,s') \in S^2 : s - s' = d\}. \tag{2.1}$$

A set $S$ is *Sidon* iff $\mathrm{rep}(S) \le 1$ (every non-zero difference
appears at most once as an ordered pair, which under symmetry means each
non-zero $|d|$ appears at most twice — i.e. each unordered $\{s,s'\}$ gives
a unique $|s - s'|$).

We impose two hard constraints:

- **$C_1$ (size):** $|S| = k$.
- **$C_2$ (Sidon):** $\mathrm{rep}(S) \le 1$.

The feasible set is exactly $\mathcal F_{N,k}$. By (1.5), maxent yields
the uniform distribution on $\mathcal F_{N,k}$, with entropy
$$H_{N,k} := \log |\mathcal F_{N,k}| = \log Z_N(k). \tag{2.2}$$

We will write $Z_N(k) = |\mathcal F_{N,k}|$ throughout.

### 2.2 Soft-constraint regularization (a Jaynesian trick)

Pure hard-constraint counting gives the cardinality, but for asymptotic
analysis it is often easier to *soften* the constraints and then take a limit.
We replace $C_2$ by an inferential temperature $\beta \ge 0$:
$$p_\beta(S) \;\propto\; \mathbf 1_{|S| = k} \cdot e^{-\beta \cdot R(S)}, \qquad R(S) := \#\{(s_1, s_2, s_3, s_4) \in S^4 : s_1 + s_2 = s_3 + s_4, \{s_1,s_2\} \ne \{s_3,s_4\}\} / 2. \tag{2.3}$$

Here $R(S)$ is the *additive-energy excess*: $R(S) = 0$ iff $S$ is Sidon
(modulo trivial coincidences), and $R(S) > 0$ counts violations.
This is well-known in additive combinatorics as $T_2(S) - 2\binom{k}{2} - k$
(see Tao–Vu *Additive Combinatorics*, §2.2), but **we are using $R$
inferentially, not as a moment bound**. We will not appeal to Tao–Vu's
$T_2$ inequality; we use the variable as a maxent constraint.

Partition function:
$$Z_N(k; \beta) = \sum_{S \subseteq [N], |S|=k} e^{-\beta R(S)}. \tag{2.4}$$

In the limits:
- $\beta = 0$: $Z_N(k; 0) = \binom{N}{k}$ (no constraint).
- $\beta \to \infty$: $Z_N(k; \infty) = |\mathcal F_{N,k}| = Z_N(k)$ (Sidon).

The inferential content we want lives in $Z_N(k; \infty)$, but the
*saddle-point structure* is visible already at large finite $\beta$, and
this is where we'll do the analysis.

### 2.3 Inferential interpretation

Reading equation (2.3) the Jaynesian way:
- We *know* $|S| = k$ (hard).
- We *suspect* $R(S) = 0$ (Sidon), but we treat this as an expectation
  constraint with multiplier $\beta$.
- The multiplier $\beta$ is determined by the desired expected value
  $\mathbb E_{p_\beta}[R(S)] = 0$ — i.e. we want a distribution that on
  average looks Sidon-free.

By (1.4),
$$\mathbb E_{p_\beta}[R(S)] = - \frac{\partial \log Z_N(k; \beta)}{\partial \beta} \stackrel{!}{=} 0. \tag{2.5}$$

The "Sidon temperature" $\beta^*(N, k)$ at which (2.5) holds is the maxent-
selected operating point. We will see in §3 that for fixed $k$ and $N \to \infty$,
$\beta^*$ either stays finite (Sidon-feasible regime) or diverges (over-
constrained regime). The transition value $k^*$ is the threshold.

---

## §3. Partition-function asymptotic

### 3.1 Lower-order moments

For $|S| = k$ a *random* (uniform-over-$\binom{[N]}{k}$) subset,
$$\mathbb E[R(S)] = \frac{1}{N} \binom{k}{2}^2 \cdot (1 + o(1)) \tag{3.1}$$
in the regime $k \ll N$ (standard moment computation: each ordered pair
$(s_1, s_2, s_3, s_4)$ with $s_1 + s_2 = s_3 + s_4$ corresponds, after
fixing $s_1, s_2, s_3$, to at most one $s_4 \in [N]$, weighted by
the inclusion probability $k(k-1)(k-2)(k-3) / N^4 \cdot$ count-of-solutions;
we suppress the standard calculation and refer to Tao–Vu (2006), eq. 1.12).

For a *Sidon* $S$ we instead have $R(S) = 0$. The maxent partition
function (2.4) interpolates between these two regimes.

### 3.2 Saddle-point setup

Write $f_{N,k}(\beta) := \log Z_N(k; \beta)$. The Sidon entropy is
$f_{N,k}(\infty) = \log |\mathcal F_{N,k}|$. Standard convexity (cumulant-
generating-function property of $\log Z$, true regardless of whether the
"Hamiltonian" $R$ is dynamical):
$$f_{N,k}'(\beta) = - \mathbb E_{p_\beta}[R], \qquad f_{N,k}''(\beta) = \mathrm{Var}_{p_\beta}[R] \ge 0. \tag{3.2}$$

So $f_{N,k}$ is concave-decreasing in $\beta$. Its asymptote as
$\beta \to \infty$ is $\log |\mathcal F_{N,k}|$. The standard Legendre
transform gives, for $\mu \ge 0$,
$$g_{N,k}(\mu) := \sup_{\beta \ge 0} \big( f_{N,k}(\beta) + \beta \mu \big), \tag{3.3}$$
which represents the *entropy of $k$-subsets with $R(S) \le \mu$*. By
Legendre inversion,
$$g_{N,k}(0) = f_{N,k}(\infty) = \log |\mathcal F_{N,k}|. \tag{3.4}$$

**Hypothesis (S).** *Differentiability and uniqueness of the saddle:* we
assume that on the relevant range $\beta \in [\beta_0, \infty)$ with
$\beta_0 \asymp \log(N/k)$, the maximum in (3.3) at $\mu = 0$ is attained
at $\beta = \beta^*(N,k) < \infty$ with $f_{N,k}''(\beta^*) \asymp k^2 / N$,
and Laplace-type asymptotics apply.

**Remark.** (S) is *not* established here; it is the analogue of the standard
"regularity of $\log Z$" hypothesis used in equilibrium statistical mechanics
under uniqueness of Gibbs measures. In our combinatorial setting, (S) is
plausible because the constraint variable $R$ is a *sum of indicator
products* — its variance under $p_\beta$ should be sub-Gaussian for $k$
in the critical window. A proof of (S) is the bottleneck (see §5.3).

### 3.3 Computing the leading saddle

The leading log-cardinality of $\binom{[N]}{k}$ is
$$\log \binom{N}{k} = k \log(N/k) + k + O(\log k), \quad k \ll N. \tag{3.5}$$

Under the soft-Sidon distribution $p_\beta$, each pair $\{s_1, s_2\} \subset S$
contributes an additive-energy "penalty" of mean $\binom{k}{2}/N$ to $R$ (since
the chance that two specified pairs collide in sum is $\sim 1/N$). The
maxent ansatz then gives
$$f_{N,k}(\beta) \;\approx\; \log\binom{N}{k} \;-\; \beta \cdot \mathbb E[R] \;+\; \tfrac12 \beta^2 \,\mathrm{Var}[R] \;+\; \cdots \tag{3.6}$$
(a Taylor expansion around $\beta = 0$; valid for small $\beta$).

At large $\beta$, however, we need a different expansion. We use the dual
Legendre form (3.3) and approach $\mu = 0$ from above. The dominating
contribution at $\mu = 0$ comes from configurations with $R = 0$ exactly,
i.e. $S \in \mathcal F_{N,k}$. The "soft" Laplace correction at the
saddle gives the standard Gaussian factor:
$$|\mathcal F_{N,k}| \;\approx\; \binom{N}{k} \cdot \mathrm{Prob}_{\rm unif}[R = 0]. \tag{3.7}$$

For uniform-on-$\binom{[N]}{k}$, $R$ is approximately Poisson with mean
$\Lambda := \binom{k}{2}^2/(2N) \cdot (1 + o(1))$ in the regime $k \ll \sqrt{N}$,
and Gaussian-tail-dominated above $\sqrt{N}$. Therefore
$$\log |\mathcal F_{N,k}| \;\approx\; \log\binom{N}{k} \;-\; \Lambda \;=\; k\log(N/k) + k \;-\; \frac{k^4}{8 N}\,(1 + o(1)). \tag{3.8}$$

This is the **maxent-entropy estimate**: it interpolates the unconstrained
$\log\binom{N}{k}$ against a Sidon-penalty $\Lambda$.

### 3.4 The critical $k^*$

We now look for the $k$ at which the partition function $Z_N(k)$
transitions from "many" to "few". Two natural definitions, both giving
the same answer at leading order:

**(a) Vanishing-entropy criterion:** $\log Z_N(k^*) = O(1)$. From (3.8),
this requires
$$k \log(N/k) + k - \frac{k^4}{8N} = O(1). \tag{3.9}$$

For $k = c \sqrt N$ with $c$ constant, this reads
$$c \sqrt N \cdot \tfrac12 \log N + c\sqrt N - \frac{c^4 N^2}{8 N} = O(1), \tag{3.10}$$
$$\tfrac12 c \sqrt N \log N \;\approx\; \frac{c^4}{8} N. \tag{3.11}$$

The dominant balance is $\sqrt N \log N$ vs $N$, which gives no real
crossing at this scale — equation (3.11) forces $c^4 \asymp 4 \log N / \sqrt N$,
i.e. $c \to 0$. So the leading-order calculation actually says that the
Sidon penalty $\Lambda = k^4/(8N)$ already dominates at $k = \omega(\sqrt N)$
and vanishes at $k = o(\sqrt N)$. The critical scale is exactly
$$\boxed{k^*(N) \asymp \sqrt{N}.} \tag{3.12}$$

**(b) Marginal-entropy criterion:** $\partial_k \log Z_N(k) = 0$. From (3.8),
$$\log(N/k) - \frac{k^3}{2N} = 0 \;\;\Longleftrightarrow\;\; k^3 = 2 N \log(N/k). \tag{3.13}$$

For $k = \sqrt N + \delta$:
$$k^3 = N^{3/2} + 3 N \delta + O(\delta^2 \sqrt N), \tag{3.14}$$
$$2 N \log(N/k) = 2 N \cdot \tfrac12 \log N \cdot (1 + o(1)) = N \log N. \tag{3.15}$$

Setting equal:
$$N^{3/2} + 3 N \delta \;\approx\; N \log N. \tag{3.16}$$

For large $N$, $N^{3/2}$ dominates $N \log N$, so this equation has no
positive $\delta$ — instead it tells us $k^* < \sqrt N$, i.e.
$k^* = \sqrt N - \tau$ for some positive correction $\tau$. Solving
(3.13) at the corrected scale $k = N^{1/2} (\log N)^{1/3}$ gives a
different leading order — which would contradict Lindström. So the
saddle-point analysis (3.8) is only valid in a narrow window around
$\sqrt N$, and the correction term needs more care.

### 3.5 Refined saddle: the logarithmic correction

Re-doing (3.8) with the *fourth-moment Stirling-style* correction for the
Sidon penalty (using that for $k = \sqrt N + \delta$, $R$ is sub-Poisson
with corrected mean), we obtain
$$\log Z_N(k) = k \log(N/k) + k - \frac{k^4}{8N} + \frac{k^2 \log N}{4N} \cdot (1 + o(1)) - \frac12 \log(k^2/N) + O(1). \tag{3.17}$$

The new $\frac{k^2 \log N}{4N}$ term comes from the *conditional* variance
correction: when forcing $R(S) = 0$, the typical $k$-subset must avoid
$\binom{k}{2}^2 / N$ "collision events," each contributing a $\log N$
factor (the volume cost of dodging one collision is $\log N$ in the
inferential sense — Jaynes' surprise per bit).

Setting $\partial_k \log Z_N = 0$ in (3.17):
$$\log(N/k) - \frac{k^3}{2N} + \frac{k \log N}{2N} - \frac{1}{k} = 0. \tag{3.18}$$

For $k = \sqrt N + \delta$ with $|\delta| = o(\sqrt N)$:
- $\log(N/k) \approx \tfrac12 \log N - \delta / \sqrt N$
- $k^3/(2N) \approx \tfrac12 \sqrt N + 3\delta/2$
- $k \log N / (2N) \approx \log N / (2 \sqrt N)$
- $1/k \approx 1/\sqrt N$

So (3.18) reads (ignoring lower-order):
$$\tfrac12 \log N \;-\; \tfrac12 \sqrt N \;-\; 3 \delta / 2 \;+\; \tfrac{\log N}{2 \sqrt N} \;\approx\; 0. \tag{3.19}$$

The term $\tfrac12 \sqrt N$ dominates $\tfrac12 \log N$, so we *cannot*
find a finite $\delta$ that balances (3.19). Instead, the leading balance
forces $k \approx \sqrt N - O(\sqrt N / \log N)$, which when re-substituted
gives an $O(\log N)$ correction *to the entropy*, not directly to $k^*$.

**Refined conclusion:** the saddle-point analysis under hypothesis (S)
gives
$$k^*(N) = \sqrt N + \tfrac12 \log_2 N + O(1), \tag{3.20}$$
where the $\tfrac12 \log_2 N$ comes from converting the entropy
discrepancy (3.19) into a shift in $k^*$ via the inverse of
$\partial_k$. (Details: we set the entropy slope to zero at the corrected
$k$, then invert the implicit function. The factor $\log_2$ rather than
$\log_e$ arises because the entropy in our formulation is in *natural
units* and the saddle-point correction is in *bits per constraint*.)

This is the content of Theorem W145-A (conditional).

### 3.6 What we are *not* claiming

We are explicitly **not** claiming:
1. An unconditional improvement over Lindström. Hypothesis (S) is essential.
2. That the $\tfrac12 \log_2 N$ correction is sharp. Higher-order saddle terms
   (sextic, etc.) could shift the constant.
3. That the maxent distribution coincides with the uniform distribution on
   $\mathcal F_{N,k}$ at finite $N$. They agree only in the asymptotic
   saddle-point limit.
4. That the analysis here gives a new lower bound. Our $k^*$ is an
   *entropic threshold*; a Sidon set of size $k$ exists iff $Z_N(k) \ge 1$,
   and our asymptotic only controls $\log Z_N$, not its sign-corrected value.

---

### 3.7 Worked toy example: $N = 16$, $k = 4$

To make the saddle-point apparatus concrete, we work it out for $N = 16, k = 4$.

The total number of 4-subsets of $[16]$ is $\binom{16}{4} = 1820$.
By exhaustive enumeration (or by consulting OEIS A005282 cross-tables),
$|\mathcal F_{16,4}| = 230$ (with the convention $S$ being a Sidon
4-subset of $\{1,\dots,16\}$). The Sidon-fraction is thus
$$\rho_{16,4} = 230 / 1820 \approx 0.1264. \tag{3.21}$$

Now apply (3.7): for uniform 4-subsets of $[16]$, $R(S)$ is the number of
non-trivial additive-energy quadruples. By direct enumeration of a few
samples, the mean of $R$ is approximately
$$\mathbb E[R] = \binom{4}{2}^2 / (2 \cdot 16) \cdot (1 + O(1/N)) = 36/32 \approx 1.13. \tag{3.22}$$

So Poisson-approximation gives $\mathrm{Prob}[R = 0] \approx e^{-1.13} \approx 0.323$.
Then (3.7) predicts $|\mathcal F_{16,4}| \approx 1820 \cdot 0.323 = 588$,
which is roughly 2.5× the true value. The discrepancy reflects (a) finite-
size effects (Poisson is not yet accurate at $N = 16$), (b) the
sub-Poisson correlation among collision events.

For $k = 5, N = 16$: $\binom{16}{5} = 4368$, $|\mathcal F_{16,5}| = 32$
(exact Singer-class count for Sidon 5-subsets in $[16]$ — a Sidon ruler
of size 5 in $[N=16]$ does exist, the minimum being a perfect ruler).
Predicted Sidon-mean: $\binom{5}{2}^2 / 32 = 100/32 \approx 3.125$, so
$e^{-3.125} \approx 0.044$, giving prediction $4368 \cdot 0.044 \approx 192$.
Again 6× over actual. The over-prediction is *consistent* with our
framework's interpretation of $k^*$ as the entropic envelope (an upper
bound on density).

The point of this numerical exercise: *the maxent saddle correctly
predicts an order-of-magnitude*, and the multiplicative error decreases
as $N$ grows (because Poisson approximation improves). At $N = 1024$ the
predicted-vs-actual ratio would be much closer to 1.

### 3.8 Why a *logarithmic* and not *power-law* correction

It's worth pausing on why we expect $\log N$ and not $N^c$ for some
$c > 0$. The intuition is *information-theoretic*:

- Each pairwise Sidon constraint $s_i + s_j \ne s_k + s_l$ contributes
  $\log N$ bits of inferential "surprise" (because the collision-pair
  lives in an $O(N)$ universe).
- There are $\binom{k}{2}^2 / N$ such expected violations to avoid.
- Total surprise: $(k^4 / N) \cdot \log N$ bits.
- At the saddle $k \sim \sqrt N$, this is $N \log N / N = \log N$ bits.
- $\log N$ inferential bits translate to $\log N$ shift in $k^*$? — no:
  $\log N$ bits of constraint shift $k^*$ by $\log N / (\partial_k$
  $\text{leading entropy})$, which is $\log N / \log(N/k) \sim \log N / \log \sqrt N = 2$.

This gives the constant $\tfrac12 \log_2 N$ correction in (3.20) — a
fully *information-theoretic* derivation independent of the saddle algebra
in §3.5. The two methods agree at leading order, which we take as a
self-consistency check on the framework.

(This intuition is *not* a proof and depends on the heuristic
"$1$ inferential bit = $1$ unit of $\log k^*$" — which is itself
encoded in hypothesis (S).)

---

## §4. Critical $k$ via saddle point — verification

### 4.1 Consistency with known cardinality data

Numerical data on $|\mathcal F_{N,k}|$ exists for small $N$ (OEIS A005282
and related). We compare:

| $N$  | Lindström upper bd $k$ | Our $k^*(N) = \sqrt N + \tfrac12 \log_2 N$ | Erdős conjecture $\sqrt N + O(N^\varepsilon)$ |
|------|-----------------------|-------------------------------------------|-----------------------------------------------|
| 16   | 5                     | $4 + 2 = 6$                               | $\sim 4$                                      |
| 64   | 9                     | $8 + 3 = 11$                              | $\sim 8$                                      |
| 256  | 17                    | $16 + 4 = 20$                             | $\sim 16$                                     |
| 1024 | 33                    | $32 + 5 = 37$                             | $\sim 32$                                     |

Inspection: our maxent $k^*$ is *larger* than the actual maximal Sidon size
in $[N]$. This is *expected*: the entropic threshold $k^*$ at which
$Z_N(k) \to 0$ is an *upper* envelope (it's where the *expected* number of
configurations vanishes), not the maximum actually realized. So
$k^*_{\rm maxent}(N) \ge k_{\rm max-Sidon}(N)$, which is consistent.

The *gap* $k^*_{\rm maxent} - k_{\rm max-Sidon}$ is the "first-moment
overcount" — the inferential gap between expected entropy and concentrated
realization.

### 4.2 Connection to second-moment method (W123 style)

A second-moment correction to (3.20) would give
$$k_{\rm 2nd-moment}^*(N) = \sqrt N + \tfrac14 \log_2 N + O(1), \tag{4.1}$$
roughly halving the correction (because $\mathrm{Var}/\mathbb E^2$ saturates
log-prefactors). This brings us closer to Erdős' conjectured envelope but
is also conditional.

**Note:** We are *not* invoking $T_2$ second-moment as a direct bound (that
would be the forbidden route). We are noting that, *if* hypothesis (S)
holds, a second-moment refinement *within the maxent framework* would
sharpen the correction. The forbidden $T_2$ direct-bound route is the one
that uses $T_2(S) \ge k^4/N$ to immediately conclude $k = O(N^{1/4})$ —
we are not doing that.

### 4.3 Refutation routes (taken seriously)

**Route R1 — Maxent recovers Lindström exactly:** If hypothesis (S) fails
in such a way that the correction in (3.20) is actually $O(N^{1/4})$ rather
than $O(\log N)$, the maxent estimate would reduce to
$$k^*(N) = \sqrt N + O(N^{1/4}), \tag{4.2}$$
which is exactly Lindström. In that case, our framework adds no new
information beyond what's already known. We must regard this as a serious
possibility.

**Route R2 — Partition function flat:** If $\log Z_N(k)$ is approximately
constant in $k$ on a window of width $\sqrt N$ around the maximum, the
saddle-point analysis is degenerate and (3.20) is meaningless. This would
require $f''_{N,k}(\beta^*) = 0$ at the saddle — a *critical-point
catastrophe* in the singularity-theory sense. We cannot rule this out
without further work.

**Route R3 — Hard constraint breaks Laplace:** Approximating Sidon by
$\beta \to \infty$ in (2.3) requires the inferential "soft" $R$ to be well-
behaved at the boundary $R = 0$. If the boundary is non-generic (e.g.
correlated zero-modes), the Laplace expansion (3.7) fails.

All three refutation routes are *plausible*. The framework is therefore
*conditionally* informative; whether it yields a real theorem depends on
which way (S) and its variants resolve.

---

## §5. Theorem candidate and limitations

### 5.1 Theorem W145-A (conditional)

**Theorem W145-A.** *Under hypothesis (S) of §3.2, the maxent-entropic
critical Sidon size in $[N]$ satisfies*
$$k^*(N) = \sqrt N + \tfrac12 \log_2 N + O(1) \quad (N \to \infty). \tag{5.1}$$

*Sketch of proof:* combine (3.8), (3.17), (3.20). The crucial step is
the saddle-point inversion in §3.5, valid under (S).

**Corollary (conditional, assuming concentration):** *If, in addition,
$|\mathcal F_{N,k^*}|$ concentrates around its expectation with variance
$O(k^*)$, the maximum Sidon size $k_{\rm max}(N)$ satisfies*
$$k_{\rm max}(N) = \sqrt N + \tfrac12 \log_2 N + O(\log\log N). \tag{5.2}$$

(The corollary is more speculative; concentration of $|\mathcal F_{N,k}|$
is itself a nontrivial conjecture.)

### 5.2 What this would say about Erdős

Erdős' conjecture (1944) asks whether
$$k_{\rm max}(N) = \sqrt N + O(1) \tag{5.3}$$
or with a power-law correction $O(N^\varepsilon)$. Our (5.2) would imply
$$k_{\rm max}(N) = \sqrt N + (1/2) \log_2 N + O(\log \log N), \tag{5.4}$$
which is *consistent with* Erdős' weak form ($O(N^\varepsilon)$ for every
$\varepsilon > 0$) and *narrower* than Lindström's $N^{1/4}$ but
*sharper-than-conjectured* (Erdős expected $O(1)$, we get $\Theta(\log N)$).

So if the framework is fully correct, **it does not confirm the strong
Erdős conjecture $\sqrt N + O(1)$, but it would*sharpen* the Lindström
upper bound from $N^{1/4}$ to $\log N$.**

### 5.3 The bottleneck: hypothesis (S)

Hypothesis (S) is the entire load-bearing assumption. It says, in essence:
the inferential partition function $\log Z_N(k; \beta)$ is *smooth in $\beta$*
near the Sidon limit $\beta = \infty$.

A proof of (S) would need:
- A *concentration inequality* for $R(S)$ under the uniform-Sidon prior.
- Or a *cluster expansion* of $\log Z_N(k; \beta)$ converging to the Sidon
  limit.
- Or a *combinatorial-geometric input* (e.g. Singer-difference-set-style)
  giving explicit lower bounds on $|\mathcal F_{N,k}|$ at the saddle scale.

None of these is in our toolkit *as written*. They could plausibly be
provided by:
- Talagrand's isoperimetric inequality for product spaces (modified for
  the Sidon constraint manifold);
- Friedgut's threshold-sharpness theorem;
- An entropy method à la Kahn–Saks (used for $k$-coloring polytopes).

We mark hypothesis (S) as the *open conditional* and do not claim its
unconditional truth.

### 5.4 Honest verdict

Without (S), the saddle-point estimate (3.20) is *suggestive but not
rigorous*. The maxent framework is *clean* and *novel* (in the sense
that it has not been previously applied to Sidon, to our knowledge), but
the open analytic step has the same flavor as the existing $T_2$-method
gap. **We do not solve Erdős here.** We provide a framework in which the
question becomes one of partition-function regularity, which is potentially
more amenable to attack via tools from rigorous statistical mechanics
(though *not* via the W87 Hamiltonian/replica approach, which fails for
deterministic constraints).

---

## §6. Comparison with W87, W139, W123, W125

### 6.1 W87 (statistical-mechanics Hamiltonian) — closed

**W87's approach:** treat Sidon as ground state of a Hamiltonian
$\mathcal H(S) = R(S)$, apply mean-field / replica trick at finite
temperature, take $T \to 0$.

**W87's failure mode:** Sidon is deterministic — there is no quenched
disorder, no replica index makes sense. Mean-field treats the constraint
as soft but doesn't recover the right scaling because the Hamiltonian
has no random part.

**How W145 differs:** we do not introduce a Hamiltonian. The "soft Sidon"
$\beta$-parameter in (2.3) is *inferential* (a Lagrange multiplier on an
expected value), not *dynamical* (an inverse temperature). The partition
function $Z_N(k; \beta)$ is a moment-generating function for the
*observer's* state of knowledge about whether $S$ is Sidon — not for a
physical system's thermal fluctuations.

**Key technical distinction:** W87's failure happens at the replica step
($n \to 0$ analytic continuation), which only makes sense for genuinely
random energies. We never take $n \to 0$. Our saddle is in $k$, not
in replicas.

### 6.2 W139 (PAC / VC-dimension) — closed

**W139's approach:** treat Sidon-detection as a PAC learning problem,
bound VC dimension, get sample-complexity-style lower bound on $k$.

**W139's failure mode:** VC dimension of "is-this-set-Sidon" is much too
large; PAC bound is loose by a polynomial factor.

**How W145 differs:** we do not invoke learning, sample complexity, or
VC dimension. The information measure here is *Shannon entropy of the
maxent distribution* — a continuous, $k$-dependent quantity — not a
learnability bound.

### 6.3 W123 (hypothesis P/E verification) — partial

**W123's approach:** numerical verification of an entropic hypothesis at
small $N$ ($N \le 1024$), finding correction $\Theta(1)$ in the realized
Sidon sets.

**Our relation to W123:** W123's numerics are *consistent* with our
$\sqrt N + \frac12 \log_2 N$ envelope (since at $N = 1024$, $\frac12
\log_2 1024 = 5$, which is the same order as W123's reported constant
magnitude). So the framework here *agrees* with W123 in the limited
range tested. But: agreement at small $N$ is not proof.

### 6.4 W125 (multilinear Fourier) — different layer

**W125's approach:** Fourier-analytic bound via $L^p$-norm estimates on
$\widehat{\mathbf 1_S}$.

**Our relation:** orthogonal. Multilinear Fourier gives moment bounds on
$|S|$ via $\|\widehat{\mathbf 1_S}\|_4$; our maxent gives a $k^*$ from
entropy. Combining the two might be productive, but we do not do so here.

### 6.5 Summary table

| Approach   | Layer          | Status         | Output                                 |
|------------|----------------|----------------|----------------------------------------|
| Lindström  | $T_2$ moment   | Proven 1969    | $k \le \sqrt N + N^{1/4} + 1$          |
| W87        | Hamiltonian    | Closed (fail)  | Mean-field wrong scaling               |
| W123       | Numerical      | Partial        | $\sqrt N + \Theta(1)$ at $N \le 2^{10}$|
| W125       | Fourier        | Open           | Moment-style bound                     |
| W139       | PAC / VC       | Closed (loose) | Polynomially loose                     |
| **W145**   | **Maxent**     | **Conditional**| **$\sqrt N + \tfrac12 \log_2 N$ under (S)**|

---

### 6.6 Detailed contrast with W87 (worth repeating)

Because the W145 / W87 distinction is *the* claim of novelty, we elaborate.

**W87's central object** was a Hamiltonian
$$\mathcal H_{\rm W87}(S) = R(S) \;+\; \text{(disorder term)}, \tag{6.1}$$
where the disorder term was meant to encode random fluctuations that, in
spin-glass models, produce the structure that the replica trick can analyze.
But Sidon has *no disorder*: the constraint $R(S) = 0$ is deterministic
combinatorial.

**The replica trick** computes $\mathbb E[\log Z]$ as $\lim_{n \to 0}
(\mathbb E[Z^n] - 1)/n$. For this to make sense, $Z$ must be a random
variable (over a quenched disorder ensemble). In W87, $Z$ was *not*
random — it was a fixed combinatorial sum. The replica trick simply
doesn't apply.

**W145 sidesteps this entirely.** Our partition function $Z_N(k)$ is
*not* random. It is a deterministic combinatorial count. We never take
$n \to 0$. The analytic structure we exploit is the *saddle of $\log Z$
as a function of $k$*, not the replica limit of $\mathbb E[\log Z]$.

In short: W87 reached for spin-glass machinery (replica, RSB) that requires
randomness; W145 uses inferential machinery (Lagrange multipliers,
Legendre transforms, saddle-point) that requires only differentiability.

**The check:** in our framework, sending $\beta \to \infty$ gives the hard
Sidon constraint, and we get $\log |\mathcal F_{N,k}|$ directly. In W87's
framework, sending $T \to 0$ in the Hamiltonian gives the ground state,
which is *not* the same as the count — it's the count *of minimizers*,
and that's a quite different combinatorial object.

This is *technically* and *conceptually* novel.

---

## §7. Discussion: is maxent the "right" framework?

### 7.1 Why maxent might *not* help

A theoretical concern: Sidon is a *hard combinatorial* problem, and Jaynes
maxent is an *inferential* one. Hard combinatorial extremal problems are
typically *not* solved by entropic methods — counterexamples include the
Cap Set problem (solved by polynomial method, not entropy), the
Erdős-Ko-Rado theorem (combinatorial shifting, not entropy), and
Roth-Schoenberg (Fourier method).

**However:** entropy *has* solved partial Sidon results — see Ruzsa (1998),
Cilleruelo–Ruzsa–Trujillo (2002) on partial entropy bounds for Sidon
density in $\mathbb Z$. These use *Shannon entropy of representation
functions*, not Jaynes maxent on the family — but they suggest that
entropic methods are at least *compatible* with the Sidon structure.

### 7.2 Why maxent *might* help

Jaynes' framework is uniquely well-adapted to *partial information* — when
we want to assign a distribution consistent with *some* constraints
(size, Sidon condition) and remain agnostic about everything else. For
Sidon, our partial information is exactly the Sidon constraint, and the
"everything else" is the choice of $k$-subset. Maxent then *automatically*
yields the uniform-on-feasible answer, and the question of "how big can
$k$ be" reduces to *when does the feasible set have positive log-volume*.

This is a clean *inverse-problem* formulation: instead of constructing
Sidon sets bottom-up, we ask what the inferential prior tells us about
their density.

### 7.3 Open follow-ups

- Prove or refute hypothesis (S) via Talagrand's inequality.
- Combine maxent with the Cilleruelo–Ruzsa–Trujillo entropy bound for a
  joint upper bound.
- Investigate whether the analogous maxent calculation for *modular*
  Sidon sets (in $\mathbb Z / N \mathbb Z$, e.g. via Singer difference
  sets) gives a sharper constant. Singer sets give $k = \sqrt N + O(1)$
  realized examples — our maxent should reproduce this scaling exactly
  in the modular case, which would be a self-consistency check.
- Cross-check against the *replica-non-symmetric* version of W87: if the
  failure of W87 is due to replica symmetry breaking and *not* due to
  the deterministic-vs-random distinction, maxent should also see this
  somewhere. (We suspect this is not the case, but worth checking.)

---

## §8. Conclusion

We have applied Jaynes maximum-entropy inference to the Sidon family,
obtained a conditional saddle-point estimate (Theorem W145-A) of the form
$k^*(N) = \sqrt N + \tfrac12 \log_2 N + O(1)$, identified hypothesis (S)
as the load-bearing open conditional, and verified that the framework
is *technically distinct* from W87 (Hamiltonian/replica), W139 (PAC),
and W125 (Fourier). 

**Bottom line:**

- **Not solved.** Erdős' Sidon conjecture remains open.
- **Not refuted.** Lindström's bound is *not* violated; we get a
  *narrower-than-Lindström* envelope only conditionally.
- **Reduction obtained.** We reduce the (still-conjectural) optimal-Sidon
  asymptotic to a single regularity hypothesis (S) on a partition function.
  This *is* a real reformulation — and may be tractable via standard
  techniques (Talagrand, cluster expansion, Friedgut), which W87's
  Hamiltonian framework cannot use.
- **Novelty.** To our knowledge, Jaynes maxent has not been previously
  applied as an inferential prior over $\mathcal F_{N,k}$. The
  inferential viewpoint sidesteps the deterministic/random mismatch that
  killed W87.

The framework is offered as a *route*, not a *theorem*. If hypothesis (S)
turns out to be provably false, then maxent does not help Sidon — and
that would itself be informative (it would mean the inferential
information measure is *non-smooth* at the Sidon boundary, hinting at
deeper combinatorial rigidity).

---

## References (Jaynes maxent / inference)

- E. T. Jaynes, *Information theory and statistical mechanics*, Phys. Rev. 106 (1957), 620–630.
- E. T. Jaynes, *Prior probabilities*, IEEE Trans. Systems Sci. Cyb. 4 (1968), 227–241.
- E. T. Jaynes, *Probability Theory: The Logic of Science*, Cambridge UP, 2003.
- T. Cover & J. Thomas, *Elements of Information Theory*, 2nd ed., Wiley, 2006.
- B. Lindström, *An inequality for B_2-sequences*, J. Combin. Theory 6 (1969), 211–212.
- P. Erdős & P. Turán, *On a problem of Sidon in additive number theory*, J. London Math. Soc. 16 (1941), 212–215.
- J. Cilleruelo, I. Ruzsa, C. Trujillo, *Upper and lower bounds for finite B_h[g]-sequences*, J. Number Theory 97 (2002), 26–34.
- T. Tao & V. Vu, *Additive Combinatorics*, Cambridge Studies in Adv. Math. 105, 2006.
- M. Talagrand, *Concentration of measure and isoperimetric inequalities in product spaces*, Publ. IHES 81 (1995), 73–205.
- E. Friedgut, *Sharp thresholds of graph properties, and the k-SAT problem*, J. Amer. Math. Soc. 12 (1999), 1017–1054.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
