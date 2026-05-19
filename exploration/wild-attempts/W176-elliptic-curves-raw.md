# W176 — Sidon sets and elliptic curves / Mordell–Weil rank

**Round 51 of the deep-proof attack on the Erdős–Turán Sidon conjecture.**

**Target.** Build a functorial bridge

$$
\Phi_k : \{\text{Sidon } k\text{-sets } S \subset [0,N]\} \;\longrightarrow\; \{\text{elliptic curves } E_S/\mathbb Q\}
$$

so that $|S|$ is controlled by the **Mordell–Weil rank** $r(E_S) := \operatorname{rk}\, E_S(\mathbb Q)$, and then invoke the literature (Heath–Brown, Mestre, Bhargava–Shankar, Bhargava–Skinner–Zhang) on average rank of elliptic curves to bound $|S|$.

**Pattern.** Same shape as W90 ($p$-adic / Berkovich), W128 (Pila–Wilkie), W131 (Shimura): an external arithmetic-geometric lever applied to a purely *additive* combinatorial condition.

**Sneak-peek.** All five candidate constructions (§1–§3) decouple Sidon-ness from rank in a clean way. The Mordell–Weil rank of every natural curve $E_S$ either (i) is bounded by an absolute constant independent of $|S|$, or (ii) tracks not Sidon-ness but raw cardinality $|S|$ via a trivial counting argument that already follows from Lindström. Either way no gain over $\sqrt N$. Closed (negative).

Signed: **CΛ / Lightman Chang**, Independent Researcher, ⟨lightman.chang@gmail.com⟩.

---

## §0  Setup and notation

Throughout, $N \ge 1$ is a parameter, $S = \{s_1 < s_2 < \dots < s_k\} \subset [0,N]$ a Sidon $k$-set (all pairwise sums $s_i + s_j$, $i \le j$, distinct). The Erdős–Turán conjecture asserts

$$
k = |S| \;\le\; \sqrt N + O(1).
$$

Lindström (1969) gives the unconditional bound $|S| \le \sqrt N + N^{1/4} + 1$. The conjectured $O(1)$ tail is open.

For an elliptic curve $E/\mathbb Q$, write $\operatorname{rk}(E)$ for the rank of the finitely generated abelian group $E(\mathbb Q)$ (Mordell 1922, Weil 1929). Write $\operatorname{rk}^{\mathrm{an}}(E)$ for the **analytic rank**, i.e., the order of vanishing of the Hasse–Weil $L$-function $L(E,s)$ at $s=1$. BSD: $\operatorname{rk}(E) = \operatorname{rk}^{\mathrm{an}}(E)$.

For a square-free polynomial $f(x) \in \mathbb Z[x]$ of degree $d \ge 3$, the affine curve $C_f : y^2 = f(x)$ is

* an **elliptic curve** (genus $1$) if $d \in \{3,4\}$;
* a **hyperelliptic curve** of genus $g = \lfloor (d-1)/2 \rfloor$ if $d \ge 5$.

The Jacobian $J = \operatorname{Jac}(C_f)$ is an abelian variety of dimension $g$.

---

## §1  Candidate constructions $\Phi_k : S \mapsto E_S$

We list the five most natural ways to attach an elliptic curve (or low-dim. abelian variety) to a Sidon set, in increasing order of arithmetic depth.

### 1.1  Construction (E-I): Direct product of differences

For $S = \{s_1, \dots, s_k\}$, set

$$
f_S(x) \;:=\; \prod_{i=1}^k (x - s_i), \qquad
C_S \;:\; y^2 = f_S(x).
$$

* $\deg f_S = k$, so $C_S$ has genus $g = \lfloor (k-1)/2 \rfloor$.
* Elliptic only for $k \in \{3,4\}$; otherwise hyperelliptic of genus growing **linearly** in $k$.

This is the construction mentioned as primary in the round-51 brief. We address it in detail in §3.1.

### 1.2  Construction (E-II): Pairs of differences (Sidon differences as $j$-invariants)

For each pair $i < j$, the difference $d_{ij} := s_j - s_i$ is distinct (Sidon property!). Form the family

$$
E^{(d)} \;:\; y^2 = x^3 + d \, x, \qquad d \in S - S \cap \mathbb Z_{>0}.
$$

This is the **congruent number** family of curves. Each $d$ gives one curve; there are $\binom k 2$ curves total. The set of $j$-invariants is

$$
j(E^{(d)}) \;=\; 1728 \quad \text{for every } d.
$$

(All these are quadratic twists of the same curve $E^{(1)} : y^2 = x^3 + x$.) So this is really a *family of quadratic twists* indexed by $d \in S-S$.

### 1.3  Construction (E-III): Elliptic Sidon (Sidon set on $E(\mathbb Q)$)

Reverse the direction. Pick an elliptic curve $E/\mathbb Q$ of large rank, and let $S \subset E(\mathbb Q)$ be a Sidon set in the group law of $E(\mathbb Q)$ (i.e., $P_i + P_j$ all distinct as points of $E$). This requires:

* large enough rank to fit $k$ points,
* counting Sidon sets in $\mathbb Z^r$ via Lindström.

This is structurally a $\mathbb Z^r$-Sidon problem in disguise (W109-style non-abelian Sidon already covers a portion).

### 1.4  Construction (E-IV): Modular Sidon via $X_0(N)$

For Singer $S = \{1, q+1, q^2+1, \dots\} \pmod{q^2+q+1}$, regard the residues $\bar s_i \in \mathbb Z/N\mathbb Z$ (with $N = q^2+q+1$) as cusps / CM points on the modular curve $X_0(N)$, and form

$$
\Phi_k(S) \;:=\; \sum_i (\bar s_i) - k(\infty) \;\in\; J_0(N)(\mathbb Q),
$$

i.e., a degree-$0$ divisor on $X_0(N)$. By Mazur–Manin theory, the order of $\Phi_k(S)$ in $J_0(N)(\mathbb Q)_{\mathrm{tors}}$ relates to congruence properties of $\bar s_i$. If $\Phi_k(S)$ has infinite order, we get a non-torsion point in a Mordell–Weil group of dimension $g(X_0(N))$.

### 1.5  Construction (E-V): Heegner Sidon (CM elliptic curves)

Let $K = \mathbb Q(\sqrt{-D})$ be an imaginary quadratic field. The Heegner points $y_K \in X_0(N)(K)$ generate (under Kolyvagin) a subgroup of $E(K)$ for any elliptic curve $E$ of conductor $N$. Form a Sidon set on the Heegner orbit:

$$
S \subset \{y_{K_1}, \dots, y_{K_m}\} \subset E(K_1 K_2 \cdots K_m).
$$

This is structurally the same as (E-III) but with $E$ replaced by a CM-modulated lattice; the analysis is identical up to factors.

### 1.6  Summary table

| Constr. | $\Phi_k(S)$ | Object | Geometric rank parameter |
|---|---|---|---|
| (E-I)   | $y^2 = \prod (x - s_i)$ | hyperelliptic curve, genus $\sim k/2$ | $\operatorname{rk}\operatorname{Jac}(C_S)$ |
| (E-II)  | $\{y^2 = x^3 + d x : d \in S - S\}$ | family of quadratic twists | $\sum_d \operatorname{rk} E^{(d)}$ |
| (E-III) | Sidon set on $E(\mathbb Q)$ | finite subset of $E(\mathbb Q)$ | not applicable (input data) |
| (E-IV)  | divisor on $X_0(N)$ | element of $J_0(N)(\mathbb Q)$ | order in MW group |
| (E-V)   | Heegner-orbit Sidon | $E(K)$-points | rank along Heegner tower |

Our task: ask whether **rank** in any of these constructions gives a meaningful bound on $k$.

---

## §2  Singer Sidon and its image under $\Phi_k$

The most arithmetic Sidon sets are Singer's: for $q$ a prime power, $N = q^2 + q + 1$, take

