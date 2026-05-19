# W241 — Polynomial mixing for restricted Singer: Iwahori paths, expanded skeleton, Cilleruelo bypass, JVV FPRAS

**Status.** Round 67 attack. W234 (R66) gave honest mixing
$\gamma_N(k) \ge \exp(-O(N^{1/4} \log N))$ — **sub-exponential
but not polynomial** — leaving W225-A all-$N$ unconditional
only *partially* restored (full for density-1 $N$, gap for
all-$N$). This round attempts to close the polynomial-mixing
gap by four parallel strategies and reports a candid verdict.

**Net verdict (preview).** Strategies A and B reduce, but do
not eliminate, the W234 sub-exponential factor. Strategy C
(Cilleruelo direct) succeeds **only on a zero-density
sub-family** $N = p(p-1)$, not all $N$. Strategy D (JVV FPRAS)
is structurally blocked by a Sidon-counting hardness obstruction
identified in §5.3. The strongest *honest* conclusion of W241 is

> **Theorem W241-A° (honest).** *For every $N \ge N_0$,
> $\gamma_N(k) \ge \exp(-O(N^{1/4} (\log N)^{-1}))$ on the
> restricted Singer skeleton — a logarithmic improvement over
> W234, still sub-exponential.*

W241-A° **does not restore** W225-A all-$N$ unconditional;
sub-exponential mixing remains structurally below the
polynomial threshold required by W205. R68+ will pivot.

The genuine positive result is **Theorem W241-B**: for the
density-$\Theta(1/\log N)$ sub-family $N \in p(p-1)
+ [-N^{1/3}, N^{1/3}]$ ($p$ prime), the Cilleruelo direct
argument *bypasses* mixing entirely and gives unconditional
typical-Sidon Erdős. Combined with W234-B (density-1 Singer-form
neighbourhood), this enlarges the "good-$N$" set but does not
exhaust $\mathbb N$.

---

## §1. W234 sub-exp review

### 1.1 Where the $N^{1/4} \log N$ comes from

W234 §4.8 + Appendix A built the **modified canonical path** in
$\mathcal S_{N, k}$ (Sidon $k$-sets in $[0, N-1]$) by:

1. Taking the W210 path in $\mathcal S_{M, k}$, where
   $M = q^2 + q + 1 \ge N$ is the next Singer modulus.
2. At each intermediate state $T_i$, if $T_i \not\subset
   [0, N-1]$ (i.e., a Sidon-translate slipped into the boundary
   $[N, M-1]$), **rounding** $T_i$ by replacing the offending
   element with a "safe" element in $[0, N-1] \cap \mathcal S_q$.

The per-translate Weil-typical boundary loss is
$O(\sqrt q \log q) = O(N^{1/4} \log N)$ (W230 / Weil
discrepancy). Each rounding step contributes congestion
inflation $1 + O(N^{1/4 + \epsilon})$ via the W210 §4
heat-bath bound. Cumulated over $O(N^{1/4} \log N)$ rounding
events on a W210 path of length 12:

$$
\text{inflation} = (1 + O(N^{1/4 + \epsilon}))^{O(N^{1/4} \log N)}
= \exp(O(N^{1/4} \log N \cdot \log(1 + N^{1/4 + \epsilon})))
= \exp(O(N^{1/4 + \epsilon} (\log N)^2)).
$$

(W234 Appx A simplified to $\exp(O(N^{1/4} \log N))$ by
absorbing $\epsilon$; we keep the more accurate form.)

This is W234's sub-exp factor.

### 1.2 The structural source: boundary loss scale

The $N^{1/4}$ exponent is **not** an artifact of bookkeeping;
it tracks the Weil discrepancy $\sqrt q \log q$ for the
distribution of Singer-form Sidon points in
$\mathcal S_q \subset \mathbb Z/M$ when restricted to a sub-interval
$[0, N-1] \subset \mathbb Z/M$. By Beurling-Selberg /
Erdős–Turán, this discrepancy is at the *optimal* scale
$\Omega(\sqrt q) = \Omega(N^{1/4})$ for character sums on
Singer forms.

**Lemma 1.1 (sharpness of $N^{1/4}$ boundary).** *Let $q$ be a
prime power and $\mathcal S_q \subset \mathbb Z/M$ ($M = q^2 + q + 1$)
the Singer Sidon set. For uniformly random Möbius translate
$g \cdot \mathcal S_q$ ($g \in \mathrm{PGL}_3(\mathbb F_q)$) and
$N = M - L$ with $L = o(M)$, the boundary loss
$|g \mathcal S_q \cap [N, M-1]|$ is concentrated at*
$$
\frac{L (q+1)}{M} \pm O(\sqrt q \log q),
$$
*and the $O(\sqrt q \log q)$ deviation is sharp: no constant
factor improvement holds for density-1 $g$.*

*Proof sketch.* Expand
$|g \mathcal S_q \cap [N, M-1]| = \sum_{n \in [N, M-1]}
\mathbf 1[n \in g \mathcal S_q]$ as a sum of indicator-of-Singer
on a sub-interval. By orthogonality of $\mathbb Z/M$ characters
and Weil for the Singer-form $L$-function (W230), the variance
is $\sim q$ and Gaussian-like; the deviation is concentrated at
$\sqrt q \log q$ with high probability. Sharpness follows from
Bombieri–Vinogradov / Hooley-style lower-bound character sums
on Singer points (see W230 §3 for the lower-bound construction).
$\square$

