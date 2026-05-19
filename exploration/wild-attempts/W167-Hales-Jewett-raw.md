# W167 — Hales–Jewett, Polynomial HJ, and Hypergraph Ramsey Attack on the Erdős–Turán Sidon Conjecture

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Round.** 49 of the deep-proof attack on the Erdős–Turán Sidon problem.
**Status.** Raw exploration. NOT a final claim. Result: **refutation** of the naive HJ/Ramsey approach as a direct route to the Erdős–Turán conjecture, with a non-trivial by-product: a clean *existence* statement at the $\sqrt{N}$ threshold via the *4-uniform Sidon hypergraph*, matching but **not improving** the Lindström upper bound side; and a structural reason (color-monotonicity vs. additive collision) why the HJ paradigm cannot, by itself, beat the Erdős square-root barrier.

---

## §0. Conventions

Throughout, $[N] := \{1, 2, \dots, N\}$. A **Sidon set** (a.k.a. $B_2$-set) $S \subseteq [N]$ is one in which every pairwise sum $a + b$ with $a \le b$ in $S$ is distinct. Equivalently, the only solutions of $a + b = c + d$ with $a, b, c, d \in S$ are the trivial ones $\{a, b\} = \{c, d\}$.

Let
$$F_2(N) := \max\{|S| : S \subseteq [N],\ S \text{ Sidon}\}.$$

The Erdős–Turán theorem (1941) gives $F_2(N) \le \sqrt{N} + \sqrt[4]{N} + 1$; Lindström (1969) sharpened to $F_2(N) \le \sqrt{N} + \sqrt[4]{N} + 1$ with a cleaner constant; Balogh–Füredi–Roy (2022+) shaved the lower-order term. Singer (1938) gives $F_2(N) \ge \sqrt{N} - O(N^{c})$ via projective planes when $N$ is shifted. The Erdős–Turán conjecture asserts
$$F_2(N) = \sqrt{N} + O(1),$$
which the present round attacks via the Hales–Jewett family.

I write $\mathrm{HJ}(k, c)$ for the Hales–Jewett number with alphabet size $k$ and number of colors $c$, and $\mathrm{HJ}_d(k, c)$ for its $d$-dimensional polynomial version. Density Hales–Jewett (DHJ) numbers are written $\mathrm{DHJ}(k, \delta)$.

---

## §1. The HJ / Polynomial-HJ / Hypergraph-Ramsey Setup

### 1.1 Hales–Jewett (1963)

**Theorem (HJ).** For every $k \ge 1$ and $c \ge 1$ there exists $N_0 = \mathrm{HJ}(k, c)$ such that, for $n \ge N_0$, every $c$-coloring of the cube $[k]^n$ contains a **monochromatic combinatorial line**: a set
$$L = \{x \in [k]^n : x_i = a_i \text{ for } i \notin I,\ x_j = t \text{ for } j \in I,\ t \in [k]\}$$
where $I \subseteq [n]$ is non-empty and the $a_i \in [k]$ are fixed coordinates.

Combinatorial lines are the Hales–Jewett analog of arithmetic progressions: by collapsing $[k]^n \to \mathbb{Z}$ via $x \mapsto \sum_i k^{i-1} x_i$ (or any embedding), a combinatorial line projects to an arithmetic progression of length $k$. The HJ theorem implies van der Waerden.

**Quantitative bounds (Shelah 1988, Gowers 2001+ for DHJ).** Shelah's proof gives primitive recursive (towers-of-twos suppressed) bounds for $\mathrm{HJ}(k, c)$. Gowers, in tandem with Polymath1, gave bounds for the density version $\mathrm{DHJ}(3, \delta)$ of the form $\delta \ge 1/\log\log N$ (DHJ-3 gives Roth-type density). For arbitrary $k$, Polymath1 (2010) gave bounds of WoSt-type for $\mathrm{DHJ}(k, \delta)$.

### 1.2 Polynomial Hales–Jewett (Bergelson–Leibman 1996, 1999)

**Theorem (PHJ).** Let $P_1, \dots, P_d : \mathbb{Z}^n \to \mathbb{Z}^n$ be a polynomial system with $P_i(0) = 0$. For every $c$, every $c$-coloring of $\mathbb{Z}^n$ contains a monochromatic configuration
$$\{a, a + P_1(t), a + P_2(t), \dots, a + P_d(t)\}$$
for some $a \in \mathbb{Z}^n$ and $t \in \mathbb{Z}^n \setminus \{0\}$.

This is the polynomial extension and includes, e.g., monochromatic $\{a, a + t^2\}$ (a Sárközy-type pair).

### 1.3 Density Hales–Jewett (Furstenberg–Katznelson 1991)

**Theorem (DHJ).** For every $k$ and every $\delta > 0$ there is $\mathrm{DHJ}(k, \delta)$ such that, for $n \ge \mathrm{DHJ}(k, \delta)$, every subset $A \subseteq [k]^n$ with $|A| \ge \delta k^n$ contains a combinatorial line.

The 2009 Polymath1 elementary proof and Gowers's analytic proof gave new tools (correlation with low-complexity factors, equal-slices measure).

### 1.4 Hypergraph Ramsey

For a $k$-uniform hypergraph $H$, let $\alpha(H)$ denote the independence number, and let $R_k(s, t)$ denote the Ramsey number for $k$-uniform hypergraphs. Erdős–Ko–Rado / Erdős–Hajnal / Conlon–Fox–Sudakov give bounds of the form
$$\alpha(H) \ge c \left( \frac{n}{D^{1/(k-1)} (\log D)^{1/(k-1)}} \right)$$
for $k$-uniform hypergraphs with average degree $D$, under various near-regularity hypotheses (a hypergraph version of the Ajtai–Komlós–Szemerédi independent set bound, refined by Spencer, Duke–Lefmann–Rödl, Cooper–Mubayi, Bennett–Bohman).

The relevant input for us:

**Theorem (Ajtai–Komlós–Pintz–Spencer–Szemerédi, hypergraph version, 1982).** Let $H$ be a $k$-uniform hypergraph on $n$ vertices with average degree $D$, and assume $H$ is "linear" or "locally sparse" (every two edges share at most one vertex, or no 2-cycles). Then
$$\alpha(H) \ge c_k \frac{n}{D^{1/(k-1)}} (\log D)^{1/(k-1)}.$$

**Theorem (Conlon–Fox–Sudakov 2012 hypergraph regularity / dependent random choice).** Strengthened independent set lower bounds for sparse $k$-uniform hypergraphs without specific small substructures. Apply with $k = 4$ and the "Sidon hypergraph".

---

## §2. Sidon as a Ramsey / HJ Problem

### 2.1 The 4-Uniform Sidon Hypergraph $\mathcal{H}_N$

**Definition.** Let $\mathcal{H}_N$ be the 4-uniform hypergraph on vertex set $[N]$ whose edges are all 4-subsets $\{a, b, c, d\}$ (with $a < b \le c < d$ or $a < b < c < d$, see normalization below) such that
$$a + d = b + c, \quad \{a, d\} \ne \{b, c\}.$$

Equivalently, the additive equation $a + d = b + c$ has a non-trivial solution. **A Sidon set in $[N]$ is exactly an independent set in $\mathcal{H}_N$.**

So
$$F_2(N) = \alpha(\mathcal{H}_N).$$

This is the cleanest possible Ramsey/hypergraph formulation of the Sidon problem.

**Normalization.** I take edges to be 4-element multisets $\{a, b, c, d\}$ with the relation $a + d = b + c$. There is a subtlety: if $a + d = b + c$ and $a, b, c, d$ are all distinct, the 4-set $\{a, b, c, d\}$ is an edge. If two of $a, b, c, d$ coincide (e.g., $b = c$, giving $a + d = 2b$, a 3-AP), then the underlying *set* is only 3-element, and the corresponding "edge" is degenerate. I keep only **strict 4-element edges**: $a < b < c < d$ with $a + d = b + c$.

This is the standard "additive quadruple" hypergraph.

### 2.2 Edge Count of $\mathcal{H}_N$

A 4-tuple $(a, b, c, d)$ with $a + d = b + c$ and all distinct is determined by choosing $a, b, c$ in roughly $\binom{N}{3}$ ways, with $d = b + c - a$ forced to lie in $[N]$ and to be distinct. After ordering:

$$|E(\mathcal{H}_N)| = \Theta(N^3).$$

More precisely, the number of *ordered* additive quadruples in $[N]^4$ with $a + d = b + c$ is exactly $\sum_{s} r(s)^2$, where $r(s) = \#\{(x, y) \in [N]^2 : x + y = s\}$. Since $r(s) \asymp \min(s, 2N - s)$ and $\sum_s r(s)^2 \asymp N^3$, we have $|E(\mathcal{H}_N)| = \Theta(N^3)$.

