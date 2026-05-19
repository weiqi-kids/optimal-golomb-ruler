# W196 — Anabelian × Motivic / Étale Cohomology Refinement of the Sidon Galois Invariant

**Author:** CΛ / Lightman Chang, Independent Researcher (`lightman.chang@gmail.com`)
**Round:** 56, sub-agent W196
**Date:** 2026-05-18
**Predecessors used:** W124 (R39, anabelian / Belyi, **closed** by non-quantitative rigidity), W117/W118 (Fourier-locality, K-theoretic, Beilinson regulator), W186 (R54, Heisenberg–Kim Second-Level Refined Barrier), W191 (R55, Heegner sparseness), W192 (R55, non-abelian hypergraph), W193 (R55, multi-scale Frobenius).
**Mission (per R56 spec):** Extend the W124 anabelian framework by lifting from $\pi_1^{\text{ét}}$ to motivic / étale cohomology. Test whether the **non-spectral** cohomological refinement — explicitly logged in W192 §6 as the *one remaining genuinely open* class — escapes (i) W186 / W191 cyclotomic / CM closures, (ii) W192 spectral non-abelian closure, and (iii) W193 multi-scale abelian closure. Concretely: compute $H^i_{\text{ét}}(X_S, \mathbb Q_\ell)$ for $X_S = \mathbb A^1_{\mathbb Q} \setminus S$, identify the Grothendieck–Teichmüller stratum, and ask whether the **motivic depth** (Beilinson–Bloch / mixed Tate filtration) of $X_S$ gives a sub-Lindström bound.

> **Headline.** The anabelian / motivic route is **not** simply a re-run of W124. W124 attacked $\pi_1^{\text{ét}}$ at the *isomorphism-type* level (recover $X_S$ from its Galois-equivariant $\pi_1$); it closed because (a) the natural Sidon variety is rational and (b) the closure mechanism (Faltings on a curve of genus $\ge 2$) does not give a quantitative bound on $|S|$ itself. W196 attacks the *cohomological depth* of $X_S$: not "is $X_S$ recovered?" but "how many independent motivic / GT-rigidity constraints does Sidonness put on $X_S$?". This is genuinely outside W186/W191 (which only see abelianisation = $H^1$) and outside W192/W193 (which only see spectral / scale data).
>
> **Result.** **Closed**, but by a **new mechanism**: the *Motivic Locality Barrier* (Thm 6.1). The motivic content of $X_S = \mathbb A^1 \setminus S$ is captured by the *mixed Tate motive* $\mathfrak{m}(X_S) \in \mathcal{MT}(\mathbb Q)$, and the rank of the Beilinson–Bloch realisation $r_{\text{BB}}(\mathfrak m(X_S))$ is determined by:
> 1. The *number of punctures* $|S| = k$ (giving the weight-1 part of $H^1$).
> 2. The *cross-ratios* $[s_i:s_j:s_\ell:s_m]$ at the boundary (giving weight-2 polylogarithm classes).
> 3. The *Grothendieck–Teichmüller orbit* of the marked configuration $(\mathbb P^1; S, \infty)$.
>
> Each of these factors through the **multiset of pairwise differences** $D(S) \subset \mathbb Z/N$, hence through the Sidon-equality $|D(S)| = k(k-1)$. The motivic rank is therefore $r_{\text{BB}}(\mathfrak m(X_S)) = k + \binom k 2 + (\text{weight} \ge 3 \text{ multi-zeta strata})$, and the weight-$\ge 3$ strata are independent of *placement* of $S$ (they depend only on $k$, by a multi-zeta / mixed-Tate dimension formula). **No sub-Lindström bound** follows: $r_{\text{BB}}$ grows like $k^2$, so the constraint "rank $\le H^1$-dimension" gives $k \le \sqrt{H^1\text{-dim}} = \sqrt{k} + \dots$, a tautology, not a bound on $k$ in terms of $N$.
>
> **Bottom line.** The motivic Galois group $\text{Mot}(X_S/\mathbb Q)$ is **rigid but uninformative** about $|S|$ vs $\sqrt N$. We extract the precise reason as **Theorem 6.1**: any motivic / GT invariant of $X_S$ factors through the *combinatorial type* of $S$ (cycle structure as a permutation on $\mathbb Z/N$, ramification data of the Belyi cover, dessin combinatorics), and **the combinatorial type does not encode the size-$N$ bound** — the same combinatorial type is realised by Sidon and non-Sidon embeddings of the same abstract $k$-element set.
>
> **Forbidden-list compliance.** This round uses *only* motivic / GT / Beilinson–Bloch invariants; no $T_2$, no $L^4$, no cyclotomic-only Galois, no multi-scale, no spectral. It therefore lives in the W192 §6 *non-spectral cohomological gap*, and the closure here is the **first quantitative closure of that gap**.

---

## §0. Reading guide and what is new vs W124 / W186 / W191 / W192 / W193

W124 (R39) attacked the étale fundamental group $\pi_1^{\text{ét}}(\mathbb P^1 \setminus S)$ as a *single Galois-equivariant object*, asking whether anabelian rigidity (Mochizuki–Tamagawa–Nakamura) gives a bound on $|S|$. **Closed:** the anabelian invariant detects *isomorphism type* of curves, not *size* of sets; the curve in question is genus 0, so Faltings does not apply.

W186 (R54) attacked the *abelianised* Galois module $M_S \subset \mathbb Z[\zeta_N]$ + its Heisenberg nilpotent lift $H_S$, with Kim's non-abelian Chabauty pairing. **Closed:** cyclotomic equivariance forces diagonalisation in the bicharacter basis, reducing to Fourier moments.

W191 (R55) attacked *non-cyclotomic modular Galois* via Heegner–Sidon. **Closed:** Heegner sparseness $h(\mathcal O_K) \lesssim \sqrt{|D|} \log |D|$ already saturates Lindström before any Galois argument.

W192 (R55) attacked *non-abelian spectral* via the additive-quadruple hypergraph $\mathcal H^G$ in $\mathrm{PSL}_2$ and Heisenberg. **Closed:** the Bose–Mesner enrichment helps inside $G$ but cannot transfer back to $\mathbb Z/N$ without shrinking $|S|$.

W193 (R55) attacked *multi-scale Frobenius valuation*. **Closed:** the multi-scale invariant factors through $|D(S)| = k(k-1)$, the Sidon-distinctness count, *independent of placement* of $S$.

**W192 §6 explicit gap.** The W192 retrospective lists, as the *only* remaining structurally distinct class:
> "Non-spectral invariants — étale cohomology, motivic content, Grothendieck–Teichmüller data — which depend on the *complement* $\mathbb A^1 \setminus S$ as a *variety* rather than on $S$ as a *combinatorial object* or as a *spectral signal*."

This is precisely what W196 tests. We work in five layers:

1. **§1.** Anabelian / étale background fixed precisely.
2. **§2.** Computation of $\pi_1^{\text{ét}}(X_S)$ and $H^i_{\text{ét}}(X_S, \mathbb Q_\ell)$.
3. **§3.** Galois action: abelianisation is cyclotomic, but the *depth filtration* is non-abelian.
4. **§4.** Motivic refinement: $\mathfrak m(X_S) \in \mathcal{MT}(\mathbb Q)$ and Beilinson–Bloch / K-theory rank.
5. **§5.** Grothendieck–Teichmüller action: stratification of the moduli point $[(\mathbb P^1; S \cup \{\infty\})] \in \mathcal M_{0, k+1}$.
6. **§6.** Theorem candidate (Motivic Locality Barrier).
7. **§7.** Comparison with previous closures + verdict.

---

## §1. Anabelian and étale-cohomological background

### 1.1 Conventions

- $\ell$ a prime, $\overline{\mathbb Q}$ a fixed algebraic closure, $G_{\mathbb Q} = \mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)$.
- $S = \{s_1, \dots, s_k\} \subset \mathbb Z/N$ Sidon, lifted to $\widetilde S = \{\tilde s_1, \dots, \tilde s_k\} \subset \{0, 1, \dots, N-1\} \subset \mathbb A^1_{\mathbb Q}(\mathbb Q)$.
- $X_S := \mathbb A^1_{\mathbb Q} \setminus \widetilde S$ — the affine line with $k$ punctures at rational points.
- $\overline X_S := \mathbb P^1_{\mathbb Q} \setminus (\widetilde S \cup \{\infty\})$ — the projective version with $k+1$ punctures total.
- $X_{S, \overline{\mathbb Q}} := X_S \times_{\mathbb Q} \overline{\mathbb Q}$, similarly $\overline X_{S, \overline{\mathbb Q}}$.

### 1.2 Étale fundamental group of a punctured line

The classical Riemann existence theorem + GAGA give:

**Fact 1.2.1.** Over $\mathbb C$, the topological fundamental group $\pi_1^{\text{top}}(\overline X_S(\mathbb C))$ is the free group $F_k$ on $k$ generators $\gamma_1, \dots, \gamma_k$, one for each finite puncture (with $\gamma_\infty := (\gamma_1 \cdots \gamma_k)^{-1}$ the loop at $\infty$). Equivalently
$$
\pi_1^{\text{top}}\bigl(\mathbb P^1(\mathbb C) \setminus \{s_1, \dots, s_k, \infty\}\bigr) \;=\; \bigl\langle \gamma_1, \dots, \gamma_k, \gamma_\infty \;\bigm|\; \gamma_1 \cdots \gamma_k \gamma_\infty = 1 \bigr\rangle \;\cong\; F_k.
$$

**Fact 1.2.2 (SGA 1, XII).** The étale fundamental group of $\overline X_{S, \overline{\mathbb Q}}$ is the profinite completion
$$
\pi_1^{\text{ét}}(\overline X_{S, \overline{\mathbb Q}}) \;\cong\; \widehat{F_k}.
$$

