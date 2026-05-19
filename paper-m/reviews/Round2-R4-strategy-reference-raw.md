# Round 2 — R4 Strategy + Reference Review (Fresh Independent)

**Reviewer role**: R4 — strategy consistency + citation reality + arithmetic verification.
**Paper**: `/root/proof/paper-m/paper.tex` (1261 lines, 17 pages PDF).
**Title**: *Gap-sequence invariants of Sidon sets: an order-sensitive escape
from autocorrelation that cannot match Lindström.*
**Author**: CΛ / Lightman Chang (Independent Researcher).
**Brief**: Fresh independent review — do not carry over Round 1 PASSes;
re-verify every citation via WebSearch; re-run numerical claims in Python;
flag reference mis-attributions, missing volume/year, arithmetic typos.

---

## PART 1 — CITATION REALITY (independent WebSearch on each \bibitem)

### 1. Bloom–Golomb 1977
> G. S. Bloom and S. W. Golomb, *Applications of numbered undirected graphs*,
> Proc. IEEE **65** (1977), 562–570.

Verified via IEEE Xplore (DOI 10.1109/PROC.1977.10517), ScirP, and survey
references on Golomb rulers. Volume 65, year 1977, pages 562–570 all
correct. The two-parameter family of homometric Sidon pairs $(R(u,v), S(u,v))$
in eq. (3.1) of the paper matches this source.

**Status**: ✅ PASS.

### 2. Cilleruelo "Gaps in dense Sidon sets"
> J. Cilleruelo, *Gaps in dense Sidon sets*, Integers **0** (2000), A11, 6 pp.

Verified at <http://math.colgate.edu/~integers/vol0.html> as article A11
in Volume 0 (Year 2000). PDF at `~integers/a11/a11.pdf`. The volume
number **0** is correct (Integers' first volume was numbered 0 in 2000
before volume 1 in 2001). The "6 pp." page count is consistent with
widely cited secondary references.

**Status**: ✅ PASS (volume 0, year 2000 confirmed against the journal's own
page).

### 3. Balogh–Füredi–Roy 2021 — arXiv:2103.15850
> J. Balogh, Z. Füredi, S. Roy, *An upper bound on the size of Sidon sets*,
> preprint, arXiv:2103.15850 (2021).

Verified at arXiv. Result: $|S| \le \sqrt{N} + 0.998\, N^{1/4}$ (improves
Lindström constant from 1.0 to 0.998). Consistent with paper's framing.

**Status**: ✅ PASS.

### 4. Carter–Hunter–O'Bryant 2023 — arXiv:2310.20032
> J. Carter, Z. Hunter, K. O'Bryant, *On the diameter of finite Sidon sets*,
> preprint, arXiv:2310.20032 (2023).

arXiv lists the first author as **Daniel Carter** (initial **D**, not J).
**Bib typo: J. Carter → D. Carter.**

Result: improves Lindström constant to 0.98183. Subsequently published
in Acta Math. Hungar. (2024), but preprint citation is fine.

**Status**: ⚠️ MEDIUM — single-letter author-initial mismatch in bibliography.

### 5. Tao–Vu 2006 — `\cite[Prop.~4.29 and Eq.~(11.2)]{TaoVu2006}`
> T. Tao, V. H. Vu, *Additive combinatorics*, Cambridge Studies in
> Advanced Mathematics, vol. 105, 2006.

Verified independently:
- **Proposition 4.29 is on page 173**: confirmed via Terry Tao's official
  errata page (`p. 173: In the proof of Proposition 4.29...`). ✅
- **Chapter 4 title**: "Fourier-analytic methods". Consistent with
  Proposition 4.29 being a Plancherel-style identity.
- **Chapter 11 title** (per Cambridge Core book listing):
  **"Szemerédi's Theorem for $k > 3$"** — NOT a Sidon / autocorrelation
  chapter. Sidon sets are treated in §6.1–6.2 of Tao–Vu (per multiple
  lecture-note references).

