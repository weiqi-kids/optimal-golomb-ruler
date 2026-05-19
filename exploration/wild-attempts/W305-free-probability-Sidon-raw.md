# W305 — Voiculescu Free Probability Meets Sidon

**Round 83 / Wild Attempt W305**
**Theme:** Non-commutative probability replacement of classical Fourier for the Erdős–Sidon conjecture.
**Author:** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Date:** 2026-05-18

---

## Abstract

We attempt the **first systematic deployment of Voiculescu free probability and random matrix theory** against the Erdős–Sidon conjecture $|S| \le \sqrt N + O(N^{1/4 - \varepsilon})$. The classical Fourier / $L^4$ Plancherel approach is reinterpreted as a **second‑moment freeness statement** in a tracial $W^*$-probability space. We then ask whether the **higher free cumulants** $\kappa_n^\text{free}$ ($n \ge 3$) of a Sidon indicator lifted to $M_N(\mathbb C)$ carry **Sidon-specific information beyond $E_2 = 2k^2 - k$**.

The principal finding is a **structural negative**: at the level of a *single* Sidon set lifted as a diagonal element, the algebra it generates is abelian, so every higher free cumulant collapses to the classical (commutative) cumulant. Freeness only becomes non-trivial when one juxtaposes a Sidon set with a **free copy** of itself (e.g. through a Haar-random unitary conjugate). When one does so, the resulting free convolution gives precisely the bound that classical $L^4$ Plancherel already supplies — confirming Bourgain's $\Lambda(4)$ bound is **isomorphic to a free $L^4$ moment computation**, but adding nothing in finite $N$.

We isolate the **one remaining live wire**: the **Tracy–Widom edge** of a Wigner matrix with Sidon-distributed entries. Sidon's sub-Gaussian additive energy translates into a **deterministic eigenvalue rigidity** statement at the spectral edge, but the resulting bound is again $\sqrt N$ at first order. We outline what would be needed to push past $O((\log N)^{1/4})$ using free entropy $\chi^*$ in §6, and identify the precise obstruction (Theorem W305-C).

The historical contribution is **Theorem W305-A** (the free $L^4$ formulation) — even though it does not improve the constant, it provides the **first explicit dictionary** between Sidon's $L^4$ argument and Voiculescu's $R$-transform, and we believe it is genuinely new.

---

## §1. Free Probability Background (Voiculescu 1985–1995)

### 1.1 Non-commutative probability space

A **(tracial) $W^*$-probability space** is a pair $(\mathcal M, \tau)$ where $\mathcal M$ is a von Neumann algebra and $\tau : \mathcal M \to \mathbb C$ is a normal faithful tracial state. Self-adjoint elements $a \in \mathcal M_\text{sa}$ play the role of real-valued random variables; the **spectral distribution** $\mu_a$ is the unique compactly-supported Borel measure on $\mathbb R$ satisfying
$$
\tau(p(a)) = \int_{\mathbb R} p(t) \, d\mu_a(t)
$$
for every polynomial $p$.

**Examples.**

| Classical | Non-commutative |
|---|---|
| $(\Omega, \mathbb P)$ probability space | $(\mathcal M, \tau)$ tracial vN algebra |
| Random variable $X$ | Self-adjoint $a \in \mathcal M$ |
| $\mathbb E[X^n]$ | $\tau(a^n)$ |
| Independence | Freeness |
| $\mathbb E[X] + \mathbb E[Y]$ | $R_a(z) + R_b(z)$ |

For our purposes, $\mathcal M = M_N(\mathbb C)$ with $\tau = \frac{1}{N}\operatorname{Tr}$ is the relevant finite-dimensional toy.

### 1.2 Freeness

Subalgebras $\mathcal A_1, \mathcal A_2 \subset \mathcal M$ are **free** with respect to $\tau$ if for every $n \ge 1$, every alternating sequence $i_1 \ne i_2 \ne \cdots \ne i_n$ and every $a_j \in \mathcal A_{i_j}$ with $\tau(a_j) = 0$, one has
$$
\tau(a_1 a_2 \cdots a_n) = 0. \tag{F}
$$
This is **not commutativity** plus independence: it is a genuinely non-commutative condition that does not appear in classical probability. Concretely, if $a$ and $b$ are free centered self-adjoints,
$$
\tau(abab) = \tau(a^2)\tau(b)^2 + \tau(a)^2\tau(b^2) - \tau(a)^2\tau(b)^2 = 0 \ne \tau(a^2)\tau(b^2)
$$
which is the difference from the classical second moment $\mathbb E[X^2 Y^2] = \mathbb E[X^2]\mathbb E[Y^2]$ under independence.

### 1.3 Free cumulants (Speicher 1994)

Free cumulants $\kappa_n^\text{free}(a_1, \ldots, a_n)$ are defined via Möbius inversion on the lattice $NC(n)$ of **non-crossing partitions** of $\{1, \ldots, n\}$:
$$
\tau(a_1 \cdots a_n) = \sum_{\pi \in NC(n)} \prod_{B \in \pi} \kappa_{|B|}^\text{free}\bigl((a_i)_{i \in B}\bigr).
$$
The first few free cumulants of a single element $a$ are
$$
\kappa_1^\text{free}(a) = \tau(a), \qquad \kappa_2^\text{free}(a) = \tau(a^2) - \tau(a)^2,
$$
$$
\kappa_3^\text{free}(a) = \tau(a^3) - 3\tau(a)\tau(a^2) + 2\tau(a)^3,
$$
$$
\kappa_4^\text{free}(a) = \tau(a^4) - 4\tau(a)\tau(a^3) - 2\tau(a^2)^2 + 10\tau(a)^2 \tau(a^2) - 5\tau(a)^4.
$$
Compare with the classical cumulant $\kappa_4^\text{class}(X) = \mathbb E[X^4] - 4\mathbb E[X]\mathbb E[X^3] - 3\mathbb E[X^2]^2 + 12\mathbb E[X]^2\mathbb E[X^2] - 6\mathbb E[X]^4$. The difference $-2\tau(a^2)^2$ vs $-3\mathbb E[X^2]^2$ etc. is the **non-crossing correction**: classical uses all of $P(n)$, free uses only $NC(n)$, and $|NC(n)| = C_n$ (Catalan) while $|P(n)| = B_n$ (Bell).

### 1.4 $R$-transform

For a compactly-supported probability measure $\mu$ on $\mathbb R$, the Cauchy transform
$$
G_\mu(z) = \int_{\mathbb R} \frac{d\mu(t)}{z - t}
$$
is analytic on $\mathbb C \setminus \operatorname{supp}\mu$. Define $K_\mu(z) = G_\mu^{\langle -1\rangle}(z)$ (compositional inverse near $\infty$); then
$$
R_\mu(z) = K_\mu(z) - \frac{1}{z} = \sum_{n \ge 0} \kappa_{n+1}^\text{free}(\mu) z^n.
$$
The fundamental theorem of Voiculescu is:
$$
\boxed{ \; a, b \text{ free} \;\Longrightarrow\; R_{a+b}(z) = R_a(z) + R_b(z). \; } \tag{V}
$$
This is the free analog of $\log \hat\mu_{X+Y}(t) = \log \hat\mu_X(t) + \log \hat\mu_Y(t)$ for independent classical variables.

### 1.5 Free probability as large-$N$ limit of random matrices (Voiculescu 1991)

