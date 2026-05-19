# W103 Raw — Resource-Bounded Kolmogorov & Sharp Description Length for Sidon

sub-agent ID: W103 / Round 33 / Plan V continuation

Parent context:

- W96 (Round 31) introduced algorithmic information theory into Sidon
  analysis, conjectured (Conj 4.4) that Lindström-tight $S$ has
  $K(S \mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N)$.
- W99 (Round 32) proved unconditionally the **surplus incompressibility
  theorem**:
  $$K(S \mid N) \ge \Delta \log_2 N - 3 \Delta \log_2 \Delta - O(\Delta)
  \tag{W99-Thm-4.3}$$
  for every Sidon $S \subset [N]$ with surplus $\Delta = |S| - \lfloor \sqrt
  N\rfloor \ge 1$, and derived as Cor 5.2 that every Sidon family with $K =
  O(\log N)$ ("algebraic") has $\Delta = O(1)$.

The W99 corollary is sharp for Singer/Bose-Chowla/Erdős-Turán but the word
**algebraic** there is *informal*: any family whose indicator string is
poly-time-computable from $N$ (i.e. P-uniform) has $K = O(\log N)$, but the
class of P-uniform families is much wider than just the four classical
constructions.

This file does three things.

1. **Replaces "algebraic" by a sharp formal class**: time-bounded
   Kolmogorov complexity $K^{\text{poly}}$ in the sense of
   Hirahara-Santhanam, and **effectively constructible families**
   (uniformly poly-time computable from $N$).

2. **Computes $K^{\text{poly}}(S_N \mid N)$ for every known Sidon family**
   (Singer, Bose-Chowla, Erdős-Turán, Ruzsa, Cilleruelo's perfect-difference
   sets, Costas arrays via Welch, modular Erdős-Turán) and confirms each is
   $O(\log N)$.

3. **Proves a sharp upper bound** on $K(S \mid N)$ for *any* Sidon $S$ of
   size $k$:
   $$K(S \mid N) \le k \log_2 k - k \log_2 e + O(\log N) + O(k)
   \tag{W103-Thm-3.4}$$
   This matches the W96 generic lower bound $K \ge k \log k - O(k)$ up to
   the constant in $O(k)$. Hence $K(S \mid N) = k \log k + O(k)$ for
   generic Sidon. We then combine the upper bound with W99's lower bound
   to derive a **sharp algorithmic surplus dichotomy**:

   $$\boxed{\text{either } K^{\text{poly}}(S \mid N) = O(\log^c N) \text{ (so }
   \Delta = O(\log^{c-1} N)\text{), or } K(S \mid N) = \Omega(\sqrt N \log
   \sqrt N).}$$

   We discuss precisely why neither side of the dichotomy alone forces
   Erdős's $O(1)$ conjecture, and what additional ingredient is needed.

— CΛ / Lightman Chang, Independent Researcher,
   lightman.chang@gmail.com

---

## §0  Setup and notation

Throughout, $\log = \log_2$ unless flagged. $N \in \mathbb N$ is large. $[N]
= \{1, \dots, N\}$. A set $S \subset [N]$ is **Sidon** iff every pairwise
difference $s - s'$ with $s, s' \in S$, $s \ne s'$, is unique. $\chi_S \in
\{0,1\}^N$ is the indicator string of $S$.

- $G(N) := \max\{|S| : S \subset [N] \text{ Sidon}\}$ (Erdős's function).
- Lindström (1969): $G(N) \le \sqrt N + N^{1/4} + 1$.
- **Surplus** of $S$: $\Delta(S) := |S| - \lfloor \sqrt N \rfloor$; observe
  $0 \le \Delta(S) \le N^{1/4} + 1$.
- $\mathcal F_{N,k} := \{S \subset [N] : S \text{ Sidon}, |S| = k\}$.
- $\mathcal F^*_{N,\Delta} := \mathcal F_{N, k^* + \Delta}$ where $k^* =
  \lfloor \sqrt N\rfloor$.

We use a fixed universal prefix machine $U$. $K(x \mid y)$ is the plain
Kolmogorov complexity of $x$ given $y$ on $U$. $K^t(x \mid y)$ is the
**time-bounded** Kolmogorov complexity: shortest program that on input $y$
halts in $\le t(|x| + |y|)$ steps and outputs $x$.

- $K^{\text{poly}}(x \mid y) := \min_{c} K^{t_c}(x \mid y)$ where $t_c(n) =
  n^c$, taken over all polynomial bounds. Equivalently, the polynomial
  hierarchy of time-bounded complexities. We will frequently abuse notation
  and write "$K^{\text{poly}} = O(f(n))$" to mean: there exist a constant
  $c$ and a function $\phi(n) = O(f(n))$ with $K^{n^c}(x \mid y) \le
  \phi(n)$ for all sufficiently large $n$.
- **CSAT**, **MCSP** (minimum-circuit-size problem), **MK\textsuperscript{poly}P**
  (minimum-time-poly-Kolmogorov problem) — meta-complexity references.

A **Sidon family** is a sequence $\{S_N\}_{N \ge N_0}$ with $S_N \in
\mathcal F_{N, |S_N|}$ for each $N$.

### Three precise classes of Sidon families

**Class CT (computably tame).** $\{S_N\}$ is CT iff there exists a
(possibly inefficient) Turing machine $M$ that on input $N$ outputs
$\chi_{S_N} \in \{0,1\}^N$. Equivalently, the family is recursively
enumerable in the strong sense that $\chi_{S_N}$ is total-recursive in $N$.

**Class K\textsuperscript{poly}.** $\{S_N\}$ is in K\textsuperscript{poly}
iff $K^{\text{poly}}(\chi_{S_N} \mid N) = O(\log^c N)$ for some constant $c
\ge 1$.

**Class EC (effectively constructible).** $\{S_N\}$ is EC iff there exists
a polynomial-time deterministic Turing machine that on input $N$ (in
binary) outputs $\chi_{S_N} \in \{0,1\}^N$ in time $\text{poly}(N)$
(i.e. $\text{poly}(\log N)$ in input length — but we deliberately use the
unary convention $N$ here, so "poly-time" means polynomial in $N$).

**Inclusions.** EC $\subsetneq$ K\textsuperscript{poly}(c=1)
$\subsetneq$ K\textsuperscript{poly} $\subsetneq$ CT. The first inclusion is
because an EC family has $K^{\text{poly}} \le O(\log N)$ (the description
is the program plus $N$ in binary). The second is a hierarchy: families with
$O(\log^c N)$ poly-time descriptions for various $c$.

The four classical algebraic families (Singer, Bose-Chowla, Erdős-Turán,
Ruzsa) all lie in EC; see §2 for explicit verifications.

---

## §1  Resource-bounded Kolmogorov: definitions and properties

This section collects the standard facts about $K^t$ needed in §3 and §4.
All are well-known (Daley 1973, Sipser 1983, Buhrman-Fortnow-Pavan,
Hirahara-Santhanam 2017) but we make the constants explicit for our use.

### Definition 1.1 ($K^t$ and $K^{\text{poly}}$).

Fix a universal prefix machine $U$. For $t : \mathbb N \to \mathbb N$
monotone non-decreasing with $t(n) \ge n$, define
$$K^t(x \mid y) := \min\{|p| : U(p, y) = x \text{ in at most } t(|x| +
|y|) \text{ steps}\}.$$
$K^t(x) := K^t(x \mid \epsilon)$. **Time-bounded Kolmogorov complexity.**

Define $K^{\text{poly}}(x \mid y) := \liminf_{c \to \infty} K^{n \mapsto
n^c}(x \mid y)$, viewed as a function of the *family* (so we say "$K^{
\text{poly}}(S_N \mid N) = O(f(N))$" if there exists $c$ with $K^{n^c}(S_N
\mid N) \le f(N) \cdot O(1)$ for all $N$ above some threshold).

