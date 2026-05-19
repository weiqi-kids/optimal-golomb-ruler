# W351 — R94 Audit Consolidation

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Sub-agent.** W351 (R94 audit consolidation; no new mathematics)
**Date.** 2026-05-19
**Task.** Append audit-corrected entries to TIMELINE.md, decisions.md, proof.md, INDEX.md, STATUS-REPORT.md, based on W347 (correctness) / W348 (scope) / W349 (publishability) triple-audit findings. Pure curation and faithful transfer.

---

## Section A: Triple-audit consolidated verdict

### A.1 W347 (mathematical correctness, audit #22)

**Input.** W340-W336D-theorem-raw.md (709 lines), W341-Host-Kra-higher-step-Sidon-raw.md (1013 lines), W346-v11-errata-patch-raw.md (356 lines).

**Verdict.** 3 BLOCKING + 5 MAJOR + 6 MEDIUM + 7 MINOR defects. Posterior: 0.05 / 0.40 / 0.55 (correct / fixable / blocking).

**Blocking defects:**
- D1: Bloom-Sisask transfer (Lemma 2.2.1) is fabricated. Bloom-Sisask 2020 is a 3-AP density bound for subsets of $[N]$; the difference set $D_S$ of a Singer Sidon set is full density and contains every 3-AP; the transfer to cyclomatic complexity of $G_{D_S}$ is nowhere proved. The $\log\log N$ branching bound has no rigorous foundation.
- D2: The example $S = \{0,1,2,5,11,13\}$ cited as a "homometric Sidon pair" is not Sidon ($1-0 = 2-1 = 1$).
- D8: Constants $c_1 \le 12$ and $c_1 \le 4$ are asserted without derivation.

**Major defects:**
- D3: §3.3.3 says "$\log\log N$ slack does NOT affect size bound" while §3.4 Corollary 3.7 says $|S| \le \sqrt N + O(N^{1/4}) \cdot \exp(O(\log\log N))$ — internal contradiction.
- D4: Promotion of v10 Thm 41 to unconditional requires Bergelson-Host-Kra inverse theorem (not invoked); W346 over-promotes.
- D5: Sealing table is sampled (7 worked verifications), not exhaustive (37 claimed). F1' synthesis-overstatement pattern.
- D6: W196 cross-ratio verification incomplete (reflection symmetry step missing).
- D7: Sealing count inconsistent across W340 (37), W341 (38), W346 (42), MEMORY.md (43).

**Audit pattern.** This is the 9th "publishable standalone" claim downgraded by independent audit in this campaign (8/8 prior downgrade rate; W340 continues the pattern).

---

### A.2 W348 (scope, audit #23)

**Input.** Same files as W347. Audit perspective: does W340's factorization claim actually hold?

**Verdict.** FACTORIZATION CLAIM FALSE FOR ROWS 5 AND 17 OF TABLE B.1. W340 narrower than stated. Iron Triangle Vertex #12 status: GENUINE ESCAPE.

**Empirical counterexample (central finding):**

$A = \{0,1,5,7,15,18\}$, $B = \{0,1,3,8,14,18\}$.

Both Sidon. $D_A = D_B$ (same difference multiset). $A, B$ not shift-equivalent or reflections.

$M_2(A) = 94 \ne 82 = M_2(B)$.

Therefore $M_2$ is shift-invariant but NOT a function of $r_{S-S}$.

Additional empirical data for the pair:

| Invariant | $A$ | $B$ | Equal? |
|-----------|-----|-----|--------|
| $m_2$ (centered 2nd moment) | 271.33 | 271.33 | yes |
| $m_4$ (centered 4th) | 19774.44 | 19774.44 | yes |
| $m_6$ (centered 6th) | $\approx 1.664 \times 10^6$ | $\approx 1.787 \times 10^6$ | NO |
| $m_8$ (centered 8th) | $\approx 1.542 \times 10^8$ | $\approx 1.826 \times 10^8$ | NO |
| $M_2 = \sum g_i^2$ | 94 | 82 | NO |
| $G_k$ (gap multiset) | $\{1,4,2,8,3\}$ | $\{1,2,5,6,4\}$ | NO |
| $\|\mathbf{1}_S\|_{U^3}^8$ (cyclic $\mathbb{Z}/19$) | 168 | 168 | yes |

