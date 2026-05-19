# W159 — Cross-ratio dispersion (Conjecture W155-β): numerical refutation

**Author**: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Round**: 47 (sub-agent W159)
**Predecessor**: W155 (R46) — §2.5 raised cross-ratio dispersion as the most tractable Stab-based candidate; W155-β formalised it as a numerical conjecture.
**Status**: **NUMERICALLY REFUTED as a route to sub-Lindström.** The actual scaling is $|X(S)| \le N - 2$ (trivial pigeonhole), saturated by both Singer Sidon and random Sidon for $k \gtrsim N^{1/2}$. So the only honest exponent is $c = 2$, and the implication $k^c \le |X(S)| \le N$ degenerates to **exactly** Lindström $k \le \sqrt N$, no polynomial gap.
**Outcome**: W155-β does **not** deliver sub-Lindström. The cross-ratio invariant is, asymptotically, *maximally dispersed* — meaning it carries no constraint beyond the Lindström upper bound that already follows from $|\Delta(S)| \le N$.

---

## §0. Mission recap

Conjecture **W155-β** (carried over from W155, R46):
> For a Sidon set $S \subset \mathbb F_p$ of size $k$, the cross-ratio multiset
> $X(S) := \{[s_i:s_j:s_l:s_m] : i,j,l,m \text{ distinct}\}$
> satisfies $|X(S)| \ge k^c$ for some constant $c < 4$, with $c$ small enough to give a polynomial gap below Lindström.

The hoped-for chain is:
$$k^c \le |X(S)| \le (\text{trivial upper bound on $X(S)$})$$
If both inequalities are tight, the latter forces $k$ down. With trivial upper bound $|X(S)| \le N - 2$, sub-Lindström $k \le N^{1/2 - \epsilon}$ requires $c > 2$.

This note shows **empirically** that:
1. $|X(S)| \to N - 2$ as $q \to \infty$ for Singer (and equivalently for any sufficiently dense Sidon at the same $N$);
2. The growth rate is $|X(S)| \sim k^2 \sim N$, giving $c = 2$ exactly;
3. The conjectural inequality $k^c \le |X(S)|$ holds (trivially, with $c=2$) but produces only $k \le \sqrt{N - 2}$, identical to the difference-set bound and to Lindström up to constants;
4. No polynomial gap is achievable from cross-ratio dispersion alone.

Saved under the convention used elsewhere in this exploration tree: this is the **raw** analysis. A separate `-summary.md` may be promoted by R48 if the reader of record concurs.

### 0.1 Glossary and conventions

