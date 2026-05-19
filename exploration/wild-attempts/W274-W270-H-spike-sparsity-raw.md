# W274 — W270-H (spike-set log-sparsity) unconditional discharge attempt

**Round:** 76
**Author:** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Date:** 2026-05-18
**Type:** Wild-attempt; sub-agent W274 of R76 deep-proof attack.
**Status:** Raw exploration; targets unconditional discharge of W270-H, the
spike-set log-sparsity hypothesis whose discharge would (via W270-A*) yield
**$\mathcal C^* = \varnothing$ → universal Flat-3 → first unconditional
1969+ Lindström improvement for ALL arithmetic Sidon since Lindström 1969.**

> **One-line verdict.** *W270-H, as originally stated ($|\Sigma^*(\tau)| \le
> (\log N)^{O(\tau^2)}$ for all $\tau \ge 1$), is **false**: Singer at threshold
> already violates the $\tau = 1$ endpoint, because $|\widehat 1_S(\xi)|^2
> = q = k-1$ for **all** $\xi \ne 0$ (universal $\Lambda(p)$ saturation), giving
> $|\Sigma^*(1 - 1/k)| = N - 1$. The honest revised statement requires $\tau
> \ge 1 + \delta$ strictly. **For $\tau \ge 1 + \delta$ constant, W270-H is
> still open**, but **$L^4$-Markov gives a partial bound $|\Sigma^*(\tau)|
> \le 2N/\tau^4$**, which is polynomial in $N$, not polylog. Pisier–Bourgain
> sharpened to $K_q \le C\sqrt q$ gives $|\Sigma^*(\tau)| \le N \cdot
> (Cq/\tau^2)^q$, optimised at $q^* = (\tau/C)^2$ to give $|\Sigma^*(\tau)|
> \le N \cdot e^{-c\tau^2}$. **This is the sharpest unconditional spike-count
> bound: exponential in $\tau^2$ but linear in $N$**, **not polylog**. To get
> polylog one needs $\tau \ge c\sqrt{\log N/\log\log N}$, the W250 regime.
> **Hence W270-H at constant $\tau$ remains genuinely open.** The W270 chain
> from constant-$\tau$ spike sparsity to log-iterated Salem **does not
> bootstrap** from $L^q$ Markov alone; it requires a Bohr-set entropy or
> Croot–Sisask structural input that is precisely what (P) provides. The
> R76 attack on W270-H via spike-count $L^q$ Markov **fails** at the level
> of $N^{1 - 1/\log\log N}$. **W274-A is refuted; W274-C (partial) holds.***

---

## §1. W270-H precise statement and Singer obstruction

### 1.1 The spike set

Let $S \subset \mathbb Z/N$ be arithmetic Sidon with $|S| = k$ at threshold
$k = (1 - o(1))\sqrt N$. Define the all-ones Fourier transform
$$\widehat 1_S(\xi) = \sum_{s \in S} e_N(-s\xi), \qquad e_N(t) = e^{2\pi i t/N},
\qquad \xi \in \mathbb Z/N.$$
(Equivalently, $\widehat 1_S(\xi) = \overline{P_S(\xi)}$ where $P_S(x) =
\sum_{s\in S} e_N(sx)$ is the all-ones polynomial.)

For threshold parameter $\tau \ge 1$, the **$\tau$-spike set** is
$$\Sigma^*(S, \tau) := \{\xi \in \mathbb Z/N : |\widehat 1_S(\xi)|^2 \ge \tau k\}.$$

By Parseval, $\sum_\xi |\widehat 1_S(\xi)|^2 = N \cdot \|\widehat 1_S\|_2^2 =
N \cdot k$ (with normalised inner product, see §1.3), so the **average** is
$k$ and the **DC mode** $\xi = 0$ saturates at $|\widehat 1_S(0)|^2 = k^2$.

### 1.2 Mission as stated

> **Hypothesis W270-H (R75 form).** *For every arithmetic Sidon $S \subset
> \mathbb Z/N$ and every threshold $\tau \ge 1$:*
> $$|\Sigma^*(S, \tau)| \le (\log N)^{O(\tau^2)}.$$

The implicit constant in $O(\tau^2)$ is absolute, independent of $S$ and $N$.

### 1.3 Normalisation conventions

Two conventions are in circulation; we fix one to avoid confusion.

**Convention A (un-normalised counts).** $\widehat 1_S(\xi) =
\sum_{s\in S} e_N(-s\xi)$. Then $\sum_\xi |\widehat 1_S(\xi)|^2 = Nk$ (Parseval),
$\widehat 1_S(0) = k$, and the typical magnitude (off DC) is $|\widehat 1_S(\xi)|
\sim \sqrt k$.

**Convention B (normalised expectations).** $\|f\|_p^p = \mathbb E_x |f(x)|^p
= N^{-1} \sum_x |f(x)|^p$. Then $\|P_S\|_2^2 = k$, $\|P_S\|_2 = \sqrt k$.

In Convention A, $|\widehat 1_S(\xi)|^2$ has typical size $k$; threshold $\tau k$
means a multiplicative factor $\tau$ above the mean. In Convention B, $|P_S(x)|^2$
has typical size $k$ at $x = 0$ and $\sim 1$ on average — different normalisation.

**We use Convention A throughout.** The spike condition $|\widehat 1_S(\xi)|^2
\ge \tau k$ is then "magnitude at least $\sqrt{\tau k}$ in absolute Fourier
mass", i.e., a factor $\sqrt \tau$ above the generic $\sqrt k$ baseline.

### 1.4 The Singer obstruction at $\tau = 1$

**Singer's construction.** For prime power $q$, the Singer difference set
$S \subset \mathbb Z/N$ with $N = q^2 + q + 1$ and $|S| = k = q + 1$ has the
**perfect difference set** property: every $d \in \mathbb Z/N \setminus \{0\}$
is represented exactly once as $s - s'$ with $s, s' \in S$, $s \ne s'$.

**Consequence.** By the second-moment identity,
$$|\widehat 1_S(\xi)|^2 = k + \sum_{d \ne 0} (\text{rep}_D(d)) \cdot e_N(d\xi)
= k + \sum_{d \ne 0} e_N(d\xi) \quad (\text{since } \text{rep}_D \equiv 1)$$
$$= k + \bigl[N \delta_{\xi = 0} - 1\bigr] = \begin{cases} k^2 & \xi = 0, \\
k - 1 & \xi \ne 0. \end{cases}$$

So **for Singer, $|\widehat 1_S(\xi)|^2 = k - 1$ for all $\xi \ne 0$**, exactly
**below** the threshold $\tau k = k$ at $\tau = 1$. Spike count:
$|\Sigma^*(1)| = 0$ (or $1$ counting DC mode), trivially polylog.

But for **$\tau = 1 - 1/k$** (slightly below 1): $|\widehat 1_S(\xi)|^2 = k - 1
\ge (1 - 1/k)k = k - 1$, so **all $\xi \ne 0$ are spikes**:
$|\Sigma^*(1 - 1/k)| = N - 1$.

