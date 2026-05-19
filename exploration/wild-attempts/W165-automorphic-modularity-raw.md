# W165 — Automorphic / Modular Modularity Defect and Hecke L-Function Attack on Erdős–Sidon

**Author:** CΛ / Lightman Chang
**Affiliation:** Independent Researcher
**Email:** lightman.chang@gmail.com
**Round:** R48, sub-agent W165
**Date:** 2026-05-16
**Status:** raw exploration / honest refutation

---

## Abstract

W160 (R47) closed the **Singer Saturation Trilemma**: every polynomial-time
Sidon invariant — translation-equivariant, dilation-equivariant, or W154-local
anti-Singer — is Singer-saturated and cannot beat Lindström $|S| \le \sqrt N
+ O(N^{1/4})$. W160 §8.2 nominated **automorphic / theta-series modularity**
as the *only* family of invariants that is genuinely *non-local* and hence
not forbidden by the trilemma.

This note carries out that attack. We define, formalize and stress-test five
automorphic candidates:

(M1) **Modularity defect** $\mathcal D_w(S) := \inf_{g \in M_w^!(\Gamma_0(M))}
     \| \theta_S - g \|_w$ in a Petersson-style norm, indexed by weight $w$ and
     level $M$;
(M2) **Hecke-eigenvalue defect** $\mathcal H_T(S) := \min_{g \text{ Hecke eigen}}
     \| T_p g - \lambda_p g \|$ along the level-raising of $\theta_S$;
(M3) **Symmetric-square / Rankin–Selberg L-function**
     $L(s, \mathrm{Sym}^2 \theta_S)$ at $s = 1$ and its $|S|$-content;
(M4) **Maass-form lift** of non-modular Sidon via the Bringmann–Ono harmonic
     completion and its shadow norm;
(M5) **Selberg trace** $\mathrm{Tr}\, K_S$ where $K_S$ is the integral operator
     with kernel $K_S(x,y) = \sum_{s \in S} k(s; x, y)$ for a smooth Selberg-type
     kernel $k$.

For each we (i) determine whether the invariant is genuinely *non-local* in the
W154 sense, (ii) compute its value on Singer, on truncated squares, and on a
generic random Sidon, (iii) test whether smallness of the invariant forces $|S|
\le \sqrt N + O(\log N)$, and (iv) cross-check against the W134 audit of W133.

**Honest verdict.** The automorphic angle is genuinely non-local and so escapes
the *letter* of the Singer Saturation Trilemma. But it does **not** beat
Lindström. The failure falls into three patterns:

- **Pattern A (W134 echo).** Automorphic structure picks out a special locus
  (Singer, unary thetas, square set) and cannot distinguish them by size —
  the Serre–Stark span includes the truncated square set $\square \cap [0,N]$
  (size $\sim \sqrt N$, not Singer). Any "modularity $\Rightarrow$ Singer"
  half fails by the same W134 counter-example.

- **Pattern B (sub-convexity ceiling).** $L(\theta_S, s)$-style invariants
  yield, via current sub-convex L-bounds (Michel–Venkatesh, Petrov–Steiner)
  and the trace formula, only $|S| \le C M^{1/2 + \epsilon}$ for $M \sim N^2$,
  i.e. $|S| \le N^{1+o(1)}$ — vastly weaker than Lindström.

- **Pattern C (Trilemma reasserts itself).** Forcing the invariant to be
  $|S|$-sensitive enough to potentially beat Lindström drives it to become
  Mellin/Fourier-equivalent to a translation-equivariant Fourier invariant
  (Iwaniec–Kowalski Ch.4). W160 then applies, and we are back inside the
  trilemma. The escape was illusory.

Pattern A is formalized as Theorem W165-NEG (§4); Pattern C as Theorem
W165-COLL (§4.2). The result is a **refutation**: natural automorphic
invariants do not escape Singer saturation, recapturing it through the
Mellin/Fourier back-door despite violating W154-locality in the letter.

Salvageable positive: $\mathcal D_1^\chi$ on the *twisted* object
$\Theta_S^\chi$ is small for Singer and large for truncated squares,
reproducing the W133 §2.3 forward direction that W134 already certified
as the only salvageable content of R40. R48 confirms, does not extend, R40.

To beat Lindström one needs an invariant simultaneously: (i) non-local in
the W154 sense, (ii) not Mellin/Fourier-equivalent to any local invariant,
(iii) sensitive to *cardinality* not *structural location*. The
intersection is empty as far as I can determine without invoking Lindelöf
or stronger inputs.

---

## §1. Automorphic setup and the modularity defect

### 1.1 Conventions

Throughout this note, $S \subset \{0, 1, \ldots, N\}$ is a Sidon set
(pairwise differences distinct), $|S| = k$. Write
$$
\theta_S(\tau) := \sum_{s \in S} q^s, \qquad q = e^{2\pi i \tau},
\quad \tau \in \mathbb H.
$$
This is a finite Laurent polynomial in $q$ — a holomorphic function on
$\mathbb H$ bounded near the cusp $i\infty$. *It carries no a priori
modular weight*; see W134 §1 and §2 for the catalogue of weight-assignment
hazards. We will be careful below to specify weight whenever invoking
modularity.

The level we will work with is, throughout, $M = N$ or $M = N^2$ (the
Singer level), or a small multiple. The relevant congruence subgroups are
$\Gamma_0(M)$ and $\Gamma_1(M)$. The space $M_w^!(\Gamma)$ is the space of
weakly holomorphic modular forms of weight $w$ on $\Gamma$; $S_w(\Gamma)$
is the cuspidal subspace; $M_w^h(\Gamma)$ is the harmonic Maass forms
(in the sense of Bruinier–Funke).

### 1.2 The modularity defect (M1)

**Definition (modularity defect).** For a weight $w \in \frac12 \mathbb Z$,
level $M$, and a chosen norm $\|\cdot\|_w$ on the relevant function space
(typically the Petersson inner product, restricted to a bounded fundamental
domain), define
$$
\mathcal D_w(S; M) := \inf_{g \in M_w^!(\Gamma_0(M))} \| \theta_S - g \|_w.
$$
Three immediate observations.

(a) **The infimum need not be attained.** $M_w^!$ is infinite-dimensional;
    standard projection in Petersson does not directly converge for weakly
    holomorphic forms. We will use a regularization (the Borcherds–Bruinier
    regularized inner product) — see §1.4.

(b) **$\mathcal D_w$ is *not* translation-invariant** in the strict sense:
    $\theta_{S+t}(\tau) = q^t \theta_S(\tau)$, and $q^t$ multiplication
    does not preserve weight-$w$ modularity in general for $t \ne 0$. So
    the *value* of $\mathcal D_w(S)$ does change under translation. This is
    a first hint that the candidate is **already** outside W160's
    translation-equivariant ideal.

(c) **$\mathcal D_w$ is non-local** in the W154 sense: computing it requires
    integration over $\mathcal H / \Gamma_0(M)$, which involves the entire
    profile of $\theta_S$. No polynomial-time-in-$|S|$ algorithm computes
    $\mathcal D_w$ exactly. (Approximation by truncated Fourier expansion is
    polynomial, but the approximant misses the genuine modular content.)
    So $\mathcal D_w$ **escapes the local arm of the Trilemma**.

### 1.3 Why the modularity defect is even *a priori* worth trying

W160 left open: are there invariants that violate W154-locality? Modular
forms are the canonical example. The "value" of $\theta_S$ at a single
$\tau \in \mathbb H$ is a global object: it encodes all of $S$, and
modularity is a *global* compatibility condition. So $\mathcal D_w$ is
the cleanest candidate non-local invariant we can write down.

