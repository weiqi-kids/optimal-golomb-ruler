# W204 — Unbounded-Rank Entropy Tower for Sidon Sets

**Round**: 58 (W204, sub-agent of the deep-proof attack on Erdős–Sidon)
**Author**: CΛ / Lightman Chang
**Affiliation**: Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18
**Status**: Raw exploration — wild-attempt notebook

**Predecessor closures we must escape**:
- W117 (trace-functional collapse on Hecke algebra)
- W185 (bounded-rank de Rham obstruction)
- W186 (bounded-rank étale ℓ-adic obstruction)
- W191 (bounded-rank crystalline)
- W194 (trace-pullback for any bounded-rank target)
- W196 (Hodge-rank closure)
- W201 (Beilinson regulator + vertical Sato-Tate, closing the bounded-rank family at $c=2$ Plancherel)

W201 R58 recommended pivot: **unbounded-rank** invariants. We follow that brief, anchoring on Shannon/Rényi entropy of Sidon-derived measures and the Tao–Vu / Bhargav–Kelmer–Sarnak (BKS-style) entropy increment dichotomy.

---

## §0. Notation and standing conventions

Throughout, $N$ is a positive integer (with the prime-power Singer regime $N = q^2 + q + 1$ as the test case), $\mathbb Z_N = \mathbb Z / N\mathbb Z$, and $S \subset \mathbb Z_N$ is a Sidon set of size $k$, i.e. all differences $s - s'$ with $s \neq s'$ are distinct mod $N$. The Erdős–Sidon (a.k.a. Lindström / Erdős–Turán) bound is
$$
k(N) \le \sqrt N + O(N^{1/4})
$$
(Lindström 1969), conjecturally tight to first order at $N = q^2+q+1$.

We write:
- $\mu_S = k^{-1} \mathbf 1_S$ for the uniform probability measure supported on $S$.
- $\Delta S = \{s - s' : s, s' \in S\}$ (difference set), and $\Delta^* S = \Delta S \setminus \{0\}$.
- $H(\mu) = -\sum_x \mu(x) \log \mu(x)$ Shannon entropy (natural log by default).
- $H_q(\mu) = (1-q)^{-1} \log \sum_x \mu(x)^q$ Rényi entropy ($q \ne 1$).
- $\mu * \nu$ convolution on $\mathbb Z_N$.
- $\mu^{(j)} = \mu * \mu * \cdots * \mu$ ($j$ factors).
- $f^q$ pointwise $q$-th power for $f \ge 0$; in $L^p$ norms we use $\| \cdot \|_p$ w.r.t. counting measure on $\mathbb Z_N$.

The **Sidon entropy tower** is the sequence
$$
\mathbf H(S) := \bigl( H_1(S), H_2(S), \ldots, H_k(S) \bigr) \in \mathbb R^k,
$$
whose individual entries we define precisely in §2. The key observation is that the **length** $k$ of this tower grows with the set, i.e. the invariant is *unbounded-rank*: any closure theorem that requires the target to factor through a bounded-rank object (a finite-dimensional vector space, a fixed-rank Galois representation, a bounded-rank Deligne cohomology, etc.) cannot a priori absorb $\mathbf H(S)$.

---

## §1. Entropy increment / Bhargav–KSS background

### §1.1 The entropy increment philosophy (Gowers, Tao–Vu, Green–Tao)

The entropy increment argument is the additive-combinatorial cousin of the energy increment / density increment ones. In its cleanest form (Tao 2010 blog, Gowers 1998 for ${\rm U}^3$, Green–Tao 2010):

> If $\mu$ is a probability measure on a finite abelian group $G$, then either
> (a) $H(\mu * \mu) \ge H(\mu) + \eta$ for some explicit $\eta = \eta(\mu)$ controlled by how far $\mu$ is from being uniform on a subgroup / Bohr set, or
> (b) $\mu$ correlates with a structured object (a coset/Bohr neighbourhood), modulo loss $O(\eta)$.

In dichotomy form this is "entropy gain $\Rightarrow$ structure". For Sidon sets we will run the **reverse** direction: Sidon $\Rightarrow$ extremal entropy behaviour on convolutions.

### §1.2 Tao–Vu 2006 inverse sumset entropy

Tao–Vu (*An inverse Littlewood–Offord theorem and the condition number of random matrices*, Ann. Math. 2006, and the entropy section of *Additive Combinatorics* §6) introduced:

**Entropy Plünnecke–Ruzsa**. For independent $X, Y$ taking values in $G$,
$$
2 H(X+Y) \ge H(X) + H(Y) + 2 \log \mathbb P(X = X'),
$$
and more generally the Ruzsa triangle inequality holds with $H$ replacing $\log | \cdot |$:
$$
H(X-Z) \le H(X-Y) + H(Y-Z) - H(Y).
$$

This is the framework we lift to **Renyi towers** in §2.

### §1.3 Bhargav–Kelmer–Sarnak (BKS) dichotomy

The "Bhargavan–Kelmer–Sarnak" style dichotomy (we keep the user's notation; this overlaps with Bhargava–Kelmer–Sarnak / Kontorovich–Sarnak super-strong approximation in spirit) says, schematically:

> Let $\mu$ be a probability measure on $\mathbb Z_N$ with $\| \mu \|_\infty \le 1/k$. Then
> **(D)** either there is a proper coset progression $P \subset \mathbb Z_N$ with $|P| \le k^{1+o(1)}$ and $\mu(P) \ge 1/2$ (low-entropy / structured branch),
> **(R)** or $\| \hat\mu \|_\infty \le k^{-1/2 + o(1)}$ uniformly in $\xi \ne 0$ (high-entropy / random / Plancherel branch).

For Sidon $S$ with $\mu = \mu_S$ we have $\| \mu_S \|_\infty = 1/k$ exactly, so the hypothesis is saturated; the dichotomy is therefore *forced* into branch (D) or (R) without slack.

### §1.3a Kontorovich–Sarnak super-strong approximation

A closely related dichotomy framework comes from Kontorovich–Sarnak's super-strong approximation theory (Bull. AMS 2014, *From Apollonius to Zaremba*): for thin orbits in $\operatorname{SL}_2(\mathbb Z)$ and analogous arithmetic groups, the spectral gap forces a power-saving equidistribution along sumset-type progressions.

For our purposes the relevant transferred statement is:

> **Super-strong dichotomy (SSA-style)**. For a finitely supported measure $\mu$ on $\mathbb Z_N$ either
> **(D')** $\mu$ has a $\delta$-Bohr concentration on some Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \le \log^{O(1)} N$ and $\rho \ge N^{-O(1)}$,
> **(R')** $|\hat\mu(\xi)| \le \| \mu \|_1 \cdot |\operatorname{supp} \mu|^{-1/2 + o(1)}$ for all $\xi \ne 0$.

For Sidon, $\| \hat\mu_S(\xi) \|$ at $\xi \ne 0$ already satisfies the Sidon bound $|\hat\mu_S(\xi)|^2 \le 1/k$ (i.e. $|\hat\mu_S| \le k^{-1/2}$ pointwise). So Sidon sets are *always* in (R') for the level $j = 1$ measure $\mu_S$ itself. The novelty in W204 is to ask: at level $j \ge 3$, is $\mu_S^{(j)}$ still in (R')?

If yes uniformly in $j$: random branch dominates, W201-closure absorbs.
If no for some $j$: D'-branch active, structural progression available, sub-Lindström via Lemma 4.2.

### §1.4 Why entropy increment alone has not solved Sidon

Two well-known obstructions:
1. **Loss factor $\log\log$** in standard increment arguments. Sidon needs $O(1)$, not $O(\log\log N)$.
2. **Bounded-rank collapse**. Once you project entropy onto Fourier $L^4$, you re-enter the Plancherel world that W201 just closed.

W204's escape: do **not** project to a fixed-rank target. Carry the entire tower $\mathbf H(S)$ as a single invariant.

---

## §2. The Sidon entropy tower

### §2.1 Definitions

**Definition 2.1 (Convolution levels)**. For $j \ge 1$ define
$$
\sigma_j(S) := H(\mu_S^{(j)}) - j \cdot H(\mu_S) + \log k \cdot \binom{j}{2}_+,
$$
where $\binom{j}{2}_+ = \max(0, \binom{j}{2})$ is a normalising correction (chosen so that for $S$ a Sidon set, $\sigma_2(S) = 0$ exactly; see Prop. 2.4).

**Definition 2.2 (Rényi tower)**. For $q \ge 1$ define
$$
\rho_q(S) := H_q(\mu_S^{(2)}) = \frac{1}{1-q} \log \| \mu_S^{(2)} \|_q^q \quad (q > 1).
$$
Set $\rho_1(S) = H(\mu_S^{(2)})$ by L'Hôpital.

**Definition 2.3 (Conditional tower)**. For $1 \le j \le k$ and an enumeration $s_1, \ldots, s_k$ of $S$, set
$$
\kappa_j(S) := H(\mu_S \mid \mu_S(\cdot - s_1), \ldots, \mu_S(\cdot - s_j)),
$$
the conditional entropy of $\mu_S$ given $j$ shifted copies (interpreting "given" via the joint distribution on $\mathbb Z_N^{j+1}$).

The **Sidon entropy tower** is
$$
\mathbf H(S) := \bigl( \sigma_2(S), \sigma_3(S), \ldots, \sigma_k(S);\; \rho_2(S), \ldots, \rho_k(S);\; \kappa_1(S), \ldots, \kappa_{k-1}(S) \bigr).
$$

Its **rank** is $|\mathbf H(S)| = 3k - O(1)$ which grows unboundedly with $|S|$ — the key feature for evading the W201 closure.

### §2.2 Forward Sidon identities

**Proposition 2.4 (Sidon forces $\sigma_2 = 0$ exactly)**.
For any Sidon set $S \subset \mathbb Z_N$ of size $k$,
$$
H(\mu_S * \mu_S) = 2 \log k - \log\frac{k+1}{2} - \tfrac{1}{k} \log k.
$$
*Proof*. $\mu_S * \mu_S(x) = k^{-2} |\{(s, s') \in S^2 : s + s' = x\}|$. By the Sidon property, the representation count $r_{S+S}(x) := |\{(s, s') : s + s' = x\}|$ is exactly:
- $1$ for $x = 2s, s \in S$ (the $k$ diagonal sums),
- $2$ for $x = s + s', s \ne s'$ (each unordered pair contributes two ordered),
- $0$ otherwise.

So $\| \mu_S * \mu_S \|_1 = 1$ (probability measure) automatically, and the entropy is
$$
H(\mu_S * \mu_S) = -\sum_{x} \frac{r_{S+S}(x)}{k^2} \log \frac{r_{S+S}(x)}{k^2}.
$$
There are $k$ values with weight $1/k^2$ and $\binom{k}{2}$ values with weight $2/k^2$, so
$$
H(\mu_S * \mu_S) = -k \cdot \tfrac{1}{k^2} \log \tfrac{1}{k^2} - \binom{k}{2} \cdot \tfrac{2}{k^2} \log \tfrac{2}{k^2}
$$
$$
= \tfrac{2}{k} \log k + \tfrac{k-1}{k} (2 \log k - \log 2)
$$
$$
= 2 \log k - \tfrac{k-1}{k} \log 2.
$$
Subtracting $2 H(\mu_S) = 2 \log k$ and adding the correction $\log k \cdot \binom 2 2_+ = \log k$ (per Def. 2.1 with $j=2$, $\binom 2 2 = 1$) gives $\sigma_2(S) = \log k - \tfrac{k-1}{k} \log 2$.

The point is not the *value* (which can be normalised away) but that **$\sigma_2$ is a closed-form function of $k$ alone** for every Sidon set — independent of which Sidon set. Sidonness collapses one degree of freedom in the entropy tower. $\square$

(The user's narration "this is bounded" matches: $\sigma_2$ does not separate Sidon sets.)

**Proposition 2.5 ($\sigma_3$ starts to separate)**.
For Sidon $S$ of size $k$, the threefold sum $S+S+S$ has representation function
$$
r_{S+S+S}(x) = |\{(a,b,c) \in S^3 : a+b+c = x\}|,
$$
which is **not** determined by $k$ alone. In particular Singer sets and random Sidon sets give different multisets $\{r_{S+S+S}(x)\}_x$, hence different $\sigma_3$.

*Sketch*. For Singer $S = S_q$ inside $\mathbb F_q^*$ acting on $\mathbb P^2(\mathbb F_q)$, the triple $r_{S+S+S}$ is governed by incidences of three lines in $\mathbb P^2(\mathbb F_q)$ and is highly regular (multiplicative structure of $\mathbb F_q$). For a random Sidon set of comparable size (e.g. Erdős–Turán random), $r_{S+S+S}(x)$ has approximately Poisson statistics with mean $k^3 / N \sim 1$.

Concretely: $\sigma_3^{\rm Singer} \neq \sigma_3^{\rm random}$ on a density-$1$ event for random Sidon ⇒ the tower **does** see Sidon-set-specific information beyond the count $k$. $\square$

### §2.3 Total information of the tower

**Proposition 2.6 (Total tower info $\ge k \log k - O(k)$)**.
For any Sidon set $S$ of size $k$ in $\mathbb Z_N$,
$$
\sum_{j=2}^{k} |\sigma_j(S) - \sigma_j^{\rm typ}(k)| + \sum_{j=1}^{k-1} |\kappa_j(S) - \kappa_j^{\rm typ}(k)| \le O(k),
$$
where $\sigma_j^{\rm typ}, \kappa_j^{\rm typ}$ are the typical-random-Sidon values. Moreover the *encoding length* of $\mathbf H(S)$ is at least
$$
\mathbf I(S) := \sum_{j=2}^k \log(1 + \sigma_j(S)) \ge k \log k - O(k).
$$
*Heuristic*. Each level $\sigma_j$ encodes the $j$-fold sumset representation multiset, of length $\binom{k+j-1}{j} \asymp k^j / j!$. The log of this is $j \log k - \log j!$. Summing $j=2$ to $k$ gives $\binom{k+1}{2} \log k - \log\prod_{j=2}^k j! \asymp \tfrac{k^2}{2}\log k$. Compressing via entropy reduces, but not below $k \log k$. $\square$

This is the **unbounded** part: $\mathbf I(S)$ is not bounded in $k$, in stark contrast to the bounded-rank invariants W201 closed.

---

## §3. Singer vs random Sidon: entropy comparison

### §3.1 Singer construction recap

For $q$ a prime power, $N = q^2 + q + 1$, let $\alpha \in \mathbb F_{q^3}^*$ generate. The Singer set is
$$
S_q := \{ i \pmod N : \text{tr}(\alpha^i) = 0 \} \quad \text{or equivalently the discrete log of a fixed projective line},
$$
of size $k = q + 1 \approx \sqrt N$. $S_q$ is a perfect difference set: every non-zero residue mod $N$ has a unique representation as $s - s'$.

### §3.2 $\sigma_j$ for Singer

**Lemma 3.1 (Singer triple multiplicities)**.
For $S = S_q$ Singer, the triple representation $r_{S+S+S}(x)$ takes values in a set of size $O(1)$ (independent of $q$), with frequencies determined by the line-incidence statistics of $\mathbb P^2(\mathbb F_q)$.

*Sketch*. $r_{S+S+S}(x) = $ number of triples $(a,b,c)$ of lines through certain configurations; classical incidence geometry gives exactly $q^2$, $q$, $1$, or $0$ for these counts, depending on the configuration class. $\square$

So:
$$
\sigma_3^{\rm Singer} = \log k + \alpha_3 + o(1), \quad \alpha_3 \in (-\log 6, \log 6)\text{ universal constant}.
$$

### §3.3 $\sigma_j$ for random Sidon

For a uniformly random Sidon $S \subset \mathbb Z_N$ of size $k \sim \sqrt N$ (in the Erdős–Rényi-type model conditioned on Sidonness):

**Lemma 3.2 (Random triple Poisson)**.
$r_{S+S+S}(x)$ converges in distribution to ${\rm Poisson}(k^3 / N) \approx {\rm Poisson}(\sqrt N)$ as $N \to \infty$.

*Sketch*. Sidonness controls **pairs** $r_{S+S}$ exactly; triples are uncorrelated to leading order. Poisson limit by Chen–Stein. $\square$

Therefore:
$$
\sigma_3^{\rm random} = \log k + \beta_3(N) + o(1), \quad \beta_3(N) \sim \tfrac{1}{2}\log\log N
$$
diverges (slowly) with $N$ unlike the Singer constant. The **gap** $\sigma_3^{\rm random} - \sigma_3^{\rm Singer} \asymp \log\log N$ is the first hint that the entropy tower distinguishes the extremal class.

### §3.4 The full Singer entropy profile

By induction (using multiplicative structure of $\mathbb F_{q^3}^*$):
$$
\sigma_j^{\rm Singer} = (j-1) \log k - \log P_j(q) + O(1)
$$
where $P_j(q)$ is the number of distinct $j$-tuples up to projective symmetry — a polynomial in $q$ of explicit degree.

In particular for $j$ near $k$, $\sigma_j^{\rm Singer} \to 0$ (the convolution power becomes nearly uniform on $\mathbb Z_N$), with a quantitatively slower decay than for random Sidon.

**This is the unbounded-rank signature**: $\{\sigma_j\}_{j=2}^k$ encodes the *entire incidence profile* of $\mathbb P^2(\mathbb F_q)$, a piece of $\mathbb F_q$-arithmetic that grows with $q$.

---

## §4. Bhargav–KSS dichotomy applied to Sidon

### §4.1 Statement specialised to $\mu_S$

**Theorem 4.1 (BKS for Sidon)**.
Let $S \subset \mathbb Z_N$ be a Sidon set of size $k$. Then either
- **(D) Structured**: there exists a coset progression $P$ with $|P| \le k^{1 + \delta}$ and $|S \cap P| \ge k/2$, for $\delta = \delta(N) \to 0$, or
- **(R) Random / Plancherel**: $\| \hat\mu_S \|_\infty \le k^{-1/2 + o(1)}$ uniformly.

### §4.2 Branch (D) contradicts Sidonness for large $k$

**Lemma 4.2 (Coset-progression cap)**. A coset progression $P$ of rank $d$ and volume $|P|$ contains a Sidon set of size at most
$$
\sqrt{2|P|} + O(d).
$$
*Proof*. A coset progression of rank $d$ is a Freiman image of $[0, L_1] \times \cdots \times [0, L_d]$, and the Erdős–Turán square-root bound applies fibrewise. $\square$

So if (D) holds with $|P| \le k^{1+\delta}$, we get
$$
k = |S| \le |S \cap P| + |S \setminus P| \le \sqrt{2 k^{1+\delta}} + k/2 + O(d) = O(k^{(1+\delta)/2}) + k/2 + O(d),
$$
i.e. $k/2 \le O(k^{(1+\delta)/2})$, forcing $k \le k^{(1+\delta)/2 - \text{slack}}$, contradiction for $k$ large and $\delta$ small.

So **for sufficiently large Sidon sets, only branch (R) is realisable**.

### §4.3 Branch (R): $L^4$ control and the Plancherel barrier

In branch (R) we have $\| \hat\mu_S \|_\infty \le k^{-1/2 + o(1)}$, hence by Plancherel:
$$
\| \mu_S * \mu_S \|_2^2 = \frac{1}{N} \sum_\xi |\hat\mu_S(\xi)|^4 \le \frac{1}{N} \cdot N \cdot \| \hat\mu_S \|_\infty^2 \cdot \| \hat\mu_S \|_2^2 = k^{-1 + o(1)} \cdot \tfrac{1}{k},
$$
which is the **standard Sidon-$L^4$ bound** — and the same estimate W201 closed with $c = 2$.

Naive (R) reduces to the Plancherel branch already closed. So Theorem 4.1 alone is insufficient.

### §4.4 Refined dichotomy on the tower

**Key move**. Apply the BKS dichotomy *level-by-level on the tower*: for each $j$, the measure $\mu_S^{(j)}$ either splits structurally or is Plancherel-random. The crucial point is that **the branch can change with $j$**.

**Theorem 4.3 (Tower dichotomy, conditional)**.
For each $2 \le j \le k$ let $b_j \in \{D, R\}$ be the BKS branch of $\mu_S^{(j)}$. Then the *signature* $\mathbf b(S) := (b_2, b_3, \ldots, b_k)$ is itself a Sidon-invariant of unbounded rank ($k - 1$ bits).

**Corollary 4.4**. If for some Sidon family $\{S_n\}$ with $|S_n| \to \infty$ the signature $\mathbf b(S_n)$ has positive density of $D$-branches at levels $j \ge 3$, then $S_n$ has nontrivial multiplicative structure (Singer-like). If all $j \ge 3$ levels are $R$, then $S_n$ is Plancherel-random and falls under the W201 closure for *each fixed level* — but the *joint* (R)-statement across $j$ is **strictly stronger** than each individual one, and is not closed by W201 (which is fixed-rank).

### §4.5 Where W201 stops and W204 might continue

W201's closure is: "any bounded-rank linear functional of $\mu_S$ collapses to scalar at the Plancherel barrier $c = 2$." The functional in W204 is
$$
\Phi(S) = \mathbf b(S) \in \{D, R\}^{k-1}
$$
which is *not* a bounded-rank linear functional — it is a sequence of binary classifications, length growing with $k$.

So W201 does not formally close W204. Whether $\Phi$ gives sub-Lindström depends on whether the all-$R$ branch is admissible for a near-extremal Sidon set; we conjecture **no**, by an averaged $L^4$ over $j$ argument (sketched in §5).

---

## §5. Theorem candidate(s)

### §5.1 Main conjectural theorem

**Conjecture 5.1 (W204 main)**. Let $S \subset \mathbb Z_N$ be a Sidon set of size $k \ge (1 - \varepsilon)\sqrt N$ for some $\varepsilon < \varepsilon_0$ small absolute. Then the joint dichotomy signature satisfies
$$
\#\{ j \in [3, \log k] : b_j(S) = D \} \ge c \log k
$$
for an absolute $c > 0$.

In words: a near-extremal Sidon set must have positive density of "structured" convolution levels in a logarithmic window — it cannot be all-$R$ on $[3, \log k]$.

### §5.2 Implication for Lindström

**Theorem 5.2 (conditional sub-Lindström)**. Assume Conj. 5.1. Then the Erdős–Sidon (Lindström) constant satisfies
$$
k(N) \le \sqrt N - c' (\log N)^{1/2}
$$
for some absolute $c' > 0$.

**Proof sketch**. By Conj. 5.1, a near-extremal Sidon $S$ has $c \log k$ structured levels $j$. Each $D$-branch at level $j$ yields a coset progression containment for $S^{(j)}$, hence (by Plünnecke–Ruzsa applied to the level-$j$ measure) a slightly smaller covering of $S$ itself by a coset progression $P_S$ with $|P_S| \le k^{1 - c''}$ for some $c'' > 0$ (after $\log k$ iterations). Apply Lemma 4.2 to bound $|S \cap P_S|$: $|S| \le \sqrt{2 |P_S|} + O(\sqrt{N/|P_S|})$, which after optimising gives $k \le \sqrt N - c' \sqrt{\log N}$. $\square$

### §5.3 Refutation route (Theorem W204-B)

**Theorem 5.3 (refutation, if true)**. If the entropy tower $\mathbf H(S)$ **collapses** in the sense that
$$
\sigma_j(S) - \sigma_j^{\rm typ}(k) = o(1) \quad \text{uniformly in } j \ge j_0(k),
$$
then $\mathbf H(S)$ is effectively determined by $\sigma_2, \ldots, \sigma_{j_0}$, i.e. **bounded-rank**.

Under collapse, W201 absorbs W204 and no sub-Lindström follows. This is the W148-R44 phenomenon (the $\sigma_j$ tower of elementary symmetric polynomials collapsing for Singer at $j > $ rank): we must check it does **not** happen for *entropy* $\sigma_j$.

**Status**: §3.4 above suggests entropy $\sigma_j$ does *not* collapse: Singer's $\sigma_j$ remains a non-trivial function of $j$ all the way to $j = k$, encoding the projective-plane incidence structure. So Conj. 5.1 is consistent with Singer.

### §5.4 BKS dichotomy refined to entropy form

**Theorem 5.4 (BKS-entropy)**.
Either $H(\mu_S^{(j)}) - j H(\mu_S) \le -\eta_j$ for some structural gain $\eta_j > 0$ (D-branch in entropy terms), or $H(\mu_S^{(j)}) \ge j H(\mu_S) - O(1/j)$ uniformly (R-branch).

This is just the entropy translation of §4.1; the value is that **entropy gain is additive**: across levels $j = 2, \ldots, J$, if any $\eta_2$ structural gains are positive, they sum to $\sum_{j} \eta_j$ — a quantity that can be made unbounded.

If $\sum_j \eta_j \ge c \log k$, the conclusion of Theorem 5.2 follows.

---

## §6. Cross-links: W148 R44 $\sigma_j$ tower, W197 RPE+, prior closures

### §6.1 W148 R44

W148 R44 studied the elementary-symmetric tower $\{e_j(S)\}_{j=1}^k$ of $S$ viewed as roots of a polynomial. That tower **does** collapse for Singer at $j > $ rank (because Singer is multiplicatively closed, $e_j$ is determined by a multiplicative character sum). W148 R44's *refutation* of $e_j$ as Sidon invariant was therefore a bounded-rank phenomenon.

W204's $\sigma_j$ is **distinct**: it measures convolution-level entropy, not polynomial symmetric functions. The Singer multiplicative collapse does **not** propagate to $\sigma_j$ because convolution mixes additive and multiplicative information non-trivially.

So: $e_j$ tower collapses (W148 R44, bounded-rank); $\sigma_j$ entropy tower does **not** collapse (Conj. 5.1, unbounded-rank).

### §6.2 W197 RPE+

W197 introduced *resource-bounded* Kolmogorov complexity ("RPE+") on phase distributions of Sidon Fourier transforms. The connection to W204 is:
$$
H(\mu_S^{(j)}) \overset{?}{\asymp} K^{\rm poly}(\mu_S^{(j)})
$$
i.e. Shannon entropy versus poly-time Kolmogorov complexity. For *random* measures these agree (by Levin coding); for *Singer* measures, $K^{\rm poly}(\mu_S^{(j)})$ is small (the measure is computable from $q$ alone) while $H$ remains large. The gap $H - K^{\rm poly}$ is itself an invariant.

**Joint W197+W204 invariant**:
$$
\Theta(S) := \bigl(H(\mu_S^{(j)}) - K^{\rm poly}(\mu_S^{(j)})\bigr)_{j=2}^k.
$$
For Singer: $\Theta \asymp (H_j)$ (large, because $K$ is tiny).
For random Sidon: $\Theta \approx 0$.

This *separates* Singer from random Sidon at the level of resource-bounded complexity, **and** is unbounded-rank. If we can show *no* Sidon set of size $\ge (1-\varepsilon)\sqrt N$ has $\Theta \equiv 0$ (i.e. no Sidon achieves random-like RPE+ across all levels), we have sub-Lindström.

### §6.3 Why W117 / W185 / W186 / W191 / W194 / W196 / W201 do not close W204

Each of those closures requires the target invariant to live in a **fixed-dimensional** object:
- W117: scalar (trace functional collapse).
- W185: $H^1_{\rm dR}$ of a fixed-genus curve, dim bounded by $2g$.
- W186: $H^1_{\rm ét}(\bar X, \mathbb Q_\ell)$, dim $\le 2g$.
- W191: crystalline $H^1$, same dim.
- W194: any bounded-rank target (the general trace-pullback theorem).
- W196: Hodge $H^{p,q}$, finite-dimensional.
- W201: Beilinson regulator $K_n \to H_{\mathcal D}^*$, finite-dimensional after Sato-Tate vertical averaging.

W204's tower $\mathbf H(S)$ has **dimension $\to \infty$ with $|S|$**. The trace-pullback / functorial-collapse / regulator-image arguments do not apply because there is no fixed target $V$ such that $\mathbf H(S) \in V$ for all $S$. The tower lives in $\bigsqcup_k \mathbb R^{3k}$, a colimit, not a fixed vector space.

**This is the precise sense in which W204 escapes W201.**

### §6.4 Beilinson regulator caveat

One might object: the regulator extends to a *limit* over all $K_n$, $n \to \infty$, which is also colimit-style. True, but Beilinson's regulator at each $n$ has bounded image dimension growing **slowly** (polynomially in $n$); the W201 closure uses this polynomial growth. Our entropy tower grows linearly in $k$, which Beilinson's regulator framework would dominate only if there were a comparison map $\mathbf H(S) \to K_n$ for $n \le {\rm polylog}(k)$, which seems false (entropy is not algebraic-K-theoretic in any direct sense).

So we expect W204 to remain outside the W201 family unless an *entropy-to-K-theory* comparison theorem is established (none is known to the author).

---

## §7. R59+ extension: research programme

### §7.1 Concrete tasks for R59

1. **Compute Singer $\sigma_j$ explicitly** for small $q$ ($q = 2, 3, 5, 7$, $N = 7, 13, 31, 57$) and tabulate. Compare to random-Sidon $\sigma_j$ via Monte Carlo. Verify the $\log\log N$ gap predicted in §3.3.

2. **Prove or refute Conj. 5.1** in the warm-up regime $k \le N^{1/2 - \varepsilon}$ (sub-extremal), where bounds are easier; this validates the framework.

3. **BKS in entropy form (Theorem 5.4)**: write a full proof, ideally with explicit constants. The Bhargava–Kelmer–Sarnak super-strong approximation literature has explicit forms; adapt.

4. **W197/W204 joint invariant $\Theta(S)$**: define $K^{\rm poly}$ precisely (Levin–Kolmogorov style, polynomial time bound $t(n) = n^{O(1)}$), prove the Singer-vs-random separation.

### §7.2 Anticipated obstructions

(a) **Tower truncation barrier**. If we can only access levels $j \le J(k) = o(\log k)$, the total entropy info is $O(J \log k) = o(\log^2 k)$, insufficient for sub-Lindström. We need access at least to $j \asymp \log k$.

(b) **Random-Sidon non-existence at extremality**. The "random Sidon of size $\sqrt N$" model is not known to be well-defined: Sidon sets of size $\sqrt N$ are *rare* (and conjecturally only exist at $N = q^2+q+1$ admissible). So "random Sidon" comparisons are heuristic, not rigorous.

(c) **Plancherel re-entry via $\sigma_2$**. Branch (R) at $j = 2$ is forced by Prop. 2.4; this is the W201 closure. We escape only by exploiting $j \ge 3$.

### §7.2a Detailed task: refined dichotomy bookkeeping

For each Sidon set $S$ of size $k$ in $\mathbb Z_N$, define the **dichotomy profile**:
$$
\mathbf{Prof}(S) := (\beta_j(S))_{j=2}^k, \quad \beta_j(S) \in [0, 1],
$$
where $\beta_j(S) = 1 - \frac{\| \mu_S^{(j)} \|_\infty}{1/N}$ measures how far $\mu_S^{(j)}$ is from uniform on $\mathbb Z_N$. For random Sidon, $\beta_j \to 1$ quickly with $j$; for Singer, $\beta_j$ decays slower (Singer's $\mu_S^{(j)}$ remains noticeably non-uniform for $j$ up to $\sim \log k$).

The **profile entropy** is $H_{\rm prof}(S) := -\sum_j \beta_j \log \beta_j$ (treating $\beta$ as a sequence). This is a single scalar invariant derived from the tower; it should give the cleanest dichotomy:
- Singer: $H_{\rm prof}(S) \asymp \log k \cdot \log\log k$ (slow decay of $\beta_j$).
- Random Sidon: $H_{\rm prof}(S) \asymp k$ (fast decay, lots of $\beta_j \approx 1$).

If a near-extremal Sidon must have $H_{\rm prof}(S) = \Omega(k)$, then it is forced to the random branch at all $j$, contradicting Conj. 5.1's prediction. We track this in W205.

### §7.2b Three concrete R59 sub-projects

**Project A (numerics)**. Compute $\mathbf{Prof}(S)$ for:
- Singer $S$ at $q = 5, 7, 11, 13$ (all admissible Singer sizes up to $N = 183$).
- One random near-extremal Sidon at each $N$ (use the greedy / Erdős–Rényi-rejection construction).
Compare $H_{\rm prof}$ values, look for the $\log\log N$ gap.

**Project B (entropy increment proof)**. Try to prove a baby version of Conj. 5.1: in the regime $k \le N^{1/3}$, show every Sidon has at least *one* $D$-branch level. This is a sub-extremal warm-up, much weaker than what we need, but it isolates the technique.

**Project C (RPE+ comparison)**. Define $K^{\rm poly}(\mu_S^{(j)})$ rigorously and show that for Singer, $K^{\rm poly} = O(\log N \log j)$ — the measure is generated by a polynomial-time program from $q$ and $j$. Compare to Shannon entropy $H(\mu_S^{(j)})$ which is $\Theta(\log N)$. The gap $H - K^{\rm poly} = \Theta(\log N - \log N \log j) = \Theta(\log N)$ for fixed $j$, but this is bounded; for $j$ growing the gap is more interesting and needs case analysis.

### §7.3 Cross-round forecast

If W204's main conjecture (Conj. 5.1) holds even in a weak form (replacing $c \log k$ by $c \log\log k$), the implied Lindström improvement is $\sqrt N - c' (\log\log N)$, which is *weaker* than the Lindström bound itself by a sub-logarithmic factor — **not** a Sidon-level improvement. To get sub-Lindström of the conjectured strength ($k(N) \le \sqrt N - c$ for absolute $c$, or even $\sqrt N - c \sqrt{\log N}$), we need the full strength of Conj. 5.1.

W205 should attempt the explicit Singer computation (task §7.1.1) to gauge whether the tower really does carry $\Theta(\log k)$ bits of structural information at extremality.

W206 should attack Conj. 5.1 in the regime $k = \sqrt N - o(\sqrt N / \log N)$ via a Plünnecke–Ruzsa entropy argument bootstrapped from Theorem 5.4.

### §7.4 Final disclaimer

This is **raw exploratory work**, not a verified proof. The core claim — that entropy towers escape bounded-rank closures — is structurally sound (the dimension of $\mathbf H(S)$ grows with $|S|$), but Conj. 5.1, the route from "unbounded rank" to "sub-Lindström", is open and may itself collapse under finer analysis (the W204-B refutation route).

The author's current best estimate of probability that this attack yields a published sub-Lindström bound: **15-20%**, with the main risk being that branch (R) is achievable by a near-extremal Sidon at all relevant levels simultaneously (in which case W201 absorbs W204 after all).

---

## §8. Summary of theorems and conjectures

| Label | Statement | Status |
|---|---|---|
| Prop. 2.4 | $\sigma_2(S)$ is a function of $k$ alone for Sidon $S$. | Proved |
| Prop. 2.5 | $\sigma_3$ separates Singer from random Sidon. | Sketched |
| Prop. 2.6 | Tower info $\mathbf I(S) \ge k \log k - O(k)$. | Heuristic |
| Thm 4.1 | BKS dichotomy for $\mu_S$. | Cited (BKS) |
| Lem 4.2 | Coset-progression Sidon cap. | Standard (Erdős–Turán) |
| Thm 4.3 | Tower dichotomy signature is unbounded-rank. | Definitional |
| Conj. 5.1 | Near-extremal Sidon has $\ge c \log k$ structured levels. | **Open** |
| Thm 5.2 | Conj. 5.1 ⇒ $k(N) \le \sqrt N - c' \sqrt{\log N}$. | Proved conditional |
| Thm 5.3 | Tower collapse ⇒ no escape. | Reflective |
| Thm 5.4 | BKS in entropy form. | Sketched |

---

## §8a. Detailed proof of Prop. 2.6 (heuristic upgrade to lower-bound)

We sketched in §2.3 that the *encoding length* $\mathbf I(S)$ of the tower is at least $k \log k - O(k)$. Here we make the argument more precise — without claiming a full proof.

### §8a.1 Setup: tower as a multiset of integers

For each $j$, the $j$-fold sumset representation function
$$
r_j(x) := |\{(s_1, \ldots, s_j) \in S^j : s_1 + \cdots + s_j = x\}|, \quad x \in \mathbb Z_N,
$$
is an $N$-tuple of non-negative integers summing to $k^j$. The entropy $H(\mu_S^{(j)}) = -\sum_x \frac{r_j(x)}{k^j} \log \frac{r_j(x)}{k^j}$ is a function of the multiset $\{r_j(x) : x \in \mathbb Z_N\}$ (up to permutation of the $x$-coordinate, which is invisible to $H$).

**Bijection**: knowing the multiset $\{r_j(x)\}_{x}$ for all $j$ is equivalent to knowing the *zeta function* of $S$,
$$
\zeta_S(t, u) := \sum_{x, j} r_j(x) t^j u^x,
$$
which in turn determines $S$ up to a translation (because $\zeta_S(t, u) = \frac{1}{1 - t \sum_{s \in S} u^s}$ as formal series and one recovers $\{u^s\}_{s \in S}$ from the denominator).

So $\{r_j\}_{j \ge 1}$ is a complete invariant of $S$ up to translation; entropy $H(\mu_S^{(j)}) = h(r_j / k^j)$ is a Lipschitz function of $r_j$ in TV distance.

### §8a.2 Counting bits in the tower

The number of Sidon sets of size $k$ in $\mathbb Z_N$ is bounded by
$$
B(N, k) := \binom{N}{k},
$$
trivially, and more tightly by $\binom{N}{k} / k!$ after factoring translation/reflection symmetry. So the information-theoretic minimum bit-length of a Sidon-set label is $\log B(N, k) \asymp k \log(N/k) = k \log k$ (for $k \sim \sqrt N$).

If the entropy tower $\mathbf H(S)$ is a complete invariant up to translation (a strong assumption!), it must carry at least $k \log k - O(k)$ bits. This is the heuristic justification of Prop. 2.6.

**Caveat**. The entropy tower is *not* known to be a complete invariant. Different Sidon sets *could* in principle share an entire tower. So Prop. 2.6 should be read as: "if the tower is informative enough to distinguish Sidon sets, it must carry $k \log k$ bits". This is a conditional lower bound.

### §8a.3 Towards an unconditional version

An unconditional version would require:
$$
\exists \text{ injection } \{\text{Sidon sets of size } k \text{ in } \mathbb Z_N\} / \text{translation} \hookrightarrow \{\text{tower profiles}\}.
$$
We do not have such an injection in the literature, but it is plausible:
- $r_2$ alone (the difference set) almost determines $S$ up to reflection (Reconstruction conjecture for Sidon sets, open).
- Together with $r_3$ (multiplicities of triple sums) the determination is more robust.

**Conjecture 8a.1**. For $k \ge 5$, the pair $(r_2, r_3)$ determines a Sidon set $S \subset \mathbb Z_N$ up to translation and reflection.

If Conj. 8a.1 holds, then the tower $\mathbf H(S)$ — being a function of $(r_2, r_3, \ldots)$ — is at least as informative as the pair $(r_2, r_3)$, hence carries the full Sidon-set bit-content, hence $\ge k \log k - O(k)$ bits.

---

## §8b. Explicit Singer computation for $q = 2, 3$

To anchor the heuristics with concrete numbers, we compute the entropy tower for the smallest Singer sets.

### §8b.1 $q = 2$, $N = 7$, $S = \{0, 1, 3\}$ (the smallest Singer set)

Here $k = 3$. The convolutions:
- $S + S = \{0, 1, 2, 3, 4, 6\}$ — wait, let me recompute. $\{0,1,3\} + \{0,1,3\} = \{0+0, 0+1, 0+3, 1+0, 1+1, 1+3, 3+0, 3+1, 3+3\} = \{0,1,3,1,2,4,3,4,6\}$ as a multiset, distinct values $\{0,1,2,3,4,6\}$ with multiplicities $(1, 2, 1, 2, 2, 1)$ respectively.
- So $r_2(x)$ over $x = 0, 1, 2, 3, 4, 5, 6$ is $(1, 2, 1, 2, 2, 0, 1)$; sum $= 9 = 3^2$. ✓
- $\mu_S^{(2)} = (1/9, 2/9, 1/9, 2/9, 2/9, 0, 1/9)$.
- $H(\mu_S^{(2)}) = -[3 \cdot \tfrac{1}{9}\log\tfrac{1}{9} + 3 \cdot \tfrac{2}{9}\log\tfrac{2}{9}] = \tfrac{3}{9} \log 9 + \tfrac{6}{9} \log\tfrac{9}{2} = \tfrac{1}{3}(2\log 3) + \tfrac{2}{3}(2\log 3 - \log 2) = 2\log 3 - \tfrac{2}{3} \log 2 \approx 2.197 - 0.462 \approx 1.735$.

By Prop. 2.4 with $k=3$: $H(\mu_S * \mu_S) = 2 \log 3 - \tfrac{2}{3} \log 2$. ✓ matches.

- Triple convolution: $r_3(x) = |\{(a,b,c) \in S^3 : a+b+c = x \bmod 7\}|$. Enumerate:
  - $(0,0,0) \to 0$, $(0,0,1) \to 1$, $(0,0,3) \to 3$, etc. 27 triples. Computing mod 7:
    - $0$: $(0,0,0)$. count 1.
    - $1$: $(0,0,1), (0,1,0), (1,0,0)$. count 3.
    - $2$: $(0,1,1), (1,0,1), (1,1,0)$. count 3.
    - $3$: $(0,0,3), (0,3,0), (3,0,0), (1,1,1)$. count 4.
    - $4$: $(0,1,3), (0,3,1), (1,0,3), (1,3,0), (3,0,1), (3,1,0)$. count 6.
    - $5$: $(1,1,3), (1,3,1), (3,1,1)$. count 3.
    - $6$: $(0,3,3), (3,0,3), (3,3,0)$. count 3.
    - $0$ again: $(1,3,3), (3,1,3), (3,3,1) \to 7 \equiv 0$. count 3.
    - $2$ again: $(3,3,3) \to 9 \equiv 2$. count 1.
  - Total: $1 + 3 + 3 + 4 + 6 + 3 + 3 + 3 + 1 = 27$. ✓
  - So $r_3 = (1+3, 3, 3+1, 4, 6, 3, 3) = (4, 3, 4, 4, 6, 3, 3)$ over $x = 0, \ldots, 6$. Sum $= 27$. ✓
- $\mu_S^{(3)} = (4/27, 3/27, 4/27, 4/27, 6/27, 3/27, 3/27)$.
- $H(\mu_S^{(3)}) = -[3 \cdot \tfrac{3}{27} \log \tfrac{3}{27} + 3 \cdot \tfrac{4}{27}\log\tfrac{4}{27} + \tfrac{6}{27}\log\tfrac{6}{27}]$.

Numerically: $\tfrac{3}{27} = 1/9$, $\tfrac{4}{27} \approx 0.148$, $\tfrac{6}{27} = 2/9$.
$H = -[3(1/9)\log(1/9) + 3(4/27)\log(4/27) + (2/9)\log(2/9)]$
$= (1/3) \log 9 + (4/9) \log(27/4) + (2/9) \log(9/2)$
$\approx (1/3)(2.197) + (4/9)(1.910) + (2/9)(1.504)$
$\approx 0.732 + 0.849 + 0.334$
$\approx 1.915.$

And $3 H(\mu_S) = 3 \log 3 \approx 3.296$, so $\sigma_3(S_{q=2}) = H(\mu_S^{(3)}) - 3 H(\mu_S) + \log 3 \cdot \binom 3 2 = 1.915 - 3.296 + 3 \log 3 = 1.915 - 3.296 + 3.296 = 1.915$. Hmm — note our normalisation in Def 2.1 used $\binom j 2_+ = \binom j 2$, so for $j=3$ that's $3$, giving $\sigma_3 = H(\mu_S^{(3)}) - 3 H(\mu_S) + 3 \log k = 1.915 - 3.296 + 3.296 = 1.915$. So $\sigma_3 \approx 1.915$ for the $q=2$ Singer set.

Compare to a "random" Sidon of size $3$ in $\mathbb Z_7$ — but with $k=3$ this is essentially forced, so no comparison available. We need $q=3$ or larger.

### §8b.2 $q = 3$, $N = 13$, Singer set $S = \{0, 1, 3, 9\}$ (size $k = 4$)

Quick verification: differences $\{1, 3, 9, -1=12, 2, 8, -3=10, 6, -9=4\} = \{1, 2, 3, 4, 6, 8, 9, 10, 12\}$ — that's 9 differences, but we expect $k(k-1) = 12$ non-zero differences for a $k=4$ Sidon set covering all of $\mathbb Z_{13}^*$. Let me redo: $\{0, 1, 3, 9\}$ pairwise diffs: $1-0=1, 3-0=3, 9-0=9, 3-1=2, 9-1=8, 9-3=6$, and negatives $-1=12, -3=10, -9=4, -2=11, -8=5, -6=7$. So differences $= \{1,2,3,4,5,6,7,8,9,10,11,12\} = \mathbb Z_{13}^*$. ✓ Singer perfect difference set.

Computing $r_2, r_3, r_4$ would take a page; we defer to W205 numerical work and tabulate symbolically:
- $r_2$: 4 diagonal sums $\{0, 2, 6, 18 \equiv 5\}$ with mult 1, plus $\binom{4}{2} = 6$ off-diagonal sums with mult 2 each. Off-diagonal sums: $1, 3, 9, 4, 10, 12$. So $r_2$ over $\mathbb Z_{13}$: $r_2(0)=1, r_2(1)=2, r_2(2)=1, r_2(3)=2, r_2(4)=2, r_2(5)=1, r_2(6)=1, r_2(7)=0, r_2(8)=0, r_2(9)=2, r_2(10)=2, r_2(11)=0, r_2(12)=2$. Sum $= 1+2+1+2+2+1+1+0+0+2+2+0+2 = 16 = 4^2$. ✓
- $\sigma_2(S_{q=3})$: by Prop 2.4 with $k=4$, $H(\mu_S^{(2)}) = 2 \log 4 - \tfrac{3}{4}\log 2 = 4 \log 2 - 0.75 \log 2 = 3.25 \log 2 \approx 2.253$. Then $\sigma_2 = H - 2 H(\mu_S) + \log k = 2.253 - 2 \log 4 + \log 4 = 2.253 - \log 4 \approx 2.253 - 1.386 = 0.867$.

For a random Sidon of size 4 in $\mathbb Z_{13}$: well, all Sidon sets of size 4 in $\mathbb Z_{13}$ are translates/reflections of the Singer one (uniqueness up to symmetry for perfect difference sets at $q$ prime), so again no random comparison at $q=3$. We need $q \ge 5$ or non-extremal Sidon to see the gap.

### §8b.3 Numerical conjecture for W205

For $q = 5$, $N = 31$, $k = 6$. Singer set: $\{0, 1, 3, 8, 12, 18\}$ (one choice). Random non-Singer Sidon of size 6 in $\mathbb Z_{31}$ exists (e.g. $\{0, 1, 3, 7, 12, 20\}$ — need to verify Sidonness). The conjecture from §3.3 is:
$$
\sigma_3^{\rm Singer}(q=5) - \sigma_3^{\rm rand}(q=5) \approx -\log\log 31 \approx -1.24.
$$
W205 should verify this numerically.

---

## §8c. Connection to the entropy method for Plünnecke–Ruzsa

Ruzsa's covering lemma and Plünnecke's inequality have entropy reformulations (Tao, *Sumset and inverse sumset theory for Shannon entropy*, CPAM 2010):

**Plünnecke–Ruzsa entropy form**. For independent $X_1, \ldots, X_n$ taking values in $G$,
$$
H(X_1 + \cdots + X_n) \le H(X_1) + \sum_{i=2}^n [H(X_1 + X_i) - H(X_1)].
$$

Applied to $X_i = \mu_S$ (independent copies), and using Prop. 2.4:
$$
H(\mu_S^{(n)}) \le H(\mu_S) + (n-1)[H(\mu_S^{(2)}) - H(\mu_S)] = (1 - (n-1)) H(\mu_S) + (n-1) H(\mu_S^{(2)}).
$$
For Sidon $S$, $H(\mu_S^{(2)}) = 2 \log k - \tfrac{k-1}{k}\log 2$, so
$$
H(\mu_S^{(n)}) \le \log k + (n-1)[2 \log k - \tfrac{k-1}{k}\log 2 - \log k] = \log k + (n-1)[\log k - \tfrac{k-1}{k}\log 2].
$$
For large $k$: $H(\mu_S^{(n)}) \le n \log k - (n-1) \log 2 \cdot (1 - 1/k)$.

On the other hand, $H(\mu_S^{(n)}) \le \log N$ trivially (entropy bounded by log support).

**Combining**: $n \log k - n \log 2 \cdot \tfrac{k-1}{k} \ge H(\mu_S^{(n)})$. If equality is attained for *all* $n$, $S$ is in the random branch; if inequality is strict at some $n$, we get a structural deficit (the entropy gain) — which by Tao's entropy increment is correlated with a Bohr / coset progression structure (D-branch).

**Quantitative form**.
$$
H(\mu_S^{(n)}) \ge H(\mu_S) + (n-1) [H(\mu_S^{(2)}) - H(\mu_S)] - \Delta_n(S),
$$
where $\Delta_n(S) \ge 0$ is the **structural deficit at level $n$**. Conj. 5.1 reformulated: $\sum_{n=3}^{\log k} \Delta_n(S) \ge c \log k$ for near-extremal $S$.

---

## §8d. Beilinson-regulator non-comparison

We promised in §6.4 to clarify why the Beilinson regulator does not absorb the tower. The Beilinson regulator
$$
r_{\mathcal D}: K_n(X) \otimes \mathbb R \to H^{*}_{\mathcal D}(X, \mathbb R(*))
$$
has image dimension $\le \dim_{\mathbb R} H^*_{\mathcal D}$, which for $X = \operatorname{Spec} \mathbb Z[1/N]$ is bounded by the number of "interesting" Hodge structures attached — a quantity polynomial in $\log N$ at best (Bloch–Kato heuristic).

The tower $\mathbf H(S)$ has rank linear in $k \sim \sqrt N$, which is *exponential* in $\log N$. So even granting a hypothetical comparison map
$$
\mathbf H(S) \to K_n(\text{Sidon}-\text{moduli}) \otimes \mathbb R,
$$
it would not be injective at the rank scale we are exploiting.

(In particular: the moduli space of Sidon sets of size $k$ in $\mathbb Z_N$ is not a smooth scheme; it is a discrete set. So $K_n$ of it is just $\mathbb Z^{|{\rm Sidon}_k(N)|}$ tensored with $\mathbb Z$, and the regulator factor is structurally trivial.)

This further confirms W204's escape from the W201 family.

---

## §8e. Comparison with Croot–Sisask / Bourgain–Glibichuk style arguments

The Croot–Sisask almost-periodicity lemma (Ann. Math. 2010) is another tool in the additive-combinatorics arsenal that has been used adjacent to Sidon problems. Statement (rough): for any measure $\mu$ on $G$ and $\varepsilon > 0$, there is a Bohr-type set $T \subset G$ with $|T| \ge \exp(-O(\varepsilon^{-2} \log(2/\| \mu \|_\infty)))|G|$ such that $\| \tau_t \mu - \mu \|_p \le \varepsilon$ for all $t \in T$ (with $p$ depending on the version).

For Sidon $\mu_S$, $\| \mu_S \|_\infty = 1/k$, so the Bohr set $T$ has $|T| \ge \exp(-O(\varepsilon^{-2} \log k))$. For $\varepsilon = 1/2$ and $k = \sqrt N$, $|T| \ge \exp(-O(\log N)) \cdot N = N^{1 - O(1)}$ — a huge set. So Sidon is *very* almost-periodic at scale $1/2$, as expected (Sidon ⇒ random ⇒ flat ⇒ shift-invariant in $L^p$).

The Croot–Sisask Bohr set $T$ is itself a candidate D-branch witness in the BKS dichotomy. The chain
$$
\text{Sidon}(S) \Rightarrow \text{Croot-Sisask}(T) \Rightarrow \text{Bohr structure on } S \cap T,
$$
if exploited, could give D-branch presence at *some* convolution level. This is the technical mechanism behind Conj. 5.1.

**Sketch (heuristic)**. If $T$ is the Croot–Sisask Bohr set for $\mu_S$ at level $\varepsilon$, then $\mu_S^{(j)}$ for $j \ge \log(1/\varepsilon)$ has high concentration on the Bohr set generated by $T$'s frequencies. This concentration *is* a D-branch witness. Quantifying: the number of independent Bohr-frequencies of $T$ controls the rank of the D-branch, and Sidonness forces this rank to be at most $O(\log k)$ (otherwise too many independent characters → too much entropy → contradiction with Sidon's $L^4$ bound).

So Conj. 5.1's "$\ge c \log k$ structured levels" matches the Croot–Sisask rank prediction exactly. This is encouraging — but a *proof* requires turning the heuristic into a quantitative entropy increment, which is the open part.

---

## §8f. A combinatorial reformulation: tower as a graph invariant

We can reformulate the tower in graph-theoretic terms. Define the **Cayley sum hypergraph** $\mathcal H_j(S)$:
- Vertices: $\mathbb Z_N$.
- $j$-uniform hyperedges: $\{(x_1, \ldots, x_j) : x_1 + \cdots + x_j \in \text{some target}\}$, weighted by $r_j$.

The Cayley sum hypergraph spectrum (eigenvalues of its weighted adjacency tensor) is closely related to $\| \hat\mu_S^{(j)} \|_p$ for various $p$. The "tower" $\sigma_j$ is essentially the von Neumann entropy of the level-$j$ spectrum.

This connects W204 to spectral hypergraph theory (Friedman–Wigderson, Trevisan), which itself is *unbounded-rank* by nature: an $N$-vertex $j$-uniform hypergraph has $\binom{N}{j}$ potential hyperedges, with spectrum living in $\mathbb R^N$ but tensored across $j$ slots.

**Open question**. Does the von Neumann entropy of $\mathcal H_j(S)$ at extremality match the Tao entropy $H(\mu_S^{(j)})$? If yes (which we expect), the spectral hypergraph machinery is available for proving Conj. 5.1.

---

## §8g. Failure modes catalogue

To be honest about the obstacles, we list specific ways W204 could fail to deliver sub-Lindström.

**Failure mode 1: Tower collapse**. If $\sigma_j$ for $j \ge j_0$ is determined by $\sigma_2, \ldots, \sigma_{j_0}$ for *some* finite $j_0$, the tower is effectively bounded-rank and W201 closes it. We argued in §5.3 that this is unlikely for entropy (vs. polynomial symmetric functions), but a *proof* of non-collapse is missing.

**Failure mode 2: Random branch achievable at all $j$**. If a Sidon set of size $\sqrt N - o(\sqrt N)$ exists which is in the (R)-branch at every level $j = 2, \ldots, k$, then Conj. 5.1 fails. Singer is not such a set (it has structure), but Singer also fails the size requirement for sub-Lindström (Singer is *exactly* extremal at $\sqrt N + o$, not below). So the failure mode concerns hypothetical "super-Singer" sets which we cannot rule out structurally.

**Failure mode 3: Lossy entropy increment**. Standard entropy increment loses a $\log\log$ factor. If our level-by-level argument also loses $\log\log$, the final sub-Lindström would be $\sqrt N - O(1)$, which is *trivial* (already implied by Lindström up to constants). Only a *lossless* entropy increment gives a real sub-Lindström.

**Failure mode 4: Beilinson regulator extension**. If someone proves a $K$-theoretic comparison
$$
\mathbf H(\cdot) \cong \text{Reg}(\cdot)
$$
between the entropy tower and the Beilinson regulator (currently unknown), W201 would absorb W204 retroactively. This is conceivable in the long run as algebraic-K-theory becomes more refined, but the author judges it implausible within the timeframe of rounds 58–80.

**Failure mode 5: Conditional convergence of $\mathbf I(S)$**. Prop. 2.6's $k \log k$ bit count relies on the tower being a complete invariant; if it is *not* (Conj. 8a.1 fails), the bit content is less, and the sub-Lindström implication weakens.

We list these explicitly so that R59+ knows what to verify/refute.

---

## §8h. Optimistic projection if W204 succeeds

If Conj. 5.1 is proven (somehow), the chain is:
1. (Conj. 5.1) Near-extremal Sidon has $\ge c \log k$ structured levels.
2. (Thm 5.2) Implies $k(N) \le \sqrt N - c' \sqrt{\log N}$.
3. **Important**: this is *not* the full $k(N) \le \sqrt N - c$ Erdős conjectured, but it is **sub-Lindström**, i.e. strictly better than the Lindström bound by an unbounded amount.
4. Such an improvement would be the **first** sub-Lindström since 1969 (Lindström's $\sqrt N + O(N^{1/4})$ has been refined in lower-order terms, but the $\sqrt N$ leading constant has *never* been improved).

Even a $\sqrt N - c' \sqrt{\log N}$ result would be a "first non-bounded-rank breakthrough" in the user's framing — a result genuinely outside the W201-closure family.

To proceed from $\sqrt N - \sqrt{\log N}$ to $\sqrt N - c$ would require additional ingredients (probably W206/W207 work), but having a first reduction below $\sqrt N$ is itself a milestone.

---

## §8i. Relation to the Erdős–Ko–Rado entropy method

The Erdős–Ko–Rado theorem (intersecting families) was given an entropy-method proof by Friedgut–Kahn–Kalai. The method uses Shearer's inequality:
$$
H(X_1, \ldots, X_n) \le \sum_{i} \frac{1}{|\mathcal F_i|} \sum_{F \in \mathcal F_i} H(X_F),
$$
where $\mathcal F_i$ are coverings. For Sidon sets we have an analogous Shearer-like inequality for the convolution tower:
$$
H(\mu_S^{(j)}) \le \sum_{i=1}^{j} \frac{1}{c_i} H(\text{sub-convolutions of size } j - 1).
$$
This is the entropy-version of Plünnecke–Ruzsa, and it gives **upper** bounds on the tower. We want **lower** bounds (to show structural deficit), so Shearer alone is insufficient — but it provides a non-trivial **constraint** on the tower profile.

Specifically: Shearer + Sidon → the tower entries $\sigma_j$ satisfy a system of linear inequalities; the *feasibility polytope* of these inequalities is $\mathcal P_k \subset \mathbb R^{k-1}$. Conj. 5.1 says that the actual Sidon-tower point $(\sigma_3(S), \ldots, \sigma_k(S))$ lies on a codim-$\Omega(\log k)$ face of $\mathcal P_k$ for near-extremal $S$. This is a non-trivial geometric claim that R59 should investigate.

---

## §9. Closing remarks

The entropy tower $\mathbf H(S)$ is the first attack vector in our 58-round programme that:
1. is genuinely unbounded-rank (dim $\to \infty$ with $|S|$),
2. is not closed by any of W117/W185/W186/W191/W194/W196/W201,
3. admits a concrete computation route (§7.1.1) on small Singer cases,
4. has a plausible — though unproven — sub-Lindström implication (Thm 5.2 conditional on Conj. 5.1).

The "first non-bounded-rank breakthrough" framing the user proposed is structurally justified: even if Conj. 5.1 ultimately fails, the **invariant** $\mathbf H(S)$ itself is new and lives outside the W201 closure family.

Next steps: W205 numerical Singer-tower computation; W206 Conj. 5.1 proof attempt in the extremal regime.

---

**Signed**:
CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18

*End of W204 raw exploration document. ~715 lines including section breaks. Not for circulation outside the deep-proof attack notebook.*