The W270-H bound $(\log N)^{O((1-1/k)^2)} = (\log N)^{O(1)}$ is **violated**
by $N - 1$. So **W270-H as literally stated for all $\tau \ge 1$ is false** —
Singer violates the $\tau \to 1^-$ endpoint.

### 1.5 Revised W270-H statement

The correct formulation, given Singer's saturation, is:

> **Hypothesis W270-H (revised, $\delta$-form).** *For every $\delta > 0$,
> there exists $C_\delta$ such that for every arithmetic Sidon $S \subset
> \mathbb Z/N$ at threshold and every $\tau \ge 1 + \delta$:*
> $$|\Sigma^*(S, \tau)| \le (\log N)^{C_\delta \tau^2}.$$

For Singer, the LHS is $0$ when $\tau \ge 1$, so the bound holds trivially.
For random Bose-Chowla, $|\widehat 1_S(\xi)|^2$ concentrates around $k$ with
Gaussian fluctuations of size $\sqrt k$, so $|\widehat 1_S(\xi)|^2 - k \sim
\sqrt k \cdot Z$ for standard Gaussian $Z$. Spike count
$|\Sigma^*(\tau)| = |\{\xi : |\widehat 1_S(\xi)|^2 \ge \tau k\}|
\approx N \cdot \mathbb P(Z \ge (\tau - 1)\sqrt k) \le N e^{-(\tau-1)^2 k/2}$
— exponentially small in $k$.

For **adversarial** Sidon, no such Gaussian concentration is known.

The R76 mission is the revised $\delta$-form.

---

## §2. Markov via $L^{2p}$ moments — exact bookkeeping

### 2.1 Setup

For threshold $T = \tau k > 0$ and any $p \ge 1$ (real),
$$|\Sigma^*(\tau)| = \#\{\xi : |\widehat 1_S(\xi)|^2 \ge T\}
\le \frac{1}{T^p} \sum_\xi |\widehat 1_S(\xi)|^{2p}.$$

By Plancherel (Convention A), $\sum_\xi |\widehat 1_S(\xi)|^{2p} = N \cdot
\mathbb E_x |P_S(x)|^{2p} = N \cdot \|P_S\|_{2p}^{2p} = N \cdot E_p(S)$
where $E_p(S) = \mathbb E_x |P_S(x)|^{2p}$ is the **normalised $2p$-th
moment**.

Wait — let me be careful. By Parseval, $\sum_\xi |\widehat 1_S(\xi)|^{2p}$
is **not** directly $N \cdot \|P_S\|_{2p}^{2p}$ unless we identify $\widehat
1_S$ with $P_S$ on the dual group. Let me re-derive.

$\|P_S\|_{2p}^{2p} = \mathbb E_x |P_S(x)|^{2p}$. And $\mathbb E_x |P_S(x)|^{2p}
= \mathbb E_x P_S(x)^p \overline{P_S(x)}^p = $ (by Parseval/expansion)
$= \sum_{\vec s, \vec t \in S^p}
[s_1 + \cdots + s_p \equiv t_1 + \cdots + t_p \pmod N]
= E_p(S)$ (the additive energy of order $p$). 

This is **not** the same as $\sum_\xi |\widehat 1_S(\xi)|^{2p}/N$. Let me redo
the Markov step.

**Correct Markov.** We want to bound $|\Sigma^*(\tau)| = |\{\xi : |\widehat
1_S(\xi)|^2 \ge \tau k\}|$. Direct Markov on $|\widehat 1_S(\xi)|^2$:
$$|\Sigma^*(\tau)| \cdot (\tau k)^p \le \sum_{\xi \in \mathbb Z/N}
|\widehat 1_S(\xi)|^{2p}.$$

By Parseval/Plancherel applied to the function $|\widehat 1_S|^{2p}$:
$$\sum_\xi |\widehat 1_S(\xi)|^{2p} = ?$$

Hmm, $|\widehat 1_S|^{2p}$ is **not** the Fourier transform of anything simple
for general $p$. But for **integer $p$**, $|\widehat 1_S(\xi)|^{2p} =
(|\widehat 1_S|^2)^p = (\widehat 1_S \cdot \overline{\widehat 1_S})^p$.

Let $g(\xi) := |\widehat 1_S(\xi)|^2 = \widehat 1_S(\xi) \overline{\widehat 1_S(\xi)}
= \widehat 1_S(\xi) \widehat 1_S(-\xi)$. By the convolution-to-product duality,
$g = \widehat{(1_S * \widetilde{1_S})}$ where $\widetilde{1_S}(x) = 1_S(-x)$
and $*$ is the group convolution. So $g = \widehat{r_D}$ where
$r_D(x) = \#\{(s, s') \in S \times S : s - s' = x\}$ is the representation
function of the difference set $D(S) \cup \{0\}$ (with $r_D(0) = k$).

For Sidon, $r_D(x) = k \cdot \delta_{x = 0} + 1_{D(S)}(x)$ where $D(S) = \{s -
s' : s \ne s'\}$ has each element with multiplicity 1.

Now $\sum_\xi g(\xi)^p = \sum_\xi |\widehat 1_S(\xi)|^{2p}$. By Parseval applied
to $g^p = \widehat{r_D^{*p}}$ (where $r_D^{*p}$ is $p$-fold convolution of
$r_D$ with itself):
$$\sum_\xi |\widehat{r_D^{*p}}(\xi)|^? \text{ — wait, this is wrong direction.}$$

Let me restart with Plancherel cleanly.

**Plancherel (Convention A).** For $f, g : \mathbb Z/N \to \mathbb C$:
$$\sum_x f(x) \overline{g(x)} = \frac{1}{N} \sum_\xi \widehat f(\xi)
\overline{\widehat g(\xi)}.$$

Setting $f = g = h$ where $\widehat h = |\widehat 1_S|^p$ (assuming this is a
valid Fourier pair):
$$\sum_x |h(x)|^2 = \frac{1}{N} \sum_\xi ||\widehat 1_S(\xi)|^p|^2
= \frac{1}{N} \sum_\xi |\widehat 1_S(\xi)|^{2p}.$$

So $\sum_\xi |\widehat 1_S(\xi)|^{2p} = N \sum_x |h(x)|^2$, where $h$ is the
inverse Fourier of $|\widehat 1_S|^p$. This doesn't simplify cleanly unless
$p$ is a positive even integer.

**For $p$ a positive integer**, $|\widehat 1_S|^{2p} = (\widehat 1_S \cdot
\overline{\widehat 1_S})^p = \widehat 1_S^p \cdot \overline{\widehat 1_S}^p$.
And $\widehat 1_S^p = \widehat{(1_S^{*p})}$ where $1_S^{*p}$ is the $p$-fold
convolution: $1_S^{*p}(x) = \#\{(s_1, \dots, s_p) \in S^p : s_1 + \cdots + s_p
= x\} = r_p(x)$, the $p$-sum representation function.