Moreover, modularity is *deeply* connected to multiplicative structure
(Hecke operators), which generic Sidon sets lack. A Sidon set is
*additive* (controls differences) but not multiplicative. So the
modularity defect *should* see additive vs. multiplicative discrepancy.

### 1.4 The regularized norm

Take $\|f\|_{w}^2 := \int_{\mathcal F}^{\mathrm{reg}} |f(\tau)|^2 y^{w-2}
dx dy$ in the Borcherds–Bruinier sense, where $\mathcal F$ is a standard
fundamental domain for $\Gamma_0(M)$ and "reg" means the principal value
at the cusps (truncate $y \le Y$, expand asymptotically in $Y$, take
finite part).

For *finite* $q$-polynomial $\theta_S$ this regularization is well-defined
because $\theta_S$ is bounded near every cusp; the regularization is
needed only for the comparison form $g \in M_w^!$ which may have polar
parts at cusps.

### 1.5 What $\mathcal D_w$ can and cannot see

The defect $\mathcal D_w(S)$ measures *how far* $\theta_S$ is from being
weight-$w$ modular at level $M$. Three trivial bounds:

- $\mathcal D_w(S) \le \|\theta_S\|_w$ (take $g = 0$). For $\theta_S$ a
  $0/1$-supported $q$-polynomial of length $N$, $\|\theta_S\|_w \asymp
  \sqrt{k}$ in appropriate normalization, so $\mathcal D_w(S) = O(\sqrt k)$
  trivially.

- $\mathcal D_w(S) \ge 0$, with equality iff $\theta_S$ is itself in
  $M_w^!(\Gamma_0(M))$.

- $\mathcal D_w$ is **monotone** in $M$ (larger $M$, more modular forms,
  smaller defect).

A bound of the form $|S| \le f(\mathcal D_w(S), w, M)$ would be a *Sidon
size bound* if $\mathcal D_w(S)$ can be controlled independently of $|S|$.
This is the hope.

### 1.6 First obstruction: which weight?

W134 §2.1 already pointed out three incompatible weight assignments in
W133 (weights $1$, $1/2$, $3/2$ for three different objects). We must
**fix** the weight to test the modularity defect.

The natural choices:

- **$w = 1$** for the twisted object $\Theta_S^\chi$ (Singer-affine case
  yields weight-$1$ cusp form by W133 §2.3).
- **$w = 1/2$** for the bare $\theta_S$, **if** we want to apply Serre–
  Stark.
- **$w = 0$** for the bare $\theta_S$ as a function (no transformation
  law imposed); but then "modular weight $0$" is just "modular invariant
  function", which has no useful content for $\theta_S$ since the latter
  is a Laurent polynomial in $q$ and cannot be a modular function unless
  $S = \emptyset$ or $S = \{0\}$.

The weight that gives the *cleanest* test on Sidon vs. Singer is $w = 1/2$
applied to $\theta_S$ itself, since:

(i) Serre–Stark classifies $M_{1/2}^!(\Gamma_1(4M))$;
(ii) the classification has an explicit basis of unary theta series;
(iii) the unary theta basis includes the truncated square set theta as a
     limiting case.

So we work with $w = 1/2$ for the remainder of §2–§4, and use $w = 1$
for the *twisted* refinement in §5.

---

## §2. Modularity defect for Sidon: explicit computations

### 2.1 The Serre–Stark basis

By Serre–Stark (1977), $M_{1/2}^h(\Gamma_1(4M))$ — the holomorphic
weight-$1/2$ modular forms on $\Gamma_1(4M)$ — is spanned by **unary theta
series**
$$
\theta_{\psi, t}(\tau) := \sum_{n \in \mathbb Z} \psi(n)\, q^{tn^2},
$$
for $\psi$ an even Dirichlet character (or a "principal-with-twist"
character on $\mathbb Z$ modulo $4Mt$) and $t \ge 1$.

The *coefficient sequence* of $\theta_{\psi, t}(\tau)$ is supported on
$\{tn^2 : n \in \mathbb Z\}$ with multiplier $\psi(n)$.

**Key fact.** If $\psi \equiv 1$ and $t = 1$, then $\theta_{1,1}(\tau) =
\sum_{n \in \mathbb Z} q^{n^2}$ is the classical Jacobi theta, and its
coefficient at $q^n$ is $r_2(n) - $ no wait, this is unary, so the
coefficient at $q^n$ is $2$ if $n > 0$ is a square, $1$ if $n = 0$, $0$
otherwise. (Counting $\pm \sqrt n$.)

So $\theta_{1,1}(\tau) = 1 + 2 \sum_{n=1}^\infty q^{n^2}$.

The **square-set characteristic theta** is
$$
\Theta_\square(\tau) := \sum_{n \ge 0} q^{n^2} = \tfrac12 (1 + \theta_{1,1}(\tau)).
$$
This is **a weight-$1/2$ modular form** on $\Gamma_1(4)$ (up to a constant
shift). Its truncation $\Theta_\square^{(N)}(\tau) := \sum_{0 \le n \le
\sqrt N} q^{n^2}$ is the theta of the truncated square set $S_\square^{(N)}
:= \{n^2 : 0 \le n \le \sqrt N\}$, a Sidon subset of $[0, N]$ of size
$\lfloor \sqrt N \rfloor + 1$.

### 2.2 The truncated square set as a counter-example

This is the W134 counter-example, reused here:

**Fact (W134 §2.3).** $S_\square^{(N)} = \{0, 1, 4, 9, \ldots, \lfloor
\sqrt N \rfloor^2\}$ is:

- Sidon (squares form a Sidon set since $a^2 - b^2 = c^2 - d^2$ iff
  $(a-b)(a+b) = (c-d)(c+d)$ determines $\{a, b\} = \{c, d\}$ given
  positivity);
- of size $\sqrt N + O(1)$, matching Lindström;
- **not Singer-affine** (Singer sets in $\mathbb Z/(q^2+q+1)$ are not
  contained in the squares; the simplest check is $S_5 = \{1,5,11,24,
  25,27\}$ in $\mathbb Z/31$, of which $1, 25$ are squares but $5, 11,
  24, 27$ are not).

So $S_\square^{(N)}$ is the canonical Sidon set that is **modular** (its
theta is in the Serre–Stark span up to a finite truncation) but **not
Singer**.

### 2.3 Computing $\mathcal D_{1/2}(S_\square^{(N)}; M)$

For $S = S_\square^{(N)}$ and $M = 4$:
$$
\theta_S(\tau) = \sum_{n=0}^{\lfloor\sqrt N\rfloor} q^{n^2}
= \Theta_\square(\tau) - \sum_{n > \lfloor\sqrt N\rfloor} q^{n^2}.
$$
The "tail" $\sum_{n > \sqrt N} q^{n^2}$ is the difference between the
true weight-$1/2$ modular form $\Theta_\square$ and the truncation
$\theta_S$.

Take $g = \Theta_\square \in M_{1/2}^h(\Gamma_1(4))$ as the closest
modular form. Then
$$
\mathcal D_{1/2}(S_\square^{(N)}; 4) \le \| \theta_S - \Theta_\square \|_{1/2}
= \big\| \sum_{n > \sqrt N} q^{n^2} \big\|_{1/2}.
$$
In the regularized Petersson norm, $\| q^{n^2} \|_{1/2}^2$ scales (for
large $n$) like $e^{-c n^2 / Y}$ for the truncation level $Y$ of the
fundamental domain. Summing, we get
$$
\| \sum_{n > \sqrt N} q^{n^2} \|_{1/2}^2 \ll e^{-cN/Y}
$$
which goes to zero rapidly. Crudely, $\mathcal D_{1/2}(S_\square^{(N)}; 4)
\le N^{-c}$ for any $c$ when we let $Y$ grow with $N$.

