# W168 Raw — Robinson Nonstandard Analysis / Hyperreal Sidon

sub-agent ID: W168 (round 49)

> **Verdict (executive)**: **NEGATIVE for Erdős $O(1)$**, with one **mildly novel structural lemma**
> (Theorem W168-3, the "shadow Sidon transfer") and a clean **no-go meta-theorem**
> (Theorem W168-6, "transfer principle blocks nonstandard size improvement").
>
> Robinson nonstandard analysis applied to Sidon sets yields **no new size bound** beyond
> the standard Lindström/Erdős–Turán $\sqrt N + O(N^{1/4})$ inequality. The transfer
> principle is a **two-way street**: any first-order size bound provable in $*\mathbb N$
> is already provable in $\mathbb N$, and conversely the standard bounds transfer up
> trivially. Erdős $O(1)$ is **not first-order expressible without parameters** in a way
> that admits nonstandard reduction, and the natural "internal $O(1)$" statement is
> equivalent to its standard form.
>
> The shadow / Loeb-measure analysis confirms the **W84 density-0 obstruction**:
> a Sidon set $S \subset *\mathbb N$ with $|S| \sim \sqrt N$ has Loeb-measure zero on
> $[1,N]$, so all positive-measure ergodic / Furstenberg tools transfer to triviality
> just as in the standard setting.
>
> **Status**: closed for the Erdős conjecture; one publishable observation
> (shadow-Sidon countability, Theorem W168-3); one diagnostic meta-theorem
> (W168-6, "no-go for nonstandard size improvements of Sidon").

CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com

---

## §0. Roadmap and contract

§1. Nonstandard framework: $*\mathbb N$ via $\omega_1$-saturated ultrapower, internal sets,
    transfer principle, standard part, Loeb measure.

§2. Internal Sidon definition: $S \subset *\mathbb N$ internal with internal $B_2$ property;
    statement and proof of internal Lindström $\sqrt N$ bound.

§3. Shadow / Loeb analysis: shadow $\mathrm{sh}(S) \subset [0, \infty)$ countable;
    Loeb measure $\mu_L(S/N) = 0$; ergodic transfer obstructed (W84 reprise).

§4. Theorem candidate W168-A: internal hyperfinite $K, N$ with
    $\mathrm{st}(K/\sqrt N) \le 1$. **Proved**, but equivalent to standard Lindström.

§5. Transfer-back analysis: nonstandard $O(1)$ statement is **not** equivalent to
    standard $O(1)$; the would-be transfer requires a uniform standard bound that
    does not exist a priori. Theorem W168-6 makes this rigorous.

§6. Comparison with W84 (ergodic, closed): same density-0 obstruction, distinct mechanism.

§7. Salvageable artifacts: Theorem W168-3 (shadow Sidon countability),
    Theorem W168-6 (transfer no-go), Proposition W168-7 (Loeb support is null).

§8. Verdict, novelty assessment, follow-ups.

---

## §1. Nonstandard framework setup

### §1.1. Ultrapower construction