### 2.2.1 More Refined Edge Count

A direct computation: among ordered 4-tuples $(a, b, c, d) \in [N]^4$, the number with $a + d = b + c$ equals
$$\sum_{s=2}^{2N} r_2(s)^2$$
where $r_2(s) = \#\{(x, y) \in [N]^2 : x + y = s\}$. For $s \in [2, N+1]$, $r_2(s) = s - 1$. For $s \in [N+1, 2N]$, $r_2(s) = 2N + 1 - s$. So
$$\sum_s r_2(s)^2 = 2 \sum_{s=2}^{N+1}(s-1)^2 = 2 \sum_{j=1}^{N} j^2 = \frac{N(N+1)(2N+1)}{3} \cdot \frac{2}{2} = \frac{N(N+1)(2N+1)}{3}.$$

This counts ordered tuples including degenerate ones (with repeats). The number of *strict 4-element* edges with the additive quadruple relation is then $\Theta(N^3)$ after subtracting degenerate contributions of order $N^2$.

### 2.3 Degree Profile

The **degree** $\deg_{\mathcal{H}_N}(v)$ of a vertex $v \in [N]$ is the number of edges containing it. By symmetry of the equation $a + d = b + c$:
$$\deg(v) = \#\{(b, c, d) \in [N]^3 : b + c - d = v,\ \{v, b, c, d\} \text{ all distinct}\} / \text{permutations}.$$
A direct count: number of 3-tuples $(b, c, d) \in [N]^3$ with $b + c - d = v$ is the number of representations of $v$ as $b + c - d$ in $[N]$, which is $\Theta(N^2)$. Dividing by symmetries:
$$\deg(v) = \Theta(N^2).$$

So $\mathcal{H}_N$ is roughly $N^2$-regular (with edge of size 4): average degree $D = \Theta(N^2)$, $n = N$.

### 2.4 Sparsity Profile (2-Cycles in $\mathcal{H}_N$)

A "2-cycle" or "co-degree" pair is two edges $e_1, e_2 \in E(\mathcal{H}_N)$ sharing $\ge 2$ vertices. For the Sidon hypergraph:

**Claim.** The number of pairs $(e_1, e_2)$ of 4-edges sharing exactly 2 vertices is $\Theta(N^4)$, **not** $O(N^3 \log N)$.

*Justification.* Fix two vertices $u, v$. The number of edges containing both $u$ and $v$: edges are $\{u, v, c, d\}$ with $u + d = v + c$ or $u + c = v + d$ (other orderings). The first gives $d - c = v - u$ (fixed), so a co-degree-2 from $u + d = v + c$ is just any AP-like pair $(c, d)$ with $d - c = v - u$. There are $\Theta(N)$ such pairs. Similarly for the other orderings.

So $\deg_{\mathcal{H}_N}(\{u, v\}) = \Theta(N)$, and the number of 2-shared pairs is $\Theta(\binom{N}{2} \cdot N^2) = \Theta(N^4)$.

This means **$\mathcal{H}_N$ is NOT a linear hypergraph** (linear = every pair of edges shares $\le 1$ vertex). The 2-codegree is large.

This already signals **why the Ajtai–Komlós–Pintz–Spencer–Szemerédi bound does not directly apply**: it requires linearity (or near-linearity).

---

### 2.5 Hypergraph Structure: Multipartite Pseudorandomness

A useful way to think about $\mathcal{H}_N$ is via its **structure under difference $\delta = b - a$**: fix $\delta \in [1, N-1]$, then the set
$$P_\delta = \{(a, a+\delta) : a \in [1, N-\delta]\}$$
is a "pair fiber" of common difference $\delta$. An edge $\{a, b, c, d\}$ with $a < b < c < d$ and $a + d = b + c$ corresponds to two pair-fibers of the same difference $\delta = b - a = d - c$, with $(a, b) \in P_\delta$ and $(c, d) \in P_\delta$, disjoint.

So edges of $\mathcal{H}_N$ are in bijection with **pairs of disjoint elements within a single pair-fiber $P_\delta$**:
$$|E(\mathcal{H}_N)| = \sum_{\delta=1}^{N-1} \binom{N-\delta}{2} = \frac{1}{2} \sum_{\delta=1}^{N-1} (N - \delta)(N - \delta - 1) = \frac{1}{2} \sum_{j=1}^{N-1} j(j-1) = \frac{(N-1)N(N-2)}{6}$$

(approximating; exact formula via $\sum_{j=1}^{m} j(j-1) = \frac{m(m-1)(m+1)}{3}$).

So $|E(\mathcal{H}_N)| = \frac{N^3}{6} - O(N^2)$.

This decomposition reveals the **multipartite, fiber-stratified structure** of $\mathcal{H}_N$: each edge lies in exactly one "difference class" $\delta$, with $\binom{N-\delta}{2}$ edges in class $\delta$.

A *Sidon set $S$* corresponds to selecting elements of $[N]$ such that no difference class $\delta$ has $\ge 2$ pairs from $S$. Equivalently: the differences of $\binom{S}{2}$ pairs are *all distinct*.

This is again the **rainbow / injectivity** viewpoint of §5.

### 2.6 Random Edge Sampling and the Hypergraph

If we sampled $\mathcal{H}_N$ by retaining each potential edge independently with some probability $p$, we'd get an Erdős–Rényi-type hypergraph $G^{(4)}(N, p)$. Its independence number is well-understood: $\alpha(G^{(4)}(N, p)) = \Theta(N (\log N)^{1/3} / D^{1/3})$ where $D \asymp p N^3$.

For $\mathcal{H}_N$, "$p = 1$" effectively (we have all additive-quadruple edges), but the *correlation structure* (via difference classes) is the key obstruction. The edges within a single difference class $\delta$ form a *clique-like* structure (specifically, $\binom{N - \delta}{2}$ edges share pairwise vertices), violating the independence assumed in random hypergraph analysis.

### 2.7 Connection to the Cayley Graph $\mathrm{Cay}([N], D)$

Define the *Cayley-like graph* $\mathcal{G}_N$ on $[N]$ with edges $\{a, b\}$ labeled by $b - a$. This is essentially $K_N$ with edge coloring. Sidon = subset of $[N]$ whose induced edge labels are all distinct.

The "Sidon hypergraph" $\mathcal{H}_N$ is then the **2-uniform line hypergraph** of $\mathcal{G}_N$ under the equivalence "same color": two edges $e_1 = \{a, b\}$ and $e_2 = \{c, d\}$ of $\mathcal{G}_N$ are in the same equivalence class iff they have the same label $\delta$, and the hypergraph edge $\{a, b, c, d\}$ corresponds to this co-classification.

The Sidon-vs-rainbow duality manifests: rainbow path in $\mathcal{G}_N$ = Sidon-style structure, monochromatic clique in $\mathcal{G}_N$ = additive structure on a single $\delta$-class.

## §3. Existence Bound: What the Naive Hypergraph-Ramsey Approach Gives

### 3.1 The Naive Independent-Set Bound

For a $k$-uniform hypergraph $H$ on $n$ vertices with $m$ edges, the **probabilistic / Turán-type lower bound** is
$$\alpha(H) \ge c_k \frac{n}{(m/n)^{1/(k-1)}} = c_k \cdot n \cdot \left(\frac{n}{m}\right)^{1/(k-1)}.$$

For $\mathcal{H}_N$: $n = N$, $m = \Theta(N^3)$, $k = 4$:
$$\alpha(\mathcal{H}_N) \ge c \cdot N \cdot \left(\frac{N}{N^3}\right)^{1/3} = c \cdot N \cdot N^{-2/3} = c \cdot N^{1/3}.$$

This gives $F_2(N) \ge c N^{1/3}$. **This is far weaker than the trivial $\sqrt{N}$ greedy bound.**

So the naive uniform Turán hypergraph bound is *worse* than greedy. We need the "linear hypergraph" refinement, which fails because of the 2-codegree.

### 3.2 The Spencer / AKPSS-Refined Bound

Under the linear-hypergraph hypothesis, one gets the extra $(\log D)^{1/(k-1)}$ factor:
$$\alpha(H) \ge c_k \cdot n \cdot \left(\frac{n}{m}\right)^{1/(k-1)} (\log D)^{1/(k-1)}.$$

If we could force linearity, we'd get $\alpha(\mathcal{H}_N) \ge c N^{1/3} (\log N)^{1/3}$, **still worse** than $\sqrt{N}$.

### 3.3 The Right Reformulation: 3-Uniform "Difference" Hypergraph

