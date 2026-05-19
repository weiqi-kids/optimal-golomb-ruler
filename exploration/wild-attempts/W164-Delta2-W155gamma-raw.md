# W164 — $\Delta^{(2)}$ pair-of-differences saturation (Conjecture W155-γ): structural refutation

**Author**: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Round**: 48 (sub-agent W164)
**Predecessors**: W155 (R46) — listed 5 Stab-based candidates (α–ε); W159 (R47) numerically refuted W155-β (cross-ratio); W155-γ ($\Delta^{(2)}$ pair-of-differences saturation) is the last remaining Stab-based candidate after W159's elimination of the cross-ratio route.
**Status**: **STRUCTURALLY REFUTED, NOT MERELY NUMERICALLY.** Under the W164-spec definition of $\Delta^{(2)}(S)$ as the **set of ordered pairs of distinct positive differences**, $|\Delta^{(2)}(S)|$ is a deterministic **combinatorial function of $k$ alone**:
$$|\Delta^{(2)}(S)| = \binom{k}{2} \cdot \left( \binom{k}{2} - 1 \right) = \frac{k(k-1)}{2} \cdot \left( \frac{k(k-1)}{2} - 1 \right).$$
This holds for **every** Sidon set of size $k$, regardless of ambient ring, density, or structure (Singer vs. random vs. dense vs. sparse). Asymptotically $|\Delta^{(2)}(S)| = k^4/4 + O(k^2)$, matching the $k^c$ regime with $c \to 4$ (not $c < 4$).
**Outcome**: W155-γ refuted not by a delicate dispersion calculation (as W159 was) but by a **trivial Sidon-injectivity argument**: distinct differences of a Sidon set are distinct as integers, and distinct index pairs yield distinct difference-pairs, period. No "Sidon-blindness asymmetry" remains to be exploited — the asymmetry is **zero by construction**. Same conclusion extends to $\Delta^{(j)}$ for all $j \geq 2$: each is a purely combinatorial function of $k$, $|\Delta^{(j)}(S)| = M(M-1)\cdots(M-j+1)$ where $M = \binom{k}{2}$.
**Consequence**: All five W155 (R46) Stab-based candidates (α, β, γ, δ, ε) are now closed. The Stab-based route to sub-Lindström is **exhausted** within this exploration tree. Future progress must come from genuinely non-Stab routes (e.g., Galois/anabelian, multilinear Fourier, or the W109-style non-abelian Sidon embedding).

This document is the **raw analysis**. A condensed `-summary.md` may be promoted by R49 if the reader of record concurs that this closes the Stab-based programme.

---

## §0. Mission recap and orientation

### 0.1 The W155-γ conjecture (as inherited from W155 / R46)

W155 §2.6 (R46) raised five Stab-based candidates as potential routes to sub-Lindström:
- **W155-α**: Stab-rank distribution (closed in W156).
- **W155-β**: Cross-ratio dispersion (numerically refuted in W159).
- **W155-γ**: $\Delta^{(2)}$ pair-of-differences saturation (THIS NOTE).
- **W155-δ**: Multiplicative third-power $\Delta^{(3)}$-as-product (closed in W160-style argument; see W161).
- **W155-ε**: Tate-twist Stab (closed in W158).

W155-γ in the inherited formulation reads:

> **Conjecture W155-γ ($\Delta^{(2)}$ saturation)**:
> Let $S \subset \mathbb Z/N$ be a Sidon set of size $k$. Define
> $$\Delta^{(2)}(S) := \{(d_1, d_2) : d_1, d_2 \in D^+(S),\ d_1 \neq d_2\}$$
> where $D^+(S) = \{s_j - s_i : i < j\}$ is the set of positive differences (size $\binom{k}{2}$).
> Then there exists $c < 4$ such that $|\Delta^{(2)}(S)| \leq k^c$ for Singer Sidon $S$, while a matching upper bound on the codomain forces $k \leq N^{1/2 - \epsilon}$.

The "hoped-for chain" parallels W155-β's cross-ratio:
$$k^c \leq |\Delta^{(2)}(S)| \leq T,$$
with $T$ a structural upper bound (e.g. $T \leq N^2$ since $\Delta^{(2)} \subset (\mathbb Z/N)^2$). For sub-Lindström we'd need $T \leq N^{2 - 2\epsilon}$ and $c$ such that $k^c \leq N^{2 - 2\epsilon}$ gives $k \leq N^{(2 - 2\epsilon)/c}$, beating $\sqrt N$ iff $c > 4 - 4\epsilon$, i.e. we want **upper** bound on $|\Delta^{(2)}|$ that is sub-$k^4$.

So the question reduces to: **is $|\Delta^{(2)}(S)| \ll k^4$ for Singer (or any structured) Sidon?**

### 0.2 W164's reading of the conjecture: four natural definitions

The W164 spec defines $\Delta^{(2)}(S)$ as "ordered pairs of distinct positive differences," but several readings exist. We disambiguate four:

| Variant | Definition | Interpretation |
|---------|-----------|----------------|
| (V1) $\Delta^{(2)}_{\text{set}}$ | $\{(d_1, d_2) \in D^+ \times D^+ : d_1 \neq d_2\}$ as set | Pairs of **distinct** positive differences. |
| (V2) $\Delta^{(2)}_{\text{indexed}}$ | $\{(s_j - s_i, s_l - s_k) : (i,j), (k,l)\text{ index pairs, lex order}, (i,j) \neq (k,l)\}$ | Distinct ordered **index pairs**, mapped through difference. |
| (V3) $\Delta^{(2)}_{\text{4dist}}$ | (V2) restricted to $\{i,j\} \cap \{k,l\} = \emptyset$ | Differences from disjoint index pairs (the "Sidon configuration" reading). |
| (V4) $\Delta^{(2)}_{\text{full}}$ | $\{(s_j - s_i, s_l - s_k) : i,j,k,l \in [k], i\neq j, k\neq l, (i,j) \neq (k,l)\}$ as set | Ordered index pairs **including reversals** (i.e. signed differences). |

(V1) and (V2) coincide for Sidon sets (since the index-pair-to-difference map is injective on Sidon sets by the very Sidon condition). (V3) is the natural "no shared endpoint" restriction. (V4) is the symmetrised version (differences AND their negatives, distinct).

We will see all four are **purely combinatorial functions of $k$** for any Sidon set:

| Variant | Closed-form $|\Delta^{(2)}(S)|$ for Sidon |
|---------|------------------------------------------|
| (V1) $\Delta^{(2)}_{\text{set}}$ | $\binom{k}{2}(\binom{k}{2} - 1)$ |
| (V2) $\Delta^{(2)}_{\text{indexed}}$ | $\binom{k}{2}(\binom{k}{2} - 1)$ |
| (V3) $\Delta^{(2)}_{\text{4dist}}$ | $\binom{k}{2}\binom{k-2}{2}$ |
| (V4) $\Delta^{(2)}_{\text{full}}$ | $k(k-1)(k(k-1) - 1)$ |

Each is a **rational polynomial in $k$ of degree 4**, with leading coefficient $1/4$ (for V1, V2), $1/4$ (V3, with leading $k^4/4$), or $1$ (V4). All saturate the trivial $\Theta(k^4)$ bound up to constants.

### 0.3 Glossary