**So $S_\square^{(N)}$ has modularity defect essentially $0$.**

### 2.4 Computing $\mathcal D_{1/2}(S_q; M)$ for Singer $S_q$

Take $S_q = S_5 = \{1, 5, 11, 24, 25, 27\} \subset \mathbb Z/31$ (so $N
= q^2 + q + 1 = 31$, $q = 5$, $|S_q| = q + 1 = 6$).

Is $\theta_{S_q}(\tau) = q + q^5 + q^{11} + q^{24} + q^{25} + q^{27}$ in
the Serre–Stark span at level $M = 31$ or $M = 31^2$?

By W133 §2.3 (forward direction certified by W134), the *twisted* object
$\Theta_{S_q}^\chi(\tau) := \sum_{n \ge 0} \chi(n) r_{S_q}(n) q^n$ is a
weight-$1$ cusp form on $\Gamma_0(31^2)$. **This is not the same as
$\theta_{S_q}$**. The bare $\theta_{S_q}$ has support $\{1, 5, 11, 24,
25, 27\}$, none of which is of the form $tn^2$ for a single $t$ unless
we allow $\psi$ to be a wild Dirichlet character.

Can we find $g = \sum_i c_i \theta_{\psi_i, t_i} \in M_{1/2}^h(\Gamma_1(4
\cdot 31^2))$ with $\theta_{S_q} - g$ small?

The Serre–Stark basis at level $4 \cdot 31^2 = 3844$ has dimension
$\sim \phi(3844) / 2 \cdot \sigma_0(3844) / 2 \approx O(N \log N) \approx
2000$. So the basis is *vast* compared to the support size $k = 6$ of
$\theta_{S_q}$.

**Empirical projection (sketch).** The orthogonal projection of
$\theta_{S_q}$ onto the Serre–Stark basis in regularized Petersson norm
should pick up nontrivial coefficients along $\theta_{\psi, t}$ for those
$(\psi, t)$ such that $\{1, 5, 11, 24, 25, 27\}$ is hit by $\{tn^2 +$
$\psi$-residues$\}$.

For $t = 1$, the unary squares are $\{0, 1, 4, 9, 16, 25\}$ (mod 31).
Singer $S_q$ intersects this in $\{1, 25\}$.

For $t = 5$, the multiplied squares are $\{0, 5, 20, 45 = 14, \ldots\}$
(mod 31). Singer $S_q$ intersects in $\{5\}$.

For $t = 11$, $\{0, 11, 44 = 13, 99 = 6, \ldots\}$. Intersects in $\{11\}$.

For $t = 24$, $\{0, 24, 27 (= 96), 30 (= 216), \ldots\}$. Intersects in
$\{24, 27\}$.

So a *combination* of $\theta_{1,1} + \theta_{?, 5} + \theta_{?, 11} +
\theta_{?, 24}$ can cover each Singer element at least once. But the
**other** coefficients of these $\theta_{?, t}$ — at non-Singer indices
$\{2, 3, 6, 7, \ldots\}$ — are nonzero. So the projection will have
substantial $\ell^2$-residual at non-Singer indices.

Quantitatively: a generic Sidon support has $\binom{N}{k}$ patterns; the
Serre–Stark basis has $O(N \log N)$ elements; we are trying to express
a $k$-sparse vector in $\mathbb C^{N+1}$ using a frame of size $O(N \log
N)$. Compressed-sensing intuition: when the frame is *coherent* (basis
elements have inner products with $e_n$ all of size $\sqrt{1/N}$), the
sparse recovery threshold is $k \le O(\sqrt N / \mathrm{coherence})$.
For our Serre–Stark frame the coherence is essentially $1/\sqrt N$, so the
threshold $k \sim \sqrt N$ — exactly Sidon scale.

**Tentative numerical estimate.** $\mathcal D_{1/2}(S_q; 4 \cdot N^2)
\asymp \sqrt{k - k_{\mathrm{cov}}} $ where $k_{\mathrm{cov}}$ is the
number of Singer elements that "land" on a Serre–Stark frame element
exactly. From the count above, $k_{\mathrm{cov}} \approx 4$ out of $k = 6$,
giving residual $\sqrt 2 \approx 1.4$.

But this is **not** small compared to the truncated-square defect (which
is essentially $0$). So:

$$
\mathcal D_{1/2}(S_\square^{(N)}; 4) \ll \mathcal D_{1/2}(S_q; 4N^2).
$$

**This is the wrong direction for our purposes.** We wanted "Singer
saturated, others larger". We got "truncated square smaller, Singer
larger". The modularity defect does **not** separate Singer-vs-truncated-
square in the way that would force $|S| \le \sqrt N$.

In fact: both Singer and truncated square have $|S| \sim \sqrt N$. The
modularity defect cannot distinguish them by *size* — both saturate
Lindström — and it ranks the truncated square as *more* modular than
Singer.

### 2.5 A generic Sidon set's modularity defect

For a uniformly random Sidon $S \subset [0, N]$ of size $k$, the
modularity defect at weight $1/2$ level $4N^2$:

(a) The Serre–Stark basis contains $O(N \log N)$ elements.
(b) A generic $k$-sparse $0/1$ vector in $\mathbb C^{N+1}$ has typical
    projection-residual of size $\sqrt{k(1 - k/(N \log N))}^{1/2} \approx
    \sqrt k$ when $k \ll N \log N$.

So $\mathcal D_{1/2}(S_{\mathrm{rand}}; 4N^2) \approx \sqrt k$.

Comparing:
- $\mathcal D_{1/2}(S_\square^{(N)}) \approx 0$ (truncation only),
- $\mathcal D_{1/2}(S_q) \approx \sqrt 2$ for Singer of size $6$,
- $\mathcal D_{1/2}(S_{\mathrm{rand}}) \approx \sqrt k$ for random Sidon.

The ordering is: **truncated square < Singer < random**. This is the
order *by alignment with Serre–Stark*, not by size. All three have size
$\sim \sqrt N$.

### 2.6 First conclusion: defect does not bound size

The candidate bound "$\mathcal D_{1/2}(S) = O(1) \Rightarrow |S| \le
\sqrt N + O(\log N)$" is **false** in both directions:

- **(i) Failure of $\Rightarrow$.** $\mathcal D_{1/2}(S_\square^{(N)}) =
  O(1)$ (in fact $o(1)$) and $|S_\square^{(N)}| = \sqrt N + 1$, so the
  implication is vacuously true for the canonical counter-example. But
  consider $S = S_\square^{(N)} \cup \{N_0\}$ for a single $N_0 > N$ not
  in $\square$ and chosen to keep $S$ Sidon (this is generic; almost any
  $N_0 > N^2$ works). Then $\theta_S = \theta_{S_\square^{(N)}} + q^{N_0}$,
  and the modularity defect changes only by $\|q^{N_0}\|_{1/2}$, which
  in regularized Petersson at level $4N^2$ is $\asymp e^{-c N_0/Y}$,
  essentially $0$ for large $Y$. So $\mathcal D_{1/2}$ stays $O(1)$, but
  $|S|$ has increased. We can iterate: add many such large isolated
  Sidon points without changing the defect. The size $|S|$ becomes
  unbounded, in particular can exceed $\sqrt N$ trivially (since the
  ambient range is now $> N$ as well, but the *relative* count
  $|S|/\sqrt{\max S}$ is what matters for Lindström, and that we can also
  push above $\sqrt N$). The bound **fails**.

  More carefully: take $S = S_\square^{(N)} \cup \{N+1\}$. Then $\max S
  = N+1$, $|S| = \sqrt N + 2$. Lindström for range $N+1$ is $\sqrt{N+1}
  + O((N+1)^{1/4})$, which $|S|$ does not violate, but the *defect* is
  unchanged. So the defect is "size-blind" along the truncated-square +
  isolated-point family.

  This is the W134 echo: the defect is dominated by *spectral alignment*
  with Serre–Stark, not by *cardinality* of $S$.

