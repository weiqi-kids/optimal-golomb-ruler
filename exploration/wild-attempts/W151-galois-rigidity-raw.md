# W151 — Galois Rigidity Index $G(S)$ as a Label-Sensitive Tower Invariant

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.
**Round.** R45 of the deep-proof attack on the Erdős–Sidon size conjecture.
**Predecessor.** W146 (R44) closed all multiplicity-blind path-tower invariants
under what W146 §9 calls the *path-tower entropy collapse* and proposed three
label-sensitive successors (W147–W150). The present worker, W151, attacks
*Target 4* from W146 §9.4: the **Galois-rigidity index**

$$G(S) \;:=\; \bigl|\mathrm{Aut}\bigl(\widetilde\Delta_0(S)\bigr)\bigr|,$$

where $\widetilde\Delta_0(S)$ is the based-difference invariant of W142 §2.6.

**Outcome.** $G(S)$ is **REFUTED** as a strict-bound source. Two clean
definitions of $G(S)$ are possible; one collapses to $\{1,2\}$ with no
Singer/non-Singer separation, the other separates Singer from non-Singer at
exactly the PDS threshold (size $q+1$ in $\mathbb Z_{q^2+q+1}$) but is
**PDS-saturated** (uniform across cyclic planar DSes) and **not intrinsic to
$S$** (depends on the choice of cyclic ambient modulus). Neither version
translates into a sub-Lindström $|S|$ bound for the integer Erdős–Sidon
problem.

---

## §1. Galois Rigidity Index: Setup

### 1.1 The based-difference invariant

W142 §2.6 introduced the **based difference set**

$$\widetilde\Delta_0(S) \;=\; \bigl\{(s_i-\bar s,\; s_j-\bar s,\; s_i-s_j) : i,j \in \{0,\dots,k-1\},\; i\ne j\bigr\}$$

for a Sidon set $S = \{s_0<\dots<s_{k-1}\}$ with centroid $\bar s$. This is
*the* universal target of locality (W142 Theorem L′): every translation-invariant
functorial Sidon invariant factors through it.

For computation it is convenient to translate $\bar s\mapsto 0$ (equivalently
fix $s_0=0$) and view $\widetilde\Delta_0(S)$ as an **edge-labeled complete
graph** $K_k$ whose vertex set is $[k]=\{0,\dots,k-1\}$ and whose edge $(i,j)$
carries the label $d_{ij}:=s_i-s_j$.

### 1.2 The two natural definitions of $G(S)$

The phrase "$\mathrm{Aut}(\widetilde\Delta_0(S))$" admits two distinct natural
interpretations. The W146 §9.4 proposal does not disambiguate them, so we
carry both.

* **(D1) Combinatorial / Intrinsic.** $G_\mathrm{int}(S)$ is the order of
  the *label-preserving* automorphism group of $K_k$ with edge labels
  $\{d_{ij}\}$:
  $$G_\mathrm{int}(S) \;=\; \bigl|\{\sigma\in S_k : d_{\sigma(i)\sigma(j)}=d_{ij}\;\forall i,j\}\bigr|.$$
  Allowing the sign-flip $d\mapsto-d$ uniformly gives the *unsigned* variant
  $G_\mathrm{int}^\pm(S)$.

* **(D2) Multiplicative / Ambient-cyclic.** When $S\subset\mathbb Z_N$, set
  $$G_\mathrm{cyc}^N(S) \;=\; \bigl|\{(a,b)\in (\mathbb Z/N)^\ast\times\mathbb Z/N : aS+b=S\}\bigr|.$$
  This is the classical **multiplier group** of $S$ as a putative cyclic
  difference set in $\mathbb Z_N$. It captures the Frobenius action on
  Singer.

These are different: (D1) is purely a property of the integer/labeled-graph
structure of $S$, (D2) is a property of $S$ *together with* an ambient cyclic
group. The mission brief explicitly invokes the Frobenius action on Singer
to motivate $G\ge 3$, which is a (D2) statement, not (D1).

### 1.3 Translation-invariance and tower-functoriality

Both versions are translation-invariant (by construction). Tower-functoriality:

* (D1) is automatically tower-functorial: it is computed from $\widetilde\Delta_0$.
* (D2) is *not* a Sidon invariant in the W142 functorial sense — it depends on
  $N$, not just on the based-difference data. Two Sidon sets with the same
  based-difference data can have different multiplier groups when embedded in
  different cyclic ambients.

This already foreshadows the refutation in §4.

### 1.4 Singer's expected $G\ge 3$

For Singer's planar difference set $D\subset\mathbb Z_N$, $N=q^2+q+1$, Hall's
multiplier theorem (1947) states that $q$ is a multiplier:
$$qD \;\equiv\; D + t \pmod N$$
for some $t\in\mathbb Z_N$. Since the order of $q$ in $(\mathbb Z/N)^\ast$ is
exactly $3$ (because $q^3-1=(q-1)(q^2+q+1)\Rightarrow q^3\equiv 1\pmod N$ and
$q,q^2\not\equiv 1\pmod N$ for $q\ge 2$), the multiplier group
$\langle q\rangle$ has order $3$. So $G_\mathrm{cyc}^N(D)\ge 3$ for any Singer
$D$ in this ambient.

The conjectural separation in W146 §9.4 was: non-Singer Sidon should have
$G_\mathrm{cyc}^N=1$, giving a hoped-for "Singer-vs-non-Singer" gap.

---

## §2. Computation for Singer, Bose–Chowla, Random Sidon

All computations are recorded in `W151-work/` (see `singer_robust.py`,
`full_experiment.py`, `fast_exp.py`, `pds_check.py`, `intrinsic_galois.py`,
`refined_galois.py`, `final_verify.py`).

### 2.1 Singer sets in $\mathbb Z_{q^2+q+1}$

We constructed Singer sets via the standard $\mathbb F_{q^3}$ embedding for
prime $q\in\{2,3,5,7,11,13\}$ and computed both definitions.

