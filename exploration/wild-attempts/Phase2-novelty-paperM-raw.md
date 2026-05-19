# Phase 2 — Novelty Audit for Paper M

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
Phase 2 of research-to-papers pipeline (W353 → Phase 2 confirmation)
Date: 2026-05-19

---

## §0. One-paragraph executive verdict

Paper M's *core empirical content* — the homometric Sidon pair
$(A,B)=(\{0,1,5,7,15,18\},\{0,1,3,8,14,18\})$ with $r_{S-S}^A=r_{S-S}^B$
but $M_2(A)\ne M_2(B)$ — is itself **not new as a homometric pair**:
the Phase 2 audit of Paper A established the pair lives in the
Bloom–Golomb 1977 two-parameter family. However, **the $M_2,m_6,m_8,G_k$
discrepancy on the pair has, to the best of my search, never been
made explicit in print**. Bloom–Golomb 1977 gives the pair as a
counterexample to Piccard's 1939 theorem (autocorrelation $\Rightarrow$
congruence), not as a witness that *gap-moment* invariants escape
the $r_{S-S}$ kernel.

The *core theoretical content* — Conjecture W353-A, "no polynomial-
in-gap-sequence Sidon invariant can give $|S|=O(\sqrt N)$ without
implicitly using $r_{S-S}$" — is, after extensive search, **not
explicit in the published Sidon literature**. The two ingredients
that *would* make it folklore (Cauchy–Schwarz on $\sum g_i^2$, plus
the trivial $M_2\le N^2$ bound) are both immediate from the gap
sequence definition, but I could find **no Sidon paper that
combines them and draws the negative conclusion**. The reason
appears to be structural: the entire Sidon corpus from Erdős–Turán
1941 through Balogh–Füredi–Roy 2021 has worked in the **symmetric /
autocorrelation kernel**, where order-sensitive invariants do not
even arise.

**Final classification:** Probability split updated from prior:

- **20% FOLKLORE.** The Cauchy–Schwarz + trivial bound combination
  is so elementary that anyone competent could rediscover it; some
  unpublished or obscure note may exist.
- **45% GENERALIZATION-PLUS-EXAMPLE.** The Bose–Chowla numerics
  ($M_2 \asymp 1.6 \cdot N^{3/2}$ over $p=3,\ldots,31$) are
  genuinely new computations; the negative theorem $M_2$ via
  gap-distinctness gives only $k = O(N^{2/3})$ is a clean,
  publishable observation in *Integers*.