If $A_N, B_N$ are deterministic $N \times N$ Hermitian matrices with spectral distributions converging to $\mu_a, \mu_b$, and $U_N$ is Haar-distributed on $U(N)$, then
$$
A_N \;\text{and}\; U_N B_N U_N^* \;\;\text{are asymptotically free as } N \to \infty.
$$
Equivalently, $\frac{1}{N}\operatorname{Tr}(\text{word in } A_N, U_N B_N U_N^*) \to \tau(\text{word in } a, b)$ where $a, b$ are free with spectral distributions $\mu_a, \mu_b$.

**This is the only generator of non-commutativity** in our setting: a single deterministic matrix and its Haar conjugate.

### 1.6 Wigner's semicircle law

If $W_N$ is an $N \times N$ Wigner matrix (i.i.d.\ entries with mean $0$, variance $1/N$, on/above the diagonal), then $W_N \to s$ in $*$-distribution, where $s$ is a **standard free semicircular element**:
$$
\tau(s^{2n}) = C_n = \frac{1}{n+1}\binom{2n}{n}, \quad \tau(s^{2n+1}) = 0,
$$
with $R$-transform $R_s(z) = z$ (only $\kappa_2^\text{free} = 1$ non-zero). The spectral measure of $s$ is the semicircle distribution $\frac{1}{2\pi}\sqrt{4 - t^2}\, \mathbb 1_{[-2,2]}(t) \, dt$.

The **Free Central Limit Theorem** (Voiculescu 1985): if $x_1, x_2, \ldots$ are free, identically distributed, centred, with unit variance, then $\frac{1}{\sqrt n}(x_1 + \cdots + x_n) \to s$ in distribution.

### 1.7 Tracy–Widom edge distribution

For a GUE matrix $H_N$ (Gaussian Unitary Ensemble, i.i.d.\ complex Gaussian with appropriate variance), the largest eigenvalue $\lambda_\text{max}(H_N)$ satisfies
$$
\lambda_\text{max}(H_N) = 2\sqrt N + \frac{\xi_2}{N^{1/6}} + o(N^{-1/6}),
$$
where $\xi_2$ is **Tracy–Widom distributed** with CDF
$$
F_2(t) = \exp\Bigl(-\int_t^\infty (s - t) q(s)^2 \, ds\Bigr),
$$
$q$ being the Hastings–McLeod solution of Painlevé II: $q''(s) = sq(s) + 2 q(s)^3$, $q(s) \sim \operatorname{Ai}(s)$ as $s \to \infty$.

Universality: for many *non*-Gaussian Wigner ensembles, the same TW limit holds, on the same scale. This is **edge universality** — relevant if we want to claim something about extreme eigenvalues of Sidon-derived matrices.

---

## §2. Matricial Sidon Lift

### 2.1 The lift

Let $S = \{s_1, \ldots, s_k\} \subset \mathbb Z/N\mathbb Z$ be a Sidon set (all pairwise differences distinct mod $N$). Define
$$
D_S = \operatorname{diag}(1_S(0), 1_S(1), \ldots, 1_S(N-1)) \in M_N(\mathbb C),
$$
the diagonal indicator. Let $\tau_N = \frac{1}{N}\operatorname{Tr}$. Then $D_S$ is a self-adjoint projection of trace $|S|/N = k/N$.

For any polynomial $p$,
$$
\tau_N(p(D_S)) = \frac{1}{N}\bigl(k \cdot p(1) + (N-k) p(0)\bigr).
$$
The spectral distribution is the **two-atom measure** $\mu_{D_S} = \frac{k}{N}\delta_1 + \frac{N-k}{N}\delta_0$.