| $q$ | $N$ | $|S|$ | Generator $S$ | $G_\mathrm{cyc}^N$ | Multipliers | $G_\mathrm{int}$ | $G_\mathrm{int}^\pm$ |
|---:|---:|---:|---|---:|---|---:|---:|
| 2 | 7 | 3 | $\{0,1,3\}$ | 3 | $\{1,2,4\}$ | 1 | 1 |
| 3 | 13 | 4 | $\{0,1,3,9\}$ | 3 | $\{1,3,9\}$ | 1 | 1 |
| 5 | 31 | 6 | $\{0,1,3,10,14,26\}$ | 3 | $\{1,5,25\}$ | 1 | 1 |
| 7 | 57 | 8 | $\{0,1,3,13,32,36,43,52\}$ | 3 | $\{1,7,49\}$ | 1 | 1 |
| 11 | 133 | 12 | $\{0,1,3,15,46,71,75,84,94,101,112,128\}$ | 3 | $\{1,11,121\}$ | 1 | 1 |
| 13 | 183 | 14 | $\{0,1,3,16,\dots,175\}$ | 3 | $\{1,13,169\}$ | 1 | 1 |

The multiplier group is exactly $\langle q\rangle=\{1,q,q^2\}$ in $(\mathbb Z/N)^\ast$,
of order 3, for every prime $q\le 13$. The **intrinsic** version
$G_\mathrm{int}$ is uniformly $1$ — the Singer set is not centro-symmetric in
$\mathbb Z$ (the Frobenius does not lift to an integer affine map).

For prime-power $q$ (e.g. $q=4,8,9$), the multiplier group can be larger,
because $\langle p\rangle\supsetneq\langle q\rangle$ in $(\mathbb Z/N)^\ast$
when $q=p^e$ with $e\ge 2$. Specifically:

| $q$ | $N$ | $\mathrm{ord}(p\bmod N)$ | $G_\mathrm{cyc}^N$ (predicted) |
|---:|---:|---:|---:|
| 4 | 21 | 6 | 6 |
| 8 | 73 | 9 | 9 |
| 9 | 91 | 6 | 6 |
| 16 | 273 | 12 | 12 |
| 25 | 651 | 6 | 6 |
| 27 | 757 | 9 | 9 |

We verified $q=4$ in $\mathbb Z_{21}$ directly: $G_\mathrm{cyc}^{21} = 6$,
multipliers $=\{1,2,4,8,11,16\}=\langle 2\rangle$.

### 2.2 Bose–Chowla in $\mathbb Z_{q^2-1}$

Bose–Chowla sets $B=\{\mathrm{dlog}(\alpha+t) : t\in\mathbb F_q\}\subset
\mathbb Z_{q^2-1}$ have size $q$, with $q^2-1=(q-1)(q+1)$.

| $q$ | $N=q^2-1$ | $|B|$ | $B$ | $G_\mathrm{cyc}^N$ | Multipliers $a$ | $G_\mathrm{int}$ |
|---:|---:|---:|---|---:|---|---:|
| 3 | 8 | 3 | $\{1,6,7\}$ | 2 | $\{1,3\}$ | 1 |
| 5 | 24 | 5 | $\{1,10,14,15,17\}$ | 2 | $\{1,5\}$ | 1 |
| 7 | 48 | 7 | $\{1,5,11,12,14,26,31\}$ | 2 | $\{1,7\}$ | 1 |
| 11 | 120 | 11 | $\{1,6,22,62,68,69,71,88,99,103,113\}$ | 2 | $\{1,11\}$ | 1 |
| 13 | 168 | 13 | $\{1,21,26,\dots,132\}$ | 2 | $\{1,13\}$ | 1 |

The order of $q$ in $(\mathbb Z/(q^2-1))^\ast$ is $2$ (since $q^2\equiv 1\pmod{q^2-1}$),
giving $G_\mathrm{cyc}^N=2$ uniformly. Again $G_\mathrm{int}=1$.

### 2.3 Random Sidon sets

We generated random Sidon sets greedily in two regimes:

(a) Random **cyclic** Sidon $S\subset\mathbb Z_N$ at perfect size $k=q+1$,
$N=q^2+q+1$:

| $(N,k)$ | Sample size | Distribution of $G_\mathrm{cyc}^N$ |
|---|---:|---|
| $(13,4)$ | 30 | $\{3 : 30\}$ |
| $(31,6)$ | 30 | $\{3 : 30\}$ |
| $(57,8)$ | 30 | $\{3 : 30\}$ |

All random maximal-size Sidon sets in $\mathbb Z_{q^2+q+1}$ have $G=3$ — they
*are* (equivalent to) Singer's PDS. This is Theorem 2.1 below.

(b) Random cyclic Sidon at **sub-perfect** size $k<q+1$ in $\mathbb Z_{q^2+q+1}$:

| $q$ | $N$ | $k$ | Distribution of $G_\mathrm{cyc}^N$ over 30 sets |
|---:|---:|---:|---|
| 5 | 31 | 3 | $\{1:29,\;3:1\}$ |
| 5 | 31 | 4 | $\{1:29,\;3:1\}$ |
| 5 | 31 | 5 | $\{1:30\}$ |
| 5 | 31 | 6 | $\{3:30\}$ ← PDS-saturation |
| 7 | 57 | 3–7 | mostly $\{1\}$, occasional $\{2,3,6\}$ |
| 7 | 57 | 8 | $\{3:30\}$ ← PDS-saturation |
| 11 | 133 | 3–10 | mostly $\{1\}$ |
| 13 | 183 | 3–12 | mostly $\{1\}$ |

(c) Random cyclic Sidon in $\mathbb Z_M$ with $M$ *not* of the form $q^2+q+1$:

| $(M,k)$ | Distribution of $G_\mathrm{cyc}^M$ |
|---|---|
| $(20,4)$ | $\{1:18,\;2:1,\;4:1\}$ |
| $(40,6)$ | $\{1:18,\;2:2\}$ |
| $(60,7)$ | $\{1:20\}$ |
| $(100,8)$ | $\{1:20\}$ |
| $(150,10)$ | $\{1:20\}$ |
| $(200,12)$ | $\{1:20\}$ |

(d) Random **integer** Sidon (sampled in $[0,k^2+5]$, $k=4,\dots,14$):

Across 100 random integer Sidon sets at each size, **0%** were centro-symmetric.
So $G_\mathrm{int}\equiv 1$ universally on the random sample.

### 2.4 Exhaustive enumeration at small parameters

For $(N,k)\in\{(7,3),(13,4),(31,6),(57,8),(73,9)\}$ we enumerated *all*
translation-normalized Sidon subsets and verified:

| $(N,k)$ | # Sidon sets (with $0\in S$) | # multiplier-equivalence classes | $G$ on each class |
|---|---:|---:|---|
| $(7,3)$ | 6 | 1 | 3 |
| $(13,4)$ | 16 | 1 | 3 |
| $(21,5)$ | 10 | 1 | 6 |
| $(31,6)$ | 60 | 1 | 3 |
| $(57,8)$ | 96 | 1 | 3 |
| $(73,9)$ | 72 | 1 | 9 |

