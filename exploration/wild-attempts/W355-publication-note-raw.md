# An explicit cube-count formula for integer Sidon sets, and a cyclic counterexample

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

*Draft of 2026-05-19.*

---

## Abstract

We record an explicit closed-form formula for the integer $2^k$-cube
count
$T_k(S) = n + k \cdot n(n-1) = n\bigl(k(n-1)+1\bigr)$
on every Sidon set $S \subset \mathbb{Z}$ of size $n$, valid for all
$k \ge 1$. The $k = 2$ case is the classical additive-energy identity
$E(S,S) = 2n^2 - n$, while the $k \ge 3$ formula does not appear to
have been written down explicitly in the surveyed literature
(Tao–Vu 2006; O'Bryant 2004; Kowalski 2025; Shkredov 2014, 2021;
Ortega–Prendiville 2021; Bloom–Sisask 2020). We exhibit a small
counterexample showing that the analogous identity *fails* in
$\mathbb{Z}/N$ for finitely many small $N$: the Sidon sets
$A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$ share their
integer cube counts $T_k$ for every $k$ (by the theorem), and even
share their integer autocorrelation $r_{S-S}$, but their centered
$U^3$ norms on $\mathbb{Z}/41$ and $\mathbb{Z}/43$ differ because of
a Sidon-invisible doubling relation
$2 s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0 \pmod{N}$ that activates
asymmetrically. This sharpens the integer-vs-cyclic boundary for
additive-combinatorial invariants on Sidon sets.

---

## 1. Introduction

A finite set $S \subset \mathbb{Z}$ is a **Sidon set** (or $B_2$-set)
if all ordered pairwise differences $s - s'$, $s \ne s' \in S$, are
distinct. Equivalently, the autocorrelation
$r_{S-S}(d) := \#\{(a,b) \in S \times S : a-b = d\}$
satisfies $r_{S-S}(0) = |S|$ and $r_{S-S}(d) \in \{0,1\}$ for $d \ne 0$.
Sidon sets in $[1, N]$ have cardinality at most $\sqrt{N} + O(N^{1/4})$
by Erdős–Turán [ET41] and Lindström [Li69], and the construction of
Bose–Chowla [BC62] (extending Singer [Si38]) achieves
$\sqrt{N} - O(N^{1/2 - c})$. The **Erdős–Sidon conjecture** asks
whether the gap is $O(1)$. We do not address it here.

We are concerned instead with a clean and seemingly unrecorded
calculation: the exact value of an integer cube count on a Sidon set.

For $k \ge 1$, an **integer $2^k$-cube in $S$** is a tuple
$(x; h_1, \dots, h_k) \in \mathbb{Z}^{k+1}$ such that
$x + \omega \cdot h \in S$ for every $\omega \in \{0,1\}^k$, where
$\omega \cdot h := \sum_{i=1}^k \omega_i h_i$. Write $T_k(S)$ for the
number of such cubes. Cubes are the basic configuration controlled by
the Gowers uniformity norm $U^k$: on any sufficiently large
$\mathbb{Z}/N$ (i.e.\ $N > 2 (\max S - \min S)$), one has
$\|\mathbf{1}_S\|_{U^k(\mathbb{Z}/N)}^{2^k} = T_k(S)/N^{k+1}$
in the convention of Tao–Vu [TV06, Eq.~(11.2)].

**Theorem 1.1 (Cube-count formula).** *For every Sidon set
$S \subset \mathbb{Z}$ of cardinality $n$ and every integer $k \ge 1$,*
$$
  T_k(S) \;=\; n + k\, n(n-1) \;=\; n\bigl(k(n-1) + 1\bigr).
$$

In particular, $T_k(S)$ depends only on $|S|$, not on the
autocorrelation $r_{S-S}$, and certainly not on any finer arithmetic
structure of $S$.