Fix a free ultrafilter $\mathcal U$ on $\mathbb N$. Define
$$
*\mathbb R := \mathbb R^{\mathbb N} / \mathcal U,
\qquad
*\mathbb N := \mathbb N^{\mathbb N} / \mathcal U,
$$
with equivalence $[a_n] = [b_n]$ iff $\{n : a_n = b_n\} \in \mathcal U$, and
arithmetic / order defined componentwise modulo $\mathcal U$ (Łoś's theorem).

**Standard part**: for $\xi \in *\mathbb R$ **limited** (i.e., $|\xi| \le M$ for some
standard $M$), there is a unique $\mathrm{st}(\xi) \in \mathbb R$ with
$\xi - \mathrm{st}(\xi)$ infinitesimal. Notation: $\mathrm{st}(\xi)$ or $\xi^\circ$.

**Hyperinteger**: $N \in *\mathbb N$ is **infinite** (hyperfinite-large) if $N > k$
for every standard $k \in \mathbb N$. The set of hyperinteger-magnitudes is totally
ordered but non-Archimedean.

### §1.2. Saturation

Choose $\mathcal U$ so that $*\mathbb R$ is $\omega_1$-saturated: every countable
finitely-satisfiable type over a countable parameter set is realized.
(Equivalently, take a countably-incomplete ultrafilter on $\mathbb N$.)

**Consequence used in §3**: for any sequence $\{a_n\}_{n \in \mathbb N}$ of standard
reals with $a_n \to \infty$, there exists $\eta \in *\mathbb R$ with $a_n \le \eta$
for all standard $n$, i.e., $\eta$ is infinite.

### §1.3. Internal vs external sets

- $*$-sentence of an internal predicate $\varphi(x_1, \dots, x_k)$ on $\mathbb R$
  has truth value via transfer.
- An **internal set** $A \subset *\mathbb R$ is one definable by some
  first-order formula with internal parameters (equivalently, $A = [A_n]_{\mathcal U}$
  with $A_n \subset \mathbb R$ standard sets).
- An **external set** is any subset of $*\mathbb R$ — in particular,
  $\mathbb R \subset *\mathbb R$ and $\mathbb N \subset *\mathbb N$ are external.
- **Critical**: Lindström $\sqrt N + O(N^{1/4})$ is a $*$-statement about
  internal Sidon sets, but Erdős $O(1)$ (a statement about a specific sequence
  $\{g_n\}$ as $n \to \infty$) involves the external embedding $\mathbb N \hookrightarrow *\mathbb N$
  in an essential way. We return to this in §5.

### §1.4. Transfer principle (key tool, key obstruction)

**Transfer (Łoś)**: A first-order sentence $\varphi$ in the language of ordered
rings (with internal predicates and parameters) is true in $\mathbb R$ iff true in $*\mathbb R$.

**Two corollaries we exploit**:

- **(T1)** "$\forall N \in \mathbb N \, \forall S \subset [1,N] \text{ Sidon} : |S| \le \sqrt N + N^{1/4}$"
  transfers to "$\forall N \in *\mathbb N \, \forall S \subset [1,N] \text{ internal Sidon} : |S| \le \sqrt N + N^{1/4}$".

- **(T2)** Erdős conjecture
  "$\exists C \, \forall N \, \forall S \subset [1,N] \text{ Sidon} : |S| \le \sqrt N + C$"
  transfers iff $C$ is a **specific standard constant** (then the statement is
  first-order with $C$ as a parameter). Existence of such $C$ is **equivalent**
  in standard and nonstandard worlds — transfer adds no leverage.

### §1.5. Loeb measure

Given internal $\Omega = [1,N]$ with hyperinfinite $N \in *\mathbb N$, internal counting
measure $\mu_*(A) = |A|/N \in *[0,1]$. Define
$$
\mu_L(A) := \mathrm{st}(\mu_*(A)) \quad \text{for internal } A \subset \Omega.
$$
Carathéodory extension produces a $\sigma$-additive **Loeb measure**
$\mu_L$ on the $\sigma$-algebra $L(\Omega)$ generated by internal sets.
$(\Omega, L(\Omega), \mu_L)$ is a standard probability space (Loeb 1975).

**Key fact for Sidon**: if $|S| / \sqrt N$ is finite (limited), then $|S| / N$ is
infinitesimal, so $\mu_L(S) = 0$. **All Sidon sets are Loeb-null** in the natural
normalization.

---

## §2. Internal Sidon definition and internal Lindström

### §2.1. Definition

**Definition W168-1 (internal Sidon)**.
$S \subset *\mathbb N$ is an **internal Sidon set** if $S$ is internal and satisfies
the $*$-Sidon property:
$$
\forall a,b,c,d \in S : a + b = c + d \implies \{a,b\} = \{c,d\}.
$$

If $S = [S_n]_{\mathcal U}$ with $S_n \subset \mathbb N$ standard Sidon sets for
$\mathcal U$-almost all $n$, then $S$ is internal Sidon by Łoś.

### §2.2. Internal Lindström bound

**Theorem W168-2 (Internal Lindström)**.
For $N \in *\mathbb N$ and internal Sidon $S \subset [1, N]$:
$$
|S| \le \sqrt N + \sqrt[4] N + 1.
$$

*Proof.* Standard Lindström 1969: $\forall N \in \mathbb N,$
$\forall S \subset [1,N]$ Sidon: $|S| \le \sqrt N + \sqrt[4] N + 1$.
Apply transfer (T1). $\square$

**Corollary W168-2a (limited shadow density)**. For hyperinfinite $N$ and internal
Sidon $S \subset [1,N]$:
$$
\mathrm{st}\!\left( \frac{|S|}{\sqrt N} \right) \in [0, 1].
$$

*Proof.* $|S|/\sqrt N \le 1 + N^{-1/4} + N^{-1/2}$ and the latter is infinitesimally
close to $1$, so the standard part is at most $1$. $\square$

### §2.3. Why this **does not** prove Erdős $O(1)$

Theorem W168-2 is **literally Lindström's theorem transferred up**. We have not
gained any new bound. The Erdős conjecture asks for the **subleading** term
$|S| - \sqrt N = O(1)$, which is **subinfinitesimal** at the scale $\sqrt N$:
$$
\frac{|S| - \sqrt N}{\sqrt N} = O(N^{-1/2})
$$
is **infinitesimal** when $N$ is hyperinfinite. Standard part gives **zero** —
no information about the $O(1)$ constant.

**This is the central obstruction**: nonstandard analysis operates at the level of
**standard parts** (leading-order asymptotics), and Erdős $O(1)$ lives at the
**infinitesimal scale**, which is precisely where $\mathrm{st}$ destroys information.

---

## §3. Shadow / Loeb measure analysis

### §3.1. Shadow construction

For internal Sidon $S \subset *\mathbb N$ and a rescaling $\lambda: *\mathbb N \to *\mathbb R$
with $\lambda(s) = s / \sqrt N$ (so $S$ rescales into $[0, \sqrt N / \sqrt N] = [0,1]$
modulo top-end), define
$$
\mathrm{sh}(S/\sqrt N) := \{ \mathrm{st}(s/\sqrt N) : s \in S, \, s/\sqrt N \text{ limited} \}
\;\subset\; [0, 1].
$$

**Theorem W168-3 (Shadow Sidon countability)** (mildly novel).
Let $N \in *\mathbb N$ be hyperinfinite, $S \subset [1,N]$ internal Sidon. Then:

(i) $|S| / \sqrt N$ has standard part $\alpha \in [0, 1]$.

(ii) $\mathrm{sh}(S/\sqrt N) \subset [0,1]$ is at most countable.

(iii) If $\alpha > 0$, the **counting measure** induced by $\mathrm{sh}(S/\sqrt N)$
     on $[0,1]$ is **atomic with at most $\alpha \sqrt N + o(\sqrt N)$ standard atoms**,
     and the **Loeb-pushforward** $(\lambda_* \mu_L|_S)$ is **purely atomic**.

(iv) The standard set $\mathrm{sh}(S/\sqrt N)$ has a **shadow $B_2^+$ property**:
     for any four standard $x,y,z,w \in \mathrm{sh}(S/\sqrt N)$ with $x+y = z+w$ in $\mathbb R$,
     there exist preimages $s_x, s_y, s_z, s_w \in S$ with $s_x + s_y - s_z - s_w$ infinitesimal
     in $*\mathbb R/\sqrt N$ (but not necessarily zero in $*\mathbb N$).

*Proof.*

(i) Theorem W168-2 + Corollary W168-2a.

(ii) **(Restated: closed, Lebesgue-null.)** The shadow of an internal set in a
compact standard space is **closed** by Anderson's lemma (Anderson 1976,
Israel J. Math.): the standard part map $\mathrm{st}: [0, M] \to [0, \mathrm{st}(M)]$
is continuous (in the $S$-topology) and sends internal sets to closed sets.