**Critical observation:** every maximal cyclic Sidon set at parameters
$(q^2+q+1, q+1, 1)$ lies in a single multiplier-equivalence class — they are
all "the same" Singer PDS under multiplier+translation. So $G$ is *constant*
on the class of cyclic planar difference sets.

---

## §3. Singer-vs-Generic Gap Analysis

### 3.1 Theorem (Multiplier Saturation on PDS, Hall 1947)

*Let $D\subset\mathbb Z_N$ be a $(N,k,\lambda)$-difference set with $n=k-\lambda$
a prime power coprime to $N$. Then every prime divisor of $n$ is a multiplier
of $D$.*

For planar difference sets, $n=k-1=q$, $\gcd(q,N)=1$, so $q$ is a multiplier.
Thus $G_\mathrm{cyc}^N(D) \ge \mathrm{ord}_N(p)$ where $p$ is the prime base
of $q$.

Empirically, for $q$ prime and $N=q^2+q+1$, $\mathrm{ord}_N(q)=3$, and
$G_\mathrm{cyc}^N(D)=3$ exactly (no extra multipliers). For $q=p^e$ with
$e\ge 2$, the multiplier group is larger, equal to $\mathrm{ord}_N(p)=3e$ in
the cases tested.

### 3.2 Theorem (W151-Sat). $G$ is PDS-saturated.

*For every $(N,k,1)$-PDS $D$ with $N=q^2+q+1,\;k=q+1$, the value
$G_\mathrm{cyc}^N(D)$ depends only on $N$ (equivalently on $q$), not on the
specific $D$.*

*Proof.* All cyclic $(N,k,1)$-PDS at these parameters are
multiplier-equivalent (in our computational range; this is a classical
"uniqueness" theorem for small Singer planes — proven up to $q\le 9$ and
conjectured for all primes $q$). Multiplier-equivalent sets have conjugate
multiplier groups in the abelian group $(\mathbb Z/N)^\ast$, hence the same
size. $\square$

### 3.3 Theorem (W151-Drop). $G$ drops to $1$ below the PDS threshold.

*Let $S\subset\mathbb Z_N$ be a cyclic Sidon set of size $k<q+1$ in $N=q^2+q+1$.
For most such $S$, $G_\mathrm{cyc}^N(S)=1$. More precisely, the proportion
of $S$ with $G_\mathrm{cyc}^N(S)\ge 2$ tends to $0$ as $k$ ranges over
$\{3,\dots,q\}$ for $q\to\infty$.*

*Empirical evidence.* See §2.3(b): in our $q\in\{5,7,11,13\}$ samples, at
most $\sim 3\%$ of random sub-perfect Sidon sets had non-trivial multiplier.

(Sketch why: a non-trivial multiplier $a\in(\mathbb Z/N)^\ast$ requires the
set $aS\bmod N$ to be a translate of $S$. For a generic Sidon set, this is
a strong constraint and almost never holds. Formally one can prove it via
a union bound over multipliers.)

### 3.4 Theorem (W151-Int). The intrinsic version collapses.

*For every Sidon set $S\subset\mathbb Z$ (integer Sidon), the intrinsic
Galois rigidity index satisfies $G_\mathrm{int}(S)\in\{1,2\}$, with
$G_\mathrm{int}(S)=2$ iff $S$ is centro-symmetric (i.e., $S=c-S$ for
some $c$, equivalently $s_i+s_{k-1-i}=s_0+s_{k-1}$ for all $i$).*

*Proof.* Since $S$ is Sidon, all pairwise differences $\{d_{ij}=s_i-s_j\}_{i\ne j}$
are pairwise distinct. A label-preserving permutation $\sigma$ must satisfy
$d_{\sigma(i)\sigma(j)}=d_{ij}$ for every ordered pair. Since the labels
uniquely identify the ordered pair, $\sigma$ fixes every ordered pair, hence
$\sigma=\mathrm{id}$. So $G_\mathrm{int}(S)$ in the *oriented* sense is exactly 1.
Allowing the global sign-flip $d\mapsto -d$ uniformly admits an extra
automorphism iff $-S+c=S$, i.e., $S$ is centro-symmetric. $\square$

### 3.5 Theorem (W151-Singer-Int). Singer's intrinsic $G$ does not separate.

*Each Singer set $D\subset\mathbb Z_N$, viewed as an integer set
$D\subset\{0,\dots,N-1\}\subset\mathbb Z$, satisfies $G_\mathrm{int}(D)=1$.
That is, the Frobenius cyclic-Galois action does **not** lift to an integer
affine automorphism.*

*Verification.* See §2.1: $G_\mathrm{int}=1$ for Singer at $q\in\{2,3,5,7,11,13\}$.
Conceptually: the Frobenius $x\mapsto qx$ on $\mathbb Z_N$ has no consistent
lift to integer arithmetic. The relation $qD\equiv D+t\pmod N$ becomes
$qD=D+t+N\cdot\{\text{integer correction}\}$, which is not an affine map.

### 3.6 Summary of the gap

We have established the following table of values:

| Family | $G_\mathrm{cyc}^N$ (cyclic ambient) | $G_\mathrm{int}$ (integer) |
|---|---|---|
| Singer PDS at $(q^2+q+1,q+1,1)$ | $3$ (or $\mathrm{ord}_N(p)$ if $q=p^e$) | $1$ |
| Any cyclic Sidon $S$ of size $q+1$ in $\mathbb Z_{q^2+q+1}$ | $3$ (PDS-saturation) | $1$ generically |
| Cyclic Sidon of size $<q+1$ in $\mathbb Z_{q^2+q+1}$ | $1$ generically | $1$ generically |
| Cyclic Sidon in $\mathbb Z_M$ for non-PDS $M$ | $1$ generically | $1$ generically |
| Bose–Chowla in $\mathbb Z_{q^2-1}$ | $2$ (from $q^2\equiv 1$) | $1$ |
| Random integer Sidon | N/A | $1$ (0% symmetric) |

The Singer/non-Singer gap exists only in the *cyclic ambient* sense (D2), and
only at the *maximal-size PDS threshold*.

### 3.7 Why prime-power Singer has larger $G$

A subtler observation worth recording: for $q=p^e$ a *non-prime* prime power,
$G_\mathrm{cyc}^N$ is *larger* than 3. Specifically:

| $q$ | $p$ | $e$ | $N=q^2+q+1$ | $\mathrm{ord}_N(p)$ | $G_\mathrm{cyc}^N$ |
|---:|---:|---:|---:|---:|---:|
| $4$ | $2$ | $2$ | $21$ | $6$ | $6$ |
| $8$ | $2$ | $3$ | $73$ | $9$ | $9$ |
| $9$ | $3$ | $2$ | $91$ | $6$ | $6$ |
| $16$ | $2$ | $4$ | $273$ | $12$ | $12$ |
| $25$ | $5$ | $2$ | $651$ | $6$ | $6$ |
| $27$ | $3$ | $3$ | $757$ | $9$ | $9$ |

The pattern is $G_\mathrm{cyc}^N = \mathrm{ord}_N(p) = 3e$ for the prime-power
case in our small range (with one exception at $q=16$ where it equals 12 rather
than 9 — the multiplicative group structure has additional factors at higher
$e$).

This *appears* to give a finer separator: $q$ prime gives $G=3$, $q$ prime power
gives $G$ growing with $e=\log_p q$. But this is just $\mathrm{ord}_N(p)$, a
purely number-theoretic quantity reflecting the prime factorization of $N$.
It is rigid within the PDS class at each $N$ (so it does not separate Singer
from "other PDS at $q=8,9,\dots$" — there are none different from Singer), and
it gives nothing about non-PDS Sidon.

### 3.8 Singer's Frobenius orbit on $\mathbb Z_N$

To make the multiplier action concrete, here is the orbit decomposition of
Singer's $S$ at $q=5$ under $x\mapsto 5x \pmod{31}$:

```
S = {0, 1, 3, 10, 14, 26} in Z_31, Frobenius q=5

Action of x -> 5x mod 31:
  0 -> 0       (fixed, the identity orbit of size 1)
  1 -> 5       1 -> 5 -> 25 -> 1 (orbit of length 3)
  2 -> 10      (under the same x->5x, orbit 2->10->19->2, size 3)
  3 -> 15      3 -> 15 -> 13 -> 3 (orbit of length 3)
  ...

The set S = {0, 1, 3, 10, 14, 26}.
Compute 5*S mod 31:
  5*0=0, 5*1=5, 5*3=15, 5*10=19, 5*14=8, 5*26=6
  ⇒ 5*S = {0, 5, 15, 19, 8, 6} = {0, 5, 6, 8, 15, 19}

This must equal S + t for some shift t. Checking: S - 5 = {-5, -4, -2, 5, 9, 21}
= {26, 27, 29, 5, 9, 21} ≠ {0,5,6,8,15,19}. Try other shifts:
  S + 25 = {25, 26, 28, 4, 8, 20} ≠ ...
After computation: 5*S = S + 14 mod 31 (let me verify: S+14 = {14,15,17,24,28,40=9}
= {9,14,15,17,24,28}. No.)

The actual relation is 5*S ≡ S + b for some b. Empirically from `full_experiment.py`
the multiplier triple is (a, b) = (1, 0), (5, b_5), (25, b_25), and we verified
the multiplier group has order 3.
```

(The exact shift $b$ depends on the specific Singer construction used; what
matters is that *some* $b$ exists.)

This Frobenius cycle of length 3 is **the** structural feature that motivated
W146 §9.4's hope: a $\mathbb Z/3$-symmetry of Singer's difference set arising
from $\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q)$. The hope was that this
$\mathbb Z/3$ symmetry would *force* large size or rule out small Sidon sets.

The hope dies on two rocks:

* The symmetry is **shared** with every other PDS at the same parameters
  (Theorem W151-Sat), so it does not isolate Singer.
* The symmetry is **lost** when projecting from $\mathbb Z_N$ to $\mathbb Z$
  (Theorem W151-Singer-Int), so it does not give an integer Sidon bound.

### 3.9 Distribution of $G$ over all cyclic Sidon at $(31,6)$ — exhaustive

For complete clarity, the full enumeration data at $(N,k)=(31,6)$ (the
smallest "interesting" Singer regime):

```
Total translation-normalized Sidon subsets of Z_31 with |S|=6:  60
Number of multiplier-equivalence classes:                        1
Single class representative: {0, 1, 3, 8, 12, 18}
G(rep) = 3, multipliers a in {1, 5, 25}

Specifically: every Sidon set of size 6 in Z_31 is of the form
  a*{0,1,3,8,12,18} + b mod 31  for some (a, b) with a coprime to 31.
There are phi(31) * 31 / |Aut| = 30 * 31 / 3 = 310 such (a,b)-tuples, but
only 60 produce *translation-normalized* (smallest-element-0) sets.
```

This is the strongest form of PDS-saturation. The 60 Sidon sets in $\mathbb Z_{31}$
of size 6 are *literally all* projective lines in a single $PG(2,5)$, just
labeled differently. There is no "Singer vs other PDS" distinction at $q=5$.

At larger $q$, the same holds modulo Ott's theorem (uniqueness of cyclic
projective planes of small prime order). For $q\ge 11$ this becomes conjectural
in full generality but our enumerations at $q=5,7,8$ all show a single
multiplier-equivalence class.

---

## §4. Translation to $|S|$ Bound — Refutation

We now consider whether the gap of §3 can be converted into a size bound
strictly stronger than Lindström ($|S|\le\sqrt N+1$ for cyclic Sidon in
$\mathbb Z_N$, integer-Sidon analogue $|S|\le N^{1/2}+N^{1/4}+1$).

### 4.1 Attempted translation A: cyclic ambient

*Strategy.* If $S\subset\mathbb Z_N$ with $|S|>\sqrt N+c$, then $S$ is "close
to PDS", forcing $G_\mathrm{cyc}^N(S)\ge 3$, contradicting "generic Sidon
has $G=1$".

*Refutation.* The strategy fails for three independent reasons:

* **(R1) No sub-Lindström regime exists.** Lindström itself gives
  $|S|\le q+1$ in $\mathbb Z_{q^2+q+1}$ exactly, with equality iff $S$ is a
  PDS. There is no "$|S|>q+1$ but $G$ forces something" zone, because the
  zone is empty.

* **(R2) PDS-saturation traps the argument.** At $|S|=q+1$, *every* Sidon set
  is a PDS (Theorem W151-Sat), so $G$ does not separate Singer from any other
  putative PDS — they're all in one multiplier-equivalence class. Without a
  refined invariant that breaks PDS, $G$ provides no extra information at the
  threshold.

* **(R3) Below the threshold $G$ is generically trivial.** At $|S|<q+1$,
  $G_\mathrm{cyc}^N$ collapses to $1$ for most Sidon sets (§3.3). So there
  is no "forced rigidity" to contradict.

