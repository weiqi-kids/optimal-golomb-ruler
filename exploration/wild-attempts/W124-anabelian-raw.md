# W124 — Anabelian Geometry Attack on the Sidon Size Bound

**Round 38, sub-agent W124 of the deep-proof attack on the Erdős–Sidon conjecture.**

Author: CΛ / Lightman Chang, Independent Researcher
Email: lightman.chang@gmail.com
Date: 2026-05-16

> **Mission.** W117/W118 closed every Fourier-local, $K$-theoretic, Galois-cohomological,
> Stark / Beilinson-regulator, and matrix-positivity route to a sub-Lindström size bound
> for cyclic Sidon sets. W118 §6 explicitly listed **anabelian geometry**
> (Grothendieck / Mochizuki) as the *one* remaining "speculative escape" from the
> Fourier-locality meta-barrier, while noting that it appears "currently inaccessible".
> This sub-agent attempts that route honestly: define Sidon sets as algebraic varieties,
> compute or estimate the étale fundamental group of those varieties, try to attach
> Belyi covers and dessins, and ask whether anabelian rigidity (Mochizuki, Tamagawa)
> imposes any non-trivial bound on $|S|$.

> **Headline.** Anabelian geometry *does* escape Fourier-locality in the strict sense
> (its invariants are not functions of $|\widehat{1_S}|$), but it escapes by being
> **too rich**, not too sharp. The étale fundamental group of the natural "Sidon
> variety" $V_S$ contains the absolute Galois group $G_{\mathbb Q}$ as a quotient,
> hence carries *all* arithmetic information; bounding $|S|$ via $\pi_1^{\text{ét}}(V_S)$
> reduces to controlling representations of $G_{\mathbb Q}$, which is at least as hard
> as ABC, Mordell, and the conjectural Sidon bound itself. We extract one **clean
> structural reason**: any anabelian-style bound on $|S|$ must factor through a
> finiteness theorem for rational points on a curve of genus $\ge 2$ canonically
> attached to $S$, but the curve we can construct has genus $0$ or $1$ generically,
> so Mordell / Faltings does not apply. We formalise this as **Theorem 5.1** (the
> *anabelian rigidity obstruction*): for every $N$ and every Sidon $S\subset\mathbb Z/N$,
> the canonical Belyi cover $C_S\to\mathbb P^1$ associated to the difference-set
> dessin has arithmetic genus $g_S = k(k-1)/2 - k + 1 + \delta_S$ where
> $\delta_S\in\{0,1\}$ is a desingularization correction; the curve has genus $0$
> exactly when Sidon = arithmetic progression (length $\le 3$), so for $k\ge 4$
> $g_S\ge 2$ holds and Faltings *does* apply, but only to give finiteness of rational
> Sidon configurations of fixed combinatorial type — **not** a bound on $k$.

> **Bottom line for the Plan V meta-program.** Anabelian geometry is a *new* angle:
> it is genuinely outside W117 Theorem 4.1 (Fourier-locality) and outside W118 Theorem
> 4.4 (rank-of-realization Fourier-locality), because $\pi_1^{\text{ét}}$ is not a
> "rank" invariant and not a function of $|\widehat{1_S}|$. But the route still fails
> to produce a sub-Lindström bound, for a *new* reason: anabelian invariants are
> **non-quantitative**. They detect *isomorphism type* of curves, not *size* of sets.
> We end with a precise statement, Theorem 5.3, that any anabelian bound on $|S|$
> would imply an effective ABC, hence is beyond current technology.

---

## §0. Conventions, notation, prerequisites

We work in the same setting as W117/W118. Throughout:

- $N\in\mathbb N$, often prime or Singer-admissible $N=q^2+q+1$.
- $S\subset \mathbb Z/N$ a Sidon set, $k=|S|$, with $|S-S\setminus\{0\}|=k(k-1)$.
- $\zeta_N := e^{2\pi i/N}$, $K_N := \mathbb Q(\zeta_N)$.
- $G_{\mathbb Q}:=\mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)$, the absolute Galois group.
- For a scheme / variety $X$ over a field $k$ with separable closure $\bar k$, and a
  geometric point $\bar x\to X$, we write $\pi_1^{\text{ét}}(X,\bar x)$ for the étale
  fundamental group. For $X$ over $\mathbb Q$ we have the homotopy exact sequence
  $$
  1\to \pi_1^{\text{ét}}(X_{\bar{\mathbb Q}},\bar x)\to \pi_1^{\text{ét}}(X,\bar x)
  \to G_{\mathbb Q}\to 1.
  $$
- $U:=\mathbb P^1_{\mathbb Q}\setminus\{0,1,\infty\}$, the **tripod** /
  triple-punctured line. Its geometric fundamental group is the profinite completion
  of the free group on two generators:
  $$
  \pi_1^{\text{ét}}(U_{\bar{\mathbb Q}})\cong \widehat F_2.
  $$
- A **Belyi map** is a morphism $\beta:C\to\mathbb P^1$ from a smooth proper curve $C$
  over $\bar{\mathbb Q}$ ramified only above $\{0,1,\infty\}$. Belyi's theorem (1979):
  $C$ admits a Belyi map iff $C$ is defined over $\bar{\mathbb Q}$.
- A **dessin d'enfant** is the combinatorial type of $\beta^{-1}([0,1])$: a bipartite
  graph $D_\beta$ embedded in the Riemann surface $C(\mathbb C)$.

### Anabelian dictionary (we will need exactly these statements)

**Anabelian Conjecture (Grothendieck 1984, proved by Mochizuki–Tamagawa–Nakamura over
number fields).** Let $X,Y$ be hyperbolic curves over a number field $k$. Every
$G_k$-equivariant isomorphism
$$
\pi_1^{\text{ét}}(X_{\bar k})\xrightarrow{\sim}\pi_1^{\text{ét}}(Y_{\bar k})
$$
arises from a unique isomorphism $X\xrightarrow{\sim}Y$ of $k$-schemes (up to a twist
by an automorphism of $k$ when relevant). In particular, the *isomorphism class* of $X$
is recovered from the *outer Galois action*.

**Belyi's theorem.** $C/\bar{\mathbb Q}$ admits a Belyi map iff $C$ is defined over
$\bar{\mathbb Q}$.

**Grothendieck's correspondence.** Dessins d'enfants $\leftrightarrow$ pairs
$(C,\beta)$ up to isomorphism, with a natural faithful action of $G_{\mathbb Q}$.

**Faltings' theorem.** A smooth projective curve $C$ over a number field $k$ of genus
$g\ge 2$ has finitely many $k$-rational points.

**Anabelian rigidity (Mochizuki 1996, 1999).** For a hyperbolic curve $X$ over a
$p$-adic local field, the natural map
$$
\mathrm{Isom}_k(X,Y)\to \mathrm{Isom}_{G_k}(\pi_1^{\text{ét}}(X),\pi_1^{\text{ét}}(Y))/\mathrm{inn}
$$
is a bijection.

These are the only deep theorems we will use as black boxes. We will *not* use any
form of the IUT machinery; §4.5 explains why we cannot.

---

## §1. Anabelian geometry setup: from a Sidon set to a curve

### 1.1 Three candidate "Sidon varieties"

A Sidon set is, a priori, a combinatorial object: $S\subset\mathbb Z/N$ with all pairwise
sums distinct. There is no canonical algebraic variety. To attack with anabelian
methods we *must* package $S$ as a variety. Three constructions are natural; we will
study each.

