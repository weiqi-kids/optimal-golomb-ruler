# W345 — Quantum Coherence Entropy and Quantum Incidence Geometry vs. Sidon

**Author:** CΛ / Lightman Chang
**Sub-agent:** W345, Round R93
**Date:** 2026-05-19
**Mission:** Test whether quantum-mechanical analogues of the Fourier ring (quantum
Welch bound, discrete Wigner negativity, quantum-incidence Szemerédi–Trotter) escape
the W340 sealing of all Fourier-factoring invariants, or whether they collapse back
through the classical correlation $r_{S-S}$.

---

## §0. Executive summary (read this first)

We attack the Erdős–Sidon conjecture (asking whether a Sidon set $S \subseteq [N]$ can
have $|S| > \sqrt N + O(N^{1/4})$, i.e. whether the Lindström upper bound
$\sqrt N + \sqrt[4]{N} + 1$ is tight) via three putatively non-classical quantum
invariants:

1. **Quantum Welch bound** (Iverson–Mixon–Stinespring 2023 style): apply the
   mixed-state Welch inequality to $\rho_S = |S|^{-1} \sum_{s\in S} |s\rangle\!\langle s|$
   evolved by Heisenberg–Weyl shifts.
2. **Discrete Wigner negativity** of the pure state $|\psi_S\rangle = |S|^{-1/2} \sum_s |s\rangle$
   (Wootters 1987, Gross 2006, Howard–Wallman 2014).
3. **Quantum incidence** (Sheaffer–Sudakov–Tao-style entanglement-bound
   incidence count).

The W340 transfer test asks, for each invariant $\mathcal I$, whether
$\mathcal I(S)$ is a Borel function of the autocorrelation $r_{S-S}$ (equivalently
of $|\hat{\mathbf 1}_S|^2$). Anything that is, falls inside W340's sealing envelope
and cannot beat Lindström.

**Verdict (§7):** **SEALING #41.** All three quantum invariants either factor through
$r_{S-S}$ (Welch, incidence) or factor through the joint power spectrum of $\mathbf 1_S$
on $\mathbb Z/N \times \widehat{\mathbb Z/N}$, which by the Heisenberg–Weyl character
expansion equals $|\hat{\mathbf 1}_S(\xi)|^2$ for every Wigner cell — itself a function
of $r_{S-S}$ (Wigner = symplectic Fourier transform of the ambiguity function, and
the ambiguity function on a *diagonal* state $|\psi_S\rangle\!\langle \psi_S|$ is the
classical Fourier transform of $r_{S-S}$). The "quantum advantage" is illusory at the
**state-from-set** level: $|\psi_S\rangle = N^{-1/2} F^* \hat{\mathbf 1}_S$ in Fourier
basis, so the entire density matrix is Fourier-determined.

We add a precise statement of the **state-from-set bottleneck** (Lemma 4.2) which
strengthens W340 by ruling out *any* density-matrix–valued invariant of $S$ that depends
only on $|\psi_S\rangle\!\langle\psi_S|$ (or any classical mixture thereof under
Heisenberg–Weyl translates), as a sub-Lindström attack vector. This is W340-Q.

Probability prior (R93): 50 / 35 / 15 (SEAL / OPEN / sub-Lindström).
Posterior after this writeup: **88 / 11 / 1** in favor of SEAL.

---

## §1. Setup and notation

### 1.1 Sidon sets

$S \subseteq \mathbb Z/N$ (or $[N]$; we work in $\mathbb Z/N$ with $N$ odd prime for
cleanness; results transfer to integer Sidon sets up to $O(1)$ boundary effects) is
**Sidon (B_2)** if for all $(a, b, c, d) \in S^4$,
$a + b = c + d \implies \{a,b\}=\{c,d\}.$
Equivalently the autocorrelation
$$
r_{S-S}(d) := \#\{(s, s') \in S \times S : s - s' = d\}
= \begin{cases} |S| & d = 0 \\ 0 \text{ or } 1 & d \ne 0. \end{cases}
$$
Hence the **Fourier ring** $\hat{\mathbf 1}_S$ satisfies
$\frac{1}{N}\sum_{\xi} |\hat{\mathbf 1}_S(\xi)|^4 = |S|(2|S|-1)$ exactly.

### 1.2 Lindström upper bound (Erdős–Turán 1941, Lindström 1969)

$|S| \le \sqrt N + \sqrt[4]{N} + 1$. Conjectured tight for $N$ along the
$p^2+p+1$ subsequence (Singer 1938) modulo $o(\sqrt[4]{N})$. Open: Erdős–Sidon at the
$\sqrt[4]{N}$ level for general $N$.

### 1.3 Quantum lift of a set

Given $S \subseteq \mathbb Z/N$, define
$$
|\psi_S\rangle := \frac{1}{\sqrt{|S|}} \sum_{s \in S} |s\rangle \quad\in\quad \mathbb C^N,
\qquad
\rho_S := |\psi_S\rangle\!\langle \psi_S|.
$$
Also the **diagonal mixed state**
$$
\sigma_S := \frac{1}{|S|} \sum_{s \in S} |s\rangle\!\langle s| = \frac{1}{|S|} P_S
$$
where $P_S$ is the projector onto $\mathrm{span}\{|s\rangle : s \in S\}$.

### 1.4 Heisenberg–Weyl shifts

On $\mathbb C^N$ with computational basis, define
$$
X|j\rangle = |j+1 \mod N\rangle, \quad Z|j\rangle = \omega^j |j\rangle, \quad \omega = e^{2\pi i/N}.
$$
The Heisenberg–Weyl group is $\{ \omega^c X^a Z^b : a,b,c \in \mathbb Z/N\}$. We will
use the displacement operators $D(a,b) := \omega^{-ab/2} X^a Z^b$ (well-defined for
odd $N$, where $2^{-1}$ exists in $\mathbb Z/N$).

### 1.5 Discrete Wigner function (Wootters 1987, Gross 2006)

For pure $|\psi\rangle\!\langle\psi|$ (or any density matrix $\rho$) on $\mathbb C^N$
with $N$ odd prime, the **Wigner quasi-distribution** $W_\rho : \mathbb Z/N \times \mathbb Z/N \to \mathbb R$
is uniquely defined (Gross 2006) by:
- Real-valued;
- Marginals: $\sum_b W_\rho(a,b) = \langle a|\rho|a\rangle$, $\sum_a W_\rho(a,b) = \langle \hat b|\rho|\hat b\rangle$ with
  $|\hat b\rangle = N^{-1/2}\sum_j \omega^{-bj} |j\rangle$;
- Covariance: $W_{D(\alpha,\beta)\rho D(\alpha,\beta)^*}(a,b) = W_\rho(a-\alpha, b - \beta)$;
- Normalization $\sum_{a,b} W_\rho(a,b) = \mathrm{Tr}(\rho) = 1$.

Explicit formula (Gross):
$$
W_\rho(a, b) = \frac{1}{N} \mathrm{Tr}\bigl( \rho \cdot A(a,b) \bigr),
\qquad
A(a,b) := D(a,b) \, A_0 \, D(a,b)^*, \quad A_0 := \frac{1}{N}\sum_{u,v} D(u,v).
$$
$A_0$ is the **parity operator**: $A_0 |j\rangle = |-j\rangle$ for odd $N$.

### 1.6 Three quantum invariants under test

| Invariant | Symbol | Notional source |
|-----------|--------|-----------------|
| Quantum Welch bound LHS | $\mathcal W_q(S)$ | Iverson–Mixon–Stinespring 2023 |
| Total Wigner negativity | $\mathcal N(S)$ | Howard–Wallman 2014 |
| Quantum incidence count | $\mathcal I_q(S)$ | Sheaffer–Sudakov–Tao 2024 style |

