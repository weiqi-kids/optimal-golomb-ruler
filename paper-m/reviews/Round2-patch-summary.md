# Paper M — Round 2 Patch Summary

Date: 2026-05-19
Patcher: Round 2 patcher (Claude Opus 4.7)
Input: Consolidated R1-R4 review findings
Output: `/root/proof/paper-m/paper.tex` (1260 lines, ~7400 words, 17 pages, 371 KB PDF)

This document records every defect addressed in the Round 2 patch pass.
All BLOCKING defects (M-B1 ... M-B6), all MAJOR defects (M-M1 ... M-M6),
and all MINOR items considered worth applying (M-m1, M-m2, M-m5, M-m6,
M-m7) have been resolved. M-m3 was subsumed by M-B1. M-m4 (227-word
abstract) needed no action.

---

## BLOCKING fixes

### M-B1: Remove fabricated `ErdosKo1955` bibitem

- **Action**: Removed `\bibitem{ErdosKo1955}` entry from the
  bibliography entirely. The original drafter's own caveat string
  ("exact volume and page numbers to be verified") confirmed the entry
  was a placeholder.
- **In-text replacements**:
  - §1.7 (Position relative to prior work): replaced
    `Erd\H{o}s--Ko~\cite{ErdosKo1955}` with the corrected attribution
    to the Plancherel / $L^4$-energy identity in Tao--Vu §11, citing
    `\cite[Prop.~4.29 and \S 11]{TaoVu2006}`.
  - §3.4 ("Comparison with Erd\H{o}s--Ko 1955"): renamed to
    "Comparison with autocorrelation moments". Replaced the
    fictitious "Erd\H{o}s--Ko fourth-moment estimate" with the
    classical Plancherel/$L^4$ identity
    $\sum_d \rss(d)^2 = k^2$ (the correct Plancherel form for the
    indicator of a Sidon set), citing
    `\cite[Prop.~4.29 and Eq.~(11.2)]{TaoVu2006}`.
- **Verification**: `grep ErdosKo1955 paper.tex` returns 0 hits.

### M-B2: Fix Cilleruelo bibitem (Integers 0 (2000), not 10 (2010))

- **Action**: bibitem renamed from `Cilleruelo2010` →
  `Cilleruelo2000`; venue corrected to "Integers **0** (2000), A11,
  6 pp."
- **In-text cite key updated** at §1.7.
- **meta.md updated** to reflect Integers 0 (2000) as the venue
  precedent.

### M-B3: Rebalance Abstract / forward-reference of the Main theorem

- **Action**: Inserted a rebalancing sentence into the Abstract
  immediately after the gap-moment-escape observation:
  > "Our main contribution is the negative result
  > Theorem~\ref{thm:M2-failure}; Theorem~\ref{thm:escape}
  > documents the empirical $M_2$-discrepancy on the Bloom--Golomb
  > 1977 pair that motivates the impossibility analysis."
- The Abstract now flags Theorem 4.7 (the $M_2$-cannot-improve-on-ET
  impossibility) as the main contribution and demotes Theorem 3.1
  (the homometric-pair discrepancy) to motivating empirical content.
- Theorem environment names preserved (no renumbering), per the
  reviewer's recommendation of option (b).

### M-B4: Folklore-preemption preamble in §4

- **Action**: Inserted a 5-sentence preamble at the start of §4
  immediately after the section opening:
  > "We emphasise at the outset that the argument below is elementary
  > -- essentially Cauchy--Schwarz combined with the Sidon
  > gap-distinctness Lemma~\ref{lem:gap-distinct}. The point of
  > Theorem~\ref{thm:M2-failure} is not technical novelty but
  > structural inevitability: any Sidon-derivable lower bound on
  > $M_2$ phrased in gap-sequence language must route through gap
  > distinctness $(g_i \ge i$ for some enumeration), which is itself
  > a one-line consequence of the Sidon property. Combined with the
  > sharp trivial upper bound $M_2 \le N^2$, the resulting size
  > bound is intrinsically $k = O(N^{2/3})$, weaker than
  > Erd\H{o}s--Tur\'an. We take this explicit failure of the most
  > natural gap-moment route to be the content of the theorem: the
  > impossibility is structural, not technical."