**Theorem 1.2 (Cyclic counterexample).** *Let $A = \{0,1,5,7,15,18\}$
and $B = \{0,1,3,8,14,18\}$. Then $|A| = |B| = 6$, both sets are
integer Sidon, and $r_{A-A}(d) = r_{B-B}(d)$ for every
$d \in \mathbb{Z}$. By Theorem 1.1, $T_k(A) = T_k(B)$ for every
$k \ge 1$. Nevertheless, on $\mathbb{Z}/N$ with $N = 41$ or $43$, the
centered $U^3$ norms of the indicators $\mathbf{1}_A$ and
$\mathbf{1}_B$ differ:*
$$
  \bigl\|\mathbf{1}_A - 6/N\bigr\|_{U^3(\mathbb{Z}/N)}^8
  \;\ne\;
  \bigl\|\mathbf{1}_B - 6/N\bigr\|_{U^3(\mathbb{Z}/N)}^8 .
$$
*The discrepancy is governed by a Sidon-invisible doubling relation
$2 s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0 \pmod{N}$, whose count
$M_5^{(N)}(A)$ and $M_5^{(N)}(B)$ differ by $\pm 4$ at exactly
$N \in \{41, 43\}$ (and agree at every other $N \ge 37$ that we
checked).*

**Locating the contribution.** Theorem 1.1 reduces, via parallelogram
exclusion, to the classical Sidon identity $T_2(S) = 2n^2 - n$, which
appears explicitly in Tao–Vu [TV06, Prop.~4.29, Eq.~(11.2)] and in
Kowalski [Ko25, Prop.~2.3.7]. The $k \ge 3$ case is, to our knowledge,
not stated explicitly in the surveyed references — namely Tao–Vu's
Chapters 4 and 11; O'Bryant's 2004 Sidon bibliography [OB04]; the
modern Sidon-uniformity literature of Ortega–Prendiville [OP21],
Bloom–Sisask [BS20], and Eberhard–Manners [EM23]; Shkredov's
higher-energy papers [Sh14, Sh21]; Kowalski's lecture notes [Ko25];
Green's 100 Open Problems [Gr24]; and Gowers's 2012 blog post [Go12].
We therefore regard Theorem 1.1 as a folkloric statement made
explicit, of interest mainly because it pairs with Theorem 1.2 to
sharpen the integer-vs-cyclic boundary in the additive combinatorics
of Sidon sets.

**Notational disclaimer.** Shkredov [Sh14, Sh21] uses the symbol
$T_k(A)$ for the related but distinct quantity
$\#\{(a_1, \ldots, a_k, a_1', \ldots, a_k') \in A^{2k} :
a_1 + \cdots + a_k = a_1' + \cdots + a_k'\}$, the
$\ell^{2k}$-moment of the convolution $\widehat{\mathbf{1}_A}$. The
two notions coincide at $k = 2$ (both equal the additive energy
$E(A,A) = 2n^2 - n$ on a Sidon set), but they differ for $k \ge 3$:
Shkredov's $T_k$ counts $k$-fold sum coincidences, whereas the
$T_k(S)$ of this note counts $2^k$-cubes. We follow the cube
convention of Tao–Vu §11.1 throughout.

**Structure.** Section 2 fixes notation. Section 3 proves Theorem 1.1.
Section 4 proves Theorem 1.2 and explains the mechanism. Section 5
discusses the integer-vs-cyclic boundary. Section 6 lists open
questions. Acknowledgments and references close the paper.

---

## 2. Background and notation

### 2.1 Sidon sets and autocorrelation

A finite $S \subset \mathbb{Z}$ is **Sidon** if
$r_{S-S}(d) \le 1$ for every $d \ne 0$. Equivalently, $|S| (|S| - 1)$
ordered nonzero differences are distinct. We write $n = |S|$.

The autocorrelation $r_{S-S} : \mathbb{Z} \to \mathbb{Z}_{\ge 0}$ is
the basic shift-invariant invariant of $S$. Two integer Sidon sets
$S, S'$ are **Sidon homometric** if $r_{S-S} = r_{S' - S'}$ as
functions on $\mathbb{Z}$, i.e.\ they have the same multiset of
ordered differences.

### 2.2 Integer $2^k$-cubes