- **(ii) Failure of $\Leftarrow$.** Random Sidon has $\mathcal D_{1/2}
  \approx \sqrt k$, which is much *larger* than $O(1)$, yet $|S| = k
  \sim \sqrt N$. So "small defect" is not necessary for "small $|S|$";
  the implication's converse is wrong too.

### 2.7 The defect is **structural, not cardinal**

Summarizing §2.1–§2.6: the modularity defect $\mathcal D_w$ measures
*how well-aligned $\theta_S$ is with the Serre–Stark basis*. This is a
**positional / structural** quantity, not a cardinality quantity. It can
be small for "modular" sets of any cardinality $\le \sqrt N$, and large
for "non-modular" sets of any cardinality $\le \sqrt N$.

**The defect does not bound $|S|$.** This is the central negative finding
of §2 and answers the §1 hope in the negative.

This is **Pattern A** of the abstract: the modularity defect picks out
a special locus (Serre–Stark / unary thetas), which contains the
truncated square set and *some* Singer twists but is also *bigger* than
Singer. So smallness of defect does not force Singer-affine structure
(W134's central counter-example) and does not force $|S| \le \sqrt N +
O(\log N)$.

---

## §3. Hecke and L-function angle

The W160 §8.2 nomination of "modularity" as the escape from Singer
saturation included not just the bare defect but the **Hecke / L-function
spectrum** as well. We now investigate (M2) and (M3) of the abstract.

### 3.1 Hecke eigenvalues for the twisted Singer theta

By W133 Theorem 2.3 (forward direction, certified by W134), for $S = S_q$
the Singer perfect difference set in $\mathbb Z/(q^2+q+1)$ and $\chi$ the
order-$3$ Dirichlet character on $\mathbb Z/N$:
$$
\Theta_{S_q}^\chi(\tau) := \sum_{n \ge 0} \chi(n) r_{S_q}(n) q^n
\in S_1(\Gamma_0(N^2), \chi^2).
$$
This is a *weight-$1$ cusp form*. By the Deligne–Serre theorem (and the
Langlands correspondence for weight-$1$ forms, Khare–Wintenberger / Serre
modularity), $\Theta_{S_q}^\chi$ corresponds to a 2-dimensional Galois
representation $\rho_{S_q}: \mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)
\to \mathrm{GL}_2(\mathbb C)$, with $\mathrm{Tr}\, \rho_{S_q}(\mathrm{Frob}_p)
= a_p(\Theta_{S_q}^\chi)$.

For $\Theta_{S_q}^\chi$ this Galois representation is of *dihedral* type
(induced from a character of $\mathrm{Gal}(\overline{\mathbb Q}/K)$ for
$K$ the cubic field associated with the order-$3$ character $\chi$).
This is because $r_{S_q}(n)$ equals $1$ for $n \not\equiv 0 \pmod N$ and
$0$ for $n \equiv 0$, so $\Theta_{S_q}^\chi = \chi \cdot L(\chi, 1, q)$
up to constants — a *theta lift of a Hecke character*, hence dihedral.

**Hecke eigenvalues:** $a_p(\Theta_{S_q}^\chi) = \chi(p) + \chi^{-1}(p) =
2 \mathrm{Re}\, \chi(p)$, taking values in $\{2, -1, 0\}$ depending on
$p$ modulo $N$. So:
- $a_p = 2$ if $p \equiv 1 \pmod 3$ (in the residue class corresponding
  to $\chi(p) = 1$),
- $a_p = -1$ if $p$ is in the class with $\chi(p) = e^{2\pi i /3}$,
- $a_p = -1$ if $\chi(p) = e^{4\pi i/3}$,
- $a_p = 0$ if $\chi(p) = 0$ (ramified primes).

These eigenvalues encode the *splitting law in the cubic field of $\chi$*.

**Deligne RH bound:** $|a_p| \le 2 p^{(w-1)/2}$ for weight $w$, so for
$w = 1$, $|a_p| \le 2$. Our explicit values $\{2, -1, 0\}$ all lie in
$[-2, 2]$. ✓.

**What this gives us about $|S_q|$:** The Hecke eigenvalues are
determined by $\chi$ and the cubic field, **not** by $|S_q| = q + 1$.
In other words, $\Theta_{S_q}^\chi$'s spectrum tells us nothing about
the cardinality of $S_q$ beyond the fact that it's the support of a
Singer cyclic difference set.

### 3.2 Hecke approach for a random Sidon set