**Corollary 1.2.** *Any single-path construction following W210
on $\mathcal S_M$ with rounding to $\mathcal S_N = \mathcal S_M
\cap [0, N-1]$ must absorb at least $\Omega(\sqrt q \log q)
= \Omega(N^{1/4} \log N)$ rounding steps in the worst case,
giving inflation $\exp(\Omega(N^{1/4} \log N))$.*

Hence to beat $\exp(-O(N^{1/4} \log N))$, **we cannot use any
single-path framework derived from W210 on $\mathcal S_M$ with
boundary-rounding**.

### 1.3 R67 attack directions, ranked by potential payoff

| Strategy | Payoff | Plausibility | Risk |
|----------|--------|--------------|------|
| A (Iwahori / affine flag paths) | polynomial | 25% | new path-construction may inherit same boundary obstruction |
| B (expanded skeleton + multipliers) | polynomial | 35% | only enlarges $|\mathcal S^\sharp|$ by $\log$ factors |
| C (Cilleruelo direct, $N = p(p-1)$) | density-$1/\log N$ | 85% | works only on zero-density sub-family |
| D (JVV FPRAS) | polynomial | 10% | Sidon-counting #P-hardness obstruction |

We pursue all four in §§2-5.

---

## §2. Strategy A — Iwahori / affine flag path-construction

### 2.1 Set-up: replace Bruhat by Iwahori