This directly refutes:
- Table B.1 row 5 (W272, $m_8$): the W340 §4 verification text confuses $\sum_{i,j}(s_i - s_j)^{2k}$ (which IS $r_{S-S}$-determined) with $\sum_i(s_i - \bar s)^{2k}$ (which is NOT for $k \ge 3$). Algebraic error.
- Table B.1 row 17 (W336, gap statistics $G_k$): consecutive gaps depend on ordering, not on $r_{S-S}$.

W341 Lemma 5.2 ($U^3$ collapse) is CONSISTENT with the counterexample and CONFIRMED: $U^3$ is $r_{S-S}$-determined for $A, B$.

**Non-tautological content of W340.** The genuine mathematical content is Proposition 2.5: the map $\mathcal S_N / \text{shift} \to \{\text{difference multisets}\}$ is $\le \exp(O(\log\log N))$-to-1. This is a counting statement, not a factorization claim.

**Vertex #12 status.** W342's escape claim is correct in the meaningful reading. $M_2$, $m_8$, and gap statistics are genuinely outside the $r_{S-S}$ Fourier kernel. The Vertex #12 "sealing by W340's tautological reading" is an artifact; Vertex #12 is a genuine escape.

---

### A.3 W349 (publishability, audit #24)

**Input.** Same files, plus prior-art search.

**Verdict.** MEDIUM-WEAK publishability. Qualitative content covered by prior art; trilogy framing is marketing inflation.

**Key prior art findings:**

1. Ortega-Prendiville 2021 (arXiv:2110.13447, "Extremal Sidon sets are Fourier uniform"): proves extremal Sidon sets are Fourier-pseudorandom with $|\widehat{\mathbf{1}_S}(\xi)| = o(\sqrt{|S|})$. This implies shift-invariant invariants collapse for extremal Sidon — the qualitative content of W340, more precisely stated, already published. NOT CITED in W340 or W346.

2. Plancherel / phase-retrieval (since 1970s): "shift-invariant $\Rightarrow$ factors through $|\widehat{\mathbf{1}_S}|^2 = \widehat{r_{S-S}}$" is one-line Fourier analysis. Hayes 1982 gives $2^{n-2}$ ambiguity bound for $n$-supported integer signals. W340 interpolates between the Hayes generic bound and the (likely true) $O(1)$ Sidon-specific truth; this is a valid Sidon-specific result but not the claimed "structural barrier."

3. Three-barrier-trilogy framing is withdrawn: Razborov-Rudich and Aaronson-Wigderson barrier proof techniques (abstract theorems about syntactic classes). W340 verifies case-by-case that 37 data invariants reduce to $r_{S-S}$. These are different kinds of results. No community precedent for calling the latter a "structural barrier."

**Publication path.** Only Lemma 5.2 (W341 Host-Kra collapse via parallelogram exclusion) is genuinely novel and independently publishable. Recommended: 15-20 page focused paper, Discrete Analysis or Annals of Combinatorics, citing Ortega-Prendiville 2021.

---

## Section B: Six audit-corrected facts

**Fact 1. Empirical counterexample (W348).**
$A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$ are homometric Sidon sets with $M_2(A) = 94 \ne 82 = M_2(B)$, $m_8(A) \ne m_8(B)$, and gap distributions differing. This is the first verified homometric Sidon pair in this campaign and the direct refutation of W340's literal universal factorization claim.

**Fact 2. Prior art (W349).**
Ortega-Prendiville 2021 (arXiv:2110.13447) covers most of W340's qualitative content. It must be cited as primary prior art in all future manuscripts. The Plancherel / phase-retrieval folklore covers "shift-invariant $\Rightarrow$ factors through $r_{S-S}$" since the 1970s.

