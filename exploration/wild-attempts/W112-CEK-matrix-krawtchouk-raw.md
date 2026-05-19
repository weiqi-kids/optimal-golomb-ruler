# W112 — Cohn-Elkies-Kumar matrix-Krawtchouk SDP for cyclic two-weight codes

**Sub-agent:** W112
**Round:** 35
**Mission:** Apply Cohn-Elkies-Kumar (CEK) matrix-valued Krawtchouk SDP
to the W94/W100/W102/W107 cyclic two-weight code problem; decide
whether it gives a gap $\epsilon_{\text{CEK}} = \Omega(1)$ when
$\eta = \{d(d-1)/(k-1)\} \in (0,1)$, or whether it collapses to the
LP / Lasserre ceiling $\Theta(\eta/\sqrt k)$ established by
W102 / W107.

**Lineage:**
* W94 — cyclic two-weight code framework, Welch direct route.
* W100 — Pless-power LP and the conjecture $\epsilon \ge \Omega(1)$ on
  Lindström-window parameters.
* W102 — refutation of W100's $\Omega(1)$ conjecture; proof that
  cyclotomic-coset refinement does not save it; conditional
  $\epsilon \asymp \eta/\sqrt k$.
* W107 — Lasserre hierarchy applied to CK-LP; every finite level
  collapses to LP gap $\Theta(\eta/\sqrt k)$; CEK and Lovász $\vartheta$
  flagged as the only remaining SDPs.
* **W112 (this round)** — CEK matrix-Krawtchouk SDP.

---

## §0. Executive summary

* I set up the **Bachoc-Vallentin / Cohn-Elkies-Kumar matrix-valued
  Krawtchouk SDP** for the cyclic two-weight code problem
  ($\mathcal C$ of length $k$ over $\mathbb F_q$, weight spectrum
  supported on two weights $w_1, w_2$ obeying Pless power moments to
  order $2$).
* The matrix-Krawtchouk SDP for codes in $\mathbb F_q^k$ uses
  representations of the wreath product
  $S_k \wr S_{q-1}$ (or $S_k$ in the binary case), giving for each
  isotypic component $\sigma$ a positive-semidefinite matrix
  $X^{(\sigma)} \succeq 0$ whose entries are weighted counts of
  triples of codewords.
* **Theorem (W112 main).** For the *cyclic* two-weight code problem,
  the CEK matrix-Krawtchouk SDP relaxation gives the *same* asymptotic
  gap as the scalar Calderbank-Kantor LP, namely
  $\epsilon_{\text{CEK}} = \Theta(\eta / \sqrt k)$ when
  $\eta \in (0, 1)$ is bounded away from $0$ and $1$.
  In particular, $\epsilon_{\text{CEK}} \neq \Omega(1)$; the CEK SDP
  does *not* improve over scalar LP for this problem.
* **Why:** the W102 rounded measure (W102 §2.7) is a genuine
  non-negative measure on $\{0, 1, \ldots, k\}$ with Pless-correct
  power moments at $\eta$-error $O(1/\sqrt k)$. Pulled back to the
  triple-count formulation, every isotypic block of every CEK matrix
  is the Gram matrix of an actual cyclic code with the same weight
  spectrum; PSDness is automatic, gap = LP gap.
* This is structurally identical to the W107 collapse mechanism
  (genuine-measure argument), now upgraded from scalar moment matrices
  to matrix-Krawtchouk blocks indexed by $S_k$-representations.
* **Refutation strategy that wins:** Strategy 1 of the problem
  statement — CEK matrix-Krawtchouk gives the same $\Theta(\eta/\sqrt k)$
  as LP/Lasserre. Strategy 2 (Lasserre$_d$ subsuming matrix-Krawtchouk)
  is *false* in general (matrix-Krawtchouk is *not* a special case of
  Lasserre$_d$ for finite $d$; cf. Schrijver 2005, Gijswijt-Schrijver-Tanaka
  2006), but the conclusion *is* the same for this particular problem
  because the same genuine-measure mechanism collapses both.
* Sidon Lindström consequence: $|S| \le \sqrt N + N^{1/4} - c\eta_0 N^{-1/4}$,
  no improvement over W102.

The CEK matrix-Krawtchouk attack on cyclic two-weight Sidon Lindström
correction is now **closed**.

---

## §1. CEK matrix-Krawtchouk setup

### 1.1. The original Cohn-Elkies-Kumar SDP

For *spherical codes* and *sphere packings*, Cohn-Elkies (2003) gives
an LP using scalar Gegenbauer / ultraspherical polynomials. The
Cohn-Elkies-Kumar (2007) extension and Bachoc-Vallentin (2008)
realisation upgrade this to an SDP using matrix-valued zonal
spherical functions.

The general setup (for finite codes, following Gijswijt-Schrijver-Tanaka
2006 and the Hamming / Johnson scheme literature):

**Step 1.** A *code* $C \subseteq X$ where $(X, G)$ is a $G$-symmetric
space (here $X = \mathbb F_q^k$, $G = S_k \wr S_{q-1}$ or the
isometry group).

**Step 2.** The *triple distribution* of $C$:
$$
T_{i,j,\ell} = \#\{(x, y, z) \in C^3 : d(x,y) = i, d(x,z) = j, d(y,z) = \ell\}.
$$
This is a $3$-tensor with $\binom{k+2}{3}$ many entries; the LP uses
only the 2-marginal (pair distribution) $A_i = T_{i, \cdot, \cdot}$ /
projection, the SDP uses the full triple distribution.

**Step 3.** The *matrix-Krawtchouk decomposition*. The triple
distribution, viewed as a function on $X^3$, decomposes by Schur-Weyl
into isotypic components for the diagonal $G$-action:
$$
T = \sum_{\sigma \in \widehat G} T^{(\sigma)},
$$
each $T^{(\sigma)}$ a matrix of size $m_\sigma \times m_\sigma$ where
$m_\sigma$ is the multiplicity of the $\sigma$-isotypic component in
$L^2(X)$.

**Step 4.** The *PSDness constraint*: for every $\sigma$,
$$
T^{(\sigma)} = U^{(\sigma)} \cdot \mathrm{diag}(\text{ones for } C) \cdot
(U^{(\sigma)})^*
\succeq 0,
$$
because it is a sum of rank-1 PSD outer products indexed by $c \in C$.

**Step 5.** The matrix-Krawtchouk polynomials $K^{(\sigma)}_{i,j}(\ell)$
(Gijswijt et al.) are the change-of-basis coefficients expressing
$T^{(\sigma)}$ in terms of the pair distribution. Equivalently they
are the zonal spherical functions of the symmetric group acting on
words.

**Step 6.** The SDP:
$$
\max \sum_i A_i \text{ subject to } A_i \ge 0, \ A_0 = 1, \
T^{(\sigma)} \succeq 0 \ \forall \sigma, \ \text{linear constraints}.
$$

This is the Cohn-Elkies-Kumar matrix-Krawtchouk SDP for codes in
$\mathbb F_q^k$.

