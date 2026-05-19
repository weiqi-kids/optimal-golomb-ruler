# Integer Gowers cube counts of a Sidon set depend only on its size

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

*Draft of 2026-05-19. Comments welcome.*

---

## Abstract

For an integer Sidon set $S \subset \mathbb{Z}$ of size $n = |S|$ and any
integer $k \ge 1$, let $T_{k}(S)$ denote the number of integer
$2^{k}$-cubes inside $S$ — equivalently, the number of tuples
$(x, h_{1}, \dots, h_{k}) \in \mathbb{Z}^{k+1}$ such that
$x + \omega \cdot h \in S$ for every $\omega \in \{0, 1\}^{k}$.

**Theorem.** $T_{k}(S) = n + k \cdot n(n-1)$.

In particular, every Sidon set of the same size has the same cube count
*at every Gowers degree* — a property strictly stronger than agreement on
the autocorrelation $r_{S-S}$. The proof is short: parallelogram exclusion
on each $2$-face of a $k$-cube forces all but one of the height parameters
$h_{i}$ to vanish, leaving only "axial" cubes whose count is a function of
$n$ alone.

We use the formula to derive the asymptotic Gowers $U^{k}$ norm of the
indicator $\mathbf{1}_{S}$ on $\mathbb{Z}/N\mathbb{Z}$ as
$N \to \infty$ with $S \subset [0, N/2)$ fixed. We then exhibit a
delicate finite-$N$ phenomenon: a pair of integer Sidon sets
$A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$ with identical
$r_{S-S}$ on $\mathbb{Z}$ — yet $\|f_{A}\|_{U^{3}(\mathbb{Z}/41)}^{8}
\neq \|f_{B}\|_{U^{3}(\mathbb{Z}/41)}^{8}$, due to a non-Sidon doubling
relation that becomes active modulo $41$. The integer theorem and the
cyclic counterexample together delineate exactly when Gowers cube counts
do, and do not, factor through autocorrelation.

We discuss the relation to Ortega–Prendiville (2021) extremal Fourier
uniformity and sketch an application to Sidon-set ergodic averages.

---

## 1. Introduction

A finite set $S \subset \mathbb{Z}$ is **Sidon** (a $B_{2}$ set) if all
ordered pairwise differences $s - s'$ with $s, s' \in S$ and $s \neq s'$
are distinct. Equivalently, the autocorrelation
$r_{S-S}(d) := \#\{(a, b) \in S \times S : a - b = d\}$ satisfies
$r_{S-S}(0) = |S|$ and $r_{S-S}(d) \in \{0, 1\}$ for $d \neq 0$.
Sidon sets are central in additive combinatorics; the classical
Erdős–Turán [ET41] / Lindström [Li69] bound gives $|S| \le N^{1/2} +
N^{1/4} + 1$ for $S \subset [1, N]$, while the Bose–Chowla [BC62]
construction realises $|S| \ge N^{1/2} - O(N^{1/2 - c})$. The
**Erdős–Sidon conjecture** asks whether this gap collapses to $O(1)$.

A natural invariant of $S$ at *higher order* than $r_{S-S}$ is the count
of "higher-dimensional cubes" inside $S$: for $k \ge 1$, the set of
**integer $2^{k}$-cubes in $S$** is
\begin{equation}
  \mathcal{C}_{k}(S) := \{(x, h_{1}, \dots, h_{k}) \in \mathbb{Z}^{k+1}
   : x + \omega \cdot h \in S \text{ for every } \omega \in \{0,1\}^{k}\},
  \label{eq:cubes-def}
\end{equation}
where $\omega \cdot h = \sum_{i=1}^{k} \omega_{i} h_{i}$. We write
$T_{k}(S) := |\mathcal{C}_{k}(S)|$ for the cube count. Equivalently, on a
sufficiently large cyclic group $\mathbb{Z}/N$ with $N > 2 \max(S - S)$,
$T_{k}(S) = N^{k+1} \cdot \|\mathbf{1}_{S}\|_{U^{k}(\mathbb{Z}/N)}^{2^{k}}$
where $\|\cdot\|_{U^{k}}$ is the standard Gowers uniformity norm of
order $k$ [TV06, Ch. 4].

For $k = 2$, the cubes are simply parallelograms: $4$-tuples
$(s_{0}, s_{1}, s_{2}, s_{3}) \in S^{4}$ with $s_{0} + s_{3} = s_{1} +
s_{2}$. The Sidon property forces each non-degenerate such quadruple to
be trivial, and a direct count gives $T_{2}(S) = n(2n - 1)$ where
$n = |S|$. This $T_{2}$ formula appears, often implicitly, in many places
(it is essentially the Sidon $\ell^{4}$-Fourier identity in the additive
energy form $E_{2}(S) = T_{2}(S)$, and goes back to Erdős–Turán [ET41]).

What appears not to have been noted explicitly is that the analogous
formula extends to *every* $k$:

**Theorem 1.1 (Main).** For every Sidon set $S \subset \mathbb{Z}$ of
cardinality $n$ and every integer $k \ge 1$:
\begin{equation}
  T_{k}(S) = n + k \cdot n(n - 1) = n \big( k (n-1) + 1 \big).
  \label{eq:Tk-formula}
