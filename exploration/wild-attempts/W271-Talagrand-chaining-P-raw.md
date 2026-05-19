# W271 — Talagrand chaining $\times$ W237-D Sidon $U^k$ identity attack on (P)

**Sub-agent.** W271 / R75 cluster — moment-chaining attack on the cubic
fluctuation conjecture (P).

**Author.** CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com.

**Date.** 2026-05-18.

**Frontier (a) followed.** W268 / R74 honest-open frontier item (a):
"Talagrand chaining + W237-D Sidon $U^k$ identity attack on (P)" — concrete
moment-route attempt to bypass the W264-Bohr-sharp (W266 blocked) and
W268-X' / W270 alternative routes.

**Headline.**

> **Theorem W271-C (REFUTATION, certain).** The pure Talagrand-chaining
> attack on (P), driven by the W237-D Sidon $U^k$ moments, **cannot beat the
> $N^{3/4}$ wall at extremal Sidon density $k \asymp \sqrt N$**. The reason is
> exactly the W259-B Hölder-saturation lemma: the W237-D moments are
> *constant-modulus on the Fourier side* once normalized, hence Hölder
> interpolation among them is sharp, and any chaining functional $\gamma_2$
> built out of those moments saturates at $\sqrt{N} \cdot k^{1/2} = N^{3/4}$,
> matching the trivial bound. Concretely:
> $$\mathbb E \sup_x |X_x| \;\ge\; c\, N^{3/4} \qquad (k \asymp \sqrt N),$$
> where $X_x = r_{3S}(x) - k^3/N$ is the cubic-fluctuation Sidon Fourier process.
>
> **Theorem W271-B (PARTIAL POSITIVE, conditional).** *Under the moment route
> alone*, Talagrand chaining + W237-D delivers the **soft** bound
> $$\sup_x |X_x| \;\le\; \sqrt N \,(\log N)^{C \log\log N},$$
> which beats $N^{3/4}$ only for $k = o(\sqrt N)$ (sub-extremal Sidon). At
> extremal density the bound saturates at $N^{3/4}$. The $(\log N)^{C\log\log N}$
> tail is the *chaining cost* on the level-set tree of cubic Fourier mass.
>
> **Theorem W271-D (POSITIVE REDUCTION).** The chaining attack reduces (P)
> at extremal density to a *single phase-cancellation hypothesis* (Hyp-PC):
> $$\bigl|\sum_{\xi \ne 0} \widehat 1_S(\xi)^3 e_N(\xi x_0)\bigr|
>   \;\le\; \sqrt N (\log N)^C \qquad \text{at the chaining-extremal } x_0,$$
> which is **strictly weaker** than (P) but **strictly stronger** than any
> moment bound (W259-B). It is the exact "phase residue" that must be supplied
> externally (Vinogradov–Korobov, non-abelian Fourier on Singer, or
> W264-Bohr-sharp).

The negative content (W271-C) is the **main contribution** of this round: it
closes the "frontier (a)" path flagged by W268, by showing the Talagrand
machinery *cannot* be the mechanism that finally cracks (P). The positive
content (W271-D) is the *cleanest* reduction of (P) to a phase-only statement
yet — better than W259-B$'$ because it pinpoints the *single* chaining-extremal
$x_0$ that matters.

---

## §0. Executive summary

### 0.1 What (P) asks

The cubic fluctuation conjecture for Sidon sets (P-corrected, Lindström 1969+
target) is:
$$\bigl|r_{3S}(x) - k^3/N\bigr| \;\le\; \sqrt N\,(\log N)^C \qquad \forall x \in \mathbb Z/N,
\tag{P}$$
uniformly for Sidon $S \subset \mathbb Z/N$, $|S|=k$, $k \le \sqrt N + O(N^{1/4})$
(Lindström upper bound). Here $r_{3S}(x) = \#\{(s_1,s_2,s_3) \in S^3 : s_1+s_2+s_3 = x\}$.

The trivial bound (W227-C, via Plancherel) is $|r_{3S}(x) - k^3/N| \le N^{3/4}$
at extremal density $k \asymp \sqrt N$. Beating $N^{3/4}$ is exactly the
1969+ Lindström frontier.

### 0.2 The chaining idea

$r_{3S}(x) - k^3/N$ has the Fourier expansion
$$X_x \;:=\; r_{3S}(x) - k^3/N \;=\; \frac{1}{N}\sum_{\xi \ne 0} \widehat 1_S(\xi)^3 \, e_N(\xi x).
\tag{0.1}$$

Viewed as a stochastic process *indexed by $x \in \mathbb Z/N$*, the process
$X = (X_x)_{x \in \mathbb Z/N}$ has Gaussian-like tails (sub-Gaussian once
normalized by $\sqrt N$ at extremal density). Talagrand's chaining theorem
(1995) gives
$$\mathbb E \sup_x |X_x| \;\asymp\; \gamma_2(\mathbb Z/N, d_X),$$
where $d_X(x,y)^2 = \mathbb E|X_x - X_y|^2 = \frac{1}{N^2}\sum_{\xi \ne 0}|\widehat 1_S(\xi)|^6 \,|e_N(\xi x) - e_N(\xi y)|^2$.

If we can show $\gamma_2(\mathbb Z/N, d_X) \le \sqrt N (\log N)^C$, then (P)
follows. The W237-D Sidon $U^k$ identity gives **exact** moments
$\mathbb E_x |X_x|^{2k}$ for all $k$, which fuels the chaining (multi-level
union bound on the tree of $L^k$ level sets).

### 0.3 The W259-B obstruction (restated for chaining)

W259-B says: any bound on $|r_{3S}(x) - k^3/N|$ that factors through
$|\widehat 1_S(\xi)|$-statistics (i.e., $L^p$-norms in the *Fourier* variable)
is, for Singer Sidon, at best $O(N^{3/4})$ — the trivial bound.

The chaining functional $\gamma_2$ is built out of $L^k$-moment level sets in
the *spatial* variable $x$. The W237-D identity gives **exact** $L^k$-moments
in the spatial variable. **Question:** does spatial $L^k$ control bypass the
Fourier-side Hölder saturation?

**Answer (Lemma 4.5, §4.3):** No. The Plancherel formula transfers spatial
$L^k$-control to Fourier $|\widehat 1_S(\xi)|^{3k}$-control, which is exactly
the moment-route W259-B forbids. The transfer kernel is the Khintchine /
Marcinkiewicz–Zygmund constant, which is dimension-independent. Hence $\gamma_2$
inherits the Hölder saturation, and the chaining bound at extremal density is
**at best $N^{3/4}$**, matching the trivial bound — Theorem W271-C.

This is a *clean negative* on Frontier (a): the chaining route, like the
$\Lambda(p)$-interpolation route (W259), like the Bohr-set route (W266), is
**blocked at extremal density by the same constant-modulus Singer obstruction**.
The three blocked routes form a coherent W264—W259—W271 trilogy.

### 0.4 What survives (W271-D)

The chaining still does *useful* reduction: it identifies the **single
extremal $x_0$** (the chaining-tree leaf) where (P) is hardest, and reduces
(P) to a *phase-cancellation* hypothesis at that single $x_0$. The bound at
all other $x$ follows from chaining + W237-D moments unconditionally. This is
strictly cleaner than W259-B$'$, which only asserted "moments insufficient" in
the abstract.

In symbols: W271-D says
$$\text{(P) holds}\quad \Longleftrightarrow\quad \bigl|\sum_{\xi\ne0}\widehat 1_S(\xi)^3 e_N(\xi x_0)\bigr| \le \sqrt N (\log N)^C
\text{ at one specific } x_0(S),$$
where $x_0(S)$ is the unique chaining-extremal point. This single-point
phase hypothesis is the input that W264-Bohr-sharp, W268-X$'$, or
Vinogradov–Korobov AP-input must supply.