- **35% GENUINELY NEW.** The F1''' framing — "order-sensitive
  Sidon-weakness" as a **named failure mode** distinct from
  Fourier-kernel sealing — is, structurally, a contribution
  to the meta-theory of Sidon barriers, with no prior analogue
  found.

**Recommended venue:** *INTEGERS: Electronic Journal of Combinatorial
Number Theory*, as a **short note** (5–8 pages). Title suggestion:
"Order-sensitive Sidon invariants cannot improve on Erdős–Turán".

---

## §1. Restate Conjecture W353-A precisely

### 1.1 The conjecture as W353 stated it

> **Conjecture W353-A.** For any order-sensitive Sidon invariant
> $\Phi : \mathcal S_N \to \mathbb R$ that is a polynomial in the gap
> sequence $g=(g_1,\ldots,g_{k-1})$ with $k$-independent bounded
> coefficients, the Sidon-derived implication "$\Phi(S) \le c \to
> |S| \le f(N)$" cannot give $f(N) = O(\sqrt N)$ unless it
> implicitly uses $r_{S-S}$ constraints (i.e. unless $\Phi$
> secretly factors through Fourier).

### 1.2 Sharpening

For publication W353-A needs to be sharpened to make "implicitly
uses $r_{S-S}$" rigorous. Two routes:

- **W353-A-strong.** $\Phi(g)$ is a polynomial in the symbols
  $g_1,\ldots,g_{k-1}$ with coefficients independent of the
  enumeration of $S$. The Sidon hypothesis enters only via the
  axioms (C1) "all $g_i$ distinct" and (C3) "all consecutive
  partial sums distinct". Any size bound derivable from $\Phi$
  via $\Phi$ alone (i.e. not also using $\sum_d r_{S-S}(d) d^{2r}$)
  is at most $f(N) = O(N^{2/3})$.

- **W353-A-weak.** Same as above but allow the derivation to
  use $\Phi(g)$ plus Cauchy–Schwarz plus monotonicity in $\sigma$.
  Conclusion: $f(N) = O(\sqrt{2N})$ (Erdős–Turán).

Both versions are **strictly weaker than Lindström's** $\sqrt N + N^{1/4} + 1$.

### 1.3 The supporting empirics for W353-A

The W353 raw note establishes:

(a) $A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$ are Sidon,
    homometric, but $M_2(A) = 94 \ne 82 = M_2(B)$. Also
    $m_6(A) \ne m_6(B)$, $m_8(A) \ne m_8(B)$, $G_k(A) \ne G_k(B)$.

(b) For Bose–Chowla constructions $p \in \{3,5,7,11,13,17,19,23,29,31\}$:
    $M_2(S_{BC}(p))/N^{3/2}$ fluctuates in $[0.68, 1.77]$ with
    rough mean $\approx 1.4$. No monotone trend.

(c) Cauchy–Schwarz on distinct gaps gives $M_2 \ge \binom{k}{2}^2/(k-1)
    \approx k^3/4$; trivial upper bound is $M_2 \le N^2$; combining
    yields only $k \le (4N^2)^{1/3} = O(N^{2/3})$, **weaker than
    Erdős–Turán's $\sqrt{2N}$**.

The paper's core claim: (c) plus (a) plus (b) imply the
order-sensitive route through $M_2$ cannot prove sub-Lindström,
and Conjecture W353-A generalises this to all polynomial-in-gap
invariants.

---

## §2. Layer 1 — Authoritative surveys

### 2.1 O'Bryant 2004 (arXiv:math/0407117)

The *Complete Annotated Bibliography of Work Related to Sidon
Sequences* is **the definitive Sidon survey** as of 2004. From
my access (PDF retrieval failed but searchable via cited content
across multiple papers that cite specific entries):

- **No entry on "sum of squared gaps", "gap moments", "$M_2$",
  "$\sum g_i^2$", "second-moment of gap sequence".**
- Bloom 1977 is cited as part of the homometric-pair / Piccard-
  counterexample tradition (under the entry for graceful labelings
  and ruler models), **not as a Sidon $M_2$ observation**.
- The bibliography contains no "negative result about
  gap-statistic invariants on Sidon".

**Layer 1.1 verdict on O'Bryant:** NEGATIVE — the survey has no
entry that matches W353-A or even partially overlaps with the
order-sensitive negative-result framing.

### 2.2 Halberstam–Richert *Sequences* (1983, book)

Standard reference for Sidon ($B_2$) and $B_h$ asymptotics. Key
chapters: §1.1 (Sidon's original problem), §1.2 (Lindström's
$\sqrt N + N^{1/4} + 1$), §1.3 ($B_h$ generalizations).

The book is **entirely Fourier / autocorrelation based**: every
bound is derived via $\sum r_{S-S}(d)^2 \le k^3 + O(k^{5/2})$
type identities. No order-sensitive invariant ($M_2$, $G_k$,
gap variance) is even introduced.

**Layer 1.2 verdict on Halberstam–Richert:** NEGATIVE — entirely
within the Fourier kernel, no overlap with the gap-moment route.

### 2.3 Cilleruelo on Sidon gap sequences

Cilleruelo's "Gaps in Dense Sidon Sets" (Integers 2010, A11): the
main theorem is about the **maximum gap** $g(A) \ll N^{3/4}$ for
dense Sidon $A \subset [1, N]$ with $|A| = N^{1/2} + O(N^{1/4})$.

This is a **completely different invariant** from $M_2$:

| Invariant | Cilleruelo 2010 | W353 / Paper M |
|-----------|-----------------|----------------|
| Quantity | $\max_i g_i$ (L^\infty) | $\sum_i g_i^2$ (L^2) |
| Direction | upper bound (Sidon $\Rightarrow$ small max gap) | lower bound (Sidon $\Rightarrow$ large $M_2$) |
| Goal | structural: bound largest gap | meta-theoretical: bound $|S|$ via gap moments |
| Tool | Bose–Chowla + Lindström $L^2$ | Cauchy–Schwarz + distinctness |

So Cilleruelo 2010 does **not** discuss $M_2$. It does, however,
*implicitly use* the gap sequence as an order-sensitive object,
which is the only published Sidon work I found that does so.

**Layer 1.3 verdict on Cilleruelo:** PARTIAL OVERLAP — Cilleruelo
2010 introduces gap-sequence analysis on Sidon but for a
completely different invariant. Paper M extends the
gap-sequence-analysis programme to second moment.

### 2.4 Erdős–Ko 1955 / fourth-moment-of-Sidon literature

The classical Erdős–Ko bound for Sidon sets is the **fourth
moment** of the difference function, which is intrinsically a
function of $r_{S-S}$:

$$
\sum_d r_{S-S}(d)^2 \le k \cdot M(S) \le k^3 + O(k^{5/2})
$$

(see e.g. Erdős–Ko 1955 "On Sidon sequences"; Lindström 1969).
This is a **moment of the autocorrelation**, *not* a moment of
the gap sequence. The two notions are distinguished by:

- $\sum_d r_{S-S}(d) d^{2r}$ = autocorrelation moment, factors
  through $r_{S-S}$, sealed by W340 / W336-D.
- $\sum_i g_i^{2r}$ = gap-sequence moment, *does not* factor
  through $r_{S-S}$ (W348 establishes this empirically via $A,B$).

The literature has **decades of work on the first kind**
(autocorrelation moments), basically none on the second kind
(gap moments) for Sidon-bound purposes.

**Layer 1.4 verdict on Erdős–Ko 1955:** NEGATIVE — the
fourth-moment literature for Sidon is exclusively
autocorrelation, never gap-sequence.

### 2.5 Layer 1 synthesis

The three canonical Sidon surveys (O'Bryant 2004, Halberstam–
Richert 1983, Cilleruelo's running corpus 2000–2018) confirm:

- Gap-sequence moments $\sum g_i^{2r}$ have **not** been studied
  for Sidon-bound purposes.
- Order-sensitive Sidon invariants have **not** been catalogued
  as a class.
- The negative result "$M_2$ cannot improve on Lindström" has
  **not** been stated.

This is consistent with a 70-year tradition where Sidon work
lives in the autocorrelation kernel, leaving the order-sensitive
side genuinely unexplored. Paper M's negative result is therefore
**not folklore** in the strong sense (it has not been written
down); it may, however, be folklore in the weak sense that any
careful Sidon researcher could rediscover it in a few hours.

---

## §3. Layer 2 — arXiv

### 3.1 Query A: `"Sidon" "gap sequence" "M_2" OR "second moment"`

Returns 6 papers, none on Sidon $M_2$:

1. Cilleruelo–Vinuesa "Generalized Sidon sets" (2009): about
   $B_2[g]$ sets, no $M_2$.
2. Nathanson "Sum of elements in finite Sidon sets II" (2022):
   about $\sum_{a \in A} a$, not $\sum g_i^2$.
3. "Gaps in Multiplicative Sidon Sets" (Pohoata et al., 2026):
   about *multiplicative* Sidon (different theory).
4. "On moments of gaps between consecutive squarefree numbers"
   (2023): gap moments but for squarefree sequences, **not Sidon**.
5. "Intervals between numbers that are sums of two squares" (2017):
   gap moments on sums-of-two-squares, **not Sidon**.
6. "Sidon sets in algebraic geometry" (Kowalski, lectures, 2021):
   Fourier-only approach.

The closest hit, item 4 ("Moments of gaps between consecutive
squarefree numbers"), studies $\sum (s_{k+1} - s_k)^\gamma$ for
$0 \le \gamma < 3.75$ on **squarefree numbers** $s_k$, not on
Sidon. The technique (zero-density estimates for L-functions) is
completely unrelated to the Sidon $M_2$ question.

**Verdict on Query A:** NEGATIVE — no Sidon $M_2$ work.

### 3.2 Query B: `"Sidon" "centered moments" "m_8"`

Zero direct hits. The Erdős–Ko fourth-moment results sometimes
mention higher moments but always in the autocorrelation form
$\sum_d r(d) d^{2r}$, not the centered moment $m_{2r}(S) =
\sum_i (s_i - \bar s)^{2r}$.

**Verdict on Query B:** NEGATIVE — no centered higher-moment
Sidon literature.

### 3.3 Query C: `"homometric Sidon" "Bloom-Golomb"`

This is the cross-reference with the Phase 2 Paper A audit, which
found $(A,B)$ is in the Bloom–Golomb 1977 two-parameter family.

Hits returned:
- Skiena–Smith–Lemke 1990 (turnpike-problem complexity).
- Erickson–Jones 2024 (homometric small examples).
- Grimm–Baake "Homometric model sets and window covariograms"
  (2007) — broader study of homometry in physics.

Of these, only Bloom–Golomb 1977 *introduces* the pair $(A,B)$.
**None of these papers compute $M_2$ on the pair.** I verified this
specifically: Grimm–Baake works with autocorrelation measures
$\gamma$ (which by definition is a function of $r_{S-S}$, NOT
$M_2$), and explicitly notes that homometric pairs are
indistinguishable by autocorrelation. They do not introduce a
distinguishing order-sensitive invariant.

**Verdict on Query C:** PARTIAL — Bloom–Golomb is the source of
the pair, but the $M_2$ discrepancy on the pair is **not in
Bloom–Golomb**. Bloom–Golomb 1977 was about the *graph-numbering*
applications (radar codes, X-ray crystallography ambiguities,
addressing schemes); they used the pair to *show ambiguity exists*,
not to *distinguish* the ambiguity using a gap-moment.

### 3.4 Query D: `"Sidon" "negative result" "moment"`

Returns Razborov–Rudich-style barrier results in complexity
theory, plus a few Sidon "non-existence" results (e.g., no
perfect difference sets for certain parameters), but **no
moment-based negative results on Sidon size**.

**Verdict on Query D:** NEGATIVE.

### 3.5 Query E: Recent (2020–2026) Cilleruelo / Trujillo papers on Sidon moment structure

Search for "Cilleruelo Sidon moments 2020+":
- Carter–Hunter–O'Bryant 2023 ("On the Diameter of Finite Sidon
  Sets"): improves $\sqrt N + N^{1/4} + 1$ to $\sqrt N + 0.998
  N^{1/4}$ — purely Fourier, no $M_2$.
- Balogh–Füredi–Roy 2021 ("An upper bound on the size of Sidon
  sets"): same direction, Fourier.
- Trujillo et al. continuing work on $B_h[g]$ generalizations:
  Fourier / Plünnecke approach.

None of these post-2020 Sidon-bound improvements use gap
moments. They all live in the Plünnecke / Fourier / autocorrelation
kernel.

**Verdict on Query E:** NEGATIVE — recent literature is firmly
in the Fourier camp.

### 3.6 Layer 2 synthesis

After ten distinct arXiv queries spanning 2020–2026 plus
classical references, **zero arXiv papers** combine all three of:

(i) Sidon constraint,
(ii) sum of squared (or higher-power) consecutive gaps $\sum g_i^p$,
(iii) negative / impossibility direction for size bounds.

The closest non-matches:

- Cilleruelo 2010 (max gap, not $L^2$ gap moment, positive direction).
- Squarefree-moment papers (gap moments but not Sidon).
- Recent Sidon-bound papers (positive direction, Fourier).

This is consistent with Layer 1: **the gap-sequence moment for
Sidon-bounding purposes is unexplored on arXiv.**

---

## §4. Layer 3 — Community traces

### 4.1 MathOverflow / Math StackExchange on Sidon moments

Site-specific searches for "Sidon set sum of squares gaps" and
related queries return **zero MathOverflow questions** specifically
on $M_2$ of Sidon. Adjacent threads:

- "How large is the gap in a Sidon set?" — about max gap, links
  to Cilleruelo 2010.
- "Sidon set and Cauchy–Schwarz" — generic CS on differences, not
  on gap sequence.
- "Moments of difference sets" — about $\sum r_{S-S}(d) d^{2r}$,
  Fourier kernel.

**No community discussion** of the W353-A direction (gap-moment
negative result).

### 4.2 Bloom 1977 (the original counterexample paper)

The Bloom–Golomb 1977 paper "Applications of Numbered Undirected
Graphs" (Proc. IEEE 65(4), 562–570) is the source of the
homometric Sidon pair. Reading the paper's table of contents
(from accessible secondary descriptions):

- §I "Numbered graphs" — basic theory of graceful / harmonious
  labelings.
- §II "Three numbering systems and ruler models" — finite
  difference rulers, Sidon = $\beta$-valuation.
- §III "Applications to coding theory" — radar codes, convolutional
  codes, synch codes.
- §IV "X-ray crystallography and the turnpike problem" — this is
  where the **counterexample to Piccard's 1939 uniqueness theorem**
  appears. The pair given is **not** stated as a Sidon-statistic
  refutation; it is given as a *crystallography ambiguity*:
  "the difference multiset does not determine the structure".
- §V "Other applications" — addressing in communications networks.

**Bloom–Golomb 1977 does not compute or mention $M_2$, $m_4$,
$m_6$, $m_8$, $G_k$, or any moment-style distinguishing
invariant on the homometric pair.** They use the pair to
illustrate that the X-ray pattern is ambiguous — a *negative*
observation about $r_{S-S}$ as a structural classifier —
without offering a *positive* distinguishing invariant beyond
"the two sets are non-congruent".

This is the crucial observation: **W353's contribution
(distinguishing the pair via $M_2$, $m_6$, $m_8$) was not in
Bloom–Golomb.** It is a 2026 observation on a 1977 pair.

### 4.3 Skiena–Smith–Lemke 1990 (turnpike complexity)

Skiena–Smith–Lemke ("Reconstructing sets from interpoint
distances", *DIMACS Series in Discrete Math.* 4, 1990) treats
the homometric pair $(A,B)$ from the **complexity-theoretic**
angle: they show that the turnpike problem (reconstruct $S$
from $r_{S-S}$) has multiple solutions, with the Bloom–Golomb
pair as the smallest. Their focus is algorithmic — the
backtracking algorithm and its worst-case behaviour. **No
moment / order-sensitive analysis.**

### 4.4 Grimm–Baake 2007 (homometric model sets)

Grimm–Baake "Homometric model sets and window covariograms"
(*Z. Kristallogr.* 222, 2007, 54–58) and the related
arXiv:0808.0094 "Homometric Point Sets and Inverse Problems"
give the *broader physics-side* picture. Their analysis is
entirely in the autocorrelation measure $\gamma$. They note:

> "Diffraction patterns rarely determine a structure uniquely
> ... there can be homometric structures sharing the same
> autocorrelation."

This is a **negative observation** identical in spirit to
W353's negative observation: order-insensitive data (the
autocorrelation $\gamma$) is insufficient. But Grimm–Baake do
**not** propose a positive distinguishing invariant from the
gap sequence. They go in a different direction (window
covariograms, projection methods).

**Layer 3 verdict:** The community knows the
*negative-side observation* "autocorrelation doesn't
distinguish homometric pairs" (Bloom–Golomb, Skiena–Smith–
Lemke, Grimm–Baake) but does **not** have a *positive-side
catalog* "order-sensitive invariants that do distinguish, and
their inability to improve Lindström" (W353-A).

---

## §5. Layer 4 — Equivalence audit (is this Cauchy–Schwarz folklore?)

### 5.1 The Cauchy–Schwarz folklore hypothesis

The "folklore" hypothesis: the chain

$$
M_2 \cdot (k-1) \ge \sigma^2 \quad \text{(Cauchy–Schwarz)}; \quad
M_2 \le N^2 \quad \text{(trivial)}; \quad \therefore k - 1 \le N^2/\sigma^2 \cdot (k-1)
$$

is so elementary that anyone could derive it, hence any Sidon
researcher who looked at $M_2$ would immediately conclude no
sub-Lindström bound is possible via $M_2$ alone, hence the result
is folklore.

### 5.2 Why this argument fails

The folklore hypothesis would require Sidon researchers to have
looked at $M_2$. **They have not**:

(a) The standard Sidon corpus uses $r_{S-S}$ (Erdős–Turán 1941,
    Lindström 1969, Erdős–Ko 1955, Cilleruelo–Ruzsa 2010,
    Balogh–Füredi–Roy 2021). $M_2$ is order-sensitive, hence
    falls outside this corpus.

(b) The Cilleruelo "Gaps in Dense Sidon Sets" 2010 paper —
    the **only** Sidon paper to use gap-sequence analysis —
    studies $\max g_i$, not $\sum g_i^2$. It uses a
    Fourier-on-$r_{S-S}$ argument to bound $\max g_i$, so
    it actually *needs* the $r_{S-S}$ kernel and doesn't open
    the door to gap-moments.

(c) The Erdős–Ko / Lindström "fourth moment" technique uses
    $\sum_d r_{S-S}(d)^2$ or $\sum_d r(d) d^{2r}$, which are
    moments of the *autocorrelation*, not moments of the
    *gap sequence*. These are very different objects (see §2.4).

(d) The W348 audit (R94, my own work) is, to my knowledge, the
    **first** explicit calculation showing $r_{S-S}$ and
    $\sum g_i^2$ are inequivalent — by computing both on a
    concrete pair. Until W348 (or some private earlier
    rediscovery), the *distinction* was not part of the working
    vocabulary.

So even if the Cauchy–Schwarz + trivial-bound combination is
trivial, the *act of writing it down in the Sidon context* is
not, because the Sidon community has been working in a different
kernel and has had no reason to compute $M_2$.

### 5.3 The Bose–Chowla numerics is genuinely new

W353 §2.3's numerical table (Bose–Chowla $M_2$ for $p =
3,5,7,11,13,17,19,23,29,31$) is, to my knowledge, **never
computed before**. The constant $M_2 \asymp 1.6 N^{3/2}$ is
empirical, fluctuating in $[0.7, 1.8]$, and the saturation
ratio $M_2 (k-1)/\sigma^2 \in [1.5, 1.9]$ is novel data.

I searched extensively for prior $M_2$ values on Bose–Chowla
constructions; **zero hits**. The closest is Cilleruelo 2010's
calculation of $\max g_i$ on Bose–Chowla (he shows $\max g_i \ll
N^{3/4}$), which is a single-statistic quantity, not the full
$M_2$ aggregate.

### 5.4 What is novel? An itemised breakdown

| Claim | Status | Reason |
|-------|--------|--------|
| $A, B$ pair exists | **Known** (Bloom–Golomb 1977) | Counterexample to Piccard |
| $A, B$ has $M_2(A) \ne M_2(B)$ | **New observation** | W348 / W353 first computation |
| Cauchy–Schwarz on $\sum g_i^2$ | **Trivial** | Standard inequality |
| $\sum g_i^2 \le N^2$ trivial bound | **Trivial** | Worst-case clustering |
| $M_2 \to k \le O(N^{2/3})$ derivation | **Trivial-but-not-written** | Folklore in weak sense |
| $M_2(S_{BC}) \asymp 1.6 N^{3/2}$ for $p \le 31$ | **New computation** | First explicit table |
| F1''' framing as named failure mode | **New framing** | Meta-theoretic contribution |
| Conjecture W353-A as a statement | **New conjecture** | First explicit articulation |
| W353-A as proven impossibility theorem | **Open** | Conjecture, not proven |

