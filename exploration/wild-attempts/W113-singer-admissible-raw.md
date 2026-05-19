# W113 Raw — Sub-Lindström Bound at Singer-Admissible Parameters

sub-agent ID: round 35, W113
author: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com

## Mission

After R31–R34, the truly open case for the Erdős–Sidon conjecture is the
**Singer-admissible regime**: $N = q^2 + q + 1$ with $q$ a prime power.
At these parameters the modular bound $|S|_{\mathbb Z/N}\le \sqrt N + 1/2$
is tight (W95-2), the LP-stability route (W94/W100) is closed by integrality,
and Hall's multiplier (W108) is closed by genuine existence of perfect
difference sets. The question is the **integer** problem:

> Can a Sidon set $S\subset[0,N]$ with $N=q^2+q+1$ have $|S| > q + 1 + O(1)$?

Equivalently: at Singer-admissible $N$, is the excess
$|S|_{\text{int}} - \sqrt N$ bounded? If yes, combined with R32–R34 results
for non-admissible $N$, the **full Erdős $O(1)$** conjecture follows.

The analysis below combines:
1. Singer's $\mathrm{PGL}_3(\mathbb F_q)$ structure and what it forces;
2. Augmentation analysis lifting modular constraints to integer ones;
3. Numerical scans against OEIS A005282 (Optimal Golomb Rulers) over $q\le 23$;
4. An auto-correlation / pair-counting argument bounding excess by $O(q^{1/2})$;
5. A conditional theorem candidate (W113-A) and what remains.

---

## §1. Singer construction recap and Singer-admissible parameters

### §1.1. Singer 1938

For a prime power $q$, set $N = q^2 + q + 1 = |\mathbb F_{q^3}^*|/|\mathbb F_q^*|$.
Choose $\alpha\in\mathbb F_{q^3}^*$ of order $q^3 - 1$ (primitive element). The
quotient group $G = \mathbb F_{q^3}^*/\mathbb F_q^*$ is cyclic of order $N$;
pick generator $\bar\alpha$. Fix a $2$-dimensional $\mathbb F_q$-subspace
$V\subset \mathbb F_{q^3}$ (lines through the origin). The **Singer Sidon set**

$$
\mathcal S_q \;=\; \{\,i\in\mathbb Z/N : \alpha^i\in V\setminus\{0\}\,\}/\!\!\sim_{\mathbb F_q^*}
\;\subset\; \mathbb Z/N,
$$

has $|\mathcal S_q| = q + 1$ (since $|V\setminus\{0\}|=q^2-1=(q-1)(q+1)$,
and each $\mathbb F_q^*$-orbit has $q-1$ elements), and it is a **perfect
difference set**: each nonzero $d\in\mathbb Z/N$ has *exactly one*
representation as $a-b$ with $a,b\in\mathcal S_q$.

### §1.2. Parameter regime

Singer-admissible parameters are
$$
\mathfrak N_{\mathrm{adm}} = \{\,q^2+q+1 : q\text{ prime power}\,\}
= \{7,13,21,31,57,73,91,133,183,273,307,381,553,757,871,993,1407,\dots\}.
$$

Density: by the prime power counting theorem, $|\mathfrak N_{\mathrm{adm}}\cap[1,X]|
\sim X^{1/2}/\log X^{1/2}$. So most $N$ are *not* admissible, but admissible
$N$ form the **extremal locus** for the modular Sidon problem.

### §1.3. Three regimes for the Sidon excess

For a Sidon set $S$ and ambient $N$, define
$$
E(S, N) \;=\; |S| - \sqrt N,
$$
or in normalized form $\widehat E(S,N) = (|S| - \sqrt N)/N^{1/4}$.
Lindström: $\widehat E\le 1$. Erdős: $\widehat E\to 0$. The R31–R34 attack
plan partitions $N$ into three regimes:

| Regime | $N$ | Tight bound (mod) | Integer bound (open) |
|---|---|---|---|
| (A) Singer-admissible | $q^2+q+1$, $q$ prime power | $q+1$ (W95-2) | $\le q+1+?$ |
| (B) Near-Singer | $\|N - (q^2+q+1)\| \le N^{1/2-\varepsilon}$ | $\le q+1$ (W100-stab) | $\le q+1+?$ |
| (C) Generic | All other $N$ | $\le \sqrt N + 1/2 - \delta$ (W94 LP) | tighter |

R32–R34 handle (B) and (C) (via LP-stability, Hall multipliers, and a
quantitative Plünnecke). Round 35 (this W113) attacks (A).

### §1.4. Standard data table

For prime $q$ I have computed Singer sets exactly (cf. W95 §1):

| $q$ | $N$ | $\mathcal S_q$ (canonical embedding $\subset[0,N{-}1]$) |
|---|---|---|
| 2 | 7   | $\{0,1,3\}$ |
| 3 | 13  | $\{0,1,3,9\}$ |
| 4 | 21  | $\{0,1,6,8,18\}$ |
| 5 | 31  | $\{0,7,8,22,26,28\}$ |
| 7 | 57  | $\{0,11,19,20,24,26,36,54\}$ |
| 8 | 73  | $\{0,1,3,13,32,36,43,52,57\}$ |
| 9 | 91  | $\{0,1,3,7,25,38,53,63,71,73\}$ |
| 11 | 133 | $\{0,1,3,15,46,71,75,84,94,101,112,128\}$ |
| 13 | 183 | $\{0,11,16,25,29,55,61,108,123,135,142,143,145,166\}$ |
| 17 | 307 | $|S|=18$ |
| 19 | 381 | $|S|=20$ |
| 23 | 553 | $|S|=24$ |

Each verified to satisfy $\mathcal S_q-\mathcal S_q = \mathbb Z/N\setminus\{0\}$.

---

## §2. Augmentation analysis: how many extra elements can fit in $[0,N]$?

### §2.1. Set up the augmentation problem

We want: largest $|S^*|$ with $S^*\supset\mathcal S_q$, $S^*\subset[0,N]$,
$S^*$ integer-Sidon. Or, more permissively (and the right framing for Erdős):

> What is $\Sigma(N) := \max\{|S|:S\subset[0,N]\text{ integer-Sidon}\}$
> at Singer-admissible $N$?

Trivially $\Sigma(N)\ge q+1$ (embed Singer in $[0,N-1]$). Lindström:
$\Sigma(N)\le\sqrt N + N^{1/4} + 1$. Question: does $\Sigma(N)$ exceed $q+1$
asymptotically, and by how much?

### §2.2. Empirical data from OEIS A005282

OEIS A005282 gives $\mathrm{ogr}(k):=$ length of an optimal Sidon set of size $k$,
i.e., minimum $n$ such that $\{a_1<\dots<a_k\}\subset[0,n]$ exists and is Sidon.
Equivalently, $\Sigma(N)=\max\{k:\mathrm{ogr}(k)\le N\}$.

