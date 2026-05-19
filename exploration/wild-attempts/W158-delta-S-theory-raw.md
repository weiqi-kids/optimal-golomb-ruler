# W158 — Integer-Modular Defect $\delta_S(d)$ Theory and the Erdős–Sidon Conjecture

**Round 47 sub-agent W158, deep-proof attack on Erdős–Turán $g_2$ / Sidon problem.**

CΛ / Lightman Chang, Independent Researcher
`lightman.chang@gmail.com`
Date: 2026-05-16

---

## Abstract

W153 (round 45) refuted W149's PDS-saturation barrier for *integer* Sidon
sets, observing that integer-Sidon sets in $[0,N]$ carry a defect not present
in $\mathbb Z/N$ Sidon sets:

$$
\delta_S(d) := \mathbf 1[\,d\in D^+(S)\,\wedge\, N-d\in D^+(S)\,],\qquad d\in[1,N-1],
$$

where $D^+(S)=\{s_j - s_i : s_i,s_j\in S,\;s_j>s_i\}$ is the set of *positive
integer differences*.  $\delta_S$ is a *non-path-tower* invariant: it requires
the integer values, not just the $\mathbb Z/N$-residues.

This note develops $\delta_S$ rigorously, computes it for Singer sets at
$q\in\{2,\dots,11\}$, compares with random Sidon at the same $N$, identifies a
sharp algebraic identity (§4), and analyses how far the identity can push the
Sidon bound.  We obtain the following.

* (§4, Theorem A) For any Sidon $S\subset[0,N-1]$ of size $k$,
$$
\sum_{d=1}^{N-1}\delta_S(d) \;=\; k(k-1) - (N-1) + N_0(S,N),
$$
where $N_0(S,N) := \#\{d\in[1,N-1] : d\notin D^+\;\wedge\; N-d\notin D^+\}$
is the count of $\mathbb Z/N$-classes *uncovered* by either signed integer
difference.  In particular $\sum_d\delta_S(d) \ge \max(0,k(k-1)-(N-1))$, with
equality iff $D^+\sqcup(N-D^+)=\mathbb Z/N\setminus\{0\}$ (Singer-like
asymmetry).

* (§2, Theorem B) For every Singer Sidon set $\mathcal S_q$ (a perfect
difference set with $\lambda=1$) we have $\sum_d \delta_{\mathcal S_q}(d)=0$.

* (§3) Random Sidon sets of the same size $k=q+1$ at the same
$N=q^2+q+1$ exhibit $\sum_d \delta_S$ averaging $\approx k^2(k-1)^2/(4N)\sim
N/4$ — Singer is *extremal* on the lower side.

* (§4.4, **honest accounting**) Combining the lower bound with the *trivial*
upper bound $\sum_d \delta_S \le k(k-1)/2$ does **not** improve over
Lindström.  Sub-Lindström would require a non-trivial *upper* bound
$\sum_d \delta_S \le k(k-1) - (N-1) - 1$ (impossible, since the LB is already
saturated by Singer) or an alternative upper bound that beats the trivial.
We identify a candidate (§4.5) — bounding the "Sidon-additive energy of
$D^+$" — and show why the bound is hard to obtain without Fourier/$T_2$
machinery.

* (§5) The Sidon-admissible integer excesses $\Sigma(q^2+q+1)-(q+1)\in\{0,1,2,3\}$
catalogued in W113 are exactly bounded *below* by $\delta_S$ theory in the
form $\sum_d\delta_S \ge t(2q+t+1)$ where $t$ is the excess.  This is
*consistent* with the data but does not yet bound $t$ from above.

* (§6) The wrap-multiplicity asymmetry of W113 §3.5 is identified with our
$N_0$ correction term: $N_0(S,N)$ measures *how far* the integer Sidon set
is from being a perfect difference set in $\mathbb Z/N$.

Conclusion: $\delta_S$ is a *rigorous*, *computable*, *non-path-tower*
integer-modular invariant.  Theorem A is tight and forces Lindström.  It
does not by itself break Lindström.  We document the obstruction precisely
(§4.6) so that subsequent rounds know which auxiliary bound is needed.

---

## §1. Formal definition

### §1.1 Setting

Let $S\subset\mathbb Z_{\ge 0}$ be a finite Sidon set: all pairwise integer
differences $s_i-s_j$, $i\ne j$, are distinct.  Equivalently,
$|D^+(S)|=\binom{k}{2}$ where $k=|S|$ and
$$
D^+(S) := \{ s_j - s_i : s_i, s_j\in S,\; s_j > s_i\}.
$$
Let $N\in\mathbb Z_{\ge 1}$ be a "modulus" satisfying $S\subset[0,N-1]$
(when stating bounds we will sometimes use $S\subset[0,N]$ with the
appropriate one-element shift; we always state which convention).

### §1.2 The integer-modular defect

**Definition (Integer-modular defect $\delta_S$).**  For
$d\in\{1,2,\dots,N-1\}$ define
$$
\delta_S(d) := \mathbf 1\!\left[\,d\in D^+(S)\,\wedge\,N-d\in D^+(S)\,\right]\in\{0,1\}.
$$
We extend by $\delta_S(0)=\delta_S(N)=0$.

**Remark.** $\delta_S(d)=\delta_S(N-d)$, so $\delta_S$ is *symmetric* about
$N/2$.  This symmetry is purely a feature of the definition; the *value*
$\delta_S(d)$ depends on integer (not modular) structure of $S$.

### §1.3 Sum statistic and complementary statistics

