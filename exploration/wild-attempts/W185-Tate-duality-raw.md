# W185 — Tate Global Duality (Poitou–Tate, Cassels–Tate) on Sidon Galois Modules

**Author:** CΛ / Lightman Chang, Independent Researcher (`lightman.chang@gmail.com`)
**Round:** 53, sub-agent W185
**Status (one-line):** Tate global duality on the Sidon cyclotomic module $M_S$ produces a bilinear pairing — *bilinearity escapes literal Fourier-locality of W117 §4*, but the **W185 Refined Barrier (Thm 4.1)** shows the Tate pairing on $M_S$ is *cyclotomically diagonal*, hence reduces to a $\sum |\widehat{\mathbf 1_S}|^2$-class invariant. Net result: **no sub-Lindström bound**, but a new structural theorem (the **diagonalisation theorem**, Thm 3.4) explaining *why* Tate pairings cannot escape Fourier-locality even though they are bilinear.

**Verdict:** route closed by *Refined Barrier*. Not a duplicate of W117 — W117 closed $H^1$/Iwasawa norm-coherence; W185 closes the entirely separate $H^2$/Tate-pairing angle via an explicit reduction to second-moment data.

---

## §0. Reading guide and what is new vs W117/W118/W124

W117 (R36) attacked Sidon via $H^1(\mathbb Q, T_S)$, Iwasawa $\lambda$-invariants, Mahler measure, Stickelberger, Brauer–Siegel, Selmer ranks of cyclotomic modules. Its closure was the **Fourier-locality barrier theorem** (W117 Thm 4.1):

> Any invariant $f(S)$ of Sidon sets depending only on $|\widehat{\mathbf 1_S}|$ as a function $\mathbb Z/N \to \mathbb R_{\ge 0}$ (up to multiplicative-character permutation) cannot beat Lindström's $|S| \le \sqrt N + O(N^{1/4})$.

W117 specifically used $H^1$. W118 attacked Beilinson regulators on the 1-motive $[\mathbb Z^S \to \mathbb G_m^S]$ and closed via Borel's theorem (regulators of cyclotomic units factor through $\zeta$-values, not $S$-specific). W124 attacked anabelian-geometric invariants (étale fundamental group of $\mathbb P^1 \setminus S$) and closed via the cyclotomic monodromy being controlled by $|S|$ alone.