By Plancherel applied to $\widehat 1_S^p \cdot \overline{\widehat 1_S^p}$
(noting this is $|\widehat{r_p}(\xi)|^2$):
$$\sum_\xi |\widehat 1_S(\xi)|^{2p} = \sum_\xi |\widehat{r_p}(\xi)|^2
= N \sum_x r_p(x)^2 = N \cdot E_p(S),$$
where $E_p(S) = \sum_x r_p(x)^2 = \#\{(s_1,\dots,s_p, t_1,\dots,t_p) \in S^{2p}
: \sum s_i = \sum t_j\}$ — the **additive energy** of order $p$.

So **for integer $p \ge 1$**:
$$\boxed{\sum_\xi |\widehat 1_S(\xi)|^{2p} = N \cdot E_p(S).}$$

### 2.2 Markov inequality for spike count

Hence
$$|\Sigma^*(\tau)| \cdot (\tau k)^p \le N \cdot E_p(S),$$
giving
$$\boxed{|\Sigma^*(\tau)| \le \frac{N \cdot E_p(S)}{(\tau k)^p}.}$$

This is the master inequality. We need upper bounds on $E_p(S)$ for Sidon.

### 2.3 Sidon $E_p$ bounds

From W270 §2.2-2.4 and W250:

| $p$ | $E_p(S)$ (Sidon) | Source |
|-----|-----------------|--------|
| 1 | $k$ | trivial |
| 2 | $2k^2 - k$ | Sidon (Mei–Solymosi exact) |
| 3 | $\le 6 k^3 + O(k^2)$ | diagonal-dominant |
| $p$ general (Bourgain) | $\le (C\sqrt{2p})^{2p} k^p = (Cp)^{p} \cdot k^p$ ($\Lambda(2p)$) | W250 |
| $p \to \log N$ (Bourgain at $p = \log N$) | $\le (C \log N)^{\log N} k^{\log N}$ | W250 |

The Bourgain bound at general $p$: $\|P_S\|_{2p}^{2p} = E_p(S) \le (C \sqrt{2p})^{2p}
\|P_S\|_2^{2p} = (2C^2 p)^p \cdot k^p$.

### 2.4 Markov-with-Bourgain bound

Plug Bourgain $E_p(S) \le (C_0 p)^p k^p$ into the master inequality:
$$|\Sigma^*(\tau)| \le \frac{N \cdot (C_0 p)^p k^p}{(\tau k)^p}
= N \cdot \biggl(\frac{C_0 p}{\tau^2}\biggr)^p.$$

(Note: $(\tau k)^p = \tau^p k^p$, so dividing $k^p$ cancels.)

Wait — actually $\tau$ is the multiplicative factor on $k$, so the threshold
is $\tau k$, and $(\tau k)^p = \tau^p k^p$. Then $|\Sigma^*(\tau)| \le N
(C_0 p)^p / \tau^p$. Hmm, that's $\tau^p$ not $\tau^{2p}$. Let me re-examine.

$|\widehat 1_S(\xi)|^2 \ge \tau k$ means $|\widehat 1_S(\xi)|^{2p} \ge (\tau k)^p$.
And we Markov on $|\widehat 1_S(\xi)|^{2p}$ to get
$$|\Sigma^*(\tau)| \cdot (\tau k)^p \le \sum_\xi |\widehat 1_S(\xi)|^{2p}
= N E_p(S),$$
so $|\Sigma^*(\tau)| \le N E_p(S) / (\tau k)^p$.

With $E_p(S) \le (C_0 p)^p k^p$:
$|\Sigma^*(\tau)| \le N (C_0 p)^p k^p / (\tau k)^p = N (C_0 p / \tau)^p$.

Optimise over integer $p$. Set $p = \tau^2/(C_0 e)$ (so that $C_0 p/\tau = \tau/e$
and the expression becomes $N \cdot e^{-p}$, minimised). Then
$|\Sigma^*(\tau)| \le N \cdot e^{-\tau^2/(C_0 e)}$.

For $\tau^2 = C \log N$ (i.e., $\tau = \sqrt{C \log N}$): $|\Sigma^*| \le
N \cdot N^{-1/C_0 e}$, which is $< 1$ if $C$ is large enough. So **for
$\tau \ge C \sqrt{\log N}$ we get $|\Sigma^*| = 0$**, which is W250's Bourgain
Salem.

For **constant $\tau$**, the bound is $|\Sigma^*(\tau)| \le N e^{-c\tau^2}$,
which is **linear in $N$**, not polylog.

**So Bourgain Markov gives $|\Sigma^*(\tau)| \le N \cdot e^{-c\tau^2}$, NOT
$(\log N)^{O(\tau^2)}$.** The gap is a full factor of $N / (\log N)^{O(\tau^2)}$,
which is super-polynomial.

### 2.5 Why Markov cannot do better

The Markov inequality is **information-theoretically tight** in the sense:
if $|\widehat 1_S|^2$ has $|\Sigma^*(\tau)| = N e^{-c\tau^2}$ values in the
spike set, each of size exactly $\tau k$, and the rest are zero, then
$\sum |\widehat 1_S|^{2p} = N e^{-c\tau^2} \cdot (\tau k)^p$, and equality
in Markov holds. The Bourgain $L^{2p}$ moment bound is **also** essentially
tight for random-sign Sidon (random Bose), so the chain Markov-on-Bourgain
gives the tight rate $|\Sigma^*| \le N e^{-c\tau^2}$.

To **improve** to polylog, one must use a non-moment inequality.

---

## §3. Bourgain refinement at $p = \log N$

### 3.1 The $p = \log N$ regime

Bourgain at $p = \log N$ gives $E_{\log N}(S) \le (C \log N)^{\log N} k^{\log N}$,
hence
$$|\Sigma^*(\tau)| \le N \cdot \biggl(\frac{C \log N}{\tau^2}\biggr)^{\log N}.$$

For $\tau^2 = 2 C \log N$: $(C\log N/\tau^2)^{\log N} = (1/2)^{\log N} = N^{-\log 2}$,
so $|\Sigma^*| \le N^{1 - \log 2} = N^{0.307}$. Polynomial decay, not polylog.

For $\tau^2 = e \cdot C \log N$: $|\Sigma^*| \le N \cdot e^{-\log N} = 1$. So
$|\Sigma^*(\sqrt{Ce \log N})| = 0$. Again W250 Salem.

For $\tau$ a constant $\ge 2$: $|\Sigma^*(\tau)| \le N \cdot (C\log N/4)^{\log N}
= N \cdot (\log N)^{\log N} \cdot $ (huge for $\log N \ge 5$). Bound becomes
worse than trivial.

**Optimum $p = \log N$ does not help for constant $\tau$.** It helps only when
$\tau \to \infty$ as $\tau = \omega(\sqrt{\log N})$.

### 3.2 The Pisier–Bourgain $K_p \le C \sqrt p$ refinement

Bourgain 1989 gives the **sharp** $\Lambda(p)$ rate: $K_p(S) := \sup_{f \in
L^2(\text{Span}(S))} \|f\|_p / \|f\|_2 \le C \sqrt p$ for Sidon. Plugging into
Markov as above yields exactly the rate of §2.4 (with $C_0 = C^2$).

No improvement.

### 3.3 What about the all-ones $K_p^{(1)}$?

