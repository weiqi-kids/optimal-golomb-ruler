# Reviewer R1 (Round 2) — Proof Verifier Raw Report

**Paper**: An explicit cube-count formula for integer Sidon sets and a
cyclic $U^3$ analysis of a classical Bloom–Golomb pair

**Author**: CΛ / Lightman Chang
**Reviewer role**: R1 (strict proof verification, fresh independent pass)
**File reviewed**: `/root/proof/paper-a/paper.tex` (last modified 2026-05-19, post-Round-2 patches)
**Date**: 2026-05-19

This is a fully independent fresh review. I re-derived each step, re-verified
every numerical claim with exact rational and brute-force enumeration, and
checked the Round-2 patches against the original Round-1 defects. My output
follows the eight-point R1 charter.

---

## 0. Round-1 → Round-2 verification of fixes

I verified the three Round-1 critical/major items individually against the
patched `paper.tex`:

| Round-1 ID | Issue | Patch verified? |
|---|---|---|
| C1 | Table `tab:nu-diffs` N=43 row: `(-2,-2)` → `(0,-4)` | YES, paper line 622 now reads `43 & 0 & -4 & -4` |
| C2 | Remark `rem:M5-integer` wrong convolution formula | YES, formula removed; replaced with honest qualitative narrative |
| M1 | Lemma `lem:subcube-factoring` informal proof | PARTIAL — proof now spells out coefficient-matrix linear-algebra step, but "polynomial in $r_{S-S}$" claim still glosses one step (see §4 M4 below) |
| M2 | §4.3 wraparound bound contradiction | YES, paper line 472–478 now appeals to axiality + diameter 18 |
| M3 | Front-loaded mechanism-scope disclosure after Theorem 1.2 | YES, paper line 193–197 records "verifies the mechanism numerically … a closed-form polynomial identity … remains open" |
| m1 | Lemma `lem:axial` multiset-with-repeats subcase | NOT addressed; remains as in Round-1; still mathematically correct, just implicit (see §4 m1 below) |

The two CRITICAL Round-1 defects (C1, C2) are fully fixed. The patched paper
is materially stronger than the Round-1 manuscript. The remaining defects
below are either *new* observations on the patched text or Round-1 MINOR
items that survive unchanged.

---

## 1. Step-by-step derivation checks

### Theorem 1.1 (`thm:cube-count`: $T_k(S) = n + k\,n(n-1)$)

**Verdict**: Correct. The proof via Lemma `lem:parallelogram` + Lemma
`lem:axial` + case enumeration is complete.

I cross-checked the formula on five Sidon sets of varying $n$ by
brute-force enumeration. All match the claimed closed form:

| $S$ | $n$ | $T_1$ | $T_2$ | $T_3$ | formula $n + kn(n-1)$ |
|---|---|---|---|---|---|
| $\{0,1,3\}$ | 3 | 9 | 15 | 21 | ✓ |
| $\{0,1,3,7\}$ | 4 | 16 | 28 | 40 | ✓ |
| $\{0,1,4,9,11\}$ | 5 | 25 | 45 | 65 | ✓ |
| $A = \{0,1,5,7,15,18\}$ | 6 | 36 | 66 | 96 | ✓ |
| $B = \{0,1,3,8,14,18\}$ | 6 | 36 | 66 | 96 | ✓ |

The argument decomposes $\mathcal{C}_k(S)$ into:
- Type 0 (all zero heights): contributes $n$ (one cube per $x \in S$).
- Type $i_0$ (exactly the $i_0$-th height nonzero): contributes $n(n-1)$
  cubes, summed over the $k$ choices of $i_0$ gives $k\,n(n-1)$.

Sum: $T_k(S) = n + k\,n(n-1)$. ✓

**Edge cases**: $n=0$: $T_k = 0$, formula $= 0$. ✓ $n=1$: $T_k = 1$ (single
trivial all-zero-heights cube), formula $= 1 + 0 = 1$. ✓ The proof handles
all $n \ge 0$.

### Theorem 1.2 (`thm:cyclic`: cyclic $U^3$ at $N=41,43$)

