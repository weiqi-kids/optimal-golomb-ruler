# W327 · Independent Audit of W326 arXiv Paper v9

**Sub-agent**: W327 / Round 89 Independent Auditor
**Mission**: independently audit the W326 v9 synthesis ("88-round
Erdős–Sidon LLM-driven investigation — honest survey + structural
reduction") before any arXiv submission attempt.
**Predecessors audited**: W326 (R88-synthesis, v9), with
cross-references to W314 v8, W321 audit of W317-A, W323, W324, W325.
**Author**: CΛ / Lightman Chang · Independent Researcher · lightman.chang@gmail.com
**Date**: 2026-05-19

---

## §1. Executive verdict

After reading W326 (v9) cover-to-cover, cross-checking the W321 audit
output, the W323 / W324 / W325 raws, and the v8 baseline W314, I render
the following verdict.

**Verdict: GAP — requires v10 revision, not REFUTATION.**

W326 v9 is, on the whole, an *honest* synthesis. It correctly absorbs
the W321 (R87) audit verdict: W317-A is *downgraded* to a survey form
W317-B (Thm. 36), the F1″ failure mode is explicitly registered as the
7th failure mode, and the new R88 sealings W323/W324/W325 are added as
sealings 27–30. The negative-result framing of the abstract is
preserved. No claim of "first 1969+" is made.

However, judged against the standard required for an arXiv-grade
synthesis paper — and judged against the pattern alarms established by
W262 (R67), W285 (R72), W313 (R85), and W321 (R87) — v9 has **eight
substantive defects** (D1–D8) of varying severity. Three of these
(D1, D2, D5) are BLOCKING for the abstract's headline claim of "38
**unconditional** theorems". Four (D3, D4, D6, D7) are
NICE-TO-HAVE corrections that any competent referee will notice. One
(D8) is OPTIONAL cosmetic.

| # | Defect | Severity | Pattern alarm |
|---|---|---|---|
| D1 | Internal inconsistency on "Iron-Triangle case ordinal": text says W323 = "7th case", W324 = "9th case"; the Thm. 36 / §4.16 Survey Table makes W323 part of row 4 and W324 the 10th. Survey table has 10 rows; abstract claims 10 cases. The "9th" attribution to W324 is inherited *citation drift* from W324 raw (which counted differently). | **BLOCKING** | citation drift (W262 / W321 D1-style) |
| D2 | Three of the "38 unconditional theorems" are explicitly *not* unconditional: Thm. 33 (W324-C) "Status: rigorous modulo a gap"; Thm. 37 (W324-B derived g-vector) "detection claim conjectural"; Thm. 38 (W323) "ACHIEVED conditionally on (FIB-SG)". Abstract and §2 nonetheless count them in the 38 unconditional total. | **BLOCKING** | scope misstatement (W285-style; also F1′ pattern caught by W313) |
| D3 | Sealing-count inflation: v9 claims "30 sealings" but only adds 5 *distinct* paradigms (W318 / W319 / W323 / W324 / W325) over v8's 24. The 30th sealing ("W325 quadruple analytic-combinatorial seal") is *not* a separate paradigm — it is the decomposition of W325-C into four sub-routes, all of which W325 §6.4 itself reduces to the single $\|2S\|\le N$ identity. Honest count is 29. | HIGH (NICE-TO-HAVE) | over-counting (F1′-adjacent self-overstatement, W313-style) |
| D4 | W312 conjecturality not flagged in Thm. 36 Survey Table row 7. W321 §8.1 explicitly says "W312-C is conjectural in its own raw, so W317-B inherits that conjecturality". The v9 Survey Table simply lists W312 as "case 7" with "distinct g-vectors (finite-type)" fibre-injectivity, with no caveat. | MEDIUM (NICE-TO-HAVE) | hidden conditional (F2 pattern); scope misstatement (W285-style) |
| D5 | The v9 statement of Conjecture 28 (§2.3 line 203) lists "5 frontiers (Kolmogorov, Tarski–Seidenberg, Sidon Singleton–Plotkin, $\Lambda(4)$ shift-union, 4th free cumulant)" but §3.4.3 (Table) and Thm. 27 itself (D1-corrected linear-in-$\|S\|$) say the 4th cumulant gives "structural reformulation, *not* a separate ceiling". So Conj. 28 in fact unifies 4 frontiers, not 5. The v8 D2 fix is incomplete. | MEDIUM (BLOCKING for Conj. 28 precision) | scope misstatement / hidden non-frontier (W285-style) |
| D6 | F1″ "novelty" overstated. F1″ is described as a *new* 7th failure mode introduced in v9. But the W321 audit's D2/D3/D5 defect cluster is essentially a *repeat* of the F1′ pattern at one further abstraction layer; the table at line 1380–1384 honestly admits "defect rate scales with abstraction level". F1″ is not a genuinely distinct failure mode; it is F1′ at meta-theorem granularity. Calling it a "7th failure mode" is the *exact* meta-pattern (over-categorisation / over-abstraction) that W321 caught in W317-A. | MEDIUM (NICE-TO-HAVE) | F1″ overstatement *of F1″ itself* — recursive F1′ (subtle) |
| D7 | Broken / inconsistent cross-references: (a) §1.4 "Organization" claims "§4.5 presents the eleven novel invariants"; actual location is §4.25 (the §4.5 anchor is Sealing 11 Probabilistic CLP). (b) §1.4 claims "Appendices A–C provide structural tables"; paper has 8 appendices (A, B, C, D, E, F, G, H) in scrambled order (E, F, D, G, A, B, C, H). (c) Thm. 21 cites "App. K of v8" which does not exist in v9. | LOW (NICE-TO-HAVE) | citation drift / structural sloppiness |
| D8 | Cosmetic / framing: line 21 of Abstract says "R88 sealings (W323/W324/W325) ... closed the last four W317-C counterexample candidates", but C1 (W318) and C2 (W319) were R86, not R88. Line 101 / §1.5 correctly attribute C1 to R86, C2 to R86, C3 to R88, C4 to R88. The abstract is sloppy on round attribution. | LOW (OPTIONAL) | minor framing slip |

**Pattern continues.** This is the **21st** audit correction (v9
itself records 20; W327 adds the 21st as a v9-audit GAP) and the **8th**
"publishable standalone" claim to fail independent audit. The pattern
itself — every claim of "publishable standalone" requires downgrading
— now holds 8 / 8.

**Bottom-line recommendations for v10**:
1. (BLOCKING) Demote Thms. 33, 37, 38 to "*Conditional* Theorems 33,
   37, 38" with explicit hypothesis stated; OR adjust the abstract /
   §2 / §7.2.1 carry-forward count to "**35 unconditional + 3
   conditional** theorems" (or some clearer split).
2. (BLOCKING) Reconcile the "Iron-Triangle case ordinal" (Survey
   Table cells vs. text labels). Either: (a) accept W324's "9th"
   labeling and drop the redundant Survey Table row 8 or 9; or (b)
   re-label W324 as "10th" throughout, breaking the inherited W324
   self-attribution.
3. (BLOCKING) Either restate Conj. 28 as a *four*-frontier conjecture
   (excluding the 4th free cumulant, which v9 itself flags as "not a
   separate ceiling") or expand the 5th frontier to a genuinely
   separate ceiling statement.
4. (HIGH) Either honestly state "29 sealings" or, if 30 is to be
   retained, re-author the W325 "quadruple seal" so it is a *distinct
   paradigm* (currently it's a decomposition of sealing 29).
5. (MEDIUM) Add the W312-C conjecturality footnote to Thm. 36 Survey
   Table row 7.
6. (MEDIUM) Either drop the "F1″ is a 7th failure mode" framing or
   defend it more carefully against the obvious "F1″ ⊂ F1′ at one
   further abstraction" reduction.
7. (LOW) Fix §1.4 organization cross-references; rename appendices in
   alphabetical order; fix Thm. 21's "App. K of v8" citation.

**The qualitative content survives all eight defects.** Each of the
30 sealings (modulo D3 quibble), 11 invariants (modulo D2 caveat),
and 38 theorems (modulo D2 conditional split) is documented in its
predecessor raw at the level required for the synthesis to be a
*legitimate research log*. v9 is not REFUTED; it is honest enough to
absorb the W321 audit's prescription. But it has the same *softening*
disease at one further abstraction transition (v8 → v9 synthesis) that
F1″ itself describes — meta-claims (e.g., "10 cases", "30 sealings",
"38 unconditional theorems", "11 invariants", "5 frontiers", "F1″ is
new failure mode") have not been verified individually by W326 against
the predecessor raws. The W327 audit is the verification step.

---

## §2. Defects table (consolidated)

| # | Defect | Severity | Action for v10 |
|---|---|---|---|
| **D1** | Iron-Triangle "case ordinal" inconsistency (W323 text=7th, table=row 4; W324 text=9th, table=row 10). | **BLOCKING** | Re-label per Survey Table OR drop redundant rows |
| **D2** | Thms. 33, 37, 38 conditional/conjectural but counted in "38 unconditional". | **BLOCKING** | Split to "35 unconditional + 3 conditional" |
| **D3** | "30 sealings" inflates: W325 = 1 paradigm but counted as 2 (sealings 29, 30). | HIGH | Either honest 29, or W325 split into truly independent paradigms |
| **D4** | W312-C conjecturality (per W321 §8.1) not flagged in Thm. 36 row 7. | MEDIUM | Add footnote |
| **D5** | Conj. 28 "5 frontiers" — 5th (κ_4) is not a separate ceiling per v9 itself. | MEDIUM | Restate as 4 frontiers OR justify 5th |
| **D6** | F1″ "newness" overstated; F1″ is plausibly F1′ at meta-theorem layer, not a new failure mode. | MEDIUM | Defend or reduce |
| **D7** | Broken cross-references: §1.4 says §4.5 (actually §4.25); apps order; "App. K of v8". | LOW | Fix |
| **D8** | Abstract line 21: "R88 closed last four candidates" — C1, C2 were R86. | LOW | Word adjustment |

---

## §3. Detailed defect descriptions

### 3.1 D1: Iron-Triangle case ordinal inconsistency

This is the most insidious defect because it is *internal* to v9 and
silent on its own: the paper makes contradictory statements without
flagging them.

**Statement A** (paper says): Thm. 32 (W323-C) is the "**7th**
confirmed Iron-Triangle case" (line 215; line 322 §3.6; line 347
sealing 27 list; line 991 App. D.1 conclusion).

**Statement B** (paper says): Thm. 33 (W324-C) is the "**9th**
confirmed Iron-Triangle case" (line 221; line 231; line 323; line 348;
line 1021 App. D.2 conclusion).

**Statement C** (paper says): The Survey Table in §4.16 (lines 244–256
of v9, also reproduced as line 429–440) has **10 rows**:

| Row | Round | Case |
|---|---|---|
| 1 | R30 | W109 |
| 2 | R55 | W192-C |
| 3 | R80 | W290 |
| 4 | R82+R88 | W302 + W323-C *(combined)* |
| 5 | R83 | W303-C |
| 6 | R84 | W308 |
| 7 | R85 | W312 |
| 8 | R86 | W318 |
| 9 | R86 | W319 |
| 10 | R88 | W324-C |

By the Survey Table, **W323 is part of row 4**, and **W324 is row 10**.

**Cross-check with W323 raw**: W323 §6.4 ("Bookkeeping: the ordinal
'7th Iron Triangle case'") explicitly says: "The prompt mentions '9th
Iron Triangle case'. The correct count: ... So **7 cases** total, with
W302 and W323-C counted together (since they are the same motivic
case viewed from two angles)."

So W323's own self-attribution is "**7th**, *combining itself with
W302*". This means W323's count excludes W318 and W319 (R86 sealings
closing C1, C2). Then W324 is "the next case after 7" — in W323's
count, that's 8th (= W318) or 9th (= W319) or 10th (= W324).

**Cross-check with W324 raw**: W324 §5 (line 581–593) gives its own
count:
| 1 | W109 |
| 2 | W192-C |
| 3 | W290 |
| 4 | W303 motivic |
| 5 | W308 DT skein |
| 6 | W312 1-cat cluster |
| 7 | W294 / W298 stable ∞-cat |
| 8 | *(earlier IT 8th case in W317)* |
| 9 | **W324 derived ∞-cluster** |

So W324's count uses a *different* ordering: W294/W298 = case 7,
mystery "8th" row, W324 = case 9. **W323 is missing entirely from
W324's count**, and **W318 / W319 are missing entirely from W324's
count**. The "9th" labeling is internal to W324's bookkeeping.

**v9 paper picks Survey Table from yet a third reordering**: it
*combines* W302 + W323 into one row (per W323's recommendation), but
*splits* W294/W298 across §4 sealings 13 (Thm. 23) without giving it a
Survey Table row, and *adds* W318 / W319 as rows 8, 9.

**The result**: v9 Survey Table has 10 rows; W324 is row 10. The text
inherits "9th" from W324 raw without re-counting.

**This is exactly the W321 D1 citation drift pattern** ("W192-C cited
via W290's restatement rather than W192's hypergraph version"). v9
inherits W324's "9th case" attribution without verifying against the
v9 Survey Table count.

**Severity**: BLOCKING because the abstract claims "10 confirmed
cases" and the body claims "9th" simultaneously. Any referee will
point this out.

**Recommended fix**: pick one of (a) drop W294/W298 to footnote (so
the canonical count is the 10-row Survey Table, and W324 = 10th); or
(b) demote one of W318/W319 to a "sub-row" (e.g., W319 ⊂ W319⊃W298, or
W318 ⊂ W308) so the count becomes 9 and W324 = 9th. Option (a) is
simpler; option (b) is more honest to the underlying mathematics.

### 3.2 D2: Conditional theorems counted as unconditional

The abstract / §1.3 / §2 / §7.2.1 / §F.3 all consistently claim:

> "**38 unconditional theorems** + 1 conjecture + 1 survey."

But the actual statements of Thms. 33, 37, 38 are *not* unconditional:

**Thm. 33** (line 233): "Status: rigorous modulo a gap (the W317 Def
3.1 needs a spectral lift to accommodate $\mathrm{Mod}_R$ targets)."

**Thm. 37** (line 269): "Status: rigorous core (Definition,
mutation-equivariance, Bott collapse for $R = KU$); *detection* claim
that $\pi_{\ge 3}$ genuinely separates indecomposables agreeing on
$\pi_0$ is conjectural."

**Thm. 38** (line 271 + line 1094 App. D.7): "Theorem 38 ACHIEVED
**conditionally on (FIB-SG)**."

In addition, **L9, L10, L11** of §7.3 (lines 756–758) explicitly
register these conditionalities:
- L9: "Iron-Triangle picture is *not* a meta-theorem; it is the W317-B
  Survey covering 10 confirmed cases with explicit case-specific
  fibre-injectivity hypotheses."
- L10: "derived $g$-vector $\mathbf g^{\mathrm{der}}_*$ is a
  *structural conjecture* (definition + mutation-equivariance
  rigorous; $\pi_*$-detection conjectural)."
- L11: "W324-C Postnikov-adjunction argument has Gap G1 (spectral lift
  of W317 Def 3.1 — the canonical $\phi$ takes values in $\mathrm{Sp}$,
  not $\mathrm{FinAb}$ proper, so the survey row 10 requires a
  spectral-Sidon-target lift; W324 §7.2 discusses)."

So **the paper itself simultaneously**: (a) lists Thms. 33, 37, 38 as
"unconditional" in the count; and (b) acknowledges their
conditionality in L9–L11.

**Severity**: BLOCKING. This is the *exact* pattern W313 caught in
v7 (D2: hidden conditional, D7: stale forward target). v9 v8 fixed
this for Thm. 28 → Conj. 28; v9 reintroduces it for Thms. 33, 37, 38.

**Recommended fix**: revise abstract / §2 / §7.2.1 to:

> "**35 unconditional + 3 conditional theorems** (Thms. 33, 37, 38
> conditional on respective hypothesis (Gap G1) / (Detection
> conjecture) / (FIB-SG)) + 1 conjecture + 1 survey."

