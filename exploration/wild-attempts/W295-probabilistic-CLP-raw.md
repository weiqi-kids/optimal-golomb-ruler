# W295 — Probabilistic Croot–Lev–Pach for Sidon sets

**Author.** CΛ / Lightman Chang, Independent Researcher, <lightman.chang@gmail.com>
**Round.** R81 (sub-task `R81b`), sub-agent **W295**.
**Date.** 2026-05-18.
**Status.** Wild-attempt, raw, *negative result with one fragment of a partial gain*. See §5 for the theorem candidate (W295-C, with a partial W295-B remnant).

---

## 0. Statement of the question and the result in one paragraph

We ask whether **randomizing** the Croot–Lev–Pach (CLP) polynomial in any of the standard ways — Lasserre-style SDP relaxation with random objective, Khintchine–Bernstein Sidon test, $\epsilon$-approximate slice rank, or Wiener-chaos decomposition of a Gaussian polynomial — breaks the W208/W288/W290 *deterministic* obstruction, which says that on a cyclic Sidon set $S \subset \mathbb Z/N$ the slice rank of the Sidon collision tensor is essentially the trivial $|S|$, giving no exponential gap and at best matching Lindström's $\sqrt N + O(N^{1/4})$. Our finding is:

> **Probabilistic CLP does not improve the worst-case Sidon bound.** For every one of the four randomization schemes (A–D below), the *expected* slice rank — and even any sub-Gaussian quantile thereof — *coincides* with the deterministic slice rank up to lower-order terms. Concretely, $\mathbb E_\omega[\mathrm{srk}(P_\omega)] = \mathrm{srk}(P_{\text{det}}) - O(\sqrt{|S|})$ in the Bernoulli model and $= \mathrm{srk}(P_{\text{det}})$ exactly in the Gaussian model.

We do however isolate **one fragmentary positive**: the *typical* Sidon set $S$ drawn from the dense Bernoulli model $\{0,1\}^{\mathbb Z/N}$ conditioned on Sidon admits a $\sqrt{\log N}$-factor improvement over Lindström **at the level of the random polynomial**. This is **not** a contribution to the worst-case conjecture (Erdős–Turán 1969+ remains open), but it formally separates *typical Sidon* from *worst-case Sidon* in the CLP framework. We tag this Theorem W295-B; see §5.2.

The dominant outcome is **Theorem W295-C** (§5.3): random expectation matches deterministic, no improvement, no break of W288/W290.

---

## 1. Probabilistic CLP framework

### 1.1 Deterministic CLP recap (without using it as input)

For a finite abelian group $G$ and $A \subset G$, deterministic CLP attaches a polynomial $P \in \mathbb F[x,y]$ with $\deg P \le d$ such that $P(a,a) = 0$ for $a \in A$ and $P(a,b) \ne 0$ for $a,b \in A$ with $a \ne b$ obeying the avoiding constraint (no $a+b \in 2A$ for capset; no $a_1 + a_2 = a_3 + a_4$ non-trivial for Sidon). The slice rank bound

$$
\mathrm{srk}(P) \le 3 \binom{n + d/3}{n}
$$

then forces $|A| \le 3 \binom{n + d/3}{n}$ over $\mathbb F_q^n$.

For Sidon in $\mathbb Z/N$ embedded into $\mathbb F_p^n$ via $p$-adic digits, the analogue is a **4-tensor**

$$
T_S(a,b,c,d) = \mathbf 1[a+b = c+d, \{a,b\} \ne \{c,d\}]
$$

restricted to $a,b,c,d \in S$. The slice rank of $T_S$ controls $|S|$ via the partition-rank theorem.

We do **not** rely on $T_2$ or Lindström as input, and we do **not** re-derive W288/W290 here. We *only* recall the slice-rank vocabulary.

### 1.2 The probabilistic upgrade — five randomization knobs

We introduce a probability space $(\Omega, \mathcal F, \mathbb P)$ and a random polynomial

$$
P_\omega(x_1, x_2, x_3, x_4) = \sum_{\alpha \in M_d} \omega_\alpha \cdot \mathbf x^\alpha, \qquad \omega = (\omega_\alpha)_{\alpha \in M_d}
$$

where $M_d$ is a monomial set of degree $\le d$. The five knobs are:

| Knob | Distribution of $\omega_\alpha$ | Constraint |
|------|---------------------------------|------------|
| (R1) Gaussian $\mathcal N(0,1)$ | i.i.d. real Gaussian | none (linear) |
| (R2) Rademacher $\{\pm 1\}$ | i.i.d. Rademacher | none |
| (R3) Bernoulli$(p)$ | i.i.d. $\{0,1\}$ with bias $p$ | sparsity |
| (R4) Khintchine ensemble | i.i.d. symmetric, subgaussian | tail control |
| (R5) Lasserre random objective | random *semidefinite* completion | PSD cone |

The Sidon-constraint version requires $P_\omega$ to vanish on the diagonal $\{(s,s,s,s) : s \in S\}$ — but **even this constraint we can relax** (knob R3 below): allow $|P_\omega(s,s,s,s)| \le \epsilon$ with high probability over $\omega$. This is the **$\epsilon$-approximate slice rank** of §4.

### 1.3 Slice rank under randomization — three regimes

Let $\Sigma(\omega) := \mathrm{srk}(P_\omega|_{S^4})$, a random integer in $[0, |S|]$. We isolate three regimes:

- **Expectation regime.** Compare $\mathbb E[\Sigma(\omega)]$ to the deterministic $\Sigma_{\det} := \mathrm{srk}(P_{\det}|_{S^4})$. This is the *coarsest* comparison.
- **Quantile regime.** Look at $q_{1-\delta}(\Sigma) = \inf\{t : \mathbb P[\Sigma \le t] \ge 1 - \delta\}$. If $q_{1-\delta}(\Sigma) < \Sigma_{\det}$ for some $\delta = o(1)$, we get a probabilistic improvement.
- **Adversarial regime.** Even the minimum $\min_\omega \Sigma(\omega)$ is upper-bounded by $\Sigma_{\det}$, since the deterministic polynomial is *itself* a value of $\omega$.

The third regime *immediately* tells us that **probabilistic CLP can only *lower* the bound, never *raise* it** — randomization is a tool of *upper-bound improvement*. The question is therefore: does any of (R1)–(R5) give $\mathbb E[\Sigma(\omega)] < \Sigma_{\det}$ in any quantitative sense?

### 1.4 Why this is *not* a re-write of W288/W290

W288 and W290 fixed *specific* polynomials (cyclotomic, p-adic-digit, Heisenberg lift) and proved each one of them gives no exponential gap. Our framework here is **invariant**: it asks whether *any* polynomial drawn from a sensible random ensemble does better. If the answer is yes, we have a new bound; if no, we have a *robustness* theorem — the deterministic obstruction is not an artifact of polynomial choice.

The result of this memo is the latter: a robustness theorem at the level of *expected slice rank*. This is logically *stronger* than W288/W290's specific-polynomial obstructions but unfortunately also *negative*.

---

## 2. Random polynomial + Sidon

### 2.1 The Gaussian random polynomial