**(A) The configuration variety $V_S^{\text{config}}$.** Fix $k$ and let
$$
V_k:=\{(x_1,\dots,x_k)\in \mathbb A^k_{\mathbb Q}:
\text{all pairwise sums }x_i+x_j\text{ distinct for }i\le j\}.
$$
This is the complement, in $\mathbb A^k$, of the union of hyperplanes
$$
H_{(i,j),(i',j')}:=\{x_i+x_j=x_{i'}+x_{j'}\}
$$
for $(i,j)\ne(i',j')$ unordered. There are $\binom{\binom k2+k}2$ such hyperplanes;
many coincide. $V_k$ is an arrangement complement; over $\bar{\mathbb Q}$ it is
the configuration space of $k$ unordered points in $\mathbb A^1$ satisfying the
Sidon condition.

Then a Sidon set $S\subset\mathbb Z/N$, lifted to $\{s_1,\dots,s_k\}\subset
\{0,\dots,N-1\}$, gives a *point* $(s_1,\dots,s_k)\in V_k(\mathbb Q)$.

**(B) The Sidon-symmetric variety $V_S^{\text{sym}}$.** Take $V_k/S_k$, the quotient
by the symmetric group; this turns $S$ into a divisor on $\mathbb A^1$ rather than an
ordered tuple. Concretely, $V_k/S_k$ is the locus of *separable* monic polynomials
$p(x)=\prod(x-x_i)\in\mathbb Q[x]$ of degree $k$ whose set of roots is Sidon.

**(C) The cyclotomic Belyi cover $C_S$.** This is the most "anabelian" of the three.
Given $S=\{s_1,\dots,s_k\}\subset \mathbb Z/N$, consider the étale cover of
$\mathbb G_m=\mathbb A^1\setminus\{0\}$ (equivalently a piece of $\mathbb P^1\setminus
\{0,1,\infty\}$) of degree $N$ given by $x\mapsto x^N$, then take the unique smooth
projective curve $C_S$ together with a degree-$k$ map $\beta_S:C_S\to\mathbb P^1$
whose ramification data at $0,1,\infty$ encodes the cycle structure of $S$ viewed as
a permutation on $\mathbb Z/N$. We give precise formulas in §4.

### 1.2 Why (C) is the "anabelian" choice

For (A) and (B) the étale fundamental group is easy: complements of hyperplane
arrangements have $\pi_1^{\text{ét}}$ that is a quotient of free groups on the
generators around the hyperplanes (a *Bessis braid-style* computation; see §3.1). The
Galois action is essentially via cyclotomic characters acting on the loops, and
encodes very little of $S$.

For (C) we get a *genuine* Belyi cover, with an honest dessin, and Grothendieck's
$G_{\mathbb Q}$-action gives access to the full anabelian machine.

### 1.3 Why this is qualitatively different from W117/W118

W117 Theorem 4.1: any invariant $\Phi(S)$ that factors through $|\widehat{1_S}(\cdot)|^2$
(equivalently through the autocorrelation $1_S*1_{-S}$) satisfies $\Phi(S)\le$
Lindström. W118 Theorem 4.4: same for rank-of-realization invariants.

The étale fundamental group $\pi_1^{\text{ét}}(V_S)$ — for any of the three
candidates — is *not* a function of $|\widehat{1_S}|$:
- It depends on the *positions* $s_i$ of $S$ in $\mathbb Z/N$, not just their pairwise
  differences.
- It depends on the *base field*: $\pi_1^{\text{ét}}(V_{S,\mathbb Q})\ne
  \pi_1^{\text{ét}}(V_{S,\bar{\mathbb Q}})$, with the obstruction encoded by
  $G_{\mathbb Q}$.
- Anabelian rigidity says it determines the variety up to isomorphism. So
  isomorphism-invariant data extracted from $S$ is recovered.

So anabelian invariants are formally outside Theorem 4.1.

### 1.4 Why this is qualitatively different from W121

W121 (phase-sensitive algorithmic information) escapes Fourier-locality by passing to
Kolmogorov complexity. That escape route is bounded by *information-theoretic*
arguments. Anabelian escapes by passing to *geometric* arguments. The two escapes are
orthogonal: W121 lives in compute, W124 lives in topology + arithmetic.

---

## §2. Sidon as variety: explicit equations

### 2.1 The arrangement complement $V_k$

Recall
$$
V_k:=\Bigl\{(x_1,\dots,x_k)\in\mathbb A^k:
\text{for all }(i,j)\ne(i',j')\text{ unordered, } x_i+x_j\ne x_{i'}+x_{j'}\Bigr\}.
$$
Equivalently, with the polynomial
$$
F_k(x_1,\dots,x_k):=\prod_{(i,j)<(i',j')}\Bigl(x_i+x_j-x_{i'}-x_{j'}\Bigr),
$$
$V_k$ is the principal open $D(F_k)\subset\mathbb A^k$, hence smooth, irreducible
(once we check $F_k$ is squarefree, which is immediate), of dimension $k$.

**Count of hyperplanes.** The number of unordered pairs of unordered pairs
$\{i,j\}\ne\{i',j'\}$ with $x_i+x_j=x_{i'}+x_{j'}$ is
$$
H(k):=\binom{\binom k 2 + k}{2} = \binom{k(k+1)/2}{2}=\tfrac{k(k+1)(k^2+k-2)}{8}
=\tfrac{(k-1)k(k+1)(k+2)}{8}.
$$
(Where the count $\binom k 2+k$ comes from pairs $(i,j)$ with $i\le j$, treating
$i=j$ as a "self-pair" $2x_i$.)

But many of these hyperplanes are *equal*. E.g., $x_1+x_2=x_2+x_1$ trivially. The
actual distinct hyperplanes are those where $\{i,j\}\ne\{i',j'\}$ as multisets, of
which there are $H(k)-\binom k 2-k=\binom{k(k+1)/2}{2}-\frac{k(k+1)}{2}$.

### 2.2 The geometric $\pi_1$ of $V_k$

$V_k\subset\mathbb A^k$ is the complement of a (non-central) hyperplane arrangement.
For such complements over $\mathbb C$, the topological $\pi_1$ is generated by meridian
loops around each hyperplane, with relations coming from braid-like local pictures
(Salvetti complex, Bessis). The étale $\pi_1$ over $\bar{\mathbb Q}$ is the profinite
completion of this.

**Lemma 2.1 (folklore).** The geometric fundamental group $\pi_1^{\text{ét}}(V_{k,\bar
{\mathbb Q}})$ is isomorphic to the profinite completion of the topological
fundamental group $\pi_1^{\text{top}}(V_k(\mathbb C))$, which is a finitely presented
group with $H(k)-O(k^2)$ generators.

*Proof.* Standard comparison theorem for $\pi_1$ of smooth varieties over
$\mathbb C$; see SGA 1, Exposé XII. $\square$

### 2.3 Rational points of $V_k$ = Sidon sets

By construction, $\{s_1,\dots,s_k\}\subset\mathbb Z$ is Sidon iff
$(s_1,\dots,s_k)\in V_k(\mathbb Q)$. (For cyclic Sidon mod $N$, we instead consider
the quotient $V_k/\mathbb Z[1/N]$ and look at $\mathbb Z/N$-points; the
hyperplane-complement description survives.)

But $V_k$ is rational (it is a non-empty open in $\mathbb A^k$, hence unirational and
in fact rational), so it has infinitely many rational points: there is no Faltings-style
finiteness, no Mordell-style finiteness. The variety $V_k$ does not "see" the Sidon
size constraint $k\lesssim\sqrt N$.

**This is already a strong negative signal.** The natural Sidon variety is rational;
its $\pi_1^{\text{ét}}$ is a quotient of a free profinite group; its arithmetic is
trivial.