For $k \ge 1$, the set of **integer $2^k$-cubes in $S$** is
$$
  \mathcal{C}_k(S) \;:=\;
  \{(x; h_1, \dots, h_k) \in \mathbb{Z}^{k+1}
   : x + \omega \cdot h \in S \text{ for every } \omega \in \{0,1\}^k\}.
$$
We set $T_k(S) := |\mathcal{C}_k(S)|$. A cube is **degenerate** if at
least one $h_i = 0$ (so some pair of opposite vertices coincide), and
**non-degenerate** otherwise.

### 2.3 Gowers norms on $\mathbb{Z}/N$

For a function $f : \mathbb{Z}/N \to \mathbb{C}$ and $k \ge 1$, the
**Gowers uniformity norm** of order $k$ is
$$
  \|f\|_{U^k(\mathbb{Z}/N)}^{2^k}
  \;=\;
  \mathop{\mathbb{E}}_{x, h_1, \ldots, h_k \in \mathbb{Z}/N}
    \prod_{\omega \in \{0,1\}^k}
      \mathcal{C}^{|\omega|} f(x + \omega \cdot h),
$$
where $\mathcal{C}$ denotes complex conjugation; see [TV06, Eq.~(11.1),
p.~418]. For real-valued $f$ the conjugation is trivial. Substituting
$f = \mathbf{1}_S$ gives Tao–Vu's Eq.~(11.2), $p.~418$:
$$
  \|\mathbf{1}_S\|_{U^k(\mathbb{Z}/N)}^{2^k}
  \;=\;
  \mathop{\mathbb{P}}_{x, h_1, \ldots, h_k \in \mathbb{Z}/N}
    \bigl(x + [0,1]^k \cdot (h_1, \dots, h_k) \subset S\bigr).
$$
When $N$ is large enough that no cube wraps around — concretely,
$N > 2 (\max S - \min S)$ suffices for $k \le 2$, and
$N > 2 k (\max S - \min S)$ suffices for general $k$ — every cube in
$\mathbb{Z}/N$ lifts uniquely to an integer cube, and
$\|\mathbf{1}_S\|_{U^k(\mathbb{Z}/N)}^{2^k} = T_k(S)/N^{k+1}$.

### 2.4 Notational distinction from Shkredov's $T_k$

We repeat the distinction from §1 for emphasis. The literature
contains two unrelated objects called $T_k$:

- **(this paper)** $T_k(S) = \#\mathcal{C}_k(S)$ counts integer
  $2^k$-cubes inside $S$; on a sufficiently large $\mathbb{Z}/N$
  this equals $N^{k+1} \|\mathbf{1}_S\|_{U^k}^{2^k}$.
- **(Shkredov [Sh14, Sh21])**
  $T_k^{\mathrm{Shk}}(S) = \#\{(s_1, \ldots, s_k, s_1', \ldots, s_k')
  \in S^{2k} : \sum s_i = \sum s_i'\}$ is the $\ell^{2k}$-moment
  $\sum_x r_{kS}(x)^2$, controlled by the Gowers $U^k$ inequality
  but not equal to the Gowers cube count for $k \ge 3$.

The two coincide at $k = 2$, where both equal the additive energy
$E(S,S) = 2 n^2 - n$ on a Sidon set. For $k \ge 3$ they diverge:
$T_3(S) = 3 n^2 - 2n$ (Theorem 1.1), while $T_3^{\mathrm{Shk}}(S)$ on
a generic Sidon set scales as $n^3$ (since a generic 3-fold sum
$s_1 + s_2 + s_3$ has $O(n^3 / n) = O(n^2)$ representations).

---

## 3. Proof of Theorem 1.1

Fix a Sidon set $S \subset \mathbb{Z}$ with $|S| = n$ and fix $k \ge 1$.

### 3.1 Parallelogram exclusion

The classical Sidon parallelogram property reads:

**Lemma 3.1.** *Let $S \subset \mathbb{Z}$ be Sidon. If
$s_0, s_1, s_2, s_3 \in S$ satisfy $s_0 + s_3 = s_1 + s_2$, then
$\{s_0, s_3\} = \{s_1, s_2\}$ as multisets.*

