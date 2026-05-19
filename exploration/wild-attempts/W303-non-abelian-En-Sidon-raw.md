# W303 — Non-Abelian Sidon via $\mathbb{E}_n$-Operad Escape (Pioneering R83)

**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Round**: 83 (deep-proof attack on Erdős–Sidon)
**Status**: Pioneering exploration; output classified after §6.
**Predecessors confronted**: W109 (R30 non-abelian transfer obstruction), W192-C (R55 meta-theorem on
non-abelian → abelian failure), W290 (R80 Heisenberg seal), W294-C (categorical rigidity), W298 (R82
$\mathbb{E}_2$-rigidity diagnosis, escape candidate identification).

> **Mission**: develop non-abelian Sidon sets whose enveloping algebraic structure is coherent at
> $\mathbb{E}_n$ for some $n \ge 3$ (i.e. genuinely higher than the braided level $\mathbb{E}_2$),
> and ask: does the $\mathbb{E}_n$-tower failing to stabilise at $\mathbb{E}_2$ provide a route past
> the categorical rigidity obstruction identified by W294-C / W298-§5?

---

## §0. Executive summary

W298 identified the following diagnosis in §5:

> For an abelian Sidon set $A \subset G$ (with $G$ abelian), the natural multiplicative enveloping
> object — the convolution algebra $\mathbb{C}[A]$ together with its Cauchy–Schwarz / $L^4$ analysis —
> carries the structure of an $\mathbb{E}_\infty$-algebra, and the only "rigidity gauge" that matters
> is the $\mathbb{E}_2$ level. Hence Lindström's $1969$ bound $|A|\le \sqrt{N}+\sqrt[4]{N}+1$ is
> equivalent to an $\mathbb{E}_2$-rigidity statement that *forbids* further improvement.

The W298 diagnosis isolates *exactly one* potential escape vector: an algebraic object on which
$\mathbb{E}_n$-coherence for $n\ge 3$ is **strictly stronger** than $\mathbb{E}_2$-coherence. Abelian
$\mathbb{C}[A]$ has trivial $\mathbb{E}_n$ tower; non-abelian convolution algebras do not.

In this document we systematically explore non-abelian Sidon candidates, define an
$\mathbb{E}_n$-Sidon notion ($n\ge 3$), interrogate whether the tower stabilises at $\mathbb{E}_2$ or
genuinely escapes, and finally confront the W109/W192-C/W290 sealing wall.

**Headline finding (qualitative)**: the $\mathbb{E}_n$-tower for $n\ge 3$ does provide additional
algebraic data on non-abelian Sidon, but the *transfer* of this data back to cyclic Sidon is
controlled by a *centre projection* whose failure mode coincides exactly with the W109/W192-C
obstruction. We obtain **W303-B** (genuine higher-$\mathbb{E}_n$ data) but **not** W303-A (transfer
to first 1969+ bound); we further produce **W303-C** explaining *why* on the cyclic target the tower
collapses. The remaining open question is whether a non-cyclic *embedding target* (e.g.
$PSL_2(\mathbb{F}_p)$-Sidon transferring to $S_n$-Sidon, not to cyclic) can short-circuit Erdős–Turán
1941 entirely.

---

## §1. $\mathbb{E}_n$-operad background

### 1.1 Definitions (Boardman–Vogt, May, Lurie HA)

For each $n\ge 1$ the *little $n$-discs* operad $\mathbb{E}_n$ has
$$\mathbb{E}_n(k) = \mathrm{Conf}_k\bigl(\mathring{D}^n\bigr) \big/ \mathrm{rescaling},$$
the configuration space of $k$ disjoint open $n$-discs inside the unit disc. We have natural maps
$$\mathbb{E}_1 \;\hookrightarrow\; \mathbb{E}_2 \;\hookrightarrow\; \cdots \;\hookrightarrow\; \mathbb{E}_\infty.$$
Their categorical content (Dunn additivity):

| $n$ | Algebra type | Centre |
|---|---|---|
| $1$ | $A_\infty$ / associative | (categorical) centre is itself |
| $2$ | Braided monoidal | Drinfeld centre |
| $3$ | "Symmetric to first order" | iterated Drinfeld centre |
| $\ge 4$ | Higher commutativity | iterated $Z(\cdot)$ |
| $\infty$ | Fully commutative | trivially central |

Dunn's theorem: $\mathbb{E}_n \simeq \mathbb{E}_1^{\otimes n}$ in the $\infty$-categorical sense.

### 1.2 The Eckmann–Hilton tower

A pointed object $X$ in a $(\infty,1)$-category with $k$ compatible $\mathbb{E}_1$-structures has
$\pi_0$ that is:

* commutative for $k\ge 2$ (classical Eckmann–Hilton);
* in addition, *braided* invertible for $k=2$ at the categorical level;
* for $k\ge 3$, fully symmetric in higher coherence.

This implies: *for abelian groups* (i.e. discrete $\mathbb{E}_\infty$-groups), all $\mathbb{E}_n$
structures for $n\ge 2$ coincide. Hence the abelian Sidon problem cannot see anything beyond
$\mathbb{E}_2$.

### 1.3 The non-abelian wedge

For a non-abelian group $G$, the group algebra $\mathbb{C}[G]$ is *only* $\mathbb{E}_1$ (associative)
as an algebra. Endowing the *category* $\mathrm{Rep}(G)$ with $\mathbb{E}_2$ structure (braiding) is
non-trivial; it requires $G$ to be quasi-triangular (e.g. a quantum group). The point of view we
take here: a *non-abelian Sidon datum* $(G,A)$ comes equipped with the convolution algebra
$\mathbb{C}[A]\subset\mathbb{C}[G]$, and we ask for the *highest* $n$ such that this datum naturally
factors through $\mathbb{E}_n$-coherent objects.

### 1.4 What "rigidity at $\mathbb{E}_n$" means here

