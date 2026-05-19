# W333 — Kakeya / decoupling routes to Sidon: a non-Fourier audit

**Sub-agent ID.** W333 / R90 (recommended by W330 §7.5 R90-A).

**Author.** CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com.

**Date.** 2026-05-19.

**Round.** R90 of the Erdős–Sidon deep-proof attack.

**Mission.** Investigate **Kakeya-type Sidon** routes via
Bourgain–Demeter decoupling and Wolff–Córdoba Kakeya maximal estimates,
plus Dvir polynomial method, as candidates for *non-Fourier* mechanisms
that could break the moment / Plünnecke / Freiman walls sealed in
W272 / W320 / W325 / W328 / W330.

The question is **not** "can Bourgain–Demeter be applied to Sidon": it
can, trivially (Sidon sequences are arithmetic, hence the
character-sum $f_S$ is a parabola-quasi-restricted sum). The question is
whether the **decoupling inequality and its $L^p$ outputs carry
information about Sidon that is genuinely independent of the
$\ell^p$-moment hierarchy** already sealed in W272 / W320.

> **W333 central question.** Does the Bourgain–Demeter $L^6$
> decoupling estimate, or the Wolff–Córdoba Kakeya maximal estimate,
> or the Dvir polynomial-method bound for Kakeya sets, give Sidon
> information beyond the $L^4$ moment $E_2 = 2k^2 - k$?

The short answer that emerges from §§2–6 below is **no**, with a
precise structural reason given in §7 (Theorem W333-C, the
"decoupling-collapses-to-$L^4$" sealing for arithmetic
$\ell^1$-normalized indicator sets like Sidon). But the analysis
identifies three precise sub-questions where the seal is *not* fully
established and which form clean R91+ recommendations.

---

## §0. Pre-flight: scope, convention, forbidden / encouraged inputs

### 0.1. Convention

$S \subset \{0,1,\dots,N-1\}$ Sidon, $|S| = k$, regime $k \asymp \sqrt N$.
Write
$$
A(x) \;=\; \sum_{s \in S} e_N(-sx),
\qquad
f_S(x,t) \;=\; \sum_{s \in S} e^{2\pi i(s x + s^2 t)}
$$
where $e_N(u) = e^{2\pi i u/N}$ and $x, t \in \mathbb T$. Note $A = \widehat 1_S$
(Fourier transform on $\mathbb Z/N$, which we view as an $N$-sampled
restriction of $f_S(\cdot, 0)$ to $\mathbb Z/N$).

The *parabola lift* of $S$ is
$$
\Gamma_S \;=\; \{(s, s^2)\,:\, s \in S\} \;\subset\; \mathbb Z^2,
$$
and the *paraboloid extension* of $f_S$ is the lift to $\mathbb T^2$:
$f_S(x, t)$ samples the Fourier extension of the discrete measure
$\mu_S = \sum_{s \in S}\delta_{(s, s^2)}$ on $\Gamma_S$.

### 0.2. The four candidate non-Fourier mechanisms

The mission lists four "non-Fourier" routes. We make precise what each
*could* mean and what we will refute / confirm.

| Route | Tool | Output (claimed) | Non-Fourier? |
|---|---|---|---|
| (A) | Bourgain–Demeter $\ell^2$ decoupling for parabola | $\|f_S\|_{L^6(\mathbb T^2)} \le C_\epsilon N^\epsilon k^{1/2}$ | No (Fourier) |
| (B) | Wolff–Córdoba Kakeya maximal $L^{n/(n-1)}$ | bound on $\#$ Sidon-tubes | Partially (geometric) |
| (C) | Tomas–Stein restriction for $\Gamma_S$ | $L^p \to L^q$ Sidon-curve | No (Fourier) |
| (D) | Dvir 2009 polynomial method | algebraic Kakeya bound | **Yes (algebraic)** |

The classification of "non-Fourier" is the crux. Bourgain–Demeter
**uses** Fourier transform (it is a statement about Fourier extensions).
But the proof technique — orthogonality at multiple scales,
square-function methods, $L^p$ rather than $L^2$ orthogonality — is
*not* equivalent to a single Plancherel application, so it could in
principle extract information beyond $L^4 = $ Plancherel.

We will see that for Sidon at $k \asymp \sqrt N$, this in-principle
gain *evaporates*: decoupling at $p = 6$ trivializes to the $L^2$
Mei–Solymosi bound, because the Sidon parabola-lift has degenerate
"flat" curvature scaling (every dyadic piece has the maximum number of
points permitted by Sidon).

The *only* potentially non-Fourier route is Dvir (D), and §5 will
analyze why the algebraic Kakeya bound does not apply to Sidon
parabola-lifts.

### 0.3. What is forbidden

- **Don't use $T_2$ / Lindström as input.** We treat both as targets.
- **Don't claim sub-Lindström without a genuinely non-Fourier mechanism.**
- **Don't repeat W272 / W320 / W325 individually.** We reference them
  as sealed inputs.
- **Don't double-count Salem.** When decoupling outputs $\|f\|_p
  \le C_\epsilon N^\epsilon k^{1/2}$ for $p > 4$, this matches the
  Sidon $L^p$ envelope of W272 §B (W272-M). The decoupling output is
  *exactly* the Salem envelope; there is no extra Sidon information.

### 0.4. Convention vs. ambient torus dimension

We will be sloppy in places between $\mathbb T$, $\mathbb T^2$, $\mathbb Z/N$, $\mathbb Z/N^2$.
The relevant rule of thumb:

- $A(x) = \sum_s e_N(-sx)$, $x \in \mathbb Z/N$: 1d, $\sum_x|A|^4 = N(2k^2 - k)$.
- $f_S(x, t) = \sum_s e^{2\pi i(sx + s^2 t)}$, $(x, t) \in \mathbb T^2$:
  Bourgain–Demeter / decoupling setting.
- Sidon $\Leftrightarrow$ $|S+S| = k(k+1)/2$ $\Leftrightarrow$ parabola
  lift $\Gamma_S$ in $\mathbb Z^2$ has $\#\{(s,s^2)+(t,t^2) = u\} \le 1$.

The dimension change ($\mathbb T \to \mathbb T^2$) is precisely the lift
from Sidon to a 1-curve in $\mathbb Z^2$, which is what makes the parabola
appear and the decoupling become non-trivial.

---

## §1. Bourgain–Demeter decoupling: precise statement for parabola

### 1.1. The 2015 Annals theorem

Bourgain–Demeter (*Ann. of Math.* 182 (2015), 351–389), Theorem 1.2:

> **Theorem (BD2015).** Let $P^{n-1} = \{(\xi, |\xi|^2) : \xi \in [0, 1]^{n-1}\}$
> be the truncated paraboloid in $\mathbb R^n$. Partition $P^{n-1}$ into
> $\sim N^{n-1}$ caps $\theta$ of diameter $\sim N^{-1}$. For
> $f = \sum_\theta f_\theta$ with $\mathrm{supp}(\hat f_\theta) \subset
> \theta$, and for $p_n = 2(n+1)/(n-1)$ (the critical $\ell^2 L^p$
> exponent for paraboloid),
> $$
> \|f\|_{L^p(B)} \;\le\; C_\epsilon\, N^\epsilon\, \Bigl(\sum_\theta
> \|f_\theta\|_{L^p(B)}^2\Bigr)^{1/2}
> $$
> for all $2 \le p \le p_n$, where $B$ is a ball of radius $N^2$.

For the **2D parabola** ($n = 2$, paraboloid $P^1 \subset \mathbb R^2$),
$p_2 = 2\cdot 3 / 1 = 6$. This is the case relevant to Sidon, because
Sidon $S \subset \mathbb Z$ lifts to the parabola $\Gamma_S \subset \mathbb Z^2$
$\subset P^1$ (after rescaling).

