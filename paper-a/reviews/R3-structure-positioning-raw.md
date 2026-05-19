# R3 — Structure, Positioning, Split Assessment

**Paper**: An explicit cube-count formula for integer Sidon sets and the first
cyclic $U^3$ analysis of a classical Bloom--Golomb pair
**Author**: Lightman Chang (Independent Researcher)
**Reviewer**: R3 (Structure, Positioning, Split) — Phase 4b, single round
**Date**: 2026-05-19
**Source**: `/root/proof/paper-a/paper.tex` (871 lines, 12-page PDF, ~5,189 body words)

---

## 0. Executive summary

Two top-level theorems: a closed-form cube-count formula (Thm 1.1) and a
cyclic $U^3$ analysis of the Bloom--Golomb pair $(R(3,-2), S(3,-2))$
(Thm 1.2). The pairing is essential — Thm 1.1 gives integer-side rigidity
and Thm 1.2 shows it breaks at moderate cyclic moduli. The paper does not
overclaim a deep "structure theorem"; framing is honestly modest ("two-line
corollary", "not deep", "Gowers-norm reading of a 49-year-old example").
Bloom--Golomb attribution is unmissable (abstract + §1.2 + §4.1 + §5.2 +
bibliography). Lemma 4.5 (the candidate "hidden gem") is visibly partial
and correctly disclosed in Remark 4.7 as numerically certified but
algebraically incomplete; no split warranted. Three most likely referee
objections are 2/3 strongly preempted and 1/3 adequately but back-loaded.
No BLOCKING structural defects.

---

## 1. Main-result focus

Two top-level theorems:

- **Thm 1.1**: $T_k(S) = n + kn(n-1)$ for Sidon $S$, $|S|=n$, $k \ge 1$.
- **Thm 1.2**: centered $\|f_A\|_{U^3}^8$ vs $\|f_B\|_{U^3}^8$ agree at
  $N \in \{37,47,53\}$, differ at $N \in \{41,43\}$; mechanism is the
  doubling-relation count $M_5^{(N)}$.

A strict "one main theorem" purist might object. However:
(a) Thm 1.1 alone is too thin — a two-line corollary inviting "so what?".
(b) Thm 1.2 alone is unmotivated — without Thm 1.1's rigidity, the
$U^3$ inequality at $N=41,43$ has no narrative anchor.

The pairing is therefore essential. The abstract leads with the formula
and applies it; §1.2 has the clean transition "By Theorem 1.1,
$T_k(A)=T_k(B)$ for every $k$. The natural question is whether their
indicator functions distinguish on the cyclic Gowers norm". This is the
right rhetorical move. No split into two papers.

The title (~30 words including subtitle) is at the long end of acceptable.
Not blocking. **SUGGESTION (E1)**: consider "An explicit cube-count
formula and a cyclic $U^3$ analysis of a Bloom--Golomb Sidon pair".

**Verdict §1**: PASS.

---

## 2. Split assessment

Looking specifically for theorem-ready content buried as a lemma/appendix.

### Lemma 4.5 (sub-cube factoring) — user-flagged

Lemma states every non-wraparound contribution to $P_T^{(N)}(S)$ factors
through $r_{S-S}$.

**Theorem-ready as standalone?** No, for three reasons:

1. The full algebraic enumeration of every $T \subseteq \{0,1\}^3$
   contribution — the thing that would make it a structural theorem — is
   explicitly deferred (Remark 4.7). The lemma proves only the factoring
   step, not a closed form in $r_{S-S}$.
2. The lemma's content is tautological after one observes that the
   affine constraint $x + \omega \cdot h = s_\omega$ pins
   $(x; h_1, h_2, h_3)$ as a $\Z$-linear function of $\{s_\omega\}$, so
   distinct integer linear systems with the same coefficient matrix and
   the same multiset $\{s_\omega - s_{\omega'}\}$ have matching solution
   counts. This is standard; the substance is in the cyclic reduction
   (Thm 1.2), not the lemma.
3. The lemma is used in the same section it's stated. Pulling it out
   leaves Thm 1.2 unsupported.

**Verdict**: Lemma 4.5 stays where it is, with its honest partial scope.

### Remark 4.5 / 4.6 / 4.7

Honestly framed as numerical-only. meta.md correctly identifies A-G1 and
A-G2 as "honestly disclosed as numerical-only at their deepest level".
No hidden theorem.

### §3 (Proof of Thm 1.1)

Self-contained, ~70 lines. The formula is genuinely a two-line corollary
of Lemma 3.1 (parallelogram exclusion). Cannot be a standalone
research announcement.

**Verdict §2**: PASS — no split needed.

---

## 3. Positioning safety

The Phase 2 audit downgraded novelty 75% → 55% after Bloom--Golomb 1977
surfaced. Has the draft absorbed this downgrade?

### 3a. Title overclaim?

Title contains "first cyclic $U^3$ analysis of a classical Bloom--Golomb
pair". The word "first" does work.

Defensible interpretation: the *cyclic-$U^3$ angle* on this pair is new.
Bloom 1977 and Bloom--Golomb 1977 study integer-homometric Sidon pairs,
not Gowers norms. Erickson--Jones 2024 (meta.md mentions, optional cite)
covers $\Z_n$-homometric context but, as far as I can tell, does not
compute cyclic $U^3$ for this pair. So "first cyclic $U^3$ analysis"
appears narrowly honest; the qualifier "of a *classical* Bloom--Golomb
pair" makes clear that the pair is classical and only the angle is new.

Risk: a strict referee may push back on "first". **SUGGESTION (S2)**:
soften to "a cyclic $U^3$ analysis" — fully safe, loses nothing.

### 3b. Abstract overclaim?

Sentence-by-sentence:
- "we *record* the explicit closed form" — verb "record" is honest, not
  "discover" or "prove for the first time".
- "$k=2$ case is the classical Sidon identity recorded in Tao--Vu and
  Kowalski" — correct attribution.
- "$k \ge 3$ is a two-line corollary..., not found stated explicitly in
  the surveyed literature" — perfectly hedged.
- "As an application we revisit the homometric Sidon pair $(R(3,-2),
  S(3,-2))$ from the Bloom--Golomb two-parameter family (Bloom 1977;
  Bloom--Golomb 1977)" — *immediate* attribution in the abstract.
  Strongest defense against "did you know this was already done?".
- "We prove, however, that the centered cyclic $U^3$ norms... differ" —
  genuine new contribution, correctly stated.

No overclaim, no false causality. PASS.

### 3c. Bloom--Golomb credit

The paper cites Bloom--Golomb in: abstract; §1.2 (full paragraph with
$(A,B) = (R(3,-2), \refl_{18} S(3,-2))$ identification);
Gilbert--Postpischil 1994 added for the "all 6-mark pairs are
Bloom--Golomb" result; §4.1 (rederives identification); §5.2 ("known for
nearly half a century"); bibliography (first two entries). The
acknowledgment in §7 even credits the *adversarial review process* for
surfacing this — goes one further in transparency.

**Verdict 3c**: STRONG PASS.

### 3d. Is the "cyclic $U^3$ analysis" framing honest?

§4 is "Identifying $(A,B)$", "Sidon verification", "Numerical $U^3$
table", "The mechanism: doubling-relation count". The "analysis" is:
(i) identify, (ii) compute the table, (iii) propose a mechanism and
verify numerically. The §1 phrasing "we prove that the centered cyclic
$U^3$ norms differ" *is* correct (exact rational computation = proof of
the numerical inequality), but the *mechanism* is only numerically
certified; the algebraic enumeration is deferred (Remark 4.7).

**The honesty is back-loaded.** A referee reading §1 and skimming §4 may
miss the scope disclosure that sits at the bottom of §4.4.

**SUGGESTION (S1, most important)**: front-load the scope disclosure
into §1.2 immediately after Thm 1.2's statement. Suggested wording:

> "The mechanism via $M_5^{(N)}$ is established by exact rational
> computation; the algebraic step (Lemma 4.5) accounts for all
> $r_{S-S}$-determined contributions, while a closed-form expression of
> $\|f_A\|_{U^3}^8 - \|f_B\|_{U^3}^8$ as a linear combination of
> level-set differences $\nu_S(\pm N)$ is left to follow-up work."

This single edit converts Objection #2 (below) from "ADEQUATE" to
"STRONG" preemption.

---

## 4. Folklore test

> Could a competent additive-combinatorics expert have written this
> in 2 days without the campaign?

**Thm 1.1, yes; Thm 1.2, no.**

- Thm 1.1: a two-line corollary of the parallelogram property. An
  expert would derive this in an afternoon. The reason it doesn't
  appear in Tao--Vu or Kowalski is that they stop at $k=2$ (the
  energy case) — the $k \ge 3$ formula is a sanity check rather than
  a tool. Folklore-adjacent. The paper's "two-line corollary, not deep"
  framing is the only honest way to present it.

- Thm 1.2: requires (i) thinking to compute cyclic $U^3$ on a specific
  Bloom--Golomb parameter, (ii) noticing the $N=41,43$ vs $37,47,53$
  pattern, (iii) identifying the doubling relation $L = 2s_1 - s_2 -
  s_3 - s_4 + s_5$ as discriminator, (iv) verifying via level-set
  decomposition. Steps (i)–(iv) together represent a genuine
  numerical-exploration contribution that requires luck or a campaign.
  Not 2-day work.

**Folklore-test verdict**: the paper *as a unit* passes because Thm 1.2
carries the substantive contribution. The paper's framing matches this
(Thm 1.1 "not deep"; Thm 1.2 "first cyclic $U^3$ analysis"). 55% net
novelty is defensible; I would award slightly higher (~60%) since the
doubling-relation mechanism is a clean conceptual contribution
independently of whether the pair is classical.

---

## 5. Discussion + Open Problems

**§5 (Discussion)**: ~25 lines total, well under 1.5 pages. §5.1
(integer rigidity vs cyclic flexibility), §5.2 (homometric/turnpike
literature). Crisp, no padding. PASS.

**§6 (Open Questions)**: four questions, all precise:
- (Q1) Other Bloom--Golomb $(u,v)$ pairs — precise.
- (Q2) Characterisation of exceptional moduli — well-posed.
- (Q3) Higher uniformity (length-$(2k-1)$ relation with doubled
  coefficient) — precise; the natural generalisation.
- (Q4) $B_h$-extension of Thm 1.1 — precise; the expected polynomial
  form is stated.

None are vague "is there a structural characterisation of ...". PASS.

**SUGGESTION (S4)**: run the cyclic $U^3$ comparison on 2–3 additional
$(u,v)$ before submission and add a one-paragraph remark. Cheap (script
exists) and would substantially strengthen the "mechanism, not
coincidence" reading.

---

## 6. Introduction structure (4-question test)

**Q1: What's the problem?** §1.1 ¶1: cube counts $T_k(S)$ are the
basic configurations controlled by $U^k$. The problem is implicit
("what is $T_k$ for Sidon?") — slightly back-burnered but acceptable
given the audience.

**Q2: Why does it matter?** §1.2: Thm 1.1 forces $T_k(A)=T_k(B)$ for
homometric pairs, so integer $U^k$ can't distinguish — the cyclic
question becomes the interesting one. Motivation is clear.

**Q3: What have others done?** Erdős–Turán, Lindström, Singer,
Bose–Chowla (size bounds); Tao–Vu, Kowalski ($k=2$); Shkredov
(higher-energy); Cilleruelo–Timmons ($k$-fold); Ortega–Prendiville
(Sidon-uniformity); Bloom, Bloom–Golomb, Gilbert–Postpischil
(homometric); Skiena–Smith–Lemke (turnpike). Comprehensive. §1.3
(Notational Disambiguation) preempts the Shkredov / Cilleruelo–Timmons
notational collision — strong move.

**Q4: What does this paper add?** §1.2 final paragraph: "(a) the
cube-count rigidity that forces $T_k(A)=T_k(B)$, and (b) the
identification of a specific doubling relation as the modular
mechanism". Crisp.

**Verdict §6**: PASS on all four.

---

## 7. Abstract vs Introduction consistency

Sentence-by-sentence cross-check:

| Abstract claim | §1 expansion | match? |
|---|---|---|
| $T_k = n + kn(n-1)$ | Thm 1.1 | yes |
| $k=2$ is classical | §1.1 ¶3 | yes |
| $k \ge 3$ two-line corollary | §1.1 ¶3 | yes |
| $(R(3,-2), S(3,-2))$ is Bloom–Golomb | §1.2 | yes |
| $T_k(A)=T_k(B)$ forced | §1.2 ¶3 | yes |
| Cyclic $U^3$ differs at 41,43; agrees at 37,47,53 | Thm 1.2 | yes |
| Doubling relation $L$ as mechanism | Thm 1.2 + §4.4 | yes |

No overclaim. No false causality. PASS.

---

## 8. Submission venue prediction

| Venue | Fit | Acceptance estimate |
|---|---|---|
| Integers | **Best**; short Sidon notes are bread-and-butter | 55–70% w/ minor rev |
| EJC Notes | Good; slightly higher novelty bar | 35–50% w/ minor rev |
| JIS | Odd fit — no OEIS sequence emerges; cyclic $U^3$ table too short | 25–40% |
| Discrete Math short note | Tougher than Integers/EJC Notes for this novelty level | 20–30% |

**Ranking**: Integers > EJC Notes > Discrete Math > JIS. This swaps JIS
and Discrete relative to meta.md (because JIS prefers OEIS-connected
results). Not strongly disagreeing — JIS is just an odd fit for a
non-sequence result.

**Strategy**: arXiv → Integers; if rejected, EJC Notes. Endorse meta.md plan.

Main risk at Integers: a reviewer who reads "first cyclic $U^3$ analysis"
and pushes back on "first" (mitigated by S2), or one who insists on full
algebraic closure of A-G1 (mitigated by S1).

---

## 9. Top-3 referee objections (preemption check)

### Objection #1: "Theorem 1.1 is folklore."

A referee points out that axiality of Sidon cubes + counting axial
cubes gives $n + kn(n-1)$ in an afternoon; the $k=2$ case is classical
and the extension is essentially a sanity check.

**Preempted?** Yes:
- Abstract: "two-line corollary of the same parallelogram-exclusion lemma".
- §1.1 final ¶: "not as a deep result"; lists five surveyed references
  (Tao–Vu, Kowalski, O'Bryant, Ortega–Prendiville, Shkredov,
  Cilleruelo–Timmons) and states "we have not found the closed form...
  explicitly written down".

Defense: "we don't claim it's deep, we claim it's not recorded, and we
surveyed the obvious places." This is the right move. **GOOD preemption.**

### Objection #2: "Mechanism is numerically certified, not algebraically proved."

A referee reads §4.4 and notices that Lemma 4.5 proves only that
non-wraparound contributions factor through $r_{S-S}$; the level-set
decomposition via $\nu_S(\pm N)$ is computed numerically. The
"explanation" is a numerical pattern, not an algebraic identity.

**Preempted?** Partially. Remark 4.7 ("Scope of §4.4.1") explicitly says
the closed-form expression is left to follow-up. **This is the strongest
referee objection and the paper's preemption is back-loaded** — one
paragraph deep in §4 that a §1+§5 skimmer would miss.

Mitigation: **S1** (front-load the disclosure to §1.2). **ADEQUATE but
back-loaded — strongly recommend S1.**

### Objection #3: "This is Gilbert–Postpischil 1994 + a numerical computation."

A referee familiar with the literature points out that
Gilbert–Postpischil 1994 already established all $|S| \le 12$
homometric Sidon pairs are Bloom–Golomb; the paper then computes
cyclic $U^3$ on one such pair. "Homework exercise in Gowers norms?"

**Preempted?** Yes, explicitly:
- §1.2 ¶4: "(a) cube-count rigidity that forces $T_k(A)=T_k(B)$, and
  (b) identification of a specific doubling relation as the modular
  mechanism. Both items appear to be new; neither is deep."
- §5.2: "None of these works asks for the cyclic $U^k$ behaviour... Our
  Theorem 1.2 is therefore a Gowers-norm reading of an example whose
  existence... has been known for nearly half a century."

The (b) clause — doubling relation as discriminator — is the genuine
structural insight. **STRONG preemption.**

---

## 10. Other observations (not blocking)

- **§5.1 final paragraph**: "...is \S\ref{sec:open}" is grammatically
  broken (the noun phrase lacks a verb). Should read "...is left as an
  open question in \S\ref{sec:open}." MINOR EDIT (E2).
- **§1.3 (Notational disambiguation)**: excellent — preempts the
  Shkredov/Cilleruelo–Timmons collision. Keep.
- **§4.3 numerical table**: 6 significant figures, text says
  "six-significant-figure roundings of exact rationals" — correct honesty.
- **§4.2 final ¶**: confirms $A,B$ are not related by translation/
  reflection via consecutive-gap sequences $(1,4,2,8,3)$ vs $(1,2,5,6,4)$.
  Good — preempts another likely referee question.

---

## 11. Aggregated checklist

| Check | Result |
|---|---|
| Single main theorem? (pair is essential) | PASS |
| Lemma 4.5 / appendix content needs split? | PASS (no split) |
| Title overclaim? | borderline (suggest soften) |
| Abstract overclaim? | PASS |
| Bloom–Golomb credit adequate? | STRONG PASS |
| Cyclic $U^3$ scope honesty | PASS (back-loaded → S1) |
| Folklore test | PASS (Thm 1.2 carries) |
| Discussion ≤ 1.5 pages? | PASS |
| Open Problems precise? | PASS |
| Introduction 4-question test | PASS |
| Abstract vs Introduction consistency | PASS |
| Venue fit (Integers best) | PASS |
| Top-3 objections preempted? | 2/3 STRONG, 1/3 ADEQUATE-back-loaded |

---

## 12. BLOCKING / SUGGESTION list

### BLOCKING
None.

### SUGGESTION (rank-ordered)

**S1 (most important). Front-load the algebraic-scope disclosure for
Theorem 1.2.** Move (or duplicate) Remark 4.7's content into §1.2
immediately after Thm 1.2. See §3d above for suggested wording. This
single edit converts Objection #2 from ADEQUATE to STRONG preemption.

**S2. Soften "the first cyclic $U^3$ analysis" → "a cyclic $U^3$
analysis"** in title and §1.2. The word "first" is defensible but
invites pushback; "a" is fully safe.

**S3. Run cyclic $U^3$ on 2–3 additional Bloom–Golomb $(u,v)$ pairs**
before submission and add a remark in §6 with results. Cheap, would
strengthen the "mechanism, not coincidence" reading.

**S4** (optional). Add Erickson–Jones 2024 (arXiv:2412.08997) cite if
relevant to §5.2.

### MINOR EDITS

**E1**. Title is long. Consider "An explicit cube-count formula and a
cyclic $U^3$ analysis of a Bloom–Golomb Sidon pair".

**E2**. §5.1 final ¶ grammar: "...is \S\ref{sec:open}" → "...is left as
an open question in \S\ref{sec:open}".

---

## 13. Summary

Structurally clean, honestly positioned, adequately credits
Bloom–Golomb 1977. The two-theorem structure is justified by the
formula/counterexample pairing. Lemma 4.5 should not be split. Folklore
test passes via Thm 1.2's non-trivial mechanism (doubling relation as
modular discriminator). Three most likely referee objections are 2/3
strongly preempted; the back-loaded scope disclosure for Thm 1.2 (S1)
is the main fix. Submission strategy (arXiv → Integers) sound; estimated
acceptance at Integers 55–70% with minor revision.

---

**Recommendation**: Minor revision

**VERDICT: PASS**

---

CΛ / Lightman Chang
R3 — Structure, Positioning, Split
Phase 4b, single round
2026-05-19