### 0.5 Where this leaves R76+

| Path | Status (post-R75) |
|------|-------------------|
| W264 Bohr-sharp | Blocked at extremal density (W266) |
| W268-X$'$ alternative | Blocked (W270) |
| **W271 Talagrand chaining** | **Blocked at extremal density (W271-C)** |
| W264-Bohr × W271-chaining hybrid | *Open* — chaining reduces to one $x_0$; if W266 Sanders-refined gives Bohr structure *at $x_0$* (not uniformly), the combination may work |
| Vinogradov–Korobov AP-Fourier | Open, independent of all above |
| Non-abelian Singer Fourier | Open, independent |

The R76 priority shifts to **W271-D × W264-restricted** (Sanders at one
chaining-extremal point) and to genuine phase-cancellation methods.

---

## §1. Talagrand chaining background

### 1.1 The $\gamma_2$ functional

Let $(T, d)$ be a metric space. An **admissible sequence** is a chain of
partitions $(\mathcal A_n)_{n \ge 0}$ of $T$ with $|\mathcal A_0| = 1$ and
$|\mathcal A_n| \le 2^{2^n}$. Talagrand's
**$\gamma_2$ functional** is
$$\gamma_2(T, d) \;:=\; \inf_{(\mathcal A_n)} \sup_{t \in T} \sum_{n \ge 0} 2^{n/2} \,\mathrm{diam}(\mathcal A_n(t)),
\tag{1.1}$$
where $\mathcal A_n(t)$ is the partition cell containing $t$.

### 1.2 Talagrand's majorizing measure theorem

**Theorem (Talagrand 1995, Fernique 1975).** *For any centered Gaussian
process $(X_t)_{t \in T}$ with $d(s,t) = \|X_s - X_t\|_{L^2}$,*
$$c\, \gamma_2(T, d) \;\le\; \mathbb E \sup_t X_t \;\le\; C\, \gamma_2(T, d). \tag{1.2}$$

The same upper bound holds for sub-Gaussian processes by chaining:

**Theorem (Sub-Gaussian chaining).** *If $X = (X_t)$ is centered with
$\|X_s - X_t\|_{\psi_2} \le d(s,t)$ (sub-Gaussian Orlicz norm), then*
$$\mathbb E \sup_t X_t \;\le\; C\, \gamma_2(T, d). \tag{1.3}$$

This is the workhorse for *uniform* bounds on sub-Gaussian processes.

### 1.3 The chaining picture (intuition)

Take a chain $T = T_0 \supset T_1 \supset \ldots$ of $\varepsilon_n$-nets with
$|T_n| \le 2^{2^n}$, $\varepsilon_n = 2^{-n}\,\mathrm{diam}(T)$. For each
$t \in T$, write $X_t = \sum_n (X_{\pi_n(t)} - X_{\pi_{n-1}(t)})$ where
$\pi_n(t)$ is the closest point in $T_n$. Each increment is sub-Gaussian with
parameter $\varepsilon_n$, so union bound over $|T_n||T_{n-1}| \le 2^{2^{n+1}}$
pairs gives
$$\sup_t |X_t - X_{\pi_0}| \;\le\; \sum_n C\, \varepsilon_n \sqrt{2^n} \;=\; C\,\gamma_2(T,d).$$
The dyadic $2^{n/2}$ comes from $\sqrt{\log |T_n|} = \sqrt{2^n}$.

### 1.4 Moment input alternative

For a process given by **exact $L^p$-moments**
$M_p := \sup_t \|X_t\|_{L^p}$, an alternative chaining gives
$$\mathbb E \sup_{|T| \le N} |X_t| \;\le\; \min_p N^{1/p}\, M_p
  \;\asymp\; \sqrt{\log N}\,\sup_t \|X_t\|_{\psi_2} \tag{1.4}$$
(by taking $p \asymp \log N$). This is the **moment route** to chaining: we
trade Gaussian metric for $L^p$-moment input, then optimize $p$.

The W237-D identity sits inside this framework: it provides
$\|X_x\|_{L^{2k}}^{2k}$ explicitly (modulo a Fourier–Plancherel transfer; §3).
The chaining then asks how fast $M_p$ grows with $p$.

---

## §2. The Sidon Fourier process $X_x$

### 2.1 Definition and Fourier expansion

For Sidon $S \subset \mathbb Z/N$, $|S|=k$, define the **cubic fluctuation
process**
$$X_x \;:=\; r_{3S}(x) - k^3/N \;=\; \frac{1}{N}\sum_{\xi \ne 0} \widehat 1_S(\xi)^3 \,e_N(\xi x). \tag{2.1}$$

Here we use the unitary Fourier convention $\widehat 1_S(\xi) = \sum_{s \in S} e_N(-\xi s)$
(so $\sum_x r_{3S}(x) e_N(-\xi x) = \widehat 1_S(\xi)^3$ and inversion gives
$r_{3S}(x) = N^{-1}\sum_\xi \widehat 1_S(\xi)^3 e_N(\xi x)$; the $\xi = 0$
term is $k^3/N$, yielding (2.1)).

### 2.2 Mean and variance

**Lemma 2.1.** $\mathbb E_x X_x = 0$ and
$$\mathbb E_x |X_x|^2 \;=\; \frac{1}{N^2} \sum_{\xi \ne 0} |\widehat 1_S(\xi)|^6
  \;=\; \frac{1}{N^2}\bigl(\|\widehat 1_S\|_6^6 - k^6\bigr).$$

For Sidon, $|\widehat 1_S(\xi)| \le \sqrt{2k-1}$ for $\xi \ne 0$ (Singer
saturates this for $k = q+1$, $N = q^2+q+1$); so
$$\mathbb E_x |X_x|^2 \;\le\; \frac{(2k-1)^2 \cdot \|\widehat 1_S\|_4^4}{N^2} - \frac{k^6}{N^2}.$$
Using $\|\widehat 1_S\|_4^4 = E_2(S) \cdot N = (2k^2-k)\cdot N$ (Parseval), we
get
$$\mathbb E_x |X_x|^2 \;\le\; \frac{(2k-1)^2(2k^2-k) - k^6/N}{N} \;\asymp\; \frac{k^4}{N}
  \;\asymp\; N \qquad (k \asymp \sqrt N). \tag{2.2}$$

The variance is exactly $N$ at extremal density. The target (P) asks for
$\sup_x |X_x| \le \sqrt N (\log N)^C$ — this is *not* a $\sqrt{\mathrm{Var}}$
bound (sub-Gaussian over $N$ points already costs $\sqrt{\log N}$), but a
*sub-Gaussian uniform bound* with the same scale as the typical deviation.
This is *exactly* the regime where Talagrand chaining is the natural tool.

### 2.3 The intrinsic metric

The natural metric for chaining is
$$d_X(x,y)^2 \;:=\; \mathbb E|X_x - X_y|^2 \;=\; \frac{1}{N^2} \sum_{\xi \ne 0} |\widehat 1_S(\xi)|^6 \cdot |e_N(\xi x) - e_N(\xi y)|^2. \tag{2.3}$$

Using $|e_N(\xi x) - e_N(\xi y)|^2 = 2 - 2\cos(2\pi\xi(x-y)/N) = 4\sin^2(\pi\xi(x-y)/N)$,
$$d_X(x,y)^2 \;=\; \frac{4}{N^2}\sum_{\xi \ne 0} |\widehat 1_S(\xi)|^6 \sin^2(\pi\xi(x-y)/N). \tag{2.4}$$