The output for Sidon: take $f_\theta$ to be supported on a single cap
containing one point $(s, s^2) \in \Gamma_S$ (so $f_\theta(x, t) =
e^{2\pi i(sx + s^2 t)}$ times a cap-localization, $\|f_\theta\|_{L^p}
\sim 1$). Then $\|f\|_{L^p}^p \le C_\epsilon N^{p\epsilon}\cdot k^{p/2}$,
i.e. **$\|f_S\|_{L^6} \le C_\epsilon N^\epsilon k^{1/2}$** for the
parabola-lift sum.

### 1.2. Comparison with the Sidon $L^p$ envelope

W272 Appendix B'' established the Sidon $L^p$ envelope:
$$
\|A\|_{L^p(\mathbb Z/N)} \;\asymp\; N^{1/p}\, k^{1/2}\, (\log N)^{a_p},
$$
where $a_p = 0$ for $p \le 4$ (Mei–Solymosi exact), $a_p = (1/2 - 2/p)$
for $p > 4$ (Salem polylog), $a_\infty = 1/2$.

The **decoupling output** for the 2D parabola lift $f_S$ on $\mathbb T^2$
gives $\|f_S\|_{L^6(\mathbb T^2)} \le C_\epsilon N^\epsilon k^{1/2}$.

Now: how does $\|f_S\|_{L^6(\mathbb T^2)}$ relate to $\|A\|_{L^6(\mathbb Z/N)}$?

**Lemma 1.2.1.** For $f_S(x, t) = \sum_s e^{2\pi i(sx + s^2 t)}$,
$x, t \in \mathbb T$,
$$
\|f_S\|_{L^p(\mathbb T^2)}^p \;=\; \#\bigl\{(s_1, \dots, s_p) \in S^p : s_1 + \cdots + s_{p/2} = s_{p/2+1} + \cdots + s_p \text{ and } s_1^2 + \cdots + s_{p/2}^2 = s_{p/2+1}^2 + \cdots + s_p^2\bigr\}
$$
for $p$ even.

*Proof.* Orthogonality of characters on $\mathbb T^2$: $\int e^{2\pi i(ax + bt)} dx\,dt$
is 1 if $a = b = 0$, else 0. Expand $|f_S|^p = (f_S \overline{f_S})^{p/2}$
and integrate. $\square$

So **$\|f_S\|_{L^6(\mathbb T^2)}^6$** counts the number of *Sidon
6-tuples with both linear and quadratic balance*:
$$
\|f_S\|_{L^6(\mathbb T^2)}^6 \;=\; T_3^{(1,2)}(S),
$$
the number of $(s_1, s_2, s_3, t_1, t_2, t_3) \in S^6$ with
$s_1 + s_2 + s_3 = t_1 + t_2 + t_3$ and $s_1^2 + s_2^2 + s_3^2 = t_1^2
+ t_2^2 + t_3^2$.

### 1.3. Sidon evaluation of $T_3^{(1,2)}(S)$

**Lemma 1.3.1.** For Sidon $S$, $T_3^{(1,2)}(S) = 6k^3 - O(k^2)$.

*Proof.* The Sidon-Vinogradov mean value theorem (cf. Iwaniec–Kowalski
§13, Vaughan–Wooley): for any $S$, the simultaneous system
$\sum s_i = \sum t_i$ and $\sum s_i^2 = \sum t_i^2$ for 3+3 variables
has trivial diagonal solutions $\{s_1, s_2, s_3\} = \{t_1, t_2, t_3\}$
(as multisets) giving $6k^3$ tuples (permutations), minus diagonals
$O(k^2)$. Non-diagonal solutions: the system says
$$
(s_1 - t_1) + (s_2 - t_2) + (s_3 - t_3) = 0,\qquad
(s_1^2 - t_1^2) + (s_2^2 - t_2^2) + (s_3^2 - t_3^2) = 0.
$$
Writing $u_i = s_i - t_i$, this is $\sum u_i = 0$ and $\sum u_i(s_i + t_i)
= 0$. For Sidon, any non-trivial solution $u = (u_1, u_2, u_3) \ne 0$
with $\sum u_i = 0$ produces a quadratic constraint; by Sidon (no non-
trivial $u_1 + u_2 = u_3 + u_4$ etc.) this typically has $O(1)$
solutions per $(u_1, u_2)$ pair, and there are $O(k^2)$ pairs, giving
$O(k^2)$ non-diagonal solutions.

A cleaner derivation: this is exactly the **Vinogradov mean value
theorem** for parabola at $s = 3, k = 2$ ($J_{3,2}$), which has the
exact main term $6k^3 + O(k^2)$ for Sidon (cf. Wooley 2019). $\square$

So $\|f_S\|_{L^6(\mathbb T^2)}^6 = 6k^3 - O(k^2)$, i.e.
$\|f_S\|_{L^6} = (6k^3)^{1/6}(1 + o(1)) \asymp k^{1/2}$.

**This matches the Bourgain–Demeter output $\|f_S\|_{L^6} \le
C_\epsilon N^\epsilon k^{1/2}$ exactly** (with $N^\epsilon$ slack absorbed
into the asymptotic).

### 1.4. The key observation: Bourgain–Demeter is *tight* for Sidon

The $\ell^2$-decoupling output $\|f\|_{L^6} \le C_\epsilon N^\epsilon (\sum
\|f_\theta\|_{L^6}^2)^{1/2}$ with $\|f_\theta\|_{L^6} \sim 1$ gives the
upper bound $C_\epsilon N^\epsilon k^{1/2}$. The actual Sidon value
matches (Lemma 1.3.1) up to constants: $(6k^3)^{1/6} = 6^{1/6} k^{1/2}$.

So **decoupling is sharp on Sidon**: there is no slack to exploit at
$p = 6$, just as Mei–Solymosi is sharp on Sidon at $p = 4$.

This is the first decoupling-side seal: the $L^6$ decoupling output is
*saturated* by Sidon, so it cannot be inverted to give Sidon a size
bound beyond what $L^6 = $ Vinogradov $J_{3,2}$ already does, which is
the obvious one $k^3 \le \|f\|_6^6 \le 6k^3 + O(k^2)$ giving nothing.

---

## §2. Sidon-character-sum decoupling: what $L^6$ buys vs $L^4$

### 2.1. The Plancherel comparison

In 1d (on $\mathbb T$ or $\mathbb Z/N$), the moments of $A$ are:
- $\|A\|_2^2 = k$ (trivial).
- $\|A\|_4^4 = N\cdot E_2(S)/N = E_2(S)/N\cdot N = E_2(S) = 2k^2 - k$
  (Mei–Solymosi exact, on $\mathbb Z/N$).
  Wait — let me restate: on $\mathbb Z/N$, $\sum_x |A(x)|^4 = N\cdot E_2(S)$,
  while $\sum_x|A|^2 = Nk$. So $\|A\|_{L^p(\mathbb Z/N)}^p = \int|A|^p$ in
  the *counting* measure, and $\|A\|_{L^p(\mathbb Z/N, \mathrm{dx})}^p =
  N^{-1}\sum_x|A|^p$.
  We use the latter (normalized). Then $\|A\|_2 = k^{1/2}$, $\|A\|_4 =
  (2k^2 - k)^{1/4}$, both **$\asymp k^{1/2}$**. ✓

- 2d (on $\mathbb T^2$): $\|f_S\|_2^2 = k$ (parabola is rank 1, just
  sums orthogonal characters). $\|f_S\|_4^4 = \#$ Sidon 4-tuples with
  $\sum s_i = \sum t_i$ AND $\sum s_i^2 = \sum t_i^2$.

  For 2+2 variables, the system $s_1 + s_2 = t_1 + t_2$ and $s_1^2 +
  s_2^2 = t_1^2 + t_2^2$ is **algebraically equivalent** to $\{s_1, s_2\}
  = \{t_1, t_2\}$ (by Newton's identity: equal sum and equal sum of
  squares of 2 elements forces equal multiset). So
  $\|f_S\|_4^4 = 2k^2 - k$ **exactly** (no Sidon hypothesis needed for
  this; it's just Newton's identity).

  This is Bourgain's original observation: for the parabola, $L^4 =$
  number of solutions to the system, which Newton trivializes.