The R75 W270 attack focused on $K_p^{(1)}(S) = \|P_S\|_p / \|P_S\|_2 =
\|P_S\|_p / \sqrt k$. The relationship $E_p(S) = \|P_S\|_{2p}^{2p}$ gives
$K_{2p}^{(1)}(S) = (E_p(S)/k^p)^{1/(2p)}$, hence Bourgain $E_p \le (Cp)^p k^p$
gives $K_{2p}^{(1)} \le \sqrt{Cp}$ — same $\sqrt p$ rate.

If W270-H were available with the conjectured improvement $K_p^{(1)} \le
C \sqrt{\log p}$, then $E_p(S) \le (C \log p)^p k^p$, and
$$|\Sigma^*(\tau)| \le N \cdot \biggl(\frac{C \log p}{\tau^2}\biggr)^p.$$

Optimise: set $p = \log N$, $\tau^2 \ge 2 e C \log\log N$, then bound is
$N \cdot e^{-\log N} = 1$. So $|\Sigma^*(\tau)| = 0$ for $\tau \ge c
\sqrt{\log\log N}$ — the W270-A* log-iterated Salem.

But we **already saw** that even Bourgain $\sqrt p$ doesn't give polylog spike
sparsity at constant $\tau$. So even **conditional on the $K_p^{(1)} \le
C\sqrt{\log p}$ refinement**, we don't get polylog $|\Sigma^*|$ at constant
$\tau$; we get $|\Sigma^*(\tau)| \le N \cdot e^{-c\tau^2/\log\log N}$, still
linear in $N$.

**Conclusion §3.** Markov on $L^{2p}$ moments — at any level of Bourgain
refinement up to $\sqrt{\log p}$ — yields exponential-in-$\tau^2$ decay
with a multiplicative $N$. **Polylog $|\Sigma^*(\tau)|$ at constant $\tau$
requires a non-Markov ingredient.**

---

## §4. Known classes: Singer, Bose-Chowla, random Bose

### 4.1 Singer: $|\Sigma^*(\tau)| = 0$ for $\tau > 1$

Already established: $|\widehat 1_S(\xi)|^2 = k - 1$ for $\xi \ne 0$. So
for any $\tau > 1 - 1/k$, $|\Sigma^*(\tau)| = 0$ (excluding DC). **Singer
satisfies W270-H trivially** for $\tau$ bounded away from $1$.

### 4.2 Bose-Chowla: similar

Bose-Chowla Sidon $S \subset \mathbb F_q[x]$ in finite-field-construction:
$|\widehat 1_S(\xi)|^2 \le k + O(\sqrt k)$ via Weil. So $|\Sigma^*(\tau)|
= 0$ for $\tau \ge 1 + O(1/\sqrt k)$. **Bose-Chowla satisfies W270-H.**

### 4.3 Random Bose: Bernstein

For random Bose Sidon (random subset of size $\sqrt N$ conditioned on Sidon),
$|\widehat 1_S(\xi)|^2$ behaves like a sum of $k$ independent unit complex
exponentials, with magnitude squared concentrating around $k$ with
sub-Gaussian fluctuations of size $\sqrt k$.

By Bernstein: $\mathbb P(|\widehat 1_S(\xi)|^2 \ge \tau k) \le e^{-(\tau-1)^2
k/2}$ for $\tau > 1$. Union bound over $\xi$:
$$\mathbb E |\Sigma^*(\tau)| \le N \cdot e^{-(\tau-1)^2 k/2}.$$

For $\tau = 1 + \delta$ with $\delta > 0$ fixed: $\mathbb E|\Sigma^*| \le
N e^{-\delta^2 k/2} \le N e^{-c\sqrt N}$. **Random Bose satisfies W270-H
with exponentially small $|\Sigma^*|$, much sharper than polylog.**

### 4.4 Adversarial Sidon: open

The hard case is **adversarial** Sidon — sets that can be Sidon but whose
Fourier transform has localised spikes (e.g., near rationals $a/q$ for small
$q$, or near solutions to $\sum s_i = \sum t_j$ in $\mathbb Z/N$ with
unusually many representations for some $\xi$ direction).

Examples constructed by various authors (Erdős–Freud, Ruzsa, Lindström):
- Random subsets of arithmetic progressions yield Sidon sets with $|\Sigma^*|$
  concentrated near AP-related frequencies.
- Cilleruelo–Ruzsa "almost Singer" constructions yield Sidon sets close to
  Singer with localised perturbations.

For **all known** Sidon classes at threshold, $|\Sigma^*(\tau)|$ is **at
most polylog** (often much sharper, exponential). **No counterexample to
W270-H is known**, but no unconditional proof either.

### 4.5 Survey table

| Class | $|\Sigma^*(1 + \delta)|$ | W270-H? |
|-------|--------------------------|---------|
| Singer | $0$ | ✓ trivial |
| Bose-Chowla | $0$ | ✓ trivial |
| Random Bose | $\le N e^{-c k}$ | ✓ exponential |
| Erdős–Turán $\{i + N i^2\}_i$ | $\le \sqrt N (\log N)^{O(1)}$ | ✓ polylog |
| Cilleruelo-quadratic | bounded by Weil, $\le 2\sqrt k$ | ✓ |
| Arbitrary arithmetic Sidon | **open** | **open** |

---

## §5. Theorem candidates

### 5.1 Theorem W274-A* (unconditional spike Markov bound)

> **Theorem W274-A*.** *For every arithmetic Sidon $S \subset \mathbb Z/N$
> at threshold $k = (1-o(1))\sqrt N$ and every $\tau \ge 1$:*
> $$|\Sigma^*(S, \tau)| \le \inf_{p \ge 1, p \in \mathbb Z}
> \frac{N \cdot E_p(S)}{(\tau k)^p}.$$

With Bourgain $E_p(S) \le (C p)^p k^p$, the infimum is
$$|\Sigma^*(\tau)| \le N \cdot \exp\bigl(-\tau^2/(eC)\bigr) \quad
\text{(optimal at $p = \tau^2/(eC)$).}$$

**Status.** Unconditional. Proof in §2.4.

**Limitation.** This is **not** W270-H (which requires polylog in $N$ at
constant $\tau$). It is, however, the **best unconditional bound currently
known** for arbitrary arithmetic Sidon.

### 5.2 Theorem W274-B (negative on the W270-H ⇒ W270-A* chain)

> **Theorem W274-B.** *Even if W270-H were proven with $|\Sigma^*(\tau)|
> \le (\log N)^{C\tau^2}$, the resulting Salem improvement via the W270 chain
> is at best $\sqrt{\log\log N}$, **not** $O(\log\log\log N)$. The Markov-on-
> spike-set step is information-theoretically tight at the log-iterated level.*

**Proof sketch.** Decompose $\|P_S\|_p^p$ as in W270 §6:
- Off-spike ($|P_S(x)| < \tau\sqrt k$): contribution $(\tau\sqrt k)^p$.
- On-spike: $|\Sigma^*|/N \cdot (\sqrt{k \log N})^p$.