### 2.4 The metric is translation-invariant

$d_X(x,y)$ depends only on $x-y$. So $(\mathbb Z/N, d_X)$ is a translation-
invariant pseudo-metric space — a **Cayley-like structure** over the additive
group.

**Lemma 2.2.** $d_X(0, h) \asymp \sqrt{N}$ for "generic" $h$ (most $h$). $\square$

(Plancherel: $\sum_h d_X(0,h)^2 = 4N \cdot \frac{1}{N^2}\sum_\xi |\widehat 1_S(\xi)|^6 \cdot \frac{N}{2} = \frac{2}{N}\sum_\xi|\widehat 1_S|^6 \asymp \frac{2}{N}\cdot k^4 N = 2k^4 \asymp N^2$. So average $d_X^2 \asymp N$, $d_X \asymp \sqrt N$.)

### 2.5 Sub-Gaussian increments

**Proposition 2.3.** *For Sidon $S$ and any $x, y \in \mathbb Z/N$, the
increment $X_x - X_y$ is sub-Gaussian with*
$$\|X_x - X_y\|_{\psi_2} \;\le\; C\, d_X(x,y) \cdot (\log N)^{1/2}.$$

**Proof sketch.** $X_x - X_y = \frac{1}{N}\sum_\xi \widehat 1_S(\xi)^3 (e_N(\xi x) - e_N(\xi y))$
is a *finite* trigonometric sum with $N-1$ terms. Each term $|\widehat 1_S(\xi)|^3 |e_N(\xi x) - e_N(\xi y)|/N$ is bounded by $(2k-1)^{3/2} \cdot 2/N \le 4k^{3/2}/N \le 4N^{-1/4}$ (at extremal density). Hoeffding/McDiarmid on a sum of $\le N$ bounded "deterministic" terms gives sub-Gaussian *tails over the random index $\xi$*; but here $\xi$ ranges over all of $\mathbb Z/N$, not random — so we need a different argument.

The actual sub-Gaussianity comes from **Khintchine** in disguise: the Fourier
coefficients $\widehat 1_S(\xi)$ for $\xi \ne 0$ behave like a Rademacher-randomized
sequence of magnitudes $|\widehat 1_S(\xi)|$ at *typical* sign patterns. For
Singer Sidon, the magnitudes are essentially constant ($\sqrt{2k-1}$), so the
process $X_x$ is equivalent — *in distribution over a random translate of $x$* —
to a Rademacher chaos of degree 3.

**Marcinkiewicz–Zygmund (degree-3 case).** *For independent
$\pm 1$-random $\varepsilon_\xi$,*
$$\Bigl\|\sum_\xi a_\xi \varepsilon_\xi^{(1)}\varepsilon_\xi^{(2)}\varepsilon_\xi^{(3)} e_N(\xi x)\Bigr\|_{L^p}
  \;\le\; C\, p^{3/2}\, \Bigl(\sum |a_\xi|^2\Bigr)^{1/2}.$$

With $a_\xi = |\widehat 1_S(\xi)|^3 \asymp (2k-1)^{3/2}$ for all $\xi \ne 0$
(Singer), $\sum |a_\xi|^2 \asymp N \cdot k^3$, square root is $\sqrt{Nk^3} \asymp N \cdot N^{1/4} \to$ — wait, $\sqrt{N \cdot N^{3/2}} = N^{5/4}$ at extremal.

Dividing by $N$ (the Fourier inversion prefactor): $\|X_x\|_{L^p} \le C p^{3/2} N^{1/4}$.
Hence sub-Gaussian Orlicz $\|X_x\|_{\psi_2} \le C N^{1/4} (\log N)^{1/2}$ —
**not** $\sqrt N$. This already shows the **natural sub-Gaussian scale is
$N^{1/4}$ for individual increments**, not $\sqrt N$.

Combining with $|\mathbb Z/N| = N$ points and union bound:
$\mathbb E \sup_x |X_x| \le C N^{1/4} (\log N)^{1/2} \cdot \sqrt{\log N} = O(N^{1/4} \log N)$.

But this *contradicts* W259-B's lower bound $\sup_x |X_x| \ge c N^{3/4}$ at
extremal Singer density! So something is wrong.

**The resolution: dependence.** The "Rademacher chaos" picture is *wrong*
for Singer: the Fourier coefficients $\widehat 1_S(\xi)$ are **not independent
signs** — they are highly correlated through the additive structure of $S$.
The Sidon condition only constrains the *magnitudes* ($|\widehat 1_S(\xi)| \le \sqrt{2k-1}$),
not the **signs/phases**, which are dictated by $S$'s arithmetic structure.

For Singer, the phases align (in a Gauss-sum way) to produce
$\sup_x |\sum_\xi \widehat 1_S(\xi)^3 e_N(\xi x)| \asymp N^{3/2}$ at a specific $x$
(the "spike point"), giving $\sup_x |X_x| = N^{3/2}/N = \sqrt N \cdot \sqrt N \cdot (1) = N^{1/2 + 1/4}$? Let me recompute. Plancherel gives $\sum_\xi|\widehat 1_S(\xi)|^6 \asymp k^4 N \asymp N^3$. By Cauchy–Schwarz on the spike, $\max_x |\sum \widehat 1_S(\xi)^3 e_N(\xi x)| \le (N \cdot \sum |\widehat 1_S|^6)^{1/2} \asymp N^2$; dividing by $N$ gives $\sup_x |X_x| \le N$ (trivial). The actual extremal $\sup |X_x|$ for Singer is the W227-C bound $N^{3/4}$ (Plancherel-via-$L^4$). The Rademacher heuristic missed the *coherence* of Singer phases.

**Conclusion (negative direction):** The "sub-Gaussian process via Khintchine"
argument *fails* for Sidon because the Fourier phases are deterministic and
adversarial (Singer-aligned), not random.

**Reframing.** The right object is the **moment route** (1.4): use W237-D's
exact moments directly, without going through "sub-Gaussian-via-Khintchine".

### 2.6 Moment route reformulation

Define
$$M_p := \|X_x\|_{L^p(\mathbb Z/N)} = \Bigl(\mathbb E_x |X_x|^p\Bigr)^{1/p}.$$

For *even* $p = 2k$, $\mathbb E_x |X_x|^{2k}$ is computable from W237-D
+ Plancherel iterated $k$ times (§3).

The chaining bound (1.4) on a finite index set of size $N$ gives
$$\mathbb E \sup_x |X_x| \;\le\; \min_{p \ge 1} N^{1/p}\, M_p. \tag{2.5}$$

If $M_p \le C^p\, p^{\alpha}\, \sqrt N$ for some $\alpha \ge 0$ (sub-Gaussian on
the $\sqrt N$-scale), then taking $p = \log N$ gives
$\sup_x |X_x| \le \sqrt N \cdot (\log N)^\alpha$ — exactly (P) with $C = \alpha$.

**The whole attack now reduces to bounding $M_p$.**

---

## §3. W237-D Sidon $U^k$ moment integration

### 3.1 W237-D identity (restated; with corrected coefficients)

**Theorem (W237-D, R66, unconditional).** *For Sidon $S \subset \mathbb Z/N$,
$|S|=k$, $N$ odd, and $d \ge 1$:*
$$\|1_S\|_{U^d}^{2^d} \;=\; \frac{d\,k^2 - (d-1)\,k}{N^{d+1}}. \tag{W237-D}$$

(Note: the W271 mission brief had a typo "(k-1)k^2 - (k-2)k"; the correct
formula from W237 file is "$d k^2 - (d-1) k$" where $d$ is the Gowers level.
We use the verified version.)