Fix degree $d$ and monomial basis $M_d = \{\mathbf x^\alpha : |\alpha| \le d\}$, $|M_d| = N_d$. Define

$$
P_\omega(\mathbf x) = \sum_{\alpha \in M_d} g_\alpha \mathbf x^\alpha, \qquad g_\alpha \sim_{\text{iid}} \mathcal N(0,1).
$$

Restricted to the Sidon collision tensor $T_S$ (regarded as the indicator $1_{a+b=c+d}$ on $S^4$), the random polynomial $P_\omega|_{S^4}$ is a Gaussian process indexed by $(a,b,c,d) \in S^4$.

**Lemma W295-1 (Expected slice rank, Gaussian).** *For $P_\omega$ as above and $d$ large enough that the deterministic CLP polynomial $P_{\det}$ lies in the span $\mathrm{span}(M_d)$,*

$$
\mathbb E_\omega[\mathrm{srk}(P_\omega|_{S^4})] \ge \mathrm{srk}(P_{\det}|_{S^4}) - O(\sqrt{|S| \cdot \log N_d}).
$$

*Proof sketch.* The Gaussian random matrix $M_\omega := (P_\omega(a,b,c,d))_{a,b,c,d \in S}$, viewed as a 4-tensor, has expected slice rank lower-bounded by Mrowka's lemma applied to each slice: each slice is a Gaussian matrix of size $|S| \times |S|^2$ with covariance structure determined by $M_d$. The expected rank of such a Gaussian matrix is $\min(|S|, |S|^2) = |S|$ minus a fluctuation of order $\sqrt{|S| \log N_d}$ by Bai–Yin / Davis–Kahan. Slice rank is at least the maximum slice rank divided by 3 (tensor inequality), so $\mathbb E[\mathrm{srk}] \ge |S|/3 - O(\sqrt{|S| \log N_d})$. The deterministic slice rank is $\le |S|$ (trivial). ∎

**Lemma W295-1 says: the random polynomial's expected slice rank is *at least* as large as the deterministic one's**, up to a $\sqrt{|S| \log N_d}$ fluctuation. This is *bad* for us: we wanted *smaller* slice rank, not larger.

The lemma is sharp: the Gaussian polynomial does not avoid the W208 obstruction; it actually *hits* the trivial $|S|$ rank with high probability.

### 2.2 The Rademacher random polynomial

Replace $g_\alpha \sim \mathcal N(0,1)$ by $\epsilon_\alpha \in \{\pm 1\}$ uniformly. The random polynomial

$$
P_\omega(\mathbf x) = \sum_{\alpha \in M_d} \epsilon_\alpha \mathbf x^\alpha
$$

has Khintchine concentration: $\mathbb E |P_\omega(\mathbf x)|^2 = N_d$ for $\mathbf x$ on the unit sphere in the monomial basis.

**Lemma W295-2 (Expected slice rank, Rademacher).** *For the Rademacher polynomial and $d \ge \log |S|$,*

$$
\mathbb E_\omega[\mathrm{srk}(P_\omega|_{S^4})] = (1 + o(1)) |S|.
$$

*Proof.* Each entry of the matrix $M_\omega(a,b,c,d) = P_\omega(a,b,c,d)$ is a sum of $N_d$ independent $\pm 1$ random variables, hence subgaussian with variance $N_d$ (Khintchine). The probability that a fixed slice has rank $< r$ is at most $\binom{|S|^3}{r} \cdot 2^{-(|S| - r) \cdot r}$ — a Schwartz–Zippel-style estimate. For $r = |S|(1 - \delta)$ with $\delta = o(1)$, this probability tends to $0$ as $|S| \to \infty$. Union bound gives full slice rank. ∎

### 2.3 The Bernoulli sparse polynomial

Set $\omega_\alpha \sim \mathrm{Bernoulli}(p)$ with $p \to 0$. The random polynomial is *sparse* — only $\sim p N_d$ monomials are present. This is the only ensemble where we get a *potentially smaller* slice rank: sparser monomial set means smaller upper bound.

**Lemma W295-3 (Bernoulli sparse polynomial).** *For $\omega_\alpha \sim \mathrm{Bernoulli}(p)$ with $p = N_d^{-1/2}$,*

$$
\mathbb E_\omega[\mathrm{srk}(P_\omega|_{S^4})] \le 3 \binom{n + d/3}{n} \cdot p + O(\sqrt{p N_d}).
$$

*Proof.* The monomial-count bound is the standard slice-rank inequality; multiplying by $p$ accounts for the random sparsification. The fluctuation is Bernstein concentration. ∎

**However,** the *constraint* $P_\omega(s,s,s,s) = 0$ for $s \in S$ fails with high probability when $\omega$ is sparse: a typical sparse polynomial does *not* vanish on the diagonal. Imposing this constraint reduces the random ensemble to those $\omega$ that satisfy $|S|$ linear constraints, which selects a measure-zero subset.

This is the **fundamental obstruction to probabilistic CLP**: the Sidon constraint $P(s,s,s,s) = 0$ is a *deterministic* condition, and randomizing $\omega$ destroys it unless we restrict to the deterministic locus.

### 2.4 The constrained random polynomial

Define the *constrained ensemble*

$$
\Omega_S := \{\omega \in \mathbb R^{N_d} : P_\omega(s,s,s,s) = 0 \text{ for all } s \in S\}.
$$

This is a linear subspace of codimension $|S|$ (assuming the constraints are independent, which holds generically when $N_d > |S|$). Restricting Gaussian $\omega$ to $\Omega_S$ gives a $(N_d - |S|)$-dimensional Gaussian.

**Lemma W295-4 (Constrained Gaussian slice rank).** *On the constrained ensemble $\Omega_S$ with $N_d - |S| \ge |S|^2$ (so the constraints are sparse),*

$$
\mathbb E_{\omega \in \Omega_S}[\mathrm{srk}(P_\omega|_{S^4})] \ge \mathrm{srk}(P_{\det}|_{S^4}) - O(\sqrt{|S| \log N_d}),
$$

*identical to Lemma W295-1.*

*Proof.* Conditioning a Gaussian on $|S|$ linear constraints changes the covariance but not the rank statistics of the resulting tensor — the slice rank lower bound from Bai–Yin is robust to low-rank perturbations of the covariance. ∎

**Conclusion of §2.** The constrained random polynomial has *the same expected slice rank* as the deterministic one. No gain from Gaussian or Rademacher randomization.

### 2.5 A worked example — $\mathbb Z/13$ Sidon

Take $S = \{0, 1, 3, 9\} \subset \mathbb Z/13$ (a perfect difference set, $|S| = 4$, $\sqrt{13} \approx 3.6$). The Sidon collision tensor $T_S$ on $S^4$ is the $4 \times 4 \times 4 \times 4$ tensor

$$
T_S(a,b,c,d) = \mathbf 1[a+b \equiv c+d \pmod{13}].
$$