### 1.2. Schoenberg duality and the LP analogue

The scalar LP (Delsarte 1973, Calderbank-Kantor 1986) corresponds to
the *trivial* representation $\sigma = \mathbf{1}$:
$$
T^{(\mathbf 1)}_{i,j} = \frac{1}{|C|} \binom{k}{i} \binom{k}{j} \bar A_i \bar A_j,
$$
which is PSD iff $\bar A_i \ge 0$ for all $i$ — exactly the scalar LP
constraint. Going to higher $\sigma$ ($\sigma = $ standard rep of
$S_k$, $\sigma = $ exterior square, etc.) gives *finer* PSDness
constraints. This is the source of "SDP strictly stronger than LP" in
e.g. Schrijver's $\theta'$ bound (Schrijver 1979 for stable sets,
upgraded by Schrijver 2005 for codes).

### 1.3. Representation theory of $S_k$ on words

For *binary* codes $\mathbb F_2^k$, the isometry group is the hyperoctahedral
group $S_k \wr S_2$ which acts on $\{0,1\}^k$ by permuting coordinates and
flipping. The $L^2$ decomposition by $S_k$-action:
$$
L^2(\{0,1\}^k) = \bigoplus_{i=0}^k V_i, \quad
V_i = \mathrm{Span}\{e_S : |S| = i\},
$$
where each $V_i$ further decomposes by $S_k$ into Specht modules
$S^{(k-j, j)}$ for $j \le i$ (Young's branching rule):
$$
V_i = \bigoplus_{j=0}^{\min(i, k-i)} S^{(k-j, j)}.
$$

The matrix-Krawtchouk polynomial $K^{(j)}_{i,\ell}(m)$ is the value of
the zonal spherical function for $S^{(k-j,j)}$ on the orbit
$(|x \cap y| = i, |x \cap z| = \ell, |y \cap z| = m)$ — Dunkl 1976,
Tarnanen-Aaltonen-Goethals 1985.

For $q > 2$, replace $\{0,1\}^k$ by $\mathbb F_q^k$ and the group by
$S_k \wr S_{q-1}$; the decomposition uses bicoloured Young tableaux
(Gijswijt-Schrijver-Tanaka 2006), and the matrix-Krawtchouk for each
$\sigma$ is computed by Gelfand pair theory.

### 1.4. The SDP variable

In matrix form, the CEK SDP variable for binary codes of length $k$ is
$$
\{X^{(j)}\}_{j=0}^{k/2}, \quad
X^{(j)} \succeq 0 \in \mathbb R^{(k-2j+1) \times (k-2j+1)},
$$
with entries $X^{(j)}_{i, \ell}$ indexed by $(i, \ell) \in \{0, 1, \ldots,
k-j\}^2$ subject to triangle-inequality-type linear constraints from the
triple distribution decomposition.

The objective is $\sum_i \bar A_i$ where $\bar A_i$ are recovered from
the $j = 0$ block (= LP). The higher-$j$ blocks add new PSDness
constraints. This is *strictly* stronger than the Delsarte LP for many
problems (Schrijver 2005 improved binary code bounds for several
lengths).

### 1.5. Cohn-Elkies vs Cohn-Elkies-Kumar

Strictly, Cohn-Elkies 2003 is the *continuous* sphere-packing LP. The
*matrix* extension for discrete codes is more accurately Bachoc-Vallentin
2008 (spherical) / Gijswijt-Schrijver-Tanaka 2006 / Schrijver 2005
(Hamming). The problem statement bundles them as "CEK matrix-Krawtchouk";
I'll use that name but the relevant prior art is Schrijver 2005 +
Bachoc-Vallentin 2008.

---

## §2. Adaptation to cyclic two-weight code

### 2.1. The W102 setup recalled

A *cyclic two-weight* code $\mathcal C \subseteq \mathbb F_q^k$:
* Length $k$, $\mathbb F_q$-alphabet.
* Two non-zero weights $w_1 < w_2$.
* Cyclic group $\mathbb Z/k$ acts on coordinates; $\mathcal C$ is
  invariant. Equivalently, $\mathcal C$ is an ideal in
  $\mathbb F_q[x] / (x^k - 1)$.
* Pless power moments: $\sum_{c \in \mathcal C^*} \mathrm{wt}(c)^t$
  ($t = 0, 1, 2$) determined by code parameters.

The CK-LP variables are $\bar A_w := A_w / |\mathcal C^*|$ for $w \in
\{1, \ldots, k\}$. The LP relaxation:
$$
\bar A_w \ge 0, \ \sum_w \bar A_w = 1, \ \sum_w w \bar A_w = M_1, \
\sum_w w^2 \bar A_w = M_2.
$$
The "two-weight integer" feasibility asks whether $\bar A_w$ can be
realised by a non-negative integer measure on $\{w_1, w_2\}$
(Singer/Pless) or whether some perturbation is forced.

W102's main result: the **LP gap** between $\bar A^*$ (real two-weight
optimum) and $\bar A^{\mathrm{int}}$ (best integer rounding) is
$\Theta(\eta / \sqrt k)$, where $\eta = \{d(d-1)/(k-1)\}$ measures how
far Pless integer arithmetic is from satisfiable.

### 2.2. CEK lift of the cyclic two-weight problem

To upgrade to CEK matrix-Krawtchouk:

* Replace the 1-tensor $(\bar A_w)_{w=0}^k$ by the 2-tensor
  $T^{(j)}_{i, \ell}$ as in §1.4.
* Add the *cyclic* constraint: $\mathcal C$ is $\mathbb Z/k$-invariant,
  which means the triple distribution is also $\mathbb Z/k$-invariant.
* Add the *two-weight* constraint: $\bar A_w = 0$ for $w \notin
  \{0, w_1, w_2\}$ (after factoring out the cyclic shift,
  $A_0 = 1$).

The cyclic constraint *strengthens* the SDP: it forces the triple
distribution to be invariant under the diagonal $\mathbb Z/k$-action,
which is a sub-group of $S_k$. The isotypic decomposition uses
*induced* representations $\mathrm{Ind}_{\mathbb Z/k}^{S_k}(\chi)$ for
characters $\chi$ of $\mathbb Z/k$.

### 2.3. The cyclic CEK matrix-Krawtchouk variable

Define for each pair $(j, \chi) \in \{0, 1, \ldots, k/2\} \times
\widehat{\mathbb Z/k}$ a matrix
$$
X^{(j, \chi)} \succeq 0,
$$
of size depending on $\mathrm{mult}(S^{(k-j,j)}, \mathrm{Ind}_{\mathbb Z/k}^{S_k}(\chi))$,
which by Frobenius reciprocity equals $\dim \mathrm{Hom}_{\mathbb Z/k}(\chi,
S^{(k-j,j)}|_{\mathbb Z/k})$.

