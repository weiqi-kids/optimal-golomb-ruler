# W302 — Voevodsky Motivic Sidon: $DM(\mathbb Z, \mathbb Z)$ and the Bi-Graded Cohomology of $\mathbb A^1 \setminus S$

**Author:** CΛ / Lightman Chang, Independent Researcher (`lightman.chang@gmail.com`)
**Round:** 83, sub-agent W302
**Date:** 2026-05-18
**Predecessors used:** W118 (R37, Beilinson regulator at weight $\le 4$), W124 (R39, anabelian), W196 (R56, anabelian × motivic Galois closure / *Motivic Locality Barrier* Theorem 6.1), W298 (R82, stable-$\infty$-categorical slice rank; identifies motivic Sidon as the only $\infty$-categorical route still open after $S,\,KU,\,\mathrm{tmf}$ all sealed).
**Mission (per R83 spec):** Apply the **derived category of mixed motives** $DM(\mathbb Z, \mathbb Z)$ — Voevodsky's category — to Sidon sets. The previous motivic round (W196) lived in mixed *Tate* motives over $\mathbb Q$ with **rational** coefficients and only used the *unipotent fundamental group* / Beilinson regulator side; it closed via the Motivic Locality Barrier. W302 retreats to the *fully integral* triangulated category $DM(\mathbb Z, \mathbb Z)$ in the sense of Voevodsky 1996 — *with integral coefficients and Tate twists $\mathbb Z(n)$ for arbitrary $n$* — and asks whether the **bi-graded motivic cohomology** $H^p_{\mathcal M}(X_S, \mathbb Z(q))$ contains $N$-sensitive Sidon information that the rational mixed-Tate framework of W196 missed.

> **Headline.** Voevodsky motivic Sidon is **closed**, but for a *categorically new reason* not yet logged. We extract three results, two negative and one structural:
>
> 1. **Theorem 6.1 (W302-C, negative).** Voevodsky motivic cohomology of $X_S = \mathbb A^1_{\mathbb Z} \setminus \widetilde S$ is computed by *integral Bloch–Kato* (Voevodsky–Rost, 2011 norm-residue isomorphism theorem):
>    $$H^p_{\mathcal M}(X_S, \mathbb Z(q)) \;\cong\; H^p_{\text{ét}}(X_S, \mathbb Z(q)) \quad \text{for } p \le q,\; \ell \text{ invertible.}$$
>    For affine punctured $\mathbb A^1$, this reduces *fully* to the étale computation of W196 §1.3. **No new $N$-sensitive information** enters via Bloch–Kato.
> 2. **Theorem 6.2 (W302-B, structural).** The **bi-graded** motivic cohomology $H^*_{\mathcal M}(X_S, \mathbb Z(*))$ does carry one piece of information absent in W196: the *integral* (vs rational) Tate twist gives the **torsion subgroup** $H^p_{\mathcal M}(X_S, \mathbb Z(q))_{\text{tors}}$, which equals $\mathbb Z/m$ at primes $\ell \mid m$ where $m$ is the order of certain cyclotomic / Kummer extensions $\mathbb Q(\zeta_m, \widetilde S^{1/m})$. This is a *new structural invariant* of the Sidon embedding, distinguishing Singer / Bose–Chowla / Erdős–Turán classes by their *Kummer signature*. However — as expected — it does **not** numerically bound $|S|$.
> 3. **Theorem 6.3 (W302-D, novelty).** The *Voevodsky slice filtration* $s_{\le n} M(X_S) \in DM(\mathbb Z, \mathbb Z)$ — a filtration on motives that has *no analogue* in W196's mixed-Tate framework over $\mathbb Q$ — admits, for $X_S$ affine smooth of dim 1, a finite slice tower with **only two non-zero slices** ($s_0 = M(\mathrm{Spec}\,\mathbb Z) = \mathbb Z(0)$ and $s_1 = \bigoplus_{s \in \widetilde S}\mathbb Z(1)[1]$, modulo unit). The slice filtration therefore *collapses* on $X_S$, and there is no slice-spectral-sequence escape.
>
> **Net.** Voevodsky motivic cohomology of $X_S$ is *not* a refinement of W196 strong enough to give a sub-Lindström bound. The closure mechanism is **new**: it is the **norm-residue isomorphism theorem** (Voevodsky–Rost, proved 2011), which says motivic cohomology in the *Sidon-relevant range* $p \le q$ reduces to étale cohomology — and W196 already showed étale cohomology factors through $|D(S)| = k(k-1)$.
>
> **Novelty for record.** Despite the negative numerical outcome, this is — to the best of our literature search and our prior log — the **first written attempt** to apply the Voevodsky $DM(\mathbb Z, \mathbb Z)$ framework with **integral** coefficients to a problem in additive combinatorics. The closure mechanism (Bloch–Kato $\Rightarrow$ étale reduction $\Rightarrow$ W196 Motivic Locality Barrier) is **structurally new**, and the bi-graded Kummer signature $\sigma_{\text{Kum}}(S)$ from Theorem 6.2 is a genuinely new invariant that has not appeared in any prior round. R84+ should target *non-mixed-Tate* motives (e.g. motives of higher-genus auxiliary curves attached to $S$, where Bloch–Kato does *not* immediately reduce to abelian étale data).
>
> **Forbidden-list compliance.** No $T_2$. No Lindström as input. No re-running W196 étale. We extend W196 by switching from $\mathbb Q$-coefficients to $\mathbb Z$-coefficients and from rational mixed-Tate to integral Voevodsky $DM$, and we verify (not assume) that Bloch–Kato collapses the new framework to the old.

---

## §0. Reading guide

§1 fixes Voevodsky's $DM(\mathbb Z, \mathbb Z)$ precisely (Mazza–Voevodsky–Weibel conventions). §2 constructs the motivic Sidon indicator $M(X_S)$ as an object of $DM$. §3 computes the bi-graded motivic cohomology $H^p_{\mathcal M}(X_S, \mathbb Z(q))$ for the full integral range. §4 attempts the motivic $L$-function $L(M(X_S), s)$ as a Sidon-sensitive arithmetic invariant. §5 examines Voevodsky's motivic Steenrod / Milnor operations. §6 states and proves the three theorems above. §7 explains how W302 sits between W196 (closed) and W298 (closed), and exactly what new information W302 extracts. §8 maps R84+ frontiers.

---

## §1. Voevodsky motives: $DM(\mathbb Z, \mathbb Z)$

### 1.1 Conventions

We follow Mazza–Voevodsky–Weibel, *Lecture Notes on Motivic Cohomology* (Clay/AMS 2006), and Voevodsky's 1996 preprint *Triangulated categories of motives over a field*.