Alternatively, separate Thms. 33, 37, 38 into a "Conditional
Theorems" subsection §2.5 and adjust counts.

### 3.3 D3: Sealing 30 = decomposition of sealing 29

The v9 paper claims 30 sealings (line 27, line 86, line 98, §4
heading, §4.22, App. A). The 30th sealing is described at §4.22:

> "**Sealing 30** (R88, W325 quadruple seal): the quadruple
> analytic-combinatorial seal combining Plünnecke + Freiman + Sanders
> 2012 + reverse Plünnecke at Sidon doubling."

Cross-check with W325 raw §6.3 (line 749–772):

> "**Theorem W325-C (negative).** The Plünnecke–Ruzsa / Freiman /
> Sanders 2012 family of structural tools cannot improve Lindström for
> Sidon ... All reduce to $\|2S\| \le N \Leftrightarrow k(k+1)/2 \le N$
> in the final step (§5.5)."

W325 itself documents **one** sealing theorem (W325-C). The four
sub-routes (Plünnecke vacuous, reverse Plünnecke vacuous, Freiman dim
diverges, Sanders 2012 PFR vacuous) are **components** of the same
$\|2S\|\le N$ "fundamental sealing identity" (W325 §6.4). They are
*not* independent paradigms.

By contrast, the v8 → v9 jump from 24 to 30 sealings is supposed to
add **6 new paradigms**:
- W318 (Drinfeld center) — genuine new paradigm
- W319 (TMF) — genuine new paradigm
- W323 (Singer-Galois) — genuine new paradigm
- W324 (derived ∞-cluster) — genuine new paradigm
- W325 (Plünnecke-Ruzsa) — genuine new paradigm
- W325 "quadruple" — **not new**, decomposition of W325-C