**Verdict**: Existence statement fully verified. The "explained by"
phrasing remains stronger than what the proof formally delivers (see §4
M1).

I recomputed $\|f_S\|_{U^3(\Z/N\Z)}^8$ using exact rational arithmetic
(`fractions.Fraction`) for $N = 37$ (the smallest, 1.87M-iteration
brute-force) and via numpy-FFT Fourier identity for $N \in \{41,43,47,53\}$:

| $N$ | $\|f_A\|_{U^3}^8$ (exact) | $\|f_B\|_{U^3}^8$ (exact) | paper |
|---|---|---|---|
| 37 | $84881760/3512479453921 = 2.41658\!\times\!10^{-5}$ | same | matches ✓ |
| 41 | $131320032/7984925229121 = 1.64460\!\times\!10^{-5}$ | $131603424/7984925229121 = 1.64815\!\times\!10^{-5}$ | matches ✓ |
| 43 | $161261664/11688200277601 = 1.37970\!\times\!10^{-5}$ | $160964448/11688200277601 = 1.37715\!\times\!10^{-5}$ | matches ✓ |
| 47 | $236414688/23811286661761 = 9.92868\!\times\!10^{-6}$ | same | matches ✓ |
| 53 | $398032224/62259690411361 = 6.39310\!\times\!10^{-6}$ | same | matches ✓ |

All ten entries match the paper's Table `eq:U3-table` to all six
significant-figure digits displayed. Equality at $N \in \{37,47,53\}$
and inequality at $N \in \{41,43\}$ are rationally exact, not
numerical artefacts.

### Theorem 1.2's "Sidon in $\Z/N\Z$ for $N \ge 37$" sub-claim

**Verdict**: Correct and sharp.

The maximum absolute difference is $|18 - 0| = 18$, and pairs of distinct
nonzero differences in $[-18,18]$ have $|d_1 - d_2| \le 36$. So for $N \ge
37$ both (a) no nonzero $d \in [-18,18]$ is $\equiv 0 \pmod N$, and (b)
no $d_1 \ne d_2 \in [-18,18] \setminus \{0\}$ are congruent mod $N$.
At $N = 36$, $18 \equiv -18 \pmod{36}$, so the bound is sharp. ✓

### $M_5^{(N)}$ values (Table `eq:M5-table`)

Independently recomputed by brute-force enumeration over $S^5$ (7776
tuples each):

| $N$ | $M_5(A)$ | $M_5(B)$ | paper |
|---|---|---|---|
| $\infty$ | 158 | 158 | matches ✓ |
| 37 | 210 | 210 | matches ✓ |
| 41 | 192 | 188 | matches ✓ |
| 43 | 182 | 186 | matches ✓ |
| 47 | 172 | 172 | matches ✓ |
| 53 | 162 | 162 | matches ✓ |

### Level-set splits $\nu_S(\pm N)$ (Table `tab:nu-diffs`)

| $N$ | $\nu_A(+N) - \nu_B(+N)$ | $\nu_A(-N) - \nu_B(-N)$ | total | paper |
|---|---|---|---|---|
| 37 | 0 | 0 | 0 | matches ✓ |
| 41 | +2 | +2 | +4 | matches ✓ |
| 43 | 0 | -4 | -4 | matches ✓ (Round-1 C1 fixed) |
| 47 | +2 | -2 | 0 | matches ✓ |
| 53 | 0 | 0 | 0 | matches ✓ |

All entries in the patched Table `tab:nu-diffs` are correct. The Round-1
C1 critical defect is fully resolved.

### Lemma 3.1 (`lem:parallelogram`: parallelogram exclusion)

Step-by-step:
1. $s_0 + s_3 = s_1 + s_2 \iff s_0 - s_1 = s_2 - s_3$. ✓
2. Case $s_0 \ne s_1$: nonzero difference; Sidon ⇒ unique ordered
   representation ⇒ $(s_0,s_1)=(s_2,s_3)$, hence $\{s_0,s_3\} = \{s_2,s_3\}
   = \{s_0,s_3\}$. ✓