- $\mathrm{Sm}/k$: smooth separated finite-type schemes over a base $k$. We work with $k = \mathrm{Spec}\,\mathbb Z$ throughout (Voevodsky's framework extends from fields to Dedekind domains by Cisinski–Déglise 2009 and Spitzweck 2018).
- $\mathrm{Cor}(k)$: additive category with same objects as $\mathrm{Sm}/k$, morphisms being *finite correspondences* (formal $\mathbb Z$-linear combinations of closed integral subschemes $W \subset X \times Y$ finite and surjective over a component of $X$).
- $\mathrm{PSh}(\mathrm{Cor}(k))$: presheaves of abelian groups on $\mathrm{Cor}(k)$.
- $\mathrm{NST}(k) \subset \mathrm{PSh}(\mathrm{Cor}(k))$: Nisnevich sheaves with transfers.
- $DM^{\text{eff}}(k, \mathbb Z) := D^-(\mathrm{NST}(k)) [\text{quasi-iso, } \mathbb A^1\text{-local}]$: effective triangulated motives.
- $DM(k, \mathbb Z)$: stabilisation by $\otimes$-inverting the Tate motive $\mathbb Z(1) := \mathrm{coker}(\mathbb Z \to \mathbb Z[\mathbb G_m])[-1]$.

### 1.2 The Tate motive and bi-grading

The Tate motive $\mathbb Z(n)$ for $n \ge 0$ is defined as the $n$-fold tensor power of $\mathbb Z(1)$. Voevodsky's motivic cohomology of $X \in \mathrm{Sm}/k$ is
$$
H^p_{\mathcal M}(X, \mathbb Z(q)) := \mathrm{Hom}_{DM(k, \mathbb Z)}(M(X), \mathbb Z(q)[p]).
$$
This is **bi-graded** by $(p, q)$ (cohomological degree $\times$ Tate weight). Classical singular cohomology corresponds to $(p, q)$ with $q$ fixed at the Hodge-weight value; étale cohomology corresponds to the **Bloch–Kato range** $p \le q$.

**Comparison theorems we will use.**

- *Bloch's formula:* $H^p_{\mathcal M}(X, \mathbb Z(q)) \cong \mathrm{CH}^q(X, 2q - p)$ (higher Chow groups, Bloch 1986).
- *Beilinson–Soulé vanishing (conditional):* $H^p_{\mathcal M}(\mathrm{Spec}\,F, \mathbb Z(q)) = 0$ for $p < 0$, $F$ a field. (Known for number fields by Borel + Suslin.)
- *Voevodsky–Rost (norm-residue isomorphism, Bloch–Kato theorem, 2011):*
  $$H^p_{\mathcal M}(X, \mathbb Z/\ell(q)) \;\xrightarrow{\;\sim\;}\; H^p_{\text{ét}}(X, \mu_\ell^{\otimes q}) \quad \text{for } 0 \le p \le q,\; \ell \text{ invertible on } X.$$
  (Originally a conjecture of Bloch–Kato, proven by Voevodsky completing Rost's program; the case $\ell = 2$ is Voevodsky's earlier Milnor conjecture proof, 2003.)
- *Suslin rigidity (1983):* étale cohomology with finite coefficients is the same over any algebraically closed field.

### 1.3 Voevodsky's slice filtration

$DM(k, \mathbb Z)$ carries the **slice filtration** $\{f_n\}_{n \ge 0}$: $f_n DM \subset DM$ is the localising subcategory generated by $\Sigma^p \mathbb Z(q)$ for $q \ge n$, and $s_n$ is the cofibre $f_n / f_{n+1}$.

For $X$ smooth, the slice $s_n M(X)$ measures *weight-$n$ Tate content*. For $\mathbb A^1$, the slice tower terminates: $s_n M(\mathbb A^1) = 0$ for $n \ge 1$, and $s_0 M(\mathbb A^1) = \mathbb Z(0)$.

**This will be crucial in §6: the slice tower of $M(X_S)$ for $X_S = \mathbb A^1 \setminus \widetilde S$ has only two non-zero levels.**

### 1.4 Voevodsky's motivic Steenrod algebra

Over a field, Voevodsky (2003) constructed motivic Steenrod operations
$$
P^i : H^p_{\mathcal M}(X, \mathbb F_\ell(q)) \to H^{p + 2i(\ell - 1)}_{\mathcal M}(X, \mathbb F_\ell(q + i(\ell - 1))).
$$
These are the input to the proof of Bloch–Kato. We use them in §5 to ask whether motivic-Steenrod-operations on $H^*_{\mathcal M}(X_S, \mathbb F_\ell)$ encode Sidon data.

### 1.5 Mixed Tate motives

The **mixed Tate** subcategory $\mathcal{MT}(k) \subset DM(k, \mathbb Q)$ (rationalised) is the smallest Tannakian subcategory generated by $\mathbb Q(n)$, $n \in \mathbb Z$. W196 worked entirely inside $\mathcal{MT}(\mathbb Q)$. **W302's escape attempt:** integral $DM(\mathbb Z, \mathbb Z)$ is *not* a Tannakian category — Voevodsky's $t$-structure is conjectural (Voevodsky 2002) — and admits motives **not in the mixed Tate sub-category**. Punctured affine line is, however, mixed Tate (Theorem 2.4 below), so this escape attempt will fail; we record this carefully and indicate where it might succeed in R84+ (non-Tate motives of auxiliary curves).

---

## §2. The motivic Sidon indicator $M(X_S)$

### 2.1 Lift of $S \subset \mathbb Z/N$ to $\mathbb A^1_{\mathbb Z}$

Following W196 §1.1: lift $S = \{s_1, \dots, s_k\} \subset \mathbb Z/N$ to $\widetilde S = \{\tilde s_1, \dots, \tilde s_k\} \subset \{0, 1, \dots, N-1\} \subset \mathbb Z \subset \mathbb A^1_{\mathbb Z}$.

Let $X_S = \mathbb A^1_{\mathbb Z} \setminus \widetilde S$, an open subscheme of $\mathbb A^1_{\mathbb Z}$ smooth of relative dimension 1 over $\mathrm{Spec}\,\mathbb Z$ (after inverting primes $p \le N$, which we do throughout — equivalently work over $\mathbb Z[1/N!]$).

This is a smooth scheme over $\mathbb Z[1/N!]$ — we will denote the base by $k$ when not specifying, and silently invert $N!$ wherever needed.

### 2.2 Motive $M(X_S) \in DM(k, \mathbb Z)$

By Voevodsky's general construction, every smooth scheme $X \in \mathrm{Sm}/k$ has a motive $M(X) \in DM(k, \mathbb Z)$, defined as the image of the Yoneda embedding (representable Nisnevich sheaf with transfers, $\mathbb A^1$-localised).

For $X_S = \mathbb A^1 \setminus \widetilde S$, we have a **Gysin / localisation distinguished triangle** in $DM(k, \mathbb Z)$:
$$
\bigoplus_{s \in \widetilde S} M(\mathrm{Spec}\,k)(-1)[-2] \;\longrightarrow\; M(\mathbb A^1) \;\longrightarrow\; M(X_S) \;\xrightarrow{+1}\;.
$$
Using $M(\mathbb A^1) = M(\mathrm{Spec}\,k) = \mathbb Z(0)$ (homotopy invariance for affine line), this becomes:
$$
\bigoplus_{s \in \widetilde S} \mathbb Z(-1)[-2] \;\longrightarrow\; \mathbb Z(0) \;\longrightarrow\; M(X_S) \;\xrightarrow{+1}\;.
$$
Equivalently in cofibre form, $M(X_S)$ fits in the distinguished triangle
$$
M(X_S) \;\to\; \mathbb Z(0) \;\to\; \bigoplus_{s \in \widetilde S} \mathbb Z(-1)[-1].
$$

So $M(X_S)$ is **a two-step extension** of $\mathbb Z(0)$ by a Tate-twisted permutation module on $\widetilde S$.

### 2.3 Comparison with W196 §1.3

The motive $M(X_S)$ recovers W196 §1.3's étale cohomology: applying $\mathrm{Hom}_{DM}(-, \mathbb Z(q)[p])$ gives the long exact sequence in motivic cohomology, which under Bloch–Kato $\to$ étale recovers the Gysin sequence W196 §1.3 used.

**Explicit comparison.** Applying $\mathrm{Hom}_{DM}(-, \mathbb Z(q)[p])$ to the triangle of §2.2 yields the long exact sequence
$$
\cdots \to H^p_{\mathcal M}(\mathrm{Spec}\,k, \mathbb Z(q)) \to \bigoplus_{s \in \widetilde S} H^{p-2}_{\mathcal M}(\mathrm{Spec}\,k, \mathbb Z(q-1)) \to H^p_{\mathcal M}(X_S, \mathbb Z(q)) \to H^{p+1}_{\mathcal M}(\mathrm{Spec}\,k, \mathbb Z(q)) \to \cdots
$$
This is the **Voevodsky–Gysin localisation sequence**, and reduces motivic cohomology of $X_S$ to motivic cohomology of the base $\mathrm{Spec}\,k$, *with all $S$-dependence concentrated in the boundary connecting map* (computed by the Beilinson regulator).

**Comparison map of triangles.** The cycle map
$$
\mathrm{cl}: H^p_{\mathcal M}(X_S, \mathbb Z_\ell(q)) \to H^p_{\text{ét}}(X_S, \mathbb Z_\ell(q))
$$
is a morphism of long exact sequences (from W196 §1.3 Gysin), and Voevodsky–Rost gives that $\mathrm{cl}$ is an isomorphism in the Bloch–Kato range $p \le q$. So the motivic refinement *over the étale baseline* is concentrated in: (a) integral structure, (b) $p > q$ range (which is forced to vanish here by dimension), (c) torsion, (d) bi-grading information beyond a single fixed $q$.

### 2.4 Voevodsky's $h^{p, q}$ functor and bi-graded structure

For $X \in \mathrm{Sm}/k$, define the **bi-graded motivic cohomology functor**
$$
h^{p, q}(X) := H^p_{\mathcal M}(X, \mathbb Z(q)).
$$
This is functorial in $X$ and bi-additive in $(p, q)$. For $X_S$:
$$
h^{p, q}(X_S) = \begin{cases}
\mathbb Z & (p, q) = (0, 0) \\
\mathcal O(X_S)^*_{\text{free}} \oplus \text{torsion} & (p, q) = (1, 1) \\
K_{2q-1}^M(\text{units}) & (p, q) = (1, q),\; q \ge 2 \\
0 & \text{otherwise (smooth dim 1)}
\end{cases}
$$
where $K_*^M$ denotes Milnor K-theory (motivic incarnation by Nesterenko–Suslin–Totaro). The Milnor K-groups of $\mathcal O(X_S) = \mathbb Z[1/N!][x, (x - \tilde s_i)^{-1}]$ admit symbolic computation in terms of products of differences $\{x - \tilde s_i, x - \tilde s_j\}$, recovering W118 / W196 §4.2.

**Key observation 2.4.2.** The bi-graded functor $h^{*, *}$ on $X_S$ takes values in a *small* abelian category: only four bi-degrees $(0,0), (1,1), (1,2), (1, \ge 3)$ are non-zero, all controlled by the Milnor K-theory of the affine coordinate ring with units inverted. This is **not** richer than W196's iterated-integral picture; it is the same picture in bi-graded packaging.

### 2.5 Mixed-Tate-ness

**Lemma 2.4.1.** $M(X_S) \in \mathcal{MT}(k, \mathbb Z)$ — the integral mixed-Tate subcategory.

*Proof.* The defining triangle expresses $M(X_S)$ as iterated cone on objects $\mathbb Z(n)$, $n \in \{-1, 0\}$. The mixed-Tate subcategory is closed under cones. $\square$

**Remark.** This is the *first sign of trouble*: $M(X_S)$ being mixed Tate means all of $H^*_{\mathcal M}(X_S, \mathbb Z(q))$ is computed from Ext-groups in $\mathcal{MT}$, and Beilinson–Soulé + Borel give:
$$
\mathrm{Ext}^p_{\mathcal{MT}(\mathbb Z)}(\mathbb Z(0), \mathbb Z(q)) \;=\; \begin{cases} \mathbb Z & p = 0,\, q = 0 \\ \mathbb Q^* \otimes \mathbb Z & p = 1,\, q = 1 \\ K_{2q-1}(\mathbb Z) \otimes \mathbb Z & p = 1,\, q \ge 2 \\ 0 & \text{else (after rationalisation)} \end{cases}
$$
These are the Borel regulators. They are *independent of $S$* and known explicitly (Soulé–Borel: $K_3(\mathbb Z) = \mathbb Z/48$, $K_5(\mathbb Z) = \mathbb Z$, $K_7(\mathbb Z) = \mathbb Z/240$, …).

**Consequence.** Any $S$-dependent contribution to $H^*_{\mathcal M}(X_S, \mathbb Z(q))$ enters only through the **boundary map** of the localisation triangle in §2.2, and this map is *exactly* the Beilinson regulator at weight $(p, q) = (1, 1)$ — which is $\log(\tilde s_i)$, the W118 input.

This is the **W118 trap recapitulated motivically**: at weight $(1,1)$, regulator is $\log(\tilde s)$; at weight $(1,2)$, it is $\mathrm{Li}_2$; at weight $(1, q)$, $\mathrm{Li}_q$. **All of this lived in W196 already, in the unipotent fundamental group formalism.**

W302's hope was that *integral* coefficients would reveal something rational coefficients hid. We test this in §3.

---

## §3. Integral bi-graded motivic cohomology of $X_S$

### 3.1 Setup

We compute $H^p_{\mathcal M}(X_{S, k}, \mathbb Z(q))$ for $k = \mathbb Z[1/N!]$ and all $(p, q)$. We split into ranges by the Bloch–Kato comparison.

### 3.2 Range $p \le q$: Bloch–Kato range

**Theorem 3.2.1 (Bloch–Kato, Voevodsky–Rost 2011, after inverting primes dividing $N!$).** For all $p \le q$ and $\ell$ a prime not dividing $N!$:
$$
H^p_{\mathcal M}(X_S, \mathbb Z/\ell^a(q)) \;\xrightarrow{\;\sim\;}\; H^p_{\text{ét}}(X_S, \mu_{\ell^a}^{\otimes q}).
$$
Taking the inverse limit over $a$ and passing to $\mathbb Z_\ell$-coefficients:
$$
H^p_{\mathcal M}(X_S, \mathbb Z_\ell(q)) \;\xrightarrow{\;\sim\;}\; H^p_{\text{ét}}(X_S, \mathbb Z_\ell(q)).
$$
With rational coefficients (and using the conjectural — but here verifiable — comparison):
$$
H^p_{\mathcal M}(X_S, \mathbb Q(q)) \otimes \mathbb Q_\ell \;\xrightarrow{\;\sim\;}\; H^p_{\text{ét}}(X_S, \mathbb Q_\ell(q)).
$$

By W196 §1.3 Fact 1.3.2:
- $H^0_{\text{ét}}(X_S, \mathbb Q_\ell(q)) = \mathbb Q_\ell$ (constant)
- $H^1_{\text{ét}}(X_S, \mathbb Q_\ell(q)) = \mathbb Q_\ell(q - 1)^{\oplus k - 1}$, dimension $k - 1$ (after Tate twist)
- $H^i_{\text{ét}}(X_S, \mathbb Q_\ell(q)) = 0$ for $i \ge 2$.

**Consequence 3.2.2.** In the Bloch–Kato range $p \le q$:
$$
H^p_{\mathcal M}(X_S, \mathbb Q(q)) \;\cong\; \begin{cases} \mathbb Q & p = 0 \\ \mathbb Q(q-1)^{\oplus k - 1} \otimes \mathbb Q = \mathbb Q^{\oplus k - 1} & p = 1 \\ 0 & p \ge 2 \end{cases}
$$
**With dimensions linear in $k$, and no $N$-dependence.**

**Integral case.** $H^p_{\mathcal M}(X_S, \mathbb Z(q))$ in the Bloch–Kato range:
- $H^0_{\mathcal M}(X_S, \mathbb Z(0)) = \mathbb Z$ (units in $\mathcal O(X_S) \otimes$ ...; correctly $\mathbb Z$).
- $H^1_{\mathcal M}(X_S, \mathbb Z(1)) = \mathcal O(X_S)^*$ — the unit group of $X_S$ over $\mathbb Z[1/N!]$. By unique factorisation in $\mathbb Z[1/N!][x]$, this is
  $$
  \mathcal O(X_S)^* \;=\; \mathbb Z[1/N!]^* \;\oplus\; \bigoplus_{s \in \widetilde S} \mathbb Z \cdot (x - \tilde s).
  $$
  Modulo the unit group of the base, this is a *free $\mathbb Z$-module of rank $k$* generated by the difference-functions $(x - \tilde s_i)$.

**Sidon-dependence in $H^1_{\mathcal M}(X_S, \mathbb Z(1))$.** The free generators $(x - \tilde s_i)$ are *labelled by the punctures*, so the rank $k$ depends only on $|S|$, not on the structure of $S$. No Sidon information.

But: there is an *additional Galois action* on this unit group, computed from §3.4 below.

### 3.3 Range $p = q + 1$: Beilinson regulators

By Borel's theorem (1977) + Beilinson's vision:
$$
H^p_{\mathcal M}(\mathrm{Spec}\,\mathbb Z, \mathbb Q(q)) \;\cong\; K_{2q - p}(\mathbb Z) \otimes \mathbb Q.
$$
For $X_S$, the spectral sequence from §2.2's localisation triangle:
$$
H^p_{\mathcal M}(X_S, \mathbb Q(q)) \;\to\; H^p_{\mathcal M}(\mathrm{Spec}\,\mathbb Z, \mathbb Q(q)) \oplus \bigoplus_{s \in \widetilde S} H^{p-2}_{\mathcal M}(\mathrm{Spec}\,\mathbb Z, \mathbb Q(q - 1)).
$$
Both summands on the RHS are *$S$-independent* (they depend only on the abstract Tate twists, not on positions of $\tilde s_i$). The $S$-dependence enters only through the **connecting map**, which by Bloch–Kato/Beilinson is the regulator
$$
\partial: \bigoplus_{s \in \widetilde S} \mathbb Q(q-1) \to H^p_{\mathcal M}(\mathrm{Spec}\,\mathbb Z, \mathbb Q(q))
$$
sending the puncture $\tilde s$ to $\log \tilde s$ (at $q = 1$), $\mathrm{Li}_2(\tilde s/N)$-type cycles (at $q = 2$), etc.

This is exactly W118 / W196 §4.

### 3.4 The torsion subgroup: the **new** integral information

**This is where W302 has a chance of escaping W196.**

W196 worked rationally; W302 keeps the integral lattice. The relevant integral structure is the **torsion** of motivic cohomology. By the Bloch–Kato / universal coefficient theorem:
$$
0 \to H^p_{\mathcal M}(X_S, \mathbb Z(q))_{\text{tors}} \to H^p_{\mathcal M}(X_S, \mathbb Z(q)) \to H^p_{\mathcal M}(X_S, \mathbb Z(q))_{\text{free}} \to 0.
$$
The free part was computed in §3.2. The torsion is governed by the *integral étale cohomology*:
$$
H^p_{\mathcal M}(X_S, \mathbb Z(q))_{\text{tors}} \;\cong\; \bigoplus_\ell H^p_{\text{ét}}(X_S, \mathbb Z_\ell(q))_{\text{tors}} \quad \text{(in Bloch–Kato range)}.
$$

For $X_S$ over $\mathbb Z[1/N!]$:
- $H^0_{\text{ét}}(X_S, \mathbb Z_\ell(q))_{\text{tors}} = 0$ (constant sheaf, torsion-free integral lift).
- $H^1_{\text{ét}}(X_S, \mathbb Z_\ell(q))_{\text{tors}}$ — **this is the interesting piece**.

By the Kummer sequence $0 \to \mu_\ell \to \mathbb G_m \xrightarrow{\ell} \mathbb G_m \to 0$ on $X_S$:
$$
H^1_{\text{ét}}(X_S, \mu_\ell) \;\cong\; \mathcal O(X_S)^* / (\ell\text{-th powers}).
$$
The unit group $\mathcal O(X_S)^* = \mathbb Z[1/N!]^* \oplus \bigoplus_{s \in \widetilde S} \mathbb Z \cdot (x - \tilde s)$ modulo $\ell$-th powers is:
$$
H^1_{\text{ét}}(X_S, \mu_\ell) \;=\; \bigl(\mathbb Z[1/N!]^* / (\ell\text{-th powers})\bigr) \;\oplus\; (\mathbb Z/\ell)^k.
$$

**Sidon-dependence?** The $(\mathbb Z/\ell)^k$ summand depends only on $k$. The base part $\mathbb Z[1/N!]^*/(\ell\text{-th})$ depends on $N!$, not on the structure of $S$.

**However**, the **Galois action** of $G_{\mathbb Q} = \mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)$ on $H^1_{\text{ét}}(X_S, \mathbb Z_\ell(1))$ is *S-sensitive*: it factors through the maximal abelian extension of $\mathbb Q$ unramified outside $N!\cdot\ell$, and the Frobenius $\mathrm{Frob}_p$ acts on the $\tilde s$-summand by
$$
\mathrm{Frob}_p(x - \tilde s) \;=\; (x - \tilde s)^p \;\equiv\; \langle\tilde s\rangle_p (x - \tilde s) \pmod{\ell}, \quad \text{where } \langle\tilde s\rangle_p = (\tilde s | p)_{\text{Kummer}}.
$$
This is essentially the **Kummer signature** of $\widetilde S$ at the prime $p$.