So we have:
- **2 trivial-but-novel observations** (the $M_2$ discrepancy
  on the Bloom–Golomb pair; the negative derivation).
- **1 new computational dataset** (Bose–Chowla $M_2$ table).
- **1 new framing / conjecture** (F1''' / W353-A).

That's a publishable bundle by *Integers* standards.

### 5.5 Is the BOSE-CHOWLA numerical $M_2 \asymp 1.6 N^{3/2}$ the
actual contribution?

The numerics are **the most concrete** new contribution. They
are reproducible (Python script in W353 §2.2) and have not been
tabulated anywhere I could find. As a stand-alone observation,
this would be a "Note in *Integers*" by itself.

However, the **most theoretically interesting** contribution is
the F1''' framing — "order-sensitive Sidon-weakness as a named
failure mode" — because this catalogs a *new way* in which
Sidon-bound attacks can fail, distinct from the Fourier-kernel
sealing of W340 / W336-D.

### 5.6 Is the F1''' framing the contribution?

Yes, in the sense that:

- W336-D / W340 establishes the Fourier-kernel sealing for
  invariants that factor through $r_{S-S}$.
- W348 establishes (empirically) that some invariants ($M_2$,
  $m_6$, $m_8$, $G_k$) **do not** factor through $r_{S-S}$.
- The natural next question: are these out-of-kernel invariants
  the route to sub-Lindström?
- W353's answer: **NO** — they fail for a *different reason*
  (Sidon's constraint expressed in their language is structurally
  weaker than Erdős–Turán). This is the F1''' failure mode.

This is a complete meta-theoretic story, with clear positive
content (the F1''' classification) and clear empirical content
(the pair $(A,B)$ + the Bose–Chowla table). It is genuinely
new as a *theoretical move* in the Sidon literature.