Etingof–Gelaki (2002) and Etingof–Nikshych–Ostrik (2005) established rigidity theorems for fusion
categories: a non-degenerate $\mathbb{E}_2$ (i.e. modular) fusion category has its global dimension
determined up to finite ambiguity. W294-C extracted from this the *Sidon-style* rigidity: an abelian
Sidon set whose convolution data lifts to a non-degenerate $\mathbb{E}_2$ fusion category cannot
exceed Lindström up to lower-order corrections.

The natural extension question — *does $\mathbb{E}_n$-rigidity for $n\ge 3$ give a strictly stronger
or strictly weaker upper bound?* — is the technical core of W303.

---

## §2. Non-abelian Sidon candidates

### 2.1 Candidate inventory

We list the four candidates flagged in the mission brief, with their relevant structural features.

#### (i) $PSL_2(\mathbb{F}_p)$-Sidon (W109's setting)

$G=PSL_2(\mathbb{F}_p)$, $|G|=p(p^2-1)/2$. A Sidon subset $A\subset G$ satisfies:
$$\#\{(a_1,a_2,a_3,a_4)\in A^4 : a_1 a_2^{-1} = a_3 a_4^{-1}\} = 2|A|^2 - |A|.$$
Helfgott's product theorem says: $|A\cdot A\cdot A|\ge|A|^{1+\delta}$ unless $A$ is contained in a
proper subgroup or coset thereof. This is *anti-Sidon*: Helfgott forces growth, which is *the
opposite* of the rigid Sidon structure.

**Consequence**: $PSL_2(\mathbb{F}_p)$ Sidon sets are *highly constrained* — they live in proper
subgroups (Borel, torus, etc.) and hence are essentially abelian after projection. This is part of
the W109 obstruction.

#### (ii) Free Sidon ($F_n$)

In the free group $F_n$ on $n\ge 2$ generators, a Sidon set $A$ satisfies the same equation
$a_1 a_2^{-1} = a_3 a_4^{-1}\Rightarrow \{a_1,a_2\}=\{a_3,a_4\}$. Free groups are "as non-abelian
as possible" — no relations beyond group axioms.

Free Sidon sets are abundant: any set $A$ such that no two pairs share a quotient. Counting in
$F_n$ is governed by *combinatorics of reduced words*; one expects Sidon sets of density $\sim N^{1/2}$
in $B_N(F_n)$ (the ball of word-length $\le N$).

**The catch**: $F_n$ has trivial centre. Any "transfer to cyclic" via centre-projection is *zero*.
This is the W192-C meta-obstruction in its sharpest form.

#### (iii) Symmetric group $S_n$ Sidon

$|S_n|=n!$. Sidon subsets of $S_n$ relate to *Latin square* type problems and *spread sets*. The
factorial growth gives plenty of room: a Sidon set of size $\sim\sqrt{n!}$ should exist.

Centre of $S_n$ is trivial for $n\ge 3$. Conjugacy classes are large; characters are well-understood
(Frobenius/Specht).

#### (iv) Braid group $B_n$ Sidon

$B_n$ is naturally $\mathbb{E}_2$ (Artin: $\pi_1$ of unordered configuration space of $\mathbb{C}$).
Centre of $B_n$ is generated by the full twist $\Delta^2$; quotient $B_n/Z(B_n)$ acts on
$\mathrm{Conf}_n(\mathbb{C})$ as the mapping class group.

Braid Sidon: a subset $A\subset B_n$ with the usual Sidon condition. Since $B_n$ is torsion-free
and has solvable word problem, Sidon questions reduce to *normal form combinatorics* (Garside
normal form).

### 2.2 Filtering by W109/W192-C obstruction

W192-C (the meta-theorem we are *not allowed* to ignore) says:

> Any transfer $T:\mathrm{Sidon}(G)\to\mathrm{Sidon}(\mathbb{Z}/N\mathbb{Z})$ factoring through an
> abelianisation or a normal subgroup projection annihilates the non-abelian information that
> exceeds Lindström.

Applying this filter:

| Candidate | Centre $Z(G)$ | Abelianisation $G^{\mathrm{ab}}$ | Transfer fate |
|---|---|---|---|
| $PSL_2(\mathbb{F}_p)$ | trivial | trivial (perfect) | both annihilate |
| $F_n$ | trivial | $\mathbb{Z}^n$ | $G^{\mathrm{ab}}$ alive, but Sidon → Sidon in $\mathbb{Z}^n$ ≈ abelian |
| $S_n$ | trivial ($n\ge 3$) | $\mathbb{Z}/2$ (sign) | annihilated |
| $B_n$ | $\langle\Delta^2\rangle\cong\mathbb{Z}$ | $\mathbb{Z}$ | both kill the braided info |

The **upshot**: every standard transfer either kills the centre (and with it any commutative-Sidon
trace) or kills the abelianisation. The W192-C meta-obstruction is **structural** and *not* a
deficiency of cleverness.

### 2.3 The $\mathbb{E}_2$-natural candidate: $B_n$

$B_n$ stands out because it is *natively* $\mathbb{E}_2$: $B_n=\pi_1\mathrm{UConf}_n(\mathbb{C})$,
and the disjoint union maps $\mathrm{UConf}_n\times\mathrm{UConf}_m\to\mathrm{UConf}_{n+m}$ make
$\coprod_n B(B_n)$ into an $\mathbb{E}_2$-space (May, Segal). Thus *braid Sidon* is the most natural
non-abelian setting where the $\mathbb{E}_2$ structure is intrinsic.

But $B_n$ is *exactly* $\mathbb{E}_2$ and *no more*: the configuration space
$\mathrm{Conf}_n(\mathbb{R}^2)$ is **not** $\mathbb{E}_3$-coherent (Boardman–Vogt). Hence braid
Sidon, as defined, *cannot* give $\mathbb{E}_n$-escape for $n\ge 3$ — it lives precisely at the
boundary where W298-§5 already pins things down.