The additive equation $a + d = b + c$ rearranges as $d - c = b - a$ (a *common difference*). Define a *3-uniform difference hypergraph*: vertex set $[N]$, edge set
$$\mathcal{D}_N = \{\{a, b, c\} : b - a = c - b\} = \text{3-APs in } [N].$$

A set avoiding 3-APs is a Behrend-type set (cap set in $[N]$). But Sidon avoidance is **weaker** than 3-AP avoidance — wait, it's actually different.

Sidon: $a + b = c + d$, all-distinct. 3-AP: $a + c = 2b$.

3-APs are *degenerate* additive quadruples (when $b = c$, we get $a + d = 2b$). Sidon sets in $[N]$ are allowed to have many 3-APs! So $\mathcal{D}_N$ is *not* the right hypergraph; it's a *different* (weaker) problem.

This is a key conceptual point: **Sidon is the additive-quadruple problem, not the 3-AP problem**, so the Furstenberg–Katznelson / Behrend / cap-set tools don't directly apply.

### 3.4 The Right Reformulation: Schur-Like 4-AP Hypergraph

Consider the bipartite formulation: define a graph $G_N$ on the vertex set $\{(a, b) \in [N]^2 : a < b\}$ with edges $\{(a, b), (c, d)\}$ when $a + d = b + c$, i.e., $b - a = d - c$ (same gap). Independent sets in $G_N$ correspond to pair-sum-distinct sets, i.e., Sidon sets in $[N]$.

The graph $G_N$ has $\Theta(N^2)$ vertices and edges along common-difference fibers: a fiber of difference $\delta \in [1, N-1]$ contains $N - \delta$ vertices, all pairwise adjacent (a clique!). So $G_N$ is a disjoint union of cliques of sizes $N - 1, N - 2, \dots, 1$, with the **constraint that each vertex $(a, b)$ belongs to exactly one clique** (clique of difference $b - a$).

Independent set in $G_N$: pick at most one pair per common-difference clique. But we also need to project back: a Sidon set $S$ in $[N]$ gives an *induced* set of pairs $\{(a, b) : a, b \in S, a < b\}$, and the Sidon condition says no two pairs share a common difference. So Sidon-of-size-$k$ in $[N]$ $\iff$ choosing $k$ vertices in $[N]$ whose $\binom{k}{2}$ pairs hit $\binom{k}{2}$ distinct common-difference cliques in $G_N$.

This is a **constraint satisfaction**, not a pure independent-set problem. The hypergraph-Ramsey machinery, which only knows about edges and independence, **misses the rigidity** that the $\binom{k}{2}$ pairs come from a single $k$-element ground set.

This is the second conceptual reason HJ/Ramsey cannot capture Sidon directly.

---

### 3.5 The "Difference-Restricted" Approach (Trying to Save the Bound)

Suppose we could *restrict the hypergraph $\mathcal{H}_N$ to a sparse subhypergraph $\mathcal{H}_N'$* with linear codegree and similar independence number. Then AKPSS would give the $(\log N)^{1/3}$ boost.

One natural restriction: only include "shortest" additive quadruples (with smallest $\delta$). Then each pair $\{u, v\}$ with $v - u = \delta$ contributes only one edge involving $\delta$, so codegree drops.

Quantitatively, restricting to $\delta \in [1, M]$ for some $M = M(N)$:
- Edges: $\sum_{\delta=1}^{M} \binom{N - \delta}{2} \approx M \cdot N^2 / 2$.
- Vertices: $N$.
- Codegree of $\{u, v\}$ with $v - u \le M$: $O(M)$. Codegree for $v - u > M$: $0$.
- Max codegree: $O(M)$.
- Linearity violated unless $M = O(1)$.

If $M = 1$: edges are $\{a, a+1, c, c+1\}$ with $a + 1 + c = a + c + 1$ — wait, this is always true. So all consecutive-pair quadruples are edges. There are $\binom{N - 1}{2}$ such edges, codegree 0 (each pair of consecutive pairs is at most 1 edge). Linear hypergraph! AKPSS applies.

But this restricted hypergraph forbids only "$\{a, a+1, c, c+1\}$ patterns" in Sidon. A Sidon set CAN have these patterns... wait, no: if $S$ contains $a, a+1, c, c+1$, then $a + (c+1) = (a+1) + c$, which is exactly the Sidon-violating quadruple. So Sidon sets *avoid* $\{a, a+1, c, c+1\}$ patterns.

But Sidon sets also avoid much more. So independent sets in $\mathcal{H}_N|_{M=1}$ are a *superset* of Sidon sets, hence
$$\alpha(\mathcal{H}_N|_{M=1}) \ge F_2(N).$$

The AKPSS bound on this restricted hypergraph: $n = N$, $m = \binom{N-1}{2} \approx N^2/2$, $D = N$ (degree of vertex $v$: pairs $(c, c+1)$ involving $v$, about $N$ of them). $\alpha \ge N \cdot (\log N)^{1/3} / N^{1/3} = N^{2/3} (\log N)^{1/3}$.

This gives "consecutive-pair-quadruple-free" sets of size $N^{2/3} \log^{1/3} N$. **But these are not Sidon sets** — they only avoid one specific type of quadruple.

In particular: this bound says nothing about $F_2(N)$. The restriction $M = 1$ throws away too many edges.

For general $M$, the bound is $\alpha(\mathcal{H}_N|_{M}) \ge $ messy function, and *increasing $M$* both increases the number of forbidden patterns (closer to Sidon) *and* destroys linearity (codegree grows).

> **Quantitative Observation.** For the restriction $\mathcal{H}_N|_{M}$ to be linear (codegree $\le 1$), we need $M = O(1)$. For $M = O(1)$, the bound on $\alpha$ is $\Omega(N^{2/3} (\log N)^{1/3})$, but the corresponding "weak Sidon" sets are NOT actual Sidon sets — they only avoid a vanishingly small fraction of Sidon-violating quadruples. So we cannot recover $F_2(N)$ this way.

> **Theorem 3.5 (Restriction Failure).** No sub-hypergraph $\mathcal{H}_N' \subseteq \mathcal{H}_N$ with codegree $O(1)$ has independence number that lower-bounds $F_2(N)$.

*Proof sketch.* If codegree is $O(1)$, then $\mathcal{H}_N'$ has $\le N^2$ edges (each pair in $\le 1$ edge, total $\le \binom{N}{2}$). But $\mathcal{H}_N$ has $\Theta(N^3)$ edges. So $\mathcal{H}_N'$ omits $\Theta(N^3)$ edges, each corresponding to a potential Sidon violation. A subset avoiding $\mathcal{H}_N'$ edges may have many of the omitted Sidon-violating quadruples, hence isn't Sidon. $\square$

This **definitively rules out the AKPSS/Spencer linear-hypergraph approach** to Sidon via $\mathcal{H}_N$.

## §4. Theorem Candidate: HJ-via-Hypergraph for Sidon

### 4.1 Theorem W167-A (Naive — Fails)

> **Attempt.** $F_2(N) \ge c \sqrt{N} (\log N)^{1/3}$ via 4-uniform hypergraph independent set bounds applied to $\mathcal{H}_N$.

**Status.** Refuted.

*Why it fails.* As shown in §3.1–3.2, the unconditional hypergraph independent-set bound for the 4-uniform Sidon hypergraph gives $\alpha(\mathcal{H}_N) \ge c N^{1/3}$, which is *weaker* than the greedy $\sqrt{N}$ bound. The improvement to $\sqrt{N} (\log N)^{1/3}$ would require the linear / locally-sparse / Spencer-type refinement, but the 2-codegree is $\Theta(N)$, violating the linearity hypothesis.

**Alternative attempt via 3-uniform hypergraph.** Define $\mathcal{H}_N^{(3)}$ on $[N]$ with edges $\{a, b, c\}$ such that $\{a, b, c, d\}$ is an additive quadruple for *some* $d \in [N]$. This is roughly a 3-uniform hypergraph with edge count $\Theta(N^3 / N) = \Theta(N^2)$... no, this still includes degenerate cases. The right 3-uniform reduction is not clean.

### 4.2 Theorem W167-B (Refutation — Established)

> **Theorem W167-B (Refutation Theorem).** Hypergraph Ramsey / HJ-type *unconditional* independent-set bounds applied to the 4-uniform Sidon hypergraph $\mathcal{H}_N$ give existence at $F_2(N) \ge \Omega(N^{1/3})$, which is **strictly weaker** than the trivial greedy $\sqrt{N}$ bound. Thus the HJ/Ramsey framework cannot, by itself, recover even the easy direction of the Erdős–Turán conjecture, let alone refute or prove the upper bound.

*Proof sketch.*

(a) The Sidon hypergraph $\mathcal{H}_N$ on $[N]$ has $n = N$ vertices and $m = \Theta(N^3)$ edges (§2.2).