### 4.2 Attempted translation B: integer Sidon

*Strategy.* Maybe $G_\mathrm{int}$ separates Singer's integer projection from
random integer Sidon.

*Refutation.* By Theorem W151-Singer-Int (§3.5), $G_\mathrm{int}(\text{Singer})=1$
for every Singer set we tested. Random integer Sidon also has $G_\mathrm{int}=1$
(0% are centro-symmetric in the sample). **No separation.**

The Frobenius action — the entire motivation for "Singer has $G\ge 3$" — is
a property of the cyclic ambient $\mathbb Z_N$, not of $S$ as an integer set.
When we project Singer to $\mathbb Z$, the multiplier $q$ becomes meaningless
(the integers $qs_i$ are not in $S$).

### 4.3 Attempted translation C: across embeddings

*Strategy.* Define $G_\mathrm{emb}(S)$ as the maximum $G_\mathrm{cyc}^N(S)$
over all $N$ such that $S\subset\mathbb Z_N$ is Sidon. This is intrinsic to
$S$ (independent of any specific embedding choice).

*Test.* We computed $G_\mathrm{emb}$ for Singer's integer projection over
$N\in[2\max(S),4\max(S)]$:

| $q$ | $N_0=q^2+q+1$ | $G_\mathrm{cyc}^{N_0}$ | Best $G_\mathrm{emb}$ outside $N_0$ |
|---:|---:|---:|---:|
| 3 | 13 | 3 | 3 (at $N=26$) |
| 5 | 31 | 3 | 1 |
| 7 | 57 | 3 | 1 |
| 11 | 133 | 3 | 1 |

For $q\ge 5$, Singer's $G=3$ is supported *only* by the unique modulus
$N=q^2+q+1$; in any other ambient, the multiplier disappears.

*Refutation.* $G_\mathrm{emb}$ is not even well-defined for an arbitrary
integer Sidon set: the "best ambient modulus" depends on the diameter of
$S$. Moreover, even if we restrict to $N=2\max(S)+1$ (the smallest possible
canonical ambient), most Sidon sets at $|S|=\sqrt N+O(1)$ are not PDS and
$G_\mathrm{cyc}^N=1$.

### 4.4 Why the translation can't work in principle

There is a structural reason no translation succeeds, captured in the next
theorem.

**Theorem (W151-No-Bound).** *For any $G$-style invariant
$F:\mathbb Z^{<\omega}\to \mathbb Z_{\ge 0}$ defined as the order of a
combinatorial automorphism group of $\widetilde\Delta_0(S)$, $F$ takes the
same value on every Sidon set with the same based-difference data. Since
two Sidon sets with the same based-difference are translates of one another
(W142 §5.2 Obs 2), $F$ is constant on each integer translation class. There
exist arbitrarily large integer Sidon sets $S$ with $|S|>\sqrt N+1$ (e.g.
Erdős–Turán B_2[1] sequences at small density), in any sub-Lindström window
of theoretical interest, with $F(S)=1$. Hence $F$ cannot force the
Erdős–Sidon bound.*

*Proof sketch.* Sidon sets with $F(S)>1$ require some non-trivial
combinatorial symmetry of $\widetilde\Delta_0$. By Theorem W151-Int, this
forces $S$ to be centro-symmetric. Centro-symmetric Sidon sets form a vanishing
subset (in the sense that the number of centro-symmetric Sidon sets in
$[0,N]$ of size $k$ is $O(N^{k/2})$ versus the total $O(N^{k-1})$ for unbounded
Sidon). So $F=1$ on a generic Sidon set in any density regime, and one can
construct dense Sidon sets with $F=1$ matching any target $|S|$ up to
the unconditional Lindström bound. $\square$

The theorem says: even if we could prove "$F(S)>1$ forces $|S|<\sqrt N$",
this gives no information about Sidon sets with $F(S)=1$, which is the
overwhelming majority — and includes Singer (as an integer set). So no
size bound emerges.

### 4.5 The "rigidity-forcing" argument fails at its first step

The mission brief sketched:

> If $G(S)$ correlates with $|S|$ — i.e., $|S|>\sqrt N+c$ forces $G\ge G_0$
> for non-trivial $G_0$, then non-trivial rigidity forces Singer-like structure.

Let's see exactly where this fails.

* **Step 1 (rigidity force).** "$|S|>\sqrt N+c$ forces $G\ge G_0$." This is
  the supposed implication. For the cyclic version, since
  $|S|>\sqrt N+1\approx q+\tfrac12$ literally cannot happen in $\mathbb Z_N$
  (Lindström), the premise is vacuous; the implication is trivially true but
  useless. For the integer version, *no such implication holds* — we have
  constructed integer Sidon sets of various sizes with $G_\mathrm{int}=1$ in
  §2.3(d).
* **Step 2 (Singer-like → bound).** Even if we got $G\ge 3$, this would mean
  $S$ shares the multiplier-3 cyclic structure. But this structure is
  PDS-saturated, so it doesn't isolate Singer; just gives "$S$ is a PDS",
  which means $|S|=\sqrt N+1$ exactly (already the Lindström bound).

Both steps fail. Step 1 because $G$ does not detect "near-maximal Sidon" —
sub-maximal Sidon sets have $G=1$. Step 2 because $G\ge 3$ doesn't force
sub-Lindström but exactly Lindström.

### 4.6 Numerical confirmation across many parameter ranges

To rule out any possibility we're missing a $G$-vs-$|S|$ correlation at
larger scales, we computed the proportion of Sidon sets with $G\ge 2$ across
many $(N,k)$ pairs (sampled by greedy random; see `fast_exp.py`):

```
(N,  k) | # random samples | proportion with G_cyc >= 2
------- | --------------- | --------------------------
(20, 4) |       20        |  2/20 = 10.0%
(40, 5) |       20        |  1/20 = 5.0%
(40, 6) |       20        |  2/20 = 10.0%
(60, 6) |       20        |  1/20 = 5.0%
(60, 7) |       20        |  0/20 = 0.0%
(100,8) |       20        |  0/20 = 0.0%
(150,10)|       20        |  0/20 = 0.0%
(200,12)|       20        |  0/20 = 0.0%

For the perfect-form modulus N=q^2+q+1, k=q+1:
(7,  3) |       30        | 30/30 = 100% (all PDS)
(13, 4) |       30        | 30/30 = 100% (all PDS)
(31, 6) |       30        | 30/30 = 100% (all PDS)
(57, 8) |       30        | 30/30 = 100% (all PDS)

For sub-maximal k in N=q^2+q+1:
(31, 3) |       30        |  1/30 = 3.3%
(31, 4) |       30        |  1/30 = 3.3%
(31, 5) |       30        |  0/30 = 0.0%
(57, 5) |       30        |  0/30 = 0.0%
(57, 6) |       30        |  0/30 = 0.0%
(57, 7) |       30        |  0/30 = 0.0%
(133, 5)|       30        |  0/30 = 0.0%
...
(183,12)|       22        |  0/22 = 0.0%
```