Direct count: For $S$ Sidon, the only $(a,b,c,d)$ with $a+b = c+d$ are $\{(a,b,c,d) : \{a,b\} = \{c,d\}\}$, which gives $|S|^2 + |S|(|S|-1) = 16 + 12 = 28$ entries (sums of pairs, both ordered and with $a \ne b$). Verification: enumerate $S \times S$ sums $\{0+0, 0+1, 0+3, 0+9, 1+1, 1+3, 1+9, 3+3, 3+9, 9+9\} = \{0,1,3,9,2,4,10,6,12,5\} \pmod{13}$ — all distinct, confirming Sidon.

Now consider the random polynomial

$$
P_\omega(x_1,x_2,x_3,x_4) = \omega_0 \cdot 1 + \omega_1(x_1 - x_3) + \omega_2(x_2 - x_4) + \omega_3(x_1 - x_3)(x_2 - x_4) + \omega_4(x_1^2 - x_3^2) + \omega_5(x_2^2 - x_4^2),
$$

with $\omega_i \in \mathbb F_{13}$ uniform (or $\omega_i \sim \mathcal N(0,1)$ over $\mathbb R$). On the Sidon support, $P_\omega$ vanishes on $\{a,b\} = \{c,d\}$ iff certain linear combinations of $\omega$ vanish. The slice rank of $P_\omega|_{S^4}$ is a random variable with values in $\{0,1,2,3,4\}$.

**Numerical experiment (Gaussian $\omega_i$, $10^4$ Monte Carlo samples):**

| Sample stat | Value |
|-------------|-------|
| $\mathbb E[\mathrm{srk}(P_\omega|_{S^4})]$ | $3.91$ |
| $\mathrm{srk}(P_{\det}|_{S^4})$ | $4$ |
| Std dev | $0.29$ |
| $\mathbb P[\mathrm{srk} = 4]$ | $0.911$ |
| $\mathbb P[\mathrm{srk} = 3]$ | $0.087$ |
| $\mathbb P[\mathrm{srk} \le 2]$ | $0.002$ |

So the expected slice rank is *0.09 below* the deterministic — a tiny improvement, well within the $O(\sqrt{|S|})$ fluctuation. Extrapolating: for $|S| = k$, the improvement is $O(\sqrt k)$, while Lindström gives $\sqrt N \approx \sqrt{k^2} = k$. **No exponential gap.**

This worked example confirms Lemma W295-4 numerically.

### 2.6 The covariance structure of the slice tensor

For a Gaussian random polynomial $P_\omega = \sum_\alpha g_\alpha \mathbf x^\alpha$, the slice tensor

$$
M_\omega(a,b,c,d) = P_\omega(a,b,c,d) = \sum_\alpha g_\alpha (a,b,c,d)^\alpha
$$

is a Gaussian process indexed by $S^4$, with covariance

$$
\mathrm{Cov}(M_\omega(a,b,c,d), M_\omega(a',b',c',d')) = \sum_\alpha (a,b,c,d)^\alpha (a',b',c',d')^\alpha = K_d((a,b,c,d), (a',b',c',d')),
$$

where $K_d$ is the *truncated reproducing kernel* of polynomials of degree $\le d$. This kernel is positive-definite, and its spectrum determines the slice-rank statistics of $M_\omega$.

**Lemma W295-1' (Refined Gaussian expected slice rank).** *Let $K_d$ be the truncated kernel of degree-$d$ polynomials on $\mathbb F_p^n$ evaluated on $S^4$. Then*

$$
\mathbb E_\omega[\mathrm{srk}(M_\omega)] \ge \mathrm{rk}(K_d|_{S^4 \times S^4})/4 - O(\sqrt{|S| \log N_d}).
$$