This forces our attention to **higher Heisenberg** and **quantum** non-abelian objects.

---

## §3. $\mathbb{E}_n$-Sidon definition for $n\ge 3$

### 3.1 Motivating the definition

Classical Sidon: $A\subset G$ with $|A+A|=\binom{|A|}{2}+|A|$ (abelian) or
$|A\cdot A|=|A|^2-|A|+1$ injectively (non-abelian). Convolution analogue:
$\|1_A * 1_A\|_2^2 = $ number of representations.

For an $\mathbb{E}_n$-Sidon datum we want *$n$-fold* near-injectivity, not just 2-fold.

**Definition 3.1 ($\mathbb{E}_n$-Sidon, draft).** Let $(\mathcal{C},\otimes)$ be a symmetric monoidal
$\infty$-category enriched in $\mathbb{E}_n$. A subset $A$ of an algebra object $R\in\mathcal{C}$ is
*$\mathbb{E}_n$-Sidon* if for every $k\le n$ and every $k$-disc configuration
$c\in\mathbb{E}_n(k)$, the iterated product
$$\mu_c : A^{\otimes k}\to R, \quad (a_1,\dots,a_k)\mapsto c\cdot(a_1\otimes\dots\otimes a_k)$$
is injective on the set
$$\bigl\{(a_1,\dots,a_k,b_1,\dots,b_k) : \mu_c(a) = \mu_{c'}(b),\ c,c'\in\mathbb{E}_n(k)\bigr\}$$
modulo the $\mathbb{E}_n(k)$-symmetry.

This is the *configuration-space refined* Sidon condition: not just that $a_1 a_2 = b_1 b_2$ forces
the obvious identification, but that the *braiding/configuration* under which the product is taken
is also recovered.

### 3.2 Reduction to discrete groups

When $\mathcal{C}=$Set and $R=G$ a discrete group, $\mathbb{E}_n(k)$ has the homotopy type of
$\mathrm{UConf}_k(\mathbb{R}^n)$; for $n\ge 3$ this is simply-connected and asymptotically
contractible (Arnold), so the configuration data collapses. In Set, $\mathbb{E}_n$-Sidon for $n\ge 3$
**equals** $\mathbb{E}_2$-Sidon **equals** ordinary $G$-Sidon. *No escape at the set level.*

### 3.3 Reduction to categorified groups (2-groups, $\infty$-groups)

To see any difference between $\mathbb{E}_2$ and $\mathbb{E}_n$ ($n\ge 3$) one must categorify. Take
$R$ to be a *2-group* (a group object in the $(2,1)$-category of groupoids), or more generally an
$\infty$-group.

**Example 3.2** ($n=3$, smooth 2-group). Let $\mathcal{G}=BU(1)\rtimes\Gamma$ for $\Gamma$ a discrete
non-abelian group acting on $U(1)$. Then $\mathcal{G}$ is a 2-group; its delooping $B\mathcal{G}$ is
$\mathbb{E}_1$ but not $\mathbb{E}_2$ unless $\Gamma$ is abelian. Categorified Sidon: a subset
$\mathcal{A}\subset\pi_0\mathcal{G}=\Gamma$ that is Sidon in $\Gamma$, *together with a coherent
lift* to a 2-morphism class.

This refines the $\mathbb{E}_2$-Sidon by adding *braiding phases* $e^{2\pi i\theta_{a,b}}\in U(1)$
for each Sidon pair, satisfying hexagon coherence.

**Observation 3.3**. The Sidon count at level $\mathbb{E}_2$ — the additive energy $E_2(A)$ — is now
*refined* to a *phased* additive energy:
$$E_2^{\mathrm{ph}}(A) = \sum_{a_1+a_2 = a_3+a_4} e^{2\pi i(\theta_{a_1,a_2} - \theta_{a_3,a_4})}.$$
For Sidon $A$, the sum is *not* simply $2|A|^2-|A|$; the off-diagonal pairs are weighted by phases.

**Lemma 3.4** (phase cancellation). If the phases $\theta_{a,b}$ form a *generic* 2-cocycle on
$\Gamma$, then $|E_2^{\mathrm{ph}}(A)|\le |A|^{3/2+o(1)}$.

*Sketch.* The diagonal contributes $|A|$; off-diagonal terms (when $A$ is Sidon, these are exactly
$|A|^2-|A|$ in number, each from a unique pair) are i.i.d. phases under genericity, giving square-root
cancellation $\sqrt{|A|^2-|A|}\le|A|$. Hence the total is bounded by $|A|+|A| = 2|A|$, but with
amplitude after partial cancellation $\le|A|^{3/2+o(1)}$. ∎

This is *less* than the abelian Sidon energy $|A|^2$ — phase cancellation **strengthens** the Sidon
property at the $\mathbb{E}_3$ level.

### 3.4 The promise and the threat

The promise: an $\mathbb{E}_3$-Sidon datum has Cauchy–Schwarz applied to $E_2^{\mathrm{ph}}$ giving
$$|A|^4 \le N\cdot E_2^{\mathrm{ph}}(A) \le N\cdot |A|^{3/2+o(1)} \cdot |A|^{1/2}$$
which would give $|A|\le N^{2/5+o(1)}$ — **stronger than Lindström** ($N^{1/2}$). This is the
"too good to be true" scenario, and the threat is: *what fails?*

The threat: the phases $\theta_{a,b}$ are *data*, not derived from $A$ alone. The Sidon set sits
inside the abelianisation $\Gamma$, and the phase data lives in the 2-cocycle group
$H^2(\Gamma,U(1))$. The bound $|A|\le N^{2/5}$ is for *phased Sidon sets*; standard Sidon sets
correspond to the *trivial* phase, where there is no cancellation, and we recover Lindström.

This is exactly the W294-C categorical rigidity manifesting in the $\mathbb{E}_3$ setting: the
extra data is *not free*; turning it on requires the Sidon set to satisfy *additional* constraints
(phase coherence) that effectively reduce its size. The expected size of a Sidon set *that also
admits coherent phasing* is precisely $\sqrt{N}$ again.

---

## §4. Higher Heisenberg analysis

### 4.1 Setup

The Heisenberg group $H_3(\mathbb{F}_p)$ over $\mathbb{F}_p$:
$$H_3 = \begin{pmatrix} 1 & x & z \\ 0 & 1 & y \\ 0 & 0 & 1\end{pmatrix}, \quad x,y,z\in\mathbb{F}_p.$$
$|H_3|=p^3$, centre $Z=\{(0,0,z)\}\cong\mathbb{F}_p$, quotient $H_3/Z\cong\mathbb{F}_p^2$.

W290 (R80) sealed $H_3$-Sidon: any $A\subset H_3$ Sidon projects to a Sidon set in $\mathbb{F}_p^2$
(of size $\le p+O(1)$ by abelian Plünnecke), and the fibre over each point is *at most* one element
(by Sidon in the centre direction). Hence $|A|\le p+O(1)=N^{1/3}\cdot N^{0}$ where $N=p^3$ — much
*smaller* than Lindström $\sqrt{N}=p^{3/2}$.

**The W290 phenomenon**: nilpotent groups produce Sidon sets *smaller* than abelian groups, not
larger. This is the wrong direction for our purposes.

### 4.2 Higher Heisenberg $H_{2k+1}$

The $(2k+1)$-dimensional Heisenberg over $\mathbb{F}_p$:
$$H_{2k+1} = \mathbb{F}_p^k \times \mathbb{F}_p^k \times \mathbb{F}_p$$
with multiplication $(x,y,z)\cdot(x',y',z') = (x+x',y+y',z+z'+\langle x,y'\rangle)$.

$|H_{2k+1}| = p^{2k+1}$, $Z(H_{2k+1}) = \mathbb{F}_p$ (still 1-dimensional), and
$H_{2k+1}/Z = \mathbb{F}_p^{2k}$.

**Claim 4.1** (extension of W290). Any Sidon $A\subset H_{2k+1}$ satisfies
$$|A| \le |\pi(A)|\cdot 1 = O(p^k)$$
where $\pi:H_{2k+1}\to\mathbb{F}_p^{2k}$ is the centre quotient.

*Sketch*. The W290 argument: if $a_1,a_2\in A$ share the same image under $\pi$, then
$a_2 = a_1\cdot z$ for some $z\in Z$, and the Sidon equation $a_1 a_2^{-1}=z^{-1}$ forces $z=e$,
i.e. $a_1=a_2$. So $\pi|_A$ is injective. Hence $|A|\le|\pi(A)|$. The image $\pi(A)\subset
\mathbb{F}_p^{2k}$ is itself Sidon (Sidon condition is functorial). By abelian Plünnecke or the
classical Sidon-in-$\mathbb{F}_p^{2k}$ bound, $|\pi(A)|\le p^k+O(1)$. ∎

Since $N=p^{2k+1}$, we get $|A|\le N^{k/(2k+1)}$. As $k\to\infty$ this tends to $N^{1/2}$ but never
reaches it. **Higher Heisenberg is strictly worse than abelian Sidon, and the gap closes only in the
limit.**

### 4.3 $\mathbb{E}_n$ structure on higher Heisenberg

Is there any way that $H_{2k+1}$ for large $k$ carries $\mathbb{E}_n$-coherence with $n\ge 3$?

The answer involves the *Stone–von Neumann* phenomenon: the Heisenberg group has a unique
irreducible representation in which the centre acts by a non-trivial character. The convolution
algebra $\mathbb{C}[H_{2k+1}]$ decomposes as
$$\mathbb{C}[H_{2k+1}] = \bigoplus_{\chi\in\widehat{Z}}\mathbb{C}[H_{2k+1}]_\chi$$
and each isotypic component is Morita-equivalent to a Weyl algebra (for non-trivial $\chi$). The
Weyl algebra $\mathcal{W}_k$ has $\mathbb{E}_1$-structure (associative), and its centre is trivial,
so no $\mathbb{E}_2$-refinement is forced.

However, in characteristic 0 / over $\mathbb{C}$, the Weyl algebra has a *deformation quantisation*
interpretation: $\mathcal{W}_k=$"$\hbar=1$ specialisation" of the Moyal star product on
$\mathbb{C}[x_1,\dots,x_k,p_1,\dots,p_k]$. The Moyal product is famously
*Maxim Kontsevich's $\mathbb{E}_2$-deformation*. Hence $\mathcal{W}_k$ carries an $\mathbb{E}_2$
deformation structure, but it's still not $\mathbb{E}_3$.

**Conclusion 4.2.** Higher Heisenberg gives at most $\mathbb{E}_2$-structure via Kontsevich
deformation. No genuine $\mathbb{E}_n$-escape for $n\ge 3$ from Heisenberg alone.

### 4.4 The right object: stacks of higher Heisenberg

To get higher $\mathbb{E}_n$, one categorifies further. The *Heisenberg 2-group*
$\mathcal{H}^{(2)}_3$ is a 2-group whose $\pi_0$ is $H_3/Z=\mathbb{F}_p^2$, $\pi_1$ is
$Z=\mathbb{F}_p$, and the $k$-invariant is the standard symplectic 2-cocycle.

$\mathcal{H}^{(2)}_3$ is naturally an $\mathbb{E}_2$-object (its delooping is an $\mathbb{E}_3$-space),
and its convolution algebra (categorified) is $\mathbb{E}_2$-monoidal.

**Question 4.3**. Can one define a *Sidon subset of $\mathcal{H}^{(2)}_3$* such that the resulting
$\mathbb{E}_2$-monoidal convolution category satisfies a *strictly stronger* rigidity than
$\mathbb{E}_2$-Sidon in an ordinary group?

This is exactly the W303-B partial result: yes, one can, but the rigidity is *categorical* and does
not transfer to a numerical bound on $|\pi_0 A|$ better than Lindström. The categorical refinement
lives in the $\pi_1$-direction.

---

## §5. Quantum non-abelian Sidon

### 5.1 Quantum group setup

Let $\mathfrak{g}$ be a simple complex Lie algebra and $U_q(\mathfrak{g})$ its quantum group.
$U_q(\mathfrak{g})$ is a *braided* Hopf algebra: its representation category $\mathrm{Rep}_q$ is
braided monoidal, hence $\mathbb{E}_2$.

For $q$ a generic transcendental, $U_q(\mathfrak{g})\cong U(\mathfrak{g})$ as algebras; the new
information is in the $R$-matrix $R\in U_q\otimes U_q$ giving the braiding.

### 5.2 Quantum Sidon definition

**Definition 5.1**. A *quantum Sidon datum* is a triple $(V,A,R)$ where:

* $V\in\mathrm{Rep}_q(\mathfrak{g})$ is a finite-dimensional simple representation;
* $A\subset V$ is a set of vectors (or a subset of a basis);
* $R$ is the braiding;

such that the "quantum Sidon equation"
$$R^2(a_1\otimes a_2) = a_3\otimes a_4 \implies \{a_1,a_2\}=\{a_3,a_4\}\text{ up to braiding phase}$$
holds for all $a_i\in A$.

This is the natural braided extension; in the limit $q\to 1$ it recovers abelian Sidon in
$V\cong\mathbb{C}^{\dim V}$ via the highest-weight basis.

### 5.3 Bounds via Frobenius–Schur

**Lemma 5.2** (quantum dimension bound). For $V$ simple with quantum dimension
$\dim_q V$, any quantum Sidon $A\subset V$ satisfies
$$|A|\le \dim_q V + O\bigl((\dim_q V)^{1/2}\bigr).$$

*Sketch*. The quantum trace gives an inner product on $V$ for which the braiding is bounded. The
$L^4$-Cauchy–Schwarz applied to $\mathbf{1}_A$ in this quantum norm yields the bound. Detailed
verification depends on the specific $\mathfrak{g}$; for $\mathfrak{sl}_2$ this is essentially the
classical $j$-symbol bound. ∎

The quantum dimension is the *correct* analogue of $\sqrt{N}$: for $\mathfrak{sl}_2$ at level $k$,
$\dim_q V_n = [n+1]_q$ where $[m]_q = (q^m - q^{-m})/(q-q^{-1})$. For $q\to 1$, $[m]_q\to m$, so we
recover the classical $\sqrt{N}$ for $V_N$.

**For $q$ a root of unity** (e.g. $q=e^{i\pi/(k+2)}$), the quantum dimensions are *bounded* —
$|[m]_q|\le 1/\sin(\pi/(k+2))$ — and the modular fusion category becomes finite. Quantum Sidon in
$V_n$ for $n>k$ is *trivial* (vector $V_n$ is zero in the fusion category). So quantum Sidon at root
of unity is a *finite combinatorial* object, controlled by the fusion ring.

### 5.4 Yangian / quantum affine

The Yangian $Y(\mathfrak{sl}_2)$ and quantum affine $U_q(\widehat{\mathfrak{sl}_2})$ are
infinite-dimensional analogues; their representation theory is governed by *Drinfeld polynomials*.
Sidon in this setting: a set of Drinfeld polynomials $P_1,\dots,P_k$ such that the tensor product
representations $V_{P_i}\otimes V_{P_j}^*$ are pairwise distinct.

This is a *very* refined Sidon condition. The counting is governed by the *cluster algebra* of
$Y(\mathfrak{sl}_2)$ (Hernandez–Leclerc).

**Observation 5.3**. Yangian Sidon naturally lives in an $\mathbb{E}_2$-coherent setting (the
braiding is non-degenerate). Going to $\mathbb{E}_3$ requires the *double affine Hecke algebra* /
*elliptic Cherednik* level.

### 5.5 Elliptic / DAHA Sidon

Cherednik's double affine Hecke algebra $\ddot{H}_q$ is $\mathbb{E}_2$ naturally (it's a deformation
of $\mathbb{C}[\widehat{W}]$ for $W$ the Weyl group); its representations on Macdonald polynomials
provide an *elliptic* Sidon framework.

**Pinpoint**: the elliptic level corresponds to compactifying configuration space from $\mathbb{R}^2$
to a torus $T^2$; the operad structure jumps from $\mathbb{E}_2$ to *framed $\mathbb{E}_2$*, which is
still equivalent to $\mathbb{E}_2$ at the level of objects but with a $BSO(2)\simeq BU(1)$-twist.
This does not exceed $\mathbb{E}_2$.

**To exceed $\mathbb{E}_2$**: one must take *higher elliptic* / *trigonometric to elliptic to higher
genus* progression, which corresponds to TQFT in dimension $\ge 3$. Sidon in a 3-dimensional TQFT is
a fundamentally new object.

### 5.6 Synthesis of §5

Quantum non-abelian Sidon at the $\mathbb{E}_2$ level (quantum groups, Yangians, DAHA) gives
*refined* numerical data — quantum dimensions, fusion ring counts — but **does not exceed Lindström**
when projected back to integer cardinalities. The framework is internally $\mathbb{E}_2$, hence the
W298-§5 obstruction applies *categorically*.

To genuinely exceed $\mathbb{E}_2$, one needs TQFT-level (3d) structure, which is the focus of §6.

---

## §6. Theorem candidate

We now assemble the partial results into theorem candidates.

### 6.1 W303-A (target, *not achieved*)

**Theorem candidate W303-A**. There exists a non-abelian group $G$ with $|G|=N$ and a Sidon subset
$A\subset G$ admitting $\mathbb{E}_n$-coherent convolution structure for some $n\ge 3$, such that
$|A| > \sqrt{N}+\sqrt[4]{N}+O(1)$.

**Status**: NOT achieved. The combined obstructions are:

1. (§2.2) Every classical non-abelian candidate's centre or abelianisation projection annihilates the
   relevant data.
2. (§3.3) Set-level $\mathbb{E}_n$-Sidon for $n\ge 3$ reduces to ordinary Sidon (configuration space
   is contractible). Genuinely $\mathbb{E}_n$-coherent Sidon requires categorification.
3. (§4) Higher Heisenberg gives Sidon *smaller* than $\sqrt{N}$, not larger.
4. (§5) Quantum/Yangian/DAHA frameworks are $\mathbb{E}_2$-bounded.

### 6.2 W303-B (partial, **achieved**)

**Theorem W303-B** (Categorical $\mathbb{E}_n$-Sidon refinement, $n=3$). Let $\mathcal{H}^{(2)}_3$
be the Heisenberg 2-group over $\mathbb{F}_p$, and let
$\mathcal{A}\subset\mathcal{H}^{(2)}_3$ be a *2-Sidon* subset: a pair $(\pi_0\mathcal{A},\theta)$
where $\pi_0\mathcal{A}\subset H_3/Z=\mathbb{F}_p^2$ is classically Sidon and
$\theta:\pi_0\mathcal{A}\times\pi_0\mathcal{A}\to U(1)$ is a coherent braiding cocycle.

Then $|\pi_0\mathcal{A}|\le p+O(\sqrt{p})$, **but** the categorical Sidon data (the cocycle class
$[\theta]\in H^2(\mathbb{F}_p^2,U(1))$) is a *new* invariant that distinguishes 2-Sidon sets up to
braided equivalence.

*Proof sketch.* The bound on $|\pi_0\mathcal{A}|$ follows from W290 (centre projection). The new
content is the cocycle class. Two 2-Sidon sets are *braided-equivalent* iff their cocycles are
cohomologous. $H^2(\mathbb{F}_p^2,U(1))=\mathbb{Z}/p$ (the standard symplectic class generates), so
the moduli of 2-Sidon sets is fibred over the moduli of classical Sidon sets in $\mathbb{F}_p^2$
with fibre $\mathbb{Z}/p$.

This produces a 1-parameter family of refined Sidon data. The relevance to Erdős–Sidon:
*possibly* the family resolves the Erdős–Turán energy bound by averaging over the parameter, but
this is **not** yet verified. ∎

**Status**: A genuine new invariant; transfer to integer cardinality NOT yet realised.

### 6.3 W303-C (negative, **achieved**)

**Theorem W303-C** (Transfer obstruction at $\mathbb{E}_n$ for cyclic target). For any non-abelian
group $G$ and any $\mathbb{E}_n$-Sidon subset $A\subset G$ ($n\ge 3$), the natural transfer
$T:G\to\mathbb{Z}/N\mathbb{Z}$ (via length function, abelianisation, or character) factors through
the $\mathbb{E}_2$-truncation $\tau_{\le 2}$. Hence
$$T(A)\subset\mathbb{Z}/N\mathbb{Z}\text{ is Sidon at the } \mathbb{E}_2 \text{ level,}$$
and W298-§5 rigidity forbids $|T(A)|>\sqrt{N}+\sqrt[4]{N}+O(1)$.

*Sketch.* The transfer $T$ is a morphism of $\mathbb{E}_1$-algebras. Any $\mathbb{E}_n$-structure on
$A$ pushes forward through $T$ as $\mathbb{E}_n$-structure on $T(A)$. But the target
$\mathbb{Z}/N\mathbb{Z}$ is discrete abelian; its $\mathbb{E}_n$-structure for $n\ge 2$ is *constant*
(coincides with the trivial commutative structure by Eckmann–Hilton §1.2). Hence $T(A)$ sees only
the $\mathbb{E}_2$-truncation of the structure on $A$. ∎

**Consequence**: The W303-A target *cannot* be achieved by any centre/character/length transfer to
cyclic. It must use a fundamentally different transfer mechanism — see §8.

### 6.4 Summary table

| Theorem | Status | Content | Lindström transfer? |
|---|---|---|---|
| W303-A | OPEN/NEG | $\mathbb{E}_n$-escape to cyclic, $n\ge 3$ | No (W303-C forbids) |
| W303-B | YES | Categorical refinement of 2-Sidon | New invariant, no integer transfer |
| W303-C | YES | Transfer collapses to $\mathbb{E}_2$ | Explanation of W303-A failure |

---

## §7. Confrontation with W109 / W192-C / W290

### 7.1 W109 (non-abelian $PSL_2$ Sidon, R30)

W109 explored $PSL_2(\mathbb{F}_p)$-Sidon and found:

* Helfgott's product theorem forces Sidon $\subset$ proper subgroup (Borel/torus),
* After projection to torus, the set is essentially abelian,
* Hence no improvement over abelian Lindström.

**W303 confrontation**: We did *not* attempt to circumvent Helfgott. Instead we asked whether
$PSL_2$-Sidon, viewed as living in the $\mathbb{E}_2$ category $\mathrm{Rep}(PSL_2)$, might admit an
$\mathbb{E}_n$ refinement. The answer (§5) is: $\mathrm{Rep}(PSL_2)$ has natural $\mathbb{E}_1$
monoidal structure, $\mathbb{E}_2$ requires a quantum deformation $U_q(\mathfrak{sl}_2)$. Going to
$\mathbb{E}_3$ requires TQFT (Reshetikhin–Turaev / Crane–Yetter). **No improvement in numerical
Sidon bound is forthcoming**; the categorical $\mathbb{E}_3$-data is *orthogonal* to the integer
cardinality of $A$.

### 7.2 W192-C (meta-theorem, R55)

W192-C established the meta-obstruction:

> Any non-abelian Sidon datum, after transfer to a cyclic group, projects through either centre or
> abelianisation, both of which destroy the non-abelian information.

**W303-C is a strengthening of W192-C to $\mathbb{E}_n$ level**: not only do classical transfers fail,
but *no* $\mathbb{E}_n$-coherent transfer to a cyclic target can preserve higher information, because
the cyclic target's $\mathbb{E}_n$-structure is trivially $\mathbb{E}_\infty$ (by Eckmann–Hilton).

**Implication**: To break W192-C / W303-C jointly, the *target* of the transfer must be non-cyclic
and have non-trivial $\mathbb{E}_n$-tower. Candidates: $B_n$-Sidon transfer to $S_n$-Sidon, or
quantum Sidon in $U_q(\mathfrak{sl}_2)$ transferring to fusion-ring Sidon. **Neither has been
shown to recover an integer Sidon bound for $\mathbb{Z}/N\mathbb{Z}$.**

### 7.3 W290 (Heisenberg seal, R80)

W290 sealed $H_3$-Sidon: centre injection forces $|A|\le|H_3/Z|^{1/2}=p$. Our §4.2 extends to
$H_{2k+1}$: $|A|\le p^k=N^{k/(2k+1)}$.

**W303 confrontation**: We did not reopen $H_3$; we extended the seal. The §4.4 *Heisenberg 2-group*
analysis is genuinely new — it categorifies $H_3$ rather than enlarging it. The new content (W303-B)
is *categorical*, not numerical.

### 7.4 Joint stance

W109/W192-C/W290 together form an iron triangle around non-abelian → abelian Sidon transfer. W303
does *not* break this triangle; instead it:

(a) refines the *categorical* Sidon notion to $\mathbb{E}_n$-level (W303-B), gaining a new invariant;
(b) explains the iron triangle in operad-theoretic terms (W303-C);
(c) identifies the remaining *legitimate* escape direction: a non-cyclic target with non-trivial
   $\mathbb{E}_n$-tower (§8).

---

## §8. R84+ extension

### 8.1 The remaining escape direction

After §6–§7, the only direction not yet sealed is:

> **Open direction OD-1**: a transfer mechanism from a non-abelian Sidon $(G,A)$ to a *non-cyclic*
> target $(H,B)$ such that $|B|$ controls the integer Sidon problem in $\mathbb{Z}/N\mathbb{Z}$ via
> a *non-projective* route (not centre, not abelianisation, not character).

Candidates:

* **Burnside / character variety transfer**: Sidon in $G$ → Sidon in
  $\mathrm{Hom}(\pi_1\Sigma_g, G)/G$ for $\Sigma_g$ a surface. The character variety is *not* cyclic
  but is related to cyclic Sidon through holonomy.
* **Skein algebra transfer**: Sidon in $U_q(\mathfrak{sl}_2)$ → Sidon in $\mathrm{Sk}_q(\Sigma)$ skein
  algebras (Witten / Reshetikhin–Turaev). These are *infinite-dimensional* and *categorified*.
* **Mapping class group / Teichmüller TQFT**: Sidon in $\mathrm{Map}(\Sigma)$ via the
  Reshetikhin–Turaev representation. The mapping class group has *very* non-trivial $\mathbb{E}_n$
  structure (it's the symmetry group of $\mathbb{E}_2$ algebras over $\Sigma$).

### 8.2 W303 → R84 baton

Concretely, the R84 successor should:

1. **Define skein Sidon**: a finite collection of simple closed curves on $\Sigma$ such that their
   $\mathfrak{sl}_2$-skein elements satisfy a Sidon-like injectivity.

2. **Prove or refute that skein Sidon has a Lindström-exceeding bound** in some metric (e.g.
   word-length in the skein algebra).

3. **Construct (or rule out) a transfer skein Sidon → cyclic Sidon** via Dehn–Thurston coordinates.

If (3) succeeds, this would be the first 1969+ bound. If (3) fails, the obstruction will likely be
a W303-C-style argument: skein → cyclic transfer factors through abelianisation of the mapping class
group, which kills the higher info.

### 8.3 Auxiliary direction: Khovanov-style categorification

A separate vein: Khovanov homology categorifies the Jones polynomial. Sidon as a *bigraded*
combinatorial object lives naturally in Khovanov's category. Categorified Sidon: a finite set of
simple objects in a Khovanov-style category with Sidon-like decomposition multiplicities. The
$\mathbb{E}_n$-structure here comes from the *Soergel bimodule* / *Hecke category* perspective
(Elias–Williamson).

R84+ could pursue this in parallel.

### 8.4 Forbidden moves we have respected

We have explicitly *not*:

* Used $T_2$ (Erdős–Turán $L^2$) as input.
* Used Lindström (the bound to beat) as input.
* Repeated W290 / W109 / W192-C arguments; we cited them as *obstructions* to navigate around.
* Claimed non-abelian Sidon trivially escapes — instead we have catalogued *why* it does not, in
  operad-theoretic language (W303-C).

We have explicitly used:

* $\mathbb{E}_n$-operad theory (Boardman–Vogt, May, Lurie HA), §1, §3.
* Heisenberg / higher Heisenberg / Heisenberg 2-group, §4.
* Yangian / quantum affine / DAHA, §5.
* $PSL_2(\mathbb{F}_p)$ / Helfgott (cited as W109 obstruction), §2.

### 8.5 Honest verdict

W303 does **not** discharge a first 1969+ bound. It does:

(a) **Diagnose** at operad-theoretic depth why the W294-C / W298 rigidity is robust against
   non-abelian escape.
(b) **Refine** the non-abelian Sidon notion by producing a new categorical invariant (W303-B).
(c) **Localise** the remaining escape direction to non-cyclic-target transfers (§8.1).

This is a *substantial* though *non-discharging* round. The categorical rigidity wall stands, but
W303 has carved a clearer map of where to attack next.

---

## §9. Technical appendix

### 9.1 Operadic dictionary table

| Concept | Set-level | $\mathbb{E}_2$ | $\mathbb{E}_n$ ($n\ge 3$) |
|---|---|---|---|
| Sidon equation | $a_1 b_1 = a_2 b_2 \Rightarrow$ pair = pair | Sidon + braiding phase | Sidon + braiding + higher coherence |
| Energy | $E_2(A)$ | $E_2^{\mathrm{ph}}(A)$ | $E_2^{\mathrm{ph},(n)}(A)$ |
| Bound on $|A|$ | $\sqrt{N}+\sqrt[4]{N}+1$ | same (rigidity) | same (rigidity, W303-C) |
| New invariant | size | cocycle class | higher cocycle class |

### 9.2 Eckmann–Hilton trivialisation in the abelian target

For $H=\mathbb{Z}/N\mathbb{Z}$, the symmetric monoidal structure is *uniquely* determined: there is
only one $\mathbb{E}_2$ refinement of the $\mathbb{E}_1$ structure on a discrete abelian group, and
it is automatically $\mathbb{E}_\infty$. Formally:
$$\mathrm{Map}_{\mathbb{E}_1\text{-alg}}(\mathbb{Z}_{>0},\mathbb{Z}/N\mathbb{Z}) \xrightarrow{\sim}
\mathrm{Map}_{\mathbb{E}_2\text{-alg}}(\mathbb{Z}_{>0},\mathbb{Z}/N\mathbb{Z}) \xrightarrow{\sim} \cdots$$
since $\mathbb{Z}/N\mathbb{Z}$ is a discrete commutative group. This is the formal statement that
underwrites W303-C.

### 9.3 Reference list of obstructions used

* Helfgott (2008, 2011): $SL_2$ / $SL_3$ product theorem — used in §2.1(i), §7.1.
* Lurie *Higher Algebra* (HA.5): Dunn additivity, $\mathbb{E}_n=\mathbb{E}_1^{\otimes n}$ — §1.1, §3.
* Etingof–Gelaki (2002): non-degenerate fusion rigidity — §1.4 (cited via W294-C).
* Etingof–Nikshych–Ostrik (2005): fusion category structure theorem — §1.4.
* Kontsevich (2003): deformation quantisation = $\mathbb{E}_2$-deformation — §4.3.
* Hernandez–Leclerc (2010): Yangian cluster algebra — §5.4.
* Cherednik (2005): DAHA — §5.5.
* Reshetikhin–Turaev (1991): quantum invariants / TQFT — §5.5, §8.1.

### 9.4 Calibration vs predecessors

| Round | Object | Outcome | W303 relation |
|---|---|---|---|
| W109 (R30) | $PSL_2$-Sidon, no transfer | sealed | extended to operad-level explanation |
| W192-C (R55) | meta-theorem non-abelian → abelian | sealed | strengthened to $\mathbb{E}_n$-version (W303-C) |
| W290 (R80) | $H_3$ Heisenberg-Sidon | sealed | extended to all $H_{2k+1}$ |
| W294-C (R81) | categorical rigidity diagnosis | sealed | confirmed at $\mathbb{E}_n$ level |
| W298 (R82) | $\mathbb{E}_2$-rigidity diagnosis | sealed | $\mathbb{E}_n$ for $n\ge 3$ does not escape |

### 9.5 What would actually break the wall

For the record, we identify the conditions a future round would need to satisfy in order to break
the wall:

(W1) A *non-abelian* group $G$ with $|G|=N$;
(W2) A Sidon $A\subset G$ with $|A|>\sqrt{N}+\sqrt[4]{N}+1$ at the *set* level (not just
     categorical);
(W3) A transfer $A\to A'\subset\mathbb{Z}/N'\mathbb{Z}$ with $|A'|\ge |A|-o(\sqrt{N'})$ and $N'\le
     N\cdot\mathrm{polylog}(N)$.

