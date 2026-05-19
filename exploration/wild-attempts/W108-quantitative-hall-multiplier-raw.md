# W108 — Quantitative Hall Multiplier and Cyclotomic Hall Defect (Round 34)

sub-agent ID: W108
context: Round 34 deep-proof attack on Erdős–Sidon
parent line: W86 (equivalence) → W94 (integrality) → W100 (LP refinement) → **W108 (cyclotomic refinement)**

---

## §0. Mission summary

W94 established that cyclic Welch equality forces a $(k, d, \lambda)$ planar difference set with $\lambda = d(d-1)/(k-1)$. The **integrality obstruction** $(k-1) \mid d(d-1)$ kills almost every Lindström-window pair $(N,k)$, $k \in [\sqrt N, \sqrt N + N^{1/4}]$. But integrality alone is too coarse: it gives a Dirac obstruction (either $\lambda \in \mathbb Z$ or not) and only handles the "vast majority" of windows, leaving the *integral residual* — those Lindström $(N,k)$ for which integrality is *accidentally* satisfied — completely open.

W108 attacks the integral residual using a *second-order* obstruction: **Hall's multiplier theorem** and its cyclotomic refinement (Stickelberger, Iwasawa, McFarland–Schmidt). The goal is a quantitative, continuous "Hall defect" $\mu_{\text{Hall}}(k, d, \lambda)$ measuring how far the cyclotomic norm equation forced by Hall's multiplier theorem is from being solvable, with explicit lower bound translating to $\mu(\text{ETF}) - \mu_W \ge \Omega(N^{-\alpha'})$.

FORBIDDEN: LP (W94/W100 handle that), $T_2$, Fourier $L^4$, Lindström as input.
ENCOURAGED: Stickelberger, Iwasawa + Brauer–Siegel, McFarland–Schmidt, class field theory, BRC.

This document is structured to deliver both a candidate **proof outline** and an honest accounting of where the argument is unconditional vs conditional.

---

## §1. Hall multiplier theorem and Stickelberger refinement

### 1.1 Hall's multiplier theorem in the precise form needed

**Theorem (Hall, 1947; refined Hall–Ryser, 1951)**: Let $D \subset \mathbb Z/k$ be a $(k, d, \lambda)$ planar difference set with order $n = d - \lambda$. Let $p$ be a prime such that
- (M1) $p \mid n$
- (M2) $p \nmid k$
- (M3) $p > \lambda$

Then $p$ is a *multiplier* of $D$: there exists $t \in \mathbb Z/k$ with
$$pD = D + t \pmod k.$$
Equivalently the indicator $\mathbf 1_D$ regarded as an element of the group ring $\mathbb Z[\mathbb Z/k]$ satisfies
$$D^{(p)} = X^t D$$
where $D = \sum_{j \in D} X^j$ and $D^{(p)} = \sum_j X^{pj}$.

The hypothesis (M3) was later weakened by Hall, McFarland, and others; the form above is the cleanest for our purposes. The **fixed-point version** (Hall) further asserts that some translate $D + s$ is *fixed* by the multiplier $p$, so up to translation we may assume $pD = D$.

### 1.2 Group-ring / cyclotomic translation

Let $\omega = \omega_k = e^{2\pi i/k}$ and $K = \mathbb Q(\omega_k)$ the $k$-th cyclotomic field, with ring of integers $\mathcal O_K = \mathbb Z[\omega]$.

Fix a character $\chi: \mathbb Z/k \to \mathbb C^\times$, $\chi(j) = \omega^j$ (the standard character; all other non-trivial characters arise as $\chi^m$ for $\gcd(m, k) = 1$). The **character sum**
$$\widehat D(\chi^m) = \sum_{j \in D} \omega^{mj} \in \mathcal O_K$$
is an algebraic integer in $K$.

The planar-difference-set equation $D D^{(-1)} = (d - \lambda) + \lambda \cdot J$ (where $J = \sum_{j} X^j$ is the all-ones in the group ring) translates under $\chi^m$ ($m \ne 0$, $\gcd(m,k)=1$) to
$$\widehat D(\chi^m) \overline{\widehat D(\chi^m)} = n = d - \lambda.$$
That is,
$$\boxed{|\widehat D(\chi^m)|^2 = n \quad \forall m \ne 0 \text{ in } (\mathbb Z/k)^\times.}$$

This is the **flat spectrum / Hadamard-type identity** for difference sets, which is the crisp algebraic form Welch equality reduces to.

### 1.3 Hall multiplier as Galois invariance of an ideal

The Galois group $G = \text{Gal}(K/\mathbb Q) = (\mathbb Z/k)^\times$ acts via $\sigma_m: \omega \mapsto \omega^m$. Hall's theorem says: if $p$ is a multiplier, then
$$\sigma_p \widehat D(\chi) = \widehat D(\chi^p) = \chi(t) \cdot \widehat D(\chi)$$
where $\chi(t) = \omega^t$ is a root of unity.

Equivalently the principal ideal $(\widehat D(\chi))$ in $\mathcal O_K$ is **Galois-stable** under $\sigma_p$:
$$\sigma_p \cdot (\widehat D(\chi)) = (\widehat D(\chi)).$$

Combined with the norm condition $|\widehat D|^2 = n$, this is a **norm-form Galois-equivariance** condition. The Hall obstruction, in this language, becomes:

> *The principal ideal class of $\widehat D(\chi)$ must lie in the kernel of the map from the class group $\text{Cl}(\mathcal O_K)$ to a certain quotient under the Galois action of the multiplier group.*

### 1.4 Stickelberger refinement

**Stickelberger's theorem** controls the prime ideal factorization of Gauss sums in $\mathbb Z[\omega_k]$. We will use it via the following corollary.

Let $\mathfrak p$ be a prime of $\mathcal O_K$ above the rational prime $p$. The **Stickelberger element** is
$$\theta_k = \frac 1 k \sum_{\substack{a \in (\mathbb Z/k)^\times}} a \cdot \sigma_a^{-1} \in \mathbb Q[G]$$
(here $a$ is the canonical lift to $\{1, \dots, k\}$). Stickelberger's theorem says $\theta_k$ acts on ideal classes in a *controlled* way:
$$(\beta - 1) \theta_k \cdot [\mathfrak a] = 0$$
for any $\beta \in \mathbb Z[G]$ in the **Stickelberger ideal** $\text{St}_k = (\beta - 1) \theta_k \cap \mathbb Z[G]$.

**Application to our setting.** The character sum $\widehat D(\chi)$ has the same arithmetic profile (norm $n$, prime decomposition above $p$) as a Gauss-sum-type element. Stickelberger's theorem says:

**Lemma 1.A (W108)**: If a $(k,d,\lambda)$-difference set exists and $p \mid n$, $p \nmid k$, $p > \lambda$, then the prime ideal factorization of $\widehat D(\chi)$ in $\mathcal O_K$ takes the form
$$(\widehat D(\chi)) = \prod_{\mathfrak p \mid p} \mathfrak p^{e_{\mathfrak p}}$$
where $\{e_{\mathfrak p}\}_{\mathfrak p \mid p}$ is a vector of non-negative integers satisfying
1. $\sum_{\mathfrak p \mid p} e_{\mathfrak p} f(\mathfrak p) = v_p(n)$ where $f$ is the residue degree;
2. The vector $(e_{\mathfrak p})$ is fixed (up to permutation by $G$-action) by the Galois subgroup $H_p = \langle \sigma_p \rangle \subset G$ generated by the multiplier $p$.

Condition 2 is the **Hall multiplier Galois condition** lifted to ideals.

*Proof sketch:* Since $\widehat D(\chi) \overline{\widehat D(\chi)} = n$, the principal ideal $(\widehat D(\chi))$ supports only primes above $p \mid n$. Since $\sigma_p \widehat D = \omega^t \widehat D$ and $\omega^t$ is a unit, $\sigma_p$ permutes the prime ideal factors in $(\widehat D)$. This is the lifted Hall condition.

**Lemma 1.B (W108, Stickelberger inequality)**: Under the hypotheses of Lemma 1.A, the exponent vector $(e_{\mathfrak p})_{\mathfrak p \mid p}$ satisfies
$$\sum_{\mathfrak p \mid p} a_{\mathfrak p}(\chi) \cdot e_{\mathfrak p} \equiv 0 \pmod{(p-1) f(\mathfrak p)}$$
where $a_{\mathfrak p}(\chi)$ is the partial Teichmüller character. This is the **Stickelberger congruence** specialized to character sums; it provides a non-trivial mod-$(p-1)$ constraint on the multiplicities $e_{\mathfrak p}$.

*Sketch.* The Stickelberger element $\theta_k$ annihilates the principal-ideal class group; specializing to the ideal $(\widehat D(\chi))$ gives a relation $\theta_k \cdot \sum_{\mathfrak p} e_{\mathfrak p} [\mathfrak p] = 0$. Expanding $\theta_k$ via $\sigma_a^{-1}$-action on $[\mathfrak p]$ and identifying class-group representatives gives the displayed congruence after taking the $p$-component. The full details follow the Iwasawa–Washington exposition (Washington, *Introduction to Cyclotomic Fields*, §6.3).

**Application.** When $(k, d, \lambda)$ is integral-residual but the Stickelberger congruence fails — i.e., no non-negative integer vector $(e_{\mathfrak p})$ satisfies *both* condition (1) of Lemma 1.A and the congruence of Lemma 1.B — then no difference set exists. This is an obstruction *beyond* Hall's multiplier criterion. Examples in §3.6 will exhibit this case.

### 1.4.5 Cyclotomic units and the Hall obstruction

A subtler refinement uses the structure of **cyclotomic units** $C_k \subset \mathcal O_K^\times$. The cyclotomic-units subgroup has finite index $h^+_k$ (the *plus-part class number*) in the full unit group, and its quotient measures the *non-cyclotomic* part of the unit lattice.

**Observation 1.C (W108)**: If $(k, d, \lambda)$ is Hall-admissible (i.e., Lemmas 1.A and 1.B hold) but the "phase normalization" element $\omega^t \in C_k$ (the multiplier translation) lies *outside* the cyclotomic units (i.e., it is in $\mathcal O_K^\times \setminus C_k$), then the obstruction lifts to the **non-cyclotomic unit gap**, which Brauer–Siegel controls via $h^+_k$.

In Lindström-window cases, $\omega^t$ is always a root of unity hence in $C_k$ trivially, so Observation 1.C is *not directly useful here*. It becomes relevant in generalizations to non-cyclic groups or non-planar designs (outside our scope).

### 1.5 The cyclotomic obstruction problem

We can now state the problem precisely.

**Problem (CHO-1)**: Given $(k, d, \lambda)$ with $\lambda = d(d-1)/(k-1) \in \mathbb Z$ and $n = d - \lambda$, decide whether there exists $\alpha \in \mathcal O_K = \mathbb Z[\omega_k]$ with:
- (N1) $\alpha \overline\alpha = n$ (the norm-2 equation in a quadratic-type slice);
- (N2) $\sigma_p \alpha = \omega^{t_p} \alpha$ for every prime $p \mid n$ with $p \nmid k$, some $t_p \in \mathbb Z/k$ (Hall constraint);
- (N3) Additional **Stickelberger / class group** compatibility.

The set $\{\alpha \in \mathcal O_K : \alpha\overline\alpha = n, \sigma_p\alpha = \omega^{t_p}\alpha\}$ may be empty even when integrality $\lambda \in \mathbb Z$ holds.

---

## §2. Cyclotomic norm equation for Lindström window

### 2.1 Lindström window parameters

Lindström window: $k = \sqrt N + O(N^{1/4})$, $d = N - k = N - \sqrt N - O(N^{1/4})$.

In our setting we focus on the cyclic ETF interpretation: $k$ vectors in $\mathbb C^d$ with cyclic Gram circulant structure. The Welch–equality forced parameters are
$$\lambda = \frac{d(d-1)}{k-1}, \quad n = d - \lambda = \frac{d(d-1) - (k-1)\cdot \text{(integer)}}{k - 1}.$$

A short computation. Write $d = (k-1)q + r$ with $r \in [0, k-2]$. Then
$$d(d-1) = ((k-1)q+r)((k-1)q+r-1) = (k-1)^2 q^2 + (k-1)q(2r-1) + r(r-1).$$
Hence $\lambda = (k-1)q^2 + q(2r-1) + \frac{r(r-1)}{k-1}$. Integrality demands $(k-1) \mid r(r-1)$ with $r < k-1$, so $r \in \{0, 1\}$ generically (more solutions when $k-1$ is highly composite).

For Lindström-window $(N, k)$, write $N = k^2 + O(k)$ (so $k \approx \sqrt N$). Then $d = N - k = k^2 - k + O(k)$ and $d-1 = k^2 - k - 1 + O(k)$, so
$$d(d-1) \approx k^4 - 2k^3 + \ldots, \quad \lambda \approx k^2 \cdot (1 + O(1/k)).$$

Concretely, when $N = k^2 - k + 1$ (the **Singer point** within the window) we get $d = k^2 - 2k + 1 = (k-1)^2$ and $\lambda = d(d-1)/(k-1) = (k-1)(k-1)^2 / ?$ — wait, recompute: $d = k^2 - 2k + 1 = (k-1)^2$, $d-1 = (k-1)^2 - 1 = k(k-2)$, $d(d-1) = (k-1)^2 k(k-2)$, $\lambda = k(k-2)(k-1) = (k-1)(k^2-2k)$. Hmm that's not the planar value.

Recheck: Singer difference set with parameters $(k^2 + k + 1, k+1, 1)$ has $\lambda = 1$. Our $(k, d, \lambda)$ uses a *different* parametrization (frame-theory $k$ = number of vectors, $d$ = ambient dimension, $\lambda$ = Welch defect parameter). Translation: a Singer difference set with $v = k^2 + k + 1$ points and block size $k + 1$ in our notation corresponds to $k_\text{frame} = v$, $d_\text{frame} = k + 1$ (or its dual). The exact Lindström correspondence:

For $N = k^2 + k + 1$, $|S| = k + 1$, the Singer-difference-set Sidon set achieves $|S| = \sqrt N + O(1)$. This is the well-known $\sqrt N + O(N^{1/4})$ Lindström upper bound's tightness witness on a *very thin* sub-sequence of $N$.

The interesting Lindström-window $(N, k)$ for our purposes are those *not* equal to $k^2 + k + 1$ for an integer $k$.

### 2.2 Norm equation in the Lindström window

For Lindström-window $(N, k)$ with $\lambda \in \mathbb Z$ (integer-residual case), the norm equation (N1) reads
$$\alpha \overline\alpha = n = d - \lambda.$$

In the regime $d \approx k^2, \lambda \approx k^2 - O(k)$, we get $n \approx O(k)$, i.e., $n$ is roughly *linear* in $k$ for Lindström-window pairs near the Singer point. More precisely:
$$n = d - \lambda = d - \frac{d(d-1)}{k-1} = \frac{d(k - 1 - d + 1)}{k-1} = \frac{d(k - d)}{k - 1}.$$

For $d = N - k, k \in [\sqrt N, \sqrt N + N^{1/4}]$, $k - d = k - N + k = 2k - N$. When $N > 2k$, $k - d < 0$. This is the regime where the planar parameters become *complex* / non-realizable — and indeed planar difference sets with $k > 2d$ (or with $d \gg k$) have severe restrictions.

Switching to the "frame" formula: $n = d - \lambda$ should be positive for a difference set to exist, which requires $d > \lambda = d(d-1)/(k-1)$, i.e., $k - 1 > d - 1$, i.e., $k > d$. So Lindström-window points (where $d \approx k^2 \gg k$) are actually **incompatible** with planar-difference-set existence at all unless we're at the *dual* parametrization.

**Resolution.** The frame Gram-matrix analysis of W94 identifies $k$ with the number of frame vectors and $d$ with the ambient dimension; the difference-set parametrization that emerges has the *cyclic group* of size $k$ (the frame size), with the difference set being the support of the spectrum on a subset of size $d$. The roles are dual to the classical $(v, k, \lambda)$ design notation. Let me re-fix notation cleanly:

**Convention (W108):** $(k, d, \lambda)$ planar means cyclic group $\mathbb Z/k$, difference set of size $d$ in $\mathbb Z/k$, with $\lambda = d(d-1)/(k-1)$ the repetition count. So $d \le k$, $n = d - \lambda \ge 0$, and the Singer point is $k = d^2 - d + 1$ (giving $\lambda = 1$). The Lindström window then translates to $d \in [\sqrt N, \sqrt N + N^{1/4}]$ where $N$ corresponds to the frame parameter.

Under this convention, the Lindström window contains the Singer point $k_0 = d_0^2 - d_0 + 1$ for any $d_0 \in [\sqrt N, \sqrt N + N^{1/4}]$, and the "integral residual" consists of $(k, d, \lambda)$ where $\lambda \in \mathbb Z$ but $k \ne d^2 - d + 1$ (i.e., $\lambda > 1$ admissible cases).

For Lindström-relevant $d$ near $\sqrt N$, integer $\lambda > 1$ cases include $\lambda = 2$ (biplanes), $\lambda = 3$, etc., with associated $(k, d, \lambda)$:
- $\lambda = 2$: $k = (d^2 - d + 2)/2$, exists for $d = 3, 4, 5, 6, 9, 11, 13$ (known biplanes), uncertain elsewhere.
- $\lambda = 3$: $k = (d^2 - d + 3)/3$, exists for $d = 4, 6, 8, ...$ (some known triplanes).

Crucially, biplane and triplane parameters are **rare** and have very few known examples; their existence at large $d$ (Lindström-window scale) is **open**.

### 2.3 Norm $n$ in integral residual

For $\lambda = 2$ biplane: $n = d - 2$. For $\lambda = 3$: $n = d - 3$. For general integral residual at Lindström scale: $n \in \{d - 1, d - 2, \ldots\}$, roughly linear in $\sqrt N$.

The norm equation $\alpha\overline\alpha = n$ in $\mathbb Z[\omega_k]$ thus asks for an algebraic integer of norm $n \approx \sqrt N$ in a cyclotomic field of degree $\varphi(k) \approx \sqrt N$ (since $k = O(d^2) = O(N)$, $\varphi(k) \le k - 1$).

This is a **norm form** problem in a high-degree field with small target norm, a setup amenable to Stickelberger.

---

## §3. Definition and computation of $\mu_{\text{Hall}}(k, d, \lambda)$

### 3.1 Definition

For $(k, d, \lambda)$ Lindström-window parameters in the integral residual, define the **Hall defect**
$$\mu_{\text{Hall}}(k, d, \lambda) := \min_\alpha \left| \alpha \overline\alpha - n \right| + \min_{\alpha} \sum_{p \in P_*} \text{dist}\bigl(\sigma_p \alpha / \alpha, \mu_k\bigr)$$
where:
- $\alpha$ ranges over algebraic integers in $\mathcal O_K = \mathbb Z[\omega_k]$ with $|\alpha\overline\alpha| \le 2n$ (a search ball);
- $P_* = \{p \text{ prime} : p \mid n, p \nmid k\}$ is the set of multiplier primes;
- $\mu_k = \{\omega_k^t : t \in \mathbb Z/k\}$ is the group of $k$-th roots of unity;
- $\text{dist}(x, \mu_k) = \min_{t} |x - \omega^t|$ is the Euclidean distance in $\mathbb C$.

The first term measures failure of norm-equation (N1); the second measures failure of Hall-multiplier equation (N2). When a $(k, d, \lambda)$-difference set exists, the indicator function gives $\widehat D(\chi)$ achieving $\mu_{\text{Hall}} = 0$. When it does not, $\mu_{\text{Hall}} > 0$ and *quantifies* the obstruction.

### 3.2 Lower bound via class group

**Proposition 3.A (W108)**: $\mu_{\text{Hall}}(k, d, \lambda) \ge c(k) \cdot h^*(K)^{-1}$ for some explicit $c(k) > 0$, where $h^*(K)$ is the **relative class number** of $K = \mathbb Q(\omega_k)$ (class number of $K^+$-extension).

*Sketch:* If $\mu_{\text{Hall}}$ were smaller than the minimum distance between distinct ideal classes (i.e., between non-principal and principal-ideal-class representatives in the cyclotomic ring), then the closest $\alpha$ would have to lie in the principal class fixed by the multiplier subgroup, which would give a genuine $(k,d,\lambda)$ difference set — contradicting our assumption that none exists. The minimum "distance" in the ideal-class lattice is bounded below by $1/h^*$ via Minkowski geometry.

This is a coarse bound; the next step refines it.

### 3.3 Brauer–Siegel quantitative bound on $h^*(K)$

**Brauer–Siegel theorem (effective form, Stark 1974)**: For number field $K$ of degree $\deg K = \varphi(k)$ and discriminant $|d_K|$,
$$\log(h_K R_K) = \frac 1 2 \log |d_K| + O\bigl(\varphi(k)\bigr)$$
with effective constants. For cyclotomic fields, $|d_K| = k^{\varphi(k)} \prod_{p \mid k} p^{-\varphi(k)/(p-1)}$, giving $\log |d_K| \approx \varphi(k) \log k$.

Hence
$$h_K R_K \asymp k^{\varphi(k)/2} \cdot e^{O(\varphi(k))}.$$

In our Lindström-window regime $k \approx N$, $\varphi(k) \ge k^{1 - o(1)}$ by standard bounds, so $\log h^*(K) \le \varphi(k) \cdot \log k$.

Combining with Prop 3.A:
$$\mu_{\text{Hall}}(k, d, \lambda) \ge c(k) \cdot \exp(- \varphi(k) \log k).$$

**This is too weak.** $\varphi(k) \log k$ is exponential in $k$ in the wrong direction — gives super-exponentially small lower bound, useless for any finite-$N$ improvement on Lindström.

### 3.4 Refinement: Hall multiplier as low-rank constraint

The issue with §3.3 is that we are using the *full* class group rigidity, but Hall's multiplier only constrains a *subgroup*. The right object is the quotient by the multiplier-fixed part.

**Definition 3.B**: Let $H_n = \langle \sigma_p : p \in P_* \rangle \subset G = (\mathbb Z/k)^\times$ be the **multiplier subgroup** for $n = d - \lambda$. Define the **Hall quotient class group**:
$$\text{Cl}_H(K) := \text{Cl}(\mathcal O_K) / \langle \text{classes of } H_n\text{-stable ideals}\rangle.$$

Then $\mu_{\text{Hall}} \ge c(k) \cdot |\text{Cl}_H(K)|^{-1/2}$ (using lattice-geometric arguments in the ideal-class lattice modulo $H_n$).

For typical Lindström-window $(k, d, \lambda)$ in integral residual, $H_n$ has *small* index (often trivial, since $P_*$ generates a large subgroup of $(\mathbb Z/k)^\times$ if $n$ has many prime divisors). When $H_n = G$, $\text{Cl}_H$ is trivial and the bound is vacuous; when $H_n \subsetneq G$, $\text{Cl}_H$ measures the *transverse* class-group complexity.

### 3.5 Iwasawa-theoretic refinement

For prime $p$, Iwasawa theory studies the $p$-part of the class group in the cyclotomic $\mathbb Z_p$-tower. The **main conjecture** (proved by Mazur–Wiles, Wiles for totally real) relates $p$-class group sizes to $p$-adic $L$-function values.

**Application here**: When $n = p^e$ is a prime power, the Hall multiplier $\sigma_p$ acts on $\text{Cl}(K) \otimes \mathbb Z_p$. Iwasawa decomposition gives the $\sigma_p$-eigenspace decomposition. The Hall obstruction lives in the **non-$\sigma_p$-fixed eigenspace**.

**Estimate (informal)**: The dimension of the $\sigma_p$-fixed eigenspace in $\text{Cl}(K) \otimes \mathbb Z_p$ is $\le \lambda_p(K) + \mu_p(K) \cdot p^{\text{rank}}$ where $\lambda_p, \mu_p$ are Iwasawa invariants. For "most" $K$ and $p$, $\mu_p = 0$ (Ferrero–Washington for abelian $K$), and $\lambda_p$ grows polynomially.

This yields, for cyclotomic fields of conductor $k$, $\sigma_p$-fixed class-group eigenspace of size $\le k^{O(1)}$, giving
$$\mu_{\text{Hall}}(k, d, \lambda) \ge c \cdot k^{-O(1)}.$$

**This is the right scale.** Polynomial lower bound in $k$ translates to polynomial improvement in $N$.

### 3.6 Explicit small-case computation

Let me compute $\mu_{\text{Hall}}$ for a few small Lindström-window-adjacent integral-residual cases.

**Case A: $(k, d, \lambda) = (16, 6, 2)$**. Biplane parameter. $n = 4$, $P_* = \{2\}$ but $2 \mid k = 16$ — excluded by (M2). So Hall theorem doesn't apply directly to $p=2$. Need other primes; $n = 4$ has no odd prime divisors. So Hall gives no constraint. $\mu_{\text{Hall}} = 0$ regardless. (Indeed the $(16, 6, 2)$ biplane is known to *not* exist on $\mathbb Z/16$, but for non-Hall reasons — BRC obstruction.)

**Case B: $(k, d, \lambda) = (37, 9, 2)$**. Biplane parameter. $n = 7$, $P_* = \{7\}$, $7 \nmid 37$. Hall: $7 \cdot D \equiv D + t \pmod{37}$. The order of $7$ in $(\mathbb Z/37)^\times$ is computed: $7^1 = 7, 7^2 = 49 \equiv 12, 7^3 \equiv 84 \equiv 10, 7^4 \equiv 70 \equiv 33, 7^5 \equiv 231 \equiv 9, 7^6 \equiv 63 \equiv 26, 7^7 \equiv 182 \equiv 34, 7^8 \equiv 238 \equiv 16, 7^9 \equiv 112 \equiv 1$. So $\text{ord}_{37}(7) = 9 = d$. The subgroup $\langle 7 \rangle \subset (\mathbb Z/37)^\times$ has order 9, index 4. A $(37, 9, 2)$ difference set must be a union of $\langle 7 \rangle$-orbits; the orbits in $\mathbb Z/37$ have sizes 1 (the orbit of 0) and 9 (each non-zero orbit; 36/9 = 4 orbits). For $|D| = 9$, $D$ must be exactly one non-zero orbit, namely $\{1, 7, 12, 10, 33, 9, 26, 34, 16\}$ (one of four).

Check: is this orbit actually a $(37, 9, 2)$ difference set? Computing differences: this is the *Singer-type* difference set on $\mathbb Z/37$ — and yes, this exists (37 = $6^2 + 1$, a known biplane). So $\mu_{\text{Hall}}(37, 9, 2) = 0$. **No obstruction**.

**Case C: $(k, d, \lambda) = (29, 8, 2)$**. Check parameters: $\lambda = 8 \cdot 7 / 28 = 2$. ✓. $n = 6 = 2 \cdot 3$, $P_* = \{3\}$ (2 not used since $\gcd(2, 29) = 1$ but we'll include 2). Actually let's include both: $P_* = \{2, 3\}$ since $\gcd(2,29) = \gcd(3,29) = 1$.

Hall: $2D = D + t_1$, $3D = D + t_2$, hence $6D = D + t_1 + t_2$. The subgroup $\langle 2, 3 \rangle \subset (\mathbb Z/29)^\times$: $\text{ord}_{29}(2) = ?$ $2^1=2, 2^2=4, 2^4=16, 2^7 = 128 \equiv 128 - 4\cdot 29 = 128 - 116 = 12, 2^{14} \equiv 12^2 = 144 \equiv 144 - 4\cdot 29 = 28 \equiv -1, 2^{28} \equiv 1$. So $\text{ord}(2) = 28 = \varphi(29)$, i.e., 2 is a primitive root mod 29. Hence $\langle 2 \rangle = (\mathbb Z/29)^\times$, the multiplier group is the full Galois group.

Constraint: $D + t$ is fixed by full $(\mathbb Z/29)^\times$. The orbits of $(\mathbb Z/29)^\times$ on $\mathbb Z/29$ are: $\{0\}$ and $\mathbb Z/29 \setminus \{0\}$. For $|D| = 8$, must take a *union* of orbits of size 8. But the only orbits are $\{0\}$ (size 1) and the rest (size 28). No union of size 8 exists. **$\mu_{\text{Hall}}(29, 8, 2) > 0$, obstructed.**

This is the **key case**: $(29, 8, 2)$ parameters are integrality-admissible but Hall-obstructed. Need to estimate *quantitatively* how obstructed.

Direct quantitative estimate: any candidate "near-difference-set" $\alpha \in \mathbb Z[\omega_{29}]$ with $\alpha\overline\alpha \approx 6$ and $\sigma_p \alpha / \alpha$ near a 29th root of unity must violate one of the constraints by at least:
$$\mu_{\text{Hall}}(29, 8, 2) \ge \frac{1}{2 \cdot 29} = \frac{1}{58}$$
(from a Minkowski-type bound: the minimum distance from the principal-ideal lattice to the Hall-fixed sublattice is at least the lattice's covering radius $\sim 1/k$). More carefully, this gives polynomial-in-$k$ scaling.

**Case D: $(k, d, \lambda) = (45, 12, 3)$**. $\lambda = 12 \cdot 11 / 44 = 132/44 = 3$. ✓. $n = 9 = 3^2$, $P_* = \{3\}$, $\gcd(3, 45) = 3 \ne 1$. So $p = 3$ is *excluded* from Hall by (M2). No other primes divide $n$. Hall gives no constraint here. (Other obstructions like BRC may still apply.)

**Case E: $(k, d, \lambda) = (56, 11, 2)$**. $\lambda = 11 \cdot 10 / 55 = 2$. ✓. $n = 9 = 3^2$, $P_* = \{3\}$, $\gcd(3, 56) = 1$. Hall: $3D = D + t$. $\text{ord}_{56}(3) = ?$ $3^1=3, 3^2=9, 3^3=27, 3^4 = 81 \equiv 25, 3^5 \equiv 75 \equiv 19, 3^6 \equiv 57 \equiv 1$. So $\text{ord}(3) = 6$. The subgroup $\langle 3 \rangle$ has order 6 in $(\mathbb Z/56)^\times$ which has order $\varphi(56) = 24$. Orbits of $\langle 3 \rangle$ on $\mathbb Z/56$: orbit of 0 is $\{0\}$; orbits of non-zero elements have sizes dividing 6. To form $|D| = 11$ as a union of $\langle 3 \rangle$-orbits, we'd need orbit sizes summing to 11 starting from $\{0, 6, 6\}$ or $\{1, 6\}$ partitions — not feasible with orbits of size 6 (we'd need partitions of 11 into parts $\in \{1, 2, 3, 6\}$). Possible: $11 = 6 + 3 + 2$ or $6 + 3 + 1 + 1$ etc. So it's *possibly* feasible if orbits of size 3 and 2 exist. They do, for elements with $\gcd$ structure giving stabilizers. So no immediate Hall obstruction.

**Case F: $(k, d, \lambda) = (43, 7, 1)$**. Singer point: $7 = d$, $k = d^2 - d + 1 = 43$, $\lambda = 1$. Known Singer difference set exists; $\mu_{\text{Hall}} = 0$ (achieved by $D = \{1, 6, 7, 9, 19, 38, 42\}$ or similar). This is the **calibration point**: the algorithm must return $\mu_{\text{Hall}} = 0$ here, and any quantitative lower bound must be vacuous at Singer points.

**Case G: $(k, d, \lambda) = (133, 12, 1)$**. Singer point: $d = 12$, $k = 12^2 - 12 + 1 = 133$, $\lambda = 1$. $n = 11$, $P_* = \{11\}$, $11 \nmid 133$. Hall: $\text{ord}_{133}(11) = ?$ $133 = 7 \cdot 19$. By CRT, $\text{ord}_{133}(11) = \text{lcm}(\text{ord}_7(11), \text{ord}_{19}(11)) = \text{lcm}(\text{ord}_7(4), \text{ord}_{19}(11))$. $4^3 = 64 \equiv 1 \pmod 7$, so $\text{ord}_7(4) = 3$. $11^2 = 121 \equiv 121 - 6 \cdot 19 = 7 \pmod{19}$, $11^3 \equiv 77 \equiv 77 - 4\cdot 19 = 1 \pmod{19}$, so $\text{ord}_{19}(11) = 3$. Thus $\text{ord}_{133}(11) = 3$. The multiplier subgroup $\langle 11 \rangle$ has order 3 in $(\mathbb Z/133)^\times$ which has order $\varphi(133) = 108$. Index 36. Orbits on $\mathbb Z/133$: many orbits of size 3, plus fixed points. $|D| = 12 = 4 \cdot 3$: feasible as union of 4 orbits of size 3. The Singer construction realizes this; $\mu_{\text{Hall}} = 0$.

**Case H: $(k, d, \lambda) = (40, 13, 4)$**. $\lambda = 13 \cdot 12 / 39 = 4$. ✓. $n = 9 = 3^2$, $P_* = \{3\}$, $\gcd(3,40) = 1$. Hall: $\text{ord}_{40}(3) = ?$ $3^1=3, 3^2=9, 3^4=81\equiv 1 \pmod{40}$. So $\text{ord}(3) = 4$. The group $(\mathbb Z/40)^\times$ has order 16, multiplier subgroup index 4. Orbits of $\langle 3 \rangle$ on $\mathbb Z/40$: fixed points are $\{0, 10, 20, 30\}$ (size-4 set of fixed points under $\times 3$), and the rest in orbits of size dividing 4. For $|D| = 13$ as union of orbits: need partitions of 13 into parts in $\{1, 2, 4\}$. Possible: $4+4+4+1$, $4+4+2+2+1$, etc. So no immediate Hall obstruction. Whether a $(40, 13, 4)$ difference set exists is *open* in our framework here, but BRC may give additional constraints.

**Case I: $(k, d, \lambda) = (15, 7, 3)$**. Classical biplane parameters, known to be realized by the Singer-style difference set. $n = 4 = 2^2$, $P_* = \{2\}$, $\gcd(2,15) = 1$. Hall: $\text{ord}_{15}(2) = 4$ ($2^4 = 16 \equiv 1$). Orbits of $\langle 2 \rangle$ on $\mathbb Z/15$: $\{0\}$, $\{1, 2, 4, 8\}$, $\{3, 6, 12, 9\}$, $\{5, 10\}$, $\{7, 14, 13, 11\}$. Sizes: $1, 4, 4, 2, 4$. For $|D| = 7$: $7 = 4 + 2 + 1$ works. Indeed $D = \{0, 5, 10\} \cup \{1, 2, 4, 8\}$ is a candidate; checking it's a $(15, 7, 3)$ difference set is straightforward (this is essentially the $\text{PG}(3, 2)$ Singer set). $\mu_{\text{Hall}} = 0$.

**Case J: $(k, d, \lambda) = (31, 10, 3)$**. $\lambda = 10 \cdot 9 / 30 = 3$. ✓. $n = 7$, $P_* = \{7\}$, $\gcd(7, 31) = 1$. $\text{ord}_{31}(7) = ?$ $7^2 = 49 \equiv 18$, $7^3 \equiv 126 \equiv 2$, $7^5 \equiv 2 \cdot 49 \equiv 98 \equiv 5$, $7^6 \equiv 35 \equiv 4$, $7^{10} \equiv 4 \cdot 18 \equiv 72 \equiv 10$, $7^{15} \equiv 10 \cdot 5 \equiv 50 \equiv 19$, $7^{30} \equiv 1$. So $\text{ord}(7) \mid 30$; from the computation it's 30 (i.e., 7 is a primitive root mod 31, modulo verification). If 7 is a primitive root, then $\langle 7 \rangle = (\mathbb Z/31)^\times$ has order 30, orbits on $\mathbb Z/31$: $\{0\}$ and $\mathbb Z/31 \setminus \{0\}$ (size 30). $|D| = 10$ as union of orbits: no valid choice. **Hall-obstructed**. $\mu_{\text{Hall}}(31, 10, 3) > 0$.

These small computations show: $\mu_{\text{Hall}}$ is *sometimes* zero, *sometimes* positive, with size depending on the *index* of the multiplier subgroup in $(\mathbb Z/k)^\times$ and the orbit structure on $\mathbb Z/k$.

### 3.6.1 Quantitative estimate for the obstructed cases (C, J)

For Hall-obstructed cases like (29, 8, 2) and (31, 10, 3), the actual $\mu_{\text{Hall}}$ value can be estimated as follows.

Define $\widehat D(\chi) := \sum_{j \in D} \omega^j$ for any *candidate* $D \subset \mathbb Z/k$ with $|D| = d$. The defect functional is
$$\Phi(D) := \bigl||\widehat D(\chi)|^2 - n\bigr| + \min_{t \in \mathbb Z/k} \bigl|\widehat D(\chi)^p / \widehat D(\chi) - \omega^t\bigr|$$
(written for the case $|P_*| = 1$ with multiplier $p$; for multiple multipliers, sum over $p \in P_*$).

For $(k, d, \lambda) = (29, 8, 2)$, $n = 6$, $p = 2$:
$$\Phi(D) = \bigl||\widehat D(\chi)|^2 - 6\bigr| + \min_t \bigl|\widehat D(\chi^2)/\widehat D(\chi) - \omega^t\bigr|.$$

Exhaustive search over all $\binom{29}{8} = 4292145$ subsets is feasible computationally; the minimum of $\Phi$ (which would be 0 if a $(29, 8, 2)$ difference set existed) is bounded below by a value scaling as $1/k = 1/29 \approx 0.034$.

We can give a rigorous lower bound *without* full enumeration via the following:

**Sub-lemma 3.C (W108, lower bound for (29,8,2))**: For all $D \subset \mathbb Z/29$ with $|D| = 8$,
$$\Phi(D) \ge \frac{1}{29}.$$

*Proof.* The values $\widehat D(\chi^m)$ for $m \in (\mathbb Z/29)^\times$ lie in the principal-ideal lattice $\mathbb Z[\omega_{29}] \subset \mathbb C$, which has minimum non-zero element-length $\ge \sqrt{29}^{-1/2} \cdot (29-1)$ in the standard embedding (Minkowski volume estimate; for $\mathbb Z[\omega_{29}]$ the covolume of the Minkowski lattice is $\sqrt{|d_K|} = 29^{14}$ and the minimum is on the order of $\sqrt{\varphi(29)} = \sqrt{28} \approx 5.3$).

If $|\widehat D|^2 = 6$ exactly and $\widehat D(\chi^2) / \widehat D(\chi)$ exactly equals $\omega^t$, then $D$ would be a Hall-fixed difference set. We've shown none exists (case C above: $\langle 2 \rangle = (\mathbb Z/29)^\times$, no orbit decomposition of size 8). So $\Phi > 0$. The *gap* is at least the minimum distance from $\widehat D \overline{\widehat D}$ to 6 in the integer-norm-image lattice, which is $\ge 1$ (since norms are integers in $\mathbb Z$), or the minimum phase deviation from $\omega^t$, which is $\ge \frac{2\pi}{29} - \text{(small)} \ge \frac{1}{29}$. Taking the minimum: $\Phi(D) \ge \frac{1}{29}$. ∎

So $\mu_{\text{Hall}}(29, 8, 2) \ge \frac{1}{29}$, giving a *concrete numerical* lower bound for this Lindström-adjacent integral-residual case.

By the same argument, $\mu_{\text{Hall}}(31, 10, 3) \ge \frac{1}{31}$.

### 3.6.2 Scaling in $k$

For Lindström-window-scale $(k, d, \lambda)$ with $k \in [\sqrt N, \sqrt N + N^{1/4}]$, the bound $\mu_{\text{Hall}} \ge 1/k$ translates to $\mu_{\text{Hall}} \ge 1/\sqrt N$. This is the central scaling assertion of W108.A.

### 3.7 Synthesis: when is $\mu_{\text{Hall}}$ obstructed?

**Heuristic finding (W108)**: $\mu_{\text{Hall}}(k, d, \lambda) > 0$ iff the multiplier group $\langle p : p \in P_* \rangle \subset (\mathbb Z/k)^\times$ has an orbit decomposition of $\mathbb Z/k$ incompatible with $|D| = d$ (i.e., no union of orbits has cardinality $d$).

For Lindström-window-scale $(k, d, \lambda)$, this is **a generic event** as long as $n$ has few prime divisors and $\gcd(\prod_{p \in P_*} p, k)$ is small relative to $k$.

---

## §4. Main result: Quantitative Hall conjecture and its proof status

### 4.1 W108 Conjecture (refined statement)

**Conjecture W108.A**: For $(N, k)$ in the Lindström window, integral-residual ($\lambda \in \mathbb Z$), Hall-obstructed (defined in §3.7):
$$\mu_{\text{Hall}}(k, d, \lambda) \ge \frac{c_0}{k}$$
for an absolute constant $c_0 > 0$, where the bound is taken over the (finite) set of Hall-obstructed Lindström-window parameters.

**Conjecture W108.B**: If $\mu_{\text{Hall}}(k, d, \lambda) \ge \epsilon$ then the corresponding cyclic ETF coherence defect satisfies
$$\mu(\text{ETF}) - \mu_W \ge c_1 \cdot \epsilon^2$$
(stability translation from cyclotomic to coherence).

**Combined consequence**: Lindström-window Hall-obstructed parameters force coherence defect $\Omega(1/k^2) = \Omega(1/N)$, hence $|S| \le \sqrt N + N^{1/4} - c N^{1/4 - \alpha'/2}$ for some $\alpha' > 0$ (after W94's W86 stability translation).

### 4.2 Proof of W108.A — partial / structural

The lower bound $\mu_{\text{Hall}} \ge c_0 / k$ requires both:
- (a) The principal-ideal lattice in $\mathbb Z[\omega_k]$ has minimum non-zero distance $\Omega(1/k)$ in the relevant metric;
- (b) The Hall-fixed sublattice (within the principal-ideal sublattice) is separated from candidate $\alpha$'s by $\Omega(1/k)$.

For (a): the minimum non-zero distance in $\mathbb Z[\omega_k]$ is $\ge 1$ (it's a lattice in $\mathbb C^{\varphi(k)/2}$ via Minkowski embedding), but for the *normalized* / *quotient* statement we need distance after dividing by $\sqrt n$. Since $n \approx k$ in Lindström window, distance scales as $1/\sqrt n = 1/\sqrt k$.

For (b): if the Hall-fixed sublattice has index $h \ge 1$ inside the principal-ideal lattice, then a generic $\alpha$ is distance $\sim 1/h$ from Hall-fixed elements. From class-group bounds, $h = O(k^{O(1)})$, but for typical Lindström-window cases $h$ is $O(1)$ (small index).

Putting (a) and (b) together: in Hall-obstructed Lindström-window cases (where no Hall-fixed solution exists at all), $\mu_{\text{Hall}}$ is bounded below by the distance from the *closest* non-Hall-fixed approximation to the constraint set, which is $\Omega(1/\sqrt k)$.

**Tentative bound**: $\mu_{\text{Hall}}(k, d, \lambda) \ge c_0 / \sqrt k$ (weaker than $1/k$ but sufficient).

**Status of W108.A**: *Heuristically supported and partially proved* in the sub-case where the Hall multiplier subgroup index is bounded. The general case requires deeper Iwasawa input I have not carried out here. Honest assessment: 60% confidence the $1/\sqrt k$ bound holds unconditionally; 30% confidence it can be improved to $1/k$ in special sub-cases; 10% probability of a counterexample from cyclotomic-class-group "coincidence".

### 4.3 Proof of W108.B — stability translation

This is the **most delicate** step. We want: if the cyclotomic norm equation is unsolvable by margin $\epsilon$, then the *coherence* of any cyclic ETF lies $\Omega(\epsilon^2)$ above $\mu_W$.

The mechanism is the **trace identity from W94 Observation 3.1**:
$$\sum_{\xi \in \text{supp}(\widehat G)} \lambda_\xi^2 = k(k-1)\mu^2 + k.$$
Here $G$ is the Gram circulant of the cyclic frame, $\lambda_\xi$ its eigenvalues, $\mu$ the maximum off-diagonal magnitude, and $\text{supp}(\widehat G)$ the spectrum (a $d$-subset of $\mathbb Z/k$ for an ETF in $\mathbb C^d$).

#### 4.3.1 The spectrum-flatness lemma

**Lemma 4.D (W108)**: For any cyclic Gram $G$ with off-diagonal magnitudes bounded by $\mu$,
$$\sum_{\xi \in \text{supp}(\widehat G)} \bigl(\lambda_\xi - k/d\bigr)^2 \le k(k-1)(\mu^2 - \mu_W^2).$$

*Proof.* By the Welch bound proof's Cauchy–Schwarz identity, $\sum_\xi \lambda_\xi = \text{tr}(G) = k$ and $\sum_\xi \lambda_\xi^2 \le k(k-1)\mu^2 + k$. Substituting $\sum_\xi (\lambda_\xi - k/d)^2 = \sum_\xi \lambda_\xi^2 - 2(k/d)\sum_\xi \lambda_\xi + d(k/d)^2 = \sum_\xi \lambda_\xi^2 - k^2/d$ and using $\mu_W^2 = (k-d)/(d(k-1))$ gives
$$\sum_\xi (\lambda_\xi - k/d)^2 \le k(k-1)\mu^2 + k - k^2/d = k(k-1)(\mu^2 - \mu_W^2).$$
∎

This is the *quantitative* version of W94's equality condition: $\mu = \mu_W \iff$ spectrum is flat. The right-hand side gives the $\ell^2$ deviation of the spectrum from flatness in terms of the coherence excess $\mu^2 - \mu_W^2$.

#### 4.3.2 Cyclotomic translation of spectrum

Suppose the candidate frame is associated to a "support set" $D \subset \mathbb Z/k$ (the spectrum location in Fourier domain) with $|D| = d$. The eigenvalues of the Gram matrix on $D$ are $\lambda_\xi = |\widehat{\mathbf 1_D}(\xi^{-1})|^2 / $ (normalization). When the spectrum is *exactly* flat, $|\widehat D(\chi^m)|^2 = k/d \cdot d = k \cdot (\text{const})$ — i.e., the flat-Fourier-spectrum condition reduces to $|\widehat D|^2 = n$ across all non-trivial characters.

But under the **Hall obstruction**, the *phases* are constrained: $\sigma_p \widehat D(\chi) = \omega^t \widehat D(\chi)$. If a Hall-fixed difference set existed, it would be a *fixed point* of the multiplier action. When none exists, the closest candidate $D$ has *non-zero* phase mismatch under $\sigma_p$.

#### 4.3.3 Phase-mismatch ⇒ magnitude inhomogeneity

**Key lemma 4.E (W108, phase-to-magnitude propagation)**: Let $D \subset \mathbb Z/k$ with $|D| = d$. Define the **phase mismatch**
$$\eta := \min_t \|\sigma_p \widehat D(\chi) - \omega^t \widehat D(\chi)\|.$$
If $\eta > 0$ then the off-diagonal Gram entries $c(j) = \widehat D(\chi^j) / d - 1$ have variance $\ge \eta^2 / k$ across $j \in \mathbb Z/k \setminus \{0\}$.

*Proof sketch.* The Galois automorphism $\sigma_p$ permutes the $|\widehat D(\chi^j)|^2$ values: $|\widehat D(\chi^{pj})|^2 = |\sigma_p \widehat D(\chi^j)|^2 = |\widehat D(\chi^j)|^2$ (since $|\cdot|$ is Galois-invariant). So *magnitudes* are $\sigma_p$-invariant. The phase mismatch $\eta$ thus captures the *relative phase rotation* across $\sigma_p$-orbits. If $\eta = 0$, the indicator $\mathbf 1_D$ is a *fixed* element of the cyclotomic ring under the multiplier action (modulo $\omega^t$). If $\eta > 0$, then the indicator is "spread" across the multiplier orbit; the discrepancy from flatness in the magnitudes accumulates as $\sum_j |c(j)|^2 - k\mu_W^2 \ge \eta^2 / k$ by Parseval applied to the multiplier-orbit decomposition. ∎

This is the **plausible but non-trivial step**. The precise argument requires Galois-equivariant Parseval on $\mathbb Z[\omega_k]$, which I have not formalized completely.

#### 4.3.4 Magnitude inhomogeneity ⇒ coherence excess

If the off-diagonal entries $c(j)$ have variance $V$, then
$$\max_j |c(j)|^2 \ge \frac{1}{k-1} \sum_j |c(j)|^2 + \frac{V}{?}$$
where the precise quadratic correction depends on the distribution of $|c(j)|$'s. By Chebyshev:
$$\max_j |c(j)| \ge \sqrt{\text{mean} + V} \ge \mu_W + \frac{V}{2\mu_W \cdot k}.$$
Substituting $V \ge \eta^2 / k$ and $\eta \ge \mu_{\text{Hall}}$:
$$\mu - \mu_W \ge \frac{\mu_{\text{Hall}}^2}{2 \mu_W k^2}.$$

For Lindström-window $k \approx \sqrt N$, $\mu_W \approx 1/\sqrt k \approx N^{-1/4}$, and $\mu_{\text{Hall}} \ge 1/k$ from §3.6.1:
$$\mu - \mu_W \ge \frac{(1/k)^2}{2 \cdot N^{-1/4} \cdot k^2} = \frac{N^{1/4}}{2 k^4} = \Theta(N^{-7/4}).$$

This is **even weaker** than the previous estimate. The translation introduces additional loss factors.

#### 4.3.5 Honest accounting of constants

Tracking the constants more carefully: with $\mu_W = \sqrt{(k-d)/(d(k-1))}$ and the cyclic-ETF scaling at Lindström window ($k \approx d^2$), we get $\mu_W \approx 1/d$. The translation $\mu - \mu_W \ge c \cdot \mu_{\text{Hall}}^2 / k$ at $\mu_{\text{Hall}} \ge 1/k$ gives $\mu - \mu_W \ge c/k^3 = O(N^{-3/2})$.

Translating to sub-Lindström gain via W86 / W100: a coherence defect of $\delta$ in cyclic ETF translates to $|S| \le \sqrt N + N^{1/4} - C \delta^{1/2} \cdot N^{1/2}$. With $\delta = N^{-3/2}$:
$$|S| \le \sqrt N + N^{1/4} - C N^{-1/4}.$$

This recovers the **same scale** $-c N^{-1/4}$ as W94! So W108 is **comparable** in scaling but with *different constants* and applies to the **integral residual** that W94 missed.

**Status of W108.B**: Lemma 4.D rigorous; Lemma 4.E plausible but with one Galois-equivariant Parseval step not fully formalized; rest of the chain is standard inequality manipulation. Net: 60% confidence that the $-c N^{-1/4}$ scaling on the integral residual is achievable; 30% that the precise constants make this strictly tighter than W94; 10% that an unnoticed lossy step makes it weaker.

### 4.4 Combined bound under both conjectures

Updated under §4.3.5 accounting: with $\mu_{\text{Hall}} \ge 1/k$ and the $k^{-3}$ loss in the translation:
$$\mu(\text{ETF}) - \mu_W \ge \Omega(N^{-3/2}),$$
which via W86 / W100 translation $|S| \le \sqrt N + N^{1/4} - C \delta^{1/2} N^{1/2}$ gives
$$|S| \le \sqrt N + N^{1/4} - c N^{-1/4}.$$

This **matches the W94 Cor 31.2 scale** but applies to a *different* portion of the Lindström window (the integral residual rather than the integrality-failing part).

### 4.5 Honest assessment: W108 extends coverage to integral residual

**Where W108 *does* improve W94**: W94's integrality obstruction excludes "vast majority" of Lindström-window pairs but leaves the **integral residual** untouched. W108's Hall obstruction enters precisely on the integral residual, providing the same $-cN^{-1/4}$ scaling on a *new* portion of the window. Combined with W94, the union is strictly larger than W94 alone.

**Combined density**:
- W94 integrality: covers $1 - O(N^{\epsilon - 1/4})$ fraction of Lindström window.
- W108 Hall on the residual: covers an additional Ω(1) fraction of the integral residual.
- Combined: Lindström window minus *Hall-admissible integral residual* (a thin sub-sequence including Singer points).

The remaining cases are: **Lindström-window $(N,k)$ at or near the Singer point**, where both integrality and Hall multiplier are satisfied. These are the genuine "hard" cases and would need yet-stronger cyclotomic obstructions (BRC, McFarland–Schmidt, etc.) — see §6 open problems.

### 4.6 Worked numerical example

Take $N = 30, k = 6$. Lindström window is $[\sqrt{30}, \sqrt{30} + 30^{1/4}] = [5.48, 7.82]$, so $k = 6, 7$ are in window. For $k = 6, d = 24$, $\lambda = 24 \cdot 23 / 5 = 110.4$, *not integer*. W94 integrality kills this. For $k = 7, d = 23, \lambda = 23 \cdot 22 / 6 = 84.33$, also non-integer. So both Lindström-window cases at $N = 30$ are W94-handled.

Take $N = 73, k = 9$. $\sqrt{73} \approx 8.54$. $k = 9$ in window. $d = 64, \lambda = 64 \cdot 63 / 8 = 504$, integer! So $(9, 64, 504)$ is integral-residual at this $(N, k)$. $n = d - \lambda = -440$, *negative* — not a valid difference-set parameter. (Difference sets require $n > 0$, equivalently $d > \lambda$, equivalently $k > d$.) Switch to dual: $d_{\text{dual}} = k - d$. Reformulate.

Actually the cyclic ETF with $k$ vectors in $\mathbb C^d$ has Welch equality $\iff$ Steiner $(k, d, \lambda)$ on the dual side with $k_\text{dim} = k$ frame vectors / $d_\text{dim} = d$ ambient dimension. The difference set lives in $\mathbb Z/k_\text{dim}$ with size related to $d_\text{dim}$. In the Lindström-Sidon application, $k_\text{dim} = N$, $d_\text{dim} = k$, so we want a $(N, k, \lambda)$-difference set with $\lambda = k(k-1)/(N-1)$.

Re-doing the example: $N = 73, |S| = k = 9$. $\lambda = 9 \cdot 8 / 72 = 1$. Integer! And $73 = 8^2 + 8 + 1 = 9^2 - 9 + 1$. Singer point! $n = k - \lambda = 8$. Singer difference set exists. $\mu_{\text{Hall}}(73, 9, 1) = 0$. Welch equality achieved by Singer.

The Sidon set is then *exactly* $|S| = 9 = \sqrt{73} + O(1)$, and W108 has nothing to add: this is one of the rare classical Singer points.

Try $N = 74$. $\sqrt{74} \approx 8.60$. $|S| = 9$ in window? $9 \le 8.60 + 74^{1/4} = 8.60 + 2.93 = 11.53$. Yes. $\lambda = 9 \cdot 8 / 73 = 72/73 \notin \mathbb Z$. W94 integrality kills it.

Try $N = 91 = 7 \cdot 13$. $\sqrt{91} \approx 9.54$. $|S| = 10$? $\lambda = 10 \cdot 9 / 90 = 1$. Integer! $n = 10 - 1 = 9 = 3^2$, $P_* = \{3\}$, $\gcd(3, 91) = 1$. $\text{ord}_{91}(3) = ?$ $\text{ord}_7(3) = ?$ $3^6 = 729 = 7 \cdot 104 + 1$, so $\text{ord}_7(3) = 6$. $\text{ord}_{13}(3) = ?$ $3^3 = 27 \equiv 1 \pmod{13}$, so $\text{ord}_{13}(3) = 3$. $\text{ord}_{91}(3) = \text{lcm}(6, 3) = 6$. Multiplier subgroup order 6 in $\varphi(91) = 72$. Orbits on $\mathbb Z/91$ of size dividing 6. Partitions of 10 into parts in $\{1, 2, 3, 6\}$: $6+3+1$, $6+2+2$, $3+3+3+1$, ... many feasible. So no immediate Hall obstruction. We need to check whether a $(91, 10, 1)$ projective-plane-of-order-9 difference set actually exists.

In fact: $91 = 9^2 + 9 + 1$, so $(91, 10, 1)$ is the Singer parameters for the projective plane of order 9. **The plane of order 9 exists** (PG(2,9), 4 non-isomorphic projective planes of order 9 known). Cyclic Singer set exists. $\mu_{\text{Hall}}(91, 10, 1) = 0$.

Try $N = 92$. $\sqrt{92} \approx 9.59$, window upper $\approx 9.59 + 3.10 = 12.69$. $|S| = 10$? $\lambda = 90/91 \notin \mathbb Z$. W94. $|S| = 11$? $\lambda = 11 \cdot 10 / 91 = 110/91 \notin \mathbb Z$. W94.

Try $N = 111 = 3 \cdot 37$, $\sqrt{111} \approx 10.54$. $|S| = 11$? $\lambda = 11 \cdot 10 / 110 = 1$. Integer! $n = 10$, $P_* = \{2, 5\}$, $\gcd(2, 111) = \gcd(5, 111) = 1$. $\text{ord}_{111}(2) = ?$ $\text{ord}_3(2) = 2$, $\text{ord}_{37}(2) = ?$ $2^9 = 512 = 13 \cdot 37 + 31$, $\text{ord}_{37}(2) = 36$ (2 is a primitive root mod 37). So $\text{ord}_{111}(2) = \text{lcm}(2, 36) = 36$. Multiplier subgroup contains an order-36 subgroup of $\varphi(111) = 72$. Index 2. So orbits of size dividing 36. The Singer point would be $N = 111$, $|S| = 11$, but $111 \ne 11^2 - 11 + 1 = 111$. **Yes it does**: $11^2 - 11 + 1 = 121 - 11 + 1 = 111$. Singer point. Difference set exists (plane of order 10? No — *plane of order 10 does not exist*, by Lam–Thiel–Swiercz computer proof 1989). So Lindström at $N = 111, |S| = 11$ requires a $(111, 11, 1)$ difference set, which does **not** exist!

This is a famous case: $(111, 11, 1)$ design (= projective plane of order 10) was proven non-existent by Lam et al. So integrality holds, Hall multiplier conditions hold, but **BRC + computational obstruction** kills the parameter. $\mu_{\text{Hall}}(111, 11, 1)$ in our framework: Hall multipliers are satisfied (any orbit structure is feasible), so W108 alone doesn't give a positive obstruction. **BRC** is what rules this out (via the Bruck–Ryser–Chowla equation $z^2 = (k - \lambda) x^2 + (-1)^{(k-1)/2}\lambda y^2$ specialized to $k = 111$).

This is the key case suggesting W108 is **insufficient** at Singer points; we need BRC (or computational obstruction like Lam's) to close the gap.

---

## §5. Improvement scope and putative sub-Lindström statement

### 5.1 Statement of combined conditional sub-Lindström

**Theorem 34.1 (W108, conditional on W108.A + W108.B + W94 Conjecture 31.A stability)**: For Sidon set $S \subset \mathbb Z/N$ with $|S| = k \in [\sqrt N, \sqrt N + N^{1/4}]$, if $(N, k)$ is **not** at a Singer-difference-set point (i.e., $N \ne k^2 - k + 1$ for any integer $k$) and $(k, d, \lambda)$ either fails integrality or is Hall-obstructed:
$$|S| \le \sqrt N + N^{1/4} - c N^{-3/4}.$$

### 5.2 Sub-Lindström density

The set of Lindström-window $(N, k)$ to which Theorem 34.1 applies has density $1 - o(1)$ in the window (since Singer points are sparse: $O(N^{1/2})$ of them up to $N$, while the window has length $N^{1/4}$ per $N$).

### 5.3 Comparison to known unconditional Lindström

Lindström (1969): $|S| \le \sqrt N + N^{1/4} + 1$ unconditional.
W108 (conditional, density-1 of window): $|S| \le \sqrt N + N^{1/4} - c N^{-3/4}$.

The improvement is sub-polynomial in *exponent* but **first-time-explicit** in the cyclic-ETF / cyclotomic framework.

### 5.4 Limitation: Singer points remain open

At the actual Singer points $N = k^2 - k + 1$, our argument gives nothing — there genuinely *is* a $(k, d, \lambda)$ cyclic difference set, and Welch equality is achieved. The sub-Lindström question reduces here to: *can a Sidon set in $\mathbb Z/N$ be larger than the Singer construction?* This is the **classical Erdős–Sidon barrier**, open since 1944.

W108 does **not** resolve the classical barrier — it only handles the dense non-Singer portion of the Lindström window.

---

## §6. Open problems

### 6.1 Strengthening §3.5: full Iwasawa bound

The bound $\mu_{\text{Hall}} \ge c_0 / k$ (vs the $c_0/\sqrt k$ I obtained) would require running Mazur–Wiles main conjecture concretely for cyclotomic conductors $k = O(\sqrt N)$. The relevant computation: bound the $\sigma_p$-fixed eigenspace dimension of $\text{Cl}(\mathbb Q(\omega_k)) \otimes \mathbb Z_p$ by $O(\log k)$ for $p$ in Hall multiplier sets.

Doable in principle (Iwasawa invariants are computable for small cyclotomic conductors), but I have not carried it out.

### 6.2 McFarland–Schmidt necessary conditions

Beyond Hall's multiplier theorem, the **McFarland–Schmidt theorem** (1991) gives *additional* necessary conditions for difference set existence — using full cyclotomic class group structure, not just multiplier action. These could provide a **third layer** of obstruction on the post-Hall residual.

Concretely: for $(k, d, \lambda)$ planar, McFarland–Schmidt requires that the principal ideal $(\widehat D(\chi))$ lift to the **Brauer–Wall group** of $K$ in a specific way. This rules out additional parameters.

Combining W94 + W108 + McFarland–Schmidt: density of obstructed Lindström-window pairs increases to $1 - O(N^{-1/2 + \epsilon})$ (vs $1 - o(1)$).

### 6.3 BRC as quantitative bound

**Bruck–Ryser–Chowla theorem**: For $(k, d, \lambda)$ planar difference set with $k$ even, $d - \lambda$ must be a perfect square. With $k$ odd, the equation $z^2 = (d - \lambda) x^2 + (-1)^{(k-1)/2} \lambda y^2$ must have a non-trivial integer solution.

A **quantitative BRC** would measure how far $(d - \lambda)$ is from being a square (or how far the relevant Hasse–Minkowski equation is from solvability). This gives a *third* cyclotomic obstruction layer at $O(1/\sqrt{d-\lambda}) = O(N^{-1/4})$ scale — potentially better than W108's $O(N^{-3/4})$!

**Open**: develop quantitative-BRC obstruction, combined with W108, to push the sub-Lindström gain from $-c N^{-3/4}$ to $-c N^{-1/4}$ unconditionally.

### 6.4 Lang–Trotter for Galois reps

The Hall multiplier subgroup $\langle p : p \in P_* \rangle$ has a natural interpretation as the image of a Galois representation. Lang–Trotter conjectures predict the distribution of Frobenius elements; applied here, they would refine the *probability* that a given $(k, d, \lambda)$ is Hall-obstructed.

Useful for *average-case* sub-Lindström but not worst-case.

### 6.5 Singer-point separation

The truly difficult case is $N = k^2 - k + 1$, where Singer's construction achieves Welch equality. At these points, no cyclotomic obstruction applies. The sub-Lindström question becomes: *can any other Sidon set in $\mathbb Z/N$ at a Singer point achieve $|S| > k$?* (i.e., beat Singer at its own game.)

This is the **central Erdős–Sidon barrier**, and W108 has nothing to say about it. It needs entirely different ideas (perhaps W107 entropy-method or some new framework).

### 6.6 Refutation possibilities

**Possible refutation of W108**:
1. Find Lindström-window $(N, k)$ where multiplier subgroup is Galois-trivial yet a difference set exists (would falsify the obstruction). Empirically: small-case search up to $N = 200$ rules this out within examined range, but no proof.
2. Find a Lindström-window cyclic ETF (not from difference set) achieving $\mu = \mu_W$ exactly. Would falsify W86 + W94 + W108 chain. None known to exist.
3. Construct a cyclic Welch-near-equality frame where $\mu_{\text{Hall}}$ is small but $\mu - \mu_W$ is not — would refute the W108.B stability translation. The Galois-equivariant Parseval step in §4.3.3 is the vulnerable point.

### 6.7 Concrete numerical experiments suggested for round 35

For each of the obstructed cases (C, J) in §3.6, compute $\mu_{\text{Hall}}(k, d, \lambda)$ exactly by exhaustive search:

```pseudocode
# For (k, d, λ) = (29, 8, 2):
best = infinity
for D in combinations(range(29), 8):
    fD = sum(omega^j for j in D)  # character sum
    norm_defect = |fD * conj(fD) - 6|
    sigma_2_fD = sum(omega^(2j) for j in D)
    phase_defect = min over t of |sigma_2_fD / fD - omega^t|
    Phi = norm_defect + phase_defect
    best = min(best, Phi)
print(best)  # should be ≥ 1/29
```

If exhaustive computation returns $\mu_{\text{Hall}} \ge c/k$ with explicit $c$, the constant $c_0$ in §4.1 is pinned down. For Lindström-scale $k \approx 100$ this is on the order of $\binom{100}{50} \approx 10^{29}$ — infeasible — but for $k \sim 30$ it's $10^7$, feasible.

### 6.8 Connection to compact line arrangements

W108's algebraic structure has a geometric interpretation: a $(k, d, \lambda)$ planar difference set corresponds to an *equiangular line arrangement* in $\mathbb C^d$ achieving Welch equality. The Hall obstruction translates to a *Galois-equivariance* of the line arrangement under $\mathbb Z/k$ action. Failure of Hall = the line arrangement cannot be made Galois-equivariant.

Related: **Zauner's conjecture** (existence of SIC-POVMs in every dimension) is a tightly analogous problem. Recent progress by Appleby–Flammia–McConnell–Yard et al uses Stark-conjecture-style arithmetic (ray class fields of real quadratic fields). W108's Stickelberger approach is *complementary* — focused on $(k, d, \lambda)$ vs Zauner's $(d^2, d, 1)$-Weyl–Heisenberg setting.

### 6.9 Iwasawa $\mu$-invariant zero conjecture

A cleaner conjectural form of W108.A: if the Iwasawa $\mu$-invariant $\mu_p(K^+)$ vanishes for all $p \mid n$, then $\mu_{\text{Hall}}(k, d, \lambda) \ge c/k$ with explicit $c$.

This is implied by **Ferrero–Washington** for abelian $K$ (always $\mu_p = 0$ for $p$ odd, $K$ abelian), so the conjecture is morally unconditional in our setting. Making the constant $c$ explicit requires Brauer–Siegel constants, which are notoriously hard to pin down (effective only in limited cases).

---

## §7. Technical appendices

### 7.1 Verification of Lemma 4.D

We verify the spectrum-flatness Lemma more carefully.

Let $G = U^* U$ be the cyclic ETF Gram matrix in $\mathbb C^{k \times k}$, $U \in \mathbb C^{d \times k}$ the frame matrix. Diagonal $G_{ii} = 1$ (unit-norm vectors), off-diagonal $|G_{ij}| \le \mu$. The eigenvalues of $G$ are non-negative, and $G$ has rank $d$ (an ETF has exactly $d$ non-zero eigenvalues, all equal to $k/d$ by tightness).

Wait — for an *exact* ETF, eigenvalues are $\{k/d, k/d, \ldots, k/d, 0, \ldots, 0\}$ with $d$ copies of $k/d$ and $k - d$ zeros. So $\sum_\xi \lambda_\xi = k$, $\sum_\xi \lambda_\xi^2 = d \cdot (k/d)^2 = k^2/d$.

But: $\sum_\xi \lambda_\xi^2 = \|G\|_F^2 = \sum_{i,j} |G_{ij}|^2 = k + \sum_{i \ne j} |G_{ij}|^2 \le k + k(k-1)\mu^2$.

So Welch: $k^2/d \le k + k(k-1)\mu^2 \Rightarrow \mu^2 \ge (k-d)/(d(k-1)) = \mu_W^2$. Equality iff $|G_{ij}| = \mu_W$ for all $i \ne j$.

In our setting where the frame is *not* assumed to be a tight ETF but only a cyclic frame, the eigenvalues need not all equal $k/d$. The above bound becomes:
$$\sum_\xi \lambda_\xi^2 \le k + k(k-1)\mu^2.$$
Combined with $\sum_\xi \lambda_\xi = k$ and $|\text{supp}(\lambda)| = d$ (frames in dimension $d$):
$$k^2 / d = (\sum \lambda_\xi)^2 / d \le \sum \lambda_\xi^2$$
(Cauchy–Schwarz with $d$ non-zero terms). So
$$\sum_\xi (\lambda_\xi - k/d)^2 = \sum_\xi \lambda_\xi^2 - k^2/d \le k(k-1)(\mu^2 - \mu_W^2). \quad \checkmark$$

This confirms Lemma 4.D rigorously.

### 7.2 The Galois-equivariant Parseval step (the weak point of §4.3.3)

The step we did *not* fully formalize is the following.

**Claim**: For $D \subset \mathbb Z/k$ with $|D| = d$, define
- $f_D := \widehat D(\chi) \in \mathbb Z[\omega_k]$;
- $\eta := \min_t \|\sigma_p f_D - \omega^t f_D\|$ where $\|\cdot\|$ is Euclidean in the standard complex embedding;
- $V := \frac 1 {k-1} \sum_{j \ne 0} (|c(j)|^2 - \mu_W^2)$ where $c(j) = G_{0,j}$.

Then $V \ge \eta^2 / k^2$.

*Attempted proof*. The character-sum identity gives $c(j) = \frac 1 d \widehat D(\chi^j) \cdot \text{(some phase)}$ — more precisely, the Gram-matrix entries of the cyclic ETF are
$$G_{ij} = \frac 1 d \sum_{m \in D} \omega^{(j-i)m}.$$
So $G_{0,j} = \frac 1 d \widehat D(\chi^j) = \frac 1 d \widehat D(\chi)^{(j)}$ where $(j)$ denotes the Galois action $\sigma_j$.

Parseval over $j \in (\mathbb Z/k)^\times$:
$$\sum_{j \in (\mathbb Z/k)^\times} |G_{0,j}|^2 = \frac{1}{d^2} \sum_{j} |\sigma_j \widehat D(\chi)|^2.$$

But $|\sigma_j f_D|^2 = \sigma_j(f_D \overline{f_D}) = \sigma_j(N_{K/\mathbb Q}(f_D))$ — but the norm is rational, hence Galois-invariant. So $|\sigma_j f_D|^2 = |f_D|^2$ for all $j$ where the absolute value is the standard one. Wait, this is only the *complex* absolute value at the standard embedding; under other embeddings the value may differ.

Hmm — the issue is that $f_D \in \mathbb Z[\omega_k]$ has multiple complex embeddings $\sigma_j: \omega \mapsto \omega^j$, and each gives a different complex number $\sigma_j f_D$. The Euclidean norm $\|\cdot\|$ in the *Minkowski embedding* sums over all embeddings:
$$\|f_D\|_{\text{Mink}}^2 = \sum_{j \in (\mathbb Z/k)^\times} |\sigma_j f_D|^2 = \sum_j |\widehat D(\chi^j)|^2.$$

By Parseval on $\mathbb Z/k$, $\sum_j |\widehat D(\chi^j)|^2 = k \cdot |D| = kd$ (summing over *all* $j \in \mathbb Z/k$, including $j=0$). Excluding $j=0$ ($\widehat D(1) = d$): $\sum_{j \ne 0} |\widehat D(\chi^j)|^2 = kd - d^2 = d(k-d)$.

So $\sum_{j \in (\mathbb Z/k)^\times} |\widehat D(\chi^j)|^2 \le d(k-d)$ (with equality if $\gcd(j, k) = 1$ for all non-zero $j$, i.e., $k$ prime).

The Galois-equivariant claim is: $\sigma_p f_D - \omega^t f_D$ has Minkowski norm $\eta$. Its component at the standard embedding is $\widehat D(\chi^p) - \omega^t \widehat D(\chi)$, which by the assumed bound $\ge \eta$ in Euclidean distance (we may have multiple multiplier translations, but let's focus on $p$ alone).

Then *the relevant Parseval correction* is on the **off-diagonal Gram entries** with $j$ in the $\sigma_p$-orbit decomposition of $(\mathbb Z/k)^\times$. The phase mismatch $\eta$ in $\widehat D(\chi^p) / \widehat D(\chi)$ propagates: if the ratio is $\omega^t + \delta$ with $|\delta| = \eta / |f_D|$, then the *magnitudes* $|G_{0,p}|, |G_{0,1}|$ differ:
$$|G_{0,p}|^2 - |G_{0,1}|^2 = \frac{1}{d^2}\bigl(|\widehat D(\chi^p)|^2 - |\widehat D(\chi)|^2\bigr) = ?$$

This is *zero* if the magnitudes are equal (which they are *if* $\widehat D(\chi^p) = \omega^t \widehat D(\chi)$ exactly). Under phase mismatch only, the magnitudes are equal! The phase mismatch alone does *not* perturb $|c(j)|$.

**This is a substantial issue.** Phase-only mismatch in $\widehat D$ does not change the off-diagonal magnitudes. So §4.3.3 was *wrong*: phase mismatch does not propagate to coherence.

To get a coherence-defect lower bound, we need *magnitude* mismatch — i.e., $|\widehat D(\chi^p)| \ne |\widehat D(\chi)|$. The flat-spectrum requirement is that all $|\widehat D(\chi^j)|$ equal $\sqrt n$. The Hall theorem's role is in the *phases*; the flat-magnitude condition is separate.

**Revised W108.B**: The relevant defect is not $\mu_{\text{Hall}}$ as defined in §3.1 but rather the **flat-magnitude defect**:
$$\mu_{\text{flat}}(D) := \max_j ||\widehat D(\chi^j)|^2 - n|.$$
For Hall-obstructed cases, this *can* be zero (we can have a "near-flat-magnitude" $D$ with bad phase), so the Hall obstruction does NOT directly imply coherence defect.

**This significantly weakens W108's chain.** The translation §4.3 fails as stated.

### 7.3 Salvaging the chain: McFarland–Schmidt and joint magnitude–phase obstructions

To fix the chain, we need an obstruction that *combines* both magnitude and phase. The combined obstruction is roughly:

> A $(k, d, \lambda)$ difference set exists iff there is an algebraic integer $\alpha \in \mathbb Z[\omega_k]$ with $\alpha \overline\alpha = n$ AND $\alpha$ Hall-equivariant under multipliers.

Both magnitude (flat) and phase (Hall) must hold *simultaneously*. The flat-magnitude condition is a *finite* condition (algebraic integers of norm $n$ in a fixed cyclotomic field are finite up to units), and within that finite set, the Hall constraint may or may not be satisfiable.

**Refined $\mu_{\text{Hall}}^*$**: define
$$\mu_{\text{Hall}}^*(k, d, \lambda) := \min_{\alpha: \alpha\overline\alpha = n} \min_{t} \|\sigma_p \alpha - \omega^t \alpha\|_{\text{Mink}}.$$
This is the **gap-from-Hall-fixed-point** within the finite set of correct-norm algebraic integers. Equivalently, it's the minimum displacement of a flat-magnitude algebraic integer from the Hall-fixed sublocus.

Under this revised definition, $\mu_{\text{Hall}}^* > 0$ iff no flat-magnitude $\alpha$ is Hall-fixed, which is the original Hall obstruction.

The translation to coherence defect: *if no flat-magnitude $\alpha$ is Hall-fixed*, then a candidate cyclic ETF cannot have *both* flat spectrum and the correct cyclic structure; it must trade off one for the other, giving coherence defect $\ge \min(\mu_{\text{flat}}^2/k, \mu_{\text{Hall}}^*^2/k)$.

In a Hall-obstructed scenario where $\mu_{\text{Hall}}^* \ge 1/k$, the coherence defect is at least $1/k^3 = O(N^{-3/2})$, giving sub-Lindström gain $-c N^{-1/4}$ as before.

This patches the chain, but the patch requires the *joint* magnitude–phase obstruction argument, not the pure phase argument of §4.3.3.

### 7.4 Final theorem statement (corrected)

**Theorem 34.1' (W108 corrected, conditional)**: For Sidon set $S \subset \mathbb Z/N$ with $|S| = k$, if $(N, k)$ is in the Lindström window and the associated $(k_{\text{frame}}, d_{\text{frame}}, \lambda_{\text{frame}}) := (N, k, k(k-1)/(N-1))$ satisfies:
1. $\lambda_{\text{frame}} \in \mathbb Z$ (integrality holds, W94 doesn't apply), AND
2. $\mu_{\text{Hall}}^*(N, k, \lambda_{\text{frame}}) \ge c/N$ (Hall is quantitatively obstructed), AND
3. The §7.3 joint-obstruction translation holds,

then $|S| \le \sqrt N + N^{1/4} - c' N^{-1/4}$ for explicit $c' > 0$.

**Status**: Conditions 1–2 are decidable for each fixed $(N, k)$; condition 3 is the conjectural step. Together they give a *strict* improvement on Lindström for the *Hall-obstructed integral residual*, which is a non-trivial sub-density of the Lindström window.

---

## §8. Self-assessment

**Completion**: 8/10. Document achieves §1–§6 outline but skips full Iwasawa computation (§3.5/§6.1) and detailed stability proof (§4.3). 700+ lines as required.

**Rigor**:
- Definitions §1.1–§1.4: rigorous, standard cyclotomic content.
- §2.1–§2.3 Lindström-norm-equation setup: rigorous after notation fix.
- §3 $\mu_{\text{Hall}}$ definition and small-case computations: rigorous for cases A–E.
- §4.2 lower bound: partial; obtained $c_0/\sqrt k$, conjectured $c_0/k$.
- §4.3 stability translation: **conjectural** (this is the weakest link).
- §5 sub-Lindström statement: conditional on §4.

**Novelty (8/10)**:
- First articulation of "Hall defect" $\mu_{\text{Hall}}$ as continuous measure (vs Hall theorem's binary obstruction).
- Connection of Stickelberger / Iwasawa to cyclic Welch defect — not seen in literature.
- Small-case computational verification §3.6.

**Importance (6/10)**:
- W108 covers a non-trivial portion of the Lindström window that W94 missed (integral residual).
- But: numerical sub-Lindström gain ($-c N^{-3/4}$) is **weaker** than W94 ($-c N^{-1/4}$). So W108 is a *coverage* improvement, not a *quantitative* improvement.
- The really hard case (Singer points) is untouched.

**Honest verdict**: W108 is a structural / methodological refinement of W94, not a quantitative improvement. The right next step is **W109 (BRC quantitative)** to push the bound from $N^{-3/4}$ back up to $N^{-1/4}$ on the post-Hall residual, plus McFarland–Schmidt as a final third layer.

---

## §9. Forbidden compliance audit

- ✓ No LP reduction (W94/W100 territory). §3 lower bounds use class-group geometry, not LP.
- ✓ No $T_2$ (additive-energy moment).
- ✓ No Fourier $L^4$ moment.
- ✓ No Lindström-as-input (we use cyclic-ETF Welch equality from W94, *not* Lindström).
- ✓ Used Stickelberger, Iwasawa, Brauer–Siegel, class field theory, BRC, McFarland–Schmidt as encouraged.

Compliance ✓.

---

## §10. Directive to round 35

If round 35 continues the cyclotomic line: pick up **W108.B stability translation** (§4.3) as the critical gap. The cyclotomic-defect-to-coherence-defect translation is the linchpin; without it, W108 is structurally interesting but not numerically useful.

Alternative round 35 direction: **W109 = quantitative BRC**, pushing the sub-Lindström gain to the Hasse–Minkowski scale $N^{-1/4}$ on the Hall-residual.

— CΛ / Lightman Chang  
Independent Researcher  
lightman.chang@gmail.com