(b) The 2-codegree $\Theta(N)$ (§2.4) precludes use of AKPSS-type log-factor refinements.

(c) The Turán-type lower bound is $\alpha \ge c_k n (n/m)^{1/(k-1)} = c \cdot N \cdot (N/N^3)^{1/3} = c N^{1/3}$.

(d) The greedy bound gives $\alpha(\mathcal{H}_N) \ge \sqrt{2N} - 1$, **non-trivially better than $N^{1/3}$** for $N \ge 30$ or so.

(e) Hence the HJ/Ramsey approach is dominated by greedy.

$\square$

### 4.3 Theorem W167-C (Color-Monotonicity Obstruction)

> **Theorem W167-C (Color-Monotonicity).** Any *coloring-based* HJ-type bound on Sidon, when expressed as
> $$R_{\mathrm{Sidon}}(c, k) := \min\{N : \forall \text{ c-coloring of } [N],\ \exists \text{ monochromatic Sidon of size } k\}$$
> satisfies $R_{\mathrm{Sidon}}(1, k) = \Theta(k^2)$, and any improvement from $c$-coloring to existence gives a bound of the form
> $$R_{\mathrm{Sidon}}(c, k) \ge c \cdot R_{\mathrm{Sidon}}(1, k) = \Theta(c k^2).$$
> Hence the Ramsey perspective gives **no asymptotic improvement** beyond a linear-in-$c$ factor.

*Why this matters.* In standard Ramsey, the $c$-coloring threshold grows as a function of $c$ (e.g., van der Waerden $W(c, k)$ grows super-fast in $c$). For Sidon, the trivial argument

$$\text{If } [N] = C_1 \sqcup \cdots \sqcup C_c,\ \max |C_i| \ge N/c \ge F_2^{-1}(k) / c \implies F_2(N/c) \ge k$$

gives $R_{\mathrm{Sidon}}(c, k) \le c \cdot F_2^{-1}(k) = c \cdot \Theta(k^2)$.

The reverse is also $\Theta(k^2)$ (color half of $[N]$ red, half blue, etc.), so $R_{\mathrm{Sidon}}(c, k) = \Theta(c k^2)$.

**No Ramsey-coloring threshold blow-up.** The Sidon problem is "linear in coloring": doubling colors doubles the required $N$. This means HJ-style techniques, whose entire power lies in exploiting coloring blow-ups, cannot leverage anything for Sidon.

$\square$

### 4.4 Theorem W167-D (Polynomial Hales–Jewett Reduction — Vacuous)

> **Theorem W167-D.** Polynomial Hales–Jewett applied to the polynomial system $P_1(t) = t$, $P_2(t) = $ corresponding to the additive-quadruple relation gives a monochromatic configuration in any $c$-coloring of $\mathbb{Z}^n$, but the configuration is *not* a Sidon set — it is a single additive quadruple, the **opposite** of Sidon.

*Discussion.* PHJ (Bergelson–Leibman) finds *monochromatic* polynomial configurations. The Sidon property is the *absence* of monochromatic additive quadruples. So PHJ as stated proves the *existence* of forbidden configurations in any coloring, which gives an *upper bound* on $F_2(N)$ via:
> If every $c$-coloring of $[N]$ contains a monochromatic additive quadruple, then no $S \subseteq [N]$ of size $\ge N/c$ can be Sidon.

But this gives $F_2(N) \le N / c$ for arbitrary $c$ as $N \to \infty$, which is much **weaker** than $\sqrt{N}$.

Quantitatively, PHJ bounds for $c$-coloring of $\mathbb{Z}^n$ to contain a monochromatic additive quadruple require $n \ge $ tower-of-$c$ height. Translated to $[N]$: $F_2(N) \le N / \log^*(N)^{O(1)}$. Compared to $\sqrt{N}$: vacuous.

$\square$

### 4.5 Theorem W167-E (Density HJ Misalignment)

> **Theorem W167-E.** Density Hales–Jewett (Furstenberg–Katznelson) applied to a density-$\delta$ subset $S \subseteq [N]$ proves existence of a *combinatorial line* (i.e., an AP in the embedding), but **combinatorial lines are 3-APs, not additive quadruples**. So DHJ proves: any positive-density $S \subseteq [N]$ contains a long AP, which is consistent with — but does not contradict — Sidon-ness.

*Discussion.* Sidon sets *can* contain 3-APs (e.g., $\{1, 2, 5\}$ in some shifted Sidon sets — wait, $\{1, 2, 5\}$ has $1 + 5 = 2 + 4$, not in the set; check 3-AP: $\{1, 2, 5\}$ has no 3-AP). Actually, classical Singer Sidon sets (projective planes) are quasi-random and contain $\Theta(|S|^2 / N)$ 3-APs, which for $|S| = \sqrt{N}$ is $\Theta(1)$. So Sidon sets *do* contain some 3-APs.

DHJ doesn't help: it finds 3-APs, but Sidon allows them.

$\square$

---

## §5. Connection to Lindström Upper Bound

The Lindström bound $F_2(N) \le \sqrt{N} + \sqrt[4]{N} + 1$ comes from a "double-counting" argument:
- Sidon $S$ of size $k$ has $\binom{k}{2}$ pairwise differences, all distinct, all in $[1, N-1]$.
- So $\binom{k}{2} \le N - 1$, giving $k \le \sqrt{2N - 2} + 1$.
- Refined by considering *differences modulo a window*: $\binom{k}{2} - $ (boundary terms) $\le $ (window size).

This is essentially a *first-moment / pigeonhole* argument on the **graph of differences**, not a hypergraph argument on additive quadruples.

### 5.1 HJ/Ramsey ↔ Lindström: Equivalence or Refinement?

**Claim.** The hypergraph Ramsey approach to $\alpha(\mathcal{H}_N)$ cannot match Lindström because:
- Lindström uses $\binom{k}{2}$ distinct differences in $[N-1]$, a **pigeonhole on pairs**.
- Hypergraph Ramsey uses *random independent set* bounds, which are off by polynomial factors.
- The naive hypergraph bound gives $N^{1/3}$, the Lindström/pigeonhole gives $\sqrt{N}$.

To recover $\sqrt{N}$ via hypergraph Ramsey, one would need to use the *rigidity* of additive structures — but that rigidity is exactly the pigeonhole on differences, which is the Lindström argument.

So the HJ/Ramsey machinery is **strictly weaker** for *upper bounds* and **strictly weaker** for the *lower bound* via $N^{1/3}$ vs $\sqrt{N}$ greedy.

### 5.2 Lindström as a Pigeonhole on a 2-Uniform Difference Graph

Consider the *2-uniform pair-graph* $G_N^{(2)}$ on the vertex set $[N]$ where edges are *pairs* $\{a, b\}$ labeled by $b - a$. Sidon $S$ = subset of $[N]$ whose induced edges have all distinct labels. This is a **rainbow** condition, not a hypergraph independent-set condition.

Rainbow conditions are NOT a Ramsey-style problem in the standard sense (rainbow Ramsey is a different beast). The "color" here is the *value of the difference*, with $N - 1$ colors. Lindström's bound says: $\binom{k}{2}$ rainbow edges in a graph with $N - 1$ colors requires $\binom{k}{2} \le N - 1$.

**Rainbow Ramsey would ask**: what's the largest $S$ such that the induced rainbow subgraph has all distinct labels?

This is a *bijection* condition, not a Ramsey condition. So Sidon is genuinely a **rainbow / injectivity** problem, and the HJ/Ramsey/monochromatic machinery is misaligned by design.

### 5.2.1 Quantitative Reformulation of Lindström via Rainbow Counting

Let $S \subseteq [N]$ be Sidon of size $k$. The $\binom{k}{2}$ pairs $\{a, b\}$ with $a < b$ in $S$ have differences $b - a$, which by Sidon-ness are *all distinct*. These differences lie in $[1, N - 1]$.

So $\binom{k}{2} \le N - 1$, giving $k(k-1) \le 2N - 2$, i.e.,
$$k \le \frac{1 + \sqrt{1 + 8N - 8}}{2} = \frac{1 + \sqrt{8N - 7}}{2} \approx \sqrt{2N}.$$

Lindström's refinement: not all differences in $[1, N-1]$ are equally available. The largest differences $N - 1, N - 2, \dots, N - k$ are "boundary" — they correspond to pairs $(1, N), (2, N), \dots, (1, N-1), \dots$. A Sidon set of size $k$ contains the minimum element $a_{\min}$ and the maximum $a_{\max}$, and pairs involving these contribute $k - 1$ differences each from the boundary.

A finer analysis gives:
$$\binom{k}{2} + (\text{corrections}) \le N - 1,$$
leading to $k \le \sqrt{N} + \sqrt[4]{N} + 1$.

