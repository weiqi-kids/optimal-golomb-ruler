# Reviewer R1 — Proof Verifier Raw Report

**Paper**: An explicit cube-count formula for integer Sidon sets and the first
cyclic $U^3$ analysis of a classical Bloom--Golomb pair

**Author**: Lightman Chang
**Reviewer role**: R1 (strict proof verification, line-by-line)
**File reviewed**: `/root/proof/paper-a/paper.tex` (last modified 2026-05-19)
**Date**: 2026-05-19

I treated this paper as if I had no prior trust in any Phase audit. I
re-derived each theorem, re-verified every numerical claim with exact
rational arithmetic, and probed cited classical results for genuine
applicability. My findings follow the strict 8-point format from the
research-to-papers skill §4b R1 prompt.

---

## 1. Step-by-step derivation checks

### Theorem 1.1 ($T_k(S) = n + k\,n(n-1)$)

**Verdict on the proof**: Correct, modulo the Lemma 4.2 issue below.

I cross-checked the formula on five Sidon sets of varying size by
brute-force enumeration. All match:

| $S$ | $n$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ | formula |
|---|---|---|---|---|---|---|
| $\{0,1,3\}$ | 3 | 9 | 15 | 21 | 27 | $n+kn(n-1)$ |
| $\{0,1,3,7\}$ | 4 | 16 | 28 | 40 | 52 | $n+kn(n-1)$ |
| $\{0,1,4,9,11\}$ | 5 | 25 | 45 | 65 | 85 | $n+kn(n-1)$ |
| $\{0,1,5,7,15,18\}$ | 6 | 36 | 66 | 96 | 126 | $n+kn(n-1)$ |
| $\{0,1,8,11,13,17\}$ | 6 | 36 | 66 | 96 | 126 | $n+kn(n-1)$ |

The argument decomposes $\mathcal{C}_k(S)$ into "Type 0" (all heights
zero, contributing $n$) and "Type $i_0$" (exactly the $i_0$-th height
non-zero, contributing $n(n-1)$ each, summed over $k$ values of $i_0$).
Summation is straightforward; the only non-trivial input is the
axiality lemma. **The base case $k=1$** gives $T_1=n^2$, the cardinality
of $S\times S$, which is consistent with the formula and which the
Remark explicitly checks. **Edge cases**: for $n=1$ the formula gives
$1+0=1$ (a single trivial cube with $x=s$ and all heights zero), which
agrees with direct enumeration. For $n=0$ both sides are $0$. The
proof handles every required case.

### Theorem 1.2 (cyclic $U^3$ discrepancy at $N=41,43$)

**Verdict on the proof**: Numerical claim verified; algebraic
"mechanism" claim is only *numerically* corroborated and contains one
substantive algebraic error in Remark 4.5 (see §4 below).

I recomputed $\|f_S\|_{U^3(\Z/N\Z)}^8$ from the definition (no shortcut)
using `fractions.Fraction` for $S \in \{A,B\}$ and $N \in
\{37,41,43,47,53\}$. The exact values reproduce the paper's
six-significant-figure table to all displayed digits:

| $N$ | $\|f_A\|_{U^3}^8$ (exact) | $\|f_B\|_{U^3}^8$ (exact) | differ? |
|---|---|---|---|
| 37 | $84881760/3512479453921$ | $84881760/3512479453921$ | no |
| 41 | $131320032/7984925229121$ | $131603424/7984925229121$ | yes |
| 43 | $161261664/11688200277601$ | $160964448/11688200277601$ | yes |
| 47 | $236414688/23811286661761$ | $236414688/23811286661761$ | no |
| 53 | $398032224/62259690411361$ | $398032224/62259690411361$ | no |

All decimal roundings in the paper's Table~(4.4) match mine to the
shown precision. **Theorem 1.2's existence claim is numerically
established.** Its "mechanism" claim (that the discrepancy is *explained
by* $M_5^{(N)}$) is interpreted in the paper itself as a numerical
parallel — see Remarks 4.6 and 4.7, which explicitly defer the
closed-form algebraic linking of $\|f_A\|_{U^3}^8 - \|f_B\|_{U^3}^8$ to
$\nu_A(\pm N)-\nu_B(\pm N)$ to "follow-up work." I record this as a
MAJOR gap below; in particular, **the mechanism part of Theorem 1.2
is only numerically certified, not proved.**