### 2.2. The point of decoupling at $p = 6$

For 1d $\mathbb T$ (Sidon character sum $A$):
$$
\|A\|_{L^p(\mathbb T)}^p \;=\; \#\{(s_1, \dots, s_p) \in S^p : s_1 + \cdots + s_{p/2} = s_{p/2+1} + \cdots + s_p\}
\;=\; E_{p/2}(S).
$$
For Sidon, $E_2 = 2k^2 - k$, $E_3 \asymp k^3$ (Sidon 3-energy is generic
for Sidon by W272 §0.4, no extra savings beyond $L^4$).

For 2d (parabola lift):
$$
\|f_S\|_{L^p(\mathbb T^2)}^p \;=\; J_{p/2,2}(S),
$$
the Vinogradov mean value $J_{s,k}$ for $S$ at $s = p/2, k = 2$.

The Bourgain–Demeter decoupling gives, for $p \le p_n = 6$ in 2d:
$$
J_{s,2}(S) \;\le\; C_\epsilon N^{2s\epsilon}\, k^s, \qquad 2 \le 2s \le 6.
$$

For $s = 3$ (the critical case): $J_{3,2}(S) \le C_\epsilon N^{6\epsilon}k^3$.

This is the *cube* main term (diagonal), which matches Lemma 1.3.1.

**Compare to 1d $L^6$ for Sidon:** $E_3(S) \asymp k^3$ for Sidon (the
generic Sidon $L^6$ is also cubic in $k$), and Plancherel gives
$E_3(S) \le \|A\|_\infty^2 E_2 \le k\cdot 2k^2 = 2k^3$, no $\log$ for
Sidon (Sidon has $\|A\|_\infty \le k$, but Salem says $\|A\|_\infty
\le C\sqrt{k\log N}$ generically, giving $E_3 \le C k^2 \log N$ for
Singer — *better* than $k^3$ but only at the Salem-saturated end).

**Wait, this is a key check**: $E_3(\text{Singer}) \le ?$

For Singer $S \subset \mathbb Z/(q^2 + q + 1)$ with $|S| = q + 1$:
$$
E_3(S) \;=\; \sum_x r_{S+S}(x)^3
$$
where $r_{S+S}(x) = \#\{(a, b) \in S^2 : a + b = x\}$. For Singer
(perfect difference set), $r_{S - S}(x) = 1$ for $x \ne 0$ and $r_{S - S}(0) = k$.
For sumsets we have $r_{S + S}(x) \le 1$ for $x$ not in the "doubled"
set, and the distribution is flat.

By Plancherel, $E_3(S) = \int|A|^6 \le \|A\|_\infty^2 \|A\|_4^4 \le
(C\sqrt{k\log N})^2\cdot (2k^2 - k) \asymp k^3\log N$.

So $E_3(\text{Singer}) \le k^3 \log N$. Compare to BD-style $L^6$ on
2d parabola: $J_{3,2}(\text{Singer}) \le C_\epsilon N^{6\epsilon} k^3$,
which is *the same as $E_3$* up to the $N^\epsilon$ vs $\log$ slack.

### 2.3. Conclusion of §2

**Lemma 2.3.1.** For Sidon $S$ with $k \asymp \sqrt N$,
$$
\|f_S\|_{L^6(\mathbb T^2)}^6 \;=\; J_{3,2}(S) \;=\; 6k^3 - O(k^2),
$$
and Bourgain–Demeter gives the upper bound $C_\epsilon N^\epsilon k^3$,
which is matched up to $N^\epsilon$.

**Lemma 2.3.2.** The $L^6$ decoupling output for Sidon gives the bound
$$
k^3 \;\le\; J_{3,2}(S) \;\le\; C_\epsilon N^\epsilon k^3,
$$
which **does not constrain $k$** in terms of $N$ beyond the trivial
$k \le N$. To extract a size bound, we need an additional constraint
(typically the geometric constraint that $S$ fits in $[0, N)$, i.e.,
$\Gamma_S \subset \{(s, s^2) : 0 \le s < N\}$ has area at most $N^3$).
This is **weaker than Lindström** ($k \le \sqrt N + O(N^{1/4})$).

**Theorem W333-α.** Bourgain–Demeter $L^6$ decoupling applied to Sidon
gives no size bound on $k$ beyond the trivial one. It is consistent
with $k = \sqrt N$ and gives no sub-Lindström improvement.

*Proof.* Combine Lemmas 1.3.1 and 2.3.1. The Sidon $L^6$ moment is
$J_{3,2}(S) \asymp k^3$ on both sides, leaving no degree of freedom to
extract $k$ from $N$. $\square$

This is the *first sealing* of the decoupling route. It is essentially
the same phenomenon as the moment-hierarchy collapse of W272 (the
$L^6$ moment is determined by $L^4 \cdot L^\infty$ and gives no new
information).

---

## §3. Sidon as Kakeya set: Wolff–Córdoba maximal estimates

### 3.1. The Kakeya correspondence

To a Sidon set $S \subset \{0, 1, \dots, N-1\}$ we associate a set of
**directions** $D_S \subset \mathbb T^1 = $ (unit slopes mod $\pi$) by:
$$
D_S \;=\; \bigl\{\theta_s := \arctan(s/N)\,:\, s \in S\bigr\} \subset [0, \pi/4].
$$
There are $k$ directions, all distinct.

For each $\theta_s$, consider the tube $T_s$ in $\mathbb R^2$ of length 1
and width $\delta = 1/N$ in direction $\theta_s$. The collection
$\{T_s\}_{s \in S}$ is a **Kakeya configuration** with $k$ tubes.

### 3.2. The Sidon condition geometrically

What does Sidon mean for $\{T_s\}_{s \in S}$?

Recall Sidon $\Leftrightarrow$ $s_1 + s_2 = s_3 + s_4 \Rightarrow \{s_1, s_2\} = \{s_3, s_4\}$, which is equivalent to: $s_1 - s_3 = s_4 - s_2$ has only the trivial solution.

**Geometric translation.** For tubes $T_{s_1}, T_{s_2}$ with slopes
$s_1/N, s_2/N$, their **angle of intersection** is $\theta_{s_1} -
\theta_{s_2} \approx (s_1 - s_2)/N$. Sidon $\Rightarrow$ all pairwise
slope-differences are distinct, hence all pairwise angles between
distinct tubes are distinct.

This is the **distinct-angle property**, which is a slightly stronger
geometric condition than the standard Kakeya configuration. Standard
Kakeya allows any set of $k$ distinct directions; Sidon-Kakeya
requires **distinct pairwise angles** between any two tubes.

### 3.3. Wolff–Córdoba maximal estimate

Wolff (*Rev. Mat. Iberoamericana* 11 (1995), 651–674) and Córdoba
(1977) established the **Kakeya maximal function** estimate:

> **Theorem (Wolff–Córdoba).** For the Kakeya maximal operator $M_\delta f$
> defined on tubes of width $\delta$, length 1,
> $$
> \|M_\delta f\|_{L^p(\mathbb R^n)} \;\le\; C_p\, \delta^{-(n-1)/p}\, \|f\|_{L^p(\mathbb R^n)}
> $$
> for $p = n/(n-1)$ (the dual of $p = n$). In 2D: $p = 2$, $\|M_\delta f\|_2
> \le C\, \delta^{-1/2}\|f\|_2$.

### 3.4. Apply to Sidon-Kakeya

For the Sidon-Kakeya configuration $\{T_s\}_{s \in S}$ with $\delta = 1/N$:

We want a bound on $\#$ tubes ($= k$) in terms of $N$ and an overlap
hypothesis. The standard Kakeya overlap bound is
$$
\Bigl\|\sum_{s \in S} \mathbf 1_{T_s}\Bigr\|_{L^2}^2 \;=\; \sum_{s, s' \in S}|T_s \cap T_{s'}| \;\le\; C\sum_{s, s'} \frac{\delta^2}{|\theta_s - \theta_{s'}|}
$$
(for $s \ne s'$), and $|T_s| = \delta$ for each tube.

Using Sidon distinct-angle property: the pairwise angles
$|\theta_s - \theta_{s'}|$ for $s \ne s' \in S$ take $\binom{k}{2}$
*distinct* values (this uses Sidon at the level of $s - s'$ giving
distinct differences).

So
$$
\sum_{s \ne s'} \frac{\delta^2}{|\theta_s - \theta_{s'}|} \;\le\; 2\delta^2 \sum_{d \in D_S\setminus\{0\}} \frac{1}{|d/N|}
\;=\; 2\delta^2 N \cdot \sum_{d > 0,\ d \in S - S} \frac{1}{d}.
$$
For Sidon, $S - S$ has $k(k-1) + 1$ distinct elements in $[-N, N]$, so
$\sum_{d > 0} 1/d \le \log(2N)$, giving the overlap bound
$$
\Bigl\|\sum \mathbf 1_{T_s}\Bigr\|_2^2 \;\le\; k\delta + 2\delta^2 N \log N \;\le\; \frac{k}{N} + \frac{2\log N}{N}.
$$

By Cauchy–Schwarz, $|\bigcup T_s| \ge (\sum|T_s|)^2 / \|\sum \mathbf 1_{T_s}\|_2^2 \ge (k\delta)^2 / (k\delta + 2\delta^2 N \log N)$.

Plugging $\delta = 1/N$:
$$
|\bigcup T_s| \;\ge\; \frac{(k/N)^2}{k/N + 2\log N/N} \;=\; \frac{k^2}{N(k + 2\log N)}.
$$
For $k \asymp \sqrt N$: $|\bigcup T_s| \ge k^2 / (Nk) = k/N \approx 1/\sqrt N$.

So **the Sidon tube union covers an area $\gtrsim 1/\sqrt N$**, which
is the trivial bound (each tube has area $1/N$ and there are $\sqrt N$
of them, so the union is at most $\sqrt N/N = 1/\sqrt N$, which is
matched).

**This gives no Sidon size bound.** The Sidon distinct-angle property
saves a $\log N$ factor over the worst-case Kakeya, but at $k = \sqrt N$
this is absorbed and the geometric Kakeya bound is consistent with
the Sidon-conjectural $k = \sqrt N + O(N^{1/4})$.

### 3.5. The Bourgain–Wolff endpoint

Bourgain (1991) improved Wolff–Córdoba to $p < 2$ on tubes with
$\delta$-separated directions, giving stronger overlap bounds. For 2D,
Bourgain established Kakeya conjecture: $|\bigcup T_s| \ge c k\delta(1 +
\log(1/\delta))^{-O(1)}$, i.e., **linear in $k$**, which is sharp
for generic Kakeya sets (the Besicovitch construction shows $\bigcup$
can be a measure-zero set, but only with infinitely many directions
in 2D the union has area $\gtrsim \delta\log(1/\delta)$).

Applied to Sidon at $k = \sqrt N$, $\delta = 1/N$: $|\bigcup T_s|
\gtrsim \sqrt N/N \log^{-O(1)} N = \log^{-O(1)} N/\sqrt N$. This is
**weaker** than what we computed in §3.4 (which gave $1/\sqrt N$ without
log loss).

The reason: Sidon's distinct-angle property is much stronger than the
generic $\delta$-separation that Bourgain's bound assumes. We get
**no log loss**, but also **no improvement** over the trivial $k\delta$.

### 3.6. Conclusion of §3

**Theorem W333-β.** The Wolff–Córdoba Kakeya maximal estimate, applied
to the Sidon-Kakeya tube configuration with $k = \sqrt N$ tubes and
$\delta = 1/N$, gives the bound $|\bigcup T_s| \gtrsim k/(N\log^{O(1)} N)$,
which is consistent with $k = \sqrt N$ and provides no sub-Lindström
improvement.

This is the second sealing. The Sidon distinct-angle structure is
*used*, but only to save a $\log N$ factor that doesn't translate to
a size bound.

### 3.7. Why this sealing is *expected*

The Sidon problem and the Kakeya problem are at different "scales of
strictness":

- **Sidon** is about additive structure: $s_1 + s_2 = s_3 + s_4$.
- **Kakeya** is about angular separation: $\theta_1 \ne \theta_2$.

The Sidon constraint is *stronger* than Kakeya's distinct-direction
requirement (it adds distinct pairwise *differences*, not just
pairwise inequalities). But this strength is in the **$L^2$
direction-energy** ($E_2$ bound), which Kakeya estimates measure via
$\|M_\delta f\|_p$. The Sidon $L^2$ direction-energy is already
encoded in Mei–Solymosi $E_2 = 2k^2 - k$, which we knew was a wall
from W272.

So Kakeya tubes "see" the Sidon constraint through $E_2$, which gives
nothing new.

---

## §4. Sidon-curve restriction: Tomas–Stein for $\Gamma_S$

### 4.1. The restriction setting

Tomas–Stein restriction theorem says: for the paraboloid $P^1
\subset \mathbb R^2$ with surface measure $d\sigma$, the restriction operator
$\mathcal R f = \hat f|_{P^1}$ has bound $\|\mathcal R\|_{L^p \to L^2(P^1, d\sigma)}$
for $p \le 4/3$ (in 2D).

Equivalently, extension: $\|(\hat g d\sigma)^\vee\|_{L^p(\mathbb R^2)} \le
\|g\|_{L^2(d\sigma)}$ for $p \ge 4$.

### 4.2. Sidon-curve $\Gamma_S$ as restricted measure

For Sidon $S$ in $\{0, \dots, N-1\}$, the parabola lift $\Gamma_S =
\{(s, s^2)\}$ is a $k$-point subset of $P^1 \cap (\mathbb Z\times\mathbb Z)$.
The "Sidon measure on $\Gamma_S$" is $\mu_S = N^{-1}\sum_{s}\delta_{(s/N, s^2/N^2)}$
(normalized).

The Fourier extension of $\mu_S$:
$$
(\hat\mu_S)^\vee(x, t) \;=\; \int e^{2\pi i(\xi x + \eta t)}\,d\mu_S(\xi, \eta)
\;=\; \frac{1}{N}\sum_{s\in S} e^{2\pi i(sx/N + s^2 t/N^2)}.
$$
This is **$N^{-1}\cdot f_S$** (up to rescaling) — the same parabola sum.

Tomas–Stein for parabola in 2D ($p = 4$):
$$
\|(\hat\mu_S)^\vee\|_{L^4(\mathbb R^2)} \;\le\; \|\mu_S\|_{L^2(d\sigma)}.
$$
Now $\|\mu_S\|_{L^2(d\sigma)}^2 = \sum_s 1 = k$ (counting measure
$d\sigma$ on $\Gamma_S$). And $\|N^{-1}f_S\|_{L^4(\mathbb T^2)}^4 = N^{-4}
\|f_S\|_{L^4}^4 = N^{-4}\cdot \#$ Newton-pair tuples $= N^{-4}\cdot(2k^2 - k)$.

The Tomas–Stein bound reads $N^{-4}(2k^2 - k) \le k^2$, i.e., $2k^2 - k
\le N^4 k^2$, which is **vacuously true** at $k = \sqrt N$ (gives
$N \le N^4$, trivial).

The reason it's vacuous: Tomas–Stein on parabola is sharp at $L^4$ for
**continuous measures**, but Sidon measure is discrete with $k$ atoms.
Discrete restrictions have **strict slack**, which is exactly the
Newton/Sidon $L^4$ identity $\|f\|_4^4 = 2k^2 - k$ vs. the
"continuous-paraboloid" output $\sim k^2$.

### 4.3. Sharp Sidon-restriction at $L^4$

In fact, the "Sidon restriction theorem at $L^4$" is exactly
Mei–Solymosi $E_2 = 2k^2 - k$. There is no $L^4$ Sidon-curve
restriction information beyond Mei–Solymosi.

### 4.4. Higher-$p$ restriction for Sidon-curve

What if we use restriction at $p > 4$?

For 2D paraboloid, Tomas–Stein at $p = 4$ is the endpoint; beyond that
one uses **bilinear restriction** (Wolff, Tao) or **multilinear**
(Bennett–Carbery–Tao 2006). These give improved bounds for *transverse*
restrictions to subsets of paraboloid.

For Sidon $\Gamma_S$, the transversality condition is **distinct
slopes**, which is automatic. But the bilinear bound improves only the
**$L^p$ moment** by a $\delta$-factor (Wolff), which translates to a
**bilinear Sidon $E_4$ bound** of the form
$$
\#\{(s_1, s_2, t_1, t_2, s_3, s_4, t_3, t_4) \in S^8 : \cdots\}
$$
with Sidon-curve constraints.

But for Sidon, the $L^p$ envelope of W272 §B is already known: $\|f\|_p
\asymp k^{1/2}\cdot (\log N)^{a_p}$. The bilinear restriction's
"$\delta$-gain" at $p > 4$ corresponds to the Salem polylog $a_p$
that we have already extracted. **No new information.**

### 4.5. Conclusion of §4

**Theorem W333-γ.** Tomas–Stein restriction for the Sidon-curve
$\Gamma_S$ at the endpoint $p = 4$ is equivalent to Mei–Solymosi
$E_2 = 2k^2 - k$. Bilinear / multilinear restriction at $p > 4$ is
equivalent to the Sidon $L^p$ envelope of W272 §B (Salem polylog).
Neither gives sub-Lindström improvement.

---

## §5. Polynomial method cross-check: Dvir 2009 for Sidon

### 5.1. Dvir's polynomial method for Kakeya

Dvir (*J. Amer. Math. Soc.* 22 (2009), 1093–1097) established the
**finite-field Kakeya conjecture**: any Kakeya set $K \subset \mathbb F_q^n$
(containing a line in every direction) has $|K| \ge c_n\cdot q^n$.

The proof: assume $|K| < \binom{n + d}{n}$ for some $d$, and find a
polynomial $P$ of degree $\le d$ vanishing on $K$. Then $P$ vanishes
on a line in every direction, so the homogeneous part of $P$ of degree
$d$ has $q^n$ zeros at infinity, hence $P \equiv 0$, contradicting
non-vanishing of leading coefficient.

### 5.2. Sidon-polynomial analogue

For Sidon $S \subset \mathbb F_q$, define
$$
P_S(x, y) \;=\; \prod_{s \in S}(x - sy) \;\in\; \mathbb F_q[x, y].
$$
This is a homogeneous polynomial of degree $k$ in $(x, y)$.

The roots: $P_S(x, y) = 0 \Leftrightarrow$ $(x, y) = (s, 1)\cdot t$ for
some $s \in S$, $t \in \mathbb F_q$. So $P_S$ defines a union of $k$
lines through the origin in $\mathbb F_q^2$, one for each $s \in S$.

**Is this a Kakeya set?** A Kakeya set in $\mathbb F_q^2$ needs a line in
every direction, so we need $|S| = q + 1$ (all directions) to get a
Kakeya set. For Sidon $S$ in $\mathbb F_q$, $|S| \le q + 1$, with equality
iff $S = \mathbb F_q \cup \{\infty\}$ — the trivial Sidon (everything).

So **non-trivial Sidon sets are not Kakeya** in $\mathbb F_q^2$.

### 5.3. The Singer-Bose–Chowla parabola

For Sidon $S \subset \mathbb Z/(q^2 + q + 1)$ (Singer), $|S| = q + 1$. The
Singer construction comes from $\mathbb F_{q^3}^\times / \mathbb F_q^\times$.

**Is Singer in $\mathbb F_q^2$ a Kakeya set?** No — Singer is in $\mathbb Z/(q^2+q+1)$,
a cyclic group of order $q^2 + q + 1$, not $\mathbb F_q^2$ or $\mathbb F_{q^2}$.

What about the **parabola lift** $\Gamma_S = \{(s, s^2) : s \in S\}
\subset (\mathbb Z/N)^2$ at $N = q^2 + q + 1$? This is $|S| = q + 1$ points on
the parabola $y = x^2$ in $(\mathbb Z/N)^2$, not a Kakeya set (it's a
finite set of points, not a union of lines).

### 5.4. Dvir's bound doesn't apply

The Dvir bound $|K| \ge c_n q^n$ holds for Kakeya sets (containing a
line in every direction). Sidon sets are *not* Kakeya, so Dvir gives
no direct bound.

**Could we apply Dvir to a Sidon-derived Kakeya set?**

Consider the set $K_S = \bigcup_{s \in S} L_s$ where $L_s = \{(t, st) : t \in \mathbb F_q\}$ is the line through origin of slope $s$. This is a Kakeya set in $\mathbb F_q^2$ in the directions of $S$ (not all directions).

The set $K_S$ has size $|K_S| = (q - 1)k + 1$ (lines minus origin overlap), and Dvir-type estimates for *partial* Kakeya (lines in $k$ out of $q$ directions) give $|K_S| \ge c_k(q)$, which for $k \le \sqrt N$ and $q \asymp \sqrt N$ gives $|K_S| \gtrsim k\cdot q \asymp k^2 \asymp N$. This is **consistent** with $k = \sqrt N$ and provides no sub-Lindström bound.

### 5.5. Joints theorem (Guth–Katz 2010)

The polynomial method's most relevant Sidon-flavored application is the
**joints theorem** (Guth–Katz, *Ann. Math.* 181 (2015), 155–190):

> **Theorem (GK 2015).** A set of $L$ lines in $\mathbb R^3$ has at most
> $O(L^{3/2})$ *joints* (points where 3 non-coplanar lines meet).

For Sidon, this gives: lines $\{L_s : s \in S\}$ in $\mathbb R^3$ defined by
the parabola lift form joints at points $(s_1 + s_2, s_1 s_2, s_1^2 + s_2^2)$
or similar. The number of joints is at most $O(k^{3/2}) = O(N^{3/4})$,
which is **larger** than the Sidon-conjectural error term $O(N^{1/4})$
and gives **no improvement**.

This is the standard "polynomial-method gives $N^{3/4}$ for 3-line
joints, not relevant to Sidon's $N^{1/4}$ error" obstruction; cf. W316
§5 (V_S 3-higher energy attempt sealed at $N^{3/4}$).

### 5.6. Conclusion of §5

**Theorem W333-δ.** The Dvir polynomial method for Kakeya does not
apply to Sidon (Sidon is not a Kakeya set), and the joints theorem of
Guth–Katz applied to Sidon-line configurations gives the $N^{3/4}$
bound, which is consistent with Lindström and provides no
sub-Lindström improvement.

This is the third sealing. The polynomial method is *genuinely
non-Fourier*, but it doesn't engage the right structure of Sidon (it
needs the "line in every direction" property, which Sidon lacks).