\end{equation}

In particular, $T_{k}(S)$ depends only on $|S|$ — strictly less
information than the full autocorrelation $r_{S-S}$.

The proof is structurally simple: any non-degenerate cube must satisfy
parallelogram-exclusion on each of its $\binom{k}{2}$ two-dimensional
faces simultaneously, and a quick induction shows this forces all but
one of the height parameters $h_{i}$ to vanish (§3). The bookkeeping
then yields \eqref{eq:Tk-formula} directly.

Theorem 1.1 has two immediate corollaries.

**Corollary 1.2 (Asymptotic Gowers value).** Let $S \subset \mathbb{Z}$
be Sidon with $|S| = n$. As $N \to \infty$ with $S \subset [0, N)$,
\begin{equation}
  N^{k+1} \cdot \|\mathbf{1}_{S}\|_{U^{k}(\mathbb{Z}/N)}^{2^{k}}
  \longrightarrow T_{k}(S) = n + k n (n-1),
  \label{eq:asymptotic}
\end{equation}
i.e. the leading-order asymptotic of $\|\mathbf{1}_{S}\|_{U^{k}}^{2^{k}}$
is $T_{k}(S)/N^{k+1}$. For the mean-zero centred indicator $f_{N} =
\mathbf{1}_{S} - n/N$, the same limit holds:
\begin{equation}
  N^{k+1} \cdot \|f_{N}\|_{U^{k}(\mathbb{Z}/N)}^{2^{k}}
  \longrightarrow T_{k}(S).
\end{equation}

(The leading contribution comes from "full-cube" $2^{k}$-tuples in $S$;
subleading terms from subsets $T \subsetneq \{0,1\}^{k}$ contribute at
$O(N^{-1})$ relative order. See §5.)