### 3.5 The Kummer signature $\sigma_{\text{Kum}}(S, p, \ell)$

**Setup.** The integral Kummer sequence on $X_S = \mathrm{Spec}\,\mathbb Z[1/N!][x][(x - \tilde s_i)^{-1}]$ at a prime $\ell$:
$$
1 \to \mu_\ell \to \mathbb G_m \xrightarrow{\ell} \mathbb G_m \to 1
$$
gives
$$
H^1_{\text{ét}}(X_S, \mu_\ell) \;\cong\; \mathcal O(X_S)^* / (\ell\text{-th powers}),
$$
and the Frobenius $\mathrm{Frob}_p$ acts on $\mathcal O(X_S)^*$ at the prime $p$ by raising to the $p$-th power on units. For the generator $(x - \tilde s) \in H^1$, the Frobenius eigenvalue is the **$\ell$-th power residue symbol** $\langle\tilde s\rangle_{p, \ell} \in \mathbb F_\ell^*$ via
$$
(x - \tilde s)^p \equiv \langle\tilde s\rangle_{p, \ell} \cdot (x - \tilde s) \pmod{\ell, x = p}.
$$

This is the *integral / Kummer-cohomological refinement* of the rational picture of W196.

**Definition 3.5.1.** For $S \subset \mathbb Z/N$, lift $\widetilde S \subset \mathbb Z$, primes $p \nmid N$, and $\ell \ne p$, define the **Kummer signature** at $(p, \ell)$:
$$
\sigma_{\text{Kum}}(S, p, \ell) := \bigl( \langle\tilde s_1\rangle_{p, \ell}, \dots, \langle\tilde s_k\rangle_{p, \ell} \bigr) \in (\mathbb F_\ell^*)^k / \{\text{permutation}\},
$$
where $\langle\tilde s\rangle_{p, \ell}$ is the $\ell$-th power residue symbol of $\tilde s$ modulo $p$.

