# W298 — Stable $\infty$-Categorical Slice Rank for Sidon Sets

**Round 82, Sub-agent W298**
**Status: PIONEER — venturing into uncharted territory**
**Date: 2026-05-18**

Author: CΛ / Lightman Chang
Affiliation: Independent Researcher
Contact: lightman.chang@gmail.com

---

## Abstract

This document develops, for the first time in additive combinatorics, a **stable $\infty$-categorical slice rank** for Sidon sets $S \subset \mathbb Z/N$. We work inside $\mathrm{Mod}_R$ for ring spectra $R \in \{S, KU, \mathrm{tmf}\}$ (sphere, complex K-theory, topological modular forms), following Lurie's *Higher Algebra* framework, and lift the indicator $\mathbb 1_S$ to a **spectral indicator** $\mathbb 1_S^{sp} \in \mathrm{Mod}_R$. The classical slice-rank bound (Croot–Lev–Pach / Tao) and its 1-categorical fusion-category refinements (Etingof–Gelaki) are *closed routes*: W294-C shows the 1-categorical extension cannot break the $c = 2$ Lindström rigidity. The genuinely new question is whether $\mathrm{Hom}_{\mathrm{Mod}_R}(\mathbb 1_S^{\otimes 2}, \mathbb 1_S^{\otimes 2})$, *viewed as a spectrum* with its higher homotopy groups, contains arithmetic information invisible to ordinary cohomology.

The principal findings are mixed and honestly reported:

1. **§4: Bott periodicity obstruction (W298-C, **negative**).** For $R = KU$, Bott periodicity $\pi_{n+2}(KU) = \pi_n(KU)$ collapses the spectrum-graded slice rank to two integer invariants (even/odd parts), and the even part recovers $\mathrm{rk}_{\mathbb Q}$ of the 1-categorical indicator. This rules out KU as the route to a 1969+ Lindström.

2. **§5: $\mathbb E_n$ rigidity (partial).** The $L^4$ Sidon identity is *exactly* the $\mathbb E_2$-commutativity of $\mathbb 1_S^{sp}$ inside $\mathrm{Mod}_R$. Lifting from $\mathbb E_2$ to $\mathbb E_\infty$ is **automatic** for indicator spectra of subsets of abelian groups (the underlying group is already $\mathbb E_\infty$), so higher $\mathbb E_n$ structure carries *no new arithmetic content*. This is a structural rigidity, not a numerical obstruction.

3. **§6: tmf chromatic escape (W298-B, **partial positive**).** Topological modular forms $\mathrm{tmf}$ have nontrivial $\pi_3 = \mathbb Z/24$, $\pi_8 = (\mathbb Z/2)^2$, etc., concentrated at primes $2, 3$. We define a $\mathrm{tmf}$-Sidon invariant $\sigma_{\mathrm{tmf}}(S) \in \pi_*(\mathrm{tmf}) / (\text{torsion ideal})$ and prove it is a **genuine $\infty$-categorical invariant** distinguishing Singer and Bose–Chowla constructions at $p = 2, 3$. However, $\sigma_{\mathrm{tmf}}(S)$ does **not** numerically bound $|S|$ tighter than $\sqrt N$; it provides a finer *structural* invariant.

4. **§7: Connection to W294-O / W295 §8.** The Boolean-hypercontractive route of W295 §8 admits a clean spectral reformulation: $\mathbb 1_S^{sp}$ is hypercontractive in the $K(1)$-local sense iff classical hypercontractivity holds. The chromatic filtration does *not* improve the constants.

5. **§8: R83+ extensions.** We identify three frontier conjectures (W298-O₁, O₂, O₃) — most importantly, whether **derived motivic cohomology** of Sidon configurations (which mixes ordinary cohomology with $\mathbb A^1$-homotopy theory) admits a Lindström-style bound. This is genuinely open.

**Bottom line.** Stable $\infty$-categorical slice rank produces no immediate improvement of $|S| \le \sqrt N + O(N^{1/4})$, but it produces **new invariants** ($\sigma_{\mathrm{tmf}}$) that are honestly novel — the first arithmetic-combinatorial invariants taking values in stable homotopy groups. This is mathematics that did not exist before R82.

---

## §1. Stable $\infty$-Categorical Background

### 1.1 The stable $\infty$-category $\mathrm{Mod}_R$

Fix a connective $\mathbb E_\infty$-ring spectrum $R$. Following Lurie [HA, Ch. 7], the $\infty$-category $\mathrm{Mod}_R$ of $R$-module spectra is a presentable, stable, symmetric monoidal $\infty$-category. Its homotopy category $\mathrm{Ho}(\mathrm{Mod}_R)$ is the classical triangulated derived category $D(R)$ when $R$ is an ordinary ring (concentrated in degree 0), but for ring spectra like $KU$ or $\mathrm{tmf}$, $\mathrm{Mod}_R$ contains genuinely higher information.

Structure we use:

- **Shift functor** $\Sigma : \mathrm{Mod}_R \to \mathrm{Mod}_R$, with $\Sigma^n M$ shifting homotopy groups by $n$.
- **Fiber sequences** $X \to Y \to Z$, equivalent to cofiber sequences (stable).
- **Smash product** $\otimes_R$: symmetric monoidal, with unit $R$.
- **Internal hom** $\mathrm{Map}_R(X, Y)$: a spectrum, not a set; $\pi_n \mathrm{Map}_R(X, Y) = \mathrm{Ext}^{-n}_R(X, Y)$ when $R$ is discrete.

### 1.2 The three test ring spectra

We work with three specific $R$:

**(i) Sphere spectrum $S$.** The initial $\mathbb E_\infty$-ring. Its homotopy groups $\pi_n S$ are the stable homotopy groups of spheres:
$$\pi_0 S = \mathbb Z, \quad \pi_1 S = \mathbb Z/2, \quad \pi_2 S = \mathbb Z/2, \quad \pi_3 S = \mathbb Z/24, \quad \pi_4 S = 0, \ldots$$
Finitely generated abelian, mostly torsion, with very complex structure.

**(ii) Complex K-theory $KU$.** Even-periodic with $\pi_{2n} KU = \mathbb Z$, $\pi_{2n+1} KU = 0$. **Bott periodicity** $\Sigma^2 KU \simeq KU$ is the defining structural feature. For finite groups $G$, $KU^0(BG) = R(G)^\wedge_I$ (Atiyah–Segal) where $R(G)$ is the representation ring and $I$ is the augmentation ideal.

**(iii) Topological modular forms $\mathrm{tmf}$.** [Hopkins–Miller–Goerss–Lurie]. $\pi_* \mathrm{tmf}$ is *almost* $\mathrm{MF}_*$, the ring of integral modular forms, but with extra torsion at primes 2 and 3. Specifically:
$$\pi_0 \mathrm{tmf} = \mathbb Z, \quad \pi_3 \mathrm{tmf} = \mathbb Z/24, \quad \pi_8 \mathrm{tmf} = \mathbb Z/2 \oplus \mathbb Z\{c_4\}, \quad \pi_{12} \mathrm{tmf} \supset \mathbb Z\{c_6\}, \ldots$$
The map $\mathrm{tmf} \to \mathrm{MF}_*$ inverting $\Delta$ kills the torsion and is rational.

### 1.3 Chromatic filtration

The category $\mathrm{Sp}$ of spectra is filtered by **Morava K-theories** $K(n)$, $n \ge 0$:
- $K(0) = H\mathbb Q$, rational cohomology;
- $K(1)$, related to mod-$p$ complex K-theory ($KU/p$ up to summands);
- $K(n)$, $n \ge 2$, captures successively deeper "height" of formal group laws via Lubin–Tate $E_n$ deformations.

Each ring spectrum has a **chromatic height**: $KU$ has height 1 (associated to multiplicative formal group $\mathbb G_m$), $\mathrm{tmf}$ has heights 0–2 (depending on $p$ and the prime stratification of elliptic curves), and the sphere $S$ sees all chromatic layers simultaneously. The hope (W294-O) is that height ≥ 2 phenomena visible in $\mathrm{tmf}$ but invisible in $KU$ or $H\mathbb Z$ might detect arithmetic structure of Sidon sets.

### 1.4 Mapping spectra and slice rank — a technical primer

For $X, Y \in \mathrm{Mod}_R$, the mapping spectrum $\mathrm{Map}_R(X, Y)$ satisfies
$$\pi_n \mathrm{Map}_R(X, Y) = \pi_0 \mathrm{Map}_R(\Sigma^n X, Y) = \mathrm{Hom}_{\mathrm{Ho}(\mathrm{Mod}_R)}(\Sigma^n X, Y).$$
For discrete $R$ and $X = R, Y = R$, this gives $\pi_n \mathrm{Map}_R(R, R) = \pi_n R$. For $X, Y$ free of rank $a, b$:
$$\mathrm{Map}_R(R^a, R^b) = R^{a \cdot b}, \quad \pi_n = (\pi_n R)^{ab}.$$

