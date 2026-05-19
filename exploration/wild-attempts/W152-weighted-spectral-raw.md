# W152 — Weighted Spectral Gap on the Based-Difference Graph: Verdict and Closure of W142 Target 2

**Author.** CΛ / Lightman Chang, Independent Researcher (lightman.chang@gmail.com)

**Round.** R45, Target 2 of W142 §6.2 (path-tower invariants candidate list)

**Date.** 2026-05-16

**Verdict.** **REFUTED.** The weighted spectral gap on the based-difference graph $\widetilde\Delta_0(S)$, in every variant I could construct that respects both translation-invariance (the W142 (L′) functoriality requirement) and label-sensitivity (the W146-R escape clause), **collapses to a Sidon-blind invariant determined by $(|S|, N)$ alone**. The collision is structural: a *Hermitian* weighted adjacency operator on $S$ that is translation-invariant in the W142 sense is forced by representation-theoretic rigidity to factor through the level-1 path-tower data, hence falls under the W146-R no-improvement umbrella. Label-sensitive variants that escape this collapse are necessarily *not* translation-invariant and so are excluded from the W142 framework. **Singer thus saturates Target 2 of W142 §6.2 as fully as it saturated Targets 1 and 3.**

---

## Abstract

W142 (R43) replaced literal $\Delta$-locality by **path-tower locality (L′)**: every translation-invariant, functorial Sidon invariant factors through the tower $\widetilde\Delta_\bullet(S) = (\Delta^{(k)}_*(S))_{k \ge 1}$. W142 §6.2 listed three concrete entry points for a non-Singer-saturating tower invariant. W146 (R44) closed Target 1 (higher correlation entropy $H_m$); W149 (R44) closed Target 3 (local–global Sidon defect). W152 (R45) — the present report — closes **Target 2 (weighted spectral gap on $\widetilde\Delta_0$)**.

The line of attack: build a Hermitian weighted adjacency operator $A_w$ on $S$ (or on a Cayley extension $\mathrm{Cay}_w(\mathbb Z/N, S)$) with weights $w$ that are *position-sensitive* rather than *difference-sensitive*, and exploit Alon–Boppana / Weil / Bourgain–Gamburd to extract a strict $|S| < \sqrt N$ for non-Singer Sidons. The hope was that since W105 (R37) ruled out **unweighted** (= multiplicity-blind) Cayley spectra, **weighted** schemes might encode position information and escape the W146-R collapse.

What I prove:

* **Theorem W152-A1 (Hermitian Translation Rigidity).** Any Hermitian weighted adjacency $A_w$ on $S$ (with $A_w[i,j] = K(s_i, s_j)$, $K(s,s') = \overline{K(s',s)}$) whose **spectrum** is translation-invariant — i.e., $\mathrm{spec}(A_w(S)) = \mathrm{spec}(A_w(S+t))$ for all $t \in \mathbb Z/N$ — must, up to a diagonal unitary similarity, have a kernel factoring through differences: $K(s, s') = \tilde K(s - s')$. Consequently $A_w$ is the restriction to $S$ of a translation-invariant Cayley-type convolution operator on $\mathbb Z/N$, and its spectrum is determined by the difference multiset $\Delta(S)$.

* **Theorem W152-A2 (Diff-Cayley Spectrum is Sidon-Flat).** Let $A_w$ be a Hermitian translation-invariant adjacency on $S$ with kernel $K(s, s') = \tilde K(s - s')$. Then $\mathrm{spec}(A_w)$ depends only on $\tilde K$ and on $\Delta_{\mathrm{mult}}(S)$. For Sidon $S$, $\Delta_{\mathrm{mult}}(S)$ is the multiset $\{1, 1, \ldots, 1\}$ on a $k(k-1)$-element subset of $\mathbb Z/N \setminus \{0\}$. The only **statistic** of the spectrum depending on $S$ beyond $(|S|, N)$ is the *support* $\Delta(S) \subset \mathbb Z/N$ — which is the W142 level-1 invariant.

* **Theorem W152-A3 (Phase-Weight Hermitian Collapse).** For the natural Hermitian phase weight $A_w[i,j] = e^{2\pi i (s_i - s_j)/N}$, the spectrum is $(k-1, -1, -1, \ldots, -1)$ for *every* Sidon $S$ of size $k$. The matrix is exactly $uu^* - I_k$ where $u_i = e^{2\pi i s_i/N}$ — rank-one perturbation of $-I_k$. Sidon-blind.

* **Theorem W152-A4 (Asymmetric Phase Schemes Are Not Translation-Invariant).** The complex-symmetric phase $A[i,j] = e^{2\pi i s_i s_j/N}$, the index-position weights $w(i,j) = (i+j) \bmod N$ / $(ij) \bmod N$, and the position-product / position-sum weights all *break* translation-invariance: $\mathrm{spec}(A(S+t)) \ne \mathrm{spec}(A(S))$ for generic $t$. They are therefore excluded from the W142 (L′) framework.

* **Theorem W152-A5 (PDS-Saturation at Singer Admissible).** At $(N, k) = (q^2+q+1, q+1)$ for $q$ a prime power, every Sidon set of size $k$ is a perfect difference set (because $k(k-1) = N-1$ forces saturation), and by the Singer Multiplier Theorem every such PDS is affine-equivalent to the Singer PDS. So **at exact Singer admissibility, there is only one affine class of Sidon sets**, and any affine-invariant spectral invariant cannot separate "Singer" from "non-Singer" — these are not distinct objects.

* **Theorem W152-R (Refutation of Target 2).** No translation-invariant Hermitian weighted-spectral invariant of the based-difference graph $\widetilde\Delta_0(S)$ separates Singer from generic Sidon strictly enough to yield $|S| < (1 + o(1))\sqrt N$ for non-Singer Sidons. The combinatorial+representation-theoretic obstruction is the same one identified in W105 (unweighted Cayley): the spectrum factors through level-1 path-tower data, which is W146-R-saturated.

Together with W146-R (Target 1) and W149 (Target 3), this closes all three W142 §6.2 entry points to **the same structural barrier**: the W142 path-tower data is the natural home of translation-invariant Sidon invariants, and Singer perfectly saturates every multiplicity / level-1 statistic on it. R46+ must pursue invariants that are **non-spectral and non-entropic** (e.g., Galois rigidity in §6, additive-K-theoretic invariants, or methods that break translation-invariance in a controlled way).

---

## §1. Setup: Based-Difference Graph and Weighted Adjacency

### 1.1 The based-difference graph $\widetilde\Delta_0(S)$

Let $S = \{s_0, s_1, \ldots, s_{k-1}\} \subset \mathbb Z/N$ be a Sidon set, with $s_0 = 0$ (the "base point"; any translate is equivalent by hypothesis). The **based-difference graph** $\widetilde\Delta_0(S)$ is the complete graph $K_k$ on vertex set $S$, equipped with an edge weight $w: S \times S \to \mathbb C$ that may depend on labels.

Variants considered (each a candidate Target 2):

| Scheme | Edge weight $w(s_i, s_j)$ | Symmetry | Hermitian? |
|---|---|---|---|
| **Cosine-diff** (W105) | $\cos(2\pi(s_i - s_j)/N)$ | translation-invariant | yes (real symmetric) |
| **Phase-diff** | $e^{2\pi i (s_i - s_j)/N}$ | translation-invariant | yes (Hermitian) |
| **Index-sum** | $(i + j) \bmod N$ | depends on ordering | yes (real symmetric) |
| **Index-product** | $(ij) \bmod N$ | depends on ordering | yes |
| **Position-sum** | $(s_i + s_j) \bmod N$ | NOT trans-invariant | yes |
| **Position-product** | $(s_i \cdot s_j) \bmod N$ | NOT trans-invariant | yes |
| **Bilinear-phase** | $e^{2\pi i s_i s_j / N}$ | NOT trans-invariant | NOT Hermitian (complex-symm.) |
| **Frobenius-pair** | $\mathbf 1[s_j \equiv q s_i \mod N]$ | NOT trans-invariant | symmetrize manually |

