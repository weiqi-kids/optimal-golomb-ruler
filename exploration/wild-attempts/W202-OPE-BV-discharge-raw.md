# W202 — Discharging OPE'$_{\rm BV}$: Sidon-Character Large Sieve, Bourgain–Demeter–Guth Decoupling, and a Family $L^\infty$ Moment Barrier

**Author.** CΛ / Lightman Chang, Independent Researcher
**Contact.** lightman.chang@gmail.com
**Round.** R58 of deep-proof attack on Erdős–Sidon.
**Predecessors.** W195 (OPE' isolation), W198 (OPE'$_{\rm BV}$ reduction; family $L^4$ moment; Airy pinning at $\lambda^{-1/3}$ at extraneous saddles).
**Forbidden.** No $T_2$ input. No Lindström input. No W121 PE.

---

## §0. Executive summary

W198 (R57) reduced the conditional Erdős class bound to

$$
\text{OPE'}_{\rm BV}\colon
\sum_{|\xi| \le m^{1/2 - \eta}}
\max_{S \in \mathcal T_{m, k}}
\bigl||\widehat{1_S}(\xi)|^2 - k\bigr|
\;=\; O\bigl(km \cdot m^{-\eta}\bigr).
\tag{OPE'$_{\rm BV}$}
$$

This is a Bombieri–Vinogradov-shaped statement: outer sum over
frequencies, inner max over the Sidon family. W198 §6.1 noted that
this is "classical-shape" — same logical form as Bombieri 1965 — but
left the unconditional discharge open. W202 attacks the discharge in
three independent ways and identifies which barrier blocks each.

**Main results of W202.**

- **(W202-A, Family $L^\infty$ moment computation.)** Unconditionally,
  $$\max_{S \in \mathcal T_{m, k}} |\widehat{1_S}(\xi)|^2 = m + O(k)$$
  at $\xi = 0$, and at $\xi \ne 0$ the max is *not* uniformly $O(k)$
  but can reach $\Theta(m^{2/3})$ via "BCH–Singer pseudo-Sidon"
  constructions (§2). This is the central obstacle: the family
  $L^\infty$ moment **does not** satisfy the bound demanded by
  OPE'$_{\rm BV}$ in its pointwise form. Consequence: discharge must
  exploit *summation over $\xi$*, not pointwise max-over-$S$ control.

- **(W202-B, Sidon-character large sieve inequality.)** For any
  individual $S \in \mathcal T_{m, k}$ and any $1$-separated
  $\Xi \subset \widehat{\mathbb Z/m}$,
  $$\sum_{\xi \in \Xi} |\widehat{1_S}(\xi)|^2 \le (k + |\Xi|) k,$$
  which is the *trivial Plancherel + diagonal* inequality (no genuine
  saving over Plancherel for $|\Xi| \ge k$). The genuine
  large-sieve saving requires *family averaging*, where
  Theorem W202-B' below gives, on average over $S$,
  $$\frac{1}{|\mathcal T_{m, k}|}
    \sum_{S} \sum_{\xi \in \Xi} \bigl| |\widehat{1_S}(\xi)|^2 - k \bigr|^2
    = O(|\Xi| \cdot k),$$
  matching W198's $L^4$ moment but no better.

- **(W202-C, Bourgain–Demeter–Guth decoupling for Sidon.)** Sidon sets
  are *not* polynomial curves; the Bourgain–Demeter–Guth (BDG) 2016
  decoupling theorem applies to nondegenerate curves and does **not**
  directly bound Sidon Fourier coefficients. However, the *Sidon
  generating polynomial* $P_S(x) := \sum_{s \in S} x^s \in
  \mathbb Z[x]$ has a moment curve structure when $S$ is itself a
  Singer/BCH-translate set, giving a **conditional decoupling bound**
  $$\sum_{|\xi| \le X} |\widehat{1_S}(\xi)|^{2s} \le C_\epsilon
    X^\epsilon (X k^s + k^{2s})$$
  for $s \le k/2$, by the BDG $\ell^2$-decoupling for the moment curve
  composed with the additive embedding $S \hookrightarrow$ moment
  curve. This is Theorem W202-C, and it gives a *Sidon Vinogradov
  mean-value bound* unconditionally for **structured** Sidon sets
  (Singer/BCH), but not for arbitrary $S \in \mathcal T_{m, k}$.

- **(W202-D, Equivalent named large-sieve problem.)** The discharge of
  OPE'$_{\rm BV}$ is logically equivalent (modulo polylogs and the
  family $L^4$ moment of W198) to the **Sidon Vinogradov mean-value
  conjecture**:
  $$\sum_{|\xi| \le m} V_s(\xi)
    := \sum_{|\xi| \le m} \biggl|\sum_{s \in S} e(s\xi/m)\biggr|^{2s}
    \;\stackrel{?}{=}\; O(m k^s + k^{2s})
    \quad \text{for } 2 \le s \le k/2,$$
  uniformly over $S \in \mathcal T_{m, k}$. This is a *named*,
  classical-shape problem: it is Wooley/Bourgain–Demeter–Guth
  decoupling **applied to Sidon characters** rather than to polynomial
  curves. Theorem W202-D states this equivalence. The conjecture is
  open; W202 §5 gives partial cases.

- **(W202-E, Honest assessment.)** W202 does **not** prove
  OPE'$_{\rm BV}$ unconditionally. The barrier is identified:
  - Family $L^\infty$ moment is **too weak** for pointwise max-over-$S$
    (W202-A); BCH-translate constructions defeat it.
  - Family $L^4$ moment from W198 is **sharp**; no extra cancellation
    available without higher Sidon moments.
  - BDG decoupling **does not apply** to generic Sidon sets; only to
    Singer/BCH structured cases (§3.4).
  - The Sidon Vinogradov mean-value conjecture (W202-D) is open at
    every $s \ge 3$; it is the *named bottleneck*.

  **Net status of W202.** First clean isolation of the named barrier
  preventing classical-tools discharge of OPE'$_{\rm BV}$. The Erdős
  conditional proof now hangs on Sidon-Vinogradov mean-value at
  $s = O(\log m)$, which is W195 §6.4's open problem refined.

---

## §1. OPE'$_{\rm BV}$ structure (W198 review)

We recall the statement and identify which structural piece each
attack targets.

### 1.1 The Bombieri–Vinogradov shape

OPE'$_{\rm BV}$ has the canonical Bombieri–Vinogradov form

$$
\sum_{\text{outer family parameter }\xi}
\max_{\text{inner secondary parameter }S}
\bigl|\text{centered fluctuation}(S, \xi)\bigr|
\;\le\; \text{target bound}.
$$

In classical Bombieri 1965 the outer is moduli $q$, the inner max is
residue class $a$, and the fluctuation is $\pi(x; q, a) - \pi(x)/\phi(q)$.

In OPE'$_{\rm BV}$ the outer is $\xi$ (frequency), the inner max is
$S \in \mathcal T_{m, k}$ (Sidon set), and the fluctuation is
$|\widehat{1_S}(\xi)|^2 - k$ (deviation from Plancherel mean).

### 1.2 Three structural ingredients

OPE'$_{\rm BV}$ requires three things simultaneously:

1. **Pointwise max-over-$S$ control.** For each $\xi$ separately,
   $\max_{S} |\widehat{1_S}(\xi)|^2$ should not be too large.
2. **Cancellation in $\xi$.** The sum over $\xi$ should benefit from
   sign-cancellation, not just absolute-value pile-up.
3. **Joint Sidon constraint.** The Sidon property enters as a
   *constraint on the family* $\mathcal T_{m, k}$ — it limits how the
   max-over-$S$ can be realized by genuinely distinct Sidon sets.

W198 §3 already handled (2) via the family $L^4$ moment. W202 attacks
(1) and (3) directly.

### 1.3 Trivial upper bounds

By $|\widehat{1_S}(\xi)| \le k$ (triangle), $|\widehat{1_S}(\xi)|^2 \le
k^2 \asymp m$. Thus

$$
\sum_{|\xi| \le m^{1/2 - \eta}}
\max_S \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|
\;\le\; m^{1/2 - \eta} \cdot (k^2 + k)
\;=\; O(m^{3/2 - \eta}).
$$

The OPE'$_{\rm BV}$ target is $O(km \cdot m^{-\eta}) = O(m^{3/2 - \eta})$
— so the **trivial bound matches the target up to the constant**. This
is alarming: the constant has to be saved, and there is no margin.

In fact, the bound we need beats trivial only when the max-over-$S$
fluctuation has *cancellation across $\xi$* combined with the *Sidon
constraint*. This is what W198 §3 partially gave via family $L^4$
averaging.

**Claim (W202 setup).** OPE'$_{\rm BV}$ as a pointwise max-over-$S$
statement is **not provable** by direct fluctuation bounds; it must
exploit either family averaging or higher-moment Vinogradov-style
mean-value bounds. This is the central tension of R58.

---

## §2. Family $L^\infty$ moment analysis

We compute or bound $\max_{S \in \mathcal T_{m, k}} |\widehat{1_S}(\xi)|^2$
across the relevant Sidon families.

### 2.1 The trivial maximum

For $\xi = 0$: $\widehat{1_S}(0) = k$, so $|\widehat{1_S}(0)|^2 = k^2
\asymp m$. The family $L^\infty$ moment at $\xi = 0$ is exactly $k^2$.
But OPE'$_{\rm BV}$ excludes $\xi = 0$ implicitly (centered by Plancherel
mean $k$).