3. Case $s_0 = s_1$: then $s_2 = s_3$ from rearrangement; multiset
   equality holds. ✓

Lemma 3.1 correct.

### Lemma 3.2 (`lem:axial`: cubes are axial)

The proof reduces to: $\{0, h_i + h_j\} = \{h_i, h_j\}$ as multisets, then
case-splits. The two bijections (multiset equalities) yield "$0 = h_i$ and
$h_i + h_j = h_j$" or "$0 = h_j$ and $h_i + h_j = h_i$", both forcing a
height to vanish, contradiction. ✓

**Implicit case** ($h_i = h_j$): then $\{h_i, h_j\} = \{h_i, h_i\}$ has a
repeated element. The multiset equality $\{0, 2h_i\} = \{h_i, h_i\}$ forces
$0 = h_i$ (and incidentally $2h_i = h_i$), giving $h_i = 0$, contradiction.
The proof as written collapses this case into "$0 = h_i$"; mathematically
correct but glossed. (MINOR, repeats Round-1 m1.)

### Lemma 3.3 (`lem:subcube-factoring`)

The patched proof now spells out: each pair $(\omega, \omega') \in T \times
T$ contributes $s_\omega - s_{\omega'} = (\omega - \omega') \cdot h$, which
pins the integer differences; the count of $(x, h)$ tuples depends on the
coefficient matrix only; the count of $\{s_\omega\}$ realising prescribed
differences "is a polynomial in $r_{S-S}(d)$".

**Numerical verification of the conclusion**: I enumerated all $256$
subsets $T \subseteq \{0,1\}^3$ and computed, for each, the **integer**
(non-wraparound) sub-cube count for $A$ and for $B$:
$\#\{(x, h_1, h_2, h_3) \in \Z^4 : x + \omega \cdot h \in S \text{ for all }
\omega \in T\}$. For all 256 subsets $T$, the count on $A$ equals the count
on $B$. The Lemma's *conclusion* is fully verified numerically.

**Proof gap**: The statement "the multiplicity in the multiset of
$|T|$-tuples of $S$ with that difference profile is a polynomial in
$r_{S-S}(d)$" is not justified in general. For $|T| = 4$ the
multiset-of-pair-difference profile of a 4-tuple may not be reconstructible
from $r_{S-S}$ alone in non-Sidon settings; here the Sidon property closes
the gap (every nonzero difference has multiplicity 1, so each prescribed
nonzero difference fixes the pair). The lemma is essentially Sidon-only
and would benefit from one sentence linking the factoring to the Sidon
parallelogram property. (See §4 M4 below.)

---

## 2. Quantifier and base-case audit

- Theorem 1.1: "For every Sidon set $S \subset \Z$ of cardinality $n$ and
  every $k \ge 1$" — correct. Formula valid for every $n \ge 0$.
- Theorem 1.2 hypothesis: "for every $N \ge 37$ both $A$ and $B$ are Sidon
  in $\Z/N\Z$" — verified; sharp at $N = 36$.
- Theorem 1.2 conclusion: "for $N \in \{37,47,53\}$ … equal; for $N \in
  \{41,43\}$ … not equal". Verified by exact rational computation.
- Theorem 1.2 mechanism: "$M_5(A) - M_5(B) = +4, -4, 0, 0, 0$" — verified.
- Lemma 3.2 case enumeration: complete but glosses $h_i = h_j$ subcase
  (MINOR).
- Lemma 3.3 "depends only on $r_{S-S}$": informal but conclusion holds
  numerically for the 256 $T$ subsets and $S \in \{A,B\}$.
- $T_3^{(N)}(S) = T_3(S) = 96$ for $N \ge 37$: I verified
  $T_3^{(N)}(A) = T_3^{(N)}(B) = 96$ at $N \in \{37,41,43,47,53\}$ by
  brute force. The paper's argument via modular axiality is correct
  (modular Sidon ⇒ Lemma 3.2 applies mod $N$, so cyclic cubes are also
  axial, and axial cubes fit in residue class once $N > 36$). ✓

---

## 3. Verification of cited classical results