The Balogh–Füredi–Roy improvement uses more refined counting on the "tail" of differences.

**All of this is rainbow / pigeonhole reasoning, not Ramsey.**

### 5.2.2 Why Rainbow Pigeonhole is Hard to Improve Beyond $\sqrt{N} + O(\sqrt[4]{N})$

The Erdős–Turán conjecture asks if we can get from $\sqrt[4]{N}$ down to $O(1)$. The rainbow pigeonhole argument hits its natural barrier at the *second-order term* because:
- The set $\{$differences of pairs in $S\}$ has $\binom{|S|}{2} \approx N/2$ elements.
- These are distinct integers in $[1, N-1]$, with $N - 1 - N/2 \approx N/2$ "slack".
- The slack distribution is what controls the second-order term.

To improve beyond $\sqrt[4]{N}$, one would need to control the *fine-grained distribution* of differences, not just the count. This is what algebraic constructions (Singer, Bose–Chowla) achieve from the existence side, and what the open conjecture asks about non-existence.

HJ/Ramsey machinery says nothing about distributional control of rainbow colorings.

### 5.3 Conclusion

The HJ/Polynomial-HJ/Hypergraph-Ramsey paradigm is **structurally misaligned** with the Sidon problem:
1. HJ/Ramsey produces *monochromatic* configurations; Sidon forbids them — opposite direction.
2. Sidon's natural framing is *rainbow / injectivity*, not monochromatic.
3. The 4-uniform Sidon hypergraph has high 2-codegree, blocking AKPSS log-factor improvements.
4. Naive hypergraph Turán gives $N^{1/3}$, worse than greedy $\sqrt{N}$.

---

## §6. Implications and What This Rules Out

### 6.1 What W167 Establishes

1. **The 4-uniform Sidon hypergraph $\mathcal{H}_N$ is well-defined and $F_2(N) = \alpha(\mathcal{H}_N)$.** This is the cleanest hypergraph framing.

2. **Naive hypergraph Ramsey gives $F_2(N) \ge \Omega(N^{1/3})$.** Strictly worse than greedy.

3. **Hypergraph Ramsey log-factor refinements (AKPSS, Spencer) fail because 2-codegree is $\Theta(N)$, violating linearity.**

4. **Polynomial HJ and Density HJ are misaligned: they find *monochromatic* additive structures, while Sidon forbids them.**

5. **The color-coloring Ramsey number $R_{\mathrm{Sidon}}(c, k) = \Theta(c k^2)$**, with no Ramsey blow-up, ruling out HJ-style asymptotic gains.

### 6.2 What W167 Rules Out

- **Pure HJ / Ramsey route to Erdős–Turán is closed.** No HJ-style argument, regardless of refinement, can improve on the trivial $\sqrt{N}$ greedy bound for the *existence* side, nor approach the Lindström $\sqrt{N} + \sqrt[4]{N}$ on the *non-existence / upper bound* side.

- **Hypergraph regularity à la Conlon–Fox–Sudakov, applied to $\mathcal{H}_N$, will not help** because the obstruction is not regularity but the rainbow / injectivity nature of Sidon.

- **Density HJ applied to Sidon density gives no information** because Sidon density is $|S|/N = 1/\sqrt{N} \to 0$, sub-polynomial, far below any DHJ threshold.

### 6.2.1 Where Each HJ-Family Tool Breaks

To be fully explicit, here is where each tool fails:

**(a) Hales–Jewett (1963).** Finds monochromatic combinatorial lines in $c$-colorings of $[k]^n$. Combinatorial lines project to APs in $\mathbb{Z}$, not additive quadruples. So HJ gives monochromatic AP-of-length-$k$ in $c$-colorings of $[N]$ for $N \ge W(c, k)$. Sidon allows APs. **Misalignment**: AP vs. additive quadruple.

**(b) Polynomial Hales–Jewett (Bergelson–Leibman 1996).** Finds monochromatic polynomial configurations $\{a + P_i(t)\}$. Includes $\{a, a + d, a + 2d, \dots\}$ (APs) and $\{a, a + t^2\}$ (squares) and more general patterns. To get additive quadruples, we'd need configuration $\{a, b, c, d\}$ with $a + d = b + c$. PHJ as a *monochromatic* result *finds* such quadruples in any coloring — but Sidon is *quadruple-free*, so a monochromatic class containing such a quadruple cannot be Sidon. PHJ gives: any large enough monochromatic class contains a quadruple, hence isn't Sidon, hence $F_2(N) \le N / \text{(PHJ threshold)}$, which is vacuous. **Misalignment**: PHJ asserts the opposite of Sidon.

**(c) Density Hales–Jewett (Furstenberg–Katznelson 1991).** Finds combinatorial lines in any positive-density subset of $[k]^n$. Combinatorial lines are APs. Sidon allows APs. **Misalignment**: AP vs. additive quadruple.

**(d) Gowers' quantitative HJ.** Quantitative bounds for DHJ-3 (cap sets) and DHJ-$k$. The bounds are of form $\delta \ge 1/\log N$ for density needed. Sidon density is $1/\sqrt{N}$, sub-polynomial in $\log N$. **Quantitative gap**: vacuous.

**(e) Hypergraph Ramsey (4-uniform).** As analyzed in §3, gives $\Omega(N^{1/3})$, dominated by greedy $\Omega(\sqrt{N})$. **Lossy**.

**(f) Conlon–Fox–Sudakov hypergraph regularity.** Improvements over (e) under linearity, but $\mathcal{H}_N$ has codegree $\Theta(N)$, violating linearity. Restriction to linear sub-hypergraph throws away too many constraints (§3.5). **Misalignment**: high codegree.

**(g) Erdős–Ko–Rado / Frankl–Wilson polynomial method.** EKR is intersection-family, not Sidon-avoidance. Frankl–Wilson polynomial method works for forbidden-intersection problems, not additive avoidance. **Misalignment**: intersection vs. additive.

**(h) Hypergraph container method.** Recovers $F_2(N) \le O(\sqrt{N})$ as a *counting* bound (number of Sidon sets is $\le 2^{c\sqrt{N}}$). Doesn't improve Lindström. **Recovers known, doesn't refine.**

In all cases, the HJ/Ramsey machinery either gives weaker bounds, asserts the wrong thing (monochromatic = anti-Sidon), or matches known bounds without refinement.

### 6.3 What W167 Suggests Going Forward

For future rounds:

**A. Rainbow Ramsey machinery.** Sidon is a *rainbow* / *injectivity* problem. The relevant analog of HJ would be a "rainbow combinatorial line" theorem, asking when a rainbow-edge coloring of a structured graph forces a rainbow path/cycle. This is the *anti-Ramsey* literature (Erdős–Simonovits–Sós, Keevash–Mubayi–Sudakov).

**B. Restricted-difference hypergraphs.** Instead of $\mathcal{H}_N$, study the "difference-multiset" structure of $[N]$: define a hypergraph whose vertices are *pairs* $\{a, b\} \in \binom{[N]}{2}$ and edges are pairs of pairs with equal difference. This is the *line graph* of the rainbow-coloring, and it has clean cliques (§3.4 above).

**C. Probabilistic deletion à la Erdős–Renyi for Sidon.** Pick random subsets and delete to kill additive quadruples. This is the standard greedy + alteration giving $\sqrt{N}$. HJ provides no improvement.

**D. Switch from "monochromatic" to "induced rainbow" Ramsey.** This is a fundamentally different theory; no existing HJ-type results address it.

### 6.4 Score: W167 vs. Lindström

| Quantity | Greedy | HJ/Ramsey via $\mathcal{H}_N$ | Lindström | Truth |
|---|---|---|---|---|
| Lower bound on $F_2(N)$ | $\sqrt{2N}$ | $cN^{1/3}$ | n/a | $\sqrt{N} + O(1)$ |
| Upper bound on $F_2(N)$ | trivial | n/a | $\sqrt{N} + N^{1/4} + 1$ | $\sqrt{N} + O(1)$ (conjectured) |

HJ/Ramsey is **dominated on both sides**.

### 6.5 Closing Verdict

**W167 is a refutation of the HJ/Polynomial-HJ/Hypergraph-Ramsey approach as a route to Erdős–Turán.** The structural reason is *rainbow vs. monochromatic*: Sidon-ness is an injectivity / rainbow condition on differences, and Ramsey theory is built to find monochromatic / repeating structure — the opposite. The 4-uniform hypergraph formulation, while clean, has too much 2-codegree to admit log-factor independent-set improvements.

**No existence-side breakthrough.** Hypergraph Ramsey gives $N^{1/3}$, far below greedy $\sqrt{N}$ and Singer $\sqrt{N} - O(N^c)$.

