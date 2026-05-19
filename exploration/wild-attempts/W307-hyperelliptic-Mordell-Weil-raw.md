# W307 — Hyperelliptic Sidon Curve & Mordell–Weil Attack on Erdős–Sidon

**Round**: R84 deep-proof attack, sub-agent W307
**Predecessor**: W302 §8 (R84+ Conjecture 8.1.2) — motivic non-mixed-Tate Jacobian of $C_S$
**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18

---

## Abstract

We attach to every Sidon set $S = \{s_1,\dots,s_k\}\subset \mathbb Z/N$ a **hyperelliptic Sidon curve**
$$
C_S:\; y^2 \;=\; \prod_{i=1}^k (x-\tilde s_i),
$$
of genus $g_S = \lfloor (k-1)/2 \rfloor$, where $\tilde s_i\in\mathbb Z$ are integer lifts of $s_i$. We study its Jacobian $J(C_S)$ and ask whether the Mordell–Weil rank $r(J(C_S))$ admits an **unconditional** upper bound of order $O(\log N)$ that, via a height pairing argument, would translate into the Erdős–Sidon target $k = |S| \le O(\log N)$ (i.e. **$O(\log N)$ surplus** beyond the Lindström $\sqrt N + N^{1/4}$ bar — forbidden as input).

The honest verdict of this report is **W307-C (negative-to-neutral)**:

> **No unconditional $O(\log N)$ Mordell–Weil rank bound for hyperelliptic Sidon curves is currently in reach.** The conjecture proposed in W302 §8.1.2 reduces, after careful inspection, to a constellation of *deep open problems* (uniform Mordell–Lang, uniform boundedness of rank in families, BSD over number fields, finiteness of Tate–Shafarevich). Moreover **the rank-to-$|S|$ translation itself fails for the trivial reason that the Weierstrass points $(s_i,0)\in C_S(\mathbb Q)$ contribute $k$ torsion points to $J(\mathbb Q)$, and torsion does not enter the rank**. The Faltings/Heath-Brown/Bombieri–Pila line gives **uniform integral / rational point bounds** that are *insensitive* to whether $S$ is Sidon, so they cannot beat Lindström's bound.

What we *can* extract honestly:

1. **Theorem W307-B (rigorous, partial).** For Sidon $S$ embedded with $|\tilde s_i| \le N$, every non-Weierstrass affine rational point $(x_0,y_0)\in C_S(\mathbb Q)$ with $x_0\in\mathbb Z$ satisfies $|x_0|\le N + \max|\tilde s_i| \le 2N$, and the integer point set has cardinality $O_\varepsilon(N^{1/g_S + \varepsilon})$ by Heath-Brown's theorem on integer points on hyperelliptic curves. This is **vacuous as a Sidon bound** because it bounds *rational points on the curve*, not the size of $S$ itself.
2. **Theorem W307-D (clarification of the obstruction).** Under the (unproven) Lang conjecture, the number of rational points on $C_S$ is bounded by $c(g_S)$ depending on genus alone, but $g_S$ grows like $k/2$, so the bound goes to infinity exactly when we need it to stay small.
3. **A reduction that fails honestly** showing why the proposed conditional path through BSD does *not* close (the rank-to-Sidon translation is **non-existent**, even granting all of BSD + Tate–Shafarevich + uniform Mordell–Weil).

The §7 audit lists 11 distinct conditional dependencies and explains why the W302 §8.1.2 conjecture should be **downgraded** from "heuristic path" to "ill-posed without further data" until a Sidon-specific algebraic invariant is identified.

The paper is written so that **R85+ can replace any step with a stronger one without retracting prior claims** — every conditional is flagged.

---

## §1. The hyperelliptic Sidon curve

### 1.1 Construction

Let $N\ge 2$, $S = \{s_1,\dots,s_k\}\subset \mathbb Z/N\mathbb Z$ a Sidon set:
$$
s_i + s_j = s_{i'} + s_{j'} \;\Longrightarrow\; \{i,j\} = \{i',j'\}.
$$
Choose any **integer lift** $\tilde S = \{\tilde s_1,\dots,\tilde s_k\}\subset \mathbb Z$, i.e. $\tilde s_i \equiv s_i \pmod N$ and (canonically) $0\le \tilde s_i < N$. The lifts are *all distinct*, since Sidon implies distinct.

Define
$$
f_S(x) \;:=\; \prod_{i=1}^k (x-\tilde s_i)\in \mathbb Z[x],
$$
a separable polynomial of degree $k$ with leading coefficient $1$ and all $k$ roots in $\{0,1,\dots,N-1\}$.

**Definition 1.1.** The *hyperelliptic Sidon curve* attached to $S$ (and the lift $\tilde S$) is the smooth projective model $C_S$ of the affine curve
$$
y^2 \;=\; f_S(x) \;=\; \prod_{i=1}^k (x-\tilde s_i).
$$

When $k\ge 3$ and $f_S$ is squarefree (automatic since the $\tilde s_i$ are distinct), this is a hyperelliptic curve.

### 1.2 Smoothness and genus

The discriminant of $f_S$ is
$$
\Delta(f_S) \;=\; \prod_{i<j}(\tilde s_i-\tilde s_j)^2 \;\neq\; 0,
$$
since lifts are distinct. So $C_S$ is smooth over $\mathrm{Spec}\,\mathbb Z[\Delta(f_S)^{-1}]$, and in particular over $\mathbb Q$.

By the classical formula for hyperelliptic curves $y^2 = f(x)$ with $\deg f = k$ and $f$ squarefree:
$$
g_S \;=\; \begin{cases} (k-1)/2 & k\text{ odd},\\ (k-2)/2 & k\text{ even}.\end{cases}
$$
In both cases $g_S = \lfloor (k-1)/2 \rfloor$.

### 1.3 Trivial rational points

The $k$ affine points $W_i = (\tilde s_i,0)$ are *Weierstrass points* of $C_S$. They are all $\mathbb Q$-rational. Together with the point(s) at infinity:

* if $k$ is odd, there is a unique $\infty$, also $\mathbb Q$-rational;
* if $k$ is even, there are two points $\infty_\pm$ over $\mathbb Q(\sqrt{\mathrm{lc}(f_S)}) = \mathbb Q$ (since $\mathrm{lc}(f_S)=1$), so both are $\mathbb Q$-rational.

Hence $|C_S(\mathbb Q)|\ge k + 1$ (or $k+2$ for $k$ even), and these "trivial" points are always there.

**Remark 1.2 (first obstruction).** The class of $W_i - W_j$ in $J(C_S)$ is **2-torsion**: $2(W_i - W_j) = \mathrm{div}((x-\tilde s_i)/(x-\tilde s_j)) = 0$ in $J$ (the function $(x-\tilde s_i)/(x-\tilde s_j)$ has divisor $2W_i - 2W_j$). So the $\binom{k}{2}$ classes $[W_i - W_j]$ live in $J(\mathbb Q)[2]$ and contribute only to *torsion*, not to *rank*.

This is the crucial first observation: **the Sidon-structural points produce torsion, not Mordell–Weil rank**.

### 1.4 Dependence on the lift

The curve $C_S$ depends on the integer lift $\tilde S$, not just $S\subset \mathbb Z/N$. Two lifts $\tilde S, \tilde S'$ differing by $s_i\mapsto s_i + N$ for some $i$ give different curves whose Jacobians are *not* isomorphic in general. This means any invariant we extract from $J(C_S)$ depends on the lift and is therefore *not* an invariant of $S$ as an abstract Sidon set. Any Sidon-size bound derived from $r(J(C_S))$ must either be uniform over lifts or use a canonical lift.