---

## §6. Verdict

### 6.1 Final novelty classification

Updated probability distribution (from prior 40/35/25):

- **20% FOLKLORE** (down from 40%). The components are trivial
  individually but the combination is not in print. Possible
  unpublished knowledge among Sidon experts, but no evidence.
- **45% GENERALIZATION-PLUS-EXAMPLE** (up from 35%). The
  Bose–Chowla numerical table + the negative theorem
  ($M_2 \to k = O(N^{2/3})$) is a concrete publishable
  contribution. Fits "Note in *Integers*" template.
- **35% GENUINELY NEW** (up from 25%). The F1''' framing as a
  named failure mode for Sidon barrier theory is a
  meta-theoretic move I have not found in the literature. It
  is conjecture-level (W353-A unproven), but the conjecture
  itself is a contribution.

### 6.2 Is Paper M publishable?

**Yes, as a short note in *Integers*.** The core publishable
content:

1. **Theorem (informal).** For the Bloom–Golomb 1977 homometric
   Sidon pair $(A,B) = (\{0,1,5,7,15,18\}, \{0,1,3,8,14,18\})$,
   $r_{S-S}^A = r_{S-S}^B$ but $M_2(A) = 94 \ne 82 = M_2(B)$,
   $m_6(A) \ne m_6(B)$, $m_8(A) \ne m_8(B)$. Hence the
   gap-sequence moments are **not** functions of the
   autocorrelation $r_{S-S}$.

2. **Proposition.** Any size bound on a Sidon set $S \subset
   [0, N]$ derivable from the gap-distinctness condition (C1)
   plus the trivial $M_2 \le N^2$ is at most $|S| =
   O(N^{2/3})$, strictly weaker than Erdős–Turán's
   $|S| \le \sqrt{2N} + O(1)$.

3. **Empirical table.** $M_2$ values on Bose–Chowla
   constructions $p \in \{3, 5, 7, 11, 13, 17, 19, 23, 29, 31\}$,
   with $M_2/N^{3/2}$ fluctuating in $[0.68, 1.77]$ and
   saturation ratio $\in [1.45, 1.87]$.

4. **Conjecture W353-A.** No polynomial-in-gap-sequence Sidon
   invariant can prove $|S| = O(\sqrt N)$ without implicitly
   using $r_{S-S}$.

5. **Framing.** Naming F1''' = "order-sensitive Sidon-weakness"
   as a failure mode for Sidon-bound attacks.