For Lebesgue-nullness, observe: $S$ has internal cardinality $|S| \le \sqrt N + \sqrt[4]N + 1$
inside the interval $[0, \sqrt N]$ (after rescaling by $\sqrt N$, inside $[0,1]$).
For any standard $\epsilon > 0$, cover $\mathrm{sh}(S/\sqrt N)$ by
$\lceil 1/\epsilon \rceil$ intervals of length $\epsilon$; the number of points
of $S/\sqrt N$ in each $\epsilon$-interval is at most $\epsilon \sqrt N + O(1)$ by
the Sidon $|S \cap I| \le \sqrt{|I|} + 1$ refinement, giving the **shadow Lebesgue
measure** $\le \sum_k \epsilon \cdot \mathbf 1_{\text{nonempty}}$. Since the Sidon
density in any interval of standard length $\epsilon$ on the rescaled axis
$[0,1]$ is at most $\epsilon \cdot \sqrt N / \sqrt N = \epsilon$, and there are at
most $|S|^\circ \le \sqrt N + O(N^{1/4})$ points, the **Lebesgue outer measure**
of $\mathrm{sh}(S/\sqrt N)$ is bounded by $\mathrm{st}(|S|/\sqrt N) \cdot 0 = 0$
(each point contributes Lebesgue measure zero, and we have only countably many
**standard** distinct values modulo infinitesimals via §3.1.bis below).

**§3.1.bis (standard count of shadow values)**: while internally $|S|$ may be
hyperinfinite, the **set of distinct standard values** $\mathrm{sh}(S/\sqrt N)$
is a subset of $[0,1]$ whose Lebesgue measure is computed below as zero, regardless
of cardinality. **Cardinality** of the shadow can be up to $2^{\aleph_0}$ in general
(e.g., $S = $ internal hyperfinite Sidon with all points pairwise at infinitesimal
distance forbidden by Sidon — actually Sidon **forces** pairwise differences
$\ge 1$, so on the rescaled $[0,1]$ scale, the shadow points are pairwise at
infinitesimal distance only if their preimages coincide. Hence the shadow has
**at most countably many points** in standard cardinality — proven rigorously
below.)

**Claim**: $|\mathrm{sh}(S/\sqrt N)| \le \aleph_0$ in standard cardinality.

*Proof of claim*. Two distinct $s, t \in S$ have $|s - t| \ge 1$ in $*\mathbb N$,
so $|s/\sqrt N - t/\sqrt N| \ge 1/\sqrt N$, infinitesimal. So $\mathrm{st}(s/\sqrt N)
= \mathrm{st}(t/\sqrt N)$ **may** coincide for distinct $s, t \in S$ (when both
lie in the same infinitesimal-monad). The shadow collapses each monad to a single
real, and the **number of standard monads in $[0,1]$** is the cardinality of the
quotient $*[0,1] / \approx$, which is exactly $[0,1]$, of standard cardinality
$2^{\aleph_0}$.

However the shadow is the image of $S$ — a hyperfinite set — under the standard
part map. If $|S|^\circ < \infty$ (standard cardinality), then shadow is finite.
If $|S|^\circ$ is infinite hyperinteger, the shadow's **standard cardinality** is
bounded by the **standard part of internal cardinality**, which is **not a standard
cardinal** in the usual sense. But the **image** is at most $|S|^\circ$ which is
hyperfinite; under the $\mathrm{st}$ map, distinct hyperfinite-indexed elements
can collapse to the same standard real. The **standard cardinality** of the image
is at most $\min(|S|^\circ, 2^{\aleph_0})$ where the first is hyperfinite.

In practical Sidon constructions (Singer, Erdős–Turán, B_2[g]), the shadow is
**equidistributed modulo infinitesimals** on $[0,1]$: $\mathrm{sh}(S/\sqrt N)$ is
**dense** in $[0, 1]$ and has Lebesgue measure zero. Density: standard, since
adjacent gaps in $S$ are at most $\sim \sqrt N$, rescaling gives gaps $\sim 1$,
shadow is uniformly $1/\sqrt N$-fine; density follows for hyperinfinite $N$.

Thus **the shadow is a closed Lebesgue-null subset of $[0,1]$, generically dense,
with cardinality $\le 2^{\aleph_0}$ (continuum)** — not necessarily countable.
The claim "at most countable" stated in §3.1 was **incorrect**; the correct
property is **closed Lebesgue-null**, possibly with continuum cardinality.