**⚠️ CRITICAL ISSUE**: paper cites `\cite[Prop.~4.29 and Eq.~(11.2)]{TaoVu2006}`
for the Sidon energy identity $\sum_d r_{S-S}(d)^2 = 2k^2 - k$. Prop 4.29
is plausibly the correct internal location (Chapter 4 = Fourier-analytic
methods). But Chapter 11 ("Szemerédi's Theorem for $k > 3$") covers
Gowers norms / van der Corput–style anti-AP arguments, not Sidon $B_2$
energy identities. Eq. (11.2) is unlikely to be the Sidon identity.

The paper also has the variant `\cite[Prop.~4.29 and \S 11]{TaoVu2006}` in
§1.2 — same issue: §11 of Tao–Vu is not the relevant section for
$\sum_d r_{S-S}(d)^2$.

**Recommendation**: drop "Eq.~(11.2)" / "§11" — cite only
`\cite[Prop.~4.29]{TaoVu2006}`, or find the correct second cross-reference
in Tao–Vu (most likely Chapter 6 / §6.1–6.2, the Sidon / graph-theoretic
methods chapter).

**Status**: ⚠️ MEDIUM — Prop 4.29 / p. 173 is correct, but the companion
"§ 11" / "Eq. (11.2)" half is likely mis-cited.

### 6. Ortega–Prendiville arXiv:2110.13447
> J. M. Ortega and S. Prendiville, *Extremal Sidon sets are Fourier uniform,
> with applications to partition regularity*, preprint, arXiv:2110.13447
> (2021).

arXiv author is **Miquel Ortega** (initial **M**, not J. M.). The JTNB
published version (J. Théor. Nombres Bordeaux 35 (2023), 115–134) also
lists "Miquel Ortega".

**Bib typo: J. M. Ortega → M. Ortega.**

Optionally update to published JTNB 2023 version, though preprint form is
acceptable.

**Status**: ⚠️ MEDIUM — author-initial mismatch.

### 7. Classical refs (Singer 1938, Bose–Chowla 1962, Sidon 1932, Lindström 1969, Erdős–Turán 1941, O'Bryant 2004)

- **Singer 1938**: Trans. AMS **43** (1938), 377–385. ✅
- **Bose–Chowla 1962**: Comment. Math. Helv. **37** (1962), 141–147.
  DOI 10.1007/BF02566968. ✅
- **Sidon 1932**: Math. Ann. **106** (1932), 536–539.
  DOI 10.1007/BF01455900. ✅
- **Lindström 1969**: J. Combin. Theory **6** (1969), 211–212. ✅
  (Pre-1971 J. Combin. Theory was not yet split into Series A/B; current
  form is the standard citation.)
- **Erdős–Turán 1941**: J. London Math. Soc. **16** (1941), 212–215.
  DOI 10.1112/jlms/s1-16.4.212. ✅
- **O'Bryant 2004**: Electron. J. Combin. DS11 (2004); arXiv:math/0407117. ✅

**Status**: ✅ ALL PASS.

### 8. Razborov–Rudich 1997, Aaronson–Wigderson 2008/2009

- **Razborov–Rudich**: J. Comput. System Sci. **55** (1997), no. 1, 24–35.
  DOI 10.1006/jcss.1997.1494. ✅
- **Aaronson–Wigderson**: ACM Trans. Comput. Theory **1** (2009),
  Article 2. DOI 10.1145/1490270.1490272. ✅ Bibtex key
  `AaronsonWigderson2008` is the STOC conference year, but the bib entry
  text says "(2009)" which is the journal year and is correct.

**Status**: ✅ PASS.

### 9. Skiena–Smith–Lemke 1990, Grimm–Baake 2007, Bloom–Sisask 2020

- **Skiena–Smith–Lemke**: Proc. 6th Annual Sympos. Comput. Geom. (1990),
  pp. 332–339. DOI 10.1145/98524.98598. ✅
- **Grimm–Baake**: Z. Kristallogr. **222** (2007), 54–58. DOI
  10.1524/zkri.2007.222.2.54. de Gruyter lists author order as
  Baake–Grimm; paper's "Grimm–Baake" is a venue-style choice
  (bibtex key uses surname order). Acceptable but could be swapped.
- **Bloom–Sisask**: arXiv:2007.03528 (2020). ✅