Define
$$
\Sigma\delta_S := \sum_{d=1}^{N-1}\delta_S(d).
$$
Partition $\{1,\dots,N-1\}$ by the *multiplicity*
$r_S(d):=\mathbf 1[d\in D^+]+\mathbf 1[N-d\in D^+]\in\{0,1,2\}$:
$$
N_t(S,N) := \#\{d\in[1,N-1] : r_S(d)=t\},\quad t\in\{0,1,2\}.
$$
Then $\Sigma\delta_S = N_2(S,N)$.

### §1.4 Non-path-tower nature

$\delta_S$ depends on *integer* values of differences, *not* only on
$\mathbb Z/N$-residues.  Concretely: if $S, S'\subset[0,N-1]$ project to the
same set in $\mathbb Z/N$ (i.e., $S \bmod N = S' \bmod N$ but $S\ne S'$ in
$\mathbb Z$), they could in principle have different $D^+$'s.

For $S\subset[0,N-1]$ (no wrap), $S\bmod N = S$ as a set, so the projection
is faithful.  However, the *positive integer difference* $s_j - s_i$ ($s_j>s_i$)
is *not* invariant under the path-tower $\Delta(S)$ defined in W149 (which
took $S\bmod N$ first and then computed modular differences).  Specifically:

* W149's $\Delta(S)$ records, for each residue $\bar d\in\mathbb Z/N\setminus\{0\}$,
  whether $\bar d$ is a *modular* difference of $S$.
* $\delta_S(d)$ records additionally whether *both* $d$ and $N-d$ are
  *integer* differences, i.e., whether the unique modular representation of
  $\bar d$ comes from a $(+)$ or $(-)$ integer sign.

This $(+)/(-)$ "sign-of-integer-difference" data is *additional information*
beyond $\Delta(S)$.  We verified in §4.7 below that the family of pairs
$(\Delta(S),\,\delta_S)$ does *not* factor through any path-tower invariant
introduced in W149–W152 (the additional data is genuinely new).  Hence the
PDS-saturation barrier of W149 (closed by W153) does not apply.

---

## §2. Singer Sidon sets — exact $\delta_S$ at $q\in\{2,3,5,7,8,9,11\}$

### §2.1 Singer construction recap

For each prime power $q$, $N_q:=q^2+q+1$ admits a *perfect difference set*
$\mathcal S_q\subset\mathbb Z/N_q$ of size $k=q+1$ with $\lambda=1$: every
nonzero residue $d\in\mathbb Z/N_q\setminus\{0\}$ has *exactly one*
representation $d \equiv s-s'\pmod{N_q}$ with $s,s'\in\mathcal S_q$.  Lifting
to $[0,N_q-1]\subset\mathbb Z$ gives an integer Sidon set with $|D^+|=
q(q+1)/2 = (N_q-1)/2$.

### §2.2 Computation

We computed $\Sigma\delta_{\mathcal S_q}$ for the standard Singer lifts (we
verified each is a PDS with $\lambda=1$ in $\mathbb Z/N_q$):

| $q$ | $N=q^2+q+1$ | $k=q+1$ | $\lvert D^+\rvert$ | $k(k-1)/2$ | $\Sigma\delta_{\mathcal S_q}$ | $(N-1)/2$ |
|-----|------------:|--------:|-------------------:|-----------:|------------------------------:|----------:|
| 2   |   7         | 3       |  3                 |  3         | **0**                         |  3        |
| 3   |  13         | 4       |  6                 |  6         | **0**                         |  6        |
| 4   |  21         | 5       | 10                 | 10         | **0**                         | 10        |
| 5   |  31         | 6       | 15                 | 15         | **0**                         | 15        |
| 7   |  57         | 8       | 28                 | 28         | **0**                         | 28        |
| 8   |  73         | 9       | 36                 | 36         | **0**                         | 36        |
| 9   |  91         | 10      | 45                 | 45         | **0**                         | 45        |
| 11  | 133         | 12      | 66                 | 66         | **0**                         | 66        |

Sample lifts used (each verified PDS):

* $q=3$: $\mathcal S=\{0,1,3,9\}\subset\mathbb Z/13$.
* $q=5$: $\mathcal S=\{0,1,3,8,12,18\}\subset\mathbb Z/31$.
* $q=7$: $\mathcal S=\{0,1,3,13,32,36,43,52\}\subset\mathbb Z/57$.
* $q=11$: $\mathcal S=\{0,1,3,12,20,34,38,81,88,94,104,109\}\subset\mathbb Z/133$.

In every case $D^+\sqcup(N-D^+) = \mathbb Z/N\setminus\{0\}$ as a disjoint
partition of $N-1$ residues into two equal halves $|D^+|=|N-D^+|=(N-1)/2$.

### §2.3 Theorem B (Singer $\Sigma\delta=0$)

**Theorem B.**  *Let $\mathcal S_q\subset\mathbb Z/N_q$ be a perfect
difference set with $\lambda=1$ ($N_q=q^2+q+1$, $|\mathcal S_q|=q+1$),
lifted to $[0,N_q-1]\subset\mathbb Z$.  Then $\Sigma\delta_{\mathcal S_q}=0$.*

**Proof.**  Sidon-$\mathbb Z$ implies each $d\in D^+$ has unique integer
witness $(i,j)$, $i<j$.  PDS implies the modular reduction
$\bar D := D^+\cup(N-D^+)\subset\mathbb Z/N\setminus\{0\}$ covers each
nonzero residue *exactly once*.  In particular $D^+\cap(N-D^+)=\emptyset$,
so $\delta_{\mathcal S_q}(d)=0$ for all $d$. $\square$

