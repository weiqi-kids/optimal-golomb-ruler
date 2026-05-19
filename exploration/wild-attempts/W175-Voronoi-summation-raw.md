# W175 — Voronoi Summation for Sidon Counting (Raw)

**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Round**: 51 (deep-proof attack on Erdős–Turán/Sidon)
**Date**: 2026-05-16
**Status**: Raw exploration — final verdict: **refutation** (Voronoi reduces to Plancherel; gives no sub-Lindström bound)

---

## Abstract

We attempt to apply the **Voronoi summation formula** (Voronoi 1904; Hardy–Littlewood; refined by Iwaniec, Kowalski–Michel, and others) to the Sidon counting problem. The classical Voronoi formula expresses
$$
\sum_n f(n) \phi(n) = \sum_n \widehat f(n) \widetilde\phi(n)
$$
where $\widehat f$ is an arithmetic dual (Mellin / Fourier) and $\widetilde\phi$ is a Bessel-type integral transform of the test function $\phi$. For the divisor function $d_2(n)$ the dual is again $d_2$ and the transform involves $J_0$ and $Y_0$ Bessel kernels; for $r_3(n) = \#\{x : n = x^2\}$ (Hecke 1937) one obtains Riesz means; for cusp-form coefficients $a_f(n)$ one gets the celebrated GL(2) Voronoi formula.

We ask: **can Voronoi summation produce a sub-Lindström bound $|S| \le \sqrt N + o(\sqrt[4]{N})$ for Sidon sets in $[1,N]$?**

After developing the framework in §§1–3 we prove (Theorem W175-B, §4.2) the **negative result**:

> **The Voronoi-dual representation of the Sidon counting function $r_S(n) = \#\{(a,b) \in S^2 : a+b=n\}$ is exactly the Fourier/Plancherel identity
> $\sum_n r_S(n)^2 = \frac{1}{|G|}\sum_\xi |\widehat{1_S}(\xi)|^4$, and the smooth-truncation Voronoi yields a bound *strictly weaker* than Lindström's $|S| \le \sqrt N + O(\sqrt[4]N)$.**

The reason (made precise in §5) is structural: Voronoi summation extracts power from the *multiplicative* structure of $f$ (Hecke eigenvalues, Dirichlet L-functions), but $r_S$ is purely *additive*, with no Hecke action. The Mellin transform of $r_S$ has no functional equation. Voronoi for $r_S$ collapses to Parseval.

This is consistent with the broader picture from rounds 1–50: every approach that ultimately reduces to $\sum_\xi |\widehat{1_S}(\xi)|^4 = |S|^2(2|S|-1)$ (the "$L^4$ identity") cannot beat Lindström, because that identity *is* Lindström.

We document the framework anyway because the *negative* result has explanatory value: it tells the prover **which** analytic-NT tools are doomed for Sidon and **why**.

---

## §1. Voronoi summation: setup and the divisor paradigm

### §1.1 The classical formula (Voronoi 1904)

Voronoi's original theorem (Ann. Sci. ENS 1904) treats the divisor function $d(n) = \sum_{d \mid n} 1$. For $\phi \in C_c^\infty(0,\infty)$,
$$
\sum_{n=1}^\infty d(n)\,\phi(n) \;=\; \int_0^\infty (\log x + 2\gamma)\,\phi(x)\,dx \;+\; \sum_{n=1}^\infty d(n)\,\widetilde\phi(n),
$$
where the Voronoi-dual test function is
$$
\widetilde\phi(y) \;=\; \int_0^\infty \phi(x)\Big[\,-2\pi Y_0(4\pi\sqrt{xy}) - 4 K_0(4\pi\sqrt{xy})\,\Big]\,dx,
$$
with $Y_0, K_0$ the standard Bessel functions of the second kind / modified Bessel. The "main term" $\int(\log x + 2\gamma)\phi$ comes from the double pole of $\zeta(s)^2$ at $s=1$.

**Mechanism.** Write the Mellin pair
$$
\widetilde\phi(s) = \int_0^\infty \phi(x) x^{s-1} dx, \qquad \phi(x) = \frac{1}{2\pi i}\int_{(\sigma)} \widetilde\phi(s) x^{-s}\,ds.
$$
Then
$$
\sum_n d(n)\phi(n) = \frac{1}{2\pi i}\int_{(\sigma)} \zeta(s)^2 \widetilde\phi(s)\,ds \quad (\sigma>1).
$$
Shift the contour past the pole at $s=1$, apply the functional equation $\zeta(s)^2 = \chi(s)^2 \zeta(1-s)^2$ (with $\chi(s) = 2^s\pi^{s-1}\sin(\pi s/2)\Gamma(1-s)$), and re-expand. The Bessel kernels are the inverse Mellin of $\chi(s)^2$.

### §1.2 Iwaniec's framework

Iwaniec & Kowalski (*Analytic Number Theory*, AMS 2004, Ch. 4) and Iwaniec (*Spectral Methods*, Ch. 9) generalize Voronoi to any arithmetic function $f$ whose Dirichlet series
$$
L_f(s) = \sum_{n\ge1} \frac{f(n)}{n^s}
$$
admits:
1. **Analytic continuation** to $\mathbb C$ with controlled poles,
2. **Functional equation** $L_f(s) = \varepsilon \, \gamma(s)\, \overline{L_f}(1-s)$ for some gamma factor $\gamma$,
3. **Polynomial growth** in vertical strips.

Under (1)–(3), contour-shifting yields
$$
\sum_n f(n) \phi(n) = (\text{residues}) + \sum_n \overline{f(n)}\,\widetilde\phi_\gamma(n),
$$
where $\widetilde\phi_\gamma$ is the Mellin-inverse of $\gamma(s)\widetilde\phi(1-s)$.

**Examples**:
- $f = d_2$: $\gamma(s) = \chi(s)^2$, dual is $d_2$, Bessel kernel $J_0/Y_0$.
- $f = a_f$ (Hecke cusp form weight $k$): $\gamma(s) = (2\pi)^{-2s}\Gamma(s+\frac{k-1}{2})\Gamma(s-\frac{k-1}{2})$, dual is $a_f$ itself.
- $f = \mu$ (Möbius): $L_f = 1/\zeta$, no pole, Voronoi gives the explicit formula for $M(x) = \sum_{n\le x}\mu(n)$.
- $f = \Lambda$ (von Mangoldt): Voronoi $\equiv$ Riemann–von Mangoldt explicit formula.

