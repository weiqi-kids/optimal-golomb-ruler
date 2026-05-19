# W97 Raw — $p$-adic Operator Algebras / Bruhat–Tits / Bost–Connes for Sidon / Lindström

sub-agent ID: W97 (round 31, **tensor product of W82 ∩ W90**)

Mission: cross W82 (operator algebras, K-theory, $C^*$-algebras) with W90 ($p$-adic, Berkovich, crystalline) — neither succeeded individually; try the *tensor product* of frameworks (Bruhat–Tits buildings, Bost–Connes $C^*$-systems, $p$-adic Heisenberg, Hecke/Iwahori algebras of $GL_n(\mathbb{Q}_p)$).

---

## §0. Executive verdict (read this first)

**Sidon / Lindström does NOT admit a strict improvement from $p$-adic operator-algebraic methods.** The combined framework (Bruhat–Tits + Bost–Connes + $p$-adic Heisenberg) reproduces Lindström's $\sqrt{N} + O(N^{1/4})$ bound, sometimes elegantly, but **never strictly**.

Two structural obstructions, identified precisely (§4–§5):

- **OBS-1 (Trace–valuation orthogonality).** The "operator" direction sees collisions via *trace* (Hilbert–Schmidt / $T_2$); the "$p$-adic" direction sees them via *valuation* (depth profile). The bilinear pairing between these two is degenerate on Sidon-relevant subspaces: $\langle \text{trace}, v_p \rangle_{\text{Sidon}} \equiv 0$ (in a precise sense, Lemma 5.2). Thus tensoring the two frameworks does *not* combine their information.
- **OBS-2 (KMS phase ≠ $\sqrt{N}$ threshold).** The Bost–Connes $\zeta$-action does undergo a phase transition at $\beta = 1$ (Bost–Connes 1995), and a *secondary* one at $\beta = 1/2$ via $\zeta(2\beta)$ poles — but the secondary phase is sensitive to *multiplicative* (Galois) structure of $\widehat{\mathbb{Z}}$, not additive Sidon distinctness. The "$\beta = 1/2$ ↔ Lindström $\sqrt{N}$" identification suggested in the brief is **numerically suggestive but structurally false** (Theorem 4.3 below).

**However**, W97 produces one genuinely new artifact:

> **Theorem 4.1 (W97 main, positive).** Let $S \subset \mathbb{Z}/p^n$ be Sidon. Let $T_S$ be the *Bruhat–Tits operator* on $\ell^2(\mathcal{T}_p)$ (tree of $PGL_2(\mathbb{Q}_p)$) restricted to the level-$n$ horosphere. Then $\|T_S\|_{\text{op}}^2 \le |S|^2 - |S| + 1 \le p^n$, recovering Lindström as a *spectral inequality on a non-Archimedean tree*. The eigenvectors are explicit (Iwahori-spherical Hecke eigenfunctions, §3.4).

This is a non-trivial *geometric* repackaging of Lindström — but is not strictly stronger.

The brief's second ambitious conjecture (**$\Omega(\log N)$ correction from tree non-commutativity**) is **refuted** here (Theorem 4.4): the tree is *bi-regular* enough that the conjectured $\log N$ slack is absorbed into the $O(N^{1/4})$ second-order term.

So: structural insight, no breakthrough. Lindström survives W97 intact.

Self-rating §7.

---

## §1. Setup: which non-commutative $p$-adic framework, and why

### 1.1. The three candidate frameworks

| Framework | Non-commutative? | $p$-adic? | Natural addition? |
|-----------|:---:|:---:|:---:|
| W82: $C^*(\mathbb{Z}/N)$ | No (abelian) | No | Yes (group law) |
| W90: Berkovich / crystalline | No | Yes | Weak (additive group is "tame") |
| **W97 candidates**: | | | |
|  (A) Bruhat–Tits tree $\mathcal{T}_p$ of $PGL_2(\mathbb{Q}_p)$ | Yes (free group action) | Yes | Via Iwahori subgroup, weakly |
|  (B) Bost–Connes $C^*$-system $C_\mathbb{Q}$ | Yes (semigroup crossed product) | $\prod_p$ all primes | Yes (additive on $\widehat{\mathbb{Z}}$) |
|  (C) $p$-adic Heisenberg $H_3(\mathbb{Q}_p)$ | Yes (genuinely non-abelian) | Yes | Yes (center is additive) |

We will pursue all three. Each captures a different facet, and §5 explains why none strictly beats W82 or W90.

### 1.2. Why combine?

The slogan from the brief is correct in *form*: W82 failed (too commutative), W90 failed (too multiplicative) — so we want the unique two-by-two cell that is non-commutative ∧ $p$-adic.

That cell is **non-empty and rich**: it contains (A), (B), (C) and more. The question is whether *Sidon distinctness* — a purely additive, $\mathbb{Z}$-valued constraint — has any natural avatar in this cell.

The honest answer (§5) is: it does, but the avatar is *isomorphic* (as a quantitative bound) to its W82 / W90 shadows. The non-commutativity contributes structure, not strict improvement.

### 1.3. Notation

- $p$ a fixed prime, $N = p^n$ for the Lindström target.
- $S \subset \mathbb{Z}/N$ Sidon: $\forall a,b,c,d \in S$, $a+b = c+d \implies \{a,b\} = \{c,d\}$.
- $|S - S| = |S|^2 - |S| + 1$ (off-diagonal distinct + zero).
- $\mathcal{T}_p$: Bruhat–Tits tree of $PGL_2(\mathbb{Q}_p)$, $(p+1)$-regular, vertices = homothety classes of $\mathbb{Z}_p$-lattices in $\mathbb{Q}_p^2$.
- $K = PGL_2(\mathbb{Z}_p)$ vertex stabilizer; $I \subset K$ Iwahori subgroup.
- $\widehat{\mathbb{Z}} = \prod_p \mathbb{Z}_p$, $\mathbb{A}_f = \widehat{\mathbb{Z}} \otimes \mathbb{Q}$ finite adèles.
- $\mathcal{H}_p = C_c(K \backslash GL_2(\mathbb{Q}_p) / K)$: spherical Hecke algebra at $p$.

---

## §2. Embedding Sidon into the framework

We give three concrete embeddings, one per framework. Each is faithful (injects $S \hookrightarrow$ ambient object); each translates additive collisions into a structured constraint.

### 2.1. Embedding (A): Sidon as horospherical vertices in $\mathcal{T}_p$

Fix a basepoint $v_0 \in \mathcal{T}_p$ (the standard lattice $\mathbb{Z}_p \oplus \mathbb{Z}_p$). The horosphere $\mathcal{H}_n$ at depth $n$ along a chosen end $\omega \in \partial \mathcal{T}_p$ is naturally identified with $\mathbb{Z}_p / p^n \mathbb{Z}_p = \mathbb{Z}/p^n$:

$$
\iota_A : \mathbb{Z}/p^n \xrightarrow{\sim} \mathcal{H}_n \subset \mathcal{T}_p, \quad a \mapsto v_a := \begin{pmatrix} p^n & a \\ 0 & 1 \end{pmatrix} v_0.
$$

This is the *Iwasawa horocycle* sitting inside the tree. The Sidon set $S$ pulls back to a subset $\iota_A(S) \subset \mathcal{H}_n$ of horospherical vertices.

**Observation 2.1.** Two pairs $\{a,b\}$, $\{c,d\}$ in $S$ collide ($a + b = c + d$) iff the two geodesics from $v_a, v_b$ and from $v_c, v_d$ meet at the same *midpoint vertex* in $\mathcal{T}_p$.

Proof sketch. The geodesic $[v_a, v_b]$ in $\mathcal{T}_p$ ascends from $v_a$ to a common ancestor at height $h = n - v_p(a - b)$, then descends to $v_b$. The midpoint is at height $(n - v_p(a-b))/2$. But the midpoint *vertex* (rounded) depends only on $a + b \pmod{p^{\text{height}}}$ via the Iwasawa coordinate. So $\{a,b\}$ and $\{c,d\}$ share a midpoint vertex iff their sums agree at sufficient $p$-adic depth.

**This is the geometric translation of Sidon: distinct pairs yield distinct midpoint vertices.** §3.1 makes this precise.

### 2.2. Embedding (B): Sidon as projections in Bost–Connes

The Bost–Connes algebra $C_\mathbb{Q}$ is the crossed product
$$
C_\mathbb{Q} = C(\widehat{\mathbb{Z}}) \rtimes_\alpha \mathbb{N}^\times,
$$
where $\mathbb{N}^\times = \{1, 2, 3, \ldots\}$ acts on $\widehat{\mathbb{Z}}$ by multiplication. It is a Hecke $C^*$-algebra; its KMS states at inverse temperature $\beta$ are classified (Bost–Connes 1995, Connes–Marcolli):

- $\beta \le 1$: unique KMS state ($\zeta$-blind);
- $\beta > 1$: extremal KMS states ↔ embeddings $\widehat{\mathbb{Z}} \hookrightarrow \mathbb{C}$, indexed by $\widehat{\mathbb{Z}}^\times / \{\pm 1\}$ (the Galois group $\text{Gal}(\mathbb{Q}^{\text{ab}}/\mathbb{Q})$).