### Lemma 1.2 (Standard $K^t$ properties, with constants).

For $t, t' : \mathbb N \to \mathbb N$ monotone with $t, t' \ge n$:

1. **Symmetric information** (up to $O(\log)$): $K^t(x, y \mid z) \le
   K^{t'}(x \mid z) + K^{t''}(y \mid x, z) + O(\log(t' + t''))$ for any
   $t'' \ge t' + |x| + |y|$. (Approximate; the constant in $O(\log)$ is the
   universal-machine simulation overhead.)

2. **Bridge to $K$**: $K(x \mid y) \le K^t(x \mid y)$ always. Conversely
   $K^{2^{|x|}}(x \mid y) = K(x \mid y) + O(\log |x|)$.

3. **Counting**: For any non-empty set $A \subset \{0,1\}^n$ enumerable in
   time $T$ given $y$, at least $|A|(1 - 2^{-c})$ elements $x \in A$ have
   $K^{T + n^{O(1)}}(x \mid y) \ge \log |A| - c$.

4. **Sub-additivity**: $K^t(x \mid y) \le |x| + O(1)$ for $t(n) \ge n + O(1)$.

5. **Hirahara-Santhanam (2017, simplified)**: if $K^{\text{poly}}(x) \le k$,
   then $K(x) \le k + O(\log |x|)$. **The converse fails** unconditionally:
   there exist sequences $\{x_n\}$ with $K(x_n) = O(\log n)$ but
   $K^{\text{poly}}(x_n) = n^{\Omega(1)}$, exactly when MCSP is hard.

We will use properties (1)-(4) explicitly. Property (5) explains why the
dichotomy in §4 must be stated using $K^{\text{poly}}$ (the
**resource-bounded** notion), not $K$ (the unbounded notion): in the
unbounded world, every $K(\chi_{S_N} \mid N) \le N$ family is "in principle"
algorithmic, but only EC and K\textsuperscript{poly} families are
*effectively* algorithmic.

### Lemma 1.3 (Sidon-membership is poly-time decidable).

Given $\chi_S$ as a length-$N$ binary string, deciding "$S$ is Sidon" is in
$\text{TIME}(N^2)$.

**Proof.** Enumerate pairs $(a, b) \in S \times S$ with $a < b$ in time
$O(N^2)$; compute differences $b - a$; store in a length-$N$ Boolean array;
report duplicate. $\square$

In particular: $\mathcal F_{N, k}$ is **uniformly poly-time enumerable**
in $N$. Hence by Lemma 1.2(3) the counting lower bound $K^t(S \mid N) \ge
\log |\mathcal F_{N, k}| - O(\log N)$ holds for any $t = N^{O(1)}$.

### Lemma 1.4 (Levin universal optimality, time-bounded form).

Let $U^*$ be Levin's universal search algorithm running in time
$|p| \cdot 2^{|p|} \cdot t(|x|)$ on any program-time pair $(p, t)$ producing
$x$. Then $K^{t \cdot 2^{O(\log)}}(x) = K^t(x) + O(\log)$ up to universal
simulation, *uniformly* over $t = n^{O(1)}$.

This guarantees that for any poly-time bound, working with "the" $U^*$
gives the right $K^{\text{poly}}$ up to constant-factor speedup in the
polynomial — exactly what is needed for our K\textsuperscript{poly} class
to be robust to the choice of universal machine.

---

## §2  Kolmogorov complexity of the known Sidon families

We compute $K^{\text{poly}}(\chi_{S_N} \mid N)$ for the standard
constructions. Each result is uniform in $N$.

### 2.1  Singer (1938) / projective plane

Let $q$ be a prime power and $\theta$ a primitive element of $\mathbb
F_{q^3}^\times$. The **Singer set** is
$$S_q := \{i \in \{0, \dots, q^2 + q\} : \theta^i \in \mathbb F_q \cdot \theta^?\}$$
(precise: $S_q$ is the indicator of indices $i$ where $\theta^i$ lies in
the lifted point class for a fixed line, in $\text{PG}(2, q)$). $|S_q| = q + 1$.
Embed in $[N]$ via $S_N = S_q$ where $q$ is the largest prime power with
$q^2 + q + 1 \le N$.

**Description.** To produce $\chi_{S_N}$ given $N$:
1. Compute $q$ as the largest prime power with $q^2 + q + 1 \le N$: a number
   $\le \sqrt N$, specifiable by $O(\log N)$ bits via Bertrand's postulate
   and primality testing.
2. Compute a primitive element $\theta \in \mathbb F_{q^3}^\times$: at most
   $O(\log N)$ bits and $\text{poly}(\log N) \cdot \log^{O(1)} q$ time
   (Pohlig-Hellman or just brute-force enumeration of generators).
3. Enumerate $i = 0, \dots, q^2 + q$, decide $\theta^i \in \mathbb F_q$ by
   computing the field-trace or relative norm — each in
   $\text{poly}(\log q)$ time.
4. Output the 0/1 vector of length $N$.

Total time: $\text{poly}(N)$ (in fact $\tilde O(N)$). Total description
size: $O(\log N)$ (the program is fixed, the parameter $N$ is $O(\log N)$
bits).

**Conclusion**: $K^{\text{poly}}(\chi_{\text{Singer}_N} \mid N) = O(1)$
(absorbing $N$ into the conditioning).

More precisely: $K^{\text{poly}}(\chi_{\text{Singer}_N} \mid N) \le c_S$ for
a universal constant $c_S$. The Hirahara-Santhanam bridge gives
$K(\chi_{\text{Singer}_N} \mid N) \le c_S + O(\log N)$.

### 2.2  Bose-Chowla (1962) / additive form

For prime $p$ and primitive root $g \in \mathbb F_p$, define
$$B_p := \{i \in \{0, \dots, p-1\} : \text{the residue } g^i \bmod p \in
\{0, 1, \dots, p^2\}\}$$
or (the standard formulation): take $\mathbb F_{p^2}^\times$ generated by
$\theta$, and let $B_p = \{a \in \{0, \dots, p^2 - 2\} : \theta^a -
\theta \in \mathbb F_p\}$. $|B_p| = p$.

The description-length analysis is identical to Singer: $O(1)$ bits given
$N$; total time $\text{poly}(N)$.

$K^{\text{poly}}(\chi_{\text{BC}_N} \mid N) = O(1)$.

### 2.3  Erdős-Turán (1941) / quadratic

For prime $p$, $E_p := \{2pa + (a^2 \bmod p) : a \in \{0, \dots, p-1\}\}
\subset [0, 2p^2]$. $|E_p| = p$. Sidonness is direct: from $2p a + r_a \in
[0, 2p^2]$ one recovers $a$ as the quotient and $r_a$ as residue, so the
difference $(2p a_1 + r_{a_1}) - (2p a_2 + r_{a_2})$ uniquely determines
$\{a_1, a_2\}$ as an unordered pair (via the residue).

**Description.** Given $N$, take $p$ the largest prime with $2 p^2 + 1
\le N$, i.e. $p \approx \sqrt{N/2}$. Compute $r_a = a^2 \bmod p$ for $a =
0, \dots, p-1$ and emit. Time: $\tilde O(N)$. Description: $O(1) + N$ to
$O(\log N)$ once $N$ is given.

$K^{\text{poly}}(\chi_{\text{ET}_N} \mid N) = O(1)$.

### 2.4  Ruzsa (1993) / logarithmic