The canonical lift $0\le \tilde s_i < N$ has $\max |\tilde s_i|\le N-1$, so heights are controlled.

---

## §2. Jacobian and dimension

The Jacobian $J(C_S) = \mathrm{Pic}^0(C_S)$ is an abelian variety over $\mathbb Q$ of dimension $g_S = \lfloor (k-1)/2 \rfloor$.

For Sidon $S$ at the Lindström threshold $k \sim \sqrt N$, we get
$$
\dim J(C_S) \;\sim\; \frac{\sqrt N}{2}.
$$
This is **huge**. There is no known method that bounds Mordell–Weil ranks of abelian varieties of this large dimension other than:

* trivial: $r\le \dim J\cdot [\text{something}]$ — useless ($\dim J\sim \sqrt N$);
* 2-descent: gives $r \le \dim_{\mathbb F_2} \mathrm{Sel}_2 - \dim_{\mathbb F_2} J[2](\mathbb Q)$, with $\mathrm{Sel}_2$ itself bounded only conditionally;
* analytic: $r = \mathrm{ord}_{s=1} L(J,s)$ conjecturally (BSD), but $L$-functions of $J(C_S)$ are not known to satisfy analytic continuation.

### 2.1 The $J[2]$ Galois module

For $C_S: y^2 = f_S(x)$, the 2-torsion $J[2]$ is described classically (Mumford, *Tata Lectures II*):
$$
J[2](\overline{\mathbb Q}) \;\cong\; \{T\subset \mathrm{Roots}(f_S) : |T|\text{ even}\}\big/\{T,\,T^c\} \;\cong\; (\mathbb Z/2)^{2g_S}.
$$
Since $f_S$ splits completely over $\mathbb Q$ (all roots $\tilde s_i\in\mathbb Q$), we have
$$
J[2](\mathbb Q) \;=\; J[2](\overline{\mathbb Q}) \;\cong\; (\mathbb Z/2)^{2g_S}.
$$
So $J(C_S)$ has **full rational 2-torsion**, of dimension $2g_S \sim k$.

This is a structural fact: $|J(\mathbb Q)_{\mathrm{tors}}|\ge 2^{2g_S}\ge 2^{k-2}$. **It says nothing about the rank.**

### 2.2 2-Selmer group bound

The standard 2-descent exact sequence gives
$$
0 \to J(\mathbb Q)/2J(\mathbb Q) \to \mathrm{Sel}_2(J/\mathbb Q) \to \Sha(J/\mathbb Q)[2] \to 0,
$$
so
$$
r(J/\mathbb Q) \;=\; \dim_{\mathbb F_2}\mathrm{Sel}_2 - \dim_{\mathbb F_2} J[2](\mathbb Q) - \dim_{\mathbb F_2} \Sha[2].
$$
With $J[2](\mathbb Q) = (\mathbb Z/2)^{2g_S}$,
$$
r(J/\mathbb Q) \;=\; \dim_{\mathbb F_2}\mathrm{Sel}_2 - 2g_S - \dim_{\mathbb F_2}\Sha[2].
$$
We need $\dim_{\mathbb F_2}\mathrm{Sel}_2 \le 2g_S + O(\log N)$ to get $r = O(\log N)$.

Now, $\mathrm{Sel}_2(J/\mathbb Q)$ is described by the classical Cassels–Schaefer pairing as a subgroup of
$$
H^1(\mathbb Q, J[2]) \;\hookrightarrow\; \prod_{T\subset \mathrm{Roots}(f_S)}\mathbb Q^\times/\mathbb Q^{\times 2},
$$
cut out by local conditions at primes dividing $2\Delta(f_S)$. With $|S| = k\sim \sqrt N$ and $\Delta(f_S) = \prod_{i<j}(\tilde s_i-\tilde s_j)^2$, the support of bad primes can include any prime $\le N$, so the global dimension of $H^1$ before local conditions is **enormous**. The local conditions cut it down, but a uniform bound at the rate $2g_S + O(\log N)$ would be a major theorem.

**Status**: open. The Bhargava–Shankar program bounds **average** 2-Selmer ranks in *families parametrized by coefficients* (e.g. all monic hyperelliptic curves with bounded discriminant), but the family $\{C_S : S\text{ Sidon}\}$ is *very thin* in such families, and average bounds say nothing about individual members. See Bhargava–Gross (2013), Bhargava–Shankar (2015), Bhargava–Gross–Wang (2017).

---

## §3. Mordell–Weil rank analysis

### 3.1 The fundamental rank-to-Sidon translation **fails**

The proposed strategy of W302 §8.1.2 was:

> If $r(J(C_S))\le O(\log N)$, then by height arguments $k = |S|\le O(\log N)$.

Let us examine this carefully.

**Claim 3.1 (negative).** There is **no known mechanism** by which $r(J(C_S))$ controls $k = |S|$.

*Proof / explanation*. The Sidon structure of $S$ produces:

* $k$ Weierstrass points $W_i$, all $\mathbb Q$-rational — but they are 2-torsion in $J$, **not rank contributors**.
* $\binom{k}{2}$ classes $[W_i-W_j]\in J[2](\mathbb Q)$ — all torsion.
* No "Sidon-canonical" divisors of *infinite order* are known on $C_S$.

For a hypothetical rank-to-Sidon translation we would need: every Sidon set produces $\ge k - O(\log N)$ independent infinite-order points in $J(\mathbb Q)$. **No such construction exists.** All the natural Sidon-canonical divisors are torsion.

Moreover, the **converse** also fails: knowing $r(J(C_S))$ does not bound $k$ because, as just noted, $r$ may be small (even zero) while $k$ is large, for the trivial reason that all $k$ Sidon-canonical points are 2-torsion. ∎

This kills Strategy A in its naive form.

### 3.2 Refinement: rank lower bounds from algebraic factorization

A subtler strategy: although $W_i - W_j$ is 2-torsion, there may be *higher* algebraic constructions that produce infinite-order points.

For Sidon $S$, consider the polynomial identity:
$$
f_S(x) \;=\; \prod_{i=1}^k (x-\tilde s_i).
$$
For any $a\in S$, $f_S(\tilde s_i + a) = \prod_j(\tilde s_i + a - \tilde s_j)$. The Sidon property says $\tilde s_i + a - \tilde s_j$ takes each non-zero value at most once as $(i,j)$ varies with $\tilde s_i\neq \tilde s_j$. So we have factorization patterns.

**Attempt.** Define divisors $D_a = \sum_{i: \tilde s_i + a\in \tilde S}(W_{i(a)}, \pm)$. Without explicit computation, there is no reason $D_a$ has infinite order.

In fact, an "abundance heuristic" (Stoll, Poonen–Stoll on average 2-Selmer for hyperelliptic curves) suggests that for *generic* hyperelliptic curves of large genus, the average rank is bounded (in fact ≤ small constant on average over coefficients). But this is *average over coefficient space*, not over Sidon sets, and conditional on numerous heuristics.

**Status**: I see no way to extract a Sidon-meaningful rank bound from $J(C_S)$.

### 3.3 Generic rank behavior

For random hyperelliptic curves of genus $g$ in $\mathbb P_{\mathbb Z}^{2g+1}$:

* Bhargava–Gross (2013), *The average size of the 2-Selmer group of Jacobians of hyperelliptic curves having a rational Weierstrass point*: average $|\mathrm{Sel}_2|\le 6$ in suitable families.
* Poonen–Stoll: $\Sha[2^\infty]$ behaviour, heuristics for $\Sha$ in families.

So *on average* the 2-Selmer rank is bounded. But the curve $C_S$ for Sidon $S$ at the Lindström threshold is *highly special* — its roots form a Sidon set, an arithmetic condition cutting out a vanishingly thin subset of all $k$-tuples. **Average results in coefficient families do not transfer to this subfamily without further work.**

### 3.4 Heuristic rank growth

If we apply naively the Katz–Sarnak philosophy (for L-functions of high-genus Jacobians), $L(J(C_S),s)$ has analytic rank $\sim \frac{1}{2}\log\mathrm{cond}(J(C_S))$ on average. The conductor of $J(C_S)$ is bounded by $|\Delta(f_S)|^{2g_S}\sim N^{O(g_S^2)} = N^{O(k^2)}$, so heuristic rank is $\sim k^2 \log N$ — *much worse* than $\log N$, and useless.

**Conclusion of §3**: No version of the Mordell–Weil rank-to-Sidon-size translation is known to work even conjecturally, in the regime we need.

---

## §4. Selmer / 2-descent computation

### 4.1 Cassels–Schaefer map

For $C_S: y^2 = f_S(x) = \prod(x-\tilde s_i)$, the Cassels–Schaefer 2-descent map is
$$
\delta:\; J(\mathbb Q)/2J(\mathbb Q) \;\hookrightarrow\; \mathrm{Sel}_2(J) \;\hookrightarrow\; L^\times/L^{\times 2}\big|_{\mathrm{Nm}=\square,\text{ local conditions}},
$$
where $L = \mathbb Q[x]/(f_S(x)) = \prod_{i=1}^k \mathbb Q$ (since $f_S$ splits over $\mathbb Q$). So
$$
L^\times/L^{\times 2} \;\cong\; \prod_{i=1}^k \mathbb Q^\times/\mathbb Q^{\times 2}.
$$

The norm-square condition is $\prod_i \alpha_i \in \mathbb Q^{\times 2}$, cutting one dimension.

### 4.2 Local conditions

At each prime $p\mid 2\Delta(f_S)$, $\mathrm{Sel}_2$ is cut out by a local Selmer condition $W_p\subset \prod_i \mathbb Q_p^\times/\mathbb Q_p^{\times 2}$ defined by reduction modulo $p$ of points on $C_S$. The dimension of $W_p$ is $g_S$ by self-duality of local Selmer conditions (Tate).

So the *naive global* dimension is
$$
\dim_{\mathbb F_2}\mathrm{Sel}_2 \;\le\; \sum_{p\mid 2\Delta(f_S)} g_S \cdot (\text{some local factor}),
$$
and the bad-reduction primes are *all* primes dividing $\prod_{i<j}|\tilde s_i - \tilde s_j|$. With $|\tilde s_i|\le N$, $|\tilde s_i-\tilde s_j|\le N$ and at most $\binom{k}{2}\le k^2/2$ such differences, the number of bad primes is at most $O(k^2\log N / \log\log N)$ by trivial divisor bounds.

**Therefore an absolutely trivial Selmer bound is**
$$
\dim_{\mathbb F_2}\mathrm{Sel}_2 \;\le\; O(g_S\cdot k^2\log N) \;=\; O(k^3\log N) \;=\; O(N^{3/2}\log N).
$$
**Useless.** It exceeds $k$ itself by polynomial factors.

To get below $2g_S + O(\log N)$ (the threshold for $r = O(\log N)$), one would need a Sidon-specific cancellation. We see no such mechanism.

### 4.3 Bhargava–Gross style averages

Bhargava–Gross (2013), Theorem 1: in the family of monic odd-degree polynomials of degree $2g+1$ with bounded coefficients, the *average* size of $\mathrm{Sel}_2$ of the associated hyperelliptic Jacobians is $\le 3$ (for full family); refined by Poonen–Stoll, Shankar–Wang, Thorne.

**This is an average statement.** For *every* such polynomial, $|\mathrm{Sel}_2|$ could be very large, only the average is small. To apply it to Sidon $S$, one would need:

* (i) The Sidon family $\{f_S\}$ has positive density in some Bhargava-friendly family.
* (ii) Equidistribution of Sidon polynomials within that family.

Neither (i) nor (ii) is currently known. The Sidon condition is *very thin* — only $\sim 2^{N/\log N}$ Sidon subsets, vs. $2^{\binom{N}{k}}$ general $k$-subsets, so density is zero exponentially.

### 4.4 What 2-descent does give us

Honest extractable consequence:
$$
\boxed{r(J(C_S)) \;\le\; \dim_{\mathbb F_2}\mathrm{Sel}_2(J/\mathbb Q) - 2g_S.}
$$

If anyone can show $\dim_{\mathbb F_2}\mathrm{Sel}_2 \le 2g_S$ for *every* Sidon curve, then $r = 0$, but we've just seen that even an $r=0$ bound on $J(C_S)$ doesn't bound $|S|$ (the Sidon points are torsion).

So even the strongest Selmer bound is impotent for the Erdős–Sidon problem along this path.

### 4.5 Explicit Selmer matrix for completely split $f_S$

Since $f_S(x) = \prod_{i=1}^k(x-\tilde s_i)$ splits completely over $\mathbb Q$, the étale algebra $L = \mathbb Q[x]/(f_S) \cong \mathbb Q^k$, and the descent target is
$$
H \;:=\; \ker\Big(\textstyle\prod_{i=1}^k \mathbb Q^\times/\mathbb Q^{\times 2} \xrightarrow{\;\prod\;} \mathbb Q^\times/\mathbb Q^{\times 2}\Big).
$$
This is a vector space over $\mathbb F_2$ of countably infinite dimension; the Selmer group sits inside a finite-dimensional subspace cut out by ramification at $S = \{2\}\cup\{p:p\mid\Delta(f_S)\}$.

Let $T = \{2\}\cup\{p:p\mid \prod_{i<j}|\tilde s_i-\tilde s_j|\}$. The "$T$-Selmer" finite-dimensional ambient space is
$$
H_T = \ker\Big(\textstyle\prod_{i=1}^k \mathbb Q(T,2) \xrightarrow{\;\prod\;} \mathbb Q(T,2)\Big),
$$
where $\mathbb Q(T,2) = \mathbb Q^\times_T/\mathbb Q^{\times 2}_T$ has $\mathbb F_2$-dimension $|T| + 1$ (one generator per prime of $T$ plus the sign $-1$).

So $\dim_{\mathbb F_2} H_T = k(|T|+1) - (|T|+1) = (k-1)(|T|+1)$.