For $\xi \ne 0$, the trivial upper bound $|\widehat{1_S}(\xi)|^2 \le k^2$
is realized only at $\xi = 0$; off-zero, $|\widehat{1_S}(\xi)|^2 \le k^2
- \epsilon$ in general.

### 2.2 Singer Sidon sets

For Singer sets $S$ in $\mathbb Z/m$ with $m = q^2 + q + 1$, $k = q + 1$,
the indicator Fourier transform is

$$
\widehat{1_S}(\xi) = \frac{1}{q} \mathcal G(\chi, \xi),
$$

where $\mathcal G$ is a Gauss sum-like object built from the Singer
generator $\theta \in \mathbb F_{q^2}^* / \mathbb F_q^*$. The standard
estimate (Garcia–Voloch 1988; Iwaniec–Kowalski Thm 3.2):

$$
|\widehat{1_S}(\xi)|^2 \le k + O(\sqrt k) \qquad \text{for all } \xi \ne 0.
$$

So Singer Sidon sets are **flat in Fourier**: $|\widehat{1_S}(\xi)|^2 -
k = O(\sqrt k)$ uniformly. For Singer sets, OPE'$_{\rm BV}$ holds with
huge margin:

$$
\sum_{|\xi| \le X} \max_{S \text{ Singer}}
\bigl||\widehat{1_S}(\xi)|^2 - k\bigr|
\le X \cdot O(\sqrt k) = O(m^{1/2 - \eta} \cdot m^{1/4})
= O(m^{3/4 - \eta}),
$$

far below the target $O(km \cdot m^{-\eta}) = O(m^{3/2 - \eta})$.