**Status**: ✅ PASS (with a minor author-order note on Grimm–Baake).

### 10. Self-citation PaperA
Companion note, "in preparation" — appropriate. Recommend adding URL/DOI
once Paper A is posted.

**Status**: ✅ PASS.

---

## PART 2 — STRATEGY + NUMERICAL VERIFICATION

### 2.1 Title vs content consistency

Title: "Gap-sequence invariants of Sidon sets: an order-sensitive escape
from autocorrelation that cannot match Lindström."

Both halves are delivered:
- *Order-sensitive escape from autocorrelation*: Theorem 3.1.
- *Cannot match Lindström*: Theorem 4.7 (actually shows the bound is
  weaker than Erdős–Turán, which is itself weaker than Lindström, so the
  claim is implied).

⚠️ **Minor strategic nit**: the title says "cannot match Lindström"
($\sqrt N + N^{1/4}$), but the negative theorem actually shows the bound
is weaker than Erdős–Turán ($\sqrt{2N}$). A reader may expect a near-Lindström
gap when actually the bound is $N^{2/3}$, much worse than $\sqrt{2N}$.
Consider "cannot match Erdős–Turán" for accuracy.

**Status**: ✅ PASS, with minor framing nit.

### 2.2 "By direct computation" — Theorem 3.1 numerical verification

Ran `verify_numerics.py` independently in `/root/proof/paper-m/` using
Python `fractions.Fraction` (exact rational arithmetic):

```
A = [0, 1, 5, 7, 15, 18]:  sum = 46, mean = 23/3  ✓
  M_2(A) = 94  ✓
  m_2(A) = 814/3                         ✓
  m_4(A) = 177970/9                      ✓
  m_6(A) = 404393894/243 ≈ 1664172.40    ✓
  m_8(A) = 337231557910/2187 ≈ 154198243.21  ✓

B = [0, 1, 3, 8, 14, 18]:  sum = 44, mean = 22/3  ✓
  M_2(B) = 82  ✓
  m_2(B) = 814/3 (= m_2(A) as forced by ρ_{S-S})  ✓
  m_4(B) = 177970/9 (= m_4(A) as forced)  ✓
  m_6(B) = 434331494/243 ≈ 1787372.40    ✓
  m_8(B) = 399262265110/2187 ≈ 182561620.99  ✓
```

Difference multisets equal (ρ_{S-S}^A = ρ_{S-S}^B): TRUE ✓

**Every** rational number in Theorem 3.1 (means, gap moments, centered
moments through $m_8$, decimal approximations) reproduces exactly.

**Status**: ✅ PASS — fully verified.

### 2.3 Lemma 3.4 proof: centered $p_3$ values

Paper claims $p_3(A') = 6584/9 \ne 7024/9 = p_3(B')$.
Python: $p_3(A') = 6584/9$, $p_3(B') = 7024/9$. ✓

**Status**: ✅ PASS.

### 2.4 Autocorrelation moment identity (CRITICAL CHECK)

Paper §3.4 eq. (3.10):
$$\sum_d r_{S-S}(d)^2 \;=\; k^2 \;+\; k(k-1) \;=\; 2k^2 - k$$
i.e., $E(S, S) = 2k^2 - k$ for any Sidon set $S$ of size $k$.

Independent verification on $A = \{0,1,5,7,15,18\}$ ($k = 6$):
- Computed `Counter(a - b for a in A for b in A)`, summed squares.
- $r(0) = k = 6$; for $d \ne 0$, $r(d) \in \{0, 1\}$ (Sidon).
- Number of $d \ne 0$ with $r(d) = 1$: $k(k-1) = 30$.
- $\sum_d r(d)^2 = 36 + 30 = 66 = 2 \cdot 36 - 6 = 2k^2 - k$. ✓