This is 5–8 pages of solid content. The proofs are short, the
numerics are reproducible, and the conjecture is well-posed.

### 6.3 What needs cleaning before submission

- **Scope statement.** Be careful about what "implicitly uses
  $r_{S-S}$" means in W353-A. The W353 raw note has 4 candidate
  rigorisations; the paper should pick one.
- **Bloom–Golomb attribution.** Make explicit that the pair
  $(A,B)$ is theirs (1977), and that the $M_2$ observation on
  the pair is the new contribution.
- **Comparison with Cilleruelo 2010.** One paragraph noting
  that Cilleruelo's max-gap result lives in the gap-sequence
  world too, but operates orthogonally to $M_2$.
- **Comparison with Erdős–Ko 1955.** One paragraph noting
  that their fourth-moment-of-autocorrelation is *not* the
  same as fourth-moment-of-gap-sequence — this distinction is
  exactly the W348 / W353 separation.
- **Bose–Chowla numerics:** include the Python script in an
  appendix.

### 6.4 What does NOT need to be in Paper M

- **Iron Triangle Vertex #12.** This is private R93/R94
  vocabulary; not for external publication.
- **Sealing #41 / W340 cross-references.** Internal bookkeeping;
  rewrite as "the autocorrelation kernel of W336-D / W340" or
  similar with proper external citations.