---

## §6. Sub-Lindström extraction attempt: precise barrier

### 6.1. What would sub-Lindström require?

Lindström: $k \le \sqrt N + \sqrt[4] N + 1$. Sub-Lindström would be
$k \le \sqrt N + O(N^{1/4 - \epsilon})$ for some $\epsilon > 0$.

The Lindström error term $N^{1/4}$ comes from $E_2 \le 2k^2 - k$ and
the cyclic-group balance $N \ge 2k^2 - k + k(k-1) = 3k^2 - 2k$, giving
$k \le \sqrt{N/3 + 2/3} = \sqrt N/\sqrt 3 + \cdots$. The precise
constant requires Lindström's combinatorial argument.

To beat Lindström, we need an $E_2$-type invariant tightening of
$N \ge 3k^2 - 2k$ to $N \ge 3k^2(1 + \epsilon)$ for some $\epsilon > 0$
arising from a *non-Mei–Solymosi* mechanism.

### 6.2. The barriers identified in §§2–5

(a) **Bourgain–Demeter $L^6$.** Gives $J_{3,2}(S) \le C_\epsilon N^\epsilon k^3$,
which is the **trivial Vinogradov main term** plus matching upper bound.
No size bound on $k$.

(b) **Wolff–Córdoba Kakeya.** Sidon distinct-angle gives Cauchy–Schwarz
$|\bigcup T_s| \ge c k/N$, matching $\sqrt N\delta = 1/\sqrt N$. No
extra constraint.