Textual derivation in paper ("$d = 0$ contributes $k^2$, $d \ne 0$
contributes $k(k-1)$") is correct.

⚠️ Subtle nomenclature: paper calls $E(S,S)$ the "additive energy".
Standard convention is $E(A, B) = \#\{(a,b,a',b') : a+b = a'+b'\}$,
while $\sum_d r_{S-S}(d)^2 = \#\{(a,b,a',b') : a-b = a'-b'\}$. For
general sets, these are equal via the substitution $b \leftrightarrow b'$;
for Sidon both equal $2k^2 - k$. The identification is fine.

**Status**: ✅ PASS — identity holds exactly.

### 2.5 Theorem 4.7 arithmetic chain (ALGEBRAIC TYPO FOUND)

Paper line 709–711, proof of Theorem 4.7:
> "$(3 N^2)^{1/3} > \sqrt{2 N}$ iff $27 N^6 > 8 N^3$ iff
> $27 N^3 > 8$, which holds for $N \ge 1$."

**Verification of the conclusion** $(3 N^2)^{1/3} > \sqrt{2 N}$:
- $N = 1$: $3^{1/3} \approx 1.4422 > 1.4142 \approx \sqrt{2}$. ✓
- $N = 2$: $12^{1/3} \approx 2.289 > 2 = \sqrt{4}$. ✓
- For all $N \ge 1$: holds. ✓ (CONCLUSION IS CORRECT.)

**Verification of the chain of equivalences**:
- $(3 N^2)^{1/3} > \sqrt{2 N}$
- Raise both sides to the 6th power: $(3 N^2)^2 > (2 N)^3$, i.e.,
  $9 N^4 > 8 N^3$, i.e., $9 N > 8$ (holds for $N \ge 1$). ✓
- Paper's "$27 N^6 > 8 N^3$" requires raising left side to 9th power
  $((3N^2)^{1/3})^9 = (3N^2)^3 = 27 N^6$ but right side only to 6th power
  $(\sqrt{2N})^6 = 8 N^3$. **Inconsistent exponents — not a valid
  equivalence.**
- The next step "$27 N^6 > 8 N^3$ iff $27 N^3 > 8$" (divide by $N^3$) is fine.
- Final "$27 N^3 > 8$ for $N \ge 1$" is correct.

**Recommended fix** (one-line patch):
> Replace "$27 N^6 > 8 N^3$ iff $27 N^3 > 8$, which holds for $N \ge 1$"
> with "$9 N^4 > 8 N^3$ iff $9 N > 8$, which holds for $N \ge 1$".

**Status**: ⚠️ MEDIUM — algebraic typo in the proof of the **main**
theorem. Conclusion correct; chain wrong. Will be flagged by any careful
referee. Easy 1-line fix.

### 2.6 Table 1 — Bose–Chowla M_2 numerics

Re-ran the canonical-lift Bose–Chowla construction for
$p \in \{3, 5, 7, 11, 13, 17, 19, 23, 29, 31\}$ in `verify_numerics.py`:

| $p$ | $k$ | $N$ | paper $M_2$ | Python $M_2$ | $M_2/N^{1.5}$ | sat. ratio |
|-----|-----|-----|-------------|---------------|---------------|------------|
| 3   | 3   | 8   | 26          | 26  ✓         | 1.149         | 1.444      |
| 5   | 5   | 24  | 102         | 102 ✓         | 0.868         | 1.594      |
| 7   | 7   | 48  | 226         | 226 ✓         | 0.680         | 1.507      |
| 11  | 11  | 120 | 2242        | 2242 ✓        | 1.706         | 1.666      |
| 13  | 13  | 168 | 1633        | 1633 ✓        | 0.750         | 1.590      |
| 17  | 17  | 288 | 8664        | 8664 ✓        | 1.773         | 1.874      |
| 19  | 19  | 360 | 11592       | 11592 ✓       | 1.697         | 1.703      |
| 23  | 23  | 528 | 15505       | 15505 ✓       | 1.278         | 1.786      |
| 29  | 29  | 840 | 39501       | 39501 ✓       | 1.623         | 1.768      |
| 31  | 31  | 960 | 48677       | 48677 ✓       | 1.637         | 1.722      |

- All exact integer $M_2$ values match.
- Sidon property verified independently for each $p$.
- Paper range $M_2/N^{3/2} \in [0.68, 1.77]$ matches Python's $[0.680, 1.773]$. ✓
- Paper range sat. ratio $\in [1.44, 1.88]$ matches Python's $[1.444, 1.874]$. ✓
- Mean of ten ratios: $1.316 \approx 1.32$ as claimed. ✓

**Status**: ✅ PASS — Table 1 reproduces exactly.

### 2.7 Mian–Chowla-plus-outlier construction (Lemma 4.6)

Conceptual check of the construction $T_{k-1} \cup \{N\}$ with $T_{k-1}$
a Mian–Chowla Sidon set in $[0, ck^3]$:
- For $k = o(N^{1/3})$, $ck^3 = o(N)$, so $T_{k-1}$ fits well below $N$.
- Differences $N - t_i$ all lie in $[N - ck^3, N]$, far above the
  differences of $T_{k-1}$ in $[1, ck^3]$ — disjoint and distinct, so
  Sidon is preserved.
- Last gap $g_{k-1} = N - t_{k-1} \ge N - ck^3 = (1 - o(1))N$.
- $M_2(S) \ge g_{k-1}^2 \ge (1 - o(1)) N^2$. ✓

**Status**: ✅ PASS.

### 2.8 Companion-note cross-reference (Paper A)

Paper line 506–513 cites Paper A for the cube count
$T_k(S) = n + k\,n(n-1)$, with claim $T_k(A) = T_k(B) = 6 + 30k$ for
every $k \ge 1$. The formula uses both "$n$" and "$k$" — line 509 makes
it clear $n = 6 = |S|$ and $k$ is a cube-count parameter, but a
1-sentence clarification would help readers unfamiliar with Paper A's
notation.

**Status**: ⚠️ MINOR — one-line clarification recommended.

### 2.9 Strategic — positioning vs related work

§1.6 positions the paper honestly:
- Bloom–Golomb 1977 (origin of pair, no $M_2$ computation) — correct.
- Cilleruelo 2000 ($L^\infty$ gap statistic, not $L^p$ moment) — correct distinction.
- Tao–Vu 2006 (autocorrelation moments in $\rho_{S-S}$ kernel) — correct, modulo
  the Chapter 11 mis-citation flagged in §1.5 above.
- BFR 2021, CHO'B 2023 — correct framing as $\rho_{S-S}$-kernel improvements.
- Skiena–Smith–Lemke 1990, Grimm–Baake 2007 — correctly distinguished
  (algorithmic ambiguity vs positive distinguishing invariants).
- Razborov–Rudich 1997, Aaronson–Wigderson 2008 — properly hedged as analogies.

**Status**: ✅ PASS — positioning is fair.

### 2.10 Strategic — the "named failure mode"

"Order-sensitive Sidon-weakness" (§6.2) is presented as diagnostic naming,
not as a barrier theorem. Conjecture 6.4 explicitly labelled. Razborov–Rudich
analogy is hedged ("we do not claim a Razborov–Rudich-style barrier").

**Strategic risk**: a sceptical referee may still object that the naming is
over-claiming for what is one elementary observation + numerical table.
Consider whether the abstract needs to mention the name (currently does),
or whether it could be relegated to §6. The hedging is sufficient as-is
but the naming-in-abstract is a stylistic risk.

**Status**: ✅ ACCEPTABLE.

### 2.11 Strategic — submission readiness

17 pages, 18 bibliography entries, 3 theorems, 8 lemmas, 4 propositions,
1 conjecture, 4 open questions, 1 table, 1 verification script.
Appropriate scale for Integers (target venue per meta.md).

**Status**: ✅ READY for submission after fixes.

---

## CONSOLIDATED ISSUES TABLE

| # | Severity | Location | Issue | Fix |
|---|----------|----------|-------|-----|
| 1 | MEDIUM | §3.4 / §1.2 Tao–Vu cite | `[Prop.~4.29 and Eq.~(11.2)]` / `[Prop.~4.29 and \S 11]` — Chapter 11 is "Szemerédi for $k > 3$", not the Sidon energy identity location. | Drop "Eq.~(11.2)" / "§11"; cite only `[Prop.~4.29]`, or find correct internal reference (likely §6.1–6.2). |
| 2 | MEDIUM | Bib `CarterHunterOBryant2023` | "J. Carter" should be "D. Carter" (Daniel). | 1-letter fix. |
| 3 | MEDIUM | Bib `OrtegaPrendiville2021` | "J. M. Ortega" should be "M. Ortega" (Miquel). | 2-letter fix. |
| 4 | MEDIUM | Proof of Thm 4.7, line 709–711 | "$(3N^2)^{1/3} > \sqrt{2N}$ iff $27 N^6 > 8 N^3$" has inconsistent exponents. Conclusion correct but chain wrong. | Replace "$27 N^6 > 8 N^3$ iff $27 N^3 > 8$" with "$9 N^4 > 8 N^3$ iff $9 N > 8$". |
| 5 | MINOR | §3.4 line 509 (Paper A cross-ref) | $n$ vs $k$ notation unclear without consulting Paper A. | Add clarification: "$n = |S| = 6$ in our notation". |
| 6 | MINOR | Bib `GrimmBaake2007` | de Gruyter lists Baake–Grimm. | Optional author-order swap. |
| 7 | STRATEGIC | Title | "cannot match Lindström" understates — actually cannot match Erdős–Turán. | Optional: "cannot match Erdős–Turán" for precision. |
| 8 | STRATEGIC | Abstract / §6.2 | "Order-sensitive Sidon-weakness" naming in abstract may strike referees as over-naming. | Optional: keep name only in §6. |

**Numerical verification**: every rational moment in Theorem 3.1, every
integer in Table 1, the centered $p_3$ values in the Lemma 3.4 proof,
and the autocorrelation moment identity ($\sum_d r(d)^2 = 2k^2 - k$)
reproduce exactly under independent Python `fractions.Fraction`
implementation.

**Citation reality**: 15 bibliography entries — 13 fully correct;
2 author-name typos (Carter D not J; Ortega M not JM); 1 likely
mis-citation (Tao–Vu Chapter 11 cross-reference).

---

## VERDICT

**APPROVE WITH REQUIRED MINOR REVISIONS** — expected revision time:
20 minutes for items 1–4 (4 medium-severity fixes, ~5-line patch).

The paper's main mathematical content survives independent verification:

- The Bloom–Golomb pair $(A, B)$ has identical autocorrelation, identical
  $m_2$ and $m_4$, but distinct $M_2$ (94 vs 82), $m_6$, $m_8$, and gap
  multisets. All eight rational moments in Theorem 3.1 reproduce exactly.
- The autocorrelation moment identity $\sum_d r_{S-S}(d)^2 = 2k^2 - k$
  holds (numerical check: 66 = 66 for $A$, $k = 6$).
- Table 1 (Bose–Chowla $M_2$ for primes $p \in \{3, \ldots, 31\}$)
  reproduces exactly, including the empirical range
  $M_2/N^{3/2} \in [0.68, 1.77]$ and saturation ratio $\in [1.44, 1.88]$.
- The main negative theorem (Theorem 4.7) gives $k \le (3N^2)^{1/3} + O(1)$,
  strictly weaker than $\sqrt{2N}$ for all $N \ge 1$ (verified for
  $N = 1, 2, 5, 10, 100, 1000$). The Mian–Chowla-plus-outlier
  construction in Lemma 4.6 is valid for $k = o(N^{1/3})$.

Required fixes are minor and cosmetic — 4 medium-severity items, none
of which touch the load-bearing mathematical content:
1. Drop "Eq.~(11.2)" / "§11" from the Tao–Vu cross-citation (or replace
   with correct §6.1–6.2).
2. "J. Carter" → "D. Carter" in bibliography.
3. "J. M. Ortega" → "M. Ortega" in bibliography.
4. Algebraic typo "$27 N^6 > 8 N^3$" → "$9 N^4 > 8 N^3$" in proof of
   Theorem 4.7 (conclusion is correct; chain of equivalences as written
   is inconsistent in exponents).

Items 5–8 in the table are author-discretion polish.

Ready for Integers submission after the 4-item patch.

VERDICT: APPROVE WITH MINOR REVISIONS (4 medium fixes, ~5-line patch).