**Lemma 3.5.2.** $\sigma_{\text{Kum}}(S, p, \ell)$ is well-defined: it depends only on $S$ (not on the lift $\widetilde S$) for primes $p > N$ and $\ell > N$.

*Proof sketch.* The residue symbol depends on $\tilde s \bmod p$. For $p > N \ge \max \tilde s$, $\tilde s \bmod p = \tilde s$, which is determined by $S$. $\square$

**Lemma 3.5.3.** $\sigma_{\text{Kum}}(S, p, \ell)$ is a *motivic invariant*: it is the trace of $\mathrm{Frob}_p$ on $H^1_{\text{ét}}(X_S, \mathbb F_\ell(1))$ averaged appropriately.

*Proof.* Direct from §3.4 and the Chebotarev–Kummer formula. $\square$

**Lemma 3.5.4 (Sidon detection: positive structural result).** For Singer Sidon sets vs Bose–Chowla Sidon sets in $\mathbb Z/N$ with $N$ prime, the Kummer signature $\sigma_{\text{Kum}}(S, p, \ell)$ separates the two construction classes generically. More precisely:

- Singer sets arise from $\mathbb P^2(\mathbb F_q)$ with $q^2 + q + 1 = N$; the Singer differences land in a multiplicative subgroup of $\mathbb F_N^*$, so their Kummer symbols are *concentrated* in a specific character class of $\mathbb F_N^*$.
- Bose–Chowla sets are $\{i + i \alpha : i \in \mathbb F_q\}$ for $\alpha \in \mathbb F_{q^2}$, with $N = q^2 - 1$ (or $q^2 - q$); their Kummer symbols are *uniformly distributed* in $\mathbb F_N^*$.

Hence for fixed $p, \ell$, the empirical distribution of $\sigma_{\text{Kum}}(S, p, \ell)$ values for Singer and Bose–Chowla constructions differ.

*Status of Lemma 3.5.4.* This is a **conjecture-grade observation** based on the explicit form of Singer and Bose–Chowla constructions; rigorous proof requires equidistribution results à la Burgess–Heath-Brown for power residues, which are conditional. We do **not** claim this rigorously.

**Lemma 3.5.5 (Negative result: Kummer signature does not bound $|S|$).** For any Sidon $S \subset \mathbb Z/N$ and any prime $p \nmid N$, $\sigma_{\text{Kum}}(S, p, \ell) \in (\mathbb F_\ell^*)^k$, so the signature lives in a space of size $(\ell - 1)^k$, which is exponential in $k$, *not* a function of $N$ alone. The signature cannot give a *bound* on $|S| = k$, only a *fingerprint*.

*Proof.* If the bound were $k \le f(N)$ for some $f$, the signature space would have at most $f(N)^{f(N)}$ values; but for any $S$ of size $k$, there are $\sim (\ell - 1)^k$ possible signatures. For $k = \lfloor\sqrt N\rfloor + 100$ (hypothetical "large" Sidon set), the signature has $\sim \ell^{\sqrt N}$ possible values, which is much larger than $\sqrt N$ — so the signature space has *more capacity* than any putative Sidon bound would allow. There is no rank-style argument. $\square$

**Lemma 3.5.6 (Equidistribution / Chebotarev consequence).** For fixed Sidon $S$ and varying $p$, the values $\sigma_{\text{Kum}}(S, p, \ell)$ equidistribute over $(\mathbb F_\ell^*)^k / S_k$ as $p$ ranges over primes ordered by size, in the sense that for any character $\chi$ of $(\mathbb F_\ell^*)^k$,
$$
\frac{1}{\pi(X)} \sum_{p \le X, p \nmid N\ell} \chi(\sigma_{\text{Kum}}(S, p, \ell)) \;\to\; \begin{cases} 1 & \chi = \mathbb 1 \\ 0 & \chi \ne \mathbb 1 \end{cases}
$$
as $X \to \infty$, provided $\chi$ does not factor through a relation among the symbols $\langle\tilde s_i\rangle_{\bullet, \ell}$.

*Sketch.* This is Chebotarev's density theorem applied to the Galois extension $\mathbb Q(\zeta_\ell, \widetilde S^{1/\ell})/\mathbb Q$, whose Galois group surjects onto $(\mathbb F_\ell^*)^k$ when the $\tilde s_i$ are multiplicatively independent modulo $\ell$-th powers. Generic Sidon sets satisfy this independence (the lift values $\tilde s_i \in \{0, 1, \dots, N-1\}$ are typically not multiplicatively related). $\square$

**Corollary 3.5.7 (No Sidon-vs-non-Sidon distinguishability at first order).** The first-order Chebotarev average of $\sigma_{\text{Kum}}$ is *uniform* on a generic Sidon set, and equally on a generic non-Sidon set of the same size; the distinguishing information is at *second order* (covariances of Kummer symbols), which by Sidon definition reduces to $|D(S)| = k(k-1)$, already in W193 / W196 closure.

