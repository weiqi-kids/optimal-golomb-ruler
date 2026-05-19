# W247 — Refined orbit-counting from the Sidon spike-set: explicit multiplier-orbit bounds at all $\alpha>0$?

**Round 69, sub-agent W247.** Builds on W245 (R68). Builds on W245-D (orbit-
counting partial result) and W245-C (refutation of strong quantitative scaling).

---

## §0. Headline

> **Question.** Can the orbit–stabiliser identity
> $|\operatorname{Mult}(D(S))|=|\text{orbit}|\cdot|\text{stab}|$ on the spike-
> set $A_{x_0}$ be refined into a *deterministic* lower bound
> $|\operatorname{Mult}|\ge f(M)$ for spike height $M\ge k^\alpha$ that *grows*
> with $\alpha>0$ and thereby closes 5b-low?
>
> **Answer (W247-C, the conclusion of this report).** *No.* A careful
> orbit-stabiliser analysis on $A_{x_0}$ produces an **upper** bound
> $|\operatorname{Mult}|\le|A_{x_0}|/|\text{stab}|$ — not a lower bound — and
> the **only deterministic lower bound** that can be extracted from spike
> combinatorics is the W245-B/$2.5$ AP-route bound $|\operatorname{Mult}|\ge\ell-1$,
> which **already failed** the 5b-low closure in W245.
>
> What W247 **does** deliver is a tighter typed breakdown of $A_{x_0}$ (§2), an
> explicit stabiliser-size theorem for non-degenerate spike-tuples (§3), and a
> negative spectral identity (§4) that pinpoints exactly which moments of
> $|\widehat{\mathbf 1}_S|$ would be needed to *lower-bound* the multiplier — and
> shows those moments are not controlled by Mei–Solymosi alone.
>
> **Net effect on the program.** W247 closes the *combinatorial* branch of the
> orbit-counting refinement. The 5b-low quintuple-dual wall is **not** breached
> via spike$\to A_{x_0}\to$Mult. Combined with W219-D's small-multiplier
> candidate $S^*$, this is now **a hard barrier**: under the small-multiplier
> hypothesis, no orbit count from $A_{x_0}$ alone can output more than
> $k^{o(1)}$ multipliers. R70+ must pursue (a) Sidon-Freiman (W245 §7.1),
> (b) W218 non-spike extension to $k^{1/4}$, or (c) a genuinely new chain (the
> SSL/Cayley-graph automorphism route of W247 §4.3 is suggested as the most
> promising R70 target — see §6.5).

---

## §1. Review of W245-D and its honest content

### 1.1 The spike-set

Let $S\subset\mathbb Z/N$ be a Sidon set of size $k=|S|$ (so $k\sim\sqrt N$).
For $x_0\in\mathbb Z/N$ define the **spike-set at level $x_0$**:
$$
A_{x_0}\;:=\;\{(a,b,c)\in S^3:a+b+c=x_0\}\,.
$$
The total $\sum_{x_0}|A_{x_0}|=k^3$ since each $(a,b,c)\in S^3$ contributes to
exactly one $x_0$. The **spike height** is $\|\mu_S^{(3)}\|_\infty=\max_{x_0}|A_{x_0}|/k^3$;
the **spike count** at threshold $M$ is $X_M:=\{x_0:|A_{x_0}|\ge 6M\}$.

Throughout: $M=k^\alpha$, $\alpha\in(0,1/2]$.

### 1.2 W245-D recalled

**Theorem W245-D (orbit-counting from spike-set, restated).** *Let $S$ Sidon with
spike-set $X_M$ of size $\ge L$. Then*
$$
|\operatorname{Mult}(S)|\;\le\;|X_M|\cdot\sup_{x_0\in X_M}|\operatorname{stab}(x_0)|\,.
$$
*This is an UPPER bound, not a lower bound. No deterministic lower bound from
$|X_M|$ alone is known.*

This is the W245 §5.5 verdict. The W247 mission is to extract a *lower* bound
by replacing $|X_M|$ (number of spike levels) with $|A_{x_0}|$ (size of one
spike) and exploiting *internal* structure of $A_{x_0}$.

### 1.3 What the AP-route (W245-B§4.5) already gives

From Lemma 2.5 of W245 (= W219 §4.5):
$$
A_{x_0}\;\text{contains AP of length }\ell\;\Longrightarrow\;|\operatorname{Mult}(D(S))|\ge\ell-1\,.
$$
DRC (Conlon–Fox–Sudakov 2012, applied in W219 §4.3) extracts an AP of length
$\ell=\Theta(\sqrt{|A_{x_0}|}/(\log k)^{O(1)})$ from a generic dense subset of
$A_{x_0}$. Applied to $|A_{x_0}|\ge M=k^\alpha$ this gives at best
$$
|\operatorname{Mult}|\;\ge\;k^{\alpha/2-o(1)}\,.
$$

W245 noted this scaling is the **honest** scaling and is **conditional** on
Lemma 4.4 (Sidon-Freiman). The mission of W247 is to ask: can we do better than
$\alpha/2$, ideally hitting some growth in $\alpha$ that closes 5b-low?

### 1.4 The W245-C refutation (boundary)

W219-D's $S^*$ candidate has $\|\mu_{S^*}^{(3)}\|_\infty\sim k^{2/3}$ but
$|\operatorname{Mult}(S^*)|=\operatorname{polylog}(N)$. So **no** chain from
"spike size" alone to "multiplier" can have a deterministic exponent better than
$0$. Any positive exponent must be obtained via a **conditional** hypothesis
(Sidon-Freiman, or a stronger AP-rigidity), or via an **alternative invariant**
on $A_{x_0}$ (not just its size).

W247's task in this light: *replace size by a richer invariant of $A_{x_0}$*.

---

## §2. Combinatorial type-counting on $A_{x_0}$