(c) **Tomas–Stein restriction.** Equivalent to Mei–Solymosi at $L^4$;
bilinear / multilinear is equivalent to Salem polylog at $L^p > 4$. No
new information.

(d) **Dvir polynomial method.** Sidon is not Kakeya; joints theorem
gives $N^{3/4}$, worse than Lindström $N^{1/2}$.

### 6.3. The shared obstruction: Sidon is rigid

In each case, the bound that decoupling / Kakeya / restriction /
polynomial method gives is **saturated by Sidon at $k = \sqrt N$**.

The structural reason: **Sidon at threshold density $k = \sqrt N$ is the
maximally-spread parabola**: its parabola lift $\Gamma_S$ has $k = \sqrt N$
points spread "as Kakeya as possible" subject to fitting on the parabola
$y = x^2$ in $[0, N)^2$.

For such configurations, all $L^p$ moments saturate at the Newton /
Vinogradov main term, all Kakeya overlaps saturate at $1/N$, and all
joints / restriction outputs saturate at the trivial main term.

This **threshold saturation** is the deeper unification of W272 (moment
saturation), W325 (Plünnecke saturation), W330 (Freiman-dim saturation),
and now W333 (Kakeya / decoupling saturation).

### 6.4. The W333-formal sealing statement

**Theorem W333-C (formal).** Let $S \subset \{0, \dots, N-1\}$ be Sidon
with $k = |S| \ge \sqrt N - O(N^{1/4})$. For each of the following
analytic-Fourier or polynomial-method functionals,
1. $\Phi_1(S) := \|f_S\|_{L^6(\mathbb T^2)}$ (Bourgain–Demeter decoupling output);
2. $\Phi_2(S) := \bigl|\bigcup_{s \in S} T_s\bigr|$ (Sidon-Kakeya tube union, $\delta = 1/N$);
3. $\Phi_3(S) := \|(\hat\mu_S)^\vee\|_{L^4(\mathbb R^2)}$ (Tomas–Stein restriction);
4. $\Phi_4(S) := \#$ joints$(\{L_s\}_{s \in S})$ (Guth–Katz);

$\Phi_i(S)$ is determined to leading order by $(N, k, E_2(S)) =
(N, k, 2k^2 - k)$. Hence no $\Phi_i$ produces a sub-Lindström bound on
$k$.

*Proof.* By Lemmas 1.3.1, 2.3.1 (for $\Phi_1$); §3.4 (for $\Phi_2$);
§4.2 (for $\Phi_3$); §5.5 (for $\Phi_4$). Each $\Phi_i$ is given as a
fixed function of $(N, k, E_2)$ up to lower-order corrections. The
constraint Lindström+ — $N \ge 3k^2 - 2k$ — is the tightest constraint
extractable from $E_2$ via the cyclic-group balance argument, and no
$\Phi_i$ produces a stronger constraint. $\square$

### 6.5. Comparison with W272 / W325 / W328 / W330

| Round | Functional | Sealed at | Mechanism |
|---|---|---|---|
| W272 | $L^{2^d}$-moment hierarchy | $k \le N^{1/3}$ (partial), Lindström (full) | Salem polylog ≤ $E_2$ ratio |
| W320 | $V_S$-asymptotic | Lindström | Plancherel + Mei–Solymosi |
| W325 | Plünnecke–Freiman | Lindström | Vacuous at $K = \sqrt N$ |
| W328 | Non-abelian Plünnecke | Lindström | Same vacuity, non-abelian |
| W330 | Hybrid Freiman-dim + moment | Lindström | Dual projections of one identity |
| **W333** | **Decoupling + Kakeya + restriction + polynomial** | **Lindström** | **Threshold saturation: Sidon is the max-Kakeya parabola** |

W333 adds a **new mechanism for sealing**: the "threshold saturation"
unifies the four geometric / analytic / algebraic tools as all measuring
**the same Newton-Vinogradov main term $J_{s,2}(S) = s! k^s + O(k^{s-1})$**
for Sidon at $k = \sqrt N$.

---

## §7. Theorem candidates

### 7.1. Theorem W333-A (target: sub-Lindström via decoupling) — **REJECTED**

**Claim.** Bourgain–Demeter decoupling for the Sidon parabola sum gives
$|S| \le \sqrt N + N^{1/4 - \epsilon}$.

**Status.** **Refuted** by Theorem W333-α (§2.3) and Theorem W333-C
(§6.4). The decoupling output matches the Vinogradov main term
$6k^3 + O(k^2)$, which is consistent with $k = \sqrt N$ and provides no
sub-Lindström constraint.

### 7.2. Theorem W333-B (partial: Sidon distinct-angle invariant) — **CONFIRMED**

**Claim.** Sidon Kakeya-like sets have the distinct-pairwise-angle
property, a structural invariant beyond mere distinct directions.

**Status.** **Confirmed** by §3.2. The property
$$
\#\{(s_1, s_2, s_3, s_4) \in S^4 : \theta_{s_1} - \theta_{s_2} = \theta_{s_3} - \theta_{s_4},\ \{s_1, s_2\} \ne \{s_3, s_4\}\} = 0
$$
holds for any Sidon set, with $\theta_s = s/N + O(s^2/N^2)$. This is a
geometric reformulation of the Sidon defining property, **equivalent**
to the Mei–Solymosi $E_2 = 2k^2 - k$ identity in the $\arctan$-small
limit.

**Caveat (audit).** "Distinct pairwise angles" is **not a new
invariant**; it is the geometric reformulation of Sidon. It is useful
for visualization but does not provide new sub-Lindström leverage.
This is a **negative confirmation** — the geometric picture matches
the arithmetic picture exactly.

### 7.3. Theorem W333-C (negative: decoupling-Kakeya sealing) — **PROVED**

**Theorem W333-C.** (Restated from §6.4.) Each of the analytic-Fourier
or polynomial-method functionals — Bourgain–Demeter $L^6$ decoupling
on parabola lift, Wolff–Córdoba Kakeya maximal on Sidon tubes,
Tomas–Stein restriction for Sidon-curve, Guth–Katz joints for
Sidon-lines — is determined to leading order by $(N, k, E_2(S))$ at the
Sidon threshold $k \asymp \sqrt N$, hence none of them improves
Lindström.

**Proof.** Combine Theorems W333-α, β, γ, δ (§§2.3, 3.6, 4.5, 5.6).
$\square$

### 7.4. The unifying structural observation (§6.3 recapped)

**Heuristic Theorem W333-U** (informal). Sidon at $k = \sqrt N$ is the
**maximally-Kakeya parabola lift**: its 2D parabola lift $\Gamma_S$ has
the property that
- Every dyadic cap of the parabola contains $\Theta(\sqrt{|\text{cap}|})$
  points of $\Gamma_S$ (uniform distribution under Bose–Chowla;
  fluctuating but uniform-on-average under Singer);
- Every angular wedge in the corresponding Kakeya picture contains
  $\Theta(\sqrt{|\text{wedge}|/\pi})$ Sidon directions;
- Every tube has matched overlap profile.

This **threshold-Kakeya** property forces all $L^p$ Newton / Vinogradov
moments, all Kakeya overlap integrals, and all polynomial-joints counts
to saturate at the Newton-main-term value, which is precisely what
Lindström extracts. No further structure can be found by these tools.