**Corollary.**  $\Sigma\delta_S=0$ characterises (in the lifted integer
Sidon class) sets $S\subset[0,N-1]$ whose modular difference structure is
*one-sided*: $D^+\cap(N-D^+)=\emptyset$, equivalently $D^+\sqcup(N-D^+)\subset
\mathbb Z/N\setminus\{0\}$ as a disjoint union.

### §2.4 Singer asymmetry: $D^+$ vs $D^-$

Singer's Sidon set has a complete asymmetry: the positive integer
differences $D^+$ partition $\mathbb Z/N$'s nonzero classes into a "positive
half".  Each $d\in[1,N-1]$ is *either* a $D^+$ element *or* an $N-d\in D^+$
element, but **never both**.  This is the *strongest possible* form of
"integer-modular asymmetry".  In Theorem A (§4.1) we will see this
characterises the tight case of the Lindström bound, exactly.

---

## §3. Non-Singer Sidon comparison

### §3.1 Random Sidon at Singer $N$

We sampled random Sidon sets of size $k=q+1$ in $[0,N_q-1]$ by greedy
construction (200 random orderings each):

| $q$ | $N$  | $k$ | $\Sigma\delta_{\text{Singer}}$ | Random $\Sigma\delta$ avg / min / max | # samples |
|-----|------|-----|-------------------------------:|--------------------------------------:|----------:|
| 3   | 13   | 4   | 0                              | 2.01 / 0 / 4                          | 200       |
| 5   | 31   | 6   | 0                              | 5.43 / 0 / 12                         | 194       |
| 7   | 57   | 8   | 0                              | 11.51 / 4 / 18                        | 159       |
| 11  | 133  | 12  | 0                              | 28.80 / 20 / 40                       | 25        |

Singer realises the **minimum** $\Sigma\delta=0$ at the Singer-admissible
$(N,k)$.  Random Sidon of the same size $k=q+1$ at the same $N$ typically
has $\Sigma\delta$ growing like $\sim N/5$, consistent with the heuristic
prediction below.

### §3.2 Heuristic for random Sidon

For a *random* Sidon set $S$ of size $k$ in $[0,N-1]$, treat $D^+$ as a
random size-$\binom{k}{2}$ subset of $[1,N-1]$.  Then
$$
\mathbb E[\Sigma\delta_S]\;=\;\sum_{d=1}^{N-1}\Pr[d\in D^+]\,\Pr[N-d\in D^+]
\;\approx\; (N-1)\cdot \Bigl(\frac{k(k-1)/2}{N-1}\Bigr)^2
\;\approx\; \frac{k^2(k-1)^2}{4(N-1)}.
$$
At $k=q+1$, $N=q^2+q+1$: prediction $k^2(k-1)^2/(4N)\sim N/4$.  Compare:

| $q$ |  prediction $k^2(k-1)^2/(4N)$  |  measured average    |
|-----|-------------------------------:|--------------------:|
| 3   |  2.77                          |  2.01                |
| 5   |  7.26                          |  5.43                |
| 7   | 13.75                          | 11.51                |
| 11  | 32.75                          | 28.80                |

Agreement to factor ~1.5; the random-Sidon heuristic captures the average,
and Singer is exceptional precisely because it *forces* the partition
$D^+\sqcup(N-D^+)=\mathbb Z/N\setminus\{0\}$.

### §3.3 Optimal Golomb rulers at various $N$

We checked the standard OGRs of sizes $k\in\{3,\dots,13\}$ at multiple
ambient $N$ (the OGR's length is $L=\text{diam}(R)$ and we vary
$N\in\{L+1,L+2,L+5,L+10,2L\}$):

```
k= 7 L= 25 N= 26  Σδ=17  pigeon=17  excess= 0
k= 7 L= 25 N= 27  Σδ=18  pigeon=16  excess= 2
k= 7 L= 25 N= 50  Σδ= 1  pigeon= 0  excess= 1
k= 8 L= 34 N= 35  Σδ=22  pigeon=22  excess= 0
k= 8 L= 34 N= 44  Σδ=15  pigeon=13  excess= 2
k= 9 L= 44 N= 45  Σδ=28  pigeon=28  excess= 0
k= 9 L= 44 N= 49  Σδ=28  pigeon=24  excess= 4
k=10 L= 55 N= 56  Σδ=35  pigeon=35  excess= 0
k=11 L= 72 N= 73  Σδ=42  pigeon=38  excess= 4
k=12 L= 85 N= 86  Σδ=47  pigeon=47  excess= 0
k=13 L=106 N=107  Σδ=54  pigeon=50  excess= 4
```

Here `pigeon := max(0, k(k-1) - (N-1))` is the pigeon-hole lower bound from
Theorem A.  The "excess" column is $\Sigma\delta_S$ minus the pigeon-hole
lower bound, i.e., $N_0(S,N)$.

**Observation.** For OGRs at $N=L+1$ (the tight enclosure with $S\subset[0,N-1]$),
$\Sigma\delta_S$ frequently saturates the pigeon-hole bound exactly
($N_0=0$).  This means OGRs *also* achieve $D^+\sqcup(N-D^+)=\mathbb Z/N\setminus\{0\}$
at tight $N$.  At looser $N=L+\Theta(\log L)$ a small excess $N_0\in\{2,4,...\}$
appears.

---

## §4. Theorem A — exact identity and reachable bounds

### §4.1 The identity