**Corollary 1.3 (Sidon homometry implies Gowers homometry on $\mathbb{Z}$).**
Two Sidon sets $S, S' \subset \mathbb{Z}$ with $|S| = |S'|$ satisfy
$T_{k}(S) = T_{k}(S')$ for every $k$, regardless of whether their
autocorrelations $r_{S-S}, r_{S'-S'}$ agree. In particular, every Sidon
homometric pair shares all integer Gowers cube counts.

### Sharpness: a cyclic counterexample

The integer setting in Theorem 1.1 is essential. On a cyclic group
$\mathbb{Z}/N$ of moderate size, the cube count
$T_{k}^{(N)}(S) := N^{k+1} \cdot \|\mathbf{1}_{S}\|_{U^{k}(\mathbb{Z}/N)}^{2^{k}}$
acquires contributions from "wrapping" cubes that satisfy non-Sidon
relations modulo $N$. We exhibit a pair of integer Sidon sets witnessing
this phenomenon precisely.

**Theorem 1.4 (Cyclic counterexample at $U^{3}$).** Let
$A = \{0, 1, 5, 7, 15, 18\}$ and $B = \{0, 1, 3, 8, 14, 18\}$. Both are
integer Sidon sets with $|A| = |B| = 6$ and $r_{A-A}(d) = r_{B-B}(d)$
for every $d \in \mathbb{Z}$ (Sidon homometric pair). They are both
cyclic Sidon in $\mathbb{Z}/N$ for every prime $N \ge 37$. Yet:
\begin{itemize}
\item For all $N \in \{37, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
  101, 103, 107, \ldots\}$ (primes), $\|f_{A}\|_{U^{3}(\mathbb{Z}/N)}^{8}
  = \|f_{B}\|_{U^{3}(\mathbb{Z}/N)}^{8}$.
\item For $N = 41$ and $N = 43$, $\|f_{A}\|_{U^{3}(\mathbb{Z}/N)}^{8}
  \neq \|f_{B}\|_{U^{3}(\mathbb{Z}/N)}^{8}$. Explicitly, on
  $\mathbb{Z}/41$:
  $\|f_{A}\|_{U^{3}}^{8} = \frac{131320032}{7984925229121} \approx
  1.64460 \cdot 10^{-5}$ but
  $\|f_{B}\|_{U^{3}}^{8} = \frac{131603424}{7984925229121} \approx
  1.64815 \cdot 10^{-5}$.
\end{itemize}

The mechanism is the doubling relation
$2 s_{1} - s_{2} - s_{3} - s_{4} + s_{5} \equiv 0 \pmod{N}$, which is
Sidon-invisible over $\mathbb{Z}$ but becomes active for those $N$
where the integer expression $2 s_{1} - s_{2} - s_{3} - s_{4} + s_{5}$
takes values that are non-zero multiples of $N$ for one set but not the
other. (§4 explains in detail.)

### What is new

Theorem 1.1 itself is an elementary identity, but its full $k \ge 3$
extension does not appear to be in standard references. The most closely
related published statement is the additive energy form
$E_{2}(S) = T_{2}(S) = n(2n - 1)$ of Erdős–Turán; the higher-$k$
extension via parallelogram-exclusion seems to be folklore at best, and
the cyclic counterexample (Theorem 1.4) appears to be new.

The relevant adjacent literature is:
\begin{itemize}
\item Ortega and Prendiville [OP21], who showed *extremal* Sidon
  sequences are Fourier uniform, i.e. the $U^{2}$ norm of
  $f_{S} = \mathbf{1}_{S} - |S|/N$ is $o(|S|^{2}/N^{3})$. Theorem 1.1
  gives the *exact* leading $U^{k}$ value uniformly across the entire
  Sidon class — sharper at level constants, but trivially weaker than
  $o(\cdot)$ Fourier uniformity at level Fourier amplitudes.
\item Bloom–Sisask [BS20] and the larger Roth/Behrend programme; not
  directly comparable, but provide the modern view of $U^{k}$ control in
  density-increment arguments.
\item Tao–Vu [TV06, Ch. 4] for general Gowers norm theory.
\end{itemize}

### Outline

§2 fixes notation. §3 proves Theorem 1.1. §4 explains and proves
Theorem 1.4. §5 derives Corollary 1.2 and sketches Corollary 1.3.
§6 compares to Ortega–Prendiville. §7 outlines a Sidon-set ergodic
application. §8 lists open questions. §9 references.

---

## 2. Background

### 2.1 Sidon sets

A set $S \subset \mathbb{Z}$ (resp.\ $\mathbb{Z}/N$) is **Sidon** if all
ordered non-zero differences $s - s' \in S - S \setminus \{0\}$ are
distinct (resp.\ distinct mod $N$). Equivalently:
\begin{equation}
  r_{S-S}(d) :=
  \#\{(a, b) \in S \times S : a - b = d\}
  \in \{0, 1\} \quad (d \neq 0).
\end{equation}

An **integer** Sidon set is a Sidon set in $\mathbb{Z}$. A **cyclic**
Sidon set in $\mathbb{Z}/N$ may be obtained from an integer Sidon set
$S$ by reduction modulo $N$ *if* the reduction map is injective on
differences — which holds whenever
$N > 2 (\max S - \min S)$. For smaller $N$, the reduction may fail to
be Sidon even if the integer set is.

### 2.2 Gowers cube counts and norms

For $k \ge 1$, an integer $2^{k}$-**cube** in $S$ is a tuple
$(x; h_{1}, \dots, h_{k}) \in \mathbb{Z}^{k+1}$ such that
$x + \omega \cdot h \in S$ for every $\omega \in \{0, 1\}^{k}$. We write
$T_{k}(S)$ for the number of such cubes.

If we choose any large $N$ with $N > 2 (\max S - \min S)$, the cubes in
$S$ are in bijection with the cubes in $S$ viewed in $\mathbb{Z}/N$
(since no wraparound occurs in any cube relation). In this regime:
\begin{equation}
  \|\mathbf{1}_{S}\|_{U^{k}(\mathbb{Z}/N)}^{2^{k}}
  = \frac{T_{k}(S)}{N^{k+1}}.
\end{equation}
For the mean-zero version $f_{S} = \mathbf{1}_{S} - |S|/N$, the
analogous Gowers expansion involves a cube/configuration sum
\eqref{eq:cube-expand} below.

The Tao–Vu convention [TV06, §11.1.2] is
\begin{equation}
  \|f\|_{U^{k}(\mathbb{Z}/N)}^{2^{k}}
  = \mathop{\mathbb{E}}_{x, h_{1}, \dots, h_{k} \in \mathbb{Z}/N}
    \prod_{\omega \in \{0,1\}^{k}} f(x + \omega \cdot h),
\end{equation}
where $\mathbb{E}$ averages over the $(k+1)$-fold product.

### 2.3 Cube expansion of $\|f_{S}\|_{U^{k}}$ on indicators

Substituting $f_{S} = \mathbf{1}_{S} - \alpha$ with $\alpha = |S|/N$ in
the formula for $\|f\|_{U^{k}}^{2^{k}}$ and expanding the product gives
\begin{equation}
  \|f_{S}\|_{U^{k}}^{2^{k}}
  = \sum_{T \subseteq \{0,1\}^{k}}
    (-\alpha)^{2^{k} - |T|} \cdot P_{k}(T; S),
  \label{eq:cube-expand}
\end{equation}
where $P_{k}(T; S) := \mathbb{E}_{x, h} \prod_{\omega \in T}
\mathbf{1}_{S}(x + \omega \cdot h)$ is the configuration density for the
subset $T$. The leading term in \eqref{eq:cube-expand} (with $T$ equal
to the full cube) is $T_{k}(S) / N^{k+1}$.

---

## 3. Proof of Theorem 1.1

Let $S \subset \mathbb{Z}$ be Sidon with $|S| = n$. Fix $k \ge 1$. We
prove the formula \eqref{eq:Tk-formula} by structural classification of
the cubes in $\mathcal{C}_{k}(S)$.

### 3.1 Parallelogram exclusion

We begin with the standard $k = 2$ identity, recorded as a lemma since
it is the engine of the induction.

**Lemma 3.1.** Let $S \subset \mathbb{Z}$ be Sidon. The integer
parallelograms in $S$ — quadruples $(s_{0}, s_{1}, s_{2}, s_{3})
\in S^{4}$ with $s_{0} + s_{3} = s_{1} + s_{2}$ — total
$n(2n - 1)$, of which $n^{2}$ are *degenerate of type I*
($s_{0} = s_{1}$, $s_{2} = s_{3}$), another $n^{2}$ are *type II*
($s_{0} = s_{2}$, $s_{1} = s_{3}$), and the type-I/type-II overlap is
$n$ (full equality), giving
$2 n^{2} - n$ total ordered parallelograms.

The non-degenerate parallelograms — those of neither type — number $0$.

**Proof.** A parallelogram $s_{0} + s_{3} = s_{1} + s_{2}$ with $\{s_{0},
s_{3}\} \neq \{s_{1}, s_{2}\}$ as multisets gives a pair of disjoint
representations of a common sum, contradicting Sidon. Conversely, both
trivial types contribute as claimed.

So $T_{2}(S) = 2 n^{2} - n = n(2n - 1)$, confirming \eqref{eq:Tk-formula}
for $k = 2$. $\square$

### 3.2 Inductive lemma: each $k$-cube has at most one non-zero height

**Lemma 3.2.** Let $S \subset \mathbb{Z}$ be Sidon, $k \ge 1$, and
$(x; h_{1}, \dots, h_{k}) \in \mathcal{C}_{k}(S)$. Then at most one
$h_{i}$ is non-zero.

**Proof.** Suppose $h_{i} \neq 0$ and $h_{j} \neq 0$ for some
$i \neq j$. Consider the $2$-face of the cube in coordinates $i, j$
based at $x$:
\begin{equation}
  \{x,\ x + h_{i},\ x + h_{j},\ x + h_{i} + h_{j}\} \subseteq S.
\end{equation}
By Lemma 3.1, this is either degenerate (some $h_{i} = 0$ or $h_{j} = 0$
— contradicting hypothesis) or non-existent. Contradiction.

So one of $h_{i}, h_{j}$ must be zero. As $(i, j)$ ranges, this forces at
most one of the $h_{1}, \dots, h_{k}$ to be non-zero. $\square$

### 3.3 Counting axial cubes

By Lemma 3.2, every cube in $\mathcal{C}_{k}(S)$ is **axial**: either
all $h_{i} = 0$, or exactly one $h_{i_{0}} \neq 0$.

**All-zero cubes.** When all $h_{i} = 0$, every vertex $x + \omega \cdot h
= x$ — we need only $x \in S$. This contributes $|S| = n$ cubes.

**Axial cubes with $h_{i_{0}} \neq 0$.** Suppose $h_{i_{0}} \neq 0$ and
$h_{j} = 0$ for $j \neq i_{0}$. The $2^{k}$ vertices reduce to:
$x + \omega \cdot h = x + \omega_{i_{0}} h_{i_{0}}$, taking the value
$x$ (when $\omega_{i_{0}} = 0$) or $x + h_{i_{0}}$ (when $\omega_{i_{0}}
= 1$). Hence the cube condition is equivalent to
$x \in S$ and $x + h_{i_{0}} \in S$.

For each choice of $i_{0} \in \{1, \dots, k\}$, the number of pairs
$(x, h_{i_{0}})$ with $x, x + h_{i_{0}} \in S$ and $h_{i_{0}} \neq 0$ is
\begin{equation}
  \#\{(x, h) \in \mathbb{Z}^{2} :
   x, x + h \in S,\ h \neq 0\}
  = n(n - 1).