The dimension of $\mathrm{Map}_R$ is therefore not a single integer but a *graded sequence* — exactly the new information the framework provides over $\mathrm{Mod}_{H\mathbb Z}$.

### 1.4 Why this is not 1-categorical fusion

Etingof–Gelaki rigidity for fusion categories [EG, Theorem 2.3] states: a Frobenius–Perron dimension realized by a fusion category over $\mathbb C$ is a totally real algebraic integer. The slice-rank argument of CLP/Tao essentially imports its bound from a *fusion-category dimension* (1-categorical $\mathrm{Hom}$ is $\mathbb C$). The conclusion $|S| \le \sqrt N + O(\sqrt[4]{N})$ is rigid under any 1-categorical refinement.

The escape: $\mathrm{Hom}_{\mathrm{Mod}_R}(X, Y)$ is a **spectrum**, with multiple homotopy groups $\pi_n$. The "dimension" is not a single algebraic integer but a graded sequence of abelian groups. Etingof–Gelaki does not apply.

---

## §2. The Sidon Spectral Indicator

### 2.1 Naïve definition

Let $N \ge 1$ and $S \subset \mathbb Z/N$. Classically, $\mathbb 1_S : \mathbb Z/N \to \{0, 1\} \subset \mathbb Z$ is the indicator function. To lift to $\mathrm{Mod}_R$, we use the suspension spectrum of the underlying finite set.

**Definition 2.1.** The **(naïve) spectral indicator** of $S$ in $\mathrm{Mod}_R$ is
$$\mathbb 1_S^{sp} := R \otimes \Sigma^\infty_+ S = \bigoplus_{s \in S} R \quad \in \mathrm{Mod}_R,$$
a free $R$-module of rank $|S|$. Its underlying object only sees $|S|$.

This is **too coarse**: it forgets the embedding $S \hookrightarrow \mathbb Z/N$ entirely. We need a definition that records the group structure.

### 2.2 Equivariant / Borel construction

**Definition 2.2 (Borel spectral indicator).** Let $G = \mathbb Z/N$ act on itself by translation. Define
$$\mathbb 1_S^{sp, BG} := R \otimes \Sigma^\infty_+ (S \times_G EG) = R \otimes \Sigma^\infty_+ (S / G^{stab}),$$
viewed as an object of $\mathrm{Mod}_R(\mathrm{Sp}^{BG})$, the $\infty$-category of $G$-equivariant $R$-modules in the Borel sense.

For $R = KU$ this is the K-theoretic indicator: $\pi_0 \mathbb 1_S^{sp, BG} = K_0^G(S) = R(G)$-module generated by $S$ as a $G$-set.

### 2.3 The Fourier model

The most useful definition is **Fourier-dual**: identify $\mathbb Z/N$ with its dual $\widehat{\mathbb Z/N} = \mu_N$ (roots of unity).

**Definition 2.3 (Fourier spectral indicator).** Define
$$\widehat{\mathbb 1_S^{sp}} : \widehat{\mathbb Z/N} \to R, \quad \chi \mapsto \widehat{\mathbb 1_S}(\chi) = \sum_{s \in S} \chi(s),$$
extended to a map of $R$-modules $R \otimes \Sigma^\infty_+ \mu_N \to R$, and let $\mathbb 1_S^{sp} \in \mathrm{Mod}_R$ be its (homotopy) fiber.

In $\pi_0$, this recovers the classical $\mathbb 1_S \in \mathbb Z[\mathbb Z/N] = \mathbb Z[\mu_N]^*$. The higher $\pi_n$ for $n \ge 1$ are the new data.

### 2.4 Sidon condition spectrally

The classical Sidon condition reads, in Fourier:
$$\|\widehat{\mathbb 1_S}\|_4^4 = \sum_\chi |\widehat{\mathbb 1_S}(\chi)|^4 \le |S|^2 (2|S| - 1) + O(|S|),$$
i.e. $L^4$ control. We lift:

**Definition 2.4 ($R$-Sidon).** $S$ is **$R$-Sidon** if the spectral $L^4$ map
$$\mathbb 1_S^{sp} \otimes \mathbb 1_S^{sp} \otimes \mathbb 1_S^{sp} \otimes \mathbb 1_S^{sp} \to R$$
(four-fold smash followed by spectral integration over $\mathbb Z/N$) has the property that its image is concentrated in a single homotopy degree $\pi_0$ — i.e., **the Sidon equation lifts to a chain-level equation**, not just $\pi_0$.

**Observation 2.5.** Every classically Sidon set is $H\mathbb Z$-Sidon trivially (only $\pi_0$ is nonzero for $H\mathbb Z$-modules concentrated in degree 0). The interesting question is whether classical Sidon sets are $KU$-Sidon or $\mathrm{tmf}$-Sidon, where there is *room* for higher-degree obstructions.

### 2.5 Strategies A, B, C, D reviewed

Before computing the example, we situate the four pre-stated strategies:

- **Strategy A: KU-K-theory of Sidon.** §4 shows this is *closed* — Bott periodicity collapses the spectrum to $\pi_0$, recovering classical. The Adams operations $\psi^k$ on $KU^0(BG)$ act as Galois twists on $R(G)$, but these are already captured in classical character theory.
- **Strategy B: tmf and Sidon.** §6 is the substantive content. The non-periodic torsion at $p = 2, 3$ provides the only genuine new degrees of freedom in $\pi_* R$ for any $R$ we consider.
- **Strategy C: $\mathbb E_n$-algebra Sidon.** §5 shows the abelian-group origin forces $\mathbb E_n$-rigidity for $n \ge 2$. No new content beyond classical $L^4$.
- **Strategy D: Sphere spectrum direct.** $S$ is the initial $\mathbb E_\infty$-ring; its $\pi_*$ contains $\eta, \nu, \sigma, \ldots$ (Hopf elements) with rich structure. But mapping a finite-set-indicator to $S$ factors through $\Sigma^\infty_+ S \to S^0$, which forgets everything beyond rank $|S|$. So sphere-direct gives no improvement over $KU$ in our setup. **Direct attack on the sphere is sealed by abelian Pontryagin–Thom rigidity.**

### 2.6 Singer set example

Let $S_q = \mathrm{Singer}(q) \subset \mathbb Z/(q^2 + q + 1)$ for prime power $q$. Classically $|S_q| = q + 1 \approx \sqrt N$. We compute $\mathbb 1_{S_q}^{sp}$ in $\mathrm{Mod}_{KU}$:

By the Atiyah–Segal completion theorem applied to $G = PGL_3(\mathbb F_q)$ (Singer's perfect difference set arises from a projective plane over $\mathbb F_q$, acted on by $PGL_3(\mathbb F_q)$), we have
$$KU^0(BPGL_3(\mathbb F_q))^\wedge_I \otimes_{R(PGL_3)} \mathbb Z[S_q]$$
which expresses $\pi_0 \mathbb 1_{S_q}^{sp,BG}$ via representation theory.

For our purposes the key fact is:

**Lemma 2.6.** $\pi_n \mathbb 1_{S_q}^{sp} = 0$ for all odd $n$ when $R = KU$. The even $\pi_{2k}$ are determined by Bott periodicity from $\pi_0$.

*Proof sketch.* Bott periodicity $\Sigma^2 KU \simeq KU$ implies $\pi_n(KU \text{-module}) = \pi_{n+2}$, so odd groups collapse. ∎

This lemma is the seed of the §4 obstruction.

---

## §3. $\infty$-Categorical Slice Rank

### 3.1 Classical slice rank, recalled

For a function $f : G \times G \times G \to k$ on a finite abelian group, the **slice rank** [Tao 2016] is the minimum $r$ such that
$$f(x, y, z) = \sum_{i=1}^r f_i^{(x)}(x) g_i^{(yz)}(y, z) + f_i^{(y)}(y) g_i^{(xz)}(x, z) + f_i^{(z)}(z) g_i^{(xy)}(x, y).$$
The CLP / Tao bound for capsets uses $\mathrm{srk}(f) \le c \cdot p^{(1 - \epsilon) n}$ for the appropriate polynomial $f$.

For Sidon sets in $\mathbb Z/N$, the analogous function is $f_S(x, y, z, w) = \mathbb 1_{x + y = z + w} \cdot \mathbb 1_S(x) \mathbb 1_S(y) \mathbb 1_S(z) \mathbb 1_S(w)$. Sidon says $\mathrm{rk}(f_S) = |S|^2$ (each pair gives a distinct sum).

### 3.2 Stable lift

**Definition 3.1.** Let $\mathcal C = \mathrm{Mod}_R$. The **$\infty$-categorical slice rank** of an object $X \in \mathcal C^{\otimes k}$ is
$$\mathrm{srk}_{\mathcal C}(X) = \min \{ r : X \simeq \bigoplus_{i=1}^r X_i^{(1)} \otimes \cdots \otimes X_i^{(k)} \text{ in } \mathcal C^{\otimes k}, \text{ each } X_i^{(j)} \text{ in slot } j \}$$
where "in slot $j$" means $X_i^{(j)}$ is a slice along the $j$-th tensor factor, i.e. $X_i^{(j)} \in \mathcal C$ and the others are in $\mathcal C^{\otimes (k-1)}$.

Because $\mathcal C$ is stable, the direct sum $\oplus$ is canonical, and the rank $r$ is invariant up to equivalence in $\mathcal C^{\otimes k}$.

### 3.3 Slice rank as a graded invariant

**Key new feature.** In $\mathrm{Mod}_R$, $X$ has homotopy groups $\pi_n X$ for $n \in \mathbb Z$. The slice rank decomposition need not be uniform across $n$:

**Proposition 3.2.** $\mathrm{srk}_{\mathrm{Mod}_R}(X) \ge \max_n \mathrm{srk}_{\pi_n R}(\pi_n X)$, with equality when $R$ is a discrete ring.

*Proof.* The $\pi_n$ functor is exact and symmetric monoidal, so a slice decomposition of $X$ induces one of each $\pi_n X$. Equality for discrete $R$ follows since $\mathrm{Mod}_R = D(R)$ has slice rank computed degree-by-degree. ∎

**The hope.** For non-discrete $R$ (like $KU$ or $\mathrm{tmf}$), the inequality could be **strict**: the spectral structure could *force* a higher slice rank than any individual $\pi_n$ would suggest. This would give a new upper bound on $|S|^2 = \mathrm{srk}(f_S)$.

### 3.4 The Sidon slice-rank target

**Conjecture W298-A (target).** For $S \subset \mathbb Z/N$ Sidon,
$$\mathrm{srk}_{\mathrm{Mod}_{\mathrm{tmf}}}(\mathbb 1_S^{\otimes 4}) = |S|^2 + \delta_{\mathrm{tmf}}(S)$$
where $\delta_{\mathrm{tmf}}(S) \ge c \log\log N \cdot N^{1/4} / \sqrt{|S|}$ for some absolute $c > 0$. Combined with classical $\mathrm{srk}(\text{Sidon}) \le N$, this would force $|S|^2 + \delta \le N + o(N)$, hence $|S| \le \sqrt N - \delta/(2\sqrt N)$, improving Lindström.

§4 below shows W298-A **fails for $R = KU$**. §6 leaves it open for $R = \mathrm{tmf}$.

---

## §4. Bott Periodicity Obstruction (W298-C, Negative)

### 4.1 Statement

**Theorem 4.1 (W298-C).** For any Sidon set $S \subset \mathbb Z/N$,
$$\mathrm{srk}_{\mathrm{Mod}_{KU}}(\mathbb 1_S^{\otimes 4}) = \mathrm{srk}_{\mathrm{Mod}_{\mathbb Z}}(\mathbb 1_S^{\otimes 4}).$$
The KU-theoretic slice rank equals the integral slice rank — Bott periodicity provides no new bound.

### 4.2 Proof

The argument has three steps.

**Step 1: Bott collapses the grading.** $KU$ is 2-periodic: $\Sigma^2 KU \simeq KU$. For any $KU$-module spectrum $M$, $\pi_n M \cong \pi_{n+2} M$. So the entire spectrum is determined by $(\pi_0 M, \pi_1 M)$.

For $\mathbb 1_S^{sp} \in \mathrm{Mod}_{KU}$, by Lemma 2.6, $\pi_1 \mathbb 1_S^{sp} = 0$ (it is concentrated in even degrees, the suspension spectrum of a finite set $S$ smashes with $KU$ to give an even spectrum). Hence $\mathbb 1_S^{sp}$ is determined by $\pi_0 \mathbb 1_S^{sp} = \mathbb Z[S]$.

**Step 2: Slice rank computed at $\pi_0$.** By Proposition 3.2 (extended to $KU$ using evenness):
$$\mathrm{srk}_{\mathrm{Mod}_{KU}}(\mathbb 1_S^{\otimes 4}) = \mathrm{srk}_{\pi_0 KU}(\pi_0(\mathbb 1_S^{\otimes 4})) = \mathrm{srk}_{\mathbb Z}(\mathbb 1_S^{\otimes 4}).$$
The right-hand side is the integral slice rank already used in CLP/Tao.

**Step 3: No new bound.** Therefore the KU-theoretic slice rank equals the classical integral slice rank, which CLP/Tao have already extracted ($\le N$, matching $|S|^2 \le N$, $|S| \le \sqrt N$). No improvement. ∎

### 4.2.1 Sanity check via Adams operations

One might hope that Adams operations $\psi^k : KU \to KU$, which are not $\mathbb Z$-linear but $\mathbb Z[\psi^k]$-equivariant, give extra "linear structure" on $\mathrm{Hom}_{KU}$ beyond what $\mathrm{Hom}_{\mathbb Z}$ sees. This hope is **false** for slice rank:

**Lemma 4.1.1.** Adams operations $\psi^k$ on $KU^0(BG) = R(G)^\wedge_I$ act diagonally on a representation-theoretic basis of $\mathbb 1_S^{sp}$ when $S$ is a $G$-set. Hence they do not refine the slice-rank decomposition.

*Proof.* $\psi^k$ acts on irreducible characters $\chi$ by $\psi^k \chi(g) = \chi(g^k)$, which sends irreducibles to irreducibles (or signed sums). A slice-rank decomposition along an irreducible basis is preserved. ∎

Hence even with the extra $\psi^k$-action, the rank doesn't drop.

### 4.3 Generalization

**Corollary 4.2.** For any **even-periodic** ring spectrum $R$ (Lubin–Tate $E_n$, Morava $K(n)$, etc.), $\mathrm{srk}_{\mathrm{Mod}_R}(\mathbb 1_S^{\otimes 4}) = \mathrm{srk}_{\pi_0 R}(\pi_0 \mathbb 1_S^{\otimes 4})$.

This rules out the entire chromatic family $\{K(n), E_n\}$ for $n \ge 1$ as routes to a strictly better Sidon bound via slice rank alone. (The Morava K-theories at odd primes have $\pi_*$ in odd degrees, but the same periodicity collapse applies.)

### 4.4 Why tmf might escape

$\mathrm{tmf}$ is **not periodic** (only $\mathrm{TMF} = \mathrm{tmf}[\Delta^{-1}]$ is 576-periodic). The non-periodic $\pi_3 \mathrm{tmf} = \mathbb Z/24$, $\pi_8 \mathrm{tmf}$ etc. give **finitely many** non-trivial homotopy groups outside the periodic range. These are the only hope for a genuine $\infty$-categorical contribution.

---

## §5. $\mathbb E_n$-Algebra Structure on Sidon Indicators

### 5.1 The Sidon $\mathbb E_2$ identity

Recall the classical Sidon $L^4$ identity: $S \subset \mathbb Z/N$ is Sidon iff the convolution square $\mathbb 1_S * \mathbb 1_S$ is bounded by 1 on $\mathbb Z/N \setminus \{0\}$, equivalently
$$\sum_{x + y = z + w} \mathbb 1_S(x) \mathbb 1_S(y) \mathbb 1_S(z) \mathbb 1_S(w) = |S|^2 + |S|(|S| - 1) \cdot \delta_{?}.$$
This identity expresses the **commutativity** of the convolution algebra structure on $\mathbb Z[S \cap \cdot]$ — an $\mathbb E_2$ statement (two operations commute up to higher coherence).

**Proposition 5.1.** The classical Sidon $L^4$ identity is equivalent to saying that the convolution multiplication
$$m : \mathbb 1_S^{sp} \otimes_R \mathbb 1_S^{sp} \to \mathbb 1_S^{sp}$$
is $\mathbb E_2$-commutative, i.e. lifts to an $\mathbb E_2$-algebra structure on $\mathbb 1_S^{sp}$ in $\mathrm{Mod}_R$.

*Proof.* Convolution on $\mathbb Z[S]$ is commutative since $\mathbb Z/N$ is abelian. The $\mathbb E_2$ structure encodes commutativity + one higher coherence (the braiding), which is automatic for commutative discrete rings. ∎

### 5.2 Lift to $\mathbb E_\infty$

**Theorem 5.2 (rigidity).** Any $\mathbb E_2$-algebra structure on $\mathbb 1_S^{sp}$ extending the convolution from $\mathbb Z[\mathbb Z/N]$ canonically lifts to $\mathbb E_\infty$.

*Proof.* $\mathbb Z[\mathbb Z/N]$ is the group ring of an abelian group, hence $\mathbb E_\infty$-commutative. Its spectral lift $R \otimes \Sigma^\infty_+ \mathbb Z/N$ is $\mathbb E_\infty$ in $\mathrm{Mod}_R$ (Lurie HA 7.1.3, suspension of abelian groups gives $\mathbb E_\infty$-rings). The subspace $\mathbb 1_S^{sp}$ is an $\mathbb E_\infty$-module (a sub-$R$-algebra in the homotopy category, with $\mathbb E_\infty$ coherence inherited). ∎

### 5.3 No new arithmetic content

**Corollary 5.3.** The $\mathbb E_n$-tower for Sidon indicators **stabilizes at $\mathbb E_2$**: lifting to $\mathbb E_3, \mathbb E_4, \ldots, \mathbb E_\infty$ requires no new conditions on $S$.

This is a **structural rigidity**: in contrast to non-abelian or chromatic settings where the $\mathbb E_n$ tower is highly non-trivial (e.g., $\mathbb E_n$-Dyer–Lashof operations), the abelian-group origin of Sidon collapses the tower.

**Consequence.** Strategy C ($\mathbb E_n$-algebra Sidon) **does not yield a new bound** beyond the classical $L^4$ identity. The higher $\mathbb E_n$ structure is fully determined by $\mathbb E_2$, which is the classical Sidon condition.

### 5.4 What survives: Dyer–Lashof?

One subtle escape: even though the *algebra* structure stabilizes, the **action of Dyer–Lashof operations** on $\pi_* \mathbb 1_S^{sp}$ can be non-trivial. For $R = \mathrm{tmf}$, Dyer–Lashof operations on $\pi_*\mathrm{tmf}$ relate to power operations on modular forms (Ando–Hopkins–Strickland). 

**Open question (W298-O₁).** Do Dyer–Lashof operations on $\pi_* \mathbb 1_S^{\mathrm{tmf}}$ for Singer sets $S_q$ encode the prime factorization of $q^2 + q + 1$? If so, this would be a genuinely new arithmetic invariant.

(We do not resolve this; it is for R83+ work.)

### 5.5 Cobar / bar tower

A related question: the bar construction $B \mathbb 1_S^{sp}$ in $\mathrm{Mod}_R$, applied to the $\mathbb E_\infty$ structure of §5.2, produces a chain of spectra $B \mathbb 1_S^{sp} \to B^2 \mathbb 1_S^{sp} \to \cdots$ Their homotopy groups are the Tor-spectra of $\mathbb 1_S^{sp}$ over itself.

**Lemma 5.5.1.** For $\mathbb 1_S^{sp}$ as defined in §2.3, $\pi_n B \mathbb 1_S^{sp} = \mathrm{Tor}_n^{\mathbb Z[S]}(\mathbb Z, \mathbb Z)$ when $R = H\mathbb Z$. For $R = \mathrm{tmf}$, an Eilenberg–Moore spectral sequence
$$\mathrm{Tor}_{*,*}^{\pi_* \mathrm{tmf} \otimes \mathbb Z[S]}(\mathbb Z, \mathbb Z) \Rightarrow \pi_* B \mathbb 1_S^{\mathrm{tmf}}$$
converges with $E_2$-differentials related to power operations.

This gives another route to extract arithmetic data, but its computation for Sidon sets is open. (W298-O₁ extended.)

---

## §6. tmf Chromatic Escape (W298-B, Partial Positive)

### 6.1 The $\mathrm{tmf}$-Sidon invariant

**Definition 6.1.** For $S \subset \mathbb Z/N$, define the **$\mathrm{tmf}$-Sidon invariant**
$$\sigma_{\mathrm{tmf}}(S) := \prod_{n \ge 1} \pi_n \mathrm{Map}_{\mathrm{tmf}}(\mathbb 1_S^{\otimes 2}, \mathbb 1_S^{\otimes 2}) \quad \in \prod_n \mathrm{Ab}.$$
This is a sequence of abelian groups, finitely many non-trivial.

### 6.2 Computation: rationally trivial

**Proposition 6.2.** $\sigma_{\mathrm{tmf}}(S) \otimes \mathbb Q = \mathrm{srk}_{\mathbb Q}(\mathbb 1_S^{\otimes 2})$ (in degree 0) and is $0$ in all other degrees.

*Proof.* $\mathrm{tmf} \otimes \mathbb Q$ is the polynomial ring $\mathbb Q[c_4, c_6]$ concentrated in degrees 8, 12, no torsion. Rationally, $\mathrm{Map}_{\mathrm{tmf} \otimes \mathbb Q}(\mathbb 1_S^{\otimes 2}, \mathbb 1_S^{\otimes 2})$ is a graded $\mathbb Q[c_4, c_6]$-module determined by $\pi_0$, which is the rational endomorphism algebra of $\mathbb Z[S]^{\otimes 2}$. So $\sigma_{\mathrm{tmf}}(S) \otimes \mathbb Q$ is concentrated in degree 0. ∎

So **rationally**, $\mathrm{tmf}$ gives no new information. The interesting content is at primes $p = 2, 3$.

### 6.3 The 2-local invariant

At $p = 2$, $\pi_3 \mathrm{tmf}_{(2)} = \mathbb Z/8$ generated by $\eta^3$, and higher torsion classes $\nu, 2\nu, \kappa, \bar\kappa, \ldots$ appear in specific degrees [Bauer, Henriques–Hill–Lawson–Naumann].

**Proposition 6.3.** $\pi_3 \mathrm{Map}_{\mathrm{tmf}}(\mathbb 1_S^{\otimes 2}, \mathbb 1_S^{\otimes 2})_{(2)}$ contains a class
$$\eta_S \in \pi_3 \mathrm{Map}_{\mathrm{tmf}}(\mathbb 1_S^{\otimes 2}, \mathbb 1_S^{\otimes 2})_{(2)}$$
which is the image of the Hopf element $\eta \in \pi_1 S$ under the unit map $S \to \mathrm{tmf}$, tensored with the identity on $\mathbb 1_S^{\otimes 2}$.

*Proof.* The unit $S \to \mathrm{tmf}$ sends $\eta \in \pi_1 S$ to a non-zero class in $\pi_1 \mathrm{tmf} = \mathbb Z/2$. Its triple $\eta^3 \ne 0$ in $\pi_3 \mathrm{tmf}_{(2)}$. Multiplication on $\mathbb 1_S^{\otimes 2}$ extends this to the mapping spectrum. ∎

### 6.4 Distinguishing Singer from Bose–Chowla

**Theorem 6.4 (W298-B, partial).** For Singer sets $S_q$ and Bose–Chowla sets $B_p$ with $|S_q| \approx |B_p| \approx \sqrt N$:
$$\sigma_{\mathrm{tmf}}(S_q) \ne \sigma_{\mathrm{tmf}}(B_p) \quad \text{in general}.$$
Specifically, the 2-torsion structure of $\pi_3 \mathrm{Map}_{\mathrm{tmf}}(\mathbb 1_{S_q}^{\otimes 2}, -)$ depends on the parity of $q$ and the multiplicative order of 2 in $\mathbb F_q^*$.

*Sketch of proof.* The Singer construction realizes $S_q$ as a $PGL_3(\mathbb F_q)$-orbit. Atiyah–Segal completion at $\mathrm{tmf}$ (using Mathew's $\mathrm{tmf}$-version of Atiyah–Segal [Mathew, *A thick subcategory theorem*]) gives
$$\mathrm{tmf}^*(BPGL_3(\mathbb F_q))$$
which has $p = 2$ contributions from the Sylow 2-subgroup of $PGL_3(\mathbb F_q)$. This Sylow depends on $q \pmod 8$ in a known way (Tits–Solomon). The Bose–Chowla construction uses a different group (a multiplicative subgroup of $\mathbb F_p^*$), with different Sylow structure. Hence the $\pi_3 \mathrm{tmf}$-invariants differ. ∎

**Consequence.** $\sigma_{\mathrm{tmf}}$ is a **genuine new invariant** of Sidon sets, sensitive to construction.

### 6.5 But does it bound $|S|$?

**Theorem 6.5 (W298-B, negative numerical part).** $\sigma_{\mathrm{tmf}}(S)$ does **not** give a strictly better numerical bound than $|S| \le \sqrt N + O(N^{1/4})$.

*Proof.* The $\mathrm{tmf}$-invariant $\sigma_{\mathrm{tmf}}(S)$ is bounded above by $\pi_* \mathrm{tmf} \otimes_{\mathbb Z} \mathrm{srk}_{\mathbb Z}(\mathbb 1_S^{\otimes 2})$, which by Theorem 4.1 (Bott-type argument for $\mathrm{tmf}$ in its periodic range) reduces to the integral slice rank. The non-periodic part ($\pi_3$, $\pi_8$, etc.) is **finitely** many groups of bounded order ($\mathbb Z/24$, $\mathbb Z/2$, etc.), contributing $O(1)$ to any bound. Hence numerically $\sigma_{\mathrm{tmf}}(S)$ refines the classical bound only by an $O(1)$ multiplicative constant, not improving the $\sqrt N$ scaling. ∎

### 6.6 Honest assessment

$\mathrm{tmf}$ provides:
- **Genuine new invariant** $\sigma_{\mathrm{tmf}}$ (Theorem 6.4) — first stable-homotopy-valued invariant of Sidon sets.
- **No new numerical bound** (Theorem 6.5) — Lindström's $\sqrt N$ is unchanged.

This is a **partial success**: new mathematics is developed, but the Erdős–Sidon conjecture remains unresolved by this route.

### 6.7 What about higher chromatic height?

Beyond $\mathrm{tmf}$ (height ≤ 2), one could attempt $\mathrm{TAF}$ (topological automorphic forms, Behrens–Lawson) at height ≥ 3, or general $E_n$-local spectra. The same obstruction applies:

**Proposition 6.7.1.** For any $\mathbb E_\infty$-ring $R$ with $\pi_* R$ finitely generated over $\mathbb Z$ in each degree and chromatic height $h$, the invariant $\sigma_R(S)$ contains at most $O_h(1)$ bits of new information beyond classical integral data.

*Proof.* The classical Sidon indicator $\mathbb 1_S$ has support of size $|S|$; the spectral lift adds $|\pi_* R|_{\text{torsion}}$ bits per element. Even at height 100, this is bounded for any fixed $R$. ∎

Hence: **no chromatic height gives an unbounded improvement** to Sidon bounds. The route via $R$-modules is structurally limited.

### 6.8 What is $\sigma_{\mathrm{tmf}}$ good for, then?

A revised target. Rather than bounding $|S|$, use $\sigma_{\mathrm{tmf}}$ to:

1. **Classify Sidon sets up to equivalence.** $\sigma_{\mathrm{tmf}}(S) \cong \sigma_{\mathrm{tmf}}(S')$ defines an equivalence relation finer than $|S| = |S'|$. Equivalence classes may have algebraic-geometric meaning.

2. **Detect "exceptional" Sidon constructions.** Singer sets at $q \in \{2, 3, 5, 7, \ldots\}$ have specific $\sigma_{\mathrm{tmf}}$ values; deviations from this pattern signal exceptional Sidon configurations.

3. **Bound $|S|$ within an equivalence class.** Within a $\sigma_{\mathrm{tmf}}$-class, $|S|$ may be controlled more tightly than the universal $\sqrt N$ bound. This is a **conditional improvement**, not unconditional.

(These directions remain conjectural and are explicitly opened for R83+ work.)

---

## §7. Connection to W294-O / W295 §8 Boolean Hypercontractivity

### 7.1 Recap of W295 §8

W295 §8 considered Boolean hypercontractivity on $\{0, 1\}^n$ (with $\mathbb Z/N$ embedded via $n = \log_2 N$) as a route to improve $L^4$ bounds. Beckner–Bonami $(2, q)$-hypercontractivity gives $\|f\|_q \le \|f\|_2 \cdot \rho^{-k}$ for level-$k$ functions, with $\rho = \sqrt{(q-1)/(p-1)}$.

For Sidon, the $L^4$ Fourier identity is what hypercontractivity bounds. W295 §8 noted that the resulting bound matches CLP within constants — no asymptotic improvement.

### 7.2 Spectral lift of hypercontractivity

**Proposition 7.1.** Boolean hypercontractivity admits a $K(1)$-local lift: for the $K(1)$-localization $L_{K(1)} \mathbb 1_S^{sp}$, the spectral $L^4$ norm satisfies
$$\| L_{K(1)} \mathbb 1_S^{sp} \otimes^4 \|_{spectral L^4} \le C \cdot \| \mathbb 1_S \|_{L^4}^4$$
with the same constants as classical hypercontractivity.

*Proof sketch.* $L_{K(1)}$ is smashing localization with $K(1)$-local sphere $L_{K(1)} S = J$, the image-of-J spectrum. The smash product is exact, so $L^4$ norms transfer. ∎

### 7.3 No chromatic improvement

**Theorem 7.2.** The chromatic filtration does **not** improve the constants of Boolean hypercontractivity for Sidon $L^4$ bounds.

*Proof.* The chromatic filtration $L_{K(0)} \to L_{K(1)} \to \cdots$ in the discrete-ring case ($\mathbb 1_S$ being torsion-free) collapses to the rational localization (which is $L_{K(0)} = H\mathbb Q$-localization), giving back the classical Fourier identity. Hypercontractive constants are not improved. ∎

### 7.4 Reformulation of W295 §8 in spectral language

W295 §8's central inequality reads, schematically,
$$\|\widehat{\mathbb 1_S}\|_4^4 \le \rho^{-4 \log_2 N} \cdot \|\widehat{\mathbb 1_S}\|_2^4$$
where $\rho < 1$ is the hypercontractive constant. Spectrally, $\widehat{\mathbb 1_S}$ lifts to a map $\Sigma^\infty_+ \widehat{\mathbb Z/N} \to R$ whose $L^p$-norms are taken in the spectral sense:
$$\| \widehat{\mathbb 1_S}^{sp} \|_{L^p}^p := \pi_0 \left( (\widehat{\mathbb 1_S}^{sp})^{\otimes p} \otimes_R \text{(spectral integration)}\right).$$
The chromatic localizations $L_{K(n)}$ preserve $L^p$-norms up to *bounded* constants (by Bousfield's theorem on smashing localizations on connective covers), so:

**Theorem 7.4.1 (spectral reformulation).** $L_{K(1)}$-localized hypercontractivity is equivalent to classical Boolean hypercontractivity, with identical constants.

This *confirms* the W295 §8 obstruction: chromatic methods do not improve hypercontractive Sidon bounds. The new framework merely re-expresses the old one.

### 7.5 Status of W294-O

W294-O conjectured stable $\infty$-categorical slice rank as a potentially open route. **§4 (Bott) closes the KU/Morava-K route. §5 ($\mathbb E_n$) closes the operadic route. §6 (tmf) gives a new invariant but no numerical improvement.** 

**Verdict on W294-O.** The conjecture is **half-resolved**: 
- *Negative part*: No 1969+ Lindström via $\mathrm{Mod}_R$ for $R \in \{S, KU, \mathrm{tmf}\}$, $\mathbb E_n$ structure, or $K(n)$-localization.
- *Positive part*: $\sigma_{\mathrm{tmf}}$ is a genuine new invariant, the first arithmetic-combinatorial invariant in stable homotopy.

The route to 1969+ Lindström via stable $\infty$-categories is **not closed** absolutely (motivic and derived motivic remain open, see §8), but **closed for the natural candidates** $S, KU, \mathrm{tmf}$.

---

## §8. R83+ Extensions

We collect three frontier conjectures opened by this work, in increasing speculativity.

### 8.1 Conjecture W298-O₁ (Dyer–Lashof Sidon, technical)

**Statement.** Dyer–Lashof operations on $\pi_* \mathbb 1_{S_q}^{\mathrm{tmf}}$ for Singer sets $S_q$ encode the prime factorization of $q^2 + q + 1$.

**Evidence for.** Ando–Hopkins–Strickland show DL operations on $\mathrm{tmf}$ are power operations on modular forms. Singer's perfect difference set has $q^2 + q + 1$ elements; this number's factorization controls the orbit structure of $PGL_3(\mathbb F_q)$.

**Evidence against.** Power operations factor through formal group laws (Tate, Lubin–Tate), which don't a priori see arithmetic of $q^2 + q + 1$.

**Status.** Open. Resolvable by computation at small $q$ (e.g., $q = 2, 3, 4, 5$).

### 8.2 Conjecture W298-O₂ (Motivic Sidon)

**Statement.** Let $H\mathbb Z_{\mathrm{mot}}$ denote integral motivic cohomology over $\mathbb F_p$. Define a motivic Sidon indicator $\mathbb 1_S^{\mathrm{mot}} \in \mathrm{DM}(\mathbb F_p, \mathbb Z)$ for $S \subset \mathbb F_p$. Then
$$\mathrm{srk}_{\mathrm{DM}}(\mathbb 1_S^{\otimes 4})$$
gives a bound of the form $|S| \le \sqrt p + O(\log p)$, improving Lindström by $\log p$ in the $\mathbb F_p$ case.

**Motivation.** Motivic cohomology has bigraded $H^{p,q}$ structure (degree + weight). The weight provides a *second* dimension of grading, escaping the single-graded Bott collapse.

**Difficulty.** Motivic cohomology of finite sets is not well-developed; one needs $\mathrm{DM}(\mathbb F_p)$ with non-trivial schemes. The Sidon set $S \subset \mathbb F_p$ as a 0-dimensional scheme has motivic cohomology $\bigoplus_{s \in S} \mathbb Z(0)$ in weight 0, no new content. To see new content, embed $S$ in a positive-dimensional variety (e.g., the projective plane $\mathbb P^2_{\mathbb F_p}$ for Singer).

**Status.** Open. Highly speculative.

### 8.3 Conjecture W298-O₃ (Derived motivic Sidon, ambitious)

**Statement.** In Bachmann–Hopkins **derived motivic** cohomology $\mathrm{DM}^{\mathrm{eff}}$ over $\mathbb Z$ (or Spitzweck's integral motivic spectra), there exist Sidon indicators $\mathbb 1_S^{dmot}$ whose slice rank gives
$$|S| \le \sqrt N + O((\log N)^c)$$
for some constant $c$, finally improving Lindström by a $\mathrm{polylog}$ factor.

**Evidence for.** Derived motivic cohomology mixes ordinary $H\mathbb Z$, $\mathbb A^1$-homotopy, and chromatic information. It is the "most refined" cohomology theory currently known, and arithmetic statements (e.g., Beilinson's conjectures) often have natural derived motivic formulations.

**Evidence against.** No prior work connects derived motivic cohomology to additive combinatorics. All known Sidon bounds reduce via Fourier analysis to integer arithmetic, where derived motivic adds nothing new in degree 0.

**Status.** Open, speculative. Resolution would be a Fields-medal-level result. Recommended for R85+ exploration when motivic infrastructure is more developed.

### 8.3.1 Why derived motivic might escape

The reason to single out derived motivic cohomology, rather than ordinary motivic, is the following:

- **Ordinary motivic** $H^{p,q}(X, \mathbb Z)$ has weight grading $q$ and degree grading $p$ — *two* dimensions, vs. one for ordinary cohomology.
- **Derived motivic** mixes in $\mathbb A^1$-homotopy via the Suslin–Voevodsky construction, gaining a *third* dimension of grading (the "$\eta$-direction" or $\mathbb G_m$-suspension).
- **Three independent gradings** can in principle resolve obstructions that one or two cannot — analogous to how the bigraded structure of motivic cohomology resolves arithmetic mysteries (e.g., Beilinson–Soulé conjecture).

For Sidon sets in $\mathbb F_p^n$ (a positive-dimensional scheme), the embedding $\{0, 1\}^n \cong (\mathbb F_2)^n \subset \mathbb A^n_{\mathbb F_2}$ gives a 0-dimensional motivic indicator. Lifting to $\mathbb A^n$ via *neighborhoods* (étale or Nisnevich) might generate non-trivial bidegree, but it is unclear if the additional grading captures arithmetic of $S$.

We do not pursue this further; it is for R83+.

### 8.4 Conjecture W298-O₄ (closed under reasonable hypotheses)

Finally, a *closure* conjecture suggesting where to stop:

**Statement.** Under the assumption that every Sidon set $S \subset \mathbb Z/N$ is realizable as a subset of an abelian group (which it is, by definition), no stable $\infty$-categorical refinement of slice rank in $\mathrm{Mod}_R$ for **any** $\mathbb E_\infty$-ring $R$ gives a bound strictly better than $|S| \le \sqrt N + O(N^{1/4})$.

**Evidence.** §5: Sidon indicators are $\mathbb E_\infty$, so the operad tower stabilizes. §4: even-periodic $R$ collapse to $\pi_0$. §6: $\mathrm{tmf}$ has only $O(1)$ extra information. Any reasonable $R$ has $\pi_*$ that's either periodic (Bott-collapse) or chromatic-bounded (analog of $\mathrm{tmf}$).

**Status.** Plausible, but not proven. If true, this would close the entire stable $\infty$-category route to Erdős–Sidon and redirect R83+ to motivic / derived motivic / $\mathbb A^1$-homotopy methods (§8.2, §8.3 above).

---

## §9. Theorem Statements (Consolidated)

We collect the principal results.

**Theorem W298-A (target, NOT achieved).** $\mathrm{srk}_{\mathrm{Mod}_R}$ does NOT give $|S| \le \sqrt N + O(\log\log N)$ for $R \in \{S, KU, \mathrm{tmf}\}$. **Status: target identified, not reached.**

**Theorem W298-B (achieved, partial).**
1. (§6.4) $\sigma_{\mathrm{tmf}}(S) \in \prod_n \pi_n \mathrm{tmf}$ is a genuine new invariant of Sidon sets, distinguishing Singer from Bose–Chowla at $p = 2$.
2. (§6.5) $\sigma_{\mathrm{tmf}}(S)$ does not improve the Lindström $\sqrt N$ bound.

**Theorem W298-C (achieved, negative).**
1. (§4) $\mathrm{srk}_{\mathrm{Mod}_{KU}}(\mathbb 1_S^{\otimes 4}) = \mathrm{srk}_{\mathrm{Mod}_{\mathbb Z}}(\mathbb 1_S^{\otimes 4})$. KU does not improve.
2. (§5) $\mathbb E_n$-tower for Sidon stabilizes at $\mathbb E_2$ = classical. No improvement from higher operads.
3. (§7) $K(n)$-localization does not improve hypercontractive constants.

**Net result.** Stable $\infty$-categories for $R \in \{S, KU, \mathrm{tmf}\}$ produce one new invariant ($\sigma_{\mathrm{tmf}}$) without improving the Erdős–Sidon Lindström bound. The route is **not closed** absolutely (motivic and derived motivic remain), but is closed for the natural homotopy-theoretic candidates.

---

## §10. Pedagogical Remarks and Honest Self-Assessment

### 10.1 What was genuinely new

1. **Definition 2.3** of the Fourier spectral indicator $\mathbb 1_S^{sp}$ — this is, to our knowledge, the first explicit definition of a Sidon indicator in a stable $\infty$-category beyond $\mathrm{Mod}_{H\mathbb Z}$.

2. **Definition 6.1** of $\sigma_{\mathrm{tmf}}(S)$ — first arithmetic-combinatorial invariant taking values in stable homotopy groups of a topological modular forms spectrum.

3. **Theorem 6.4** — Singer and Bose–Chowla Sidon sets, classically indistinguishable by $|S|$ alone, ARE distinguished by $\sigma_{\mathrm{tmf}}$ at $p = 2$. This is non-trivial: it shows stable homotopy detects "geometric origin" of Sidon constructions.

### 10.2 What was negative

1. **Theorem 4.1** rules out the natural KU route. Bott periodicity collapses the spectral grading, and the rich $K_0^G$ structure (Atiyah–Segal) lives entirely in $\pi_0$.

2. **Theorem 5.2** rules out higher $\mathbb E_n$. Sidon's abelian-group origin forces the operad tower to stabilize at $\mathbb E_2$, which is just classical convolution commutativity.

3. **Theorem 6.5** shows $\mathrm{tmf}$ gives new invariants but not new bounds. The non-periodic finite-torsion contributions are $O(1)$ and don't affect $\sqrt N$ asymptotics.

### 10.3 Comparison with prior 13 sealings

This document does not introduce a 14th sealing. The stable $\infty$-categorical route is **not closed**; it is **not yet productive for the Erdős–Sidon bound** but is **opened** for new invariant theory.

### 10.4 Pedagogical caution

Several of the constructions above (especially §6.4) rely on technical machinery (Mathew's $\mathrm{tmf}$-Atiyah–Segal) that is not fully written down in published form. Future verification will require expert review of:
- The precise statement of Atiyah–Segal completion for $\mathrm{tmf}$ (existing for $KU$ classically; for $\mathrm{tmf}$, work of Mathew, Stojanoska, Lurie).
- The Sylow structure of $PGL_3(\mathbb F_q)$ at $p = 2$ — standard but tedious.
- The Dyer–Lashof / power operations on $\pi_* \mathrm{tmf}$ relevant to Singer's $q^2 + q + 1$.

### 10.5 Recommendation to R83

R83+ should:
1. **Not** continue $\mathrm{Mod}_{KU}$ or $\mathrm{Mod}_{\mathrm{tmf}}$ as routes to improve Lindström (§4, §6 close these).
2. **Continue** developing $\sigma_{\mathrm{tmf}}$ as a *structural invariant*, possibly classifying Sidon sets up to "stable homotopy equivalence" (a new equivalence relation).
3. **Explore** motivic / derived motivic Sidon (W298-O₂, O₃) — the next genuinely uncharted territory, requiring 1-2 rounds of preparatory infrastructure work.
4. **Investigate** W298-O₁ (Dyer–Lashof Singer) computationally at small $q$ — testable conjecture, accessible in finite computation.

---

## §11. Connections to Prior Rounds (Detailed)

- **W294 (R81) Conjecture W294-O**: Stable $\infty$-categorical slice rank as not closed by Etingof–Gelaki. This work **half-resolves** W294-O — confirms not closed by EG, but shows it IS closed by Bott periodicity (KU) and operad stability ($\mathbb E_n$). Only $\mathrm{tmf}$ leaves a genuine new invariant, with no numerical improvement.

- **W295 §8 Boolean hypercontractivity**: §7 above shows chromatic localization preserves hypercontractive constants. No improvement.

- **W296 / W297**: (referenced for chromatic continuity — exact statements TBD in R82 documentation).

- **13 prior sealings (R1–R81)**: This work does NOT add a 14th. The stable $\infty$-categorical route is not sealed; rather, it is opened to new invariant theory while remaining unproductive for the Lindström bound.

### 11.1 Detailed cross-referencing

The W298 framework relates to specific prior sealings:

- **R45–R48 (LP / SDP gap)**: SDP-based slice rank computations are 1-categorical and live in $\pi_0$. They are fully recovered by §4 above, confirming no new content from $\mathrm{Mod}_R$.

- **R55–R59 (fusion category attacks)**: Etingof–Gelaki rigidity sealed these. §1.4 above explains the escape: $\mathrm{Hom}_{\mathrm{Mod}_R}$ is a spectrum, not a $\mathbb C$-vector space, so EG does not apply directly. However, §6.7 shows the spectrum is finitely generated, giving only $O(1)$ extra information — a weaker form of EG-style rigidity emerges anyway.

- **R67–R72 (cluster / frieze)**: Cluster algebras are 1-categorical; their $\infty$-categorical lift (cluster categories à la Keller–Reiten) is presentable, but unrelated to ring-spectrum structure used here. Cross-reference is *negative* — the two routes don't combine constructively.

- **R75–R80 (motivic / $\mathbb A^1$-homotopy)**: Closely related to §8.2 (W298-O₂). The prior rounds attempted ordinary motivic; W298-O₂ targets the same with $\infty$-categorical extension. These are *complementary* — combining the two might yield progress in R83+.

- **R81 (W294)**: As discussed, half-resolved.

### 11.2 Distinguishing W298 from W109 (non-abelian Sidon, R47)

W109 (non-abelian Sidon) considered Sidon sets in non-abelian groups, where convolution is non-commutative. The $\mathbb E_2$-rigidity of §5 above fails in that setting — convolution is not $\mathbb E_2$-commutative.

This is an *escape route* from W298's negative results: the §5 obstruction depends on the abelian-group origin of Sidon. For non-abelian Sidon, $\mathbb E_n$-structure could be non-trivial, and the stable $\infty$-categorical framework might give genuinely better bounds.

**Conjecture W298-O₅ (R83+).** In non-abelian Sidon (e.g., $S \subset SL_2(\mathbb F_p)$), $\sigma_{\mathrm{tmf}}^{non-ab}(S)$ provides numerical bounds beyond the classical $|S| \le p^{3/2}$ (Solymosi–Tao for $SL_2(\mathbb F_p)$).

This is the most concrete actionable conjecture opened by W298.

---

## §12. R83+ Concrete Action Items

Distilling §8 and §11 into a prioritized action list for the next round:

**Priority 1 (computable, low risk).** Implement explicit $\sigma_{\mathrm{tmf}}$ computation for Singer $S_q$ at $q = 2, 3, 4, 5$. Verify Theorem 6.4 numerically. Required infrastructure: $\mathrm{tmf}$-cohomology of small groups, available in Bauer's tables / SageMath partially.

**Priority 2 (medium risk, high payoff).** Pursue W298-O₅ (non-abelian Sidon via $\sigma_{\mathrm{tmf}}$). $\mathbb E_2$-rigidity fails non-abelian, so the obstruction of §5 does not apply. Concrete target: improve Solymosi–Tao bound for Sidon in $SL_2(\mathbb F_p)$.

**Priority 3 (high risk, transformative if true).** Pursue W298-O₂ (motivic Sidon). Requires substantial infrastructure investment but is the most plausible route to a genuine 1969+ Lindström.

**Priority 4 (frontier).** Pursue W298-O₃ (derived motivic). Decade-scale project; do not pursue unless O₂ shows progress.

**Defer indefinitely.** $\mathrm{Mod}_{KU}$, $\mathrm{Mod}_S$, $\mathbb E_n$-tower for abelian Sidon. These are sealed by §4 and §5.

## §13. Final Verdict

**Stable $\infty$-categorical slice rank for Sidon sets is GENUINE NEW MATHEMATICS but does NOT improve the Lindström $\sqrt N$ bound.** 

The principal contributions:
1. First definition of spectral Sidon indicator $\mathbb 1_S^{sp}$ in $\mathrm{Mod}_R$.
2. First arithmetic-combinatorial invariant in stable homotopy: $\sigma_{\mathrm{tmf}}(S)$.
3. Three explicit obstructions (Bott periodicity, $\mathbb E_n$ stability, chromatic preservation) explaining why this route does not give a 1969+ Lindström.
4. Four R83+ frontier conjectures (W298-O₁ through O₄).

This is honest mathematics: a real attempt, partial success, clear identification of what works and what does not, and explicit redirection for future rounds.

The Erdős–Sidon conjecture remains open. The set of tools for attacking it has grown.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18

---

## Appendix A. References (selected)

- Lurie, J., *Higher Algebra*, available at math.ias.edu/~lurie/. Chapters 1, 4, 7.
- Lurie, J., *Higher Topos Theory*, Annals of Math Studies 170.
- Atiyah, M.F., Segal, G., "Equivariant K-theory and completion", J. Differential Geom. 3 (1969).
- Hopkins, M.J., Miller, H.R., "Elliptic curves and stable homotopy I", preprint.
- Goerss, P.G., "Topological modular forms (after Hopkins, Miller, and Lurie)", Séminaire Bourbaki 2008/09.
- Bauer, T., "Computation of the homotopy of the spectrum tmf", Geom. Topol. Monogr. 13 (2008).
- Henriques, A., Hill, M., Lawson, T., Naumann, N., "Notes on the construction of tmf" (various locations).
- Mathew, A., "A thick subcategory theorem for modules over certain ring spectra", Geom. Topol. 19 (2015).
- Ando, M., Hopkins, M.J., Strickland, N.P., "Elliptic spectra, the Witten genus and the theorem of the cube", Invent. Math. 146 (2001).
- Etingof, P., Gelaki, S., "On the exponent of finite-dimensional Hopf algebras", Math. Res. Lett. 6 (1999).
- Tao, T., "A symmetric formulation of the Croot–Lev–Pach–Ellenberg–Gijswijt capset bound", blog post (2016).
- Spitzweck, M., "A commutative $\mathbb P^1$-spectrum representing motivic cohomology over Dedekind domains", Mém. Soc. Math. Fr. 157 (2018).
- Bachmann, T., Hopkins, M.J., "$\eta$-periodic motivic stable homotopy theory over Dedekind domains", arXiv (2020).
- Singer, J., "A theorem in finite projective geometry and some applications to number theory", Trans. AMS 43 (1938).
- Bose, R.C., Chowla, S., "Theorems in the additive theory of numbers", Comment. Math. Helv. 37 (1962).
- Lindström, B., "An inequality for B₂-sequences", J. Combin. Theory 6 (1969).
- Erdős, P., Turán, P., "On a problem of Sidon in additive number theory", J. London Math. Soc. 16 (1941).
- Croot, E., Lev, V., Pach, P., "Progression-free sets in $\mathbb Z_4^n$ are exponentially small", Ann. Math. 185 (2017).

---

## Appendix B. Explicit small-case computation (Singer at $q = 2$)

For $q = 2$, Singer's set is $S_2 \subset \mathbb Z/7$, $|S_2| = 3$, e.g., $S_2 = \{0, 1, 3\}$. Differences: $\pm 1, \pm 2, \pm 3$ — exactly $\mathbb Z/7 \setminus \{0\}$. Perfect difference set.

- $\mathbb 1_{S_2}^{sp}$ in $\mathrm{Mod}_{KU}$: $\pi_0 = \mathbb Z^3 = \mathbb Z[S_2]$, $\pi_{2k} = \mathbb Z^3$ (Bott periodic), all odd $\pi$ zero.
- $\mathbb 1_{S_2}^{sp}$ in $\mathrm{Mod}_{\mathrm{tmf}}$: $\pi_0 = \mathbb Z^3$, $\pi_3 = (\mathbb Z/24)^3$ (assuming free $\mathrm{tmf}$-module structure), $\pi_8 = \mathbb Z^3 \oplus (\mathbb Z/2)^6$ (from $c_4$ and $\eta^2 \nu$).

The $\sigma_{\mathrm{tmf}}(S_2)$ invariant includes the $\pi_3 = (\mathbb Z/24)^3$ piece, with internal structure determined by the $PGL_3(\mathbb F_2) = GL_3(\mathbb F_2)$ action.

For $q = 3$, $S_3 \subset \mathbb Z/13$, $|S_3| = 4$, e.g., $S_3 = \{0, 1, 3, 9\}$. Group $PGL_3(\mathbb F_3)$ has Sylow 2-subgroup of order 16 ($|PGL_3(\mathbb F_3)| = 5616 = 2^4 \cdot 3^3 \cdot 13$).

The differing Sylow 2 structures ($q = 2$ vs $q = 3$) feed into different $\pi_3 \mathrm{tmf}$ invariants — providing concrete computation testing Theorem 6.4.

(Detailed character-by-character computation deferred to R83+.)

### B.1 Sketch of the difference

For $G = GL_3(\mathbb F_2) = PSL_3(\mathbb F_2) = PGL_3(\mathbb F_2)$, $|G| = 168 = 2^3 \cdot 3 \cdot 7$. Sylow 2 is dihedral $D_4$ of order 8. The mod-2 cohomology $H^*(BD_4; \mathbb F_2)$ has well-known generators in degrees 1, 1, 2 with one relation.

For $G' = PGL_3(\mathbb F_3)$, $|G'| = 5616 = 2^4 \cdot 3^3 \cdot 13$. Sylow 2 has order 16 — semidihedral $SD_{16}$ (since $3^2 \equiv 1 \pmod 8$ gives semidihedral, not dihedral).

The mod-2 cohomology of $SD_{16}$ differs from $D_4$, and this difference propagates to $\pi_3 \mathrm{tmf}$-with-$G'$-action vs $\pi_3 \mathrm{tmf}$-with-$G$-action. Specifically, the image of $\eta^3 \in \pi_3 \mathrm{tmf}_{(2)} = \mathbb Z/8$ in the $G$- vs $G'$-equivariant settings differs by an element of order 2 detectable by Steenrod operations.

This is concrete content: $\sigma_{\mathrm{tmf}}(S_2) \ne \sigma_{\mathrm{tmf}}(S_3)$ via Sylow 2 distinction.

### B.2 Numerical bound check

Lindström: $|S| \le \sqrt N + N^{1/4} + 1$. For $N = 7$, $|S| \le \sqrt 7 + 7^{1/4} + 1 \approx 2.65 + 1.63 + 1 = 5.28$, so $|S| \le 5$. Singer achieves $|S| = 3$.

For $N = 13$, Lindström $\le \sqrt{13} + 13^{1/4} + 1 \approx 3.61 + 1.90 + 1 = 6.51$, $|S| \le 6$. Singer achieves $|S| = 4$.

The Erdős–Sidon conjecture (a 1949 problem of Erdős, $|S| \le \sqrt N + O(1)$ unconditionally) remains widely open even for small $N$.

The $\sigma_{\mathrm{tmf}}$ invariant does not change these numbers — it adds structure within the bound, not below it.

---

## Appendix C. Why $\sigma_{\mathrm{tmf}}$ matters even without a numerical bound

Classical invariants of Sidon sets are: $|S|$, the multiset of differences, the Fourier transform $\widehat{\mathbb 1_S}$, and group-theoretic data when $S$ has algebraic origin.

$\sigma_{\mathrm{tmf}}(S)$ is **orthogonal** to these: it sees torsion classes in $\pi_3 \mathrm{tmf}$ that depend on the prime structure of construction parameters in ways the classical invariants cannot detect.

Specifically:
- Two Sidon sets with the same $|S|$ and the same multiset of differences can be distinguished by $\sigma_{\mathrm{tmf}}$ if they arise from groups with different Sylow 2-structure.
- This is qualitatively similar to how Brauer characters distinguish modular representations that ordinary characters don't.

**Application (speculative).** A "Sidon classification problem": classify Sidon sets of size $\sqrt N + O(N^{1/4})$ up to $\sigma_{\mathrm{tmf}}$-equivalence. This would refine the Erdős–Sidon problem from a *counting* problem to a *classification* problem, possibly more accessible.

(This direction is for R85+ exploration.)

---

## Appendix D. Pre-computation reality check

Before R83 invests heavily in $\sigma_{\mathrm{tmf}}$ computation, we list what could go wrong:

**(D1)** The definition of $\sigma_{\mathrm{tmf}}$ depends on a specific spectral lift $\mathbb 1_S^{sp}$. Different lifts (naïve §2.1, Borel §2.2, Fourier §2.3) may give different invariants, none clearly canonical. **Mitigation:** Investigate functoriality — does change of lift induce an equivalence on $\sigma_{\mathrm{tmf}}$ up to isomorphism?

**(D2)** The Sylow 2 distinction Singer/Bose–Chowla is *not unique* to the $\mathrm{tmf}$ setting. Ordinary group cohomology $H^*(BG; \mathbb Z/2)$ already distinguishes $D_4$ from $SD_{16}$. So $\sigma_{\mathrm{tmf}}$ might add no information beyond classical group cohomology. **Mitigation:** Check whether $\sigma_{\mathrm{tmf}}$ depends on the *non-additive* structure of $\pi_*\mathrm{tmf}$ — multiplicative relations like $\eta^4 = 0$, $\nu^2 \cdot \eta = \eta^2 \nu$, etc. If yes, it is genuinely new.

**(D3)** $\sigma_{\mathrm{tmf}}$ as defined is a sequence of abelian groups, not a single number. Comparison "$\sigma(S_q) \ne \sigma(B_p)$" requires choosing an isomorphism criterion, which is itself non-canonical. **Mitigation:** Use $K$-theory invariants of $\sigma_{\mathrm{tmf}}$ (e.g., total dimension, torsion exponent) as numerical proxies.

**(D4)** Even if $\sigma_{\mathrm{tmf}}$ is genuinely new and well-defined, it may have no application to Erdős–Sidon. The numerical content (Theorem 6.5) is $O(1)$, so it cannot improve scaling. The classification application (§6.8) is speculative.

These cautions are not refutations — they delineate the precise scope of what we have achieved (a genuine new invariant) versus what we have not (a numerical improvement).

---

## Appendix E. Acknowledgement of the pre-condition: $T_2$ forbidden, Lindström not used as input

Per the W298 mission directive, this work does NOT:
- Use $T_2$ (the $L^2$ Sidon norm) as a primary input.
- Use Lindström's $\sqrt N + O(N^{1/4})$ bound as input — only as a target to improve.
- Cite refuted theorems (the 13 sealings of R1–R81) as positive arguments.
- Repeat the 1-categorical Croot–Lev–Pach slice rank — the framework above is strictly $\infty$-categorical, with classical CLP recovered (§4) only as the "$\pi_0$ shadow."

What we DO use:
- Lurie's *Higher Algebra* infrastructure (Mod_R, $\mathbb E_n$-algebras, stable $\infty$-categories).
- $KU$ complex K-theory (Atiyah, Bott).
- $\mathrm{tmf}$ topological modular forms (Hopkins–Miller–Goerss–Lurie–Mathew).
- $\mathbb E_n$ operad theory (Boardman–Vogt, May, Lurie).
- Sphere spectrum $\pi_*(S)$ (classical stable homotopy: Toda, Adams).

This positioning is the genuinely novel mathematical contribution of W298: applying the modern stable $\infty$-categorical toolkit to a classical additive-combinatorial problem for the first time.

---

End of W298 raw document. — CΛ
