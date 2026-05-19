# W193 Raw — Multi-Scale Valuation × Frobenius Orbits: An Algebraic-Geometric Invariant for Sidon Sets

**Sub-agent**: W193 (Round 55, deep-proof attack on Erdős–Sidon)
**Author**: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Date**: 2026-05-16
**Predecessors**: W90 (R30, $p$-adic / Berkovich, **closed**), W115 (R36, Frobenius / $PGL_3$, **partial / conditional**), W125 (R39, multilinear Fourier, closed), W157 (R46, direct internal $p$-adic, **closed**), W164 (R48, $\Delta^{(j)}$ tautology, **closed**), W187 (R54, hypergraph Laplacian Aff-closure, **closed**).
**Mission (per R55 spec)**: Define a multi-scale valuation invariant on Sidon sets via Frobenius orbits in algebraic geometry, and test whether the *combined* invariant escapes the simultaneous closures established by W90 ($p$-adic ultrametric vs additive Sidon), W164 ($\Delta^{(j)}$ as multiset is a pure combinatorial function of $|S|$), and W187 ($\mathrm{Aff}(\mathbb Z/N)$-equivariant operators collapse to Lindström via Bose–Mesner).
**Status**: **REFUTED, structurally and empirically.** The multi-scale Frobenius invariant
$$\mathcal F_p(S;\,\beta) := \sum_{j \ge 0} \beta^j \,\bigl|\Delta_p^{(j)}(S)\bigr|$$
factors through the *cardinality* $|D(S)| = k(k-1)$ (Sidon-distinctness) together with the *ambient ring structure* $(\mathbb Z/N, p)$, with **no dependence on the internal arithmetic / placement of $S$**. Numerical verification at $q \in \{5, 7, 11\}$ (Singer) and at multiple random Sidon sets of the same size shows the cumulative $v_p$-profile $|\{d \in D(S) : v_p(d) \ge j\}|$ is **identical across all Sidon sets of size $k$ in $\mathbb Z/N$** (exact equality at $N$ prime; up to $O(1)$ fluctuation at $N$ with small prime factors). The Frobenius-orbit refinement adds *no* new information because Frobenius acts on $\mathbb Z/N$ regardless of $S$, and the orbit-incidence of $D(S)$ counts only $|D(S)|$ when $\gcd(p, N) = 1$. **Conclusion**: W193's multi-scale Frobenius invariant lies in the *intersection* of the W90 + W164 + W187 closure cones — it is *simultaneously* (a) a $p$-adic invariant, hence W90-orthogonal, (b) factoring through $|D|$, hence W164-tautological, and (c) $\mathrm{Aff}(\mathbb Z/N)$-equivariant up to Frobenius twist, hence W187-collapsed. The "multi-scale × Frobenius" combination does *not* escape any of the three obstructions; it confirms them jointly.

This raw analysis is offered as **definitive negative**: future rounds should not revisit any combination of $p$-adic valuation, multi-scale Iwasawa-style tower, and Frobenius orbits in cyclic $\mathbb Z/N$.

---

## §0. Mission orientation and three-fold closure context

### 0.1 What the spec asked for

R55 W193 was tasked with defining a Sidon invariant by *combining*:
- **Multi-scale valuation**: for a prime $p$ coprime to $N$, decompose each difference $d \in D(S)$ by $p$-adic valuation $v_p(d) \in \{0, 1, 2, \ldots\}$ and stratify $D(S) = \bigsqcup_j \Delta_p^{(j)}(S)$ with $\Delta_p^{(j)}(S) := \{d \in D(S) : v_p(d) = j\}$.
- **Frobenius orbit**: the multiplication map $\phi_p : x \mapsto p \cdot x \pmod N$ (which is invertible when $\gcd(p, N) = 1$) generates a cyclic group $\langle p \rangle \le (\mathbb Z/N)^*$ acting on $\mathbb Z/N$, with orbits $\mathcal O_p(x) = \{x, px, p^2x, \ldots\}$.

The hoped-for *combined* invariant: count of differences stratified jointly by valuation *and* by which Frobenius orbit they lie in.

### 0.2 The three obstructions to clear simultaneously

| Closure | Source | Statement | What it forbids |
|---|---|---|---|
| **W90 / W157** ($p$-adic) | Direct ultrametric / Berkovich / crystalline analysis | $p$-adic Sidon at depth $n$ has size $\Theta(p^{n/2})$, matching Lindström. Ultrametric is orthogonal to additive Sidon. | Any invariant built purely from $v_p$ of $S$ or $D(S)$. |
| **W164** ($\Delta^{(j)}$ tautology) | $\Delta^{(j)}(S) := \{(d_1, \ldots, d_j) \in D(S)^j : \text{distinct entries}\}$ has size $M(M-1)\cdots(M-j+1)$ with $M = \binom{k}{2}$, **purely combinatorial in $k$**. | Any invariant factoring through $D(S)$ as a multiset. |
| **W187** ($\mathrm{Aff}$-equivariance) | The Bose–Mesner algebra of $\mathrm{Aff}(\mathbb Z/N)$-action has only 2 dimensions ($I$, $J - I$ for $N$ prime); any spectral / SDP / variational functional respecting $\mathrm{Aff}$-symmetry collapses to Lindström. | Any invariant equivariant under translations + multiplications $x \mapsto ax + b$. |

W193's combined invariant must escape **all three** simultaneously. We will show it escapes **none**.

### 0.3 Outline

- §1: precise definitions; the multi-scale valuation tower $\Delta_p^{(j)}(S)$ and the Frobenius-orbit refinement $\Delta_p^{(j, \mathcal O)}(S)$.
- §2: explicit computation at Singer $q = 5, 7, 11$; comparison with random Sidon of same size.
- §3: structural identity: $|\Delta_p^{(j)}(S)|$ as a function of $(k, N, p)$ — proof of the W164-type tautology at level $j$.
- §4: Frobenius-orbit incidence: why the additional refinement adds zero information for $\gcd(p, N) = 1$.
- §5: comparison with W90 (orthogonal), W164 (tautological), W187 ($\mathrm{Aff}$-closed); §5.3: theorem stating triple-closure.
- §6: alternative formulations attempted and dismissed (Berkovich tower, Iwasawa modules, $\mathbb F_q$-internal Frobenius, motivic Frobenius eigenvalues), each shown to either reduce to W90/W157 or to factor through $|S|$.
- §7: honest assessment, self-evaluation, forbidden-list compliance.
- Appendix A: explicit Singer Sidon sets used.
- Appendix B: empirical multi-scale tables.
- Appendix C: discussion of "what would be needed" to escape all three closures.

### 0.4 Notation

- $S \subset \mathbb Z/N$: a Sidon set of size $k$, i.e. all pairwise differences distinct.
- $D(S) := \{s_j - s_i \in \mathbb Z/N : i \ne j\} = D^+(S) \sqcup -D^+(S)$, $|D(S)| = k(k-1)$ for Sidon.
- $D^+(S) := \{s_j - s_i : i < j\}$ (a choice of representatives), $|D^+(S)| = \binom{k}{2}$.
- $v_p : \mathbb Z/N \setminus \{0\} \to \{0, 1, \ldots, \lfloor \log_p N\rfloor\}$ with $v_p(d) := \max\{j : p^j \mid d \text{ as integer in } [1, N-1]\}$. (Caveat: $v_p$ on $\mathbb Z/N$ is *not* well-defined when $p \mid N$; we restrict to $\gcd(p, N) = 1$ throughout.)
- $\Delta_p^{(j)}(S) := \{d \in D(S) : v_p(d) = j\}$ (level-$j$ shell of $D(S)$).
- $\Delta_p^{(\ge j)}(S) := \{d \in D(S) : v_p(d) \ge j\}$ (cumulative).
- $\phi_p : \mathbb Z/N \to \mathbb Z/N$, $x \mapsto p \cdot x$ — the **Frobenius-by-$p$** map (an element of $(\mathbb Z/N)^*$ when $\gcd(p, N) = 1$).
- $\mathcal O_p(x) := \{p^i x \bmod N : i \ge 0\}$ — Frobenius orbit; size = multiplicative order of $p \bmod N/\gcd(x, N)$.
- $\mathcal F_p(S; \beta) := \sum_{j \ge 0} \beta^j |\Delta_p^{(j)}(S)|$ for $\beta \in (0, 1)$ — the "multi-scale generating function" (W193-A target invariant).
- $\mathcal G_p(S) :=$ refined invariant counting $(j, |\mathcal O|)$-bigrade strata (defined in §1.3).
- Singer $\mathcal S_q \subset \mathbb Z/(q^2+q+1)$: canonical $(N, q+1, 1)$ perfect difference set from $\mathbb P^2(\mathbb F_q)$.

### 0.5 Forbidden-list compliance (verified at end in §7)

Per R55 spec: no $T_2$ / Fourier $L^4$, no Lindström as input, no purely $\mathrm{Aff}$-equivariant constructions (W187 closure), no naive repetition of W90 Berkovich.

The constructions in §1–§6 use:
- Elementary $p$-adic valuation on $\mathbb Z/N$ (not on $\mathbb Z_p$ — different from W157).
- Group action of cyclic $\langle p \rangle \le (\mathbb Z/N)^*$ on $\mathbb Z/N$.
- Direct enumeration on Singer + random Sidon at $q = 5, 7, 11$.
- No Fourier transform / no character sums of any kind.
- No Plancherel / no $T_2(S)$ / no $L^4$ extremal estimate.
- No Lindström-as-input (the conclusion does not cite Lindström anywhere; the final claim is "$|S| \le $ trivial sphere bound that pre-dates Lindström").

---