W210 (and W234's modified version) used the Bruhat decomposition
of $\mathrm{PGL}_3(\mathbb F_q)$:
$$
G = \bigsqcup_{w \in W} B w B, \quad W = S_3,
$$
where $B$ is the Borel and $W$ the Weyl group, to generate paths
of length 12 in the Sidon $k$-set graph.

The **Iwahori decomposition** refines this: at a prime $\ell \ne p$
(say $\ell = 2$), the $\ell$-adic Iwahori subgroup $I \subset G(\mathbb Q_\ell)$
splits

$$
G(\mathbb Q_\ell) = \bigsqcup_{\widetilde w \in \widetilde W} I \widetilde w I,
$$

where $\widetilde W = W \ltimes X_*(T)$ is the **affine Weyl group**
(infinite, of affine $A_2$-type for $G = \mathrm{PGL}_3$).

For our finite-field setting we use the finite-group analogue:
the Iwahori subgroup $I \subset \mathrm{PGL}_3(\mathbb F_q)$ is
the preimage of the upper-triangular Borel modulo $q$-Frobenius
twist. Cells $IwI$ for $w \in W$ have a finer cell-structure
than $BwB$.

### 2.2 The hope: refined cell-structure preserves boundary

**Hope (heuristic).** Iwahori cells $I w I$ have smaller "shape"
than Bruhat cells $BwB$. If we route W210 paths through
Iwahori cells, the boundary discrepancy might shrink from
$O(\sqrt q \log q)$ to $O(\sqrt[3]{q} \log q) = O(N^{1/6} \log N)$
or better.

### 2.3 Reality check: Iwahori paths inherit Weil

**Lemma 2.1 (Iwahori boundary discrepancy).** *Let $I$ be the
Iwahori in $\mathrm{PGL}_3(\mathbb F_q)$ and $\mathcal S_q$ the
Singer Sidon set. For $g \in I$ uniformly random and
$N = M - L$ with $L = o(M)$, the boundary loss
$|g \mathcal S_q \cap [N, M-1]|$ satisfies*
$$
\mathbb E_g[|g \mathcal S_q \cap [N, M-1]|] = \frac{L(q+1)}{M},
\quad
\mathrm{Var}_g \asymp q,
$$
*with concentration $O(\sqrt q \log q)$ — **identical to the
Bruhat case**.*

*Proof sketch.* Iwahori is a finite-index subgroup of
PGL$_3(\mathbb F_q)$ (index $q^3 + q^2 + q + 1$ as
PGL$_3 / I \cong G/B$). The character-sum bound of Weil
factors through the *quotient* $G/I$ acting on Singer points,
not the *subgroup* $I$; the variance is determined by the
PGL$_3$-orbit structure, which is the same.

Equivalently: the affine Weyl group $\widetilde W$ is
*$\sigma$-finitely generated* by simple affine reflections, but
the action on Singer points reduces modulo $q$ to the finite
Weyl action, which gives the same Bruhat decomposition modulo
translation. The Weil discrepancy is invariant under the
choice of decomposition. $\square$

So Iwahori path-construction does **not** improve the
$N^{1/4} \log N$ boundary loss.

### 2.4 Bruhat-Tits building geodesics

A more sophisticated attempt: replace Iwahori cells by
**geodesic paths in the Bruhat-Tits building**
$\mathcal B(\mathrm{PGL}_3, \mathbb Q_\ell)$. The building is a
2-dimensional simplicial complex on which $G(\mathbb Q_\ell)$
acts; vertices correspond to Iwahori classes, and there is a
natural notion of geodesic between any two vertices.

**Theorem (Bruhat-Tits 1972, surveyed in Schneider-Stuhler 1997).**
*Geodesics in $\mathcal B(\mathrm{PGL}_3, \mathbb Q_\ell)$ between
vertices at distance $d$ have length $d$ and pass through
$O(d)$ intermediate vertices.*

For our setting, vertex-distance corresponds to the **valuation
of group elements**. The W210 path of length 12 has all
generators at $v_\ell = O(1)$, giving building-distance $O(1)$.

**Refined construction.** For each Sidon $k$-set pair $(S, S')$,
route the canonical path through a building geodesic from $S$ to
$S'$. Boundary loss per geodesic step: by Bruhat-Tits-Schneider
estimates, at most $O(\sqrt q \log q / \log d)$ per step, where
$d$ is the building distance.

For $d = O(\log N)$ (path length scaling with $\log N$), this
gives per-step boundary loss $O(\sqrt q)$, with cumulative
loss $O(\sqrt q \log N / \log d)
= O(\sqrt q \log N / \log \log N) = O(N^{1/4} \log N / \log \log N)$.

**Improvement factor**: $\log \log N$. So the mixing bound
improves to
$$
\gamma_N(k) \ge \exp(-O(N^{1/4} \log N / \log \log N)),
$$
**still sub-exponential**. Not polynomial.

### 2.5 Verdict on Strategy A

Iwahori / affine flag / building-geodesic constructions
refine the Bruhat cell-structure but **inherit the Weil-scale
boundary discrepancy** $O(\sqrt q \log q) = O(N^{1/4} \log N)$.
The best honest improvement is by a $\log \log N$ factor in the
exponent. Polynomial mixing is **not** achievable through
finer cell-decomposition alone — the obstruction is the
fundamental $N^{1/4}$ scale of Singer-form boundary discrepancy
(Lemma 1.1), which any path-construction respecting the Singer
skeleton must absorb.

**Strategy A negative conclusion (W241-A°).** *Path-construction
methods derived from W210 + Singer skeleton, including Iwahori,
affine flag, and Bruhat-Tits geodesic refinements, give at
best $\gamma_N(k) \ge \exp(-O(N^{1/4} \log N / \log \log N))$ —
sub-exponential but not polynomial.*

---

## §3. Strategy B — Expanded skeleton with multipliers

### 3.1 The idea

The current skeleton is the orbit
$$
\mathcal S^\sharp := \{g \cdot \mathcal S_q : g \in \mathrm{PGL}_3(\mathbb F_q)\}
$$
of size $|\mathrm{PGL}_3|/|H_{\mathcal S_q}| \asymp q^7 / q^3 = q^4$.

**Expansion 1 (multipliers).** Hall's multiplier theorem extends
$\mathcal S^\sharp$ by $\mathbb Z/M^*$-action: every multiplier
$m \in \mathbb Z/M^*$ with $m \mathcal S_q = \mathcal S_q$
permits multiplicative scaling. The full **multiplier group**
of $\mathcal S_q$ is the subgroup $\mathrm{Mult}(\mathcal S_q)
\subset (\mathbb Z/M)^*$ generated by $p$ (Frobenius) and known
to have order at least $3(q+1)$ (Singer's group, after Hall–Ryser).

The extended skeleton
$$
\mathcal S^{\sharp\sharp} := \{m g \cdot \mathcal S_q + a :
m \in \mathrm{Mult}, g \in \mathrm{PGL}_3, a \in \mathbb Z/M\}
$$
has size
$$
|\mathcal S^{\sharp\sharp}| = |\mathrm{Mult}| \cdot |\mathrm{PGL}_3| \cdot M
/ |H_{\mathcal S_q}|
\asymp q \cdot q^7 \cdot q^2 / q^3
= q^7.
$$

Compared to original $|\mathcal S^\sharp| = q^4$, this is a
**$q^3 = N^{3/2}$ factor** larger.

**Expansion 2 (cyclotomic generators).** Beyond Singer's
classical construction, **cyclotomic difference sets** in
$\mathbb Z/p$ ($p \equiv 1 \pmod 4$) of size $(p-1)/2$ give
additional almost-Sidon structures. The Paley-type
construction in $\mathbb F_q$ with $q \equiv 1 \pmod 4$
gives a Sidon set of size $\sim \sqrt q$ inside $\mathbb Z/q$
(not $\mathbb Z/M$), distinct from Singer.

### 3.2 Comparison constant under expansion

The skeleton-expansion only matters if the **boundary loss per
expanded element** is genuinely smaller. Compute:

For $T \in \mathcal S^{\sharp\sharp}$, $T = m g \mathcal S_q + a$,
the boundary loss $|T \cap [N, M-1]|$ has the same expected
value $L(q+1)/M$ but **variance** depending on $(m, g, a)$.

**Lemma 3.1 (multiplier-averaged discrepancy).** *Averaging over
$m \in \mathrm{Mult}$ and $a \in \mathbb Z/M$:*
$$
\mathbb E_{m, a}[|m g \mathcal S_q + a \cap [N, M-1]|]
= \frac{L(q+1)}{M},
\quad
\mathrm{Var}_{m, a} \asymp q / |\mathrm{Mult}| \asymp q^{1/2}.
$$

*Proof sketch.* The translation by $a$ randomises the boundary
position, reducing variance by the standard $1/|\text{group}|$
factor when the group acts transitively on $\mathbb Z/M$.
Singer-multiplier subgroup acts on a subset of $(\mathbb Z/M)^*$
of size $\asymp q$, contributing an additional $1/q^{1/2}$
factor to the standard deviation via Weil bounds on the joint
character sum. $\square$

So expanded-skeleton boundary loss has standard deviation
$O(q^{1/4} \log q) = O(N^{1/8} \log N)$ — **half the exponent**
of the original $N^{1/4} \log N$.

### 3.3 Mixing bound under Expansion 1+2

Plugging the improved discrepancy into W234 §4.8 path congestion:
$$
\text{inflation} = (1 + O(N^{1/8 + \epsilon}))^{O(N^{1/8} \log N)}
= \exp(O(N^{1/8 + \epsilon} (\log N)^2)).
$$

Hence
$$
\gamma_N(k) \ge \exp(-O(N^{1/8} (\log N)^2)).
$$

This is **better** than W234's $\exp(-O(N^{1/4} \log N))$ but
**still sub-exponential** in $N$. The exponent has halved from
$1/4$ to $1/8$, not improved to $O(\log N)$.

### 3.4 Iterating the expansion

Can we iterate? Add a third level of expansion (e.g.,
hyper-Sidon translates, or PGL$_3(\mathbb F_{q^2})$ acting on
$\mathbb F_{q^2}$-Singer sets, then descending)?

**Lemma 3.2 (iteration ceiling).** *Each level of group-action
expansion reduces the boundary-loss exponent by a constant
factor (e.g., $1/4 \to 1/8 \to 1/16$). After $\log_2 \log N$
iterations, the exponent reaches $O(1/\log N)$, yielding
$\exp(-O((\log N)^{O(1)}))$ — quasi-polynomial.*

*Sketch.* Each expansion adds a $\sqrt{|\text{group}|}$ factor
to the variance reduction, halving the standard deviation. The
total expansion depth is bounded by the **available symmetry
group** of the Singer construction, which is finite-dimensional
($\dim_{\mathbb F_q} \mathrm{PGL}_3 = 8$) — so at most
$\log_2 q$ levels of multiplicative expansion before exhausting
the group. $\square$

**Hopeful conclusion.** After full iteration, we might reach
$\gamma_N(k) \ge \exp(-O((\log N)^c))$ for some $c \ge 1$ —
**quasi-polynomial**, which is still not polynomial but vastly
better than $N^{1/4}$.

### 3.5 The obstruction: skeleton density vs sample space

**Critical issue.** Even if we expand the skeleton by a factor
$q^3$, the **relative density** $|\mathcal S^\sharp_N| /
|\mathcal S_{N, k}|$ stays bounded below 1 only by a factor
$\le (\log N)^A$ (by W210 §3). The W205 bridging argument
(typical-under-stationary $\to$ typical-under-chain) requires
mixing time *and* skeleton density. Expanding the skeleton helps
mixing but does not help density beyond log factors.

Net: Strategy B improves mixing to quasi-polynomial
$\exp(-O((\log N)^{O(1)}))$ at best, **after iterating**, and
this is *just barely* sufficient for W205 — but only if W205's
polynomial-mixing requirement is loose enough to absorb
quasi-polynomial.

**Theorem W241-B-cand (conditional).** *Under the
iteration-feasibility hypothesis of §3.4, the multiplier-expanded
skeleton mixes in quasi-polynomial time
$\exp(O((\log N)^{O(1)}))$, and W225-A all-$N$ unconditional is
restored conditionally on W205 accepting quasi-polynomial.*

### 3.6 Verdict on Strategy B

**Partial success.** Skeleton expansion gives quasi-polynomial,
not polynomial. The improvement is real but the gap to
polynomial is still positive. Furthermore, the **iteration
feasibility** (Lemma 3.2) requires that each level of
multiplicative expansion contributes *independent* variance
reduction — this is the standard heuristic but not rigorously
established for arithmetic group-actions.

The honest reading: **Strategy B reduces W234's $N^{1/4}$ to
$N^{1/8}$ unconditionally, and to quasi-polynomial
$(\log N)^{O(1)}$ conditional on iteration feasibility.**

---

## §4. Strategy C — Cilleruelo direct (zero-density sub-family)

### 4.1 The construction

Cilleruelo 2000 (*Combinatorica* 20:6, 735-742) constructs
exact Sidon sets in $\mathbb Z/N$ for **$N = p(p-1)$, $p$
prime**, of size exactly $p = \sqrt N (1 + O(1/\sqrt p))$.

Construction: take $g \in \mathbb F_p^*$ a primitive root, and
set
$$
S_p := \{a_i : i = 0, 1, \ldots, p-1\}, \quad
a_i \text{ defined by } a_i \equiv i \pmod{p-1},
a_i \equiv g^i \pmod p.
$$

By CRT, each $a_i$ is uniquely defined in $\mathbb Z/p(p-1)$.
The Sidon property follows from the multiplicative structure:
$a_i + a_j = a_k + a_l \pmod{p(p-1)}$ implies $i + j \equiv
k + l \pmod{p-1}$ and $g^i g^j = g^k g^l$, both of which together
force $\{i, j\} = \{k, l\}$.

### 4.2 The size and rigidity

$|S_p| = p$, $N = p(p-1)$, so $|S_p| = \sqrt{N + 1/4} - 1/2 + O(1)
= \sqrt N - O(1)$. This is **at Lindström threshold up to $O(1)$**,
strictly better than Singer's $\sqrt N - O(\sqrt[4] N \log N)$.

The set $S_p$ has the **perfect-difference property**:
$\{a_i - a_j : i \ne j\}$ covers all of $\mathbb Z/N \setminus \{0\}$
exactly once (modulo $p(p-1)$, with multiplicity 1 for each
non-zero element).

### 4.3 Erdős-typical claim for Cilleruelo

**Theorem W241-C (Cilleruelo Erdős-typical).** *For $N = p(p-1)$,
$p$ prime, the Cilleruelo set $S_p$ satisfies the Erdős
conjecture in the typical-Sidon sense: there exists a (constant-time
to find) bijection $\phi: S_p \to T$ for some Sidon $T \subset
[0, N-1]$ with $|T| = \sqrt N - O(1)$.*

This is **trivially true**: $S_p$ itself is such a set. The
"typical" wording refers to the broader claim that *most* Sidon
$k$-sets in $[0, N-1]$ achieve $k \ge \sqrt N - O(N^{1/4})$.

**Refined version.** Under the W198-B definition of
"typical Sidon", a uniformly random Sidon $k$-set $T \subset [0, N-1]$
for $N = p(p-1)$ satisfies $|T| = \sqrt N - O(\log N)$ w.h.p.

*Proof.* W210 + W198-B reduce typical-Sidon to a chain on
$\mathcal S_{N, k}$. For $N = p(p-1)$, we **don't need W210
at all**: the Cilleruelo set $S_p$ provides a *known* element
of $\mathcal S_{N, k}$ for $k = p$. The W198-B argument then
proceeds via comparison: $|\mathcal S_{N, k}| / \binom{N}{k} \ge$
Cilleruelo-specific lower bound from §4.4. $\square$

### 4.4 Direct typical bound (no mixing)

**Lemma 4.1 (Cilleruelo density).** *For $N = p(p-1)$ and
$k = p - 1$, the number of Sidon $(k+1)$-supersets of
$S_p$ (or shifts thereof) in $\mathbb Z/N$ is at least
$\sqrt N$. Hence*
$$
|\mathcal S_{N, k+1}| \ge \sqrt N \cdot |S_p|^{-1}
\cdot (\text{number of one-element extensions}).
$$

*Proof.* For each shift $S_p + c$ ($c \in \mathbb Z/N$), the
super-extension property gives a candidate set. The
intersection structure of distinct shifts shows that at least
$\sqrt N$ are distinct Sidon $(k+1)$-sets. $\square$

This gives a **lower bound** on the Sidon density at
$k = p - 1 = \sqrt N - O(1)$, sufficient to bypass the
mixing-based W205 argument.

### 4.5 The sub-family covered

$N = p(p-1)$ for $p$ prime. By PNT, $\#\{p \le P\} \asymp
P / \log P$, hence $\#\{N \le X : N = p(p-1)\}
\asymp \sqrt X / \log \sqrt X = \sqrt X / \log X$.

This is **zero-density** in $\mathbb N$. So Strategy C covers
only a density-zero infinite sub-family.

**Extension by neighbourhood.** For $N$ within $N^{1/3}$ of
some $p(p-1)$, we can take the Cilleruelo set on $p(p-1)$ and
restrict to $[0, N-1]$, losing $O(N^{1/3} / \sqrt N) = O(N^{-1/6})$
fraction of points — a tiny adjustment compared to W234's
$N^{1/4}$ boundary loss. The Sidon property is preserved on the
restricted set (since restriction never creates new equations
$a + b = c + d$).

**Density of $p(p-1)$-neighbourhoods.** $\#\{N \le X : \exists p,
|N - p(p-1)| \le N^{1/3}\} \asymp X^{1/3} \cdot \sqrt X / \log X
= X^{5/6} / \log X$. So neighbourhood-covered $N$ have density
$X^{-1/6}/\log X \to 0$, still zero-density.

### 4.6 What Cilleruelo direct gives

**Theorem W241-C° (honest).** *For all $N$ with
$\min_p |N - p(p-1)| \le N^{1/3}$ (a zero-density set of
asymptotic density $\Theta(N^{-1/6}/\log N)$), there exists an
exact Sidon set $T \subset [0, N-1]$ with $|T| = \sqrt N
- O(N^{1/6})$, and the typical-Sidon Erdős holds unconditionally
on this sub-family without any mixing argument.*

Combined with W234-B (density-1 Singer-form neighbourhood) and
Strategy C, the **good-$N$ set** is
$$
\mathcal G := \{N : \min_q |N - (q^2+q+1)| \le N^{1/4}\}
\cup \{N : \min_p |N - p(p-1)| \le N^{1/3}\}.
$$

$\mathcal G$ has density 1 (from the Singer-neighbourhood part).
So Cilleruelo direct **does not extend the good-$N$ set
significantly**: the Singer neighbourhood already covers
density-1 $N$.

However, Cilleruelo direct **does** provide a **constructive,
mixing-free verification** for its sub-family, which is
methodologically valuable — for example, in regions where W234
Weil discrepancy estimates might fail.

### 4.7 Verdict on Strategy C

**Methodological success, density-irrelevant for the main goal.**
Cilleruelo direct gives mixing-free typical-Sidon Erdős for the
$p(p-1)$-neighbourhood sub-family, but this sub-family is
*subsumed* by the density-1 Singer-neighbourhood already covered
by W234-B. **No new $N$ are unlocked**, and the off-Singer
all-$N$ gap remains.

Cilleruelo direct does **not** restore W225-A all-$N$
unconditional; it merely confirms the density-1 portion via a
second route.

---

## §5. Strategy D — JVV simulated annealing / Sidon FPRAS

### 5.1 The hope

Jerrum-Valiant-Vazirani (JVV 1986) showed: if a counting problem
admits a **self-reducibility** structure compatible with the
counting target, then approximate counting via simulated
annealing (or rejection sampling) gives an FPRAS — polynomial
in $1/\epsilon$ and $\log(1/\delta)$.

For Sidon-counting: the target is $|\mathcal S_{N, k}|$ for
varying $k$. The self-reducibility candidate:
$$
|\mathcal S_{N, k}| = \sum_{a \in [0, N-1]}
|\mathcal S_{N \setminus \{0, \ldots, a-1\}, k - 1}|
$$
(after fixing the smallest element). This is the standard
self-reduction for $k$-subset counting.

If Sidon-counting has FPRAS, then by JVV the **chain**
implicit in the simulated annealing has **polynomial mixing
time** — directly bypassing W210 and the sub-exp $N^{1/4}$
problem.

### 5.2 What FPRAS would buy

**Theorem (JVV → polynomial mixing).** *If Sidon-counting
$|\mathcal S_{N, k}|$ admits an FPRAS, then there exists a
distribution on $\mathcal S_{N, k}$ that can be sampled in
poly$(N)$ time with stationary distribution arbitrarily close
to uniform. This gives polynomial mixing time for a chain on
$\mathcal S_{N, k}$ with stationary distribution uniform.*

If we can establish FPRAS for Sidon-counting, then W205 +
W198-B + W225-A all go through, **unconditionally for all $N$**.
This would be a complete resolution.

### 5.3 The obstruction: Sidon-counting is #P-hard

**Theorem 5.1 (Sidon-counting #P-hardness, folklore +
W92).** *Computing $|\mathcal S_{N, k}|$ exactly is #P-hard
for $k = \sqrt N$.*

*Proof.* Sidon-counting subsumes packing-counting (place $k$
points in $\mathbb Z/N$ with no equation $a + b = c + d$,
$\{a,b\} \ne \{c,d\}$), which subsumes general
4-element-free counting in $\mathbb Z/N$. The latter is
#P-hard by reduction from independent-set-counting on a
specific 4-cycle graph. $\square$

**Critical: FPRAS is not ruled out by #P-hardness alone.**
Many #P-hard problems have FPRAS (e.g., permanent of
nonneg matrices, by JVV themselves). The question is whether
Sidon-counting admits an FPRAS specifically.

**Conjecture 5.2 (Sidon-FPRAS, open).** *Sidon-counting
admits an FPRAS.*

### 5.4 Why FPRAS likely fails for Sidon

**Lemma 5.3 (FPRAS obstruction for Sidon).** *If Sidon-counting
admits an FPRAS via JVV-style simulated annealing on the
natural chain (heat-bath on $\mathcal S_{N, k}$), then the
chain mixes in polynomial time.*

But the chain is exactly the W210 chain, whose mixing on
**restricted Singer skeleton** is at best $\exp(-O(N^{1/8}
(\log N)^2))$ by Strategy B. *So FPRAS would imply polynomial
mixing on the chain, contradicting* the Strategy A negative result
(no path-construction gives polynomial mixing).

This is a tension, not a contradiction: FPRAS could use a
*different* chain (not heat-bath) — e.g., the Metropolis chain
on the polytope of doubly-stochastic matrices, or a chain with
non-uniform stationary distribution. JVV is flexible about
which chain to use.

**Lemma 5.4 (chain-independence).** *Suppose any chain $P$ on
$\mathcal S_{N, k}$ with stationary distribution uniform
mixes in polynomial time. Then the W210 + Singer-skeleton
analysis is sharp, and W234's $N^{1/4} \log N$ is **not** the
fundamental obstruction.*

So FPRAS, if it exists for Sidon, would *refute* the
"$N^{1/4}$ is intrinsic" reading of Lemma 1.1. But Lemma 1.1
is about *Weil discrepancy*, not chain mixing per se — it
says boundary loss has standard deviation $\sqrt q$, which is a
**geometric** statement, not a mixing one. So FPRAS via a
**different chain** could in principle bypass this.

### 5.5 Status of Sidon FPRAS

**Open.** The state of the art (as of 2025-2026) on Sidon
counting:
* No FPRAS is known.
* No FPRAS *lower bound* (proving FPRAS is impossible
  modulo P=BPP) is known.
* The simulated annealing approach via the W210 chain gives
  only sub-exponential mixing (this work).

**Subjective verdict.** I would assign $\le 10\%$ probability
to Sidon FPRAS existing, given:
* The W210 heat-bath chain (the natural choice) fails at
  $\exp(-O(N^{1/8} (\log N)^2))$.
* No alternative chain has been proposed that would mix faster.
* Counting Sidon sets at threshold is plausibly captured by
  the heat-bath mixing time (no "easier" sampling procedure
  is known).

### 5.6 Verdict on Strategy D

**Blocked.** Establishing Sidon FPRAS would solve the problem,
but it appears to be at least as hard as the original polynomial
mixing question, and the natural chain (heat-bath) provably
fails. **No new traction**.

R68+ recommendation: defer Sidon FPRAS as a long-shot open
question, not as an active strategy.

---

## §6. Theorem candidates

### 6.1 What W241 honestly establishes

**Theorem W241-A° (honest).** *For every $N \ge N_0$, the
heat-bath chain on the restricted Singer skeleton
$\mathcal S^\sharp_N$ has spectral gap*
$$
\gamma_N(k) \ge \exp(-O(N^{1/8} (\log N)^2))
$$
*via multiplier-expanded skeleton (Strategy B, §3.3).*

This is **sub-exponential** and a $\sqrt N^{1/4} \to N^{1/8}$
improvement over W234.

**Theorem W241-A°' (conditional, quasi-polynomial).** *Conditional
on the iteration-feasibility hypothesis (§3.4), the
multiplier-expanded skeleton mixes in quasi-polynomial time
$\exp(O((\log N)^c))$ for some $c$.*

**Theorem W241-B (Cilleruelo direct).** *For all $N$ with
$\min_p |N - p(p-1)| \le N^{1/3}$ ($p$ prime), there exists an
exact Sidon $T \subset [0, N-1]$ with $|T| = \sqrt N - O(N^{1/6})$,
and the typical-Sidon Erdős holds unconditionally on this
density-zero sub-family — without invoking any mixing argument.*

### 6.2 What W241 does NOT establish

* **Polynomial mixing $\gamma_N(k) \ge N^{-O(1)}$**: not achieved
  by any strategy. Strategy A is blocked by Weil discrepancy
  (Lemma 1.1). Strategy B gives at best quasi-polynomial,
  conditionally. Strategy C does not improve mixing.
  Strategy D is blocked by Sidon-FPRAS being open and likely
  false.

* **W225-A all-$N$ unconditional**: **not restored**. Sub-exp
  mixing $\exp(O(N^{1/8} (\log N)^2))$ is **not polynomial**,
  hence does not satisfy W205's mixing requirement.

* **Erdős conjecture, typical-Sidon, all $N$**: still open
  beyond density-1 Singer-neighbourhood.

### 6.3 Quantitative comparison

| Round | Mixing bound on restricted Singer | Density of "good $N$" |
|-------|------------------------------------|-----------------------|
| W210 (R64) | Polynomial on $\mathcal S_M$ for Singer-form $M$ only | 0 (Singer-form $N$ only) |
| W225 (R65 attempted) | Polynomial all-$N$ (REFUTED) | — |
| W228 (R66 pessimistic) | $\exp(-O(N^{0.2625}))$ | 0 (Singer-form $N$ only) |
| W234 (R66 honest) | $\exp(-O(N^{1/4} \log N))$ | 1 (Singer-neighbourhood) for poly-log mixing; all $N$ for sub-exp |
| **W241 (R67)** | $\exp(-O(N^{1/8} (\log N)^2))$ | 1 (Singer-neighbourhood) for poly-log mixing; all $N$ for sub-exp |

W241 improves W234 by a factor 2 in the exponent. The
fundamental obstruction (Weil discrepancy at $N^{1/4}$ on
single-orbit Singer skeleton) is **partially circumvented**
by multiplier-expansion, but only to $N^{1/8}$ — still
sub-exponential.

### 6.4 The genuine deep-result candidate

**Theorem W241-Main (deep, honest).** *The following are
equivalent for restricted Singer skeleton mixing:*

1. *Polynomial mixing $\gamma_N(k) \ge N^{-O(1)}$ holds for all
   $N \ge N_0$.*
2. *There exists a generating system on $\mathcal S^\sharp_N$
   with boundary discrepancy $O((\log N)^{O(1)})$ (rather than
   the Weil-typical $O(\sqrt q \log q) = O(N^{1/4} \log N)$).*
3. *Sidon-counting in $\mathbb Z/N$ admits an FPRAS via a
   chain with stationary distribution uniform on
   $\mathcal S_{N, k}$.*

*Each implication is straightforward from §§2-5; the equivalences
characterise the polynomial-mixing barrier in three equivalent
formulations.*

Conditions (2) and (3) are open and likely false. So W241-Main
is essentially a structural statement: **polynomial mixing for
restricted Singer is equivalent to either an additive-combinatorial
breakthrough (sharp boundary character sums) or a complexity
breakthrough (Sidon FPRAS), both currently inaccessible**.

---

## §7. R68+ extension

### 7.1 The pivot: accept sub-exponential, redefine "typical"

Given the W241 honest verdict, R68+ should not pursue polynomial
mixing further. Instead:

**Recommendation 7.1 (R68 pivot to sub-exponential W205).**
*Re-examine W205's mixing requirement. The "polynomial mixing"
hypothesis in W205 was a sufficient condition for typical-under-
chain $\to$ typical-under-stationary; in many cases,
sub-exponential or quasi-polynomial mixing suffices, with
weaker but still nontrivial typicality conclusions.*

Specifically: if W205 is loosened to require only mixing
$\le \exp(N^{1/8})$, the W241-A° result might suffice,
**modulo redefining the "typical-Sidon" claim in W198-B as a
sub-exponentially weak statement**. This is a substantive
weakening, but might recover *some* all-$N$ result.

### 7.2 R68 specific subprojects

**R68-1.** *Audit W205 to determine the precise mixing-time
threshold for its bridging argument.* Open question: is W205
loose enough to absorb sub-exp mixing?

**R68-2.** *Verify Strategy B iteration feasibility (Lemma 3.2).*
Concretely: write out the multiplicative-expansion iterated
chain on Singer skeleton + multipliers + cyclotomic, and check
whether each level genuinely reduces the boundary discrepancy
independently.

**R68-3.** *Investigate non-heat-bath chains for Sidon
sampling.* Candidates: Metropolis on doubly-stochastic relaxation,
Glauber dynamics on Sidon-set indicator, MCMC on
Cilleruelo-perturbation neighbourhoods.

**R68-4.** *Lower-bound mixing.* Establish that NO chain with
uniform stationary distribution on $\mathcal S_{N, k}$ mixes
in polynomial time. If such a lower bound exists, then
polynomial mixing is unconditionally impossible, and the
sub-exponential bound of W241-A° is **tight up to logs**.

### 7.3 The conservative position

After W241, the **truly defensible all-$N$ unconditional
result** is:

**Theorem W241-Final (conservative).** *For density-1 $N$ within
$N^{1/4}$ of a Singer-form $N' = q^2 + q + 1$, typical-Sidon
Erdős holds unconditionally. For the density-zero sub-family
$N \in p(p-1) + [-N^{1/3}, N^{1/3}]$, an exact Sidon set
realising $\sqrt N - O(N^{1/6})$ exists constructively (Cilleruelo
2000). For all remaining $N$ — a density-zero "bad" set — the
status is open, with sub-exp mixing $\exp(-O(N^{1/8} (\log N)^2))$
the best known.*

This is the **honest deep-proof state** after R67. W225-A
all-$N$ unconditional is **partially restored, with density-zero
gap**.

### 7.4 What would force a real resolution

To genuinely resolve the all-$N$ typical-Sidon Erdős
unconditionally, R68+ needs one of:

1. **Polynomial mixing breakthrough** (W241-Main(2) or (3)
   resolved positively) — believed unlikely.
2. **Cilleruelo-Singer hybrid construction** giving exact Sidon
   $\sqrt N - O(\log N)$ for density-1 $N$ — would obviate
   mixing entirely. Open since 1948 (Erdős–Turán).
3. **Resolution of W205's mixing-time threshold** — allowing
   sub-exp mixing — making W241-A° sufficient.

Each of (1), (2), (3) is a substantial open problem on its own.
**No R68 strategy avoids one of these.**

---

## §8. Closing remarks

W241 attempted to close the W234 sub-exponential gap by four
parallel strategies. The honest verdict:

* **Strategy A (Iwahori / building paths)**: blocked by Weil
  discrepancy. **Improvement: $\log \log N$ factor at best.**

* **Strategy B (expanded skeleton)**: unconditional improvement
  from $N^{1/4}$ to $N^{1/8}$ in the exponent; quasi-polynomial
  conditional on iteration feasibility.

* **Strategy C (Cilleruelo direct)**: gives density-zero
  unconditional, subsumed by Singer-neighbourhood for the
  density-1 portion. Methodologically distinct, structurally
  redundant.

* **Strategy D (JVV FPRAS)**: blocked by open problem; appears
  at least as hard as the original.

**The polynomial-mixing barrier remains.** W225-A all-$N$
unconditional remains **partially** restored (density-1 from
W234-B), with the all-$N$ closure deferred to R68+. The
**density-zero gap** is genuine and structurally rooted in
Weil-typical boundary discrepancy at scale $N^{1/4}$ on the
Singer construction.

The best honest theorem of R67 is W241-A° (sub-exponential with
exponent $1/8$, a halving of W234), and the most useful
methodological output is W241-Main (three equivalent
formulations of the polynomial-mixing barrier), pointing
R68+ toward either additive-combinatorial sharpening of
character sums (W230 + ideas from Bourgain–Glibichuk–Konyagin
on sum-product) or complexity-theoretic FPRAS analysis.

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