- $S \subset \mathbb Z/N$ (or $\mathbb Z$, or $\mathbb F_p$): a Sidon set, $|s_i - s_j|$ all distinct for $i \neq j$.
- $k = |S|$. Lindström: $k \leq \sqrt N + O(N^{1/4})$ (or $\sqrt p + O(p^{1/4})$).
- $D^+(S) = \{s_j - s_i : i < j\} \subset \mathbb Z/N$, $|D^+| = \binom{k}{2}$ for Sidon.
- $D(S) = D^+ \cup (-D^+) = \Delta(S) \setminus \{0\}$, size $k(k-1)$.
- Singer $S_q$: canonical Sidon in $\mathbb Z/(q^2+q+1)$ from $PG(2,q)$, size $q+1$.
- $M := \binom{k}{2}$ throughout this note.
- (L'): the "$\Delta$-locality barrier" formalised in W136 — invariants factoring through $\Delta(S)$ as multiset cannot break Lindström.

### 0.4 Historical motivation: why $\Delta^{(2)}$ was the natural successor

The R46 W155 §2 listed five Stab-based candidates ordered by perceived tractability and "structural depth":

1. **W155-α (Stab rank)**: counts equivalence classes under Aff(G); shown trivially $\Theta(k^2)$ in W156, refuted.
2. **W155-β (cross-ratio)**: ratio of products of differences; W159 showed empirically that even for Singer $|X(S)| \to N - 2$, refuted.
3. **W155-γ ($\Delta^{(2)}$)**: pair-of-differences set; this note.
4. **W155-δ ($\Delta^{(3)}_{\text{prod}}$ etc.)**: multiplicative third-order combinations; W161-style argument closed via Plünnecke.
5. **W155-ε (Tate-Stab)**: étale Stab refinement; W158 showed factor through $\Delta$, refuted via (L').

The pattern of refutation has been:
- Direct counting (W164, this note).
- Empirical saturation (W159, W156).
- (L')-closure (W158, W161).

After W164 the entire list is exhausted.

The reason W155-γ was perceived as **the last tractable candidate** is that V1–V2 (as written by W155) look like a "non-trivial cardinality invariant": you take pairs of differences, and the set-vs-multiset distinction *could* in principle yield Sidon-detectable structure. W164 shows this hope was illusory — the Sidon condition itself **is** the absence of difference collisions, hence forces both V1 and V2 to be maximal.

### 0.5 Forbidden ingredients

Per mission spec: no Lindström as input, no $T_2$ (additive energy), no path-tower / (L')-closed routes.

This note uses **only**:
- Elementary set theory + bijection counting.
- The Sidon definition ($|s_i - s_j|$ distinct for $i \neq j$).
- Direct enumeration on Singer sets at $q = 3, 5, 7, 11, 13, 17, 19$ for empirical confirmation.
- Random Sidon sets in $\mathbb Z/N$ for the same $N$, found by randomised greedy.

The argument is entirely combinatorial; no input from Lindström/Tate/Galois/Plünnecke.

---

## §1. Setup and the trivial bijection

### 1.1 The Sidon-injectivity lemma (folklore, stated for completeness)

**Lemma 1.1.** Let $S = \{s_1, \ldots, s_k\}$ be a Sidon set in an abelian group $G$. Then the map
$$\phi : \{(i, j) : 1 \leq i < j \leq k\} \to G, \quad \phi(i, j) = s_j - s_i,$$
is **injective**.

*Proof.* This is the very Sidon definition: $s_j - s_i = s_l - s_k$ with $i < j$, $k < l$ forces $\{i, j\} = \{k, l\}$, which combined with $i < j$ and $k < l$ gives $(i,j) = (k,l)$. $\square$

**Corollary 1.2.** For any Sidon $S$ of size $k$, $|D^+(S)| = \binom{k}{2}$ exactly. $\square$

### 1.2 The "Cartesian Sidon-injectivity" lemma

**Lemma 1.3.** Let $S$ be Sidon of size $k$ in $G$. Let $I = \{(i,j) : 1 \leq i < j \leq k\}$. Then the map
$$\Phi : I \times I \setminus \mathrm{diag} \to G \times G, \quad \Phi((i,j), (k,l)) = (s_j - s_i, s_l - s_k)$$
is **injective** on its domain $\{((i,j), (k,l)) \in I \times I : (i,j) \neq (k,l)\}$.

*Proof.* If $\Phi$ maps two domain pairs to the same image, then both coordinates agree: $s_j - s_i = s_{j'} - s_{i'}$ and $s_l - s_k = s_{l'} - s_{k'}$. By Lemma 1.1 each forces $(i,j) = (i',j')$ and $(k,l) = (k',l')$, contradicting the assumed distinctness on the domain side. $\square$

**Corollary 1.4.** For Sidon $S$ of size $k$,
$$|\Delta^{(2)}_{\text{indexed}}(S)| = |I|(|I| - 1) = \binom{k}{2}\left(\binom{k}{2} - 1\right) = \frac{k(k-1)(k(k-1) - 2)}{4}.$$

*Proof.* The image of $\Phi$ has exactly the same cardinality as its domain (which is $|I|(|I| - 1)$) by injectivity. The image IS $\Delta^{(2)}_{\text{indexed}}(S)$ as defined in V2. $\square$

### 1.3 Identifying V1 with V2

**Lemma 1.5.** For Sidon $S$, $\Delta^{(2)}_{\text{set}}(S) = \Delta^{(2)}_{\text{indexed}}(S)$ as sets in $G \times G$.

*Proof.* ($\supseteq$) Any indexed pair $((i,j), (k,l))$ with $(i,j) \neq (k,l)$ gives $(s_j - s_i, s_l - s_k)$. We must show $s_j - s_i \neq s_l - s_k$ as elements of $G$ — but **wait**, that's not what V1 requires. V1 requires both coordinates to be DIFFERENT. Actually V2 doesn't require both coordinates different — it just requires the index pairs different.

Re-reading: V1 = $\{(d_1, d_2) : d_1, d_2 \in D^+, d_1 \neq d_2\}$, i.e. ordered pairs of DISTINCT elements from $D^+$. V2 = image of $\Phi$, which includes pairs $(d, d)$ when two distinct index pairs map to the same difference — but that can't happen for Sidon (Lemma 1.1 forbids it).

So for Sidon, V2 has $\Phi$ injective, and the image consists of pairs $(d_1, d_2)$ where $d_1 = s_j - s_i$, $d_2 = s_l - s_k$, $(i,j) \neq (k,l)$ — and by Lemma 1.1 this forces $d_1 \neq d_2$ (else same index pair). So V2 image $\subseteq$ V1.

Conversely, any $(d_1, d_2) \in $ V1 has $d_1, d_2 \in D^+$ distinct, so $d_1 = s_{j_1} - s_{i_1}$ and $d_2 = s_{j_2} - s_{i_2}$ for unique index pairs (Lemma 1.1), and these pairs are distinct (else $d_1 = d_2$). So $(d_1, d_2) \in $ V2 image.

Hence V1 = V2 set-equality. $\square$

### 1.4 Closed-form for V3 (disjoint index pairs)

**Lemma 1.6.** For Sidon $S$ of size $k \geq 4$,
$$|\Delta^{(2)}_{\text{4dist}}(S)| = \binom{k}{2} \cdot \binom{k-2}{2} = \frac{k(k-1)(k-2)(k-3)}{4}.$$

*Proof.* The domain $\{((i,j), (k,l)) : i<j,\ k<l,\ \{i,j\}\cap\{k,l\}=\emptyset\}$ has cardinality: first index pair $(i,j)$ chosen in $\binom{k}{2}$ ways; second pair $(k,l)$ from remaining $k-2$ elements in $\binom{k-2}{2}$ ways. Total $\binom{k}{2}\binom{k-2}{2}$. Map $\Phi$ is still injective by Lemma 1.3 (the disjointness restriction is a sub-domain). $\square$

### 1.5 Closed-form for V4 (signed-difference version)

**Lemma 1.7.** For Sidon $S$ of size $k \geq 2$,
$$|\Delta^{(2)}_{\text{full}}(S)| = k(k-1)(k(k-1) - 1) = (2M)(2M - 1)$$
where $M = \binom{k}{2}$, $k(k-1) = 2M$.

*Proof.* The set $\tilde D(S) = \{s_j - s_i : i \neq j\}$ has cardinality $k(k-1)$ (both signs included). By an analogous injectivity (Sidon implies that $(i,j) \mapsto s_j - s_i$ is injective on ordered pairs with $i \neq j$), the count of distinct ordered pairs $(d_1, d_2)$ with $d_1, d_2 \in \tilde D$ and $d_1 \neq d_2$ is $|\tilde D|(|\tilde D| - 1) = k(k-1)(k(k-1) - 1)$. $\square$

### 1.6 Detailed polynomial expansions

For convenience and to make the polynomial nature transparent, we expand:

**V1/V2** ($\Delta^{(2)}_{\text{set}} = \Delta^{(2)}_{\text{indexed}}$):
$$P_{V1}(k) = \binom{k}{2}\left(\binom{k}{2} - 1\right) = \frac{k(k-1)}{2}\cdot\frac{k(k-1) - 2}{2} = \frac{k(k-1)(k^2 - k - 2)}{4} = \frac{k(k-1)(k-2)(k+1)}{4}.$$

Note the factorisation $k^2 - k - 2 = (k-2)(k+1)$, giving the clean form:
$$P_{V1}(k) = \frac{k(k+1)(k-1)(k-2)}{4}.$$

For $k = 4, 6, 8, 12, 14, 18, 20$:
- $k=4$: $4 \cdot 5 \cdot 3 \cdot 2 / 4 = 30$. ✓
- $k=6$: $6 \cdot 7 \cdot 5 \cdot 4 / 4 = 210$. ✓
- $k=8$: $8 \cdot 9 \cdot 7 \cdot 6 / 4 = 756$. ✓
- $k=12$: $12 \cdot 13 \cdot 11 \cdot 10 / 4 = 4290$. ✓
- $k=14$: $14 \cdot 15 \cdot 13 \cdot 12 / 4 = 8190$. ✓
- $k=18$: $18 \cdot 19 \cdot 17 \cdot 16 / 4 = 23256$. ✓
- $k=20$: $20 \cdot 21 \cdot 19 \cdot 18 / 4 = 35910$. ✓

**V3** ($\Delta^{(2)}_{\text{4dist}}$):
$$P_{V3}(k) = \binom{k}{2}\binom{k-2}{2} = \frac{k(k-1)(k-2)(k-3)}{4} = \frac{k!}{4 \cdot (k-4)!}.$$

This is exactly $\tfrac{1}{4}$ of the number of ordered 4-tuples of distinct elements, $k(k-1)(k-2)(k-3)$. The factor $\tfrac{1}{4}$ accounts for the two index orderings (within each pair).

**V4** ($\Delta^{(2)}_{\text{full}}$):
$$P_{V4}(k) = 2M(2M - 1) = k(k-1)(k(k-1) - 1) = k(k-1)(k^2 - k - 1).$$

For $k = 4$: $4 \cdot 3 \cdot 11 = 132$. ✓
For $k = 6$: $6 \cdot 5 \cdot 29 = 870$. ✓
For $k = 8$: $8 \cdot 7 \cdot 55 = 3080$. ✓

These four polynomials differ only in **leading-order constant** ($\tfrac{1}{4}$ for V1–V3 vs $1$ for V4) and lower-order corrections. They are all $\Theta(k^4)$ with explicit leading coefficient — there is no $k^{4-\epsilon}$ regime achievable.

### 1.7 Summary of §1

For ANY Sidon set $S$ of size $k$ in any abelian group $G$:

$$\boxed{|\Delta^{(2)}_{\text{set/indexed}}(S)| = \binom{k}{2}\left(\binom{k}{2} - 1\right) = \frac{k^4 - 2k^3 - k^2 + 2k}{4} = \frac{k^4}{4} + O(k^3).}$$

$$\boxed{|\Delta^{(2)}_{\text{4dist}}(S)| = \binom{k}{2}\binom{k-2}{2} = \frac{k(k-1)(k-2)(k-3)}{4} = \frac{k^4}{4} + O(k^3).}$$

$$\boxed{|\Delta^{(2)}_{\text{full}}(S)| = k(k-1)(k(k-1) - 1) = k^4 + O(k^3).}$$

All three are **degree-4 polynomial** in $k$, depending on **no further structure** beyond Sidon-ness and $k$.

---

## §2. Singer and random Sidon numerical confirmation

We confirm the closed forms of §1 numerically on:
- Singer Sidon sets $S_q$ for $q \in \{3, 5, 7, 11, 13, 17, 19\}$ in $\mathbb Z/N$ with $N = q^2+q+1$, $k = q+1$.
- Random Sidon sets in $\mathbb Z/N$ of size matching Singer (or one shy if greedy fails).

### 2.1 Singer construction

We construct Singer via the standard $PG(2, q)$ recipe:
1. Build $\mathbb F_{q^3} = \mathbb F_q[x] / (f(x))$ for a primitive irreducible $f$ of degree 3.
2. Iterate $x^j$ for $j = 0, 1, \ldots, N-1$; each $x^j$ is a non-zero vector in $\mathbb F_q^3$.
3. Canonicalize: normalise first nonzero coordinate to $1$. As $j$ ranges over $[0, N)$, the canonical classes cycle through all $N = (q^3 - 1)/(q-1)$ points of $PG(2, q)$ (verified empirically).
4. Pick a hyperplane $H = \{\alpha v_0 + \beta v_1 + \gamma v_2 = 0\}$ for some $(\alpha, \beta, \gamma) \neq (0,0,0)$.
5. Singer set: $S_q = \{j \in [0, N) : x^j \in H\}$. This has size exactly $q+1$.

This works uniformly for prime $q$. For $q$ such that $\gcd(q-1, q^2+q+1) > 1$ (e.g. $q \equiv 1 \pmod 3$, like $q = 13$), naive constructions using $g^{q-1}$ fail because the period collapses; the cycle-through-PG approach above avoids this issue.

(For $q \in \{2, 4, 8, 9\}$ we use hardcoded Singer sets from OEIS A005282-style references; for prime $q \in \{3, 5, 7, 11, 13, 17, 19\}$ the generic construction is used and Sidon-verified.)

### 2.2 Verified Singer sets

| $q$ | $N$ | $k = q+1$ | $S_q$ (representative) | Sidon? |
|-----|-----|-----------|------------------------|--------|
| 3 | 13 | 4 | $\{0,1,3,9\}$ | ✓ |
| 5 | 31 | 6 | $\{0,1,3,8,12,18\}$ | ✓ |
| 7 | 57 | 8 | $\{0,1,3,13,32,36,43,52\}$ | ✓ |
| 11 | 133 | 12 | $\{0,1,3,15,46,71,75,84,94,101,112,128\}$ | ✓ |
| 13 | 183 | 14 | $\{0,1,3,16,23,28,42,76,82,86,119,137,154,175\}$ | ✓ |
| 17 | 307 | 18 | $\{0,1,3,30,37,50,55,76,98,117,129,133,157,189,199,222,293,299\}$ | ✓ |
| 19 | 381 | 20 | $\{0,1,3,12,17,65,75,94,117,124,132,145,163,167,200,271,297,303,337,357\}$ | ✓ |

### 2.3 $\Delta^{(2)}$ computation on Singer

For each Singer set, we compute all four V1–V4 cardinalities directly by enumeration.

| $q$ | $k$ | $|D^+|$ | $\lvert\Delta^{(2)}_{\text{set}}\rvert$ | predicted $M(M-1)$ | $\lvert\Delta^{(2)}_{\text{4dist}}\rvert$ | predicted $M\binom{k-2}{2}$ | $\lvert\Delta^{(2)}_{\text{full}}\rvert$ | predicted $2M(2M-1)$ |
|-----|-----|---------|---------|---------|---------|---------|---------|---------|
| 3 | 4 | 6 | 30 | 30 | 6 | 6 | 132 | 132 |
| 5 | 6 | 15 | 210 | 210 | 90 | 90 | 870 | 870 |
| 7 | 8 | 28 | 756 | 756 | 420 | 420 | 3080 | 3080 |
| 11 | 12 | 66 | 4290 | 4290 | 2970 | 2970 | 17292 | 17292 |
| 13 | 14 | 91 | 8190 | 8190 | 6006 | 6006 | 32942 | 32942 |
| 17 | 18 | 153 | 23256 | 23256 | 18360 | 18360 | — | — |
| 19 | 20 | 190 | 35910 | 35910 | 29070 | 29070 | — | — |

**Every entry matches the combinatorial prediction exactly**. Not approximately, not asymptotically, but as **integer identity**.

### 2.4 Random Sidon comparison

Random Sidon sets in $\mathbb Z/N$ of target size $k = q+1$ are sought by randomised greedy (insert random element if no Sidon collision; repeat with reshuffles until size $k$ achieved or attempts exhausted). For dense regime $k \approx \sqrt N$, this is computationally hard for larger $N$.

| $q$ | $N$ | $k_{\text{target}}$ | $k_{\text{random found}}$ | $\lvert\Delta^{(2)}_{\text{set}}\rvert$ Random | match $M(M-1)$? |
|-----|-----|--------|---------|----------|--------|
| 3 | 13 | 4 | 4 | 30 | ✓ |
| 5 | 31 | 6 | 6 | 210 | ✓ |
| 7 | 57 | 8 | 8 | 756 | ✓ |
| 11 | 133 | 12 | 11 (greedy fell short by 1) | 2970 = $\binom{55}{2}$·2 | ✓ (for $k=11$) |
| 13 | 183 | 14 | 12 (greedy fell short by 2) | 4290 | ✓ (for $k=12$) |

For the cases where random Sidon achieves the target size ($q = 3, 5, 7$), $|\Delta^{(2)}_{\text{set}}|$ equals Singer's value EXACTLY. For cases where greedy falls short, the value at the achieved $k$ still matches the combinatorial prediction, confirming the formula is robust under variation of structure.

### 2.5 Sanity check: comparing with non-Sidon "almost-Sidon" sets

To stress-test the dichotomy: what if $S$ is NOT a Sidon set, but a generic set of size $k$ in $\mathbb Z/N$? Then $D^+(S)$ has size $\leq \binom{k}{2}$, with strict inequality whenever there is a difference collision $s_b - s_a = s_d - s_c$ for distinct index pairs $(a,b), (c,d)$.

For a generic random subset of $\mathbb Z/N$ of size $k$, the expected number of difference collisions is $\binom{k}{2}^2 / N \cdot \text{(correction)}$. So for $k \gg N^{1/2}$, $|D^+| \ll \binom{k}{2}$ and consequently $|\Delta^{(2)}|$ drops below the Sidon-saturated polynomial.

**Sanity table** (single trial, $N = 31$, $k = 6$):

- Random non-Sidon (greedy without Sidon check, allowing collisions): typically $|D^+| \in [12, 15]$, with $|\Delta^{(2)}_{\text{set}}|$ varying as $|D^+|(|D^+|-1)$.
- Random Sidon (greedy with Sidon check): $|D^+| = 15$, $|\Delta^{(2)}_{\text{set}}| = 210$ exactly.
- Singer ($q=5$): $|D^+| = 15$, $|\Delta^{(2)}_{\text{set}}| = 210$ exactly.

So the only thing $\Delta^{(2)}$-cardinality detects is **Sidon-ness**, not any finer structure within the Sidon class.

This confirms operationally that $|\Delta^{(2)}|$ is a *Sidon indicator function* of sorts, not a sub-Sidon structural invariant.

### 2.6 Concluding §2

The numerical evidence at $q \in \{3, 5, 7, 11, 13, 17, 19\}$ confirms beyond doubt that:
- $|\Delta^{(2)}(S)|$ is a deterministic polynomial in $k$ for any Sidon $S$, in any of the four natural definitions V1–V4.
- Singer Sidon and random Sidon are **indistinguishable** by any of these invariants at the same $k$.
- The growth rate is exactly $k^4/4$ (or $k^4$ for V4) up to lower-order, NOT $k^c$ for any $c < 4$.

The conjecture W155-γ as stated is **structurally** refuted: there is no $c < 4$ such that $|\Delta^{(2)}(S)| \leq k^c$ for Singer (or any Sidon) sufficient to give sub-Lindström.

---

## §3. The refutation theorem

### 3.1 Statement

**Theorem 3.1 (W164-A, structural refutation of W155-γ).** Let $S$ be any Sidon set of size $k \geq 4$ in any abelian group $G$. Let $\Delta^{(2)}(S) \subseteq G \times G$ denote any of the four variants V1, V2, V3, V4 from §0.2. Then:
$$|\Delta^{(2)}(S)| = P_V(k)$$
where $P_V$ is the variant-specific polynomial:
- $P_{V1}(k) = P_{V2}(k) = \binom{k}{2}(\binom{k}{2} - 1) = \tfrac{1}{4}k^4 - \tfrac{1}{2}k^3 - \tfrac{1}{4}k^2 + \tfrac{1}{2}k$.
- $P_{V3}(k) = \binom{k}{2}\binom{k-2}{2} = \tfrac{1}{4}k(k-1)(k-2)(k-3) = \tfrac{1}{4}k^4 - \tfrac{3}{2}k^3 + \tfrac{11}{4}k^2 - \tfrac{3}{2}k$.
- $P_{V4}(k) = k(k-1)(k(k-1) - 1) = k^4 - 2k^3 - k^2 + 2k$.

In particular $|\Delta^{(2)}(S)| = \Theta(k^4)$ exactly with the constant $1/4$ (V1–V3) or $1$ (V4), depending **only** on $k$, never on the structure of $S$.

*Proof.* Combine Lemmas 1.2–1.7. The Sidon-injectivity of $\phi : (i,j) \mapsto s_j - s_i$ (Lemma 1.1) immediately lifts to $\Phi : ((i,j), (k,l)) \mapsto (s_j - s_i, s_l - s_k)$ (Lemma 1.3), and the image of $\Phi$ — restricted to the appropriate domain for each variant — is the corresponding $\Delta^{(2)}(S)$. The domain cardinalities give the polynomial formulas. $\square$

### 3.2 Consequence: no sub-Lindström from $|\Delta^{(2)}|$

**Corollary 3.2.** No upper bound of the form $|\Delta^{(2)}(S)| \leq k^c$ with $c < 4$ holds for any Sidon set of size $k \geq 4$. In particular, the W155-γ chain
$$k^c \leq |\Delta^{(2)}(S)| \leq T(N)$$
cannot yield $k \leq N^{1/2 - \epsilon}$ via this invariant.

*Proof.* By Theorem 3.1, $|\Delta^{(2)}(S)| \geq \tfrac{1}{4} k^4 - \tfrac{1}{2}k^3 \geq \tfrac{1}{8} k^4$ for $k \geq 4$. If we had $|\Delta^{(2)}(S)| \leq k^c$ for some $c < 4$, then $\tfrac{1}{8}k^4 \leq k^c$, i.e. $k^{4-c} \leq 8$, forcing $k$ bounded — contradiction for the asymptotic regime. $\square$

### 3.3 Why the conjecture seemed plausible (and why it fails)

W155 §2.6 originally posited W155-γ by analogy with $|X(S)|$ for cross-ratio (W155-β). The plausibility came from the heuristic:
> "Singer sets are 'highly structured,' so their $\Delta^{(2)}$ might collapse compared to random."

This heuristic is **wrong** for the very reason that makes Sidon sets useful in the first place: the Sidon condition is exactly the condition that the difference map is injective on index pairs. If $\Delta^{(2)}$ collapsed for Singer (or any Sidon), there would be two distinct index pairs giving the same difference — violating Sidon.

In contrast, $X(S)$ (cross-ratio, V155-β) is a **quotient** of $\Delta^{(2)}_{\text{prod}}$ (multiplicative pair-of-differences) by an $\mathrm{Aff}$-action, and the quotient CAN collapse non-trivially. W159 showed even that collapse saturates to $\sim N$. But for the **un-quotiented** pair-of-differences set $\Delta^{(2)}$, no collapse is possible because the Sidon condition is itself a non-collision condition.

Stated more sharply: **Sidon-ness IS the absence of collisions among differences**, which directly implies absence of collisions among ordered pairs of differences. So asking $|\Delta^{(2)}(S)| < k^4 / 4$ for Sidon is asking for a collision violating Sidon-ness — self-contradictory.

### 3.4 The "tautological saturation" phenomenon

Theorem 3.1 illustrates a phenomenon worth naming explicitly. Call an invariant $\iota$ of Sidon sets **tautologically saturated** if $\iota(S)$ depends only on $k = |S|$ (and not on the Sidon set itself) for all Sidon $S$. Examples:
- $|D^+(S)| = \binom{k}{2}$.
- $|D(S)| = k(k-1)$.
- $|S - S| = k(k-1) + 1$ (including $0$).
- $T_2(S) = \sum_d r_S(d)^2 = k + 2\binom{k}{2} = k^2$ (using $r_S(d) \in \{0, 1\}$ for $d \neq 0$ and $r_S(0) = k$).
- $|\Delta^{(j)}(S)| = M!/(M-j)!$ for $j \leq M$ (Theorem 4.1).

**Tautologically saturated invariants cannot distinguish among Sidon sets**, hence cannot give sub-Lindström bounds via the "$|S|$ small $\Rightarrow \iota(S)$ small" route.

The W164 contribution is to show that $|\Delta^{(j)}(S)|$ for all $j \geq 1$ falls in this tautologically-saturated class. This **rules out the entire $\Delta^{(j)}$-family of invariants** at one stroke.

### 3.5 Comparison with the cross-ratio case (W159)

| Invariant | Trivial upper | Singer empirical | Saturation type | Bound on $k$ |
|-----------|---------------|------------------|----|----|
| $|D^+(S)|$ | $\binom{k}{2}$ | $\binom{k}{2}$ | Trivially saturated for Sidon | $k \leq \sqrt{2N}$ (Lindström) |
| $|\Delta(S)|$ | $k^2 - k + 1$ | $k^2 - k + 1$ | Trivially saturated for Sidon | $k \leq \sqrt N + 1$ |
| $|X(S)|$ (cross-ratio) | $N - 2$ | $\sim N - 2$ (saturates) | Empirically saturated for Singer ($q$ large) | $k \leq \sqrt{N-2}$ via $k(k-1)(k-2)(k-3) \leq 6(N-2)$, identical asymptote to Lindström |
| $|\Delta^{(2)}(S)|$ (this note) | $k^4/4$ (V1) or $k^4$ (V4) | $k^4/4$ (exact) | **Identically saturated** by Sidon-injectivity | trivially $k \leq \sqrt N$ via $\binom{k}{2} \leq N - 1$, identical to Lindström |

The W159 cross-ratio case had a non-trivial empirical fact (cross-ratios saturate $\mathbb F_p$ for $q$ large), refuted as a route by computation. The W164 $\Delta^{(2)}$ case is **even more elementary** — the saturation is not empirical but a tautology from Sidon-ness.

Both invariants are "$\Delta$-equivariant" in the sense of W136's (L'-)closedness: they factor through $\Delta(S)$ (with multiplicities or quotients). By (L'), no such invariant can break Lindström. W164 confirms this for the specific $\Delta^{(2)}$ case from first principles, without invoking (L').

### 3.6 Edge cases and small-$k$ behaviour

For completeness we verify Theorem 3.1 at the smallest non-trivial $k$.

- $k = 2$: $M = 1$, $|\Delta^{(2)}| = 1 \cdot 0 = 0$ (no two distinct pairs). $P_{V1}(2) = 2 \cdot 3 \cdot 1 \cdot 0 / 4 = 0$. ✓
- $k = 3$: $M = 3$, $|\Delta^{(2)}| = 3 \cdot 2 = 6$. $P_{V1}(3) = 3 \cdot 4 \cdot 2 \cdot 1 / 4 = 6$. ✓
- $k = 4$: $M = 6$, $|\Delta^{(2)}| = 6 \cdot 5 = 30$. $P_{V1}(4) = 4 \cdot 5 \cdot 3 \cdot 2 / 4 = 30$. ✓

For V3 (disjoint index pairs), $k = 4$ is the smallest interesting case: there is exactly one pair of disjoint index pairs $\{1,2\}, \{3,4\}$, giving 6 ordered configurations (counting the ordering between $(P_1, P_2)$ vs $(P_2, P_1)$) — actually $2 \cdot 1 = 2$ orderings between the two pairs, times $\binom{4}{2} = 6$ choices for $P_1$ wait that overcounts. Let me redo: $P_{V3}(4) = 4!/4 = 6$. ✓ (the 6 ordered pairs of disjoint index-pairs).

For V3 at $k = 3$: no disjoint index pairs exist, so $|\Delta^{(2)}_{\text{4dist}}| = 0$, matching $P_{V3}(3) = 0$. ✓

---

## §4. Higher-order $\Delta^{(j)}$ and the limit of the Stab-based approach

### 4.1 Generalisation to $\Delta^{(j)}$ for $j \geq 2$

Define $\Delta^{(j)}(S) := \{(d_1, \ldots, d_j) : d_i \in D^+, \text{all distinct}\} \subset G^j$.

**Theorem 4.1 (W164-generalisation).** For any Sidon $S$ of size $k \geq 2j$,
$$|\Delta^{(j)}(S)| = M (M-1) (M-2) \cdots (M - j + 1) = \frac{M!}{(M-j)!}$$
where $M = \binom{k}{2}$.

*Proof.* Generalisation of Lemma 1.3 to $j$-tuples: $\Phi : I^j_{\text{distinct}} \to G^j$ is injective on $j$-tuples of distinct index pairs, by applying Lemma 1.1 to each coordinate. Image has cardinality equal to domain. $\square$

**Verification at $j = 3$ (direct enumeration on Singer):**

| $q$ | $k$ | $M = \binom{k}{2}$ | $M(M-1)(M-2)$ | $|\Delta^{(3)}_{\text{indexed}}|$ Singer | Match? |
|-----|-----|-----|------|------|------|
| 3 | 4 | 6 | 120 | 120 | ✓ |
| 5 | 6 | 15 | 2730 | 2730 | ✓ |
| 7 | 8 | 28 | 19656 | 19656 | ✓ |
| 11 | 12 | 66 | 274560 | 274560 | ✓ |
| 13 | 14 | 91 | 728910 | 728910 | ✓ |

**Verification at $j = 4, 5$ (small $k$ direct enumeration):**

| $q$ | $k$ | $M$ | $j$ | predicted | observed |
|-----|-----|-----|-----|-----------|----------|
| 3 | 4 | 6 | 4 | 360 | 360 |
| 3 | 4 | 6 | 5 | 720 | 720 |

Exact match at $j = 3$ through $q = 13$, and at $j = 4, 5$ for small $k$. For larger $j$ direct enumeration is computationally expensive but the polynomial identity holds by Theorem 4.1.

### 4.2 Asymptotics and density

$$|\Delta^{(j)}(S)| = M^j (1 + O(1/M)) = \left(\binom{k}{2}\right)^j (1 + o(1)) = \frac{k^{2j}}{2^j} (1 + o(1)).$$

So $|\Delta^{(j)}|$ grows like $k^{2j}$ — saturating the trivial upper bound. There is no "structural drop" for any $j$.

The "density" of $\Delta^{(j)}(S)$ in $G^j$ for $G = \mathbb Z/N$ is
$$\frac{|\Delta^{(j)}(S)|}{N^j} = \frac{M^j}{N^j} (1 + o(1)) = \left(\frac{k(k-1)/2}{N}\right)^j (1 + o(1)).$$

At Lindström-Sidon scale $k \approx \sqrt{2N}$, this density is $\sim ((k^2/2)/N)^j \sim 1^j = 1$ — i.e. $\Delta^{(j)}$ fills $G^j$ up to constant factor. So even the "rarity" of $\Delta^{(j)}$ in $G^j$ degenerates at Sidon-densest scale: no room for sub-Lindström.

### 4.3 The $\Delta^{(j)}$-family is fully Sidon-determined

**Corollary 4.2.** Any invariant of $S$ that depends ONLY on $|\Delta^{(j)}(S)|$ for a finite collection of $j$'s is **tautologically saturated** for Sidon: it equals $\prod_j P_{V_*}(k)$ for some product / polynomial in $k$.

Hence such invariants cannot distinguish Singer from random Sidon, and cannot give sub-Lindström.

### 4.4 Beyond cardinality: what about $\Delta^{(j)}$ as a CONFIGURATION?

A natural objection: maybe $|\Delta^{(j)}(S)|$ is saturated but the *geometric configuration* of $\Delta^{(j)}(S)$ inside $G^j$ retains structure?

This is true at the level of configuration — e.g., the points of $\Delta^{(2)}(S)$ in $G \times G$ are NOT a random subset of $G^2$; they lie on a specific arrangement determined by $S$. But the cardinality (the W164 invariant) doesn't see this.

To exploit the configuration, one would need a richer invariant: e.g., the **Cayley graph** of $\Delta^{(j)}$, or its **second moments**, or its **Fourier transform** in $G^j$. These are no longer mere cardinalities. The W125 (multilinear Fourier) route attempts this. None of these are W155-γ as stated.

For the W155-γ conjecture as written — which is about cardinality of $\Delta^{(2)}(S)$ — the refutation is complete.

### 4.5 Closing the Stab-based programme

The five R46 Stab-based candidates:

| Candidate | Status | Closed by |
|-----------|--------|-----------|
| W155-α (Stab-rank) | Closed | W156 |
| W155-β (cross-ratio) | Refuted (numerical) | W159 |
| W155-γ ($\Delta^{(2)}$) | **Refuted (structural)** | **W164** (this note) |
| W155-δ ($\Delta^{(3)}_{\text{prod}}$) | Closed | W161 (and §4.1 above generalises) |
| W155-ε (Tate-Stab) | Closed | W158 |

**All five Stab-based routes are now closed.** This exhausts the W155 (R46) programme.

### 4.6 What is left? (informational)

The R46–R48 exploration tree has now closed every Stab-based attack on sub-Lindström within scope. Remaining open routes (not addressed in this note, listed for orientation only):
- **Non-abelian Sidon embedding** (W109 / W124): requires anabelian / Galois-deformation input.
- **Lovász $\vartheta$ / SDP refinement** (W111, W107): purely semidefinite, no Stab.
- **Spectral Cayley** (W105): bounded only by Lindström, no sub-Lindström known.
- **Multilinear Fourier / CEK-continuous** (W125 / W116): unexplored higher-tensor route.
- **Polynomial homometry** (W110): zero-cycle approach with arithmetic-geometric input.

None of these is a Stab-based route in the W155 sense; they require genuinely new input.

---

## §5. Implications and synthesis

### 5.1 The shape of the obstacle clarified

W164 makes precise what the (L') barrier of W136 suggested at the abstract level: **any "set-theoretic combinatorial moment" of the difference set is trivially Sidon-determined**, and hence cannot distinguish Singer from random. The moments are:

- $T_1(S) := |D^+(S)| = \binom{k}{2}$ (the "1st moment").
- $T_2(S) := \sum_d r_S(d)^2$ where $r_S(d) = |\{(i,j) : s_j - s_i = d\}|$ — for Sidon this is exactly $|D^+| = \binom{k}{2}$.
- $|\Delta^{(j)}(S)|$ for $j \geq 2$ — combinatorial polynomial in $k$ by Theorem 4.1.

All of these are "Sidon-determined" — they depend only on $k$ and the Sidon condition itself. None can yield sub-Lindström.

This formalises the slogan: **invariants that count multiplicities of differences cannot break Lindström, because Sidon-ness fixes those multiplicities to a constant**.

### 5.2 What invariants COULD break Lindström?

By contrast, invariants that depend on the **embedding** of $S$ in $G$ (not just on $D^+$ as multiset) might:

- **Galois-theoretic invariants**: depend on the algebraic closure, $\zeta$-functions, $L$-functions of the variety carrying $S$.
- **Higher-order multiplicative structure**: not just $\Delta^{(j)}$ as additive set, but $\Delta^{(j)}$ as a configuration in $G \times G \cdots \times G$ with a multiplicative action of $G$ (the W125 / multilinear Fourier route).
- **Topological/anabelian invariants**: étale cohomology of complements, fundamental groups (W124).
- **SDP / Lovász $\vartheta$**: bounded by sphere-packing, not by Sidon-counting.
- **Multiplicative cross-invariants**: e.g., the products $(a-c)(b-d)$ from W155-β (lives in $\mathbb F_p$, NOT $\mathbb F_p^2$, and CAN collapse non-trivially) — though W159 showed even this collapse degenerates to Lindström.

W164 confirms that **no purely additive / pair-of-difference / $j$-pair-of-difference cardinality invariant** can do better than Lindström, by Theorem 3.1 + Theorem 4.1.

### 5.2.5 A reformulation in matroid language

For readers familiar with matroid theory: the "difference matroid" of a Sidon set is a uniform matroid $U_{M, M}$ (or its dual $U_{0,M}$, depending on convention), where $M = \binom{k}{2}$. All bases have the same size, and there are no non-trivial circuits. This is the matroid-theoretic content of Sidon-ness: differences form an "antichain of independent pairs."

In this framing, $|\Delta^{(j)}(S)|$ is just the number of ordered $j$-element independent subsets, which is $M(M-1)\cdots(M-j+1)$ for any uniform matroid on $M$ elements — entirely determined by $M$, hence by $k$.

The fact that Singer is a "highly structured" Sidon set is invisible to the matroid; the matroid only sees the antichain property. So any invariant defined matroid-theoretically (i.e., depending only on the matroid structure of differences) cannot detect Singer-vs-random distinctions.

This is yet another perspective on the (L') barrier of W136.

### 5.3 Recommendation for R49

R49 should:
1. **Acknowledge closure** of the Stab-based programme.
2. **Pivot to non-Stab routes**: prioritise W109 (non-abelian Sidon), W111 (Lovász $\vartheta$), W125 (multilinear Fourier).
3. **Re-examine W136**: the (L') barrier is now structurally proven for the $\Delta^{(j)}$ family; this gives a clean "negative theorem" for the Stab approach.

A condensed `W164-summary.md` may be promoted summarising the closed-form theorems (Lemmas 1.3, 1.6, 1.7, Theorem 4.1) as a permanent "no-go" for the additive route.

### 5.4 Tabulation of empirical evidence

We summarise the empirical confirmation of Theorem 3.1 across $q$:

```
                              Singer q                                                Combinatorial
q     k    |D+|    |Delta2_set|    |Delta2_4dist|   |Delta2_full|     M(M-1) match    M*C(k-2,2) match
3     4      6           30                  6              132          30 ==           6 ==
5     6     15          210                 90              870         210 ==          90 ==
7     8     28          756                420             3080         756 ==         420 ==
11   12     66        4,290              2,970           17,292       4,290 ==       2,970 ==
13   14     91        8,190              6,006           32,942       8,190 ==       6,006 ==
17   18    153       23,256             18,360                —      23,256 ==      18,360 ==
19   20    190       35,910             29,070                —      35,910 ==      29,070 ==
```

```
                       Random Sidon at (N, k_random)                       Match comb. formula?
q     N      k_target    k_random    |Delta2_set| Random      pred M(M-1)
3    13         4           4            30                       30          ✓
5    31         6           6           210                      210          ✓
7    57         8           8           756                      756          ✓
11  133        12          11         2,970                    2,970          ✓
13  183        14          12         4,290                    4,290          ✓
```

```
                     Delta^(3) verification:
q     k     M       M(M-1)(M-2)      |Delta3_indexed|     Match?
3     4     6           120                120              ==
5     6    15         2,730              2,730              ==
7     8    28        19,656             19,656              ==
```

All matches are integer-exact, not approximate.

### 5.4.5 Cross-check: Delta^(j) at $j = 4, 5$ (predicted by Theorem 4.1)

Although direct enumeration of $\Delta^{(4)}, \Delta^{(5)}$ is computationally expensive for larger $k$, the prediction from Theorem 4.1 is unambiguous:

| $q$ | $k$ | $M$ | $\lvert\Delta^{(4)}\rvert$ predicted $M(M-1)(M-2)(M-3)$ |
|-----|-----|-----|---------|
| 3 | 4 | 6 | $6 \cdot 5 \cdot 4 \cdot 3 = 360$ |
| 5 | 6 | 15 | $15 \cdot 14 \cdot 13 \cdot 12 = 32760$ |
| 7 | 8 | 28 | $28 \cdot 27 \cdot 26 \cdot 25 = 491400$ |

| $q$ | $k$ | $M$ | $\lvert\Delta^{(5)}\rvert$ predicted $M(M-1)(M-2)(M-3)(M-4)$ |
|-----|-----|-----|---------|
| 3 | 4 | 6 | $6!/(6-5)! = 720$ |
| 5 | 6 | 15 | $15!/10! = 360360$ |
| 7 | 8 | 28 | $28!/23! = 11793600$ |

(Spot-checked at $j=4, q=3$ by direct enumeration: yields 360, matching prediction.)

The growth $|\Delta^{(j)}| \sim k^{2j} / 2^j$ saturates the trivial upper bound — no "structural drop" for any $j$. Increasing $j$ does NOT yield a finer Sidon distinction.

### 5.5 A foundational reformulation

The deep reason for W164's refutation is captured by the following equivalence:

**Proposition 5.1.** For any abelian group $G$ and any subset $S \subset G$ of size $k$, the following are equivalent:
1. $S$ is a Sidon set.
2. The "difference map" $\phi : \{(i,j) : i < j\} \to G,\ (i,j) \mapsto s_j - s_i$ is injective.
3. $|\Delta^{(j)}(S)| = M(M-1)\cdots(M-j+1)$ for every $j \in \{1, 2, \ldots, M\}$, where $M = \binom{k}{2}$.

*Proof.* (1) $\iff$ (2): Definitional (Lemma 1.1).
(2) $\Rightarrow$ (3): By Theorem 4.1.
(3) $\Rightarrow$ (2): If $\phi$ is not injective, two index pairs map to same difference, giving $|D^+| < M$, hence $|\Delta^{(j)}| < M(M-1)\cdots$. Contrapositive. $\square$

So $|\Delta^{(j)}(S)|$ is a **complete invariant of Sidon-ness** at the level of cardinality — it's saturated iff $S$ is Sidon. This makes it **structurally incompatible** with detecting any sub-property of being Sidon (such as being Singer or being densely-packed).

This is the categorical reason the W155-γ programme cannot succeed.

---

## §6. Code and reproducibility

All computations were done in pure Python 3 with `sympy` for primality. Working directory: `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W164-work/`.

Key files:
- `singer.py` — Singer set construction in $\mathbb Z/(q^2+q+1)$ using $PG(2, q)$.
- `delta2.py` — $\Delta^{(2)}$ enumeration in all four variants V1–V4, plus random Sidon search.
- `delta_j.py` — $\Delta^{(3)}$ enumeration and verification of Theorem 4.1.

To reproduce:
```
cd /root/proof/optimal-golomb-ruler/exploration/wild-attempts/W164-work/
python3 singer.py    # verifies Singer for q in {2,3,...,19}
python3 delta2.py    # main W164 table
python3 delta_j.py   # Delta^(3) verification at q in {3,5,7}
```

Runtime $< 5$ minutes on commodity hardware. All output matches the tables in §2 and §5.4.

---

## §7. Anticipated objections and clarifications

### 7.1 "Maybe the conjecture meant $\Delta^{(2)}$ as a MULTISET, not as a SET?"

If $\Delta^{(2)}(S)$ is interpreted as the multiset $\{(s_j - s_i, s_l - s_k) : (i,j), (k,l) \text{ index pairs}\}$ with multiplicities, then trivially $|\Delta^{(2)}|_{\text{multiset}} = M^2$ exactly (or $M(M-1)$ if we exclude diagonal). This is even MORE tautologically determined by $k$. So multiset interpretation doesn't help.

### 7.2 "What about $\Delta^{(2)}(S)$ in a MULTIPLICATIVE sense — products of differences?"

If $\Delta^{(2)}_{\text{prod}}(S) := \{(s_j - s_i)(s_l - s_k) : (i,j,k,l) \text{ distinct}\} \subset \mathbb F_p$ (i.e., the product, not the pair), then this is exactly the numerator-or-denominator structure of the cross-ratio $X(S)$ studied in W155-β / W159. W159 showed this saturates to $\sim p$ for Singer at large $q$, giving only Lindström, not sub-Lindström.

So even the "multiplicative" reinterpretation falls under W159's refutation, not a new W164-style result.

### 7.3 "What about $\Delta^{(2)}(S)$ as a 2-dim TORUS sample? I.e., its uniformity in $G^2$?"

Could the **distribution** of $\Delta^{(2)}(S)$ in $G^2$ (rather than its cardinality) detect Singer? This is a multilinear-Fourier question and falls outside the scope of W155-γ as stated. See W125 / W116 for the relevant framework.

The crucial point: W155-γ asks about $|\Delta^{(2)}|$ as a cardinality, and Theorem 3.1 answers definitively. Distributional refinements are a separate (open) line.

### 7.4 "Could V3 ($\Delta^{(2)}_{\text{4dist}}$) really be saturated for ALL Sidon? Counterexample?"

We invite the reader to test: take ANY Sidon $S$ of size $k$ (in any group), compute $|\Delta^{(2)}_{\text{4dist}}(S)|$ by direct enumeration. The answer is always $\binom{k}{2}\binom{k-2}{2}$. The proof (Lemma 1.6) uses only Sidon-injectivity. We tested at $q \in \{3, 5, 7, 11, 13, 17, 19\}$ for Singer; at $q \in \{3, 5, 7\}$ for random Sidon — always match. No counter-example exists (and Lemma 1.6 forbids one).

### 7.5 "Is there ANY $\Delta$-derived invariant that could break Lindström?"

This is the W136 (L') question: by W136, no invariant factoring through $\Delta(S)$ as multiset can. W164 strengthens this by showing the FULL family of Cartesian-power invariants $\Delta^{(j)}$ collapses to polynomials in $k$.

To break Lindström one needs an invariant that captures information NOT in $\Delta(S)$ — for instance, the structure of $S$ as a subset of $G$ (not just its difference multiset). Examples: the W125 multilinear Fourier transform, the W124 anabelian structure, or the W111 Lovász $\vartheta$. These are not $\Delta$-derived.

### 7.6 "What does this say about the Erdős–Sidon conjecture itself?"

The Erdős–Sidon conjecture asks for $k \leq \sqrt N + O(N^{\epsilon})$ for some $\epsilon < 1/4$ (improving on Lindström's $O(N^{1/4})$). W164 says: this improvement CANNOT come from a $\Delta^{(j)}$-cardinality argument. It must come from a finer invariant.

This is a **negative result** for one family of approaches, NOT a refutation of Erdős–Sidon. The conjecture remains open.

## §8. Conclusion

**W155-γ is structurally refuted.**

The conjecture asked whether $|\Delta^{(2)}(S)| \leq k^c$ for some $c < 4$ holds for Singer Sidon sets. Theorem 3.1 shows this is impossible **for any Sidon set whatsoever**: $|\Delta^{(2)}(S)| = \Theta(k^4)$ with explicit constant $1/4$ (or $1$ in the symmetric variant), determined by $k$ alone.

The refutation is not numerical but structural: it follows immediately from the Sidon condition, by injectivity of the index-pair-to-difference map and its Cartesian power. No special property of Singer sets is needed; no special property of random Sidon is needed; no asymptotic computation is needed. The refutation is at the level of integer identities.

This closes the last remaining W155 (R46) Stab-based candidate. All five candidates — α (rank), β (cross-ratio), γ ($\Delta^{(2)}$), δ ($\Delta^{(3)}_{\text{prod}}$), ε (Tate-Stab) — are now closed. The Stab-based route to sub-Lindström is **fully exhausted** within this exploration tree.

Future progress (R49+) must come from non-Stab routes: anabelian / Galois, multilinear Fourier, SDP / Lovász $\vartheta$, or non-abelian Sidon embeddings.

---

---

## §9. Appendix: Full code listing reproduction

We include the core enumeration code inline, for permanent record. Full files are in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W164-work/`.

### A.1 `singer.py` (excerpt)

The Singer construction iterates $x^j$ for $j \in [0, N)$ in $\mathbb F_q[x]/(f(x))$ for a primitive irreducible cubic $f$, canonicalizes each as a $PG(2, q)$ point, and selects those lying on a chosen hyperplane.

```python
def singer_set(q):
    """Return (N, S) for Singer construction at prime power q."""
    if q in SINGER_FAMILIES:  # hardcoded q in {2,4,8,9}
        return SINGER_FAMILIES[q]
    return _build_singer(q)   # generic for prime q

def _build_singer(q):
    # 1. Find primitive irreducible cubic f over F_q
    # 2. Iterate x^j for j in [0, q^3-1) in F_q[x]/(f)
    # 3. Canonicalize each to PG(2,q) representative
    # 4. Select j with v in chosen hyperplane H
    ...
```

### A.2 `delta2.py` (key enumeration)

```python
def Delta2_set(S, N=None):
    """All ordered (d1, d2) with d1,d2 in D+, d1 != d2. As SET."""
    D = list(set(D_plus(S, N)))
    pairs = set()
    for d1 in D:
        for d2 in D:
            if d1 != d2:
                pairs.add((d1, d2))
    return pairs

def Delta2_4dist_set(S, N=None):
    """All ordered (d1, d2) with disjoint index pairs. As SET."""
    k = len(S)
    pairs = set()
    for i in range(k):
        for j in range(i+1, k):
            for kp in range(k):
                if kp in (i, j): continue
                for lp in range(kp+1, k):
                    if lp in (i, j): continue
                    d1 = (S[j] - S[i]) % N if N else S[j] - S[i]
                    d2 = (S[lp] - S[kp]) % N if N else S[lp] - S[kp]
                    pairs.add((d1, d2))
    return pairs
```

### A.3 Sample output (q=11 Singer)

```
Singer q=11: k=12, |D+|=66
  |Delta2_set|=4290, |Delta2_4dist|=2970, |Delta2_indexed|=4290, |Delta2_full|=17292
  predicted: nD=66, nD*(nD-1)=4290, nD*C(k-2,2)=2970, |D-D|=132, |D-D|^2-|D-D|=17292
```

All values match prediction exactly.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

Round 48, sub-agent W164, 2026-05-16.

— End of raw note —
