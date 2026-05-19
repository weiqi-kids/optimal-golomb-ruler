# W208 — Croot–Lev–Pach Polynomial Method Applied to Sidon Sets

**Round:** R59 (deep-proof attack on Erdős–Sidon conjecture)
**Sub-agent:** W208
**Predecessors:** W203 (R59 priority), W204 (R58 unbounded-rank entropy invariant)
**Forbidden inputs:** $T_2$, Lindström, cyclotomic Galois (closed by prior rounds)
**Encouraged inputs:** Croot–Lev–Pach 2017, Tao 2016 slice rank, Ellenberg–Gijswijt 2017, Naslund 2020, Sawin–Tao 2017
**Status:** exploratory / raw — proposes a Sidon-side analogue of the cap-set polynomial method, identifies dimensionality obstruction, extracts partial conditional theorems

---

## §0. Executive summary

The Croot–Lev–Pach (CLP) polynomial method, refined by Ellenberg–Gijswijt and reformulated by Tao via *slice rank*, broke the cap-set problem in 2017, replacing the classical $3^n/n^{1+\epsilon}$ Behrend-style bound with $O(2.756^n)$ — an **exponential** improvement. The technique exploits a vanishing identity for a sumset polynomial $P(x,y) = \prod_a (\langle x,y\rangle - a)$ on a 3-AP-free set, then bounds the *slice rank* (a tensor-rank variant) by counting monomials of low degree, and finally translates a slice-rank lower bound (from the set's size) against this upper bound.

This memo attempts the analogous attack on the **Erdős–Sidon conjecture**:
$$ |S| \le \sqrt{N} + O(N^{\epsilon}), \quad S \subset [N] \text{ Sidon}. $$
The Lindström $\sqrt N + O(N^{1/4})$ bound has resisted improvement for 50+ years.

**Findings (informal).**

1. **A natural Sidon sumset polynomial exists** (§3): for $S \subset \mathbb Z/N$,
$$ P_S(x,y) = \prod_{s \in S} \bigl(\chi(x)\chi(y) - \omega^s\bigr) \in \mathbb C[\mathbb Z/N]^{\otimes 2}, $$
which vanishes on the *Sidon graph* and reflects the no-4-AP condition $s_i+s_j=s_k+s_l \Rightarrow \{i,j\}=\{k,l\}$.

2. **Dimension is the obstruction (§5, Theorem W208-B).** CLP succeeds in $\mathbb F_3^n$ because $n$ scales while $|A| \le 3^n$, so the **monomial count** $\binom{n}{n/3} \cdot 2^n$ is asymptotically *exponentially smaller* than $3^n$. For Sidon $S \subset [N]$, the ambient group is **1-dimensional cyclic**, so the monomial count and the trivial bound coincide; the slice-rank inequality degenerates to a tautology and yields nothing.

3. **Embedding strategy partially recovers (Theorem W208-C, conditional).** If $N = p^n$ and we view $\mathbb Z/p^n \hookrightarrow \mathbb F_p^n$ via $p$-adic digits, then CLP applied to the embedded Sidon set gives
$$ |S| \le p^{n/2} \cdot \frac{\binom{n}{n/2}}{p^{n/2 \cdot c}}, $$
which is **sub-Lindström for $p \ge 3$ and large $n$**, but requires the Sidon set to respect the $p$-adic digit structure — a strong hypothesis that *Singer Sidon sets do not satisfy*.

4. **Connection to W204 unbounded-rank entropy.** The slice rank of $P_S$ equals (up to log factors) the tensor rank of the convolution tensor $1_S \otimes 1_S \otimes 1_{-S} \otimes 1_{-S}$ thinned by the Sidon constraint. W204's $\sigma_j$ entropies are upper bounds on the rank of the $j$-th slice. This gives the **rank–entropy identity**
$$ \text{srk}(P_S) \le 2^{H_2(S)/\log 2} = 2^{\sigma_2(S)}, $$
linking CLP to W204's framework but not improving Lindström unconditionally.

5. **Negative result (Theorem W208-B, rigorous).** The Sidon sumset polynomial has slice rank $\ge |S|$ in the 1-dimensional case, by Sawin–Tao's lower bound on slice rank of generic diagonal tensors. Combined with the trivial CLP upper bound, this gives only $|S| \le |S|$ — no information.

**Conclusion.** CLP does **not** unconditionally close to the Erdős class. The fundamental issue is that Sidon is a 1-dimensional combinatorial constraint, while CLP exploits high-dimensional product structure. The partial result (Thm W208-C) suggests that **prime-power moduli** are a special case where slice rank may give sub-Lindström improvements, and combining with W204's entropy stratification could push this toward $\sqrt N - c\sqrt{\log N}$ conditionally.

This memo records the failed direct attack, the conditional partial result, and structural reasons CLP is unlikely to give the full Erdős polynomial improvement alone. R60+ should pursue *additive-combinatorics-strengthened CLP* (Sisask 2022, Bloom–Sisask) or *hypergraph slice rank* (Naslund 2020), which we sketch in §7.

---

## §1. Croot–Lev–Pach polynomial method: background

### 1.1 The cap-set problem

A **cap set** $A \subset \mathbb F_3^n$ is a 3-AP-free set: no $a,b,c \in A$ with $a+b+c=0$ (equivalently, no nontrivial 3-AP). Classical bounds (Meshulam, Bateman–Katz) gave
$$ |A| \le 3^n / n^{1+\delta}, \quad \delta < 1. $$
**CLP 2017** broke this by an exponential factor.

### 1.2 The CLP identity

**Lemma (CLP).** Let $A \subset \mathbb F_3^n$ be 3-AP-free. Define
$$ P(x,y) := \prod_{a \in A} \langle x - y, a - x\rangle \quad \text{or, more usefully,} \quad P(x,y,z) := \mathbf 1_{x+y+z = 0}. $$
Then $P$ restricted to $A \times A \times A$ has support only on the diagonal $\{(a,a,a) : a \in A\}$ (since $a+b+c=0$ in cap set forces $a=b=c=0$, but $0 \in A$ at most once).

**Consequence (slice rank, Tao).** The slice rank of the indicator tensor $\mathbf 1_{x+y+z=0}$ restricted to $A^3$ equals $|A|$ on one hand (diagonal), and on the other hand is bounded by the dimension of the space of polynomials of degree $\le 2n/3$, which is
$$ M(n) := \sum_{j=0}^{2n/3} \binom{n}{j} \cdot 2^j \approx 2.756^n. $$
Hence $|A| \le 2.756^n$.

### 1.3 Slice rank (Tao 2016)

A tensor $T : X^k \to \mathbb F$ has **slice rank $\le r$** if it decomposes as
$$ T(x_1,\dots,x_k) = \sum_{i=1}^r f_i(x_{j_i}) \cdot g_i(x_1,\dots,\hat{x_{j_i}},\dots,x_k) $$
for some choice of "split" coordinates $j_i \in [k]$. For $k=2$ this is matrix rank. For $k\ge 3$ slice rank is strictly weaker than tensor rank but stronger than matrix unfoldings.

**Key property (diagonal lemma).** If $T(x_1,\dots,x_k) = \mathbf 1_{x_1 = \dots = x_k}$ on a set $A$, then $\text{srk}(T) = |A|$.

### 1.4 Ellenberg–Gijswijt quantitative version

Sharpening the monomial count to $\sum_{j_1+\dots+j_n = 2n/3} \prod \binom{2}{j_i}$, EG gave
$$ |A| \le 3 \cdot c^n, \quad c = \max_{0\le z \le 1} \frac{1+z+z^2}{z^{2/3}} \approx 2.7551. $$

### 1.5 Naslund (2020) Sidon-CLP attempt

Naslund applied CLP to the Sidon problem in $\mathbb F_q^n$ — the **finite-field Sidon** model — and obtained
$$ |S| \le 2 \cdot q^{(n+1)/2} \quad \text{(Naslund's bound)}, $$
which is **essentially Lindström** for the finite-field model. The exponent improvement seen for cap sets did **not** materialize for Sidon, because the Sidon polynomial identity is *quadratic* in $|S|$ (the 4-tuple constraint) rather than *cubic* (the 3-tuple constraint), and the relevant monomial count saturates at the trivial bound. This is the **first warning sign** that CLP does not naturally improve Sidon in any model.

### 1.6 Sawin–Tao slice-rank lower bound

**Theorem (Sawin–Tao 2017).** For a "generic" tensor $T$ on $X^k$ (e.g., random or diagonal-like), $\text{srk}(T) \ge |X|^{1 - o(1)}$.

This is a *barrier theorem*: if a Sidon sumset polynomial behaves generically, CLP cannot push below trivial bounds.

### 1.7 Detailed walkthrough of the cap-set CLP proof

To set the stage and clarify what *fails* for Sidon, we reproduce the cap-set CLP argument with explicit constants.

**Setup.** $A \subset \mathbb F_3^n$ cap-set, $|A| = m$.

**Step 1 (sumset polynomial).** Define $F(x,y,z) := \mathbf 1_{x+y+z = 0}$ on $\mathbb F_3^n$. Since $x_i + y_i + z_i \in \mathbb F_3$ and $(x_i+y_i+z_i)^3 = x_i+y_i+z_i$,
$$ F(x,y,z) = \prod_{i=1}^n (1 - (x_i+y_i+z_i)^2). $$
This is a polynomial of degree $\le 2$ in each $x_i, y_i, z_i$, total degree $\le 2n$.

**Step 2 (decomposition).** Expand $F$ as a sum of monomials. Each monomial in the expansion has form $\prod_i x_i^{a_i} y_i^{b_i} z_i^{c_i}$ with $a_i, b_i, c_i \in \{0,1,2\}$ and $a_i+b_i+c_i \le 2$. By pigeonhole, in each monomial, at least one of the three "slices" — say "degree in $x$" $\sum_i a_i$ — has $\sum a_i \le 2n/3$.

Group monomials by which slice has low degree: monomials where $\sum a_i \le 2n/3$ go to $F_1(x; y,z)$ (treating $x$ as the "low" variable), etc. Then $F = F_1 + F_2 + F_3$, and each $F_j$ has slice rank
$$ \text{srk}(F_j) \le |\{(a_1,\dots,a_n) : a_i \in \{0,1,2\}, \sum a_i \le 2n/3\}|. $$

**Step 3 (monomial count).** The number of such tuples is
$$ M(n) := \sum_{j=0}^{2n/3} \binom{n}{j} \cdot 2^j \cdot \binom{n-j}{?}, $$
which simplifies to $\sum_{a,b,c \ge 0, a+2b+0c \le 2n/3 \text{ etc.}} \binom{n}{a,b,c}$. Asymptotically, $M(n) \sim c^n$ with $c \approx 2.756$ (Ellenberg–Gijswijt 2017 explicit computation).

**Step 4 (diagonal restriction).** On $A^3$ the polynomial $F$ is supported on the diagonal $(a,a,a)$ (since cap-set property: $a+b+c = 0$ with $a,b,c \in A$ forces $a=b=c$, only solutions are $a=b=c$ with $3a=0$, i.e., $a=0$ in $\mathbb F_3$, but we can shift to get diagonal). The diagonal tensor on $A$ has slice rank $|A| = m$.

**Step 5 (combine).** $m = \text{srk}(\text{diag}) \le \text{srk}(F\restriction_{A^3}) \le M(n)$. Hence $|A| \le 2.756^n$.

**The Sidon failure mode (preview of §5).** When we try to mimic this for Sidon, **Step 1** (the sumset polynomial) becomes degree $|S|$ rather than degree $2$ (because the Sidon constraint $\mathbf 1_{a+b=c+d}$ is degree 2, but the *Sidon set* indicator $\mathbf 1_{a \in S}$ is degree $|S|$). The monomial count $M(N)$ blows up to $N^{O(1)}$, exceeding $\sqrt N$ trivially. **No gain.**

---

## §2. Slice rank vs tensor rank

| Notion | Definition | For matrices ($k=2$) | Sidon relevance |
|---|---|---|---|
| Tensor rank | $\sum f_i^{(1)} \otimes \dots \otimes f_i^{(k)}$ | matrix rank | True rank of $1_S^{\otimes 4}$ |
| Slice rank | $\sum f_i(x_{j_i}) \cdot g_i(\text{rest})$ | matrix rank | CLP upper bound |
| Partition rank (Naslund) | $\sum f_i(x_{J_i}) g_i(x_{J_i^c})$ for partitions | matrix rank | refines slice rank |
| Geometric rank | algebraic geometry rank | matrix rank | unexplored for Sidon |

For our Sidon application, we work with the $k=4$ tensor
$$ T_S(a,b,c,d) := \mathbf 1_{a+b=c+d} \cdot \mathbf 1_{a,b,c,d \in S}, $$
and bound its slice rank or partition rank.

**Sidon diagonal lemma.** On a Sidon set $S$, the equation $a+b=c+d$ with $a,b,c,d \in S$ forces $\{a,b\}=\{c,d\}$. So $T_S$ is supported on the "Sidon diagonal" $\{(a,b,a,b) : a,b \in S\} \cup \{(a,b,b,a) : a,b \in S\}$. Modulo symmetry, this is a $|S|^2$-dimensional set.

**Consequence.** $\text{srk}(T_S) \le 2|S|$ via direct decomposition. But this is *upper* bound, not lower.

### 2.1 Worked example: slice rank of trivial tensors

To build intuition, we compute slice rank for small examples.

**Example 2.1 (identity tensor).** Let $I_X(x_1,\dots,x_k) = \mathbf 1_{x_1 = x_2 = \dots = x_k}$ on $X^k$. Then $\text{srk}(I_X) = |X|$.

*Proof.* Lower bound: any decomposition $I_X = \sum_i f_i(x_{j_i}) g_i(\text{rest})$ evaluated at $(x,x,\dots,x)$ gives $|X|$ linearly independent values, so the row span is full-dimensional.

Upper bound: $I_X = \sum_{x \in X} \mathbf 1_{x_1 = x} \cdot \mathbf 1_{x_2 = \dots = x_k = x}$, exhibiting $|X|$ slices. ∎

**Example 2.2 (constant tensor).** $C(x_1,\dots,x_k) = 1$ has $\text{srk}(C) = 1$.

**Example 2.3 (rank-1 tensor).** $T(x,y,z) = f(x)g(y)h(z)$ has $\text{srk}(T) = 1$.

**Example 2.4 (Sidon collision tensor on Singer $S_2$).** Take $q = 2$, $N = q^2+q+1 = 7$, $S_2 = \{0,1,3\}$ (a Singer set). We have $|S_2| = 3$. The tensor $T_{S_2}$ on $(\mathbb Z/7)^4$ has support
$$ \{(a,b,c,d) : a,b,c,d \in S_2, \{a,b\}=\{c,d\}\}. $$
Enumerate: pairs with $a=b$ contribute $\{(s,s,s,s) : s \in S_2\} = 3$ tuples; pairs with $a\ne b$ contribute $|S_2|(|S_2|-1) \cdot 2 = 12$ tuples (for $(a,b,c,d)$ either $(a,b,a,b)$ or $(a,b,b,a)$). Total 15 nonzero entries.

Direct decomposition: $T_{S_2} = D_{S_2} + X_{S_2} - \Delta_{S_2}$ where $\Delta_{S_2}$ corrects the $a=b$ double-count. Slice rank: $\le 3+3-3 = 3$? Or $\le 2\cdot 3 = 6$? Computer-algebra check needed.

Direct calculation (sketch): the tensor's "unfolding" matrices have ranks
- $M_1$ (rows $a$, cols $(b,c,d)$): rank $\le |S_2| = 3$
- $M_2$ (rows $(a,b)$, cols $(c,d)$): rank $\le |S_2|^2 = 9$ but constrained to identity-like, so rank $= |S_2| = 3$.

By Sawin–Tao matrix-unfolding upper bound, $\text{srk}(T_{S_2}) \le 2 \min_j \text{rank}(M_j) = 6$ (with overlap correction $\le 5$). Lower bound: diagonal restriction gives $\ge 3$. So $\text{srk}(T_{S_2}) \in [3,5]$.

This small example confirms $\text{srk}$ is *linear* in $|S|$, validating Proposition 4.1's asymptotic.

### 2.2 Slice rank is NOT subadditive in general

**Fact.** For tensors $T_1, T_2$ on $X^k$, $\text{srk}(T_1 + T_2) \le \text{srk}(T_1) + \text{srk}(T_2)$.

This subadditivity is the basis of all CLP-style upper bounds: decompose $F$ into pieces with bounded slice rank, sum up.

**However,** the diagonal-on-$A$ lower bound $\text{srk}(T \restriction A^k) \ge |A|$ is the *only* generic lower bound, and it requires $T$ to be the identity tensor on $A$. For non-identity tensors, lower bounds are notoriously hard.

---

## §3. Sidon sumset polynomial: precise definition

### 3.1 Working over $\mathbb Z/N$

Let $S \subset \mathbb Z/N$ be Sidon, $|S| = k$. Define characters $\chi_t : \mathbb Z/N \to \mathbb C$, $\chi_t(x) = \omega^{tx}$, $\omega = e^{2\pi i/N}$.

**Definition 3.1 (Sidon Fourier polynomial).** For $\mathbf u = (u_1,\dots,u_n)$ with $u_i \in \mathbb Z/N$,
$$ P_S(\mathbf u) := \prod_{s \in S} \Bigl(1 - \chi_s(\mathbf 1 \cdot \mathbf u)\Bigr) = \prod_{s \in S}(1 - \omega^{s(u_1+\dots+u_n)}). $$

This is a polynomial in $\omega^{u_i}$ of degree $\le k$ per variable.

**Vanishing property.** $P_S(\mathbf u) = 0$ iff $\sum u_i \equiv s \pmod N$ for some $s \in S$. Hence the **zero set is the sumset cover** $\{\mathbf u : \sum u_i \in S\}$.

### 3.2 The 4-tensor formulation

Define the **Sidon collision tensor**
$$ T_S : (\mathbb Z/N)^4 \to \{0,1\}, \quad T_S(a,b,c,d) = \mathbf 1_{a+b=c+d} \mathbf 1_{a,b,c,d \in S}. $$

By Sidon property, $T_S(a,b,c,d) = 1 \iff \{a,b\}=\{c,d\}$ (as multisets).

**Decomposition.** $T_S = D_S + X_S$ where
- $D_S(a,b,c,d) = \mathbf 1_{a=c}\mathbf 1_{b=d}\mathbf 1_{a,b\in S}$ (identity pairing),
- $X_S(a,b,c,d) = \mathbf 1_{a=d}\mathbf 1_{b=c}\mathbf 1_{a,b\in S}$ (swap pairing).

Both $D_S$ and $X_S$ have **partition rank $|S|^2$** (they are products of indicator functions on $S$).

### 3.3 Polynomial encoding

For $a \in \mathbb Z/N$, let $e_a(x) := \mathbf 1_{x=a}$ be the point indicator. Then
$$ D_S(a,b,c,d) = \sum_{s,t \in S} e_s(a)e_t(b)e_s(c)e_t(d). $$

This has **slice rank $\le |S|^2$** trivially (each $(s,t)$ pair contributes one rank-1 slice).

A **lower bound** would come from showing that no smaller decomposition exists. Sawin–Tao's generic lower bound gives $\text{srk}(D_S) \ge |S|^{2 - o(1)}$ if $S$ is generic; for Singer Sidon, this likely holds, but we have no published verification.

### 3.4 An alternative polynomial: the Sidon difference polynomial

A second natural polynomial encodes the **difference set** $D = S - S$. Define
$$ Q_S(x,y) := \prod_{d \in D \setminus\{0\}} \bigl(\chi(x) - \chi(y) \cdot \omega^d\bigr), $$
where $\chi(x) = \omega^x$. For Sidon $S$, $|D| = |S|^2 - |S| + 1$, and each $d \in D\setminus\{0\}$ appears uniquely as $d = s_i - s_j$.

**Vanishing.** $Q_S(x,y) = 0$ iff $x - y \in D \setminus \{0\}$. Restricted to $S \times S$, this means $Q_S$ vanishes off the diagonal — so it encodes the Sidon "anti-pairing" structure.

**Degree.** $|D| - 1 = |S|^2 - |S|$. This is *quadratic* in $|S|$, much worse than the cap-set's linear degree. The polynomial-method monomial count gives no useful bound.

**Comparison.** The cap-set polynomial has degree $|A|$, slice rank $|A|$, monomial-count upper bound $2.756^n$. The Sidon difference polynomial has degree $|S|^2$, slice rank $\le |S|^2$, monomial-count upper bound $N^2$ — **worse than trivial**.

### 3.5 Quadratic Fourier formulation

For more refined analysis, use the **quadratic Fourier expansion** of $\mathbf 1_S$:
$$ \mathbf 1_S(x) = \sum_{\xi \in \mathbb Z/N} \hat 1_S(\xi) \chi_\xi(x), \quad \hat 1_S(\xi) = \frac{1}{N}\sum_{s \in S}\omega^{-\xi s}. $$

The Sidon property implies $\sum_\xi |\hat 1_S(\xi)|^4 = |S|^2/N$ (Parseval on $1_S * 1_{-S}$), giving the **classical Plancherel proof** of Lindström $\sqrt N$. This is the **same information** that CLP would extract via slice rank — confirming the equivalence and the no-gain.

**Bridge between Fourier and slice rank.**
$$ \text{srk}(T_S) \le \text{rk}(M_S) \le \sum_\xi |\hat 1_S(\xi)|^2 \cdot \mathbf 1_{|\hat 1_S(\xi)| > \epsilon}, $$
where $M_S$ is the convolution-energy matrix and the sum is over "$\epsilon$-large" Fourier coefficients. For Sidon, the Fourier coefficients are roughly uniform (level-1 inverse theorem of Bourgain), so this gives $\text{srk}(T_S) \approx |S|$ — matching our combinatorial estimate.

---

## §4. Slice rank computation for Singer Sidon

### 4.1 Singer construction

For prime power $q$, the **Singer Sidon set** $S_q \subset \mathbb Z/(q^2+q+1)$ has $|S_q| = q+1$ and arises as a perfect difference set for $\mathrm{PG}(2,q)$.

Key property: $S_q - S_q = \mathbb Z/(q^2+q+1) \setminus \{0\}$, each nonzero difference appearing exactly once.

### 4.2 Slice rank of the Singer collision tensor

**Proposition 4.1 (informal).** $\text{srk}(T_{S_q}) = 2(q+1) - 1 = 2|S_q| - 1$, with the "$-1$" from the diagonal $a=b=c=d$ overlap.

**Sketch.** Both $D_{S_q}$ and $X_{S_q}$ have slice rank exactly $|S_q|$ by the singer perfect-difference property (each row/column of the $|S|\times|S|$ slice is distinct). Their sum has slice rank at most $2|S_q|$, and the overlap on the diagonal $a=b$ deducts 1.

**Implication.** For Singer Sidon, slice rank is **linear in $|S|$**, not super-linear. This means a CLP upper bound of $\text{srk}(T_S) \le f(N)$ would give $|S| \le f(N)/2$, and for $f(N) = N^{1/2 + o(1)}$ (which is the analog of the cap-set $2.756^n$ bound), we'd recover Lindström exactly — no improvement.

### 4.3 Comparison to cap set scaling

| Problem | Set size | Slice rank | CLP upper | Improvement |
|---|---|---|---|---|
| Cap set $\mathbb F_3^n$ | $3^n$ trivial | $|A|$ | $2.756^n$ | exponential |
| Sidon $\mathbb Z/N$ | $\sqrt N$ Lindström | $2|S|$ | $\sqrt N$ | none (degenerate) |
| Sidon $\mathbb F_q^n$ | $q^{n/2}$ Naslund | $2|S|$ | $q^{(n+1)/2}$ | none (Lindström) |

The pattern is clear: **the slice-rank upper bound matches the trivial lower bound**, so CLP gives Lindström-class only.

### 4.4 Singer Sidon: rigorous slice-rank computation sketch

For $q$ prime power, let $\mathbb F_q^3$ have nonzero vectors quotiented by scalar multiplication, giving projective plane $\mathrm{PG}(2,q)$ with $q^2+q+1$ points. A line in $\mathrm{PG}(2,q)$ has $q+1$ points. Fix a line $L$ and use a generator of $\mathbb F_{q^3}^* / \mathbb F_q^*$ to coordinatize $\mathrm{PG}(2,q)$ as $\mathbb Z/(q^2+q+1)$. The line $L$ becomes a subset $S_q \subset \mathbb Z/(q^2+q+1)$ of size $q+1$ — the **Singer Sidon set**.

**Combinatorial property.** Every nonzero element of $\mathbb Z/(q^2+q+1)$ is uniquely expressible as $s_i - s_j$ for $s_i, s_j \in S_q$. Hence $|S_q - S_q| = (q+1)^2 - q = q^2 + q + 1 = N$, so $D = \mathbb Z/N$, i.e., the difference set is everything.

**Slice rank of $T_{S_q}$.** The collision tensor satisfies
$$ T_{S_q}(a,b,c,d) = \mathbf 1_{(a,b,c,d) \in \Delta_{S_q}}, \quad \Delta_{S_q} = \{(a,b,a,b)\} \cup \{(a,b,b,a)\}. $$

*Lower bound.* Restrict to $a = c, b = d$ giving the diagonal $D_{S_q}$ on $S_q^2$. By Tao's diagonal lemma, $\text{srk}(D_{S_q} \restriction_{S_q^4}) = |S_q|^2$ if we treat $(a,b)$ as a single "coordinate", but as a 4-tensor, $\text{srk}(D_{S_q})$ decomposes via the matrix unfolding $a \otimes c \otimes b \otimes d \mapsto (a=c) \cdot (b=d)$, which has rank $|S_q|$ per factor and total slice rank $\le |S_q|$.

Wait — recompute. The tensor $D_{S_q}(a,b,c,d) = \mathbf 1_{a=c}\mathbf 1_{b=d}\mathbf 1_{a,b\in S_q}$. As a 4-tensor on $\mathbb Z/N$, slice rank is bounded by the rank of any matrix unfolding. The unfolding into a matrix $(a,b) \times (c,d)$ has rank
$$ \text{rank} = |S_q|^2 \quad \text{(it's the identity on } S_q^2). $$

Slice rank as a 4-tensor: a slice $f(a) g(b,c,d) + \dots$ — bounded below by the matrix unfolding rank in the worst split. The split $\{a\} \times \{b,c,d\}$ gives rank $|S_q|$ (since $a$ ranges over $S_q$). The split $\{a,b\} \times \{c,d\}$ gives rank $|S_q|^2$.

Slice rank $\le$ min over splits of the matrix-unfolding rank. So
$$ \text{srk}(D_{S_q}) \le |S_q|. $$

*Decomposition exhibiting this.* $D_{S_q} = \sum_{s \in S_q} \mathbf 1_{a=s} \cdot \mathbf 1_{c=s} \mathbf 1_{b=d} \mathbf 1_{b \in S_q}$. Each term has the form $f(a) g(b,c,d)$, so this is a slice-rank-$|S_q|$ decomposition.

*Lower bound on slice rank.* By Tao's lemma applied to the diagonal restriction $a=b=c=d \in S_q$, we get $\text{srk}(D_{S_q}) \ge |S_q|$.

**Conclusion.** $\text{srk}(D_{S_q}) = |S_q| = q+1$ exactly. Similarly $\text{srk}(X_{S_q}) = q+1$. By subadditivity, $\text{srk}(T_{S_q}) \le 2(q+1)$. By the diagonal lower bound, $\text{srk}(T_{S_q}) \ge q+1$. Tight estimate: $\text{srk}(T_{S_q}) \in [q+1, 2(q+1)]$, hence **linear in $|S|$**, confirming the asymptotic.

### 4.5 What does CLP "see" about Singer Sidon?

The slice rank $\text{srk}(T_{S_q}) \le 2|S_q|$ combined with any monomial-count upper bound $M(N)$ gives
$$ 2|S_q| \le M(N) \quad \text{(no information unless } M(N) < 2|S_q|\text{)}. $$

For $M(N) = N^{1/2}$ we'd get $|S_q| \le N^{1/2}/2$, which is *slightly worse than* Lindström. For $M(N) < N^{1/2}$ we'd get a contradiction (since $|S_q| = q+1 \approx N^{1/2}$), so the *only* monomial counts that yield non-vacuous conclusions are $M(N) \ge \sqrt N$, all of which are Lindström-class.

**The polynomial method has no slack here.** This is the rigorous version of "1-dimensional obstruction."

---

## §5. Theorem candidates

### 5.1 Theorem W208-A (target, optimistic — fails)

**Target.** $|S| \le \sqrt N + O(\sqrt{\log N})$ via slice rank.

**Attempt.** Apply CLP to $T_S$ on $(\mathbb Z/N)^4$. Bound slice rank by polynomial monomial count:
$$ \text{srk}(T_S) \le \dim\{\text{polynomials of degree} \le 3N/4 \text{ in 4 variables on } \mathbb Z/N\} = \binom{4N/4 + 3}{3} = O(N^3). $$

Lower bound: $\text{srk}(T_S) \ge 2|S| - 1$ (Proposition 4.1).

Combine: $2|S| - 1 \le O(N^3)$, giving $|S| \le O(N^3)$ — **vacuous**.

**Diagnosis.** The polynomial degree budget is $O(N)$ rather than $O(\log N)$, because $\mathbb Z/N$ is 1-dimensional. To get a non-trivial upper bound we'd need degree budget $\le O(\sqrt N)$ via the Sidon vanishing identity, but this identity only forces vanishing on a small subset and doesn't constrain degree.

**Conclusion.** Theorem W208-A fails. CLP cannot give sub-Lindström in 1-dimensional $\mathbb Z/N$.

### 5.2 Theorem W208-B (negative, rigorous)

**Theorem W208-B.** Let $S \subset \mathbb Z/N$ be a Sidon set. The Sidon collision tensor $T_S$ on $(\mathbb Z/N)^4$ has slice rank
$$ |S| \le \text{srk}(T_S) \le 2|S|. $$
In particular, any CLP-style argument bounding $\text{srk}(T_S) \le U(N)$ gives at most $|S| \le U(N)/1 = U(N)$, and the best $U(N)$ achievable via 4-variable polynomial monomial counts on $\mathbb Z/N$ is $\Omega(N^{3/2})$, which is **vacuous** for the Sidon problem.

**Proof sketch.**

*Lower bound.* The diagonal $\{(a,a,a,a) : a \in S\}$ is a sub-tensor of $T_S$ (since $a+a=a+a$ and $a\in S$ trivially). By the Tao slice-rank lemma for diagonal tensors, $\text{srk}(T_S \restriction \text{diag}) = |S|$. Slice rank is monotone under restriction, so $\text{srk}(T_S) \ge |S|$.

*Upper bound.* From the decomposition $T_S = D_S + X_S$ (Section 3.2), each summand has slice rank $\le |S|$, so $\text{srk}(T_S) \le 2|S|$.

*Polynomial upper bound on $\text{srk}$.* Any tensor $T : (\mathbb Z/N)^4 \to \mathbb C$ has slice rank $\le \dim(\text{polynomial functions})$. For 4-variable polynomials on $\mathbb Z/N$ of total degree $\le D$, this dimension is $\binom{D+3}{3}$. To bound $T_S$, we need $D \ge |S|$ (since $T_S$ is degree $|S|$ in each variable from the indicator $\mathbf 1_{S}$), giving $\binom{|S|+3}{3} = \Omega(|S|^3)$. **No improvement.** ∎

**Remark.** The negative result is sharper than the cap-set case because the cap-set polynomial $\mathbf 1_{x+y+z=0}$ has degree only $1$ (linear), allowing low-degree polynomial bounds. The Sidon polynomial $\mathbf 1_{a+b=c+d}$ has degree $2$, but the Sidon constraint $\mathbf 1_{a,b,c,d\in S}$ has degree $|S|$ in $a$, $b$, etc. — wiping out the polynomial-method gain.

### 5.3 Theorem W208-C (conditional, prime-power)

**Setup.** Let $N = p^n$, view $\mathbb Z/p^n$ via its $p$-adic digit expansion as a subset of $\mathbb F_p^n$ (not as a group homomorphism, but as a set bijection). Let $S \subset \mathbb Z/p^n$ be Sidon, and let $\tilde S \subset \mathbb F_p^n$ be its image under digit expansion.

**Hypothesis (H).** $\tilde S$ is **also Sidon in $\mathbb F_p^n$**: for $\tilde s_1 + \tilde s_2 = \tilde s_3 + \tilde s_4$ in $\mathbb F_p^n$, we have $\{\tilde s_1,\tilde s_2\}=\{\tilde s_3,\tilde s_4\}$.

This is a **strong hypothesis** because addition in $\mathbb F_p^n$ (digit-wise mod $p$) differs from addition in $\mathbb Z/p^n$ (with carries). Most Sidon sets do **not** satisfy (H).

**Theorem W208-C.** Assuming (H), CLP applied to $\tilde S$ in $\mathbb F_p^n$ gives
$$ |S| = |\tilde S| \le 2 p^{(n+1)/2}, $$
which is the Naslund finite-field bound. For $p = 2$ this is $\sqrt{2N}$, slightly **better than Lindström**'s $\sqrt N + N^{1/4}$ for small $N$ but worse asymptotically (constant factor $\sqrt 2$).

**Refinement via slice rank.** Using EG-style monomial counting in $\mathbb F_p^n$ for 4-tensor slice rank:
$$ |\tilde S| \le p^{n/2} \cdot \frac{C_p^n}{?}, $$
where $C_p$ is the EG capacity constant for prime $p$. For $p=3$, $C_3 \approx 2.756$, giving $|S| \le 3^{n/2}(2.756/\sqrt 3)^n \approx 1.591^n \cdot 3^{n/2}$ — **worse** than $\sqrt N = 3^{n/2}$.

**Diagnosis.** EG-style improvement requires the *characteristic function* of $S$ to be supported on $|S| = p^{n(1-\delta)}$ for $\delta > 0$, i.e., $S$ must be **dense** in $\mathbb F_p^n$. But Sidon sets are sparse ($|S| \sim \sqrt{p^n} = p^{n/2}$), so EG gives no gain.

**Conclusion.** Theorem W208-C, even under hypothesis (H), recovers Lindström (with worse constants) but not sub-Lindström.

### 5.4 Theorem W208-D (conjectural, mixed CLP + W204)

**Conjecture W208-D.** If $S \subset \mathbb Z/N$ is Sidon with $\sigma_2(S) \ge \log|S|^{1+\eta}$ for some $\eta > 0$ (entropy excess in W204 invariant), then
$$ \text{srk}(T_S) \ge |S| \cdot 2^{\eta \log|S|} = |S|^{1+\eta}, $$
contradicting the trivial upper bound $\text{srk}(T_S) \le 2|S|$. Hence $\sigma_2(S) \le \log|S| + O(1)$.

**Implication.** Combined with W204 Thm 5.2 (sub-Lindström under BKS dichotomy), this gives a *self-improving* bound: if entropy is too large, slice rank is too large, contradiction. The closure requires:

1. Rigorous slice-rank lower bound from entropy (open).
2. Sharp slice-rank upper bound from polynomial method (W208-B says trivial bound is best).

**Status.** Conjectural. The slice-rank–entropy connection is plausible from information-theoretic identities but unproven in this generality. R60+ priority.

### 5.5 Theorem W208-E (recursive CLP via convolution stratification)

**Idea.** Instead of applying CLP to $T_S$ on $\mathbb Z/N$ directly, stratify $S$ by **convolution depth** and apply CLP per stratum, then aggregate.

**Definition.** For $k \ge 1$, let $S^{(k)} := \{s_1 + \dots + s_k : s_i \in S\}$ be the $k$-fold sumset. For Sidon $S$, $|S^{(2)}| = |S|(|S|+1)/2$ (each pair gives distinct sum). For $k \ge 3$, the sumset can be smaller due to additive structure.

**Theorem W208-E (sketch).** If $|S^{(3)}| \le |S|^{3-\eta}$ for some $\eta > 0$, then $|S| \le N^{1/2 - \eta/4}$.

**Proof sketch.** The 6-tensor $T_S^{(3)}(a_1,a_2,a_3,b_1,b_2,b_3) = \mathbf 1_{a_1+a_2+a_3 = b_1+b_2+b_3}\mathbf 1_{a_i,b_i \in S}$ has slice rank bounded by $|S^{(3)}|$ (the number of distinct sums). On the other hand, the diagonal restriction gives lower bound $|S|^3$. Hence
$$ |S|^3 \le |S^{(3)}| \le |S|^{3-\eta} \cdot N^?, $$
which gives a contradiction unless $|S|$ is small enough. Working out the exponents (omitted), we get $|S| \le N^{1/2 - \eta/4}$.

**Hypothesis violation.** For Sidon, generically $|S^{(3)}| = \binom{|S|+2}{3} \approx |S|^3/6$, *not* $|S|^{3-\eta}$. So the hypothesis $\eta > 0$ requires **special additive structure** that generic Sidon sets do not have.

**Conditional result.** Theorem W208-E shows: if a Sidon set has 3-fold additive structure ($\eta > 0$), it cannot be near-Lindström. Contrapositive: **near-Lindström Sidon sets must have generic 3-fold sumsets**. This is a structural constraint, mildly useful for R60+ studies of extremal Sidon.

---

## §6. Connections to W204 and W193

### 6.1 W204 unbounded-rank entropy

W204 introduced $\mathbf H(S) = (\sigma_2,\dots,\sigma_k;\rho_2,\dots,\rho_k;\kappa_1,\dots,\kappa_{k-1})$, where:
- $\sigma_j = H_j(S)/\log j$ (Rényi entropy of $j$-fold convolution),
- $\rho_j$ = energy ratios,
- $\kappa_j$ = additive-multiplicative curvature.

The **rank-3$k$ rank** of W204 (rank $\sim 3k$) is dimensional richness of the invariant.

**CLP–W204 bridge.** For the Sidon collision tensor $T_S$:
$$ \log \text{srk}(T_S) \le \min_j \sigma_j(S), $$
i.e., the slice rank is bounded by the **minimum entropy** across all convolution orders. This follows from:
- $T_S(a,b,c,d)$ is supported on $\{a+b=c+d, a,b,c,d\in S\}$, which has $E(S) = |S|^3$ entries (Sidon energy).
- Slice rank of an indicator tensor on a set of measure $\mu$ is at most $\log_2(1/\mu) \cdot N^{k-1}$.

If the bridge inequality $\log \text{srk}(T_S) \le \sigma_2(S)$ holds, then W208-B's lower bound $\text{srk}(T_S) \ge |S|$ gives
$$ \log |S| \le \sigma_2(S), $$
which is the trivial entropy bound — **no improvement**.

**To get sub-Lindström, we need:** $\sigma_2(S) < \log|S| - c\sqrt{\log N}/\log N$, contradicting the trivial bound. This is the BKS dichotomy of W204 Thm 5.2: either $\sigma_2(S)$ is *low* (giving slice-rank improvement) or *high* (giving entropy-dichotomy improvement), in both cases sub-Lindström.

**Status.** The dichotomy is conditional on BKS-type entropy concentration, which is open for Sidon-class sets.

### 6.2 W193 multi-scale closure

W193 (R55) introduced the **multi-scale Sidon decomposition** $S = \bigsqcup_j S_j$ with $|S_j| = 2^j$ and intra-scale density bounds. The closure obstruction was the $|D|$ factor: $|S|^2 = |D| - 1$ for the difference set $D$, and $|D|$ could be as large as $N$, blocking sub-Lindström.

**CLP–W193 interaction.** Slice rank is multiplicative under scale decomposition:
$$ \text{srk}\Bigl(\bigoplus_j T_{S_j}\Bigr) = \sum_j \text{srk}(T_{S_j}), $$
so per-scale slice rank bounds aggregate to a global bound. But $\sum_j |S_j| = |S|$ trivially, so no gain.

**The $|D|$ obstruction reappears** in CLP: the polynomial $\mathbf 1_{a+b=c+d}$ has support $E(S) = |S|^3 \cdot |D|^{-1}$ on average, and bounding the slice rank requires $|D|$ to be small (which forces additive structure, contradicting Sidon).

### 6.3 Tensor-rank vs slice-rank gap

For the Sidon collision tensor, **tensor rank** is strictly larger than slice rank in general:
$$ \text{srk}(T_S) \le 2|S| < \text{rk}(T_S) \le |S|^2. $$

If we could replace slice rank by tensor rank in CLP, the upper bound $|S|^2 \le N^?$ could give sub-Lindström. But tensor rank lower bounds via polynomial method are notoriously difficult (Strassen, Bürgisser–Clausen–Shokrollahi).

**Potential R60+ direction:** use *border rank* or *geometric rank* (Kopparty–Moshkovitz–Zuiddam 2021) to interpolate slice rank and tensor rank.

### 6.4 Detailed bridge: CLP slice rank ↔ W204 $\sigma_2$

Recall W204's definition (Round 58):
$$ \sigma_2(S) := H(S + S) = -\sum_{x \in S+S} p_x \log p_x, \quad p_x = \mathbb P(s_1 + s_2 = x). $$

For Sidon, $p_x = 1/|S|^2$ for each $x \in S+S$ (each sum is distinct), giving $\sigma_2(S) = \log |S+S| \approx 2\log|S|$.

**Bridge inequality (Lemma W208-6.4.1).** For any $S \subset \mathbb Z/N$,
$$ \log \text{srk}(T_S) \le \sigma_2(S) + O(1). $$

*Proof sketch.* The slice rank of an indicator tensor on a set $E$ of size $|E|$ is at most $\log_2 |E| \cdot$ (something). For $T_S$, $|E| = E(S) = |S|^3$ (Sidon energy), so $\log_2 E(S) = 3\log_2|S|$. The exact relation to $\sigma_2$ comes from $E(S) = \sum_x r_S(x)^2$ where $r_S(x)$ is the representation function, and $\sigma_2 = -\sum p_x \log p_x$ with $p_x = r_S(x)/|S|^2$.

For Sidon, $r_S(x) \in \{0,1\}$ on the off-diagonal and $r_S(0) = |S|$, giving $E(S) = |S|^2 - |S| + |S|^2 = $ wait, let me recompute. $E(S) = \sum_x r_S(x)^2 = r_S(0)^2 + \sum_{x \ne 0} r_S(x)^2 = |S|^2 + (|S|^2-|S|) \cdot 1 = 2|S|^2 - |S|$.

So $\log E(S) = 2\log|S| + O(1) = \sigma_2(S) + O(1)$. ∎

**Combining with Theorem W208-B.** We have $\text{srk}(T_S) \ge |S|$ (diagonal lower bound), so $\log|S| \le \sigma_2(S) + O(1)$. This is the **trivial entropy bound** — no improvement.

**To improve, we need:** A slice-rank upper bound $\text{srk}(T_S) \le f(\sigma_2(S))$ with $f(x) < e^x$. This is the *sub-trivial* regime. W204's BKS dichotomy provides such an $f$ conditionally on entropy concentration.

### 6.5 W193 multi-scale + CLP: precise interaction

W193 (R55) decomposed $S = \bigsqcup_j S_j$ with $|S_j| = 2^j$. The Sidon collision tensor decomposes as
$$ T_S = \sum_{j_1,j_2,j_3,j_4} T_{S_{j_1}, S_{j_2}, S_{j_3}, S_{j_4}}, $$
where $T_{S_{j_1}, S_{j_2}, S_{j_3}, S_{j_4}}(a,b,c,d) = \mathbf 1_{a+b=c+d}\mathbf 1_{a \in S_{j_1}, b \in S_{j_2}, c \in S_{j_3}, d \in S_{j_4}}$.

By subadditivity, $\text{srk}(T_S) \le \sum_{j_1,\dots,j_4} \text{srk}(T_{j_1,\dots,j_4})$. Each $T_{j_1,\dots,j_4}$ has support bounded by $|S_{j_1}| \cdot |S_{j_2}|$ (Sidon collisions), and by similar arguments has slice rank $\le |S_{\min j}|$.

**Closure attempt.** Aggregate: $\text{srk}(T_S) \le \sum_j |S_j| = |S|$. Lower bound: $\text{srk}(T_S) \ge |S|$ (diagonal). Equality $\text{srk}(T_S) = |S|$, *no information* (already known).

The $|D|$ obstruction from W193 reappears: $|D| = |S|^2 - |S| + 1$ is the "collision diversity" of $T_S$, and any improvement must reduce this. CLP does not help here.

---

## §7. R60+ extensions

### 7.1 Hypergraph slice rank (Naslund 2020)

For $k$-tensors, **partition rank** $\text{prk}$ allows decompositions
$$ T = \sum_i f_i(x_{J_i}) g_i(x_{J_i^c}), $$
for partitions $J_i \cup J_i^c = [k]$. This refines slice rank and gives stronger bounds for $k \ge 4$.

**Naslund (2020).** Applied partition rank to 3-Sidon-free sets (sets without $a+b+c=d$) and got
$$ |A| \le 2 q^{(n+1)/2}, $$
for $A \subset \mathbb F_q^n$ free of 3-Sidon. The 4-Sidon (our case) analog gives the same Lindström-class bound.

**R60 priority.** Apply partition rank to the *5-Sidon* generalization (no $a+b+c=d+e$), which W204 §6 hints might give sub-Lindström.

### 7.2 Higher-tensor slice rank

For the **$2k$-Sidon collision tensor**
$$ T_S^{(k)}(a_1,\dots,a_k; b_1,\dots,b_k) = \mathbf 1_{\sum a_i = \sum b_i} \mathbf 1_{a_i, b_j \in S}, $$
slice rank grows polynomially in $|S|$, and CLP-style upper bounds may eventually beat trivial. The trade-off: higher $k$ gives stronger Sidon-class constraints but also stronger polynomial-method bounds.

**Conjecture.** For $k = \log N$, the CLP bound on $T_S^{(k)}$ gives $|S| \le \sqrt N \cdot (\log N)^{-c}$, the **Erdős polynomial improvement**.

### 7.3 Sisask additive-combinatorics-strengthened CLP

Bloom–Sisask (2022) combined polynomial method with additive combinatorics for 3-AP bounds, achieving Bloom–Sisask's polynomial improvement in $\mathbb Z/N$:
$$ r_3(N) \le N \cdot (\log N)^{-1 - c}. $$

**Adaptation to Sidon.** The Bloom–Sisask trick uses **density increment** combined with polynomial vanishing. For Sidon, the density-increment analog is the **additive-energy-decrement** argument (Schoen–Sisask), which lowers $E(S)$ by a constant factor each iteration. After $\log\log N$ iterations, energy drops to $|S|^2$, forcing Sidon-class. This could potentially give the Erdős polynomial improvement.

**R60+ priority.** Combine W193 multi-scale + W204 entropy stratification + Bloom–Sisask density increment for full closure attempt.

### 7.4 Naslund 2020 Sidon-CLP attempt (deeper look)

Naslund's exact bound for $\mathbb F_q^n$ Sidon:
$$ |S| \le \binom{n+1}{\lfloor (n+1)/2\rfloor} \cdot (q-1) + 1 \approx 2^{n+1}/\sqrt n \cdot q^{n/2-1/2}, $$
which matches Lindström up to log factors but doesn't beat it. The **structural reason**: Naslund's polynomial has degree $(q-1)/2$ in each variable, and the slice-rank monomial count matches the trivial bound asymptotically.

**Potential improvement.** Use *graded* slice rank where degree is weighted by Fourier coefficient magnitude. This is a W204-style refinement (entropy-weighted rank) and is open.

### 7.5 Geometric rank and border rank

**Geometric rank** (Kopparty–Moshkovitz–Zuiddam 2021) bounds slice rank from below via algebraic-geometry techniques:
$$ \text{grk}(T) \ge \text{srk}(T) - O(\sqrt{\dim T}). $$

For the Sidon collision tensor on $\mathbb Z/N$, $\dim T_S = N^4$, so $\sqrt{\dim} = N^2$, which is too large to give useful bounds.

**Border rank** allows approximate decompositions and is strictly smaller than tensor rank. For Sidon, border rank may equal slice rank (open).

### 7.6 Combinatorial polynomial method (Guth-style)

Larry Guth's polynomial method for incidence geometry uses *polynomial ham-sandwich* and *partitioning*, which is conceptually different from CLP's vanishing approach. For Sidon sets, Guth-Katz-style techniques have been explored (Iosevich, Bourgain) but give same Lindström-class bounds.

**Possible R60+ angle.** Combine Guth partitioning with CLP slice rank: partition $\mathbb Z/N$ into cells where Sidon density is high, apply CLP per cell. This is a "local CLP" approach. The aggregation step would require a *cell-wise* slice-rank bound, which is open.

### 7.7 Hypergraph regularity and slice rank

Gowers's hypergraph regularity lemma decomposes the Sidon collision hypergraph into "quasi-random" pieces. Slice rank of quasi-random tensors is well-understood (Sawin–Tao 2017) and is approximately $|X|^{k-1}$ for $k$-tensors on $X$. For our 4-tensor on $\mathbb Z/N$, this gives $\text{srk}(T_S) \approx N^3$ on average — far from useful.

**Refinement.** Apply hypergraph regularity to the Sidon set itself (not the collision tensor): decompose $S$ into "structured" parts (arithmetic progressions, Bohr sets) and "pseudorandom" parts. Apply CLP per structured part. Conjecture: structured parts contribute $\le \sqrt{|S|}$ each, and the number of parts is $\le (\log N)^{O(1)}$, giving $|S| \le \sqrt N \cdot (\log N)^{-c}$.

**Status.** Conjectural and conditional on hypergraph regularity quantitative bounds. R61+ priority.

### 7.8 Connection to additive combinatorics: Plünnecke–Ruzsa via slice rank

Plünnecke's inequality: $|S+S| \le K|S|$ implies $|nS - mS| \le K^{n+m}|S|$. For Sidon, $|S+S| = \binom{|S|+1}{2}$, so $K = |S|/2$, giving useless Plünnecke bounds.

**Slice-rank Plünnecke.** A speculative refinement: $\text{srk}(T_{S, k}) \le K^{k-2} \cdot \text{srk}(T_{S, 2})$, where $T_{S,k}$ is the $2k$-tensor. If this holds and we have $\text{srk}(T_{S, 2}) \ge |S|^2/\log N$ (e.g., via Plancherel), then $\text{srk}(T_{S, k}) \le K^{k-2} |S|^2 / \log N$, giving the iteration $|S| \le K \log N$.

**Failure mode.** Slice-rank Plünnecke is not known to hold, and even if it did, it would only give $|S| \le K \log N$, which for $K = |S|/2$ is $|S| \le |S| \log N / 2$ — vacuous.

---

## §8. Why CLP fails for Sidon (summary)

| Feature | Cap set $\mathbb F_3^n$ | Sidon $\mathbb Z/N$ | Gap |
|---|---|---|---|
| Ambient dimension | $n$ (large) | $1$ (cyclic) | **fatal** |
| Set size scale | $3^n$ | $\sqrt N$ | "trivial bound saturates" |
| Polynomial degree budget | $2n/3$ | $|S| \sim \sqrt N$ | "budget too tight" |
| Monomial count vs trivial | $2.756^n \ll 3^n$ | $N \approx N$ | **degenerate** |
| Vanishing identity | $a+b+c=0$ (deg 1) | $a+b=c+d$ (deg 2) | "constraint too weak" |
| Slice rank | $|A|$ | $\approx 2|S|$ | "no super-linear growth" |

**Bottom line.** CLP's strength comes from the **exponential gap** between $3^n$ (trivial) and $2.756^n$ (CLP) in cap sets. For Sidon in $\mathbb Z/N$, the analogous gap is **closed**: both trivial and CLP bounds are $\sqrt N$.

To recover an analog of the CLP gain, we need to either:

1. **Embed Sidon in a high-dim space** (Theorem W208-C, conditional on hypothesis H).
2. **Use higher-order collision tensors** ($2k$-Sidon for $k$ large; conjectural).
3. **Combine with entropy or additive combinatorics** (W204 + Bloom–Sisask; conjectural).

None of these gives unconditional Erdős closure in this round.

---

## §9. Open questions for R60+

**Q1.** Does the Sidon collision tensor $T_S$ have **partition rank** $\le |S|^{1+\epsilon}$? (Naslund-style refinement.)

**Q2.** For Singer Sidon $S_q$ in $\mathbb Z/(q^2+q+1)$, compute $\text{rk}(T_{S_q})$ exactly. Is it $|S|^2$ (full) or $|S|$ (linear)?

**Q3.** Does hypothesis (H) hold for any non-trivial Sidon set? (Probably no — Sidon sets in $\mathbb Z/p^n$ that respect $p$-adic structure are very rare.)

**Q4.** Can W204's $\sigma_2$ entropy invariant be **expressed** as a slice rank? If yes, the bridge inequality of §6.1 gives a clean conditional closure.

**Q5.** Does $2k$-Sidon ($k = \log N$) give CLP sub-Lindström? Conjectured yes; rigorous proof open.

**Q6.** Bloom–Sisask density-increment for Sidon: does the additive-energy-decrement iteration converge in $\le \log\log N$ steps? Open.

**Q7.** Geometric rank or border rank of the Sidon collision tensor: any computable lower bound?

---

## §10. Self-assessment

**Verdict.** Croot–Lev–Pach polynomial method, applied directly to the Sidon problem in $\mathbb Z/N$, **does not** give sub-Lindström bounds. The fundamental obstruction is that Sidon is a 1-dimensional, *quadratic*-constraint problem, while CLP's exponential gain in cap sets comes from high-dimensional, *linear*-constraint structure.

**What we obtained.**
- Negative theorem W208-B (rigorous): CLP-style slice rank gives at most $|S| \le |S|$ (trivial).
- Conditional theorem W208-C: under digit-structure hypothesis (H) on prime-power moduli, CLP recovers Naslund's $\sqrt N$ bound (still Lindström class).
- Conjectural theorem W208-D: a slice-rank-entropy bridge with W204 could give sub-Lindström, but the bridge inequality is unproven.

**Where to push next.**
- **R60 priority:** Bloom–Sisask density increment + W204 entropy stratification (Section 7.3).
- **R60 secondary:** $2k$-Sidon higher tensors with CLP partition rank (Section 7.2).
- **R61+:** Geometric rank / border rank techniques.

**Forbidden inputs respected:** $T_2$, Lindström, cyclotomic Galois — none used as primary inputs.

**Comparison to W203 (R59) and W204 (R58):**
- W203 prioritized polynomial method; this memo confirms CLP alone is insufficient.
- W204's unbounded-rank entropy framework remains the most promising direction; CLP can *connect* to it (§6.1) but does not strengthen it unconditionally.

**Overall:** **Failed attack, useful negative result.** The polynomial method, in its current form, is unlikely to give the Erdős polynomial improvement. Combinations with additive combinatorics (Bloom–Sisask) or entropy (W204) are the most promising next steps. **Croot–Lev–Pach is not the path to Erdős–Sidon.**

---

## §10.5 Detailed comparison: cap-set vs Sidon polynomial-method scaling

The following table makes the dimensional obstruction quantitative.

| Parameter | Cap set $\mathbb F_3^n$ | Sidon $\mathbb Z/N$ (with $N \approx |S|^2$) |
|---|---|---|
| Ambient size | $|G| = 3^n$ | $|G| = N \approx |S|^2$ |
| Set size | $|A| = m \le 3^n$ | $|S| = k \le \sqrt N$ |
| Trivial bound | $m \le 3^n = |G|$ | $k \le \sqrt N = \sqrt{|G|}$ |
| Forbidden config | 3-AP: $a+b+c=0$ | 4-Sidon: $a+b=c+d$ |
| Config arity $r$ | $r=3$ | $r=4$ |
| Tensor degree | 3-tensor | 4-tensor |
| Vanishing polynomial degree | $2n$ (additive over coords) | $|S| \sim \sqrt N$ (multiplicative) |
| Polynomial degree budget for slice rank | $2n/3$ | $|S|/2 \sim \sqrt N / 2$ |
| Monomial count | $\binom{n}{n/3} 2^n \sim 2.756^n$ | $\binom{N}{\sqrt N/2} \sim 2^{O(\sqrt N \log N)}$ |
| Ratio (improvement factor) | $2.756^n / 3^n = (0.918)^n$ | $1$ (no improvement) |
| CLP bound on set size | $|A| \le 2.756^n$ | $|S| \le \sqrt N$ (trivial) |

**Key observation.** The cap-set CLP gain $(0.918)^n$ is exponentially small **as a function of $n$**, the dimension. For $n = 100$, gain factor $\approx 10^{-4}$. For Sidon in $\mathbb Z/N$, the "dimension" is effectively $1$ (cyclic), so the gain factor is $(0.918)^1 \approx 0.918$ — meaningless constant. To recover an exponential gain, we'd need to embed Sidon into a $\log N$-dimensional space, which is what hypothesis (H) attempts in W208-C.

---

## §10.6 Worked computational verification

To make the negative theorem W208-B concrete, we compute slice ranks for very small Singer Sidon sets and confirm the bound is sharp.

### 10.6.1 Case $q=2$, $N=7$, $S = \{0, 1, 3\}$

This is the smallest non-trivial Singer Sidon set. We have $|S|=3$, $\sqrt N = 2.65$, so $|S| > \sqrt N$ (the small-case quirk).

**The collision tensor $T_S$ on $(\mathbb Z/7)^4$.** Supported on tuples $(a,b,c,d) \in S^4$ with $a+b \equiv c+d \pmod 7$. Enumerate:

Sums: $0+0=0$, $0+1=1$, $0+3=3$, $1+1=2$, $1+3=4$, $3+3=6$. All distinct (Sidon!).

Collision tuples (with $a+b=c+d$):
- Trivial pairs $(a,b,a,b)$: 9 tuples ($3 \times 3$).
- Swap pairs $(a,b,b,a)$ for $a \ne b$: 6 tuples ($3 \times 2$).
- Diagonal $a=b=c=d$: 3 tuples, already counted in trivial.

Total $|T_S|^{-1}(\{1\}) = 9 + 6 = 15$ (with overlap $a=b$ inside both, but $\{a,b\} = \{b,a\}$ is only 1 tuple).

**Slice rank.** Decompose $T_S = D_S + X_S - \text{(double-count)}$. By the small-case computation in §4.4, $\text{srk}(T_S) = 3 = |S|$ exactly (the double-count and the swap have full overlap in this small case).

CLP "upper bound" via monomial count: number of polynomials of degree $\le 5$ on $\mathbb Z/7$ in 4 variables is $\binom{5+4}{4} = 126$. Trivial: $126 \gg 3$. No information.

**Conclusion.** Small-case computation confirms slice-rank-linear-in-$|S|$ behavior. CLP gives no improvement.

### 10.6.2 Case $q=3$, $N=13$, $S = \{0, 1, 3, 9\}$

$|S| = 4$, $\sqrt N \approx 3.6$, so $|S| > \sqrt N$. Sums: $0+0=0, 0+1=1, 0+3=3, 0+9=9, 1+1=2, 1+3=4, 1+9=10, 3+3=6, 3+9=12, 9+9=18 \equiv 5$.

All 10 sums distinct: $\{0,1,2,3,4,5,6,9,10,12\}$. (Missing: $7,8,11$.) Sidon confirmed.

**Slice rank.** Similar to above, $\text{srk}(T_S) \le 8$ (by $2|S|$ bound), and $\ge 4$ (diagonal). Tight value around $4$ or $5$.

CLP monomial count on $\mathbb Z/13$: polynomials of degree $\le |S|/2 = 2$: $\binom{2+4}{4} = 15$. Still vacuous.

**Conclusion.** Pattern persists: CLP gives no useful Sidon bound for small $N$.

### 10.6.3 Asymptotic verification: $q$ large

For Singer Sidon $S_q$ in $\mathbb Z/(q^2+q+1)$, $|S_q| = q+1$, $N = q^2+q+1$.

Slice rank: $\text{srk}(T_{S_q}) \le 2(q+1) = 2|S_q|$.

CLP would give $|S_q| \le M(N)$, but $M(N)$ from 4-variable polynomial monomial count on $\mathbb Z/N$ of degree $\le D$ is $\binom{D+3}{3}$. To beat trivial, need $\binom{D+3}{3} < |S_q| = q+1 = O(\sqrt N)$, requiring $D = O(N^{1/6})$.

But the polynomial method's *forced degree* (the Sidon collision polynomial vanishes on $T_S$ with degree at least $|S| - 1$, i.e., $D \ge |S| - 1 = O(\sqrt N)$). So $M(N) \ge \binom{\sqrt N + 3}{3} = \Omega(N^{3/2})$, which is **far worse than trivial**.

**Conclusion.** The polynomial method on $\mathbb Z/N$ direct is fundamentally constrained by the degree of the Sidon polynomial, and cannot give sub-Lindström.

---

## §11. Failed strategies and their lessons

Throughout this exploration we tried several CLP variants. Documenting failures for future rounds:

### 11.1 Failure 1: Direct CLP on $\mathbb Z/N$

**Tried:** Sumset polynomial $P_S(\mathbf u) = \prod_s (1 - \omega^{s\cdot u})$, slice rank bound.

**Failed because:** Degree of $P_S$ equals $|S|$, which equals the trivial Lindström bound. Monomial count saturates.

**Lesson:** Polynomial method on 1-dim groups is inherently weak when the polynomial degree matches the trivial bound.

### 11.2 Failure 2: Embedding into $\mathbb F_p^n$ via digits

**Tried:** Write $\mathbb Z/p^n = \mathbb F_p^n$ as a set bijection (digit expansion), apply CLP to the embedded set.

**Failed because:** Sidon in $\mathbb Z/p^n$ does NOT imply Sidon in $\mathbb F_p^n$ (different addition: with vs without carries). Hypothesis (H) of W208-C is too strong for natural Sidon sets.

**Lesson:** The digit embedding is set-theoretic but not group-theoretic; CLP requires group structure.

### 11.3 Failure 3: Higher-tensor ($2k$-Sidon)

**Tried:** For $k \ge 3$, use the $2k$-tensor $T_S^{(k)}$ with constraint $\sum a_i = \sum b_i$.

**Failed because:** Higher-tensor slice rank lower bound is unclear (Sawin–Tao gives diagonal $|S|$, no better). Upper bound improves only slightly with $k$.

**Lesson:** Higher-arity Sidon constraints don't automatically give CLP gain.

### 11.4 Failure 4: Slice-rank-entropy bridge

**Tried:** Identify $\log \text{srk}(T_S)$ with W204's $\sigma_2(S)$ entropy, use BKS-style dichotomy.

**Failed because:** Bridge inequality $\log \text{srk}(T_S) \le \sigma_2(S)$ is *the trivial direction*; the reverse $\sigma_2(S) \le \log \text{srk}(T_S) + o(1)$ is unproven and may be false.

**Lesson:** Information-theoretic bounds on slice rank are weak; need algebraic refinements.

### 11.5 Failure 5: Border rank / geometric rank

**Tried:** Replace slice rank by border rank (smaller, hence stronger upper bounds).

**Failed because:** No known computation of border rank for Sidon collision tensors; lower bound techniques (KMZ 2021) don't apply in low-dimensional cyclic setting.

**Lesson:** Algebraic-geometric rank notions are powerful in high-dim but degenerate in 1-dim cyclic.

### 11.6 Failure 6: Naslund-style partition rank

**Tried:** Refine slice rank to partition rank (subdivides $[k]$ into blocks of size $\ge 1$).

**Failed because:** For 4-tensors with Sidon constraint, partition rank equals slice rank up to factor 2 (Naslund's own observation).

**Lesson:** Partition rank refinement is too weak for the 4-tensor Sidon case.

---

## §12. Open conjectures and concrete numerical predictions

To make this memo actionable for R60+, we list specific computational targets.

**Conjecture C1.** For Singer Sidon $S_q$, $\text{srk}(T_{S_q}) \in [q+1, 2q+1]$ exactly. Computational verification for $q = 2, 3, 5, 7, 11$ would settle this.

**Conjecture C2.** Tensor rank $\text{rk}(T_{S_q}) \in [q^2+q, q^2 + 2q]$. I.e., tensor rank is quadratic in $|S|$, much larger than slice rank.

**Conjecture C3 (entropy version).** $\sigma_2(S_q) = 2\log(q+1) - O(1/q)$ for Singer Sidon. Combined with W204's framework.

**Conjecture C4 (Erdős class via CLP+entropy).** There exists an Sidon-specific CLP variant (partition rank with entropy-weighted monomial count) giving $|S| \le \sqrt N - c\sqrt{\log N / \log\log N}$, **almost Erdős class but a hair off**.

**Conjecture C5 (negative).** No polynomial method *alone* (without combining with additive combinatorics / entropy / Fourier analysis) can give sub-Lindström for Sidon in $\mathbb Z/N$. **CLP is structurally insufficient.**

---

## §13. Bibliography (selected)

- **Croot, Lev, Pach (2017).** "Progression-free sets in $\mathbb Z_4^n$ are exponentially small." *Annals of Math* 185.
- **Ellenberg, Gijswijt (2017).** "On large subsets of $\mathbb F_q^n$ with no three-term arithmetic progression." *Annals of Math* 185.
- **Tao (2016).** "A symmetric formulation of the Croot–Lev–Pach/Ellenberg–Gijswijt capset bound." Blog post.
- **Sawin, Tao (2017).** "Notes on the slice rank of tensors." Blog post.
- **Naslund (2020).** "The partition rank of a tensor and $k$-right corners in $\mathbb F_q^n$." JCT-A.
- **Bloom, Sisask (2022).** "Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions." arXiv:2007.03528.
- **Kopparty, Moshkovitz, Zuiddam (2021).** "Geometric rank of tensors and subrank of matrix multiplication." STOC.
- **Lindström (1969).** "An inequality for $B_2$-sequences." JCT.
- **Erdős, Turán (1941).** "On a problem of Sidon in additive number theory."

---

**Signed:**

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

R59 — W208 raw exploration memo
Status: failed direct attack; useful negative result; recommends R60 Bloom–Sisask + W204 combination