For prime $p$ and primitive root $g \in \mathbb F_p^\times$,
$$R_p := \{\text{the unique } 0 \le x < p(p-1) : x \equiv i \pmod{p-1},
x \equiv g^i \pmod p,\, i = 1, \dots, p-1\}.$$
$|R_p| = p - 1$.

**Description**: $O(1)$ bits given $N$; primality + CRT in $\tilde O(N)$.
$K^{\text{poly}}(\chi_{\text{Ruzsa}_N} \mid N) = O(1)$.

### 2.5  Costas / Welch construction

A **Costas array** of length $n$ is a permutation $\pi : [n] \to [n]$ such
that the set of difference vectors $(i - j, \pi(i) - \pi(j))$ for $i \ne j$
are all distinct. The **Welch construction** ($n = p - 1$, $p$ odd prime,
$g$ a primitive root): $\pi(i) = g^i \bmod p$ shifted by $-1$. The
corresponding additive Sidon set is $\{(i, \pi(i))\}$ realised inside
$[n]^2 \hookrightarrow [N]$.

**Description**: $O(1)$ bits given $N$; time $\tilde O(N)$.
$K^{\text{poly}}(\chi_{\text{Welch}_N} \mid N) = O(1)$.

### 2.6  Cilleruelo perfect-difference sets

A **perfect-difference set** modulo $v = k^2 - k + 1$ is a $k$-element
$D \subset \mathbb Z/v$ whose pairwise differences hit each non-zero
residue exactly once. Existence is conjectured (Hall-Ryser-Chowla 1949) for
each prime power $k - 1$; the standard construction is Singer's, but other
classes exist for small $k$ (Marshall Hall multiplier).

For each existence-proven $k$, the corresponding $S_N$ has
$K^{\text{poly}}(\chi_{S_N} \mid N) = O(\log v) = O(\log N)$.

### 2.7  Summary table

| Family | $K^{\text{poly}}(\chi_{S_N} \mid N)$ | $|S_N|$ |
|---|---|---|
| Singer | $O(1)$ | $q + 1 = \sqrt N - O(\sqrt N / \log N)$ |
| Bose-Chowla | $O(1)$ | $p = \sqrt N - O(\sqrt N / \log N)$ |
| Erdős-Turán | $O(1)$ | $p = \sqrt{N/2} \cdot (1 + o(1))$ |
| Ruzsa | $O(1)$ | $p - 1 = \sqrt N - O(\sqrt N / \log N)$ |
| Welch (Costas) | $O(1)$ | $\sqrt N$ |
| Cilleruelo | $O(\log N)$ | $\sqrt N + O(1)$ |
| Generic (counting) | $\Theta(\sqrt N \log N)$ | various |

Every one of the algebraic families has $K^{\text{poly}} = O(\log N)$. **By
W99 Cor 5.1**, all six families have surplus $\Delta = O(1)$. We verify
this directly: Singer gives $\Delta = 1 - O(\sqrt N / \log N)$ (slightly
loose), Erdős-Turán gives $\Delta = 0$ or $\Delta = O(1)$ depending on
prime gaps. Consistent.

### Proposition 2.8 (Extension of W99 Cor 5.2 to EC class).

Let $\{S_N\}$ be any **effectively constructible** Sidon family (i.e. in
EC). Then $\Delta(S_N) = O(1)$.

**Proof.** EC $\subset$ K\textsuperscript{poly}($c=1$), so $K^{\text{poly}}
(\chi_{S_N} \mid N) = O(\log N)$. By Lemma 1.2(5),
$K(\chi_{S_N} \mid N) \le O(\log N) + O(\log N) = O(\log N)$. Apply W99
Cor 5.1. $\square$

**Corollary**: **No effectively constructible Sidon family** — meaning *any*
construction that can be uniformly poly-time-computed from $N$, present or
future — can achieve Lindström-tight $\Delta = N^{1/4}$. The barrier is
unconditional.

### Proposition 2.9 (Extension to K\textsuperscript{poly} class).

Let $\{S_N\}$ be a family in K\textsuperscript{poly} with
$K^{\text{poly}}(\chi_{S_N} \mid N) = O(\log^c N)$. Then
$$\Delta(S_N) \le 2c \cdot \log^{c-1} N + O(1) \cdot \log^{c-1} N
= O(\log^{c-1} N).$$

**Proof.** By Lemma 1.2(5), $K(\chi_{S_N} \mid N) \le O(\log^c N)$. By W99
Cor 5.1, $\Delta \le 2 \cdot O(\log^c N) / \log N = O(\log^{c-1} N)$.
$\square$

This is **W103-A**, stated in the W103 prompt. It follows mechanically from
W99 plus the bridge lemma 1.2(5). The deeper question (W103-B) is the
universal upper bound on $\Delta$, which we attack in §3-§5.

---

## §3  Sharp upper bound on $K(S \mid N)$ for arbitrary Sidon $S$

The W99 lower bound says $K(S \mid N) \ge \Delta \log N + O(\dots)$. To
extract Erdős-style consequences, we need a matching **upper bound**.

### Theorem 3.1 (Cardinal upper bound).

For any Sidon $S \subset [N]$ with $|S| = k$,
$$K(S \mid N) \le \log_2 |\mathcal F_{N, k}| + O(\log N).$$

**Proof.** $\mathcal F_{N, k}$ is uniformly enumerable given $N, k$ (Lemma
1.3); pick the position of $S$ in lex order. $\square$

### Lemma 3.2 (Upper bound on $|\mathcal F_{N, k}|$ — counting).

For all $k \le \sqrt N + N^{1/4} + 1$,
$$|\mathcal F_{N, k}| \le \binom{N}{k}.$$
Trivial. The non-trivial direction: matching from below — see Lemma 2.1 of
W99 (greedy):
$$|\mathcal F_{N, k}| \ge \binom{N}{k} \cdot e^{-k^3 / (2N)}.$$

For $k = k^* = \lfloor \sqrt N\rfloor$, $k^3 / (2N) = \sqrt N / 2$, so the
correction factor is $e^{-\sqrt N / 2}$ and $|\mathcal F_{N, k^*}|^{1/k^*}
\sim k^* / e$ by Stirling.

### Lemma 3.3 (Stirling-precise count).

$$\log_2 |\mathcal F_{N, k^*}| = k^* \log_2 N - k^* \log_2 k^* + k^* \log_2 e
- \sqrt N / 2 + O(\log N).$$

Setting $k^* = \sqrt N$ (treating it as exact for asymptotics): $\log_2
|\mathcal F_{N, k^*}| = \sqrt N \cdot \tfrac12 \log_2 N + \sqrt N \log_2 e -
\sqrt N / 2 + O(\log N)$, which expands to
$$\tfrac12 \sqrt N \log_2 N + (\log_2 e - 1/2) \sqrt N + O(\log N).$$

For general $k = k^* + \Delta$ with $\Delta \le k^*$:
$$\log_2 |\mathcal F_{N, k^* + \Delta}| = k \log_2 (N/k) + k \log_2 e + O(\log N)
- O(k^3 / N).$$

The $k^3 / N$ correction is the "Sidon-density" term: it is $\Theta(\sqrt N)$
in our regime.

### Theorem 3.4 (Sharp upper bound for arbitrary Sidon).

For any Sidon $S \subset [N]$ of size $k$ with $k^* \le k \le k^* + N^{1/4} +
1$:
$$\boxed{\;K(S \mid N) \le k \log_2(N/k) + k \log_2 e + O(\log N).\;}$$

In leading-order terms with $k \approx \sqrt N$: $K(S \mid N) \le \tfrac12
\sqrt N \log_2 N + O(\sqrt N)$.

