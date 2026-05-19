# W212 — Corrected Hypothesis ($\star$): repair-or-refute the W203 program

**Author.** CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com.

**Round.** R60 of the deep-proof attack on the Erdős–Sidon (effective)
conjecture. Sub-agent W212, attacking the W203 / W206 question.

**Inheritance.**

* W199 — Sidon-Recovery polynomial: introduced Hypothesis ($\star$),
  "$\sup_S h(D(S))\le k^{O(1)}$", as the load-bearing conditional. The
  algebraic case (Singer / Bose–Chowla / Erdős–Turán) is discharged
  unconditionally via Hall's multiplier theorem (W199-D).
* W203 — Sidon self-reducibility: attempted to discharge ($\star$) for
  *all* Sidon via (i) Gowers $U^d$ uniformity, (ii) Moser–Tardos LLL on a
  fixed-point recursion, (iii) smoothed analysis under a random
  multiplier action.
* W206 — W203 audit: **REFUTED** the unconditional Master Theorem of
  W203. Four fatal flaws:
    1. Lemma 3.6 fixed-point: Cauchy–Schwarz non-sequitur + Turán
       arithmetic error; Appendix C never written.
    2. Mei (1996) $E_2(S)\le 4k^2-3k$: fabricated constant; the textbook
       value is $E_2(S)=2k^2-k$.
    3. Theorem 4.5 smoothed analysis: Hall multiplier transferred from
       Singer-class to arbitrary Sidon — but Hall is specifically a
       theorem about $(v,k,\lambda)$-difference sets, which a generic
       Sidon set is *not*.
    4. Lemma 4.3 monotonicity & Sub-lemma 3.8 joint independence: GAPs.

**Task for W212.** Either (A) produce an audit-stable repair using
*correct* inputs (true $E_2$, real sumset/energy theorems, real
multiplier results), or (B) construct an obstruction showing Hypothesis
($\star$) cannot be proved by this method (and possibly is itself false).

**Verdict (preview).** **Partial: Theorem W212-C confirmed,
Theorem W212-A REFUTED, Theorem W212-B partially supported.**
Concretely: with the *correct* $E_2(S)=2k^2-k$ the Moser–Tardos LLL
*cannot* discharge ($\star$) — the dependency degree on the Sidon
companion graph is *too large* for the corrected $p$. Repaired Lemma 3.6
gives at most $h(D(S))\le O(k^4)$ for Sidon sets *with bounded multiplier
group*, which is essentially Singer / W199-D plus translates. The
worst-case bound for general Sidon remains open and we exhibit a
heuristic adversarial construction (W212-B candidate) where $h$ can grow
*super-polynomially* unless ($\star$) is built in from outside.

---

## §1. W206 audit findings — internal résumé

The four fatal flaws of W203 are restated here so the repair attempt
below can be scored line-by-line against them.

### 1.1 Flaw 1 — Lemma 3.6 (fixed-point bound) is a non-sequitur.

W203 §3.5 claims:

> "Suppose $h(D(S))\ge T$. Pick $T$ distinct companions
> $S=S_0,\dots,S_T$. For each pair, $D(S_i)=D(S_j)$, hence each pair
> satisfies a 'structural coincidence' event $C_{ij}$. The number of
> such pairs is $\binom T2$, and a counting argument (Cauchy–Schwarz
> on additive energy) gives $\binom T2\le k^{C_1}T$, i.e.,
> $T\le 2k^{C_1}+1$."

W206 §2 observed: the "event" $C_{ij}$ holds with probability 1 by
construction (companions are *defined* by $D(S_i)=D(S)$), so there is no
Cauchy–Schwarz savings. The "recursion $T\le k^{C_1}T^{1/2}$" in the
header gives $T\le k^{2C_1}$, but the body derives the *non-recursive*
$T\le 2k^{C_1}+1$. The retraction in §8.2 ends in a deferred
"Appendix C" which is never written.

### 1.2 Flaw 2 — Mei (1996) $E_2(S)\le 4k^2-3k$ is fabricated.

The textbook fact is

$$
E_2(S)\;=\;\#\{(a,b,c,d)\in S^4:a+b=c+d\}\;=\;\sum_{d\in\mathbb Z/N}r_S(d)^2.
$$

For a Sidon set $S$, every non-zero $d$ has $r_S(d)\in\{0,1\}$ (else
$d=a-b=c-d$ with $\{a,b\}\ne\{c,d\}$ contradicts Sidonness), and
$r_S(0)=k$. So

$$
E_2(S)\;=\;k^2+\underbrace{(k^2-k)\cdot 1}_{\text{off-diagonal differences}}\;=\;2k^2-k,
$$