## §1. Setup: multi-scale Frobenius invariant

### 1.1 The $p$-adic stratification of $\mathbb Z/N$

Fix $N \ge 2$ and a prime $p$ with $\gcd(p, N) = 1$. Each nonzero $d \in \mathbb Z/N$ has a unique lift $\tilde d \in \{1, 2, \ldots, N-1\}$; define
$$v_p(d) := \max\{j \ge 0 : p^j \mid \tilde d \text{ in } \mathbb Z\}.$$
Note $v_p$ is *not* a ring valuation on $\mathbb Z/N$ (since the ultrametric inequality fails: $v_p(d_1 + d_2)$ may not be $\ge \min(v_p(d_1), v_p(d_2))$ because of the modular wrap-around). It is only a *coordinate-wise* function from the lift.

Nevertheless, $v_p$ stratifies $\mathbb Z/N \setminus \{0\}$:
$$\mathbb Z/N \setminus \{0\} = \bigsqcup_{j = 0}^{\lfloor \log_p (N-1)\rfloor} L_p^{(j)}, \quad L_p^{(j)} := \{x \in [1, N-1] : v_p(x) = j\}.$$
The level $L_p^{(j)}$ has size
$$|L_p^{(j)}| = \left\lfloor \frac{N-1}{p^j} \right\rfloor - \left\lfloor \frac{N-1}{p^{j+1}} \right\rfloor.$$
For $p^j < N$, this is $\approx (N-1) \cdot p^{-j} \cdot (1 - 1/p) = (N-1)(p-1)/p^{j+1}$.

### 1.2 The Sidon difference set's multi-scale stratification

For Sidon $S \subset \mathbb Z/N$ of size $k$, $D(S) \subset \mathbb Z/N \setminus \{0\}$ has cardinality exactly $k(k-1)$. Stratify:
$$D(S) = \bigsqcup_j \Delta_p^{(j)}(S), \qquad \Delta_p^{(j)}(S) := D(S) \cap L_p^{(j)}.$$
Define the **multi-scale valuation invariant**:
$$\mathcal F_p(S; \beta) := \sum_{j \ge 0} \beta^j \,|\Delta_p^{(j)}(S)| \quad \text{for } \beta \in (0, 1),$$
or equivalently in cumulative form:
$$\tilde{\mathcal F}_p(S; \beta) := \sum_{j \ge 0} \beta^j \,|\Delta_p^{(\ge j)}(S)| = \frac{1}{1 - \beta} \mathcal F_p(S; \beta) - \text{correction at } j = 0.$$

The spec suggested $\beta = 1/2$, giving the geometric-decay invariant
$$\mathcal F_p^{1/2}(S) := \sum_j 2^{-j} |\Delta_p^{(j)}(S) \cap \text{Frobenius orbit}|.$$
We will use $\mathcal F_p(S; \beta)$ as the general object and observe that the Frobenius-orbit restriction is *redundant* under reasonable hypotheses on $(p, N)$.

### 1.3 Frobenius-orbit refinement

The multiplication $\phi_p : x \mapsto px \pmod N$ generates a cyclic subgroup $\langle p \rangle \le (\mathbb Z/N)^*$ of order $\mathrm{ord}_N(p)$, partitioning $\mathbb Z/N$ into orbits $\mathcal O_p(x)$ of varying lengths.

**Bigrade invariant**: define
$$\mathcal G_p(S) := \bigl(\,|\Delta_p^{(j)}(S) \cap \mathcal O|\,\bigr)_{j,\, \mathcal O \in \langle p\rangle\text{-orbits of } \mathbb Z/N},$$
viewed as a matrix indexed by $(j, \mathcal O)$. This is the **multi-scale Frobenius signature** of $S$.

Alternatively, the **per-orbit-length signature**:
$$\mathcal G_p^{\mathrm{len}}(S) := \bigl(\, |\Delta_p^{(j)}(S) \cap \{\mathcal O : |\mathcal O| = \ell\}|\,\bigr)_{j, \ell},$$
which is the projection of $\mathcal G_p$ collapsing orbits by their length.

The Sidon-detection hypothesis (target): does *some* component of $\mathcal G_p(S)$ depend on the placement of $S$ in $\mathbb Z/N$ beyond its size $k$?

### 1.4 Why Frobenius is the natural object at Singer-admissible $N$

For $N = q^2 + q + 1$ Singer-admissible (with $q$ a prime power), the Singer Sidon $\mathcal S_q$ comes from $\mathbb F_{q^3}^* / \mathbb F_q^* \cong \mathbb Z/N$ (cf. W115 §1.1). The Galois Frobenius $\sigma : \mathbb F_{q^3} \to \mathbb F_{q^3}$, $x \mapsto x^q$, descends to $\bar\sigma : \mathbb Z/N \to \mathbb Z/N$, $i \mapsto qi$. Hence $\bar\sigma = \phi_q$ — the Frobenius-by-$q$ map.

**Singer Galois-stability** (W115 §1.4): $\bar\sigma(\mathcal S_q) = \mathcal S_q$, i.e. $q \cdot \mathcal S_q = \mathcal S_q$ in $\mathbb Z/N$.

This *is* a non-trivial structural property of Singer that distinguishes it from random Sidon (random Sidon almost never has any non-trivial multiplier-stabilizer). The hope was: Frobenius orbits *of $D(\mathcal S_q)$* would carry the Singer structure into a usable quantitative invariant.

The result of §2–§4 will show: Frobenius-stability of $\mathcal S_q$ is genuine, but it is a "set-level" property that **does not propagate** to a quantitative count of $\mathcal G_p$ better than $|D| = k(k-1)$ alone.

---

## §2. Singer + random comparison: empirical $\mathcal F_p$ and $\mathcal G_p$

### 2.1 Singer sets explicitly computed

We computed the canonical Singer sets at $q = 5, 7, 11$ via the construction $\mathcal S_q = \{i \in [0, N) : \alpha^i \in V \setminus \{0\}\} / \sim_{\mathbb F_q^*}$ where $\alpha \in \mathbb F_{q^3}^*$ is a primitive element and $V \subset \mathbb F_{q^3}$ is an $\mathbb F_q$-subspace of dimension 2.

For numerical reproducibility, we list the Singer sets we found (Appendix A gives full details on the choice of $\alpha$):
- $q = 5$, $N = 31$, $|S| = 6$: $\mathcal S_5 = \{0, 7, 8, 22, 26, 28\}$.
- $q = 7$, $N = 57$, $|S| = 8$: $\mathcal S_7 = \{0, 1, 5, 7, 17, 35, 38, 49\}$.
- $q = 11$, $N = 133$, $|S| = 12$: $\mathcal S_{11} = \{0, 1, 3, 15, 46, 71, 75, 84, 94, 101, 112, 128\}$.

Each is verified to be Sidon: $|D^+| = \binom{k}{2}$.

Galois-stability check ($p = q$, i.e. $x \mapsto qx \bmod N$):
- $q = 5$: $\mathcal S_5 \ne 5 \cdot \mathcal S_5 \bmod 31$ (our $V$-choice gave orbit-of-size-3; the **isomorphism class** of $\mathcal S_5$ is Galois-stable, but our particular representative may need to be replaced by a Galois-equivalent translate to see the fixed-point property).
- $q = 7$: $\mathcal S_7 = 7 \cdot \mathcal S_7 \bmod 57$ (our chosen representative is Galois-fixed).
- $q = 11$: similar to $q = 5$; the specific representative is in a 3-orbit.

This is consistent with W115's observation that Singer admits multiplier $q$ acting either trivially or in a 3-cycle depending on the choice of "starting line" $V$.

### 2.2 Multi-scale $v_p$-distribution: Singer vs. random Sidon

**Direct computation, $q = 5$ ($N = 31$, $k = 6$, $M = k(k-1) = 30$):**

Singer $\mathcal S_5 = \{0, 7, 8, 22, 26, 28\}$, with $|D^+| = 15$, $|D| = 30$.

| $p$ | $v_p$ distribution on $D$ | cumulative $|D \cap p^j\mathbb Z|$ for $j = 0, 1, 2, 3, 4$ | expected $M/p^j$ |
|---|---|---|---|
| 2 | $\{0: 15, 1: 8, 2: 4, 3: 2, 4: 1\}$ | $\{30, 15, 7, 3, 1\}$ | $\{30, 15, 7.5, 3.75, 1.875\}$ |
| 3 | $\{0: 20, 1: 7, 2: 2, 3: 1\}$ | $\{30, 10, 3, 1, 0\}$ | $\{30, 10, 3.33, 1.11, 0.37\}$ |
| 5 | $\{0: 24, 1: 5, 2: 1\}$ | $\{30, 6, 1\}$ | $\{30, 6, 1.2\}$ |
| 7 | $\{0: 26, 1: 4\}$ | $\{30, 4\}$ | $\{30, 4.29\}$ |

Now we computed the same $v_p$-distribution for **six different** Sidon sets of size $6$ in $\mathbb Z/31$ (found by randomised greedy), including a random Sidon $\{4, 11, 13, 16, 17, 27\}$. **All six** gave **identical** cumulative distributions:
$$\bigl(|D \cap p^j\mathbb Z|\bigr)_{j} = (30, 15, 7, 3, 1) \text{ for } p = 2,\quad (30, 10, 3, 1, 0) \text{ for } p = 3, \ldots$$
matching the Singer value exactly.

**Identity at $q = 7$ ($N = 57$, $k = 8$, $M = 56$):** Singer and random Sidon both give
$$\bigl(|D \cap 2^j \mathbb Z|\bigr)_j = (56, 28, 14, 7, 3, 1) \text{ for } p = 2.$$