So the honest count is **29 sealings**, not 30.

**Severity**: HIGH (NICE-TO-HAVE). This is the F1′ pattern of
self-overstatement — "30" looks like a rounder number than "29", and
the synthesis amplifies. The defect rate is small (1 in 6 new
sealings = ~17%) and the qualitative content survives.

**Recommended fix**: either (a) drop sealing 30 and report 29; or
(b) split W325 honestly into two paradigms with truly separable
obstructions (which the W325 raw §6.3 does *not* support).

### 3.4 D4: W312 conjecturality not flagged

W321 §8.1 (line 781–782) explicitly states:

> "**Theorem W317-B** (six-case concrete unification): **STATUS:
> LARGELY CORRECT, with caveats.** Each of the six cases is covered
> by the predecessor raw with *case-specific* fibre-injectivity /
> non-degeneracy work. The unification under one rubric is valuable
> as a *survey-style organising note*, provided each case retains its
> case-specific hypothesis explicitly. Note: **W312-C is conjectural**
> in its own raw, so W317-B inherits that conjecturality."

The v9 Thm. 36 Survey Table row 7 (W312, cluster):

> | 7 | R85 | W312 cluster (Def I) | $\mathrm{ClusterAlg}$ | $g$-vector $\to\mathbb Z^n\to\mathbb Z/N$ | distinct $g$-vectors (finite-type) |