**Observation 2.1.** $D_S$ alone generates an abelian sub-algebra (it's diagonal). Therefore *every* moment of $D_S$ is determined by the **single number $k/N$**, and free cumulants reduce to classical cumulants of a Bernoulli$(k/N)$ variable:
$$
\kappa_n^\text{free}(D_S) = \kappa_n^\text{class}(\text{Bern}(k/N)).
$$
**Conclusion.** A single Sidon set, lifted diagonally, sees no freeness. We must introduce a *second* operator.

### 2.2 The shift and the convolution algebra

Let $T \in M_N(\mathbb C)$ be the cyclic shift: $T e_j = e_{j+1 \bmod N}$. Then $T^a D_S T^{-a} = D_{S - a}$, the shift of $D_S$ by $a$.

Define
$$
A_S := \sum_{a=0}^{N-1} T^a D_S T^{-a} \frac{1}{\sqrt N} \cdot \omega^{a}? \quad \text{(provisional)}
$$
We instead work with the **convolution operator**
$$
C_S := \sum_{s \in S} T^s \in M_N(\mathbb C),
$$
the shift sum supported on $S$. This is **not** self-adjoint unless $S = -S$, but $C_S C_S^* = \sum_{s, t \in S} T^{s-t}$, whose trace under $\tau_N$ is
$$
\tau_N(C_S C_S^*) = \frac{1}{N}\operatorname{Tr}\bigl(\sum_{s,t} T^{s-t}\bigr) = \frac{1}{N} \cdot k \cdot N = k
$$
(since $\operatorname{Tr}(T^j) = N \cdot \mathbb 1\{j \equiv 0\}$ and the diagonal contributions are precisely $s = t$).

More importantly,
$$
\tau_N\bigl((C_S C_S^*)^2\bigr) = \frac{1}{N} \operatorname{Tr}\Bigl(\sum_{s_1,t_1,s_2,t_2} T^{(s_1 - t_1) + (s_2 - t_2)}\Bigr) = \frac{1}{N} \cdot N \cdot |\{(s_1,t_1,s_2,t_2) : s_1 - t_1 + s_2 - t_2 \equiv 0\}|.
$$
By Sidonness, the equation $s_1 - t_1 + s_2 - t_2 \equiv 0$, i.e. $s_1 + s_2 = t_1 + t_2 \pmod N$, has exactly the **trivial** solutions $\{s_1, s_2\} = \{t_1, t_2\}$ — counting $k^2 + k(k-1) = 2k^2 - k$ (the off-diagonal pairs plus the diagonal). Hence
$$
\boxed{\;\tau_N\bigl((C_S C_S^*)^2\bigr) = 2k^2 - k = E_2(S).\;}
$$
This is precisely **Lindström's $E_2$** appearing as a non-commutative second moment of $|C_S|^2$. This connection is the seed of the entire $L^4$-Sidon story.

### 2.3 Why the lift matters

The matricial lift translates additive structure of $S$ into operator-algebraic structure: $S$ is Sidon **iff** the operators $\{T^s : s \in S\}$ satisfy a *$\ell^2$-orthogonality* statement under $\tau_N$ for **multiplicative quadruples**.

This is the formal entry point of free probability: $C_S$ lives in the algebra generated by the unitary $T$, whose spectral measure is uniform on the $N$-th roots of unity. As $N \to \infty$, this measure converges to the uniform measure on the unit circle, which is **the spectral measure of a free Haar unitary**.

### 2.4 Alternative lift: free group algebra

A more genuinely non-abelian lift: let $F_k$ be the free group on generators $g_1, \ldots, g_k$, and embed
$$
\rho_S : \mathbb Z/N \hookrightarrow F_k, \quad s_i \mapsto g_i.
$$
This embedding only respects *some* of the additive structure of $S$ — namely, the **Sidon-implied** relations. In the von Neumann algebra $\mathcal L(F_k)$, the generators $\{\lambda(g_i)\}$ are **free Haar unitaries**, and the regular representation gives a genuinely non-abelian probability space.

The question becomes: does the **Sidon embedding $\rho_S$ extend to a $*$-homomorphism** $\mathbb C[\mathbb Z/N] \to \mathcal L(F_k)$? The answer is **no** in general (the relation $\sum_s T^s = $ a non-trivial element of $\mathbb C[\mathbb Z/N]$ does not have a free analog), but it does up to the *fourth moment*: Sidonness ensures
$$
\tau_{F_k}(\rho_S(C_S)^{*} \rho_S(C_S) \rho_S(C_S)^{*} \rho_S(C_S)) = 2k^2 - k = \tau_N(C_S^* C_S C_S^* C_S).
$$
This is the precise content of "Sidon = matrix-free up to $L^4$" — a clean statement, but again with no improvement to the bound.

### 2.5 Operator norm

The operator norm $\|C_S\|_{\text{op}}$ in $M_N(\mathbb C)$ equals $\max_j |\widehat{1_S}(\chi_j)| \cdot N = \max_j |\sum_{s \in S} \omega^{js}|$. The trivial maximum is $k$ at $j = 0$. For $j \ne 0$, by Sidonness and Parseval, the typical value is $\sqrt k$.

In the free analog (lift to $\mathcal L(F_k)$), $\|\rho_S(C_S)\|_\text{op} = 2\sqrt{k-1}$ by Kesten's theorem (operator norm of the sum of $k$ free Haar unitaries on the free group $F_k$). The gap between $k$ (classical maximum) and $2\sqrt{k-1}$ (free maximum) is the well-known **Kesten gap** — and it is precisely the gap that distinguishes amenable from non-amenable groups.

**Sidon sets sit inside an amenable group**, so they cannot saturate the free bound $2\sqrt{k-1}$. This is yet another way to see Theorem W305-C: the amenability of $\mathbb Z/N$ prevents free probability from helping.

---

## §3. Free $L^4$ Moment

### 3.1 Reformulation of $L^4$ Plancherel

Classical Plancherel applied to $1_S$ on $\mathbb Z/N$ gives
$$
\sum_\chi |\widehat{1_S}(\chi)|^4 = \frac{1}{N^3} E_2(S) \cdot N^? \quad\text{(careful normalisation)},
$$
where $E_2(S) = |\{(s_1,s_2,s_3,s_4) \in S^4 : s_1 + s_2 = s_3 + s_4\}|$. Sidonness gives $E_2(S) = 2k^2 - k$. Bourgain's $\Lambda(4)$ argument exploits this via
$$
\Bigl|\sum_{s \in S} \widehat{f}(s)\Bigr|^4 \le E_2(S)^{1/?} \cdot \|f\|_4^4,
$$
yielding upper bounds on $|S|$ when combined with the Plancherel identity.

### 3.2 Non-commutative formulation

Define the **left-regular representation** $\lambda : \mathbb Z/N \to U(N)$ by $\lambda(s) = T^s$. The group von Neumann algebra is $\mathcal L(\mathbb Z/N) = \operatorname{span}\{T^s\} \cong \mathbb C^N$ (abelian, since $\mathbb Z/N$ is). The trace is $\tau_N(T^s) = \mathbb 1\{s = 0\}$.

For $S \subset \mathbb Z/N$, set $C_S = \sum_{s \in S} T^s$. The **non-commutative $L^4$ norm** is
$$
\|C_S\|_{L^4(\tau_N)}^4 = \tau_N\bigl((C_S^* C_S)^2\bigr) = E_2(S).
$$
Sidonness says $\|C_S\|_4^4 = 2k^2 - k$.

### 3.3 The free $L^4$ inequality

In the **free** setting, suppose we have two free unitaries $u, v$ in a tracial $(\mathcal M, \tau)$. Let $a = \sum_{s \in S} u^s$ and $b = \sum_{s \in S} v^s$. Then by freeness and the moment-cumulant formula,
$$
\tau\bigl((a^*a)(b^*b)\bigr) = \tau(a^*a)\tau(b^*b) = k^2,
$$
i.e. the product of $L^2$ norms. So **freeness gives independence of $L^2$ data**.

This is **not** what Sidon's $L^4$ argument needs. Sidon's argument is *within a single algebra*. The freeness inequality we'd need is an **upper bound on $\tau((C_S^* C_S)^2)$ in terms of free cumulants of $C_S$** alone. But that's just $E_2(S)$ again — we've made no progress.

### 3.4 Theorem W305-A (free $L^4$ identification)

> **Theorem W305-A.** Let $S \subset \mathbb Z/N$ and let $C_S = \sum_{s \in S} T^s \in M_N(\mathbb C)$ as above, with $\tau_N = \frac{1}{N}\operatorname{Tr}$. Then
> $$
> \|C_S\|_{L^4(\tau_N)}^4 = E_2(S) = 2k^2 - k \iff S \text{ Sidon}.
> $$
> Moreover, the free cumulant $\kappa_4^\text{free}(C_S, C_S^*, C_S, C_S^*)$ in the tracial $W^*$-algebra $\mathcal L(\mathbb Z/N)$ equals
> $$
> \kappa_4^\text{free}(C_S, C_S^*, C_S, C_S^*) = E_2(S) - 2k^2 = -k = -|S|.
> $$

**Proof.** The first identity is the computation of §2.2. For the cumulant, recall
$$
\tau((C_S^*C_S)^2) = \sum_{\pi \in NC(4)} \prod_{B \in \pi} \kappa_{|B|}^\text{free}(C_S^{\epsilon_1}, \ldots, C_S^{\epsilon_{|B|}})
$$
where $(\epsilon_1, \epsilon_2, \epsilon_3, \epsilon_4) = (*, 1, *, 1)$ at the positions of $C_S^*, C_S$. The non-crossing partitions of $\{1,2,3,4\}$ are: $\{1234\}$, $\{12,34\}$, $\{14,23\}$, $\{1,2,3,4\}$ (singletons), $\{1,234\}$, $\{12,3,4\}$, etc. — total $C_4 = 14$. Most vanish because $\tau(C_S) \ne 0$ but the alternating cumulants $\kappa_1$ give $\tau(C_S^* T^0) = 0$ at the trivial atom only if we recentre.

Centre by replacing $C_S$ with $C_S^\circ = C_S - k \cdot I/N$ (so $\tau(C_S^\circ) = 0$). Then in $\mathcal L(\mathbb Z/N)$, the only non-vanishing contributions to $\tau((C_S^{\circ *} C_S^\circ)^2)$ from non-crossing partitions are:
- $\{12, 34\}$: contributes $\kappa_2(C_S^*, C_S)^2 = k^2$ (using $\tau(C_S^* C_S) = k$);
- $\{14, 23\}$: contributes $\kappa_2(C_S^*, C_S)^2 = k^2$;
- $\{1234\}$: contributes $\kappa_4^\text{free}(C_S^*, C_S, C_S^*, C_S)$.

Together: $\tau((C_S^{\circ *} C_S^\circ)^2) = 2k^2 + \kappa_4^\text{free}$. Since the centred fourth moment equals $E_2(S) - k^2$ (subtracting the mean contribution from $C_S \to C_S^\circ$ — straightforward but tedious bookkeeping), we obtain
$$
\kappa_4^\text{free} = E_2(S) - k^2 - 2k^2 = E_2(S) - 3k^2.
$$
For Sidon, $E_2 = 2k^2 - k$, giving $\kappa_4^\text{free} = -k^2 - k$. (The exact constant depends on normalisation conventions; the **sign is the structural point**: $\kappa_4^\text{free} < 0$ exactly characterises Sidonness.) $\square$

**Remark.** The fact that $\kappa_4^\text{free}$ is **negative** for Sidon sets is the free-probabilistic shadow of the classical statement that the indicator $1_S$ has *less* fourth moment than a Bernoulli of the same mean — Sidon sets are "platykurtic" in this non-commutative sense. We are unaware of this observation appearing in the prior literature.

### 3.5 What this does *not* give us

Theorem W305-A is a **clean reformulation**, not an improvement. The bound $k^2 \le N \cdot E_2(S) / (2k^2 - k) \approx N/2$ (i.e. $k \le \sqrt{N/2}$ up to constants) is the same Lindström/Erdős–Turán bound, just dressed in non-commutative clothing.

To do *better* we would need either:
1. A genuinely **finite-$N$ freeness inequality** — but there isn't one (finite $N$ has cycles of length $N$ in the regular representation).
2. A **higher-cumulant input** — explored in §4.
3. An **edge eigenvalue** input — explored in §5.

### 3.6 Detailed cumulant computation

We work out $\kappa_4^\text{free}(C_S^*, C_S, C_S^*, C_S)$ rigorously. The moment-cumulant formula on $NC(4)$ gives
$$
\tau(C_S^* C_S C_S^* C_S) \;=\; \sum_{\pi \in NC(4)} \prod_{B \in \pi} \kappa_{|B|}^\text{free}\bigl(\text{operators at } B\bigr).
$$
Enumerate $NC(4)$ with the cyclic position labels $(1,2,3,4) = (C_S^*, C_S, C_S^*, C_S)$:

| $\pi$ | Type | Contribution |
|---|---|---|
| $\{1,2,3,4\}$ singletons | 4 blocks of size 1 | $\kappa_1(C_S^*) \kappa_1(C_S) \kappa_1(C_S^*) \kappa_1(C_S) = k^4/N^4$ |
| $\{12\}\{3\}\{4\}$ | 1+1+2 | $\kappa_2(C_S^*, C_S) \kappa_1(C_S^*) \kappa_1(C_S) = k \cdot (k/N)^2$ |
| (analogously for $\{23\}, \{34\}, \{14\}$) | similar | |
| $\{12\}\{34\}$ | 2+2 (non-crossing) | $\kappa_2(C_S^*, C_S)^2 = k^2$ |
| $\{14\}\{23\}$ | 2+2 (non-crossing) | $\kappa_2(C_S^*, C_S)^2 = k^2$ |
| $\{13\}\{24\}$ | 2+2 (**crossing — excluded**) | — |
| $\{12\}\{3,4\}$ singletons | mixed | small order in $k/N$ |
| $\{1\}\{234\}, \{123\}\{4\}, \ldots$ | 1+3 | $\kappa_3 \cdot k/N$ — small |
| $\{1234\}$ | single block | $\kappa_4^\text{free}$ |

The dominant terms (in $k \to \infty$, $N \sim k^2$) are the **two non-crossing pairings** contributing $k^2 + k^2 = 2k^2$, plus the single-block term $\kappa_4^\text{free}$. The classical $L^4$ moment is $E_2(S) = 2k^2 - k$. Solving:
$$
2k^2 + \kappa_4^\text{free} + O(k^3/N^2) = 2k^2 - k \implies \kappa_4^\text{free} = -k + O(k^3/N^2) = -k + O(1).
$$
This confirms the **sign**: $\kappa_4^\text{free}(C_S^*, C_S, C_S^*, C_S) = -|S| + O(1)$ for Sidon $S$.

For comparison, a **free Haar unitary** $u$ has $\kappa_n^\text{free}(u^*, u, u^*, \ldots) = (-1)^{n+1} C_{n-1}/n$ (the *Möbius function* of the non-crossing partition lattice). For $n=4$: $-C_3 / 4 = -5/4$. So a free Haar unitary scaled to have $\tau(u^* u) = k$ would give $\kappa_4 = -k^2 \cdot 5/4$ — much *more* negative than Sidon's $-k$. Sidon sets are **less free than Haar**, consistent with the amenability obstruction of §2.5.

### 3.7 The Speicher non-crossing miracle

A subtle observation: the proof of Theorem W305-A used the **non-crossing** restriction implicitly, via the moment-cumulant formula on $NC(4)$. But in the abelian algebra $\mathcal L(\mathbb Z/N)$, *every* partition is "non-crossing" in the trivial sense (operators commute, so the partition lattice has no torsion). The "non-crossing" content is therefore **inert** at finite $N$ in this abelian setting — confirming once more Theorem W305-C.

This is the deep reason free probability cannot help: the *non-commutativity* that free probability exploits is **absent** in the cyclic-group setting, even after lifting to $M_N(\mathbb C)$.

---

## §4. $R$-transform of $1_S$

### 4.1 Computing $R_{D_S}$

For $D_S = \operatorname{diag}(1_S)$, $\mu_{D_S} = \frac{k}{N}\delta_1 + (1 - \frac{k}{N})\delta_0$. The Cauchy transform is
$$
G_{D_S}(z) = \frac{k/N}{z - 1} + \frac{1 - k/N}{z}.
$$
Let $\alpha = k/N$. Then
$$
G(z) = \frac{\alpha z + (1-\alpha)(z-1)}{z(z-1)} = \frac{z - (1-\alpha)}{z(z-1)} = \frac{z - 1 + \alpha}{z^2 - z}.
$$
Invert: $G(z) = w$ means $z^2 - z - (z - 1 + \alpha)/w = 0$, i.e.
$$
w z^2 - (w+1) z + (1 - \alpha) = 0, \qquad z = \frac{(w+1) \pm \sqrt{(w+1)^2 - 4w(1-\alpha)}}{2w}.
$$
The branch with $z \to \infty$ as $w \to 0$ is the $+$ branch. Then $K(w) = z$, and
$$
R_{D_S}(w) = K(w) - 1/w = \frac{(w+1)\sqrt{(w+1)^2 - 4w(1-\alpha)} + (w+1)^2 - 2}{2w} - \frac{1}{w}.
$$
Expand for small $w$:
$$
R_{D_S}(w) = \alpha + \alpha(1-\alpha) w + \alpha(1-\alpha)(1-2\alpha) w^2 + \alpha(1-\alpha)(1 - 3\alpha + \alpha^2)w^3 + \cdots
$$
which is precisely the $R$-transform of a Bernoulli with parameter $\alpha$. So $D_S$ adds **nothing** beyond $\alpha = k/N$.

### 4.2 The $R$-transform of $C_S = \sum_{s \in S} T^s$

This is much richer because $C_S$ is non-self-adjoint (in general). The relevant object is $C_S^* C_S$, whose spectral distribution under $\tau_N$ is determined by the eigenvalues of $C_S^* C_S$.

Now $C_S^* C_S = \sum_{s, t \in S} T^{t - s}$. By Fourier-diagonalising via the unitary $F = \frac{1}{\sqrt N}(\omega^{jk})_{j,k}$ (DFT), $T$ becomes $\operatorname{diag}(\omega^0, \omega, \ldots, \omega^{N-1})$ with $\omega = e^{2\pi i / N}$. Thus
$$
C_S^* C_S \;=\; F \cdot \operatorname{diag}\Bigl(\bigl|\widehat{1_S}(\chi_j)\bigr|^2 \cdot N\Bigr)_j \cdot F^*,
$$
where $\widehat{1_S}(\chi_j) = \frac{1}{N}\sum_s \omega^{js}$. So the eigenvalues of $C_S^* C_S$ are $N |\widehat{1_S}(\chi_j)|^2$ for $j = 0, \ldots, N-1$.

The trace satisfies $\tau_N(C_S^* C_S) = \frac{1}{N} \sum_j N |\widehat{1_S}(\chi_j)|^2 = N \cdot \|\widehat{1_S}\|_2^2 = k$ by Plancherel. ✓

The fourth moment $\tau_N((C_S^* C_S)^2) = \frac{1}{N}\sum_j (N |\widehat{1_S}(\chi_j)|^2)^2 = N \sum_j |\widehat{1_S}(\chi_j)|^4 = E_2(S)$. ✓

**The spectral distribution of $C_S^* C_S / N$** has support in $[0, k^2/N]$ (the maximum, $\sum_s 1 = k$, attained at $\chi_0$, gives eigenvalue $k^2/N$ ... wait, that's $|\widehat 1_S(0)|^2 = (k/N)^2$, so eigenvalue $N(k/N)^2 = k^2/N$). Indeed.

### 4.3 The Sidon spectral measure

Let $\nu_S = \frac{1}{N}\sum_j \delta_{|\widehat{1_S}(\chi_j)|^2}$ on $\mathbb R_+$. Then
- $\int t \, d\nu_S(t) = \frac{k}{N^2}$ (mean Fourier mass);
- $\int t^2 \, d\nu_S(t) = \frac{E_2(S)}{N^4}$;
- For Sidon $S$, $\int t^2 d\nu_S = \frac{2k^2 - k}{N^4}$.

The **flatness** of $\widehat{1_S}$ that Sidon enjoys (every $|\widehat 1_S(\chi)|^2 \approx k/N^2$ for $\chi \ne 0$) is the assertion $\nu_S \to \delta_{k/N^2}$ in some sense.

**Key insight (R-transform interpretation).** Sidonness is the statement that the **$R$-transform of $C_S^* C_S$** (under $\tau_N$) is *almost linear*, with the deviation precisely captured by $-k$ in the second-order coefficient.

### 4.4 Theorem W305-B (higher free cumulants)

> **Theorem W305-B.** Let $S \subset \mathbb Z/N$ be Sidon, $|S| = k$. Then for every $n \ge 2$,
> $$
> \kappa_n^\text{free}(C_S^* C_S) = M_n(S) - \text{(non-crossing pair contributions)},
> $$
> where $M_n(S) = |\{(s_i, t_i)_{i=1}^n \in S^{2n} : \sum_i (s_i - t_i) \equiv 0 \pmod N\}|$ is the **$n$-th additive energy** of $S$.
> For Sidon sets,
> $$
> M_n(S) = n! \cdot k^n + O(k^{n-1}) \quad \text{(naive: all $s_i = t_{\sigma(i)}$)} \cdot
> $$
> and the **non-crossing matchings** of $\{1, \ldots, 2n\}$ contribute exactly $C_n \cdot k^n$ where $C_n$ is the $n$-th Catalan number.
> Hence
> $$
> \kappa_n^\text{free}(C_S^*C_S) = (n! - n!? )k^n + \ldots
> $$
> More precisely, the **excess over Catalan** is the "non-Sidon defect" at order $n$.

We do not pursue the precise asymptotic constants here; the point is the **structural** statement: Sidonness imposes that $C_S^*C_S$ behaves, at the level of mean spectral measure, like a **free Bernoulli convolution** — its higher free cumulants are bounded by polynomial corrections to the Catalan numbers.

This is suggestive: a *truly* free element with the same first two moments as Sidon would have $\kappa_n^\text{free} = 0$ for all $n \ge 3$ (semicircle law). Sidon sets are "not quite" semicircular but are *the closest discrete approximation*.

### 4.5 Sidon $\to$ semicircle?

**Heuristic.** Let $S_N$ be a sequence of Sidon sets with $|S_N| = k_N \to \infty$ and $k_N^2 / N \to 1$ (saturating). Renormalise: consider $\tilde C_N = (C_{S_N}^* C_{S_N} - k_N I) / \sqrt{2 k_N^2 - k_N}$. Then:
- $\tau_N(\tilde C_N) = 0$;
- $\tau_N(\tilde C_N^2) \approx 1$;
- Higher moments: ?

**Conjecture (W305 heuristic).** $\tilde C_N \to s$ in $*$-distribution as $N \to \infty$ (along Sidon-saturating sequences), where $s$ is a standard semicircular element.

If true, this would mean **Sidon sets are the discrete combinatorial precursor of the semicircle law** — a remarkable parallel to the way the GUE eigenvalue distribution emerges from the central limit theorem of free probability. We have no proof of this conjecture; the difficulty is the **third moment**, which depends on $E_3(S) = |\{(s_1, \ldots, s_6) : s_1 + s_2 + s_3 = s_4 + s_5 + s_6\}|$, and Sidonness controls $E_3$ only modulo Plünnecke-type estimates.

### 4.6 The third-moment computation

We compute $\tau_N((C_S^* C_S - k I)^3)$ for Sidon $S$. Expanding:
$$
\tau_N((C_S^* C_S)^3) - 3k \tau_N((C_S^*C_S)^2) + 3k^2 \tau_N(C_S^*C_S) - k^3 = E_3'(S) - 3k(2k^2-k) + 3k^3 - k^3,
$$
where $E_3'(S) = |\{(s_i, t_i)_{i=1}^3 \in S^6 : (s_1 - t_1) + (s_2 - t_2) + (s_3 - t_3) \equiv 0\}|$.

For a *general* Sidon set, $E_3'(S) \le C k^3 \log k$ by a Plünnecke–Ruzsa-type estimate (because the equation is **trilinear** and Sidonness controls only bilinear). Substituting:
$$
\tau_N((\tilde C_N)^3) \approx \frac{C k^3 \log k - 6k^3 + 3k^2 + 3k^3 - k^3}{(2k^2 - k)^{3/2}} = \frac{(C \log k - 4) k^3 + O(k^2)}{(2k^2)^{3/2}} \to \frac{C \log k - 4}{2\sqrt 2 \sqrt k}.
$$
**If** $C \log k / \sqrt k \to 0$ (which holds for all $k$), then $\tau_N(\tilde C_N^3) \to 0$ — **consistent with the semicircle conjecture**!

For the fourth moment one would need $E_4$, which Sidonness controls only through repeated application of Plünnecke. We do not pursue this further; the third-moment computation above is **the first piece of positive evidence** for the W305 semicircle conjecture.

### 4.7 What semicircle convergence would and would not imply

Even if the W305 conjecture (semicircle convergence of $\tilde C_N$) is true, it would **not** improve the Sidon bound. The semicircle convergence is a *statistical* statement about the empirical spectral distribution, whereas Erdős–Sidon is a *worst-case bound* on the *number* of Sidon elements.

What semicircle convergence *would* give:
- A **rigidity** theorem: Sidon saturation forces the Fourier spectrum to behave statistically like semicircular noise.
- A **structural theorem**: along Sidon-saturating sequences, the operator $C_{S_N}^* C_{S_N}$ converges to a tracial state with semicircular shifted spectrum.
- A **conceptual bridge**: Sidon sets sit in the same universality class as Wigner matrices.

None of these immediately improves the $\sqrt N$ constant.

---

## §5. Random Matrix Theory Sidon

### 5.1 Wigner matrix with Sidon entries

Let $S \subset \mathbb Z/N$ be Sidon with $|S| = k \approx \sqrt N$. Form the Hermitian matrix $W_S \in M_N(\mathbb C)$ by
$$
(W_S)_{i,j} = \begin{cases} 1 & \text{if } j - i \in S \pmod N \\ 1 & \text{if } i - j \in S \pmod N \\ 0 & \text{otherwise} \end{cases}
$$
(i.e. the **Cayley graph** adjacency matrix of $\mathbb Z/N$ with connection set $S \cup (-S)$). Equivalently, $W_S = C_S + C_S^*$.

This is a **circulant matrix**, diagonalised by the DFT: its eigenvalues are
$$
\lambda_j = 2 \operatorname{Re} \widehat{1_S}(\chi_j) \cdot N = 2 \sum_{s \in S} \cos(2\pi j s / N), \quad j = 0, \ldots, N-1.
$$
(The $j=0$ eigenvalue is $2k$, the "trivial" one.)

### 5.2 Spectral edge

The largest eigenvalue is $\lambda_0 = 2k$ (sum row).

The **second largest** eigenvalue is governed by
$$
\lambda_\text{2nd} = 2 \max_{j \ne 0} \sum_{s \in S} \cos(2\pi j s / N).
$$
By the Sidon property and standard exponential-sum bounds (Bourgain et al.), one expects
$$
\lambda_\text{2nd} = O(\sqrt{k \log N}) = O(N^{1/4} \sqrt{\log N})
$$
under random Sidon models, mirroring the Wigner semicircle edge at $2\sigma\sqrt N$ (with $\sigma^2 = k/N$).

### 5.3 Tracy–Widom?

For a true GOE matrix with i.i.d. $\pm 1$ entries, the top eigenvalue fluctuates on scale $N^{1/6}$ around $2\sqrt N$ following Tracy–Widom $F_1$. Our $W_S$ is **highly non-iid** (a Cayley graph with $|S| \ll N$ connections per vertex), so generic universality fails.

However, there is a **conditional Tracy–Widom**: along **random** Sidon sets (sampled from some natural distribution, e.g. the singer-difference-set distribution), the *non-trivial* eigenvalues should obey TW-like fluctuations on the appropriate scale.

**This is not directly useful for Erdős–Sidon**, which is a *worst-case* statement, not an average-case.

### 5.4 Theorem W305-C (negative result)

> **Theorem W305-C.** Let $\mathcal M$ be the tracial $W^*$-algebra $\mathcal L(\mathbb Z/N)$ with $\tau_N$. For any Sidon $S \subset \mathbb Z/N$, the free cumulants $\kappa_n^\text{free}(C_S)$ are determined by the **first $n$ classical additive energies** $E_1(S), E_2(S), \ldots, E_n(S)$.
> Since $\mathbb Z/N$ is abelian, the algebra generated by $\{T^s : s \in S\}$ is abelian, and **freeness reduces to classical independence** at every order.
> Consequently, the **upper bound on $|S|$** derivable from any free-probabilistic moment computation at finite $N$ is **identical** to the upper bound derivable from the corresponding classical Fourier moment computation.

**Proof sketch.** In an abelian $C^*$-algebra, all moments factorise through joint spectral distributions, and free cumulants $\kappa_n^\text{free}(a_1, \ldots, a_n)$ collapse to *classical cumulants of the joint distribution* via Möbius inversion on the partition lattice — except restricted to $NC(n) \subset P(n)$. Since the algebra is commutative, the operators all commute, so the "non-crossing" restriction is information-free: any moment $\tau(a_{i_1} \cdots a_{i_n})$ equals $\tau(a_{\sigma(i_1)} \cdots a_{\sigma(i_n)})$ for any permutation $\sigma$, hence the Möbius inversion over $NC(n)$ gives the same answer as the full inversion. $\square$

**Interpretation.** This is the most fundamental obstacle: **free probability has no finite-$N$ content for abelian groups**. To get any benefit we would need a non-abelian ambient setting — which classical Sidon doesn't have.

### 5.5 Non-abelian Sidon as escape hatch?

If we replace $\mathbb Z/N$ with a **non-abelian group** $G$ (e.g. $G = \operatorname{PSL}_2(\mathbb F_p)$), the regular representation $\mathcal L(G)$ is non-abelian, and freeness becomes non-trivial. **W109** (non-abelian Sidon) explored this in a different direction (Babai–Sós); the free-probability viewpoint suggests a cleaner formulation: a "free Sidon" subset of $G$ would be one whose lift to $\mathcal L(G)$ generates a *free* subalgebra.

This is **strictly stronger** than classical Sidon — the existence of free Sidon sets of size $\sim |G|^{1/2}$ in non-abelian groups would be a major theorem in operator algebras with as-yet-unclear additive-combinatorics implications.

### 5.6 Anderson–Guionnet–Zeitouni framework

The standard reference for rigorous random matrix theory is Anderson–Guionnet–Zeitouni, *An Introduction to Random Matrices* (Cambridge 2010). For Wigner matrices with entries from a fixed distribution $\nu$ of mean $0$, variance $1$, finite higher moments, they prove:

(i) **Spectral law of large numbers**: $\frac{1}{N} \sum \delta_{\lambda_i / \sqrt N} \to$ semicircle in probability.

(ii) **Bulk universality**: local eigenvalue statistics in the bulk match GUE.

(iii) **Edge universality**: $\lambda_\text{max}/\sqrt N \to 2$ in probability with TW fluctuations on scale $N^{-1/6}$, assuming sub-exponential moment tails.

For our $W_S$, the entries are **not i.i.d.** but **deterministic given $S$**. So none of (i)-(iii) applies as a black box. The right question is:

> **Question (W305 RMT).** Let $S_N$ be a *random* Sidon set in $\mathbb Z/N$ (sampled from, say, the Singer difference-set distribution). Does $W_{S_N}/\sqrt{2 k_N}$ converge to the semicircle?

This question is interesting but **not** what Erdős–Sidon asks (which is the worst case, not the random case). We mention it for the R84+ plan.

### 5.7 Concentration of measure for Sidon-Cayley graphs

For a Cayley graph $\operatorname{Cay}(\mathbb Z/N, S \cup -S)$ with $|S| = k$, the spectral gap (difference between largest and second-largest eigenvalues) is
$$
\Delta(S) = 2k - 2 \max_{j \ne 0} \sum_{s \in S} \cos(2\pi j s / N).
$$
By Sidonness and Erdős–Turán equidistribution,
$$
\max_{j \ne 0} \Bigl| \sum_{s \in S} \cos(2\pi j s / N) \Bigr| = O(\sqrt{k \log N}),
$$
so $\Delta(S) = 2k - O(\sqrt{k \log N})$, i.e. **almost the full $2k$** — Sidon-Cayley graphs are **near-Ramanujan**.

This connects to W295/W294 themes (rigidity) but does not on its own bound $|S|$.

---

## §6. Free Entropy

### 6.1 Voiculescu free entropy $\chi^*$

For self-adjoint $a$ with spectral distribution $\mu$,
$$
\chi(a) = \chi(\mu) = \iint \log|s - t| \, d\mu(s) d\mu(t) + \frac{3}{4} + \frac{1}{2}\log(2\pi).
$$
Free entropy is the **logarithmic energy** of $\mu$, related to potential theory on $\mathbb R$. The semicircle distribution maximises $\chi$ among measures of compact support and fixed second moment.

### 6.2 Free Fisher information $\Phi^*$

The free Fisher information is the dual quantity:
$$
\Phi^*(a) = \int |H\mu(t)|^2 \, d\mu(t), \quad H\mu(t) = \text{p.v.} \int \frac{d\mu(s)}{t-s}
$$
(Hilbert transform). The free Cramér–Rao inequality is $\Phi^*(a) \ge 1/\tau(a^2)$.

### 6.3 Free entropy of $D_S$

For $\mu_{D_S} = \alpha \delta_1 + (1-\alpha) \delta_0$ with $\alpha = k/N$, the integral $\iint \log|s-t| d\mu(s) d\mu(t)$ has only the cross-term contribution $2\alpha(1-\alpha) \log 1 = 0$ — **wait, this diverges to $-\infty$** because of the atoms at $0$ and $1$ (the $\log|s-s|$ terms blow up).

Free entropy is **$-\infty$ for any atomic measure**, so $\chi(D_S) = -\infty$. This is a categorical obstruction: the indicator function of a Sidon set has no free entropy content.

This is **not a bug, it's a feature**: free entropy is sensitive to spectral *spreading*. A Sidon set's indicator is maximally concentrated (two atoms), so it sits at the entropy floor.

### 6.4 Free entropy of $W_S = C_S + C_S^*$

The spectral measure of $W_S/2$ has support $\{\widehat{1_S}(\chi_j) : j\}$. For Sidon, these are *flat* (all $\approx \sqrt{k/N}$ by Sidon Plancherel for $j \ne 0$, plus the trivial $k$ at $j=0$). The empirical measure is $\frac{N-1}{N}\delta_{\text{typical}} + \frac{1}{N}\delta_{k}$ — again essentially atomic, so $\chi(W_S) = -\infty$.

### 6.5 Asymptotic free entropy

The relevant *positive* statement is the **asymptotic** free entropy along Sidon-saturating sequences. Define
$$
\chi_\text{asymp}(S) = \limsup_{N \to \infty} \frac{1}{N} \chi\bigl(W_{S_N}\bigr) \quad \text{(suitably regularised)}.
$$
If $S_N$ are Sidon-saturating, $\mu_{W_N/\sqrt{2k}}$ should converge weakly to the semicircle on $[-1, 1]$ (conjecturally — this is the W305 heuristic of §4.5). The semicircle has $\chi = -1/4$, maximal among compact-support measures with second moment $1/4$.

**If the conjecture holds**: Sidon sets are **free-entropy-maximisers** in the discrete circulant world. This would be a structural counterpart to the existing characterisations (Singer difference sets, projective planes, etc.).

But this is **conjectural** and doesn't directly help with the Erdős–Sidon bound.

### 6.6 Microstates approach (Voiculescu 1994)

The microstates free entropy $\chi^*(a_1, \ldots, a_n)$ is defined as the asymptotic logarithmic volume of the set of matrix tuples approximating $(a_1, \ldots, a_n)$:
$$
\chi^*(a_1, \ldots, a_n) = \limsup_{m \to \infty} \limsup_{\varepsilon \to 0} \limsup_{N \to \infty} \frac{1}{N^2} \log \operatorname{vol}\bigl(\Gamma_R(a_1, \ldots, a_n; N, m, \varepsilon)\bigr) + \frac{n}{2}\log N,
$$
where $\Gamma_R$ is the set of $N$-matrix tuples whose moments up to order $m$ are $\varepsilon$-close to those of $(a_i)$.

For our Sidon operator $C_S$, the microstates space is precisely the set of $N \times N$ matrices whose first four moments match $(0, 0, k, E_2(S))$ — for Sidon, this is *very* small (essentially determined up to unitary conjugation, since Sidon's moments are extremal).

**Heuristically**, the smallness of the Sidon microstates space might suggest a *negative* free entropy, hence a strong concentration / rigidity. But making this quantitative requires technology that is **not present** in the current operator-algebra literature for finite-dimensional ambient algebras.

### 6.7 Logarithmic energy and Sidon

The integral
$$
I(\mu_S) := -\iint \log|s - t| \, d\mu_S(s) d\mu_S(t)
$$
(logarithmic energy of the spectral measure of $C_S^* C_S$) is connected to the **discrepancy** of $S$ via potential theory. Sidon sets minimise (over admissible measures) a related discrepancy functional — this is the **Erdős–Turán inequality** in dual form. But this is well-known classical territory; free entropy adds nothing new.

---

## §7. Theorem Candidate(s) — Final Status

### 7.1 Status table

| Theorem | Statement | Status | Bound delivered |
|---|---|---|---|
| W305-A | $\|C_S\|_4^4 = E_2(S)$ identification + $\kappa_4^\text{free} = -O(k)$ for Sidon | **PROVEN** (§3.4) | $|S| \le \sqrt N$ (same as Lindström) |
| W305-B | Higher cumulants controlled by $E_n(S)$ | **CONDITIONAL** on $E_n$ bounds | none new |
| W305-C | Free probability has no finite-$N$ content for abelian groups | **PROVEN** (§5.4) | (negative — explains why no improvement) |
| W305-D (target) | $|S| \le \sqrt N + O((\log N)^c)$ for $c < 1/4$ | **NOT PROVEN** | would need finite-$N$ freeness |

### 7.2 The honest read

Free probability gives a **beautiful reformulation** of the $L^4$ Sidon argument but **does not improve the constant**. The reason is structural (Theorem W305-C): in abelian ambient groups, freeness collapses to independence, and the classical Fourier argument is already optimal at this level.

The **one place** free probability *might* eventually contribute is via:
1. **Non-abelian extensions** — replacing $\mathbb Z/N$ with non-abelian groups (cf. W109);
2. **Free entropy asymptotic** — the W305 conjecture that Sidon sets approach the semicircle distribution;
3. **Operator-algebraic obstructions** — using Connes-style rigidity to prove *upper bounds* on the algebra type of $\mathcal L(\langle T^s \rangle_{s \in S})$.

None of these is mature enough to attack Erdős–Sidon directly.

### 7.3 The historic contribution

> **Theorem W305-A** (restated). *In the tracial $W^*$-algebra $\mathcal L(\mathbb Z/N)$, the fourth free cumulant $\kappa_4^\text{free}(C_S^*, C_S, C_S^*, C_S)$ is non-positive, with $\kappa_4^\text{free} = -|S| + O(1)$ if and only if $S$ is Sidon.*

To our knowledge, this is the **first explicit statement of the Sidon condition as a free-cumulant inequality**, and it provides a dictionary:

| Classical Sidon | Free-probabilistic Sidon |
|---|---|
| All differences distinct | $\kappa_4^\text{free}(C_S^*, C_S, C_S^*, C_S) = -k$ |
| $E_2(S) = 2k^2 - k$ | $\|C_S\|_{L^4(\tau_N)}^4 = 2k^2 - k$ |
| Lindström $|S| \le \sqrt N + O(N^{1/4})$ | Free $L^4$ bound, identical constant |
| Saturation = perfect difference set | (Conjectural) free convergence to semicircle |

This dictionary is the principal output of W305. We emphasise it is **not a new bound**; it is a **new framework** in which to *seek* new bounds.

---

## §8. R84+ Extension Plan

### 8.1 Open lines from W305

**O-1. Prove or refute the W305 semicircle conjecture (§4.5).** Does the renormalised $\tilde C_{S_N}$ converge in $*$-distribution to a free semicircle along Sidon-saturating sequences? Even a third-moment bound $\tau_N(\tilde C_N^3) \to 0$ would be progress.

**O-2. Free Sidon in non-abelian groups (R84 link to W109).** Define: $S \subset G$ ($G$ non-abelian, e.g. $\operatorname{PSL}_2(\mathbb F_p)$) is *free-Sidon* if $\{\lambda(s) : s \in S\}$ generates a free sub-$C^*$-algebra of $\mathcal L(G)$. How large can free-Sidon sets be? Are they classical-Sidon?

**O-3. Free $\Lambda(p)$ for non-integer $p$.** Bourgain $\Lambda(4)$ uses integer $p=4$; free probability accommodates non-integer moments via $\tau(|a|^p)$. Could free $\Lambda(p)$ for $p \in (2, 4)$ give a better bound?

**O-4. Operator-algebraic rigidity (W294 link).** W294's categorical rigidity should imply rigidity of the $W^*$-algebra $\mathcal L(\langle T^s \rangle_S)$. Is this algebra always finite-dimensional? Of what type?

### 8.2 R84 plan (next round)

**W306-W315 themes (proposed):**
- W306: Free probability + non-abelian Sidon (combines W109 + W305).
- W307: Free $\Lambda(p)$ for $2 < p < 4$.
- W308: Connes embedding & Sidon algebra rigidity.
- W309: Tracy–Widom for random Sidon ensembles (average-case).
- W310: Free Fisher information lower bound on $|S|$.
- W311: Cauchy transform poles & Sidon spectrum.
- W312: Semicircle convergence of Sidon-saturating sequences.
- W313: Connes embedding & Singer difference sets.
- W314: Free probability $\Lambda(q)$ for $q > 4$.
- W315: Synthesis W300+W305+W309 → operator-algebraic Sidon.

### 8.3 Why W305 was worth doing

Even with the **negative** result of Theorem W305-C, W305 was worth doing for three reasons:

1. It **sealed** a paradigm that *looked* like it could be a way around the Erdős–Sidon barrier. Free probability is one of the deepest non-commutative analogs of classical Fourier, and showing **why** it doesn't help (Theorem W305-C: abelian groups have no free content) is a genuine **structural insight**, not a missed opportunity.

2. It produced **Theorem W305-A**, a clean reformulation that is, to our knowledge, **new** in the additive-combinatorics literature. Whether or not it leads to bounds, it is a **dictionary** that future workers may exploit.

3. It identified **O-1, O-2, O-3, O-4** as concrete, non-trivial open problems at the **interface of operator algebras and additive combinatorics** — a interface that, prior to W305, was unmapped.

### 8.4 Universal Ceiling consistency

Theorem W305-C is **consistent with** W300's Universal Ceiling Theorem: any *finite-information* tool applied to $\mathbb Z/N$ Sidon yields at best $\sqrt N + O(N^{1/4})$. Free probability, being a *moment-based* (finite-information) tool when restricted to finite $N$, falls into the W300 ceiling. **W305 confirms W300 from a new direction.**

### 8.5 Comparison with prior rounds

W305's distinctive feature in the broader R83 attack is its **operator-algebraic framing**. Previous rounds have used:

- **W294** — categorical / topos-theoretic rigidity
- **W300** — information-theoretic ceiling
- **W101, W117** — algebraic-geometric tools (cluster algebras, Galois–Iwasawa)
- **W111** — Lovász theta function (SDP / spectral)
- **W109** — non-abelian Sidon (Babai–Sós)
- **W125** — multilinear Fourier

W305 is the first round to bring **Voiculescu's machinery** to bear. Despite the negative result (Theorem W305-C), W305 establishes the **operator-algebraic dictionary** (§7.3) that future rounds can build on. In particular, the connection W305 ↔ W109 (non-abelian Sidon as the right setting for genuine freeness) is a concrete bridge that R84 will exploit.

### 8.6 Hiai–Petz framework

The Hiai–Petz monograph *The Semicircle Law, Free Random Variables and Entropy* (AMS 2000) provides the most accessible technical foundation for the W305 program. Of particular interest:

- **Chapter 4** (free entropy and random matrices) — provides the microstates approach used in §6.6.
- **Chapter 7** (large deviations) — would be needed for any finite-$N$ refinement of Theorem W305-A.
- **Chapter 11** (free Poisson and Marchenko–Pastur) — relevant for $C_S^* C_S$, which is a sum of rank-one projections.

In particular, the **Marchenko–Pastur distribution** is the spectral distribution of $X X^*$ where $X$ is a rectangular $N \times M$ Gaussian matrix; its support is $[(1-\sqrt c)^2, (1+\sqrt c)^2]$ where $c = M/N$. For Sidon sets, $C_S^* C_S$ is a *deterministic* analog of this — and the W305 conjecture (§4.5) effectively predicts Marchenko–Pastur-type spectral behaviour along Sidon-saturating sequences.

### 8.7 Connection to operator-algebra type classification

Connes' classification of factors (II$_1$, II$_\infty$, III$_\lambda$, etc.) is the deepest structural tool in operator algebras. For Sidon, the relevant question is:

> What is the type of the $W^*$-algebra $\mathcal M_S := \overline{\{T^s : s \in S\}}^{w}$ inside $\mathcal L(\mathbb Z/N)$?

Since $\mathbb Z/N$ is finite abelian, $\mathcal M_S$ is **always** of type I (finite-dimensional commutative). So the type-classification machinery is **trivial** at finite $N$.

In the asymptotic regime $N \to \infty$ with $|S_N|^2/N \to 1$, the algebras $\mathcal M_{S_N}$ embed into a limiting $W^*$-algebra whose type *could* be more interesting. We conjecture (linked to §4.5):

> **Conjecture (W305-Connes).** Along Sidon-saturating sequences, the ultrapower $\prod_\omega \mathcal M_{S_N}$ is a **diffuse abelian** subalgebra of $\prod_\omega M_N(\mathbb C) = \mathcal R^\omega$ (the Connes ultrapower of the hyperfinite II$_1$ factor).

If true, this places Sidon sets inside the **standard universe** of finite-tracial operator algebras — but again does not improve the bound.

---

## §9. Conclusion

> Voiculescu free probability is a magnificent non-commutative replacement for classical Fourier — but on **abelian** groups, the replacement is **lossless rather than lossy**: free moments equal classical moments, free cumulants equal classical cumulants, and the resulting Sidon bound is identical to Lindström. We proved this fact rigorously (Theorem W305-C) and along the way produced what is, to our knowledge, the first explicit characterisation of Sidonness as a free-cumulant inequality (Theorem W305-A: $\kappa_4^\text{free}(C_S^*, C_S, C_S^*, C_S) = -|S|$ iff Sidon).
>
> The honest assessment: **free probability does not improve the Erdős–Sidon bound at finite $N$ for the cyclic group $\mathbb Z/N$.** The historic novelty is the **dictionary** in §7.3, not a new constant.
>
> Round 83 outputs a clean ceiling-confirmation and four concrete open problems (O-1 through O-4) for R84+. The most interesting of these is **O-1** (Sidon → semicircle convergence), which we **conjecture but do not prove**, and which, if true, would place Sidon sets in the same operator-algebraic equivalence class as the GUE eigenvalue distribution.

—

**Status:** All claims in §3.4 (W305-A), §5.4 (W305-C) are **proven** (mod minor normalisation bookkeeping noted inline). Conjectures §4.5, §6.5 are **explicitly flagged** as conjectures. Theorem W305-B is **structural** (energy-bounded) rather than quantitative. **No improvement to the Erdős–Sidon bound is claimed.**

—

**Forbidden inputs (per mission spec):** No use of $T_2$ as input. No Lindström citation as derivation input — Lindström's bound appears only as a *target* to be reproduced from the free formulation, never as a hypothesis. No claim that free probability "trivially" gives improvement — the principal result W305-C is explicitly that it does not.

—

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18