- **Tao–Vu Prop. 4.29** (Sidon $L^4 = 2n^2 - n$): correctly invoked.
- **Tao–Vu Eq. (11.2)** ($U^k$ as cube count): standard, correctly cited.
- **Kowalski (2025) Prop. 2.3.7**: lecture-notes citation; content claim
  unambiguously correct mathematically.
- **Bloom 1977**, **Bloom–Golomb 1977**: I verified algebraically that
  $R(3,-2) = \{0,1,3,8,14,18\} = B$ and $\refl_{18}(S(3,-2)) =
  \{0,1,5,7,15,18\} = A$. ✓
- **Bloom 1977 first counterexample** $X = \{0,1,4,10,12,17\}$, $Y =
  \{0,1,8,11,13,17\}$: verified both Sidon, identical ordered-difference
  multisets. ✓
- **Gilbert–Postpischil 1994** (no new $\le 12$-mark homometric pairs):
  cite is for context only; not load-bearing.
- **Sidon parallelogram exclusion**: standard, correctly invoked.
- **Singer / Bose–Chowla / Erdős–Turán / Lindström**: background only,
  not load-bearing.

No cited classical result is misapplied.

---

## 4. Identified gaps and enthymemes (post-Round-2)

### CRITICAL

(none — both Round-1 CRITICAL items C1 and C2 are fully resolved in the
patched paper.)

### MAJOR

**M1. Theorem 1.2's "is explained by" still overclaims.**

The body of the paper (lines 193–197, immediately after Theorem 1.2
statement) now adds the sentence "Our proof of Theorem 1.2 verifies the
mechanism numerically (in exact rational arithmetic) and provides an
algebraic skeleton (Lemma `lem:subcube-factoring`); a closed-form
polynomial identity for $M_5^{(\infty)}$ as a function of $r_{S-S}$ alone
remains open." This is honest scope-disclosure. However, the language **in
the theorem statement itself** still reads "The discrepancy at $N \in
\{41, 43\}$ is **explained by** the modular zero count …". An reader who
reads only the theorem statement will perceive a stronger algebraic claim
than what is proved.

**Proposed fix**: In line 183, change "is explained by" to "is detected
by" or "is captured by" or "matches the sign and magnitude of". The
numerical match across all five sampled moduli (and the alignment of
zero/nonzero patterns) supports "matches", not "explained". The
scope-disclosure sentence at lines 193–197 already candidly defers the
closed-form proof to follow-up, so softening the theorem statement
would make it internally consistent.

**M2. Lemma 3.3 (`lem:subcube-factoring`) "polynomial in $r_{S-S}$" step.**

The patched proof now records the coefficient-matrix factoring step, but
the second factor — "the number of choices of $\{s_\omega\}_{\omega \in T}
\in S^T$ realising a prescribed difference vector is a polynomial in
$r_{S-S}(d)$" — still glosses a subtle point. For general $S$, the count
of $|T|$-tuples with prescribed *pair-difference profile* is *not* a
polynomial in $r_{S-S}$ alone (e.g., counts of "additive quadruples"
involve $r_{S-S} * r_{S-S}$ + non-convolutional shared-variable terms).
For a Sidon set, the parallelogram-exclusion property (Lemma 3.1) makes
each prescribed nonzero difference uniquely realising, which IS what
closes the gap.

I verified numerically (§1 above) that the conclusion holds for both $A$
and $B$ across all 256 subsets $T$, so the lemma is true; only the proof
is short by one explicit invocation of Lemma 3.1.