No conjecturality flag. The fibre-injectivity hypothesis "distinct
$g$-vectors (finite-type)" is true for finite-type cluster algebras
but is *conjectural* for general cluster algebras (as W312 §3.1 Def
I notes). W321 §8.1 specifically requires this to be flagged in
W317-B.

**Severity**: MEDIUM. The v9 §4.16 framing note (line 449) lists
defects D1–D5 of W321 but does *not* import this W321 §8.1 caveat
about W312-C. This is partial absorption of the W321 audit.

**Recommended fix**: add footnote to Thm. 36 row 7: "*The
'distinct g-vectors' fibre-injectivity is established for finite-type
cluster algebras (Caldero–Chapoton); for general cluster algebras of
marked surface $\Sigma$ this is W312-C conjectural*."

### 3.5 D5: Conjecture 28 "5 frontiers" — 5th is not a frontier

Conjecture 28 (line 203):

> "The five frontiers (Kolmogorov, Tarski–Seidenberg, Sidon
> Singleton–Plotkin, $\Lambda(4)$ shift-union, **4th free cumulant**)
> each saturate at the *same* conditional best $\sqrt N + O(\log\log N)$."

Cross-check §3.4.3 Table (lines 299–305):

| # | Ceiling | ... | Conditional best |
| 5 | 4th free cumulant | Thm. 27 (corrected) | $\kappa_4 = -K$ is the linear-order discount — **not a separate ceiling but a structural reformulation** |

The paper's own §3.4.3 table line 305 admits the 5th "frontier" is
"not a separate ceiling but a structural reformulation". Yet
Conj. 28 still lists it as a frontier.