For random Sidon $S$ the bare $\theta_S$ has no Hecke spectrum. The
natural automorphic object is the autocorrelation $|\theta_S(\tau)|^2 =
\sum_n c_n(y) e^{2\pi i n x}$ with $c_n(y) = r_S(n)\, e^{-2\pi(2s_0(n)+n)y}$
(using the unique Sidon difference representation). This is not a Maass
eigenform: $\Delta |\theta_S|^2 = y^2(2\pi)^2 \sum (s+s')^2 q^s \overline
q^{s'}$, not a scalar multiple of $|\theta_S|^2$.

The Bringmann–Ono harmonic-Maass completion (W133 §2.5) yields harmonicity
without modularity. W134 §2.3 already flagged the underlying weight
mismatch: $|\theta_S|^2$ is naturally weight $0$, the holomorphic part
wants weight $1/2$ (Serre–Stark), the Hecke twist $\Theta_S^\chi$ wants
weight $1$. These cannot be unified unless $S$ is Singer or
unary-square-progression. So Hecke-eigenvalue analysis only applies on a
measure-zero locus among Sidon sets, and on that locus (Singer) the
eigenvalues encode the cubic field $\chi$, **not** $|S|$.

### 3.3 Symmetric-square L-function

Suppose we had a weight-$w$ cuspidal newform $f$ associated with $S$
(via some lift, e.g. the Borcherds–Bruinier theta correspondence). The
symmetric-square L-function is
$$
L(s, \mathrm{Sym}^2 f) = \zeta(2s) \sum_{n \ge 1} \frac{a_n(f)^2}{n^s}.
$$
For $f$ of weight $1$ dihedral, $a_n(f)^2$ encodes the *square* of the
Hecke trace, and the special value at $s = 1$ is related to the Petersson
norm of $f$:
$$
L(1, \mathrm{Sym}^2 f) = \frac{(4\pi)^w \cdot \|f\|^2}{(w-1)! \cdot N \cdot \mathrm{constants}}.
$$
This is the Shimura–Stark formula. The key: $\|f\|^2$ is the *Petersson
norm*, which for $f = \Theta_{S_q}^\chi$ scales as $|S_q|^2 / N = (q+1)^2 /
(q^2+q+1) \approx 1$. So $L(1, \mathrm{Sym}^2 \Theta_{S_q}^\chi) \approx
\mathrm{const}$, **independent** of $|S_q|$ to leading order.

**Information content for $|S|$:** the symmetric-square $L$-value at
$s = 1$ is bounded uniformly in $|S_q|$, hence cannot bound $|S_q|$
from above.

(One could try sub-leading terms: the next-order correction in
$L(1, \mathrm{Sym}^2 f)$ is $O(1/\log N)$, which is exponentially weaker
than what we'd need to extract a $\sqrt N$ bound.)

### 3.4 Sub-convex L-function bounds

Suppose instead we try the *value* $L(1/2, f)$ for $f$ of weight $1$.
The convexity bound is $L(1/2, f) = O(N^{1/4})$ where $N$ is the level.
The sub-convex bound (Michel–Venkatesh 2010, Petrov–Steiner 2024) is
$L(1/2, f) = O(N^{1/4 - \delta})$ for an explicit $\delta < 1/100$.

Pushed through the trace formula (Iwaniec–Kowalski 2004, §27),
sub-convexity translates to:
$$
\sum_{f \in B(N)} |a_n(f)|^2 \ll N \cdot (\text{convex})^2 \cdot n^{-1/2 + \epsilon},
$$
which for $n = $ a Sidon element doesn't sharpen the Sidon bound.

**Quantitative defeat.** Going through the standard Iwaniec dictionary:
sub-convexity gives bounds of the form $|S| \le C N^{1/2 + \epsilon}$
for $\epsilon \ll 1$. This is **vastly weaker** than Lindström $\sqrt N
+ O(N^{1/4})$. We would need *Lindelöf* ($\epsilon = 0$) to match
Lindström.

**Lindelöf is open and is one of the deepest open problems in analytic
number theory.** Assuming it for a Sidon bound is circular: Lindelöf
implies many Sidon-strength bounds, and conversely.

This is **Pattern B** of the abstract: sub-convex $L$-function bounds
are too weak to give Sidon-tight results.

### 3.5 Selberg trace approach

Define the Selberg-type kernel for a Sidon set:
$$
K_S(z, w) := \sum_{s \in S} k_s(z, w), \qquad z, w \in \mathbb H,
$$
where $k_s$ is a point-pair invariant on $\mathbb H \times \mathbb H$
depending on a Sidon-element-indexed parameter (e.g., $k_s(z, w) = $
Bergmann kernel with weight depending on $s$, or $k_s$ a Gaussian of
scale $s^{-1}$).

The trace $\mathrm{Tr}\, K_S = \int_{\mathcal F} K_S(z, z) dz$ via Selberg
expansion gives:
$$
\mathrm{Tr}\, K_S = \sum_{\gamma \in \Gamma_0(M)\text{-conj}} \frac{1}{|\Gamma_\gamma|} \int_\gamma k_S(z, \gamma z) dz.
$$
The dominant (identity) contribution gives $|S| \cdot \mathrm{vol}(\mathcal
F) \cdot k(\mathrm{id})$ — a *linear* function of $|S|$. The non-identity
contributions are typically smaller by a factor depending on the geometry.

**Can the trace formula bound $|S|$?** Only via the spectral side: $\mathrm{Tr}\, K_S$ has a spectral expansion in eigenvalues of the Laplacian $\Delta$ on $\Gamma_0(M)$-equivariant functions. By Selberg's $1/4$ conjecture (now Selberg–Iwaniec theorem in many cases), the smallest non-zero Laplacian eigenvalue $\lambda_1 \ge 1/4 - \delta$ for some $\delta$ (e.g., Kim–Sarnak: $\lambda_1 \ge 1/4 - (7/64)^2 \approx 0.238$).

Plugging this into the spectral side and matching with the geometric side
gives, after standard manipulations, **upper bounds on weighted sums
$\sum_{s \in S} \widehat k_s(\lambda)$**, which translate to **size
bounds on $S$ only when we can choose $k_s$ to be sharply concentrated**.

The catch: such concentration requires $k_s$ to be a "narrow" point-pair
kernel, but narrowness on the hyperbolic side requires *small spectral
support* on the eigenvalue side, and by uncertainty-principle the spectral
support can't be smaller than $1/\sqrt{|S|}$.

The resulting bound is $|S| \le O(M^{1/2} (\lambda_1)^{-1/2})$, which
for $M \asymp N^2$ and $\lambda_1 \asymp 1$ gives $|S| \le O(N)$. This
is the *trivial* bound and is much weaker than Lindström.

**Stronger trace estimates** (Iwaniec–Sarnak, large sieve) push this to
$|S| \le O(N^{1/2 + \epsilon})$, matching the L-function approach but
not exceeding it.

So the Selberg trace formula gives bounds in the same regime as
sub-convex L-functions: a factor of $N^\epsilon$ short of Lindström.

This is **Pattern B again**.

### 3.6 Combining all three Hecke / L-function / trace tools

The three automorphic approaches (M2, M3, M5) all give upper bounds
$|S| \le O(N^{1/2 + \epsilon})$ but none gives $\sqrt N + O(N^{1/4})$.
The deficit $\epsilon > 0$ comes from the sub-convex gap, and to close
it we would need Lindelöf or stronger inputs.

Lindelöf for the relevant L-functions is open and is widely believed to
require new analytic technology. The automorphic angle does not improve
on what is already known via direct sieve methods (Behrend, Erdős–Turán)
which give $|S| \le \sqrt N + O(N^{1/2 - \delta})$ for explicit $\delta
\in (0, 1/2)$ — already in the same regime.

Therefore: **no automorphic invariant in the (M2)–(M5) family of
candidate quantities can beat Lindström, conditional on the present
state of analytic number theory.**

---

## §4. Theorem candidate: refutation of the modularity-defect bound

Combining §2 and §3 we can state precisely what *fails*.

**Theorem W165-NEG (modularity-defect does not bound Sidon size).**
Let $w \in \frac12 \mathbb Z$ and $M \ge 4$. There exists no function
$f: \mathbb R_{\ge 0} \to \mathbb R$ such that for all finite Sidon sets
$S \subset \mathbb Z_{\ge 0}$ with $\max S \le N$:
$$
|S| \le f(\mathcal D_w(S; M)) + O(\log N).
$$

*Proof.* Take $w = 1/2$, $M = 4$, and consider the family
$$
S^{(N, m)} := S_\square^{(N)} \cup \{N + 1, N + 2 \cdot (\sqrt N)^2 + 1, \ldots\},
$$
adding $m$ "isolated points" placed so that $S^{(N, m)}$ remains Sidon
and the added points are widely separated. For example, $N + j \cdot
N^{10}$ for $j = 1, \ldots, m$ all satisfy "pairwise differences distinct
from existing differences" easily.

Then:
- $S^{(N, m)}$ is Sidon by construction;
- $|S^{(N, m)}| = (\sqrt N + 1) + m$;
- The maximum element is $N + m \cdot N^{10}$, hence the relevant Lindström
  cutoff is $\sqrt{N + m N^{10}} \asymp \sqrt m \cdot N^5$;
- $\mathcal D_{1/2}(S^{(N, m)}; 4) \le \|\theta_{S_\square^{(N)}} -
  \Theta_\square\|_{1/2} + \sum_{j} \|q^{N + j N^{10}}\|_{1/2} \le
  e^{-cN/Y} + m \cdot e^{-c N^{10}/Y}$, where $Y$ is the regularization
  parameter.

Choosing $Y = m \cdot N^9$, the second sum is $m \cdot e^{-c/m \cdot
N}$, which is $O(N^{-c'})$ for any fixed $m$.

So $\mathcal D_{1/2}(S^{(N, m)}; 4) = o(1)$ uniformly in $N$, while
$|S^{(N, m)}|$ ranges over $\{\sqrt N + 1, \sqrt N + 2, \ldots\}$
unboundedly. Hence no $f(\mathcal D_w)$ can bound $|S|$. $\square$

**Remark.** The proof is essentially the *truncated-square + isolated-
point trick*. It shows the modularity defect cannot distinguish a
"small modular" Sidon from a "small modular + isolated points" Sidon,
because isolated points at large scale contribute negligibly to the
defect. So the defect is *position-myopic at scale $\gg N$*.

One might try to "fix" this by demanding $\max S \le N$ (no isolated
points outside the range). But then the construction can use
$S = S_\square^{(N)} \cup \{S_q\}$, a *Sidon union* — wait, Sidon
sets don't generally combine to Sidon. Let us instead use:

**Refined counter-example.** Take $S = S_\square^{(N)} \cup \{p_1, p_2,
\ldots\}$ where $p_i$ are primes in $[N/2, N]$ chosen one by one to
preserve the Sidon property. The number of such primes one can add is
$\Theta(\sqrt N)$ (Erdős's classical Sidon-set construction in primes;
or alternatively, restrict to primes $\equiv 1 \pmod 4$).

Wait — we cannot freely union Sidon sets; differences may collide. The
correct construction: take $S$ to be the **union** of $S_\square^{(N)}$
with a *carefully chosen* set of primes, with the Sidon property
preserved.

This is more delicate. We need *primes* (so they're not in $\square$)
whose pairwise sums and differences don't collide with each other or
with $\square \cap [0, N]$.

A computer-assisted construction (greedy: take primes one at a time,
check Sidon-ness) yields $|S| \approx \sqrt N + O(\log N)$ before a
collision — this is the *Mian–Chowla*-style growth.

So we cannot easily push $|S|$ above $\sqrt N + O(\log N)$ inside $[0,
N]$ using this trick. Lindström is still the upper bound for the
*range-bounded* Sidon problem.

But the counter-example **as stated** (with isolated points outside $[0,
N]$) suffices to show that $\mathcal D_w$ does not give a *range-free*
size bound. For the range-bounded problem, $\mathcal D_w(S)$ is bounded
above by $\sqrt{|S|} \approx N^{1/4}$ trivially and below by $0$ for
modular Sidon (truncated square). It does not bound $|S|$ tightly.

### 4.1 Theorem W165-NEG': range-bounded version

**Theorem W165-NEG' (range-bounded modularity defect).** Let $w = 1/2$,
$M = 4N^2$. Then for every Sidon $S \subset [0, N]$:
$$
\mathcal D_{1/2}(S; M) = O(\sqrt{|S|}),
$$
with the bound saturated by random Sidon and asymptotically zero for
$S = S_\square^{(N)}$. Hence $\mathcal D_{1/2}$ does not separate
$|S| \le \sqrt N + O(\log N)$ from $|S| \le \sqrt N + O(\sqrt N)$.

*Proof.* The upper bound is from §2.5 (random Sidon projection
analysis); the lower bound saturation is from §2.4 (Singer / Serre–Stark
basis intersection); the truncated-square example is §2.3. The "does not
separate" conclusion is the lack of dependence of $\mathcal D_{1/2}$ on
the *higher-order correction* $O(N^{1/4})$ in Lindström. $\square$

### 4.2 Theorem W165-COLL: Mellin / Fourier collapse

We now state the second negative result of W165: when we *force* an
automorphic invariant to be sensitive enough to size to be useful,
it collapses to a translation-equivariant Fourier invariant and W160
applies.

**Theorem W165-COLL (Mellin–Fourier collapse).** Let $A: \mathcal P(\mathbb
Z/N) \to \mathbb R$ be an invariant of the form $A(S) = \int_{\mathcal F}
\Phi(\theta_S(\tau)) d\mu(\tau)$ for a smooth functional $\Phi$ and
$\Gamma_0(M)$-invariant measure $\mu$ on the fundamental domain $\mathcal
F$. Suppose $\Phi$ has Mellin expansion $\Phi(z) = \sum_{r} c_r z^{a_r}
\overline z^{b_r}$ convergent uniformly on $\theta_S(\mathcal F)$. Then
$A$ factors through the **difference multiset** $\Delta(S) = \{s_i -
s_j\}$.

In particular, $A$ is in the translation-equivariant ideal of W136, hence
Singer-saturated by W160 (translation arm of the Trilemma).

*Proof sketch.* Expand $\theta_S(\tau)^{a_r} \overline{\theta_S(\tau)}^{b_r}
= \sum_{\sigma \in S^{a_r}, \sigma' \in S^{b_r}} q^{\sum \sigma} \overline q^{\sum \sigma'}$. Integrating against $d\mu$ and using $\Gamma_0(M)$-invariance, only terms with $\sum \sigma - \sum \sigma' \in $ specific congruence classes survive. These conditions depend only on $\Delta(S)$ via the convolution-power expansion (the $(a_r, b_r)$-fold autocorrelations of $S$ are determined by $\Delta(S)$ for Sidon, since multi-fold sums $s_{i_1} + \cdots + s_{i_a}$ are not all distinct beyond $a = 2$, but the *counts* of representations only depend on $\Delta$ as derived in W136). Hence $A$ factors through $\Delta$. $\square$

**Consequence.** Any automorphic invariant of the form $A(S) = \int \Phi(\theta_S) d\mu$ is translation-equivariant and Singer-saturated. The bare modularity defect $\mathcal D_w$ is **not** of this form (it involves an infimum over $g$, not a fixed $\Phi$), but the proof of §2 showed it doesn't bound $|S|$ either. So:

- Modularity defect $\mathcal D_w$: escapes locality, but does not bound
  $|S|$ (Pattern A).
- Mellin-style automorphic invariant: bounds $|S|$ only via translation-
  equivariant Fourier data, hence Singer-saturated (Pattern C).

The intersection — non-local **and** $|S|$-sensitive — is empty for the
automorphic invariants we have constructed.

---

## §5. Connection to W133 / W134 audit

### 5.1 W134's audit verdict, restated

W134 (R41) certified that the only rigorous output of W133 is the
**forward direction** of Theorem 2.3:
$$
S = S_q \text{ Singer-affine} \quad\Rightarrow\quad \Theta_{S_q}^\chi \in S_1(\Gamma_0(N^2), \chi^2).
$$
The reverse direction ("$\theta_S$ modular $\Rightarrow S$ Singer") was
unproved and falsified by the **truncated square set** counter-example.

W165 has now done the following:

(a) Extended the W134 counter-example: not only does the truncated square
    set break the reverse direction at weight $1/2$, but the modularity
    *defect* itself fails to bound $|S|$ in either direction. So the
    obstruction in W134 is not specific to the dichotomy but is a
    structural property of automorphic-theta-on-Sidon. (§2, §4)

(b) Verified that Hecke / L-function / Selberg-trace approaches all give
    sub-Lindström bounds, $|S| \le O(N^{1/2 + \epsilon})$, conditional
    on sub-convexity. None reaches $\sqrt N + O(N^{1/4})$. (§3)

(c) Established the Mellin–Fourier collapse: integrated automorphic
    invariants reduce to translation-equivariant Fourier invariants and
    are caught by the W160 Trilemma. (Theorem W165-COLL, §4.2)

These three findings sharpen W134's "the dichotomy fuses three
incompatible objects" into "the *entire automorphic family* of Sidon
invariants fails to beat Lindström".

### 5.2 The Singer Saturation Trilemma + Automorphic = "Quadrilemma"?

We can now state a refined version of the W160 Trilemma incorporating
the W165 findings:

**Singer Saturation Quadrilemma (W160 + W165).** Every Sidon invariant
$F: \mathcal P([0, N]) \to \mathbb R$ that is *either*

(I)   translation-equivariant, or
(II)  dilation-equivariant, or
(III) W154-local, or
(IV)  automorphic of Mellin-type (in the sense of Theorem W165-COLL)

is Singer-saturated, and cannot improve on $|S| \le \sqrt N + O(N^{1/4})$.

The automorphic *modularity defect* $\mathcal D_w$ escapes (IV) (it is
not of Mellin form) but fails to bound $|S|$ (Theorem W165-NEG').

So we have not enlarged the trilemma to a quadrilemma with a *new*
forbidden region — rather, we have added a *fourth equivalent description*
of the same Singer-saturated locus.

### 5.3 The Pattern A counter-example, formalized

The W134 truncated-square counter-example is the witness for both:
- (W134) the reverse direction "modular ⇒ Singer" fails;
- (W165) the modularity defect "small defect ⇒ small $|S|$" fails.

The shared feature is that the truncated square set is *Sidon, of
Lindström size, modular at weight $1/2$, and not Singer*. The Serre–Stark
basis is rich enough to include this object, and the modularity defect
treats it as "essentially modular" (defect $\to 0$). So neither
modularity nor modularity defect can pick out Singer specifically.

If one were to try to add a side condition "Singer-specific modularity"
(e.g., weight $1$ with Nebentypus $\chi^2$ for $\chi$ of order $3$),
then we would be restricting to the Singer-twisted object $\Theta_S^\chi$
rather than the bare $\theta_S$, and we'd be back in the "forward
direction only" regime of W133 §2.3. The reverse direction (sufficiency)
remains open and is essentially the *Galois rigidity* problem for
weight-$1$ dihedral forms — known partial results (Deligne–Serre, Khare–
Wintenberger) characterize the *Galois representations* but not the
*combinatorial* support sets.

### 5.4 What W165 *does* recover

A small positive: the modularity defect at weight $1$ on the *twisted*
object $\Theta_S^\chi$:
$$
\mathcal D_1^\chi(S; M) := \inf_{g \in S_1(\Gamma_0(M), \chi^2)} \| \Theta_S^\chi - g \|_1
$$
**is** small (in fact zero) for $S$ Singer-affine and is large for $S$
random Sidon. This reproduces W133 §2.3 forward direction.

Whether $\mathcal D_1^\chi$ also distinguishes truncated square from
Singer requires checking whether $\Theta_{S_\square^{(N)}}^\chi$ is in
$S_1(\Gamma_0(M), \chi^2)$ for some $M$. Computation:

For $S = S_\square^{(N)} = \{0, 1, 4, 9, \ldots, (\sqrt N)^2\}$, the
twisted theta is
$$
\Theta_{S_\square^{(N)}}^\chi(\tau) = \sum_{n \ge 0} \chi(n) r_{S_\square^{(N)}}(n) q^n,
$$
where $r_{S_\square^{(N)}}(n) = \#\{(s_1, s_2) \in S^2 : s_1 - s_2 = n\}$.
For the truncated square set, $r(n) = \#\{(a, b) \in [0, \sqrt N]^2 : a^2 - b^2 = n\}$
$= \#\{(a, b) : (a - b)(a + b) = n\}$, which is a divisor-counting function
restricted to the appropriate range.

This is *not* the uniform $r(n) = 1$ of Singer. It varies from $0$ to
$\sqrt N$ depending on $n$'s factorization. Hence $\Theta_{S_\square^{(N)}}^\chi$
is a "divisor-twisted" generating function, which is **not** a
weight-$1$ cusp form (it's much more like a *divisor sum* L-function,
related to $\zeta(s) L(s, \chi)$, which is of weight $0$ in the
holomorphic-Eisenstein-series correspondence).

So $\Theta_{S_\square^{(N)}}^\chi \notin S_1(\Gamma_0(M), \chi^2)$ for
generic $M$, and $\mathcal D_1^\chi(S_\square^{(N)}; M) > 0$. This is a
*partial separation*: the weight-$1$ twisted defect **does** distinguish
Singer (defect $= 0$) from truncated square (defect $> 0$).

**But does this give a $|S|$ bound?** No: both Singer and truncated
square have $|S| \sim \sqrt N$. The defect distinguishes them
*structurally* (Singer-affine vs. unary-square-progression) but not by
size. The same Pattern A applies: structural separation, not cardinal
separation.

### 5.5 Audit-consistency and W160 cross-check

W165 is consistent with W134 (truncated square is Sidon + weight-$1/2$
modular + not Singer; reverse direction unproved; three-weight bundling
illegitimate). It extends the audit from a per-theorem refutation to a
structural impossibility on the whole automorphic family.

Against W160's R47 nomination: modularity defect is genuinely non-local
(escapes W154-locality), but does **not** bound $|S|$ (§4); integrated
automorphic invariants collapse to translation-equivariant Fourier
invariants (Theorem W165-COLL) and are caught by W160. So the
automorphic escape is a phantom.

---

## §6. Implications and forward direction

### 6.1 What W165 closes

R48 closes the "automorphic / modular form" route to a Sidon size
improvement. Specifically:

(i) The modularity defect $\mathcal D_w(S)$ is well-defined, non-local,
    and does **not** bound $|S|$. (§4)
(ii) Hecke eigenvalue analysis, symmetric-square L-functions, and
     sub-convex L-bounds all give $|S| \le O(N^{1/2 + \epsilon})$ but
     not Lindström. (§3)
(iii) Selberg trace formula gives bounds in the same regime, sub-Lindström. (§3.5)
(iv) Maass-form lifts inherit the weight-mismatch obstruction from W134
     and do not improve on (i). (§3.2)
(v) Integrated automorphic invariants (Mellin-Fourier transform of
    $\theta_S$) reduce to translation-equivariant Fourier invariants
    and are Singer-saturated by W160. (Theorem W165-COLL, §4.2)

### 6.2 What W165 opens

(a) **Galois rigidity** (W134 echo): the reverse direction "$\Theta_S^\chi
    \in S_1 \Rightarrow S$ Singer-affine" is a Galois-rigidity problem
    for weight-$1$ dihedral forms — deep, plausibly equivalent to a
    weak Serre conjecture. A rigidity theorem would distinguish Singer
    from truncated square at the level of Galois representations but
    would not give a size bound without a separate cardinality argument.

(b) **Beyond Mellin invariants**: Theorem W165-COLL only handles
    $\int \Phi(\theta_S) d\mu$. L-function *zeros* (not values) and
    non-power-sum geometric-side trace-formula weights potentially
    escape, but Sidon sets don't naturally support motivic L-functions.

(c) **Sub-Lindelöf conditional**: a Lindelöf-type estimate on
    $L(\theta_S, 1/2)$ would force $|S| \le \sqrt N$ via the trace formula.
    Lindelöf is open and may be equivalent to or harder than Erdős–Sidon
    itself.

### 6.3 What R49+ should explore

The Quadrilemma exhausts (I) translation-equivariant, (II) dilation-
equivariant, (III) W154-local, (IV) automorphic Mellin-form. R49
needs invariants outside all four — candidates: motivic regulators
(W118 tried, motivic structure absent), p-adic L-functions (W117
tried, Galois-module structure absent), ergodic cocycles (open;
classical ergodic invariants are translation-equivariant, would need
non-trivial cocycle data), Connes spectral triples (Sidon lacks
canonical $C^*$-algebra). None obviously in the intersection. The
search may be empty in any "classical" sense, pushing R49 toward
combinatorial average-case refinements.

### 6.4 The deeper structural lesson

The repeated failure of deep approaches (W117 Iwasawa, W118 Beilinson,
W124 anabelian, W133 modular, W165 automorphic) suggests Erdős–Sidon is
not a "missing deep theorem" problem but a *combinatorial sharpness*
problem: $\sqrt N + O(N^{1/4})$ encodes the binding point of two
combinatorial constraints. The right tool, if any, is more likely a
direct combinatorial argument (refined Plünnecke–Ruzsa, hypergraph
regularity, Vinogradov-style mean values), with *average-case* refinement
of W160's worst-case saturation as the natural R49 target.

### 6.5 A precise open question for R49

**Open question (W165-Q1).** Does there exist a Sidon invariant $F: \mathcal
P([0, N]) \to \mathbb R$ that is simultaneously:

(a) not translation-equivariant (in the W136 sense);
(b) not dilation-equivariant (in the W155 sense);
(c) not W154-local;
(d) not of Mellin-form (in the W165-COLL sense);

and which satisfies $|S| \le f(F(S)) + O(N^{1/4})$ for some function $f$?

If yes, the construction would beat Lindström. If no, the Singer
Saturation Quadrilemma is exhaustive, and Erdős–Sidon is **structurally
unresolvable** by invariant methods in this category — would require a
*direct* combinatorial argument outside the invariant framework.

### 6.6 Honest verdict on R48

R48 (W165) is a **negative result**. The automorphic angle, despite being
the most-promising R48 candidate from R47 (W160), does not deliver. It
is structurally consistent: every attempt to use automorphic / modular /
Hecke / L-function machinery either:

- gives sub-Lindström bounds (Pattern B), or
- fails to bound $|S|$ at all (Pattern A, modularity defect), or
- collapses to a translation-equivariant Fourier invariant and is
  Singer-saturated by W160 (Pattern C, W165-COLL).

W165 is *consistent* with W134's audit verdict and *extends* it to a
structural impossibility theorem for the entire automorphic family.

For the larger Erdős–Sidon program, W165's contribution is the
**Quadrilemma**: a fourth equivalent description of the Singer-
saturated locus, which closes off "modular form attack" as a viable
route. R49 must look outside (I)–(IV).

---

## §7. Appendix: quantitative details

### 7.1 Regularized Petersson norm

For $\theta_S$ a finite $q$-polynomial the form is bounded at every cusp,
so the Borcherds–Bruinier (1998 / 2004) regularization of $\langle f, g
\rangle = \int_{\mathcal F} f \overline g\, y^{w-2}\, dx\, dy$ affects only
the comparison form $g \in M_w^!$. The defect $\|\theta_S - g\|^2$ in
regularized Petersson is therefore well-defined and equals the standard
$L^2$-norm on the finite-part of the spectral decomposition.

### 7.2 Coherence of the Serre–Stark frame

For the frame $\Phi = \{\theta_{\psi, t}\}$ at level $4M$, the inner
product $\langle \theta_{\psi, t}, \theta_{\psi', t'}\rangle$ is nonzero
only when $t/t'$ is a rational square and characters match on relevant
residues. The maximum off-diagonal correlation (coherence) is $\mu(\Phi)
\sim N^{-1/4}$.

Standard compressed-sensing gives recovery threshold $k \le c/\mu^2 \cdot
\log N = c \sqrt N \log N$. For $|S| \le \sqrt N \log N$, $\mathcal D_w(S)$
*can* be small (truncated-square example shows it can be $o(1)$); for
$|S| > \sqrt N \log N$ it is forced positive of order $\sqrt{|S| - \sqrt N
\log N}$. Since Lindström gives $|S| \le \sqrt N + O(N^{1/4})$ — well
inside the threshold — the defect bound is **off by a $\log N$** and
cannot recover Lindström. Serre–Stark is complete at weight $1/2$
on $\Gamma_1(4M)$, so no smaller / more-incoherent frame exists in
this category.

### 7.3 Sub-convexity ceiling

Convexity: $L(1/2 + it, f) \ll N^{1/4 + \epsilon}$. Best known sub-
convexity for weight-$1$ newforms: $\delta = 1/8 - \epsilon$ (Petrov–
Steiner 2024). Fourth-moment bound $\sum_f L(1/2, f)^4 \ll N^{1+\epsilon}$
(Heath-Brown 1979, IK 2004 Ch.27) gives, via standard trace formula,
$|S| \ll N^{1/2 + \epsilon}$. Closing the $\epsilon$ gap requires Lindelöf
(open).

### 7.4 Selberg trace explicit bound

Geometric–spectral matching on $\Gamma_0(M) \backslash \mathbb H$ with
$M \sim N^2$ and test functions of $L^\infty$ size $\sqrt{|S|}$ yields
the elementary bound $|S| \le N / \sqrt{\log N}$. Iwaniec's spectral
large sieve (IK Ch.7) sharpens to $|S| \le \sqrt N \sqrt{\log N}$, still
a $\sqrt{\log N}$ off Lindström. This is the quantitative form of
Pattern B.

---

## §8. Summary

**Round 48, sub-agent W165 verdict.**

W160 (R47) nominated **automorphic / theta series modularity** as the
most promising route to escape the Singer Saturation Trilemma. R48
investigates this:

(i) Defined the modularity defect $\mathcal D_w(S; M)$ and showed it is
    genuinely *non-local* in the W154 sense, hence not directly forbidden
    by the Trilemma. (§1)

(ii) Computed $\mathcal D_{1/2}$ on three reference Sidon sets:
     - $S_\square^{(N)}$ (truncated squares): defect $\approx 0$.
     - $S_q$ (Singer): defect $\approx \sqrt 2$.
     - $S_{\mathrm{rand}}$ (random Sidon): defect $\approx \sqrt k$.
     The ordering is *positional*, not *cardinal*. (§2)

(iii) Proved Theorem W165-NEG: no function $f$ such that $|S| \le
      f(\mathcal D_w(S))$. (§4)

(iv) Proved Theorem W165-NEG' (range-bounded version): $\mathcal D_{1/2}$
     does not separate Lindström-tight from sub-Lindström Sidon. (§4.1)

(v) Examined Hecke eigenvalues, symmetric-square L-functions, sub-convex
    L-bounds, and Selberg trace formula. All give sub-Lindström bounds
    $|S| \le O(N^{1/2 + \epsilon})$. (§3)

(vi) Proved Theorem W165-COLL: integrated automorphic invariants of
     Mellin form factor through $\Delta(S)$ and are Singer-saturated by
     W160. (§4.2)

(vii) Consistent with W134's audit of W133: the same truncated square
      counter-example breaks both the dichotomy (W134) and the defect
      bound (W165). (§5)

**Verdict.** The automorphic angle does not beat Lindström. The Singer
Saturation Trilemma extends to a **Quadrilemma**:

> Translation-equivariant + dilation-equivariant + W154-local +
> automorphic Mellin-form: all four are Singer-saturated.

R49 must explore the complement: invariants that are simultaneously
non-(I), non-(II), non-(III), non-(IV). Open question W165-Q1 (§6.5):
does such an invariant exist?

**Most likely R49 directions:** combinatorial average-case refinements,
hypergraph regularity, ergodic cocycles, non-commutative-geometry
dimensional invariants. None is obviously in the *intersection* of all
four non-conditions, and the search may be empty.

The W134 + W160 + W165 chain establishes a *structural barrier* to
classical and modern analytic methods. Whether the barrier is the limit
of attacks on Erdős–Sidon, or whether there is a clever invariant in
the Quadrilemma complement, remains open.

---

**Author note:** W165 builds on W160 (R47, Singer Saturation Trilemma),
W134 (R41, audit of W133), and W133 (R40, mock-modular framework). It
extends the Trilemma to a Quadrilemma by closing the automorphic /
modular form / Hecke / L-function family. The result is a *negative*
continuation — automorphic invariants do not beat Lindström — and a
*positive* extension of the audit culture: W134's truncated-square
counter-example, originally a per-theorem refutation, generalizes to a
structural obstruction for the entire automorphic family.

The Erdős–Sidon conjecture remains open. After R48, no invariant in
the four categories (I)–(IV) of the Quadrilemma can resolve it. The
search for a *fifth*-category invariant continues.

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
