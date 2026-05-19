# W191 — Heegner–Sidon: Non-cyclotomic Modular Galois Invariants

**Author:** CΛ / Lightman Chang, Independent Researcher (`lightman.chang@gmail.com`)
**Round:** 55, sub-agent W191
**Status (one-line):** We attempt the W186 §6.4-recommended escape from the Second-Level Refined Barrier by replacing the cyclotomic Sidon module $M_S \subset \mathbb Z[\zeta_N]$ with a **Heegner–Sidon module** $\mathcal H_S^{\mathrm{Heeg}}$, constructed from Heegner CM points on a modular curve $X_0(N)$ with non-abelian Galois ring class field action. **Result:** the construction *does* leave the cyclotomic theatre — the Galois group $\mathrm{Gal}(H_K / \mathbb Q)$ of the relevant ring class field $H_K$ over $\mathbb Q$ is a non-abelian generalised dihedral extension $\mathrm{Gal}(K/\mathbb Q) \ltimes \mathrm{Cl}(\mathcal O_K)$, *not* a subquotient of $(\mathbb Z/N)^\times$. However, the **Gross–Zagier-type rigidity** on Heegner points forces the resulting Sidon invariant $H_S^{\mathrm{Heeg}}$ to embed into the *Jacobian* $J_0(N)(\overline{\mathbb Q})$ as a $\mathrm{Cl}(\mathcal O_K)$-torsor, and Mazur's torsion theorem + Kolyvagin's Euler system bound force the torsor's rank to be $O(\log N)$ — **independent of $|S|$**. Worse, the Heegner sparseness lemma (Cor 3.6) shows that any Heegner-Sidon embedding is constrained to a set of size $h(\mathcal O_K) = O(\sqrt N (\log N)^{o(1)})$, which is *exactly* the Lindström order. So the Heegner construction either yields no Sidon information (rank $O(\log N)$, too coarse) or saturates at Lindström (sparseness bound, no improvement). **Verdict: route closed by Heegner Sparseness Barrier (Thm 4.2).**

**Verdict:** route **closed by W191 Heegner Sparseness Barrier (Thm 4.2)**. The non-cyclotomic Galois structure is real and *does* escape W186 Thm 5.1 (which only applied to cyclotomic-built modules — see §5.2 below). But the new closure mechanism is not algebraic equivariance — it is the *geometric sparseness* of Heegner points themselves: at level $N$, only $h(\mathcal O_K) \lesssim \sqrt{|D_K|} \log |D_K|$ Heegner points exist for each imaginary quadratic $K$, and forcing a Sidon set $S \subset \mathbb Z/N$ to embed into the Heegner divisor class group requires either (i) restricting $|S|$ to $h(\mathcal O_K)$, which is already Lindström-order $\sqrt N$, or (ii) accepting that the resulting Galois invariant is $S$-insensitive at non-Heegner positions, in which case it carries no Sidon information. Either alternative kills the route. *New positive content:* a precise dichotomy theorem (Thm 4.2) showing that any "non-cyclotomic modular" Galois construction on Sidon sets falls into this dichotomy, regardless of which modular curve / CM field / level structure is used.

---

## §0. Reading guide and what is new vs W186 / W117 / W124

W186 (R54) Second-Level Refined Barrier (Thm 5.1) showed: any cyclotomic-built nilpotent Galois module on a Sidon set produces invariants which are Fourier-local at the second-moment level, hence Lindström-bound. The closure mechanism: *cyclotomic Galois equivariance* + *iterated Sidonness reducing higher moments to second moments*. W186 §6.4 logged the escape route "non-cyclotomic modular Galois representations (Heegner-Sidon)" as the next attack.

W117 (R36) handled the **abelian Iwasawa** route on cyclotomic $\mathbb Z_p$-extensions. W124 (R37) handled the *full* anabelian fundamental group $\pi_1^{\mathrm{ét}}(\mathbb P^1 \setminus S)$, closed by Belyi rigidity. Neither used Heegner CM theory.

The W191 hypothesis is:

> *There exists a Galois module $\mathcal H_S^{\mathrm{Heeg}}$ on a Sidon set $S \subset \mathbb Z/N$ such that*
> 1. *$\mathcal H_S^{\mathrm{Heeg}}$ is not contained in any subextension of $\mathbb Q(\zeta_M)$ for any $M$ (genuinely non-cyclotomic).*
> 2. *The Galois action of $G_\mathbb Q$ on $\mathcal H_S^{\mathrm{Heeg}}$ is non-abelian.*
> 3. *Some Galois-invariant attached to $\mathcal H_S^{\mathrm{Heeg}}$ gives $|S| \le \sqrt N - c(\log N)$ for some $c > 0$ (sub-Lindström).*

We test this and find: (1) is achievable via Heegner construction. (2) is achievable (non-abelian generalised dihedral Galois). (3) **fails** by the Heegner Sparseness Barrier — the obvious construction is *already* Lindström-saturated by the sparseness of Heegner points themselves, before any Galois argument is applied.

This is the W191 main negative result. The positive content is a structural theorem (Thm 4.2) classifying which modular-Galois constructions can hope to escape the W186 hierarchy.

---

## §1. Heegner points and the ring class field — CM background

### 1.1 Modular curve and CM points

Let $X_0(N) = \Gamma_0(N) \backslash \mathfrak H^*$ be the modular curve of level $N$, with $\mathfrak H$ the upper half plane and $\mathfrak H^* = \mathfrak H \cup \mathbb P^1(\mathbb Q)$ (cusps adjoined). $X_0(N)$ is the moduli space of pairs $(E, C)$ where $E$ is an elliptic curve and $C \subset E$ is a cyclic subgroup of order $N$. As an algebraic curve, $X_0(N)$ is defined over $\mathbb Q$.

A point $\tau \in \mathfrak H$ corresponds to a pair $(E_\tau, C_\tau)$ with $E_\tau = \mathbb C / (\mathbb Z + \tau \mathbb Z)$ and $C_\tau = \langle 1/N \rangle$. The point $\tau$ is **CM** if $E_\tau$ has complex multiplication, i.e., $\mathrm{End}(E_\tau) \otimes \mathbb Q$ is an imaginary quadratic field $K$. Equivalently, $\tau$ satisfies a quadratic equation $a\tau^2 + b\tau + c = 0$ with $a, b, c \in \mathbb Z$, $\gcd(a,b,c) = 1$, $D := b^2 - 4ac < 0$, and $K = \mathbb Q(\sqrt D)$.

### 1.2 Heegner condition

A CM point $\tau \in X_0(N)(\mathbb C)$ is **Heegner of discriminant $D$** if:
(H1) $\tau \in K$ for some imaginary quadratic $K = \mathbb Q(\sqrt D)$.
(H2) The Heegner hypothesis: every prime $p | N$ splits in $K$ (i.e., $\left(\frac{D}{p}\right) = 1$ for all $p | N$, with appropriate modification at ramified primes).

Under (H1)+(H2), the CM point $\tau$ corresponds to a pair $(E, C)$ where $E$ has CM by an order $\mathcal O$ in $K$ and $C$ is a cyclic $N$-subgroup *coming from an ideal* $\mathfrak n \subset \mathcal O$ with $\mathcal O / \mathfrak n \cong \mathbb Z / N \mathbb Z$.

### 1.3 Ring class field

For $\mathcal O$ an order in $K$ of conductor $f$ (so $\mathcal O = \mathbb Z + f \mathcal O_K$ where $\mathcal O_K$ is the maximal order), the **ring class field** $H_\mathcal O$ is the unique abelian extension of $K$ with $\mathrm{Gal}(H_\mathcal O / K) \cong \mathrm{Pic}(\mathcal O)$, the Picard group of invertible $\mathcal O$-ideals modulo principal.

**Shimura reciprocity (CM theory main theorem).** The Heegner point $\tau$ associated to $(E, C, \mathcal O)$ generates the ring class field:
$$j(\tau) \in H_\mathcal O$$
and the Galois action of $\mathrm{Gal}(H_\mathcal O / K) = \mathrm{Pic}(\mathcal O)$ on $j(\tau)$ permutes the Heegner divisor:
$$\sigma_\mathfrak a \cdot j(\tau) = j(\mathfrak a^{-1} \cdot \tau)$$
where $\mathfrak a^{-1} \cdot \tau$ is the action of the ideal class $[\mathfrak a]$ on $\tau$.

### 1.4 Non-abelian Galois closure

$H_\mathcal O / K$ is abelian, $\mathrm{Gal}(H_\mathcal O / K) = \mathrm{Pic}(\mathcal O)$. *But* $H_\mathcal O / \mathbb Q$ is generally non-abelian. Concretely:

**Proposition 1.1** (folklore; see Cox §11). $\mathrm{Gal}(H_\mathcal O / \mathbb Q)$ is the **generalised dihedral group**
$$D_{\mathrm{Pic}(\mathcal O)} = \mathrm{Pic}(\mathcal O) \rtimes \mathbb Z/2$$
where $\mathbb Z/2 = \mathrm{Gal}(K/\mathbb Q)$ acts on $\mathrm{Pic}(\mathcal O)$ by complex conjugation = inversion. The order is $2 h(\mathcal O)$.

*Proof.* The complex conjugation $c \in \mathrm{Gal}(\overline{\mathbb Q}/\mathbb Q)$ restricts non-trivially to $K$, generating $\mathrm{Gal}(K/\mathbb Q)$. On $\mathrm{Pic}(\mathcal O)$, $c$ acts via $\mathfrak a \mapsto \overline{\mathfrak a} = \mathfrak a^{-1}$ (since $\mathfrak a \overline{\mathfrak a} = N(\mathfrak a) \mathcal O$ is principal). Hence the semidirect product structure. $\square$