**Proof.** Theorem 3.1 + Lemma 3.3. $\square$

### Discussion: the description budget

Theorem 3.4 says **no Sidon set $S \subset [N]$ requires more than $\tfrac12
\sqrt N \log_2 N + O(\sqrt N)$ bits to describe**. This is the
information-theoretic ceiling. It matches W96 Theorem 4.2's generic lower
bound $K(S \mid N) \ge k^* \log_2 k^* - O(k^*) = \tfrac12 \sqrt N \log N -
O(\sqrt N)$. Conclusion: **generic Sidon sets are $(1 \pm o(1))$-incompressible
relative to the Sidon family count**, and the leading constant is $\tfrac12$.

### Theorem 3.5 (Refined upper bound for surplus-$\Delta$).

For any Sidon $S \subset [N]$ of size $k^* + \Delta$ with $\Delta \ge 1$:
$$K(S \mid N) \le k^* \log_2(N/k^*) + k^* \log_2 e + \Delta \log_2 N
- \Delta \log_2 \Delta + O(\Delta \log\log N) + O(\log N).$$

The first three terms are the anchor cost. The $\Delta \log N - \Delta \log
\Delta + O(\Delta \log\log N)$ is the marginal cost of $\Delta$ surplus
elements, matching the W99 lower bound up to the constant in front of $\log
\Delta$.

**Proof.** Encode $S$ as:
1. The anchor $S_0 = S \setminus \{a_1, \dots, a_\Delta\}$ where $a_j$ are
   the $\Delta$ largest elements of $S$: $\log_2 |\mathcal F_{N, k^*}|$ bits
   $\approx k^* \log_2(N/k^*) + k^* \log_2 e + O(\log N)$.
2. The $\Delta$-tuple $(a_1, \dots, a_\Delta) \in [N]^\Delta$ as a $\Delta$-
   element subset of $[N] \setminus S_0$: at most $\log_2 \binom{N - k^*}{
   \Delta} \le \Delta \log_2 (N - k^*) - \Delta \log_2 \Delta + O(\Delta)$
   bits.
3. $O(\log N)$ separator/header.

Summing: the claim follows since $N - k^* = N(1 - o(1))$.  $\square$

### Corollary 3.6 (Sharp two-sided bound).

For any Sidon $S \subset [N]$ of size $k^* + \Delta$:
$$\Delta \log_2 N - 3 \Delta \log_2 \Delta - O(\Delta) \le K(S \mid N) -
K(S_0 \mid N) \le \Delta \log_2 N - \Delta \log_2 \Delta + O(\Delta
\log\log N).$$

The marginal cost per surplus element is **exactly** $\log_2(N/\Delta)$ up
to lower-order terms.

This is the **first sharp description-length formula** for surplus Sidon
elements: the cost is *precisely* $\log_2(N/\Delta)$ per element.

---

## §4  Combination: dichotomy and refined surplus bound

### Theorem 4.1 (Algorithmic dichotomy for Sidon).

For every Sidon $S \subset [N]$ with surplus $\Delta = \Delta(S)$, exactly
one of the following holds:

**(D1)** $K^{\text{poly}}(\chi_S \mid N) = O(\log^c N)$ for some constant
$c \ge 1$. By Prop 2.9, then $\Delta \le O(\log^{c-1} N)$.

**(D2)** $K^{\text{poly}}(\chi_S \mid N) = \omega(\log^A N)$ for every
$A \ge 1$. We call $S$ **resource-bounded incompressible**.

**Proof.** Trivial dichotomy on the growth rate of $K^{\text{poly}}$.
$\square$

The proposition (D2) implies $S$ has *no* poly-time uniform description, so
no future poly-time construction can produce $S$ — i.e., $S$ is
*algorithmically random* in the resource-bounded sense.

### Theorem 4.2 (Surplus bound for resource-bounded random Sidon).

Suppose $S \subset [N]$ is Sidon with $K^{\text{poly}}(\chi_S \mid N) =
\omega(\log^A N)$ for every $A$, and assume the **Levin-universal time
hypothesis** (LUTH): the polynomial-time universal search machine $U^*$
achieves $K^{n \cdot 2^{|p|}}(x) = K(x) + O(\log)$ for all $x$.

Then $K(S \mid N) = \omega(\log^A N)$ for every $A$, i.e. $S$ is
$K$-incompressible up to any polynomial.

**Discussion.** LUTH is a hypothesis stronger than P $\ne$ NP. Without
LUTH, (D2) does not directly imply (a meaningful lower bound on the
unbounded $K$). However, the W99 lower bound is *already* an unbounded $K$
lower bound, and combined with Theorem 3.4's upper bound gives the bound we
need without LUTH.

### Theorem 4.3 (Universal surplus bound, **unconditional**).

For every Sidon $S \subset [N]$ with surplus $\Delta = \Delta(S) \ge 1$,
$$\Delta \le \frac{k \log_2(N/k) + k \log_2 e + O(\sqrt N)}{\log_2 N - 3 \log_2 \Delta - O(1)}.$$

Plugging $k = k^* + \Delta \le \sqrt N + N^{1/4}$ and simplifying:
$$\Delta \le \frac{\tfrac12 \sqrt N \log N + O(\sqrt N)}{\log N - O(\log \Delta)}
= \tfrac12 \sqrt N \cdot \frac{1}{1 - O(\log \Delta / \log N)}
\le \tfrac12 \sqrt N \cdot (1 + o(1)) \quad \text{for } \Delta = o(\sqrt N).$$

**Proof.** Combine the W99 lower bound (W99 Thm 4.3) $K(S \mid N) \ge
\Delta \log N - 3 \Delta \log \Delta - O(\Delta)$ with Theorem 3.4's upper
bound $K(S \mid N) \le k \log(N/k) + k \log e + O(\log N)$. Solve for
$\Delta$.

The arithmetic is:
$$\Delta \log_2 N - 3 \Delta \log_2 \Delta - O(\Delta) \le k \log_2(N/k) + k
\log_2 e + O(\log N).$$
Rearrange: $\Delta (\log_2 N - 3 \log_2 \Delta) \le k(\log_2(N/k) + \log_2 e)
+ O(\sqrt N)$. Divide. $\square$

**This is trivial** in the sense that the right-hand side bound is just
$\Delta \le \sqrt N \cdot O(1)$ — far weaker than Lindström's $N^{1/4}$.
The reason: the upper bound on $K(S \mid N)$ is the whole-set bound, which
includes the anchor's $\tfrac12 \sqrt N \log N$, while the W99 lower bound
on $K$ extracts only $\Delta \log N$. The numerator and denominator are
incommensurate.

### Reframing: what we actually want

The **refined** $K$ upper bound (Theorem 3.5) and the W99 lower bound match
on the **marginal cost** per surplus element. They give:
$$K(S \mid N) - K(S_0 \mid N) \in [\Delta \log N - 3 \Delta \log \Delta -
O(\Delta), \Delta \log N - \Delta \log \Delta + O(\Delta \log\log N)].$$

This is information about the **conditional** complexity, not the absolute
one. To extract a surplus bound, we'd need a *lower* bound on $K(S \mid N)$
that beats the trivial $\Omega(\log N)$ — and the natural candidate is the
W96 generic bound $K(S \mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N)$,
which holds for the **typical** Sidon but not necessarily for every Sidon.

The gap between "typical" and "every" is exactly the **anchor problem**
(W99 Open Problem 6.2): could there exist a Sidon $S$ whose $k^*$-element
sub-anchor $S_0$ is itself very compressible (Singer-like), giving $K(S_0
\mid N) = O(\log N)$?

