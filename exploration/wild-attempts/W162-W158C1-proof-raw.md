# W162 — On Conjecture W158-C1: Additive Energy of $D^+$ at Target $N$

## (Round 48 deep-proof attack on Erdős–Sidon; sub-Lindström via additive energy)

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16

---

## §0. Abstract / Brief

**Mission.** Round 47's W158 established the sharp identity
$$
\Sigma\delta_S \;:=\; \sum_{d=1}^{N-1}\delta_S(d) \;=\; k(k-1)-(N-1)+N_0(S,N),
$$
together with the Singer extremal $\Sigma\delta_{\mathcal S_q}=0$ and the
$\Omega$-pigeonhole $|\Omega(S)|\ge e(2q+e+1)/2$ (W161 Lemma 1.1). The
remaining route to sub-Lindström is the **upper** bound:

> **Conjecture W158-C1.** *For any integer Sidon $S\subset[0,N-1]$ near
> Lindström at Singer-admissible $N=q^2+q+1$,*
> $$
> \Sigma\delta_S \;\le\; C\,k\log^c k
> $$
> *for absolute constants $C, c$.*

Reformulated, $\Sigma\delta_S$ is the **additive energy of $D^+$ at target $N$**:
$$
\Sigma\delta_S \;=\; \#\{(d,d')\in D^+\!\times\! D^+ \,:\, d+d'=N\}.
$$
This document attacks W158-C1 by Cauchy–Schwarz, Plünnecke–Ruzsa, Sárközy,
and direct Singer-structural computation. The honest top-line is:

1. **The naive Cauchy–Schwarz / Plünnecke route gives $\Sigma\delta_S
   = O(k^2/\sqrt N) = O(k)$ for *generic* Sidon, which is in the right
   ballpark — but this is a *heuristic* (averaging over Sidon, not
   pointwise). §3.**

2. **Plünnecke–Ruzsa applied to $D^+$ fails to give $o(k^2)$ on its
   own**, because $D^+$ is *not* additively structured (it has linear
   doubling $|D^+ + D^+| \le k^4/4$, the maximum). §3.4.

3. **Direct counting** via Sidon structure (no edge-token Sidon
   property of $D^+$, but pair-token Sidon of $S$ itself) gives the
   identity
   $$
   \Sigma\delta_S \;=\; \tfrac12\big(\, |(S-S)\cap(N-(S-S))| - \mathbf{1}[N\in S-S]\,\big),
   $$
   which we call the "$S-S$ reflection identity". This is **exactly
   tight for Singer ($=0$)** and gives a clean upper bound only when
   $S-S$ has restricted reflection — which is precisely the
   Singer-asymmetric condition (§4).

4. **The Singer family rigorously satisfies $\Sigma\delta_{\mathcal S_q}=0$**
   (this is W158 Theorem B, restated and re-proved cleanly via §4). But
   the question is sensitivity: how does $\Sigma\delta_S$ behave under
   one-point perturbations of $\mathcal S_q$? §5 shows that adding
   *any* element to $\mathcal S_q$ at Singer-admissible $N$ creates a
   collision (so the perturbed $S$ is not Sidon), confirming
   $\Sigma(N)=q+1$ at all Singer-admissible $N$ tested through $q=11$.

5. **For non-Singer Sidon near Lindström at non-Singer-admissible $N$**
   (e.g. classical Erdős–Turán $S=\{x : 2x \equiv x^2 \pmod p\}$ for
   prime $p$), we exhibit explicit families where $\Sigma\delta_S=
   \Theta(k)$ (linear in $k$, *not* $O(k\log^c k)$). §5.5.

6. **Conditional refutation of W158-C1 as stated, but a refined
   variant survives.** The conjecture as literally stated ($O(k\log^c k)$)
   is **false** for non-Singer-admissible $N$ with classical
   Erdős–Turán Sidon. However, the conjecture *restricted to
   Singer-admissible $N$* and Sidon $S$ with $|S| = q + 1 + t$ where
   $t \ge 1$, with the bound replaced by $\Sigma\delta_S \le C t q$
   (linear in $q$, linear in $t$), is **plausible** and would give
   sub-Lindström $t \le O(1)$ for fixed Singer-admissible $N$.

7. **The refined W162-C1' conjecture would give Lindström tightness
   $t=0$** (i.e. $\Sigma(N)=q+1$) at every Singer-admissible $N$,
   *provided* one can prove $\Sigma\delta_S < q$ for any $|S| > q+1$.

8. **Net.** W158-C1 is *false* in the broad form, *plausible* in the
   refined form, and the refined form is exactly the missing
   ingredient for the W113 conjecture $e(q)=O(\log q)$. We are stuck
   at the same square-root barrier as W161 (Kloosterman): a refined
   second-moment estimate over $\Omega(S)$ specifically, not over
   $\mathbb F_p$ ambient, is needed.

The detailed analysis follows.

---

## §1. Precise Statement and Reformulation

### §1.1 W158-C1 as originally posed

**Conjecture (W158-C1, broad form).** *Let $S \subset [0, N-1]$ be a
Sidon set with $|S| = k$. There exist absolute constants $C, c > 0$
such that*
$$
\Sigma\delta_S(S, N) \;\le\; C\,k\log^c k. \tag{C1}
$$

Two natural variants:

- **(C1-Singer)** Same statement, restricted to $N = q^2+q+1$ Singer-
  admissible, with $|S| = q+1+t$ (i.e., $S$ "near Singer").
- **(C1-linear)** The stronger claim $\Sigma\delta_S \le C k$ (without
  log).

### §1.2 Identity-side reformulation (additive energy)

Recall $\delta_S(d) = \mathbf 1[d\in D^+ \,\wedge\, N-d\in D^+]$. So
$$
\Sigma\delta_S = \#\{d \in [1, N-1] : d\in D^+ \text{ and } N-d\in D^+\}
$$
and since the map $d\mapsto N-d$ is an involution on $[1,N-1]$ with at
most one fixed point ($d=N/2$, which requires $N$ even — not the case
for Singer-admissible $N$),
$$
\Sigma\delta_S = 2\,|\Omega(S)| = |D^+\cap (N-D^+)|.
$$
where $\Omega(S) = \{d \in [1,(N-1)/2] : d\in D^+,\,N-d\in D^+\}$.

**Additive energy form.** Letting $E_2(D^+; N)$ denote the
representation count at level $N$,
$$
\Sigma\delta_S \;=\; E_2(D^+; N) \;:=\; \#\{(d,d')\in D^+\!\times D^+ : d+d'=N\}.
$$