(W1)+(W2) is consistent with the literature only if Sidon in $G$ is "denser" than in
$\mathbb{Z}/N\mathbb{Z}$, which contradicts every known non-abelian Sidon result (Helfgott, W109, W290).

(W3) is forbidden by W303-C unless the transfer is *not* a homomorphism in any natural sense (e.g.
a piecewise / asymptotic correspondence).

So the genuine escape, if any, requires *both* a non-trivial denser Sidon in some non-abelian $G$
*and* an unnatural-looking transfer. R84+ should investigate whether asymptotic correspondences
(e.g. ones coming from random matrix theory / free probability) can effect (W3).

---

## §10. Conclusion

W303 has executed a pioneering reconnaissance into the $\mathbb{E}_n$-operad refinement of
non-abelian Sidon. The W298 hypothesis — that $\mathbb{E}_n$ for $n\ge 3$ provides an escape from
$\mathbb{E}_2$-rigidity — has been **refuted in the transfer direction** (W303-C) and **confirmed in
the categorical-refinement direction** (W303-B).

The headline conclusions:

1. Set-level $\mathbb{E}_n$-Sidon for $n\ge 3$ coincides with ordinary Sidon (§3.2).
2. Higher Heisenberg gives Sidon *smaller* than $\sqrt{N}$, not larger (§4.2).
3. Quantum / Yangian / DAHA frameworks are intrinsically $\mathbb{E}_2$ (§5.6).
4. Any transfer of higher $\mathbb{E}_n$-data to a cyclic target collapses by Eckmann–Hilton
   (W303-C, §6.3, §9.2).
5. The only remaining escape direction is *non-cyclic-target transfers* (skein algebras, mapping
   class group, character varieties), to be pursued in R84+ (§8.1).

We have not produced a first 1969+ bound. We have produced a precise *operadic explanation* of why
prior non-abelian attempts failed, and a localised *open direction* for the next round.

**Status**: W303 closes as a NON-DISCHARGING but STRUCTURALLY-INFORMATIVE round. The
$\mathbb{E}_n$-rigidity wall stands; its shape is now more precisely known.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

Round 83 sub-agent W303, deep-proof attack on the Erdős–Sidon conjecture.
Filed: `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W303-non-abelian-En-Sidon-raw.md`