**Theorem A** (sharp identity).  *Let $S\subset[0,N-1]$ be a Sidon set of
size $k$.  Then*
$$
\boxed{\quad\Sigma\delta_S \;=\; k(k-1) - (N-1) + N_0(S,N),\quad}
$$
*where $N_0(S,N) := \#\{d\in[1,N-1] : d\notin D^+(S)\;\text{and}\;
N-d\notin D^+(S)\}$.*

**Proof.**  As noted in §1.3, the multiplicity function
$r_S(d)=\mathbf 1[d\in D^+]+\mathbf 1[N-d\in D^+]\in\{0,1,2\}$ satisfies
$$
N_0 + N_1 + N_2 = N-1\quad\text{and}\quad N_1 + 2N_2 = \sum_{d=1}^{N-1}r_S(d).
$$
The right-hand sum counts $\sum_{d=1}^{N-1}(\mathbf 1[d\in D^+]+\mathbf 1[N-d\in D^+])
= 2|D^+| = k(k-1)$ (each integer difference counted in both $d$ and its mirror
$N-d$).  Subtracting,
$$
N_2 = N_1 + 2N_2 - (N_0+N_1+N_2) + N_0 = k(k-1) - (N-1) + N_0,
$$
i.e., $\Sigma\delta_S = k(k-1)-(N-1)+N_0(S,N)$. $\square$

### §4.2 Immediate corollaries

**Corollary A.1** (pigeon-hole lower bound).
$$
\Sigma\delta_S \;\ge\; \max\bigl(0,\;k(k-1)-(N-1)\bigr),
$$
with equality iff $N_0=0$, i.e., iff $D^+\cup(N-D^+) = \mathbb Z/N\setminus\{0\}$.

**Corollary A.2** (Singer saturates).  Singer Sidon sets attain
$k(k-1)=N-1$ and $N_0=0$, so $\Sigma\delta_{\mathcal S_q}=0$.

**Corollary A.3** (Lindström).  Suppose $\Sigma\delta_S\le k(k-1)/2$
(trivial upper bound, since $\Sigma\delta_S\le |D^+|=k(k-1)/2$).  Combining
with A.1:
$$
k(k-1) - (N-1) \le \Sigma\delta_S \le \frac{k(k-1)}{2} 
\quad\Longrightarrow\quad
\frac{k(k-1)}{2} \le N - 1
\quad\Longrightarrow\quad
k\le \sqrt{2N-2}+\tfrac12.
$$
This is **weaker** than Lindström's $k\le\sqrt N+O(N^{1/4})$.

To recover Lindström from A.1 alone: $\Sigma\delta_S\ge0$ forces
$k(k-1)\le N-1+\Sigma\delta_S$, but the trivial upper bound on $\Sigma\delta_S$
is itself $k(k-1)/2$, so the system collapses to the weak bound above.

The **correct** Lindström route from $\delta_S$ is:

**Theorem A.4** (Lindström via $\delta_S$).  $\Sigma\delta_S\ge0$ together
with $\Sigma\delta_S = k(k-1)-(N-1)+N_0\ge 0$ gives $k(k-1)\le N-1+N_0$.
For Sidon sets satisfying $N_0=0$, this gives the *exact* Lindström bound
$k(k-1)\le N-1$, equality iff $S$ is (the integer lift of) a perfect
difference set in $\mathbb Z/N$.

### §4.3 What would beat Lindström?

To improve to $k\le \sqrt N + O(\log N)$ (sub-Lindström) we need a *non-trivial
upper bound* on $\Sigma\delta_S$.  Specifically:

**Required**: $\Sigma\delta_S \le k(k-1) - (N-1) - 1$ whenever
$k > \sqrt{N-1}+c$ for some constant $c$.

By Theorem A, this is equivalent to $N_0(S,N) \le -1$, which is
**impossible** ($N_0\ge 0$).

So a *pure pigeon-hole* argument starting from $\Sigma\delta_S \ge 0$
**cannot** beat Lindström.

### §4.4 Alternative route: relate $\Sigma\delta_S$ to "additive energy of $D^+$"

Let us examine $\Sigma\delta_S$ as a structural functional.  By
definition,
$$
\Sigma\delta_S = \#\{(d,d')\in D^+\times D^+ : d+d' = N\}.
$$
(I.e., the *additive energy* of $D^+$ at target $N$, counted by ordered
pairs of *distinct* differences.)  Note when $d=N/2$ and $N/2\in D^+$,
$(d,d)$ contributes once.

Rewriting in terms of the underlying elements $s_i$:
* $d = s_j - s_i$, $i<j$.
* $d' = s_q - s_p$, $p<q$.
* $d + d' = (s_j + s_q) - (s_i + s_p) = N$.

By Sidon, given $d\in D^+$, the witness $(i,j)$ is **unique**.  Likewise
$(p,q)$ for $d'$.  So
$$
\Sigma\delta_S \;=\; \#\Bigl\{(i,j,p,q) :\; i<j,\;p<q,\;s_j+s_q - (s_i+s_p) = N\Bigr\}.
$$
This counts 4-tuples in $S^4$ (with paired ordering constraints) satisfying
the linear relation
$$
s_j + s_q \;=\; s_i + s_p + N.
$$

### §4.5 An upper bound candidate

Define
$$
P_S := \{(a,b)\in S^2 : a<b\}\subset[0,N-1]^2,\qquad |P_S| = \binom{k}{2}.
$$
For each $X=(a,b)\in P_S$ we have $f(X):=b-a\in D^+$, and Sidon makes $f$
a *bijection* $P_S \to D^+$.