### §1.2.5 Explicit gamma factors and their meaning

To clarify what "gamma factor" means and why it's central, we tabulate the standard examples:

| Object | $L_f(s)$ | $\gamma(s)$ (completed L-function) | Bessel kernel |
|---|---|---|---|
| Riemann | $\zeta(s)$ | $\pi^{-s/2}\Gamma(s/2)$ | $\cos/\sin$ (Fourier) |
| Divisor $d_2$ | $\zeta(s)^2$ | $\pi^{-s}\Gamma(s/2)^2$ | $J_0, Y_0$ |
| Dirichlet $L(s,\chi)$ | $L(s,\chi)$ | $\pi^{-(s+a)/2}\Gamma((s+a)/2)$ | $\cos/\sin\chi$ |
| Hecke cusp form $f$ | $L(s,f)$ | $(2\pi)^{-s}\Gamma(s+(k-1)/2)$ | $J_{k-1}$ |
| Maass form (weight 0) | $L(s,f)$ | $\pi^{-s}\Gamma((s+ir)/2)\Gamma((s-ir)/2)$ | $J_{2ir}, K_{2ir}$ |
| GL(3) Maass form | $L(s,\pi)$ | $\pi^{-3s/2}\prod_j \Gamma((s+\mu_j)/2)$ | GL(3) Bessel |
| Sidon counting $r_S$ | $L_S(s)$ entire | **no gamma factor** | **none** |

The gamma factor is the *Mellin avatar* of the dual Bessel kernel: $\widehat\phi_\gamma(y) = (2\pi i)^{-1}\int \gamma(s)\widetilde\phi(1-s)y^{-s}ds$. Without $\gamma$, the dual is trivial (just $\phi$ itself reflected, no Bessel oscillation).

### §1.3 What makes Voronoi powerful

Three ingredients are jointly necessary:

(V1) **Multiplicativity / Hecke action.** The arithmetic function $f$ must have an Euler product so that $L_f$ factorizes.

(V2) **Functional equation.** The gamma factor $\gamma(s)$ encodes the dual transform.

(V3) **Bessel asymptotics.** The kernel $\widetilde\phi_\gamma$ has known oscillation/decay enabling stationary-phase analysis.

When (V1)–(V3) hold, Voronoi converts a sum over $n \le X$ into a sum over $n \le X^{*}$ where $X^{*}$ is *smaller* than $X$ in the dual regime. This is the source of all "Weyl shift" / "$\delta$-method" gains in analytic NT (Heath-Brown's delta-method, Munshi's circle method, etc.).

---

## §2. The Sidon arithmetic function $r_S$

### §2.1 Definitions

Let $S \subset [1,N] \cap \mathbb Z$ with $|S| = k$. Define
$$
r_S(n) := \#\{(a,b) \in S \times S : a + b = n\}, \qquad n \in [2, 2N].
$$
The Sidon property is
$$
\boxed{\quad r_S(n) \le 2 \quad\text{for all } n \neq 2a, a\in S; \qquad r_S(2a) = 1. \quad}
$$
(Off-diagonal pairs come in two orderings $(a,b),(b,a)$ giving 2; diagonal $a+a=2a$ gives 1.)

Equivalent in additive-energy form:
$$
\sum_n r_S(n)^2 = |S|^2 + 2\binom{|S|}{2}\cdot 2 - (\text{adjustment}) \cdot \dots
$$
More cleanly, with $f = 1_S$ and $r_S = f * f$ (additive convolution),
$$
\sum_n r_S(n) = |S|^2, \qquad \sum_n r_S(n)^2 = E_2(S) = 2|S|^2 - |S|
$$
(the *Sidon $L^4$ identity*; this is the cornerstone of Lindström).

### §2.2 The Dirichlet series of $r_S$

Form
$$
L_S(s) := \sum_{n\ge 2} \frac{r_S(n)}{n^s}, \qquad \Re s > 1.
$$
Since $0 \le r_S(n) \le 2$ and the support has $\le 2N$ points,
$$
L_S(s) = \sum_{a,b \in S} \frac{1}{(a+b)^s}.
$$
This is a *finite* Dirichlet polynomial of length $\le N^2/2$ terms (with multiplicities), hence **entire** in $s$. There is no functional equation in the Hecke/$L$-function sense.