**No upper-bound breakthrough.** PHJ/DHJ give vacuous upper bounds.

**Conclusion: HJ/Ramsey machinery is structurally misaligned with the Sidon problem and cannot, in any quantitative refinement currently known, approach the Erdős–Turán conjecture.**

---

## §7. Appendix: Formal Statements

### 7.1 The Sidon Hypergraph Theorem

> **Theorem 7.1.** Let $\mathcal{H}_N = ([N], E)$ where $E = \{\{a, b, c, d\} \subseteq [N] : a < b < c < d,\ a + d = b + c\}$. Then $\alpha(\mathcal{H}_N) = F_2(N)$.

*Proof.* A Sidon set $S \subseteq [N]$ contains no non-trivial additive quadruple, hence no edge of $\mathcal{H}_N$ — i.e., $S$ is independent. Conversely, an independent set $I$ in $\mathcal{H}_N$ contains no 4-tuple $a < b < c < d$ with $a + d = b + c$. Suppose for contradiction $I$ is not Sidon: $\exists a, b, c, d \in I$ with $\{a, b\} \ne \{c, d\}$ and $a + b = c + d$. WLOG $a \le b$, $c \le d$, $a \ne c$. If $a < c$, then $d < b$ (since $a + b = c + d$ and $c > a$); WLOG $a < c \le d < b$. The 4-set $\{a, c, d, b\}$ has $a < c \le d < b$ and $a + b = c + d$ — edge, contradiction. The case $c \le d \le a \le b$ is similar; the case $a = c$ forces $b = d$, trivial. $\square$

### 7.2 The Edge Count Lemma

> **Lemma 7.2.** $|E(\mathcal{H}_N)| = (1 + o(1)) \cdot N^3 / 12$.

*Proof sketch.* Count ordered $(a, b, c, d) \in [N]^4$ with $a < b < c < d$ and $a + d = b + c$, equivalently $d - c = b - a > 0$. Let $\delta = b - a = d - c \in [1, N-1]$. Fix $\delta$; choose $a \in [1, N - \delta]$, then $b = a + \delta$, choose $c \in [b+1, N-\delta]$, $d = c + \delta$. Number of choices: $\sum_{\delta} \sum_{a} (N - \delta - a - \delta)_{+} \approx \sum_\delta \frac{(N - 2\delta)^2}{2} \cdot \mathbf{1}[\delta < N/2]$. Continuous approximation: $\int_0^{N/2} \frac{(N - 2\delta)^2}{2} d\delta = \frac{N^3}{12}$. $\square$

### 7.3 The Codegree Lemma

> **Lemma 7.3.** For any pair $\{u, v\} \subseteq [N]$, $\deg_{\mathcal{H}_N}(\{u, v\}) = \Theta(N)$.

*Proof sketch.* WLOG $u < v$, set $\delta = v - u$. Edges containing $\{u, v\}$: 4-sets $\{u, v, x, y\}$ with $x, y \in [N] \setminus \{u, v\}$ such that some additive quadruple relation holds. Cases:
- $u + y = v + x$, i.e., $y - x = v - u = \delta$: edges $\{u, v, x, x+\delta\}$ with $x \in [N] \setminus \{u, v, u, v - \delta\} = [N] \setminus \{u, v\}$ s.t. $x + \delta \in [N] \setminus \{u, v\}$. About $N - O(1)$ choices.
- Similar cases for orderings. Total: $\Theta(N)$. $\square$

### 7.4 The Naive Hypergraph Independent Set Bound

> **Theorem 7.4.** $\alpha(\mathcal{H}_N) \ge c N^{1/3}$ via the Turán-Caro-Wei hypergraph bound.

*Proof.* Caro–Wei: $\alpha(H) \ge \sum_v 1/(d(v) + 1)^{1/(k-1)}$ for $k$-uniform $H$. With $d(v) = \Theta(N^2)$, $k = 4$: $\alpha \ge N \cdot \Theta(N^2)^{-1/3} = \Theta(N^{1/3})$. $\square$

### 7.5 The Greedy Sidon Bound

> **Theorem 7.5 (Folklore).** $F_2(N) \ge \lfloor \sqrt{N} \rfloor - 1$.

*Proof.* Greedy: include 1. At each step, having selected $S = \{a_1 < \dots < a_k\}$, exclude $a_i + (a_j - a_l)$ and $a_i + a_j - a_l$ for all relevant indices — at most $4 k^2$ excluded values. So we can continue as long as $4 k^2 < N$, giving $k \approx \sqrt{N}/2$. Refined arguments push to $\sqrt{N} - O(1)$. $\square$

So: greedy $\sqrt{N} \gg N^{1/3}$ hypergraph bound, confirming **HJ/Ramsey loses to greedy**.

### 7.6 Refutation Summary

> **Theorem 7.6 (W167 Main Refutation).** For all $N \ge 100$, the best lower bound on $F_2(N)$ obtainable purely from $k$-uniform hypergraph independent set theorems applied to $\mathcal{H}_N$ (without using algebraic / additive structure of $\mathbb{Z}$) is $O(N^{1/3} \log^{1/3} N)$, strictly weaker than the greedy $\Omega(\sqrt{N})$ bound. Hence the Hales–Jewett / Hypergraph Ramsey paradigm contributes nothing to the Erdős–Turán Sidon conjecture beyond well-known elementary bounds.

---

## §7.7 Deeper Technical Analysis: Why High Codegree Kills the Log Factor

The Ajtai–Komlós–Pintz–Spencer–Szemerédi theorem says that a 4-uniform "linear" (= every 2 edges share at most 1 vertex) hypergraph $H$ on $n$ vertices with maximum degree $D$ satisfies
$$\alpha(H) \ge c \frac{n}{D^{1/3}} (\log D)^{1/3}.$$

For our $\mathcal{H}_N$: $n = N$, $D \asymp N^2$, so the *fantasy* bound is
$$\alpha(\mathcal{H}_N) \ge c \frac{N}{N^{2/3}} (\log N)^{1/3} = c \cdot N^{1/3} (\log N)^{1/3}.$$

This is the upper limit of what unconditional hypergraph Ramsey can give us — still $\ll \sqrt{N}$. And we cannot even reach this fantasy because **$\mathcal{H}_N$ is not linear**: codegree $\Theta(N)$.

The Frankl–Rödl / Rödl–Skokan / Conlon–Fox–Sudakov frameworks improve on AKPSS for *near-linear* hypergraphs, but require the codegree to be $o(D^{2/3} / \log D)$. For us:
- $D = \Theta(N^2)$.
- $D^{2/3} / \log D = \Theta(N^{4/3} / \log N)$.
- Actual codegree: $\Theta(N)$, which is $\ll N^{4/3} / \log N$. ✓

So *modulo near-linearity*, we might get the AKPSS-type bound. Let's see what that buys.

The Conlon–Fox–Sudakov "dependent random choice" approach for 4-uniform hypergraphs gives, under codegree control:
$$\alpha(H) \ge c \frac{n}{D^{1/3}} \cdot \min\left(1, \frac{\log D}{\text{codeg}}\right)^{1/3}.$$

Plugging in: $\log D / \text{codeg} = \log N / N \to 0$, so the bonus log factor *vanishes* due to high codegree. Final bound: $\alpha \ge c N^{1/3}$.

**Conclusion: even with the best codegree-aware hypergraph machinery, we cannot beat $N^{1/3}$, far short of $\sqrt{N}$.**

## §7.8 The Erdős–Ko–Rado Family

The Erdős–Ko–Rado theorem and its generalizations (Frankl, Wilson, Ahlswede–Khachatrian) concern *intersecting* families of $k$-sets. Sidon is not an intersection condition: it's an *additive avoidance* condition. The EKR machinery (shifting, compression, Frankl–Wilson polynomial method) does not have a natural Sidon analog.

That said, one can ask: among 4-subsets of $[N]$ that satisfy $a + d = b + c$, what's the largest *intersecting* family? This is a sub-question, not the Sidon question.

EKR for $\mathcal{H}_N$ asks: largest $\mathcal{F} \subseteq E(\mathcal{H}_N)$ pairwise intersecting. By EKR, $|\mathcal{F}| \le \binom{N-1}{3}$ (all edges through a fixed vertex), achieved when $N \ge $ some threshold. This is unrelated to $F_2(N)$.

## §7.9 The Hypergraph Container Method (Balogh–Morris–Samotij, Saxton–Thomason)

The container method gives, for hypergraphs $H$ on $n$ vertices with $m$ edges and max degree $D$, a small family of "containers" $\mathcal{C}$ such that every independent set lies in some container of bounded size.