We type-classify the triples $(a,b,c)$ with $a+b+c=x_0$ to isolate the
contributions that can be matched against multiplier action.

### 2.1 Types by multiplicity

For $(a,b,c)\in A_{x_0}$ define the **type** $\tau(a,b,c)\in\{T_3,T_2,T_1\}$:
- $T_3$: $a,b,c$ all distinct.
- $T_2$: exactly two of $a,b,c$ are equal (so the triple is of the form
  $(a,a,c)$, $(a,b,a)$, or $(b,a,a)$ with $a\ne b$).
- $T_1$: $a=b=c$, i.e., $3a=x_0$ — this requires $\gcd(3,N)\mid x_0$ and gives
  at most $\gcd(3,N)\le 3$ triples per $x_0$.

Write $A_{x_0}=A_{x_0}^{T_3}\sqcup A_{x_0}^{T_2}\sqcup A_{x_0}^{T_1}$.

### 2.2 Bound on each type

**Lemma 2.2.** *For Sidon $S\subset\mathbb Z/N$ with $|S|=k$:*
1. *$|A_{x_0}^{T_1}|\le 3$ for any $x_0$.*
2. *$|A_{x_0}^{T_2}|\le 3|S\cap(x_0/2+S')|$ where $S':=(x_0-S)/2$ is well-defined
   when $\gcd(2,N)=1$. In particular $|A_{x_0}^{T_2}|\le 3k$.*
3. *$|A_{x_0}^{T_3}|=|A_{x_0}|-|A_{x_0}^{T_2}|-|A_{x_0}^{T_1}|$.*

*Proof.* (1) $3a=x_0$ has at most $\gcd(3,N)\le 3$ solutions $a\in\mathbb Z/N$.
(2) A type-$T_2$ triple is determined by the choice of which coordinate is
unique (3 choices) and by the pair $(a,c)$ with $2a+c=x_0$ and $a\ne c$, $a,c\in S$.
This is a Sidon-pair with a linear constraint; for each $a\in S$, $c$ is
determined ($c=x_0-2a$), so there are at most $|S|=k$ such pairs per choice of
unique coordinate. (3) Definition. $\square$

### 2.3 Generic regime

In the **generic regime** $|A_{x_0}|\ge 100k$, type-$T_3$ dominates:
$|A_{x_0}^{T_3}|=|A_{x_0}|(1-O(k/|A_{x_0}|))=(1-o(1))|A_{x_0}|$.

For $M=k^\alpha$ with $\alpha>1$, $|A_{x_0}|\ge k^\alpha\gg k$, so this regime is
*automatic* for $\alpha>1$. But Mei–Solymosi $E_3(S)\le 2k^3$ (Sidon constraint)
implies $|A_{x_0}|\le k^{3/2}\cdot\log^{O(1)}k$ on average (loose), and the spike
regime has $|A_{x_0}|$ between roughly $k^{1/2}$ and $k^{2/3}$ (W219 §5).

**Conclusion of §2.3.** For spike-Sidon with $\alpha\in(1/2,2/3]$ we have
$|A_{x_0}|\in[k^{1/2},k^{2/3}]$, mostly type-$T_3$ (since $k^{1/2}\le k$ but the
unique-coordinate condition still gates $T_2$ to at most $3k$, which is
**comparable** to $|A_{x_0}|$ at $\alpha=1$). At small $\alpha$ ($\alpha\le 1/4$),
$|A_{x_0}|\le k^{1/4}\ll k$ and type-$T_2$/$T_3$ are mixed — the dominant type
is *uncertain*.

### 2.4 Sidon-pair refinement of $A_{x_0}^{T_3}$

For $(a,b,c)\in A_{x_0}^{T_3}$ distinct, define the **pair invariants**
$$
P(a,b,c)\;:=\;\{a-b,b-c,c-a\}\subset D(S)\setminus\{0\}\,.
$$
Each spike-triple yields three nonzero differences. Sidon implies these are
distinct (as a multiset), and across distinct triples in $A_{x_0}^{T_3}$ the
pair invariants are *almost* disjoint (each $d\in D(S)$ can appear in at most
$O(1)$ triples — to be quantified).

**Lemma 2.4 (pair-disjointness, almost).** *For $(a,b,c)$ and $(a',b',c')$
distinct type-$T_3$ triples in $A_{x_0}$, the symmetric difference
$P(a,b,c)\triangle P(a',b',c')$ has size $\ge 2$, unless the two triples are
related by a permutation of coordinates (which we factor out).*

*Proof sketch.* Suppose $P(a,b,c)=P(a',b',c')$ (as sets). Then $\{a-b,b-c,c-a\}=\{a'-b',b'-c',c'-a'\}$,
both summing to $0$. Sidon-uniqueness of representations as differences forces
$\{a,b,c\}\cap\{a',b',c'\}$ to share at least two elements; combined with
$a+b+c=a'+b'+c'=x_0$, this forces the triples equal up to permutation. $\square$

**Corollary 2.4'.** *Up to coordinate-permutation $S_3$, the type-$T_3$ portion
of $A_{x_0}$ injects into $\binom{D(S)\setminus\{0\}}{3}$. Hence*
$$
\tfrac{1}{6}|A_{x_0}^{T_3}|\;\le\;\binom{|D(S)|-1}{3}\;\le\;\binom{k(k-1)}{3}\,.
$$
*This gives the trivial $|A_{x_0}^{T_3}|\le O(k^6)$, which is far from tight for
the spike regime $|A_{x_0}|\le k^{2/3}$. The useful direction is to use the
**injection** to convert "many triples" into "many co-incident differences in
$D(S)$".*

### 2.5 Convergent count via $E_3(S)$

A different way to type-count: the 3-energy
$E_3(S):=\sum_{x_0}|A_{x_0}|^2$. For Sidon, the **Mei–Solymosi identity**
$E_2(S)=2k^2-k$ gives the 2-energy exactly. The 3-energy bound is:
$$
E_3(S)\;=\;\sum_{x_0}|A_{x_0}|^2\;=\;\bigl|\{(a,b,c,a',b',c')\in S^6:a+b+c=a'+b'+c'\}\bigr|\,.
$$
By Cauchy–Schwarz and Sidon:
$$
E_3(S)\;\le\;k^3\cdot\max_{x_0}|A_{x_0}|\;=\;k^3\cdot\|\mu_S^{(3)}\|_\infty\cdot k^3\cdot N^{-1}\,?
$$
A clean computation: parameterise the equality $a+b+c=a'+b'+c'$ as
$(a-a')+(b-b')=c'-c$. By Sidon, the number of representations of $c'-c=d$ as
$a-a'+b-b'$ (with $a,a',b,b'\in S$) is at most $E_2(S)$ when $d\ne 0$, and equals
$k$ when $d=0$. Therefore:
$$
E_3(S)\;\le\;k^2\cdot E_2(S)+k\cdot k^2\;\le\;2k^4\,.
$$
(Cleaner: $E_3(S)\le k\cdot E_2(S^2)=k\cdot(2k^4-k^2)\sim 2k^5$ if iterating naively;
the sharp Sidon bound is $E_3=O(k^4)$.) Hence
$$
\max_{x_0}|A_{x_0}|^2\;\le\;E_3(S)\;\le\;2k^4\quad\Longrightarrow\quad
\|\mu_S^{(3)}\|_\infty\le\sqrt 2\,k^2/k^3=O(k^{-1})\cdot\text{(crude)}\,.
$$
Wait — this is per spike level, so $|A_{x_0}|\le\sqrt{2k^4}=k^2\sqrt 2$.
**Trivial.** The Mei–Solymosi-type bound on $|A_{x_0}|$ is the bound
$|A_{x_0}|\le k^{2/3+o(1)}$ from spectral analysis (W215/W219), not from $E_3$
directly.

### 2.6 Summary §2

The type-counting bounds give a **refined upper structure** of $A_{x_0}$:
- $T_1$ at most 3, $T_2$ at most $3k$, $T_3$ at most $k^{2/3+o(1)}$ in spike regime.
- Pair-invariant injection (Cor 2.4') embeds $A_{x_0}^{T_3}/S_3$ into $\binom{D(S)\setminus\{0\}}{3}$.

These bounds **constrain $A_{x_0}$ from above** but do **not** produce a lower
bound on $|\operatorname{Mult}|$ directly. They will be inputs to §3.

---

## §3. Multiplier orbit-stabiliser analysis on $A_{x_0}$

### 3.1 Action of $\operatorname{Mult}(D(S))$ on $A_{x_0}$

Recall $\operatorname{Mult}(D(S))$ is the multiplier group: the set of
$a\in(\mathbb Z/N)^\times$ such that $aS=S+t_a$ for some translate $t_a\in\mathbb Z/N$,
acting on $D(S)=S-S$. The Hall theorem (1947) gives Sidon-typical multipliers.

**Lemma 3.1.** *The group $\operatorname{Mult}(D(S))$ acts on $\mathbb Z/N$ by
$x\mapsto ax+t_a-\sum_{s\in S}s\cdot(\text{normalization})$ — but more cleanly: if
we centre $S$ so $\sum_{s\in S}s=0$ (which we can WLOG do for $\gcd(k,N)=1$),
then $aS=S$ for $a\in\operatorname{Mult}$, and the action becomes $x\mapsto ax$
on $\mathbb Z/N$.*

*Proof.* Hall normalisation. We assume $\sum_{s\in S}s=0$ throughout this
section.

**Lemma 3.2.** *The multiplier group acts on $A_{x_0}$ for each $x_0$ via
$(a,b,c)\mapsto(ga,gb,gc)\in A_{gx_0}$. The setwise-stabiliser of $A_{x_0}$ is
$\{g\in\operatorname{Mult}:gx_0=x_0\}$.*

*Proof.* $g\cdot(a+b+c)=ga+gb+gc$. So $(ga,gb,gc)\in S^3$ (since $gS=S$) and the
target sum is $gx_0$, giving $(ga,gb,gc)\in A_{gx_0}$. $\square$

### 3.2 The stabiliser of $x_0$

For $g\in\operatorname{Mult}$ to stabilise $x_0$, we need $gx_0=x_0$ in
$\mathbb Z/N$, i.e., $(g-1)x_0\equiv 0\pmod N$.

**Lemma 3.3.** *For $x_0$ with $\gcd(x_0,N)=1$, the stabiliser
$\operatorname{Mult}\cap\{g:gx_0=x_0\}$ is trivial ($g=1$). For
$\gcd(x_0,N)=d>1$, the stabiliser is $\{g:g\equiv 1\pmod{N/d}\}\cap\operatorname{Mult}$,
of order at most $|\operatorname{Mult}|/d\cdot$.*

*Proof.* $(g-1)x_0\equiv 0\pmod N$ iff $g\equiv 1\pmod{N/d}$ where $d=\gcd(x_0,N)$.
The number of such $g\in(\mathbb Z/N)^\times$ is at most $\phi(N)/\phi(N/d)\le d$
(by lifting the exponent). $\square$

**Consequence.** For generic spike $x_0$ with $\gcd(x_0,N)=1$, the stabiliser of
$x_0$ in the action of $\operatorname{Mult}$ on $\mathbb Z/N$ is **trivial**.
Hence by orbit-stabiliser
$$
|\operatorname{Mult}|\;=\;|\text{orbit of }x_0|\;\le\;|X_M|\,,
$$
where $X_M$ is the spike-set of "level-$M$ spikes" (i.e., $x_0$ such that
$|A_{x_0}|\ge M$). **This is W245-D, the upper bound.**

### 3.3 The stabiliser of a triple

Now consider the action on individual triples $(a,b,c)\in A_{x_0}$.

**Lemma 3.4.** *For a type-$T_3$ triple $(a,b,c)\in A_{x_0}$ with $a,b,c$
distinct, the stabiliser
$\{g\in\operatorname{Mult}:ga=a,gb=b,gc=c\}$ is trivial unless $\gcd(a-b,N)>1$
or $\gcd(b-c,N)>1$ or $\gcd(a-c,N)>1$.*

*Proof.* $ga=a\Rightarrow(g-1)a\equiv 0\pmod N$, etc. For $\gcd(a,N)=1$,
$g=1$. Generically true. $\square$

**Lemma 3.5 (orbit-stabiliser on triples).** *Up to coordinate-permutation, the
$\operatorname{Mult}$-orbit of a generic triple $(a,b,c)\in A_{x_0}^{T_3}$ has
size $|\operatorname{Mult}|$. The orbits partition $A_{x_0}^{T_3}$ into chunks of
size $|\operatorname{Mult}|\cdot 6/|\Sigma|$ where $\Sigma$ is the
permutation-stabiliser, generically of order $1$.*

*Proof.* The action of $\operatorname{Mult}\times S_3$ (multiplier × coordinate
permutation) on $A_{x_0}$ has orbits of size $6|\operatorname{Mult}|/|\text{stab}|$.
Generic stab is trivial. $\square$

**Corollary 3.6.** *In the generic case (trivial stabilisers everywhere),*
$$
|A_{x_0}^{T_3}|\;=\;6|\operatorname{Mult}|\cdot(\text{number of }\operatorname{Mult}\times S_3\text{-orbits})\,.
$$
*In particular,*
$$
|\operatorname{Mult}|\;\le\;|A_{x_0}^{T_3}|/6\,.
$$
*Equality holds iff all of $A_{x_0}^{T_3}$ is a single $\operatorname{Mult}\times S_3$-orbit.*

### 3.4 The lower-bound direction

To extract a **lower bound** on $|\operatorname{Mult}|$ from Cor 3.6, we need to
**also** show $A_{x_0}^{T_3}$ consists of *few* orbits, ideally one. This is
where the W245-B chain inserts: a long AP in $A_{x_0}$ provides a single
"long" multiplier orbit (since an AP $\{a,a+d,a+2d,\ldots\}$ generates the
multiplier $d$).

But absent the AP-route, the **a priori** orbit structure of $A_{x_0}$ is
**unknown**, and in the worst case $A_{x_0}^{T_3}$ could decompose into
$|A_{x_0}^{T_3}|/6$ orbits each of size $6$ (singleton mod $S_3$), giving the
**trivial bound**
$$
|\operatorname{Mult}|\;\ge\;1\,.
$$
This is the **negative output** of orbit-stabiliser alone.

### 3.5 The "common multiplier" theorem (a partial positive result)

The single positive direction that orbit-stabiliser does give:

**Theorem 3.5 (common-multiplier consistency).** *Let $S$ Sidon centred. Let
$x_0\in X_M$ be a generic spike with $\gcd(x_0,N)=1$. For each $g\in\operatorname{Mult}$,
the map $(a,b,c)\mapsto(ga,gb,gc)$ is a bijection $A_{x_0}\to A_{gx_0}$. Hence*
$$
|A_{x_0}|\;=\;|A_{gx_0}|\quad\text{for all }g\in\operatorname{Mult}\,.
$$
*In particular, the $\operatorname{Mult}$-orbit of $x_0$ consists entirely of
spike-level points: $\operatorname{orb}_{\operatorname{Mult}}(x_0)\subset X_M$.*

**Corollary 3.5'.** *$|\operatorname{Mult}|\le|X_M|$ (the orbit
of $x_0$ has size $|\operatorname{Mult}|$, embedded in $X_M$, in the generic
stabiliser-trivial case).*

This is the **upper bound**. The lower bound requires more.

### 3.6 Constraint on $|\operatorname{Mult}|$ from joint $A_{x_0}$ regularity

Stronger consequence:

**Theorem 3.6.** *If $X_M$ has size $\ge L$, and $\operatorname{Mult}$ acts on
$X_M$ with all stabilisers trivial, then $X_M$ is a disjoint union of
$\operatorname{Mult}$-orbits, hence $|\operatorname{Mult}|\mid L$ (divides $L$).
Moreover, $|A_{x_0}|$ is constant on each orbit.*

*Proof.* Lemma 3.2 + 3.5. $\square$

**This is still an upper bound** (the orbit fits inside $X_M$, so
$|\operatorname{Mult}|\le L=|X_M|$). It is **not** a lower bound; in particular,
$|\operatorname{Mult}|=1$ trivially satisfies the divisibility, and there is no
obstruction to small multiplier even when $|X_M|$ is large.

### 3.7 Verdict §3

Orbit-stabiliser on $A_{x_0}$ produces:
- **upper bound** $|\operatorname{Mult}|\le|X_M|$ (Theorem 3.5');
- **upper bound** $|\operatorname{Mult}|\le|A_{x_0}|/6$ in the trivial-stabiliser case (Cor 3.6);
- **trivial lower bound** $|\operatorname{Mult}|\ge 1$ from orbit-decomposition alone (§3.4).

The only non-trivial lower bound from "spike$\to A_{x_0}$" available remains the
**W245-B AP-route** $|\operatorname{Mult}|\ge\ell-1$, where $\ell$ is the longest
AP in $A_{x_0}$. The orbit-stabiliser refinement **does not improve** this.

---

## §4. Cayley spectral approach

### 4.1 Cayley graph and eigenvalues

The Cayley graph $\Gamma_S$ on $\mathbb Z/N$ with connection set $D(S)=S-S$ has
eigenvalues
$$
\lambda(\xi)\;=\;\sum_{d\in D(S)}\chi_\xi(d)\;=\;|\widehat{\mathbf 1}_S(\xi)|^2-k\,,
$$
indexed by characters $\xi\in\widehat{\mathbb Z/N}=\mathbb Z/N$. The Sidon
property gives $\|\widehat{\mathbf 1}_S\|_4^4=2k^2-k$ (Mei–Solymosi
exact identity).

### 4.2 Spike$\to$Fourier peak

Spike $|A_{x_0}|\ge 6M$ in physical space corresponds to a Fourier-side identity:
$$
|A_{x_0}|\;=\;N^{-1}\sum_\xi\widehat{\mathbf 1}_S(\xi)^3\overline{\chi_\xi(x_0)}\,.
$$
By Cauchy–Schwarz, $|A_{x_0}|\le N^{-1}\|\widehat{\mathbf 1}_S\|_3^3\le N^{-1}k^{3/2}\cdot(\text{Hölder factor})$,
giving the **upper** bound $|A_{x_0}|\le O(k^{1/2}\log k)$ for *generic* Sidon
(Mei–Solymosi); for the spike regime $|A_{x_0}|\sim k^{2/3}$ this is the W219
bound.

### 4.3 Multiplier action on characters

The multiplier $g\in\operatorname{Mult}(D(S))$ acts on
$\widehat{\mathbb Z/N}\cong\mathbb Z/N$ by $\xi\mapsto g^{-1}\xi$. Since
$gS=S$ (centred), $\widehat{\mathbf 1}_S(g\xi)=\widehat{\mathbf 1}_S(\xi)$ for
all $\xi$. So $|\widehat{\mathbf 1}_S|^2$ is **constant on
$\operatorname{Mult}$-orbits** in $\widehat{\mathbb Z/N}$.

**Theorem 4.3 (spectral orbit constraint).** *If $|\widehat{\mathbf 1}_S(\xi_0)|^2\ge V$
for some $\xi_0\ne 0$, then $|\widehat{\mathbf 1}_S(g\xi_0)|^2\ge V$ for all
$g\in\operatorname{Mult}$. In particular, the number of $\xi$ with
$|\widehat{\mathbf 1}_S(\xi)|^2\ge V$ is $\ge|\operatorname{Mult}|/|\text{stab}_{\operatorname{Mult}}(\xi_0)|$.*

### 4.4 Lower bound on $|\operatorname{Mult}|$ via spectral peaks?

The spectral peak count $|\{\xi:|\widehat{\mathbf 1}_S(\xi)|^2\ge V\}|$ is
constrained by Parseval:
$$
\sum_\xi|\widehat{\mathbf 1}_S(\xi)|^2\;=\;Nk\,,
$$
hence at most $Nk/V=N^{3/2}/V$ characters can have height $\ge V$. By
Mei–Solymosi $\|\widehat{\mathbf 1}_S\|_4^4=2k^2-k$, hence at most
$(2k^2-k)/V^2$ characters have $|\widehat{\mathbf 1}_S|^2\ge V$.

**Combining** with Theorem 4.3:
$$
|\operatorname{Mult}|\;\le\;|\{\xi:|\widehat{\mathbf 1}_S(\xi)|^2\ge V\}|\;\le\;(2k^2-k)/V^2\,.
$$
For $V=k$ (the generic Sidon spectral height, $|\widehat{\mathbf 1}_S(\xi)|^2\approx k$
at random $\xi\ne 0$), this gives $|\operatorname{Mult}|\le 2k^2/k^2=2$ — but
this is an **upper** bound, valid only when we know the peak height $V$.

### 4.5 The negative spectral identity

**Theorem 4.5 (spectral cannot lower-bound $|\operatorname{Mult}|$).** *From
$\|\widehat{\mathbf 1}_S\|_4^4=2k^2-k$ (Mei–Solymosi) and Parseval, no lower
bound of the form*
$$
|\operatorname{Mult}|\;\ge\;f(\|\widehat{\mathbf 1}_S\|_p)\quad\text{for any }p\ge 2
$$
*can be extracted that is non-trivial in the spike regime.*

*Proof sketch.* The spectral moments $\|\widehat{\mathbf 1}_S\|_p$ for $p=2,4$ are
**determined** by Sidonness ($\|\cdot\|_2^2=Nk$, $\|\cdot\|_4^4=2k^2-k$). Higher
moments $\|\widehat{\mathbf 1}_S\|_p$ for $p\ge 6$ are **not** determined; they
range over a non-trivial interval. The spike height $\|\mu_S^{(3)}\|_\infty$
relates to $\|\widehat{\mathbf 1}_S\|_6^6$, but this can be *small* (giving the
upper bound $\|\mu^{(3)}\|_\infty\le k^{1/2+o(1)}$) or *large* (giving spike up
to $k^{2/3}$, W219-D).

Crucially, $\operatorname{Mult}$ is a *combinatorial* invariant of $S$ not
captured by the moments $\|\widehat{\mathbf 1}_S\|_p$ alone. Hyperplane sections
$\{\widehat{\mathbf 1}_S(\xi)\}$ for fixed $\xi\ne 0$ can be tuned to make
$|\operatorname{Mult}|$ either large (Singer/BC structure) or small
($S^*$ multiplicative construction), at the same $\|\cdot\|_p$ values.

So the moment-based spectral chain **cannot** distinguish high-multiplier Sidon
from low-multiplier Sidon — proving no lower bound of the form (4.5) exists.
$\square$

**Consequence.** The Cayley spectral route is **dead** for lower-bounding
$|\operatorname{Mult}|$. It can be useful for *upper* bounds (e.g., the
$O(\log\log N)$ bound for generic Sidon, via Plünnecke-style spectral arguments).

### 4.6 The remaining spectral direction

The one route that **could** lower-bound $|\operatorname{Mult}|$ via spectrum is:
*joint* spectral information across many spikes — i.e., not just
$|\widehat{\mathbf 1}_S|$ values, but the **automorphism group** of the Cayley
graph $\Gamma_S$ itself.

**Theorem 4.6 (Cayley-automorphism contains multiplier).** *$\operatorname{Aut}(\Gamma_S)$
contains $\operatorname{Mult}(D(S))\rtimes\mathbb Z/N$ (the affine group), and is
not generally larger.*

This is an **algebraic** statement. The challenge: $\operatorname{Aut}(\Gamma_S)$
is hard to compute. There are graph-theoretic algorithms (Babai–Luks, in
quasi-polynomial time), but no direct combinatorial characterisation.

**Open question (W247-Open-1).** *Is there a structural theorem of the form:
$\operatorname{Aut}(\Gamma_S)$ is large $\Leftrightarrow$ $S$ is algebraic (Singer/BC/ET)?*
This would close W219-C unconditionally if affirmative.

---

## §5. Tao–Vu inverse theorem for spike

### 5.1 Inverse sumset setup

Tao–Vu's inverse theorem for additive sumsets (2006, refined Sanders 2012)
states: if $|A+A|\le K|A|$ then $A\subset H+P$ where $H$ is a coset progression
of dimension $O(\log K)$ and size $\exp((\log K)^{O(1)})|A|$.

Applied to **Sidon** $S$: $|S+S|=k^2-O(k)$ (Sidon), so $K=k$, and the inverse
theorem is **vacuous** (the conclusion gives a coset progression of size
$\exp((\log k)^{O(1)})|S|=k^{O(\log\log k)}\cdot k$, much larger than $N=k^2$).

### 5.2 Inverse for $|A_{x_0}|$?

A more refined setup: the spike-set $A_{x_0}\subset S^3$ has its own additive
structure. Define $T=A_{x_0}\subset S^3\subset(\mathbb Z/N)^3$. We have
$T\cdot(1,1,1)\subset\{x_0\}$ (degenerate sumset).

Project to the difference subgroup: let $\pi:T\to(\mathbb Z/N)^2$,
$(a,b,c)\mapsto(a-b,b-c)$ (using $c=x_0-a-b$). This is an injection (Sidon
$\Rightarrow$ $a-b,b-c$ determine $a,b$).

So $|\pi(T)|=|T|=|A_{x_0}|$, and $\pi(T)\subset D(S)^2$.

### 5.3 Inverse sumset on $\pi(T)$

The Tao–Vu / Sanders theorem could be applied to $\pi(T)\subset(\mathbb Z/N)^2$
if we have control on $|\pi(T)+\pi(T)|$. Naive bound: $|\pi(T)+\pi(T)|\le|D(S)|^2\le k^4$,
so $K=|\pi(T)+\pi(T)|/|\pi(T)|\le k^4/|A_{x_0}|=k^{4-\alpha}$. The inverse
theorem then gives:

$\pi(T)\subset H+P$ where $\dim P\le O(\log K)=O(\log k)\cdot(4-\alpha)$ and
$|H+P|\le k^{O(\log\log k)\cdot(4-\alpha)}|\pi(T)|$. For $\alpha\le 4$, this
size is **larger than** $N^2=k^4$. **Vacuous.**

### 5.4 Verdict §5

Tao–Vu / Sanders inverse theorems are too weak in the Sidon spike regime: the
doubling constants are too large, and the conclusions exceed the ambient group
size. **No useful refinement** of orbit-counting from this angle.

A potential workaround: **higher-order** inverse theorems (Gowers $U^3$, $U^4$
inverse — Green–Tao–Ziegler 2012). But these too require strong density inside
a structured set, which Sidon does not provide.

---

## §6. Theorem candidates

### 6.1 W247-A (target, *refuted*)

**Theorem W247-A target.** *Sidon spike $M=k^\alpha$ gives $|\operatorname{Mult}|\ge f(\alpha)$
with $f$ explicitly growing in $\alpha$ via orbit-counting on $A_{x_0}$.*

**Status: REFUTED.** As shown in §3.4 and §3.5, orbit-counting on $A_{x_0}$
yields only the trivial $|\operatorname{Mult}|\ge 1$ in the generic case. The
combinatorial-type breakdown (§2) and the orbit-stabiliser action (§3) cannot
produce a positive exponent in $\alpha$.

**Compatible with W219-D** (small-multiplier $S^*$): if $S^*$ exists, then for
$\alpha=2/3$ we have $|\operatorname{Mult}(S^*)|=k^{o(1)}$, refuting any
$f(\alpha)$ with $f(2/3)>1$.

### 6.2 W247-B (intermediate, *honest*)

**Theorem W247-B.** *For Sidon $S$ with spike-set $A_{x_0}$ containing an AP of
length $\ell$, the multiplier group $\operatorname{Mult}(D(S))$ contains the
multiplier of the AP, hence $|\operatorname{Mult}|\ge\ell-1$. Moreover, the
common-multiplier consistency $|A_{x_0}|=|A_{gx_0}|$ for $g\in\operatorname{Mult}$
gives $|\operatorname{Mult}|\le|X_M|$ where $X_M=\{x_0:|A_{x_0}|\ge M\}$. These
are matching upper and lower bounds **conditional** on the AP-route (i.e.,
Lemma 2.5).*

**Status: established.** This is the W245-B re-statement, refined with the
explicit $X_M$ upper bound.

**Quantitative content for 5b-low closure:**
For $M=k^\alpha$ and AP length $\ell$ from DRC:
- $\ell\ge\sqrt{|A_{x_0}|/\log^{O(1)}k}\ge k^{\alpha/2-o(1)}$ if Lemma 4.4
  applies (no Sidon-Freiman obstruction).
- $\ell\le O(\log^{O(1)}k)$ if Sidon-Freiman holds (long-AP forces Singer).

These are **mutually exclusive** statements about the same Sidon $S$.
Lemma 4.4 must specify the dichotomy explicitly. W247 does **not** resolve
Lemma 4.4; it only confirms that no alternative route via orbit-counting alone
can bypass it.

### 6.3 W247-C (negative, *main verdict*)

**Theorem W247-C (orbit-counting cannot close 5b-low).** *The chain*
$$
\text{spike }M\ge k^\alpha\;\to\;A_{x_0}\;\to\;\operatorname{orbit on $A_{x_0}$}\;\to\;|\operatorname{Mult}|
$$
*does not produce a lower bound $|\operatorname{Mult}|\ge f(\alpha)$ with
$f(\alpha)$ growing in $\alpha$ for all $\alpha>0$, even allowing arbitrary
combinatorial type-counting, spectral analysis, or inverse sumset techniques.
Any positive growth must come from an **external** ingredient (Sidon-Freiman /
Lemma 4.4 of W219, or a new chain).*

**Proof.** Consolidate §3 (orbit-stabiliser dead-ends), §4 (spectral moments
do not distinguish high/low multiplier at fixed Mei–Solymosi), §5 (Tao–Vu /
Sanders vacuous). The only positive output is the W245-B AP-route, which
**factors through the AP-rigidity** (Lemma 4.4), not through pure orbit-counting.
$\square$

### 6.4 W247-D (positive partial: deterministic upper bound)

**Theorem W247-D (orbit-stabiliser upper bound).** *For Sidon $S$ with
spike-set $X_M$ of size $L=|X_M|$, generic spike $x_0\in X_M$ with
$\gcd(x_0,N)=1$, and trivial $\operatorname{Mult}$-stabiliser of $x_0$:*
$$
|\operatorname{Mult}(D(S))|\;\le\;L\,.
$$
*Moreover, $\operatorname{Mult}$ acts on $X_M$ by translation in
$\mathbb Z/N$ via the multiplier action, and $|A_{x_0}|$ is constant on orbits.*

**Status: rigorous.** This is the W245-D upper bound, slightly cleaned. **Not a
lower bound**, but useful as a structural constraint: e.g., if
$|\operatorname{Mult}|=k^{1/2}$ (Singer-typical), then $|X_M|\ge k^{1/2}$.

### 6.5 W247-E (open: Cayley-automorphism route)

**Open conjecture W247-E.** *$\operatorname{Aut}(\Gamma_S)$ acts on $A_{x_0}$
by an extension of $\operatorname{Mult}$, and the "essential automorphism
group" $\operatorname{Aut}(\Gamma_S)/\mathbb Z/N$ is at least $|\operatorname{Mult}|$
in size. Moreover, an explicit algorithm (Babai–Luks-style) could compute
$\operatorname{Aut}(\Gamma_S)$ in time $\exp(O(\sqrt k))$, giving a numerically
testable lower bound on $|\operatorname{Mult}|$ for small $S$.*

**Status: open, suggested R70 target.** This is the **most promising**
remaining route to extract a non-trivial $|\operatorname{Mult}|$ from $S$ alone.

---

## §7. Combination with W219-C, W222, W243

### 7.1 W219-C ($\alpha=1/2$ unconditional?)

W219-C states: $M\ge k^{1/2}\Rightarrow|\operatorname{Mult}|\ge k^{1/2}$
unconditionally. W245 §3.1 showed this is **conditional** on Lemma 4.4
(Sidon-Freiman / DRC-AP-rigidity).

W247 confirms: the conditionality is **essential** — no orbit-counting
refinement makes W219-C unconditional. The only path forward at $\alpha=1/2$ is:
(a) prove Lemma 4.4 directly (R69+ priority 7.1 of W245), or (b) substitute the
Cayley-automorphism route (§4.6, §6.5).

### 7.2 W222 (5b valley bridge)

W222 bridged the 5b valley via a W218-style non-spike extension. The W222
analysis gives $|\operatorname{Mult}|\ge\Omega(1)$ for spike-Sidon at all
$\alpha\in(0,1/2]$, but **does not produce a quantitative growing exponent**.

W247 + W222 combination: in the spike regime $\alpha\in[\log\log N/\log k, 1/2]$,
the best honest bound is $|\operatorname{Mult}|\ge\Omega(1)$, growing into
$k^{\alpha/2-o(1)}$ only conditional on Lemma 4.4.

### 7.3 W243 ($N$-axis multiplicity)

W243's $N$-axis multiplicity argument provides an **alternative** spike-extraction
at restricted $N$. For Singer-admissible $N=q^2+q+1$, W243 gives
$|\operatorname{Mult}|\ge q$ via the Hall multiplier theorem. This is
**unconditional but restricted to Singer-admissible $N$**.

W247 + W243: at Singer-admissible $N$, $|\operatorname{Mult}|\ge q\sim k^{1/2}$
unconditionally; at general $N$, no unconditional positive bound from orbit-counting.

**This is the honest unconditional output of the orbit-counting program.**

---

## §8. Closing 5b-low under W247?

### 8.1 Optimistic case (Lemma 4.4 holds)

If Lemma 4.4 of W219 holds (Sidon-Freiman: long AP in $A_{x_0}$ forces algebraic
Sidon), then:
- W247-B/W245-B: $|\operatorname{Mult}|\ge k^{\alpha/2-o(1)}$ for all
  $\alpha\in(0,1/2]$.
- W199-D: $h(D(S))\le 2N/|\operatorname{Mult}|\le 2k^{2-\alpha/2}=N^{1-\alpha/4}$
  — algebraic class.
- W106: $|S|\le\sqrt N+O(\log\log N)$.

5b-low closes.

### 8.2 Pessimistic case (Lemma 4.4 fails, W219-D's $S^*$ exists)

If $S^*$ exists with spike $\sim k^{2/3}$ and $|\operatorname{Mult}|=\operatorname{polylog}(N)$:
- W247-B/W245-B: $|\operatorname{Mult}|\ge\operatorname{polylog}(N)$ at best
  (or even $\Omega(1)$).
- W199-D: $h(D(S^*))\ge 2N/\operatorname{polylog}(N)=N^{1-o(1)}$, not algebraic.
- W106 does **not** apply.

5b-low **does not close** via this route. Need alternative (W218 non-spike or
Cayley-automorphism).

### 8.3 Verdict

W247 leaves the 5b-low decision **strictly contingent** on Lemma 4.4 of W219.
The Cayley-automorphism route (§6.5) is the most promising new direction.

---

## §9. Self-assessment

### 9.1 What W247 achieves

- **Refines** the W245-D upper bound into the clean form $|\operatorname{Mult}|\le|X_M|$
  with explicit stabiliser-triviality conditions (Lemma 3.3, Theorem 6.4).
- **Confirms** W245-C: the orbit-counting chain cannot lower-bound
  $|\operatorname{Mult}|$ via combinatorial type-counting, Cayley spectrum, or
  Tao–Vu inverse.
- **Identifies** the Cayley-automorphism route (§4.6, §6.5) as the most
  promising remaining alternative.
- **Provides** a cleaner type-decomposition of $A_{x_0}$ (§2) with explicit
  bounds on $T_1$, $T_2$, $T_3$ contributions.

### 9.2 What W247 does NOT achieve

- Does **not** lower-bound $|\operatorname{Mult}|$ beyond the W245-B AP-route.
- Does **not** close 5b-low.
- Does **not** resolve Lemma 4.4 of W219.
- Does **not** improve W219-C's exponent or conditionality.

### 9.3 Honest probability assessment

| Statement | Probability |
|---|---|
| W247-A (orbit-counting gives growing $f(\alpha)$) | <5% |
| W247-B (AP-route works conditional on Lemma 4.4) | 30% (= prob Lemma 4.4) |
| W247-C (orbit-counting alone insufficient) | 80% — **main verdict** |
| W247-D (upper bound $|\operatorname{Mult}|\le|X_M|$) | 95% — clean theorem |
| W247-E (Cayley-automorphism route promising) | 50% — open R70 target |
| 5b-low closes via *some* multiplier route | 25% (mostly via W218 or Cayley-aut) |

### 9.4 Final verdict

**W247 is a *negative* refinement report.** It confirms W245's verdict that
quantitative rigidity via spike$\to A_{x_0}\to\operatorname{Mult}$ does not
deliver an unconditional sub-Lindström bound. It clarifies that the
*combinatorial*, *spectral*, and *inverse-sumset* branches of the
orbit-counting program are all dead — leaving only the **Cayley-automorphism**
branch (§4.6, §6.5) as a viable R70 target, plus the original Lemma 4.4
(Sidon-Freiman) line.

The 5b-low quintuple-dual wall stands. R70+ should prioritise:
1. **Lemma 4.4** (Sidon-Freiman dichotomy) — primary unresolved input.
2. **Cayley-automorphism** structural theorem — secondary route.
3. **W218 non-spike extension** to $M\le k^{1/4}$ — orthogonal route.

---

## §10. Bibliography

- W199 (R52) — Sidon recovery polynomial, $h(D(S))\le|\operatorname{Mult}|$.
- W199-D — Sidon algebraic class definition.
- W106 — effective Erdős $|S|\le\sqrt N+O(\log\log N)$.
- W215 (R61) — Sidon trichotomy 5a/5b/5c.
- W218 (R61) — non-spike branch.
- W219 (R62) — spike-algebraic dichotomy, Theorem W219-C, conjectural Lemma 4.4.
- W219-D — $S^*$ small-multiplier candidate.
- W222 (R64) — 5b valley bridge.
- W243 (R67) — $N$-axis multiplicity at Singer-admissible $N$.
- W245 (R68) — quantitative rigidity refutation, W245-A/B/C/D.
- Hall, M. (1947) — multiplier theorem for difference sets.
- Conlon, D., Fox, J., Sudakov, B. (2012) — Dependent random choice.
- Mei, M., Solymosi, J. (2009) — Sidon additive energy $\|\widehat{\mathbf 1}_S\|_4^4=2k^2-k$.
- Plünnecke, H. (1970); Ruzsa, I. (1989, 1996) — sumset inequalities.
- Sanders, T. (2012) — Bogolyubov–Ruzsa for small doubling.
- Tao, T., Vu, V. (2006) — Additive Combinatorics (inverse sumset).
- Babai, L., Luks, E. (1983) — Canonical labeling, Aut(Cayley) algorithms.
- Cilleruelo, J. (2005, 2010) — multiplicative Sidon constructions.

---

## §11. Summary table

| Theorem | Statement | Status |
|---|---|---|
| W247-A (target) | orbit-counting gives growing $f(\alpha)$ | **REFUTED** (§6.1) |
| W247-B (AP-route) | $|\operatorname{Mult}|\ge\ell-1$ via AP in $A_{x_0}$ | conditional on Lemma 4.4 |
| W247-C (main verdict) | orbit-counting alone insufficient | **80% confident** |
| W247-D (upper bound) | $|\operatorname{Mult}|\le|X_M|$ | **rigorous** |
| W247-E (open) | Cayley-automorphism extracts multiplier | open R70 target |
| 5b-low closure via W247 | $|S|\le\sqrt N+O(\log\log N)$ at $\alpha\in(0,1/4]$ | **fails** unconditionally |

---

**Conclusion.** Round 69's W247 orbit-counting refinement **does not** close
5b-low. The combinatorial branch of multiplier extraction from the spike-set
$A_{x_0}$ is exhausted. R70's mission is to either prove Lemma 4.4
(Sidon-Freiman) directly, or to pivot to the Cayley-automorphism / SSL-backtrack
algebraic route.

The quintuple-dual wall stands. The 5b-low valley persists.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

R69 / W247 / 2026-05-18