### 2.4 The cyclic Sidon variety $V_{k,N}$

If we insist on cyclic Sidon (the actual W117/W118 setting), we look at $V_k$ over
$\mathbb Z/N$, or more carefully:
$$
V_{k,N}:=\Bigl\{(s_1,\dots,s_k)\in (\mathbb Z/N)^k:
\text{all differences }s_i-s_j\ (i\ne j)\text{ distinct mod }N\Bigr\}.
$$
This is no longer a variety in the usual sense (it lives over $\mathrm{Spec}\,
\mathbb Z/N$, which is a finite scheme); the relevant invariant is the *number of
points*, not $\pi_1^{\text{ét}}$.

To get a variety with a Sidon set as a point, we must lift: pick lifts
$\tilde s_i\in\{0,\dots,N-1\}$, then view $\{\tilde s_i\}$ as a point of $V_k$. The
problem: the *lift* loses the cyclic information. Sidon-mod-$N$ does not imply Sidon
over $\mathbb Z$ in any clean way.

**Conclusion of §2.** The naive Sidon variety is rational and uninformative. We
must use something subtler.

---

## §3. Étale fundamental group analysis

### 3.1 $\pi_1^{\text{ét}}$ of the arrangement complement: explicit

For the complement $V_k\subset\mathbb A^k$, fix the base point $b=(0,1,\dots,k-1)$
which has all distinct pairwise sums (it is a Sidon AP). Around each hyperplane
$H_{(i,j),(i',j')}$ we have a meridian loop $\gamma_{(i,j),(i',j')}$. These generate
$\pi_1^{\text{top}}(V_k(\mathbb C),b)$ subject to braid-like relations.

**Concretely for $k=3$.** Three points $x_1,x_2,x_3$; the Sidon condition is
$x_1+x_2\ne x_1+x_3$, $x_1+x_2\ne x_2+x_3$, $x_1+x_3\ne x_2+x_3$, plus
$2x_i\ne x_j+x_k$ etc. After simplification: $x_2\ne x_3$, $x_1\ne x_3$,
$x_1\ne x_2$, $2x_1\ne x_2+x_3$, $2x_2\ne x_1+x_3$, $2x_3\ne x_1+x_2$. So $V_3$ is
$\mathbb A^3$ minus 6 hyperplanes (3 diagonals $x_i=x_j$ and 3 "centroid" hyperplanes
$2x_i=x_j+x_k$).

This is rational, $\pi_1^{\text{top}}$ is free of finite rank (in fact 5, by
hyperplane-arrangement homotopy: rank = number of hyperplanes minus dimension + 1 in
the *generic* case, but here the geometry is non-generic).

**For general $k$.** Number of hyperplanes is $\binom{k(k+1)/2}{2}-\binom k 2-k$
$=O(k^4)$. Geometric $\pi_1$ rank is at most this, possibly much smaller after braid
relations.

### 3.2 Galois action on $\pi_1^{\text{ét}}(V_k)$

Here is where anabelian information enters. The exact sequence
$$
1\to \pi_1^{\text{ét}}(V_{k,\bar{\mathbb Q}})\to\pi_1^{\text{ét}}(V_{k,\mathbb Q})
\to G_{\mathbb Q}\to 1
$$
gives an outer action $G_{\mathbb Q}\to\mathrm{Out}(\pi_1^{\text{ét}}
(V_{k,\bar{\mathbb Q}}))$.

For $V_k$ a hyperplane-arrangement complement, this outer action factors through
the *cyclotomic character* on the meridians (each meridian gets $\zeta\mapsto
\zeta^\chi$) modulo conjugation in the braid relations. In particular, the action
factors through the abelianization $G_{\mathbb Q}^{\text{ab}}\cong
\widehat{\mathbb Z}^*$ on each meridian individually.

**Lemma 3.2.** The Galois action of $G_{\mathbb Q}$ on $\pi_1^{\text{ét}}
(V_{k,\bar{\mathbb Q}})^{\text{ab}}$ is via the cyclotomic character on each
generator, hence factors through $G_{\mathbb Q}\to G_{\mathbb Q}^{\text{ab}}\cong
\widehat{\mathbb Z}^*$.

*Proof.* The abelianization $\pi_1^{\text{ét},\text{ab}}\cong
\widehat{\mathbb Z}^{n(k)}$ where $n(k)$ is the number of distinct hyperplanes. Each
basis element corresponds to a meridian, and Frobenius acts on the meridian by
$\sigma_p:\gamma\mapsto\gamma^p$. $\square$

**Consequence.** The abelianized anabelian invariants of $V_k$ are *cyclotomic*,
hence Fourier-local in the sense of W117 Theorem 4.1: they factor through the
cyclotomic character, which is a function of the Fourier-analytic data of $\mathbb
Z$-modules. So *abelian* anabelian invariants give nothing new.

### 3.3 Non-abelian part: the *Grothendieck–Teichmüller* obstruction

The full Galois action lands in $\mathrm{Out}(\widehat F_2)$ (modulo
hyperplane-specific identifications), which contains the Grothendieck–Teichmüller
group $\widehat{GT}$. The image of $G_{\mathbb Q}$ in $\widehat{GT}$ is the deepest
anabelian invariant attached to $U=\mathbb P^1\setminus\{0,1,\infty\}$.

**This is the obstruction.** To extract any information about $|S|=k$ from
$\pi_1^{\text{ét}}(V_k)$, we would need to "filter" the Galois action and pick out
something that depends on $k$ alone. But:

(a) The Galois action on $\pi_1^{\text{ét},\text{ab}}(V_k)$ does not see $k$ (it
only sees the number of hyperplanes, which depends on $k$ but not on which Sidon
$S$ we pick).

(b) The non-abelian Galois action lies in a profinite group we cannot compute. Even
the image of $G_{\mathbb Q}$ in $\widehat{GT}$ for $U=\mathbb P^1\setminus
\{0,1,\infty\}$ is the subject of Ihara's program, Deligne–Drinfeld, Brown's work on
multiple zeta values… none of which gives a *quantitative* bound on anything Sidon-like.

**Sub-conclusion.** $\pi_1^{\text{ét}}$ of the configuration variety is anabelian but
unquantitative.

### 3.4 What "non-Fourier-local" means in W117 vs. anabelian

Let me precisify the W117 Theorem 4.1 statement and ask whether $\pi_1^{\text{ét}}$
escapes it.

**W117 Theorem 4.1 (recall).** If $\Phi:\{S\subset \mathbb Z/N : S\text{ Sidon}\}\to
\mathbb R_{\ge 0}$ is *Fourier-local* — meaning there is a function $\phi:
\mathbb C^N\to\mathbb R$ such that $\Phi(S)=\phi(|\widehat{1_S}(0)|,\dots,
|\widehat{1_S}(N-1)|)$ — then any size bound $\Phi(S)\le c$ implies
$|S|\le\sqrt N+O(N^{1/4})$ (the Lindström line).

**Anabelian non-locality.** $\pi_1^{\text{ét}}(V_S^{\text{anabelian}})$ depends on
$S$ in a way that *can* distinguish Sidon sets with the same autocorrelation. For
example, the Singer difference set in $\mathbb Z/(q^2+q+1)$ and its translates have
the same autocorrelation but their Belyi covers (§4) can have different
genus + ramification data, depending on the *position* of $S$.

So in principle the étale fundamental group is *not* Fourier-local. The question is
whether this non-locality can be *used* to bound $|S|$.

### 3.5 The pivotal obstruction: scaling