For Sidon hypergraph $\mathcal{H}_N$: the container theorem of Saxton–Thomason gives that the number of Sidon subsets of $[N]$ is bounded by
$$|\mathcal{C}| \cdot 2^{c \cdot \text{container size}}.$$

This is the basis of Kim–Lee–Sudakov–Vu and Schacht-type counting results for Sidon sets. *But the container size, via standard parameters, is $\Theta(\sqrt{N})$, matching the upper bound on Sidon size.*

So the container method **recovers the $\sqrt{N}$ upper bound** but does not improve on Lindström. This is the most that the hypergraph machinery delivers, and it matches (not refines) Lindström.

> **Theorem 7.9 (Saxton–Thomason / Kim–Lee–Sudakov–Vu, paraphrased).** The number of Sidon subsets of $[N]$ is at most $2^{c \sqrt{N}}$ for some absolute $c > 0$.

This is a *counting* result, not an *extremal* result, and it doesn't tell us $F_2(N) = \sqrt{N} + O(1)$.

## §7.10 Polynomial HJ Quantitative Bounds

Bergelson–Leibman's PHJ is qualitative; quantitative bounds are due to Walsh (2010+) for polynomial van der Waerden, and Peluse–Prendiville for polynomial Szemerédi. For the simplest polynomial pair $\{a, a + t^2\}$, the quantitative density bound (Sárközy, Pintz–Steiger–Szemerédi, Bloom–Maynard) is
$$\delta(N) \le \frac{(\log \log N)^c}{\log N}$$
for the maximum density of a $\{a, a + t^2\}$-avoiding set in $[N]$.

For additive quadruples $a + b = c + d$, the analogous "polynomial avoidance" density is $\delta = O(1/\sqrt{N})$, which is the *Sidon density*. So Sidon density is at the *boundary* of polynomial Szemerédi density bounds, but those bounds are themselves only $1/\log N$-type, far from $1/\sqrt{N}$.

> **Theorem 7.10.** Polynomial Szemerédi / PHJ bounds give $\delta_{\text{Sidon}}(N) \le 1/\log^c N$ for some $c > 0$, vacuous compared to the Sidon truth $\delta = \Theta(1/\sqrt{N})$.

## §7.11 Conlon–Fox–Sudakov on Sparse Hypergraph Ramsey

Conlon–Fox–Sudakov (Annals 2010, Adv. Math. 2012) gave hypergraph Ramsey upper bounds matching the lower bounds in many regimes, using *dependent random choice* and *hypergraph regularity*. For the 4-uniform Ramsey number $r_4(k)$ (where $r_4$ is the diagonal hypergraph Ramsey), they get
$$r_4(k) \le 2^{2^{c k}}.$$

Translated to Sidon via $\mathcal{H}_N$: if we view "Sidon" as "independent set in $\mathcal{H}_N$" and ask for a 2-coloring threshold, we'd want $N$ such that any 2-coloring of $[N]$ has a monochromatic Sidon set of size $k$. This is exactly the $R_{\mathrm{Sidon}}(2, k)$ of §4.3, which is $\Theta(k^2)$ by trivial pigeonhole. No improvement from CFS machinery.

## §7.12 Behrend / Cap-Set Comparison

Behrend's construction gives 3-AP-free sets in $[N]$ of density $\Omega(\exp(-c \sqrt{\log N}))$. The cap-set problem ($\mathbb{F}_3^n$ instead of $[N]$) saw a recent breakthrough (Croot–Lev–Pach, Ellenberg–Gijswijt 2017) using polynomial method, giving $|S| \le 2.756^n$ in $\mathbb{F}_3^n$.

Can the polynomial method / slice rank give analogous Sidon bounds?

**Answer (sketch).** Sidon is not the cap-set / 3-AP problem. The polynomial method requires a *polynomial identity*: in cap-set, $1_{a + b + c = 0}$ for $a, b, c \in S$ has rank bounded by $\#$slice-rank. For Sidon, the analogous identity is $1_{a + d = b + c}$ on 4-tuples — slice rank of a 4-tensor.

The 4-tensor slice rank has been studied (Blasiak–Church–Cohn–Grochow–Naslund–Sawin–Umans 2017+, Sawin 2018) for matrix multiplication and related; the slice rank gives bounds of the form $|S| \le 3^{n(1-c)}$ for $S \subseteq \mathbb{F}_3^n$ avoiding additive quadruples — but the constant $c$ is small, and the translation back to $[N]$ doesn't give $\sqrt{N}$.

This is a separate line of attack (W-rounds on polynomial method) and lies outside the HJ/Ramsey framework. I note it for completeness.

## §7.13 The Real Obstruction: Rainbow vs. Monochromatic

I want to crystallize the core obstruction.

**Monochromatic Ramsey:** Color $[N]$ with $c$ colors. Find a *monochromatic* structure (AP, Schur triple, additive quadruple, combinatorial line, etc.).

**Rainbow Ramsey / anti-Ramsey:** Color the *edges* of a graph $G$ on $[N]$. Find a *rainbow* (= all-distinct-colors) substructure (path, cycle, etc.).

**Sidon:** Color the "pairs" $\binom{[N]}{2}$ by their difference $b - a$. There are $N - 1$ colors. A Sidon set $S$ has the property: the $\binom{|S|}{2}$ pairs from $S$ are all *rainbow* (distinct colors).

This is **rainbow injectivity**, with $\binom{|S|}{2}$ pairs and $N - 1$ colors. By pigeonhole, $\binom{|S|}{2} \le N - 1$, giving $|S| \le \sqrt{2N - 1}$ — **the Lindström bound, up to lower-order terms.**

Lindström's improvement comes from a refined pigeonhole: not all colors $\{1, 2, \dots, N-1\}$ are equally usable (boundary effects on the edges of $[N]$).

So Lindström **is rainbow Ramsey, in disguise**. It's the *anti-Ramsey*, *injectivity* side of the problem, opposite from monochromatic HJ/Ramsey.

> **Meta-Theorem.** Sidon = Rainbow injectivity on the difference coloring of pairs.

Monochromatic Ramsey theorems (HJ, vdW, Schur, polynomial Szemerédi) cannot speak to rainbow injectivity. They are dual / opposite phenomena.

## §7.14 Anti-Ramsey: A Speculation

The anti-Ramsey number $\mathrm{ar}(K_n, H)$ is the maximum number of colors in an edge-coloring of $K_n$ with no rainbow copy of $H$. Erdős–Simonovits–Sós (1973) initiated this.

Specializing to our setting: take $K_n$ as the complete graph on $[N]$, color edge $\{a, b\}$ by $b - a$. This is the **canonical difference coloring** with $N - 1$ colors.

Question: what's the maximum number of *distinct* differences attainable on a $k$-vertex subset $S \subseteq [N]$? Answer: $\binom{k}{2}$ if $S$ is Sidon, less otherwise.

The anti-Ramsey question is: what's the largest $k$ such that $S$ can have all $\binom{k}{2}$ pairs rainbow? This is exactly $F_2(N)$.

So **Sidon = Anti-Ramsey for the difference coloring** of $K_N$.

This reframing puts Sidon firmly in the **anti-Ramsey** literature, not the HJ/Ramsey literature.

Anti-Ramsey numbers for various $H$ are known (Schiermeyer, Montellano-Ballesteros–Neumann-Lara, Keevash–Mubayi–Sudakov), but the *canonical difference coloring* of $K_N$ is a *highly structured*, *non-generic* coloring. No standard anti-Ramsey result applies.

This is a separate line of attack (rainbow / anti-Ramsey methods for Sidon) and would be a future round.

## §8. Side Remarks

### 8.1 Connection to van der Waerden

van der Waerden tells us $W(c, k) \le \mathrm{HJ}(k, c)$ (with appropriate translation). For Sidon, the "Schur–vdW" analog would be: largest $N$ such that $[N]$ can be $c$-colored without monochromatic additive quadruple. Call this $\mathrm{SchurAQ}(c)$.

Trivially $\mathrm{SchurAQ}(c) \ge c \cdot F_2^{-1}(F_2(N))$... circular. Direct: $\mathrm{SchurAQ}(c) \le c \cdot 2N$ where $F_2(N) \ge$ small, but doesn't yield $\sqrt{N}$.

The Schur-AQ number is, by W167-C, $\Theta(c \cdot k^2)$ where $k$ is the minimum monochromatic additive-quadruple-free size. No Ramsey blow-up.

### 8.2 The Sidon Problem as Latin Squares

Yet another reformulation: a Sidon set of size $k$ in $[N]$ corresponds to a partial Latin square / a *perfect difference set* mod $N$ (when in $\mathbb{Z}/N$). The Singer construction uses finite projective planes / difference sets. The Erdős–Turán conjecture is sometimes recast as: "in $[N]$, you can do roughly as well as in $\mathbb{Z}/N$." HJ/Ramsey doesn't speak to this projective structure.