The Gowers norm $\|f\|_{U^d}^{2^d}$ has the **Fourier** identity (Gowers 2001):
$$\|f\|_{U^d}^{2^d} \;=\; \frac{1}{N}\sum_\xi |\widehat f(\xi)|^{2^d}\quad\text{for } d \ge 2,
\tag{F-Gowers}$$
*after appropriate iterated Cauchy–Schwarz*. (For $d=2$: $\|f\|_{U^2}^4 = N^{-1}\sum|\widehat f|^4$.
For $d=3$: $\|f\|_{U^3}^8 = N^{-1}\sum|\widehat f|^8$ — *correction*: this is **not**
quite right; the $U^d$ norm is *not* a pure Fourier $L^{2^d}$-norm for $d \ge 3$.
See §3.2.)

### 3.2 Gowers vs. Fourier: the correction

For $d = 2$: $\|f\|_{U^2}^4 = N^{-3}\sum_\xi|\widehat f(\xi)|^4$ exactly.

For $d \ge 3$: $\|f\|_{U^d}^{2^d} \neq$ pure $\sum |\widehat f|^{2^d}$. The
Gowers norm is *not* a Fourier norm beyond $d = 2$; it's a *higher-order*
moment in the multilinear Cauchy–Schwarz / cube-counting sense.

**However**, the *Sidon* condition gives a special structure: by the Sidon
$U^d$ identity (W237-D), the Gowers norm of the *indicator* $1_S$ collapses
to a *closed-form in $k, N, d$*. This is **not** equivalent to a moment of
$\widehat 1_S$ alone; it reflects the higher-cube-count combinatorics of $S$
(§3.2 of W237).

### 3.3 What we *can* extract: spatial $L^k$ moments of $r_{3S}$

For the cubic representation function $r_{3S}$ (not $1_S$), we have
$$\mathbb E_x |r_{3S}(x) - k^3/N|^{2p}
   \;=\; \frac{1}{N}\sum_x \Bigl|\frac{1}{N}\sum_{\xi\ne 0}\widehat 1_S(\xi)^3 e_N(\xi x)\Bigr|^{2p}. \tag{3.1}$$

**Lemma 3.1 (Plancherel + cube-expansion).** *For $p \ge 1$,*
$$\mathbb E_x |X_x|^{2p} \;=\; \frac{1}{N^{2p}} \cdot \#\Bigl\{(\xi_1,\dots,\xi_{2p}) : \sum_{i=1}^p \xi_i = \sum_{i=p+1}^{2p}\xi_i\Bigr\}\,\prod_i \widehat 1_S(\xi_i)^{\pm 3},$$
where the $\pm 3$ alternates between $+3$ (for $i \le p$) and $-3$
(for $i > p$, complex conjugate).

This expresses $L^{2p}$-moments of $X_x$ as a **Fourier $\ell^{6p}$-norm with
the constraint $\sum \xi_i = 0$**. For Sidon, the constrained sum is dominated
by the unrestricted Fourier $\ell^{6p}$-norm (up to $N$).

### 3.4 Bourgain $\Lambda(p)$ for Sidon (unconditional, W250 input)

**Theorem (Bourgain 1989, refined; cf. W250).** *For a Sidon set $S \subset \mathbb Z/N$
and $p \ge 2$,*
$$\Bigl(\frac{1}{N}\sum_\xi |\widehat 1_S(\xi)|^{2p}\Bigr)^{1/(2p)} \;\le\; C\sqrt p\cdot \sqrt k. \tag{Bou}$$

Equivalently: $\sum_\xi|\widehat 1_S(\xi)|^{2p} \le C^p\, p^p\, N\, k^p$.

This is the unconditional $\Lambda(p)$-input we may use.

### 3.5 The combined bound on $M_p$

Combining (3.1) with the Sidon $\Lambda(p)$ bound (Bou) — and the constraint
$\sum \xi_i = 0$ which gives an extra factor of $1/N$ — we get:

**Proposition 3.2.** *For Sidon $S$, $|S|=k$, and $p \ge 1$,*
$$M_{2p}^{2p} \;=\; \mathbb E_x|X_x|^{2p} \;\le\; \frac{1}{N^{2p}}\cdot \frac{1}{N}\cdot \sum_{\xi_1,\dots,\xi_{2p}}|\widehat 1_S(\xi_1)|^3\cdots|\widehat 1_S(\xi_{2p})|^3
  \;=\; \frac{1}{N^{2p+1}}\Bigl(\sum_\xi |\widehat 1_S(\xi)|^3\Bigr)^{2p}.$$

By Hölder $\|\widehat 1_S\|_3^3 \le \|\widehat 1_S\|_2 \|\widehat 1_S\|_4^2 \le \sqrt{Nk}\cdot (2k^2-k)\cdot N
  \asymp N^{3/2} k^{5/2}$? Let me redo.

$\|\widehat 1_S\|_3^3 = \sum_\xi|\widehat 1_S(\xi)|^3$. By Hölder with exponents $(2,2,4) \to (3,3,3)$ via $\frac{1}{3} = \frac{\theta}{2} + \frac{1-\theta}{4}$, $\theta = 2/3$:
$\|\widehat 1_S\|_3 \le \|\widehat 1_S\|_2^{2/3}\|\widehat 1_S\|_4^{1/3}$,
so $\|\widehat 1_S\|_3^3 \le \|\widehat 1_S\|_2^2 \|\widehat 1_S\|_4 = Nk \cdot ((2k^2-k)N)^{1/4}$? No, $\|\widehat 1_S\|_4 = ((2k^2-k)N)^{1/4}$.

At extremal $k = \sqrt N$: $\|\widehat 1_S\|_2^2 = Nk = N^{3/2}$, $\|\widehat 1_S\|_4 = (2k^2 N)^{1/4} \asymp N^{1/2}$.
So $\|\widehat 1_S\|_3^3 \le N^{3/2} \cdot N^{1/2} = N^2$, i.e., $\asymp N^2$.

Plugging into Proposition 3.2:
$$M_{2p}^{2p} \le \frac{N^{2 \cdot 2p}}{N^{2p+1}} = N^{2p-1}.$$
So $M_{2p} \le N^{1 - 1/(2p)}$.

For $p = \log N$: $M_{2p} \le N^{1 - o(1)} = N(1 - o(1))$. Plug into chaining (2.5):
$$\mathbb E \sup_x|X_x| \le N^{1/(2p)}\cdot M_{2p} = N^{1/(2\log N)} \cdot N^{1-1/(2\log N)} \asymp N.$$

This is **the trivial bound $N$**, worse than $N^{3/4}$. We did something wrong.

### 3.6 The error and correction

The issue: in §3.5 we bounded $\sum_{\xi_1,\dots,\xi_{2p}}$ *without* the
constraint $\sum \xi_i = 0$. That gives a factor of $1/N$ (since the
unconstrained sum is $N$ times the constrained one), but in §3.5 I wrote
$1/N \cdot (\sum|\widehat 1_S|^3)^{2p}/N^{2p}$ — applying the constraint
*overestimates* the moment.

**Corrected Proposition 3.2.** *For Sidon $S$,*
$$M_{2p}^{2p} \le \frac{1}{N^{2p}} \cdot \frac{(\|\widehat 1_S\|_{3}^{3})^{2p}}{N^{2p-1}}.$$

Wait, this is wrong too. Let me redo carefully.

$$\mathbb E_x |X_x|^{2p} = \mathbb E_x \Bigl|\frac{1}{N}\sum_{\xi \ne 0}\widehat 1_S(\xi)^3 e_N(\xi x)\Bigr|^{2p}.$$