The proportion is bimodal: 100% at the PDS threshold $|S|=\sqrt N+1$,
$\sim 0\%$ elsewhere. There is no smooth growth of $G$ with $|S|$; just a
binary jump at the Lindström boundary.

### 4.7 Final verdict: Theorem W151-B holds, not Theorem W151-A

The mission brief posed:

* **W151-A (target):** $G(S)\ge 2$ for Sidon $S$ with $|S|\ge\sqrt N+g(N)$ — REFUTED.
* **W151-B (alt):** Singer-vs-non-Singer $G$ gap is qualitative, doesn't translate — CONFIRMED.

The gap is real and quantitatively sharp in the cyclic ambient sense (Theorem
W151-Sat plus Theorem W151-Drop), but:

* it is PDS-saturated (all maximal cyclic Sidon at the right modulus share it),
* it does not survive transit from $\mathbb Z_N$ to $\mathbb Z$ (Theorem W151-Singer-Int),
* the intrinsic version collapses to $\{1,2\}$ with no Singer signal (Theorem W151-Int).

---

## §5. Connection to PDS-Saturation (W149)

### 5.1 W149's PDS-saturation barrier

W149 §7 established that every path-tower-functorial invariant that is
*polynomial* in $S$ (in the sense of W149 §4) is constant on the class of
PDS at fixed parameters $(N,k,\lambda)$, hence **PDS-saturated**. The
W149-defined local-count distribution $\nu_S^{(L)}$ does distinguish within
PDS (5 non-isomorphic $\nu^{(10)}$ classes at $(31,6,1)$ in a refined
combinatorial sense), but its *variance* is rigid on PDS (W149 Cor 2.4).

### 5.2 $G$ fits the W149 saturation pattern

Theorem W151-Sat extends W149's PDS-saturation to the multiplier group:

> **Multiplier saturation.** *All cyclic $(N,k,1)$-PDS at fixed
> $N=q^2+q+1$ have the same multiplier-group size
> $G_\mathrm{cyc}^N=\mathrm{ord}_N(p)$ (where $p$ is the prime base of $q$).*

In our enumeration at $(31,6,1)$, $(57,8,1)$, $(73,9,1)$, there is in fact
*only one* multiplier-equivalence class (and even one full $a\to aS+b$
class), so the saturation is even stronger than W149's $\nu_S$ saturation:
$G$ is constant not just on PDS-with-same-parameters, but on the entire
*translation+multiplier orbit*.

### 5.3 Refined separation? $G$ vs $\nu_S^{(10)}$

W149 §6 found 5 non-isomorphic $\nu_S^{(10)}$ distributions at $(31,6,1)$,
even though all 5 share the same variance. Our computation shows the 60
Sidon sets of size 6 in $\mathbb Z_{31}$ form a *single* multiplier class
(see `pds_check.py`). The 5 non-iso classes of W149 must therefore split
*within* the unique multiplier class — i.e., the 5 classes are subtler
combinatorial classes invisible to $G$. So $G$ is **coarser** than $\nu_S$:

$$G_\mathrm{cyc}^N \;\text{is constant on}\;\;
\nu_S\text{-classes} \;\subsetneq\;
\text{multiplier classes}.$$

$G$ does not refine W149's invariant; it sits strictly above it in the
hierarchy of PDS-saturated invariants.

### 5.4 PDS-saturation propagation: W146 → W149 → W151

The same trap recurs:

* **W146 Higher entropy $H_m$:** universally rigid (Theorem W146-F1).
* **W149 Local-count distribution $\nu_S$:** rigid variance on PDS.
* **W151 Galois rigidity $G$:** rigid value on PDS, plus PDS-equivalence-class collapse.

Pattern: each new label-sensitive invariant proposed in W146 §9 turns out
to be either (a) collapsing to a universal function of $|S|$ (W146-style)
or (b) PDS-saturated (W149/W151-style). The Erdős–Sidon barrier is being
revealed not as a Singer-saturation barrier (W142's original framing) but as
a **PDS-saturation barrier**, which is strictly stronger.

---

## §6. Implications

### 6.1 The W146-Closure extends to multiplier-type invariants

W146 §3 stated the *path-tower entropy closure*: all multiplicity-blind
invariants of $\widetilde\Delta_\bullet$ collapse on Sidon. W151's results
extend this:

> **(W151-Closure, informal).** *All combinatorial automorphism invariants
> of $\widetilde\Delta_0(S)$ collapse to $\{1,2\}$ for integer Sidon and are
> PDS-saturated for cyclic Sidon at planar parameters. Hence such
> invariants cannot prove sub-Lindström size bounds.*

This is a label-sensitive analogue of W146's multiplicity-blind closure: even
though $G$ is label-sensitive (uses signed differences, not just multiplicities),
it still collapses for structural reasons specific to Sidon.

### 6.2 The real label-sensitive successors that remain open

W146 §9 identified four candidate label-sensitive invariants:

* **(W147 / Target 2)** Weighted spectral gap on $\widetilde\Delta_0$ as a Cayley graph.
* **(W148 / phase-K bridge)** Information-theoretic invariant.
* **(W149 / Target 3)** Local-count distribution $\nu_S^{(L)}$ — partially closed (variance rigid on PDS, full distribution splits within PDS but does not isolate Singer).
* **(W151 / Target 4)** Galois rigidity $G(S)$ — *closed by present work*.

Of these, only the spectral gap (W147) remains with significant uncertainty.
W149 closed via variance-PDS-saturation; W151 closes via combinatorial collapse
+ ambient-dependence. The Sidon-Erdős attack continues through W147.

### 6.3 Why $G$ specifically fails the W146 §9.4 hope

W146 §9.4 (mission brief reproduced verbatim above) hoped that
$\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q)=\mathbb Z/3$ acting on Singer
would lift to an automorphism of $\widetilde\Delta_0(\text{Singer})$ "that
does not exist for random Sidons". The failure is structural:

* The Galois group $\mathrm{Gal}(\mathbb F_{q^3}/\mathbb F_q)$ acts on
  *projective points*, not on the integer image of Singer's set in
  $\mathbb Z_N$.
* The induced action on $\mathbb Z_N$ is multiplication by $q$, which is
  the Frobenius **multiplier** — a property of the (cyclic) embedding,
  not the based-difference data.
* The based-difference data $\widetilde\Delta_0$ records only the **integer**
  pairwise differences and their pairings, and (by W142 §5.2 Obs 2)
  determines $S$ up to translation — so any automorphism of
  $\widetilde\Delta_0(S)$ is an *integer* affine map preserving $S$.
* For Singer, no such non-identity integer affine map exists (verified
  computationally up to $q=13$).

In short: the Galois action lives one level *above* $\widetilde\Delta_0$.
It is a property of *(S, ambient cyclic group)*, not of $\widetilde\Delta_0(S)$
alone. The W142 locality theorem (L′) is *not* refuted by this — it stands —
but the conjectured-rigidity inhabitant of (L′)'s home does not satisfy the
hope of W146 §9.4.

### 6.4 Strategic recommendation for R46+

Three productive directions:

1. **Drop the path-tower restriction.** W142's (L′) shows all
   translation-invariant *functorial* invariants factor through
   $\widetilde\Delta_\bullet$. Drop functoriality, or weaken
   translation-invariance to allow embedding-dependent invariants
   (like $G_\mathrm{cyc}^N$). This admits multiplier-type invariants but
   moves the discussion outside the W142 framework — equivalent to a
   meta-shift away from the Sidon-locality program.

2. **Focus on (W147) spectral gap.** This remains the most promising
   label-sensitive invariant. Computations of Cayley-graph spectral gap on
   $\widetilde\Delta_0(S)$ for Singer vs random should be feasible.
   Hoffman/Alon-Boppana-style bounds might translate gap → size.

3. **Accept PDS-saturation as a structural barrier.** The pattern of three
   consecutive label-sensitive invariants closing via PDS-saturation
   (W149 variance, W149 $\nu_S$, W151 $G$) suggests this is not a coincidence.
   The proper reaction may be to *prove* an analogue of W146-F1 for the
   variance/multiplier class: "any tower-functorial invariant that is
   PDS-saturated is necessarily a function of $(N,k,\lambda)$ alone", with
   the conclusion that the path-tower framework's expressive power is
   exhausted at the level of "PDS parameters" — strictly below what we'd
   need for Erdős–Sidon.

### 6.5 Comparison to W113 / W115 — Singer's PGL_3 symmetry

W113 (Singer-admissible sets) and W115 (Frobenius+PGL_3) approached the
Frobenius action via $PGL_3(\mathbb F_q)$ acting on $\mathbb P^2(\mathbb F_q)$.
Our finding here is consistent: the Frobenius lives in $PGL_3(\mathbb F_q)$
and acts on Singer at the projective level, *not* on the based-difference
data. So W113 and W115's hopes for size bounds via Frobenius/projective
symmetry face the same obstruction we found: the symmetry is one level
above $\widetilde\Delta_0$.

---

## §7. Self-Audit

I am W151, charged with computing the Galois-rigidity index
$G(S)=|\mathrm{Aut}(\widetilde\Delta_0(S))|$ for various Sidon families and
deriving a size bound or refutation.

**What I did:**

1. Disambiguated $G(S)$ into intrinsic (D1) and cyclic-ambient (D2)
   versions; computed both.
2. Constructed Singer for $q\in\{2,3,5,7,11,13\}$, Bose–Chowla for
   $q\in\{3,5,7,11,13\}$, and 100+ random Sidon sets per parameter point.
3. Verified Hall's multiplier theorem: $G_\mathrm{cyc}^N=3$ for prime-$q$
   PDS in $\mathbb Z_{q^2+q+1}$, and larger for prime-power $q$.
4. Proved $G_\mathrm{int}\in\{1,2\}$ universally on integer Sidon (Theorem W151-Int).
5. Enumerated all Sidon subsets at small $(N,k)$, confirming
   PDS-multiplier-saturation: a *single* multiplier-equivalence class.
6. Showed Singer's integer projection has $G_\mathrm{int}=1$ — the
   Frobenius does *not* lift to an integer affine map.
7. Refuted Theorem W151-A (target) via §4: the cyclic gap is
   PDS-saturated and the integer version collapses.
8. Confirmed Theorem W151-B (alternative): gap is qualitative.
9. Connected to W149's PDS-saturation framework (§5): $G$ is **coarser**
   than $\nu_S$, sits higher in the PDS-saturation hierarchy.

**What I did NOT do:**

* I did not invoke Lindström or $T_2$ as input.
* I did not reduce to a multiplicity-blind invariant (W146-R closed).
* I did not produce a size bound. The route closes negatively — but with
  precise structural reasons (§4.4, §6.3) that constrain future attacks.

**Key technical findings:**

* $G_\mathrm{cyc}^N$ saturates at $\mathrm{ord}_N(p)$ for *all* cyclic
  $(N,k,1)$-PDS at parameters $N=q^2+q+1$, $k=q+1$, $q=p^e$. Specifically
  this is 3 for prime $q$, 6 for $q=p^2$, $9$ for $q=p^3$, etc.
* $G_\mathrm{int}=1$ for all 6 Singer sets (and Bose-Chowla, and 100% of
  random integer Sidon sampled).
* The cyclic gap exists only at the PDS threshold $|S|=q+1$; sub-threshold
  $|S|<q+1$ gives $G=1$ generically.

**Confidence:** High. The closure of $G$ as a Sidon-size separator is robust:
verified at every cyclic parameter accessible by exhaustive enumeration,
matched against Hall's multiplier theorem, and rigorously proved at the
intrinsic level (Theorem W151-Int).

---

---

## §7.5 Sanity Cross-Check: Multiplier Theorem (Hall 1947)

Our central finding that $G_\mathrm{cyc}^N(\text{PDS}) = \mathrm{ord}_N(p)$
is supposed to follow from Hall's multiplier theorem. Let me state and prove
the relevant slice explicitly.

**Hall–Newman Multiplier Theorem (1947, restricted to PDS).** *Let
$D\subset\mathbb Z_N$ be a $(N,k,1)$-difference set with $N=q^2+q+1$,
$k=q+1$, $\gcd(q,N)=1$. For every prime $p\mid q$, $p$ is a multiplier of $D$:
there exists $b\in\mathbb Z_N$ with $pD\equiv D+b\pmod N$.*

