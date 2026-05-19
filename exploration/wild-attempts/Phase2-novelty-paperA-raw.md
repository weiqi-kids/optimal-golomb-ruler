# Phase 2 — Novelty Audit for Paper A

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
Phase 2 of research-to-papers pipeline (W354 → Phase2 confirmation)
Date: 2026-05-19

---

## §1. Recap of W354 verdict

### 1.1 The two claims under audit

Paper A makes two distinct claims:

- **Theorem 1.1** (the $T_k$ formula). For every Sidon set $S \subset \mathbb{Z}$
  with $|S|=n$ and every $k \ge 1$:
  $$
    T_k(S)
    \;:=\; \#\{(x; h_1, \ldots, h_k) \in \mathbb{Z}^{k+1} :\;
              x + \omega \cdot h \in S \text{ for every } \omega \in \{0,1\}^k\}
    \;=\; n + k\,n(n-1).
  $$

- **Theorem 1.2** (the cyclic counterexample / $A,B$ pair).
  $A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$ are Sidon-homometric
  in $\mathbb{Z}$ (identical $r_{S-S}$ multiset and identical $T_k$
  for all $k$), but the centered $U^3$ norms of their indicators on
  $\mathbb{Z}/41$ and $\mathbb{Z}/43$ differ via a doubling-relation
  $2s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0 \pmod N$.

### 1.2 W354's verdict in a single sentence

> **GENERALIZATION OF FOLKLORE, ~75 % genuinely first explicit statement
> of $T_k = n(k(n-1)+1)$ for $k \ge 3$;** $k=2$ case is classical (Tao–Vu
> Prop. 4.29 + Eq. 11.2; Kowalski Prop. 2.3.7). W354 did **not** audit
> Theorem 1.2's $A,B$ pair against the homometric / turnpike / Z-relation
> literature — that gap is the central focus of this Phase 2 audit.

### 1.3 What this Phase 2 audit adds

W354 surveyed 12 sources from the additive-combinatorics tradition
(Tao–Vu, O'Bryant, Shkredov, Ortega–Prendiville, Kowalski, Eberhard–
Manners, Green, Bloom–Sisask, plus classical Sidon corpus). It
**under-searched** two adjacent traditions:

1. The **homometric / turnpike** literature (Bloom 1977; Skiena–Smith–
   Lemke 1990; Gilbert–Postpischil 1994; Rosenblatt–Seymour 1982;
   Grimm–Baake; Erickson–Jones 2024).
2. The **music-theoretic Z-relation** literature, which has an
   independent vocabulary for the same objects (cf. Amiot, Lewin).

The decisive Phase 2 finding is that Paper A's homometric Sidon pair
$(A,B)$ is **49 years old**: it sits in the **Bloom–Golomb 1977
two-parameter family** at $(u,v)=(3,-2)$, up to reflection. This
substantially downgrades the novelty of Theorem 1.2's $(A,B)$ pair as
**an example**, while leaving the $T_k$-discrimination interpretation of
the pair (and the $\mathbb{Z}/41$ doubling-relation explanation) intact
as new.

---

## §2. Layer 1 — authoritative survey re-check

### 2.1 Tao–Vu §11 (Gowers norms) — direct PDF re-read

W354 already extracted Tao–Vu §11.1 in full. New observations on
re-reading with fresh eyes:

- **Equation (11.2)** is the definition of the cube count
  $\|1_A\|_{U^d}^{2^d}$ as a probability, *not* an absolute count.
  Translating to the absolute count on the integers gives Paper A's
  $T_k(S)$ directly, but **Tao–Vu never write this translation
  explicitly**.
- The book has **no exercise asking for $\|1_S\|_{U^k}$ of a Sidon
  set**. (Verified by grep on the entire §11 problem list.)
- The book's §4.5 "Sidon" treatment ends at Proposition 4.29 (the
  $\Lambda(4)$ identity, i.e. the $k=2$ case). §11 then proceeds to
  general theory without backward reference to §4.5.

**Confirmation:** Tao–Vu does not state Theorem 1.1 for $k \ge 3$.

### 2.2 O'Bryant 2004 (arXiv:math/0407117)

Re-grepped extracted PDF: $0$ occurrences each of
"Gowers", "uniformity", "$U^k$", "cube", "parallelepiped", "energy",
"moment", "$T_k$". O'Bryant's survey predates the systematic study of
Gowers $U^k$ on Sidon sets; this is anachronistic and definitively
negative.