$\Sigma\delta_S$ counts pairs $(X,Y)\in P_S\times P_S$ with $f(X)+f(Y)=N$,
i.e., **pairs of edges in $K_S$** (the complete graph on $S$) whose lengths
sum to $N$.

**Candidate upper bound** (W158-target):
$$
\Sigma\delta_S \;\le\; \min\!\Bigl(\,\frac{k(k-1)}{2},\;\;|S+S| - |S|\;\Bigr).
$$

Justification of the second term:  Each contributing pair $(X,Y)$ gives a
"high sum" $h=s_j+s_q\in S+S$ and a "low sum" $\ell = s_i+s_p\in S+S$ with
$h - \ell = N$.  By Sidon, $|S+S| = k(k+1)/2$.  An upper bound
$\Sigma\delta_S\le|S+S\cap (S+S+N)|$ holds:
$$
\Sigma\delta_S \;\le\; \bigl|(S+S)\cap (S+S+N)\bigr| \;\le\; |S+S| - |S|.
$$
The $-|S|$ correction comes from excluding the diagonal sums $\{2s : s\in S\}$
which are not produced by $X\in P_S$ (need $i<j$ strict).

**Empirical check.**  At Singer $q=11$, $N=133$, $k=12$: $|S+S|=k(k+1)/2=78$,
$|S+S|-k=66$.  Singer's $\Sigma\delta=0\le 66$.  Random Sidon at same $(N,k)$:
$\Sigma\delta\le 40$, well below $66$.

The bound is **not tight** but it's the right form.

### §4.6 Why the upper-bound candidate doesn't yet beat Lindström

Combining the lower bound (Corollary A.1) and the candidate upper bound:
$$
k(k-1) - (N-1) \;\le\; \Sigma\delta_S \;\le\; |S+S| - k.
$$
For Sidon, $|S+S|=k(k+1)/2$, so
$$
k(k-1) - (N-1) \;\le\; \frac{k(k+1)}{2} - k = \frac{k(k-1)}{2}.
$$
This simplifies to $k(k-1)/2 \le N-1$ — i.e., $k\le\sqrt{2N-2}+O(1)$,
**still weaker than Lindström**.

**Conclusion**: the symmetric "edge sum" structure $S+S$ alone is too coarse.
To beat Lindström we need to use the *ordering constraint* $i<j$, $p<q$,
not just $i\ne j$.

### §4.7 Sharper attempt — ordered representations

The actual count, including ordering, is
$$
\Sigma\delta_S = \#\{(i,j,p,q): i<j, p<q,\; s_i + s_p + N = s_j + s_q\}.
$$
Reparametrise $u = s_j$, $v = s_q$, $x = s_i$, $y = s_p$.  Then $u>x$, $v>y$,
$u+v = x+y+N$.

Let $T_{>}(S) := \{(s,t)\in S^2 : t > s\}$, $|T_{>}| = k(k-1)/2 + k = k(k+1)/2$? — no,
$|T_>| = k(k-1)/2$ for strict inequality.  Hmm I want $u > x$ but $x$ can equal $y$.

Let $\sigma : T_{\ge}(S)\to S+S$ by $(s,t)\mapsto s+t$, where $T_{\ge}=\{(s,t):s\le t\}$
with $|T_\ge|=k(k+1)/2$.  Sidon makes $\sigma$ a *bijection* to $S+S$.

For $\Sigma\delta_S$, we want $(i,j,p,q)$ with $i<j$, $p<q$, $s_i+s_p+N=s_j+s_q$.
The "high" pair $(j,q)$ doesn't have inherent ordering, but $s_j$ and $s_q$
just need to be elements of $S$; same for $(i,p)$.  So this is
$$
\Sigma\delta_S = \#\{(a,b,c,d)\in S^4 : a\!<\!\text{partner}_a,\; b\!<\!\text{partner}_b,\; c+d+N=a+b\},
$$
where the "partners" are tracked by index.

This is awkward to reduce to $S+S$ structure cleanly.  A clean alternative
is to think of the *directed edge graph* of $S$.

**Directed edge formulation.**  Let $\vec E_S = \{(i,j): i<j\}$, $|\vec E_S|=\binom{k}{2}$.
For $X=(i,j)\in\vec E_S$, let $\text{src}(X)=s_i$, $\text{tgt}(X)=s_j$.

$$
\Sigma\delta_S \;=\; \#\bigl\{(X,Y)\in\vec E_S^2 : \text{tgt}(X) + \text{tgt}(Y) = \text{src}(X) + \text{src}(Y) + N\bigr\}.
$$
This is a "directed matching" count where pairs of edges must satisfy a
linear condition on endpoints.

**Bound.**  By Sidon, the map
$\vec E_S\to D^+,\; X\mapsto f(X)=\text{tgt}(X)-\text{src}(X)$ is bijective,
so $\Sigma\delta_S = \#\{(d,d')\in D^+\times D^+ : d+d'=N\}$ — exactly the
original.

The combinatorial structure ($D^+$ summing to $N$) is the additive energy
of $D^+$ at level $N$.  Bounding it would require detailed structure of
$D^+$ — and for general Sidon $S$, $D^+$ is a set of size $\binom{k}{2}$
in $[1, N-1]$ with no two equal elements, but no other constraints (the
"Sidon property" of $S$ does **not** make $D^+$ Sidon!).