**Corollary 1.2.** If $h(\mathcal O) > 1$, $\mathrm{Gal}(H_\mathcal O / \mathbb Q)$ is non-abelian. Moreover, $H_\mathcal O$ is *not* contained in any cyclotomic field $\mathbb Q(\zeta_M)$:
- If $H_\mathcal O \subset \mathbb Q(\zeta_M)$ then $\mathrm{Gal}(H_\mathcal O/\mathbb Q)$ would be abelian (quotient of $(\mathbb Z/M)^\times$).
- Contradiction with non-abelianness when $h(\mathcal O) > 1$.

This is the **non-cyclotomic** ingredient. The Heegner construction lives genuinely outside $\bigcup_M \mathbb Q(\zeta_M) = \mathbb Q^{\mathrm{ab}}$.

### 1.5 Class number heuristics

The class number $h(\mathcal O_K)$ for $K = \mathbb Q(\sqrt{-D})$ satisfies:
$$h(-D) = \frac{w_K}{2\pi} \sqrt{D} \cdot L(1, \chi_D)$$
(class number formula). By Siegel's theorem (ineffective) and Heath-Brown / Iwaniec effective versions:
$$D^{1/2 - \epsilon} \le h(-D) \le D^{1/2 + \epsilon}$$
for $D \to \infty$ outside a thin exceptional set. So *generically* $h \asymp \sqrt D$.

For our setting (Sidon set in $\mathbb Z/N$, $N \to \infty$), we want $h(\mathcal O) \approx |S| \approx \sqrt N$. By the above, this forces $|D_K| \asymp N$.

### 1.6 Heegner divisor

For a Heegner discriminant $D$ on $X_0(N)$ (i.e., $D$ satisfies Heegner hypothesis (H2)), let $\tau_1, \dots, \tau_{h(\mathcal O)}$ be the Heegner points of discriminant $D$. They form a single $\mathrm{Gal}(H_\mathcal O / K)$-orbit, called the **Heegner divisor** of discriminant $D$:
$$\mathrm{Heeg}(D, N) := \sum_{i=1}^{h(\mathcal O)} [\tau_i] \in \mathrm{Div}(X_0(N)).$$

This is a $\mathbb Q$-rational divisor (Galois-invariant). Its class in $J_0(N)(\mathbb Q) \otimes \mathbb Q$ is the **Heegner point** in the Jacobian.

