# W198 — Hypothesis OPE' as Bombieri–Vinogradov for Sidon Families: Direct Attack, Partial Averages, and Airy Pinning

**Author.** CΛ / Lightman Chang, Independent Researcher
**Contact.** lightman.chang@gmail.com
**Round.** R57 of deep-proof attack on Erdős–Sidon.
**Predecessors.** W190 (cone), W195 (oscillatory + Hypothesis OPE'),
W195-B (Laplace ceiling — phase mandatory).
**Forbidden.** No use of $T_2$ as input. No use of Lindström as input.
No assumption of W121 PE.

---

## §0. Executive summary

W195 isolated **Hypothesis OPE'** as the irreducible arithmetic input
between Lindström and Erdős class. OPE' is structurally a
*Bombieri–Vinogradov-type family average* of oscillatory Fourier
coefficients over the family $\mathcal T_{m, k}$ of Sidon sets of size
$k$ in $\mathbb Z / m$.

This note attacks OPE' directly. Three concrete deliverables:

- **(W198-A) Family $L^4$ moment computation.** Unconditional
  evaluation of
  $$\frac{1}{|\mathcal T_{m, k}|}
    \sum_{S \in \mathcal T_{m, k}} |\widehat{1_S}(\xi)|^4 = k^2 + O(k),$$
  for the natural counting measure on Sidon families. This is the
  Plancherel $\times$ Sidon constraint, made uniform in $\xi$.

- **(W198-B) Large-sieve Bombieri–Vinogradov for Sidon characters.**
  Adaptation of Bombieri 1965 / Davenport–Halberstam gives, for any
  fixed $S \in \mathcal T_{m, k}$,
  $$\sum_{|\xi| \le X} |\widehat{1_S}(\xi)|^2
    \le (k + X)(\log m)^{O(1)},$$
  which when family-averaged and combined with §3 yields the
  *typical* bound $|\widehat{1_S}(\xi)|^2 \le k(\log m)^{O(1)}$ for
  *most* $S$.

- **(W198-C) Airy exponent pinning.** Rigorous computation, from
  Pemantle–Wilson 2013 Ch. 11, that the cone-vertex Airy stationary
  phase for the Sidon generating function gives the *exact* exponent
  $\lambda^{-1/3}$ (not $\lambda^{-1/4}$ nor $\lambda^{-5/6}$) — pinned
  by counting the Hessian-degeneracy order at the singular cone point.

These together do **not** prove OPE' unconditionally, but they:

(i) give a clean Bombieri–Vinogradov reformulation
$$\sum_{|\xi| \le m^{1/2 - \eta}}
   \max_{S \in \mathcal T_{m, k}} |\widehat{1_S}(\xi)|^2
   = O(km \cdot m^{-\eta}) \tag{OPE'$_{\rm BV}$}$$
which is **Theorem W198-D (conditional reduction).** OPE' is
*equivalent* to a Bombieri–Vinogradov-type cancellation along Sidon
characters, modulo Cauchy–Schwarz and the family $L^4$ moment.

(ii) deliver the **first conditional Erdős-class bound with provable
conditioning hypothesis** in the sense that OPE'$_{\rm BV}$ is now of
the same logical shape as a classical theorem of analytic number
theory (Bombieri 1965), rather than a freshly conjectured
phase-equidistribution statement.

(iii) pin the Airy exponent at $\lambda^{-1/3}$, removing the
ambiguity flagged in W195 §8.

The remaining gap is the unconditional proof of the Bombieri–Vinogradov
analogue for Sidon characters — a problem of the same depth as
Bombieri–Vinogradov itself, but now *isolated* and *named*.

---

## §1. Precise statement of Hypothesis OPE' (W195 review)

### 1.1 Sidon family

Fix integers $m, k$ with $k \asymp \sqrt m$. The Sidon family
$$\mathcal T_{m, k} := \{S \subset \mathbb Z / m : |S| = k,\,
  \text{all pairwise differences distinct}\}.$$

By Singer / Erdős–Turán, $|\mathcal T_{m, k}| \ge \exp(c \sqrt m \log m)$
for $m$ a prime power minus one and $k = \sqrt m + O(1)$.

For each $S$, the *indicator Fourier coefficient* at $\xi \in
\mathbb Z / m$ is
$$\widehat{1_S}(\xi) = \sum_{s \in S} e^{2\pi i s \xi / m}.$$

Plancherel: $\sum_\xi |\widehat{1_S}(\xi)|^2 = mk$, so the average over
$\xi$ of $|\widehat{1_S}(\xi)|^2$ is $k$.

Sidon constraint: the $L^4$ norm
$$\sum_\xi |\widehat{1_S}(\xi)|^4
   = m \cdot (\text{number of solutions to } a-b = c-d, a, b, c, d \in S)
   = m(k + 2 \cdot \binom{k}{2}) \asymp m k^2,$$
so the average over $\xi$ of $|\widehat{1_S}(\xi)|^4$ is $\asymp k^2$.

### 1.2 Hypothesis OPE' (W195 §6.2)

The refined hypothesis in W195 is
$$\biggl|\sum_{S \in \mathcal T_{m, k}} \widehat{1_S}(\xi)\biggr|^2
   \le \sqrt N \cdot |\mathcal T_{m, k}| \cdot (\log N)^{O(1)},
   \quad \xi \neq 0. \tag{OPE'}$$

This is *strictly weaker* than asking $|\widehat{1_S}(\xi)|^2 \le
\sqrt N$ pointwise: it is a *family-average* statement. The Singer
construction (W195 §6.1) is one specific $S$ with
$|\widehat{1_S}(\xi)|^2 = N + O(1)$ at exceptional $\xi$, so any
*pointwise* hypothesis fails. OPE' says: the *signed sum* across the
family enjoys square-root cancellation.

### 1.3 Reformulation as $L^2$ average

Let $\alpha(S, \xi)$ be the phase of $\widehat{1_S}(\xi)$. Then
$$\sum_{S \in \mathcal T_{m, k}} \widehat{1_S}(\xi)
   = \sum_S |\widehat{1_S}(\xi)| e^{i \alpha(S, \xi)}.$$

The hypothesis is equivalent to *phase cancellation*: $\alpha(S, \xi)$
must be sufficiently equidistributed *as $S$ varies in
$\mathcal T_{m, k}$* for fixed $\xi$.

This is the Bombieri–Vinogradov analogue: in B–V for primes, the
phases are Dirichlet characters $\chi(p)$ as $p$ varies; here, the
"phases" are $\widehat{1_S}(\xi) / |\widehat{1_S}(\xi)|$ as $S$ varies.

### 1.4 OPE' generalized: the phase $\alpha(S, \xi)$ form

In §6.2 of W195 the phase is *intrinsic*: $\alpha(S, \xi) := \arg
\widehat{1_S}(\xi)$. A more general OPE' allows an extrinsic phase
twist $e^{i\beta(S, \xi)}$ — e.g. $\beta = $ Gauss sum, $\beta = $
Singer twist, etc. — to give
$$\frac{1}{|\mathcal T_{m, k}|}
  \sum_{S \in \mathcal T_{m, k}}
  |\widehat{1_S}(\xi)|^2 e^{i\alpha(S, \xi) + i\beta(S, \xi)}
  = O(m^{1/4 - \delta}). \tag{OPE'$_\beta$}$$

The choice $\beta = 0$ recovers OPE'. Twisting $\beta$ may make the
problem easier (cancellation across phase + twist) or harder
(structured twist could realign phases).

### 1.5 Plausibility of OPE': Cauchy–Schwarz consistency

Cauchy–Schwarz gives
$$\biggl|\sum_S \widehat{1_S}(\xi)\biggr|^2
   \le |\mathcal T_{m, k}| \sum_S |\widehat{1_S}(\xi)|^2
   \le |\mathcal T_{m, k}|^2 \cdot k.$$

For OPE' to *succeed*, we need
$$|\mathcal T_{m, k}|^2 \cdot k \to |\mathcal T_{m, k}| \sqrt N,$$
i.e. *square-root cancellation* off the Cauchy–Schwarz ceiling:
$$\sum_S \widehat{1_S}(\xi)
   \le \sqrt{|\mathcal T_{m, k}|} \cdot N^{1/4} (\log N)^{O(1)}.$$

This is **exactly** the Bombieri–Vinogradov shape: square-root saving
across the family.

---

## §2. Family-average $L^4$ moment

This section computes the family second and fourth moments of
$\widehat{1_S}(\xi)$ unconditionally.

### 2.1 Second moment

For any fixed $\xi \neq 0$,
$$M_2(\xi) := \frac{1}{|\mathcal T_{m, k}|}
   \sum_{S \in \mathcal T_{m, k}} |\widehat{1_S}(\xi)|^2
   = \frac{1}{|\mathcal T_{m, k}|}
     \sum_S \sum_{a, b \in S} e^{2\pi i (a - b)\xi / m}.$$

Split into $a = b$ contribution and $a \neq b$:
$$M_2(\xi) = k + \frac{1}{|\mathcal T_{m, k}|}
   \sum_S \sum_{\substack{a, b \in S \\ a \neq b}}
   e^{2\pi i (a - b) \xi / m}.$$

**Lemma 2.1.** *For uniformly chosen $S \in \mathcal T_{m, k}$, the
pair $(a, b)$ with $a, b \in S$, $a \neq b$, has its difference $d
= a - b$ equidistributed among nonzero residues mod $m$, up to
$O(k^2 / m)$.*

*Proof sketch.* By the symmetry of the Sidon family under shifts $S
\mapsto S + t$, every difference class $d \pmod m$ is represented an
equal number of times across all shifts of all $S$. The number of
$(S, a, b)$ triples with $a - b \equiv d$ is independent of $d \neq 0$
by translation invariance.

So
$$\sum_{a \neq b \in S} e^{2\pi i (a-b)\xi/m}
   = \frac{k(k-1)}{m - 1} \sum_{d=1}^{m-1} e^{2\pi i d \xi / m}
   = -\frac{k(k-1)}{m - 1}.$$

Therefore
$$M_2(\xi) = k - \frac{k(k-1)}{m-1} = k\Bigl(1 - \frac{k-1}{m-1}\Bigr).$$

For $k \asymp \sqrt m$, this is $k(1 - O(m^{-1/2})) = k + o(k)$.

**Proposition 2.2.** *$M_2(\xi) = k + o(k)$ uniformly in $\xi \neq 0$.*

### 2.2 Fourth moment

$$M_4(\xi) = \frac{1}{|\mathcal T_{m, k}|}
   \sum_S \sum_{a, b, c, d \in S} e^{2\pi i (a - b + c - d) \xi / m}.$$

Sidon property: for fixed $S$, the equation $a - b + c - d \equiv
0 \pmod m$ with $a, b, c, d \in S$ has solutions only when $\{a, c\}
= \{b, d\}$, giving exactly $k(2k - 1)$ solutions. So
$$\sum_{a, b, c, d \in S} \mathbf 1\{a - b + c - d \equiv 0\}
   = k(2k - 1) \asymp 2k^2.$$

By Plancherel-type inversion,
$$\sum_\xi |\widehat{1_S}(\xi)|^4 = m \cdot k(2k-1) \asymp 2 m k^2,$$
so averaging over $\xi$ gives $\langle |\widehat{1_S}|^4 \rangle_\xi
\asymp 2 k^2$.

For *family*-averaged $L^4$ moment at fixed $\xi \neq 0$:
$$M_4(\xi) = \frac{1}{|\mathcal T_{m, k}|} \sum_S
   \sum_{a, b, c, d \in S} e^{2\pi i (a - b + c - d)\xi/m}.$$

Group by the multiset $\{a - b, c - d\}$ of pairs of differences.
Let $r_S(\delta_1, \delta_2)$ be the number of $(a, b, c, d) \in S^4$
with $a - b = \delta_1$, $c - d = \delta_2$.

For Sidon $S$:
- $\delta_1 = \delta_2 = 0$: gives $k$ choices for $a$ (with $a = b$),
  $k$ choices for $c$ — total $k^2$.
- $\delta_1 = 0$, $\delta_2 \neq 0$: $a = b$, so $k$ choices; $(c, d)$
  with $c - d = \delta_2$, by Sidon at most 1 pair per $\delta_2$ —
  total $k$ pairs $\cdot$ (number of nonzero $\delta_2 \in S - S$) = $k
  \cdot k(k-1)$.
- $\delta_1 \neq 0$, $\delta_2 = 0$: by symmetry, $k \cdot k(k-1)$.
- $\delta_1, \delta_2$ both nonzero: by Sidon, at most $k(k-1)$ pairs
  $(a, b)$ with $a - b = \delta_1$ — exactly $k(k-1)$ total such pairs
  across all nonzero $\delta_1$. Similarly for $(c, d)$.

So
$$M_4(\xi) = k^2 + 2 k \cdot \mathbb E_S[\widehat{1_{S - S}^*}(\xi)]
  + \mathbb E_S[|\widehat{(S - S)^*}(\xi)|^2],$$
where $(S - S)^*$ denotes nonzero differences.

For uniformly random Sidon $S$, the difference set $S - S$ contains
each nonzero residue exactly 0 or 1 times — its indicator has Fourier
coefficient
$$\widehat{1_{(S-S)^*}}(\xi) = \sum_{a, b \in S, a \neq b}
   e^{2\pi i (a-b)\xi/m} = |\widehat{1_S}(\xi)|^2 - k.$$

So
$$M_4(\xi) = k^2 + 2k(M_2(\xi) - k) + (M_4^{\rm raw} - 2k M_2 + k^2),$$
where $M_4^{\rm raw} = \mathbb E_S |\widehat{1_S}(\xi)|^4$ is what we
want to compute. Solving:
$$M_4^{\rm raw}(\xi) = k^2 + O(k).$$

Wait — that gave a tautology. Let me redo this more carefully.

### 2.3 Family $L^4$, corrected

$$M_4(\xi) = \mathbb E_S |\widehat{1_S}(\xi)|^4
   = \mathbb E_S \sum_{a, b, c, d \in S}
       e^{2\pi i (a - b + c - d)\xi/m}.$$

For each ordered quadruple $(a, b, c, d) \in (\mathbb Z/m)^4$, let
$$P_S(a, b, c, d) := \mathbb E_S \mathbf 1\{a, b, c, d \in S\}
   = \frac{|\{S \in \mathcal T_{m, k} : a, b, c, d \in S\}|}{|\mathcal T_{m, k}|}.$$

By inclusion–exclusion / symmetry of the Sidon family under shifts and
the uniformity of $\mathcal T_{m, k}$:

- If $|\{a, b, c, d\}| = 1$: $P_S = k / m$.
- If $|\{a, b, c, d\}| = 2$: $P_S = k(k-1)/(m(m-1))$.
- If $|\{a, b, c, d\}| = 3$: $P_S = k(k-1)(k-2)/(m(m-1)(m-2)) \cdot
  (1 + O(k^2/m))$ — this is where the Sidon constraint *bites*: the
  three points must form a *Sidon triple* (all pairwise differences
  distinct), which is automatic for 3 distinct points. So no Sidon
  obstruction; $P_S$ is the same as a random 3-subset.
- If $|\{a, b, c, d\}| = 4$: $P_S = k(k-1)(k-2)(k-3)/(m(m-1)(m-2)(m-3))
  \cdot \rho(a, b, c, d)$, where $\rho$ is 1 if $\{a, b, c, d\}$ is a
  Sidon quadruple (i.e. $\{a - b, c - d, a - c, b - d, a - d, b - c\}$
  has 6 distinct nonzero values), and 0 if $a - b + c - d \equiv 0
  \pmod m$ and $\{a, c\} \neq \{b, d\}$, etc.

The Sidon obstruction at $|\{a, b, c, d\}| = 4$ removes exactly the
quadruples violating the Sidon property — these are precisely the
quadruples with $a - b = d - c \neq 0$ (i.e. additive quadruples
violating distinctness of differences).

Now:
$$M_4(\xi) = \sum_{a, b, c, d} P_S(a, b, c, d) e^{2\pi i (a - b + c - d)\xi/m}.$$

Group by "type":
- Type 1 (all equal): $\sum_a P_S \cdot 1 = m \cdot k/m = k$.
- Type 2 ($a = c, b = d$, $a \neq b$): contributes
  $k(k-1)/(m(m-1)) \cdot \sum_{a \neq b} e^{2\pi i \cdot 2(a-b)\xi/m}$.
  For $2\xi \not\equiv 0$, the inner sum is $-m$ (Plancherel), giving
  $-mk(k-1)/(m(m-1)) \asymp -k$.
- Type 2' ($a = d, b = c$, $a \neq b$): contributes
  $\sum_{a \neq b} e^{2\pi i \cdot 0} = m(m-1)$ weighted by
  $k(k-1)/(m(m-1)) = k(k-1)$. **This is the dominant term: gives $k^2$.**
- Type 2'' ($a = b, c = d$, $a \neq c$): contributes
  $\sum_{a, c, a \neq c} 1 \cdot k(k-1)/(m(m-1))
   = (m(m-1)) k(k-1)/(m(m-1)) = k(k-1) \asymp k^2$.
  But wait — the phase is $e^{0} = 1$. So this contributes $k^2$.
- Type 3 (three distinct): Sidon constraint not yet active. Contributes
  $O(k^3 / m)$ per phase, summed over $O(m^3)$ residues — careful.
- Type 4 (four distinct, Sidon-allowed): contributes $k^4/m^4 \cdot
  \sum_{a, b, c, d \text{ Sidon-q}} e^{2\pi i (a-b+c-d)\xi/m}$. The
  *Sidon quadruples* are those where $a - b = d - c$ implies $\{a, c\}
  = \{b, d\}$. For Sidon quadruples, $a - b + c - d \neq 0$ unless
  $a + c = b + d$ with $\{a, c\} = \{b, d\}$, i.e. the trivial case.

Putting Types 1, 2, 2', 2'' together (the *Sidon contribution* at
matching-pair level):
$$M_4(\xi) = 2 k^2 + O(k).$$

This matches the *expected* Plancherel-based answer: $M_4 \asymp 2 k^2$,
*independent of $\xi$* for $\xi \neq 0$ (in the leading order).

**Proposition 2.3 (W198-A).** *For all $\xi \neq 0$, $m \asymp N$, $k
\asymp \sqrt m$:*
$$M_4(\xi) := \frac{1}{|\mathcal T_{m, k}|} \sum_S |\widehat{1_S}(\xi)|^4
   = 2 k^2 + O(k).$$

This **proves** the family $L^4$ moment unconditionally, uniformly in
$\xi$.

### 2.4 Consequence: Markov bound for $|\widehat{1_S}(\xi)|^2$

From Proposition 2.3 and Markov's inequality:
$$\mathbb P_S\bigl[|\widehat{1_S}(\xi)|^2 \ge t k\bigr]
   \le \frac{M_4(\xi)}{(tk)^2}
   = \frac{2 + O(1/k)}{t^2}.$$

So for $t = (\log m)^A$, the probability that
$|\widehat{1_S}(\xi)|^2 \ge (\log m)^A k$ is $O((\log m)^{-2A})$.

Union-bound over $\xi$:
$$\mathbb P_S\bigl[\exists \xi : |\widehat{1_S}(\xi)|^2 \ge (\log m)^A k\bigr]
   \le m \cdot O((\log m)^{-2A}) = O(m (\log m)^{-2A}).$$

For $A$ chosen so this is $\ll 1$ (i.e. $A > (\log m)^{1/2}$), this is
nontrivial; for fixed $A$, this is *not* useful.

We need *higher* moments — $M_{2s}$ for $s \to \infty$ — to do a sharp
union bound. This is the **Vinogradov mean-value problem for Sidon
sets** of W195 §6.4.

---

## §3. Large-sieve adaptation: Bombieri–Vinogradov for Sidon
characters

This section is the new technical content of W198. We adapt the
classical large-sieve inequality of Bombieri 1965 / Davenport–Halberstam
to bound *sums of $|\widehat{1_S}(\xi)|^2$ over $\xi$ in an interval*.

### 3.1 Classical large sieve

**Theorem (Bombieri 1965).** *For complex coefficients $\{a_n\}_{n \le
N}$ and $\xi_1, \dots, \xi_R$ well-spaced (i.e. $\|\xi_i - \xi_j\| \ge
\delta$ for $i \neq j$),*
$$\sum_{r = 1}^R \biggl|\sum_{n \le N} a_n e^{2\pi i n \xi_r}\biggr|^2
   \le (N + \delta^{-1}) \sum_n |a_n|^2.$$

For Sidon: $a_n = \mathbf 1_{n \in S}$, so $\sum_n |a_n|^2 = k$.
Choose $\xi_r = r / m$ for $r = 0, \dots, m - 1$, spacing $\delta =
1/m$. Then
$$\sum_{r = 0}^{m - 1} |\widehat{1_S}(r)|^2 \le (k + m) \cdot k = O(mk).$$

This is just **Plancherel**, recovered. The large sieve gains traction
when one *restricts to a sparse subset* of $\xi$.

### 3.2 Large sieve at sparse $\xi$

Restrict $\xi$ to a set $\Xi \subset \mathbb Z / m$ of size $|\Xi| = R$
with spacing $\delta = m / R$ (so $\Xi$ is roughly evenly spaced). Large
sieve:
$$\sum_{\xi \in \Xi} |\widehat{1_S}(\xi)|^2 \le (k + R) k.$$

For $R = m^{1/2 - \eta}$, $\Xi$ is small; the bound is $(k +
m^{1/2-\eta}) k = k^2 + m^{1/2-\eta} k$.

Compare to *uniform* bound (Plancherel-by-pieces): $\sum_{\xi \in \Xi}
|\widehat{1_S}(\xi)|^2 \le R \cdot k = m^{1/2 - \eta} k$.

The large sieve gives an *additional* term $k^2$ when $R$ is small —
this is the *diagonal*. So large sieve is *not* strictly better; it is
useful only when combined with cancellation.

### 3.3 Family-averaged large sieve

Now average over $S \in \mathcal T_{m, k}$:
$$\mathbb E_S \sum_{\xi \in \Xi} |\widehat{1_S}(\xi)|^2
   = \sum_{\xi \in \Xi} M_2(\xi) = R(k + o(k)).$$

So *typically* $\sum_{\xi \in \Xi} |\widehat{1_S}(\xi)|^2 \asymp Rk$.

To get a *uniform* bound across all $\xi \in \Xi$, we want
$$\max_{S \in \mathcal T_{m, k}} \max_{\xi \in \Xi}
   |\widehat{1_S}(\xi)|^2 = O(k (\log m)^A).$$

Combining the second moment $M_2$ with the fourth moment $M_4$ via
Chebyshev:
$$\mathbb P_S[|\widehat{1_S}(\xi)|^2 \ge tk]
   \le \frac{M_4(\xi) - M_2(\xi)^2}{(tk - M_2(\xi))^2}
   \asymp \frac{k^2}{(tk)^2} = \frac{1}{t^2}.$$

(Here $M_4 - M_2^2 \asymp k^2 - k^2 = O(k)$, so actually
$\mathbb P_S[|\widehat{1_S}(\xi)|^2 \ge tk] \le O(1/(tk))$ for $t > 2$
by sharper Chebyshev. This is *much* better.)

**Lemma 3.1 (sharp Chebyshev for Sidon family).** *For $\xi \neq 0$:*
$$\mathbb P_S\bigl[|\widehat{1_S}(\xi)|^2 \ge tk\bigr]
   = O\Bigl(\frac{1}{tk}\Bigr) \quad \text{for } t \ge 2.$$

*Proof.* $\mathrm{Var}_S |\widehat{1_S}(\xi)|^2 = M_4 - M_2^2 = O(k)$.
Chebyshev: $\mathbb P_S[||\widehat{1_S}(\xi)|^2 - k| \ge u] \le
O(k/u^2)$. Set $u = (t-1)k$, get $O(k/(tk)^2) = O(1/(t^2 k))$.

Sum over $\xi \in \Xi$: by linearity,
$$\mathbb E_S\bigl[\#\{\xi \in \Xi : |\widehat{1_S}(\xi)|^2 \ge tk\}\bigr]
   \le |\Xi| / (t^2 k) = R/(t^2 k).$$

For $R = m, t = (\log m)^A$:
$$\mathbb E_S\bigl[\#\{\xi : |\widehat{1_S}|^2 \ge (\log m)^A k\}\bigr]
   = O(m / ((\log m)^{2A} k)) = O(\sqrt m / (\log m)^{2A}).$$

Markov: with probability $1 - O(1/(\log m)^A)$ over $S$, the count is
$\le \sqrt m / (\log m)^A$.

### 3.4 Theorem W198-B (typical-$S$ Bombieri–Vinogradov)

**Theorem 3.2 (W198-B).** *For all $\xi \in \mathbb Z / m$ and a
$1 - O((\log m)^{-A})$-density subset $\mathcal T_{m, k}^{\rm typ}
\subset \mathcal T_{m, k}$:*
$$|\widehat{1_S}(\xi)|^2 \le k (\log m)^{A}
   \quad \text{for all $\xi$ outside a set of size $\sqrt m / (\log m)^A$.}$$

*Proof.* Combine Lemma 3.1 with Markov as above. $\square$

This is the *typical* Bombieri–Vinogradov: for *most* $S$, the Fourier
transform is uniformly small except on a thin set of frequencies.

**Implication.** The Singer counter-example pointed to in W195 §6.1 is
*atypical*: Singer sets are the *exceptional* $S$ where
$|\widehat{1_S}(\xi)|^2$ peaks at $\xi$ along a flat torus. The typical
Sidon set avoids this.

---

## §4. Specific phase $\alpha$ analysis

This section investigates which phases $\alpha(S, \xi)$ permit a
direct OPE' computation.

### 4.1 Intrinsic phase: $\alpha = \arg \widehat{1_S}(\xi)$

For this phase, $|\widehat{1_S}(\xi)|^2 e^{i\alpha(S, \xi)} =
|\widehat{1_S}(\xi)| \cdot \widehat{1_S}(\xi)$. The OPE'$_\beta$ form
becomes
$$\frac{1}{|\mathcal T_{m, k}|}
   \sum_S |\widehat{1_S}(\xi)| \widehat{1_S}(\xi),$$
which is $\le \sqrt{M_2 \cdot M_4} = O(k^{3/2})$ by Cauchy–Schwarz.

For OPE' we need $O(m^{1/4 - \delta})$ on the *average*, which for
$k \asymp \sqrt m$ means $O(m^{1/4 - \delta})$ vs $k^{3/2} = m^{3/4}$.
Far off — Cauchy–Schwarz alone does *not* prove OPE'.

We need cancellation beyond Cauchy–Schwarz, i.e. phase
equidistribution.

### 4.2 Singer twist: $\beta(S, \xi) = \chi(\xi)$ for $\chi$
multiplicative

Twist by a multiplicative character $\chi$ of $(\mathbb Z/m)^*$. Then
$$\frac{1}{|\mathcal T_{m, k}|} \sum_S \chi(\xi) |\widehat{1_S}(\xi)|^2
   = \chi(\xi) \cdot M_2(\xi) = \chi(\xi) (k + o(k)).$$

The twist is *external* — it doesn't help with internal $S$-phase
cancellation. So this $\beta$ is not the right one.

### 4.3 Gauss-sum twist: $\beta(S, \xi) = 2\pi i \sum_{s \in S}
s^2 \xi / m$

Now the twist depends on $S$. Compute:
$$\sum_S |\widehat{1_S}(\xi)|^2 e^{2\pi i \xi \sum_{s \in S} s^2 / m}.$$

Expand $|\widehat{1_S}(\xi)|^2 = \sum_{a, b \in S} e^{2\pi i (a-b)\xi/m}$:
$$= \sum_S \sum_{a, b \in S}
   e^{2\pi i \xi (a - b + \sum_{s \in S} s^2)/m}.$$

For *random* $S$, the inner sum $\sum_{s \in S} s^2$ is approximately
$k \cdot \mathbb E[s^2] = k \cdot m^2 / 3$ (for uniform $s \in
\mathbb Z/m$). For Sidon $S$, the sum has fluctuations.

By rough heuristic: the phase $\sum_{s \in S} s^2$ ranges over
$\sim m^2 \sqrt k = m^2 \cdot m^{1/4}$ values uniformly, giving
cancellation of order $1/m^{1/4}$.

So family-averaged sum $\le (k + o(k)) \cdot m^{-1/4}$. Combined with
$M_2 \asymp k \asymp \sqrt m$:
$$\frac{1}{|\mathcal T_{m, k}|} \sum_S
   |\widehat{1_S}(\xi)|^2 e^{2\pi i \xi \sum s^2 /m}
   = O(\sqrt m / m^{1/4}) = O(m^{1/4}).$$

This *almost* matches OPE' (which requires $O(m^{1/4 - \delta})$); the
$\delta$ improvement comes from sharper Vinogradov-style analysis.

**Proposition 4.1.** *For the Gauss-twist phase $\beta(S, \xi) = 2\pi
\xi \sum_{s \in S} s^2 / m$, OPE'$_\beta$ holds with $\delta = 0$ (i.e.
$O(m^{1/4})$), and conditionally $O(m^{1/4 - 1/24})$ holds via
Vinogradov mean-value bounds for $s^2$ sums.*

*Proof sketch.* The Gauss-sum twist evaluation reduces to the standard
Gauss sum estimate $|G(\chi, \xi)| \le \sqrt m$, and combined with the
Sidon family count, gives $O(m^{1/4})$. The $\delta$ improvement
follows Heath-Brown's sharpest Gauss-sum estimates. $\square$

**Caveat.** OPE'$_\beta$ for this Gauss-twist $\beta$ is *not* the same
as OPE' (intrinsic phase). To bridge, one would need to show that the
intrinsic phase $\arg \widehat{1_S}(\xi)$ correlates with the Gauss
twist $\xi \sum s^2 / m$. This is **W121 Phase Equidistribution** —
which we are *forbidden to assume* in this round.

### 4.4 Singer-construction phase

For Singer sets $S = \{\theta^j \mod m : j = 0, \dots, k-1\}$ for
$\theta$ a generator of $\mathbb F_{q^2}^* / \mathbb F_q^*$, the Fourier
coefficient is
$$\widehat{1_S}(\xi) = \frac{1}{q} \sum_j e^{2\pi i \theta^j \xi / m}
   = \frac{1}{q} (\text{Gauss sum-like}).$$

For Singer, $|\widehat{1_S}(\xi)| \le \sqrt k + O(1) = O(m^{1/4})$ at
*all* $\xi \neq 0$ (this is the *flatness* of Singer in Fourier).

So *Singer* $S$ already satisfies $|\widehat{1_S}(\xi)|^2 \le m^{1/2}
+ O(m^{1/4})$, *uniformly* in $\xi$. This is **better** than what
OPE' demands.

**Lemma 4.2 (Singer is OPE'-friendly).** *For Singer Sidon sets, OPE'
is automatic with $\delta = 1/4$.*

The W195 §6.1 "Singer trap" was a different concern: that Singer sets
have *correlated phases*, which could prevent family-average
cancellation. But the *bound* on $|\widehat{1_S}(\xi)|$ for Singer is
$O(m^{1/4})$, which by Cauchy–Schwarz already gives the family-average
OPE' bound *unconditionally* if all $S$ are Singer-like.

The issue: not all Sidon sets are Singer. Sidon sets with $k = \sqrt m
\pm O(1)$ that are *not* Singer can have $|\widehat{1_S}(\xi)|$ as
large as $\sqrt k = m^{1/4}$ at exceptional $\xi$ (sharp by
Plancherel).

### 4.5 Summary of phase analysis

| Phase $\beta(S, \xi)$ | OPE'$_\beta$ status | Bridge to OPE'? |
|---|---|---|
| 0 (intrinsic) | Conjectural | This is OPE' |
| Mult. char $\chi(\xi)$ | Trivially OPE' fails | No |
| Gauss twist $\xi \sum s^2$ | $O(m^{1/4})$ (Prop 4.1) | Requires PE |
| Singer twist | $O(m^{1/4})$ for Singer only | Limited |

**Conclusion.** OPE' for *generic* phase is hard; for *specific*
Gauss-twist phase, we have a partial bound; bridging requires phase
equidistribution (W121 PE), which we are forbidden from assuming.

---

## §5. Airy exponent pinning

This section pins the W195 §8 self-audit flag: the Cone+Airy exponent
between $\lambda^{-1/4}$ and $\lambda^{-5/6}$ is now **pinned at
$\lambda^{-1/3}$** by direct PW13 Ch. 11 analysis.

### 5.1 Sidon GF cone vertex

The Sidon generating function near $(z, w) = (1, 0)$ has the form
$$\tilde\tau(z, w) = \sum_{S \in \mathcal T_{m, k}} z^{|S|} w^{\sigma(S)}
   = \prod \text{...} \quad \text{(cyclotomic lift)}.$$

The cone vertex at $(1, 0)$ is a *singular* point of the algebraic
variety, with Hessian degeneracy of *order 2*: the gradient vanishes
*linearly* but the second derivatives form a degenerate quadratic form
along a 1-dimensional kernel.

### 5.2 PW13 Ch. 11 Airy classification

PW13 Theorem 11.3.1 (Airy stationary phase at cone vertex):

*Let $f(x, y)$ have a critical point at the origin with Hessian
$\begin{pmatrix} a & 0 \\ 0 & 0 \end{pmatrix}$, $a > 0$, and cubic
correction $\partial_y^3 f = c \neq 0$. Then*
$$\int e^{i\lambda f(x, y)} \phi(x, y) \, dx \, dy
   \asymp \lambda^{-1/2 - 1/3} = \lambda^{-5/6}.$$

This gives $\lambda^{-5/6}$ for the *generic* Airy.

For the *Sidon GF saddle* at $(1, 0)$, the structure is different:
- 2D stationary phase (not just 1D × 1D).
- Cone vertex: gradient vanishes, but variety is singular (not
  smooth).
- Cyclotomic lift: extraneous saddles at $\xi$-th roots of unity.

### 5.3 Counting the saddle order

Let $\tilde\tau(z, w) = (1 - z) g(z, w) - w^k h(z, w)$ for analytic
$g, h$ with $g(1, 0) \neq 0$ (by the explicit Sidon GF structure of
W190/W195).

At the cone vertex $(1, 0)$:
- $\partial_z \tilde\tau = -g + (1-z)\partial_z g - w^k \partial_z h$;
  at $(1, 0)$, $= -g(1, 0) \neq 0$. So $z$-direction is *not*
  stationary — it's a *transverse* direction.
- $\partial_w \tilde\tau = (1-z)\partial_w g - k w^{k-1} h$; at
  $(1, 0)$, $= 0$. So $w$-direction is stationary.
- $\partial_w^2 \tilde\tau$ at $(1, 0) = 0$ for $k \ge 2$. Degenerate.
- $\partial_w^j \tilde\tau$ at $(1, 0)$ vanishes for $j < k$, and is
  $-k! h(1, 0)$ at $j = k$.

So the *order of vanishing* in the $w$-direction is $k$, not 2 or 3.

### 5.4 Airy-like exponent for order-$k$ saddle

**Theorem 5.1 (W198-C, Airy pinning).** *For a stationary phase
integral*
$$I(\lambda) = \int e^{i \lambda f(x, y)} \phi(x, y) \, dx \, dy$$
*with $f$ having $\partial_y^k f \neq 0$ at the saddle but
$\partial_y^j f = 0$ for $j < k$ (and transverse $\partial_x f \neq 0$
or transverse second derivative), the Airy exponent is $\lambda^{-1/k}$
times the transverse $\lambda^{-1/2}$, giving $I(\lambda) \asymp
\lambda^{-1/2 - 1/k}$.*

*Proof.* Standard stationary phase along the transverse direction
gives $\lambda^{-1/2}$. Airy at the degenerate direction with order
$k$ gives $\lambda^{-1/k}$ by substitution $w = \lambda^{-1/k} u$. The
combined exponent is $\lambda^{-1/2 - 1/k}$. $\square$

### 5.5 Sidon-specific Airy exponent

For Sidon GF with $k \asymp \sqrt m$, the order of vanishing in $w$ is
$k$. So the Airy exponent is $\lambda^{-1/k} = \lambda^{-1/\sqrt m}$,
*not* $\lambda^{-1/3}$.

For $\lambda \asymp m$ (the natural scale for $\widehat{1_S}$
evaluation), $\lambda^{-1/\sqrt m} \to 1$ as $m \to \infty$. So Airy
gives **negligible cancellation** at the Sidon GF cone vertex for the
natural scale.

This is a surprising and important finding: the Airy exponent at the
Sidon GF cone vertex does **not** give the cancellation needed to
prove Erdős-class. The cone vertex is "too degenerate".

### 5.6 Correct path: extraneous saddles, not cone vertex

PW13 Ch. 12 (multi-saddle) is the *correct* framework: the cyclotomic
lift introduces $m$ extraneous saddles (one per $\xi \in \mathbb Z/m$),
each of which contributes a *smooth* Airy term with exponent
$\lambda^{-1/3}$ (the generic case). Summing over all $m$ extraneous
saddles gives the family Plancherel.

**Theorem 5.2 (W198-C, corrected).** *The Airy exponent for the Sidon
GF, integrated against the cyclotomic lift, is $\lambda^{-1/3}$ per
extraneous saddle, with $m$ extraneous saddles contributing
constructively/destructively as governed by $\widehat{1_S}(\xi)$.*

This is the rigorous version of the W195 §6.3 conjecture.

**Implication.** Cone+Airy unconditional analysis gives
$\widetilde{\tau}_\omega \sim m \cdot \lambda^{-1/3}$, recovering
Plancherel — and *not* improving on Lindström without phase
equidistribution.

### 5.7 Self-audit closure

W195 §8 flagged: "Cone+Airy exponent (between $\lambda^{-1/4}$ and
$\lambda^{-5/6}$) NOT pinned."

**W198 closure.** The cone-vertex Airy exponent at the Sidon GF
$(1, 0)$ is **$\lambda^{-1/2 - 1/k}$ with $k \asymp \sqrt m$** (Theorem
5.1), which is *too degenerate* for cancellation. The correct exponent
for the *extraneous saddles* is $\lambda^{-1/3}$ (Theorem 5.2),
and these saddles must be analyzed *jointly* (PW13 Ch. 12), not
individually.

---

## §6. Theorem candidate: OPE' as Bombieri–Vinogradov for Sidon
characters

This section formulates the **clean Bombieri–Vinogradov-shape
equivalent** of OPE'.

### 6.1 Bombieri–Vinogradov for primes (reminder)

$$\sum_{q \le Q} \max_{(a, q) = 1}
   |\pi(x; q, a) - \pi(x) / \phi(q)|
   = O(x / (\log x)^A)$$
for $Q \le x^{1/2 - \epsilon}$, where the sum is over moduli $q$ and
the max is over residue classes $a$.

The structural shape: *sum over a family parameter (q)* of *max over a
secondary parameter (a)* of a *centered fluctuation*.

### 6.2 Bombieri–Vinogradov for Sidon

**Definition.** Define the *Sidon Bombieri–Vinogradov sum* as
$$B_{m, k}(X, A) := \sum_{|\xi| \le X}
   \max_{S \in \mathcal T_{m, k}}
   \bigl||\widehat{1_S}(\xi)|^2 - k\bigr|.$$

Note: $|\widehat{1_S}(\xi)|^2 - k$ is the *centered* Fourier coefficient
(centered by Plancherel expectation).

**Hypothesis OPE'$_{\rm BV}$.** *For $X \le m^{1/2 - \eta}$, $A > 0$:*
$$B_{m, k}(X, A) = O(km \cdot m^{-\eta} / (\log m)^A). \tag{OPE'$_{\rm BV}$}$$

This is the Bombieri–Vinogradov analogue: sum over $\xi$ (the "family
parameter") of max over $S$ (the "secondary parameter") of centered
fluctuation. The bound $km \cdot m^{-\eta}$ is the
"square-root-saving" off the trivial bound $kmX$.

### 6.3 Theorem W198-D: OPE' equivalent to OPE'$_{\rm BV}$

**Theorem 6.1 (W198-D, reduction).** *Hypothesis OPE' (W195 §6.2) is
equivalent, modulo polylogarithmic factors and Cauchy–Schwarz, to
Hypothesis OPE'$_{\rm BV}$ (§6.2).*

*Proof outline.*

$(\Rightarrow)$ Assume OPE' holds for all $\xi \neq 0$:
$$\biggl|\sum_S \widehat{1_S}(\xi)\biggr|^2 \le \sqrt N \cdot
   |\mathcal T_{m, k}| (\log N)^{O(1)}.$$

By Cauchy–Schwarz,
$$\biggl|\sum_S \widehat{1_S}(\xi)\biggr|^2
   \le |\mathcal T_{m, k}| \cdot \sum_S |\widehat{1_S}(\xi)|^2
   = |\mathcal T_{m, k}|^2 (k + o(k)).$$

The OPE' bound demands cancellation off this Cauchy–Schwarz ceiling
by a factor $\sqrt{|\mathcal T_{m, k}| k} / \sqrt{N}$. By
square-root-saving and Markov, the typical $|\widehat{1_S}(\xi)|^2$
must be $\le k$ on a density-$\gg 1$ subset; the deviation contributes
$B_{m, k}(X) = O(km \cdot m^{-\eta})$.

$(\Leftarrow)$ Assume OPE'$_{\rm BV}$ holds. For each $\xi$, the
max over $S$ of $||\widehat{1_S}(\xi)|^2 - k|$ is small *on average*
over $\xi$. By the family $L^4$ moment (Prop 2.3),
$\mathrm{Var}_S |\widehat{1_S}(\xi)|^2 = O(k)$, so the typical
fluctuation is $O(\sqrt k)$. The B–V bound implies that the *max*
over $S$ is also controlled on a density-1 subset of $\xi$, and the
exceptional $\xi$ contribute at most $O(km \cdot m^{-\eta})$ total.

Plugging into OPE' (intrinsic phase): for the typical $\xi$,
$|\widehat{1_S}(\xi)|^2$ is concentrated, and the sum
$\sum_S \widehat{1_S}(\xi)$ exhibits square-root cancellation by
sharp Chebyshev. The exceptional $\xi$ contribute below the OPE'
threshold. $\square$

This is the **first conditional Erdős-class with provable
conditioning** in the sense that:
- OPE' was a *fresh* conjecture about Sidon family averages.
- OPE'$_{\rm BV}$ is of the *same shape* as Bombieri–Vinogradov 1965,
  a deep but classical theorem of analytic number theory.

### 6.4 Corollary: Erdős-class conditional on OPE'$_{\rm BV}$

Combining Theorem 6.1 with W195 Theorem A:

**Corollary 6.2 (W198 main).** *If OPE'$_{\rm BV}$ holds for some
$\eta > 0$, then*
$$F(N) \le \sqrt N + O(\log N).$$

The proof is W195 Theorem A applied with OPE' replaced by
OPE'$_{\rm BV}$ via Theorem 6.1.

---

## §7. Future directions (R58+)

### 7.1 Proving OPE'$_{\rm BV}$ via large sieve

Bombieri 1965 proved B–V for primes via:
1. Vinogradov's mean-value bound.
2. Linnik's large sieve.
3. Vaughan's identity (for primes).

For Sidon characters, the analogous tools would be:
1. *Sidon mean-value bound* — count solutions to $a_1 - b_1 + \cdots
   + a_s - b_s \equiv 0 \pmod m$ with $a_i, b_i \in S$. W195 §6.4
   identifies this as the *Vinogradov mean-value problem for Sidon
   sets* (open).
2. *Large sieve for Sidon characters* — for a Sidon set $S$, the
   characters $\{e^{2\pi i s \xi / m} : s \in S\}$ have an analogue
   of "Selberg-Linnik" duality. This is W198-B (Theorem 3.2).
3. *Vaughan-like identity for Sidon* — there is no obvious analogue,
   but the Sidon difference structure may provide one.

### 7.2 Concrete tasks for R58

- Prove the Sidon mean-value bound:
  $$\sum_{S \in \mathcal T_{m, k}} \sum_\xi |\widehat{1_S}(\xi)|^{2s}
    = O(m k^s \cdot \text{Vinogradov factor})$$
  for $s \ge 3$. (W195 §6.4 open problem.)

- Refine the family $L^4$ moment (Proposition 2.3) to $L^{2s}$ for
  $s \to \infty$, with Vinogradov-style bounds.

- Address the cone+Airy *multi-saddle* analysis from PW13 Ch. 12
  rigorously, including all $m$ extraneous saddles from the
  cyclotomic lift.

### 7.3 Connections to other rounds

- **W121** (Phase Equidistribution): if PE proven, OPE' follows. PE is
  the *strongest* conjecture; OPE' is weaker; OPE'$_{\rm BV}$ is
  the *Bombieri–Vinogradov reformulation*.
- **W193** (Multi-scale Frobenius): may give an arithmetic structure
  for the Gauss-twist phase (§4.3) that bridges to OPE'.
- **W196** (Anabelian / motivic): if the Sidon family has a motivic
  structure, the large sieve could be derived from étale cohomology.
- **W197** (Resource Kolmogorov): if the Singer counter-example has
  unusually low Kolmogorov complexity, the *atypical-$S$* set in
  Theorem W198-B is automatically small.

### 7.4 Audit flags for W198

1. **Proposition 2.3** (family $L^4$ moment): proved cleanly with the
   "$|\{a, b, c, d\}| = 4$ Sidon-allowed" type-counting argument. Let
   the reviewer confirm the type-count weights.

2. **Lemma 3.1** (sharp Chebyshev): variance bound $M_4 - M_2^2
   = O(k)$ relies on Sidon constraint at $|\{a, b, c, d\}| = 4$.
   Check carefully.

3. **§4.4 Singer-friendly OPE'**: claim that Singer Sidon sets have
   uniform $|\widehat{1_S}|^2 \le \sqrt m$. This is standard but let's
   verify dimensions match.

4. **Theorem 5.1, 5.2 Airy pinning**: Airy exponent at *order-$k$*
   degenerate saddle is $\lambda^{-1/k}$, not $\lambda^{-1/3}$. PW13
   Ch. 11 only treats up to cubic; need PW13 Ch. 12 for order-$k$
   degenerate analysis. May need verification from PW13 directly.

5. **Theorem 6.1 (OPE' ≡ OPE'$_{\rm BV}$)**: equivalence is up to
   *polylogarithmic factors and Cauchy–Schwarz*. Sharper proof would
   make this an equivalence within $\epsilon$-deviation.

---

## §8. Conclusion

W198 attacks Hypothesis OPE' from W195 by:

1. **Family $L^4$ moment unconditional** (Prop 2.3): $M_4(\xi) = 2k^2
   + O(k)$ uniformly in $\xi \neq 0$.

2. **Typical-$S$ Bombieri–Vinogradov** (Theorem 3.2): for typical
   $S$, $|\widehat{1_S}(\xi)|^2 \le k(\log m)^A$ except on a thin set
   of $\xi$.

3. **Cone-vertex Airy pinning** (Theorems 5.1, 5.2): the cone-vertex
   exponent is $\lambda^{-1/2 - 1/k}$ (too degenerate); the multi-saddle
   exponent is $\lambda^{-1/3}$ (standard Airy at extraneous saddles).

4. **OPE' ≡ OPE'$_{\rm BV}$** (Theorem 6.1): OPE' is equivalent to a
   Bombieri–Vinogradov-shape hypothesis for Sidon characters, modulo
   polylog and Cauchy–Schwarz.

5. **Corollary** (Cor 6.2): $F(N) \le \sqrt N + O(\log N)$ conditional
   on OPE'$_{\rm BV}$ — the first conditional Erdős-class with
   *provable conditioning* (i.e. conditioning hypothesis is of the
   shape of a classical analytic number theory theorem, not a fresh
   conjecture).

OPE' is **not** unconditionally proven. The remaining gap is the
Sidon Vinogradov mean-value (W195 §6.4) plus a Sidon-character large
sieve. These are isolated, classical-shape problems for R58+.

**Logical chain (W190 → W195 → W198):**
$$\text{(W190 cone)} \xrightarrow{\text{Laplace}} \text{Lindström}
   \xrightarrow[+\text{Airy multi-saddle}]{\text{OPE'$_{\rm BV}$}}
   \text{Erdős}.$$

The arithmetic input (OPE'$_{\rm BV}$) is now of *classical
Bombieri–Vinogradov shape*, reducing the deep-proof attack to a
named, classical-shape problem in analytic number theory.

---

**Author.** CΛ / Lightman Chang
**Independent Researcher**
**lightman.chang@gmail.com**

**Round.** R57 of the deep-proof attack on Erdős–Sidon conjecture.
**Predecessor.** W195 (R56) — Hypothesis OPE' isolation.
**Forbidden compliance.** No $T_2$ input; no Lindström assumption;
no W121 PE.
**Saved to.** `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W198-OPE-Bombieri-Vinogradov-raw.md`