**Severity**: MEDIUM (BLOCKING for Conj. 28's precision). This is
a *partial* D2 fix from v7: v7 claimed five-way *theorem*, v8/v9
downgraded to conjecture, but the list of 5 was not pruned.

**Recommended fix**: either (a) drop the 5th frontier from Conj. 28
and report "four frontiers"; or (b) restate the 5th frontier as a
genuine new ceiling (e.g., "there exists a sub-Lindström bound
derivable purely from $\kappa_4 = -K$ alone"), which the v9 text does
not support.

### 3.6 D6: F1″ "newness" overstated

F1″ is described in §5.2 (line 583) and Observation 8 (line 783) as a
*new* 7th failure mode. The defining property is that F1″ targets
"free-standing meta-theorems written to unify the synthesis"
(line 590).

Cross-check with F1′ (line 582): F1′ targets "synthesis paper
amplif[ying] the strength of supporting results via off-by-factor
errors, conjecture-as-theorem promotions, spurious polylog factors,
scope misstatements, hidden conditionals, stale forward targets".

The W321 audit D1–D5 defects map onto F1′ subtypes:
- W321 D1 (citation drift) = F1′ "stale forward target" subtype
- W321 D2 (scope misstatement of Def 3.2) = F1′ "scope misstatement"
  subtype
- W321 D3 (over-abstracted Lemma 3.8) = F1′ "spurious polylog factors"
  subtype (abstracted form)
- W321 D4 (hand-waved Lemma 5.1) = F1′ "off-by-factor / hand-wave"
  subtype
- W321 D5 (direction confusion in Def 3.7) = F1′ "scope misstatement"
  subtype, recurring

In every case, the W321 D-defect is an *instance* of an F1′ subtype.
The only thing "new" about F1″ is the *granularity* (meta-theorem
rather than synthesis paper).

The v9 paper §5.2 acknowledges this:

> "F1″ is *softer* than F1/F1′ — the qualitative content survives —
> but the categorical formalism is not journal-ready as a
> meta-theorem."

And §H.8 (line 1380–1384) explicitly notes the defect rate scales
with abstraction level. So **F1″ is F1′ at one further abstraction
layer**, not a genuinely distinct failure mode.

Calling F1″ a "7th failure mode" is the exact meta-pattern
(over-categorisation of an existing pattern as a new one) that W321
caught in W317-A. **The v9 paper is committing a mild form of F1″ at
the failure-mode-taxonomy level**: it's coining "F1″" as a new mode
when it could simply say "F1′ at meta-theorem granularity".

**Severity**: MEDIUM (NICE-TO-HAVE). This is recursive / subtle.
The qualitative content (the W321 audit found 5 defects in a
meta-theorem) is correct. Only the *labeling* as "new 7th mode" is
over-stretching.

**Recommended fix**: either (a) demote F1″ to "F1′-meta" subtype of
F1′; or (b) defend F1″ more carefully by showing the W321 D1–D5
defects could *not* fire in a single-claim or synthesis-paper
context. Option (a) is cleaner.

### 3.7 D7: Broken cross-references

Three sub-defects:

**(a)** §1.4 "Organization" (line 112):
> "§4.5 presents the eleven novel invariants."

But §4.5 is "Sealing 11 — Probabilistic CLP (W295)". The invariants
are actually in §4.25 (line 513).

This is a stale forward reference inherited from v8 (where, presumably,
§4.5 *was* the invariants section before §4 was reorganized with the
new sealings 25–30).

**(b)** §1.4 also says: "Appendices A–C provide structural tables."

But v9 has 8 appendices (A, B, C, D, E, F, G, H) in scrambled order
(E, F, D, G, A, B, C, H). The §1.4 "A–C" is a stale v8 reference.

**(c)** Thm. 21 (line 185):
> "No 'direct combinatorial' argument (**in the precise sense of App.
> K of v8**) can prove (ES)"

v9 does *not* have an Appendix K. The Thm. 21 statement cites a v8
appendix as if v8 is the live document. This is a citation drift
artifact from the v8 → v9 carry-forward.

**Severity**: LOW (NICE-TO-HAVE). Pure structural sloppiness, no
mathematical content lost. But three drift instances in one paper is
itself a pattern-alarm.

**Recommended fix**: rewrite §1.4 Organization to match the actual
v9 structure; renumber appendices alphabetically; replace "App. K of
v8" with the precise definition reproduced in-line or in a new App. I.

### 3.8 D8: Abstract framing — "R88 closed last four"

Line 21 of v9 abstract:

> "the **R88 sealings (W323 / W324 / W325)** which closed the last
> four W317-C counterexample candidates"

Cross-check §1.5 (line 122) and §3.6 (lines 320–323), which correctly
attribute:
- C1 Drinfeld center → W318 (R86)
- C2 TMF → W319 (R86)
- C3 Singer-Galois → W323 (R88)
- C4 derived ∞-cluster → W324 (R88)

So R88 sealings closed *only two* of the four (C3, C4). R86 sealings
closed C1, C2. The abstract is sloppy.

**Severity**: LOW (OPTIONAL). Cosmetic; only relevant to readers who
care about which round did what.

**Recommended fix**: rephrase line 21 as "R86–R88 sealings
(W318/W319/W323/W324/W325) which closed the last four W317-C
candidates".

---

## §4. Citation verification (sample 12 references)

I spot-checked 12 references for citation drift, scope misstatement,
or hand-waving:

| # | Citation | v9 statement | Cross-check | Verdict |
|---|---|---|---|---|
| 1 | Lindström 1969 J. Combin. Theory **6**, 211–212 | line 66, 797 | Standard reference | OK |
| 2 | Erdős–Turán 1941 | line 66 | Standard reference | OK |
| 3 | Singer 1938 / Bose–Chowla 1942 | line 66 | Standard | OK |
| 4 | W321 audit "5 defects D1–D5" | line 21, 263 | Verified against W321 §0 | OK |
| 5 | W323 §2.5 (FIB-SG) | line 271 | Verified against W323 §2.5 line 199ff | OK |
| 6 | W324 §7.2 Gap G1 | line 758 | Verified against W324 raw, see D2 | OK |
| 7 | W325 §6.4 sealing identity | line 241 | Verified against W325 §6.4 line 774 | OK |
| 8 | "W302 + W323-C combined" Survey row 4 | line 250 | W323 §6.4 confirms combining | OK but see D1 |
| 9 | W317-B status | line 263 (framing note) | W321 §0 says "publishable as survey-style organising note" | OK |
| 10 | W312-C conjecturality | line 437 (table row 7) | W321 §8.1 flags it; v9 omits | **DEFECT** D4 |
| 11 | "W323 = 7th Iron-Triangle case" | line 215, 322 | W323 §6.4 confirms 7th; but v9 Survey Table has it as row 4 | **DEFECT** D1 |
| 12 | "W324 = 9th Iron-Triangle case" | line 221, 323 | W324 §5 confirms 9th in *its* count; v9 Survey Table has it as row 10 | **DEFECT** D1 |

**Summary**: 9/12 OK, 3/12 have defects already identified (D1, D4).
No new defects from this sample. Citation discipline is *largely
adequate* but D1 and D4 demonstrate the persistent citation-drift
pattern at meta-claim level.

---

## §5. Scope verification (theorem-by-theorem, Thms. 32–38)

I focus on the v9-new Thms. 32–38 since Thms. 1–31 inherit from v8
with W313's D-fixes already applied (and W313 was an exhaustive
audit).