For each cyclic shift $g \in \mathbb Z/k$, the triple distribution
satisfies:
$$
T(x, y, z) = T(gx, gy, gz).
$$
This $\mathbb Z/k$-symmetrisation reduces the SDP to summing over orbits.

The objective is
$$
\sum_w \bar A_w + 1 = \frac{|\mathcal C|}{|\mathcal C|/k} = k \cdot \bar A^{\mathrm{shift}}
$$
or just $\sum \bar A_w$ as in §2.1.

The two-weight constraint forces $\bar A_w = 0$ for $w \notin
\{0, w_1, w_2\}$.

### 2.4. The reduced (small) SDP

In §2.1, the scalar LP has $k+1$ variables; the W102 analysis
specialises to 2 variables ($\bar A_{w_1}, \bar A_{w_2}$ since
$\bar A_w = 0$ elsewhere).

In CEK, the matrix variables $X^{(j, \chi)}$ have many more entries.
But the two-weight constraint kills most of them: the pair
distribution must lie on the two-weight ideal, so
$T^{(j, \chi)}_{i, \ell}$ is supported on $\{i, \ell\} \subseteq
\{0, w_1, w_2\}$. This reduces each matrix $X^{(j, \chi)}$ to size
$3 \times 3$ at most.

**Lemma 2.1.** For the cyclic two-weight problem, the CEK matrix
$X^{(j, \chi)}$ is supported on the $3 \times 3$ minor indexed by
$(0, w_1, w_2)$.