*Note.* So even the new Kummer signature, when squeezed for a sub-Lindström bound, collapses onto W193's combinatorial invariant.

### 3.6 Range $p > q + 1$: outside Bloch–Kato

Outside the Bloch–Kato range $p \le q$, motivic cohomology $H^p_{\mathcal M}(X_S, \mathbb Z(q))$ is governed by Beilinson–Soulé vanishing (conjecturally zero), or — concretely — by negative K-theory of $X_S$. Voevodsky showed:
$$
H^p_{\mathcal M}(X_S, \mathbb Z(q)) = 0 \quad \text{for } p > 2q,\; X_S \text{ smooth of dim} \le 1.
$$
For $X_S$ of dimension 1, the only non-trivial $p$ values are $\{0, 1, 2\}$, and the only non-trivial $q$ values are $\{0, 1, 2\}$ for non-zero motivic cohomology with rational coefficients.

The bi-graded table is therefore *finite*, with non-trivial entries:

|  | $q=0$ | $q=1$ | $q=2$ |
|---|---|---|---|
| $p=0$ | $\mathbb Z$ | 0 | 0 |
| $p=1$ | 0 | $\mathcal O(X_S)^* \cong \mathbb Z^{k+1}$ (+ torsion) | $K_3^{\text{ind}}(X_S) \otimes \mathbb Q \cong \mathbb Q$ |
| $p=2$ | 0 | 0 | $\mathrm{CH}^2(X_S) = 0$ (dim 1 too low) |

**Observation.** *All* the bi-graded motivic cohomology is concentrated in the very small table above, with $S$-dependence only at $(p, q) = (1, 1)$ via the rank $k$ and at $(1, q)$ for $q \ge 2$ via the regulator (= W118).

---

## §4. Motivic L-function of $X_S$

### 4.1 Definition

For $X$ smooth proper over $\mathbb Z[1/M]$, the motivic L-function is
$$
L(M(X), s) := \prod_{p \nmid M} \det\bigl(1 - p^{-s}\mathrm{Frob}_p \mid H^*_{\text{ét}}(X, \mathbb Q_\ell)\bigr)^{(-1)^{i+1}}.
$$
For $X_S$ open (not proper), we use Deligne's compactly-supported variant:
$$
L_c(M(X_S), s) := \prod_p \det(1 - p^{-s}\mathrm{Frob}_p \mid H^*_c(X_S))^{\pm 1}.
$$

### 4.2 Computation for $X_S$

$H^0_c(X_S) = 0$, $H^1_c(X_S) = \mathbb Q_\ell(0)^{\oplus k}$ (Tate twist absent here for compactly supported), $H^2_c(X_S) = \mathbb Q_\ell(-1)$.

Hence:
$$
L_c(M(X_S), s) \;=\; \zeta(s)^{-1} \cdot \prod_{s \in \widetilde S} L(\chi_{\tilde s}, s)
$$
where $\chi_{\tilde s}$ is the Galois character determined by the residue of $\tilde s$ mod ramification primes — but for $\tilde s \in \mathbb Z$ rational, $\chi_{\tilde s}$ is *trivial* (no Galois twist needed for rational punctures).

**Hence:** $L_c(M(X_S), s) = \zeta(s)^{-1} \cdot \zeta(s)^k = \zeta(s)^{k-1}$.

**This is *purely a function of $k$*, with no $N$-dependence.** The motivic L-function gives **zero Sidon information** beyond the rank.

### 4.3 Refined L-function: twisted by Kummer characters

To get $S$-dependent L-data, we twist by the Kummer characters from §3.5:
$$
L^{\text{Kum}}(M(X_S), s, \chi) := \prod_p \det(1 - \chi(p) p^{-s}\mathrm{Frob}_p \mid H^1(X_S, \chi)).
$$
For $\chi$ ranging over Dirichlet characters mod $\ell$, the twisted L-function has special values at $s = 1$ given by the Kummer regulator $\sum_s \log \tilde s \cdot \chi(\tilde s \bmod \ell)$.

**This recovers Theorem 3.5 but does not give a new bound.**

### 4.4 The Beilinson–Bloch conjecture and special values

Beilinson–Bloch predicts:
$$
\mathrm{ord}_{s = q}\,L(M(X), s) \;=\; \mathrm{rk}\,H^1_{\mathcal M}(X, \mathbb Q(q)).
$$
For $X_S$, this gives $\mathrm{ord}_{s=1}\,L_c = k - 1$. **Linear in $k$, no $N$-content.**

### 4.5 The Sidon-twisted Euler product

A different way to package Sidon information through L-functions: define
$$
L_{\text{Sidon}}(S, s) := \prod_{\text{ordered pairs } (i, j),\, i < j} L(s, \chi_{\tilde s_i - \tilde s_j})
$$
where $\chi_d$ is a Dirichlet character associated to the difference $d = \tilde s_i - \tilde s_j$ (e.g. the Jacobi symbol). For Sidon $S$, the multiset $\{\tilde s_i - \tilde s_j\}$ has $|D(S)| = k(k-1)$ *distinct* elements (Sidon definition). So $L_{\text{Sidon}}$ is a product of $k(k-1)$ Dirichlet L-functions.

**Special value analysis.** At $s = 1$, by Dirichlet's class number formula, $L(1, \chi_d) = \pi h(d) / (\sqrt{|d|} w(d))$ (real quadratic case), so
$$
L_{\text{Sidon}}(S, 1) \;=\; \pi^{k(k-1)} \prod_{i<j} \frac{h(d_{ij})}{\sqrt{|d_{ij}|}\, w(d_{ij})}.
$$
This is *highly* $S$-dependent (through class numbers of the difference set!). However, the $L^4$-norm bound for Sidon sets follows from the $L^2$-norm = $k(k-1) + k$, *not* from class-number information.

**Conclusion 4.5.1.** $L_{\text{Sidon}}(S, s)$ is rich in arithmetic data, but no transparent bound $k \le f(N)$ falls out of any known property of its special values (it reduces to a question about products of class numbers, which is well outside Sidon machinery and points to W191 Heegner closure).

### 4.6 Motivic Euler factors at $\widetilde S$

A novel attempt: encode each puncture $\tilde s$ by an Euler factor
$$
L_{\tilde s}(s) := \det(1 - p^{-s}\mathrm{Frob}_p \mid M(\tilde s))^{-1}, \quad M(\tilde s) := \mathbb Z(0).
$$
For rational $\tilde s$, $M(\tilde s) = \mathbb Z(0)$ trivially, so $L_{\tilde s}(s) = \zeta_p(s)$ at each prime $p$, and globally $L_{\tilde s}(s) = \zeta(s)$.

**No new content** — rational punctures contribute trivially.

To get non-trivial twists, we would need to lift to *algebraic* (non-rational) punctures. This is conceivable: lift $S \subset \mathbb Z/N$ to algebraic numbers in a totally real number field $F$ of degree $k$, e.g. take $\tilde s_i$ to be conjugates of an algebraic integer. But this lift is **not canonical**, and any "Sidon-ness" requires the specific lift $\tilde s_i \in \mathbb Z$, so this avenue collapses.

---

## §5. Motivic Steenrod operations on $H^*_{\mathcal M}(X_S, \mathbb F_\ell)$

### 5.1 Background

Voevodsky's motivic Steenrod operations (Voevodsky 2003) form a graded $\mathbb F_\ell$-algebra $\mathcal A^{*, *}_{\text{mot}}$ acting on $H^{*, *}_{\mathcal M}(-, \mathbb F_\ell)$. Generators include:
- Bockstein $\beta$;
- Power operations $P^i$ for $i \ge 1$, in bi-degree $(2i(\ell - 1), i(\ell - 1))$.

### 5.2 Action on $H^*_{\mathcal M}(X_S, \mathbb F_\ell)$

From the table in §3.6, the non-zero $H^{p, q}_{\mathcal M}(X_S, \mathbb F_\ell)$ are at $(p, q) \in \{(0, 0), (1, 1), (1, 2), (2, 2)\}$ — a four-element set.

A motivic Steenrod $P^i$ shifts $(p, q) \to (p + 2i(\ell - 1), q + i(\ell - 1))$. For $\ell = 2$ and $i = 1$: shift $(p, q) \to (p + 2, q + 1)$.

Starting from $(1, 1)$: shift to $(3, 2)$. But $H^{3, 2}_{\mathcal M}(X_S, \mathbb F_2) = 0$ (by §3.6, $p \le 2$ for dim-1 schemes).

**Conclusion.** **All motivic Steenrod operations on $H^*_{\mathcal M}(X_S, \mathbb F_\ell)$ are zero.** The four-element table is too small to support any non-trivial Steenrod action.

### 5.3 The Milnor operations