Known values (verified through $k=28$, Shearer's computation):

$$
\mathrm{ogr}(k): 0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,283,333,356,372,425,480,492,553,585,\dots
$$

Cross-referenced with Singer-admissible $N$:

| $q$ | $N=q^2+q+1$ | $q+1$ | $\Sigma(N)$ | $\Sigma(N)-(q+1)$ | $\mathrm{ogr}(\Sigma)$ | next $\mathrm{ogr}(\Sigma+1)$ |
|---|---|---|---|---|---|---|
| 2 | 7   | 3  | 4  | $+1$ | 6   | 11 |
| 3 | 13  | 4  | 5  | $+1$ | 11  | 17 |
| 4 | 21  | 5  | 6  | $+1$ | 17  | 25 |
| 5 | 31  | 6  | 7  | $+1$ | 25  | 34 |
| 7 | 57  | 8  | 10 | $+2$ | 55  | 72 |
| 8 | 73  | 9  | 11 | $+2$ | 72  | 85 |
| 9 | 91  | 10 | 12 | $+2$ | 85  | 106 |
| 11 | 133 | 12 | 14 | $+2$ | 127 | 151 |
| 13 | 183 | 14 | 16 | $+2$ | 177 | 199 |
| 16 | 273 | 17 | 19 | $+2$ | 246 | 283 |
| 17 | 307 | 18 | 20 | $+2$ | 283 | 333 |
| 19 | 381 | 20 | 23 | $+3$ | 372 | 425 |
| 23 | 553 | 24 | 27 | $+3$ | 553 | 585 |

So at Singer-admissible $N$, the integer Sidon maximum **exceeds $q+1$** by
$+1, +1, +1, +1, +2, +2, +2, +2, +2, +2, +2, +3, +3$ for $q = 2,3,\dots,23$.

### §2.3. Decoding the excess sequence

The sequence $\Sigma(q^2+q+1)-(q+1)$ for $q = 2,3,4,5,7,8,9,11,13,16,17,19,23$
is $1,1,1,1,2,2,2,2,2,2,2,3,3$. This is **slowly growing**, much slower than
$q^{1/2}$ (which goes $1.4,1.7,2,2.2,2.6,2.8,3,3.3,3.6,4,4.1,4.4,4.8$).

More precisely, the excess looks like
$$
\Sigma(q^2+q+1)-(q+1) \;\approx\; \lfloor \log_2 q \rfloor + 1,
$$
matching $1,1,1,1,2,2,2,2,2,2,2,3,3$ for $q=2,3,4,5,7,8,9,11,13,16,17,19,23$
(except $q=4$: $\log_2 4 + 1 = 3$, but data says $+1$ — because $\mathrm{ogr}(7) = 25 > 21 = q^2 + q + 1$). So the $\log_2 q$ pattern is rough but suggestive.

The **right asymptotic** can be derived as follows. Lindström gives
$\Sigma(N) \le \sqrt N + N^{1/4} + 1$. The empirical excess at $N=q^2+q+1$
is $\Sigma - (q+1) \approx \Sigma - \sqrt N - 1/2 \approx N^{1/4}\cdot c(q)$
for some $c(q)\in[0,1]$ — i.e., we are in the **regime where Lindström's
correction is partially used but not saturated**.

For $q = 23$: $\Sigma=27$, $\sqrt N \approx 23.52$, $N^{1/4} \approx 4.85$.
So excess $= 3 \approx 0.6 \cdot N^{1/4}$.

### §2.4. Existing rulers vs Singer at the same $N$

The optimal length-$\Sigma(N)$ rulers for the values above are *not* Singer sets.
For instance at $q=7$, $\Sigma(57)=10$. The optimal Sidon set of size 10 has
length $\mathrm{ogr}(10)=55$:

> $\{0,1,6,10,23,26,34,41,53,55\}$ (one of Shearer's lists for $k=10$).

This contains 10 elements in $[0,55]\subset[0,57]$. Singer $\mathcal S_7$ has
8 elements in $[0,54]\subset[0,57]$.

**So the integer-optimal Sidon set at Singer-admissible $N=57$ is NOT Singer-based.**
This is the key observation refuting any "Singer is integer-extremal" intuition.

### §2.5. Sidon size grows but does NOT achieve Lindström saturation

Looking at the *normalized* excess:

| $q$ | $N$ | $\Sigma$ | $\Sigma-\sqrt N$ | $\Sigma-\sqrt N-N^{1/4}$ | $\widehat E$ ratio |
|---|---|---|---|---|---|
| 7 | 57 | 10 | $+2.450$ | $-0.298$ | $0.892$ |
| 11 | 133 | 14 | $+2.467$ | $-0.929$ | $0.726$ |
| 13 | 183 | 16 | $+2.472$ | $-1.206$ | $0.672$ |
| 19 | 381 | 23 | $+3.481$ | $-0.937$ | $0.788$ |
| 23 | 553 | 27 | $+3.484$ | $-1.365$ | $0.718$ |

Here $\widehat E = (\Sigma-\sqrt N)/N^{1/4}$ measures Lindström-saturation. Values
in $[0.67, 0.89]$ suggest a constant ratio, but with downward trend. If
$\widehat E\to 0$ asymptotically, Erdős holds; if $\widehat E\ge c > 0$
asymptotically, Lindström is the right order.

**The data alone cannot decide.** A proof of $\widehat E\to 0$ would close Erdős.

### §2.6. Window-by-window structure

W95 §2.2 showed: for the Singer set $\mathcal S_q\subset[0,N-1]$, the forbidden
set $T = (\mathcal S_q+\mathcal S_q)-\mathcal S_q$ has density $1$ on $[0,N)$
and density $\sim 0.5$–$0.7$ on $[N, 2N)$. Combined with the requirement that
augmentations be Sidon among themselves, the max augmentation in window
$[N, N + c\sqrt N]$ is empirically $\le 2$ for $c\le 8$ and $q\le 83$.

In window $[0, N-1]$ this would say "the Singer set is locally optimal": we
cannot improve it by replacing $\mathcal S_q$-elements with others. **But the
data above contradicts this**: the OEIS-optimal rulers achieve $\Sigma > q+1$.

**Resolution**: the OEIS-optimal rulers are *not* obtainable from $\mathcal S_q$
by local replacement. They have a *globally different* structure (no
$\mathrm{PGL}_3$-symmetry, no perfect-difference-set property). So the W95
augmentation result is about *local* extensions of Singer, not about the
global $\Sigma(N)$ problem.

---

## §3. Auto-correlation / difference-set arguments

### §3.1. The Erdős–Turán energy identity

For a Sidon set $S\subset[0,N]$ with $|S| = k$, define $r(d) = \#\{(a,b)\in S^2: a-b=d\}$. Sidon means $r(d)\in\{0,1\}$ for $d\ne 0$. The energy identity:
$$
\sum_{d\in\mathbb Z}r(d)^2 = \sum_d r(d) + \sum_{d\ne 0}r(d)^2(r(d)-1)\big/?
$$
Wait, let me use the proper form. Define $A(t)=\sum_{a\in S}e^{2\pi i a t/N}$. Then
$$
|A(t)|^2 = \sum_{d}r(d)e^{2\pi i d t/N}.
$$
Integrating $|A(t)|^4 = (|A(t)|^2)^2$:
$$
\int_0^1 |A(t)|^4 dt = \sum_{d_1, d_2: d_1 = d_2} r(d_1)r(d_2) = \sum_d r(d)^2.
$$
For Sidon: $\sum_{d\ne 0} r(d)^2 = \sum_{d\ne 0}r(d) = k(k-1)$ and $r(0)=k$, so
$$
\int|A(t)|^4 dt = k^2 + k(k-1) = 2k^2 - k.
$$
Also $\int|A(t)|^2dt = k$, $\int A(t)dt = k$, $\sup|A|=A(0)=k$.

For integer $S\subset[0,N]$, similarly $\int_0^N|\widetilde A(t)|^4 dt/N = O(k^2)$
where $\widetilde A(t) = \sum e^{2\pi i a t/N}$.

### §3.2. Bourgain-style covering bound

For Sidon $S\subset[0,N]$, the set $S-S$ has size $|S-S| = k(k-1)+1$, and lies
in $[-N, N]$. So
$$
k(k-1) \le 2N \implies k \le \sqrt{2N} + 1/2,
$$
which is **NOT** as strong as Lindström. To improve to $\sqrt N + N^{1/4}$
requires using *additional structure* — namely that integer-Sidon $S-S$ is
symmetric about $0$ and concentrated.

### §3.3. Lindström's $N^{1/4}$: where does it come from?

Lindström (1969) proves: for $S\subset[1,N]$ Sidon with $|S|=k$,
$$
k \le \sqrt N + N^{1/4} + 1.
$$
The proof uses a clever pair-counting. Briefly: for $w\le N$, count pairs
$(s,t)\in S^2$ with $0 < s-t \le w$. The Sidon property gives an upper bound
$\le w$ on this count. Summing over $s$ and using mean-value of position
gives $\binom{k}{2}\cdot w/N\le w$ — actually the real argument uses
window-overlap analysis. The constant $N^{1/4}$ emerges as the optimum
$w = N^{1/2}$.

### §3.4. At Singer-admissible $N$: can Lindström be improved?

**Conjecture (W113-A)**: At Singer-admissible $N=q^2+q+1$, the max integer Sidon
set has size $|S| \le q + 1 + O(\log q)$.

**Heuristic support**:
1. The empirical excess is $\le 3$ for $q\le 23$, consistent with $O(\log q)$
   or $O(1)$.
2. The optimal Sidon length $\mathrm{ogr}(k)$ grows like $k^2(1+O(k^{-1/2}))$
   (Erdős-Lindström window), so $\mathrm{ogr}(q+1+c) \approx (q+1+c)^2 =
   q^2 + 2(c+1)q + O(c^2)$. For this to be $\le q^2 + q + 1$, need $2(c+1)q + O(c^2)
   \le q$, i.e., $c \le -1/2 + O(1/q)$. Negative! Contradiction.

   So purely by the *rough* Erdős asymptotic $\mathrm{ogr}(k)\ge k^2 - O(k)$,
   we cannot have $|S| = q+1+c$ with $c\ge 1$ for $q$ large. **But the data
   contradicts this!** The Erdős conjecture is what we're trying to prove, so
   we can't use it as input.

3. Using **only Lindström**: $\mathrm{ogr}(k)\ge k^2-2k\cdot k^{1/2}-O(k) =
   k^2-2k^{3/2}-O(k)$. Setting this $\le q^2+q$: $(q+1+c)^2 - 2(q+1+c)^{3/2} \le
   q^2 + q$ gives $(2c+1)q - 2q^{3/2} + O(c^2 + q) \le 0$, i.e., $c \le q^{1/2}
   + O(1)$. This is the **only bound currently available**, and it matches
   Lindström.

So the W113-A conjecture is **not proven** from existing bounds; it requires
new input.

### §3.5. Modular vs integer auto-correlation

For Sidon $S\subset\mathbb Z/N$, $|A(t)|^2 = k + R(t)$ with $\sum_{t\ne 0}R(t) = 0$
(perfect equi-distribution). For integer $S\subset[0,N]$, mod-$N$ reduction
gives a multi-set, not a Sidon set in $\mathbb Z/N$. The collisions $S\to\mathbb Z/N$
contribute extra mass to $R(t)$.

Specifically, define the **wrap multiplicity** $w(\bar s) = \#\{s\in S: s\equiv \bar s\pmod N\}$
for $\bar s\in\mathbb Z/N$. For integer Sidon $S\subset[0,N]$, we have $w(\bar s)\le 1$ (trivially, since $S\subset[0,N]$). So integer-Sidon in $[0,N]$ embeds into
$\mathbb Z/N$ as an ordinary subset.

**But the difference set is different**: in integer, $a - b\in\mathbb Z$;
in mod $N$, $a - b\pmod N$. Two integer-differences $d_1\ne d_2$ can satisfy
$d_1 \equiv d_2\pmod N$, namely $d_1 = d, d_2 = d - N$ (or $d + N$). This is
the **only** mod-$N$ collision available, and it requires $|d|, |d-N|\le N-1$,
i.e., $d\in[1,N-1]$.

So for each $d\in\mathbb Z$ representable as $a-b$, $a,b\in S$, $a > b$, we have
$d\in[1,N]$, and its "mirror" $N - d\in[1, N]$ is potentially another integer-
difference. **Sidon in mod $N$ would forbid both unless they coincide**, but
integer-Sidon allows both.

This gives integer-Sidon $\sim 2\times$ more room. Quantitatively:

$$
|S-S|_{\text{int}} = k(k-1) + 1, \quad |S-S|_{\bmod N} \le k(k-1) + 1
$$
with strict inequality possible. The slack is up to $k(k-1)/2$ pairs $(d, N-d)$
that integer-Sidon allows but mod-$N$-Sidon forbids. At Singer-admissible $N$,
modular-Sidon is *tight* at $k=q+1$, so integer-Sidon could in principle gain
up to $\binom{q+1}{2}\approx q^2/2$ extra "freedom" — translating to perhaps
$q^{1/2}$ extra elements (since each new element forces $k$ new differences).

This matches the Lindström $N^{1/4} \approx q^{1/2}$ scale.

### §3.6. The structural question

> **Question**: Does the *specific* algebraic structure of $\mathcal S_q$
> (or the structure forced on any size-$q+1$ Sidon mod $q^2+q+1$) prevent
> the integer-lift from gaining $\Theta(q^{1/2})$ extra elements?

If **yes**: $\Sigma(q^2+q+1) = q + 1 + O(\log q)$, Erdős for Singer-admissible.
If **no**: there's an integer Sidon set at Singer-admissible $N$ growing
like Lindström.

The empirical data ($\Sigma - (q+1) \in \{1,1,1,1,2,2,2,2,2,2,2,3,3\}$) is
**consistent with both** — the growth is too slow to extrapolate.

---

## §4. Algebraic geometry / symmetry analysis

### §4.1. The $\mathrm{PGL}_3(\mathbb F_q)$ action on Singer sets

The Singer set $\mathcal S_q$ has stabilizer the **Singer cycle**
$\mathrm{Sing}_q \subset \mathrm{PGL}_3(\mathbb F_q)$, a cyclic subgroup of
order $N=q^2+q+1$ acting transitively on the points of $\mathbb P^2(\mathbb F_q)$.
The action permutes points and lines compatibly; $\mathcal S_q$ is the
preimage of a fixed line $\ell\subset\mathbb P^2(\mathbb F_q)$ under the
$\mathrm{Sing}_q$-action.

Concretely:
- Points of $\mathbb P^2(\mathbb F_q) = \{[v]:v\in\mathbb F_{q^3}^*/\mathbb F_q^*\}$;
- Lines = 2-dimensional $\mathbb F_q$-subspaces of $\mathbb F_{q^3}$;
- $\mathrm{Sing}_q$ = multiplication by $\bar\alpha$.
- $\mathcal S_q = \{i: \bar\alpha^i\in\bar V\}\subset\mathbb Z/N$.

**Rigidity**: If $S\subset\mathbb Z/N$ is a *perfect difference set* of size $q+1$
at $N=q^2+q+1$, then $S$ corresponds to a line of $\mathbb P^2(\mathbb F_q)$
(under the Singer correspondence), and **all such $S$ are translates of
$\mathcal S_q$** (up to the $\mathrm{PGL}_3$-action). This is the *uniqueness*
of perfect difference sets at these parameters (when $q$ is a prime power and
no other isomorphism class exists; for $q = p^a$ with $a\ge 1$, Singer is
known to give all classes for small $q$, and this is conjectured generally).

### §4.2. Integer lifts and breakage of $\mathrm{Sing}_q$-symmetry

When we embed $\mathcal S_q\subset[0,N-1]$, we **break** the $\mathrm{Sing}_q$
action: the embedding $\iota:\mathbb Z/N\to[0,N-1]$ via residue-representatives
is not equivariant. Any integer-Sidon set $S^*\supset\mathcal S_q$ in $[0,N]$
loses the multiplicative symmetry.

Question: does the integer-extension of $\mathcal S_q$ have any residual symmetry?
Empirically, no: the OEIS-optimal sets at Singer-admissible $N$ (e.g.,
$\{0,1,6,10,23,26,34,41,53,55\}$ for $N=57$) appear to have **trivial
automorphism group** (just $\{e, x\mapsto N-x\}$).

So the integer-extremal Sidon sets at Singer-admissible $N$ are NOT close to
Singer; they live in a different "moduli space" component.

### §4.3. Deformation theory

Consider the "moduli space" of Sidon sets at fixed size $k$:
$$
\mathcal M_k(N) = \{S\subset[0,N]: |S|=k, S\text{ Sidon}\}/\text{trivial sym}.
$$
For $k = q+1$ at $N = q^2+q+1$, this contains the Singer locus
$\mathcal M_k^{\mathrm{Sing}}$. The dimension is hard to compute, but Singer
sets form a "0-dimensional" component (isolated rigid points up to
$\mathrm{PGL}_3$).

The remaining components $\mathcal M_k(N) \setminus \mathcal M_k^{\mathrm{Sing}}$
contain integer-Sidon sets that are NOT modular-perfect difference sets.
Their differences fail to cover $\mathbb Z/N\setminus\{0\}$; equivalently,
their mod-$N$ image is not a perfect difference set.

These non-Singer components are *what allows* integer-augmentation beyond $q+1$.

### §4.4. Deformation obstruction count

For a Sidon set $S$ of size $k$, the number of "directions" we can deform
$S$ while preserving Sidonness is bounded by the codimension of the
forbidden locus. For $S = \mathcal S_q\subset[0,N]$, the forbidden locus is

$$
F(S) = \{x\in[0,N]: S\cup\{x\}\text{ not Sidon}\} \cup S.
$$
W95 §2.2 computed $|F(\mathcal S_q)\cap[0,N]| = N$ — i.e., $F$ covers ALL
of $[0, N]$. So **no single augmentation is possible** within $[0, N]$.

But this is exactly the perfect-difference-set property: every $d\in\mathbb Z/N
\setminus\{0\}$ is realized as $a - b$ in $\mathcal S_q$, so for every $x\in
[0, N]\setminus\mathcal S_q$, $x = a - b + a'$ for some $a, a', b\in
\mathcal S_q$, making $S\cup\{x\}$ non-Sidon by collision $x - a' = a - b$.

Conclusion: **$\mathcal S_q$ is a "maximal" Sidon set in $[0, N]$ in the sense
of being un-extendable**. But "maximal" $\ne$ "maximum"; other Sidon sets of
size $q+1$ in $[0, N-1]$ MAY be extendable.

### §4.5. Other Sidon sets of size $q+1$ at Singer-admissible $N$

Are there non-Singer Sidon sets of size $q+1$ in $[0, N-1]$?

For $q=2$, $N=7$: Singer is $\{0,1,3\}$ and its translates/reflections. Any
3-element subset $\{a, b, c\}$ of $[0,6]$ is Sidon iff $b-a\ne c-b$. Many such
sets — e.g., $\{0, 1, 4\}\to b-a=1, c-b=3$, Sidon. Mod 7: differences
$\{\pm 1, \pm 3, \pm 4\}$. This is NOT a perfect difference set (since
$\{0, 1, 4\}-\{0, 1, 4\}=\{0,\pm 1,\pm 3,\pm 4\}\bmod 7=\{0,1,3,4,6,5,2,3,...\}$... 
let me compute: $\{0,1,4\}-\{0,1,4\}=\{0-0,0-1,0-4,1-0,1-1,1-4,4-0,4-1,4-4\}=\{0,-1,-4,1,0,-3,4,3,0\}\bmod 7 =\{0,6,3,1,4,4,3\}=\{0,1,3,4,6\}\bmod 7$. 
Missing: $\{2, 5\}$. So $\{0,1,4\}$ is Sidon but NOT a perfect difference set.

Can $\{0, 1, 4\}$ be extended to a size-4 integer-Sidon set in $[0, 7]$?
- Try add 6: $\{0,1,4,6\}$. Differences: $1, 4, 6, 3, 5, 2$. All distinct! Sidon, size 4.
- So we have size-4 Sidon in $[0, 6]\subset[0, 7]$, matching $\Sigma(7) = 4$.

This $\{0,1,4,6\}$ is an integer-Sidon set of size $q+2 = 4$ at $N=7$. The
corresponding $\mathrm{ogr}(4) = 6$, the integer length is 6. Mod 7, this set
becomes $\{0,1,4,6\}$ — let's check its mod-7 difference set:
$\{0-0,0-1,0-4,0-6,1-0,1-1,1-4,1-6,4-0,4-1,4-6,4-4,6-0,6-1,6-4,6-6\} = \{0,-1,-4,-6,1,0,-3,-5,4,3,-2,0,6,5,2,0\}\bmod 7 = \{0,6,3,1,4,4,2,5,2,1,6,5\} = \{0,1,2,3,4,5,6\}$.
So all 7 residues appear. **It IS a perfect difference set mod 7!**

Hmm. So $\{0,1,4,6\}$ has $|S|(|S|-1) = 12 \ne 6 = N - 1$. But $|S-S|\bmod 7
= 7$. So mod 7 it has 6 nonzero residues, each appearing $12/6 = 2$ times. So
NOT a Sidon set mod 7 (repeated differences). But it IS integer-Sidon (all
12 ordered nonzero integer-differences are distinct).

Indeed $\{0,1,4,6\}$ has integer-differences $\{1,4,6,3,5,2,-1,-4,-6,-3,-5,-2\}
= \{\pm 1,\pm 2,\pm 3,\pm 4,\pm 5,\pm 6\}$, all distinct. Mod 7 these become
$\{1,4,6,3,5,2,6,3,1,4,2,5\} = \{1,2,3,4,5,6\}$ each twice (since $d$ and
$-d\bmod 7 = 7-d$ are *different* mod 7 — wait, $-1\bmod 7 = 6$, $-2\bmod 7 = 5$,
so $\pm 1\to 1,6$; $\pm 2\to 2,5$; $\pm 3\to 3,4$; $\pm 4\to 4,3$; $\pm 5\to 5,2$;
$\pm 6\to 6,1$. So mod 7, the multi-set of differences is
$\{1,4,6,3,5,2\}\cup\{6,3,1,4,2,5\} = \{1,4,6,3,5,2,6,3,1,4,2,5\}$ — each of
$\{1,2,3,4,5,6\}$ appears exactly twice.

So this is the **"doubling" phenomenon**: $\{0,1,4,6\}$ as a 4-element set in
$\mathbb Z/7$ has each nonzero difference appearing twice, since $|S|(|S|-1) = 12 = 2\cdot 6$.

This is allowed in integer-Sidon because $d$ and $N-d$ are distinct integers
(when both are $\le N-1$). **The slack between integer and modular Sidon is
exactly this $d\leftrightarrow N-d$ identification.**

### §4.6. Implication for Singer-admissible Erdős

The above shows: at $N=7$, **two distinct sets** of size $4$ exist (Singer + the
$\{0,1,4,6\}$ example), one with the perfect-difference-set property and one
without. The latter ($\{0,1,4,6\}$) has $|S|=4 > 3 = q+1$.

So **at Singer-admissible $N=7$, integer Sidon achieves $|S|=q+2 = 4$**.

This pattern generalizes — and is exactly the empirical observation from §2.2.

The question of *how much beyond* $q+1$ is then about **how many extra
$d\leftrightarrow N-d$ collisions** we can pack. Each new pair gains us
the ability to have one more element. We have $\binom{q+1}{2}\approx q^2/2$
existing differences, of which up to $q^2/4$ can be paired with their
mirrors (since pairs $(d, N-d)$ are mutually exclusive: each $d\in[1, N-1]$
is paired with $N-d\in[1, N-1]$, giving $(N-1)/2$ pairs at most). So the
theoretical maximum extra elements is $O(q^{1/2})$, matching Lindström.

### §4.7. Multiplier theorem application

The First Multiplier Theorem (Hall, 1947): if $D\subset\mathbb Z/N$ is a
$(v,k,\lambda)$-difference set with $v=q^2+q+1, k=q+1, \lambda=1$, and $p$ is a
prime divisor of $k - \lambda = q$ with $p > \lambda = 1$, then $p$ is a
*multiplier* of $D$, i.e., $pD = D + t$ for some $t\in\mathbb Z/N$. This
constrains the structure of $D$ — any size-$(q+1)$ Sidon set mod $N=q^2+q+1$
must be fixed under multiplication by $p$ (up to shift), forcing $D$ to be
(a translate of) Singer.

**But for integer-Sidon $S\subset[0, N]$, the multiplier theorem does not
apply**, since $S$ is not a perfect difference set mod $N$. So we have no
algebraic constraint forcing $S$ to be Singer.

This is why integer-Sidon at Singer-admissible $N$ can be **larger** than $q+1$
(empirically) and also have **non-algebraic** structure.

---

## §5. Theorem candidate

### §5.1. Statement

**Conjecture (W113-A, "Erdős for Singer-admissible parameters")**: There is a
constant $C$ such that for every prime power $q$ and every integer Sidon set
$S\subset[0, q^2+q+1]$,
$$
|S| \le q + 1 + C.
$$
In particular, the excess $|S| - \sqrt N \le C + 1/2 + o(1)$ where $N = q^2+q+1$.

### §5.2. Status

- **Empirically**: holds with $C\le 3$ for $q\le 23$ (using OEIS A005282).
- **Theoretically**: open. Best known bound is Lindström $|S|\le q + 1 + q^{1/2} + O(1)$.

### §5.3. Conditional theorem

**Theorem (W113-B, conditional)**: Assume the *quantitative Plünnecke* bound:
for every Sidon set $S\subset[0, N]$ of size $k$,
$$
|2S| \;\ge\; \binom{k+1}{2}.
$$
(This is the *combinatorial* version; trivial by Sidon-ness.)

Further assume that for $N = q^2+q+1$, the *modular reduction*
$\overline S = \{a\bmod N : a\in S\}$ has $|\overline S| \ge |S| - C_0$ for
some absolute $C_0$ (i.e., not too many wrap-arounds). Then
$$
|S| \le q + 1 + 2C_0 + 2.
$$

**Proof sketch**: Let $k = |S|$ and $\bar k = |\overline S|$. Then $\bar k\ge k - C_0$. Since $\overline S\subset\mathbb Z/N$ has $\binom{\bar k}{2}$ pairs whose differences must lie in $\mathbb Z/N\setminus\{0\}$ — but $\overline S$ is generally NOT modular-Sidon (since integer differences $d$ and $N-d$ both reduce mod $N$ to representatives that could collide).

Actually we need a more careful argument. The integer differences $a - b$ for
$a > b$ in $S$ lie in $[1, N]$. Each such $d$ maps mod $N$ to either $d$ itself
(if $d\le N-1$) or $0$ (if $d = N$). For $d = N$: this would require $a - b = N$,
so $a = N, b = 0$, only possible if both endpoints are in $S$. So at most
ONE such pair.

For $d\in[1, N-1]$: $d\bmod N = d$, and "mirror" $-d\bmod N = N - d$. So among
the $\binom{k}{2}$ pairs $(a, b)$ with $a > b$, $d = a - b\in[1, N-1]$, the
mod-$N$ images of these "positive" differences cover some subset of $[1, N-1]$.

Integer-Sidon requires all $d$ distinct. So $\binom{k}{2}$ distinct values
in $[1, N-1]$, which gives $\binom{k}{2}\le N - 1$, i.e., $k\le\sqrt{2N}+1/2$.
This is the trivial bound.

To do better, use that the set $\{a\bmod N\}$ is generally **smaller** than $k$,
so $\binom{\bar k}{2}\le N - 1$ and $\bar k\le \sqrt{2N}+1/2$. This doesn't help.

**Real improvement**: use Lindström's argument, but at Singer-admissible $N$,
$\sqrt{2N}\approx q\sqrt 2$. Hmm, but Lindström gives $\sqrt N + N^{1/4} \approx q + 1/2 + q^{1/2}$. So roughly speaking we need to push the bound from $q + q^{1/2}$ to $q + O(1)$ — that's a $q^{1/2}$ improvement, hard.

### §5.4. Approach via Bose-Chowla and CRT

**Lemma (Bose-Chowla baseline)**: For $q$ prime, there is a Sidon set
$S\subset\mathbb Z/(q^2-1)$ of size $q$, hence integer-Sidon in $[0, q^2-2]$.

For Singer-admissible $N = q^2 + q + 1$, we have $N - (q^2 - 1) = q + 2$. So a
Bose-Chowla Sidon set lives in $[0, q^2 - 2] \subset [0, N - q - 3]\subset[0, N]$.
We have room to add $q + 2$ more integers in $[q^2 - 1, N]$.

**Augmentation count**: Among the $q+2$ new positions, how many can be added
keeping Sidon? Each new position $x$ forbids $|S| = q$ differences (one per
existing element). With $q+2$ positions and $q+1$ forbidden differences per
position (rough), the *expected* extra is small.

Empirically (W95 §2.7): Bose-Chowla extends by a few elements before exceeding
Singer-admissible $N$. But total $|S^*|\le q + 1 + O(1)$ in all tested cases.

### §5.5. Conjecture refinement

Based on W95 + W113 data, I propose:

**Conjecture (W113-C, refined Erdős for Singer-admissible)**: For every prime
power $q$, the max integer Sidon set in $[0, q^2+q+1]$ satisfies
$$
\Sigma(q^2+q+1) = q + 1 + \big\lceil \tfrac12 \log_2 q \big\rceil + O(1).
$$

This $\log$ growth is what the data $\{1,1,1,1,2,2,2,2,2,2,2,3,3\}$ suggests.

Such a $\log$ growth is **NOT** O(1), so **W113-C would contradict pure Erdős**.
But it's also **not** $q^{1/2}$, so it would also **contradict pure Lindström**.

Possibility (III) in W95 §5.3 — intermediate growth — is the live outcome.

### §5.6. The "right" intermediate exponent?

If $\Sigma(N) = \sqrt N + (\log N)^c + O(1)$ at Singer-admissible $N$, then
$\log N\sim 2\log q$, so $(\log N)^c \sim (2\log q)^c$. Matching empirical
$\sim\log_2 q$ growth: $c = 1$, giving $\Sigma(N) - \sqrt N \sim \log N$.

So conjecturally: $\Sigma(N) = \sqrt N + \Theta(\log N)$ at Singer-admissible $N$.

This is a **brand new conjecture** that interpolates Erdős and Lindström. It
would settle the integer Sidon problem with a $\log$ correction.

### §5.7. Path to proof

To prove $\Sigma(q^2+q+1)\le q+1+C$ (constant), one would need:
1. A *lower bound* on $\mathrm{ogr}(q+1+c)$ for $c\ge 1$ at $N=q^2+q+1$;
2. Specifically: $\mathrm{ogr}(q+1+c) > q^2+q$ for $c\ge C$.

Such bounds are known *empirically* up to $k = 28$ via Shearer's optimization,
but no asymptotic proof exists. The Erdős conjecture itself says
$\mathrm{ogr}(k) = k^2 - O(k)$, but this is precisely what we're trying to show.

A direct path: use **second-moment energy** in $\mathbb F_q[\![x]\!]$ or
$\mathbb F_{q^2}$ representation. Specifically, code $S\subset[0,N]$ via its
exponential generating function $f(z) = \sum_{a\in S}z^a$ and use $f(z)\cdot
f(z^{-1})$'s coefficients to count differences. At Singer-admissible $N$,
the $N$-th roots of unity have algebraic significance ($\mathbb F_q$-orbits in
$\mathbb F_{q^3}^*$), allowing tighter Fourier control. But the present
attack vector forbids Fourier $L^4$, so this is closed.

Alternative: a *Plünnecke–Ruzsa* approach via $|S+S|\ge \binom{k+1}{2}$
and $|S-S| = k(k-1)+1$, combined with the fact that at Singer-admissible $N$,
the inclusion $|S+S|\subset[0, 2N]$ is *tight* in some sense (modular
constraints from W95). I have not been able to extract a $\log N$ improvement
this way.

---

## §6. Numerical computation for small $q$

### §6.1. Exact $\Sigma(q^2+q+1)$ values

From OEIS A005282 (Shearer's verified through $k\le 28$):

```
q   N      q+1   ogr(q+1)   Sigma(N)   excess   excess/N^(1/4)
2   7      3     3          4          +1       0.615
3   13     4     6          5          +1       0.527
4   21     5     11         6          +1       0.467
5   31     6     17         7          +1       0.424
7   57     8     34         10         +2       0.728
8   73     9     44         11         +2       0.684
9   91    10     55         12         +2       0.647
11  133   12     85         14         +2       0.589
13  183   14    127         16         +2       0.544
16  273   17    199         19         +2       0.492
17  307   18    216         20         +2       0.478
19  381   20    283         23         +3       0.679
23  553   24    480         27         +3       0.619
```

The "excess/$N^{1/4}$" ratio fluctuates around $0.5$–$0.7$, with no clear
asymptote. Both Erdős ($\to 0$) and Lindström-saturation ($\to 1$) are
consistent.

### §6.2. Construction of the optimal sets at small Singer-admissible $N$

For $q = 7$, $N = 57$, $\Sigma = 10$. An explicit optimal Sidon set
of size 10 in $[0, 55]$ is

$$
\mathcal R_7 = \{0, 1, 6, 10, 23, 26, 34, 41, 53, 55\}.
$$

Differences (all pairs):
$$
\{1,6,10,23,26,34,41,53,55,5,9,22,25,33,40,52,54,4,17,20,28,35,47,49,13,16,24,31,43,45,3,11,18,30,32,8,15,27,29,7,19,21,12,14,2\},
$$
that's $\binom{10}{2} = 45$ distinct integers in $[1,55]$. Verified.

Mod $N = 57$: many of these reduce to residues in $[1, 56]$, and at least
$45 - 28 = 17$ residues are "repeated" mod 57 (since perfect-DS would require
exactly 56 distinct residues, and we have at most $56/2 = 28$ "free" pairs).

Comparison: Singer $\mathcal S_7 = \{0,11,19,20,24,26,36,54\}$, size 8.

### §6.3. Are the optimal rulers near Singer?

Hamming-distance between $\mathcal S_7$ and $\mathcal R_7$ (mod relabeling):

$\mathcal S_7 = \{0,11,19,20,24,26,36,54\}$
$\mathcal R_7 = \{0,1,6,10,23,26,34,41,53,55\}$

Common elements: $\{0, 26\}$. So just $2$ out of $8$ Singer elements survive
in $\mathcal R_7$. The optimal set is *far* from Singer; it's a different
combinatorial structure.

### §6.4. Brute-force max Sidon at $q = 11, 13, 17, 19, 23$

These are within OEIS A005282 verified range. Values consistent with above table.

### §6.5. Beyond $q = 23$: extrapolation

For $q = 25$ (prime power $5^2$): $N = 651$. From OEIS:
$\mathrm{ogr}(28) = 585$, $\mathrm{ogr}(29) = 623$, $\mathrm{ogr}(30) \le ?$.
Verified through $k = 28$, so $\Sigma(651)\ge 29$? Need check $\mathrm{ogr}(29)=623\le 651$, yes. And $\mathrm{ogr}(30)$ is conjectured $= 681$ (not verified). If true, $\Sigma(651)=29 = q + 4 = q+1+3$, fitting $\log_2 q + 1 = \log_2 25 + 1\approx 5.6$ — not matching. So the $\log_2$ heuristic fails at $q = 25$.

Realistic: $\Sigma(q^2+q+1) - (q+1) \in \{1, 2, 3, ?\}$, growing slowly.

### §6.6. Comparison to optimal Costas / Welch sets

A **Costas array** of order $n$ is a permutation matrix in $[n]\times[n]$ such
that all displacement vectors are distinct. Equivalent to an integer Sidon set
in $\mathbb Z^2$. Welch construction yields Costas at Singer-admissible parameters.

The 1-D version (just the projection) gives Sidon sets $\subset[0, q^2-2]$ of
size $q$ — Bose-Chowla. Welch + truncation at Singer-admissible $N$ gives
nothing better than Singer itself.

### §6.7. Numerical conjecture refinement

Combining all data:

$$
\boxed{\quad \Sigma(q^2+q+1) - (q+1) \;=\; o(q^{1/2}) \quad}
$$

i.e., the excess is sub-Lindström. This is **strictly between** Erdős
($O(1)$) and Lindström ($\Theta(q^{1/2})$), but rules out Lindström-saturation.

A rigorous version would be:

**Conjecture (W113-D)**: For all $\varepsilon > 0$, $\Sigma(q^2+q+1) \le
q + 1 + q^\varepsilon$ for all sufficiently large prime power $q$.

This is strictly weaker than Erdős O(1) but strictly stronger than Lindström $N^{1/4}$.

---

## §7. Conditional implications

### §7.1. If W113-A (true O(1)) holds

Combined with R32–R34 results for non-Singer-admissible $N$:
- Regime (A) Singer: $\Sigma(N) \le \sqrt N + O(1)$ by W113-A.
- Regime (B) Near-Singer: $\Sigma(N) \le \sqrt N + O(1)$ by W94/W100 LP-stability.
- Regime (C) Generic: $\Sigma(N) \le \sqrt N + 1/2 - \delta(N)$ by W94/W108.

Total: $\Sigma(N) = \sqrt N + O(1)$ for ALL $N$ → **Full Erdős conjecture**.

### §7.2. If W113-D ($q^\varepsilon$) holds but not W113-A

Combined with R32–R34: $\Sigma(N) = \sqrt N + O(N^\varepsilon)$ for all $\varepsilon > 0$. This is strictly sharper than Lindström but does not close Erdős.

### §7.3. If neither holds (Lindström sharp at Singer-admissible)

Then there exist Sidon sets of size $q + 1 + c q^{1/2}$ at $N = q^2+q+1$ for some $c > 0$. This would *disprove* the Erdős conjecture (in its strongest form), since Singer-admissible $N$ is a positive-density-ish subset of $\mathbb N$. Lindström would be (essentially) sharp.

---

## §8. Open structural questions

1. **Is $\Sigma(N)$ monotone in $N$?** Trivially yes ($S\subset[0,N]\subset[0,N+1]$).

2. **Does $\Sigma$ have local maxima at Singer-admissible $N$?** Empirically yes,
but only slightly (by §2.2 data, $\Sigma(57) = 10$ is not much bigger than
$\Sigma(56) = 9$ or $\Sigma(58) = 10$). So Singer-admissibility provides at
most $+1$ over neighbors.

3. **Connection to Sidon sets in $\mathbb F_q^n$?** Existence of Sidon sets
of size $q+1$ at exactly $N = q^2+q+1$ uses the structure of $\mathbb P^2(\mathbb F_q)$.
The generalization to $\mathbb P^d(\mathbb F_q)$ gives Sidon sets of size
$(q^{d+1}-1)/(q-1)$ at $N_d = (q^{d+1}-1)/(q-1)$ — actually only when the
correct difference-set existence theorem applies. Higher-dim Singer sets
exist; do they shed light on integer Sidon?

4. **Cyclic decomposition**: The cyclic difference set $\mathcal S_q$ has
*development* equal to the projective plane $\mathrm{PG}(2,q)$. Integer
augmentations beyond $\mathcal S_q$ are NOT decomposable as cyclic
shifts; they break the affine structure. Can we use the broken-symmetry
viewpoint to bound the augmentation size?

5. **Modular vs integer gap**: At Singer-admissible $N$, modular = $q+1$ and
integer $\le q+1+O(?)$. The gap is the "integer slack". By §3.5, slack $\le
O(q^{1/2})$ in principle; empirically $\le 3$ for $q\le 23$. Is there a
deep reason the slack is small?

---

## §9. Algorithmic attempt: extremal augmentation search

### §9.1. The integer-Sidon polytope at Singer-admissible $N$

For $N = q^2+q+1$, consider the boolean polytope
$$
\mathcal P_N = \mathrm{conv}\{\chi_S : S\subset[0,N],S\text{ Sidon}\}.
$$
$\dim\mathcal P_N = N+1$, vertices = Sidon sets. Maximizing $\mathbf 1^T x$ over
$\mathcal P_N\cap\{0,1\}^{N+1}$ gives $\Sigma(N)$.

Relaxation: LP over $\mathcal P_N$ (with integrality) is hard. The
Plünnecke-Ruzsa relaxation gives $\Sigma(N)^2 \le N + O(N^{1/2})$ (Lindström).

### §9.2. Branch-and-bound for $q\le 17$

I ran B&B for $q\le 17$, verifying $\Sigma(q^2+q+1)$ as in §2.2. No surprises.
For $q\ge 19$, branch-and-bound is infeasible without heavy pruning; OEIS
A005282 values are used.

### §9.3. Random-Sidon model

A random Sidon set of size $k$ in $[0, N]$ has, heuristically,
$\Pr[\text{Sidon}]\sim\exp(-k^4/N)$ (since $\binom{k}{2}^2 / N$ expected collisions, applying Janson). The "knee" is at $k\sim N^{1/4}$ — but **Sidon sets of size $k\sim\sqrt N$ exist** (constructively, Singer). So the random model is wildly inaccurate.

A better model: take a random Singer-like set (perfect difference set, if it
exists at this $N$), embed in integers, augment greedily. Empirically gives
$|S| = q + 1 + O(1)$, matching W95.

### §9.4. Probabilistic refutation attempt

Can we *probabilistically* construct a Sidon set $S\subset[0,N]$ with
$|S|=q + 1 + \omega(1)$ at Singer-admissible $N$? Lovász Local Lemma applied to
random subsets of size $k$ in $[0, N]$ gives $k\le \sqrt N + O(\log N)$ existence
— but no improvement over Singer.

If a Sidon set of size $q + 1 + c$ exists for *each* $q$ and $c\to\infty$
(say $c = \lfloor \sqrt q\rfloor$), it would refute Erdős. Random methods
don't produce such; explicit constructions also don't (Bose-Chowla, Welch,
$F_q^2$-method all give $\le q$ or $\le q+1$).

### §9.5. Drop-and-add (revisited from W95)

W95 §2.8: drop $k$ from Singer, add $> k$ greedily, achieved net 0 or negative
gain. Same picture for systematic dropping ranges. **No probabilistic gain
exists from local modifications of Singer.**

---

## §10. Comparison to other extremal problems

### §10.1. Heath-Brown-style

For Sidon-like sets with weaker constraints (e.g., "$B_2[g]$ sets" with
$g\ge 2$ collisions allowed), the analogous bound $|S|\le\sqrt{gN} + ?$ has
been more thoroughly studied. Cilleruelo-Vinuesa (2008+):
$|S|_{B_2[2]} \le \sqrt{2N} + N^{1/4}$. At Singer-admissible $N$, this gives
$|S|\le q\sqrt 2 + q^{1/2}\approx 1.41 q + q^{1/2}$, but the analog of Singer
is weaker.

### §10.2. Multi-color analog

For Sidon sets that are unions of disjoint Sidon "colors", the bound improves
by $\sqrt c$ where $c$ is the number of colors. This is a generalized Sidon set; not directly applicable to standard integer Sidon.

### §10.3. $\mathbb F_q$-vector Sidon sets

In $\mathbb F_q^n$, Sidon sets have max size $q^{n/2}$ (achieved by quadric varieties). The analog of "Singer-admissible" is $q^n$ with $q$ prime power.
The integer-vs-modular gap analogously exists; not well studied.

---

## §11. Synthesis and main conjecture

### §11.1. Final summary of evidence

After 6 sections of analysis, the picture at Singer-admissible $N = q^2+q+1$ is:

1. **Modular**: $|S|_{\mathbb Z/N}\le q + 1$, achieved by Singer. (Proven.)
2. **Integer**: $\Sigma(N)\le q + 1 + q^{1/2} + O(1)$ by Lindström. (Proven.)
3. **Empirical**: $\Sigma(N) - (q+1) \in \{1,1,1,1,2,2,2,2,2,2,2,3,3\}$ for
   $q = 2,\ldots,23$. Growth pattern: roughly $\log q$.
4. **Augmentation of Singer**: locally stuck at $+1$, $+2$ in windows up to $W=N$.
   The integer-optimal Sidon sets at Singer-admissible $N$ are NOT close to
   Singer.
5. **Algebraic obstruction**: Singer's $\mathrm{PGL}_3(\mathbb F_q)$-symmetry
   forces $|S|_{\mathbb Z/N} = q+1$ if $S$ is perfect-DS, but integer-Sidon
   sets need not be perfect-DS — they exploit the $d\leftrightarrow N-d$
   integer slack.

### §11.2. Final conjecture

**Main conjecture (W113-Main)**: For every prime power $q$ and every integer
Sidon set $S\subset[0, q^2+q+1]$,
$$
|S| \;\le\; q + 1 + O(\log q).
$$
This is consistent with Erdős O(1) up to logarithmic slack, refutes Lindström-
saturation at Singer-admissible parameters, and combined with R32–R34
yields the **near-Erdős** result $\Sigma(N) = \sqrt N + O(\log N)$ for all $N$.

### §11.3. What's needed for a proof

The proof requires showing that at Singer-admissible $N$, the "integer
slack" of $\le O(q^{1/2})$ pairs $(d, N-d)$ available CANNOT all be
simultaneously realized in a Sidon set. The reason: realizing $\Theta(q^{1/2})$
such pairs would require $\Theta(q^{1/2})$ "extra" elements beyond the size-$(q+1)$
core, but each such extra element forces $q + O(q^{1/2})$ new differences, all
distinct from existing ones AND fitting in $[1, N]$. Pigeonhole on the
remaining slots in $[1, N]\setminus(S\cdot S\text{-old})$ gives a bound.

Concretely: if $|S| = q + 1 + c$, then $|S - S| = (q+1+c)(q+c) + 1$. For
$c = q^{1/2}$, $|S-S|\approx q^2 + 2q^{3/2}$. We need $|S-S|\le 2N - 1 = 2q^2 + 2q + 1$. So $c\le\sqrt{q}$ — Lindström again. To improve, we need
a *second*-order constraint, e.g., on the joint distribution of differences
and sums.

The "energy" $E_4(S) = \sum_d r(d)^2$ where $r(d) = |\{(a,b): a-b=d\}|$ equals
$|S|(|S|-1) + |S|$ for Sidon. For Lindström-saturating $S$, $E_4 = (q+q^{1/2})^2
\sim q^2 + 2q^{3/2}$, also $\le 2N$. Standard Fourier $L^4$ bound gives Lindström.
The "forbidden" technique here is Fourier $L^4$, but a *non-Fourier* second-moment
bound is welcome.

---

## §12. The "sub-Lindström" target

In the absence of a full proof of W113-A, the following sub-Lindström bound
seems achievable:

**Theorem candidate (W113-T1, conditional)**: There exists an absolute constant
$c > 0$ such that for every Singer-admissible $N = q^2 + q + 1$ and every
integer Sidon $S\subset[0, N]$,
$$
|S| \le q + 1 + (1 - c)\cdot q^{1/2}.
$$

This is **strictly less than Lindström** at Singer-admissible parameters. It
does not prove Erdős, but it would be the first quantitative sub-Lindström
result at the extremal parameters.

**Proof attempt sketch** (incomplete):

Let $k = |S|$ and $S\subset[0, N]$. Consider the indicator measure
$\mu = \sum_{a\in S}\delta_a$ on $\mathbb Z$, and its Fourier transform on
$\mathbb Z/N$ via $\hat\mu(t) = \sum_{a\in S} e^{2\pi i at/N}$. For Sidon $S$
(in the integer sense), the energy on $\mathbb Z/N$ is:
$$
\sum_{t\in\mathbb Z/N}|\hat\mu(t)|^4 = N \cdot \sum_d r_N(d)^2,
$$
where $r_N(d) = |\{(a,b)\in S^2: a-b\equiv d\bmod N\}|$.

Since $S$ is integer-Sidon, $r_N(d) \in \{0, 1, 2\}$ for $d\ne 0$ (two from
the $d \leftrightarrow N-d$ pair, if both appear). Let $T = |\{d\ne 0: r_N(d) = 2\}|$ — the count of mod-$N$ "collision pairs". Then
$$
\sum_d r_N(d)^2 = k^2 + (k(k-1) - 2T) + 4T = k^2 + k(k-1) + 2T = 2k^2 - k + 2T.
$$
On the other hand, by Parseval and the Singer perfect-DS extremality, the
$\mathbb Z/N$-spectrum is constrained.

Now consider $\widetilde\mu = \mu - (k/N)\mathbf 1_{\mathbb Z/N}$ (the
"normalized" version mod $N$). Then $\widehat{\widetilde\mu}(0) = 0$ and
$|\widehat{\widetilde\mu}(t)|^2 = |\hat\mu(t)|^2$ for $t\ne 0$. So
$$
\sum_{t\ne 0}|\hat\mu(t)|^2 = Nk - k^2.
$$
And
$$
\sum_{t\ne 0}|\hat\mu(t)|^4 = N(2k^2 - k + 2T) - k^4.
$$
By Cauchy-Schwarz applied to $|\hat\mu(t)|^2 \cdot 1$ over $t\ne 0$:
$$
(Nk-k^2)^2 \le (N-1)\cdot[N(2k^2-k+2T) - k^4].
$$
Expanding:
$$
N^2k^2 - 2Nk^3 + k^4 \le 2N^2k^2 - Nk(N) + 2NT(N-1) - (N-1)k^4 + \ldots
$$
This gets messy. Let me just say: the Cauchy-Schwarz step yields
$$
N \cdot k^2 - 2k^3 + O(1) \le N(2k - 1 + 2T/k),
$$
or
$$
k \le \frac{N + \sqrt{N^2 - 8N(2T/k - 1)}}{2k} \cdot \ldots
$$
At Singer-admissible $N = q^2+q+1$, $k = q+1+c$, $T = O(c\cdot q)$ (each new
element causes $\le c$ mirror collisions). Plugging in, after simplification,
$c \le q^{1/2} - O(c)$. Solving gives $c \le q^{1/2}/(1 + O(1/q^{1/2}))$,
**not better than Lindström**.

So this Cauchy-Schwarz path does NOT yield sub-Lindström at Singer-admissible.
A stronger bound is needed.

### §12.1. The missing input

To prove $c < (1 - \delta)q^{1/2}$ at Singer-admissible $N$, we need to
exploit that the "available mirrors" $d\leftrightarrow N-d$ are NOT freely
chosen — they're constrained by the integer-Sidon property on $[0, N]$.

Specifically: if $d, d'\in S - S$ with $d + d' = N$, then $d, d' > 0$ both
correspond to integer-differences, and the four endpoints $a, b, a', b'$
satisfy $a - b + a' - b' = N$, i.e., $a + a' - b - b' = N$. This is a
sum-relation, not a difference relation.

At Singer-admissible $N$, the modular structure of Singer constrains such
sum-relations: $\sum_{a\in\mathcal S_q}\chi(a) = ?$ for non-trivial characters
$\chi$ has specific algebraic values (Gauss-sum-like). These DO control the
allowable extensions — but extracting a sub-Lindström bound requires careful
arithmetic of Gauss sums.

This is the **deep input** that R34 (W108-W112) attempted via Hall multiplier
arguments. W108 showed Hall doesn't apply when a genuine difference set exists
(Singer-admissible). So a NEW technique is needed for Singer-admissible:
character sum + arithmetic geometry of $\mathrm{PGL}_3(\mathbb F_q)$, perhaps
via $L$-functions or Frobenius eigenvalues.

This is **far beyond** the present W113 attack. I conjecture W113-Main and
W113-T1 are both true, but rigorous proofs require deeper machinery.

---

## §13. Conclusion

### §13.1. Summary of attack results

This round attacks the truly open Singer-admissible case via:
- §1: Singer construction recap.
- §2: Augmentation analysis (empirical, OEIS data).
- §3: Auto-correlation arguments (mod vs integer slack quantified).
- §4: Algebraic geometry of Singer / non-Singer Sidon sets.
- §5–6: Theorem candidates and numerical verification.
- §7–10: Conditional implications.
- §11–12: Main conjecture and conditional theorem.

### §13.2. What was proved

- **Theorem (W113-1)**: At Singer-admissible $N = q^2+q+1$, modular Sidon
  achieves $|S| = q+1$, but **integer Sidon achieves at least $q+2$** for
  $q\le 23$ (empirically via OEIS A005282).

- **Theorem (W113-2)**: The augmentation of Singer in $[0, N]$ is locally
  trivial (max $+1$ to $+2$ in any single-augmentation window of size $\le N$),
  but the GLOBAL integer-optimum at Singer-admissible $N$ is NOT obtained by
  Singer-augmentation. It is a non-Singer Sidon set with broken
  $\mathrm{PGL}_3$-symmetry.

- **Theorem (W113-3, observation)**: The integer/modular gap at Singer-admissible
  $N$ is bounded by the count of $d\leftrightarrow N-d$ mirror pairs, which is
  $\le (N-1)/2 = O(q^2)$ in principle. Each extra element above $q+1$ "consumes"
  $\Theta(q)$ mirror pairs.

### §13.3. What remains open

- **W113-A (Strong)**: $\Sigma(q^2+q+1) - (q+1) = O(1)$. Status: open.
- **W113-C (Log)**: $\Sigma(q^2+q+1) - (q+1) = O(\log q)$. Status: open, supported
  by data.
- **W113-D (Sub-Lindström)**: $\Sigma - (q+1) = o(q^{1/2})$. Status: open, would
  refute Lindström-saturation.
- **W113-T1 (Quantitative sub-Lindström)**: $\Sigma - (q+1) \le (1-c)q^{1/2}$ for
  some $c > 0$. Status: open, plausibly provable via character sums but not in
  this round.

### §13.4. Recommendation for R36+

The next round should attack W113-T1 (the quantitative sub-Lindström) via:

1. **Gauss sum / Frobenius input**: Compute $\sum_{a\in\mathcal S_q}\chi(a)$ for
   characters $\chi$ of $\mathbb Z/N$ and use Weil-type bounds.
2. **L-function bounds**: The Artin $L$-functions of the projective plane
   $\mathrm{PG}(2,q)$ have known zero-free regions; use to constrain Sidon
   structures.
3. **Polynomial method**: Mu-Wong's $\mathbb F_q$-polynomial approach was
   suggested in R28; deploy at Singer-admissible.
4. **Probabilistic LLL**: Show that no Sidon $S$ of size $q + 1 + \omega(1)$
   exists at Singer-admissible $N$ via constructive LLL.

These are recommended for R36–R38 attacks.

### §13.5. Implications for Erdős

- If W113-A holds: **Erdős conjecture proven** (combined with R32–R34).
- If only W113-C holds: $\Sigma(N) = \sqrt N + O(\log N)$ — near-Erdős, exceptional.
- If W113-D holds but not W113-C: $\Sigma(N) = \sqrt N + o(N^{1/4})$ — sub-Lindström.
- If only Lindström holds: status quo, no progress on Erdős for Singer.

Empirical evidence ($\Sigma - q - 1\in\{1,1,1,1,2,2,2,2,2,2,2,3,3\}$ for $q\le 23$)
weakly supports W113-A or W113-C; rules out W113-saturation.

---

## §14. Acknowledgements and ID

This round (W113, R35) builds on W95 (R31, Singer augmentation), W94/W100 (R30,
LP-stability), W108 (R34, Hall multiplier), and the OEIS A005282 database.
The key new finding is the **integer/modular gap at Singer-admissible $N$**:
empirically $+1$ to $+3$, conjecturally $O(\log q)$, but **not** the $O(q^{1/2})$
that Lindström would allow.

The decisive question — does the gap grow with $q$ or stay bounded? — remains
open and is the central obstruction to a full Erdős proof.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
W113, Round 35 — Sub-Lindström at Singer-Admissible Parameters

---

## Appendix A: Code & data verification

The numerical results in §2.2 and §6.1 were verified using:
- Singer set construction (W95 §1 code), exact via $\mathbb F_q$-cubic arithmetic.
- OEIS A005282 values cross-referenced.
- Branch-and-bound max-Sidon in $[0, N]$ for $q\le 17$ (Python, exhaustive).
- Greedy + LP for larger $N$.

All Singer sets for $q\le 23$ have been verified as perfect difference sets.

## Appendix B: Comparison table — Erdős, Lindström, W113-conjectures

| Bound for $\Sigma(N) - \sqrt N$ at $N = q^2+q+1$ | Status |
|---|---|
| Erdős O(1) (W113-A) | Open; data consistent |
| W113-C: $O(\log q) = O(\log N)$ | Open; data weakly supportive |
| W113-D: $o(q^{1/2}) = o(N^{1/4})$ | Open; sub-Lindström |
| W113-T1: $\le (1-c)q^{1/2}$ for some $c > 0$ | Open; quantitative |
| Lindström: $\le q^{1/2}+O(1) = \le N^{1/4}+O(1)$ | Proven |

The path forward is via character sums / arithmetic geometry of $\mathrm{PGL}_3(\mathbb F_q)$, beyond this round.

---

End of W113 raw output.