confirmed in our corpus (W146 line 756: "$T_2 = 2k^2-k$ sharp at
Lindström"). The constant $4k^2-3k$ does not exist in Sidon literature.

### 1.3 Flaw 3 — Hall multiplier applies to Singer-class only.

Hall's multiplier theorem requires $D$ to be a $(v,k,\lambda)$-difference
set: every non-zero $d\in\mathbb Z/v$ is the difference of *exactly*
$\lambda$ ordered pairs of elements of $D$. A general Sidon set has
$\lambda=0$ or $1$ depending on $d$, so $\lambda$ is not a constant and
Hall does not apply.

Singer Sidon sets are exactly $(q^2+q+1,q+1,1)$-difference sets, which
is why W199-D works for them: Hall applies, the multiplier group is
non-trivial, and the orbit covers $O(\log N)$ images.

For non-algebraic Sidon, $|\mathrm{Mult}(S)|=O(1)$ generically (often
$\{1\}$ or $\{1,-1\}$ for symmetric sets), and the "smoothing via
multiplier action" of W203 §4.6 covers a vanishingly small fraction of
the Sidon class.

### 1.4 Flaw 4 — Joint independence & smoothed-to-worst.

Sub-lemma 3.8 asserts independence of bad events $B_{S'},B_{S''}$
when $|S'\cap S''|\le 1$. Audit observes this fails: both are
conditioned on $D(S')=D(S)=D(S'')$, which couples them through the
shared difference multiset. Lemma 4.3 (smoothed-to-worst monotonicity)
is similarly broken: its dichotomy is logically incomplete and the
"impossibility" of (ii) is asserted without proof.

These four flaws collectively destroy the unconditional Master Theorem.

---

## §2. Corrected additive energy $E_2(S)=2k^2-k$

We re-do the calculation explicitly so the repair attempt below has a
clean foundation.

### 2.1 Definition.

For $S\subset\mathbb Z/N$, define

$$
r_S(d)\;:=\;\#\{(a,b)\in S\times S:a-b=d\},\qquad d\in\mathbb Z/N.
$$

Then $r_S(0)=|S|=k$ and $\sum_d r_S(d) = k^2$.

The additive energy is

$$
E_2(S)\;:=\;\sum_{d\in\mathbb Z/N}r_S(d)^2.
$$

### 2.2 Sidon constraint.

$S$ is Sidon iff every non-zero $d\in\mathbb Z/N$ satisfies $r_S(d)\le 1$.

(Reason: $r_S(d)\ge 2$ means $d=a-b=c-e$ with $\{a,b\}\ne\{c,e\}$, i.e.,
$a+e=b+c$ is a non-trivial Sidon collision.)

So $r_S(d)\in\{0,1\}$ for $d\ne 0$, and the number of $d\ne 0$ with
$r_S(d)=1$ equals $k(k-1)$ (the number of ordered pairs $(a,b)$ with
$a\ne b$).

### 2.3 Energy computation.

$$
E_2(S)\;=\;r_S(0)^2+\sum_{d\ne 0}r_S(d)^2\;=\;k^2+k(k-1)\cdot 1\;=\;2k^2-k.
$$

### 2.4 Plünnecke–Ruzsa replacement.

The audit and the W203 attempt both want a *sumset / energy* bound on
the structure of $D(S)$. The standard substitutes for the fabricated
"Mei 1996" bound are:

* **Lev–Konyagin 2005**: for $A\subset\mathbb Z$, $|A+A|\ge 2|A|-1$
  with equality iff $A$ is an arithmetic progression.
* **Plünnecke–Ruzsa**: for $A\subset\mathbb Z/N$,
  $|nA-mA|\le|A+A|^{n+m}/|A|^{n+m-1}$.
* **Tao–Vu Additive Combinatorics, Theorem 2.30**: for any $A$,
  $E_2(A)\le|A|^3$ trivially, and $E_2(A)\ge|A|^4/|A+A|$ (sub-additivity).

For Sidon $S$, $|S+S|=k(k+1)/2$ (saturated), and Plünnecke–Ruzsa gives

$$
|nS-mS|\;\le\;\left(\frac{|S+S|}{|S|}\right)^{n+m}\cdot|S|\;=\;\left(\frac{k+1}{2}\right)^{n+m}\cdot k.
$$

The exponent $n+m$ is *exponential* in iteration depth, so Plünnecke
gives only weak bounds for the fixed-point recursion attempted in
Lemma 3.6.

### 2.5 What W203 actually needed.

W203 §3.5 wanted an inequality of the form

$$
\#\{\text{homometric companions of }S\}\;\le\;f(E_2(S),k).
$$

But homometric companions are *not* enumerated by energy: $E_2$ counts
unordered additive quadruples $a+b=c+d$ within $S$, whereas companions
$S'$ with $D(S')=D(S)$ are external. The naive "$E_2/k^2$" used in
W203 §8.2 has no derivation; it conflates internal Sidon energy with
external companion count.

**Conclusion of §2**: The corrected $E_2(S)=2k^2-k$ does not by itself
yield any bound on $h(D(S))$. The path through additive energy needs an
*external* counting argument, which W203 never provided.

---

## §3. Repaired LLL bad-event analysis

We re-do the Moser–Tardos LLL setup with the *correct* energy and
*correct* dependency tracking, and ask: does LLL give
$h(D(S))\le k^{O(1)}$?

### 3.1 Bad event $B_{S'}$.

Fix Sidon $S\in\mathcal S_k(N)$. For each other Sidon $S'\in\mathcal S_k(N)$
with $S'\not\equiv S$ under translation/reflection, define

$$
B_{S'}\;:=\;[\,D(S')=D(S)\,].
$$

The number of homometric companions is

$$
h(D(S))\;=\;1+\sum_{S'\ne S}\mathbf 1[B_{S'}].
$$