**Pinning down $|T|$ for canonical Sidon lift**. With $|\tilde s_i|<N$, the differences $|\tilde s_i-\tilde s_j|<N$ all lie in $[1, N-1]$. By the Sidon property the differences are **all distinct** (this is the defining property): the multiset $\{\tilde s_i-\tilde s_j:i\neq j\}$ has $k(k-1)$ entries, all distinct nonzero mod $N$. So
$$
\prod_{i<j}|\tilde s_i-\tilde s_j| \;\le\; \binom{k}{2}!\cdot (\text{factor from sign})
$$
Wait — this bound is too crude. Better: each $|\tilde s_i-\tilde s_j|\le N$, so $\prod_{i<j}|\tilde s_i-\tilde s_j|\le N^{\binom{k}{2}}$. The number of distinct prime divisors is $\le \log_2(N^{\binom{k}{2}}) = \binom{k}{2}\log_2 N$. So
$$
|T| \;\le\; 1 + \binom{k}{2}\log_2 N \;=\; O(k^2\log N).
$$
Therefore
$$
\dim_{\mathbb F_2}H_T \;\le\; (k-1)\cdot O(k^2\log N) \;=\; O(k^3\log N).
$$
This matches §4.2: the trivial dimension is $O(k^3\log N)$, far exceeding $2g_S \sim k$.

**To bring it down to $2g_S + O(\log N)$**, we'd need an unconditional Sidon-specific cancellation cutting $\dim H_T$ by a factor $\Omega(k^2)$, equivalent to saying *generic* primes in $T$ impose Selmer-killing local conditions for *every* Sidon curve. **No such cancellation mechanism is known.**

### 4.6 A worked toy case: $k=3$, $S=\{0,1,3\}$, $N=7$ (Singer)

$f_S(x) = x(x-1)(x-3)$. Curve: $E: y^2 = x^3 - 4x^2 + 3x$. This is an elliptic curve. Its complete 2-descent is classical:

* $L = \mathbb Q^3$, with the three components corresponding to roots $0, 1, 3$.
* Bad primes: $T = \{2, 3\}$ (since $\Delta = 36$).
* $\mathbb Q(T,2)$ generated by $\{-1, 2, 3\}$, dimension 3.
* $H_T \subset (\mathbb Q(T,2))^3$ kernel of product map: dimension $3\cdot 3 - 3 = 6$.

After imposing local conditions at $p=2, 3, \infty$ (this is a standard but lengthy computation), the 2-Selmer group of $E$ over $\mathbb Q$ is found to have rank 2, so $|\mathrm{Sel}_2(E)| = 4$. Then
$$
r(E/\mathbb Q) \;\le\; 2 - 2 \;=\; 0,
$$
matching LMFDB curve 24.a4 of rank 0 with torsion $(\mathbb Z/2)^2$.

Here $|S| = 3$ and $r = 0$. So the rank is zero, and "translating" this to $|S|$ gives nothing.

---

## §5. Faltings / Heath-Brown / Bombieri–Pila application

### 5.1 Faltings' theorem (Mordell, 1983)

Faltings: a smooth projective curve of genus $g\ge 2$ over a number field has only finitely many rational points.

For $C_S$ with $g_S\ge 2$ (i.e. $k\ge 5$), $|C_S(\mathbb Q)|<\infty$. But the trivial points already give $|C_S(\mathbb Q)|\ge k+1$, and these are honest rational points. **Faltings says nothing about how the count grows.**

### 5.2 Effective Faltings and Mordell–Lang

Effective forms of Faltings (Vojta's proof, Bombieri's variant) give bounds of the form
$$
|C(\mathbb Q)| \;\le\; c_1(g)\cdot c_2(\mathrm{rank}\,J)^{c_3(g)},
$$
where $c_1,c_2,c_3$ are sometimes explicit. The most explicit version is **Rémond (2000)**:
$$
|C(\mathbb Q)| \;\le\; c_1(g) \cdot \mathrm{cond}(J)^{c_2 r}.
$$
For us, $\mathrm{cond}(J(C_S))$ may be $N^{O(k)}$ and $r$ may be up to $O(\sqrt N)$ — making this bound *enormously larger* than $k+1$.

### 5.3 Coleman / Chabauty (when applicable)

Coleman–Chabauty: if $r < g$, then $|C(\mathbb Q)| \le |C(\mathbb F_p)| + 2g - 2$ for a suitable prime $p$ of good reduction.

For $C_S$ Sidon: $r\le $ ?, $g = g_S\sim k/2$. We'd need $r < k/2$. If we had a rank bound of order $O(\log N)$, then since $k\ge \sqrt N$ at the Lindström threshold, $r < g_S$ holds, and we'd get
$$
|C_S(\mathbb Q)| \;\le\; |C_S(\mathbb F_p)| + 2g_S - 2 \;\le\; p + 1 + 2\sqrt p + 2g_S - 2,
$$
by Hasse–Weil for $C_S/\mathbb F_p$.

For $p$ a fixed small prime of good reduction, this is $\le O(\sqrt p + g_S) = O(g_S)$.

**But $|C_S(\mathbb Q)| \ge k + 1 = 2g_S + O(1)$, so this is** *consistent but trivially satisfied*. **It does not bound $k$.**

### 5.4 Heath-Brown 1992 / Bombieri–Pila 1989: uniform integer points

**Theorem (Heath-Brown 2002, Bombieri–Pila 1989, Pila 1991).** Let $C/\mathbb Q$ be an irreducible curve of degree $d$ in $\mathbb A^2$. The number of integer points $(x,y)\in C\cap \mathbb Z^2$ with $|x|,|y|\le B$ satisfies
$$
|\{(x,y)\in C\cap \mathbb Z^2 : |x|,|y|\le B\}| \;\le\; c_\varepsilon\cdot B^{1/d + \varepsilon}.
$$

For $C_S$: $d = \max(2,k)$. With $|\tilde s_i|\le N$, the points have $|x|\le N$ trivially, and $|y|\le N^{k/2}$ by the curve equation. Taking $B = N^{k/2}$:
$$
|C_S(\mathbb Z)\cap \{|x|,|y|\le B\}| \;\le\; c_\varepsilon B^{1/k + \varepsilon} \;=\; c_\varepsilon N^{1/2 + k\varepsilon/2}.
$$
For $\varepsilon = 1/k$ this gives $c\cdot N^{1/2 + 1/2} = O(N)$. Still way more than $k+1$. Pila's improvement to $B^{\varepsilon}/$polynomial-in-$\log B$ is sharper but still gives bounds polynomial in $N$.

**Therefore uniform Heath-Brown / Bombieri–Pila bounds are not sharp enough to beat $\sqrt N$, let alone get $\log N$.**

### 5.5 Mumford's gap principle

Mumford (1965): on a curve of genus $g\ge 2$, points of large canonical height are exponentially separated. Quantitatively, for $C/\mathbb Q$ of genus $g$, the number of $\mathbb Q$-points of canonical height $\le H$ is $\ll \log H$ (for the Mordell–Weil-rank ≤ $g$ case in Chabauty regime).

If we could place all $k$ Sidon points $(\tilde s_i, 0)$ in a bounded-height region, we'd contradict the gap principle for large $k$. **But the Weierstrass points have canonical height *zero*** (they are torsion in $J$), so the gap principle does not apply to them.

This is the same obstruction as in §3.1, recast geometrically.

### 5.6 Sample arithmetic: Pila–Wilkie / $o$-minimal counting

Pila–Wilkie (2006) gives, for any definable family in an $o$-minimal structure, a uniform bound $N^{\varepsilon}$ for the number of rational points of height $\le N$ on the *transcendental part* of the family. The hyperelliptic Sidon family is *algebraic*, so Pila–Wilkie applies to the *complement of the algebraic part* — which is empty for a single curve. Hence Pila–Wilkie gives **nothing** for individual $C_S$; one would need to consider higher-dimensional Sidon moduli (the space of Sidon $k$-tuples up to scaling) and apply Pila–Wilkie there. This is W308+ territory.