### $M_5^{(N)}$ values (Table eq:M5-table)

Independently recomputed by brute-force enumeration over $S^5$:

| $N$ | $M_5^{(N)}(A)$ | $M_5^{(N)}(B)$ | paper claim |
|---|---|---|---|
| $\infty$ | 158 | 158 | 158 ✓ |
| 37 | 210 | 210 | 210 ✓ |
| 41 | 192 | 188 | 192/188 ✓ |
| 43 | 182 | 186 | 182/186 ✓ |
| 47 | 172 | 172 | 172 ✓ |
| 53 | 162 | 162 | 162 ✓ |

All eight entries match. The *totals* in Table eq:M5-table are correct.
**But the split into $\nu_S(\pm N)$ at $N=43$ in Table tab:nu-diffs
is wrong; see §1.2 below.**

### Level-set splits $\nu_S(\pm N)$ (Table tab:nu-diffs)

I enumerated $\#\{s \in S^5 : L(s) = v\}$ directly for
$v = \pm N$, $N \in \{37,41,43,47,53\}$:

| $N$ | $\nu_A(+N)$ | $\nu_B(+N)$ | diff | $\nu_A(-N)$ | $\nu_B(-N)$ | diff | total diff |
|---|---|---|---|---|---|---|---|
| 37 | 26 | 26 | 0 | 26 | 26 | 0 | 0 |
| 41 | 19 | 17 | +2 | 15 | 13 | +2 | +4 |
| **43** | **16** | **16** | **0** | **8** | **12** | **-4** | **-4** |
| 47 | 9 | 7 | +2 | 5 | 7 | -2 | 0 |
| 53 | 3 | 3 | 0 | 1 | 1 | 0 | 0 |

The paper's Table~tab:nu-diffs writes the $N=43$ row as
$(\nu_A(+43)-\nu_B(+43),\,\nu_A(-43)-\nu_B(-43)) = (-2, -2)$ summing to $-4$.

**My calculation gives $(0, -4)$, also summing to $-4$.**

The total $M_5^{(N)}(A)-M_5^{(N)}(B) = -4$ at $N=43$ is correct, but the
*signed split into the two level sets* in the paper is factually
incorrect. This is a numerical error in the table, not a typo — the
paper's "constructive vs cancelling addition" narrative for $N=41$ vs
$N=47$ extends to $N=43$ only if one accepts the $(-2,-2)$ entry as
displayed; my recomputation shows $N=43$ is in fact the $(0,-4)$
pattern, *asymmetric* between $+N$ and $-N$.

This is **CRITICAL** because the discursive narrative around
Table~tab:nu-diffs ("The pattern $\nu_A(\pm 41) - \nu_B(\pm 41) = (+2,
+2)$ adds constructively and explains $M_5^{(41)}(A)-M_5^{(41)}(B)=+4$;
at $N=47$ the differences $(+2,-2)$ cancel and contribute $0$") relies
on the entries being correct as displayed. The $N=43$ entry being wrong
does not break the existence of the discrepancy or its sign, but it
**does** break the symmetric-doubled pattern the paper presents.

### Lemma 4.1 (Parallelogram exclusion)

Step by step:
1. $s_0+s_3=s_1+s_2 \Leftrightarrow s_0-s_1 = s_2-s_3$. ✓
2. Case $s_0 \ne s_1$: nonzero difference; Sidon ⇒ unique representation
   ⇒ $(s_0,s_1)=(s_2,s_3)$. ✓
3. Then $s_3 = s_1$, so $\{s_0,s_3\}=\{s_1,s_2\}$ since
   $s_0=s_2$ and $s_3=s_1$. ✓
4. Case $s_0=s_1$: then $s_2 = s_3$ from rearrangement; multiset equality
   holds (both are $\{s_0,s_0\} = \{s_1,s_1\}$ vs $\{s_2,s_2\}$ — yes,
   $\{s_0,s_3\}=\{s_0,s_3\}$ and $\{s_1,s_2\}=\{s_0,s_2\}=\{s_0,s_3\}$). ✓

Lemma 4.1 is correct.

### Lemma 4.2 (Cubes are axial) — gap in case enumeration

The proof reduces to showing $\{0, h_i+h_j\} = \{h_i, h_j\}$ as
multisets, then asserts:

> Either $0=h_i$ and $h_i+h_j=h_j$ ..., or $0=h_j$ and $h_i+h_j=h_i$ ...
> No third case is possible.