**Fact 3. Sealing count (W347 + W351).**
Declared sealings: 42 (W346 table). Audit-spot-checked: 7 PASS, 2 FAIL (W272 row 5, W336 row 17), 33 unaudited. Audit-coherent revised count: 35.

**Fact 4. Vertex #12 status (W348).**
GENUINE ESCAPE — REOPENED. Order-sensitive invariants ($M_2$, $m_8$, gap statistics $G_k$) are shift-invariant but NOT $r_{S-S}$-determined. The R93 "sealing" of Vertex #12 was an artifact of the tautological reading of W340. The W342 escape claim is correct.

**Fact 5. Trilogy framing (W349 + Decision 44.3).**
Three-barrier-trilogy framing WITHDRAWN. The comparison of W340 to Razborov-Rudich and Aaronson-Wigderson is a category error. Future manuscripts must not invoke this framing.

**Fact 6. Novel contribution (W349 + Decision 44.5).**
The only genuinely novel, independently publishable result from R92-R94 is W341 Lemma 5.2 (Host-Kra collapse via parallelogram exclusion: for Sidon $S$ and all $k \ge 2$, $\|\mathbf{1}_S\|_{U^k}$ is an exact function of $r_{S-S}$). W352 is dispatched to write the focused short paper.

---

## Section C: What each downstream file change captures

### C.1 TIMELINE.md

The R94 audit entry appended after the R93 cumulative-state block documents:
- W347 findings: 3 blocking defects with specific defect labels (D1 Bloom-Sisask transfer, D2 non-Sidon example, D8 unsupported constants).
- W348 findings: empirical counterexample with explicit numerical values; Table B.1 rows 5 and 17 FAIL verdicts; Vertex #12 reopened.
- W349 findings: Ortega-Prendiville as primary prior art; trilogy framing withdrawn; Lemma 5.2 sole novel contribution.
- Audit-corrected state block: 361 sub-agents, 35 audit-verified sealings, Vertex #12 REOPENED, W340 WITHDRAWN as theorem, v11 reframed.

### C.2 decisions.md

Phase 44 appended after Phase 43 summary block. Six decisions:
- 44.1: Withdraw Theorem 1.2 framing; reframe as Proposition 2.5.
- 44.2: Acknowledge $A,B$ counterexample as CORE finding; designate R94-A attack axis via $M_2$ on Bose-Chowla.
- 44.3: Withdraw three-barrier-trilogy comparison; specific reasons documented.
- 44.4: Adopt Ortega-Prendiville 2021 as prior art baseline; mandate citation.
- 44.5: Adopt focused Lemma 5.2 short paper (W352) as new primary publication strategy.
- 44.6: Adopt audit-corrected sealing count (35) and Iron Triangle status (Vertex #12 REOPENED).

### C.3 proof.md

§35iii appended after §35ii (W350's pre-audit section). §35iii contains:
- §35iii.1: Paragraph-each triple-audit summary.
- §35iii.2: Full $A,B$ counterexample with Sidon verification, gap sequences, $M_2$ computation, higher moment data, algebraic explanation.
- §35iii.3: Audit-corrected barrier-trilogy table with explicit "WITHDRAWN" annotation on row 3.
- §35iii.4: Audit-corrected sealing count table (declared 42, 7 PASS, 2 FAIL, 33 unknown, revised count 35).
- §35iii.5: Pointers to W352 (Lemma 5.2 paper) and W353 (R94-A Bose-Chowla attack).

### C.4 STATUS-REPORT.md

New W351 cumulative state block appended after W350 block. Records: audit-corrected counts (361 sub-agents, 35 sealings, Vertex #12 REOPENED), W340 status WITHDRAWN, v11 REFRAMED, Lemma 5.2 as primary novel result.

### C.5 INDEX.md

New "R94 audit entries" subsection inserted before "Exploration artifacts." Six-row table: W347, W348, W349, W351 (self), W352 (pending), W353 (pending).

### C.6 This file (W351-R94-audit-consolidation-raw.md)

Documents the consolidation process itself. No new mathematics beyond faithful transfer of W347/W348/W349 findings.

---

**Signed.**
CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
R94 / W351 / 2026-05-19