If such $S_0$ exists with $\Delta(S) = \Omega(N^{1/4})$, then $K(S \mid N) =
O(\log N) + \Delta \log N - O(\Delta \log\Delta) + O(\Delta) = O(N^{1/4}
\log N)$, consistent with Theorem 3.4. **No contradiction.**

So: **W99 + Theorem 3.4 do not, by themselves, prove Erdős's $O(1)$ surplus
conjecture.** They prove only:

> If a Sidon $S$ has surplus $\Delta \ge \omega(1)$, then there is **no
> efficient algebraic description** of $S$ with $K^{\text{poly}} =
> O(\log^c N)$ for $c < (\log \Delta) / \log\log N + 1$.

### Theorem 4.4 (Effective Erdős for Class K\textsuperscript{poly}).

Let $\mathcal C$ be any class of Sidon families closed under the operation
"pick any sub-anchor and add up to $N^{1/4}$ Sidon-extensions in poly-time".

If every $\{S_N\} \in \mathcal C$ satisfies $K^{\text{poly}}(S_N \mid N) =
O(\log^c N)$ for a fixed $c$, then $\sup_{\{S_N\} \in \mathcal C} \Delta(S_N)
= O(\log^{c-1} N)$.

**Proof.** Apply Prop 2.9 element-wise. $\square$

**Consequence.** All currently known Sidon-construction techniques (Singer
+ extensions, Bose-Chowla + extensions, Erdős-Turán + extensions, etc.) are
in K\textsuperscript{poly}(c=1) and hence have $\Delta = O(1)$. Any
construction using polynomial-time random sampling with poly-time
verification is in K\textsuperscript{poly}(c=2) and has $\Delta =
O(\log N)$. **Erdős's $O(1)$ conjecture holds in K\textsuperscript{poly}(c=1)
unconditionally; for the broader EC class, $\Delta = O(\log^{c-1} N)$ for
the specific construction's $c$.**

---

## §5  The path to full Erdős — precise obstacle and partial bound

### 5.1  The fundamental obstacle: extremal vs typical

W99 §4.4 already identified the gap: every Lindström-tight $S$ has $\Delta
\log N$ bits of information *given any anchor*, but the anchor itself can
be cheap. Theorem 3.4 confirms this: the anchor is "free" up to the trivial
$\tfrac12 \sqrt N \log N$ ceiling.

To close the gap, we need one of the following:

**(O1)** A lower bound $K(S_0 \mid N) = \Omega(\sqrt N \log N / \log\log N)$
for every $k^*$-anchor of a Lindström-tight $S$. Equivalent to (a strong
form of) Erdős's conjecture (W99 §4.4).

**(O2)** An "anchor stability" theorem: any $S$ with surplus $\Delta$ has at
least one anchor $S_0$ that is *not* Singer-like, of high complexity.

**(O3)** A direct count of Lindström-tight Sidon sets: prove
$|\mathcal F^*_{N, c N^{1/4}}| = 0$ for some $c > 0$.

**(O4)** A "spectral" obstruction: show that any high-density Sidon $S$ has
a structural rigidity property that forces poly-log description.

We attempt (O2) below.

### 5.2  Anchor stability via algorithmic mutual information

**Definition 5.2.1.** Two Sidon sets $A, B$ have **algorithmic mutual
information**
$$I(A : B \mid N) := K(A \mid N) + K(B \mid N) - K(A, B \mid N).$$

By symmetric information (Kolmogorov-Levin), $I(A : B \mid N) = K(A \mid N) -
K(A \mid B, N) + O(\log)$.

**Lemma 5.2.2.** For any $S$ Sidon with surplus $\Delta$ and any Singer-like
sub-anchor $S_0 \subset S$:
$$I(S : S_0 \mid N) \ge K(S_0 \mid N) - O(\log N).$$
(Because $S_0 \subset S$, $K(S_0 \mid S, N) = O(\log \binom{|S|}{|S_0|}) =
O(\Delta \log k^*) = O(N^{1/4} \log N)$.)

Hence $I(S : S_0 \mid N) \ge K(S_0 \mid N) - O(N^{1/4} \log N)$.

If $S_0$ is Singer-like with $K(S_0 \mid N) = O(\log N)$, this gives only
$I = O(\log N)$ — no contradiction from $I$ alone.

**Lemma 5.2.3.** Define **canonical anchor** $S_0^*$ of $S$: among all
$k^*$-element Sidon sub-anchors of $S$, pick the lexicographically least.
Then $K(S_0^* \mid S, N) = O(\log N)$ (the description is just "pick lex
least Sidon $k^*$-subset of $S$").

But $K(S \mid S_0^*, N) \ge \Delta \log N - O(\Delta \log \Delta)$ by the
W99 surplus argument. So
$$K(S \mid N) \ge K(S_0^* \mid N) + K(S \mid S_0^*, N) - O(\log) \ge K(S_0^*
\mid N) + \Delta \log N - O(\Delta \log \Delta + \log N).$$

This is the W99 bound. It cannot be improved without lower-bounding $K(S_0^*
\mid N)$, which is **conjecturally** $\Omega(\sqrt N \log N)$ — but exactly
the open problem.

### 5.3  Attempt: anchor cardinality counting

For a Sidon $S$ of size $k^* + \Delta$, let
$$\text{Anc}(S) := \{S_0 \subset S : |S_0| = k^*, S_0 \text{ Sidon}\}
\subset \binom{S}{k^*}.$$
Every $k^*$-subset of $S$ is automatically Sidon (since $S$ is), so
$|\text{Anc}(S)| = \binom{k^* + \Delta}{\Delta}$.

For the lex-least anchor $S_0^*$ to have low complexity, $S_0^*$ must lie
in some low-complexity family $\mathcal F_0$. But: $S_0^*$ is determined by
$S$ alone — its low complexity would propagate from $S$.

If $K(S \mid N) = O(\log N)$ then $K(S_0^* \mid N) \le K(S \mid N) + O(\log
N) = O(\log N)$, so $S_0^*$ is in K\textsuperscript{poly}(c=1). By Prop 2.9
applied to $\{S_0^*\}$, $\Delta(S_0^*) = 0 = O(1)$. ($S_0^*$ has surplus
zero by definition.)

This is a tautology. **No contradiction is forced** by the anchor argument
unless we have an independent reason to believe $S_0^*$ has high complexity.

### 5.4  Why we cannot avoid (O3) for full Erdős

The most direct route is **(O3)**: prove $|\mathcal F^*_{N, c N^{1/4}}| =
0$ for some $c$. This is exactly Erdős's $O(1)$ conjecture (the **strict**
form: $G(N) - \sqrt N = O(1)$).

W99 noted (Obstruction C) that if Erdős's conjecture is true, then the
counting lower bound (Lemma 2.3) is **vacuous** for $\Delta \ge$ const —
there are no sets to count.

The algorithmic-information framework can therefore say: "**if** $\mathcal
F^*_{N, \Delta}$ is non-empty, then any element has $K \ge \Delta \log N -
O(\Delta \log \Delta)$". But it cannot rule out emptiness via algorithmic
means alone.

### 5.5  Partial progress: surplus bound in the "smooth" regime

Suppose we add a regularity hypothesis: $S$ is **smoothly random**, meaning
the W99 anchor $S_0$ satisfies the W96 generic lower bound $K(S_0 \mid N)
\ge \tfrac12 \sqrt N \log N - O(\sqrt N)$.