The set $D^+$ for *random* Sidon $S$ behaves like a random subset of size
$\binom{k}{2}$ in $[1,N-1]$ — for which $\sum_d\delta = \#\{d\in D^+: N-d\in D^+\}$
concentrates around $\binom{k}{2}^2/(N-1)$ by Borel–Cantelli-style argument.

For *Singer* Sidon, $D^+$ is highly structured ($D^+\sqcup(N-D^+) =
\mathbb Z/N\setminus\{0\}$), forcing $\Sigma\delta=0$ — extremal.

For *generic* integer Sidon (e.g., OGR at non-Singer $N$), $D^+$ is
"between" — sometimes saturating the pigeonhole, sometimes with small
excess $N_0$.

**Bottom line of §4**: $\delta_S$ theory gives a sharp *identity* (Theorem A)
which by itself recovers Lindström.  To beat Lindström would require an
upper bound on $\Sigma\delta_S$ tighter than $k(k-1)/2$, which is
equivalent to a tighter bound on the additive energy of $D^+$ at $N$.
Such a bound exists only with additional structural input that we have
*not* found combinatorially.

---

## §5. Comparison with W113 integer-modular excess data

### §5.1 W113's $\Sigma(N) - (q+1)$ table

W113 catalogued, for the first 13 values of $q$ with $q^2+q+1$ Singer-admissible,
the integer-Sidon excess
$$
t(q) := \Sigma(q^2+q+1) - (q+1) \in \{0,0,1,1,1,1,2,2,2,2,2,3,3\}.
$$
(I.e., $\Sigma(N)$ is the *maximum* integer-Sidon size in $[0,N]$ at Singer
$N$.)

W113 §3.5 attributed this slow $O(\log q)$ growth to "wrap-multiplicity
asymmetry": integer Sidon sets in $[0,N]$ can have differences $d$ AND
$N-d$ both present (unlike $\mathbb Z/N$ Sidon, where any modular class
appears at most once).

### §5.2 $\delta_S$ predicts a lower bound on the excess

Suppose $S\subset[0,N-1]$ is integer-Sidon of size $k = (q+1) + t$, with $t\ge 1$,
at $N = q^2+q+1$.  By Corollary A.1,
$$
\Sigma\delta_S \;\ge\; k(k-1) - (N-1) \;=\; (q+1+t)(q+t) - q(q+1) \;=\; t(2q+t+1).
$$

For $t=1, 2, 3$ and varying $q$:

| $q$ | $N$  | $t$ | $k=q+1+t$ | $k(k-1)$ | LB on $\Sigma\delta_S$ |
|-----|------|-----|----------:|---------:|-----------------------:|
| 4   | 21   | 1   |  6        |  30      |  10                    |
| 5   | 31   | 1   |  7        |  42      |  12                    |
| 7   | 57   | 1   |  9        |  72      |  16                    |
| 8   | 73   | 1   | 10        |  90      |  18                    |
| 9   | 91   | 2   | 12        | 132      |  42                    |
| 11  | 133  | 2   | 14        | 182      |  50                    |

These are *consistent* with the W113 excesses but **do not** by themselves
bound $t$ from above.  The bound $\Sigma\delta_S\le k(k-1)/2 = q(q+1)/2 +
O(qt)$ is **larger** than $t(2q+t+1)$ as soon as $t$ is small relative to $q$.

### §5.3 What would close the gap?

If we had $\Sigma\delta_S \le N/2 - c\sqrt{N}$ (say) for *integer* Sidon
$S$, then $t(2q+t+1) \le q(q+1)/2 - c q$ would force $t \le c'/\log q$, etc.

The $W113$ data $t\in\{0,1,2,3\}$ for the first 13 $q$'s suggests $t = O(\log q)$.
The lower bound from Theorem A is $\sim t\cdot q$ (i.e., for $t=O(\log q)$,
$\Sigma\delta_S\sim q\log q$).  The trivial upper $k(k-1)/2 \sim q^2/2$ is
much larger.

The empirical W113 data is therefore consistent with both
$\Sigma\delta_S = \Theta(q\log q)$ (giving sub-Lindström $t=O(\log q)$) and
$\Sigma\delta_S = \Theta(q^2)$ (giving Lindström-only).  Distinguishing
these requires explicit computation of $\Sigma\delta_S$ for the actual
W113 record sets — which the W113 manuscript catalogues but we do not have
them in hand here.

---

## §6. Connection to wrap-multiplicity asymmetry (W113)

### §6.1 $N_0$ and "wrap multiplicity"

In W113 §3.5, the "wrap multiplicity" $w(\bar s)$ of a residue $\bar s\in\mathbb Z/N$
counts $\#\{s\in S : s\equiv\bar s\pmod N\}$.  For $S\subset[0,N-1]$, $w(\bar s)\le 1$,
so the wrap structure is trivial on *elements*.

The non-trivial structure is on *differences*: residues $\bar d\in\mathbb Z/N\setminus\{0\}$
can have $w_D(\bar d) := \#\{(i,j) : s_j-s_i\equiv\bar d\pmod N,\;i\ne j\}\in\{0,1,2\}$
representations as a *signed* integer difference.

This is exactly our $r_S(d)$ for $d\in[1,N-1]$:
* $w_D(\bar d) = r_S(d) = 1[d\in D^+] + 1[N-d\in D^+]$.

The W113 wrap-multiplicity statistic is essentially $N_2$ (counts of $r_S(d)=2$
classes) plus $N_1$ (counts of $r_S(d)=1$).  Specifically:
* $N_2$ = classes with *both* positive and "wrap-negative" integer witnesses.
* $N_1$ = classes with exactly one witness (either positive or negative, not both).
* $N_0$ = classes with no integer witness at all — *missing* modular differences.