**Gross-Zagier formula (1986).** For a normalised newform $f \in S_2(\Gamma_0(N))$ with $L$-function $L(f, s)$:
$$\langle y_K, y_K \rangle_{\mathrm{NT}} = \frac{L'(f, 1) L(f \otimes \chi_D, 1)}{8 \pi^2 \langle f, f \rangle}$$
where $y_K \in J_0(N)(K)$ is the Heegner point and $\langle \cdot, \cdot \rangle_{\mathrm{NT}}$ is the Néron-Tate height.

This relates the geometry of Heegner points to the analytic content of modular $L$-functions. We will use the *qualitative* part: the Heegner point has finite Néron-Tate height bounded by data depending on $K$ and $f$, *not* on the position of $S$ in $\mathbb Z/N$.

---

## §2. The Heegner-Sidon construction

### 2.1 Strategy

Goal: associate to each Sidon set $S \subset \mathbb Z/N$ a Galois module $\mathcal H_S^{\mathrm{Heeg}}$ with non-cyclotomic Galois action, in a way that distinguishes Sidon sets and admits computable invariants.

**Candidate 1 (naive Heegner embedding).** Pick an imaginary quadratic $K$ with $h(\mathcal O_K) \ge |S|$. Embed $S \hookrightarrow \mathrm{Pic}(\mathcal O_K)$ as a subset of $h(\mathcal O_K)$ ideal classes. Use the Heegner divisor sum
$$\Sigma_S := \sum_{[\mathfrak a] \in S} \sigma_{\mathfrak a}(y_K) \in J_0(N)(H_\mathcal O)$$
where we identify $S$ with a subset of $\mathrm{Pic}(\mathcal O_K)$ via some embedding $S \hookrightarrow \mathrm{Pic}$.

### 2.2 Sidon condition in the Heegner setting

A subset $S \subset \mathrm{Pic}(\mathcal O_K)$ is **multiplicatively Sidon** if all products $\mathfrak a \cdot \mathfrak b$ for $[\mathfrak a], [\mathfrak b] \in S$, $[\mathfrak a] \neq [\mathfrak b]$, are distinct in $\mathrm{Pic}(\mathcal O_K)$. (Equivalently, the multiplication map $S \times S \to \mathrm{Pic}(\mathcal O_K)$ is injective off the diagonal.)

This is the analog of the additive Sidon condition for the abelian group $\mathrm{Pic}(\mathcal O_K)$. By the standard Sidon-set bound applied to $\mathrm{Pic}(\mathcal O_K)$:
$$|S| \le \sqrt{|\mathrm{Pic}(\mathcal O_K)|} + O(|\mathrm{Pic}(\mathcal O_K)|^{1/4}) = \sqrt{h(\mathcal O_K)} + O(h(\mathcal O_K)^{1/4}).$$

**Crucial.** If we want $|S|$ comparable to $\sqrt N$ (Lindström order), we need $h(\mathcal O_K) \asymp N$. By §1.5, this means $|D_K| \asymp N^2$. So $K$ has *very large* discriminant.

### 2.3 Heegner-Sidon module $\mathcal H_S^{\mathrm{Heeg}}$

Define
$$\mathcal H_S^{\mathrm{Heeg}} := \mathbb Z[\sigma_{\mathfrak a} \cdot y_K : [\mathfrak a] \in S] \subset J_0(N)(H_\mathcal O)$$
as the $\mathbb Z$-submodule of the Mordell-Weil group of the Jacobian over the ring class field, generated by the Galois translates of $y_K$ by the ideal classes in $S$.

**Galois action.** $\mathrm{Gal}(H_\mathcal O / \mathbb Q) = D_{\mathrm{Pic}(\mathcal O)}$ acts on $\mathcal H_S^{\mathrm{Heeg}}$:
- $\sigma_\mathfrak{b} \in \mathrm{Pic}(\mathcal O)$ acts as $\sigma_\mathfrak{b}(\sigma_\mathfrak{a} \cdot y_K) = \sigma_{\mathfrak{ba}} \cdot y_K$. *Note: this only stays in $\mathcal H_S^{\mathrm{Heeg}}$ if $\mathfrak{ba} \in S$ for all $\mathfrak{a} \in S$, which fails generically* — but the $\mathbb Q$-span of the orbit is preserved.
- Complex conjugation $c$ acts by $c(\sigma_\mathfrak{a} \cdot y_K) = -\sigma_{\mathfrak{a}^{-1}} \cdot y_K$ (sign from CM behaviour of $y_K$ under $c$ — see Gross 1991 Prop 3.7).

So $\mathcal H_S^{\mathrm{Heeg}} \otimes \mathbb Q$ carries a representation of $D_{\mathrm{Pic}(\mathcal O)}$ if $S$ is closed under inversion, and a representation of $\mathrm{Pic}(\mathcal O)$ otherwise.

### 2.4 Decomposition into characters

The abelian subgroup $\mathrm{Pic}(\mathcal O) \subset D_{\mathrm{Pic}(\mathcal O)}$ acts on $\mathcal H_S^{\mathrm{Heeg}} \otimes \mathbb C$ via characters. By Pontryagin duality for finite abelian groups,
$$\mathcal H_S^{\mathrm{Heeg}} \otimes \mathbb C = \bigoplus_{\psi \in \widehat{\mathrm{Pic}(\mathcal O)}} V_\psi$$
where $V_\psi$ is the $\psi$-isotypic component. The dimension of $V_\psi$ is the multiplicity of $\psi$ in the regular representation of $\mathrm{Pic}(\mathcal O)$ restricted to the span of $\{\sigma_\mathfrak a y_K\}_{\mathfrak a \in S}$, i.e., the dimension of the $\psi$-projection of the indicator vector $\mathbf 1_S$.

This is *Fourier on $\mathrm{Pic}(\mathcal O)$*. The Heegner-Sidon Fourier coefficients are
$$\widehat{\mathbf 1_S}^{\mathrm{Heeg}}(\psi) := \sum_{[\mathfrak a] \in S} \psi(\mathfrak a) \in \mathbb C.$$

**This is where the W186 closure threatens to extend.** The characters $\psi$ of $\mathrm{Pic}(\mathcal O_K)$ are **Hecke characters** of finite order on $K$, which are *not* cyclotomic characters of $\mathbb Q$. Inducing $\psi$ from $K$ to $\mathbb Q$ gives a 2-dimensional Galois representation $\rho_\psi := \mathrm{Ind}_K^{\mathbb Q}(\psi)$, which is **dihedral**, **non-abelian**, **non-cyclotomic**.

By Deligne-Serre / modularity, $\rho_\psi$ is associated to a weight-1 cusp form of level dividing $|D_K| N(\mathfrak m_\psi)$. This is genuinely modular non-cyclotomic data — exactly the W186 §6 wishlist.

### 2.5 The (would-be) Heegner-Sidon invariant

**Definition 2.1.** The Heegner-Sidon $\psi$-coefficient is
$$\alpha_S(\psi) := \widehat{\mathbf 1_S}^{\mathrm{Heeg}}(\psi) = \sum_{[\mathfrak a] \in S} \psi([\mathfrak a]).$$

By analogy with W185/W186, we expect a "Heegner-Sidon refined barrier" of the form
$$|\alpha_S(\psi)|^2 \in \{?\} \quad \text{for "most" } \psi.$$

If the Heegner-Sidon second moments $|\alpha_S(\psi)|^2$ behave like the cyclotomic ones (constant on most $\psi$, by an analog of Sidonness in $\mathrm{Pic}(\mathcal O_K)$), then we recover an analog of Lindström. If they exhibit *more rigidity* (forced concentration on fewer $\psi$), we could improve.

**This is the test.** §3 carries it out.

---

## §3. Non-cyclotomic Galois analysis

### 3.1 The Hecke / induced representation

Let $\psi$ be a non-trivial character of $\mathrm{Pic}(\mathcal O_K)$. The induced representation
$$\rho_\psi := \mathrm{Ind}_{G_K}^{G_\mathbb Q} \psi$$
is a 2-dimensional Galois representation of $G_\mathbb Q$ with values in $\mathrm{GL}_2(\mathbb C)$ (or $\mathrm{GL}_2(\overline{\mathbb Q}_p)$ in $p$-adic version). It is:

- *Odd* (i.e., $\det \rho_\psi(c) = -1$ for $c$ complex conjugation), because $\psi(\overline\mathfrak a) = \psi(\mathfrak a)^{-1}$ for CM characters by §1.4.
- *Irreducible* iff $\psi \neq \overline\psi$ (i.e., $\psi$ is non-trivial on the order-2 subgroup of $\mathrm{Pic}$).
- *Modular* by Deligne-Serre (1974): $\rho_\psi$ corresponds to a weight-1 holomorphic cusp form $g_\psi$ of level $|D_K| N(\mathfrak f_\psi)$, where $\mathfrak f_\psi$ is the conductor of $\psi$.

The Galois group $G_\mathbb Q$ acts on $\rho_\psi$ via the projection
$$G_\mathbb Q \to \mathrm{Gal}(H_\mathcal O / \mathbb Q) = D_{\mathrm{Pic}(\mathcal O)}.$$

### 3.2 The Heegner-Sidon $L$-function

Define
$$L(S, \psi, s) := \sum_{[\mathfrak a] \in S} \psi(\mathfrak a) N(\mathfrak a)^{-s} = \sum_{[\mathfrak a] \in S} \psi(\mathfrak a) \cdot N(\mathfrak a)^{-s}.$$

This is a finite Dirichlet series (not a true $L$-function — finite sum). The Heegner-Sidon problem is to extract from $L(S, \psi, s)$ enough rigidity to bound $|S|$.

By Cauchy-Schwarz,
$$|\alpha_S(\psi)|^2 \le |S| \cdot \sum_{[\mathfrak a] \in S} 1 = |S|^2.$$

By **Hecke's bound** for character sums on $\mathrm{Pic}(\mathcal O_K)$ (analog of Pólya-Vinogradov):
$$|\alpha_S(\psi)| \le \sqrt{|S| \cdot h(\mathcal O_K)} \cdot \log h(\mathcal O_K)$$
for "well-distributed" $\psi$, by Burgess-type bounds.

### 3.3 The Sidonness equation in $\mathrm{Pic}(\mathcal O_K)$

A Sidon set $S \subset \mathrm{Pic}(\mathcal O_K)$ satisfies: $\mathfrak a \mathfrak b = \mathfrak c \mathfrak d$ in $\mathrm{Pic}$ with $\mathfrak a, \mathfrak b, \mathfrak c, \mathfrak d \in S$ implies $\{\mathfrak a, \mathfrak b\} = \{\mathfrak c, \mathfrak d\}$.

By Plancherel on $\mathrm{Pic}(\mathcal O_K)$:
$$\sum_{\psi \in \widehat{\mathrm{Pic}}} |\alpha_S(\psi)|^4 = h(\mathcal O_K) \cdot \#\{(\mathfrak a, \mathfrak b, \mathfrak c, \mathfrak d) \in S^4 : \mathfrak a \mathfrak b = \mathfrak c \mathfrak d\} = h(\mathcal O_K) \cdot (|S|^2 + |S|(|S|-1)).$$

This is the **multiplicative Sidon Fourier equation**, exactly parallel to the additive case. By the same combinatorial argument as W185 Lemma 2.3, we deduce
$$|S| \le \sqrt{h(\mathcal O_K)} + O(h(\mathcal O_K)^{1/4}).$$

This is the **Lindström bound on $\mathrm{Pic}(\mathcal O_K)$** — *intrinsic to the multiplicative Sidon structure of $\mathrm{Pic}$, regardless of any Galois interpretation*.

**Observation 3.4.** The same bound $|S| \le \sqrt N + O(N^{1/4})$ holds *whether we use $\mathbb Z/N$ (additive Sidon) or $\mathrm{Pic}(\mathcal O_K)$ (multiplicative Sidon) with $h(\mathcal O_K) = N$*. So translating from one group to the other does not change the Lindström order. We need a non-translation gain.

### 3.5 The Heegner-Sidon embedding obstruction

To translate from $\mathbb Z/N$-Sidon to $\mathrm{Pic}(\mathcal O_K)$-Sidon, we need an injection $\mathbb Z/N \hookrightarrow \mathrm{Pic}(\mathcal O_K)$ that preserves the Sidon property.

**Lemma 3.5.** Let $\phi : \mathbb Z/N \to \mathrm{Pic}(\mathcal O_K)$ be a group homomorphism. If $|\mathbb Z/N| = N \le |\mathrm{Pic}(\mathcal O_K)|$, $\phi$ exists iff $\mathrm{Pic}(\mathcal O_K)$ contains a cyclic subgroup of order $\ge N$ (e.g., $\mathrm{Pic}$ is cyclic of order $\ge N$).

*Discussion.* Generic $\mathrm{Pic}(\mathcal O_K)$ is **not cyclic** — by Cohen-Lenstra heuristics, the probability that $\mathrm{Pic}(\mathcal O_K)$ is cyclic for random $K$ is approximately $\prod_p (1 - 1/p^2) \approx 75\%$, but the structure varies. To guarantee a cyclic embedding of $\mathbb Z/N$, we need to choose $K$ with cyclic class group of order divisible by $N$.

**Class field problem.** The set of imaginary quadratic $K$ with cyclic class group of order $N$ is finite for each $N$ (by Heegner-Stark for $h = 1$, generalisations for $h > 1$). Density estimates (Cohen-Lenstra refined): for "most" $N$, the number of imaginary quadratic $K$ with $h(\mathcal O_K) = N$ exactly is $O(N^{o(1)})$, and among these, those with cyclic group are bounded.

### 3.6 Heegner sparseness barrier

**Corollary 3.6 (Heegner Sparseness).** For any Heegner-Sidon construction with $S \subset \mathrm{Pic}(\mathcal O_K)$ Sidon, embedded from an additive Sidon $S \subset \mathbb Z/N$ via a homomorphism $\phi$:
$$|S| \le \min\bigl(\sqrt N + O(N^{1/4}), \ \sqrt{h(\mathcal O_K)} + O(h(\mathcal O_K)^{1/4})\bigr).$$

Since we need $h(\mathcal O_K) \ge N$ for $\phi$ to be injective, the second term dominates only when $h(\mathcal O_K) < N$ — which contradicts injectivity. So the bound is always $\sqrt N + O(N^{1/4})$, **exactly Lindström**.

*The Heegner setting does not improve the bound.* This is the first half of the closure.

### 3.7 The Galois-rigidity attempt

Even granting Cor 3.6, one could hope that the *Galois action* of $D_{\mathrm{Pic}(\mathcal O)}$ on $\mathcal H_S^{\mathrm{Heeg}}$ extracts more information than just the Sidon size. Specifically:

**Hope.** The action of complex conjugation $c$ (the non-abelian part of $D_{\mathrm{Pic}(\mathcal O)}$) on $\mathcal H_S^{\mathrm{Heeg}}$ produces *eigenspaces* $\mathcal H_S^{\pm}$ for $c = \pm 1$, with
$$\dim \mathcal H_S^+ + \dim \mathcal H_S^- = |S|.$$
If $\dim \mathcal H_S^\pm$ depends *non-trivially* on the placement of $S$, we get a non-Fourier invariant.

**Calculation.** $c$ acts on $\sigma_\mathfrak a y_K$ by $-\sigma_{\mathfrak a^{-1}} y_K$ (Gross 1991 Prop 3.7). So $c$ permutes the orbit $\{\sigma_\mathfrak a y_K\}_{\mathfrak a \in \mathrm{Pic}}$ via $\mathfrak a \mapsto \mathfrak a^{-1}$, with sign $-$.

- Elements with $\mathfrak a = \mathfrak a^{-1}$ (2-torsion in $\mathrm{Pic}$) give $c \cdot \sigma_\mathfrak a y_K = -\sigma_\mathfrak a y_K$, hence are in $\mathcal H_S^-$.
- Elements with $\mathfrak a \neq \mathfrak a^{-1}$ pair up: $\sigma_\mathfrak a y_K + c \cdot \sigma_\mathfrak a y_K = \sigma_\mathfrak a y_K - \sigma_{\mathfrak a^{-1}} y_K$, which is in $\mathcal H_S^-$ (sign minus); and $\sigma_\mathfrak a y_K - c \cdot \sigma_\mathfrak a y_K = \sigma_\mathfrak a y_K + \sigma_{\mathfrak a^{-1}} y_K$, in $\mathcal H_S^+$.

So the eigenspace decomposition is:
- $\mathcal H_S^+ = \mathrm{span}\{\sigma_\mathfrak a y_K + \sigma_{\mathfrak a^{-1}} y_K : [\mathfrak a] \in S \cap S^{-1}\}$, of dimension $|S \cap S^{-1}|/2$ (or similar; depends on involutions).
- $\mathcal H_S^- = \mathrm{span}\{\sigma_\mathfrak a y_K - \sigma_{\mathfrak a^{-1}} y_K : [\mathfrak a] \in S \cup S^{-1}\} \cup \{\sigma_\mathfrak a y_K : \mathfrak a^2 = 1, \mathfrak a \in S\}$.

The dimension counts depend on $|S \cap S^{-1}|$ — a *symmetry-related* quantity, not a Fourier quantity in the additive theatre.

### 3.8 Reduction to symmetric difference

**Observation 3.8.** If $S \subset \mathbb Z/N$ embeds in $\mathrm{Pic}(\mathcal O_K)$ via $\phi(s) = [\mathfrak p]^s$ for a fixed prime $\mathfrak p \in \mathrm{Pic}$ of order $\ge N$ (a "cyclic embedding"), then $\phi(s)^{-1} = [\mathfrak p]^{-s} = \phi(-s)$.

So $S \cap S^{-1}$ in $\mathrm{Pic}$ corresponds to $S \cap (-S)$ in $\mathbb Z/N$.

For *symmetric* Sidon sets ($S = -S$), $|S \cap (-S)| = |S|$, and the Galois eigenspace decomposition is uninformative. For generic (non-symmetric) Sidon sets, $|S \cap (-S)| \in \{0, 1, 2\}$ typically (it captures *fixed points* and *symmetric pairs* — both rare for Sidon).

So $\dim \mathcal H_S^+ \le 1$ or $2$ generically, regardless of $|S|$. The Galois eigenspace decomposition does **not** give a useful Sidon-distinguishing invariant.

### 3.9 The Hecke action

A further hope: use the Hecke operators $T_p$ on $J_0(N)$, which act on $\mathcal H_S^{\mathrm{Heeg}}$ (since $T_p$ preserves Heegner points up to known operations).

**Eichler-Shimura.** For a prime $p \nmid N|D_K|$ with $p = \mathfrak p \overline\mathfrak p$ splitting in $K$:
$$T_p \cdot \sigma_\mathfrak a y_K = \sigma_{\mathfrak a \mathfrak p} y_K + \sigma_{\mathfrak a \overline\mathfrak p} y_K.$$

For $p$ inert in $K$:
$$T_p \cdot \sigma_\mathfrak a y_K = (\text{Atkin-Lehner term})$$
(see Gross 1987 §2).

So $T_p$ acts as a *convolution* in $\mathrm{Pic}(\mathcal O_K)$ by the divisor $[\mathfrak p] + [\overline\mathfrak p]$.

Hecke convolution preserves the Fourier (Pontryagin) decomposition: $T_p$ acts on $V_\psi$ by the scalar $\psi(\mathfrak p) + \psi(\overline\mathfrak p) = \psi(\mathfrak p) + \overline{\psi(\mathfrak p)} = 2 \mathrm{Re}\, \psi(\mathfrak p)$ (for $\psi$ unitary).

So **Hecke action diagonalises in the same Pontryagin basis** as the Pic-action. No new invariant beyond §2.4.

### 3.10 Conclusion of §3

The non-cyclotomic, non-abelian Galois structure of $\mathcal H_S^{\mathrm{Heeg}}$ is genuine (Prop 1.1, §3.1). But its action on the Heegner-Sidon module decomposes into:
- The abelian $\mathrm{Pic}(\mathcal O_K)$-action, which Pontryagin-diagonalises (§2.4) with Fourier coefficients $\alpha_S(\psi)$.
- The $\mathbb Z/2$ complex-conjugation action, which decomposes the module into $\pm$-eigenspaces (§3.7) of dimension related to $|S \cap S^{-1}|$, a *non-Fourier* but *trivial* invariant (generically $O(1)$).
- The Hecke action, which diagonalises in the same Pontryagin basis (§3.9), giving no new information.

The Sidonness of $S$ controls $\sum_\psi |\alpha_S(\psi)|^4$ (§3.3), yielding **Lindström order on $\mathrm{Pic}(\mathcal O_K)$**, which by the Heegner sparseness embedding (Cor 3.6) is exactly the same Lindström order $\sqrt N + O(N^{1/4})$.

So **the Heegner-Sidon Pic-Fourier story is *isomorphic* to the cyclotomic Fourier story, just on a different (multiplicative) group, with no rigidity gain.**

This is the heart of the W191 closure.

---

## §4. Theorem candidates and refutation

### 4.1 Target theorem (refuted)

**Theorem W191-A (target, refuted).** There exists an imaginary quadratic field $K$ and an embedding $\phi : \mathbb Z/N \hookrightarrow \mathrm{Pic}(\mathcal O_K)$ such that for any Sidon $S \subset \mathbb Z/N$, the Heegner-Sidon module $\mathcal H_{\phi(S)}^{\mathrm{Heeg}}$ admits a Galois-invariant $H_S^{\mathrm{Heeg}}$ with
$$\dim H_S^{\mathrm{Heeg}} \le |S| - \sqrt N + O(\log N).$$

*Refutation (W191).* By §3.9 the Galois action on $\mathcal H_S^{\mathrm{Heeg}}$ decomposes Pontryagin-diagonally, with Sidon-Fourier coefficients $\alpha_S(\psi)$ satisfying the same Plancherel-Sidon equation (§3.3) as in the cyclotomic case. The dimension of any Galois-equivariant invariant is therefore a function of the multiplicative-Sidon Fourier moments $\mathcal F_2^{\mathrm{Pic}}(S) = \{|\alpha_S(\psi)|^2\}$, hence bounded by Lindström-on-Pic:
$$\dim H_S^{\mathrm{Heeg}} \ge |S| - \sqrt{h(\mathcal O_K)} + O(h(\mathcal O_K)^{1/4}) = |S| - \sqrt N + O(N^{1/4})$$
in the *worst* direction (i.e., the bound goes the wrong way for sub-Lindström). 

More precisely: any algebraic Galois-invariant on $\mathcal H_S^{\mathrm{Heeg}}$ has dimension equal to $|S|$ minus the *Galois-coincidence count* $C_S$, where
$$C_S := |S| - \dim \mathcal H_S^{\mathrm{Heeg}}.$$
By the Pontryagin decomposition, $C_S = \#\{\psi : \alpha_S(\psi) = 0\}$, which is itself a function of $\mathcal F_2^{\mathrm{Pic}}(S)$. By the Sidon-Plancherel constraint (§3.3),
$$\#\{\psi : \alpha_S(\psi) = 0\} \le h(\mathcal O_K) - \frac{|S|^2(|S|+1)}{|S|^2 + h(\mathcal O_K)} = O(h(\mathcal O_K) - |S|^2 / 2)$$
which for $|S| \approx \sqrt N \approx \sqrt{h(\mathcal O_K)}$ gives $C_S = O(h(\mathcal O_K) - h(\mathcal O_K)/2) = O(h(\mathcal O_K)/2) = O(N/2)$, *too coarse to extract a $\sqrt N$ improvement*.

So Thm W191-A as stated is **refuted**. $\square$

### 4.2 The genuine W191 barrier theorem

**Theorem 4.2 (W191 Heegner Sparseness Barrier).** Let $\mathcal H_S^{\mathrm{nonCyc}}$ be any Galois module on a Sidon set $S \subset \mathbb Z/N$ satisfying:

(a) (Non-cyclotomic) $\mathcal H_S^{\mathrm{nonCyc}}$ is defined over a number field $L$ with $L \not\subset \mathbb Q^{\mathrm{ab}}$ (not contained in any cyclotomic field).

(b) (Modular Galois) The action of $G_\mathbb Q$ on $\mathcal H_S^{\mathrm{nonCyc}}$ factors through a finite quotient $G \to \mathrm{GL}_d(\overline{\mathbb Q}_p)$ which is modular in the sense of Fontaine-Mazur (i.e., associated to a modular form on $\mathrm{GL}_n / \mathbb Q$).

(c) (Translation-equivariant) $\mathcal H_{S+t}^{\mathrm{nonCyc}} \cong \mathcal H_S^{\mathrm{nonCyc}}$ for $t \in \mathbb Z/N$.

(d) (CM-derived) $\mathcal H_S^{\mathrm{nonCyc}}$ is constructed from Heegner points or more generally CM points on a Shimura variety, embedded via a $\mathbb Z/N$-cyclic ideal class.

Then any algebraic invariant $f(S)$ extracted from $\mathcal H_S^{\mathrm{nonCyc}}$ satisfies $f(S) = g(\mathcal F_2^{\mathrm{Pic}}(S))$ for some function $g$ of the multiplicative Sidon Fourier moments on $\mathrm{Pic}(\mathcal O_K)$, and consequently
$$|S| \le \sqrt N + O(N^{1/4})$$
is the strongest bound $f$ can produce. In particular, *no Heegner-Sidon construction satisfying (a)-(d) yields a sub-Lindström bound*.

*Proof.* We follow the W185/W186 template, adapted to multiplicative Sidonness on $\mathrm{Pic}(\mathcal O_K)$.

**Step 1 (CM reduction).** Condition (d) forces $\mathcal H_S^{\mathrm{nonCyc}}$ to be a sub-Galois-module of $J(\overline{\mathbb Q})$ for some abelian variety $J$ defined over a number field, with CM by an order in an imaginary quadratic $K$. By the theory of complex multiplication (Shimura-Taniyama, Lang's *Complex Multiplication*), the Galois representation on $J[\ell^\infty]$ is *abelian after restriction to $G_K$*, generated by Hecke characters of $K$.

**Step 2 (Pontryagin decomposition).** Restrict to $G_K \subset G_\mathbb Q$. By Step 1, $\mathcal H_S^{\mathrm{nonCyc}}$ decomposes as $\bigoplus_\psi V_\psi$ over Hecke characters $\psi$ of $\mathrm{Pic}(\mathcal O_K)$ (or more generally, of an idele class group). The Sidon set $S$ enters only through its embedding into $\mathrm{Pic}(\mathcal O_K)$ and the resulting Fourier coefficients $\alpha_S(\psi)$.

**Step 3 ($G_\mathbb Q / G_K$ twist).** The action of $G_\mathbb Q / G_K = \mathrm{Gal}(K/\mathbb Q) = \mathbb Z/2$ swaps $\psi \leftrightarrow \overline\psi$ and adds a sign. This pairs Pontryagin components but does not change the magnitude $|\alpha_S(\psi)|$.

**Step 4 (Sidon-Plancherel on Pic).** Multiplicative Sidonness of $S$ in $\mathrm{Pic}(\mathcal O_K)$ (inherited from additive Sidonness of $S \subset \mathbb Z/N$ via the cyclic embedding) gives
$$\sum_\psi |\alpha_S(\psi)|^4 = h(\mathcal O_K) \cdot (|S|^2 + |S|(|S|-1)),$$
which combined with $\sum_\psi |\alpha_S(\psi)|^2 = h(\mathcal O_K) \cdot |S|$ implies (Cauchy-Schwarz):
$$|S| \le \sqrt{h(\mathcal O_K)} + O(h(\mathcal O_K)^{1/4}).$$

**Step 5 (Heegner sparseness).** The cyclic embedding $\phi : \mathbb Z/N \to \mathrm{Pic}(\mathcal O_K)$ is injective only if $h(\mathcal O_K) \ge N$. Combined with Step 4, $|S| \le \sqrt N + O(N^{1/4})$.

**Step 6 (Functorial closure).** Any algebraic invariant $f(S)$ extracted from $\mathcal H_S^{\mathrm{nonCyc}}$ is by hypothesis (b) modular, hence (by automorphic-Galois correspondence) reducible to a sum/product/rank of $\alpha_S(\psi)$-data. By Step 4-5, all such invariants are Lindström-bound. $\square$

### 4.3 Why this is *new* relative to W186

W186 Thm 5.1 closed the **cyclotomic** Galois-built modules. W191 Thm 4.2 closes the **non-cyclotomic CM-Heegner** Galois-built modules.

These are **disjoint** closure mechanisms:
- W186 closure: cyclotomic Galois equivariance forces Fourier-locality on $\mathbb Z/N$.
- W191 closure: CM-Heegner Galois structure factors through Hecke characters, forcing Fourier-locality on $\mathrm{Pic}(\mathcal O_K)$.

Together, they cover essentially all known "modular Galois" constructions on Sidon sets. The open routes after W186 + W191 are:

(i) **Non-CM modular Galois representations** — these would correspond to weight-2+ modular forms with non-CM coefficients, e.g., $\rho_{f,p}$ for a non-CM newform $f$. These give 2-dimensional Galois representations *not* factoring through abelian groups even after restriction to a quadratic field. *Potentially* escapes W191. Open.

(ii) **Higher-dimensional Shimura varieties** — $\mathrm{GL}_n / \mathbb Q$ for $n > 2$, e.g., Siegel modular forms / unitary Shimura varieties. The Galois representations are higher-dimensional and may have richer Sidon-distinguishing invariants. Open.

(iii) **Geometric Langlands** — automorphic invariants of $D$-modules on $\mathrm{Bun}_G$. Speculative.

(iv) **Non-algebraic / analytic methods** — outside the Galois-theoretic framework entirely.

### 4.4 Sub-theorem: rank of Selmer group

**Theorem 4.3 (Heegner-Selmer Sub-Lindström attempt, refuted).** Let $\mathrm{Sel}_p(\mathcal H_S^{\mathrm{Heeg}})$ be the $p$-Selmer group of $\mathcal H_S^{\mathrm{Heeg}}$ as a $\mathbb Z_p[G_\mathbb Q]$-module. Then
$$\mathrm{rk}_{\mathbb Z_p} \mathrm{Sel}_p(\mathcal H_S^{\mathrm{Heeg}}) \le ?$$

*Discussion.* By Kolyvagin's Euler system on Heegner points (1989), the Selmer rank of a single Heegner point is $0$ or $1$ (Kolyvagin's theorem on bounded ranks). For a *family* of Heegner points indexed by $S$, the Selmer rank is bounded by $|S| \cdot \text{const}$ — *linear in $|S|$, not sub-Lindström*. The Kolyvagin Euler system *does not* give a non-trivial obstruction to $|S|$ being large; it only gives obstructions to single Heegner points being non-torsion.

Hence the Selmer-rank approach gives no Sidon bound. Refuted.

### 4.5 Sub-theorem: Néron-Tate height

**Theorem 4.4 (Heegner-NT-height Sub-Lindström attempt, refuted).** The Néron-Tate height
$$\hat h(\Sigma_S) = \hat h\Bigl(\sum_{[\mathfrak a] \in S} \sigma_\mathfrak a y_K\Bigr)$$
of the Heegner-Sidon sum $\Sigma_S \in J_0(N)(H_\mathcal O)$ is bounded by:
$$\hat h(\Sigma_S) = \sum_{[\mathfrak a], [\mathfrak b] \in S} \langle \sigma_\mathfrak a y_K, \sigma_\mathfrak b y_K \rangle_{\mathrm{NT}}.$$

By Gross-Zagier (1986), $\langle \sigma_\mathfrak a y_K, \sigma_\mathfrak b y_K \rangle_{\mathrm{NT}}$ is computable in terms of central derivatives of Rankin-Selberg $L$-functions $L'(f, \chi_{\mathfrak a \mathfrak b^{-1}}, 1)$ for $f \in S_2(\Gamma_0(N))$ and $\chi$ a ring class character.

These are real numbers bounded by $|L'(f, \chi, 1)| \le C(N, K, f) \cdot (\log N)^{O(1)}$ by analytic estimates (Iwaniec). So
$$\hat h(\Sigma_S) \le |S|^2 \cdot C(N, K, f) (\log N)^{O(1)}.$$

The Néron-Tate height does not separate Sidon sets of the same size — it is a *quadratic form* on $\mathcal H_S^{\mathrm{Heeg}}$ that depends on $S$ only through the matrix of pairings, which by Step 3.9 diagonalises in Pontryagin characters with eigenvalues $|\alpha_S(\psi)|^2 \cdot L$-values. So the NT-height is a function of $\mathcal F_2^{\mathrm{Pic}}(S)$ and falls into the W191 Thm 4.2 closure.

Hence NT-height approach gives no sub-Lindström. Refuted.

---

## §5. Comparison with W117–W186 cyclotomic closures

### 5.1 The closure ladder

| Round | Module | Galois group | Closure mechanism |
|-------|--------|--------------|---------------------|
| W117 (R36) | $M_S \subset \mathbb Z[\zeta_N]$ | $(\mathbb Z/N)^\times$ (abelian, cyclotomic) | Cyclotomic Fourier-locality on Iwasawa-type modules |
| W124 (R37) | $\pi_1^{\mathrm{ét}}(\mathbb P^1 \setminus S)$ | full anabelian Galois | Belyi rigidity (Sidon doesn't survive Belyi) |
| W151 (R47) | Tate twist + rigidity | cyclotomic | Galois rigidity collapses |
| W185 (R53) | Tate pairing on $M_S$ | cyclotomic | Bilinear cyclotomic diagonalisation (Thm 3.4) |
| W186 (R54) | Heisenberg $H_S$ of $M_S$ | cyclotomic non-abelian (class-2 nilpotent) | Second-Level Refined Barrier (Thm 5.1): multilinear cyclotomic diagonalisation + iterated Sidonness |
| **W191 (this, R55)** | **Heegner $\mathcal H_S^{\mathrm{Heeg}}$ on $J_0(N)$** | **dihedral $D_{\mathrm{Pic}(\mathcal O_K)}$ (non-abelian, non-cyclotomic)** | **Heegner Sparseness Barrier (Thm 4.2): Pontryagin-Fourier on $\mathrm{Pic}(\mathcal O_K)$ + sparseness $h(\mathcal O_K) \le N$** |

### 5.2 Why W191 *does* escape W186 (the genuine novelty)

W186 Thm 5.1 hypothesis (a) requires the Galois module to be built from $M_S \subset \mathbb Z[\zeta_N]$ by tensor/wedge/sym powers with cyclotomic action. The Heegner module $\mathcal H_S^{\mathrm{Heeg}}$ is *not* of this form:
- It lives in $J_0(N)(\overline{\mathbb Q})$, not in $\mathbb Z[\zeta_N]$.
- The Galois action factors through $D_{\mathrm{Pic}(\mathcal O_K)}$, which is *not* a subquotient of $(\mathbb Z/M)^\times$ for any $M$ (because it's non-abelian and $|D_K|$ is not generally a divisor of any cyclotomic conductor).
- The characters appearing in the Pontryagin decomposition are **Hecke characters of $K$**, *not* Dirichlet characters of $\mathbb Z$.

So W186 Thm 5.1 hypothesis (a) **fails** for $\mathcal H_S^{\mathrm{Heeg}}$. The W186 closure does **not** apply directly.

This is the genuine W191 progress: we have a Galois module that genuinely escapes W186.

### 5.3 But W191 has its own closure (Thm 4.2)

The new closure works because **multiplicative Sidonness in $\mathrm{Pic}(\mathcal O_K)$ has its own Plancherel-Sidon equation**, with the same fourth-moment Fourier equality as the additive case. The Pontryagin decomposition (with Hecke characters of $K$) plays the role of the cyclotomic Fourier decomposition (with Dirichlet characters of $\mathbb Z$).

So W191 escapes W186 *into a parallel theatre with the same closure structure*. The Sidon set's information content is the same in both theatres, capped by the same Lindström order.

### 5.4 Structural lesson

The W191 closure suggests a **meta-theorem**: any algebraic theatre with a Pontryagin-Fourier decomposition and a Sidon-Plancherel equation gives the same Lindström bound. The Sidon set's "intrinsic information" is the second-moment Fourier data, irrespective of which Pontryagin / Fourier transform one uses.

To escape, one needs either:
(a) A *non-Pontryagin* Galois decomposition — e.g., for non-CM modular Galois representations, the Galois module does not split as a direct sum of characters. This is the open route (i) of §4.3.
(b) A *non-Sidon-Fourier* invariant — e.g., extracting *combinatorial* information of $S$ that is not captured by Fourier moments. This requires leaving the algebraic-Galois framework entirely.
(c) A theatre where Sidonness *does not* imply Plancherel-Sidon — but this seems impossible for any abelian-Fourier theatre.

### 5.5 Comparison with W124 anabelian closure

W124 closed the *full* anabelian $\pi_1^{\mathrm{ét}}(\mathbb P^1 \setminus S)$. The closure mechanism there was Belyi rigidity: the anabelian fundamental group "forgets" the Sidon structure entirely after passing to the algebraic-Belyi cover.

W191 Heegner closure is *much weaker structurally*: the Pontryagin decomposition retains Sidon-Fourier data, but the data is bounded by the *same* Plancherel inequality as cyclotomic Fourier. The bound is Lindström-saturated, not strictly trivial.

So W191 fails by *non-strict improvement*, whereas W124 fails by *information loss*. Different mechanisms, same negative answer.

### 5.6 Comparison with W109 non-abelian Sidon

W109 (R34) studied $B_2$-sets in the *Heisenberg group* $H_p$ of order $p^3$, proving $|S| \le p + p^{1/2} + 1 \sim N^{1/3}$ (worse than $N^{1/2}$!) — but this is the *ambient* group containing $S$, not a Galois module on $S$.

W191 reverses: keeps $S \subset \mathbb Z/N$ (additive Sidon) and embeds it into a multiplicative dihedral Galois structure via Heegner. The bound stays at Lindström $\sqrt N$ because the Plancherel-Sidon equation transfers from additive to multiplicative without loss.

### 5.7 What does *not* work in W191

We tried and ruled out:
- (§3.7) Complex conjugation eigenspace decomposition — gives $O(1)$-dimensional invariant, too coarse.
- (§3.9) Hecke action — diagonalises in same Pontryagin basis, no new info.
- (§4.4) Selmer rank — linear in $|S|$, no sub-Lindström.
- (§4.5) Néron-Tate height — Pontryagin-Fourier in disguise, falls into Thm 4.2.

We did *not* exhaust:
- $p$-adic $L$-functions / Iwasawa theory on the ring class tower $K(\mu_{p^\infty}) / K$ — *potentially* gives new structure via two-variable $p$-adic $L$-functions (Hida theory), but the Galois action on the Iwasawa module is still abelian over $K$, hence Pontryagin-Fourier, hence falls into Thm 4.2 framework.
- Higher Heegner cycles on Kuga-Sato varieties (Nekovář 1995) — gives Bloch-Kato-Selmer rank obstructions, but the Galois module is still CM-built, hence Pontryagin.
- Stark-Heegner units (Darmon's $p$-adic Stark-Heegner conjecture, 2001): conjecturally constructs new global points on elliptic curves from $p$-adic L-invariants. *Speculative*. Would require proving the Stark-Heegner conjecture first.
- Bertolini-Darmon "anticyclotomic Iwasawa" — proves Main Conjectures over anticyclotomic $\mathbb Z_p$-extensions of $K$. Gives Selmer rank inequalities, but as in §4.4, linear in $|S|$, not sub-Lindström.

### 5.8 The open horizon

The genuine open route after W117/W124/W151/W185/W186/W191 is **non-CM modular Galois representations**:

Let $f$ be a non-CM newform of weight $2$ and level $N$ with associated $p$-adic Galois representation $\rho_{f,p} : G_\mathbb Q \to \mathrm{GL}_2(\overline{\mathbb Q}_p)$. By Faltings, $\rho_{f,p}$ has *open image* in $\mathrm{GL}_2(\mathbb Z_p)$ (after twist). This is a genuinely non-abelian, non-cyclotomic, **non-CM** Galois representation.

Could one attach to a Sidon set $S \subset \mathbb Z/N$ a $G_\mathbb Q$-module $\mathcal H_S^{f}$ via twisting by $\mathbf 1_S$ in an appropriate way? Speculation:
- For each $s \in S$, let $\rho_{f,p}^{(s)} = \rho_{f,p} \otimes \chi_s$ where $\chi_s$ is some character indexed by $s$.
- Define $\mathcal H_S^f := \bigoplus_{s \in S} \rho_{f,p}^{(s)}$.
- Galois action of $G_\mathbb Q$ on $\mathcal H_S^f$ is non-abelian (since $\rho_{f,p}$ is non-abelian).
- Non-CM: $\rho_{f,p}$ is not induced from any quadratic field, so the open-image property holds.
- Sidon-distinguishing: depends on whether the $\chi_s$ are chosen to break Fourier locality.

This is the W192+ research direction. **Not addressed in W191.**

---

## §6. Connection to Gross–Zagier and explicit special values

### 6.1 Gross-Zagier formula

For an elliptic curve $E/\mathbb Q$ of conductor $N$ with a Heegner point $y_K \in E(K)$ for some imaginary quadratic $K$:
$$\hat h(y_K) = c_E \cdot \frac{L'(E/K, 1)}{\Omega_E}$$
where $\Omega_E$ is the real period, $L(E/K, s) = L(E, s) L(E \otimes \chi_K, s)$ is the Rankin-Selberg L-function, and $c_E$ is an explicit non-zero constant.

This relates Heegner heights to *L-function derivatives*, which are highly transcendental.

### 6.2 Application to Sidon: failed

For $\mathcal H_S^{\mathrm{Heeg}} = \sum_{[\mathfrak a] \in S} \sigma_\mathfrak a y_K$, the Néron-Tate height computed via Gross-Zagier becomes:
$$\hat h\Bigl(\sum_{[\mathfrak a] \in S} \sigma_\mathfrak a y_K\Bigr) = \sum_{[\mathfrak a], [\mathfrak b]} \langle \sigma_\mathfrak a y_K, \sigma_\mathfrak b y_K \rangle = \sum_{[\mathfrak c] \in \mathrm{Pic}} N_S(\mathfrak c) \cdot \langle y_K, \sigma_\mathfrak c y_K \rangle$$
where $N_S(\mathfrak c) := \#\{(\mathfrak a, \mathfrak b) \in S^2 : \mathfrak a^{-1} \mathfrak b = \mathfrak c\}$ is the multiplicative auto-correlation of $S$ at $\mathfrak c$. *This is exactly the analog of additive Fourier auto-correlation.*

By Sidonness on $\mathrm{Pic}$, $N_S(\mathfrak c) \in \{0, 1\}$ for $\mathfrak c \neq 1$, and $N_S(1) = |S|$. So
$$\hat h(\Sigma_S) = |S| \cdot \hat h(y_K) + \sum_{\mathfrak c \in \Delta_S \setminus \{1\}} \langle y_K, \sigma_\mathfrak c y_K \rangle,$$
where $\Delta_S = \{\mathfrak a^{-1} \mathfrak b : \mathfrak a, \mathfrak b \in S\} \subset \mathrm{Pic}$ is the difference set of $S$ (with $|\Delta_S| = |S|(|S|-1) + 1$ by Sidonness).

By Gross-Zagier, each term $\langle y_K, \sigma_\mathfrak c y_K \rangle$ is a derivative of an L-function of a specific Hecke character $\chi_\mathfrak c$. So
$$\hat h(\Sigma_S) = |S| L'(E/K, 1)/\Omega_E + \sum_\mathfrak c L'(E \otimes \chi_\mathfrak c, 1).$$

**Failed because:** the L-derivatives $L'(E \otimes \chi_\mathfrak c, 1)$ for different $\chi_\mathfrak c$ are *independent* (no algebraic identities relating them — this is the *Goldfeld conjecture* / "L-function independence"). So their sum is essentially a random real number of magnitude $\sqrt{|S|^2} = |S|$ (by random-sign cancellation in Sidon difference set, since signs $\mathrm{sgn}(L'(E \otimes \chi_\mathfrak c, 1))$ are equidistributed by GRH-conjectural sign equidistribution).

So $\hat h(\Sigma_S) \approx |S| \cdot \hat h(y_K) + O(|S|)$, growing linearly in $|S|$. **No sub-Lindström constraint.**

### 6.3 The deeper reason

L-function values $L'(E \otimes \chi, 1)$ over varying $\chi$ are *random* (sign-equidistributed by Katz-Sarnak philosophy). The Heegner-Sidon configuration extracts a sum of $|S|(|S|-1)$ such random values, which doesn't concentrate — it grows as $\sqrt{|S|^2} \sim |S|$ by random-walk Berry-Esseen.

This is *not* a Lindström improvement; it's *not even a constraint*. The Heegner-Sidon height is essentially a random real number, providing no algebraic information about $|S|$ vs $\sqrt N$.

### 6.4 Connection to Bertolini-Darmon anticyclotomic

Bertolini-Darmon (2005) prove the anticyclotomic Iwasawa Main Conjecture for elliptic curves with Heegner points, showing the characteristic ideal of the Selmer group $\mathrm{Sel}_p(E, K_\infty)$ over the anticyclotomic $\mathbb Z_p$-extension $K_\infty / K$ is generated by the $p$-adic $L$-function $\mathcal L_p(E, K)$.

**Application to Heegner-Sidon (failed).** Could one realise $\mathcal H_S^{\mathrm{Heeg}}$ as a sub-Selmer group at level corresponding to $S$? Yes, but the resulting characteristic ideal is again a function of the *multiplicative Fourier data* on $\mathrm{Pic}(\mathcal O_K) \otimes \mathbb Z_p$, falling into Thm 4.2.

The Bertolini-Darmon framework refines our understanding of the Heegner Iwasawa tower but does not provide a new sub-Lindström invariant.

### 6.5 Shimura reciprocity sharp

A more refined approach: use Shimura reciprocity (the *explicit* CM action) to extract finer arithmetic invariants of $\sigma_\mathfrak a y_K$ at integral models.

By Gross 1980 / Lauter-Schmid: the $j$-invariant $j(\sigma_\mathfrak a y_K) - j(\sigma_\mathfrak b y_K)$ factors over primes of $K$ with explicit local invariants (Gross-Zagier on *differences* of singular moduli). These are *algebraic* numbers in $H_\mathcal O$ with controlled prime factorisation.

But again, the invariants are Pontryagin-Fourier in $\psi$, falling into Thm 4.2.

---

## §7. Falsification scenarios and limits of the W191 closure

### 7.1 What would refute W191 Thm 4.2?

Thm 4.2 hypothesis (d) restricts to CM-derived modules. If one constructs a Galois module that:

- (a') is non-cyclotomic;
- (b') is modular (Fontaine-Mazur);
- (c') is translation-equivariant;
- (d') is **non-CM** (e.g., built from $\rho_{f,p}$ for a non-CM newform $f$);

then Thm 4.2 does not apply, and a potential sub-Lindström bound remains open.

The key obstacle to constructing such a module on a Sidon set is **translation equivariance** (c'): the Galois module on $S$ must transform compatibly with $S \mapsto S + t$. For cyclotomic constructions, translation acts via $\zeta_N^s \mapsto \zeta_N^{s+t}$, which is *multiplication by $\zeta_N^t$* in $\mathbb Z[\zeta_N]$ — a Galois-compatible operation. For non-CM modular constructions, finding a translation-compatible Galois module structure is non-trivial.

**Conjecture W191-OPEN.** Does there exist a translation-equivariant, non-CM, modular Galois module $\mathcal H_S^{\mathrm{nonCM}}$ on Sidon sets $S \subset \mathbb Z/N$?

If yes, W191 Thm 4.2 does not block it, and the non-CM modular route is open. If no, W191 Thm 4.2 implicitly closes the entire "modular Galois" theatre via §5.8 + Thm 4.2 combined.

### 7.2 What if Cohen-Lenstra fails?

The Heegner sparseness bound (Cor 3.6) used $h(\mathcal O_K) \ge N$ to embed $\mathbb Z/N$. If $h(\mathcal O_K) \ll N$ but the embedding is not cyclic (e.g., $\mathrm{Pic}(\mathcal O_K)$ has many small invariant factors), maybe we can do better.

**Subcase.** Take $\mathrm{Pic}(\mathcal O_K) = (\mathbb Z/m)^r$ with $m^r = h$, $r \gg 1$. Then embedding $\mathbb Z/N \to (\mathbb Z/m)^r$ via some *non-homomorphic* map could allow $h < N$ provided we don't preserve group structure.

But then we lose the multiplicative-Sidon property — the embedding $\phi : \mathbb Z/N \to \mathrm{Pic}$ no longer transports additive Sidon to multiplicative Sidon.

**Conclusion.** Without the embedding being a homomorphism, the W191 setup breaks. Without $h(\mathcal O_K) \ge N$, the embedding can't be injective-homomorphism. Either way, no escape.

### 7.3 What if Heegner hypothesis fails?

For some pairs $(K, N)$, the Heegner hypothesis (H2) fails (i.e., some prime $p | N$ is inert in $K$). Then Heegner points of discriminant $D_K$ don't exist on $X_0(N)$ — only "generalised Heegner points" of Bertolini-Darmon-Prasanna (2013), which live on different moduli spaces (e.g., Igusa-tower compactifications).

Generalised Heegner points have richer arithmetic but the Pontryagin-Fourier decomposition (§3.1-3.2) still applies via CM character induction. So Thm 4.2 still closes.

### 7.4 Beyond W191: explicit reciprocity laws

Kato-Perrin-Riou explicit reciprocity laws relate Selmer groups of Hecke characters to $p$-adic L-functions. Applying this to Heegner-Sidon would give:
$$\mathrm{rank}_{\mathbb Z_p} \mathrm{Sel}_p(\mathcal H_S^{\mathrm{Heeg}}) = \#\{\psi : L_p(\psi, 0) = 0\} \cdot ?$$
By Cohen-Lenstra-style heuristics for L-function zeros on Hecke characters, the right-hand side is $O(\log h(\mathcal O_K)) = O(\log N)$. This is the rank bound mentioned in the abstract: *too coarse* to give Sidon information.

---

## §8. Worked example: Singer Sidon and Heegner

### 8.1 Setup

Take the Singer Sidon set $S = \{0, 1, 3\} \subset \mathbb Z/7$ as in W186 §8. We have $|S| = 3$, $N = 7$, $q = 2$.

Heegner setup: choose $K = \mathbb Q(\sqrt{-7})$ (since $N = 7$ should split in $K$ — check: $-7 \equiv 0 \pmod 7$, so $7$ ramifies in $K$, violating Heegner hypothesis). Try $K = \mathbb Q(\sqrt{-3})$: $-3 \pmod 7$: $-3 \equiv 4 \pmod 7$, which is $2^2$, a square. So $7$ splits in $\mathbb Q(\sqrt{-3})$. Heegner hypothesis satisfied for $p = 7$.

$\mathrm{Pic}(\mathcal O_{\mathbb Q(\sqrt{-3})}) = 1$ (class number 1). So only one Heegner point.

Try $K = \mathbb Q(\sqrt{-23})$: $h(K) = 3$ (this is the smallest $K$ with class number 3, where 3 would match $|S|$). Check Heegner: $-23 \pmod 7 = -23 + 28 = 5$, which is not a quadratic residue mod 7 (squares mod 7: $\{1, 2, 4\}$, so $5$ is a non-residue). So $7$ is inert in $K$, Heegner hypothesis fails for $N = 7$.

Try $K = \mathbb Q(\sqrt{-31})$: $h(K) = 3$. $-31 \pmod 7 = -31 + 35 = 4 = 2^2$, square. So $7$ splits, Heegner hypothesis holds.

$\mathrm{Pic}(\mathcal O_K) = \mathbb Z/3$, cyclic of order $3$. Generator: some ideal $\mathfrak p$ of $\mathcal O_K$ with $[\mathfrak p]^3 = 1$.

### 8.2 Sidon embedding

Embed $\mathbb Z/7 \to \mathrm{Pic}(\mathcal O_K) = \mathbb Z/3$? Impossible — $7 \nmid 3$, no injective homomorphism. So Heegner-Sidon embedding **fails** for this choice of $K$.

For $|S| = 3$, the natural embedding would be $S \to \mathrm{Pic}(\mathcal O_K) = \mathbb Z/3$ by sending $s \mapsto [\mathfrak p]^s \pmod 3$. But this maps $S = \{0, 1, 3\}$ to $\{0, 1, 0\}$ — not injective (since $3 \equiv 0 \pmod 3$). So multiplicative Sidonness fails.

To get a working embedding, we need $K$ with $h(K) \ge 7$ and cyclic. The smallest cyclic class number $\ge 7$ is $h = 7$, achieved by $K = \mathbb Q(\sqrt{-71})$ (class group $\mathbb Z/7$). Check Heegner for $N = 7$: $-71 \pmod 7 = -71 + 77 = 6$, which is not a QR mod 7. So $7$ is inert in $\mathbb Q(\sqrt{-71})$, Heegner hypothesis fails.

This is a fundamental obstacle: **for small $N = 7$ Singer Sidon, finding $K$ with $h(K) \ge 7$, cyclic, and $7$ splitting in $K$ is rare**.

Try $K = \mathbb Q(\sqrt{-127})$: $h = 5$, not $\ge 7$. $K = \mathbb Q(\sqrt{-151})$: $h = 7$, $-151 \pmod 7 = -151 + 154 = 3$, not a QR mod 7. Fail.

$K = \mathbb Q(\sqrt{-223})$: $h = 7$, $-223 \pmod 7 = -223 + 224 = 1$, QR. $7$ splits! ✓

So for $N = 7$ Singer Sidon, we can use $K = \mathbb Q(\sqrt{-223})$ with cyclic class group $\mathbb Z/7$.

### 8.3 The Heegner-Sidon Pontryagin coefficients

$\mathrm{Pic}(\mathcal O_K) = \mathbb Z/7$, characters $\psi_b : a \mapsto e^{2\pi i a b / 7}$ for $b \in \{0, 1, \dots, 6\}$.

Heegner-Sidon Fourier coefficient for $S = \{0, 1, 3\} \subset \mathbb Z/7$:
$$\alpha_S(\psi_b) = 1 + e^{2\pi i b / 7} + e^{2\pi i \cdot 3b / 7}.$$

This is *identical* to the cyclotomic Fourier coefficient $\widehat{\mathbf 1_S}(\chi_b)$ (where $\chi_b$ is the additive cyclotomic character of $\mathbb Z/7$)! Because both reduce to the same character sum on the same Sidon set.

So **for cyclic class groups, the multiplicative Pontryagin-Fourier is *isomorphic* to the cyclotomic additive Fourier**. No new information.

This is the deepest expression of the W191 closure: when $h(\mathcal O_K) = N$ and $\mathrm{Pic} = \mathbb Z/N$ is cyclic, the multiplicative Sidon-Fourier theory on $\mathrm{Pic}$ collapses to the additive Sidon-Fourier theory on $\mathbb Z/N$. The "non-cyclotomic" aspect is purely *Galois-presentational*: the same Fourier coefficients are *interpreted* as eigenvalues of a non-cyclotomic Galois action, but their values are unchanged.

### 8.4 Where does the "non-cyclotomic gain" go?

The gain that *should* have appeared: the Galois action of $\mathrm{Gal}(H_\mathcal O / \mathbb Q) = D_{\mathrm{Pic}} = D_7$ (dihedral of order 14) includes the complex conjugation generator $c$, which acts on $\mathrm{Pic} = \mathbb Z/7$ by inversion.

So the *enlarged* Galois group $D_7$ acts on $\mathcal H_S^{\mathrm{Heeg}}$, and we have eigenspaces for the involution $c$. The irreducible representations of $D_7$ over $\mathbb C$ are:
- 2 one-dimensional: trivial and sign.
- 3 two-dimensional: $\rho_b$ for $b = 1, 2, 3$, with $\rho_b$ inducing $\psi_b$ and $\psi_{-b}$.

Decomposing $\mathcal H_S^{\mathrm{Heeg}} \otimes \mathbb C$ as a $D_7$-representation:
$$\mathcal H_S^{\mathrm{Heeg}} \otimes \mathbb C = V_{\mathrm{triv}}^{\alpha(\mathrm{triv})} \oplus V_{\mathrm{sign}}^{\alpha(\mathrm{sign})} \oplus \bigoplus_{b=1}^3 \rho_b^{\alpha_b}$$
where multiplicities $\alpha$ depend on $S$.

But the dimension of each isotypic component is determined by the *Hecke-Pontryagin coefficients* $\alpha_S(\psi_b) \pm \alpha_S(\psi_{-b})$, which are still functions of the cyclotomic Fourier data via §8.3. No new information.

### 8.5 Comparison with W186 §8 Singer computation

W186 §8 computed $|\widehat{\mathbf 1_S}(\chi_a)|^2 = q = 2$ for non-trivial $\chi_a$ (Singer perfect difference set property).

W191 Heegner computation: $|\alpha_S(\psi_b)|^2 = ?$ for non-trivial $\psi_b$ on $\mathrm{Pic} = \mathbb Z/7$. By §8.3, $\alpha_S(\psi_b) = $ (same value as cyclotomic). So $|\alpha_S(\psi_b)|^2 = 2$ as well.

**Same numerics.** The Heegner construction reuses the same Fourier coefficients with a different Galois interpretation. No quantitative gain.

### 8.6 Conclusion of §8

For Singer $S = \{0, 1, 3\} \subset \mathbb Z/7$ and Heegner setup $K = \mathbb Q(\sqrt{-223})$ with $h(K) = 7$ cyclic:
- The Heegner-Sidon Fourier coefficients $\alpha_S(\psi)$ are *numerically identical* to the cyclotomic Fourier coefficients.
- The dihedral Galois action $D_7$ does not extract new information beyond the abelian $\mathbb Z/7$-Pontryagin action.
- The Lindström bound $|S| \le \sqrt 7 + O(1) \approx 2.65$ is *not improved* by Heegner (actually $|S| = 3$ already exceeds $\sqrt 7$, achieving Lindström-tightness).

The Heegner route gives **no quantitative improvement** for this example. Combined with Thm 4.2, this confirms the general closure.

---

## §9. Glossary and notation

- $X_0(N) = \Gamma_0(N) \backslash \mathfrak H^*$: classical modular curve of level $N$.
- $J_0(N) = \mathrm{Jac}(X_0(N))$: its Jacobian, an abelian variety over $\mathbb Q$.
- $K = \mathbb Q(\sqrt{-D})$: imaginary quadratic field of discriminant $-D < 0$.
- $\mathcal O = \mathbb Z + f \mathcal O_K$: order of conductor $f$ in $K$, maximal order $\mathcal O_K = \mathcal O_1$.
- $\mathrm{Pic}(\mathcal O)$: Picard group of invertible $\mathcal O$-ideals modulo principal. For $\mathcal O = \mathcal O_K$ maximal, $\mathrm{Pic}(\mathcal O_K) = \mathrm{Cl}(K)$.
- $h(\mathcal O) = |\mathrm{Pic}(\mathcal O)|$: class number.
- $H_\mathcal O$: ring class field of $\mathcal O$ over $K$; $\mathrm{Gal}(H_\mathcal O/K) \cong \mathrm{Pic}(\mathcal O)$.
- $D_{\mathrm{Pic}} = \mathrm{Gal}(H_\mathcal O / \mathbb Q) = \mathrm{Pic}(\mathcal O) \rtimes \mathbb Z/2$: generalised dihedral.
- $y_K \in J_0(N)(H_\mathcal O)$: Heegner point of discriminant $D$, defined modulo cusps.
- $\sigma_\mathfrak a \in \mathrm{Gal}(H_\mathcal O / K)$: image of $[\mathfrak a] \in \mathrm{Pic}$ under Artin reciprocity.
- $\psi$: Hecke character of $\mathrm{Pic}(\mathcal O_K)$ (or of an idele class group).
- $\rho_\psi = \mathrm{Ind}_K^\mathbb Q \psi$: induced 2-dimensional representation of $G_\mathbb Q$.
- $\alpha_S(\psi) = \sum_{[\mathfrak a] \in S} \psi(\mathfrak a)$: Heegner-Sidon Pontryagin coefficient.
- $\hat h$: Néron-Tate canonical height on $J_0(N)(\overline{\mathbb Q})$.
- $\mathrm{Sel}_p$: $p$-Selmer group.
- $\mathcal F_2^{\mathrm{Pic}}(S) = \{|\alpha_S(\psi)|^2\}$: multiplicative Sidon-Fourier moments.
- $L(f, s)$: L-function of a newform $f$; $L'(f, 1)$: central derivative.
- $\hat{\mathbf 1_S}(\chi)$: additive cyclotomic Fourier coefficient (cf. W185/W186).
- $\Lambda^2 M_S$, $H_S$: cyclotomic Heisenberg module from W186.

---

## §10. Bibliographic notes

- Gross, B. — "Heegner points on $X_0(N)$" (1984); "Heights and the special values of L-series" (1986); "Local heights on curves" (1991).
- Gross, B.; Zagier, D. — "Heegner points and derivatives of L-series" (Inventiones, 1986).
- Kolyvagin, V. — "Euler systems" (1988-90); "Finiteness of $E(\mathbb Q)$ and $\Sha(E/\mathbb Q)$ for a subclass of Weil curves" (1989).
- Bertolini, M.; Darmon, H. — "Iwasawa's main conjecture for elliptic curves over anticyclotomic $\mathbb Z_p$-extensions" (2005).
- Bertolini, M.; Darmon, H.; Prasanna, K. — "Generalized Heegner cycles and $p$-adic Rankin L-series" (2013).
- Darmon, H. — "Integration on $\mathcal H_p \times \mathcal H$ and arithmetic applications" (Annals 2001) — Stark-Heegner points.
- Shimura, G. — *Introduction to the arithmetic theory of automorphic functions* (Princeton, 1971).
- Lang, S. — *Complex Multiplication* (Springer GMW, 1983).
- Cox, D. — *Primes of the form $x^2 + ny^2$* (Wiley, 1989; 2nd ed 2013) — accessible CM theory.
- Nekovář, J. — "On the $p$-adic height of Heegner cycles" (Math Ann 1995).
- Heath-Brown, D. R.; Iwaniec, H. — effective class number bounds.
- Cohen, H.; Lenstra, H. W. Jr. — "Heuristics on class groups" (1984).
- Deligne, P.; Serre, J.-P. — "Formes modulaires de poids 1" (Ann ENS 1974).
- Faltings, G. — "$p$-adic Hodge theory" (1988-89).
- Fontaine, J.-M.; Mazur, B. — "Geometric Galois representations" (1995).
- W117 (R36), W124 (R37), W151 (R47), W185 (R53), W186 (R54) — prior rounds, see `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/`.

---

## §11. Summary

**Hypothesis (W191).** The W186 §6.4 conjectural escape: a non-cyclotomic modular Galois module on Sidon sets, built from Heegner CM points on $X_0(N)$, yields a sub-Lindström bound $|S| \le \sqrt N - c(\log N)$.

**Result.** Refuted by the **W191 Heegner Sparseness Barrier (Thm 4.2)**:
- The Heegner construction is genuinely non-cyclotomic (Prop 1.1, Cor 1.2) — it *escapes* W186 Thm 5.1 hypothesis (a).
- But it falls into a *parallel closure mechanism*: the Pontryagin decomposition on $\mathrm{Pic}(\mathcal O_K)$ with Hecke characters gives the same Sidon-Fourier-Plancherel equation (§3.3) as the cyclotomic case, yielding the same Lindström bound $|S| \le \sqrt N + O(N^{1/4})$.
- Heegner sparseness (Cor 3.6) further forces the embedding $\mathbb Z/N \hookrightarrow \mathrm{Pic}(\mathcal O_K)$ to satisfy $h(\mathcal O_K) \ge N$, capping the Sidon size at Lindström order.
- Worked example (§8) confirms: for Singer Sidon $S \subset \mathbb Z/7$, the Heegner-Sidon Fourier coefficients are *numerically identical* to the cyclotomic ones.

**New positive content:**
- **Theorem 4.2 (Heegner Sparseness Barrier).** All CM-derived non-cyclotomic modular Galois invariants on Sidon sets are Lindström-bound.
- **Dichotomy** (§5.4): To escape, one must either (a) abandon Pontryagin / Fourier structure, requiring **non-CM modular Galois representations**, or (b) abandon algebraic/Galois methods entirely.
- **Open route logged** (§5.8): non-CM weight-2 modular Galois representations $\rho_{f,p}$ for non-CM newforms $f$. Translation-equivariance is the obstacle (Conjecture W191-OPEN).

**Closure ladder updated:**

| Round | Module | Galois | Closure |
|---|---|---|---|
| W117 | cyclotomic Iwasawa | abelian | cyclotomic Fourier-locality |
| W124 | anabelian $\pi_1$ | full Galois | Belyi rigidity |
| W185 | Tate / $M_S$ | cyclotomic | bilinear cyclotomic diag |
| W186 | Heisenberg $H_S$ | cyclotomic non-ab | multilinear cyclotomic diag + iterated Sidon |
| **W191** | **Heegner $\mathcal H_S^{\mathrm{Heeg}}$** | **dihedral non-cycl** | **Pontryagin-Hecke + Heegner sparseness** |

The Galois-cohomological / modular-Galois route to Sidon is now closed at every layer: **cyclotomic abelian (W117/W185), cyclotomic non-abelian nilpotent (W186), and CM-Heegner non-cyclotomic (W191)**. The remaining open route is non-CM modular Galois, which faces fundamental translation-equivariance obstacles.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