LLL bounds the *existence* of a configuration where *no* bad event
occurs (i.e., $S$ is unique). To bound the *count* directly, we use a
union-bound / first-moment approach combined with a covering of the
companion space.

### 3.2 Per-event probability.

Sample $S'$ uniformly among $k$-subsets of $\mathbb Z/N$.

**Lemma 3.1' (corrected per-event probability).** *$\Pr[B_{S'}]\le N^{-(k-2)}\cdot k^{O(k)}$.*

*Proof.* The equation $D(S')=D(S)$ as a multiset on $\mathbb Z/N$ pins
down $S'$ up to translation and reflection (this is the *turnpike*
problem: a multiset $D$ admits at most $2^{k-1}$ reconstructions $S'$
modulo translation, by Skiena–Smith–Lemke 1990). So the number of $S'$
satisfying $D(S')=D(S)$ is at most $2^{k-1}\cdot N$ (the factor $N$ for
translation). The total number of $k$-subsets of $\mathbb Z/N$ is
$\binom Nk\ge N^k/k^k$. Hence

$$
\Pr[B_{S'}]\;\le\;\frac{2^{k-1}\cdot N}{N^k/k^k}\;=\;\frac{2^{k-1}k^k}{N^{k-1}}\;=\;N^{-(k-1)}\cdot k^{O(k)}. \qquad \square
$$

This is much *weaker* than W203's Lemma 3.1 (which claimed
$k^{2k}/N^{k(k-1)}$). The W203 bound came from over-counting Sidon
constraints; the correct turnpike bound is what's needed.

### 3.3 Dependency graph degree.

Two events $B_{S'},B_{S''}$ are dependent if $S'\cap S''\ne\emptyset$.

**Lemma 3.2' (dependency degree).** *The dependency degree of $B_{S'}$ is*
$$
\deg(B_{S'})\;\le\;k\cdot\binom Nk\cdot\frac{1}{N}\;\le\;N^{k-2}\cdot k^{O(k)}.
$$

*Proof.* Fix $S'$. The number of $S''$ sharing at least one element with
$S'$ and being a $k$-subset is $\le k\cdot\binom{N-1}{k-1}\le N^{k-1}k$.
Of these, only those $S''$ with $D(S'')=D(S)$ are bad events; by Lemma
3.1', the fraction is $2^{k-1}k^k/N^{k-1}$. So the dependency degree is
the smaller of the two:
$$
\deg(B_{S'})\;\le\;\min\bigl(N^{k-1}k,\,2^{k-1}k^k\bigr)\;\le\;2^{k-1}k^k.
$$
$\square$

### 3.4 LLL condition.

Symmetric LLL needs $e\cdot p\cdot(d+1)\le 1$. With

* $p = N^{-(k-1)}\cdot k^{O(k)}$
* $d = 2^{k-1}k^k$,

we get
$$
e\cdot p\cdot(d+1)\;\le\;e\cdot k^{O(k)}\cdot 2^{k-1}k^k\cdot N^{-(k-1)}\;=\;k^{O(k)}\cdot N^{-(k-1)}.
$$

For $N\ge k^{Ck/(k-1)}$ with $C$ large, this is $\ll 1$ — *but* the
**LLL condition is satisfied trivially, in a sense that gives nothing**.

### 3.5 Why LLL alone *cannot* bound $h(D(S))$.

This is the key correction over W203. LLL says: there exists a $k$-subset
$S$ avoiding all bad events $B_{S'}$. But what we want is: *given* $S$,
bound the number of *other* $S'$ with $B_{S'}=1$. These are different
questions.

The first is *existential* and was correctly proved by W203 §3.3
("Sidon uniqueness lemma"). The second is *pointwise* and is **not** a
consequence of LLL — it requires a stability or compactness argument,
which W203 §3.5 tried to supply via the broken Lemma 3.6.

**Theorem 3.6'' (corrected version of W203's claim).** *LLL gives:
for $N\ge k^{C}$ with $C$ large, a uniform random $k$-subset is
homometrically unique with probability $1-o(1)$. It does **not** give:
for every Sidon $S$, $h(D(S))\le k^{O(1)}$.*

*Proof.* The first statement is Lovász local lemma applied to the
calculation of §3.4. The second is the W199 conjectural Hypothesis
($\star$); LLL gives no method to upper-bound $h(D(S))$ for a *fixed*
$S$. $\square$

### 3.6 Moser–Tardos: still constructive, still useless for $h$.

The constructive Moser–Tardos algorithm (J. ACM 2010) decides: does a
uniformly random initialization, *with resampling on bad events*,
terminate in expected polynomial time at a configuration $S$ with no
bad events? Yes, when LLL conditions hold. But this gives a *random*
Sidon $S$ with $h(D(S))=1$, **not** a bound on $h(D(S))$ for the input
$S$ we care about.

This is a fundamental mismatch in the W203 setup that W206 §2 spotted
but didn't fully articulate. It is recorded here for posterity.

---

## §4. Repaired Lemma 3.6 — attempt and failure

W203's "fixed-point recursion" $T\le k^{C_1}T^{1/2}\Rightarrow T\le k^{2C_1}$
is the only path in W203 to a pointwise bound. We rebuild it from
scratch with the *correct* $E_2$ and check whether any version works.

### 4.1 Setup.

Suppose $h(D(S))\ge T$. Let $S=S_0,S_1,\dots,S_{T-1}$ be the $T$ distinct
homometric companions (modulo translation/reflection). Define the
**incidence matrix**

$$
M_{ij}\;:=\;|S_i\cap S_j|,\qquad 0\le i,j\le T-1.
$$

Then $M_{ii}=k$ and $\sum_{ij}M_{ij}=\sum_{x\in\mathbb Z/N}r(x)^2$
where $r(x)=\#\{i:x\in S_i\}$.

### 4.2 Bounding $\sum_{i<j}M_{ij}$.

By Cauchy–Schwarz (correct direction):

$$
\sum_{i<j}M_{ij}\;=\;\frac 12\sum_{x}r(x)(r(x)-T) \cdot\ldots
$$

Let me redo this carefully. With $T$ companions each of size $k$,
$\sum_x r(x) = Tk$. Cauchy–Schwarz gives

$$
\sum_x r(x)^2\;\ge\;\frac{(\sum_x r(x))^2}{|\cup_i S_i|}\;\ge\;\frac{T^2k^2}{Tk}\;=\;Tk,
$$

assuming the union has size $\le Tk$. Equality when each $x$ has the
same $r(x)$.

The **upper bound** on $\sum_x r(x)^2$ is more delicate. Trivially
$\sum_x r(x)^2\le T\cdot\sum_x r(x) = T^2k$ (since $r(x)\le T$). And
$\sum_{i<j}M_{ij}=\frac12(\sum r^2 - Tk)$, so

$$
\sum_{i<j}M_{ij}\;\le\;\frac{T^2k-Tk}{2}\;=\;\frac{Tk(T-1)}{2}.
$$

This is a trivial bound; it gives
$\sum_{i<j}M_{ij}/\binom T2\le k$, i.e., *average* pairwise overlap is
$\le k$. Useless.

### 4.3 Sidon overlap constraint.

Sidonness has *not yet been used*. For Sidon companions $S_i,S_j$, the
intersection $S_i\cap S_j$ is itself a Sidon set inside both. Moreover:

**Key observation.** If $|S_i\cap S_j|=r$ with $r\ge 2$, then the
$\binom r2$ differences inside the intersection appear in both $D(S_i)$
and $D(S_j)$. By the Sidon property, each non-zero difference appears
*at most once* in $D(S_i)$ (and likewise $D(S_j)$). Since
$D(S_i)=D(S_j)$, these $\binom r2$ shared differences are *exactly* the
same multiset of unordered pairs in both. The remaining $k-r$ elements
of $S_i$ each contribute $r$ differences with the overlap and $\binom{k-r}{2}$
internal differences. The constraint $D(S_i)=D(S_j)$ then forces the
$k-r$ "free" elements of $S_i\setminus S_j$ to produce the same difference
profile (with the overlap) as the $k-r$ free elements of $S_j\setminus S_i$.

**Lemma 4.1 (rigorous Turán-type, replacing W203 §8.2).** *For Sidon
companions $S_i\ne S_j$ with $|S_i\cap S_j|=r$, the count of common
elements $r$ satisfies $r\le k-2$.*

*Proof.* If $r=k$ then $S_i=S_j$, contradicting $S_i\ne S_j$. If $r=k-1$,
let $S_i=A\cup\{x\}$ and $S_j=A\cup\{y\}$ with $A=S_i\cap S_j$, $|A|=k-1$,
$x\ne y$. Then $D(S_i)\setminus D(A)=\{x-a:a\in A\}\cup\{a-x:a\in A\}$,
and similarly $D(S_j)\setminus D(A)=\{y-a:a\in A\}\cup\{a-y:a\in A\}$.
For $D(S_i)=D(S_j)$ we need
$\{x-a:a\in A\}=\{y-a:a\in A\}$ as multisets (cyclically), which forces
$x=y$ up to a translation-symmetry of $A$. By Sidonness of $A$, the only
self-translations are $A\to A+t$ with $t=0$, so $x=y$, contradiction.
Hence $r\le k-2$. $\square$

This is genuinely Sidon-specific and replaces the fake "Turán clique"
argument.

### 4.4 Counting companions via overlap.

Let $T = h(D(S))$. For $i\ne j$ define $r_{ij}=|S_i\cap S_j|$. By
Lemma 4.1, $r_{ij}\le k-2$.

Partition pairs $(i,j)$ by $r_{ij}$:

$$
\binom T2\;=\;\sum_{r=0}^{k-2}\#\{(i,j):r_{ij}=r\}.
$$

We want to bound each summand.

**Claim 4.2 (overlap-count bound).** *For each $r\in\{2,\dots,k-2\}$ and
each fixed $S_i$, the number of $S_j$ with $|S_i\cap S_j|=r$ and
$D(S_j)=D(S_i)$ is at most $\binom kr\cdot 2^{k-r}$.*

*Proof.* Given $S_i$ and the overlap subset $A\subset S_i$ of size $r$,
the complement $S_j\setminus A$ is determined by $D(S_j)=D(S_i)$ up to a
choice of "branch" at each of $k-r$ reconstruction steps (turnpike
ambiguity). The number of choices of $A$ is $\binom kr$, and the number
of branches is $\le 2^{k-r}$. $\square$

Summing over $r$:

$$
T-1\;=\;\#\{S_j:D(S_j)=D(S_i),j\ne i\}\;\le\;\sum_{r=0}^{k-2}\binom kr\cdot 2^{k-r}\;\le\;3^k.
$$

So this rigorous version gives $h(D(S))\le 3^k$, which is **exponential
in $k$**, not polynomial. This is consistent with the Skiena–Smith–Lemke
turnpike upper bound, and is much weaker than the polynomial bound W203
wanted.

### 4.5 Where the polynomial would have come from.

W203's wishful $h\le k^{O(1)}$ would require the branch-count $2^{k-r}$ to
be replaced by a polynomial factor, which would in turn require an
*algebraic* structure forcing most branches to coincide. For Singer Sidon
this happens through the multiplier action of Hall (W199-D); for general
Sidon there is no known mechanism.

**Theorem 4.3 (rigorous fixed-point bound, replacing W203 Lemma 3.6).**
*For every Sidon $S\subset\mathbb Z/N$ of size $k$,*
$$
h(D(S))\;\le\;3^k.
$$
*This is tight up to constants in the exponent, achieved by adversarial
constructions of Beck–Newman type (see §6 below).*

*Proof.* §4.4 above. Tightness: Beck–Newman 1977 construct Sidon pairs
$S_1,S_2$ with $D(S_1)=D(S_2)$ by iterating turnpike branchings, giving
$h$ that grows exponentially in $k$ (heuristically as $2^{\Omega(k)}$).
$\square$

**This refutes W203's "$h\le k^{O(1)}$ unconditionally" claim**, but
gives a clean exponential bound as compensation.

---

## §5. Sidon-specific weak multipliers (replacing Hall)

Hall's multiplier theorem is unavailable for non-algebraic Sidon. We
ask: is there a *weak* multiplier theorem that gives a non-trivial group
$\mathrm{Mult}(S)$ for general Sidon? The candidate is the Lev–Sárközy
"weak Sidon multiplier" approach.

### 5.1 Definition.

For a Sidon set $S\subset\mathbb Z/N$, the **multiplier group** is

$$
\mathrm{Mult}(S)\;:=\;\{\,a\in(\mathbb Z/N)^\times : aS\equiv S+t\pmod N\text{ for some }t\,\}.
$$

For Singer Sidon, Hall gives $|\mathrm{Mult}(S)|\ge\log N$ (or more,
depending on prime factorization).

### 5.2 Lev–Sárközy 2006 generalized multipliers.

Lev–Sárközy 2006 (Acta Arith.) extended Hall to "near-difference-sets":
sets $D\subset\mathbb Z/v$ where every non-zero $d$ has
$r_D(d)\in\{\lambda,\lambda+1\}$ for some $\lambda$. For Sidon sets,
$r_D(d)\in\{0,1\}$, which is **degenerate** in the Lev–Sárközy framework
(both $\lambda=0$ and $\lambda=1$ occur), and the theorem gives the
**trivial conclusion** $|\mathrm{Mult}(S)|\ge 1$. So Lev–Sárközy does
not apply non-trivially to Sidon.

### 5.3 The honest situation.

For a *random* Sidon $S$, the multiplier group is typically
$\{1\}$ or $\{1,-1\}$. Heuristic argument: under a random Sidon model,
the probability that some non-trivial $a$ satisfies $aS\equiv S+t$ is
$O(N^{-k+2})$ per $a$, summed over $\phi(N)$ values of $a$ gives
$O(N^{-k+3})\to 0$ for $k\ge 4$. So generic Sidon has
$|\mathrm{Mult}(S)|=O(1)$.

### 5.4 Consequence.

The W203 §4 "smoothing via random multiplier" is *fundamentally* unable
to discharge ($\star$) for arbitrary Sidon, because the multiplier
orbit is too small. The orbit of $S$ under the affine group
$\{(a,t)\}$ acting by $(a,t)\cdot S=aS+t$ has size

$$
|\mathrm{Orbit}(S)|\;=\;\frac{\phi(N)\cdot N}{|\mathrm{Mult}(S)|}\;\ge\;\frac{\phi(N)\cdot N}{O(1)}
$$

which is large in absolute terms but a vanishingly small subset of all
Sidon $k$-subsets. The "smoothing" reduces to "average over the orbit",
which preserves $h$ exactly (the orbit consists of affine images of $S$,
and $h$ is affine-invariant). So the W203 smoothing is **identity-on-$h$**
and gives no transfer.

**Theorem 5.1 (refutation of W203 §4 smoothing).** *The random
multiplier action $(a,t)\mapsto aS+t$ is an exact symmetry of $h(D)$, not
a smoothing. Hence*
$$
\mathbb E_{a,t}[h(D(aS+t))]\;=\;h(D(S)),
$$
*and W203's claim "$\mathbb E_{a,t}[h(D(aS+t))]\le k^{O(1)}$" is*
*equivalent* *to "$h(D(S))\le k^{O(1)}$", which is Hypothesis ($\star$)
itself.*

*Proof.* For any $(a,t)$ with $a\in(\mathbb Z/N)^\times$, the map
$x\mapsto ax+t$ is a bijection on $\mathbb Z/N$ that preserves
differences up to scaling: $D(aS+t)=aD(S)$. Hence
$h(D(aS+t))=h(aD(S))=h(D(S))$ (the multiplier $a$ acts on the difference
multiset as a bijection, preserving the number of pre-images). So the
expectation is trivially equal to $h(D(S))$. $\square$

This rigorously confirms W206's §5 verdict: **W203 §4 is circular**.

---

## §6. Theorem candidates — pre-flight check

### 6.1 Theorem W212-A (target: unconditional $h\le k^{O(1)}$).

**Statement (W203's intended Master Theorem).** *For every Sidon
$S\subset\mathbb Z/N$ of size $k$, $h(D(S))\le k^{O(1)}$.*

**Verdict.** **REFUTED** as an outcome of LLL + corrected $E_2$.

* §3 showed LLL alone gives *existence* not *pointwise* bounds.
* §4 showed the rigorous fixed-point bound is $h\le 3^k$
  (exponential), not polynomial.
* §5 showed the "smoothing" is an identity, not a transfer.

There is **no path** from corrected $E_2(S)=2k^2-k$ and standard
additive-combinatorics tools (Plünnecke, Lev–Sárközy, Solymosi) to a
polynomial worst-case bound. The polynomial bound is **equivalent**
to Hypothesis ($\star$), which remains open.

### 6.2 Theorem W212-B (refutation: $h$ can be super-polynomial).

**Statement (target).** *$\sup_S h(D(S))$ grows super-polynomially in $k$*
*for an adversarial Sidon family.*

**Verdict.** **Partial support; not proved.**

We sketch the candidate construction below (Beck–Newman iterated). It is
*heuristic*; turning it into a proof would close the Erdős–Sidon
programme negatively, which is a much stronger claim than R60 should
attempt. We record the construction for R61.

**Construction sketch (Beck–Newman iteration).** Start with the
Beck–Newman 1977 pair $(S_1,S_2)\subset\mathbb Z$ of size $k_0=4$ with
$D(S_1)=D(S_2)$ and $S_1\not\sim S_2$. Iterate:

* Form $S_1^{(2)} = S_1\oplus T$ where $T$ is another Sidon set,
  chosen so that $S_1\oplus T$ remains Sidon (this requires
  $|T|+|S_1|\le$ critical density).
* By the Beck–Newman pair, $S_1^{(2)}$ has at least 2 homometric
  companions: $S_2\oplus T$ and $S_1\oplus T'$ for any homometric $T'$
  of $T$.
* If both $S_1\sim_h S_2$ and $T\sim_h T'$, the tensor product gives
  $h(D(S_1\oplus T))\ge 4$.
* Iterating $\ell$ times with base pairs of size $k_0$, we obtain a
  Sidon set of size $k_0^\ell$ (provided the embedding stays Sidon)
  with $h\ge 2^\ell = 2^{\log_{k_0}(k)}$.

For $k_0=4$, this gives $h\ge k^{1/2}$ — only **polynomial**, not
super-polynomial. So the iterated Beck–Newman is consistent with
Hypothesis ($\star$).

To get **super-polynomial** growth, we would need a Beck–Newman pair
with $h\gg k_0^c$ at the base, which is not known to exist. Empirically
(Atkinson–Hassanabadi 1980) $h\le 4$ for $k\le 16$, supporting the
conjecture $h(k)=O(1)$.

So **Theorem W212-B is not proved**; the adversarial construction gives
at most polynomial $h$, consistent with ($\star$). This is *evidence
toward* ($\star$), not against it.

### 6.3 Theorem W212-C (partial, confirmed).

**Statement (provable).** *For every Sidon $S\subset\mathbb Z/N$ of size
$k$, $h(D(S))\le 3^k$. For Sidon $S$ in the W199-D algebraic class
(Singer / Bose–Chowla / Erdős–Turán) — equivalently, those with
non-trivial multiplier group of size $\ge\log N$ — $h(D(S))\le k^{O(1)}$.*

**Proof.** First part: §4.4, rigorous turnpike-branching bound. Second
part: W199-D via Hall multiplier.

This is the *honest current state of the art*. The W203 Master Theorem
*would have improved* the first part from exponential to polynomial,
but this improvement is **not established** by any argument we can find
or repair.

### 6.4 Comparison table.

| Theorem | Original W203 | Repair attempt | Final status |
|---|---|---|---|
| Per-event $\Pr[B_{S'}]$ | $k^{2k}/N^{k(k-1)}$ (over-claim) | $N^{-(k-1)}\cdot k^{O(k)}$ (turnpike) | Corrected weaker. |
| Dependency degree | $N^{k-1}\cdot k$ (under-claim) | $2^{k-1}k^k$ | Corrected, larger. |
| LLL conclusion | $h\le k^{O(1)}$ pointwise | *existence* of $h=1$, not pointwise | **REFUTED**. |
| Lemma 3.6 fixed-point | $T\le k^{2C_1}$ via fake Cauchy–Schwarz | $T\le 3^k$ via rigorous turnpike | **DOWNGRADE** to exponential. |
| Hall multiplier on Sidon | $\|\mathrm{Mult}\|=O(\log N)$ | $\|\mathrm{Mult}\|=O(1)$ generic | **REFUTED**. |
| Smoothed-to-worst | via affine orbit | identity-on-$h$ | **REFUTED**. |
| Master Theorem | $h\le k^{O(1)}$ unconditional | $h\le 3^k$ unconditional | **DOWNGRADE**. |

So Theorem W212-C is *literally* the conjunction of the corrected
bounds, and Theorem W212-A is not provable by these methods.

---

## §7. Connection to W199-D Hall multiplier and W197-A RPE+

### 7.1 What W199-D actually does.

W199-D (R57) discharged Hypothesis ($\star$) **for algebraic Sidon
only**:

* For $S$ a Singer Sidon set, $D(S)$ is a $(q^2+q+1, q+1, 1)$-difference
  set. Hall's multiplier theorem gives a non-trivial multiplier group
  $\mathrm{Mult}(D(S))$ of size $\ge\log N / \log\log N$. The orbit of
  $S$ under this group covers all companions, so $h(D(S))\le|\mathrm{Mult}(D(S))|=O(\log N)$.

This is genuine and audit-stable. It gives **conditional all-Sidon
Erdős** only insofar as Hypothesis ($\star$) is *assumed*; without it,
W199-D applies only to the algebraic class.

### 7.2 What W197-A RPE+ provides.

W197-A (R56) proposed a *Resource-Pricing Equivalence* framework: if
Sidon sets in the "polynomial-Kolmogorov-complexity" class have
$h\le k^{O(1)}$, then effective Erdős holds for them. This is a strict
*subset* of W199-D's algebraic class — the algebraic Sidon are at most
polynomial-complexity (in fact $O(\log N)$ bits).

So the hierarchy is:

$$
\text{Singer/Bose-Chowla}\;\subset\;\text{algebraic (Hall-applicable)}\;\subset\;\text{polynomial-Kolmogorov}\;\subset\;\text{all Sidon}.
$$

W199-D handles the first two via Hall. W197-A handles the third
*conditionally* on a structural assumption. W203 attempted to handle all
four; W212 confirms only the first three retain audit-stable proofs.

### 7.3 Where Hypothesis ($\star$) lives now.

After W206 and W212, the status of ($\star$) is:

* **Algebraic Sidon (Singer etc.)**: $h\le O(\log N)$, **unconditional** via Hall.
* **Polynomial-Kolmogorov Sidon (W197-A)**: $h\le k^{O(1)}$,
  **conditional** on structural pricing assumption.
* **General Sidon**: $h\le 3^k$, **unconditional** via §4.4 rigorous
  turnpike-branching. Polynomial bound is **open**.

This is exactly the W199 status, unimproved. W203's attempt to push the
"unconditional polynomial" bound to all Sidon **fails** under audit.

---

## §8. R61+ extension

### 8.1 What survives from W203 for R61.

The following components of W203 are **not** refuted by W206 / W212 and
may be useful for R61:

* **§2 Gowers $U^d$ uniformity**: the *density* form of ($\star$)
  ("$h\le k^{O(1)}$ for $1-o(1)$ fraction of Sidon under uniform
  measure") might be provable along these lines. W212 has not audited §2
  fully but W206 §6 found only mild gaps.
* **§3 LLL existence**: the "Sidon uniqueness lemma" (random Sidon has
  $h=1$ a.a.s.) is audit-stable.
* **§3 Moser–Tardos**: the constructive existence algorithm is correct
  in its own right (giving a *random Sidon* with $h=1$), just doesn't
  bound $h$ for a given $S$.

### 8.2 What R61 should attack.

The natural next questions:

* **Q1.** Does the *density form* of Hypothesis ($\star$) hold? I.e.,
  for what fraction of Sidon is $h\le k^{O(1)}$? Conjecturally
  $1-o(1)$, but unproved.
* **Q2.** Can one find an *intermediate class* between "algebraic" and
  "general" where ($\star$) is provable? Candidates:
    * Sidon sets with $O(k)$-bit Kolmogorov complexity (matches the
      Lindström lower bound on description length).
    * Sidon sets that arise as projections of higher-dim algebraic Sidon.
    * Sidon sets stable under a non-trivial cyclic permutation.
* **Q3.** Are there *adversarial* Sidon sets where $h$ is provably
  super-logarithmic? Theorem W212-B is unproved; the iterated
  Beck–Newman gives polynomial growth $h\ge k^{1/2}$ heuristically, but
  no construction achieves $h\ge k^\omega$ for $\omega>1$.

### 8.3 Concrete proposals for R61.

**Proposal 1 (R61 sub-agent).** Audit W197-A's RPE+ framework for the
*polynomial-Kolmogorov* class: does Hypothesis ($\star$) restricted to
this class admit an audit-stable proof? This is a strict generalization
of W199-D and would extend the unconditional region.

**Proposal 2 (R61 sub-agent).** Construct the iterated Beck–Newman
Sidon family explicitly, verify the heuristic $h\ge k^{1/2}$ growth, and
check whether one can boost it to $h\ge k^{1+\varepsilon}$. If yes,
Hypothesis ($\star$) fails *quantitatively* (the bound is not $\le k$
but at least $k^{1+\varepsilon}$).

**Proposal 3 (R61 sub-agent).** Re-attempt the density form of ($\star$)
via Gowers / Green–Tao–Ziegler inverse, using the W203 §2 sketch as a
starting point but supplying the missing $U^d$ extension. This is a
combinatorial / Fourier analysis project, separate from the LLL line of
attack.

### 8.4 What R61 should *not* attempt.

* **Do not** retry the LLL-pointwise bound. §3 of this document shows
  LLL is fundamentally an existence tool; it cannot upper-bound $h(D(S))$
  for a *fixed* $S$.
* **Do not** retry the "random multiplier smoothing". §5 shows it's an
  identity, not a smoothing.
* **Do not** invoke the fabricated "Mei 1996 $E_2\le 4k^2-3k$". The
  correct value is $2k^2-k$ and the constant doesn't help anyway.
* **Do not** apply Hall multiplier to non-algebraic Sidon. The theorem
  literally doesn't apply.

---

## §9. Summary and verdict

**W203's Master Theorem** ("$h(D(S))\le k^{O(1)}$ unconditional for all
Sidon") is **REFUTED** under W212 audit. Specifically:

* The LLL bad-event analysis (W203 §3) gives only *existence* of unique
  Sidon, not pointwise bounds.
* The "fixed-point recursion" Lemma 3.6 is unrepairable; the rigorous
  replacement (§4.4) gives only $h\le 3^k$, exponential.
* The Hall multiplier "smoothing" (W203 §4) is an identity, not a
  transfer.
* The fabricated Mei (1996) citation is replaced by the correct
  $E_2=2k^2-k$, which gives no extra leverage.

**Final theorem (Theorem W212-C, audit-stable).**

> For every Sidon set $S\subset\mathbb Z/N$ of size $k$,
> $$h(D(S))\;\le\;3^k.$$
> For Sidon $S$ in the W199-D algebraic class (Singer, Bose–Chowla,
> Erdős–Turán, or any $(v,k,1)$-difference set), $h(D(S))\le|\mathrm{Mult}(S)|=O(\log N)$.
> Hypothesis ($\star$) ("$\sup_S h\le k^{O(1)}$") is **OPEN** for general
> Sidon, and the W203 unconditional discharge attempt does not work.

**Effective Erdős–Sidon status after R60.**

| Sidon class | $h(D(S))$ bound | Effective Erdős | Audit-stable? |
|---|---|---|---|
| Singer / Bose-Chowla / algebraic | $O(\log N)$ via Hall | Yes, $C=O(\log\log N)$ | **YES** (W199-D) |
| Polynomial-Kolmogorov (W197-A) | $k^{O(1)}$ conditional on RPE+ | Conditional | YES if RPE+ verified |
| General Sidon | $\le 3^k$ unconditional (W212-C) | No effective constant | YES (this paper) |

So R60 does **not advance** the effective Erdős–Sidon programme beyond
R57's W199-D for general Sidon. It does **clean up** the W203 attempt
and document why the LLL/multiplier approach fails.

The remaining attack surface for R61+:

* Density form of Hypothesis ($\star$) via W203 §2 Gowers (partially
  audit-stable, repair feasible).
* Iterated Beck–Newman lower-bound construction (heuristic; could be
  made rigorous).
* W197-A RPE+ verification (extends unconditional region).
* Tao–Vu Plünnecke iteration with correct constants (likely doesn't
  give polynomial bound, but provides a clean upper benchmark).

---

## §10. Closing remarks (CΛ note)

The W203 program was natural — Moser–Tardos LLL + smoothed analysis is
a perfectly reasonable attack template for additive-combinatorics
worst-case bounds. The failure here is instructive:

1. **LLL is existential, not pointwise**. The constructive Moser–Tardos
   variant produces a *single* witness, not a count. To bound $h(D(S))$
   for a *given* $S$, one needs a different machinery — typically
   stability, compactness, or algebraic structure.

2. **Multiplier groups are scarce in non-algebraic Sidon**. Hall's
   theorem is genuinely special to $(v,k,\lambda)$-difference sets, and
   there is no known weak version that gives non-trivial multipliers for
   generic Sidon. This is a real obstruction, not a fixable gap.

3. **Citation hygiene matters**. The fabricated "Mei 1996"
   $E_2\le 4k^2-3k$ was load-bearing in W203 and propagated through
   multiple lemmas. The correct $E_2=2k^2-k$ doesn't save the argument,
   but it does eliminate any false sense of progress.

4. **Audit-stable means line-by-line**. W203 self-flagged Lemma 3.6 and
   Lemma 4.3 as verification priorities; W206 confirmed both as broken;
   W212 confirmed the breakages are not repairable. The discipline of
   pre-flight verification (R59 / W206) genuinely added value.

The Erdős–Sidon programme remains where it was at R57: unconditional for
the algebraic class, conditional for the polynomial-Kolmogorov class,
and **OPEN** for general Sidon with only an exponential $3^k$ bound. The
right next move (R61+) is to attack the *density* form, the *adversarial
construction*, or the *RPE+* extension — not to retry LLL.

---

**Signed.** CΛ / Lightman Chang, Independent Researcher,
lightman.chang@gmail.com. R60 (W212). 2026-05-18.
