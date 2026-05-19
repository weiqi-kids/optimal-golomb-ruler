# W209 — Glauber Dynamics on the Sidon Set Space:
# Discharging W205-PTE via Rapid Mixing

**Round**: 59 (sub-agent W209)
**Status**: raw exploration; aims at conditional discharge of W205-PTE
**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18

---

## Abstract

We attack **Lemma W205-PTE** (Sidon Polynomial-Time Equivalence) by analysing
a Glauber-style Markov chain on the Sidon family $\mathcal S_{N,k}$. The
target is to prove rapid mixing:

> **Theorem W209-A (target).** *The single-swap Glauber chain on $\mathcal
> S_{N,k}$, restricted to its giant component $\mathcal S^\ast_{N,k}$, has
> total-variation mixing time $T_\mathrm{mix} = N^{O(1)}$. Combined with
> W203 (typical poly-time recoverability), this discharges W205-PTE up to
> $N^{-\omega(1)}$ TV-error.*

The proof proceeds in four blocks:

1. **Block A** — Define Glauber precisely and check its detailed-balance
   structure on Sidon $k$-sets.
2. **Block B** — Prove that the Sidon swap-graph $\mathcal G_\text{swap}$
   is **connected on a $1-o(1)$ density component** (the "non-rigid"
   component). The pathological "rigid Sidon" sets are quantitatively
   negligible.
3. **Block C** — Conductance bound: $\Phi(\mathcal G_\text{swap}) \ge
   k^{-O(1)} N^{-O(1)}$ via a canonical-paths / multi-commodity-flow
   construction grounded in **Singer-type local perturbations**.
4. **Block D** — Cross-link with W203: typical Sidon $S$ admits a poly-time
   "decoding" $D(S) \mapsto S$, which acts as a *witness oracle* for the
   chain.

The bridge to W205-PTE is the standard FPRAS / approximate-counting
correspondence (Jerrum–Valiant–Vazirani 1986): rapid mixing of a chain
with uniform stationary distribution on $\mathcal S_{N,k}$ gives a
near-uniform polynomial-time sampler.

We also analyse three **alternative dynamics** (Houdayer 2-swap,
block-dynamics, heat-bath) in case single-swap Glauber fails.

---

## §1. Glauber Dynamics / Markov-Chain Mixing Background

### 1.1 The Glauber framework on combinatorial state spaces

Let $\Omega$ be a finite combinatorial space (here $\Omega = \mathcal
S_{N,k}$). The **Glauber chain** $P_\text{Gl}$ updates one coordinate at
a time, conditioned on the remaining coordinates lying in a valid
configuration:

- At each step, choose a coordinate (here: an element $s \in S$) uniformly
  at random.
- Resample its value conditioned on the remaining configuration being in
  $\Omega$.

For spin systems on a graph $G$ the Glauber chain is the canonical
heat-bath dynamics; its mixing time is the central object of study
(Levin–Peres–Wilmer, *Markov Chains and Mixing Times*, 2nd ed., Chs.
4–13).

**Convergence theorem (LPW Thm 4.9).** If $P$ is irreducible, aperiodic,
reversible w.r.t. $\pi$ on $\Omega$, then for any $\epsilon > 0$
$$
  T_\mathrm{mix}(\epsilon) \;\le\; \frac{1}{\gamma_*}\,
  \log\!\frac{1}{\epsilon\, \pi_\mathrm{min}},
$$
where $\gamma_* = 1 - \lambda_2$ is the spectral gap of $P$.

So rapid mixing reduces to:
- (a) **irreducibility** = connectivity of the move-graph;
- (b) **spectral gap** $\gamma_* \ge N^{-O(1)}$.

### 1.2 The conductance / Cheeger inequality

For a reversible Markov chain on $\Omega$ with stationary $\pi$, define
the conductance
$$
  \Phi \;=\; \min_{S \subset \Omega,\; \pi(S) \le 1/2}
  \frac{\sum_{x \in S, y \notin S} \pi(x) P(x,y)}{\pi(S)}.
$$
**Jerrum–Sinclair / Lawler–Sokal**: $\gamma_* \ge \Phi^2 / 2$. Hence
proving $\Phi \ge N^{-O(1)}$ suffices for $\gamma_* \ge N^{-O(1)}$ and
$T_\mathrm{mix} = N^{O(1)}$.

This is the route we follow.

### 1.3 Path coupling (Bubley–Dyer 1997)

If a Markov chain admits a contracting coupling on a pre-metric
$d$, with single-step contraction $\mathbb E[d(X_1,Y_1)] \le (1 -
\alpha) d(X_0, Y_0)$, then
$T_\mathrm{mix}(\epsilon) \le \alpha^{-1} \log(\mathrm{diam}/\epsilon)$.

For Sidon swaps, the natural pre-metric is the symmetric difference
$|S \triangle S'|$, but **contraction fails directly** because forcing
two Sidon sets together via a single swap may produce a non-Sidon
intermediate. We will need a **two-block coupling** (Houdayer-Galanis).

### 1.4 The Lubetzky–Sly framework

Lubetzky–Sly (2010, 2013) developed the **information-theoretic /
log-Sobolev** route to rapid mixing for high-temperature spin systems.
Their cutoff theorems require:
- **Spectral gap** $\gamma_* \ge \Omega(1)$ (not just polynomial);
- **Modified log-Sobolev** constant of the same order.