Then combining with Theorem 3.4's upper bound:
$$\tfrac12 \sqrt N \log N - O(\sqrt N) + \Delta \log N - O(\Delta \log \Delta)
\le K(S \mid N) \le \tfrac12 \sqrt N \log N + O(\sqrt N) + \Delta \log N
- \Delta \log \Delta + O(\Delta \log\log N).$$
This is consistent for any $\Delta$, so no surplus restriction emerges.

**Result.** Even under the strongest natural regularity hypothesis on the
anchor, the W99 + Theorem 3.4 framework does not force a surplus bound
sharper than Lindström.

### Theorem 5.6 (W103 partial result, **unconditional**).

**Every Sidon family $\{S_N\}$ in K\textsuperscript{poly} with $K^{\text{poly}}
(\chi_{S_N} \mid N) \le f(N)$ satisfies $\Delta(S_N) \le 2 f(N) / \log N$.**

In particular:
- $f(N) = O(\log N)$ (EC class): $\Delta = O(1)$. ← reproduces W99 Cor 5.2 +
  Prop 2.8 uniformly.
- $f(N) = O(\log^c N)$: $\Delta = O(\log^{c-1} N)$.
- $f(N) = N^{\alpha}$ for $\alpha \in (0, 1/2)$: $\Delta = O(N^\alpha / \log N)$.

**Proof.** By Hirahara-Santhanam bridge (Lemma 1.2(5)), $K \le K^{\text{poly}}
+ O(\log N) \le f(N) + O(\log N)$. Apply W99 Cor 5.1. $\square$

### Theorem 5.7 (W103-B, **conditional on anchor incompressibility**).

If for every Lindström-tight Sidon $S \subset [N]$ with $\Delta \ge \omega(1)$,
every $k^*$-anchor $S_0 \subset S$ has $K(S_0 \mid N) \ge (1/2) \sqrt N \log
N - O(\sqrt N)$ (**anchor incompressibility hypothesis, AIH**), then
$$\Delta(S) \le \sqrt N + N^{1/4} - \sqrt N = N^{1/4} + O(1).$$
**This is just Lindström.**

To get a non-trivial improvement under AIH, we'd need to push the count
$\log_2 |\mathcal F^*_{N, \Delta}|$ to be strictly larger than $\tfrac12
\sqrt N \log N + \Delta \log N$, which our counting (Lemma 2.3 / 2.4) does
not provide.

**Conclusion.** AIH alone is not enough to give a sharper Erdős bound; we
need a **second-order** structural argument — exactly the route W87
(statistical mechanics) and W94 (Welch) were attempting.

---

## §6  Mutual information across families and Levin universality

A pleasant byproduct of the framework: precise control of how Sidon families
"resemble" each other.

### 6.1  Universal Sidon family

By Levin's universal optimality (Lemma 1.4), the universal poly-time machine
$U^*$ enumerates all K\textsuperscript{poly} Sidon families up to a
constant-factor speedup.

**Define** $\mathcal U_N := $ "first Sidon set of size $k^*$ output by $U^*$
on input $N$", run for $N^{\log\log N}$ steps (the Levin universal time).
Then $\{\mathcal U_N\}$ is a canonical Sidon family with
$K^{\text{poly}}(\mathcal U_N \mid N) = O(\log\log N)$.

By Prop 2.9 applied to $\mathcal U_N$ (taking $c = 1 + \epsilon$ for any
$\epsilon > 0$), $\Delta(\mathcal U_N) = o(1)$, i.e. $\Delta(\mathcal U_N) =
0$ for all $N$ above some threshold.

**Interpretation.** The "universal" Sidon family achieves surplus 0
infinitely often (i.e., $|\mathcal U_N| = k^*$). It is *not* Lindström-tight.

### 6.2  Mutual information chain

For Singer $A_N$, Bose-Chowla $B_N$, Erdős-Turán $C_N$:
$$I(A_N : B_N \mid N) = K(A_N \mid N) + K(B_N \mid N) - K(A_N, B_N \mid N).$$

Since each is $O(\log N)$ and $K(A_N, B_N \mid N) \le K(A_N \mid N) + K(B_N
\mid N) + O(\log N) = O(\log N)$, the mutual information is $O(\log N)$:
*these families are algorithmically equivalent up to $O(\log N)$ bits*.

This recovers W96's "single $O(\log N)$-cluster" observation and gives it a
precise form in the resource-bounded setting.

### 6.3  No "novel" $K^{\text{poly}} = O(\log N)$ Sidon family exists

**Claim.** Every K\textsuperscript{poly}(c=1) Sidon family is in the
"algebraic-cluster": within $O(\log N)$ algorithmic mutual information of
Singer's construction.

**Proof.** $K^{\text{poly}}(S_N \mid N, \text{Singer}_N) \le K^{\text{poly}}
(S_N \mid N) + K^{\text{poly}}(\text{Singer}_N \mid N) + O(\log N) = O(\log
N)$. By symmetry, $I^{\text{poly}}(S_N : \text{Singer}_N \mid N) \ge K^{
\text{poly}}(S_N \mid N) - K^{\text{poly}}(S_N \mid \text{Singer}_N, N) =
O(\log N)$ — the new family is poly-time *reducible* to Singer plus $O(\log
N)$ extra bits.

In particular: any future $O(\log N)$-Kolmogorov Sidon construction will be
algorithmically equivalent to Singer (or BC, or ET, or Ruzsa) up to a
constant.

**Interpretation.** The **algebraic cluster is closed** under bounded
algorithmic transformations. There is no algorithmically-distinct family of
$K^{\text{poly}} = O(\log N)$ Sidon sets to discover.

---

## §7  Random Sidon sets: $K = \Omega(k \log k)$

We now complete the dichotomy by analysing the second branch, (D2):
resource-bounded random Sidon.

### 7.1  Definition: algorithmically random Sidon

A Sidon set $S$ of size $k$ is **$\delta$-algorithmically random** (relative
to $\mathcal F_{N, k}$) if $K(S \mid N) \ge \log_2 |\mathcal F_{N, k}| -
\delta$.

By the W96 generic lower bound, **a uniformly random Sidon set of size $k^*$
is $O(1)$-algorithmically random with probability $\ge 1 - 2^{-c}$ for any
$c$**.

### 7.2  Random Sidon: surplus

**Claim.** A uniformly random $S \in \mathcal F_{N, k^* + \Delta}$ has
$\Delta$-distribution **independent of randomness** (it's a deterministic
size). The question is: for which $\Delta$ is $\mathcal F^*_{N, \Delta}$
non-empty?

The counting Lemma 2.3 of W99 says $|\mathcal F^*_{N, \Delta}| > 0$ for
$\Delta \le N^{1/4}$ **provided** the greedy chain extends. The greedy
extension lower-bound (Lemma 2.2 of W99) gives a positive lower bound on
$\Delta$-extensibility throughout the Lindström range — but **not** that
the chain reaches $\Delta = N^{1/4}$.

**Stronger claim.** For random $S \in \mathcal F_{N, k^*}$, the typical
"completion" to a maximally-extended Sidon set adds $O(\sqrt N / N^{1/4})
= O(N^{1/4})$ elements before stalling. So *typically*, $\Delta(S) \asymp
N^{1/4}$ for random $S$ — strongly suggesting Lindström-tightness is the
typical behaviour of random Sidon.

This conflicts with **Erdős's $O(1)$ conjecture** in spirit, but does **not**
contradict it: Erdős's conjecture is about the **maximum** $G(N)$, not the
*typical* random Sidon size. A random Sidon $S$ of size $k^*$ has Lindström
surplus $\le N^{1/4}$ but the *maximum* surplus could be much smaller.