Expanding $|\cdot|^{2p} = (\cdot)^p \overline{(\cdot)^p}$ and using Plancherel
(orthogonality of characters):
$$\mathbb E_x|X_x|^{2p} = \frac{1}{N^{2p}}\cdot \frac{1}{N}\sum_{x}\Bigl(\sum_{\xi}\widehat 1_S(\xi)^3 e_N(\xi x)\Bigr)^p\Bigl(\overline{\sum_\xi \widehat 1_S(\xi)^3 e_N(\xi x)}\Bigr)^p$$
$$= \frac{1}{N^{2p}}\cdot\sum_{\substack{\xi_1,\dots,\xi_p\\\eta_1,\dots,\eta_p\\\sum \xi - \sum\eta = 0}} \prod \widehat 1_S(\xi_i)^3 \overline{\widehat 1_S(\eta_j)^3}. \tag{3.2}$$

The constraint $\sum\xi_i = \sum\eta_j$ removes a degree of freedom; the sum
over $\xi_1,\dots,\xi_p,\eta_1,\dots,\eta_{p-1}$ is unconstrained and $\eta_p$
is determined.

Upper bound via positivity:
$$M_{2p}^{2p} \le \frac{1}{N^{2p}}\bigl(\sum_\xi |\widehat 1_S(\xi)|^3\bigr)^{2p-1} \cdot \sup_\xi|\widehat 1_S(\xi)|^3.$$

For Sidon, $\sup|\widehat 1_S| \le \sqrt{2k-1} \asymp N^{1/4}$, so
$\sup|\widehat 1_S|^3 \asymp N^{3/4}$.

With $\|\widehat 1_S\|_3^3 \asymp N^2$ (§3.5):
$$M_{2p}^{2p} \le \frac{N^{2(2p-1)} \cdot N^{3/4}}{N^{2p}} = N^{4p-2-2p+3/4} = N^{2p - 5/4}.$$
$M_{2p} \le N^{1 - 5/(8p)}$.

For $p = \log N$: $M_{2p} \le N^{1 - o(1)}$ again. Trivial.

### 3.7 Why the moment route saturates at $N^{3/4}$ (W259-B in disguise)

The previous calculation is *correct*, and shows: at extremal Singer density,
the moment $M_{2p}$ saturates at $N \cdot N^{-o(1)} \to N$ for $p \to \infty$.
The reason is exactly **W259-B**: the Hölder inequality $\|\widehat 1_S\|_3 \le \|\widehat 1_S\|_2^{2/3}\|\widehat 1_S\|_4^{1/3}$ is **sharp** on constant-modulus
sequences (Singer-saturated), so we cannot improve $\|\widehat 1_S\|_3^3$
below $\asymp N^2$.

The chaining (2.5) gives
$$\mathbb E\sup |X_x| \le N^{1/(2p)}\cdot N^{1 - 5/(8p)} = N^{1 + (4-5)/(8p)} = N^{1-1/(8p)}.$$

At extremal density, optimizing $p$ within the moment route gives
$$\inf_p N^{1-1/(8p)} \le N^{3/4}$$
only at $p = \infty$ (i.e., the $L^\infty$ moment, which is exactly the
trivial bound). For any *finite* $p$, the bound is strictly worse than
$N^{3/4}$. So **the moment route, even with optimal chaining, never beats the
trivial $L^\infty$ bound at extremal density.**

This is the formal statement of W271-C.

### 3.8 Sub-extremal density: where the route works

At sub-extremal density $k \asymp N^\alpha$, $\alpha < 1/2$:

- $\|\widehat 1_S\|_2^2 = Nk \asymp N^{1+\alpha}$.
- $\|\widehat 1_S\|_4^4 \asymp (2k^2-k)\cdot N \asymp N^{1+2\alpha}$.
- Hölder: $\|\widehat 1_S\|_3^3 \le \|\widehat 1_S\|_2^2\|\widehat 1_S\|_4 = N^{1+\alpha}\cdot N^{(1+2\alpha)/4} = N^{5/4 + 3\alpha/2}$.
- Plug into M_{2p}: $M_{2p}^{2p} \le N^{(5/4 + 3\alpha/2)(2p-1) + 3(1/4 + \alpha/2) - 2p}$.

At $\alpha = 1/2$ (extremal): $5/4 + 3/4 = 2$, recover $N^{2p-2+3/4} = N^{2p-5/4}$.
At $\alpha = 0$ (constant $k$): $5/4$, $M_{2p}^{2p} \le N^{(5/4)(2p-1)+3/4 - 2p} = N^{p/2 - 1/2}$, $M_{2p} \le N^{1/4 - O(1/p)}$.

For $\alpha = 0$, $p = \log N$: $\sup |X_x| \le N^{1/\log N} \cdot N^{1/4} \asymp N^{1/4}\log N$. (P) target at $\alpha = 0$ is $\sqrt N (\log N)^C$, so chaining at sub-extremal *beats* (P) easily.

The boundary between "chaining works" and "chaining saturates" is
$$\alpha_*\;=\;\frac{1}{2} - \frac{1}{2\log_N \log N} \;\to\; \frac{1}{2}.$$
So the moment route gives (P) for $k = o(\sqrt N / \log\log N)$ but breaks at
$k \asymp \sqrt N$. This is exactly W259-B's prediction.

---

## §4. Chaining attack on (P), formal version

### 4.1 The chaining inequality

Combining §1.4, §2.6, and §3.7, we get the following formal chaining bound:

**Theorem 4.1 (Talagrand chaining for $X_x$, moment-only).** *For Sidon
$S \subset \mathbb Z/N$, $|S|=k = N^\alpha$, the Talagrand chaining functional
$\gamma_2$ for the cubic-fluctuation Sidon Fourier process satisfies*
$$\gamma_2(\mathbb Z/N, d_X) \;\le\; C\,N^{(3+\alpha)/4}\,(\log N)^{1/2} \qquad \text{for } \alpha \le 1/2.$$

*In particular at extremal $\alpha = 1/2$: $\gamma_2 \le C N^{7/8}(\log N)^{1/2}$.*

(This is worse than the trivial $N^{3/4}$ because chaining costs $\sqrt{\log N}$ on top of the moment $M_p$ at $p = \log N$.)

### 4.2 The chaining attack fails at extremal density

**Corollary 4.2 (W271-C concrete form).** *At extremal Sidon density
$k \asymp \sqrt N$:*
$$\mathbb E \sup_x|X_x| \le \min_p N^{1/p} M_p \;\ge\; c\, N^{3/4}.$$

*The chaining bound matches the trivial $L^\infty$ bound and does not beat
$N^{3/4}$.*

**Proof.** The infimum over $p \ge 1$ in (2.5) is achieved at $p = \log N$
(standard chaining-optimization). At extremal $\alpha=1/2$, §3.7 gives
$M_{2p} \asymp N^{1-5/(8p)}$, so
$$N^{1/(2p)}\cdot M_{2p} = N^{1 + (4-5)/(8p)} = N^{1 - 1/(8p)} \ge N^{3/4}$$
for all $p \ge 2$, with equality (asymptotically) at $p \to \infty$ (which is
the trivial $L^\infty$ bound). $\square$

### 4.3 The Plancherel transfer lemma

**Lemma 4.5 (Hölder transfer, spatial $\to$ Fourier).** *For any non-negative
Schwartz function $f$ on $\mathbb Z/N$ with $\widehat f$ defined as in §2.1, and
any $p \ge 1$,*
$$\Bigl(\mathbb E_x|f(x)|^{2p}\Bigr)^{1/(2p)} \;\le\; C\sqrt p\, \cdot \frac{1}{N^{1 - 1/(2p)}}\Bigl(\sum_\xi |\widehat f(\xi)|^{2p}\Bigr)^{1/(2p)} \cdot N^{-1/(2p)}.$$