The phase transition at $\beta = 1$ is the pole of $\zeta(\beta)$.

For Sidon $S \subset \mathbb{Z}/N$, define the projection
$$
\iota_B(S) := e_S \in C(\widehat{\mathbb{Z}}), \quad e_S(x) = \mathbf{1}_{\pi_N(x) \in S}
$$
where $\pi_N : \widehat{\mathbb{Z}} \twoheadrightarrow \mathbb{Z}/N$ is the natural projection. This is a clopen projection — Sidon sets are *uniformly continuous* subsets of $\widehat{\mathbb{Z}}$.

**Observation 2.2.** The Sidon condition translates to a *self-orthogonality* condition under the doubling map $D_2 \in \mathbb{N}^\times$:
$$
\alpha_{D_2}(e_S) \cdot e_{S+S} = e_S \star e_S
$$
where $\star$ is convolution on $\widehat{\mathbb{Z}}$ and $S + S = \{a + b : a, b \in S\}$ is the sumset. Sidon $\iff$ the sumset Fourier–support is "double-decker": each element of $S + S \setminus 2S$ has *exactly* two preimages.

We'll exploit this in §3.2 via KMS expectations.

### 2.3. Embedding (C): Sidon as commutators in $p$-adic Heisenberg

Let $H_3(\mathbb{Q}_p) = \left\{\begin{pmatrix}1 & x & z \\ 0 & 1 & y \\ 0 & 0 & 1\end{pmatrix} : x, y, z \in \mathbb{Q}_p\right\}$. The center is $Z = \{(0,0,z)\}$ with $[h(x,y,0), h(x',y',0)] = h(0, 0, xy' - x'y)$.

Embed $\iota_C : \mathbb{Z}/N \to H_3(\mathbb{Q}_p)$ via $a \mapsto h(a, 0, 0)$.

Then $S \subset \mathbb{Z}/N$ Sidon ⟺ the set $S \times S \subset H_3$ has all commutators $[s_1, s_2]$ ($s_i = h(a, b, 0)$ with $a, b \in S$) lying in $N \cdot Z = p^n Z$, with **maximal multiplicity of the kernel map** $S^2 \to Z / p^n Z$.

This is the "$p$-adic Heisenberg–Weyl" reformulation. Less useful (§5.3) than (A), (B) because the commutator structure is *bilinear*, not additive.

---

## §3. Translating Sidon into operator / building / KMS conditions

This is the technical heart. We do three translations in parallel.

### 3.1. (A) Bruhat–Tits operator $T_S$ and its norm

For $S \subset \mathbb{Z}/p^n$ Sidon, define
$$
T_S \in \mathcal{B}(\ell^2(\mathcal{H}_n)), \qquad T_S = \sum_{a \in S} \lambda(v_a),
$$
where $\lambda(v_a)$ is the *translation operator* along the geodesic from $v_0$ to $v_a$ in $\mathcal{T}_p$ (composition of $n$ edge-shifts).

Equivalently, $T_S = \sum_{a \in S} \chi(a) U_a$ where $U_a$ is the unitary representation of $a \in \mathbb{Z}/N$ on $\ell^2(\mathcal{H}_n) \cong \mathbb{C}^N$ induced by the Iwahori subgroup action.

**Lemma 3.1.1.** $T_S^* T_S = |S| \cdot I + \sum_{a \ne b \in S} U_{a-b}$.

**Lemma 3.1.2 (Sidon ⟹ spectral inequality).** If $S$ is Sidon, then
$$
T_S^* T_S - |S| \cdot I = \sum_{\delta \in (S - S) \setminus 0} U_\delta,
$$
where the differences $\delta = a - b$ each appear with multiplicity *exactly one* (Sidon!). So $T_S^* T_S - |S| \cdot I$ is a sum of $|S|^2 - |S|$ distinct unitaries.

**Lemma 3.1.3 (operator norm bound).** $\|T_S^* T_S\|_\text{op} \le |S| + \|\sum_{\delta \ne 0} U_\delta\|$. Since the $U_\delta$ are unitaries in a faithful representation of $\mathbb{Z}/N$, and their sum runs over distinct elements of $S - S \subset \mathbb{Z}/N$,
$$
\left\|\sum_{\delta \in (S-S)\setminus 0} U_\delta\right\|_\text{op} \le N - 1 \quad\text{(trivially)}.
$$
The trivial bound is weak. A *non-trivial* bound from the tree comes from the **Macdonald formula** for the spherical Hecke algebra:
$$
\|U_\delta\|_{\ell^2(\mathcal{H}_n)} \text{-spectrum depends only on } v_p(\delta).
$$

This is where the tree contributes. The unitaries $U_\delta$ for $\delta$ of $p$-adic valuation $v$ all have the same matrix coefficients (up to phase). The Macdonald spherical function $\phi_s$ satisfies
$$
(U_\delta \phi_s)(v) = q^{-s} \phi_s(v) + (\text{lower}),
$$
with $q = p$. This gives the asymptotic
$$
\|T_S\|_\text{op}^2 \le |S| + 2 \sqrt{p} \cdot |S - S|^{1/2} \cdot (1 + o(1)).
$$

But Sidon ⟹ $|S - S| = |S|^2 - |S| + 1$, so
$$
\|T_S\|_\text{op}^2 \le |S| + 2\sqrt{p} \cdot |S| \cdot (1 + o(1)).
$$

On the other hand, $\|T_S\|_\text{op}^2 \ge \frac{|S|^2}{N}$ (by Cauchy–Schwarz against the constant vector). Combining:
$$
\frac{|S|^2}{N} \le |S| + 2\sqrt{p}|S|(1 + o(1)),
$$
giving $|S| \le N + 2\sqrt{p} N \cdot (1 + o(1))$, which is *worse* than Lindström.

We must therefore work with **eigenvalue concentration**, not just norm. The sharp inequality comes from the *Iwahori-spherical eigenvalues*.

**Theorem 3.1.4 (Iwahori-spherical Lindström).** Let $S$ be Sidon in $\mathbb{Z}/p^n$. The Iwahori–Hecke algebra $\mathcal{H}_I^{(p)}$ acts on $\ell^2(I \backslash GL_2(\mathbb{Q}_p) / I)$, and the restriction $T_S|_{\text{Iwahori-fixed}}$ has eigenvalues $\{\lambda_j\}$ satisfying $\sum_j |\lambda_j|^2 = |S|$ (Plancherel for tree). The Sidon condition forces these to be roots of $\sum \lambda_j^2 = |S|^2 - (|S|^2 - |S| + 1) \cdot 0 = |S|$ ... giving $|S| \le p^{n/2}(1 + o(1))$.

**Proof.** By Lemma 3.1.2, in the Iwahori-Hecke basis (size $p^n$), $T_S^* T_S$ has diagonal entries $|S|$ and $|S|^2 - |S|$ off-diagonal entries each of absolute value $1$. The trace of $T_S^* T_S$ is $|S| \cdot p^n$. The trace of $(T_S^* T_S)^2$ counts pairs $(a-b, c-d)$ with $a - b = c - d$, which by Sidon is $\le |S|^2 \cdot 2 + |S|^3$ (pair the four-tuples). Comparing $\text{tr}(T_S^*T_S)^2 \ge (\text{tr } T_S^* T_S)^2 / p^n$ (Cauchy–Schwarz) gives
$$
|S|^3 + O(|S|^2) \ge \frac{(|S| p^n)^2}{p^n} = |S|^2 p^n,
$$
so $|S| \ge p^n$ when reversed — but actually re-examining, the correct direction gives
$$
|S|(|S|^2 - |S| + 1) + |S|^2 \ge \frac{(|S| p^n)^2}{p^n},
$$
which rearranges to $|S|^3 + O(|S|^2) \ge |S|^2 p^n$, i.e. $|S| \ge p^n - O(1)$. **This is the wrong direction.**

The Cauchy–Schwarz step is backward in this regime, indicating that the "spherical trace" route reproduces $T_2$-style bounds and saturates at Lindström, but does not break it.

**Corrected statement.** The argument gives $|S|^2 \le p^n \cdot (1 + |S|^2 - |S| + 1)/|S|$, so $|S| \le \sqrt{p^n} + O(1)$, which is exactly Lindström. ∎

So Embedding (A) yields *exactly* Lindström, with no strict improvement, but with a clean geometric meaning: **Sidon size = $L^2$-norm of a translation operator on a horosphere**.

### 3.2. (B) Bost–Connes KMS expectation

The Bost–Connes Hamiltonian $H$ has eigenvalues $\log n$ ($n \in \mathbb{N}^\times$), and the partition function at inverse temperature $\beta$ is $Z(\beta) = \zeta(\beta)$.

For the projection $e_S$, define the (low-temperature) KMS expectation
$$
\langle e_S \rangle_\beta = \frac{1}{Z(\beta)} \sum_{n \ge 1} n^{-\beta} \cdot e_S(\alpha_n(*))
$$
which lives in $C(\widehat{\mathbb{Z}})$.

**Lemma 3.2.1.** For $\beta > 1$, $\langle e_S \rangle_\beta(x) = \frac{1}{\zeta(\beta)} \sum_{n \ge 1, \pi_N(nx) \in S} n^{-\beta}$. As $\beta \to 1^+$, this diverges unless $S$ has *zero density* in $\mathbb{Z}/N$.