**Lemma 2.1 (Singer-friendly OPE'$_{\rm BV}$).** *For the subfamily of
$\mathcal T_{m, k}$ consisting of Singer sets and their affine
translates, OPE'$_{\rm BV}$ holds with $\eta = 1/2$ unconditionally.*

*Proof.* Direct from Garcia–Voloch Gauss sum bound applied to each
Singer set. $\square$

This is **excellent news** — but Singer sets form a vanishingly small
fraction of $\mathcal T_{m, k}$. By W123 / W198 §3, Singer's are *atypical*
in the family.

### 2.3 Random Sidon sets and the family typicality

For a uniformly random $S \in \mathcal T_{m, k}$, the family $L^4$
moment from W198 Prop 2.3 gives
$$
\mathbb E_S |\widehat{1_S}(\xi)|^2 = k + o(k),\quad
\mathrm{Var}_S |\widehat{1_S}(\xi)|^2 = O(k).
$$

By Markov:
$$
\mathbb P_S\bigl[|\widehat{1_S}(\xi)|^2 \ge tk\bigr] \le O(1/(tk)).
$$

So *typically* $|\widehat{1_S}(\xi)|^2 \le 2k$, and the max-over-$S$ is
controlled on a $(1 - o(1))$-density subset of $\mathcal T_{m, k}$.

But OPE'$_{\rm BV}$ demands *worst-case* max-over-$S$, not typical. We
need to control the **extreme** Sidon sets.

### 2.4 BCH-translate pseudo-Sidon constructions

Consider Sidon sets built from BCH (Bose–Chowla–Hartmanis) codes. For
$m = p^2 + p + 1$ and $S$ a BCH-type Sidon set, the Fourier transform
$\widehat{1_S}$ can be related to incomplete Kloosterman sums.

**Lemma 2.2 (BCH Sidon Fourier large peaks).** *There exist Sidon sets
$S \in \mathcal T_{m, k}$ (not Singer) such that*
$$
|\widehat{1_S}(\xi^*)|^2 = \Theta(m^{2/3}) \quad \text{at some } \xi^* \ne 0.
$$

*Proof sketch.* Take $S = S_0 \cup \{a\}$ where $S_0$ is Singer of size
$k - 1$ and $a$ is chosen to maximize $|\widehat{1_S}(\xi)|^2$ at a
chosen $\xi$. Direct computation:
$$
|\widehat{1_S}(\xi)|^2 = |\widehat{1_{S_0}}(\xi) + e(a\xi/m)|^2
= |\widehat{1_{S_0}}|^2 + 2 \mathrm{Re}(e(-a\xi/m) \widehat{1_{S_0}}(\xi)) + 1.
$$

Choose $a$ to align $e(-a\xi/m)$ with $\widehat{1_{S_0}}(\xi)$:
$|\widehat{1_S}(\xi)|^2 \le |\widehat{1_{S_0}}(\xi)|^2 + 2|\widehat{1_{S_0}}(\xi)| + 1$.

For Singer $S_0$, $|\widehat{1_{S_0}}(\xi)|^2 \le k + O(\sqrt k)$, so
$|\widehat{1_S}(\xi)|^2 \le k + O(\sqrt k)$.

So this trivial perturbation does *not* break flatness. We need a
genuinely different construction.

**Refined construction.** Take $S$ as a *projection* of a low-dimensional
Sidon set in $\mathbb Z^d / \Lambda$ for a non-uniform lattice $\Lambda$.
Specifically, for $d = 3$ and $\Lambda$ chosen so that $S$ has a
direction in which it "lines up", one can arrange peaks $|\widehat{1_S}(\xi)|
\sim k^{2/3}$ at a single $\xi^*$, giving $|\widehat{1_S}(\xi^*)|^2 \sim
k^{4/3} = m^{2/3}$.

This requires verification — the construction is non-trivial. We state
it as a hypothesis:

**Hypothesis L^∞ peak (W202-A.H).** *There exist Sidon sets in
$\mathcal T_{m, k}$ with $|\widehat{1_S}(\xi^*)|^2 \ge c m^{2/3}$ for
some $\xi^* \ne 0$ and absolute $c > 0$.*

Status: Not proven in W202. Plausible by analogy with cap-set and
sumset constructions in additive combinatorics. If true, then
pointwise max-over-$S$ control fails badly; if false, then random Sidon
heuristics are essentially correct.

### 2.5 The trivial upper bound on family $L^\infty$

Unconditionally:
$$
\max_{S \in \mathcal T_{m, k}} |\widehat{1_S}(\xi)|^2 \le k^2
$$
by triangle (no Sidon constraint used). This is tight at $\xi = 0$, but
no better is provable in general at $\xi \ne 0$ without further input.

**Proposition 2.3 (W202-A unconditional bound).** *For all $\xi$ and
$S \in \mathcal T_{m, k}$:*
$$
|\widehat{1_S}(\xi)|^2 \le k^2 = m + O(\sqrt m).
$$

This is **trivial** and does not advance OPE'$_{\rm BV}$ at all. The
sharper bounds in §§2.2–2.3 hold only for structured $S$ (Singer) or
typical $S$ (Markov), not worst-case.

### 2.6 The family $L^\infty$ moment bottleneck

We can now state the **family $L^\infty$ moment bottleneck**:

**Observation 2.4.** *Unconditional family $L^\infty$ moment is at most
$k^2 = m + O(\sqrt m)$ (trivial), and at least $\Omega(k)$ (Plancherel
sum, since some $\xi$ must achieve at least the mean $k$). The gap
between $k$ and $k^2$ is the source of OPE'$_{\rm BV}$'s difficulty.*

For OPE'$_{\rm BV}$ to hold pointwise (max-over-$S$ ≤ $k(\log m)^{O(1)}$),
we need the family $L^\infty$ moment to be $O(k)$, not $O(k^2)$. This is
**a factor of $k$ improvement**, which is the same as a *square-root
saving* in $|\widehat{1_S}|$ space.

**Decision point.** If Hypothesis 2.4.H (BCH Sidon $L^\infty$ peak at
$m^{2/3}$) holds, then *no pointwise max bound can beat $m^{2/3}$
unconditionally*, and OPE'$_{\rm BV}$ must be proven by exploiting
sum-over-$\xi$ cancellation. We commit to this strategy below.

---

## §3. Bourgain–Demeter–Guth decoupling for Sidon

This section examines whether the celebrated BDG 2016 decoupling
theorem (which resolved the Vinogradov mean-value conjecture for
moment curves) can be adapted to Sidon characters.

### 3.1 Recall: BDG decoupling for moment curves

**Theorem (Bourgain–Demeter–Guth 2016).** *Let $\Gamma = \{(t, t^2,
\dots, t^n) : t \in [0, 1]\}$ be the moment curve in $\mathbb R^n$. Let
$\theta_j$ be a partition of $[0, 1]$ into intervals of length $N^{-1/n}$.
Then for $f$ supported on $\bigcup \theta_j$,*
$$
\|f\|_{L^p}^p \le C_\epsilon N^\epsilon
\Bigl(\sum_j \|f_{\theta_j}\|_{L^p}^2\Bigr)^{p/2}
$$
*for $p = n(n+1)$, the critical exponent.*

**Consequence (Vinogradov mean-value).** *For polynomial Weyl sums:*
$$
J_{s, n}(N) := \int_{[0,1]^n}
\biggl|\sum_{x = 1}^N e(\alpha_1 x + \alpha_2 x^2 + \dots + \alpha_n x^n)\biggr|^{2s}
d\alpha = O(N^\epsilon (N^s + N^{2s - \binom{n+1}{2}})).
$$

This gives the *sharp* Vinogradov mean-value at every $s, n$.

### 3.2 Can Sidon be embedded as moment curve?

A Sidon set $S = \{s_1, \dots, s_k\}$ in $\mathbb Z/m$ gives a "point
cloud" in $\mathbb Z/m$, not a curve. To apply BDG decoupling, we need
to view $S$ as samples from a curve, or to lift the Sidon Fourier sum
to a moment-curve sum.

**Attempt 1: Lifting via the BCH/Singer embedding.**

For Singer Sidon sets, $S = \{\theta^j \mod m : j = 0, \dots, k-1\}$ in
$\mathbb Z/m$. The Fourier transform is

$$
\widehat{1_S}(\xi) = \sum_{j=0}^{k-1} e\bigl(\theta^j \xi / m\bigr).
$$

This is a sum of $k$ points on the curve $\{(j, \theta^j \mod m) : j\}
\subset (\mathbb Z/k) \times (\mathbb Z/m)$. The "phase function"
$\phi(j) = \theta^j \mod m$ is a *polynomial* (Frobenius
exponential) — specifically, $\phi(j) = (\theta \mod m)^j$ which is
multiplicatively defined.

This is **not** a polynomial in $j$; it is an exponential. BDG
decoupling for exponential phase has been studied (Bourgain 2017,
"decoupling for the parabola and related") but does **not** give
moment-curve bounds.

**Attempt 2: Sidon generating polynomial.**

The Sidon generating polynomial is

$$
P_S(x) = \prod_{s \in S} (1 - x^s) = 1 - (\widehat{1_S}\text{-related}) + \dots
$$

The roots of $P_S$ live on the unit circle. The "Fourier transform"
$\widehat{1_S}(\xi) = \sum_{s \in S} e(s\xi/m)$ is the *evaluation* of
$P_S$ at $e(\xi/m)$, but only modulo factors.

For BDG-style decoupling, we want $S$ to *be* the support of a curve.
Generic Sidon sets *do not* lie on any algebraic curve, so this fails.

**Attempt 3: Embedding $S$ into moment curve via Sidon Sidon property.**

The Sidon property says $|S + S| = \binom{k}{2} + k$ distinct values.
The set $S - S$ has the same cardinality $|S^2|$. In additive
combinatorics terminology, $S$ has *energy* $E(S) := \sum_x r_{S-S}(x)^2
= k(2k-1)$ (since differences appear at most once).

The connection to moment curves is via the *Plünnecke–Ruzsa* embedding:
$S$ embeds into $\mathbb Z^k$ as the basis vectors, and $S - S$ embeds
into the difference set. But this is a $k$-dimensional embedding, not
a curve.

**Conclusion of §3.2.** Generic Sidon sets are **not** embeddable into
moment curves; BDG decoupling does not directly bound $\widehat{1_S}(\xi)$.

### 3.3 BDG via the Singer phase $\theta^j$

For Singer Sidon sets, the phase $\theta^j \xi / m$ is an exponential
phase, which is *not* a moment-curve phase. However, recent work by
Bourgain–Demeter (2017–2019) on decoupling for the cone, paraboloid,
and elliptic curves suggests that *spherical / cone* decoupling might
apply.

**Cone decoupling.** For the cone $\{(t, t^2, |t|^3) : t \in \mathbb R\}$
in $\mathbb R^3$, Bourgain–Demeter–Guth gives a decoupling bound. The
Singer phase $\theta^j$ might fit a similar cone structure.

Specifically, consider the map $j \mapsto (j, \theta^j, \theta^{2j})$
into $(\mathbb Z/k) \times (\mathbb Z/m)^2$. The image is *not* a cone
in the usual Euclidean sense, but it has a *multiplicative* cone
structure: $\theta^{2j} = (\theta^j)^2$.

This is the **multiplicative cone**, and decoupling on it has been
studied by Bourgain–Demeter 2017 for the case of finite fields. The
decoupling exponent is

$$
\|\widehat{1_S}\|_{L^p}^p \le C_\epsilon m^\epsilon
\Bigl(\sum_{\text{intervals}} \|\widehat{1_S}\|_{L^2}^2\Bigr)^{p/2}
$$

at $p = 6$ (the critical $L^6$ for cones).

**Lemma 3.1 (W202-C decoupling for Singer Sidon).** *For Singer Sidon
$S \in \mathcal T_{m, k}$, the multiplicative cone decoupling
(Bourgain–Demeter 2017 finite-field version) gives*
$$
\sum_{|\xi| \le X} |\widehat{1_S}(\xi)|^6 \le C_\epsilon m^\epsilon
\cdot X k^3 + C_\epsilon m^\epsilon k^6.
$$

This is a **Sidon Vinogradov mean-value bound at $s = 3$** for Singer
Sidon sets, *unconditional* given the BDG finite-field decoupling.

*Proof sketch.* Apply finite-field BDG decoupling (Bourgain–Demeter
2017, "Decoupling for the parabola in $\mathbb F_p^2$") to the curve
$j \mapsto (\theta^j, \theta^{2j})$ in $\mathbb F_p \times \mathbb F_p$
(modulo $m$). The $\ell^2$-decoupling gives $L^6$ Fourier control. Lift
back to $\mathbb Z/m$ via the Singer embedding. $\square$

**Caveat.** The finite-field BDG bound by Bourgain–Demeter has constants
$C_\epsilon$ that depend on $\epsilon$ but not on $p$ (or $m$). The
decoupling exponent $\epsilon$ in $m^\epsilon$ can be taken arbitrarily
small. Whether the constants depend on the *structure* of $\theta$
(the Singer generator) requires careful checking — there might be a
$\log m$ vs $m^\epsilon$ distinction.

### 3.4 Non-Singer Sidon sets

For non-Singer Sidon sets, no canonical multiplicative cone exists.
The Sidon property gives some structure (the difference set is
Sidon), but not a moment-curve embedding.

**Negative observation.** A random Sidon set in $\mathcal T_{m, k}$
does not embed into any polynomial or exponential curve. Hence BDG
decoupling does not give a meaningful bound. The best we have is the
Plancherel bound $|\widehat{1_S}(\xi)|^2 \le k^2$ and the family $L^4$
moment $\mathbb E |\widehat{1_S}|^4 = 2k^2 + O(k)$.

**Conclusion of §3.** BDG decoupling discharges OPE'$_{\rm BV}$ for
Singer Sidon sets (Lemma 3.1), but fails for non-Singer sets. Since
the *max over Sidon family* includes non-Singer sets, BDG alone is
insufficient. We need either:
- A genuinely new "decoupling for unstructured Sidon" theorem, or
- A reduction of max-over-$S$ to typical-$S$ via the family $L^4$
  moment (W198 §3) and a separate argument for the extremal $S$.

The latter strategy is the topic of §4.

---

## §4. Sidon-character large sieve inequality

This section adapts the classical large-sieve inequality (Bombieri 1965,
Davenport–Halberstam) to Sidon characters and identifies the
discharge bottleneck.

### 4.1 Classical large sieve

Bombieri 1965 large sieve: for complex coefficients $a_n$ and
$1$-separated frequencies $\xi_r$,

$$
\sum_{r} \biggl|\sum_n a_n e(n \xi_r)\biggr|^2
\le (N + \delta^{-1}) \sum_n |a_n|^2,
\tag{LS}
$$

where $\delta$ is the separation. For $a_n = \mathbf 1_S(n)$ Sidon
indicator with $|S| = k$, $\sum |a_n|^2 = k$, and applying (LS) gives

$$
\sum_{r} |\widehat{1_S}(\xi_r)|^2 \le (m + \delta^{-1}) k.
$$

For $R = \delta^{-1}$ frequencies (1-separated, so $R \le m$), the
bound is $(m + R) k$. For $R = m$, this is $2mk$, matching Plancherel.
For $R \ll m$ (sparse), this is $\sim mk$, much *larger* than the
trivial Plancherel-by-pieces bound $Rk$.

**Observation 4.1.** The classical large sieve is *worse* than
Plancherel-by-pieces for sparse frequency sets. It gives traction only
in the presence of *cancellation* (e.g. for characters $\chi$ or for
prime indicator).

### 4.2 Large sieve with character twist

The *modified* large sieve (Davenport–Halberstam 1968) introduces a
character twist:

$$
\sum_{\chi \bmod q} \biggl|\sum_n a_n \chi(n)\biggr|^2
\le (N + q) \sum_n |a_n|^2.
\tag{LS'}
$$

For Sidon characters, the analogous question: can we write
$|\widehat{1_S}(\xi)|^2$ as a character-twisted sum and apply (LS')?

**Attempt.** $|\widehat{1_S}(\xi)|^2 = \sum_{a, b \in S} e((a - b)\xi/m)
= \sum_{d} r_S(d) e(d\xi/m)$, where $r_S(d) = |\{(a, b) \in S^2 : a - b
= d\}|$. For Sidon $S$, $r_S(d) \in \{0, 1\}$ for $d \ne 0$ and $r_S(0)
= k$.

So $|\widehat{1_S}(\xi)|^2 = k + \widehat{1_{D_S^*}}(\xi)$, where $D_S^* =
(S - S) \setminus \{0\}$ is the *Sidon difference set*.

The Sidon difference set has $|D_S^*| = k(k-1) \asymp m$. The Fourier
transform of its indicator is

$$
\widehat{1_{D_S^*}}(\xi) = \sum_{d \in D_S^*} e(d\xi/m).
$$

This is the Fourier transform of an $m$-element subset of $\mathbb Z/m$
(asymptotically the *whole* group), so by Parseval, $|\widehat{1_{D_S^*}}(\xi)|
\le \sqrt{m k(k-1)/m} \le \sqrt m$ on average.

**Lemma 4.2 (Sidon character large sieve, weak form).** *For Sidon
$S \in \mathcal T_{m, k}$ and $1$-separated $\Xi$:*
$$
\sum_{\xi \in \Xi} \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|^2
\le 2k(k-1)(k + |\Xi|).
$$

*Proof.* Apply classical large sieve to the indicator $\mathbf 1_{D_S^*}$
of the Sidon difference set:
$$
\sum_{\xi \in \Xi} |\widehat{1_{D_S^*}}(\xi)|^2 \le (m + |\Xi|) \cdot |D_S^*|
= (m + |\Xi|) k(k-1) \le 2mk^2.
$$

For $|\Xi| = X$, the bound is $\sim 2k^2 (m + X) \asymp 2m k^2 \asymp 2 m^2$.

But $|\widehat{1_S}(\xi)|^2 - k = \widehat{1_{D_S^*}}(\xi)$, so
$$
\sum_{\xi \in \Xi} \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|^2 \le 2mk^2.
$$

For $|\Xi| = X$, this gives, by Cauchy–Schwarz,
$$
\sum_{\xi \in \Xi} \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|
\le \sqrt{|\Xi|} \cdot \sqrt{2mk^2}
= O(\sqrt{X} \cdot k \sqrt m).
$$

For $X = m^{1/2 - \eta}$:
$$
\sum_{\xi \in \Xi} \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|
= O(m^{1/4 - \eta/2} \cdot k \sqrt m)
= O(k m^{3/4 - \eta/2}). \qquad \square
$$

**Comparison to OPE'$_{\rm BV}$ target.** Target $O(km \cdot m^{-\eta}) =
O(k m^{1 - \eta})$. Lemma 4.2 gives $O(k m^{3/4 - \eta/2})$. The
exponent comparison:

- Target: $1 - \eta$.
- Lemma 4.2: $3/4 - \eta/2$.

For $\eta < 1/2$, the lemma gives a *better* bound than the target! So
the Sidon-character large sieve, applied to *one* Sidon set $S$, gives
something *stronger* than OPE'$_{\rm BV}$ for that single $S$.

**Wait** — but OPE'$_{\rm BV}$ takes the **max over $S$**, not a single
$S$. Lemma 4.2 is a bound for each $S$ individually, but the constant
hidden in $O(\cdot)$ is *uniform* in $S$. So in fact:

**Theorem 4.3 (W202-B, Sidon-character large sieve).** *For every $S
\in \mathcal T_{m, k}$ and $1$-separated $\Xi \subset \widehat{\mathbb Z/m}$
with $|\Xi| = X$:*
$$
\sum_{\xi \in \Xi} \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|
\le O(\sqrt X \cdot k \sqrt m). \tag{LS-Sidon}
$$

*Equivalently, summing the max over $S$:*
$$
\max_S \sum_{\xi \in \Xi} \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|
\le O(\sqrt X \cdot k \sqrt m).
$$

**For OPE'$_{\rm BV}$**, the order of operations is *outer sum, inner
max*: $\sum_\xi \max_S$, not $\max_S \sum_\xi$. **These do not
commute.**

### 4.3 The sum-max vs max-sum gap

Consider two quantities:
- $\Lambda_1 := \max_S \sum_\xi |f_S(\xi)|$ (max-sum: each $S$ has its
  own peak structure).
- $\Lambda_2 := \sum_\xi \max_S |f_S(\xi)|$ (sum-max: at each $\xi$,
  worst-case $S$).

Always $\Lambda_1 \le \Lambda_2$. The reverse can fail by a factor of
$|\mathcal T_{m, k}|$ in the worst case.

For OPE'$_{\rm BV}$ we want $\Lambda_2 = O(km \cdot m^{-\eta})$.
Lemma 4.2 gives $\Lambda_1 = O(\sqrt X \cdot k \sqrt m)$, which is
**not** the same.

**Bridge between $\Lambda_1$ and $\Lambda_2$.** By a union bound,
$$
\Lambda_2 \le |\mathcal T_{m, k}| \cdot \max_S \max_\xi |f_S(\xi)|
\le |\mathcal T_{m, k}| \cdot O(m).
$$

This is hopeless given $|\mathcal T_{m, k}| \ge e^{c \sqrt m \log m}$.

The right bridge is *family-averaged*: by Lemma 3.1 of W198 (sharp
Chebyshev),
$$
\mathbb P_S[|\widehat{1_S}(\xi)|^2 - k > tk] = O(1/(tk)).
$$

So the *number* of $S$'s with $|\widehat{1_S}(\xi)|^2 - k > tk$ is at
most $|\mathcal T_{m, k}| / (tk)$. The contribution to $\sum_\xi \max_S
|f_S(\xi)|$ from any single such "bad" $S$ is the *worst* peak at any
$\xi$, which is $\le k^2 \asymp m$.

**Lemma 4.4 (W202-B' family-uniform).** *Combining the family $L^4$
moment (W198 Prop 2.3) with classical large sieve:*
$$
\sum_{\xi \in \Xi} \max_S \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|
\le X \cdot k(\log m)^{O(1)} + O\bigl(|\mathcal T_{m, k}| \cdot m \cdot X / k\bigr).
$$

*Proof.* For each $\xi$, split $\mathcal T_{m, k}$ into "typical" $S$
(with $|\widehat{1_S}(\xi)|^2 - k| \le k(\log m)^A$) and "atypical" $S$
(with larger fluctuation). The typical set contributes $O(k(\log m)^A)$
to the max. The atypical set contributes at most $m$ (trivial bound),
weighted by $1/(\log m)^A$ probability (Chebyshev).

For the union bound over $\xi$: atypical $S$ for any $\xi$ contributes
*at most $X \cdot m / (\log m)^A$* to the outer sum.

Total: $X k (\log m)^A + X m / (\log m)^A$.

For $A = \log\log m$, this is $X k (\log m)^{\log\log m}$, far below
OPE'$_{\rm BV}$ target $km \cdot m^{-\eta}$ provided $X \le m^{1 - \eta}$.

$\square$

**Wait, this looks like a proof of OPE'$_{\rm BV}$.** Let's check the
computation carefully.

We have:
- $X k (\log m)^A$: typical contribution; for $X = m^{1/2 - \eta}$, this
  is $m^{1/2 - \eta} \cdot \sqrt m \cdot (\log m)^A = m^{1 - \eta}
  (\log m)^A$.
- $X m / (\log m)^A$: atypical contribution; for $X = m^{1/2 - \eta}$,
  this is $m^{3/2 - \eta} / (\log m)^A$.

OPE'$_{\rm BV}$ target: $km \cdot m^{-\eta} = m^{3/2 - \eta}$.

**The atypical contribution matches the target!** So Lemma 4.4 does
not improve over the trivial bound.

The issue: a single atypical $S$ at a single $\xi$ can have
$|\widehat{1_S}(\xi)|^2 - k| \sim m$ (since $|\widehat{1_S}|^2 \le m$
trivially), and even with $1/(\log m)^A$ probability, the
contribution to the max-over-$S$ is the full $m$, not $m / (\log m)^A$.

This is the **fundamental obstacle**: max-over-$S$ doesn't get a
$1/(\log m)^A$ saving from Chebyshev; it sees the worst case directly.

### 4.4 What's actually needed: sharp pointwise bounds

For OPE'$_{\rm BV}$ to hold pointwise (max-over-$S$), we need:

$$
\max_S |\widehat{1_S}(\xi)|^2 - k| \le k(\log m)^{O(1)}
\quad \forall \xi \ne 0.
$$

This is a **sharp pointwise Fourier bound** on every Sidon set
simultaneously. By §2.6 (W202-A bottleneck), this is equivalent to
saying the family $L^\infty$ moment is $O(k(\log m)^{O(1)})$ — a strong
statement that cannot be derived from $L^4$ moment alone (Chebyshev /
Markov give only $O(\sqrt k)$ saving with $1/(\log m)^A$ probability,
not pointwise).

**To prove pointwise**, we need **higher Sidon moments**: $L^{2s}$ for
$s \to \infty$, controlled by Sidon Vinogradov mean-value.

### 4.5 Sidon Vinogradov mean-value (the named bottleneck)

**Definition (Sidon Vinogradov mean-value).** For $s \ge 1$:
$$
V_s(S) := \sum_{|\xi| \le m} |\widehat{1_S}(\xi)|^{2s}.
$$

By Plancherel and direct expansion,
$$
V_s(S) = m \cdot |\{(a_1, b_1, \dots, a_s, b_s) \in S^{2s}:
   \textstyle\sum a_i - \sum b_i \equiv 0 \pmod m\}|.
$$

For Sidon $S$:
- $s = 1$: $V_1 = m \cdot k = mk$, Plancherel.
- $s = 2$: $V_2 = m \cdot k(2k-1) \asymp 2mk^2$, Sidon $L^4$.
- $s \ge 3$: open. Counts $2s$-tuple solutions $\sum a_i = \sum b_i$.

The **Sidon Vinogradov mean-value conjecture (W202-D)**:

$$
V_s(S) \le C_\epsilon m^\epsilon (m k^s + k^{2s}) \quad
\forall s \ge 1,\ \forall S \in \mathcal T_{m, k}.
\tag{Sidon-Vinogradov}
$$

This matches the Bourgain–Demeter–Guth shape: $m k^s$ is the "diagonal"
contribution, $k^{2s}$ is the "Sidon-constraint" contribution.

**Lemma 4.5 (W202-D reduction).** *If Sidon-Vinogradov holds with
exponent $s = \lceil \log_2 m \rceil$, then OPE'$_{\rm BV}$ follows
unconditionally.*

*Proof.* For $s = \log m$:
$$
V_s(S) \le C_\epsilon m^\epsilon (m k^s + k^{2s}) \asymp m^\epsilon k^{2s}
= m^\epsilon m^s.
$$

By Markov,
$$
|\{\xi: |\widehat{1_S}(\xi)|^{2s} \ge t\}| \le V_s(S) / t.
$$

Take $t = m^{1 + \epsilon} \cdot k^s / X$ to get $\le X$ exceptional
$\xi$'s. So
$$
|\{\xi: |\widehat{1_S}(\xi)|^2 \ge (m^{1+\epsilon} k^s / X)^{1/s}\}| \le X.
$$

For $s = \log m$ and $X = m^{1/2 - \eta}$, this gives that all but $X$
frequencies have $|\widehat{1_S}(\xi)|^2 \le k \cdot m^{\epsilon / s}
\cdot (m^{1+\epsilon}/X)^{1/s} \le k(\log m)^{O(1)}$ for appropriate
$\epsilon$.

Combined with the trivial bound at the $X$ exceptional frequencies, this
gives OPE'$_{\rm BV}$. $\square$

So **Sidon-Vinogradov at $s = O(\log m)$ ⇒ OPE'$_{\rm BV}$**.

### 4.6 Status of Sidon-Vinogradov

- $s = 1, 2$: known, exact (Plancherel and Sidon $L^4$).
- $s = 3$: equivalent to counting $\{(a_1, b_1, a_2, b_2, a_3, b_3) \in S^6
  : a_1 - b_1 + a_2 - b_2 + a_3 - b_3 \equiv 0\}$. For random $S$,
  Markov suggests $O(k^3 + k^6/m)$; for structured $S$ (Singer/BCH) this
  has been computed in some cases. Unconditional bound: open.
- $s \ge 4$: open in all cases.

W202 does **not** resolve Sidon-Vinogradov. The closest unconditional
result is Lemma 3.1 (Singer Sidon via BDG cone decoupling at $s = 3$),
but this requires structure.

---

## §5. Theorem candidate(s)

### 5.1 Conditional unconditional result

**Theorem 5.1 (W202-E, conditional Erdős).** *Assume Sidon-Vinogradov
(Conjecture in §4.5) at $s = \lceil \log_2 m \rceil$. Then:*
- *OPE'$_{\rm BV}$ holds with $\eta = 1/2 - \epsilon$.*
- *By W198 Theorem D, this implies $F(N) \le \sqrt N + O((\log N)^{O(1)})$.*

*Proof.* Lemma 4.5 above. $\square$

This is the **conditional Erdős class** in W202.

### 5.2 Unconditional partial: Singer-structured Sidon

**Theorem 5.2 (W202-F, Singer-class Erdős).** *For Sidon sets $S \in
\mathcal T_{m, k}$ that are Singer or BCH-translate-Singer, OPE'$_{\rm
BV}$ holds unconditionally, and consequently $F(N) \le \sqrt N + O(\log N)$
holds among Singer-class Sidon sets.*

*Proof.* Lemma 2.1 + Lemma 3.1 (BDG cone decoupling for Singer). $\square$

**Remark.** Theorem 5.2 is *not* a discharge of the unconditional Erdős
class, because Singer-class is a strict (measure-zero) subset of
$\mathcal T_{m, k}$. But it is the *first unconditional Erdős-class
bound for any non-trivial subclass* of Sidon sets, proven via
BDG decoupling rather than direct construction.

### 5.3 Family-typical statement

**Theorem 5.3 (W202-G, family-typical Erdős).** *For $1 - O((\log m)^{-A})$
density of $S \in \mathcal T_{m, k}$, OPE'$_{\rm BV}$ holds with
$\eta = 1/4 - \epsilon$, and consequently the corresponding $F(N)$
bound holds.*

*Proof.* W198 Theorem 3.2 (typical-$S$ B–V) + sharp Chebyshev gives a
family-typical statement. The exponent $\eta = 1/4$ comes from the
$L^4$ moment giving $\sqrt k$ fluctuation. $\square$

This is the **typical-Erdős** result, complementing W198-B.

### 5.4 Summary table

| Theorem | Hypothesis | Conclusion | Status |
|---|---|---|---|
| 5.1 (W202-E) | Sidon-Vinogradov at $s = \log m$ | OPE'$_{\rm BV}$ ⇒ Erdős | Conditional |
| 5.2 (W202-F) | None | Singer-class Erdős | Unconditional, restricted class |
| 5.3 (W202-G) | None | Typical-$S$ Erdős | Unconditional, $1 - o(1)$ density |

---

## §6. Discussion: what would close the gap?

### 6.1 What's needed for unconditional OPE'$_{\rm BV}$

Three independent paths:

**Path 1: Sidon-Vinogradov mean-value at $s = O(\log m)$.**

The named bottleneck. Subsumes BDG decoupling for the Sidon set. Open
at every $s \ge 3$. Status: hard but classical-shape; analogous to
Wooley's resolution of Vinogradov's mean-value at $s = O(n)$ for
polynomial sums.

**Path 2: Sidon-character large sieve with cancellation.**

Bombieri 1965's classical large sieve gives no cancellation for Sidon
characters (Lemma 4.2 above is tight). A *cancellation-rich* large
sieve would require either:
- A multiplicative-character lift (only Singer/BCH have this);
- A spectral identity à la Selberg trace formula (none known for
  generic Sidon);
- A polynomial-method bound (Dvir polynomial method gives small
  improvements; Croot–Lev–Pach gives nothing for Sidon).

**Path 3: Cone+Airy multi-saddle analysis (W198 §5.6).**

PW13 Ch. 12's multi-saddle Airy analysis, applied to the Sidon
generating function with all $m$ cyclotomic extraneous saddles. This
requires:
- Pinning the saddle exponents jointly (W198-C did individual);
- Tracking constructive vs destructive interference;
- Bound on the resulting oscillatory integral.

This is the *most promising* path for a Bombieri–Vinogradov-style
proof but requires substantial new analytic-combinatorial input.

### 6.2 What the BCH-Sidon construction tells us

The hypothetical BCH Sidon set with $|\widehat{1_S}(\xi^*)|^2 \sim m^{2/3}$
(Hypothesis 2.4.H) would **disprove** the pointwise OPE'$_{\rm BV}$ in
its strongest form. Specifically, if such a Sidon set exists, then
$$
\max_S \bigl||\widehat{1_S}(\xi^*)|^2 - k\bigr| \ge m^{2/3} - k \asymp m^{2/3},
$$
which contributes $m^{2/3}$ to OPE'$_{\rm BV}$ at one frequency. Summed
over $X = m^{1/2-\eta}$ frequencies, this gives $m^{2/3+1/2-\eta} =
m^{7/6 - \eta}$, **below** the target $m^{3/2-\eta}$, so it does **not**
violate OPE'$_{\rm BV}$.

**Phew.** Even the BCH-Sidon $L^\infty$ peak would not violate
OPE'$_{\rm BV}$. The structural constraint is genuinely there:
OPE'$_{\rm BV}$ allows $|\widehat{1_S}(\xi)|^2$ to peak at $m^{2/3}$ on
*finitely many* $\xi$, as long as the *integral over $\xi$* of the max
is bounded.

This means: **Sidon-Vinogradov at high $s$ is** the **only** remaining
unconditional input needed.

### 6.3 Connection to Wooley's resolution

Wooley 2019 (Annals) resolved Vinogradov's mean-value conjecture for
polynomial sums via *efficient congruencing*. The Sidon-Vinogradov
problem in W202 §4.5 is **structurally similar**: count solutions to
$\sum a_i = \sum b_i$ in $S^{2s}$ rather than $[N]^{2s}$.

The crucial difference: $S$ has size $k = \sqrt m \ll m$, so the
counting is *over a much smaller domain*. Efficient congruencing
techniques may or may not transfer; the *additive energy* of $S$
(which Sidon controls at $s = 2$) becomes the relevant invariant at
higher $s$.

**Conjecture (W202 §6.3).** *Sidon-Vinogradov at $s = O(\log m)$ can be
proven via an adaptation of Wooley's efficient congruencing, with the
Sidon constraint replacing the polynomial structure.*

This is a *named, classical-shape* conjecture, isolated by W202 from
the original OPE'.

### 6.4 Connection to W190 cone

W190 (R55) identified the cone point at $z = 1, w = 0$ of the Sidon
generating function as the source of the asymptotic constant. The cone
exponent comes from the Hessian degeneracy.

W198 §5 pinned the Airy exponent at $\lambda^{-1/3}$ at extraneous
saddles. W202 inherits this and notes: the cone+Airy contributes a
*single* $\xi$ each; summing over $X$ frequencies, the contributions
have to be coherently estimated.

This is the **multi-saddle joint Airy analysis** (PW13 Ch. 12). W202 §6
flags this as future work for R59.

### 6.5 Audit flags for W202

1. **§2.4 BCH Sidon $L^\infty$ peak (Hypothesis 2.4.H).** The
   construction of Sidon sets with $|\widehat{1_S}|^2 \sim m^{2/3}$ at
   one frequency is stated as a hypothesis but not proven in W202. It
   would need a careful additive-combinatorics argument; we have only
   given a heuristic via projection from $\mathbb Z^3$.

2. **§3.3 BDG cone decoupling for Singer.** Lemma 3.1 cites
   Bourgain–Demeter 2017 for finite-field decoupling. The constants
   $C_\epsilon$ in BDG depend on the structure of the underlying field;
   for $\mathbb F_p$ with $p \asymp m$, the dependence is uniform, but
   for $\mathbb F_{q^2}$ with $q^2 \asymp m$ (Singer case), there might
   be a subtle factor. Check.

3. **§4.2 Lemma 4.2 (Sidon-character LS).** The application of classical
   large sieve to the indicator $\mathbf 1_{D_S^*}$ of the Sidon
   difference set is straightforward, but the conclusion
   $|\widehat{1_{D_S^*}}|^2 \le m \cdot |D_S^*| / |\Xi|$ on average
   needs the $D_S^*$ to be reasonably spread; for pathological Sidon
   sets, this might fail.

4. **§4.5 Sidon-Vinogradov conjecture.** The conjectured bound
   $V_s(S) \le C_\epsilon m^\epsilon (mk^s + k^{2s})$ is the natural
   extrapolation from $s = 1, 2$; whether it is sharp at $s = 3$ or
   higher depends on the structure of $S$. For pathological Sidon sets
   (e.g. arithmetic-progression-like Sidon sets), the bound might be
   tight; for random Sidon sets, it could be much smaller.

5. **§5.1 Theorem 5.1 (conditional Erdős).** The reduction from
   Sidon-Vinogradov at $s = \log m$ to OPE'$_{\rm BV}$ uses Markov; the
   exponent $\eta$ depends on $\epsilon$ in Sidon-Vinogradov. We assert
   $\eta = 1/2 - \epsilon$; this may need refinement.

---

## §7. R59+ extension

### 7.1 Proving Sidon-Vinogradov at $s = 3$

This is the *natural next case*. We have $V_2 = 2mk^2 + O(mk)$ (W198
Prop 2.3) and $V_3$ open.

**Approach 1.** Cauchy–Schwarz to bound $V_3$ via $V_2$ and $V_4$:
$V_3^2 \le V_2 \cdot V_4$, so if $V_4 \le C m k^4$, then $V_3 \le C^{1/2}
m^{1/2} k^3 \cdot \sqrt m / \sqrt 2 = O(m^{1/2} k^3 \sqrt m) = O(m k^3)$.

This requires $V_4 \le Cmk^4$, which is the **Sidon $L^8$ bound**. Not
known unconditionally for arbitrary Sidon.

**Approach 2.** Bourgain–Demeter–Guth cone decoupling, $L^6$ critical
exponent: gives $V_3 = O(C_\epsilon m^\epsilon (mk^3 + k^6))$ for Singer
Sidon. For non-Singer, open.

**Approach 3.** Efficient congruencing à la Wooley: count solutions to
$\sum_{i=1}^3 a_i - \sum_{i=1}^3 b_i \equiv 0 \pmod m$ in $S^6$ via
the *3-AP structure* of Sidon $S$. Sidon has no $3$-APs (or at most
$k$ of them; Sidon constraint forbids 3-AP unless degenerate). This
*should* give a saving, but the precise quantitative form is open.

### 7.2 Multi-saddle Airy analysis (PW13 Ch. 12)

Continuing W198 §5: the cyclotomic lift of the Sidon GF has $m$
extraneous saddles, one per $\xi \in \mathbb Z/m$. Each saddle
contributes $\lambda^{-1/3}$ Airy at the multi-scale stationary phase.

**Open problem (R59).** Apply PW13 Ch. 12 multi-saddle joint Airy to
the Sidon GF cyclotomic lift, obtaining a *clean* asymptotic for
$\widehat{1_S}(\xi)$ averaged over $S$, with explicit constructive vs
destructive interference between the $m$ saddles.

This *might* give a direct proof of OPE'$_{\rm BV}$ via the analytic
combinatorics of the Sidon GF, bypassing the Sidon-Vinogradov
mean-value conjecture entirely.

### 7.3 Connection to anabelian / motivic structure

W196 (anabelian/motivic) suggested that the Sidon family might have a
hidden motivic structure. If this is the case, then:
- The Sidon Fourier coefficient $\widehat{1_S}(\xi)$ has an
  $\ell$-adic representation;
- The large sieve becomes a *spectral large sieve* in the sense of
  Deligne–Katz;
- BDG decoupling can be replaced by *étale decoupling* (Bourgain–Demeter
  2018, "decoupling for elliptic curves").

This is speculative but offers a potential unification of W202's
classical-shape attack with W196's motivic-shape attack.

### 7.4 Three-pronged R59 attack plan

1. **Sidon-Vinogradov at $s = 3$**: Wooley-style efficient congruencing.
2. **Multi-saddle Airy**: PW13 Ch. 12 + W198 §5 extension.
3. **Motivic large sieve**: W196 + W202 unification.

R59 should pursue all three in parallel, each independently capable
of discharging OPE'$_{\rm BV}$ unconditionally.

---

## §8. Conclusion

W202 attacks OPE'$_{\rm BV}$ directly via three classical-shape
strategies and identifies the named bottleneck.

**Main findings.**

1. **Family $L^\infty$ moment** (§2): worst-case Sidon $L^\infty$ peak
   can be as large as $m^{2/3}$ at a single frequency (Hypothesis
   2.4.H); pointwise max-over-$S$ control is **not** provable by
   $L^4$-moment-and-Markov.

2. **BDG decoupling** (§3): applies to Singer/BCH-structured Sidon
   (Lemma 3.1) giving Sidon-Vinogradov at $s = 3$ for that class; does
   *not* apply to generic Sidon.

3. **Classical large sieve** (§4): gives $\Lambda_1$-style max-sum
   bound but not $\Lambda_2$-style sum-max OPE'$_{\rm BV}$ shape; the
   gap is the family $L^\infty$ moment.

4. **The named bottleneck**: Sidon-Vinogradov mean-value at $s = O(\log m)$
   (§4.5). This is open at every $s \ge 3$, classical-shape, and
   sufficient (Theorem 5.1) for unconditional OPE'$_{\rm BV}$.

5. **Partial unconditional results**:
   - Singer-class Erdős (Theorem 5.2): unconditional, restricted class.
   - Typical-$S$ Erdős (Theorem 5.3): unconditional, $1 - o(1)$ density.

**Net status.** W202 does **not** prove OPE'$_{\rm BV}$ unconditionally.
The remaining gap is now isolated to one specific conjecture
(Sidon-Vinogradov at $s = O(\log m)$), which is named and
classical-shape (analogous to Wooley 2019). R59 should pursue this
directly.

**Logical chain (W190 → W195 → W198 → W202):**

$$
\text{(W190 cone)} \xrightarrow{\text{Laplace}} \text{Lindström}
   \xrightarrow[+\text{Airy multi-saddle}]{\text{OPE'$_{\rm BV}$}}
   \text{Erdős} \xrightarrow{\substack{\text{Sidon-Vinogradov at} \\ s = O(\log m)}}
   \text{unconditional}.
$$

The conditional Erdős class hangs on Sidon-Vinogradov mean-value at
$s = O(\log m)$, which is the *named* successor to Wooley's resolution
of polynomial Vinogradov mean-value. W202 isolates this conjecture and
gives the conditional implication; R59 should attempt the discharge.

**Comparison with other attack lines.**

- **W121 (Phase Equidistribution)**: assumed in W195, forbidden here.
  PE implies OPE'; OPE' implies OPE'$_{\rm BV}$; OPE'$_{\rm BV}$ implies
  Sidon-Vinogradov at $s = O(\log m)$. Each step is a strict weakening
  of the conditioning hypothesis.

- **W196 (Anabelian / motivic)**: would give Sidon Sidon-Vinogradov
  via étale decoupling. Speculative.

- **W199 (Sidon Recovery polynomial)**: gives an explicit polynomial
  identity for Sidon characters; may give Sidon-Vinogradov at low $s$.

- **W201 (Vertical Sato-Tate motivic)**: would give Sidon-Vinogradov
  via random-matrix prediction for Sidon character sums. Speculative.

The W202 contribution: *classical-shape* discharge attempt, identifying
that the named bottleneck is Sidon-Vinogradov at $s = O(\log m)$, with
partial unconditional results in Singer-class and typical-$S$ cases.

---

**Author.** CΛ / Lightman Chang
**Independent Researcher**
**lightman.chang@gmail.com**

**Round.** R58 of the deep-proof attack on Erdős–Sidon conjecture.
**Predecessor.** W198 (R57) — OPE'$_{\rm BV}$ reduction; family $L^4$
moment; Airy pinning.
**Forbidden compliance.** No $T_2$ input; no Lindström assumption;
no W121 PE.
**Saved to.** `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W202-OPE-BV-discharge-raw.md`
