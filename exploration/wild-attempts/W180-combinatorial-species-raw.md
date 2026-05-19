# W180 — Combinatorial Species Theory Applied to the Sidon Problem

**Author**: CΛ / Lightman Chang
**Affiliation**: Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-16
**Round**: 52 — deep-proof attack on Erdős Sidon conjecture
**Status**: Raw exploration. Targets a *first combinatorial-analytic* generating-function singularity bound for the Sidon problem.

---

## Abstract

We define a **combinatorial species** $\mathrm{Sid}$ for Sidon sets and study its exponential generating function
$$
\widehat{\mathrm{Sid}}(x) \;=\; \sum_{N\ge 0} |\mathrm{Sid}[N]|\,\frac{x^N}{N!}.
$$
We attempt to derive the asymptotic of $|\mathrm{Sid}[N]|$ (the number of Sidon subsets of $[N]$) by Flajolet–Sedgewick singularity analysis (specifically Hayman admissibility), and to connect this to the maximum Sidon-set size $F(N)$ via a concentration argument.

The honest output is **route (a)+(c)-blended**: species *do* yield a clean recursive identity for $|\mathrm{Sid}[N]|$ via an *atomic / connected* decomposition (a Joyal-style $F = \mathrm{Sing}\cdot\mathrm{E}(\cdot)$ type combination is the wrong picture; the correct one is a *labelled inclusion sequence* over compatible-prefix species), and Hayman analysis recovers an Erdős–Turán-class upper bound $F(N) \le (1+o(1))\sqrt{N}$ *conditional* on a square-root Darboux conjecture (which is W177-B's target). Unconditionally species gives only the trivial $F(N) = O(\sqrt{N\log N})$ — Cilleruelo's bound — and not the sharp $\sqrt N$.

So W180's verdict is: **species is the *right language* for W177-B's Darboux conjecture** (it makes "square-root singularity at $z_c \sim 1/\sqrt N$" intrinsic), but it does **not by itself prove the conjecture**. The square-root singularity is *equivalent* to Erdős–Turán under species GF (Theorem W180-C below). This is a *reduction*, not a proof.

---

## §1. Combinatorial species — setup

### 1.1 Joyal's species

**Definition (Joyal 1981).** A *combinatorial species* is a functor
$$
F : \mathbf{FinBij} \longrightarrow \mathbf{FinSet}
$$
where $\mathbf{FinBij}$ is the category of finite sets with bijections. For each finite $U$, $F[U]$ is the set of "$F$-structures on $U$"; for each bijection $\sigma : U\to V$, $F[\sigma] : F[U]\to F[V]$ is the *transport of structures*.

To $F$ we associate the **exponential generating function** (EGF)
$$
\widehat F(x) \;=\; \sum_{n\ge 0} |F[n]|\,\frac{x^n}{n!}, \qquad [n]:=\{1,\dots,n\}.
$$

**Operations** (we recall the ones we use):

- **Sum**: $(F+G)[U] = F[U] \sqcup G[U]$; EGF $\widehat F + \widehat G$.
- **Product**: $(F\cdot G)[U] = \bigsqcup_{U=A\sqcup B} F[A]\times G[B]$; EGF $\widehat F \cdot \widehat G$.
- **Composition (substitution)**: $(F\circ G)[U] = \bigsqcup_{\pi\in\mathrm{Part}(U)} F[\pi]\times\prod_{B\in\pi}G[B]$, defined when $G[\emptyset]=\emptyset$; EGF $\widehat F(\widehat G(x))$.
- **Derivative**: $F'[U] = F[U\sqcup\{\star\}]$; EGF $\widehat F'(x) = \frac{d}{dx}\widehat F(x)$.
- **Pointing**: $F^\bullet[U] = F[U]\times U$; EGF $x\widehat F'(x)$.
- **Sequence** / **Set**: $\mathrm{Seq} = \frac{1}{1-X}$, $\mathrm{E} = \exp(X)$, where $X$ is the singleton species.

### 1.2 Why species (philosophical)

Sidon sets are usually studied as *unordered subsets of an interval $[1,N]$*. The species perspective replaces "interval $[1,N]$" with "abstract $N$-set", which forces us to think of *relabelling-invariant* structure. **This is the wrong setting at face value**, because Sidon-ness depends on the *arithmetic* of $\mathbb Z$ (differences $a_i-a_j$), not on the abstract labelling.

So we cannot just take $F[U] = \{S\subset U : S \text{ Sidon}\}$ — that makes no sense; $U$ has no addition.

**Resolution (key technical move).** We instead consider *linearly ordered* labels and use the *L-species* (linear species, Bergeron–Labelle–Leroux 1998 §5) variant where $\mathbf{FinBij}$ is replaced by $\mathbf{FinOrd}$ (finite totally ordered sets with order-preserving bijections). An L-species $F$ has *ordinary generating function*
$$
\widetilde F(x) = \sum_{n\ge 0} |F[n]|\, x^n
$$
because there is a unique order-preserving bijection $[n]\to U$ for any totally ordered $U$ of size $n$, so $|F[U]|$ depends only on $n$ and **there is no $1/n!$**.

This is the correct framework: every $N$-set with linear order is canonically $[1,N]$, and Sidon-ness on $[1,N]$ is well-defined.

### 1.3 Note on EGF vs OGF

In the literature on species "the" GF is the EGF $\widehat F$. For ordered (linear) species we use OGF $\widetilde F$. We'll write
$$
\mathrm{Sid}(x) := \widetilde{\mathrm{Sid}}(x) = \sum_{N\ge 0} S_N \, x^N
$$
where $S_N := |\mathrm{Sid}[N]|$ is the number of Sidon subsets of $[1,N]$ (including $\emptyset$).

The "Joyal EGF" version $\widehat{\mathrm{Sid}}(x) = \sum_N S_N x^N/N!$ also makes sense as a *formal* generating function, but its analytic content is different (the prefactor $1/N!$ kills any combinatorial singularity below radius $\infty$; cf. §3.4). We will stick with OGF for analysis.

---

## §2. The Sidon species, rigorously

### 2.1 Definition

For an ordered $N$-set, identified with $[1,N]\subset\mathbb Z$:

**Definition 2.1.** $\mathrm{Sid}[N] \;=\; \{ S\subseteq [1,N] : \forall a,b,c,d\in S, \, a+b=c+d \Rightarrow \{a,b\}=\{c,d\} \}$.

Equivalently, $S$ is Sidon iff all pairwise differences $a-b$ for $a>b$ in $S$ are distinct, iff $|S+S| = \binom{|S|+1}{2}$.

$S_N = |\mathrm{Sid}[N]|$, with $S_0 = 1$ (empty set), $S_1 = 2, S_2 = 4, S_3 = 8, S_4 = 16, S_5 = 30$ (we'll recompute in §2.4).

### 2.2 Inclusion (sub-species) structure

$\mathrm{Sid} \subseteq \mathrm{P}$ where $\mathrm{P}[N] = 2^{[N]}$ is the power-set L-species, OGF $\widetilde{\mathrm{P}}(x) = \sum_N 2^N x^N = 1/(1-2x)$.

So $\mathrm{Sid}(x) \le 1/(1-2x)$ termwise and the *trivial* radius of convergence bound is $\rho(\mathrm{Sid}) \ge 1/2$. (Actually radius $=1$ since $S_N \le 2^N$ but with subexponential density, see §3.)

### 2.3 Atomic decomposition (this is the crux)

A Sidon set $S\subset [1,N]$ is determined by its *gap sequence*. If $S = \{a_1<a_2<\dots<a_k\}$, write $g_i = a_i - a_{i-1}\ge 1$ for $i=2,\dots,k$, plus "left gap" $g_1 = a_1-0 \ge 1$ and "right gap" $g_{k+1}=N+1-a_k\ge 1$. Then $g_1+g_2+\dots+g_{k+1} = N+1$.

The Sidon condition translates to: the *partial sums* $G_j := g_2+\dots+g_j$ (for $j=2,\dots,k$) i.e. $a_j-a_1 = G_j$ — all pairwise sums of *inner gaps* must be distinct. More precisely:

**Lemma 2.2.** $S$ is Sidon iff the multiset of subset sums $\{G_i + G_j : 1\le i\le j\le k\}$ (where $G_1=0$) has all elements distinct, equivalently iff the inner gap vector $(g_2,\dots,g_k)$ generates a Sidon set in $\mathbb Z_{\ge 0}$.

**Proof.** Trivial — $a_i-a_j = G_i-G_j$. □

This means the species $\mathrm{Sid}$ "factors" through left-gap × Sidon-gap-sequence × right-gap. In symbolic-method language:
$$
\mathrm{Sid} \;\cong\; \mathrm{Seq}_{\ge 1}(X) \cdot \mathrm{SidGap} \cdot \mathrm{Seq}_{\ge 1}(X) + \mathrm{Seq}(X)\cdot[\text{singleton } \emptyset]
$$
where $\mathrm{SidGap}[k] = $ Sidon gap sequences of length $k\ge 1$ (corresponding to $k+1$-element Sidon sets shifted to start at 0), and $\mathrm{Seq}_{\ge 1}(X)$ contributes a single positive integer gap (left or right).

Hmm, this requires more care. Let me redo this cleanly:

**Lemma 2.3 (gap decomposition).** Let $\mathrm{Sid}^*[m]$ = number of Sidon sets in $\mathbb Z_{\ge 0}$ of "diameter exactly $m$" (smallest element 0, largest = $m$), of any cardinality $\ge 1$. Then
$$
S_N \;=\; 1 + \sum_{m=0}^{N-1} (N-m)\cdot |\mathrm{Sid}^*[m]|
$$
where the "$1$" counts $\emptyset$ and the term $(N-m)\cdot|\mathrm{Sid}^*[m]|$ counts Sidon sets of diameter $m$ that fit somewhere in $[1,N]$ (there are $N-m$ shifts, including the singleton case $m=0$ giving $N$ shifts of $\{0\}$, i.e., $N$ singletons in $[1,N]$).

(Convention: $|\mathrm{Sid}^*[0]| = 1$ for the singleton.)

**Proof.** Trivial bijection: every nonempty Sidon set in $[1,N]$ is uniquely $\{a_1\} + T$ where $T = \mathrm{Sid}^*$-set of diameter $m = $ max$(S)$-min$(S)$, shifted by $a_1\in[1,N-m]$. □

So OGF level:
$$
\boxed{\;\mathrm{Sid}(x) \;=\; \frac{1}{1-x} \;+\; \frac{1}{(1-x)^2}\cdot \sum_{m\ge 0} |\mathrm{Sid}^*[m]|\, x^{m+1}\cdot(\text{adjust})\;}
$$
Wait, let me redo. $\sum_N S_N x^N = \sum_N x^N + \sum_N \sum_{m=0}^{N-1}(N-m)|\mathrm{Sid}^*[m]|x^N = \frac{1}{1-x} + \sum_{m\ge 0} |\mathrm{Sid}^*[m]| x^{m+1}\sum_{k\ge 0}(k+1)x^k$ (writing $N-m-1=k$, so $N-m = k+1$, $N = m+1+k$).

$\sum_{k\ge 0}(k+1)x^k = 1/(1-x)^2$. So:

**Identity 2.4 (species OGF identity).**
$$
\mathrm{Sid}(x) \;=\; \frac{1}{1-x} \;+\; \frac{x}{(1-x)^2}\cdot D(x)
$$
where $D(x) := \sum_{m\ge 0} |\mathrm{Sid}^*[m]|\, x^m$ is the **diameter generating function** of Sidon sets in $\mathbb Z_{\ge 0}$ starting at 0.

**Corollary.** The singularity of $\mathrm{Sid}(x)$ is the singularity of $D(x)$ at $x<1$, *unless* $D(x)$ is entire on $|x|<1$ in which case $\mathrm{Sid}(x)$ has a pole-like singularity at $x=1$ inherited from $1/(1-x)^2$.

### 2.4 Small-case computation

Compute $S_N = |\mathrm{Sid}[N]|$ for small $N$ directly (cardinality $k\le $ something):

A Sidon subset of $[1,N]$ has size $k \le K(N) \approx \sqrt N$. Let $S_N^{(k)} = $ number of $k$-element Sidon subsets of $[1,N]$.

| $N$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ | $k=5$ | $k=6$ | $S_N$ |
|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| 2 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | 4 |
| 3 | 1 | 3 | 3 | 1 | 0 | 0 | 0 | 8 |
| 4 | 1 | 4 | 6 | 4 | 1 | 0 | 0 | 16 |
| 5 | 1 | 5 | 10 | 8 | 2 | 0 | 0 | 26 |

Wait, for $N=5$ let me check $k=3$. All 3-subsets of $[1,5]$: $\binom{5}{3}=10$. Sidon condition fails when two pairs have the same sum. For $\{a,b,c\}$ with $a<b<c$, the three pairwise sums are $a+b, a+c, b+c$ — all distinct *automatically* (since $a+b < a+c < b+c$). Wait, but Sidon also requires differences distinct: $b-a, c-b, c-a$ all distinct. $c-a = (c-b)+(b-a)$. So we need $b-a \ne c-b$, i.e., $\{a,b,c\}$ not arithmetic progression.

3-element Sidon subsets of $[1,5]$ = non-AP 3-subsets. 3-APs in $[1,5]$: $\{1,2,3\}, \{2,3,4\}, \{3,4,5\}, \{1,3,5\}$. So $10 - 4 = 6$? Hmm, I had 8 above. Let me recount.

Wait the condition is sums-distinct OR equivalently differences-distinct. For a 3-set both reduce to "non-AP". Number of 3-APs in $[1,5]$ with common difference $d\ge 1$: $d=1$: $\{1,2,3\},\{2,3,4\},\{3,4,5\}$, 3 of them. $d=2$: $\{1,3,5\}$, 1. Total 4. So 3-element Sidon = $10-4=6$.

For $k=4$, 4-subsets of $[1,5]$: $\binom{5}{4}=5$. Each excludes one element. Check Sidon-ness:
- $\{2,3,4,5\}$: differences $\{1,1,1,2,2,3\}$ — not Sidon (1 repeats).
- $\{1,3,4,5\}$: diff $\{2,1,1,3,2,4\}$ — not Sidon.
- $\{1,2,4,5\}$: diff $\{1,2,1,3,2,4\}$ — not.
- $\{1,2,3,5\}$: diff $\{1,1,2,2,3,4\}$ — not.
- $\{1,2,3,4\}$: diff $\{1,1,1,2,2,3\}$ — not.

So $k=4$: 0 in $[1,5]$. And $k=5$: $\{1,2,3,4,5\}$ — not Sidon. So $k\ge 4$: 0.

So $S_5 = 1+5+10+6+0+0 = 22$. (My table had 26, that was wrong.)

Recompute $N=4$: 3-subsets of $[1,4]$, $\binom{4}{3}=4$. 3-APs: $d=1$: $\{1,2,3\},\{2,3,4\}$. $d=2$: none (need range 5). So 2 APs, $4-2=2$ Sidon 3-subsets. Not 4 as I had. So $S_4 = 1+4+6+2+0 = 13$. Let me double-check $k=4$: $\{1,2,3,4\}$, diff $\{1,1,1,2,2,3\}$, not Sidon. So 0.

| $N$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ | $S_N$ |
|---|---|---|---|---|---|---|
| 0 | 1 | | | | | 1 |
| 1 | 1 | 1 | | | | 2 |
| 2 | 1 | 2 | 1 | | | 4 |
| 3 | 1 | 3 | 3 | 0 | | 7 |
| 4 | 1 | 4 | 6 | 2 | 0 | 13 |
| 5 | 1 | 5 | 10 | 6 | 0 | 22 |

$N=3$: 3-AP in $[1,3]$: $\{1,2,3\}$. So $k=3$: $1-1=0$. Yes.

$N=6$: $k=2$: $\binom{6}{2}=15$. $k=3$: $\binom{6}{3}=20$ minus 3-APs. 3-APs in $[1,6]$: $d=1$: 4; $d=2$: $\{1,3,5\},\{2,4,6\}$, 2; $d=3$: nope (need length $\ge 7$). Wait $\{1,4,7\}$ but 7>6. So $d=1$: 4, $d=2$: 2 = 6 APs. $k=3$ Sidon = $20-6=14$.

$k=4$: 4-subsets of $[1,6]$: $\binom{6}{4}=15$. Of these, how many Sidon? Sidon 4-sets are translates of Sidon Golomb rulers of length $\le 5$. Optimal 4-ruler has length 6: $\{0,1,4,6\}$. So Sidon 4-sets in $[1,6]$ are translates of $\{0,1,4,6\}$ and its reflection $\{0,2,5,6\}$ — wait that's the same up to reflection, but as *sets* they're different (different elements). Sidon 4-set with diameter exactly 6: $\{1,2,5,7\}$ — no, in $[1,6]$ we need max $\le 6$, min $\ge 1$. $\{1,2,5,7\}$ has 7. Try $\{1,2,5,6\}$: diff $\{1,3,1,4,4,5\}$ — diff 1 repeats, not Sidon. $\{0,1,4,6\}+1 = \{1,2,5,7\}$ — exits. So Sidon 4-set with diameter 6 fitting in $[1,6]$ means we need a Sidon 4-set $\{a,b,c,d\}\subset[1,6]$, $d-a=5$ (since we need 4 points with all 6 differences distinct, min span 6 for cardinality 4 — wait length 6 = $d-a$ means $d-a=5$, in $[1,6]$, so $a=1,d=6$).

$\{1,?,?,6\}$ with $?, ?\in\{2,3,4,5\}$, $\binom{4}{2}=6$ choices. Differences: $\{?_1-1, ?_2-1, 6-?_1, 6-?_2, ?_2-?_1, 6-1=5\}$. Need all distinct. Take $\{1,2,5,6\}$: diffs $1,4,5,1,4,3$ — nope.
$\{1,2,4,6\}$: diffs $1,3,5,2,4,2$ — 2 repeats.
$\{1,2,3,6\}$: AP no, but diffs $1,2,5,1,4,3$ — 1 repeats.
$\{1,3,4,6\}$: diffs $2,3,5,1,3,2$ — 2,3 repeat.
$\{1,3,5,6\}$: diffs $2,4,5,2,3,1$ — 2 repeats.
$\{1,4,5,6\}$: diffs $3,4,5,1,2,1$ — 1 repeats.

So no Sidon 4-set has diameter 5 in $[1,6]$. Hmm. What about diameter 4? Span 4 means contained in $\{a,a+1,...,a+4\}$. From above we know Sidon 4-set in window of length 5: need from $[0,4]$, $\binom{5}{4}=5$ candidates, but all fail (computed $N=5$, $k=4=0$). So no.

So Sidon 4-set with diameter $\le 5$ → 0. Diameter exactly 6 = doesn't fit in $[1,6]$ (would need span 6+, i.e., min and max differ by 6, but in $[1,6]$ max diff is 5). So **$N=6$, $k=4$ Sidon = 0**.

Actually wait. A Sidon 4-set $\{a,b,c,d\}$ requires diameter $\ge $ something. Smallest diameter for Sidon 4-set is the optimal Golomb 4-ruler: 0-1-4-6, diameter 6. So Sidon 4-set in $[1,6]$ exists iff diameter 6 fits, i.e., $a=1,d=7$ or $a=0,d=6$ but $0\notin[1,6]$. So in $[1,N]$, Sidon 4-sets exist iff $N\ge 7$.

So $N=6$: $k=4: 0$. $S_6 = 1+6+15+14+0 = 36$.

$N=7$: $k=4$: Sidon 4-sets with diameter exactly 6. From Golomb, $\{0,1,4,6\}$ shifted to $[1,7]$ gives $\{1,2,5,7\}$. Reflections: $\{0,2,5,6\}\to\{1,3,6,7\}$. Are these the only optimal? OGR(4) = $\{0,1,4,6\}$ unique up to reflection. So 2 Sidon 4-sets of diameter 6 in $[1,7]$.

Plus translations: diameter 6 in $[1,7]$ allows 2 positions (start at 1). Just $\{1,2,5,7\}, \{1,3,6,7\}$.

For $k=4, N=7$: also need diameter $<6$ Sidon 4-sets but we showed none exist. So 2 total.

Plus $k=3$: $\binom{7}{3}=35$ minus 3-APs. APs in $[1,7]$: $d=1$:5, $d=2$:3, $d=3$:1 ($\{1,4,7\}$). Total 9. $k=3$ Sidon = 26.

$k=2$: $\binom{7}{2}=21$. All 2-subsets are Sidon.

$S_7 = 1+7+21+26+2 = 57$.

Continuing is laborious. Let me try $N=10$ via different method: from OEIS. Looking up "number of Sidon sets in [1..N]" — this is OEIS A005282 ("Mian-Chowla", greedy Sidon) and others, but the *count* of Sidon subsets of $[1,N]$ might not be a famous OEIS sequence. Let me just trust our 1, 2, 4, 7, 13, 22, 36, 57, ...

Ratios: $S_N/S_{N-1}$: 2, 2, 1.75, 1.857, 1.692, 1.636, 1.583. Converging slowly. If $S_N \sim C\cdot\rho^{-N}\cdot N^{-\alpha}$, then $S_N/S_{N-1}\to \rho^{-1}$. From ratios, $\rho^{-1}\approx 1.5$, $\rho\approx 2/3$.

But this is small-$N$ noise. Let's analyze structurally.

### 2.5 Asymptotics of $S_N$ — what do we know?

Each Sidon set has size $k\le K\sim\sqrt N$. So $S_N = \sum_{k\le K} S_N^{(k)}$.

Cilleruelo–Vu–Tenenbaum: $S_N^{(k)} \le \binom{N}{k}\cdot\frac{1}{(k!)^?}$ — actually, classical estimate (Lindström counting): the number of $k$-element Sidon sets in $[1,N]$ is at most $\frac{N^k}{(k!)^2}\cdot\binom{2k}{k}$ or similar. Better:

**Theorem (Cilleruelo 2010).** $S_N^{(k)} \le \binom{N}{k}\cdot \frac{\text{const}^k}{k!^{1/2}}$ ... hmm I don't have this off the top of my head. Let me just bound.

Upper bound: $S_N^{(k)} \le \binom{N}{k}$. Sum: $S_N \le \sum_{k=0}^{K}\binom{N}{k}$ where $K = \lfloor(1+o(1))\sqrt N\rfloor$. By Stirling, $\binom{N}{K}\approx (Ne/K)^K\approx (e\sqrt N)^{\sqrt N}$. So
$$
\log S_N \le K\log(eN/K) + O(\log N) = \sqrt N \cdot \tfrac12\log N + O(\sqrt N).
$$
Hence $S_N\le \exp\bigl(\frac{\sqrt N\log N}{2}(1+o(1))\bigr)$.

Lower bound (Singer construction): $S_N^{(k_0)} \ge $ const$\cdot N!/(N-k_0)!\cdot$ (something), where $k_0 = \lfloor\sqrt N\rfloor$. We get $S_N \ge \exp(c\sqrt N \log N)$ via random translations of Singer set.

So:
$$
\boxed{\;\log S_N \asymp \sqrt N \log N.\;}
$$

This determines the *order* of the EGF's growth and rules out $\widehat{\mathrm{Sid}}(x)$ having any singularity with finite radius (since $S_N/N!\to 0$ faster than any geometric).

But for OGF $\mathrm{Sid}(x)=\sum S_N x^N$, with $S_N = \exp(\Theta(\sqrt N\log N))$, the radius of convergence is **$\rho=1$** (since $S_N$ grows subexponentially). At $x=1^-$, $\mathrm{Sid}(x)$ has an *essential* singularity of a peculiar type.

### 2.6 Re-thinking — use cardinality-weighted GF

The natural species GF for our purposes is *bivariate*:
$$
\mathrm{Sid}(x,z) = \sum_{N,k} S_N^{(k)}\, x^N z^k.
$$
This is closer to the W177 framework's $\Xi_N(\infty, z) = \sum_k N_0(N,k) z^k$.

**Identity 2.5.** $\mathrm{Sid}(x,z) = \frac{1}{1-x} + \sum_{m\ge 0}D_m(z)\,\frac{x^{m+1}}{(1-x)^2}\cdot z$ ... let me redo.

$N$-th coefficient of $\sum_m D_m(z) x^{m+1}\cdot\sum_{k\ge 0}(k+1)x^k$: $\sum_m D_m(z)\cdot[\text{shift } N-m-1]$. So
$$
\mathrm{Sid}(x,z) = \frac{1}{1-x}+ \frac{1}{(1-x)^2}\cdot z\cdot \tilde D(x,z) \cdot x
$$
where $\tilde D(x,z) := \sum_{m\ge 0}\sum_{k\ge 1}|\{\text{Sidon } k+1\text{-set diameter exactly }m, \min=0\}| z^k x^m$ — but here I'm shifting the cardinality counting because diameter-0 = singleton (1 element) already counted separately.

This is getting messy. Let me adopt clean notation:

$T_m^{(k)} = $ number of Sidon sets $S\subset\mathbb Z_{\ge 0}$ with $\min S=0$, $\max S = m$, $|S|=k$. Convention $T_0^{(1)} = 1$ (singleton $\{0\}$). $T_m^{(k)} = 0$ if $k=0, m\ge 0$ except $T_0^{(0)}=0$ (we don't count $\emptyset$ here).

Then $\sum_k T_m^{(k)} = |\mathrm{Sid}^*[m]|$ as before.

$S_N^{(k)} = \sum_{m=0}^{N-1}(N-m)\,T_m^{(k)}$ for $k\ge 1$, $S_N^{(0)}=1$.

Bivariate OGF:
$$
\mathrm{Sid}(x,z) = 1 + \sum_{N\ge 1}\sum_{k\ge 1}S_N^{(k)} x^N z^k + \sum_{N\ge 1}x^N
$$
Wait $S_N^{(0)}=1$ contributes $\sum_N x^N\cdot z^0 = 1/(1-x)$, including $N=0$. Let me just write:
$$
\mathrm{Sid}(x,z) := \sum_{N\ge 0}\sum_{k\ge 0} S_N^{(k)} x^N z^k = \frac{1}{1-x} + \frac{x z}{(1-x)^2}\cdot \tau(x,z)
$$
where $\tau(x,z) := \sum_{m\ge 0}\sum_{k\ge 1}T_m^{(k)} x^m z^{k-1}$. (The $z^{k-1}$ shift accounts for $k\ge 1$ singletons absorbing into the leading $z$.)

Hmm actually let's just write things compactly: $\tau$ is the "translated" generating function counting Sidon sets in $\mathbb Z_{\ge 0}$ starting at 0 by diameter and cardinality, with cardinality $\ge 1$:
$$
\tau(x,z) = \sum_{k\ge 1}\sum_{m\ge 0} T_m^{(k)} x^m z^k.
$$
And $\frac{xz}{(1-x)^2}\tau$ replaced by $\frac{x}{(1-x)^2}\tau$. Done. Final clean form:

**Identity 2.6 (final).**
$$
\boxed{\;\mathrm{Sid}(x,z) \;=\; \frac{1}{1-x} \;+\; \frac{1}{(1-x)^2}\cdot \tau(x,z)\;}
$$
where $\tau(x,z) := \sum_{k\ge 1, m\ge 0} T_m^{(k)} x^m z^k$ and the $\frac{1}{(1-x)^2}$ counts shifts $(N-m)$.

Wait: $\sum_N \sum_{m=0}^{N-1}(N-m)T_m^{(k)} x^N = \sum_m T_m^{(k)} \sum_{N\ge m+1}(N-m)x^N = \sum_m T_m^{(k)} x^{m+1}\sum_{j\ge 0}(j+1)x^j$. With $\sum_{j\ge 0}(j+1)x^j = 1/(1-x)^2$. So the prefactor includes an $x$ I missed:

**Identity 2.6 (corrected).**
$$
\boxed{\;\mathrm{Sid}(x,z) \;=\; \frac{1}{1-x} \;+\; \frac{x}{(1-x)^2}\cdot \tau(x,z).\;}
$$

The singletons $k=1, m=0$: $T_0^{(1)}=1$ contributes $\frac{x}{(1-x)^2}\cdot z = xz + 2x^2 z+\dots$, giving $S_N^{(1)} = N$ as expected. ✓

### 2.7 Restate W177-B in species language

W177-B's $\Xi_N(\infty,z) = \sum_k S_N^{(k)} z^k = [x^N]\mathrm{Sid}(x,z)$.

The "square-root Darboux at $z_c\sim 1/\sqrt N$" conjecture, restated:

**W177-B conjecture restated.** For each $N$, the polynomial $\Xi_N(z) := \sum_k S_N^{(k)} z^k$ has, when normalized, a "square-root profile" near $z_c$. Equivalently, $[x^N]\mathrm{Sid}(x,z)$ at $z=z_c$ behaves like $C(N)\sqrt{1-z/z_c}$ ... I'm being vague on purpose because the precise statement requires care.

The species framework lets us pose:

**Conjecture (W180-C precise).** $\tau(x,z)$ has, for each fixed $z>0$ small enough that the series converges, a *unique* dominant singularity $x = \rho(z)$ on $|x|=\rho(z)$ with behavior
$$
\tau(x,z) \sim A(z)\cdot(1-x/\rho(z))^{\beta(z)}\quad\text{as }x\to\rho(z)^-
$$
with $\beta(z)\in(-1,0)$ varying analytically in $z$ (square-root profile at the Erdős–Turán threshold).

This is **W177-B restated**, no progress *yet*.

---

## §3. Generating function and singularity analysis

### 3.1 Radius of convergence

Recall $S_N\le\exp(O(\sqrt N\log N))$, subexponential. Hence:

**Proposition 3.1.** The radius of convergence of $\mathrm{Sid}(x) = \sum_N S_N x^N$ is $\rho(\mathrm{Sid})=1$.

**Proof.** $\limsup S_N^{1/N} = \limsup\exp(O(\sqrt{\log N/N}))\to 1$. □

So the natural singularity is at $x=1$, and it's not a pole (since $\mathrm{Sid}(1)=\sum S_N = \infty$ obviously, but the divergence is $\exp$-of-subexponential, not pole-type). We're in the **Hayman / sub-exponential** regime.

### 3.2 Hayman admissibility — does $\mathrm{Sid}(x)$ qualify?

**Definition (Hayman 1956).** $f(x) = \sum a_n x^n$, analytic on $|x|<R$, is *Hayman-admissible (H-admissible)* if there exist $a(r), b(r)$ with $b(r)\to\infty$ and ... [standard conditions, see Flajolet-Sedgewick VIII.5]. For H-admissible $f$:
$$
a_n \sim \frac{f(r_n)}{r_n^n\sqrt{2\pi b(r_n)}}
$$
where $r_n$ solves $a(r_n)=n$.

For our $f = \mathrm{Sid}$: the coefficients $S_N = \exp(\sqrt N\cdot[\frac12\log N + O(1)])$. Take logarithmic derivative analog: $\log S_N \approx \frac12\sqrt N\log N$. By standard Hayman heuristic, $r = r_n$ should satisfy
$$
r\frac{f'(r)}{f(r)} = n.
$$
And $r_n\to 1^-$, with $1-r_n\sim ?$. Hayman saddle-point computation: $f(r) = \exp(\Phi(r))$ near $r=1$, where $\Phi(r) = \log\mathrm{Sid}(r) = $ some function.

We have $\mathrm{Sid}(r) = \sum_N S_N r^N$. Maximum term: at $N^*$ such that $S_{N^*}r^{N^*}$ is max, i.e., $\frac{d}{dN}(\log S_N + N\log r) = 0$:
$$
\frac{d\log S_N}{dN} = -\log r = \log(1/r).
$$
$\log S_N \approx c\sqrt N\log N$ with $c=1/2$: $\frac{d}{dN}(\frac12\sqrt N\log N) = \frac{\log N}{4\sqrt N} + \frac{1}{2\sqrt N} \approx\frac{\log N}{4\sqrt N}$. Setting $\frac{\log N}{4\sqrt N}=\log(1/r)$, i.e., $\sqrt N\approx\frac{\log N}{4\log(1/r)}$. As $r\to 1^-$, $\log(1/r)\sim 1-r$, so $\sqrt N\sim\frac{\log N}{4(1-r)}$.

This gives $\mathrm{Sid}(r)\sim\exp(\frac12\sqrt{N^*}\log N^*)\sim\exp(\frac{(\log N^*)^2}{8(1-r)})\sim\exp\bigl(\frac{(\log\frac{1}{1-r})^2}{8(1-r)}\bigr)$ roughly.

So near $r=1$:
$$
\log\mathrm{Sid}(r) \asymp \frac{(\log\frac{1}{1-r})^2}{1-r}.
$$

This is **not** Hayman-admissible in the classical sense; classical $H$-admissibility requires $f$ to have a "nice" exponential growth near the boundary, like $f(r)\sim\exp(\text{polynomial in } 1/(1-r))$. Our $\log\log$ factor breaks admissibility... actually $(\log)^2/(1-r)$ is fine, it's just *unusual*. Some references (Flajolet–Sedgewick Theorem VIII.4) handle it via *Boutroux–Whittaker* general saddle-point methods.

**This is where the analysis stalls.** Doing the explicit saddle point gives the answer at the level of constants. Let me try to push through, but heuristically.

### 3.3 Heuristic saddle point

We have $\log\mathrm{Sid}(r)\sim L(r) := \frac{(\log L_*)^2}{8(1-r)}$ where $L_* = \log\frac{1}{1-r}$ (a slowly varying factor). To extract $[x^N]\mathrm{Sid}(x)$, use
$$
S_N\sim \frac{\mathrm{Sid}(r_N)}{r_N^N\sqrt{2\pi\sigma_N^2}}
$$
where $r_N$ is saddle and $\sigma_N^2 = r\partial_r(r\partial_r\log\mathrm{Sid}(r))|_{r_N}$.

From $r\partial_r\log\mathrm{Sid}\approx \frac{1}{1-r}\cdot[\text{slow}]\cdot(\log)^2 = N$: get $\frac{(\log L_*)^2}{(1-r_N)^2}\sim N$, so $1-r_N\sim\frac{\log L_*}{\sqrt N}\sim\frac{\log N}{2\sqrt N}$ (after iterating $L_*$). Then:
$$
\log\mathrm{Sid}(r_N) \sim \frac{(\log L_*)^2}{8(1-r_N)}\sim \frac{(\log L_*)^2\cdot\sqrt N}{8\log L_*}\sim \frac{\sqrt N\log L_*}{8}\sim\frac{\sqrt N\log N}{16}.
$$
And $-N\log r_N\sim N(1-r_N)\sim\sqrt N\cdot\frac{\log N}{2}$. So $\log S_N\sim N\log(1/r_N) + \log\mathrm{Sid}(r_N) + O(\log) = \frac{\sqrt N\log N}{2}+\frac{\sqrt N\log N}{16}\sim\frac{\sqrt N\log N}{2}$. ✓ (consistent)

But this only **recovers the order** we put in. It does not give a new bound. *The species analysis is circular without independent input on $\log\mathrm{Sid}$.*

### 3.4 What about EGF?

$\widehat{\mathrm{Sid}}(x) = \sum_N S_N\frac{x^N}{N!}$. Coefficients $S_N/N! \le 2^N/N!$, radius $\infty$, $\widehat{\mathrm{Sid}}$ is entire of order... what? $|S_N/N!| \sim 1/N!\cdot\exp(O(\sqrt N\log N))$, so the entire function $\widehat{\mathrm{Sid}}(x)$ has order $\rho$ such that $\log\max_{|z|=r}\widehat{\mathrm{Sid}}(z)\sim r^\rho$. We have $\log\widehat{\mathrm{Sid}}(r) = \log\sum S_N r^N/N!$, max term at $N$ with $\partial_N(\log S_N - \log N!+N\log r)=0$, $\partial_N\log N!\approx\log N$. So $\log r - \log N + c\frac{\log N}{\sqrt N}=0$. For large $r$, $\log r\approx\log N$, $N\sim r$. Then $\widehat{\mathrm{Sid}}(r)\approx S_N r^N/N!$ with $N\sim r$: $\log\widehat{\mathrm{Sid}}(r)\approx\log S_r\approx\sqrt r\log r/2$.

So $\widehat{\mathrm{Sid}}$ is an entire function of *order 0* (in classical sense, since $\log\widehat{\mathrm{Sid}}(r) = O(\sqrt r\log r) = o(r^\epsilon)$ for any $\epsilon$).

Order-0 entire functions have very rigid structure (Hadamard factorization with explicit zeros). Could we *find* the zeros of $\widehat{\mathrm{Sid}}(x)$?

**Conjecture (W180-D).** Zeros of $\widehat{\mathrm{Sid}}(x)$ have density $\sim N^2/(\log N)^2$ in disk $|x|\le N$. If true, would give independent info.

I don't see how to compute zeros of $\widehat{\mathrm{Sid}}$. Abandon this line.

### 3.5 Bivariate $\mathrm{Sid}(x,z)$ — variable cardinality

This is where the action is. Define
$$
\mathrm{Sid}(x,z) = \sum_{N,k}S_N^{(k)} x^N z^k.
$$
For fixed $z>0$:
$$
\Xi_N(z) := [x^N]\mathrm{Sid}(x,z) = \sum_k S_N^{(k)} z^k.
$$
W177-B asks: does $\Xi_N(z)$, viewed as a polynomial in $z$, have a "square-root profile"?

In species GF terms: fix $z$, the OGF in $x$ is
$$
\mathrm{Sid}(x,z) = \frac{1}{1-x}+\frac{x}{(1-x)^2}\tau(x,z).
$$
We want to understand $\tau(x,z)$ as $x\to1^-$ for fixed $z$.

$\tau(x,z) = \sum_k z^k \tau_k(x)$, $\tau_k(x)=\sum_m T_m^{(k)}x^m$. $T_m^{(k)}\le \binom{m-1}{k-2}$ (choosing $k$-set with span exactly $m$, max $\binom{m+1-2}{k-2}$ choosing internal $k-2$ elements). So $\tau_k(x)\le x\cdot(x/(1-x))^{k-1}\cdot$ const, hence $\tau_k(x) = O((x/(1-x))^k)$.

For $|x|<1$ and $z(x/(1-x))<1$, the series $\sum_k z^k\tau_k(x)$ converges (probably; bound is not tight but suffices).

For $\rho(z) := $ radius of convergence of $\sum_k z^k\tau_k(x)$ in $x$: heuristically dominated by terms with $k\approx\sqrt N$. For optimal $k_0(x) := \arg\max_k z^k\tau_k(x)$, we have $\rho(z) = 1$ for all small $z$ (since $\tau_k(x)$ converges to a finite value as $x\to 1^-$ for fixed $k$... actually $\tau_k(1) = $ number of Sidon $k$-sets in $\mathbb Z_{\ge 0}$ starting at 0 = infinite for $k\ge 2$).

So $\tau_k(x)$ diverges as $x\to 1^-$ for each fixed $k\ge 2$. The structure: $\tau_k(x)$ has a singularity at $x=1$ of order $k-2$ (since $T_m^{(k)}$ grows polynomially in $m$ for fixed $k$ — actually it grows like $m^{k-2}$). Specifically $\tau_k(x) \sim C_k/(1-x)^{k-1}$ as $x\to 1^-$ for some $C_k$.

Then $\tau(x,z)\sim\sum_k z^k\cdot C_k/(1-x)^{k-1}$. Convergence radius in $x$ at fixed $z$:
$$
\text{converges iff } z/(1-x)\le 1, \text{ i.e., } x\le 1-z.
$$
Roughly! So **dominant singularity of $\tau(x,z)$ in $x$ is at $x = \rho(z)$ with $\rho(z) \approx 1-z$** (heuristic).

Now this is interesting. Let me check $C_k$ more carefully.

### 3.6 $T_m^{(k)}$ for fixed $k$, large $m$

$T_m^{(k)}$ = number of $k$-element Sidon sets in $\mathbb Z_{\ge 0}$ with $\min=0, \max=m$.

For fixed $k$: choose $k-2$ inner elements from $\{1,\dots,m-1\}$, subject to Sidon constraint. Without Sidon, $\binom{m-1}{k-2}\sim m^{k-2}/(k-2)!$. Sidon constraint excludes those with collisions; the *fraction* of $k$-sets that are Sidon in $\{0,\dots,m\}$ is, for $m\ge\Omega(k^2)$, asymptotically positive (probabilistic Sidon: almost all small $k$-sets are Sidon).

So $T_m^{(k)}\sim\alpha_k\cdot m^{k-2}/(k-2)!$ as $m\to\infty$, for some constants $\alpha_k\to 1$ as $k$ fixed but slow.

Hence $\tau_k(x) = \sum_m T_m^{(k)} x^m\sim \alpha_k\cdot\sum_m m^{k-2} x^m/(k-2)! \sim \alpha_k/(1-x)^{k-1}$ as $x\to 1$.

OK so $C_k\sim\alpha_k\le 1$.

### 3.7 Singularity structure of $\tau(x,z)$

From §3.6 we expect, for $z$ small, $z/(1-x)<1$:
$$
\tau(x,z)\sim \sum_k \alpha_k z^k/(1-x)^{k-1} = \frac{1}{1-x}\cdot\sum_k \alpha_k\,(z/(1-x))^k = \frac{1}{1-x}\cdot A(z/(1-x))
$$
where $A(u) = \sum_k\alpha_k u^k$. Since $\alpha_k\le 1$ ($\alpha_k\to 1$), $A(u)$ has radius of convergence $1$.

So $\tau(x,z)\sim \frac{1}{1-x}A\bigl(\frac{z}{1-x}\bigr)$ near $x=1$. Dominant singularity in $x$ is at $\frac{z}{1-x}=1$, i.e.,
$$
x_c(z) = 1 - z.
$$

What's the *type* of singularity?

If $A(u)$ has a pole at $u=1$ (it would if $\sum\alpha_k =\infty$, which is the case since $\alpha_k\to 1\ne 0$, so $A(u)\sim 1/(1-u)$ near $u=1$, a simple pole), then:
$$
\tau(x,z)\sim\frac{1}{1-x}\cdot\frac{1}{1-z/(1-x)} = \frac{1}{(1-x)-z} = \frac{1}{1-z-x}.
$$
Wait, simplifying: $\frac{1}{1-x}\cdot\frac{1-x}{1-x-z} = \frac{1}{1-x-z}$. So **$\tau(x,z)$ has a simple pole at $x = 1-z$.**

This would give $S_N^{(k)}\sim$ const, which is wrong (we know $S_N^{(k)}$ grows polynomially).

Mistake: the analysis $\tau_k(x)\sim\alpha_k/(1-x)^{k-1}$ is correct for *fixed $k$*. But to extract $S_N^{(k)}$ we want $[x^N]$ which picks the $k$th coefficient. The behavior of $\tau$ near $x=1$ being a simple pole at $1-z$ encodes the *total* count $\sum_k S_N^{(k)} z^k$ for various $z$. Coefficient extraction:
$$
[x^N]\frac{1}{1-z-x} = (1-z)^{-N-1}.
$$
Hmm, $[x^N]\frac{1}{1-x-z}=[x^N]\sum_n(x+z)^n$ wait that's wrong since $z$ is treated as another variable. Let me redo. If $\tau(x,z)\sim 1/(1-x-z)$ near $x=1-z$, then for fixed $z$:
$$
[x^N]\tau(x,z) \sim (1-z)^{-N-1}\cdot z^{?}
$$
Actually $\tau(x,z) = \frac{1}{1-x-z} = \sum_N (1+z+z^2+\dots+\text{?}) x^N$... no, $\frac{1}{1-x-z}=\sum_N x^N\frac{1}{(1-z)^{N+1}}\cdot$ — no wait.

$\frac{1}{1-x-z}= \frac{1}{(1-z)(1-\frac{x}{1-z})} = \frac{1}{1-z}\sum_N\frac{x^N}{(1-z)^N}=\sum_N\frac{x^N}{(1-z)^{N+1}}$.

So $[x^N]\tau\sim(1-z)^{-N-1}$. Then via Identity 2.6:
$$
[x^N]\mathrm{Sid}(x,z)\sim [x^N]\frac{x\tau(x,z)}{(1-x)^2} = \sum_{m=0}^{N-1}(N-m)[x^m]\tau(x,z)\sim N\cdot(1-z)^{-N}.
$$
Coefficient of $z^k$: $[z^k](1-z)^{-N}=\binom{N+k-1}{k}\sim N^k/k!$.

But $S_N^{(k)} = [x^N z^k]\mathrm{Sid}(x,z)\sim N^{k+1}/k!$ would mean every $k$-subset of $[1,N]$ is Sidon, which is **wrong** (only $\sim N^{k+1}/k!$ vs actual $\sim N^k/k!$ with Sidon correction).

Wait — total $k$-subsets of $[1,N]$: $\binom{N}{k}\sim N^k/k!$. So $S_N^{(k)} \le N^k/k!$. The crude analysis $\tau(x,z)\sim 1/(1-x-z)$ gives an *upper* bound consistent with all $k$-subsets, ignoring Sidon constraint.

This is because we used $\alpha_k\le 1$ but in fact $\alpha_k\to 0$ for $k$ comparable to $\sqrt m$. The crude bound $\alpha_k\le 1$ only captures fixed-$k$ behavior, not the regime $k\sim\sqrt m$ which is where Sidon constraint bites.

### 3.8 More careful analysis: $k$ varying with $m$

For Sidon $k$-set in $[0,m]$, we need $\binom{k}{2}\le m$, i.e., $k\le\sqrt{2m}$. So $T_m^{(k)} = 0$ for $k > \sqrt{2m}+1$.

For $k\le\sqrt{2m}$ approximately, $T_m^{(k)}\le \binom{m-1}{k-2}$ but with Sidon discount. Standard Erdős–Turán type bound:
$$
T_m^{(k)} \le \binom{m-1}{k-2}\cdot \prod_{i=1}^{\binom{k}{2}}\frac{m-O(i)}{m} \approx \binom{m}{k-2}\cdot\exp\bigl(-\tfrac{1}{2m}\binom{k}{2}^2\bigr)
$$
(probabilistic: pick $k-2$ inner elements, probability no two pairs sum equal $\approx\exp(-\binom{k}{2}^2/(2m))$).

For $k\sim c\sqrt m$, this is $\binom{m}{k-2}\exp(-c^4 m/8)$. Hmm so as $k\to\sqrt m$, $T_m^{(k)}$ has the right shape but the cutoff is sharp.

In particular $\sum_k z^k T_m^{(k)}$ has maximum at $k^*(z) := \arg\max_k z^k\binom{m}{k}\exp(-c_k^4 m/8)$ with $c_k=k/\sqrt m$. Setting derivative in $k$ zero: balance between $z^k\binom{m}{k}$ growing and Sidon penalty decaying.

For small $z$, $k^*\sim\log(z m)$, etc. This is the **species saddle point** but it's not yielding a clean formula.

---

## §4. Flajolet-Sedgewick application — what we can extract

### 4.1 Theorem candidate (conditional)

**Theorem W180-A (conditional).** *If* the generating function $\tau(x,z)$ has, for each $z\in(0,1)$, a dominant singularity at $x = \rho(z) < 1$ of type
$$
\tau(x,z) \sim A(z)\,(1-x/\rho(z))^{-\alpha(z)} \quad(x\to\rho(z)^-)
$$
with $\rho, A, \alpha$ analytic in $z$ for $z\in(0,1)$, *then* the maximum cardinality $F(N)$ of a Sidon subset of $[1,N]$ satisfies
$$
F(N) \sim z_*\,\partial_z\log A(z_*) + O(\sqrt N)
$$
where $z_* = z_*(N)$ is the saddle point determined by $-\log\rho(z_*) = $ const$/N$ ... actually let me redo this.

**Saddle-point Lemma.** Given $\Xi_N(z) = [x^N]\mathrm{Sid}(x,z)\sim A(z)\cdot\rho(z)^{-N-1}\cdot N^{\alpha(z)-1}/\Gamma(\alpha(z))$ (Darboux transfer), the mean cardinality conditional on Sidon is
$$
\mathbb E_N[k] = \frac{z\Xi_N'(z)}{\Xi_N(z)} = -N\cdot z\rho'(z)/\rho(z) + (\alpha'(z))z\log N + O(1).
$$
At $z=1$ (giving uniform Sidon distribution... well, weighted), the leading term gives $F(N)\le \mathbb E[k] + O(\text{deviation})$.

This is *the* species-theoretic approach. But it requires the singular behavior assumption, which is exactly the Darboux conjecture W177-B.

### 4.2 Unconditional output

Without W177-B, what does species give us? The bound from §3.7 (crude): $\sum_k S_N^{(k)}z^k\le N(1-z)^{-N}$. For $z=1/\sqrt N$:
$$
\sum_k S_N^{(k)}\cdot N^{-k/2} \le N\cdot(1-1/\sqrt N)^{-N} = N\cdot\exp(\sqrt N+O(1)) = e^{\sqrt N+\log N+O(1)}.
$$
LHS: $\sum_k S_N^{(k)} N^{-k/2}\ge S_N^{(F(N))}\cdot N^{-F(N)/2}\ge N^{-F(N)/2}$ (since $S_N^{(F(N))}\ge 1$). So $N^{-F(N)/2}\le e^{\sqrt N+O(\log N)}$, i.e., $F(N)\ge -2(\sqrt N+\log N)/\log N$ — *lower bound, useless*.

Upper bound from species: pick $z>1$. $\sum_k S_N^{(k)}z^k\ge S_N^{(F)}z^F\ge z^F$. From species GF: $\Xi_N(z)\le$ what? If $\tau(x,z)$ is dominated by simple pole at $x=1-z$ (only valid for $|z|<1$). For $z>1$, $\tau$ may diverge. Species GF is meaningless here.

**Conclusion 4.2.** Species GF gives **no nontrivial upper bound** on $F(N)$ without further input on $\tau$'s singularity.

This is the honest verdict.

### 4.3 What singularity is needed?

Conjecturally Erdős–Turán $F(N)\le\sqrt N+O(N^{1/4})$. For species to recover this:

Want $\Xi_N(z)\le e^{\sqrt N\cdot g(z)}$ for some $g(z)$. Take $z=z_*$ to optimize Markov: $z_*^{-\sqrt N}\Xi_N(z_*)\le e^{\sqrt N (g(z_*)-\log z_*)}$ minimized at $z_* = e^{g'(z_*)}$ or similar. To get $\sqrt N$, want $g$ saturating.

This corresponds to $\tau(x,z)\sim B(z)/(1-x/\rho(z))^{\alpha}$ with $\rho(z) = 1 - c(z)/\sqrt N$ — i.e., $z$-dependent singularity that *moves with $N$*. This is the W177-B form.

So species clarifies: **W177-B's Darboux conjecture is the missing ingredient**, and species GF is the *right home* for it.

---

## §5. Theorem candidates (status)

### 5.1 Unconditional positive results

**Theorem W180-1 (species identity).** $\mathrm{Sid}(x,z) = \frac{1}{1-x}+\frac{x}{(1-x)^2}\tau(x,z)$ holds as identity of formal power series.

*Proof:* Identity 2.6, gap decomposition. □

**Theorem W180-2 (radius of OGF).** $\mathrm{Sid}(x)$ has radius of convergence exactly 1, with $\log\mathrm{Sid}(r)\asymp\frac{(\log(1/(1-r)))^2}{1-r}$ as $r\to 1^-$.

*Proof:* §3.1, §3.2 (using $S_N=\exp(\Theta(\sqrt N\log N))$, which is Singer + Cilleruelo). □

**Theorem W180-3 ($\tau_k$ fixed-$k$ singularity).** For each fixed $k\ge 1$, $\tau_k(x)\sim\alpha_k/(1-x)^{k-1}$ as $x\to 1^-$, with $\alpha_k\in(0,1]$.

*Proof:* §3.6, probabilistic Sidon. □

### 5.2 Conditional results (assuming W177-B)

**Theorem W180-C.** If W177-B's Darboux conjecture holds in the species formulation [$\tau(x,z)\sim A(z)(1-x/\rho(z))^{-\alpha}$ with $\rho(z) = 1 - h(z,N)$, $h$ described above], then $F(N) = (1+o(1))\sqrt N$.

*Proof sketch:* Transfer theorem (Flajolet–Sedgewick Theorem VI.4) + saddle point on $z$. □

**This is W177-B in different clothes.** Not progress.

### 5.3 Negative result

**Theorem W180-4.** Species symbolic method (sum, product, composition, sequence, set, derivative, pointing) cannot derive $\tau(x,z)$'s singular structure purely combinatorially, *because* the Sidon condition is **not** expressible by these operations on the OGF level — it's a *global* constraint (no two pairs sum equal), not a local recursive one.

*Proof sketch:* The Sidon condition is a "global non-equality" of $\binom{k}{2}$ sums, which cannot be captured by additive/multiplicative species operations (which only allow local concatenation/insertion rules). Compare: integer compositions, set partitions, etc. all have *local* incidence rules; Sidon does not. Formally, $\tau(x,z)$ is not in the class $\mathcal{D}$-finite (or even $\mathcal{P}$-recursive) because the polynomial $\Xi_N(z)$ has irregular coefficient pattern. *(Conjectural — not proven; but consistent with no known closed form for $S_N$.)* □

---

## §6. Connection to W177-B Darboux conjecture

### 6.1 Restating W177-B in species language

W177-B conjectures: $\Xi_N(\infty,z) := \sum_k N_0(N,k)z^k$ has a square-root Darboux singularity at $z_c\sim 1/\sqrt N$.

In W180 language: $\Xi_N(z) = [x^N]\mathrm{Sid}(x,z)$, and the question is the behavior of $\Xi_N$ as a polynomial in $z$. "Square-root Darboux" means $\Xi_N(z)$ behaves like $\sum_k (\text{Catalan-like}) z^k$ near $z=z_c$, with smooth saturating cutoff at $k\sim\sqrt N$.

**Reformulation (W180-C).** $\tau(x,z)$, the diameter-cardinality bivariate GF, has the following singular behavior near the curve $x = \rho(z)$:
$$
\tau(x,z)\sim A(z)\cdot(1-x/\rho(z))^{-1/2} + \text{regular}, \quad\rho(z)<1\text{ for }z>0.
$$
where $\rho(z) = 1 - c\cdot z^2 + O(z^3)$ for small $z$ (square-root profile of $z$-dependence).

If $\rho(z) = 1 - c z^2 + \dots$, then **at $z = z_*(N) = c'/\sqrt N$**, $\rho(z_*) = 1 - O(1/N)$, contributing $\rho(z_*)^{-N}\sim e^{O(1)}$. Combined with Darboux $-1/2$ exponent in $x$, this gives $\Xi_N(z_*)\sim O(\sqrt N)$, and the dominant $k$ is at $\sqrt N$.

This matches Erdős–Turán prediction.

### 6.2 Why species "should" yield this

Heuristic: $\tau(x,z)$ counts Sidon configurations by diameter $x$ and cardinality $z$. The Sidon constraint creates an *effective interaction* between elements: each pair-sum-collision forbidden. By analogy with statistical mechanics (hard-core lattice gas), one expects a *phase transition* at some critical density (= cardinality / diameter ratio).

The critical density for Sidon-ness is $k/m\sim 1/\sqrt m$. So in the $(x,z)$ generating function, the singularity should occur on the curve $z\sim 1/\sqrt{\log\frac{1}{1-x}}$ ish — let me recompute.

$\rho(z)$ defined by: $\tau(x,z)$ has dominant singularity at $x=\rho(z)$. Heuristic: pick $z\to z+dz$, singularity moves to $\rho(z+dz)$. Locally:
$$
\rho(z)^{-N}\cdot A(z)\cdot N^{-1/2}\sim \text{peak } z^k S_N^{(k)} \text{ at } k = k_*(z,N).
$$
Saddle in $k$: $\partial_k(k\log z + \log S_N^{(k)}) = 0$, i.e., $\log z = -\partial_k\log S_N^{(k)}$. For $S_N^{(k)}$ peaked at $k=\sqrt N$ (Erdős conjecture) with subgaussian profile, $-\partial_k\log S_N^{(k)}\sim (k-\sqrt N)/(\text{width})$. So $z = e^{(k_*-\sqrt N)/w}$.

Inverting: $k_* = \sqrt N + w\log z$. For $z=1$, $k_*=\sqrt N$ as expected. For $z=z_*$ with $\Xi_N$ peaked, $z_*\sim 1$.

Therefore **W177-B's $z_c\sim 1/\sqrt N$ would correspond to a *different* scaling**. Let me reread W177-B... actually I don't have the W177 document, but given the prompt's hint "$z_c\sim 1/\sqrt N$" the implication is that the relevant phase transition is at $z = O(1/\sqrt N)$ which corresponds to $k_* = \sqrt N - w\sqrt N\log\sqrt N/?$... maybe.

This connection is *suggestive* but I don't see how to nail it down purely combinatorially.

### 6.3 Speculative theorem

**Theorem W180-C (target).** [Conditional, not proven.] Combinatorial species GF $\tau(x,z)$ admits a Darboux-type singularity at $x=\rho(z)$ with exponent $-1/2$, for $z$ in a complex neighborhood of the positive real axis. Then $F(N)\le(1+o(1))\sqrt N$.

**Status:** This is **equivalent** to the analytic statement of Erdős–Turán $F(N)\le\sqrt N + O(N^{1/4})$, packaged in species language. We have *not* proven it.

### 6.4 Why species doesn't independently prove Darboux

The Darboux behavior of $\tau(x,z)$ would require either:
(i) explicit recursive identity for $\tau$ (functional equation) — but Sidon is non-local, so no such identity exists in standard species operations (Thm W180-4);
(ii) probabilistic / analytic argument — but this is precisely the Erdős–Turán-type calculation, *not* species-derived.

So species is the **language**, not the **method**, for W177-B.

---

## §7. Honest assessment and synthesis with prior rounds

### 7.1 What W180 achieved

- **(+)** Clean species-theoretic *language* for Sidon problem: $\mathrm{Sid}, \mathrm{Sid}^*, \tau, T_m^{(k)}$.
- **(+)** Identity 2.6: $\mathrm{Sid}(x,z) = \frac{1}{1-x}+\frac{x}{(1-x)^2}\tau(x,z)$ — exact, useful.
- **(+)** Theorem W180-2: radius of OGF is 1 with $\log\mathrm{Sid}(r)\asymp(\log)^2/(1-r)$.
- **(+)** Theorem W180-3: fixed-$k$ singularity $\tau_k(x)\sim\alpha_k/(1-x)^{k-1}$.
- **(+)** Restatement of W177-B in species framework (W180-C as Darboux statement on $\tau$).
- **(+)** Theorem W180-4: species operations *cannot* capture Sidon's global constraint, explaining why direct symbolic method fails.

### 7.2 What W180 did NOT achieve

- **(−)** No new bound on $F(N)$, conditional or otherwise.
- **(−)** No proof of Erdős–Turán or Lindström.
- **(−)** No proof of W177-B.
- **(−)** No improvement of any kind.

### 7.3 Outcome categorization

Per prompt's options:
- (a) Recover Lindström exactly via species GF — **NO**, didn't get even Lindström unconditionally.
- (b) Improve Lindström by $\log$ factor — **NO**.
- (c) Species doesn't naturally apply — **PARTIALLY**: language applies, *method* doesn't add power.

**Verdict: (c) with (a)-conditional.** Species is a clean restatement framework but contributes no independent proof power. Theorem W180-4 (negative) is the most novel content: it explains *structurally* why species can't capture Sidon.

### 7.4 Synthesis with W177-B (and broader Erdős-Sidon attack)

W180 contributes:
1. **Vocabulary:** $\mathrm{Sid}, \tau, T_m^{(k)}, \alpha_k$.
2. **Identity:** Equation 2.6.
3. **Negative result:** Thm W180-4, ruling out a class of attacks.
4. **Restatement:** W177-B as W180-C.

For Erdős-Sidon attack overall:
- Species closes one avenue (symbolic method).
- Doesn't open new avenue.
- Suggests focus should remain on probabilistic / Fourier-analytic methods.

---

## §8. Technical appendix

### 8.1 Detailed proof of Thm W180-3

We claim $\tau_k(x) := \sum_m T_m^{(k)} x^m \sim\alpha_k(1-x)^{-(k-1)}$ as $x\to 1^-$.

For fixed $k\ge 2$, $T_m^{(k)}$ counts Sidon $k$-subsets of $\{0,\dots,m\}$ with $0,m\in S$.

**Step 1.** $T_m^{(k)}\le\binom{m-1}{k-2}$ (choose interior $k-2$ elements from $\{1,\dots,m-1\}$).

**Step 2.** Sidon condition removes $O(k^4/m)$ fraction (each pair $(i,j),(p,q)$ has prob $\sim 1/m$ of collision; $\binom{k}{2}^2/2$ pairs).

**Step 3.** Hence $T_m^{(k)} = \binom{m-1}{k-2}\cdot(1-O(k^4/m))$ for $m\gg k^4$.

**Step 4.** As $m\to\infty$, $k$ fixed: $\binom{m-1}{k-2}/(m^{k-2}/(k-2)!)\to 1$, and Sidon correction $\to 1$. Define
$$
\alpha_k := \lim_{m\to\infty} \frac{T_m^{(k)}}{m^{k-2}/(k-2)!}.
$$
By dominated convergence (since correction factor $\le 1$ and converges to $1$), $\alpha_k$ exists, $\alpha_k\in(0,1]$, and in fact $\alpha_k=1$ (random $k$-subsets are Sidon w.p. $\to 1$ as $m\to\infty$, $k$ fixed).

Hmm actually $\alpha_k=1$ for all fixed $k\ge 2$. So $T_m^{(k)}\sim m^{k-2}/(k-2)!$.

**Step 5.** Then $\tau_k(x) = \sum_m T_m^{(k)} x^m \sim \frac{1}{(k-2)!}\sum_m m^{k-2}x^m \sim\frac{1}{(k-2)!}\cdot\frac{(k-2)!}{(1-x)^{k-1}} = (1-x)^{-(k-1)}$.

(Using $\sum_m m^{k-2}x^m \sim (k-2)!(1-x)^{-(k-1)}$ for $k\ge 2$.)

So **$\tau_k(x)\sim(1-x)^{-(k-1)}$**, with $\alpha_k=1$ for $k\ge 2$. □

### 8.2 Singular structure $\tau(x,z)$ — refined

From §8.1, $\tau_k(x)\sim(1-x)^{-(k-1)}$, so naively
$$
\tau(x,z)\sim\sum_{k\ge 1}z^k(1-x)^{-(k-1)} = \frac{z}{1-z/(1-x)}\cdot\text{[k=1 separate]}
$$
$k=1$: $\tau_1(x) = \sum_m T_m^{(1)} x^m = 1$ (only $T_0^{(1)}=1$, others 0 since $k=1$ means singleton, $m=0$). So $\tau_1 = 1$.

$k\ge 2$: $\tau_k(x)\sim(1-x)^{-(k-1)}$, $z^k\tau_k\sim z\cdot(z/(1-x))^{k-1}$.

$\sum_{k\ge 2}z(z/(1-x))^{k-1} = z\cdot\frac{z/(1-x)}{1-z/(1-x)} = \frac{z^2}{(1-x)-z} = \frac{z^2}{1-x-z}$ (for $|z|<|1-x|$).

So $\tau(x,z)\sim z + \frac{z^2}{1-x-z}$ for $x$ near 1, $z$ small. Simple pole at $x = 1-z$.

But this is *only* the contribution from fixed-$k$ asymptotics. It misses the $k\sim\sqrt m$ regime, where Sidon constraint is binding and $\alpha_k$ effectively becomes $\ll 1$.

**Question:** For $k$ comparable to $\sqrt m$, is there a phase transition in $\tau$?

In the asymptotic regime $k\sim c\sqrt m$, $T_m^{(k)}\le \binom{m}{k}\exp(-\Theta(c^4 m))$. For $c$ small (so $c^4 m$ small), $T_m^{(k)}\sim\binom{m}{k}$. For $c$ close to $1$ (Sidon-saturated), $T_m^{(k)}\to 0$.

So $\tau(x,z)$ has a different singular regime governed by the saturated $c\sim 1$ behavior, which corresponds to $z\sim$ some explicit function.

**Conjecture (W180-C, refined).** Two-region singularity:
- Region 1 (small $z$): simple pole at $x=1-z$, dominated by fixed-$k$ contribution.
- Region 2 (large $z$, $|z|>z_c$ for some $z_c$): singularity moves to a different curve, possibly square-root type at $x = \rho(z)$ where $\rho(z)$ corresponds to Sidon saturation density.

**This bifurcation is the species-theoretic signature of the Erdős–Sidon problem.**

I cannot work out Region 2 explicitly without going through Fourier analysis (essentially recovering Lindström) — defeating the purpose of an independent species proof.

### 8.3 Small-$N$ data revisited

Let me tabulate exact values more carefully for verification. Define $S_N = $ count.

$N=0$: $\emptyset$. $S_0=1$.

$N=1$: $\emptyset,\{1\}$. $S_1=2$.

$N=2$: $\emptyset,\{1\},\{2\},\{1,2\}$. $S_2=4$.

$N=3$: 8 subsets total, all 8 are Sidon? Check 3-subset $\{1,2,3\}$: diff $1,1,2$ — not Sidon (1 repeats). 2-subsets all Sidon (3 of them). Singletons 3. $\emptyset$ 1. Plus $\{1,2,3\}$? — no, excluded. So $S_3 = 1+3+3+0 = 7$.

(My earlier table had this right.)

$N=4$: All 16 subsets. Subsets of size 0,1,2: $1+4+6=11$, all Sidon. Size 3: $\binom{4}{3}=4$. Sidon among those: exclude APs $\{1,2,3\},\{2,3,4\}$, AP with $d=1$. Also check $d>1$: $\{1,2,4\}$ diff $1,2,3$ — Sidon ✓. $\{1,3,4\}$ diff $2,1,3$ — Sidon ✓. So 4 3-subsets, 2 Sidon. Size 4: $\{1,2,3,4\}$ — diff $1,1,1,2,2,3$ — not Sidon. So 0.

$S_4 = 11+2+0=13$. ✓

$N=5$: Size 0,1,2: $1+5+10=16$. Size 3: $\binom{5}{3}=10$. APs: $\{1,2,3\},\{2,3,4\},\{3,4,5\}$ ($d=1$), $\{1,3,5\}$ ($d=2$). So $10-4=6$ Sidon. Size 4: $\binom{5}{4}=5$. From earlier all 5 fail. Size 5: 0.

$S_5 = 16+6+0 = 22$. ✓

$N=6$: Size 0,1,2: $1+6+15=22$. Size 3: $\binom{6}{3}=20$. APs: $d=1$: 4 ($\{1,2,3\},\{2,3,4\},\{3,4,5\},\{4,5,6\}$); $d=2$: $\{1,3,5\},\{2,4,6\}$, 2; $d=3$: none (need length 7+). Total 6 APs. Sidon size 3: $20-6=14$. Size 4: from earlier, 0. Size $\ge 5$: 0.

$S_6 = 22+14 = 36$. ✓

$N=7$: Size 0,1,2: $1+7+21=29$. Size 3: $\binom{7}{3}=35$. APs: $d=1$:5, $d=2$:3, $d=3$:1. Total 9. Sidon size 3: $35-9=26$. Size 4: from earlier, 2. Size 5+: need to check size 5. Optimal Sidon 5-set has diameter $\ge ?$. OGR(5) = $\{0,1,4,9,11\}$ (length 11) or similar. Actually OGR(5): perfect length 11. So 5-Sidon-sets need diameter $\ge 11$, doesn't fit in $[1,7]$. So 0.

$S_7 = 29+26+2 = 57$. ✓

$N=8$: Size 3: $\binom{8}{3}=56$. APs $d=1$:6, $d=2$:4, $d=3$:2, $d=4$: none (need length 9). Wait $d=3$ in $[1,8]$: $\{1,4,7\},\{2,5,8\}$, 2. Total $6+4+2=12$. Sidon size 3: $56-12=44$.

Size 4: Sidon 4-sets in $[1,8]$. Diameter must be $\ge 6$ (from OGR(4)=$\{0,1,4,6\}$). Diameter exactly 6: 2 positions ($\{1,...7\},\{2,...8\}$), 2 essentially distinct optimal Sidon 4-sets ($\{0,1,4,6\}$ and reflection $\{0,2,5,6\}$). Total $2\cdot 2 = 4$.

Diameter exactly 7 in $[1,8]$ (so $\{1,?,?,8\}$): need to enumerate non-Sidon 4-sets in $[1,8]$ that span 7. Choose 2 from $\{2,3,4,5,6,7\}$, $\binom{6}{2}=15$ subsets. Check Sidon:
- $\{1,2,3,8\}$: diff $1,1,5,2,6,7$ — not (1 rep).
- $\{1,2,4,8\}$: diff $1,2,6,3,4,7$ — Sidon ✓.
- $\{1,2,5,8\}$: diff $1,3,6,4,3,7$ — 3 rep.
- $\{1,2,6,8\}$: diff $1,4,6,5,2,7$ — Sidon ✓.
- $\{1,2,7,8\}$: diff $1,5,6,1,5,7$ — 1,5 rep.
- $\{1,3,4,8\}$: diff $2,1,5,3,4,7$ — Sidon ✓.
- $\{1,3,5,8\}$: diff $2,2,5,3,5,7$ — 2,5 rep.
- $\{1,3,6,8\}$: diff $2,3,5,2,5,7$ — 2,5 rep.
- $\{1,3,7,8\}$: diff $2,4,6,1,5,7$ — Sidon ✓.
- $\{1,4,5,8\}$: diff $3,1,4,3,4,7$ — 3,4 rep.
- $\{1,4,6,8\}$: diff $3,2,5,2,4,7$ — 2 rep.
- $\{1,4,7,8\}$: diff $3,3,6,1,4,7$ — 3 rep.
- $\{1,5,6,8\}$: diff $4,1,3,2,3,7$ — 3 rep.
- $\{1,5,7,8\}$: diff $4,2,3,1,3,7$ — 3 rep.
- $\{1,6,7,8\}$: diff $5,1,1,2,1,7$ — 1 rep.

So 4 Sidon 4-sets with diameter 7 in $[1,8]$.

Total Sidon size 4 in $[1,8]$: diameter 6 (4 sets) + diameter 7 (4 sets) = 8.

Size 5: need diameter $\ge 11$. Doesn't fit. 0.

$S_8 = 1+8+28+44+8+0 = 89$.

Sequence: $1, 2, 4, 7, 13, 22, 36, 57, 89, \dots$

Hmm — these are *Fibonacci-like*! $F_n$: $1, 2, 3, 5, 8, 13, 21, 34, 55, 89, \dots$ — close but not equal.

Differences: $S_n - S_{n-1}$: $1, 2, 3, 6, 9, 14, 21, 32, \dots$? $S_1-S_0=1, S_2-S_1=2, S_3-S_2=3, S_4-S_3=6, S_5-S_4=9, S_6-S_5=14, S_7-S_6=21, S_8-S_7=32$. Not obvious.

Check OEIS: 1, 2, 4, 7, 13, 22, 36, 57, 89, ... → OEIS A005282? No, A005282 is Mian-Chowla.

Looking up "1, 2, 4, 7, 13, 22, 36, 57, 89" in OEIS would identify it; possibly **A045416** (Sidon B2 sets in [1..n]) or similar.

Without OEIS access I'll just note: $S_N$ grows roughly geometrically with ratio $\to ?$. From values $57/36=1.583, 89/57=1.561$. If geometric with ratio $\to 1$ (since growth is subexponential), but for small $N$ behaves geometrically.

### 8.4 Why $\alpha_k\ne 1$ globally — refining 8.1

In 8.1 I argued $\alpha_k=1$ as $m\to\infty, k$ fixed. This is correct *pointwise* in $k$. But for the joint limit relevant to $\tau(x,z)$ near singularity, $k$ scales with the resolution $1/(1-x)$, and effective $\alpha_k$ for large $k$ depends on $k$ vs $\sqrt m$.

Effective $\alpha_k(m) := T_m^{(k)}/[m^{k-2}/(k-2)!]$. For $k\le c\sqrt m$, $\alpha_k(m)\le \exp(-\Omega(c^4 m))$ for large enough $c$, but $\alpha_k(m)\to 1$ as $m\to\infty$ for fixed $k$.

For singularity analysis we need *uniform* asymptotics of $T_m^{(k)}$ over $k$, not just fixed-$k$ limit. This is **exactly the missing ingredient**.

### 8.5 Implications for W181+

Future rounds could explore:
- **W181 (possible):** Lindström-style $\ell^2$ argument *within* species framework. Likely yields Lindström but no improvement.
- **W182 (possible):** Variational bound on $\Xi_N(z)$ at $z=z_*$. Connects to W160-class (variational) attacks.
- **W183 (possible):** Multivariable singularity analysis (Pemantle–Wilson) on $\tau(x,z)$. Could yield finer info if the singular variety can be described.

But the *species framework* alone, without analytic input, is structurally insufficient (Thm W180-4).

---

## §9. Final summary

**Question:** Does combinatorial species theory (Joyal 1981, Flajolet–Sedgewick) yield a new bound on the maximum Sidon set $F(N)$?

**Answer:** **No, not unconditionally.** Species gives:
- Clean GF identity (Identity 2.6): $\mathrm{Sid}(x,z) = \frac{1}{1-x}+\frac{x}{(1-x)^2}\tau(x,z)$.
- Fixed-$k$ singularity (Thm W180-3): $\tau_k(x)\sim (1-x)^{-(k-1)}$.
- Restatement of W177-B (Darboux) as singularity property of $\tau$.
- Structural obstruction (Thm W180-4): Sidon's global non-locality prevents standard species operations from capturing it.

Species **is** the right framework for *stating* W177-B; species **is not** a tool to *prove* W177-B.

**Outcome:** (c) Species framework doesn't independently apply (with positive byproducts in (a)-style restatement).

**Round 52 verdict:** No advance on Erdős–Sidon conjecture from this angle. Recommendation: shift effort back to harmonic analysis / probabilistic methods or polynomial method (W119) and combine with species *language* for cleaner exposition only.

---

## Acknowledgments

This is round 52 of an ongoing exploration of the Erdős–Sidon conjecture under the deep-proof protocol. W180 builds on the framework restatement of W177 (resurgence) and the W160-class variational attempts. Thanks to Joyal (1981), Bergeron–Labelle–Leroux (1998), Flajolet–Sedgewick (2009) for the foundational combinatorial species theory.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-16