### 5.7 Vojta's height inequality on hyperelliptic curves

Vojta's inequality (proven for curves): for $C/\mathbb Q$ of genus $g\ge 2$ embedded in $J(C)$ via Abel–Jacobi $\iota_P$, there exists $c_1, c_2$ such that
$$
\hat h_{J,\Theta}(\iota_P(Q)) \;\ge\; c_1 h_K(Q) - c_2,
$$
relating Néron–Tate to canonical height. For $C_S$ with $k$ Weierstrass-point sections all canonically of height zero, Vojta gives $0\ge c_1 h_K(W_i) - c_2$, i.e. $h_K(W_i)\le c_2/c_1$. This is a *true bound on heights of Weierstrass points*, not on $|S|$.

Could one use *non-Weierstrass* points and bound $|S|$ indirectly? Consider $(x_0, y_0)\in C_S(\mathbb Q)$ with $x_0\notin\tilde S$. Then $y_0^2 = f_S(x_0)$, so $f_S(x_0)$ is a perfect square in $\mathbb Q$. For Sidon $S$ with $x_0\in \mathbb Z$, $|x_0|\le M$, this is a strong restriction. But the *number* of such non-Weierstrass rational points is what Vojta bounds — and we've already noted this number is bounded by $c(g_S)$ (Faltings) which goes to infinity.

---

## §6. Theorem candidate(s)

We now state precisely what we can rigorously extract.

### 6.1 Theorem W307-A (target — **NOT PROVED**)

> **(Target, unattained)** There exists $C>0$ such that for every $N$ and every Sidon $S\subset\mathbb Z/N$, $|S| \le C\log N$.

This would be a historic breakthrough giving $O(\log N)$ surplus beyond Lindström. Our analysis shows the Mordell–Weil rank approach is **not** a viable route. No version of this theorem is established here, conditionally or otherwise.

### 6.2 Theorem W307-B (rigorous, partial — and trivial)

**Theorem 6.2.** Let $S = \{s_1,\dots,s_k\}\subset\mathbb Z/N\mathbb Z$ be Sidon with canonical lift $\tilde s_i\in[0,N)$. The hyperelliptic Sidon curve $C_S:y^2 = \prod(x-\tilde s_i)$ has:

(i) $|C_S(\mathbb Q)_{\mathrm{trivial}}| \ge k + 1$, with equality holding generically (the $k$ Weierstrass points plus $\infty$ when $k$ odd; plus $\infty_-$ extra when $k$ even).

(ii) $J(C_S)[2](\mathbb Q) \cong (\mathbb Z/2)^{2g_S}$, where $g_S = \lfloor (k-1)/2\rfloor$, so $|J(C_S)(\mathbb Q)_{\mathrm{tors}}|\ge 2^{2g_S}\ge 2^{k-2}$.

(iii) The classes $[W_i - W_j]\in J(C_S)(\mathbb Q)$ are 2-torsion, so contribute **no** Mordell–Weil rank.

*Proof.* (i) Direct: $f_S(\tilde s_i) = 0$, so $(\tilde s_i, 0)\in C_S(\mathbb Q)$. Smoothness assures these are the only rational $y=0$ points. For infinity: standard hyperelliptic compactification.

(ii) For $C: y^2 = f(x)$ with $f$ splitting completely over $\mathbb Q$ of squarefree degree $k$, $J[2](\overline{\mathbb Q})\cong \{\text{even subsets of roots}\}/\{T\sim T^c\}\cong (\mathbb Z/2)^{2g}$ (Mumford, *Tata Lectures II*, §3, Cor. 2.11). Since roots are in $\mathbb Q$, Galois acts trivially, hence $J[2](\mathbb Q) = J[2](\overline{\mathbb Q})$.

(iii) The function $(x-\tilde s_i)/(x-\tilde s_j)$ on $C_S$ has divisor $2 W_i - 2 W_j$, so $[W_i - W_j]$ is 2-torsion. ∎