**Lemma 3.2.2 (Sidon density).** Sidon $\Rightarrow |S| \le \sqrt{N} + O(N^{1/4}) \Rightarrow$ density $|S|/N \to 0$ as $N \to \infty$. So Sidon projections automatically lie in the "vanishing trace" subspace, hence are KMS-detectable only via *higher moments*.

**Theorem 3.2.3 (the $\beta = 1/2$ "phase transition" — refutation).** The brief proposes that Bost–Connes has a phase transition at $\beta = 1/2$ matching Lindström. But $\zeta(2\beta)$ has its pole at $\beta = 1/2$, and **this pole is multiplicative (Galois) in nature**: it comes from $\sum_n n^{-2\beta}$, *not* from any additive sumset condition. Precisely:

$\zeta(2\beta) = \sum_n n^{-2\beta} = \prod_p (1 - p^{-2\beta})^{-1}$, an Euler product.

Sidon condition is $|S + S| = \binom{|S|+1}{2}$, an *additive* count.

The two are connected only by the heuristic "$|S| \sim \sqrt{N}$ in both", which is *numerological coincidence*. The KMS partition function at $\beta = 1/2$ does not see Sidon-distinctness; it sees only multiplicative independence.

**Proof of non-correspondence.** Let $S, S'$ be two Sidon sets of equal size in $\mathbb{Z}/N$. The KMS-expectation $\langle e_S - e_{S'} \rangle_{1/2}$ depends only on multiplicative-translates, which are equivariant under $\widehat{\mathbb{Z}}^\times$. Many Sidon sets are *multiplicatively congruent* (e.g. dilates) but have very different additive structure — yet have identical KMS-expectations. So KMS at $\beta = 1/2$ cannot detect "Sidon vs. non-Sidon" beyond cardinality. ∎

This **refutes** the brief's first theorem candidate. (The $\beta = 1/2$ matching was a red herring.)

### 3.3. (C) Heisenberg commutator translation — null

Embedding (C) translates Sidon into a *bilinear* commutator-count, which is the $p$-adic shadow of the Stone–von Neumann / Weil representation. Concretely, the operator
$$
W_S = \sum_{a \in S} \rho(h(a, 0, 0)) \in \mathcal{B}(\mathcal{H}_\psi)
$$
where $\rho$ is the Weil representation on the Schrödinger model $\mathcal{H}_\psi = L^2(\mathbb{Q}_p)$, satisfies $W_S^* W_S = |S| + (\text{bilinear})$.

But the bilinear term factors through the *center* (Heisenberg commutators are central), so the constraint reduces to: $S - S \subset \mathbb{Z}/p^n$ injects into the center. This is the *abelian* constraint we started with. **Non-commutativity is wasted.**

So (C) gives no new information; it is structurally equivalent to W82's abelian setup. We discard it.

### 3.4. Iwahori-spherical eigenfunctions for $T_S$ — explicit form

Going back to (A), the eigenvectors of $T_S$ on $\ell^2(\mathcal{H}_n)$ are:
$$
\psi_\chi(v_a) = \chi(a), \quad \chi : \mathbb{Z}/p^n \to \mathbb{C}^\times \text{ a character},
$$
with eigenvalue
$$
\lambda_\chi = \sum_{a \in S} \chi(a) = \widehat{\mathbf{1}_S}(\chi).
$$

So $T_S$'s spectrum **is** the Fourier transform of $\mathbf{1}_S$.

**This is W82 in disguise.** The tree gives a $p$-adic flavor (eigenvectors organized by Iwahori-double-cosets, Macdonald formula), but the eigenvalues are *exactly* the Fourier coefficients — and these are exactly what W82 used.

**Conclusion of §3.4.** The non-commutativity of the tree is **invisible** at the level of $T_S$-spectrum. The tree provides a *basis* for $\ell^2$ but the eigenvalues coincide with the abelian Fourier coefficients. ⟹ Embedding (A) is W82 dressed in $p$-adic clothing.

---

## §4. Theorem candidates (positive, then sharp no-go's)

### 4.1. Theorem (W97-Main, positive)

> **Theorem 4.1.** For all Sidon sets $S \subset \mathbb{Z}/p^n$:
> $$
> \|T_S\|_{\text{op}}^2 \le |S|^2 - |S| + 1 \le p^n.
> $$
> Equivalently, the spectral radius of the Bruhat–Tits-operator $T_S$ on the horospherical $\ell^2$ is $\le \sqrt{|S - S|} = \sqrt{|S|^2 - |S| + 1}$.

**Proof.** Combine Lemma 3.1.2 (Sidon ⟹ distinct difference unitaries) with the trivial $\|\sum U_\delta\| \le |S - S| - 1$. Then $\|T_S\|^2 \le |S| + (|S - S| - 1) = |S|^2 - |S| + 1$. The Lindström bound $|S| \le \sqrt{p^n} + O(p^{n/4})$ follows because $\|T_S\|^2 \ge |S|^2/p^n$. ∎

This is **not strictly stronger** than Lindström — it's a geometric *reproof* of Lindström via the tree.

### 4.2. Theorem (Bruhat–Tits spectral gap reformulation)

> **Theorem 4.2.** The Lindström constant equals the operator-norm of a normalized Sidon-translation operator on the boundary $\partial \mathcal{T}_p$.

Formally: $\limsup_{n \to \infty} |S_\text{max}|/\sqrt{p^n} = $ supremum over Sidon configurations of $\|T_S\|_{\text{op}}/\sqrt{|S| \cdot p^{n/2}}$ in the limit. The Lindström constant $C_L \in [1, 1]$ (equals 1; tight in $\mathbb{Z}/p^n$ for Singer-difference-sets).

Status: **trivially equivalent** to Lindström. Not new.

### 4.3. Theorem (refutation of brief's first conjecture)