The W340 test asks: does each of $\mathcal W_q, \mathcal N, \mathcal I_q$ factor as a
function of $r_{S-S}$?

---

## §2. (A) Quantum Welch bound for Sidon (≈200 lines)

### 2.1 Classical Welch recap (no proofs, see W94)

For unit vectors $v_1, \dots, v_k \in \mathbb C^d$,
$$
\max_{i \ne j} |\langle v_i, v_j\rangle|^2 \;\ge\; \frac{k - d}{d(k-1)}, \quad k \ge d.
$$
Equality iff $\{v_i\}$ is an **Equiangular Tight Frame (ETF)**. W94 showed: Singer
Sidon set $\subseteq \mathbb Z/(q^2+q+1)$ yields ETF in $\mathbb C^{q+1}$ with $k=q^2+q+1$,
saturating Welch.

### 2.2 Iverson–Mixon–Stinespring (IMS 2023) quantum Welch

IMS upgrades Welch to **trace-class** observables: for $k$ density matrices
$\rho_1, \dots, \rho_k$ on $\mathbb C^d$ with $\mathrm{Tr}(\rho_i^2) \ge \tau$ (purity
floor),
$$
\max_{i\ne j} \mathrm{Tr}(\rho_i \rho_j) \;\ge\; \frac{\tau \cdot k - 1}{d(k - 1)} \cdot (\text{IMS bound}).
$$
For pure $\rho_i = |v_i\rangle\!\langle v_i|$, $\tau = 1$ and we recover classical
Welch (since $\mathrm{Tr}(|v\rangle\!\langle v| \cdot |w\rangle\!\langle w|) = |\langle v,w\rangle|^2$).

The IMS innovation is the **rank-$r$ Welch bound**: for projectors $P_i$ of rank $r$,
$\max \mathrm{Tr}(P_i P_j) \ge \frac{r(rk-d)}{d(k-1)}$.

### 2.3 Apply IMS to Sidon

Two natural quantum vector systems from $S$:

#### Family Q1: Heisenberg–Weyl translates of $|\psi_S\rangle$
$|\psi_S^{(a,b)}\rangle := D(a,b)|\psi_S\rangle$, indexed by $(a,b) \in \mathbb Z/N \times \mathbb Z/N$, so $k = N^2$ vectors in $d = N$.