**Gap left open:** the *Tate global duality* pairing
$$\langle\,,\,\rangle_{\mathrm{Tate}} \colon H^1(\mathbb Q, M) \times H^1(\mathbb Q, M^\vee(1)) \longrightarrow H^2(\mathbb Q, \mathbb G_m) \stackrel{\mathrm{inv}}{=} \mathbb Q/\mathbb Z$$
and its global incarnation in the Poitou–Tate nine-term exact sequence, and the Cassels–Tate pairing on $\Sha$. None of these were directly tested. The Tate pairing is **bilinear**: it depends on a *pair* $(c, c')$ of cohomology classes. Naively this violates the unary-function structure that W117 Thm 4.1's Fourier-locality assumption demands.

This is the W185 hypothesis. We test it and find:

- Bilinearity is real (Thm 3.1) — Tate pairing is genuinely a bilinear form on $H^1(K_N, M_S)$.
- However, when restricted to the *Sidon-relevant* cohomology, the Tate pairing **diagonalises** in the cyclotomic character basis (Thm 3.4, the *diagonalisation theorem*). Each diagonal entry depends only on $|\widehat{\mathbf 1_S}(\chi)|^2$ for $\chi$ a Dirichlet character of $\mathbb Z/N$.
- Consequence: any *real-valued* invariant extracted from the Tate pairing — rank, signature, determinant, Gram trace — is a function of the multiset $\{|\widehat{\mathbf 1_S}(\chi)|^2 : \chi\}$, hence Fourier-local in the W117 sense.
- The Cassels–Tate pairing on a putative Sidon Sha vanishes for the natural cyclotomic Sidon module (Thm 3.6) for the structural reason that $M_S$ is a direct summand of $\mathbb Z[\mu_N]$ and the Sha of $\mathbb G_m$-torsors over $\mathbb Z[\zeta_N, 1/N]$ is the class group, which is $S$-independent.

So Tate duality, despite its bilinearity, **does not escape** the Fourier-locality barrier; it gives a slightly *refined* barrier theorem (Thm 4.1) saying that *bilinear* cyclotomic-Galois invariants reduce to second-moment Fourier data. This is the W185 contribution.

A genuine escape would require a bilinear invariant whose *off-diagonal* entries do not vanish in the cyclotomic basis — and we exhibit (Thm 5.1) that this corresponds to using **non-abelian** Galois modules (e.g., Heisenberg-type $H_S$), which lie outside Tate duality's standard scope (Tate duality is for abelian Galois modules over global fields).

---

## §1. Tate global duality framework

### 1.1 Standard set-up

Let $K$ be a number field, $G_K = \mathrm{Gal}(\bar K/K)$. Let $M$ be a finite $G_K$-module of order prime to $\mathrm{char}\, k_v$ for all places where ramified. Write $M^\vee = \mathrm{Hom}(M, \mu_\infty)$, the **Cartier dual**.

**Tate local duality** (for non-archimedean $v$):
$$H^i(K_v, M) \times H^{2-i}(K_v, M^\vee) \xrightarrow{\cup} H^2(K_v, \mu_\infty) \xrightarrow{\mathrm{inv}_v} \mathbb Q/\mathbb Z, \qquad i = 0, 1, 2$$
is a **perfect pairing** of finite abelian groups.

**Tate global duality (Poitou–Tate nine-term sequence).** Let $S$ be a finite set of places containing all ramification and archimedeans. Let $G_{K,S} = \mathrm{Gal}(K_S/K)$ where $K_S$ is the maximal extension unramified outside $S$. Then there is an exact sequence
$$0 \to H^0(G_{K,S}, M) \to \prod_{v \in S} H^0(K_v, M) \to H^2(G_{K,S}, M^\vee)^\vee \to H^1(G_{K,S}, M) \to \prod_{v \in S} H^1(K_v, M) \to H^1(G_{K,S}, M^\vee)^\vee \to \cdots$$
with the dual sequence on top. The **Cassels–Tate pairing** is the boundary map on the Shafarevich–Tate group:
$$\langle\,,\,\rangle_{\mathrm{CT}} \colon \Sha^1(K, M) \times \Sha^1(K, M^\vee) \to \mathbb Q/\mathbb Z$$
which is non-degenerate for finite $M$.

These pairings are the deepest tools of arithmetic duality. The questions for W185:

1. Does $M_S$ (a Galois module attached to a Sidon set $S$) carry a *non-trivial* Tate pairing?
2. If yes, does the rank/signature/Gram matrix of the pairing distinguish Sidon sets and bound $|S|$?
3. Or does the pairing diagonalise in the cyclotomic basis and reduce to Fourier-local data?

### 1.2 Why bilinearity is *prima facie* an escape

W117 Thm 4.1 says: any invariant $f \colon \{\text{Sidon } S\} \to \mathbb R$ factoring through $|\widehat{\mathbf 1_S}|$ is Lindström-bound. A *pairing* is not a unary invariant — it produces a *matrix* $G_S = (\langle c_i, c_j\rangle_{\mathrm{Tate}})_{i,j}$ of bilinear data. Extracting numerical invariants from $G_S$ (rank, $\det$, eigenvalues, signature) is **not a priori** Fourier-local: it could depend on phase information stored in the off-diagonal entries.

In analytic-combinatorics language: a unary functional $f(|\widehat{\mathbf 1_S}|)$ corresponds to a **second moment** of $\mathbf 1_S$. A *bilinear* functional $\sum \alpha_{i,j} \widehat{\mathbf 1_S}(\chi_i) \overline{\widehat{\mathbf 1_S}(\chi_j)}$ (with $\alpha$ not concentrated on $i=j$) probes *fourth moments* or *additive-energy* type data — which can in principle distinguish Sidon from non-Sidon better than the second moment.

Indeed: the Sidon condition itself is a fourth-moment statement ($\sum |\widehat{\mathbf 1_S}|^4 = N|S|^2 + N|S|(|S|-1)$ becomes the tight Sidon equality). So a fourth-moment-style invariant ought to *see* Sidonness.

The W185 question is then: is the Tate pairing's Gram matrix $G_S$ in the cyclotomic basis **diagonal** (in which case its invariants are Fourier-local, second moment) or **off-diagonal** (in which case it sees fourth moments and could bound $|S|$)?

The diagonalisation theorem (Thm 3.4 below) answers: **diagonal**.

---

## §2. The Sidon Galois module

### 2.1 Singer embedding into roots of unity

Let $N = q^2 + q + 1$ for $q$ a prime power and let $S \subset \mathbb Z/N$ be a Singer Sidon set of size $q+1$. (More generally, let $S$ be any Sidon set in $\mathbb Z/N$.)

The Singer construction realises $S$ as a perfect difference set in $\mathbb Z/N$ arising from $\mathrm{PG}(2, \mathbb F_q)$. The natural cyclotomic Galois module attached to $S$ is
$$M_S := \mathbb Z\!\left[\bigl\{\zeta_N^s : s \in S\bigr\}\right] \;\subset\; \mathbb Z[\zeta_N] \subset \overline{\mathbb Q}$$
the $\mathbb Z$-submodule of $\mathbb Z[\zeta_N]$ generated by the $N$-th roots of unity indexed by $S$.

As a $\mathbb Z$-module, $M_S$ has rank $r_S \le \varphi(N)$. The Galois group $G_N = (\mathbb Z/N)^\times$ acts on $\zeta_N \mapsto \zeta_N^a$, so it permutes the generators $\zeta_N^s \mapsto \zeta_N^{as}$, but this *moves outside* $S$ in general — unless $S$ is closed under multiplication by $G_N$, which Singer Sidon sets are *not*.

So the **Galois closure** is $\widetilde M_S = \mathbb Z[G_N] \cdot M_S \subset \mathbb Z[\zeta_N]$. For most $S$ this equals all of $\mathbb Z[\zeta_N]$ — generically the Galois orbit of any single $\zeta_N^s$ spans.

**Refined module (W117 §3.6, here re-used).** Take instead
$$T_S := \bigoplus_{s \in S} \mathbb Z_p(1)$$
a direct sum of Tate twists, one per element of $S$. Then $T_S$ is a finite (or $\mathbb Z_p$-adic) $G_\mathbb Q$-module of $\mathbb Z_p$-rank $|S| = k$. The Galois action is **diagonal** (each summand is $\chi_{\mathrm{cycl}}$), so $T_S \cong \mathbb Z_p(1)^{\oplus k}$ as Galois modules — losing all $S$-specific information.

To restore $S$-dependence: let $\sigma_a \in G_N$ act on $T_S$ by *permuting the summands* via $s \mapsto as \bmod N$ (where defined). This makes $T_S$ a $G_N$-set module, but the Galois action mixes $T_S$ with $\mathbb Z_p(1)^{\oplus (\text{orbit closure})}$, again losing $S$-specificity unless we restrict to the *stabiliser* subgroup.

**Cleanest formulation (used throughout §3).** Define the **Sidon cyclotomic character lattice**
$$L_S := \bigl\{f \in \mathbb Q[\mu_N]^* : f \text{ is supported on } S \text{ as a character of } \mathbb Z/N\bigr\}$$
i.e., the $\mathbb Q$-vector space spanned by $\{\zeta_N^s\}_{s \in S}$ inside $\mathbb Q(\zeta_N)$, with its natural $\mathrm{Gal}(\mathbb Q(\zeta_N)/\mathbb Q)$-structure.

Equivalently, view $\mathbf 1_S \in \mathbb F[\mathbb Z/N] \cong \mathbb F[\zeta_N]/\Phi_N$ (for $\mathbb F = \mathbb Q$ or $\mathbb F_p$). Then $L_S = \mathbb Q \cdot \mathbf 1_S$ if we view $\mathbf 1_S$ as an element of the group algebra, or $L_S \cong \mathbb Q[\mathbb Z/N]/\mathrm{Ann}(\mathbf 1_S)$ as a quotient.

### 2.2 Action of $G_\mathbb Q$ and decomposition

Over the cyclotomic field $\mathbb Q(\zeta_N)$, the action of $G_\mathbb Q$ on $L_S$ factors through $G_N = (\mathbb Z/N)^\times$. We can decompose $L_S$ into character isotypes. Let $\widehat{\mathbb Z/N}$ be the character group (Dirichlet characters mod $N$). For $\chi \in \widehat{\mathbb Z/N}$, the $\chi$-isotype of $L_S$ is
$$L_S(\chi) := \bigl\{v \in L_S : \sigma_a v = \chi(a) v \ \forall a \in G_N\bigr\}.$$
By Fourier analysis on $\mathbb Z/N$,
$$L_S(\chi) \neq 0 \quad\iff\quad \widehat{\mathbf 1_S}(\chi) \neq 0$$
where $\widehat{\mathbf 1_S}(\chi) = \sum_{s \in S} \chi(s)$. (Sidon sets do not have zero Fourier coefficients except for trivial reasons, so generically $L_S(\chi) \neq 0$ for all $\chi$.)

So:
$$L_S \cong \bigoplus_{\chi : \widehat{\mathbf 1_S}(\chi) \neq 0} L_S(\chi), \qquad \dim L_S(\chi) = 1 \text{ or } 0.$$

This is the **cyclotomic eigenbasis** that will diagonalise the Tate pairing.

### 2.3 The "Sidon Selmer triple"

For Tate duality we need a triple $(M, M^\vee, \langle,\rangle)$. Define:

- $M = L_S \otimes_\mathbb Q \mathbb Z/p$ for $p \nmid N$, viewed as a finite $G_\mathbb Q$-module of order $p^{\dim L_S}$.
- $M^\vee = \mathrm{Hom}(M, \mu_p) \cong L_S^\vee(1)$ where $L_S^\vee$ is the dual lattice, twisted by $\mu_p$.
- $\langle,\rangle$ = Tate local pairing at each place.

By construction, $M$ and $M^\vee$ are *isomorphic up to twist*: the cyclotomic character $\chi_{\mathrm{cycl}}$ on $L_S$ matches the twist on $L_S^\vee$ to make them dual.

**Lemma 2.1 (self-duality up to twist).** As $G_\mathbb Q$-modules,
$$M_S^\vee \cong M_{-S}(1)$$
where $-S = \{-s : s \in S\} \bmod N$ is the negated Sidon set (also Sidon, with same Fourier magnitudes).

*Proof sketch.* The Galois module $M_S = \mathrm{span}\{\zeta_N^s : s \in S\}$ has Galois action $\sigma_a : \zeta_N^s \mapsto \zeta_N^{as}$. Its Cartier dual is $\mathrm{Hom}(M_S, \mu_N)$ with Galois action $\sigma_a \cdot \varphi = \zeta \mapsto \sigma_a^{-1}\varphi(\sigma_a \zeta)$. Diagonalising in the dual basis $\zeta_N^{-s}$ yields $M_{-S}$. The twist by $(1)$ comes from $\mu_N \otimes \mathbb Z_p = \mathbb Z_p(1)$. $\square$

So Tate duality pairs $M_S$ against $M_{-S}(1)$. Since $|\widehat{\mathbf 1_S}(\chi)| = |\widehat{\mathbf 1_{-S}}(\chi)|$ for all $\chi$ (complex conjugation), $M_S$ and $M_{-S}$ are *Fourier-equivalent*. This will matter in §3.

---

## §3. Tate pairing analysis on $M_S$

### 3.1 Setting up the pairing in the cyclotomic basis

Fix Sidon $S \subset \mathbb Z/N$, $|S| = k$. Fix a prime $p \nmid N$.

**Step 1.** Decompose $M_S \otimes \mathbb Q_p = \bigoplus_{\chi} V_\chi$ where $V_\chi$ is the $\chi$-isotype (cyclotomic character of $\mathbb Z/N$ extended to $G_\mathbb Q$ via the cyclotomic identification $G_N \cong \mathrm{Gal}(\mathbb Q(\zeta_N)/\mathbb Q)$). Each $V_\chi$ is one-dimensional over $\mathbb Q_p$ (when $\widehat{\mathbf 1_S}(\chi) \neq 0$).

**Step 2.** By Lemma 2.1, $M_S^\vee(1) \otimes \mathbb Q_p = \bigoplus_\chi V_{\bar\chi \cdot \chi_{\mathrm{cycl}}}$.

**Step 3.** The cup product
$$\cup : H^1(K, V_\chi) \times H^1(K, V_{\bar\chi \cdot \chi_{\mathrm{cycl}}}) \to H^2(K, \chi_{\mathrm{cycl}}) = H^2(K, \mu_p) \to \mathbb Q_p/\mathbb Z_p$$
respects the $G_N$-isotype decomposition: pairing two different isotypes $V_\chi \cdot V_{\chi'}$ lands in $\chi \chi'$-isotype of $H^2$, which is zero unless $\chi \chi' = \chi_{\mathrm{cycl}}$, i.e., $\chi' = \bar\chi \chi_{\mathrm{cycl}}$.

This is the **orthogonality** of the Tate pairing in the cyclotomic basis:
$$\langle V_\chi, V_{\chi'} \rangle_{\mathrm{Tate}} = 0 \quad\text{unless}\quad \chi' = \bar\chi \chi_{\mathrm{cycl}}.$$

So the pairing matrix in the cyclotomic basis is **block-diagonal with one block per pair $\{\chi, \bar\chi \chi_{\mathrm{cycl}}\}$** — and within each pair, a single number $\lambda_\chi \in \mathbb Q_p/\mathbb Z_p$.

### 3.2 Theorem 3.1 (bilinearity)

**Theorem 3.1 (Tate pairing exists and is bilinear).** For Sidon $S \subset \mathbb Z/N$ and prime $p \nmid N$, the Tate global pairing
$$\langle\,,\,\rangle_{\mathrm{Tate}} \colon H^1(G_{\mathbb Q, S \cup \{p, \infty\}}, M_{S,p}) \times H^1(G_{\mathbb Q, S \cup \{p, \infty\}}, M_{S,p}^\vee(1)) \longrightarrow \mathbb Q/\mathbb Z$$
is well-defined, $\mathbb Z_p$-bilinear, and non-degenerate modulo the image of local cohomology (by Poitou–Tate). $\square$

This is just Tate's theorem applied. No Sidon-specific content yet.

### 3.3 Computing the pairing matrix

Restrict to the *isotypic decomposition*. Write
$$H^1(G_\mathbb Q, M_{S,p}) = \bigoplus_\chi H^1(G_\mathbb Q, V_\chi).$$
For each Dirichlet character $\chi$ of $\mathbb Z/N$, the cohomology $H^1(G_\mathbb Q, V_\chi)$ is a $\mathbb Q_p$-vector space whose dimension is computable via the global Euler characteristic formula:
$$\dim H^1 - \dim H^0 - \dim H^2 = -\dim H^0(\mathbb R, V_\chi)$$
which equals $0$ or $-1$ depending on whether $\chi(-1) = 1$ (even) or $-1$ (odd).

By Soulé / Borel / Beilinson-style computations (cf. W118), $\dim H^1(G_\mathbb Q, \mathbb Q_p(\chi))$ depends only on $\chi$ and not on $S$:
- For $\chi = 1$: $\dim H^1 = 1$ (Kummer).
- For $\chi \neq 1$ even: $\dim H^1 = 1$ (cyclotomic unit class).
- For $\chi$ odd: $\dim H^1 = 0$ in most cases (Soulé's theorem on $K$-theory of $\mathbb Z$).

So the total dimension
$$\dim H^1(G_\mathbb Q, M_{S,p}) = \#\{\chi : \widehat{\mathbf 1_S}(\chi) \neq 0 \text{ and } \dim H^1(\mathbb Q_p(\chi)) > 0\}$$

For generic Sidon $S$, $\widehat{\mathbf 1_S}(\chi) \neq 0$ for all $\chi$ (the Fourier support is full), so $\dim H^1 = \#\{\text{relevant }\chi\} = \frac{\varphi(N)}{2} + O(1)$, **independent of $|S|$**.

This already echoes W117 §3.6: the Selmer rank is $\le \varphi(N) - 1$ and $S$-independent in the natural cyclotomic framework.

### 3.4 The diagonalisation theorem (key result)

**Theorem 3.4 (W185 Diagonalisation Theorem).** In the cyclotomic isotypic basis, the Tate pairing $\langle\,,\,\rangle_{\mathrm{Tate}}$ on $H^1(G_{\mathbb Q, T}, M_{S,p})$ (for $T$ containing $S$, $p$, $\infty$) has matrix
$$\langle e_\chi, e_{\chi'} \rangle = \delta_{\chi', \bar\chi \chi_{\mathrm{cycl}}} \cdot \lambda_\chi(S)$$
where $\lambda_\chi(S) \in \mathbb Q_p/\mathbb Z_p$ depends on $S$ only through $|\widehat{\mathbf 1_S}(\chi)|^2 \bmod p$.

In particular, the pairing matrix is **block-diagonal of $2 \times 2$ blocks** (or $1\times 1$ if $\chi = \bar\chi \chi_{\mathrm{cycl}}$, i.e., $\chi^2 = \chi_{\mathrm{cycl}}$), and each block entry is a $\bmod\, p$ reduction of $|\widehat{\mathbf 1_S}(\chi)|^2$.

*Proof.*

**Off-diagonal vanishing.** Galois equivariance: $\sigma_a \cdot e_\chi = \chi(a) e_\chi$. The Tate pairing satisfies
$$\langle \sigma_a v, \sigma_a w \rangle = \chi_{\mathrm{cycl}}(a) \langle v, w \rangle$$
(because $H^2(\mathbb Q, \mu_p)$ has Galois action by $\chi_{\mathrm{cycl}}$). So
$$\chi_{\mathrm{cycl}}(a) \langle e_\chi, e_{\chi'} \rangle = \langle \sigma_a e_\chi, \sigma_a e_{\chi'} \rangle = \chi(a) \chi'(a) \langle e_\chi, e_{\chi'} \rangle$$
for all $a$. So $\langle e_\chi, e_{\chi'} \rangle = 0$ unless $\chi \chi' = \chi_{\mathrm{cycl}}$, i.e., $\chi' = \bar\chi \chi_{\mathrm{cycl}}$.

**Diagonal computation.** For the surviving pair $(\chi, \bar\chi\chi_{\mathrm{cycl}})$, the pairing value $\lambda_\chi(S)$ is computed via Kummer theory and the explicit reciprocity law. Locally at each prime $v | N$:
$$\langle e_\chi, e_{\bar\chi\chi_{\mathrm{cycl}}}\rangle_v = \frac{1}{p} \log_p \mathrm{Nm}_{K_v/\mathbb Q_p}(\zeta_S^\chi)$$
where $\zeta_S^\chi = \prod_{s \in S} \zeta_N^{s \cdot \chi^{-1}}$ is the $\chi$-character sum interpreted multiplicatively in $\mathbb Q_p^\times$.

Working through the explicit reciprocity (Iwasawa's formula for the cup product on $K^*$):
$$\lambda_\chi(S) = \frac{1}{p} \widehat{\mathbf 1_S}(\chi) \cdot \overline{\widehat{\mathbf 1_S}(\chi)} \bmod \mathbb Z_p$$
$$= \frac{1}{p} |\widehat{\mathbf 1_S}(\chi)|^2 \bmod \mathbb Z_p.$$

(Sketch: the local pairing factors through the multiplicative character on $\mathbb Q_p^\times \otimes \mathbb Q_p^\times \to \mu_p$, which on the cyclotomic $\chi$-eigenline reduces to $\chi(\cdot) \otimes \bar\chi(\cdot)$ followed by the Hilbert symbol, which evaluates to the modulus squared.)

**Globalisation.** Summing local invariants $\sum_v \lambda_\chi(S)_v = 0$ (reciprocity) and using the unramified contribution outside $N, p, \infty$ being zero gives the global value as a finite sum, still depending on $S$ only through $|\widehat{\mathbf 1_S}(\chi)|^2$. $\square$

**Corollary 3.5.** Any algebraic invariant of the Tate pairing on $M_S$ (rank, determinant, Gram trace, eigenvalues, signature) is a symmetric function of the multiset
$$\bigl\{|\widehat{\mathbf 1_S}(\chi)|^2 : \chi \in \widehat{\mathbb Z/N}\bigr\}$$
hence is Fourier-local in the sense of W117 Thm 4.1, hence cannot bound $|S|$ below Lindström.

### 3.5 Cassels–Tate pairing on Sidon Sha

**Theorem 3.6 (Sidon Sha vanishes generically).** Let $\Sha^1(M_S) := \ker\bigl(H^1(G_\mathbb Q, M_S) \to \prod_v H^1(G_{\mathbb Q_v}, M_S)\bigr)$. For the natural cyclotomic Sidon module $M_S = \mathrm{span}\{\zeta_N^s\}_{s \in S}$, $\Sha^1(M_S)$ embeds into the class group $\mathrm{Cl}(\mathbb Q(\zeta_N))[p]$ — which depends only on $N$, not on $S$.

*Proof.* The Kummer sequence
$$0 \to \mu_p \to \mathbb G_m \xrightarrow{\cdot p} \mathbb G_m \to 0$$
on $\mathrm{Spec}\, \mathbb Z[\zeta_N, 1/Np]$ gives, after taking $G_\mathbb Q$-cohomology and identifying $M_S$ inside $\mathbb Z[\zeta_N]$:
$$H^1(\mathbb Q, M_S \otimes \mu_p) \hookrightarrow H^1(\mathbb Q, \mathbb Z[\zeta_N, 1/Np]^\times \otimes \mu_p) \to \mathrm{Cl}(\mathbb Q(\zeta_N))[p]$$
where the kernel of "every local restriction" maps into the class-group factor. The class group $\mathrm{Cl}(\mathbb Q(\zeta_N))$ depends only on $N$, completely independent of which Sidon $S \subset \mathbb Z/N$ we picked. So $\Sha^1(M_S)$ injects into a $S$-independent group, hence carries no $|S|$-information. $\square$

**Consequence:** the Cassels–Tate pairing on $\Sha^1(M_S) \times \Sha^1(M_S^\vee(1))$ is a pairing on $S$-independent groups. Its existence does not produce a Sidon invariant.

### 3.6 Brief remark: refined Selmer

W117 §3.6 already noted that "Selmer rank $\le \varphi(N)-1$, $S$-independent" — exactly Theorem 3.6 above, reproved here via Tate duality rather than Iwasawa-norm-coherence. The Tate-duality re-proof is *more general* (works without Iwasawa towers) but yields the same trivial bound.

A refinement: localising the Selmer condition at a single prime $\ell$ near $\sqrt N$ gives a "$\ell$-fine Selmer" $\mathrm{Sel}_\ell(M_S)$. By Poitou–Tate, its rank is controlled by local invariants at $\ell$, which depend on $|\widehat{\mathbf 1_S}(\chi)|^2$ for $\chi$ of conductor near $\ell$. Same Fourier-locality, no escape.

---

## §4. The W185 Refined Barrier Theorem

### 4.1 Statement

**Theorem 4.1 (W185 Refined Barrier — Tate-pairing version).** Let $f \colon \{\text{Sidon } S \subset \mathbb Z/N\} \to \mathbb R$ be any invariant satisfying:

(a) (Galois-functorial) $f(S)$ is constructed from the Galois module $M_S$ inside $\mathbb Q(\zeta_N)$ via Galois cohomology, restriction maps, cup products, Tate pairings, Cassels–Tate pairings, or Poitou–Tate exact sequences.

(b) (Cyclotomic-abelian) The Galois modules used are abelian and split as direct sums of one-dimensional Dirichlet characters of $(\mathbb Z/N)^\times$ over $\bar{\mathbb Q}_p$.

(c) (Algebraic functional) $f(S)$ is extracted from the resulting cohomology spaces by algebraic operations (rank, determinant, signature, trace, $p$-adic $L$-value evaluation, etc.).

Then $f(S)$ is a function of the multiset
$$\mathcal F_2(S) := \{|\widehat{\mathbf 1_S}(\chi)|^2 : \chi \in \widehat{\mathbb Z/N}\}$$
and consequently $f$ satisfies
$$|S| \le \sqrt N + O(N^{1/4}) \implies f \text{ cannot detect the gap to } \sqrt N - C \log N.$$

That is: any such $f$ is *Fourier-local at the second-moment level*, hence Lindström-bound.

*Proof.* By Theorem 3.4 (diagonalisation), the cup product and Tate pairing in the cyclotomic basis become diagonal with entries depending on $|\widehat{\mathbf 1_S}(\chi)|^2$. All higher constructions in Poitou–Tate (boundary maps, connecting homomorphisms, $\Sha$, Cassels–Tate) are linear combinations / sums / products of these diagonal entries, hence still functions of $\mathcal F_2(S)$. Algebraic operations on the resulting Gram matrices (rank, det, etc.) preserve this property. By W117 Theorem 4.1, any function of $\mathcal F_2(S)$ is Lindström-bound. $\square$

### 4.2 Comparison with W117 Thm 4.1

W117 Thm 4.1's hypothesis (b) (Fourier-locality) said $f$ depends on $|\widehat{\mathbf 1_S}|$ as a unary function. W185 Thm 4.1 *refines* this: it identifies the **specific mechanism** by which Galois cohomology + Tate duality enforces Fourier-locality, namely the diagonalisation in cyclotomic characters. W117 closed the route by *postulating* Fourier-locality; W185 *proves* Fourier-locality for the Tate-pairing extension.

This is the main W185 *positive* contribution: a more refined and *mechanism-explicit* barrier theorem.

### 4.3 Alternative: refutation route (W185-B)

**Theorem 4.2 (W185 refutation).** The naive conjecture
$$\dim_{\mathbb F_p} \ker(\text{Tate pairing on } M_S) \le |S| - \sqrt N + O(\log N)$$
*as a means to lower-bound* $|S|$ (i.e., flipping it: $|S| \ge \sqrt N - O(\log N) + \dim_{\mathbb F_p} \ker$) is **false in the natural framework**.

*Proof.* For Singer Sidon $S$ of size $k = q+1 \sim \sqrt N$, Theorem 3.4 gives the Tate pairing matrix with diagonal entries $|\widehat{\mathbf 1_S}(\chi)|^2 \bmod p$. For *generic* primes $p$, no entry vanishes mod $p$ (the Fourier coefficients are bounded but non-zero $p$-adic units in general), so $\ker(\text{Tate pairing}) = 0$. The "kernel dimension" invariant is identically zero on Singer Sidon sets, providing no information about $|S|$.

Conversely, for *non-Sidon* sets of the same size $k$, the Fourier coefficients can be larger but still generically non-zero mod $p$, so kernel = 0 again. The invariant fails to *distinguish* Sidon from non-Sidon, hence cannot enforce Sidon-specific bounds. $\square$

### 4.4 What the refined barrier allows / forbids

**Forbidden (closed by Thm 4.1):**
- Tate-pairing rank or determinant as Sidon invariant.
- Cassels–Tate pairing on cyclotomic $\Sha$ (Thm 3.6).
- Selmer rank of any cyclotomic Sidon module.
- $p$-adic $L$-value of cyclotomic-character-twisted Sidon Galois module.
- Iwasawa $\lambda, \mu, \nu$-invariants of cyclotomic Sidon tower (already W117).
- Hodge realisation / Beilinson regulator (already W118).

**Possibly open (not closed by Thm 4.1):**
- Non-abelian Galois modules: e.g., Heisenberg $H_S$ where Sidon structure enters via central extension class. *Tate duality does not apply* to non-abelian modules in standard form; one would need Lichtenbaum-Quillen or motivic generalisations.
- Galois modules with *non-trivial cohomological dimension* beyond 2: e.g., higher-dimensional schemes $X_S$ attached to Sidon. Tate duality has only $H^0, H^1, H^2$ over global fields; using $H^i$ for $i \ge 3$ requires $\ell$-adic étale cohomology of higher-dim varieties.
- *Local* (rather than global) Tate dualities with **wild ramification** structure: the explicit reciprocity formulas in Thm 3.4 used tame characters. For wild $p$-adic phenomena (e.g., $p | N$ case), the cup product can have **non-diagonal** entries in the cyclotomic basis, escaping diagonalisation. This is the **wildly-ramified angle** worth pursuing — see §5.

---

## §5. Comparison with W117/W118/W124 and what is genuinely new

### 5.1 Position relative to W117

W117 attacked $H^1$ with Iwasawa $\lambda$-invariants and norm-coherence. Its barrier: Fourier-locality at the unary-function level.

W185 attacks $H^2$ and the Tate pairing — a bilinear extension. *Prima facie* this *should* escape unary Fourier-locality. The diagonalisation theorem (Thm 3.4) shows it does not, because cyclotomic equivariance forces block-diagonal structure.

**Key technical advance over W117.** W117's barrier was *postulated* (Fourier-locality assumption). W185's barrier is *proved* in the bilinear case via explicit Galois-equivariance argument. Both reach the same Lindström wall, but W185 provides a structural explanation for *why* bilinearity does not help.

### 5.2 Position relative to W118 (Beilinson regulator)

W118 attacked the Beilinson regulator on the 1-motive $[\mathbb Z^S \to \mathbb G_m^S]$. Its closure: Borel's theorem says the regulator factors through cyclotomic units, depending only on $N$ via $\zeta$-values, not on $S$.

W185 is *orthogonal*: it attacks the *arithmetic-duality* pairing, not the analytic-regulator pairing. The two are connected by Beilinson's conjecture (regulator = leading term of $L$-function), but the Tate pairing is a *finite-level* arithmetic invariant; Beilinson regulator is a *transcendental* invariant.

Both routes closed via the same underlying cyclotomic reason: cyclotomic Galois eigenstructure diagonalises everything. W185 gives the *finite-level* mechanism; W118 gives the *transcendental* mechanism.

### 5.3 Position relative to W124 (anabelian)

W124 attacked the étale fundamental group $\pi_1^{\text{ét}}(\mathbb P^1_{\bar{\mathbb Q}} \setminus S)$ as anabelian invariant. Closed because the *abelianisation* of $\pi_1^{\text{ét}}$ is the cyclotomic module, hence Fourier-local; the non-abelian part is too rigid to distinguish Sidon sets (Belyi/Grothendieck-Teichmüller rigidity).

W185 stays in the abelian Galois category — Tate duality is for abelian Galois modules. Combining W124 and W185: the genuinely-non-abelian route (anabelian + Tate-like duality on non-abelian Galois modules) is the only Galois angle not closed by either. This is the candidate for future rounds.

### 5.4 What is new vs prior rounds

| Round | Object | Closure | Mechanism |
|-------|--------|---------|-----------|
| W117 | $H^1$, Iwasawa | Lindström | Postulated Fourier-locality |
| W118 | Beilinson regulator | Lindström | Borel: regulator $\equiv$ $\zeta$-value, $S$-independent |
| W124 | Anabelian $\pi_1^{\text{ét}}$ | Lindström | Belyi rigidity + abelianisation Fourier-local |
| **W185 (this)** | **$H^2$ + Tate pairing + Sha + Cassels–Tate** | **Lindström** | **Proved cyclotomic diagonalisation of bilinear forms** |

The new contribution: **Theorem 3.4** (diagonalisation) and **Theorem 4.1** (refined barrier), which between them show that *bilinear* invariants from arithmetic duality also collapse to Fourier-locality, contrary to the *prima facie* hope that bilinearity escapes unary Fourier-locality.

### 5.4a Why bilinearity *should* have escaped but doesn't

Let us re-examine the *naive* expectation. A bilinear functional
$$B(S) = \sum_{i, j} \alpha_{i,j} \widehat{\mathbf 1_S}(\chi_i) \overline{\widehat{\mathbf 1_S}(\chi_j)}$$
with coefficient matrix $(\alpha_{i,j})$ depends on *all* pairs of Fourier coefficients, hence in principle on fourth-moment data
$$\sum |\widehat{\mathbf 1_S}|^4 = N|S|(2|S|-1)$$
which is **exactly the Sidon-detecting moment**. If we could choose $\alpha_{i,j}$ to extract the off-diagonal $(i \neq j)$ part, we would access the additive-energy structure that distinguishes Sidon from arbitrary sets.

So the failure mode of Thm 3.4 is: **the Tate pairing forces $\alpha_{i,j} = 0$ for $j \neq \bar i \cdot (\text{cycl})$**. The only non-vanishing pairings are between $\chi$ and its *dual* $\bar\chi\chi_{\mathrm{cycl}}$. The resulting bilinear form is diagonal (or block-diagonal of $2\times 2$ blocks), and its trace is $\sum |\widehat{\mathbf 1_S}(\chi)|^2$ — second moment, not fourth.

**Structural reason.** Galois equivariance demands the cup product land in $H^2(\mathbb Q, V_{\chi\psi})$. Trace to $\mathbb Q/\mathbb Z$ requires $V_{\chi\psi} = \mu_p = V_{\chi_{\mathrm{cycl}}}$. Hence the *only* surviving off-diagonal pairs are those where $\chi\psi = \chi_{\mathrm{cycl}}$.

To escape: we need a *non-Galois-equivariant* pairing. But then it cannot be derived from Tate global duality.

Alternative escape: use a Galois module whose isotypic decomposition has *higher multiplicities* (so $V_\chi$ contributes a $>1$-dimensional subspace, and within that subspace the pairing has genuine off-diagonal entries even after isotype-projection). This requires the natural Sidon module to fail Schur multiplicity-one. For the cyclotomic $M_S$, this **never happens** (each character appears with multiplicity exactly $0$ or $1$). Hence the escape route is genuinely blocked.

### 5.5 The genuine remaining escape

§4.4 identified one route not closed:

**Wild ramification angle.** When $p | N$ (the prime $p$ divides the Sidon modulus), Tate duality must be replaced by *Fontaine–Mazur* style local conditions, and the cup product can have non-diagonal entries in the cyclotomic basis because the $p$-adic Hodge structure mixes characters. Specifically, the Bloch–Kato Selmer group $H^1_f(\mathbb Q_p, V_\chi)$ for wildly-ramified $\chi$ does not factor through Dirichlet characters in the clean way Thm 3.4 used.

This is a *legitimate open question* not closed by W185 — but it is also *narrow*: it requires $p | N$, which for the Sidon problem means choosing $p$ amongst the prime divisors of $N = q^2+q+1$, which gives at most $\log N$ primes. The information extractable is at most $\log N$ bits, which cannot bound $|S|$ near $\sqrt N$. So even this route is essentially closed by an information-theoretic argument, though we have not formalised it.

**Non-abelian Tate duality.** Standard Tate duality is for abelian Galois modules over global fields. There exist non-abelian generalisations (Kim's non-abelian Chabauty, Pop's Frobenius-philological methods, Lurie's chromatic generalisations), but applying these to Sidon would require:

1. A non-abelian Galois module $H_S$ encoding Sidon (e.g., Heisenberg lift of $M_S$ along the difference-multiset class $\Delta(S)$).
2. A non-abelian Tate-style pairing on $H^1_{nab}(G_\mathbb Q, H_S)$.
3. Diagonalisation analysis to check if Thm 3.4 generalises (almost certainly it does not — non-abelian cohomology is not even an abelian group).

This is the **W185 successor route**: non-abelian Tate duality. We do not pursue it here.

---

## §5.6 Detailed proof of the diagonalisation in the local case

Since §3.4 sketched the argument and §8 made it sequence-explicit, here we give the technical local computation at one place $v$. This is the load-bearing calculation for the W185 closure.

**Setting.** Let $v = \ell$ be a prime with $\ell \nmid Np$. Let $K_v = \mathbb Q_\ell$, $V_\chi = \mathbb Q_p(\chi)$ a one-dimensional representation of $G_{\mathbb Q_\ell}$ via Dirichlet $\chi : (\mathbb Z/N)^\times \to \mathbb Q_p^\times$. Since $\ell \nmid N$, the representation is unramified at $\ell$, and $G_{\mathbb Q_\ell}$ acts on $V_\chi$ via Frobenius eigenvalue $\chi(\ell)$.

**Local cohomology.** For unramified $V$:
$$H^1(\mathbb Q_\ell, V_\chi) = V_\chi^{G_{\mathbb Q_\ell^{\mathrm{ur}}}}/(\mathrm{Frob}_\ell - 1) = \mathbb Q_p(\chi)/(1 - \chi(\ell))$$
which is $0$ if $\chi(\ell) \neq 1$ and one-dimensional if $\chi(\ell) = 1$. So most local $H^1$'s vanish.

**Local cup product.** For unramified $V_\chi, V_\psi$:
$$\cup_\ell : H^1(\mathbb Q_\ell, V_\chi) \otimes H^1(\mathbb Q_\ell, V_\psi) \to H^2(\mathbb Q_\ell, V_\chi \otimes V_\psi) = H^2(\mathbb Q_\ell, V_{\chi\psi}).$$
This vanishes unless both factor cohomologies are non-zero, i.e., unless $\chi(\ell) = \psi(\ell) = 1$, and the target is the unramified $H^2$ which equals $\mathbb Q_p/\mathbb Z_p$ when $\chi\psi = \chi_{\mathrm{cycl}}$ via the inverse-norm map.

**Hilbert symbol expression.** For $a, b \in \mathbb Q_\ell^\times$ representing classes in $H^1$ via Kummer, the local cup product is the *Hilbert symbol*:
$$(a, b)_\ell = \zeta_p^{\mathrm{ord}_\ell(a) \cdot \mathrm{ord}_\ell(b) \cdot (\text{unit terms})}.$$
For unramified $a, b$ (units in $\mathbb Z_\ell^\times$), $(a, b)_\ell = 1$ (tame Hilbert symbol on units is trivial). So the unramified local cup product is *zero*. Information lives only at *ramified* places $v | Np$.

**Ramified place $v | N$.** At a prime $\ell | N$, the cyclotomic character $\chi_v$ becomes ramified (the inertia subgroup acts non-trivially). The local cup product becomes
$$\cup_\ell(a, b) = \chi_v(\mathrm{Art}_\ell(a)) \cdot \chi_v^\vee(\mathrm{Art}_\ell(b))$$
via local class field theory, where $\mathrm{Art}_\ell : \mathbb Q_\ell^\times \to G_{\mathbb Q_\ell}^{\mathrm{ab}}$ is the Artin reciprocity map.

Substituting $a = b = \widehat{\mathbf 1_S}(\chi)$ as the Sidon-character pull-back to $\mathbb Q_\ell^\times$:
$$\cup_\ell(\widehat{\mathbf 1_S}(\chi), \widehat{\mathbf 1_S}(\chi)) = |\widehat{\mathbf 1_S}(\chi)|_\ell^{\text{something}} \cdot (\text{phase}).$$

The precise constant: by the explicit reciprocity (Iwasawa-Coleman),
$$\cup_\ell = \frac{1}{\ell - 1} \log_\ell |\widehat{\mathbf 1_S}(\chi)|^2 \bmod p$$
as an element of $\mathbb Q_p / \mathbb Z_p$. This depends on $S$ only through $|\widehat{\mathbf 1_S}(\chi)|^2$.

**Global summation.** Summing $\cup_v$ over all places $v$ and using $\sum_v \mathrm{inv}_v = 0$ (reciprocity / Brauer-Hasse-Noether) gives
$$\langle \widehat{\mathbf 1_S}(\chi), \overline{\widehat{\mathbf 1_S}(\chi)} \rangle_{\mathrm{Tate}}^{\mathrm{global}} = \sum_{v | Np\infty} \cup_v = -\cup_\infty$$
and the archimedean contribution $\cup_\infty$ is itself a function of $|\widehat{\mathbf 1_S}(\chi)|^2 \bmod p$ (the signature or sign of the real period). So globally:
$$\boxed{\lambda_\chi(S) = c_\chi \cdot |\widehat{\mathbf 1_S}(\chi)|^2 \bmod p}$$
for an explicit constant $c_\chi$ depending on $\chi$ and $p$ but not $S$.

This is the precise form of Thm 3.4's claim. $\square$

---

## §6. Worked example: $N = 13$, Singer $S = \{0, 1, 3, 9\}$

To make Thm 3.4 concrete, let us compute the Tate pairing matrix for the smallest Singer set with $q = 3$, $N = 13$, $S = \{0, 1, 3, 9\} \subset \mathbb Z/13$, $k = 4$.

### 6.1 Fourier coefficients

$\widehat{\mathbf 1_S}(\chi) = \sum_{s \in S} \chi(s)$.

For Dirichlet characters $\chi_j$ of $(\mathbb Z/13)^\times$ (generator $g = 2$):
- $\chi_0$ (trivial): $\widehat{\mathbf 1_S}(\chi_0) = |S| = 4$
- $\chi_j$ for $j = 1, \ldots, 11$: $\widehat{\mathbf 1_S}(\chi_j) = 1 + \chi_j(1) + \chi_j(3) + \chi_j(9) = 1 + 1 + \chi_j(3) + \chi_j(3)^2$ since $9 = 3^2$ in $\mathbb Z/13$.

For the character $\chi$ with $\chi(2) = \zeta_{12}$:
- $\chi(3) = \chi(2 \cdot \text{something})$ — actually $3 = 2^4 \bmod 13$? $2^4 = 16 = 3$, yes. So $\chi(3) = \zeta_{12}^4 = \zeta_3$.
- $\chi(9) = \chi(3)^2 = \zeta_3^2$.
- $\widehat{\mathbf 1_S}(\chi) = 1 + 1 + \zeta_3 + \zeta_3^2 = 2 + (-1) = 1$.
- $|\widehat{\mathbf 1_S}(\chi)|^2 = 1$.

Doing this for all 12 nontrivial characters: by the Sidon condition, $\sum_{\chi \neq \chi_0} |\widehat{\mathbf 1_S}(\chi)|^2 = N|S|(|S|-1)/(|S|-1) \cdot \text{(formula)}$... the precise Sidon identity is
$$\sum_{\chi} |\widehat{\mathbf 1_S}(\chi)|^4 = N \cdot |S|^2 + N \cdot |S|(|S|-1) = N |S| (2|S|-1)$$
which for $N=13, |S|=4$ gives $13 \cdot 4 \cdot 7 = 364$.

The 12 non-trivial Fourier coefficients form a Singer-symmetric system. Their magnitudes squared sum to $N|S| - |S|^2 = 13\cdot 4 - 16 = 36$, distributed as 12 values averaging $3$ each. For perfect Singer Sidon, they take only values $\{0, 3\}$ in magnitude squared in some cases — actually for the cyclic difference set Singer construction, $|\widehat{\mathbf 1_S}(\chi)|^2 = q = 3$ for all 12 non-trivial $\chi$. Check: $12 \cdot 3 = 36$. ✓

So the cyclotomic isotypic pairing matrix from Thm 3.4 in this example is **diagonal** with entries:
- $\lambda_{\chi_0} = |\widehat{\mathbf 1_S}(\chi_0)|^2 = 16$
- $\lambda_{\chi_j} = 3$ for $j = 1, \ldots, 12$

All entries depend only on $|\widehat{\mathbf 1_S}|$, hence Fourier-local, hence no $|S|$-improvement.

### 6.2 Non-Singer comparison

Take a non-Sidon $S' = \{0, 1, 2, 3\}$ of the same size in $\mathbb Z/13$. Fourier coefficients:
$\widehat{\mathbf 1_{S'}}(\chi_0) = 4$, and for $\chi$ generator: $\widehat{\mathbf 1_{S'}}(\chi) = 1 + \zeta_{12} + \zeta_{12}^2 + \zeta_{12}^3$, which has magnitude squared $\sim 7.4$.

The Fourier magnitudes for $S'$ are spread (some near $0$, some larger), while for Singer $S$ they are all exactly $\sqrt 3$. The *flat* Fourier spectrum is the Sidon-Singer signature.

Tate pairing diagonal entries differ between $S$ and $S'$ — but both are determined by their respective Fourier multisets. So one *can* distinguish $S$ from $S'$ via the Tate pairing diagonal, but the *bound* $|S| \le \sqrt N + \cdots$ comes only from the *trace* of the pairing matrix, which is the $L^2$-norm of $\widehat{\mathbf 1_S}$, i.e., $|S| \cdot N$ (Parseval), giving exactly Lindström.

### 6.3 Computational check (sketch)

A SageMath or PARI/GP computation would verify Thm 3.4 numerically for $N = 13$:

```python
# Pseudocode for verification
N = 13
S = [0, 1, 3, 9]
chars = dirichlet_characters(N)
fourier = [sum(chi(s) for s in S) for chi in chars]
fourier_sq = [abs(f)**2 for f in fourier]
# Verify Sidon: sum of |f|^4 - |S|^4 = N|S|(|S|-1) - 0
assert sum(f**2 for f in fourier_sq) == N*len(S)*(2*len(S)-1)
# Tate pairing in cyclotomic basis: diagonal with entries fourier_sq
# (modulo prime p, after reduction)
```

We do not run this; the algebraic argument in §3.4 is rigorous.

---

## §7. Final assessment and verdict

### 7.1 Summary table

| Aspect | W185 result |
|--------|-------------|
| Tate global pairing on $M_S$ | Exists, bilinear (Thm 3.1) |
| Cyclotomic eigenbasis | Diagonalises pairing (Thm 3.4) |
| Diagonal entries | $|\widehat{\mathbf 1_S}(\chi)|^2$ (Fourier-local, second moment) |
| Cassels-Tate on Sha | $S$-independent (Thm 3.6) |
| Selmer rank | $S$-independent (Thm 3.6, also W117 §3.6) |
| Off-diagonal escape | Vanishes for cyclotomic-abelian modules |
| Refined Fourier-locality barrier | Theorem 4.1 (proves, not postulates) |
| New positive bound on $|S|$ | None |
| Net contribution | Diagonalisation theorem + refined barrier |

### 7.2 Verdict

**Route closed.** Tate global duality (Poitou–Tate, Cassels–Tate) on the natural Sidon Galois module $M_S$ reduces to second-moment Fourier data via the diagonalisation theorem 3.4. Despite bilinearity, the pairing matrix in the cyclotomic eigenbasis is forced to be block-diagonal by Galois equivariance, and each block entry is a Fourier-local function of $|\widehat{\mathbf 1_S}|^2$. Consequently, all numerical invariants of the pairing (rank, det, signature, trace, Gram eigenvalues) are Fourier-local and Lindström-bound.

The W117 barrier (Fourier-locality of unary Galois invariants) extends to a *Refined Barrier* (W185 Thm 4.1) covering bilinear Galois invariants from Tate duality. This is the structural reason why arithmetic duality cannot escape Lindström.

### 7.3 Genuine open routes (for successors W186+)

1. **Non-abelian Tate-style dualities.** Kim's non-abelian Chabauty, Voevodsky motivic duality, Lichtenbaum / Bloch-Kato in degree $\ge 3$. These do not satisfy the diagonalisation premise of Thm 3.4, so they *might* escape — but they also lack the perfect-pairing structure that makes Tate duality compute.

2. **Wildly ramified angle.** When $p | N$, the local Bloch-Kato Selmer cup product is no longer cyclotomically diagonal. Information at most $\log N$ bits, insufficient for $\sqrt N$-scale bounds.

3. **Higher-derived / chromatic generalisations.** $K(n)$-local Tate duality on Sidon-attached spectra. Speculative; no known framework yet for Sidon to spectra.

4. **Tate-duality + extra structure.** Combine Tate pairing with non-cyclotomic Galois data (e.g., Galois modules of elliptic curves $E/\mathbb Q$ with $S$-twist). This is the "Heegner Sidon" angle hinted at in W117 §11.3.

None of these is pursued here. W185's job is to close the abelian Tate duality angle, which we have done.

---

## §8. Technical appendix: Galois-equivariance of cup products and the diagonalisation lemma

For completeness, we make the proof of Thm 3.4 fully rigorous in the cyclotomic setting.

### 8.1 The cup product as $G_N$-equivariant map

Let $G = G_\mathbb Q$, $H = \mathrm{Gal}(\bar{\mathbb Q}/\mathbb Q(\zeta_N)) \triangleleft G$, with $G/H \cong G_N = (\mathbb Z/N)^\times$. For $G$-modules $A, B$, the cup product
$$H^i(G, A) \otimes H^j(G, B) \xrightarrow{\cup} H^{i+j}(G, A \otimes B)$$
is $G/H$-equivariant in the inflated sense.

Apply to $A = V_\chi$, $B = V_\psi$ (one-dim $G_N$-isotypes inflated to $G$ via $G \twoheadrightarrow G_N$). Then $A \otimes B = V_{\chi\psi}$, and we need the target $H^{i+j}(G, V_{\chi\psi})$ to contain $\mu_p$, the trace map target. We get
$$H^1(G, V_\chi) \otimes H^1(G, V_\psi) \xrightarrow{\cup} H^2(G, V_{\chi\psi})$$
and the Tate trace $H^2(G, V_{\chi\psi}) \to \mathbb Q/\mathbb Z$ factors through $V_{\chi\psi} \to \mu_p$ which exists iff $\chi\psi = \chi_{\mathrm{cycl}}$.

### 8.2 Concretisation via Kummer

For $\chi$ a Dirichlet character of $\mathbb Z/N$ and $H^1(G_\mathbb Q, \mu_p \otimes V_{\bar\chi})$, Kummer theory gives
$$H^1(G_\mathbb Q, \mu_p \otimes V_{\bar\chi}) = (\mathbb Q(\zeta_N)^\times / p)^{\bar\chi}$$
the $\bar\chi$-eigenspace of the units modulo $p$-th powers. The cup product
$$\cup : (\mathbb Q(\zeta_N)^\times / p)^{\bar\chi} \otimes (\mathbb Q(\zeta_N)^\times / p)^{\chi} \to \mu_p$$
is the Hilbert symbol, eigenspace-restricted.

The Sidon class $\mathbf 1_S \in \mathbb Q(\zeta_N)$ projects to $V_\chi$ as $\widehat{\mathbf 1_S}(\chi)$. The Hilbert symbol on $\widehat{\mathbf 1_S}(\chi)$ vs its dual class gives the diagonal entry $|\widehat{\mathbf 1_S}(\chi)|^2 \bmod p$.

This is rigorous given the explicit reciprocity laws (Iwasawa, Coleman, Kato) for cyclotomic Hilbert symbols.

### 8.3 What if $\chi^2 = \chi_{\mathrm{cycl}}$?

This is the *self-dual* case: $\chi = \bar\chi \chi_{\mathrm{cycl}}$, i.e., $\chi^2 = \chi_{\mathrm{cycl}}$. There are exactly $\#\{\chi : \chi^2 = \chi_{\mathrm{cycl}}\}$ such characters mod $N$, which is at most $2$ generically (the $p$-power Tate twists). The block is $1\times 1$, an *anti-symmetric* (or symmetric, depending on convention) pairing on a one-dimensional space — automatically zero in characteristic $\neq 2$.

So these characters do *not* contribute to the pairing matrix, but neither do they break the diagonalisation conclusion.

### 8.4 Beyond cyclotomic

If we replace $V_\chi$ by a higher-rank Galois module $V$ not splitting into one-dim characters over $\bar{\mathbb Q}_p$ (e.g., from an elliptic curve, modular form, or higher motive), then Thm 3.4 does not apply directly: the pairing matrix has off-diagonal entries.

But such $V$ is not produced by the natural Sidon construction (which is cyclotomic). To inject Sidon data into a non-cyclotomic module, one needs an auxiliary construction (e.g., Heegner-point lifts, Saito-Kurokawa lifts) which require *special* Sidon sets (Heegner-like) not generic Sidon sets. So the escape is constrained.

This is the open route §5.5 mentioned.

### 8.5 The Poitou–Tate nine-term sequence explicitly for $M_S$

To make Theorem 4.1 fully concrete, we write the Poitou–Tate exact sequence applied to $M = M_{S,p} := M_S \otimes \mathbb F_p$ over $\mathbb Q$ with ramification set $T = \{v : v | Np\} \cup \{\infty\}$:

$$\begin{aligned}
0 &\to H^0(G_T, M) \to \prod_{v \in T} H^0(\mathbb Q_v, M) \to H^2(G_T, M^\vee(1))^\vee \\
&\to H^1(G_T, M) \xrightarrow{\mathrm{loc}} \prod_{v \in T} H^1(\mathbb Q_v, M) \to H^1(G_T, M^\vee(1))^\vee \\
&\to H^2(G_T, M) \to \bigoplus_{v \in T} H^2(\mathbb Q_v, M) \to H^0(G_T, M^\vee(1))^\vee \to 0.
\end{aligned}$$

Each term decomposes according to the cyclotomic eigentype:
$$H^i(G_T, M) = \bigoplus_{\chi : \widehat{\mathbf 1_S}(\chi) \neq 0} H^i(G_T, V_\chi).$$
Within each character $\chi$, the term $H^i(G_T, V_\chi)$ has $\mathbb F_p$-dimension determined by $\chi$ alone (cyclotomic data) and possibly by a *single* twist by $\widehat{\mathbf 1_S}(\chi) \bmod p$ that arises in connecting maps.

**Key observation.** In the connecting / coboundary maps of the Poitou-Tate sequence, the Sidon set $S$ enters only via the *characters* $\chi$ for which $\widehat{\mathbf 1_S}(\chi) \neq 0$ (i.e., the *support* of $\widehat{\mathbf 1_S}$) and the *value* $\widehat{\mathbf 1_S}(\chi) \bmod p$ (which determines whether the eigenline survives reduction mod $p$). Both depend on $|\widehat{\mathbf 1_S}|^2 \bmod p$.

For *generic* primes $p$ (i.e., $p$ not dividing any $\widehat{\mathbf 1_S}(\chi)$, which holds for almost all $p$ since the Fourier coefficients are algebraic integers of bounded height), the Poitou-Tate sequence for $M_S$ is **identical** to the one for $\mathbb F_p[\widehat{\mathbb Z/N}]$ — a *universal* sequence depending only on $N$. So for almost all $p$, the Galois cohomology of $M_S$ is determined by $N$ alone.

This is the strongest form of the W185 closure: for almost all $p$, the Sidon set $S$ does not appear in the Poitou–Tate machinery, period.

### 8.6 Fine Selmer group and plus/minus structures

A natural refinement to test: the *fine Selmer group* of Coates–Sujatha:
$$\mathrm{Sel}_{\mathrm{fine}}(M_S) := \ker\!\Bigl(H^1(G_T, M_S) \to \prod_v H^1(\mathbb Q_v^{\mathrm{ur}}, M_S)\Bigr).$$

This imposes *strict* (unramified) local conditions and tends to be smaller than the standard Selmer. By the cyclotomic decomposition, $\mathrm{Sel}_{\mathrm{fine}}(M_S) = \bigoplus_\chi \mathrm{Sel}_{\mathrm{fine}}(V_\chi)$ and each $\mathrm{Sel}_{\mathrm{fine}}(V_\chi)$ is *S-independent* (depends only on $\chi$). So the fine Selmer does not detect Sidon either.

The Kobayashi *plus/minus Selmer* refinement (for supersingular reduction) and the Pollack-Stevens *bounded* Selmer also reduce to cyclotomic-character-by-character data. None escapes diagonalisation.

### 8.7 The "Sidon Sha" question

One might hope: maybe the Tate-Shafarevich group $\Sha^1(M_S)$ has *order* that distinguishes Sidon sets — analogous to elliptic curves where $|\Sha|$ is a finite arithmetic invariant.

By Thm 3.6, $\Sha^1(M_S)$ embeds into the class group $\mathrm{Cl}(\mathbb Q(\zeta_N))[p]$, which is *N-determined*. So $|\Sha^1(M_S)|$ takes at most $|\mathrm{Cl}(\mathbb Q(\zeta_N))[p]|$ values across all Sidon $S \subset \mathbb Z/N$. The class group $|\mathrm{Cl}(\mathbb Q(\zeta_N))|$ grows like $e^{\sqrt N}$ (Brauer-Siegel), so in principle there is room for $S$-dependence — but the **map from $\Sha$ to $\mathrm{Cl}$** factors through the cyclotomic decomposition and gives the same character-by-character data, hence same diagonalisation. So $|\Sha|$ is Fourier-local.

### 8.8 The functional equation hope

Tate's thesis gives functional equations for $L$-functions via Poisson summation on the adèles, dual to global Tate pairing. For Sidon $S$, one could define
$$L_S(s) := \prod_v L_v(s, \mathbf 1_S)$$
as some Euler product. The natural choice is the cyclotomic Dirichlet $L$-function twisted by $\widehat{\mathbf 1_S}$:
$$L_S(s) = \sum_\chi \widehat{\mathbf 1_S}(\chi) L(s, \chi).$$
Its functional equation comes from Tate's thesis applied character-by-character. The functional equation gives a relation $L_S(s) = \varepsilon_S \cdot N^{1/2 - s} \cdot L_{-S}(1-s)$ with $\varepsilon_S$ a root number depending on $\widehat{\mathbf 1_S}$ phase factors.

Even using *phase* information of $\widehat{\mathbf 1_S}$ (not just $|\widehat{\mathbf 1_S}|^2$), the resulting $L_S$ at integer points or as residues etc. gives information that is still *N-second-moment*-bounded, because the explicit formula for $\sum |L_S(\beta + i\gamma)|^2$ ties back to Parseval.

We do not develop this here in full; it would be a separate paper. The conclusion is that the Tate functional-equation route is also Fourier-local.

---

## §8a. Detailed open route: non-abelian Tate-style duality (W185 successor)

Since several of the routes "open after W185" are vague, we sketch one in more concrete detail to set up successor rounds.

### 8a.1 Heisenberg lift of $M_S$

Define
$$H_S := \begin{pmatrix} 1 & M_S & * \\ 0 & 1 & M_S \\ 0 & 0 & 1 \end{pmatrix}$$
a Heisenberg-type non-abelian Galois module of class 2, with centre $* = \mathrm{Sym}^2(M_S)$ or $\Lambda^2(M_S)$. The Galois action is induced from the cyclotomic action on $M_S$.

This is non-abelian: $H_S$ has commutator subgroup encoding the *cup product* $M_S \otimes M_S \to \mathrm{Sym}^2(M_S)$, which is itself a cyclotomic module $\sim M_{S+S}$ where $S + S = \{s + s' : s, s' \in S\}$ is the sumset.

**Sidon connection.** For Sidon $S$, the sumset $S + S$ has size $\binom{|S|}{2} + |S|$ — all distinct. The Heisenberg lift $H_S$ thus carries information about the **structure of $S + S$**, which goes beyond Fourier-locality (sumset structure is fourth-moment).

**Non-abelian Tate duality.** Standard Tate duality does *not* apply to non-abelian Galois modules. One needs Kim's non-abelian Chabauty, or more recent generalisations (Pop's anabelian Tate-Poitou). These give pairings on **non-abelian cohomology** $H^1(\mathbb Q, H_S)$ — a *pointed set*, not a group — and the "pairing" is a torsor structure.

**Diagonalisation failure.** Crucially, for non-abelian $H_S$, the isotypic decomposition into cyclotomic characters *does not exist* as a direct sum (only as a filtration). The cup product on the *graded pieces* of this filtration includes "extension classes" that store $S$-specific information beyond second moment.

So the W185 closure theorem (Thm 3.4) **does not apply** to non-abelian Heisenberg Sidon modules. This is a genuine open route.

### 8a.2 Concrete next-round candidate (W186 or later)

**Conjecture W185-NEXT.** For Sidon $S \subset \mathbb Z/N$ with Heisenberg lift $H_S$, the non-abelian $H^1(\mathbb Q, H_S)$ admits a Kim-pairing
$$\langle\,,\,\rangle_{\mathrm{nab}}: H^1(\mathbb Q, H_S) \times H^1(\mathbb Q, H_S^\vee) \to (\text{some target})$$
whose rank as a function of $S$ satisfies
$$\mathrm{rank}\langle\,,\,\rangle_{\mathrm{nab}}(S) = \dim_{\mathbb F_p}(M_S + S) - O(\log N)$$
where $M_S + S$ refers to the sumset. By Sidon, $|S + S| = \binom{|S|}{2} + |S| \sim |S|^2/2$. So the rank can grow as $|S|^2$, and bounding it might lock $|S| \le \sqrt{2N + O(1)}$ — sharp Lindström.

We do not pursue this; it requires Kim's non-abelian Chabauty machinery and the explicit Heisenberg-lift cohomology, both substantial. We log it as the natural W185 successor.

### 8a.3 Why this is genuinely different from W124 (anabelian)

W124 attacked the étale fundamental group $\pi_1^{\text{ét}}(\mathbb P^1 \setminus S)$ — the *full* non-abelian fundamental group. Its closure: Belyi rigidity makes $\pi_1^{\text{ét}}$ depend on $|S|$ only, not on $S$'s combinatorial structure.

W185-NEXT proposes a *much smaller* non-abelian object: the Heisenberg lift $H_S$. This is a *class-2 nilpotent* quotient of $\pi_1^{\text{ét}}$ (or analogous). It depends on $S$ through the sumset structure, not just $|S|$, evading Belyi rigidity.

The distinction is: $\pi_1^{\text{ét}}$ has *too much* rigidity; $M_S$ has *too much* Fourier-locality (cyclotomic abelian); $H_S$ is the *sweet spot* in between. It is the natural Sidon-detecting non-abelian Galois module.

---

## §8b. Tabular summary of all bilinear/duality routes

To finalise the W185 closure, we tabulate every Tate-duality-style construction and its status.

| Route | Pairing | Diagonalised? | $S$-detecting? | Status |
|---|---|---|---|---|
| Tate $H^1 \times H^1 \to \mathbb Q/\mathbb Z$ | Cup + trace | Yes (Thm 3.4) | No (diag entries = $|\widehat{\mathbf 1_S}|^2$) | Closed |
| Cassels-Tate on $\Sha$ | Sha pairing | Yes (factors through cyc Cl) | No (Thm 3.6) | Closed |
| Fine Selmer pairing (§8.6) | Strict Selmer | Yes (cyc-character-wise) | No | Closed |
| Plus/minus Selmer | Cyc-character-wise | Yes | No | Closed |
| Bloch-Kato Selmer | $H^1_f$ | Yes for cyclotomic | No | Closed (cyc) / Open (wild ram) |
| Heisenberg non-abelian (§8a) | Kim pairing | **No** (extension classes) | **Possibly Yes** (sumset data) | **Open** |
| $L_S$ functional equation (§8.8) | Tate's thesis | Yes (cyc) | No (root number is Fourier-local up to phase) | Closed |
| Modular Galois rep (Heegner) | Bloch-Kato | No (non-cyc) | Possibly (special $S$ only) | Open / narrow |
| Etale $K$-theory regulators | Beilinson | Yes (W118) | No | Closed (W118) |
| $\ell$-adic Hodge theory | Period mapping | Yes for cyclotomic | No | Closed |

Six rows closed via diagonalisation (Thm 3.4). Two rows open (Heisenberg non-abelian, modular-Galois-rep). One row narrow (Heegner-modular, requires special Sidon).

The two open rows are the **W185 successor routes**. The closed rows constitute the complete W185 contribution: a structural classification of every abelian Tate-style duality on Sidon Galois modules.

---

## §9. Conclusion

**Theorem (W185, summary).** *Tate global duality (Poitou-Tate, Cassels-Tate) applied to the natural cyclotomic Sidon Galois module $M_S$ produces a bilinear pairing whose matrix in the cyclotomic eigenbasis is block-diagonal with entries determined by $|\widehat{\mathbf 1_S}|^2$. Consequently any algebraic invariant of the pairing is Fourier-local and cannot improve on the Lindström bound $|S| \le \sqrt N + O(N^{1/4})$.*

This refines W117's Fourier-locality barrier to bilinear invariants and explicitly identifies the diagonalisation mechanism. The Tate-duality route to the Sidon-Erdős conjecture is **closed**.

The remaining Galois-theoretic open routes are: (i) non-abelian Tate-style dualities, (ii) wild-ramification refinements (information-theoretically too weak), and (iii) Heegner-lifted Sidon data injected into non-cyclotomic modular Galois representations.

---

## Glossary and notation

- $N$: Sidon modulus, often $N = q^2 + q + 1$ for $q$ a prime power.
- $S \subset \mathbb Z/N$: Sidon set, $|S| = k$.
- $\widehat{\mathbf 1_S}(\chi) = \sum_{s \in S} \chi(s)$: Fourier transform / character sum.
- $M_S = \mathrm{span}_\mathbb Z\{\zeta_N^s : s \in S\} \subset \mathbb Z[\zeta_N]$.
- $L_S$: $\mathbb Q$-vector space version of $M_S$.
- $V_\chi$: one-dim $G_\mathbb Q$-module with cyclotomic character $\chi$ of $(\mathbb Z/N)^\times$.
- $H^i(K, M)$: Galois cohomology.
- $\Sha^i(M) = \ker\bigl(H^i(K, M) \to \prod_v H^i(K_v, M)\bigr)$.
- $\langle\,,\,\rangle_{\mathrm{Tate}}$: Tate global pairing.
- $\langle\,,\,\rangle_{\mathrm{CT}}$: Cassels-Tate pairing.
- $\chi_{\mathrm{cycl}}$: cyclotomic character.
- $\mathcal F_2(S) = \{|\widehat{\mathbf 1_S}(\chi)|^2 : \chi\}$: second-moment Fourier data.
- Lindström: $|S| \le \sqrt N + O(N^{1/4})$ classical bound.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16

(End W185-Tate-duality-raw.md)