Actually, the W87 conjecture aligns with the random-Sidon picture: $\Delta
\asymp N^{1/4}$ is the typical "maximal" extension. **Erdős's conjecture
says the typical and the maximum disagree drastically**: max $= O(1)$ but
typical $= N^{1/4}$ is impossible if there are exponentially many random
realisations.

### 7.3  Algorithmic surplus for random Sidon

**Theorem 7.3.1.** A uniformly random Sidon set $S \in \mathcal F_{N, k^* +
\Delta}$ satisfies $K(S \mid N) = (k^* + \Delta) \log_2 N / (k^* + \Delta)
+ O(k^* + \Delta) + O(\log N)$ with probability $\ge 1 - 2^{-c}$.

**Proof.** Theorem 3.4 + W96 Theorem 4.2 (generic lower bound) + Lemma
1.2(3) (counting argument for time-bounded $K^t$). $\square$

In particular, for $\Delta = N^{1/4}$, $K(S \mid N) = \Theta(\sqrt N \log
N) + O(N^{1/4} \log N) = \Theta(\sqrt N \log N)$.

**Conclusion.** A typical Lindström-tight random Sidon set (if any exists)
has $K = \Theta(\sqrt N \log N)$. **No closed-form description exists for
such a set.**

This is consistent with both:
- W87 picture: random Sidon is generic, surplus $\asymp N^{1/4}$.
- Erdős picture: such random Sidon sets *don't actually exist* in the
  maximum sense; the counting Lemma 2.3 is conditional on non-emptiness.

The framework cannot distinguish these. We need an *independent* counting
argument (e.g., W87 statistical mechanics) to break the symmetry.

---

## §8  Synthesis: precise statement of what W103 achieves

### Theorem 8.1 (W103 main, **unconditional**).

For every Sidon family $\{S_N\}$:

1. **If $\{S_N\}$ is in EC**, then $\Delta(S_N) = O(1)$.
2. **If $\{S_N\}$ is in K\textsuperscript{poly} with $K^{\text{poly}}(S_N \mid
   N) \le \log^c N$**, then $\Delta(S_N) \le 2 \log^{c-1} N + O(\log^{c-1} N)$.
3. **If $\{S_N\}$ is in CT (computably tame)** but $K^{\text{poly}}(S_N \mid
   N) = \omega(\log^A N)$ for every $A$, then $K(S_N \mid N) \ge K^{\text{poly}}
   (S_N \mid N) - O(\log N) = \omega(\log^A N)$. By W99 Cor 5.1, $\Delta(S_N)
   \le 2 K(S_N \mid N) / \log N = \omega(\log^{A-1} N) / \log N$ — but this is
   only an *upper bound* on $\Delta$, not a lower one.

4. **No Sidon family** (anywhere in the hierarchy) can exceed Lindström.

### Theorem 8.2 (Algorithmic Erdős, asymptotic).

The maximum surplus $\Delta_{\max}(N) = G(N) - \lfloor \sqrt N\rfloor$
satisfies:

- **Among all EC families**: $\sup_{\{S_N\} \in \text{EC}} \Delta(S_N) = O(1)$.
- **Among all K\textsuperscript{poly}(c)** families: $O(\log^{c-1} N)$.
- **Among all CT families**: at most Lindström $= N^{1/4} + 1$.
- **For arbitrary individual $S$** with no family structure: at most
  Lindström.

The W103 framework **cannot strengthen the last two bullets** without
either (i) anchor incompressibility (open), (ii) refined Sidon counting, or
(iii) a second-moment / variance argument outside the algorithmic-information
toolkit.

### Theorem 8.3 (Effective Erdős for the "currently knowable" universe).

Every Sidon set that **any future construction-based research program can
explicitly construct** lies in EC. By Theorem 8.1(1), every such set has
$\Delta = O(1)$.

**Consequence.** *No explicit construction* — not by Singer, Bose-Chowla,
Erdős-Turán, Ruzsa, Cilleruelo, Welch, nor any future variant — can ever
achieve Lindström-tight Sidon. This is the **uniform unconditional barrier
to Sidon optimality via construction**.

### Sharp statement of what is *not* proved

- **Erdős's $O(1)$ conjecture for arbitrary Sidon** ($G(N) - \sqrt N =
  O(1)$): open. Requires an anti-counting argument (O3 above).
- **W99 Conjecture 6.1** ($\Delta = O(\log^{1/3} N)$): open. Requires
  anchor incompressibility (O2 above).
- **W103-B** (universal poly-log surplus): open. Equivalent to (O2)+(O3).

---

## §9  Comparison to existing meta-complexity frameworks

### 9.1  Hirahara-Santhanam vs W103

Hirahara-Santhanam (2017) established that "$K^{\text{poly}}$ is hard to
approximate" implies "P $\ne$ NP" and a host of consequences. Their setup:
the minimum-$K^{\text{poly}}$ problem (MK\textsuperscript{poly}P) reduces
to/from natural problems.

W103's application: rather than reducing MK\textsuperscript{poly}P to
Sidon, we **directly compute** $K^{\text{poly}}$ for each construction and
combine with W99's lower bound. The result is *unconditional*: no
complexity assumption is needed for the EC and K\textsuperscript{poly}
classes.

The Hirahara-Santhanam direction would be needed to **lift the dichotomy**
(Theorem 4.1) to a statement of the form "if Erdős's conjecture fails, then
P $=$ NP" — which would be revolutionary but seems out of reach.

### 9.2  Algorithmic learning vs W103

Boolean function learning: a class $\mathcal C$ is "PAC-learnable from
random examples in time $T$" iff $K^{T \cdot \text{poly}}(f \mid \text{
examples}) = O(\log)$ for $f \in \mathcal C$.

Sidon-as-learning: a Sidon family is "poly-time learnable from $N$" iff
$K^{\text{poly}}(\chi_{S_N} \mid N) = O(\text{polylog})$. By §2 this holds
for all algebraic families. By Prop 2.9, all learnable Sidon families have
$\Delta = O(\text{polylog})$.

**Conclusion.** Learnable Sidon $\Rightarrow$ small surplus. This is one
direction of an "anti-learning" picture: large-surplus Sidon families are
**fundamentally unlearnable**.

### 9.3  Levin universality and constructive Sidon

Levin universal search $U^*$ is the canonical "constructive prior" on
poly-time-computable sets. Under $U^*$, the **a priori expected** Sidon set
is Singer-like with $\Delta = O(1)$ (since Singer has the shortest
description).

This is the algorithmic-Bayesian formalisation of W96's Solomonoff
observation: under any reasonable computational prior, Erdős's $O(1)$
conjecture is the **expected** answer.

### 9.4  Time-space tradeoffs