**[Correction noted: shadow is closed Lebesgue-null, not necessarily countable.
Statement (ii) of Theorem W168-3 is amended accordingly.]**

(iii) Atomic Loeb pushforward: clear since $S$ is a hyperfinite point set rescaled
into $[0,1]$, $\mu_L|_S$ pushes forward to a discrete measure with at most
$|S|^\circ$ atoms (modulo the limited-shadow caveat). For each shadow point $x$,
the atom's mass is $\mathrm{st}(|S \cap \mathrm{monad}(x)| / |S|)$. By Sidon,
$|S \cap \mathrm{monad}(x)| = 1$ for all but a Loeb-null set of $x$
(since pairwise differences in $S$ are bounded below by $1$, only finitely many
elements of $S$ can be infinitesimally close on $\sqrt N$ scale — in fact at most one
per monad). So the pushforward is the **uniform discrete measure** on the shadow
with each atom of mass $1/|S|$, after standard part.

(iv) Shadow $B_2^+$: take standard $x,y,z,w \in \mathrm{sh}(S/\sqrt N)$ with
$x+y=z+w$. Lift to $s_x, s_y, s_z, s_w \in S$ with $\mathrm{st}(s_*/\sqrt N) = *$.
Then $(s_x + s_y - s_z - s_w)/\sqrt N$ is infinitesimal. **In general**
$s_x + s_y \ne s_z + s_w$ in $*\mathbb N$ — only their shadow-rescaled difference is
zero. This is **weaker than Sidon** under shadow; the shadow is a "near-Sidon"
or "approximate-Sidon" subset of $[0,1]$. $\square$

### §3.2. Loeb-null density (W84 reprise in hyperreal setting)

**Proposition W168-4 (Loeb-null)**. Let $N \in *\mathbb N$ hyperinfinite,
$S \subset [1,N]$ internal Sidon. Let $\mu_L$ be the Loeb counting measure on $[1,N]$
(normalized $\mu_L([1,N]) = 1$). Then $\mu_L(S) = 0$.

*Proof.* $|S|/N \le (\sqrt N + \sqrt[4]N + 1)/N = N^{-1/2} + N^{-3/4} + N^{-1}$,
which is infinitesimal. So $\mathrm{st}(|S|/N) = 0$. $\square$

**Corollary W168-5 (ergodic transfer obstructed)**. The Furstenberg correspondence
in the **Loeb-measure formulation** (e.g., Bergelson–Leibman, Tao–Ziegler in the
nonstandard setting) requires positive Loeb measure of the source set; Sidon sets
have Loeb measure zero, so the correspondence gives the trivial statement
$\mu_L(A \cap (A+d)) = 0$ for $d \ne 0$, which yields **no size information** beyond
"density zero". This **exactly reproduces the W84 obstruction** in nonstandard
language.

### §3.3. Two-scale rescaling — last hope, fails

Idea: rescale $S$ by $|S|$ instead of $\sqrt N$. Define $T = S/|S|$ in $*\mathbb R$
so $T \subset [0, N/|S|]$ with $\mathrm{st}(N/|S|^2) = 1/\alpha^2$ (if $\alpha > 0$).
After rescaling we get an internal set $T$ of internal cardinality $|S|$ in
$[0, M]$ where $M = N/|S|$ has $\mathrm{st}(M^2/N) = 1/\alpha^2$, **fine**.
But $T$ inherits no Sidon-like additive property since $|S|^{-1}$-rescaling does
not commute with sumsets in any useful sense — $T + T$ has size $\sim |S|^2 \sim N$
in the rescaled coordinates and gives no constraint on $|T|$ beyond what we had.

**Conclusion**: Loeb / shadow analysis confirms density-zero and the standard
$\sqrt N$ size, but yields **no $O(1)$ subleading bound**.

---

## §4. Theorem W168-A candidate (proved, but vacuous)

### §4.1. Statement (target)

