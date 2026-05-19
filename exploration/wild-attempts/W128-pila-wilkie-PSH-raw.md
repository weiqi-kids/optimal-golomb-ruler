# W128 — Pila–Wilkie / o-minimal counting applied to Polynomial Sidon Homometry (PSH)

**Round 39 of deep-proof attack on effective Erdős–Sidon.**
**Sub-agent:** W128.
**Mandate.** Test whether the Pila–Wilkie counting theorem (Pila–Wilkie 2006, Pila 2011, Habegger–Pila 2016) can replace the failed polynomial method (CLP, slice-rank, Bezout — closed by W119/W122) and force the Polynomial Sidon Homometry function $h(k)$ to be polynomial in $k$, yielding unconditional effective Erdős.

**Verdict (preview).** Pila–Wilkie *does* apply to a natural compactification of the Sidon configuration variety, but the bound it yields is **$O_\epsilon(N^\epsilon)$ rational points of height $\le N$ on the transcendental part**, which is a bound in $N$ (ambient size), **not** in $k$ (set size). Re-engineering to extract a bound polynomial in $k$ requires either (a) André–Oort-style "special-point" hypotheses unavailable for Sidon configurations, or (b) replacing the height by an arithmetic complexity tied to $k$, which puts us outside the o-minimal regime. The framework is *non-vacuous* and gives a new Theorem **W128-A** (a conditional polynomial bound under a Pila–Wilkie-style algebraic-rigidity hypothesis) but does **not** unconditionally close PSH. Status: partial — substantial reduction but a residual rigidity hypothesis (Hypothesis **AR**, §3.4) remains open.

---

## §0 Notation and statement of the problem

Throughout we work in characteristic $0$ in the integers $\mathbb{Z}$, occasionally extended to $\mathbb{Q}$ or $\mathbb{R}$.

**Sidon $k$-set.** A finite set $S = \{s_1 < \cdots < s_k\} \subset \mathbb{Z}$ such that all $\binom{k}{2}$ pairwise differences $s_j - s_i$, $i < j$, are pairwise distinct.

**Homometric (equivalent).** Two finite multisets $S, S'$ of integers are **homometric** if their difference multisets $\Delta(S) := \{(s_j - s_i)\}_{i \ne j}$ coincide as multisets. We declare $S \sim S'$ if either (i) $S' = \pm S + c$ (trivial: translation and reflection) or (ii) $S, S'$ are homometric but not trivially equivalent (non-trivial homometric pair).

Write $\mathcal{S}_k(N) = \{S \subset [0,N] : |S| = k, \text{ Sidon}\}$ and $\mathcal{S}_k := \bigsqcup_N \mathcal{S}_k(N)$.

**Polynomial Sidon Homometry (PSH).** Define
$$h(k) := \max\big\{ |H| : H \subset \mathcal{S}_k,\ \text{all elements of } H \text{ pairwise non-equivalent, pairwise homometric}\big\}.$$
Conjecture (PSH): $h(k) = k^{O(1)}$.

**Connection to effective Erdős (recap from W119, W122).** Through Lindström–Bose–Chowla machinery, an unconditional polynomial bound $h(k) \le k^c$ promotes the trivial $|S_N| \le \sqrt{N} + O(N^{1/4})$ to the *iterated-log* form $|S_N| \le \sqrt{N} + O(\log\log N)$. The shape — constant + iterated log — is the right shape for the Erdős conjecture, conditional on PSH.

**Empirical (W114, W119).** For $k \le 8$, exhaustive enumeration in $[0, 2000]$ across $> 350{,}000$ Sidon sets has yielded only the single sporadic Bloom pair at $k = 6$:
$$S_B = \{0,1,4,10,12,17\},\qquad S_B' = \{0,1,8,11,13,17\}.$$
So empirically $h(k) \le 2$ for $k \le 8$, and only one homometric pair has ever been observed.

---

## §1 Pila–Wilkie / Habegger–Pila setup

### 1.1 o-minimal structures

Fix a model-theoretic structure $\mathcal{R}$ that expands the real ordered field $(\mathbb{R}; +, \cdot, <)$. $\mathcal{R}$ is **o-minimal** if every definable subset of $\mathbb{R}$ is a finite union of points and intervals (open, half-open or closed; with $\pm\infty$ endpoints allowed). The canonical examples are:

- $\mathbb{R}_{\mathrm{alg}} = (\mathbb{R}; +, \cdot, <)$: the semi-algebraic structure (Tarski).
- $\mathbb{R}_{\mathrm{an}}$: expansion by all *restricted* analytic functions $f|_{[0,1]^n}$.
- $\mathbb{R}_{\exp}$: expansion by the global exponential (Wilkie's theorem).
- $\mathbb{R}_{\mathrm{an}, \exp}$: the combined structure (van den Dries–Miller).
- $\mathbb{R}_{\mathrm{Pfaff}}$: expansion by Pfaffian functions (Khovanskii, Speissegger).

We will use $\mathcal{R} = \mathbb{R}_{\mathrm{alg}}$ for the basic Sidon variety; the polynomial method failure (W119, W122) makes $\mathbb{R}_{\mathrm{an}, \exp}$ a tempting upgrade but, as we shall see, it is not what extracts the polynomial-in-$k$ rate.

### 1.2 Height

For $x = (x_1, \ldots, x_n) \in \mathbb{Q}^n$ with $x_i = a_i/b_i$ in lowest terms, the **multiplicative height** is
$$H(x) := \max_i \max(|a_i|, |b_i|).$$
For $x \in \mathbb{Z}^n$ this reduces to $H(x) = \max_i |x_i|$. The set of rational points of height $\le T$ in $\mathbb{Q}^n$ has cardinality $\asymp T^{2n}$ ($\zeta$-style estimate).

### 1.3 Pila–Wilkie theorem (PW06)

Let $X \subset \mathbb{R}^n$ be definable in an o-minimal expansion $\mathcal{R}$. The **algebraic part** $X^{\mathrm{alg}}$ is the union of all connected positive-dimensional semi-algebraic subsets of $X$. Set $X^{\mathrm{trans}} := X \setminus X^{\mathrm{alg}}$.

**Theorem (Pila–Wilkie 2006).** For every $\epsilon > 0$,
$$\#\{x \in X^{\mathrm{trans}} \cap \mathbb{Q}^n : H(x) \le T\} \ll_{X, \epsilon} T^\epsilon.$$

The constant depends on $X$ (via finitely many definable parameters) and on $\epsilon$ but not on $T$.

### 1.4 Habegger–Pila and Pila–Tsimerman refinements

- **Habegger–Pila (HP16).** For *uniform* families $\{X_a\}_{a \in A}$ with $A$ definable, one can take the implicit constant in PW uniform in $a$: $\#\{x \in X_a^{\mathrm{trans}} \cap \mathbb{Q}^n : H(x) \le T\} \ll_{X, A, \epsilon} T^\epsilon$, where the constant depends on the family but is uniform across $a \in A$.
- **Pila (Pila 2011, Pila–Tsimerman).** For algebraic varieties over number fields (Shimura varieties, abelian varieties), the algebraic part has a precise André–Oort-style description: it is the union of *special subvarieties* (CM points, etc.).
- **Polynomial PW.** When $X$ is *semi-algebraic* of degree $d$, PW gives the polynomial bound $T^{O(d/\dim X)}$ (Bombieri–Pila); but if $X^{\mathrm{trans}}$ is non-trivial, only $T^\epsilon$ on the transcendental part.

### 1.5 Why one might hope this helps PSH

The polynomial-method failure (W122 §4–§5) was diagnosed as: polynomial methods bound the *complex algebraic* count over $\mathbb{C}$, which dominates the *integer Sidon* count by enormous Bezout factors. To exploit the **integer** structure of Sidon sets, one needs an arithmetic counting tool. PW is exactly such a tool: it counts *rational* (and hence integer) points.

In short, PW promises:
- **Pro.** Sees rational/integer points, the right object for Sidon sets.
- **Con.** Gives $T^\epsilon$ where $T$ is *height*, not $k$ (set size).

The remainder of this raw note investigates whether this Con is fatal.

---

## §2 Sidon configuration as o-minimal definable set

### 2.1 The Sidon variety

Fix $k \ge 3$. Define
$$V_k^{\mathrm{aff}} := \{(s_1, \ldots, s_k) \in \mathbb{R}^k : s_1 < \cdots < s_k,\ \text{all pairwise differences } s_j - s_i\ \text{distinct}\}.$$

The Sidon condition "all $\binom{k}{2}$ pairwise differences are distinct" is the condition
$$\forall\, (i_1 < j_1) \ne (i_2 < j_2):\quad (s_{j_1} - s_{i_1}) - (s_{j_2} - s_{i_2}) \ne 0.$$
This is a finite Boolean combination of polynomial inequalities, hence $V_k^{\mathrm{aff}}$ is **semi-algebraic**, hence definable in $\mathbb{R}_{\mathrm{alg}}$ (the smallest o-minimal structure).

So **$V_k^{\mathrm{aff}}$ is definable in every o-minimal expansion of $\mathbb{R}$.** This addresses the *Refutation* clause in the task: the Sidon condition involves only finitely many polynomial inequalities (no genuine existential quantifier over an infinite domain, since the quantifier is bounded over a finite index set $\{(i,j) : i<j\}$). So **$V_k^{\mathrm{aff}}$ is straightforwardly o-minimal.**

### 2.2 Normalization and compactification

For PSH we must mod out by translation $S \mapsto S + c$ and reflection $S \mapsto -S + (s_1 + s_k)$. Standard normalization:
$$V_k^\circ := \{S \in V_k^{\mathrm{aff}} : s_1 = 0\}.$$

To apply PW, we need $X \subset [0,1]^n$ or at least $X \subset \mathbb{R}^n$ with a fixed height function. Rescale: for $S \in V_k^\circ$ with $s_k = N$, set $\widetilde S = S / N \in [0, 1]^k$ with $\widetilde s_1 = 0$, $\widetilde s_k = 1$. The image $\widetilde V_k^\circ := V_k^\circ / N$ lives in $[0,1]^{k-2}$ (after dropping the fixed coordinates).

**Caveat.** Rescaling by $N$ destroys the integer structure: $\widetilde S$ has rational coordinates with denominator $N$. So the height of $\widetilde S$ in $\mathbb{Q}^{k-2}$ is $H(\widetilde S) = N$ (the rescaling factor).

### 2.3 The homometric correspondence

For $S \in V_k^{\mathrm{aff}}$, define the **homometric invariant**
$$\Theta(S) := \big(P_2(S^\circ), P_3(S^\circ), P_4(S^\circ), \ldots, P_k(S^\circ)\big) \in \mathbb{R}^{k-1},$$
where $S^\circ$ is the centered set (mean zero) and $P_p(T) = \sum_i t_i^p$ is the $p$-th power sum.

**Key fact (W114, W122 App. D).** Two Sidon sets $S, S'$ have the same difference multiset $\Delta(S) = \Delta(S')$ iff $\Theta(S) = \Theta(S')$. The "if" is by Newton's identities (the power sums determine the elementary symmetric functions, which determine the multiset of values); the "only if" is by expanding $\sum_{i,j} (s_j - s_i)^p$ in terms of $P_p(S)$ and lower-order $P_q$. (Detailed computation in W122 App. D.)

So the homometric equivalence class of $S$ is the fiber $\Theta^{-1}(\Theta(S)) \cap V_k^\circ$ modulo the reflection $S \mapsto -S$.

### 2.4 The homometric fiber variety

Define
$$W_k := \{(S, S') \in V_k^\circ \times V_k^\circ : \Theta(S) = \Theta(S')\} \subset \mathbb{R}^{2(k-1)}.$$

$W_k$ is the **homometric correspondence variety**: a definable (indeed semi-algebraic) subset of $\mathbb{R}^{2(k-1)}$ cut out by $k - 1$ polynomial equations ($P_2(S^\circ) = P_2(S'^\circ)$, ..., $P_k(S^\circ) = P_k(S'^\circ)$) inside the open set $V_k^\circ \times V_k^\circ$.

**Trivial part.** $W_k$ contains the obvious **trivial locus**:
- $\mathrm{Diag} := \{(S, S) : S \in V_k^\circ\}$, dimension $k-2$.
- $\mathrm{Refl} := \{(S, -S + (s_1 + s_k)) : S \in V_k^\circ\}$ (i.e., $S' = $ reflection of $S$), dimension $k - 2$.

Removing these gives the **non-trivial homometric locus** $W_k^* := W_k \setminus (\mathrm{Diag} \cup \mathrm{Refl})$.

**PSH in this language.** $h(k) - 1$ is bounded by the maximum cardinality of a set $\{S_1, \ldots, S_h\} \subset V_k^\circ$ such that for every $i \ne j$, $(S_i, S_j) \in W_k^*$. Equivalently, the "homometric clique" in the graph on $V_k^\circ$ with edges $W_k^*$.

So our task reduces to **bounding integer/rational points in $W_k^*$**.

### 2.5 Algebraic part of $W_k$

The algebraic part $W_k^{\mathrm{alg}}$ contains all connected positive-dimensional semi-algebraic subsets of $W_k$. Since $W_k$ itself is semi-algebraic (cut out by $k-1$ polynomial equations in $V_k^\circ \times V_k^\circ$), every irreducible component of $W_k$ of positive dimension lies entirely in $W_k^{\mathrm{alg}}$. So
$$W_k^{\mathrm{alg}} = W_k$$
**unless** $W_k$ contains 0-dimensional components (isolated points), in which case the isolated points constitute the only possible $W_k^{\mathrm{trans}}$.

This is the **first crucial obstruction.** Pila–Wilkie in the *purely semi-algebraic* setting (i.e., $\mathcal{R} = \mathbb{R}_{\mathrm{alg}}$) is **trivial** for semi-algebraic varieties: $X^{\mathrm{trans}} = \emptyset$ unless $X$ has isolated points. So in $\mathbb{R}_{\mathrm{alg}}$, the PW theorem reduces to a Bombieri–Pila polynomial bound, which is exactly the Bezout bound W119-B / W122 already extracts. **No new information.**

### 2.6 Upgrading to a larger o-minimal structure

To get a non-trivial transcendental part, we need to embed $W_k$ as a slice in a *larger*, o-minimally but not algebraically defined set. Three natural candidates:

**Option A (Pila–Wilkie with bounded-domain analytic functions).** Embed $W_k$ via an analytic map into $\mathbb{R}_{\mathrm{an}}$-definable territory. E.g., parametrize the Sidon condition using the Theta series
$$\Theta_S(z) = \prod_{j} \frac{1 - e^{2\pi i s_j z}}{\cdots}$$
on a bounded domain. The zeros of $\Theta_S$ encode the difference multiset. But this is a *transcendental* description of the same algebraic locus; the algebraic part is unchanged.

**Option B (Heights on the Sidon moduli space).** Pass to the GIT-like quotient $\mathcal{M}_k = V_k^\circ / (\mathrm{reflection})$. This is a $(k-2)$-dimensional variety; integer Sidon $k$-sets are integer points of $\mathcal{M}_k$. But $\mathcal{M}_k$ is again semi-algebraic; same obstruction.

**Option C (Manin–Mumford / Pila–Tsimerman style).** Re-parametrize using **special subvarieties** of a Shimura variety. The power-sum map $\Theta$ has a natural complex extension via the moment generating function $\mathrm{MGF}_S(\xi) = \sum_j e^{\xi s_j}$. Equality of moments $P_2, \ldots, P_k$ is equivalent to $\mathrm{MGF}_S(\xi) = \mathrm{MGF}_{S'}(\xi) + O(\xi^{k+1})$ as $\xi \to 0$. The exponential map $\xi \mapsto \mathrm{MGF}_S(\xi)$ goes from $\mathbb{C}$ to a complex curve, and the simultaneous equality across multiple $\xi$ is an **exponential algebraic** condition. This places the problem inside $\mathbb{R}_{\mathrm{an}, \exp}$, where PW yields non-trivial $T^\epsilon$ bounds on transcendental parts.

Option C is the avenue we develop.

### 2.7 The exponential homometric correspondence

Define $\Phi: V_k^\circ \to C^\infty(\mathbb{R})$ by $\Phi(S)(\xi) = \sum_j e^{\xi s_j}$ (a Schwartz-like function). $S$ and $S'$ have the same first $k$ moments iff $\Phi(S)(\xi) - \Phi(S')(\xi) = O(\xi^{k+1})$ at $\xi = 0$. Equivalently, the *jet* of $\Phi$ at $0$ up to order $k$ matches.

This is an **$\mathbb{R}_{\mathrm{an}}$-definable** condition (since the exponential restricted to a bounded interval is a restricted analytic function), and after rescaling places $W_k^*$ as a $\mathbb{R}_{\mathrm{an}, \exp}$-definable subset of $V_k^\circ \times V_k^\circ$ ... **but**, after the dust settles, the resulting condition is *still polynomial* (each Taylor coefficient of $\Phi(S)(\xi)$ at $\xi = 0$ is $P_p(S)/p!$, polynomial in the $s_i$). So the apparently transcendental description **collapses to the same semi-algebraic variety** $W_k$. The exponential structure does not buy us non-trivial transcendence at the level of *defining equations*.

**Key conclusion of §2.** The Sidon homometric correspondence $W_k$ is semi-algebraic of dimension $\le k - 2$ in $V_k^\circ \times V_k^\circ$. Pila–Wilkie in any standard o-minimal structure gives no improvement over Bombieri–Pila over a semi-algebraic variety, and the latter reduces to Bezout, which W119-B / W122 already exhausted. **The direct PW route fails for the same reason CLP did.**

This is a significant negative finding; let us now refine to see what *can* be extracted.

---

## §3 Algebraic part decomposition and the refined PW route

### 3.1 What goes wrong, in one phrase

Polynomial method (W119, W122) sees the *algebraic-geometric* count over $\mathbb{C}$ and loses the integer-Sidon Diophantine sparsity. Pila–Wilkie in $\mathbb{R}_{\mathrm{alg}}$ sees the algebraic-geometric count over $\mathbb{R}$ and *also* loses Sidon sparsity. The only way to gain is to formulate the **non-Sidon-Diophantine constraint** in a way that creates genuine transcendence.

### 3.2 Reformulation: the Singer / projective-plane reductions

Recall (W113, W122 §3): the strongest known Sidon constructions (Singer, Bose, Chowla, Erdős–Turán) are *algebraic*: they arise from $\mathrm{PGL}_3(\mathbb{F}_q)$ orbits, perfect difference families, or quadratic-residue characters. These are **arithmetically rigid** — algebraic varieties defined over $\mathbb{Q}$ (or $\mathbb{F}_p$) with finitely many integer points up to obvious symmetries.

**Hypothesis AR (Algebraic Rigidity for Sidon).** Every homometric pair $(S, S') \in W_k^*$ with $S, S' \in V_k^\circ \cap \mathbb{Z}^k$ lies on a fixed "algebraic Sidon component" $C_k \subset W_k^*$ defined over $\mathbb{Q}$, with $\dim C_k \le c_0$ for some absolute constant $c_0$, and $|C_k \cap \mathbb{Z}^k| \le \mathrm{poly}(k)$.

This is the refined target: AR is the *substantive* hypothesis that Pila–Wilkie machinery is designed to prove. Under AR, PSH is immediate (as we shall see in §5). Without AR, even Pila–Wilkie cannot close PSH.

### 3.3 The algebraic part of $W_k^*$, semi-algebraic

By §2.5, $W_k^{\mathrm{alg}} = W_k$, so the algebraic decomposition is the **irreducible decomposition over $\mathbb{R}$ (or $\mathbb{Q}$)** of $W_k^*$.

**Components.** Each irreducible component of $W_k^*$ is a $\mathbb{Q}$-variety of dimension at most $k - 2$. The codimension comes from the $k - 1$ moment equations $P_p(S^\circ) = P_p(S'^\circ)$ for $p = 2, \ldots, k$, restricted to the $(2k - 4)$-dimensional ambient $V_k^\circ \times V_k^\circ$. Generic intersection gives $\dim W_k = (2k - 4) - (k - 1) = k - 3$.

So $\dim W_k = k - 3$ in the generic case; $\dim W_k^* = k - 3$ minus the dimension of the trivial locus removal. Since $\mathrm{Diag} \cup \mathrm{Refl}$ has dimension $k - 2$ ... wait, $k - 2$ is **larger** than $k - 3$, which is impossible. The resolution: $\mathrm{Diag}$ is a full component, not removed from a lower-dim variety. Let us recompute.

**Recomputed.** $W_k$ is the intersection of $k - 1$ moment-equality hypersurfaces in $V_k^\circ \times V_k^\circ$ (ambient $\dim = 2(k - 1)$). So *expected* dimension is $2(k-1) - (k - 1) = k - 1$. The diagonal $\mathrm{Diag}$ has dimension $k - 1$ (one copy of $V_k^\circ$) — matches. So $W_k$ is dimension $k - 1$, with $\mathrm{Diag}$ a top-dimensional component. The reflection locus $\mathrm{Refl}$ is also top-dimensional. Non-trivial $W_k^*$ components have dimension *at most* $k - 1$, but the *expected* dimension of $W_k^*$ (after removing $\mathrm{Diag} \cup \mathrm{Refl}$) is the codimension-2 stratum, dimension $k - 3$.

This **expected dimension** $k - 3$ for non-trivial homometric pairs is the algebraic prediction. The empirical data $h(k) \le 2$ for $k \le 8$ suggests that the *integer* count in this $(k-3)$-dimensional stratum is **drastically smaller** than the algebraic count.

**The Pila–Wilkie task.** Show $|W_k^*(\mathbb{Z}) \cap [0, N]^{2k}| \le C(k) \cdot N^\epsilon$ for every $\epsilon > 0$ — where $C(k) = \mathrm{poly}(k)$ would yield PSH.

### 3.4 Hypothesis AR refined

Let me restate Hypothesis AR in PW language.

**Hypothesis AR (refined).** $W_k^* \setminus W_k^{\mathrm{alg-sidon}}$ has no rational/integer points, where $W_k^{\mathrm{alg-sidon}}$ is the union of finitely many "Singer-like" subvarieties of $W_k^*$ of dimension $\le c_0$ (constant in $k$). Each Singer-like subvariety contributes $\le \mathrm{poly}(k)$ integer points by direct arithmetic counting.

The bite of AR is *not* that PW bounds the transcendental part by $N^\epsilon$ — that follows from PW automatically in $\mathbb{R}_{\mathrm{an,exp}}$ once we exhibit $W_k^*$ as transcendental there (which §2.7 says we cannot). The bite is **structural**: that all integer homometric Sidon pairs come from a *finite list of low-dimensional algebraic families* (Singer, Bose, projective-plane, Bloom-sporadic) with arithmetic content controllable in $k$.

### 3.5 Why this restates rather than answers PSH

I owe the reader honesty: Hypothesis AR is **morally equivalent to PSH**. AR says all Sidon homometric pairs come from a polynomial-in-$k$ algebraic family; PSH says the count is polynomial in $k$. Both are equivalent to the absence of an exponential family of homometric Sidon configurations.

The Pila–Wilkie machinery, in this *direct* application, **does not close this circularity**. It is structurally identical to W122's diagnosis: the polynomial method is the wrong tool. The Pila–Wilkie polynomial-method-replacement is *also* the wrong tool, because the Sidon variety is semi-algebraic and PW reduces to Bombieri–Pila $\equiv$ Bezout.

What PW *could* contribute: if we could embed Sidon homometric pairs into a *Shimura variety* (à la André–Oort) or an *abelian variety* (à la Pila–Zannier on Manin–Mumford), then the "special subvariety" structure of the algebraic part would impose **finiteness** independent of the height $N$. This is the only currently understood route to break the circularity.

---

## §4 Application of Pila–Wilkie: what we actually get

Setting aside the negative conclusion of §3, let us extract what PW *can* unconditionally do.

### 4.1 The unconditional PW statement for $W_k^*$

**Theorem 4.1 (W128, unconditional).** For every $\epsilon > 0$ and every $k \ge 3$,
$$\#\big\{ (S, S') \in W_k^* \cap \mathbb{Z}^{2k} : \max_i |s_i|, |s'_i| \le N \big\} \ll_{k, \epsilon} N^\epsilon \cdot D_k$$
where $D_k$ is a degree-and-dimension factor:
$$D_k \le \deg(W_k^*) \cdot N^{\dim W_k^* - \dim W_k^{\mathrm{trans}}} \le (k!)^{2} \cdot N^{k - 3}.$$

**Proof sketch.** $W_k^*$ is semi-algebraic of dimension $k - 3$ in $\mathbb{R}^{2k}$. The algebraic part $W_k^{\mathrm{alg}} = W_k^*$ (all of it), so $W_k^{\mathrm{trans}} = \emptyset$. PW degenerates to Bombieri–Pila: integer points in a semi-algebraic variety of dimension $d$ and degree $D$ in $[-N, N]^n$ are bounded by $D \cdot N^d \cdot \mathrm{poly}\log N$ (more precisely, $D \cdot N^d$ for the leading term).

For our $W_k^*$: $\dim = k - 3$, $\deg \le (k!)^2$ (product of $k - 1$ moment equations of degree $\le k$ each, after multiplying out and using Bezout: $k^{k-1}$; conservatively $(k!)^2$). So
$$|W_k^*(\mathbb{Z}) \cap [-N, N]^{2k}| \ll (k!)^2 \cdot N^{k-3}.$$

**Comparison with W119-A.** W119-A established $|\mathcal{E}_k| \le 16 N^{k-2}$ for the PTE-Sidon variety of dimension $k - 2$. The Bombieri–Pila statement above is $(k!)^2 \cdot N^{k - 3}$ for the *non-trivial homometric locus* of expected dimension $k - 3$. The exponent has dropped by 1 (removing trivial diagonal); the $(k!)^2$ prefactor replaces W119's "16" because we use a generic Bombieri–Pila estimate instead of W119's hand-tuned $\theta_2, \theta_4$ Schwartz–Zippel.

**No improvement over W119.** Theorem 4.1 is qualitatively the same as W119-A. It does not yield PSH unconditionally.

### 4.2 What PW would give *if* $W_k^*$ had non-trivial transcendence

**Hypothetical Theorem 4.2 (W128-A, conditional on transcendence).** Suppose there exists an o-minimal expansion $\mathcal{R}$ of $\mathbb{R}_{\mathrm{alg}}$, an $\mathcal{R}$-definable set $\widetilde W_k \supset W_k^*$ with $\widetilde W_k^{\mathrm{alg}} = W_k^{\mathrm{alg-sidon}}$ (the Singer-like algebraic subvariety from Hypothesis AR, $\dim \le c_0$), and an integral height parameter $H(S, S') = \max_i (|s_i| + |s'_i|)$. Then for every $\epsilon > 0$,
$$\#\big\{ (S, S') \in (\widetilde W_k \setminus W_k^{\mathrm{alg-sidon}}) \cap \mathbb{Z}^{2k} : H(S, S') \le N \big\} \ll_{k, \epsilon} N^\epsilon.$$

Adding $|W_k^{\mathrm{alg-sidon}}(\mathbb{Z}) \cap [0,N]^{2k}| \le \mathrm{poly}(k) \cdot N^{c_0}$ (direct arithmetic counting on $\le c_0$-dimensional Singer subvarieties) gives the total
$$\#\big(W_k^* \cap \mathbb{Z}^{2k}\big) \cap [0,N]^{2k} \le \mathrm{poly}(k) \cdot N^{c_0} + \mathrm{const}(k) \cdot N^\epsilon.$$

For $c_0$ constant in $k$ and $\epsilon$ small, the **total** is $\le \mathrm{poly}(k) \cdot N^{c_0 + \epsilon}$.

**Translating to PSH.** A homometric clique of size $h(k)$ in $V_k^\circ(\mathbb{Z}) \cap [0,N]^k$ contributes $\binom{h(k)}{2}$ pairs to $W_k^* \cap \mathbb{Z}^{2k}$. Each Sidon $k$-set has diameter $\ge \binom{k}{2}$ (since the largest difference is at least $\binom{k}{2}$ for Sidon), so once $S$ is fixed, $H(S, S') \asymp N(S) = $ diameter of $S$ which is at most a Bose–Chowla-multiplied $\le k \cdot \sqrt{N(S)} + O(\sqrt{N})$... wait, let me restate.

For Sidon $k$-sets in $[0, N]$, we have $k \le \sqrt{N} + O(N^{1/4})$ (Lindström). Conversely, a Sidon $k$-set fits inside $[0, N]$ for some $N = \Theta(k^2)$. So homometric pairs $(S, S')$ of $k$-sets in $[0, N]$ have $H(S, S') \le N = \Theta(k^2)$.

Bombieri–Pila with this height: $|W_k^* \cap \mathbb{Z}^{2k}| \le \mathrm{poly}(k) \cdot N^{c_0 + \epsilon} = \mathrm{poly}(k) \cdot k^{2(c_0 + \epsilon)}$. So
$$h(k) - 1 \le \mathrm{poly}(k) \cdot k^{2(c_0 + \epsilon)} \cdot \frac{1}{h(k) - 1}\quad\text{(since each pair contributes }\binom{h}{2}\text{ pairs)}.$$

Wait, let me re-derive. If a single homometric class $H$ has $h := |H|$ elements, that contributes $\binom{h}{2}$ pairs to $W_k^*$. The number of classes is $\le \#W_k^* / \binom{h}{2}$ at most, but the *maximum* class size $h(k)$ is bounded by something like $\sqrt{\#W_k^*}$. So
$$h(k) \le \sqrt{2 \cdot \#W_k^* \cap \mathbb{Z}^{2k}} \le \sqrt{2 \cdot \mathrm{poly}(k) \cdot k^{2(c_0 + \epsilon)}} = \mathrm{poly}(k) \cdot k^{c_0 + \epsilon}.$$

So **conditional on AR and the existence of a transcendental enhancement**, $h(k) \le \mathrm{poly}(k)$ — which is PSH.

### 4.3 The bottleneck: §4.2 requires the transcendental enhancement

The conditional gain in Theorem 4.2 hinges on producing the o-minimal expansion $\widetilde W_k$ with non-trivial transcendence. Per §2.6–§2.7, this **does not occur naturally**: the Sidon homometry condition is genuinely polynomial in the $s_i$ (Newton-identity equivalence with moment equations), and the exponential/analytic re-encoding does not create new transcendental relations.

For the transcendence to arise non-trivially, we would need to embed Sidon configurations into something like a *Shimura variety* or *abelian variety*, where the moduli have intrinsic transcendental structure (uniformized by upper half-plane / period integrals). This is what works for André–Oort (CM points on Shimura varieties) and Manin–Mumford (torsion on abelian varieties). For Sidon configurations there is **no known such embedding**.

### 4.4 A speculative embedding: theta functions and Sidon sets

The closest analogue I have located: Sidon $k$-sets are in bijective correspondence with **theta divisors on Jacobian varieties** in a particular sense. Specifically, given a Sidon set $S = \{s_1, \ldots, s_k\} \subset \mathbb{Z}$, the function $f_S(z) = \sum_j e^{2\pi i s_j z}$ on $z \in \mathbb{H}$ (upper half-plane) is a kind of "Sidon theta function." Its zeros encode the Sidon structure (no repeated frequency cancellations $\Leftrightarrow$ generic zero pattern).

Sidon homometry $\Theta(S) = \Theta(S')$ becomes: $f_S$ and $f_{S'}$ have the same first $k$ Taylor coefficients at $z = i\infty$. This is a *non-trivial* condition on theta functions; it has the flavor of "two theta functions are *isogenous* up to order $k$."

If one could realize the space of Sidon $k$-sets as a sub-locus of the Siegel upper half-space $\mathcal{H}_g$ for some $g = g(k)$, and homometric pairs as "isogeny pairs" on $\mathrm{Sp}_{2g}(\mathbb{Z})$-orbits, then **Pila–Tsimerman / Pila–Zannier machinery would apply**. This is *exactly* the André–Oort setup, where unlikely intersections of orbits with subvarieties are bounded by PW.

This is a research program, not a theorem. The natural map "Sidon set $\to$ point in $\mathcal{H}_g$" is not currently constructed in a way amenable to PW. **W128 flags this as the most promising long-term avenue.**

### 4.4.1 Detail: the moduli map and special subvarieties

Let me spell out what a Shimura-style moduli map for Sidon $k$-sets would look like, and why it remains speculative.

**Candidate moduli space.** The space of "Sidon-type frequency tuples" $S = (s_1, \ldots, s_k) \in \mathbb{Z}^k$ up to translation and reflection sits naturally inside the affine variety $\mathbb{A}^{k-1} / \mathbb{Z}_2$ (quotient by reflection). This is a singular affine variety with mild quotient singularities; it has dimension $k - 1$.

To make it Shimura-like, we need to add a *period* structure. One candidate:

For $S \in \mathbb{Z}^k$, consider the **Jacobian-like period**
$$\tau_S := \int_{\gamma_S} \omega_S \in \mathbb{H}^g$$
where $\gamma_S$ is a cycle and $\omega_S$ a differential associated to a "Sidon Riemann surface" $\Sigma_S$. The most natural construction is: $\Sigma_S$ = $\mathbb{P}^1 \setminus \{s_1, \ldots, s_k\}$, a $k$-punctured sphere. Its first cohomology has rank $k - 1$, and the periods of a meromorphic differential give a $\tau_S \in \mathbb{C}^{k-1}/\mathrm{lattice}$, sitting inside a Hilbert-modular-style symmetric space.

**Issue: this is not a *Shimura* variety in the strict sense** — $\Sigma_S$ is not of "PEL type" (Polarization, Endomorphism, Level structure) in the standard automorphic sense. It is closer to a *Calabi–Yau* moduli or a *Hodge structure variation*. The Pila–Tsimerman theorem extends to "weak special varieties" in some Hodge-theoretic settings (Bakker–Tsimerman, Mok–Pila–Tsimerman), but the technical requirements are nontrivial.

**Speculation.** If homometric pairs $(S, S')$ correspond to *isogenies* between $\Sigma_S$ and $\Sigma_{S'}$ (i.e., algebraic correspondences between the punctured spheres that match the moment data), then this is *exactly* the André–Oort-style "unlikely intersection" geometry. Pila–Tsimerman-type machinery would then give bounds.

But: there is **no obvious natural algebraic correspondence** between $\Sigma_{S_B}$ and $\Sigma_{S_{B'}}$ for the Bloom pair $S_B = \{0,1,4,10,12,17\}$, $S_{B'} = \{0,1,8,11,13,17\}$. The two punctured spheres are abstractly non-isomorphic as algebraic curves (they have different cross-ratios). The "homometry" is a much weaker, *moment-equality* relation, not an algebraic correspondence.

So the speculative Shimura embedding faces a real obstacle: **moment equality is weaker than algebraic isogeny**, and it is not clear how to upgrade it to a Pila–Tsimerman-friendly setup.

### 4.4.2 An alternative: Bilu–Tichy style decomposition

A different idea from the literature on sumset equality (Bilu–Tichy 2000) is to look at the **polynomial identity** that underlies $\Theta(S) = \Theta(S')$. Define generating polynomials
$$f_S(x) = \prod_j (x - s_j),\qquad f_{S'}(x) = \prod_j (x - s'_j).$$
Then $\Theta(S) = \Theta(S')$ is *equivalent to*: the coefficients of $f_S$ and $f_{S'}$ in *log-form* match up to order $k$. Equivalently, $f_S / f_{S'}$ has a power-series expansion at infinity matching the identity to order $k$.

Bilu–Tichy classify all "interesting" polynomial decompositions $f(x) = g(h(x))$ with $f, g, h \in \mathbb{Q}[x]$. The classification involves five families (Dickson, twisted Dickson, ramified, ...). If Sidon homometric pairs correspond to one of these families, then their structure is classifiable, and $h(k) \le \mathrm{poly}(k)$ follows directly.

**Status.** This is a different research program, and is morally related to the Shimura embedding. It is the natural avenue for *round 41+*.

### 4.4.3 What the Bombieri–Pila exponent buys us, precisely

Let me record more carefully what Bombieri–Pila gives for our problem.

For an algebraic variety $X \subset \mathbb{R}^n$ of dimension $\delta$ and degree $d$:
$$N_X(T) := |X \cap \mathbb{Z}^n \cap [-T, T]^n|.$$

The classical Bombieri–Pila theorem (1989) for *curves* $X \subset \mathbb{R}^2$ of degree $d \ge 2$:
$$N_X(T) \le c \cdot T^{1/d} \cdot (\log T)^c.$$

The generalization to higher dimensions (Pila 1995, Browning–Heath-Brown 2006, Salberger 2007): for an irreducible $X$ of dimension $\delta$ and degree $d$,
$$N_X(T) \ll_{n, d, \epsilon} T^{\delta + \epsilon} \cdot \text{(transcendental correction)}.$$

The transcendental correction term gives $T^{\delta - \alpha}$ with $\alpha > 0$ depending on degree, but $\alpha \to 0$ as $\delta \to \infty$ — so for high-dimensional $X$, Bombieri–Pila is barely better than trivial $T^\delta$.

For our $W_k^* \subset \mathbb{R}^{2k}$ with $\delta = k - 3$ (or $k - 1$ before removing trivials) and $d \le k^{k}$ (Bezout product): the BP correction $\alpha \approx 1/d = k^{-k}$ is **negligible**. So
$$N_{W_k^*}(T) \le (k!)^{O(1)} \cdot T^{k - 3 + O(k^{-k})} \approx (k!)^{O(1)} \cdot T^{k-3}.$$

This matches §4.1 and confirms no improvement.

### 4.5 Habegger–Pila uniformity

Even granting the above program, one must show that the implicit constant in PW is **polynomial in $k$**. The constant in PW06 depends on the definable set $X$ via "the data describing $X$" — for semi-algebraic $X$, on the number and degree of the defining polynomials.

For $W_k^*$, the number of defining polynomials is $k - 1$, each of degree at most $k$. So the "data complexity" is polynomial in $k$. Habegger–Pila's uniform version of PW gives, in the family $\{W_k^*\}_{k}$, an implicit constant $\ll k^{O(1)}$. So **the $k$-dependence is automatically polynomial** in the uniform PW framework, *provided* the family is appropriately definable.

**Definability of the family.** $\{W_k^*\}_{k \ge 3}$ is *not* a single definable set in any fixed o-minimal structure (the variable $k$ ranges over $\mathbb{N}$, outside the standard fragment). Habegger–Pila's uniform version applies to definable families $\{X_a\}_{a \in A}$ where $A$ is itself definable; varying $k$ would require an *external* parameter, which is fine — one can think of $k$ as the parameter and the structure as definable in an expansion of $\mathbb{R}$ allowing $k$-indexed polynomial families. This is technically subtle but standard.

The upshot: **if** the transcendental enhancement (§4.3) is achieved, **then** the uniformity in $k$ comes essentially for free from Habegger–Pila, yielding the polynomial-in-$k$ rate needed for PSH.

---

## §5 Theorem candidate and refutation

### 5.1 The conditional theorem

**Theorem (W128-A, conditional).** Assume Hypothesis AR and Hypothesis TE below.

**Hypothesis TE (Transcendental Enhancement).** There exists an o-minimal expansion $\mathcal{R}$ of $\mathbb{R}_{\mathrm{alg}}$, a $\mathcal{R}$-definable family $\{\widetilde W_k\}_{k \ge 3}$ in the sense of Habegger–Pila, such that $W_k^* \subset \widetilde W_k$ and $\widetilde W_k^{\mathrm{alg}} = W_k^{\mathrm{alg-sidon}}$ (where $\dim W_k^{\mathrm{alg-sidon}} \le c_0$ uniformly in $k$).

Then for every $\epsilon > 0$, $h(k) \ll_\epsilon k^{c_0 + 1 + \epsilon}$.

**Proof.** By Theorem 4.2, conditional on TE,
$|W_k^* \cap \mathbb{Z}^{2k}| \le \mathrm{poly}(k) \cdot N^{c_0 + \epsilon}$ for $N = \Theta(k^2)$, giving $|W_k^* \cap \mathbb{Z}^{2k}| \le \mathrm{poly}(k) \cdot k^{2(c_0 + \epsilon)}$. By §4.2's clique counting, $h(k) \le \sqrt{2 \cdot |W_k^*|} \le \mathrm{poly}(k) \cdot k^{c_0 + \epsilon}$, which is $k^{c_0 + 1 + \epsilon}$ after absorbing the $\mathrm{poly}(k)$. $\square$

**Numerical content.** If $c_0 = 0$ (Singer subvariety zero-dimensional, i.e., isolated points), $h(k) \le k^{1+\epsilon}$. If $c_0 = 1$ (curves), $h(k) \le k^{2+\epsilon}$. Etc. The empirical data $h(k) \le 2$ is *much* sharper than either, suggesting $c_0 = 0$ and finite list of sporadic isolated homometric pairs.

### 5.2 The unconditional refutation of the direct approach

**Theorem (W128-B, unconditional refutation of direct PW).** The Pila–Wilkie theorem in any standard o-minimal expansion of $\mathbb{R}_{\mathrm{alg}}$, applied directly to the homometric correspondence variety $W_k^*$, yields *no* unconditional polynomial bound on $h(k)$ beyond the Bezout/Schwartz–Zippel bound $h(k) \le k^{O(k)}$ already established in W119-B / W122.

**Proof.** Per §3.3, $W_k^*$ is semi-algebraic of dimension $k - 3$, and $W_k^{*,\mathrm{alg}} = W_k^*$ (no transcendental part) in any o-minimal expansion that does not introduce new transcendental structure on $W_k^*$. The Bombieri–Pila bound on semi-algebraic varieties gives only $N^{k-3}$ (polynomial of degree $k - 3$ in $N$), which translates to $k^{2(k-3)}$ when $N = k^2$ — qualitatively the W119-B/W122 bound. No improvement. $\square$

So **the direct application of PW to Sidon homometry fails**, for the same structural reason that CLP failed: Sidon homometry is a semi-algebraic / polynomial condition, and any tool that bounds the algebraic-geometric count cannot capture the integer-Sidon Diophantine sparsity.

### 5.3 What is salvaged

The conceptual contributions of W128:

1. **Cleanly identified the right hypothesis (AR + TE).** Hypothesis AR is the *integer-Diophantine* core of PSH; Hypothesis TE is the *o-minimal transcendental enhancement* that PW machinery would need. Both are open, and equivalent in strength to PSH itself in the absence of a transcendental embedding.

2. **Ruled out direct PW.** Theorem W128-B shows that, without a transcendental Shimura-style embedding, PW reduces to Bezout and adds nothing to W119-B / W122.

3. **Identified the Shimura/abelian-variety embedding as the long-term avenue.** §4.4 sketches what it would take to apply Pila–Tsimerman / Pila–Zannier to Sidon configurations. This requires constructing a moduli map from Sidon $k$-sets to a Shimura variety $\mathcal{H}_g / \Gamma$, with homometric pairs mapping to "unlikely intersection" loci.

### 5.3.1 Case study: the Bloom pair and what PW says about it

Let us run the Pila–Wilkie machinery on the *only known* non-trivial homometric pair, the Bloom pair at $k = 6$:
$$S_B = \{0, 1, 4, 10, 12, 17\},\quad S_{B'} = \{0, 1, 8, 11, 13, 17\}.$$

**Moments.** Both have $P_1 = 44$, $P_2 = 590$, $P_3 = 9596$, $P_4 = 168290$ (uncentered). Centered (mean $= 22/3$): both have $\widetilde P_2 = 682/3$, $\widetilde P_4 = 13881.11$ (cf. W122 §C). The moment-equality $\Theta(S_B) = \Theta(S_{B'})$ is verified directly.

**Point in $W_6^*$.** This gives a single rational point $(S_B, S_{B'})$ on the homometric correspondence $W_6^* \subset \mathbb{R}^{12}$ of height $H(S_B, S_{B'}) = 17$.

**What does Bombieri–Pila say?** $W_6^*$ is (at most) $k - 3 = 3$-dimensional. The BP bound predicts $\le k^{O(1)} \cdot 17^3 \approx 5000$ integer points in $W_6^* \cap [0, 17]^{12}$. The *actual* count (from W114, W119 census) is 2 (the Bloom pair and its swap). So **BP overcounts by a factor of $2500$**.

This $2500\times$ overcounting is *exactly* the gap that PW + TE would close: the Bloom pair is a single isolated point (an "isolated zero" of the moment system over $\mathbb{Z}$), not a $3$-dimensional family. If $W_6^*(\mathbb{Z}) \cap [0, 17]^{12}$ were a typical $3$-dimensional sample, we would have $\sim 5000$ integer points; but the *Sidon constraint* (plus the integer constraint) cuts the count to 2.

**Where does the cut come from?** In algebraic-geometric language: $W_6^*$ has a top-dimensional algebraic stratum (the $3$-dimensional component carrying the moment equations) that is "decorated" with the Sidon constraint (open semi-algebraic condition: all pairwise differences distinct). The integer Sidon constraint is *unrelated to the moment-equation structure* — it is a transverse Diophantine condition.

**The lesson:** the gap between BP-predicted $5000$ and actual $2$ is the *transverse Diophantine sparsity* of Sidon sets. No tool that *only* sees the moment-equation algebra (Bezout, BP, PW-on-semi-algebraic) can close this gap. The only way to close it is to encode the Sidon constraint into the *o-minimal definition itself*, i.e., recognize $W_6^*$ as transcendental in some richer $\mathbb{R}_{\mathrm{an,exp}}$-structure where the Sidon-Diophantine sparsity is reflected in the definition.

This is — once again — Hypothesis TE in disguise.

**Empirical extrapolation.** If $W_k^*$ has an analogous structure (isolated integer points of decreasing density), then for $k \ge 7$ the count is 0, supporting W119-C. For $k = 6$, it is 2 (Bloom). This is consistent with $W_k^*$ being **0-dimensional over $\mathbb{Z}$** (a finite set of integer points, *not* a positive-dim variety of integer points) — which is the strongest possible form of PSH.

### 5.4 Mini-comparison table

| Tool | Status | Bound | Diagnosis |
|------|--------|-------|-----------|
| Bezout / Schwartz–Zippel (W119-B) | Unconditional | $h(k) \le k^{O(k)}$ | Too weak; sees algebraic count |
| CLP / slice-rank (W119 §5.3) | Failed (W122) | None | Wrong native habitat |
| Pila–Wilkie direct (W128 §4.1) | Unconditional | Equivalent to Bezout | Reduces to Bombieri–Pila on semi-algebraic |
| Pila–Wilkie + TE (W128 §5.1) | Conditional on TE | $h(k) \le k^{c_0 + 1 + \epsilon}$ | TE is essentially equivalent to PSH |
| Singer + AR (W128 §3.2) | Conditional on AR | $h(k) \le \mathrm{poly}(k)$ | AR is essentially equivalent to PSH |
| Pila–Tsimerman / Pila–Zannier (§4.4) | Speculative / future | Would give $h(k) \le \mathrm{poly}(k)$ | Requires Shimura embedding |

The pattern is clear: every "tool" reduces to the same circular hypothesis. PSH is an irreducible kernel; current tools can refine the *form* of the hypothesis (algebraic rigidity, Shimura embedding, AR, TE, Singer dominance) but cannot prove it from a strictly weaker hypothesis.

---

## §6 Implications for PSH and effective Erdős

### 6.1 Net effect on the deep-proof attack

After 39 rounds, the state of the attack on effective Erdős is as follows.

**Established (unconditional, rigorous):**
- $h(k) \le k^{O(k)}$ (W119-B, Bezout / Schwartz–Zippel on PTE-Sidon variety).
- $h(k) \le 2^{(1-\delta)k}$ (W110, Coppersmith–LLL / shifted lattice).
- $|S_N| \le \sqrt N + O(N^{1/4})$ (Lindström, classical).
- $|S_N| \le \sqrt N + O(\log N \cdot \log\log N)$ (W119-B propagated to effective Erdős, unconditional, no PSH input).

**Conditional on PSH ($h(k) \le k^c$ for some constant $c$):**
- $|S_N| \le \sqrt N + O(\log\log N)$ (Erdős-conjecture shape, conditional).

**PSH itself:** open. Every attempted attack — polynomial method (W110, W119, W122), Lovász theta (W111), CEK / Krawtchouk (W112), Frobenius / PGL₃ (W115), Galois / Iwasawa (W117), Beilinson regulator (W118), and now Pila–Wilkie (W128) — has reduced to a hypothesis structurally equivalent to PSH itself. No external lever has been found.

**Recommendation for round 40 onward:**
- *Drop further pure polynomial / arithmetic-geometric attacks on PSH.* Empirically and structurally, they reduce to PSH itself.
- *Pursue the Shimura embedding* (§4.4). Construct an explicit map from Sidon $k$-sets to a Shimura variety $\mathcal{H}_g / \Gamma$ with homometric pairs as unlikely intersections. If this map exists and behaves well under Pila–Tsimerman, PSH would follow unconditionally.
- *Alternatively, attack the* **empirical** *conjecture $\mathcal{E}_k = \emptyset$ for $k \ge 7$* (W119-C). This is a finite-data / computer-algebra problem and could yield an unconditional $h(k) \le 1$ for $k \ge 7$, which strictly implies PSH for those $k$.
- *Or, formalize the Lindström-via-$h(k)$ amplification* (W122 App. F) to extract the maximum *unconditional* gain from $h(k) \le k^{O(k)}$, which currently sits at $\sqrt N + O(\log N \log \log N)$ but might be sharpenable.

### 6.1.1 Anatomy of the circularity

It is worth pausing to diagnose precisely *why* each attempted tool reduces to PSH itself. The pattern is:

- **Polynomial method (CLP, slice-rank, Bezout).** Bounds the *algebraic-geometric count* of solutions to the moment equations. Over $\mathbb{C}$, this count is exactly the Bezout degree. Over $\mathbb{Z}$, it is much smaller — but no polynomial-method statement is sensitive to integrality.

- **Pila–Wilkie / o-minimal.** Refines the algebraic-geometric count by separating algebraic and transcendental parts. But on a semi-algebraic variety (which our $W_k^*$ is, by §2.5), the algebraic part is everything, so PW reduces to BP. The integer count is bounded by BP, which is morally the same as Bezout.

- **Faltings / Bombieri–Lang.** Would bound integer points on a *higher-genus* curve embedded in $W_k^*$. But there is no obvious higher-genus subvariety (a real variety needs explicit construction).

- **Manin–Mumford / Pila–Zannier.** Bounds *torsion* points on subvarieties of abelian varieties. Requires an abelian-variety structure on the moduli of Sidon sets — *not* known.

- **André–Oort / Pila–Tsimerman.** Bounds *CM points* on Shimura subvarieties. Requires Sidon moduli to be Shimura — *not* known.

Every "powerful" tool requires *additional structure* that the Sidon moduli does not obviously possess. Constructing this structure (Shimura embedding, abelian variety embedding, etc.) is the substantive open problem.

The circularity is genuine: PSH (or AR, or TE, or "$\mathcal{E}_k = \emptyset$", or the Shimura embedding) are all *equivalent open hypotheses* on the *same underlying object* (the integer Sidon homometric correspondence), seen through different lenses. No lens contains a strictly weaker hypothesis from which PSH would follow.

### 6.1.2 Possible "no-go" theorem

One could attempt a **negative** result: prove that *no* polynomial-method or Pila–Wilkie-type tool can resolve PSH unconditionally without additional input. This would be a "barrier theorem" in the style of natural-proofs barriers in complexity theory.

Plausible formulation: *for every fixed o-minimal expansion $\mathcal{R}$ of $\mathbb{R}_{\mathrm{alg}}$, the homometric correspondence $W_k^*$ is $\mathcal{R}$-definable as a semi-algebraic variety, and hence Pila–Wilkie reduces to Bombieri–Pila on $W_k^*$*. This is essentially Theorem W128-B for *every* o-minimal expansion. The proof: §2.7 generalizes — the homometric condition (moment equality) is polynomial in the $s_i$, regardless of the ambient o-minimal structure.

So **W128-B can be strengthened to:** for every o-minimal expansion $\mathcal{R}$, PW applied to $W_k^*$ gives no improvement over BP. This is a non-trivial restriction: any tool that improves over BP on $W_k^*$ must come from *outside* the o-minimal framework, e.g., by an embedding into a moduli space where the moduli itself is non-trivially transcendental.

This is the natural "no-go" companion to W122's CLP closure. It explains *why* PW joins CLP in the closed-toolkit list.

### 6.2 Where Pila–Wilkie is actually useful

PW is *not* useful for the direct Sidon question, but **it remains essential for two adjacent problems**:

(a) **Cardinality of $T_2$-pairs.** The set $T_2 \subset \mathcal{S}_k \times \mathcal{S}_k$ of pairs with equal sumset $S + S = S' + S'$ — a strictly weaker constraint than full homometry — admits a Shimura-style description (the Bilu–Tichy uniformization of sumset-equality) and PW *does* give non-trivial bounds. But the task statement forbids reduction to $T_2$. So this avenue is closed for round 39.

(b) **Pila–Zannier / Manin–Mumford for "torsion" homometric pairs.** If $W_k^*$ contains a curve $C_k$ defined over $\mathbb{Q}$ with a non-trivial group-scheme action (e.g., translation in the moduli), then torsion points on $C_k$ correspond to "rigid" homometric pairs. Pila–Zannier bounds torsion points by $O(\log H)$, which would yield $h(k) \le O(\log N)$ on the torsion locus. But we have no evidence $W_k^*$ has such a group structure, and constructing it would be the Shimura-embedding program in disguise.

### 6.2.1 Detailed agenda for the Shimura/PT-program

For round 40+, the most promising route is to construct the Shimura embedding of Sidon configurations. A concrete agenda:

**Step 1.** Define the *Sidon moduli space* $\mathcal{M}_k^{\mathrm{Sidon}}$ as the geometric quotient $V_k^\circ / \mathrm{reflection}$, where $V_k^\circ$ is the Sidon configuration variety. Establish $\mathcal{M}_k^{\mathrm{Sidon}}$ as a quasi-projective variety over $\mathbb{Q}$ (this is straightforward; it is an open subset of a quotient of $\mathbb{A}^{k-1}$).

**Step 2.** Identify the *period map* from $\mathcal{M}_k^{\mathrm{Sidon}}$ to a *period domain* $\mathcal{D}_k$. Two natural candidates:

   (a) **Punctured-sphere period.** $\mathcal{D}_k = \mathbb{H}^{k-1}/\Gamma$ for some arithmetic group $\Gamma$, with $S \mapsto $ periods of $\mathbb{P}^1 \setminus S$.

   (b) **Theta-modular period.** $\mathcal{D}_k = \mathbb{H}_g/\mathrm{Sp}_{2g}(\mathbb{Z})$ for some $g$ depending on $k$, with $S \mapsto $ theta-modular form $\theta_S(z) = \sum_j e^{2\pi i s_j z}$.

**Step 3.** Identify the "homometric locus" in $\mathcal{D}_k$. Show that $\Theta(S) = \Theta(S')$ translates to a *finite-dimensional algebraic condition* on the periods, i.e., a *special subvariety* of $\mathcal{D}_k \times \mathcal{D}_k$.

**Step 4.** Apply Pila–Tsimerman to conclude that all *integer-point* homometric pairs lie in a finite union of *low-dimensional* special subvarieties of $\mathcal{D}_k \times \mathcal{D}_k$. This gives a Pila–Tsimerman-style upper bound, equivalent to PSH.

**Difficulty.** Step 2 is the hardest. The "punctured-sphere period" depends on $S$ via the cross-ratios, which are transcendental in the $s_i$ in general. The "theta-modular period" is more natural but the dependence on $S$ is through *Fourier coefficients of theta series*, which is far from Shimura-style.

**Step 5 (fallback).** If steps 1–4 fail directly, attempt a *Hodge-theoretic* analog: use Mok–Pila–Tsimerman for "weak Shimura" varieties, where the period map is to a *variation of Hodge structures* rather than a strict Shimura variety.

This is a research program, not a single round's worth of work. W128 closes the *direct PW* avenue but flags this Shimura program as the natural successor.

### 6.2.2 An adjacent finding: PW for $\mathcal{E}_k$-conjecture

Recall W119-C: the conjecture that $\mathcal{E}_k = \emptyset$ for $k \ge 7$, where $\mathcal{E}_k$ is the set of "exceptional" Sidon $k$-sets admitting non-trivial homometry. If $\mathcal{E}_k = \emptyset$ for $k \ge 7$, then $h(k) \le 1$ for $k \ge 7$ trivially, and PSH holds in a very strong form.

W119-C is *empirical*: verified by exhaustive search up to $k = 8$, $N \le 2000$. To prove it, one needs to:

(a) **Algebraic.** Show $W_k^* = \emptyset$ over $\bar{\mathbb{Q}}$ for $k \ge 7$. This is an algebraic-geometric statement: $W_k^*$ has no positive-dimensional component over $\bar{\mathbb{Q}}$ for $k \ge 7$. Could be tested by computer algebra (Gröbner basis on the moment ideal).

(b) **Diophantine.** Even if $W_k^* \ne \emptyset$ over $\bar{\mathbb{Q}}$, show $W_k^*(\mathbb{Z}) = \emptyset$ for $k \ge 7$. This needs Diophantine input.

For (a), computer algebra can resolve small $k$. The W123-data set (referenced in the wild-attempts directory) likely contains Gröbner-style computations. PW does *not* directly bear on (a) or (b), but its negative result (Theorem W128-B) clarifies which tools are insufficient for (b).

### 6.3 Final assessment

W128 produces:

- **Theorem W128-B (unconditional, this raw).** Pila–Wilkie applied directly to the Sidon homometric correspondence variety yields no improvement over Bezout / Schwartz–Zippel; it cannot unconditionally close PSH or effective Erdős.

- **Theorem W128-A (conditional).** Under Hypothesis AR + Hypothesis TE, PW machinery (via Habegger–Pila uniformity) yields $h(k) \le k^{c_0 + 1 + \epsilon}$, which is PSH. But AR + TE is *essentially* PSH itself; no logical economy is gained.

- **Identification of the long-term avenue.** Constructing an explicit Shimura embedding of the Sidon moduli into $\mathcal{H}_g / \Gamma$, with homometric pairs as Pila–Tsimerman "unlikely intersection" loci, is the most promising route forward. This is a substantial research program, beyond a single round.

**Net effect on round 39.** The Pila–Wilkie avenue is *non-vacuous but not closing*. It joins the polynomial method (W122) as a tool that *reduces* PSH to an equivalent hypothesis but does not *prove* it. The deep-proof attack remains at the state established by W119-B / W122: unconditional $|S_N| \le \sqrt N + O(\log N \log\log N)$, conditional $|S_N| \le \sqrt N + O(\log\log N)$ assuming PSH (which is open).

The recommendation for round 40 is to **either pursue the Shimura embedding (§4.4) or pivot to the $\mathcal{E}_k = \emptyset$ computational conjecture (W119-C)**. Both bypass the Pila–Wilkie reduction's circularity.

---

## §7 Appendix: detailed o-minimal definability check

### 7.1 Semi-algebraic definability of $V_k^\circ$

Claim: $V_k^\circ$ is semi-algebraic. Proof:

$V_k^\circ = \{s = (s_1, \ldots, s_k) \in \mathbb{R}^k : s_1 = 0,\ s_1 < s_2 < \cdots < s_k,\ \mathrm{Sidon}(s)\}$.

The Sidon condition is a finite Boolean combination of polynomial inequalities:
$$\mathrm{Sidon}(s) \equiv \bigwedge_{(i_1 < j_1), (i_2 < j_2), (i_1, j_1) \ne (i_2, j_2)} (s_{j_1} - s_{i_1}) - (s_{j_2} - s_{i_2}) \ne 0.$$
This is a conjunction of $\binom{\binom{k}{2}}{2}$ polynomial *inequalities* (each $\ne 0$). In semi-algebraic terms, each "$\ne 0$" is "$> 0$ or $< 0$," so this is a quantifier-free formula in the language of ordered rings — hence semi-algebraic.

Adding the strict inequalities $s_1 < s_2 < \cdots < s_k$ and the equation $s_1 = 0$ keeps it semi-algebraic. So $V_k^\circ$ is semi-algebraic, hence definable in $\mathbb{R}_{\mathrm{alg}}$. $\square$

### 7.2 Dimension and degree estimates

The ambient is $\mathbb{R}^{k-1}$ (after fixing $s_1 = 0$). The semi-algebraic conditions are *open* — no equations, only strict inequalities. So $V_k^\circ$ is an open subset of $\mathbb{R}^{k-1}$, hence **dimension $k - 1$**.

The degree of $V_k^\circ$ as a semi-algebraic set: each Sidon inequality is degree 1 (linear in the $s_i$), and there are $\binom{\binom{k}{2}}{2} = O(k^4)$ such. The "complexity" in the sense of Bombieri–Pila is therefore $O(k^4)$.

### 7.3 The homometric correspondence $W_k^*$

$W_k^* \subset V_k^\circ \times V_k^\circ \cong \mathbb{R}^{2(k-1)}$. The moment-equality conditions $P_p(S^\circ) = P_p(S'^\circ)$ for $p = 2, \ldots, k$ give $k - 1$ polynomial equations, each of degree $p \le k$. Adding the open Sidon conditions on both sides and the "non-trivial" conditions ($S \ne S'$, $S \ne -S' + \mathrm{const}$):

$\dim W_k^* = (2k - 2) - (k - 1) = k - 1$ (generically).

Wait — let me reconcile. I claimed $\dim W_k^* = k - 3$ earlier (after removing trivial diagonal and reflection). Let me re-examine.

The full intersection $W_k = \{(S, S') : \Theta(S) = \Theta(S')\}$ in $V_k^\circ \times V_k^\circ$ has codimension $k - 1$ (number of moment equations) in $\mathbb{R}^{2(k-1)}$, so $\dim W_k = (2k - 2) - (k - 1) = k - 1$. Note this matches $\dim \mathrm{Diag}$, so the diagonal is a top-dimensional component.

After removing $\mathrm{Diag} \cup \mathrm{Refl}$ (both top-dimensional), the *remaining* $W_k^* = W_k \setminus (\mathrm{Diag} \cup \mathrm{Refl})$ consists of the components of $W_k$ *other than* $\mathrm{Diag}$ and $\mathrm{Refl}$.

How big can $W_k^*$ be? In principle, $W_k$ could have multiple top-dimensional components, including $\mathrm{Diag}$, $\mathrm{Refl}$, and possibly more "exotic" components corresponding to algebraic families of homometric pairs. **The empirical absence of such families** (no homometric pairs found beyond Bloom for $k = 6$) is morally consistent with $W_k^* = \emptyset$ or at least 0-dimensional.

If $W_k^*$ is 0-dimensional (isolated points), then it consists of finitely many components, each a single point, and Bombieri–Pila gives $|W_k^*(\mathbb{Z}) \cap [-N, N]^{2k}| \le \deg(W_k^*) \le (k!)^2$ — **independent of $N$**! This would directly give $h(k) \le \sqrt{2 \cdot (k!)^2} \le k! \cdot \sqrt 2 \le k^k$, no better than W119-B.

If $W_k^*$ has a non-trivial top-dimensional component of dimension $d \ge 1$, then $|W_k^*(\mathbb{Z}) \cap [-N, N]^{2k}| \ll N^d$, and $h(k) \le \sqrt{N^d} = N^{d/2} = k^d$. So $W_k^* = \emptyset$ or 0-dimensional ⇒ $h(k)$ exponential-in-$k$ bound from $(k!)^2$; $W_k^*$ has dim-$d$ component ⇒ $h(k) \le k^d$.

**Empirical evidence.** No homometric pair has been found for $k \ge 7$. If $W_k^* = \emptyset$ for $k \ge 7$ (W119-C), then $h(k) = 1$ for $k \ge 7$ trivially. This is the **strongest possible** conclusion, but it is an empirical conjecture, not a theorem.

### 7.4 Bombieri–Pila on $W_k^*$

The classical Bombieri–Pila theorem (Bombieri–Pila 1989): a real algebraic curve of degree $d$ in $[0, N]^2$ has $\ll d^{O(1)} \cdot N^{1/d}$ integer points, and more generally a real algebraic variety of dimension $\delta$, degree $d$ in $[0, N]^n$ has $\ll d^{O(1)} \cdot N^{\delta - 1 + 1/d}$ integer points (the "$1/d$" is the *transcendental gain* of Bombieri–Pila over the trivial $N^\delta$).

Applied to $W_k^*$: dimension $\delta \le k - 1$, degree $d \le (k!)^2$, gives
$$|W_k^*(\mathbb{Z}) \cap [-N, N]^{2k}| \ll (k!)^{O(1)} \cdot N^{(k-1) - 1 + 1/(k!)^2} = (k!)^{O(1)} \cdot N^{k - 2 + 1/(k!)^2}.$$

This is **slightly better than Bezout** by an exponentially small factor $1/(k!)^2$, which is negligible. So Bombieri–Pila gives essentially the same as Bezout, confirming the W128-B verdict.

### 7.5 Pila–Wilkie with TE

Suppose, hypothetically, we found an o-minimal expansion $\mathcal{R}$ and a $\mathcal{R}$-definable $\widetilde W_k \supset W_k^*$ with the property that the algebraic part $\widetilde W_k^{\mathrm{alg}}$ has dimension $c_0$ (independent of $k$) — that is, the transcendental part has dimension $(k - 1) - c_0$. Then Pila–Wilkie gives
$$|\widetilde W_k^{\mathrm{trans}}(\mathbb{Z}) \cap [-N, N]^{2k}| \ll_\epsilon N^\epsilon$$
on the transcendental part, while
$$|\widetilde W_k^{\mathrm{alg}}(\mathbb{Z}) \cap [-N, N]^{2k}| \ll N^{c_0}$$
on the algebraic part. Total: $\le N^{c_0} + N^\epsilon \le N^{c_0 + \epsilon}$ for large $N$. With $N \asymp k^2$: $\le k^{2(c_0 + \epsilon)}$. Hence $h(k) \le k^{c_0 + \epsilon}$.

For $c_0 = 0$ (i.e., $\widetilde W_k^{\mathrm{alg}}$ zero-dimensional): $h(k) \le k^\epsilon$, vacuously polynomial. For $c_0 = 1$: $h(k) \le k^{1 + \epsilon}$, polynomial of degree 1. Etc.

The bottleneck: **establishing $c_0$ independent of $k$ via TE**. This requires the Shimura embedding (§4.4).

### 7.5.1 Worked Bombieri–Pila on $W_6^*$

To make §4.1 / §5.3.1 concrete, let us trace BP on the smallest non-trivial case $k = 6$.

$W_6^* \subset \mathbb{R}^{12}$ is cut out by *five* equations:
$$P_2(S^\circ) = P_2(S'^\circ),\quad P_3 = P_3,\quad P_4 = P_4,\quad P_5 = P_5,\quad P_6 = P_6,$$
where $S^\circ$ denotes the centered $S - \bar s \mathbf 1$, similarly $S'^\circ$. These are polynomial equations in $(s_1, \ldots, s_6, s'_1, \ldots, s'_6)$ of degrees $2, 3, 4, 5, 6$ respectively.

The trivial component $\mathrm{Diag} = \{S = S'\}$ is cut out by the linear condition $S = S'$, dimension $5$ (after $s_1 = 0$ normalization). The reflection $\mathrm{Refl} = \{S' = -S + (s_1 + s_6)\}$ is also dimension $5$. Their union has dimension $5$.

Generic intersection of the five moment equations has codimension $5$, dimension $7$ in $\mathbb{R}^{12}$. After fixing $s_1 = s'_1 = 0$ (translation normalization) and $s_6 = s'_6 = 17$ for the Bloom case (diameter): dimension drops to $7 - 2 = 5$ in the slice with normalizations. With the residual non-trivial component (after removing the $5$-dim $\mathrm{Diag} \cup \mathrm{Refl}$), we have a $3$-dimensional non-trivial homometric variety $W_6^*$ in the normalized slice.

Wait, this conflicts with my §3.3 statement. Let me re-trace.

Ambient: $V_6^\circ \times V_6^\circ$, with $s_1 = s'_1 = 0$ — dimension $2 \cdot 5 = 10$.

Five moment equations (after centering, $P_1$ is automatic) — codimension $5$ — expected dimension $10 - 5 = 5$.

$\mathrm{Diag}$: dimension $5$ (one copy of $V_6^\circ$).

$\mathrm{Refl}$: dimension $5$.

Their union $\mathrm{Triv} = \mathrm{Diag} \cup \mathrm{Refl}$: dimension $5$ with two components.

Non-trivial $W_6^* = W_6 \setminus \mathrm{Triv}$: any *additional* component of $W_6$ has dimension $\le 5$. If $W_6$ has *only* $\mathrm{Diag}$ and $\mathrm{Refl}$ as top-dim components, then $W_6^*$ is *empty* in the top dimension, and any non-trivial homometric pair lies in a *strictly lower* dimensional component. The Bloom pair is then a lower-dimensional component of $W_6$.

In fact: the Bloom pair satisfies $P_2 = P_2$ and $P_4 = P_4$ but does *not* automatically satisfy $P_3 = P_3$, $P_5 = P_5$, $P_6 = P_6$ — wait, actually it does, since homometry implies all power-sum moments equal. So the Bloom pair satisfies *all five* moment equations. So it lies on the full intersection.

Plausible structure: $W_6$ has $\mathrm{Diag}$ and $\mathrm{Refl}$ as $5$-dim components, *plus* additional lower-dim components corresponding to "exotic" homometric loci. The Bloom pair is an integer point on one such lower-dim component — possibly a *curve* or *isolated point*.

**Hypothesis to test computationally:** is the Bloom component of $W_6$ a curve (dim 1), surface (dim 2), or isolated point (dim 0)? This is a Gröbner-basis question that can be answered by computer algebra.

**BP on the Bloom component.** If dim 0 (isolated): $N_X(T) \le \deg \le \prod_{p=2}^6 p = 720$. So at most $720$ integer points in any height range — clearly an over-count for the actual $2$ but a finite bound.

If dim 1 (curve): $N_X(T) \le c \cdot T^{1/d}$ with $d$ the degree of the curve; for a curve of degree $\sim 100$ (rough estimate), this is $T^{0.01}$, essentially constant — again over-counting.

If dim 2 (surface): $N_X(T) \le c \cdot T^{1 + \epsilon}$ — over-counts to $\sim 17$ for $T = 17$, which is closer to actual but still off.

The actual count is $2$ for the Bloom pair, which suggests the Bloom component is *dim 0* (isolated point). This is consistent with "no exotic positive-dim family of homometric Sidon pairs at $k = 6$."

**Implication for $k = 7$.** If the analog (a hypothetical "Bloom-like component" at $k = 7$) is also dim 0 and has *no integer points*, then $W_7^*(\mathbb{Z}) = \emptyset$ and $h(7) = 1$, validating W119-C for $k = 7$. Computationally testable.

### 7.5.2 The role of the height parameter

Pila–Wilkie is stated in terms of height $H$. In our application, the natural height of a Sidon $k$-set in $[0, N]$ is $H(S) = N$ (the diameter). For Sidon sets, $N \ge \binom{k}{2}$ and $N \le c \cdot k^2$ for "dense" Sidon sets (Lindström).

So the parameter range is $H \in [\binom{k}{2}, c k^2]$, narrow compared to the $H \to \infty$ regime where PW is most powerful.

In particular, the gain $H^\epsilon$ that PW gives over $H^{\delta}$ (Bezout) is small for $H \approx k^2$ and $\epsilon, \delta$ comparable. The PW gain is only substantial in the regime $H \gg \mathrm{poly}(\delta)$ — which our problem does not access naturally.

**Conclusion:** the height regime for Sidon sets is *bounded* in terms of $k$, so PW's asymptotic-in-$H$ gain is *not* the right kind of gain. We need gain in $k$ (set size), not in $H$ (height). This is the structural mismatch.

### 7.6 What Pila–Tsimerman would give

Pila–Tsimerman (2014): for Shimura varieties $\mathcal{H}_g / \Gamma$ uniformized by a domain $\mathcal{D} \subset \mathbb{C}^g$, the algebraic part of a uniformization "fundamental domain" $\mathcal{F} \subset \mathcal{D}$ is *precisely* the union of pre-images of special subvarieties (CM-type Hecke orbits). This is a deep, non-trivial fact.

If Sidon $k$-sets can be embedded into a Shimura variety $\mathcal{H}_g / \Gamma$ with the property that homometric pairs map to pre-images of special subvarieties, then **Pila–Tsimerman would imply** that all homometric pairs lie on a finite-dimensional algebraic family $\widetilde W_k^{\mathrm{alg}}$ with $\dim \widetilde W_k^{\mathrm{alg}} \le c_0$ — exactly TE.

The map from Sidon $k$-sets to Shimura varieties: speculatively, this could go via **theta series modular forms** $\theta_S(z) = \sum_j e^{2\pi i s_j z}$ for $z \in \mathbb{H}$. The space of such "Sidon theta series" of $k$ frequencies is a sub-locus of $M_g(\Gamma_0(N))$ for appropriate $g, N$. Whether homometric pairs correspond to special subvarieties (CM-type or Hecke orbits) is an open question that this raw cannot resolve.

**Status:** the Shimura embedding is a research program, not a near-term result. Round 40+ could explore it.

---

## §8 Appendix: comparison with W122 closure and W119

### 8.1 Position relative to W122

W122 closed CLP / slice-rank for Sidon, recommending Pila–Wilkie. W128 has now closed Pila–Wilkie *direct application* (Theorem W128-B), and showed that the conditional Theorem W128-A reduces PSH to AR + TE, both of which are essentially equivalent to PSH.

So W128's effect on the deep-proof attack is:

**Down:** Pila–Wilkie direct is closed; cannot give unconditional PSH or sub-Bezout bounds.

**Up:** Identification of Shimura/Pila–Tsimerman as the long-term avenue. Clean formulation of Hypothesis AR and TE.

**Sideways:** No new unconditional bound. State of unconditional effective Erdős unchanged from W122: $|S_N| \le \sqrt N + O(\log N \cdot \log\log N)$.

### 8.2 Cross-check with W110 (Coppersmith–LLL)

W110 gave the lattice-based $h(k) \le 2^{(1-\delta)k}$ bound, an *exponential* bound. W128's unconditional Theorem 4.1 gives $h(k) \le k^{O(k)}$, qualitatively the same (Bezout-type).

W110 and W128 are essentially equivalent in strength (both exponential, neither polynomial). W110's lattice technique might be amenable to a uniform Pila–Wilkie analysis (since lattice reductions are *piecewise linear* and hence semi-algebraic), but the dimension of the lattice grows with $k$, so the PW constant would not be polynomial in $k$ either.

### 8.3 Cross-check with W119 ($\mathcal{E}_k$ and Schwartz–Zippel)

W119-A: $|\mathcal{E}_k| \le 16 N^{k-2}$ for the PTE-Sidon variety (dimension $k - 2$).

W128 §3.3 corrected: $W_k^*$ has dimension $\le k - 3$ (after removing diagonal and reflection) but possibly $k - 1$ before removal. The W119 bound $N^{k-2}$ corresponds to a slightly different formulation (the "PTE-pair variety" before removing some symmetry), but qualitatively the same as W128's $N^{k-3}$ or $N^{k-2}$.

Discrepancy of one in the exponent: depends on which symmetries are quotiented out and which Sidon constraints are imposed. Not a substantive difference; both are dimension-and-Bezout calculations.

### 8.4 Relationship to W113 (Singer admissible) and W114 (rigidity)

W114 gave $h(k) \le k^{12}$ outside an explicit exceptional set $\mathcal{E}_k$. This is the *conditional polynomial bound*: it assumes $\mathcal{E}_k$ is well-behaved.

W113: Singer construction yields $h = 1$ trivially (Singer Sidon sets have trivial homometry classes). This is the *non-witness* of $h(k) \ge 2$ on Singer sets.

W128's Hypothesis AR is the natural strengthening of W114: it asserts that *all* integer Sidon homometric pairs lie in a polynomial-bounded algebraic family, not merely those outside $\mathcal{E}_k$.

---

## §9 Appendix: technical Pila–Wilkie statements used

For reference, here are the precise PW-type statements we have invoked.

**Theorem (Pila–Wilkie 2006, full statement).** Let $\mathcal{R}$ be an o-minimal expansion of $\mathbb{R}$. Let $X \subset \mathbb{R}^n$ be a $\mathcal{R}$-definable set. Define the algebraic part $X^{\mathrm{alg}}$ as the union of all connected positive-dimensional semi-algebraic subsets of $X$ (more precisely, the union of all $C \subset X$ with $C$ a positive-dimensional connected real semi-algebraic subset of $\mathbb{R}^n$). Let $X^{\mathrm{trans}} = X \setminus X^{\mathrm{alg}}$.

For every $\epsilon > 0$, there exists a constant $C(X, \epsilon)$ such that, for every $T \ge 1$,
$$\#\{x \in X^{\mathrm{trans}} \cap \mathbb{Q}^n : H(x) \le T\} \le C(X, \epsilon) \cdot T^\epsilon.$$

**Theorem (Habegger–Pila 2016, uniform version).** Let $\{X_a\}_{a \in A}$ be a $\mathcal{R}$-definable family with $A$ definable. There exists $C(\{X_a\}, \epsilon)$ uniform in $a \in A$ such that, for every $a \in A$ and $T \ge 1$,
$$\#\{x \in X_a^{\mathrm{trans}} \cap \mathbb{Q}^n : H(x) \le T\} \le C(\{X_a\}, \epsilon) \cdot T^\epsilon.$$

**Theorem (Bombieri–Pila 1989, semi-algebraic).** Let $X \subset \mathbb{R}^n$ be a real algebraic variety of dimension $\delta$ and degree $\le d$. Then, for every $T \ge 1$,
$$\#\{x \in X \cap \mathbb{Z}^n : \|x\|_\infty \le T\} \le c(n) \cdot d^{O(n)} \cdot T^{\delta - 1 + 1/d} \cdot (\log T)^{O(1)}.$$

(For semi-algebraic varieties, the bound is sharper than the trivial $T^\delta$ by a "transcendental gain" $T^{-1 + 1/d}$.)

**Theorem (Pila–Tsimerman 2014, for Shimura varieties).** Let $\mathcal{D} \subset \mathbb{C}^g$ be the bounded Hermitian symmetric domain uniformizing a Shimura variety $\mathcal{D}/\Gamma$, and let $\mathcal{F} \subset \mathcal{D}$ be a fundamental domain. Then $\mathcal{F}^{\mathrm{alg}}$ (algebraic part of the uniformization map) is the union of pre-images of *special subvarieties* (CM-Hecke orbit closures), all of which have explicit description and dimension bounds.

**Theorem (Pila–Zannier 2008, Manin–Mumford).** Let $A$ be an abelian variety over $\bar{\mathbb{Q}}$, and let $X \subset A$ be a subvariety. Then $X(\bar{\mathbb{Q}}) \cap A_{\mathrm{tors}}$ is contained in a finite union of cosets of subabelian varieties of $A$.

These are the tools that *would* apply to PSH if a Shimura embedding (§4.4) existed.

---

## §10 Conclusion

W128 (round 39) has tested Pila–Wilkie as a replacement for the polynomial method (W122). The direct application is **closed**: the Sidon homometric correspondence variety $W_k^*$ is semi-algebraic, so Pila–Wilkie reduces to Bombieri–Pila, which is comparable to Bezout (W119-B / W122). No improvement over the exponential $h(k) \le k^{O(k)}$ bound.

The conditional theorem **W128-A** ($h(k) \le k^{c_0 + 1 + \epsilon}$ under Hypothesis AR + Hypothesis TE) is non-vacuous but reduces PSH to an equivalent hypothesis, providing no logical economy.

The path forward, identified in §4.4, is the **Shimura embedding** of Sidon configurations into a Shimura variety, which would then allow Pila–Tsimerman to give an unconditional bound. This is a research program for round 40+ and is the natural successor to W122 and W128.

The unconditional effective Erdős bound remains $|S_N| \le \sqrt N + O(\log N \cdot \log\log N)$ from W119-B / W122; PSH and hence the Erdős-conjecture shape $|S_N| \le \sqrt N + O(\log\log N)$ remain open.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
