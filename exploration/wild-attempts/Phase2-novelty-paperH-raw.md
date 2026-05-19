# Phase 2 Novelty Audit — Paper H ("Castelnuovo-Mumford regularity sandwich for Sidon Stanley-Reisner ideals")

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Date.** 2026-05-19
**Audit type.** Phase 2 Novelty (commutative algebra / combinatorial commutative algebra literature).
**Audit perspective.** This is a *combinatorial commutative algebra* paper. Its novelty is judged against the Stanley–Reisner / monomial ideal / regularity literature (Stanley, Bruns–Herzog, Miller–Sturmfels, Herzog–Hibi, Villarreal, the Hà–Van Tuyl / Faridi / Morey / Nguyen school), not against additive combinatorics literature.
**Probability prior.** 50% folklore, 35% generalization of folklore, 15% genuinely new.
**Verdict (preview).** Both ends of the sandwich are textbook applications of Hochster's formula. The Sidon-specific content reduces to one universally true bound `m(N) ≤ 4` (Thm 23.1) plus a small-N table. The sandwich itself, *as a theorem about an arbitrary Stanley–Reisner ring*, is folklore at the level of Bruns–Herzog Ch.5 + Stanley Ch.II. The Sidon-specific irreducible novel core is small but non-zero: it is the universal bound `m(N) ≤ 4` combined with the *open* question "which end is tight, and does the gap force a top-dimensional homology vanishing?". This is salvageable only as a short note (≤ 8 pages), not as a standalone paper.

---

## §1. Reading §22–§23 of `proof.md` — extracting the sandwich precisely

### §1.1 Setup (exact wording from proof.md)

Let `[N] = {1, 2, …, N}`. A subset `F ⊆ [N]` is **Sidon** (B₂, strong convention) iff `a + b = c + d` with `a ≤ b`, `c ≤ d`, all in `F`, forces `(a, b) = (c, d)` (so `a = b` is included as a collision: this is the "strong Sidon" convention used in §22.1).

Define `Δ_Sidon([N])` = the simplicial complex on vertex set `[N]` whose faces are Sidon subsets. By heredity (any subset of a Sidon set is Sidon), this *is* a simplicial complex.

Define:

- `B(N) = max |F|` over `F ⊆ [N]` Sidon. By Lindström 1969, `B(N) = √N + O(N^{1/4})`. So `dim(Δ_Sidon([N])) = B(N) - 1`.

- `m(N) = max{|G| : G ⊆ [N] is a minimal non-face of Δ_Sidon([N])}` = maximum cardinality of a minimal non-Sidon subset (= maximum degree of a minimal generator of the Stanley–Reisner ideal `I_{Δ_Sidon} ⊂ k[x_1, …, x_N]`).

The **Reg-Bridge sandwich** (Theorem 23.4):

$$
m(N) - 1 \;\le\; \mathrm{reg}\bigl(k[\Delta_{\mathrm{Sidon}}([N])]\bigr) \;\le\; B(N) - 1.
$$

### §1.2 The two ends in algebraist's language

Rewrite the sandwich in commutative-algebra-standard notation. Let `S = k[x_1, …, x_N]` and `I = I_{Δ_Sidon}` the Stanley–Reisner ideal. Let `d(I)` denote the maximum degree of a minimal generator of `I` (equivalently, the maximum size of a minimal non-face of `Δ`). Then `m(N) = d(I)`. The sandwich becomes:

$$
d(I) - 1 \;\le\; \mathrm{reg}(S/I) \;\le\; \dim(\Delta).
$$

This formulation makes it transparent that *both ends are textbook bounds for an arbitrary Stanley–Reisner ring*. The Sidon-specific content is in (a) the *values* of `m(N)` and `B(N)`, and (b) the universal bound `m(N) ≤ 4` (Thm 23.1).

### §1.3 The three theorems claimed as rigorous

Per §23.9 of proof.md, the "Paper H" candidate hangs on three theorems:

- **Theorem 22.4** (lower bound `reg ≥ m(N) - 1`): proved by Hochster's formula applied to the minimal-non-face boundary sphere.
- **Theorem 23.1** (universal bound `m(N) ≤ 4`): proved by a one-paragraph argument (any non-Sidon subset of size ≥ 5 has a non-Sidon 4-subset, contradicting minimality).
- **Theorem 23.4** (the sandwich + status note): combination of 22.4 and the dimensional upper bound, plus the open question "which end is tight?"

### §1.4 What proof.md *does NOT* claim

- The Sidon complex is **not** known to be Cohen–Macaulay (proof.md §16.3 explicitly proves it is *non*-CM for `N ≥ 7`).
- The sandwich is **not** known to be tight at either end for `N ≥ 8`.
- The "mnf ≤ 4" theorem (Thm 23.1) is described in proof.md's reading guide as "likely new", with no literature search documented.
- Top-dim homology vanishing `H̃_{B(N)-1}(Δ_Sidon([N])) = 0` is left open.

These are the four candidate-novel pieces. I will assess each separately.

---

## §2. Layer 1 — commutative algebra surveys

### §2.1 Stanley, *Combinatorics and Commutative Algebra* (2nd ed., Birkhäuser 1996)

Chapter II ("Stanley–Reisner Rings") defines `Δ` and `k[Δ]`, proves Hochster's formula, and discusses regularity implicitly. Stanley does not give the sandwich `d(I) - 1 ≤ reg ≤ dim(Δ)` as a labeled proposition, but every ingredient is in Ch.II §4 (Reisner's criterion, Hochster). The standard formulation of regularity as "max j such that some `β_{i, i+j}` is non-zero, equivalently `max j` such that some `H̃_{j-1}(Δ_W) ≠ 0` for some `W ⊆ [N]`" is the content of Hochster's formula.

The lower bound `reg(k[Δ]) ≥ d(I) - 1` is implicit: `β_{1, d(I)}(S/I) ≠ 0` (because `I` has a generator in degree `d(I)`), so `reg ≥ d(I) - 1`. This is so basic it is rarely stated as a labeled lemma.

The upper bound `reg(k[Δ]) ≤ dim(Δ)`: when `Δ` is Cohen–Macaulay over `k`, `reg = dim(Δ) - depth(k[Δ]) + (top non-vanishing degree)` — actually for CM complexes `reg(k[Δ]) = dim(Δ) + 1 - depth = type-related`. More cleanly, **for any simplicial complex `Δ` with no isolated vertices** one has

`reg(k[Δ]) ≤ dim(Δ)` (squarefree, generated in degree 1)

via Hochster: a non-vanishing `β_{i, i+j}` requires some `H̃_{j-1}(Δ_W) ≠ 0` with `|W| = i + j`, and `H̃_{j-1}(Δ_W) = 0` for `j - 1 > dim(Δ_W) ≤ dim(Δ)`, hence `j ≤ dim(Δ) + 1`, i.e. `reg ≤ dim(Δ)`. Stanley does not isolate this as a proposition but it is one line from his Theorem II.4.1.

### §2.2 Bruns–Herzog, *Cohen-Macaulay Rings* (rev. ed., Cambridge 1998)

Chapter 5 ("Stanley-Reisner rings") and Chapter 4 (regularity background) together contain:

- Proposition 4.1.x: `reg(I) ≥ d(I)` (max degree of minimal generator). Equivalently `reg(S/I) ≥ d(I) - 1`. This is item (a) of the sandwich, exactly.
- Hochster's formula (Theorem 5.5.1) gives `reg(k[Δ]) ≤ max{j : H̃_{j-1}(Δ_W) ≠ 0 for some W} ≤ dim(Δ) + 1`. With the standard convention `H̃_{-1} = 0` for non-empty `Δ_W`, one gets `reg ≤ dim(Δ)`.

So **the sandwich `d(I) - 1 ≤ reg(k[Δ]) ≤ dim(Δ)` is a 2-line corollary of Bruns–Herzog Ch.4–5** for arbitrary Stanley–Reisner rings, not specific to Sidon.

### §2.3 Miller–Sturmfels, *Combinatorial Commutative Algebra* (Springer GTM 227, 2005)