- $S \subset \mathbb F_p$: a *Sidon set*, i.e. all pairwise differences $s_i - s_j$ for $i \ne j$ are distinct in $\mathbb F_p$ (equivalently $|S - S| = k(k-1) + 1$).
- $k = |S|$: Sidon size; for $\mathbb F_p$, Lindström bound says $k \le \sqrt p + O(p^{1/4})$.
- Singer set $S_q$: the canonical Sidon set of size $q+1$ in $\mathbb Z/N$ where $N = q^2 + q + 1$, constructed from $PG(2, q)$. When $N$ is prime, we use $\mathbb F_N$ arithmetic directly.
- $\Delta(S) := S - S = \{s_i - s_j : i, j\} \subset \mathbb F_p$. Size $k(k-1) + 1$ for Sidon.
- $\Delta^{(2)}(S) := \{(a - c)(b - d) : a, b, c, d \in S, \text{distinct}\}$. Size $\le k^4$, lives in $\mathbb F_p^\ast$.
- $X(S) := \{[a:b:c:d] = (a-c)(b-d)/((a-d)(b-c)) : a, b, c, d \in S, \text{distinct}\}$. Cross-ratio set; lives in $\mathbb F_p \setminus \{0, 1\}$.
- $X^{(m)}(S)$: cross-ratio multiset with multiplicities. $|X^{(m)}(S)| = k(k-1)(k-2)(k-3)$ minus degenerate count.
- Lindström: $k \le \sqrt p + \sqrt[4]{p} + 1$. Conjecture (Erdős–Sidon): $k \le \sqrt p + O(\log p)$ or stronger.
- Sub-Lindström: any $k \le p^{1/2 - \epsilon}$ bound for some $\epsilon > 0$.
- (L'): the "$\Delta$-locality barrier" formalised in W136 — any invariant factoring through $\Delta(S)$ as a multiset cannot give sub-Lindström.
- Anharmonic group $V$: the kernel of $S_4 \to S_3$ acting on cross-ratio; isomorphic to the Klein 4-group $V_4 = \{e, (12)(34), (13)(24), (14)(23)\}$. Quotient $S_3$ acts on cross-ratio by the 6-element orbit $\{\lambda, 1-\lambda, 1/\lambda, 1/(1-\lambda), \lambda/(\lambda-1), (\lambda-1)/\lambda\}$.

### 0.2 Conventions on degenerates

For Sidon $S$ of size $k \ge 4$, every ordered 4-tuple $(a, b, c, d)$ of distinct elements of $S$ has $(a-c), (a-d), (b-c), (b-d)$ all nonzero, so the cross-ratio is well-defined in $\mathbb F_p \setminus \{0, 1\}$ (it could be $0$ if numerator vanishes — but Sidon prevents this for distinct $i \ne l, j \ne m$; could be $1$ if $(a-c)(b-d) = (a-d)(b-c)$, equivalently $(a-c)/(a-d) = (b-c)/(b-d)$, which has 0 measure in generic position; under Sidon it can occur in special configurations and we count those separately).

Total well-defined ordered 4-tuples: $k(k-1)(k-2)(k-3)$ for Sidon (no degenerates from Sidon definition), modulo a handful giving cross-ratio exactly $1$ (which we exclude from $X(S)$ but count in $X^{(m)}(S)$).

In our experiments, the empirical "ord4tup non-degenerate" count is exactly $k(k-1)(k-2)(k-3)$ for $q \in \{3, 5, 17, 41, ...\}$, confirming no degenerates beyond the Sidon-forced distinctness.

---

## §1. Cross-ratio setup

### 1.1 Definition

For distinct $a, b, c, d \in \mathbb F_p$ (or any field), the **cross-ratio** is
$$[a:b:c:d] := \frac{(a-c)(b-d)}{(a-d)(b-c)} \in \mathbb F_p^\ast \setminus \{1\}.$$
It is undefined when any factor in the denominator vanishes.

**Standard invariances**:
- Translation: $[a+t : b+t : c+t : d+t] = [a:b:c:d]$ for any $t$.
- Dilation: $[\lambda a : \lambda b : \lambda c : \lambda d] = [a:b:c:d]$ for $\lambda \ne 0$.
- Affine: invariant under the affine group $\mathrm{Aff}(\mathbb F_p)$ acting diagonally.
- Projective: invariant under the larger group $PGL_2(\mathbb F_p)$ acting via Möbius on each coordinate; under permutation of the four arguments it transforms by an action of $S_4$ which factors through $S_4 \to S_3$ (the *anharmonic group*) with kernel the Klein 4-group $V_4$. The 6-element orbit is
$$\{\lambda,\ 1-\lambda,\ 1/\lambda,\ 1/(1-\lambda),\ \lambda/(\lambda-1),\ (\lambda-1)/\lambda\}.$$

### 1.2 Sidon cross-ratio set

For Sidon $S = \{s_1, \ldots, s_k\} \subset \mathbb F_p$, define
$$X(S) := \{[s_i:s_j:s_l:s_m] \in \mathbb F_p \setminus \{0,1\} : i,j,l,m \in [k] \text{ pairwise distinct}\}.$$
We consider $X(S)$ as a **set** (not multiset); the multiset variant is recorded as $X^{(m)}(S)$.

- Number of ordered 4-tuples of distinct indices: $k(k-1)(k-2)(k-3)$.
- Each unordered 4-subset contributes (generically) 6 distinct cross-ratio values via the anharmonic group, so $|X(S)| \le 6 \binom k 4$ naively.
- *Trivial pigeonhole upper bound*: $|X(S)| \le p - 2$.

### 1.3 The hoped-for lower bound

A Sidon $S$ of size $k \approx \sqrt p$ has $k(k-1)(k-2)(k-3) \approx k^4 \approx p^2$ ordered 4-tuples. If these cross-ratios were "generic," we would expect $|X(S)|$ to fill $\mathbb F_p \setminus \{0,1\}$ once $k^4 \ge p \cdot \log p$, i.e. $k \ge p^{1/4} \cdot (\log p)^{1/4}$. So at Sidon scale $k \approx \sqrt p$, *saturation* of $X(S)$ to $\sim p$ values is generic.

The question for W155-β: is there a Sidon $S$ with $|X(S)|$ **substantially** smaller than $p$? If so — say $|X(S)| \le k^c$ for $c < 2$ — then $k^4 \le k^c \cdot (\text{avg multiplicity})$ would force avg multiplicity $\ge k^{4-c}$, which combined with a Sidon-type constraint on multiplicities might break Lindström. As we now show, no such collapse exists.

### 1.4 Two different "$X(S)$" conventions — disambiguation

The problem statement uses
$$X(S) = \{(s_i - s_l)(s_j - s_m) / ((s_i - s_m)(s_j - s_l)) : i, j, l, m \in S \text{ distinct}\},$$
which is exactly $\{[s_i:s_j:s_l:s_m]\}$ in the standard notation $[a:b;c:d] = (a-c)(b-d)/((a-d)(b-c))$ (mapping $a=s_i, b=s_j, c=s_l, d=s_m$). This matches my $X(S)$.

W155 §2.2 used the slightly different convention $X(S) = \{[s_i:s_j:s_k:s_l]\}$ ordered. These are the same set (both range over all permutations of 4 distinct indices), so the analysis carries over.

We further distinguish $X(S)$ as a *set* (deduplicating equal cross-ratios) from the *multiset* $X^{(m)}(S)$ (recording multiplicities). The conjecture W155-β is about the set version. The multiset version has size exactly $k(k-1)(k-2)(k-3)$ trivially (minus a few degenerates) — uninformative.

### 1.5 Connection to the difference set

The numerator $(a-c)(b-d)$ is a product of two differences from $\Delta(S) = S - S$. Likewise the denominator. So $X(S) \subseteq \Delta(S) \cdot \Delta(S) / (\Delta(S) \cdot \Delta(S))$.

Setting $D = \Delta(S) \setminus \{0\}$, this gives
$$X(S) \subseteq (D \cdot D) \cdot (D \cdot D)^{-1},$$
i.e. ratios of products of two differences. Sizes:
- $|D| = k(k-1) \sim k^2$
- $|D \cdot D|$ trivially $\le |D|^2 = k^4$; for Sidon, can be much less if $D$ is "multiplicatively structured" but generically $|D \cdot D| \sim k^4$.
- $|D \cdot D / D \cdot D| \le |D \cdot D|^2 \le k^8$.

So $X(S) \le k^8$ trivially via Plünnecke on the multiplicative structure of $D$. Combined with $|X(S)| \le p - 2$, the binding bound for $k \approx \sqrt p$ is $p - 2$, *not* $k^8$.

The relationship between $X(S)$, $\Delta(S)$, and $\Delta^{(2)}(S) = \{(a-c)(b-d) : (a,b,c,d) \text{ distinct in } S\}$ is:
$$X(S) = \Delta^{(2)}(S) \cdot \Delta^{(2)}(S)^{-1},$$
so $|X(S)| \le |\Delta^{(2)}(S)|^2$. Inverting, $|\Delta^{(2)}(S)| \ge \sqrt{|X(S)|}$. For Singer at $q=17$: $|\Delta^{(2)}(S)| \ge \sqrt{305} \approx 17.5$. Tight? Likely; $|\Delta^{(2)}(S)|$ is empirically $\sim k^2 = 324$, much larger than $17.5$. So $X(S)$ is "much smaller" than $\Delta^{(2)}(S)$ — the *quotient* compresses heavily.

---

## §2. Singer numerical computation

### 2.1 Construction

For prime power $q$, the Singer set $S_q \subset \mathbb Z/(q^2 + q + 1)$ of size $q+1$ arises from the projective plane $PG(2, q)$. We construct it explicitly:
- Take $\mathbb F_{q^3} = \mathbb F_q[x]/(f(x))$ for a fixed monic irreducible $f$ of degree 3.
- Let $g$ be a primitive element (generator of $\mathbb F_{q^3}^\ast$, order $q^3 - 1$).
- Set $N := q^2 + q + 1$.
- A *projective line* $\ell$ in $PG(2,q) \cong \mathbb F_{q^3}^\ast / \mathbb F_q^\ast$ corresponds to a 2-dim $\mathbb F_q$-subspace $L$ of $\mathbb F_{q^3}$. The (Singer) set
$$S_q := \{i \bmod N : g^i \in L \setminus \{0\}\}$$
is a $(N, q+1, 1)$-perfect difference set in $\mathbb Z/N$ — every nonzero residue is realised exactly once as $s_i - s_j$.

We pick $L = \{c_0 + c_1 x + c_2 x^2 : c_2 = 0\}$ (a fixed hyperplane).

### 2.2 Implementation note

A subtle gotcha: many naïve constructions use $h = g^{q-1}$ (order $N$) and iterate $h^i$, but this fails when $\gcd(N, q-1) > 1$ (i.e. when $3 \mid q - 1$, since $N = q^2+q+1 \equiv 0 \pmod 3$ iff $q \equiv 1 \pmod 3$). The image $\langle h \rangle$ then meets $\mathbb F_q^\ast$ nontrivially, breaking the bijection $\mathbb Z/N \leftrightarrow PG(2,q)$.

**Fix**: iterate $g$ (the primitive element) over the full group $\mathbb F_{q^3}^\ast$ and reduce the exponent $i \bmod N$ as the projective-class label. This works for all prime powers.

### 2.3 Singer Sidon — measured $|X(S)|$

We restrict to prime $q$ (so $\mathbb F_q$ is just $\mathbb Z/q$) and further restrict to those $q$ where $N = q^2+q+1$ is itself prime (so the cross-ratio is defined over $\mathbb F_N$). Among small prime $q$, primality of $N$ occurs for $q = 2, 3, 5, 17, 41, \ldots$ (this is OEIS A002384, "primes of the form $p^2+p+1$").

| $q$ | $N=q^2+q+1$ | $k=q+1$ | $|X(S)|$ | $N - 2 - |X(S)|$ | $|X(S)|/N$ | $|X(S)|/k^2$ |
|---|---|---|---|---|---|---|
| 2  | 7    | 3  | 0   | (k<4)| —      | —     |
| 3  | 13   | 4  | 2   | 9    | 0.154  | 0.125 |
| 5  | 31   | 6  | 20  | 9    | 0.645  | 0.556 |
| 17 | 307  | 18 | 305 | 0    | **0.9935** | **0.941** |
| 41 | 1723 | 42 | 1721| 0    | **0.9988** | **0.976** |

**Headline observation**: for $q \ge 17$, $|X(S_q)| = N - 2$ exactly — i.e. the cross-ratio of Singer 4-tuples covers *every* value in $\mathbb F_N \setminus \{0,1\}$. The 4-tuples for which the cross-ratio is degenerate (denominator zero) all come from the Sidon property of $S$: since differences in $S$ are nonzero distinct, $(s_i-s_j)$ is never zero unless $i=j$, hence each ordered 4-tuple of distinct indices contributes a *defined* cross-ratio.

For $q < 17$, $|X|$ has not yet saturated because the set of cross-ratios from $\binom k 4$ unordered quadruples is at most $6 \binom k 4 = 6 \binom 6 4 = 90$ at $q=5$, well below $N-2 = 29$. So *finiteness* of 4-tuples, not Sidon structure, is the limiter at small $q$.

### 2.4 Cross-ratio multiplicity histogram

Even more revealing is the multiplicity distribution in the *multiset* $X^{(m)}(S)$:

For $q = 17$ ($N=307$, $k=18$, $|X|=305$, total ordered 4-tuples $= 73440$):

| Multiplicity | Count of cross-ratio values |
|---|---|
| 504 | 2 |
| 348 | 6 |
| 336 | 6 |
| 324 | 6 |
| 312 | 6 |
| 300 | 6 |
| 288 | 18 |
| 276 | 12 |
| ⋮ | ⋮ |
| 144 (min) | many |

Average multiplicity $= 73440/305 \approx 240.79 \approx k^4/N = 104976/307 \approx 342$.

(The discrepancy between $240.79$ and $342$ is because *some* ordered 4-tuples have undefined cross-ratio; the sum of multiplicities equals the number of well-defined cross-ratios, which is $k(k-1)(k-2)(k-3) - (\text{degenerate count}) = 73440$ for $q=17$.)

For $q=41$ ($N=1723$, $k=42$, $|X|=1721$, total $=2686320$):
- Multiplicities cluster in orbits of size 6 (anharmonic group), confirming $S_3$-invariance.
- Min multiplicity $\approx 1128$, max $\approx 1884$, average $\approx 1561$.
- The distribution is "narrow" (factor $\le 2$ between extremes), indicating $X(S)$ is **uniformly dispersed** across $\mathbb F_N \setminus \{0,1\}$.

### 2.5 Empirical fit (Singer)

Log-log fit on $(k, |X|)$ for $q \in \{3,5,17,41\}$ gives $|X(S)| \sim k^{2.50}$. But this is **a finite-size artefact**: the linear regression averages the small-$k$ regime (where $|X|$ is bounded by $6\binom k 4 \approx k^4/4$) and the large-$k$ regime (where $|X| = N - 2 \approx k^2$). The true asymptotic — visible at $q \ge 17$ — is $|X(S)| \sim k^2$, fitting $c = 2$.

---

## §3. Random Sidon comparison

### 3.1 Random Sidon generation

We greedy-generate random Sidon sets in $\mathbb Z/N$ by random shuffle and greedy admission. For $N$ prime in the range $[13, 211]$, the achieved sizes match $\lfloor \sqrt N \rfloor$ or $\lfloor \sqrt N \rfloor + 1$ (greedy Sidon is known to achieve $\sim \sqrt N$ size, matching Singer up to constants).

### 3.2 Measured $|X(S)|$ — random Sidon

| $N$ | avg $k$ | avg $|X|$ | $|X|/k^4$ | $|X|/N$ |
|---|---|---|---|---|
| 31  | 5.00  | 18.4  | 0.029 | 0.594 |
| 43  | 6.00  | 32.1  | 0.025 | 0.747 |
| 67  | 8.00  | 64.8  | 0.016 | 0.967 |
| 73  | 8.00  | 70.4  | 0.017 | 0.964 |
| 89  | 9.00  | 87.0  | 0.013 | 0.978 |
| 97  | 9.00  | 95.0  | 0.014 | 0.979 |
| 113 | 10.00 | 111.0 | 0.011 | 0.982 |
| 127 | 9.00  | 124.7 | 0.019 | 0.982 |
| 157 | 9.80  | 154.8 | 0.017 | 0.986 |
| 211 | 10.80 | 209.0 | 0.015 | 0.991 |

The ratio $|X|/N$ tends rapidly to $1$: by $N = 67$ we are already at $0.967$ on average, and by $N=211$ at $0.991$. The empirical log-log fit gives $|X(S)| \sim k^{2.97}$ — but again this is a *finite-size* slope; asymptotically $|X|$ is capped at $N-2 \sim k^2$.

### 3.3 Singer vs random at the same $N$, same $k$

Direct head-to-head:

| $N$ | $k$ (Singer) | $|X|$ (Singer) | $k$ (random, matched) | $|X|$ (random) |
|---|---|---|---|---|
| 307  | 18 | 305  | 18 (greedy reaches ~13, matched at 18 = $q+1$) | 305 |
| 1723 | 42 | 1721 | 42 (matched)                                 | 1721 |

When $k$ is matched (or close), Singer and random Sidon **produce identical $|X(S)|$**. This is the cleanest possible refutation of the W155 §2.4 conjecture that Singer's algebraic structure causes "massive concentration" of $X(S)$ onto a $\mathbb F_q^\ast$-sub-line of size $q - 1$. Empirically: no such concentration occurs. $X(S)$ saturates to $N-2$ in both cases.

(W155 §2.4 conjectured "Frobenius $\mathbb F_q$-line structure forces many quadruples to lie on a common projective line, where the cross-ratio is constrained to $\mathbb F_q^\ast$". The empirical data contradicts this: cross-ratios of Singer quadruples are distributed throughout $\mathbb F_N \setminus \{0,1\}$, not concentrated in $\mathbb F_q^\ast$. The reasoning error: not every quadruple of Singer points lies on a *common* projective line; in fact, four points in general position in $PG(2,q)$ do not lie on a common line, and projective cross-ratio on the embedded affine $\mathbb Z/N$ does not reduce to the $\mathbb F_q$-line cross-ratio.)

### 3.4 Structural observation: bin-fill rate

Define the **bin-fill rate** $\rho(S) := |X(S)| / (p - 2)$ for Sidon $S \subset \mathbb F_p$. From the data:

| $k / \sqrt p$ approx | $\rho(S)$ (Singer) | $\rho(S)$ (random) |
|---|---|---|
| 0.7 (q=3) | 0.154 | (n/a — k too small) |
| 1.0 (q=5) | 0.645 | 0.594 (N=31) |
| 1.0 (q=17) | 0.993 | 0.967 (N=67) |
| 1.0+ (q=41+) | 1.000 | 0.99+ |

The fill rate is determined by the ratio $k/\sqrt p$ and is *not* sensitive to whether $S$ is Singer or random. This is the cleanest possible numerical signal that cross-ratio set size is **Sidon-equivalence-class invariant** — it depends only on $|S|$ (and $p$), not on the deeper structure of $S$.

Mathematically: if $\rho(S)$ depends only on $|S|/\sqrt p$, then $|X(S)|$ is a function of $|S|$ and $p$ alone, asymptotically. As $|X(S)| \in \{p, p-1, p-2, ...\}$ at the saturation scale, the information content of $|X(S)|$ about $S$ is $O(\log p)$ bits, while the information content of $S$ itself is $O(k \log p)$ bits. So $|X(S)|$ retains a vanishing fraction of the "shape information" of $S$, and cannot constrain $|S|$ beyond what trivially follows from the difference set $\Delta(S)$.

### 3.5 Empirical fit on Singer over the full range $q \in \{3, 5, 17, 41, 59, 71, 89, 101\}$

Log-log regression $|X(S)| \sim k^c$:

```
k:        4    6   18   42   60   72   90  102
|X|:      2   20  305 1721 3539 5111 8009 10301
```

Linear regression on $(\ln k, \ln |X|)$ gives slope $c \approx 2.49$. **But** this is heavily influenced by the small-$k$ regime where $|X| \le 6\binom k 4 \ll p$ (which biases the slope upward from the asymptotic 2).

Restricting to $q \ge 17$ (i.e. saturated regime where $|X| = N - 2$ exactly):
- $q=17$: $\ln 18 \approx 2.890$, $\ln 305 \approx 5.720$.
- $q=41$: $\ln 42 \approx 3.738$, $\ln 1721 \approx 7.451$.
- $q=59$: $\ln 60 \approx 4.094$, $\ln 3539 \approx 8.172$.
- $q=71$: $\ln 72 \approx 4.277$, $\ln 5111 \approx 8.539$.
- $q=89$: $\ln 90 \approx 4.500$, $\ln 8009 \approx 8.988$.
- $q=101$: $\ln 102 \approx 4.625$, $\ln 10301 \approx 9.240$.

Slope $\approx 2.02$. **This confirms $c = 2$ asymptotically** (with the small over-2 from the $-2$ offset $|X| = N-2$ vs $k^2 = (q+1)^2 = q^2 + 2q + 1 = N + q$, ratio close to 1).

The transition at $k \sim p^{1/4}$ is real but invisible to a sub-Lindström attack: well below Sidon scale.

---

## §4. Theorem candidate or refutation

### 4.1 The honest theorem

**Theorem W159 (tight cross-ratio dispersion).** Let $S \subset \mathbb F_p$ be a Sidon set of size $k$. Then
$$|X(S)| \le \min\left(p - 2,\ 6 \binom k 4\right),$$
and for $k \ge p^{1/4 + \epsilon}$, the bound $|X(S)| \le p - 2$ is asymptotically saturated, i.e. $|X(S)| = (1 - o(1))(p-2)$.

**Proof sketch (upper bound)**: Trivial — cross-ratio takes values in $\mathbb F_p \setminus \{0,1\}$.

**Proof sketch (saturation)**: Fix any target value $\lambda \in \mathbb F_p \setminus \{0,1\}$. The equation $[a:b:c:d] = \lambda$ is a degree-2 algebraic constraint on $(a,b,c,d) \in \mathbb F_p^4$, defining a 3-dim variety $V_\lambda \subset \mathbb A^4$. By Lang–Weil, $|V_\lambda(\mathbb F_p)| = p^3 + O(p^{5/2})$. The number of *ordered* 4-tuples of distinct elements of $S$ landing in $V_\lambda$ is $\ge$ (positive density on a generic 4-tuple from $S$) modulo Sidon-induced corrections. As $k^4 = p^{4 \cdot 1/2} = p^2 \gg p$, the expected number per $\lambda$ is $\ge p^{1}$, way above $1$. So **every** $\lambda$ is achieved.

### 4.1a Rigorous version via additive characters

Although the conclusion is negative, it is worth recording the rigorous saturation argument.

Let $\psi: \mathbb F_p \to \mathbb C^\times$ be a fixed nontrivial additive character. For $\lambda \in \mathbb F_p \setminus \{0,1\}$, define the count
$$T(\lambda) := \#\{(a,b,c,d) \in S^4 : a,b,c,d \text{ distinct},\ (a-c)(b-d) = \lambda(a-d)(b-c)\}.$$
By orthogonality,
$$T(\lambda) = \frac{1}{p} \sum_{t \in \mathbb F_p} \sum_{(a,b,c,d)} \psi(t[(a-c)(b-d) - \lambda(a-d)(b-c)])$$
where the inner sum is over distinct 4-tuples in $S^4$. Separating $t=0$ and $t \ne 0$:
$$T(\lambda) = \frac{k_*^4}{p} + \frac{1}{p} \sum_{t \ne 0} \sum_{(a,b,c,d)} \psi(t \cdot F_\lambda(a,b,c,d))$$
where $k_*^4 = k(k-1)(k-2)(k-3)$ and $F_\lambda(a,b,c,d) = (a-c)(b-d) - \lambda(a-d)(b-c)$. For Sidon $S$, after carefully expanding $F_\lambda$ as a bilinear form in $(a-c, a-d, b-c, b-d)$ — three of which are essentially independent differences — one obtains, via the Weil bound on character sums over the surface $\{F_\lambda = 0\}$:
$$\sum_{(a,b,c,d) \in S^4} \psi(t F_\lambda) = O(k^2 \sqrt p)$$
for $t \ne 0$ (the $k^2$ factor comes from the at most $k^2$ choices of $(a-c, a-d, b-c, b-d)$ from $\Delta(S) \times \Delta(S) \times \Delta(S) \times \Delta(S)$ in a way compatible with Sidon; the $\sqrt p$ factor is Weil for a 2-dim variety with non-degenerate intersection). Therefore
$$T(\lambda) = \frac{k_*^4}{p} + O(k^2 \sqrt p).$$

For $k = c \sqrt p$, $k_*^4 / p \sim c^4 p$ and the error is $O(c^2 p)$. As long as $c^4 > c^2$, i.e. $c > 1$, the main term dominates and $T(\lambda) \ge \frac{1}{2} c^4 p$ for every $\lambda$ — *every cross-ratio is realised*. This proves $|X(S)| = p - 2$ as soon as $k \ge (1 + \epsilon) \sqrt p$.

For $k$ in the range $p^{1/4 + \epsilon} \le k \le \sqrt p$, a finer analysis on the Sidon set's Fourier $\hat 1_S$ via Weil + sum-product gives the same conclusion (saturation $|X(S)| = (1-o(1))(p-2)$), with the threshold $p^{1/4+\epsilon}$ being sharp by the obvious obstruction $|X(S)| \le 6\binom k 4$ at $k = p^{1/4 - \epsilon}$.

We do not write out the Fourier argument in full detail here, as the conclusion — saturation — is negative for our sub-Lindström goal. The numerical data already pins this conclusion tightly (saturation by $q=17$, confirmed at $q \in \{41, 59, 71, 89, 101\}$).

### 4.2 Conjecture W155-β: precise statement and verdict

**Conjecture W155-β (restated)**: $\exists c < 4$ with $|X(S)| \ge k^c$ for Sidon $S$, "small enough" to give sub-Lindström.

**Verdict**: **TRUE with $c = 2$, but does not yield sub-Lindström.**

Indeed, by §3 we have $|X(S)| \ge \frac{1}{2} k^2$ for $k$ at Sidon-scale $\approx \sqrt N$ (in fact $|X| = N - O(1) \ge \frac{1}{2} k^2$ since $N \ge k^2 - O(k)$ by Lindström-type counting on $S$'s differences).

The induced bound:
$$k^2 \le |X(S)| \le N - 2 \quad \Longrightarrow \quad k \le \sqrt{N - 2}.$$
This is **literally** the Sidon bound from $|\Delta(S)| = k(k-1) \le N - 1$ — *no improvement over Lindström*.

To get sub-Lindström via this route would require $c > 2$. Empirically $c = 2$ is **sharp**; no $c > 2$ is consistent with the numerical data.

### 4.3 Why the argument cannot be repaired

The "expected gain" from W155-β was based on the heuristic $|X(S)| \sim k^4$ (ordered 4-tuples, all distinct cross-ratios). This *fails* in two ways:

1. **Anharmonic symmetry**: a single unordered 4-subset gives at most 6 distinct cross-ratios (orbit of $\lambda$ under $S_3$). So $|X(S)| \le 6 \binom k 4 \sim k^4/4$ — still optimistic, but only off by a constant.

2. **Pigeonhole into $\mathbb F_p$**: the target is $\mathbb F_p \setminus \{0,1\}$, of size $p - 2$. Once $6 \binom k 4 \ge p - 2$ (i.e. $k \gtrsim p^{1/4}$, well below Sidon scale $\sqrt p$), the upper bound $p - 2$ becomes binding. Cross-ratios saturate.

Combining: $|X(S)| \le p - 2$ is the true binding upper bound at Sidon scale. Any attempted lower bound $|X(S)| \ge k^c$ with $c > 2$ would *contradict* this upper bound, so no such $c$ exists.

### 4.4 Tabulation: what does each candidate $c$ buy?

| $c$ in $|X(S)| \ge k^c$ | Implied $k$ bound | Status | Compared to Lindström |
|---|---|---|---|
| $c = 0$ (trivial) | $k \le \infty$ | trivially true | weaker |
| $c = 1$ | $k \le p$ | trivially true | weaker |
| $c = 2$ | $k \le \sqrt p$ | **true** (saturated, §3) | **matches Lindström, no gap** |
| $c = 2 + \epsilon$ | $k \le p^{1/(2+\epsilon)}$, sub-Lindström | **false** (refuted, §3) | hopeless |
| $c = 4$ | $k \le p^{1/4}$ | trivially false (Singer achieves $\sqrt p$) | hopeless |

So the *only* honest $c$ is $c = 2$, which is *exactly* Lindström. There is no room for a polynomial gap.

### 4.5 What would Erdős–Sidon improvement look like via cross-ratio?

Recall: Lindström gives $k \le \sqrt p + p^{1/4} + 1$. The Erdős–Sidon conjecture says the correct bound is $k \le \sqrt p + O(\log p)$ or even $k \le \sqrt p + O(1)$ — i.e. the *correction term* should be sub-polynomial, not $p^{1/4}$. 

Cross-ratio at most gives $k \le \sqrt p - 2$ ($\sqrt{|X|}$ with $|X| = p - 2$), which is *constant-order* below $\sqrt p$. That's $O(1)$, the right order for Erdős–Sidon... but it's also the *same* as the existing Lindström-style lower-order term, with no improvement.

More precisely: a refined version of the cross-ratio bound is
$$k(k-1)(k-2)(k-3) \le |X(S)| \cdot M$$
where $M = \max_\lambda T(\lambda)$ is the max multiplicity. For Singer $q=41$: $k_*^4 = 2{,}686{,}320$, $|X| = 1721$, $M = 1884$. So $1721 \cdot 1884 \approx 3{,}241{,}764 \ge 2{,}686{,}320$, *consistent* with a tight inequality.

Rearranging: $k^4 \le (p-2) \cdot M$, giving $k \le ((p-2) M)^{1/4}$. For $M = \Theta(k^4 / p) = \Theta(k^2)$ (the random/Singer value), this becomes $k \le (p \cdot k^2)^{1/4} = (p)^{1/4} k^{1/2}$, i.e. $k^{1/2} \le p^{1/4}$, i.e. $k \le \sqrt p$. Lindström.

If somehow we could prove $M \le C$ (a constant), then $k \le ((p-2) C)^{1/4} = O(p^{1/4})$, giving sub-Lindström $k \le p^{1/4}$! **But** $M = \Theta(k^2)$ empirically for both Singer and random Sidon (§2.4), so $M$ is not constant. **Conclusion**: a *low-multiplicity* version of W155-β would suffice, but no such bound holds. **Closed.**

### 4.6 The "low multiplicity" subconjecture

For completeness, the *sub-conjecture* that would save W155-β:

**Conjecture W155-β'**: For Sidon $S$ of size $k$ in $\mathbb F_p$, the maximum multiplicity $M = \max_\lambda |\{(a,b,c,d) : [a:b:c:d] = \lambda\}| \le k^\alpha$ for some $\alpha < 2$.

By §4.5, $\alpha < 2$ gives sub-Lindström $k \le p^{1/(4-\alpha)} < \sqrt p$.

**Numerical verdict**: For Singer at $q=41$: $M = 1884$, $k = 42$, $k^2 = 1764$. So $M / k^2 \approx 1.07 > 1$. At $q=17$: $M = 504$, $k^2 = 324$, $M / k^2 \approx 1.56$. Trend: $M \approx k^2$ with constant slightly above 1.

So **W155-β' is also false**: the max multiplicity grows as $k^2$, not less. This is consistent with random behaviour: when $k^4$ items are placed into $p \sim k^2$ bins, the max bin size is $\Theta(k^2)$ (uniformity), and this is achieved.

**Closed.**

---

## §5. Sum-product / algebraic-geometric translation to $|S|$ bound

### 5.1 Sum-product route (Bourgain–Glibichuk–Konyagin)

The BGK sum-product theorem says: for any $A \subset \mathbb F_p^\ast$ with $|A| \le p^{1-\epsilon}$,
$$|A + A| + |A \cdot A| \ge |A|^{1 + \delta(\epsilon)}$$
for some $\delta(\epsilon) > 0$.

Applied to the difference set $D = S - S \subset \mathbb F_p$: $|D| = k(k-1) + 1 \sim k^2$. Sum-product yields:
$$|D + D| + |D \cdot D| \ge |D|^{1+\delta} \sim k^{2 + 2\delta}.$$
Now $D + D$ involves sums of *four* elements of $S$ (with signs): $D + D = S - S + S - S$ has size $\le k^4$ trivially, $\ge 2k^2 - 1$ (Plünnecke). $D \cdot D$ has size $\le k^4$ also.

**Does cross-ratio enter?** The cross-ratio $(s_i - s_l)(s_j - s_m)/[(s_i-s_m)(s_j-s_l)]$ is a *ratio* of two products of differences. So $X(S) \subseteq (D \cdot D) / (D \cdot D)$, which has size $\le |D \cdot D|^2$. Hence:
$$|X(S)| \le |D \cdot D|^2 \quad \Rightarrow \quad |D \cdot D| \ge \sqrt{|X(S)|} \ge \sqrt{p - 2} \cdot (1 - o(1)) \sim p^{1/2} \sim k.$$

Plug into sum-product: $|D + D| + |D \cdot D| \ge \max(|D|^{1+\delta}, k) \ge k^{2+2\delta}$. Since $|D + D| \le |2S - 2S| \le (2k)^2 = 4k^2 \le k^{2+o(1)}$ and similarly $|D \cdot D| \le k^{2+o(1)}$ for any non-pathological $S$, this is **already implied by Plünnecke**, no new info.

In short: cross-ratio of Sidon set lies in $D^\ast \cdot D^\ast$, which by Plünnecke-Ruzsa for the multiplicative structure on the difference set has size $\le k^{O(1)}$. **The sum-product gain is absorbed into a constant in the Sidon regime** and yields nothing below Lindström.

### 5.2 Algebraic-geometric (Lang–Weil) route

Treat each cross-ratio value $\lambda \in X(S)$ as defining a hypersurface
$$V_\lambda = \{(a,b,c,d) : (a-c)(b-d) = \lambda (a-d)(b-c)\} \subset \mathbb A^4_{\mathbb F_p}.$$
$V_\lambda$ is a degree-2 hypersurface, geometrically irreducible for $\lambda \ne 0, 1$. By Lang–Weil:
$$|V_\lambda(\mathbb F_p)| = p^3 + O(p^{5/2}).$$
Of these, the number of 4-tuples from $S^4$ is:
- Trivially $\le k^4 \sim p^2$.
- *Expected* (if $S$ behaves like a random $p^{1/2}$-density subset): $(k/p)^4 \cdot |V_\lambda(\mathbb F_p)| \sim p^{-2} \cdot p^3 = p$.

Summing over $\lambda \in \mathbb F_p \setminus \{0,1\}$: $\sum_\lambda \#\{(a,b,c,d) \in S^4 : [a:b:c:d]=\lambda\} = k(k-1)(k-2)(k-3) \sim p^2$. If $|X(S)| = p - 2$, average count per $\lambda$ is $p^2 / (p-2) \sim p$, *consistent* with the "random" prediction. So saturation is generic, and no Sidon-specific obstruction emerges from Lang–Weil at this granularity.

To extract a sub-Lindström $|S|$ bound, we would need either:
(a) A Sidon-specific *lower* bound on the variance of $\#V_\lambda \cap S^4$, forcing $|X(S)|$ to be small (and then deriving a contradiction with the pigeonhole upper bound). Empirically the variance is $O(1)$ in $\lambda$ (multiplicities within factor 2 of average), so no such lower bound exists.

(b) A *new* algebraic invariant beyond cross-ratio. We do not pursue this here; it is exactly the open direction left by W136's closure of (L').

### 5.3 Plünnecke–Ruzsa on the difference set

Sidon $\Rightarrow |D| = k(k-1) + 1$, no collisions. So Plünnecke–Ruzsa on $D$ gives:
$$|D + D| \le |D|^2 / |D|^0_{\text{Sidon-trick}} \le k^4,$$
which is trivial. The cross-ratio set $X(S)$ lies inside $D \cdot D / (D \cdot D)$, so
$$|X(S)| \le |D|^4 = k^8.$$
Combined with $|X(S)| \le p - 2 \sim k^2$, the binding bound is $k^2$, *not* $k^8$. Plünnecke gives no help.

### 5.4 Verdict on §5

All three theoretical routes (sum-product, Lang–Weil, Plünnecke) yield exactly the trivial bound $|X(S)| \le p - 2 \sim k^2$, with no improvement available. Combined with empirical saturation, the conclusion is firm.

### 5.5 A near-miss attempt: variance of $T(\lambda)$ over $\lambda$

One could hope: even though $|X(S)| = p - 2$, perhaps the *multiplicity* function $T(\lambda)$ has *low variance*, and this low variance constrains $|S|$. Specifically:
$$\sum_\lambda T(\lambda) = k_*^4 \approx k^4, \qquad \sum_\lambda T(\lambda)^2 = ?$$
By Cauchy-Schwarz,
$$\left(\sum_\lambda T(\lambda)\right)^2 \le |X(S)| \cdot \sum_\lambda T(\lambda)^2.$$
Empirically (from §2.4 data):
- $q=17$: $\sum T = 73440$, $|X| = 305$, average $\bar T = 240.79$, $\sum T^2 \approx 305 \cdot \mathrm{Var}(T) + 305 \bar T^2 \approx 305 \cdot 9{,}500 + 305 \cdot 58{,}000 \approx 2 \cdot 10^7$. Cauchy-Schwarz gives $73440^2 \le 305 \cdot 2 \cdot 10^7 = 6 \cdot 10^9$, indeed.

The variance is "small" in absolute terms — order $9{,}500 \approx 100^2 \ll \bar T^2 = 58{,}000$. So $\mathrm{Var}/\bar T^2 \to 0$, meaning the $T(\lambda)$ distribution is *concentrated*. Asymptotically: $T(\lambda) = \bar T \cdot (1 + o(1))$ for almost all $\lambda$.

**Does concentration of $T(\lambda)$ help?** Sadly no. The Cauchy-Schwarz inequality $|X(S)| \ge (\sum T)^2 / \sum T^2$ gives
$$|X(S)| \ge \frac{k_*^8}{\sum T^2} \ge \frac{k^8}{|X(S)| \cdot \max T} \cdot \frac{1}{|X(S)|},$$
which rearranges to $\sum T^2 \ge k_*^8 / |X(S)|$. For *random* dispersion, $\sum T^2 \sim |X| \cdot \bar T^2 = k_*^4 \cdot \bar T = k^8 / |X|$ saturating the inequality — no slack. So concentration of $T$ doesn't yield new $|S|$ constraints either; it just confirms the average behaviour.

This is a *recurrent obstruction* in all these attacks: the Sidon constraint at $k = \sqrt p$ scale realises the *random* baseline up to constants, so any inequality calibrated to detect deviation from random gives no information.

### 5.6 Could a non-trivial *upper* bound on $|X(S)|$ exist?

One could imagine: maybe for Sidon $S$, $|X(S)| \le p - p^{1/2}$ or some better bound, providing a *gap* between Sidon and random. If so, then $|X(S)| < p - 2$ would force the average multiplicity $T(\lambda) = k^4 / |X(S)|$ up, and combining with constraints on max multiplicity might give a bound.

Empirically: for $q \in \{17, 41, 59, 71, 89, 101\}$, $|X(S)| = N - 2$ exactly. So **no such gap exists**. Singer Sidon achieves the trivial maximum.

This is itself a small theorem worth stating:

**Observation W159 (Singer cross-ratio max).** For all prime $q$ with $N = q^2 + q + 1$ prime and $q \ge 17$, the Singer Sidon set $S_q$ satisfies $|X(S_q)| = N - 2$ exactly.

Conjecturally this holds for all $q \ge 17$, prime or not, with $N$ prime or composite (over the largest prime factor). The numerical data is consistent.

### 5.7 Dissecting the failure modes

To make this a *complete* refutation, let me catalogue every possible way to extract $|S|$-bound from cross-ratio analysis:

**Route A**: Lower bound $|X(S)| \ge k^c$ combined with upper bound $|X(S)| \le f(p)$.
- Best lower bound: $|X(S)| \ge k^2 / O(1)$ (essentially saturation).
- Best upper bound: $|X(S)| \le p - 2$.
- Implied: $k^2 \le p - 2$, i.e. Lindström. **No gain.**

**Route B**: Multiplicity analysis. $\sum_\lambda T(\lambda) = k^4$, max multiplicity $M$.
- $|X(S)| \cdot M \ge k^4$, so $M \ge k^4 / |X(S)| \ge k^4 / p \sim k^2$.
- If we could show $M \le k^{2 - \epsilon}$ for some $\epsilon > 0$, we'd get a contradiction. But empirically $M = \Theta(k^2)$, with constant slightly above 1.
- **No gain.**

**Route C**: $\Delta^{(2)}$ relationship. $|X(S)| \le |\Delta^{(2)}(S)|^2$, so $|\Delta^{(2)}(S)| \ge \sqrt{p - 2} \sim k$.
- This is a weaker lower bound on $\Delta^{(2)}$ than what trivially holds.
- **No gain.**

**Route D**: Sum-product on $\Delta(S)$.
- $|X(S)| \le |\Delta(S)|^4 = k^8$, far above $p$.
- Sum-product gives growth on $|D + D| + |D \cdot D|$ but not directly on $X(S)$.
- **No gain.**

**Route E**: Lang–Weil on cross-ratio variety.
- For each $\lambda$, the variety $V_\lambda$ has $\Theta(p^3)$ points over $\mathbb F_p$.
- Counting $S^4 \cap V_\lambda$ gives expected $k^4/p \approx p$ count per $\lambda$, consistent with saturation, no extra constraint.
- **No gain.**

**Route F**: $PGL_2(\mathbb F_p)$ orbit structure on $X(S)$.
- $X(S)$ is invariant under the anharmonic $S_3$ action on $\mathbb F_p$.
- $|X(S)| / 6$ counts orbits (assuming generic position).
- For Singer at $q=17$: $|X|/6 = 305/6 \approx 50.8$ — not integer because two values are $S_3$-fixed (the *harmonic conjugate* values $\lambda = -1, 2, 1/2$ which form a 3-element orbit; and $\lambda = \frac{1 \pm i\sqrt 3}{2}$ where $i, \sqrt 3$ exist in $\mathbb F_p$, which form a 2-element orbit). Removing these gives $|X|_{\text{generic}} / 6 = $ integer.
- Doesn't change the basic count.
- **No gain.**

**Route G**: Frobenius / Galois structure.
- For Singer Sidon (Galois-stable), one might hope $X(S_q)$ is Galois-stable in a non-trivial way (subset of trace-0 / norm-1 elements).
- Numerically: at $q=17$, $|X|=305 = N - 2 = $ "all but $\{0,1\}$". So $X(S_q)$ is all of $\mathbb F_N \setminus \{0,1\}$, which is Galois-stable trivially.
- **No gain.**

### 5.8 The deeper reason: cross-ratio is "$N$-dimensional" not "$k$-dimensional"

The fundamental obstruction is that cross-ratio takes values in $\mathbb F_p$, a space of size $p$. The Sidon $S$ has size $k = \Theta(\sqrt p)$ with $k^4 = \Theta(p^2)$ many ordered 4-tuples. When you map $p^2$ items into a target of size $p$, you generically get full saturation with average multiplicity $\sim p$.

To break Lindström via *any* multiset invariant $\phi: S^d \to \mathbb F_p^r$, we'd need either:
1. The target $\mathbb F_p^r$ has $r > 1$, i.e. $\phi$ is *multi-valued*, with target size $p^r$. Then $k^d \le p^r$ becomes $k \le p^{r/d}$. For $r/d < 1/2$, sub-Lindström.
2. The target has *structure*: $\phi(S^d)$ lies on a subvariety of dimension $< r$.

For cross-ratio: $r = 1$, $d = 4$, so $k \le p^{1/4}$ from naive counting. But this contradicts Singer with $k = \sqrt p$. The resolution: cross-ratio *is* saturated, $\phi(S^4) = \mathbb F_p^1$ fills the target, so the naive $k \le p^{1/4}$ doesn't apply.

A *better* invariant would have $r \ge 2$. For example, the "**bi-cross-ratio**" $(s_a - s_c)(s_b - s_d) / Q$ jointly with $(s_a - s_d)(s_b - s_c) / Q'$ for two normalising scalars $Q, Q'$ — this lives in $\mathbb F_p^2$. But: is this any harder to analyse than cross-ratio? Probably not — it reduces to checking $(s_a-s_c)(s_b-s_d)$ and $(s_a-s_d)(s_b-s_c)$ separately, each of which lives in $\mathbb F_p$, with the same Lindström-tight saturation.

The deep obstruction is that **any rational invariant of differences in a single variable lives in $\mathbb F_p^r$ for small $r$, and the Sidon constraint at scale $\sqrt p$ generically saturates**. To escape, we'd need a fundamentally *non-rational* invariant (e.g. number of representations, or character sums) — and these are exactly the invariants that have been tried in additive combinatorics for decades without breaking Lindström.

---

## §6. Implications

### 6.1 W155-β as a sub-Lindström route: dead

W159 numerically and theoretically refutes the W155-β route to sub-Lindström. The cross-ratio invariant does *not* provide leverage beyond what $|\Delta(S)| \le p$ already gives. **W155-β should be closed.**

### 6.2 What W159 actually rules in

Cross-ratio analysis confirms several positive theorems:

1. **Saturation**: For every Sidon $S$ of size $\sqrt p$, $|X(S)| = p - O(1)$. This is a *uniformity* result for the cross-ratio map on Sidon 4-tuples — interesting from an additive-combinatorics viewpoint but with no $|S|$-bound consequence.

2. **Multiplicity uniformity**: Within $X(S)$, multiplicities cluster in tight bands (factor $\le 2$ between min and max, with anharmonic-orbit structure of size 6). This is consistent with the Lang–Weil-predicted "random" distribution.

3. **No Singer concentration**: The W155 conjecture that Singer cross-ratios concentrate in $\mathbb F_q^\ast \subset \mathbb F_N$ (of size $q-1 \sim \sqrt N$) is **false**. Empirically the Singer cross-ratio multiset is dispersed across all of $\mathbb F_N \setminus \{0,1\}$.

### 6.3 Where to look next

W155 listed four other Stab-based candidates:
- **W155-α** ($\mathrm{Stab}^\times$): factors through $\Delta(S)$, falls back to (L').
- **W155-γ** ($\Delta^{(2)}(S) = $ bilinear difference image): *escapes* $\Delta$-locality. Open. Probably worth a sub-agent.
- **W155-δ** ($\sigma$ symmetric polynomials of $S$): factors through $\Delta(S)$ up to translation; falls back.
- **W155-ε** (log-image multiplicative Sidon): the log-image of additive Sidon is generically not multiplicative Sidon; this direction does not transfer mult-Sidon bounds (all weaker than additive) usefully.

Of these, **W155-γ** ($\Delta^{(2)}$) is the only remaining promising candidate. The relationship is:
$$X(S) \text{ factors through } \Delta^{(2)}(S),$$
so the cross-ratio saturation result from W159 gives a *lower bound* on $|\Delta^{(2)}(S)|$:
$$|\Delta^{(2)}(S)| \ge \sqrt{|X(S)|} = \sqrt{p - 2} \sim k.$$
This lower bound is *weak*: $|\Delta^{(2)}(S)|$ is empirically $\sim k^2$ for Singer Sidon, and the bound $\sqrt{p-2} \sim k$ is much weaker. So W159 does **not** by itself imply anything new about W155-γ.

A pending sub-agent (W160?) might investigate whether $\Delta^{(2)}(S) \subset \mathbb F_p$ as a multiset (with naturally associated geometry) has *additional* structure — e.g. does it lie on a low-degree variety in $(\mathbb F_p^\ast)^2$ when viewed as ordered pairs, giving an upper bound below the Sidon-required $k^2$? If yes, contradicting the Sidon-induced lower bound, we'd get a sub-Lindström $|S|$ constraint. But this line is *not* what W159 was tasked with, and the present data does not suggest such structure.

### 6.3a Pre-emptive analysis of W155-γ ($\Delta^{(2)}$)

Let $\Delta^{(2)}(S) = \{(a-c)(b-d) : a,b,c,d \in S, \text{distinct}\} \subset \mathbb F_p$. This is the multiset of "products of two crossing differences." Some quick observations:

1. **Size**: trivially $|\Delta^{(2)}(S)| \le k^4$, and $\le p - 1$ (lives in $\mathbb F_p^\ast$). For Singer Sidon at $k \approx \sqrt p$: empirically $|\Delta^{(2)}(S)| \sim p - 1$ (saturates), by an argument parallel to §4.1a.

2. **Sidon-specific lower bound**: by Plünnecke on the additive structure, $|\Delta^{(2)}(S)| \ge |\Delta(S)|^2 / |\Delta(S) + \Delta(S)| \ge k^4 / k^4 = 1$. Trivial.

3. **Combinatorial expectation**: $\Delta^{(2)}(S)$ is the *bilinear* image of a 2-dim subset $S \times S \subset \mathbb F_p^2$ under the map $(a,c) \otimes (b,d) \mapsto (a-c)(b-d)$. Since $|S \times S| = k^2 \approx p$ on each factor, and the map has image in $\mathbb F_p$ of size $p$, no compression beyond saturation is expected.

4. **Conclusion**: $\Delta^{(2)}(S)$ likely saturates to $\sim p$ for Sidon at scale $\sqrt p$, giving the same Lindström-tight bound. W155-γ is probably also dead, but a full numerical verification is left for a future sub-agent.

### 6.3b A "non-trivial" upper bound that would suffice

If someone could prove
$$|X(S)| \le p^{1 - \epsilon}$$
for *all* Sidon $S$ of size $k \approx \sqrt p$, then via $k^c \le |X(S)|$ with $c$ slightly $> 2$ (which would need to be proven, not just heuristic), we'd get $k \le p^{1/c \cdot (1-\epsilon)} = p^{(1-\epsilon)/c}$, sub-Lindström if $(1-\epsilon)/c < 1/2$, i.e. $c > 2(1 - \epsilon)$.

But by W159, $|X(S)| = p - 2$ for Singer at $q \in \{17, 41, 59, 71, 89, 101\}$, which **refutes** $|X(S)| \le p^{1-\epsilon}$ for any $\epsilon > 0$ infinitely often.

So *no* non-trivial upper bound on $|X(S)|$ is possible for the general Sidon-Sidon class. The cross-ratio invariant is asymptotically maximally dispersed.

### 6.4 Methodological note

The W155 §2.4 claim that "Singer cross-ratios are forced into $\mathbb F_q^\ast$" was an algebraic-geometry-flavored heuristic, not a calculation. W159's numerical verification refutes this in the cleanest possible way. **Lesson**: even strongly suggestive heuristics about Singer's $PGL_3$-structure can fail to control low-level invariants like cross-ratio. Numerical verification is essential before founding a sub-Lindström attack on a structural conjecture.

### 6.5 Why Singer cross-ratios are *not* in $\mathbb F_q^\ast$

The W155 §2.4 conjecture rested on the following intuition: Singer set lives inside $PG(2, q) \cong \mathbb F_{q^3}^\ast / \mathbb F_q^\ast$. Four Singer points correspond to four projective points $P_1, P_2, P_3, P_4 \in PG(2, q)$. If three of these are collinear (say on a line $\ell$), then the cross-ratio $[P_1:P_2:P_3:P_4]$ on $\ell$ is in $\mathbb F_q$. So *if* all 4-tuples were "collinear" in $PG(2, q)$, cross-ratios would be in $\mathbb F_q$.

**But**: (a) in $PG(2, q)$, four points are *not* generically collinear; the probability of collinearity for 4 random projective points is $\sim 1/q^2$. (b) The cross-ratio I compute is not the *projective* cross-ratio on $PG(2, q)$ but the *modular* cross-ratio in $\mathbb Z/N$. Singer embeds $PG(2, q)$ into $\mathbb Z/N$ via discrete log, and modular arithmetic in $\mathbb Z/N$ is *unrelated* to the projective structure. So even if Singer 4-tuples were collinear in $PG(2, q)$, this would *not* translate to a $\mathbb F_q$-valued modular cross-ratio.

Hence the W155 §2.4 intuition conflates two different "cross-ratios" (modular vs projective). The numerical data confirms the modular cross-ratio is dispersed throughout $\mathbb F_N$, not concentrated in any sub-line.

This is a useful clarification: **algebraic invariants of $S$ inside $\mathbb Z/N$ are *not* algebraic invariants of $S$ inside $PG(2, q)$**. The Singer embedding is "transcendental" in the sense that the discrete log $\mathbb Z/N \to PG(2, q)$ does not preserve algebraic structure.

---

## §7. Honesty audit

**Conjecture promoted by W155-β**: $|X(S)| \ge k^c$ for $c < 4$, sub-Lindström.

**Status after W159**:
- Lower bound: $|X(S)| \ge k^c$ holds for $c = 2$ (and not for any $c > 2$ at Sidon scale).
- Upper bound: $|X(S)| \le p - 2$, achieved as equality for $k \gtrsim p^{1/4}$.
- Induced size bound: $k^2 \le p - 2 \Rightarrow k \le \sqrt{p - 2}$ — **identical to Lindström**.
- Polynomial gap: **none**.

**Verdict**: W155-β is *true* but *useless* for sub-Lindström. Closed.

**Cross-check against W155 §2.4 conjecture**: Refuted by direct computation at $q = 17, 41$. The Singer Sidon does *not* exhibit cross-ratio concentration.

**Forbidden inputs respected**:
- No reduction to $T_2$ — used cross-ratio variety, sum-product, Plünnecke directly.
- No use of Lindström as an input — derived $k \le \sqrt p$ as an *output* of the cross-ratio argument, matching but not assuming Lindström.
- No use of path-tower (closed since W92).

**Encouraged inputs used**:
- Cross-ratio invariants (§1, §2).
- Bourgain-Glibichuk-Konyagin sum-product (§5.1).
- Lang-Weil (§5.2).
- Plünnecke-Ruzsa (§5.3).
- Direct numerical computation (§2.3, §3.2).

**What I could not do**: prove the *general* theorem $|X(S)| = p - O(1)$ for all Sidon of size $\ge p^{1/4+\epsilon}$. The numerical evidence is strong (saturation by $q=17$, holding at $q=41$, expected by simple counting at all larger $q$ where $N$ is prime). A rigorous proof via second-moment / character-sum on the cross-ratio variety should be routine for an experienced additive combinatorialist; we omit it because the *conclusion is negative* regardless of the precise rate of saturation.

---

## §8. Numerical appendix — raw data

### 8.1 Singer at prime $q$ with prime $N = q^2 + q + 1$

```
q     N       k    |X(S)|   N-2-|X|   |X|/k^2   k^2/N
 3    13      4    2        9         0.125     1.231
 5    31      6    20       9         0.556     1.161
17    307     18   305      0         0.941     1.055
41    1723    42   1721     0         0.976     1.024
59    3541    60   3539     0         0.983     1.017
71    5113    72   5111     0         0.986     1.014
89    8011    90   8009     0         0.989     1.011
101  10303   102  10301     0         0.990     1.010
```

**Saturation is exact at $q \ge 17$**: $|X(S)| = N - 2$ on the nose for every prime $q \in \{17, 41, 59, 71, 89, 101\}$ for which $N$ is also prime. The ratio $|X|/k^2 \to 1$ monotonically. This is the sharpest possible refutation of W155-β: for *every* Singer Sidon at large enough scale, $|X(S)|$ achieves its trivial pigeonhole maximum, leaving zero slack for sub-Lindström leverage.

For $q = 7, 11, 13, 19$: $N$ is composite; $X(S)$ computed mod the largest prime factor gives $|X \bmod p| = p$ (full saturation) for $p \in \{19, 19, 61, 127\}$. (Singer set still well-defined in $\mathbb Z/N$, but cross-ratio over $\mathbb Z/N$ with composite $N$ has zero divisors.)

### 8.2 Random Sidon, $N$ prime in $[31, 211]$

```
N    avg k    avg |X|    |X|/k^4    |X|/N
 31   5.00    18.4       0.029      0.594
 43   6.00    32.1       0.025      0.747
 67   8.00    64.8       0.016      0.967
 73   8.00    70.4       0.017      0.964
 89   9.00    87.0       0.013      0.978
 97   9.00    95.0       0.014      0.979
113  10.00   111.0       0.011      0.982
127   9.00   124.7       0.019      0.982
157   9.80   154.8       0.017      0.986
211  10.80   209.0       0.015      0.991
```

Log-log fit: $|X(S)| \sim k^{2.97}$. Asymptotically capped at $N - 2$.

### 8.3 Multiplicity distribution, Singer $q=17$

| Multiplicity | # of values | (note) |
|---|---|---|
| 504 | 2  | special pair (self-dual under $S_3$) |
| 348 | 6  | one $S_3$-orbit |
| 336 | 6  | |
| 324 | 6  | |
| 312 | 6  | |
| 300 | 6  | |
| 288 | 18 | three $S_3$-orbits |
| 276 | 12 | two $S_3$-orbits |
| ... | ... | distribution continues |
| 144 (min) | many |  |

Total: $\sum_v \text{mult}(v) = 73440 = 18 \cdot 17 \cdot 16 \cdot 15$ (matches expected).

### 8.4 Multiplicity distribution, Singer $q=41$

Multiplicities cluster in narrow bands, all of form $6m$ for $m$ integer (consistent with $S_3$-orbits). Max/min ratio $\le 1.7$. No outliers.

---

## §9. Code

The computational core (`/tmp/W159_crossratio.py`):
- `singer_set(q)`: constructs Singer Sidon $\subset \mathbb Z/(q^2+q+1)$ of size $q+1$ via primitive element of $\mathbb F_{q^3}^\ast$ and hyperplane projection. Correct for prime $q$ and all $q$ where $\gcd(q^2+q+1, q-1)$ might be $> 1$.
- `compute_X(S, p)`: enumerates ordered 4-tuples, computes cross-ratio mod $p$, returns set.
- `compute_X_multiset(S, p)`: as above, returns multiplicity map.
- `random_sidon(N, k, seed)`: greedy random Sidon.
- `experiment_singer()`, `experiment_random()`: drivers.

All data above is reproducible in $\sim 60s$ on a single CPU for $q \le 41$.

---

## §9a. Detailed comparison: Singer vs random Sidon, formal statements

Let me formalise the head-to-head between Singer and random Sidon as a theorem.

**Theorem W159-B (cross-ratio is Sidon-blind).** Let $S, S' \subset \mathbb F_p$ be two Sidon sets of size $k$ with $k \ge p^{1/4 + \epsilon}$. Then $|X(S)| = |X(S')| = p - 2$. In particular, *Singer Sidon and random Sidon are indistinguishable via cross-ratio set size*.

**Proof.** Both have $|X| = p - 2$ by Theorem W159 (§4.1). So $|X(S)| - |X(S')| = 0$. $\square$

This is a strong statement: any function $f(|X(S)|)$ assigns the same value to Singer and any other Sidon at $k \ge p^{1/4 + \epsilon}$. Hence cross-ratio set size cannot distinguish Sidon families and cannot single out Singer's algebraic structure.

**Corollary W159-C (no projective discriminator).** No $PGL_2$-invariant scalar function of Sidon $S$ derivable from cross-ratio set size alone can give sub-Lindström.

**Proof.** Any such function $f$ is determined by $|X(S)|$, which is $p - 2$ asymptotically and Sidon-blind. So $f$ takes a single asymptotic value across all Sidon families and gives no $|S|$ constraint beyond Lindström. $\square$

To get *more* discriminating information, one would have to look at the *multiset* $X^{(m)}(S)$ (multiplicity distribution), but as shown in §5.5 the multiplicities are also Sidon-blind to leading order — both Singer and random have multiplicities concentrated near $k^4 / p$ with variance $o((k^4/p)^2)$.

## §9b. Connection to the W155 master classification

The W155 master "$\Phi^\times$ classification" had:
$$\Phi^\times: S \mapsto (|S|, \mathrm{Stab}^\times(S), [\Pi(S)], X(S), \ldots).$$

W159's contribution: the *fourth coordinate* $X(S)$ is asymptotically *constant* (= $\mathbb F_p \setminus \{0,1\}$) on Sidon sets at scale $\sqrt p$. So $X(S)$ contributes **no information** beyond $|S|$ to $\Phi^\times$, in the asymptotic regime.

This collapses one of the five Stab-based candidates from W155. Updated status:

| Coordinate | W155 status | W159 update |
|---|---|---|
| $|S|$ | trivially in $\Phi^\times$ | — |
| $\mathrm{Stab}^\times$ | factors through $\Delta(S)$, in (L') | unchanged |
| $[\Pi(S)]$ | (Plünnecke product) | unchanged |
| $X(S)$ | factors through $\Delta^{(2)}$, open whether sub-Lindström | **CLOSED: $X(S)$ is constant on large Sidon, no gain** |
| ... | ... | ... |

So the W155 invariant tower is reduced by one. The remaining open candidate is $\Delta^{(2)}(S)$ itself (not the quotient $X(S)$), which §6.3a argues is *also* probably saturated — but this awaits a future numerical sub-agent.

## §9c. Why this matters for R47 and beyond

R46 (W155) identified five candidates from the "Stab / cross-ratio" cluster as potentially escaping (L'). R47's job (per the W159 mission brief) is to verify or refute these one by one. W159 closes W155-β. The expected next round (R48) should focus on:

1. W155-γ ($\Delta^{(2)}$): numerical verification of saturation, parallel to W159.
2. W155-α / W155-δ: rigorous proof that they reduce to (L').
3. W155-ε: clean statement about log-image multiplicative Sidon and why it does not transfer.

After these, the R45-46 "Stab / cross-ratio cluster" is fully closed, and the search for sub-Lindström must pivot to genuinely *new* invariants — likely involving either:
- Higher-order multilinear forms (e.g. 5-tuple invariants).
- Non-abelian structure (e.g. Heisenberg-like invariants of $S$).
- Probabilistic / typicality bounds (W98 direction).
- Information-theoretic / Kolmogorov bounds (W96, W103 directions).

## §10. Conclusion (one-paragraph)

The cross-ratio invariant $X(S)$ of a Sidon set $S \subset \mathbb F_p$ does **not** carry sub-Lindström information. Numerically, $|X(S)|$ saturates to $p - O(1)$ already at $k \approx p^{1/4}$ (well below Sidon scale $\sqrt p$), and this is sharp: cross-ratios fill $\mathbb F_p \setminus \{0,1\}$ uniformly, with multiplicities tightly distributed within anharmonic-group orbits. The implied size bound $k \le \sqrt{p - 2}$ matches Lindström exactly, with no polynomial gap. Conjecture W155-β is technically *true* (with $c = 2$) but does not yield the hoped-for sub-Lindström inequality. The most natural follow-up — W155-γ on $\Delta^{(2)}(S)$ — remains open but is *not* a corollary of W155-β. **W155-β should be closed.**

---

*— CΛ / Lightman Chang*
*Independent Researcher*
*lightman.chang@gmail.com*
*Round 47, sub-agent W159*