### 5.1 Theorem 32 (W323-C, Singer-Galois subsumption)

**Statement scope**: Singer–Galois quotient $\mathcal C_{SG}$ is a
Sidon-category admitting canonical $\pi_\sigma$, Sidon-faithful under
(FIB-SG), gives $\|S\|\le\sqrt N \cdot(1+o(1))$. Refines W302 Kummer
signature.

**Verification**:
- Existence of canonical $\pi_\sigma$ as left adjoint: W323 Lemma 2.2.2
  proves this.
- Sidon-faithfulness fails strictly but holds under (FIB-SG): W323
  Lemma 2.3.1 (fails) + Lemma 2.4.1 (holds under FIB-SG).
- Hilbert 90 collapse of multiplicative non-canonical: W323 §3.2
  Lemma 3.2.3.
- Motivic subsumption: W323 §4.4 Theorem 4.4.
- Class-field-theoretic refinement (cubic-residue concentration):
  W323 Lemma 4.3.2.

**Scope issue**: The conclusion $\|S\|\le\sqrt N \cdot(1+o(1))$ is
**conditional on (FIB-SG)** because the Sidon-faithfulness step uses
(FIB-SG) (W323 Lemma 2.3.1). v9 Thm. 32 statement says "Under the
fibre-injectivity hypothesis (FIB-SG) ... applies" — so it *is*
correctly hypothesised. But the abstract / §2.4 counts Thm. 32 as
"unconditional".

**Verdict**: Thm. 32 *statement* is correctly hypothesised; *count
classification* as unconditional is wrong. Same defect class as D2.

### 5.2 Theorem 33 (W324-C, derived ∞-cluster)

**Statement scope**: $\widetilde D_\Sigma^R$ falls under canonical-$\phi$
branch; gives $\|\mathcal S\|\le\sqrt{N^n}+O(N^{n/2-1/4})$; 9th
Iron-Triangle case.

**Verification**:
- Postnikov canonical $\phi$ existence: W324 §4 + Lurie HA 1.3.3.7.
  *Modulo Gap G1*: the canonical $\phi$ takes values in $\mathrm{Sp}$,
  not $\mathrm{FinAb}$ proper; W317 Def 3.1 needs spectral lift. W324
  §7.2 admits this.
- Fibre-injectivity for finite-type cluster algebras: W312 + Caldero–
  Chapoton.
- 9th case: see D1; the count "9th" is inherited from W324 raw and
  conflicts with v9 Survey Table.

**Scope issue**: paper itself says "Status: rigorous modulo a gap"
(line 233). Conditional theorem counted as unconditional. D1 + D2.

**Verdict**: same as Thm. 32.

### 5.3 Theorem 34 (W325-B, Freiman dimension separator)

**Statement scope**: $d(S_{BC})=2$, $d(S_{Sing})\to\infty$.

**Verification**:
- $d(S_{BC})=2$ (intrinsic $\mathbb Z$-construction): W325 §4.2.
- $d(S_{Sing})\to\infty$: W325 §4.4 via flat Fourier coefficients and
  Sanders 2012 PFR.
- Moments cannot separate: W325 §4.5.

**Caveat present**: Thm. 34 statement explicitly notes
"cyclic-vs-$\mathbb Z$ caveat: the dimension-2 claim is intrinsic to
the $\mathbb Z$-construction; the cyclic group analog needs care".

**Verdict**: Thm. 34 is correctly stated *with* caveat. Honest. ✓

### 5.4 Theorem 35 (W325-C, Plünnecke-Ruzsa sealed)

**Statement scope**: Plünnecke / Freiman / Sanders 2012 family cannot
improve Lindström for Sidon, via the $\|2S\|=k(k+1)/2 \le N$ identity.

**Verification**:
- Plünnecke vacuous at max doubling: W325 §2.2.
- Reverse Plünnecke vacuous: W325 §3.5.
- Sanders 2012 PFR vacuous: W325 §5.3.
- Set-theoretic sealing identity: W325 §6.4.

**Verdict**: Thm. 35 is correctly stated and proved. ✓ (But see D3:
this is *one* sealing, not two.)

### 5.5 Theorem 36 (W317-B Iron-Triangle Survey)

**Statement scope**: 10 Sidon-categorical cases with canonical
Sidon-functor and case-specific fibre-injectivity hypothesis; under
the hypothesis, Lindström-collapse applies.

**Verification**: case-by-case:
- Row 1 (W109): fibre-injectivity = W109 §3.5 line-exclusion. ✓
- Row 2 (W192-C): "abstract (W290 §4.4 restatement)" — but W321 D1
  identified that the W290 §4.4 restatement is *different from* the
  actual W192-C in W192 raw. v9 §4.16 framing note (line 444–450)
  *acknowledges* D1 but the Survey Table still lists the
  W290-restated version. ⚠ partial fix.
- Row 3 (W290): fibre-injectivity = W290 §2.3 non-degenerate cocycle.
  ✓
- Row 4 (W302 + W323-C combined): (FIB-SG) §2.5 + W302 §3.5. ✓
- Row 5 (W303-C $\mathbb E_n$-Alg): discrete $\pi_0$ trivially Sidon.
  ✓