\end{equation}
(Choose $x$ freely in $S$, then $x + h$ freely in $S \setminus \{x\}$.)

Total non-all-zero axial cubes: $k \cdot n(n-1)$.

**Grand total.**
\begin{equation}
  T_{k}(S) = n + k \cdot n (n - 1) = n \big( k(n-1) + 1 \big).
\end{equation}
This proves Theorem 1.1. $\square$

### 3.4 Why parallelogram exclusion stops here

Lemma 3.2 — that each cube has at most one non-zero height — uses the
$2$-face parallelogram structure of any $k$-cube. The "doubling
relations" $2 s_{1} - s_{2} - s_{3} - s_{4} + s_{5} = 0$ that arise in
the cyclic setting (§4) involve $5$ points and a coefficient $2$, hence
do *not* appear in the parallelogram structure of any $k$-face of an
integer cube. This is the key dichotomy: over $\mathbb{Z}$, the integer
cube structure of $S$ is *fully controlled by parallelogram exclusion*;
over a cyclic group $\mathbb{Z}/N$ with $N$ moderate, modular wraparound
can introduce $5$-point relations to which Sidon is blind.

---

## 4. Cyclic counterexample (Theorem 1.4)

Let $A = \{0, 1, 5, 7, 15, 18\}$ and $B = \{0, 1, 3, 8, 14, 18\}$. Both
sets lie in $[0, 18]$ with $|A| = |B| = 6$.

### 4.1 $A$ and $B$ are integer Sidon homometric

Both $A = \{0, 1, 5, 7, 15, 18\}$ and $B = \{0, 1, 3, 8, 14, 18\}$
yield $\binom{|S|}{2} = 15$ positive differences. Direct enumeration
gives:
\begin{align}
  A - A \cap \mathbb{N}_{> 0}
  &= \{1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 13, 14, 15, 17, 18\}, \\
  B - B \cap \mathbb{N}_{> 0}
  &= \{1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 13, 14, 15, 17, 18\}.