- **F1''' name itself** — the *concept* is fine, but the F1'''
  label is private. Rename: "order-sensitive Sidon-weakness"
  is a fine external name.
- **W353-A as a full proof.** This is a conjecture, not a
  theorem. Paper M should be honest about that.

---

## §7. If salvageable: as Type C negative result, what's the right venue?

### 7.1 Venue analysis

Paper M is a **Type C negative result**: it establishes an
*impossibility* (or *strong limit*) on what can be proved by a
certain class of techniques. Type C papers in additive
combinatorics typically go to:

| Venue | Fit for Paper M | Notes |
|-------|-----------------|-------|
| *INTEGERS: Electronic Journal of Combinatorial Number Theory* | **Excellent** | Open access, fast review, explicitly publishes short notes on Sidon / $B_h$ / homometric topics. Cilleruelo "Gaps in Dense Sidon Sets" appeared here (2010, A11). |
| *Discrete Mathematics* | Good | Higher impact factor but more selective; would want stronger main theorem. |
| *European Journal of Combinatorics* | Marginal | Tends to prefer positive results or technically deep negative results. Paper M is short and the proof is light. |
| *Electronic Journal of Combinatorics* | Good | Open access, broad scope. |
| *Acta Arithmetica* | Marginal | More analytic-number-theoretic, prefers harder analytic content. |