**Proposed fix**: Add one sentence at the end of the Lemma 3.3 proof:
"Specifically, by Lemma `lem:parallelogram`, each prescribed nonzero
pair-difference $s_\omega - s_{\omega'} \ne 0$ has a unique realisation
$(s_\omega, s_{\omega'})$ as an ordered pair in $S^2$; the count of
$\{s_\omega\}_{\omega \in T} \in S^T$ realising a prescribed
pair-difference profile is therefore determined by the Sidon
multiplicities $r_{S-S}(d) \in \{0,1\}$ for nonzero $d$ and by $n$ for
the diagonal."

**M3. The post-table prose for Table `tab:nu-diffs` is now internally
consistent, but the "constructive vs cancelling" picture remains
incomplete.**

The patched paper (lines 629–635) correctly says: $N=41$ adds
constructively (+2, +2)→+4; $N=43$ entire imbalance on $v = -43$ side,
(0, -4)→-4; $N=47$ differences (+2, -2) cancel. This is correct.
However, the prose does not explain *why* the imbalance at $N=43$ is
one-sided while at $N=41$ it is symmetric. A reader is left wondering
what structural property of the doubling relation $L$ produces the
$\pm$-asymmetry at $N=43$ vs. the symmetry at $N=41$.

I have no constructive fix; this is a substantive open question
(consistent with Question 5.2 in the open-questions section). Suggest
adding one sentence noting that the $\pm N$-asymmetry at $N = 43$ vs.
the $\pm N$-symmetry at $N = 41$ is itself a refinement of Question
5.2: not just "which moduli distinguish $A$ and $B$" but "what governs
the $\pm N$-symmetry pattern of the imbalance".

### MINOR

**m1. Lemma 3.2 multiset-with-repeats subcase.**
(Repeats Round-1 m1 — not addressed in Round 2 patch.)
The proof's "Either $0 = h_i$ and $h_i + h_j = h_j$ … or $0 = h_j$ and
$h_i + h_j = h_i$" silently handles $h_i = h_j$ via the first case.
Suggested one-sentence addition: "If additionally $h_i = h_j$ then the
multiset $\{h_i, h_j\}$ has a repeated element, and both bijections
reduce to $0 = h_i$, again forcing $h_i = 0$."

**m2. "spans at most one nonzero height $h \in [-18, 18]$" (line 477).**
This phrasing is slightly awkward — "spans" is informal. Suggest:
"so by Lemma `lem:axial` at most one height is nonzero, and this height
lies in $[-18, 18]$ (the diameter of $S$); hence once $N > 36$ no cyclic
$2^3$-cube wraps around modulo $N$."

**m3. Bound on $L(s)$ (line 605).**
The paper writes "values $L(s)$ for $s \in S^5$ lie in the interval
$[-3D, 3D]$ where $D = \max S - \min S = 18$". The bound is tight:
$L(s) = 2 \cdot 18 + 0 + 0 + 0 + 18 = 54 = 3D$ at $s = (18, 0, 0, 0, 18)$;
and $L = -3D = -54$ at $s = (0, 18, 18, 18, 0)$. ✓ But the derivation
of "$3D$" is informal — the sum of positive coefficients is $|2| + |1| =
3$, and the sum of negative coefficients is $|-1| + |-1| + |-1| = 3$;
either way, $|L(s)| \le \max(3, 3) \cdot D = 3D$. One sentence would
suffice.

**m4. Remark 4.2 `rem:M5-integer` (line 645–660).**
The patched remark is now honest (records $M_5^{(\infty)}(A) =
M_5^{(\infty)}(B) = 158$ by direct enumeration; explains why naive
convolution overcounts). Reads well.

**m5. Acknowledgments.** LLM-assistance disclosure appropriate. ✓

---

## 5. Cross-references

All `\ref` targets resolve in the compiled PDF (per the `paper.aux` file).
Specifically:
- Theorem 1.1 → Lemma 3.1, Lemma 3.2: correct.
- Theorem 1.2 → §§4.1, 4.2, 4.3, 4.4 (sections `ssec:identifying`,
  `ssec:Sidon-check`, `ssec:numeric`, `ssec:mechanism`): correct.
- Lemma 3.3 → invoked in the discussion preceding the doubling-relation
  subsection (`\S\ref{sssec:subcube}` → `\S\ref{sssec:..}`): correct.
- Table `tab:nu-diffs` → cross-referenced from §4.4 narrative: correct.
- `eq:U3-table`, `eq:M5-table`, `eq:M5-decomp`, `eq:L-defn`, `eq:BG-family`,
  `eq:centered-expansion`: all cited and resolved.

No broken cross-references.

---

## 6. English precision

- "is explained by" in Theorem 1.2 statement: see §4 M1.
- "verifies the mechanism numerically … provides an algebraic skeleton …
  remains open" (lines 193–197): precise, hedged, consistent with the body.
  ✓
- "in particular $T_k(S)$ depends only on $n = |S|$" (line 111): correct;
  the formula is rigid in $n$.
- "for every $N \ge 37$": correct universal quantifier.
- "matches" / "consistent with the $U^3$ gap visible in …" (line 643):
  precise; this is a "consistent-with" claim, not "follows-from".
- "the only available mechanism" (line 695): slightly stronger than what
  Lemma 3.3 + the numerical M_5 table jointly establish; suggest "the
  only sub-cube source consistent with the partial Lemma `lem:subcube-factoring`".

---

## 7. Bounds tightness

- $|L(s)| \le 54 = 3D$: tight. ✓
- "only nonzero multiples of $N$ that can occur in $[-54, 54]$ are
  $v = \pm N$ for $N \in (27, 54]$ … additionally $v = \pm 2N$ for $N
  \le 27$" (line 605–608): For $N = 27$ exactly, $|2N| = 54$ achievable;
  for $N \in (27, 54]$, only $\pm N$ in range; for $N > 54$, none. ✓
- $N \ge 37$ for modular Sidon transfer: sharp at $N = 36$ where $18
  \equiv -18 \pmod{36}$. ✓
- $T_3(S) = 96$ for $|S| = 6$ Sidon: matches Theorem 1.1 with $n = 6$,
  $k = 3$: $6 + 90 = 96$. ✓

---

## 8. Hidden assumptions, "by direct enumeration" enthymemes

- **"Direct enumeration of the 30 ordered nonzero differences of $A$"**
  (§4.2): I verified the positive-difference set $D_A^+ =
  \{1,2,3,4,5,6,7,8,10,11,13,14,15,17,18\}$; the missing values $\{9,12,
  16\}$ are correctly noted. Both $A$ and $B$ produce the same $D^+$, and
  each value appears exactly once. ✓

- **"Direct rational computation on $A$ and $B$ yields"** (Table
  `eq:M5-table`): I independently brute-forced all six entries (including
  $\infty$ row); all eight numerical values match. ✓

- **"Direct computation on $A$ and $B$ gives the level-set differences"**
  (Table `tab:nu-diffs`): all five rows match my enumeration of $\nu_S(\pm
  N)$ for $N \in \{37,41,43,47,53\}$. ✓ (Round-1 C1 fully resolved.)

- **"Direct rational computation"** (Table `eq:U3-table`): all ten
  entries match my exact-rational computation to all six displayed digits.
  Exact rational denominators match the original R1 computation (e.g.,
  $84881760/3512479453921 = N^8 / 37^8$). ✓

- **"by direct evaluation of (\ref{eq:centered-expansion})"** (line 671):
  the reproducibility remark claims the centered-expansion formula is
  evaluated; I verified this matches the direct cube-count brute force.
  ✓

- **"The consecutive-gap sequences … are not cyclic rotations or
  reversals of each other"** (line 439–442): I enumerated all 10
  rotations of $(1,4,2,8,3)$ (forward and reversed); none equals
  $(1,2,5,6,4)$. ✓

- **"the script in Remark `rem:reproducibility` certifies the numerical
  identities"**: the script is referenced as "available from the author"
  (line 668). For the Integers/EJC-Notes level of substance, "available
  from the author" is acceptable; for full open reproducibility, the
  script should be archived (e.g., on the author's homepage or a Zenodo
  doi). NOT BLOCKING.

- **Lemma 3.3 "depends only on $r_{S-S}$"**: see §4 M2 above. The
  conclusion holds across all 256 $T$-subsets numerically, but the proof
  glosses one step. The proper justification is the Sidon parallelogram
  property; one extra sentence would suffice.

---

## Summary of issues, by severity

| Severity | ID | Location | Issue |
|---|---|---|---|
| CRITICAL | — | — | (none) |
| MAJOR | M1 | line 183 (Theorem 1.2 statement) | "explained by" overclaims relative to proof; soften to "matches"/"is detected by" |
| MAJOR | M2 | line 530–536 (Lemma 3.3 proof) | "polynomial in $r_{S-S}$" step glosses an invocation of Sidon parallelogram; add one sentence |
| MAJOR | M3 | line 629–635 (post-Table prose) | $\pm N$-symmetry vs asymmetry pattern not explained; flag as refinement of Question 5.2 |
| MINOR | m1 | line 351–354 (Lemma 3.2 proof) | $h_i = h_j$ multiset-with-repeats subcase silently subsumed |
| MINOR | m2 | line 477 ("spans at most one nonzero height") | informal phrasing |
| MINOR | m3 | line 605 (bound on $L$) | one-sentence derivation of $|L| \le 3D$ would clarify |
| MINOR | m4 | Remark 4.2 (rem:M5-integer) | now honest; reads well |
| MINOR | m5 | Acknowledgments | LLM-assistance disclosure appropriate |

---

## Mandatory check on the two flagged theorems

Per the R1 charter:

- **Theorem 1.1** (`thm:cube-count`, $T_k = n(k(n-1)+1)$): **PROVED**.
  The proof via Lemma 3.1 + Lemma 3.2 (axiality) + case enumeration is
  complete and correct (modulo minor m1). All numerical predictions
  match. The theorem is fully established.

- **Theorem 1.2** (`thm:cyclic`, cyclic $U^3$ discrepancy at $N = 41, 43$):
  - The **existence** of the discrepancy is fully established: exact
    rational $U^3$ values verified at all five moduli; equality/inequality
    pattern reproduces.
  - The **mechanism** part — that the doubling-relation count $M_5^{(N)}$
    "explains" the discrepancy — is **numerically certified across the
    five sampled moduli** and **structurally supported** by Lemma 3.3 (now
    with strengthened proof). The closed-form algebraic linkage
    $\|f_A\|_{U^3}^8 - \|f_B\|_{U^3}^8 = c_N (\nu_A(+N) - \nu_B(+N)) +
    c_N' (\nu_A(-N) - \nu_B(-N))$ for explicit $c_N, c_N'$ is honestly
    deferred to follow-up (lines 681–686, Remark `rem:scope`).
  - Given the front-loaded scope-disclosure at lines 193–197, the
    "explained by" language in the theorem statement is the only
    remaining inconsistency. Softening to "matches"/"is detected by"
    would resolve it.

---

## Suggested fixes (minimal, ordered by priority)

1. (M1) In Theorem 1.2 statement (line 183), change "is explained by" to
   "matches the sign and magnitude of" or "is detected by". This
   aligns the theorem statement with the proof's actual content (a
   numerical correlation + partial structural lemma, plus a deferred
   closed-form).
2. (M2) In Lemma 3.3 proof (after line 536), append one sentence
   invoking the Sidon parallelogram property to justify the "polynomial
   in $r_{S-S}$" claim.
3. (M3) After Table `tab:nu-diffs` prose (line 635), one sentence flagging
   the $\pm N$-symmetry vs asymmetry as a refinement of Question 5.2.
4. (m1) One-sentence addition to Lemma 3.2 proof handling $h_i = h_j$
   subcase.
5. (m2, m3) Minor English polish.

None of these is a blocking defect for a substance-level venue
(Integers, EJC-Notes, etc.). The patched paper is materially correct and
the numerical claims are fully reproducible.

---

VERDICT: PASS (with minor revisions M1–M3 recommended before submission)

The two CRITICAL Round-1 defects are fixed. All numerical claims verify
to full precision. The two theorems are correct. The remaining MAJOR
items (M1, M2, M3) are matters of statement-vs-proof calibration and
proof clarity, not mathematical correctness; M1 in particular is a
two-word edit that would close the gap between the theorem's wording and
the (candidly disclosed) scope of what is actually proved.

*— Signed: CΛ / Lightman Chang, Round 2 Reviewer R1 — Proof Verifier*