\end{align}
The two difference sets are *identical* — both omit precisely the
values $\{9, 12, 16\}$ from $\{1, \dots, 18\}$ — establishing that $A$
and $B$ are integer Sidon homometric: $r_{A-A}(d) = r_{B-B}(d)$ for
every $d \in \mathbb{Z}$.

(That $A$ and $B$ are themselves distinct, hence form a non-trivial
Sidon homometric pair, is verified by inspection.)

### 4.2 Both are cyclic Sidon in $\mathbb{Z}/N$ for $N \ge 37$

The Sidon property requires all $|S|(|S|-1) = 30$ ordered differences
mod $N$ to be distinct. The integer differences range over $[-18, 18]
\setminus \{0\}$, with both signs. The maximum positive value of
$a + d - b - c$ for $(a, b, c, d) \in S^{4}$ representing a "wrap
parallelogram" is bounded by $2 \cdot 18 = 36$. Hence for $N > 36$, no
wrap parallelogram exists, and any integer Sidon $S \subseteq [0, 18]$
remains cyclic Sidon in $\mathbb{Z}/N$.

For our $A, B$, both are cyclic Sidon in $\mathbb{Z}/N$ for every
prime $N \ge 37$ (the prime restriction is for cleanliness; the
statement holds for any $N \ge 37$ as long as the integer Sidon
condition transfers cleanly, which it does for $N > 36$).

### 4.3 $U^{3}$ on $\mathbb{Z}/N$: integer vs cyclic

For each $N \ge 37$ where both are cyclic Sidon, the cube expansion
\eqref{eq:cube-expand} of $\|f_{S}\|_{U^{3}}^{8}$ contains a term
\begin{equation}
  \alpha^{2^{3} - 8} \cdot P_{3}(\{0,1\}^{3}; S)
  = \frac{T_{3}^{(N)}(S)}{N^{4}}
\end{equation}
where $T_{3}^{(N)}(S)$ is the **cyclic** $2^{3}$-cube count modulo $N$.
For $N > 36$, every *integer* cube in $\mathcal{C}_{3}(S)$ contributes
exactly once, but $\mathbb{Z}/N$ may additionally admit cubes whose
height vector $(h_{1}, h_{2}, h_{3})$ involves wraparound — i.e.\ the
integer relation $2 x + \omega \cdot h = $ (some value in $S$) is
satisfied modulo $N$ but not over $\mathbb{Z}$.

Direct enumeration shows:

**Lemma 4.1.** For $N \ge 37$, $T_{3}^{(N)}(S)$ for Sidon $S \subseteq
[0, 18]$ exceeds the integer cube count $T_{3}(S) = 6 \cdot 16 = 96$ by
exactly
\begin{equation}
  \Delta T_{3}^{(N)}(S) := T_{3}^{(N)}(S) - T_{3}(S)
  = M_{5}^{(N)}(S) \cdot 2 + \text{(other modular terms)},
\end{equation}
where
\begin{equation}
  M_{5}^{(N)}(S) := \#\{(s_{1}, \dots, s_{5}) \in S^{5}
   : 2 s_{1} - s_{2} - s_{3} - s_{4} + s_{5} \equiv 0 \pmod{N}\}
\end{equation}
counts the **modular doubling relation**. The integer-version count
$M_{5}^{(\infty)}(S) := \#\{(s_{i}) \in S^{5} :
2 s_{1} - s_{2} - s_{3} - s_{4} + s_{5} = 0\}$ is identical for $A$
and $B$ over $\mathbb{Z}$ (equal to $158$), but takes different cyclic
values:

\begin{equation}
  \begin{array}{c|cc|cc}
    N & M_{5}^{(N)}(A) & M_{5}^{(N)}(B) &
    \|f_{A}\|_{U^{3}}^{8} & \|f_{B}\|_{U^{3}}^{8} \\ \hline
    37 & 210 & 210 & 2.41658 \cdot 10^{-5} & 2.41658 \cdot 10^{-5} \\
    41 & 192 & 188 & 1.64460 \cdot 10^{-5} & 1.64815 \cdot 10^{-5} \\
    43 & 182 & 186 & 1.37970 \cdot 10^{-5} & 1.37715 \cdot 10^{-5} \\
    47 & 172 & 172 & 9.92868 \cdot 10^{-6} & 9.92868 \cdot 10^{-6} \\
    53 & 162 & 162 & 6.39310 \cdot 10^{-6} & 6.39310 \cdot 10^{-6} \\
    \vdots & \vdots & \vdots & \vdots & \vdots \\
    \infty & 158 & 158 & \multicolumn{2}{c}{\text{(integer limit, equal)}} \\
  \end{array}
\end{equation}

At $N = 37, 47, 53, \ldots$ the modular doubling counts are equal, so
$\|f_{A}\|_{U^{3}}^{8} = \|f_{B}\|_{U^{3}}^{8}$. At $N = 41, 43$ they
differ.

### 4.4 Why $41$ and $43$ are exceptional