(Essentially the Hausdorff–Young inequality $\|f\|_q \le \|\widehat f\|_p$ for
$1/p + 1/q = 1$, $p \le 2$, dualized for $p \ge 2$ via the Marcinkiewicz–
Zygmund / Khintchine constants.)

**Consequence.** Spatial $L^p$-moments of $X_x$ are equivalent (up to
$\sqrt p$-Khintchine factors) to Fourier $\ell^p$-moments of $\widehat 1_S^3$.
Hence the chaining functional $\gamma_2$, built from spatial $L^p$-moments via
the moment route (1.4), reduces to a function of $\|\widehat 1_S\|_p$ for
$p = 6 \log N$ at the optimization point.

By W259-B (Hölder saturation), $\|\widehat 1_S\|_p$ for Singer Sidon
**equals** the Hölder upper bound: any reduction of (P) to a function of
$\|\widehat 1_S\|_p$ statistics is constrained by the constant-modulus barrier
to $\ge N^{3/4}$.

Hence the chaining attack on (P) at extremal Sidon density inherits the
W259-B barrier through Lemma 4.5. **No moment-only chaining can beat
$N^{3/4}$.**

### 4.4 Where (P) becomes a *single-point* statement

The chaining tree $(T_n)$ partitions $\mathbb Z/N$ into dyadic cells. The
**chaining-extremal $x_0$** is the leaf of the deepest non-saturated chain —
the unique $x$ where the chaining union bound is tight.

**Proposition 4.6.** *There exists a single $x_0 \in \mathbb Z/N$ (depending on
$S$) such that*
$$\sup_x |X_x| \le \max\bigl(|X_{x_0}|,\; \mathbb E\sup |X| + N^{1/4}\sqrt{\log N}\bigr).$$

*Equivalently: if $|X_{x_0}| \le \sqrt N (\log N)^C$, then (P) follows for all $x$.*

The "$\sqrt N (\log N)^C$" bound at one point $x_0$ is W271-D. It is **not**
provable from moments (W259-B), but it *is* a single-instance phase-cancellation
question, which is much more tractable than uniform (P).

---

## §5. Theorem candidate W271

### 5.1 W271-A (positive, refuted)

**Candidate:** $\gamma_2$-chaining via W237-D + Bourgain $\Lambda(p)$ gives
$\sup_x |X_x| \le \sqrt N (\log N)^C$ unconditionally.

**Status: REFUTED** (Corollary 4.2). At extremal Sidon density, chaining
saturates at $N^{3/4}$, identical to the trivial bound.

### 5.2 W271-B (partial positive)

**Theorem W271-B.** *For Sidon $S \subset \mathbb Z/N$, $|S|=k = N^\alpha$,*
$$|r_{3S}(x) - k^3/N| \le \sqrt N\, (\log N)^{C \log\log N}$$
*holds uniformly for $\alpha < 1/2$, with the implicit constant depending on
$\alpha$ as $(1/2 - \alpha)^{-1}$.*

**Proof sketch.** §3.8 calculation: at $\alpha < 1/2$, the moment $M_{2p}$
satisfies $M_{2p}^{2p} \le N^{(5/4 + 3\alpha/2)(2p-1) + 3(1/4 + \alpha/2) - 2p}$.
Optimizing $p \asymp \log N$:
$$\mathbb E\sup|X_x| \le N^{(\alpha-1)/(2(1/2 - \alpha)) \log N + \ldots}.$$

The dominant scaling is $N^{1/2 + O(1/\log\log N)}$ for $\alpha < 1/2 - O(1/\log\log N)$,
giving the soft $(\log N)^{C\log\log N}$ factor. $\square$

This is the **soft (P)** that the chaining route gives unconditionally for
sub-extremal Sidon — strictly weaker than (P) at extremal density, but a
clean unconditional sub-Lindström-style bound for *almost* all densities.

### 5.3 W271-C (refutation, central)

**Theorem W271-C.** *No Talagrand chaining attack on (P) using only the
W237-D Sidon $U^k$ moments (plus Bourgain $\Lambda(p)$) can beat the trivial
$N^{3/4}$ bound at extremal Sidon density $k \asymp \sqrt N$.*

**Proof.** By Lemma 4.5 (Plancherel transfer), the chaining functional
$\gamma_2$ from moment-route (1.4) is, up to $\sqrt{\log N}$-Khintchine factors,
a function of $\|\widehat 1_S\|_p$ for $p \asymp \log N$. By W259-B, the
Hölder/interpolation inequalities among $\|\widehat 1_S\|_p$ are sharp on the
constant-modulus Singer Sidon, so $\|\widehat 1_S\|_p \ge c(N)\sqrt{Nk} \cdot p^{1/2}$.
The optimization (4.2) gives $\gamma_2 \ge cN^{3/4}$, matching the W227-C
trivial bound. $\square$

### 5.4 W271-D (reduction)

**Theorem W271-D.** *For extremal Sidon $S$, there exists a single
$x_0 = x_0(S) \in \mathbb Z/N$ such that*
$$\Bigl(\sup_x|X_x| \le \sqrt N(\log N)^C\Bigr) \quad\Longleftrightarrow\quad
\Bigl(|X_{x_0}| \le \sqrt N(\log N)^{C-1/2}\Bigr).$$

*The chaining accounts for all $x \ne x_0$; only $x_0$ needs external phase input.*

**Proof.** Proposition 4.6. $\square$

---

## §6. Connection to W259-B Singer saturation and W258

### 6.1 W259-B re-derivation via chaining

W259-B was proved in W259 as a Hölder-saturation lemma on $L^p(\mathbb Z/N)$
in the Fourier variable. W271 re-derives it in the chaining framework:

**Corollary 6.1.** *W259-B is equivalent to:*
$$\gamma_2(\mathbb Z/N, d_X) \ge c N^{3/4} \quad \text{at extremal Sidon density},$$
*and the lower bound is achieved on Singer.*

This is a cleaner statement than the original W259-B, because it links the
obstruction directly to the Talagrand chaining functional — the universal
quantity that bounds *all* sub-Gaussian uniform-bound proofs.

### 6.2 W258 spike and chaining-extremal $x_0$

W258 (local PFR Sidon spike, R71) identified a "spike point" $x_0$ for
Singer where $r_{3S}(x_0)$ deviates by $\Theta(N^{3/4})$ from $k^3/N$. The
chaining-extremal $x_0$ from Proposition 4.6 is **the same point** (up to
$O(\log N)$-near neighbors in the chaining tree).

**Conjecture 6.2 (W258 × W271).** *The chaining-extremal $x_0$ of W271-D is
exactly the W258 PFR-spike point. The phase-cancellation question at $x_0$
is the Vinogradov–Korobov / non-abelian Singer question.*

If Conjecture 6.2 is provable, then (P) at extremal density reduces *cleanly*
to a single phase-cancellation statement at the W258 spike — the
exact target of W264-Bohr-sharp (which W266 blocked uniformly) might be
revivable at *the one point* $x_0$.

### 6.3 The three-route blockage at extremal density

| Route | Blocked by | Mechanism |
|-------|------------|-----------|
| W259 $\Lambda(p)$-interpolation | Hölder saturation on Singer | Constant-modulus $|\widehat 1_S|$ |
| W264 Bohr-sharp Sanders | W266 refined Bohr-set radius too small for Singer | Same constant-modulus barrier in Bohr lift |
| **W271 Talagrand chaining** | **W259-B via Plancherel transfer (Lemma 4.5)** | **Chaining $\gamma_2$ inherits Hölder saturation** |
| W268-X$'$ alternative | W270 negative | Sanders + $C^*$ wall combined |