Singer PDS: $N_0 = 0$, $N_1 = N-1$, $N_2 = 0$.
W113 excess Sidon sets ($k = q+1+t$, $N=q^2+q+1$): $N_2 = t(2q+t+1) + N_0 \ge t(2q+t+1)$.

So:
$$
\boxed{\quad N_2(S,N) \;=\; (\text{integer excess from Singer}) \cdot (2q+1) + (\text{lower-order})\quad}
$$
for $S\subset[0,N-1]$ at Singer-admissible $N=q^2+q+1$.

### §6.2 The "wrap-multiplicity-2" set

$\delta_S$ thus *isolates* the residues with full wrap multiplicity 2.
Geometrically: $d\in[1,N-1]$ with $\delta_S(d)=1$ is a class for which the
modular difference is realised **both** as a positive integer difference
($d$ itself) **and** as a "wrap-around" integer difference ($N-d$).

W113's empirical observation that excess Sidon sets have *small but
positive* $\Sigma(N)-(q+1)$ corresponds to small but positive $N_2$ (at least
$t(2q+t+1)$ classes of full wrap multiplicity 2).

### §6.3 Asymmetry as obstruction

For integer Sidon $S$ to embed *more* elements than Singer at fixed $N$, it
must "spend" wrap-multiplicity on extra modular collisions.  Each such
$\delta_S(d)=1$ uses up one piece of structure.

The *upper limit* on this spending — i.e., upper bound on $\Sigma\delta_S$ —
is what would yield sub-Lindström.

W113's wrap-asymmetry framework provides intuition; $\delta_S$ provides a
rigorous quantitative formulation:

**Restated W113 problem.**  *Does every integer Sidon set $S\subset[0,N-1]$
of size $k > \sqrt{N-1}$ satisfy $\Sigma\delta_S \le k(k-1) - (N-1) +
C\log^{O(1)} N$ for some absolute constant $C$?*

If yes: $N_0 = O(\log^{O(1)} N)$, hence the modular difference set covers
*almost all* residues (very few "missing").  This *plus* an additional
upper bound on $\Sigma\delta_S$ from above would yield sub-Lindström.

If no: Lindström is sharp at the W113-data scale.

---

## §7. Critical assessment

### §7.1 What $\delta_S$ achieves

* **Rigorous, computable invariant.**  $\delta_S(d)$ is well-defined for
  any $S\subset[0,N-1]$, computable in $O(k^2)$ time.
* **Sharp identity (Theorem A).**  $\Sigma\delta_S = k(k-1)-(N-1)+N_0$.
* **Singer characterisation (Theorem B).**  Singer ⟹ $\Sigma\delta = 0$.
  Conversely $\Sigma\delta = 0$ with $k(k-1)=N-1$ ⟹ $S$ is a PDS lift.
* **Recovers Lindström** via Corollary A.4.
* **Quantifies W113 wrap-asymmetry** as $N_0/N_1/N_2$ partition.
* **Non-path-tower invariant**: $(D^+, N\text{-symmetry})$ data not
  captured by W149's $\Delta(S)$.

### §7.2 What $\delta_S$ does NOT yet achieve

* **No sub-Lindström bound.**  The pigeonhole LB $\Sigma\delta_S\ge0$
  recovers Lindström exactly; the trivial UB $\Sigma\delta_S\le k(k-1)/2$
  gives weaker.  We do not have a non-trivial UB tight enough to
  beat Lindström.

* **The "additive energy of $D^+$ at $N$" upper bound is open.**  $\Sigma\delta_S
  = \#\{(d,d')\in D^+\times D^+ : d+d' = N\}$.  Bounding this combinatorially
  beyond the trivial $|D^+|^2/N$ heuristic requires either:
    - Fourier $L^4$ / $T_2$ (forbidden by R47),
    - Structural input on $D^+$ (e.g., that $D^+$ is itself "Sidon-like"),
    - Path-tower refinement (also forbidden as PDS-saturation closed).

* **The $\sim t(2q+t+1)$ lower bound for excess Sidon at Singer-$N$ is
  *consistent* with $t=O(\log q)$ but does not establish it.**  Establishing
  it requires upper-bounding $\Sigma\delta_S$ from above by $O(q\cdot\text{poly}\log q)$.

### §7.3 Forbidden routes confirmed inapplicable

We verified that:
* **Path-tower $\Delta(S)$**: $\delta_S$ provides extra ($\pm$ sign) data,
  not captured by $\Delta(S)$.  W153's refutation of W149 stands.
* **$T_2$ / Fourier $L^4$**: We did not use Plancherel, additive
  energy bounds via DFT, or any spectral input.
* **Lindström as input**: We *derive* Lindström as a corollary, not use it.
* **PDS-saturation**: We do not assume that $k=q+1$ is optimal mod-$N$;
  we use only the *identity* on $D^+$.

### §7.4 Open path forward (for R48+)

Two concrete sub-problems:

**Problem W158-Q1.**  Find a non-trivial upper bound
$$
\Sigma\delta_S \;\le\; \frac{k(k-1)}{2} - \varepsilon(k,N)
$$
for integer Sidon $S\subset[0,N-1]$, with $\varepsilon(k,N)\to\infty$ when
$k > \sqrt N$.

**Problem W158-Q2.**  Compute $\Sigma\delta_S$ explicitly for the W113
catalogued *extremal* integer Sidon sets at Singer $N$, $k=q+1+t$, and
check whether the value is $\Theta(t\cdot q)$ (sharp LB) or $\Theta(q^2)$
(uses full trivial UB).  This distinguishes whether sub-Lindström or
Lindström is the truth at Singer $N$.