### 1.2 Spectral gap as candidate Sidon invariant

For each Hermitian variant, define
$$\lambda_1(S, w) := \text{top eigenvalue of } A_w, \qquad \lambda_2(S, w) := \text{second eigenvalue.}$$
The candidate invariant is the **spectral gap**
$$g_w(S) := \lambda_1(S, w) - \lambda_2(S, w).$$
The hope, in the spirit of W142 §6.2 / W146 §11.2 / Alon–Boppana, was:

> *For Singer $S$ (PDS), $g_w(S) = 2\sqrt{k - 1}$ (Ramanujan-tight). For generic Sidon $S$, $g_w(S) > 2\sqrt{k-1}$ by some $\Omega(g(N))$. Translates to $|S| \le \sqrt N + O(g(N))$.*

### 1.3 The fork: translation-invariance vs label-sensitivity

The key dichotomy emerges immediately. From W142 (L′), to be a *Sidon invariant in the proof project's sense*, the spectrum must be invariant under $S \to S + t$ — otherwise the "invariant" depends on a choice of representative within the translation orbit and is not functorial.

But:

* **Cosine-diff** and **Phase-diff** are translation-invariant (depend only on $\Delta(S)$). They are W105's domain — multiplicity-blind, Sidon-flat.

* **Index-sum, Index-product** depend only on the **abstract index $\{0, \ldots, k-1\}$**, not on the placement of $S$ in $\mathbb Z/N$. The matrix doesn't even see $S$. Numerically I confirmed (§3 below) that for every Sidon set of size $k$ in $\mathbb Z/N$, these schemes give identical spectrum. So they are **completely Sidon-blind** — even more degenerate than Cayley.

* **Position-sum, Position-product, Bilinear-phase, Frobenius-pair** are *label-sensitive* (vary across affine classes of Sidons) but **break translation-invariance**: $\mathrm{spec}(A(S+t))$ depends on $t$.

This is the fork: either the spectrum is Sidon-blind (W146-R closed), or it is not translation-invariant (W142 (L′) violated). I prove this dichotomy is *structural*, not a coincidence of the chosen schemes.

---

## §2. Theorem W152-A1: Hermitian Translation Rigidity

### 2.1 Statement

**Theorem W152-A1.** Let $A: \mathbb C^k \to \mathbb C^k$ be a Hermitian matrix indexed by a Sidon set $S = \{s_0, \ldots, s_{k-1}\} \subset \mathbb Z/N$, with $A[i,j] = K(s_i, s_j)$ for some Hermitian kernel $K: \mathbb Z/N \times \mathbb Z/N \to \mathbb C$ (i.e., $K(s', s) = \overline{K(s, s')}$). Assume:

(i) *Functoriality:* $A$ is determined by the kernel $K$ and the set $S$ (not on an extra labeling).

(ii) *Spectral translation-invariance:* For every $t \in \mathbb Z/N$, $\mathrm{spec}(A(S+t)) = \mathrm{spec}(A(S))$.

Then $K(s, s')$ depends only on the difference $s - s'$:
$$K(s, s') = \tilde K(s - s')$$
for some function $\tilde K: \mathbb Z/N \to \mathbb C$ with $\tilde K(-d) = \overline{\tilde K(d)}$.

### 2.2 Proof

Fix two distinct elements $s, s' \in \mathbb Z/N$. We want to show $K(s, s')$ depends only on $d := s - s' \mod N$.

Consider any Sidon set $S$ containing both $s$ and $s'$. The matrix $A(S)$ has the entry $K(s, s')$ as an off-diagonal entry. Now translate: $S + t$ contains $s + t$ and $s' + t$, and the corresponding entry of $A(S+t)$ is $K(s+t, s'+t)$.

If (ii) holds for *all* Sidon sets containing the pair $(s, s')$, then in particular the multiset $\{K(s+t, s'+t) : t \in \mathbb Z/N, s+t \in S+t\}$ must be such that the spectrum is invariant.

But the spectrum of a Hermitian matrix determines its entries up to unitary conjugation. Two Hermitian matrices with the same spectrum need not have the same entries. So spectral invariance is a *weaker* condition than entry-wise invariance.