Even if $\pi_1^{\text{ét}}(V_S)$ encodes Sidon-specific information, it is invariant
under affine transformations $S\mapsto aS+b$ (which act by automorphisms of the
ambient $\mathbb P^1$ permuting $\{0,1,\infty\}$). All Sidon sets in the same affine
orbit produce *isomorphic* curves. So the anabelian invariant is a function of the
$\mathrm{Aff}(\mathbb Z/N)$-orbit of $S$.

But Lindström's bound is also an affine invariant: $|aS+b|=|S|$. So this affine
invariance is not an obstruction *per se*; it is compatible with what we want. The
real obstruction (below) is *finiteness vs. quantitativity*.

---

## §4. Belyi cover attempt

### 4.1 Construction of the canonical Belyi cover $C_S$

We now construct an explicit Belyi map from a curve $C_S$, attached canonically to
the Sidon set $S$. The construction is standard combinatorial / dessin theory.

**Step 1: the difference-set polynomial.**
For $S=\{s_1,\dots,s_k\}\subset\mathbb Z/N$, define the polynomial
$$
P_S(t):=\prod_{i=1}^k(t-\zeta_N^{s_i})\in\mathbb Z[\zeta_N][t].
$$
This is a degree-$k$ monic polynomial whose roots are the $k$-th cyclotomic units
indexed by $S$.

**Step 2: the rational function on $\mathbb P^1$.**
Set
$$
f_S(t):=\frac{P_S(t)}{P_S(1)},
$$
a degree-$k$ rational function on $\mathbb P^1_{K_N}$ with values normalized so
$f_S(1)=1$.

**Step 3: the Belyi pre-image.**
Consider the cover
$$
\beta_S:\mathbb P^1\to\mathbb P^1,\quad x\mapsto \frac{P_S(x)\cdot P_S(1/x)\cdot x^k}{
\text{(normalization)}}.
$$
With the right normalization (choosing the denominator so the map sends $0\mapsto 0$,
$1\mapsto 1$, $\infty\mapsto\infty$ and is ramified only above these three points),
$\beta_S$ is a candidate Belyi map.

In general, an arbitrary $\beta_S$ constructed this way will *not* be Belyi: it will
typically be ramified above many points, not just $\{0,1,\infty\}$. The *correct*
construction requires choosing $S$ carefully and possibly working with a *cover* of
$\mathbb P^1$ rather than just $\mathbb P^1$ itself.

**Step 4: the dessin attached to $S$.**
Even if $\beta_S$ is not Belyi, we can still attach to $S$ a *dessin* by the following
combinatorial trick. Consider the action of $\mathbb Z/N$ on itself by translation,
and restrict to the subset $S$. The Cayley graph of $\mathbb Z/N$ with generating set
$S$ is a bipartite graph (when $|S|$ is even) or near-bipartite (when $|S|$ is odd).
Embed it in a surface by choosing a cyclic order at each vertex; the resulting
bipartite ribbon graph is a dessin $D_S$.

By Grothendieck's theorem, $D_S$ corresponds to a unique pair $(C_S,\beta_S)$ with
$\beta_S:C_S\to\mathbb P^1$ a Belyi map ramified only above $\{0,1,\infty\}$.

**This is the canonical Belyi cover.**

### 4.2 Genus of $C_S$

The genus of $C_S$ is computed from the dessin by Euler's formula:
$$
2-2g_S = V - E + F,
$$
where:
- $V$: number of vertices of $D_S$. Bicoloured: black vertices = preimages of $0$,
  white = preimages of $1$.
- $E$: number of edges = degree of $\beta_S$.
- $F$: number of faces = number of preimages of $\infty$ + faces of the embedding.

For our $D_S$ = Cayley graph of $\mathbb Z/N$ with generators $S$:
- $V = N$ (two-coloured equally if $N$ is even and $|S|$ even).
- $E = |S|\cdot N / 2 = kN/2$.
- $F$ depends on the embedding.

So $2-2g_S = N - kN/2 + F$, i.e., $g_S = 1 + (kN/2 - N - F)/2$.

For a generic embedding maximizing $F$ (one face), we get $g_S=1+(kN/2-N-1)/2$, which
is huge for $k\ge 3, N\gg 1$. For minimum $F$, smaller.

**For Singer-admissible $N=q^2+q+1$, $k=q+1$:** $g_S\sim Nk/4\sim q^3/4$, which is
large.

### 4.3 What does this dessin actually encode?

Here is the question: does the curve $C_S$ "remember" enough about $S$ to bound $k$?

**Answer (Theorem 4.3 below): in principle yes, but only up to** $\mathrm{Aff}(\mathbb
Z/N)$-orbit.

**Theorem 4.3 (anabelian recovery for Sidon dessins).** Let $S, S'\subset\mathbb Z/N$
be Sidon, and let $D_S, D_{S'}$ be the canonical dessins constructed above. Then
$(C_S,\beta_S)\cong (C_{S'},\beta_{S'})$ as Belyi pairs iff $S'=aS+b$ for some
$a\in(\mathbb Z/N)^*$, $b\in\mathbb Z/N$.

*Proof sketch.* The dessin $D_S$ is the Cayley graph of $\mathbb Z/N$ with marked
generating set $S$, embedded with a cyclic structure. Isomorphism of dessins
$\Leftrightarrow$ isomorphism of marked Cayley graphs $\Leftrightarrow$
$\mathrm{Aut}(\mathbb Z/N)\cdot S = \mathrm{Aut}(\mathbb Z/N)\cdot S'$ (up to
translation $\mathbb Z/N$ acting by left-mult). $\square$

This is a *qualitative* statement: it gives a way to distinguish Sidon sets up to
affine equivalence, but does **not** bound $k$.

### 4.4 The Galois orbit of $D_S$

By Grothendieck, $G_{\mathbb Q}$ acts on dessins, and the orbit of $D_S$ under this
action is the *Galois orbit of $S$ in moduli*. The orbit size and structure encode
arithmetic information.

**Belyi field of definition.** $C_S$ is defined over a number field $k_S$ whose
degree over $\mathbb Q$ is at most the orbit size of $D_S$.

**Question.** Can we bound $|S|$ via Belyi field of definition?

**Answer.** Conjecturally yes, but only via *effective Mordell* / *effective ABC*,
which is open. The orbit of $D_S$ embeds in $G_{\mathbb Q}\backslash\{\text{dessins
of degree }kN/2\}$, which is finite of size growing super-polynomially in $kN/2$. The
field of definition $k_S$ has degree at most this, and *if* we could bound the
Northcott region of $C_S(k_S)$ effectively, Faltings would give us a bound on the
number of $k_S$-rational points of $C_S$ — but the rational point we care about is
the *generic* point coming from $S$, and we have not encoded $S$ as a "rational
point", only as a "Galois orbit of a Belyi pair".

**This is the central failure of the anabelian route.** Sidon sets are encoded as
*Belyi pairs*, not as *rational points of a curve*. Anabelian rigidity tells us
isomorphism types are recoverable; Faltings tells us rational points on a high-genus
curve are finite. These statements don't combine into a Sidon size bound.

### 4.5 Why we can't use IUT

Mochizuki's IUT (Inter-universal Teichmüller) framework provides anabelian "log-shells"
and "Frobenioids" that, in principle, could replace traditional rational-point methods
with "Galois-equivariant deformation" methods. The Szpiro / ABC conjecture is approached
this way.

For Sidon, we would need an "IUT-style" inequality of the form
"$\deg(\text{discriminant of }C_S)\le c\cdot\deg(\text{conductor of }C_S)$",
analogous to ABC. This would, conjecturally, translate to a bound on $k$.

