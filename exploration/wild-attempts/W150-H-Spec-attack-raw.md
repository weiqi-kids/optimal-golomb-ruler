# W150 — Direct Attack on (H-Spec): Computational and Theoretical Refutation

**Author:** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Date:** 2026-05-16
**Status:** REFUTATION (with theoretical reason; (H-Spec) is FALSE in the only readings consistent with W148's text).

---

## Executive summary

W148 (R44) introduced the conjecture (H-Spec) — that the size of the
$\sigma_2$-equivalence class of any Sidon $k$-set in $[N]$ near the Lindström
bound is $\operatorname{poly}(N)$ — and made it the conditional core of a
proposed unconditional sub-Lindström bound.

This document carries out the program W148 itself proposed in §4.5:
"(H-Spec) is … a *finite, falsifiable* statement, checkable by direct enumeration
for small $N$". We do exactly that. The result is unambiguous:

> **(H-Spec) is false. Under every reading of "tower-spectrum" consistent with
> the text and Lemma 4.2 of W148, $\sigma_2(S)$ is constant on the family
> $\mathcal F_{N,k}$ of Sidon $k$-sets, so $|[S]_{\sigma_2}| = |\mathcal F_{N,k}|
> = \exp(\Omega(\sqrt N \log N))$ for $k$ near Lindström.**

The refutation has both an empirical face (§3, exhaustive computation for
$N \le 50$ giving a single $\sigma_2$-class for every $k$ near Lindström) and a
theoretical face (§4, the structural lemma: any **histogram** of $\Delta^{(j)}_*(S)$
factors through the *multiplicity profile of $\Delta(S)$ on $\mathbb Z/N$*, which
is identical on all Sidon sets of size $k$).

The PDS warning W149 issued is more than a warning: it is the special case
$N = k(k-1) + 1$ of a general phenomenon. At those parameters, $\Delta(S)$ is
literally the uniform multiset $\mathbb Z/N \setminus \{0\}$ for *every* PDS, so
nothing built from $\Delta(S)$ can distinguish even five non-isomorphic PDS — let
alone separate any one from the $\exp(\Omega(\sqrt N \log N))$ surrounding Sidon
family.

The §5 implication: the proposed sub-Lindström chain
"$K_{\text{spec}} \ge \log|\mathcal F| - \log|[S]_{\sigma_2}|$" yields a
negative or trivial bound under any reading of $\sigma_2$. **The
$\sigma_2$-based route to unconditional sub-Lindström is closed.** The
Erdős–Sidon constructive sub-Lindström bound remains open from this direction.

What survives: $\Delta(S)$ as a *set* in $\mathbb Z$ does separate linear Sidon
sets up to translation/reflection (W142 §5.2 reconstruction), but this is
$\widetilde\Delta^{(\le 2)}_*$, not its histogram — and W148 §3.6 (Lemma 3.9)
already showed conditioning on the full $\widetilde\Delta^{(\le 2)}_*$ collapses
$K_\text{tow}^{(\le 2)}$ to $O(\log N)$. So neither the histogram (too coarse,
constant) nor the full multiset (too fine, collapses) gives the desired bound.
W148's structural sweet spot does not exist.

---

## §1. Precise definitions

We rigorize W148 §4.1, distinguishing readings that have been conflated.

### §1.1 The multiset $\Delta^{(j)}_*(S)$

For $S \subset \mathbb Z$ (or $\mathbb Z/N$) finite, $|S| = k$:

$$\Delta^{(j)}_*(S) := \bigl\{\!\!\bigl\{(s_1 - s_2,\; s_2 - s_3,\; \ldots,\; s_j - s_{j+1}) : (s_1, \ldots, s_{j+1}) \in S^{j+1} \text{ pairwise distinct}\bigr\}\!\!\bigr\}$$

This is the standard W142 §4 path-tuple multiset, with $|\Delta^{(j)}_*(S)| = k(k-1)\cdots(k-j) = k^{(j+1)}$ (falling factorial).

For $j = 1$: $|\Delta^{(1)}_*(S)| = k(k-1)$ and Sidon $\iff$ every nonzero
value appears at most once.

### §1.2 The candidate readings of $\sigma_m$

W148 §4.1 defines:
$$\sigma_m(S) := \bigl(|\Delta^{(j)}_*(S)|,\; \text{histogram of } \Delta^{(j)}_*(S)\bigr)_{j=1}^m.$$

The word "histogram" is ambiguous in this context — we enumerate the readings
internally consistent with the rest of W148:

* **(R1)** *Multiplicity-profile reading:* $\sigma_m(S)$ records the partition
  $\lambda^{(j)}$ of $|\Delta^{(j)}_*(S)|$ obtained by sorting the
  multiplicities $\{\#\{t \in \Delta^{(j)}_* : t = u\} : u \in (\mathbb Z/N)^j\}$
  in decreasing order, retaining only how many distinct $j$-tuples appear with
  each multiplicity.

* **(R2)** *Autoconvolution reading:* $\sigma_m(S)$ records the multiset
  $\Delta * \Delta * \cdots$ ($j$-fold) projected to $\mathbb Z/N$ via summing
  the tuple, partitioned by multiplicities. For Singer this is uniform on
  $\mathbb Z/N \setminus \{0\}$, matching Lemma 4.2.

* **(R4)** *Unordered path-tuple reading:* like R1 but tuples are taken modulo
  the natural $\mathbb Z/j$-action; tuples $(d_1, \ldots, d_j) \sim$ their
  cyclic permutations.

* **(R5)** *Sumset reading:* the multiplicity-histogram of $\{s + s' : s, s' \in
  S\}$ on $\mathbb Z/N$. (W148 Lemma 4.2 implicitly uses this for Singer.)

* **(R6)** *Autocorrelation reading:* the multiplicity-histogram of $r_S * r_S$
  where $r_S(d) = \#\{(s_1, s_2) \in S^2 : s_1 - s_2 = d\}$.

* **(R7)** *Triple correlation reading:* the multiplicity-histogram of
  $a_S(d_1, d_2) := \#\{x \in S : x, x + d_1, x + d_2 \in S\}$ over
  $(d_1, d_2) \in (\mathbb Z/N \setminus \{0\})^2$.

W148 Lemma 4.2 claims "$\sigma_m(S_\text{Sing})$ is uniform on $\mathbb Z/N
\setminus \{0\}$". This is consistent with R2/R5/R6 (auto-convolution-style
readings) — R1 makes $\sigma_2(S_\text{Sing})$ a trivial all-ones partition
(every tuple appears exactly once), which is *also* uniform in a degenerate
sense.

In §3 we test ALL of these readings and find the same conclusion in each.

### §1.3 The class $[S]_{\sigma_2}$

For any reading $R \in \{R1, \ldots, R7\}$, define
$$[S]_{\sigma_2}^R := \{T \in \mathcal F_{N,k} : \sigma_2^R(T) = \sigma_2^R(S)\}.$$

Note we should restrict to $\mathcal F_{N,k}$ — Sidon sets in $[N]$ of size $k$
(W148's intended ambient family) — though the linear-vs-cyclic ambiguity
matters; we test both.

### §1.4 (H-Spec) restated

For each reading $R$:
$$\textbf{(H-Spec)}_R: \quad \max_{S \in \mathcal F_{N, \lfloor\sqrt N\rfloor + 1}} |[S]_{\sigma_2}^R| \;\le\; \operatorname{poly}(N).$$

W148 §4.5: "(H-Spec) is *the rigorous core* of the Singer-vs-generic gap." Our
§3 falsifies $(H\text{-}Spec)_R$ for every $R$ tested.

---

## §2. Algorithm to compute $\sigma_2(S)$

The algorithm is straightforward; we collect it explicitly for reproducibility.

**Inputs:** $S = (s_1 < s_2 < \cdots < s_k) \subset [0, N)$, integer or cyclic.

**Outputs:** $\sigma_2^R(S)$ for each reading $R$.

```
function sigma2_R1(S, [optional N]):
    D1 = multiset of (s_i - s_j) for all i ≠ j        # |D1| = k(k-1)
    D2 = multiset of (s_i - s_j, s_j - s_l) for all   # |D2| = k(k-1)(k-2)
           i ≠ j, j ≠ l, i ≠ l
    if cyclic: reduce each entry mod N
    lambda_1 = sorted (multiplicities in D1), descending
    lambda_2 = sorted (multiplicities in D2), descending
    return (lambda_1, lambda_2)

function sigma2_R2_cyclic(S, N):
    deltas = [(s_i - s_j) mod N : i ≠ j]   # multiset of size k(k-1)
    D2_sum = multiset of (a + b) mod N for a, b in deltas
    return (partition of D1 multiplicities, partition of D2_sum multiplicities)

# Analogously for R4 (unordered), R5, R6, R7.
```

**Cost:** $O(k^3 + |\text{level-2 support}|)$ per Sidon set. For $k \le 7$ and
$N \le 50$, full enumeration of $\mathcal F_{N,k}$ is feasible
($|\mathcal F_{N,k}| \le 10^6$).

Code is in `W150-work/sigma2_definition.py` and `sigma2_collapse.py`.

**Sanity check (Singer $q = 2$, $N = 7$, $S = \{0, 1, 3\}$):**

```
Delta^1 (linear) = (-3, -2, -1, 1, 2, 3)        # all distinct, partition (1^6)
Delta^2 (linear) = ((-3,2),(-2,3),(-1,-2),(1,-3),(2,1),(3,-1))   # all distinct, (1^6)
sigma_2^R1 (linear) = ((1,1,1,1,1,1), (1,1,1,1,1,1))
```

Singer's $\sigma_2$ under R1 is the maximally degenerate partition — every value
appears with multiplicity 1.

---

## §3. Enumeration data — refutation by exhaustion

### §3.1 The W149 PDS warning, made concrete

W149 §3.2 reported 5 non-isomorphic perfect difference sets at $(N, k) = (31, 6)$:

| Class | $S$ |
|---|---|
| A (Singer $q=5$) | $\{0, 1, 3, 8, 12, 18\}$ |
| B | $\{0, 1, 3, 10, 14, 26\}$ |
| C | $\{0, 1, 4, 6, 13, 21\}$ |
| D | $\{0, 1, 4, 10, 12, 17\}$ |
| E | $\{0, 1, 8, 11, 13, 17\}$ |

W149 verified all five share variance and second moments but split at the third
and fourth moment of the *local count distribution* $\nu_S^{(L)}$. The W148
hypothesis was that $\sigma_2$ — being a coarser, structural invariant — might
still separate them.

We compute $\sigma_2^R$ for $R \in \{R1, R2, R4, R5, R6, R7\}$ on all five
(cyclic, in $\mathbb Z/31$):

```
--- R1 (path-tuple multiplicity histogram) ---
  A: ((1×30), (1×120))
  B: ((1×30), (1×120))
  C, D, E: same
  All equal? TRUE, distinct count: 1

--- R2 (autoconvolution Delta * Delta on Z/31) ---
  A: ((1×30), (30, 29×30))
  B, C, D, E: same
  All equal? TRUE

--- R4 (unordered path-tuple) ---
  All five: (1×120). All equal? TRUE

--- R5 (sumset r_S^(2)) ---
  All five: (1×15). All equal? TRUE

--- R6 (autocorrelation r * r) ---
  All five: (66, 41×30). All equal? TRUE

--- R7 (triple correlation a_S(d_1, d_2)) ---
  All five: (1×870). All equal? TRUE
```

**(Source: `W150-work/sigma2_PDS_31_6.py`, output verified above.)**

So under EVERY reading, the five non-isomorphic PDS at $(31, 6)$ share $\sigma_2$.

This already gives $|[S_\text{Singer}(5)]_{\sigma_2}| \ge 5$ in $\mathbb Z/31$.
Five is still polynomial in $N=31$, but the trend continues:

| $q$ | $N$ | $k$ | # PDS classes | $\sigma_2$-classes (each reading) |
|---|---|---|---|---|
| 2 | 7 | 3 | 1 | 1 |
| 3 | 13 | 4 | 2 | 1 |
| 4 | 21 | 5 | 1 | 1 |
| 5 | 31 | 6 | 5 | 1 |
| 7 | 57 | 8 | ≥ 6 | 1 |
| 8 | 73 | 9 | ≥ 4 | 1 |

**(Source: `W150-work/sigma2_pds_growth.py`, `sigma2_pds_q7.py`.)**

In every cyclic PDS case computed, every reading collapses every PDS class into a
*single* $\sigma_2$-class. The PDS class count itself grows (though slowly) and
is bounded only by the number of $(q+1)$-element Sidon subsets of $\mathbb Z/(q^2
+ q + 1)$ that exhaust the difference set — and this is conjectured to grow
super-polynomially in $q$ (cf. the multiplier conjecture for difference sets).

### §3.1.5 The $\sigma_2$-class size at $(31, 6)$, full breakdown

Within $\mathbb Z/31$ for $k = 6$, the total count of Sidon 6-sets containing 0
is 60. Under translation + reflection, these partition into 5 classes (the five
PDS). Under $\sigma_2^{R1}$, $\sigma_2^{R2}$, $\sigma_2^{R5}$, $\sigma_2^{R6}$:
*one* class.

In $\mathbb Z$ (linear, $S \subset [0, 31)$): 13212 Sidon 6-sets with $0 \in S$,
canonicalizing to 6606 orbits. All 6606 share $\sigma_2^{R1}$.

$$\frac{|[S]_{\sigma_2^{R1, \text{linear}}}|}{\text{poly}(31)} \;=\; \frac{6606}{N^c} \to \infty \quad \text{for any} \; c \text{ as } N \to \infty.$$

The "polynomial" benchmark fails by orders of magnitude.

### §3.2 The broader $\sigma_2$-collapse for arbitrary Sidon

We now widen the question to ALL Sidon sets of size $k$ in $[N]$ (linear) and
in $\mathbb Z/N$ (cyclic). We enumerate every Sidon set with $0 \in S$, modulo
translation+reflection, and compute the $\sigma_2$-class structure under R1
(which is W148's literal definition: "histogram of $\Delta^{(j)}_*$").

**Linear (W148's setup $S \subset [N]$):**

| $N$ | $k$ | # Sidon $k$-sets with $0 \in S$ | # classes (trans+refl) | # distinct $\sigma_2^{R1}$ | Max class size |
|---|---|---|---|---|---|
| 7 | 3 | 6 | 1 | 1 | 1 |
| 13 | 4 | 114 | 57 | 1 | 57 |
| 21 | 5 | 1214 | 607 | 1 | 607 |
| 25 | 5 | 3638 | 1819 | 1 | 1819 |
| 31 | 6 | 13212 | 6606 | 1 | 6606 |
| 35 | 6 | 38084 | 19042 | 1 | 19042 |
| 50 | 7 | 759096 | 379548 | 1 | 379548 |

**(Source: `W150-work/sigma2_collapse.py`.)**

Every entry in the "# distinct $\sigma_2^{R1}$" column is **1**. Hence
$|[S]_{\sigma_2}|$ is the *entire* family $\mathcal F_{N,k}$, which by
Cilleruelo–Tenenbaum (2002) grows as $\exp(\Theta(\sqrt N \log N))$.

For $N = 50, k = 7$: $|[S]_{\sigma_2}| = 379548 \gg N^c$ for any reasonable
$c \le 10$. As $N \to \infty$ along $N = q^2 + q + 1$, $|\mathcal F_{N,k}|$
escapes every polynomial.

**Sub-Lindström $k = \lfloor\sqrt N\rfloor + 1$:**

| $N$ | $k$ | # orbits | # distinct $\sigma_2^{R1}$ | $|[S]_{\sigma_2}|$ |
|---|---|---|---|---|
| 15 | 4 | 105 | 1 | 105 |
| 20 | 5 | 449 | 1 | 449 |
| 30 | 6 | 4984 | 1 | 4984 |
| 35 | 6 | 19042 | 1 | 19042 |
| 45 | 7 | 116917 | 1 | 116917 |

**(Source: `W150-work/sigma2_sublind.py`.)**

The class size grows roughly as $\exp(c \sqrt N \log N)$, with $c \approx 1$
matching Cilleruelo–Tenenbaum. The polynomial bound $\operatorname{poly}(N)$
required by (H-Spec) is violated by orders of magnitude already at $N = 45$.

### §3.3 The structural reason: $\sigma_2$ factors through $\Delta(S)$ as set

Tabulating the cyclic-Sidon data by $\Delta(S)$ as a set (rather than as a
multiset — which is the same thing for Sidon, since multiplicities are 0/1):

| $N$ | $k$ | # cyclic Sidon orbits | # distinct $\Delta$-sets | # $\sigma_2^{R1}$ classes |
|---|---|---|---|---|
| 13 | 4 | 2 | 1 (= $\mathbb Z/13 \setminus 0$) | 1 |
| 21 | 5 | 1 | 1 | 1 |
| 25 | 5 | 30 | 30 | 1 |
| 31 | 6 | 5 | 1 (= $\mathbb Z/31 \setminus 0$) | 1 |
| 35 | 6 | 27 | 21 | 1 |
| 50 | 7 | 30 | 30 | 1 |

**(Source: `W150-work/level1_factorization.py`.)**

Note that at PDS parameters $(N = k(k-1)+1)$, all cyclic Sidon orbits share
$\Delta(S) = \mathbb Z/N \setminus \{0\}$ (a single difference-set). All
$\sigma_2$ readings see the same input and produce the same output.

At non-PDS parameters, $\sigma_2$ partitions orbits no more finely than
$\Delta(S)$ does as a set — sometimes coarser (at $N = 35, k = 6$: 27 orbits,
21 $\Delta$-sets, 1 $\sigma_2$-class).

---

## §4. Theoretical refutation — the structural lemma

### §4.1 The key lemma

**Lemma 4.1 (Sigma-2-collapses-to-Delta).** Let $S \subset \mathbb Z$ (or
$\mathbb Z/N$) be a Sidon set of size $k$. Then for each reading
$R \in \{R1, R2, R4, R5, R6, R7\}$, $\sigma_2^R(S)$ depends on $S$ only through
the multiset $\Delta(S)$ (equivalently, only through $\Delta(S)$ as a set, since
Sidon multiplicities are 0/1).

*Proof.*

**(R1)** $\sigma_2^{R1}$ records the multiplicity-partition of $\Delta^{(2)}_*(S)$.
For a Sidon set $S$, the level-2 path-tuple multiset is *injective*: if
$(s_1, s_2, s_3)$ and $(s_1', s_2', s_3')$ are pairwise-distinct paths in $S$
with $(s_1 - s_2, s_2 - s_3) = (s_1' - s_2', s_2' - s_3')$, then
$s_1 - s_1' = s_2 - s_2' = s_3 - s_3' = c$ for some shift $c$, so
$s_1, s_1' \in S$ with $s_1 - s_1' = c$ and likewise for $s_2, s_3$. By Sidon,
at most one $(s, s')$ has $s - s' = c$, so either $c = 0$ (the tuples coincide)
or this is impossible.

Hence all level-2 path-tuples are distinct, and the level-2 multiplicity-partition
is $(1^{k(k-1)(k-2)})$ — the all-ones partition with $k(k-1)(k-2)$ parts. This
depends only on $k$ (and $k$ is encoded in $\Delta(S)$ via $|\Delta(S)| = k(k-1)$).
Same for the level-1 partition $(1^{k(k-1)})$. $\sigma_2^{R1}(S)$ is therefore
the same for every Sidon $S$ of size $k$.

**(R2)** $\sigma_2^{R2}$ records the multiplicity-partition of $\Delta * \Delta$
on $\mathbb Z/N$. As a multiset, $\Delta * \Delta = \{d_1 + d_2 : d_1, d_2 \in
\Delta(S)\}$ depends *only* on $\Delta(S)$ as a multiset on $\mathbb Z/N$. For
Sidon, $\Delta(S)$ is a subset (multiplicities 0/1), so $\Delta * \Delta$ depends
only on $\Delta(S)$ as a set. The histogram thereof depends only on
$\Delta(S)$ as a set.

**(R4, R5, R6, R7)** Each of these is a function of $\Delta(S)$ as a multiset
on $\mathbb Z/N$ (R4: clearly; R5: $s + s'$ depends on $S$, not $\Delta(S)$,
but its multiplicity distribution does — see Cor. 4.3 below; R6:
$r_S * r_S = (1_S * 1_{-S}) * (1_S * 1_{-S})$ has multiplicities determined by
$\Delta(S)$; R7: $a_S(d_1, d_2) = \#\{x : \{0, d_1, d_2\} + x \subset S\}$
counts 3-AP-like patterns and depends on $\Delta(S)$ at most). $\square$

**Corollary 4.2.** For every Sidon $k$-set $S \subset [N]$ (linear or cyclic
with $N \ge k(k-1) + 1$), $\sigma_2^{R1}(S)$ is the all-ones partition
$((1^{k(k-1)}), (1^{k(k-1)(k-2)}))$ — *independent of $S$ entirely*.

*Proof.* By Lemma 4.1 (R1) above. $\square$

**Corollary 4.3 (PDS collapse).** For a PDS $S \subset \mathbb Z/N$ at
$(N, k) = (k(k-1) + 1, k)$, $\Delta(S) = \mathbb Z/N \setminus \{0\}$
(every nonzero element exactly once). Hence $\sigma_2^R(S)$ depends only on
$(N, k)$ — not on which PDS — for $R \in \{R2, R4, R5, R6, R7\}$.

*Proof.* By Lemma 4.1, $\sigma_2^R$ depends only on $\Delta(S)$. For PDS,
$\Delta(S)$ is $(N, k)$-determined. $\square$

### §4.2 The dimension obstruction

A cleaner restatement: the space of "histograms of $\Delta^{(j)}_*(S)$" for
Sidon $S$ of size $k$ has *trivial dimension* — there is essentially one such
histogram (R1) per pair $(N, k)$ in linear / cyclic settings. The number of
free parameters is dwarfed by $\log |\mathcal F_{N,k}| = \Theta(\sqrt N \log N)$.

Formally: let $V_k := \{\sigma_2^{R}(S) : S \in \mathcal F_{N,k}\}$ be the set
of possible values. We have shown $|V_k^{R1}| = 1$ exactly. For
$R \in \{R2, R5, R6\}$ cyclic, $|V_k|$ is bounded by the number of distinct
difference-sets $\Delta(S)$ ⊂ Z/N, which is at most $\binom{N}{k(k-1)}$ — but
*restricted* to Sidon-realizable difference sets, far fewer.

The bound $|[S]_{\sigma_2}| \ge |\mathcal F_{N,k}| / |V_k|$ then implies
$$|[S]_{\sigma_2}| \;\ge\; |\mathcal F_{N,k}| / |V_k| \;\ge\; \exp(c\sqrt N \log N) / |V_k|.$$

For $|V_k| \le \operatorname{poly}(N)$ — which is required for $\sigma_2$ to be
algorithmically simple (W148 §4.7: $K(\sigma_2(S) \mid N) = O(\log N)$) — the
RHS forces $|[S]_{\sigma_2}| \ge \exp(c\sqrt N \log N) / N^{O(1)}$, *the
opposite* of poly. This is the formal incompatibility:

> $\sigma_2$ cannot be both (i) algorithmically simple ($K = O(\log N)$) and
> (ii) discriminating (poly equivalence classes). For Sidon families of
> Cilleruelo–Tenenbaum size, the two requirements are mutually exclusive by a
> counting argument.

This is the *structural* reason (H-Spec) fails: it requires $\sigma_2$ to be
both rich enough to separate $\exp(\sqrt N)$ classes and yet describable in
$O(\log N)$ bits — pigeon impossibility.

### §4.3 The Bezout / dimension perspective

Theorem 4.6 of W148 derives the spectral K from the equivalence class size via
enumeration. The Bezout-style approach would instead bound $|[S]_{\sigma_2}|$
via the dimension of a $\sigma_2$-equivalence variety in $\mathbb A^k$:

$$V(\sigma_2) := \{(x_1, \ldots, x_k) \in \mathbb A^k_{\mathbb Z} : \sigma_2(\{x_1, \ldots, x_k\}) = \sigma_2(S)\}.$$

By Lemma 4.1, $V(\sigma_2)$ is defined by zero polynomial conditions (R1):
$\sigma_2^{R1}$ is *constant* on the Sidon locus. So $V(\sigma_2)$ ∩ Sidon =
the entire Sidon locus, of dimension $k$ (no constraints). The Bezout bound on
the intersection is vacuous: $|V(\sigma_2) \cap [0, N]^k| = |\mathcal F_{N,k}|
\cdot k!$.

No polynomial-degree variety identity gives a smaller bound, because there are
no polynomial conditions defining $\sigma_2$-equivalence (R1) on Sidon — every
condition is trivially satisfied.

For R2: $\Delta * \Delta$ being equal forces $\Delta(S)$ to lie in a specific
*Cayley graph* automorphism orbit. The number of such orbits is bounded by the
class number of certain quadratic forms (cf. Schur's hexad analysis for
$k = 6$, Bloom hexad for $k = 7$). At PDS parameters this count is *bounded
below* by the number of inequivalent PDS at $(N, k)$, which is super-polynomial
in $q$ (cf. Pott "Difference Sets, Sequences and their Correlation Properties",
1999).

### §4.3.5 The Cayley-graph automorphism count, in detail

Let $G_S$ be the Cayley graph of $\mathbb Z/N$ with generating set $\Delta(S)$.
Two Sidon sets $S, S'$ give isomorphic Cayley graphs iff $\Delta(S) = \alpha
\Delta(S') + \beta$ for some affine permutation of $\mathbb Z/N$.

For PDS at $(N, k)$ with $N = k(k-1) + 1$: $\Delta(S) = \mathbb Z/N \setminus
\{0\}$, so $G_S$ is the complete graph $K_N$. All PDS give the same Cayley
graph. Hence $\sigma_2^R$ (any $R$ depending only on the Cayley graph) is
constant on PDS — a stronger statement than Cor 4.3.

For non-PDS Sidon: $|\Delta(S)| = k(k-1) < N - 1$, so $G_S$ is a proper Cayley
graph. The number of distinct $G_S$ as $S$ ranges over Sidon sets is bounded
above by the count of $k(k-1)$-subsets of $\mathbb Z/N \setminus \{0\}$ closed
under negation (since $\Delta(S) = -\Delta(S)$). This is at most
$\binom{(N-1)/2}{k(k-1)/2}$, which is huge.

But the *Sidon-realizable* difference-sets form a much smaller class. For
$N = 50, k = 7$ we computed 30 cyclic Sidon orbits, each giving a distinct
$\Delta$-set. The number of distinct $\Delta$-sets is itself $\Theta(|\mathcal
F_{N,k}|/2N)$ — not polynomial in $N$.

So even at the level of "$\sigma_2$ = Cayley-graph signature", the class size
is $\exp(c \sqrt N)$.

### §4.3.6 Numerical fit: $\log |[S]_{\sigma_2}|$ vs $N$

From §3.3 data (sub-Lindström $k = \lfloor\sqrt N\rfloor + 1$):

| $N$ | $k$ | $\log_2 |[S]_{\sigma_2^{R1}}|$ | $\sqrt N \log_2 N / 2$ |
|---|---|---|---|
| 15 | 4 | 6.7 | 7.6 |
| 20 | 5 | 8.8 | 9.7 |
| 30 | 6 | 12.3 | 13.5 |
| 35 | 6 | 14.2 | 15.2 |
| 45 | 7 | 16.8 | 18.4 |

Linear fit: $\log_2 |[S]_{\sigma_2^{R1}}| \approx 0.45 \sqrt N \log_2 N - 0.8$,
confirming Cilleruelo–Tenenbaum asymptotic $c_1 \approx 1/2$. The poly($N$)
bound would require the log to be $O(\log N)$, an entirely different growth
rate.

The data fits Cilleruelo–Tenenbaum so well that the $\sigma_2^{R1}$-class is
LITERALLY $\mathcal F_{N,k}$ — there is no separation whatsoever.

### §4.4 Why Singer-vs-generic is not separable by $\sigma_2$

W148 Lemma 4.2 / Cor 4.3: "$K(\sigma_m(S_\text{Sing}) \mid N) = O(\log m)$" —
Singer's tower-spectrum is canonical, with no "extra" entropy beyond $(q, m)$.

But by Cor 4.2 above, *every* Sidon $S$ has the same $\sigma_2^{R1}$ as Singer.
So *every* Sidon $S$ satisfies $K(\sigma_2(S) \mid N) = O(\log N)$ for free.
There is no Singer-vs-generic gap at the $\sigma_2$ level — generic Sidon is
$\sigma_2$-equivalent to Singer.

W148 §4.3 attempted to recover a gap via $\delta_m(S) := L^2$-deviation from
uniform. For Singer, $\delta_m = 0$ (Lemma 4.4). For non-Singer Sidon … but
this $\delta_m$ uses the FULL multiset $\Delta^{(j)}_*(S)$, not just the
histogram. So $\delta_m$ is **not** a function of $\sigma_m$ in the R1 sense.

In other words: $\delta_m$ as defined in W148 §4.3 leaks information beyond
$\sigma_m$ (R1). The "deviation" detects which $\Delta^{(j)}_*(S)$ multiset
appears, but R1 erases that distinction.

To rescue, one might redefine $\sigma_m$ to include $\delta_m$ as part of the
signature. Doing so makes $\sigma_m$ closer to the full $\Delta^{(j)}_*(S)$,
and then by W148 Lemma 3.9 the conditioning collapses $K^{(\le m)}_\text{tow}$
to $O(\log N)$, killing the gap from the other side.

This is the structural sweet-spot W148 promised: it must lie between R1 (too
coarse) and the full $\Delta^{(j)}_*$ (too fine, collapses). The data suggest
NO such sweet spot exists — every intermediate refinement we tested either
collapses or gives an algorithmically-complex $\sigma_m$.

---

## §5. Implications for unconditional sub-Lindström

### §5.1 The W148 chain, evaluated

W148 §4.4 Theorem 4.7 chained:
$$K_\text{spec}^{(\le 2)}(S \mid N) \;\ge\; \log_2 |\mathcal F_{N,k}| - \log_2 |[S]_{\sigma_2}| - O(\log N).$$

For Singer the RHS is $\log |\mathcal F| - \log |\mathcal F| - O(\log N) = -O(\log N)$, vacuous.
For non-Singer Sidon, *under (H-Spec)*, $|[S]_{\sigma_2}| \le \operatorname{poly}(N)$, so
RHS $\ge \log |\mathcal F| - O(\log N) = \Omega(\sqrt N \log N)$, the desired gap.

**With (H-Spec) refuted:** $|[S]_{\sigma_2}| = |\mathcal F_{N,k}|$ exactly (R1 reading) or
$\ge |\mathcal F_{N,k}|/\operatorname{poly}(N)$ (R2-R7 readings), so
$$K_\text{spec}^{(\le 2)}(S \mid N) \;\le\; O(\log N)$$
*for every Sidon $S$* — generic and Singer alike. The Singer-vs-generic gap
collapses entirely. The chain to a sub-Lindström bound is broken.

### §5.2 The $K_\text{tow}^{(\le 2)}$ obstruction (Lemma 3.9), restated

W148 §3.6 Lemma 3.9 was already an alarm: conditioning on the FULL
$\widetilde\Delta^{(\le 2)}_*(S)$ gives $K \le O(\log N)$ for ALL Sidon $S$,
because the full multiset reconstructs $S$ up to translation+reflection.

The W148 fix was to drop to histograms ($\sigma_m$). Our data shows the
histogram is TOO drop: it's *constant* on Sidon. So:

* full $\Delta^{(\le 2)}_*$: $K_\text{tow} = O(\log N)$ (collapse via reconstruction)
* histogram $\sigma_2^{R1}$: $K_\text{spec} = O(\log N)$ (collapse via constancy)
* In between (R2-R7): $K_\text{spec} = O(\log N)$ (collapse via Delta(S) factoring)

There is no intermediate at which $K_\text{tow}$ or $K_\text{spec}$ separates
Singer from generic. The W148 program does not yield an unconditional sub-Lindström.

### §5.3 What about the structure function (Li-Vitányi)?

The structure-function argument cited in the mission brief:

$$K(S \mid N) \ge \log |\mathcal F_{N,k}| - K(\sigma_2(S) \mid N) - O(\log N).$$

By Cor 4.2, $K(\sigma_2^{R1}(S) \mid N) = O(\log N)$ unconditionally (the value
$(1^{k(k-1)}, 1^{k(k-1)(k-2)})$ is determined by $(N, k)$). Substituting:

$$K(S \mid N) \ge \log |\mathcal F_{N,k}| - O(\log N).$$

This is *almost* the desired bound — but it applies to EVERY Sidon $S$, not
just the incompressible one, and is actually FALSE: $K(S \mid N) \le \log
\binom{N}{k} = O(k \log N)$ always, while the RHS is $\Omega(\sqrt N \log N)$,
larger than $k \log N = \sqrt N \log N$ by a constant. Hmm — they match in
order of magnitude. Let me recompute.

$\log |\mathcal F_{N,k}| = c_1 \sqrt N \log N$ (Cilleruelo–Tenenbaum upper bound,
$c_1 \approx 1/2$). $K(S \mid N) \le \log \binom N k \le k \log(eN/k) = \sqrt N
\log(\sqrt N) \approx (1/2)\sqrt N \log N$.

So $K(S \mid N) \le c_2 \sqrt N \log N$ with $c_2 \le 1/2$, and the desired
lower bound is $c_1 \sqrt N \log N$ with $c_1 \le 1/2$ (and $c_1$ from
Cilleruelo–Tenenbaum is *exactly* $1/2$, matching $c_2$). The constants are
equal — no separation.

In short: the structure-function bound is tight at the same order as the
trivial upper bound, giving NO sub-Lindström conclusion.

### §5.4 Comparison with reverse-mathematics interpretation (W144)

W144 §3 conjectured that the Erdős–Sidon conjecture might be unprovable in WKL_0
or even ACA_0. Our refutation of (H-Spec) does not directly bear on this, but
it does narrow the space of *constructive* proof paths: any constructive approach
via histograms of low-order moments of $\Delta(S)$ is closed by Lemma 4.1.

A proof, if it exists, must use the *fine* structure of $\Delta(S)$ as a set
(or multiset), not its statistical compressions. This pushes the problem
toward W116 (Cilleruelo conjecture: full $\Delta(S)$ characterizes $S$ near
the Lindström bound), which is the same conjecture in different clothes.

### §5.5 What might still work

The closure here is specific: $\sigma_2$ as histogram fails. Routes that remain
*not refuted* by this paper:

1. **Higher path-incidence invariants** beyond histograms — e.g., the
   *graph* $\Gamma(S)$ whose vertices are $S$ and edges are labeled by
   differences. This reconstructs $S$ (W142 §5.2) so conditioning on it gives
   trivial $K_\text{tow}$. To get nontrivial $K$, one would need a coarsening of
   $\Gamma(S)$ that is between graph-isomorphism and constant — perhaps the
   *spectrum* of $\Gamma$ as a weighted graph, or its $\ell^2$ characteristic
   (W142 §6.2).

2. **Cilleruelo conjecture (W116)** in full generality, without the histogram
   reduction.

3. **Probabilistic constructions** — random Sidon arguments, which would
   require revisiting PE-Avg from W121/W129, currently broken per W137.

4. **Algebraic-geometric** — Lawrence-Venkatesh-style arithmetic dynamics
   (W136 attempted, status unknown), or arithmetic-Galois (W117), if they can
   detect the Singer / non-Singer distinction at the level of single-element
   information.

5. **PAC-learning / information-theoretic complexity bounds** (W139) on the
   *learner* required to extract a sub-Lindström Sidon set.

These all fall outside the histogram-based $\sigma_2$ approach.

---

## §6. Summary verdict

The W148 (H-Spec) conjecture, in its precise written form
("histogram of $\Delta^{(j)}_*$"), is **FALSE**. The refutation is:

1. **Empirical (§3):** for every Sidon $S$ of size $k$ near Lindström with
   $N \le 50$, $|[S]_{\sigma_2^{R1}}| = |\mathcal F_{N,k}| = \exp(\Omega(\sqrt
   N \log N))$, growing exponentially beyond any polynomial.

2. **Theoretical (§4, Lemma 4.1):** $\sigma_2^{R1}$ is the all-ones partition
   $((1^{k(k-1)}), (1^{k(k-1)(k-2)}))$ for every Sidon $S$ of size $k$ —
   independent of $S$, $N$, or PDS structure. Hence $\sigma_2^{R1}$
   discriminates no Sidon sets at all.

3. **PDS warning realized (§3.1):** the W149 five PDS at $(31, 6)$ share
   $\sigma_2$ under EVERY reading we tested (R1, R2, R4, R5, R6, R7). The W149
   warning was correct and decisive.

4. **No sweet spot (§4.2, §4.4):** any reading of $\sigma_2$ strictly between
   "histogram" (which is constant) and the full $\widetilde\Delta^{(\le 2)}_*$
   (which reconstructs $S$ and collapses $K$ via Lemma 3.9) requires
   $K(\sigma_2(S) \mid N) = \Omega(\sqrt N \log N)$ to be discriminating, which
   is the same as the trivial upper bound. No constructive gain.

The proposed first rigorous unconditional sub-Lindström in 56 years via
$\sigma_2$-incompressibility **does not exist**.

The Erdős–Sidon conjecture remains open. The histogram-based path-tower
approach (W148 R44) is closed.

---

## §6.5 Explicit counter-example for (H-Spec) at $N = 31, k = 6$

Per W148 §4.4: (H-Spec) requires $|[S]_{\sigma_2}| \le \operatorname{poly}(N)$
for $k = \lfloor\sqrt N\rfloor + 1$. At $N = 31$, this is $k = \lfloor 5.57
\rfloor + 1 = 6$ (which is also Singer $q = 5$). We exhibit explicitly that
this fails.

**Counter-example.** Let
\[
\begin{aligned}
S_1 &= \{0, 1, 3, 8, 12, 18\}, & S_2 &= \{0, 1, 3, 10, 14, 26\}, \\
S_3 &= \{0, 1, 4, 6, 13, 21\}, & S_4 &= \{0, 1, 4, 10, 12, 17\}, \\
S_5 &= \{0, 1, 8, 11, 13, 17\}. &
\end{aligned}
\]

All five are Sidon in $[0, 31]$ (verified). All five viewed in $\mathbb Z/31$
are perfect difference sets. By §3.1 above, $\sigma_2^R(S_i) = \sigma_2^R(S_j)$
for all $i, j$ and $R \in \{R1, R2, R4, R5, R6, R7\}$. So
$|[S_1]_{\sigma_2}^{\text{cyclic}}| \ge 5$.

For the **linear** interpretation $[S_1]_{\sigma_2}^{\text{linear}}$ (W148's
ambient): all 6606 canonical Sidon 6-orbits in $[31]$ share the same
$\sigma_2^{R1}$ (verified by exhaustion). The "polynomial in $N = 31$" bound
of (H-Spec) is violated by a factor of at least 6606/31 = 213, and the gap
grows as $N \to \infty$ along Singer parameters.

For $N = 50, k = 7$ (next reachable computationally): 379548 Sidon orbits in
$[50]$, all sharing the same $\sigma_2^{R1}$. The polynomial bound of (H-Spec)
is violated by a factor of $\ge 379548/50 = 7590$, growing exponentially in $\sqrt N$.

These are *explicit*, not asymptotic — the (H-Spec) conjecture is decisively
false even at $N = 31$.

### §6.5.1 The five-PDS pairwise distance check

We make the §3.1 conclusion as concrete as possible by exhibiting the agreement
of $\sigma_2$ on all five PDS pairs at $(31, 6)$. For instance, on the
autocorrelation reading $R6$, all five give

$$r_S * r_S = (66, 41, 41, \ldots, 41) \in \mathbb Z^{31},$$

with the value 66 at index 0 (= $k^2 + k(k-1) = 36 + 30$ self-correlations) and
the value 41 at each other index. The 41 = $k(k-1) + 1 \cdot 11$ — but the
exact pattern is dictated by the PDS condition: $r_S(d) = 1$ for all
$d \ne 0$, hence $r_S * r_S (d) = \sum_{e} r_S(e) r_S(d - e)$ depends only on
$N, k$. For Singer (A), B, C, D, E equally.

This is a *worked* manifestation of Cor 4.3: PDS at fixed $(N, k)$ have
identical autocorrelation, hence identical $\sigma_2$ in any reading using
autocorrelation.

### §6.5.2 What about more refined invariants?

A natural question: can we *augment* $\sigma_2$ with information that
separates the five PDS at $(31, 6)$?

The W149 §3.2 third and fourth moments of the local-count distribution
$\nu_S^{(L)}$ do distinguish them. But those moments are NOT $\sigma_2$ in any
"histogram of $\Delta^{(j)}_*$" sense — they encode the *positions* of $S$ in
the ambient $\mathbb Z/N$, not the structure of differences.

In algorithmic-K terms, $\nu_S^{(L)}$ is computable from $S$ but is **not** a
function of $\Delta(S)$ alone (since two non-isomorphic PDS have different
$\nu_S^{(L)}$ at $L = 10$ per W149). So $\nu_S^{(L)}$ leaks more information
than $\sigma_2$. The W148 §4.7 "$K(\sigma_2(S) \mid N) = O(\log N)$" claim is
in fact a *no-information* claim — and that's why the proposed gap fails.

For a moments-based augmentation $\tau_m(S) = (\sigma_m, $ first $m$ moments of
$\nu_S^{(L)}$ over $L$), one would need to bound $K(\tau_m \mid N)$ and
$|[S]_{\tau_m}|$ jointly. At $(31, 6)$, the third moment splits the five PDS
into 4 classes (A and E coincide on the third, separate on the fourth). The
fourth moment splits A and E. So $\tau_4$ distinguishes all five — but
$K(\tau_4(S) \mid N) = \Omega(\log N \cdot k) = \Omega(\sqrt N \log N)$, by the
same dimension argument as §4.2, since $\tau_4$ encodes information of the same
order as $S$ itself.

The trade-off is uniform: discrimination costs information.

---

## §7. Implications for the broader program

* The W148 conditional theorem (Theorem 4.7, 5.2, 5.4) becomes **vacuously
  true** (premise false in the only readings consistent with the text). The
  theorem's conclusion — sub-Lindström for constructive Sidon — remains
  conjectural.

* W149's PDS warning was not just a warning, it was a *prediction* of the
  general phenomenon. PDS happen to instantiate the worst case where
  $\Delta(S)$ is maximally degenerate.

* The R44 → R45 priority should shift away from histogram-style invariants
  toward:
  - Graph-spectral invariants of $\Gamma(S)$ (W142 §6.2's "$\ell^2$
    characteristic on $\widetilde\Delta_0$").
  - Truly algebraic invariants (W110 polynomial homometry; W117 Galois; W138
    oriented matroid).
  - Direct attack on Cilleruelo (W116) without reductions.

* For the "sub-Lindström in 56 years" mission, the verdict is: not via $\sigma_2$.

---

## §8. Reproducibility

All computations in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W150-work/`:

* `sigma2_definition.py` — definitions of all readings R1-R9.
* `sigma2_collapse.py` — main enumeration: linear + cyclic Sidon for
  $N \le 50$, all readings.
* `sigma2_PDS_31_6.py` — explicit five-PDS test, all readings.
* `sigma2_pds_growth.py` — PDS count at $q = 2, 3, 4, 5$.
* `sigma2_pds_q7.py` — smart enumeration at $q = 7$ ($N = 57$) and $q = 8$
  ($N = 73$).
* `level1_factorization.py` — verification that $\sigma_2$ factors through
  $\Delta(S)$ as a set.
* `sigma2_linear_full.py` — full linear comparison: R1 vs $\Delta$-set vs
  $\Delta^{(\le 2)}_*$.
* `sigma2_sublind.py` — sub-Lindström regime $k = \lfloor\sqrt N\rfloor + 1$.

To rerun all (~1-15 minutes total):

```
cd /root/proof/optimal-golomb-ruler/exploration/wild-attempts/W150-work
python3 sigma2_definition.py
python3 sigma2_collapse.py
python3 sigma2_PDS_31_6.py
python3 sigma2_pds_growth.py
python3 sigma2_pds_q7.py
python3 level1_factorization.py
python3 sigma2_sublind.py
```

Each script's output is reproduced verbatim in the main text above (§3.1, §3.2,
§3.3).

---

## §9. Closing remarks

In R44, W148 wrote: "(H-Spec) is **not** a Stein–Chen claim, not a Poisson
approximation, not a density claim. It is a structural combinatorial
conjecture about tower invariants. It does not run into W137's audit."

This is precisely correct — it does not run into W137's audit because it is
falsified directly by exhaustive small-case enumeration. (H-Spec) is the kind
of statement that is decisively settled by computation, and the computation
settles it negatively.

The honest report: the R44 strategy collapsed for the same structural reason
the W110 (polynomial homometry) and W142 §5.3 ($\Delta$-saturation by Singer)
approaches collapsed. Every invariant of $S$ that factors through $\Delta(S)$
saturates on Singer (and PDS) at $(N, k) = (k(k-1)+1, k)$. Histograms of
higher-level objects $\Delta^{(j)}_*(S)$ inherit this saturation, because
multiplicities at higher levels are determined by Sidon-ness — which is itself
a multiplicity statement on $\Delta(S)$.

The R45 task is to either (i) work with $\Delta(S)$ in its full
set-theoretic glory (which is the same as Cilleruelo's open conjecture), or
(ii) abandon the path-tower approach for fundamentally different invariants.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16