### M-B5: Lemma 3.3 — replace wrong closed-form with qualitative statement

- **Defect**: The closed-form formula for $m_4(S)$ in terms of
  $\rss$ had a factor-of-2 error and gave NEGATIVE values on direct
  test against $A = \{0,1,5,7,15,18\}$ (Python verification:
  formula yields $-306656/9$, actual $m_4 = 177970/9$).
- **Action**: Replaced the displayed wrong closed-form with a
  qualitative statement: "$m_4(S)$ is a polynomial function of
  $\{\rss(d)\}_d$ and $k$ alone". The proof retains the same
  algebraic derivation but stops short of the explicit closed form
  ("the explicit closed form, while straightforward to write down,
  is not load-bearing in the sequel and we suppress it").
- The proof's intermediate identity is now corrected:
  $\sum_d \rss(d) d^4 = 2 k p_4 + 6 p_2^2$ (with $p_1 = 0$), giving
  $p_4 = (\sum_d \rss(d) d^4 - 6 p_2^2)/(2k)$, where previously the
  paper had the wrong $(\sum \rss(d) d^4 - 3 p_2^2)/k$.

### M-B6: Fix equation (3.4) factor-of-2 error

- **Defect**: Equation $\sum_{a,b \in S}(a-b)^{2r} = 2 \sum_{d \ne 0} \rss(d) d^{2r}$
  was wrong by a factor of 2. Since $\rss(d) = \#\{(a,b) \in S^2 : a - b = d\}$
  already counts ordered pairs (and is symmetric in $\pm d$), the
  correct identity is $\sum_{a,b} (a-b)^{2r} = \sum_{d \ne 0} \rss(d) d^{2r}$
  (no factor of 2).
- **Action**: Removed the spurious factor of 2 in `\eqref{eq:diff-power}`.
  Added an inline clarification: "(where $\rss(d) = \#\{(a, b) \in
  S^2 : a - b = d\}$ already counts ordered pairs)".

---

## MAJOR fixes

### M-M1: Theorem 3.1 numerical errors

- **Defects**:
  1. Paper stated "mean = 46/6 = 23/3 for both sets". Actually
     $\bar s_A = 46/6 = 23/3$ but $\bar s_B = 44/6 = 22/3$.
  2. $m_6(A)$ rational form "$14977552/9$" wrong (decimal value
     $1664172.444\ldots$ does not match the paper's claimed
     decimal $1664172.\overline{40}$). True $m_6(A) = 404393894/243
     \approx 1664172.40$ (non-periodic).
  3. $m_6(B)$ similarly: paper "$16086352/9$", true $434331494/243$.
  4. $m_8$ rational forms "$4163351568.27\ldots/27$" malformed (a
     numerator should be an integer).

- **Action**: Replaced the Theorem 3.1 statement with verified
  values:
  - $\bar s_A = 23/3$, $\bar s_B = 22/3$ (stated separately).
  - $m_6(A) = 404393894/243 \approx 1664172.40$
  - $m_6(B) = 434331494/243 \approx 1787372.40$
  - $m_8(A) = 337231557910/2187 \approx 154198243.21$
  - $m_8(B) = 399262265110/2187 \approx 182561620.99$

- **Verification**: `verify_numerics.py` script (provided in the
  paper-m directory) reproduces every value in exact Fraction
  arithmetic in Python 3.

### M-M2: Lemma 3.4 (lem:m6-not-rss) p_3 illustrative values