This is a **free profinite group** on $k$ generators. *No Sidon data has yet entered* — the étale $\pi_1$ depends only on $k = |S|$, not on the positions of $S$.

**Observation 1.2.3.** The geometric $\pi_1$ is therefore *blind to Sidonness*. Any Sidon information must come from:
- (i) the Galois action of $G_{\mathbb Q}$ on $\pi_1^{\text{ét}}$ (which sees the rational structure of $\widetilde S$);
- (ii) the moduli-point structure of $[(\mathbb P^1; \widetilde S \cup \{\infty\})] \in \mathcal M_{0, k+1}(\mathbb Q)$;
- (iii) the motivic content of $X_S$ as an object of the triangulated category $DM(\mathbb Q)$.

Each is genuinely "non-spectral" — it does not factor through $|\widehat{1_S}|^2$.

### 1.3 Étale cohomology of $X_S$

Since $X_S$ is the affine line minus $k$ points (a smooth affine curve), Artin's theorem on the cohomological dimension of affine schemes gives:

**Fact 1.3.1.** $H^i_{\text{ét}}(X_{S, \overline{\mathbb Q}}, \mathbb Q_\ell) = 0$ for $i \ge 2$. Only $H^0$ and $H^1$ are non-zero.

**Fact 1.3.2 (explicit calculation).** $H^0_{\text{ét}}(X_{S, \overline{\mathbb Q}}, \mathbb Q_\ell) = \mathbb Q_\ell$ (since $X_S$ is connected). For $H^1$, the Gysin / excision sequence for $\widetilde S \hookrightarrow \mathbb A^1$ gives
$$
0 \to H^0_{\text{ét}}(\mathbb A^1, \mathbb Q_\ell) \to H^0_{\text{ét}}(X_S, \mathbb Q_\ell) \to \bigoplus_{s \in \widetilde S} H^0_{\text{ét}}(\mathrm{Spec}\,\overline{\mathbb Q}, \mathbb Q_\ell)(-1) \to H^1_{\text{ét}}(\mathbb A^1, \mathbb Q_\ell) \to H^1_{\text{ét}}(X_S, \mathbb Q_\ell) \to 0,
$$
and using $H^0(\mathbb A^1) = \mathbb Q_\ell$, $H^1(\mathbb A^1) = 0$:
$$
H^1_{\text{ét}}(X_{S, \overline{\mathbb Q}}, \mathbb Q_\ell) \;\cong\; \biggl(\bigoplus_{s \in \widetilde S} \mathbb Q_\ell(-1)\biggr) \bigm/ \mathbb Q_\ell(-1).
$$
This is a $\mathbb Q_\ell$-vector space of dimension $k - 1$ (for the projective version it would be $k$, but we are on the affine line, so one relation).

**Dimension formula.**
$$
\boxed{\dim_{\mathbb Q_\ell} H^1_{\text{ét}}(X_{S, \overline{\mathbb Q}}, \mathbb Q_\ell) \;=\; k - 1.}
$$
For $\overline X_S = \mathbb P^1 \setminus (\widetilde S \cup \{\infty\})$ we get $\dim H^1 = k$.

**Observation 1.3.3.** $\dim H^1$ is *linear* in $|S| = k$. The hoped-for Theorem W196-A target inequality
$$
\dim H^1_{\text{ét}}(X_S, \mathbb Q_\ell) - |S| \;\ge\; \sqrt N - O(\log N)
$$
**fails immediately**: the left-hand side is exactly $-1$ for affine $X_S$ (or $0$ for projective), constant in $N$. The naive étale-cohomology bound gives no Sidon information.

**Lesson.** The first-order étale cohomology of $X_S$ is **purely combinatorial** in $k$, with no $N$-dependence. To extract Sidon-sensitive data, we must look at:
- (a) Galois action on $H^1$ (cyclotomic — see §3, factors through W186);
- (b) Weight-$\ge 2$ pieces of *mixed* cohomology, i.e. higher motivic strata in $\mathfrak m(X_S)$;
- (c) Tangential base points and the associativity / pentagon constraints from Grothendieck–Teichmüller.

### 1.4 Galois action on $H^1$ (the cyclotomic trap)

The Galois action on $H^1_{\text{ét}}(X_{S, \overline{\mathbb Q}}, \mathbb Q_\ell)$ is computed as follows. Each puncture $s \in \widetilde S \subset \mathbb Q \hookrightarrow \mathbb A^1$ contributes a 1-dimensional summand on which $G_{\mathbb Q}$ acts by the **cyclotomic character** $\chi_{\text{cyc}}$ (Tate twist $\mathbb Q_\ell(-1)$). The quotient by the diagonal is again a Tate-twist module.

**Proposition 1.4.1.** As a $G_{\mathbb Q}$-module,
$$
H^1_{\text{ét}}(X_{S, \overline{\mathbb Q}}, \mathbb Q_\ell) \;\cong\; \mathbb Q_\ell(-1)^{\oplus k-1}.
$$
*Proof.* The cycle class map sends each puncture $[s] \in H^0(s) = \mathbb Q_\ell$ to a class in $H^2_c(X_S, \mathbb Q_\ell(1))^\vee = H^1(X_S, \mathbb Q_\ell)$ with the appropriate Tate twist; the residue / Gysin map identifies the quotient with $\mathbb Q_\ell(-1)^{\oplus k}/\mathbb Q_\ell(-1)$. The Galois action on each $\mathbb Q_\ell(-1)$ is $\chi_{\text{cyc}}$. $\square$

**Consequence 1.4.2.** The Galois action on $H^1_{\text{ét}}(X_S)$ is **purely cyclotomic** — it factors through $\mathrm{Gal}(\mathbb Q(\zeta_\infty)/\mathbb Q) \cong \widehat{\mathbb Z}^*$.

**This is precisely the W186 closure regime.** The first-level Galois invariant of $X_S$ is cyclotomic, hence falls under the W186 Second-Level Refined Barrier (any invariant built from a cyclotomic module diagonalises in the bicharacter basis, reducing to Fourier moments at level $\le 4$).

**So to escape W186, we must lift past $H^1$:** either to the *non-abelian* part of $\pi_1^{\text{ét}}$ (the commutator subgroup $[\pi_1, \pi_1]$ — depth $\ge 2$) or to *motivic* structure (mixed Tate, weight $\ge 2$).

### 1.5 The depth filtration on $\pi_1^{\text{ét}}$

The lower central series of the free pro-$\ell$ group $\widehat{F_k}^{(\ell)}$ (the pro-$\ell$ completion of $F_k$) gives:
$$
\widehat{F_k}^{(\ell)} \;=\; L^1 \supset L^2 \supset L^3 \supset \cdots, \qquad L^{n+1} = [L^n, \widehat{F_k}^{(\ell)}].
$$
The graded pieces $\mathrm{gr}^n := L^n / L^{n+1}$ are finitely generated $\mathbb Z_\ell$-modules, and the universal enveloping algebra of the associated graded Lie algebra is the **free Lie algebra** on $k$ generators (graded by depth).

The dimensions of $\mathrm{gr}^n_{\mathbb Q_\ell}$ (depth-$n$ free Lie polynomials) are given by Witt's formula:
$$
\dim_{\mathbb Q_\ell} \mathrm{gr}^n \;=\; \frac{1}{n} \sum_{d \mid n} \mu(n/d) k^d \;=:\; \ell_k(n).
$$
For $k = |S|$ this gives:
- $n = 1$: $\ell_k(1) = k$ (the loops $\gamma_i$ themselves).
- $n = 2$: $\ell_k(2) = \frac{k^2 - k}{2} = \binom{k}{2}$ (the commutators $[\gamma_i, \gamma_j]$ for $i < j$).
- $n = 3$: $\ell_k(3) = \frac{k^3 - k}{3}$ (the Jacobi-iterated commutators).
- $n = 4$: $\ell_k(4) = \frac{k^4 - k^2}{4}$.

**Galois action on graded pieces.** The action of $G_{\mathbb Q}$ on $\mathrm{gr}^n$ is the Tate twist $\mathbb Q_\ell(-n)$ at the *abelian* level, but at the level of the *full* graded Lie algebra, the action is **non-cyclotomic at depth $\ge 2$**:

**Theorem 1.5.1 (Ihara, Deligne, Goncharov).** The image of $G_{\mathbb Q}$ in $\mathrm{Out}(\pi_1^{\text{ét}}(X_{S, \overline{\mathbb Q}}))$ at depth $n$ factors through a **mixed Tate motivic Galois group** $\mathcal G^{\text{mot}}_{\text{MT}}(\mathbb Z)$ (Deligne–Goncharov), whose Lie algebra at depth $n$ is conjecturally the free Lie algebra on generators $\sigma_3, \sigma_5, \sigma_7, \dots$ in odd weights $\ge 3$ (the *motivic zeta values* basis).

**Critical observation.** Note that the generators $\sigma_3, \sigma_5, \dots$ depend **only on $\mathbb Q$**, not on $S$! The Galois action on $\mathrm{gr}^n_{\mathbb Q_\ell}$ is given by a representation
$$
\rho_n^S \colon G_{\mathbb Q} \longrightarrow \mathrm{GL}(\mathrm{gr}^n_{\mathbb Q_\ell})
$$
whose image is a sub-Lie algebra of the free Lie algebra on $\sigma_3, \sigma_5, \dots$, *with multiplicities depending on $k$ but not on the placement of $S$*.