- Row 6 (W308 skein): "by Sidon-definition construction" — slightly
  circular wording but acceptable.
- Row 7 (W312 cluster): "distinct $g$-vectors (finite-type)" — see
  D4, conjectural for general cluster algebras.
- Row 8 (W318 Drinfeld): "braided rigidity" — sealing 25 verified.
- Row 9 (W319 TMF): "chromatic-height-1 collapse" — sealing 26
  verified.
- Row 10 (W324-C): "rigid-indecomposable injectivity" — see D2, Gap
  G1.

**Verdict**: Thm. 36 is *correctly framed as a survey, not a
meta-theorem*. This is the W321 Option A absorbed correctly. ✓
qualitatively. But rows 2 (W192-C drift), 7 (W312 conjecturality), 10
(W324 Gap G1) inherit defects.

### 5.6 Theorem 37 (W324-B, derived g-vector)

**Statement scope**: $\mathbf g^{\mathrm{der}}_*$ is well-defined,
mutation-equivariant, with Bott collapse at $R=KU$; for $R=\mathrm{tmf}$
the detection claim ($\pi_{\ge 3}$ separates indecomposables) is
*conjectural*.

**Verdict**: Thm. 37 is *correctly stated* with explicit
conditionality; *count classification* as unconditional is wrong. Same
defect class as D2.

### 5.7 Theorem 38 (W323 §2.5, Sidon-faithfulness conditional on FIB-SG)

**Statement scope**: $\pi_\sigma|_{T_q}$ is bijective on
$\sigma$-transversals, $T_q$ Sidon in $\mathbb Z/N$ with
$\|T_q\|\sim(q+1)/3=\sqrt N/3+O(1)$.

**Verdict**: Thm. 38 is *correctly stated* with explicit
hypothesis (FIB-SG); App. D.7 conclusion "Theorem 38 ACHIEVED
conditionally on (FIB-SG)" makes the conditionality explicit; *count
classification* as unconditional is wrong. Same defect class as D2.

### 5.8 Theorem-by-theorem summary

| Thm | Scope statement | Count classification |
|---|---|---|
| 32 | OK (hypothesis explicit) | wrong: should be conditional |
| 33 | OK (Gap G1 acknowledged) | wrong: should be conditional |
| 34 | OK (caveat present) | unconditional ✓ |
| 35 | OK | unconditional ✓ |
| 36 | OK *as survey*, not theorem | correctly framed; rows 2/7/10 inherit defects |
| 37 | OK (conjectural detection acknowledged) | wrong: should be partial / conjectural |
| 38 | OK (conditional on FIB-SG) | wrong: should be conditional |

**Pattern**: 5 of 7 v9-new theorems are correctly *stated* with
explicit hypotheses but *miscounted* as "unconditional" in the
synthesis. This is the F1′ self-overstatement pattern at the level of
the v9 paper itself — exactly the failure mode W313 caught in v7.

---

## §6. Recommended actions for v10

If the author plans v10 (post-R89), the following actions are
recommended:

### 6.1 BLOCKING actions (must address)

**Action 1 (D1 + D2 combined).** Restructure §2 / abstract count as:

> "**35 unconditional theorems + 3 conditional theorems** (Thm. 32
> conditional on (FIB-SG); Thm. 33 conditional on (Gap G1 closure /
> spectral lift of W317 Def 3.1); Thm. 37 conditional on (Detection
> Conjecture for $R=\mathrm{tmf}$); Thm. 38 conditional on (FIB-SG))
> + 1 conjecture (Conj. 28) + 1 survey (Thm. 36)."

(Note: Thm. 32 also depends on FIB-SG per §5.1 above. So the
conditional count may be 4, not 3. Re-audit.)

**Action 2 (D1).** Reconcile Iron-Triangle ordinal labels. Pick one:
- **Option A**: drop W294/W298 from Survey Table (it stays as Thm. 23
  / Sealing 13 only). Re-label W323 = "row 4 (combined with W302)",
  W324 = "row 10". Update text "9th" → "10th" throughout.
- **Option B**: re-introduce W294/W298 as Survey Table row 8 (between
  W312 row 7 and W318 row 9 = old "8th case in W317"). This gives
  10 rows with W324 = "10th". Update text "9th" → "10th".

Option A is cleaner.

**Action 3 (D5).** Restate Conj. 28 as four-frontier conjecture, OR
add a 5th frontier that is a genuine separate ceiling.

### 6.2 NICE-TO-HAVE actions

**Action 4 (D3).** Drop sealing 30 OR find a genuinely independent
W325 paradigm. Honest count is 29.

**Action 5 (D4).** Add footnote to Thm. 36 row 7 (W312):
> "*Fibre-injectivity 'distinct $g$-vectors' is established for
> finite-type cluster algebras (Caldero–Chapoton); for general cluster
> algebras of marked surface $\Sigma$ this is W312-C conjectural.*"

**Action 6 (D6).** Demote F1″ to "F1′-meta subtype of F1′" in §5.2
and Observation 8, OR defend F1″'s independence from F1′.

### 6.3 OPTIONAL cosmetic actions

**Action 7 (D7).** Fix:
- §1.4 "§4.5" → "§4.25";
- §1.4 "Appendices A–C" → "Appendices A–H";
- Re-letter appendices in alphabetical order;
- Thm. 21 "App. K of v8" → either reproduce the definition in-line or
  add a new Appendix I.

**Action 8 (D8).** Abstract line 21: "R88 sealings ... closed the
last four W317-C counterexample candidates" → "R86 and R88 sealings
(W318, W319, W323, W324) closed the last four W317-C counterexample
candidates".