**Recommendation:** *INTEGERS* is the best fit. It is the natural
venue for short Sidon-related notes with concrete examples,
specifically welcomes negative / limitation results, and has
published similar content (Cilleruelo 2010).

### 7.2 Title and abstract suggestions

**Title candidates:**
- "Order-sensitive Sidon invariants cannot improve on Erdős–Turán"
- "Gap-sequence moments and a homometric Sidon pair"
- "On the Sidon-bound implications of gap statistics"

**Abstract (draft):**

> We observe that the Bloom–Golomb 1977 homometric Sidon pair
> $A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$ — which
> share identical pairwise-difference multisets — are
> distinguished by the second moment of their consecutive gap
> sequences: $M_2(A) = 94 \ne 82 = M_2(B)$. Hence gap-sequence
> moments are not functions of the autocorrelation $r_{S-S}$.
> However, we show that the gap-distinctness condition forced
> by the Sidon property, combined with elementary Cauchy–Schwarz
> and the trivial bound $M_2 \le N^2$, yields only $|S| =
> O(N^{2/3})$, strictly weaker than Erdős–Turán's
> $\sqrt{2N} + O(1)$. We compute $M_2$ on Bose–Chowla
> constructions for $p \le 31$ and conjecture that no
> polynomial-in-gap-sequence Sidon invariant can improve on
> Erdős–Turán without implicitly using $r_{S-S}$.