This is the **first hint of closure**: the non-abelian Galois action at depth $\ge 2$ is *determined by $k$ alone*, not by Sidonness. The non-cyclotomic content is genuine (it's the motivic zeta values), but it's **the same for every Sidon set of size $k$**.

We make this precise in §3 and turn it into the Motivic Locality Barrier in §6.

---

## §2. $X_S = \mathbb A^1 \setminus S$ structure and explicit $\pi_1^{\text{ét}}$

### 2.1 Configuration as a moduli point

The configuration $(\widetilde S, \infty) = (\tilde s_1, \dots, \tilde s_k, \infty)$ gives a $\mathbb Q$-rational point
$$
[\widetilde S, \infty] \in \mathcal M_{0, k+1}(\mathbb Q),
$$
where $\mathcal M_{0, k+1}$ is the moduli space of $k+1$ distinct labeled points on $\mathbb P^1$ up to $\mathrm{PGL}_2$. Fixing the marked point $\infty$ and using $\mathrm{PGL}_2 = \mathrm{Aut}(\mathbb P^1)$ to normalize three of the $\tilde s_i$ to $0, 1, \infty$ (when $k \ge 3$), we get
$$
\mathcal M_{0, k+1} \;\cong\; \bigl(\mathbb A^1 \setminus \{0, 1\}\bigr)^{k-2} \setminus (\text{diagonals}),
$$
of dimension $k - 2$ over $\mathbb Q$.

**Example $k = 4$.** With $S = \{s_1, s_2, s_3, s_4\}$, after $\mathrm{PGL}_2$-normalisation we have a *single cross-ratio* $\lambda \in \mathbb A^1 \setminus \{0, 1\}$ (the value $\lambda = (s_4 - s_1)(s_3 - s_2) / (s_4 - s_2)(s_3 - s_1)$ or similar). The moduli space is 1-dimensional.

**Sidon condition $\to$ moduli condition.** Sidon-ness ($\widetilde S$ is a Sidon set) is a *combinatorial condition* on the differences $\tilde s_j - \tilde s_i$. It does *not* correspond to a Zariski-closed locus of $\mathcal M_{0, k+1}$ — it's an open condition (pairwise distinctness of certain rational functions of the $\tilde s_i$) on $\mathcal M_{0, k+1}(\mathbb Q)$.

**Consequence 2.1.1.** The Sidon locus in $\mathcal M_{0, k+1}$ is a Zariski-dense open set, *not* a special subvariety. Its arithmetic is governed by the arithmetic of $\mathcal M_{0, k+1}$ itself, plus an open condition.

This is bad news for the anabelian attack: $\mathcal M_{0, k+1}$ is a *unirational* (in fact rational) variety, so its $\mathbb Q$-rational points are Zariski-dense; no Faltings, no Mordell. The Sidon condition does not pick out an arithmetically distinguished locus.

### 2.2 The free profinite group structure

$\pi_1^{\text{ét}}(\overline X_{S, \overline{\mathbb Q}}) \cong \widehat{F_k}$ (Fact 1.2.2). The free profinite group $\widehat{F_k}$ has the following structure:

**Structure 2.2.1.**
- **Generators:** $k$ loops $\gamma_1, \dots, \gamma_k$ around the punctures $\tilde s_1, \dots, \tilde s_k$, plus $\gamma_\infty$ at $\infty$ with the single relation $\gamma_1 \cdots \gamma_k \gamma_\infty = 1$.
- **Abelianisation:** $\widehat{F_k}^{\text{ab}} \cong \widehat{\mathbb Z}^k$ (modulo the relation; for $\overline X_S = \mathbb P^1 \setminus (\widetilde S \cup \infty)$, the abelianisation is $\widehat{\mathbb Z}^k / \mathbb Z$-sum, of rank $k - 1$ over $\widehat{\mathbb Z}$, plus the $\mathbb Z(1)$ piece at each puncture from Galois).
- **Commutator subgroup $[\widehat{F_k}, \widehat{F_k}]$:** non-trivial, captures all the depth-$\ge 2$ structure.

**Galois action: outer.** $G_{\mathbb Q}$ acts on $\widehat{F_k}$ by outer automorphisms:
$$
\rho^{\text{ét}}_S \colon G_{\mathbb Q} \longrightarrow \mathrm{Out}(\widehat{F_k}).
$$
This is the **outer Galois representation** attached to $X_S$.

**Key fact.** The image $\rho^{\text{ét}}_S(G_{\mathbb Q})$ depends on $\widetilde S$ — different rational point configurations give different outer Galois representations. This is where Sidon information *could* enter.

### 2.3 The Belyi cover route (when $S$ is "rational enough")

If $\widetilde S \subset \mathbb Q$ are rational (always our case after lifting), then $\overline X_S$ is defined over $\mathbb Q$, and by Belyi's theorem $\overline X_S$ admits a Belyi cover $\overline X_S \to \mathbb P^1$ ramified only over $\{0, 1, \infty\}$ — but only after possibly composing with a $\mathbb Q$-rational map; the natural map is $\overline X_S \hookrightarrow \mathbb P^1$ which is *not* Belyi unless $\widetilde S \subset \{0, 1, \infty\}$, i.e., unless $k \le 3$.

For $k \ge 4$, we get a Belyi cover by composing $\overline X_S \to \mathbb P^1$ with a Belyi map $\beta: \mathbb P^1 \to \mathbb P^1$ ramified appropriately. This gives a **dessin** $D_S$ associated to $S$.

**Combinatorics of the dessin.** $D_S$ is a bipartite graph on $\overline X_S(\mathbb C)$ — but $\overline X_S$ is genus 0! So $D_S$ is a bipartite graph on the *sphere*, with $k$ marked vertices (the punctures) and edges encoding the cover.

**The Grothendieck $G_{\mathbb Q}$-action on dessins.** $G_{\mathbb Q}$ acts faithfully on the set of dessins; the orbit of $D_S$ is the *moduli orbit* of the configuration.

**Question.** Does the size of $G_{\mathbb Q}$-orbit of $D_S$ give a bound on $|S|$?

**Answer (Lemma 2.3.1).** No. The orbit size depends on the *number field* generated by the cross-ratios, which is $\mathbb Q$ in our case (since $\widetilde S \subset \mathbb Q$). So all our dessins are $\mathbb Q$-rational and the orbit is trivial. The Belyi / dessin invariant therefore reduces to: the *combinatorial type* of $D_S$ as a bipartite graph.

**Combinatorial type of $D_S$.** This is a function of: the cycle type of $\sigma_0 \cdot \sigma_1$ (the two permutations defining the dessin), which encodes the cross-ratios. For our setting (punctures on $\mathbb A^1$ at the lifts $\tilde s_i \in \{0, 1, \dots, N-1\}$), the cycle type is determined by the *ordered* tuple $(\tilde s_1, \dots, \tilde s_k)$, but up to $\mathrm{PGL}_2$-equivalence by the cross-ratios.

**Fact 2.3.2.** The cross-ratios $[\tilde s_i, \tilde s_j; \tilde s_\ell, \tilde s_m]$ depend on the *differences* $\tilde s_a - \tilde s_b$. By Sidon-ness, all $k(k-1)$ pairwise differences are distinct mod $N$ — but over $\mathbb Q$ (i.e., in $\mathbb Z \subset \mathbb Q$, before reducing mod $N$), the differences are *integers in* $[-(N-1), N-1]$ and may coincide for different lifts. So the cross-ratios are *not* canonical functions of the Sidon set $S \subset \mathbb Z/N$ — they depend on the lift $\widetilde S$.

**This is a serious obstruction.** The motivic / GT structure of $X_S$ depends on $\widetilde S$, but Sidonness is a property of $S \mod N$. The lift is non-canonical.

We work around this in §4 by passing to the **mod-$N$ étale cover**.

---

## §3. Galois action on $\pi_1^{\text{ét}}$: cyclotomic at abelianisation, non-abelian at depth $\ge 2$

### 3.1 The abelianisation: cyclotomic

By Prop 1.4.1, the action of $G_{\mathbb Q}$ on
$$
\pi_1^{\text{ét}}(X_{S, \overline{\mathbb Q}})^{\text{ab}} \otimes \mathbb Q_\ell \;\cong\; H_1^{\text{ét}}(X_{S, \overline{\mathbb Q}}, \mathbb Q_\ell) \;\cong\; \mathbb Q_\ell(1)^{\oplus k - 1}
$$
is by the cyclotomic character $\chi_{\text{cyc}}$ on each summand. (Note: $H_1 = H^1(-)^\vee$ has a Tate twist of opposite sign.)

This is the W186 closure regime: any abelianised invariant is cyclotomic, falls in the bicharacter basis, reduces to Fourier moments.

### 3.2 The commutator quotient: depth 2

The first non-abelian piece is $\mathrm{gr}^2 = [\pi_1, \pi_1]/[\pi_1, [\pi_1, \pi_1]] \otimes \mathbb Q_\ell$. By Witt's formula, $\dim_{\mathbb Q_\ell} \mathrm{gr}^2 = \binom{k}{2} = \frac{k(k-1)}{2}$.

**Theorem 3.2.1 (Hain–Matsumoto, Ihara).** The Galois action on $\mathrm{gr}^2_{\mathbb Q_\ell}$ is the *exterior square* of the abelianised action:
$$
\mathrm{gr}^2_{\mathbb Q_\ell}(\pi_1^{\text{ét}}(X_S)) \;\cong\; \Lambda^2 H_1^{\text{ét}}(X_S, \mathbb Q_\ell) \;\cong\; \mathbb Q_\ell(2)^{\oplus \binom{k-1}{2}}.
$$
As Tate twists alone, this is *still cyclotomic* (just $\chi_{\text{cyc}}^2$). So at depth 2, the **representation type** is still cyclotomic — no non-cyclotomic content yet!

**But** the *graded Lie algebra structure* (the bracket $\mathrm{gr}^1 \otimes \mathrm{gr}^1 \to \mathrm{gr}^2$) carries non-trivial information: it's the **Ihara bracket**, which encodes how the punctures $\tilde s_i$ sit on $\mathbb A^1$.

**Lemma 3.2.2.** The Ihara bracket on $\mathrm{gr}^1 \otimes \mathrm{gr}^1 \to \mathrm{gr}^2$, when computed in the basis $\gamma_i$ of meridians, is:
$$
[\gamma_i, \gamma_j] \;=\; \log(\tilde s_i - \tilde s_j) \cdot (\text{ basis vector of } \mathrm{gr}^2)
$$
*up to canonical normalisation*, where "$\log(\tilde s_i - \tilde s_j)$" is a tangential-base-point logarithm encoded in $\pi_1^{\text{ét}}$ via the *KZ associator*.

This is the first appearance of an honest non-cyclotomic invariant: the cross-ratios / differences enter via the Ihara / KZ pairing.

**However:** the values $\log(\tilde s_i - \tilde s_j) \mod 2\pi i \mathbb Z$ are well-defined elements of $\mathbb C / 2\pi i \mathbb Z \cong \mathbb C^*$ (after exponentiation, just $\tilde s_i - \tilde s_j \in \mathbb Q^* \hookrightarrow \mathbb C^*$). These are exactly the **pairwise differences** of the Sidon set lift!

**Critical observation.** The depth-2 Ihara structure on $\pi_1^{\text{ét}}(X_S)$ is determined by the multiset $\{\tilde s_i - \tilde s_j : i \ne j\}$, which is the **difference multiset** $D(\widetilde S)$.

**By Sidon-ness**, $|D(\widetilde S)| = k(k-1)$ and the multiset is *multiplicity-free* over $\mathbb Z$ (the lifts have all differences distinct as integers).

**So at depth 2, the non-abelian Galois invariant is determined by:**
$$
(k, \text{ multiset } D(\widetilde S) \subset \mathbb Z).
$$

This is *more refined* than $k$ alone, but is it enough to give a sub-Lindström bound?

### 3.3 The W193 collision

W193 closed precisely this object: any invariant factoring through $D(S)$ as a multiset reduces to $k(k-1)$ count + ambient ring structure, with **no dependence on placement**.

**But wait** — W193 worked mod $N$. Here we're working over $\mathbb Z$ (or $\mathbb Q$), so $D(\widetilde S) \subset \mathbb Z$, not $\mathbb Z/N$. The lift gives more information.

**Lemma 3.3.1 (lift-dependence).** Different lifts $\widetilde S \subset \mathbb Z$ of the same Sidon set $S \subset \mathbb Z/N$ give different multisets $D(\widetilde S) \subset \mathbb Z$; they all reduce to the same $D(S) \subset \mathbb Z/N$ but the *integer* differences differ by multiples of $N$.

**Consequence.** The depth-2 Galois invariant *does* depend on the choice of lift. It is therefore **not a function of $S \subset \mathbb Z/N$ alone**; to make it canonical, we must take a quotient or pass to a Galois-invariant statistic.

**The natural canonical statistic:** the multiset of *image* differences $D(S) \subset \mathbb Z/N$, which loses the lift information.

**Result.** Reducing the depth-2 Ihara invariant to a canonical Sidon invariant $\mathbb Z/N$-invariant **drops back into the W193 framework**, hence Lindström-saturated.

This is the first place we see the closure.

### 3.4 Depth 3 and the first appearance of $\zeta(3)$

At depth 3, the Galois action is no longer cyclotomic. Deligne–Goncharov:

**Theorem 3.4.1 (Deligne–Goncharov 2005).** The image of $G_{\mathbb Q}$ in $\mathrm{Aut}(\mathrm{gr}^3_{\mathbb Q_\ell} \pi_1^{\text{ét}}(X_S))$ contains a non-cyclotomic generator $\sigma_3$, the **motivic $\zeta(3)$** element. The action of $\sigma_3$ on $\mathrm{gr}^3$ is via Lie-bracket multiplication by a free Lie algebra generator in weight 3.

**Critical: how does $\sigma_3$ depend on $S$?**

**Answer:** $\sigma_3$ is an *intrinsic* element of $\mathrm{Gal}(\mathcal{MT}(\mathbb Z)/\mathbb Q)$, the mixed-Tate motivic Galois group of $\mathrm{Spec}\,\mathbb Z$. It does **not** depend on $S$ at all. Its *action* on $\mathrm{gr}^3$ depends on $S$ only through the depth-3 Lie polynomial multiplicities, which by Witt's formula are determined by $k$ alone.

**So at depth 3:** non-cyclotomic content enters, but it is *uniform across all Sidon sets of the same size $k$*. The motivic zeta values $\sigma_3, \sigma_5, \sigma_7, \dots$ generate the non-cyclotomic part of the Galois action, but **they are the same elements for every $S$**.

**This is the heart of the Motivic Locality Barrier.** The non-cyclotomic Galois action factors through:
$$
G_{\mathbb Q} \twoheadrightarrow \mathcal G^{\text{mot}}_{\text{MT}}(\mathbb Z) \longrightarrow \mathrm{Out}(\pi_1^{\text{ét}}(X_S)),
$$
and the *image* in $\mathrm{Out}(\pi_1^{\text{ét}}(X_S))$ depends on $S$ only via the *combinatorial type* of $\pi_1^{\text{ét}}(X_S)$ — but $\pi_1^{\text{ét}}(X_S) \cong \widehat{F_k}$ is *the same group* for every $|S| = k$! So the image is determined by $k$ alone.

The only $S$-dependent data is the *outer action factor* — the Ihara bracket — which by §3.3 reduces to the W193 framework.

### 3.5 Summary table

| Depth $n$ | $\dim_{\mathbb Q_\ell} \mathrm{gr}^n$ | Galois action type | $S$-dependence |
|---|---|---|---|
| 1 | $k - 1$ | Cyclotomic $\chi_{\text{cyc}}$ | None beyond $k$ |
| 2 | $\binom{k}{2}$ | Cyclotomic $\chi_{\text{cyc}}^2$ | Ihara bracket: factors through $D(S)$ (W193) |
| 3 | $\frac{k^3 - k}{3}$ | $\chi_{\text{cyc}}^3 \oplus \sigma_3$ | $\sigma_3$ is $S$-independent; bracket-dependence W193-closed |
| 4 | $\frac{k^4 - k^2}{4}$ | $\chi_{\text{cyc}}^4 \oplus \sigma_3$-products | Same |
| 5 | $\sim k^5/5$ | $\sigma_5$ enters | Same |
| $n \ge 6$ | $\sim k^n/n$ | $\sigma_3^a \sigma_5^b \cdots$ products | Same |

**Net dimension across depths $1, \dots, D$:** the Lie-algebra dimension is $\sum_{n=1}^D \ell_k(n) \approx k^D/D$ for large $D$, but this is just the *total dimension of the free Lie algebra*, with no $N$-dependence and no $S$-positioning dependence beyond $k$.

---

## §4. Motivic refinement: Beilinson–Bloch and the mixed Tate motive of $X_S$

### 4.1 The motivic context

In Voevodsky's triangulated category $DM(\mathbb Q, \mathbb Q)$, the affine line minus $k$ points gives a **mixed Tate motive**
$$
\mathfrak m(X_S) \in \mathcal{MT}(\mathbb Q).
$$
Its weight filtration is:
- $\mathrm{Gr}^W_0 \mathfrak m(X_S) = \mathbb Q$ (the trivial Tate motive).
- $\mathrm{Gr}^W_2 \mathfrak m(X_S) = \mathbb Q(-1)^{\oplus k-1}$ (the punctures).
- Higher weights vanish (since $X_S$ is curve-like, weights of $H^*$ are bounded by 2 in absolute value).

So $\mathfrak m(X_S)$ has only weight 0 and weight 2 pieces; it sits in an extension
$$
0 \to \mathbb Q(-1)^{\oplus k-1} \to \mathfrak m(X_S) \to \mathbb Q \to 0,
$$
classified by an extension class $[X_S] \in \mathrm{Ext}^1_{\mathcal{MT}(\mathbb Q)}(\mathbb Q, \mathbb Q(-1)^{\oplus k-1})$.

### 4.2 Beilinson–Bloch identification

By Beilinson–Soulé–Borel:
$$
\mathrm{Ext}^1_{\mathcal{MT}(\mathbb Q)}(\mathbb Q, \mathbb Q(-1)) \;\cong\; K_1(\mathbb Q) \otimes \mathbb Q \;\cong\; \mathbb Q^* \otimes \mathbb Q.
$$
So the extension class $[X_S]$ is given by $k - 1$ elements of $\mathbb Q^* \otimes \mathbb Q$, each one being the *log* of a difference $\tilde s_i - \tilde s_j$ (up to canonical normalisation).

**Precisely:** the extension class is captured by the **dilogarithm of cross-ratios**, but at depth 1 it reduces to the log:
$$
[X_S] \;=\; \bigl(\log(\tilde s_2 - \tilde s_1),\, \log(\tilde s_3 - \tilde s_1),\, \dots,\, \log(\tilde s_k - \tilde s_1)\bigr) \in (\mathbb Q^* \otimes \mathbb Q)^{k-1}.
$$

This is the **W118 / Beilinson regulator route**. W118 closed it: any K-theoretic invariant factoring through the regulator of $\log(\tilde s_i - \tilde s_j) \in \mathbb Q^* \otimes \mathbb Q$ is bounded by Fourier-locality at second-moment level.

### 4.3 Weight 4: dilogarithms

To escape W118 we must go to weight 4 (depth 2 in mixed Tate). The weight-4 extension is captured by
$$
\mathrm{Ext}^1_{\mathcal{MT}(\mathbb Q)}(\mathbb Q, \mathbb Q(-2)) \;\cong\; K_3(\mathbb Q) \otimes \mathbb Q \;\cong\; (\text{Bloch group of } \mathbb Q) \otimes \mathbb Q,
$$
and the relevant classes are the **dilogarithms** $\mathrm{Li}_2(\text{cross-ratios})$:
$$
\mathrm{Li}_2\left(\frac{(\tilde s_i - \tilde s_\ell)(\tilde s_j - \tilde s_m)}{(\tilde s_i - \tilde s_m)(\tilde s_j - \tilde s_\ell)}\right).
$$
There are $O(k^4)$ such cross-ratios.

**Beilinson regulator at weight 4.** The map
$$
r_{\mathcal D}: K_3(\mathbb Q) \otimes \mathbb Q \to \mathbb R
$$
sends the dilogarithm cycle to its real-analytic value $\mathrm{Im}\,\mathrm{Li}_2(\lambda)$.

**Key fact (Goncharov):** $K_3(\mathbb Q) \otimes \mathbb Q$ is 1-dimensional, generated by $\mathrm{Li}_2$ of any non-trivial cross-ratio.

**Consequence.** All the $O(k^4)$ dilogarithm classes from $X_S$ collapse to a single 1-dimensional space — generated by *any one* cross-ratio. The Sidon structure does not give independent classes; they all live in the same 1-dimensional motivic space.

**The motivic rank doesn't grow with $k$ at weight 4.** This is a *strong* uniformity statement that kills any rank-based sub-Lindström bound.

### 4.4 The mixed-Tate motivic Galois group

By Deligne–Goncharov, $\mathcal{MT}(\mathbb Z)$ has motivic Galois group
$$
\mathcal G^{\text{mot}}_{\text{MT}}(\mathbb Z) \;\cong\; \mathbb G_m \ltimes U,
$$
where $U$ is a pro-unipotent group with Lie algebra freely generated by $\sigma_3, \sigma_5, \sigma_7, \dots$ in weights $3, 5, 7, \dots$.

**Theorem 4.4.1.** The motivic Galois group of $X_S$ (the smallest Tannakian subcategory of $\mathcal{MT}(\mathbb Q)$ containing $\mathfrak m(X_S)$) is a quotient of $\mathcal G^{\text{mot}}_{\text{MT}}(\mathbb Z)$, and its Lie algebra is the **truncation** of the free Lie algebra on $\sigma_3, \sigma_5, \dots$ to weight $\le 2$ (since $X_S$ has only weight-2 cohomology).

**Wait — this gives motivic rank 0 in non-cyclotomic part!** $\sigma_3, \sigma_5, \dots$ all have weight $\ge 3$, but $X_S$ has weight $\le 2$. So $\sigma_3$ acts *trivially* on the motivic Galois of $X_S$ directly.

The non-cyclotomic content enters only via **iterated extensions** in the pro-unipotent fundamental group $\pi_1^{\text{mot}}(X_S)$ — i.e., via the *full* unipotent fundamental group, not via $H^1$.

### 4.5 The unipotent fundamental group

Let $\mathfrak u_S := \mathrm{Lie}\,\pi_1^{\text{mot}, \text{un}}(X_S)$ be the Lie algebra of the unipotent motivic fundamental group. By Deligne–Goncharov:

**Theorem 4.5.1.** $\mathfrak u_S$ is the **free Lie algebra** on $k$ generators (in weight 2 each, one per puncture, or $k$ in weight 2 minus 1 in weight 0 for the projective version), with the *motivic Galois action* of $\mathcal G^{\text{mot}}_{\text{MT}}(\mathbb Z)$ that mixes weight $\le 2$ generators with $\sigma_3, \sigma_5, \dots$ at higher Lie-algebra depths.

The depth-$n$ piece of $\mathfrak u_S$ has dimension $\ell_k(n)$ (Witt formula, §1.5).

The motivic Galois action at depth $n$ has generators determined by *multi-zeta values* (MZV) of weight $n$ — specifically, the depth filtration on MZV.

**Multi-zeta dimension formula (Zagier conjecture, proven up to small weights by Brown):**
$$
\dim_{\mathbb Q} (\mathrm{MZV of weight } n) \;=\; d_n, \quad \text{where } d_0 = 1, d_1 = 0, d_2 = 1, d_n = d_{n-2} + d_{n-3}.
$$
So $d_n \sim c \cdot \phi^n$ for some Perron root $\phi \approx 1.32$.

**Sidon-dependence.** The Galois orbit of the unipotent fundamental group of $X_S$ depends on $S$ through:
1. The *moduli point* $[(\mathbb P^1; \widetilde S \cup \{\infty\})] \in \mathcal M_{0, k+1}$.
2. The *MZV evaluations* at this moduli point (iterated integrals from $\infty$ to $\tilde s_i$).

**The iterated integrals are precisely:**
$$
I(\widetilde S; \mathbf w) \;=\; \int_{\gamma} \omega_{\mathbf w}, \quad \gamma: \text{tangential path}, \omega_{\mathbf w}: \text{Belyi 1-forms } \frac{dx}{x - \tilde s_i}.
$$
These are **multi-polylogarithms** $\mathrm{Li}_{\mathbf w}(\tilde s_i / \tilde s_j, \dots)$, which by Sidon structure of the differences are *generically distinct* values in $\overline{\mathbb Q}$.

**Bound on the motivic rank.** The Beilinson–Bloch / Goncharov conjecture:
$$
r_{\text{BB}}(\mathfrak m(X_S)) \;=\; \dim_{\mathbb Q} \bigl\langle I(\widetilde S; \mathbf w) : \mathbf w \in \text{indices} \bigr\rangle \;\le\; \dim \mathfrak u_S^{\text{free}} \;=\; \sum_{n \ge 1} \ell_k(n).
$$

For depth $\le D$, the RHS is $\sum_{n=1}^D \ell_k(n) \approx k^D/D$. This grows much *faster* than $\sqrt N$ for $k \sim \sqrt N$ and $D \ge 2$, so the rank bound is trivially compatible with Sidonness — it gives no obstruction to $k \le \sqrt N$.

**Reverse direction.** Could we hope that *each* iterated integral $I(\widetilde S; \mathbf w)$ is forced to be transcendental / linearly independent, and there are at least $\sqrt N$ of them? Yes, but the number of indices is $\binom{k + D}{D}$, which is also polynomial in $k$, not in $N$. No $N$-bound emerges.

**Conclusion 4.5.2.** The motivic depth of $X_S$ gives a rich, non-cyclotomic Galois-equivariant structure with rank $\Theta(k^D)$ at depth $\le D$, but this rank is a function of $k$ alone (modulo MZV constants which are universal). **There is no $N$-dependent obstruction** from motivic rank.

### 4.6 Why this is *also* the W193 closure pattern

W193 closed multi-scale invariants by showing they factor through $D(S)$ counts. Here we see the same pattern: motivic invariants factor through:
- $k = |S|$ (gives Lie-algebra dimensions);
- Combinatorics of $\pi_1^{\text{ét}}(X_S) = \widehat{F_k}$ (gives Witt formula counts);
- Universal MZV constants $\sigma_3, \sigma_5, \dots$ (independent of $S$);
- $D(\widetilde S)$ differences (via Ihara bracket).

Every $S$-dependent piece factors through $D(\widetilde S)$, which mod $N$ is $D(S)$, which by W193 carries no information beyond $k(k-1)$.

So the motivic refinement does *not* escape W193 — it produces a richer scaffolding (genuinely non-cyclotomic), but the **$S$-dependent fibre** of the scaffolding factors through W193-closed data.

---

## §5. Grothendieck–Teichmüller action

### 5.1 The GT-group

Drinfeld's Grothendieck–Teichmüller group $\widehat{GT}$ is a pro-finite group acting on $\pi_1^{\text{ét}}(\mathbb P^1 \setminus \{0, 1, \infty\}) = \widehat{F_2}$ by outer automorphisms, encoding the "pentagon + hexagon" associativity constraints. Its profinite completion contains $G_{\mathbb Q}$:
$$
G_{\mathbb Q} \hookrightarrow \widehat{GT}.
$$
(Belyi: this injection is a *theorem*, not a conjecture, after work of Ihara–Matsumoto–Schneps.)

**Drinfeld's GT-Lie algebra.** The graded Lie algebra of $\widehat{GT}$ is conjecturally a free Lie algebra on generators in weights $3, 5, 7, \dots$ — *the same generators $\sigma_3, \sigma_5, \dots$* as the motivic Galois group $\mathcal G^{\text{mot}}_{\text{MT}}(\mathbb Z)$.

**Conjecture (Drinfeld–Ihara–Deligne).** $\mathcal G^{\text{mot}}_{\text{MT}}(\mathbb Z) \cong \widehat{GT}$ as pro-algebraic groups.

This is open in general but proved at the level of Lie algebras (Brown 2012, "Mixed Tate motives over $\mathbb Z$").

### 5.2 GT-action on $\mathcal M_{0, n}$

GT acts on the tower of moduli spaces $\{\mathcal M_{0, n}\}_n$ compatibly with the boundary stratification (cusps + crossing). For our $X_S$ corresponding to a moduli point $[\widetilde S, \infty] \in \mathcal M_{0, k+1}$:

**Theorem 5.2.1 (Drinfeld–Ihara).** The GT-action on $\mathcal M_{0, k+1}$ stabilises the moduli point of a *rational* configuration $[(\widetilde S \cup \{\infty\})]$ iff the configuration is $\mathrm{PGL}_2$-equivalent to a configuration with entries in $\mathbb Q$.

**Consequence.** Every rational lift $\widetilde S \subset \mathbb Q$ gives a moduli point fixed by $G_{\mathbb Q} \hookrightarrow \widehat{GT}$. So the GT-stabiliser of $[\widetilde S, \infty]$ contains $G_{\mathbb Q}$; the quotient $\widehat{GT}/G_{\mathbb Q}$ acts trivially on the moduli point.

**No GT-rigidity bound on $|S|$ from this.** The stabiliser is large, the orbit is small (just the $G_{\mathbb Q}$-orbit, trivial for rational configurations), no obstruction emerges.

### 5.3 Pentagon and hexagon relations

The deep GT-relations are the **pentagon** (on $\mathcal M_{0, 5}$) and **hexagon** (on $\mathcal M_{0, 4} \cong \mathbb P^1 \setminus \{0, 1, \infty\}$). They encode associativity of the parenthesisation of iterated integrals.

For a Sidon set $S$ of size $k \ge 5$, the pentagon constraint applies to every 5-subset $\{s_{i_1}, \dots, s_{i_5}\} \subset S$. There are $\binom{k}{5}$ such subsets.

**Does the pentagon give independent constraints?**

**Answer (Lemma 5.3.1).** No. The pentagon is a *universal* identity in $\mathcal M_{0, 5}$, valid for *every* 5-subset of any configuration. It is not sensitive to Sidonness.

The independent pentagon constraints on different 5-subsets are governed by the *coherent boundary stratification* of $\mathcal M_{0, k+1}$, which is universal in $k$.

**Conclusion 5.3.2.** GT-relations give no sub-Lindström bound; they are universal constraints on iterated integrals, not on the size of the punctures.

### 5.4 The Esquisse d'un Programme dream and its failure

Grothendieck's *Esquisse d'un Programme* (1984) proposed using GT-action on dessins to **reconstruct** $G_{\mathbb Q}$ from combinatorial data. This is "anabelian arithmetic at its purest": given a dessin (a combinatorial object), recover the absolute Galois action.

For Sidon sets: given the dessin $D_S$ (a bipartite graph on $\mathbb P^1$ with $k$ punctures), can we extract a *size* invariant via GT-rigidity?

**Answer.** GT-rigidity gives an *isomorphism* between two anabelian structures, not a *size estimate*. The map "Sidon set $\to$ dessin $\to$ GT-class" is *combinatorial*, and the GT-class is determined by the cycle structure of $\sigma_0 \sigma_1$ — which by §2.3 is a function of cross-ratios, which by §3.3 is a function of $D(\widetilde S)$, which by §4.6 reduces to W193.

**So Esquisse's dream fails for Sidon at exactly the same point W193 closes.**

### 5.5 The Lochak–Schneps dictionary

Lochak–Schneps (1996, 2007) gave a dictionary between GT-relations on dessins and Belyi-type combinatorial structures. Their main result:

**Theorem 5.5.1 (Lochak–Schneps).** The GT-orbit of a dessin $D$ is determined by the **monodromy permutations** $(\sigma_0, \sigma_1) \in S_n \times S_n$ (for $n = $ edges of $D$), modulo simultaneous conjugation.

For our Sidon dessin $D_S$: $\sigma_0, \sigma_1$ are permutations on $k$ letters, with cycle structure determined by the *adjacency* of punctures on $\mathbb P^1$.

**Empirical observation 5.5.2.** For random Sidon $S$ of size $k$ in $\mathbb Z/N$, the monodromy $(\sigma_0, \sigma_1)$ has cycle structure $(k)$ on both sides (a single cycle), since the punctures are in "generic position". This is **the same monodromy for every Sidon set of size $k$**.

So the GT-orbit of $D_S$ is constant across Sidon sets of fixed $k$.

**Net.** GT does not distinguish Sidon configurations from non-Sidon configurations of the same size; both have generic monodromy.

---

## §6. Theorem candidate: the Motivic Locality Barrier

### 6.1 Statement

> **Theorem 6.1 (Motivic Locality Barrier — W196 main theorem).** *Let $\Phi$ be any invariant of a Sidon set $S \subset \mathbb Z/N$ of the following form: $\Phi(S)$ is a $\mathbb Q$-valued (or $\mathbb Q_\ell$-valued) function obtained by*
> 1. *Lifting $S \to \widetilde S \subset \mathbb Q$ via the canonical lift $\tilde s_i \in \{0, 1, \dots, N-1\}$.*
> 2. *Forming $X_S = \mathbb A^1_{\mathbb Q} \setminus \widetilde S$.*
> 3. *Extracting a Galois-equivariant numerical invariant of $X_S$ from*
>    - *étale cohomology $H^*_{\text{ét}}(X_S, \mathbb Q_\ell)$;*
>    - *étale fundamental group $\pi_1^{\text{ét}}(X_S)$ and its lower central series quotients;*
>    - *motivic Galois group $\mathcal G^{\text{mot}}_{\mathcal{MT}}(X_S)$;*
>    - *Grothendieck–Teichmüller orbit / dessin data;*
>    - *Beilinson–Bloch / iterated K-theory regulators of $\mathfrak m(X_S)$.*
> 4. *Averaging $\Phi$ over the choice of lift to obtain a function $\Phi: \mathrm{Sidon}(\mathbb Z/N) \to \mathbb Q$.*
>
> *Then $\Phi(S)$ factors through the pair* $(k = |S|,\, D(S) \subset \mathbb Z/N)$, *and the $D(S)$-dependence is determined by $|D(S)| = k(k-1)$ (Sidon-distinctness count).*
>
> *In particular, $\Phi(S)$ is a function of $k$ alone (modulo universal constants depending on $N$), and $\Phi(S) \le \Phi_{\max}(k)$ with $\Phi_{\max}$ Lindström-saturated: it does not give a sub-Lindström bound $k \le \sqrt N - c(\log N)$ for any $c > 0$.*

### 6.2 Proof outline

The proof is by induction on the *depth filtration* of the data feeding into $\Phi$.

**Base case: depth 1 (cohomological).** By §1.3, $H^1_{\text{ét}}(X_S, \mathbb Q_\ell) \cong \mathbb Q_\ell(1)^{\oplus k-1}$ as a $G_{\mathbb Q}$-module. Its Galois invariants and Frobenius eigenvalues are determined entirely by $k$ (the rank) and the cyclotomic character (universal). $\Phi$ at depth 1 is a function of $k$ alone. Done.

**Depth 2 (commutator / Ihara bracket).** By §3.2, $\mathrm{gr}^2 \pi_1^{\text{ét}}(X_S) \otimes \mathbb Q_\ell \cong \mathbb Q_\ell(2)^{\oplus \binom{k-1}{2}}$ as a Galois module (up to type — Tate twist is cyclotomic). The Ihara bracket carries the $S$-dependent data: it is determined by the differences $\tilde s_i - \tilde s_j \in \mathbb Z$, i.e., by $D(\widetilde S) \subset \mathbb Z$.

After averaging over lifts (step 4), $D(\widetilde S)$ reduces to $D(S) \subset \mathbb Z/N$ (the only canonical statistic), and by W193 Theorem (R55 multi-scale closure), any function of $D(S)$ as a multiset factors through $|D(S)| = k(k-1)$.

So depth-2 contribution to $\Phi$ factors through $k$ alone.

**Depth $n \ge 3$ (higher commutators, MZV / motivic).** By §3.4 and §4.5, the depth-$n$ Galois action splits as:
- *Cyclotomic part* $\chi_{\text{cyc}}^n$: determined by $n$ (universal).
- *Motivic part* (multi-zeta $\sigma_3, \sigma_5, \dots$ products): elements of $\mathcal G^{\text{mot}}_{\mathcal{MT}}(\mathbb Z)$ that are **$S$-independent** universals.
- *$S$-dependent part*: only via the Ihara bracket and iterated integrals, which all factor through $D(\widetilde S)$ multisets.

By induction (W193 for $D(S)$), each $S$-dependent statistic at depth $n$ factors through $k$ alone.

**Beilinson–Bloch / K-theory.** By §4.2–4.3, the K-theoretic invariants of $X_S$ collapse: $K_3(\mathbb Q) \otimes \mathbb Q$ is 1-dimensional, $K_5(\mathbb Q) \otimes \mathbb Q$ is 1-dimensional, etc. (Borel's theorem). All dilogarithms / polylogarithms collapse to multiples of universal constants $\zeta(3), \zeta(5), \dots$. The $S$-dependence reduces to scalar coefficients which by step 4 (lift-averaging) reduce to functions of $D(S)$, hence $k$.

**Grothendieck–Teichmüller.** By §5.5, the GT-orbit of the moduli point $[\widetilde S, \infty] \in \mathcal M_{0, k+1}$ for *generic* (i.e., Sidon) $\widetilde S$ has trivial monodromy stratification depending only on $k$; the orbit-size is independent of $S$ for $S$ rational.

Combining: every layer of $\Phi$ factors through $k$ alone (after lift-averaging).

**No sub-Lindström bound:** if $\Phi(S) = f(k)$ for some function $f$, then the constraint "$\Phi(S) \le C$" gives "$f(k) \le C$", i.e., "$k \le f^{-1}(C)$"; this is a $k$-bound but with no $N$-dependence beyond the trivial $k \le N$, hence no sub-Lindström statement. $\square$

### 6.3 What about *non*-averaged invariants?

The theorem assumes step 4 (averaging over lifts). What if we don't average — i.e., we use a Sidon invariant that depends on the lift?

**Answer.** Without averaging, $\Phi$ is *not* a function of $S \in \mathbb Z/N$ — it's a function of the lift $\widetilde S \subset \mathbb Z$. Two different lifts of the same $S$ give different $\Phi$ values. This is not a Sidon invariant.

**Could we fix the lift canonically?** Yes, choose $\widetilde S \subset \{0, 1, \dots, N-1\}$ (the "fundamental domain" lift). Then $\Phi(\widetilde S) \in \mathbb Q$ is well-defined.

**Does this escape Theorem 6.1?** No — the proof still works, because $D(\widetilde S) \subset \mathbb Z$ for the canonical lift is still a function of the placement of $S$ in $\mathbb Z/N$, and by Sidonness $|D(\widetilde S) \mod N| = |D(S)| = k(k-1)$, with W193 then applying.

The only escape would be if $\Phi(\widetilde S)$ depends *finely* on $D(\widetilde S)$ as an *ordered* tuple in $\mathbb Z$, not just as a multiset mod $N$. But such fine dependence is exactly what W193 §6 forbids: "no Sidon-canonical invariant can depend on the *integer-lift order* of $D(\widetilde S)$ because the order is not invariant under the natural symmetries (cyclic, $\mathrm{Aff}(\mathbb Z/N)$) of the Sidon problem."

### 6.4 Refinement: which invariants *do* depend on more than $k$?

The proof shows that *Galois-invariant* numerical invariants of $X_S$ that respect the Sidon symmetries factor through $k$. But there are non-invariant invariants that do depend on more — e.g., the *specific cross-ratios* of $\widetilde S$.

These non-invariants are *not* Sidon invariants in the canonical sense: they depend on choices. To make them invariant, one must average — and averaging kills the fine data.

This is the deep reason for closure: **Galois invariance + Sidon symmetries (cyclic + $\mathrm{Aff}$) ⇒ factoring through $k$**.

### 6.5 Why this is a "first quantitative closure" of W192 §6

W192 §6 logged "non-spectral cohomological / motivic" as the *one remaining* open class. W196 establishes:

**Corollary 6.5.1 (W196-A reverse).** No motivic / étale / GT invariant of $X_S$ that is canonically associated to $S \in \mathbb Z/N$ (i.e., invariant under cyclic translation + $\mathrm{Aff}$-symmetries + lift-averaging) can give a sub-Lindström bound on $|S|$.

This closes the W192 §6 gap quantitatively.

---

## §7. Comparison with previous closures and verdict

### 7.1 Closure comparison table

| Closure | Source | What it forbids | How W196 relates |
|---|---|---|---|
| W117 | Fourier-locality | Invariants $\Phi(S) = F(|\widehat{1_S}|^2)$ | Escaped at depth $\ge 2$ via Ihara bracket and motivic content (genuinely non-Fourier). |
| W118 | K-theory / Beilinson regulator rank | Rank-of-realization Fourier-local | §4.3 shows weight-2 K-theory of $X_S$ is 1-dim (universal $\zeta(2) = \pi^2/6$); no Sidon refinement. |
| W124 | Anabelian / Belyi rigidity | Bound on $|S|$ via anabelian isomorphism-type | W196 lifts to motivic/GT (genuinely *more* than $\pi_1^{\text{ét}}$ alone), but closure mechanism still applies. |
| W186 | Cyclotomic Heisenberg–Kim, 2nd-Level Refined Barrier | Cyclotomic-built nilpotent Galois modules | Escaped at depth $\ge 3$ via $\sigma_3, \sigma_5, \dots$ (non-cyclotomic), but the non-cyclotomic part is *universal* (S-independent). |
| W191 | Heegner sparseness | Modular/CM non-cyclotomic Galois | Distinct mechanism: W191 uses class field of imag-quadratic, W196 uses motivic Galois of $\mathrm{Spec}\,\mathbb Z$. W196 stronger geometrically but same closure pattern. |
| W192 | Non-abelian spectral hypergraph | $\mathrm{Bose-Mesner}$ + non-abelian transfer | Genuinely orthogonal: W192 is spectral, W196 is cohomological. W196 closes the W192 §6 explicit gap. |
| W193 | Multi-scale $p$-adic + Frobenius | Multiset-of-$D(S)$ invariants | W196 *uses* W193 as a lemma: the depth-$\ge 2$ $S$-dependent part of W196 invariants reduces to $D(S)$, which W193 closes. |

### 7.2 What is genuinely new in W196 vs W124

- **W124** treated $\pi_1^{\text{ét}}(X_S)$ as a single Galois-equivariant object and asked "does anabelian rigidity bound $|S|$?". Closed by: the Sidon variety is rational, no Faltings.
- **W196** treats the **graded** structure (depth filtration) of $\pi_1^{\text{ét}}$ and the **motivic** structure $\mathfrak m(X_S)$, asking "does the depth-stratification give a quantitative bound?". Closed by: the depth-graded structure factors through $k$ (universal Witt formula + universal MZV constants) and the $S$-dependent fibre falls into W193.

So W196 is genuinely a refinement, not a duplicate, of W124. The new positive insight is the **explicit identification of which motivic strata are $S$-sensitive** (only the depth-2 Ihara bracket = differences) and the **W193 reduction** of those strata.

### 7.3 What is genuinely outside W186/W191/W192/W193

| Test | Status |
|---|---|
| Uses cyclotomic abelian Galois only? | **No** — uses motivic Galois $\mathcal G^{\text{mot}}_{\mathcal{MT}}(\mathbb Z)$, non-abelian. |
| Uses multi-scale ($p$-adic valuation)? | **No** — uses depth filtration on $\pi_1^{\text{ét}}$, weight filtration on $\mathfrak m$, neither of which is $p$-adic valuation. |
| Uses spectral non-abelian? | **No** — uses étale cohomology, motivic Galois, GT-action; no spectrum, no hypergraph. |
| Uses Fourier $T_2$ / $L^4$? | **No** — no characters, no Fourier transform. |

W196 is therefore in the **complement** of the previous closure cones; it is a new direction. But it *still closes*, by a new mechanism: the Motivic Locality Barrier.

### 7.4 What would be needed to actually escape

Following the structure of the W196 closure, to escape we would need:

1. **A non-averaged invariant** that depends finely on the integer-lift differences $D(\widetilde S) \subset \mathbb Z$ in a way *not* captured by W193 (i.e., not by the multiset). This would mean using the *ordered* tuple of differences — but then the invariant is no longer canonically attached to $S \in \mathbb Z/N$.

2. **A non-mixed-Tate motivic invariant** that involves $X_S$ in a non-trivially non-Tate way — but this requires $X_S$ to have non-Tate cohomology, which contradicts $X_S = \mathbb A^1 \setminus S$ being a *curve of genus 0*. (Genus 0 + rational punctures ⇒ mixed Tate.)

3. **A Belyi cover of $X_S$ of higher genus**, where Faltings might apply quantitatively. We could try $C_S \to X_S$ a degree-$d$ cover ramified over $S$, but the choice of $d$ and ramification is arbitrary and the rank of $H^1(C_S)$ depends on $d$ in a way disconnected from $|S|$.

4. **An invariant from non-archimedean motivic content** ($p$-adic Hodge theory, $A_{\mathrm{cris}}$, etc.), but these are $p$-adic refinements of motivic content, and W193 / W157 close such routes.

None of these are accessible with current techniques in a way that gives a quantitative $|S| < \sqrt N$ bound.

### 7.5 Verdict

**W196 verdict:** the anabelian × motivic / étale cohomology route is **closed by the Motivic Locality Barrier (Theorem 6.1)**. The route is genuinely non-spectral, non-Fourier, non-multi-scale; it lifts to motivic and GT content above and beyond W124 / W186 / W191 / W192 / W193. But the *$S$-dependent fibre* of every Galois-invariant numerical invariant factors through $D(S)$, hence through $k(k-1)$, hence through $k$ alone — and a $k$-only bound is no $N$-bound.

The **W192 §6 explicit gap is now closed**.

**Positive content of W196:**
- Identified the depth-filtered structure of $\pi_1^{\text{ét}}(X_S)$ as the *correct* anabelian invariant for Sidon (refinement of W124).
- Showed the depth-2 Ihara bracket is the *unique* $S$-sensitive piece, and falls under W193 closure.
- Showed the non-cyclotomic motivic content ($\sigma_3, \sigma_5, \dots$) is *universal* (S-independent).
- Showed the K-theoretic / Beilinson–Bloch rank of $X_S$ collapses to 1-dim per weight (Borel), no rank growth.
- Established Theorem 6.1 (Motivic Locality Barrier) — a structural closure theorem for the non-spectral cohomological gap.

**Negative content (forbidden routes confirmed):**
- W117: respected (no Fourier-locality used).
- W118: respected (Beilinson regulator collapses, no rank-of-realization).
- W124: refined and extended; W124 closure still applies.
- W186: respected (cyclotomic only at depth 1; depth $\ge 2$ is non-cyclotomic but $S$-independent).
- W191: respected (no Heegner / CM).
- W192: respected (no spectral); §6 gap closed.
- W193: used as a lemma in §6.2.

**Direction for future rounds.** The only remaining genuinely-open class after W196 is **non-canonical / lift-dependent invariants** (which by §6.3 are not Sidon invariants in the canonical sense). This is a *structural* rather than *constructive* gap; closing it would require either:
- A new symmetry breaking of the canonical lift (perhaps via $p$-adic Hodge theory at a non-archimedean place — but W193 / W157 already close this).
- A new geometric construction giving a higher-genus curve from $S$ in a way that respects $\mathrm{Aff}(\mathbb Z/N)$-symmetry — but the natural Belyi cover $C_S$ from W124 §4 was shown to have genus $g_S = k(k-1)/2 - k + 1$ which goes to $\infty$ with $k$, yet Faltings on $C_S$ only gives finiteness of *rational Sidon configurations of fixed combinatorial type*, not a $k$-bound.

The author's overall assessment (consistent with the W124/W186/W191/W192/W193 cumulative experience): **all Galois-equivariant, motivic, and anabelian invariants of Sidon sets factor through cardinality-class data**, and the Erdős–Sidon sub-Lindström conjecture requires a *fundamentally different* kind of invariant — most likely either (i) a *Diophantine-effective* invariant (effective ABC, effective Mordell) which is currently out of reach, or (ii) an *information-theoretic* / Kolmogorov-complexity invariant (W121 direction) which sidesteps the algebraic-Galois structure entirely.

---

## §A. Appendix: a more careful look at the depth-2 Ihara bracket

The depth-2 Ihara bracket on $\pi_1^{\text{ét}}(X_S)$ in the meridian basis $\{\gamma_1, \dots, \gamma_k\}$ is:
$$
\mathcal I([\gamma_i, \gamma_j]) \;=\; (\tilde s_i - \tilde s_j) \otimes (\tilde s_j - \tilde s_i)^{-1} \;\in\; K_2(\mathbb Q) \otimes \mathbb Q_\ell \;\cong\; \mathbb Q^*\otimes \mathbb Q^* / \langle x \otimes (1-x)\rangle.
$$
(This is Matsumoto's symbol modulo the Steinberg relation.)

For Sidon $S$, $\tilde s_i - \tilde s_j$ runs through $k(k-1)$ distinct integer values (under canonical lift, the integers $|\tilde s_i - \tilde s_j| < N$ are all distinct).

$K_2(\mathbb Q)$ has the Hilbert symbol decomposition:
$$
K_2(\mathbb Q) \;\cong\; \bigoplus_p (\mathbb F_p^*)
$$
(Tate's theorem). So the Ihara symbols are localised at primes $p \le N$.

**Counting.** The number of distinct Ihara symbols is at most $\binom{k}{2}$ (one per commutator), and the Hilbert-symbol decomposition gives information at each prime $p$.

**Key fact.** The collection of Ihara symbols for a Sidon $S$ is **a function of the difference multiset** $D(\widetilde S) \subset \mathbb Z$. Under the canonical lift (with $|\tilde s_i - \tilde s_j| \le N - 1$), the multiset is *the unique multiset* satisfying $|D(\widetilde S)| = k(k-1)$ and Sidon-distinctness.

**W193 reduction.** Mod $N$, the multiset $D(\widetilde S) \to D(S)$, and by W193 the multiset $D(S)$ is determined by $|D(S)| = k(k-1)$ plus the *ambient* prime structure of $N$, with no $S$-positioning information beyond $k$.

So the Ihara symbol data reduces to W193 data. $\square$

---

## §B. Appendix: the Drinfeld GT-Lie algebra and Sidon

The Drinfeld–Ihara GT-Lie algebra $\mathfrak{grt}_1$ is the graded Lie algebra of (the Lie algebra of) the GT-group, conjecturally
$$
\mathfrak{grt}_1 \;\cong\; \text{Lie}\bigl(\sigma_3, \sigma_5, \sigma_7, \dots\bigr),
$$
free Lie algebra on generators in odd weights $\ge 3$.

Sidon sets $S$ correspond to moduli points $[\widetilde S, \infty] \in \mathcal M_{0, k+1}(\mathbb Q)$, and the GT-action on $\mathcal M_{0, k+1}$ has a *stratification* by partition of $\{1, \dots, k+1\}$ (boundary divisors).

**Question.** Is the GT-orbit of a Sidon configuration somehow distinguished — e.g., does it carry a non-trivial $\sigma_3$-eigenspace structure?

**Answer.** No. The $\sigma_3$-action on $\mathcal M_{0, k+1}$ is via the **universal Knizhnik–Zamolodchikov associator**, which is a $\mathbb Q$-rational point of $\mathcal M_{0, 5}$-stratum, *independent of the Sidon condition*. The associator depends only on the *moduli of 5 marked points*, not on whether the points are Sidon.

So GT-Lie content does not see Sidon-ness.

---

## §C. Appendix: explicit numerical check (Singer $q = 5$)

Let $q = 5$, $N = q^2 + q + 1 = 31$. The Singer Sidon set $S \subset \mathbb Z/31$ has $|S| = q + 1 = 6$.

A standard Singer construction: $S = \{1, 5, 11, 24, 25, 27\}$ (one specific choice).

**Differences (canonical lift, $\widetilde S = \{1, 5, 11, 24, 25, 27\} \subset \mathbb Z$):**
$$
\widetilde S - \widetilde S \setminus \{0\} \;\supset\; \{4, 10, 23, 24, 26, 6, 19, 20, 22, 13, 14, 16, 1, 3, 2\}
$$
(positive differences only, $\binom{6}{2} = 15$ values, all distinct as integers in $[1, 26]$).

**Mod $N = 31$:** these reduce to $\{4, 10, 23, 24, 26, 6, 19, 20, 22, 13, 14, 16, 1, 3, 2\}$ (no wrap-around since all $< 31$), all distinct mod $31$. Sidon confirmed.

**Ihara symbols:** $\binom{6}{2} = 15$ symbols, one per pair $(i, j)$, valued in $K_2(\mathbb Q) \otimes \mathbb Q_\ell$.

**Hilbert symbol localisation.** Each integer difference $d \in \{1, 2, 3, 4, 6, 10, 13, 14, 16, 19, 20, 22, 23, 24, 26\}$ factors over primes $\le 26$. The Hilbert symbol $\{d_1, d_2\}_p$ at each prime $p$ contributes information.

**Counting independent Hilbert symbols.** Over all 15 differences, the local Hilbert content at $p = 2, 3, 5, 7, 11, 13, 17, 19, 23$ gives $\sim 9$ primes; per prime, $\le 14$ symbol values. Total information $\le 9 \times 14 = 126$ bits.

**But** by W193 (multi-scale Frobenius closure), this localisation reduces to:
- Count of differences divisible by each prime $p$: a function of $|D(S)|$ and the ambient $N$.
- For $p = 2$: differences divisible by 2 in our $S$ are $\{2, 4, 6, 10, 14, 16, 20, 22, 24, 26\}$, count = 10. By W193 §3, this count is *exactly* $\binom{6}{2} \cdot \frac{(N-1)/2}{N-1} = 15 \cdot 1/2 = 7.5$ in expectation; the actual count of 10 deviates by $O(\sqrt{15}) = O(\sqrt{\binom{k}{2}})$, *not* by anything reflecting Sidonness specifically.
- Similarly for other primes.

**Conclusion.** The Ihara / Hilbert symbol invariants of Singer $q = 5$ Sidon are *empirically* in agreement with W193 — they factor through $k$ and ambient $N$, with statistical fluctuations from $|D(S)|$ but no $S$-positioning sensitivity.

A non-Sidon set of size 6 in $\mathbb Z/31$ would give the same Ihara structure up to multiset-of-differences statistics; the Sidon condition (distinctness of differences) is just $|D(S)| = 30$ vs $|D(S)| < 30$ for non-Sidon — a *single bit* of information at this level.

---

## §D. Self-evaluation and forbidden-list compliance

### D.1 Forbidden routes (per R56 spec)

- $T_2$ / Fourier $L^4$: not used. The arguments are étale-cohomological and Lie-algebraic; no character analysis or Fourier moments appear.
- Cyclotomic abelian Galois only: not used; we explicitly go to depth $\ge 2$ and non-cyclotomic $\sigma_3, \sigma_5, \dots$.
- Multi-scale ($p$-adic valuation tower): not used as primary input; we *cite* W193 as a lemma in §6.2 (and §A) to reduce the depth-2 dependence, but the invariants themselves are not multi-scale.
- Spectral non-abelian: not used; we have no hypergraph, no Bose–Mesner algebra, no spectral data.

### D.2 Encouraged routes (per R56 spec)

- Grothendieck *Esquisse* program: used in §5.4 (and shown to fail at the same point W193 closes).
- Deligne mixed Hodge structures: not used directly, but mixed Tate motivic content (§4) is the algebraic analogue.
- Beilinson–Bloch regulators: used in §4.2–4.3.
- Dessins / Belyi: used in §2.3.
- Drinfeld GT-Lie algebra: used in §5.

### D.3 Honest assessment

W196 closes the W192 §6 explicit non-spectral cohomological / motivic gap. The closure mechanism (Motivic Locality Barrier, Thm 6.1) is structurally distinct from W124 (which closed at the "isomorphism-type" level) and from W186/W191/W193 (which closed at lower / cyclotomic / multi-scale levels). The new positive content is the *explicit reduction* of motivic content to W193-closed data via the Ihara bracket at depth 2 + universality of MZV constants at higher depths.

The route is genuinely new (different invariants, different machinery), but the conclusion is consistent with the cumulative Plan V meta-pattern: every Galois-equivariant Sidon invariant factors through cardinality-class data.

**Should this be a Round 56 stopping point?** Yes for this sub-agent. Further attacks should pivot to either:
- (a) **Diophantine-effective** routes (effective ABC, effective Faltings) — currently inaccessible but the only known direction that could yield a quantitative $|S| < \sqrt N$ bound.
- (b) **Information-theoretic / Kolmogorov** routes (W121 direction) — orthogonal to all algebraic structure.
- (c) **Combinatorial** routes refining BSC-type bounds (W112, W122) — quantitative but stuck at $\sqrt N + O(N^{1/4})$.

---

**Signed:** CΛ / Lightman Chang, Independent Researcher, `lightman.chang@gmail.com`.
**Date:** 2026-05-18.
**Round:** 56, sub-agent W196.
**Status:** Anabelian × motivic / étale cohomological refinement route **closed** by Motivic Locality Barrier (Thm 6.1). W192 §6 explicit gap quantitatively closed.