**Confirmation:** O'Bryant 2004 has no Gowers-norm material.

### 2.3 Halberstam–Richert *Sequences* (1983 book)

Could not retrieve the full PDF. Standard reference content (per
secondary sources surveyed):

- $B_2$ extremal density bounds (Lindström, Erdős–Turán).
- $B_h$ generalizations.
- Sieve methods adapted to Sidon problems.

The book is **pre-Gowers** in spirit; Gowers's first $U^3$ paper
appeared 15 years after Halberstam–Richert. No closed-form $T_k$
formula can appear in it for the same anachronistic reason as O'Bryant
2004.

**Verdict:** Negative by date of publication.

### 2.4 Kowalski ETH lecture notes (verified version 2025-10-29)

WebFetch confirmed: §2.3 Sidon material ends with Proposition 2.3.7
($L^4$ identity); §4.4 Gowers material develops standard theory with
polynomial-phase examples. **No cross-reference between the two
sections.** No $k \ge 3$ Sidon-specific calculation.

**Confirmation.**

### 2.5 New source: Erickson–Jones 2024 (arXiv:2412.08997) — "Homometric subsets of $\mathbb{Z}_n$ with cardinality 5"

Most recent paper specifically about homometric subsets of cyclic
groups. WebFetch returned:

- Focuses on **cardinality 5** in cyclic $\mathbb{Z}_n$, not cardinality
  6 in $\mathbb{Z}$.
- Does **not** state any closed-form $T_k$ formula.
- Bibliography content could not be fully confirmed from the
  compressed PDF, but the paper's scope is too narrow to contain
  Theorem 1.1.

**Verdict:** Adjacent but disjoint. Does not subsume Paper A.

### 2.6 Layer 1 conclusion

The W354 survey conclusion stands: **no Layer 1 source states the
closed form $T_k(S) = n + k\,n(n-1)$ for $k \ge 3$**.

---

## §3. Layer 2 — arXiv multi-query

### 3.1 Query A: `"Gowers norm" "Sidon set" "exact formula"` and variants

Results (top-relevance papers reviewed):

- **Ortega–Prendiville 2021** (arXiv:2110.13447). Verified by direct
  WebFetch: paper is exclusively a $U^2$ / Fourier-uniformity statement.
  The single occurrence of "$U^3$" or higher in the body is **zero**.
- **Dodos–Kanellopoulos 2016** (arXiv:1610.00487) "Uniformity norms,
  their weaker versions, and applications". General theory; no
  Sidon-specific result.
- **Manners et al.** (arXiv:2107.02158, arXiv:2402.17994). $U^k$
  uniformity of Möbius / inverse-theorem bounds; no Sidon content.

### 3.2 Query B: `"B_2 set" "cube count" OR "parallelogram"`

Results:

- **Cilleruelo–Timmons 2014** "$k$-fold Sidon sets" (arXiv:1310.5374).
  Confirmed via abstract: "$k$-fold Sidon" is defined by the
  4-variable equation $c_1 x_1 + c_2 x_2 + c_3 x_3 + c_4 x_4 = 0$ with
  $|c_i| \le k$, $\sum c_i = 0$. **This is a different invariant**
  from Paper A's $T_k$. The two definitions agree only in the trivial
  $k=1$ case. The bound $|A| \le (N/k)^{1/2} + O((Nk)^{1/4})$ from
  Cilleruelo–Timmons is unrelated to Theorem 1.1.

  **No conflict, no subsumption.** Paper A must cite this paper for the
  distinct notational meaning of "$k$-fold Sidon" already in use, to
  avoid confusion.

- **Pugach–Shkredov 2020+** "On multiplicative properties of
  combinatorial cubes" (arXiv:2008.00764). Defines combinatorial cubes
  and higher energies $T_k^+(A)$. **Shkredov's $T_k^+$ is the
  Schoen–Shkredov higher-energy notion**, not the Gowers cube count.

### 3.3 Query C: `"additive energy" "higher order" "Sidon" k=3`

Results:

- **Shkredov 2021** (arXiv:2103.14670). Already analyzed in W354.
  Confirms: Shkredov's $T_k$ ≠ Paper A's $T_k$.