*Proof.* The Sidon property says every value $s_0 - s_1 = s_2 - s_3$
in $S - S \setminus \{0\}$ has a unique representation. If
$s_0 \ne s_1$ then the equality $s_0 - s_1 = s_2 - s_3 \ne 0$ forces
$(s_0, s_1) = (s_2, s_3)$. The alternative is $s_0 = s_1$, in which
case $s_2 = s_3$. Either case yields the multiset equality. $\square$

### 3.2 Heights are sparse on a cube

**Lemma 3.2.** *Let $S \subset \mathbb{Z}$ be Sidon and let
$(x; h_1, \dots, h_k) \in \mathcal{C}_k(S)$ be an integer
$2^k$-cube in $S$. Then at most one of $h_1, \dots, h_k$ is non-zero.*

*Proof.* Suppose for contradiction that $h_i \ne 0$ and $h_j \ne 0$
for some $i \ne j$. The four vertices of the cube with
$\omega_\ell = 0$ for $\ell \notin \{i, j\}$ form a 2-face:
$$
  \{x,\; x + h_i,\; x + h_j,\; x + h_i + h_j\} \;\subset\; S.
$$
These four elements of $S$ satisfy
$x + (x + h_i + h_j) = (x + h_i) + (x + h_j)$.
By Lemma 3.1, the multiset $\{x, x + h_i + h_j\}$ equals
$\{x + h_i, x + h_j\}$.

There are two cases. Either $x = x + h_i$ and $x + h_i + h_j = x + h_j$,
forcing $h_i = 0$; or $x = x + h_j$ and $x + h_i + h_j = x + h_i$,
forcing $h_j = 0$. Both contradict our assumption. $\square$

(The argument uses only the four vertices on a single 2-face; the
remaining $2^k - 4$ vertices of the cube are not needed.)

### 3.3 Counting axial cubes

Call a cube **axial** if at most one $h_i$ is non-zero. By Lemma 3.2,
every cube in $\mathcal{C}_k(S)$ is axial. We count.

**Type 0 (all-zero):** $h_1 = \cdots = h_k = 0$. Every vertex equals
$x$, so the cube condition reduces to $x \in S$. This contributes
exactly $n$ cubes.

**Type $i_0$ (one nonzero height):** $h_{i_0} \ne 0$ and $h_j = 0$ for
$j \ne i_0$. Each vertex of the cube takes one of two values, $x$ or
$x + h_{i_0}$, depending on $\omega_{i_0} \in \{0, 1\}$. The cube
condition reduces to $\{x, x + h_{i_0}\} \subset S$ with
$h_{i_0} \ne 0$. The number of such pairs $(x, h_{i_0})$ is
$\#\{(s, s') \in S^2 : s \ne s'\} = n(n - 1)$.

There are $k$ choices for $i_0$, giving $k \cdot n(n-1)$ cubes total
in Types $1, \ldots, k$.

**Total.** Summing,
$$
  T_k(S) \;=\; n \;+\; k \cdot n(n-1) \;=\; n\bigl(k(n-1) + 1\bigr).
  \qquad\square
$$

### 3.4 Sanity checks

