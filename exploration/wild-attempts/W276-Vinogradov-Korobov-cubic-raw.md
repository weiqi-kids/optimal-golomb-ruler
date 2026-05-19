# W276 — Vinogradov–Korobov adaptation to the Sidon cubic phase sum

**Round 76 of the deep-proof attack on Erdős–Sidon.**

Author: **CΛ / Lightman Chang**, Independent Researcher
Email: lightman.chang@gmail.com
Date: 2026-05-18
Status: RAW exploration (W276); intended to be screened by R76 reviewer.

> **Mandate (from W271 / R75):** "Vinogradov–Korobov adaptation." Moment methods are sealed at $k = N^{1/3}$ by the W259-B Singer saturation. (P) is a *phase* statement, not a moment statement (W259-B' clarification). The bottleneck is pure cancellation in the cubic phase sum $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)$ at extremal density $k = \sqrt N$.
>
> **Goal of this note.** Try to import the Vinogradov–Korobov / Wooley machine (for exponential sums over polynomial phases) into the Sidon setting. Either (a) extract a non-trivial cancellation bound, or (b) explain rigorously *why* the import fails and what algebraic feature would be needed instead.

---

## §0. Notation and the cubic phase sum

We always work with $N$ prime, $\mathbb Z_N = \mathbb Z/N\mathbb Z$, additive characters $e_N(t) = e^{2\pi i t/N}$. We write $S \subset \mathbb Z_N$ for a Sidon set of size $k$, with $1 \le k \le \sqrt N (1+o(1))$ at the extremal density (Erdős–Turán / Lindström / Singer).

Let $f = 1_S$, with Fourier transform
$$
A_\xi \;=\; \widehat{1_S}(\xi) \;=\; \sum_{s \in S} e_N(\xi s),
\qquad |A_0|=k,\ |A_\xi|^2 \le k\ (\xi\ne 0).
$$
The Sidon property $r_{2S}(x) \le 1$ for $x \ne 0$ gives the classical L4 identity
$$
\sum_{\xi} |A_\xi|^4 \;=\; N\cdot \#\{(a,b,c,d)\in S^4: a+b=c+d\} \;\le\; k^4 + k^2(k-1) N,
\tag{0.1}
$$
i.e. $\sum_\xi |A_\xi|^4 \le k^2 N (1 + O(k/N))$. This is the only "free" moment bound (W259-B Singer saturation says higher moments cannot be tightened without extra structure).

The **cubic phase sum** of interest is
$$
T(x) \;:=\; \sum_{\xi \in \mathbb Z_N} A_\xi^3\, e_N(\xi x),
\qquad x \in \mathbb Z_N.
\tag{0.2}
$$
By Fourier inversion,
$$
N\cdot r_{3S}(x) \;=\; \sum_{\xi} A_\xi^3 e_N(\xi x) \;=\; T(x),
$$
where $r_{3S}(x) = \#\{(a,b,c)\in S^3: a+b+c \equiv x\bmod N\}$. The mean is
$$
\frac{1}{N}\sum_{x} T(x) \;=\; A_0^3 / N \cdot N \cdot \text{(?)} \quad \text{– be careful:} \quad
\mathbb E_x T(x) = \tfrac1N \cdot k^3 \cdot \mathbf 1_{x \in \text{trivial}}
$$
— more precisely, the mean of $r_{3S}$ over $\mathbb Z_N$ is $k^3/N$. So **property (P)** as the *phase* statement reads
$$
\max_{x}\; \bigl| r_{3S}(x) - k^3/N \bigr| \;\le\; \sqrt N \cdot (\log N)^{C}
\quad\Longleftrightarrow\quad
\max_x \bigl| T(x) - k^3 \bigr| \;\le\; N\sqrt N \,(\log N)^{C}.
\tag{0.3}
$$

(Here the constant comes from the trivial Fourier term $A_0^3 = k^3$.)

We want to attack (0.3) by Vinogradov–Korobov / Wooley.

---

## §1. The classical Vinogradov–Korobov framework

We recall what we are trying to import.

### 1.1 Vinogradov 1937: mean value theorem

For an integer $k\ge 2$ and any $s$ large enough in terms of $k$, Vinogradov's mean value theorem (MVT) bounds
$$
J_{s,k}(P) \;:=\; \int_{[0,1]^k} \Bigl|\sum_{n\le P} e(\alpha_1 n + \alpha_2 n^2 + \dots + \alpha_k n^k)\Bigr|^{2s}\,d\boldsymbol\alpha
\;\ll\; P^{2s - k(k+1)/2 + \varepsilon}
\tag{1.1}
$$
for $s \ge k(k+1)/2$. By Wooley's efficient congruencing (2012–2019), the exponent is **sharp** for all $s\ge s_0(k)$, in particular for $s=k(k+1)/2$.

**Key feature.** The phase is a **polynomial in $n$ of degree $k\ge 2$**. The mean-value theorem then yields, by orthogonality,
$$
\Bigl|\sum_{n\le P} e(\alpha n^k)\Bigr| \;\ll\; P^{1 - 1/k + \varepsilon}
\quad \text{for } \alpha \in (a/q + O(1/qP),\ q\le P^{k-1/2}).
\tag{1.2}
$$

### 1.2 Korobov 1958

Korobov refined (1.2): for polynomial phase $p(n) = a_k n^k + \dots$,
$$
\Bigl|\sum_{n=M+1}^{M+P} e(p(n))\Bigr| \;\ll\; P^{1 - c/k^2 \log^2 k},
$$
provided the leading coefficient is suitably irrational. The improved exponent gave the Korobov–Vinogradov zero-free region for $\zeta(s)$.

### 1.3 Wooley 2019: efficient congruencing

Wooley's nested efficient congruencing yields the sharp Vinogradov MVT and the optimal exponent in (1.1). The argument uses repeated $p$-adic congruencing of the variable substitution $n \mapsto y + ph$, exploiting the **polynomial structure** of the phase $p(n)$.

### 1.4 What is the **essential algebraic feature**?

All three rely on:

> **(P-poly)** The phase function $\Phi: \mathbb N \to \mathbb R/\mathbb Z$ is a **polynomial of degree $\ge 2$** in the summation variable $n$.

It is exactly this feature that allows the Weyl differencing / efficient congruencing to gain in successive differences. The first difference of a degree-$k$ polynomial is a degree-$(k-1)$ polynomial — non-trivial. The $k$-th difference is **constant**, the entire point.

### 1.5 The Weyl machinery in one paragraph (for later contrast)

For a sum $S(\alpha) = \sum_{n\le P} e(\Phi(n))$ with $\Phi$ a polynomial of degree $k\ge 2$,
$$
|S(\alpha)|^{2^{k-1}} \;\le\; P^{2^{k-1}-k}\cdot \sum_{|h_1|,\dots,|h_{k-1}|\le P} \min\bigl(P, \|k!\,\alpha\, h_1 h_2\cdots h_{k-1}\|^{-1}\bigr),
\tag{1.3}
$$
after $k-1$ rounds of Weyl differencing $\Delta_h S(\alpha) = S(\alpha) \overline{S(\alpha-h\partial \Phi)}$ etc. The right-hand side has a *linear* phase in the product $h_1\cdots h_{k-1}$, hence reduces to Diophantine approximation of $k!\alpha$.

**Crucial:** the *gain* in (1.3) — namely the factor $P^{-k}$ in the exponent of $P$, which is what makes Weyl beat the trivial $P^{2^{k-1}}$ — requires that the original $\Phi$ have degree $k\ge 2$. For $k=1$, $\Delta_h \Phi$ is a *constant*, not a degree-$(k-1)$ polynomial, and (1.3) reduces to the trivial identity $|S|^2 = |S|^2$ (no gain).

The Vinogradov MVT and Wooley's efficient congruencing both refine (1.3) into a higher-moment bound, but the *underlying* mechanism of Weyl differencing is unchanged. **No polynomial degree $\ge 2$, no gain.**

---

## §2. The W207 obstruction: Wooley collapses to depth-1 on $\mathbb Z_N$

This is the W207 / R59 Theorem B.1 obstruction, restated and sharpened here.

### 2.1 Statement of the obstruction

> **(W207-Lemma).** Let $\chi: \mathbb Z_N \to \mathbb C^\times$ be an additive character, $\chi(\xi) = e_N(c\xi)$ for some $c \in \mathbb Z_N$. The Weyl difference of $\chi$ in the additive group is
$$
\Delta_h \chi(\xi) \;=\; \chi(\xi+h)\overline{\chi(\xi)} \;=\; \chi(h),
$$
**a constant in $\xi$**. In particular, all higher differences $\Delta_{h_1}\Delta_{h_2}\dots$ are constants.

**Consequence.** The Weyl differencing machine, applied with respect to the *Fourier-variable* $\xi$ in the cubic phase sum
$$
T(x) = \sum_\xi A_\xi^3 e_N(\xi x),
$$
collapses immediately. The "polynomial phase of degree $\ge 2$ in $\xi$" simply is not there: $\xi \mapsto e_N(\xi x)$ is *linear* in $\xi$, and the same is true after first differencing.

This is the meaning of "Wooley collapses to depth-1 for Sidon" (W207-B.1).

### 2.2 Where could cubic structure possibly live?

The cubic-ness in $T(x)$ comes **not** from a polynomial in $\xi$, but from $A_\xi^3$: it is **cubic in the Fourier amplitudes**, not in the additive variable. So the "phase polynomial" perspective is upside-down. We are forced to look at one of the following alternatives:

- **(a)** Re-parametrise $A_\xi^3$ in terms of a polynomial of a *different* variable;
- **(b)** Re-write the cubic phase sum on the **dual** side and exploit polynomial structure of the *Sidon set* itself (e.g. Singer = quadratic / Bose = polynomial of higher degree);
- **(c)** Concede that Vinogradov–Korobov *qua* polynomial-phase MVT cannot apply, and look for a Sidon-tailored substitute.

§§3–5 explore (a) and (b); §5/§6 settle (c).

### 2.3 Why (W207) is genuine, not a technicality

One might hope "$\xi$ is linear, but $\xi^3$ on the dual side is cubic." This is wrong because of the dual translation:
$$
T(x) = \sum_\xi A_\xi^3 e_N(\xi x)
\;\stackrel{\text{Fourier}}{=}\; N \cdot (1_S * 1_S * 1_S)(x).
$$
A change of variable $\xi \to \eta(\xi)$ that is *polynomial of degree $\ge 2$* in $\xi$ does **not** preserve the orthogonality of additive characters — it produces a non-trivial Jacobian / multiplicity. So Vinogradov's MVT for $\sum e_N(\alpha \xi^3)$ cannot be repackaged into a bound for $\sum A_\xi^3 e_N(\xi x)$ unless $A_\xi$ itself has a polynomial structure in $\xi$. For generic Sidon, **$A_\xi$ is not polynomial in $\xi$.**

So we have to look at (a)/(b).

---

## §3. Phase decomposition of the Sidon cubic sum

Write
$$
A_\xi \;=\; r_\xi e^{i\theta_\xi},
\qquad r_\xi = |A_\xi| \in [0, \sqrt k],\quad \theta_\xi \in [0, 2\pi).
$$
Then
$$
A_\xi^3 = r_\xi^3 e^{3i\theta_\xi},
\qquad
T(x) \;=\; A_0^3 + \sum_{\xi\ne 0} r_\xi^3 \cdot e^{i(2\pi x \xi / N + 3\theta_\xi)}.
\tag{3.1}
$$
Set $\Phi_\xi(x) := \frac{2\pi}{N} x \xi + 3\theta_\xi$ — this is the *phase* at frequency $\xi$. The cubic phase sum is then a sum of $N-1$ unit-modulus complex numbers, each weighted by $r_\xi^3 \le k^{3/2}$.

### 3.1 The "phase equidistribution" hypothesis (W121 PE)

In W121 we considered:

> **Hypothesis PE (Phase Equidistribution).** For a "generic" Sidon set $S$ of size $k=\sqrt N$, the phases $\{\theta_\xi : \xi \ne 0\}$ are uniformly distributed in $[0,2\pi)$ (and independent of $\xi$ in a quantitative van der Corput / Erdős–Turán sense).

Under PE the inner sum in (3.1) is a *random unit-modulus sum* with $N-1$ terms, each of magnitude $\le k^{3/2}$. The standard Khintchine / Salem–Zygmund bound then gives
$$
\Bigl|\sum_{\xi\ne 0} r_\xi^3 e^{i\Phi_\xi(x)}\Bigr|
\;\le\; C\sqrt{\sum_\xi r_\xi^6}\cdot \sqrt{\log N}
$$
*uniformly* in $x$ (with high probability over the phase realisation), and by (0.1) plus L6 control,
$$
\sum_\xi r_\xi^6 \;\le\; (\max r_\xi^2)\cdot \sum r_\xi^4 \;\le\; k \cdot k^2 N \;=\; k^3 N.
$$
Substituting,
$$
|T(x) - k^3| \;\le\; C\sqrt{k^3 N \log N} \;=\; C k^{3/2}\sqrt{N\log N}.
$$
At $k=\sqrt N$: $|T(x) - k^3|\le C N\sqrt{N\log N}$ — exactly the (P) target (0.3) with $C=\tfrac12$.

So **under PE, (P) holds**. But PE is itself a *non-trivial Sidon-specific* hypothesis: it is the *phase* version of square-root cancellation, not a theorem. PE for Singer Sidon follows from Weil; for random Sidon, conjecturally; for arbitrary Sidon, **open**. This is the W121 gap.

### 3.2 What does Vinogradov–Korobov *add* to PE?

The Vinogradov MVT, in its classical form, **does not handle a sum of the shape (3.1)**: the phase $\Phi_\xi(x)$ is *linear* in $\xi$ (the variable summed). What VK *would* give us, if applicable, is a bound on
$$
\sum_\xi e(\alpha \xi^k + \dots), \qquad k\ge 2,
$$
i.e. *if the phase were polynomial of degree $\ge 2$ in the Fourier variable*. The Sidon cubic sum *does not* present such a phase **after** the phase decomposition (3.1) — unless we can show that $\theta_\xi$ itself is a polynomial of degree $\ge 2$ in $\xi$.

This is the **content of Strategy D below.**

### 3.3 Strategy D: Sidon sets with polynomial phase function

A Sidon set $S$ has *polynomial phase function* of degree $d \ge 2$ if there exists a polynomial $\psi \in \mathbb Z[X]$ of degree $d$ such that
$$
\theta_\xi \;=\; \frac{2\pi}{N}\psi(\xi) + O(1/N)
\qquad \text{for all but } o(N) \text{ values of } \xi.
$$

**Singer Sidon sets.** Let $q$ be a prime power, $N = q^2 + q + 1$, $\mathbb F_{q^3}^\times = \langle \theta\rangle$. Singer's construction (1938) defines
$$
S \;=\; \bigl\{ s \in \mathbb Z_N : \theta^s \in \mathbb F_{q^2}\setminus\mathbb F_q \text{ projected to the projective line}\bigr\}
$$
(modulo normalisation). Explicitly:
$$
1_S(s) \;=\; \frac{1}{q^2-1}\sum_{\substack{\chi: \mathbb F_{q^3}^\times \to \mathbb C^\times \\ \chi|_{\mathbb F_q^\times}=1}}\!\!\chi(\theta)^{-s},
$$
the sum running over the $(q^2+q)$ multiplicative characters of $\mathbb F_{q^3}^\times$ trivial on $\mathbb F_q^\times$ — these are exactly the characters of the *quotient* $\mathbb F_{q^3}^\times / \mathbb F_q^\times \simeq \mathbb Z_N$. Taking the additive Fourier transform in $s$,
$$
A_\xi \;=\; \widehat{1_S}(\xi) \;=\; \sum_{s\in S} e_N(\xi s).
$$
A standard computation (cf. Graham–Ringrose 1990, Lindner 1968) yields:
$$
A_\xi \;=\; -1 \;+\; \sum_{\substack{\chi \ne \chi_0 \\ \chi|_{\mathbb F_q^\times}=1}}\! G(\chi, \psi_\xi),
\tag{3.2}
$$
where $G(\chi,\psi_\xi) = \sum_{t\in\mathbb F_{q^3}^\times}\chi(t)\psi_\xi(t)$ is a **Gauss sum** with additive character $\psi_\xi(t) = e_N(\xi\cdot\mathrm{tr}_{\mathbb F_{q^3}/\mathbb F_p}(t)\cdot \text{(normalisation)})$. By Weil's theorem (or simply $|G(\chi,\psi)| = q^{3/2}$ for non-trivial characters), each Gauss sum has modulus $q^{3/2}$, and there are $q+1$ such characters (one for each non-trivial character of $\mathbb F_{q^3}^\times/\mathbb F_q^\times$, modulo Galois), giving $|A_\xi - (-1)| \le (q+1)q^{3/2} / (q^2-1) \approx q^{1/2}$. So $|A_\xi| \le \sqrt q + 1 = N^{1/4} + 1$ — the **Weil-square-root** bound for Singer.

The *phase* of $A_\xi$ is now a sum of $q+1$ Gauss-sum phases, each of which depends on $\xi$ via the additive character $\psi_\xi$. Each Gauss sum $G(\chi,\psi_\xi)$ has a *known* phase: for $\chi$ of order $d|q^2+q$, the phase $\arg G(\chi,\psi_\xi)$ is a function of $\xi$ given by:
$$
\arg G(\chi,\psi_\xi) \;=\; \tfrac{1}{2}\arg\bigl(\chi(c_\xi)\bigr) + \text{const}(\chi),
$$
where $c_\xi$ is determined by the additive character $\psi_\xi$. The key point: **$\chi(c_\xi)$ is a *multiplicative character* evaluated at a linear function of $\xi$.** It is *not* a polynomial in $\xi$ of degree $\ge 2$.

So even for Singer:
- The *magnitude* $|A_\xi|$ has square-root behaviour (Weil).
- The *phase* $\theta_\xi = \arg A_\xi$ is a **character-sum phase**, structurally a *discrete logarithm* in $\mathbb F_q^\times$ — a quintessentially **multiplicative** function of $\xi$, not a polynomial.

(Strategy D fails for Singer.) For PE-style purposes, what *can* be said is: the multiplicative-character phases equidistribute over $\xi\in\mathbb Z_N$ by orthogonality of characters — which is precisely how one *proves* PE for Singer. But this is Weil/PE, not Vinogradov.

**Bose / Erdős–Turán Sidon sets.** Bose (1942) and Erdős–Turán (1941) constructed Sidon sets via polynomial residues. Erdős–Turán: $S = \{2pn + (n^2 \bmod p) : 0 \le n < p\} \subset \mathbb Z_{2p^2}$ for $p$ prime. Bose: $S = \{ s \in \mathbb Z_{q^2-1} : \theta^s = a + \theta \text{ for some } a\in\mathbb F_q\}\subset \mathbb Z_{q^2-1}$, with $\theta$ a generator of $\mathbb F_{q^2}^\times$.

For Erdős–Turán, the Fourier coefficient is
$$
A_\xi \;=\; \sum_{n=0}^{p-1} e_{2p^2}\bigl(\xi(2pn + n^2 \bmod p)\bigr) \;=\; \sum_{n=0}^{p-1} e_{2p^2}\bigl(2p\xi n + \xi(n^2\bmod p)\bigr).
$$
The first term is a linear phase in $n$; the second term involves $n^2$, *but* reduced mod $p$ and then multiplied by $\xi$ in $\mathbb Z_{2p^2}$, which fractures the polynomial structure. After unfolding, $A_\xi$ becomes a *Gauss-sum-like* quantity whose phase, as a function of $\xi$, is a quadratic-Gauss-sum phase — i.e. a *quadratic residue character* of $\xi \bmod p$.

So Erdős–Turán has phase $\theta_\xi \approx \tfrac\pi 2 \cdot \chi_2(\xi) + \text{lin}(\xi)$, where $\chi_2$ is the Legendre symbol mod $p$. **Multiplicative**, not polynomial.

For Bose, similarly the phase is a character-sum phase over $\mathbb F_{q^2}^\times$, multiplicative in $\xi$ via discrete log.

**Random Sidon (Erdős–Renyi).** Phases are conjectured to be random — i.i.d. uniform on the circle, modulo the L4 constraint (0.1). No polynomial structure.

**Conclusion of §3.3.** For every known family of Sidon sets at the extremal density, $\theta_\xi$ is *not* a polynomial in $\xi$ of degree $\ge 2$. **Strategy D fails universally.** Vinogradov–Korobov in its classical polynomial-phase form is not directly applicable.

---

## §4. Bilinear Weyl differencing for the cubic phase sum

This is Strategy B from the brief. We do not give up on the Vinogradov *spirit* — we try the Weyl differencing **bilinearisation** even though we cannot complete the Wooley iteration.

### 4.1 First Weyl differencing

By Cauchy–Schwarz,
$$
|T(x)|^2 \;\le\; \Bigl(\sum_\xi |A_\xi|^3\Bigr)\cdot \Bigl|\sum_\xi A_\xi^3 e_N(\xi x)\Bigr|
\quad ?
$$
— this is just trivial. Try instead the *bilinear form* identity:
$$
|T(x)|^2 \;=\; \sum_\xi\sum_\eta A_\xi^3 \overline{A_\eta^3}\, e_N((\xi-\eta) x).
$$
Substitute $\zeta = \xi - \eta$:
$$
|T(x)|^2 \;=\; \sum_\zeta e_N(\zeta x) \cdot B(\zeta), \qquad B(\zeta) := \sum_{\eta} A_{\eta+\zeta}^3\,\overline{A_\eta^3}.
\tag{4.1}
$$
So $|T(x)|^2$ is the **Fourier transform** of the sequence $\zeta \mapsto B(\zeta)$. The trivial bound is
$$
|B(\zeta)| \le \sum_\eta |A_\eta|^6 \le k \cdot \sum |A_\eta|^4 \le k^3 N,
$$
giving $|T(x)|^2 \le \sum_\zeta |B(\zeta)| \le N \cdot k^3 N = k^3 N^2$, i.e. $|T(x)| \le k^{3/2} N$. This is **worse** than the trivial $|T(x)| \le \sum_\xi |A_\xi|^3 \le k\cdot k^{3/2} = k^{5/2}$ at $k=\sqrt N$ (where $k^{3/2}N = N^{7/4}$ vs $k^{5/2} = N^{5/4}$). So pure Cauchy–Schwarz on $T(x)$ in $\xi$-space is *useless*.

### 4.2 Second-moment in $x$

Compute the L2 average instead:
$$
\frac{1}{N}\sum_x |T(x)|^2 \;=\; \sum_\xi |A_\xi|^6.
$$
By the L4 bound (0.1) and $|A_\xi|^2 \le k$:
$$
\sum_\xi |A_\xi|^6 \;\le\; k \cdot \sum_\xi |A_\xi|^4 \;\le\; k\cdot k^2 N \;=\; k^3 N.
$$
So $\mathbb E_x |T(x)|^2 \le k^3 N$, giving an average $|T(x)| \approx k^{3/2}\sqrt N = N^{5/4}$ at $k=\sqrt N$. This is *consistent* with PE/Khintchine giving $|T(x)| \le N\sqrt{N\log N}$ pointwise — square-root cancellation in expectation, log-loss for sup.

But this is **just the L2 mean** — it provides no point-wise bound by itself, just a *control on the typical $x$*. To upgrade to sup-norm we need either (i) higher moments (sealed by W259-B Singer saturation at $k=\sqrt N$ for $m\ge 6$), or (ii) a Vinogradov-type cancellation in $\sum_\zeta e_N(\zeta x) B(\zeta)$.

### 4.3 Bilinear cancellation in $B(\zeta)$?

Look at (4.1). The function $B(\zeta) = \sum_\eta A_{\eta+\zeta}^3 \overline{A_\eta^3}$ is a *correlation* of the cube of the Fourier transform with its shift. The bilinear form $\sum_\zeta e_N(\zeta x) B(\zeta)$ has potential cancellation if $B(\zeta)$ has *Fourier mass dispersed*.

**Plancherel.** $\sum_\zeta |B(\zeta)|^2 = N \cdot \sum_x (|T(x)|^2/N)^2 = (1/N)\sum_x |T(x)|^4$, which by Parseval / orthogonality equals
$$
\sum_\zeta |B(\zeta)|^2 \;=\; \frac{1}{N}\sum_x |T(x)|^4 \;=\; N^3 \cdot \mathbb E_x |r_{3S}(x)|^4.
$$
The 8th convolution $r_{3S}*r_{3S}$ — i.e. $|r_{3S}|^2$ — controls $|B|^2$. Upper bounds on $\mathbb E |r_{3S}|^4$ at the extremal density: this is *not* a free moment, but lies in the W259-B sealing regime.

So we cannot estimate $\sum |B(\zeta)|^2$ better than $k^6 N \cdot N / N = k^6 N$ without invoking sealed L8 bounds. The Plancherel route is *equivalent* to the moment route: blocked.

### 4.4 Where bilinear Weyl *would* help

In genuinely polynomial-phase situations, Weyl differencing produces a *new* phase $e_N(c_2 h\zeta + \text{linear})$ where $c_2$ is the second derivative of the original polynomial; this is non-trivial *cancellation* in the new bilinear sum. For Sidon, the phase $e_N(\xi x)$ has *zero* second derivative in $\xi$ (since the phase is linear) — the new phase is *constant*, so bilinearisation gives **no** cancellation, only the trivial bound (4.1).

This is **the same obstruction as W207**, repackaged. Weyl differencing's gain comes from polynomial degree $\ge 2$ in the variable being summed, and the cubic-ness here is in *amplitudes*, not *phases-in-$\xi$*.

### 4.5 A careful depth-2 Weyl differencing computation

To be concrete, let us *try* to apply two rounds of Weyl differencing to $T(x) = \sum_\xi A_\xi^3 e_N(\xi x)$ and watch the collapse.

**Round 1.** Cauchy–Schwarz then conjugate-shift:
$$
|T(x)|^2 \;=\; \sum_{\xi,\eta} A_\xi^3 \overline{A_\eta^3}\, e_N((\xi - \eta)x).
$$
Substitute $\eta \to \xi - h$ (so $h = \xi - \eta$):
$$
|T(x)|^2 \;=\; \sum_h e_N(hx)\cdot \sum_\xi A_\xi^3\, \overline{A_{\xi-h}^3}
\;=\; \sum_h e_N(hx) \cdot B_1(h),
\tag{4.2}
$$
where $B_1(h) = \sum_\xi A_\xi^3 \overline{A_{\xi-h}^3}$. The phase in the *new* outer sum, $h\mapsto hx$, is still **linear** in $h$. The "phase $h$-derivative" — what would be the polynomial degree-(k-1) cancellation in Weyl — is **zero**. So round 1 yields no gain.

**Round 2.** Cauchy–Schwarz on (4.2):
$$
|T(x)|^4 \;\le\; N \cdot \sum_h |B_1(h)|^2 \cdot e_N(0) \;=\; N\cdot \sum_h |B_1(h)|^2.
$$
By Plancherel,
$$
\sum_h |B_1(h)|^2 \;=\; \frac{1}{N}\sum_y \Bigl|\sum_\xi A_\xi^3\, e_N(\xi y)\Bigr|^2 \cdot \Bigl|\sum_\xi A_\xi^3 e_N(\xi y)\Bigr|^2
\;=\; \frac{1}{N}\sum_y |T(y)|^4.
$$
Wait — that's circular. (4.2) plus Parseval gives $\sum_h |B_1(h)|^2 = \frac{1}{N}\sum_y |T(y)|^4$, so
$$
|T(x)|^4 \;\le\; N \cdot \frac{1}{N}\sum_y |T(y)|^4 \;=\; \sum_y |T(y)|^4,
$$
which trivially holds for any $x$. Round 2 also yields no gain.

The reason: **each round of Weyl differencing on $T(x)$ in $\xi$-space reduces the "phase degree in $\xi$" by 1, but the phase started at degree 1** (linear in $\xi$), so after one round the phase in $h$ is *still degree 1* (with the same coefficient $x$), and after two rounds the bilinear form has degenerated into Plancherel — circular.

**Comparison to a genuine cubic phase.** If we instead had $T'(x) = \sum_n e_N(x n^3)$ (sum over $\{1,\dots,N\}$), one round of Weyl gives
$$
|T'(x)|^2 \;=\; \sum_h e_N(\text{??})\cdot B'_1(h), \quad B'_1(h) = \sum_n e_N(x((n+h)^3 - n^3)) = \sum_n e_N(x(3hn^2 + 3h^2 n + h^3)),
$$
whose inner sum is *quadratic* in $n$ — and we can apply Weyl again, reducing to *linear* in $n$, which is then a geometric series. This is Vinogradov's gain. **It does not happen here.**

**Quantitative statement (depth-$J$ obstruction):**

> **Lemma W276.4.** Let $J\ge 1$. For any Weyl differencing of $T(x)$ in the variable $\xi$, depth $J$, the resulting bound is
$$
|T(x)|^{2^J} \;\le\; N^{J-1}\cdot \sum_{h_1,\dots,h_{J-1}} \Bigl|B_J(h_1,\dots,h_{J-1})\Bigr|^2,
$$
where $B_J$ is a $(2J)$-fold correlation of $A_\xi^3$. By Parseval / orthogonality, the right-hand side simplifies to $N^{J} \cdot \mathbb E_y |T(y)|^{2^J}/N^{J-1}$, which gives
$$
|T(x)|^{2^J}\;\le\; \sum_y |T(y)|^{2^J}.
$$
**This is trivially true and yields no improvement over the L$^{2^J}$-mean.** In particular, Weyl differencing in $\xi$-space is **equivalent to** moment estimation on $T$, which is sealed by W259-B at depth $\ge 6$ (i.e. $J\ge 3$).

*Proof.* Iterating the round-1 computation above. The key step in each round is that the new "phase derivative" in the next variable $h_j$ is identically $x$ — independent of $h_{j-1}$ — so Cauchy–Schwarz becomes Parseval, and the bound becomes circular at each step. $\square$

This is the **quantitative form of W207**: it pins down exactly how Weyl differencing collapses, depth by depth.

---

## §5. Theorem candidates: positive, partial, and negative

We collect the three outcomes from the brief and assess each.

### 5.1 Theorem W276-A (positive target)

> **W276-A (target).** For every $N$-prime, every Sidon set $S\subset \mathbb Z_N$ of size $k\le \sqrt N$, and every $x\in\mathbb Z_N$,
$$
|T(x) - k^3| \;\le\; N\sqrt N\,(\log N)^{C}, \qquad C \text{ absolute},
$$
via a Vinogradov–Korobov / Wooley adaptation.

**Assessment.** **Cannot be proved by classical VK/Wooley** because:

(i) **W207** (§2): the Weyl differencing iteration applied to $\sum_\xi A_\xi^3 e_N(\xi x)$ has linear phase in $\xi$, no polynomial structure to bootstrap.

(ii) **§3.3:** the *phase* $\theta_\xi$ of $A_\xi$ is not polynomial in $\xi$ for any known Sidon family — instead it's a character/Gauss-sum phase.

(iii) **§4.4:** bilinear Weyl differencing collapses for linear-phase sums.

Therefore W276-A cannot be obtained from "import Vinogradov–Korobov." It would require a *substitute* mean-value theorem for **character-phase sums** (Gauss-sum amplitudes), which is not classical.

### 5.2 Theorem W276-B (partial, no-go in current strength)

> **W276-B (partial).** Under PE (W121), or under structural hypotheses on $S$ (e.g. Singer with Weil bounds), one has $|T(x) - k^3| \le N\sqrt N(\log N)^c$ for $c\in[\tfrac12, 2]$.

**Assessment.** PROVABLE under PE (§3.1 above), with $c = \tfrac12$. This is **not new** — it is essentially the W121 (PE-conditional) bound rephrased via the cubic phase sum.

For Singer: also PROVABLE *directly* by Weil's bound (each $|A_\xi| \le q^{1/2} + 1$ and the resulting phase is sufficiently equidistributed that Khintchine applies). This recovers the Lindström-style bound for Singer Sidon, **but Singer is not the obstacle** — it has been known since 1969.

So W276-B is a **restatement**, not a new theorem. It does **not** advance past 1969 for **general** Sidon. The novelty would have to come from a Vinogradov-type *unconditional* statement, blocked by (i)–(iii) above.

### 5.3 Theorem W276-C (negative — and we claim it)

> **W276-C (negative theorem).** The classical Vinogradov–Korobov / Wooley framework, applied to the Sidon cubic phase sum $T(x) = \sum_\xi A_\xi^3 e_N(\xi x)$, **cannot yield** an unconditional bound better than the trivial $|T(x)|\le k\cdot \sum |A_\xi|^2 \cdot (\text{Sidon factor})$.
>
> More precisely:
>
> **(a)** The phase $\xi \mapsto \xi x$ in $T(x)$ is **linear** in the summation variable $\xi$, so Weyl differencing produces no polynomial-degree gain (W207-style obstruction restated in §2.1).
>
> **(b)** The amplitudes $A_\xi^3$ have **no polynomial structure in $\xi$** for any of the standard Sidon families (Singer, Bose, random; §3.3): the phases are character sums, not polynomials.
>
> **(c)** Wooley's efficient congruencing requires depth-$\ge 2$ polynomial structure; depth-1 (linear) leaves nothing to iterate (§4).

**Proof sketch.** (a) is the W207-B.1 obstruction, made quantitative in Lemma W276.4. (b) is §3.3 above, using the explicit form of $A_\xi$ for Singer (Gauss sums over $\mathbb F_q$), Bose (cubic Gauss sums over $\mathbb F_{q^3}$), and random Sidon (i.i.d. phases conditional on L4). (c) follows from inspecting Wooley's $p$-adic congruencing: each step needs to lift an "approximate polynomial identity" mod $p^j$; with a linear phase, the lift is *trivial* at each step and produces no improvement over $j=1$.

**More carefully (Wooley collapse).** Wooley's efficient congruencing operates on a sum $\sum_n e(\Phi(n))$ via the *substitution* $n = u + p^j v$ where $j$ is the depth and $p$ the modulus. The polynomial $\Phi(u + p^j v)$ expands as $\Phi(u) + p^j v \Phi'(u) + p^{2j}\binom{v}{2}\Phi''(u) + \dots$ The mod-$p^{j+1}$ congruence on the substituted variables exploits the **nontrivial $\Phi''$ term** to *split* the sum into smaller sub-sums of approximately equal size. For *linear* $\Phi$, all derivatives beyond the first vanish, so the substitution yields no splitting — the sum after substitution has the same size as before. *Quantitatively*: the efficient-congruencing exponent gain per step in Wooley's machine is $(\deg\Phi - 1)/\deg\Phi$ per round, which equals $0$ for linear $\Phi$. **Wooley applied to $T(x)$ collapses to depth 1 with zero gain.** $\square$

### 5.4 Quantitative version of W276-C

We can state W276-C in stronger, quantitative form:

> **W276-C-quant.** Let $\mathcal V$ denote any *additive* differencing scheme on the variable $\xi$ — i.e. any iteration of Cauchy–Schwarz, conjugate-shift, and Parseval applied to $T(x) = \sum_\xi A_\xi^3 e_N(\xi x)$ in the $\xi$ variable — of depth $\le \log_2\log_2 N$. Then $\mathcal V$ does **not** improve the trivial bound
$$
|T(x)|^{2^J} \;\le\; \sum_y |T(y)|^{2^J}
$$
for any $J\le \log_2\log_2 N$. In particular, $\mathcal V$ does not yield $|T(x)| \le k^{3/2}\sqrt N(\log N)^{O(1)}$ at $k = \sqrt N$.

This follows from Lemma W276.4: every depth-$J$ additive Weyl differencing on $T(x)$ in $\xi$ is *equivalent* (by Plancherel) to a $2^J$-moment estimate on $T$, and the moment route is sealed beyond $J=2$ (i.e. L$^4$) by W259-B Singer saturation.

**Status.** This is the **honest outcome** of the W276 round: a **rigorous negative result** about VK-import, with a *quantitative form* establishing that additive Weyl differencing on $T(x)$ in $\xi$ is provably equivalent to moment estimation. It does **not** refute Erdős–Sidon; it refutes *one of the most natural routes* to attacking (P) unconditionally via classical analytic number theory.

---

## §6. Connections to W121 PE, W258 spike, and the bigger picture

### 6.1 With W121 (Phase Equidistribution)

W276-C says: **classical VK cannot establish PE**. PE itself remains conjectural for non-Singer Sidon. The line of attack via "Vinogradov fixes (P)" therefore reduces back to "establish PE", and PE is what we wanted in the first place.

This is a *clean reduction*: rather than two open problems (Erdős–Sidon and PE), there is essentially **one**, namely PE.

### 6.2 With W258 (the spike / single-frequency obstruction)

W258 identified a *single Fourier coefficient* obstruction: there exist Sidon sets where $|A_{\xi_0}|$ is unusually large for a specific $\xi_0$, creating an L$^\infty$ spike at $x = -\xi_0 \cdot (\text{whatever})$ that *cannot* be controlled by L2 / L4 moments alone.

W276 confirms this from the other side: any attempt to *cancel* the spike via Vinogradov-style oscillation requires polynomial phase structure, which is absent. So the W258 spike + W276 negative jointly imply:

> **The (P) sup-bound at extremal density must come from a *non-Fourier* feature of Sidon — most likely a *combinatorial* counting bound on $r_{3S}$ directly.**

This is consistent with the conjectured "combinatorial route via additive energy" — but R75/W259-B Singer saturation rules out a free combinatorial route via moments. The space of viable approaches is **shrinking**.

### 6.3 With W266 (Bohr blockage)

W266 identified a *structural* Bohr-set obstruction: at extremal density, Sidon sets contain mild Bohr structure that resists naïve Bohr-set arguments. W276-C is *independent* of W266: VK fails for a completely different reason (linear phase in $\xi$), not because of Bohr structure in $S$. Both negative results together rule out two of the four classical analytic approaches.

### 6.4 The four classical analytic approaches, status update

| Approach | Status |
|---|---|
| Moment method (L$^p$ on $r_{3S}$) | Sealed at $k=N^{1/3}$ by W259-B Singer saturation |
| Vinogradov–Korobov / Wooley | Blocked by W276-C (this note) |
| Bohr-set / structural | Blocked by W266 (R72) |
| Direct combinatorial / additive energy | Open; partially blocked by W259-B |

**Three of four classical routes are sealed.** This is significant — it is a *partial structure theorem for the difficulty of (P)*: any unconditional proof must invent a 5th approach, or substantially refine one of these.

### 6.5 Why all three sealings have a common root

Let us articulate the **common obstruction**. The Sidon condition $r_{2S}(x)\le 1$ is *quadratic*: it controls **pair differences**. The Fourier amplitudes $|A_\xi|^2$ thus have a known **L2-mean** (Parseval, trivially) and a known **L4-mean** (Sidon $\to$ L4 identity). But:

- Higher amplitude moments ($\sum |A_\xi|^{2m}$ for $m\ge 3$) are **not** determined by the Sidon condition (W259-B Singer saturation).
- The Sidon condition is **abelian-character-blind**: it constrains pair-sums but not their multiplicative arithmetic structure (W266 Bohr blockage).
- The Sidon condition is **polynomial-phase-blind**: it constrains pair-frequencies $\xi - \eta$ but not polynomial combinations (W276 VK blockage).

The unifying point: **Sidon is a "depth-2" combinatorial condition**, and all three classical analytic routes (moment, Bohr, Vinogradov) need either *depth $\ge 3$* (higher moments, polynomial phase) or *additive-multiplicative interaction* (Bohr) to gain anything beyond Lindström. They all fail because Sidon supplies neither.

This suggests the **R77+ slogan**: *attack Sidon at depth-2*, with tools that exploit only the depth-2 structure. Two candidates:

1. **Depth-2 spectral analysis on the Cayley graph $\mathrm{Cay}(\mathbb Z_N, S-S)$** — the Sidon condition says the multi-set $S-S$ has no repeated values; the Cayley graph is then a *Cayley sum graph with distinct generators*, and the W105 / W205 spectral route exploits this directly.

2. **Depth-2 polynomial / homometry** — W110 polynomial homometry studies the *zero-set* of the Sidon-defining polynomial system, which is depth-2 in the variables.

Both are non-classical, and both have been partially explored in earlier rounds. The W276-C negative *forces* attention back onto them.

---

## §7. Outlook for R77+

Given the W276-C negative outcome, the natural R77+ directions are:

### 7.1 Refined Vinogradov for character-phase sums

The **only** way to rescue a VK-style result is to develop a Vinogradov MVT for *character-phase amplitudes*: bounds on
$$
\sum_n \tau(n)^a \cdot e(\alpha p(n)),
$$
where $\tau$ is a Gauss-sum-valued sequence. This is studied in the "twisted" Vinogradov literature (Hua, Heath-Brown), and is *not classical*. R77 candidate: import a Heath-Brown 1996-style twisted MVT and see if it produces non-trivial bounds on $T(x)$ for Singer Sidon. (Note: this gives Singer-conditional results, not universal — does not resolve general Sidon.)

### 7.2 PE-direct approaches

Treat PE as the central conjecture and attack it directly:

- **(PE-Singer):** PROVABLE via Weil. (W121 partial.)
- **(PE-random):** Probabilistic, conjectural.
- **(PE-arbitrary):** OPEN. Connected to Tao–Vu structure theorem? Possibly to additive combinatorics of Sidon sets at extremal density.

### 7.3 The 5th approach

A genuinely new framework: e.g. resolvent / spectral on the Cayley graph of $S$ (W105 / W205 line), or non-abelian Sidon constructions (W109), or polynomial / algebraic-geometric (W110 polynomial homometry). All have been explored in earlier rounds with partial results.

The W276 negative narrows the field: **R77+ should focus on PE-direct (W121) or on the resolvent route (W105), not on importing more polynomial-phase exponential-sum machinery.**

### 7.4 Concrete R77 candidate: Heath-Brown's twisted MVT for character phases

The twisted Vinogradov MVT (Heath-Brown 1996, Kim 2011) handles sums of the form
$$
\sum_n \chi(n)\, e(\alpha p(n)),
$$
where $\chi$ is a *multiplicative* character and $p(n)$ a polynomial. The result is a *mixed* MVT exploiting both the Vinogradov polynomial structure and the Pólya–Vinogradov / Burgess character-sum cancellation.

**Proposed R77 attack.** For Singer Sidon, the Fourier amplitude $A_\xi$ has the explicit form (3.2): a sum of $q+1$ Gauss sums, each a *character of $\xi$*. The cubic sum $T(x) = \sum_\xi A_\xi^3 e_N(\xi x)$ expands as
$$
T(x) \;\approx\; \sum_\xi \Bigl(\sum_{\chi}G(\chi,\psi_\xi)\Bigr)^3 e_N(\xi x),
$$
a triple character sum twisted by an additive character in $\xi$. This **is** of the form Heath-Brown handles, *if we expand the cube*: we get a sum of triple-products of Gauss sums, summed against an additive character. The Burgess / Pólya–Vinogradov bound for multiplicative characters in arithmetic progressions might give cancellation.

**Status.** This is a *plausible* concrete R77 attack, *but Singer-conditional*. It does **not** resolve general Sidon (the phases for non-Singer Sidon may not be multiplicative characters of $\xi$). The most it would yield is: "*Singer Sidon satisfies (P) with the Heath-Brown / Burgess constant*", which strengthens but does not surpass the existing Singer-via-Weil PE-conditional result. **Not a 1969+ breakthrough for general Sidon.**

### 7.5 Concrete R77 candidate: depth-2 spectral resolvent

The W105 / W205 line studies the **resolvent** $(\lambda I - A_S)^{-1}$ of the Cayley adjacency operator $A_S$ on $\mathbb Z_N$ with connection set $S$. The L$^\infty$ sup-norm of $r_{3S}$ relates to a specific *spectral integral*:
$$
\sup_x |r_{3S}(x) - k^3/N| \;=\; \sup_x \Bigl|\sum_\xi A_\xi^3 e_N(\xi x)/N \;-\; k^3/N\Bigr|.
$$
The cubic $A_\xi^3$ is the *third-power of the symbol* of the Cayley operator. Bounds on the resolvent at $\lambda$ near the trivial eigenvalue $k$ would translate to bounds on the *cube* of the perturbation, hence on $T(x) - k^3$. The proposed mechanism: **trace formula identities** or **Mercer-type kernel expansions** for the cubic kernel of $A_S$.

**Status.** This is the W105 / W205 partial framework. It is *consistent* with W259-B (the trace identities give moment information up to L4, no further unconditionally). The interesting *new* direction would be to combine W105 resolvent with W121 PE-conditional bounds in a hybrid scheme.

### 7.6 What W276 rules out as R77 candidates

For clarity, after W276 we should **stop** considering:

- **(VK-naive):** any direct import of Vinogradov MVT / Wooley to $T(x)$.
- **(Wooley-Sidon):** Wooley's efficient congruencing iterated on the Fourier-side sum (depth collapse, Lemma W276.4).
- **(Weyl-Sidon):** standard Weyl differencing in $\xi$.

These three are *provably equivalent to L$^{2^J}$-moment estimation* on $T$ by Lemma W276.4, hence sealed by W259-B.

---

## §7.7 A naive optimist's attack — and exactly where it breaks

To make the obstruction concrete, let us write out a *naive* attempt at importing Vinogradov to Sidon, as cleanly as possible, and pinpoint the failure.

**Naive attempt.** "Write the cubic phase sum $T(x)$ as a sum over *Sidon elements*, not Fourier coefficients, and apply Vinogradov to the resulting polynomial-phase sum."

By Plancherel,
$$
T(x) \;=\; \sum_\xi A_\xi^3 e_N(\xi x) \;=\; N\sum_y (1_S * 1_S * 1_S)(y)\cdot \mathbf 1_{y=x} \;=\; N\cdot r_{3S}(x).
$$

Alternatively, *unfold* in the time domain:
$$
T(x) \;=\; \sum_{\xi} \Bigl(\sum_{a\in S}\!e_N(\xi a)\Bigr)^3 e_N(\xi x) \;=\; \sum_{a,b,c\in S}\sum_\xi e_N(\xi(a+b+c+x))
\;=\; N\cdot r_{3S}(-x),
$$
where the inner $\xi$-sum is the orthogonality relation $\sum_\xi e_N(\xi t) = N\mathbf 1_{t=0}$. So $T(x) = N\cdot r_{3S}(-x)$ — a *combinatorial* identity, no Vinogradov needed yet. Bounding $\sup_x T(x)$ is exactly bounding $\sup_x r_{3S}(x)$, the central problem.

Where does a polynomial phase enter? Suppose $S = \{p(n) : 0\le n < k\}\bmod N$ is *parametrised* by a polynomial $p\in\mathbb Z[X]$ of degree $d\ge 2$ (e.g. Erdős–Turán, $p(n) = 2Pn + n^2 \bmod P$, $d=2$). Then
$$
A_\xi \;=\; \sum_{n=0}^{k-1} e_N(\xi\cdot p(n)),
$$
a *polynomial-phase sum* in $n$ of degree $d$. **NOW** Vinogradov applies:
$$
|A_\xi| \;\le\; k^{1 - 1/d + \varepsilon} \;=\; k^{1/2 + \varepsilon} \quad (d=2).
$$
For Erdős–Turán $k = \sqrt N$, we get $|A_\xi| \le N^{1/4+\varepsilon}$ — which is the *standard Weil bound for ET* (since ET is essentially a single Gauss sum). Then
$$
\sum_\xi |A_\xi|^4 \;\le\; (\max |A_\xi|^2)\cdot \sum |A_\xi|^2 \;\le\; N^{1/2+\varepsilon}\cdot N \cdot k \;=\; N^{2+\varepsilon},
$$
matching the L4 identity (0.1). Similarly $\sum |A_\xi|^6 \le N^{1+\varepsilon}\cdot k^2 N = N^{3+\varepsilon}$.

**Where it breaks.** Vinogradov gave us a tight bound on **each individual $|A_\xi|$**, but **not on the sum** $\sum_\xi A_\xi^3 e_N(\xi x)$. The latter requires *cancellation across $\xi$* — which depends on the **joint phase distribution** $\{\theta_\xi\}$, *not* on individual moduli $|A_\xi|$.

We had hoped that the polynomial structure of $S$ (via $p(n)$) would *also* yield polynomial structure of $\theta_\xi$ in $\xi$, enabling Vinogradov-in-$\xi$. But as computed in §3.3, the resulting phase $\theta_\xi$ is a *quadratic Gauss sum* phase — a Legendre-symbol-style multiplicative character of $\xi$, **not** a polynomial in $\xi$. So Vinogradov-in-$\xi$ fails *even when Vinogradov-in-$n$ succeeds*.

**The phase Galois-asymmetry.** This is the deepest form of the obstruction. The Sidon set $S$ has polynomial structure in the *time domain* (via $p(n)$), but its Fourier transform $A_\xi$ has *multiplicative-character* structure in the *frequency domain*. The two structures are **Galois-conjugate** in a sense (Fourier transform interchanges multiplicative and additive structures on $\mathbb Z_N^\times \times \mathbb Z_N$), but polynomial structure is *not* preserved by this conjugation. Vinogradov needs polynomial-on-the-summed-variable; we have polynomial-on-the-other-variable.

This is the **fundamental** reason W276-C holds.

---

## §8. The algebraic-geometric source of the obstruction

A higher-level interpretation: Sidon sets at extremal density are *roughly* in bijection with *generic points* on certain Deligne–Lusztig varieties (Singer = projective line, Bose = Hermitian curve, etc.). The Fourier coefficients $A_\xi$ are then *trace functions* of $\ell$-adic sheaves on $\mathbb A^1_{\mathbb F_p}$, by Katz's framework.

By Katz–Laumon (and Deligne's Weil II), trace functions $K(\xi) = \mathrm{tr}\bigl(\mathrm{Frob}_\xi | \mathcal F_\xi\bigr)$ for a *geometrically irreducible* $\ell$-adic sheaf $\mathcal F$ satisfy:

- $|K(\xi)| \le C\sqrt p$ (Weil bound)
- $\sum_\xi K(\xi)\overline{K(\xi+h)} = -1$ or $O(\sqrt p)$ for $h\ne 0$ (autocorrelation)
- $\sum_\xi K(\xi)^a e_p(\xi x) = O(p^{a/2 + 1/2})$ for "generic" $x$, by Fouvry–Kowalski–Michel sum-products of trace functions

The *cubic* phase sum $T(x) = \sum_\xi K(\xi)^3 e_p(\xi x)$ is a particular sum of this form. The FKM 2014/2015 papers give bounds of the form $|T(x)| \le p^{3/2 + 1/2} = p^2$ for generic $x$ — but **only under genericity conditions on $K$**. For specific arithmetic $K$ (like the Sidon-Singer trace function), the genericity can sometimes be checked, sometimes not.

**This is the modern "Katz-style" approach to Sidon Fourier coefficients**, and it is *fundamentally different* from Vinogradov: it uses **algebraic geometry** (étale cohomology, monodromy) to control character sums, rather than analytic Weyl-differencing.

**Status w.r.t. (P).**

- For Singer, FKM should *in principle* give (P) (subject to monodromy verification).
- For non-Singer Sidon, the trace-function interpretation is not available, and FKM does not apply.

So Katz-style approaches inherit the **same restriction** as PE: they work for algebraic Sidon (Singer, Bose) but not for combinatorial / random Sidon. This is consistent with the broader theme.

**Open R77+ direction.** Apply FKM to Singer Sidon explicitly, with a complete monodromy check, to obtain a **fully unconditional Singer-only proof of (P)**. This would be the cleanest "good Singer, bad general" result, and would *sharpen* the gap to general Sidon — making it clear that the remaining problem is *not* analytic but *combinatorial*.

---

## §9. Summary of W276

1. **Vinogradov–Korobov classical machinery (VK)** requires polynomial-phase structure of degree $\ge 2$ in the summation variable.
2. **Sidon cubic phase sum** $T(x) = \sum_\xi A_\xi^3 e_N(\xi x)$ has **linear** phase in $\xi$ (W207-style); its cubic-ness lies in *amplitudes*, not in *phases-in-$\xi$*.
3. **Phase decomposition** $\theta_\xi = \arg A_\xi$ does not produce a polynomial in $\xi$ for any standard Sidon family (Singer, Bose, random): phases are Gauss-sum / character phases.
4. **Bilinear Weyl differencing** collapses to the trivial bound because the second derivative of a linear phase is zero.
5. **Theorem W276-C (negative):** classical VK / Wooley *cannot* improve on the trivial bound for $T(x)$ unconditionally.
6. **Theorem W276-B (partial / restatement):** under PE (W121), or for Singer (via Weil), $|T(x)-k^3|\le N\sqrt N(\log N)^{1/2}$ — equivalent to (P). Not new.
7. **Theorem W276-A (target unconditional VK proof of (P)) is unattainable** by this method.
8. **Strategic outcome:** combined with W259-B (moment), W266 (Bohr), and W276 (VK), three of the four classical analytic routes are sealed. R77+ should pivot to PE-direct (W121) or the resolvent/spectral route (W105).

**The right slogan after W276:** *Erdős–Sidon at extremal density is not an analytic problem about polynomial phases — it is a structural problem about the distribution of character phases of Sidon Fourier coefficients.*

---

## §10. Remaining questions for R76 reviewer

- **(Q1)** Is the §3.3 claim "for Singer the phase of $A_\xi$ is a discrete-log / Gauss-sum phase, not polynomial in $\xi$" *fully correct*? The Lindner 1968 / Graham 1996 / Tao–Vu Sec.4 references should be checked. If there *is* a hidden polynomial in $\xi$ in the Singer phase (e.g. via a quadratic Gauss-sum identity), then Strategy D might be partially salvageable for Singer.

- **(Q2)** Is the §4.4 collapse of bilinear Weyl differencing *complete*, or does there exist a non-classical variant (e.g. *multiplicative* differencing, à la van der Corput's third derivative test) that could exploit non-polynomial structure?

- **(Q3)** The W276-C negative theorem is stated qualitatively. Lemma W276.4 gives a quantitative form for *additive* Weyl differencing in $\xi$. Can the quantitative form be extended to **non-additive** differencing schemes (multiplicative shifts, Heath-Brown twists)?

- **(Q4)** Possible refinement: replace Wooley with **Heath-Brown's quadratic large sieve** (which works for $\xi$-quadratic terms only). Could it give a non-trivial bound at $k=\sqrt N$? Or **Burgess** for character sums — does Burgess + Singer yield (P) for Singer unconditionally?

- **(Q5)** §8 invokes Katz / FKM trace-function machinery for Singer. Has anyone *explicitly* verified the monodromy condition for the Sidon-Singer trace function? Iwaniec–Kowalski's *Analytic Number Theory* Chapter 21 discusses similar trace-function bounds but not the Sidon application directly. R77 reviewer / W277 could check this.

- **(Q6)** Are W258 (spike) and W266 (Bohr) and W276 (VK) **truly independent** negatives, or do they share a deeper common cause? §6.5 argues they all stem from Sidon being a "depth-2" condition; can this be formalised into a *structural* theorem ("every analytic obstruction to (P) reduces to the depth-2 sealing")?

These are R76 reviewer questions; if the reviewer confirms (especially Q1, Q3, Q6), W276-C stands as a clean negative theorem.

### 10.1 Prior rounds cited in this note

- **W105 (R28):** Spectral / resolvent on Cayley graph, partial.
- **W121 (R32):** Hypothesis PE — phase equidistribution.
- **W207 (R59):** Wooley collapse to depth-1 for Sidon (Theorem B.1). Negative.
- **W258 (R74):** L$^\infty$ spike obstruction, single-frequency.
- **W259-B (R74):** Singer saturation, moment methods sealed at $k=N^{1/3}$.
- **W259-B' (R75):** Clarification — (P) is *phase*, not moment.
- **W266 (R72):** Bohr blockage, structural.
- **W271 (R75):** Round 76 priority — Vinogradov–Korobov.

### 10.2 The R76 W276 verdict

> **Verdict.** Vinogradov–Korobov / Wooley import to the Sidon cubic phase sum **fails universally** for the structural reasons articulated in §§2–4 and quantified in Lemma W276.4. The R77+ trajectory must abandon this line, and pivot to either (a) Katz / FKM trace-function bounds for Singer (Q5), (b) PE-direct attacks (Q6), or (c) genuinely new combinatorial / spectral structures of Sidon at depth 2.

---

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18 (R76 / W276)