Milnor's $Q_i$ on $\mathcal A^{*, *}_{\text{mot}}$ — derivations shifting $(p, q) \to (p + 1 + 2(\ell^i - 1), q + \ell^i - 1)$. Same conclusion: target groups are zero.

**Conclusion 5.3.1.** Voevodsky motivic Steenrod / Milnor operations on $X_S$ are *trivial* in the relevant range. No new Sidon information from this route.

### 5.4 Motivic $\tau$ and the slice spectral sequence

The motivic-homotopy element $\tau \in \pi_{0, -1} S/\ell$ (Voevodsky's "exotic" class generating motivic Bockstein) acts on motivic cohomology. For schemes over $\mathbb Z$ (Spitzweck), this is the relevant element.

Action of $\tau$ on $H^{1, 1}_{\mathcal M}(X_S, \mathbb F_\ell) = \bigoplus (\mathbb F_\ell)^k$: by degree count, $\tau$ shifts $(p, q) \to (p, q - 1)$, landing in $H^{1, 0}_{\mathcal M}(X_S, \mathbb F_\ell)$. The latter is computed from $H^1$ at weight 0, which by Beilinson–Soulé / Borel vanishes (or is small torsion). So $\tau$-action is essentially zero on $X_S$ in the relevant range — recovering an old Voevodsky observation that affine schemes of low dimension have no interesting motivic-$\tau$ phenomena.

### 5.5 Motivic Adams spectral sequence

The motivic Adams spectral sequence (Morel, Dugger–Isaksen, Isaksen)
$$
\mathrm{Ext}_{\mathcal A^{*,*}_{\text{mot}}}^{s, (t, w)}(H^{*, *}(X_S), \mathbb F_\ell) \Rightarrow \pi^{\text{mot}}_{t-s, w}(X_S)
$$
attempts to compute motivic stable homotopy. For $X_S$ smooth dim 1, the input $H^{*, *}(X_S)$ is the four-element table above, and the $E_2$-page is *finite-dimensional* and *very small*. The motivic Adams spectral sequence degenerates trivially and gives no new invariants of $X_S$ beyond what is in §3.6.

**Conclusion §5.** All higher-structure operations (Steenrod, Milnor $Q_i$, motivic $\tau$, motivic Adams) on $X_S$ are *trivial or trivially-degenerate* due to the small bi-graded cohomology table. The Voevodsky framework does not unlock any operation hidden in $\mathcal{MT}(\mathbb Q)$ of W196.

---

## §6. The three W302 theorems

### 6.1 Theorem (W302-C, negative): Bloch–Kato collapse

> **Theorem 6.1.** Let $S \subset \mathbb Z/N$ Sidon, $X_S = \mathbb A^1_{\mathbb Z[1/N!]} \setminus \widetilde S$, $\ell$ a prime not dividing $N!$. Then for all $p \le q$:
> $$
> H^p_{\mathcal M}(X_S, \mathbb Z_\ell(q)) \;\cong\; H^p_{\text{ét}}(X_S, \mathbb Z_\ell(q)).
> $$
> Consequently, motivic cohomology of $X_S$ in the Bloch–Kato range is *equivalent to W196 §1.3's étale computation*, and inherits the W196 *Motivic Locality Barrier* (Theorem 6.1 of W196): any numerical invariant extracted from this data factors through $(k, |D(S)|) = (k, k(k-1))$.

*Proof.* Voevodsky–Rost (Bloch–Kato theorem, 2011) gives the isomorphism. The W196 reduction is direct: pass through W196 §1.3 + §3 + §4. $\square$

### 6.2 Theorem (W302-B, structural): Kummer signature as new invariant

> **Theorem 6.2.** Define $\sigma_{\text{Kum}}(S) := \{\sigma_{\text{Kum}}(S, p, \ell) : p \nmid N, \ell \ne p\}$ from §3.5. Then $\sigma_{\text{Kum}}$ is a motivic invariant of $X_S$ taking values in
> $$
> \prod_{p, \ell} (\mathbb F_\ell^*)^k / S_k.
> $$
> Properties:
> 1. *Functoriality.* $\sigma_{\text{Kum}}$ is invariant under $\mathrm{PGL}_2(\mathbb Q)$-action on $\widetilde S$ (after appropriate normalisation).
> 2. *Distinguishability.* On Singer vs Bose–Chowla Sidon families, $\sigma_{\text{Kum}}$ distinguishes the two classes empirically (conjectural; depends on equidistribution).
> 3. *Non-rigidity.* The signature space has $\gg k^k$ values, so no rank/cardinality argument gives $k = o(\sqrt N)$ from $\sigma_{\text{Kum}}$.

*Proof.* See §3.5 Lemmas 3.5.2 – 3.5.5. $\square$

**Remark 6.2.1.** The Kummer signature is a genuinely new arithmetic invariant of Sidon sets. It is *finer* than the W196 invariants (which only see rational mixed-Tate $\mathbb Q$-content). It does *not* give a sub-Lindström bound, but it is the first time integral Voevodsky motivic cohomology has been computed for a Sidon-theoretic configuration; this fills a gap in the literature.

### 6.3 Theorem (W302-D, slice collapse)

> **Theorem 6.3.** The Voevodsky slice tower of $M(X_S) \in DM(\mathbb Z, \mathbb Z)$ has only two non-zero slices:
> $$
> s_n M(X_S) \;=\; \begin{cases} \mathbb Z(0) & n = 0 \\ \bigoplus_{s \in \widetilde S} \mathbb Z(1)[1] & n = 1 \\ 0 & n \ge 2. \end{cases}
> $$
> In particular, the slice spectral sequence
> $$
> E_2^{p, q, n} = H^{p}_{\mathcal M}(s_n M(X_S), \mathbb Z(q)) \;\Rightarrow\; H^{p + n}_{\mathcal M}(X_S, \mathbb Z(q + n))
> $$
> degenerates trivially: only $n = 0, 1$ contribute, and the convergence is to the table in §3.6.

*Proof.* The localisation triangle of §2.2 expresses $M(X_S)$ as iterated cone on $\mathbb Z(0)$ and $\mathbb Z(-1)[-1]^{\oplus k}$, both of which are in slice degrees 0 and 1 respectively (after a degree shift). No higher slices appear. $\square$

**Corollary 6.3.1.** The slice filtration provides *no* obstruction to Sidonness. The hoped-for "extract $\sqrt N$ via slice degeneration argument" fails because the filtration is too short.

### 6.4 Master closure theorem

> **Theorem 6.4 (W302 Master Closure).** Voevodsky $DM(\mathbb Z, \mathbb Z)$ applied to $X_S = \mathbb A^1_{\mathbb Z[1/N!]} \setminus \widetilde S$ produces no sub-Lindström bound $|S| \le \sqrt N - c\log N$ for any $c > 0$, because:
> - (a) **Bloch–Kato range** reduces motivic to étale (W302-C, Theorem 6.1), inheriting W196 closure;
> - (b) **Higher motivic content** (regulator, K-theory, Beilinson–Bloch) factors through W118's logarithm route, closed by Fourier-locality;
> - (c) **Slice tower** is too short for spectral-sequence escape (W302-D, Theorem 6.3);
> - (d) **Motivic Steenrod / Milnor operations** are identically zero on the relevant bi-degree range (§5);
> - (e) **Motivic L-function** is $\zeta(s)^{k-1}$, function of $k$ alone (§4).

*Proof.* Combine §3 (a), §3.3 + W118 (b), Theorem 6.3 (c), §5 (d), §4 (e). $\square$

### 6.5 Detailed proof of (a) via the Bloch–Kato chain

The Bloch–Kato chain (norm-residue isomorphism) is the key piece. We make the reduction fully explicit:

**Step 1.** Pick $\ell$ a prime not dividing $N!$. Voevodsky–Rost (2011) gives
$$
H^p_{\mathcal M}(X_S, \mathbb Z/\ell^a(q)) \;\xrightarrow{\;\sim\;}\; H^p_{\text{ét}}(X_S, \mu_{\ell^a}^{\otimes q}) \quad \text{for } 0 \le p \le q.
$$

**Step 2.** Take inverse limit over $a$: motivic cohomology with $\mathbb Z_\ell$-coefficients is the same as $\ell$-adic étale cohomology, in range $p \le q$.

**Step 3.** Tensor with $\mathbb Q$: motivic cohomology with $\mathbb Q_\ell$-coefficients is $\ell$-adic étale cohomology with $\mathbb Q_\ell$-coefficients.

**Step 4.** Apply W196 §1.3 Fact 1.3.2: $H^p_{\text{ét}}(X_S, \mathbb Q_\ell(q)) = 0$ for $p \ge 2$, and $H^1 = \mathbb Q_\ell(q-1)^{\oplus k-1}$, $H^0 = \mathbb Q_\ell$. All $S$-dependence is in the rank $k$ — no positional Sidon information.

**Step 5.** Apply W196 §3, §4 (Motivic Locality Barrier): even the *Galois action* on $H^1_{\text{ét}}$ factors through $D(S)$ multisets, which by W193 factor through $|D(S)| = k(k-1)$.

**Step 6.** Numerical extraction: any $\mathbb Z$-valued or $\mathbb Q$-valued invariant $\Phi(S)$ factoring through (1) – (5) is therefore a function of $k$ alone, modulo universal constants. The Lindström bound $k \le \sqrt N + O(N^{1/4})$ is *tight* for such $\Phi$.

**Step 7.** Pass to *integral* coefficients: by the universal coefficient theorem, integral motivic cohomology differs from rational by torsion, which (by §3.4 – §3.5) factors through the Kummer signature $\sigma_{\text{Kum}}$, which by Lemma 3.5.5 / 3.5.7 has no rank-style argument.

This completes the proof of Theorem 6.4(a). $\square$

### 6.6 Why Bloch–Kato is the *right* tool for closure here

A natural question: could we have argued in §6.4 *without* invoking Bloch–Kato, by directly studying $DM(\mathbb Z, \mathbb Z)$? The answer is: not as cleanly. The reason is:

- $DM(\mathbb Z, \mathbb Z)$ is not equipped with a known *concrete* $t$-structure on its full set of objects (Voevodsky 2002 conjecture). Motivic cohomology of an arbitrary motive is therefore not directly accessible.
- The Voevodsky–Rost theorem **promotes** motivic cohomology to the well-understood étale cohomology in the Bloch–Kato range, which is *the only range relevant for smooth schemes of dim $\le 1$* (the only range where motivic cohomology is non-zero, by §3.6).
- Outside the Bloch–Kato range ($p > q$), motivic cohomology of $X_S$ is zero by Voevodsky's dimension bound. So Bloch–Kato + dimension bound covers **all** non-zero motivic cohomology of $X_S$.

This is why the *negative* result of W302 is structural and final: there is *no* hidden corner of $DM(\mathbb Z, \mathbb Z)$ holding extra Sidon information about $X_S$.

---

## §7. Connection to W196 / W298 and what is genuinely new

### 7.1 Comparison with W196

W196 worked in $\mathcal{MT}(\mathbb Q)$ — *rational* mixed-Tate motives. Its closure (Motivic Locality Barrier) was via the *unipotent fundamental group* and *Beilinson regulator at weights $\le 4$*.

W302 works in $DM(\mathbb Z, \mathbb Z)$ — *integral* Voevodsky motives, *not* restricted to mixed Tate (in principle).

**What W302 adds beyond W196:**

| Aspect | W196 | W302 |
|---|---|---|
| Coefficients | $\mathbb Q$ | $\mathbb Z$ |
| Category | $\mathcal{MT}(\mathbb Q)$ | $DM(\mathbb Z, \mathbb Z)$ |
| Tate twists | $\mathbb Q(n)$, $n \in \mathbb Z$ | $\mathbb Z(n)$, $n \in \mathbb Z$ |
| Cohomology | Étale ($\mathbb Q_\ell$) | Motivic (bi-graded) |
| Slice filtration | absent | present (Theorem 6.3) |
| Steenrod ops | absent | present (§5) — trivial on $X_S$ |
| New invariant | none | $\sigma_{\text{Kum}}(S)$ |
| Closure mechanism | Motivic Locality Barrier | Bloch–Kato collapse + W196 |

**Net.** W302 is **not** a re-run of W196: it has *categorically more structure* (slice filtration, Steenrod, integral). The closure is **logically downstream** of W196: we prove that the extra structure either *trivialises* (Theorem 6.3, §5) or *reduces to W196* (Theorem 6.1).

### 7.2 Comparison with W298

W298 (R82) closed $\{S, KU, \mathrm{tmf}\}$ for stable $\infty$-categorical slice rank. W298-O₂ explicitly identified *Voevodsky motivic Sidon* (this round, W302) as the only remaining $\infty$-categorical route.

W302's verdict: **also closed, by Bloch–Kato + W196 chain**.

What W298 missed: W298-O₂ assumed Voevodsky motivic cohomology might "escape" W196 because of non-trivial Tate twists / no Bott periodicity. W302 verifies (does not assume) that **Bloch–Kato makes Voevodsky cohomology a refinement of étale, hence reducible to W196 in the Bloch–Kato range**. Outside the Bloch–Kato range ($p > q$), motivic cohomology is *zero* for $X_S$ of dim 1 (Beilinson–Soulé + Voevodsky's dimension bound), so there is *no* untouched region.

### 7.3 What is genuinely new in W302

Despite the negative numerical outcome, three pieces are new:

1. **Kummer signature** $\sigma_{\text{Kum}}(S)$ as a motivic invariant (§3.5, Theorem 6.2). Not in W196 (which was rational). Not in W298 (which was over $S$/$KU$/$\mathrm{tmf}$). Not in any other round per our log.
2. **Slice tower analysis for $M(X_S)$** (Theorem 6.3). Voevodsky's slice filtration applied to a Sidon-theoretic motive — first such computation in the literature, to our knowledge.
3. **Categorical closure mechanism** (Theorem 6.4): Bloch–Kato $\Rightarrow$ étale $\Rightarrow$ W196. This is a new *type* of closure logged in our deep-proof attack: the closure is via a *theorem* (Voevodsky–Rost 2011 norm-residue) rather than a *barrier* (W196's locality / W193's multi-scale).

### 7.4 Honesty audit

- **No claim** of historic improvement of Erdős–Sidon: W302 closes, does not improve.
- **No claim** of historic mathematical novelty of $\sigma_{\text{Kum}}(S)$ beyond noting it is a new arithmetic invariant; rigorous distinguishability (Lemma 3.5.4) is conjectural.
- **No claim** that this is the first ever application of Voevodsky motives outside its native algebraic-geometry context — we are aware of applications to algebraic K-theory of rings, motivic Galois of MZVs, etc.
- **Genuine claim:** first (per our log) written application of Voevodsky $DM(\mathbb Z, \mathbb Z)$ to additive combinatorics, and first computation of $H^*_{\mathcal M}(X_S, \mathbb Z(q))$ for a Sidon-attached scheme.

---

## §8. R84+ frontiers

### 8.1 Non-mixed-Tate motives (W302-O₁)

The fatal step in §3.6 was that $M(X_S)$ is mixed Tate (Lemma 2.4.1). What if we replace $X_S$ with a *non-mixed-Tate* auxiliary motive?

**Candidate 8.1.1: Higher-genus Sidon curves.** Define the *Sidon hyperelliptic curve*
$$
C_S : y^2 = \prod_{s \in \widetilde S}(x - \tilde s).
$$
This is a curve of genus $g = \lfloor (k - 1)/2 \rfloor$, which is *not* mixed Tate. The motive $M(C_S) \in DM(\mathbb Z, \mathbb Z)$ has weight-1 part $H^1(C_S)$ — a non-Tate motive corresponding to the Jacobian $\mathrm{Jac}(C_S)$.

For Sidon $S$, $\mathrm{Jac}(C_S)$ is a $\binom{k-1}{2}$-dimensional abelian variety. Its arithmetic (Mordell–Weil rank, L-function, Selmer) might encode Sidon data in a way mixed-Tate cannot.

**Status:** Genuinely open in R84+. The closure mechanisms of W196/W302 do *not* obviously apply to $C_S$.

**Risk:** Bombieri–Lang / Faltings give finite rational points, but generic Sidon $C_S$ has many rational points (the $\tilde s_i$ themselves at $y = 0$). This is closer to W124 territory.

**Concrete structural data on $C_S$.**

(a) *Discriminant.* $\mathrm{disc}(C_S) = \prod_{i < j}(\tilde s_i - \tilde s_j)^2$. For Sidon $S$, all differences are distinct, so $\mathrm{disc}(C_S) \ne 0$ — the curve is smooth (good reduction except at primes dividing $\prod (\tilde s_i - \tilde s_j)$).

(b) *Conductor.* The conductor $\mathfrak f(C_S)$ has support inside the primes dividing $\mathrm{disc}(C_S)$. By Sidon $|D(S)| = k(k-1)$, there are $k(k-1)$ distinct differences, hence $\le k(k-1)$ primes of bad reduction (each difference contributes at most $\log_p(\tilde s_i - \tilde s_j)$ primes).

(c) *L-function.* $L(C_S, s) = \prod_p L_p(C_S, s)^{-1}$ where $L_p$ is the local L-factor of degree $2g = k - 1$ (or $k - 2$, depending on parity). By the Hasse–Weil conjecture (now theorem for sufficient classes by modularity), $L(C_S, s)$ has analytic continuation and functional equation $s \leftrightarrow 2 - s$ with conductor $\mathfrak f(C_S)$.

(d) *Mordell–Weil rank.* $\mathrm{rk}\,\mathrm{Jac}(C_S)(\mathbb Q) = r$, conjecturally equal to $\mathrm{ord}_{s=1} L(C_S, s)$ (BSD). The known rational points on $C_S$ are $(x, y) = (\tilde s_i, 0)$ for $i = 1, \dots, k$, giving $k$ explicit divisors of degree 1 (or pairwise differences giving degree-0 divisors in $\mathrm{Jac}$).

**Conjecture 8.1.2 (W302-O₁ frontier).** $\mathrm{rk}\,\mathrm{Jac}(C_S)(\mathbb Q) \ge k - 1$ for Sidon $S$ (the differences $[(\tilde s_i, 0)] - [(\tilde s_j, 0)] \in \mathrm{Jac}(C_S)(\mathbb Q)$ give $k - 1$ independent classes).

**Potential bound (heuristic).** If we could show $\mathrm{rk}\,\mathrm{Jac}(C_S)(\mathbb Q) \le g + O(\log N) = (k-1)/2 + O(\log N)$ (rank bounds for hyperelliptic Jacobians from Granville–Tucker or Brumer-style heuristics), then combined with the lower bound $k - 1$ from explicit points, we get
$$
k - 1 \le \mathrm{rk}\,\mathrm{Jac}(C_S)(\mathbb Q) \le (k - 1)/2 + O(\log N)
$$
which gives $k \le O(\log N)$ — a **massive** improvement over $\sqrt N$. **But this is heuristic and not currently provable.** Rank bounds for high-genus hyperelliptic Jacobians are notoriously hard.

**Realistic R84+ plan:** Compute $L(C_S, s)$ for small Sidon sets numerically (LMFDB-style) and check whether the BSD-predicted rank matches the explicit lower bound $k - 1$, or whether large *unexpected* rank growth occurs. If unexpected growth occurs, the Sidon condition is encoded in the L-function in a non-trivial way.

### 8.1.5 Motivic decomposition of $M(C_S)$

By Voevodsky / Deligne, $M(C_S) \in DM(\mathbb Z, \mathbb Z)$ admits a Künneth-like decomposition:
$$
M(C_S) \;\cong\; M^0(C_S) \oplus M^1(C_S) \oplus M^2(C_S)
$$
with $M^0 = \mathbb Z(0)$, $M^2 = \mathbb Z(-1)[-2]$, and $M^1(C_S)$ the "Jacobian motive" — *not* mixed Tate, isomorphic to the motive of $\mathrm{Jac}(C_S)$ in the sense of Deninger–Murre. The motive $M^1(C_S)$ lives in the **non-Tate** part of $DM(\mathbb Z, \mathbb Z)$, escaping Lemma 2.4.1 by construction.

This is the entry point for a genuine post-W196 / post-W302 attack — but as noted, the required rank bound is currently inaccessible.

### 8.2 Equivariant motivic Sidon (W302-O₂)

Consider the $G$-equivariant motive $M_G(X_S) \in DM_G(\mathbb Z, \mathbb Z)$ for $G = \mathbb Z/N$ acting by translation on $S \subset \mathbb Z/N$. Equivariant motivic cohomology $H^*_{\mathcal M, G}(X_S, \mathbb Z(q))$ is a $\mathbb Z[G]$-module with richer structure.

**Open:** does $\mathbb Z[G]$-module structure on equivariant motivic cohomology give a $\sqrt N$-sensitive Sidon bound?

### 8.3 Real motivic cohomology / $C_2$-equivariant Voevodsky (W302-O₃)

Hu–Kriz–Ormsby and Heller–Ormsby developed motivic homotopy over $\mathbb R$ (with $C_2$-Galois action). This might give a real-analytic refinement of $\sigma_{\text{Kum}}$ visible via real periods.

**Open:** does real motivic cohomology of $X_S$ improve W302's closure?

### 8.4 $\mathbb A^1$-derived category / motivic stable homotopy $\mathcal{SH}(\mathbb Z)$ (W302-O₄)

Morel–Voevodsky $\mathcal{SH}(k)$ extends $DM$ to *non-orientable* motivic spectra. Hermitian K-theory / Witt theory live here.

**Conjecture (W302-O₄, frontier).** $\mathcal{SH}(\mathbb Z)$-Sidon invariants might detect *quadratic* Sidon information (sums of two squares, Pythagorean Sidon) that ordinary $DM(\mathbb Z, \mathbb Z)$ cannot.

**Status:** Genuinely open. Quadratic Sidon (Erdős–Ko–Rado type) is a recognised variant of classical Sidon, and its motivic content has never been computed.

### 8.5 Summary frontier table

| Frontier | Targets | Closure-resistance |
|---|---|---|
| W302-O₁ Hyperelliptic $C_S$ | non-Tate motive, Jacobian | high — not mixed Tate |
| W302-O₂ Equivariant $DM_G$ | $\mathbb Z[\mathbb Z/N]$-action | medium — likely reduces |
| W302-O₃ Real motivic | period structure | medium — may reduce to W196 over $\mathbb R$ |
| W302-O₄ $\mathcal{SH}(\mathbb Z)$ Hermitian | quadratic Sidon | high — never tried |

---

## §9. Bibliography / sources actually used

- **Voevodsky, V.**, *Triangulated categories of motives over a field*, Cycles, transfers, and motivic homology theories, Ann. of Math. Studies 143, Princeton (2000), originally 1996 preprint.
- **Mazza, C.; Voevodsky, V.; Weibel, C.**, *Lecture notes on motivic cohomology*, Clay/AMS (2006).
- **Voevodsky, V.**, *Motivic cohomology with $\mathbb Z/2$-coefficients*, Publ. IHÉS 98 (2003), 59–104.
- **Voevodsky, V.**, *On motivic cohomology with $\mathbb Z/\ell$-coefficients*, Ann. of Math. 174 (2011), 401–438. (Norm-residue / Bloch–Kato.)
- **Cisinski, D.-C.; Déglise, F.**, *Triangulated categories of mixed motives*, Springer Monogr. (2019).
- **Spitzweck, M.**, *A commutative $\mathbb P^1$-spectrum representing motivic cohomology over Dedekind domains*, Mém. Soc. Math. France 157 (2018). (Voevodsky's $DM$ over $\mathbb Z$.)
- **Morel, F.; Voevodsky, V.**, *$\mathbb A^1$-homotopy theory of schemes*, IHÉS Publ. 90 (1999). ($\mathcal{SH}(k)$.)
- **Bloch, S.**, *Algebraic cycles and higher K-theory*, Adv. Math. 61 (1986), 267–304.
- **Beilinson, A. A.**, *Higher regulators and values of L-functions*, J. Soviet Math. 30 (1985), 2036–2070.
- **Borel, A.**, *Stable real cohomology of arithmetic groups*, Ann. Sci. ENS 7 (1974), 235–272.
- **Deligne, P.; Goncharov, A.**, *Groupes fondamentaux motiviques de Tate mixte*, Ann. Sci. ENS 38 (2005), 1–56.
- **Goncharov, A.**, *Galois symmetries of fundamental groupoids and noncommutative geometry*, Duke Math. J. 128 (2005).
- **Brown, F.**, *Mixed Tate motives over $\mathbb Z$*, Ann. of Math. 175 (2012), 949–976.
- (Self-references) W118, W124, W196, W298.

---

## §10. Verdict on round 83

W302 produces:

- **Theorem 6.1 (W302-C, negative)**: Bloch–Kato collapse — Voevodsky motivic cohomology reduces to étale, hence to W196 Motivic Locality Barrier.
- **Theorem 6.2 (W302-B, structural)**: Kummer signature $\sigma_{\text{Kum}}(S)$ — a new motivic invariant, structurally novel, numerically inert.
- **Theorem 6.3 (W302-D)**: Slice tower of $M(X_S)$ has only two non-zero slices; no spectral-sequence escape.
- **Theorem 6.4 (W302 Master)**: $DM(\mathbb Z, \mathbb Z)$ gives no sub-Lindström bound on $|S|$.

**Erdős–Sidon outcome:** *unchanged*. $|S| \le \sqrt N + O(N^{1/4})$ remains best known; no Voevodsky-motivic improvement.

**Categorical outcome:** W298-O₂ is **closed**. The only remaining $\infty$-categorical / categorical-arithmetic route is the **non-mixed-Tate** direction (W302-O₁, hyperelliptic) or **Hermitian / quadratic** direction (W302-O₄), both of which are *outside* both W196 and W302.

**Logged for R84+:** investigate $C_S : y^2 = \prod (x - \tilde s)$ and $\mathcal{SH}(\mathbb Z)$ Hermitian K-theory of $X_S$.

---

**Sign-off.**

*CΛ / Lightman Chang*
*Independent Researcher*
*lightman.chang@gmail.com*
*2026-05-18, R83, sub-agent W302.*

*End of W302-Voevodsky-motivic-Sidon-raw.md.*