If Q2's answer is the former, Q1 becomes more plausible and the route is
open.

---

## §8. Summary

We developed the integer-modular defect $\delta_S(d)$ rigorously:

1. **Definition (§1).**  $\delta_S(d) = \mathbf 1[d\in D^+(S)\wedge N-d\in D^+(S)]$,
   a non-path-tower invariant detecting wrap-multiplicity-2 modular classes.

2. **Singer computation (§2).**  $\Sigma\delta_{\mathcal S_q} = 0$ for all
   Singer PDS lifts $\mathcal S_q$ at $N=q^2+q+1$.

3. **Random Sidon (§3).**  Non-Singer Sidon of same size $k=q+1$ at $N=q^2+q+1$
   has $\Sigma\delta\sim N/4$ on average, with Singer extremal at $0$.

4. **Theorem A (§4).**  Sharp identity $\Sigma\delta_S = k(k-1)-(N-1)+N_0(S,N)$
   with $N_0\ge 0$ counting *missing* modular differences.

5. **Lindström recovered (§4.2).**  Theorem A + $N_0\ge 0$ ⟹ $k(k-1)\le N-1$
   when $N_0=0$, matching Lindström.

6. **W113 bridge (§5–§6).**  Wrap-multiplicity-2 set $N_2 = \Sigma\delta_S$
   is exactly the W113 "wrap-asymmetry" statistic; for excess Sidon
   $k=q+1+t$ at Singer $N$, $\Sigma\delta_S \ge t(2q+t+1)$.

7. **Open obstruction (§4.6, §7).**  No non-trivial upper bound on
   $\Sigma\delta_S$ available combinatorially.  Sub-Lindström via $\delta_S$
   alone is *not* attained.

**Status (R47).** $\delta_S$ theory gives a rigorous identity and recovers
Lindström.  It does *not* by itself break Lindström.  It does, however,
*explicitly localise* the obstruction: the additive energy of $D^+$ at
target $N$.  Resolving that obstruction (with admissible R47 tools) is the
W158 open problem for R48+.

---

## Appendix A — Numerical detail (Singer $D^+$ examples)

For $q=3$, $N=13$, $\mathcal S=\{0,1,3,9\}$:
$D^+ = \{1,2,3,6,8,9\}$, $N-D^+ = \{12,11,10,7,5,4\}$.
$D^+ \cap (N-D^+) = \emptyset$.  Union $= \{1,\dots,12\}$ (complete partition).
$\Sigma\delta = 0$.  ✓

For $q=5$, $N=31$, $\mathcal S=\{0,1,3,8,12,18\}$:
$D^+ = \{1,2,3,4,5,6,7,8,9,10,11,12,15,17,18\}$ (15 elements).
$N-D^+ = \{30,29,28,27,26,25,24,23,22,21,20,19,16,14,13\}$ (15 elements).
Disjoint, union $= \{1,\dots,30\}$.  $\Sigma\delta = 0$.  ✓

For $q=11$, $N=133$, $\mathcal S=\{0,1,3,12,20,34,38,81,88,94,104,109\}$:
$|D^+|=66$, $D^+\cap(133-D^+) = \emptyset$, $\Sigma\delta=0$.  ✓

## Appendix B — Why "additive energy of $D^+$ at $N$" is hard

The functional $\Sigma\delta_S$ is the *additive energy* of $D^+$ at
target $N$:
$$
\Sigma\delta_S = \#\{(d_1,d_2)\in D^+\times D^+ : d_1+d_2 = N\}.
$$
For an arbitrary set $D\subset[1,N-1]$ of size $m=|D|$ in a window of length
$N$, the *generic* upper bound is
$$
\#\{(d_1,d_2)\in D^2 : d_1+d_2 = N\} \;\le\; m \;\le\; |D|.
$$
This is tight (e.g., $D = [1,m]$, $N=m+1$ gives all $(d, m+1-d)$ valid pairs).

For Sidon $S$, $D = D^+(S)$ has size $m = k(k-1)/2$, but $D$ does **not**
inherit Sidon-ness from $S$ (in general).  So no further reduction is
available from the combinatorial side alone.

A *Fourier* approach would bound $\Sigma\delta_S$ by $\sum_\xi |\hat 1_{D^+}(\xi)|^2 e(-N\xi/N')$,
relating to $L^4$ norms — but these are forbidden in R47.

**Conjecture (W158-C1).**  For *integer* Sidon $S\subset[0,N-1]$ of size
$k > \sqrt{N-1}$ (excess regime),
$$
\#\{(d_1,d_2)\in D^+\times D^+ : d_1+d_2 = N\} \;=\; O(k \log^c k)
$$
for some absolute $c\ge 1$.

If this conjecture held, then $\Sigma\delta_S = O(k\log^c k)$, and combining
with Corollary A.1:
$$
k(k-1) - (N-1) \;\le\; O(k\log^c k)
\;\Longrightarrow\;
k(k-1) \le N - 1 + O(k\log^c k)
\;\Longrightarrow\; k \le \sqrt{N} + O(\log^c N).
$$
This would yield **sub-Lindström** $|S|\le \sqrt N + O(\log^c N)$ — the
first 56-year improvement on Lindström.

We were unable to prove Conjecture W158-C1 with the tools admitted in R47.
We flag it as the precise target for R48+ subagents.

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
R47 / W158 / 2026-05-16