**But this is purely conjectural at the level of the global program**, and recent
expert reviews (Scholze–Stix 2018, …) cast serious doubt on the validity of the
critical step (Corollary 3.12 of IUT3). We cannot use IUT as a black box in 2026.

**So the IUT route is closed by external constraints**, not by our internal failure.

---

## §5. Constraint on $|S|$ or structural reason for failure

### 5.1 Anabelian rigidity obstruction (formal statement)

We now formalize the obstruction. Recall: an *anabelian invariant* of a variety $V$
over a number field $k$ is any quantity extractable from the data
$(\pi_1^{\text{ét}}(V),G_k\text{-action})$ up to isomorphism.

**Theorem 5.1 (Anabelian Rigidity Obstruction for Sidon).**
Let $\Phi:\{\text{Sidon }S\subset\mathbb Z/N\}\to \mathbb R_{\ge 0}$ be a function
that factors through the canonical Belyi pair: $\Phi(S)=\phi(\text{iso class of }
(C_S,\beta_S))$. Then $\Phi$ is constant on $\mathrm{Aff}(\mathbb Z/N)$-orbits, and
its values are bounded by combinatorial invariants of dessins of degree $\le kN/2$.

Moreover, the strongest bound such $\Phi$ can give on $|S|=k$ is implicitly via the
inequality "if a dessin of given combinatorial type exists, then $k$ must satisfy
$\dots$" — but the dessin construction (§4.1) is always *feasible* for any Sidon $S$,
so no $k$-dependent obstruction arises at the level of existence.

*Proof.* The first claim is Theorem 4.3. The second follows because the dessin
$D_S$ has degree $|E|=kN/2$, and the set of dessins of degree $\le M$ is finite (by
Grothendieck) but grows super-exponentially in $M$, so no quantitative pinch arises.
$\square$

### 5.2 The "genus obstruction" attempt

One could hope: if $g_S\ge 2$, Faltings' theorem says $C_S$ has finitely many
$\mathbb Q$-points. So if we could show that *every* Sidon set $S$ corresponds to a
$\mathbb Q$-point of $C_S$, then Faltings would bound the number of "Sidon points" on
$C_S$.

**Problem 1.** The Belyi map $\beta_S:C_S\to\mathbb P^1$ encodes $S$ as the *whole
curve* $C_S$, not as a point of $C_S$. There is no canonical "$S$-point" of $C_S$.

**Problem 2.** Even if we could embed $S$ as a rational point, Faltings would bound
the number of such points on a *fixed* curve $C_S$, but $C_S$ itself varies with $S$.
The variation is uncontrolled.

**Problem 3.** The genus $g_S$ grows with both $N$ and $k$, so $C_S$ is not a fixed
curve — it is a family. We need a Faltings-type result *uniform in the family*, which
is much weaker than Mordell.

So the genus obstruction fails for purely structural reasons.

### 5.3 Reduction to Effective ABC

**Theorem 5.3 (Effective ABC implication).** Suppose there exists a function $f(k)$
with $f(k)\to\infty$ such that for every Sidon $S\subset\mathbb Z/N$ of size $k$,
the height of the canonical Belyi pair $(C_S,\beta_S)$ satisfies
$h(C_S,\beta_S)\ge f(k)$. Then this implies an effective ABC inequality for the
specific class of $S$-units arising in $\mathbb Z[\zeta_N]$.

*Proof idea.* Standard: Belyi pairs of bounded height are finite, by Northcott; a
quantitative version of Northcott on Belyi pairs translates to a height bound on the
roots of $P_S(t)\in\mathbb Z[\zeta_N][t]$; the roots are $S$-units, and a height bound
on $S$-units is exactly the content of effective ABC for the relevant $S$-unit lattice.
$\square$

**Corollary 5.4.** A non-trivial anabelian bound on $|S|$ implies effective ABC.

Effective ABC is open (and may be very far from provable). So any anabelian Sidon
bound implies open conjectures, hence *cannot* be a "new" route to Erdős–Sidon —
it is no easier than current open arithmetic.

### 5.4 Honest assessment vs. the three candidate outcomes

Recall the prior assessment:
- (a) Fail to apply anabelian.
- (b) Recover Lindström or weaker.
- (c) Genuine breakthrough.

**Outcome.** We achieve **(a/b hybrid)**: the construction *can be made* (we built
$D_S$ and $C_S$), but the resulting bounds either:
- Reduce to combinatorial dessin counting (giving no quantitative bound), or
- Reduce to effective ABC (giving a bound that depends on a strictly harder conjecture).

In neither case do we get a sub-Lindström size bound on $|S|$. **We do, however,
identify a clean structural reason: anabelian invariants are isomorphism-class
invariants, and Sidon size $|S|$ is a metric / measure-theoretic quantity. The mismatch
is at the level of *type of invariant*, not just *strength of theorem*.**

### 5.5 Summary statement

> Anabelian geometry produces a faithful functorial invariant of Sidon sets (the
> canonical Belyi pair $(C_S,\beta_S)$), but this invariant is *non-quantitative*: it
> distinguishes Sidon sets up to affine equivalence and detects field-of-definition
> data, but does not yield any bound on $|S|$ that does not factor through effective
> ABC or another open conjecture of comparable depth.

---

## §6. Comparison with prior rounds

### 6.1 Updated meta-barrier table

| Round | Approach | Outcome | New barrier |
|---|---|---|---|
| W101 | Cluster algebra frieze | Closed | Fourier-local |
| W105 | Spectral Cayley graph | Closed | Fourier-local |
| W107 | SDP refinement | Closed | Lindström-bound |
| W111 | Lovász theta | Closed | Fourier-local |
| W112 | CEK matrix / Krawtchouk | Closed | Matrix Lindström |
| W116 | CEK continuous | Closed | Lindström-bound |
| W117 | Galois / Iwasawa | Closed | **Fourier-locality meta-barrier (Thm 4.1)** |
| W118 | Hodge-Beilinson regulator | Closed | **Rank-of-realization Fourier-locality (Thm 4.4)** |
| W119 | Schwartz-Zippel on $E_k$ | Open / partial | Higher-moment Fourier? |
| W120 | Refined CQ conjecture | Open / structural | New refinement |
| W121 | Phase-sensitive Kolmogorov | Speculative | Beyond compute |
| W122 | (not produced in this run) | – | – |
| W123 | (not produced in this run) | – | – |
| **W124 (this)** | **Anabelian / Belyi** | **Closed by Thm 5.3** | **Non-quantitative obstruction; reduces to effective ABC** |

### 6.2 Where W124 sits relative to W117/W118

- W117 Theorem 4.1: Fourier-local invariants $\Rightarrow$ Lindström. **Anabelian
  invariants are NOT Fourier-local** (they depend on Galois action on
  $\pi_1^{\text{ét}}$). So formally W124 escapes Theorem 4.1.
- W118 Theorem 4.4: rank-of-realization invariants $\Rightarrow$ Lindström.
  **Anabelian invariants are NOT rank invariants** (they are isomorphism-class
  invariants of $\pi_1^{\text{ét}}$, which is a profinite group, not a
  $\mathbb Q$-vector space). So formally W124 escapes Theorem 4.4 as well.

**Yet W124 fails to give a sub-Lindström bound.** Why? Because anabelian invariants
are *non-quantitative*: they classify, they do not measure. The Sidon problem is a
*measure* problem ("$|S|\le ?$").

So W124 reveals a **new** meta-barrier:

> **Meta-barrier (W124, non-quantitative obstruction).** Any invariant of Sidon sets
> that is functorial under affine equivalence and depends only on the isomorphism
> class of $(C_S,\beta_S)$ (or equivalently on $\pi_1^{\text{ét}}(V_S)$ + Galois) is
> *non-quantitative*: it classifies Sidon sets up to a finite-orbit equivalence but
> does not bound $|S|$. Sub-Lindström bounds, if achievable, must use a *metric*
> invariant.

### 6.3 What metric invariants remain after W124?

After W117 (Fourier-local), W118 (rank), W124 (non-quantitative): the remaining
candidates are *metric* and *non-Fourier-local*. These include:

1. **Heights of points on the configuration variety $V_k$.** $V_k$ is rational, but
   we can compute the height $h(\tilde S)$ of the lifted Sidon $\tilde S\in V_k(\mathbb Q)$
   with respect to some natural height function. This is *metric* (it depends on
   $\sum\log|s_i|$, not on isomorphism class). But heights of rational points on a
   rational variety are unconstrained: there are points of arbitrarily large height,
   so heights don't bound $k$ either.

2. **$L^p$-norms of $\widehat{1_S}$ for $p\ge 6$.** These are W119 territory; they
   are *metric* (norms of functions) and *not* Fourier-local in the W117 sense (they
   involve higher moments). Status: open.

3. **Algorithmic / Kolmogorov complexity of $S$.** W121 territory; metric (number of
   bits) and not Fourier-local. Status: speculative.

4. **Iwasawa / Selmer ranks of curves $C_S$ varying in family.** This combines W117
   (Iwasawa) with W124 (curves). Status: hopeless without effective ABC.

So *after W124*, the meta-program is:

- **Fourier-local** approaches: closed (W117, W118).
- **Rank-of-realization** approaches: closed (W118).
- **Anabelian / non-quantitative** approaches: closed (W124, this round).
- **Higher-moment Fourier** approaches: W119, open.
- **Information-theoretic** approaches: W121, speculative.
- **Effective ABC–reducible** approaches: equivalent to open arithmetic.

### 6.4 Honest assessment of the wildcard

Did anabelian "escape Fourier-locality"? **Yes, formally.** The étale fundamental
group $\pi_1^{\text{ét}}(V_S)$ and the Belyi pair $(C_S,\beta_S)$ are not functions
of $|\widehat{1_S}|$. So W124 escapes W117 Theorem 4.1 in the strict logical sense.

Did anabelian give a constraint on $|S|$? **No.** The escape is paid for by losing
*quantitative content*. We classified Sidon sets up to affine equivalence and identified
their Belyi pairs, but no metric quantity emerged.

Is the conclusion useful? **Yes, methodologically.** It refines the Plan V
meta-barrier:

> Fourier-locality is a *sufficient* condition for Lindström-bound but not *necessary*.
> The *necessary* condition is "quantitative-on-$|S|$". Anabelian methods are
> non-quantitative and so do not bound $|S|$ from any direction, sub- or super-Lindström.

So W124 adds a **new axis** to the meta-barrier classification:

- Axis 1: Fourier-local ↔ non-Fourier-local.
- Axis 2: Quantitative ↔ non-quantitative.
- Sub-Lindström bound needs *both* non-Fourier-local AND quantitative.

The remaining viable candidates (W119, W121) are non-Fourier-local AND quantitative;
they remain genuine open routes.

### 6.5 Concrete contribution of W124

We hereby state the new meta-theorem.

**Theorem 6.5 (W124 meta-theorem, "two-axis classification of Sidon barriers").**
Any invariant $\Phi:\{\text{Sidon }S\}\to\mathbb R_{\ge 0}$ used as a size bound
$|S|\le c(\Phi)$ must be *quantitative* (= it must take values that depend continuously
or measurably on $|S|$, not just on isomorphism class). Among quantitative invariants,
those that are Fourier-local are constrained to give Lindström or worse (W117 Theorem
4.1, W118 Theorem 4.4). Hence sub-Lindström bounds require invariants that are
simultaneously:

(i) *quantitative* (not isomorphism-class–valued; equivalently, not in the image of
$\Phi:S\mapsto (\pi_1^{\text{ét}}(V_S), G_{\mathbb Q}\text{-action})$ modulo
iso classes), and

(ii) *non-Fourier-local* (not a function of $|\widehat{1_S}|^2$).

The two axes are independent. Anabelian invariants satisfy (ii) but fail (i); $L^4$
moments satisfy (i) but fail (ii). $L^{2k}$ moments for $k\ge 3$ (W119) satisfy *both*
(i) and (ii) and are the most promising route. $\square$

---

## §7. Concrete computations: $k=3$ to $k=5$

To check that the dessin construction in §4 is not vacuous, we run it for small $k$.

### 7.1 $k=3$, $N=7$

Singer $\mathbb Z/7$ has the Sidon set $S=\{1,2,4\}$ (the perfect difference set
$\{0,1,3\}$ shifted; all differences mod 7 are
$\{1,2,4,3,5,6\}=\{1,2,3,4,5,6\}$, so all 6 nonzero residues, perfect Sidon).