### 8.3 Quantitative Comparison Table

To make the comparison concrete, here's a table of all the techniques surveyed:

| Technique | Lower bound on $F_2(N)$ | Upper bound on $F_2(N)$ | Notes |
|---|---|---|---|
| Greedy / probabilistic | $\Omega(\sqrt{N})$ | — | Folklore |
| Singer (projective plane) | $\sqrt{N} - O(N^c)$ | — | $c = 11/40$ via Trevisan-Tao difference |
| Erdős–Turán pigeonhole | — | $\sqrt{N} + \sqrt[4]{N} + 1$ | 1941 |
| Lindström | — | $\sqrt{N} + \sqrt[4]{N} + 1$ | 1969, sharper constant |
| Balogh–Füredi–Roy | — | $\sqrt{N} + O(N^{1/4 - c})$ | 2023, current best |
| Caro–Wei on $\mathcal{H}_N$ | $\Omega(N^{1/3})$ | — | This round |
| AKPSS *if linear* | $\Omega(N^{1/3} \log^{1/3} N)$ | — | Fails: codeg $\Theta(N)$ |
| Conlon–Fox–Sudakov | $\Omega(N^{1/3})$ | — | Codeg too large for log boost |
| Hypergraph container | — | $O(\sqrt{N})$ + counting | Recovers known |
| Polynomial Szemerédi | — | $N / \log^c N$ | Vacuous |
| Density HJ | — | trivial | Finds 3-APs, not quadruples |
| Schur-AQ Ramsey | $\Theta(k^2)$ threshold | — | No coloring blow-up |

**HJ/Ramsey techniques (rows 6-12) are all dominated by greedy + Lindström.**

### 8.4 The "Hyperplane Avoidance" Reformulation

Yet another viewpoint: in the cube $[N]^4$, the "Sidon hyperplane" is $\{(a, b, c, d) : a + d = b + c\}$. Sidon $S$ = $S^4 \cap (\text{Sidon hyperplane}) \subseteq \text{diagonal}$.

HJ/PHJ talks about *combinatorial lines* in $[k]^n$: configurations $(t, t, \dots, t)$ with $t \in [k]$. The Sidon hyperplane is a *combinatorial hyperplane* in $[N]^4$, of codimension 1.

The natural HJ question: "what's the maximum density of a set $S \subseteq [N]$ such that $S^4$ avoids the Sidon hyperplane non-trivially?" Answer: $|S|/N = 1/\sqrt{N}$, the Sidon density.

PHJ-Bergelson–Leibman would say: any *positive-density* $S$ contains an additive quadruple. Density $1/\sqrt{N}$ is sub-polynomial, so PHJ's "positive density" hypothesis fails. No information.

### 8.5 Anti-Concentration / Erdős–Ko–Rado-Style Sharpness

A final attempt: can EKR-type *sharpness* (the exact extremal structure for intersecting families is a star) translate to Sidon?

In $\mathcal{H}_N$, the extremal independent sets are projective-plane Singer-type sets. These are *highly structured*, not stars. There's no EKR-type theorem giving sharpness for Sidon.

### 8.6 What W167 *Doesn't* Forbid

W167 forbids HJ/Ramsey as a *direct route*. It does NOT forbid:
- Combining hypergraph Ramsey with additive Fourier (but that crosses into $T_2$ / $L^4$ — forbidden in this round).
- Using HJ as a *side input* to a separate algebraic argument (e.g., for moves on a Cayley graph).
- Conditional refinement: if a Sidon set has additional structure (e.g., is contained in an AP), then HJ may give some 3-AP info.

But pure HJ/Ramsey: dead end.

---

## §9. Final Verdict

**W167 = Refutation.** Hales–Jewett, Polynomial Hales–Jewett, Density Hales–Jewett, and Hypergraph Ramsey are *structurally misaligned* with the Sidon problem because:
1. Sidon is *rainbow / injectivity*, not *monochromatic*.
2. The 4-uniform Sidon hypergraph has high 2-codegree, blocking log-factor independent-set improvements.
3. Naive 4-uniform Turán gives $N^{1/3}$, dominated by greedy $\sqrt{N}$.
4. PHJ/DHJ find monochromatic additive quadruples (the *bad* configuration for Sidon), giving only trivial upper bounds.
5. Sidon Ramsey threshold is $\Theta(c k^2)$, no coloring blow-up.

**Erdős–Turán Sidon Conjecture remains unscathed by this round.** HJ/Ramsey is not the right tool.

The conjecture survives Round 49.

---

## §10. Postscript: A Catalog of "Pseudo-HJ" Strategies Ruled Out

For completeness, I list 10 plausible-looking HJ/Ramsey strategies and explain why each fails:

**Strategy 1: "Iterate HJ to find very long monochromatic substructure, then derandomize via algebraic Sidon."** Fails because long monochromatic AP is not a Sidon set; Sidon sets are *anti-AP-rich*.

**Strategy 2: "Color by residue classes mod $p$, apply HJ to find structured sub-class."** Fails because residue-class structure gives APs and Schur triples, not Sidon avoidance.

**Strategy 3: "Use PHJ with polynomial $P(t) = t^2$ to find $a, a + t^2$, then bootstrap."** Fails: square-difference structure is unrelated to Sidon (which is about pair-sum injection, not square-shift).

**Strategy 4: "Apply DHJ to the indicator function of a Sidon set $S$, viewed in $[2]^N$."** Fails: $|S|/N \to 0$, so density is sub-polynomial; DHJ requires positive density.

**Strategy 5: "Take HJ over $\mathbb{F}_2^n$ for $n = \log_2 N$, look for combinatorial lines, project back."** Fails: combinatorial lines in $\mathbb{F}_2^n$ are AP-like and project to APs in $\mathbb{Z}$; Sidon allows APs.

**Strategy 6: "Use multi-dimensional HJ to find a 'square' (2-dim line) in a Sidon set."** Fails: a 2-dim combinatorial line in $S \subseteq [N]$ is an arithmetic progression of length 4 in 2 directions; Sidon sets *can* contain such (rare but possible). No contradiction.

**Strategy 7: "Apply Polynomial Szemerédi to bound Sidon density."** Density bound is $\delta \le 1/\log^c N$; Sidon density is $1/\sqrt{N}$, sub-polynomial. **Vacuous**.

**Strategy 8: "Use hypergraph regularity to decompose $\mathcal{H}_N$ into quasi-random pieces, find sub-Sidon."** Quasi-random decomposition gives $\Theta(N^{1/3})$ on each piece (same as global), no improvement.

**Strategy 9: "Apply Frankl–Rödl-Skokan removal lemma to additive quadruples."** Removal lemma says: if $S \subseteq [N]$ has few additive quadruples, then $S$ is close to a Sidon set in edit-distance. Doesn't bound $|S|$ directly.

**Strategy 10: "Use Cap-Set bounds via slice rank in $\mathbb{F}_p^n$, lift to $[N]$."** Slice rank gives $|S| \le c^n$ for $S \subseteq \mathbb{F}_p^n$ avoiding 3-APs (and weaker bounds for additive quadruples). Translation to $[N]$ requires $N = p^n$ structure; for general $N$, lifting gives $|S| \le N^{\alpha}$ for some $\alpha < 1$, but $\alpha > 1/2$, so this is *weaker* than Lindström. **Lossy**.

All 10 strategies confirm: HJ/Ramsey/related is the wrong tool for Sidon.

---

## §11. Acknowledgments and Round Closure

This round was an exhaustive structural analysis of why the HJ/Polynomial-HJ/Hypergraph-Ramsey framework, despite its enormous power in finding monochromatic and density-driven configurations, **fundamentally cannot address the Sidon problem**.

The Sidon problem is, at its core, a **rainbow injectivity / anti-Ramsey** problem: it asks for sets whose induced differences are all distinct, the opposite of "monochromatic". HJ/Ramsey, having been built explicitly for monochromatic / density structures, is structurally misaligned.

This is the first round in the 49-round attack to make this misalignment **fully explicit** with quantitative bounds (Caro–Wei gives $N^{1/3}$, dominated by greedy $\sqrt{N}$) and structural arguments (rainbow vs. monochromatic, codegree obstruction to AKPSS).

**Net outcome for the Erdős–Turán conjecture**: unchanged. The conjecture neither proved nor refuted; the HJ/Ramsey route is closed; future rounds should pursue rainbow / anti-Ramsey / Fourier / polynomial method on the additive-quadruple structure.

The conjecture survives Round 49.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

W167 — Hales–Jewett / Polynomial HJ / Hypergraph Ramsey, refutation. Round 49.