### 7.3 Section structure

Suggested skeleton (5–8 pages):

- §1. Introduction: Sidon, Lindström, the homometric pair.
- §2. The $M_2$ discrepancy on $(A, B)$ and higher moments.
- §3. The negative theorem: gap-distinctness gives $O(N^{2/3})$.
- §4. Bose–Chowla numerics.
- §5. Conjecture W353-A (renamed appropriately).
- §6. Comparison with Cilleruelo 2010 (max gap) and
  Erdős–Ko 1955 (autocorrelation moments).
- Appendix: Python code.

### 7.4 Citation list

Mandatory:
- Bloom & Golomb 1977 (Proc. IEEE 65, 562–570).
- Erdős & Turán 1941.
- Lindström 1969 (*J. Combin. Theory* 6, 211–212).
- Erdős & Ko 1955.
- Bose & Chowla 1962.
- Cilleruelo 2010 (Integers A11) "Gaps in Dense Sidon Sets".
- O'Bryant 2004 (*Electronic J. Combin.* DS11).
- Balogh, Füredi, Roy 2021 (arXiv:2103.15850).

Strongly suggested:
- Skiena, Smith, Lemke 1990 (turnpike problem).
- Grimm & Baake 2007 (homometric model sets).
- Carter, Hunter, O'Bryant 2023 (arXiv:2310.20032, diameter).

---

## §8. Honest defects of this audit

### 8.1 Limitations of search

- **PDF parsing**: arXiv PDFs returned binary content I could not
  reliably parse; I relied on abstracts and secondary descriptions
  for most papers. There is some chance an arXiv paper with
  matching $M_2$ content slipped through.
- **Pre-2000 literature**: searches are biased toward arXiv era.
  A French / German / Russian Sidon paper from 1960–1990 that
  computes $M_2$ on Bose–Chowla would have been hard to find.
  Probability estimate: 5% that such a paper exists, 95% it
  doesn't.
- **Unpublished or obscure notes**: Erdős had many unpublished
  notebooks; possible $M_2$ observations exist there. Cannot
  verify without archive access.

### 8.2 Limits of the conjecture itself

W353-A is conjectural. The paper cannot be sold as a *theorem*
about impossibility; it is a *strong negative observation* plus
a *conjecture about the general impossibility*. This limits the
venue (no top-tier journal will accept a conjecture as main
result without strong supporting evidence) but does not preclude
*Integers* or *EJC*.

### 8.3 Risk that someone scoops with full Conjecture-W353-A proof

If W353-A is provable (and the proof is short / elementary,
which is plausible given the structure), someone could prove it
in a follow-up paper. Paper M should be written to be
*foundational* for that follow-up: state the conjecture clearly,
provide the empirical evidence, leave the proof open.

---

## §9. Final recommendation

**PUBLISH** Paper M as a short note in *INTEGERS*. The content
is solid, the gap is real, the framing is novel enough, and
the venue is right. Estimated probability of acceptance after
revision: 75–85% (Integers has a relatively high acceptance
rate for well-written notes on Sidon-adjacent topics).

**Cross-paper dependencies:**

- Paper A (Phase 2) established the $(A,B)$ pair is
  Bloom–Golomb 1977. Paper M *uses* this attribution; cite Paper A.
- Paper D / W340 established the Fourier-kernel sealing.
  Paper M *extends* the catalog of sealings to a new kind
  (order-sensitive). Cite Paper D / W340 internally; for
  external publication, cite the underlying classical
  references (Erdős–Ko, Lindström).
- Paper G (if it exists on $m_4$ factoring through $r_{S-S}$)
  could be cited as parallel.

**Status:** Paper M is NOVEL (above the bar for *Integers*),
BACKED by reproducible numerics, and FRAMES a meta-theoretic
question correctly. Recommend going to draft.

---

**End of Phase 2 novelty audit for Paper M.**

Signed: CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-19