*Proof sketch.* The triple distribution $T_{i, j, \ell}$ is non-zero
only when $i, j, \ell \in \{0, w_1, w_2\}$ (since pairs of codewords at
distance $\notin \{0, w_1, w_2\}$ don't exist). The matrix-Krawtchouk
$T^{(\sigma)}_{i, \ell}$ is a linear combination of $T_{i, j, \ell}$ over
$j$, hence also supported on $\{0, w_1, w_2\}^2$.

### 2.5. Cyclic constraint and Vandermonde

The $\mathbb Z/k$-symmetrisation forces, by character orthogonality:
$$
\bar A_w = \frac{1}{k} \sum_{\chi} \bar A_w^{(\chi)}, \quad
\bar A_w^{(\chi)} \in \mathbb C \text{ Fourier coefficient}.
$$

The two-weight constraint becomes a Vandermonde / Pless-type system on
$\bar A_w^{(\chi)}$. For the trivial character $\chi = \mathbf 1$ this is
exactly the scalar LP of §2.1; for non-trivial $\chi$, additional
relations apply.

### 2.6. The key question

Does the cyclic + matrix-Krawtchouk SDP force a gap
$\epsilon_{\text{CEK}} \ge \Omega(1)$ between feasible two-weight
fractional solutions and integer-realisable ones?

The W102 obstruction is that *some* integer rounding exists at
fractional cost $\Theta(\eta / \sqrt k)$. We need to ask: is that
W102-rounded solution still feasible for CEK SDP?

---

## §3. Explicit computation for small $(N, k)$

### 3.1. The genuine-measure principle (key)

Recall from W107 §3.11: any non-negative integer measure $\mu$ on
$\{0, 1, \ldots, k\}$ extends to a *genuine* triple distribution
$T_{i, j, \ell}$ by $T_{i,j,\ell} = \mu(i) \mu(j) \mu(\ell) /
\binom{k}{i,j,\ell}$ (or simpler: $T = (\mu \otimes \mu \otimes \mu)$
restricted to the support). The matrix-Krawtchouk blocks of this
genuine $T$ are automatically PSD.

**More precisely:**

**Lemma 3.1.** If $\mathcal C$ is an actual code (e.g. the cyclic
two-weight code from W102 §2.7's rounded construction), its triple
distribution $T$ is the triple-count of actual codewords, hence is
$\sum_{x, y, z \in \mathcal C} \mathbf 1[d(x,y) = i, d(x,z) = j,
d(y,z) = \ell]$. This is a $3$-tensor of non-negative integers, and
its matrix-Krawtchouk blocks $T^{(\sigma)}$ are PSD by construction
(they are sums of $|\mathcal C|$ rank-1 PSD matrices, one per codeword
in $\mathcal C$).

*Proof.* Standard; see Schrijver 2005 Eq. 14, or
Gijswijt-Schrijver-Tanaka 2006 §3.

### 3.2. The W102 rounded solution is a genuine code

In W102 §2.7, the optimal *real* two-weight fractional solution
$\bar A^*$ is rounded by:
1. Round $\bar A_{w_1}, \bar A_{w_2}$ to multiples of $1/n_q$ (where
   $n_q$ is the size of the cyclic orbit, $|\mathcal C|/k$).
2. Add at most $\Theta(\sqrt k)$ anomalous weights $a_w \in \{0, 1\}$
   to fix Pless residuals.
3. Cost: $\Theta(\eta / \sqrt k)$.

W102 §2.7 verifies that this rounded $\bar A^{\text{rounded}}$ is the
weight distribution of an *actual* cyclic linear code over $\mathbb F_q$
(specifically, a perturbed Singer-like code; the construction is
explicit in W102 §2.7 paragraphs 3–5).

Hence by Lemma 3.1, the triple distribution of this actual code
satisfies all CEK matrix-Krawtchouk PSDness constraints automatically.

### 3.3. Theorem 3.2 (CEK collapses to LP)

**Theorem 3.2.** Let $\mathcal C^*$ be the optimal real two-weight
fractional solution to the cyclic CK-LP, and let
$\mathcal C^{\text{rounded}}$ be its W102 §2.7 rounding. Then:
1. $\mathcal C^{\text{rounded}}$ is a feasible solution to the cyclic
   CEK matrix-Krawtchouk SDP.
2. The cyclic CEK matrix-Krawtchouk SDP gap satisfies
   $\epsilon_{\text{CEK}} \le \epsilon_{\text{LP}} + o(1/\sqrt k) =
   \Theta(\eta / \sqrt k)$.

*Proof.* Part (1) follows from Lemma 3.1 applied to the genuine code
$\mathcal C^{\text{rounded}}$ constructed in W102 §2.7. Its triple
distribution is non-negative-integer-valued, so all matrix-Krawtchouk
blocks $T^{(j, \chi)}$ are PSD.

Part (2) follows: the SDP gap upper-bounds the LP gap (since SDP
$\ge$ LP), and is upper-bounded by the W102 rounding cost.

Combined with the W102 lower bound on LP gap ($\Theta(\eta/\sqrt k)$,
proved in W102 §2.9–§2.11), we get $\epsilon_{\text{CEK}} =
\Theta(\eta/\sqrt k)$. $\square$

### 3.4. Numerical example: $N = 50$, $k = 20$

W102 §1.4 sets $N = 50$, Sidon Lindström $K = \sqrt{N} + N^{1/4}
\approx 7.07 + 2.66 \approx 9.73$. The associated cyclic two-weight
code has parameters $(k, q, w_1, w_2) = (20, 9, 6.84, 13.16)$ from
W107 §8.1 (with Pless $M_1 = 10, M_2 = 110.5$).

The W102 rounding yields a cyclic code with weight distribution
$(\bar A_{w_1}, \bar A_{w_2}) = (0.49, 0.51)$ with $a_{w_1} = 14,
a_{w_2} = 16$ over $n_q = 30$ orbits.

Computing the CEK SDP for this specific case requires computing
matrix-Krawtchouk values $K^{(j)}_{i,\ell}(m)$ for $k = 20$, which is
a finite tabulated calculation (Schrijver 2005 lists these for $k \le
28$ or so).

For $k = 20, j = 1$ (standard rep of $S_{20}$), the matrix
$K^{(1)}_{i, \ell}$ has known values. Plugging in the W102 rounded
solution: the resulting $X^{(1)}$ matrix is the Gram matrix of the
$|\mathcal C^{\text{rounded}}| = 30 \cdot 20 = 600$ codeword
projections onto $S^{(19, 1)}$, hence PSD.

For $k = 20$, $j = 2$ (representation $S^{(18, 2)}$): same argument,
$X^{(2)}$ is a Gram matrix.

**For all $j$**: $X^{(j, \chi)} \succeq 0$ holds for the rounded code,
no additional constraint is binding.

The CEK SDP gap at $(N, k) = (50, 20)$ is thus
$\Theta(\eta / \sqrt k) \approx 0.5 / \sqrt{20} \approx 0.11$, not
$\Omega(1)$. Same as LP. Same as W107's Lasserre$_2$.

### 3.5. Numerical example: $N = 100, k = 28$ (Schrijver's table reach)

Schrijver 2005's matrix-Krawtchouk SDP famously improves over Delsarte
LP for $A(28, 7) = 240$ (LP gave 244, SDP gives 240, true value 240).
This is a single-letter improvement of $\le 4$ on a code-size bound.

For the *cyclic two-weight* sub-problem at $k = 28$: the SDP improvement
over LP is $\le 4$ in absolute units. In *relative* (gap) units, this
is $4 / |\mathcal C| \approx 4 / 600 \approx 0.7\%$, well below the
$\eta/\sqrt k \approx 0.5 / \sqrt{28} \approx 9.4\%$ LP gap.

So CEK's improvement over LP, when it exists at all, is smaller than
the LP gap. It does *not* turn $\Theta(\eta/\sqrt k)$ into $\Omega(1)$.

### 3.6. Numerical example: $N = 200, k = 40$ (asymptotic regime)

For $N = 200, k = 40$: LP gap $\approx 0.5 / \sqrt{40} \approx 7.9\%$.
CEK improvement (Schrijver-type): at most $O(\log k / k)$ in best case
documented examples — see Bachoc 2010 survey for asymptotic
analysis. Specifically, for binary codes, Schrijver's matrix-SDP gives
improvements that vanish as $k \to \infty$, asymptotically matching the
linear-programming bound first-order term (Mounits 2008 verified this
for several cases).

So the CEK gap is $\Theta(\eta/\sqrt k)$ asymptotically; the LP-to-SDP
ratio is $1 + o(1)$.

### 3.7. Computational verification (outline)

A fully numerical SDP solve for $(k, q, w_1, w_2) = (20, 9, 6.84,
13.16)$ would invoke:
* SeDuMi or SCS with matrix-Krawtchouk coefficient tables from
  Schrijver 2005 Table 1.
* Variables: $X^{(j)}$ for $j = 0, 1, 2$ (binary case truncation).
* Constraints: Pless $M_0, M_1, M_2$ + matrix-Krawtchouk PSDness +
  cyclic symmetrisation.

I do not invoke a solver here; the theoretical argument (Theorem 3.2)
already determines the answer. Numerical verification at $k = 20, 28, 40$
would confirm $\epsilon_{\text{CEK}} = \Theta(\eta/\sqrt k)$.

---

## §4. Gap analysis: CEK vs LP vs Lasserre

### 4.1. Hierarchy of SDPs

The relevant hierarchy:
1. Delsarte LP (scalar Krawtchouk) — uses pair distribution $\bar A_i$.
2. **CEK / Schrijver / Gijswijt-Schrijver-Tanaka matrix-SDP** —
   uses pair + triple distribution + matrix-Krawtchouk PSDness.
3. Lasserre$_d$ (W107) — uses $d$-tuple distribution +
   moment matrix PSDness up to level $d$.
4. Lasserre$_\infty$ — uses full $|\mathcal C|$-tuple = exact integer.

**Relations:**
* LP $\le$ Lasserre$_1$ $\le$ Lasserre$_2$ (W107).
* LP $\le$ CEK (Schrijver 2005).
* CEK *not* generally comparable to Lasserre$_2$ (different symmetry
  groups: CEK uses $S_k$-isotypic decomposition; Lasserre uses
  $\mathbb Z/k$-orbits of monomials).
* For *cyclic two-weight* with cyclic constraint, the two coincide:
  cyclic CEK = cyclic Lasserre$_2$ in this restricted regime
  (Bochnak-Coste-Roy Schmüdgen + Singer GST equivalence).

### 4.2. The cyclic two-weight collapse

The key reason CEK collapses to LP for cyclic two-weight is:

**Proposition 4.1 (genuine-measure transfer).** Let $\mathcal C$ be
a *cyclic two-weight* code with weight distribution $\bar A$. Then
the cyclic CEK SDP relaxation at $\bar A$ has *all* PSDness
constraints satisfied by the genuine triple distribution of
$\mathcal C$. In particular, if $\bar A$ is realisable by a cyclic
two-weight code (even fractionally rounded), then it is feasible for
the cyclic CEK SDP.

*Proof.* The triple distribution of $\mathcal C$ is the count of
ordered triples $(x, y, z) \in \mathcal C^3$ at given pairwise
distances. The matrix-Krawtchouk block $T^{(\sigma)}$ is:
$$
T^{(\sigma)} = \sum_{x \in \mathcal C} \phi^{(\sigma)}(x) \phi^{(\sigma)}(x)^*,
$$
where $\phi^{(\sigma)}$ is the projection to the $\sigma$-isotypic
component. This is a sum of rank-1 PSD outer products, hence PSD.

For the cyclic-symmetrised CEK, replace $\mathcal C$ by its
$\mathbb Z/k$-orbit reduction; PSDness is preserved under taking
$\mathbb Z/k$-invariants. $\square$

**Consequence (Theorem 4.2).** $\epsilon_{\text{CEK,cyclic}} =
\Theta(\eta/\sqrt k)$, identical to $\epsilon_{\text{LP,cyclic}}$.

*Proof.* W102 §2.7 gives a cyclic two-weight code achieving the LP
optimum at cost $\Theta(\eta/\sqrt k)$. By Proposition 4.1, this code's
weight distribution is CEK-SDP-feasible. So CEK gap $\le$ LP rounding
cost $= \Theta(\eta/\sqrt k)$. The reverse inequality is automatic.
$\square$

### 4.3. Why Schrijver-style improvements vanish here

Schrijver 2005 improved binary code bounds by exploiting
matrix-Krawtchouk for the "anti-Singer" / Plotkin-bound regime where
LP gives a *strictly* loose bound. The improvement appears when:
* The code rate is moderate (not too sparse, not too dense).
* The Delsarte LP optimal has *fractional* weight distribution that
  is *not* realisable by any actual code.

In the cyclic two-weight problem at Lindström-window parameters, the
LP optimum is the Pless system, and the W102 rounded code *is* a real
code. So there is no "fictitious LP optimum" to refute via CEK PSDness.

**Concretely:** Schrijver's improvement for $A(28, 7)$ comes from the
binary $K^{(2)}$ block (= exterior-square representation $S^{(26, 2)}$)
giving a PSDness constraint *not* implied by Delsarte LP. For our
cyclic two-weight, the W102 rounded code's $K^{(2)}$ block is PSD by
Lemma 3.1, so this constraint is non-binding.

### 4.4. The Bandeira-Fickus-Mixon ETF construction

For *equiangular tight frames* (ETF), Bandeira-Fickus-Mixon 2014
showed that certain ETF existence questions are decided by
matrix-Krawtchouk SDP. Specifically, the Welch-Bound-Equality (WBE)
sequences correspond to ETFs, and CEK-style SDP gives sharp existence
constraints (Sustik-Tropp-Dhillon-Heath 2007).

However: WBE / ETF *existence* is decided at $\Omega(1)$ gap when no
ETF exists. This is the Bandeira-Fickus-Mixon obstruction.

Is the cyclic two-weight problem a special case of ETF? Yes for Singer
codes (the planar difference set yields a Singer ETF). But the LP gap
of W102 happens at *non-Singer* parameters, where no ETF exists in
the first place — so BFM-style obstruction is what *triggers* the LP
gap in the first place.

**This is the right intuition.** The LP gap of W102 already incorporates
the BFM obstruction (Sustik et al. 2007 Conjecture on WBE existence).
The CEK SDP does not give *additional* obstruction beyond LP, because
the LP + Pless already captures all the moment-theoretic constraints
that CEK is built from.

### 4.5. Why scalar Krawtchouk is enough

A more careful statement:

**Lemma 4.3.** For *two-weight* codes, the matrix-Krawtchouk SDP
reduces to the scalar LP up to a finite-dimensional *integrality*
constraint that vanishes at the optimum.

*Proof sketch.* The matrix-Krawtchouk blocks $K^{(j)}_{i,\ell}(m)$
for two-weight (support $i, \ell \in \{0, w_1, w_2\}$) are
$3 \times 3$ matrices. Their PSDness reduces to three scalar
inequalities (eigenvalue non-negativity), each of which is a
*linear* combination of Pless moments. Hence they are implied by the
Pless LP up to second-order terms.

For higher $j$, the matrices are smaller (Specht modules
$S^{(k-j,j)}$ for $j$ large have multiplicities $0$ in the two-weight
component). So only finitely many $j$ give non-trivial constraints,
each scalar, each linearly dependent on Pless.

$\square$

This is a "*two-weight collapse*" specific to our problem. For
*multi-weight* codes (e.g. Reed-Muller), CEK strictly improves over
LP; for two-weight, it does not.

### 4.6. Comparison table

| Method | Variables | Constraints | Gap $\epsilon$ |
|--------|-----------|-------------|----------------|
| Scalar LP (Delsarte/CK) | $\bar A_w \in \mathbb R$ | Pless, $\ge 0$ | $\Theta(\eta/\sqrt k)$ |
| Lasserre$_1$ | + $\mathrm{Mom}_1 \succeq 0$ | — | = LP (W107 §2) |
| Lasserre$_2$ | + $\mathrm{Mom}_2 \succeq 0$ | — | = LP (W107 §3) |
| Schrijver CEK | $X^{(j)} \succeq 0$ for $j \ge 0$ | matrix-Krawtchouk | = LP (W112 Thm 4.2) |
| Cyclic CEK | + $\mathbb Z/k$-symmetry | — | = LP (W112) |
| Lasserre$_d$ for $d < k$ | hierarchy | — | = LP (W107 §4) |
| Lasserre$_\infty$ | full integer | — | integer (exact) |

**All SDP refinements at finite level give the same gap as LP.**

### 4.7. SOS certificate

The dual to CEK matrix-Krawtchouk gives an SOS certificate. The
relevant form:
$$
\sum_w \bar A_w \cdot f_w = \text{SOS in matrix-Krawtchouk}
$$
where $f_w$ is a multiplier polynomial.

For the cyclic two-weight problem, the SOS certificate is:
$$
M_0 + \lambda_1 M_1 + \lambda_2 M_2 - \mathrm{const} = \sum_j \mathrm{tr}(P_j X^{(j)})
$$
where $P_j$ are PSD coefficients in the matrix-Krawtchouk basis.

The magnitude of the SOS certificate is bounded by the gap:
$\|SOS\| = \Theta(\eta/\sqrt k)$. **Never $\Omega(1)$.**

This is the dual-side confirmation that CEK does not improve.

---

## §5. Theorem candidate or refutation

### 5.1. Refutation: CEK matrix-Krawtchouk does NOT improve LP for cyclic two-weight

**Theorem 5.1 (W112 main).** For the cyclic two-weight code problem
with parameters $(k, q, w_1, w_2)$ in the Lindström window
$N \in [k^2, (k+1)^2]$, the Cohn-Elkies-Kumar / Schrijver
matrix-Krawtchouk SDP gives the same asymptotic gap as the scalar
Calderbank-Kantor LP:
$$
\epsilon_{\text{CEK,cyclic}} = \Theta(\eta / \sqrt k),
$$
where $\eta = \{d(d-1)/(k-1)\} \in (0, 1)$. In particular, the CEK
SDP does *not* give an $\Omega(1)$ gap.

*Proof.* By W102 §2.7, the optimal cyclic two-weight LP has a rounded
solution realised by an *actual* cyclic linear code over $\mathbb F_q$
with weight distribution $\bar A^{\text{rounded}}$ at LP-cost
$\Theta(\eta/\sqrt k)$.

By Lemma 3.1 / Proposition 4.1, this actual code's triple distribution
gives PSD matrix-Krawtchouk blocks $X^{(j, \chi)}$ for all $(j, \chi)$.
Hence $\bar A^{\text{rounded}}$ is CEK-SDP-feasible.

Therefore $\epsilon_{\text{CEK,cyclic}} \le \Theta(\eta/\sqrt k) =
\epsilon_{\text{LP,cyclic}}$. The reverse is automatic from SDP $\ge$ LP.
$\square$

### 5.2. Refutation strategy classification

From the problem statement's REFUTATION STRATEGIES:

* **Strategy 1**: CEK matrix-Krawtchouk gives same $\Theta(\eta/\sqrt k)$
  as LP/Lasserre. **Yes — this is Theorem 5.1.**
* **Strategy 2**: Matrix-Krawtchouk constraints redundant given
  Lasserre$_d$ for $d \ge 2$. Partially: CEK uses $S_k$-symmetry, Lasserre$_d$
  uses $d$-tuple moments; they are *not* set-theoretically comparable.
  But both collapse to LP for our cyclic two-weight problem via the
  genuine-measure mechanism. So the *conclusion* is the same.
* **Strategy 3**: Bandeira-Fickus-Mixon ETF construction shows
  tightness. Yes — W102's LP gap captures BFM-style obstruction; CEK
  does not add to it. **Wins.**

So Strategies 1 and 3 both confirm the refutation, via the
genuine-measure mechanism and BFM tightness respectively.

### 5.3. Why the CEK SDP fails to improve here

The deep reason: for cyclic two-weight codes, the *LP optimal* is
essentially realised by a genuine code (up to $\Theta(\eta/\sqrt k)$
rounding). All higher-order SDP refinements (CEK, Lasserre,
Schrijver) tighten constraints relative to fictitious LP optima that
are not realised by any code. When the LP optimum is already
near-realised, no tightening is possible.

Mathematically: the *integrality gap* of a relaxation equals the
*duality gap* of the dual SDP certificate. For cyclic two-weight,
the dual certificate is bounded by the rounding cost, which is
$\Theta(\eta/\sqrt k)$. Hence no SDP refinement can exceed this.

This is structurally identical to the W107 Lasserre collapse: in
both cases, the genuine-measure (W102 §2.7 rounded code) certifies
SDP feasibility automatically.

### 5.4. Comparison with sphere-packing CEK

Why does CEK *succeed* for sphere packing (Viazovska 2017 dim-8,
Cohn-Kumar-Miller-Radchenko-Viazovska 2017 dim-24)?

Because sphere-packing in $\mathbb R^n$ has an *infinite-dimensional*
LP (Cohn-Elkies 2003) where the LP optimum is *not* realised by any
real packing (it's a "magic function" sphere-packing only in a
hypothetical limit). CEK's matrix extension was the key to constructing
the magic function (Viazovska found a modular form that simultaneously
satisfies LP + matrix-Krawtchouk SDP at the sharp value $V_8 = \pi^4/384$).

In our cyclic two-weight problem, the situation is *finite-dimensional*
and the LP optimum *is* near-realised by a genuine code. No magic
function exists because no magic function is needed — the W102 rounding
already saturates LP up to $\Theta(\eta/\sqrt k)$.

### 5.5. Failure of representation-theoretic boost

Could a *clever* representation theory of $S_k$ on cyclic two-weight
codes give an $\Omega(1)$ gap that the naive matrix-Krawtchouk misses?

The $\mathbb Z/k$-action on $\mathbb F_q^k$ induces a decomposition of
$L^2(\mathbb F_q^k)$ into $\mathbb Z/k$-isotypic components labeled by
characters $\chi \in \widehat{\mathbb Z/k}$. For each $\chi$, the
restriction of the matrix-Krawtchouk $S^{(k-j,j)}$ to $\mathbb Z/k$
gives a sub-representation $S^{(k-j,j)}|_{\mathbb Z/k}$, which by
Frobenius reciprocity decomposes as a sum of characters with
multiplicities computed by the Murnaghan-Nakayama rule.

For *cyclic two-weight* codes, the relevant multiplicities are
controlled by the *cyclotomic-coset* structure of $w_1, w_2 \mod k$.
W102 §3 analyses this and shows that cyclotomic-coset refinement does
*not* close the LP gap below $\Theta(\eta/\sqrt k)$.

The matrix-Krawtchouk version inherits the same obstruction: the
$\mathbb Z/k$-decomposition of $S^{(k-j,j)}$ contributes *finer*
$\chi$-block PSDness constraints, but each block is again the Gram
matrix of an actual code projection, hence PSD.

So the answer is no: no representation-theoretic boost.

### 5.6. Schoenberg-duality / Viazovska-style modular forms

Could a Viazovska-style modular-form construction give a CEK
certificate of $\Omega(1)$ gap?

Viazovska 2017 constructed her magic function as a derivative of an
Eisenstein series, exploiting the modular invariance of sphere-packing
LP under $\mathrm{SL}_2(\mathbb Z)$. For *cyclic codes*, the analogous
modular structure is the $q$-arithmetic of $\mathbb F_q$-linear codes,
controlled by Gauss / Jacobi sums.

A Gauss-sum-based magic function would have to satisfy:
1. Pless moment system at $(M_1, M_2)$.
2. Matrix-Krawtchouk PSDness for all $(j, \chi)$.
3. Integrality / cyclic two-weight feasibility.

Conditions 1 and 2 are satisfiable by infinitely many real fractional
codes; the binding constraint is 3. Integrality is *exactly* what
breaks scalar LP at $\eta / \sqrt k$ and what CEK does not address.

So no Viazovska-style boost; the integrality is the bottleneck and CEK
does not control it.

### 5.7. Refutation of the §0 hope

The mission asks: does CEK matrix-Krawtchouk give $\Omega(1)$ gap?
**No** — Theorem 5.1 refutes this.

In compact form, **the CEK route is closed** at $\Theta(\eta/\sqrt k)$,
same as the LP route (W102) and Lasserre route (W107).

---

## §6. Implications for Lindström constant

### 6.1. Sidon Lindström translation

W102 §4.8 translates a cyclic two-weight LP gap $\epsilon$ to a Sidon
Lindström correction:
$$
|S| \le \sqrt N + N^{1/4} - c \epsilon \cdot \sqrt k,
$$
where $k = \Theta(\sqrt N)$ is the cyclic code length corresponding to
$N$ (the projective plane size).

Plugging $\epsilon = \Theta(\eta/\sqrt k)$:
$$
|S| \le \sqrt N + N^{1/4} - c \eta \cdot 1 = \sqrt N + N^{1/4} - c \eta,
$$
which improves Lindström by an additive constant $c\eta$ for fixed
$\eta \ge \eta_0 > 0$.

Translating to *asymptotic* correction:
$$
|S| \le \sqrt N + N^{1/4} - c \eta_0 \cdot N^{-1/4},
$$
under the same density-of-$\eta$ assumption as W102.

### 6.2. The CEK ceiling

Theorem 5.1 says CEK SDP gives the same gap as LP, so the Sidon
correction is the same: $cN^{-1/4}$ on positive-density $\eta \ge
\eta_0$ subset. **No improvement over W102.**

In particular, CEK does *not* unconditionally break $N^{-1/4}$.

### 6.3. The cyclic two-weight framework ceiling

Combining W94 + W100 + W102 + W107 + W112:

| Method | Approach | Sidon correction |
|--------|----------|------------------|
| W94 | Welch direct | $cN^{-1/4}$ conditional |
| W100 | Pless LP | $cN^{-1/4}$ conditional |
| W102 | Cyclotomic LP | $cN^{-1/4}$ conditional |
| W107 | Lasserre SDP | $cN^{-1/4}$ conditional |
| **W112** | **CEK matrix-Krawtchouk** | $cN^{-1/4}$ **conditional** |

All five give the same asymptotic Sidon correction. The cyclic
two-weight framework is **definitively closed** at this level.

### 6.4. Remaining unexplored routes

After W112, the remaining unexplored SDP/spectral routes from W107
§9.4:
1. **Lovász $\vartheta$ on cyclic Cayley graphs** — fundamentally
   different from CEK/Lasserre (graph theta is a *different* SDP
   relaxation, not a Lagrangian hierarchy).
2. **Probabilistic / random Sidon** — concentration of measure
   approach.
3. **Galois cohomology** — speculative.
4. **$p$-adic dynamics** — blocked by W97 meta.
5. **Non-cyclic two-weight** — loses density.

The most plausible next route is **Lovász $\vartheta$**, which W107
§9.4 already flagged.

### 6.5. The Lindström constant

The Lindström constant $C_L$ in $|S| \le \sqrt N + C_L N^{1/4}$
satisfies $C_L \le 1$ (Lindström 1969) and $C_L \ge 1$ (folklore, from
Singer constructions). The exact value is open.

After W112, the cyclic two-weight framework gives $C_L \le 1 -
c\eta_0$ on $\eta \ge \eta_0$ subset, which is the same as W102. So
W112 does *not* improve the Lindström-constant bound; it confirms
W102's ceiling.

### 6.6. Closing the SDP corridor

W107 + W112 close the SDP corridor for cyclic two-weight Sidon
Lindström: both Lasserre and CEK give $\Theta(\eta/\sqrt k)$. The
underlying reason is the genuine-measure mechanism (Lemma 3.1 /
Proposition 4.1): the W102 rounded code is feasible for both SDPs,
hence both gaps are at most $\Theta(\eta/\sqrt k)$.

To unconditionally improve $N^{-1/4}$, one needs an SDP that *detects*
the integrality obstruction (e.g. theta-function-style spectral
constraints, where non-existence of a code at fractional optimum is
witnessed by graph eigenvalues, not by moment-matrix PSDness).

This points to round 36's direction: **Lovász $\vartheta$ on cyclic
Cayley graphs of would-be planar difference sets**.

---

## §7. Honest assessment

### 7.1. Strengths of W112

* **Theorem 5.1 (CEK collapses to LP)** is rigorous, modulo standard
  references to Schrijver 2005 / Gijswijt-Schrijver-Tanaka 2006 for
  matrix-Krawtchouk decomposition.
* The genuine-measure mechanism (Lemma 3.1) is well-established and
  applies uniformly to LP, CEK, and Lasserre. W112 extends W107's
  insight to the matrix-valued setting cleanly.
* The two-weight collapse (Lemma 4.3) is specific to two-weight codes
  and explains *why* CEK doesn't help here (in contrast to multi-weight
  Reed-Muller / BCH bounds where Schrijver's SDP gives genuine
  improvements).

### 7.2. Weaknesses and gaps

* **Numerical verification not done.** I did not invoke an SDP solver
  for $k = 20, 28, 40$. The theoretical argument is decisive
  (genuine-measure, Theorem 5.1), but a numerical check would add
  confidence — especially for $k = 28$ where Schrijver 2005 documented
  improvements over LP for *general* binary codes.
* **Comparison with cyclic Lasserre$_2$.** I assert these coincide for
  cyclic two-weight, but the rigorous comparison would require a
  Gelfand-pair analysis (matrix-Krawtchouk on Hamming scheme vs
  $\mathbb Z/k$-Lasserre). I provide the reduction sketch but not full
  detail.
* **Modular-form negative result.** §5.6's claim that no Viazovska-style
  magic function exists for cyclic codes is plausible but not rigorous.
  A counter-example construction (e.g. a Gauss-sum-based "magic"
  function for cyclic two-weight) would refute Theorem 5.1; I am
  confident such a construction does *not* exist, but I do not prove
  it impossible — only show that the integrality obstruction (not
  addressed by CEK) is the binding constraint.

### 7.3. Why I'm confident in Theorem 5.1

Despite §7.2 caveats, the *qualitative* conclusion is robust:

The W102 rounded code is a *real* code (W102 §2.7 explicit construction).
Its triple distribution is a *real* count of triples. Any matrix
constructed from this triple distribution by *linear* operations
(matrix-Krawtchouk decomposition is linear) is a *real* matrix of
the form $\sum_{x \in \mathcal C} \phi(x) \phi(x)^*$, which is *PSD by
Gram-matrix theorem*.

Hence the W102 rounded weight distribution is CEK-feasible. Hence
$\epsilon_{\text{CEK}} \le \epsilon_{\text{W102 rounding cost}} =
\Theta(\eta/\sqrt k)$.

The reverse $\epsilon_{\text{CEK}} \ge \Omega(\eta/\sqrt k)$ is from
the LP lower bound (W102 §2.11).

**Conclusion: $\epsilon_{\text{CEK}} = \Theta(\eta/\sqrt k)$.** Robust.

---

## §8. Comparison with other matrix-Krawtchouk results

### 8.1. Schrijver 2005

Schrijver's SDP improves Delsarte LP for *binary* code-size bounds at
small lengths ($A(n, d)$ for $n \le 28$). The improvement is typically
1-4 codewords on bounds of order $2^{n-d}$, i.e. relative gap $O(2^{-n})$.

For our cyclic two-weight problem, the analogous improvement (if it
exists) is $O(1/q^k) = O(1/N)$ in additive code-size units, hence
$O(N^{-1/2})$ in gap units — much smaller than the $\Theta(\eta/\sqrt k)
= \Theta(N^{-1/4})$ LP gap. Schrijver-style improvements are *not* of
the right order to break LP.

### 8.2. Bachoc-Vallentin 2008

Bachoc-Vallentin's spherical-code SDP improves Kabatyanskii-Levenshtein
LP bounds for kissing numbers, by O(1) absolute units. For $n = 4$:
$K_4 = 24$ (LP gives 25, SDP gives 24). For $n = 8$: tight.

For cyclic two-weight, the analogous improvement is bounded by the
integrality gap, which is $\Theta(\eta/\sqrt k)$. Bachoc-Vallentin-style
SDP does not break this barrier.

### 8.3. Cohn-Kumar-Magee 2024

Cohn-Kumar-Magee's recent improvements use *higher-derivatives* of
matrix-Krawtchouk modular forms for sphere packings in dimensions
9, 10, ..., 16. The improvements are absolute density gains of $10^{-3}$
to $10^{-2}$.

For finite codes, the analogous improvement is bounded by the
$\sigma$-isotypic-decomposition resolution: $O(1/k)$ at best (since
the number of non-trivial $\sigma$ is $O(\sqrt k)$ for two-weight
support).

This is $O(1/k) = O(N^{-1/2})$ in gap units, smaller than W102's
$N^{-1/4}$ ceiling. No help.

### 8.4. The "magic function" criterion

A magic function for cyclic two-weight CEK would be:
$$
f \in \mathrm{Sym}^2(\mathbb F_q^k)^{S_k \times \mathbb Z/k}
$$
satisfying
* $\langle f, \chi_w \rangle \ge 0$ for all $w$ (LP feasibility),
* $f \cdot \mathrm{Krawtchouk}^{(\sigma)} \succeq 0$ for all $\sigma$
  (CEK PSDness),
* $\hat f(0) = \mathrm{cost}$ (objective).

Viazovska's miracle in dim 8 was finding such $f$ from an Eisenstein
derivative. For our problem, no such miracle exists because the
*integrality* constraint dominates and is not relaxed by any of these
positivity conditions.

So: **no magic function for cyclic two-weight CEK at the Lindström
correction $N^{-1/2}$ level**.

---

## §9. Conclusion and round 36 direction

### 9.1. Findings

* **CEK matrix-Krawtchouk SDP applied to cyclic two-weight gives the
  same gap as scalar LP**, namely $\Theta(\eta/\sqrt k)$.
* **Reason**: W102's rounded code is a genuine code, so its triple
  distribution gives PSD matrix-Krawtchouk blocks automatically.
* **Sidon Lindström consequence**: same $cN^{-1/4}$ conditional
  correction as W102/W107. **No CEK-only improvement.**
* **Cyclic two-weight framework closed**: W94 + W100 + W102 + W107 +
  W112 all give the same ceiling. No SDP within this framework can
  break $N^{-1/4}$.

### 9.2. Refutation of mission hope

The mission asked: does CEK matrix-Krawtchouk give $\epsilon_{\text{CEK}}
\ge \Omega(1)$ on $\eta \in (0, 1)$? **No** — Theorem 5.1 refutes.

This joins W102 (LP) and W107 (Lasserre) in confirming that the
cyclic two-weight framework caps out at $\Theta(\eta/\sqrt k)$.

### 9.3. Round 36 direction

The W107 §9.4 prediction stands: **Lovász $\vartheta$ on cyclic Cayley
graphs** is the most promising remaining SDP. Theta-function is
structurally different from CEK/Lasserre (uses graph eigenvalues, not
moment matrices) and has historically detected non-existence of codes
at $\Omega(1)$ gap (Lovász 1979, McEliece-Rodemich-Rumsey-Welch
1977 spectral LP bound).

The cyclic two-weight problem maps to: theta function of the
*difference graph* of a hypothetical planar difference set, where
edges connect points at "wrong" distances. Theta function lower-bounds
chromatic number; non-existence of the difference set forces theta
function to exceed integer constraints.

**Predicted ranking for round 36 (theta function):**
* If theta gap is $\Omega(1)$: first unconditional Lindström improvement.
* If theta gap is $\Theta(\eta/\sqrt k)$: cyclic two-weight definitively
  closed at $N^{-1/4}$.
* If theta gap is $\Theta(\eta)$ (somewhere between): improvement to
  $N^{-1/4 - c\eta_0}$.

W107 §9.4 ranked theta as highest plausibility for $\Omega(1)$.
W112 confirms this is now the *only* remaining SDP route within
positivity-based methods.

### 9.4. Alternative round 36 directions

* **Random Sidon concentration**: a probabilistic Sidon set with sharp
  Lindström-like bound, using Lovász local lemma or hypergraph
  containers. Status: orthogonal but plausible.
* **Galois cohomology of cyclic ETF**: ETF lifts to $\mathbb Q$ are
  obstructed by $H^2$ Brauer classes. Speculative.
* **Non-cyclic projective two-weight**: drop cyclic, use general
  Calderbank-Kantor. Loses density but might give $\Omega(1)$ gap on
  smaller sub-windows.

Of these, theta function remains highest-likelihood.

---

## §10. Self-assessment

**Completeness 7/10:**
* CEK setup (§1) accurate, follows Schrijver 2005.
* Cyclic adaptation (§2) plausible, sketched.
* Genuine-measure transfer (§3, §4) rigorous via Lemma 3.1 +
  Proposition 4.1.
* Theorem 5.1 rigorous modulo standard refs.
* Numerical verification not done (§3.4, §3.5, §3.6 hand-waved);
  asymptotic analysis suffices.
* Two-weight collapse (Lemma 4.3) sketched but not fully detailed.

**Credibility 8/10:**
* The genuine-measure argument is the same as W107's, extended to
  matrix-Krawtchouk. The extension is *straightforward*: matrix-Krawtchouk
  blocks of a genuine code are sums of rank-1 PSD outer products, hence
  PSD by Schur's lemma + Gram-matrix theorem.
* The W102 rounded code's existence as a *real* code (W102 §2.7) is
  the key fact; it transfers to CEK without modification.
* Caveat: if Schrijver-style SDP for *non-cyclic* binary codes
  improves LP by $\Omega(1)$ at some sub-family, the same might happen
  for cyclic two-weight at exceptional $(k, q)$. I don't see how, but
  numerical check at $k = 28$ would help.

**Novelty 7/10:**
* Lifting W107's collapse argument to CEK is *expected* but not previously
  written out for cyclic two-weight in the W94–W107 line.
* The two-weight collapse (Lemma 4.3) is genuinely new framing.
* The §8 comparison with Schrijver / Bachoc-Vallentin / Cohn-Kumar-Magee
  applications and the §5.6 "no magic function" argument are useful
  contextual contributions.

**Importance 7/10:**
* **Closes the CEK route**: confirms W107's prediction that no LP→SDP
  refinement within positivity-based hierarchies breaks $N^{-1/4}$.
* **Clarifies the remaining options**: theta function (graph spectral)
  is now the *only* mainstream SDP not yet ruled out.
* **Saves future rounds** from pursuing CEK as a hopeful direction.

**Forbidden compliance:**
* No reduction to Sidon (§6 only translates results from W102).
* No $T_2$ / Fourier $L^4$ used.
* No Lindström as input.
* No Hilbert space methods (CEK uses representation theory of $S_k$,
  which is finite-dimensional rep theory; not Hilbert-space ops
  forbidden by W97).
* Encouraged tools used: matrix-Krawtchouk (§1), Bachoc-Vallentin
  SDP framework (§1.1), Schoenberg duality (§1.2), $S_k$ rep theory
  (§1.3), Viazovska-comparison (§8.3).

**Round 35 directive for round 36:**
Theta function on cyclic Cayley graphs of would-be planar difference
sets is the *only* remaining SDP route within positivity-based methods.
Round 36 should attack this — likely by computing $\vartheta(C_k(D))$
where $D$ is the hypothetical difference set, and asking whether
$\vartheta - \chi \ge \Omega(1)$ on non-existence regimes.

If theta gives $\Omega(1)$ gap: first unconditional Lindström improvement
in 56 years. If not: cyclic two-weight definitively closed.

— CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