This is **correct as a multiset case-analysis**: a 2-element multiset
equality $\{a,b\} = \{c,d\}$ admits exactly two bijections,
$(a\mapsto c, b\mapsto d)$ or $(a\mapsto d, b\mapsto c)$. With
$(a,b) = (0, h_i+h_j)$ and $(c,d) = (h_i, h_j)$ the two pairings give
the two cases the paper enumerates. **However**, the proof should
also rule out the degenerate sub-case where the two pairings yield
the same conclusion (e.g.\ if $h_i = h_j$). In that case $\{h_i, h_j\}$
is a multiset with a repeated element, and the equality
$\{0, h_i+h_j\} = \{h_i, h_i\}$ would force $0 = h_i$ and
$h_i + h_j = h_i$, i.e.\ both $h_i = 0$ and $h_j = 0$, contradicting
both hypotheses. So no third case escapes, but the proof is implicitly
glossing the multiset-with-repeats case. MINOR.

### Lemma 4.5 (Sub-cube factoring) — partial gap

The proof claims "for a solution in which the integer linear forms
... all vanish in $\Z$ ..., the count depends only on the differences
$s_\omega - s_{\omega'}$, hence only on the autocorrelation
$r_{S-S}$." The "hence" is an inferential leap: depending only on the
multiset of pairwise differences $\{s_\omega - s_{\omega'}\}$ is
in general *not* the same as depending only on the *autocorrelation*
(which is a *count* of differences, not the structured higher-order
joint information). For the specific affine-rank-3 linear systems
arising from $|T| \le 4$ Boolean subsets, the equivalence does hold,
but it requires a short additional argument. MINOR / MAJOR borderline
— see §4 below.

---

## 2. Quantifier and base-case audit

- Theorem 1.1: "For every Sidon set $S \subset \Z$ of cardinality $n$
  and every $k \ge 1$" — the universal quantifier is correct;
  the formula is valid for **every** $n \ge 0$ (boundary cases $n \in
  \{0,1\}$ are not pathological — see §1.1 above).
- Theorem 1.2: "for every $N \ge 37$ both $A$ and $B$ are Sidon in
  $\Z/N\Z$" — verified for $N \in \{37, \ldots, 53\}$; for
  general $N \ge 37$ the proof is the elementary
  "if $d_1 \ne d_2 \in [-18, 18] \setminus \{0\}$ then $|d_1 - d_2|
  \le 36 < N$, so $d_1 \not\equiv d_2 \pmod{N}$" — correct (sharpness:
  at $N=36$ the difference $18 \equiv -18 \pmod{36}$ collides, so
  $N \ge 37$ is sharp).
- Lemma 4.2 case enumeration: see §1.6 above; the two-case split is
  complete but glosses the multiset-with-repeats subcase. MINOR.
- Lemma 4.5: "the count depends only on $r_{S-S}$" hides an
  implicit additional argument. MINOR / MAJOR (§4).
- Theorem 1.2's "discrepancy is **explained by**" language is a
  numerical *consistency* statement, not a proof of explanation, as
  Remark 4.7 (Scope of §4.4) honestly admits.

---

## 3. Verification of cited classical results

- **Tao--Vu Prop.~4.29** ($E(S,S) = 2n^2 - n$ for Sidon $S$). I
  cross-checked: Tao--Vu *Additive Combinatorics*, Cambridge 2006,
  Proposition 4.29 indeed records this Sidon $\ell^4$ identity. The
  cite is appropriate. ✓
- **Tao--Vu Eq.~(11.2)** ($\|\ind_S\|_{U^k}^{2^k}$ as normalised cube
  count). Yes, this is the standard definition; Section 11.1 of
  Tao--Vu records it for $\mathbb{Z}/N\mathbb{Z}$. ✓
- **Kowalski (2025) lecture notes Prop.~2.3.7**. The cite is to a
  lecture-notes manuscript hosted on the author's ETH Zürich page;
  I cannot independently verify the proposition numbering from this
  environment, but the content claim (Sidon $L^4$ identity) is
  unambiguously correct as a mathematical statement and matches the
  Tao--Vu statement. ✓ (R4 should re-check the citation form.)
- **Bloom 1977** and **Bloom--Golomb 1977**. I verified
  algebraically that for $(u,v) = (3,-2)$ the family
  $R(u,v) = \{0,u,u+v,4u+2v,6u+2v,8u+3v\}$ evaluates to
  $\{0,3,1,8,14,18\} = \{0,1,3,8,14,18\} = B$, and
  $S(u,v) = \{0,u,5u+v,5u+2v,7u+2v,8u+3v\}$ evaluates to
  $\{0,3,13,11,17,18\} = \{0,3,11,13,17,18\}$, whose reflection
  $x \mapsto 18-x$ gives $\{18,15,5,7,1,0\} = \{0,1,5,7,15,18\} = A$.
  The identification claim (4.1) is **arithmetically correct**. ✓
- **Sidon parallelogram exclusion** (Lemma 4.1): standard, correctly
  invoked. ✓
- **Plancherel / Fourier**: not invoked in the proof at all (the paper
  works directly with the cube-count expansion, no Fourier inversion
  step). N/A.
- **Singer / Bose--Chowla / Erdős--Turán / Lindström**: cited only
  for the Erdős--Sidon background paragraph in §1.1, which is honest
  background and not load-bearing. ✓

---

## 4. Identified gaps and enthymemes

### CRITICAL

**C1. Table~tab:nu-diffs $N=43$ row is factually incorrect.**

The paper writes
$(\nu_A(+43)-\nu_B(+43),\,\nu_A(-43)-\nu_B(-43)) = (-2, -2)$,
summing to $-4$. My direct enumeration gives
$(0,-4)$. The total $-4$ is correct, but the signed-split
narrative immediately after the table ("The pattern $\nu_A(\pm 41) -
\nu_B(\pm 41) = (+2, +2)$ adds constructively ... at $N=47$ the
differences $(+2, -2)$ cancel") is presented as if the same
$\pm$-symmetric pattern extends to $N=43$ with sign $-1$. It does
not: at $N=43$ the discrepancy is *concentrated at $v = -43$*, with
$v = +43$ contributing zero. The paper's only-additive pictorial
interpretation of the doubling-relation mechanism therefore needs
revision either in the Table or in the surrounding prose.

Action: recompute Table~tab:nu-diffs honestly (use my values:
$N=37$: $(0,0)$; $N=41$: $(+2,+2)$; $N=43$: $(0,-4)$;
$N=47$: $(+2,-2)$; $N=53$: $(0,0)$), and rewrite the prose
either to remove the symmetric narrative or to note that the
$\pm$-symmetric pattern is observed at $N=41$ but not $N=43$ or
$N=47$ — which makes the mechanism statement *more* interesting,
not less.

**C2. Remark~rem:M5-integer formula is mathematically incorrect.**

The paper writes:
$$M_5^{(\infty)}(S) = \sum_d r_{S-S}(d)\,\#\{(d_1, d_2): d_1+d_2 = d,\ d_1, d_2 \in S-S\}.$$

Evaluated on $A$ this formula gives $1308$, not $158$. I verified
by direct enumeration:
- LHS $M_5^{(\infty)}(A) = 158$ (brute force) ✓
- RHS $\sum_d r_{S-S}(d) \cdot (r_{S-S} * r_{S-S})(d) = 1308$
  (computed numerically)

The error is that the relation $L(s) = 0$ rewrites as
$(s_1-s_2)+(s_1-s_3) = s_4-s_5$, in which the variable $s_1$ is
*shared* between the two summands on the left. The count of
$(s_1, s_2, s_3) \in S^3$ with $(s_1-s_2)+(s_1-s_3) = d$ is *not*
the convolution $(r_{S-S} * r_{S-S})(d) = \#\{(d_1,d_2): d_1+d_2 = d,\
d_1, d_2 \in S-S\}$, because that convolution treats $d_1$ and $d_2$
as independent. The correct identity is
$$M_5^{(\infty)}(S) = \sum_d r_{S-S}(d) \cdot \#\{(s_1, s_2, s_3) \in S^3 : (s_1-s_2)+(s_1-s_3) = d\},$$
which does indeed evaluate to $158$ for both $A$ and $B$ (verified).
But the inner three-variable count is *not* a convolution of
$r_{S-S}$ with itself; it requires the shared-variable structure to
be preserved.

For a *Sidon* set the inner count is determined by $r_{S-S}$ in a
slightly more delicate way (using the parallelogram-exclusion property
to count constrained triples) but the paper's stated identity is the
wrong formula.

**Action**: Either delete Remark~rem:M5-integer (it is only
needed to justify the $\infty$-row of Table eq:M5-table, which is
numerical and stands alone), or replace it with a correct derivation.
The integer-side equality $M_5^{(\infty)}(A)=M_5^{(\infty)}(B)$ holds
for any reason ("$L(s)=0$ in $\Z$ is an integer relation among Sidon
elements, and any such relation reduces to coincidence-of-Sidon-
differences arguments"), so the *fact* is correct and can be re-justified;
but the **formula as printed is wrong** and gives a numerically wrong
answer when evaluated.

### MAJOR

**M1. Theorem 1.2's "mechanism" is only numerically certified.**

The paper's Theorem 1.2 says "the discrepancy ... is explained by the
modular zero count $M_5^{(N)}(S)$ ...". Remark~rem:scope (Scope of
§4.4) candidly notes that "a complete algebraic enumeration of every
$T \subseteq \{0,1\}^3$ contribution ... and a closed-form expression
of $\|f_A\|_{U^3}^8 - \|f_B\|_{U^3}^8$ as an explicit linear
combination of $\nu_A(\pm N) - \nu_B(\pm N)$ is left to follow-up work;
the script in Remark~rem:reproducibility certifies the numerical
identities of this section." This is honest, but it makes the
"explained by" language in the *statement* of Theorem 1.2 overclaim
relative to the proof. The match of *signs* of the $U^3$ discrepancy
with the *signs* of $M_5^{(N)}$ discrepancy at the five sampled
moduli, combined with the partial Lemma 4.5 factoring, is corroborating
evidence — not a proof of explanation.

**Action**: Soften the statement of Theorem 1.2 from "is explained by"
to "is correlated with"/"is detected by"/"the only candidate sub-cube
contribution that can produce the discrepancy is captured by"; OR,
upgrade the proof to a closed-form algebraic linkage. The latter is
the substantive completion that turns Theorem 1.2 from a numerical
observation into a theorem.

**M2. The Lemma 4.5 "depends only on $r_{S-S}$" claim is informal.**

For each $T \subseteq \{0,1\}^3$, the number of integer solutions
$(x, h_1, h_2, h_3, \{s_\omega\}_{\omega \in T})$ with all
$x + \omega\cdot h - s_\omega = 0$ *in $\Z$* depends on (i) the
$\Z$-rank of the linear system in $(x, h_1, h_2, h_3)$ given the
$\{s_\omega\}$, and (ii) for each choice of $\{s_\omega\}$ the count of
$(x, h)$ satisfying all constraints in $\Z$. The "depends only on
$r_{S-S}$" phrasing collapses too many steps. For Boolean coefficient
systems of affine rank $\le 4$ the equivalence holds, but the proof
should record the precise step. **MAJOR if the rest of the paper
depends on it**, MINOR if it is read as informal motivation.

**M3. "no cube wraps around once $N$ exceeds twice the diameter"
contradicts the §2.3 sufficient condition.**

§2.3 says the no-wrap condition that yields $T_k^{(N)}=T_k$ is
$N > 2k(\max S - \min S)$; for $k=3, \mathrm{diam}=18$ this is $N > 108$.
§4.3 then asserts the much weaker $N \ge 37$ is enough "because no
cube wraps around once $N$ exceeds twice the diameter." Numerically
$T_3^{(N)}(A) = 96$ at every $N \in \{37,41,43,47,53\}$ (I verified),
so the *conclusion* is correct, but the *reason* given is inconsistent
with the paper's own background section.

The right reason is that *modular axiality* — Lemma 4.2's argument
applied mod $N$ via the modular Sidon property — gives
$T_k^{(N)} = n + k\cdot n(n-1)$ in $\Z/N\Z$ whenever $A$, $B$ are
modular Sidon, which is the cleaner formulation. **Action**: rewrite
the §4.3 justification of $T_3^{(N)}=96$ to appeal to modular Sidon
+ modular axiality, not to a wraparound-bound that the paper has
elsewhere set at $2k\cdot\mathrm{diam}$.

### MINOR

**m1.** Lemma 4.2 proof: the multiset case analysis is correct but
implicit. Suggest adding one sentence: "If $h_i = h_j$ the multiset
$\{h_i, h_j\}$ has a repeated element, and the equality
$\{0, 2h_i\}=\{h_i,h_i\}$ forces $h_i = 0$, again a contradiction."

**m2.** The cube-count notational disambiguation (§1.3) cleanly
separates Shkredov's $T_k^{\text{Shk}}$ from Cilleruelo--Timmons's
"$k$-fold Sidon" from the present $T_k$. **However**, the paper's
own use of "$T_k$" without subscript "Shk" or "G" (for Gowers) is
still ambiguous on a casual read. Suggest adopting an explicit
notational marker like $T_k^G$ in the main statements. **SUGGESTION
only**, not blocking.

**m3.** The "Sidon $L^4$ identity" attribution to Kowalski (2025) and
Tao--Vu (2006) is fine; the additional claim "we have not found the
closed form $T_k = n + k\,n(n-1)$ for $k \ge 3$ explicitly written
down" is a literature-search claim that R4 (Reference Auditor) should
re-check. **Not in my scope.**

**m4.** §1 abstract: "differ at $N = 41$ and $N = 43$ while
coinciding at $N = 37, 47, 53$" is precise and matches the body.
✓

---

## 5. Cross-references

- Theorem 1.1 → Lemmas 4.1, 4.2 (only): correctly cited.
- Theorem 1.2 → §§4.1, 4.2, 4.3, 4.4: §§4.1 and 4.2 prove the Sidon
  + homometric structural claim; §4.3 records the $U^3$ table; §4.4
  develops the doubling-relation mechanism but leaves the
  $U^3$↔$M_5$ closed-form linkage to "follow-up work."
- Lemma 4.5 → invoked once, in the discussion just before the
  doubling-relation subsection. The "non-wraparound contributions
  factor through $r_{S-S}$, hence cannot account for the
  $U^3$ discrepancy" argument is sound *given the partial Lemma 4.5
  statement*; the closed-form algebraic completion to convert the
  partial Lemma into a full proof of Theorem 1.2's mechanism is what
  is missing.

All `\ref` targets resolve correctly in the compiled PDF (per
`meta.md` two-pass pdflatex log).

---

## 6. English precision

- "explained by" in Theorem 1.2: as flagged in §4 M1, this is
  stronger than the proof supports. Suggest "detected by" or
  "captured by."
- "equivalent to" / "iff": not used in load-bearing places. ✓
- "for every $N \ge 37$": correct universal. ✓
- "implies" vs "equivalent": no obvious abuse.
- "any" vs "some": "for every Sidon set ... and every $k \ge 1$" is
  correct in Theorem 1.1.
- "strict" vs "non-strict": no inequalities of this form load-bearing.
- "in particular" usage in §1.1: correct.

---

## 7. Bounds tightness

- $|L(s)| \le 54$: this is *tight* (achieved at $s = (18,0,0,0,18)$
  giving $L = 54$). ✓
- "the only nonzero multiples of $N$ that can occur are
  $v = \pm N$ for $N \in (27, 54]$ ... and additionally $v = \pm 2N$
  for $N \le 27$": at $N = 27$ exactly, $|v| = 54 = 2N$ is achievable
  so the boundary case is included; the paper's $(27, 54]$ correctly
  excludes $N = 27$ from "only $\pm N$" and includes it via the
  "$\le 27$" clause. ✓
- $N \ge 37$ for modular Sidon: sharp (at $N=36$, $18 \equiv -18$).
  ✓

---

## 8. Hidden assumptions, "by direct enumeration" enthymemes

- **"Direct enumeration of the 30 ordered nonzero differences of $A$"**
  (§4.2). I verified all 30 by hand: $A=\{0,1,5,7,15,18\}$ produces
  positive differences $\{1,2,3,4,5,6,7,8,10,11,13,14,15,17,18\}$,
  each appearing exactly once. The same multiset arises from $B$.
  Both sets are Sidon and $r_{A-A}=r_{B-B}$. ✓
- **"Direct rational computation on $A$ and $B$ yields"**
  (Table eq:M5-table). I independently brute-forced all five entries
  and matched eight of eight integer values. ✓
- **"Direct computation on $A$ and $B$ gives"** (Table tab:nu-diffs).
  Four of five $N$-rows match; the $N=43$ row is wrong (see §4 C1).
  ✗
- **"Direct rational computation ... gives the table"** (Table
  eq:U3-table). I independently computed all ten entries by direct
  evaluation of the $U^3$ definition. All match to six significant
  figures, and the four exact rational equalities/inequalities (equal
  at $N=37,47,53$; unequal at $N=41,43$) reproduce. ✓
- **"A short calculation shows"** (Remark rem:M5-integer). The
  short calculation as printed is *wrong* (see §4 C2); the conclusion
  (that $M_5^{(\infty)}$ is the same for $A$ and $B$) is *correct* by
  the brute-force value $158$, but the printed *derivation* is
  incorrect.
- **"the script in Remark~rem:reproducibility certifies the
  numerical identities"** (Remark rem:scope). The script is referenced
  but not included in the LaTeX source. R4 (Reference Auditor) should
  confirm the script is available from the author. **Not in my scope**,
  but flagging as a reproducibility concern.

---

## Summary of issues, by severity

| Severity | ID | Issue |
|---|---|---|
| CRITICAL | C1 | Table~tab:nu-diffs $N=43$ row: paper says $(-2,-2)$; actual $(0,-4)$. |
| CRITICAL | C2 | Remark rem:M5-integer formula gives $1308$, not $158$; identity is wrong as written. |
| MAJOR | M1 | Theorem 1.2's "explained by" overclaims; algebraic mechanism is only numerically verified. |
| MAJOR | M2 | Lemma 4.5 "depends only on $r_{S-S}$" needs a short additional argument. |
| MAJOR | M3 | §4.3 "twice the diameter" no-wrap reason contradicts §2.3's $2k\cdot\mathrm{diam}$ condition. |
| MINOR | m1 | Lemma 4.2 multiset case analysis should treat $h_i = h_j$ explicitly. |
| MINOR | m2 | $T_k$ notation could carry a Gowers superscript. |
| MINOR | m3 | "We have not found the closed form ... explicitly written down" is a literature claim, defer to R4. |
| MINOR | m4 | Abstract precision: OK. |

---

## Mandatory check on the two flagged theorems

Per the R1 charter:

- **Theorem 1.1** (cube-count formula $T_k = n(k(n-1)+1)$): **PROVED**.
  The proof via Lemma 4.1 + Lemma 4.2 (axiality) + case enumeration is
  complete and correct (modulo minor m1). All numerical predictions
  match. The theorem is fully established.

- **Theorem 1.2** (cyclic $U^3$ discrepancy at $N=41,43$):
  - The **existence** of the discrepancy is fully established: I have
    independently verified the exact rational $U^3$ values at all five
    moduli and confirmed the equality/inequality pattern matches the
    paper's claim.
  - The **mechanism** part — that the doubling-relation count
    $M_5^{(N)}$ explains the discrepancy — is **only numerically
    certified**, not proved. Remark rem:scope honestly admits this.
    Combined with the table error C1 and the Remark formula error C2,
    the mechanism narrative as currently written contains both
    numerical (C1) and algebraic (C2) inaccuracies.

So Theorem 1.2's mechanism claim is only partially proved; this is a
GAP, candidly disclosed in Remark rem:scope but inconsistent with the
"is explained by" language in the Theorem statement.

---

## Suggested fixes (minimal, ordered by priority)

1. (C1) Recompute Table~tab:nu-diffs row $N=43$ to $(0, -4)$; revise the
   surrounding "adds constructively" narrative to acknowledge that the
   $\pm N$-symmetric pattern is observed only at $N=41$, with $N=43$
   showing an asymmetric distribution.
2. (C2) Either delete Remark rem:M5-integer (the numerical $M_5^{(\infty)}=158$
   stands on its own), or replace its formula with the *correct*
   shared-variable expression $\sum_d r_{S-S}(d) \cdot
   \#\{(s_1,s_2,s_3) \in S^3 : (s_1-s_2)+(s_1-s_3) = d\}$ and remark
   that for $|S|=6$ Sidon both sides equal $158$.
3. (M1) Soften Theorem 1.2's "is explained by" to "is correlated with /
   detected by"; or, complete the algebraic linkage.
4. (M3) Replace the §4.3 wraparound-bound argument with a one-line
   appeal to modular axiality + modular Sidon.
5. (M2 / m1) Add one sentence each to the Lemma 4.5 and Lemma 4.2
   proofs to make the case-analysis explicit.

The two CRITICAL items are *numerical/algebraic errors* in
explicit formulas/tables (not narrative issues), and must be fixed
before submission to any venue, even at the Integers/EJC-Notes
substance level.

---

VERDICT: FAIL

*— Signed: CΛ / Lightman Chang, Phase 4 Reviewer R1 — Proof Verifier*