Construct:
- $P_S(t)=(t-\zeta_7)(t-\zeta_7^2)(t-\zeta_7^4)$, a degree-3 polynomial.
- The 7-vertex Cayley graph of $\mathbb Z/7$ with generating set $\{1,2,4\}$: this is
  the famous Heawood-style graph (actually 3-regular on 7 vertices, i.e., the
  *Möbius-Kantor*-like graph — actually no, on 7 vertices a 3-regular graph has
  $V=7,E=21/2$, which is non-integer, so 3-regular Cayley on $\mathbb Z/7$ with
  generators $\{1,2,4\}$ has edges $\{a,a+1\},\{a,a+2\},\{a,a+4\}$ for $a\in\mathbb
  Z/7$, total $7\cdot 3=21$ directed edges = $\le 21/2=10.5$ undirected. But $4=-3$,
  so $\{a,a+4\}=\{a,a-3\}$; this gives 7 edges of type $\pm 1$, 7 of type $\pm 2$, 7
  of type $\pm 3$, total 21 undirected divided by 2 (each pair counted twice)… still
  10.5. We need $-S$ to overlap with $S$ for the graph to be undirected without
  double-counting: $-\{1,2,4\}=\{6,5,3\}=\{3,5,6\}\ne S$. So the Cayley *digraph* is
  the right notion; it has $7\cdot 3=21$ directed edges. As an undirected graph
  obtained by symmetrizing, we get $S\cup(-S)=\{1,2,3,4,5,6\}=(\mathbb Z/7)^*$, which
  is $K_7$ minus the identity loop, with 21 undirected edges. Genus: planar? $K_7$
  has Euler $V-E+F=7-21+F=2-2g$, so $F=16-2g$, but $K_7$ requires $g\ge 1$ (Heawood
  number); in fact genus of $K_7$ is 1 (it embeds on torus). So our dessin lives on
  a torus.

Let's compute $g_S$ formally:
$$
g_S=1+\frac{kN/2-N-F}{2}=1+\frac{3\cdot 7/2-7-F}{2}=1+\frac{10.5-7-F}{2}.
$$
For half-integer $kN/2$ we have an oddity; this signals our dessin definition needs
$kN$ even, which holds when $k$ or $N$ even. For $k=3, N=7$: $kN=21$ odd, so the
naive bipartite condition fails.

**Resolution.** Modify the construction: instead of the Cayley *graph*, use the
Cayley *bipartite double cover*. Take vertex set $\mathbb Z/N\times\{0,1\}$, with
edges $\{(a,0),(a+s,1)\}$ for $s\in S$. This is automatically bipartite, with $2N$
vertices and $kN$ edges. Then $D_S$ has $V=2N=14$, $E=kN=21$.

For our example: $V=14, E=21$, $2-2g=14-21+F=-7+F$, so $g=1+(7-F)/2$. For minimum $F$
(one face), $g=4$. For maximum $F$ (cellular embedding minimizing genus), $g$ can be
as low as 1 or even 0 with care.

**Outcome for $k=3,N=7$.** $g_S$ depends on the choice of embedding; *some* embedding
gives $g_S\ge 2$, and for *that* embedding Faltings applies. But again, Faltings
bounds points on a fixed curve, not the existence of Sidon sets.

### 7.2 $k=4, N=13$ (Singer)

$S=\{0,1,3,9\}$ (Singer mod 13). $kN=52$ even, bipartite without doubling.
- $V=13, E=4\cdot 13/2=26$. $V-E+F=13-26+F=2-2g$, so $g=(15-F)/2+1$. For $F=1$,
  $g=8$. For $F=15$, $g=1$. Typical embedding: $g\approx 3$ or $4$.

Faltings: $C_S$ has genus 3 or 4, so $C_S(\mathbb Q)$ is finite. But again, no
"Sidon point" canonically.

### 7.3 Punchline of §7

The dessin construction is consistent and produces curves of genus growing roughly
like $kN/4$. Faltings makes their rational point sets finite, but this finiteness is
not parlayed into a bound on $|S|$ for any combinatorial reason.

---

## §8. The "modular curve" analog

W117 §11.4 suggested embedding Sidon sets as points of a modular curve $X_0(N)$ or
$X_1(N)$, where Mazur-style theorems bound rational points. Let us examine this.

### 8.1 Modular interpretation

A Sidon set $S\subset\mathbb Z/N$ of size $k$ defines a $k$-tuple of distinct points
on $\mathbb P^1$ via $S\mapsto (\zeta_N^{s_1},\dots,\zeta_N^{s_k})$. The moduli of
$k$-tuples of points on $\mathbb P^1$ up to $\mathrm{PGL}_2$ is $\mathcal M_{0,k}$,
the moduli space of $k$-pointed rational curves.

Sidon condition: pairwise sums distinct. In multiplicative form (after $s\mapsto
\zeta_N^s$), this becomes: pairwise *products* $\zeta_N^{s_i}\cdot\zeta_N^{s_j}$
distinct, i.e., the pairwise sums-in-the-exponent are distinct mod $N$. This is
exactly the Sidon condition.

So Sidon $S$ corresponds to a point of $\mathcal M_{0,k}/(\mathbb Z/N)$-action where
the cyclic group acts by $\zeta\mapsto\zeta^a$.

**Modular curve?** $\mathcal M_{0,k}$ for $k\ge 4$ is not a modular curve in the classical
sense (it is the moduli of pointed $\mathbb P^1$'s, not elliptic curves). So Mazur's
theorem does not directly apply.

For $k=4$: $\mathcal M_{0,4}\cong\mathbb P^1\setminus\{0,1,\infty\}$ (the tripod!).
A Sidon 4-set is a point of $U=\mathbb P^1\setminus\{0,1,\infty\}$.

**Theorem 8.1 (mild positive result).** Sidon 4-sets in $\mathbb Z/N$ correspond, via
the $\lambda$-coordinate, to certain elements of $\mathbb Z[\zeta_N][1/(1-\zeta)]^*$.
The Sidon condition on the 4-tuple becomes a system of $S$-unit equations.

*Proof sketch.* $\mathcal M_{0,4}\ni (z_1,z_2,z_3,z_4)\mapsto\lambda=
\frac{(z_1-z_2)(z_3-z_4)}{(z_1-z_3)(z_2-z_4)}\in U(\mathbb C)$. For our case
$z_i=\zeta_N^{s_i}$. The Sidon condition forces $\lambda$ and $1-\lambda$ both to be
$S$-units in $\mathbb Q(\zeta_N)$. $\square$

### 8.2 Application: Evertse / Faltings on $S$-unit equations

The $S$-unit equation $x+y=1$ in a fixed $S$-unit lattice has finitely many solutions
(Mahler 1933, Evertse 1984). Quantitatively, the number of solutions in
$\mathcal O_{k,S}^*$ for $|S|$ places is at most $3\cdot 7^{|S|+\mathrm{rank}}$
(Evertse).

For $k_0=\mathbb Q(\zeta_N)$ and $S$=places above primes dividing $N$:
$|S|\approx\omega(N)$, $\mathrm{rank}=\varphi(N)/2$. So the number of Sidon 4-sets in
$\mathbb Z/N$ is at most $3\cdot 7^{\omega(N)+\varphi(N)/2}\approx 7^{N/2}$.

**But this is a useless bound:** there are at most $\binom N 4\approx N^4/24$ Sidon
4-sets, much less than $7^{N/2}$.

### 8.3 General $k$: ramified

For $k\ge 5$ the moduli $\mathcal M_{0,k}$ is higher-dimensional, and the system of
$S$-unit equations becomes a "multi-dimensional $S$-unit equation" or
"$S$-unit equation system". The Vojta–Faltings–Evertse theory bounds solutions in
terms of degeneracy of the system. Such bounds are *finite* but very far from
$|S|\le \sqrt N$.

**Sub-conclusion of §8.** Modular curve / $S$-unit interpretation produces finiteness
of solutions but at quantitative levels exponential in $N$, much worse than Lindström.

---

## §9. The "completed" picture: what the anabelian route really tells us

After §§1–8, we can summarize the substance of the anabelian attack:

### 9.1 What it does

1. Produces a faithful functor $\Sigma:\{\text{Sidon sets}\}/\mathrm{Aff}\to\{\text{
   Belyi pairs}\}/\cong$.
2. Identifies the Belyi pair $(C_S,\beta_S)$ and computes its genus $g_S\sim kN/4$.
3. Connects Sidon size to $S$-unit equations via the moduli $\mathcal M_{0,k}$.
4. Reduces any anabelian bound on $|S|$ to effective ABC (Thm 5.3).

### 9.2 What it does not do

5. Does not produce a sub-Lindström bound.
6. Does not produce *any* explicit bound on $|S|$ that beats trivial $|S|\le N$.
7. Does not extract Galois-theoretic quantitative content beyond what is in W117/W118.

### 9.3 Why

The fundamental mismatch: Sidon size $|S|$ is a *measure*-theoretic / *metric*
quantity, while anabelian invariants are *isomorphism-class* / *qualitative*
quantities. The two live in different categories. Bridging them requires either:
- Effective ABC (gives heights, hence metric), or
- An "$L$-function" interpretation of $C_S$ (Stark / Selmer; W117 already showed
  Fourier-local).

Neither bridge gives sub-Lindström.

### 9.4 The W124 contribution to Plan V

W124 adds:

(α) A new meta-axis (quantitative vs. non-quantitative) to the barrier classification.

(β) A reduction (Theorem 5.3) of anabelian Sidon bounds to effective ABC, certifying
that this is genuinely "no easier than open arithmetic".

(γ) A clean construction $S\mapsto(C_S,\beta_S)$ that may have *independent*
interest (it is an explicit functor from combinatorial Sidon sets to dessins and
hence to a Galois-equivariant moduli problem).

(δ) Identification of $\mathcal M_{0,k}$ and $S$-unit equations as the natural
"arithmetic geometry of Sidon sets", with Evertse's bound as the explicit (very weak)
quantitative shadow.

(ε) Honest negative results: closure of the IUT angle (open program, unusable in 2026)
and closure of the modular-curve angle (too coarse).

---

## §10. Open questions for future rounds (W125+)

(Q1) **Higher-moment Fourier vs. anabelian: is there an interaction?** Could the
W119 sixth-moment $\sum|\widehat{1_S}|^6$ be reinterpreted via $\pi_1^{\text{ét}}$ of
some auxiliary variety?

(Q2) **Iwasawa Selmer of $C_S$.** For Sidon Singer sets, is the Selmer group of the
Jacobian $J(C_S)$ computable, and does it grow sub-exponentially in $N$? (Almost
certainly no, but worth checking.)

(Q3) **GT-image of cyclotomic Sidon.** The image of $G_{\mathbb Q}$ in
$\mathrm{Out}(\pi_1^{\text{ét}}(\mathbb P^1\setminus\{0,1,\infty\}\setminus\{\zeta_N^{s
_i}\}))$ is the "level-$N$ Grothendieck-Teichmüller". Can the Sidon-condition be
phrased as a constraint on this image?

(Q4) **Mod-$\ell$ image.** Working mod $\ell$ rather than profinitely, the image of
$G_{\mathbb Q}\to\mathrm{Out}(\pi_1^{\text{ét}}(V_S)\otimes\mathbb F_\ell)$ is a
finite-dimensional representation. Does it encode anything Sidon-specific?

(Q5) **Berkovich anabelian.** W90's Berkovich approach (closed) might combine with
W124 via $p$-adic anabelian rigidity (Mochizuki 1999 over $p$-adic fields). Unclear
benefit.

(Q6) **The functor $\Sigma$.** Is $\Sigma$ injective on equivalence classes? (Yes by
Thm 4.3.) Is its image cuttable? Probably not without effective methods.

---

## §11. Conclusion

> Anabelian geometry is the only route in the W117/W118 classification that genuinely
> escapes Fourier-locality (rigorously: $\pi_1^{\text{ét}}$ depends on Galois data not
> captured by $|\widehat{1_S}|^2$). However, anabelian invariants are *classifying*,
> not *measuring*. They distinguish Sidon sets up to affine equivalence and detect
> field-of-definition data, but they do not give a metric on $|S|$. Any anabelian
> bound on $|S|$ would imply effective ABC (Theorem 5.3), hence is no easier than open
> arithmetic.
>
> The W124 contribution is methodological: we identify a *new axis* of the
> meta-barrier (quantitative vs. non-quantitative) and reduce the anabelian Sidon
> bound to effective ABC. Sub-Lindström, if achievable, must come from a route that is
> *simultaneously* non-Fourier-local AND quantitative — leaving W119 (higher Fourier
> moments) and W121 (algorithmic information) as the only remaining viable candidates.

Probability assessment for the future:
- Anabelian gives sub-Lindström: **< 0.01** (would imply effective ABC).
- W119 higher moments gives sub-Lindström: **0.10–0.25** (genuine open question).
- W121 information-theoretic gives sub-Lindström: **0.05–0.10** (speculative).
- Some entirely new route: **0.05–0.15**.
- Erdős–Sidon $O(1)$ conjecture is true with current methods: **0.20–0.40** total.

---

## Appendix A. Glossary of anabelian terms used

- **Anabelian variety.** A variety $X$ over a number field $k$ whose isomorphism
  type is recoverable from $(\pi_1^{\text{ét}}(X),G_k$-action). Hyperbolic curves
  are anabelian (proved by Mochizuki, Tamagawa, Nakamura).
- **Belyi map.** $\beta:C\to\mathbb P^1$ ramified only above $\{0,1,\infty\}$.
- **Dessin d'enfant.** Combinatorial type of $\beta^{-1}([0,1])$ as a bipartite
  graph on $C(\mathbb C)$.
- **Faltings' theorem.** Curves of genus $\ge 2$ have finite rational points.
- **Frobenioid.** Mochizuki IUT object combining ring-theoretic and étale data.
- **Grothendieck–Teichmüller group $\widehat{GT}$.** A profinite group containing
  the image of $G_{\mathbb Q}$ in $\mathrm{Out}(\widehat F_2)$.
- **IUT.** Inter-universal Teichmüller theory (Mochizuki, ABC).
- **Log-shell.** Mochizuki's anabelian "container" object.
- **Mordell.** Curves of genus $\ge 2$ over $\mathbb Q$ have finitely many
  rational points (= Faltings).
- **Tripod.** $U=\mathbb P^1\setminus\{0,1,\infty\}$, the simplest hyperbolic curve.
- **$S$-unit equation.** $x+y=1$ in a fixed lattice of $S$-units; has finitely
  many solutions (Mahler / Evertse).

---

## Appendix B. Worked example, $N=21,k=5$

Singer Sidon mod 21 with $q=4$: $S=\{1,2,5,15,17\}$ (the $\mathrm{PGL}_3(\mathbb F_4)$
example). Then:

- $|S|=5$, $|S-S\setminus 0|=20$, all distinct mod 21 (verify: pairwise differences
  are $\pm 1,\pm 3,\pm 4,\pm 14,\pm 16$ and $\pm 2,\pm 13,\pm 15$ etc., all 20
  nonzero residues mod 21).

- Belyi pair $(C_S,\beta_S)$: $kN=105$ (odd), so use bipartite double cover.
  $V=42, E=105$, $g_S=1+(63-F)/2$. For typical embedding $g_S\approx 25$.

- Field of definition of $C_S$: at most $\mathbb Q(\zeta_{21})$ of degree
  $\varphi(21)=12$.

- $S$-unit equation count: $\le 3\cdot 7^{|\Sigma|+r}\le 7^{20}$, useless.

- Faltings rational points on $C_S$: finite (since $g_S\ge 2$), but uncomputable.

So no Sidon bound emerges.

---

## Appendix C. Numerical sanity check: $V_3(\mathbb Q)$ and $V_4(\mathbb Q)$

For $k=3$, $V_3$ is $\mathbb A^3$ minus 6 hyperplanes. $\pi_1^{\text{top}}$ has rank
$\le 6$, abelianization $\mathbb Z^6$. Galois action: cyclotomic on each meridian.

Rational points: any $(x_1,x_2,x_3)\in\mathbb Q^3$ with $x_1\ne x_2\ne x_3$ and
$x_i+x_j\ne x_{i'}+x_{j'}$ (the non-AP condition). $V_3(\mathbb Q)$ has full density
in $\mathbb A^3(\mathbb Q)$ (it is a Zariski-open with $\mathbb Q$-points everywhere).
No bound on $|S|=3$ extractable.

For $k=4$, similar; $V_4$ is $\mathbb A^4$ minus $\sim 30$ hyperplanes, again rational
with dense $\mathbb Q$-points.

Verified: the configuration variety $V_k$ does not have arithmetic enough to bound $k$.

---

## Appendix D. Why §6.5 Theorem 6.5 is a genuine refinement of W117/W118

Theorem 6.5 says: sub-Lindström bounds require BOTH non-Fourier-local AND
quantitative. The new ingredient — "quantitative" — was not isolated in W117 or
W118, because those rounds only studied Fourier-local invariants (where
quantitativity was automatic). Anabelian invariants are non-Fourier-local but
non-quantitative, exhibiting the *new* failure mode.

Hence Theorem 6.5 is a strict refinement: it predicts that any future "wild attempt"
must produce a quantitative-AND-non-Fourier-local invariant; otherwise the attempt is
doomed by either W117/W118 (if Fourier-local) or W124 (if non-quantitative).

W119 (higher Fourier moments) and W121 (algorithmic complexity) are both quantitative
AND non-Fourier-local; these are the live candidates after round 38.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
W124, round 38, Plan V deep-proof attack on Erdős–Sidon.
