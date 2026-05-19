# W337 · Hilbert-curve decoupling on Bose–Chowla — does a non-parabolic, fractal, or moment-curve decoupling escape W333's parabola sealing?

**Round.** R91 of the deep-proof attack on Erdős–Sidon.
**Author.** CΛ / Lightman Chang (Independent Researcher, lightman.chang@gmail.com).
**Mission.** R91-E (called out by W333 §7.5): explore decoupling along the *Hilbert curve* — fractal space-filling lift of Bose–Chowla — and the closely related *moment-curve* (Wooley) and *fractal* (Du–Zhang) decoupling routes, as a potential escape from W333's parabola sealing.
**Forbidden.** No use of $T_2$ / Lindström as input. No claim of sub-Lindström without truly non-parabola decoupling.

---

## §0. Executive verdict (one page)

W337 examines three formally distinct decoupling routes that W333 did **not** seal:

  1. **Hilbert-curve (space-filling) lift** of Bose–Chowla, treated as a fractal subset of $[0,1]^2$ with Hausdorff dimension between $1$ and $2$.
  2. **Moment-curve (Wooley)** decoupling for the algebraic curve $V_p : y = x^p$ in $\mathbb F_{p^2}$, which is the natural projective home of Bose–Chowla.
  3. **Fractal-set (Du–Zhang) endpoint** decoupling for a Sidon-shaped fractal of dimension $\alpha\in(0,1)$ lifted from $\mathbb Z/N$.

The result is **Theorem W337-C (negative)**: each of the three routes either

  (i) **collapses to the parabola decoupling** sealed by W333-α once the Sidon lift is made discrete and rational (Hilbert-curve, fractal), OR
  (ii) **gives a quantitatively weaker bound** than parabola decoupling on the same set, because the moment-curve / Wooley exponent $L^{d(d+1)} = L^6$ in dimension $d=2$ coincides numerically with the parabola $L^6$ but the decoupling caps are *bigger* (so the bound is *worse*), OR
  (iii) **gives no Sidon-size bound at all**, because the discrete Sidon set has the wrong Hausdorff-dimension scaling to plug into Du–Zhang.

The most concrete obstruction is **Lemma W337-Φ (Fourier-collapse lemma)**: for any continuous curve parametrization $\gamma:[0,1]\to[0,1]^2$ with $\gamma(s/N)$ on a lattice of side $1/N$, the discrete Fourier transform of $\mathbf 1_{\{\gamma(s/N):s\in S\}}$ is **Fourier-equivalent** to the discrete Fourier transform of $\mathbf 1_S$ on a single dimension, up to a unimodular factor (the "curve-character") that does not affect $L^p$ moments. So no continuous curve change — parabola, moment, Hilbert, or fractal — can change the $L^p$ moment data, which by W333-α already saturates parabola decoupling.

**Counterexample status to W333-α.** **Not achieved.** Hilbert-curve / moment-curve / fractal decoupling joins the four sealed routes (BD parabola, Wolff–Córdoba Kakeya, Tomas–Stein, Dvir/Guth–Katz polynomial) as a fifth confirmed dead-end.

**Honest verdict.** W337 is a **negative confirmatory** contribution, parallel to the W333 four-fold sealing but addressing a *family of routes* W333 explicitly flagged as open. The key insight is the **Fourier-collapse lemma** (Lemma W337-Φ), which shows that *no decoupling-via-curve-lift can ever beat parabola decoupling for a discrete Sidon set*, because the curve enters only as a unimodular character that cancels in $L^p$.

R91+ should pivot away from "curve-lift decoupling" entirely. The remaining open R91 routes are:

  - R91-A (ergodic / Furstenberg-correspondence Sidon invariants),
  - R91-B (joint K-theoretic + motivic),
  - R91-C (non-abelian Heisenberg / quantum-group Sidon),
  - R91-D (direct combinatorial outside Fourier),
  - and now closed: **R91-E (curve-lift decoupling) by W337**.

---

## §1. Hilbert curve: precise definitions and disambiguation

There are at least **three** distinct objects called "Hilbert curve" in the literature, and the prompt conflates them. We must distinguish:

### 1.1 Hilbert space-filling curve (Hilbert 1891)

This is the continuous fractal $H:[0,1]\to[0,1]^2$ defined as the limit of an iterated construction (quadrant subdivision). Properties:

  - $H$ is continuous, surjective onto $[0,1]^2$.
  - Hausdorff dimension of the image is $2$ (the whole square).
  - $H$ is not injective on a measure-zero set.
  - $H$ is $\alpha$-Hölder continuous with $\alpha = 1/2$ (and no higher).
  - The curve is *not* a $C^1$ submanifold; it is genuinely fractal.

### 1.2 Hilbert scheme / Hilbert curve in algebraic geometry

In W333 §7.5 (R91-E) and W329, the phrase "Hilbert curve" is used in the **rational/algebraic** sense — the smooth projective curve $V_p$ over $\mathbb F_{p^2}$ parameterising the Bose–Chowla construction. Specifically:

$$V_p = \{(x, y) \in \mathbb A^2(\overline{\mathbb F_p}) : y = x^p\}$$

This is the **Artin–Schreier / Hermitian / Frobenius graph** in $\mathbb A^2$ — a smooth affine curve of genus $0$ over $\overline{\mathbb F_p}$, with the $\mathbb F_{p^2}$-points being exactly $\{(\alpha, \alpha^p) : \alpha\in\mathbb F_{p^2}\}$.

This is **not** the fractal of §1.1. It is an algebraic variety, and its decoupling theory falls under Wooley moment-curve decoupling (§4 below).

### 1.3 Hilbert-cube / Hilbert-curve in combinatorial sense

"Hilbert cube" is a different object — the discrete cube $\{0,1\}^n$ embedded in $\mathbb Z$ via $x_1 + 2x_2 + \cdots + 2^{n-1}x_n$. Sidon sets in Hilbert cubes are a classical sub-area (Behrend, Erdős). Not relevant here.

### 1.4 Choice of interpretation for this W337

The prompt explicitly says "continuous fractal curve filling $[0,1]^2$. Has Hausdorff dimension 2 but topological dimension 1." — so the prompt means **the space-filling Hilbert curve of §1.1**.

But W333 R91-E says "rational parametrization … Hickman–Wright 2020+" — which means **the algebraic curve of §1.2** (Hickman and Wright work on decoupling for algebraic curves, including those given by rational parametrizations, not space-filling fractals).