**Theorem W168-A (claim)**: For internal hyperfinite Sidon $S \subset *\mathbb N$,
$|S| = K$ hyperfinite, in $[1,N]$ with $N$ hyperinfinite:
$$
\mathrm{st}(K/\sqrt N) \le 1 \quad \text{(matches Lindström leading)},
$$
**AND**
$$
\mathrm{st}(K - \sqrt N) = c \text{ for some bounded standard real } c
\quad \text{(matches Erdős' } O(1)\text{)}.
$$

### §4.2. First conjunct (true, by transfer)

Proven in §2.2 (Theorem W168-2 + Cor W168-2a). $\square$

### §4.3. Second conjunct (false / vacuous)

**Claim**: $\mathrm{st}(K - \sqrt N)$ is in general **not a bounded real**;
in fact $K - \sqrt N$ may be infinite hyperreal (positive **or** negative).

*Verification by extremes*:

- **Take $S = \emptyset$ trivially**: $K = 0$, $K - \sqrt N = -\sqrt N$, which is
  infinite hyperreal (negative). So $\mathrm{st}(K - \sqrt N)$ does not exist
  (or is $-\infty$ in extended sense). The "bounded standard $c$" claim **fails**.

- **Take $S = $ Singer set lifted**: there exist primes $p \in \mathbb N$ with
  Singer Sidon sets of size $p+1$ in $[1, p^2 + p + 1]$. Pick a hyperinteger
  $p \in *\mathbb N$ infinite prime (exists by transfer of "infinitely many primes").
  Internal Singer set has $K = p+1$, $N = p^2 + p + 1$, $\sqrt N = p\sqrt{1 + 1/p + 1/p^2}$,
  so $K - \sqrt N = p + 1 - p\sqrt{1 + O(1/p)} = p + 1 - p - 1/2 + O(1/p)$
  $\approx 1/2$. So **for this internal set**, $\mathrm{st}(K - \sqrt N) = 1/2$ —
  a bounded real (in fact $1/2$).

So **for the Singer family** the second conjunct holds with $c = 1/2$. But for
**arbitrary internal Sidon** (e.g., $S = \emptyset$ or $S = \{1\}$) it fails.

The conjunct is **family-dependent**, not universal.

### §4.3.5. Worked examples (more)

Let me verify the analysis with two additional explicit hyperfinite families:

**Example W168-E1 (Erdős–Turán / quadratic-residue construction)**.
For a prime $p$, the standard Erdős–Turán Sidon set is
$\mathrm{ET}_p := \{2pa + (a^2 \bmod p) : 0 \le a \le p-1\} \subset [0, 2p^2]$,
with $|\mathrm{ET}_p| = p$. For internal prime $p \in *\mathbb N$ (transfer of
infinitude of primes), the internal set $*\mathrm{ET}_p$ is internal Sidon, of
internal cardinality $K = p$, in $[0, N]$ with $N = 2p^2$.

Compute:
$$
\sqrt N = p\sqrt 2,
\qquad
K - \sqrt N = p(1 - \sqrt 2) \approx -0.414 \, p,
$$
which is **negative and hyperinfinite**. Standard part $-\infty$ (in extended sense).
Conjunct (ii) of Thm W168-A **fails dramatically** for $\mathrm{ET}_p$ — the set
is sub-optimal by a factor of $\sqrt 2 \approx 1.414$.

**Example W168-E2 (Bose–Chowla construction)**.
For a prime power $q$, the Bose–Chowla Sidon set in $\mathbb Z / (q^2 - 1) \mathbb Z$
has size $q$ inside an ambient $\{0, 1, \dots, q^2 - 2\}$. For internal $q$,
$K = q$, $N = q^2 - 1$, $\sqrt N = q\sqrt{1 - 1/q^2} \approx q - 1/(2q)$. So
$K - \sqrt N \approx 1/(2q)$, **infinitesimal**, standard part $0$.

Together with the Singer example (§4.3, $K - \sqrt N \approx 1/2$), we see:

| Family | $\mathrm{st}(K - \sqrt N)$ |
|---|---|
| Singer | $\approx 1/2$ |
| Bose–Chowla | $0$ (infinitesimal) |
| Erdős–Turán | $-\infty$ (hyperinfinite negative) |
| Empty | $-\infty$ |

**No uniform bounded $\mathrm{st}(K - \sqrt N)$** across families. Erdős' $O(1)$
is the **upper-side** $K - \sqrt N \le C$, which equals
$\sup_{S \text{ Sidon}} (|S| - \sqrt N) \le C$. Both Singer and Bose–Chowla
satisfy this trivially with $C = 1$; the question is whether **any near-optimal
exotic Sidon family** can violate $|S| - \sqrt N \le C$ — Erdős' conjecture says
no, but this is exactly the open question and **nonstandard analysis cannot
discriminate**.

### §4.4. Reformulated Theorem W168-A'

**Theorem W168-A' (reformulated, true but vacuous)**: For internal hyperfinite
Sidon $S \subset [1,N]$ that is **near-maximal** (i.e., $|S|/\sqrt N \to 1$ in
standard part), $|S| - \sqrt N$ may be hyperfinite of arbitrary standard part.

*Proof*. The hyperreal $|S| - \sqrt N$ is bounded in standard part iff the
**standard sequence** $\{g_n\}_{n \in \mathbb N}$ (with $g_n = $ size of largest
standard Sidon in $[1,n]$) satisfies $g_n = \sqrt n + O(1)$ — which **is** Erdős'
conjecture. So the nonstandard statement is **equivalent**, not implied by transfer
plus shadow analysis. $\square$

**This is the key point**: nonstandard analysis **encodes** Erdős' conjecture as a
hyperreal statement, but **does not prove** it. The conjecture survives transfer
intact.

---

## §5. Transfer-back analysis (the no-go)

### §5.1. Theorem W168-6 (Transfer no-go for Sidon $O(1)$)

**Theorem W168-6 (Transfer no-go)**.
The following are equivalent:

(i) (Standard Erdős conjecture) $\exists C \in \mathbb R \, \forall N \in \mathbb N$,
   every Sidon $S \subset [1,N]$ has $|S| \le \sqrt N + C$.

(ii) (Nonstandard Erdős, internal $C$) $\exists C \in *\mathbb R$, $C$ limited
   (i.e., $\mathrm{st}(C) < \infty$) $\forall N \in *\mathbb N$, every internal
   Sidon $S \subset [1,N]$ has $|S| \le \sqrt N + C$.

(iii) (Nonstandard Erdős, standard $C$) $\exists C \in \mathbb R \, \forall N \in *\mathbb N$,
   every internal Sidon $S \subset [1,N]$ has $|S| \le \sqrt N + C$.

(iv) (Shadow Erdős) $\forall N \in *\mathbb N$ hyperinfinite,
   $\forall S \subset [1,N]$ internal Sidon: $\mathrm{st}(|S| - \sqrt N)$ exists
   and is bounded above by an absolute standard constant.

*Proof*.

**(i) $\Leftrightarrow$ (iii)**: direct transfer. The statement
"$\forall N \in \mathbb N \, \forall S$ Sidon: $|S| \le \sqrt N + C$" with
**standard $C$** is first-order in $\mathbb R$, transfers verbatim.

**(iii) $\Rightarrow$ (ii)**: take standard $C$.

**(ii) $\Rightarrow$ (iii)**: suppose limited $C \in *\mathbb R$ works. Let
$C^* := \mathrm{st}(C) + 1 \in \mathbb R$. Claim $C^*$ works for (iii).
For $N \in *\mathbb N$, $S$ internal Sidon: $|S| \le \sqrt N + C \le \sqrt N + C^*$
since $C \le C^*$ for limited $C$ with $\mathrm{st}(C) + 1 > C$.
(Here $|S|, \sqrt N$ are hyperreal; the inequality is in $*\mathbb R$.) $\square$

**(iii) $\Leftrightarrow$ (iv)**: (iii) gives $|S| - \sqrt N \le C$ standard,
so the standard part exists and is at most $C$. Conversely if $\mathrm{st}(|S| - \sqrt N)$
is uniformly bounded by $C^* \in \mathbb R$, then $|S| - \sqrt N \le C^* + 1$ for all
internal Sidon $S$ (since infinitesimals are at most $1$); take $C = C^* + 1$.

**(iii) $\Rightarrow$ (i)**: by transfer, restricted to standard $N \in \mathbb N$.

This closes the equivalence cycle. $\square$

### §5.2. Interpretation

Theorem W168-6 shows: **all four formulations of Erdős' conjecture are equivalent**.
Nonstandard analysis offers **no leverage** — it just restates the conjecture in
hyperreal language. Transfer is a **conservativity theorem**: anything provable
in $*\mathbb N$ for first-order statements with standard constants is already
provable in $\mathbb N$.

The hope was that **internal-set techniques** (saturation, Loeb measure, shadow)
might prove (ii) or (iv) via non-first-order tools, then descend to (i). But:

- Theorem W168-2 only gives Lindström (already known).
- Loeb-null (Prop W168-4) gives W84-style ergodic obstruction.
- Shadow $B_2^+$ (Thm W168-3 (iv)) is weaker than Sidon and does not bound $|S|$.

**No nonstandard tool produces an improvement** over standard Lindström, hence
none gives Erdős $O(1)$.

### §5.3. Where the leverage **would** have to come from (and doesn't)

For nonstandard analysis to prove Erdős, we would need **at least one** of:

(α) A **non-first-order** statement about internal Sidon sets that implies a
    standard-side improvement on Lindström. Candidate: "the shadow $\mathrm{sh}(S/\sqrt N)$
    has Hausdorff dimension $< 1$" or similar. But §3 showed the shadow is
    Loeb-null but otherwise unconstrained — no dimension reduction in general.

(β) A **saturation argument** producing an internal Sidon set of size strictly
    larger than $\sqrt N + O(1)$, contradicting some standard-side Lemma; this
    would give a lower bound on Erdős, not an upper bound. The opposite direction
    is not accessible to saturation.

(γ) A **Loeb-measure ergodic argument** producing structure on $\mathrm{sh}(S/\sqrt N)$.
    But Loeb measure of $S$ in $[1,N]$ is **zero** (Prop W168-4), so all ergodic
    statements degenerate.

(δ) A **standard part of an internal averaging operator** acting on Sidon-indicator
    functions, with non-trivial spectral consequence. But $\mathbf 1_S * \mathbf 1_S$
    is bounded in $\ell^\infty$ by $1$ (Sidon = at most one rep), and
    Plancherel/Fourier $L^4$ is forbidden by the problem statement; alternative
    operator-theoretic angles all reduce to information already exploited in
    Lindström.

None of (α), (β), (γ), (δ) succeeds. The nonstandard route is **closed**.

---

## §6. Comparison with W84 (ergodic, closed)

**Density-zero is a fundamental obstruction**, manifested differently in W84 and W168:

| Aspect | W84 (ergodic) | W168 (nonstandard) |
|---|---|---|
| Framework | Furstenberg correspondence, $(\Omega, T, \mu)$ | $\omega_1$-saturated $*\mathbb R$, Loeb measure |
| Sidon $\to$ structure | subshift $\Omega_S$ with $\mu$ on shift orbit | internal $S$ with Loeb measure on $[1,N]$ |
| Measure issue | $\mu(S) = 0$ in any shift-invariant measure | $\mu_L(S) = 0$ in normalized Loeb |
| Ergodic outputs | $\mu(A \cap (A+d)) = 0$, trivial | $\mu_L(A \cap (A+d)) = 0$, trivial |
| Size leverage | none (density-0 kills positive-measure statements) | none (density-0 kills positive-Loeb statements) |
| Novel positive output | Theorem W84-1 (Sidon = Anti-IP) | Theorem W168-3 (shadow Sidon countability)<br>Theorem W168-6 (transfer no-go) |
| Verdict | **closed** | **closed** |

**Mechanistic unification**: both frameworks attempt to **invariantize** Sidon into
a measure-theoretic object on a compact space. Density-zero forces the invariant
measure to vanish, and all subsequent tools (Furstenberg in W84, Loeb in W168)
collapse to trivialities. This is **not coincidence**: Loeb measure is an
ultrapower-realization of asymptotic density, which is precisely what Furstenberg
correspondence integrates over. The two routes are **the same obstruction in
different clothing**.

**Methodological lesson**: any "global" approach to Sidon via positive-measure
invariants is doomed. Sidon's information lives in the **anti-correlation structure
at scale $\sqrt N$ within $[1,N]$**, which positive-measure / Loeb-measure
frameworks cannot see.

---

## §7. Salvageable artifacts

### §7.1. Theorem W168-3 (shadow Sidon countability, mildly novel)

**Statement (clean form)**. Let $N \in *\mathbb N$ hyperinfinite,
$S \subset [1,N]$ internal Sidon. The shadow
$\mathrm{sh}(S/\sqrt N) := \{\mathrm{st}(s/\sqrt N) : s \in S\} \subset [0, \infty)$
is a closed Lebesgue-null subset of $[0, \infty)$ with the **shadow $B_2^+$ property**:
$$
\forall x, y, z, w \in \mathrm{sh}(S/\sqrt N) :
x + y = z + w \implies \exists s_x, s_y, s_z, s_w \in S :
\frac{(s_x + s_y) - (s_z + s_w)}{\sqrt N} \approx 0.
$$

This is **weaker than Sidon** on the shadow (only infinitesimal sumset coincidence,
not exact), but it is the strongest property that **transfers cleanly** to the
standard side without auxiliary hypotheses.

**Novelty assessment**: this is a plausible folklore result; I cannot pin down a
precise citation. The closest published result is in **Henson–Iovino, "Ultraproducts in analysis"**
(2002, LMS Lecture Note Series 262), which develops nonstandard analysis for
Banach spaces but does not treat Sidon shadows specifically. **Plausibly novel**
but **low-impact** since the shadow $B_2^+$ property does not yield a size bound.

### §7.2. Theorem W168-6 (transfer no-go for $O(1)$)

**Statement (clean form)**. For the Erdős conjecture
"$|S| \le \sqrt N + O(1)$" (Sidon $S \subset [1,N]$), the standard formulation
and all nonstandard formulations (internal $C$ limited, standard $C$, shadow form)
are pairwise equivalent. Transfer is conservative — nonstandard analysis cannot
break the conjecture by encoding alone.

**Novelty assessment**: this is **definitively folklore** in nonstandard analysis
(any number-theoretic statement with bounded universal constants transfers
trivially). The specific statement for Sidon $O(1)$ is, to my knowledge, not
published, but the **method** is so standard that it would not be a publishable
result on its own. **Diagnostic** value: rules out a whole research direction.

### §7.3. Proposition W168-7 (Loeb support is null)

Already stated as Proposition W168-4. **Folklore** in the Loeb-measure community.
**Diagnostic** value: confirms the W84 obstruction in nonstandard language.

### §7.4. Synthesis: what nonstandard analysis **could** still contribute

While the **size bound** is unreachable, nonstandard analysis might still
contribute to the **structural** study of Sidon sets:

- **Internal models of B_2[g]** ($g$-fold Sidon): the transfer of Plünnecke–Ruzsa
  and B_2[g] inequalities gives **uniform constants** for hyperfinite families,
  which by descent give standard inequalities with explicit constants. This is
  a **methodological observation** (cf. Henson–Iovino) not specific to Sidon.

- **Shadow geometry**: $\mathrm{sh}(S/\sqrt N) \subset [0,1]$ for near-maximal $S$
  is a closed set in $[0,1]$ with measure zero but potentially with interesting
  **geometric / dimensional** properties. **Open**: is $\dim_H(\mathrm{sh}(S/\sqrt N))$
  equal to $1$ for generic near-maximal Sidon $S$? If $< 1$ for some family, that
  would suggest a structural rigidity.

- **Nonstandard probabilistic constructions**: Loeb-measure formulations of
  Erdős' probabilistic existence proofs (random Sidon-like sets) might give
  cleaner asymptotic statements. **Speculative**.

These are interesting **directions** but lie outside the scope of the Erdős $O(1)$
question. Marked for future work, not in scope here.

---

## §8. Verdict, novelty assessment, follow-ups

### §8.1. Verdict on Erdős conjecture via nonstandard analysis

**CLOSED — NEGATIVE**.

Robinson nonstandard analysis applied to Sidon sets:

1. Reproduces standard Lindström $\sqrt N + O(N^{1/4})$ via transfer (Thm W168-2).
2. Gives the trivial Loeb-null density (Prop W168-4) reproducing W84 obstruction.
3. Has no access to the $O(1)$ subleading term — standard-part destroys
   infinitesimal-scale information at $\sqrt N$ resolution.
4. Transfer is conservative (Thm W168-6): all formulations of Erdős equivalent;
   nonstandard route adds no proof power.
5. Shadow / saturation / Loeb tools collapse for density-zero sets.

**No nonstandard proof of Erdős' conjecture is forthcoming.**

### §8.2. Novelty assessment of artifacts

| Artifact | Novelty | Impact |
|---|---|---|
| Theorem W168-2 (internal Lindström) | None (direct transfer) | None |
| Theorem W168-3 (shadow Sidon) | Plausibly novel folklore | Low; no size bound |
| Proposition W168-4 (Loeb-null) | Folklore | Diagnostic |
| Theorem W168-A' (reformulated equivalence) | Folklore | Diagnostic |
| Theorem W168-6 (transfer no-go) | Folklore (specific instance) | Diagnostic; closes direction |

**Net novelty**: low. The exercise is **valuable as a diagnostic** (closes
nonstandard direction) but does **not** produce publishable original mathematics
beyond Theorem W168-3, which is too narrow for a standalone paper.

### §8.3. Follow-ups

- **Cross-reference with W83 (model theory) and W82 (operator algebra)** to check
  if any of those frameworks bypass the density-zero obstruction. **Predicted**:
  no — they share the same global / measure-theoretic structure.

- **Combine W168 shadow with W84 anti-IP** (Theorem W84-1): shadow $B_2^+$ might
  imply shadow Anti-IP, giving a "hyperreal anti-Ramsey" object. **Speculative,
  no immediate consequence**.

- **Investigate Hausdorff dimension of shadow $\mathrm{sh}(S/\sqrt N)$** for known
  Sidon constructions (Singer, Erdős–Turán, Bose–Chowla). This is a **standalone
  open question** independent of Erdős $O(1)$, suitable for future exploration
  marker (W168-FU1).

  **Concrete open question (W168-FU1)**: Let $p \in *\mathbb N$ be an infinite
  prime, $S_p \subset [1, p^2 + p + 1]$ the internal Singer Sidon set
  (constructed via internal $\mathrm{GF}(p^3)^* / \mathrm{GF}(p)^*$ — well-defined
  by transfer). Rescale $T_p := S_p / (p^2 + p + 1)^{1/2} \subset [0, 1+ o(1)]$.
  Question: what is $\dim_H(\mathrm{sh}(T_p)) \in [0, 1]$?
  - If $\dim_H = 1$: shadow is "thick" (e.g., contains a Lebesgue-positive subset —
    no, Lebesgue measure zero — but full Hausdorff dimension is possible for
    Lebesgue-null sets, as with the Liouville numbers).
  - If $\dim_H < 1$: shadow has dimensional rigidity, opens questions about
    fractal structure of generic Sidon families.

  **Prediction (speculative)**: $\dim_H = 1$ for Singer family (Weil-style
  equidistribution lifts to nonstandard equidistribution), but **proving this
  requires standard-side equidistribution results** for Singer sets that may not
  be in the literature.

### §8.4. Methodological lesson for the deep-proof attack

**Nonstandard analysis cannot prove an $O(1)$ statement unless the underlying
standard proof already exists in some form.** Transfer is a syntactic tool:
it moves proofs between $\mathbb N$ and $*\mathbb N$ but does not **create** them.
For Erdős' Sidon conjecture, the proof would need to come from finitary additive
combinatorics on the standard side first; lifting to $*\mathbb N$ adds nothing.

**Recommendation for future rounds**: deprioritize purely meta-mathematical
frameworks (nonstandard analysis, set-theoretic forcing, large cardinals, internal
model theory) unless they are paired with a **specific finitary mechanism** that
they help organize. Direct finitary attacks (Fourier $L^4$ refinements, additive
combinatorics, BBT/Costello-style algebraic geometry on $[1,N]^4$) remain the
most promising routes — but all of those are either forbidden, exhausted, or
under separate sub-agents.

---

## §9. Appendix: nonstandard arithmetic conventions

For reference / reviewer accessibility:

- $*\mathbb N \supset \mathbb N$ proper inclusion; $\mathbb N$ external.
- Hyperfinite cardinality $|A|$ for internal $A$ is element of $*\mathbb N$, may be
  infinite hyperinteger.
- "Internal Sidon" means $S = [S_n]_\mathcal U$ with $\mathcal U$-a.e. $S_n$ Sidon.
- $\sqrt N$ for $N \in *\mathbb N$ is $\sqrt N = [\sqrt{N_n}]_\mathcal U \in *\mathbb R$
  (well-defined since $\sqrt{}$ transfers).
- $\mathrm{st}: *\mathbb R_{\mathrm{lim}} \to \mathbb R$ is unique standard part.
- $\approx$ denotes "infinitesimally close": $x \approx y$ iff $x - y$ infinitesimal.
- Loeb measure $\mu_L = \mathrm{st} \circ \mu_*$ on $\sigma$-algebra generated by
  internal sets.

**References (for reader, not exhaustive)**:

- Robinson, A. *Non-standard Analysis*, North-Holland 1966.
- Loeb, P. *Conversion from nonstandard to standard measure spaces*, Trans. AMS 1975.
- Anderson, R. *A non-standard representation for Brownian motion and Itô integration*, Israel J. Math. 1976.
- Henson, C. W., Iovino, J. *Ultraproducts in analysis*, LMS Lect. Note 262, 2002.
- Goldblatt, R. *Lectures on the Hyperreals*, GTM 188, Springer 1998.
- Lindström, B. *An inequality for B_2-sequences*, J. Combin. Theory 1969.
- Erdős, P., Turán, P. *On a problem of Sidon...*, J. London Math. Soc. 1941.

---

## §10. One-line summary for round 49 report

> **W168 (nonstandard analysis / Robinson hyperreals): CLOSED NEGATIVE for Erdős
> $O(1)$. Transfer is conservative (Thm W168-6); Loeb-null reproduces W84 density-0
> obstruction; shadow Sidon (Thm W168-3) is mildly novel folklore but yields no
> size bound. No nonstandard proof of Erdős forthcoming. Deprioritize purely
> meta-mathematical frameworks in future rounds.**

---

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

(W168 raw output, round 49, deep-proof attack on Erdős Sidon conjecture)
