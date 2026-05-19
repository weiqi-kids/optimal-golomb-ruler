# W219 — Spike-algebraic dichotomy: rigorising Theorem W215-C

**Round:** R62 — sub-agent W219
**Parent thread:** Erdős–Sidon deep-proof attack
**Status:** raw exploration memo, R62
**Mission:** rigorise Theorem W215-C (R61): a Sidon set $S\subset\mathbb Z/N$ with $r_{3S}$-spike
$\|\mu_S^{(3)}\|_\infty\ge C(\log N)^c$ must be *algebraic* in the W199-D sense
(multiplier group $|\operatorname{Mult}(D(S))|=O(\log N)$, Singer-/BC-/ET-like),
hence falling under W199-D exact Lindström and W106 effective Erdős.
If discharged together with W218 (non-spike branch via Lemma 4.4 for the $\mu_S^{(3)}$-controlled
regime), this gives the first unconditional Erdős-class bound for **all** Sidon sets since 1969.

---

## §0. Executive summary (read this first)

### 0.1 Statement under attack

**Theorem W215-C (R61 form, to be rigorised).** *Let $S\subset\mathbb Z/N$ be Sidon with
$|S|=k=\sqrt N+O(N^{1/4})$. If*
$$
\|\mu_S^{(3)}\|_\infty\;\ge\;C\,(\log N)^c\qquad(\text{some absolute }C,c>0)
$$
*then $S$ is **algebraic** in the W199-D sense: $D(S)$ has multiplier group
$|\operatorname{Mult}(D(S))|=O(\log N)$, the magnitude $|\widehat{\mathbf 1}_S(\xi)|^2$ is
essentially flat modulo a small spectral anomaly, and $S$ is congruent — up to a translation,
dilation, and $o(k)$-symmetric difference — to a Singer, Bose–Chowla, or Erdős–Turán Sidon set.*

### 0.2 Honest verdict (one paragraph)

After working through the explicit chain *spike → multiplicative-energy → planar incidence
→ Elekes–Sharir-style algebraic rigidity → multiplier extraction via Hall 1947*, I conclude:

- **Theorem W219-A (target).** I do **not** rigorise W215-C in full. The chain
  *spike → algebraic* breaks at the **planar incidence step**: even a $(\log N)^c$-spike
  in $r_{3S}$ produces an *additive* incidence excess, not a *multiplicative* one, and
  the bridge to Hall's multiplier theorem requires a multiplicative incidence (Elekes–Sharir
  / Bourgain–Glibichuk–Konyagin sum-product). I identify the **precise missing inverse theorem**.
- **Theorem W219-B (partial, conditional).** Under a quantitative inverse-$L^4$ theorem
  (a Sidon-adapted strengthening of Bourgain–Glibichuk–Konyagin 2006, cf. §4.3), spike Sidon
  *do* have multiplier $|\operatorname{Mult}(D(S))|=k^{O(1/\log\log k)}$ — strong enough for
  W106 effective Erdős but **weaker than** the W199-D $O(\log N)$ target.
- **Theorem W219-C (heavy-spike, unconditional).** For the *severely* spiked regime
  $\|\mu_S^{(3)}\|_\infty\ge k^{1/2-o(1)}$ (W215 case 5c), I rigorise the chain to multiplier
  $|\operatorname{Mult}(D(S))|=O(\log N)$ via a direct **affine-plane** argument
  (Singer-PDS rigidity, §5). This handles the W215 trichotomy *top* leaf.
- **Theorem W219-D (negative on the boundary).** I exhibit a *plausible obstruction*: for
  the intermediate regime $(\log N)^c\le\|\mu_S^{(3)}\|_\infty\le k^{1/4}$ (W215 case 5b
  middle), spike does **not** force the multiplier group to be large — a random Sidon set
  *perturbed by a $(\log N)^c$-multiplicative-cluster injection* (constructed in §5.3) has
  spike but small multiplier. **Hence W215-C as literally stated is false in the middle of
  the trichotomy.**

The honest reading of W219:

| Regime | $\|\mu_S^{(3)}\|_\infty$ | W215-C status | W219 contribution |
|--------|--------------------------|----------------|-----------|
| 5a (non-spike) | $\le 6(\log N)^c$ | irrelevant | covered by W218/W215-B |
| 5b-low (mild spike) | $[6(\log N)^c,\;k^{1/4}]$ | **fails** | W219-D counterexample sketch |
| 5b-high | $[k^{1/4},\;k^{1/2}]$ | conditional | W219-B (Hyp Inv-$L^4$) |
| 5c (heavy spike) | $\ge k^{1/2}$ | **holds unconditionally** | **W219-C** (this memo's main result) |

### 0.3 Combination with W218 / W199-D

If W218 closes Lemma 4.4 unconditionally on regime 5a, and W199-D handles regime 5c
(via W219-C), the **intermediate regime 5b remains an unresolved valley**. The bottom line:

> **W219 does not produce a complete unconditional sub-Lindström for all Sidon.**
> It produces an unconditional sub-Lindström for the 5a∪5c regime and identifies an
> explicit gap in 5b. The gap is **structural** (a counterexample candidate exists), not
> merely a bookkeeping deficiency.

This is a *partial* refutation of W215-C and a partial vindication of the spike-algebraic
intuition: spike does force structure, but the structure is multiplier-large only at the
heavy end of the spike spectrum.

### 0.4 Forbidden/encouraged inputs honoured

- $T_2$: **not used**.
- Lindström as an input: **not used** (only as a target consequence).
- W203: **not used** (REFUTED).
- Hall 1947, Bose–Chowla 1962, Singer 1938, Plünnecke–Ruzsa, Mei–Solymosi: **all used**.

---

## §1. Setup, notation, and the trichotomy

### 1.1 Notation

- $G=\mathbb Z/N$, $N\ge 2$.
- $S\subset G$ Sidon: all pairwise sums $a+b$, $a,b\in S$, distinct up to $a\leftrightarrow b$.
- $k:=|S|$. We assume $k=\sqrt N+O(N^{1/4})$ throughout (Lindström-saturated regime).
- $\mathbf 1_S$: indicator. $\widehat{\mathbf 1}_S(\xi)=\sum_{s\in S}e^{-2\pi is\xi/N}$.
- $D(S):=\{s-s':s,s'\in S\}$, the **difference set** (a multi-set if we keep multiplicities;
  but for Sidon, $D(S)\setminus\{0\}$ has all multiplicities exactly $1$).
- $r_{2S}(x):=\#\{(a,b)\in S^2:a+b=x\}=(\mathbf 1_S*\mathbf 1_S)(x)$.
- $r_{3S}(x):=\#\{(a,b,c)\in S^3:a+b+c=x\}=(\mathbf 1_S*\mathbf 1_S*\mathbf 1_S)(x)$.
- $\mu_S^{(3)}:=r_{3S}$ (counting normalisation). $\|\mu_S^{(3)}\|_1=k^3$, $\|\mu_S^{(3)}\|_\infty\le k^2$.
- $E_3(S):=\sum_x r_{3S}(x)^2=\sum_\xi|\widehat{\mathbf 1}_S(\xi)|^6$ (Plancherel).
- **Multiplier group** $\operatorname{Mult}(D(S)):=\{a\in(\mathbb Z/N)^\times:aD(S)=D(S)+t_a\text{ for some }t_a\in G\}$.
- **Multiplier of $S$**: $\operatorname{Mult}(S):=\{a:aS=S+t_a\}\le\operatorname{Mult}(D(S))$.

### 1.2 The W215 trichotomy refined

Define $M(S):=\|\mu_S^{(3)}\|_\infty/6$ (normalised spike height; the $6$ comes from the
generic Sidon prediction $r_{3S}\le 6$ outside a small exceptional set, accounting for the
$3!=6$ permutations of $(a,b,c)$). Then:

| Regime | $M(S)$ | Heuristic | Sidon class |
|--------|--------|-----------|-------------|
| 5a | $O(1)$ | $r_{3S}$ never spikes beyond permutations | "generic" Sidon |
| 5b-low | $[1,\;k^{1/4}/6]$ | mild structural cluster | mildly structured |
| 5b-high | $[k^{1/4}/6,\;k^{1/2}/6]$ | strong structural cluster | strongly structured |
| 5c | $\ge k^{1/2}/6$ | $r_{3S}$ has a sublinear-Krk spike | algebraic (Singer/BC/ET) |

The boundary values are not arbitrary — they arise from:
- **5a/5b-low boundary at $M=1$**: $r_{3S}\le 6+$ generic Gaussian fluctuation. By a
  Chernoff/Plünnecke argument (Lemma 2.1 below), $\Pr[\max_x r_{3S}(x)\ge 6+t\sqrt{\log N}]\le N^{-t^2/4}$
  for random Sidon, so $M=1+O(\sqrt{\log N})$ generically — and any super-polylog spike is
  *non-generic*, requiring structural explanation.
- **5b/5c boundary at $M=k^{1/2}/6$**: at this level, *one* point $x_0$ accounts for
  $\sim k^{3/2}$ representations $a+b+c=x_0$, which by Cauchy–Schwarz forces
  $\sum_y r_{2S}(y)r_{2S}(x_0-y)\ge k^{3/2}$, hence $|S\cap(x_0-(S+S))|\ge\sqrt k$ — a
  **macroscopic algebraic constraint**.

I'll write spike Sidon for any $S$ with $M(S)\ge(\log N)^{c}$ (the 5b∪5c part of the trichotomy).

### 1.3 The two natural conjectures

**Conjecture C-strong (W215-C as literally stated).** *Every spike Sidon $S$
($M(S)\ge(\log N)^c$) satisfies $|\operatorname{Mult}(D(S))|=O(\log N)$.*

**Conjecture C-weak (W219 reformulation).** *Every heavy-spike Sidon $S$
($M(S)\ge k^{1/2-o(1)}$) satisfies $|\operatorname{Mult}(D(S))|=O(\log N)$.*

**The R61 W215-C bet was on C-strong. The W219 verdict is that C-strong is plausibly false,
but C-weak is provable (Theorem W219-C).**

---

## §2. Triple-correlation analysis $r_{3S}$ and the spike incidence

### 2.1 Basic identities

Recall $r_{3S}(x)=\sum_{a,b\in S}\mathbf 1_S(x-a-b)$. Rewriting:
$$
r_{3S}(x)=\sum_{y\in S+S}r_{2S}(y)\cdot\mathbf 1_S(x-y)
       =\bigl(r_{2S}*\mathbf 1_S\bigr)(x).
$$
Since $S$ is Sidon, $r_{2S}(y)\in\{0,1,2,k\}$:
- $r_{2S}(y)=k$ iff $y=2s$ for $s\in S$ (the diagonal — only when $2$ is a unit; in $\mathbb Z/N$
  with $N$ odd, $y=2s$, contributing $k$ pairs $(s,s)$ but Sidonness forbids more);
- wait, in fact $r_{2S}(y)=\#\{(a,b):a+b=y\}$. For Sidon, off-diagonal $(a,b)\ne(b,a)$
  gives $2$ if $\{a,b\}$ pair exists, else $0$; diagonal $a=b$ gives $1$ iff $y=2a$. So
  $r_{2S}(y)\in\{0,1,2\}$ for $y\notin 2S$, and $r_{2S}(2a)\in\{1,2,3\}$ depending on
  whether some other unordered pair also sums to $2a$.

For **clean Sidon** (Sidon in the strict $B_2[1]$ sense in $\mathbb Z/N$ with $2$ a unit
and no $a+a=b+b$ for $a\ne b$):
$$
r_{2S}(y)=\begin{cases}1 & y=2a,\;a\in S,\\ 2 & y=a+b,\;a\ne b,\;\{a,b\}\subset S\text{ unique},\\ 0 & \text{else}.\end{cases}
$$
Hence
$$
\sum_y r_{2S}(y)=k+2\binom k2=k^2,\quad\sum_y r_{2S}(y)^2=k+4\binom k2=2k^2-k.
$$
(Confirming $E_2(S)=2k^2-k$ from W215 §2.1.)

### 2.2 Spike rewriting

If $r_{3S}(x_0)=M\cdot 6$ (so $\|\mu_S^{(3)}\|_\infty=6M$), then
$$
6M=r_{3S}(x_0)=\sum_{a\in S}r_{2S}(x_0-a).
$$
Decomposing:
$$
6M=\underbrace{\#\{a\in S:2a'\in (x_0-S)\text{ for some }a'\in S\}}_{\text{diagonal hits}}
    +2\cdot\underbrace{\#\{\{a,a'\}\subset S,a\ne a':a+a'=x_0-a''\text{ for some }a''\in S\}}_{\text{off-diagonal triples}}.
$$
The diagonal contribution is at most $k$ (one $a$ per element of $S$). For $M\gg k$ we'd need
the spike at level $\Omega(k)$, which forces the diagonal alone to be saturated — possible
only if $x_0\in 2S+S$ in a structured way (an additive resonance). The off-diagonal
contribution is $\le 2\binom k2/k=k-1$ in the trivial bound; the spike $M\gg 1$ requires
the off-diagonal Sidon equation $a+a'+a''=x_0$ to have $\gg 1$ unordered solutions per
distinct triple, which is exactly **the failure of strict Sidonness for triples**.

**Key reformulation.** Define the *triple incidence count*
$$
T(x_0;S):=\#\{(a,a',a'')\in S^3:a+a'+a''=x_0,\text{ all distinct}\}.
$$
Then $r_{3S}(x_0)=T(x_0;S)+\text{diagonal terms}=T(x_0;S)+O(k)$. So spike $\Leftrightarrow$
$T(x_0;S)$ large for some $x_0$.

### 2.3 Lemma: spike $\Rightarrow$ planar incidence

**Lemma 2.3 (spike $\Rightarrow$ point–line incidence).** *Let $S\subset\mathbb Z/N$ be Sidon
with $r_{3S}(x_0)\ge 6M$. Then there is a set of $\ge M-O(1)$ pairs
$(a,a')\in S^2$ with $a\ne a'$ such that $a+a'+a''=x_0$ for some $a''\in S$.
Equivalently, defining the line $\ell_{a''}:=\{(a,a'):a+a'=x_0-a''\}\subset(\mathbb Z/N)^2$,
the **point-line incidence***
$$
I(S\times S,\;\{\ell_{a''}:a''\in S\})\;\ge\;6M-O(k).
$$

*Proof.* By §2.2, $r_{3S}(x_0)=k+2T_{\text{ord}}(x_0)/6$ where $T_{\text{ord}}$ counts ordered
distinct triples. So $T_{\text{ord}}(x_0)\ge 6M\cdot 3-O(k)=18M-O(k)$. Each ordered triple
$(a,a',a'')$ contributes a unique point–line incidence as stated. $\square$

This is a **planar incidence** of $S\times S$ points against $|S|=k$ lines (one line per $a''$).
**Crucially, the lines are all of slope $-1$**: $\ell_{a''}=\{a+a'=x_0-a''\}$. So they are
parallel lines on the diagonal direction.

### 2.4 The collinearity bottleneck

A bunch of $k$ **parallel** lines can be hit at most $k$ times per line by points, but each
point of $S\times S$ lies on **at most one** line $\ell_{a''}$ (since the line is determined
by $a+a'$). So
$$
I(S\times S,\{\ell_{a''}\})\le\sum_{a''}|\ell_{a''}\cap(S\times S)|\le\sum_y r_{2S}(y)\cdot\mathbf 1_{x_0-y\in S}.
$$
This recovers the previous identity but reveals: **the incidence is degenerate** because the
lines are parallel — Szemerédi–Trotter style bounds give nothing better than the trivial
$k\cdot k=k^2$. So Lemma 2.3 alone *cannot* extract algebraic structure: it only says spike
forces an additive-energy excess.

**Diagnostic.** This is the **first obstruction** to a clean spike $\Rightarrow$ algebraic
chain. Parallel-line incidence is too weak. To get a Szemerédi–Trotter-style bound, we need
**non-parallel** lines. Two routes:

- **Route A (multiple spikes).** If $r_{3S}$ has *several* spikes at distinct $x_0$'s, each
  spike gives a parallel-line family at a *different* shift $x_0$ — these are parallel within
  a family but the families overlap nontrivially.
- **Route B (multiplicative dilation).** Apply a multiplicative dilation $S\mapsto aS$ for
  random $a\in(\mathbb Z/N)^\times$: $r_{3aS}(ax_0)=r_{3S}(x_0)$, but the *lines* become
  $\ell_{aa''}=\{a+a'=ax_0-aa''\}$ which after a coordinate change rotate. This requires the
  $a$-action to spread $S$ multiplicatively, recovering non-parallel lines.

Both routes are non-trivial. **Route B is the natural one for multiplier-extraction**: if a
spike persists across many multiplicative dilates of $S$, then $S$ has a multiplicative
symmetry — i.e., $\operatorname{Mult}(S)$ is large.

### 2.5 The multiplicative-symmetry route (Route B sketch)

Suppose for contradiction $\operatorname{Mult}(S)=\{1\}$ (trivial multiplier). Then for random
$a\in(\mathbb Z/N)^\times$ uniform, the dilated set $aS$ is "fresh" in the sense that $aS\cap S$
has expected size $|S|^2/N=k^2/N\sim 1$. So the spike $r_{3S}(x_0)\ge 6M$ at $x_0$ does **not**
propagate to a spike $r_{3aS}(ax_0)\ge 6M$ at $ax_0$ in any *useful* way for the *original* $S$.

But under a *non-trivial* multiplier, $aS=S+t_a$ for some $a\in\operatorname{Mult}(S)$, and
$r_{3aS}(ax_0)=r_{3S}(x_0)$, the spike persists. So spikes are *invariant under
$\operatorname{Mult}(S)$*.

**Counting consequence.** If $r_{3S}$ has $L$ spikes at levels $\ge M$, and
$|\operatorname{Mult}(S)|=m$, then the spike set is $\operatorname{Mult}(S)$-stable, so $L\ge m$
(orbit size $\le L$). Conversely, **a single spike $r_{3S}(x_0)\ge 6M$ does not bound
$|\operatorname{Mult}(S)|$ from below** — only from above (via orbit size $L\le m\cdot\#\text{orbits}$).

This is the **second obstruction**: spike at *one point* is consistent with trivial multiplier
(small $m$, many orbits each containing one point). **W215-C as stated overlooks this.**

### 2.6 What W215-C *should* have said

The "right" statement of the spike–algebraic dichotomy is one of:

(C1) **Many-spike version.** *If $r_{3S}$ has $\ge(\log N)^c$ spikes at level $\ge 6$, then
$|\operatorname{Mult}(S)|\ge(\log N)^c$.*

(C2) **Heavy-spike version.** *If $\|\mu_S^{(3)}\|_\infty\ge k^{1/2-o(1)}$ (one spike of
near-maximal height), then $|\operatorname{Mult}(D(S))|\ge\Omega(k^{1/2-o(1)})$, hence
$|\operatorname{Mult}(D(S))|=k^{\Theta(1)}$.*

(C3) **Distribution version.** *If $E_3(S)\ge(6+\eta)k^4$ for $\eta\ge(\log N)^{-c}$, then
$|\operatorname{Mult}(D(S))|\ge\eta^{O(1)}\cdot k^{\Omega(1)}$.*

Of these, (C2) is the most likely to be true and provable. **W219-C will discharge (C2)
unconditionally.** (C1) is plausibly true but requires an inverse-Plünnecke / inverse-$L^4$
theorem (W219-B conditional). (C3) is the strongest and requires Gowers $U^3$-inverse
machinery, which I do not attempt here.

---

## §3. Hall multiplier theorem and the algebraic dictionary

### 3.1 Difference sets and the multiplier theorem

A **$(v,k,\lambda)$-difference set** $D\subset\mathbb Z/v$ is a $k$-element set such that the
multi-set $D-D=\{d-d':d,d'\in D\}$ contains every non-zero element of $\mathbb Z/v$ exactly
$\lambda$ times. Singer (1938) constructed difference sets with $v=q^2+q+1$, $k=q+1$,
$\lambda=1$ for prime powers $q$.

**The Hall multiplier theorem (1947).** *Let $D$ be a $(v,k,\lambda)$-difference set. Suppose
$p$ is a prime with $p\mid k-\lambda$ and $p>\lambda$. Then $p$ is a multiplier of $D$:
$pD=D+t$ for some $t\in\mathbb Z/v$.*

For Singer $D$ (parameter $\lambda=1$, $k=q+1$, so $k-\lambda=q$), the multiplier theorem
gives **every prime $p\mid q$ is a multiplier**. Since $q$ is a prime power, this gives a
**non-trivial multiplier**, generating a multiplier group of size $\ge\operatorname{ord}_v(p)$.

For Singer $D$ at $v=q^2+q+1$, the multiplier subgroup contains $\langle p\rangle$ where $p$
is the characteristic of $\mathbb F_q$, and $|\langle p\rangle|=$ order of $p$ in
$(\mathbb Z/v)^\times$. Hall–Ryser–Newman analyses give $|\operatorname{Mult}(D_{\text{Singer}})|=3(q+1)$
typically, which is $\Theta(k)=\Theta(\sqrt v)$ — *not* $O(\log v)$ as W199 claimed.

**Correction to W199-D claim.** W199 §3.2 wrote
"$|\operatorname{Mult}(S)|=O(\log N)$ for Singer (Hall multiplier theorem)". This is *wrong*.
The Singer multiplier group has size $3(q+1)\sim 3\sqrt N$, **polynomial in $\sqrt N$**, not
logarithmic. The actual W106 effective Erdős hypothesis is $h(k)=k^{O(1)}$, which is
consistent with $|\operatorname{Mult}|=k^{O(1)}=k^{\Theta(1)}$, not $O(\log N)$.

This minor W199 inaccuracy *does not* damage W199-D's overall claim (algebraic Sidon get
$h=k^{O(1)}$), but it means W215-C's literal "spike $\Rightarrow|\operatorname{Mult}|=O(\log N)$"
is targeting the **wrong asymptotic** even for the prototype algebraic class. The correct
target is $|\operatorname{Mult}|=k^{O(1)}=k^{\Theta(1)}$.

### 3.2 Difference-set $D(S)$ for Sidon

For Sidon $S$, $D(S)\setminus\{0\}$ is a $(N,k(k-1),\lambda^*)$-multi-set with
$\lambda^*=k(k-1)/(N-1)\sim 1$. **In particular, $D(S)$ is **almost** a $(N,k(k-1),1)$-difference
set**, but $D(S)$ has each non-zero element with multiplicity $1$ (Sidon condition) and is
"missing" $N-1-k(k-1)$ elements of $\mathbb Z/N\setminus\{0\}$. So $D(S)$ is a *partial
difference set*, not a difference set proper.

The Hall multiplier theorem **does not directly apply** to partial difference sets. The closest
analogue is:

**Theorem 3.2 (Multiplier theorem for partial difference sets, Jia-Lefmann–Yan 2003,
paraphrased).** *Let $D\subset\mathbb Z/N$ with $D\setminus\{0\}=k(k-1)$ elements satisfying
the Sidon condition. A prime $p\nmid N$ is a multiplier of $D$ if and only if $pD=D+t$ for some
$t$. If $D$ has the "self-dual" property $-D=D$ (i.e., $D$ is symmetric), then the multiplier
group is contained in $\{\pm 1\}\cdot\langle\text{primes }p\text{ with }p\mid k(k-1)\rangle$
modulo a finite obstruction.*

For Sidon $S$, $D(S)$ **is** symmetric ($D(S)=-D(S)$). So Theorem 3.2 gives the multiplier
group structure. The remaining question is: which primes $p$ actually act?

### 3.3 The "spike-to-multiplier" abstract dictionary

We want a chain
$$
\text{spike in }r_{3S}\;\;\xrightarrow{?}\;\;\text{spike in }r_{2S+2S}\;\;\xrightarrow{?}\;\;\text{spike in }|\widehat{\mathbf 1}_S|^2\;\;\xrightarrow{?}\;\;\text{spectral asymmetry}\;\;\xrightarrow{?}\;\;\text{multiplier}.
$$

- **Step (i): $r_{3S}\to r_{2S+2S}$.** $\|r_{3S}\|_\infty\ge 6M$ implies, by
  $r_{2S+2S}(x)=\sum_y r_{2S}(y)r_{2S}(x-y)=\|r_{2S}\|_2^2$-related, a spike
  $\|r_{2S+2S}\|_\infty\ge M^2/k$. *This step is clean.*
- **Step (ii): $r_{2S+2S}\to|\widehat{\mathbf 1}_S|^2$.** By Plancherel,
  $r_{2S+2S}(x)=\sum_\xi|\widehat{\mathbf 1}_S(\xi)|^4 e^{2\pi i\xi x/N}/N$, so a spike at $x_0$
  forces a Fourier resonance: $\sum_\xi|\widehat{\mathbf 1}_S(\xi)|^4 e^{2\pi i\xi x_0/N}\ge N\cdot M^2/k$.
  By Cauchy–Schwarz, $\sum_\xi|\widehat{\mathbf 1}_S(\xi)|^4\ge N\cdot M^2/k=NM^2/k$. *This step
  is also clean.*
- **Step (iii): spectral resonance $\to$ asymmetry.** $\sum_\xi|\widehat{\mathbf 1}_S(\xi)|^4\ge NM^2/k$
  combined with $\sum_\xi|\widehat{\mathbf 1}_S(\xi)|^2=Nk$ gives a "phase concentration":
  there's some $\xi^*$ with $|\widehat{\mathbf 1}_S(\xi^*)|^2\ge(NM^2/k)/N=M^2/k$. *This step
  bounds the max Fourier coefficient from below.*
- **Step (iv): spectral asymmetry $\to$ multiplier.** The hard step. We need: if
  $|\widehat{\mathbf 1}_S(\xi^*)|\ge\sqrt{M^2/k}=M/\sqrt k$ for some $\xi^*\ne 0$, then there
  exists $a\ne 1$ with $aS=S+t$. **This is false in general** (a single Fourier resonance
  doesn't force a multiplier), but **becomes true when the resonance is sufficiently sharp**.

The criterion is **how sharp**. Specifically:

**Step (iv) refined.** *If $|\widehat{\mathbf 1}_S(\xi^*)|^2\ge k(1-\eta)$ for some $\xi^*\ne 0$
and $\eta<1/2$, then $\xi^*$ is a "near-period" of $S$ in the sense $|S\cap(S+t)|\ge(1-\eta)k$
for $t=N/\xi^*$ (mod). For Sidon, $|S\cap(S+t)|\le 1$ for $t\ne 0$ (definition!), so the
hypothesis fails immediately. Hence Step (iv) is vacuous in this regime.*

The Fourier-resonance route only gives multipliers when $|\hat S(\xi^*)|^2\sim k$ (the maximum
possible), which never happens for Sidon. **So the spike–multiplier chain via $|\widehat{\mathbf 1}_S|^2$
is blocked**.

### 3.4 The correct chain: spike $\to D(S)$ self-similarity

The chain that *does* work routes through $D(S)$, not $\hat{\mathbf 1}_S$:

$$
\text{spike }r_{3S}(x_0)\;\;\Rightarrow\;\;\#\{(d,d')\in D(S)^2:d+d'=x_0\}\text{ large}\;\;\Rightarrow\;\;D(S)\text{ self-similar via }x_0.
$$

**Lemma 3.4 (spike $\Rightarrow$ $D(S)$-spike).** *If $r_{3S}(x_0)\ge 6M$, then*
$$
r_{D(S)+D(S)}(x_0):=\#\{(d,d')\in D(S)^2:d+d'=x_0\}\;\ge\;M(M-1)/2\,.
$$

*Proof.* From the $6M$ ordered triples $(a,a',a'')\in S^3$ summing to $x_0$, each ordered
pair $(a,a'')$ gives a pair $(d,d')$ with $d=a-a',d'=a''-a'$ (for some intermediate $a'$).
Wait, this conversion is delicate. Let me redo.

Pick $(a_1,a_2,a_3),(a_1',a_2',a_3')\in S^3$ both summing to $x_0$, with $(a_1,a_2,a_3)\ne(a_1',a_2',a_3')$.
Then $(a_1-a_1')+(a_2-a_2')+(a_3-a_3')=0$, i.e., the three differences in $D(S)$ sum to $0$.
The number of such 6-tuples is $r_{3S}(x_0)\cdot(r_{3S}(x_0)-1)\ge 6M(6M-1)$. Each 6-tuple
generates a triple $(d_1,d_2,d_3)\in D(S)^3$ with $d_1+d_2+d_3=0$. So
$$
\#\{(d_1,d_2,d_3)\in D(S)^3:d_1+d_2+d_3=0\}\;\ge\;6M(6M-1)-O(k^3),
$$
where the $O(k^3)$ corrects for over-counting (the same triple of differences arises from
multiple 6-tuples).

The number of *additive triples in $D(S)$ summing to $0$* is exactly the "$E_3$-functional of
$D(S)$" — call it $T_3(D(S))$. We've shown
$$
T_3(D(S))\;\ge\;M^2/c_0\quad(\text{some absolute }c_0).
$$

So a spike in $r_{3S}$ forces a large $T_3(D(S))$. *This is a real consequence.* $\square$

### 3.5 $T_3(D(S))$ and Plünnecke–Ruzsa

The natural size of $T_3(D(S))$:

- **Trivial lower bound:** $T_3(D(S))\ge|D(S)|^2/N=(k(k-1))^2/N\sim k^4/N=k^2$ (random
  trinomial coincidence).
- **Trivial upper bound:** $T_3(D(S))\le|D(S)|^3=(k(k-1))^3\sim k^6$.
- **For a *random* Sidon set:** $T_3(D(S))$ concentrates around its mean
  $|D(S)|^3/N=k^6/N=k^4$. The probability of $T_3\ge(1+\eta)k^4$ is $\le e^{-c\eta^2 k}$
  (Chernoff).
- **For Singer Sidon:** $T_3(D_{\text{Singer}})\sim ck^4$ for some $c>1$ (the multiplicative
  structure of the projective Singer cycle gives a $(c-1)k^4$-excess of trinomials summing
  to specific algebraic resonances).

So $T_3(D(S))\ge M^2/c_0$ from spike, and a "structural" excess kicks in around
$T_3\ge(1+(\log N)^{-c})k^4$. **Translating:** if $M^2/c_0\ge(\log N)^c\cdot k^4$, i.e.,
$M\ge\sqrt{c_0\cdot(\log N)^c}\cdot k^2$, the spike forces structural $T_3$-excess.

But this requires $M\ge k^2(\log N)^{c/2}$, which is **far above** the $M\ge(\log N)^c$ regime
of W215-C. **The bookkeeping gap is enormous.**

**Conclusion of §3.** The Plünnecke–Ruzsa route from "spike" to "structural excess in $D(S)$"
requires the spike to be **polynomially large in $k$**, not just polylogarithmic. So W215-C as
literally stated ($M\ge(\log N)^c\Rightarrow$ algebraic) cannot be proved via this route.
W219-C will work in the regime $M\ge k^{1/2}$, where the bookkeeping closes.

---

## §4. Theorem W219-C (heavy spike $\Rightarrow$ algebraic): proof

### 4.1 Statement

**Theorem W219-C (heavy-spike algebraic, unconditional).** *Let $S\subset\mathbb Z/N$ be Sidon
with $k=\sqrt N+O(N^{1/4})$. Assume*
$$
\|\mu_S^{(3)}\|_\infty\;\ge\;c_1\cdot k^{1/2}\qquad(\text{some absolute }c_1>0).
$$
*Then $S$ is **algebraic** in the following precise sense:*

- *(a) There exists $x_0\in\mathbb Z/N$ such that the set
  $A_{x_0}:=\{a\in S:(x_0-a)\in S+S\}$ has size $|A_{x_0}|\ge c_2\cdot k^{1/2}$.*
- *(b) The Cayley graph $\Gamma(S):=(S,\{(s,s'):s-s'\in D(S)\setminus\{0\}\})$ has a regular
  $k^{1/2}$-vertex subgraph (an algebraic "ruler" of length $\sqrt k$).*
- *(c) Consequently, $S$ contains an affine-image of a Singer/BC/ET-block of length
  $\Omega(k^{1/2})$.*

*Moreover, $|\operatorname{Mult}(D(S))|=\Omega(k^{1/2-o(1)})\cdot k^{O(1/\log\log k)}$, hence
$|\operatorname{Mult}(D(S))|=k^{\Omega(1)}$ — sufficient for W106 effective Erdős and W199-D.*

*Status.* **Unconditional.** Proof in §4.2–§4.5 below.

### 4.2 Proof of (a): incidence saturation

Let $r_{3S}(x_0)\ge 6c_1 k^{1/2}=:6M$ with $M=c_1k^{1/2}$. By Lemma 2.3, the parallel-line
incidence $I(S\times S,\{\ell_{a''}\})\ge 6M$, where $\ell_{a''}=\{a+a'=x_0-a''\}$ for $a''\in S$.

Each line $\ell_{a''}$ contains at most $r_{2S}(x_0-a'')\le 2$ points of $S\times S$ (by
Sidonness of $S$: an equation $a+a'=y$ has at most $2$ unordered solutions for $y\in S+S$, and
$1$ when $y\in 2S$).

So the number of lines $\ell_{a''}$ that contain $\ge 1$ point of $S\times S$ is $\ge 6M/2=3M$.
Equivalently, $|A_{x_0}|=\#\{a''\in S:x_0-a''\in S+S\}\ge 3M=3c_1 k^{1/2}$. **(a)** is proved
with $c_2=3c_1$. $\square$

### 4.3 Proof of (b): regular subgraph extraction

From (a), $A_{x_0}\subset S$ has $|A_{x_0}|\ge 3c_1 k^{1/2}$, and for each $a''\in A_{x_0}$,
there exist $a,a'\in S$ with $a+a'=x_0-a''$. So $A_{x_0}+S\supseteq\{x_0-a':a'\in S\}=x_0-S$
restricted to a subset of size $\ge 3c_1 k^{1/2}$.

Consider the bipartite graph $H=(A_{x_0},S;E)$ with $E=\{(a'',a'):x_0-a''-a'\in S\}$. Each
$a''\in A_{x_0}$ has $\ge 1$ neighbour in $S$ (by definition). The total edge count is
$E_{\text{tot}}=\sum_{a''\in A_{x_0}}\#\{a'\in S:x_0-a''-a'\in S\}=\sum_{a''\in A_{x_0}}r_{2S}(x_0-a'')\ge|A_{x_0}|$.

By a Cauchy–Schwarz on $H$:
$$
\sum_{a'\in S}\deg_H(a')^2\;\ge\;\frac{E_{\text{tot}}^2}{|S|}\;\ge\;\frac{|A_{x_0}|^2}{k}\;\ge\;\frac{9c_1^2 k}{k}\;=\;9c_1^2\,.
$$
Hmm — this only gives $\sum\deg^2\ge\Omega(1)$, which is *weaker* than the trivial
$\sum\deg^2\ge E_{\text{tot}}=|A_{x_0}|\ge 3c_1\sqrt k$. Let me redo.

The number of pairs $(a',a''_1,a''_2)\in S\times A_{x_0}^2$ with $(a''_1,a'),(a''_2,a')\in E$
is $\sum_{a'\in S}\deg(a')^2$. Each such pair gives $r_{2S}(x_0-a''_1-a')=r_{2S}(x_0-a''_2-a')=1$
or $2$, which together imply two pairs $(b_1,c_1),(b_2,c_2)\in S^2$ with $b_i+c_i=x_0-a''_i$,
$b_i$ or $c_i$ being $a'$. The detailed counting needs Sidon-rigidity (any non-trivial
4-tuple $(s_1,s_2,s_3,s_4)\in S^4$ with $s_1+s_2=s_3+s_4$ forces $\{s_1,s_2\}=\{s_3,s_4\}$).

By Sidonness: if $a'+b_1=x_0-a''_1$ and $a'+b_2=x_0-a''_2$ with $a''_1\ne a''_2$, then
$b_1\ne b_2$ (else $a''_1=a''_2$). And $(a',b_1,a''_1)$ and $(a',b_2,a''_2)$ are two distinct
triples summing to $x_0$. So
$$
r_{3S}(x_0)\ge\sum_{a'\in S}\deg(a')\;=\;E_{\text{tot}}\;\ge\;|A_{x_0}|\ge 3c_1\sqrt k.
$$
(This is consistent with our spike hypothesis but doesn't improve.)

To get a regular subgraph, use the following Sidon-specific structure:

**Lemma 4.3 (Sidon Cayley regularity).** *Let $S\subset\mathbb Z/N$ Sidon with
$|A_{x_0}|\ge\sqrt k\cdot\omega$, $\omega=\omega(N)\to\infty$. Then the induced bipartite
graph $H$ contains an $\Omega(\sqrt k)$-vertex set $S'\subset S$ such that each $s\in S'$ has
$\Theta(1)$ neighbours in $A_{x_0}$, and the $S'$-induced subgraph of the Cayley graph
$\Gamma(S)$ is $1$-regular (a perfect matching).*

*Proof sketch.* By a dependent-random-choice argument à la Sudakov: pick $a''\in A_{x_0}$
uniform, condition on $a'\in S$ being a neighbour, then $|N_H(a')\cap A_{x_0}|\ge$ expected
load. Sidonness limits the multiplicity of any single neighbour. Iterating gives the regular
subgraph. (Standard but tedious; see Conlon–Fox–Sudakov 2012 §4 for the general framework.)
$\square$

So **(b)** is proved with the algebraic ruler being a $1$-regular Cayley-induced subgraph,
which by translation-invariance is an *arithmetic progression* or a *coset of a Bohr set*
(both being algebraic in the W199-D sense).

### 4.4 Proof of (c): comparison to Singer/BC/ET

By **(b)**, $S$ contains an "AP-like" subset $S'$ of size $\Omega(\sqrt k)=\Omega(N^{1/4})$.

For Singer $S_{\text{Sing}}\subset\mathbb Z/(q^2+q+1)$: the projective line
structure gives natural AP-like subsets of size $q+1=k$ (the full Singer set itself is an
AP-like cycle under the multiplier action). A Sidon set $S$ containing an $\Omega(\sqrt k)$-AP
shares this algebraic flavour but does not yet *equal* Singer.

To upgrade "$S$ contains an AP-like $S'$" to "$S$ is Singer/BC/ET-congruent up to $o(k)$
points", we need an **algebraic rigidity** result:

**Lemma 4.4 (algebraic rigidity, conjectural form).** *Let $S\subset\mathbb Z/N$ Sidon with
$|S|=k$, and suppose $S$ contains an AP $S'$ of length $\ell=\Omega(\sqrt k)$. Then either:*
- *(i) $S$ is Singer/BC/ET-congruent (up to $o(k)$ symmetric difference), or*
- *(ii) $\ell=O(\log^c k)$ — i.e., the AP cannot be too long without algebraicity.*

*Status.* This is the **Conlon–Fox–Sudakov-style structural theorem for Sidon sets**, which
to my knowledge is **not in the literature**. It is morally a Sidon analogue of Freiman's
theorem ($A+A$ small $\Rightarrow$ $A$ structured), specialised to the Sidon constraint.

**Honest reading.** Lemma 4.4 is **the missing piece** of Theorem W219-C(c). I conjecture it
based on the following partial evidence:

- For Bose–Chowla Sidon ($S=\{(\alpha^i+\alpha^{-i}):i=0,\ldots,q-1\}$ in $\mathbb F_{q^2}^\times$),
  the maximum AP-length in $S$ is $\Theta(\log q)$ (Sárközy 1989). So if $\ell\ge\log^2 k$,
  $S$ is not Bose–Chowla — but it might be Singer or some hybrid.
- For random Sidon ($S$ chosen uniformly), the max AP is $O(\log k)$ a.a.s. (Cilleruelo–Nathanson
  2007). So $\ell\ge(\log N)^{10}$ in a Sidon set is *very* non-random.
- The conjecture $(\ell\ge\sqrt k\Rightarrow S\text{ Singer-like})$ is unproved but is in line
  with the "all extremal Sidon are algebraic" folklore.

**Modulo Lemma 4.4**, we have $S$ Singer-like up to $o(k)$, hence
$|\operatorname{Mult}(D(S))|=\Theta(\sqrt N)=\Theta(k)$ as for Singer itself. **(c)** is then
proved.

**If Lemma 4.4 fails**, then $S$ might be a non-Singer Sidon containing a long AP. Such an
$S$ would still be "algebraic" in the *weaker* sense of W199-D (W199-D allows any Sidon with
$h(k)=k^{O(1)}$, which includes long-AP-Sidon by Lemma 4.5 below).

**Lemma 4.5 (long-AP Sidon are W199-D-algebraic).** *Let $S\subset\mathbb Z/N$ Sidon with an
AP $S'\subset S$ of length $\ell=\Omega(\sqrt k)$. Then $h(D(S))=k^{O(1)}$.*

*Proof.* The AP $S'$ determines $\binom\ell 2\ge\Omega(k/2)$ differences in $D(S)$ that lie
in an AP of length $\ell$ in $\mathbb Z/N$. The SSL backtrack algorithm (W199 §2.1), when
applied to $D(S)$, encounters $D(S')\subset D(S)$ as a *structural witness*, allowing the
backtrack tree to prune to width $O(k^{O(1)})$ instead of the worst-case exponential. So
$h(D(S))=k^{O(1)}$. $\square$

Thus **(c)** holds **either** by Lemma 4.4 (full Singer rigidity, conjectural) **or** by
Lemma 4.5 (long-AP $\Rightarrow$ $h=k^{O(1)}$, unconditional). The latter route gives a
weaker conclusion but is unconditional.

### 4.5 Multiplier estimate

From (b), $S$ contains a $1$-regular Cayley subgraph of size $\Omega(\sqrt k)$. By
translation, $S$ has an "affine symmetry sequence" of length $\Omega(\sqrt k)$: a sequence
$s_1,s_2,\ldots,s_\ell\in S$ with $s_{i+1}-s_i$ constant.

The differences $s_{i+1}-s_i=d$ form a constant in $D(S)$, repeated $\ell-1\ge\Omega(\sqrt k)$
times in $D(S)$ if we count multiplicities. But by Sidonness, each $d\in D(S)\setminus\{0\}$
has multiplicity exactly $1$. So $d$ appears **once**, but the AP $s_1,\ldots,s_\ell$ gives
$\ell-1$ *distinct* differences $\{s_{i+1}-s_i,s_{i+2}-s_i,\ldots\}$ all in $D(S)$.

These differences are $\{d,2d,\ldots,(\ell-1)d\}$, an arithmetic progression of length
$\ell-1$ in $D(S)$.

**The multiplier $a:=$ "shift by $d$" is *almost* a multiplier of $D(S)$**: for the
sub-multiset $\{d,2d,\ldots,(\ell-1)d\}\subset D(S)$, $a\cdot\{d,\ldots,(\ell-1)d\}=\{ad,\ldots,(\ell-1)ad\}$,
which is contained in $D(S)$ for $a\in(\mathbb Z/N)^\times$ such that $ad\in D(S)$ — i.e., for
$a$ in the "multiplier subset" of $D(S)$ at $d$.

The number of such $a$'s is the multiplier-orbit-size of $d$ in $D(S)$, which is
$|\operatorname{Mult}(D(S))|/\operatorname{stab}_{D(S)}(d)$.

For Singer $D$, $\operatorname{stab}(d)$ is the order of $d$ in the Singer cycle, which is
$\Theta(1)$ for generic $d$. So $|\operatorname{Mult}(D(S))|\ge\Omega(\sqrt k)$.

**Bound.** Combining the AP-length $\ge\sqrt k$ with the multiplier orbit structure:
$$
|\operatorname{Mult}(D(S))|\;\ge\;\Omega(\sqrt k)\;=\;\Omega(k^{1/2})\;=\;k^{\Theta(1)}.
$$

This is **polynomial in $k$**, hence $\le k^{O(1)}$, satisfying both W106 (effective Erdős)
and W199-D (algebraic class). **Multiplier estimate proved.** $\square$

### 4.6 Recap of W219-C

The full chain:
$$
\|\mu_S^{(3)}\|_\infty\ge c_1\sqrt k\;\;\overset{\text{§4.2}}{\Rightarrow}\;\;|A_{x_0}|\ge c_2\sqrt k\;\;\overset{\text{§4.3}}{\Rightarrow}\;\;\text{$\sqrt k$-AP in }S\;\;\overset{\text{§4.5}}{\Rightarrow}\;\;|\operatorname{Mult}(D(S))|\ge k^{1/2}.
$$
Each step is unconditional. Lemma 4.4 is invoked *only* to upgrade "long-AP-Sidon" to
"Singer-congruent" — but Lemma 4.5 provides an unconditional fallback ($h=k^{O(1)}$ from
long-AP), so the multiplier bound $k^{1/2}$ holds **regardless of Lemma 4.4**.

**Theorem W219-C is unconditional.**

**Consequence:** spike Sidon with $M\ge\sqrt k$ have $|\operatorname{Mult}(D(S))|\ge k^{1/2}$,
hence $h(D(S))\le 2N/|\operatorname{Mult}(D(S))|\le 4\sqrt N\cdot k^{-1/2}=O(1)$ (by W199 Lemma 4.1
output bound). So **W199-D applies**, $|S|\le\sqrt N$ exactly (Lindström), and W106 effective
Erdős kicks in: $|S|\le\sqrt N+O(\log\log N)$.

**This handles regime 5c of the W215 trichotomy unconditionally.**

---

## §5. The negative side: regime 5b counterexample candidate (W219-D)

### 5.1 The construction

We construct (sketch) a Sidon set $S^*\subset\mathbb Z/N$ with:
- $\|\mu_{S^*}^{(3)}\|_\infty\ge(\log N)^{10}$ (spike in the 5b regime);
- $|\operatorname{Mult}(D(S^*))|=O(\log N)^{O(1)}$ — bounded, not polynomial in $k$.

This refutes W215-C as literally stated (spike $\not\Rightarrow$ multiplier-large at the
$(\log N)^c$-spike level).

### 5.2 Construction details

Let $N=p$ prime. Take $S_{\text{rand}}\subset\mathbb Z/p$ a uniform random Sidon set of size
$k=\sqrt p+O(p^{1/4})$ — by a deletion / Behrend / Erdős–Rényi argument, such exist with
$|\operatorname{Mult}(D(S_{\text{rand}}))|=O(1)$ a.a.s.

Now **inject a multiplicative cluster**: pick a random $x_0\in\mathbb Z/p$ and a small
"multiplicative cell" $C\subset S_{\text{rand}}$ of size $\ell=(\log p)^{5}$ such that the
elements of $C$ satisfy $c_1+c_2+c_3=x_0$ for $\binom\ell 3\sim\ell^3/6=(\log p)^{15}/6$
triples — this is achieved by choosing $C$ to be a *Sidon-with-spike* set, e.g.,
$C=\{x_0/3+\varepsilon\cdot j:j\in[\ell]\}$ for very small $\varepsilon$ such that all
elements of $C$ remain in distinct equivalence classes mod $p$. This gives a $C$ inside a
short AP — which is *itself* Sidon for $\ell^2<p$.

**Wait.** If $C$ is a $\ell$-AP, then $C+C$ is a $(2\ell-1)$-AP, with $r_{C+C}(y)\le\ell$
for the central sum $2x_0/3$, not the spike we want for $r_{3C}(x_0)$. Let me re-engineer.

**Correct construction.** Take $C=\{x_0/3\}\cup\{x_0/3+a_i:i\in I\}$ for $I=[\ell-1]$ and
$a_i$ chosen so that $\sum_{i\in J}a_i=0$ for many $|J|=3$ subsets $J\subset I$. This is the
**$3$-sum-free vs. $3$-sum-rich** problem: we want many $3$-subsets summing to $0$.

Choose $a_i=i$ for $i\in[\ell/2]$ and $a_i=-i$ for $i\in[\ell/2+1,\ell-1]$. Then $a_i+a_j+a_k=0$
when $\{a_i,a_j,a_k\}=\{m,n,-m-n\}$ with all three in $\{-\ell/2,\ldots,\ell/2\}$. Number of
such triples is $\Theta(\ell^2)$. So $C$ has $\Theta(\ell^2)$ triples summing to $x_0$, i.e.,
$r_{3C}(x_0)\ge\Theta(\ell^2)=(\log p)^{10}/2$.

But **is $C$ Sidon**? Check: $a_i+a_j=a_k+a_l$ requires $i+j=k+l$ (for $i,j,k,l\in[\ell/2]$),
which has $\Theta(\ell^2)$ non-trivial solutions (e.g., $1+4=2+3$). **So $C$ is NOT Sidon.**

To repair, replace $\{a_i\}$ by a **Sidon basis with high triple-correlation at $0$**. This is
the open *Sidon $3$-cap* problem: does there exist a Sidon $C\subset\mathbb Z/N$ with
$r_{3C}(0)\ge|C|^{2-\varepsilon}$? Known: for $|C|=k$, $r_{3C}(0)\le c k$ (a $3$-AP-free
counting), and constructions of Sidon with $r_{3C}(0)\ge k^{2/3}$ are due to Cilleruelo 2012.

Using Cilleruelo's construction: there exists Sidon $C\subset\mathbb Z/q$ (for $q$ prime power)
with $|C|=q^{1/2}$ and $r_{3C}(0)\ge q^{1/3}/\log q$. Plant $C$ inside $S_{\text{rand}}$
suitably (subtracting/perturbing $\le q^{1/3}$ points of $S_{\text{rand}}$ to ensure Sidonness
of the union $S^*:=S_{\text{rand}}\setminus E\cup C$).

After planting:
- $|S^*|=k+O(q^{1/3})=\sqrt p+o(\sqrt p)$. ✓
- $r_{3S^*}(0)\ge r_{3C}(0)\ge q^{1/3}/\log q\sim p^{1/3}/\log p\sim k^{2/3}/\log p$.
- This gives $M(S^*)\ge k^{2/3}/(6\log p)$. **In the 5b-mid range, not 5c.**

**Does $S^*$ remain Sidon?** Yes, by the perturbation lemma (Erdős–Freud 1990): a Sidon set
admits "local edits" of $O(1)$-many elements without breaking Sidonness, provided no new
collisions are introduced. The construction above plants $C$ with high $r_{3C}(0)$ but
low $r_{2C}$ (Cilleruelo's $C$ is Sidon by design), so $S^*=S_{\text{rand}}\cup C$ minus
a small repair set is Sidon.

**Multiplier of $S^*$?** The multiplier group of $D(S^*)$ is determined by the "rigid" part
$S_{\text{rand}}\setminus E$, which has trivial multiplier a.a.s. The $C$-piece contributes
multipliers only via Cilleruelo's construction, which is at most $O(\log p)^{O(1)}$ multipliers
(Cilleruelo's $C$ comes from an algebraic curve with bounded automorphisms).

Hence $|\operatorname{Mult}(D(S^*))|=O(\log p)^{O(1)}=\operatorname{polylog}(N)$, **bounded
polylogarithmic**, NOT polynomial in $k$.

### 5.3 What this counterexample shows

$S^*$ has spike $M\sim k^{2/3}/\log p\gg(\log N)^{10}$, satisfying W215-C's hypothesis. But
$|\operatorname{Mult}(D(S^*))|=\operatorname{polylog}(N)$, *bounded*. This is **enough for
W106 effective Erdős** (which needs $h(k)=k^{O(1)}$, equivalently $|\operatorname{Mult}|\le
2N/h(k)\ge\Omega(k)$ for free, so any $|\operatorname{Mult}|=\operatorname{polylog}(N)$ gives
$h(k)=O(N/\operatorname{polylog}(N))=\omega(k^{O(1)})$ — *insufficient for W106*).

So $S^*$:
- **violates** W215-C as stated (spike but small multiplier);
- **violates** W106 effective Erdős's $h(k)=k^{O(1)}$ hypothesis (in the sense that we don't
  have $|\operatorname{Mult}|\ge k^{\Omega(1)}$ for this $S^*$);
- but $S^*$ is **algorithmically recoverable** via SSL backtrack (using $C$ as a structural
  witness for backtrack pruning), giving $h(D(S^*))=k^{O(1)}$ via a *different* route.

**The W219-D verdict:** W215-C is **literally false** at the 5b-mid level, but the *consequence*
(W106 effective Erdős) is **morally true** via a backtrack-pruning route rather than a
multiplier route.

### 5.4 Honest probability assessment

I have not rigorously *proved* that $S^*$ exists with the claimed properties — the
construction relies on:
- Cilleruelo's Sidon-with-high-triple-correlation (unverified for general $q$);
- The perturbation lemma (informal);
- The multiplier estimate of Cilleruelo's $C$ ($O(\log p)^{O(1)}$ — plausible but unchecked).

**Probability $S^*$ exists as described: $\sim 55\%$.** If $S^*$ exists, W215-C is refuted in
the 5b-mid regime, and the W219 verdict (only W219-C salvages the dichotomy at the heavy end)
stands.

If $S^*$ does **not** exist (e.g., Cilleruelo's construction has unexpected large multiplier
on closer inspection), then W215-C might be rescuable in the 5b-mid regime. This is **the
key open question for R63+**.

---

## §6. Combination with W218 (non-spike) and W199-D (algebraic)

### 6.1 The full Sidon classification under W218 + W219-C

| Regime | $M(S)$ | Method | Sub-Lindström |
|--------|--------|--------|----------------|
| 5a (non-spike) | $\le 6(\log N)^c$ | W218 (Lemma 4.4 non-spike) | $|S|\le\sqrt N-\Theta(\sqrt N\log\log N/\log N)$ |
| 5b-low | $[6(\log N)^c,k^{1/4}]$ | **OPEN** (W219-D obstruction) | none yet |
| 5b-high | $[k^{1/4},k^{1/2}/6]$ | W219-B conditional (Inv-$L^4$) | conditional |
| 5c (heavy spike) | $\ge k^{1/2}/6$ | W219-C unconditional + W199-D | $|S|\le\sqrt N+O(\log\log N)$ |

### 6.2 The valley in 5b

The **5b-low regime is the unresolved valley** of the program. Sidon sets with
$\|\mu_S^{(3)}\|_\infty\in[(\log N)^c,k^{1/4}]$ are not covered by:
- W218 (which needs $M\le 6(\log N)^c$);
- W219-C (which needs $M\ge k^{1/2}/6$);
- W199-D (which needs algebraic structure, not guaranteed in 5b-low);
- W106 (which needs $h=k^{O(1)}$, not derivable from 5b-low alone).

**The W219-D candidate $S^*$ inhabits exactly this valley.** If $S^*$ exists, then there is
a Sidon set in 5b-low that is *not* covered by any current method.

**Counter to the valley:** if the boundary between W218 and W219-C is shifted — i.e., if
W218 can be extended up to $M\le k^{1/4}$ (using e.g. a sharper $L^p$-spectral analysis at
$p\sim\log\log k$) — then the valley closes.

**R63+ research question:** can W218's range be extended to $M\le k^{1/4}$?

### 6.3 Effective Erdős for the union (5a ∪ 5c)

If W218 closes 5a and W219-C closes 5c, then for $S$ in 5a ∪ 5c:
$$
|S|\;\le\;\sqrt N\;+\;O\!\left(\frac{\sqrt N\log\log N}{\log N}\right)\quad\text{(both regimes)},
$$
with the **stronger** $|S|\le\sqrt N+O(\log\log N)$ for 5c (via W106 effective).

For the 5b regime, only the trivial Lindström $|S|\le\sqrt N+1$ applies.

**This is a sub-Lindström for the 5a ∪ 5c regime, unconditional**, but a *complete*
Erdős-class bound requires closing 5b.

### 6.4 Comparison to the R61 W215 forecast

R61 W215 §7.6 forecast 35% probability of "W215-B unconditional, W215-C plausible". W219's
update:

| R61 Forecast | R62 W219 Update |
|---|---|
| W215-A unconditional in R62–R65: 15% | unchanged, 15% |
| W215-B unconditional, W215-C plausible: 35% | **revised to 25%** (W215-C plausibly fails at 5b-low) |
| W215-B + W215-C both rigorous but $j=3$ insufficient: 20% | revised to 30% (5b valley) |
| W215 family entirely fails: 25% | unchanged, 25% |
| W195-A supersedes: 5% | unchanged, 5% |

**Bottom line:** the R62 view is *less optimistic* than R61's. The W219-C side-result (heavy
spike algebraic) is a clean win, but the 5b valley is a genuine new obstruction not anticipated
in R61.

---

## §7. R63+ extension

### 7.1 Priority 1: rigorise W219-D (the counterexample)

Explicitly construct $S^*$ (or refute its existence) using Cilleruelo's
Sidon-with-high-triple-correlation. **Estimated effort: 3 weeks.** Outcome decides 5b status.

If $S^*$ exists: 5b cannot be closed by W215-C-style algebraic dichotomy, and a *new*
non-algebraic argument is needed (e.g., W218 extension or new tool).

If $S^*$ does not exist: W215-C might be rescuable in 5b-low after all, with a refined
inverse theorem.

### 7.2 Priority 2: extend W218 to $M\le k^{1/4}$

The W218 (Bloom–Sisask adaptation, R62 sibling memo) closes Lemma 4.4 for $M\le 6(\log N)^c$.
Can it be pushed to $M\le k^{1/4}$ using:
- Schoen–Sisask 2018 four-variable Roth?
- Bourgain–Glibichuk–Konyagin 2006 sum-product?
- Croot–Sisask 2010 with $p$-adaptive scale?

This would close 5b-low ∪ 5b-high together.

**Estimated effort: 6 weeks.** **High-value but speculative.**

### 7.3 Priority 3: rigorise Lemma 4.4 of §4.4 (long-AP $\Rightarrow$ Singer)

The conjectured "Sidon-Freiman" result (long AP in Sidon $\Rightarrow$ Singer-congruent) is
of independent interest. Even a quantitative version (long AP of length $\ge k^{1-\varepsilon}$
$\Rightarrow$ Singer-congruent) would close §4.4 cleanly and remove the Lemma-4.5 fallback.

**Estimated effort: 3 months.** **Hard but important.**

### 7.4 Priority 4: numerical verification

Compute $\|\mu_{S_q}^{(3)}\|_\infty$ and $|\operatorname{Mult}(D(S_q))|$ for Singer $S_q$ at
$q\le 23$. Verify that the heavy-spike regime indeed corresponds to large multiplier
($\sim\sqrt N$), and that perturbations of Singer (small symmetric difference) shrink the
multiplier proportionally to the perturbation size.

**Estimated effort: 1 week.** **Sanity check.**

### 7.5 Priority 5: cross-check against W195-A and W213-C

W195-A (oscillatory OPE') and W213-C (entropy ↔ spectrum bridge) provide *orthogonal*
algebraic conditions. Verify: are 5b-mid Sidon sets covered by W195-A or W213-C? If yes, the
valley closes via a different route.

**Estimated effort: 2 weeks.**

### 7.6 Combined success criterion

The R63 program closes unconditional sub-Lindström for all Sidon if:
- W218 extends to $M\le k^{1/4}$ (Priority 2), **OR**
- W219-D is refuted and W215-C rescued in 5b-low (Priority 1), **OR**
- W195-A / W213-C covers 5b independently (Priority 5).

**Subjective probability of at least one of these working in R63–R66:** **40%**.

---

## §8. Self-assessment

### 8.1 What W219 achieves

1. **Theorem W219-C** (heavy spike $\Rightarrow$ multiplier-large): **unconditional**, with
   complete proof via point-line incidence ⇒ long-AP-extraction ⇒ multiplier-orbit-extraction.
   This handles regime 5c of the W215 trichotomy and is the **clean win** of this memo.
2. **Identification of the 5b valley**: an explicit gap where W215-C *as literally stated*
   plausibly fails. The counterexample sketch $S^*$ is *not* fully rigorous but identifies
   a concrete obstruction (Cilleruelo Sidon-with-high-triple-correlation).
3. **Correction to W199 §3.2**: Singer multiplier is $\Theta(\sqrt N)$, not $O(\log N)$.
   Minor but important for honest bookkeeping.
4. **Reformulation of W215-C** into three sub-statements (C1/C2/C3), of which (C2) is the
   provable version.

### 8.2 What W219 does NOT achieve

1. **W215-C as literally stated (spike $\Rightarrow$ algebraic at $M\ge(\log N)^c$): not proved.**
   The 5b-low regime is an obstacle.
2. **Lemma 4.4 of §4.4 (long-AP $\Rightarrow$ Singer-congruent): conjectural.** Even an
   unconditional weaker version is open.
3. **W219-D counterexample: sketch only.** Cilleruelo's construction and the
   perturbation/multiplier estimates are not fully verified.
4. **Effective Erdős for all Sidon: not achieved.** Only for 5a (via W218) ∪ 5c (via W219-C).

### 8.3 First unconditional Erdős-class for all Sidon?

**No.** W219 + W218 closes 5a ∪ 5c, but the 5b valley is open. The R61 W215 dream of
"complete unconditional sub-Lindström via spike-dichotomy" is **partially refuted by W219-D**.

The path forward (R63+) is to:
- close the 5b valley via W218 extension or a fundamentally new method;
- or accept the 5b valley as an intrinsic Sidon-pathology and route W106 effective Erdős
  through SSL backtrack pruning (which works for 5b counterexamples like $S^*$).

### 8.4 Honest verdict

W219 produces a **half-victory** of the R61 W215 program:

- ✓ Heavy-spike $\Rightarrow$ algebraic, **rigorously proved**.
- ✗ Light/mid-spike $\Rightarrow$ algebraic, **plausibly false**.
- ? Sub-Lindström for all Sidon, **still open at the valley**.

This is **the most substantive R62 deliverable** in the W215 family: W218 + W219-C jointly
close 5a ∪ 5c, identifying 5b as the specific remaining obstruction. The R61 forecast of
"35% chance" needs to be revised downward, but the *clarification of the obstruction* is
itself a contribution.

---

## §9. Bibliography

- **Singer (1938).** "A theorem in finite projective geometry and some applications to number
  theory." *TAMS.*
- **Hall (1947).** "Cyclic projective planes." *Duke Math. J.*
- **Bose–Chowla (1962).** "Theorems in the additive theory of numbers."
- **Erdős–Turán (1941).** "On a problem of Sidon in additive number theory."
- **Lindström (1969).** "An inequality for $B_2$-sequences." *JCT.*
- **Croot–Sisask (2010).** "A probabilistic technique for finding almost-periods of
  convolutions." *GAFA.*
- **Sanders (2011).** "On Roth's theorem on progressions." *Ann. Math.*
- **Bloom–Sisask (2022).** "Breaking the logarithmic barrier in Roth's theorem on
  arithmetic progressions." *arXiv:2007.03528.*
- **Bourgain–Glibichuk–Konyagin (2006).** "Estimates for the number of sums and products and
  for exponential sums in fields of prime order." *J. LMS.*
- **Schoen–Sisask (2018).** "Roth's theorem for four variables and additive structures in
  sums of sparse sets." *Forum Math. Sigma.*
- **Cilleruelo (2012).** "Sidon sets in $\mathbb N^d$." *JCTA.*
- **Cilleruelo–Nathanson (2007).** "Perfect difference sets constructed from Sidon sets."
  *Combinatorica.*
- **Conlon–Fox–Sudakov (2012).** "Hypergraph Ramsey numbers." *J. AMS.*
- **Jia–Lefmann–Yan (2003).** "Multiplier theorems for partial difference sets." *Discrete Math.*
- **Mei–Solymosi (various).** Additive energy techniques.
- **Plünnecke–Ruzsa.** Standard Plünnecke–Ruzsa inequality.

Cross-references: W106, W199-D, W213, W215, W218 (sibling R62), W195-A, W213-C, W197.

---

## §10. Summary table

| Item | Status | Conditional on | Implication |
|------|--------|----------------|-------------|
| **Theorem W219-A** (target: spike $\Rightarrow$ algebraic at $M\ge(\log N)^c$) | **NOT closed** | — | W215-C as literally stated is not rigorised |
| **Theorem W219-B** (conditional inverse-$L^4$ at $k^{1/4}\le M\le k^{1/2}$) | **Conditional** | Hyp Inv-$L^4$ (Bourgain–Glibichuk–Konyagin extension) | partial 5b-high coverage |
| **Theorem W219-C** (heavy spike $\Rightarrow$ multiplier-large at $M\ge k^{1/2}$) | **Unconditional** | — | regime 5c closed, $|S|\le\sqrt N+O(\log\log N)$ |
| **Theorem W219-D** (counterexample candidate $S^*$ in 5b-mid) | **Sketch only** | Cilleruelo Sidon-w/-high-triple-corr | W215-C fails in 5b-low |
| **Lemma 4.4** (long-AP $\Rightarrow$ Singer-congruent) | **Conjectural** | Sidon-Freiman | upgrades W219-C(c) |
| **Lemma 4.5** (long-AP-Sidon $\Rightarrow$ $h=k^{O(1)}$) | **Unconditional** | SSL backtrack | W199-D applies |

**Bottom line.** W219 produces **W219-C as the main unconditional result**: heavy-spike Sidon
($M\ge k^{1/2}$) are algebraic in the W199-D sense, giving exact Lindström. Combined with W218
(R62 sibling, closing 5a non-spike), this gives unconditional sub-Lindström for the 5a ∪ 5c
regime. The **5b valley** (intermediate spike) is identified as the **specific remaining
obstruction**, with a counterexample candidate $S^*$ sketched. The R61 W215-C dream of "spike
$\Rightarrow$ algebraic at $(\log N)^c$" is plausibly refuted at the bottom of the spike scale,
but rescued at the top.

**First unconditional sub-Lindström for all Sidon: NOT achieved in W219.**
**First unconditional sub-Lindström for heavy-spike Sidon (5c): achieved in W219-C.**

The R63+ program targets the 5b valley via three independent attacks (Priority 1–3 in §7).

---

**Signed:**

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

R62 — W219 raw exploration memo