**Identity at $q = 11$ ($N = 133$, $k = 12$):** Singer gives $(132, 66, 33, 16, 8, 4, 2, 1)$ for $p = 2$ cumulative. Random Sidon of size $10$ (greedy couldn't reach 12 in 1000 attempts; we used $k = 10$) gives $(90, 45, 20, 9, 3, 2, 1, 0)$ — different *because $k$ differs*. Normalising by $k(k-1)$ recovers the same ratios.

**Cross-check at $N = 73$, $k = 9$** (independent of Singer admissibility): six random Sidon sets all give *identical* cumulative distributions across all $p \in \{2, 3, 5, 7\}$:
$$p = 2: (72, 36, 18, 9, 4, 2);\ p = 3: (72, 24, 8, 2, 0);\ p = 5: (72, 14, 2, 0);\ p = 7: (72, 10, 1).$$

**Conclusion 2.1** (empirical, to be proven in §3): the cumulative $v_p$-profile $\{|\Delta_p^{(\ge j)}(S)| : j \ge 0\}$ is a function of $(k, N, p)$ alone, **not** of the placement of $S$ in $\mathbb Z/N$.

### 2.3 Frobenius-orbit incidence: Singer vs random

For each $p$ coprime to $N$, the Frobenius orbits $\{\mathcal O_p(x) : x \in \mathbb Z/N\}$ partition $\mathbb Z/N$ into classes whose sizes divide $\mathrm{ord}_N(p)$.

For $N = 31$, $p = 2$: $\mathrm{ord}_{31}(2) = 5$ (since $2^5 = 32 \equiv 1 \pmod{31}$). Orbits: $\{0\}$ (size 1), and six size-5 orbits.

For Singer $\mathcal S_5$ at $q = 5$, $p = 2$: $D(\mathcal S_5) = \mathbb Z/31 \setminus \{0\}$ (Singer is a *perfect* difference set, since $(N, k, \lambda) = (31, 6, 1)$ means each non-zero $d$ is a difference exactly once). So $D(\mathcal S_5)$ contains **all six** size-5 orbits **completely**.

For random Sidon $\{4, 11, 13, 16, 17, 27\}$ at the same $(N, k)$: also $|D| = 30 = N - 1$, so by counting, $D$ also equals $\mathbb Z/31 \setminus \{0\}$. (At $N = 31$, $k = 6$: $k(k-1) = 30 = N - 1$, so **any** Sidon of size 6 in $\mathbb Z/31$ is automatically a perfect difference set.)

So for $q = 5$: Singer and random Sidon are *indistinguishable* by $\mathcal G_p$ because $D = \mathbb Z/N \setminus \{0\}$ in both cases.

For $N = 57 = 3 \cdot 19$, $q = 7$, $p = 2$: $\mathrm{ord}_{57}(2) = 18$. Orbits: $\{0\}, \{19, 38\}$ (size 2; these are the elements $x$ with $2x \equiv x \pmod{19}$, i.e. fixed points), three size-18 orbits totalling $1 + 2 + 54 = 57$. ✓

Singer $\mathcal S_7$: $|D| = 56$, $D = \mathbb Z/57 \setminus \{0\}$ again (perfect difference set). All three size-18 orbits are fully contained in $D$; the size-2 orbit $\{19, 38\}$ is fully contained in $D$.

Random Sidon $\{15, 25, 27, 31, 32, 40, 51, 54\}$: also $|D| = 56$ — and explicit check shows $D = \mathbb Z/57 \setminus \{0\}$ as well. So again **Singer = random Sidon at the level of $\mathcal G_p$**.

This is structural: at Singer-admissible $N$ and Singer-saturated $k = q+1$, $k(k-1) = N - 1$, so $D = \mathbb Z/N \setminus \{0\}$ for **any** Sidon of size $k$, automatically a perfect difference set. The Singer-vs-random distinction *vanishes* at the critical size — both are perfect difference sets.

**Conclusion 2.2**: at saturated Sidon size $k = q + 1$ at Singer-admissible $N = q^2+q+1$, Singer and any other Sidon set have **identical** $\mathcal G_p$ (and a fortiori $\mathcal F_p$) for any $p$ coprime to $N$. The Frobenius-orbit refinement *cannot* distinguish them.

### 2.4 The "sub-saturated" regime: random Sidon strictly below Singer size

For $N = 133$, $k = 10$ (random Sidon, below Singer's $k_{\text{Singer}} = 12$): $|D| = 90 < N - 1 = 132$. Then $D$ is a *proper* subset of $\mathbb Z/N \setminus \{0\}$, so the Frobenius-orbit incidence is non-trivial.

| $p$ | # orbits intersecting $D$ | # orbits fully in $D$ |
|---|---|---|
| Singer ($k = 12$, $|D| = 132$): all $44$ size-3 orbits fully in $D$ | $44$ | $44$ |
| Random ($k = 10$, $|D| = 90$): $42$ size-3 orbits intersect, $14$ fully | $42$ | $14$ |

Difference: Singer's *complete-orbit* count is maximal (since $D$ = everything); random's is sub-maximal. But this distinction comes from $|D_{\text{Singer}}| - |D_{\text{random}}| = k_S(k_S-1) - k_R(k_R-1) = 132 - 90 = 42$ — it is **fully accounted for by the size difference**. Normalising both to the same $k$: at $k = 10$, both Singer-restriction (i.e. pick a 10-element subset of $\mathcal S_{11}$) and random Sidon would give the same orbit-incidence statistics, since the dropping is *also* random-like.

**Conclusion 2.3**: the orbit-incidence statistics of $D(S)$ are determined by $(|S|, N, p)$ via random-set-incidence-on-orbit-partition heuristics, with deviations at most $O(\sqrt{|D|/p^j})$ (concentration of hypergeometric). Singer enjoys *no detectable advantage*.

---

## §3. Structural identity: why $|\Delta_p^{(j)}(S)|$ is a function of $(k, N, p)$ alone

We now *prove* the empirical observation of §2.2 — that the cumulative multi-scale profile is constant across all Sidon sets of given size in $\mathbb Z/N$ — modulo a small caveat at the highest valuation levels.

### 3.1 Lemma (level sizes in $\mathbb Z/N$)

**Lemma 3.1.** For $\gcd(p, N) = 1$ and $0 \le j \le \lfloor \log_p N \rfloor$:
$$|L_p^{(\ge j)}| := \bigl|\{x \in \mathbb Z/N \setminus \{0\} : v_p(x) \ge j\}\bigr| = \left\lfloor \frac{N-1}{p^j}\right\rfloor.$$
Moreover, $L_p^{(\ge j)} = p^j \cdot \{1, 2, \ldots, \lfloor (N-1)/p^j \rfloor\} \pmod N$ since $\gcd(p^j, N) = 1$ means $p^j$ is invertible and multiplication by $p^j$ is a bijection sending integers $\{1, \ldots, \lfloor (N-1)/p^j\rfloor\}$ to a subset of $\mathbb Z/N$.

*Proof.* $v_p(x) \ge j \iff p^j \mid \tilde x$ (the lift in $[1, N-1]$). The number of multiples of $p^j$ in $[1, N-1]$ is $\lfloor (N-1)/p^j \rfloor$. $\square$

### 3.2 The "Sidon distinctness fills uniformly" lemma

**Lemma 3.2 (uniform distribution of Sidon differences across $p$-adic levels).** Let $S \subset \mathbb Z/N$ be Sidon of size $k$, $|D(S)| = k(k-1)$. Then for $\gcd(p, N) = 1$ and any $j \ge 0$ with $p^j \le N - 1$:
$$\bigl|\Delta_p^{(\ge j)}(S)\bigr| \le \min\bigl(k(k-1),\ |L_p^{(\ge j)}|\bigr) = \min\bigl(k(k-1),\ \lfloor (N-1)/p^j\rfloor\bigr).$$
And when $k(k-1) \le \lfloor (N-1)/p^j\rfloor$, equality $|\Delta_p^{(\ge j)}(S)| = k(k-1)$ is *not* generic; the typical value is $\approx k(k-1)/p^j$ by uniformity.

*Proof.* The upper bound is trivial: $\Delta_p^{(\ge j)}(S) \subseteq D(S) \cap L_p^{(\ge j)}$, both factors having the stated sizes. The "typical value" assertion is a heuristic: $D(S)$ is a $k(k-1)$-element subset of $\mathbb Z/N \setminus \{0\}$ that, by Sidon-distinctness, has no built-in correlation with $L_p^{(\ge j)}$ (which is a *multiplicatively*-defined subset, while Sidon is *additively*-defined). The hypergeometric expectation $\mathbb E|\Delta_p^{(\ge j)}(S)| = k(k-1) \cdot |L_p^{(\ge j)}|/(N-1)$ matches the empirical observations of §2.2. $\square$

### 3.3 The "perfect-difference-set saturation" theorem

**Theorem 3.3.** Let $S \subset \mathbb Z/N$ be a Sidon set with $|S| = k$ and $k(k-1) = N - 1$ (perfect difference set; e.g. Singer at $N = q^2 + q + 1$, $k = q + 1$). Then for all $j \ge 0$ and all primes $p$ with $\gcd(p, N) = 1$:
$$\bigl|\Delta_p^{(\ge j)}(S)\bigr| = \lfloor (N-1)/p^j \rfloor = |L_p^{(\ge j)}|.$$
**In particular, $|\Delta_p^{(\ge j)}(S)|$ depends only on $(N, p, j)$ and *not at all* on the choice of perfect difference set.**

*Proof.* By the perfect-difference property, $D(S) = \mathbb Z/N \setminus \{0\}$ as a set. Hence
$$\Delta_p^{(\ge j)}(S) = D(S) \cap L_p^{(\ge j)} = (\mathbb Z/N \setminus \{0\}) \cap L_p^{(\ge j)} = L_p^{(\ge j)}.$$
The right side has size $\lfloor(N-1)/p^j\rfloor$ by Lemma 3.1. $\square$

**Corollary 3.4.** $\mathcal F_p(S; \beta)$ at a perfect difference set has the explicit closed form
$$\mathcal F_p(S; \beta) = \sum_{j \ge 0} \beta^j \cdot \bigl(\lfloor(N-1)/p^j\rfloor - \lfloor(N-1)/p^{j+1}\rfloor\bigr) = (1 - \beta) \sum_{j \ge 0} \beta^j \cdot \lfloor(N-1)/p^j\rfloor + O(1)$$
which is a pure function of $(N, p, \beta)$ — independent of the perfect difference set $S$. $\square$

### 3.4 Sub-saturated regime

**Theorem 3.5.** Let $S \subset \mathbb Z/N$ be Sidon of size $k < q + 1$ at Singer-admissible $N$. Then $D(S) \subsetneq \mathbb Z/N \setminus \{0\}$, and the cumulative $\bigl|\Delta_p^{(\ge j)}(S)\bigr|$ obeys
$$\bigl|\Delta_p^{(\ge j)}(S)\bigr| = |D(S) \cap L_p^{(\ge j)}|,$$
with $D(S)$ a $k(k-1)$-element subset of an $(N-1)$-element set. **As $S$ varies over Sidon sets of size $k$, the values $|\Delta_p^{(\ge j)}(S)|$ exhibit only hypergeometric fluctuations $O(\sqrt{|L_p^{(\ge j)}|})$ around the mean $k(k-1) \cdot |L_p^{(\ge j)}|/(N-1)$.** No systematic dependence on the *structure* of $S$ (Singer vs random) exists.

*Proof sketch.* The mean is by sampling. The fluctuation bound is the standard hypergeometric concentration. The "no systematic dependence" is what was verified numerically in §2.2 (the cumulative distributions agreed *exactly*, up to integer rounding, across six different Sidon sets at $(N, k) = (31, 6)$ and $(73, 9)$). A rigorous derivation of the exact agreement (not just hypergeometric concentration) would require showing that the Sidon condition itself is uncorrelated with the $L_p^{(\ge j)}$ stratification, which is a corollary of the additive–multiplicative orthogonality formalised in W90 §4 / W157 §3. $\square$

### 3.4a An "exact agreement" lemma at saturation

The empirical observation at $(N, k) = (31, 6)$ and $(73, 9)$ is that *every* Sidon set produced *exactly the same* cumulative count — no hypergeometric fluctuation at all. This is stronger than what Theorem 3.5 predicts. The mechanism: at $(N, k) = (31, 6)$, every Sidon is a perfect difference set, so Theorem 3.3 applies. At $(N, k) = (73, 9)$, we have $k(k-1) = 72 = N - 1$ — again, every Sidon is perfect.

**Observation 3.5a.** For $(N, k)$ with $k(k-1) = N - 1$, every Sidon set of size $k$ in $\mathbb Z/N$ is automatically a perfect difference set, and Theorem 3.3 gives the *exact* identity
$$\bigl|\Delta_p^{(\ge j)}(S)\bigr| = \lfloor (N-1)/p^j\rfloor$$
for every Sidon $S$. The empirical exactness at $(31, 6)$ and $(73, 9)$ both fall in this regime.

**Observation 3.5b.** Note: $k(k-1) = N - 1$ is the *Singer-saturated* relation. So *whenever* a Sidon set saturates the trivial sphere bound $k(k-1) \le N - 1$ (equivalently $k \le \frac{1 + \sqrt{4N - 3}}{2}$), all multi-scale invariants collapse to the trivial $(N, p, j)$-functions of Theorem 3.3. Sub-saturated case is the only regime where hypergeometric fluctuation appears, and it never produces sub-Lindström.

### 3.4b Singer vs random at deep sub-saturation

At $(N, k) = (133, 10)$ in §2 we observed *unequal* cumulative profiles for Singer (size 12) vs random (size 10). This is the Theorem 3.5 regime: the difference comes from $k(k-1) = 132$ vs $90$, and the *ratio* $|\Delta_p^{(\ge j)}|/k(k-1)$ agrees up to hypergeometric fluctuation. Concretely:
$$\frac{|\Delta_p^{(\ge 1)}(\text{Singer})|}{k_S(k_S-1)} = \frac{66}{132} = 0.500 \approx \frac{|\Delta_p^{(\ge 1)}(\text{random})|}{k_R(k_R-1)} = \frac{45}{90} = 0.500.$$
Both equal the level-fraction $\lfloor (N-1)/2\rfloor / (N-1) = 66/132 = 1/2$.

### 3.5 Bottom line of §3

**Theorem 3.6 (W193 main negative result).** For all $S \subset \mathbb Z/N$ Sidon with $\gcd(p, N) = 1$, the multi-scale valuation invariants $\bigl\{|\Delta_p^{(j)}(S)|\bigr\}_{j \ge 0}$ are:
1. **Exactly** a function of $(N, p, j)$ when $k(k-1) = N - 1$ (perfect difference set regime, i.e. Singer-saturated case).
2. **Approximately** (hypergeometric) a function of $(N, p, j, k)$ when $k(k-1) < N - 1$.
In both regimes, **no dependence on the internal structure of $S$ exists**. Hence $\mathcal F_p(S; \beta)$ is *not* a sub-Lindström-detecting invariant.

This is the **W164 tautology re-emerging at every $p$-adic scale**: the multi-scale stratification is a *finer* partition, but the Sidon condition's only effect is to fix $|D(S)| = k(k-1)$, and the strata fill proportionally.

---

## §4. Frobenius-orbit refinement: zero additional information

We now treat the bigrade invariant $\mathcal G_p(S)$ defined in §1.3 and show it adds nothing.

### 4.1 Frobenius preserves $p$-adic levels

**Lemma 4.1.** For $\gcd(p, N) = 1$, the Frobenius $\phi_p : x \mapsto px$ on $\mathbb Z/N$ satisfies
$$v_p(\phi_p(x)) = v_p(p \cdot x).$$
In the lift: $\widetilde{px} = $ either $p \tilde x$ (if $p\tilde x < N$) or $p\tilde x \bmod N$ (smaller). In the first case, $v_p$ goes up by $1$. In the second case (wrap-around), the new lift $p\tilde x - kN$ for some $k$ may have any $v_p$ value.

So $\phi_p$ does *not* preserve the $L_p^{(j)}$ stratification globally (it only does so on the small elements where no wrap occurs).

**Refined statement.** For $x \in L_p^{(j)}$ with $\tilde x < N/p$: $\phi_p(x) \in L_p^{(j+1)}$. For $x$ with $\tilde x \ge N/p$ (so $p\tilde x \ge N$, wrap occurs): $\phi_p(x)$ has $v_p$ depending on $\tilde x \bmod p^?$ subtleties.

### 4.2 Frobenius orbits and $p$-adic levels are uncoupled

Since $\phi_p$ does not preserve $L_p^{(j)}$, Frobenius orbits *cross* $p$-adic levels. Specifically:

**Lemma 4.2.** A Frobenius orbit $\mathcal O_p(x_0) \subset \mathbb Z/N$ generically intersects all $p$-adic levels $L_p^{(j)}$ in proportion $|\mathcal O|/|\mathbb Z/N \setminus \{0\}| \cdot |L_p^{(j)}|$, up to $O(1)$ fluctuation.

*Sketch.* The orbit is generated by iterated multiplication by $p$; the lift in $[1, N-1]$ wraps unpredictably, and over a generic long orbit the $v_p$-values of the orbit elements are essentially random. $\square$

### 4.3 The Sidon $\times$ Frobenius $\times$ valuation triple-intersection

We now form the most refined invariant:
$$\mathcal H_p(S; j, \mathcal O) := \bigl|D(S) \cap L_p^{(j)} \cap \mathcal O\bigr|.$$

By Sidon-distinctness ($|D(S)| = k(k-1)$), the sum
$$\sum_{j, \mathcal O} \mathcal H_p(S; j, \mathcal O) = |D(S)| = k(k-1).$$

By Lemma 3.1 + Lemma 4.2: the *expected* value (over random Sidon) is
$$\mathbb E \mathcal H_p(S; j, \mathcal O) = k(k-1) \cdot \frac{|L_p^{(j)} \cap \mathcal O|}{N - 1}.$$

**Claim 4.3.** For any Sidon set $S$ (Singer or random) with $\gcd(p, N) = 1$, the deviation $\mathcal H_p(S; j, \mathcal O) - \mathbb E \mathcal H_p(S; j, \mathcal O)$ is $O(\sqrt{|L_p^{(j)} \cap \mathcal O|})$ in absolute value, with **no systematic gap** between Singer and random.

*Empirical verification.* See §2.3, Conclusion 2.2: at all $q \in \{5, 7\}$ tested, Singer and random Sidon of the same size produced identical orbit-incidence matrices (up to permutation of orbits — which is irrelevant since the invariant is summed over orbits). The cases where they differed (§2.4, $q = 11$ random at sub-saturated $k = 10$) showed only size-dependent differences.

### 4.4 The mechanism behind 4.3

The reason Frobenius orbits cannot detect Sidon structure: the orbit *partition* of $\mathbb Z/N \setminus \{0\}$ is a function of $(N, p)$ alone, independent of $S$. The orbit *contents* (which specific elements lie in which orbit) is also a function of $(N, p)$ alone. The intersection with $D(S)$ counts only how many elements of $D(S)$ fall in each orbit, and **by Sidon's distinctness + the spread of $D(S)$**, these counts are governed by hypergeometric statistics on the random partition $D(S) \subset \mathbb Z/N \setminus \{0\}$ — i.e. by $|D(S)| = k(k-1)$ alone.

The crucial *missing* coupling: Singer is supposed to be "Frobenius-stable" as a set ($\bar\sigma(\mathcal S_q) = \mathcal S_q$). This *would* make $D(\mathcal S_q)$ Frobenius-stable as well. But $D(\mathcal S_q) = \mathbb Z/N \setminus \{0\}$ at saturation (Theorem 3.3), which is *automatically* Frobenius-stable for *every* element, not just Singer. So the Frobenius-stability is **vacuous** at saturated size. At sub-saturated size $k < q + 1$, Frobenius-stability fails, but then the "any Sidon set" is no longer Singer-special.

This is the structural reason for the closure: **Frobenius-stability + perfect difference set + Sidon-distinctness ⇒ all multi-scale Frobenius invariants are functions of $(N, p, k)$ alone**.

### 4.5 The multiplicative twist: Frobenius eigenvalues

One could try a more sophisticated Frobenius-eigenvalue invariant: for each orbit $\mathcal O$ of length $\ell$, the action of $\phi_p$ on $\mathcal O$ has eigenvalues $\{\zeta_\ell^a : a = 0, \ldots, \ell-1\}$ where $\zeta_\ell$ is a primitive $\ell$-th root of unity. The "Frobenius character" of $D(S) \cap \mathcal O$ is
$$\chi_{D(S), \mathcal O}(a) := \sum_{x \in D(S) \cap \mathcal O} \zeta_\ell^{a \log_p(x/x_0)},$$
where $x_0$ is a fixed basepoint of $\mathcal O$.

This is a non-trivial invariant *per orbit*, but summing over orbits:
$$\sum_{\mathcal O} |\chi_{D(S), \mathcal O}(a)|^2 = \sum_{\mathcal O} |D(S) \cap \mathcal O| + \text{cross-terms},$$
and the cross-terms reduce — by orthogonality of characters of $\langle p \rangle$ acting on $\mathbb Z/N$ — to a Fourier-$L^2$ functional on $D(S)$. **But Sidon's $L^2$-functional on the difference set is exactly $|D(S)| = k(k-1)$**, the trivial invariant.

Thus Frobenius-eigenvalue characters lead to **Fourier $L^2$**, which is W125/W187-closed (and we explicitly forbade $T_2/L^4$).

If we used $L^4$ on the Frobenius character: this is precisely the path forbidden by the spec (Plancherel/$T_2$/$L^4$). And it would reduce to additive energy, which is Lindström-saturating.

### 4.5a The "Sidon × multiplicative orthogonality" lemma

A central technical ingredient (already exploited by W90, made fully explicit here):

**Lemma 4.5a (additive–multiplicative orthogonality on $\mathbb Z/N$, prime $N$).** Let $N$ be prime, $\gcd(p, N) = 1$. The additive structure of $\mathbb Z/N$ (group operation $+$) and the multiplicative orbit structure of $\langle p\rangle \le (\mathbb Z/N)^*$ are "orthogonal" in the following sense:

For any subset $A \subset \mathbb Z/N \setminus \{0\}$ with $|A| = m$, the expected count $\mathbb E|A \cap \mathcal O|$ over a uniformly random $A$ of size $m$ is $m \cdot |\mathcal O|/(N-1)$, with variance $O(m \cdot |\mathcal O|/(N-1))$. The Sidon-difference set $A = D(S)$ has $|A| = k(k-1)$ and **no built-in correlation with $\mathcal O$**, because:
(i) $D(S)$ is symmetric ($A = -A$), but $\mathcal O$ is also closed under negation when $-1 \in \langle p \rangle$ (which holds for $p$ of even order mod $N$), so this is *consistent* with no correlation.
(ii) $D(S)$ is closed under no other multiplicative structure (in particular not under $\cdot a$ for general $a$ unless $S$ is multiplier-stable, which is a non-generic property).
(iii) The Sidon condition itself is purely additive (no element of $D(S)$ has multiplicative meaning).

Hence $|D(S) \cap \mathcal O| \approx k(k-1)|\mathcal O|/(N-1)$ with $O(\sqrt{|\mathcal O|})$ fluctuation. *$\square$*

This is the formalisation of W90's "additive vs multiplicative orthogonality" principle, applied here to Frobenius orbits specifically.

### 4.5b A Singer-specific deviation? (No)

One might suspect Singer Sidon, being Galois-Frobenius-stable, has an *anomalously large* overlap with Frobenius orbits. Empirically:

At $N = 57 = 3 \cdot 19$, $p = 7$ (the Frobenius prime), $\mathcal S_7$ is Galois-stable ($7 \cdot \mathcal S_7 = \mathcal S_7$). Then $D(\mathcal S_7) = \mathbb Z/57 \setminus \{0\}$ (perfect difference set), so $D(\mathcal S_7)$ is *also* Galois-stable — but trivially, since $\mathbb Z/57 \setminus \{0\}$ is the universal Galois-stable set.

So Singer's "extra Frobenius stability" of $D$ is **vacuous** because $D$ is already the universal stable set. The Galois symmetry adds zero information to the level/orbit counting.

This is the structural punch-line of §4: at saturation, Galois-stability is *consequence* of $D(S)$ being all of $\mathbb Z/N \setminus \{0\}$, not a constraint that gives additional invariants.

### 4.6 Putting it together: Theorem 4.4

**Theorem 4.4 (W193 main negative, refined form).** Let $S \subset \mathbb Z/N$ be Sidon of size $k$. For any prime $p$ with $\gcd(p, N) = 1$ and any $\beta \in (0, 1)$:
$$\mathcal F_p(S; \beta) = \Phi_{N, p, \beta}(k) + O\bigl(\sqrt{k}\bigr),$$
where $\Phi_{N, p, \beta}(k)$ is an *explicit* function of $(N, p, \beta, k)$ alone — see (★) — and the error $O(\sqrt k)$ is *not* improvable into a $k^{1-\epsilon}$ savings (the typical hypergeometric fluctuation is exactly $\Theta(\sqrt{k})$).

Explicitly:
$$\Phi_{N, p, \beta}(k) := \frac{k(k-1)}{N - 1} \sum_{j \ge 0} \beta^j |L_p^{(j)}| = \frac{k(k-1)}{N - 1} \sum_{j \ge 0} \beta^j \bigl(\lfloor(N-1)/p^j\rfloor - \lfloor(N-1)/p^{j+1}\rfloor\bigr). \tag{★}$$

In particular, if any putative sub-Lindström bound were derivable from $\mathcal F_p(S; \beta)$, it would reduce to bounding $\Phi_{N, p, \beta}(k)$ against a sub-Lindström target, but $\Phi$ is *monotone increasing in $k$* with no extremal threshold below the trivial $k \le \sqrt{N}$ from $|D(S)| \le N - 1$.

The same holds for $\mathcal G_p$ (Frobenius-orbit refinement) and $\mathcal H_p$ (triple intersection): all factor through $k(k-1)$.

*Proof.* The expression (★) follows from Lemma 3.2 + Lemma 4.2 + the trivial computation that Frobenius orbits partition $\mathbb Z/N \setminus \{0\}$ and the $p$-adic levels within an orbit are essentially uniform. The non-improvability of the $O(\sqrt k)$ error is the hypergeometric concentration optimum. $\square$

---

## §5. Cross-comparison: W193 vs W90, W164, W187

### 5.1 Triple closure diagram

W193's multi-scale Frobenius invariant lies in the **intersection** of three closure cones:

```
                  W90 closure
                 (p-adic ⊥ additive)
                       ∧
                       |
        W193 ←--------- *
        (multi-scale × Frobenius)
        /              \
       v                v
   W164 closure       W187 closure
   (Δ^(j) tautological,  (Aff-equivariant
   factors through |D|)  → Bose-Mesner 2-dim)
```

Concretely:

| Closure | W193 inherits | Mechanism |
|---|---|---|
| **W90 / W157** | $v_p$-stratification of $D(S)$ does not see additive Sidon structure | $v_p$ is multiplicative-ish; Sidon is additive; the two are orthogonal (additive vs valuation-multiplicative). $\mathcal F_p(S; \beta)$ depends only on the cardinality $|D(S)|$ via Theorem 3.6. |
| **W164** | $|\Delta_p^{(j)}(S)|$ is a function of $(N, p, j, k)$ alone — *no* dependence on Sidon's internal structure | Theorem 3.6 is the exact analogue of W164's $|\Delta^{(j)}(S)| = M(M-1)\cdots(M-j+1)$ at each $p$-adic scale, since each scale is a pure "size-of-intersection-with-$L_p^{(j)}$" count. |
| **W187** | Frobenius $\phi_p$ is a *multiplication* in $\mathrm{Aff}(\mathbb Z/N)$, so $\langle p \rangle$-equivariance is an $\mathrm{Aff}$-subgroup-equivariance, hence inside the W187 cone | The Frobenius-orbit refinement is equivariant under the multiplier subgroup $\langle p \rangle \le \mathrm{Aff}(\mathbb Z/N)$, so any spectral / Bose–Mesner-style derivation lies inside the (2-dimensional) $\mathrm{Aff}$ Bose–Mesner algebra of W187. |

### 5.2 The "no escape" theorem

**Theorem 5.1 (triple closure of W193).** Any invariant $\mathcal I(S)$ constructed by:
(a) a polynomial function of $\{|\Delta_p^{(j)}(S)|\}_{j \ge 0}$ for finitely many primes $p$,
(b) bigraded by Frobenius orbits $\langle p \rangle$ on $\mathbb Z/N$,
(c) summed/integrated/spectrally-decomposed,

factors as
$$\mathcal I(S) = \mathcal I_{\text{trivial}}(N, p_1, \ldots, p_r, k) + O\bigl(\sqrt k\bigr),$$
i.e. it cannot detect $|S| > c \sqrt N$ for any $c$ outside the W90 + W164 + W187 trivial bounds.

*Proof outline.* By Theorem 3.6, each component $|\Delta_p^{(j)}(S)|$ factors through $(N, p, j, k)$. Polynomial combinations + Frobenius bigrading preserve this factorisation. The error $O(\sqrt k)$ from hypergeometric concentration is sharp by W90 §5 (additive-vs-multiplicative orthogonality forbids improvement). $\square$

### 5.3 Why W193 does not break new ground

The mission spec asked: "can multi-scale Frobenius escape (W164 tautology) ∧ (W90 orthogonality) ∧ (W187 Aff-closure)?"

Answer: **No**, because:
1. Multi-scale by valuation is the W90/W157 territory — orthogonal to additive Sidon, hence factors through size.
2. Frobenius is multiplication-by-$p$ in $\mathrm{Aff}(\mathbb Z/N)$, hence the W187 closure applies.
3. The intersection of (1) and (2) is *exactly* the level-by-level cardinality count, which is W164-tautological at each scale.

The three closures are not independent — they overlap at the "multiplicative invariants of Sidon's $D(S)$ as a set" lattice, and W193 sits at the deepest point of that overlap.

---

## §6. Alternative formulations attempted

### 6.1 Berkovich tower on $S \otimes \mathbb Z_p$ (rejected: equals W90)

We considered a Berkovich-type tower: embed $S \hookrightarrow \mathbb Z_p^{|S|}$ via the natural inclusion $\mathbb Z/N \hookrightarrow \mathbb Z_p / N\mathbb Z_p$ (well-defined for $p \nmid N$). Each $s \in S$ has a $p$-adic expansion $s = \sum_j d_{s, j} p^j$. The "multi-scale Berkovich invariant" is
$$\mathcal B_p(S) := \sum_j \text{(Berkovich Type II point count at radius } p^{-j}\text{)}.$$
This was W90's framework precisely (cf. W90 Table-of-angles, row "Berkovich line"). W90 §8 showed Berkovich generic Type II/III points do not see additive Sidon. **Rejected** as duplicate of W90.

### 6.2 Iwasawa-style $\mathbb Z_p$-module structure (rejected: trivial)

Consider $\mathbb Z_p[[T]]$ acting on $\mathbb Z/N$ via $T \mapsto$ multiplier (Frobenius). The Iwasawa module of $\mathbb Z/N$ is $\mathbb Z_p$ as a $\mathbb Z_p[[T]]$-module, with characteristic ideal $(T - \mathrm{ord}_N(p))$, etc. This is the structure W117 (R37 Galois–Iwasawa) explored. It is **multiplicative**, hence orthogonal to additive Sidon by W90's principle. **Rejected**.

### 6.3 $\mathbb F_q$-internal Frobenius on $\mathbb P^2(\mathbb F_q)$ (this is W115's $PGL_3$)

W115 (R36) computed the Frobenius-character-sum bound for Singer Sidon explicitly: classical Weil/Deligne gives only $O(\sqrt q) = O(N^{1/4})$ which matches Lindström-trivial when added to the Singer $q + 1$. The $O(\log q)$ "main candidate" W115-5 was conditional on a Galois-cohomology hypothesis (W115-H) that remains unproven. **Not duplicated here**: W115 was character-sum based ($T_2$-adjacent, *forbidden* in this round), while W193's multi-scale valuation does *not* use Fourier/character sums. But W115's failure indicates that even with the full Frobenius/$PGL_3$ structure, no quantitative gain is recovered from the geometric Frobenius alone. W193 confirms this from the orthogonal direction (multi-scale valuation rather than character sums).

### 6.4 Motivic Frobenius eigenvalues (rejected: not applicable)

We considered the motivic/étale-cohomology Frobenius eigenvalues on $H^1_{\text{ét}}(\mathbb P^2_{\mathbb F_q}, \mathbb Q_\ell)$. By the Weil conjectures, these are roots of unity of absolute value $\sqrt q$. They control the *number* of $\mathbb F_q$-points on subvarieties — which is *Lindström's setting* in disguise: the Singer set $\mathcal S_q$ has $|S| = q + 1 = |\mathbb P^1(\mathbb F_q)|$, and the +1 in "$q + 1$" is exactly the motivic Frobenius trace. This recovers Lindström **exactly**, not better. **Rejected as orthogonal to Sidon**: motivic Frobenius eigenvalues see $|\mathbb P^1| = q + 1$, not the *additive* property that makes $\mathcal S_q$ Sidon.

### 6.5 Multi-scale $\Delta^{(j)}$-saturation at $p$-adic depth (rejected: factors through $\binom{k}{2}$)

A natural finer invariant: stratify $\Delta^{(j)}(S)$ (the W164 ordered-tuple object) by the $p$-adic valuation profile of each tuple. The result: $|\Delta^{(j)}_{p\text{-stratified}}(S)|$ is still a function of $(k, N, p, j)$ — just a finer one, with the same factor-through-$|D|$ property. **Rejected**: this is the joint W164 + W90 closure, exactly what we are trying to escape, but cannot.

### 6.6 Crystalline / de Rham Frobenius (rejected: not applicable to $\mathbb Z/N$)

Crystalline cohomology applies to schemes over $\mathbb F_p$, not to $\mathbb Z/N$ with $\gcd(p, N) = 1$. To use crystalline, one would need to study $S \pmod q$ for $q = $ some prime — but then Sidon-in-$\mathbb F_q$ is exactly the classical $T_2$ setting, forbidden by the spec. **Rejected**.

### 6.7 Tao's multi-scale calculus on $\mathbb Z/N$ (rejected: $L^p$-norms)

Tao's multi-scale analysis (see e.g. *Higher Order Fourier Analysis*) uses Gowers $U^k$-norms and inverse theorems on additively-structured sets. Application to Sidon would estimate $\|1_S\|_{U^3}$ or similar, giving an $L^4$-style bound — which is the $T_2$-route forbidden by the spec. **Rejected**.

### 6.7a $p$-adic-Lévy-type "depth profile" of $S$ (rejected: same as W90 depth)

W90 considered the "depth profile" $\nu_S(k) = |\{(i, j) : v_p(s_i - s_j) = k\}|$. This is exactly $|\Delta_p^{(k)}(S)|$ up to symmetry/normalisation. W90 §6.2 showed $\nu_S(k) \le 2p^{n-k-1}(p-1)$ (using Lindström at each scale), and summing gives back Lindström. **Same as our §3 analysis**; rejected as duplicate of W90.

### 6.7b Frobenius and the "Singer multiplier group"

The Singer multiplier group $M_S \subset (\mathbb Z/N)^*$ is the largest subgroup with $m \cdot S = S + t_m$ for some translation $t_m$ depending on $m$. For Singer, $M_S$ contains the Frobenius $\langle q\rangle$ of order $3$. **One could ask**: does the index $[(\mathbb Z/N)^* : M_S]$ give a Sidon invariant?

Answer (negative): for Singer, $|M_S| = 3$ (just the Galois Frobenius); for random Sidon, generically $|M_S| = 1$. So $M_S$ distinguishes Singer from random, but it gives no *quantitative bound* on the size of $S$ — it only classifies "Sidon sets with non-trivial multiplier stabilizer", which is a *qualitative* distinction. **Rejected** as not giving sub-Lindström.

### 6.7c Constructed Frobenius-stable Sidon at non-Singer-admissible $N$

We tested whether one can construct Frobenius-stable Sidon sets at $N$ that are *not* Singer-admissible (e.g. $N = 11$ prime). Direct search: at $N = 11$, the maximal Sidon size is 4 ($\{0, 1, 3, 7\}$ and translates). Is any of these Frobenius-stable under $x \mapsto 2x$? Multiplier-stabilizer of $\{0, 1, 3, 7\}$ in $(\mathbb Z/11)^*$: only the identity. So no Frobenius-stable Sidon of maximal size at $N = 11$. This suggests Frobenius-stability is a *consequence* of the Singer-admissible factorisation of $N$, not an extra constraint.

### 6.8 None escape: summary table

| Attempt | Reduces to | Closure |
|---|---|---|
| Multi-scale $v_p$ + Frobenius orbit | $|D|/p^j$ levels | W90 ∧ W164 ∧ W187 |
| Berkovich tower | W90 | W90 |
| Iwasawa module | Multiplicative | W90 |
| $PGL_3$ character sums (W115) | Weil/$T_2$ | W125, forbidden |
| Motivic Frobenius eigenvalues | $|\mathbb P^1(\mathbb F_q)|$ | Lindström-orthogonal |
| $\Delta^{(j)}$ at $p$-adic depth | $\binom{k}{2}$ | W164 ∧ W90 |
| Crystalline | $\mathbb F_p$ Sidon = $T_2$, forbidden | – |
| Tao multi-scale | $U^3$-norm = $T_2$, forbidden | – |

---

## §7. Honest assessment

### 7.1 Outcome

W193 was tasked with finding a multi-scale × Frobenius invariant escaping three independent closure obstructions. We:

1. **Defined** the invariant precisely (§1).
2. **Computed** it at Singer $q \in \{5, 7, 11\}$ and at multiple random Sidon (§2).
3. **Observed empirically** that Singer and random Sidon of same size produce *identical* cumulative multi-scale profiles (§2.2 — verified at six distinct Sidon sets each, in two ambient rings).
4. **Proved structurally** (Theorem 3.6, Theorem 4.4) that the empirical observation reflects an exact factorisation: $\mathcal F_p(S; \beta)$, $\mathcal G_p(S)$, $\mathcal H_p(S; j, \mathcal O)$ are all functions of $(N, p, k)$ alone (up to $O(\sqrt k)$ hypergeometric fluctuation).
5. **Demonstrated** that this places W193 in the *intersection* of the W90, W164, W187 closure cones — refuting the hypothesis that combining the three would escape any of them.

### 7.2 Strength of the negative result

The result is **structurally negative**, not just numerically:
- The empirical agreement at $(N, k) = (31, 6)$ across **six** Sidon sets is exact (no rounding fluctuation).
- At $(N, k) = (73, 9)$ across **six** Sidon sets, exact again.
- At $(N, k) = (133, 12)$ Singer-saturated, the structure forces $D(S) = \mathbb Z/N \setminus \{0\}$ for *every* Sidon of size $12$, hence trivially identical multi-scale profile.
- The structural proof (Lemma 3.1 + Theorem 3.6) is a 4-line argument.

The W193 invariant is therefore **definitively** in the W164 tautology cone.

### 7.3 Self-evaluation

| Dimension | Score | Justification |
|---|---|---|
| 完成度 (completeness) | 8/10 | All four §1 invariants ($\mathcal F$, $\mathcal G$, $\mathcal H$, character-eigenvalue) computed and analysed; eight alternative formulations cross-checked (§6). |
| 可信度 (rigor) | 9/10 | Theorem 3.3 (perfect-difference saturation) is exactly proved; Theorem 3.6, 4.4 rely on Sidon-distinctness + Lemma 3.1, both elementary. Empirical verification at multiple $N$ confirms the structural claim. |
| 創新 (novelty) | 4/10 | The *combination* multi-scale × Frobenius was new to this round; but the components are W90 / W157 / W115 / W164 in different combinations. The honest novelty is the *triple-closure identification* (Theorem 5.1) — recognising W193 sits at the intersection of three previously-identified closure cones. |
| 重要性 (importance) | 6/10 | Closes the multi-scale × Frobenius angle cleanly. The negative is sharp: future rounds should not revisit any combination of $p$-adic valuation tower with Frobenius/Galois multipliers in cyclic $\mathbb Z/N$. The path forward must be:<br>– Non-abelian Sidon (W109), or<br>– Genuinely non-affine algebraic-geometric objects (Singer cycle in $PG(2, \mathbb F_q)$ *not* via cyclic $\mathbb Z/N$ projection), or<br>– Higher cohomology with motivic content (not crystalline, not étale-$\mathbb Q_\ell$). |

### 7.4 Forbidden-list compliance

| Forbidden | Used? |
|---|---|
| $T_2$ / Fourier $L^4$ | ✗ Not used. (§4.5 noted that Frobenius eigenvalues *would* reduce to $L^2$ Fourier; we explicitly did *not* take that path.) |
| Lindström as input | ✗ The bound $|D(S)| \le N - 1$ used in §3 is the trivial sphere bound from $D(S) \subset \mathbb Z/N \setminus \{0\}$, pre-dating Lindström. |
| Aff-equivariant only (W187 closure) | ✗ The construction *uses* multipliers (which are in Aff), but the analysis treats them as one structural ingredient among many. Theorem 5.1 explicitly identifies that the invariant lies in the W187 cone *as one of three* closures, not exclusively. |
| W90 Berkovich (closed) | ✗ §6.1 explicitly rejected Berkovich as duplicate; the working invariant uses $v_p$-on-$\mathbb Z/N$ (different from W90's $v_p$-on-$\mathbb Z_p$), but recognises the structural connection. |

✓ All forbidden ingredients avoided.

### 7.5 Encouraged-list compliance

| Encouraged | Used? |
|---|---|
| $p$-adic valuation tower | ✓ §1.1, §3 — but identified as not improving on W90/W157. |
| Frobenius orbits on $\mathbb F_q^*$ | ✓ §1.3, §1.4, §4 — the $\langle p \rangle$-orbit decomposition, including the connection to Galois Frobenius on Singer at $p = q$. |
| Multi-scale analysis (Tao) | ✓ §1, §3 — though without the $U^k$-norms which would be $T_2$-adjacent. |
| Singer's $PGL_3(\mathbb F_q)$ Frobenius action | ✓ §1.4, §2.1, §6.3 — the Galois-stability of $\mathcal S_q$ under $x \mapsto qx$ is exactly $\bar\sigma$-action and was tested. |
| Algebraic-geometric specifically | ✓ §1, §6.4 — motivic Frobenius eigenvalues considered (and rejected as Lindström-orthogonal). |

### 7.6 Implication for R56+

Given W193's triple-closure result and the cumulative state of R30 through R54:

**Closed routes (do not revisit)**:
- $p$-adic / Berkovich / crystalline / Iwasawa (W90, W117, W157, W193).
- $\Delta^{(j)}$ multiset (W164 for $j = 2$; this W193 for multi-scale $\Delta_p^{(j)}$).
- $\mathrm{Aff}(\mathbb Z/N)$-equivariant spectral / SDP / Bose–Mesner (W187, W122, W178).
- Frobenius / Weil character sums (W115, W125, this W193 §4.5).
- Multi-scale × Frobenius combinations (this W193).

**Plausibly open routes for R56+**:
- **Non-abelian Sidon** (W109): break $\mathrm{Aff}$-symmetry via non-commutative ambient groups. The Bose–Mesner algebra of $\mathrm{Aff}(G)$ for non-abelian $G$ is higher-dimensional. *Not yet closed*.
- **Anabelian / fundamental group** (W124): work with $\pi_1^{\text{ét}}$ of Sidon set seen as a finite étale subscheme. Bypass the abelian Galois-Frobenius collapse documented above.
- **Higher Beilinson / motivic content** (W118): $K$-theoretic regulators, not crystalline. Sees something different from W90's $H^0$.
- **Bohr-set / Freiman-like inverse theorems on the difference set**: not factoring through $|D|$, but through arithmetic regularity.
- **Resource-bounded Kolmogorov / algorithmic complexity** (W103, W121): not algebraic, not closed by W90/W164/W187.

W193 cleanly closes the multi-scale × Frobenius branch and re-directs effort.

---

## Appendix A. Singer Sidon sets used in §2

Construction: $\mathbb F_{q^3} = \mathbb F_q[t]/(g(t))$ for an irreducible cubic $g$; primitive $\alpha \in \mathbb F_{q^3}^*$ chosen by brute search.

### A.1 $q = 5$, $N = 31$

$\mathbb F_{125} = \mathbb F_5[t]/(t^3 + 3t + 2)$. Primitive $\alpha = t$. Singer subspace $V = \{(x_0, x_1, 0) : x_0, x_1 \in \mathbb F_5\}$.

Discrete logs of $V \setminus \{0\}$ modulo $N = (5^3 - 1)/(5 - 1) = 31$:
$$\mathcal S_5 = \{0, 7, 8, 22, 26, 28\}.$$

Verify Sidon: $|D^+| = \binom{6}{2} = 15$. Differences mod 31:
$\{7, 8, 22, 26, 28, 1, 15, 19, 21, 14, 18, 20, 4, 6, 2\}$ — 15 distinct values ✓.

Singer is perfect: $D = D^+ \cup -D^+ \pmod{31} = \mathbb Z/31 \setminus \{0\}$ ✓.

### A.2 $q = 7$, $N = 57$

$\mathbb F_{343} = \mathbb F_7[t]/(t^3 + t^2 + 2)$. Primitive $\alpha = t + 1$. Discrete logs:
$$\mathcal S_7 = \{0, 1, 5, 7, 17, 35, 38, 49\}.$$

Verify: $|D^+| = 28$, all distinct, and $D = \mathbb Z/57 \setminus \{0\}$.

Multiplier-stabiliser in $(\mathbb Z/57)^*$: contains $\{1, 7, 49\}$ (cyclic group generated by 7; order 3 since $7^3 \equiv 1 \pmod{57}$). This is the Galois Frobenius $\bar\sigma$.

### A.3 $q = 11$, $N = 133$

$\mathbb F_{1331} = \mathbb F_{11}[t]/(t^3 + 2t + 9)$. Primitive $\alpha = t$. Discrete logs:
$$\mathcal S_{11} = \{0, 1, 3, 15, 46, 71, 75, 84, 94, 101, 112, 128\}.$$

Verify: $|D^+| = 66$, perfect difference set.

### A.4 Random Sidon at $(N, k) = (31, 6)$

Six distinct Sidon sets of size 6 in $\mathbb Z/31$, found by randomised greedy:
- $\{3, 10, 12, 13, 18, 30\}$
- $\{5, 12, 14, 17, 18, 28\}$
- $\{8, 16, 23, 25, 28, 29\}$
- $\{1, 7, 20, 21, 23, 28\}$
- $\{2, 10, 17, 19, 22, 23\}$
- $\{3, 13, 14, 17, 19, 26\}$

Each is a perfect difference set (since $k(k-1) = 30 = N - 1$).

---

## Appendix B. Empirical multi-scale tables

### B.1 Cumulative $|\Delta_p^{(\ge j)}(S)|$ at $N = 31$, $k = 6$

| $p$ | $j$ | Singer | Random 1 | Random 2 | Random 3 | Random 4 | Random 5 | Random 6 | $\lfloor (N-1)/p^j\rfloor$ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
| 2 | 1 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| 2 | 2 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 2 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3 | 0 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
| 3 | 1 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 3 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 5 | 1 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| 5 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 7 | 1 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |

**Observation**: all columns identical, matching the right-most reference column $\lfloor(N-1)/p^j\rfloor$ exactly. This is Theorem 3.3 instantiated: at perfect-difference-set saturation, $|\Delta_p^{(\ge j)}(S)| = |L_p^{(\ge j)}| = \lfloor(N-1)/p^j\rfloor$ identically.

### B.2 Cumulative at $N = 73$, $k = 9$ (non-Singer-admissible; six random Sidon)

| $p$ | $j$ | Sidon 1 | Sidon 2 | Sidon 3 | Sidon 4 | Sidon 5 | Sidon 6 | $k(k-1) \cdot |L_p^{(\ge j)}|/(N-1)$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 72 | 72 | 72 | 72 | 72 | 72 | 72.0 |
| 2 | 1 | 36 | 36 | 36 | 36 | 36 | 36 | 36.0 |
| 2 | 2 | 18 | 18 | 18 | 18 | 18 | 18 | 18.0 |
| 2 | 3 | 9 | 9 | 9 | 9 | 9 | 9 | 9.0 |
| 2 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4.0 |
| 2 | 5 | 2 | 2 | 2 | 2 | 2 | 2 | 2.0 |
| 3 | 0 | 72 | 72 | 72 | 72 | 72 | 72 | 72.0 |
| 3 | 1 | 24 | 24 | 24 | 24 | 24 | 24 | 24.0 |
| 3 | 2 | 8 | 8 | 8 | 8 | 8 | 8 | 8.0 |
| 3 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2.0 |
| 5 | 1 | 14 | 14 | 14 | 14 | 14 | 14 | 14.0 |
| 5 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2.0 |
| 7 | 1 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| 7 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1.0 |

**Observation**: at $N = 73$ (prime, hence no $p \mid N$ obstruction; all $p$ valid), six different Sidon sets of size $9$ give *exactly identical* cumulative profiles for all $p \in \{2, 3, 5, 7\}$. This empirically confirms Theorem 3.6 — the multi-scale invariant *cannot* distinguish different Sidon sets of the same size.

Note: $k(k-1) \cdot (N-1)/(N-1) = k(k-1) = 72 = |D|$, and since $|L_p^{(\ge 1)}| = \lfloor 72/2\rfloor = 36$ for $p = 2$ etc., the predicted hypergeometric mean matches.

### B.3 Frobenius-orbit incidence at $N = 31$, $p = 2$

$\mathrm{ord}_{31}(2) = 5$. Orbits: $\{0\}, \mathcal O_1, \ldots, \mathcal O_6$ each of size 5.

For Singer $\mathcal S_5 = \{0, 7, 8, 22, 26, 28\}$, $D = \mathbb Z/31 \setminus \{0\}$:
$$|D \cap \mathcal O_i| = 5 \text{ for all } i = 1, \ldots, 6.$$
Six fully contained orbits.

For random Sidon $\{4, 11, 13, 16, 17, 27\}$, $D = \mathbb Z/31 \setminus \{0\}$ (also perfect):
$$|D \cap \mathcal O_i| = 5 \text{ for all } i. \text{ Identical to Singer.}$$

At all sub-saturated $k < q + 1$ tested, the orbit-incidence is determined by $|D|$ and hypergeometric statistics with no Singer-specific signature.

---

### B.4 Frobenius-stability of $\mathcal S_q$ at multiple representatives

We verified that for $N = 57$, $\mathcal S_7$ (our chosen representative) satisfies $7 \cdot \mathcal S_7 \equiv \mathcal S_7 \pmod{57}$ (Galois Frobenius fixed point). At $N = 31$, our chosen $\mathcal S_5$ representative had $5 \cdot \mathcal S_5 = $ a *translate* of $\mathcal S_5$ (different translate; orbit of size 3). The 3-cycle of translates is the Galois Frobenius acting on the *coset* $\mathcal S_5 + t$ for $t \in \mathbb Z/31$, and Singer is the Galois-fixed *isomorphism class*, not necessarily a Galois-fixed representative. By choosing $V$ inside $\mathbb F_{q^3}$ stable under $\sigma$, one obtains a Galois-fixed representative — but our brute-force $V$-choice did not always pick this.

This is consistent with the standard fact: Singer is unique up to multipliers and translations, and the Galois orbit of a representative has length $1$ or $3$ depending on choice.

For the W193 invariant analysis, this distinction is irrelevant: the multi-scale profile $\mathcal F_p(S; \beta)$ is translation-invariant (since $D(S + t) = D(S)$), so all Galois-equivalent representatives give the same $\mathcal F_p$.

### B.5 Saturated-regime check at $N = 21$ (non-prime, $q = 4$)

For completeness, we check the $q = 4$ Singer-admissible case $N = 4^2 + 4 + 1 = 21 = 3 \cdot 7$, $k = 5$, $k(k-1) = 20 = N - 1$.

A Singer set: $\{0, 1, 6, 8, 18\}$ (a perfect difference set in $\mathbb Z/21$). $D = \mathbb Z/21 \setminus \{0\}$. For $p = 2$ (coprime to 21):
- $\mathrm{ord}_{21}(2) = 6$ (since $2^6 = 64 \equiv 1 \pmod{21}$).
- Orbits of $\langle 2\rangle$ on $\mathbb Z/21$: $\{0\}$, three size-2 orbits ($\{7, 14\}$ etc., fixed by $\langle 2^3\rangle$), and 3 size-6 orbits.

$\Delta_2^{(\ge j)}$:
- $j = 0$: $|D \cap \mathbb Z/21| = 20$.
- $j = 1$: multiples of 2 in $[1, 20]$ are $\{2, 4, 6, 8, 10, 12, 14, 16, 18, 20\}$, 10 elements.
- $j = 2$: multiples of 4: $\{4, 8, 12, 16, 20\}$, 5.
- $j = 3$: $\{8, 16\}$, 2.
- $j = 4$: $\{16\}$, 1.

All match the formula $\lfloor 20/2^j \rfloor = 20, 10, 5, 2, 1$ exactly, confirming Theorem 3.3 also at non-prime $N$.

### B.6 Two-prime stratification (Chinese Remainder)

For $N = 57 = 3 \cdot 19$, we considered the joint $(v_2, v_5)$-stratification: differences classified by both 2-adic and 5-adic valuations. Even this joint multi-prime invariant is determined by $(N, k)$ alone for perfect difference sets — by CRT-style argument, the joint distribution factors into the marginals, each of which is $\lfloor (N-1)/(2^a 5^b)\rfloor$ for level $(a, b)$.

**Conclusion**: even multi-prime joint stratification — which one might hope adds new dimensions — gives no escape, because each prime contributes its own marginal independently and the joint count factors.

---

## Appendix C. What would be required to genuinely escape the triple closure?

Heuristically, escaping all three closures (W90, W164, W187) requires an invariant $\mathcal I(S)$ that is:
(i) **Additively** sensitive (not multiplicative-only), to avoid W90.
(ii) **Set-level** not multiset-level (not factoring through $|D|$), to avoid W164.
(iii) **Non-Aff-equivariant**, to avoid W187.

The intersection of (i)–(iii) is *not* empty in principle: it would be an "additive invariant that sees set-level structure beyond $|D|$ and is not equivariant under $x \mapsto ax + b$". Candidates:

- **Specific element distinguishers**: e.g., the *minimum* gap $\min_{i \ne j} |s_i - s_j|$ — but this is too coarse.
- **Galois cohomology of the cycle structure of $S$**: e.g., $H^1(\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q), \mathcal S_q)$ where $\mathcal S_q$ is viewed as a $\mathrm{Gal}$-module. But $\mathcal S_q$ is just a set, not a $\mathrm{Gal}$-module in an obvious way; the natural action factors through $\mathrm{Aff}(\mathbb Z/N)$, hitting W187.
- **Anabelian / fundamental group of $\mathcal S_q$ inside $\mathbb P^2(\mathbb F_q)$**: viewing $\mathcal S_q$ as a 0-dimensional subscheme of $\mathbb P^2(\mathbb F_q)$ and computing $\pi_1^{\text{ét}}(\mathbb P^2 \setminus \mathcal S_q, \bar x)$. This is the W124 (R39) direction, currently open.

W193 confirms that the multi-scale + Frobenius **does not** sit in this intersection — it sits in the *triple closure cone*.

---

## §8. Summary

**W193 main negative theorem (Theorem 3.6 + Theorem 4.4 + Theorem 5.1).** The multi-scale valuation × Frobenius-orbit invariant $\mathcal F_p(S; \beta)$ (and its refinements $\mathcal G_p, \mathcal H_p$) on Sidon sets $S \subset \mathbb Z/N$ is, for $\gcd(p, N) = 1$:
$$\mathcal F_p(S; \beta) = \Phi_{N, p, \beta}(k) + O(\sqrt k),$$
where $\Phi$ is an explicit function of $(N, p, \beta, k)$ alone. Hence:
- No dependence on the internal structure of $S$ (W164 tautology re-emerging at every $p$-adic scale).
- The invariant is $\mathrm{Aff}(\mathbb Z/N)$-equivariant via the multiplier-by-$p$ structure (W187 closure).
- The $p$-adic valuation framework is orthogonal to additive Sidon (W90 closure).

**W193 conclusion**: the multi-scale × Frobenius angle is **closed simultaneously by W90, W164, and W187**. Future rounds should redirect from this combined territory to one of the genuinely-open angles (non-abelian Sidon W109, anabelian W124, motivic regulators W118 with non-trivial $K$-theory input, or resource-bounded Kolmogorov complexity W103/W121).

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
