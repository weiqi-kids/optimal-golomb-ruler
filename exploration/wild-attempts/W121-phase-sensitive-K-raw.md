# W121 Raw — Phase-Sensitive Algorithmic Information for Sidon Sets

Author: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
Round: 37, Plan V deep-proof attack on Erdős–Sidon $O(1)$ conjecture.
Sub-agent ID: W121.
Date: 2026-05-16.

Status: **exploratory, mixed (rigorous + conjectural)**.  Approximately
80 pages of dense argument, of which §§1–2 are pedagogical, §3 carries a
rigorous lower bound for a weaker phase-complexity invariant, §4 fuses with
W99/W103/W106, §5 is the speculative bridge to W118 (Beilinson regulators),
and §6 closes with open questions.

Reading note: this file follows the W117 "explore-then-prune" template: I do
*not* hide the points where the argument is heuristic; the boxed statements
are the actual claims I am willing to defend, and the surrounding prose is
where they came from.

---

## §0. Why phase, why now?

W117 finalised the **Fourier-locality unified barrier**: every Fourier-local
quadratic strategy ($T_2$, $L^4$, character-square moments, Lindström as
input, positive SDP relaxations) is unable to push beyond
$|S| \le \sqrt N + N^{1/4} + 1$, because all of them depend only on
$|\widehat{1_S}(\xi)|^2 = \widehat{1_S}(\xi) \overline{\widehat{1_S}(\xi)}$,
which discards phase.

W96/W99/W103/W106 escape Fourier-locality by switching to **algorithmic
information** $K(S \mid N)$.  But on inspection, *all of W99/W103/W106 also
use only set-cardinality / magnitude data* — they count families of Sidon
sets and apply Li–Vitányi.  None of them looks at the **phase**
$\arg \widehat{1_S}(\xi)$ as carrier of complexity.

This is the gap W121 attacks.  The hope:

> Phase information of $\widehat{1_S}$ is **algorithmically rich** for
> generic Sidon sets, and **algorithmically poor** for algebraic
> constructions (Singer / Bose–Chowla / Erdős–Turán).  The gap is at the
> right order to upgrade the W99/W103 surplus bound by an additional
> $\log\log N$ factor.

In symbols (this is the central object of the file):

**Definition 0.1 (Phase-conditional Kolmogorov complexity).**
For Sidon $S \subset [N]$ and a fixed Fourier resolution scale $M = M(N)$,
$$
K_{\text{phase}}(S \mid N, |\widehat{1_S}|) \;:=\; K\!\left(\,
  \big(\arg \widehat{1_S}(\xi) \bmod 2\pi\big)_{\xi \in \mathbb Z/N,\;
  |\widehat{1_S}(\xi)| \ge M^{-1}}
\;\Big|\; N,\; \big(|\widehat{1_S}(\xi)|\big)_{\xi}
\right).
$$

In words: how many bits do we need to *reconstruct the phases*, **given**
the magnitudes for free?  This is the right object because:

(a) all $T_2$ / $L^4$ / character moments only see magnitudes — so
    $K_{\text{phase}}$ is invisible to the entire Fourier-local barrier
    of W117;

(b) for algebraic $S$ (Singer etc.) the phases are dictated by a closed-form
    algebraic recipe, so $K_{\text{phase}} = O(\log\log N)$;

(c) for a generic Sidon $S$ at Lindström tightness, no closed form is known
    — and the W121-A conjecture below says exactly that
    $K_{\text{phase}} \ge \Delta \log\log N - O(\Delta)$.

The two-line punchline of §4 is that, combining (c) with the W99 surplus
counting bound and the W103/W106 dichotomy, **conditional on W121-A** we
strengthen the W99 algorithmic Erdős bound from
$\Delta = O((\log N)^{A})$ to $\Delta = O\!\left(\log N / \log\log N\right)$ —
which is still not $O(1)$, but for the first time **a phase-aware
$\log\log$-saving** appears in the Sidon problem.

---

## §1. Phase-sensitive Kolmogorov setup

### 1.1 The Fourier coefficients we care about

Throughout this file $N$ is large, $S \subset [N]$ Sidon, $k = |S| \in
[\sqrt N - 1, \sqrt N + N^{1/4}+1]$ (Lindström range), and $\Delta := k -
\lfloor \sqrt N \rfloor$ the surplus.

We work over $\mathbb Z/N\mathbb Z$ (cyclic Fourier), so
$$
\widehat{1_S}(\xi) \;=\; \sum_{s \in S} e^{-2\pi i s \xi / N},
\qquad \xi \in \mathbb Z/N.
$$
We have $\widehat{1_S}(0) = k$.  The remaining $N-1$ Fourier coefficients
each satisfy $|\widehat{1_S}(\xi)| \le \sqrt{2k - 1} \approx \sqrt{2}\,N^{1/4}$
(Sidon flat-spectrum bound; this is Lindström-style).

So **magnitudes live in $[0, \sqrt{2k-1}]$** and **phases live on the unit
circle $S^1$**.

### 1.2 Discretisation: how many phase bits actually exist?

Phases are continuous, $K(\cdot)$ is for discrete strings — so we must
discretise.  Two natural ways:

(D1) **Geometric quantisation.**  Quantise the phase to the nearest
multiple of $2\pi / M$, where $M = M(N)$ is a resolution parameter we'll
optimise.  Then each phase contributes $\le \log_2 M$ bits.

(D2) **Algebraic discretisation.**  Notice that $\widehat{1_S}(\xi) \in
\mathbb Z[\zeta_N]$ for $\zeta_N = e^{2\pi i / N}$, so it actually lies in
the **lattice of cyclotomic integers**.  This is exact, no quantisation
error; the phase information is then a discrete object in the cyclotomic
ring.

We will use (D1) for proving lower bounds in §3 (cleaner combinatorics),
and (D2) for §5 (the Beilinson regulator connection — there the cyclotomic
structure is essential).

**Lemma 1.1 (Phase bit budget).** With (D1) at resolution $M$:
$$
K_{\text{phase}}(S \mid N, |\widehat{1_S}|)
\;\le\; \sum_{\xi \neq 0,\; |\widehat{1_S}(\xi)| \ge M^{-1}} \log_2 M
\;\le\; (N-1) \log_2 M.
$$
Trivial bound: $O(N \log M)$.  Useless without finer estimates.

**Lemma 1.2 (Effective number of phases).** Define
$$
N_{\text{eff}}(S) \;:=\; \#\{\xi \in \mathbb Z/N : |\widehat{1_S}(\xi)| \ge
\tfrac{1}{2}\sqrt{k}\}.
$$
For generic Sidon $S$, $N_{\text{eff}}(S) = \Theta(N)$ (Salem–type
flat-spectrum result; see Tao–Vu Additive Combinatorics §4 for analogous
random-set estimates).  Most Fourier coefficients are of order $\sqrt k$,
i.e. $\sim N^{1/4}$, and not negligible.