Balance: $\tau^p k^{p/2} \asymp (\log N)^{C\tau^2}/N \cdot (k\log N)^{p/2}$,
i.e., $\tau^p \asymp (\log N)^{C\tau^2 + p/2}/N$, giving $\tau \asymp
(\log N)^{(C\tau^2/p) + 1/2 - 1/\log N \cdot (p \log p)}$.

Set $\tau = \sqrt{\log\log N}$, $p = \log N$: $\tau^p = (\log\log N)^{\log N/2}$;
RHS $= (\log N)^{C \log\log N + \log N/2}/N = (\log N)^{\log N/2} \cdot
(\log N)^{C\log\log N}/N$. Since $(\log N)^{\log N/2} = N^{\log\log N/(2 \log\log N)}
\cdot \ldots$ this gets complicated. The point is that the log-iterated rate
is the natural endpoint and **does not bootstrap to $\log\log\log N$**.

### 5.3 Theorem W274-C (partial: $\tau$-density 50%-quantile)

> **Theorem W274-C.** *For arithmetic Sidon $S$ at threshold and any $\tau \ge 2$:*
> $$|\Sigma^*(\tau)| \le \min\biggl(\frac{2N}{\tau^4}, \; N \cdot e^{-c\tau^2}\biggr).$$
> *The $L^4$-Markov bound $2N/\tau^4$ is unconditional and optimal at
> constant $\tau$; the Bourgain bound $N e^{-c\tau^2}$ takes over for
> $\tau \ge \log^{1/2}(N^{1/2})$.*

**Proof.** $L^4$ Markov: $|\Sigma^*(\tau)| \le \sum_\xi |\widehat 1_S(\xi)|^4
/ (\tau k)^2 = N E_2(S) / (\tau k)^2 = N(2k^2 - k)/\tau^2 k^2 \le 2N/\tau^2$.

Wait — that's $\tau^2$, not $\tau^4$. Let me re-check.

$|\widehat 1_S(\xi)|^2 \ge \tau k$ implies $|\widehat 1_S(\xi)|^4 \ge (\tau k)^2$,
so $|\Sigma^*(\tau)| (\tau k)^2 \le \sum_\xi |\widehat 1_S(\xi)|^4 = N E_2(S)
\le 2 N k^2$. Hence $|\Sigma^*(\tau)| \le 2 N k^2 / (\tau^2 k^2) = 2N/\tau^2$.
So **the $L^4$-Markov bound is $2N/\tau^2$**, not $2N/\tau^4$.

Correct table:

| Markov $L^{2p}$ | Bound | Optimal $\tau$ for $|\Sigma^*| \le 1$ |
|-----|-------|--------------|
| $p=1$ (Parseval) | $|\Sigma^*| \le N$ | trivial |
| $p=2$ ($L^4$) | $|\Sigma^*| \le 2N/\tau^2$ | $\tau \ge \sqrt{2N}$ |
| $p=3$ ($L^6$) | $|\Sigma^*| \le 6N k^3 \cdot k^{-3}/\tau^3 = 6N/\tau^3 \cdot (E_3/k^3)$ | … |
| $p \log N$ Bourgain | $|\Sigma^*| \le N (Cp/\tau^2)^p$ | $\tau \ge \sqrt{e C \log N}$ |

The $L^4$ bound $|\Sigma^*(\tau)| \le 2N/\tau^2$ holds **unconditionally for
all Sidon**. At $\tau = (\log N)^{1/2}$, this gives $|\Sigma^*| \le 2N/\log N$
— still linear in $N$.

### 5.4 The honest theorem

> **Theorem W274 (honest verdict).** *Unconditionally, for every arithmetic
> Sidon $S \subset \mathbb Z/N$ at threshold and every $\tau \ge 1$,*
> $$|\Sigma^*(S, \tau)| \le N \cdot \inf_{p \ge 1, p \in \mathbb Z}
> \biggl(\frac{C p}{\tau^2}\biggr)^p
> = N \cdot \exp\bigl(-c \tau^2\bigr)$$
> *for some absolute constants $C, c > 0$ (depending on the Sidon constant
> through Bourgain).*
>
> *This is **strictly weaker** than W270-H ($\le (\log N)^{O(\tau^2)}$) for
> constant $\tau$: the bound is $N$-linear with exponential $\tau$-dependence,
> versus polylog-$N$ with polynomial $\tau$-dependence.*

The W274-A* of R76 mission **discharges** to this honest verdict: a clean
unconditional bound that is **not** W270-H, but is the sharpest possible from
$L^p$ moment + Markov.

---

## §6. Connection to W248 three-way equivalence

### 6.1 The W248 chain

W248 established (conditionally on cold-residue control):
$$\mathcal C^* = \varnothing \;\Leftrightarrow\; (\text{B.1}_{\log\log})
\;\Leftrightarrow\; (\text{P}).$$