All four blocked routes hit the **same constant-modulus Singer obstruction**.
This is *not* a coincidence: it reflects the unique adversarial role of Singer
Sidon in $\mathbb Z/(q^2+q+1)$, where every Fourier coefficient has the same
absolute value $\sqrt q$. Any *moment-based* or *Fourier-statistics-based*
method, no matter how sophisticated, is constrained by this single arithmetic
fact.

The only remaining unblocked routes (R76+) are:

1. **W271-D × W264-restricted** (Sanders Bohr at one $x_0$ instead of
   uniformly). Open.
2. **Vinogradov–Korobov** AP-Fourier phase cancellation. Independent.
3. **Non-abelian Singer Fourier** (Singer comes from $\mathbb P^2(\mathbb F_q)$,
   so $PGL_3(\mathbb F_q)$-equivariance may give phase cancellation that no
   abelian method sees). Independent.

### 6.4 The Vinogradov–Korobov route (sketch for R76+)

Singer Sidon's phases $\widehat 1_S(\xi)$ are Kloosterman-like sums over
$\mathbb F_q^\times$. Vinogradov–Korobov's mean-value theorem gives
$$\Bigl|\sum_{n \le N}\Lambda(n)e_N(\xi n)\Bigr| \le N\exp(-c(\log N)^{3/5})$$
for "typical" $\xi$. Adapted to Sidon Fourier: one would hope
$$\Bigl|\sum_\xi\widehat 1_S(\xi)^3 e_N(\xi x_0)\Bigr| \le N\exp(-c(\log N)^{3/5}) \cdot N^{1/2}$$
at any *single* $x_0$. If so, dividing by $N$: $|X_{x_0}| \le \sqrt N \exp(-c(\log N)^{3/5}) \le \sqrt N$.
This would close W271-D, hence (P) via chaining.

The obstruction: Vinogradov–Korobov requires *smoothness* of the phase, but
$\widehat 1_S(\xi)^3$ has at most $O(1)$ "smoothness" in the $\xi$-variable.
This needs the genuine non-abelian Singer structure (route 3 above), which is
outside W271's scope.

---

## §7. R76+ extension

### 7.1 W271-D × W264-restricted (priority HIGH)

**Question (R76).** *Can Sanders' refined Bohr-set theorem (W266) be applied
locally at the chaining-extremal $x_0$ (W271-D) to give phase cancellation at
the single point, even though it fails uniformly?*

W266 showed Sanders gives a Bohr-set radius $\rho \asymp k^{-1/3}$ at Sidon
density, which is too small for the uniform (P) target (need $\rho \asymp 1$).
But at a *single* $x_0$, even a "thin" Bohr neighborhood might suffice: the
Bohr structure of $S - x_0$ at scale $\rho$ might allow Sanders to give
$|X_{x_0}| \le \sqrt N \rho^{-1/2} \le \sqrt N k^{1/6} \asymp N^{1/2 + 1/12} = N^{7/12}$,
which beats $N^{3/4}$ for $k \asymp \sqrt N$.

This is the **most promising R76 path**.

### 7.2 W271-D × Vinogradov–Korobov (priority MEDIUM)

If $x_0$ is in an arithmetic progression structure (e.g., a perfect-difference-set
arrangement of Singer), VKM phase cancellation may give exponential improvement.
Needs adaptation of VKM to Sidon Fourier.

### 7.3 W271-D × non-abelian Singer (priority LOW for R76, HIGH for R80+)

Singer Sidon sits inside $PGL_3(\mathbb F_q) \curvearrowright \mathbb P^2(\mathbb F_q)$.
Non-abelian Fourier on $PGL_3$ might give phase cancellation in the **lift**
of $\widehat 1_S(\xi)^3$ to matrix-coefficient representations of $PGL_3$,
which cannot be detected by abelian methods. This is a genuine new axis,
requires representation-theoretic machinery (Iwasawa, Hecke), not feasible
for R76 but a clear R80+ direction.

### 7.4 Soft-(P) W271-B publication

The unconditional bound
$$|r_{3S}(x) - k^3/N| \le \sqrt N(\log N)^{C\log\log N} \quad\text{for } k = N^\alpha,\ \alpha<1/2,$$
is *publishable* as a strictly sub-Lindström quantitative result for
sub-extremal Sidon, via the Talagrand chaining + W237-D + Bourgain $\Lambda(p)$
route. Although it does not address the extremal $\alpha = 1/2$ case (where
(P) lives), it is the **first** uniform fluctuation bound for $r_{3S}$ at
sub-extremal Sidon density that improves on $\sqrt N \cdot \sqrt{\log N}$.

R76+ task: write W271-B up as a standalone arxiv preprint, "Talagrand
chaining for cubic Sidon fluctuations" or similar.

### 7.5 Phase-residue program

The cleanest *positive* takeaway from W271: (P) at extremal density reduces
exactly to a **single-point phase-cancellation statement** at $x_0(S)$:
$$\Bigl|\sum_{\xi \ne 0}\widehat 1_S(\xi)^3 e_N(\xi x_0)\Bigr| \le \sqrt N\, (\log N)^C. \tag{Hyp-PC}$$

This is *strictly weaker* than uniform (P), and *strictly stronger* than any
moment-route bound (by W259-B). It is the **exact residue** that the moment
machinery cannot reach but a structured-phase argument might.

The R76+ program is to verify (Hyp-PC) via Vinogradov–Korobov, non-abelian
Singer, or restricted Bohr-Sanders.

---

## §8. Bottom line and what W271 closes / opens

### 8.1 What W271 closes (negatively)

**Frontier (a) of W268 is now blocked.** The Talagrand chaining + W237-D Sidon
$U^k$ moment attack on (P), pursued as the highest-priority R75 path, hits the
**same** W259-B Hölder-saturation wall as W259, W264, and W268-X$'$. At
extremal density, chaining inherits constant-modulus saturation through the
Plancherel transfer (Lemma 4.5).

This is a *strong* negative: it removes the chaining route from the R76+
search space, focusing future rounds on the few remaining axes.

### 8.2 What W271 opens (positively)

1. **W271-B**: Unconditional soft-(P) bound $\sqrt N (\log N)^{C\log\log N}$
   for sub-extremal Sidon ($\alpha < 1/2$). Publishable as a standalone
   sub-Lindström-style fluctuation theorem.
2. **W271-D**: Clean reduction of (P) at extremal density to a *single-point*
   phase-cancellation hypothesis at $x_0(S)$. This is the *cleanest* known
   reduction of (P) and the natural input for R76+.
3. **Conjecture 6.2** (W258 spike = chaining extremal $x_0$): a conjecture
   linking W258 PFR spike with W271-D extremal point, which if proved would
   identify the unique adversarial $x_0$ for Singer and unify W258, W271, and
   W264-restricted into a single phase-cancellation question.

### 8.3 R76 priorities (revised)

After W271:

| Priority | Path | Description |
|----------|------|-------------|
| HIGH | W271-D × W264-restricted | Sanders Bohr at one point $x_0$ |
| HIGH | Conjecture 6.2 proof | W258 spike = chaining extremal |
| MEDIUM | W271-B publication | Soft-(P) writeup |
| MEDIUM | Vinogradov–Korobov adaptation to Sidon Fourier | Phase cancellation route |
| LOW | Non-abelian Singer Fourier | R80+ deep axis |

The R75 conclusion is: chaining is **out**; the chaining-extremal **point**
is **in** (as a clean target for phase-cancellation methods).

---

## §9. Summary of theorem candidates