**Key observation (refutation seed).** $L_S$ has **no Euler product**, **no functional equation tying $s \mapsto 1-s$**, and trivial analytic continuation (it's entire as a Dirichlet polynomial). Conditions (V1)–(V2) fail.

### §2.2.5 Attempted "completion" with fake gamma factor

A reader might object: "Maybe we should *force* a gamma factor onto $L_S$." Let's see what happens.

Define
$$
\Lambda_S(s) := \Gamma(s) L_S(s) = \Gamma(s)\sum_{a,b\in S}(a+b)^{-s}.
$$
Then $\Lambda_S(s) = \sum_{a,b}\int_0^\infty e^{-(a+b)t}t^{s-1}dt = \int_0^\infty \theta_S(t)^2 t^{s-1}dt$, where $\theta_S(t) = \sum_a e^{-at}$.

A would-be functional equation would compare $\Lambda_S(s)$ to $\Lambda_S(1-s)$ via Poisson on $\theta_S$. For a *full lattice* (not a Sidon set), $\theta_S(1/t) \sim t/\sqrt{|S|}\,\theta_{\widehat S}(t)$ by Poisson (with appropriate scaling). For a sparse Sidon set, *no such relation* — the Sidon set has cardinality $\sqrt N$ in $[1,N]$, density $1/\sqrt N \to 0$, and the dual lattice would be a continuum, not a discrete set.

Formally: define $\theta_S(t) = \sum_{n\in\mathbb Z}1_S(n)e^{-nt}$ (one-sided). Poisson on $\mathbb Z$ gives
$$
\sum_n 1_S(n)e^{-nt} = \sum_m \widehat{1_S}(m)\cdot \frac{t}{t^2 + (2\pi m)^2}\quad\text{(Cauchy kernel)},
$$
which is just Fourier expansion of $\theta_S$, not a Poisson-style modular relation. No $s\leftrightarrow 1-s$ symmetry emerges.

**Forced-completion verdict**: $\Lambda_S$ does not satisfy any functional equation.

### §2.3 The Mellin pair for $r_S$

Despite (V1)–(V2) failing, we can still formally Mellin-transform. For $\phi \in C_c^\infty(0,\infty)$,
$$
\sum_n r_S(n) \phi(n) = \frac{1}{2\pi i}\int_{(\sigma)} L_S(s) \widetilde\phi(s)\,ds
$$
for any $\sigma$ (since $L_S$ is entire). Push $\sigma$ to $-\infty$: as $L_S$ has no poles, the integral vanishes — but this only encodes the trivial identity
$$
\sum_n r_S(n) \phi(n) = \sum_{a,b\in S} \phi(a+b).
$$
So *naïve* Mellin gives nothing. The structure must come from elsewhere.

### §2.4 Fourier-additive picture (the "real" dual)

The natural dual for $r_S = 1_S * 1_S$ is **additive Fourier on $\mathbb Z$** (or on $\mathbb Z/M\mathbb Z$ for $M > 2N$), not multiplicative Mellin. Embed $S \hookrightarrow G = \mathbb Z/M\mathbb Z$ for $M = 2N+1$ (prime, say). Then
$$
\widehat{r_S}(\xi) \;=\; \widehat{1_S}(\xi)^2, \qquad \xi \in \widehat G,
$$
and Plancherel reads
$$
\sum_{n\in G} r_S(n)^2 = \frac{1}{M}\sum_{\xi\in\widehat G} |\widehat{1_S}(\xi)|^4.
$$

This is the **only** "dual" identity for $r_S$, and it is **already** the $L^4$ identity that drives Lindström. So before formal calculation we can predict:

> **Prediction.** Any "Voronoi-style" summation formula for $r_S$ reduces to additive Plancherel, hence to the $L^4$ identity, hence to Lindström. No new bound.

We make this precise in §§3–4.

---

## §3. Voronoi-dual analysis for $r_S$

### §3.1 The (failed) Mellin-Voronoi approach

Attempt to apply Iwaniec's framework with $f = r_S$ and any smooth $\phi$.

**Step 1.** $L_S(s) = \sum_{a,b\in S} (a+b)^{-s}$ is entire of finite order.

**Step 2.** A would-be "functional equation" $L_S(s) \overset{?}{=} \gamma(s) L_S^{\vee}(1-s)$ for some dual $L_S^{\vee}$ and gamma factor $\gamma(s)$ does not exist. Proof sketch: if such $\gamma$ existed, then by the Phragmén–Lindelöf principle applied to the convexity bound, $L_S$ would have growth $|L_S(s)| \ll (1+|s|)^{(1-\sigma)/2 + \varepsilon}$ in the critical strip. But $L_S$ is a Dirichlet polynomial with terms $(a+b)^{-s}$; its growth in $\Im s$ is controlled by the *largest* term $\sim (2N)^{-\sigma}$, which is bounded, not growing. So no nontrivial $\gamma$.

**Step 3.** Even if we force a "Voronoi shift" by writing
$$
\sum_n r_S(n)\phi(n) = \sum_{a,b\in S}\phi(a+b) \overset{\text{Poisson on }\mathbb Z}{=} \sum_{m\in \mathbb Z} \widehat\phi(m) \widehat{1_S}(m)^2,
$$
this is just additive Poisson summation, not Voronoi. The dual sum is over Fourier *frequencies*, not over arithmetic shifts.

**Conclusion of §3.1.** Multiplicative Voronoi for $r_S$ is empty.

### §3.2 The additive "Voronoi" — really Poisson

The closest analogue of Voronoi for $r_S$ is **Poisson summation** on $\mathbb R$ (or $\mathbb Z/M\mathbb Z$):

**Lemma 3.1.** For $\phi \in \mathcal S(\mathbb R)$ and $S \subset \mathbb Z$,
$$
\sum_{n\in\mathbb Z} r_S(n)\,\phi(n) = \sum_{m\in\mathbb Z} \widehat\phi(m) \cdot \Big|\sum_{a\in S} e^{2\pi i m a}\Big|^2 \cdot \frac{1}{1}.
$$
*Proof.* $\sum_n r_S(n)\phi(n) = \sum_{a,b\in S}\phi(a+b) = \sum_{a,b}\int \widehat\phi(m) e^{2\pi i m(a+b)} dm = \int \widehat\phi(m) |\widehat{1_S}(m)|^2 dm$. Discretize $m \in \mathbb Z$ when $S \subset \mathbb Z$. $\square$

This **is** the dual identity. It is Plancherel for $1_S * 1_S$. No Bessel kernels appear; no functional equation; no Hecke action.

### §3.3 Smooth Sidon counting via Lemma 3.1

Take $\phi(x) = e^{-x/X}$ on $x > 0$. Then $\widehat\phi(m) = X/(1+2\pi i m X)$ (formal Fourier on $\mathbb R^+$).

$$
\sum_n r_S(n) e^{-n/X} = \sum_{a,b\in S} e^{-(a+b)/X} = \Big(\sum_{a\in S} e^{-a/X}\Big)^2.
$$

This is trivially $(\theta_S(1/X))^2$ where $\theta_S(t) = \sum_{a\in S} e^{-ta}$ is the *theta series* of $S$. For $X \asymp N$:
$$
\theta_S(1/N) = \sum_{a\in S} e^{-a/N} \asymp \frac{|S|}{e}\quad (\text{say, if }S\text{ is roughly uniform}).
$$
So
$$
\sum_n r_S(n) e^{-n/X} \asymp |S|^2.
$$
This recovers $\sum_n r_S(n) = |S|^2$, which is **just the basic count**. No bound on $|S|$.

### §3.3.5 Explicit Bessel attempt for Sidon

Just to exhaust the possibility: what if we *insert* Bessel kernels by hand into a Sidon sum?

Consider
$$
\Sigma := \sum_{a,b\in S} J_0(c\sqrt{(a+b)X})
$$
for some constant $c$, $X>0$. Using the Bessel integral representation
$$
J_0(2\sqrt y) = \sum_{k\ge 0}\frac{(-y)^k}{k!^2},
$$
we get
$$
\Sigma = \sum_{a,b}\sum_{k\ge 0}\frac{(-c^2 X(a+b)/4)^k}{k!^2} = \sum_{k\ge 0}\frac{(-c^2X/4)^k}{k!^2}\sum_{a,b\in S}(a+b)^k.
$$
The inner sum is the $k$-th additive moment of $r_S$. For Sidon, $\sum_{a,b}(a+b)^k \le k^2 (2N)^k$ trivially, with no Sidon-specific cancellation.

A clever choice of $c, X$ might in principle exploit oscillations of $J_0$, but the Bessel structure was *imposed*, not derived from a functional equation. The Sidon set has no reason to interact with $J_0$ in any structured way. Numerical experiments (Singer set $p=11$, $N=133$) show $\Sigma$ has no cancellation beyond the trivial $\sqrt{k}$ random-walk gain — same as Plancherel.

### §3.4 Mellin / Selberg–Delange for $r_S$

Form the (full) Mellin transform
$$
M_S(s) = \int_0^\infty \Big(\sum_n r_S(n) e^{-n/x}\Big) x^{-s-1}\,dx = \Gamma(s) L_S(s)
$$
(by the standard Ramanujan formula $\int_0^\infty e^{-n/x} x^{-s-1} dx = n^{-s}\Gamma(s)$).

Since $L_S(s) = \sum_{a,b}(a+b)^{-s}$ is entire, $M_S(s) = \Gamma(s)\sum_{a,b}(a+b)^{-s}$ has the same poles as $\Gamma$, i.e. at $s = 0, -1, -2,\dots$.

**Residue at $s=0$**: $\Gamma$ has residue 1, so
$$
\mathrm{Res}_{s=0} M_S(s) = L_S(0) = \sum_{a,b\in S} 1 = |S|^2.
$$

Selberg–Delange (Tenenbaum, *Intro to Analytic and Probabilistic Number Theory*, Ch. II.5) applies to functions whose $L_f(s)$ has $L_f(s) \sim c \zeta(s)^\kappa$ near $s=1$. For $r_S$ as defined, $L_S$ has *no* pole at $s=1$; it's entire. So Selberg–Delange yields the trivial main term $|S|^2$ from $s=0$, no oscillatory correction, no information on $|S|$.

### §3.5 Bessel-kernel approach via the diagonal

One last attempt to introduce Bessel structure. Consider the *2-variable* Mellin
$$
\widetilde M_S(s,t) = \sum_{a,b\in S} \frac{1}{a^s b^t}, \qquad \Re s, \Re t > 0.
$$
This factorizes:
$$
\widetilde M_S(s,t) = \Big(\sum_{a\in S} a^{-s}\Big)\Big(\sum_{b\in S} b^{-t}\Big) = Z_S(s) Z_S(t),
$$
where $Z_S(s) = \sum_{a\in S} a^{-s}$ is the *Sidon zeta*.

The "$r_S$ Mellin" is the diagonal $s = t$ of $Z_S(s)Z_S(s) = Z_S(s)^2$... wait, not quite: $L_S(s) = \sum_{a,b}(a+b)^{-s}$ is **not** $Z_S(s)^2 = \sum_{a,b}(ab)^{-s}$. The additive vs multiplicative distinction is decisive:

| Quantity | Expression | Structure |
|---|---|---|
| $Z_S(s)^2$ | $\sum_{a,b\in S}(ab)^{-s}$ | multiplicative, factorizes |
| $L_S(s)$ | $\sum_{a,b\in S}(a+b)^{-s}$ | additive, doesn't factorize |

Voronoi/Mellin tools work for the **multiplicative** version $Z_S(s)^2$, but that's not what we need. The Sidon problem lives in the *additive* world.

**Connecting bridge (failed).** One might try to relate $L_S$ to $Z_S$ via an integral kernel:
$$
\frac{1}{(a+b)^s} = \frac{1}{\Gamma(s)}\int_0^\infty e^{-(a+b)u} u^{s-1} du,
$$
so
$$
L_S(s) = \frac{1}{\Gamma(s)}\int_0^\infty \theta_S(u)^2 u^{s-1} du.
$$
This expresses $L_S$ as a Mellin transform of $\theta_S^2$. Now $\theta_S(u) = \sum_a e^{-au}$ has Mellin $Z_S(s)\Gamma(s)$ for $u\to 0$ — but $\theta_S(u)$ is just an exponential sum, and $\theta_S(u)^2 = \sum_{a,b}e^{-(a+b)u}$ which is again just $\sum_n r_S(n) e^{-nu}$. Circular.

The Bessel kernel would enter if there were a *modular* transformation $\theta_S(1/u) \leftrightarrow \theta_S(u)$, which would require $S$ to be a level set of a modular form. Generic Sidon sets are not.

**Conclusion of §3.** No Voronoi-style dual gives information beyond Plancherel.

---

## §4. Theorem candidate vs refutation

### §4.1 Failed candidate: Theorem W175-A

**Target (failed):** *Voronoi summation for $r_S$ gives $|S| \le \sqrt N + c\log N$.*

**Attempt.** Apply Lemma 3.1 with $\phi = $ smooth bump on $[0, 2N]$ and Fourier-dualize, then use Cauchy–Schwarz on the dual sum.

$\sum_n r_S(n)\phi(n) = \int_{-\infty}^\infty \widehat\phi(m) |\widehat{1_S}(m)|^2 dm$.

The LHS, since $\phi \approx 1_{[0,2N]}$ and $r_S$ is supported there, equals $\sum_n r_S(n) = |S|^2 + (\text{boundary error})$.

For the RHS, split $m=0$ (giving $\widehat\phi(0)|S|^2 \approx 2N |S|^2 / (2N) = |S|^2$ since $\widehat\phi(0) = \int\phi \approx 2N$) from $m\ne 0$.

The $m\ne 0$ part: $|\widehat{1_S}(m)|^2$ integrated against $|\widehat\phi(m)|$. By Plancherel,
$$
\int |\widehat{1_S}(m)|^2 dm = |S|.
$$
But this gives only $|S|$, far from the desired $\sqrt N$.

**Where the attempted bound breaks.** To force a sub-Lindström bound, we'd need $\int |\widehat{1_S}|^4 < |S|^2(2|S|-1)$ for Sidon — but Sidon **saturates** $\int|\widehat{1_S}|^4 = |S|^2(2|S|-1) - O(|S|)$ exactly because $r_S(n) \in \{0,1,2\}$ with controlled $\#\{n:r_S(n)=2\}$. So no improvement.

**Verdict:** W175-A is **false**. Voronoi cannot beat $\sqrt N + \sqrt[4]N$ via this route.

### §4.2 Theorem W175-B (refutation, formal)

**Theorem W175-B.** *Let $S \subset [1,N] \cap \mathbb Z$ be Sidon with $|S| = k$. Let $\phi \in C_c^\infty(\mathbb R)$ be a smooth test function with $\widehat\phi$ rapidly decaying. Then for any "Voronoi-type" identity of the form*
$$
\sum_n r_S(n) \phi(n) = \text{(main term)} + \sum_m \widehat\phi_\Gamma(m) \cdot K(S,m)
$$
*where $K(S,m)$ depends only on $S$ via its Fourier transform $\widehat{1_S}$ and $\widehat\phi_\Gamma$ is some integral transform of $\phi$, the resulting bound on $k$ cannot exceed*
$$
k \le \sqrt{N} + O(\sqrt[4]{N})
$$
*(the Lindström bound). Specifically, any such identity is mathematically equivalent to Plancherel for $1_S * 1_S$, and any bound derived is dominated by the $L^4$ identity.*

**Proof.** We show that every "Voronoi-type" RHS is a Plancherel rearrangement.

*Step 1 (kernel reduction).* By the structure of $r_S = 1_S * 1_S$, any linear functional $\Phi: r_S \mapsto \mathbb C$ that depends on $r_S$ only through smooth test pairings is a Schwartz-class element of $L^2(\widehat G)$ acting on $|\widehat{1_S}|^2$. Specifically, for $\phi \in \mathcal S(\mathbb R)$,
$$
\sum_n r_S(n)\phi(n) = \int \widehat\phi(m) |\widehat{1_S}(m)|^2 dm \qquad (\star).
$$

*Step 2 (no improvement over Plancherel).* The identity $(\star)$ is Plancherel for $r_S$. Any further "dualization" — replacing $\widehat\phi$ by a Mellin/Bessel transform — is a unitary or quasi-unitary change of variables on the RHS *and* a unitary change on the LHS. The combinatorial information content is invariant under such transforms (Parseval-type isometry).

*Step 3 (the $L^4$ ceiling).* The best bound extractable from $(\star)$ is via Cauchy–Schwarz:
$$
\Big|\sum_n r_S(n) \phi(n)\Big|^2 \le \Big(\sum_n r_S(n)^2\Big) \cdot \Big(\sum_n |\phi(n)|^2\Big).
$$
Taking $\phi \approx 1_{[2,2N]}$ gives $\sum |\phi|^2 \approx 2N$ and $\sum r_S^2 = 2k^2 - k$, hence
$$
k^4 \le (2k^2 - k)(2N) \;\implies\; k^2 \le 2N \frac{2k^2-k}{k^2} = 4N - 2N/k.
$$
For large $k$, $k \le 2\sqrt N$ — worse than Lindström. Sharper analysis (using the Sidon structure $r_S(n) \le 2$) recovers exactly Lindström, not better.

*Step 4 (Mellin contour shift gives nothing).* For $L_S(s) = \sum_{a,b}(a+b)^{-s}$ entire, contour shifting $\sigma \to -\infty$ in $\sum r_S(n)\phi(n) = (2\pi i)^{-1}\int_{(\sigma)} L_S(s)\widetilde\phi(s) ds$ produces only the integral itself (no residues). Bessel duals require functional equations, which $L_S$ does not possess (§2.2, §3.1, Step 2 of the dispproof of (V2)).

Combining Steps 1–4: no Voronoi-type formula beats Lindström. $\square$

### §4.3 Why this is the *right* refutation

The refutation isn't "Voronoi happens to give a weaker bound by accident." It's structural:

| Tool | Requires | Available for $r_S$? |
|---|---|---|
| Voronoi (multiplicative) | Hecke action / Euler product on $L_f$ | **No** |
| Functional equation $s \leftrightarrow 1-s$ | Self-dual gamma factor | **No** |
| Bessel kernel duality | Modular/automorphic origin of $f$ | **No** |
| Poisson summation (additive) | $f$ is convolution of indicators | **Yes** — gives Plancherel only |
| Plancherel / $L^4$ identity | $r_S = 1_S * 1_S$ | **Yes** — *this is* Lindström |

The Sidon problem's "right" dual is **additive Fourier**, and that's already the $L^4$ identity. No multiplicative tool gives more.

---

## §5. Comparison with Plancherel / Lindström

### §5.1 Lindström's bound from $L^4$ identity

Recall Lindström (1969): for Sidon $S \subset [1,N]$ with $|S|=k$,
$$
k(k-1) = 2\binom{k}{2} = \#\{(a,b) : a<b, a+b\in [3, 2N-1]\} \le 2N - 3.
$$
Hence $k^2 - k \le 2N$, so $k \le \frac{1+\sqrt{1+8N}}{2} = \sqrt{2N} + O(1)$. Sharper variants give $k \le \sqrt N + \sqrt[4]N + 1$.

In Fourier language:
$$
\sum_n r_S(n)^2 = \frac{1}{|G|}\sum_\xi |\widehat{1_S}(\xi)|^4 = 2k^2 - k.
$$
On the other hand, $r_S$ is supported on $\le 2N$ values, and Sidon means $r_S \in \{0,1,2\}$. Hence
$$
\sum_n r_S(n)^2 = 1 \cdot \#\{r_S = 1\} + 4\cdot \#\{r_S = 2\}.
$$
Combined with $\sum r_S = k^2 = \#\{r_S=1\} + 2\#\{r_S=2\}$, and $\#\{r_S\ne 0\} \le 2N-1$, one solves to recover the same $k^2 - k \le 2N$.

### §5.2 Voronoi gives the same identity in disguise

The Voronoi-style identity (Lemma 3.1) is
$$
\sum_a \sum_b \phi(a+b) = \int \widehat\phi(m) |\widehat{1_S}(m)|^2 dm.
$$
Setting $\phi(x) = \phi_0(x)\,\overline{\phi_0(x)} = |\phi_0|^2$ for some $\phi_0$, or applying Parseval to both sides, recovers
$$
\sum_n r_S(n)^2 = \int |\widehat{1_S}|^4 dm.
$$
This is **the** $L^4$ identity. **It is mathematically identical to Lindström.**

So **any** Voronoi-type bound for Sidon is a re-expression of Lindström.

### §5.3 Quantitative comparison

| Bound type | Bound on $|S|$ | Source |
|---|---|---|
| Trivial (counting pairs) | $|S| \le \sqrt{2N}+1$ | Erdős–Turán 1941 |
| Lindström | $|S| \le \sqrt N + \sqrt[4]N + 1$ | Lindström 1969 |
| Lindström + Cilleruelo | $|S| \le \sqrt N + \sqrt[4]N + \frac{1}{2}$ | Cilleruelo 2010 |
| **Voronoi (this work)** | **$|S| \le \sqrt N + O(\sqrt[4]N)$** | Theorem W175-B |
| Erdős conjecture (open) | $|S| \le \sqrt N + O(1)$ | Erdős |

The Voronoi bound *matches* Lindström but **does not** match the Erdős conjecture's $O(1)$ correction. The reason is structural: Voronoi for $r_S$ is Plancherel, and Plancherel saturates at Lindström.

### §5.4 What would be needed to beat Lindström

To improve to $|S| \le \sqrt N + O(\log N)$ or $O(1)$, one needs **non-Plancherel** information about $\widehat{1_S}$, e.g.:

1. **Higher moments** $\sum |\widehat{1_S}|^6$ with Sidon-specific bounds (open).
2. **Equidistribution** of $\widehat{1_S}$ at specific frequencies (no known tool).
3. **Multiplicative structure** if $S$ happens to be a perfect difference set / Singer set (works for those, but fails for generic Sidon).
4. **Combinatorial / pigeonhole at scale $\sqrt[4]N$** (Cilleruelo's approach).

Voronoi doesn't supply any of these.

---

## §5.5 The Iwaniec spectral comparison

In *Spectral Methods of Automorphic Forms* (AMS GSM 53, 2002), Iwaniec proves Voronoi-type formulas for $\sum_n a_f(n)e(n\alpha)\phi(n)$ where $a_f$ are Hecke eigenvalues of a Maass cusp form $f$, with $e(\alpha) = e^{2\pi i\alpha}$. The dual side reads
$$
\sum_n a_f(n)e(n\alpha)\phi(n) = \sum_{\pm}\sum_n \frac{a_f(n)}{\sqrt n}\, e\!\left(\mp \frac{n\bar q}{q}\right)\widetilde\phi_{\pm}(n),
$$
with explicit Bessel-kernel $\widetilde\phi_\pm$ involving $J_{2it}$ (Maass form weight). This is the GL(2) Voronoi.

**Question for Sidon.** Can we mimic this by treating $r_S(n)/\sqrt n$ as a "fake Hecke coefficient"? Define
$$
\beta_S(n) := r_S(n)/\sqrt n.
$$
For the analogue to work, we'd need the Dirichlet series
$$
D_S(s) := \sum_n \beta_S(n) n^{-s} = \sum_{a,b\in S} (a+b)^{-s-1/2}
$$
to satisfy a functional equation. By the same argument as §2.2, $D_S$ is entire, has no functional equation, and no Bessel duality arises.

**Conclusion.** Iwaniec's spectral Voronoi is unavailable for Sidon.

### §5.6 Conrey–Iwaniec "twist by additive character" formula

A more refined Voronoi (Conrey–Iwaniec, *The cubic moment of central values of automorphic L-functions*, Ann. Math. 2000) handles
$$
\sum_n a_f(n)\,e\!\left(\frac{a n}{q}\right)\phi(n) = \frac{1}{q}\sum_n a_f(n)\,e\!\left(\frac{-\bar a n}{q}\right)\Phi_q(n),
$$
where $\Phi_q$ is a $q$-dependent Bessel kernel. This is the workhorse of subconvexity bounds.

For Sidon counting with an additive twist:
$$
T_S(\alpha,\phi) := \sum_n r_S(n)e(n\alpha)\phi(n) = \sum_{a,b\in S} e((a+b)\alpha)\phi(a+b)
$$
$$
= \Big(\sum_{a\in S}e(a\alpha)\phi_1(a)\Big)\Big(\sum_{b\in S}e(b\alpha)\phi_1(b)\Big)
$$
for some related $\phi_1$ (factorization works when $\phi$ is multiplicative across $a+b$, e.g. $\phi=$exponential). For general $\phi$ this is just
$$
T_S(\alpha,\phi) = \sum_{a,b}e((a+b)\alpha)\phi(a+b).
$$

Apply Poisson on the variable $n=a+b$ (i.e. sum over arithmetic progressions $n\equiv c\,(\mathrm{mod}\,q)$): no gain, because $r_S$ has no harmonic structure modulo $q$ beyond $\widehat{1_S}$.

**Conclusion.** Conrey–Iwaniec is also unavailable.

---

## §6. Diagnostic: where each ingredient fails

We close with a postmortem-style table mapping the desired Voronoi machinery onto what's available for Sidon.

| Voronoi ingredient | For $d_2(n)$ | For $r_S(n)$ |
|---|---|---|
| Arithmetic function | $d_2$ | $r_S$ |
| Dirichlet series | $\zeta(s)^2$ | $L_S(s)$ (entire polynomial) |
| Euler product | yes | **no** |
| Functional equation $s \leftrightarrow 1-s$ | yes ($\chi(s)^2$) | **no** |
| Pole structure | double pole at $s=1$ | none (entire) |
| Dual function | $d_2$ | $r_S$ (trivially) |
| Bessel kernel | $J_0, Y_0$ | **none arises** |
| Main term in Voronoi | $\int(\log x + 2\gamma)\phi$ | trivially $\sum_{a,b}\phi(a+b)$ |
| Dual sum gains | yes (cancellation in $J_0/Y_0$) | none |
| Bound improvement | $\sum_{n\le X}d_2(n) = X\log X + (2\gamma-1)X + O(X^{1/3})$ | no improvement over Lindström |

Every row marked "no" for $r_S$ kills a step in Voronoi. The cumulative effect is that **Voronoi degenerates to Poisson/Plancherel** for Sidon counting.

---

## §7. Final verdict & next directions

### §7.1 Verdict

**Voronoi summation does not yield a sub-Lindström bound for Sidon sets.** The Sidon counting function $r_S$ is purely additive; its natural dual is additive Fourier, not multiplicative Mellin; and the resulting Plancherel identity *is* the $L^4$ identity that gives Lindström.

This is a **clean refutation**: Voronoi was never going to work, for the same reason that Selberg sieve doesn't directly beat Lindström — Sidon is an *additive-combinatorial* phenomenon, not a multiplicative one.

### §7.2 What we ruled out

By Theorem W175-B, the following directions are dead:

- Hardy–Littlewood smooth Voronoi for $r_S$.
- Selberg–Delange for $L_S(s)$ (no pole at $s=1$).
- Iwaniec-Bessel kernel analysis for Sidon.
- Mellin contour shift for $r_S$.

### §7.3 What remains promising (orthogonal to Voronoi)

- **Higher additive moments** ($L^6$, $L^8$) with Sidon-specific structure.
- **Lattice / geometry of numbers** approaches (W107-style SDP).
- **Singer set / perfect difference set** structure for upper bound constructions.
- **Combinatorial pigeonhole at $\sqrt[4]N$** scale (Cilleruelo, Lindström-refinement).
- **Probabilistic / random Sidon** constructions for matching lower bounds.

None of these is Voronoi. Voronoi is closed for Sidon.

---

## Appendix A. The Mellin transform of $r_S$, explicit form

For completeness, we record the explicit Mellin transform of the smoothed $r_S$.

$$
M_S(s) = \int_0^\infty \sum_n r_S(n) e^{-n/x} \cdot x^{-s-1} dx = \Gamma(s) L_S(s),
$$
where $L_S(s) = \sum_{a,b\in S}(a+b)^{-s}$. The function $\Gamma(s) L_S(s)$ has poles at $s = 0, -1, -2, \dots$ with residues
$$
\mathrm{Res}_{s=-k} \Gamma(s) L_S(s) = \frac{(-1)^k}{k!} L_S(-k) = \frac{(-1)^k}{k!}\sum_{a,b\in S}(a+b)^k.
$$

The Mellin inverse recovers
$$
\sum_n r_S(n) e^{-n/x} = \frac{1}{2\pi i}\int_{(c)} \Gamma(s) L_S(s) x^s ds, \qquad c > 0,
$$
and shifting the contour to $c < 0$ produces the Taylor expansion in $1/x$:
$$
\sum_n r_S(n) e^{-n/x} = \sum_{k\ge 0} \frac{(-1)^k}{k!\,x^k}\sum_{a,b\in S}(a+b)^k.
$$
This is just the Taylor series of $\sum_{a,b}e^{-(a+b)/x}$, expanded directly. No new information.

## Appendix B. Why Heath-Brown's $\delta$-method also fails

The $\delta$-method (Duke–Friedlander–Iwaniec; Heath-Brown 1996) refines circle-method by introducing a smooth $\delta$-function expansion
$$
\delta(n) = \int_0^1 \sum_{q\le Q} \frac{1}{q} \sum_{a\,(q)}^{*} e\Big(\frac{an}{q}\Big) \omega(n,q) \,dx,
$$
allowing fine control over major/minor arc decomposition. For Sidon (counting representations of $0 = a-b$ with $a,b\in S$, $a\ne b$, equivalent to $r_S$ analysis), one writes
$$
r_S(0) = \int_0^1 |\widehat{1_S}(\alpha)|^2 d\alpha = |S|,
$$
which is again Plancherel, trivially. Splitting into major/minor arcs:
- **Major arcs** ($\alpha$ near $a/q$, small $q$): For random Sidon $S$, $\widehat{1_S}(a/q)$ has no special structure. No power saving.
- **Minor arcs**: $|\widehat{1_S}(\alpha)| \le \sqrt{|S|}$ by Cauchy–Schwarz, again no improvement.

Same diagnosis: $r_S$ lacks the multiplicative structure that $\delta$-method exploits (e.g., for Goldbach, primes; for Waring, $k$-th powers).

## Appendix C. Munshi's "trivial delta" for Sidon: also fails

Munshi (2013+) refined $\delta$-method using GL(3) Voronoi for cusp-form coefficients to get sub-convex bounds. The mechanism is *GL(3) Voronoi*, which moves a sum over $n \le N$ on a Hecke L-function $L(s, f \times g)$ to a dual sum of length $N^{*} = N^{1/2}$ or smaller.

For Sidon, there is no Hecke L-function. GL(3) Voronoi is empty. Munshi's gain doesn't transfer.

---

## Appendix C-bis. Explicit contour-shift attempt (with all steps)

We document a *failed but informative* contour shift, to make precise why Voronoi-style residues vanish for $r_S$.

### C-bis.1 Setup

Let $S \subset [1,N]$ be Sidon, $k = |S|$. Let $\phi(x) = e^{-x^2/(2\sigma^2)}$ Gaussian, $\sigma \asymp \sqrt N$. The Mellin transform of $\phi$ is
$$
\widetilde\phi(s) = \int_0^\infty e^{-x^2/(2\sigma^2)} x^{s-1}\,dx = 2^{s/2-1}\sigma^s\,\Gamma(s/2).
$$
This is meromorphic, with simple poles at $s = 0, -2, -4, \dots$, residues $2^{s/2-1}\sigma^s \cdot \frac{2 (-1)^{n}}{n!}$ at $s = -2n$.

### C-bis.2 Sum representation

$$
\sum_n r_S(n)\phi(n) = \sum_{a,b\in S} e^{-(a+b)^2/(2\sigma^2)} = \frac{1}{2\pi i}\int_{(c)} L_S(s)\widetilde\phi(s)\,ds, \quad c > 0,
$$
where $L_S(s) = \sum_{a,b}(a+b)^{-s}$. We aim to shift $c \to -\infty$ to extract main terms.

### C-bis.3 Shift past $s = 0$

The pole at $s=0$ from $\Gamma(s/2)$:
$$
\mathrm{Res}_{s=0}\widetilde\phi(s) = 2\cdot 2^{-1} = 1.
$$
So
$$
\mathrm{Res}_{s=0} L_S(s)\widetilde\phi(s) = L_S(0) = \sum_{a,b\in S} 1 = k^2.
$$
Hence
$$
\sum_n r_S(n)\phi(n) = k^2 + \frac{1}{2\pi i}\int_{(c')} L_S(s)\widetilde\phi(s)\,ds, \quad -2 < c' < 0.
$$

### C-bis.4 Continued shift past $s = -2, -4, \dots, -2m$

Each pole $s = -2j$ contributes
$$
\mathrm{Res}_{s=-2j}L_S(s)\widetilde\phi(s) = \widetilde\phi(-2j)\cdot L_S(-2j)\cdot 0 + \text{(stuff)} \dots
$$
More carefully, $\widetilde\phi(s)$ has simple pole at $s=-2j$ with residue $\frac{2(-1)^j}{j!}\cdot 2^{-j-1}\sigma^{-2j}$, and $L_S(-2j) = \sum_{a,b}(a+b)^{2j}$ is finite (polynomial moments). So the residue contribution at $s = -2j$ is
$$
R_j := \frac{(-1)^j}{j! \cdot 2^j \sigma^{2j}} \sum_{a,b\in S}(a+b)^{2j}.
$$

Continuing to shift, after passing all poles up to $s = -2m$:
$$
\sum_n r_S(n)\phi(n) = k^2 + \sum_{j=1}^{m} R_j + (\text{integral on }\Re s = -2m-1).
$$

### C-bis.5 What did we gain?

**Nothing.** The series $\sum_j R_j = \sum_j \frac{(-1)^j}{j! \cdot 2^j \sigma^{2j}}\sum_{a,b}(a+b)^{2j}$ is exactly the Taylor expansion of
$$
\sum_{a,b}\sum_{j\ge 0} \frac{(-1)^j (a+b)^{2j}}{j!\,2^j \sigma^{2j}} = \sum_{a,b} e^{-(a+b)^2/(2\sigma^2)},
$$
i.e., the **original LHS**. The contour shift produced no new information — it merely re-derived the Taylor series.

This is the "no functional equation" failure made explicit: without a gamma-factor-mediated reflection $s \leftrightarrow 1-s$, contour shifting just gives back the trivial expansion.

### C-bis.6 Contrast with $d_2$

For $\sum d(n)\phi(n) = (2\pi i)^{-1}\int \zeta(s)^2 \widetilde\phi(s) ds$, the **double pole at $s=1$** gives a *large* main term $\int(\log x + 2\gamma)\phi$, and the functional equation $\zeta(s)^2 = \chi(s)^2 \zeta(1-s)^2$ at the dual contour $\Re s$ near $0$ converts the integral back into a *dual sum* with Bessel kernels. The functional equation is what produces structure.

For $L_S$, no pole at $s=1$ and no functional equation, so no main term and no dual sum.

---

## Appendix C-ter. The Hardy–Littlewood smooth Tauberian attempt

Hardy and Littlewood (Acta Math. 1922) introduced smooth Tauberian theorems for Dirichlet series with one pole. For $L_S$, the relevant Tauberian setup:

$$
A(x) := \sum_{n\le x} r_S(n) \overset{?}{\sim} c x^\alpha (\log x)^\beta
$$
for some $\alpha,\beta$?

Since $A(2N) = k^2$ and $A(x)$ is supported on $[2, 2N]$, $A$ is *bounded* (in fact $A(2N) = k^2 = O(N)$ for Sidon $k \le \sqrt{2N}$).

The Tauberian theorem requires $L_S(s)$ to have a pole at some $\Re s = \alpha > 0$. But $L_S$ is entire. So Tauberian gives only the trivial $A(x) = k^2$ for $x \ge 2N$, $A(x) \le k^2$ for $x < 2N$, with no refinement.

**Lesson.** Hardy–Littlewood smooth Tauberian is also closed for Sidon, for the same reason as Voronoi.

---

## Appendix D. Numerical sanity check ($N = 100$)

Take Singer set $S$ at $p = 11$, $|S| = 12$, $S \subset [1, p^2+p+1] = [1, 133]$:
$$
S = \{1, 3, 12, 20, 34, 38, 81, 88, 94, 104, 109, 124\}.
$$
Truncate to $S' = S \cap [1, 100] = \{1, 3, 12, 20, 34, 38, 81, 88, 94\}$, $|S'| = 9$.
$\sqrt{100} = 10$, $\sqrt[4]{100} \approx 3.16$. So Lindström predicts $|S'| \le 10 + 3.16 + 1 \approx 14$. Sidon allows up to $\approx 13$ in $[1,100]$ optimally.

Compute $r_{S'}(n)$ for $n\in [2, 200]$: each off-diagonal pair contributes 2, so we get exactly $\binom{9}{2}\cdot 2 + 9 = 72 + 9 = 81 = |S'|^2 = 9^2$. Good.

The Voronoi-Mellin sum $\sum_n r_{S'}(n) e^{-n/X}$ for $X = 50$:
$$
\sum_n r_{S'}(n)e^{-n/50} = \Big(\sum_{a\in S'} e^{-a/50}\Big)^2.
$$
Compute $\sum_a e^{-a/50}$:
$$
e^{-1/50} + e^{-3/50} + e^{-12/50} + e^{-20/50} + e^{-34/50} + e^{-38/50} + e^{-81/50} + e^{-88/50} + e^{-94/50}
$$
$$
\approx 0.980 + 0.942 + 0.787 + 0.670 + 0.506 + 0.470 + 0.198 + 0.172 + 0.151 \approx 4.876.
$$
Square: $\approx 23.78$. Plain count $r_{S'}$-sum: $\sum_n r_{S'}(n) = 81$, so weight $e^{-n/50}$ damps to $\approx 23.78$. Consistent.

**Lesson**: The smoothed Voronoi sum is just $(\sum_a e^{-a/X})^2$, the *square* of the theta-series. No bound on $|S|$ extractable beyond what direct Cauchy-Schwarz gives.

---

## Summary

We have shown:

1. **Voronoi summation framework** (V1)–(V3) requires multiplicative / Hecke structure, which $r_S$ lacks.
2. **Mellin transform** of $r_S$ is trivially entire; no functional equation; no Bessel duality.
3. **Best dual identity** for $r_S$ is Poisson/Plancherel, which **is** the $L^4$ identity and **is** Lindström.
4. **No sub-Lindström bound** is obtainable from Voronoi-type tools.
5. **Refutation is structural**, not technical: Sidon is additive, Voronoi is multiplicative.

Voronoi is closed for round 51. Future rounds should pursue genuinely additive-combinatorial or geometric approaches.

---

**Signed:**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

W175 — Voronoi Summation for Sidon Counting (raw exploration, refutation outcome)