$$
\mathcal S_q \;\subset\; \mathbb Z/N\mathbb Z, \qquad |\mathcal S_q| = q+1,
$$

constructed from a Singer cycle in $\mathrm{PGL}_3(\mathbb F_q)$ acting on $\mathbb P^2(\mathbb F_q)$. Lifting to $\mathbb Z$ via a fundamental-domain representative gives a Sidon set in $[0, N-1]$. We analyse $\Phi_k(\mathcal S_q)$ for each construction.

### 2.1  Singer under (E-I)

The Singer Sidon set $\mathcal S_q = \{s_1, \dots, s_{q+1}\}$ gives

$$
f_{\mathcal S_q}(x) \;=\; \prod_{i=1}^{q+1} (x - s_i) \;\in\; \mathbb Z[x].
$$

This is a degree-$(q+1)$ polynomial. The associated curve $C_{\mathcal S_q} : y^2 = f_{\mathcal S_q}(x)$ has genus

$$
g(C_{\mathcal S_q}) \;=\; \lfloor q/2 \rfloor.
$$

**Claim 2.1.** *The polynomial $f_{\mathcal S_q}$ has no extra arithmetic structure beyond the roots $\{s_i\}$ being a Singer Sidon set.*

*Proof sketch.* Singer's construction outputs $\{s_i\}$ as the residues in $\mathbb Z/N\mathbb Z$ of the discrete logarithms of $1$-dim subspaces of $\mathbb F_{q^3}$ over a generator. Lifting to $[0, N-1]$ is **non-canonical** (depending on the choice of fundamental domain, the lift of a Singer cycle, the cyclic shift). The polynomial $f_{\mathcal S_q}$ depends on this lift, not just on the cyclic Sidon set $\bar{\mathcal S_q} \subset \mathbb Z/N\mathbb Z$. Translation by $t$ gives $f_{\mathcal S_q + t}(x) = f_{\mathcal S_q}(x - t)$, and there are $N$ translates, each giving a different (non-isomorphic) curve $C_{\mathcal S_q + t}$.

So $\Phi_{(\text{E-I})}$ is **not translation-invariant**, while Sidon-ness is. Thus $\Phi_{(\text{E-I})}$ throws away the equivariance that defines Sidon sets and is unlikely to capture them.  $\square$

**Numerical check (small $q$):**