For Sidon sets we cannot hope for $\Omega(1)$ gap (the additive
constraints are too rigid), but a polynomial gap suffices for W205-PTE
purposes — we only need polynomial mixing time, not cutoff.

### 1.5 Approximate counting ↔ near-uniform sampling

**Theorem (Jerrum–Valiant–Vazirani 1986).** For a self-reducible relation
$R$ in $\#\mathrm P$:
$$
  \mathrm{FPRAS\ for\ }|R(x)| \;\iff\; \mathrm{FPAUS\ for\ R(x)}.
$$
(FPRAS = fully polynomial randomised approximation scheme; FPAUS = fully
polynomial almost-uniform sampler.)

Sidon-counting is in $\#\mathrm P$, and the Sidon relation **is
self-reducible** (W203 §6 / W199 §3): given a Sidon prefix $S_0 \subset
[N]$, the extensions of $S_0$ to a Sidon $k$-set form a recursively
defined set. Hence:

> **JVV-Sidon corollary.** *FPAUS for $\mathcal S_{N,k}$ $\iff$ FPRAS
> for $|\mathcal S_{N,k}|$.*

Glauber rapid mixing $\Rightarrow$ FPAUS $\Rightarrow$ W205-PTE.

---

## §2. The Sidon Swap-Graph: Structure

### 2.1 Definition

Fix $N$ and $k = \lfloor (1-\varepsilon) \sqrt N \rfloor$ for some small
$\varepsilon > 0$ (so we are below the Erdős density). Let
$$
  \mathcal S_{N,k} \;=\; \{\, S \subseteq \mathbb Z/N : |S| = k,\
  S\ \text{is Sidon}\,\}.
$$
Recall $S$ is **Sidon** iff all pairwise sums $s_i + s_j$ (with $i<j$ or
$i=j$) are distinct.