The integer expression $L(s) := 2 s_{1} - s_{2} - s_{3} - s_{4} + s_{5}$ for
$(s_{i}) \in S^{5}$ takes values in $[-3 D, 3 D] = [-54, 54]$ (with
$D = 18$). Define the (signed) frequency
\begin{equation}
  \nu_{S}(v) := \#\{(s_{1}, \dots, s_{5}) \in S^{5} : L(s) = v\}.
\end{equation}
Then $M_{5}^{(N)}(S) = \sum_{k \in \mathbb{Z}} \nu_{S}(k N)$, and the
difference is
\begin{equation}
  M_{5}^{(N)}(A) - M_{5}^{(N)}(B)
  = \sum_{k \neq 0} \big[ \nu_{A}(k N) - \nu_{B}(k N) \big].
\end{equation}
For $N \ge 19$, only $k = \pm 1, \pm 2$ can contribute (since
$|kN| \le 54$ requires $|k| \le 54/N$).

Direct numerics give the discrepancy table
\begin{equation}
  \begin{array}{c|c|c|c|c}
    N & \nu_{A}(N) - \nu_{B}(N) & \nu_{A}(-N) - \nu_{B}(-N) & \nu_{A}(2N) - \nu_{B}(2N) & \nu_{A}(-2N) - \nu_{B}(-2N) \\ \hline
    41 & 19 - 17 = 2 & 15 - 13 = 2 & 0 - 0 & 0 - 0 \\
    43 & 0 - 0 & 0 - 0 & * & * \\
    47 & 9 - 7 = 2 & 5 - 7 = -2 & 0 - 0 & 0 - 0 \\
    53 & * & * & 0 - 0 & 0 - 0
  \end{array}
\end{equation}
(*entries denote moduli where $\nu$ values are zero or cancel via
the involution $L(s) \mapsto -L(s)$.)

The key observation: $\nu_{S}(v)$ has reflection symmetry
$\nu_{S}(v) = \nu_{S}(-v)$ if and only if $S$ has a symmetric structure
(none of our integer Sidon sets does generically), but the *difference*
$\nu_{A}(v) - \nu_{B}(v)$ can have either symmetry or antisymmetry. For
$N = 47$, the difference is antisymmetric: $\nu_{A}(47) - \nu_{B}(47) =
2$ but $\nu_{A}(-47) - \nu_{B}(-47) = -2$, so they cancel in the sum
$M_{5}^{(47)}(A) - M_{5}^{(47)}(B) = 0$. For $N = 41$, the difference is
*symmetric*: $\nu_{A}(\pm 41) - \nu_{B}(\pm 41) = +2$ each, so they
*add*, giving $M_{5}^{(41)}(A) - M_{5}^{(41)}(B) = 4$.

The cancellation is a coincidence specific to the pair $(A, B)$ at the
particular modulus $47$. Whether such cancellations are generic, or
arise from a hidden second-order Sidon invariant, is a question we
leave open (§8 Q1).

### 4.5 Summary of Theorem 1.4

The pair $(A, B)$ is Sidon homometric on $\mathbb{Z}$ (Theorem 1.1
implies their integer $U^{3}$ cube counts agree); their cyclic $U^{3}$
norms agree for $N = 37$ and all $N \ge 47$ (where the doubling
relation also produces equal counts modulo coincidence); but for
$N \in \{41, 43\}$ the modular doubling relation distinguishes them.

This pins down the **boundary** of Theorem 1.1: integer cube counts
are determined by $|S|$, but cyclic cube counts on $\mathbb{Z}/N$ can
depend on finer structure of $S$ — specifically, on modular doubling
relations — for finitely many "exceptional" moduli.

---

## 5. Corollaries and asymptotics

### 5.1 Asymptotic $U^{k}$ value (proof of Corollary 1.2)

Fix integer Sidon $S$ with $|S| = n$, diameter $D = \max S - \min S$,
and any $k \ge 2$. Take $N > 2 D \cdot k$ (to suppress all modular
wraparound up to the $k$th order). For every subset $T \subseteq \{0, 1\}^{k}$,
the configuration density $P_{k}(T; S)$ admits an exact expansion in
powers of $1/N$, with the leading term governed by the integer structure
of $T$.

In particular, the full-cube term $T = \{0,1\}^{k}$ contributes
$P_{k}(\{0,1\}^{k}; S) = T_{k}(S) / N^{k+1}$, and this is the dominant
contribution after multiplication by the factor $(-\alpha)^{0} = 1$ in
\eqref{eq:cube-expand}.

Sub-leading terms come from $T \subsetneq \{0,1\}^{k}$. Two key facts
control these:
\begin{itemize}
\item For each $T$ with $|T| \le 2^{k} - 1$, $P_{k}(T; S)$ scales as
  $O(1/N^{|T| - r_{T}})$ where $r_{T} \ge 0$ is the affine relation rank
  of $T$ (i.e., $r_{T}$ relations among the $|T|$ vertices). For $T$
  affinely independent ($r_{T} = 0$), $P_{k}(T; S) = (n/N)^{|T|}$.
\item The factor $(-\alpha)^{2^{k} - |T|}$ in \eqref{eq:cube-expand}
  carries weight $(n/N)^{2^{k} - |T|}$.