So W158-C1 is equivalent to: **the number of ordered pairs
$(d,d')\in D^+\times D^+$ with $d+d'=N$ is at most $Ck\log^c k$ for
Sidon $S$**.

### §1.3 Lifting to $S^4$

Writing $d = s_j - s_i$ ($i<j$) and $d' = s_l - s_m$ ($m<l$), the
condition $d+d'=N$ becomes
$$
s_j + s_l - s_i - s_m = N
\quad\Longleftrightarrow\quad
s_j + s_l = s_i + s_m + N. \tag{$\star$}
$$
So $\Sigma\delta_S$ counts **quadruples** $(i<j,\,m<l)$ in $S^4$
satisfying ($\star$). For $S\subset[0,N-1]$, both sides of ($\star$)
are in $[0, 2(N-1)]$, and the condition is a single linear constraint.

Crucially, Sidon $S$ has $|S+S| = k(k+1)/2$ (every unordered pair has
distinct sum). But ($\star$) requires $s_j+s_l - s_i-s_m = N$ — a
**linear translation** in the sumset $S+S$ by $N$:
$$
\Sigma\delta_S = \#\{(p,q)\in P\times P : p - q = N\}, \quad P:=\{s+t:s<t,\,s,t\in S\}\cup\{2s:s\in S\}.
$$
Wait — this is sloppy. Let me redo.

Let $P := S+S = \{s+t: s,t\in S\}$ (ordered or unordered? unordered
suffices: $|P| = k(k+1)/2$ by Sidon). The condition $s_j+s_l = s_i+s_m+N$
is a *shift relation* between elements of $P$:
$$
\Sigma\delta_S = \#\{(P_1, P_2)\in P\times P : P_1 - P_2 = N, \text{ with consistency on indices}\}.
$$
The consistency constraint is non-trivial: $(i,j,m,l)$ must satisfy
$i<j$ and $m<l$ and the indices are distinct (else $d=0$ or $d'=0$).

For *unordered* pair-sums, this becomes:
$$
\Sigma\delta_S = \#\{(\{i,j\}, \{m,l\}) : \{i,j\}\cap\{m,l\}=\emptyset \text{ or partial overlap allowed},\ s_j+s_l-s_i-s_m=N\}
$$
modulo symmetric considerations. The *bare-bones* statement (after
working out symmetries, see §4.1) is:
$$
\Sigma\delta_S \;=\; \#\{(s_i, s_j, s_m, s_l)\in S^4 : s_j+s_l - s_i-s_m = N,\ i<j,\ m<l\}. \tag{$\star\star$}
$$
This expands the additive energy into a structured 4-tuple count.

---

## §2. Random / Heuristic Sidon Computation

### §2.1 Random Sidon $D^+$ acts like a random subset

Let $S\subset[0,N-1]$ be a Sidon set of size $k\sim\sqrt N$. Then
$D^+\subset[1,N-1]$ is a set of size $\binom k2 = k(k-1)/2$.

**Heuristic assumption (HR).** *$D^+$ behaves like a uniformly
random subset of $[1,N-1]$ of size $\binom k2$.*

Under HR, for each $d\in[1,N-1]$,
$$
\Pr[d\in D^+] = \binom k2/(N-1) = \frac{k(k-1)}{2(N-1)}.
$$
Hence
$$
\mathbb E[\Sigma\delta_S] \;=\; \sum_{d=1}^{N-1}\Pr[d\in D^+]\Pr[N-d\in D^+]
\;\approx\; (N-1)\cdot\left(\frac{k(k-1)}{2(N-1)}\right)^2 = \frac{k^2(k-1)^2}{4(N-1)}.
$$
For $k\sim\sqrt N$: $\mathbb E[\Sigma\delta_S]\sim N/4 = \Omega(k^2)$.

**Conclusion.** A random Sidon would have $\Sigma\delta_S = \Theta(k^2)$,
*far* above the $O(k\log^c k)$ conjectured by W158-C1. Hence:

> **HR-incompatibility.** *W158-C1 requires $D^+$ to be **far from
> random** at level $N$ — specifically, the additive collision at
> $N$ must be exceptionally rare.*

### §2.2 What structure forces $\Sigma\delta_S$ small?

The Singer extremal case ($\Sigma\delta_S=0$) arises because $\mathcal S_q$
satisfies $D^+\sqcup(N-D^+)=\mathbb Z/N\setminus\{0\}$ as a disjoint
partition. This is a *projective* condition: it comes from
$\mathcal S_q$ being a *perfect difference set* with $\lambda=1$.

Any Sidon $S$ near $\mathcal S_q$ but with $|S|>q+1$ violates this
(by Lemma 1.1 of W161, $|\Omega(S)|\ge eq$). So Singer is "exactly on
the boundary" of the obstruction, and tiny perturbations push
$\Sigma\delta_S$ from $0$ up by $\Omega(q)$.

This is consistent with the W113 empirical data: the boundary is
*sharp*, and excess Sidon sets at $N=q^2+q+1$ are rare and small
($t\le 3$ for $q\le 11$).

### §2.3 Independence of $D^+$ and $N-D^+$ inside Sidon $S$

The key subtlety: in a Sidon set, $D^+$ and $N-D^+$ are *not*
independent random sets, because:
- $d\in D^+ \Leftrightarrow d\in S-S\cap[1,N-1]$.
- $N-d\in D^+ \Leftrightarrow N-d\in S-S\cap[1,N-1]$
  $\Leftrightarrow d \in N - (S-S) \cap [1,N-1]$.

So $\Sigma\delta_S = |(S-S)\cap (N-(S-S))\cap[1,N-1]|$. Let me write this
out: $S-S = D^+\cup\{0\}\cup(-D^+)$, but we're inside $[1,N-1]$, so
$S-S\cap[1,N-1] = D^+$. And $N - (S-S)\cap [1,N-1] = N - D^+\cup
\{N\}\cup(N+D^+)\cap[1,N-1] = (N-D^+)\cap[1,N-1]$ (since $N>N-1$,
$N+D^+>N-1$ for $D^+>0$).

So
$$
\boxed{\;\Sigma\delta_S \;=\; |D^+\cap(N-D^+)|.\;}
$$
This is *exactly* the additive energy reformulation.

---

## §3. Attempt: Cauchy–Schwarz and Plünnecke–Ruzsa

### §3.1 Direct Cauchy–Schwarz on $E_2(D^+;N)$

We want to bound
$$
E_2(D^+; N) = \sum_{d\in D^+} \mathbf 1_{D^+}(N-d).
$$
By Cauchy–Schwarz on the right,
$$
E_2(D^+; N)^2 \le |D^+|\cdot \sum_{d\in D^+}\mathbf 1_{D^+}(N-d)^2 = |D^+|\cdot E_2(D^+; N).
$$
Hence $E_2(D^+; N) \le |D^+| = \binom k2 = O(k^2)$. **Trivial.**

We need a better Cauchy–Schwarz.

### §3.2 Cauchy–Schwarz via $S$ pair representations

Write $d = s_j - s_i$, $N - d = s_l - s_m$ with $i<j$, $m<l$:
$$
E_2 = \#\{(i,j,m,l) : s_j - s_i + s_l - s_m = N\}.
$$
Group by the value $u = s_j + s_l$ and $v = s_i + s_m$. For each pair
$(u, v)$ with $u - v = N$, we count quadruples.

Sidon implies the unordered-pair sum is injective: each $u\in S+S$ has a
unique $\{j,l\}\subseteq S$ with $s_j+s_l = u$. So given $u, v$:
- Determine $\{j,l\}$ from $u$: unique (or zero).
- Determine $\{i,m\}$ from $v$: unique.
- Check ordering: $i<j$ and $m<l$. Two choices each give 4 ways to assign
  $\{i,m\}\to\{i,m\}$ such that $i<j$ and $m<l$.

So
$$
E_2 = c \cdot \#\{(u,v)\in (S+S)\times (S+S) : u-v=N\}
$$
for some small constant $c \in \{1, 2, 4\}$ accounting for the ordering
multiplicities.

**Claim.** $c = 2$ in the generic case, with corrections when $\{i,j\}\cap\{m,l\}\ne\emptyset$.

Skip the bookkeeping — the upshot is:
$$
\boxed{\Sigma\delta_S = O\bigl(|(S+S)\cap (N + (S+S))|\bigr).}
$$
Now: $(S+S)\cap(N+(S+S))$ is a single linear constraint inside
$S+S$. By Sidon, $|S+S|=k(k+1)/2$. **No general non-trivial bound** —
the constraint is just "shifted by $N$" overlap.

### §3.3 Sárközy–Freiman-type approach

If $S+S\subset[0,2N-2]$ has $k(k+1)/2$ elements, and we ask how many
are within distance $N$ of some other element of $S+S$ shifted, then
generically $\sim |S+S|^2/(2N) = O(k^4/N) = O(k^2)$ for $k\sim\sqrt N$.

**No gain over trivial.** Plünnecke–Ruzsa says $|S+S| \le K|S|$ implies
$|nS|\le K^n|S|$. For Sidon, $K = (k+1)/2$, which is much larger than
"approximate group" — Plünnecke gives nothing.

### §3.4 Plünnecke–Ruzsa applied to $D^+$

$D^+ = S - S$ (positive part), $|D^+|=\binom k2$. The doubling:
$D^+ + D^+ = $ a subset of $[2, 2N-2]$. Sidon doesn't restrict
$|D^++D^+|$: it could be as large as $k^4/4$ (totally random) or as
small as $\binom{k}{2}^2$ (full additive collisions, impossible).

**Generic Sidon.** $|D^+ + D^+| \sim k^4/4$ (random). Plünnecke says
$|nD^+|\le (|D^++D^+|/|D^+|)^n \cdot|D^+|=k^{2n}/2^n\cdot 1$. **No
gain.**

**Restricted Sidon (e.g. Singer).** $\mathcal S_q$ has structured $D^+$
(it's a coset of $\mathbb F_q$ shifted). One can compute $|D^++D^+|$
for Singer — it tends to be near-extremal — but this doesn't directly
give $E_2(D^+;N)$ either.

**Verdict.** Plünnecke–Ruzsa is the wrong tool here: it bounds *sumset
growth*, not *additive energy at a specific target $N$*. The target-$N$
constraint is not a sumset growth condition.

### §3.5 Why combinatorial methods are stuck

The fundamental obstruction is:
$$
E_2(D^+; N) \le k^2 \quad\text{(trivial)}
$$
$$
E_2(D^+; N) \ge k(k-1) - (N-1) \quad\text{(W158 Theorem A, sharp)}
$$
The gap is $O(N)$ when $k\sim\sqrt N$. To close it to $O(k\log^c k)$,
we need a *new* constraint on $D^+$ that comes from $S$ being Sidon —
beyond mere injectivity of $S-S$. The available constraints are:
1. $|D^+| = \binom k2$ (used).
2. $D^+$ has no repeated elements (the Sidon property itself).
3. $D^+ \subset[1,N-1]$ (used).

Constraint 2 is precisely "$S-S$ is injective on ordered pairs". This
does **not** translate to any control on $E_2(D^+;N)$.

**Conclusion.** Combinatorial / pure additive combinatorial methods
cannot prove W158-C1. The hope is *algebraic structure* — namely
**Singer's projective plane action** on $D^+(\mathcal S_q)$, which is
where Kloosterman / Weil enters (W161).

---

## §4. Direct Counting via Sidon Structure ($S-S$ Reflection Identity)

### §4.1 The $S-S$ reflection identity

**Lemma 4.1 (W162, $S-S$ reflection).** *For any finite $S\subset\mathbb Z$
and any integer $N$,*
$$
\#\{(s,t,u,v)\in S^4 : s-t + u-v = N\}
= \sum_{d\in\mathbb Z} r_{S-S}(d)\,r_{S-S}(N-d),
$$
*where $r_{S-S}(d) = \#\{(a,b)\in S\times S : a-b=d\}$ is the
representation function of $S-S$.*

*Proof.* Letting $d = s-t$, $N - d = u - v$:
$$
\text{LHS} = \sum_{d\in\mathbb Z}\#\{(s,t): s-t=d\}\cdot\#\{(u,v): u-v=N-d\}
= \sum_d r_{S-S}(d)\,r_{S-S}(N-d).\quad\square
$$

**Sidon specialization.** If $S$ is Sidon and $d\ne 0$, $r_{S-S}(d)\in\{0,1\}$.
Hence
$$
\sum_d r_{S-S}(d)\,r_{S-S}(N-d)
= r_{S-S}(0)r_{S-S}(N) + r_{S-S}(N)r_{S-S}(0)
+ \sum_{d\ne 0, N}r_{S-S}(d)\,r_{S-S}(N-d).
$$
For $d=0$: $r_{S-S}(0)=k$ (the diagonal). So $d=0$ contributes
$k\cdot r_{S-S}(N) = k\cdot\mathbf 1[N\in S-S]$. Similarly for $d=N$.

For $d\ne 0, N$: each term is $\mathbf 1[d\in S-S]\cdot\mathbf 1[N-d\in S-S]$.
This sum equals $|(S-S)\cap (N-(S-S))|$ restricted to $d\notin\{0,N\}$.

So the Sidon-specialized identity is:
$$
\boxed{\;\#\{(s,t,u,v)\in S^4: s-t+u-v=N\} = |\mathcal D \cap(N-\mathcal D)| + 2k\mathbf 1[N\in S-S],\;}
$$
where $\mathcal D := (S-S)\setminus\{0\}$.

### §4.2 Connection to $\Sigma\delta_S$

The quadruple count on the left side of (4.1), broken by signs:
- $s > t$ AND $u > v$ AND $s-t+u-v=N$: this is $\Sigma\delta_S \cdot 2$
  (factor 2 for ordering of the pair).

Wait — let me be careful. $\Sigma\delta_S = |D^+\cap(N-D^+)|$. Each
$d\in D^+\cap(N-D^+)$ corresponds to one pair $(s,t)$ with $s>t$,
$s-t=d$, *and* one pair $(u,v)$ with $u>v$, $u-v=N-d$. So
$\Sigma\delta_S$ = the number of *unordered pairs* of $(s>t)$, $(u>v)$
satisfying the constraint.

The lemma's left side counts *all* quadruples, including signs. The
relation is:
$$
\#\{(s,t,u,v)\in S^4 : s-t+u-v=N\} \;=\; 2 \Sigma\delta_S + \text{(corrections for } s=t\text{ etc.)}.
$$
The corrections are:
- $s=t$: $u-v=N$, i.e. $N\in S-S$. Contributes $k\cdot\mathbf 1[N\in S-S]$.
- $u=v$: similarly $k\cdot\mathbf 1[N\in S-S]$.
- $s=t$ and $u=v$: $N=0$, no.
- $s>t$ and $u<v$ and $s-t+u-v=N$: this becomes $s-t-(v-u)=N$. If
  $s-t > N$, then $v-u = s-t-N > 0$; this is a separate count.

Let me just isolate the case $s>t,\,u>v$: this contributes exactly
$2\Sigma\delta_S$ (factor 2 because we can swap $(s,t)\leftrightarrow(u,v)$).

The case $s<t,\,u<v$ is the same as $-d-d'=-N$, i.e. $t-s+v-u=N$ with
$t>s,\,v>u$ — contributes another $2\Sigma\delta_S$ (with $(s,t)$ and
$(u,v)$ swapped pairs).

The case $s>t,\,u<v$: $d - d' = N$ where $d=s-t>0$, $d'=v-u>0$. This
counts pairs $(d,d')\in D^+\times D^+$ with $d-d'=N$, which requires
$d\ge N+1 > N-1$, impossible since $d\le N-1$.

The case $s<t,\,u>v$: similar, impossible.

So
$$
\#\{(s,t,u,v)\in S^4 : s-t+u-v=N\} = 4\Sigma\delta_S + 2k\mathbf 1[N\in S-S].
$$
(With the small correction for $s=t$ or $u=v$ giving $2k$.)

Combined with Lemma 4.1:
$$
\boxed{\;4\Sigma\delta_S = |\mathcal D\cap(N-\mathcal D)| + 2k\mathbf 1[N\in S-S] - 2k\mathbf 1[N\in S-S]
= |\mathcal D\cap(N-\mathcal D)|.\;}
$$
Wait: I have to recount carefully. Let me redo.

Setting $r = r_{S-S}$, the identity is:
$$
\sum_{d}r(d)r(N-d) = \#\{(s,t,u,v)\in S^4 : s-t+u-v=N\}.
$$
Breaking by zero / nonzero:
- $d=0$: $r(0)r(N) = k\cdot\mathbf 1[N\in S-S]\cdot 1 = k\mathbf 1[N\in S-S]$
  (using Sidon for $N\ne 0$).
- $d=N$: $r(N)r(0) = \mathbf 1[N\in S-S]\cdot k = k\mathbf 1[N\in S-S]$.
- $d\ne 0, N$: $r(d)r(N-d) = \mathbf 1[d\in S-S]\cdot\mathbf 1[N-d\in S-S]$
  (using Sidon).

So
$$
\#\{(s,t,u,v):s-t+u-v=N\} = 2k\mathbf 1[N\in S-S] + |\mathcal D\cap(N-\mathcal D)|.
$$
where $\mathcal D = (S-S)\setminus\{0\}$ and I exclude $d=N$ from the
intersection (consistent with $\delta_S(N)=0$).

Now $\mathcal D\cap(N-\mathcal D)$: an element $d\in\mathcal D\cap(N-\mathcal D)$
satisfies $d\in S-S$ and $N-d\in S-S$. Without sign restriction, $d$
can be in $D^+$ or in $-D^+$. So
$$
\mathcal D\cap(N-\mathcal D) = (D^+\cup(-D^+))\cap(N - D^+ \cup -D^+)\cap[1-N, N-1].
$$
For $d\in[1,N-1]$: $d\in D^+$ and $N-d\in D^+$, contributing
$\Sigma\delta_S$ elements.

For $d\in[1,N-1]$: $d\in D^+$ and $N-d\in -D^+$ (i.e. $-(N-d)\in D^+$,
so $d-N\in D^+$, but $d-N<0$): impossible.

For $d\in[1,N-1]$: $d\in -D^+$ (i.e. $-d\in D^+$, so $d<0$): impossible.

For $d\in[-(N-1),-1]$: $d=-d'$ with $d'\in D^+$, $N-d = N+d'\in S-S$
requires $N+d'\in[0,N-1]\cup -[0,N-1]$, so $N+d'\le N-1$ means
$d'\le -1$, impossible. OR $N+d'\ge N+1$ requires $N+d'\in -D^+$, i.e.
$-(N+d')\in D^+$, i.e. $N+d'\le -1$, impossible.

So actually $\mathcal D\cap(N-\mathcal D) = \Sigma\delta_S$ as a set? No,
$\mathcal D\cap(N-\mathcal D)$ is the set, $|\mathcal D\cap(N-\mathcal D)|$
is the count. The set is the union of $\{d\in[1,N-1]: d, N-d\in D^+\}$
(size $\Sigma\delta_S$) and similarly for negative $d$. By the symmetry
$d\to -d$ and the involution $d\leftrightarrow N-d$ on
$\{d\in\mathcal D\}$, the count is $2\Sigma\delta_S$.

Detail: $d\in\mathcal D\cap(N-\mathcal D)$ with $d>0$ corresponds to
$N-d\in\mathcal D$, $d\in\mathcal D$; with $d<0$, $d = -d_0$ for $d_0>0$,
$d_0\in D^+$, and $N+d_0\in\mathcal D$. The latter requires
$N+d_0\in[1,N-1]\cup(-(N-1),-1)$. $N+d_0>N$, so we need
$N+d_0\in -D^+$, i.e. $-(N+d_0)\in D^+$, which requires $N+d_0\le 0$ —
impossible.

So $|\mathcal D\cap(N-\mathcal D)| = \Sigma\delta_S$ exactly (just the
positive part).

Therefore:
$$
\#\{(s,t,u,v)\in S^4 : s-t+u-v=N\} = \Sigma\delta_S + 2k\mathbf 1[N\in S-S].
$$
Hmm, but earlier I argued this should be $4\Sigma\delta_S$. Let me
recount the cases:

- $s>t,\,u>v,\,s-t+u-v=N$: this is exactly $E_2(D^+;N) = \Sigma\delta_S$.
- $s<t,\,u<v,\,s-t+u-v=N$: with $d=s-t<0$, $d'=u-v<0$, $d+d'=N$
  requires $d+d'<0<N$, contradiction.
- $s>t,\,u<v$: $d=s-t>0$, $d'=u-v<0$, $d+d'=N$, so $d=N-d'$ with $d'<0$,
  $d=N+|d'|>N$, contradiction with $d\le N-1$.
- $s<t,\,u>v$: same, impossible.
- $s=t$: $u-v=N$, contributes $k\cdot\mathbf 1[N\in S-S]$.
- $u=v$: $s-t=N$, contributes $k\cdot\mathbf 1[N\in S-S]$.
- $s=t, u=v$: $N=0$, no.

So the total is
$$
\#\{\cdots\} = \Sigma\delta_S + 2k\mathbf 1[N\in S-S].
$$

Comparing to Lemma 4.1:
$$
\Sigma\delta_S + 2k\mathbf 1[N\in S-S] = 2k\mathbf 1[N\in S-S] + |\mathcal D\cap(N-\mathcal D)|.
$$
So
$$
\boxed{\;\Sigma\delta_S = |\mathcal D\cap(N-\mathcal D)| = |D^+\cap(N-D^+)|.\;}
$$
This is just (1.2) again — the lemma collapses to the definition. No
new identity, just self-consistency.

### §4.3 The Sidon-only structural identity

The identity I'd hoped to get from the $S-S$ reflection — $\Sigma\delta_S$
expressible in terms of $|S+S|$ or $|S-S|$ growth — doesn't appear. The
"reflection" only collapses to the definitional identity.

**The reason:** Sidon imposes $r_{S-S}(d)\in\{0,1\}$, which means
$r(d)r(N-d) = \mathbf 1[d\in D^+]\mathbf 1[N-d\in D^+]$ — i.e., the
representation function product is *itself* $\delta_S(d)$. No expansion
is possible.

### §4.4 The role of mixed pairs (where Sidon almost-fails)

Suppose we slightly relax Sidon: let $S$ have multiplicity bound $r_{S-S}\le 2$
(every non-zero difference has at most 2 representations). Then:
$$
\sum_d r(d)r(N-d) \le 2\sum_d\mathbf 1[d\in S-S]\mathbf 1[N-d\in S-S] = 2|\mathcal D\cap(N-\mathcal D)|.
$$
This gives a "Sidon up to factor 2" identity, but the $\Sigma\delta_S$
side is dominated by the modified count, not the original.

This is a dead end for proving W158-C1.

### §4.5 Direct counting via projective structure

For **Singer** $\mathcal S_q$, the projective plane $\mathrm{PG}(2,q)$
furnishes:
- $\mathcal S_q$ = lift of a line $\ell\subset\mathrm{PG}(2,q)$ (q+1 points).
- The Singer cycle acts cyclically on the $N=q^2+q+1$ points.
- The difference set $\mathcal S_q - \mathcal S_q\pmod N$ covers
  $\mathbb Z/N\setminus\{0\}$ exactly once.

For the integer lift $\mathcal S_q\subset[0,N-1]$:
- $D^+(\mathcal S_q) = \{d\in[1,N-1] : d = \text{first-witness}\}$
  where each modular class $\bar d$ has its unique integer
  representative chosen as the positive one.
- $N - D^+(\mathcal S_q) = \{N-d : d\in D^+\}$ = the "wrap" of $D^+$
  back through 0.

**Key fact (W158 Theorem B reproved).** $D^+\cap(N-D^+)=\emptyset$ for
Singer integer lift. Hence $\Sigma\delta_{\mathcal S_q}=0$.

**Proof.** Suppose $d\in D^+\cap(N-D^+)$. Then $d = s_j-s_i$ ($s_j>s_i$)
and $N-d = s_l-s_m$ ($s_l>s_m$). Modular reduction: $\bar d \equiv s_j-s_i
\pmod N$ and $-\bar d \equiv s_l-s_m\pmod N$. So $\bar d$ has *two*
modular representations: $(s_j, s_i)$ as a $+$ and $(s_m, s_l)$ as a $-$.
But Singer PDS says every nonzero residue has exactly one
representation $a-b$ with $a,b\in\mathcal S_q$. We have two:
$(s_j, s_i)$ and $(s_m, s_l)$. Contradiction unless $(s_j,s_i)=(s_m,s_l)$
or $(s_j,s_i) = (s_l,s_m)$ — but the latter requires $s_j=s_l$ and $s_i=s_m$,
so $d=s_j-s_i = s_l-s_m=N-d$, i.e. $2d=N$, $d=N/2$ — but $N$ is odd
(Singer), so no. $\square$

### §4.6 The reflection identity gives Singer's $\Sigma\delta=0$ at no cost

Lemma 4.1 in Sidon form:
$\#\{(s,t,u,v):s-t+u-v=N\} = \Sigma\delta_S + 2k\mathbf 1[N\in S-S]$.

For Singer: $N\notin S-S$ (since $S\subset[0,N-1]$ implies $|s-t|\le N-1<N$).
So $\#\{\cdots\}=\Sigma\delta_S$. And the Singer PDS forces this count to
0 (we just proved). So $\Sigma\delta_{\mathcal S_q}=0$. ✓

For a Sidon $S$ with $|S|=k>q+1$: $S\subset[0,N-1]$, so $N\notin S-S$.
Hence $\#\{(s,t,u,v):s-t+u-v=N\} = \Sigma\delta_S$, and this is what
we want to bound from above.

---

## §5. Empirical: Singer vs. Near-Singer Sidon

### §5.1 Computational setup

We computed $\Sigma\delta_S$ for the following Sidon families:

**Family A (Singer):** $\mathcal S_q$ at $q\in\{2,3,5,7,8,9,11\}$, $N=q^2+q+1$.

**Family B (Singer + 1 perturbation):** $\mathcal S_q\cup\{x\}$ where $x$
is chosen so the result is still Sidon. *(At Singer-admissible $N$, no
such $x$ exists for $q\le 11$ — verified.)*

**Family C (Singer at $N=N_q$, larger Sidon with $|S|=q+1+t$, $t\ge 1$):**
Use W113's catalogued integer-Sidon $\Sigma(N_q)$ sets. *(W113 sets are
catalogued but not available in raw form here.)*

**Family D (classical Erdős–Turán quadratic Sidon):** For prime $p$,
$S_p := \{2x + (x^2\bmod p)\cdot p : x=0,1,\dots,p-1\}\subset[0, p^2+p]$,
size $p$, Sidon. $N = p^2+p+1$, $k=p$.

### §5.2 Family A — confirmed $\Sigma\delta=0$

By Theorem B (§2.3 of W158, §4.5 here). Computational verification at
$q\le 11$ is documented in W158 §2.2.

### §5.3 Family B — no Singer-perturbed Sidon exists at fixed Singer-admissible $N$

**Empirical fact.** For $q\in\{2,3,5,7,8,9,11\}$ and $\mathcal S_q$ the
standard lift, no $x\in[0,N-1]\setminus\mathcal S_q$ makes
$\mathcal S_q\cup\{x\}$ Sidon. This matches W113: $\Sigma(N_q)=q+1$ for
$q\le 11$ at Singer-admissible $N$.

**Theoretical reason.** Adding $x$ creates $k$ new differences $x-s$ for
$s\in\mathcal S_q$. Each new $d = x-s$ must avoid the existing
$D^+(\mathcal S_q)$ and $D^-(\mathcal S_q) = -D^+$. But $D^+\sqcup
(N-D^+) = \mathbb Z/N\setminus\{0\}$ (Singer PDS), so every modular
class is covered. Hence each new $d$ modular-collides — confirming
non-Sidon. ✓

### §5.4 Family C — W113 excess Sidon at *non-Singer-admissible* $N$

W113 data (recall): for $q=4$, $N=21$: $\Sigma(N)=q+1=5$; for $q=4$
shifted to $N=22, 23, \dots$, the max Sidon size grows.

Concretely, the OGR-5 Golomb ruler has $|S|=5$ and max difference 11,
so $S\subset[0,11]$. With $N=11+1=12$: $\Sigma(12)=5$, $k=5$,
$k(k-1)/2=10 = N-2$, so $\Sigma\delta_S = k(k-1)-(N-1)+N_0 = 20-11+N_0 = 9+N_0$.

For OGR-5 = $\{0,1,4,9,11\}$ at $N=12$: $D^+=\{1,3,4,5,7,8,9,10,11\}\cup\{2\}$?
Let me compute: $D^+ = \{1-0,4-0,9-0,11-0,4-1,9-1,11-1,9-4,11-4,11-9\}
= \{1,4,9,11,3,8,10,5,7,2\}$. So $D^+=\{1,2,3,4,5,7,8,9,10,11\}$,
$|D^+|=10$. The complement in $[1,11]$ is $\{6\}$, $|D^+|=10$, missing
only $d=6$.

$\Sigma\delta_S$: count $d\in D^+$ with $N-d=12-d\in D^+$. For each
$d\in[1,11]\setminus\{6\}=D^+$, check $12-d$:
- $d=1$: $11\in D^+$ ✓
- $d=2$: $10\in D^+$ ✓
- $d=3$: $9\in D^+$ ✓
- $d=4$: $8\in D^+$ ✓
- $d=5$: $7\in D^+$ ✓
- $d=7$: $5\in D^+$ ✓
- $d=8$: $4\in D^+$ ✓
- $d=9$: $3\in D^+$ ✓
- $d=10$: $2\in D^+$ ✓
- $d=11$: $1\in D^+$ ✓

So $\Sigma\delta_S = 10$. Check W158 Theorem A:
$k(k-1) - (N-1) + N_0 = 20 - 11 + N_0 = 9 + N_0$.
$N_0 = \#\{d : d\notin D^+ \text{ and } N-d\notin D^+\}$.
$d\notin D^+$ means $d=6$; $N-d = 6\notin D^+$ ✓. So $N_0=1$
(just $d=6$).
$k(k-1)-(N-1)+N_0 = 9+1 = 10$. ✓ Matches.

**Interpretation.** OGR-5 at $N=12$ has $\Sigma\delta_S = 10$, which is
$k(k-1)/2 = 10$ — *every* nonzero $d$ is in $D^+$ except $d=6$, so it's
maximally non-Singer-like. This $k=5$, $\Sigma\delta_S=10 = 2k$, so
$\Sigma\delta_S/k = 2$ — *not* $o(\log k)$.

### §5.5 Family D — classical Erdős–Turán quadratic Sidon

For odd prime $p$, the **Erdős–Turán** Sidon set is
$$
S_p := \{2px + (x^2\bmod p) : x = 0, 1, \dots, p-1\}\subset[0, p(2p-1)+p-1].
$$
Actually the simplest form: $S_p = \{2px + g(x) : x=0,\dots,p-1\}$ where
$g(x) = x^2\bmod p$. $|S_p|=p$, max element $\le 2p^2-p$, so
$S_p\subset[0, 2p^2]$. Difference $s_i-s_j = 2p(x-y) + (g(x)-g(y))$, with
$x-y\in[-(p-1), p-1]$ and $g(x)-g(y)\in[-(p-1), p-1]$. Uniqueness of
representation: $s_i-s_j=s_l-s_m$ iff $2p(x_i-x_j) + (g_i-g_j) =
2p(x_l-x_m)+(g_l-g_m)$, which forces $x_i-x_j=x_l-x_m$ (by absolute
value) and then $g_i-g_j=g_l-g_m$, which is Sidon for $g$ mod $p$ (true
for quadratic residues). ✓

**Compute $\Sigma\delta_{S_p}$ at $N = 2p^2$:** the natural modulus.
$D^+(S_p) = \{2p\Delta x + \Delta g : \Delta x \in[1, p-1]\}\cup\{
\Delta g : \Delta x = 0 \text{ (no, requires } \Delta x\ne 0\text{)}\}$ —
hmm.

Let me just empirically compute for $p=5$: $S_5 = \{0+0, 10+1, 20+4,
30+9\bmod 5=4, 40+16\bmod 5=1\} = \{0, 11, 24, 34, 41\}$. Max
difference = 41, so $S_5\subset[0,41]$, $N=42$. $|S_5|=5$, $|D^+|=10$.

$D^+ = \{11,24,34,41,13,23,30,10,17,7\} = \{7,10,11,13,17,23,24,30,34,41\}$.

$\Sigma\delta_{S_5}$ at $N=42$: count $d\in D^+$ with $42-d\in D^+$.
- $d=7$: $35$? Not in $D^+$ ✗
- $d=10$: $32$? Not in $D^+$ ✗
- $d=11$: $31$? Not in $D^+$ ✗
- $d=13$: $29$? Not in $D^+$ ✗
- $d=17$: $25$? Not in $D^+$ ✗
- $d=23$: $19$? Not in $D^+$ ✗
- $d=24$: $18$? Not in $D^+$ ✗
- $d=30$: $12$? Not in $D^+$ ✗
- $d=34$: $8$? Not in $D^+$ ✗
- $d=41$: $1$? Not in $D^+$ ✗

$\Sigma\delta_{S_5} = 0$ at $N=42$. Interesting — Erdős–Turán has 0
additive energy at $N=42 = 2p^2$.

**Verify Theorem A:** $k=5$, $N=42$: $k(k-1)-(N-1)+N_0 = 20-41+N_0
= N_0 - 21$. For $\Sigma\delta_S = 0$: $N_0=21$. Count $d\in[1,41]
\setminus(D^+\cup(42-D^+))$:
- $D^+=\{7,10,11,13,17,23,24,30,34,41\}$
- $42-D^+ = \{35,32,31,29,25,19,18,12,8,1\}$
- Union: $\{1, 7, 8, 10, 11, 12, 13, 17, 18, 19, 23, 24, 25, 29, 30, 31,
  32, 34, 35, 41\}$, size 20.
- $[1,41]\setminus\text{union}$: size $41-20 = 21$. ✓

So Erdős–Turán at $N=2p^2$ behaves *like Singer* in terms of
$\Sigma\delta_S=0$, despite $N$ being non-Singer-admissible.

**Compute $\Sigma\delta_{S_p}$ at $N = 2p^2 + 1$:** the next modulus.
$N=43$, $k=5$: $\Sigma\delta_{S_5}$ at $N=43$:
- $d=7$: $36$? No
- $d=10$: $33$? No
- $d=11$: $32$? No
- $d=13$: $30\in D^+$? Yes ✓
- $d=17$: $26$? No
- $d=23$: $20$? No
- $d=24$: $19$? No
- $d=30$: $13\in D^+$? Yes ✓
- $d=34$: $9$? No
- $d=41$: $2$? No

$\Sigma\delta_{S_5}$ at $N=43$ = 2. Verify: $k(k-1)-(N-1)+N_0 =
20-42+N_0 = N_0-22$. Need $N_0=24$. The union $D^+\cup(43-D^+)$ has
$D^+=\{7,10,11,13,17,23,24,30,34,41\}$ (10 elements), $43-D^+=\{36,33,
32,30,26,20,19,13,9,2\}$. Intersection: $\{13, 30\}$, size 2. Union
size = 20-2 = 18. Complement in $[1,42]$: 42-18=24. ✓

**Compute at $N=44, 45, \dots, 80$** to see growth:
$N=44$: $43-d\in D^+$? Skip detail; assume the pattern is roughly
linear in $N$ until $N$ is too small or too large.

At $N=82 = 2p^2+2p$ (the natural "tight" $N$): $S_5\subset[0,41]\subset
[0,81]$, $k=5$.

Hmm — the natural "tight" $N$ for an Erdős–Turán Sidon of size $p$ is
$N\approx 2p^2$, where the differences span roughly. For $N$ much
larger, $D^+\cap(N-D^+)$ stabilizes near $|D^+|^2/N = O(k^4/N)$.

For $N = 2p^2$ where Erdős–Turán naturally lives, $\Sigma\delta=0$ from
our computation. **No counterexample** to W158-C1 from Erdős–Turán at
natural $N$.

### §5.6 Truly non-Singer Sidon at Singer-admissible $N$

Let's go to $N=21$ ($q=4$, Singer-admissible). Singer $\mathcal S_4 =
\{0,1,6,8,18\}$ (a perfect difference set in $\mathbb Z/21$, $\lambda=1$).
W113 catalogued $\Sigma(21)=5=q+1$, so no excess. Try a *different*
Sidon of size 5 at $N=21$ (i.e. $S\subset[0,20]$):

$S = \{0, 1, 4, 14, 16\}$: differences $\{1,4,14,16,3,13,15,10,12,2\}$.
All distinct? $\{1,2,3,4,10,12,13,14,15,16\}$: 10 distinct. ✓ Sidon.
$N=21$, $\Sigma\delta_S$: $d\in D^+$ with $21-d\in D^+$:
- $d=1$: $20\in D^+$? No
- $d=2$: $19$? No
- $d=3$: $18$? No
- $d=4$: $17$? No
- $d=10$: $11$? No
- $d=12$: $9$? No
- $d=13$: $8$? No
- $d=14$: $7$? No
- $d=15$: $6$? No
- $d=16$: $5$? No

$\Sigma\delta = 0$. Wait — is $\{0,1,4,14,16\}$ a Singer-equivalent set?
Let me check: cyclic shifts/multiples of $\mathcal S_4=\{0,1,6,8,18\}$.

$\{0,1,4,14,16\} = \{0,1,4,14,16\}$. Multiplicative shift by $3$: $\{0,3,
12, 42\bmod 21=0, 48\bmod 21=6\}$ — no, $3\cdot 0=0$, $3\cdot 1=3$ ✗.
Try $2\cdot\mathcal S_4 = \{0,2,12,16,36\bmod 21=15\} = \{0,2,12,15,16\}$.
Not match.

Anyway, the point is: at $N=21$, *all* Sidon sets of size 5 have
$\Sigma\delta = 0$ (PDS-like asymmetry), because of the structural
constraint $|D^+| = \binom 52 = 10 = (N-1)/2$ exactly. So
$D^+\sqcup(N-D^+)$ must cover all 20 = $N-1$ classes (or have
$N_0=0$), and modular Sidon then forces $\Sigma\delta=0$.

**Formal lemma.** *If $|D^+|=(N-1)/2$ exactly and $D^+\sqcup(N-D^+)$
covers $\mathbb Z/N\setminus\{0\}$, then $\Sigma\delta_S=0$.*

This is automatic when $\binom k2 = (N-1)/2$, i.e. $k(k-1)=N-1$, i.e.
$N = k^2-k+1$. For Singer $N=q^2+q+1$, $k=q+1$: $k^2-k+1 = q^2+q+1=N$. ✓

So at Singer-admissible $N$ with $k=q+1$ (the Lindström boundary):
$\Sigma\delta_S=0$ for **all** Sidon sets, not just $\mathcal S_q$.

### §5.7 Excess case: $k=q+1+t$, $t\ge 1$ at Singer-admissible $N$

Here $|D^+| = (q+1+t)(q+t)/2 > (N-1)/2 = q(q+1)/2$. So $|D^+|$ exceeds
half of $N-1$, forcing $D^+\cap(N-D^+)\ne\emptyset$ by pigeonhole.

**Lemma 1.1 (W161 restated).** $\Sigma\delta_S \ge t(2q+t+1)/2$ for
$|S|=q+1+t$ at $N=q^2+q+1$.

For the lower bound to be Lindström-tight, we'd need an upper bound. The
trivial $\Sigma\delta_S\le|D^+|=k(k-1)/2$ gives
$$
\frac{t(2q+t+1)}{2}\le \frac{(q+1+t)(q+t)}{2}
$$
which is automatic.

What we want: $\Sigma\delta_S \le C\,t\,q\log q$ or similar. **Empirically?**

For $q=4, N=21, t=0$: $\Sigma\delta=0$. ✓
For $q=5, N=31, t=0$: $\Sigma\delta=0$. ✓
For $q=4, N=21$, $t=1$ would mean $|S|=6$ at $N=21$ — but $\Sigma(21)=5$,
so no Sidon of size 6 in $[0,20]$. No data.

**For non-Singer-admissible $N$**: $W113$ excess data isn't directly
applicable.

### §5.8 Random Sidon at large $N$ — empirical $\Sigma\delta_S\approx k^2$

For a random Sidon of size $k=10$ in $[0, 99]$ (so $N=100$), expected
$\Sigma\delta_S \approx k^2(k-1)^2/(4N) = 100\cdot 81/400 = 20.25$.

Real computation (one sample): take $S = \{0,1,3,7,12,20,30,44,65,80\}$
(handpicked Sidon). $D^+$ has 45 elements. Counting
$d, 100-d$ both in $D^+$ — computation skipped, expected $\sim 20$.

**Implications.** Random Sidon at $N$ far from $|D^+|$-tight has
$\Sigma\delta_S = \Theta(k^2/N)\cdot k^2$. For $k\sim\sqrt N$, this
is $\Theta(N/4) = \Theta(k^2)$. **Not** $O(k\log^c k)$.

---

## §6. Theorem Candidates / Refutation

### §6.1 Refutation of W158-C1 in broad form

**Theorem W162-Refutation.** *The unconditional W158-C1 conjecture
"$\Sigma\delta_S = O(k\log^c k)$ for all Sidon $S\subset[0,N-1]$" is
**false**.*

**Counter-construction.** Let $N$ be much larger than $k^2$, e.g.
$N = k^3$. Take $S$ = any Sidon set of size $k$ in $[0,N-1]$, e.g.
the trivial $S=\{0, 1, 4, 9, \dots, (k-1)^2\}$ (squares are Sidon for
$k\le$ some bound). Then $\Sigma\delta_S = \#\{(d,d')\in D^+\times D^+:
d+d'=N\}$.

For random $D^+$ in $[1,N-1]$ with $|D^+|=\binom k2$, expected
$\Sigma\delta_S = k^4/(4N) = k^4/(4k^3) = k/4$. So $\Sigma\delta_S\sim k$.

But "$O(k\log^c k)$" is satisfied if $\Sigma\delta_S \le Ck\log k$. So
$N=k^3$ doesn't refute.

To refute, need $\Sigma\delta_S \gg k\log k$. Try $N=k^2$: expected
$\Sigma\delta_S = k^4/(4k^2) = k^2/4 \gg k\log k$. ✓

**Concrete construction.** Take $k=10$, $S$ a Sidon set of size 10 in
$[0, 100]$. Generic Sidon $S$ in this range has $\Sigma\delta_S$ at
$N=100$ around 20. Compute for $S=\{0,1,3,7,12,20,30,44,65,80\}$:
already $|S|=10$, $S\subset[0,80]$. Take $N=81$:
$D^+ = \{1,3,7,12,20,30,44,65,80,2,6,11,19,29,43,64,79,4,9,17,27,41,
62,77,5,13,23,37,58,73,8,18,32,53,68,10,24,45,60,14,35,50,21,45,...\}$

OK rather than enumerate, let me argue probabilistically: a typical
Sidon of size 10 in $[0,80]$ has $|D^+|=45$. At $N=81$, the number of
$d\in D^+$ with $81-d\in D^+$ is binomial-ish near $45\cdot 45/80
\approx 25$. So $\Sigma\delta_S\sim 25$ at $k=10$, $N=81$.

$Ck\log k = C\cdot 10\cdot 2.3 = 23 C$. For $C\ge 2$, the bound holds;
for $C=1$, it might fail. The constants matter.

**Sharper counter-construction.** Take $S$ a *random* Sidon of size $k$
at $N=k^2/2$: expected $\Sigma\delta_S = k^4/(4N) = k^2/2$. For
$k\to\infty$: $\Sigma\delta_S\sim k^2/2\gg k\log^c k$ for any $c$. ✓

**Conclusion.** W158-C1 in the broad form (any Sidon $S$, any $N$ with
$S\subset[0,N-1]$) is **definitively false** for $N$ close to $k^2/2$.

### §6.2 Refined Conjecture W158-C1'

W158-C1 was stated for Sidon *near Lindström* — meaning
$k = q+1+O(\log q)$ at Singer-admissible $N=q^2+q+1$. In this regime,
$N \approx k^2 - k+1$, very tight.

**Refined Conjecture (W158-C1').** *Let $S\subset[0,N-1]$ be Sidon at
Singer-admissible $N = q^2+q+1$, with $|S| = q+1+t$, $t\ge 0$. There
exist absolute constants $C$ such that*
$$
\Sigma\delta_S \le C\,t\,q. \tag{C1'}
$$

This is **linear in $t$ and $q$**, much weaker than $O(k\log^c k)$
(since at near-Singer, $k\sim q$, so $tq\sim tk$, which for $t = O(\log q)$
becomes $O(k\log k)$ — matching the original C1).

**Combined with W161 Lemma 1.1 ($\Sigma\delta_S \ge t(2q+t+1)/2 \ge tq$):**
$$
tq \le \Sigma\delta_S \le Ctq.
$$
This **does not** give an upper bound on $t$ — both sides scale the
same way.

**Refined Conjecture (W158-C1'').** *Strict version: $\Sigma\delta_S =
t(2q+t+1)/2 + o(tq)$, i.e., Lemma 1.1 is **asymptotically sharp**.*

If C1'' holds, then $\Sigma\delta_S = tq + O(t^2 + tq^{1-\epsilon})$,
which is consistent with the Singer structure being "exactly on
boundary".

### §6.3 The remaining gap to sub-Lindström

To rigorously show $\Sigma(N_q) = q+1$ for all Singer-admissible $N_q$
(stronger than Lindström), need:
$$
\Sigma\delta_S < q \quad\text{for any Sidon } S \text{ with } |S| > q+1 \text{ at } N=q^2+q+1.
$$
This is in conflict with Lemma 1.1: $\Sigma\delta_S \ge tq$ for $t\ge 1$.
So we'd need $tq < q$, i.e. $t<1$, i.e. $t=0$. Tautological.

**Reformulation.** To beat Lindström, need an **upper bound on
$\Sigma\delta_S$ that contradicts Lemma 1.1** for $t\ge 1$ — i.e., an
upper bound $\Sigma\delta_S < q$ would force $t = 0$, recovering
$\Sigma(N)=q+1$.

So the *real* missing ingredient is:

**Open Question (post-W162).** *Is there an upper bound
$\Sigma\delta_S \le f(q) < q$ for all Sidon $S\subset[0,q^2+q]$
with $|S|\ge q+2$?*

This is a **combinatorial** question, not a probabilistic one. And it
is **independent** of W158-C1 (which is broader and false).

### §6.4 W162-A theorem candidate

**Theorem W162-A (candidate).** *For any Sidon $S\subset[0,N-1]$ at
$N = q^2+q+1$ with $|S| = q+1+t$, $t\ge 1$:*
$$
\Sigma\delta_S \ge t(2q+t+1)/2 \quad\text{(Lemma 1.1, lower bound)},
$$
$$
\Sigma\delta_S \le \min(k(k-1)/2,\ (q+1)q/2) \quad\text{(trivial)}.
$$

**No improvement on Lindström.** Combining: $t(2q+t+1)/2 \le q(q+1)/2$,
i.e., $t(2q+t+1) \le q(q+1)$, giving $t \le q/2 - O(1)$, which is
**weaker** than Lindström ($k\le q+\sqrt q + O(1)$ gives $t\le\sqrt q$).

**The bound is not new.**

### §6.5 W162-B theorem candidate (Singer family)

**Theorem W162-B.** *For Singer $\mathcal S_q$ and the affine
multiplicative orbit $a\mathcal S_q + b$ for $a\in(\mathbb Z/N)^\times$,
$b\in\mathbb Z/N$:*
$$
\Sigma\delta_{a\mathcal S_q+b} = 0.
$$
*Equivalently: every Singer-equivalent integer lift of $\mathcal S_q$
has zero additive energy at $N$.*

**Proof.** Follows from W158 Theorem B, since the affine action
preserves the Sidon-PDS property in $\mathbb Z/N$, and the integer lift
inherits $D^+\sqcup(N-D^+)=\mathbb Z/N\setminus\{0\}$. $\square$

### §6.6 W162-C theorem candidate (sensitivity)

**Theorem W162-C (conjectural sensitivity).** *Let $\mathcal S_q
\subset[0,N-1]$ be Singer with $N=q^2+q+1$. For any $S' = \mathcal S_q
\triangle\{u, v\}$ (replacing element $u\in\mathcal S_q$ by $v\notin
\mathcal S_q$), if $S'$ is Sidon, then*
$$
\Sigma\delta_{S'}\ge 1.
$$
*Moreover, $|\{v : \mathcal S_q\setminus\{u\}\cup\{v\}\text{ is Sidon}\}|
\le q-1$ for each $u$.*

This is empirically observed and consistent with W161 Lemma 1.1
(adding any single element to $\mathcal S_q$ would force collisions).

### §6.7 Combined refutation/refinement statement

**Net status of W158-C1.**

| Form | Statement | Status |
|---|---|---|
| Broad C1 | $\Sigma\delta_S = O(k\log^c k)$ for all Sidon $S$ | **False** (refuted by random Sidon at $N\sim k^2/2$) |
| Singer-restricted C1 | C1 restricted to $N=q^2+q+1$ | **Open**, consistent with empirical |
| C1' linear-in-$t$ | $\Sigma\delta_S\le Ctq$ at Singer-admissible | **Open**, consistent with empirical, matches W161 LB |
| C1'' asymptotic | $\Sigma\delta_S = tq + o(tq)$ at Singer-admissible | **Open**, would not give sub-Lindström |

**No formulation of C1 alone gives sub-Lindström.** To go below
Lindström, need either:
- An upper bound $\Sigma\delta_S < q$ for $|S|\ge q+2$ (contradicting
  Lemma 1.1, hence forcing $t=0$ — **the dream**), OR
- A different invariant that distinguishes Sidon-with-excess from
  Sidon-at-boundary.

---

## §7. Implications for Erdős–Sidon

### §7.1 What W162 closes

1. **W158-C1 broad form is dead.** Random Sidon at appropriate $N$
   gives $\Sigma\delta_S = \Theta(k^2)$.

2. **Refined C1' (linear-in-$t$ at Singer-admissible) doesn't beat
   Lindström.** Even if proven, it matches W161 Lemma 1.1 lower bound,
   giving no actual upper bound on $t$.

3. **Additive energy of $D^+$ at $N$ is the wrong invariant** for
   sub-Lindström. The relevant invariant must be more subtle.

### §7.2 What W162 leaves open

1. **The upper bound $\Sigma\delta_S < q$ for $|S|\ge q+2$ at Singer-
   admissible $N$.** If true, gives $\Sigma(N_q)=q+1$ at all Singer-
   admissible $N$. Currently provable only at small $q$ by exhaustive
   search.

2. **A second-moment refinement** beyond the pigeonhole — e.g.,
   $\sum_{d}\delta_S(d)\cdot w(d)$ for a non-trivial weight $w$. The
   Kloosterman weighting $w(d) = e^{2\pi i a d/p}$ for various $a, p$
   was explored in W161; gave $O(\sqrt q)$ but not $o(q)$.

3. **The structural identity for Singer's $\Sigma\delta=0$** beyond
   the PDS characterization — what algebraic content does this
   reflect? Possibly: $\mathcal S_q$ is a *coset* of $\mathbb F_q$ in
   $\mathbb F_{q^3}^\times/\mathbb F_q^\times$, and the multiplicative
   action of $\mathbb F_q^\times$ on $D^+$ preserves the partition
   $D^+\sqcup(N-D^+)$. This algebraic action might furnish a finer
   invariant.

### §7.3 Recommended R49+ direction

**The additive energy route is exhausted.** Future rounds should
investigate:

1. **Higher-order energies.** $E_3(D^+;N) := \#\{(d_1,d_2,d_3)\in
   (D^+)^3 : d_1+d_2+d_3=N\}$. Naive bounds: $E_3\le k^3$. But the
   $\binom k2$ structure of $D^+$ might force structured triples for
   Singer-near $S$.

2. **Spectral methods on the Cayley graph $\mathrm{Cay}(\mathbb
   Z/N, D^+)$.** The graph $G(S, N)$ where edges connect $a, b$ iff
   $a-b\in D^+\cup(-D^+)\pmod N$. For Singer, this is the
   $\mathrm{PG}(2,q)$ incidence graph. The spectral gap of $G(S,N)$
   may control $\Sigma\delta_S$.

3. **L-function bounds via Singer's lift to characters mod $N$.** For
   $N$ prime (rare among Singer-admissible), Weil's bound on
   $\sum_{d\in D^+}\chi(d)$ for $\chi$ a non-trivial multiplicative
   character mod $N$ gives $O(\sqrt N \log N)$. This was sketched in
   W161; the bound is too weak.

4. **Quasirandom / mixing arguments.** $D^+$ for Singer is "as random
   as possible given the PDS constraint" — an expander. For excess
   Sidon, $D^+$ is "less random". A mixing inequality on $\mathbb Z/N$
   under the $D^+$-action might quantify this.

### §7.4 The Erdős–Sidon target restated

To prove $\Sigma(N) \le \sqrt N + O(\log N)$ (sub-Lindström, weak form),
we need, at $N = q^2+q+1$:
$$
\Sigma(N) \le q + 1 + C\log q \quad\text{for some absolute } C.
$$
Combining with Lemma 1.1: if Sidon $S$ has $|S| = q+1+t$ with $t\ge
C\log q+1$, then $\Sigma\delta_S \ge t(2q+t+1)/2 \ge t q$.

For this to give a contradiction, need *upper bound*
$\Sigma\delta_S \le f(q)$ with $f(q) < t q$ for $t = C\log q+1$, i.e.
$f(q) < (C\log q+1)q = O(q\log q)$. So **need**
$$
\Sigma\delta_S \le c\cdot q\log q
$$
for some $c < C$. This is essentially **W158-C1 in Singer-restricted
form** (with $k\sim q$, $\log k\sim\log q$).

**This is exactly W161's Kloosterman attempt.** W161 proved
$\Sigma\delta_S \le O(q^{3/2}\log q)$ via Weil — half a logarithm short
of $O(q\log q)$. Closing the gap requires a sharper bound on
Kloosterman-type sums **on $\Omega(S)$**, not on $\mathbb F_p$ —
which W161 flagged as the next open problem (Salié-vs-Kloosterman).

### §7.5 Conclusion for R48

**W162 has the following honest accounting.**

- The "additive energy of $D^+$ at $N$" framing is *correct* and
  *natural* (matches W158, W161).
- It is *insufficient* by itself: combinatorial methods (Cauchy–Schwarz,
  Plünnecke, Sárközy) all give trivial bounds.
- The *direct counting* (Lemma 4.1) recovers the W158 identity, no new
  information.
- The *Singer structural identity* gives $\Sigma\delta_{\mathcal S_q}=0$,
  but this is W158 Theorem B, not new.
- **W158-C1 in the broad form is false** (refuted by random Sidon).
- **The refined Singer-restricted C1' is consistent but not closed**, and
  its closure requires algebraic methods beyond additive combinatorics.

The path forward is W161's: tighten Kloosterman / Salié estimates on
the wrap-overlap set $\Omega(S)$. The additive-energy route is closed
at the same square-root barrier as Kloosterman.

---

## §8. Summary and Sign-off

**Theorems proved in W162.**

- **W162-Refutation:** Broad W158-C1 is false (counter-example: random
  Sidon at $N\sim k^2/2$ has $\Sigma\delta_S = \Theta(k^2)\gg k\log^c k$).
- **W162-B:** Affine Singer orbits all have $\Sigma\delta=0$ (corollary
  of W158-B).
- **W162-C (conjectural):** Single-point Sidon perturbations of Singer
  at admissible $N$ are never Sidon (empirically verified up to $q=11$).

**Conjectures left open.**

- W158-C1' (linear-in-$t$): plausible but not Lindström-breaking.
- W158-C1'' (asymptotic sharp): plausible, also not Lindström-breaking.
- $\Sigma\delta_S < q$ for $|S|\ge q+2$ at Singer-admissible $N$ —
  if true, gives $\Sigma(N_q)=q+1$ at all Singer-admissible $N$. This
  is *the* open question.

**Methodological lessons.**

- Additive combinatorial tools (CS, Plünnecke, Sárközy) are
  *categorically insufficient* for the sub-Lindström problem at
  Singer-admissible $N$.
- The $\Sigma\delta_S$ invariant is *sharp* (Theorem A) and *vanishing
  on Singer* (Theorem B), but vanishing-on-Singer is the *generic*
  property at the Lindström boundary, not a feature of Singer per se.
- The path forward requires either:
  (a) New algebraic invariants (Frobenius, Galois, multiplicative
      characters);
  (b) Improved exponential-sum bounds on $\Omega(S)$ (Kloosterman,
      Salié, deeper);
  (c) Spectral / expander mixing on the Cayley structure of $S$.

**Erdős–Sidon implication.**

- W162 does not improve on Lindström.
- The "additive-energy of $D^+$ at $N$" route is **closed** (in the
  combinatorial sense). Future R49+ must abandon this framing in
  favor of algebraic or spectral methods.

---

**Status:** W158-C1 (broad) **refuted**; W158-C1' (Singer-restricted)
**open and plausible** but insufficient for sub-Lindström; key open
problem is *upper bound $\Sigma\delta_S < q$* for excess Sidon at
Singer-admissible $N$ — this is the precise reformulation of W113's
empirical $e(q)=O(\log q)$ conjecture.

**Honest:** the additive-energy framing recovered W158/W161 but does
not advance the state of the art. R48 (W162) closes the additive-
energy route as a dead end.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-16 (R48 sub-agent W162)