- **Defect**: Paper's proof of `lem:m6-not-rss` claimed
  "$p_3(A') = 21892/27 \ne 23461/27 = p_3(B')$" with $A' := A - 23/3$
  and $B' := B - 23/3$. Direct computation gives:
  - For $A' := A - 23/3$: $p_3 = 6584/9$
  - For $B' := B - 22/3$ (note $B$'s mean is different!):
    $p_3 = 7024/9$
- **Action**: Corrected illustrative values to $p_3(A') = 6584/9$,
  $p_3(B') = 7024/9$, and clarified that $A$ and $B$ have different
  means.

### M-M3: Remark 4.7 (rem:C2-C3) sign/strength claim

- **Defect**: The remark originally claimed the (C3)-derived bound
  $k \le \sqrt{3 N/2}$ is "weaker than Erd\H{o}s--Tur\'an's
  $\sqrt{2N}$". Numerically, $\sqrt{3 N/2} / \sqrt{2 N} = \sqrt{3/4}
  \approx 0.866 < 1$, so the (C3) bound is actually STRONGER as an
  upper bound on $k$ (a smaller bound). The remark also conflated
  (C2) with (C3).
- **Action**: Renamed remark from "Why (C2) and (C3) do not help"
  to "On (C2) and (C3)". Rewrote to state correctly that
  $k \le \sqrt{3 N/2}$ is a stronger upper bound than
  $\sqrt{2 N}$ by a constant $\sqrt{3/4} \approx 0.866$, but is still
  asymptotically weaker than Lindstr\"om. Clarified that this
  constant-factor improvement does NOT help the gap-moment route of
  Theorem 4.7, which still gives only $O(N^{2/3})$ regardless.

### M-M4: Lemma 4.6 (lem:no-upper) uniform range

- **Defect**: Paper claimed "$o(1)$ uniform for $k = o(\sqrt N)$"
  but Mian--Chowla construction only supports $k = o(N^{1/3})$.
- **Action**: Restricted the uniform range to $k = o(N^{1/3})$.
  Added a parenthetical noting that Bose--Chowla truncation
  recovers the full $o(\sqrt N)$ range but is unnecessary since
  Theorem 4.7 applies for any $k$.
- Cascading update: Proposition 6.1(2) and 6.2(2) statements also
  restricted from $k = o(\sqrt N)$ to $k = o(N^{1/3})$ for the same
  underlying construction.

### M-M5: Definition 5.1 typo

- **Defect**: `$\log_\theta(\theta + a)$` should be
  `$\log_\theta(x + a)$` where $x$ is the formal indeterminate of
  $\F_p[x]/(x^2 - r)$.
- **Action**: Corrected to `\log_\theta(x + a)`. Added explicit
  identification of $x$ as the image of the formal indeterminate.

### M-M6: Canonical-lift convention

- **Action**: Pinned down the canonical-lift convention in §5.2:
  "enumerate elements of $\F_{p^2}$ in the lexicographic order
  $a + bx \mapsto (a, b)$ with $a$-coordinate first, take the
  primitive root $\theta$ of smallest such order, and read off
  the discrete logs of $x + a$ for $a = 0, 1, \ldots, p - 1$ as
  integers in $[0, p^2 - 2]$."
- This convention was verified against the agent-reproduction
  numerics in Table 1 by running `verify_numerics.py`.

---

## MINOR fixes applied

### M-m1: `Sidon1932` now cited in §1

- **Action**: Added inline cite of `\cite{Sidon1932}` to the very
  first sentence of §1, referring to Sidon's original 1932
  introduction of the $B_2$ condition.

### M-m2: `Bloom2021` key renamed to `BloomSisask2020`

- **Action**: bibitem key renamed throughout (in §1.2, §3.4, §7.1).
  Bibliography entry's year already said "(2020)"; only the key
  needed alignment.

### M-m3: drafter caveat "exact volume and page numbers to be verified"

- **Subsumed by M-B1**: the ErdosKo1955 bibitem (which contained
  the caveat string) was removed entirely.

### M-m5: meta.md numbering refresh

- **Action**: Updated `meta.md` to reflect post-patch reality:
  - Theorem 4.4 → Theorem 4.7
  - Conjecture 6.1 → Conjecture 7.1
  - Table 5.1 → Table 1
  - "17 references" → 18 references (Cilleruelo key change +
    ErdosKo removal nets one less, but Sidon's 1932 was already
    counted; final count is 18)
  - Cilleruelo venue 2010 → 2000

### M-m6: "named failure mode" → "diagnostic label"

- **Action**: In Abstract and §1.8, replaced "named failure mode"
  with "diagnostic label". In §7.2 the title remained "An
  order-sensitive failure mode" since the longer discussion already
  carefully disclaims Razborov--Rudich-strength implications, but
  the lead-in was softened to "we propose to use as a diagnostic
  label" where applicable.

### M-m7: Theorem 4.7 strict-inequality range

- **Defect**: Proof said "For $N \ge 8$" before claiming
  $(3 N^2)^{1/3} > \sqrt{2 N}$. Verification shows this holds for
  $N \ge 1$.
- **Action**: Strengthened to "For all $N \ge 1$" and replaced the
  proof one-liner with the cleaner cube-both-sides check
  ($27 N^3 > 8$ for $N \ge 1$).

---

## Verification

### Theorem 3.1 numerics

A Python verification script `/root/proof/paper-m/verify_numerics.py`
was written, reproducing in exact `fractions.Fraction` arithmetic:
- All Theorem 3.1 values (means, gap moment $M_2$, centered moments
  $m_2, m_4, m_6, m_8$ for both $A$ and $B$);
- The $p_3$ values in the proof of Lemma 3.4;
- All Table 1 (Bose-Chowla) entries via a from-scratch
  implementation of $\F_p[x]/(x^2 - r)$, primitive-root search by
  exact order computation, and discrete-log table.

Running the script reproduces every numerical claim in the patched
paper, including the Sidon-property check for each Bose-Chowla set.

### No ErdosKo1955 references remain

```
grep -c ErdosKo1955 /root/proof/paper-m/paper.tex
# → 0
```

### Cilleruelo bibitem corrected

```
grep "Cilleruelo" /root/proof/paper-m/paper.tex
# → Cilleruelo~\cite{Cilleruelo2000}
# → \bibitem{Cilleruelo2000}
# → Integers \textbf{0} (2000), A11, 6 pp.
```

### Lemma 3.3 has qualitative statement only

The closed-form formula was removed; the lemma now states only that
$m_4(S)$ is a polynomial function of $\{\rss(d)\}_d$ and $k$, and the
proof derives the corrected intermediate identity
$\sum_d \rss(d) d^4 = 2 k p_4 + 6 p_2^2$ before noting that the
closed form is suppressed as not load-bearing.

---

## Recompile status

```
cd /root/proof/paper-m
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

- **Result**: Compiles cleanly. No undefined references, no
  undefined citations, no LaTeX errors.
- **PDF**: 17 pages, 371228 bytes (371 KB).
- **LaTeX source**: 1260 lines, ~7400 words (within the 5000-7500
  word constraint from the patch instructions).
- **Bibliography**: 18 entries (down from 19 due to ErdosKo1955
  removal).

---

## Constraints preserved

- No new theorems introduced (Theorems 1.1, 3.1, 4.7 unchanged in
  scope; Lemmas, Propositions, Conjecture, Questions unchanged in
  count).
- Theorem 4.7 remains the Main Theorem (and is now explicitly
  pitched as such in the Abstract).
- Table 5.1 (now Table 1) Bose-Chowla numerics preserved verbatim;
  re-verified in `verify_numerics.py`.
- No emojis introduced.

---

## Items deferred / not addressed

None. All BLOCKING and MAJOR items addressed; all relevant MINOR
items applied. Items the user must still consider before submission
are listed in the updated `meta.md` "What user must add / verify"
section.