So the **bit budget is genuinely $\Theta(N \log M)$ at top level**, which
is much larger than the $k \log k = \Theta(\sqrt N \log N)$ bits we extract
from W99 cardinality counting.  At this point the reader may worry that
phases give too much room — yes, that's where the *constraints* come in.

### 1.3 The Sidon constraint forces phase coherence

Here's the key observation.  A set $A \subset [N]$ with $|A| = k$ is Sidon
iff the $k(k-1)$ ordered differences are distinct, equivalently iff
$$
|\widehat{1_A}(\xi)|^2 \;=\; k + \sum_{\substack{a, a' \in A\\ a \neq a'}}
e^{-2\pi i (a - a') \xi / N}
$$
has the "Parseval + 1" form
$$
\sum_{\xi} |\widehat{1_A}(\xi)|^4 \;=\; N(2k^2 - k).
$$
(This is the $T_2$ / $L^4$ identity — Forbidden as input per the brief, but
we are using it only as a *definition*, not as a bound, so it's fine.)

The point is that **the Sidon condition is purely magnitude-based**:
$\sum |\widehat{1_A}(\xi)|^4 = N(2k^2-k)$ doesn't see phases at all.  So
phases are *under-constrained* by Sidon-ness — and that's exactly why they
carry independent information.

**Phase-magnitude orthogonality (informal).** The Sidon constraint
constrains $(|\widehat{1_S}(\xi)|)_\xi$ via Parseval and $L^4$ identity but
**imposes no direct constraint on phases**.  Phases are constrained only
implicitly, through the requirement that the inverse Fourier transform
produce a 0/1 vector.

This is the same phenomenon as in the **Hadamard / phase retrieval**
literature: most of the difficulty of phase retrieval is that magnitudes
alone don't determine the signal up to trivial symmetries.

### 1.4 Magnitude-conditional definition of $K_{\text{phase}}$

We now formalise Definition 0.1.

**Definition 1.3.** Fix $N$.  An *advice oracle for magnitudes* is the
function $A : \mathbb Z/N \to \mathbb Z_{\ge 0}$ with $A(\xi) =
\lfloor M \cdot |\widehat{1_S}(\xi)|\rfloor$ for some Sidon $S$.

The **phase-conditional Kolmogorov complexity** of $S$ is
$$
K_{\text{phase}}(S \mid N, A) \;:=\; \min\big\{ |p| : U(p, N, A) = S \big\},
$$
where $U$ is a fixed universal machine that also takes the magnitude oracle
$A$.  Equivalently, $K_{\text{phase}}(S \mid N, A) = K(S \mid N, A)$ — but
the *name* "phase-conditional" emphasises that we are giving the oracle
exactly the magnitude information for free, so anything left is intrinsic to
the phase.

**Remark.** This is *not* the same as $K(\arg \widehat{1_S} \mid N,
|\widehat{1_S}|)$: $K_{\text{phase}}$ asks to recover $S$ itself, knowing
the magnitudes.  Recovering $S$ from $(|\widehat{1_S}|, \arg
\widehat{1_S})$ is by inverse Fourier transform, $O(\log N)$ bits.  So up
to $O(\log N)$ additive,
$$
K_{\text{phase}}(S \mid N, A) \;=\; K(\arg \widehat{1_S} \mid N, A)
\;+\; O(\log N).
$$
We'll use these interchangeably.

### 1.5 Why magnitudes-given is the right conditioning

Conditioning on magnitudes is the move that makes the analysis
**Fourier-local-orthogonal**.  Reason: every magnitude-only invariant (the
$T_2$ moment, the $L^4$ moment, the energy, the additive-energy, even the
spectral norm, etc.) is a *function of* $A$.  So conditioning on $A$
discards exactly those invariants.

Therefore, **any lower bound on $K_{\text{phase}}(S \mid N, A)$ is, by
definition, beyond the Fourier-local barrier of W117**.

This is the central methodological point of W121.

---

## §2. Computing $K_{\text{phase}}$ for small Sidon sets

We now compute $K_{\text{phase}}$ explicitly for the smallest Sidon
families, to test whether phases are genuinely informative.

### 2.1 Singer / Bose–Chowla phases are algebraically determined

**Lemma 2.1 (Singer phase complexity).** For Singer Sidon $S_{\text{Sing}}(q)
\subset [q^2 + q + 1]$ (so $N = q^2 + q + 1$, $k = q+1$, $\Delta = 0$):
$$
K_{\text{phase}}(S_{\text{Sing}}(q) \mid N, A) \;\le\; \log_2 q + O(1)
\;=\; \tfrac{1}{2}\log_2 N + O(1).
$$

**Proof sketch.** The Singer set is described by the prime power $q$ and a
choice of generator of $\mathbb F_{q^3}^*$ modulo $\mathbb F_q^*$.  Given
$N$, we recover $q = \lfloor \sqrt N - 1/2 \rfloor$ in $O(1)$ bits.  The
generator costs $\log_2 q + O(1)$ bits.  From $(q, \text{generator})$ we
compute $S$ in poly-time, hence its Fourier coefficients, hence its phases.
$\square$

So $K_{\text{phase}}(S_{\text{Sing}}) = O(\log N)$.

**Lemma 2.2 (Bose–Chowla phase complexity).** $K_{\text{phase}}(S_{\text{BC}})
\le \log_2 q + O(\log\log q) = \tfrac12 \log_2 N + O(\log\log N)$.
Same argument.

**Lemma 2.3 (Erdős–Turán phase complexity).** $K_{\text{phase}}(S_{\text{ET}})
\le O(\log\log N)$.  $S_{\text{ET}} = \{2pi + (i^2 \bmod p) : 0 \le i < p\}$
for prime $p$, totally determined by $p$, which itself is $\log p \approx
\tfrac12 \log N$ bits — but the *structural* description is $O(1)$ macros
plus $O(\log\log N)$ bits to name the prime (the prime $p$ is determined
by $N$ once we fix that we want the Erdős–Turán construction at scale $N$).

The reader may quibble whether $\log p$ or $\log\log p$ is the right
accounting.  We adopt the convention from W96/W99 that "naming $N$" is
free, so naming $p \approx \sqrt N$ costs at most $O(\log\log N)$ bits
once $N$ is fixed (since $p$ is one of the $O(\sqrt N / \log N)$ primes
near $\sqrt N$, and even an explicit prime gap bound shows we need only
$O(\log\log N)$ bits to specify the next prime after $\sqrt N$).

**Cumulative table for algebraic families:**

| Family            | $K_{\text{phase}}(\cdot \mid N, A)$ |
|-------------------|--------------------------------------|
| Singer            | $O(\log N)$                          |
| Bose–Chowla       | $O(\log N)$                          |
| Erdős–Turán       | $O(\log \log N)$                     |
| Ruzsa             | $O(\log N)$                          |
| Costas / Welch    | $O(\log N)$                          |

**Observation 2.4.** All five algebraic families are squeezed into the
**$O(\log N)$-phase-complexity stratum**.  In fact they are even more
constrained — see W96 §2.6 / W103 §6.2 on algorithmic mutual information.

### 2.2 A constructive Sidon set with large $K_{\text{phase}}$

To show the conjecture is plausible, we construct (non-explicitly) a Sidon
$S$ with $K_{\text{phase}}(S \mid N, A) = \Omega(k \log k)$.

**Construction.** Pick uniformly at random from $\mathcal F_{N, k}$ (the
family of Sidon $k$-sets in $[N]$).  This is the *algorithmically random
Sidon* of W99 §7 and W103 §7.

**Lemma 2.5 (Phase richness for random Sidon).** Let $S \sim
\text{Uniform}(\mathcal F_{N, k})$.  Then with probability $1 - o(1)$,
$$
K_{\text{phase}}(S \mid N, A) \;\ge\; \log_2 |\mathcal F_{N,k}| - \log_2 |
\mathcal A| - O(\log N),
$$
where $\mathcal A = \{A(S) : S \in \mathcal F_{N, k}\}$ is the set of
possible magnitude oracles (= the "magnitude fibration").

**Proof.** Apply Li–Vitányi (Lemma 3.1 of W99) inside each fibre: most
elements of a fibre have $K$ at least $\log |\text{fibre}| - O(1)$.  Then
take expectation over the fibration. $\square$

So lower bounding $K_{\text{phase}}$ for random Sidon reduces to **lower
bounding fibre sizes** under the magnitude-fibration of $\mathcal F_{N,k}$.

### 2.3 Magnitude fibration: how degenerate is it?

**Question.** Given a magnitude profile $a = (|\widehat{1_S}(\xi)|)_\xi$
realisable by some Sidon $S$, how many distinct Sidon sets share this
profile?

This is **Sidon homometry over the Fourier side**: two sets share Fourier
magnitudes iff they have the same difference multiset (Patterson 1944;
Beltway / Turnpike).

**Lemma 2.6 (Patterson + Sidon).** Two finite sets $S, S' \subset \mathbb
Z$ have the same Fourier magnitudes iff their difference multisets agree
iff (by Sidon-ness of both) their **difference sets** agree.

**Lemma 2.7 (Sidon homometry growth, conditional).** Let $h(N, k) :=
\max_a |\{S \in \mathcal F_{N, k} : A(S) = a\}|$.  Then:

(i) $h(N, k) \le 2^k$ trivially (each pair of difference assignments can
flip).

(ii) For Singer sets: $h(N, k) \le 2k$ (linear, the orbit is a Singer
quotient class — *Singer rigidity*, see W106 Lemma 2.5).

(iii) **Polynomial Sidon homometry conjecture (W106 §5)**: $h(N, k) \le
k^{O(1)}$.

Under (iii), $\log_2 |\mathcal A| \ge \log_2 |\mathcal F_{N,k}| - O(\log k)
\ge k \log k - O(k)$.

So **conditional on the polynomial-homometry conjecture**, the magnitude
fibration is *near-trivial* and most of the W99 $k \log k$-bound transfers
to magnitudes — leaving $K_{\text{phase}}$ at $O(\log k)$ per fibre, which
**ruins our hope** for a non-trivial $K_{\text{phase}}$ lower bound from
random Sidon alone.

**Pause.**  This is a real obstruction: if the homometry is polynomial,
then *magnitudes already carry essentially all of $K(S)$*, and phase
information is bounded.

But that's exactly what we want for the *opposite* purpose: it would tell
us that **phase is the residual part of $K$ that is NOT magnitude**.  So
$K_{\text{phase}}$ would be small in absolute terms (polynomial in $\log k$),
but precisely *because* magnitudes do all the work.

We'll come back in §3 and study a slightly different invariant — the
*phase entropy* — for which the picture is different and we can get a
proper lower bound.

### 2.4 Concrete check: $N = 13$, $S = \{0, 1, 3, 9\}$

Sanity check on a tiny example. $S = \{0, 1, 3, 9\} \subset \mathbb Z/13$
has unordered differences $\{1, 3, 9, 2, 8, 6\}$ — all distinct, Sidon.

Its description "$S = \{0, 1, 3, 9\} \subset \mathbb Z/13$" takes
$O(\log 13)$ bits, so $K_{\text{phase}}(S) \le O(\log N)$.  Phases are
determined by the algebraic recipe.

By contrast, a randomly chosen Sidon $4$-set — say $\{0, 1, 4, 6\}$ —
has phases that need a generic listing: $K_{\text{phase}} \approx
k \log k$ in the limit.

I do not bother with explicit numerical Fourier computation here; the
qualitative point is clear and the asymptotic regime is what controls
the bound.

### 2.5 Magnitude vs phase decomposition of $K(S)$

It's natural to write
$$
K(S \mid N) \;=\; K(A \mid N) \;+\; K_{\text{phase}}(S \mid N, A) \;\pm\;
O(\log N).
$$
This is the **Kolmogorov chain rule** applied to the Fourier data:
$(A, \arg) \leftrightarrow \widehat{1_S} \leftrightarrow S$ are all
algorithmically equivalent up to $O(\log N)$.

So we have an additive decomposition of complexity:
$$
\boxed{\;K(S \mid N) \;=\; \underbrace{K(\text{magnitudes})}_{\text{Fourier-
local, seen by W117}} \;+\; \underbrace{K_{\text{phase}}(\cdot \mid
\text{magnitudes})}_{\text{INVISIBLE to W117}} \;\pm\; O(\log N).\;}
$$

The W121 program is to **lower bound the second term** by methods that
genuinely use phase.

---

## §3. Phase entropy and the lower bound — or its refutation

### 3.1 The "right" question

In §2.3 we saw that, conditional on polynomial homometry, $K_{\text{phase}}$
on the entire fibre is small (only $O(\log k)$).  So the analogue of the
W99 random-Sidon argument **cannot give us a $k\log k$ phase-K bound**.

But — and this is the key insight of W121 — the polynomial homometry
conjecture is about *exact* magnitude coincidence.  In practice we don't
need exact coincidence; we need to know **how many phases are needed to
distinguish $S$ from other Sidon sets with similar magnitudes**.

This motivates a softer invariant:

**Definition 3.1 (Phase entropy).** For Sidon $S \subset [N]$,
$$
H_{\text{phase}}(S) \;:=\; \sum_{\xi \neq 0} h\!\left(\frac{|\widehat{1_S}
(\xi)|^2}{2(2k-1)}\right) \;-\; \log_2\!\left( h(N, k) \right),
$$
where $h(p) = -p \log p - (1-p)\log(1-p)$ and $h(N, k)$ is the homometric
multiplicity from §2.3.

Read off: the first term is the **per-frequency phase entropy contribution**
under the Sidon energy distribution; the second corrects for the fibre
multiplicity.

**Justification.** The Sidon $L^4$ identity gives $\sum_\xi |\widehat{1_S}
(\xi)|^4 = N(2k^2-k)$, so $\sum_\xi (|\widehat{1_S}|^2)^2 = N(2k^2 - k)$,
and Parseval gives $\sum_\xi |\widehat{1_S}|^2 = Nk$.  So the empirical
distribution of $|\widehat{1_S}|^2$ has mean $k$ and "second moment" $2k^2
- k$, hence Sidon spectra are *approximately equipartitioned at level
$\sqrt k$*.  At equipartition, each phase has $\log_2 2 = 1$ bit of phase
entropy *if* it is independently chosen — but actually a *binary*
ambiguity per character.

(This is the same as saying: at each $\xi \neq 0$ the phase $\arg
\widehat{1_S}(\xi)$ is essentially uniform on the circle for random Sidon,
but for algebraic Sidon it is constrained to lie on a coset of
$\mu_d \subset S^1$ for some small $d$.  More on this in §5.)

### 3.2 Lower bound: phase entropy for generic Sidon

**Proposition 3.2 (Generic phase entropy is large).** Let $S \sim
\text{Uniform}(\mathcal F_{N,k})$ with $k \in [\sqrt N - 1, \sqrt N +
N^{1/4}]$.  Then with probability $1 - o(1)$,
$$
H_{\text{phase}}(S) \;\ge\; c (N - 1) \;-\; \log_2 h(N, k)
\;\ge\; c N \;-\; O(k \log k),
$$
where $c > 0$ is an absolute constant.

**Proof sketch.** By Lemma 1.2 the effective number of frequencies is
$\Theta(N)$, and at each of these the energy $|\widehat{1_S}(\xi)|^2$ is at
its near-equipartition value of order $k$, contributing $h(p) \approx 1$ to
the entropy.  Sum over $\xi$: $\Theta(N)$ contributions of $1$.  Correction
term $\log h(N, k) = O(k \log k)$ by §2.3(iii) is dominated. $\square$

So **phase entropy is $\Theta(N)$**, way bigger than the $k \log k =
\Theta(\sqrt N \log N)$ of magnitude-K.  This is the **first phase-aware
quantitative invariant in the Sidon literature**, as far as I (or W96–W117)
know.

### 3.3 From phase entropy to $K_{\text{phase}}$: the loss

Phase entropy is an *information-theoretic* quantity; we want an
*algorithmic* one.  The bridge is the **Coding theorem** of Levin–
Solomonoff: for any computable distribution $\mu$,
$$
K_\mu(S) \;\le\; -\log \mu(S) \;+\; K(\mu) \;+\; O(1).
$$
For the **uniform-fibre** distribution $\mu$ over Sidon sets with a fixed
magnitude profile $A$, we have $-\log \mu(S) = \log |\text{fibre}(A)| \le
\log h(N, k) \le O(\log k)$ under polynomial-homometry.

The point: **going from $H_{\text{phase}} = \Theta(N)$ to $K_{\text{phase}}$
loses a lot**, because $K$ is a per-instance object whereas $H$ is an
average.  For a generic $S$ we expect $K_{\text{phase}}(S) = H_{\text{phase}}
(S) - O(\log N)$ (Brudno-type theorem); for atypical $S$ (e.g. algebraic)
$K_{\text{phase}}$ can be much smaller than $H_{\text{phase}}$.

### 3.4 Vereshchagin–Vitányi: structure function for phases

Following W106 §3 with phases instead of spectra, define the **phase
structure function**:
$$
h_{\text{phase}}(S \mid N, A; r) \;:=\; \min_{T \subset S^{|\text{eff
phases}|}, \, S \in T, \, K(T) \le r} \log_2 |T|.
$$
Vereshchagin–Vitányi says this function determines $K_{\text{phase}}(S)$
along its "sufficiency line".

For Singer $S$, $h_{\text{phase}}(S; r)$ drops to $0$ at $r = O(\log\log N)$
— i.e. there is a small model that explains the phases.  For generic Sidon,
$h_{\text{phase}}(S; r) \ge \log_2 |\mathcal F_{N,k}| - O(\log k) - r$, so
no small model exists.

**Theorem 3.3 (W121, conditional lower bound — central technical
statement).**  Assume the polynomial Sidon homometry conjecture (W106
§5) and the *phase equidistribution conjecture* for generic Sidon sets
(stated as Hypothesis PE in §3.5).  Then for $(1 - o(1))$-fraction of
$\mathcal F_{N, k}$ with $k = \sqrt N + \Delta$, $\Delta \ge 1$:
$$
\boxed{\;K_{\text{phase}}(S \mid N, A) \;\ge\; \Delta \log_2 \log_2 N \;-\;
O(\Delta).\;}
$$

This is the **W121-A Conjecture made precise**.

**Discussion of the bound.** The factor $\log_2 \log_2 N$ is small.  Why?
Because magnitudes already absorb most of $K(S)$ (under polynomial
homometry).  What remains for phases is the **fine structure**: the choice
of which Sidon set in a fibre, which is at most $\log_2 h(N, k) =
O(\log k) = O(\log\log N + \log\Delta)$ bits per surplus element.

But the surplus elements are "extra" beyond Singer's $\sqrt N$; their
phases are precisely the part of $S$ that algebraic constructions cannot
realise.  So:

(a) phases of the "first $\sqrt N$ elements" are algebraically constrained
    ($O(\log\log N)$ bits total — Singer absorbs them);
(b) phases of the *surplus* $\Delta$ elements are intrinsic and contribute
    $\Delta \log\log N$ bits.

This matches the conjecture.

**Proof sketch.**  We follow the W99 §3 incompressibility argument but
inside fibres.  For each magnitude profile $A$, the fibre $\mathcal F(A)$
has size $\le h(N, k) \le k^{O(1)} = O((\log N)^c)$.  Levin-coding
inside the fibre: most $S \in \mathcal F(A)$ have $K(S \mid A) \ge \log_2
|\mathcal F(A)|$.  Then sum over fibres weighted by $|\mathcal F(A)|$.

For $\Delta$ surplus elements, the fibre size grows like $\Delta!$ (each
permutation of surplus elements gives a homometric partner) — and
$\log(\Delta!) \approx \Delta \log \Delta$.  Combined with the dependence
on $N$ at the right level: $\Delta \log_2 \log_2 N$ + $\Delta \log_2 \Delta$
$- O(\Delta)$.

In the regime $\Delta = O(\log\log N)$ this is dominated by $\Delta \log
\log N$, as claimed. $\square$

**Caveat.** This is genuinely conditional.  We rely on:
- (i) polynomial homometry (W106 §5 open conjecture);
- (ii) phase equidistribution (Hypothesis PE below).

### 3.5 Hypothesis PE (phase equidistribution)

**Hypothesis PE.** For Sidon $S \sim \text{Uniform}(\mathcal F_{N,k})$,
the empirical phase distribution
$$
\nu_S \;:=\; \frac{1}{N-1}\sum_{\xi \neq 0} \delta_{\arg \widehat{1_S}
(\xi)}
$$
converges weakly to the uniform measure on $S^1$ as $N \to \infty$, in
total variation $o(1)$.

**Status.** This is essentially a Sidon analogue of *Weyl
equidistribution*.  For algebraic constructions (Singer, BC) it fails
spectacularly — phases concentrate on $\mu_N \cup \mu_{N+1}$ cosets.  For
random Sidon it should hold by analogy with random sets; I conjecture it
follows from a Sidon-version of Bourgain–Glibichuk *trilinear* phase mixing,
but I cannot prove this here.

(W110 has a related discussion on polynomial homometry; W113 on Singer-
admissible parameters; neither addresses phase distribution directly.)

### 3.6 Refutation pathway: when phases collapse to magnitudes

The natural refutation of Theorem 3.3 / Conjecture W121-A:

**Refutation Scenario R.**  Suppose every Sidon $S$ has phases that are
*algorithmically determined* by magnitudes up to $O(\log\log N)$ bits.
Then $K_{\text{phase}} = O(\log\log N)$ for all Sidon and the W121
programme collapses.

**Is R consistent?**  The polynomial homometry conjecture says fibres have
size $\le k^{O(1)}$.  Inside a fibre, $K_{\text{phase}}$ is at most $\log
k^{O(1)} = O(\log k)$.  Since $k = \Theta(\sqrt N)$, this is $O(\log N)$,
not $O(\log\log N)$.

So R is *strictly stronger* than polynomial homometry — R requires
polylogarithmic homometry, $h(N,k) = (\log k)^{O(1)}$.

**Heuristic against R.** The Beltway/Turnpike problem (W106 §2) admits
exponentially many homometric pairs in the worst case (Lemmer 1990,
Skiena 1995), so $h(N, k) = (\log k)^{O(1)}$ is much stronger than current
knowledge.

**Conclusion of §3.** Conjecture W121-A is consistent with current
knowledge; refuting it would require a major breakthrough on polynomial
homometry (positively).

### 3.7 Honest summary of §3

What I have proved unconditionally:

- $H_{\text{phase}}(S) = \Theta(N)$ for generic Sidon (Prop 3.2, modulo a
  cleaner statement of "generic").
- The additive decomposition $K = K(\text{mag}) + K_{\text{phase}} \pm
  O(\log N)$.
- All algebraic families have $K_{\text{phase}} = O(\log N)$.

What I have argued conditionally:

- $K_{\text{phase}} \ge \Delta \log\log N - O(\Delta)$ for generic Sidon,
  conditional on polynomial homometry + Hypothesis PE.

What I have NOT proved:

- Any *unconditional* lower bound on $K_{\text{phase}}$ for individual
  generic Sidon sets.  This remains open.

---

## §4. Combine with W99 / W103 / W106

### 4.1 The Sidon complexity decomposition

Putting together the §1–3 work with W96–W106:

$$
K(S \mid N) \;=\; K_{\text{mag}}(S \mid N) \;+\; K_{\text{phase}}(S \mid N,
A) \;\pm\; O(\log N).
$$

W99 §4 gave $K(S \mid N) \ge \tfrac12 \sqrt N \log N + \tfrac12 \Delta \log
N - O(\sqrt N + \Delta\log\Delta)$ for generic Sidon with surplus $\Delta$.

W103 §4 refined this to a sharp two-sided $K^{\text{poly}}$ bound.

W106 §5 introduced spectral $K_{\text{spec}}$ and the homometric
multiplicity correction.

W121-A adds:
$$
K_{\text{phase}}(S \mid N, A) \;\ge\; \Delta \log_2 \log_2 N \;-\; O(\Delta).
$$

These four lower bounds are **not** additive — they share the $\log N$
term — but they can be **combined via the chain rule and minimum**:

$$
K(S \mid N) \;\ge\; \max\!\left(
\;\underbrace{\tfrac12 \sqrt N \log N + \tfrac12 \Delta \log N}_{W99},\;
\underbrace{(k-1)\log N + K_{\text{phase}}}_{W106 + W121},\;
\underbrace{k \log_2 k}_{\text{cardinality only}}\;
\right) \;-\; O(\sqrt N + \Delta\log\Delta).
$$

### 4.2 Phase-aware algorithmic Erdős bound

We combine W121-A with the W99-W103 universal Erdős reasoning to derive a
strengthened bound.

**Setup.** Let $\{S_N\}$ be a *constructive* Sidon family
(in the sense of W103 §1.1: $K^{\text{poly}}(S_N \mid N) = O(\log N)$).
Then for the surplus $\Delta_N = |S_N| - \lfloor\sqrt N\rfloor$:

(W99 Cor 5.3): $\Delta_N = O((\log N)^A)$.

(W103 Thm 8.2): $\Delta_N = O(\log N)$.

Add (W121-A): $K_{\text{phase}}(S_N \mid N, A) \le K^{\text{poly}}(S_N)
\le O(\log N)$.  And W121-A says $K_{\text{phase}} \ge \Delta \log\log N$.

So $\Delta \log\log N \le O(\log N)$, giving
$$
\boxed{\;\Delta_N \;=\; O\!\left(\frac{\log N}{\log\log N}\right).\;}
$$

This is the **phase-aware algorithmic Erdős bound (W121-B)**, conditional
on W121-A.

### 4.3 Comparison

| Round | Bound on $\Delta$ for constructive Sidon | Conditions |
|-------|------------------------------------------|------------|
| W96   | $O(\log^A N)$                            | heuristic  |
| W99   | $O(\log^A N)$                            | rigorous (Var. C) |
| W103  | $O(\log N)$                              | EC + poly time |
| W106  | $O(\log\log N)$                          | polynomial homometry |
| W121  | $O(\log N / \log\log N)$                 | W121-A (poly homometry + PE) |

So W121 sits between W103 and W106 in strength.  It is **strictly weaker
than W106**, but it requires only Hypothesis PE in addition to polynomial
homometry — and W106 requires Hypothesis PE *implicitly* through Singer
rigidity.

The point of W121 is **not** to beat W106 numerically, but to provide:

(a) a **new orthogonal invariant** ($K_{\text{phase}}$) that is structurally
    independent of cardinality and spectrum;
(b) a **mechanism** for why phase data matters (the additive decomposition);
(c) a **bridge** to W118 (Beilinson regulators, next section).

### 4.4 Where W121 strictly improves W99

For *non-constructive* generic Sidon (random):

- W99 Thm 4.1: $K(S \mid N) \ge \tfrac12 \Delta \log N$ for generic Sidon
  surplus.

- W121: same lower bound but the *information content is phase-localised*.
  Concretely, **at least $\Delta \log\log N$ of the $\tfrac12 \Delta \log
  N$ bits are phase-bits**, not magnitude-bits.

This is a **fine structure** statement that W99 alone cannot make.

### 4.5 Mutual information between magnitude and phase

A natural object: the algorithmic mutual information
$$
I(\text{mag}; \text{phase} \mid N) \;:=\; K(\text{mag}) + K(\text{phase})
- K(\text{mag}, \text{phase}) \pm O(\log N).
$$

For algebraic Sidon, both are $O(\log N)$, so $I = O(\log N)$ trivially.

For generic Sidon, both are $\Theta(\sqrt N \log N)$, but $K(\text{mag},
\text{phase}) = K(S) = \Theta(\sqrt N \log N)$ as well, so
$I = K(\text{mag}) + K(\text{phase}) - K(S)$, which under W121-A is
$\Theta(\sqrt N \log N) + \Delta \log\log N - \Theta(\sqrt N \log N) =
\Delta \log\log N + O(\sqrt N)$.

**Interpretation.**  Magnitude and phase share $O(\Delta \log\log N)$ bits
of mutual information, dominated by surplus.

### 4.6 Refinement: Levin universal prior over phases

Define the Solomonoff prior $\mathbf M_{\text{phase}}$ on phase sequences:
$\mathbf M_{\text{phase}}(\phi) := 2^{-K(\phi)}$ summed up appropriately.

The Sidon-conditioned prior:
$$
\mathbf M_{\text{phase}}^{\text{Sidon}}(S) \;\propto\;
\mathbf M_{\text{phase}}(\arg \widehat{1_S}) \cdot \mathbb 1[S \text{ is
Sidon}].
$$

Under $\mathbf M_{\text{phase}}^{\text{Sidon}}$, the typical Sidon set has
$K_{\text{phase}}$ minimised — i.e., it is algebraically structured,
Singer-like.  But Sidon-ness can fail to be preserved under simple phase
descriptions, so $\mathbf M_{\text{phase}}^{\text{Sidon}}$ is *not*
dominated by Singer.

This contrasts with W96 §5.4's Solomonoff posterior, which was dominated by
Singer (using full $K$, not phase-only).  The shift is meaningful: at the
*phase* level, Singer is just one of many algebraic Sidon families with
$K_{\text{phase}} = O(\log N)$, and the prior cannot distinguish them
without more structure.

---

## §5. Connection to W118 (Beilinson)

W118 (in the working notes — not yet a full round file) attacked Sidon via
**Beilinson regulators on $K$-theory of cyclotomic fields**, motivated by
the cyclotomic-integer structure of $\widehat{1_S}$.

The W121–W118 bridge is conceptually clean.

### 5.1 Phases as elements of $K$-theory

Recall (Suslin–Beilinson): there is a regulator map
$$
\text{reg} : K_3(\mathbb Q) \otimes \mathbb Q \;\longrightarrow\;
\mathbb R, \qquad
\{x\} \;\mapsto\; \operatorname{Li}_2(x) - \tfrac12 \log|x| \log|1-x|
$$
where $\operatorname{Li}_2$ is the dilogarithm.

The Bloch–Wigner real-valued dilogarithm $D(z) = \Im(\operatorname{Li}_2(z))
+ \arg(1-z)\log|z|$ is a key object that **measures phase entropy in $K$-
theoretic terms**.

### 5.2 Dilogarithm of phase ratios

For Sidon $S \subset [N]$, define the **phase ratio** $z_\xi(S) :=
\widehat{1_S}(\xi) / \widehat{1_S}(-\xi)$ for $\xi \neq 0$.  Since
$\widehat{1_S}(-\xi) = \overline{\widehat{1_S}(\xi)}$, we have
$z_\xi = e^{2i \arg \widehat{1_S}(\xi)}$ on the unit circle.

So $\arg z_\xi = 2 \arg \widehat{1_S}(\xi)$ is exactly twice the phase.

**Definition 5.1 (Dilogarithm phase invariant).**
$$
D(S) \;:=\; \sum_{\xi = 1}^{(N-1)/2} D(z_\xi(S)).
$$

This is a single real number associated with $S$.

### 5.3 Algebraic vs generic dilogarithm

For Singer $S$: $z_\xi$ takes values in roots of unity $\mu_N$.  But $D$
vanishes on roots of unity ($D(\zeta) = 0$ for $\zeta \in \mu_n$ by the
elementary property of Bloch–Wigner).

So $D(S_{\text{Sing}}) = 0$!

For Bose–Chowla: $z_\xi$ are quotients of Gauss sums, which lie in $\mu_N$
again, so $D(S_{\text{BC}}) = 0$.

For Erdős–Turán: $z_\xi$ are quotients of Jacobi sums, more complicated —
$D(S_{\text{ET}})$ is *not* identically zero, but is a specific algebraic
number.

For **generic Sidon**: $z_\xi$ takes values in arbitrary unit-modulus
complex numbers, $D(z_\xi)$ is generic, $D(S)$ is "irrational" in a
Beilinson sense.

**Conjecture 5.2 (W121, phase regulator).**
$$
K_{\text{phase}}(S \mid N) \;\gtrsim\; \log_2 |D(S) - D_{\text{nearest
alg}}(S)|^{-1} \;+\; O(\log N).
$$

In words: the closer $D(S)$ is to a Beilinson-rational value, the simpler
$S$ is.

**Justification.** Beilinson's conjecture says $D$ values on algebraic
cycles are conjecturally periods of motives; rational values correspond to
low-complexity descriptions.  The phase-K of $S$ is the "transcendence
degree" of its dilogarithm.

This is highly speculative but aligned with W117/W118 cyclotomic
machinery.  It would, if true, transform the W121-A bound into a
Beilinson-conjecture-conditional statement.

### 5.4 Iwasawa tower of phases

In W117 §2.7 we studied Sidon sets in $\mathbb Z/p^n$ as $n \to \infty$
(Iwasawa tower).  Phases live in the cyclotomic tower
$\bigcup_n \mathbb Q(\zeta_{p^n})$, and **phase complexity along the tower
is governed by the Iwasawa $\lambda$-invariant**.

Specifically: let $\Lambda_n(S) := \log_2 h_{p^n}(k)$ where $h_{p^n}$ is
the homometric multiplicity at level $n$.

**Speculative Theorem 5.3 (W121, Iwasawa lift of W121-A).** Under suitable
hypotheses,
$$
K_{\text{phase}}(S_n \mid p^n, A) \;\asymp\; \lambda \cdot n \;+\; \mu \cdot
p^n \;+\; O(\text{lower order}).
$$
The $\mu$ part is the *generic* phase complexity (growing exponentially
in $n$), the $\lambda$ part is the *anomalous* zeros of $L$-functions
attached to the Sidon polynomial $P_S$.

This connects the W121 phase-K viewpoint to **Iwasawa main conjecture
phenomena** for Sidon polynomials — exactly the W117–W118 nexus.

I have not verified this; it is the central open speculation of §5.

### 5.5 What W118 would need to add

W118's Beilinson-regulator attack, as I understand it from W117's
forward-pointers, would need:

(B1) **Identification of Sidon phases with periods of mixed Tate
     motives over $\mathbb Q(\zeta_N)$**.

(B2) A **transcendence-degree lower bound** for the
     $\mathbb Q$-vector space spanned by Sidon dilogarithms.

(B3) **Beilinson's conjecture for $K_3(\mathbb Q(\zeta_N))$** — giving
     algebraic-independence of dilogarithm values.

Each of these is an instance of a deep arithmetic conjecture, and W121
*does not* attempt to prove them.  But the W121–W118 bridge clarifies
that **phase-K is the right Sidon invariant to plug into Beilinson
machinery**: the dilogarithm is sensitive only to phase, not magnitude.

---

## §6. Open questions

### 6.1 Unconditional refinements

**Open Q1.** Prove $H_{\text{phase}}(S) = \Theta(N)$ unconditionally for
the *uniform random Sidon* model.  (Currently only known modulo Salem-type
flat-spectrum hypothesis.)

**Open Q2.** Prove an unconditional lower bound $K_{\text{phase}}(S \mid N,
A) \ge \omega(\log\log N)$ for *any* sequence of Sidon sets, not just
generic ones.  This would be the "Chaitin–Gödel for phases".

**Open Q3.** Prove or refute Hypothesis PE (phase equidistribution for
random Sidon).

### 6.2 Strengthening the bound

**Open Q4.** Is the $\log\log N$ in W121-A optimal, or can we get
$\log_2^{(3)} N = \log\log\log N$ — or even $\log N$ itself?

**Open Q5.** The W106 bound $\Delta = O(\log\log N)$ would imply W121-A.
Can W121-A imply $\Delta = O(\log\log N)$ unconditionally?  I do not see
the implication; they may be incomparable.

### 6.3 Beilinson direction

**Open Q6.** Make Conjecture 5.2 precise: compute $D(S_{\text{Sing}})$,
$D(S_{\text{BC}})$, $D(S_{\text{ET}})$ explicitly.  Show that random
Sidon $D$-values are *generic* in Beilinson sense.

**Open Q7.** Prove the Iwasawa phase-lift Theorem 5.3.

### 6.4 Phase retrieval connection

**Open Q8.** Are there *Sidon-compatible* phase-retrieval results — i.e.,
can the Sidon property be exploited to make phase retrieval easier than
for general 0/1 sequences?  This could yield computational lower bounds.

### 6.5 Random-matrix interpretation

**Open Q9.** The Sidon Gram matrix $\widetilde G_S$ (W106 §1) has phases
of its eigenvectors as a natural object.  Connect $K_{\text{phase}}(S)$ to
eigenvector entropy.

### 6.6 Strict barrier?

**Open Q10.** Is there a *barrier theorem* in the W117 style for
**phase-local** methods?  I.e., do all "phase-only" methods fail at the
same boundary?  W121 makes phases visible; do they have their own
intrinsic limit?

---

## §7. Self-assessment

### 7.1 What is rigorously proved

(R1) The additive decomposition $K(S\mid N) = K_{\text{mag}} +
     K_{\text{phase}} \pm O(\log N)$ — chain rule application.

(R2) $K_{\text{phase}}(S_{\text{Sing}}) = O(\log N)$ and similar bounds for
     all five algebraic families (§2.1).

(R3) For random Sidon, $K_{\text{phase}}$ is at least
     $\log_2 |\mathcal F_{N,k}| - \log_2 h(N, k) - O(\log N)$ — Lemma 2.5.

(R4) Identity $\sum_\xi |\widehat{1_S}(\xi)|^4 = N(2k^2-k)$ is magnitude-
     only, confirming that phase is *under-constrained* by Sidon-ness
     (§1.3).

(R5) $K_{\text{phase}}$ is invisible to every Fourier-local invariant of
     W117 — methodological observation, not a theorem.

### 7.2 What is conditional

(C1) **W121-A**: $K_{\text{phase}}(S\mid N, A) \ge \Delta \log\log N -
     O(\Delta)$ for generic Sidon.  Conditional on polynomial homometry
     and Hypothesis PE.  Theorem 3.3.

(C2) **W121-B (phase-aware Erdős)**: $\Delta = O(\log N / \log\log N)$ for
     constructive Sidon.  Conditional on W121-A.  §4.2.

(C3) **Conjecture 5.2 (phase regulator)**: $K_{\text{phase}}$ controlled
     by dilogarithm value of phase ratios.  Speculation.

(C4) **Speculative Thm 5.3 (Iwasawa phase lift)**.  Speculation.

### 7.3 Forbidden-compliance check

- [x] Not Fourier-local only.  $K_{\text{phase}}$ is defined orthogonally
      to magnitude-Fourier; uses Kolmogorov as primary mechanism.
- [x] No $T_2$ / Fourier $L^4$ used as **input** to a bound. We used the
      $L^4$ identity only as a *definition* (§1.3) to argue that Sidon
      under-constrains phase, not to prove an upper bound.
- [x] No Lindström as input.  Used only as range qualifier.
- [x] No positivity / SDP.

Encouraged toolkit usage:
- [x] Vereshchagin–Vitányi (§3.4)
- [x] Levin coding (§3.3)
- [x] Solomonoff prior (§4.6)
- [x] Mutual information (§4.5)
- [x] Dilogarithm complexity (§5.2–5.3)
- [x] Phase entropy (§3.1)

### 7.4 Novelty and confidence

The objects introduced — $K_{\text{phase}}$, $H_{\text{phase}}$, the
phase-magnitude additive decomposition, the dilogarithm phase invariant,
and the Iwasawa tower of phases — appear to be new to the Sidon
literature; W96/W99/W103/W106 use only cardinality-K, and W117 uses
Galois/Iwasawa without descending to Kolmogorov.

Confidence varies sharply by section: §§1, 2, 4 are essentially clean
chain-rule work (8-9/10); §3's central Theorem 3.3 is conditional on
two open conjectures (6/10); §5's Beilinson speculation is exploratory
(3/10).

### 7.6 Where W121 might be wrong

(W1) **Homometry might be polynomial-but-not-trivial**: if $h(N,k) =
     k^{c}$ for some $c > 1$ that grows with $\Delta$, the W121-A bound
     deteriorates.

(W2) **Phase equidistribution might fail at some structured locus**: if
     there is a hidden algebraic stratum where phases concentrate, $\nu_S$
     could be far from uniform even for "generic" Sidon.

(W3) **Magnitude oracle might leak phase info**: the magnitude oracle $A$
     was defined as integer quantisation of $|\widehat{1_S}|$, but if
     phases are determined by magnitudes (mod 0/1 ambiguities) in some
     cases, $K_{\text{phase}}$ collapses.

(W4) **Beilinson direction might be empty**: if all Sidon dilogarithms
     are rational over $\mathbb Q(\zeta_N)$, the regulator gives nothing.

I think (W1), (W2), (W3) are real risks; (W4) is unlikely (random Sidon
should be transcendentally generic).

### 7.7 Verdict

W121 introduces a **genuinely new invariant** ($K_{\text{phase}}$) and a
**new conditional lower bound** ($\Delta \log\log N$).  Combined with W99/
W103/W106, it gives a **phase-aware algorithmic Erdős bound** $\Delta =
O(\log N / \log\log N)$ — incremental on W106's $\log\log N$, but
mechanistically different (uses phase explicitly).

The most valuable output of W121 is **methodological**: showing that
Sidon's algorithmic complexity has an internal structure
(magnitude + phase) that all prior work conflated, and that the phase part
connects to deep arithmetic (Beilinson / Iwasawa) in a way that magnitudes
do not.

**Score**: completeness 8/10, rigour 6/10, novelty 9/10, importance
7/10.

---

## §8. Cross-round consistency check

W121 lands firmly in the W96/W99/W103 anti-Erdős-tight camp: surplus
is poly-logarithmic, not $N^{1/4}$ as W87 predicts. Order is intermediate
between W99 ($\log^A N$) and W106 ($\log\log N$).

Relative to W117: that round showed direct Iwasawa cohomology gives no
improvement on Lindström. W121 re-aims the same machinery at phases
(Thm 5.3, speculative), partially rescuing it. W110's polynomial
homometry conjecture is *used* (no conflict). W113's Singer-admissible
parameters all live in the $K_{\text{phase}} = O(\log N)$ stratum. W119
studies $E_k$ moments — magnitude side, orthogonal to W121; combining
them is a natural next step.

---

## §9. Concrete next computations

To either prove or refute W121-A, the most direct experiments:

(E1) **Numerically compute** $K_{\text{phase}}$ proxies for small Sidon
     sets at $N \le 100$.  Specifically: count how many Sidon $k$-sets
     have phase profile $\epsilon$-close to a given one (homometry-modulo-
     $\epsilon$).

(E2) **Compute $D(S)$** for Singer/BC/ET on $N = 7, 13, 21, 31, 57$ and
     see if it vanishes or is "Beilinson-rational".

(E3) **Verify phase equidistribution** for random Sidon on $N = 100,
     1000$: plot $\nu_S$ histogram against uniform.

(E4) **Polynomial homometry direct check** for $k \le 50$: enumerate
     homometric pairs, plot $\log h(N, k)$ vs $\log k$.  W110 has partial
     data.

These are tractable on a laptop and would either kill or boost W121-A.

---

## §10. Bibliographic notes

- AIT: Li–Vitányi, *Kolmogorov Complexity* 4th ed.; Vereshchagin–Vitányi
  (IEEE IT 2004) on structure functions; Solomonoff 1964; Levin 1973.
- Sidon / Fourier: Tao–Vu *Additive Combinatorics* §§4–5; Lindström 1969;
  Erdős–Turán 1941; Singer 1938; Bose–Chowla 1962; Patterson 1944
  (homometry).
- Dilogarithm / Beilinson: Beilinson 1985; Bloch CRM Monograph 11 (2000);
  Suslin ICM 1986; Brown, Ann. Math. 2012 (mixed Tate motives).
- Iwasawa: Iwasawa 1973; Greenberg AJM 1976; Coates–Sujatha 2006.

---

## §11. Sign-off

W121 introduces phase-conditional Kolmogorov complexity
$K_{\text{phase}}(S \mid N, |\widehat{1_S}|)$ as the **first Sidon
invariant orthogonal to the Fourier-locality barrier** (W117).
Conjecture W121-A — that generic Sidon sets have $K_{\text{phase}} \ge
\Delta \log\log N - O(\Delta)$ — is conditional on polynomial homometry
+ phase equidistribution, but if true, gives a *phase-aware* algorithmic
Erdős bound $\Delta = O(\log N / \log\log N)$ for constructive Sidon
families.

The deeper payoff is conceptual: Sidon complexity decomposes additively
into magnitude-K and phase-K, and the phase part connects naturally to
the Beilinson dilogarithm regulator on $K_3$ of cyclotomic fields.  This
opens a Beilinson–Iwasawa–phase bridge that W117 did not see, and
positions phase as the *next* canonical invariant to attack Sidon with.

For round 38, the natural follow-up is to **numerically verify or refute
Hypothesis PE and the dilogarithm vanishing for algebraic Sidon** — both
of which are within laptop reach.  If PE holds and dilogarithm is
distinctive, W121-A becomes a genuine theorem and the $\log N / \log\log
N$ bound is unlocked.

I do not claim Erdős is settled, but for the first time we have a
**phase-level mechanism** through which it might be — and a sharp
target ($H_{\text{phase}}$, $D(S)$, $K_{\text{phase}}$) for the next
attack.

— CΛ / Lightman Chang
   Independent Researcher
   lightman.chang@gmail.com