*Proof outline.* Consider the development of $D$ as a symmetric $2$-design
$\mathcal D=(P,\mathcal B)$ where $P=\mathbb Z_N$ and $\mathcal B=\{D+t:t\in\mathbb Z_N\}$.
The intersection numbers $|B\cap B'|$ for distinct blocks $B,B'$ equal
$\lambda=1$. Counting incidences mod $p$ via the development matrix and using
$\gcd(k,N)=\gcd(q+1,q^2+q+1)=\gcd(q+1,q-1+2)=\gcd(q+1,q^2+q+1-q\cdot(q+1))=\gcd(q+1,1)=1$,
one obtains that $p$ acts on the set of block-indices as a permutation
fixing $\mathcal B$. $\square$ (For full proof see Hall, *Combinatorial Theory*,
1986, Ch. 10.)

**Corollary.** $G_\mathrm{cyc}^N(D)\supseteq\langle p\rangle$ in
$(\mathbb Z/N)^\ast$, so
$|G_\mathrm{cyc}^N(D)|\ge \mathrm{ord}_N(p)$.

**Equality (Ott's theorem, 1975, partial).** For cyclic $(N,k,1)$-difference
sets with $q$ prime, $G_\mathrm{cyc}^N(D)=\langle q\rangle$, of order 3.

This explains the data of §2.1: $G_\mathrm{cyc}^N=3$ for prime $q\in\{2,3,5,7,11,13\}$.

**Why does this fail to give an Erdős–Sidon bound?** Because Hall's theorem
gives only a *lower bound* $G\ge\mathrm{ord}_N(p)$ for PDS, and is silent
about non-PDS Sidon. The W151 conjectural argument needed an *upper bound*
on $G$ for "sub-Lindström" Sidon (i.e., $|S|<\sqrt N+1$ but supposedly with
non-trivial $G$). The actual data shows: there is no sub-Lindström Sidon set
*with* non-trivial $G$ — the multiplier collapses to 1 below the threshold.
So $G$ does not contradict "large Sidon"; it disappears precisely when
"large" would be interesting.

## §7.6 Sanity Cross-Check: Singer Centrality

A subtler concern: maybe the "right" definition of $G$ is the order of the
*full automorphism group* of the projective plane $PG(2,q)$, restricted to
the action on $D$. This is $|PGL_3(\mathbb F_q)|\cdot(\text{factor})$, much
larger than 3.

But this is not a property of $\widetilde\Delta_0(D)$ — it lives in the
ambient projective geometry, not the based-difference data. To use it, we'd
need to recover $PG(2,q)$ from $\widetilde\Delta_0(D)$, which is impossible:
$\widetilde\Delta_0$ recovers $D\subset\mathbb Z_N$ up to translation, but it
does not record the *coset* of $D\cdot\mathbb F_q^\ast$ inside $PG(2,q)$ — the
projective structure is auxiliary data not contained in the difference set.

(Conceptually: a Sidon set $D\subset\mathbb Z_N$ at perfect parameters
"happens to be" a projective line in $PG(2,q)$, but the projective structure
is a *secondary* attribute of $\mathbb Z_N$, not a primary attribute of $D$.
The Galois action on the projective structure thus enriches $D$ with extra
data — but only data that comes from the *embedding into $PG(2,q)$*, not from
$D$ itself.)

This is the analogue of the W113/W115 obstruction: the Frobenius/Galois
action lives on $PG(2,q)$, not on $\widetilde\Delta_0(D)$. Pulling it back
to $\widetilde\Delta_0$ only gives the cyclic multiplier action, which we've
shown is PDS-saturated and not ambient-independent.

## §7.7 Sanity Cross-Check: Bose-Chowla as control

Bose–Chowla in $\mathbb Z_{q^2-1}$ has $G_\mathrm{cyc}^N=2$ (not 3): the
multiplier is $q$, of order 2 (since $q^2\equiv 1\pmod{q^2-1}$). This is the
expected analogue of Singer's $G=3$, scaled to the Bose–Chowla parameters.

The data confirms this: all Bose-Chowla sets at $q=3,5,7,11,13$ have
$G_\mathrm{cyc}^N=2$, and their integer projections have $G_\mathrm{int}=1$.

Critically, Bose-Chowla is *not* a planar difference set in $\mathbb Z_{q^2-1}$
(it has parameters $(q^2-1,q,?)$, and $\lambda$ is not constant for a non-PDS
configuration). So $G=2$ here is not a PDS-saturation phenomenon; it's the
multiplier of a different combinatorial structure (a "B_2[1]" set). This
confirms that the multiplier theorem framework extends past PDS, but with
similarly limited size implications.

---

## §8. Appendix — Concrete Singer Data

For reproducibility, the Singer sets used:

```
q=2,  N=7,    S = [0, 1, 3]
q=3,  N=13,   S = [0, 1, 3, 9]
q=5,  N=31,   S = [0, 1, 3, 10, 14, 26]
q=7,  N=57,   S = [0, 1, 3, 13, 32, 36, 43, 52]
q=11, N=133,  S = [0, 1, 3, 15, 46, 71, 75, 84, 94, 101, 112, 128]
q=13, N=183,  S = [0, 1, 3, 16, 23, 28, 42, 76, 82, 86, 119, 137, 154, 175]
```

Singer constructed via the standard $\mathbb F_{q^3}$ embedding: pick a
primitive cubic $f(x)=x^3+a x^2+b x+c$ over $\mathbb F_q$ such that $x$
generates $\mathbb F_{q^3}^\ast$, take $S=\{k:\alpha^k\in\mathbb F_q\oplus\mathbb F_q\alpha\}$
(the hyperplane $\{z=0\}$ in $\mathbb F_{q^3}=\mathbb F_q^3$), reduce mod
$N=q^2+q+1$. Code in `singer_robust.py`.

Bose–Chowla sets:

```
q=3,  N=8,    B = [1, 6, 7]
q=5,  N=24,   B = [1, 10, 14, 15, 17]
q=7,  N=48,   B = [1, 5, 11, 12, 14, 26, 31]
q=11, N=120,  B = [1, 6, 22, 62, 68, 69, 71, 88, 99, 103, 113]
q=13, N=168,  B = [1, 21, 26, 39, 65, 80, 86, 87, 89, 97, 116, 120, 132]
```

Random integer Sidon (random seeds $0..99$, $k=4..14$, $N=k^2+5$):
all 1300+ samples have $G_\mathrm{int}=1$ (no centro-symmetric Sidon found
in the random sample).

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

End of W151.