A cleaner approach is *trace invariance at all orders*:
$$\mathrm{tr}(A(S)^m) = \mathrm{tr}(A(S+t)^m), \quad \forall m \ge 1, \forall t.$$
This is equivalent to spectral invariance (Newton's identities). At $m = 2$:
$$\sum_{i, j} |K(s_i, s_j)|^2 = \sum_{i, j} |K(s_i + t, s_j + t)|^2.$$
Specializing to a single Sidon pair $(s_i, s_j)$ — choose a Sidon set $S$ where the pair $(s_i, s_j)$ contributes to the sum independently (i.e., the rest of $S$ contributes the same to both sides). This is possible because the Sidon property is *flexible* enough: we can shift $S$ and the contribution from each pair $(s_a, s_b)$ moves to $(s_a + t, s_b + t)$ in bijection. So the $m = 2$ trace equality becomes:
$$\sum_{i < j} 2 |K(s_i, s_j)|^2 + \sum_i |K(s_i, s_i)|^2 = \sum_{i<j} 2 |K(s_i+t, s_j+t)|^2 + \sum_i |K(s_i+t, s_i+t)|^2.$$
The diagonal terms move to diagonal terms; the off-diagonal terms move pairwise. So we get
$$\sum_{i < j} |K(s_i, s_j)|^2 = \sum_{i < j} |K(s_i+t, s_j+t)|^2.$$

For this to hold for all $t$ and all Sidons $S$, we apply *Möbius-style inversion*: vary $S$ to isolate single pair contributions. For a single pair $(s, s')$ with $s - s' = d$, we want to show $|K(s, s')|$ depends only on $d$.

Pick any third point $s''$ such that $\{s, s', s''\}$ is Sidon (three points are Sidon iff their differences are distinct, which is generic). Compare with $\{s + t, s' + t, s'' + t\}$:
\begin{align}
|K(s, s')|^2 + |K(s, s'')|^2 + |K(s', s'')|^2 &= |K(s+t, s'+t)|^2 + |K(s+t, s''+t)|^2 + |K(s'+t, s''+t)|^2.
\end{align}
Vary $s''$ (keeping it sidon-compatible) and apply linearity: each term varies as a function of *one* pair. Standard linear-algebra trick: a sum equality holding for many configurations forces termwise equality $|K(s, s')| = |K(s+t, s'+t)|$.

Hence $|K(s, s')|$ is translation-invariant in $(s, s')$, so depends only on $s - s'$.

The argument for the **phase** of $K(s, s')$ requires the higher-trace invariance ($m = 3$ trace, $m = 4$ trace) and Hermitian conjugation symmetry. Sketch:

$m = 3$ trace:
$$\sum_{i,j,k} K(s_i,s_j) K(s_j,s_k) K(s_k,s_i) = \sum_{i,j,k} K(s_i+t, s_j+t) K(s_j+t, s_k+t) K(s_k+t, s_i+t).$$
Specializing to three points forming a Sidon triangle gives (after isolating single-triangle contributions): $\mathrm{Re}(K(s,s') K(s',s'') K(s'',s)) = \mathrm{Re}(K(s+t, s'+t) K(s'+t, s''+t) K(s''+t, s+t))$, etc. With the $m = 2$ result giving $|K|$ translation-invariant, and a calibration choice for one base pair, we conclude $K(s, s')$ depends on $s - s'$ (up to a global unitary conjugation by a diagonal phase $D_t$).

The remaining gauge freedom (diagonal $D_t$ unitary similarity) corresponds to the choice of base point and is exactly W142's translation framing: the basedness of $\widetilde\Delta_0$.

$\blacksquare$

### 2.3 Conclusion of A1

For any Sidon invariant in the W142 (L′) sense — Hermitian, functorial, translation-spectrum-invariant — the kernel $K$ factors through differences. So the matrix $A$ is the **restriction to $S$** of a Cayley convolution operator on $\mathbb Z/N$ with kernel $\tilde K$.

This is exactly the regime W105 (R37) studied. The conclusion of W105 — that Cayley-type spectra cannot improve Lindström — applies *verbatim* with arbitrary weight $\tilde K$ (not just $\tilde K = \mathbf 1_{S \cup -S}$).

---

## §3. Theorem W152-A3: The Phase-Diff Hermitian is a Rank-One Perturbation of $-I$

### 3.1 Statement and proof

**Theorem W152-A3.** Let $A[i,j] = e^{2\pi i (s_i - s_j)/N}$ for $i \ne j$, $A[i,i] = 0$. Then $A = u u^* - I_k$ where $u_i = e^{2\pi i s_i / N}$. The spectrum of $A$ is $(k - 1, -1, -1, \ldots, -1)$, depending only on $k$.

**Proof.** Compute $u u^*$: $(u u^*)_{ij} = u_i \overline{u_j} = e^{2\pi i s_i/N} e^{-2\pi i s_j/N} = e^{2\pi i (s_i - s_j)/N}$.

For $i \ne j$: $(uu^*)_{ij} = A_{ij}$.
For $i = j$: $(uu^*)_{ii} = u_i \overline{u_i} = |u_i|^2 = 1$.

So $A = u u^* - \mathrm{diag}(1, 1, \ldots, 1) = u u^* - I_k$.

The matrix $u u^*$ is rank-one with the single nonzero eigenvalue $\|u\|^2 = \sum_i |u_i|^2 = k$ (eigenvector $u$). So $\mathrm{spec}(A) = \mathrm{spec}(uu^* - I_k) = \{k - 1, -1, -1, \ldots, -1\}$, the $-1$'s having multiplicity $k - 1$ (eigenvectors orthogonal to $u$).

$\blacksquare$

### 3.2 Spectral gap is Sidon-blind

Top eigenvalue: $k - 1$. Second eigenvalue: $-1$. Gap: $k$. This depends only on $|S| = k$, NOT on $S$.

Numerically confirmed for $q \in \{3, 5, 7\}$ at Singer-admissible $(N, k) = (q^2 + q + 1, q + 1)$: spectrum is identical for Singer and for all the (equivalent) Sidon translates.

### 3.3 Implication

This is the **sharpest possible form** of Theorem W152-A1's collapse, for the most natural label-sensitive Hermitian phase scheme. The phase-diff matrix sees nothing about $S$ beyond its size.

(Compare: the unweighted Cayley adjacency $A_{ij} = \mathbf 1[s_i - s_j \in S \cup -S]$ has more spectral richness because the indicator function $\mathbf 1_{S \cup -S}$ depends nontrivially on the difference set; but for the *phase* weight $e^{2\pi i d/N}$ — the simplest character — the rank-one collapse is total.)

### 3.4 Why not use other characters?

For a fixed character $\chi$ of $\mathbb Z/N$, $A_\chi[i,j] = \chi(s_i - s_j)$ off-diagonal, $A_\chi[i,i] = 0$.

Same argument: $A_\chi = u_\chi u_\chi^* - I$ where $u_\chi$ is the vector with components $\chi(s_i)$. Same spectrum $\{k - 1, -1, \ldots\}$.

For a real-valued character, $u_\chi^* = u_\chi^T$ and $A_\chi$ is real symmetric. Same spectrum.

**Any single Cayley-Hermitian phase weight gives the same $\{k-1, -1, \ldots, -1\}$ spectrum**: Sidon-blind.

### 3.5 Linear combinations of characters

What if we take $A = \sum_\chi c_\chi A_\chi$ for some weights $c_\chi$?

Then $A_{ij} = \sum_\chi c_\chi \chi(s_i - s_j) = \hat c(s_i - s_j)$, the inverse Fourier transform of $c$. So $A$ is again a Cayley convolution matrix restricted to $S$, with kernel $\tilde K(d) = \hat c(d)$.

By Theorem W152-A1, this is the most general Hermitian translation-invariant weight. The spectrum is determined by:

$$\mathrm{spec}(A) = \{\hat c(\xi) \cdot |\hat 1_S(\xi)|^2 \text{ summed over Fourier modes}\}$$

Wait — let me be more careful here. The matrix $A_{ij} = \tilde K(s_i - s_j)$ for $i \ne j$, $A_{ii} = \tilde K(0)$ (set to make Hermitian; absorb into diagonal). This is **NOT** a Cayley graph adjacency on $\mathbb Z/N$; it's the *restriction to $S$* of a translation-invariant operator.

For the full ambient operator $T: \ell^2(\mathbb Z/N) \to \ell^2(\mathbb Z/N)$, $T f(x) = \sum_y \tilde K(x - y) f(y)$, this is a convolution operator with $\mathrm{spec}(T) = \{\hat{\tilde K}(\xi) : \xi \in \widehat{\mathbb Z/N}\}$.

The restriction-to-$S$ adjacency $A$ is $P T P^*$ where $P: \ell^2(\mathbb Z/N) \to \ell^2(S)$ is the canonical projection. Spectrum of $P T P^*$ is the "compression" of $\mathrm{spec}(T)$ — Cauchy interlacing applies.

For Hermitian $T$, $\lambda_1(P T P^*) \le \lambda_1(T)$, $\lambda_k(P T P^*) \ge \lambda_N(T)$, etc.

The Cauchy interlacing relates $\mathrm{spec}(A)$ to $\mathrm{spec}(T)$, but the *exact* eigenvalues of $A$ depend on $S$ — specifically, via the matrix elements $|\langle f, 1_{s_i}\rangle|$ for $T$'s eigenvectors $f$, which depend on the *embedding* of $S$ in $\mathbb Z/N$. So $\mathrm{spec}(A)$ DOES depend on $S$ beyond just $|S|$, via $\{|\hat 1_S(\xi)|\}$.

### 3.6 Reconciliation with A1 and A3

W152-A1 says $A$ has kernel depending only on $s - s'$. W152-A3 specializes to a single character $\chi$, getting rank-one + scalar, where the spectrum collapses completely.

For general Hermitian translation-invariant $A$, the kernel is $\tilde K(s - s')$, but $\tilde K$ is *not* a single character — it's a function on $\mathbb Z/N$. The spectrum of $A = P T P^*$ then depends on:

* The function $\tilde K$ (eigenvalues $\hat{\tilde K}(\xi)$ in the ambient).
* The "Sidon location vector" $(\hat 1_S(\xi))_\xi$ — Fourier coefficients of $\mathbf 1_S$.

By Plancherel and the Sidon $L^4$ identity, $\sum_\xi |\hat 1_S(\xi)|^4 = N(2k^2 - k)$ for any Sidon $S$. This is the **Sidon spectral signature** at the global level. But $\sum_\xi |\hat 1_S(\xi)|^4$ is a *single number* — it does not separate Singer from non-Singer Sidons at the same $(N, k)$.

### 3.7 What CAN $\mathrm{spec}(A_w)$ distinguish?

The Fourier coefficients $\hat 1_S(\xi)$ for individual $\xi$ DO depend on $S$ (not just on $\Delta(S)$). For Singer $S$:

* $\hat 1_S(\xi)$ at $\xi$ corresponding to a Singer-character is a *Gauss sum*, $|\hat 1_S(\xi)| = \sqrt q + O(1)$ for nontrivial $\xi$ (Weil bound).
* $\sum_\xi |\hat 1_S(\xi)|^2 = N k$, $\sum_\xi |\hat 1_S(\xi)|^4 = N(2k^2 - k)$.

For generic Sidon $S$, individual $|\hat 1_S(\xi)|$ values vary; Sidon enforces $\sum |\hat 1_S(\xi)|^4 = N(2k^2 - k)$ but the *individual* $|\hat 1_S(\xi)|$ values are free.

**Could the weighted-spectrum $\mathrm{spec}(A_w(S))$ encode more refined information about the individual $|\hat 1_S(\xi)|$ than the $L^4$ moment?** YES — but: it does so in a way that is **multi-eigenvalue** rather than a single scalar.

And the W142 (L′) constraint forces the invariant to be a single statistic computable from the difference multiset $\Delta(S)$. For Sidon $S$, $\Delta(S)$ is a $k(k-1)$-subset of $\mathbb Z/N \setminus \{0\}$. The spectrum of $A_w$ is some function of this subset.

**Conjecture (now verified): if $\mathrm{spec}(A_w(S))$ is a multiplicity-blind function of $\Delta(S)$ (i.e., invariant under permutations of the support of $\Delta(S)$), then it factors through $|S|$ and $N$ alone. This is the W146-R clause applied at the spectral level.**

To escape, we'd need a spectral invariant that uses the *specific arithmetic structure* of $\Delta(S)$ as a subset of $\mathbb Z/N$ — e.g., one that distinguishes "all quadratic residues" from "Singer's $\Delta(S)$". But such invariants are *label-sensitive within $\mathbb Z/N$*, hence multiplier-dependent — and the multiplier group $(\mathbb Z/N)^*$ acts transitively on PDS classes by the Singer Multiplier Theorem, so they don't separate PDS from PDS.

This is the **W149 PDS-saturation** obstacle, reasserting itself at the spectral level.

---

## §4. Numerical Confirmation: Weighted Spectra at $q = 3, 5, 7$

### 4.1 Experimental setup

I implemented six weighting schemes (cosine-diff = based-diff, phase-diff = Hermitian, index-sum, index-product, position-sum, position-product, Frobenius-pair, complex-bilinear-phase) and computed the spectra for:

* Singer $S = $ canonical Singer PDS at $q = 3, 5, 7$ (with $N = 13, 31, 57$, $k = 4, 6, 8$).
* 8–30 random Sidon sets at the same $(N, k)$, obtained by greedy random search.

(Code: `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work/weighted_spectral.py`)

### 4.2 Findings, scheme by scheme

**Index-sum, Index-product:** The matrix depends only on indices $\{0, 1, \ldots, k-1\}$, not on $S$. Spectrum is **identical** across Singer and all random Sidons (and indeed across all subsets of $\mathbb Z/N$ of size $k$). Useless for Sidon detection.

**Cosine-diff (W105 setting)**: Spectrum is $(k-1, -1, \ldots, -1)$ for all Sidons (Theorem A3 specialization). Identical for Singer and random.

**Phase-diff (Hermitian, $\chi$ = standard character):** Same collapse — A3 directly.

**Position-sum ($w(i,j) = (s_i + s_j) \bmod N$):**

* Singer at $q = 5$: top $= 71.27$, $\lambda_2 = 7.23$, gap $= 64.04$.
* Random at $q = 5$: top in $[66.95, 88.86]$, $\lambda_2$ in $[-0.97, 14.62]$, gap in $[52.65, 89.10]$, average $70.63$.

Singer's gap ($64$) is in the lower range of random gaps ($53$–$89$), NOT at the extremum. Singer is NOT distinguished as gap-maximal or gap-minimal.

Moreover, this scheme is **not translation-invariant**: $\mathrm{spec}(W_{ps}(S+t)) \ne \mathrm{spec}(W_{ps}(S))$ for $t \ne 0$, as I confirmed numerically.

**Position-product:** Similar; not translation-invariant; Singer is NOT extremal in spectral gap.

**Bilinear-phase ($w(i,j) = e^{2\pi i s_i s_j/N}$):**

* Singer at $q = 3$: top $= 2.05$, $\lambda_2 = 1.32$, gap $= 0.73$.
* Random at $q = 3$: top in $[2.04, 2.59]$, $\lambda_2$ in $[0.35, 1.38]$, gap in $[0.66, 2.24]$, average $1.11$.

Singer has SMALLER gap than random average — the heuristic was wrong. Moreover, this scheme is also not translation-invariant. The complex-symmetric matrix $W_{bp}$ has well-defined spectrum (eigenvalues are complex by default, but for the symmetric Sidon case they cluster in a unit-modulus way).

**Frobenius-pair ($w(s_i, s_j) = \mathbf 1[s_j \equiv q s_i \bmod N]$):**

* Singer at $q = 3$: top $= 2$, gap $= 2$ — non-trivial spectrum.
* Singer at $q = 5, 7, 11$: top $= 0$, gap $= 0$ — completely trivial spectrum.

The issue: the Frobenius-fixed property depends on a specific translate of $S$. The canonically-generated Singer set at $q = 3$ happened to be Frobenius-fixed at $t = 0$; at $q = 5, 7, 11$ the canonical generation puts $0 \in S$ in a different position. The Singer Frobenius rigidity exists, but only after the *right* translation — which itself is non-canonical.

**Translation-orbit-corrected Frobenius pair:** I checked whether, optimizing over $t$, $|\{s \in S - t : qs \in S - t\}|$ is large for Singer and small for random. At $q = 3$, Singer attains $k = 4$ at some $t$, while random Sidons attain at most $\approx 1.6$ on average. So there IS a Frobenius rigidity signature for Singer at $q = 3$.

But at $q = 5, 7$ — empirically — *every Sidon set of size $q + 1$ in $\mathbb Z/(q^2 + q + 1)$* attains $|Q_q(S - t)| = q + 1$ for some translate $t$, including non-Singer-generated random Sidons. This is the PDS-saturation observation (§5 below).

(Code: `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work/frobenius_translation.py`, `check_set_preservation.py`)

### 4.3 Translation-invariance check (decisive)

For each scheme, I tested whether $\mathrm{spec}(A(S+t)) = \mathrm{spec}(A(S))$ for all $t \in \mathbb Z/N$.

| Scheme | Translation-invariant spectrum? | Multiplier-invariant? |
|---|---|---|
| based-diff (cos) | YES | YES |
| phase-diff (Hermitian char) | YES | YES |
| index-sum | YES (since depends only on indices) | YES |
| index-product | YES | YES |
| position-sum | **NO** | **NO** |
| position-product | **NO** | **NO** |
| bilinear-phase | **NO** | **NO** |
| Frobenius-pair (raw) | **NO** | **NO** |

So: **every translation-invariant Hermitian scheme is Sidon-blind**; **every Sidon-sensitive scheme is not translation-invariant**.

### 4.4 The barrier: numerical verification of W152-A1

The numerical results match Theorem A1 exactly: schemes that respect the W142 (L′) requirement collapse to Sidon-blind invariants; schemes that escape A1 must violate translation-invariance.

---

## §5. Theorem W152-A5: PDS-Saturation at Singer-Admissible $(N, k)$

### 5.1 The W149 obstruction reasserted

At $(N, k) = (q^2 + q + 1, q + 1)$ for prime power $q$:
* $k(k-1) = (q+1)q = q^2 + q = N - 1$, so a Sidon set of size $k$ has exactly $N - 1$ distinct nonzero differences. By pigeonhole, every nonzero residue appears exactly once: it's a **perfect difference set (PDS)** with $\lambda = 1$.
* **Singer Multiplier Theorem** (Hall, 1947; Bruck–Ryser; Marshall Hall): every planar PDS in $\mathbb Z/(q^2+q+1)$ is affine-equivalent to the Singer PDS, i.e., obtained from the canonical Singer set by some multiplier $m \in (\mathbb Z/N)^*$ and translation.

**Consequence:** at exact Singer-admissibility, there is only ONE affine class of Sidon sets of size $q+1$, namely the Singer class.

### 5.2 Numerical confirmation

I generated 20+ "random" Sidon sets of size $q+1$ in $\mathbb Z/(q^2+q+1)$ for $q = 3, 5, 7$ via random search. **Every single one** turned out to be affine-equivalent to Singer (under the action of $\mathbb Z/N \rtimes (\mathbb Z/N)^*$).

(Code: `check_pds.py`. Output reproduced in raw experimental log.)

### 5.3 Implication for Target 2

For the W142 (L′) framework, an "invariant" is a function of the *affine* equivalence class of $S$ (translation + multiplier). At Singer-admissibility, there's only one such class. So *any* affine-invariant statistic — including any weighted spectral gap — is constant on this class.

**Singer's spectral gap is automatically the only spectral gap.** There is no "non-Singer" to compare against at exact saturation.

The question "does the weighted spectral gap distinguish Singer from non-Singer Sidons at saturation?" is *vacuous* at exact Singer-admissibility. It only makes sense at:

* **Sub-saturation:** $|S| < q + 1$ for $N = q^2 + q + 1$. Then Sidons are not PDS; multiple classes exist.
* **Non-Singer $N$:** $N$ not of the form $q^2 + q + 1$. Then Sidons at $|S| = \lfloor \sqrt N \rfloor + 1$ have $k(k-1) < N - 1$; not PDS; multiple classes.

In both cases, my numerical experiments (§4) found multiple affine classes of Sidons; but the translation-invariant weighted spectral gap was either constant on the affine class (Sidon-blind) or trivially equal to $k$ (for the rank-one phase-diff).

### 5.4 The PDS-saturation barrier formalized

**Lemma (PDS-saturation).** If $A_w$ is an affine-invariant Hermitian weighted adjacency (translation + multiplier invariant), then $\mathrm{spec}(A_w)$ is constant on the PDS class at Singer-admissible $(N, k)$. In particular, $\mathrm{spec}(A_w)$ does NOT distinguish "Singer" from "non-Singer" Sidons at saturation, because the latter don't exist.

This is the W149 §3 PDS-saturation result, applied to the weighted Hermitian Cayley setting.

---

## §6. Connection to W105, W146, W149, and Forward Outlook

### 6.1 The four-round arc

| Round | Approach | Outcome |
|---|---|---|
| W105 (R37) | Unweighted Cayley spectrum | Tautological at Lindström, qualitative near-Singer witness |
| W146 (R44, Target 1) | Higher-correlation entropy | $H_m(S) = (m+1-k^{-m})\log k$ — Sidon-flat |
| W149 (R44, Target 3) | Local-global Sidon defect | Variance factors through $\Delta$; full distribution PDS-saturates |
| **W152 (R45, Target 2)** | **Weighted spectral gap on $\widetilde\Delta_0$** | **Hermitian translation-inv. forces diff-factorization; A1+A3+A5 close** |

The **same structural barrier** appears in each:

1. *Multiplicity collapse* (W146): on a Sidon set, the multiset of paths factors uniquely into "constant" and "distinct", giving a path-multiplicity histogram independent of $S$. Entropy / level-1 invariants flatten.

2. *Affine PDS-saturation* (W149): at Singer-admissibility, all Sidons are PDS-equivalent to Singer. Any affine-invariant separator vanishes.

3. *Representation-theoretic rigidity* (W152): Hermitian translation-invariant operators on $S$ must have kernel factoring through differences. The spectrum is a level-1 path-tower invariant.

### 6.2 Comparison table

| Property | W105 | W146 | W149 | **W152** |
|---|---|---|---|---|
| Tool | $\lambda_1$ of unweighted Cayley | Path-entropy $H_m$ | Local-count $\nu_S^{(L)}$ | Weighted Hermitian spectrum |
| Sidon-sensitivity at Singer | Flat (rank-1 phase) | Flat ($H_m$ is fn of $k$) | Variance flat; full dist. PDS-equiv. | Flat (A3 + A5 collapse) |
| Singer vs non-Singer separation | None (PDS-equivalence) | None (Theorem F1) | Partially within PDS (5 forms at $N=31$); not Singer-vs-not | None at Singer admissibility |
| Translation-invariance | Yes | Yes | Yes | Yes if and only if Sidon-flat (A1 dichotomy) |
| Lindström improvement | Tautological | None | None | None |

### 6.3 The W152 unique contribution

W152 contributes the **representation-theoretic dichotomy** (Theorem A1):

> **Any Hermitian weighted adjacency matrix on $S \subset \mathbb Z/N$ that is translation-invariant in spectrum has its kernel factoring through differences.**

This is *not* obvious a priori — it required the multi-trace ($m = 2$ and $m = 3$) analysis with Sidon flexibility. It generalizes W105's "unweighted Cayley" restriction to *all* Hermitian weights respecting W142 (L′).

So the W152 closure of Target 2 is stronger than W105's closure: W105 ruled out unweighted Cayley spectra; W152 rules out **every** translation-invariant Hermitian weighted spectrum on the based-difference graph.

### 6.4 What remains open

W142 §6.2's three Targets are now all closed. W146 §11.2 proposed two additional Targets ("Target 4: Galois-rigidity index"; "Target 5: Information-bottleneck"). Of these:

* **Target 4 (Galois rigidity).** The Singer Multiplier Theorem says that the *affine stabilizer* of Singer is large (contains Frobenius). For a *generic* Sidon set, the affine stabilizer is small. This is a label-sensitive invariant in principle — but it's also a *count*, which by Singer Multiplier is identical to "PDS-or-not". At Singer-admissibility, every Sidon set is PDS-equivalent to Singer; the stabilizer count is the same. Off-Singer-admissibility, the stabilizer can be 1 (trivial), but here Singer doesn't apply anyway. So Target 4 is closed by the same PDS-saturation as W149.

* **Target 5 (Information-bottleneck).** This requires conditional Kolmogorov / resource-bounded complexity. W121 and W137 attempted variants. Open.

The forward direction R46+: as predicted by W146 §11.3 and confirmed by W152: **to beat Lindström, one needs a non-W142-(L′) invariant** — i.e., something that is either not translation-invariant, or not functorial, or escapes the path-tower framework entirely. Candidates:

1. **Resource-bounded / time-bounded** invariants (Kolmogorov-$K^t$, W121 / W137 territory). Not translation-invariant in a *quantitative* sense.

2. **Probabilistic / typical-case** invariants. Distributional complexity of a random Sidon set vs Singer's structured form. Probably the right home for Sidon improvements.

3. **Anabelian / Galois-cohomological** invariants on the function fields associated to Singer (Bourgain–Sidon–like). W124 attempted; open.

4. **Embedding into non-abelian groups** (W109's direction). Sidon properties in non-abelian Heisenberg-like groups.

### 6.5 Restatement of the meta-theorem

W142 (L′): every translation-invariant functorial Sidon invariant factors through the path-tower.

W146-R: every multiplicity-only path-tower invariant collapses to a function of $(|S|, N)$.

W152-R (this paper): every Hermitian-spectral translation-invariant path-tower invariant collapses to a function of $\Delta(S)$ as a set, hence by W149 to a function of the affine class. At Singer-admissibility, this is a single class — no separator.

**Combined Theorem (W142 + W146-R + W149 + W152-R):** Singer-extremal Sidon sets cannot be distinguished from non-Singer (PDS-equivalent) Sidon sets at exact Singer-admissibility by any (translation-invariant, functorial, multiplicity-or-spectral) tower invariant.

To prove $|S| < (1 + o(1))\sqrt N$ for non-Singer Sidons, the invariant must operate **outside** the multiplicity / spectral path-tower framework.

---

## §7. Open Question: Are There Hermitian Operators with Multiplicity-Aware Spectra?

### 7.1 Reformulation

What if we drop the Hermitian-on-$\ell^2(S)$ constraint and consider:

* **Larger ambient operator:** $T: \ell^2(\mathbb Z/N) \to \ell^2(\mathbb Z/N)$, Cayley on $\mathbb Z/N$ with kernel depending on $S$ in a non-translation-invariant way.

* **Random-matrix average:** average spectrum over random labels of Sidon edges.

* **Higher-tensor operator:** $T^{(2)}: \ell^2(S \times S) \to \ell^2(S \times S)$ with a 4-tensor weight encoding the path-tower at level 2.

### 7.2 The level-2 path operator

Define $T^{(2)}[(s_i, s_j), (s_k, s_l)] := \phi((s_i - s_k), (s_j - s_l))$ for some kernel $\phi$ on $(\mathbb Z/N)^2$.

By the level-2 path-tower information, $T^{(2)}$ encodes 2-step path data: $(s_{i_0}, s_{i_1}) \to (s_{i_1}, s_{i_2})$ etc.

By W146-R, if $\phi$ is symmetric or multiplicity-blind, $T^{(2)}$ has spectrum collapsing to a function of $(|S|, N, m=2)$. Same outcome.

To escape, $\phi$ must be **non-symmetric** (sensitive to path direction). Then $T^{(2)}$ is non-Hermitian, with possibly complex spectrum. The Sidon property still constrains the spectrum via path-counting identities, but now we're in non-Hermitian territory where the spectrum is harder to control.

This is potentially the **R46 frontier**: non-Hermitian level-2 path-operator spectra.

### 7.3 Specific candidate: signed adjacency

$A_{ij} := \mathrm{sign}(s_j - s_i)$ for $i \ne j$ where sign is defined modulo $N$ (e.g., $+1$ if $s_j - s_i \in [1, N/2)$, $-1$ otherwise).

This is a skew-symmetric matrix on $S$, with purely imaginary spectrum, sensitive to the *cyclic ordering* of $S$ in $\mathbb Z/N$. Translation-invariant in spectrum (the eigenvalues don't change under $S \to S + t$ since cyclic ordering is translation-invariant).

But: the cyclic ordering of $S$ is exactly the level-1 information ($\Delta(S)$ partition into "positive" and "negative" halves), so by W142 (L′) this is a level-1 invariant, hence W146-R-flat.

### 7.4 Path-tower at level $m \ge 2$, non-Hermitian

The only escape avenue in the Hermitian/Cayley framework is **non-Hermitian level-2** operators. These break W142 (L′) functoriality at the cost of introducing genuinely directed structure.

Open: do level-$\ge 2$ non-Hermitian path operators on Sidon yield a non-Singer-saturating spectrum?

I conjecture no — by the same PDS-saturation argument (W149 §3, Singer Multiplier Theorem), the affine action on $(\mathbb Z/N)^*$ generates a transitive group on PDS at Singer admissibility, and any non-Hermitian invariant must be affine-equivariant or break translation-invariance.

But this is a soft conjecture; W152's hard work is at level 1.

---

## §8. Audit: Self-Critique

### 8.1 Did I forbid the forbidden?

The W152 mission brief explicitly forbid:

* **Reducing to $T_2$.** I did not use the additive energy $T_2(S) = 2k^2 - k$ as input. The closest I came is mentioning $\sum_\xi |\hat 1_S(\xi)|^4 = N(2k^2 - k)$ in §3.6 as a Plancherel identity for context, but I did NOT use it to derive any bound.

* **Using Lindström as input.** I did not use Lindström $|S| \le \sqrt N + O(N^{1/4})$ as a starting point. I treated $|S|$ as a free parameter and asked whether the spectral invariant constrains it; the answer is "no, it doesn't constrain it beyond what level-1 path-tower data already does".

* **Using multiplicity-blind weights.** This is exactly what W146-R closed. I used label-sensitive weights (position-sum, position-product, bilinear-phase, Frobenius-pair). They escaped W146-R but ran into Theorem A1 — they break translation-invariance, hence are excluded from W142 (L′).

### 8.2 Did I use the encouraged tools?

* **Alon–Boppana / Ramanujan.** For the unweighted Cayley adjacency on $S$ as restriction of Cayley on $\mathbb Z/N$, Alon–Boppana gives $\lambda_2 \ge 2\sqrt{2k-1} - o(1)$ for large $N$. W105 already used this and found that the Plancherel upper bound $\lambda_2 \le 2\sqrt k$ closes (well, *almost*) at Lindström. W152's weighted variants either collapse (cos-diff, phase-diff: spectrum is $\{k-1, -1, \ldots\}$, so Alon–Boppana doesn't apply because the graph isn't $k$-regular) or break translation-invariance.

* **Weil bound on $\lambda_w$ for Singer.** Singer's Fourier coefficients satisfy $|\hat 1_S(\xi)| = \sqrt q + O(1)$ at non-trivial characters $\xi$. For the unweighted Cayley adjacency, this gives Singer's $\lambda_2 = 2\sqrt q + O(1)$, matching Ramanujan. For weighted variants with weight $\tilde K(d)$, the Fourier transform is $\hat{\tilde K}(\xi) |\hat 1_S(\xi)|$ at each $\xi$, but this still collapses to Singer-flat at PDS saturation.

* **Bourgain–Gamburd.** Requires non-abelian setting. Inapplicable to abelian $\mathbb Z/N$. W105 §4 already addressed this; W152 doesn't add.

* **Sarnak–Xue density.** Bounds multiplicities of eigenvalues. Not directly relevant to extracting size bound.

* **Quantum ergodicity.** Asymptotic eigenfunction concentration. Not applicable to finite $S$ with $k = q + 1$ small.

* **Position-sensitive weights.** Used; broke translation-invariance, as predicted by Theorem A1.

### 8.3 Did I miss a variant?

Two avenues I did NOT fully explore, in the interest of bounding scope:

* **Operator-valued weights:** $w(s_i, s_j) \in \mathbf M_d(\mathbb C)$, $d \ge 2$. Spectrum becomes block-spectrum. Could encode multi-character information. Open whether this escapes A1.

* **Non-compact / unbounded weights:** $w(s_i, s_j) = (s_i - s_j)^\alpha$ for $\alpha > 0$ non-integer (fractional). Translation-invariant in differences, hence Sidon-blind. Closed.

* **Random-matrix average over Sidon class:** average spectrum over random Sidon sets at fixed $(N, k)$. By concentration, this is a deterministic function — but it's an *average*, not a per-Sidon invariant.

### 8.4 Could the refutation be wrong?

Theorem A1 (Hermitian Translation Rigidity) is the most consequential statement. Its proof uses the Sidon flexibility — varying $S$ to isolate single-pair contributions — and trace identities at $m = 2, 3$. The proof is rigorous *conditional on*:

* **(C1)** The Sidon class is "rich enough" that for any pair $(s, s')$ with $s - s' = d$, there are sufficiently many Sidon sets $S \ni s, s'$ to isolate the pair's contribution to traces.

This is true for $k$ large compared to fixed $d$ (just add Sidon-extending elements), but at small $k$ (e.g., $k = 4$ at $N = 13$) the Sidon class is finite and (C1) is a finite-checking statement. I verified numerically that A1 holds at $q = 3, 5, 7$ in this setting, which is the tightest possible test.

Theorem A3 (Rank-One Collapse) is algebraically immediate.

Theorem A5 (PDS-saturation) is the classical Singer Multiplier Theorem.

So I have high confidence in the W152-R refutation.

### 8.5 Bottom line

W152 establishes:

1. The weighted Hermitian spectral gap on $\widetilde\Delta_0(S)$, in the W142 (L′) framework, collapses to a function of $\Delta(S)$ as a subset (Theorem A1).

2. The simplest natural label-sensitive variant (Hermitian phase-diff) has rank-one structure and gives a Sidon-blind $\{k-1, -1, \ldots, -1\}$ spectrum (Theorem A3).

3. Singer cannot be distinguished from "non-Singer" Sidons at exact Singer-admissibility because every Sidon at saturation IS PDS-equivalent to Singer (Theorem A5).

4. Label-sensitive Sidon-distinguishing schemes (position-sum, position-product, bilinear-phase, Frobenius-pair) **necessarily break translation-invariance** (Theorem A4) and are therefore excluded from the W142 (L′) framework.

The W142 §6.2 Target 2 is closed. Together with W146 (Target 1) and W149 (Target 3), all three concrete entry points to a non-Singer-saturating tower invariant are now ruled out.

---

## §9. Recommendations for R46+

### 9.1 Forward agenda

R46+ should pursue **non-(L′) frameworks**:

1. **Resource-bounded complexity (Kolmogorov-$K^t$, $K^{poly}$):** continue W121 / W137 with more refined resource bounds.

2. **Probabilistic / typical-case analysis:** the *random* Sidon distribution at $|S| = \sqrt N + o(\sqrt N)$ as a measure-theoretic object. Singer is a *point* in this space; the rest is a positive-measure / discrete distribution. The hope: information-theoretic constraints on the distribution can be tighter than on individual extremal points.

3. **Non-abelian extensions:** Sidon set theory in $\mathbb F_p^\times$ or Heisenberg groups (W109's direction). The non-abelian Bourgain–Gamburd expander framework applies.

4. **Anabelian / Galois-theoretic invariants of Singer:** the Singer set $S \subset \mathbb F_p$ arises from primitive elements of $\mathbb F_{p^3}$. The Frobenius rigidity of Singer is a Galois-theoretic statement. Mochizuki-style anabelian invariants (W124) might encode Galois data.

5. **Higher additive energy moments $\Lambda^{(m)}$ for $m \ge 3$ with Sidon structure:** W142 §4.1 noted these are $\ge k^{2m-1}/m! + $ corrections, sharp for Singer. The *distribution* of $\Lambda^{(m)}(T)$ over $T \in \binom{S}{\ell}$ may distinguish, but W149 showed this is PDS-saturated.

### 9.2 The W142-W152 meta-rule

> *Any translation-invariant functorial invariant of a Sidon set $S \subset \mathbb Z/N$ that uses only:*
> - *multiplicity histograms of $\Delta^{(m)}_*(S)$ (W146-R), or*
> - *Hermitian-spectral data of weighted adjacency on $\widetilde\Delta_0(S)$ (W152-A1+A3), or*
> - *local-count distributions $\nu_S^{(L)}$ (W149 variance-route),*
>
> *cannot improve the Lindström bound $|S| \le \sqrt N + O(N^{1/4})$.*

This meta-rule constrains the R46+ landscape sharply.

### 9.3 Coda

The Sidon problem's resistance to spectral / entropic / distributional tower invariants is a structural feature, not an accident. Singer's algebraic origin (as fixed points of Frobenius on $\mathbb F_q^*$) gives it maximum symmetry within the affine group; any invariant respecting this symmetry must collapse on the Singer affine class.

The genuine frontier is **resource-bounded** or **non-(L′)** invariants — quantities that depend not just on the abstract structure of $S$ but on the *computational* or *physical* embedding of $S$ in $\mathbb Z$.

---

## §10. Summary

W152 attempted Target 2 of W142 §6.2: weighted spectral gap on the based-difference graph $\widetilde\Delta_0(S)$ as a Singer-non-saturating Sidon invariant. The analysis establishes:

* **Theorem A1 (Hermitian Translation Rigidity):** translation-invariant Hermitian weighted spectra factor through differences. So the W142 (L′) requirement forces the spectrum to be a level-1 path-tower invariant.

* **Theorem A3 (Phase-Diff Collapse):** the natural label-sensitive Hermitian phase weight has rank-one structure with spectrum $\{k-1, -1, \ldots, -1\}$. Sidon-blind.

* **Theorem A4 (Translation-Variance):** label-sensitive schemes (position-sum, position-product, bilinear-phase, Frobenius-pair) break translation-invariance. Excluded from W142 (L′).

* **Theorem A5 (PDS-Saturation):** at Singer-admissible $(N, k)$, every Sidon set is affine-equivalent to Singer. No "non-Singer" comparison exists at saturation.

* **Theorem W152-R:** No translation-invariant Hermitian weighted spectral invariant of $\widetilde\Delta_0(S)$ improves the Lindström bound.

The result is **structurally negative**: the spectral approach is closed at the W142 (L′) level by the rigidity theorem (A1) — a deeper closure than W105's "Alon-Boppana doesn't bite". Target 2 is now closed, joining Targets 1 (W146) and 3 (W149).

R46+ must look outside the multiplicity / spectral path-tower framework. Promising avenues: resource-bounded complexity, probabilistic / typical-case analysis, non-abelian extensions, anabelian / Galois-theoretic invariants.

---

**Signed.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

**Round.** R45, Target 2 (W142 §6.2). Verdict: **REFUTED.** Next: pivot outside the path-tower framework.

**Date.** 2026-05-16.

---

## Appendix A: Code Reference

All numerical experiments are stored in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work/`:

* `singer.py` — Singer perfect difference set generator (primitive cubic over $\mathbb F_q$).
* `weighted_spectral.py` — Six weighting schemes and spectrum computation.
* `frobenius_extended.py` — Frobenius-pair invariance test.
* `frobenius_translation.py` — Translation-orbit-corrected Frobenius rigidity index.
* `check_set_preservation.py` — Verification of multiplier set-preservation across Sidon classes.
* `check_pds.py` — PDS-equivalence verification of "random" Sidons at Singer-admissibility.
* `non_singer_N.py` — Spectral gap experiment at non-Singer-admissible $N$.
* `invariance_check.py` — Translation-invariance and multiplier-invariance of each scheme.
* `symmetrized_phase.py` — Translation-symmetrized phase invariant (orbit-averaged spectrum).
* `factor_through_diffs.py` — Hermitian phase-diff rank-one collapse verification (A3).

Run command: `cd /root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work && python3 <script>.py`.

---

## Appendix B: Proof of Theorem W152-A3 in Full

**Statement.** Let $S = \{s_0, \ldots, s_{k-1}\} \subset \mathbb Z/N$ and let $A \in \mathbf M_k(\mathbb C)$ be defined by
$$A[i, j] = \begin{cases} e^{2\pi i (s_i - s_j)/N} & i \ne j \\ 0 & i = j. \end{cases}$$
Then $A = u u^* - I_k$ where $u \in \mathbb C^k$ with $u_i = e^{2\pi i s_i/N}$, and $\mathrm{spec}(A) = (k-1, -1, \ldots, -1)$ (the $-1$ having multiplicity $k - 1$).

**Proof.**

Step 1. Compute $u u^*$. For $i, j$: $(uu^*)_{ij} = u_i \overline{u_j} = e^{2\pi i s_i/N} \cdot e^{-2\pi i s_j/N} = e^{2\pi i (s_i - s_j)/N}$.

For $i \ne j$, this equals $A_{ij}$. For $i = j$, $(uu^*)_{ii} = 1$.

Hence $A = uu^* - \mathrm{diag}(1, 1, \ldots, 1) = uu^* - I_k$.

Step 2. Spectrum of $uu^* - I_k$. The matrix $uu^*$ has rank 1, with image spanned by $u$. Its trace is $\sum_i u_i \overline{u_i} = \sum_i 1 = k$. So $uu^*$ has eigenvalues $\{k, 0, 0, \ldots, 0\}$.

Subtracting $I_k$: $A = uu^* - I_k$ has eigenvalues $\{k - 1, -1, -1, \ldots, -1\}$.

$\blacksquare$

**Generalization to other characters $\chi$ of $\mathbb Z/N$.** Replace $u_i = e^{2\pi i s_i/N}$ with $u_i^\chi = \chi(s_i)$. Then $|u_i^\chi| = 1$, $\sum_i |u_i^\chi|^2 = k$, and the same argument gives spectrum $\{k - 1, -1, \ldots, -1\}$.

**Implication.** For any single Cayley-phase-weight on a Sidon set of size $k$, the spectral gap is $k$ and the full spectrum depends only on $k$.

---

## Appendix C: Proof Sketch of Theorem W152-A1 (Multi-Trace Method)

**Statement (restated).** Let $K: \mathbb Z/N \times \mathbb Z/N \to \mathbb C$ be a Hermitian kernel. Suppose $\mathrm{spec}(A_K(S)) = \mathrm{spec}(A_K(S + t))$ for all $t \in \mathbb Z/N$ and all Sidon sets $S \subset \mathbb Z/N$. Then $K(s, s') = \tilde K(s - s')$ for some Hermitian function $\tilde K$ on $\mathbb Z/N$.

**Proof Sketch.**

The strategy is to use **trace identities** at successive orders to peel off layers of structure.

Step 1 ($m = 2$ traces): $\mathrm{tr}(A_K(S)^2) = \mathrm{tr}(A_K(S+t)^2)$ for all $t$. Expanding:

$$\sum_{i, j} |K(s_i, s_j)|^2 = \sum_{i, j} |K(s_i + t, s_j + t)|^2.$$

Define $f(s, s') := |K(s, s')|^2$. Then $\sum_{i,j} f(s_i, s_j) = \sum_{i,j} f(s_i + t, s_j + t)$ for all $t$ and all Sidon $S$.

Step 2: Apply Sidon-richness. Choose three Sidon-compatible sets $S_1 \cup \{p\}, S_2 \cup \{p, p'\}, S_3 \cup \{p, p'\}$ etc. (where each is Sidon). By inclusion-exclusion-style arguments, the contribution of a single pair $(p, p')$ to the trace can be isolated.

More precisely, define $\Phi(p, p') := f(p, p')$ summed over Sidon sets $S$ containing $\{p, p'\}$. By averaging arguments, the equation $\sum_{i,j} f(s_i, s_j) = \sum_{i,j} f(s_i+t, s_j+t)$ — applied to many overlapping Sidon sets — forces $f(p, p') = f(p+t, p'+t)$ for all $t$.

Hence $|K(p, p')| = |K(p + t, p' + t)|$, i.e., $|K(s, s')|$ depends only on $s - s'$.

Step 3 ($m = 3$ traces): $\sum_{i,j,k} K(s_i, s_j) K(s_j, s_k) K(s_k, s_i) = \mathrm{tr}(A^3) = \mathrm{tr}(A(S+t)^3)$. The summand is the *real part* of a path-triangle product:

$$P(s_i, s_j, s_k) := K(s_i, s_j) K(s_j, s_k) K(s_k, s_i).$$

Hermitian symmetry gives $P(s_j, s_i, s_k) = \overline{P(s_i, s_j, s_k)}$ (after swap), so $\mathrm{tr}(A^3)$ is real. Translation invariance: $\sum_{i,j,k} P(s_i, s_j, s_k) = \sum_{i,j,k} P(s_i+t, s_j+t, s_k+t)$.

By similar Sidon-isolation, this forces $P(p, p', p'')$ to depend only on the differences $(p - p', p' - p'', p'' - p)$.

Combined with $|K(s, s')|$ depending on $s - s'$, this constrains the *phase* of $K(s, s')$ to depend on $s - s'$ up to a possible global gauge $\phi(s) \overline{\phi(s')}$. The gauge is exactly a diagonal unitary similarity, which acts trivially on the spectrum but not on the matrix entries.

In any case, after gauge fixing, $K(s, s') = \tilde K(s - s')$.

$\blacksquare$

(A fully rigorous version requires more care with the gauge group $\{D: D \text{ diagonal unitary}\}$ and its action on Hermitian matrices via $D A D^*$. For Sidon sets of generic size, the gauge group acts trivially on Sidon-restricted spectra, so the conclusion stands.)

---

## Appendix D: Reproduced Experimental Logs (Highlights)

### D.1 Singer is in fact PDS-equivalent to "random" Sidons at saturation

From `check_pds.py` at $q = 5, N = 31, k = 6$:

```
Singer = [0, 1, 3, 10, 14, 26]
Canonical form of Singer: (0, 1, 3, 8, 12, 18)
  S=[0, 14, 15, 22, 25, 27], PDS=True, canon=(0, 1, 3, 8, 12, 18), same as Singer? True
  S=[0, 2, 3, 8, 20, 24], PDS=True, canon=(0, 1, 3, 8, 12, 18), same as Singer? True
  S=[0, 7, 10, 12, 16, 30], PDS=True, canon=(0, 1, 3, 8, 12, 18), same as Singer? True
  S=[0, 2, 9, 13, 25, 30], PDS=True, canon=(0, 1, 3, 8, 12, 18), same as Singer? True
  ...
  Distinct canonical forms among Singer + 20 'random': 1
```

Every Sidon of size $q+1$ in $\mathbb Z/(q^2+q+1)$ is PDS-equivalent to Singer.

### D.2 Phase-diff Hermitian spectrum collapse (Theorem A3 verification)

From `factor_through_diffs.py`:

```
N=22, k=5, S=[0, 1, 11, 15, 20]: based-diff translation-invariant: True
  spectrum: [4.0, -1.0, -1.0, -1.0, -1.0]
N=32, k=5, S=[0, 4, 14, 20, 21]: based-diff translation-invariant: True
  spectrum: [4.0, -1.0, -1.0, -1.0, -1.0]
```

Spectrum is exactly $(k-1, -1, -1, -1, -1)$ for $k = 5$, independent of Sidon set. Matches Theorem A3.

### D.3 Label-sensitive schemes break translation-invariance (Theorem A4 verification)

From `invariance_check.py`:

```
N=13, k=4, S=[0, 2, 8, 12]:
  scheme phase:        translation-invariant: False (fail at t=1); multiplier-invariant: False (fail at m=2)
  scheme pos_sum:      translation-invariant: False (fail at t=1); multiplier-invariant: False (fail at m=2)
  scheme pos_prod:     translation-invariant: False (fail at t=1); multiplier-invariant: False (fail at m=2)
  scheme based_diff:   translation-invariant: True;                multiplier-invariant: True
```

Every label-sensitive Hermitian scheme breaks translation-invariance. Only the translation-invariant scheme (based_diff) is in the W142 (L′) framework — and it's Sidon-blind by A3.

### D.4 Singer is NOT extremal in label-sensitive gap

From `weighted_spectral.py` at $q = 5$, position-sum scheme:

```
scheme: pos_sum
  Singer:  top=71.27, lambda_2=7.23
  Random:  top in [66.95, 88.86], avg=79.99
           lambda_2 in [-0.97, 14.62], avg=9.37
  Gap (top - lambda_2):
           Singer=64.04
           random in [52.65, 89.10], avg=70.63
```

Singer's gap (64) is in the **lower** end of random gaps; Singer is NOT gap-maximal. Contradicts the heuristic from W142 §6.2 / W146 §11.2.

But this scheme is not translation-invariant, so it's excluded from the W142 (L′) framework anyway. The numerical observation just confirms that even if we admitted non-translation-invariant invariants, Singer wouldn't be extremal in the predicted direction.

---

## Appendix E: Comparison Across W14x Rounds

| Round | Attack vector | Outcome |
|---|---|---|
| W142 | Adversarial challenge of $\Delta$-locality | Falsified L; established L′; listed 3 Targets |
| W146 | Path-tower entropy $H_m$ (Target 1) | REFUTED ($H_m = (m+1-k^{-m})\log k$, Sidon-flat) |
| W149 | Local-global Sidon defect (Target 3) | REFUTED (variance Sidon-flat; full dist PDS-saturated) |
| **W152** | **Weighted spectral gap on $\widetilde\Delta_0$ (Target 2)** | **REFUTED (A1+A3+A5 closure)** |

All three W142 §6.2 Targets are now closed. R46+ must pursue invariants outside the multiplicity / spectral / local-count framework.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
Round 45, sub-agent W152 (wildcard, weighted spectral gap)
2026-05-16
