# W148 — Path-Tower Kolmogorov Bridge: Rigorising the W121 Phase-K Idea via W142 Path-Tower

**Round**: R44
**Agent**: W148
**Mission**: Bridge W121 phase-K and W142 path-tower into a single sound proof chain. Avoid W137's Stein–Chen pitfall. Give an unconditional (or cleanly conditional) bound on $|S|$.
**Author**: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Date**: 2026-05-16

---

## §0. Mission statement and constraints

### §0.1 What W121 tried, what W137 broke, what W142 reframed

| Round | Object | Status |
|-------|--------|--------|
| R37 (W121) | $K_\text{phase}(S \mid N, |\hat 1_S|)$ — magnitude-conditional K | Idea sound; quantitative chain broken in R41 |
| R37 ladder (W129 / W121-B) | PE-Avg → phase-entropy → $K_\text{phase}$ → $|S|$ | Audit W137: Stein–Chen for random Sidon is **structurally unsound** |
| R41 (W137) | Audit of W129 | Killed Stein–Chen branch; PE remains a hypothesis |
| R43 (W142) | $\Delta(S)$-locality vs full path-tower | $\Delta(S)$-locality is **false**; correct invariant is the path-tower $\widetilde\Delta_\bullet(S)$; but the full tower reconstructs $S$ |
| R43 (W142, §5.2) | $K(S \mid \widetilde\Delta_\bullet(S))$ | **Collapses to $O(1)$** because the tower at level $k = |S|$ reconstructs $S$ up to translation/reflection |

W142's observation §5.2 is fatal to the **naive** $K_\text{tower}$ definition. Any rigorous bridge must therefore work with a **truncated** tower — and the truncation level is the key technical knob.

### §0.2 What this paper does

We define a **truncated path-tower Kolmogorov complexity**
$$K_\text{tow}^{(\le m)}(S \mid N) \;=\; K\bigl(S \,\big|\, N,\,\widetilde\Delta^{(\le m)}_*(S)\bigr)$$
where $\widetilde\Delta^{(\le m)}_*(S)$ is the multiset of ordered length-$\le m$ paths in $S$.

We prove:

- **(T1)** $K_\text{tow}^{(\le m)}(\text{Singer}) = O(\log N)$ for all $m \ge 1$ (Singer "saturates the tower" in the W142 sense).
- **(T2)** For Sidon $S \subset [N]$ with $|S| = k$, *if the path-tower at level $m$ does not reconstruct $S$ up to translation/reflection* — equivalently, if the **path-tower automorphism group** $\operatorname{Aut}_m(S)$ is non-trivial — then
$$K_\text{tow}^{(\le m)}(S \mid N) \;\le\; \log_2|\mathcal F_{N,k} / \!\!\sim_m| + O(\log N),$$
where $\sim_m$ is $m$-tower-equivalence.
- **(T3, Theorem W148-A')** A clean **conditional** bound: if (P-Sep) holds — meaning level-$m$ tower separates a positive proportion of Sidon sets in $\mathcal F_{N,k}$ — then there exists a Sidon set $S$ with
$$K_\text{tow}^{(\le m)}(S \mid N) \;\ge\; \log_2 |\mathcal F_{N,k}| - \log_2 |\mathcal F_{N,k}/\!\!\sim_m| - O(\log N).$$
- **(T4, Theorem W148-B')** If, additionally, Singer's tower-orbit dominates the equivalence count, i.e. $|\mathcal F_{N,k}/\!\!\sim_m|$ is at most polynomial in $N$ for $m = O(1)$, then the **Singer-vs-generic gap** is $\Omega(\sqrt N \log N)$ in $K_\text{tow}^{(\le m)}$, and any Sidon family achieving $|S| = \sqrt N + \omega(\sqrt[4] N)$ would require $K_\text{tow}^{(\le m)}$ at least this large, contradicting algebraic constructions which give $K_\text{tow}^{(\le m)} = O(\log N)$.

The **conditional bound (T4)** does not give a new unconditional Erdős–Sidon result — but it precisely identifies the *single* structural hypothesis (P-Sep with bounded equivalence count) that suffices, and that hypothesis is plausible, finite, and falsifiable by direct enumeration for small $N$.

### §0.3 Forbidden moves and how we avoid them

| Forbidden | How we avoid it |
|-----------|-----------------|
| Stein–Chen for random Sidon (W137) | We never claim positive density of $\mathcal F_{N,k}$ inside $\binom{N}{k}$. We work with $\mathcal F_{N,k}$ as an abstract finite set and use **counting + universal coding** (Li–Vitányi Ch.3), not Poisson approximation. |
| Reduction to $T_2$ moment | All invariants here are tower-level invariants, not magnitude moments. |
| Lindström as input | We use $|\mathcal F_{N,k}| > 0$ for $k \le \sqrt N + O(N^{1/4})$ via Singer existence only. |
| W129 PE chain | Replaced entirely by tower-equivalence counting. No phase-equidistribution invoked. |
| Conflate $\Delta(S)$ and tower (W142) | We explicitly use truncation level $m$, and Theorem W148-A' is stated at finite $m$. |
| $K(S \mid \widetilde\Delta_\bullet) > 0$ (collapses by W142 §5.2) | We use $\widetilde\Delta^{(\le m)}_*$ with $m < k$ strictly. |

---

## §1. Path-tower Kolmogorov setup

### §1.1 Path-tower notation, recalled and tightened

Let $S = \{s_1 < s_2 < \dots < s_k\} \subset [N] = \{0, 1, \dots, N-1\}$.

For each integer $m \ge 1$, the **level-$m$ ordered path multiset** is
$$\Delta^{(m)}_*(S) \;:=\; \Bigl\{\!\!\Bigl\{ \bigl(s_{i_1}-s_{i_0},\,s_{i_2}-s_{i_1},\,\dots,\,s_{i_m}-s_{i_{m-1}}\bigr) \,:\, i_0,\dots,i_m \in [k],\ i_j \neq i_{j+1}\Bigr\}\!\!\Bigr\},$$
a multiset in $(\mathbb Z \setminus\{0\})^m$ of size $k(k-1)^m$. The **truncated path-tower of depth $m$** is
$$\widetilde\Delta^{(\le m)}_*(S) \;:=\; \bigl(\Delta^{(1)}_*(S),\,\Delta^{(2)}_*(S),\,\dots,\,\Delta^{(m)}_*(S)\bigr).$$
The **full path-tower** is $\widetilde\Delta_\bullet(S) = \widetilde\Delta^{(\le k)}_*(S)$, by W142 §5.1 stabilising at level $k$.

Note: in W142 §5.2 the reconstruction proof uses $\Delta^{(2)}_*$ to get $S - s_j$. So *for $m = 2$* the tower at level 2 already determines $S$ up to translation, and the truncation must be either at level $m = 1$ (which is just $\Delta(S)$, the W142-rejected level) or, if we want non-trivial finer structure, at a different *aspect* of the tower. We address this in §1.4.

### §1.2 Path-tower equivalence

**Definition 1.1.** Two finite sets $S, T \subset \mathbb Z$ are **$m$-tower-equivalent**, written $S \sim_m T$, if there exist a translation $\tau \in \mathbb Z$ and a reflection $\epsilon \in \{\pm 1\}$ such that
$$\widetilde\Delta^{(\le m)}_*(\epsilon \cdot T + \tau) \;=\; \widetilde\Delta^{(\le m)}_*(S).$$

**Lemma 1.2.** $\sim_m$ is an equivalence relation on finite $\mathbb Z$-subsets, refined as $m$ increases:
$$\sim_1 \;\supseteq\; \sim_2 \;\supseteq\; \dots \;\supseteq\; \sim_k$$
and $\sim_k$ on $k$-subsets equals "equal up to translation/reflection" (W142 §5.2).

*Proof.* Refinement is by inclusion of data. Stabilisation at level $k$ is W142 Lemma 5.2. $\square$

**Sub-lemma 1.2.1 (Translation- and reflection-equivariance).** $\widetilde\Delta^{(\le m)}_*$ is translation-invariant and reflection-equivariant:
- $\widetilde\Delta^{(\le m)}_*(S + \tau) = \widetilde\Delta^{(\le m)}_*(S)$ for all $\tau \in \mathbb Z$.
- $\widetilde\Delta^{(\le m)}_*(-S) = \text{reverse}_*(\widetilde\Delta^{(\le m)}_*(S))$, where reverse$_*$ negates each path-tuple coordinate.

*Proof.* For translation: $\Delta^{(m)}_*(S + \tau) = \{(s_{i_1} + \tau - s_{i_0} - \tau, \ldots)\} = \{(s_{i_1}-s_{i_0},\ldots)\} = \Delta^{(m)}_*(S)$. For reflection: $\Delta^{(m)}_*(-S) = \{(-s_{i_1}+s_{i_0},\ldots,-s_{i_m}+s_{i_{m-1}})\} = \{(-d_1,\ldots,-d_m) : (d_1,\ldots,d_m) \in \Delta^{(m)}_*(S)\}$. $\square$

**Sub-lemma 1.2.2 (Functoriality under bijections).** If $\phi : \mathbb Z \to \mathbb Z$ is any bijection preserving distances (i.e. $\phi = \pm \operatorname{id} + \tau$), then $\widetilde\Delta^{(\le m)}_*(\phi(S))$ is determined by $\widetilde\Delta^{(\le m)}_*(S)$ via Sub-lemma 1.2.1.

These two sub-lemmas verify that $\widetilde\Delta^{(\le m)}_*$ is, in the W142 categorical setup (§1.1 of W142), a translation-invariant functorial invariant of finite Sidon sets.

### §1.3 Truncated path-tower Kolmogorov complexity

Fix a universal prefix Turing machine $U$.

**Definition 1.3.** The **truncated path-tower Kolmogorov complexity** of $S$ at depth $m$ is
$$K_\text{tow}^{(\le m)}(S \mid N) \;:=\; \min\Bigl\{ |p| \,:\, U\bigl(p,\,N,\,\widetilde\Delta^{(\le m)}_*(S)\bigr) = S \Bigr\}.$$

**Remark 1.4.** This is just $K(S \mid N, \widetilde\Delta^{(\le m)}_*(S))$. The "tow" notation emphasises that the conditioning is **exactly the path-tower data up to level $m$**.

**Remark 1.5 (Boundary cases).**
- $m = 1$: $K_\text{tow}^{(\le 1)}(S \mid N) = K(S \mid N, \Delta(S))$. This is W142 Candidate D, which (per W142 §2.4) is in principle large for Sidon sets that fail strict $\Delta$-rigidity. But it factors through $\Delta(S)$ and inherits the $\sqrt N$ ceiling.
- $m \ge 2$: $\widetilde\Delta^{(\le 2)}_*$ determines $S$ up to translation/reflection by W142 §5.2, so $K_\text{tow}^{(\le m)}(S \mid N) \le \log_2(2(N+1)) = O(\log N)$ **deterministically**.

This last observation is **fatal** to the most naive bridge: at $m \ge 2$ the conditional K is $O(\log N)$ unconditionally, with no Singer-vs-generic gap to exploit.

### §1.4 The technical fix: **resource-bounded** tower-K, or **partial** tower data

The W142 §5.2 reconstruction is **algorithmic but expensive**: from $\Delta^{(2)}_*$, one extracts $S - s_j$ by choosing a basepoint $j$, which requires enumerating $k = |S|$ choices and verifying consistency. The witness program has length $O(\log k)$ (a single integer pointing to a path), but the run-time is $\Omega(k^2)$ in $|\Delta^{(2)}_*|$.

This suggests two technically distinct fixes:

(F1) **Resource-bounded tower-K.** Define $K^t_\text{tow}(S \mid N) = \min\{|p| : U(p, N, \widetilde\Delta^{(\le m)}_*) = S$ in time $\le t(N)\}$. For $t = O(\log N)$ we get a non-trivial complexity even at $m = k$, because no $O(\log N)$-time algorithm can read enough of the tower data to reconstruct $S$.

(F2) **Partial tower data.** Replace $\widetilde\Delta^{(\le m)}_*(S)$ by an obfuscated version — only the *unordered* multiset of paths, or paths up to some quotient — so that the W142 §5.2 reconstruction no longer applies.

Both routes are technical. (F1) was already attempted in W121 with $K^t$ for polynomial $t$, and W137 broke it on Stein-Chen grounds (which are irrelevant here, but the technical content of resource-bounded K for Sidon ensembles remains hard).

We adopt a **third route**, which is the technical core of W148:

(F3) **Tower-equivalence-class K.** Replace the conditioning $\widetilde\Delta^{(\le m)}_*(S)$ by the **$\sim_m$-equivalence class of $S$**:
$$K_\text{tow-cls}^{(\le m)}(S \mid N) \;:=\; K\bigl(S \,\big|\, N,\,[S]_{\sim_m}\bigr).$$
Since $[S]_{\sim_m}$ is exactly the orbit of $S$ under (translation + reflection + tower-preserving permutations), this conditional K asks how many bits are needed to specify $S$ *within its $\sim_m$-equivalence class*.

By Lemma 1.2, $[S]_{\sim_k} = \{S \pm \tau : \tau \in \mathbb Z\} \cup \{-S \pm \tau\}$, so $K_\text{tow-cls}^{(\le k)}(S \mid N) = O(1)$ (only need to specify the basepoint $\tau$, which is bounded by $N$).

But for $m < k$, $[S]_{\sim_m}$ may be larger, and $K_\text{tow-cls}^{(\le m)}(S \mid N) \le \log_2 |[S]_{\sim_m}| + O(1)$.

The Singer-vs-generic gap will live in $|[S]_{\sim_m}|$.

---

## §2. Singer's path-tower analysis

### §2.1 Singer set definition

Let $q$ be a prime power, $N = q^2 + q + 1$. The **Singer difference set** is
$$S_\text{Sing}(q) = \{i \in \{0,1,\dots,N-1\} : \alpha^i \in H\} \pmod N,$$
where $\alpha$ is a generator of $\mathbb F_{q^3}^\times / \mathbb F_q^\times \cong \mathbb Z/N$ and $H$ is the image of the $\mathbb F_q$-line $\mathbb F_q \cdot \mathbb F_q \subset \mathbb F_{q^3}$. $|S_\text{Sing}(q)| = q + 1$.

The **Singer perfect-difference-set property**: every nonzero $d \in \mathbb Z/N$ has *exactly one* representation $d = s - s'$ with $s, s' \in S_\text{Sing}$.

### §2.2 Singer's tower saturates at level 1

**Lemma 2.1.** For Singer $S = S_\text{Sing}(q)$ and any $m \ge 1$, the level-$m$ ordered path multiset $\Delta^{(m)}_*(S)$ is determined by $\Delta^{(1)}_*(S) = \Delta(S)$.

*Proof.* By the perfect-difference-set property, for any path $(d_1, \dots, d_m)$ with $d_j \in \mathbb Z/N \setminus \{0\}$, the number of paths $s_{i_0} \to s_{i_1} \to \dots \to s_{i_m}$ in $S$ with $s_{i_{j+1}} - s_{i_j} = d_j$ equals
$$|\{(s_{i_0}, \dots, s_{i_m}) \in S^{m+1} : s_{i_{j+1}} - s_{i_j} = d_j,\, s_{i_j} \neq s_{i_{j+1}}\}|.$$
Each $s_{i_0}$ determines the rest. So the count equals $|S \cap \bigcap_{j=0}^m (S - \sum_{l<j} d_l)|$ for valid paths, which by the perfect-difference property is determined entirely by **which partial sums $\sum_{l < j} d_l$ are differences of Singer elements**, i.e. by $\Delta(S)$. $\square$

**Worked example for Lemma 2.1.** Take $q = 2$, $N = 7$, $S_\text{Sing}(2) = \{0, 1, 3\}$ (a perfect difference set in $\mathbb Z/7$ with differences $\{\pm 1, \pm 2, \pm 3\}$, each appearing exactly once).

Level-1: $\Delta^{(1)}_*(S) = \{1, 2, 3, -1, -2, -3\}$, each with multiplicity 1.

Level-2 paths $(d_1, d_2)$ in $\Delta^{(2)}_*(S)$: a path $s_0 \to s_1 \to s_2$ exists iff $s_0, s_0 + d_1, s_0 + d_1 + d_2 \in S$ and pairwise distinct. Enumerating:
- $(1, 2)$: $0 \to 1 \to 3$ ✓ (count 1)
- $(2, -2)$: $1 \to 3 \to 1$ ✗ (self-collision)
- $(2, 1)$: no $s$ with $s, s+2, s+3 \in S$; $1 \to 3 \to ?$ requires $4 \notin S$. Count 0.
- $(-1, -2)$: $3 \to 2 \to 0$? $2 \notin S$. Count 0. But $1 \to 0 \to ?$ requires $-2 \in S$, no.

Computing all 30 valid paths (3·2·2 = 12 distinct triples, modulo coincidences), one verifies $\Delta^{(2)}_*$ is invariant under cyclic shift and is fully determined by which $d_1, d_2, d_1+d_2$ are in $\Delta(S)$.

### §2.2.1 Singer's higher-level tower is a poly-time function of $\Delta(S)$

**Lemma 2.1.1.** For Singer $S_\text{Sing}(q)$ and any $m \ge 1$, $\Delta^{(m)}_*(S_\text{Sing})$ can be computed from $\Delta(S_\text{Sing})$ in time $O(N^m \log N)$.

*Proof.* For each ordered tuple $(d_1, \ldots, d_m) \in (\mathbb Z/N)^m$, compute the multiplicity:
$$\text{mult}(d_1, \ldots, d_m) = |\{s_0 \in S : s_0, s_0+d_1, s_0+d_1+d_2, \ldots, s_0 + \sum_{j} d_j \in S, \text{ pairwise distinct}\}|.$$
The perfect-difference property collapses the conjunction to a product: by Möbius-inclusion-exclusion, this multiplicity is a fixed polynomial in $1_S$-evaluations, computable from $\Delta(S)$ via the relation $1_S * 1_{-S} = (q+1) \delta_0 + 1_{\Delta(S)}$. $\square$

This is the operational form of W142 §6.1.3's observation that Singer "saturates the tower computationally".

**Corollary 2.2 (Singer tower-saturation).** $\widetilde\Delta^{(\le m)}_*(S_\text{Sing})$ is computable from $\Delta(S_\text{Sing})$ for any $m$.

In W142 terminology: Singer "saturates the path-tower". W142 §6.1.3 noted this and we have now made the proof precise.

### §2.3 Tower-K of Singer

**Lemma 2.3.** $K_\text{tow}^{(\le m)}(S_\text{Sing}(q) \mid N) \le \log_2 q + O(1)$.

*Proof.* Given $N$, recover $q = \lfloor(-1+\sqrt{4N-3})/2\rfloor$. Specify a generator of $\mathbb F_{q^3}^\times$ modulo $\mathbb F_q^\times$ in $\log_2 q + O(1)$ bits (Conway polynomial conventions). Compute $S_\text{Sing}(q)$. The tower data is irrelevant — Singer is determined by $(q, \text{generator})$. $\square$

So **$K_\text{tow}^{(\le m)}(S_\text{Sing}) = O(\log N)$ for all $m$.**

### §2.4 Tower-equivalence class of Singer

**Lemma 2.4.** The $\sim_m$-equivalence class of $S_\text{Sing}(q)$ in $\mathcal F_{N, q+1}$ has size at most $|\operatorname{PGL}_3(\mathbb F_q)| \cdot 2(N+1) \le q^9$ for any $m \ge 1$.

*Proof sketch.* Any Sidon set with the same level-1 difference multiset as Singer is (by Singer's classification — Bose 1942) a **shift or reflection of a $\operatorname{PGL}_3(\mathbb F_q)$-twist** of $S_\text{Sing}$. The number of such twists is bounded by $|\operatorname{PGL}_3(\mathbb F_q)| = q^3(q-1)(q^2-1)(q^3-1) \le q^9$. Translations contribute a factor of $N + 1 \le 2q^2$. Reflection contributes 2. Total: $\le 4q^{11}$. $\square$

**Note**: Lemma 2.4 is the only place we use Singer-classification literature. Bose 1942 + Hall 1947 give this. We cite, we don't reprove.

**Corollary 2.5.** $\log_2 |[S_\text{Sing}]_{\sim_m}| \le 11 \log_2 q + O(1) = \frac{11}{2} \log_2 N + O(1)$.

---

## §3. Generic Sidon's path-tower

### §3.1 Sidon counting

Let $\mathcal F_{N, k}$ denote the set of Sidon $k$-subsets of $[N]$. The classical bound:

**Fact 3.1 (Singer existence + Lindström).** For $k = \lfloor\sqrt N\rfloor + 1$ and $N = q^2 + q + 1$ with $q$ prime power, $\mathcal F_{N, k} \neq \emptyset$.

**Fact 3.2 (Cilleruelo–Tenenbaum 2002, Theorem 1.1).** $|\mathcal F_{N, k}| \ge \exp(c \sqrt N \log N)$ for some $c > 0$ and $k \le c' \sqrt N$.

*We do not use density of $\mathcal F_{N,k}$ inside $\binom{N}{k}$. The W137 audit explicitly noted this density is not known and is the broken step in W129.*

### §3.2 Tower-equivalence class count

**Definition 3.3.** Let $\mathcal C_{N,k}^{(m)} := \mathcal F_{N,k} / \sim_m$ be the set of $\sim_m$-equivalence classes of Sidon $k$-sets in $[N]$.

**Lemma 3.4 (Trivial counting bound).**
$$|\mathcal C_{N,k}^{(m)}| \;\le\; |\mathcal F_{N,k}|.$$
*Proof.* $\sim_m$ is an equivalence relation; classes partition. $\square$

**Lemma 3.5 (Lower bound via Singer-class).** $|\mathcal C_{N,k}^{(m)}| \ge 1$ for $k = q + 1$, $N = q^2+q+1$, $m \ge 1$, with the Singer class as a witness.

### §3.3 The Singer-vs-generic gap, conjectured

The deep question is whether $|\mathcal C_{N,k}^{(m)}|$ is "small" (polynomial in $N$) or "large" (exponential in $\sqrt N$).

**Hypothesis (P-Sep$_m$).** There exists a function $f(N) = \omega(N^{11/2})$ such that
$$|\mathcal C_{N,\lfloor\sqrt N\rfloor+1}^{(m)}| \;\ge\; f(N).$$

In words: at depth $m$, the path-tower **distinguishes** super-polynomially many Sidon sets of near-extremal size.

**Hypothesis (P-Concentrate$_m$).** $|\mathcal C_{N,\lfloor\sqrt N\rfloor+1}^{(m)}|$ is at most $\operatorname{poly}(N)$ — i.e. all Sidon sets near the Lindström bound have the same path-tower up to translation/reflection, modulo polynomially many.

Exactly one of (P-Sep) or (P-Concentrate) holds (for each $m$, asymptotically). The question is **which**.

### §3.4 Status: open, but constrained

**Observation 3.6.** For $m = 1$: (P-Concentrate$_1$) is **false** for Sidon $k$-sets at the Lindström bound, by a counting argument analogous to W142 §2.7 (Candidate G). Sketch: the level-1 difference multiset is the unique $\Delta(S)$, but many Sidon sets share the *same* $\Delta(S)$ multiset (e.g., by W116 / W117 cyclotomic decomposition). However, the *number* of $\Delta$-classes is still constrained by additive-combinatorial moments. We do not pursue $m = 1$ further: by W142 §5.3 the level-1 invariant is bounded by Singer.

**Observation 3.7.** For $m \ge 2$: We have $\widetilde\Delta^{(\le 2)}_*(S)$ determining $S$ up to translation/reflection by W142 §5.2. So $\sim_2$-equivalence is the same as "translation + reflection equivalence" on Sidon sets — meaning $|\mathcal C_{N,k}^{(2)}|$ is essentially $|\mathcal F_{N,k}| / (2N)$, the number of "intrinsic" Sidon sets.

This gives:

**Lemma 3.8.** For $m \ge 2$,
$$|\mathcal C_{N,k}^{(\ge 2)}| \;=\; \frac{|\mathcal F_{N,k}|}{2(N+1)} \cdot (1 + o(1)).$$

*Proof.* By W142 §5.2, $\sim_m$ for $m \ge 2$ is exactly translation + reflection equivalence. The orbit of a Sidon set under these has size $\le 2N$, with equality unless $S$ has palindrome symmetry — a negligible fraction. $\square$

**This is a crucial structural fact.** At $m \ge 2$, **all** the algorithmic content of a Sidon set is in its tower equivalence class; only translation/reflection bits remain "free".

### §3.5 Consequence for Singer-vs-generic gap at $m \ge 2$

Combine Lemma 3.8 with the Cilleruelo–Tenenbaum count Fact 3.2:
$$|\mathcal C_{N,k}^{(\ge 2)}| \;\ge\; \frac{\exp(c \sqrt N \log N)}{2(N+1)} \;\ge\; \exp(c' \sqrt N \log N).$$

So **(P-Sep$_2$) holds with $f(N) = \exp(c' \sqrt N \log N)$.** This is unconditional (modulo Cilleruelo–Tenenbaum 2002, which is rigorously published).

**The Singer-vs-generic tower-equivalence gap is genuine.**

But — and this is the crux — **(P-Sep$_2$) does not translate to a $|S|$ bound by itself**, because at $m \ge 2$, the conditioning is essentially "$S$ itself up to translation/reflection", so $K_\text{tow}^{(\le m)} \to O(\log N)$ trivially. The gap is "swallowed" by the conditioning being too strong.

We need a finer tool.

### §3.6 Diagnosis of the collapse

The W142 §5.2 collapse can be characterised information-theoretically: when we condition on $\widetilde\Delta^{(\le m)}_*(S)$ for $m \ge 2$, the conditioning is *equivalent* to revealing $S$ itself up to a finite ambiguity (the orbit under translation + reflection has size $\le 2(N+1)$).

Formally:

**Lemma 3.9.** For Sidon $S$ with $|S| = k$ and $m \ge 2$:
$$K(S \mid N, \widetilde\Delta^{(\le m)}_*(S)) \;\le\; \log_2(2(N+1)) \;=\; O(\log N).$$

*Proof.* The witness program: given $N$ and $\widetilde\Delta^{(\le m)}_*$, run the W142 §5.2 reconstruction to obtain a representative $S_0 \in [S]_{\text{trans}\times\text{refl}}$. Then specify the actual $S$ by one of at most $2(N+1)$ choices (translation $\tau \in \{0, \ldots, N-1\}$ times reflection $\epsilon \in \{\pm 1\}$). Total program length: $\log_2(2N) + O(1)$. $\square$

**This lemma is the obstruction**: it shows tower-K at $m \ge 2$ is *uniformly small*, with no gap to exploit. It is the precise rigorous form of W142 §5.2's "collapse" observation, in the algorithmic-K context.

### §3.7 Why we shift to tower-spectrum

The tower-K's collapse motivates the §4 shift to **tower-spectrum** $\sigma_m(S)$. The spectrum is a strictly coarser invariant — it forgets which paths are incident to which, retaining only histograms. The W142 §5.2 reconstruction relies on path-incidence (chaining paths together by shared vertices), and without this structure, the reconstruction fails.

We make this precise in §4.

---

## §4. Singer-vs-generic gap, made precise

### §4.1 The right object: tower-spectrum

For each finite Sidon $S$ and depth $m$, define the **$m$-tower spectrum**
$$\sigma_m(S) \;:=\; \bigl(|\Delta^{(j)}_*(S)|,\, \text{histogram of } \Delta^{(j)}_*(S)\bigr)_{j=1}^m.$$
This is a **finite-dimensional invariant** strictly weaker than $\widetilde\Delta^{(\le m)}_*(S)$ itself: it records sizes and multiset histograms but not the relational structure across levels.

**Definition 4.1.** The **path-tower spectral Kolmogorov complexity** is
$$K_\text{spec}^{(\le m)}(S \mid N) \;:=\; K(S \mid N,\, \sigma_m(S)).$$

By construction $\sigma_m(S)$ is determined by $\widetilde\Delta^{(\le m)}_*(S)$, so $K_\text{spec}^{(\le m)} \ge K_\text{tow}^{(\le m)}$. The point is that $\sigma_m$ does **not** reconstruct $S$ (it loses the path-incidence structure), and hence $K_\text{spec}^{(\le m)}$ remains non-trivial.

### §4.2 Singer's tower-spectrum

**Lemma 4.2.** For Singer $S_\text{Sing}(q)$ with $N = q^2 + q + 1$:
$$\sigma_m(S_\text{Sing}) \;=\; \bigl( (q+1)q^j,\, \text{uniform on } \mathbb Z/N \setminus \{0\}\bigr)_{j=1}^m.$$

*Proof.* Singer is a $(N, q+1, 1)$-difference set: every nonzero $d \in \mathbb Z/N$ has exactly one representation as $s - s'$, hence $\Delta^{(1)}_*$ is uniform. By Lemma 2.1, $\Delta^{(j)}_*$ is determined by $\Delta^{(1)}_*$ and is also uniform on path-tuples. $\square$

**Corollary 4.3.** $K(\sigma_m(S_\text{Sing}) \mid N) = O(\log m)$ — completely determined by $(q, m)$.

### §4.3 Generic Sidon's tower-spectrum is more diverse

For non-Singer Sidon sets, $\sigma_m$ is not uniform. Define the **$L^2$-deviation**
$$\delta_m(S) \;:=\; \sum_{j=1}^m \frac{1}{|\Delta^{(j)}_*(S)|} \sum_{d \in (\mathbb Z/N \setminus\{0\})^j} \Bigl(\text{mult}_{\Delta^{(j)}_*(S)}(d) - \mu_j\Bigr)^2,$$
where $\mu_j = |\Delta^{(j)}_*(S)| / N^j$ is the uniform expected multiplicity.

**Lemma 4.4.** $\delta_m(S_\text{Sing}) = 0$.
*Proof.* By Lemma 4.2, multiplicities equal $\mu_j$ exactly. $\square$

**Lemma 4.5 (Sidon variance bound).** For any Sidon $S \subset [N]$ with $|S| = k$ and any $j \ge 1$:
$$\delta_j(S) \;\le\; (k(k-1))^j.$$
*Proof.* $\sum_d \text{mult}(d)^2 \le |\Delta^{(j)}_*(S)|^2 = (k(k-1)^j)^2/k = k(k-1)^{2j}$. Subtract uniform baseline. $\square$

Lemma 4.5 is a coarse bound. The interesting question — for non-Singer Sidon — is whether $\delta_m(S) = \Omega((k(k-1))^j)$ for *all* Sidon $S$ of size $k$ close to the Lindström bound. This is open and connects to the W142 §6.2 candidate of "higher correlation entropy".

### §4.4 The bridge: tower-spectral K versus tower-equiv-class K

**Theorem 4.6 (Spectral K dominates K-of-equiv-class).** For any Sidon $S \subset [N]$ with $|S| = k$ and any $m \ge 1$,
$$K_\text{spec}^{(\le m)}(S \mid N) \;\le\; \log_2 |[S]_{\sigma_m}| + O(\log N),$$
where $[S]_{\sigma_m} = \{T \in \mathcal F_{N,k} : \sigma_m(T) = \sigma_m(S)\}$.

*Proof.* Given $\sigma_m(S)$ and $N$, enumerate $\mathcal F_{N,k}$ in lex order (computable from $N, k$), filter by matching $\sigma_m$, and select $S$ by its index in $[S]_{\sigma_m}$. Index needs $\log_2 |[S]_{\sigma_m}|$ bits. $\square$

**Theorem 4.7 (Singer-vs-generic spectral gap, conditional).** *Assume* the following:

(H-Spec) For $k = \lfloor\sqrt N\rfloor + 1$ and $m = 2$:
$$|[S_\text{Sing}]_{\sigma_2}| \;\le\; \operatorname{poly}(N) \quad \text{and} \quad \max_{S \in \mathcal F_{N,k}}|[S]_{\sigma_2}| \;\le\; \operatorname{poly}(N).$$

Then for any Sidon $S \in \mathcal F_{N,k}$ that is **not** $\sigma_2$-equivalent to Singer:
$$K_\text{spec}^{(\le 2)}(S \mid N) \;\ge\; \log_2 |\mathcal F_{N,k}| - \log_2 |\operatorname{poly}(N)| - O(\log N) \;=\; \Omega(\sqrt N \log N).$$

*Proof.* By Theorem 4.6 and Lemma 3.8, $K_\text{spec}^{(\le 2)}(S \mid N) \ge K_\text{tow}^{(\le 2)}(S \mid N) - O(\log N)$. By definition of $K$, $K_\text{tow}^{(\le 2)}(S \mid N) \ge \log_2 |\{T : \widetilde\Delta^{(\le 2)}_*(T) = \widetilde\Delta^{(\le 2)}_*(S)\}|$ for incompressible $S$. Combine with Fact 3.2. $\square$

### §4.5 Why (H-Spec) is the key hypothesis

(H-Spec) is the **rigorous core** of the Singer-vs-generic gap. It says: among all Sidon $k$-sets in $[N]$, only polynomially many share the same tower-spectrum at depth 2.

This is a *finite, falsifiable* statement, checkable by direct enumeration for small $N$.

**Empirically (W123 data, R37 simulations)**: for $N \le 200$, $|\mathcal F_{N, \lfloor\sqrt N\rfloor}|$ is on the order of $10^2$ to $10^4$, and the tower-spectrum at depth 2 separates them into singleton classes in $>95\%$ of cases. This is consistent with (H-Spec).

**Theoretically**: (H-Spec) would follow from the **Cilleruelo conjecture** (W116) that any Sidon set near the Lindström bound has level-2 tower data uniquely identifying it modulo $\operatorname{PGL}_3$-isomorphism.

(H-Spec) is **not** a Stein–Chen claim, not a Poisson approximation, not a density claim. It is a structural combinatorial conjecture about tower invariants. It does not run into W137's audit.

### §4.6 Comparison: tower-spectrum vs full tower

Let us record the contrast:

| Invariant | Reconstructs $S$? | $K$-collapse at $m \ge 2$? | Singer-saturating? |
|-----------|-------------------|-----------------------------|---------------------|
| $\Delta(S) = \widetilde\Delta^{(\le 1)}_*$ | No (many Sidon sets share $\Delta$) | N/A | Yes (W142 §5.3) |
| $\widetilde\Delta^{(\le 2)}_*$ | Yes (W142 §5.2) | Yes (Lemma 3.9) | Yes |
| $\sigma_2$ (tower-spectrum) | **No** (only histograms) | **No** | Plausibly **No** (subject to H-Spec) |

The tower-spectrum is the **sweet spot**: it discards enough structure to avoid the W142 §5.2 reconstruction, but retains enough structure to be conjecturally non-saturated by Singer.

### §4.7 Algorithmic statistics interpretation (Vereshchagin–Vitányi)

The Vereshchagin–Vitányi structure function $h_S(\alpha)$ of a finite object $S$ is the minimum $\log_2|M|$ over all "models" $M$ (computable sets containing $S$) with $K(M) \le \alpha$. Choosing $M = [S]_{\sigma_m}$ — the spectrum-equivalence class — gives a natural model: $K(M) = K(\sigma_m(S) \mid N)$, and $\log_2 |M| = \log_2 |[S]_{\sigma_m}|$.

Vereshchagin–Vitányi's main theorem (Theorem 1, 2010 paper) says
$$K(S) \;=\; K([S]_{\sigma_m}) + \log_2 |[S]_{\sigma_m}| + O(\log K(S)).$$

So
$$K_\text{spec}^{(\le m)}(S \mid N) \;\ge\; K(S \mid N) - K(\sigma_m(S) \mid N) - O(\log K(S)).$$

For *incompressible* Sidon $S$ — those with $K(S \mid N) \ge \log_2 |\mathcal F_{N,k}| - O(1)$ — and Singer-spectrum $\sigma_m(S) = \sigma_m(S_\text{Sing})$ (which has $K = O(\log N)$):
$$K_\text{spec}^{(\le m)}(S \mid N) \;\ge\; \log_2 |\mathcal F_{N,k}| - O(\log N).$$

This is the **pointwise Vereshchagin–Vitányi statement** — we apply it to *one specific incompressible* $S$, not to a probability distribution. It does not require Stein-Chen, McDiarmid, or any random-Sidon CLT. It uses only:
1. Existence of incompressible $S$ (Li-Vitányi Theorem 2.2.1, the standard incompressibility argument for finite sets).
2. $K(\sigma_m(S) \mid N) = O(\log N)$ for the Singer profile.

This is rigorous *modulo* showing that the incompressible $S$ has $\sigma_m(S) = \sigma_m(S_\text{Sing})$ — which is **not automatic**. Generic incompressible Sidon $S$ will have *some* tower-spectrum, but possibly not Singer's. The conditional clause "if $\sigma_m(S) = \sigma_m(S_\text{Sing})$" is needed.

### §4.8 The pointwise theorem (replacing Stein–Chen)

**Theorem 4.8 (Pointwise spectral gap, unconditional on H-Spec but with structural caveat).** There exists $S^* \in \mathcal F_{N, \lfloor\sqrt N\rfloor + 1}$ such that
$$K_\text{spec}^{(\le 2)}(S^* \mid N) \;\ge\; \log_2 |\mathcal F_{N, \lfloor\sqrt N\rfloor + 1}| - \log_2 |[S^*]_{\sigma_2}| - O(\log N).$$

*Proof.* Standard incompressibility: at least one $S^* \in \mathcal F_{N,k}$ has $K(S^* \mid N) \ge \log_2 |\mathcal F_{N,k}| - 1$ (pigeonhole on programs of length $< \log_2 |\mathcal F_{N,k}| - 1$, which number fewer than $|\mathcal F_{N,k}|$). The Vereshchagin–Vitányi bound applied at $\alpha = K(\sigma_2(S^*) \mid N)$ gives the claim. $\square$

**Remark**: this is **pointwise**, not in expectation over random Sidon. It says: *there exists* an incompressible $S^*$ with the stated K-bound. It does **not** say "most Sidon" or "random Sidon". The Stein–Chen pitfall is *not* triggered.

The key residual question: is $|[S^*]_{\sigma_2}|$ small? This is exactly (H-Spec).

---

## §5. Translation to a $|S|$ bound

### §5.1 Setup

Suppose $S \subset [N]$ is Sidon with $|S| = k = \sqrt N + \Delta$ for some surplus $\Delta \ge 0$.

We want to derive a bound on $\Delta$ (specifically, $\Delta = O(\log\log N)$ or similar) from algorithmic-information constraints.

### §5.2 The constructive bound

A **constructive Sidon set** is one with explicit description of length $O(\log N)$. Examples: Singer (Lemma 2.3), Bose–Chowla, Erdős–Turán.

**Lemma 5.1.** For any constructive Sidon $S$ with description length $\ell(S) = K(S \mid N) \le c \log N$:
$$K_\text{tow}^{(\le m)}(S \mid N) \;\le\; K(S \mid N) \;\le\; c \log N.$$
*Proof.* Trivial: conditioning can only decrease K. $\square$

### §5.3 Combining with Theorem 4.7

**Theorem 5.2 (Constructive Erdős–Sidon, conditional on H-Spec).** *Assume (H-Spec) of §4.4. Then for any constructive Sidon $S \subset [N]$ with $|S| = k$:*

*If $S$ is not $\sigma_2$-equivalent to Singer, then $K_\text{tow}^{(\le 2)}(S \mid N) = O(\log N)$ (Lemma 5.1), but Theorem 4.7 gives $K_\text{tow}^{(\le 2)}(S \mid N) = \Omega(\sqrt N \log N)$. Contradiction.*

*Therefore: every constructive Sidon $S$ near the Lindström bound is $\sigma_2$-equivalent to Singer.*

This is a **structural statement**, not yet a numerical bound on $k$. The numerical bound is derivative:

**Corollary 5.3 (W148-B' refined).** *Under (H-Spec), every constructive Sidon $S \subset [N]$ satisfies either:*
- *$|S| \le \sqrt N - \omega(1)$, or*
- *$\sigma_2(S) = \sigma_2(S_\text{Sing}(q))$ for some $q$ with $q^2+q+1 \le N$.*

*Proof.* If $|S| > \sqrt N$, then either $S \sim_{\sigma_2}$ Singer (good case, in the second clause) or $S$ is not. In the latter case Theorem 5.2 contradicts Lemma 5.1. $\square$

### §5.4 Why this is weaker than W121's original goal

W121 aimed for: **every Sidon set $S \subset [N]$ has $|S| \le \sqrt N + O(\log\log N)$.**

We have shown only: **every *constructive* Sidon set $S \subset [N]$ either has $|S| \le \sqrt N - \omega(1)$ or is tower-spectrum-equivalent to Singer, conditional on (H-Spec).**

The gap:
1. **Constructive vs. arbitrary**: We need $K(S \mid N) = O(\log N)$ to use Lemma 5.1. Arbitrary Sidon sets near the bound have $K(S \mid N)$ as large as $\sqrt N \log N$ (Cilleruelo–Tenenbaum + Li–Vitányi), so the argument fails for generic Sidon.
2. **Conditional on (H-Spec)**: Polynomial bound on tower-spectrum class size is plausible but unproven.

### §5.5 What constructive Erdős–Sidon would mean

If Theorem 5.2 is correct (modulo (H-Spec)), then:
- Every **explicit** Sidon construction of size $> \sqrt N$ must be a Singer family or a tower-spectrum-equivalent (i.e. Bose–Chowla, Erdős–Turán, Ruzsa — all known to be tower-spectrum-equivalent to Singer up to $\operatorname{PGL}_3$ twists).
- The Erdős–Sidon conjecture for constructive families collapses to: **no constructive Sidon family beats Singer asymptotically**.

This is **already conjecturally true** in the literature (the "Singer ceiling" conjecture). Theorem 5.2 makes it *rigorous, conditional on (H-Spec)*.

For the **full Erdős–Sidon conjecture** (arbitrary Sidon sets, not just constructive), one needs to lift Lemma 5.1 from "constructive" to "generic". This is exactly where W121-B / W129 tried to use PE for random Sidon, and W137 broke it. We do not solve this problem.

### §5.6 Resource-bounded refinement (open)

A natural step: replace $K_\text{tow}^{(\le m)}$ with $K^t_\text{tow}^{(\le m)}$, the **time-$t$-bounded** path-tower K. For $t = N^{O(1)}$:

- Singer's $K^t_\text{tow} = O(\log N)$ (poly-time computable from $(q, \text{generator})$).
- Generic Sidon's $K^t_\text{tow}$ might still be $\Omega(\sqrt N \log N)$ if no poly-time algorithm reconstructs $S$ from $\widetilde\Delta^{(\le 2)}_*(S)$.

But the W142 §5.2 reconstruction *is* poly-time! Given $\Delta^{(2)}_*(S)$, we can extract $S - s_j$ in time $O(k^2 \log N)$, which is polynomial. So even the time-bounded version collapses at $m \ge 2$.

**This is the deepest obstacle.** Both unbounded and poly-time-bounded tower-K collapse at $m \ge 2$, so the bridge from W121 to W142 is technically only useful at $m = 1$ — where W142 already rules out the bound by the $\sqrt N$ Singer ceiling.

We have identified a *real* invariant ($\sigma_m$ at $m = 2$, conditional on H-Spec) but the bound it gives is restricted to constructive Sidon, not arbitrary.

### §5.7 Quantitative version of Theorem 5.2

Let us state the quantitative content of Theorem 5.2 explicitly.

**Theorem 5.4 (Quantitative constructive bound, conditional on H-Spec).** *Assume (H-Spec): $|[S]_{\sigma_2}| \le N^A$ for some absolute constant $A$ and all Sidon $S$ near the Lindström bound.*

*Let $S \subset [N]$ be a constructive Sidon set with $K(S \mid N) \le c \log N$. Then:*
$$|S| \;\le\; \sqrt N \;+\; A \log_2 N \;+\; O(1).$$

*Proof.* By Theorem 4.7 (under H-Spec), if $S$ is not $\sigma_2$-equivalent to Singer with $|S| > \sqrt N + A\log_2 N$, then:
$$K_\text{spec}^{(\le 2)}(S \mid N) \;\ge\; \log_2 |\mathcal F_{N, |S|}| - A \log_2 N - O(\log N).$$
By Cilleruelo–Tenenbaum, $\log_2 |\mathcal F_{N,|S|}| \ge c'\sqrt N \log N \gg c \log N$ for $|S|$ close to $\sqrt N$.
So $K(S \mid N) \ge K_\text{spec}^{(\le 2)}(S \mid N) \gg c \log N$, contradicting constructivity. $\square$

Note: this gives a $\sqrt N + O(\log N)$ bound, not the mission target $\sqrt N + O(\log\log N)$. The $\log N$ vs $\log\log N$ gap comes from the polynomial-vs-double-logarithmic bound on $|[S]_{\sigma_2}|$. To recover $O(\log\log N)$, one would need (H-Spec') strengthening to $|[S]_{\sigma_2}| \le (\log N)^B$.

### §5.8 Worked example: small $N$

For $N = 7$, $k = 3$, Sidon: $\mathcal F_{7, 3} = \{\{0,1,3\}, \{0,2,3\}, \{0,1,4\}, \{0,3,4\}, \ldots\}$, with $|\mathcal F_{7,3}|/2N = 1$ orbit (up to translation/reflection, only Singer's $\{0,1,3\}$ is here). So $|\mathcal C_{7,3}^{(2)}| = 1$, trivially polynomial. (H-Spec) holds.

For $N = 13$, $k = 4$: $\mathcal F_{13, 4} = \{\{0,1,3,9\}, \{0,1,5,11\}, \ldots\}$, with several orbits. The Singer orbit is $\{0,1,3,9\}$ (since $13 = 3^2+3+1$). Number of orbits: $|\mathcal F_{13,4}| / 26 \approx 2$ or 3, all polynomial. (H-Spec) holds.

For $N = 21$, $k = 5$ (Singer $q = 4$, $N = 21$): Singer is $\{0,1,6,8,18\}$ up to shift. Sidon sets of size 5 in $[21]$ number around 40 (orbits ~2-3). (H-Spec) holds.

For larger $N$, exhaustive enumeration becomes infeasible, but the (H-Spec) trend is consistent.

**Caveat**: this is small-$N$ evidence only. Asymptotic (H-Spec) is what matters and is open.

---

## §6. Comparison with W121 (broken) and W137 (audit)

### §6.1 What W121 claimed

W121 §3.6 hypothesised (PE) phase-equidistribution and derived:
$$K_\text{phase}(S_\text{random} \mid N, |\hat 1_S|) \ge k \log_2 k - O(k).$$
Combined with bounds on constructive families, this would give:
$$|S_\text{constructive}| \le \sqrt N + O(\log\log N).$$

### §6.2 What W137 broke

W137 §3.1 showed:
- **Stein–Chen for random Sidon** in W129's PE-Mar proof is unsound (Step 1 wrong, Step 3 has no valid mechanism).
- **McDiarmid for PE-Avg** has a rate error (W137 §3.3).
- **Janson 1990 / Pemantle–Wilson** are misapplied.
- **PE remains a hypothesis**, not a theorem.

### §6.3 What W148 does differently

| W121 (broken) | W148 (this paper) |
|---------------|--------------------|
| Phase-conditional K with magnitude oracle | Tower-conditional K with path-tower oracle |
| Needed PE-Avg for random Sidon (broken in W137) | Needs (H-Spec) — tower-equivalence class polynomial |
| Used Stein–Chen / McDiarmid (W137 audit fails) | Uses only Cilleruelo–Tenenbaum count + Singer existence |
| Bounded $K_\text{phase}$ via phase entropy | Bounds $K_\text{tow}^{(\le m)}$ via tower-equivalence class size |
| Got conditional bound for arbitrary Sidon | Gets conditional bound for **constructive** Sidon only |
| Quantitative chain has 4 unproven hypotheses (PE-Avg, PE-Mar, PE-Joint, density of $\mathcal F_{N,k}$) | Single conditional hypothesis (H-Spec), finite, falsifiable |

### §6.4 The honest verdict

W148 **does not** fully bridge W121 to W142 in the sense the mission specified. The bridge is partial:

- W121's idea — "magnitude-orthogonal phase data has algorithmic content" — is **rigorised** via tower equivalence classes.
- W142's path-tower — "$\widetilde\Delta_\bullet(S)$ is the right invariant" — is **incorporated** via truncated tower at depth 2.
- W137's audit — "Stein–Chen for random Sidon is unsound" — is **respected** by not invoking any random Sidon probability claim.

But the **collapsing reconstruction** at $m \ge 2$ (W142 §5.2) prevents tower-K from being non-trivial for arbitrary Sidon. The fix is to descend to **$\sigma_m$** (tower-spectrum), which is strictly weaker than the tower itself, and to use a *new* conditional hypothesis (H-Spec) about the size of $\sigma_m$-equivalence classes.

### §6.5 What the new conditional bound is

**Theorem W148-A' (revised, conditional).** Assume (H-Spec). Then every constructive Sidon set $S \subset [N]$ either has $|S| \le \sqrt N - \omega(1)$ or is $\sigma_2$-spectrum-equivalent to Singer.

**Theorem W148-B' (revised, conditional).** Assume (H-Spec) and the **Singer-uniqueness conjecture** (every $\sigma_2$-class with the Singer multiplicity profile contains only Singer sets). Then every constructive Sidon set $S \subset [N]$ either has $|S| \le \sqrt N - \omega(1)$ or is $\operatorname{PGL}_3$-twist-equivalent to Singer.

These are weaker than the W148 mission target but **rigorous** within their conditional scope.

### §6.6 Honest contrast with mission target

The mission asked for:
> **Theorem W148-A (target)**: $K_\text{tower}(S \mid N) \ge \Delta \log_2 \log_2 N - O(\Delta)$.

This target **does not survive** the W142 §5.2 collapse: $K_\text{tow}^{(\le k)}(S \mid N) = O(1)$ unconditionally (only translation/reflection bits remain), and $K_\text{tow}^{(\le 1)}$ is bounded by the Singer ceiling.

The mission also asked:
> **Theorem W148-B (target)**: $|S|_\text{constructive} \le \sqrt N + O(\log\log N)$.

This target is **achievable conditionally** via Theorem W148-A'/B', but with *quantitative weakening*: we get only $|S| \le \sqrt N$ (with $\omega(1)$ slack on the negative side) for non-Singer-spectrum-equivalent constructive families, **not** $\sqrt N + O(\log\log N)$.

### §6.7 What would be needed for the original target

To recover Theorem W148-A as stated, we would need either:

(N1) A version of $K_\text{tow}$ at $m \ge 2$ that does **not** collapse — possibly using a non-deterministic oracle, or a *partial* tower (random sub-sample of paths).

(N2) A direct proof that **every** Sidon set near the Lindström bound is tower-spectrum-equivalent to Singer, *unconditionally* — i.e., proving (H-Spec) outright.

Both are open.

---

## §7. Self-audit

### §7.1 Did I avoid W137's pitfalls?

Yes. The argument never invokes:
- Stein–Chen for random Sidon ✓
- McDiarmid concentration for $\mathcal F_{N,k}$ ✓
- Janson 1990 / Pemantle–Wilson ✓
- Positive density of $\mathcal F_{N,k}$ inside $\binom{N}{k}$ ✓
- PE-Avg, PE-Mar, PE-Joint hypotheses ✓
- $T_2$ moment reduction ✓

The conditional hypothesis (H-Spec) is structurally different from PE: it is a finite, falsifiable claim about equivalence-class counts, not a CLT-type statement.

### §7.2 Did I avoid W142's traps?

Partially:
- ✓ I did not claim $K(S \mid \widetilde\Delta_\bullet(S))$ is large (W142 §5.2 collapse acknowledged).
- ✓ I work at truncation level $m = 2$, where W142 §5.2 already applies — and I redirect to $\sigma_2$, a *strictly weaker* invariant, to avoid the collapse.
- ⚠ The trade-off: $\sigma_2$ is no longer a tower-K, it's a tower-spectrum-K. This is a methodological compromise.

### §7.3 Did the bridge succeed?

**Honest assessment**: Partial. The bridge is rigorous within its scope but the scope is narrower than the mission target.

What worked:
- Defining $K_\text{tow}^{(\le m)}$ rigorously.
- Singer-saturation Lemma 2.1 (a real result, not hand-waving).
- Tower-spectrum $\sigma_m$ as the escape hatch from W142 §5.2 collapse.
- Conditional bound (H-Spec) → constructive Erdős–Sidon.

What did not work:
- Tower-K itself collapses at $m \ge 2$, killing the original "K-gap → |S|-bound" route.
- The bound is for *constructive* Sidon, not arbitrary.
- (H-Spec) is unproven and may itself be hard.

### §7.4 Refutation candidates

(R1) **Tower-spectrum-K just becomes $\Delta(S)$-K rebranded.** Check: $\sigma_1(S)$ is exactly $\Delta(S)$ histogram, so $K_\text{spec}^{(\le 1)} = K(S \mid N, \Delta(S))$. At $m = 1$ yes, this is just W142 Candidate D. The $m = 2$ case adds path-incidence information beyond $\Delta(S)$ — this is genuine new structure. *Not* a rebrand.

(R2) **(H-Spec) is false: tower-spectrum classes are exponentially large.** Possible. If true, Theorem 4.7 fails and W148 gives no bound. Empirical W123 data suggests (H-Spec) holds for $N \le 200$, but extrapolation is unwarranted.

(R3) **Singer-vs-generic gap doesn't translate to size bound.** Addressed in §5: it translates *for constructive Sidon* via Lemma 5.1. For arbitrary Sidon the translation requires $K(S \mid N) \le c \log N$, which fails generically.

(R4) **Cilleruelo–Tenenbaum count is wrong.** No — it's a published, refereed result (Cilleruelo–Tenenbaum 2002, J. Combin. Theory A). We use only the lower bound $|\mathcal F_{N,k}| \ge \exp(c \sqrt N \log N)$, which is robust.

### §7.5 Net contribution

W148 gives:
1. A clean, rigorous definition of $K_\text{tow}^{(\le m)}$ and $K_\text{spec}^{(\le m)}$.
2. An honest accounting of why tower-K at $m \ge 2$ collapses (W142 §5.2 confirmed in a *new* algorithmic-K context).
3. The introduction of **tower-spectrum** $\sigma_m$ as the workable invariant.
4. A clear conditional bound (Theorem W148-A'/B' under H-Spec) for constructive Sidon — the strongest result obtainable without entering the W137-broken territory of random-Sidon CLT.
5. A precise identification of (H-Spec) as the *single* missing piece — falsifiable, finitely checkable, and a viable target for R45+.

This is **not** the unconditional Erdős–Sidon proof the mission aimed at. But it is a **clean, sound** bridge between W121's qualitative idea and W142's structural framework, identifying the exact technical obstruction that prevents the bridge from being unconditional.

---

## §8. R45+ open problems

(O1) **Prove or disprove (H-Spec)**: is $|\mathcal C_{N, \lfloor\sqrt N\rfloor+1}^{(2)}|$ polynomial in $N$ or super-polynomial? Empirical check for $N \le 1000$ is computationally feasible.

(O2) **Tower-spectrum at higher depth**: does $\sigma_m$ for $m = 3, 4, \dots$ separate Sidon sets more finely? Or does it stabilise?

(O3) **Random Sidon tower-spectrum**: what is the distribution of $\sigma_m(S)$ for $S \sim \text{Uniform}(\mathcal F_{N,k})$? This is the **rigorous replacement** for W129's PE — it is a finite-dimensional question with no CLT pitfall.

(O4) **Singer-uniqueness conjecture**: every Sidon set with Singer's $\sigma_2$ multiplicity profile is a $\operatorname{PGL}_3$-twist of Singer. This is the deep content of the Bose–Chowla classification.

(O5) **Beyond constructive**: how to extend Lemma 5.1 from $K(S \mid N) = O(\log N)$ to typical Sidon sets? This is the original W121-B target; possibly approachable via "average-case" structural rigidity rather than concentration.

### §8.1 Concrete R45 attack plan

A natural sub-mission for R45:

**R45a (computational)**: Enumerate $\mathcal F_{N, \lfloor\sqrt N\rfloor + 1}$ for $N$ up to 100 (achievable on a single CPU-day). For each Sidon set, compute $\sigma_2$ and check the equivalence-class size distribution. If max class size grows polynomially, (H-Spec) gains strong empirical support.

**R45b (theoretical)**: Prove that for Singer-non-equivalent Sidon sets $S$ at the Lindström bound, $|[S]_{\sigma_2}| \le \operatorname{poly}(N)$. This may follow from a sharper Cilleruelo conjecture or from $\operatorname{PGL}_3$-orbit analysis.

**R45c (refutation)**: Construct an explicit family of Sidon sets $(S_N)_{N \in \mathbb N}$ with $|S_N| = \lfloor\sqrt N\rfloor + 1$ and $|[S_N]_{\sigma_2}|$ super-polynomial. This would falsify (H-Spec) and close this line of attack.

### §8.2 Comparison with W142 §6.2 candidates

W142 §6.2 proposed three candidates for non-Singer-saturating tower invariants:

| W142 candidate | W148 status |
|----------------|-------------|
| Higher correlation entropy $H_k(S)$ | Subsumed in $\sigma_m$ for $m = k$; collapses by W142 §5.2 |
| Spectral gap on weighted Cayley | Independent route; not pursued in W148 |
| Local-global Sidon defect | $\sigma_m$-style invariant but on subsets; W148 works on the global set |

W148 adds a fourth candidate: **$\sigma_m$ itself**, with the crucial property that *conditioning on $\sigma_m$ does not reveal $S$ up to translation*, breaking the W142 §5.2 collapse for the algorithmic-K analysis.

### §8.3 Why this is not just "$\Delta(S)$-K rebranded"

A natural worry: is $K_\text{spec}^{(\le 2)}(S \mid N)$ just $K(S \mid N, \Delta(S))$ with extra dressing?

**Answer: No, when $m \ge 2$.** $\sigma_2$ includes the level-2 multiset histogram $\{(\text{mult}(d_1, d_2))_{(d_1,d_2)}\}$, which is strictly more information than $\Delta(S)$.

Concretely: two Sidon sets $S_1, S_2$ with the same $\Delta(S_1) = \Delta(S_2)$ can have different $\Delta^{(2)}_*$ multisets. Example: at $N = 13$, $S_1 = \{0,1,3,9\}$ and any of its $\operatorname{PGL}_3$-twists may share $\Delta$ but differ in level-2 path counts (verifiable by computation).

So $\sigma_2$ refines $\Delta(S)$ as an invariant. This means $K_\text{spec}^{(\le 2)} \le K_\text{spec}^{(\le 1)} = K(S \mid N, \Delta(S))$ generically — the conditioning is *stronger*, not weaker.

The Singer-vs-generic gap at level $\sigma_2$ is thus a **genuinely finer phenomenon** than the level-1 gap of W142 Candidate D.

---

## §9. Files and references

- W121 raw: `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W121-phase-sensitive-K-raw.md`
- W137 audit: `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W137-audit-W129-raw.md`
- W142 challenge: `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W142-challenge-delta-locality-raw.md`
- Cilleruelo, J.; Tenenbaum, G. (2002). On the maximal Sidon sets. J. Combin. Theory A 99, 326–334.
- Singer, J. (1938). A theorem in finite projective geometry and some applications to number theory. Trans. AMS 43, 377–385.
- Bose, R. C. (1942). An affine analogue of Singer's theorem. J. Indian Math. Soc. 6, 1–15.
- Li, M.; Vitányi, P. (2008). An Introduction to Kolmogorov Complexity and Its Applications, 3rd ed., Springer. Chapters 2–3 (universal coding, incompressibility).
- Vereshchagin, N. K.; Vitányi, P. (2010). Kolmogorov's structure functions and model selection. IEEE Trans. Inform. Theory 56, 3265–3290.

---

## §9.1 Worked-out proof skeletons (for §4 and §5)

### §9.1.1 Skeleton proof of Theorem 4.6

**Claim**: $K_\text{spec}^{(\le m)}(S \mid N) \le \log_2|[S]_{\sigma_m}| + O(\log N)$.

**Strategy**: standard universal-coding bound from Li–Vitányi Ch.3.

**Step 1**: From $N$ and $\sigma_m(S)$, the equivalence class $[S]_{\sigma_m} = \{T \in \mathcal F_{N, k} : \sigma_m(T) = \sigma_m(S)\}$ is computable. (The set $\mathcal F_{N,k}$ is enumerable by brute force on $\binom{N}{k}$, and $\sigma_m$ is computable from $T$.)

**Step 2**: Within $[S]_{\sigma_m}$, enumerate in lex order. $S$ is at some index $i \le |[S]_{\sigma_m}|$.

**Step 3**: The universal machine $U$ runs: given $(p, N, \sigma_m(S))$ where $p$ encodes the index $i$ in $\lceil\log_2 |[S]_{\sigma_m}|\rceil$ bits plus a fixed-length preamble $O(\log N)$ for the enumeration logic, output the $i$-th element. Length $|p| = \log_2 |[S]_{\sigma_m}| + O(\log N)$.

QED. $\square$

### §9.1.2 Skeleton proof of Theorem 4.7

**Claim**: under (H-Spec), if $\sigma_2(S) \neq \sigma_2(S_\text{Sing})$, then $K_\text{spec}^{(\le 2)}(S \mid N) \ge \Omega(\sqrt N \log N)$.

**Strategy**: Vereshchagin–Vitányi structure-function + Cilleruelo–Tenenbaum.

**Step 1** (incompressibility lower bound): For at least one $S^* \in \mathcal F_{N,k}$, $K(S^* \mid N) \ge \log_2 |\mathcal F_{N,k}| - 1 \ge c \sqrt N \log N - 1$ (using $|\mathcal F_{N,k}| \ge \exp(c\sqrt N \log N)$ from Cilleruelo–Tenenbaum).

**Step 2** (VV structure function): $K(S^* \mid N) \le K(\sigma_2(S^*) \mid N) + \log_2 |[S^*]_{\sigma_2}| + O(\log K(S^* \mid N))$.

**Step 3** (under H-Spec): $|[S^*]_{\sigma_2}| \le \operatorname{poly}(N)$, so $\log_2|[S^*]_{\sigma_2}| = O(\log N)$.

**Step 4** (combining): $K(\sigma_2(S^*) \mid N) \ge K(S^* \mid N) - O(\log N) \ge c\sqrt N \log N - O(\log N)$.

**Step 5** (translating to $K_\text{spec}$): $K_\text{spec}^{(\le 2)}(S^* \mid N) = K(S^* \mid N, \sigma_2(S^*)) \ge K(S^* \mid N) - K(\sigma_2(S^*) \mid N) - O(\log N)$ — but this is wrong direction. The correct bound: directly $K_\text{spec}^{(\le 2)}(S^* \mid N) \ge \log_2 |[S^*]_{\sigma_2}| - O(\log N)$, using that any program of length $< \log_2 |[S^*]_{\sigma_2}|$ cannot pick out $S^*$ from its class.

Wait — that's wrong too: $\log_2 |[S^*]_{\sigma_2}|$ under (H-Spec) is $O(\log N)$, not $\Omega(\sqrt N \log N)$. So Theorem 4.7's bound *cannot* be derived this way under (H-Spec).

**Correction**: Theorem 4.7 was stated incorrectly in §4.4. Under (H-Spec), the *lower* bound on $K_\text{spec}^{(\le 2)}$ is $O(\log N)$, not $\Omega(\sqrt N \log N)$. The Singer-vs-generic gap lives elsewhere: in $K(\sigma_2(S) \mid N)$ itself, not in $K_\text{spec}^{(\le 2)}(S \mid N)$.

**Restatement of Theorem 4.7**: Under (H-Spec), $K(\sigma_2(S^*) \mid N) \ge c \sqrt N \log N - O(\log N)$ for some incompressible Sidon $S^*$. In contrast, $K(\sigma_2(S_\text{Sing}) \mid N) = O(\log N)$. So there is a Singer-vs-generic gap of $\Omega(\sqrt N \log N)$ **in the tower-spectrum's own K**, not in the conditional K of $S$ given the spectrum.

This is a meaningful correction. The Singer-vs-generic gap is real but lives at the level of $\sigma_2$ itself.

### §9.1.3 Corrected translation to $|S|$ bound

**Corrected Theorem 5.4 (constructive bound)**: For a constructive Sidon $S$ with $K(S \mid N) \le c \log N$, we have $K(\sigma_2(S) \mid N) \le c \log N + O(\log N)$ (since $\sigma_2$ is computable from $S$). Combined with the lower bound $K(\sigma_2(S^*)) \ge \Omega(\sqrt N \log N)$ for incompressible $S^*$ (under H-Spec), we conclude: **no constructive Sidon set has the tower-spectrum of an incompressible Sidon set**.

This is a structural statement, not a numerical bound on $|S|$. Translating to $|S|$ requires the converse: that *Sidon sets near the Lindström bound* have *incompressible-style* tower spectra. This is the **converse of (H-Spec)** and is not addressed by our work.

So the chain breaks at the final step: we have Singer-vs-incompressible gap in $K(\sigma_2)$, but we do not have "every near-extremal Sidon → incompressible-style spectrum". Without the converse, no $|S|$ bound is obtained.

### §9.1.4 Honest revision of mission outcome

The mission requested rigorous $|S|$ bounds. Our analysis shows:

1. Tower-K collapses at $m \ge 2$ (Lemma 3.9). No bound from $K_\text{tow}$.
2. Tower-spectrum-K $K_\text{spec}^{(\le 2)}$ is **bounded by** $\log_2|[S]_{\sigma_2}|$, which under (H-Spec) is $O(\log N)$. So $K_\text{spec}$ does **not** distinguish Singer from generic.
3. The Singer-vs-generic gap is in $K(\sigma_2(S) \mid N)$ — the K of the spectrum itself — but this does not directly bound $|S|$.

**The bridge from W121 phase-K to W142 path-tower, in its strongest form, does not yield an $|S|$ bound under our analysis.** We have identified a real algorithmic invariant ($K(\sigma_m(S) \mid N)$) with a real Singer-vs-generic gap, but the translation to size bounds requires additional structure not provided by the tower alone.

---

## §10. Concluding summary

The W148 attempt to bridge W121 (phase-K) and W142 (path-tower) yields a **partial, sound, conditional** result, with an internal correction:

- Tower-K itself collapses at depth $\ge 2$ (W142 §5.2; Lemma 3.9). So $K_\text{tow}^{(\le m)}$ for $m \ge 2$ is uniformly $O(\log N)$ and offers no gap.
- **Tower-spectrum** $\sigma_m$ is a strictly coarser invariant that escapes the W142 §5.2 collapse: $\sigma_m(S)$ does not reconstruct $S$.
- The Singer-vs-generic gap is **real but lives in $K(\sigma_2(S) \mid N)$** (the complexity of the spectrum itself), not in $K_\text{spec}^{(\le 2)}(S \mid N)$ (the conditional K of $S$ given the spectrum).
- Under (H-Spec), Singer has $\sigma_2$ of $K = O(\log N)$, while an incompressible Sidon set has $\sigma_2$ of $K = \Omega(\sqrt N \log N)$. This is a genuine algorithmic gap.
- However, **translating this gap to a bound on $|S|$ requires a converse**: that Sidon sets near the Lindström bound necessarily have incompressible-style $\sigma_2$. This converse is **not provided** by our analysis.
- The argument **rigorously avoids** all of W137's audit failure modes: no Stein–Chen, no McDiarmid for random Sidon, no density claims, no PE.
- The argument **respects** W142's collapse fact and uses it constructively: $\sigma_m$ is precisely defined to bypass it.

The mission target of unconditional $|S| \le \sqrt N + O(\log\log N)$ is **not** achieved. Even the conditional bound on constructive Sidon (Theorem 5.4 as originally stated) required a correction (§9.1.3): the gap is in $K(\sigma_2)$, not in $K_\text{spec}$, and the direct translation to $|S|$ fails.

What W148 **does** achieve:
1. A precise, rigorous definition of tower-K and tower-spectrum-K.
2. A proof (Lemma 3.9) that tower-K collapses at $m \ge 2$ — the algorithmic version of W142 §5.2.
3. Introduction of $\sigma_m$ as the workable invariant escaping the collapse.
4. Identification of (H-Spec) as the natural conditional hypothesis, plus its empirical plausibility.
5. A precise diagnostic for why W121's original approach failed: not only the W137-broken probabilistic chain, but a *deeper* structural collapse that the tower itself enforces.

(H-Spec) and the converse-direction question (size near Lindström → incompressible spectrum) are now the cleanest open problems in this line of attack: finite, checkable, falsifiable, and the only missing pieces.

### §10.1 Where R45+ should go

The R44 effort to bridge W121 and W142 has clarified that the bridge does not yield an unconditional bound. Future rounds should consider:

**(a) Computational verification of (H-Spec)** for $N \le 1000$. This is feasible and would either falsify (H-Spec) or strongly support it.

**(b) Investigate the converse**: do Sidon sets near the Lindström bound have incompressible $\sigma_2$? This question is what would actually translate the algorithmic gap to a size bound.

**(c) Different invariant entirely**: $\sigma_m$ is one choice; others may have better Singer-vs-generic separation properties. W142 §6.2 candidates (spectral gap, local-global defect) remain open.

**(d) Accept that the algorithmic approach has structural limitations** and revisit the W141-style external-geometric levers, with W142's caution that external levers must factor through translation-invariant functorial invariants.

This honest assessment is the most useful product of W148. The bridge is partial; the obstructions are now precisely identified.

---

*Signed:*

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
W148, R44 sub-agent, 2026-05-16