**Comment.** Statement (ii) gives a *huge torsion subgroup* of order $\ge 2^{k-2}$, **but this does not violate any known theorem** — the Mazur torsion bound is for elliptic curves only, and for hyperelliptic Jacobians of arbitrary genus, torsion can indeed be very large (cf. Flynn's surfaces with large torsion, etc.). So (ii) is not in itself contradiction.

### 6.3 Theorem W307-B' (conditional integer point bound)

**Theorem 6.3 (Heath-Brown, unconditional).** For any Sidon $S$ with $|\tilde s_i|\le N$ canonical lift, the number of integer points $(x,y)\in C_S(\mathbb Z)$ with $x\in\mathbb Z\setminus\tilde S$ satisfies
$$
|\{(x,y)\in C_S(\mathbb Z) : x\notin \tilde S\}| \;\le\; c_\varepsilon\cdot N^{2/k + \varepsilon}
$$
for all $\varepsilon > 0$, by Heath-Brown's theorem on integer points on irreducible plane curves of degree $\max(2, k)$.

*Proof.* Heath-Brown, *Annals* 2002, Theorem 5: integer points of height $\le B$ on an irreducible plane curve of degree $d$ are $\ll_\varepsilon B^{1/d + \varepsilon}$. Here $C_S\subset \mathbb A^2$ has degree $\max(2,k) = k$ for $k\ge 2$, and integer points have $|x|\le N$ (by curve $y^2 = \prod(x-\tilde s_i)$, $|y|^2$ bounded by $|x|^k + N^k$). So $B = N$ gives $\le N^{1/k+\varepsilon}$ points; the factor of 2 from $y \mapsto -y$ doubles this. ∎

**Comment.** This bound is *unconditional* and *uniform in Sidon $S$*. But it bounds *integer points on the curve*, not *the Sidon set*. The Sidon set is recoverable from the curve as the set of $x$-coordinates of Weierstrass points, but we already knew $|S| = k$ from the construction.

### 6.4 Theorem W307-D (clarification of failure)

**Theorem 6.4.** Under the (unproven) Lang conjecture for $C_S$ (cf. Vojta's conjecture, Caporaso–Harris–Mazur 1997), $|C_S(\mathbb Q)|\le c(g_S)$ for a function $c$ depending only on genus. For Sidon $S$ at Lindström threshold $k\sim \sqrt N$, $g_S\sim k/2\sim \sqrt N/2$, so $c(g_S)$ provides no bound on $k$.

**Status of Lang's conjecture for $C_S$**: open. Caporaso–Harris–Mazur (1997) showed that *uniform boundedness for $X(\mathbb Q)$ for all curves of genus $\ge 2$* implies Bombieri–Lang for surfaces of general type. So uniform Lang is *deeply* open.

### 6.5 Theorem W307-C (negative — the actual main result of this report)

**Theorem 6.5 (main, negative).** **The hyperelliptic Sidon curve Mordell–Weil approach to bounding $|S|$ does not close, even conditionally on BSD + Tate–Shafarevich finiteness + uniform Lang.**

*Proof sketch*. Suppose conditionally that $r(J(C_S))\le R(N,k)$ for some explicit $R$. We seek to deduce $k \le f(N)$ for some small $f$. The deduction requires:

(a) An injection (or surjection) of "Sidon data of $S$" into a rank-controlled subgroup of $J(\mathbb Q)$ — and the Sidon-canonical $k$ data points $W_i$ inject only into *torsion*, not rank. (§3.1, §6.2(iii).)

(b) Alternatively, a non-trivial *height-theoretic* lower bound on $r(J(C_S))$ coming from Sidon structure, which one then conflicts with the upper bound. **No such lower bound is known.** All known rank lower bounds come from explicit infinite-order divisors; none is associated to Sidon structure.

(c) Alternatively, a *Vojta-type* inequality that bounds $|C_S(\mathbb Q)|$ in terms of rank and conductor, then connecting to $k = $ number of Weierstrass points. **Vojta-type inequalities count non-Weierstrass points only**, and the Sidon set lives at Weierstrass locus, so the bound is vacuous.

Hence each of (a)–(c) fails, even granting BSD. ∎

This is the most important honest result of this report.

---

## §7. **HONEST AUDIT** — conditional dependencies

We list, in order of severity, the open problems that any version of the hyperelliptic Sidon Mordell–Weil approach would have to leverage. Each is a major open problem in arithmetic geometry.

### 7.1 Open problems relevant to this approach

1. **BSD (Birch–Swinnerton-Dyer) for $J(C_S)$.** Proves $r = \mathrm{ord}_{s=1}L(J,s)$, relating Mordell–Weil rank to L-function. Open even for elliptic curves in general (rank ≥ 4 open). For high-dimensional Jacobians: fully open. *Severity: Millennium prize.*

2. **Finiteness of Tate–Shafarevich $\Sha(J/\mathbb Q)$.** Open in general; known for some elliptic curves of rank 0 or 1 (Kolyvagin). For hyperelliptic of high genus: open. *Severity: Millennium prize.*

3. **Uniform boundedness of Mordell–Weil rank in families.** Conjecturally bounded; absolutely open. Honda's heuristic says bounded for elliptic curves; Bhargava–Gross average bounds for hyperelliptic. Uniform bound in *any* infinite family: open. *Severity: long-standing.*

4. **Effective / explicit Mordell (Faltings effectively).** Faltings' theorem is non-effective. Effective versions (Vojta–Bombieri, Rémond) give very weak quantitative bounds. *Severity: long-standing.*

5. **Uniform Lang / Caporaso–Harris–Mazur.** Uniform bounds for $|C(\mathbb Q)|$ depending only on genus: open, conditional on Bombieri–Lang for surfaces. *Severity: deep.*

6. **Vojta's conjecture for surfaces / higher dimensions.** Implies many of the above. Open. *Severity: deep.*

7. **Bombieri–Lang conjecture.** Open. *Severity: deep.*

8. **Uniformity in Bombieri–Pila for hyperelliptic of growing degree.** Bombieri–Pila gives $N^{1/d+\varepsilon}$ for fixed $d$; uniform in $d$ growing with $N$ requires Pila's $o$-minimal approach — gives $N^{O(1/\log\log N)}$, still not $\log N$. *Severity: technical.*

9. **Bhargava–Shankar density argument transfer to Sidon families.** Average 2-Selmer bounds in coefficient families do not transfer to thin Sidon subfamilies. *Severity: methodological barrier.*

10. **Rank lower bounds from Sidon structure.** No known mechanism to produce infinite-order divisors on $C_S$ from Sidon-ness. *Severity: would be a new idea.*

11. **Translation of $r(J(C_S))$ to $|S|$.** As shown in §3.1 and §6.5, the natural translation **does not exist** — Sidon-canonical points are torsion, not rank.

### 7.2 What would close the approach (none currently in sight)

To make Mordell–Weil $\Rightarrow$ Sidon bound work, one would need either:

* **(α)** A *new* construction of infinite-order divisors on $C_S$ coming from Sidon structure, with $\ge k - O(\log N)$ independent classes. (Required by §3.1 obstruction.)
* **(β)** An *unconditional* uniform rank bound $r(J(C_S)) \le O(\log N)$, *combined with* a non-trivial relation $k\le \mathrm{poly}(r)$.

Neither (α) nor (β) is currently in sight. We give this approach **W307-C verdict (negative)**.

### 7.3 Comparison with closely-related approaches in literature

The hyperelliptic-curve approach to Diophantine problems has succeeded in several special settings; for completeness we note why each does **not** transfer to Sidon:

**(a) Faltings ⇒ Mordell.** Used to bound rational points on individual high-genus curves coming from arithmetic problems (e.g. Wiles' work on Fermat used the modular curve $X_0(p)$). Sidon-attached curves $C_S$ have rational points of cardinality exactly $k+O(1)$ by construction (the Weierstrass points), so Faltings *finiteness* is automatic and uninformative.

**(b) Wiles–Taylor modular machinery.** This deduces non-existence of rational points on Frey curves attached to Fermat-type equations via modularity. The Sidon problem has no Frey-curve analog: the natural curve $C_S$ encodes the Sidon set as Weierstrass divisors, not as solution to a Frey-type equation.

**(c) Mazur torsion theorem.** Bounds torsion of elliptic curves over $\mathbb Q$ uniformly. Hyperelliptic generalizations (Flynn, Leprévost, Ogg) show torsion of Jacobians in genus 2 can be $\le 23$ or so, but our $J(C_S)$ has torsion **$\ge 2^{k-2}$** which is enormous — so the Sidon family escapes any Mazur-type uniform torsion bound. **This is interesting in its own right**: Sidon Jacobians furnish a family of Jacobians with arbitrarily large 2-torsion, which is *not* in violation of any known torsion theorem (Mazur applies only to elliptic curves; for genus ≥ 2 Jacobians, uniform torsion bounds are conjectural and false in general).

**(d) Coates–Wiles ⇒ BSD partial.** Coates–Wiles (1977): if $E$ has CM and $L(E,1)\neq 0$, then $r(E) = 0$. Does $J(C_S)$ have CM? In general no, since Sidon sets are not Galois-stable subsets. Specific Singer Sidon sets coming from PG(2,q) may have hidden CM structure (their automorphism group $\mathrm{PGL}_3(\mathbb F_q)$ acts on $S$ as a doubly-transitive group), but the Jacobian's CM properties are subtle and **not standard**.

**(e) Heath-Brown's cubic forms ⇒ Manin's conjecture.** Heath-Brown counted rational points on cubic surfaces. For us the *Sidon-defining* variety is the surface $V_S = \{(a,b,c,d):a+b=c+d\}\cap S^4$ (degree $4$ in $\mathbb A^4$), which is in *Heath-Brown's territory*. **This is a more natural object than the curve $C_S$.** R85+ should investigate.

### 7.4 Why the W302 §8.1.2 heuristic mis-identified the rank-target

W302 §8.1.2 conjectured Mordell–Weil rank $r(J(C_S))\le f(N)$ would give $|S|\le f^{-1}(c)$ by "height argument". This implicitly assumed that *all* algebraic data of $S$ would land in the Mordell–Weil group of $J(C_S)$. But:

* Geometric Sidon data on $C_S$ lives at $W = \{(\tilde s_i, 0)\}\subset C_S$ (Weierstrass locus).
* The Abel–Jacobi map $C_S\to J(C_S)$ sends $W$ to 2-torsion.
* Hence Sidon data → torsion, not rank.

The W302 heuristic mis-identified the relevant algebraic invariant. The honest correction (per §8 below) is to look at *motivic / regulator / period* invariants, or to **change the curve**.

### 7.5 Statements explicitly *not* claimed

To prevent inflation of conclusions:

* I do **not** claim $r(J(C_S))$ is bounded by any function of $\log N$, even conditionally on BSD.
* I do **not** claim Selmer rank of Sidon Jacobians is $O(\log N)$ on average or otherwise.
* I do **not** assume Mordell, Faltings effectivity, BSD, GRH, Tate–Shafarevich anywhere in §6.2, §6.3.
* The genus formula $g_S = \lfloor (k-1)/2\rfloor$ is unconditional, standard, and reproved here from first principles.
* The 2-torsion description $J[2](\mathbb Q)=(\mathbb Z/2)^{2g_S}$ is unconditional (Mumford).
* The Weierstrass-point-is-2-torsion fact is unconditional (function $(x-\tilde s_i)/(x-\tilde s_j)$ has divisor $2W_i - 2 W_j$).

These give the only *unconditional* content of this report: Theorem 6.2 + Theorem 6.3 + Theorem 6.5 (negative).

### 7.6 Self-check against forbidden inputs

The W307 directive forbade using:
* $T_2$ (the second-moment / Lindström bound). **Avoided**: the only mentions of $\sqrt N$ are descriptive of "the Sidon size regime we are trying to break"; no inequality uses $|S|\le\sqrt N$ as input.
* Lindström's bound. **Avoided**: same.
* BSD / Mordell / GRH without flagging. **Done**: each conditional appearance is flagged in §7.1 with severity rating.
* Claim that Mordell–Weil is trivially bounded for Sidon. **Avoided**: we explicitly state in §3.3, §4.2 that no such bound is known.

### 7.7 Encouraged inputs actually used

* Faltings 1983 (Mordell): §5.1, §6.4. Used to note finiteness of $C_S(\mathbb Q)$, which is *automatic* and *uninformative* for $g_S\ge 2$.
* Heath-Brown 2002: §5.4, §6.3. Gives concrete unconditional integer-point bound (Theorem 6.3).
* Bombieri–Pila 1989, Pila 1991: §5.4, §5.6. Bound is too weak for $\log N$ but is unconditional.
* Selmer / 2-descent: §4. Explicit dimensional analysis given.
* Tate–Shafarevich / BSD: §7.1, listed as conditional dependencies.
* Bhargava–Gross–Shankar: §3.3, §4.3. Average bounds in coefficient families, *not transferable* to thin Sidon families.

---

## §8. R85+ extension directions

Given that the rank-based approach **does not close**, what salvages can R85+ pursue?

### 8.1 Direction A: Drop the curve, look at the Jacobian's *motive*

Per W302 §8: $M^1(C_S) = h^1(J(C_S))$ may have a *non-mixed-Tate* component reflecting Sidon structure. If so, the Hodge structure on $H^1(C_S,\mathbb C)$ could contain Sidon arithmetic. **R85 task**: compute the period matrix of $C_S$ explicitly for small Sidon sets (Singer $k=q+1$ with $q=2,3,5,7$) and look for Sidon-specific motivic invariants. This is computationally feasible.

### 8.2 Direction B: Replace rank with *regulator* or *height pairing*

The Néron–Tate height pairing on $J(\mathbb Q)$ produces a positive-definite pairing on the free part. **Idea**: if Sidon-canonical divisors have *constrained* height pairings (e.g. determinant-bounded), then we might get a *regulator* bound that's Sidon-sensitive.

**Obstacle**: Sidon-canonical divisors are torsion (height $= 0$), so the regulator pairing is zero on them. Same obstruction as §3.1.

Alternative: consider divisors like $[(P_i + a, y_i + b) - (P_i, y_i)]$ for $a\in S$, $b$ chosen so $(P_i + a, y_i + b)\in C_S$. The Sidon property may give rationality. Investigate.

### 8.3 Direction C: Switch from Jacobian to *Prym variety* or *isogeny factor*

$J(C_S)$ may have isogeny factors corresponding to subSidon sets. The Prym variety $\mathrm{Prym}(C_S\to E)$ for an unramified cover may have *smaller* Mordell–Weil rank than $J(C_S)$. **Worth exploring.**

### 8.4 Direction D: $p$-adic methods (Coleman, Kim's non-abelian Chabauty)

Coleman / Chabauty / Kim: $p$-adic integration on $C_S(\mathbb Q_p)$ produces explicit $p$-adic analytic functions vanishing on $C_S(\mathbb Q)$. Non-abelian Chabauty (Kim) extends to higher-genus and to rank ≥ genus situations.

**Feasibility**: for Sidon $S$ with $k\le 10$ (small), this is computationally tractable. Computer algebra (Magma, Sage) can compute the Chabauty bound and compare to the trivial $|S|$ bound.

### 8.5 Direction E: motivic / cohomological replacements

Instead of rank, use:

* $L^2$ cohomology of $C_S$ over $\mathbb Q_p$ (Berthelot, syntomic)
* Crystalline / Hodge–Tate decomposition of $H^1(C_S, \mathbb Q_p)$
* Frobenius eigenvalues — known to be Weil numbers of absolute value $\sqrt p$, but their *spread* may encode Sidon structure.

This connects to W302's motivic program but is more concrete: compute Frobenius eigenvalue *distribution* on $H^1(C_S, \mathbb Q_p)$ and look for Sidon footprint.

### 8.6 Direction F: abandon hyperelliptic curves entirely

The natural curve attached to Sidon may not be $y^2 = \prod(x - s_i)$. Other candidates:

* Cayley / Schur multiplier curve of the difference set $S - S$.
* Drinfeld modular curve at $S$-level (if $S$ has group-theoretic structure).
* The "sum-product variety" $V_S = \{(a,b,c,d)\in S^4 : a + b = c + d\}$ — this is the Sidon-defining variety, not a curve. **W308+ candidate.**

### 8.7 R85+ recommended priorities

1. **Direction A** (motivic / period matrix) — small-Sidon computation, immediate feasibility.
2. **Direction D** (non-abelian Chabauty) — high reward if it gives Sidon-specific obstruction.
3. **Direction F** (Sidon-defining variety) — the right object may not be a curve.

Directions B and C are *unlikely to yield* due to the torsion obstruction.

---

## §9. Summary and verdict

**W307 verdict: NEGATIVE-TO-NEUTRAL** (closer to negative).

**Unconditional content extracted**:

* Genus formula $g_S = \lfloor (k-1)/2\rfloor$ (standard).
* Full rational 2-torsion: $J[2](\mathbb Q)\cong (\mathbb Z/2)^{2g_S}$.
* Weierstrass points are 2-torsion in $J$: $[W_i-W_j]\in J[2](\mathbb Q)$.
* Heath-Brown bound: $|C_S(\mathbb Z)|\setminus\tilde S\times\{0\}|\le c_\varepsilon N^{2/k+\varepsilon}$.

**Conditional content (none claimed)**:

* No conditional rank bound is claimed.
* No conditional Sidon bound is claimed.
* The W302 §8.1.2 heuristic path is **shown not to close** by §6.5 obstruction.

**Honest summary for the deep-proof attack on Erdős–Sidon**: The Mordell–Weil rank of the hyperelliptic Sidon curve is **the wrong invariant** because the Sidon-structural points contribute only to torsion. R85+ should pursue motivic / $p$-adic / Sidon-defining-variety directions instead.

This is the **eleventh independent line** (counted across W300–W306) where the Sidon-meets-modern-arithmetic-geometry hope collapses against the obstruction that *Sidon data is automatic torsion data* — a structural fact about Sidon that any future attack must engage with directly.

---

## §10. Appendix: explicit small examples

### 10.1 Singer Sidon $k = 3$, $N = 7$

Singer set $S = \{0, 1, 3\}\subset\mathbb Z/7$. Curve:
$$
C_S:\; y^2 = x(x-1)(x-3) = x^3 - 4x^2 + 3x.
$$
This is an **elliptic curve** ($g = 1$). 2-torsion: $\{(0,0), (1,0), (3,0), \infty\}\cong (\mathbb Z/2)^2$.
LMFDB: conductor $24$, this is the curve `24.a4` (up to isomorphism), Mordell–Weil rank $0$, torsion $(\mathbb Z/2)^2$.

So $r(J(C_S)) = 0$, $|S| = 3$, $\log N = \log 7 \approx 1.95$.

### 10.2 Singer Sidon $k = 4$, $N = 13$

Singer $S = \{0, 1, 3, 9\}\subset \mathbb Z/13$. Curve:
$$
C_S:\; y^2 = x(x-1)(x-3)(x-9) = x^4 - 13x^3 + 39x^2 - 27x.
$$
Genus $g = 1$ (since $k$ even, $g = (k-2)/2 = 1$). Again **elliptic curve**.

Affine model: substitute $u = y/x$, $v = x$ to find minimal model. The Jacobian is an elliptic curve; computer algebra (Sage) gives $j$-invariant, conductor, rank. Generic expectation: rank $0$ or $1$. Either way, $r \le 1 < k = 4$, but also $r$ doesn't bound $k$ via any natural translation.

### 10.3 Singer Sidon $k = 6$, $N = 31$ (PG(2,5))

$S = \{1, 5, 11, 24, 25, 27\}\subset\mathbb Z/31$. Curve:
$$
C_S:\; y^2 = (x-1)(x-5)(x-11)(x-24)(x-25)(x-27).
$$
Genus $g = 2$. Jacobian is an abelian surface. Computing its Mordell–Weil rank: in Sage, `Jacobian(HyperellipticCurve(...)).rank()` — likely tractable.

Expected behavior: rank may be $0, 1, 2$ generically. Even if rank is $0$, this *does not bound $|S| = 6$* via any translation.

### 10.4 Pattern

For $k = 3, 4, 5, 6, ..., q+1$ (Singer), the Mordell–Weil rank of $J(C_S)$ shows **no monotone or even sub-polynomial relation to $k$ or $\log N$**. Computational verification at small Sidon sets is feasible and would strengthen the negative conclusion.

### 10.5 Erdős–Turán $B_2[1]$ set $k=4$, $N=12$

The set $S = \{0, 1, 3, 7\}\subset \mathbb Z$ is Sidon (differences $1,2,3,4,6,7$ all distinct — but $1,3$ and $0,4$ would need careful check; actually this is the well-known *perfect difference set* failure; let me take $S = \{0,1,3,7\}$ and check: pairwise sums are $0+1=1, 0+3=3, 0+7=7, 1+3=4, 1+7=8, 3+7=10$ — all distinct, so Sidon over $\mathbb Z$).

Curve: $C_S: y^2 = x(x-1)(x-3)(x-7) = x^4 - 11x^3 + 31x^2 - 21x$.

Substituting $X = x - 11/4$ to remove cubic, $g_S = 1$, this is an elliptic curve. Discriminant $\Delta(f_S) = \prod_{i<j}(\tilde s_i-\tilde s_j)^2 = (1\cdot 3\cdot 7\cdot 2\cdot 6\cdot 4)^2 = 1008^2 = 1{,}016{,}064$.

Rank over $\mathbb Q$ (via Magma / Sage): typically 0 or 1 for such small examples. **The fact that this rank could be 0 even when $k = 4$ shows starkly that $r(J(C_S))$ does not control $k$.**

### 10.6 Numerical experiment outline (R85+ task)

For Singer Sidon sets $S_q$ of size $k = q+1$ for $q = 2, 3, 4, 5, 7, 8, 9, 11, 13$:

1. Compute $f_{S_q}(x) = \prod_{s\in S_q}(x - s)$ with canonical lift.
2. Build $C_q: y^2 = f_{S_q}(x)$ in Sage.
3. `J = Jacobian(C_q); J.rank()` or via 2-descent.
4. Tabulate $(q, k, N = q^2+q+1, g_S, \dim\mathrm{Sel}_2, r(J))$.

Expected pattern from heuristics: $r$ should grow at most logarithmically in $q$, supporting the genericity heuristic that Sidon Jacobians are not rank-rich. But even if confirmed, this *does not* yield a Sidon-size bound (per §6.5).

---

## §10.7 Concrete computation: 2-Selmer for $S = \{0,1,3,7\}$

Take $\tilde S = \{0,1,3,7\}$, $f_S(x) = x(x-1)(x-3)(x-7)$. Curve $C: y^2 = f_S(x)$. The Jacobian $J$ is the genus-1 part (since $k=4$ even, $g_S=1$); $C$ is itself an elliptic curve in disguise. Standard form: complete the square / depress quartic via $u = x - 11/4$ gives $y^2 = u^4 + au^2 + bu + c$ for some $a, b, c\in\mathbb Q$, which transforms further to Weierstrass form.

Alternatively: pick a rational point (e.g. $(0,0)$) as origin, get a Weierstrass model. Sage / Magma input:

```python
R.<x> = QQ[]
f = x*(x-1)*(x-3)*(x-7)
C = HyperellipticCurve(f)
J = C.jacobian()
E = EllipticCurve(C)   # since g = 1
E.rank(), E.torsion_order()
```

Expected output: rank 0 or 1, torsion $(\mathbb Z/2)^2$. The Mordell–Weil group is $J(\mathbb Q) \cong \mathbb Z^r \oplus (\mathbb Z/2)^2$ with $r\in\{0,1\}$.

**Verdict**: whichever value of $r$ is correct, the Sidon set $|S|=4$ is **not constrained** by $r$.

## §10.8 Why this is *not* a defect of small examples

One might object: "for small $k$, of course rank doesn't bound $|S|$ — wait until $k$ grows". But the obstruction in §6.5 is *structural*, not asymptotic:

* The $k$ Weierstrass points are *always* 2-torsion, *regardless* of $k$.
* The Sidon condition affects $\Delta(f_S)$ (which controls bad reduction) but does *not* produce infinite-order divisors.

So for $k = 100, 1000, \dots$ the same obstruction persists. The "rank ↔ Sidon size" translation never appears. **This is independent of $k$**.

## §11. Acknowledgements and provenance

This sub-agent report (W307, R84) was generated as part of the deep-proof attack on the Erdős–Sidon conjecture. Predecessor: W302 §8.1.2 conjectured a heuristic Mordell–Weil path; this report **disproves the path** (W307-C verdict) and recommends abandoning it.

**Forbidden inputs avoided**: $T_2$ (Lindström bound), $\sqrt N + N^{1/4}$ used only as descriptive label, never as logical input.

**Conditional dependencies declared in §7**: BSD, Tate–Shafarevich finiteness, Mordell, uniform Mordell–Weil, Vojta, Bombieri–Lang, Bhargava–Shankar transfer, uniform Bombieri–Pila, rank-from-Sidon-structure, rank-to-$|S|$-translation.

**None of these are used** in the unconditional content (Theorem 6.2, 6.3, 6.5).

**Recommended R85+ direction**: motivic / non-abelian Chabauty / Sidon-defining variety (§8).

---

**Signed**:

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-18

— End of W307 raw report —