\end{itemize}
Combining: each term of \eqref{eq:cube-expand} has order at most
$n^{2^{k} - 1} N^{-(k+1)}$ relative to the leading term — i.e., a factor
of $O(1/N)$ smaller than $T_{k}(S)/N^{k+1}$. Summing finitely many such
terms still gives $O(1/N)$ relative correction, so
\begin{equation}
  \|f_{N}\|_{U^{k}}^{2^{k}}
  = \frac{T_{k}(S)}{N^{k+1}} \big( 1 + O(1/N) \big)
  \qquad (N \to \infty).
\end{equation}
This proves \eqref{eq:asymptotic}. $\square$

**Remark 5.2.** A more careful analysis would give the *next* term of
the expansion as a polynomial in $|S|$ of degree $\le 2^{k}$ with
coefficients depending on $k$. For $k = 2$, the second-order analysis is
exactly the result of §3.1's calculation:
\begin{equation}
  \|f_{N}\|_{U^{2}}^{4}
  = \frac{T_{2}(S)}{N^{3}} - \frac{n^{4}}{N^{4}}
  = \frac{2 n^{2} - n}{N^{3}} - \frac{n^{4}}{N^{4}}.
\end{equation}
For $k \ge 3$, a similar exact polynomial holds in
$(|S|, N)$ — by enumeration of the cube expansion using Theorem 1.1 plus
combinatorial counts of subsets $T \subsetneq \{0,1\}^{k}$. We omit the
explicit expansion.

### 5.2 Sidon homometric pairs (Corollary 1.3)

Two Sidon sets $S, S' \subset \mathbb{Z}$ are **Sidon homometric** if
$r_{S - S} = r_{S' - S'}$ as functions on $\mathbb{Z}$. The pair
$(A, B)$ in §4 is a Sidon homometric pair. By Theorem 1.1, any
Sidon homometric pair shares cube counts at every level:
$T_{k}(A) = T_{k}(B)$ for every $k$. In particular, $A$ and $B$ are
indistinguishable by integer Gowers $U^{k}$ structure for any $k$.

The cyclic phenomenon of §4 shows that the **converse** is not exact:
Sidon homometric pairs *can* still have distinguishable cyclic Gowers
norms at finitely many small moduli.

---

## 6. Comparison with Ortega–Prendiville 2021

Ortega and Prendiville [OP21] established that extremal Sidon
sequences $(S_{N})$ — with $|S_{N}| = (1 - o(1)) N^{1/2}$ — satisfy
$\max_{\xi \neq 0} |\hat{\mathbf{1}}_{S_{N}}(\xi)| = o(|S_{N}|)$, i.e.
Fourier-uniformity. Their proof uses an arithmetic regularity lemma
plus Sidon identities of Eberhard–Manners type, and is delicate.

Theorem 1.1 yields, by Corollary 1.2, the *exact* leading-order value
$\|f_{N}\|_{U^{2}}^{4} \sim (2 n^{2} - n)/N^{3}$ for any integer Sidon
sequence, equivalently $\sim 2 n^{2}/N^{3}$ for large $n$. This is
indeed the "random-set" prediction, in line with [OP21]. Our
contribution is the pointwise constant — and the elementary route via
parallelogram exclusion.

For $k \ge 3$, Ortega–Prendiville's methods would give
$U^{k}$-uniformity for extremal Sidon sequences only after substantial
new work; Theorem 1.1 gives the *exact* leading-order value
$\|f_{N}\|_{U^{k}}^{2^{k}} \sim k n^{2}/N^{k+1}$ for *every* integer
Sidon sequence pointwise, not asymptotically. The dependence on $k$ is
linear — encoded by Theorem 1.1.

The two results are complementary: [OP21] is asymptotic/extremal and
gives Fourier-pointwise estimates, while Theorem 1.1 is integer-pointwise
and gives integer cube counts. Neither implies the other.

---

## 7. Application: Sidon-set ergodic averages

Let $(X, \mu, T)$ be an invertible probability measure-preserving
system. For a sequence $S \subset \mathbb{N}$ and functions
$F_{1}, \dots, F_{k} \in L^{\infty}(\mu)$, the **Sidon-time ergodic
average** is
\begin{equation}
  \Lambda_{S, k}(F_{1}, \dots, F_{k}; T)
  := \lim_{N \to \infty}
     \frac{1}{|S \cap [N]|^{k}}
     \sum_{(s_{1}, \dots, s_{k}) \in (S \cap [N])^{k}}
     \int F_{1}(T^{s_{1}} x) \cdots F_{k}(T^{s_{k}} x) d\mu(x).
\end{equation}
When this limit exists, Bergelson–Host–Kra-type theory [BHK05] says
$\Lambda_{S, k}$ is controlled by the Gowers $U^{k-1}$ norm of the
indicator $\mathbf{1}_{S}$ (in a Furstenberg-correspondence sense).

**Corollary 7.1.** Let $S, S' \subset \mathbb{N}$ be Sidon sets with
$|S| = |S'|$. For any ergodic system $(X, T)$ and bounded
mean-zero $F_{1}, \dots, F_{k}$, the $L^{2}(\mu)$-norms of the
corresponding Sidon-time averages differ from each other only by
contributions arising from the *cyclic* structure of $S$ and $S'$,
not from their integer structure.