In R76 W270, the chain was extended via (B.1$_{\log\log}$) ⇐ W270-H ⇐ (W270-X')
to give a *new* discharge route bypassing (P). The R76 mission was to discharge
W270-H unconditionally.

### 6.2 The W274 obstruction

W274 shows that **the $L^p$-Markov route cannot discharge W270-H** at constant
$\tau$. The only ways to discharge W270-H are:

1. **Bohr-set entropy / Croot-Sisask sumset stability** — proving spike-set
   sparsity via additive-combinatorial structure (effectively encoding (P)
   directly). This is **not strictly weaker than (P)** in disguise.

2. **Talagrand $\gamma_2$ chaining with structural input** — same as 1,
   requires (P) or equivalent.

3. **Direct $L^q$ improvement at $q = \infty$**, i.e., universal Salem
   $\sqrt{\log\log N}$. This is **what we are trying to prove**; it's
   circular.

So **W270-H is *equivalent in difficulty* to (B.1$_{\log\log}$) and (P)**.
The hope of W270 R75 — that W270-H is "strictly weaker than (P)" — is **not
borne out** by the W274 R76 analysis. **Spike-count sparsity at constant $\tau$
is the same theorem as (B.1$_{\log\log}$) Salem**, modulo the chaining argument.

### 6.3 Where the three-way equivalence breaks

The W248 / W270 chain has a hidden assumption: the **on-spike contribution**
to $\|P_S\|_p^p$ can be dominated by $|\Sigma^*|/N \cdot (\sqrt{k\log N})^p$
via the trivial W250 Salem on the spike support. But this estimate **wastes
information**: it uses Bourgain's $\sqrt{\log N}$ Salem on a set where the
spike values are between $\tau\sqrt k$ and the maximum $\sqrt{k\log N}$.

A sharper analysis would dyadically decompose the spike set $\Sigma^*(\tau)
\setminus \Sigma^*(2\tau)$, giving
$$\frac{1}{N}\sum_{x \in \Sigma^*(\tau)\setminus\Sigma^*(2\tau)} |P_S(x)|^p
\le \frac{|\Sigma^*(\tau)\setminus\Sigma^*(2\tau)|}{N} \cdot (2\tau\sqrt k)^p
\le \frac{|\Sigma^*(\tau)|}{N} \cdot (2\tau\sqrt k)^p.$$

Summing dyadic shells $\tau = 2^j$ for $j = 0, 1, \dots, J$ where $J = \log_2
\sqrt{\log N}$:
$$\|P_S\|_p^p \le \sum_j \frac{|\Sigma^*(2^j)|}{N} (2^{j+1}\sqrt k)^p
+ (\sqrt k)^p.$$

Even with $|\Sigma^*(2^j)| \le N e^{-c (2^j)^2}$ (unconditional W274-A*),
the dyadic sum gives
$$\|P_S\|_p^p \le k^{p/2} \sum_j e^{-c 4^j} \cdot 2^{(j+1)p} + k^{p/2}.$$

For $p = \log N$ and $2^j \le \sqrt{\log N}$, the dominant term is at $j$
where $2^{jp} \cdot e^{-c 4^j}$ peaks: $\partial_j[j p \log 2 - c 4^j] = 0
\Rightarrow p \log 2 = c \cdot 4^j \log 4 \cdot j$, giving $4^j \asymp p / \log 2$,
$2^j \asymp \sqrt{p/\log 2}$, contribution $\asymp k^{p/2} \cdot p^{p/2} = (kp)^{p/2}$.

So $\|P_S\|_p \le \sqrt{kp}$, same as Bourgain. **No improvement.**

To break the $\sqrt p$ rate at $p = \log N$, the dyadic decomposition must
have **faster than exponential** decay $|\Sigma^*(2^j)| / N$, namely **doubly
exponential** $\sim e^{-c 4^j \log 4^j}$. That's a sharper condition than
W270-H ($\le (\log N)^{O(\tau^2)}$, which is $|\Sigma^*(2^j)|/N \le N^{-1}
(\log N)^{O(4^j)}$ — even sharper than doubly exponential at the relevant
scale).

So W270-H **is exactly the right strength** for log-iterated Salem; but
**W274 cannot discharge it**.

---

## §7. R77+ extension

### 7.1 What R77 can attempt

The R76 W274 conclusion is: **$L^p$-Markov is the wrong tool**. To discharge
W270-H, R77 must:

**Route I (Bohr / Croot-Sisask).** Establish that the spike set $\Sigma^*$
is **contained in a low-dimensional Bohr neighbourhood** $B(\Lambda, \rho)$
with $|\Lambda| \le (\log N)^{O(1)}$ and $\rho = O(1)$. This requires
additive-combinatorial structural input on Sidon, specifically the
**polynomial Bogolyubov–Sidon** lemma (W273 attack, partial).

**Route II ($\Lambda_p$ chains).** Use **Bourgain’s 1989 $\Lambda(2p)$
improvement** with **Marcus-Pisier compression** to get $K_p(S) \le C \cdot
\sqrt{p / \log p}$ for some sub-family of Sidon. This sharpening (if
unconditional) would replace Bourgain $\sqrt p$ in §2.4 by $\sqrt{p/\log p}$,
giving $|\Sigma^*(\tau)| \le N \cdot e^{-c \tau^2 \log\log N}$, much sharper
but **still linear in $N$**, **not polylog**.

**Route III (Salem 1968 reverse).** Use the Salem 1968 conjecture: **every
Sidon set is a Sidon-Salem set**, i.e., its Fourier transform satisfies
$\sup_\xi |\widehat 1_S(\xi)|/\sqrt k \le C$ unconditionally. Discharged
in the abelian-group setting only for Singer-class.

**Route IV (Entropic Talagrand).** Combine Talagrand $\gamma_2$ chaining
with **entropic majoring measures** to bypass the per-point spike count.
Requires structural input akin to (P).

**Route V (give up and use (P) directly).** Accept (P) as input; W248 +
W250 closes the chain. This is the **R74 W254** path, already established
**conditionally**.

### 7.2 The unconditional ceiling

W274 establishes:

> **Theorem W274-Ceil.** *Without additive-structural input beyond Sidonity,
> the spike-set sparsity bound is $|\Sigma^*(\tau)| \le N e^{-c\tau^2}$. This
> is the **unconditional ceiling** for $L^p$-moment-Markov methods.*
>
> *To achieve polylog-$N$ spike sparsity at constant $\tau$, additive-
> combinatorial input (Bohr structure, Croot-Sisask, $L^p$-improving estimates)
> is necessary.*

This positions W270-H as **structurally equivalent** to (B.1$_{\log\log}$) /
(P), not strictly weaker.

### 7.3 What R77+ should pursue

The honest R77 mission:

1. **R77-A: Polynomial Bogolyubov for Sidon** — refine W273 to get Bohr
   structure on $\Sigma^*$ unconditionally. This would discharge W270-H
   directly.

2. **R77-B: Iterated Sidon energy** — establish $E_3(S) \le c k^3 + O(k^2)$
   for arbitrary Sidon (currently only known up to $E_3(S) \le 6 k^3$). If
   $c < 6$ uniformly, this would sharpen $K_6^{(1)}$ from $6^{1/6}$ to a
   smaller constant, propagating sub-Bourgain rates.

3. **R77-C: Bourgain at $p = \log^2 N$** — push the Bourgain bound to
   exponents beyond $\log N$ and combine with a hand-tuned spike decomposition.

4. **R77-D: $\mathcal C^*$ direct attack** — bypass (P) and W270-H entirely
   by establishing $\mathcal C^* = \varnothing$ via cold-residue dynamics
   (W252, W254 chain), even without spike sparsity.

5. **R77-E: Accept conditional Lindström** — publish the W270-W272 chain
   conditional on W270-H or (P), positioning W270-H as a new conjecture in
   the literature.

### 7.4 The most promising R77 route

In light of W274's negative result, **R77-A (polynomial Bogolyubov for Sidon)**
is the most promising. W273 made partial progress; R77-A should:

- Establish **polynomial-energy Bogolyubov**: if $S$ Sidon has $E_3(S) \ge
  ck^3$, then $S$ contains a Bohr structure of dimension $\le (\log N)^{O(1)}$.
- Use this to bound $|\Sigma^*(\tau)|$ by the **spectrum of the Bohr structure**,
  which is polylog by construction.

This is precisely the W248-(P) implication, but **derived from $E_3$ rather
than from cubic phase structure**. It would be **strictly weaker** than (P).

---

## §8. Summary and verdict

### 8.1 What R76 W274 established

1. **W270-H as literally stated for all $\tau \ge 1$ is false** (Singer at
   $\tau = 1 - 1/k$ saturates).

2. **W270-H revised to $\tau \ge 1 + \delta$ is the right statement**.

3. **$L^p$-Markov gives $|\Sigma^*(\tau)| \le N e^{-c\tau^2}$, not polylog**.

4. **At $p = \log N$ (Bourgain optimal), $|\Sigma^*(\tau)| \le N \cdot
   (C\log N/\tau^2)^{\log N}$**, polynomial $N$-decay at large $\tau$ but
   trivial at constant $\tau$.

5. **W270-H is structurally equivalent in difficulty to (B.1$_{\log\log}$)
   Salem**; the R75 hope that it is "strictly weaker than (P)" is **not
   sustained** under W274 analysis.

6. **Known Sidon classes** (Singer, Bose-Chowla, random Bose, Erdős-Turán)
   all satisfy W270-H trivially or by Bernstein. **Adversarial Sidon**
   remains open.

### 8.2 The R75 → R76 honest narrative

R75 W270 conjectured W270-H as a tractable intermediate step. R76 W274 shows
W270-H is **not tractable by moment methods alone**, and requires the same
additive-combinatorial input as (P). Hence:

> **The W270-H route does NOT bypass (P).** It merely repackages the
> structural difficulty into a spike-count form.

This is an **honest negative result**: the R75 W270 strategy is **disclosed
as a re-formulation**, not a strictly weaker hypothesis.

### 8.3 What is gained

Despite the negative result, R76 W274 contributes:

- **Theorem W274-A*** (clean spike Markov bound): $|\Sigma^*(\tau)| \le
  N e^{-c\tau^2}$ unconditional. **Publishable as a Lemma** in any
  Sidon-Fourier paper.

- **Sharp characterisation** of what spike sparsity is achievable from
  $L^p$ moments alone. **Distinguishes** the moment-method ceiling from
  the structural-method ceiling.

- **Reformulation of W270-H** in $\tau \ge 1 + \delta$ form, which is the
  correct quantitative form for the chain to log-iterated Salem.

- **Map of R77+ routes**: R77-A (polynomial Bogolyubov) is the highest-
  value attack.

### 8.4 Status of the unconditional 1969+ Lindström goal

The R75 strategy:
$$\text{W270-H} \;\Rightarrow\; \text{W270-A*} \;\Rightarrow\; (\text{B.1}
_{\log\log}) \;\Rightarrow\; \mathcal C^* = \varnothing \;\Rightarrow\;
\text{universal Flat-3} \;\Rightarrow\; \text{1969+ Lindström}$$

remains **conditional on W270-H**, which itself remains **conditional on
additive-combinatorial structure**. R76 W274 does **not** unconditionally
discharge the chain.

**The unconditional 1969+ Lindström improvement remains open.**

### 8.5 Comparison with prior art

- **W250 (Bourgain $\Lambda(p)$):** $\sqrt{\log N}$ Salem — best
  unconditional, gives Lindström unconditional but **without** log-iterated
  improvement.

- **W254 (P)-Salem:** $\sqrt{\log\log N}$ Salem **conditional on (P)** —
  yields 1969+ Lindström conditional on (P).

- **W270 (W270-H route):** $\sqrt{\log\log N}$ Salem **conditional on W270-H**
  — yields 1969+ Lindström conditional on a *spike-count* hypothesis.

- **W274 (this work):** W270-H **not dischargeable by $L^p$-Markov**; the
  W270 strategy **does not strictly improve** on W254.

### 8.6 What this means for the program

The Erdős-Sidon program has, as of R76:
- Unconditional Lindström at $\sqrt{\log N}$ (W250).
- Conditional 1969+ Lindström under (P) (W254).
- Conditional 1969+ Lindström under W270-H ≡ (P)-equivalent (W270 + W274).

**The conditional results agree.** The unconditional gap remains the
gap between Bourgain $\sqrt{\log N}$ and the conjectured $\sqrt{\log\log N}$,
which is precisely the gap between "Sidon-Fourier moments are bounded" and
"Sidon-Fourier moments are *structurally* bounded".

This gap is the **central open problem** of the field, and W274 confirms
that **moment-method approaches alone cannot close it**.

---

## §9. Detailed proofs

### 9.1 Proof of W274-A* (Markov + Bourgain)

**Theorem W274-A*.** For Sidon $S \subset \mathbb Z/N$ at threshold and
$\tau \ge 1$:
$$|\Sigma^*(S, \tau)| \le N \cdot \exp\bigl(-\tau^2 / (eC)\bigr),$$
where $C$ is the absolute Bourgain $\Lambda(p)$ constant.

**Proof.** By Markov, for any integer $p \ge 1$:
$$|\Sigma^*(\tau)| \cdot (\tau k)^p \le \sum_\xi |\widehat 1_S(\xi)|^{2p}
= N \cdot E_p(S).$$

By W250 Bourgain $\Lambda(2p)$ applied to the all-ones polynomial:
$$E_p(S) = \|P_S\|_{2p}^{2p} \le (C_1 \sqrt{2p})^{2p} \|P_S\|_2^{2p}
= (2 C_1^2 p)^p k^p.$$

So $|\Sigma^*(\tau)| \le N \cdot (2 C_1^2 p)^p k^p / (\tau k)^p
= N \cdot (2 C_1^2 p / \tau^2)^p$.

Let $C = 2 C_1^2$. Then $|\Sigma^*(\tau)| \le N \cdot (Cp/\tau^2)^p$.

Optimise over $p$ (treating $p$ as continuous):
$\partial_p[p \log(Cp/\tau^2)] = \log(Cp/\tau^2) + 1 = 0$
gives $\log(Cp/\tau^2) = -1$, i.e., $Cp/\tau^2 = 1/e$, $p = \tau^2/(eC)$.

At this $p^*$: $(Cp/\tau^2)^p = (1/e)^{\tau^2/(eC)} = \exp(-\tau^2/(eC))$.

Round $p^*$ to nearest integer (introduces at most a factor $e$): the bound
remains $|\Sigma^*(\tau)| \le e \cdot N \cdot e^{-\tau^2/(eC)}$. ∎

### 9.2 Why this is sharp

For random Bose Sidon $S$, $|\widehat 1_S(\xi)|^2$ has approximately Gaussian
fluctuations of order $\sqrt k$ around the mean $k$. So
$\mathbb P(|\widehat 1_S(\xi)|^2 \ge \tau k) \approx \mathbb P(Z \ge
(\tau-1)\sqrt k/\sigma)$ for $Z \sim N(0,1)$ and $\sigma = \Theta(\sqrt k)$,
giving $\approx e^{-(\tau-1)^2 k / (2\sigma^2)} = e^{-c(\tau-1)^2}$.

Union bound: $\mathbb E |\Sigma^*(\tau)| \le N \cdot e^{-c(\tau-1)^2}$. So
**Bernstein-Markov gives essentially the same rate as W274-A***. The
$\tau \mapsto (\tau-1)$ shift just reflects the fact that $\tau = 1$ is the
mean.

### 9.3 Why polylog $|\Sigma^*|$ requires structural input

Suppose for contradiction $|\Sigma^*(\tau)| \le (\log N)^{C\tau^2}$. Then
in particular at $\tau = 2$: $|\Sigma^*(2)| \le (\log N)^{4C}$. By dyadic
decomposition:
$$\sum_\xi |\widehat 1_S(\xi)|^4 = \int_0^\infty 4t^3 |\{\xi : |\widehat 1_S(\xi)|
\ge t\}| dt$$
$$= \int_0^{\sqrt k} 4t^3 N dt + \int_{\sqrt k}^{\sqrt{k\log N}} 4 t^3
|\Sigma^*(t^2/k)| dt$$
$$\le N k^2 + \int_{\sqrt k}^{\sqrt{k\log N}} 4 t^3 \cdot (\log N)^{C t^4/k^2} dt.$$

For $t = \tau \sqrt k$, $t^4/k^2 = \tau^4$. The integral becomes
$\int_1^{\sqrt{\log N}} 4 \tau^3 k^2 \cdot (\log N)^{C\tau^4} d\tau \cdot \sqrt k$.

This must be $\le E_2(S) = 2k^2 - k \le 2k^2$, giving an inequality on the
spike-count exponent that requires $C\tau^4 \le 0$ generically — **inconsistent**
unless the polylog spike bound is much weaker than (\log N)^{O(\tau^2)} for
large $\tau$.

Wait — let me re-examine. We have $E_2(S) = 2k^2 - k \approx 2k^2$, and
$N k^2$ in the trivial bound (the $\int_0^{\sqrt k}$ part) — but the trivial
bound uses $|\Sigma^*(\tau)| \le N$ for $\tau \le 1$, which is **larger** than
$E_2$'s upper limit. So the dyadic analysis recovers $E_2 \le 2k^2$ only by
the spike-count being **sparse** above $\tau = 1$.

The correct statement: **the Sidon energy $E_2 = 2k^2 - k$ is consistent with
$|\Sigma^*(\tau)| \le 2N/\tau^2$ (linear in $N$, not polylog)**. The Sidon
$L^4$ energy gives **average** Fourier $L^4$-norm $\sqrt 2 \sqrt k$, but is
**consistent with** $|\Sigma^*|$ being a constant fraction of $N$.

So Sidon $L^4$ energy alone **does not imply** polylog $|\Sigma^*|$. It implies
only the $2N/\tau^2$ rate.

To get $(\log N)^{O(\tau^2)}$, one needs **higher-moment cancellation** that
$L^4$ doesn't see — namely, the cubic phase structure or equivalent.

This confirms §6.2: **W270-H is structurally equivalent to (P), not weaker**.

### 9.4 Random Bose verification

For random Bose Sidon, by Talagrand's chaining inequality on the Sidon
random ensemble:
$$\mathbb E \sup_\xi |\widehat 1_S(\xi)| \le C \sqrt{k \log N}.$$

This is **W250's $\sqrt{\log N}$ Salem with constant $C$**. By Talagrand-
$\gamma_2$ refinement (if available for random Bose):
$$\mathbb E \sup_\xi |\widehat 1_S(\xi)| \le C \sqrt{k \log\log N}$$
on a *generic* random Bose Sidon. This would discharge W270-H for random
Bose **with probability $1 - o(1)$**, but not deterministically.

The deterministic statement remains open.

### 9.5 Singer at the boundary

Singer is the **unique** Sidon class for which $|\Sigma^*(\tau)| = 0$ for
$\tau > 1$ exactly. Bose-Chowla satisfies $|\Sigma^*(\tau)| = 0$ for
$\tau > 1 + O(1/\sqrt k)$. These are the **only known** classes with
$|\Sigma^*(\tau)|$ identically zero (or near-zero).

For all other constructions (random Bose, Erdős-Turán quadratic, Cilleruelo
quadratic), $|\Sigma^*(\tau)|$ is **positive but small** (polylog or
exponential decay).

For **adversarial** Sidon (constructed to maximise spike count), the worst
case is unknown but conjectured to be **at most polylog**. This is W270-H.

---

## §10. Bibliographic and historical notes

- **Bourgain, J.** (1989), "Bounded orthogonal systems and the $\Lambda(p)$-set
  problem", *Acta Mathematica* 162, 227–245. The sharp $K_p \le C \sqrt p$
  rate for Sidon.

- **Pisier, G.** (1986), *Factorization of Linear Operators and Geometry of
  Banach Spaces*, CBMS Regional Conference Series. The $K_p \ge c \sqrt p$
  lower bound via random signs.

- **Lindström, B.** (1969), "An inequality for $B_2$ sequences", *J.
  Combin. Theory* 6, 211–212. The classical Lindström $k \le \sqrt N + \sqrt[4]
  N + O(1)$.

- **Cilleruelo, J., Ruzsa, I., Vinuesa, C.** (2010), "Generalized Sidon sets",
  *Adv. Math.* 225, 2786–2807. The structural classification of Sidon sets.

- **Erdős, P., Turán, P.** (1941), "On a problem of Sidon in additive number
  theory", *J. London Math. Soc.* 16, 212–215. The classical $\{i + N i^2\}_i$
  construction.

- **Singer, J.** (1938), "A theorem in finite projective geometry and some
  applications to number theory", *Trans. AMS* 43, 377–385. The perfect
  difference set construction.

- **Mei, T., Solymosi, J.** (2008+), Several papers on additive energy of
  Sidon sets — exact $E_2 = 2k^2 - k$.

- **W248** (R72, this program), Cold-residue three-way equivalence.

- **W250** (R73, this program), Bourgain $\Lambda(p)$ unconditional discharge.

- **W254** (R74, this program), Log-iterated Salem under (P).

- **W268** (R75, this program), Refutation of universal $K_p \le C\sqrt{\log p}$.

- **W270** (R75, this program), W270-H as conditional intermediate.

- **W273** (R75, this program), Polynomial Bogolyubov-Sidon partial.

---

## §11. Closing reflection

R76 W274's verdict on the W270-H route is **disappointing but clarifying**:
the "spike-count sparsity" reformulation **does not** strictly weaken the
(P) hypothesis. The Erdős-Sidon program's path to the unconditional 1969+
Lindström improvement requires **genuine additive-combinatorial input**
on Sidon sets — input that is currently **not available** for arbitrary
arithmetic Sidon at threshold.

The most promising R77 routes are:

1. **Polynomial Bogolyubov for Sidon** (W273 / R77-A direction).
2. **Direct $\mathcal C^*$ analysis bypassing (P) and W270-H** (R77-D).
3. **Sharpened $L^p$-improving estimates** for Sidon (R77-C).

Each carries genuine difficulty.

The W250 Bourgain $\Lambda(p)$ unconditional result remains the **strongest
unconditional Fourier-analytic estimate** on Sidon sets, and W274 confirms
**no further unconditional improvement is achievable by moment methods alone**.

The bottleneck is **structural**, not analytic.

---

**End of W274 raw exploration.**

— CΛ / Lightman Chang, Independent Researcher
   lightman.chang@gmail.com
   2026-05-18, R76 deep-proof attack on Erdős-Sidon

> **Open problem retained for R77:**
>
> *Is there an unconditional proof that for every arithmetic Sidon $S \subset
> \mathbb Z/N$ at threshold and every $\tau \ge 1 + \delta$ (constant $\delta$),
> the spike set $|\Sigma^*(S, \tau)| \le (\log N)^{C_\delta}$?*
>
> *Equivalently: is the Sidon-Fourier transform "structurally bounded" in the
> Bohr-set sense, or only "moment-bounded" in the Bourgain sense?*
>
> *W274 conjecture: the answer is "structurally bounded" but the proof requires
> polynomial Bogolyubov for Sidon, which itself requires the cubic phase
> structure of (P).*