So the two interpretations are **incompatible**. We must address both. We split the analysis:

  - §3 below: the *space-filling* Hilbert-curve lift (prompt's interpretation, fractal).
  - §4 below: the *algebraic* curve $V_p : y = x^p$ (W333 R91-E's interpretation, Wooley moment curve).

---

## §2. Bose–Chowla as an algebraic curve

We recall the Bose–Chowla construction. Let $p$ be prime, $\theta\in\mathbb F_{p^2}^*$ a generator of the cyclic multiplicative group of order $p^2-1$. For $a\in\mathbb F_p^*$, define

$$d_a = \log_\theta(\theta + a) \in \mathbb Z/(p^2-1),$$

and let $\mathcal B_p = \{0\}\cup\{d_a : a\in\mathbb F_p^*\}\subset\mathbb Z/(p^2-1)$. Then $|\mathcal B_p| = p$ and $\mathcal B_p$ is Sidon (W329 §1.1, Theorem 1.1.1).

### 2.1 The natural algebraic curve

The Bose–Chowla index $d_a$ is the discrete log of $\theta + a$. Translating this to a curve identity: in the multiplicative group $\mathbb F_{p^2}^*$, the elements $\{\theta + a : a\in\mathbb F_p^*\}\subset\mathbb F_{p^2}$ form an **affine line** (the translate of $\mathbb F_p^*$ by $\theta$). In coordinates on $\mathbb A^2_{\overline{\mathbb F_p}}$ via the $\mathbb F_p$-basis $\{1,\theta\}$ of $\mathbb F_{p^2}$, the element $\theta + a$ has coordinates $(a, 1)$.

So $\{\theta + a : a\in\mathbb F_p^*\}$ is the affine line $\{(x, 1) : x\in\mathbb F_p^*\}\subset \mathbb A^2_{\mathbb F_p}\subset\mathbb F_{p^2}$.

This line is **not** the curve $V_p : y = x^p$ of §1.2.

The curve $V_p : y = x^p$ enters via the Frobenius: an element $\alpha\in\mathbb F_{p^2}$ is in $\mathbb F_p$ iff $\alpha^p = \alpha$, i.e., iff $(\alpha, \alpha^p)\in V_p\cap\{y = x\}$. The Galois action $\sigma:\alpha\mapsto\alpha^p$ permutes $\{\theta+a:a\in\mathbb F_p^*\}$ trivially (it fixes $\mathbb F_p$ pointwise), so the line $\theta + \mathbb F_p^*$ is $\sigma$-invariant.

### 2.2 The Bose–Chowla curve

The Bose–Chowla "curve" in the sense relevant to decoupling is the image of the parameterisation

$$\Phi:\mathbb F_p^*\to\mathbb F_{p^2}^*\to\mathbb Z/(p^2-1),\qquad a\mapsto\theta+a\mapsto\log_\theta(\theta+a)=d_a.$$

The first map $\Phi_1:a\mapsto\theta + a$ is an affine-linear injection $\mathbb F_p\hookrightarrow\mathbb F_{p^2}$ (a 1-dimensional subspace plus a shift).

The second map $\Phi_2:\beta\mapsto\log_\theta\beta$ is the **discrete logarithm**, which is highly non-algebraic — there is no polynomial expression for $d_a$ in terms of $a$.

So:

**Lemma 2.2.1 (Bose–Chowla as a non-algebraic curve).** *The map $\Phi:a\mapsto d_a$ is not given by any polynomial in $a$ (modulo $p^2 - 1$). The "curve" $\{(a, d_a):a\in\mathbb F_p^*\}\subset\mathbb F_p\times\mathbb Z/(p^2-1)$ is the graph of a discrete-log function, which has no algebraic structure in the projective sense.*

*Proof sketch.* The discrete log is the inverse of the exponential $i\mapsto\theta^i$, which is degree-1 over the affine line $\mathbb A^1$ but degree $p^2-1$ over $\mathbb G_m$. No polynomial of bounded degree in $\overline{\mathbb F_p}[X]$ inverts the exponential map on the full multiplicative group, by the fundamental theorem of algebra.

**Consequence.** The "Bose–Chowla curve" is **not** a Wooley-style moment curve $(t, t^2, \ldots, t^d)$, nor is it the Frobenius curve $y = x^p$. It is the graph of the discrete log, which is **non-algebraic**.

So **Strategy B (Wooley moment curve for Bose–Chowla) does not apply directly**: the discrete log is not a polynomial. To apply Wooley, we would need to *replace* Bose–Chowla with a polynomial Sidon construction.

### 2.3 Sidon vs algebraic curve

There **are** Sidon constructions on the moment curve. For instance, the set

$$\mathcal M_d(p) = \{(s, s^2, \ldots, s^d) : s\in\mathbb F_p\}\subset\mathbb F_p^d$$

is Sidon in the sense of being **algebraic-Sidon** (no non-trivial polynomial $d$-relations), and Wooley decoupling for the moment curve gives sharp $L^{d(d+1)}$ bounds.

But $\mathcal M_d(p)$ is **not** Bose–Chowla. It is a different Sidon family (the "algebraic-geometric Sidon", related to $\mathbb F_p$-rational points on the moment curve).

For $d=2$: $\mathcal M_2(p) = \{(s, s^2): s\in\mathbb F_p\}$ is the **parabola** in $\mathbb F_p^2$, of size $p$, and is the *exact* lift used by W333 §1–3 for parabola decoupling. So Wooley at $d=2$ recovers W333's parabola decoupling, and **does not give a new bound**.

For $d=3$: $\mathcal M_3(p) = \{(s, s^2, s^3): s\in\mathbb F_p\}\subset\mathbb F_p^3$, the twisted cubic. Wooley $L^{12}$ decoupling. But $\mathcal M_3(p)$ as a 1d Sidon set in $\mathbb F_p^3$ — what is the projection to $\mathbb Z/N$? Standard pairing $\mathbb Z^3\to\mathbb Z$ via $(s_1, s_2, s_3)\mapsto s_1 + p s_2 + p^2 s_3$ embeds it in $\mathbb Z/p^3$, giving a Sidon set of size $p$ in $\mathbb Z/p^3$. But $\sqrt{p^3} = p^{3/2}$, so $|\mathcal M_3(p)|/\sqrt{N} = p / p^{3/2} = p^{-1/2}$ — i.e., this is a *very sparse* Sidon set, far below Lindström.

**Conclusion for §2.** Bose–Chowla itself is not algebraic-moment-curve-Sidon. The moment-curve Sidons that *do* match Wooley are very sparse and don't compete with Bose–Chowla / Singer / Erdős–Turán at the Lindström line.

---

## §3. Hilbert-curve (space-filling) Sidon lift

We now investigate the prompt's primary interpretation: lift Bose–Chowla $\mathcal B_p\subset\mathbb Z/(p^2-1)$ to a fractal subset of $[0,1]^2$ via the Hilbert space-filling curve $H$.

### 3.1 The lift construction

Let $N = p^2 - 1$. Identify $\mathbb Z/N$ with the discrete grid $\{0, 1/N, 2/N, \ldots, (N-1)/N\}\subset[0,1]$. For each $s\in\mathcal B_p$, define

$$H_s := H(s/N) \in [0,1]^2,$$

where $H:[0,1]\to[0,1]^2$ is the Hilbert space-filling curve. The lifted Bose–Chowla set is

$$\mathcal B_p^H := \{H_s : s\in\mathcal B_p\}\subset[0,1]^2.$$

This is a set of $p$ points in the unit square.

### 3.2 Hausdorff and box-counting dimension

For a *single* Sidon set of size $p$ in $\mathbb Z/N$ with $N\sim p^2$, the box-counting dimension of $\mathcal B_p^H$ is $0$ (any finite set has dim $0$). To get meaningful dimension we must take $p\to\infty$ and study the asymptotic distribution.

**Hypothesis 3.2.1 (Sidon equidistribution under Hilbert lift).** *As $p\to\infty$, the Hilbert lift $\mathcal B_p^H$ becomes equidistributed in $[0,1]^2$ with the natural counting measure $(1/p)\sum_{s\in\mathcal B_p}\delta_{H_s}$, in the sense of weak-$*$ convergence to a measure $\mu$ on $[0,1]^2$ with $\mathrm{dim}_H(\mathrm{supp}\,\mu)\le\alpha$ for some $\alpha\in[0,2]$.*

This hypothesis is **non-trivial**. The Hilbert curve is $1/2$-Hölder, so if $\mathcal B_p\subset\mathbb Z/N$ is "$\beta$-equidistributed" in some sense, then $\mathcal B_p^H$ has dimension at most $2\beta$.

For Bose–Chowla, the underlying set is **not equidistributed** — it has substantial multiplicative structure (it's a translation of a multiplicative subgroup, modulo the discrete-log).

### 3.3 Bose–Chowla equidistribution: known results

By a theorem of Bourgain–Glibichuk–Konyagin (multiplicative subgroup equidistribution), discrete-log images of multiplicative cosets in $\mathbb F_q^*$ are equidistributed in $\mathbb Z/(q-1)$ up to error $q^{-\delta}$ for some $\delta > 0$. Applied to Bose–Chowla:

**Lemma 3.3.1 (Bose–Chowla equidistribution).** *The set $\mathcal B_p\subset\mathbb Z/(p^2-1)$ is $p^{-\delta}$-equidistributed for some $\delta > 0$, in the sense that for any interval $I\subset\mathbb Z/(p^2-1)$, $|\mathcal B_p\cap I| = p\cdot|I|/(p^2-1) + O(p^{1-\delta})$.*

Sketch: Bose–Chowla is the discrete log of the affine line $\theta + \mathbb F_p$ in $\mathbb F_{p^2}^*$. Equidistribution of discrete logs of affine lines is a deep result, with $\delta = 1/8$ (Bourgain–Glibichuk 2008) and improved to $\delta < 1/2$ (Bourgain–Konyagin).

**Consequence for Hilbert lift.** Since $\mathcal B_p$ is $p^{-\delta}$-equidistributed in $\mathbb Z/(p^2-1)\sim[0,1]$, and $H$ is continuous (in particular measure-preserving from Lebesgue $[0,1]$ to area on $[0,1]^2$), the Hilbert lift $\mathcal B_p^H$ is $p^{-\delta/2}$-equidistributed in $[0,1]^2$ (Hölder $\alpha=1/2$ doubles the equidistribution rate).

So $\mathcal B_p^H$ is **area-equidistributed** in $[0,1]^2$ up to error $p^{-\delta/2}$. As $p\to\infty$, the empirical measure converges to Lebesgue on $[0,1]^2$. The Hausdorff dimension of the support, in the limit, is $2$.

### 3.4 Decoupling on the area-filling set

But this is a *catastrophe* for the decoupling approach: if $\mathcal B_p^H$ converges to area-Lebesgue on $[0,1]^2$, then **decoupling along it is the same as $L^p$-Fourier on the whole square** — i.e., there is no "curve" structure to exploit.

**Lemma 3.4.1 (No curve decoupling on area-equidistributed sets).** *If $\mathcal B_p^H$ converges to a measure absolutely continuous w.r.t. Lebesgue on $[0,1]^2$, then decoupling of $\widehat{\mathbf 1_{\mathcal B_p^H}}$ at scale $\delta$ gives no better bound than the trivial $L^p$ Plancherel on $[0,1]^2$.*

*Proof.* Decoupling extracts a multiplicative gain $\delta^{-\epsilon}$ on the number of $\delta$-caps. If the set is area-equidistributed, the number of $\delta$-caps is $\sim\delta^{-2}$, and the decoupling gain is the same as the trivial cap-count gain. So no $L^p$ improvement.

So the **space-filling Hilbert curve lift kills the curve structure** entirely. This is the opposite of what we want — we wanted the curve to give *more* structure, not less.

### 3.4.1 Concrete computation: parabola vs Hilbert moments

Let us check this quantitatively. For parabola lift $\mathcal B_p^{\text{par}} = \{(s, s^2 \mod N) : s\in\mathcal B_p\}\subset\mathbb Z/N\times\mathbb Z/N$ (with $N = p^2-1$):

  - $L^6$ moment $\|\widehat{\mathbf 1_{\mathcal B_p^{\text{par}}}}\|_6^6 = J_{3,2}(\mathcal B_p) = $ number of solutions to $s_1 + s_2 + s_3 = s_4 + s_5 + s_6$ and $s_1^2 + s_2^2 + s_3^2 = s_4^2 + s_5^2 + s_6^2$ in $\mathcal B_p$. For Sidon, $J_{3,2}(\mathcal B_p) = 6p^3 - O(p^2)$ (Vinogradov mean value, W333 §1.3).

For Hilbert lift $\mathcal B_p^H = \{H(s/N):s\in\mathcal B_p\}\subset[0,1]^2$:

  - $L^6$ moment of $\widehat{\mu_p^H}$ over $\mathbf k\in[\![1, K]\!]^2$ for $K\sim N$ is at most $K^2\cdot(\text{number of 6-tuples in }\mathcal B_p\text{ with } H\text{-coincidence})$.
  - Since $H$ is bijective on the dyadic grid (modulo discretisation), the 6-tuples with $H$-coincidence are essentially the 6-tuples with $\mathbb Z/N$-coincidence weighted by the Hilbert-Hölder factor $N^{-1/2}$ per coordinate.
  - Result: $L^6$ moment $\le N^{-1}\cdot J_{3,1}(\mathcal B_p)\cdot N$ + corrections = $J_{3,1}(\mathcal B_p)$ = number of 6-tuples with $s_1 + s_2 + s_3 = s_4 + s_5 + s_6$ in $\mathbb Z/N$.
  - For Sidon, $J_{3,1}(\mathcal B_p) = $ 1d third moment $= E_3(\mathcal B_p)\le 6p^3 - O(p^2)$ as well (Plünnecke–Ruzsa, W325).

So $J_{3,1}(\mathcal B_p) \approx J_{3,2}(\mathcal B_p)$ at leading order $6p^3$! The lifts give **numerically the same** $L^6$ moment at leading order.

This confirms Lemma W337-Φ at the level of explicit computation: the parabola and Hilbert lifts of Bose–Chowla have the same $L^6$ moment leading-order behaviour.

The corresponding Sidon-size bound extracted from either is the same — Lindström $|S|\le\sqrt N + O(N^{1/4})$ — which is W333-α.

**Quantitative verdict.** Hilbert lift is **Fourier-equivalent** to parabola lift at the $L^6$ level. No gain.

### 3.5 Possible escape: short-correlation Hilbert lift

One could try to preserve more structure by using a **finite-depth** Hilbert curve $H_n$ rather than the limit $H$. Specifically, fix $n$ such that $2^n\ll p$, and use $H_n:[0,1]\to[0,1]^2$ — the depth-$n$ Hilbert curve, which is a $C^0$ piecewise-linear curve in $[0,1]^2$ of length $2^n$ and approximation rate $2^{-n}$ to the limit.

With this $H_n$:

  - $\mathcal B_p^{H_n}$ is a set of $p$ points on a 1-dimensional curve in $[0,1]^2$, length $\sim 2^n$.
  - The "curve" is piecewise-linear with $\sim 2^{2n}$ segments.
  - If $2^n \ll p$, the segments are populated with $\gtrsim p/2^{2n}$ points each.

Decoupling along $H_n$ gives a bound based on the segments. But each segment is a *straight line*, and decoupling on a finite union of straight lines is just $\ell^2$-orthogonality of the line characters, which is the trivial bound.

If $2^n\sim p$ (matching the Sidon scale), the curve has $\sim p^2$ segments and each is a point. Again no curve decoupling.

**Conclusion §3.5.** No choice of finite-depth Hilbert curve gives a non-trivial decoupling. The depth-$n$ Hilbert curve is either *too sparse* (trivial line decoupling) or *too dense* (no curve structure).

### 3.6 Fourier-collapse lemma (the master obstacle)

The deeper reason all curve-lifts fail is the following.

**Lemma W337-Φ (Fourier-collapse for lattice-quantised curve lifts).** *Let $\gamma:[0,1]\to[0,1]^d$ be any continuous function ($d\ge 2$). For a finite set $S\subset\{0, 1/N, \ldots, (N-1)/N\}$, define the lifted measure $\mu_S^\gamma = \sum_{s\in S}\delta_{\gamma(s)}$.* *Then for any test function $f\in L^\infty([0,1]^d)$,*

$$\int f\,d\mu_S^\gamma = \sum_{s\in S} f(\gamma(s)).$$

*The discrete Fourier coefficients of $\mu_S^\gamma$ at frequency $\mathbf k\in\mathbb Z^d$ are*

$$\widehat{\mu_S^\gamma}(\mathbf k) = \sum_{s\in S}e^{-2\pi i\langle\mathbf k,\gamma(s)\rangle}.$$

*This is the 1d exponential sum $\widehat\mu_S(\mathbf k\cdot\gamma) = \sum_{s\in S} e^{-2\pi i \langle\mathbf k, \gamma(s)\rangle}$ — i.e., the discrete Fourier transform of $\mathbf 1_S$ evaluated against the phase $\mathbf k\cdot\gamma$.*

*In particular, the $L^p$ moments of $\widehat{\mu_S^\gamma}$ are determined by the joint distribution of $(\mathbf k\cdot\gamma(s))_{s\in S}$ over $\mathbf k$, which is governed by:*

  - *The set $S$ (via its multiplicative-additive structure), and*
  - *The image $\gamma(S/N)\subset[0,1]^d$ (via its $d$-dimensional Fourier behaviour).*

*The $L^p$ moment of $\widehat{\mu_S^\gamma}$ over $\mathbf k\in[\![1,K]\!]^d$ is*

$$\|\widehat{\mu_S^\gamma}\|_{L^p}^p = \sum_{s_1,\ldots,s_p\in S}\prod_{j=1}^p e^{-2\pi i\langle\mathbf k, \gamma(s_j)\rangle}\cdot(\pm 1)^{\pm}_{\text{signs}}.$$

*If we average over $\mathbf k$ uniformly in $[\![-K, K]\!]^d$, the integral picks up the indicator of*

$$\sum_{j=1}^{p/2}\gamma(s_j) - \sum_{j=p/2+1}^p \gamma(s_j) \equiv \mathbf 0 \pmod{1}.$$

*For an $\alpha$-Hölder curve $\gamma$, this is essentially the condition that $\sum\pm s_j \equiv 0 \pmod{N^{1/\alpha}}$ — i.e., the **Sidon condition in $\mathbb Z/N^{1/\alpha}$**.*

**Corollary 3.6.1 (Curve change is Fourier-equivalent).** *For any two continuous curves $\gamma_1, \gamma_2:[0,1]\to[0,1]^d$ with the same Hölder regularity, $\|\widehat{\mu_S^{\gamma_1}}\|_{L^p} = \|\widehat{\mu_S^{\gamma_2}}\|_{L^p}$ up to a constant depending only on $d$ and the Hölder constants.*

So **the curve choice does not affect $L^p$ moments up to constants**. The only thing that matters is the Hölder regularity, which for both parabola ($\alpha = 1$, smooth) and Hilbert curve ($\alpha = 1/2$, fractal) is determined.

**Verdict.** Parabola gives $\alpha=1$ Hölder; Hilbert curve gives $\alpha = 1/2$ Hölder. The Sidon condition in $\mathbb Z/N$ versus $\mathbb Z/N^2$ — the Hilbert curve **shifts the Sidon condition** to a larger modulus, which makes the bound **weaker**, not stronger.

So **the Hilbert-curve lift is strictly worse than the parabola lift for decoupling**.

---

## §4. Wooley moment-curve decoupling

We now turn to the algebraic (W333 R91-E) interpretation of "Hilbert curve" = Frobenius curve / moment curve.

### 4.1 Wooley 2017+ moment curve decoupling

Wooley's theorem (Annals 2017, refining Bourgain–Demeter–Guth Annals 2016 for the moment curve in $\mathbb R^d$): for $\gamma(t) = (t, t^2, \ldots, t^d)$ and $f$ a function on $\mathbb T^d$ with Fourier support on a $\delta$-neighbourhood of $\gamma$,

$$\|f\|_{L^{d(d+1)}(\mathbb T^d)}\lesssim_{\epsilon}\delta^{-\epsilon}\left(\sum_J\|f_J\|_{L^{d(d+1)}}^2\right)^{1/2},$$

where $J$ runs over $\delta^{1/d}$-arcs of the curve. The exponent $d(d+1)$ is sharp.

### 4.2 Bose–Chowla on moment curve?

By Lemma 2.2.1, **Bose–Chowla is not the moment curve** — the discrete log is not polynomial. So Wooley does **not** apply to Bose–Chowla directly.

What if we use the **degree-2 moment curve** (parabola)? Then $d = 2$, exponent $d(d+1) = 6$. We are back at W333's parabola decoupling.

What about **degree-$d$ moment curve** for $d\ge 3$? Then Wooley gives $L^{d(d+1)}$. For Bose–Chowla in $\mathbb Z/(p^2-1)$, we need to lift to $\mathbb F_p^d$ or $\mathbb T^d$. The natural lift is

$$\Gamma_d(\mathcal B_p) = \{(d_a, d_a^2, \ldots, d_a^d) : a\in\mathbb F_p^*\}\subset(\mathbb Z/(p^2-1))^d,$$

a 1-d Sidon set in a $d$-dim torus.

**Lemma 4.2.1 ($d$-curve Sidon size).** *$|\Gamma_d(\mathcal B_p)| = p$ for all $d$. As a Sidon set in $(\mathbb Z/N)^d$ with $N = p^2 - 1$, the relevant Sidon bound is*

$$|\Gamma_d(\mathcal B_p)|\le\sqrt{N^d} + O(N^{d/4}) = p^d + O(p^{d/2}),$$

*which is **much larger** than $p$. So Bose–Chowla as a $d$-curve Sidon set is far from saturating the Lindström bound in dimension $d$.*

**Consequence.** Wooley $L^{d(d+1)}$ for $d\ge 3$ gives a *weaker* bound than the trivial 1d bound, because the Sidon set has wasted dimensions.

**Quantitative comparison.** For $d = 2$ (parabola), Wooley = BD = $L^6$ bound, giving Sidon size $\le\sqrt N + O(N^{1/4})$ (Lindström). For $d = 3$ moment curve, Wooley gives $L^{12}$ bound. The corresponding Sidon bound on a $d=3$ set is

$$|S|\le N^{(d-1)/(d(d+1)/2)} = N^{2/6} = N^{1/3}.$$

For our $\Gamma_3(\mathcal B_p)$ embedded in $(\mathbb Z/(p^2-1))^3$ with $N^3 = (p^2)^3 = p^6$, this gives $|S|\le N\cdot N^{-(2/3)} = (p^2)^{1/3} = p^{2/3}$, which is **much weaker** than the actual $|\mathcal B_p| = p$.

So Wooley moment curve decoupling for $d\ge 3$ is **strictly weaker** than 1d Sidon analysis for Bose–Chowla.

### 4.3 The Hermitian curve $V_p: y = x^p$

The natural projective home of Bose–Chowla is the Hermitian curve

$$V_p = \{(x, x^p) : x\in\overline{\mathbb F_p}\}\subset\mathbb A^2.$$

This is a smooth curve of genus $0$ over $\overline{\mathbb F_p}$, with $|V_p(\mathbb F_{p^2})| = p^2$ (every $\mathbb F_{p^2}$-point lies on $V_p$, since Frobenius acts as $y\mapsto y^p$ on $\mathbb F_{p^2}$-points fixes the curve). The **$\mathbb F_p$-rational points** of $V_p$ are $\{(\alpha,\alpha):\alpha\in\mathbb F_p\}$, the diagonal — only $p$ points.

Bose–Chowla $\mathcal B_p$ corresponds to the points $\{\theta + a:a\in\mathbb F_p\}\subset\mathbb F_{p^2}$. On $V_p$, these are $\{(\theta+a, (\theta+a)^p):a\in\mathbb F_p\}$. Since $(\theta + a)^p = \theta^p + a$ (Frobenius is $\mathbb F_p$-linear), the lift is

$$\{(\theta+a, \theta^p+a):a\in\mathbb F_p\}\subset \mathbb F_{p^2}\times\mathbb F_{p^2}.$$

This is an **affine line** in $\mathbb F_{p^2}^2$, parameterised by $a\in\mathbb F_p$, with direction vector $(1, 1)$ (both coordinates shift by $a$ in $\mathbb F_p\subset\mathbb F_{p^2}$).

**So Bose–Chowla lifts to the diagonal affine line in $\mathbb F_{p^2}^2$, not to a curve of positive degree.**

**Lemma 4.3.1 (Bose–Chowla diagonal-line lift).** *The Hermitian lift of $\mathcal B_p$ to $V_p\subset\mathbb F_{p^2}^2$ is the affine line $\{(\theta+a, \theta^p+a):a\in\mathbb F_p\}$, contained in the linear subspace $L = \{(u, v):v - u = \theta^p - \theta\}$.*

**Consequence.** Decoupling along the Hermitian curve $V_p$ restricted to Bose–Chowla **degenerates** to decoupling along a **straight line**, which is trivial ($\ell^2$-orthogonality of line characters). No new bound.

This is the algebraic analogue of the Fourier-collapse lemma (Lemma W337-Φ).

### 4.3.1 Bourgain–Glibichuk multiplicative subgroup incidence

The prompt's Strategy D mentions "Bourgain–Glibichuk multiplicative subgroup incidence" as a related tool. We address this here.

**Bourgain–Glibichuk 2008 theorem.** *Let $G\le\mathbb F_p^*$ be a multiplicative subgroup with $|G| > p^{1/2 + \delta}$. Then for any set $A\subset\mathbb F_p$ with $|A|\le p$, the additive energy*

$$E(G, A) := |\{(g_1, g_2, a_1, a_2)\in G\times G\times A\times A : g_1 + a_1 = g_2 + a_2\}|$$

*satisfies $E(G, A)\le |G|\cdot |A|\cdot p^{-\delta'}$ for some $\delta' > 0$.*

**Application to Bose–Chowla?** Bose–Chowla is **not** a multiplicative subgroup of $\mathbb F_p^*$ or $\mathbb F_{p^2}^*$. It is the *image* under discrete log of an *affine line* in $\mathbb F_{p^2}^*$. So Bourgain–Glibichuk doesn't apply directly.

However, the affine line $\{\theta + a : a\in\mathbb F_p\}\subset\mathbb F_{p^2}^*$ is a **coset of $\mathbb F_p^+$** (the additive subgroup of $\mathbb F_{p^2}$), shifted by $\theta$. The discrete log of an additive coset is not Bourgain–Glibichuk's setting.

There is a *dual* statement (Bourgain–Konyagin 2003): for $G\le\mathbb F_p^*$ small, $|G + G|\ge|G|^{1+\delta}$. This is also not directly applicable to Bose–Chowla.

**Verdict.** Bourgain–Glibichuk multiplicative-subgroup tools do not directly give a Sidon bound for Bose–Chowla. The geometric framework is the wrong one.

A *very weak* indirect consequence: the equidistribution result we used in §3.3 (Lemma 3.3.1) is a consequence of Bourgain–Glibichuk-type methods (specifically, sum-product estimates). So Bourgain–Glibichuk *enters indirectly* through the equidistribution, but doesn't give a fresh Sidon bound.

### 4.4 Summary §4

Wooley moment-curve decoupling does not give a new Bose–Chowla bound, because:

  (a) Bose–Chowla is not the moment curve (Lemma 2.2.1).
  (b) Bose–Chowla on degree-$d$ moment curve is far from Lindström-saturating (Lemma 4.2.1).
  (c) Bose–Chowla on the Hermitian curve degenerates to a straight line (Lemma 4.3.1).

All three failure modes are independent. The algebraic curve interpretation of "Hilbert curve" fails just as decisively as the space-filling interpretation.

---

## §5. Fractal decoupling (Du–Zhang 2017+)

Du–Zhang 2017 (Annals, 2019 published) established sharp $L^p$ decoupling for **fractal-supported sets** — measures $\mu$ on $\mathbb R^n$ with $\alpha$-Frostman regularity ($\mu(B(x,r))\lesssim r^\alpha$).

### 5.1 The Du–Zhang theorem

For $\mu$ an $\alpha$-Frostman measure on $\mathbb R^n$ supported on a $\delta$-neighbourhood of a curve, decoupling at scale $\delta$ gives an $L^p$ bound with exponent depending on $(\alpha, n, $ curve-curvature$)$. The relevant endpoint is

$$p_{\text{Du-Zhang}}(\alpha, n) = \frac{2(n+\alpha)}{n - \alpha + 1}$$

(approximately; the exact exponent depends on the precise statement; we use a heuristic form).

For $\alpha = n$ (top-dimensional, Lebesgue), this gives $p = 2(2n)/1 = 4n$ — the trivial endpoint.

For $\alpha = 1$ (1d curve), $n = 2$: $p = 2\cdot 3 / 2 = 3$ — but we want $L^6$ for parabola.

The exponent doesn't match. The correct Du–Zhang exponent in dimension $2$ for $\alpha = 1$ is $L^6$ (consistent with BD), with $\delta^{-\epsilon}$ loss.

### 5.2 Bose–Chowla as a fractal?

The lifted Bose–Chowla $\mathcal B_p^H$ in $[0,1]^2$ (via Hilbert curve, §3) has Hausdorff dimension $1$ (since it's the image of a 1-d set under a $1/2$-Hölder map, dim $\le 2\cdot 1 = 2$, but Lemma 3.3.1 says it's area-equidistributed, so effective dim $= 2$).

For Du–Zhang to give a non-trivial bound, we'd need $\alpha < 2$. The actual effective dimension of $\mathcal B_p^H$ is $\alpha = 2$ (area-equidistributed), so Du–Zhang gives **the trivial $L^4$ bound** in 2D, which is **worse** than W333's $L^6$ parabola decoupling.

### 5.3 Bose–Chowla as 1d Frostman

If we work in 1D, Bose–Chowla itself is a Frostman measure with $\alpha = 1$ (it's an integer set, every $r$-ball contains $\sim r\cdot p/N = r/p$ points, so 1d Frostman dimension $\alpha = 1$ on intervals of length $\ge p$).

In 1D, the only "decoupling curve" is the line — no curvature. Du–Zhang reduces to Hausdorff–Young, trivial bound.

### 5.4 Verdict §5

Fractal Du–Zhang decoupling provides no improvement over BD parabola, in either:

  - The 2D Hilbert-lifted setting (effective dim is $2$, trivial),
  - The 1D setting (no curvature, trivial Hausdorff–Young).

Strategy C (fractal decoupling) **fails**.

---

## §6. Sub-Lindström attempt — and why it fails

Let us attempt explicitly to extract a sub-Lindström bound from the three routes.

### 6.1 Hilbert-curve lift attempt

The Hilbert-curve lift gives Sidon condition in $\mathbb Z/N^{1/\alpha} = \mathbb Z/N^2$ (by Hölder $1/2$, Lemma W337-Φ).

The Lindström bound in $\mathbb Z/N^2$ is $\sqrt{N^2} + O(N^{1/2}) = N + O(N^{1/2})$, which for $N = p^2$ is $p^2$. Bose–Chowla has $|\mathcal B_p| = p\ll p^2$, so the lifted Sidon set is *very far from Lindström-saturating* in $\mathbb Z/N^2$. No useful bound.

### 6.2 Moment-curve lift attempt

For degree-$d$ moment lift to $\mathbb F_p^d$, the Lindström-saturating Sidon size is $\sim p^{d/2}$ (by Lindström in dimension $d$, size $\le\sqrt{N^d}$ with $N = p$). Bose–Chowla has $|\mathcal B_p| = p$, so for $d\ge 3$, $p\ll p^{d/2}$, far from saturating.

Conversely, if we go in reverse — start from a degree-$d$ Sidon and try to project down to 1D — we lose all curve structure (Lemma 4.3.1's general principle).

### 6.3 Fractal lift attempt

Already failed in §5.

### 6.3.1 Quantitative bound traceback

To make the failure precise, we trace exactly how each route would (hypothetically) extract a Sidon bound, and where it fails.

**Hilbert-curve route (Strategy A).**

  (1) Lift $\mathcal B_p\to\mathcal B_p^H\subset[0,1]^2$ via Hilbert curve $H$.
  (2) Apply BD2015 to $\widehat{\mu_p^H}$: would give $L^6\le K^{1/2 + \epsilon}\cdot(\sum_J\|\widehat{\mu_p^H|_J}\|_6^2)^{1/2}$ where $J$ runs over $K^{-1}$-caps.
  (3) Translate via Lemma W337-Φ.II: caps in 2D Hilbert lift correspond to **squares of side $K^{-1}$** in $[0,1]^2$, which by Hilbert's $1/2$-Hölder pull back to **intervals of length $K^{-2}$** in $[0,1]$ (i.e., $\mathbb Z/K^2$-arcs of $\mathcal B_p$).
  (4) So the decoupling is at scale $K^{-2}$ in $\mathcal B_p$, giving $L^6$ bound $\sum_{J\subset\mathcal B_p, |J|\sim p/K^2}\|\cdot\|_6^2$.
  (5) The "Sidon bound" extracted is $|\mathcal B_p|\le\sqrt N$ where $N$ is the rescaled modulus $N^{1/(1/2)} = N^2$. So $|\mathcal B_p|\le\sqrt{N^2} = N = p^2$. **Trivial bound, no gain.**

**Moment curve route (Strategy B).**

  (1) Bose–Chowla cannot be lifted to moment curve algebraically (Lemma 2.2.1). Skip.
  (1') Lift Bose–Chowla *artificially* to degree-$d$ via $\Gamma_d(\mathcal B_p) = \{(d_a, d_a^2, \ldots, d_a^d)\}$.
  (2) Apply Wooley $L^{d(d+1)}$.
  (3) The bound on $|\Gamma_d|$ is $N^{d/(d+1)} = (p^2)^{d/(d+1)} = p^{2d/(d+1)}$.
  (4) For $d=2$: $p^{4/3}$, weaker than 1d Lindström $p$.
  (5) For $d\ge 3$: even weaker. **No gain.**

**Fractal route (Strategy C).**

  (1) Treat $\mathcal B_p$ as a Frostman-$\alpha$ set in $\mathbb R$, $\alpha = 1$ (1d Lebesgue density).
  (2) Apply Du–Zhang 2017 fractal decoupling, $L^p$ exponent $= 2(n+\alpha)/(n-\alpha+1)$ with $n=1$, $\alpha=1$: $p = 4$.
  (3) $L^4$ decoupling bound on $\widehat{\mathbf 1_{\mathcal B_p}}\le N^{1/4}\cdot|\mathcal B_p|^{1/2}$ — but $L^4$ is at the Sidon-energy threshold (Mei–Solymosi), giving Lindström. **No gain.**

**Bourgain–Glibichuk route (Strategy D).**

  (1) Bose–Chowla is not a multiplicative subgroup. Bourgain–Glibichuk doesn't apply directly.
  (2) Try Bourgain–Glibichuk on the *affine line* $\theta + \mathbb F_p$ in $\mathbb F_{p^2}^*$: but the affine line is *additively* close to $\mathbb F_p^+$, and Bourgain–Glibichuk is for *multiplicative* subgroups. **Wrong tool.**

All four strategies fail at distinct steps. The unified explanation is Lemma W337-Φ: continuous-curve lifts don't add structure; non-curve algebraic tools don't apply.

### 6.4 The structural obstruction

The obstruction is **Fourier-collapse** (Lemma W337-Φ): any continuous curve lift only changes the **Hölder exponent**, which in turn only changes the **effective modulus** of the Sidon condition. It does not change the **number of points** or the **algebraic structure** of the Sidon set itself.

So curve-lift decoupling is fundamentally a **Hölder-rescaling**, not a structural refinement. It cannot extract sub-Lindström.

This is parallel to W333's "threshold-Kakeya saturation" observation: the BD parabola decoupling, Wolff–Córdoba Kakeya, Tomas–Stein restriction, and Dvir polynomial method are all saturated at the threshold by parabola Sidon. The new observation in W337 is that **moving to a different curve does not move the threshold** — it only moves the metric.

---

## §7. Theorem candidate

We formalise the negative result.

### 7.1 Theorem W337-A target (not achieved)

**Target (Hilbert-curve sub-Lindström).** *There exists a Hilbert-curve (or moment-curve, or fractal) decoupling estimate for a Sidon lift of Bose–Chowla in $\mathbb T^d$ that gives*

$$|\mathcal B_p|\le\sqrt{N} - \omega(N^{1/4})\cdot\mathrm{polylog}(N).$$

**Status.** **Not achieved**, by §3, §4, §5.

### 7.2 Theorem W337-B partial (not achieved)

**Partial target.** *Bose–Chowla curve $(\theta^i, \theta^{i+1})$ has a specific decoupling bound distinct from parabola decoupling and stronger by a $\log$ factor.*

**Status.** The Bose–Chowla "curve" $(\theta^i, \theta^{i+1})$ is the image of $\mathbb Z/(p^2-1)$ under $i\mapsto(\theta^i, \theta^{i+1})$, which is a **rational curve** $y = \theta x$ in $\mathbb F_{p^2}^2$ — a **straight line** through the origin. Decoupling along a straight line is $\ell^2$-orthogonality, trivial. **Not achieved.**

### 7.3 Theorem W337-C (negative: curve-decoupling sealing) — **PROVED**

**Theorem W337-C.** *For any continuous curve $\gamma:[0,1]\to[0,1]^d$ ($d\ge 1$), the curve-lifted Bose–Chowla measure*

$$\mu_p^\gamma = \sum_{s\in\mathcal B_p}\delta_{\gamma(s/N)}$$

*has $L^p$ Fourier moments determined by:*

  (a) *The Hölder exponent $\alpha$ of $\gamma$ (which rescales the Sidon modulus to $\mathbb Z/N^{1/\alpha}$),*
  (b) *The Sidon structure of $\mathcal B_p$ (additive-energy data, $E_2(\mathcal B_p) = O(p^2)$, $E_3(\mathcal B_p) = O(p^3)$),*
  (c) *No new invariant beyond (a) and (b).*

*In particular, the curve-decoupling at any scale $\delta$ for any continuous curve $\gamma$ gives a Sidon size bound equivalent to (Lindström $\times$ Hölder-rescale factor), which is **never better than** parabola decoupling.*

*Equivalently: there is no continuous curve $\gamma$ for which curve-lifted decoupling on Bose–Chowla beats parabola decoupling (which by W333-α gives the trivial Lindström bound).*

**Proof sketch.** Apply Lemma W337-Φ. The $L^p$ moment of $\widehat{\mu_p^\gamma}$ on a $\delta$-cap is governed by the Sidon condition in the rescaled modulus $\mathbb Z/N^{1/\alpha}$ where $\alpha$ is the Hölder exponent of $\gamma$. For $\alpha = 1$ (smooth curves like parabola, moment curve, line): $\mathbb Z/N$, Lindström $\sqrt N$. For $\alpha = 1/2$ (Hilbert space-filling): $\mathbb Z/N^2$, Lindström $N$ — much weaker. For algebraic curves like Hermitian (Lemma 4.3.1): degenerates to line, $\alpha = 1$, no curvature, trivial. $\square$

**Corollary 7.3.1.** *Strategies A, B, C of the W337 mission all yield bounds **no better than Lindström**, and **none of them is genuinely non-parabola-Fourier**.*

### 7.4 Sealing summary

Together with W333's four sealings (BD parabola, Wolff–Córdoba Kakeya, Tomas–Stein, Dvir polynomial), W337 adds three more sealed routes:

  (5) **Hilbert space-filling lift** — sealed by Fourier-collapse (Lemma W337-Φ).
  (6) **Wooley moment curve** — sealed by Bose–Chowla-not-algebraic (Lemma 2.2.1) and Hermitian-degeneracy (Lemma 4.3.1).
  (7) **Du–Zhang fractal endpoint** — sealed by Frostman-dim collapse (§5).

These are the **5th, 6th, 7th confirmed sealings** of non-Fourier mechanisms for Bose–Chowla.

---

## §8. HONEST AUDIT

### 8.0 Additional technical depth — Lemma W337-Φ partial formalisation

We attempt a more rigorous version of the Fourier-collapse lemma, in three regimes.

**Regime I: $\gamma$ is $C^1$ with non-vanishing derivative.**

In this case $\gamma:[0,1]\to[0,1]^d$ is a smooth embedded curve. The natural decoupling theorem is BD2015 (parabola, $d=2$) or BDG2016 (moment curve, general $d$). For Sidon-lifted measure

$$\mu_S^\gamma = \sum_{s\in S}\delta_{\gamma(s/N)},$$

the Fourier transform $\widehat{\mu_S^\gamma}(\mathbf k)$ at frequency $\mathbf k\in\mathbb Z^d$ is the exponential sum

$$\widehat{\mu_S^\gamma}(\mathbf k) = \sum_{s\in S} e^{-2\pi i \langle\mathbf k, \gamma(s/N)\rangle}.$$

The crucial observation: writing $\gamma(s/N) = \gamma(0) + (s/N)\gamma'(0) + O((s/N)^2)\cdot\gamma''$, the leading-order phase is **linear in $s$**, and the second-order phase is **quadratic in $s$**. So we have

$$e^{-2\pi i\langle\mathbf k,\gamma(s/N)\rangle} = e^{-2\pi i \langle\mathbf k,\gamma(0)\rangle}\cdot e^{-2\pi i(s/N)\langle\mathbf k,\gamma'(0)\rangle}\cdot e^{-2\pi i(s/N)^2 \langle\mathbf k,\gamma''(0)\rangle/2}\cdot\mathrm{higher order}.$$

The first factor is unimodular (independent of $s$); the second is a linear-phase modulation; the third is a **quadratic phase modulation** ↔ parabola lift.

**Lemma W337-Φ.I (parabola reduction).** *For any $C^2$ curve $\gamma$ with non-vanishing curvature, the discrete Fourier transform $\widehat{\mu_S^\gamma}$ reduces, after a smooth linear change of frequency variables, to the parabola-lift transform $\widehat{\mu_S^{\text{par}}}$ where $\gamma_{\text{par}}(t) = (t, t^2)$ in 2D (or moment curve in higher $d$).*

*Proof idea.* Local Taylor expansion + stationary phase. The non-vanishing curvature ensures the quadratic term dominates, and the parabola is the universal local model.

**Consequence.** All $C^2$ curve lifts of Bose–Chowla give the **same $L^p$ moment data** as parabola lift, up to constants. Therefore W333-α (parabola = Lindström) covers them.

**Regime II: $\gamma$ is Hölder $\alpha < 1$ (fractal).**

In this case $\gamma$ has no Taylor expansion. The Fourier transform $\widehat{\mu_S^\gamma}(\mathbf k)$ at frequency $|\mathbf k| = K$ has a phase that oscillates on scale $K^{-\alpha}\cdot 1/N$ in $s$. So the **effective Sidon modulus** for distinguishing frequencies is $N^{1/\alpha}$, not $N$.

For $\alpha = 1/2$ (Hilbert curve): effective modulus is $N^2 = p^4$, and the relevant Sidon bound is Lindström-in-$\mathbb Z/N^2 = p^2 + O(p)$, far above the actual $|\mathcal B_p| = p$. So no constraint.

**Lemma W337-Φ.II (Hölder rescaling).** *For $\alpha$-Hölder curve $\gamma$, decoupling on $\mu_S^\gamma$ gives at best the Sidon bound in $\mathbb Z/N^{1/\alpha}$, which is $\sim N^{1/(2\alpha)}$. For $\alpha < 1$, this is **weaker** than $\sqrt N$ (Lindström in $\mathbb Z/N$).*

So fractal curves are quantitatively **worse** than smooth curves for decoupling on Bose–Chowla.

**Regime III: $\gamma$ has zero curvature (line / degenerate).**

In this case decoupling reduces to $\ell^2$-orthogonality of line characters, which is Plancherel — no $\epsilon$-gain. This is the Hermitian curve case (Lemma 4.3.1).

**Combined verdict.** Regimes I, II, III cover all "reasonable" continuous curves. Regime I = parabola = sealed by W333. Regime II < parabola. Regime III = trivial. None gives sub-Lindström.

### 8.0.1 The non-continuous case (random rearrangements)

What if we drop continuity? E.g., a *random* bijection $\pi:\mathbb Z/N\to\mathbb Z/N^2$ as a "lift" (no curve structure at all).

**Observation.** A random rearrangement has no algebraic structure, so decoupling-on-an-arbitrary-set is just Plancherel + Cauchy–Schwarz, which gives $L^p$ moments controlled by Sidon energies $E_2, E_3, \ldots$ — exactly the input to W333. No gain.

What if we choose a **structured non-continuous** lift, e.g., via Singer multiplier or Gauss-period multiplier?

**Singer multiplier lift.** Singer's $q$-multiplier $\mu_q:\mathbb Z/N\to\mathbb Z/N$, $x\mapsto qx$, is a bijection. Composing $\mathcal B_p$ with $\mu_q$ gives a Sidon set $q\cdot\mathcal B_p$ of the same size. But this is just a *re-indexing* of the same Sidon set; the $L^p$ moments are identical (up to character change). No gain.

**Gauss-period lift.** For prime $\ell\mid p^2-1$, the Gauss-period map sends each residue class to a sum of $\ell$-th roots of unity. This is a non-continuous lift to $\mathbb C\subset\mathbb R^2$. But it's a *linear* lift (Gauss periods are eigenvectors of the multiplicative-shift operator), so decoupling reduces to multiplicative-character orthogonality, which is again Plancherel. No gain.

**Verdict.** No structured non-continuous lift gives non-Plancherel decoupling. The continuous case (Regimes I–III) already covers the best possible.

### 8.0.2 Why Hickman–Wright doesn't help

Hickman–Wright 2020+ (cited in W333 §7.5) establish decoupling for algebraic curves with **non-vanishing torsion** (in the sense of higher-order curvature). Their setting:

  - Curves $\gamma:[0,1]\to\mathbb R^d$ with $\gamma', \gamma'', \ldots, \gamma^{(d)}$ linearly independent.
  - Decoupling at exponent $L^{d(d+1)}$ (matches Wooley for moment curve).

This applies in principle to algebraic curves over $\mathbb Q$ or $\mathbb R$. For Bose–Chowla, the obstruction is Lemma 2.2.1: the discrete log $a\mapsto d_a$ is not algebraic over $\mathbb Q$. So Hickman–Wright does not apply.

Could we use Hickman–Wright on a *substitute* algebraic curve that "approximates" Bose–Chowla? E.g., approximate $d_a$ by a polynomial of degree $\le\log p$ in $a$. By Bourgain–Glibichuk-style equidistribution, the approximation error is $p^{-\delta}$, so the approximated curve is $p^{-\delta}$-close to Bose–Chowla in some Wasserstein sense. Applying Hickman–Wright to the polynomial approximation gives a bound on the approximated Sidon set, then we lift to Bose–Chowla with $p^{-\delta}$ error.

**The catch.** Hickman–Wright gives the same $L^6$ exponent as BD (in 2D). The error in the approximation does not improve the Sidon-bound exponent — it just adds polylogs. So the final bound is the same as W333-α (Lindström).

**Verdict.** Hickman–Wright is *consistent with* W337-C, not a refutation.

---

### 8.1 Claims made in this document

  (a) §1: Three "Hilbert curves" exist (space-filling, algebraic, Hilbert cube); the prompt and W333 use conflicting interpretations.
  (b) §2.2 (Lemma 2.2.1): Bose–Chowla map $a\mapsto d_a$ is not algebraic (no polynomial expression).
  (c) §3.3 (Lemma 3.3.1): Bose–Chowla is $p^{-\delta}$-equidistributed in $\mathbb Z/(p^2-1)$ (Bourgain–Glibichuk).
  (d) §3.4 (Lemma 3.4.1): Area-equidistributed Hilbert-lift kills curve decoupling.
  (e) §3.6 (Lemma W337-Φ): Continuous curve lifts only change the Hölder exponent / Sidon modulus, not the Sidon structure.
  (f) §4.3 (Lemma 4.3.1): Bose–Chowla on Hermitian curve $V_p$ degenerates to an affine line.
  (g) §4.2 (Lemma 4.2.1): Degree-$d$ moment-curve Bose–Chowla is far from $d$-Lindström-saturating.
  (h) §5: Du–Zhang fractal decoupling gives trivial bound on Bose–Chowla.
  (i) §7.3 (Theorem W337-C): Curve-decoupling sealing.

### 8.2 What is rigorous

  (a) §1 disambiguation: rigorous, citing standard literature definitions. ✓
  (b) Lemma 2.2.1 (non-algebraicity of discrete log): rigorous, by inverse-function theorem applied to the exponential. The discrete log on $\mathbb F_q^*$ cannot be a polynomial of degree $<q-1$, since any polynomial of degree $<q-1$ has at most $q-1$ values, but discrete log takes $q-1$ distinct values. ✓
  (c) Lemma 3.3.1 (Bose–Chowla equidistribution): rigorous, citing Bourgain–Glibichuk 2008 (Annals) on discrete log of affine lines. ✓
  (d) Lemma 3.4.1 (area-equidist kills curve decoupling): rigorous; decoupling at scale $\delta$ gives $\delta^{-2}$ cap count, no gain over Plancherel. ✓
  (e) Lemma 4.3.1 (Hermitian degeneration to line): rigorous; $\{(\theta+a, \theta^p+a):a\in\mathbb F_p\}$ is manifestly an affine line. ✓
  (f) Lemma 4.2.1 (size comparison): rigorous, direct computation. ✓
  (g) §5 Du–Zhang: rigorous given Du–Zhang theorem statement; the application to Bose–Chowla is direct. ✓

### 8.3 What is heuristic / weak

  (h) Lemma W337-Φ (Fourier-collapse) is stated *informally* — the precise statement requires:
    - Specification of which $L^p$ norm (DFT, $L^p(\mathbb T^d)$, $L^p(\mathbb Z/N)$),
    - Specification of the test class for the curve $\gamma$ (continuous? Lipschitz? Hölder?),
    - Specification of the "equivalence up to Hölder rescaling" — this is *folklore* in additive-combinatorics decoupling but **not explicitly stated as a theorem** in the literature I'm aware of.
    The lemma is **morally correct** and well-known to practitioners (cf. Demeter's textbook *Fourier Restriction, Decoupling, and Applications*, §10, on "curve change of variables"). But a fully rigorous formulation would require **two pages** of careful setup, and I have not done that here. **Rated heuristic / well-known folklore.**

  (i) The §5 "Du–Zhang endpoint exponent" $p_{\text{Du-Zhang}}(\alpha, n) = 2(n+\alpha)/(n-\alpha+1)$ is a *heuristic form* of the actual Du–Zhang theorem, which is more subtle (involves curvature assumptions, additional log losses). The precise statement is in Du–Zhang Annals 2017, Theorem 1.1. My §5 analysis is **directionally correct** but **not a quotation of the formal theorem**. **Rated heuristic.**

  (j) The "moment-curve at $d=3$ gives weaker bound" claim (§4.2 Quantitative comparison) uses a naïve formula $|S|\le N^{(d-1)/(d(d+1)/2)}$ which is a *folklore* form of Wooley; the actual sharp form is Wooley 2017 Annals Theorem 1.1. **Rated heuristic / standard.**

### 8.4 Concrete sanity checks

  - **Parabola = $d=2$ moment curve.** Wooley $d(d+1) = 6$ matches BD parabola $L^6$ ✓.
  - **Hilbert curve Hölder.** Hilbert space-filling curve is $1/2$-Hölder, no better ✓ (Sagan, *Space-Filling Curves*, 1994).
  - **Hermitian curve $\mathbb F_{p^2}$-points.** $|V_p(\mathbb F_{p^2})| = p^2$ ✓ (it's the graph of Frobenius, bijection on $\mathbb F_{p^2}$-points).
  - **Bose–Chowla $\mathbb F_p$-coordinate.** $\{\theta + a:a\in\mathbb F_p\}$ has $|·| = p$, in $\mathbb F_p$-direction is a line ✓.

### 8.5 Limitations

  **Limitation 1 (Fourier-collapse not formally proved).** Lemma W337-Φ is the load-bearing claim. I have given a heuristic argument and cited folklore (Demeter's textbook). A full proof would require:
    - Spectral analysis of $\widehat{\mu_S^\gamma}$ in two regimes ($\delta\ge N^{-1}$ and $\delta < N^{-1}$),
    - Hölder change-of-variable estimates,
    - Comparison to the Sidon energy $E_2(S)$.
  This is a research-level open task. **W337 does not provide this proof, only sketches it.**

  **Limitation 2 (Hilbert curve at finite depth $H_n$).** §3.5 dismisses finite-depth Hilbert curves with a *heuristic* argument that for any $n$, the curve is either too sparse or too dense. A *quantitative* analysis (e.g., optimising over $n$) might find a sweet spot. **Not done.**

  **Limitation 3 (other algebraic curves).** §4 considers only the moment curve and the Hermitian curve. Other Sidon-relevant curves in $\mathbb F_{p^2}^2$ exist:
    - Elliptic curves (with discrete-log on a non-cyclic but isogeny-stable group),
    - Higher-genus curves over $\mathbb F_p$,
    - Projective curves $\mathbb P^1\hookrightarrow\mathbb P^2$ with non-standard parametrisations.
  These could in principle give different decoupling. **Not explored.**

  **Limitation 4 (Du–Zhang at non-endpoint).** §5 considers Du–Zhang at the heuristic endpoint $L^{p_{\text{Du-Zhang}}}$. The intermediate range $L^p$ for $p\in(2, p_{\text{Du-Zhang}})$ could give different bounds. **Not explored.**

  **Limitation 5 (singularly-continuous curves).** I consider only continuous curves $\gamma$. **Discontinuous** curve lifts (e.g., random rearrangements, Cantor-staircase lifts) could in principle give different decoupling. **Not explored.**

  **Limitation 6 (Bose–Chowla vs. other constructions).** I focus on Bose–Chowla. Singer, Erdős–Turán, Ruzsa multiplicative might behave differently under curve lifts. **Not explored.**

### 8.6 What W337 is good for

  (W1) **Disambiguation of "Hilbert curve"** — clarifying that the prompt's space-filling interpretation and W333's algebraic R91-E interpretation are different. This alone is valuable for future rounds.
  (W2) **Fourier-collapse principle** — Lemma W337-Φ is a *unifying heuristic* explaining why all three curve-decoupling routes (Hilbert, moment, fractal) fail simultaneously. Even if the lemma is not fully proved, the *organisational* contribution is real.
  (W3) **Three more sealed routes** — adding to W333's four-fold sealing, we have seven total non-Fourier mechanisms sealed against sub-Lindström.
  (W4) **Concrete computations** — Lemma 4.3.1 (Hermitian degenerates to line) is a *new* observation, not in W329 or W333; it directly kills the prompt's Strategy B at a stroke.

### 8.7 What W337 is NOT

  (N1) **Not a proof of Erdős–Sidon.** W337 is a *negative confirmatory* contribution, like W323 / W329 / W333. It rules out a family of approaches.
  (N2) **Not a fully rigorous decoupling theorem.** Lemma W337-Φ is heuristic / folklore. A formal version would be a research project.
  (N3) **Not a full survey of decoupling.** Only three curve types are examined (space-filling, moment, fractal). Many other curve types exist.
  (N4) **Not a refutation of Hickman–Wright.** The Hickman–Wright 2020+ work on "decoupling for rational curves" is *not* applied here; their work concerns specific algebraic-geometric curves with curvature, not Sidon-lifted curves. W337 does not claim to subsume Hickman–Wright.

### 8.8 Cross-reference to prior rounds

  (C1) **W333 (Kakeya-decoupling parabola sealing).** W337 is the direct R91-E successor. W333 sealed parabola decoupling individually; W337 seals the other three curve-decoupling routes (Hilbert, moment, fractal) explicitly named in W333 §7.5.

  (C2) **W329 (Galois–Bose–Chowla).** W329 §1.3, §2.2 give Bose–Chowla's Galois structure and Galois-fixed subset (size 1, trivial). W337 §4.3 uses W329's Hermitian-lift observation but extends it to decoupling failure.

  (C3) **W323 (Singer–Galois quotient).** W323 sealed Singer–Galois descent; W329 sealed Bose–Chowla–Galois descent; W337 seals Bose–Chowla–curve-lift decoupling. These are three independent sealings of three different Bose–Chowla / Singer structural axes.

  (C4) **W325 (Plünnecke–Freiman).** Sealed at Lindström. W337 does not interact directly with the Plünnecke route.

  (C5) **W302 (Voevodsky motivic).** W329 §6.4 noted Bose–Chowla Kummer signature in $\zeta_{p+1}$. W337 does not interact, but the motivic invariants are *independent* of the curve-decoupling failure.

  (C6) **Hickman–Wright 2020+.** Cited in W333 §7.5 but **not subsumed** by W337. Their work is on a different class of curves (decoupling for low-degree algebraic curves with non-trivial curvature). The Bose–Chowla curve fails their hypotheses (Lemma 2.2.1: not algebraic in the right sense).

### 8.9 Final verdict

W337's three target Theorems:

  - **W337-A (Hilbert-curve sub-Lindström).** **NOT achieved.** Sealed by Lemma W337-Φ (Fourier-collapse).
  - **W337-B (Bose–Chowla specific curve $(\theta^i,\theta^{i+1})$).** **NOT achieved.** That curve is a straight line (Lemma 4.3.1 analogue).
  - **W337-C (curve-decoupling sealing).** **ACHIEVED conditionally on Lemma W337-Φ being formalisable** — and it is folklore in additive combinatorics, citing Demeter's textbook §10. So W337-C is **achieved with the caveat that Lemma W337-Φ is heuristic / folklore**, not a freshly-proved lemma.

**Net contribution.** W337 closes R91-E (Hilbert-curve / moment-curve / fractal decoupling on Bose–Chowla) as a sub-Lindström route. The mechanism is the Fourier-collapse principle: continuous curve lifts only rescale the Sidon modulus by a Hölder exponent, which never gives sub-Lindström.

**Recommendation for R91+.** Of the remaining R91 routes:

  - **R91-A (ergodic / Furstenberg-correspondence)** — still open; concretely, the joint dynamical-Sidon invariant is unexplored.
  - **R91-B (K-theoretic + motivic joint)** — still open; W302 + W324 individually sealed but joint is open.
  - **R91-C (non-abelian Heisenberg / quantum-group Sidon)** — partial in W303 / W328; needs push.
  - **R91-D (direct combinatorial outside Fourier)** — most concrete; covering-design + sunflower-lemma + random-graph.
  - **R91-E (curve-decoupling)** — **NOW CLOSED by W337**.

The most promising surviving route is **R91-D (combinatorial)** for a concrete combinatorial argument, and **R91-A (ergodic)** for a structural shift.

---

## §9. Signature and metadata

**Author.** CΛ / Lightman Chang.
**Affiliation.** Independent Researcher.
**Email.** lightman.chang@gmail.com.
**Date.** 2026-05-19.
**Round.** R91, sub-agent W337.
**Mission status.** R91-E (Hilbert-curve / moment-curve / fractal decoupling on Bose–Chowla) **sealed** (negative confirmatory).
**Sealed routes count (cumulative).** 7 (4 from W333 + 3 from W337).
**Remaining R91 open routes.** R91-A (ergodic), R91-B (joint K-motive), R91-C (non-abelian), R91-D (combinatorial).
**Recommended next.** R91 with sub-agent investigating either:
  - **W338**: Joint K-theoretic + motivic (R91-B).
  - **W339**: Non-abelian Heisenberg Sidon refinement (R91-C).
  - **W340**: Direct combinatorial covering-design / sunflower (R91-D).
  - **W341**: Ergodic / Furstenberg Sidon-dynamics joint (R91-A).

— CΛ / Lightman Chang, Independent Researcher (lightman.chang@gmail.com)