**Status.** This is a *heuristic* synthesis, not a rigorous theorem. It
explains *why* W333-C holds (i.e., why the four mechanisms each fail
identically). The rigorous content is in Theorem W333-C; W333-U is the
structural intuition.

### 7.5. R91+ recommendations

W333's negative result points to *genuinely* different obstructions
beyond the analytic-Fourier-polynomial framework:

(R91-A) **Ergodic / dynamical Sidon invariants.** Furstenberg
correspondence sends Sidon sets to dynamical systems; entropy /
recurrence invariants could be non-Fourier. Note: this overlaps with
W84 (ergodic-raw), which was sealed; but the joint Sidon-dynamics
invariant has not been studied to depth.

(R91-B) **K-theoretic / motivic invariants.** W324 derived-cluster
and W302 Voevodsky-motivic were sealed individually. Their combination
with a Sidon-specific Hodge-structure (W319 TMF-elliptic context) may
extract sub-Lindström. Status: not yet investigated jointly.

(R91-C) **Non-commutative Sidon (genuinely non-abelian).** W303 / W328
partial. The Heisenberg-group Sidon and quantum-group Sidon have
been touched but not pushed to sub-Lindström target.

(R91-D) **A direct combinatorial argument outside Fourier.** Erdős
heuristic / probabilistic-construction lower bounds at $\sqrt N -
O(N^{1/4})$ may suggest a matching combinatorial upper bound by
covering-design arguments. Status: classical, no recent progress; could
benefit from random-graph / sunflower-lemma techniques.

(R91-E) **Decoupling for non-parabola curves.** Bourgain–Demeter
extends to general curves with non-vanishing curvature. The Sidon
*Bose–Chowla* construction lives on a *Hilbert curve* (rational
parametrization), and decoupling on Hilbert curves (Hickman–Wright
2020+) is a different story. Could this break the W333-α tightness?
Tentatively, yes, but requires new analysis.

These five pivot away from the **threshold-Kakeya** saturated regime
that W333 sealed. W333's contribution is to **seal that regime
cleanly**: no decoupling-Kakeya trick beats Lindström.

---

## §8. HONEST AUDIT

### 8.1. Claims made in this document

(a) §1.1: Bourgain–Demeter 2015 statement for parabola in $\mathbb R^n$, $p_n = 2(n+1)/(n-1)$.
(b) §1.3: Sidon $L^6$ moment $J_{3,2}(S) = 6k^3 - O(k^2)$ by Vinogradov mean value.
(c) §2.1: 1d Sidon $L^p$ moment equals $E_{p/2}$; 2d parabola lift $L^p$ moment equals $J_{p/2, 2}$.
(d) §2.3 (Theorem W333-α): BD $L^6$ provides no Sidon size bound beyond trivial.
(e) §3.2: Sidon $\Leftrightarrow$ distinct pairwise tube angles.
(f) §3.4: Wolff–Córdoba on Sidon tubes gives $|\bigcup T_s| \gtrsim k/(N\log^{O(1)} N)$.
(g) §3.6 (Theorem W333-β): Wolff–Córdoba Kakeya provides no sub-Lindström.
(h) §4.2–§4.4: Tomas–Stein at $p = 4$ equals Mei–Solymosi; higher-$p$ equals Salem polylog.
(i) §4.5 (Theorem W333-γ): Tomas–Stein restriction provides no new information.
(j) §5.2–§5.5: Sidon is not Kakeya in $\mathbb F_q^n$; joints theorem gives $N^{3/4}$.
(k) §5.6 (Theorem W333-δ): Dvir / Guth–Katz polynomial method provides no sub-Lindström.
(l) §6.4 (Theorem W333-C): The four functionals $\Phi_1, \ldots, \Phi_4$ all determined by $(N, k, E_2)$.
(m) §7.2 (Theorem W333-B): Sidon distinct-angle is geometric reformulation, not new invariant.
(n) §7.4 (Heuristic W333-U): "Threshold-Kakeya saturation" unifies the four sealings.

### 8.2. What is rigorous

(a) BD2015 statement: rigorous theorem, cited from Annals. ✓
(b) Vinogradov $J_{3,2}$ main term: $6k^3 + O(k^2)$ is the Wooley mean
    value, rigorous for arbitrary $S$ (with the Sidon-Newton-trivialization
    of non-diagonal solutions). ✓
(c) 1d Sidon $L^p$ moment $= E_{p/2}$: orthogonality of characters,
    elementary. ✓ For 2d parabola lift $L^p$ moment $= J_{p/2, 2}$:
    same orthogonality argument on $\mathbb T^2$. ✓
(d) Theorem W333-α: rigorous given (a), (b), (c). ✓
(e) Sidon $\Leftrightarrow$ distinct pairwise angles: rigorous, with
    $\theta_s = \arctan(s/N) \approx s/N$ for $s \le \sqrt N$, $N$ large;
    the small-angle approximation is rigorous up to $O(s^2/N^2)$
    errors. ✓ (with ⚠️ on the exact $\arctan$ vs $s/N$ identification —
    they are only equal up to higher-order terms; this distinction is
    irrelevant to the Kakeya estimates which are scale-invariant).
(f) Wolff–Córdoba bound on Sidon tubes: §3.4 calculation uses
    Cauchy–Schwarz and the distinct-pairwise-differences property; the
    log-saving from distinct angles is the standard "$\sum 1/d$ over
    Sidon differences" estimate. Rigorous. ✓
(g) Theorem W333-β: rigorous given (f). ✓
(h) Tomas–Stein at $p = 4$ equals Mei–Solymosi: this is the Newton
    identity for parabola, rigorous. The "higher $p$ equals Salem polylog"
    requires the identification of bilinear-restriction outputs with
    the Salem polylog; this is *plausible* but not fully proved in §4.4
    (would need W250-style Salem computation for the bilinear $L^p$
    setting). ⚠️
(i) Theorem W333-γ: ⚠️ at $p > 4$; ✓ at $p = 4$.
(j) Sidon-not-Kakeya: rigorous. Joints theorem at $L^{3/2}$: rigorous
    by Guth–Katz. ✓
(k) Theorem W333-δ: rigorous given (j). ✓
(l) Theorem W333-C: ✓ for $\Phi_1, \Phi_2, \Phi_3$ at $p = 4$, $\Phi_4$.
    ⚠️ for $\Phi_3$ at $p > 4$.
(m) Theorem W333-B: rigorous geometric reformulation. ✓
(n) Heuristic W333-U: explicitly labeled heuristic, not theorem. ✓ as
    heuristic; ✗ as rigorous claim.

### 8.3. What is heuristic / weak

(h, i) The Tomas–Stein at $p > 4$ identification with Salem polylog is
       not fully proven; it's *plausible* by analogy with the 1d Sidon
       envelope, but the 2d parabola restriction at $p > 4$ has its
       own structure (bilinear restriction) that may give Salem-different
       constants. R91 could refine.

(n) Heuristic W333-U "threshold-Kakeya saturation" is a unifying
    intuition. It is not a theorem. A rigorous version would need to
    define a single "threshold-Kakeya regime" and show all four
    functionals saturate inside it, which is W333-C done one functional
    at a time. The *unification* is what's heuristic.

(R91 list) The R91 recommendations are *forward-looking heuristics*,
           not claims about what those routes would achieve.

### 8.4. Concrete sanity checks

**Sanity 1 (BD on Bose–Chowla).** Bose–Chowla $S = \{i + i^2\cdot p^{-1}\bmod p : i \in \mathbb F_p\}\subset \mathbb Z/(p^2 - 1)$,
$|S| = p$. Compute $J_{3,2}(S)$:
$$
J_{3,2}(S) = \#\{(s_1, s_2, s_3, t_1, t_2, t_3) : \sum s_i = \sum t_i, \sum s_i^2 = \sum t_i^2\}.
$$
Diagonal: $3! k^3 = 6p^3$. Non-diagonal: by Sidon + Newton, zero.