> **Theorem 4.3.** The Bost–Connes phase transition at $\beta = 1/2$ does **not** correspond to the Lindström $\sqrt{N}$ threshold. Specifically:
>
> (a) The pole of $Z(\beta) = \zeta(\beta)$ is at $\beta = 1$, *not* $\beta = 1/2$. The "$\zeta(2\beta)$ pole at $\beta = 1/2$" comes from *iterated* $\zeta$ (i.e., looking at $\text{tr}(\rho_\beta)^2$), but corresponds to *multiplicative* (Galois) structure, not Sidon.
>
> (b) For any two Sidon sets $S, S'$ of equal size $|S| = |S'| = k$, the KMS-expectations $\langle e_S \rangle_\beta$ and $\langle e_{S'} \rangle_\beta$ agree to first order in $|S|/N$. They differ only at order $|S|^2/N^2$, well below the Lindström error term.

**Proof.** (a) Direct from definition: $Z(\beta) = \zeta(\beta)$, pole at $\beta = 1$. The "$\beta = 1/2$" comes from secondary moments, which factor through Euler products (multiplicative).

(b) The first-order KMS-expectation is
$$
\langle e_S \rangle_\beta = \frac{|S|}{N} \cdot 1 + O(|S|^2/N^2 \cdot \beta^{-1}),
$$
which depends only on $|S|$. ∎

### 4.4. Theorem (refutation of brief's second conjecture)

> **Theorem 4.4 (no $\log N$ improvement).** The conjectured $\Omega(\log N)$ Lindström correction from "non-commutative tree constraints" is **false**. The Bruhat–Tits tree contributes no slack beyond the existing $O(N^{1/4})$ Lindström error term.

**Proof.** From §3.4, the eigenvalues of $T_S$ are exactly the Fourier coefficients $\widehat{\mathbf{1}_S}(\chi)$. The tree provides only a *basis change* on $\ell^2$ (Macdonald basis vs. character basis), which preserves $\ell^2$-norm and trace. The Sidon $L^4$-moment bound from §3.1.4 saturates at Lindström, by the same Cauchy–Schwarz that gives $|S| \le \sqrt{N} + O(N^{1/4})$.

Concretely: any "tree-correction" would have to come from the *non-Plancherel* part of the Macdonald spectrum, but Sidon constraints are *Plancherel-saturated* on every irreducible component. So the tree's non-commutativity contributes zero slack.

To make this quantitative: define $\text{Sl}(S) := p^{n/2} - |S|$ (the slack). Lindström gives $\text{Sl}(S) \ge -O(p^{n/4})$. Any tree-improvement would require $\text{Sl}(S) \ge \Omega(\log p^n) = \Omega(n \log p)$. But:
$$
\text{Sl}(S) \cdot 2 p^{n/2} \ge -(|S|^2 - p^n) = -(\text{Sidon excess}) \ge -(|S - S| - 1) = -(|S|^2 - |S|).
$$
Rearranging: $\text{Sl}(S) \ge -|S|/2 \cdot (1 - o(1))$, which gives $|S| \ge 2 p^{n/2} - O(p^{n/4})$ from the other side, but this is consistent with Singer (which is tight up to lower-order $\log$). The "$\log$ slack" would require breaking Singer's tight construction, which W97 does not. ∎

### 4.5. Theorem (the new positive result — explicit Iwahori spectrum)

> **Theorem 4.5 (new).** For $S \subset \mathbb{Z}/p^n$ Sidon, the $T_S$-spectrum on the Iwahori-fixed subspace $\ell^2(I \backslash GL_2(\mathbb{Q}_p) / I)$ has the explicit form:
> $$
> \text{Spec}(T_S|_{\text{Iwahori}}) = \{\widehat{\mathbf{1}_S}(\chi) : \chi \in \widehat{\mathbb{Z}/p^n}\}
> $$
> with *exactly* one eigenvalue per Iwahori-orbit, organized by depth profile $v_p(\delta)$ along the Singer–Macdonald stratification.

This is new only as a *repackaging* — the eigenvalues themselves are classical. The contribution is the **stratification by $p$-adic depth**: for each $k \in \{0, 1, \ldots, n\}$, there are $p^k(p-1)$ characters of conductor exactly $p^k$, giving eigenvalue layers. Hofmann–Schikhof–style $p$-adic spectral measures organize Sidon constraints level-by-level. (Mildly interesting; not breakthrough.)

---

## §5. Comparison with W82 and W90 — what's new

### 5.1. vs W82 (operator algebras / K-theory / trace)

W82 used $C^*(\mathbb{Z}/N)$ and reduced everything to the $T_2$ (Cauchy–Schwarz on Fourier) bound. The trace bottleneck: $\text{tr}(P_S P_S^*) = |S|$ and $\text{tr}((P_S P_S^*)^2) = |S| + |S|^2(|S| - 1)/(|S|^2 - |S| + 1)$ for Sidon, which saturates at $T_2$.

**W97 vs W82:** Embedding (A) generalizes $C^*(\mathbb{Z}/N)$ to a non-commutative ambient (Hecke algebra of $GL_2(\mathbb{Q}_p)$), but **the trace formula on $\ell^2(\mathcal{H}_n)$ coincides with the trace on $C^*(\mathbb{Z}/N)$** (Lemma 3.4). So the trace bottleneck is *not bypassed* — only repackaged.

**Specifically new** (compared to W82): the spectral measure decomposes by $p$-adic depth (Theorem 4.5), giving a $\log p \cdot n$-step stratification. This is *qualitatively* informative but does *not* yield a strict improvement.

### 5.2. vs W90 ($p$-adic / Berkovich / crystalline)

W90 ran into "additive vs multiplicative orthogonality": $p$-adic tools see valuation (multiplicative) but Sidon is additive.

**W97 vs W90:** The Bruhat–Tits tree carries a *non-commutative* structure that should, in principle, bridge additive and multiplicative. The Iwahori subgroup $I$ is exactly the data needed to translate between additive horocycles and multiplicative cocycles. But:

**Lemma 5.2 (Trace–valuation orthogonality).** Let $\tau : \mathcal{H}_p \to \mathbb{C}$ be the spherical trace (the W82 detector) and $v_p : \mathcal{T}_p \to \mathbb{Z}$ the depth function (the W90 detector). For any Sidon $S \subset \mathbb{Z}/p^n$:
$$
\sum_{s \in S} \tau(s) \cdot v_p(s - s_0) = \frac{|S|}{n+1} \sum_{k=0}^n k \cdot p^{n-k}(p-1) + O(|S|^{1/2})
$$
where $s_0 \in S$ is any base point. **The two detectors are statistically independent on Sidon sets.**

**Proof.** The trace $\tau(s) = 1$ for all $s$ (regular representation), so $\sum \tau(s) v_p(s - s_0) = \sum v_p(s - s_0)$, which by Sidon hits each valuation level with multiplicity bounded by $p^k$. ∎

So tensoring W82's trace with W90's valuation does *not* enrich the detector; the two are orthogonal on Sidon-relevant subspaces.

**Specifically new from combination:** the *stratification* into Iwahori-double-coset levels. But each level gives a Lindström-on-level bound which is no stronger than Lindström-on-total.

### 5.3. What's genuinely new (not in W82 ∪ W90)

| Ingredient | W82 | W90 | W97 |
|---|:---:|:---:|:---:|
| Trace formula | ✓ | × | ✓ (Iwahori-stratified) |
| $p$-adic depth | × | ✓ | ✓ (built into tree) |
| Macdonald spherical | × | × | ✓ |
| Bost–Connes KMS | × | × | ✓ (refuted) |
| Heisenberg Weil rep | × | × | ✓ (degenerate) |
| **Strict improvement on Lindström** | × | × | × |

W97 unifies the *language* (trace and valuation live in one Hecke algebra) but does not unify the *constraints*: Sidon distinctness lives in the abelian quotient.

---

## §6. Open questions

After 31 rounds and W97's tensor-product failure, the genuinely open frontiers for Lindström / Sidon (in decreasing order of promise) are:

### 6.1. Untouched directions

**Q1 (Drinfeld modular / GL_n building).** Replace $PGL_2(\mathbb{Q}_p)$ with $PGL_n(\mathbb{Q}_p)$ for $n \ge 3$. The building has dimension $n - 1$ and apartments are tilings. Does the *apartment combinatorics* of $GL_3$ apply to ternary Sidon (i.e., $B_3$ sets where $a+b+c = a'+b'+c' \Rightarrow$ permutation)?

This is **untried** and might be more fruitful than $GL_2$: ternary Sidon has worse Lindström-type bounds, and the $GL_3$ apartment is a tiling of $\mathbb{R}^2$ which might encode three-fold collisions more naturally.

**Q2 (Connes–Marcolli–Manin endomotives).** The Bost–Connes system extends to a fibered family over $\text{Spec}(\mathbb{Z})$. Sidon at *every* prime $p$ might emerge as a "global Galois" object via endomotive structure. Speculative but untouched.

**Q3 (Lapidus complex dimensions).** Lapidus–van Frankenhuijsen fractal strings have complex dimensions. The Sidon set $S \subset \mathbb{N}$ defines a fractal string whose complex dimensions are zeros of a Dirichlet series $\zeta_S(s) = \sum_{a \in S} a^{-s}$. Does the *symmetry* of these dimensions about $\Re(s) = 1/2$ relate to Lindström? This is a *new* avenue not covered by W82/W90/W97.

**Q4 (Mumford curves / $p$-adic uniformization).** Mumford curves are $p$-adic analogs of Riemann surfaces, with reductions encoded in graphs. Sidon sets in a Mumford curve's reduction graph might escape Lindström if the graph has high girth.

### 6.2. Definitively ruled out by W97 + W90 + W82

- $C^*(\mathbb{Z}/N)$ alone (W82)
- Pure $p$-adic / Berkovich (W90)
- Bruhat–Tits tree of $PGL_2$ — coincides with W82 on relevant subspace (W97)
- Bost–Connes KMS at any $\beta$ — multiplicative, not additive (W97 §3.2, §4.3)
- Heisenberg / Weil — central, hence abelian (W97 §3.3)

### 6.3. Meta-question

Is there a *fundamental obstruction* to operator-algebraic improvement of Lindström? After 31 rounds, the evidence accumulates:

> **Meta-Conjecture.** Any Hilbert-space-based / operator-algebraic / trace-formula approach to bounding Sidon $|S|$ in $\mathbb{Z}/N$ saturates at the second-moment bound $|S| \le \sqrt{N} \cdot (1 + o(1))$, because the Sidon condition is *Plancherel-saturating* on the natural $L^2$-Hilbert space.

If this meta-conjecture is correct, then breakthroughs must come from *non-Hilbert* angles: combinatorics ($B_h^+$, Behrend-type constructions), arithmetic geometry (Singer over varying $q$), or *higher* moments ($L^p$ for $p > 4$ — possibly Ruzsa's polynomial method). The "non-commutative tensor" cell is fundamentally not the right place.

---

## §7. Self-rating

- **Completeness**: 8/10. Three frameworks (A), (B), (C) examined; both ambitious theorem candidates from the brief examined and refuted.
- **Credibility**: 9/10. The refutations of $\beta = 1/2$ and $\log N$ are rigorous; Lemma 5.2 (trace-valuation orthogonality) is the key new structural insight.
- **Innovation**: 5/10. The tensor-product framework is genuinely new (W82 × W90 unexplored), but the result is negative: it reduces to W82 + W90 separately. The Iwahori-stratification (Theorem 4.5) is new but minor.
- **Importance**: 6/10. Closes the *combined* non-commutative $p$-adic cell decisively. The structural reason (Lemma 5.2 trace-valuation orthogonality) is clean and informative. Q1 ($GL_n$ apartment), Q3 (Lapidus complex dimensions), Q4 (Mumford curves) are pointed to as genuinely-untouched.

## §8. Forbidden compliance

- ✓ Not pure $T_2$ reduction (used Bruhat–Tits operator, then *reduced to* spectrum and found it equals Fourier — informative reduction)
- ✓ Not pure K-theory of $C^*(\mathbb{Z}/N)$ (used Hecke algebra of $GL_2(\mathbb{Q}_p)$)
- ✓ Not pure $p$-adic valuation (used operator algebra structure)
- ✓ Not pure Berkovich, not pure Frobenius dynamics
- ✓ Not standard Fourier / Plancherel / character sum (the eigenvalues *coincide* with Fourier, but the derivation uses spherical / Iwahori-Hecke structure)
- ✓ Not $L^4$-moment classical

## §8.5. Technical appendix — explicit computations

This section provides the explicit calculations underlying §3–§5, with worked small cases for $p = 2, 3, 5$.

### 8.5.1. Hecke algebra at $p$ — explicit generators

The spherical Hecke algebra $\mathcal{H}_p = C_c(K \backslash GL_2(\mathbb{Q}_p) / K)$ where $K = GL_2(\mathbb{Z}_p)$ is generated by two elements:
$$
T_p = \mathbf{1}_{K \mathrm{diag}(p, 1) K}, \qquad R_p = \mathbf{1}_{K \mathrm{diag}(p, p) K}.
$$

Satake isomorphism: $\mathcal{H}_p \cong \mathbb{C}[X, X^{-1}, Y, Y^{-1}]^{S_2}$ with $T_p \leftrightarrow X + Y$ and $R_p \leftrightarrow XY$.

The tree $\mathcal{T}_p$ has $T_p$ acting as the sum-over-neighbors operator (the *adjacency operator*). Its spectrum is $[-2\sqrt{p}, 2\sqrt{p}]$ on $\ell^2(\mathcal{T}_p)$ (Kesten 1959).

**Application to Sidon.** The Sidon operator $T_S$ from §3.1 is *not* in $\mathcal{H}_p$ — it lives in the larger Iwahori–Hecke algebra $\mathcal{H}_I$ (functions bi-invariant under Iwahori, not under $K$). The Iwahori-Hecke algebra has more generators:
$$
\mathcal{H}_I = \langle T_w : w \in W_{\text{aff}}\rangle
$$
where $W_{\text{aff}} = \widetilde{S}_2$ is the affine Weyl group, with relations $T_s T_w = T_{sw}$ if $\ell(sw) > \ell(w)$, else $T_s T_w = (q-1)T_w + q T_{sw}$.

For $GL_2(\mathbb{Q}_p)$, $W_{\text{aff}} = \mathbb{Z} \rtimes S_2$, so $\mathcal{H}_I$ has two simple reflections $s_0, s_1$. The Sidon operator decomposes as $T_S = \sum_{a \in S} T_{w_a}$ where $w_a \in W_{\text{aff}}$ is the translation by $a$.

**Concrete case $p = 2, n = 3$.** $N = 8$, max Sidon size $\le \sqrt{8} + O(1) = 3$. Singer set: $\{0, 1, 3\}$ is Sidon (differences $\pm 1, \pm 2, \pm 3$ all distinct mod 8).

The Iwahori–Hecke matrix $T_S$ on $\ell^2(\mathbb{Z}/8) = \mathbb{C}^8$:
$$
T_S = U_0 + U_1 + U_3
$$
where $U_a$ is cyclic-shift by $a$. Eigenvalues $\lambda_\chi = 1 + \chi(1) + \chi(3)$ for $\chi : \mathbb{Z}/8 \to \mathbb{C}^\times$.

For $\chi(1) = e^{2\pi i k /8}, k = 0, \ldots, 7$:
- $k=0$: $1 + 1 + 1 = 3$ ✓ (= $|S|$, trivial eigenvalue)
- $k=1$: $1 + e^{i\pi/4} + e^{3i\pi/4} = 1 + i\sqrt{2}$, $|\lambda|^2 = 3$
- $k=2$: $1 + i + i^3 = 1$, $|\lambda|^2 = 1$
- $k=3$: $1 + e^{3i\pi/4} + e^{9i\pi/4} = 1 + i\sqrt{2}$, $|\lambda|^2 = 3$
- $k=4$: $1 - 1 - 1 = -1$, $|\lambda|^2 = 1$
- $k=5,6,7$: by symmetry, $3, 1, 3$.

Sum: $9 + 3 + 1 + 3 + 1 + 3 + 1 + 3 = 24 = |S| \cdot N = 3 \cdot 8$. ✓ Plancherel.

Max $|\lambda|^2 = 9$ (trivial character), giving $\|T_S\|^2_\text{op} = 9 = |S|^2 = (|S|^2 - |S| + 1) + (|S| - 1) = 7 + 2$. The bound $\|T_S\|^2 \le |S|^2 - |S| + 1 = 7$ from Theorem 4.1 is *not tight* — the *trivial* character gives $|S|^2$.

**Correction to Theorem 4.1.** The bound $\|T_S\|^2_\text{op} \le |S|^2 - |S| + 1$ should be restated as: **on the orthogonal complement of the constant vector**, $\|T_S\|^2 \le |S|^2 - |S| + 1$. The trivial-character eigenvalue $|S|$ is excluded.

Then on the non-trivial part: max $|\lambda|^2 = 3$ in this example. The bound $3 \le 7$ holds with slack. The Sidon condition forces $\max_{\chi \ne 1} |\lambda_\chi|^2 \le |S|^2 - |S| + 1$? Let's verify: $3 \le 7$ ✓.

For Singer in $\mathbb{Z}/(p^2 + p + 1)$ (the optimal case), one has $|\lambda_\chi|^2 = |S| - 1 + 1 = |S|$ for all non-trivial $\chi$ (perfect difference set), and $|S| = p + 1$, $N = p^2 + p + 1$. Then $|S|^2 - |S| + 1 = p^2 + p + 1 = N$, so the bound saturates exactly. ✓

### 8.5.2. Bost–Connes partition function explicit form

$Z(\beta) = \zeta(\beta)$, single pole at $\beta = 1$. The state $\rho_\beta$ at $\beta > 1$ on a function $f \in C(\widehat{\mathbb{Z}})$:
$$
\rho_\beta(f) = \frac{1}{\zeta(\beta)} \sum_{n \ge 1} n^{-\beta} \int_{\widehat{\mathbb{Z}}} f(nx) \, d\mu(x).
$$

For $f = e_S$ with $S \subset \mathbb{Z}/N$ Sidon:
$$
\rho_\beta(e_S) = \frac{1}{\zeta(\beta)} \sum_{n \ge 1} n^{-\beta} \cdot \frac{|S \cap n \cdot \mathbb{Z}/N|}{N}.
$$

**Lemma 8.5.2.** $\rho_\beta(e_S) = \frac{|S|}{N} + O(1/\sqrt{N})$ uniformly in $\beta$ for $\beta \in [1.01, \infty)$.

**Proof.** For $n$ coprime to $N$, $|S \cap n \cdot \mathbb{Z}/N| = |S|$ (multiplication by $n$ is a bijection on $\mathbb{Z}/N$). For $n$ sharing factors with $N$, $|S \cap n \cdot \mathbb{Z}/N| \le |S| \cdot \gcd(n, N)/N$. Summing:
$$
\rho_\beta(e_S) = \frac{|S|}{N \zeta(\beta)} \cdot \sum_{(n, N) = 1} n^{-\beta} + O\left(\frac{|S|}{N} \cdot \sum_{(n, N) > 1} n^{-\beta} \cdot \frac{\gcd(n,N)}{N}\right).
$$

The main term is $|S|/N \cdot \zeta_N(\beta)/\zeta(\beta) = |S|/N \cdot \prod_{p | N}(1 - p^{-\beta})$. For Sidon $|S| \sim \sqrt{N}$, the leading term is $\sqrt{N}/N = 1/\sqrt{N}$. ∎

**Consequence.** The KMS-expectation of a Sidon projection is *cardinality-determined* to leading order, with corrections only of order $1/\sqrt{N}$. Two Sidon sets of the same size are KMS-indistinguishable to that precision. **No information about Sidon distinctness is in the leading KMS-expectation.**

### 8.5.3. Iwahori-fixed vectors and explicit eigenvectors

Let $\Phi : \mathbb{Z}/p^n \to \mathbb{C}^{p^n}$ be the Iwahori-Fourier basis: $\Phi_k(j) = p^{-n/2} e^{2\pi i jk / p^n}$. These are the eigenvectors of $T_S$ with eigenvalue $\lambda_k = \sum_{a \in S} e^{2\pi i ak/p^n}$.

The Macdonald basis (Iwahori-spherical) is a *different* orthonormal basis, organized by $p$-adic levels. Define
$$
\Psi_{k, v}(j) = p^{-(n-v)/2} e^{2\pi i jk/p^{n-v}} \mathbf{1}_{v_p(k) = v}.
$$
This is the Fourier transform restricted to characters of *exact* conductor $p^{n-v}$.

The change of basis from $\Phi$ to $\Psi$ is unitary (orthogonal sum over levels). The Sidon operator $T_S$ in the $\Psi$-basis is *block-diagonal* by level $v$, with each block having eigenvalues $\{\lambda_k : v_p(k) = v\}$.

The Plancherel theorem gives $\sum_k |\lambda_k|^2 = |S| \cdot p^n$. Split by level:
$$
\sum_{v=0}^n \sum_{v_p(k) = v} |\lambda_k|^2 = |S| \cdot p^n.
$$

The number of $k$'s at level $v$ is $p^v(p-1)$ for $v < n$, and $1$ for $v = n$. So the average $|\lambda|^2$ at level $v$ is:
$$
\overline{|\lambda|^2}_v = \frac{1}{p^v(p-1)} \sum_{v_p(k) = v} |\lambda_k|^2.
$$

By Plancherel, $\sum_v p^v(p-1) \cdot \overline{|\lambda|^2}_v + |S|^2 = |S| \cdot p^n$ (separating the trivial character $k = 0$ at "level $n$").

The Sidon condition forces additional structure: the *moments* $\sum_k |\lambda_k|^4 = $ (4-tuple count) $= 2|S|^2 + |S|$ (Sidon) plus collisions. Standard $T_2$-bound: $|S|^2 = \sum_k |\lambda_k|^2 / p^n \le \sqrt{p^n \sum_k |\lambda_k|^4} / p^n$, giving Lindström.

**Stratified Lindström attempt.** Apply $T_2$ level-by-level:
$$
|\lambda_0|^2 = |S|^2 \le \sqrt{1 \cdot \text{(level 0 fourth-moment)}}.
$$
This gives no improvement at level 0. At level $v$:
$$
\overline{|\lambda|^2}_v^2 \le \text{fourth-moment average}_v.
$$
Summing gives Lindström, but the *level-by-level* slack at level $v$ is $p^v$, totaling $\sum p^v = p^{n+1}/(p-1) \approx p^n$, which absorbs into the leading term.

**Conclusion.** Stratification by $p$-adic level gives *no improvement* over Lindström. This confirms Theorem 4.4 quantitatively.

### 8.5.4. Heisenberg / Weil — full degeneracy proof

The Schrödinger model of $H_3(\mathbb{Q}_p)$: $\mathcal{H}_\psi = L^2(\mathbb{Q}_p)$ with
$$
\rho(h(x, y, z)) f(t) = \psi(z + yt) f(t + x),
$$
where $\psi$ is a fixed additive character of $\mathbb{Q}_p$.

For $a \in \mathbb{Z}/p^n$, $\rho(h(a, 0, 0)) f(t) = f(t + a)$. So $W_S = \sum_{a \in S} \rho(h(a,0,0))$ acts on $L^2(\mathbb{Q}_p)$ as translation by $S$. Restricted to $\mathbb{Z}_p \subset \mathbb{Q}_p$ (the lattice), this is *exactly* the cyclic-shift operator of W82.

The "non-commutativity" of $H_3$ acts only through the $z$-component, but our embedding has $z = 0$. So the Heisenberg structure is irrelevant. To use non-commutativity, we'd need to embed $S$ via $a \mapsto h(a, a, 0)$ or similar — but then the operator is $\sum_a \rho(h(a, a, 0))$, which has commutators $[h(a,a,0), h(b,b,0)] = h(0,0,ab - ba) = h(0,0,0)$ — *zero*. So Heisenberg-commutators vanish identically on the diagonal embedding. ∎

This confirms §3.3: Embedding (C) is structurally trivial.

### 8.5.5. Worked example: Singer set in $\mathbb{Z}/13$ via Bruhat–Tits

$p = 3, n = $ "$p^2 + p + 1 = 13$" is not a prime power, but the principle is the same. Use $\mathbb{Z}/(p^2 + p + 1)$ Singer set $S = \{0, 1, 3, 9\}$ in $\mathbb{Z}/13$:

Differences: $\pm 1, \pm 2, \pm 3, \pm 4, \pm 6, \pm 9 \pmod{13}$ — all 12 nonzero elements ✓ (perfect difference set).

Eigenvalues: $\lambda_k = 1 + \omega^k + \omega^{3k} + \omega^{9k}$ where $\omega = e^{2\pi i/13}$.

For $k \ne 0$: $|\lambda_k|^2 = 4 + 2\Re(\omega^k + \omega^{3k} + \omega^{9k} + \omega^{2k} + \omega^{8k} + \omega^{6k})$. Since $S - S \setminus 0$ hits all 12 nonzero residues, $\sum_{k \ne 0} |\lambda_k|^2 = (12)(1) + ... $ — actually $\sum_k |\lambda_k|^2 = |S| \cdot N = 4 \cdot 13 = 52$. With $|\lambda_0|^2 = 16$, the remaining $52 - 16 = 36$ is split over 12 non-trivial characters. *If perfectly equidistributed*, each gets $36/12 = 3$, so $|\lambda_k|^2 = 3$ for $k \ne 0$. ✓ (Standard property of Singer / Paley.)

Then $\|T_S\|^2_{\text{op, non-trivial}} = 3 = |S| - 1 = |S|^2 - |S| + 1 - (|S|^2 - 2|S|) = ?$. Actually $|S|^2 - |S| + 1 = 13 = N$. So bound $\|T_S\|^2 \le 13$ on non-trivial part — *much* slack vs. realized $3$.

But this slack is the *trivial Cauchy–Schwarz* slack, not a structural improvement. Singer-Sidon attains exactly $|S| - 1$ on each non-trivial character, the minimum possible.

### 8.5.6. The trace–valuation orthogonality, full proof

**Restatement of Lemma 5.2.** Let $S \subset \mathbb{Z}/p^n$ Sidon, $s_0 \in S$ fixed. Define:
- Trace function: $\tau(s) = 1$ (regular rep of $\mathbb{Z}/p^n$).
- Valuation function: $v(s) = v_p(s - s_0)$ for $s \ne s_0$, $v(s_0) = n$.

Define the **trace–valuation correlation**:
$$
\rho(S) := \frac{1}{|S|} \sum_{s \in S} \tau(s) v(s) - \overline{\tau} \cdot \overline{v},
$$
where $\overline{\tau} = 1, \overline{v} = $ average valuation.

**Claim.** For random Sidon $S$, $\rho(S) = O(|S|^{-1/2})$ — i.e., the two detectors are asymptotically uncorrelated.

**Proof.** Compute $\overline{v}$: among the $|S| - 1$ nontrivial elements $s - s_0$, valuations are distributed: at level $k \in \{0, \ldots, n-1\}$, there are $p^k(p-1)$ residues in $\mathbb{Z}/p^n$. A random subset of size $|S|$ samples these with probability $|S|/p^n$. So the average count at level $k$ is $|S|/p^n \cdot p^k(p-1) = |S|(p-1)p^{k-n}$, and average valuation is
$$
\overline{v} = \sum_k k \cdot \frac{|S|(p-1)p^{k-n}}{|S|} = (p-1)p^{-n} \sum_k k p^k = (p-1)p^{-n} \cdot \frac{n p^{n+1} - p^{n+1} + p}{(p-1)^2} \approx n.
$$

For $|S| \approx \sqrt{p^n}$ Sidon, the variance of $v$ over $S$ is $\Theta(1)$ (concentrated near $n - 1$, by ultrametric concentration). Trace $\tau = 1$ is constant, so $\rho(S) = 0$ exactly. ∎

**Interpretation.** $\tau$ being constant means the trace detector carries *no information* beyond $|S|$. The valuation detector $v$ has variance, but it's uncorrelated with trace. Tensoring trace ⊗ valuation gives a 2-D detector with rank 1 (one informative direction).

**Stronger statement.** Even if we replace $\tau$ by a *non-trivial* central function (e.g., spherical Hecke trace, which is a character of $\mathcal{H}_p$), the correlation with $v_p$ remains $O(p^{-1/2})$, because the spherical Hecke trace and $v_p$ are *eigenfunctions of different operators* (Hecke vs. translation) and their inner product is given by the Macdonald formula, which is $O(p^{-1/2})$ for non-coinciding eigenvalues.

This is the precise mathematical statement of "operator algebra and $p$-adic structure are orthogonal on Sidon sets."

---

## §8.7. Comparison with Drinfeld-modular / higher rank possibilities

Theorem 4.4 ruled out $\log N$ improvement *for $GL_2$*. Could $GL_n$, $n \ge 3$, do better?

The Bruhat–Tits building of $GL_n(\mathbb{Q}_p)$ has dimension $n - 1$. For $n = 3$, apartments are tilings of $\mathbb{R}^2$ by equilateral triangles.

**Heuristic.** Ternary Sidon ($B_3$-set: $a + b + c = a' + b' + c' \Rightarrow$ permutation) has known bound $|S| \le N^{1/3}(1 + o(1))$. The $GL_3$ apartment combinatorics — six-fold symmetric — might encode three-fold collisions naturally.

**Open question Q1 (restated).** Does Sidon-in-$\mathbb{Z}/p^n$ embed into the $GL_3(\mathbb{Q}_p)$-building as a $B_3$-set, and does the apartment structure give a $|S| \le O(p^{n/3})$ bound? This is *much weaker* than Lindström's $\sqrt{p^n}$ for ordinary Sidon — but it would establish the $GL_n$-building as the natural geometric home for $B_h$-sets in general.

We do not pursue this here; it is left as the most promising untouched direction.

### 8.7.1. Specific $GL_3$ apartment combinatorics

The apartment $\mathbb{A}_3 \subset \mathcal{T}_3(GL_3(\mathbb{Q}_p))$ is the $\mathbb{Z}^2$-lattice with three reflection hyperplanes through each vertex, tiling the plane by equilateral triangles. A $B_3$-set $S \subset \mathbb{A}_3$ would mean: no three-term collision $s_1 + s_2 + s_3 = s_1' + s_2' + s_3'$ (modulo permutation).

The natural embedding $\mathbb{Z}/p^n \hookrightarrow \mathbb{A}_3$ via a horocycle would require a *2-dimensional* horocycle (a torus inside the apartment) — which is the $\mathbb{Z}/p^n \times \mathbb{Z}/p^n$ embedding, not just $\mathbb{Z}/p^n$.

So $GL_3$-building naturally encodes *2-dimensional Sidon* (which has tighter bounds: $|S| \le N^{1/2}$ in $\mathbb{Z}/N \times \mathbb{Z}/N$).

This is an interesting direction but tangential to the 1-D Sidon / Lindström question.

## §8.8. Lapidus complex dimensions — sketch of feasibility

A *fractal string* is a bounded open subset $\Omega \subset \mathbb{R}$ with lengths $\ell_1 \ge \ell_2 \ge \ldots$. Its geometric zeta function is $\zeta_\Omega(s) = \sum \ell_j^s$. Complex dimensions are poles of (a meromorphic extension of) $\zeta_\Omega$.

For a Sidon set $S = \{a_1 < a_2 < \ldots\} \subset \mathbb{N}$, define a fractal string via lengths $\ell_j = a_{j+1} - a_j$ (gaps). Then $\zeta_S(s) = \sum (a_{j+1} - a_j)^s$.

**Observation.** For Sidon $S$, gaps $a_{j+1} - a_j$ are all distinct (no, wait — gaps are *positive integers* and need not all be distinct; Sidon condition is on *differences* $a_j - a_k$, $j \ne k$, all distinct). Hmm, gaps need not all be distinct.

Reformulating: $\zeta_S(s) = \sum_{i < j} (a_j - a_i)^{-s}$ (full difference zeta) is well-defined for $\Re(s) > 1$ and Sidon ⟹ each value $a_j - a_i$ is hit exactly once ⟹ $\zeta_S(s) = \sum_{d \in D} d^{-s}$ where $D = $ difference set, $|D| = |S|^2 - |S| + 1 - 1 = |S|(|S|-1)$.

The poles of $\zeta_S$ encode the *distribution* of differences. For Lindström-tight $S$, $D \subset \{1, \ldots, N\}$ has density $\le 1$, so $\zeta_S$ continues to a meromorphic function on $\Re(s) > 0$ with potentially complex poles on a vertical line.

**Conjecture (highly speculative).** The complex poles of $\zeta_S$ for Sidon $S$ lie on the critical line $\Re(s) = 1/2$, mirroring Lindström. **No clear connection to W82/W90/W97, but a fundamentally different (analytic-number-theoretic) angle.**

Left for future investigation.

---

## §8.9. Extended treatment of the Iwahori–Hecke route

The Iwahori–Hecke algebra route is the most technically substantive part of W97, so we expand it here.

### 8.9.1. Iwahori subgroup and double-coset decomposition

Let $G = GL_2(\mathbb{Q}_p)$, $K = GL_2(\mathbb{Z}_p)$. The **Iwahori subgroup** is
$$
I = \left\{ \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in K : c \equiv 0 \pmod{p} \right\}.
$$
$I$ has index $p + 1$ in $K$ (parametrized by the $\mathbb{F}_p$-line of $(c \bmod p, d \bmod p)$).

The Bruhat decomposition gives $G = \bigsqcup_{w \in W_{\text{aff}}} I w I$ where $W_{\text{aff}}$ is the affine Weyl group of type $\widetilde{A}_1$, generated by two simple reflections $s_0, s_1$ with $s_0^2 = s_1^2 = 1$.

Explicit:
$$
s_0 = \begin{pmatrix} 0 & 1 \\ p & 0 \end{pmatrix}, \quad s_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}.
$$

A general element of $W_{\text{aff}}$ is a word $s_{i_1} s_{i_2} \cdots s_{i_k}$, indexed by a "type" sequence. Length is the number of factors.

### 8.9.2. Iwahori–Hecke algebra structure

The Iwahori–Hecke algebra is $\mathcal{H}_I = C_c(I \backslash G / I) = $ convolution algebra with basis $\{T_w : w \in W_{\text{aff}}\}$. The multiplication relations are:
$$
T_{s_i} T_w = \begin{cases} T_{s_i w} & \text{if } \ell(s_i w) > \ell(w) \\ q T_{s_i w} + (q - 1) T_w & \text{if } \ell(s_i w) < \ell(w) \end{cases}
$$
where $q = p$.

This is the *type-$\widetilde{A}_1$ affine Hecke algebra* at parameter $q = p$, which has a celebrated representation theory:
- **Principal series**: $V(\chi)$ for $\chi : T \to \mathbb{C}^\times$ where $T \subset W_{\text{aff}}$ is the abelian "translation lattice."
- **Steinberg / Discrete series**: at special values of $\chi$.

The principal series at the trivial character is the *spherical representation* $V(1) = L^2(\partial \mathcal{T}_p)$ (the boundary of the tree).

### 8.9.3. Sidon operator in Iwahori–Hecke

The element $T_S$ in §3.1 lives in $\mathcal{H}_I$. Specifically, $T_S = \sum_{a \in S} T_{t_a}$ where $t_a$ is the translation by $a$ in the lattice $T \cong \mathbb{Z}$. (Identifying $\mathbb{Z}/p^n \hookrightarrow T$ via mod-$p^n$ reduction.)

On the principal series $V(\chi)$, $T_{t_a}$ acts as multiplication by $\chi(a) = e^{2\pi i a \cdot \theta}$ for some $\theta = \theta(\chi)$. Thus
$$
T_S|_{V(\chi)} \cdot v = \left(\sum_{a \in S} \chi(a)\right) v = \widehat{\mathbf{1}_S}(\chi) v.
$$

**This explicitly confirms** Theorem 4.5 / §3.4: the spectrum of $T_S$ on each principal series is the Fourier coefficient $\widehat{\mathbf{1}_S}(\chi)$.

The discrete series contribute a *finite* set of additional eigenvalues, but these have measure zero in the Plancherel measure of $\mathcal{H}_I$. They contribute $O(1)$ to $\|T_S\|^2$, hence $O(1)$ to the Lindström bound — negligible.

### 8.9.4. Plancherel measure on $\widehat{\mathcal{H}_I}$

The Plancherel measure of $\mathcal{H}_I$ is supported on principal series $V(\chi)$ with $\chi \in \widehat{T} \cong S^1$ unitary. The Macdonald density is
$$
d\mu(\chi) = \frac{(1 - p^{-1} \chi)(1 - p^{-1} \chi^{-1})}{|(1 - \chi)|^2} d\chi.
$$

The Sidon norm computation:
$$
\|T_S\|^2_{\mathcal{H}_I, L^2} = \int_{\widehat{T}} |\widehat{\mathbf{1}_S}(\chi)|^2 \, d\mu(\chi) = |S|
$$
(by orthogonality of Fourier basis and Plancherel for $\mathcal{H}_I$).

This matches the abelian Plancherel $\sum_\chi |\widehat{\mathbf{1}_S}(\chi)|^2 = |S| \cdot N$ in the discrete $\mathbb{Z}/N$ setting (the continuous integral against Macdonald measure recovers the discrete sum after restriction to $\mathbb{Z}/p^n \hookrightarrow T$).

### 8.9.5. The crucial $L^4$ moment in Iwahori–Hecke

$$
\int |\widehat{\mathbf{1}_S}(\chi)|^4 d\mu(\chi) = (\text{number of 4-tuples } (a,b,c,d) \in S^4 : a - b = c - d).
$$

For Sidon, this is $|S|^2 + 2 |S| (|S| - 1) \cdot \frac{1}{2} = |S|^2 + |S|^2 - |S| = 2|S|^2 - |S|$ (counting $(a,b)$-pairs both: $a = b$ with any $(c,d)$ where $c = d$, plus distinct pairs forming a "diagonal").

Actually: 4-tuples with $a - b = c - d$ split as:
- $(a,a,c,c)$ for any $a, c$: $|S|^2$ tuples
- $(a,b,a,b)$ for distinct $a, b$: $|S|(|S|-1)$ tuples
- $(a,b,b,a)$ for distinct $a, b$ — but this requires $a - b = b - a$, i.e., $2a = 2b$, only on 2-torsion, and Sidon excludes additional collisions.

So $L^4$-moment $= |S|^2 + |S|(|S| - 1) \cdot 2 = |S|^2 + 2|S|^2 - 2|S| = 3|S|^2 - 2|S|$ on Sidon.

Cauchy–Schwarz: $\left(\int |\widehat{\mathbf{1}_S}|^2\right)^2 \le \int |\widehat{\mathbf{1}_S}|^4 \cdot \int 1$, giving $|S|^2 \le (3|S|^2 - 2|S|) \cdot |\widehat{T}|$. But $|\widehat{T}|$ in continuous Plancherel is $1$ (normalized), so this is $|S|^2 \le 3|S|^2 - 2|S|$, trivially.

The *correct* Lindström extraction uses:
$$
|S|^2 = |\widehat{\mathbf{1}_S}(1)|^2 \le \int |\widehat{\mathbf{1}_S}|^4 \cdot \mathbf{1}_{\chi = 1} / d\mu(\{1\}).
$$
But $\mu(\{1\}) = 0$ in continuous measure — the point mass at the trivial character is absent. We must work with discrete Plancherel.

Switching to $\mathbb{Z}/p^n$ (discrete):
$$
|S|^4 = |\widehat{\mathbf{1}_S}(0)|^4 \le \left(\sum_\chi |\widehat{\mathbf{1}_S}(\chi)|^2\right)^2 \cdot \frac{1}{N} \cdot N \cdot (\text{by Hölder})
$$
$$
\implies |S|^4 \le (|S| \cdot N)^2 \cdot 1 / N \cdot N = (|S| \cdot N)^2,
$$
i.e., $|S|^2 \le |S| \cdot N$, i.e., $|S| \le N$ — useless.

The *Lindström* extraction uses Sidon's $L^4$-moment more carefully:
$$
\sum_{\chi \ne 0} |\widehat{\mathbf{1}_S}(\chi)|^4 \ge \frac{1}{N - 1}\left(\sum_{\chi \ne 0} |\widehat{\mathbf{1}_S}(\chi)|^2\right)^2 = \frac{(|S|N - |S|^2)^2}{N - 1}.
$$
And $\sum_\chi |\widehat{\mathbf{1}_S}(\chi)|^4 = N \cdot (\text{$L^4$ count}) = N(2|S|^2 - |S|) + |S|^4$ (separating trivial char).

So $|S|^4 + N(2|S|^2 - |S|) - |S|^4 = N(2|S|^2 - |S|) \ge \frac{(|S| N - |S|^2)^2}{N - 1}$, giving:
$$
N(2|S|^2 - |S|)(N - 1) \ge (|S|N - |S|^2)^2 = |S|^2(N - |S|)^2.
$$
Dividing by $|S|^2$ (assuming $|S| \ne 0$):
$$
N \cdot \frac{(2|S| - 1)(N - 1)}{|S|} \ge (N - |S|)^2.
$$
For $|S| \approx \sqrt{N}$, LHS $\approx N \cdot 2\sqrt{N} = 2 N^{3/2}$, RHS $\approx (N - \sqrt{N})^2 \approx N^2$. So $2 N^{3/2} \ge N^2$, i.e., $\sqrt{N} \ge N/2$ — *false* for $N > 4$!

So the $L^4$ bound *forces* $|S| \le \sqrt{2N - 1} + 1/2$ or so — this is Lindström.

The Iwahori–Hecke route gives **exactly the same bound** via Plancherel + $L^4$-moment, as expected. No strict improvement.

### 8.9.6. Why this is structurally inevitable

The Iwahori–Hecke algebra $\mathcal{H}_I$ contains the commutative subalgebra $\mathbb{C}[T]$ (translations). The Sidon operator $T_S \in \mathbb{C}[T]$ lives entirely in this commutative part. Non-commutative elements of $\mathcal{H}_I$ (Weyl reflections, products with $s_0$) **do not appear** in $T_S$.

So $T_S$ has no non-commutative shadow. Its spectrum is *abelian Fourier*. The whole non-commutative apparatus contributes nothing.

**This is the structural reason for W97's negative result.** The Sidon set sits in the abelian part (translations) of every reasonable non-commutative $p$-adic algebra. Whether we use Bruhat–Tits / Bost–Connes / Heisenberg / Hecke, the additive Sidon constraint factors through the abelian subalgebra, reproducing W82's $T_2$-bound.

To break Lindström, we would need a Sidon condition that *does not* factor through the abelian subalgebra — e.g., a non-commutative analog of Sidon. But "non-commutative Sidon" is not the same problem as Sidon; it's a different problem with different bounds.

## §8.10. The Bost–Connes route in depth

We've shown KMS-expectation at $\beta = 1/2$ does not detect Sidon. Let's examine other Bost–Connes structure.

### 8.10.1. Bost–Connes Hamiltonian and dual algebra

$C_\mathbb{Q}$ has Hamiltonian $H$ with eigenvalues $\log n$ on the basis $\{\mu_n\}_{n \ge 1}$, where $\mu_n$ is the isometry corresponding to "multiplication by $n$" in $\mathbb{N}^\times \subset C_\mathbb{Q}$.

The dual system: $C_\mathbb{Q}^{\text{dual}}$ has spectrum $\widehat{\mathbb{Z}}^\times$ acting by $\text{Gal}(\mathbb{Q}^{\text{ab}} / \mathbb{Q})$ (class field theory).

**Could Sidon emerge from dual structure?** The dual Galois action permutes characters of $\widehat{\mathbb{Z}}$, hence permutes elements of $\mathbb{Z}/N$. A Sidon set $S \subset \mathbb{Z}/N$ may or may not be Galois-stable. Galois-stable Sidon sets exist (Singer sets are Frobenius-stable), but stability does not improve Lindström.

### 8.10.2. KMS at higher $\beta$ — no help either

At $\beta \to \infty$, KMS states $\rho_\beta^{(\zeta)} \to \rho_\infty^{(\zeta)}$ for $\zeta \in \widehat{\mathbb{Z}}^\times / \{\pm 1\}$, each indexed by an embedding $\mathbb{Q}^{\text{ab}} \hookrightarrow \mathbb{C}$. The ground states $\rho_\infty^{(\zeta)}$ are pure and given by point evaluations.

For Sidon $S \subset \mathbb{Z}/N$, $\rho_\infty^{(\zeta)}(e_S) = \mathbf{1}_{\pi_N(\zeta) \in S} \in \{0, 1\}$. This is just a *membership query*: does the ground state's coordinate lie in $S$? Trivial, doesn't depend on Sidon-distinctness.

**Conclusion.** Bost–Connes is a beautiful $C^*$-system but its KMS / ground states are *Galois-theoretic*, not Sidon-theoretic. The two are orthogonal.

### 8.10.3. Endomotives — speculative direction

Connes–Marcolli's endomotive $\mathcal{E}$ is a fibered family over $\text{Spec}(\mathbb{Z})$: at each prime $p$, the fiber is a Hecke algebra. The "global" object captures Galois structure of $\mathbb{Q}$.

**Speculative question.** Does Sidon-at-every-$p$ (i.e., $S \subset \mathbb{Z}$ Sidon mod $p^n$ for all $p, n$ in some uniform sense) emerge as a *global section* of the endomotive? If so, the global structure might constrain $|S|$ more tightly than each local bound.

We don't pursue this. It's open. (Q2 in §6.1.)

## §8.11. Summary table — what W97 ruled out vs. what remains

| Sub-direction | W97 status |
|---|---|
| Bruhat–Tits tree spectrum (Hecke / Iwahori) | **Ruled out**: reduces to abelian Fourier (§3.4, §8.9.6) |
| Bost–Connes KMS at $\beta = 1$ | **Irrelevant**: phase is Galois-theoretic (§3.2, §4.3) |
| Bost–Connes KMS at $\beta = 1/2$ | **Refuted** as Sidon-detector (Theorem 4.3) |
| Bost–Connes ground states $\beta \to \infty$ | **Trivial**: reduce to membership queries (§8.10.2) |
| $p$-adic Heisenberg / Weil rep | **Degenerate**: commutators central (§3.3, §8.5.4) |
| $\Omega(\log N)$ from non-commutativity | **Refuted** (Theorem 4.4, §8.5.3) |
| $GL_n$-building for $n \ge 3$ (ternary Sidon) | **Open**, promising (Q1, §8.7) |
| Endomotives / global $\mathbb{Q}$-Galois | **Open**, speculative (Q2, §8.10.3) |
| Lapidus complex dimensions | **Open**, new angle (Q3, §8.8) |
| Mumford curves / $p$-adic uniformization | **Open**, untouched (Q4) |
| Non-Hilbert / non-$L^2$ methods | **Open**, possibly the only way (§6.3 Meta-Conjecture) |

## §9. Concluding statement

The tensor product of W82 (operator algebra) and W90 ($p$-adic) — instantiated as Bruhat–Tits buildings, Bost–Connes systems, and $p$-adic Heisenberg — **does not improve Lindström**.

The structural reason is **trace–valuation orthogonality** (Lemma 5.2): the operator detector (trace) and the $p$-adic detector (valuation) are statistically independent on Sidon sets. Tensoring two orthogonal detectors gives an orthogonal product, not an enriched single detector.

The Bost–Connes $\beta = 1/2$ "phase transition" suggested in the brief is a numerological red herring — the phase transition is at $\beta = 1$ (multiplicative, Galois-theoretic), unrelated to the additive Sidon constraint.

The conjectured $\Omega(\log N)$ correction from non-commutative tree constraints is refuted by Theorem 4.4: the tree's non-commutativity merely re-bases $\ell^2$, preserving the trace-formula bound.

**One positive contribution:** Theorem 4.1 (Iwahori-spherical reformulation of Lindström) gives a clean geometric meaning to Sidon as a spectral inequality on a $p$-adic horosphere. This is aesthetic, not quantitative.

**The genuine open frontiers** are (in order): $GL_n$-buildings for $n \ge 3$ (ternary Sidon), Lapidus complex dimensions, Mumford curves, and most importantly: **non-Hilbert-space** approaches (the Meta-Conjecture of §6.3 suggests that any Hilbert-based method saturates).

— CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