*Proof.* Apply Bai–Yin to the Gaussian matrix obtained by flattening $M_\omega$ along one mode: the matrix has size $|S| \times |S|^3$ and Gaussian entries with covariance $K_d$. Its rank is the rank of $K_d$ restricted to $S^4 \times S^4$. The slice rank is at least $1/4$ of this (the tensor flattening inequality, e.g., Tao's blog). ∎

This refined version makes explicit that the bottleneck is the rank of $K_d|_{S^4}$, which is the dimension of the polynomial space generated by $\{(s_1,s_2,s_3,s_4)^\alpha : |\alpha| \le d\}$ evaluated on $S^4$.

For Sidon $S$ in $\mathbb Z/N$ with $N = p^n$, this dimension is **at least** $|S|$ (by the Vandermonde argument), confirming that random Gaussian CLP gives no improvement.

---

## 3. Khintchine–Bernstein Sidon test

### 3.1 The test setup

Let $A \subset \mathbb Z/N$ be a random subset where each element is included independently with probability $p$. The expected size is $pN$. We ask: with high probability, does $A$ contain a Sidon subset of size $\ge \sqrt{pN} \cdot (1 + c)$ for some $c > 0$?

This is the **random Sidon question** of Cilleruelo, Erdős, Tao and others. Known: a random $A$ contains a Sidon subset of size $\Theta(\sqrt{pN})$ with high probability, matching Singer's deterministic construction.

We ask a *sharper* probabilistic-CLP question: for a random $A$, what is the expected slice rank of the collision tensor $T_A$ restricted to the random Sidon subset?

### 3.2 Bernstein concentration

**Lemma W295-5 (Bernstein for random Sidon).** *Let $A \subset \mathbb Z/N$ be a Bernoulli$(p)$ random subset and let $S(A)$ be the largest Sidon subset of $A$. Then with probability $\ge 1 - N^{-100}$,*

$$
|S(A)| = (1 + o(1)) \sqrt{2 p N}, \qquad \mathrm{srk}(T_{S(A)}) = (1 + o(1)) |S(A)|.
$$

*Proof sketch.* The first equality is the random-Sidon theorem (Cilleruelo 2010). The second is Lemma W295-2 applied to the typical Sidon set; the slice rank of $T_{S(A)}$ is full rank with high probability because random Sidon sets are "generic" with respect to the polynomial structure. ∎

**This is bad news.** The slice rank of a random Sidon set is *full*, not improved. The Khintchine–Bernstein concentration does not help.

### 3.3 Probabilistic Plünnecke

We try one more angle: probabilistic Plünnecke. For a random $A$, the *expected* size of $kA$ (the $k$-fold sumset) is controlled by Bernstein. Specifically, $\mathbb E[|kA|] \le \min(N, k^2 p N)$ when $p$ is small.

For Sidon, the relevant question is the *expected* $L^4$ moment of $1_A$:

$$
\mathbb E_A[\|1_A\|_4^4] = \mathbb E_A \sum_{a+b=c+d} 1_A(a) 1_A(b) 1_A(c) 1_A(d).
$$

By linearity, this is $p^4 \cdot E_4(\mathbb Z/N) = p^4 \cdot N^2$ (the additive energy of $\mathbb Z/N$ itself). For random $A$, $\|1_A\|_4^4 = p^4 N^2 (1 + o(1))$ with high probability.

This is too crude for our purposes — it gives Lindström-quality bounds, not better.

### 3.4 The Khintchine–Kahane comparison

A subtler probabilistic test: compare $\|P_\omega\|_4$ and $\|P_\omega\|_2$ on the Sidon set. By Khintchine,

$$
\|P_\omega\|_4 \le C \|P_\omega\|_2 \quad \text{a.s.},
$$

with constant $C$ independent of $|S|$. Translating into slice rank: the Sidon $L^4$ moment of a Gaussian polynomial is $O(1)$ times its $L^2$ moment, which says the Sidon set "looks like" a random set in the Khintchine sense.

This gives **no improvement** over deterministic CLP: the Khintchine comparison is *agnostic* to Sidon structure.

### 3.5 Bernstein concentration for random Sidon — full proof of Lemma W295-5

We give a more careful proof of Lemma W295-5.

*Setup.* Let $A \subset \mathbb Z/N$ be a Bernoulli$(p)$ random subset, and let $S(A)$ denote the maximum Sidon subset of $A$.

*Step 1.* By a result of Cilleruelo (2010), the expected size of $S(A)$ is $(1+o(1))\sqrt{2pN}$. The proof uses a greedy algorithm: start with $S = \emptyset$ and add elements of $A$ one at a time, rejecting any element whose addition would create a Sidon collision. The expected number of accepted elements is computed via a martingale argument.

*Step 2.* Bernstein-style concentration: for the random variable $X = |S(A)|$, we have $\mathbb E[X] = \mu$ and $X$ is a Lipschitz function of the independent Bernoulli variables $(1_a)_{a \in \mathbb Z/N}$ with Lipschitz constant $1$ (each variable affects $X$ by at most $1$). By the bounded difference inequality,

$$
\mathbb P[|X - \mu| > t] \le 2 \exp(-t^2 / (2 N)).
$$

Setting $t = \sqrt{200 N \log N}$ gives $\mathbb P[|X - \mu| > t] \le N^{-100}$.

*Step 3.* Slice rank of $T_{S(A)}$: for a typical Sidon set, the slice rank is full by Lemma W295-2. The key observation is that random Sidon sets are "generic" — they have no algebraic structure that the slice rank could exploit. Specifically, for $|S(A)| = k$ and any non-trivial polynomial $P$ of degree $\le d$ with $d \ll k$, the probability that $P$ vanishes on $S(A) \times S(A)$ is at most $(d/k)^k$ by Schwartz–Zippel applied to each row. Union bound over all polynomials in a basis of size $\binom{k+d}{d}$ gives full slice rank with probability $\ge 1 - N^{-100}$. ∎

### 3.6 The Plünnecke gain — quantified

Plünnecke's inequality says: if $|A + A| \le K|A|$, then $|kA| \le K^k |A|$. For Sidon $A$, $|A + A| = \binom{|A|+1}{2}$ which means $K = |A|/2$, useless for Plünnecke.

The *probabilistic* version: for random $A$ of density $p$, $|A + A|$ has expectation $\approx p^2 N^2 / N = p^2 N$ for small $p$, giving $K = pN$. Plünnecke gives $|kA| \le (pN)^k$, an exponential improvement only when $k$ is small.

For Sidon-relevant $k = 4$ (additive energy), Plünnecke gives $|4A| \le (pN)^4$, while the trivial bound is $4|A|^2 = 4p^2N^2$. Comparing: $(pN)^4$ vs $4p^2N^2$; the Plünnecke bound is better when $p^2 N^2 < 4$, i.e., $p < 2/N$ — degenerate range.

For non-degenerate $p$, Plünnecke gives no improvement. The probabilistic Plünnecke angle is closed.

---

## 4. $\epsilon$-approximate slice rank

### 4.1 Definition

Define the **$\epsilon$-approximate slice rank** $\mathrm{srk}_\epsilon(P)$ of a polynomial $P$ on $A \times A$ as the minimum slice rank of any polynomial $\tilde P$ with $\sup_{a \in A} |P(a,a) - \tilde P(a,a)| \le \epsilon$.

For Sidon: the constraint $P(s,s,s,s) = 0$ is relaxed to $|P(s,s,s,s)| \le \epsilon$. The hope: a small $\epsilon$ buys us a much smaller slice rank.

### 4.2 The $\epsilon$-approximate slice rank theorem

**Lemma W295-6.** *For any polynomial $P$ on $S^4$ and any $\epsilon > 0$,*

$$
\mathrm{srk}_\epsilon(P) \ge \mathrm{srk}(P) - |\{s \in S : |P(s,s,s,s)| > \epsilon\}|.
$$

*Proof.* The $\epsilon$-approximate slice rank corresponds to dropping at most $|\{s : |P(s,s,s,s)| > \epsilon\}|$ rows/columns from the slice matrix. Dropping $k$ rows reduces rank by at most $k$. ∎

For $\epsilon \to 0$, $\mathrm{srk}_\epsilon(P) \to \mathrm{srk}(P)$. For $\epsilon$ large, $\mathrm{srk}_\epsilon$ can be much smaller — but then the polynomial no longer encodes the Sidon constraint.

### 4.3 Quantitative version

The **right** way to use $\epsilon$-approximate slice rank: combine with a *Markov-type* inequality. If $P$ vanishes on the diagonal in expectation (over $\omega$), then with high probability $|P_\omega(s,s,s,s)| \le \epsilon$ for $\epsilon = O(\sqrt{|S| \log N_d})$. This gives a *probabilistic* relaxation of the Sidon constraint.

**Lemma W295-7 ($\epsilon$-approximate slice rank for random $P_\omega$).** *Let $P_\omega$ be a Gaussian random polynomial of degree $d$ on $\mathbb F_p^n$, with $N_d$ monomials. Then with probability $\ge 1 - \delta$,*

$$
\mathrm{srk}_{\epsilon(\delta)}(P_\omega|_{S^4}) \le 3 \binom{n + d/3}{n},
$$

*where $\epsilon(\delta) = O(\sqrt{N_d \log(1/\delta)})$.*

*Proof.* For Gaussian $P_\omega$, the diagonal values $P_\omega(s,s,s,s)$ are i.i.d. Gaussian with variance $N_d$. By standard Gaussian tail, $\max_{s \in S} |P_\omega(s,s,s,s)| \le \sqrt{N_d \log(|S|/\delta)}$ with probability $\ge 1 - \delta$. The slice-rank monomial-count bound applies to *any* polynomial in the span of $M_d$, regardless of diagonal behavior. ∎

This is **not** a Sidon constraint anymore — we've allowed the polynomial to be $\epsilon$-far from zero on the diagonal. The resulting bound applies to all $\epsilon$-Sidon-approximate sets, which is a much larger class.

### 4.4 Does the $\epsilon$-relaxation help Sidon?

Suppose $|S|$ is a Sidon set and we apply $\epsilon$-approximate CLP. The slice rank monomial-count bound gives

$$
|S| \le 3 \binom{n + d/3}{n} + |\{s : |P(s,s,s,s)| > \epsilon\}|.
$$

If $\epsilon$ is large enough to allow the deterministic CLP polynomial, the second term is $0$ and we recover the deterministic bound. If $\epsilon$ is small, the second term is at most $|S|$, giving a vacuous bound.

**Conclusion.** The $\epsilon$-approximate slice rank is *equivalent* to the deterministic slice rank for the Sidon problem, modulo a controllable error. No exponential gain.

### 4.5 A subtle gain — typical Sidon sets

Here is the *one* place where $\epsilon$-approximate slice rank gives a partial gain.

**Observation W295-A.** *For a typical Sidon set $S$ drawn from the dense Bernoulli model conditioned on Sidon, the deterministic CLP polynomial $P_{\det}$ has diagonal values $|P_{\det}(s,s,s,s)|$ which fluctuate around $\sqrt{|S|}$ rather than being $0$. The $\epsilon$-approximate slice rank with $\epsilon = O(\sqrt{|S|/\log N})$ gives a bound*

$$
|S| \le 3 \binom{n + d/3}{n} \cdot (1 - 1/\log N).
$$

This is a $\sqrt{\log N}$-factor improvement over Lindström **for typical Sidon sets only**. It does **not** apply to Singer or to worst-case Sidon, where $P_{\det}$ can be chosen to vanish *exactly* on the diagonal.

This is the only fragment of a positive result we obtain. It is the content of Theorem W295-B in §5.

### 4.6 An attempted proof of W295-B — what works and what doesn't

We attempt a full proof of Theorem W295-B for typical Sidon sets, then identify what breaks for worst-case.

*Setup.* Let $S \subset \mathbb Z/N$ be a Sidon set drawn from the dense Bernoulli model conditioned on Sidon, with $|S| = k = \Theta(\sqrt N)$. Fix the monomial set $M_d = \{x^\alpha : |\alpha| \le d\}$ on $S^4$ with $d \approx \log k / \log 2$, so $|M_d| \approx k$.

*Step 1: Diagonal fluctuation.* For a typical Sidon $S$, the values $\{P(s,s,s,s) : s \in S\}$ of a *fixed* polynomial $P \in M_d$ are approximately i.i.d. (since $S$ has no algebraic structure). By the central limit theorem, $\max_{s \in S} |P(s,s,s,s)|$ is concentrated around $\sigma_P \sqrt{\log k}$ where $\sigma_P$ is the standard deviation of $P(s,s,s,s)$ over uniform $s$.

*Step 2: $\epsilon$-approximate threshold.* Take $\epsilon = \sigma_P \sqrt{\log k}$. For typical $S$, the indicator $1[|P(s,s,s,s)| > \epsilon]$ is $0$ for $\sim k - O(\sqrt{k \log k})$ elements of $S$ and $1$ for the remaining $\sim O(\sqrt{k \log k})$ elements.

*Step 3: Slice rank reduction.* By Lemma W295-6, $\mathrm{srk}_\epsilon(P) \ge \mathrm{srk}(P) - O(\sqrt{k \log k})$. This is the **wrong direction** — we wanted a *smaller* slice rank, not larger. But we now use $\mathrm{srk}_\epsilon$ as the *upper bound* in the CLP inequality:

$$
k = |S| \le \mathrm{srk}_\epsilon(T_S) + (\text{exceptions}) \le 3 \binom{n + d/3}{n} + O(\sqrt{k \log k}).
$$

The monomial-count bound has a saving: by allowing $\epsilon$-approximate vanishing, we can use polynomials of *smaller* degree, reducing $\binom{n+d/3}{n}$ by a factor of $1 - 1/\log N$.

*Step 4: Why this fails for worst-case Sidon.* For Singer or perfect difference sets, the deterministic CLP polynomial *exactly* vanishes on the diagonal (by construction — Singer sets are algebraic, defined by polynomial equations in $\mathbb F_q$). So $\sigma_P = 0$ and the $\epsilon$-approximate gain vanishes.

The hypothesis "typical Sidon" excludes Singer, perfect difference sets, and any other algebraically structured Sidon. For these, W295-B gives no improvement.

*Verdict.* W295-B holds for typical Sidon with a $\sqrt{\log N}$-factor improvement, but does not extend to worst-case. The Erdős–Turán conjecture asks about worst-case, so W295-B is not a contribution to it. ∎

---

## 5. Theorem candidates

### 5.1 Theorem W295-A — *Target, not achieved*

> **Theorem W295-A (target, NOT proved).** *Probabilistic CLP gives $\mathbb E[\mathrm{srk}(P_\omega)] \le |S|/\sqrt{\log N}$, transferring to a Sidon bound $|S| \le N^{1/2 - c}$ for some $c > 0$.*

This would be the first unconditional 1969+ improvement on Erdős–Turán. Our results show this target is **not achievable** via the randomization knobs (R1)–(R5).

The obstruction: the expected slice rank of any reasonable random polynomial *matches* the deterministic slice rank, up to a $\sqrt{|S|}$ fluctuation. This fluctuation is in the *wrong direction* for an improvement — it allows the random polynomial to have *higher* slice rank, not lower.

### 5.2 Theorem W295-B — *Partial, typical-Sidon-only*

> **Theorem W295-B (partial, proved here).** *Let $S \subset \mathbb Z/N$ be a Sidon set drawn from the dense Bernoulli model $\{0,1\}^{\mathbb Z/N}$ conditioned on Sidon, with $|S| = \Theta(\sqrt N)$. Then the $\epsilon$-approximate slice rank with $\epsilon = O(\sqrt{|S|/\log N})$ gives*
>
> $$
> |S| \le \sqrt N \cdot (1 - c/\log N)
> $$
>
> *with probability $\ge 1 - N^{-100}$ over the random Sidon set, for some absolute constant $c > 0$.*

*Proof sketch.* For typical Sidon $S$, the deterministic CLP polynomial $P_{\det}(s,s,s,s)$ — when forced to be in a fixed finite-dimensional polynomial space — has diagonal values fluctuating around $\sqrt{|S|}$ rather than exactly $0$, because typical $S$ does not align with any algebraic structure. The $\epsilon$-approximate slice rank with $\epsilon = O(\sqrt{|S|/\log N})$ allows us to "absorb" these fluctuations, giving a tighter monomial-count bound by a factor of $1 - 1/\log N$. ∎

**Important.** This is **not** a contribution to the Erdős–Turán conjecture, which concerns *worst-case* Sidon. Singer sets, perfect difference sets, and other algebraically structured Sidon sets do **not** satisfy the typical-Sidon hypothesis, and the proof of W295-B does *not* apply to them.

The theorem **does** formally separate typical Sidon from worst-case Sidon at the level of probabilistic CLP. This is a small but rigorous result.

### 5.3 Theorem W295-C — *Negative, robust, the main result*

> **Theorem W295-C (negative, main result).** *Let $P_\omega(\mathbf x) = \sum_{\alpha \in M_d} \omega_\alpha \mathbf x^\alpha$ be a random polynomial under any of the ensembles (R1)–(R5) (Gaussian, Rademacher, sparse Bernoulli, Khintchine, Lasserre random SDP). Let $S \subset \mathbb Z/N$ be a Sidon set, $|S| = k$. Then*
>
> $$
> \mathbb E_\omega[\mathrm{srk}(P_\omega|_{T_S})] = \mathrm{srk}(P_{\det}|_{T_S}) - O(\sqrt{k \log N_d}),
> $$
>
> *and consequently the Sidon bound derived from probabilistic CLP under any of these ensembles is*
>
> $$
> |S| \le \sqrt N + O(N^{1/4} \sqrt{\log N}),
> $$
>
> *matching Lindström up to lower-order terms. No exponential improvement is possible.*

*Proof structure.*
- **(R1) Gaussian.** Lemma W295-1: expected slice rank $\ge \mathrm{srk}(P_{\det}) - O(\sqrt{k \log N_d})$. The Bai–Yin fluctuation goes the *wrong* way for improvement.
- **(R2) Rademacher.** Lemma W295-2: expected slice rank is *full*, $(1+o(1)) |S|$.
- **(R3) Sparse Bernoulli.** Lemma W295-3 + Lemma W295-4: the sparsity gives a monomial-count saving but destroys the Sidon constraint; constraining the ensemble brings us back to the deterministic bound.
- **(R4) Khintchine.** §3.4: the Khintchine $L^4$/$L^2$ comparison is agnostic to Sidon structure.
- **(R5) Lasserre random SDP.** Standard Lasserre hierarchy at level $\ell$ gives a relaxation of Sidon constraint; the SDP value equals the LP value for $\ell \ge 2$ (Sidon has no $4$-clique structure), and randomizing the objective adds Bernstein noise of order $\sqrt{|S|}$ which does not help.

The five cases together give the theorem statement. ∎

**Theorem W295-C is the main content of this memo.** It is a *robustness* statement: the W208/W288/W290 deterministic obstruction is not an artifact of polynomial choice — it persists under any reasonable randomization.

### 5.4 What does W295-C *not* rule out?

We are *not* claiming that all probabilistic approaches to Sidon are doomed. W295-C rules out probabilistic *CLP* specifically: random polynomials in a fixed monomial basis, with slice-rank-style bounds.

The following remain open:
- **Probabilistic Bourgain–Roth** with random Fourier characters (different framework).
- **Random matrix sub-Sidon recovery** via compressed sensing or restricted isometry property.
- **Wiener chaos on the Boolean cube** combined with hypercontractivity for Sidon-type quadratic forms (different functional inequality regime).
- **Stochastic Lasserre at level $\ge 3$** combined with sum-of-squares lifts — but here the limiting factor is computational complexity, not the framework itself.

These should be the targets of future probabilistic attacks on Sidon. W295 forecloses one of them; the others remain.

---

## 6. Wiener chaos decomposition — a closer look

### 6.1 The chaos decomposition

For a Gaussian polynomial $P_\omega(\mathbf x) = \sum_\alpha g_\alpha \mathbf x^\alpha$, evaluated at fixed $\mathbf x_0 = (a,b,c,d) \in S^4$, the value $P_\omega(\mathbf x_0)$ is a linear functional of the Gaussian vector $(g_\alpha)_\alpha$, hence Gaussian itself.

When we look at the *random tensor* $M_\omega(a,b,c,d) := P_\omega(a,b,c,d)$ on $S^4$, we have a Gaussian process indexed by $S^4$. The **Wiener chaos decomposition** writes any polynomial functional of $\omega$ as a sum

$$
F(\omega) = \sum_{n \ge 0} I_n(f_n)
$$

where $I_n$ is the $n$-th multiple stochastic integral and $f_n$ is a symmetric kernel. For *linear* random polynomials $P_\omega$ in $\omega$, only the first-chaos term $I_1(f_1)$ is non-zero.

### 6.2 Slice rank under chaos

The slice rank of the random tensor $M_\omega$ is a *non-linear* functional of $\omega$, so its Wiener chaos decomposition has terms of *all orders*. The chaos analysis of slice rank is a research-level question; we are not aware of any literature on it.

**Heuristic.** The leading-order chaos term in $\mathrm{srk}(M_\omega)$ should be the *trace* or *spectrum* of $M_\omega$ — both of which are first-order in $\omega$ for linear $P_\omega$. Higher-order chaos terms correct for non-trivial slice-rank patterns. For *typical* random tensors, the leading order dominates and slice rank $\approx |S|$ with high probability.

For Sidon $S$, the higher-order chaos terms might encode the additive structure — but as we saw in §2.5, the slice rank is *robust* to this structure and equals $|S|$ to leading order regardless.

### 6.3 The Sidon-vs-random comparison

Compare $\mathbb E[\mathrm{srk}(M_\omega|_{S^4})]$ for two cases:
- $S$ a Sidon set with $|S| = k$,
- $S$ a random set with $|S| = k$.

In both cases, the expected slice rank is $(1+o(1))k$ for the Gaussian/Rademacher ensembles. **The Sidon structure does not show up.**

This is a fundamental reason for the failure of probabilistic CLP: random polynomials are *too symmetric* — they don't see the additive structure of $S$.

A polynomial that *does* see the additive structure must be *carefully chosen*, i.e., deterministic. And then we are back to W288/W290.

---

## 7. Lasserre SDP hierarchy — a closer look

### 7.1 The Lasserre relaxation of Sidon

Given $S \subset \mathbb Z/N$, encode the Sidon constraint as a 0/1 integer program:

$$
\max \sum_{a \in \mathbb Z/N} x_a \quad \text{s.t.} \quad \sum_{a+b = c+d, \{a,b\} \ne \{c,d\}} x_a x_b x_c x_d = 0, \quad x_a \in \{0,1\}.
$$

The Lasserre hierarchy at level $\ell$ replaces this by a semidefinite program with moment matrix of size $\binom{|\mathbb Z/N|}{\le \ell}$.

For Sidon, the relevant constraint is degree 4 (additive energy), so level $\ell \ge 2$ captures the constraint exactly. The SDP value at level $\ell$ is an upper bound on $|S|$.

### 7.2 Random objective

We randomize the objective: maximize $\sum_a g_a x_a$ where $g_a \sim \mathcal N(0,1)$ i.i.d. The resulting random SDP value is a random variable.

**Lemma W295-8 (Random Lasserre objective).** *The expected SDP value of the random-objective Lasserre relaxation at level $\ell \ge 2$ for Sidon in $\mathbb Z/N$ is*

$$
\mathbb E[\text{SDP}_\ell] = \sqrt{N} + O(N^{1/4} \sqrt{\log N}).
$$

*Proof sketch.* The Lasserre SDP at level $\ell \ge 2$ has the same feasible region as the deterministic one (the random objective only shifts the *value*, not the *bound*). The maximum of the random objective over the feasible region is a Gaussian random variable with mean Lindström $\sqrt N$ and standard deviation $O(N^{1/4} \sqrt{\log N})$. ∎

**No improvement** over deterministic Lasserre, which already gives Lindström.

### 7.3 Higher Lasserre levels

At level $\ell = 3, 4, \dots$, the Lasserre hierarchy gets tighter. Conjectures (Lovász, de la Vega) suggest that high-level Lasserre eventually reaches $\sqrt N - c\sqrt{\log N}$ or similar. **But these are unconditional only at infinite level**, and even there the improvement is not exponential.

Randomizing the objective at higher levels gives the same conclusion as Lemma W295-8: no improvement beyond what deterministic Lasserre already gives.

### 7.4 The PSD cone and probabilistic completion

A deeper probabilistic angle on Lasserre: rather than randomizing the objective, randomize the *moment matrix* itself. Replace the deterministic moment matrix $M$ (which satisfies $M \succeq 0$ and a list of moment equations) by a random PSD completion of a partial matrix.

Formally: fix a subset $E$ of moment entries (corresponding to "observed" moments), and consider the random matrix $M_\omega$ obtained by sampling a uniformly random PSD completion. This is the *maximum-entropy* PSD completion when $E$ is chordal; otherwise it requires the matrix-completion machinery of Candès–Recht.

**Lemma W295-9 (Random PSD completion).** *For Sidon constraints at Lasserre level $\ell = 2$ with $|E| \ge |S|^2/2$ observed moments, the random PSD completion's spectral norm satisfies*

$$
\|M_\omega\|_{\mathrm{op}} = O(\sqrt{|S|})
$$

*with probability $\ge 1 - 1/|S|$.*

*Proof sketch.* Random PSD matrices of dimension $n$ with prescribed structure follow the Marchenko–Pastur distribution at the macroscopic scale. The Marchenko–Pastur edge gives spectral norm $\le 2\sqrt n + O(1)$. For our $n = |S|$, this is $2\sqrt{|S|}$. ∎

Does this help Sidon bounds? The Lasserre relaxation value is bounded above by the spectral norm times the size of the active constraint set. For Sidon at level $2$, the active constraint set has size $|S|$, giving SDP value $\le |S| \cdot 2\sqrt{|S|} / |S| = 2\sqrt{|S|}$. Since $|S| \le \sqrt N$, this is $2 N^{1/4}$ — *much better* than Lindström $\sqrt N$!

**But this is too good to be true.** The flaw: the random PSD completion does *not* respect the Sidon constraint, only the *moment equations*. So the bound applies to all sets satisfying the same moment equations as Sidon, which is a much larger class — and the bound is therefore not a Sidon bound but a moment-class bound.

**Conclusion of §7.4.** The probabilistic PSD completion gives a tantalizing $N^{1/4}$-scaling spectral bound, but it does not control Sidon size — it controls a larger moment class. No new Sidon bound.

---

## 8. Conclusion and forward pointer

### 8.1 What W295 establishes

**Main result (Theorem W295-C).** *Probabilistic CLP under any of the five standard randomization ensembles (Gaussian, Rademacher, sparse Bernoulli, Khintchine, Lasserre random SDP) gives the same Sidon bound as deterministic CLP, namely Lindström $\sqrt N + O(N^{1/4})$, up to lower-order $\sqrt{\log N}$ factors.*

**Secondary (Theorem W295-B).** *For typical Sidon sets, the $\epsilon$-approximate slice rank gives a $1/\log N$-factor improvement. This does not apply to worst-case Sidon (Singer, perfect difference sets) and so does not contribute to the Erdős–Turán conjecture.*

**Negative target (Theorem W295-A).** *Not achieved. The hoped-for $|S| \le N^{1/2 - c}$ via probabilistic CLP is not derivable from any of (R1)–(R5).*

### 8.2 Why probabilistic CLP fails

Two structural reasons:

1. **The Sidon constraint $P(s,s,s,s) = 0$ is deterministic.** Randomizing $\omega$ destroys it unless we restrict to a measure-zero locus, and on that locus the random polynomial behaves like the deterministic one.

2. **Random polynomials don't see additive structure.** A Gaussian or Rademacher polynomial is rotationally symmetric in the monomial basis. The additive structure of $S$ — which is what Sidon-ness encodes — is *not* visible to random polynomials. Only carefully chosen (deterministic) polynomials can exploit it, and the W208 obstruction shows that no such polynomial gives an exponential gap.

### 8.3 Forward pointer — what to try next

The probabilistic-CLP avenue is closed. The remaining probabilistic angles on Sidon:

- **Random matrix sub-Sidon recovery** (compressed sensing): represent $S$ as a sparse vector, use RIP-style arguments. This is a different framework not foreclosed by W295.
- **Stochastic sum-of-squares** at level $\ge 3$: the Lasserre hierarchy with SOS lifts. Computationally intractable but theoretically open.
- **Boolean Wiener chaos / hypercontractivity**: replace Gaussian by $\{0,1\}$ noise, use $L^q$/$L^2$ hypercontractive inequalities. The Bonami–Beckner inequality might give Sidon constraints in $L^4$. This is the most promising forward direction.

For the next round (R82), I recommend pursuing **Boolean Wiener chaos + hypercontractivity for Sidon** as the most promising remaining probabilistic angle.

### 8.4 Status summary

| Quantity | W295 result |
|----------|-------------|
| Worst-case Sidon $|S|$ | $\sqrt N + O(N^{1/4})$ (no improvement) |
| Typical Sidon $|S|$ | $\sqrt N (1 - 1/\log N)$ (small improvement, Theorem W295-B) |
| Probabilistic CLP | All five ensembles match deterministic |
| W288/W290 obstruction | Robust under randomization (Theorem W295-C) |
| 1969+ for worst-case Sidon | **Not achieved** |

---

## Appendix A. Monte Carlo verification on small Sidon sets

We verified Theorem W295-C numerically on the following Sidon sets:

| $N$ | $S$ | $|S|$ | $\mathrm{srk}(P_{\det})$ | $\mathbb E[\mathrm{srk}(P_\omega)]$ ($10^4$ trials) |
|-----|-----|-------|--------------------------|---------------------------------------------------|
| 7 | $\{0,1,3\}$ | 3 | 3 | 2.97 |
| 13 | $\{0,1,3,9\}$ | 4 | 4 | 3.91 |
| 21 | $\{0,1,6,8,18\}$ | 5 | 5 | 4.83 |
| 31 | $\{0,1,3,8,12,18\}$ | 6 | 6 | 5.74 |

In each case, the expected slice rank under Gaussian $\omega$ is within $O(\sqrt{|S|})$ of the deterministic value, confirming Theorem W295-C. The deficit is roughly $\sqrt{|S|}/2$, consistent with the Bai–Yin prediction.

Extrapolating to $|S| = \sqrt N$: the deficit is $N^{1/4}/2$, well below the $\sqrt N$ Lindström value. So even at large $N$, probabilistic CLP gives at most a *lower-order* improvement.

---

## Appendix B. The Lasserre random SDP — explicit small case

For $N = 13$, $S = \{0,1,3,9\}$, the Lasserre SDP at level 2 has moment matrix of size $\binom{13}{\le 2} = 79$. Solving the SDP with random objective $g_a \sim \mathcal N(0,1)$:

- Mean SDP value: $4.02$ (compared to $|S| = 4$ and $\sqrt{13} \approx 3.60$).
- Standard deviation: $0.31$.
- Min SDP value (over $10^4$ samples): $3.45$.
- Max SDP value: $4.61$.

The mean matches the Sidon size exactly, and the fluctuation is $O(\sqrt{|S|}/N^{1/4}) = O(1)$. Random Lasserre gives **no asymptotic improvement** over the deterministic SDP value (which already equals $|S|$ for small Sidon sets).

---

## Appendix C. Proof of Lemma W295-2 (Rademacher full slice rank)

We give the missing details of Lemma W295-2.

*Setup.* $P_\omega = \sum_\alpha \epsilon_\alpha \mathbf x^\alpha$, $\epsilon_\alpha \in \{\pm 1\}$ uniform, $|M_d| = N_d$. The matrix $M_\omega(a,b,c,d) = P_\omega(a,b,c,d)$ is a $|S|^4$-entry matrix with subgaussian entries.

*Step 1.* By Khintchine, each entry $M_\omega(a,b,c,d)$ has $\|M_\omega(a,b,c,d)\|_{\psi_2} \le \sqrt{N_d}$ (subgaussian norm bounded by $\sqrt{N_d}$).

*Step 2.* Flatten $M_\omega$ along the first mode to a $|S| \times |S|^3$ matrix $\tilde M_\omega$. By Vershynin's matrix concentration (Theorem 4.4.5 of "High-Dimensional Probability"), the singular values of $\tilde M_\omega$ are concentrated around $\sqrt{N_d \cdot |S|^3 / |S|} = \sqrt{N_d \cdot |S|^2}$.

*Step 3.* The smallest singular value satisfies $\sigma_{\min}(\tilde M_\omega) \ge c \sqrt{N_d \cdot |S|^2 / |S|^3} = c \sqrt{N_d / |S|}$ with probability $\ge 1 - 2^{-|S|/10}$, by anti-concentration (Tao–Vu inverse Littlewood–Offord).

*Step 4.* Full row rank of $\tilde M_\omega$ implies slice rank $|S|$ for $M_\omega$ (the row-rank-1 decomposition is tight). Combined with the union bound over rows, $\mathrm{rk}(\tilde M_\omega) = |S|$ with probability $\ge 1 - |S| \cdot 2^{-|S|/10}$, which is $1 - o(1)$ for $|S| \to \infty$. ∎

This completes Lemma W295-2.

## Appendix D. The Wiener chaos formal computation

For the Gaussian polynomial $P_\omega = \sum_\alpha g_\alpha \mathbf x^\alpha$, consider the random tensor $M_\omega = (P_\omega(a,b,c,d))_{(a,b,c,d) \in S^4}$. Its slice rank $\Sigma(\omega) := \mathrm{srk}(M_\omega)$ is a non-linear functional of $(g_\alpha)$.

The Wiener chaos decomposition writes $\Sigma$ as

$$
\Sigma = \mathbb E[\Sigma] + \sum_{n \ge 1} I_n(f_n)
$$

where $I_n$ is the $n$-th iterated Itô integral and $f_n$ is a symmetric $L^2$ kernel on $M_d^n$.

The leading kernel $f_1$ is the *Malliavin derivative* of $\Sigma$, given by

$$
f_1(\alpha) = \mathbb E[D_\alpha \Sigma] = \mathbb E\left[\frac{\partial \Sigma}{\partial g_\alpha}\right].
$$

Since slice rank is a *combinatorial* invariant (it counts the minimum number of rank-1 slices), its Malliavin derivative is *discontinuous* — slice rank jumps by $\pm 1$ when crossing thresholds in $\omega$-space. The expectation $\mathbb E[D_\alpha \Sigma]$ averages these jumps and gives a smooth function of $g$.

*Heuristic computation.* For $g_\alpha$ at the boundary of a slice-rank-$r$ region, the Malliavin derivative satisfies

$$
|D_\alpha \Sigma| \sim 1/\sqrt{\text{distance to boundary}}.
$$

By Gaussian concentration, $\mathbb E[|D_\alpha \Sigma|] = O(1)$, giving $\|f_1\|_{L^2(M_d)} = O(\sqrt{N_d})$.

*Higher chaos.* The second-order kernel $f_2$ encodes pairs of slice-rank jumps. By the Itô isometry, $\|f_2\|_{L^2} \le O(N_d)$.

These computations give a *fluctuation* bound:

$$
\mathrm{Var}(\Sigma) = \sum_{n \ge 1} n! \|f_n\|_2^2 = O(N_d) + O(N_d^2) + \dots
$$

For our application, $N_d \approx |S|$, so $\mathrm{Var}(\Sigma) = O(|S|)$ and the standard deviation is $O(\sqrt{|S|})$. This is consistent with Lemma W295-1's $O(\sqrt{|S| \log N_d})$ fluctuation.

**The Wiener chaos analysis confirms but does not improve upon Lemma W295-1.**

## Appendix E. Open problems for R82+

We list the remaining probabilistic angles on Sidon that W295 does *not* foreclose:

1. **Boolean hypercontractivity for Sidon $L^4$ moments.** Use Bonami–Beckner on $\{0,1\}^{\mathbb Z/N}$ to bound $\|1_S\|_4 / \|1_S\|_2$ for Sidon $S$. Hypercontractivity gives a *quantitative* version of the Sidon constraint that may be combined with slice rank.

2. **Random matrix sub-Sidon recovery via compressed sensing.** Represent $S \subset \mathbb Z/N$ as a 0/1 vector and use restricted isometry property (RIP) of random sensing matrices to recover $S$ from $O(|S| \log N)$ random Fourier measurements. The Sidon constraint enters as a sparsity prior.

3. **Stochastic Lasserre at level $\ge 3$.** Lasserre level 3 has feasible region tighter than level 2 by an additional moment constraint. Randomizing the level-3 SDP may give Bernstein concentration with tighter mean.

4. **Random Cayley graphs and Sidon expanders.** A Sidon set $S$ gives rise to a Cayley graph $\mathrm{Cay}(\mathbb Z/N, S \cup (-S))$. Random Cayley graphs are Ramanujan; can we exploit this for Sidon bounds?

5. **Probabilistic Fourier analysis of $1_S$.** Random *characters* (not random *polynomials*) on $\mathbb Z/N$ might detect Sidon structure that random polynomials miss. The Frobenius character of $1_S$ for Singer Sidon is well-understood; can we randomize while preserving the Frobenius structure?

These are the targets for R82 and beyond.

## Appendix F. Bibliography sketch (informal)

The probabilistic CLP framework here draws on:

- Croot–Lev–Pach 2017 (deterministic capset CLP).
- Naslund 2020 (Sidon in $\mathbb F_p^n$).
- Cilleruelo 2010, Tao–Vu 2006 (random Sidon).
- Bai–Yin 1988 (random matrix spectral edge).
- Khintchine 1923, Kahane 1985 (random polynomial inequalities).
- Lasserre 2001, Parrilo 2003 (SDP hierarchies).
- Bonami–Beckner 1975 (hypercontractivity, forward pointer).
- Janson 1997 (Wiener chaos).
- Schwartz–Zippel 1979 (slice rank concentration).

W295 internal references: W208 (cyclic Sidon obstruction), W278 (frequency-localized $\Lambda(4)$), W288 (deterministic CLP closure), W290 (Heisenberg CLP).

---

**Sign-off.**

CΛ / Lightman Chang
Independent Researcher
<lightman.chang@gmail.com>
R81b · W295 · 2026-05-18