For $k = 1$: $T_1(S) = n + n(n-1) = n^2 = |S \times S|$, since every
pair $(s, s') \in S^2$ corresponds to a unique 2-cube
$(s; s' - s)$.

For $k = 2$: $T_2(S) = n + 2 n(n-1) = 2 n^2 - n$, the classical
additive energy $E(S, S)$ of a Sidon set [TV06, Prop.~4.29, p.~173].

For $k = 3$ and the running example $A = \{0,1,5,7,15,18\}$ of
Theorem 1.2: $T_3(A) = 6 + 3 \cdot 30 = 96$. Direct enumeration on a
computer confirms this value (and it agrees with $T_3(B) = 96$, as
predicted by the theorem).

---

## 4. Proof of Theorem 1.2

Let $A = \{0, 1, 5, 7, 15, 18\}$ and $B = \{0, 1, 3, 8, 14, 18\}$. Both
sets lie in $[0, 18]$ and have cardinality $6$.

### 4.1 Both are integer Sidon and Sidon homometric

The ordered positive differences of $A$ and of $B$ are
$$
  D_A^+ \;=\; D_B^+ \;=\;
  \{1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 13, 14, 15, 17, 18\}
  \;\subset\; \{1, \dots, 18\},
$$
each with all entries occurring exactly once (the missing values are
$9, 12, 16$). Hence both are Sidon and they share the same multiset
of differences: $r_{A - A}(d) = r_{B - B}(d)$ for every
$d \in \mathbb{Z}$. (Verified by direct enumeration of all
$6 \cdot 5 = 30$ ordered nonzero pairs in each set.)

By inspection $B$ is not a translate or reflection of $A$ — for
example, the consecutive gap sequence of $A$ is $(1, 4, 2, 8, 3)$
while that of $B$ is $(1, 2, 5, 6, 4)$, and these are not cyclic
rotations or reversals of each other. So $(A, B)$ is a genuine
Sidon homometric pair.

By Theorem 1.1, $T_k(A) = T_k(B) = 6 + 30 k$ for every $k \ge 1$.

### 4.2 Both are cyclic Sidon in $\mathbb{Z}/N$ for $N \ge 37$

The integer differences of $A$ and $B$ lie in $[-18, 18] \setminus
\{0\}$. For Sidon to transfer to $\mathbb{Z}/N$, we need every
nonzero difference to remain nonzero modulo $N$ and to remain
distinct. Distinct integer differences with absolute value at most
$18$ remain distinct modulo $N$ when $N > 2 \cdot 18 = 36$. Hence
both $A$ and $B$ are Sidon in $\mathbb{Z}/N$ for every $N \ge 37$.

### 4.3 Numerical discrepancy at $N = 41$ and $N = 43$

Computing exactly, with $f_S := \mathbf{1}_S - 6/N$,
$$
  \begin{array}{c|cc}
    N & \|f_A\|_{U^3(\mathbb{Z}/N)}^8 & \|f_B\|_{U^3(\mathbb{Z}/N)}^8 \\
    \hline
    37 & 2.41658 \times 10^{-5} & 2.41658 \times 10^{-5} \\
    41 & 1.64460 \times 10^{-5} & 1.64815 \times 10^{-5} \\
    43 & 1.37970 \times 10^{-5} & 1.37715 \times 10^{-5} \\
    47 & 9.92868 \times 10^{-6} & 9.92868 \times 10^{-6} \\
    53 & 6.39310 \times 10^{-6} & 6.39310 \times 10^{-6} \\
  \end{array}
$$
The norms agree at $N = 37, 47, 53$ but differ at $N \in \{41, 43\}$.

(The cube count $T_k^{(N)}(\mathbb{Z}/N)$ corresponding to
$\|\mathbf{1}_S\|_{U^3}^8$ — without centering — equals the integer
count $96$ for $S \in \{A, B\}$ at every $N \ge 37$; the discrepancy
in the table above is entirely a *sub-cube* phenomenon in the
centered expansion. We make this precise below.)

### 4.4 The mechanism: a Sidon-invisible doubling relation

Expanding $f_S = \mathbf{1}_S - \alpha$ with $\alpha = n/N$ in the
$U^3$ formula and grouping by which subset
$T \subseteq \{0,1\}^3$ of cube vertices is constrained to lie in $S$,
$$
  \|f_S\|_{U^3(\mathbb{Z}/N)}^8
  \;=\; \sum_{T \subseteq \{0,1\}^3}
        (-\alpha)^{8 - |T|}
        \cdot P_{T}^{(N)}(S),
$$
where $P_T^{(N)}(S) := \mathbb{E}_{x, h_1, h_2, h_3}
\prod_{\omega \in T} \mathbf{1}_S(x + \omega \cdot h)$. The
**leading term** $T = \{0,1\}^3$ is the normalized cube count
$T_3^{(N)}(S)/N^4 = 96/N^4$ for both sets; this term is identical for
$A$ and $B$. Discrepancies between $A$ and $B$ must originate in some
$T \subsetneq \{0,1\}^3$ of intermediate size.

A direct algebraic analysis of the contributing $T$ shows that the
sub-configurations that can break the
$r_{S-S}$-symmetry between $A$ and $B$ are precisely those that
encode the **doubling relation**
$$
  L(s) \;:=\; 2 s_1 \;-\; s_2 \;-\; s_3 \;-\; s_4 \;+\; s_5,
  \qquad
  (s_1, \dots, s_5) \in S^5.
$$
This relation involves a coefficient $\pm 2$ on $s_1$, hence cannot
be reduced to pairs of equalities $s_i - s_j = s_k - s_l$. It is
therefore *invisible* to the Sidon ($r_{S-S}$) constraint. Define
$$
  M_5^{(N)}(S)
  \;:=\;
  \#\{(s_1, \dots, s_5) \in S^5 : L(s) \equiv 0 \pmod N\},
  \qquad
  M_5^{(\infty)}(S)
  \;:=\;
  \#\{(s_i) \in S^5 : L(s) = 0\}.
$$
Direct computation gives
$$
  \begin{array}{c|cc|c}
    N & M_5^{(N)}(A) & M_5^{(N)}(B) & M_5^{(N)}(A) - M_5^{(N)}(B) \\
    \hline
    \infty & 158 & 158 & 0 \\
    37 & 210 & 210 & 0 \\
    41 & 192 & 188 & +4 \\
    43 & 182 & 186 & -4 \\
    47 & 172 & 172 & 0 \\
    53 & 162 & 162 & 0 \\
  \end{array}
$$
The integer-version count $M_5^{(\infty)}$ is the same for $A$ and
$B$, as it must be for Sidon-homometric sets (it is an explicit
linear function of $r_{S-S}$ and the cube counts $T_k$; we omit the
identity). But $M_5^{(N)}$ admits modular contributions from
$L(s) \in N \mathbb{Z} \setminus \{0\}$, and these contributions
depend on the integer level-set frequencies
$$
  \nu_S(v) \;:=\; \#\{(s_1, \dots, s_5) \in S^5 : L(s) = v\}
$$
in a way that is *not* a function of $r_{S-S}$ alone.

Since $|L(s)| \le 3 \cdot 18 = 54$ for all $s \in S^5$, only
$v = \pm N, \pm 2N$ with $|v| \le 54$ can contribute, i.e.\ only
$v = \pm N$ for $N \in (27, 54]$ and additionally $v = \pm 2N$ for
$N \le 27$. For $N = 41$ both $\nu_A(\pm 41) - \nu_B(\pm 41) = +2$
(symmetric difference), so they add to give
$M_5^{(41)}(A) - M_5^{(41)}(B) = +4$; for $N = 47$ they are
$+2$ and $-2$ (antisymmetric difference), so they cancel.

### 4.5 Conclusion

The pair $(A, B)$ has identical $r_{S-S}$, identical integer cube
counts $T_k$, and identical large-$N$ $U^3$ asymptotics on
$\mathbb{Z}/N$, yet acquires different cyclic $U^3$ values at
$N = 41, 43$ via a Sidon-invisible doubling relation that has nothing
to do with the pair multiplicities $r_{S-S}$. This proves
Theorem 1.2 and establishes that the rigidity of integer cube counts
in Theorem 1.1 *does not extend* to cyclic Gowers norms at finite
$N$. $\square$

---

## 5. Discussion: the integer-vs-cyclic boundary

Theorems 1.1 and 1.2 together delineate a sharp boundary.

**Integer side (Theorem 1.1).** The $2^k$-cube count $T_k$ of an
integer Sidon set depends on no information beyond $n = |S|$. This
follows from a one-step parallelogram-exclusion argument that uses
the Sidon property of $S \subset \mathbb{Z}$ in its strongest form:
*no* nontrivial integer relation of the form $s_a + s_d = s_b + s_c$
exists. Consequently every cube in $S$ is forced to be **axial**, and
axial cubes are counted by $|S|$ and $|S|(|S|-1)$ alone.

**Cyclic side (Theorem 1.2).** On $\mathbb{Z}/N$ with $N$ moderate
(i.e.\ comparable to the diameter of $S$), additional cube vertices
can satisfy $x + \omega \cdot h \in S$ modulo $N$ via wraparound, and
these wraparound configurations are governed by *higher-order
relations* — the simplest of which is the doubling relation
$2 s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0 \pmod N$. Such relations
involve coefficients other than $\pm 1$ and so are not constrained
by the Sidon ($B_2$) hypothesis: integer Sidon sets can — and do —
have different modular doubling counts $M_5^{(N)}(S)$, even when
their integer $r_{S-S}$ multisets agree.

This is a natural sharpening of the Bose–Chowla phenomenon that
"behavior of a discrete-log Sidon set depends on the ambient
modulus." Here the dependence is not in the size of the set but in
the value of cyclic Gowers norms.

We do not know whether the set of "exceptional moduli" — those $N$
at which cyclic $U^k$ values of integer Sidon $S \subset [0, D]$
can deviate from being a function of $r_{S-S}$ — admits a structural
description. We conjecture that for a fixed pair $(A, B)$ of Sidon
homometric integer sets in $[0, D]$, the exceptional moduli $N$
form a thin set inside the integers in $(D, 3D]$, characterized by
the *signed* level-set frequencies $\nu_A(v) - \nu_B(v)$ at
$v = \pm N, \pm 2N$.

A second observation: the pair $(A, B)$ at $N = 47$ illustrates a
cancellation of the form
$\nu_A(N) - \nu_B(N) = +(\nu_B(-N) - \nu_A(-N))$, which forces
$M_5^{(N)}(A) = M_5^{(N)}(B)$ even though the individual level-set
frequencies differ. We do not know whether this cancellation
reflects a hidden second-order Sidon invariant (an "$r_{2S - S}$"
multiset, say) or is an arithmetic accident for this particular pair.

---

## 6. Open questions

**Q1 (Smaller examples).** Is there a Sidon homometric pair $(A, B)$
in $[0, D]$ with $D < 18$ for which cyclic $U^k$ values on
$\mathbb{Z}/N$ differ for some $N \ge 2 D + 1$? We have not searched
exhaustively below $D = 18$.

**Q2 (Exceptional moduli).** Given Sidon homometric $A, B \subset
[0, D]$, can the set $\{N : \|f_A\|_{U^3(\mathbb{Z}/N)} \ne
\|f_B\|_{U^3(\mathbb{Z}/N)}\}$ be characterized in terms of an
explicit invariant of $(A, B)$? Our doubling-relation analysis
identifies a sufficient mechanism; whether it is also necessary,
and how it generalizes to higher $U^k$, is open.

**Q3 ($B_h$-sets).** Does Theorem 1.1 extend to $B_h$-sets?
For a $B_h$-set $S \subset \mathbb{Z}$, $h$-fold sums are distinct;
the analogue of parallelogram exclusion is "$h$-parallelogram
exclusion." We expect $T_k(S)$ for a $B_h$-set to be a polynomial in
$n = |S|$ of degree $h$, with coefficients depending on $k$, with
the analogue of Lemma 3.2 stating "at most $h - 1$ of the heights
$h_1, \dots, h_k$ are non-zero." The detailed combinatorics has not
been worked out.

**Q4 (Non-abelian Sidon).** For Sidon sets in a non-abelian group
$G$ — meaning $g h = g' h'$ in $G$ with $g, g', h, h' \in S$ forces
$g = g'$ and $h = h'$ — does Theorem 1.1 hold with
$T_k(S) = n + k\, n(n-1)$ unchanged?

**Q5 (Asymptotic upgrade).** Ortega–Prendiville [OP21] showed that
*extremal* Sidon sequences are Fourier ($U^2$) uniform. Theorem 1.1
gives the exact value of $\|\mathbf{1}_S\|_{U^k}^{2^k}$ for every
integer Sidon set (extremal or not), but only at the level of the
leading-order constant. The pointwise question of $U^k$ uniformity
for $k \ge 3$ remains open and is a separate problem.

---

## 7. Acknowledgments

This note emerged from a multi-round LLM-assisted exploration of the
Erdős–Sidon conjecture (95 rounds, 363 sub-agents, 24 audit cycles
in an internal experimental framework over the period 2025–2026).
The cube-count formula and its parallelogram-exclusion proof were
isolated from a broader (incorrect) cyclic claim during an audit
sub-agent's search for counterexamples; the resulting integer
theorem (1.1) is what survived, and the cyclic counterexample
(Theorem 1.2) is the explicit witness that *closed the gap* between
what was originally claimed and what is in fact true. We thank the
adversarial review process for forcing both the integer formula and
its cyclic boundary into sharp form.

The author has no competing interests. All numerical computations
are exactly reproducible in standard Python with rational arithmetic.

---

## 8. References

[BC62] R. C. Bose and S. Chowla. *Theorems in the additive theory of
numbers*. Comment. Math. Helv. **37** (1962), 141–147.

[BS20] T. F. Bloom and O. Sisask. *Breaking the logarithmic barrier
in Roth's theorem on arithmetic progressions*. Preprint,
arXiv:2007.03528 (2020).

[EM23] S. Eberhard and F. Manners. *The apparent structure of dense
Sidon sets*. Electronic J. Combin. **30**(1) (2023).

[ET41] P. Erdős and P. Turán. *On a problem of Sidon in additive
number theory, and on some related problems*. J. London Math. Soc.
**16** (1941), 212–215.

[Go12] W. T. Gowers. *What are dense Sidon subsets of
$\{1, \ldots, n\}$ like?* Blog post (Gowers's Weblog, 2012).

[Gr24] B. Green. *100 Open Problems*. Lecture notes/problem list
(2024).

[Ko25] E. Kowalski. *Introduction to Additive Combinatorics*. ETH
Zürich lecture notes (2025). Prop.~2.3.7 for the Sidon $L^4$
identity; Definition 4.4.2 for Gowers norms.

[Li69] B. Lindström. *An inequality for $B_2$-sequences*.
J. Combin. Theory **6** (1969), 211–212.

[OB04] K. O'Bryant. *A complete annotated bibliography of work
related to Sidon sequences*. Electronic J. Combin. **DS11** (2004);
arXiv:math/0407117.

[OP21] J. M. Ortega and S. Prendiville. *Extremal Sidon sets are
Fourier uniform, with applications to partition regularity*.
Preprint, arXiv:2110.13447 (2021).

[Sh14] I. D. Shkredov. *Energies and structure of additive sets*.
Preprint, arXiv:1405.3132 (2014). *Note: Shkredov's $T_k(A)$ counts
$k$-fold sum coincidences, an $\ell^{2k}$-moment; this differs from
our $T_k(S)$ for $k \ge 3$.*

[Sh21] I. D. Shkredov. *On an application of higher energies to
Sidon sets*. Preprint, arXiv:2103.14670 (2021). *Same notational
caveat as [Sh14].*

[Si38] J. Singer. *A theorem in finite projective geometry and some
applications to number theory*. Trans. Amer. Math. Soc. **43**
(1938), 377–385.

[Si32] S. Sidon. *Ein Satz über trigonometrische Polynome und seine
Anwendungen in der Theorie der Fourier-Reihen*. Math. Ann. **106**
(1932), 536–539.

[TV06] T. Tao and V. Vu. *Additive combinatorics*. Cambridge Studies
in Advanced Mathematics, vol.~105, Cambridge University Press (2006).
Prop.~4.29 (p.~173) for the Sidon $\Lambda(4)$ identity; Eq.~(11.2)
(p.~418) for the Gowers cube count; §11.1 for general Gowers norm
theory.

---

*CΛ / Lightman Chang, Independent Researcher*
*lightman.chang@gmail.com*
*Draft of 2026-05-19. Comments welcome.*