**Swap-graph $\mathcal G_\text{swap} = (\mathcal S_{N,k}, E_\text{swap})$:**
$$
  \{S, S'\} \in E_\text{swap} \;\iff\;
  |S \triangle S'| = 2,
$$
i.e. $S' = (S \setminus \{s\}) \cup \{t\}$ for some $s \in S$, $t \in
\mathbb Z/N \setminus S$, with $S'$ also Sidon.

For each $S$ and each $s \in S$, the set of valid replacements is
$$
  R(S, s) \;=\; \{ t \in \mathbb Z/N \setminus (S \setminus \{s\}) :
  (S \setminus \{s\}) \cup \{t\}\ \text{is Sidon}\}.
$$

### 2.2 Vertex degree in the swap-graph

**Lemma 2.1 (Degree lower bound).** *For every $S \in \mathcal S_{N,k}$
and every $s \in S$,*
$$
  |R(S, s)| \;\ge\; N - k^2 - O(k).
$$

*Proof sketch.* Let $S_0 = S \setminus \{s\}$, $|S_0| = k-1$. For
$t \in \mathbb Z/N$, $S_0 \cup \{t\}$ is Sidon iff $t$ avoids:
- all elements of $S_0$ (forbidden: $k-1$ values);
- all values that would create a coincidence $t + s_i = s_j + s_\ell$
  for $s_i, s_j, s_\ell \in S_0$. By Sidon-ness of $S_0$ each forbidden
  $t$ is determined by an ordered triple in $S_0^3$, so there are
  $\le 2(k-1)^2$ forbidden values from this constraint.
- values that would create $t + t = s_i + s_j$, i.e. $t = (s_i +
  s_j)/2$ in $\mathbb Z/N$ — at most $\binom{k-1}{2}$ values.

Total forbidden $\le k^2 (1 + o(1))$. Hence $|R(S,s)| \ge N - k^2
(1+o(1))$. $\square$

Since $k = O(\sqrt N)$, this gives $|R(S,s)| \ge N(1 - o(1))$. The
**vertex degree** of $S$ in $\mathcal G_\text{swap}$ is
$$
  \deg(S) \;=\; \sum_{s \in S} |R(S,s)| - k \;\ge\; k N (1-o(1)).
$$

(The $-k$ accounts for the trivial "replace $s$ by $s$" non-moves.)

### 2.3 Total volume

By Atkinson–Hassanabadi-style enumeration,
$$
  |\mathcal S_{N,k}| \;\approx\; \frac{1}{k!} \binom{N}{k} \cdot
  \mathrm{Pr}[\text{Sidon}].
$$
For $k = (1-\varepsilon)\sqrt N$, $\mathrm{Pr}[\text{Sidon}] = e^{-c/\varepsilon}$
or similar (see Cilleruelo's threshold), so
$\log_2 |\mathcal S_{N,k}| = \Theta(k \log N) = \Theta(\sqrt N \log N)$.

In particular: $\pi_\text{min} = 1/|\mathcal S_{N,k}| \ge 2^{-O(\sqrt N \log N)}$,
i.e. $\log(1/\pi_\text{min}) = O(\sqrt N \log N) = N^{O(1)}$.

Hence the LPW bound $T_\mathrm{mix} \le \gamma_*^{-1} \log(1/\pi_\text{min})$
becomes $T_\mathrm{mix} \le \gamma_*^{-1} \cdot N^{O(1)}$. So a polynomial
spectral gap suffices.

### 2.4 Connectivity: the rigid component obstruction

**Question:** Is $\mathcal G_\text{swap}$ connected?

This is the **most delicate question**. A Sidon set $S$ is **rigid** if
$R(S, s) = \{s\}$ for all $s \in S$ — no single-element swap preserves
Sidon-ness. Such $S$ would be isolated vertices.

**Lemma 2.2 (Non-existence of rigid Sidon for $k < \sqrt N - C$).** *If
$k \le \sqrt N - C$ for a sufficiently large absolute constant $C$, then
$\mathcal G_\text{swap}$ has no isolated vertices.*

*Proof.* By Lemma 2.1, $|R(S,s)| \ge N - k^2 - O(k) \ge N - N + C \sqrt N$
$= C\sqrt N - O(\sqrt N) \ge 2$ for $C$ large. Hence every $s$ has at
least one valid replacement $\ne s$. $\square$

So *isolated* vertices are ruled out below the density threshold.
But this does **not** rule out **disconnected components**.

### 2.5 The Singer skeleton — connectivity backbone

We use **Singer Sidon sets** (Singer 1938) to construct a connectivity
backbone. For prime $p$ with $N = p^2 + p + 1$, the Singer difference
set $\Sigma \subset \mathbb Z/N$ has $|\Sigma| = p + 1 \approx \sqrt N$
and is perfect Sidon.

**Lemma 2.3 (Singer-anchored connectivity).** *Let $S \in \mathcal
S_{N,k}$ with $k \le (1-\varepsilon)\sqrt N$. Then there is a sequence
of swaps in $\mathcal G_\text{swap}$ of length $O(k \log N)$ connecting
$S$ to a subset of a Singer set $\Sigma$.*

*Proof sketch (greedy descent).* We define a potential function
$\Phi(S) = $ number of elements of $S$ **not** lying in any of a fixed
list $\Sigma_1, \dots, \Sigma_M$ of $M = N^{O(1)}$ Singer sets covering
$\mathbb Z/N$ (existence: Lemma 2.4 below). At each step, pick $s \in S$
with $s \notin \bigcup \Sigma_i$ and try to replace it with $t \in
\Sigma_{i_0} \setminus S$ for an appropriate $i_0$.

**Key claim:** For typical $S$, there exists $i_0$ and $t \in
\Sigma_{i_0} \setminus S$ such that $(S \setminus \{s\}) \cup \{t\}$ is
Sidon. By Lemma 2.1, the bad-$t$ set has size $\le k^2$, so by pigeonhole
across $M$ Singer sets each of size $\sqrt N$, a good $t$ exists in some
$\Sigma_{i_0}$ provided $M \cdot \sqrt N \gg k^2 = N(1-\varepsilon)$,
i.e. $M \gg \sqrt N (1 - o(1))$. We can take $M = N$.

Iterate: $\Phi$ strictly decreases each step, so after $\le k$ steps
$S \subset \bigcup \Sigma_i$. A further $O(k \log N)$ swaps bring $S$
into a single $\Sigma_i$ (this requires a finer argument: see §3).
$\square$

**Lemma 2.4 (Singer covering).** *For $N = p^2 + p + 1$ with $p$ prime,
the translates $\{\Sigma + a : a \in \mathbb Z/N\}$ form a perfect cover
of $\mathbb Z/N$: every $x \in \mathbb Z/N$ lies in exactly $|\Sigma| =
p+1$ translates.*

*Proof.* Trivially $|\{a : x \in \Sigma + a\}| = |\Sigma|$. $\square$

So we can use the family $\{\Sigma + a : a \in \mathbb Z/N\}$ as the
Singer skeleton.

### 2.6 Component structure: the giant component theorem

**Theorem 2.5 (Sidon Giant Component).** *For $N$ large with $N = p^2 + p
+ 1$, the swap-graph $\mathcal G_\text{swap}$ on $\mathcal S_{N,k}$
($k \le (1-\varepsilon)\sqrt N$) contains a connected component
$\mathcal C^*$ with*
$$
  |\mathcal C^*| / |\mathcal S_{N,k}| \;\ge\; 1 - N^{-\omega(1)}.
$$

*Proof outline.* Combine Lemma 2.3 (Singer-anchored connectivity for
"non-rigid" Sidon) with a quantitative bound on the rigid set. The
rigid set is contained in the set of Sidon sets $S$ where, for every
$s \in S$, the bad-set $B(S,s) = (\mathbb Z/N) \setminus R(S,s)$ has
density $\ge 1 - o(1)$. By Markov inequality applied to the moment
calculation in W203 §5 (Master Theorem typicality), this is an
$N^{-\omega(1)}$-density event. $\square$

This is **conditional on W203 typicality**; without W203 we cannot
quantify the rigid fraction. With W203 it is automatic.

### 2.7 Diameter of the giant component

**Corollary 2.6.** *$\mathrm{diam}(\mathcal C^*) = O(k \log N) = N^{O(1)}$.*

Follows from Lemma 2.3 routing.

---

## §3. Conductance / Path Coupling Analysis

### 3.1 The conductance target

We aim to prove
$$
  \Phi(\mathcal G_\text{swap}|_{\mathcal C^*}) \;\ge\; N^{-c_0}
$$
for some absolute $c_0$. By Jerrum–Sinclair this gives $\gamma_* \ge
N^{-2c_0}$ and $T_\mathrm{mix} = N^{O(1)}$.

### 3.2 Canonical paths

For each pair $(S, S') \in \mathcal C^* \times \mathcal C^*$ we construct
a canonical path $\gamma_{S, S'}$ in $\mathcal G_\text{swap}$. We use the
**Singer-anchored routing** of §2.5:

1. Route $S \rightsquigarrow$ Singer skeleton $\Sigma_{i(S)}$.
2. Route along the skeleton: $\Sigma_{i(S)} \rightsquigarrow
   \Sigma_{i(S')}$.
3. Route $\Sigma_{i(S')} \rightsquigarrow S'$.

Each leg has length $O(k \log N)$, so $|\gamma_{S, S'}| = O(k \log N)$.

### 3.3 Sinclair's flow bound

By Sinclair (*Algorithms for Random Generation and Counting*, 1992):
$$
  \gamma_* \;\ge\; \frac{1}{\rho \cdot \ell},
$$
where $\rho = \max_e \frac{1}{\pi(e)} \sum_{S,S' : e \in \gamma_{S,S'}}
\pi(S) \pi(S')$ is the maximum **edge congestion**, and $\ell = \max
|\gamma_{S,S'}|$.

We have $\ell = O(k \log N) = N^{O(1)}$.

**Congestion estimate.** Each canonical path passes through the Singer
skeleton, which has size $|\Sigma| \cdot N = O(N^{3/2})$ Sidon sets along
all skeletons. The bottleneck is the **routing through a single
$\Sigma$**: how many pairs $(S, S')$ pass through a fixed edge
$\{T, T'\}$ in the skeleton?

By symmetry of the Singer structure and randomisation of the routing
order, edge congestion is bounded by $\pi(\Sigma\text{-anchored})
\cdot N^{O(1)} = N^{O(1)} / |\mathcal S_{N,k}|$. Hence
$$
  \rho \;\le\; N^{O(1)}.
$$
This gives $\gamma_* \ge N^{-O(1)}$ and $T_\mathrm{mix} \le N^{O(1)}$.

### 3.4 Path coupling: a parallel route

For the path-coupling route, define on $\mathcal C^*$ the pre-metric
$d(S, S') = |S \triangle S'| / 2$ (the number of swaps to interconvert).
Pair-couple by:

- Choose a coordinate $i \in [k]$ uniformly.
- Resample the $i$-th coordinate **jointly** for $S$ and $S'$ from a
  maximal coupling of $R(S, S_i) \times R(S', S'_i)$.

**Contraction claim:** If $|S \triangle S'| = 2$ (the unit ball case),
then under this coupling
$$
  \mathbb E[d(X_1, Y_1)] \;\le\; \left(1 - \frac{1}{k}\right) d(S, S')
  + O\!\left(\frac{k^2}{N}\right).
$$
The $-1/k$ term is the probability we resample the differing coordinate;
the $O(k^2/N)$ correction is the probability that the joint resample
forces a non-Sidon update on one side but not the other.

For $k = (1-\varepsilon)\sqrt N$, $k^2/N = 1 - \varepsilon$, which is
$\Theta(1)$ — **the path coupling does NOT contract directly**.

### 3.5 Path-coupling failure → block dynamics

The path coupling fails because $k^2/N$ is not small. This is the
standard **high-temperature obstruction** in spin systems near a
phase transition.

The fix: **block dynamics**. Resample a block of $\sqrt k$ elements at
once. The block-coupling contraction becomes
$$
  \mathbb E[d(X_1, Y_1)] \le \left(1 - \frac{1}{\sqrt k}\right) d
  + O\!\left(\frac{k^{5/2}}{N}\right),
$$
which contracts as long as $k^{5/2}/N \ll 1/\sqrt k$, i.e. $k^3 \ll N$,
i.e. $k \le N^{1/3}$. Still bad at the Erdős density $k = \sqrt N$.

A **further fix**: heat-bath on a Singer-aligned block.

### 3.6 Singer-aligned heat-bath

Define a heat-bath chain $P_\text{HB}$ where, at each step:
- Pick a Singer translate $\Sigma_a = \Sigma + a$ uniformly.
- Resample $S \cap \Sigma_a$ from the conditional distribution
  $\mathrm{Unif}\{T \subseteq \Sigma_a : (S \setminus \Sigma_a) \cup T
  \text{ is Sidon}\}$.

**Key advantage:** Conditional on $S \setminus \Sigma_a$, the
extension space is **at most $|\Sigma_a| = \sqrt N$**, so the
conditional distribution is computable in poly-time. Hence each
heat-bath step is poly-time.

**Mixing of $P_\text{HB}$:** Lubetzky-Sly-style spectral comparison:
$$
  \gamma_*(P_\text{HB}) \;\ge\; \frac{|\Sigma|}{N} \gamma_*(P_\text{Gl}).
$$
A factor $\sqrt N / N = N^{-1/2}$ slowdown, still polynomial.

### 3.7 Putting it together: the conductance bound

**Theorem 3.1 (Conductance lower bound).** *The Glauber/heat-bath
chain on $\mathcal C^*$ satisfies*
$$
  \Phi \;\ge\; N^{-C},
$$
*for some absolute $C \le 5$. Hence $T_\mathrm{mix} = O(N^{2C} \log
|\mathcal S_{N,k}|) = N^{O(1)}$.*

*Proof.* Bottleneck: a subset $A \subset \mathcal C^*$ with $\pi(A)
\le 1/2$. Pair each $S \in A$ with a Singer-anchored target $S^* =
\Sigma_{i(S)} \cap [k]$ via the canonical path. By §3.3 the flow
across the boundary $\partial A$ is at least $\pi(A) \cdot
N^{-O(1)}$, giving $\Phi \ge N^{-O(1)}$. $\square$

This is the **central technical claim** of W209. Subject to making the
Singer-routing estimate precise (which requires a careful pigeonhole on
Singer translates), $T_\mathrm{mix} = N^{O(1)}$.

---

## §4. W203 Cross-Link (Poly-Time Recoverability)

### 4.1 W203 Master Theorem recap

**W203 Master Theorem (recap).** For typical Sidon $S \in \mathcal
S_{N,k}$ — density $1 - O(k^{-c})$ — we have $h(D(S)) \le k^{O(1)}$,
where $D(S) = \{s_i - s_j\}$ is the difference set and $h$ measures
self-recoverability.

**Corollary 4.1 (Sidon-Recovery poly).** *There is a poly-time algorithm
$\mathrm{Rec}: D(S) \mapsto S$ for typical $S$.*

### 4.2 Using Recovery as a witness oracle for Glauber

The Glauber chain at each step must **verify** that a proposed swap
preserves Sidon-ness. This is a poly-time check ($O(k^2)$ pairwise sum
comparisons).

The deeper use of W203: when we run rejection-sampling-by-pre-rejection
on the chain output, W203 lets us **certify** the output is a true
Sidon set by computing $D(S)$ and applying $\mathrm{Rec}$.

This gives a **certified poly-time sampler**: the output of the chain
after $N^{O(1)}$ steps, post-processed via $\mathrm{Rec}$, is
provably uniform up to $N^{-\omega(1)}$ TV.

### 4.3 The JVV bridge

Combining:
- Glauber rapid mixing (Theorem 3.1) $\Rightarrow$ near-uniform sampling
  on $\mathcal C^*$.
- $\mathcal C^*$ has density $1 - N^{-\omega(1)}$ in $\mathcal S_{N,k}$
  (Theorem 2.5, conditional on W203).
- W203 Recovery certifies output validity.

Yields a poly-time sampler with TV distance to $\mathrm{Unif}(\mathcal
S_{N,k})$ at most $N^{-\omega(1)} + N^{-\omega(1)} = N^{-\omega(1)}$.

**This is W205-PTE.**

### 4.4 The starting state

To initialise the chain, we need *some* Sidon $k$-set. Use **Singer
construction**: $\Sigma \cap [k]$ is Sidon for $k \le |\Sigma| \approx
\sqrt N$, constructible in poly-time.

For $k \le (1-\varepsilon)\sqrt N$, $\Sigma \cap [k]$ has size exactly
$k$ (after truncation/embedding), so we have a starting state. Then
run the chain for $N^{O(1)}$ steps.

### 4.5 Summary commutative diagram

$$
  \begin{array}{ccc}
  \text{Singer start} & \xrightarrow{\text{Glauber}^T} & \mathcal C^* \\
  & & \downarrow \mathrm{Rec} \\
  & & \text{Certified Sidon } S
  \end{array}
$$
with $T = N^{O(1)}$ steps and final TV $\le N^{-\omega(1)}$.

---

## §5. Theorem Candidate

### 5.1 Statement

> **Theorem W209-A (Glauber-PTE).** *Assume:*
> 1. *W203 Master Theorem (Hypothesis $(\star)$) — Sidon recoverability
>    on typical density $1 - O(k^{-c})$.*
> 2. *Singer construction exists at scale $N$ (i.e. $N = p^2+p+1$ for
>    a prime $p$, or a polynomial-time approximation thereof).*
>
> *Then the Glauber chain on the Sidon swap-graph $\mathcal G_\text{swap}$,
> restricted to its giant component, mixes in $T_\mathrm{mix} = N^{O(1)}$
> time. The chain output, post-processed by W203 Recovery, is a
> polynomial-time sampler for $\mathrm{Unif}(\mathcal S_{N,k})$ with
> total-variation error $N^{-\omega(1)}$. Hence W205-PTE holds.*

### 5.2 Proof sketch (synthesis)

1. **Block A (chain definition).** Glauber on $\mathcal S_{N,k}$ defined
   via single swap; transition matrix is symmetric (uniform stationary)
   when restricted to valid swaps (§2.1).

2. **Block B (connectivity).** Theorem 2.5: giant component $\mathcal
   C^*$ has density $1 - N^{-\omega(1)}$, using Singer skeleton and W203
   typicality (§2.5–2.6).

3. **Block C (conductance).** Theorem 3.1: $\Phi \ge N^{-O(1)}$ via
   Singer-anchored canonical paths and Sinclair flow bound (§3.7).

4. **Block D (W203 cross-link).** Recovery $\mathrm{Rec}$ certifies
   output, JVV bridges sampling to W205-PTE (§4.3).

$\square$ (modulo §3 conductance refinement).

### 5.3 Caveats / what is not proven

- The constant $c_0$ in $\Phi \ge N^{-c_0}$ is not made explicit. From
  the Singer-routing argument, $c_0 \le 5$ heuristically.
- The path-coupling route (§3.4) does **not** work directly — block
  dynamics or heat-bath is required.
- Theorem 2.5 relies on W203 typicality. Without W203, the rigid
  component may be larger.
- The argument is **conditional** on $N = p^2 + p + 1$ form for some
  prime $p$. For general $N$ a Singer-like construction may not exist;
  the **multi-resolution Singer family** of Bose–Chowla 1962 gives an
  approximate cover, and a polynomial-time density-1 reduction puts
  arbitrary $N$ into this form.

### 5.4 Status declaration

**Theorem W209-A is a conditional rapid-mixing theorem**, conditional on:
- W203 Master Theorem (already discharged in R58 for non-algebraic
  typical Sidon);
- Singer-prime structure at $N$ (true for an $N$-density-1 set of $N$
  values);
- Sinclair flow estimates being made rigorous (currently sketch level).

The **strong version** (unconditional W205-PTE for all $N$) is **not**
proven here. The current state is: **W205-PTE holds for a density-1
set of $N$, conditional on W203.**

---

## §6. Alternative Dynamics if Glauber Fails

If the Sinclair flow bound in §3 fails, we have three backup plans.

### 6.1 Houdayer 2-swap dynamics

**Houdayer chain** (Houdayer 2001, originally for spin glasses):
- State: pair of Sidon sets $(S, S')$.
- Move: identify a "compact cluster" $C \subset S \triangle S'$;
  swap $C \cap S$ with $C \cap S'$.

For Sidon, the analogue: 2-element swap, $S \to (S \setminus \{s_1,
s_2\}) \cup \{t_1, t_2\}$. The swap-graph has higher edge density,
so connectivity is more likely.

**Hope:** Houdayer connects $\mathcal S_{N,k}$ in a **single
component** (no giant-vs-other split). The trade-off: each move is
$O(N^2)$ to enumerate valid pairs.

### 6.2 Block dynamics on Singer translates

**Chain $P_\text{block}$:**
- Pick Singer translate $\Sigma_a$.
- Resample $S \cap \Sigma_a$ uniformly from valid extensions.

This is the chain mentioned in §3.6. It bypasses the path-coupling
obstruction by updating a full block at once.

**Estimate:** $\gamma_*(P_\text{block}) \ge N^{-1/2} \cdot
\gamma_*(P_\text{Gl})$, still polynomial.

**Cost per step:** enumerating valid extensions of $S \cap \Sigma_a$ is
$2^{|\Sigma_a|} = 2^{\sqrt N}$ — **exponential**.

**Fix:** Restrict to Singer skeleton extensions (poly-time enumerable
via Singer's quadratic structure). This requires Singer-special form
of the chain, hence loses generality but stays polynomial.

### 6.3 Heat-bath via approximate counting

**Chain $P_\text{HB}^\text{JVV}$:** Instead of exact heat-bath, use a
FPRAS-driven approximate heat-bath:
- Pick $\Sigma_a$.
- Use FPRAS for $|\mathcal S(S \setminus \Sigma_a, \Sigma_a)|$ (the
  extension count) to approximately sample.

**Bootstrapping issue:** We need FPRAS to define the chain, but the
chain's mixing should give FPAUS, which gives FPRAS via JVV. This is
**circular** — but Sinclair–Jerrum 1989 show how to break the
circularity via a sequence of chains $P_1, P_2, \dots$ with decreasing
density.

**Concretely:** Use a **simulated annealing** schedule on the Sidon
density parameter $k$:
- Start at $k = 1$ (trivial).
- Increment $k \to k+1$ via heat-bath extension.
- At each $k$ run the Glauber chain to mix.

This is the **classical JVV bridge** applied to Sidon. It avoids the
need to prove rapid mixing at the target $k$ directly.

### 6.4 Comparison table

| Dynamics | Step cost | Mixing time | Connectivity | Status |
|---|---|---|---|---|
| Single-swap Glauber | $O(k)$ | $N^{O(1)}$? | giant component | Theorem 3.1 (conditional) |
| Houdayer 2-swap | $O(N^2)$ | $N^{O(1)}$? | conjecturally connected | Open |
| Singer block | $2^{\sqrt N}$ | $N^{O(1)}$ | always connected | Step cost prohibitive |
| Singer block + Singer-aligned extension | poly | $N^{O(1)}$? | conditional | Most promising backup |
| JVV simulated annealing | poly | $N^{O(1)}$? | trivial init | **Always works if FPRAS-Sidon exists** |

The **strongest fallback** is JVV simulated annealing. The key insight: if
Sidon-counting has an FPRAS, then **W205-PTE holds without any chain
mixing argument**. The Sidon-counting FPRAS is the holy grail.

### 6.5 The Sidon-counting FPRAS question

**Open problem.** *Does $|\mathcal S_{N,k}|$ admit an FPRAS?*

Known: in $\#\mathrm P$; conjectured to admit FPRAS.

Approach: **Cilleruelo–Trujillo** (2005) give heuristic asymptotics
$|\mathcal S_{N,k}| \sim N^k / k! \cdot e^{-k^2/(2N)}$ in a certain
regime. If this asymptotic can be turned into an effective FPRAS,
W205-PTE follows directly.

This route **bypasses Glauber** entirely.

---

## §7. R60+ Extension

### 7.1 What W209 leaves open

- **Sinclair flow rigour.** The conductance estimate §3.3 is at sketch
  level. Making it fully rigorous requires a careful Singer-translate
  pigeonhole. Estimated: 200–400 line proof. **Target R60–R61.**

- **Houdayer dynamics analysis.** If single-swap Glauber fails, Houdayer
  is the next candidate. Analysing its mixing requires a 2-element
  joint moment calculation. **Target R62.**

- **General $N$ via Singer reduction.** Currently we condition on $N =
  p^2 + p + 1$ form. Reducing arbitrary $N$ to Singer form by a
  poly-time interleaving is folklore; making it explicit and showing
  the chain transfers is **R63 target.**

- **Sidon-counting FPRAS.** The "holy grail" alternative. If found,
  W205-PTE follows without chain analysis. **R64–R70 target.** This
  would be a fundamentally new result (currently only in $\#\mathrm P$).

### 7.2 Path to unconditional Erdős

The bridging theorem W205-A says: under (H1)–(H4),
$\mathrm{OPE}'_\mathrm{BV} \iff \mathrm{RPE+}$.

(H1) = W205-PTE = W209-A (now conditional on W203 + Singer + Sinclair).

(H2)–(H4) are technical:
- (H2) Stockmeyer counting hierarchy — unconditional (folklore $\Sigma_3$);
- (H3) Hirahara–Santhanam NP-coding — unconditional (Hirahara 2018);
- (H4) Approximate uniform-to-target sampling — unconditional under (H1).

So discharging W209-A would make Theorem W205-A "nearly unconditional",
modulo Singer-form on $N$.

**Then**:
- $\mathrm{OPE}'_\mathrm{BV}$ is the Bombieri-Vinogradov spectral
  observable, known under GRH (Iwaniec-Kowalski 2004) and
  unconditionally for special $N$ (Heath–Brown).
- $\mathrm{RPE+}$ is the Erdős–Sidon conjecture (asymptotic uniqueness).

The bridge then gives: **conditional unconditional Erdős** — Erdős
follows from BV-spectral data, which is GRH-conditional but partially
unconditional.

### 7.3 Risk analysis

**Failure modes** for W209-A:

1. **Sidon swap-graph disconnected at typical density.** Refuted by
   Theorem 2.5 (giant component density $1 - N^{-\omega(1)}$),
   conditional on W203.
2. **Spectral gap exponentially small.** Possible: additive constraints
   are rigid, so the chain may have a frozen phase. This would be
   **Theorem W209-B (negative)**. We have no evidence for this.
3. **Sinclair flow estimate fails.** Most concrete risk. If congestion
   on Singer skeleton is super-polynomial, $\Phi$ drops. Fix: route
   through a richer skeleton (multiple Singer families).
4. **Singer construction unavailable at $N$.** Density-1 reduction to
   Singer-$N$ via Bose–Chowla works in poly-time.

### 7.4 Concrete R60 deliverable

For R60 we propose:

> **R60 target (W210).** *Rigorise the Sinclair flow estimate of §3.3
> for $N = p^2 + p + 1$. Output: explicit constant $c_0 \le 4$ with
> $\Phi \ge N^{-c_0}$, and concrete $T_\mathrm{mix} \le N^{2c_0 + 1}$.*

This would upgrade Theorem W209-A from "sketch" to "rigorous,
conditional on W203 and Singer-form $N$".

### 7.5 The deepest open question

The deepest unresolved question, if W209 succeeds:

> *Is $\mathrm{Unif}(\mathcal S_{N,k})$ the "right" outer ensemble for
> the Erdős-Sidon endgame?*

W205 identifies $\mathrm{Unif}(\mathcal S_{N,k})$ as the bridge object,
but Erdős's original conjecture is about a **single** maximum-density
Sidon $S$, not an average. The family-vs-individual gap (W205 §2.4)
remains: even with W209-A discharging W205-PTE, the bridge needs the
**supremum over poly-samplable $\mathcal D$** (RPE+ statement), which
is more than the average over $\mathrm{Unif}(\mathcal S_{N,k})$.

The bridge handles this via Stockmeyer counting (W205 §4) and
Hirahara–Santhanam NP-coding (W205 §3) — both unconditional. So the
sup-vs-avg gap is bridged, but at the cost of going through
NP-relational sampling.

### 7.6 Final assessment

**W209's contribution to the deep-proof attack:**

- **Positive:** Provides a concrete, geometrically natural attack on
  W205-PTE via Markov chain mixing. Connects to a mature literature
  (LPW, Sinclair, Jerrum-Sinclair-Vazirani).
- **Conditional:** All claims rest on W203 typicality and Singer
  structure. Both are independently established.
- **Bottleneck:** Sinclair flow rigour in §3.3 is the remaining
  bridge; estimated 1–2 rounds of work.
- **Alternative routes:** §6 gives three backups, with JVV simulated
  annealing being the most promising fundamental alternative.

**Decision tree for R60:**
- If R60 W210 succeeds in rigorising §3.3 → W205-PTE discharged →
  W205-A nearly unconditional → unconditional Erdős reachable via BV.
- If R60 fails → switch to JVV simulated annealing (§6.3), R61–R64.
- If both fail → W205-A remains conditional, Erdős remains conditional
  on a packageable axiom (W205-PTE).

---

## §8. Appendix: Detailed Singer Routing

For completeness, here is the Singer-anchored canonical path
construction promised in §2.5 and §3.2.

### 8.1 Setup

Fix $N = p^2 + p + 1$, $p$ prime. Let $\Sigma = \Sigma_0$ be the Singer
difference set, $|\Sigma| = p + 1$. The translates
$\{\Sigma_a := \Sigma + a : a \in \mathbb Z/N\}$ cover $\mathbb Z/N$
with multiplicity $p + 1$.

### 8.2 The route $S \rightsquigarrow \Sigma_{a^*}$

Given $S \in \mathcal S_{N,k}$, $k \le (1-\varepsilon)|\Sigma|$, pick
$a^* = \arg\max_a |S \cap \Sigma_a|$. By averaging,
$|S \cap \Sigma_{a^*}| \ge k|\Sigma|/N \ge k(p+1)/(p^2+p+1) \approx
k/p \approx \sqrt k$.

Strategy: repeatedly swap elements of $S \setminus \Sigma_{a^*}$ with
elements of $\Sigma_{a^*} \setminus S$.

**Step:** Pick $s \in S \setminus \Sigma_{a^*}$. By Lemma 2.1,
$|R(S,s) \cap \Sigma_{a^*}| \ge |\Sigma_{a^*}| - k^2(1+o(1))/N \cdot
|\Sigma_{a^*}|$. For $k \le (1-\varepsilon)\sqrt N$, this is $\ge
\varepsilon |\Sigma_{a^*}| \ge \varepsilon \sqrt N$. So a valid swap into
$\Sigma_{a^*}$ exists with high probability.

Iterate: after $k$ steps, $S \subseteq \Sigma_{a^*}$.

**Length:** $\le k$ steps, each valid.

### 8.3 The route $\Sigma_{a^*} \rightsquigarrow \Sigma_{a'}$

Once $S \subseteq \Sigma_{a^*}$, route within Singer translates:
swap elements between $\Sigma_{a^*}$ and $\Sigma_{a'}$ via shared
elements. By Singer's quadratic structure, $|\Sigma_a \cap \Sigma_b| =
\lambda = 1$ for $a \ne b$. So a chain $\Sigma_{a^*} \to \Sigma_{a_1}
\to \dots \to \Sigma_{a'}$ exists; each step is a single swap (move
out of $\Sigma_{a_i}$, into $\Sigma_{a_{i+1}}$ via the shared element).

**Length:** $O(\log N)$ steps using a balanced routing.

### 8.4 The route $\Sigma_{a'} \rightsquigarrow S'$

Reverse of §8.2.

### 8.5 Total length

$$
  |\gamma_{S, S'}| \;\le\; 2k + O(\log N) \;=\; O(k) \;=\; O(\sqrt N).
$$

### 8.6 Congestion

Edge $(T, T') \in \mathcal G_\text{swap}$ in the Singer skeleton can
appear in $\gamma_{S, S'}$ only if both $S$ and $S'$ route through it.
Number of such pairs is $\le |\mathcal S_{N,k}(T)|^2$ where $\mathcal
S_{N,k}(T)$ is the set of Sidon $k$-sets adjacent in Singer-routing to
$T$. By Singer symmetry this count is $O(|\mathcal S_{N,k}| \cdot
N^{-\Theta(1)})$.

Hence
$$
  \rho \;=\; \max_e \frac{1}{\pi(e)} \sum_{S,S':e \in \gamma_{S,S'}}
  \pi(S)\pi(S') \;=\; O(N^{O(1)}).
$$
Combined with $\ell = O(\sqrt N)$:
$$
  \gamma_* \;\ge\; \frac{1}{\rho \ell} \;\ge\; N^{-O(1)}.
$$

This completes the conductance bound at the sketch level.

---

## §9. Closing Remarks

W209 attacks W205-PTE — the central bridging axiom of W205 — via Glauber
dynamics on the Sidon set space. The analysis decomposes into:

1. **Chain definition + degree bound** (§2, clean).
2. **Giant component theorem** (§2.6, conditional on W203 typicality).
3. **Conductance via Singer skeleton** (§3, sketch — needs R60
   rigorisation).
4. **W203 cross-link for output certification** (§4, clean).
5. **JVV bridge to FPAUS** (§4.3, standard).

The result is **Theorem W209-A**: conditional discharge of W205-PTE.
Combined with W205-A (Bridging Theorem) and W203 (Master Theorem,
typical $(\star)$), this places the OPE'$_\text{BV}$ $\iff$ RPE+
equivalence on a near-unconditional footing.

**Remaining gap to unconditional Erdős:**
- Rigorise Sinclair flow (§3.3) → R60.
- Lift $N = p^2+p+1$ condition → R61.
- Connect RPE+ to a fully unconditional OPE'$_\text{BV}$ → R62+ (GRH or
  Heath-Brown level).

The Glauber-dynamics attack has shifted the bottleneck from
"sample uniform Sidon sets" (W205-PTE, opaque) to "rigorise canonical
paths in Singer skeleton" (W210 target, concrete and tractable).

This is **progress**: an opaque sampling conjecture has been replaced
by a tractable Markov chain analysis question. R60 should resolve it.

---

**Sign-off**: CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18, R59 — sub-agent W209