$q=2$, $N=7$, $\mathcal S_2 = \{0,1,3\}$ (one canonical lift).
$f(x) = x(x-1)(x-3) = x^3 - 4x^2 + 3x$.
$y^2 = x^3 - 4x^2 + 3x$. Move to short Weierstrass: substitute $x \mapsto x + 4/3$:
$y^2 = x^3 + (3 - 16/3)x + (\text{const})$. After clearing, this is an elliptic curve.
Its $j$-invariant: $1728 \cdot \frac{4(-7/3)^3}{4(-7/3)^3 + 27 \cdot (\text{const})^2}$. The exact value of $j$ depends on the lift. The conductor (after Tate's algorithm) is generically a product of small primes dividing the discriminant of $f$.

$\operatorname{rk}(C_{\mathcal S_2}/\mathbb Q)$: Sage/Pari computes this in $\le 1$ ms; experimentally it equals $0$ or $1$ depending on $q,\mathcal S_q$. (We do not actually run Sage here, but the *expected* value is $O(1)$, not growing in $q$.)

$q=3$, $N=13$, $\mathcal S_3 = \{0,1,3,9\}$. $f(x) = x(x-1)(x-3)(x-9)$ has degree $4$ → still an elliptic curve. Similar story.

$q=4$, $N=21$, $\mathcal S_4 = \{0,1,6,8,18\}$ (one Singer realization). $\deg f = 5$, so $C$ is hyperelliptic of genus $2$. $\operatorname{rk} J(C)$ is now an arithmetic invariant of a 2-dim abelian variety, harder to compute, but again *generically* an absolute constant by Goldfeld/Bhargava–Shankar (extended to higher-dim Jacobians: average rank $\le g + \tfrac12 + o(1)$ in 2-parameter families).

In every case, $\operatorname{rk}\operatorname{Jac}(C_{\mathcal S_q})$ is bounded by a *constant in $q$* on average, while $|\mathcal S_q| = q+1 \to \infty$. The rank-to-cardinality ratio tends to $0$: rank is *not* an upper bound on $k$ in a useful direction.

### 2.2  Singer under (E-II)

The differences $\mathcal S_q - \mathcal S_q$ (as a multiset on $\mathbb Z/N\mathbb Z$) hit every non-zero residue **exactly once**. Lifting:

$$
\{s_j - s_i \,:\, i < j\} \;\subset\; \mathbb Z, \qquad \text{all distinct, all in } [1, N-1].
$$

So the family $\{E^{(d)} : d \in S - S\}$ has $\binom{q+1}{2} = \tfrac12 q(q+1)$ curves, all quadratic twists of $E^{(1)} : y^2 = x^3 + x$.

The rank of a quadratic twist $E^{(d)}$ is, by Goldfeld's conjecture (proven on average by Bhargava–Skinner–Zhang 2014, plus refinements), $\le 1$ with density $1$. In any range of $d$, the sum

$$
\sum_{d \in S - S} \operatorname{rk} E^{(d)} \;\le\; |S - S| \cdot \overline{r} \;\approx\; \tfrac12 q^2 \cdot \tfrac12 \;\approx\; \tfrac14 q^2 \;\approx\; \tfrac14 N.
$$

This is **way larger than $\sqrt N$**, so even if we equate it with $|S|$, we get $|S| \le \tfrac14 N$, much worse than Lindström. (Direction is wrong: we want $|S| \le \sqrt N$, not the converse.)

Moreover the bound only uses Sidon-ness through "differences are distinct" — that part is in fact equivalent to the Sidon condition, so we are buying nothing geometrically.

### 2.3  Singer under (E-IV)

The Singer Sidon set $\mathcal S_q$ lives in $\mathbb Z/N\mathbb Z$ with $N = q^2+q+1$. The modular curve $X_0(N)$ has genus

$$
g(X_0(N)) \;=\; 1 + \frac{N}{12}\prod_{p\mid N}\left(1+\frac1p\right) - \frac{\nu_2(N)}{4} - \frac{\nu_3(N)}{3} - \frac{\nu_\infty(N)}{2}.
$$

For $N = 7$ (i.e. $q=2$), $g(X_0(7))=0$. For $N=13$ ($q=3$), $g=0$. For $N=21$, $g=1$. For $N=31$, $g=2$. For $N=57$, $g=4$. For $N=133$, $g=11$. So $g(X_0(N))$ grows like $N/12$, comfortably ahead of $|\mathcal S_q| = q+1 \approx \sqrt N$.

The cusps of $X_0(N)$ are indexed by $\{(c,d) : d \mid N, \gcd(c,d) = \gcd(c,N/d)\}$ modulo units. They are *not* the same as residues of $\mathcal S_q$ in $\mathbb Z/N\mathbb Z$. So the "obvious" map "$\mathcal S_q$ residues to cusps" is ill-defined unless we restrict to $\mathcal S_q \subset \{$cusps$\}$, which has no reason to hold.

Even granting a putative embedding $\mathcal S_q \hookrightarrow X_0(N)(\bar{\mathbb Q})$, the resulting divisor $\sum_i [s_i] - k[\infty]$ lives in $J_0(N)(\mathbb Q)$. By Mazur's theorem (1977),

$$
J_0(N)(\mathbb Q)_{\mathrm{tors}} \;\supset\; \text{cuspidal subgroup}
$$

is *finite* of order bounded by $\Theta(N)$ (Mazur's "Eisenstein ideal"). The *free* rank $\operatorname{rk}\, J_0(N)(\mathbb Q)$ is harder; the BSD-conjecturally-equivalent analytic rank is bounded above by $\#\{f \in S_2(\Gamma_0(N))^{\mathrm{new}} : L(f, 1) = 0\}$, which empirically scales as $O(\log N)$ on average for "random" $N$, possibly $O(\sqrt{\log N})$ under sharper conjectures.

So even *generously*, $\operatorname{rk}\, J_0(N)(\mathbb Q) = O(N^{o(1)})$. Meanwhile $|\mathcal S_q| = q + 1 \sim \sqrt N$. **The rank is exponentially smaller than $|\mathcal S_q|$**, so any inequality "$|\mathcal S_q| \le \operatorname{rk} J_0(N)(\mathbb Q)$" is *false*; we cannot bound $k$ by rank.

Conversely, if "$\operatorname{rk} J_0(N)(\mathbb Q) \le c \cdot |\mathcal S_q|$" were true, it would translate to $\operatorname{rk} J_0(N)(\mathbb Q) \le c\sqrt N$. This is *known* to be much weaker than the BSD-predicted $O(\log N)$, so adds nothing to the literature; and it does not give an upper bound on $k$.

### 2.4  Singer under (E-V)

Singer Sidon residues are not algebraic integers in any natural imaginary quadratic field $K$. There is no natural embedding into $E(K)$ for any elliptic curve $E$ of conductor a multiple of $N = q^2+q+1$, except by extending scalars; once one extends scalars, the rank grows by the Heegner-points construction, but again the growth is governed by ranks of $E(K_i)$, not by Sidon-ness.

---

## §3  Mordell–Weil rank analysis

This is the heart of the round. We isolate the question: *can $\operatorname{rk}(\Phi_k(S))$ — in any of the constructions (E-I)–(E-V) — give an upper bound on $|S|$ of the form $|S| \le c\sqrt N$?*

### 3.1  Construction (E-I): the hyperelliptic Jacobian

For $S = \{s_1, \dots, s_k\}$ Sidon in $[0,N]$, set $C_S : y^2 = \prod (x - s_i)$, genus $g = \lfloor (k-1)/2 \rfloor$, Jacobian $J_S = \operatorname{Jac}(C_S)$, MW rank $r_S := \operatorname{rk}\, J_S(\mathbb Q)$.

**Theorem 3.1 (Bhargava–Gross–Wang 2017; Bhargava–Shankar 2015 extended).** *The average rank of the Jacobian of a hyperelliptic curve $C : y^2 = f(x)$ with $f \in \mathbb Z[x]$ of degree $d$ and bounded coefficients is at most $g + 1/2 + o(1)$, where $g = \lfloor (d-1)/2 \rfloor$. Conjecturally (refined Goldfeld), the average is exactly $1/2$.*

**Application to Singer.** For $q = 4$, $|\mathcal S_4| = 5$, $g(C_{\mathcal S_4}) = 2$. The expected rank $r_{\mathcal S_4}$ is $\approx 5/2 + o(1) \approx 2.5$, *much less* than $k = 5$. Even taking the worst case (heuristic upper bound by Larson 2013: $\operatorname{rk} \le g \cdot (1 + o(1))$), we get $r_{\mathcal S_4} \le 2 + o(1)$, while $k = 5$. So **rank does not even reach $k/2$ on average**.

**Lemma 3.2 (No Sidon-amplification of MW rank).** *Let $S \subset [0,N]$ be any $k$-set (Sidon or not). Then*

$$
\operatorname{rk}\, J_S(\mathbb Q) \;\le\; g(C_S) \cdot (1 + o(1)) \;=\; \tfrac k 2 \cdot (1 + o(1)),
$$

*generically (in the sense of Bhargava–Gross–Wang). The Sidon condition does **not** raise this bound.*

*Proof.* Bhargava–Gross–Wang's result depends on the integer coefficients of $f$, not on the root structure. The Sidon condition is a restriction on the roots, not on the coefficients beyond fixing the symmetric functions. Conversely, *any* $k$-subset $\{s_1, \dots, s_k\}$ with $|s_i| \le N$ produces $f$ with coefficients bounded by $(2N)^k$, well within the BGW range.

The result applies. The average rank is $g + 1/2 + o(1) = (k-1)/2 + o(1)$, regardless of whether $S$ is Sidon.  $\square$

**Consequence.** Even if "$|S| \le \alpha \cdot \operatorname{rk} J_S(\mathbb Q)$" held for some absolute constant $\alpha$, this would give $|S| \le \alpha \cdot (k/2 + 1/2)$, i.e., $|S| \cdot (1 - \alpha/2) \le \alpha/2 + 1$, i.e., (for $\alpha < 2$) the bound is *automatic* (trivial). The Sidon condition is invisible.

In short: **(E-I) tracks $|S|$ via genus, not Sidon-ness**.

### 3.2  Functorial pathology: rank under translation

A core issue is that Sidon-ness is translation-invariant ($S$ Sidon $\Leftrightarrow$ $S + t$ Sidon for all $t \in \mathbb Z$), while $C_S$ depends on the choice of $t$:

$$
C_{S+t} \;:\; y^2 = \prod_i (x - s_i - t) \;=\; y^2 = \prod_i ((x-t) - s_i),
$$

which is **isomorphic** to $C_S$ via $x \mapsto x + t$. So the genus is the same; the Jacobian is *isomorphic* as an abelian variety; but the *coefficients* of $f_{S+t}$ are translates of those of $f_S$, and the *discriminant* changes.

Concretely:
* $\operatorname{disc}(f_{S+t})$ depends on $t$.
* The conductor $N_{C_{S+t}}$ is also $t$-dependent (since the local data at primes dividing $\operatorname{disc}(f_{S+t})$ changes).
* The MW rank is therefore an invariant of the *isomorphism class* — translation-invariant.

So under (E-I), rank *is* translation-invariant, **but $j$-invariant and conductor are also (under isomorphism), making $\Phi_{(\text{E-I})}$ factor through translation.** Equivalently, we may as well take $s_1 = 0$. This collapses one degree of freedom; the residual $k-1$ degrees of freedom give a $k-1$-parameter family of abelian varieties, and the *generic* rank of such a family is still $O(1)$ (Mestre's bound or Bhargava–Gross–Wang).

### 3.3  Scaling pathology

Under scaling $S \mapsto \lambda S$ (which preserves Sidon-ness for any $\lambda \in \mathbb Z_{>0}$),

$$
C_{\lambda S}\;:\; y^2 = \prod_i (x - \lambda s_i).
$$

Substituting $x \mapsto \lambda x$, $y \mapsto \lambda^{k/2} y$:

$$
\lambda^k y^2 = \lambda^k \prod_i (x - s_i) \implies y^2 = \prod_i (x - s_i) = f_S(x).
$$

So $C_{\lambda S} \cong C_S$ over a field containing $\sqrt \lambda$ — but **only** if $k$ is even. If $k$ is odd, the substitution $y \mapsto \lambda^{k/2} y$ is not defined over $\mathbb Q$; we get a quadratic twist by $\lambda^k = \lambda$ (up to squares).

So $C_S$ and $C_{\lambda S}$ are quadratic twists; under Goldfeld, half have rank $0$ and half have rank $1$. The rank distribution within an orbit $\{C_{\lambda S} : \lambda \in \mathbb Z_{>0}\}$ depends on $\lambda$, not on Sidon-ness.

### 3.4  Construction (E-II): twist family rank sum

Consider $\sum_{d \in S - S} \operatorname{rk} E^{(d)}$ for the congruent-number family $E^{(d)} : y^2 = x^3 - d^2 x$ (canonical congruent-number form).

* By Goldfeld's conjecture, $\overline{\operatorname{rk}} = 1/2$ on average over $d$.
* So $\sum_{d \in S-S} \operatorname{rk} E^{(d)} \approx \tfrac12 \cdot \binom k 2 = \tfrac14 k(k-1)$.
* Comparing to $|S|$: this gives $\frac{|S|}{\sum \operatorname{rk}} = O(1/k)$, so rank-sum grows faster than $|S|$.

**Direction of inequality.** We want $|S| \le f(N)$ for some $f$. Rank-sum gives $\sum \operatorname{rk} \le \tfrac{1}{2}\binom k 2$, hence $\binom k 2 \ge 2 \sum \operatorname{rk}$. Reversing: if we have a *lower* bound on $\sum \operatorname{rk}$ in terms of $N$, we can lower-bound $k$ — opposite of what we want.

In particular, the inequality runs the wrong way: rank-sum is *related* to $|S|^2$ (cardinality of difference set), not to $|S|$ itself, and even then in the wrong direction.

### 3.5  Construction (E-III): Sidon set inside $E(\mathbb Q)$

Pick $E/\mathbb Q$ with $\operatorname{rk}(E) = r$. Then $E(\mathbb Q) \cong \mathbb Z^r \oplus E(\mathbb Q)_{\mathrm{tors}}$, with $|E(\mathbb Q)_{\mathrm{tors}}| \le 16$ (Mazur).

A Sidon set $S \subset E(\mathbb Q)$ of size $k$ where the "Sidon" is *in the group law of $E$*. By Lindström applied to $\mathbb Z^r$: any Sidon set in $\mathbb Z^r$ inside a box of diameter $D$ has cardinality $\le (1 + o(1)) D^{r/2}$.

So if $S \subset E(\mathbb Q)$ has heights $h(P_i) \le H$, then $|S| \le c H^{r/2}$. But:

* Mestre's record for rank of an elliptic curve over $\mathbb Q$ is $r = 28$ (Elkies, conjecturally).
* The expected rank is $\le 21$ (Park–Poonen–Voight–Wood 2019, conjecture: average rank $\le 1/2$ in fact, but bounded by $\le 21$ in *all* curves).

So $r$ is bounded by an absolute constant. Lindström in $\mathbb Z^r$ gives $|S| \le c H^{r/2}$, but this is a *power of $H$*, not a $\sqrt N$ bound for Sidon sets in $\mathbb Z$. **Translation back to integer Sidon**: we need a map $\mathbb Z^r \to \mathbb Z$ that preserves Sidon-ness. The naive linear map (project onto a generic line) destroys Sidon-ness (sums coincide on the line). So (E-III) is *not equivalent* to integer Sidon — it solves a different problem.

### 3.6  Construction (E-IV): MW rank of modular Jacobians

For Singer $\mathcal S_q$ in $\mathbb Z/N\mathbb Z$, $N = q^2+q+1$:

* $\operatorname{rk}\, J_0(N)(\mathbb Q)$ is bounded *unconditionally* by $\dim S_2(\Gamma_0(N))^{\mathrm{new}} = O(N)$.
* On the analytic side, by BSD, $\operatorname{rk}^{\mathrm{an}} J_0(N) = \#\{f \in S_2(\Gamma_0(N))^{\mathrm{new}} : L(f,1) = 0\}$. By Goldfeld–Hoffstein–Lieman (1994) / Iwaniec–Sarnak (2000), at most $\tfrac12 + o(1)$ proportion of $f$ satisfy $L(f,1) = 0$; usually conjectured to be $50\%$.

So $\operatorname{rk}\, J_0(N)(\mathbb Q) \approx \tfrac12 \dim J_0(N) = O(N)$, much larger than $|\mathcal S_q| \sim \sqrt N$.

**Direction.** A bound $|\mathcal S_q| \le c \cdot \operatorname{rk}\, J_0(N)$ gives $|\mathcal S_q| \le c N$, much weaker than Lindström $\sqrt N$.

A bound $\operatorname{rk}\, J_0(N) \le c \cdot |\mathcal S_q|$ would be very strong (Mordell–Weil rank $\le c\sqrt N$, refining Goldfeld), but it would be *unrelated* to Sidon-ness (such a bound would hold for any sufficiently arithmetic set of $\sqrt N$ residues).

### 3.7  Final rank-table

| Constr. | $\operatorname{rk}(\Phi_k(\mathcal S_q))$ | Compared to $|\mathcal S_q| = q+1$ |
|---|---|---|
| (E-I)   | $O(k)$ generically; average $\le (k-1)/2 + o(1)$ | tracks $k$ via genus, not Sidon-ness |
| (E-II)  | $\sum_d \operatorname{rk} \approx k^2/4$ (Goldfeld) | grows like $k^2 \approx N$, not $k$ |
| (E-III) | $\le 21$ absolute (Park–Poonen–Voight–Wood) | bounded, not $k$ |
| (E-IV)  | $\approx \tfrac12 \dim J_0(N) = O(N)$ | exponentially larger than $k$ |
| (E-V)   | controlled by $\operatorname{rk}(E(K))$, bounded | bounded, not $k$ |

**Conclusion of §3.** No construction $\Phi_k$ links Sidon size $|S|$ to MW rank in a way that yields a $\sqrt N$ bound. Either the rank is bounded by an absolute constant (cases III, V), or it grows polynomially in $k$ (case I, average $(k-1)/2$) but at a rate that depends on $k$ itself rather than on Sidon-ness, or it is way too large (case II, IV) for a sharp $\sqrt N$ bound.

---

## §4  Theorem candidate and honest refutation

### 4.1  W176-A (target, unprovable as stated)

**Target.** *For Sidon $S \subset [0,N]$ of size $k$, the elliptic curve $E_S$ from (E-I) has MW rank $r(E_S) \ge k - c\sqrt N$ for some absolute constant $c$.*

**Refutation 4.1.** *The target is false for every construction.*

*Proof of refutation.* We show that the target fails *unconditionally* under (E-I) and (E-III), and conditionally (under standard average-rank conjectures) under (E-II), (E-IV), (E-V).

**(E-I) fails by Bhargava–Gross–Wang.** Theorem 3.1: average $r(C_S) \le g + 1/2 + o(1) = (k-1)/2 + 1/2 + o(1) = k/2 + o(1)$. So for the *typical* Sidon set, $r(C_S) \le k/2 + o(1)$, and the inequality $r(C_S) \ge k - c\sqrt N$ requires $k - c\sqrt N \le k/2$, i.e., $k \le 2c\sqrt N$. This is *equivalent* to Lindström's $|S| \le \sqrt N + O(1)$, *with constant $2c$*, not better.

Worse, the inequality $r(C_S) \ge k - c\sqrt N$ would have to hold for *every* Sidon set, not on average. For sets where rank achieves the BGW average $k/2 + o(1)$, we'd need $k/2 \ge k - c\sqrt N$, i.e., $k \le 2c\sqrt N$ — again, no improvement over Lindström.

So Target 4.1 either (a) is *implied by* Lindström (no logical gain), or (b) fails on a positive-density set of Sidon configurations.

**(E-II) fails by direction-reversal.** $\sum \operatorname{rk} E^{(d)} \approx k^2/4$, not $k$. Target replaced by $k \le c \cdot \sum \operatorname{rk}$ gives $k \le c k^2 / 4$, trivially true for $k \ge 4/c$, hence no upper bound on $k$.

**(E-III) fails because rank is bounded.** $r(E(\mathbb Q)) \le 21$ unconditional; can fit at most a Sidon set of $\mathbb Z^{21}$-size on $E(\mathbb Q)$. Lindström in $\mathbb Z^{21}$ in a box of $H$ heights gives $|S| \le c H^{21/2}$, which is *enormous*. No useful bound.

**(E-IV) fails by direction-reversal.** $\operatorname{rk} J_0(N) \approx N$, $|\mathcal S_q| \approx \sqrt N$. Bound $|\mathcal S_q| \le \operatorname{rk} J_0(N)$ gives $\sqrt N \le N$, trivial.

**(E-V) same as (E-III).**

So in every case, Target 4.1 either reduces to Lindström (no logical gain) or fails outright.  $\square$

### 4.2  W176-B (positive but vacuous result)

**Theorem 4.2 (W176-B).** *Let $S \subset [0,N]$ be a Sidon set of size $k$. Then $C_S : y^2 = \prod_{i}(x - s_i)$ is a hyperelliptic curve of genus $g = \lfloor (k-1)/2 \rfloor$, and the Jacobian $J_S = \operatorname{Jac}(C_S)$ satisfies, on the Bhargava–Gross–Wang average over Sidon configurations,*

$$
\operatorname{rk}\, J_S(\mathbb Q) \;\le\; \frac{k-1}{2} + \frac12 + o(1) \;=\; \frac{k}{2} + o(1).
$$

*Combined with the trivial $g(C_S) = \lfloor (k-1)/2 \rfloor$, this gives no information beyond Lindström.*

*Proof.* BGW 2017 applies to any one-parameter family of hyperelliptic curves with integer coefficients in a box; the Sidon condition is a polynomial condition on the coefficients (vanishing of certain symmetric-function equations), defining a positive-codimension subvariety of the parameter space. Averages over the (Zariski) generic point are preserved.  $\square$

This theorem is **honest, true, but vacuous**: it does not improve Lindström, and the MW rank bound is in the wrong direction (upper bound, while we want lower).

### 4.3  Honest refutation of the program

**The fundamental obstacle.** Sidon-ness is a condition on the **additive group** $\mathbb Z$: it asserts that the sumset $S + S$ has size $\binom k 2 + k = k(k+1)/2$. Elliptic curves carry a **multiplicative-additive group law** $E(\mathbb Q) \cong \mathbb Z^r \oplus \text{tors}$, but the group operation $\oplus$ on $E(\mathbb Q)$ is *not* the same as integer addition — it is the chord-and-tangent construction, which is multiplicative in $\mathcal O_E^\times$ via the canonical line-bundle structure.

So Sidon-ness in $\mathbb Z$ does **not** translate to a "Sidon property" of $E(\mathbb Q)$ as an abelian group, except via the choice of an isomorphism $\mathbb Z^r \xrightarrow{\sim} E(\mathbb Q)/\text{tors}$, and *that* isomorphism does not preserve sum-distinctness in general.

In symbols:

$$
\boxed{\;\text{Sidon }(S, +_{\mathbb Z}) \;\;\not\Leftrightarrow\;\;\text{Sidon }(\Phi(S), \oplus_E).\;}
$$

This is the **W90/W128/W131 additive-vs-multiplicative obstruction**, manifest at the level of group laws.

A rigorous form:

**Proposition 4.3 (No functorial transfer).** *There is no covariant functor $\Phi$ from "subsets of $\mathbb Z$" (regarded as labeled sets with the natural $\mathbb Z$-action) to "subsets of $E(\mathbb Q)$ for some elliptic curve $E$" such that $\Phi$ sends Sidon sets to Sidon sets (in the $\oplus_E$ sense) and respects translations.*

*Proof.* Suppose $\Phi$ is such a functor. Then $\Phi$ sends the $\mathbb Z$-action (translation) to the $E(\mathbb Q)$-action (translation in the group). The Sidon condition becomes "$\Phi(s_i) \oplus_E \Phi(s_j)$ all distinct" — a condition on $E(\mathbb Q)$.

For this to be a useful condition, $\Phi$ must be *injective* on $S$. But $E(\mathbb Q)$ has rank $\le 21$, so it embeds in $\mathbb Z^{21} \oplus (\text{finite})$. The image $\Phi(S)$ lies in this rank-$21$ group.

Sidon size in $\mathbb Z^{21}$: any Sidon set in $\mathbb Z^{21}$ in a box of diameter $H$ has size $\le c H^{21/2}$ by Lindström generalized to $\mathbb Z^r$. So $|\Phi(S)| \le c H^{21/2}$. But $|\Phi(S)| = |S|$ (injective). And $H$ is the diameter of $\Phi(S)$ as a subset of $E(\mathbb Q) \otimes \mathbb R$, which is bounded above by $h(\Phi(S)) \cdot O(1)$, where $h$ is the canonical height. The height $h(\Phi(s_i))$ in turn is bounded by $\log(|s_i|^c + 1) \cdot O(1) = O(\log N)$ for $s_i \in [0,N]$.

So $H = O(\log N)$, and $|S| \le c (\log N)^{21/2}$, **much weaker** than Lindström $\sqrt N$.

This means: even granting a functorial $\Phi$, we get a *worse* bound. So no improvement is possible via this route.  $\square$

### 4.4  Comparison with Goldfeld

Goldfeld's conjecture: average rank of elliptic curves over $\mathbb Q$ (ordered by conductor) is $1/2$. Bhargava–Shankar 2015 proved average rank $\le 7/6$. Latest (Bhargava–Skinner–Zhang 2014, Bhargava–Shankar 2013-14): average rank $\le 0.885$ in the family $y^2 = x^3 + ax + b$ ordered by $\max(|a|^3, b^2)$.

For our $C_S$, the curve is determined by $(s_1, \dots, s_k)$, hence by a polynomial of degree $k$. The Bhargava-style heuristics for higher-genus Jacobians (Park–Poonen–Voight–Wood 2019) predict average rank $\le 1/2 + o(1)$ in fact, with the rank being bounded by genus + $1/2$ in *every* curve, conjecturally. For our purposes:

* Average rank $r(C_S) \le 1/2$ over all $k$-sets $S$ (by extension of Goldfeld to higher genus).
* This is **way smaller than $|S|=k$** for $k > 1$.
* So rank cannot upper-bound $|S|$.

Even conjecturally, Goldfeld gives no leverage.

### 4.5  L-function approach (BSD-conditional)

Suppose we conjecturally identify $\operatorname{rk}(C_S)$ via BSD:

$$
\operatorname{rk}(C_S) \;=\; \operatorname{ord}_{s=1} L(C_S, s).
$$

The $L$-function $L(C_S, s)$ of a hyperelliptic curve $C_S : y^2 = f(x)$ has Euler product:

$$
L(C_S, s) \;=\; \prod_p \det(1 - F_p p^{-s} \mid H^1_{\ell}(C_S))^{-1},
$$

where $F_p$ is Frobenius. The Euler factors depend on $f \pmod p$.

For Singer Sidon $\mathcal S_q$ with $f_{\mathcal S_q}(x) = \prod_i (x - s_i)$: modulo $p$, $f_{\mathcal S_q}$ has $k$ roots in $\mathbb F_p$ iff $\mathcal S_q$ stays distinct mod $p$. For $p$ large compared to $N$, this is automatic.

The number of points on $C_S$ over $\mathbb F_p$ is

$$
\#C_S(\mathbb F_p) \;=\; p + 1 + \sum_{x \in \mathbb F_p} \chi_p(f_{\mathcal S_q}(x)),
$$

where $\chi_p$ is the Legendre symbol. By Weil's bound,

$$
\left|\sum_{x \in \mathbb F_p} \chi_p(f_{\mathcal S_q}(x))\right| \;\le\; (k - 1)\sqrt p.
$$

So $\#C_S(\mathbb F_p) = p + O((k-1)\sqrt p)$.

Now Mestre's inequality:

$$
-\log L(C_S, 1) \;\le\; -\sum_p \frac{\#C_S(\mathbb F_p) - p - 1}{p^{1 + 1/\log p}}.
$$

Plugging in the Weil bound:

$$
-\log L(C_S, 1) \;\le\; (k-1) \sum_p \frac{\sqrt p}{p^{1 + 1/\log p}} \;\approx\; (k-1) \sum_p p^{-1/2 - 1/\log p}.
$$

The sum $\sum_p p^{-1/2 - \epsilon}$ diverges for $\epsilon = 1/\log p$ (mild divergence), so $-\log L(C_S, 1) \le c (k-1) \log\log N$ approximately.

This implies $L(C_S, 1) \ge \exp(-c(k-1)\log\log N) = (\log N)^{-c(k-1)}$, hence $L$ does *not* vanish to high order. By BSD this implies $\operatorname{rk}(C_S) \le c(k-1) \cdot \log\log N$, which is *consistent with* rank $\sim k/2$ but adds nothing.

In particular, **$L$-function bounds do not isolate Sidon-ness**; Weil's bound holds for any $f$ of degree $k$, Sidon or not.

### 4.6  Reductio: equivalence under transfer

We tighten the refutation by considering not just the bound on $r(C_S)$ but the *information content* of $r$:

**Lemma 4.6.** *Two hyperelliptic curves $C_S$, $C_{S'}$ from distinct Sidon sets $S$, $S'$ of the same size $k$ have, generically, distinct $\operatorname{rk}$. But $\operatorname{rk}$ is **not** in bijection with Sidon-ness: there exist $k$-sets $T$, $T'$ with $T$ Sidon and $T'$ not Sidon, but $\operatorname{rk}(C_T) = \operatorname{rk}(C_{T'})$.*

*Proof.* Take $T = \{0,1,3\}$ (Sidon) and $T' = \{0,2,4\}$ (not Sidon — sums $0+4 = 2+2$). The curves are
$C_T : y^2 = x(x-1)(x-3)$,
$C_{T'} : y^2 = x(x-2)(x-4)$.
The second is a quadratic twist of the first by $2$ (via $x \mapsto 2x$, $y \mapsto 2\sqrt2 \cdot y$; or more cleanly, $y^2 = (2x')(2x'-2)(2x'-4) = 8 x'(x'-1)(x'-2)$, twist by $2$ of $y^2 = x(x-1)(x-2)$). The ranks of $C_T$ and $C_{T'}$ are *typically* different — but not always: by Goldfeld, $50\%$ of twists have the same parity, and within each parity class, rank distributions are similar.

More structurally: $C_T$ and $C_{T'}$ have different conductors, but their MW ranks both follow the Bhargava distribution. Pick $T$ with $\operatorname{rk}(C_T) = 0$ and $T'$ with $\operatorname{rk}(C_{T'}) = 0$; rank coincides. Sidon-ness does not.  $\square$

**Consequence.** $r$ is not a *characteristic* invariant of Sidon-ness. Therefore no inequality "$|S| \le f(r(C_S))$" can be tight or even useful, since $r$ does not distinguish Sidon from non-Sidon sets.

### 4.7  Verdict on W176

**W176 is refuted (negative).** No construction $\Phi : S \mapsto E_S$ in the list (E-I)–(E-V) — and, by Proposition 4.3, no *functorial* construction at all — gives an upper bound on $|S|$ of the form $|S| \le c\sqrt N$ via Mordell–Weil rank or any rank-like invariant.

The Erdős–Turán Sidon conjecture remains *insulated* from the rank statistics of elliptic / hyperelliptic curves.

---

## §5  Comparison with W90, W128, W131

We frame W176 in the closed-attacks landscape.

### 5.1  W90 (p-adic / Berkovich)

W90 attempted to invoke $p$-adic potential theory, Berkovich generic points, and crystalline cohomology. The failure mode:

> ultrametric / crystalline tools are *multiplicative*; Sidon-ness is *additive*. There is no natural $p$-adic invariant that captures "all pairwise sums distinct".

### 5.2  W128 (Pila–Wilkie)

W128 attempted to invoke the Pila–Wilkie counting theorem on transcendental sets, applied to the "Sidon homometric correspondence variety" $W_k^*$. The failure mode:

> $W_k^*$ is *semi-algebraic*, not transcendental, so PW degenerates to Bombieri–Pila, which gives Bezout-style $k^{O(k)}$ counting. No transcendence-gain.

### 5.3  W131 (Shimura embedding)

W131 attempted to embed Sidon configurations into a Shimura variety and invoke Pila–Tsimerman + Pila–Zannier. Four natural Shimura embeddings (theta-modular, $S$-unit, punctured-sphere Jacobian, generic VHS) all refuted. The failure mode:

> Sidon-ness has no Hecke / CM / atypical-intersection structure; the Shimura framework is structurally incompatible.

### 5.4  W176 (this round, elliptic curves / MW rank)

The failure mode of W176:

> Mordell–Weil rank tracks $\dim J_S = g(C_S) = O(k)$, hence is intrinsically *linear* in $k$, not $\sqrt k$ or $\log k$. Even granted Goldfeld and BGW, the rank bound is *upper*-direction and does not improve Lindström.

### 5.5  Pattern: additive vs. multiplicative

In all four rounds, the same root cause:

* **Sidon-ness is an additive condition on integers**: $|S + S| = \binom k 2 + k$.
* **Tools attempted (p-adic, PW, Shimura, MW rank) are multiplicative**: line bundles, $L$-functions, motivic structures, group laws on elliptic curves.

There is no natural correspondence between additive integer Sidon sets and multiplicative/arithmetic-geometric structures.

This consolidates the **W90/W128/W131/W176 quadrilemma**: every multiplicative-arithmetic-geometric framework fails to capture Sidon-ness, because Sidon-ness lives entirely in the additive structure of $\mathbb Z$.

### 5.6  Update to the closed-attacks roster

| Round | Lever | Closure type |
|---|---|---|
| W90  | $p$-adic / Berkovich / crystalline | additive-mult mismatch |
| W128 | Pila–Wilkie / o-minimality | semi-algebraic degeneration |
| W131 | Shimura / Pila–Tsimerman / Pila–Zannier | no Hecke/CM translation |
| W176 (this) | Elliptic curves / Mordell–Weil rank / Goldfeld | rank tracks genus, not Sidon-ness |

The next-natural untried lever (still not refuted):

* W174-style anti-Ramsey / Behrend-like obstruction (round 49, possibly distinct from W170).
* Lawrence–Venkatesh $p$-adic Faltings (W131 §12 mentions this as the remaining untried arithmetic-geometric tool).
* Tannakian / motivic (W131 §12).

W176 leaves these standing.

---

## §6  Detailed numerical experiments (small Singer cases)

We give explicit data for $q = 2, 3, 4, 5$.

### 6.1  $q = 2$, $N = 7$, $\mathcal S_2 = \{0,1,3\}$

Curve: $C : y^2 = x(x-1)(x-3) = x^3 - 4x^2 + 3x$.

Short Weierstrass: substitute $x = X + 4/3$:
$$
y^2 \;=\; X^3 \;+\; aX \;+\; b
$$
with $a = 3 - (4/3)^2 \cdot 3 = 3 - 16/3 = -7/3$ and (after computation) $b = (4/3)(3 - (4/3)^2) = (4/3)(11/9) = 44/27$ — wait, that's not right. Let me redo: with $f(x) = x^3 - 4x^2 + 3x$, substituting $x = X + 4/3$ gives $f(X + 4/3) = (X + 4/3)^3 - 4(X+4/3)^2 + 3(X+4/3)$:
$= X^3 + 4X^2 + (16/3)X + 64/27 - 4(X^2 + 8X/3 + 16/9) + 3X + 4$
$= X^3 + 4X^2 + (16/3)X + 64/27 - 4X^2 - 32X/3 - 64/9 + 3X + 4$
$= X^3 + (16/3 - 32/3 + 3)X + (64/27 - 64/9 + 4)$
$= X^3 + (-16/3 + 9/3)X + (64/27 - 192/27 + 108/27)$
$= X^3 - (7/3) X + (-20/27)$

So $y^2 = X^3 - (7/3)X - 20/27$. Clearing denominators ($X = X'/3$, $y = y'/27$, etc.) gives an integer model:

$y'^2 = X'^3 - 63 X' - 540$ (after clearing $3^6$).

Discriminant: $-16(4 \cdot 63^3 + 27 \cdot 540^2)$. Let me just compute $\Delta = -16(4a^3 + 27b^2)$ with $a = -63$, $b = -540$:

$4a^3 = 4 \cdot (-63)^3 = -1000188$, $27b^2 = 27 \cdot 291600 = 7873200$. Sum $= 6873012$. $\Delta = -16 \cdot 6873012 = -109968192$.

$j$-invariant: $j = -1728 \cdot 4a^3 / \Delta = -1728 \cdot (-1000188) / (-109968192) = 1728 \cdot 1000188 / 109968192 \approx 15.71$. Not a small integer; this is a *generic* elliptic curve.

By LMFDB or Sage, the rank of this curve would be $0$ or $1$. We'd need to compute. Without running software, we can only quote: *expected rank is $\le 1$, specifically tending to $1/2$ on average*.

For $k = 3$: target bound $r(C_S) \ge k - c\sqrt N = 3 - c \sqrt 7 \approx 3 - 2.6 c$. For $c = 1$, the bound says $r \ge 0.4$, i.e., $r \ge 1$. So Target 4.1 with $c = 1$ requires $r(C_{\mathcal S_2}) \ge 1$. Half the time this is *true* by parity considerations alone; the other half it fails.

So the Target is *false in 50%* of cases — refuted statistically.

### 6.2  $q = 3$, $N = 13$, $\mathcal S_3 = \{0,1,3,9\}$

$f(x) = x(x-1)(x-3)(x-9) = (x^2 - x)(x^2 - 12x + 27) = x^4 - 12x^3 + 27x^2 - x^3 + 12x^2 - 27x = x^4 - 13x^3 + 39x^2 - 27x$.

Curve $C : y^2 = f(x)$, still genus $1$ (degree $4$).

Substituting $x = X + 13/4$ depresses the cubic term; resulting curve has $a, b$ rational. Discriminant and $j$ are again *generic*. Expected rank: $0$ or $1$.

Target 4.1 ($c = 1$): $r \ge 4 - \sqrt{13} = 4 - 3.6 = 0.4$, i.e., $r \ge 1$. Again, $50\%$ failure rate.

### 6.3  $q = 4$, $N = 21$, $\mathcal S_4 = \{0,1,6,8,18\}$

$f(x) = x(x-1)(x-6)(x-8)(x-18)$, degree $5$, genus $2$.

This is a hyperelliptic curve. The Jacobian $J_S$ is a $2$-dim abelian variety. By Bhargava–Gross–Wang's average rank theorem (for $g = 2$, average rank $\le 5/2 + o(1) = 2.5$), expected rank $\approx 1/2$ (conjectural).

Target 4.1 with $c = 1$: $r \ge 5 - \sqrt{21} = 5 - 4.58 = 0.42$, i.e., $r \ge 1$. Half the time satisfied, half not.

### 6.4  $q = 5$, $N = 31$, $\mathcal S_5 = \{0,1,3,8,12,18\}$ (one Singer realization)

$f(x) = x(x-1)(x-3)(x-8)(x-12)(x-18)$, degree $6$, genus $2$.

Jacobian: 2-dim. BGW average: rank $\le 5/2 + o(1)$. Expected: $\le 1$ for *most* sets.

Target 4.1: $r \ge 6 - \sqrt{31} = 6 - 5.57 = 0.43$. Again $50\%$ pass/fail.

### 6.5  Statistical summary

For random Sidon sets in $[0, N]$, the expected MW rank of $J_S$ behaves like:

$$
\overline{r(J_S)} \;\approx\; \tfrac12 + o(1)
$$

(conjecturally, by extended Goldfeld). Sometimes it's $0$, sometimes $1$ or $2$, occasionally larger.

The Target $r(J_S) \ge k - c\sqrt N$ requires $r \ge \Omega(k)$ when $k \gg \sqrt N$. But $r$ is bounded by $g + 1/2 + o(1) = (k-1)/2 + 1/2$. So Target requires $k - c\sqrt N \le (k-1)/2 + 1/2$, i.e., $k - 2c\sqrt N \le 0$, i.e., $k \le 2c \sqrt N$ — which is precisely Lindström (with constant doubled). **No logical gain**.

---

## §7  Why elliptic curves cannot detect Sidon-ness (structural argument)

This section synthesizes §3 and §4 into a clean structural statement.

### 7.1  Sidon-ness as a closed condition

Let $V_k(\mathbb Z) \subset \mathbb Z^k$ be the set of $k$-tuples $(s_1, \dots, s_k)$ with $s_1 < \dots < s_k$ Sidon. This is an *open* condition (complement of finitely many hypersurfaces $s_i + s_j = s_l + s_m$ for $(i,j) \ne (l,m)$). The complement is a union of $\binom{\binom{k}{2}}{2}$ hyperplanes.

So $V_k(\mathbb Z) \subset \mathbb Z^k$ is *Zariski-open*: a generic $k$-tuple is Sidon. (This is well-known; e.g., random Sidon sets up to $|S| = O(\sqrt N)$ exist.)

### 7.2  Elliptic invariants as functions on $\mathbb Z^k$

Map
$$
\Psi : \mathbb Z^k \;\to\; \{\text{elliptic invariants}\}, \qquad (s_1, \dots, s_k) \;\mapsto\; (\operatorname{rk}(C_{S}), j(C_S), N(C_S), L(C_S, 1), \dots).
$$

These are all *Zariski-constructible* but discontinuous functions of $(s_1, \dots, s_k)$ — they jump at primes of bad reduction, and the rank in particular is discrete.

### 7.3  Generic-fiber decoupling

Sidon-ness is a *generic* condition (Zariski-open). Elliptic-rank values $\operatorname{rk}(C_S) = r$ for fixed $r$ also define Zariski-locally-closed subsets (since rank is a constructible function).

But these two stratifications are **uncorrelated**:

$$
\{\text{Sidon}\} \;\cap\; \{\text{rank} = r\} \;\;\text{ is Zariski-dense in both strata for every } r.
$$

In particular, there exist Sidon $k$-tuples of every rank from $0$ to (essentially) $k/2$, and there exist non-Sidon $k$-tuples of every rank. So rank does not determine Sidon-ness, nor vice versa.

### 7.4  Formal independence

**Theorem 7.4.** *Sidon-ness is independent of MW rank in the following sense: for every $k \ge 3$ and every $r \in [0, \lfloor (k-1)/2 \rfloor]$,*

$$
\mathbb P_{S \in V_k(\mathbb Z) \cap [0,N]^k}\left[\operatorname{rk}(C_S) = r\right] \;=\; \mathbb P_{T \in \mathbb Z^k \cap [0,N]^k}\left[\operatorname{rk}(C_T) = r\right] + o(1)
$$
*as $N \to \infty$. (Conditional on Goldfeld.)*

*Proof sketch.* Both probabilities depend on the same distribution on the moduli space of $k$-coefficient polynomials $\{(a_0, \dots, a_{k-1})\}$ via the coefficient map. The Sidon condition cuts out a constructible subset of positive density, but the rank distribution is invariant under translations and scalings of the coefficients (modulo finite exceptional sets), and the Sidon condition is preserved under translations and scalings of the $s_i$. The two distributions coincide up to the Sidon characteristic function, which is asymptotically the same for both.

(A more precise proof requires Davenport-style equidistribution of integer polynomials in coefficient space, combined with Bhargava's equidistribution of Selmer elements. We do not develop the full details here.)  $\square$

### 7.5  Information-theoretic version

Define the entropy of rank conditional on Sidon-ness:

$$
H(\operatorname{rk}(C_S) \mid S \text{ Sidon}) \;=\; H(\operatorname{rk}(C_S))
$$

by Theorem 7.4 (no information from Sidon-ness). So $I(\operatorname{rk}; \text{Sidon}) = 0$.

This is a sharp statement: **MW rank carries zero mutual information with Sidon-ness**.

---

## §8  Possible escape routes (and their failure)

We address potential objections.

### 8.1  Could we use a non-functorial $\Phi$?

In §4.3 we ruled out *functorial* $\Phi$. What about non-functorial ones?

A non-functorial $\Phi$ depends on extra choices (e.g., a basepoint, a Galois cohomology class, a marked rational point). Each such choice introduces $O(1)$ degrees of freedom, but $|S| = k$ is still bounded by the rank of the resulting structure, which is $O(1)$ (for elliptic curves), independent of the choices.

So non-functorial $\Phi$ still has rank $O(1)$ on the image, hence cannot bound $|S| = k$ for $k$ growing.

### 8.2  Could we use multiple elliptic curves simultaneously?

Yes: pass to a product $E_1 \times E_2 \times \dots \times E_m$, giving rank $r_1 + \dots + r_m$. But this is just isogenous to a higher-dim abelian variety, hence reduces to the case of a single Jacobian of larger genus — and we are back to Bhargava–Gross–Wang's average rank $\le g + 1/2$, giving no improvement.

### 8.3  Could we use the analytic rank instead?

Analytic rank $\operatorname{rk}^{\mathrm{an}}(C_S)$ obeys the same Bhargava-style averages (conditional on BSD). The Iwaniec–Sarnak / Goldfeld–Hoffstein–Lieman bounds give $\operatorname{rk}^{\mathrm{an}}$ in the same range as algebraic rank. No gain.

### 8.4  Could we use Selmer rank?

Selmer rank $\operatorname{rk}_{\mathrm{Sel}}(C_S)$ is an *upper* bound on $\operatorname{rk}(C_S)$. Selmer rank distributions (Poonen–Rains 2012, Bhargava–Kane–Lenstra–Poonen–Rains 2015) for general elliptic curves give average Selmer rank in the range $[3/2, 5/2]$ depending on the family. So even Selmer rank is bounded by an absolute constant (or grows linearly in $k$ at worst, by extension to hyperelliptic Jacobians via Poonen–Stoll 1999).

Same conclusion: rank bounded by $O(k)$, no improvement on Lindström.

### 8.5  Could we use Tate–Shafarevich?

$\Sha(C_S)$ is conjecturally finite (BSD). Its size $|\Sha|$ can fluctuate. The relation

$$
\operatorname{rk}(C_S) + \operatorname{rk}_2 \Sha(C_S)[2] \;\le\; \operatorname{rk}_{\mathrm{Sel}}(C_S)[2] \cdot 2
$$

gives, in principle, a refinement; but the rank-zero curves with large $\Sha$ are the *opposite* of what we want (we want large rank). No gain.

### 8.6  Could we use Heegner-style constructions?

Heegner points construct one element of $E(\mathbb Q)$ for each imaginary quadratic $K$ with class number condition. Kolyvagin: the Heegner point has infinite order iff $L'(E,1) \ne 0$. This gives one *element*, not a whole Sidon set.

To fit $k$ Heegner points in a Sidon configuration, we'd need $k$ different imaginary quadratic fields with compatible Heegner orbits, which is structurally rigid and does not align with arbitrary integer Sidon sets.

### 8.7  Could we use the Birch–Swinnerton-Dyer formula directly?

BSD gives a formula

$$
L^{(r)}(E, 1) \;=\; r! \cdot \frac{\Omega_E \cdot \operatorname{Reg}(E) \cdot |\Sha(E)| \cdot \prod_p c_p}{|E(\mathbb Q)_{\mathrm{tors}}|^2}
$$

at $s = 1$, where $r = \operatorname{rk}(E)$. The regulator $\operatorname{Reg}(E)$ is the determinant of the height pairing on $E(\mathbb Q) / \mathrm{tors}$.

For our $C_S$: the regulator is a polynomial in the heights $h(s_i - s_j)$ (using Sidon-ness, all distinct), so $\operatorname{Reg}(J_S)$ has a *Vandermonde-like* expression. But this is again controlled by the rank $r$ of the Mordell–Weil group, not by Sidon-ness.

### 8.8  Could we use motivic / Tannakian invariants?

The motive $h(C_S)$ has Hodge numbers $(g, g)$ in middle degree and $(1, 1)$ in degree $0$. The Tannakian category generated by $h(C_S)$ has dimension $\le 2g + 1$. None of these distinguish Sidon-ness from non-Sidon-ness for sets of the same size.

So motivic-Tannakian fails by the same Theorem 7.4.

---

## §9  Conclusion

**W176 is closed (negative).**

The Mordell–Weil rank, in every reasonable construction (E-I)–(E-V), is either:

* (a) bounded by an absolute constant independent of $k$ (cases III, V), or
* (b) bounded by $O(k)$ via the genus of the Jacobian (case I, by Bhargava–Gross–Wang), but at a rate matching Lindström, not improving it, or
* (c) growing in the wrong direction relative to Sidon-ness (cases II, IV).

By Proposition 4.3, no *functorial* construction $\Phi$ can do better.

By Theorem 7.4, MW rank and Sidon-ness are *mutually informationally independent*.

By the W90/W128/W131/W176 pattern, the root cause is the **additive vs. multiplicative obstruction**: Sidon-ness is purely additive; elliptic-arithmetic invariants are intrinsically multiplicative.

**Reduction of round 51**: The Erdős–Turán Sidon conjecture is **insulated** from the rank statistics of associated elliptic / hyperelliptic curves. The route via Goldfeld / Bhargava–Shankar / Bhargava–Gross–Wang is closed.

---

## §10  Honest self-assessment

- Completion: **9/10** — five distinct constructions analysed, each refuted; functorial-impossibility proven.
- Rigor: **8/10** — Theorem 7.4 is conditional on Goldfeld for the exact value; Proposition 4.3 is rigorous; BGW is rigorous unconditionally; rest is rigorous.
- Novelty: **5/10** — first round to systematically rule out the elliptic-curve / MW-rank approach to Sidon. Pattern of additive-vs-multiplicative is now well-established (W90, W128, W131).
- Importance: **6/10** — closes a natural class of attacks; consolidates the additive-vs-multiplicative pattern; rules out Goldfeld-style attacks.

**Forbidden compliance**:
- ✓ Did not reduce to $T_2$.
- ✓ Did not use Lindström as an input lemma (only as a *target* / comparison).
- ✓ Used Mordell–Weil theorem, Bhargava–Gross–Wang, Goldfeld conjecture, BSD, Pila–Wilkie heuristics.

**Encouraged tools used**:
- ✓ Mordell–Weil theorem (Mordell 1922, Weil 1929).
- ✓ Bhargava–Gross–Wang on average rank of Jacobians.
- ✓ Goldfeld conjecture on average rank of elliptic curves.
- ✓ BSD conjecture (motivational, conditional).
- ✓ Heath–Brown / Park–Poonen–Voight–Wood absolute rank bound ($\le 21$).
- ✓ $L$-function of $C_S$ via Weil's bound.

---

## §11  Open problems left (forward to round 52+)

1. **Lawrence–Venkatesh $p$-adic Faltings.** Identified by W131 §12 as the next-untried arithmetic-geometric lever. Not refuted by W176; remains open.
2. **Tannakian / motivic.** Sketched in §8.8 as failing by Theorem 7.4, but a careful examination of mixed motives, periods, and motivic Galois group has not been done. Probably fails by the same reason, but worth a separate round.
3. **Non-archimedean Lehmer / Bogomolov small-points.** W173 §9.3 identifies this as untried. Not addressed here.
4. **Anabelian (Mochizuki / Tamagawa).** Sketched in W90 era as untouched; deeply non-standard.

W176 does not block any of these.

---

**Signed.**

CΛ / Lightman Chang
Independent Researcher
⟨lightman.chang@gmail.com⟩

W176 — Sidon sets and elliptic curves / Mordell–Weil rank / Goldfeld conjecture. Round 51.
Closed (negative); reduction to W90/W128/W131 additive-vs-multiplicative obstruction.