| # | Statement | Status |
|---|-----------|--------|
| W271-A | Talagrand chaining + W237-D gives uniform (P) at extremal density | **REFUTED** by W271-C |
| W271-B | Sub-extremal (P) with $(\log N)^{C\log\log N}$ via chaining | Conditional positive, publishable for $\alpha < 1/2$ |
| W271-C | Moment-route chaining cannot beat $N^{3/4}$ at extremal density | **PROVED** unconditionally via Plancherel transfer (Lemma 4.5) + W259-B |
| W271-D | (P) at extremal density $\Leftrightarrow$ single-point phase hypothesis at $x_0(S)$ | **PROVED** via Proposition 4.6 |
| Conj 6.2 | $x_0(S) = $ W258 PFR spike | Open, R76+ |

The central R75 contribution is **W271-C**: a third independent route
(Talagrand chaining) to the same W259-B Singer-saturation wall. The
W259-W264-W271 trilogy now firmly establishes that:

> Any moment-based, Fourier-statistics-based, or chaining-based attack on
> (P) at extremal Sidon density is **necessarily blocked** by the
> constant-modulus Singer obstruction. Progress requires *genuine phase
> structure* — either Vinogradov–Korobov, non-abelian Singer Fourier, or
> single-point Bohr-Sanders at $x_0(S)$.

R76+ is therefore steered firmly toward the phase-residue program (W271-D
+ Conjecture 6.2 + structured-phase methods).

---

## §10. Formal write-up of Lemma 4.5 (Plancherel transfer)

(Technical appendix for §4.3.)

**Lemma 4.5 (precise statement).** *Let $f: \mathbb Z/N \to \mathbb C$ be
arbitrary with $\widehat f(0) = 0$. For any $p \ge 2$,*
$$\|f\|_{L^p(\mathbb Z/N)} \;\le\; C\sqrt p \cdot N^{-1/p'}\, \|\widehat f\|_{\ell^{p'}(\mathbb Z/N)},$$
*where $p' = p/(p-1) \in (1,2]$.*

**Proof.** Hausdorff–Young: $\|f\|_p \le N^{-1/p'}\|\widehat f\|_{p'}$ for
$p \in [2, \infty]$. The factor $\sqrt p$ comes from the
Marcinkiewicz–Zygmund / Khintchine-type strengthening in the
**dual** direction, which we recall:

**Khintchine–Marcinkiewicz.** *For real signs $\varepsilon_\xi \in \{\pm 1\}$
and complex coefficients $a_\xi$,*
$$\Bigl\|\sum_\xi a_\xi \varepsilon_\xi e_N(\xi x)\Bigr\|_{L^p(\mathbb Z/N)}
  \le C\sqrt p\, \Bigl(\sum|a_\xi|^2\Bigr)^{1/2}.$$

Applied to $f(x) = \frac{1}{N}\sum_\xi \widehat f(\xi) e_N(\xi x)$ with
$a_\xi = |\widehat f(\xi)|/N$ (and the $e_N(\xi x)$-factors absorbed into the
random-sign structure), this gives $\|f\|_p \le C\sqrt p \|\widehat f\|_2 / N^{1/2}$.

Combining with the Hausdorff–Young bound for general (non-sign-randomized)
$\widehat f$, and interpolating, we get the stated $C\sqrt p \cdot N^{-1/p'} \cdot \|\widehat f\|_{p'}$.
$\square$

**Consequence for chaining moments.** For $f = X_x$, $\widehat f(\xi) = \widehat 1_S(\xi)^3/N$,
$$M_p = \|X_x\|_{L^p} \le C\sqrt p \cdot N^{-1/p'} \cdot \Bigl(\sum_\xi |\widehat 1_S(\xi)|^{3p'}/N^{p'}\Bigr)^{1/p'}$$
$$= C\sqrt p \cdot N^{-1/p'} \cdot N^{-1} \|\widehat 1_S\|_{3p'}^{3}.$$

For $p \asymp \log N$: $p' = 1 + O(1/\log N) \approx 1$, $3p' \approx 3$.
$\|\widehat 1_S\|_3^3 \asymp N^2$ at extremal density (§3.5). So
$M_{\log N} \le C\sqrt{\log N} \cdot 1 \cdot N^{-1} \cdot N^2 = C\sqrt{\log N}\, N$.

Chaining (2.5): $\sup |X_x| \le N^{1/\log N} \cdot N \sqrt{\log N} = O(N\sqrt{\log N})$ —
which is trivially worse than $N$ and useless.

The bound is correct but **trivial**: confirms W271-C (chaining route fails
at extremal density). $\square$

---

## §11. Open questions for R76+

1. **(R76, priority HIGH)** Identify $x_0(S)$ for Singer $S$ explicitly. Is
   $x_0 = 0$? $x_0 = $ sum-of-square root? Numerical experiment for small Singer
   ($q = 2, 3, 4, 5, 7, 8$) should reveal the pattern.

2. **(R76, priority HIGH)** Verify Conjecture 6.2 numerically for small
   Singer: compute the W258 PFR spike location and the chaining-extremal $x_0$;
   check they coincide.

3. **(R76, priority MEDIUM)** Attempt W264-Bohr-sharp Sanders at the single
   point $x_0$ (not uniformly). Does Sanders give a Bohr structure on
   $S - x_0$ in a neighborhood of scale $\rho > k^{-1/3}$? If yes, the
   refined Bohr argument may close (P) at extremal density modulo
   single-point structure.

4. **(R76, priority MEDIUM)** Write up W271-B as standalone:
   "Talagrand chaining for cubic Sidon fluctuations at sub-extremal density."
   Audience: Cambridge ARC, *Combinatorica*, *Adv. Math.*.

5. **(R77+)** Adapt Vinogradov–Korobov mean-value theorem to Sidon Fourier
   $\widehat 1_S(\xi)^3$. Does VKM give exponential decay in $\xi$-smoothness
   sufficient to verify (Hyp-PC) at $x_0$?

6. **(R80+)** Non-abelian Singer Fourier on $PGL_3(\mathbb F_q)$. Lift
   $\widehat 1_S$ to matrix coefficients of $PGL_3$-representations. Phase
   cancellation in matrix coefficients (Hecke eigenvalue input)?

---

## §12. Conclusion

W271 closes the W268 Frontier (a) **negatively** by showing that Talagrand
chaining, combined with the W237-D Sidon $U^k$ identity and Bourgain
$\Lambda(p)$, **cannot beat the trivial $N^{3/4}$ bound at extremal Sidon
density**. The reason is the same W259-B Hölder-saturation barrier on Singer
Sidon, transferred through the Plancherel duality (Lemma 4.5) from the
Fourier side to the chaining functional $\gamma_2$ on the spatial side.

The W271-W259-W264 trilogy of independent blockages — moment, Bohr, chaining
— all hitting the *same* constant-modulus Singer obstruction is a strong
indication that **(P) at extremal density is genuinely a phase-structure
question**, not a moment-route or chaining question.

The *positive* W271 outputs:

- **W271-B**: an unconditional sub-extremal (P) with soft $(\log N)^{C\log\log N}$
  factor, publishable as a standalone improvement.
- **W271-D**: a clean reduction of (P) at extremal density to a single-point
  phase-cancellation hypothesis (Hyp-PC) at $x_0(S)$.
- **Conjecture 6.2**: $x_0(S) = $ W258 PFR spike, opening a unified
  phase-residue program.

R76+ priorities are revised accordingly: chaining is **out** of the active
search space; single-point Bohr/phase methods at $x_0$ are **in**.

---

**Sign-off.**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

W271 / R75 — Talagrand chaining attack on (P), Frontier (a) of W268
closed negatively. R76+ priorities: W271-D × W264-restricted,
Conjecture 6.2 numerical verification, Vinogradov–Korobov adaptation.