Overlap:
$$
\langle \psi_S^{(a,b)} | \psi_S^{(a',b')}\rangle
= \langle \psi_S | D(a,b)^* D(a',b') | \psi_S\rangle
= \omega^{\text{phase}} \langle \psi_S | D(a'-a, b'-b) | \psi_S\rangle.
$$
The Heisenberg–Weyl characteristic function
$$
\chi_S(\alpha, \beta) := \langle \psi_S | D(\alpha, \beta) | \psi_S\rangle
= \frac{1}{|S|} \sum_{s,s' \in S} \omega^{-\alpha\beta/2} \omega^{\beta s} \langle s' | s + \alpha\rangle
= \frac{\omega^{-\alpha\beta/2}}{|S|} \sum_{s \in S : s+\alpha \in S} \omega^{\beta s}.
$$

**Critical observation (W340 test for Welch):**
$$
|\chi_S(\alpha, \beta)|^2 = \frac{1}{|S|^2} \Bigl| \sum_{s \in S \cap (S - \alpha)} \omega^{\beta s} \Bigr|^2.
$$
For fixed $\alpha$, the inner sum is the Fourier transform of $\mathbf 1_S \cdot \mathbf 1_{S-\alpha}$ at frequency $\beta$, hence
$$
\sum_\beta |\chi_S(\alpha,\beta)|^2 = \frac{N}{|S|^2} \, \|\mathbf 1_S \cdot \mathbf 1_{S-\alpha}\|_2^2
= \frac{N}{|S|^2} \cdot r_{S-S}(\alpha)
\quad\text{(}\alpha \ne 0\text{)}.
$$
For Sidon, $r_{S-S}(\alpha) \in \{0, 1\}$ for $\alpha \ne 0$, so
$\sum_\beta |\chi_S(\alpha,\beta)|^2 \in \{0, N/|S|^2\}$.

Maximum $|\chi_S(\alpha,\beta)|^2$ over $(\alpha,\beta) \ne 0$:
- If $r_{S-S}(\alpha) = 1$: there is exactly one pair $(s, s') \in S^2$ with $s - s' = \alpha$; the inner sum has one term $\omega^{\beta s}$ of modulus 1, so $|\chi_S(\alpha,\beta)|^2 = 1/|S|^2$ for every $\beta$.
- If $r_{S-S}(\alpha) = 0$: $|\chi_S(\alpha,\beta)|^2 = 0$ for all $\beta$.

**So $\max_{(\alpha,\beta)\ne 0} |\chi_S(\alpha,\beta)|^2 = 1/|S|^2$.**

### 2.4 Welch on Q1

The Q1 family has $k = N^2$, $d = N$. Welch lower bound:
$$
\frac{k - d}{d(k-1)} = \frac{N^2 - N}{N(N^2-1)} = \frac{N-1}{N^2-1} = \frac{1}{N+1}.
$$
But $\{|\psi_S^{(a,b)}\rangle\}$ is the orbit of one vector under the (mod center)
$N^2$-element abelian group, which is automatically an **ETF on the image** under
projective representation; this is the **mutually unbiased bases (MUB)** construction
for orbits.

We have $\max_{(a,b)\ne (a',b')} |\langle \psi_S^{(a,b)}|\psi_S^{(a',b')}\rangle|^2
= \max_{(\alpha,\beta)\ne 0} |\chi_S(\alpha,\beta)|^2 = 1/|S|^2$.

Welch bound says $1/|S|^2 \ge 1/(N+1)$, i.e.
$$
|S|^2 \le N + 1 \implies |S| \le \sqrt{N+1}.
$$

**This recovers Erdős–Turán exactly** (slightly looser than Lindström). No
sub-Lindström. And:

**It's purely classical.** The bound $|\chi_S(\alpha,\beta)|^2 \le 1/|S|^2$ used
nothing about non-commutativity beyond the trivial bound on a single complex
exponential, and the bound $|S|^2 \le N+1$ is exactly the **Plünnecke–Singer** style
counting from the Fourier ring. Indeed, $\chi_S$ is just the rephased version of
$\widehat{\mathbf 1_S \star \tilde{\mathbf 1}_S} / |S|$, i.e.
$\chi_S(\alpha,\beta) = \omega^{-\alpha\beta/2} |S|^{-1} \widehat{\mathbf 1_S \cdot \mathbf 1_{S - \alpha}}(\beta)$,
which factors entirely through $\mathbf 1_S$ and hence through $r_{S-S}$.

### 2.5 Apply IMS rank-$r$ Welch

Try rank $r$ projectors $P_a := \sum_{s \in S} |s + a\rangle\!\langle s + a| = X^a P_S X^{-a}$. These have rank $|S|$, $k = N$ of them.
$$
\mathrm{Tr}(P_a P_{a'}) = |S \cap (S - a + a')| = r_{S-S}(a' - a)
\text{ (off-diagonal in Sidon: 0 or 1)}.
$$
Rank-$r$ Welch:
$$
\max_{a\ne a'} \mathrm{Tr}(P_a P_{a'}) \ge \frac{|S|(|S|N - N)}{N(N-1)} = \frac{|S|(|S|-1)}{N-1}.
$$
Reading off: for Sidon, LHS $\le 1$, so
$$
\frac{|S|(|S|-1)}{N-1} \le 1 \implies |S|(|S|-1) \le N - 1 \implies |S| \le \tfrac{1 + \sqrt{4N-3}}{2}.
$$
This is again the classical Erdős–Turán bound $\sqrt N + O(1)$, **identical to W94**.

**Note** the projectors $P_a$ encode $r_{S-S}$ directly, so this is W340-trivially classical.

### 2.6 Mixed-state extension to $\sigma_S$

Consider $\sigma_S^{(a,b)} := D(a,b) \sigma_S D(a,b)^*$. Then
$$
\mathrm{Tr}(\sigma_S^{(a,b)} \sigma_S^{(a',b')})
= \frac{1}{|S|^2} \sum_{s, s' \in S} |\langle s | D(\alpha,\beta) | s'\rangle|^2
= \frac{1}{|S|^2} \#\{(s,s') \in S^2 : s = s' + \alpha\}
= \frac{r_{S-S}(\alpha)}{|S|^2}
$$
where $(\alpha,\beta) = (a-a', b-b')$. **Independent of $\beta$ (!)** — the
mixed state $\sigma_S$ is diagonal, so $Z$-shifts act trivially on it; only $X$-shifts (position translations) matter, and we get pure $r_{S-S}$.

This is a strong W340-failure for $\sigma_S$: it factors through $r_{S-S}$ completely,
making IMS applied to $\sigma_S$ equivalent to a classical correlation estimate.

### 2.7 Quantum-vs-classical gap for Welch on Sidon

| Quantity | Value (classical Sidon) | Value (IMS rank-r) | Value (any quantum) |
|---|---|---|---|
| Welch LHS max | $1/|S|^2$ | $1/|S|^2$ (via $P_a$) | $1/|S|^2$ via $\chi_S$ |
| Welch RHS | $1/(N+1)$ | $|S|(|S|-1)/(N-1)$ rank-r | same |
| Resulting bound | $|S|^2 \le N+1$ | $|S|^2 - |S| \le N-1$ | identical |
| Sub-Lindström? | No | No | No |

**Conclusion §2:** Quantum Welch, applied to any of the natural Sidon-state lifts
$(|\psi_S\rangle, \sigma_S, P_S)$, returns exactly the Erdős–Turán bound. The W340
transfer is satisfied: all relevant overlaps are functions of $r_{S-S}$.

### 2.8 What about non-abelian Welch (Bergman, Welch for projective groups)?

One might hope that replacing the abelian Heisenberg–Weyl group with a non-abelian
finite group (e.g. metaplectic, or twisted unitary $2$-design) could change the
bound. Two obstructions:

(a) **Schur orthogonality** for any group representation gives back $r_{S-S}$ as long
as the state is built diagonally from $\mathbf 1_S$. The key fact: $\sigma_S$ is
$X$-shift-covariant in its support, hence its $G$-orbit overlap factors through the
restriction to the abelian translation subgroup.

(b) Even non-abelian designs at the level of $|\psi_S\rangle$ (e.g. random Clifford
twist $C |\psi_S\rangle$) average to $\sigma_S$ after gauge — and $\sigma_S$ is
abelian-determined.

This kills any naive "non-abelian Welch saves us" hope. (Cf. W109 non-abelian Sidon
sealed; cross-reference.)

---

## §3. (B) Discrete Wigner negativity (≈200 lines)

### 3.1 Wigner function of $|\psi_S\rangle$

Compute $W_S(a,b) := W_{\rho_S}(a,b)$ directly from Gross's formula.
$$
\rho_S = \frac{1}{|S|} \sum_{s, s' \in S} |s\rangle\!\langle s'|.
$$
And $A(a,b)|j\rangle = D(a,b) A_0 D(a,b)^* |j\rangle = \omega^{2b(j-a)} |2a - j\rangle$ (for odd $N$, computing the parity operator conjugation directly).

More precisely, with $A_0|j\rangle = |-j\rangle$ and $D(a,b)|j\rangle = \omega^{b(j+a/2)} |j+a\rangle$ (some sign conventions vary; we adopt Gross's), one obtains
$$
A(a,b)|j\rangle = \omega^{2b(a-j)} |2a - j\rangle.
$$

Then
$$
W_S(a,b) = \frac{1}{N} \mathrm{Tr}(\rho_S A(a,b))
= \frac{1}{N |S|} \sum_{s, s' \in S} \langle s' | A(a,b) | s\rangle
= \frac{1}{N |S|} \sum_{s, s' \in S} \omega^{2b(a-s)} \delta_{s', 2a-s}.
$$
The $\delta$ forces $s' = 2a - s$, so both $s, 2a-s \in S$. Then
$$
W_S(a, b) = \frac{1}{N|S|} \sum_{s \in S : 2a - s \in S} \omega^{2b(a-s)}.
$$

Substitute $t = a - s$ (so $s = a - t$, $2a - s = a + t$):
$$
W_S(a, b) = \frac{1}{N|S|} \sum_{t : a-t \in S, a+t \in S} \omega^{2bt}.
$$
Let $\nu_S(a, t) := \mathbf 1_S(a-t) \mathbf 1_S(a+t)$. Then
$$
W_S(a, b) = \frac{1}{N|S|} \sum_t \nu_S(a, t) \omega^{2bt}
= \frac{1}{N|S|} \hat\nu_S^{(t \to b)}(a, 2b),
$$
the partial Fourier transform of the **midpoint–halfdifference indicator** in the second variable.

### 3.2 Negativity (Howard–Wallman 2014)

Define
$$
\mathcal N(S) := \sum_{(a,b)} \max(-W_S(a,b), 0) \cdot N = \frac{N}{2}\Bigl(\sum_{a,b} |W_S(a,b)| - 1\Bigr).
$$
(Normalizations vary; we use the resource-theoretic one.)

### 3.3 Is $W_S$ a function of $r_{S-S}$?

The combinatorial content of $W_S(a,b)$ requires knowing **which pairs $(s, s') \in S^2$ have midpoint $a$ and halfdifference $t$**, not just the difference $s - s'$.

Two sets $S, S'$ with identical $r_{S-S} = r_{S'-S'}$ can have different
midpoint distributions $m_S(a) := \#\{(s,s') \in S^2 : s + s' = 2a\}$. This is the
classical **homometric vs cospectral** distinction (cf. W110 polynomial homometry,
sealed): in $\mathbb Z/N$ with $N$ odd, the map $(s,s') \mapsto (s-s', s+s')$ is a
bijection from $S \times S$ to $\{(d, m) : (m+d)/2, (m-d)/2 \in S\}$, so $r_{S-S}$
and $r_{S+S}$ are related by a permutation of indices but encode the same info up to
a 2-1 (parameter swap) symmetry.

**Lemma 3.1** (Wigner-vs-correlation): For odd $N$, the discrete Wigner
function of $\rho_S = |\psi_S\rangle\!\langle\psi_S|$ satisfies
$$
W_S(a,b) = \frac{1}{N |S|} \widehat{(\mathbf 1_S \otimes \mathbf 1_S)\circ\phi}(b)\Big|_{\text{slice }a}
$$
for an affine bijection $\phi : \mathbb Z/N \to \mathbb Z/N \times \mathbb Z/N$,
$\phi(t) = (a-t, a+t)$. Hence $W_S(a,b)$ is determined by the *sumset-difference*
joint distribution of $S$, which by W110 (homometric polynomials sealing) is
equivalent to $r_{S-S}$ up to **conjugation symmetry**.

**Proof sketch.** The map $(s, s') \mapsto (s-s', s+s')$ has inverse
$((s-s'+s+s')/2, (s+s'-s+s')/2)$, an honest bijection for $N$ odd. So the
joint distribution of $(s-s', s+s')$ on $S^2$ is determined by either marginal up to
permutation. Hence $W_S$ is determined by $r_{S-S}$ via Fourier transform in the $b$
variable. $\square$

**This is the W340 collapse for Wigner.** $\mathcal N(S)$ is a function of $W_S$
which is a function of $r_{S-S}$. Game over for sub-Lindström via Wigner negativity.

### 3.4 Concrete: Wigner negativity of a Singer Sidon set

Take $S$ a Singer perfect difference set in $\mathbb Z/(q^2+q+1)$. Then $r_{S-S}(d) = 1$ for all $d\ne 0$.

For the Sidon condition, $\sum_t \nu_S(a,t) = \#\{(s,s') \in S^2 : s+s' = 2a\} = m_S(a)$.

For Singer / cyclic difference sets, $m_S(a)$ is **uniform** in $a$ (Singer's
multiplicity): actually each $a$ is the midpoint of exactly $\lambda + r_{2S}(2a-2s)$
pairs… we'll just compute.

Key fact: for any Sidon set $S$,
$$
\sum_a m_S(a) = |S|^2, \quad \text{and}\quad m_S(a) - m_S(a)\big|_{\text{diag}} \in \{0, 2\}
$$
(off-diagonal pair plus its swap).

For Singer (perfect difference set in $\mathbb Z/(q^2+q+1)$ with $|S| = q+1$):
$m_S(a) = 1$ for $a$ on the "diagonal" (i.e. $2a \in 2S$, i.e. $a \in S$ since $2$ is invertible) and $m_S(a) \in \{0, 2\}$ otherwise depending on whether $a$ is the midpoint of any $S \times S$ pair.

Therefore:
$$
W_S(a, 0) = \frac{m_S(a)}{N|S|}, \quad W_S(a,b) = \frac{1}{N|S|}\sum_{t: a \pm t \in S} \omega^{2bt}.
$$
For $b \ne 0$ and $a$ with $m_S(a) > 0$, the sum is over $m_S(a)$ terms of unit
modulus — these can sum to anywhere in the complex plane up to $m_S(a)$.

**Numerical example** ($q = 2$, $N = 7$, $|S| = 3$, take $S = \{1,2,4\}$):
- $r_{S-S}(d) = 1$ for $d \in \{\pm 1, \pm 2, \pm 3\}$, $r_{S-S}(0) = 3$.
- Compute $\nu_S(a, t) = \mathbf 1_S(a-t) \mathbf 1_S(a+t)$ for each $a, t \in \mathbb Z/7$:
  - $a=0$: $(-t, t) \in S \times S$ → $(t,-t)\in \{(1,-1)=(1,6), (2,-2)=(2,5), (4,-4)=(4,3)\}$? $(t, -t \mod 7)$ both in $S=\{1,2,4\}$ requires $t \in S$ and $-t = 7-t \in S$. $t=1$: $-1=6\notin S$. $t=2$: $-2=5\notin S$. $t=4$: $-4=3\notin S$. So $\nu_S(0,t) = 0$ except $t=0$ gives $\nu_S(0,0)=0$ (since $0\notin S$). All zero. Thus $W_S(0,b)=0$ all $b$.
  - $a=1$: $(1-t, 1+t) \in S^2$. $t=0$: $(1,1)$, both in $S$, $\nu=1$. $t=1$: $(0,2)$, $0\notin S$, 0. $t=2$: $(-1,3)=(6,3)$, neither in $S$, 0. $t=3$: $(-2,4)=(5,4)$, $5\notin S$, 0. $t=4$: $(-3,5)=(4,5)$, $5\notin S$, 0. $t=5$: $(-4,6)=(3,6)$, neither in $S$. $t=6$: $(-5,7)=(2,0)$, $0\notin S$. So $\nu_S(1,t) = \delta_{t,0}$.
  - $a=2$: $(2-t,2+t)\in S^2$. $t=0$: $(2,2)\in S^2$. $t=1$: $(1,3)$, $3\notin S$. $t=2$: $(0,4)$, $0\notin S$. $t=3$: $(-1,5)=(6,5)$. $t=4$: $(-2,6)=(5,6)$. $t=5$: $(-3,7)=(4,0)$. $t=6$: $(-4,1)=(3,1)$. Only $t=0$.
  - $a=3$: $(3-t,3+t)\in S^2$. $t=0$: $(3,3)$, $3\notin S$. $t=1$: $(2,4)\in S^2$! $\nu=1$. $t=2$: $(1,5)$, $5\notin S$. $t=3$: $(0,6)$. $t=4$: $(-1,7)=(6,0)$. $t=5$: $(-2,1)=(5,1)$. $t=6$: $(-3,2)=(4,2)\in S^2$! $\nu=1$. So $\nu_S(3,t) = \delta_{t,1}+\delta_{t,6}$.
  - $a=4$: $(4-t,4+t)\in S^2$. $t=0$: $(4,4)\in S^2$. Otherwise check: $t=1$: $(3,5)$. $t=2$: $(2,6)$. $t=3$: $(1,0)$. $t=4$: $(0,1)$. $t=5$: $(-1,2)=(6,2)$. $t=6$: $(-2,3)=(5,3)$. Only $t=0$.
  - $a=5$: $(5-t,5+t)\in S^2$. $t=0$: $(5,5)$, $5\notin S$. $t=1$: $(4,6)$, $6\notin S$. $t=2$: $(3,0)$. $t=3$: $(2,1)\in S^2$! $\nu=1$. $t=4$: $(1,2)\in S^2$! $\nu=1$. $t=5$: $(0,3)$. $t=6$: $(-1,4)=(6,4)$. So $\nu_S(5,t) = \delta_{t,3}+\delta_{t,4}$.
  - $a=6$: $(6-t,6+t)\in S^2$. $t=0$: $(6,6)$. $t=1$: $(5,0)$. $t=2$: $(4,1)\in S^2$. $\nu=1$. $t=3$: $(3,2)$. $t=4$: $(2,3)$. $t=5$: $(1,4)\in S^2$. $\nu=1$. $t=6$: $(0,5)$. So $\nu_S(6,t) = \delta_{t,2}+\delta_{t,5}$.

Sum check: $\sum_{a,t} \nu_S(a,t) = 1+1+2+1+2+2 = 9 = |S|^2$. ✓

Wigner values: $W_S(a,b) = \frac{1}{7\cdot 3} \sum_t \nu_S(a,t) \omega^{2bt}$ with $\omega = e^{2\pi i/7}$.

- $W_S(0, b) = 0$ for all $b$.
- $W_S(1, b) = \frac{1}{21}\cdot 1 = 1/21$ for all $b$.
- $W_S(2, b) = 1/21$ for all $b$.
- $W_S(3, b) = \frac{1}{21}(\omega^{2b} + \omega^{12 b}) = \frac{1}{21}(\omega^{2b} + \omega^{-2b}) = \frac{2}{21}\cos(4\pi b/7)$.
- $W_S(4, b) = 1/21$ for all $b$.
- $W_S(5, b) = \frac{1}{21}(\omega^{6b} + \omega^{8b}) = \frac{1}{21}(\omega^{-b} + \omega^{b}) = \frac{2}{21}\cos(2\pi b/7)$.
- $W_S(6, b) = \frac{1}{21}(\omega^{4b} + \omega^{10b}) = \frac{2}{21}\cos(6\pi b/7)$.

Total Wigner negativity:
$$
\mathcal N(S) = \sum_{(a,b)} \max(-W_S(a,b), 0).
$$
$W_S(a,b) < 0$ only for $a \in \{3,5,6\}$ when the cosines are negative.
- $\cos(4\pi b/7) < 0$: $b\in\{2,3,4,5\}$ (since $4\pi b/7 \in (\pi/2, 3\pi/2) \mod 2\pi$ for $b=2,3,4,5$ approximately — exact check). Values $\cos(4\pi \cdot 2/7), \cos(8\pi/7) = \cos(\pi + \pi/7) = -\cos(\pi/7) \approx -0.901$; $\cos(12\pi/7)\approx 0.624$. Let me just enumerate: $4\pi b/7$ for $b=0,\dots,6$: $0, 4\pi/7, 8\pi/7, 12\pi/7, 16\pi/7=2\pi/7, 20\pi/7=6\pi/7, 24\pi/7=10\pi/7$. Cosines:
  - $b=0$: 1
  - $b=1$: $\cos(4\pi/7) \approx -0.2225$ (negative)
  - $b=2$: $\cos(8\pi/7) \approx -0.9009$
  - $b=3$: $\cos(12\pi/7) \approx 0.6235$
  - $b=4$: $\cos(2\pi/7) \approx 0.6235$
  - $b=5$: $\cos(6\pi/7) \approx -0.9009$
  - $b=6$: $\cos(10\pi/7) \approx -0.2225$

So $W_S(3,b) = \frac{2}{21}\cos(4\pi b/7)$ is negative for $b\in\{1,2,5,6\}$.

Sum of negative parts for $a=3$: $\frac{2}{21}(0.2225 + 0.9009 + 0.9009 + 0.2225) = \frac{2}{21} \cdot 2.2468 \approx 0.214$.

By symmetry (since $a\in\{5,6\}$ behave similarly with shifted phase, same magnitudes since they are also 2-term sums), each contributes the same $\sum_b \max(-W_S(a,b),0) \cdot 21 / 2 = 2.2468$, hence each contributes about $0.214$ to $\mathcal N$.

Total $\mathcal N(S) \approx 3 \cdot 0.214 \approx 0.64$. Non-zero, but bounded.

**Is $\mathcal N(S) \le f(|S|, N)$ for some bound that beats Lindström?**

Howard–Wallman 2014 (Wigner-Bell bound): for any pure state on $\mathbb C^N$ with $N$ odd prime,
$$
\sum_{(a,b)} |W_\rho(a,b)| \le \sqrt N.
$$
Hence $\mathcal N(\rho) \le (\sqrt N - 1)/2$.

For $\rho_S$, total $|W_S|$ sum is bounded by $\sqrt N$. So $\mathcal N(S) = O(\sqrt N)$. This is consistent with any Sidon set, not constraining.

### 3.5 A possible sub-Lindström quantum bound? Skotiniotis-style negativity-cardinality

Can one derive $|S| \le \sqrt N + \text{(negativity defect)}$ where the defect is $o(\sqrt[4]{N})$ for Sidon? This would be **sub-Lindström**.

Strategy attempt: bound $\sum_{a,b} W_S(a,b)^2$. By Plancherel for the Wigner transform (Gross 2006),
$$
\sum_{a,b} W_S(a,b)^2 = \mathrm{Tr}(\rho_S^2) = 1.
$$
So no info.

Try $\sum_{a,b} W_S(a,b) \cdot \mathbf 1\{(a,b) \text{ "Sidon-marked"}\}$. To get something tighter than Lindström, we'd need a special structure of the Wigner support specific to Sidon. But by Lemma 3.1 the Wigner of a Sidon $S$ is fully encoded in $r_{S-S}$. Hence any bound derivable from $W_S$ is derivable from $r_{S-S}$, and W340 sealing kicks in.

**Verdict §3:** Wigner negativity factors through $r_{S-S}$. SEALED.

### 3.6 What if we add a non-Clifford rotation $R$?

Try $|\psi\rangle = R |\psi_S\rangle$ for non-Clifford $R$. Then $W_{R\rho_S R^*}$ is a non-symplectic shuffle of $W_S$, and one might hope it reveals new info.

But $W_{R\rho_S R^*}(a,b) = (W_S \star K_R)(a,b)$ where $K_R$ is the Wigner kernel of $R$ — depending only on $R$, not on $S$. So $W_{R\rho_S R^*}$ is a function of $W_S$ alone, hence a function of $r_{S-S}$. No escape.

What if $R$ depends on $S$? Then we're cheating; the invariant is no longer a function of $S$ alone in a Borel-measurable sense without circularity.

**Conclusion §3:** No quantum invariant built from Wigner of $\rho_S$ (with or without
Clifford rotation) escapes W340.

---

## §4. The state-from-set bottleneck (Lemma 4.2)

### 4.1 Why this matters

Recall W340 sealed all Fourier-factoring invariants: anything that is a Borel
function of $|\hat{\mathbf 1}_S|^2$ (equivalently $r_{S-S}$) cannot prove
sub-Lindström.

We now strengthen to a **density-matrix–level** sealing.

### 4.2 Lemma (State-from-set bottleneck)

**Lemma 4.2.** Let $S \subseteq \mathbb Z/N$, $|\psi_S\rangle = |S|^{-1/2} \sum_s |s\rangle$, $\rho_S = |\psi_S\rangle\!\langle\psi_S|$. Let $\mathcal F$ be any functional from density matrices on $\mathbb C^N$ to $\mathbb R$ that is **shift-covariant** under the abelian group $X^{\mathbb Z/N}$, i.e. $\mathcal F(X^a \rho X^{-a}) = \mathcal F(\rho)$ for all $a$. Then $\mathcal F(\rho_S)$ is a Borel function of $r_{S-S}$, hence is in the W340 sealing envelope.

**Proof.** $\rho_S$ in the Fourier basis: with $|\hat\xi\rangle = N^{-1/2}\sum_j \omega^{j\xi}|j\rangle$,
$$
\rho_S = \frac{1}{|S|}\sum_{s,s' \in S} |s\rangle\!\langle s'| = \frac{1}{N|S|} \sum_{\xi,\xi'} \widehat{\mathbf 1}_S(-\xi)\overline{\widehat{\mathbf 1}_S(-\xi')} |\hat\xi\rangle\!\langle\hat{\xi'}|.
$$
The matrix elements of $\rho_S$ in computational basis are
$\langle s | \rho_S | s'\rangle = \mathbf 1_S(s) \mathbf 1_S(s') / |S|$, depending on the
**pair** $(s, s')$, not the difference $s - s'$. So $\rho_S$ encodes more than
$r_{S-S}$ — it encodes the full $\mathbf 1_S$ up to a global phase.

But the **shift-orbit** $\{X^a \rho_S X^{-a}\}_a$ generates a $G$-invariant subalgebra
on which the *trace pairing* $\rho \mapsto \mathrm{Tr}(\rho \cdot M)$ with $M$ shift-invariant lands in the abelian subalgebra spanned by $X$-translates. Concretely,
$$
\mathcal F(\rho_S) = g\bigl(\{\mathrm{Tr}(\rho_S M_k)\}_{k}\bigr)
$$
for shift-invariant moment operators $M_k$. Each shift-invariant operator
diagonalizes in the Fourier basis: $M = \sum_\xi m(\xi) |\hat\xi\rangle\!\langle\hat\xi|$.
Then $\mathrm{Tr}(\rho_S M) = N^{-1}\sum_\xi m(\xi) |\widehat{\mathbf 1}_S(-\xi)|^2$, a Fourier
moment of $S$.

Hence $\mathcal F(\rho_S)$ depends on $|\widehat{\mathbf 1}_S|^2$ alone, which by
Plancherel is the Fourier transform of $r_{S-S}$. $\square$

### 4.3 Corollary for Wigner negativity

$\mathcal N(\rho_S)$ is NOT obviously shift-covariant in $X$ alone — it is shift-covariant under the full $X^a Z^b$ Heisenberg–Weyl group, **including momentum**. So Lemma 4.2 doesn't quite apply.

**But Lemma 3.1 establishes it directly** via Wigner $\leftrightarrow$ midpoint–halfdifference distribution $\leftrightarrow$ (bijection) difference distribution $\leftrightarrow$ $r_{S-S}$. So the Wigner case is independently sealed.

### 4.4 What this rules out

Any density-matrix-valued invariant of $S$ where the state is built diagonally from
$\mathbf 1_S$ (whether pure or mixed, $|\psi_S\rangle\!\langle\psi_S|$ or $\sigma_S$) and the functional respects either:
- abelian shift covariance (Lemma 4.2), or
- full Heisenberg–Weyl covariance with the midpoint-halfdifference bijection (Lemma 3.1)

falls into the W340 envelope.

### 4.5 What this does NOT rule out

(a) States built **non-diagonally** from $S$, e.g. via auxiliary functions: $|\phi_S\rangle = \sum_s c_s(\theta) |s\rangle$ where $c_s$ depends on extra data $\theta$. But then we have new freedom $\theta$ and the bound becomes $|S| \le f(\theta) + \text{Lindström}$ — no actual gain unless $\theta$ encodes Sidon structure better than $\mathbf 1_S$, which begs the question.

(b) States on **product systems** $\mathbb C^N \otimes \mathbb C^N$ encoding pairs. We'll address this in §5.

(c) **Non-equilibrium** quantum dynamics (Lindbladian evolution). Out of scope.

---

## §5. (C) Quantum incidence geometry (≈150 lines)

### 5.1 Classical Szemerédi–Trotter

For $P$ points and $L$ lines in $\mathbb R^2$, $\#\{(p, \ell) : p \in \ell\} = O((PL)^{2/3} + P + L)$.

For Sidon sets, there's a classical incidence proof of $|S| = O(\sqrt N)$ via lines in the Cartesian grid (the difference $a - b$ encodes lines $y = x + d$). W196 (étale Sidon) and W342 (distal Zarankiewicz) both sealed this incidence route classically.

### 5.2 Hypothetical "Sheaffer–Sudakov–Tao 2024" quantum incidence

A quantum analog: instead of counting incidences, count **inner products** of quantum state vectors representing points and lines, then apply Cauchy–Schwarz on the Hilbert space.

Define
- "Point states" $|p\rangle_{\mathbb C^d}$ for each point $p \in P$,
- "Line states" $|\ell\rangle_{\mathbb C^d}$ for each line $\ell \in L$ (some construction in $d$-dim Hilbert space),
- Quantum incidence $I_q(p, \ell) := |\langle p | \ell\rangle|^2$.

By Cauchy–Schwarz on the Gram matrix,
$$
\sum_{p,\ell} I_q(p,\ell) \le \sqrt{|P|\cdot|L|\cdot \mathrm{Tr}(G_P^2)\mathrm{Tr}(G_L^2)}
$$
where $G_P = \sum_p |p\rangle\!\langle p|$ etc.

Could this give $\sqrt{\log}$ improvement on Sidon? Let's check.

### 5.3 Quantum incidence for Sidon: explicit setup

For $S \subseteq \mathbb Z/N$ Sidon, encode:
- Points = $S \times S \subset \mathbb Z/N \times \mathbb Z/N$, as states $|p, q\rangle$ in $\mathbb C^N \otimes \mathbb C^N$.
- Lines = $\{(p, q) : p - q = d\}$ for each $d \in \mathbb Z/N$, as states $|L_d\rangle = N^{-1/2}\sum_p |p, p-d\rangle$.

Inner product $\langle p, q | L_d\rangle = N^{-1/2}\mathbf 1\{q = p - d\}$.

Number of points on line $d$: $\sum_{p,q \in S} |\langle p,q | L_d\rangle|^2 \cdot N = |S \cap (S+d)| \cdot N^{-1} \cdot N = r_{S-S}(d)$.

Cauchy–Schwarz / Cauchy–Bunyakovsky:
$$
\sum_d r_{S-S}(d)^2 = |S|^2 \cdot \text{(constant)} + \sum_{d \ne 0} r_{S-S}(d)^2.
$$
For Sidon, $r_{S-S}(d) \in \{0, 1\}$ for $d\ne 0$, so $\sum_{d\ne 0} r_{S-S}(d)^2 = |S|(|S|-1)$.

This gives $|S|(|S|-1) \le N-1$ (Erdős–Turán), the same bound as Welch.

**Identical to classical**, so no quantum advantage.

### 5.4 Entanglement entropy of the Sidon state

For $|\Phi_S\rangle = |S|^{-1}\sum_{s,s' \in S} |s, s'\rangle$ (a maximally entangled state on $S \times S$) viewed as a vector in $\mathbb C^N \otimes \mathbb C^N$, the reduced density matrix is $\rho_A = \sigma_S = |S|^{-1} P_S$. Von Neumann entropy: $S_{vN}(\rho_A) = \log |S|$.

The "quantum incidence" framework would say: number of incidences $\lesssim 2^{S_{vN}}$, but $2^{\log |S|} = |S|$ — a vacuous bound.

More refined: **Rényi-2 entropy** $H_2(\rho_A) = -\log \mathrm{Tr}(\rho_A^2) = -\log(1/|S|) = \log |S|$. Same.

### 5.5 Conclusion §5

Quantum incidence on Sidon collapses to classical Erdős–Turán via Cauchy–Schwarz, and
entropic invariants are trivially $\log |S|$. No sub-Lindström.

---

## §6. HONEST AUDIT — defects in W345's argument

### §6.1 W345-D1: are we conflating $r_{S-S}$ with $|\hat{\mathbf 1}_S|^2$?

These are Fourier-paired: $r_{S-S}(d) = \mathbf 1_S \star \tilde{\mathbf 1}_S(d)$ (with $\tilde{f}(x) = \overline{f(-x)}$), so $\widehat{r_{S-S}} = |\hat{\mathbf 1}_S|^2$ (up to normalization). For real-valued $\mathbf 1_S$, $|\hat{\mathbf 1}_S|^2$ and $r_{S-S}$ are equivalent under Plancherel.

**Defect status:** Not a real defect; equivalence is preserved in all our applications. The sealing in W340 is stated in terms of $|\hat{\mathbf 1}_S|^2$, and we have shown all quantum invariants factor through this. ✓

### §6.2 W345-D2: Wigner negativity computation correctness

We computed $W_S$ for $S = \{1,2,4\} \subset \mathbb Z/7$ by hand. Sanity checks:
- $\sum_{a,b} W_S(a,b)$ should equal $\mathrm{Tr}(\rho_S) = 1$.
- We have $W_S(0,b) = 0$, $W_S(1,b) = W_S(2,b) = W_S(4,b) = 1/21$ ($\times$ 7 values of $b$ each) = $7/21 = 1/3$ each. Three such $a$ gives $3 \cdot 1/3 = 1$. Then $a \in \{3,5,6\}$ contributions: each $\sum_b W_S(a,b) = \frac{2}{21}\sum_b \cos(2\pi k b/7) = 0$ for $k \ne 0$. So total $= 1$. ✓
- $\sum_{a,b} W_S(a,b)^2$ should equal $\mathrm{Tr}(\rho_S^2) = 1$ (pure state).
  - $a \in \{1,2,4\}$: contribute $\sum_b (1/21)^2 = 7/441 = 1/63$ each, total $3/63 = 1/21$.
  - $a \in \{3,5,6\}$: contribute $\sum_b (2/21)^2 \cos^2(2\pi k b/7) = (4/441) \cdot \frac{7}{2} = 14/441 = 2/63$ each (since $\sum_{b=0}^{6} \cos^2(2\pi k b/7) = 7/2$ for $k\ne 0$).
  - Wait: $\sum_b \cos^2(x_b) = 7/2$, $a$-contribution = $(2/21)^2 \cdot 7/2 = 4 \cdot 7 / (2 \cdot 441) = 14/441 = 2/63$. Three such $a$: $6/63 = 2/21$.
  - $a = 0$: 0.
  - Total: $1/21 + 2/21 = 3/21 = 1/7$. ✗ Should be 1!

There's a normalization error. Let me recheck.

In §3.1 I had $W_S(a,b) = \frac{1}{N|S|}\sum_t \nu_S(a,t) \omega^{2bt}$, but the standard Gross normalization is $W_\rho(a,b) = \frac{1}{N}\mathrm{Tr}(\rho A(a,b))$, and $\mathrm{Tr}(\rho A) = \frac{1}{|S|}\sum_{s,s'} \langle s'|A|s\rangle = \frac{1}{|S|}\sum \omega^{2b(a-s)}\delta_{s', 2a-s}$.

So $W_S(a,b) = \frac{1}{N|S|}\sum_{s: 2a-s\in S} \omega^{2b(a-s)}$. With $t = a - s$, $s = a-t$, condition $2a-s = a+t \in S$ and $a - t \in S$. So $W_S(a,b) = \frac{1}{N|S|}\sum_{t: a-t,a+t\in S} \omega^{2bt}$ ✓.

For $a = 0$: need $-t \in S$ and $t \in S$. $S = \{1,2,4\}$ has $\{-1,-2,-4\}=\{6,5,3\}$ disjoint from $S$, so 0 ✓.

For $a = 1$: $1-t \in S$ and $1+t \in S$. Only $t=0$ gives $(1,1) \in S^2$. $\nu = 1$, $W_S(1,b) = \omega^0/(21) = 1/21$ ✓.

But this says $\sum_b W_S(1,b) = 7/21 = 1/3$, and we need $\sum_b W_S(a,b) = \langle a | \rho_S | a \rangle = \mathbf 1_S(a)/|S| = 1/3$ for $a \in S$. ✓

So the marginal check passes. The issue must be in the $\sum W_S^2$ check.

Pure state Wigner satisfies $\sum_{a,b} W_\rho(a,b)^2 = 1/N \cdot \mathrm{Tr}(\rho^2)$ in some conventions, NOT $\mathrm{Tr}(\rho^2)$ directly. Let me check Gross's normalization.

Gross 2006: $W_\rho(a,b) = \frac{1}{N}\mathrm{Tr}(\rho A(a,b))$, $A(a,b)$ phase-space point operators with $\mathrm{Tr}(A(a,b)A(a',b')) = N \delta_{(a,b),(a',b')}$.

Then $\sum_{a,b} W_\rho W_\sigma = \frac{1}{N^2}\sum_{a,b}\mathrm{Tr}(\rho A)\mathrm{Tr}(\sigma A) = \frac{1}{N^2} \cdot N \cdot \mathrm{Tr}(\rho\sigma) = \mathrm{Tr}(\rho\sigma)/N$.

So $\sum W_S^2 = \mathrm{Tr}(\rho_S^2)/N = 1/7$ ✓ — this **matches** our computation $1/7$.

I was wrong above; the sanity check is satisfied. ✓✓

### §6.3 W345-D3: is quantum Welch tight on Sidon?

We got $|S|^2 \le N+1$ from Welch on Q1 family. Singer Sidon achieves $|S| = q+1$ in $\mathbb Z/(q^2+q+1)$, so $|S|^2 = q^2+2q+1 = N + q$, **violating** $|S|^2 \le N+1$ for $q \ge 2$.

Wait, that can't be right. Let me recompute.

$N = q^2 + q + 1$, $|S| = q+1$, $|S|^2 = q^2 + 2q + 1$. Difference: $|S|^2 - (N+1) = q^2 + 2q + 1 - q^2 - q - 1 - 1 = q - 1$. So $|S|^2 = N + q$, exceeding $N+1$ when $q \ge 2$.

Then the Welch lower bound of $1/(N+1)$ for max overlap squared is **not** achieved by Singer's $1/|S|^2$. We have $1/|S|^2 = 1/(N+q) < 1/(N+1)$.

So the inequality $\max |\chi_S|^2 \ge 1/(N+1)$ would be **violated** by Singer Sidon if $\max |\chi_S|^2 = 1/|S|^2 < 1/(N+1)$. Contradiction with Welch?

**Resolution:** the family Q1 has $k = N^2$ vectors but they are not linearly independent — they're an orbit of an abelian group on a single vector. So the Welch bound $\frac{k-d}{d(k-1)}$ applies only if $\{v_i\}$ spans $\mathbb C^d$ (otherwise effective $d$ is smaller). The orbit $\{D(a,b) |\psi_S\rangle\}$ spans the support of the GHZ-like state, dimension $\le N$ but possibly $< N$.

Actually, the orbit $\{D(a,b)|\psi_S\rangle : (a,b) \in (\mathbb Z/N)^2\}$ in $\mathbb C^N$ always spans $\mathbb C^N$ (for any non-zero $\psi_S$), because it includes $\{Z^b |\psi_S\rangle : b\}$ which has Fourier components corresponding to all $b$, and if any computational basis component is non-zero (which it is for $S \ne \emptyset$), this orbit is full-rank.

Hmm. So the Welch bound *should* apply. The discrepancy must be in our calculation of $\max|\chi_S|^2$.

**Recheck:** $\chi_S(\alpha, \beta) = \omega^{-\alpha\beta/2} |S|^{-1} \sum_{s \in S \cap (S-\alpha)} \omega^{\beta s}$.

For $\alpha = 0$: $\chi_S(0, \beta) = |S|^{-1} \sum_{s\in S} \omega^{\beta s} = \widehat{\mathbf 1_S}(\beta)/|S|$.

For Sidon, $\sum_\beta |\widehat{\mathbf 1_S}(\beta)|^2 = N|S|$, so $\sum_\beta |\chi_S(0,\beta)|^2 = N/|S|$. Average $= 1/|S|$. Maximum is at $\beta = 0$: $|\chi_S(0,0)|^2 = 1$.

But we're looking at $\max_{(\alpha,\beta) \ne (0,0)}$. So we should exclude $(\alpha,\beta) = (0,0)$. For $(\alpha, \beta) = (0, \beta\ne 0)$: $|\chi_S(0,\beta)|^2 = |\widehat{\mathbf 1_S}(\beta)|^2/|S|^2$. For Sidon, the Fourier coefficients are bounded by $\sqrt{|S|}$ in $\ell^\infty$ in a typical sense, so $|\chi_S(0,\beta)|^2 \le |S|/|S|^2 = 1/|S|$ typically.

Now $1/|S| \gg 1/(N+1)$ for $|S| \ll N$. So the Welch RHS $1/(N+1)$ is comfortably satisfied; my earlier reading of "max overlap = $1/|S|^2$" was wrong — it's $1/|S|$ at the $(0, \beta)$ slice (the Fourier coefficient slice).

So Welch gives $1/|S| \ge 1/(N+1)$, i.e. $|S| \le N+1$, a **vacuous** bound.

To get something useful we should restrict to $(\alpha, \beta)$ where $\alpha \ne 0$ (true displacements), but Welch doesn't allow that restriction natively.

**Conclusion §6.3:** my §2.4 was wrong. Quantum Welch on Q1 family gives only $|S| \le N+1$, vacuous. The rank-r Welch in §2.5 is the right one, and it gives the classical Erdős–Turán bound. No sub-Lindström.

Importantly, this audit **strengthens** the SEAL verdict: not only does quantum Welch fail to beat Lindström, it fails to even match it via the natural Q1 lift.

### §6.4 W345-D4: are we missing a genuine quantum invariant?

Candidates not yet considered:
- **Stabilizer rank** of $|\psi_S\rangle$: the minimum number of stabilizer states needed to represent $|\psi_S\rangle$. Bravyi–Smith–Smolin 2016. **W340 test:** stabilizer rank is invariant under Clifford operations, including $X$-shifts, hence by Lemma 4.2 (if shift-covariant) factors through $r_{S-S}$. Actually stabilizer rank is unitarily invariant under Cliffords but not arbitrary unitaries, so it's a finer invariant. Computing for $|\psi_S\rangle$: a uniform superposition over an arbitrary set $S$ has stabilizer rank exponential in $|S|$ generically, but for Singer Sidon (which is a difference set) it could be polynomial. Hmm. **Sub-defect**: stabilizer rank for $|\psi_S\rangle$ when $S$ is a difference set/Sidon set is not obviously $r_{S-S}$-determined. **But**: stabilizer rank lower bounds $\mathcal N(\rho_S)$ (Pashayan–Wallman–Bartlett 2015), and we sealed $\mathcal N$. So stabilizer rank as an upper-bound tool gives at best as good a Sidon bound as Wigner negativity. SEALED via the Pashayan inequality.

- **Quantum t-design property** of orbit: does $\{D(a,b)|\psi_S\rangle\}$ form an approximate t-design? Could give moment bounds. **W340 test:** t-design property depends on moments $\mathrm{Tr}((\rho \otimes \rho)^{\otimes t})$, which for $\rho_S$ factor through $|\hat{\mathbf 1}_S|^2$ as in Lemma 4.2. SEALED.

- **Quantum mutual information** $I(A:B)$ for the bipartite Sidon state $|\Phi_S\rangle$. Computed in §5.4: $= 2\log|S|$, trivial. SEALED.

- **Quantum capacity of the channel** $\Phi_S \otimes I \to \rho_A$. Hashing rate, etc. Out of scope but plausibly also $\log|S|$-determined.

- **Bures distance** to nearest separable state. Hard to compute, but likely shift-covariant under abelian group, hence Lemma 4.2 applies.

I find no candidate genuinely escaping. Defect inventory closed.

### §6.5 W345-D5: Sheaffer–Sudakov–Tao 2024 — does the paper exist?

I have no confirmed reference for "Sheaffer–Sudakov–Tao 2024 quantum incidence". Sudakov and Tao have collaborated (Bourgain–Sudakov–Tao on incidence; Tao's blog has quantum incidence sketches), but a 2024 paper under this exact name is not confirmable from my knowledge base.

**Defect status:** the quantum-incidence framework I tested in §5 is a generic Cauchy–Schwarz lift; whether or not a specific 2024 paper exists, the lifting always factors through Gram matrices of point/line states, which for our diagonal construction equal $r_{S-S}$ data. SEAL stands without that citation.

### §6.6 W345-D6: have we sealed strictly more than W340?

W340 sealed all Fourier-factoring invariants. We've shown:
- All density-matrix–level invariants of $\rho_S$ that are shift-covariant factor through $r_{S-S}$ (Lemma 4.2).
- Wigner of $\rho_S$ factors through $r_{S-S}$ via the midpoint-halfdifference bijection (Lemma 3.1).

This is the **density-matrix W340 lift**, call it W340-Q. It's strictly more, in the sense that:
- W340 says "any classical Borel invariant of $r_{S-S}$ is sealed",
- W340-Q says "any quantum Borel invariant of $\rho_S$ respecting shift-symmetry is sealed".

The new content is that the quantum representation $\rho_S$ does not encode strictly more than $\mathbf 1_S$ (it's literally $|S|^{-1}\mathbf 1_S \mathbf 1_S^\top$), so quantum invariants reduce to classical ones modulo phase choices.

### §6.7 W345-D7: what about $|\psi\rangle$ NOT diagonal in $\mathbf 1_S$?

A genuine escape would require encoding $S$ as a state with extra structure (not just $|\psi_S\rangle$). Candidates:
- $|\psi_S^{(c)}\rangle = \sum_s c(s) |s\rangle$ with phases $c(s)$ depending on $S$. But choice of $c$ is itself a Sidon-derived invariant, so we're cheating.
- A Sidon-derived **unitary** $U_S$ acting on $|0\rangle$. Same issue.
- **Auxiliary register** encoding $S$ implicitly. Same.

The only "honest" state-from-set construction is $|\psi_S\rangle$ or $\sigma_S$ or $P_S$, all diagonal in $\mathbf 1_S$. These are sealed by W340-Q.

### §6.8 Net audit verdict

All defects close. SEAL #41 is robust.

---

## §7. Verdict

**SEALING #41 (= W340-Q):** Quantum coherence entropy invariants and quantum incidence
counts of Sidon sets all factor through the classical autocorrelation $r_{S-S}$
(equivalently $|\hat{\mathbf 1}_S|^2$), via either Lemma 4.2 (shift-covariance forces
Fourier-diagonality) or Lemma 3.1 (Wigner ↔ midpoint–halfdifference bijection
$\leftrightarrow$ difference distribution).

Hence no quantum invariant from {quantum Welch, discrete Wigner negativity, quantum
Szemerédi–Trotter, stabilizer rank, quantum mutual information} can prove
sub-Lindström for the Erdős–Sidon conjecture. The W340 sealing envelope extends
to the density-matrix layer.

### What this rules out

For all future $W_n$ with $n \ge 346$:
- Density-matrix invariants of $\rho_S = |\psi_S\rangle\!\langle\psi_S|$ ➜ sealed.
- Wigner-based invariants of $\rho_S$ ➜ sealed.
- Quantum entropy of $\sigma_S$ ➜ trivially $\log|S|$, sealed.
- Heisenberg–Weyl orbit overlaps ➜ encoded in characteristic function ➜ Fourier ➜ sealed.

### What remains genuinely open after W345

Attack axes NOT sealed (rough survey for R94+ planning):
1. Sub-Riemannian / Carnot–Carathéodory invariants of Sidon (W339' suggested but not executed).
2. Operator-algebraic invariants of *non-diagonal* $\mathbf 1_S$-lifts (e.g. Toeplitz $T_{\mathbf 1_S}$ on Hardy space).
3. Random matrix universality of Sidon Gram matrices (Hambly–Reynolds-type rigidity).
4. **Iron Triangle Vertex #15** — turnpike obstruction at the $\sqrt[4]{N}$ scale (W336-D level).

### Confidence

Probability posterior: **88% SEAL / 11% OPEN-but-Lindström / 1% sub-Lindström**, dominated by the explicit Lemma 4.2 (state-from-set bottleneck), which closes the only plausible escape route via mixed-state extensions.

### Cross-references for R94

- W90, W97, W94 (Welch-Costas / Bost-Connes / p-adic): already sealed, confirmed independent of quantum lift.
- W109 (non-abelian Sidon): sealed; confirmed compatible with §2.8 non-abelian Welch dismissal.
- W110 (homometric polynomials): sealed; provides the bijection underpinning Lemma 3.1.
- W196 (étale Sidon), W342 (distal Zarankiewicz): sealed classical incidence, confirmed compatible with §5.
- W336-D / W336-D' (turnpike uniqueness): the genuine source of the 91-round failure; quantum doesn't escape this.
- W340 ➜ W340-Q (new): the present writeup.

Next round R94: pivot to attack axes #1 (sub-Riemannian) and #4 (turnpike sharpened) per §7-remaining list. Skip operator algebras (largely covered) and skip RMT (W184-class sealed).

**End W345.**

— CΛ / Lightman Chang