---

## §7. Final honest audit

### 7.1 What v9 gets right

- Absorbs W321 audit verdict (downgrading W317-A → W317-B Survey).
  ✓
- Adds F1″ as a labeled failure mode. ✓ (Though see D6.)
- Honestly registers Gap G1 in Thm. 33 and conditional FIB-SG in
  Thm. 32, Thm. 38. ✓ (Though see D2 for count.)
- W325 / W324 / W323 raw outputs are correctly summarized in §2.4,
  §4.19–4.22, App. D.1–D.7. ✓
- 1157 empirical configurations correctly attributed (373+712+72).
  ✓
- "No 1969+" claim consistently stated. ✓
- Eleven pioneering invariants correctly enumerated (App. C). ✓
- Methodology §H is candid about the F1+F1′+F1″ scaling pattern. ✓

### 7.2 What v9 gets wrong

- Counts conditional Thms. 32 / 33 / 37 / 38 as "unconditional"
  (D1 + D2). **BLOCKING**
- Iron-Triangle ordinals "7th" (W323) and "9th" (W324) don't match
  the 10-row Survey Table (D1). **BLOCKING**
- Conj. 28's 5 frontiers includes the 4th cumulant which §3.4.3 itself
  flags as not a separate ceiling (D5). **MEDIUM**
- "30 sealings" inflates 29 (D3). HIGH NICE-TO-HAVE
- Some details (W312-C conjecturality, F1″ newness, broken refs) are
  imperfect (D4, D6, D7, D8). LOW–MEDIUM

### 7.3 Pattern-alarm assessment

| Pattern | Origin | Match in W326 v9? |
|---|---|---|
| W206: load-bearing closure delegated | W203 | NO (no 1969+ claim) |
| W228: empirically wrong | W225-C | NO |
| W236: rate over-claimed | W231-Main' | NO |
| W262: circular (C7) | W260-C | NO |
| W285: off-by-factor + scope | W281 | PARTIAL (D2 = scope-misstatement on count) |
| W313: F1' self-overstatement | W309 v7 | YES (D2 + D3 + D5 = F1' instances at synthesis level) |
| W321: F1" meta-theorem softening | W317-A | NO (correctly absorbed; but D6 says F1" itself is over-categorised) |

**The v9 paper avoids the W206/W228/W236/W262 single-claim patterns**
and **correctly absorbs the W321 F1″ verdict**. But it **commits a
mild form of F1' at the v9-synthesis level**: counts inflated (38 vs
35; 30 vs 29; 10th vs 9th vs row 10; 5 frontiers vs 4). This is the
recurrent fingerprint of LLM-driven synthesis: every abstraction
transition leaks a small amount of overcounting / overstating.

The W327 audit's role is to catch this leak before arXiv submission.

### 7.4 Final verdict

**GAP, not REFUTED.** v9 is fundamentally honest and well-structured.
The eight defects D1–D8 are *fixable* without altering any
mathematical content; each is a *count / framing / labeling* defect,
not a content defect. The qualitative results survive intact.

The recommended v10 has the same theorems, sealings, invariants,
audits, with cleaner accounting:
- 35 unconditional + 3–4 conditional theorems
- 29 sealings
- 11 invariants
- 10 Iron-Triangle Survey cases (with W324 = 10th)
- 4 frontiers in Conj. 28
- 20 audit corrections (W327 audit would make it 21 if v9 → v10 is a
  v-audit)
- 7 failure modes (or 6 if F1″ demoted to F1′-meta)

**This audit (W327) is the 21st audit correction**, and the **8th
"publishable standalone" claim downgraded after independent audit**.
The pattern that "every publishable-standalone claim requires
downgrading after independent audit" now holds 8 / 8.

The audit-discipline principle of the campaign — that no v-version
survives a v-audit unrevised — applies to v9 as it did to v7 (W313 →
v8) and v8 W317-A (W321 → v9 with downgrade). v9 → v10 is the
natural next correction step.

Whether to attempt v10 *or* arXiv-submit v9 *with* the eight defects
flagged as "to be addressed in revisions" is a judgment call. I
recommend v10 for arXiv-quality.

---

## §8. Audit metadata

- **Time spent**: full read of W326 v9 (17073 words, 1416 lines);
  spot-check of W321 audit (line-level); spot-check of W323 §0, §6.4;
  spot-check of W324 §5, §6; spot-check of W325 §6.
- **Audit methodology**: same protocol as W313 (R85 → W309 v7) and
  W321 (R87 → W317-A): cover-to-cover read with pattern-alarm
  monitoring, then cross-check load-bearing citations against
  predecessor raws, then theorem-by-theorem scope check, then
  consolidated defect table.
- **Sub-agent role**: independent auditor (W327, R89-pre).
- **Audit modality**: synthesis-paper audit (F1' modality from W313
  pipeline), with F1" sub-pattern checks (from W321 pipeline).
- **No new mathematics introduced**: this audit catalogues v9's
  defects against its own statements and against predecessor raws; it
  does not extend any theorem or seal any new paradigm.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
2026-05-19

**W327 audit raw, R89-pre. GAP — 8 substantive defects (D1–D8). 3
BLOCKING, 1 HIGH, 3 MEDIUM, 1 LOW. 21st audit correction. 8th
"publishable-standalone" claim downgraded. F1′ pattern at v9-synthesis
level (count inflation: 38/35, 30/29, 9th/10th, 5/4). W321 D1–D5
absorption verified except for partial gap on W312-C conjecturality
(D4) and inherited W192-C drift in Survey Table row 2.**