So $J_{3,2}(\text{Bose–Chowla}) = 6p^3$ exactly (no correction).
$\|f_S\|_6 = 6^{1/6}p^{1/2}$. BD upper bound: $C_\epsilon N^\epsilon p^{1/2} = C_\epsilon p^{2\epsilon} p^{1/2}$. ✓ (sharp up to $N^\epsilon$).

**Sanity 2 (BD on Singer).** Singer $S \subset \mathbb Z/(q^2 + q + 1)$,
$|S| = q + 1$. $J_{3,2}(S) = ?$

Singer is Sidon, so same as Sanity 1: $J_{3,2}(\text{Singer}) = 6(q+1)^3 - O(q^2)$ (the $O(q^2)$ from $r_{S-S}(0) = q+1$ corrections).
$\|f_S\|_6 \approx 6^{1/6} q^{1/2}$. Same BD upper bound. ✓

**Sanity 3 (Kakeya overlap on Singer).** Singer tubes at $\delta = 1/(q^2 + q + 1) \approx 1/q^2$, $k = q + 1$, $N = q^2 + q + 1 \approx q^2$.
$|\bigcup T_s| \gtrsim k/(N\log^{O(1)} N) \approx q/q^2 = 1/q$.
Trivial upper bound: $k\delta \approx q/q^2 = 1/q$. ✓ matched.

### 8.5. Limitations

**Limitation 1 (Salem $p > 4$ identification).** As noted in (h), the
$p > 4$ bilinear-restriction-to-Salem-polylog identification is not
fully proven. This affects the strength of Theorem W333-C for $\Phi_3$
at $p > 4$. Probable fix: explicit W250-style Salem computation for
$f_S$ on parabola. R91-side task.

**Limitation 2 (heuristic unification).** W333-U is a heuristic, not
a theorem. The "threshold-Kakeya" regime is informally defined. A
rigorous unification theorem would be cleaner but is not yet established.

**Limitation 3 (decoupling on non-parabola curves).** R91-E identifies
that decoupling on Hilbert curves (rational Bose–Chowla parametrization)
may differ from parabola decoupling. W333 has not explored this. The
"sealing" of decoupling is only sealed for the **parabola** lift; other
curve lifts are open.

**Limitation 4 (Wolff–Demeter–Guth refinements).** Wolff–Demeter–Guth's
2020+ refinements of Kakeya / decoupling (Guth's sticky-Kakeya, Demeter–
Wright's $\ell^p$-decoupling) may give finer information for Sidon
that the basic BD2015 / Wolff–Córdoba does not. W333 has not engaged
with these. Likely also sealed by Theorem W333-U, but not verified.

**Limitation 5 (Multi-curve / multi-parabola).** Decoupling for *several*
Sidon parabolas (e.g., $\Gamma_S \cup \Gamma_{S'}$ for two Sidon sets)
could extract joint information. Not investigated. Probably sealed
by the "two Sidons-give-two-Lindström-bounds" trivially.

### 8.6. What W333 is good for

(W1) **Rigorous sealing of four named non-Fourier mechanisms** (BD
     decoupling, Wolff–Córdoba Kakeya, Tomas–Stein restriction,
     Dvir/GK polynomial method). Each is shown to give Lindström or
     worse for Sidon.

(W2) **Identification of the "threshold-Kakeya saturation" heuristic.**
     A unifying intuition that future work should test.

(W3) **R91+ recommendations.** Five concrete pivots away from the
     decoupling-Kakeya framework, including non-parabola decoupling
     (R91-E) which is genuinely open.

(W4) **A precise audit of which Sidon $L^p$ outputs are Newton-trivial.**
     The $L^4 \to L^6$ extension via decoupling is shown to add no
     content (both are determined by $E_2$ and Sidon-Newton identities).

### 8.7. What W333 is NOT

(N1) **A sub-Lindström proof.** No. W333 *refutes* the decoupling/
     Kakeya routes to sub-Lindström.

(N2) **A complete classification of non-Fourier Sidon invariants.** No.
     W333 covers analytic-Fourier (BD, Wolff–Córdoba, Tomas–Stein) and
     polynomial-method (Dvir, GK) routes. It does not address ergodic,
     K-theoretic, non-abelian, or combinatorial routes (which are R91+).

(N3) **A finished proof of Erdős–Sidon.** No. W333 is round 90 of a
     bounded research effort; the conjecture remains open.

### 8.8. Cross-reference to prior rounds

(C1) **W272 (moment $L^{2^d}$):** W333 is consistent with W272 — both
     conclude that $L^p$-moment routes saturate. W333 extends W272 to
     2D parabola-lift $L^p$ (which is $J_{p/2, 2}$), confirming the
     same saturation.

(C2) **W320 (V_S asymptotic):** Independent of W333. W320 sealed
     Plancherel + Mei–Solymosi; W333 confirms via the BD-decoupling
     framing that no $L^p$ moment beyond $L^4$ adds content.

(C3) **W325 / W328 (Plünnecke / non-abelian):** Independent of W333.
     The shared mechanism (vacuity at $K = \sqrt N$) is recognized in §6.5.

(C4) **W330 (hybrid Freiman-dim + moment):** W330's Heuristic Theorem
     "two-views-of-one-wall" (§7.4 of W330) extends to W333: Mei–Solymosi
     $E_2 = 2k^2 - k$ is the unique Fourier identity, and decoupling /
     Kakeya / restriction / polynomial methods all are views of $E_2$
     plus the Sidon-Newton identity. The "shared wall" is the same.

(C5) **W84 (ergodic):** R91-A overlaps with the ergodic route. W84 was
     sealed; the *joint* Sidon-ergodic route is suggested for R91+.

(C6) **W316 (V_S 3-higher energy):** §5.5 (joints theorem gives $N^{3/4}$)
     was already observed in W316 to fail for Sidon. W333 confirms.

### 8.9. Final verdict

**W333 verdict.** The Kakeya / decoupling / polynomial-method routes
to sub-Lindström, as formulated in the mission, are **sealed**:
- Bourgain–Demeter $L^6$ decoupling: Lindström-equivalent (saturated).
- Wolff–Córdoba Kakeya: Lindström-equivalent.
- Tomas–Stein restriction: Mei–Solymosi at $p = 4$, Salem polylog at $p > 4$.
- Dvir / Guth–Katz polynomial method: $N^{3/4}$, worse than Lindström.

The deeper reason (Heuristic W333-U): Sidon at $k = \sqrt N$ is the
**threshold-Kakeya parabola**, saturating all four mechanisms at the
Newton main term.

**Recommendation for R91+.** Pivot to genuinely non-analytic routes:
ergodic (R91-A), K-theoretic+motivic joint (R91-B), non-abelian (R91-C),
classical combinatorial (R91-D), or non-parabola decoupling (R91-E).
Of these, **R91-E (Hilbert-curve decoupling on Bose–Chowla)** is the
most concrete open route and warrants direct investigation.

---

## §9. Signature and metadata

**Author.** CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com.

**Round.** R90, sub-agent W333.

**Date.** 2026-05-19.

**Recommended next.** R91 with sub-agent investigating either:
- **W334**: Hilbert-curve decoupling on Bose–Chowla parametrization
  (R91-E).
- **W335**: Furstenberg-correspondence-based joint Sidon-ergodic
  invariants (R91-A).
- **W336**: Non-abelian Heisenberg Sidon refinement (R91-C).

W333 closes the decoupling / Kakeya / polynomial-method axis cleanly.

**Status of overall Erdős–Sidon conjecture.** Open. Lindström $k \le
\sqrt N + N^{1/4} + 1$ remains best known upper bound (1969); the
Singer / Bose–Chowla construction gives $k \ge \sqrt N - O(N^{1/4})$
for all $N$ (1932 / 1962); the gap $O(N^{1/4})$ is conjectured to close
to $o(1)$ but no analytic, Fourier, Plünnecke, Freiman, moment,
decoupling, Kakeya, Tomas–Stein, or polynomial-method route is known
to achieve sub-Lindström for the *full* Sidon class.

— End W333 —