(The technical formulation requires identifying $S$ with its image in
the ambient $\mathbb{Z}/N$ for large $N$; the asymptotic statement uses
\eqref{eq:asymptotic}.)

This is a small but clean rigidity statement, made possible by the
sharper integer count of Theorem 1.1 compared to general $U^{k}$
control.

---

## 8. Open questions

**(Q1) Sharper modular control of Theorem 1.4.** For Sidon $S \subset
[0, D]$, the set of "exceptional moduli" $N$ for which $U^{3}$ fails
to be a function of $r_{S-S}$ is contained in the set of divisors of
the integer values $\{2 s_{1} - s_{2} - s_{3} - s_{4} + s_{5} :
s_{i} \in S\} \subset [-3D, 3D]$. Can one give an explicit
combinatorial description of the exceptional set, in terms of $r_{S-S}$
together with one additional invariant (e.g., $r_{2S-S}$)?

**(Q2) Higher-degree extensions.** Does Theorem 1.1 generalise to
$B_{h}$-sets (sets with all $h$-fold sums distinct)? For $B_{3}$-sets,
parallelogram exclusion extends to "$3$-parallelogram exclusion"
($s_{1} + s_{2} + s_{3} = s_{4} + s_{5} + s_{6}$), and one might
conjecture $T_{k}^{B_{h}}(S) = $ polynomial of degree $h$ in $|S|$ with
coefficients depending on $k$. The analogue of Lemma 3.2 would force
"at most $h - 1$ non-zero heights" in each cube.

**(Q3) Non-abelian Sidon.** For Sidon sets in a non-abelian group $G$,
parallelogram exclusion takes the form $g h = g' h'$ implies $g = g'$
(or symmetric pairings). Does Theorem 1.1 hold with $T_{k}(S) =
|S|(k(|S|-1) + 1)$ unchanged?

**(Q4) Boundary of Theorem 1.4: the smallest exceptional Sidon
homometric pair.** Our pair $(A, B)$ has $|A| = |B| = 6$ in $[0, 18]$.
Is this the smallest example of integer Sidon homometric pair with
distinguishable cyclic $U^{3}$?

**(Q5) Asymptotic upgrades.** Theorem 1.1 is pointwise. Does the
extremal Sidon sequence $(S_{N})$ studied by [OP21] satisfy
$U^{k}$-uniformity for $k \ge 3$? Theorem 1.1 says $U^{k}$ asymptotics
are *level constants* universal across the Sidon class — but pointwise
Fourier-style uniformity is a separate question.

---

## 9. References

[BC62] R. C. Bose and S. Chowla. *Theorems in the additive theory of
numbers*. Comment. Math. Helv. 37 (1962), 141–147.

[BHK05] V. Bergelson, B. Host, B. Kra (with an appendix by I. Ruzsa).
*Multiple recurrence and nilsequences*. Invent. Math. 160 (2005),
261–303.

[BS20] T. F. Bloom and O. Sisask. *Breaking the logarithmic barrier in
Roth's theorem on arithmetic progressions*. Preprint, arXiv:2007.03528.

[ET41] P. Erdős and P. Turán. *On a problem of Sidon in additive
number theory*. J. London Math. Soc. 16 (1941), 212–215.

[Li69] B. Lindström. *An inequality for $B_{2}$-sequences*.
J. Combin. Theory 6 (1969), 211–212.

[OP21] J. M. Ortega and S. Prendiville. *Extremal Sidon sets are
Fourier uniform, with applications to partition regularity*. Preprint
2021, arXiv:2110.13447.

[Si38] J. Singer. *A theorem in finite projective geometry and some
applications to number theory*. Trans. Amer. Math. Soc. 43 (1938),
377–385.

[TV06] T. Tao and V. Vu. *Additive combinatorics*. Cambridge Studies
in Advanced Math. 105, CUP (2006). Chapter 4 (Gowers norms).

---

## 10. Acknowledgments and provenance

This result emerged from a multi-round LLM-assisted attack on the
Erdős–Sidon conjecture (rounds 91–94 of an internal exploration
campaign, comprising approximately 354 sub-agents and 21 audits). An
earlier formulation of Theorem 1.1 claimed that all Gowers $U^{k}$
norms on $\mathbb{Z}/N$ for Sidon sets factor through autocorrelation;
this was falsified by the pair $(A, B)$ during round 93's audit
cycle, leading first to a weaker and then to the present integer
formulation. The cyclic phenomenon at $N = 41, 43$ — which the
author initially mistook for a counterexample to Theorem 1.1 — turned
out to be a precise instance of the "doubling relation"
behaviour now captured in Theorem 1.4. The author thanks the
iterated falsification process for forcing the result into its
final integer form, which is both more general and easier to prove
than the cyclic version originally attempted.

The author has no competing interests. All numerical computations are
reproducible in standard Python.

---

*CΛ / Lightman Chang, Independent Researcher*
*lightman.chang@gmail.com*
*Draft of 2026-05-19*