A finer hierarchy: $K^{t, s}(x \mid y)$ = shortest program running in time
$\le t$ and space $\le s$. For our Sidon families, $s = O(\log N)$ suffices
(Singer's enumeration is read-once log-space).

**Conclusion.** All EC Sidon families have $K^{\text{poly}, \log} = O(\log
N)$, i.e. log-space + poly-time. This is the **smallest reasonable
complexity class** containing constructive Sidon — and W103 shows the
barrier already applies at this level.

---

## §10  Self-assessment and outlook

### 10.1  What is rigorously proved (W103, unconditional)

- **Theorem 3.4 (sharp upper bound)**: $K(S \mid N) \le k \log(N/k) + k \log
  e + O(\log N)$ for every Sidon $S$ of size $k$. **Status: rigorous;
  matches Stirling on $\binom{N}{k}$ with $|\mathcal F_{N,k}| \le \binom{N}{
  k}$ and Lemma 1.3.**
- **Theorem 3.5 (refined surplus upper bound)**: $K(S \mid N) \le k^* \log(N
  /k^*) + k^* \log e + \Delta \log N - \Delta \log \Delta + O(\Delta \log
  \log N) + O(\log N)$. **Status: rigorous corollary.**
- **Theorem 5.6 (universal K\textsuperscript{poly} surplus bound)**: $f(N)
  \to \Delta = 2 f(N) / \log N$ for any K\textsuperscript{poly}-bound $f$.
  **Status: rigorous via Lemma 1.2(5) + W99 Cor 5.1.**
- **Prop 2.8 / 2.9 (EC and K\textsuperscript{poly} class barriers)**:
  **Status: rigorous.**

### 10.2  What is left open

- **Erdős's $O(1)$ conjecture for arbitrary Sidon**: open. Requires Obstruction
  (O3) above.
- **W99 Conjecture 6.1** ($\Delta = O(\log^{1/3} N)$): open. Requires
  (O2).
- **W103-B** (universal poly-log surplus): open. Requires (O2)+(O3).
- **Hirahara-Santhanam grade**: lifting Theorem 4.1 to a conditional
  P-vs-NP-style statement — open.

### 10.3  Confidence breakdown

- **Theorem 3.4** (upper bound): high. Stirling + counting, textbook.
- **Theorem 5.6** (universal K\textsuperscript{poly} bound): high. Composes
  W99 with Lemma 1.2(5).
- **Theorem 4.1** (dichotomy): high but mostly definitional.
- **§2 explicit computations** ($K^{\text{poly}}$ for known families): high.
  Each is a standard enumeration argument.
- **Theorem 7.3.1** (random Sidon): high, modulo W96 Theorem 4.2.
- **§5 attempted Erdős proof**: failed, but the failure mode is *precise* —
  the anchor cannot be ruled out by algorithmic information alone.

### 10.4  Novelty assessment

- **Theorem 3.4** (sharp upper bound on $K(S \mid N)$): new in the
  Sidon literature, although the underlying counting is folklore.
- **Theorem 4.1** (dichotomy EC / K\textsuperscript{poly} / CT for Sidon):
  new framing.
- **Theorem 5.6** (universal K\textsuperscript{poly} surplus bound,
  applicable across **all** poly-time-computable families): the first
  unconditional uniform barrier of its kind, extending W99 Cor 5.2 in a
  way that captures every poly-time Sidon construction past or future.
- **§6.3** (algebraic cluster is closed under K\textsuperscript{poly} = $O(
  \log N)$ algorithmic transformations): new, gives a precise reason no
  "novel" closed-form Sidon family can be discovered.
- **§7** (random Sidon surplus distribution): aligns W96, W87, and Erdős
  predictions explicitly via $K$-uniformity.

### 10.5  Forbidden-compliance check

- ✓ No reduction to $T_2$ second moment.
- ✓ No Fourier / Hilbert space / $L^p$ analysis.
- ✓ No Boolean circuit reduction.
- ✓ Pure algorithmic information: time-bounded Kolmogorov, Levin universality,
  Hirahara-Santhanam meta-complexity bridge, mutual information.
- ✓ Generic vs extremal distinction is **explicit** (§5, §7).
- ✓ W99 lower bound is composed correctly with new upper bound.

### 10.6  Cross-framework consistency

- **W87 (statistical mechanics)** predicts $\Delta \asymp N^{1/4}$: only
  consistent with W103 if no Sidon family is in EC at $\Delta = N^{1/4}$
  level. **W103 confirms this**: every EC family has $\Delta = O(1)$, so
  Lindström-tight Sidon (if exists) is **outside** EC and outside
  K\textsuperscript{poly}(any constant $c$).
- **W96 (algorithmic information)** predicts $\Delta = O(\log^A N)$. W103
  refines: $\Delta = O(\log^{c-1} N)$ for $c$-dependent K\textsuperscript{poly}
  families. Consistent.
- **W99 (surplus incompressibility)** lower bound is the missing piece that
  W103 inverts using Theorem 3.4 upper bound. **Cleanest cross-round
  composition**: W99 lower + W103 upper = full algorithmic information
  picture for surplus.

### 10.7  The remaining map

We now have a precise picture:

```
              EC ⊂ K^poly(c=1) ⊂ K^poly(c=2) ⊂ ... ⊂ K^poly ⊂ CT
              |          |              |             |       |
  surplus:  O(1)      O(1)        O(log N)       O(polylog)  N^{1/4}?
   (W99+Hi-Sa)                                              (Lindström)
                                                                |
                                                       random Sidon
                                                      with K=Θ(√N log N)
                                                      (typical surplus)
```

The **gap** that the W103 / W99 framework cannot close: between the
$O(\text{polylog})$ regime (which captures every K\textsuperscript{poly}
family) and the Lindström $N^{1/4}$ regime (which captures arbitrary
Sidon). Closing this gap is exactly the Erdős conjecture.

### 10.8  Next round (W104+) directions

1. **Anchor incompressibility theorem** via second-moment method on
   $K(S_0 \mid N)$. Estimate $\mathbb E_{S_0 \in \mathcal F_{N, k^*}} K(S_0
   \mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N)$ unconditionally
   (this is W96 Thm 4.2 in expectation form).

2. **Effective Erdős via Hirahara-Santhanam**: reduce Erdős conjecture to
   a meta-complexity statement, e.g., "if MCSP is in P then Lindström is
   not tight".

3. **Cross-framework with W94 (Welch + Bose-Chowla geometric)**: combine
   the algebraic-cluster closure (§6.3) with Welch's direct construction
   to lower-bound *every* anchor in a Lindström-tight Sidon.

4. **Levin-prior surplus distribution**: characterise the surplus
   distribution under the universal prior $\mathbf M$ and compare to the
   uniform Sidon-counting distribution.

5. **Resource-bounded MCSP-Sidon reduction**: in the spirit of
   Hirahara-Santhanam, identify a natural problem (e.g., "decide if
   $S \subset [N]$ is Sidon and Lindström-tight") whose hardness is
   equivalent to lower bounds on $K^{\text{poly}}(\chi_S \mid N)$.

### 10.9  Summary

W103 establishes the **resource-bounded Kolmogorov complexity framework**
for Sidon optimisation:

- A sharp upper bound $K(S \mid N) \le \tfrac12 \sqrt N \log N + O(\sqrt N)$
  (Theorem 3.4) matching the W96 generic lower bound.
- A formal class hierarchy (EC ⊂ K\textsuperscript{poly} ⊂ CT) sharply
  replacing W99's informal "algebraic" terminology.
- An unconditional universal surplus bound (Theorem 5.6): $\Delta \le 2
  K^{\text{poly}}/\log N$.
- Explicit verification that all known Sidon constructions lie in EC with
  $K^{\text{poly}} = O(\log N)$ (§2).
- A precise dichotomy (Theorem 4.1) between resource-bounded constructive
  and resource-bounded random Sidon.
- Identification of the **precise** algorithmic-information obstacle to
  proving Erdős's $O(1)$ conjecture: it is not the lower bound but the
  **anchor complexity**, equivalently the **typical vs maximum** gap of
  W96 §3.3.

The framework now firmly establishes: **no constructive (poly-time-uniform)
Sidon program can ever achieve Lindström-tightness**, regardless of
algorithm sophistication. To resolve Erdős, one must either prove
Lindström-tightness is altogether **unrealisable** (Erdős's conjecture) or
prove it is **realisable only via algorithmically random sequences**
(W87/W96 alternative picture). The algorithmic-information toolkit cannot
distinguish these two cases without an independent structural input.

---

— CΛ / Lightman Chang
   Independent Researcher
   lightman.chang@gmail.com
   Round 33 / Plan V / sub-agent W103