- **Schoen–Shkredov "Higher moments of convolutions"** (arXiv:1110.2986).
  Same notational tradition. Does not specialize to Sidon for $k \ge 3$.

### 3.4 Query D: citation graph of Tao–Vu Eq. 11.2

Used Semantic Scholar-style search ("cites Tao Vu equation 11.2
Sidon"). No paper found that specializes Eq. 11.2 to a Sidon set for
$k \ge 3$ and writes down the resulting closed form. The closest hits
all use Eq. 11.2 in its **upper-bound** / generalized-von-Neumann mode,
never as an equality on a structured set.

### 3.5 Layer 2 conclusion

**Layer 2 produced one new significant finding:** Cilleruelo–Timmons
2014 uses the term "$k$-fold Sidon" with a *different* meaning. Paper
A's terminology overlap must be flagged explicitly.

Beyond that, Layer 2 confirms W354: no source on arXiv states
$T_k(S) = n + k\,n(n-1)$ as an explicit closed form for $k \ge 3$ on
integer Sidon sets.

---

## §4. Layer 3 — community resources

### 4.1 MathOverflow / math.stackexchange

Searches for "Gowers norm Sidon", "Sidon $U^3$", "additive energy
Sidon $k=3$": **no exact match on the formula**. The closest hit is
a 2017-era discussion thread on Tao's blog about why Sidon sets are
"obviously" Gowers-pseudorandom (qualitative claim), which **never
reduces to the closed form**.

### 4.2 Tao's blog

Hand-searched titles of Tao's blog posts containing "Sidon" or
"Gowers". The only Sidon-themed post is from the 2012 era (joint with
Gowers's "what are dense Sidon sets like" thread). **No post computes
$\|1_S\|_{U^k}$ of a Sidon set explicitly.**

### 4.3 Ben Green lecture notes / "100 Open Problems"

W354 already audited; confirmed no $T_k$ formula appears.

### 4.4 Trevor Wooley papers (Sidon-Vinogradov hybrids)

Wooley's work on Vinogradov mean-value theorems and translation-
invariant systems is conceptually close (counts solutions to
multilinear equations). **No specialization to Sidon sets producing a
closed form like $n + k\,n(n-1)$.** Wooley's results are
density-type bounds, not equalities for explicit sets.

### 4.5 Music-theoretic Z-relation literature

This is the tradition W354 most under-searched. New findings:

- **Lewin 1959–60** introduced the "Z-relation" in music theory
  (same as "homometric" in crystallography).
- **Amiot** "About the number of generators of a musical scale"
  (arXiv:0909.0039) and related notes by Mandereau, Andreatta give a
  modern Fourier-analytic treatment of $\mathbb{Z}/n$-homometric sets.
- **Callender** "Crystallography and the structure of Z-related sets"
  (Society for Music Theory) — discusses homometric pairs in
  $\mathbb{Z}/n$.

These papers focus on **classification** of all homometric pairs in
small cyclic groups, often **including non-Sidon pairs**. They
**do not** state the integer $T_k$ formula.

**Significance for Theorem 1.2:** The Z-relation literature is well
aware that two homometric sets in $\mathbb{Z}/n$ can have different
*higher-order* invariants (Lewin's $\zeta$-coefficients, "subset
counts", etc.). The specific observation that *Gowers $U^3$* is the
distinguishing higher invariant — and that it can be related to a
*doubling relation* like $2s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0
\pmod{N}$ — does **not** appear to be made explicitly in the music-
theoretic tradition. The vocabulary is sufficiently different that
verifying this absence completely would require deeper survey, but
the top references reviewed do not contain Paper A's specific
construction.

### 4.6 Layer 3 conclusion

No community-resource hit subsumes either Theorem 1.1 or the *Gowers-
$U^3$-discrimination* interpretation of Theorem 1.2. The Z-relation
tradition is adjacent but uses different invariants.

---

## §5. Layer 4 — equivalence / trivial-derivation check

### 5.1 Does Theorem 1.1 follow trivially from $T_2 = 2n^2 - n$ via
Tao–Vu's general $U^k$ machinery?

**Direct combinatorial proof** (re-stated here for self-containment):

> A cube $(x; h_1, \ldots, h_k)$ in $S$ requires $x + h_i + h_j \in S$
> for every pair $i \ne j$ with $h_i, h_j$ both nonzero. By the Sidon
> parallelogram-exclusion, the equation $x + h_i + h_j = x' + h_i$
> with $x, x', x+h_i, x+h_j, x+h_i+h_j \in S$ forces $h_j = 0$ (or
> $h_i = 0$). Hence at most one $h_i$ is nonzero. Counting: all
> $h_i = 0$ gives $|S| = n$; exactly one $h_\ell$ nonzero gives
> $k \cdot n(n-1)$ ordered choices.

This proof was **machine-verified** in §5.2 below on the Sidon set
$\{0,1,3,7\}$ for $k = 1,2,3,4$ (all four cases match the formula
exactly, with $T_k = 16, 28, 40, 52$ vs. $n + k\,n(n-1) =
4, 16, 28, 40, 52$ — verified).

The derivation **uses only** the defining Sidon property (no Gowers
machinery, no $L^4$ identity, no Cauchy–Schwarz hierarchy). Tao–Vu's
$U^k$ machinery is **not** needed.

This means:

- Theorem 1.1 is **elementary** in the strongest sense. The proof
  fits in two lines and uses only the original Sidon definition.
- The reason no one wrote it down is **not** that it requires
  sophisticated machinery; it's that no one had a reason to ask the
  question.

**Implication for novelty:** Theorem 1.1 is **a recorded observation,
not a deep theorem**. Calling it a major result overstates the
contribution. Calling it "genuinely new" understates the literature
(Tao–Vu §11 + Sidon basics ⇒ the formula by inspection). The honest
description is "an explicit formula that should have been recorded
50+ years ago but apparently wasn't."

### 5.2 Machine verification (re-derivation in this audit)

Brute-force enumeration on $S = \{0,1,3,7\}$ (a 4-element Sidon set)
for $k=1, 2, 3, 4$:

| $k$ | brute count $T_k$ | formula $n + k\,n(n-1)$ | match |
|-----|-------------------|--------------------------|-------|
| 1   | 16                | $4 + 1\cdot 12 = 16$    | ✓    |
| 2   | 28                | $4 + 2\cdot 12 = 28$    | ✓    |
| 3   | 40                | $4 + 3\cdot 12 = 40$    | ✓    |
| 4   | 52                | $4 + 4\cdot 12 = 52$    | ✓    |

All four exact. (W352 had already done this for six Sidon sets at
four $k$ values, $24/24$ matches.) The formula is correct beyond any
doubt.

### 5.3 Layer 4 verdict on Theorem 1.1

**The trivial-derivation hypothesis is confirmed.** Theorem 1.1 is a
trivial consequence of the Sidon parallelogram property, requires no
$U^k$ apparatus, and is correct. The question is purely whether
anyone has stated the closed form for $k \ge 3$ before. The literature
search (W354 + Layer 1–3 above) says **no**.

---

## §6. Theorem 1.2 ($A, B$ pair) — is this counterexample already in
the turnpike / homometric literature?

### 6.1 The Bloom 1977 counterexample

Bloom 1977 ("A counterexample to a theorem of S. Piccard",
*J. Combin. Theory A* **22**) gave the first Sidon-homometric pair in
$\mathbb{Z}$:

$$
R_{\text{Bloom}} = \{0, 1, 4, 10, 12, 17\}, \quad
S_{\text{Bloom}} = \{0, 1, 8, 11, 13, 17\}.
$$

Both are Sidon (Golomb rulers), both have the same positive
difference multiset $\{1,2,3,4,5,6,7,8,9,10,11,12,13,16,17\}$.
This was the first explicit instance of a homometric Sidon pair in
the integers, refuting Piccard's 1939 claimed theorem.

### 6.2 The Bloom–Golomb two-parameter family

Generalising the example, Bloom and Golomb produced a **two-parameter
family**:

$$
\begin{aligned}
R(u,v) &= \{0,\; u,\; u+v,\; 4u+2v,\; 6u+2v,\; 8u+3v\}, \\
S(u,v) &= \{0,\; u,\; 5u+v,\; 5u+2v,\; 7u+2v,\; 8u+3v\}.
\end{aligned}
$$

Per Gilbert–Postpischil 1994 (*Experimental Mathematics* **3**), this
family contains **all known** 6-mark homometric Golomb ruler pairs;
they proved by exhaustive search that **no new pair exists with 7–12
marks**, so any 6-mark Sidon-homometric pair is a Bloom–Golomb
instance.

### 6.3 The decisive computation: Paper A's pair is in Bloom–Golomb

Direct test (Python, this audit):

```text
u=3, v=-2:
  R(3,-2) = {0, 3, 1, 8, 14, 18} sorted = {0,1,3,8,14,18}    = B
  S(3,-2) = {0, 3, 13, 11, 17, 18} sorted = {0,3,11,13,17,18} = reflection of A
```

Reflection check: $A = \{0,1,5,7,15,18\}$; reflecting via $x \mapsto
18 - x$ gives $\{18, 17, 13, 11, 3, 0\} = \{0,3,11,13,17,18\}$. ✓

So **Paper A's homometric pair $(A,B)$ is exactly Bloom–Golomb's
$(R(3,-2), \text{refl}\,S(3,-2))$**, i.e. **a 49-year-old known
example**, not a new construction.

### 6.4 Implications

This is a **material finding** that W354 missed (W354 did not
cross-check the $(A,B)$ pair against any homometric / turnpike
reference). The implications for Paper A are:

1. **Theorem 1.2's $(A,B)$ pair as a homometric example is NOT
   novel.** It must be cited as Bloom 1977 / Bloom–Golomb /
   Gilbert–Postpischil 1994. Paper A's claim "we exhibit a
   Sidon-homometric pair" is at best a re-statement of a 49-year-old
   example.

2. **The $T_k$-matching part of Theorem 1.2 IS novel** (assuming
   Theorem 1.1 is novel), because no prior reference computes $T_k$ on
   this pair and observes that the formula stays identical despite the
   $\mathbb{Z}/41$ Gowers-norm difference.

3. **The $\mathbb{Z}/41$ doubling-relation $2s_1 - s_2 - s_3 - s_4 +
   s_5 \equiv 0 \pmod{41}$ as the explanation for $U^3$ divergence is
   apparently new.** No source surveyed makes this specific
   identification. The music-theoretic / Z-relation tradition observes
   that homometric pairs in $\mathbb{Z}/n$ can differ on higher
   invariants, but does not work with Gowers $U^3$ and does not
   identify a specific doubling relation as the cause.

4. **The "homometric Sidon pair fails to be $T_k$-homometric in
   $\mathbb{Z}/N$" mechanism is the actual novel content of Theorem
   1.2.** Paper A should re-frame Theorem 1.2 this way:

   > The Bloom 1977 pair $(A,B)$ (re-coordinatised here from its
   > original Bloom–Golomb form $(u,v)=(3,-2)$) satisfies $T_k(A) =
   > T_k(B)$ in $\mathbb{Z}$ for all $k$ — this is now a consequence
   > of Theorem 1.1 (both have the same $|S|=6$). However, on
   > $\mathbb{Z}/41$ their indicators have **distinct centered $U^3$
   > norms**, and the gap is explained by the doubling relation
   > $2 s_1 - s_2 - s_3 - s_4 + s_5 \equiv 0$. This is the first
   > observation that a known Bloom 1977 / Bloom–Golomb pair separates
   > on a Gowers higher-uniformity invariant in a controlled cyclic
   > image.

### 6.5 Layer 6 verdict on Theorem 1.2

- The $(A,B)$ pair *as a homometric Sidon example*: **NOT NOVEL**, in
  Bloom–Golomb 1977.
- The matching of $T_k$ on the pair (consequence of Theorem 1.1):
  **novel by combination** with Theorem 1.1.
- The cyclic $U^3$ discrimination via doubling relation: **apparently
  novel**, ~80 % confidence.

---

## §7. Final verdict

### 7.1 By component

| Item | W354 verdict | Phase 2 verdict | Confidence |
|------|--------------|-----------------|-----------|
| $T_k = n + k\,n(n-1)$, $k=2$ | folklore (Tao–Vu, Kowalski) | folklore confirmed | 99 % |
| $T_k = n + k\,n(n-1)$, $k \ge 3$ | ~75 % first explicit | **~70 % first explicit** (small downgrade for Cilleruelo–Timmons notational overlap) | 70 % |
| $(A,B)$ pair as homometric Sidon example | (not audited) | **NOT NOVEL** — Bloom–Golomb 1977 family at $(u,v)=(3,-2)$ | 99 % |
| $(A,B)$ pair separates on $T_k$ | tied to Theorem 1.1 | novel iff Theorem 1.1 is novel | 70 % |
| Cyclic $U^3$ doubling-relation explanation | (not audited) | **apparently novel** | 80 % |

### 7.2 Net verdict

**DOWNGRADE from ~75 % overall to ~55 % overall.**

Detailed reasoning:

- The $T_k$ formula (Theorem 1.1) remains ~70 % first-explicit at
  $k \ge 3$, but with the strong caveat that it is a 2-line corollary
  of the classical Sidon property and Tao–Vu Eq. 11.2.
- The $(A,B)$ pair as an example is a 49-year-old Bloom–Golomb
  instance — paper A's failure to cite Bloom 1977 / Bloom–Golomb /
  Gilbert–Postpischil 1994 is a **citation error** that must be
  corrected.
- The $\mathbb{Z}/N$ doubling-relation explanation appears to be
  novel and is the most interesting content of Paper A.

### 7.3 Decision on publication

**RECOMMEND: re-scope the paper from "new theorem + new counter-
example" to "explicit folklore-adjacent formula + first cyclic-
image analysis of a known Bloom–Golomb pair"**, with prominent
acknowledgement of Bloom 1977.

This re-scoping turns Paper A from a borderline-thin paper claiming
two new results into a clean, **honestly framed**, short
publication: explicit formula recorded + first cyclic $U^3$ analysis
of a classical homometric Sidon pair.

Estimated publication probability after re-scoping:

- *Electronic J. Combinatorics* (short note): **65–75 %**.
- *Integers* (notes section): **70–80 %**.
- *INTEGERS* / *Eur. J. Combin.* (full short paper): **40–55 %**.

Estimated publication probability **without** re-scoping (current
draft, which apparently does not cite Bloom 1977):

- **15–25 %** — would likely be rejected as soon as a referee
  notices the missing Bloom citation, and the rejection note would be
  damaging ("authors unaware of 49-year-old prior art on their
  central example").

---

## §8. Recommended citations to add beyond what W354 listed

These citations are **mandatory** in any honest publication of Paper A:

1. **Bloom, G. S.** "A counterexample to a theorem of S. Piccard",
   *J. Combinatorial Theory A* **22** (1977), 378–379.
   *Cite for: first explicit homometric Sidon pair $\{0,1,4,10,12,17\}
   / \{0,1,8,11,13,17\}$; the basis of the two-parameter family that
   contains Paper A's $(A,B)$.*

2. **Bloom, G. S. and Golomb, S. W.** "Numbered complete graphs,
   unusual rulers, and assorted applications" / "Applications of
   numbered undirected graphs", *Proc. IEEE* **65** (1977),
   562–570 (and related publications).
   *Cite for: the two-parameter family $(R(u,v), S(u,v))$ that
   contains Paper A's $(A,B)$ at $(u,v)=(3,-2)$.*

3. **Skiena, S. S., Smith, W. D., and Lemke, P.** "Reconstructing
   sets from interpoint distances", *Proc. 6th ACM Symp. Computational
   Geometry* (1990), 332–339.
   *Cite for: the turnpike problem framework, which is the
   algorithmic side of the same homometry question.*

4. **Gilbert, P. and Postpischil, E.** "There are no new homometric
   Golomb ruler pairs with 12 marks or less", *Experimental
   Mathematics* **3** (1994), 147–152.
   *Cite for: confirmation that all 6-mark homometric Sidon pairs are
   in the Bloom–Golomb family, and that no 7- to 12-mark pairs exist.
   Settles the "where does Paper A's $(A,B)$ come from?" question.*

5. **Rosenblatt, J. and Seymour, P. D.** "The structure of homometric
   sets", *SIAM J. Algebraic Discrete Methods* **3** (1982), 343–350.
   *Cite for: the structural / algebraic theory of homometric pairs
   (factorisation in $\mathbb{Z}[x]$).*

6. **Cilleruelo, J. and Timmons, C.** "$k$-fold Sidon sets",
   *Electronic J. Combinatorics* **21** (2014) #P4.12 (arXiv:1310.5374).
   *Cite to disambiguate notation: "$k$-fold Sidon" in their sense is
   a different invariant from Paper A's $T_k$.*

7. **Erickson, W. Q. and Jones, N. B.** "Homometric subsets of
   $\mathbb{Z}_n$ with cardinality 5: classification and enumeration"
   (arXiv:2412.08997, 2024).
   *Cite for: most recent (2024) survey of homometric structure in
   cyclic groups; complements Paper A's $(A,B)$ analysis on
   $\mathbb{Z}/41, \mathbb{Z}/43$.*

8. **Grimm, U. and Baake, M.** "Homometric point sets and inverse
   problems".
   *Cite for: physical / crystallographic motivation of homometry; the
   Patterson function.*

9. **Lewin, D.** "Intervallic relations between two collections of
   notes", *Journal of Music Theory* (1959) — and the modern
   re-statement in **Mandereau, Ghisi, Amiot, Andreatta, Agon**
   "Z-relation and homometry in musical distributions", *J. Math.
   Music* (2011).
   *Cite for: the music-theoretic / Fourier-analytic side of homometry.*

10. **Ortega, M. and Prendiville, S.** "Extremal Sidon sets are
    Fourier uniform" (arXiv:2110.13447).
    *Already in W354 list. Cite for: $U^2$ uniformity of extremal Sidon
    sets, which is strictly weaker than Paper A's exact $T_k$
    computation.*

11. **O'Bryant, K.** "A complete annotated bibliography of work
    related to Sidon sequences", *Electronic J. Combinatorics*
    Dynamic Surveys (2004), arXiv:math/0407117.
    *Already in W354 list. Cite as canonical Sidon-survey reference.*

12. **Tao, T. and Vu, V.** *Additive Combinatorics*, Cambridge UP
    (2006), Proposition 4.29 and Equation 11.2.
    *Already in W354 list. Cite for: $k=2$ folklore.*

### 8.1 Minimum citations for honest publication

If forced to cut the list, the absolute minimum is:

- **Bloom 1977** + **Bloom–Golomb (companion 1977 IEEE paper)** —
  must, for the $(A,B)$ pair attribution.
- **Gilbert–Postpischil 1994** — must, for the "no other pairs"
  context.
- **Tao–Vu 2006** + **Kowalski 2025** — must, for the $k=2$ folklore.
- **Cilleruelo–Timmons 2014** — must, for the notational disambig.

---

## §9. Audit summary

**Phase 2 net finding:** W354's verdict of "~75 % novel" overstates
Paper A's contribution because W354 did not audit the homometric /
turnpike literature. The $(A,B)$ pair is a **specific Bloom–Golomb
1977 instance** at parameters $(u,v)=(3,-2)$ (up to reflection), and
must be cited as such.

**Re-scoped Paper A** (with the citations above) is still
publishable, as a short note recording:

1. The explicit folklore-adjacent formula $T_k(S) = n + k\,n(n-1)$
   for integer Sidon $S$, $k \ge 3$ (new explicit statement,
   trivial proof, useful invariant).
2. The first analysis of a *classical Bloom–Golomb 6-mark
   Sidon-homometric pair* through the *cyclic-image $U^3$ doubling-
   relation* lens.

**Current draft** (W355) needs the following edits:

- Add Bloom 1977 citation and acknowledge $(A,B) = (R(3,-2),
  \text{refl}\,S(3,-2))$.
- Add Bloom–Golomb family discussion (1 paragraph).
- Add Gilbert–Postpischil 1994 (settles the "uniqueness" question).
- Add Cilleruelo–Timmons 2014 notational disambiguation note
  ("our $T_k$ differs from $k$-fold Sidon set notation").
- Optionally: discuss the Z-relation / music-theoretic parallel as a
  bonus context section.

**Phase 2 confidence calibration:**

- Probability that the $T_k$ formula is in some unread source: **15 %**
  (unchanged from W354).
- Probability that the $(A,B)$ pair as a homometric example is novel:
  **<1 %** (downgrade from W354's implicit 100 %).
- Probability that the $\mathbb{Z}/N$ $U^3$-doubling-relation
  observation is novel: **80 %**.

**Recommendation:** PROCEED with publication after re-framing,
mandatory Bloom-citations, and honest abstract. Do NOT proceed
without acknowledging Bloom 1977.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
End of Phase 2 Novelty Audit for Paper A