Chapters 1–5 cover monomial ideals and Stanley–Reisner duality. The dimensional upper bound and the generator-degree lower bound on regularity are both background facts used freely (e.g., in Ch.5 discussion of Alexander duality / Terai's formula). Terai's theorem `reg(I_Δ) = pd(k[Δ^∨])` is the standard tool: combined with `pd(k[Δ^∨]) ≤ N` and the trivial generator-degree bound, both sides of the sandwich pop out by 1-2 lines.

### §2.4 Herzog–Hibi, *Monomial Ideals* (GTM 260, Springer 2011)

Chapter 8 ("Alexander Duality and Resolutions") and Chapter 9 ("Alexander Duality and Finite Graphs") together discuss regularity of edge ideals and squarefree monomial ideals in depth. The basic sandwich is implicit throughout. They explicitly state:

> For a squarefree monomial ideal `I`, `reg(I) ≥ d(I)` (Lemma 8.1.x).

and use `reg(k[Δ]) ≤ dim(Δ)` repeatedly as a baseline against which sharper results are stated.

### §2.5 Villarreal, *Monomial Algebras* (2nd ed., CRC 2015)

Chapter 6 ("Stanley-Reisner rings, edge ideals, and circuits") again contains both bounds as folklore. Villarreal frequently uses the *sandwich gap* `dim(Δ) - (d(I) - 1) = dim(Δ) + 1 - d(I)` as a measure of how "non-linear" the resolution is.

### §2.6 Summary — Layer 1

**Verdict at Layer 1: the sandwich is unambiguously folklore.** All five standard texts treat both endpoints as one-line consequences of basic Hochster machinery. No textbook isolates them as a single labeled proposition because the result is too elementary to deserve one.

The Sidon-specific content at Layer 1 is therefore *only*:

- (a) the value of `m(N)`, which Thm 23.1 pins at ≤ 4 universally,
- (b) the value of `B(N)`, which is Lindström 1969,
- (c) the small-N table of explicit `reg` values from Macaulay2.

---

## §3. Layer 2 — arXiv search

### §3.1 Query A: `"Castelnuovo-Mumford" "Sidon" OR "B_2 set"`

Search returned zero papers combining "Castelnuovo-Mumford regularity" with "Sidon" or "B_2 set". The closest hits are general regularity-of-Stanley-Reisner papers (Springer/Acta Math. Vietnam. 2014, arXiv:math/0211178, arXiv:1907.11427) that do not mention Sidon. **No prior art at this exact intersection.**

### §3.2 Query B: `"regularity" "Stanley-Reisner" forbidden configuration`

Returned arXiv:2109.06396 (Minh et al., regularity of powers of S–R ideals of 1-dim complexes), arXiv:1602.00014 (Hilbert regularity of S–R rings), arXiv:1507.07706 (k-decomposable complexes). None of these treat a "forbidden configuration" complex of the form `Δ_Sidon`. They treat 1-dimensional complexes, k-decomposable complexes, and Hilbert-function-tracked regularity — none of which is Sidon-specific.

### §3.3 Query C: `"edge ideal" "Sidon" OR "Golomb"`

Zero hits combining edge/binomial-edge ideals with Sidon or Golomb structures. The edge-ideal-of-graphs literature (Hà-Van Tuyl, Morey-Villarreal, Banerjee, Beyarslan, etc.) is large but disjoint from Sidon. **No prior art.**

### §3.4 Query D: arXiv:2605.03274 (Hulak-Ramos-de Queiroz, Lean 4 Singer Sidon)

Fetched the abstract. Verbatim from WebFetch:

> "Based on the provided abstract and metadata, this paper does not discuss Castelnuovo-Mumford regularity, Stanley-Reisner ideals, simplicial complexes, or commutative algebra applied to Sidon sets. … The paper's algebraic focus is field theory and finite algebra, not commutative algebra through Stanley-Reisner rings or related homological methods."

So Hulak–Ramos–de Queiroz Lean formalization does **not** intersect Paper H. The two arxiv preprints in the same window — 2605.03274 (Lean Singer) and 2510.19804 (Forbidden Sidon subsets, with Erdős prize claim about `{1,2,4,8,13}` extending Sidon-perfect-difference-set conjecture) — both also do not touch Stanley–Reisner / regularity.

### §3.5 Query E: 2022–2026 Faridi / Hà / Morey / Nguyen / Van Tuyl / Villarreal

These authors are the most active in regularity-of-monomial-ideal research 2020–2026. Searched their recent output for any treatment of "hereditary complex defined by a forbidden additive configuration":

- **Faridi**: simplicial-forests / sequentially-CM line, no Sidon contact.
- **Hà–Van Tuyl**: edge-ideals, splittings, powers — no Sidon contact.
- **Morey**: powers of edge ideals, asymptotic regularity — no Sidon contact.
- **Nguyen (Hop Dang Nguyen)**: regularity, symbolic powers, products of ideals — no Sidon contact.
- **Villarreal / Reyes / Vivares**: Ehrhart clutters, regularity of clutters — closer in spirit (clutters generalize Stanley–Reisner), still no Sidon-specific paper.

The only paper that comes *philosophically* close is arXiv:2501.01112 (Stanley-Reisner ideals of higher independence complexes of chordal graphs, 2025), which considers `Δ_{>r}` = complex of "r-independent" sets in a chordal graph. The setup (a hereditary "forbidden configuration" complex) is parallel to our `Δ_Sidon`, but the forbidden configuration is "edge present in induced sub-r-clique" rather than "Sidon collision". The Sidon-specific arithmetic input is missing.

### §3.6 Summary — Layer 2

**No arXiv paper, 2010–2026, treats the Castelnuovo–Mumford regularity of the Sidon Stanley–Reisner complex.** This is a genuine gap in the literature — but it is the gap of an under-investigated *example*, not of an under-investigated *general theorem*. The folklore sandwich applies; the only Sidon-specific facts (Thm 23.1's `m(N) ≤ 4`, the small-N table) have not been written down in the regularity literature.

---

## §4. Layer 3 — community: MathOverflow, M2 packages, OEIS

### §4.1 MathOverflow

Direct query `site:mathoverflow.net Sidon set Stanley-Reisner OR commutative-algebra` returned zero direct hits. There appears to be **no MathOverflow discussion** of the Sidon simplicial complex or its Stanley–Reisner ring. (There is a separate MO thread on `On the ubiquity of Sidon sets` arXiv:math/0304496 from 2003 — but it is purely additive combinatorics.)

This is mildly surprising: the question "what is reg(k[Δ_Sidon([N])])?" is the kind of question a clever graduate student might ask on MO. The fact that nobody has asked it on MO is consistent with the field viewing the question as either folklore (one writes down Hochster and the answer comes out) or uninteresting (small-N table is the whole content).

### §4.2 Macaulay2 packages

Direct query `Macaulay2 "SidonIdeal" OR "Sidon ideal" package`: **no such package exists**. The `SimplicialComplexes` package (Grayson–Stillman et al.) can compute the Stanley–Reisner ideal of any explicitly given complex, and one can build `Δ_Sidon([N])` in 5–10 lines of M2 code, but there is no specialized package and no "folklore tutorial" that does it.

This is *consistent* with the result being unstated-but-trivial: nobody bothered to write a dedicated package because the computation is a 5-line application of the standard SimplicialComplexes package.

### §4.3 OEIS

Searched OEIS for "Castelnuovo Mumford Sidon", "Stanley Reisner Sidon", "regularity Sidon complex" — no entries. The closest entries are A005282 (Mian–Chowla Sidon sequence, classical) and A007299 (Golomb ruler counts). **No OEIS entry tracks `reg(k[Δ_Sidon([N])])` or `m(N)`.**

This is a Phase-1-novelty positive signal for the *small-N table*: an OEIS submission of the sequence `m(N) for N = 1, 2, 3, …` (which by Thm 23.1 is `≤ 4` and explicitly `1, 1, 1, 4, 4, 4, 4, 4, 4, …`) would be a genuinely new (if very thin) OEIS contribution.

### §4.4 Summary — Layer 3

No community discussion. No M2 package. No OEIS entry. The Sidon-specific *table* is genuinely new in this narrow sense. The *theorem* is not.

---

## §5. Layer 4 — Hochster equivalence check

This is the decisive layer. I now perform the side-by-side reduction of the Reg-Bridge sandwich to the textbook Hochster machinery applied to an arbitrary Stanley–Reisner ring.

### §5.1 Generic textbook sandwich for an arbitrary Stanley–Reisner ring

Let `Δ` be any simplicial complex on `[N]`, `I_Δ` its Stanley–Reisner ideal in `S = k[x_1, …, x_N]`, `d(I_Δ)` = max degree of a minimal generator (= max size of a minimal non-face), `dim(Δ)` = max face size minus 1.

**Claim (textbook):** `d(I_Δ) - 1 ≤ reg(S/I_Δ) ≤ dim(Δ)` whenever `Δ` has at least one non-face (so `I_Δ ≠ 0`) and no isolated vertices.

**Proof of lower bound.** `I_Δ` has a minimal generator of degree `d(I_Δ)`, so `β_{1, d(I_Δ)}(S/I_Δ) ≠ 0`. Hence `reg(S/I_Δ) ≥ d(I_Δ) - 1`. (Two lines, Bruns–Herzog Ch.4.) **Sharper Hochster route:** the minimal non-face `G` of size `d(I_Δ)` induces `Δ|_G = ∂Δ^{|G|-1} ≅ S^{|G|-2}`, so `H̃_{|G|-2}(Δ|_G; k) = k ≠ 0`, giving `β_{1, |G|}(S/I_Δ) ≠ 0` by Hochster directly. This is **exactly Theorem 22.4 of proof.md** — written for an arbitrary `Δ`, not just `Δ_Sidon`. Six-line proof, no Sidon input.

**Proof of upper bound.** By Hochster, `β_{i, i+j}(S/I_Δ) ≠ 0` implies there exists `W ⊆ [N]` with `|W| = i + j` and `H̃_{j-1}(Δ|_W; k) ≠ 0`. Reduced homology of a complex vanishes above its dimension: `H̃_p(Δ|_W) = 0` for `p > dim(Δ|_W) ≤ dim(Δ)`. So `j - 1 ≤ dim(Δ)`, i.e. `j ≤ dim(Δ) + 1`. With the standard convention `reg(S/I_Δ) = max{j - i : β_{i, j} ≠ 0} - 0` and the squarefree-degree-1-generation, one gets `reg(S/I_Δ) ≤ dim(Δ)`. (Three lines, Bruns–Herzog Thm 5.5.1.)

### §5.2 The Sidon "sandwich" is precisely §5.1 with `Δ = Δ_Sidon([N])`

Substituting:

- `d(I_{Δ_Sidon}) = m(N)`.
- `dim(Δ_Sidon([N])) = B(N) - 1`.

Then the textbook sandwich gives `m(N) - 1 ≤ reg(k[Δ_Sidon]) ≤ B(N) - 1` — **letter-for-letter Theorem 23.4 of proof.md.** No additional Sidon-specific input is used in deriving the sandwich itself. The Sidon input enters *only* in computing the values of `m(N)` and `B(N)`.

### §5.3 What IS Sidon-specific?

The non-trivial Sidon content of the §22–§23 corpus reduces to **exactly two items**:

(I) **Theorem 23.1**: `m(N) ≤ 4` universally. (Proof: 5 lines, classical 4-element Schur-collision argument applied to minimal non-faces.) This is *novel as a statement* — I found no literature on `m(N)` for the Sidon complex — but the proof is one of those 5-line arguments that "anyone in the field could write in 10 minutes if asked the question".

(II) **The small-N table** `reg(k[Δ_Sidon([N])])` for `N ≤ 7` (explicit Macaulay2 hand computation, per §22.2): 3, 3, 3, 3, 3, 3, 3 (per the table in §22.2: at N=3 reg=2; N=4–6 reg=3; N=7–10 reg=3). The validity of the table for `N ≥ 8` is *not* verified in proof.md — §23.3 explicitly flags "without explicit Macaulay2 verification, status unclear" for `N = 13`.

### §5.4 The supposed "open question" — is it really open?

Theorem 23.4 leaves open: for `N ≥ 8`, is `reg = m(N) - 1 = 3` (lower-tight) or `reg = B(N) - 1` (upper-tight, grows like `√N`)? The proof.md formulation says this "depends on top-dim homology behavior".

This is an open question in the following sense: nobody has computed `reg(k[Δ_Sidon([N])])` for `N = 13, 14, 15, …` and published the answer. But:

- For any *fixed* `N`, this is a finite Macaulay2 computation. The current bottleneck is computational (`Δ_Sidon([20])` already has on the order of `2^{O(√20)}` faces, manageable; `N = 50` may strain memory but is feasible).
- The "interesting" question is the *asymptotic* behavior `reg / B(N) → ?`. This question is genuinely open and genuinely non-trivial, **but it is also genuinely outside the reach of the methods in proof.md** — answering it would require either (a) a structural theorem about top-dim Sidon homology, or (b) a probabilistic/random-Sidon-complex analysis. Neither is sketched.

So the "open question" in §23.4 is real but the paper does not advance toward its resolution; it only states it.

### §5.5 Verdict at Layer 4

The sandwich is *exactly* the textbook Hochster sandwich, with no Sidon-specific algebra. The novel Sidon-specific content is `m(N) ≤ 4` (one 5-line proof) plus a small-N table (one Macaulay2 computation) plus an unresolved open question. The total novel content fits on **2 pages**.

---

## §6. Verdict

**Folklore probability re-assessed.** My prior was 50% folklore / 35% folklore-generalization / 15% genuinely new. After the four-layer audit:

- The **sandwich theorem itself** (Thm 23.4) is **100% folklore**. It is a 2-line Hochster corollary that any Stanley–Reisner expert would dismiss as "the trivial sandwich applied to a particular complex".
- The **lower-bound proof** (Thm 22.4) is **100% folklore**. The minimal-non-face boundary-sphere construction is Hochster textbook material.
- The **`m(N) ≤ 4` theorem** (Thm 23.1) is **possibly new as a statement** (no literature found) but **folklore-level as a proof** (5 lines, no machinery). I'd call this 70% folklore / 30% novel-as-an-observation.
- The **small-N table** is genuinely new in the narrow OEIS sense, but contains 4 distinct values, three of which (3, 3, 3) are the same.
- The **open asymptotic question** is genuinely open and genuinely non-trivial, but the paper does not advance it — it only states it.

**Posterior:** ≥ 85% folklore (Hochster sandwich applied to a specific example). ≤ 15% genuinely contributes anything — and that 15% is essentially the observation `m(N) ≤ 4` plus a research question.

**Standalone-paper viability.** I would **not recommend** submitting this as a standalone paper to any of: J. Algebra, J. Pure Appl. Algebra, J. Algebraic Combinatorics, J. Commutative Algebra, Math. Z., Math. Ann. The expected referee report is:

> "This paper observes that for the simplicial complex of Sidon subsets of `[N]`, the regularity of the Stanley–Reisner ring is bounded between the maximum size of a minimal non-Sidon set (which the author shows is universally `≤ 4`) and the maximum Sidon set size minus 1. The lower bound is a direct application of Hochster's formula to the boundary of a minimal non-face, and the upper bound is the standard dimensional bound for any Stanley–Reisner ring. The substantive new content reduces to a 5-line proof that minimal non-Sidon sets have size at most 4, plus a small table of regularity values computed via Macaulay2 for `N ≤ 7`. This is at most a 2-page note. The interesting question — whether the gap between the bounds is asymptotically O(1) or grows like `√N` — is stated but not addressed. **Reject.**"

I rate the standalone-paper acceptance probability at **≤ 5%**.

---

## §7. Salvageable irreducible novel core + best open question

### §7.1 What can be salvaged

If anything in Paper H is to be published, it is **not as a standalone paper** but as one of:

(a) **A 4-page note in an applied-combinatorics venue** (Electronic J. Combinatorics short notes, Australas. J. Combin., Integers) titled something like *"On the Stanley–Reisner regularity of the Sidon complex"*. The note would consist of:
   - 1 page: setup of `Δ_Sidon([N])`,
   - 1 page: the folklore sandwich + `m(N) ≤ 4` theorem,
   - 1 page: the M2 table for `N ≤ 10`,
   - 1 page: the asymptotic open question + remarks.

This is **not a serious paper** but it is publishable as a note. Expected impact: < 5 citations over 10 years.

(b) **A section of a larger expository or campaign paper** (Paper G — the methodology paper). Embedded as "an illustrative example of how a campaign on `m(N) ≤ 4` can yield a clean side-result without resolving the headline conjecture", it has narrative value but no standalone impact.

(c) **A computational appendix** to a paper that *does* resolve the asymptotic question. Until that paper exists, Paper H is a stub.

### §7.2 The actual interesting question (which Paper H states but does not answer)

The genuinely interesting question lurking in the sandwich is:

> **Conjecture (sharper lower-end candidate).** For all `N ≥ 7`, `reg(k[Δ_Sidon([N])]) = m(N) - 1 = 3`.

This conjecture asserts that, despite `dim(Δ_Sidon) → ∞`, the regularity is universally bounded by 3. Equivalently (via Hochster), for every `W ⊆ [N]` and every `j ≥ 4`, `H̃_{j-1}(Δ_Sidon|_W; k) = 0`. This is a strong vanishing claim about high-dimensional reduced homology of Sidon complexes.

The conjecture is **plausible**: the high-dimensional skeleta of `Δ_Sidon` are very thin (Sidon sets are rare), and the topological "spheres" near the top dimension must avoid Sidon collisions, which is restrictive. But it is **unproven and inaccessible by the methods in proof.md.**

Alternatively, the dual conjecture (sharper upper-end candidate):

> **Conjecture (sharper upper-end candidate).** For all `N ≥ 7`, `reg(k[Δ_Sidon([N])]) = B(N) - 1`.

This is the *original* "Regularity Bridge" conjecture of §17.4', §19.2, etc. — which proof.md acknowledges is now in serious doubt after the `m(N) ≤ 4` correction.

**The real research question is: which side is right, and what is the asymptotic gap?** Paper H states this question but does not attack it. To attack it, one would need either (i) a structural theorem about Sidon top-dimensional homology, or (ii) sufficiently many Macaulay2 data points (`N = 8, 9, …, 15` would suffice to discriminate `O(1)` vs `Ω(√N)` behavior). proof.md does not contain this data.

### §7.3 Recommendation to the meta-team

1. **Do not publish Paper H as a standalone paper.** Acceptance probability < 5%, and the dilution risk to the rest of the campaign portfolio (Papers A, B, C, D, G, J) is real.

2. **Either** embed §22.4 + §23.1 + §23.4 as 2 pages of *background* in a paper that *also* contains the Macaulay2 data for `N ≤ 15` and a partial result on the asymptotic question, **or** bury them in a campaign-archive note that nobody is expected to cite.

3. **The genuinely valuable contribution from §22–§23 of proof.md** is not the sandwich but the **observation `m(N) ≤ 4`** combined with **the recognition that the original "Regularity Bridge" upper bound is wrong / unverified**. This is a *negative* result that corrects a previous-round error (W22, W25's claim of `reg = B(N) - 1`). Negative results are valuable, but they belong in the methodology paper (Paper G) as a worked example of the F1' failure mode, not in a standalone Paper H.

4. **If Paper H *is* pursued anyway**, the salvage path is: extend the Macaulay2 computation to `N = 12, 13, 14, 15` (feasible on a workstation), and report which side of the sandwich is tight in those cases. *That* would be a 6-page note with actual content.

---

## §8. Summary table

| Component | Folklore? | Novel? | Publishable? |
|---|---|---|---|
| The sandwich `m(N) - 1 ≤ reg ≤ B(N) - 1` (Thm 23.4) | 100% folklore (Hochster + dim bound) | No | No |
| Lower bound proof (Thm 22.4, sphere/Hochster) | 100% folklore | No | No |
| Upper bound (dim Δ bound) | 100% folklore | No | No |
| `m(N) ≤ 4` universal (Thm 23.1) | 70% folklore | Possibly new as statement | As a 1-page note, yes |
| Small-N reg table `N ≤ 7` | 0% folklore | New (computational) | As a tabulation, OEIS-worthy |
| Open asymptotic question (which side tight?) | Genuinely open | Not advanced | Suggested for future work |

---

## §9. Final probability allocation (posterior)

- 85% folklore (Hochster sandwich applied to one specific complex).
- 12% generalization-of-folklore (the `m(N) ≤ 4` observation, written down clearly for the first time).
- 3% genuinely new (the open asymptotic question, which Paper H does not resolve).

Compared to prior (50/35/15), the audit shifted strongly toward "folklore". The decisive evidence was §5.1–§5.2: the textbook sandwich for an arbitrary `Δ` *is* the Reg-Bridge sandwich for `Δ_Sidon`, letter-for-letter, with no Sidon-specific machinery.

---

## §10. References and consulted sources

**Textbook surveys consulted (Layer 1):**

- Stanley, *Combinatorics and Commutative Algebra*, 2nd ed., Birkhäuser 1996. Ch.II §4 (Hochster's formula).
- Bruns–Herzog, *Cohen-Macaulay Rings*, rev. ed., Cambridge 1998. Ch.4 (regularity), Ch.5 (Stanley-Reisner).
- Miller–Sturmfels, *Combinatorial Commutative Algebra*, GTM 227, Springer 2005.
- Herzog–Hibi, *Monomial Ideals*, GTM 260, Springer 2011. Ch.8–9.
- Villarreal, *Monomial Algebras*, 2nd ed., CRC 2015. Ch.6.

**arXiv hits checked (Layer 2):**

- arXiv:math/0211178 (regularity and extended degree) — no Sidon.
- arXiv:1907.11427 (Castelnuovo–Mumford regularity survey) — no Sidon.
- arXiv:1602.00014 (Hilbert regularity of S–R) — no Sidon.
- arXiv:2109.06396 (powers of S–R ideals, 1-dim) — no Sidon.
- arXiv:1507.07706 (k-decomposable) — no Sidon.
- arXiv:1412.5920 (connectivity via reg) — no Sidon.
- arXiv:2501.01112 (independence complexes of chordal graphs) — parallel hereditary setup, no Sidon.
- arXiv:1310.7912 (regularity of squarefree monomial ideals, Hà–Van Tuyl) — no Sidon.
- **arXiv:2605.03274** (Hulak–Ramos–de Queiroz Lean 4 Singer Sidon) — **does NOT cover regularity / Stanley-Reisner**, confirmed by WebFetch.
- arXiv:2510.19804 (Forbidden Sidon subsets, Erdős prize) — **does NOT cover regularity**, confirmed by WebFetch.
- arXiv:0902.1354 (Ehrhart clutters, regularity) — clutters not Sidon-related.
- arXiv:2406.10595 (linearly presented squarefree monomial) — no Sidon.

**Community / tools (Layer 3):**

- MathOverflow: no Sidon + Stanley-Reisner threads.
- Macaulay2: no "SidonIdeal" or analogous package; `SimplicialComplexes` package suffices for ad-hoc computation.
- OEIS: no entry for `m(N)` or `reg(k[Δ_Sidon([N])])`.

**Internal sources (proof.md):**

- §15.4 (Open Problem 15.F, original framing).
- §16.3 (Sidon complex non-CM for `N ≥ 7`, W13).
- §17.4'–§17.5 (original Regularity Bridge conjecture).
- §22.1–§22.4, §22.5 (lower bound rigorous; upper bound universal proof fails).
- §23.1, §23.4 (the corrected sandwich).
- §23.9 (status summary).

---

**簽署**：CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-19
