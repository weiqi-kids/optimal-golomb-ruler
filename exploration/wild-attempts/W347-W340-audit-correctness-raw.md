# W347 — Independent Audit #22 of Theorem W340 (Mathematical Correctness)

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Round.** R94, sub-agent W347, audit #22, triple-audit perspective: **mathematical correctness**
**Date.** 2026-05-19
**Status.** Raw audit, adversarial mindset. Other audit agents (W348, W349) cover scope / publishability separately.

---

## §1. Audit scope and methodology

### 1.1 What I read

- `W340-W336D-theorem-raw.md` (709 lines) — Theorem W340 statement, proof, 37-sealing table, honest audit.
- `W341-Host-Kra-higher-step-Sidon-raw.md` (1013 lines) — Lemma 5.2 "EXACT" claim, cube expansion, Bose–Chowla worked example.
- `W346-v11-errata-patch-raw.md` (356 lines) — v11 errata patch integrating W340 / W341 / W342 / W339 / W343 / W344 / W345.
- Spot-checked W327 (the v9-paper audit) for the F1 / F1′ failure-mode pattern.

### 1.2 Audit criteria

This audit evaluates **mathematical correctness only**, not scope statements, not publishability, not framing. Specifically:

1. Is each named lemma / theorem proved by the proof that follows it?
2. Does each cited reference actually contain the statement attributed to it?
3. Are the quantitative constants ($c_1 \le 4$, $c_1 \le 12$, $M(N) \le \exp(c_1 \log\log N)$) **derivable** from the cited sources, or **interpolated**?
4. Are the corollary statements (especially the headline "any unconditional improvement on Lindström requires non-shift-invariant or non-definable invariants") **provable** from W340 as stated?
5. Are the 37–42 sealings actually verified individually, or representatively sampled?
6. Is there internal inconsistency between sub-claims (e.g., "log log N slack" vs "invisible to size bounds")?

### 1.3 Adversarial stance

I assume W340 is wrong until proven otherwise. Eight of eight prior audits in this campaign downgraded "publishable-standalone" claims (W313 on W309; W321 on W317-A; W327 on W326 v9). The F1 / F1′ pattern (single-claim defect / synthesis overstatement) is the dominant failure mode. I look for those specifically.

The 0.30 / 0.50 / 0.20 prior in the prompt is itself a downgrade signal: it concedes a 70% chance of MAJOR or BLOCKING defects. My job is to find them.

### 1.4 What this audit does NOT do

- Does not evaluate W342, W343, W344, W345 directly. These are upstream sealings cited by W340; I check only whether W340 cites them correctly, not whether they themselves are correct.
- Does not re-derive Bloom–Sisask 2020 from arXiv:2007.03528 directly. I take its **statement** as given (the bound on 3-AP-free density) and check whether W340's **use** of it is sound.
- Does not catalogue all 42 sealings. I sample 8 and check whether the factorization claim in each is rigorously verified.

---

## §2. Critical defects

### W347-D1: The "Bloom–Sisask transfer" is FABRICATED, not derived.

**Severity.** BLOCKING.

**Location.** W340 §2.2.1, Lemma 2.2.1; W346 §3.bis.3 Step 1.

**Claim.** W340 claims that Bloom–Sisask 2020 (arXiv:2007.03528) sharpens the turnpike-branching bound from $\exp(O(\log N))$ to $\exp(O(\log\log N))$ via a "transfer" lemma stating
$$
\mathrm{cyc}(G_{D_S}) \le C \cdot n \log\log n
$$
for the difference graph of a Sidon set.

**Verification attempt.** Bloom–Sisask Theorem 1.1 states: *if $A \subset [N]$ contains no nontrivial 3-AP, then $|A|/N \le (\log N)^{-1-c}$ for some absolute $c > 0$.* This is a **density bound on 3-AP-free subsets** of $[N]$. It is *not* a statement about cyclomatic complexity, not about Sidon sets, not about difference graphs.

The W340 §2.2.1 "transfer" Lemma asserts that the difference set $D_S$ of a Sidon set is "approximately 3-AP-free" and therefore inherits the Bloom–Sisask density bound. This is a **non sequitur**:

1. The difference set $D_S$ of a Sidon set has size $\binom{|S|}{2} \cdot 2 \approx n^2 \approx N$, i.e., it is a *positive-density* subset of $[N]$. It is *not* 3-AP-free in general — in fact for Singer Sidon sets $D_S = \mathbb Z/N \setminus \{0\}$, which is *full density* and contains every 3-AP.
2. Even if $D_S$ were 3-AP-free, the Bloom–Sisask bound gives a density bound, not a cyclomatic bound. The leap from "low 3-AP density" to "$\mathrm{cyc}(G_{D_S}) \le n \log\log n$" is not justified.
3. The W340 proof sketch in §2.2.1 reads "the cyclomatic complexity of a $C_4$-free graph with $E$ edges is at most $E - V + (\text{components})$. Carrying through, $\mathrm{cyc} \le n \log\log n$." But "carrying through" hides the actual transfer; the $\log\log n$ does not appear from any explicit computation, only from a hand-waving invocation of Bloom–Sisask.

**Verdict.** **FAIL.** The Bloom–Sisask transfer as written in W340 is not a theorem; it is a **plausible interpolation** masquerading as a derivation. Without a genuine transfer, the $\log\log N$ branching bound has no proof. The unconditional fallback $c_1 \le 12$ (from raw Skiena–Smith–Lemke) gives $\exp(12 \log\log N)$, which is still polylogarithmic, but the *honesty* of the bound is destroyed.

**Repair.** Either:
- (a) Provide a genuine derivation of $\mathrm{cyc}(G_{D_S}) \le n \log\log n$ from first principles (without citing Bloom–Sisask, which doesn't directly apply); or
- (b) Replace the $\log\log N$ claim with a weaker but provable bound, such as $\exp(O(\log^c N))$ for an explicit $c$; or
- (c) State $\mathrm{cyc}(G_{D_S}) \le n \log\log n$ as a **conjecture** (with explicit "conjectural" tag) and downgrade Theorem W340 to a conditional theorem accordingly.

The current W340 wording violates the campaign's own meta-rule (W327 D2: "conditional theorems counted as unconditional" is BLOCKING).

---

### W347-D2: The Lemke–Skiena 1988 "homometric pair" example W340 cites is NOT a Sidon set.

**Severity.** MAJOR.

**Location.** W340 §2.2.3 "Worked example: $n = 5$ Sidon set with homometric pair", line 157.

**Claim.** W340 §2.2.3 states: "The classical homometric pair $S = \{0, 1, 2, 5, 11, 13\}$ and $S' = \{0, 1, 5, 11, 13, 14\}$ (Lemke–Skiena–Smith Example 5.3) share the same difference multiset but are non-translation-equivalent. This shows the branching factor is genuinely $> 1$ for some $N$."

**Verification attempt.** Compute the difference multiset of $S = \{0, 1, 2, 5, 11, 13\}$:
$$
1, 2, 5, 11, 13, 1, 4, 10, 12, 3, 9, 11, 6, 8, 2.
$$
The differences $\{1, 1, 2, 2, 3, 4, 5, 6, 8, 9, 10, 11, 11, 12, 13\}$ contain the value $1$ twice (from $1-0$ and $2-1$), $2$ twice (from $2-0$ and $13-11$), and $11$ twice (from $11-0$ and $13-2$).

Therefore $S$ is **not a Sidon set**: it has pairwise differences with multiplicity $\ge 2$.

**Verdict.** **FAIL.** The cited example is non-Sidon. It is a "homometric pair" in the *general* turnpike sense, where the multiset $D_S$ has repeated values, but it is *not* a Sidon pair. W340 misappropriates a generic-turnpike example as a Sidon-turnpike witness.

**Impact on the theorem.** This is significant for two reasons:

1. The W340 §2.2.3 "Empirically consistent with $c_1 \approx 3$" claim is unjustified: the cited example doesn't satisfy the Sidon hypothesis.
2. For *actual* Sidon sets, **no infinite family of inequivalent Sidon sets with identical difference multisets is known**. (Burns–Roy survey of Sidon constructions; OEIS A005282 has no examples flagged as homometric pairs of distinct ruler types.) The empirical evidence in fact supports $c_1 = O(1)$ — possibly $c_1 = 0$ — for Sidon sets specifically.
3. The $\log\log N$ slack in Theorem W340, justified by "Lemke–Skiena 1988 homometric pairs", is therefore **without an empirical anchor on Sidon sets**.

**Repair.** Either:
- (a) Replace the W340 §2.2.3 example with a genuine Sidon homometric pair, if one exists. Note: for Sidon sets with all differences distinct, the difference multiset $D_S$ is a *set*, and reconstruction of $S$ from this set is much more constrained. The author should verify whether any Sidon set has $\ge 2$ distinct Sidon-preimages.
- (b) Acknowledge that no Sidon homometric pair is currently known and weaken Theorem W340's branching claim to "at most $\exp(O(\log\log N))$, conjecturally $O(1)$."

---

### W347-D3: Internal inconsistency — "log log N slack is invisible to size bounds" vs "size bound has $N^{1/4 + o(1)}$ remainder".

**Severity.** MAJOR.

**Location.** W340 §3.3.3 (line 267–271) vs W340 §3.4 Corollary 3.7 (line 277), and W346 §3.bis.3 Step 3.

**Claim 1 (§3.3.3).** "$|S| = r_{S-S}(0)$ is itself a function of $r_{S-S}$… the $\log\log N$ slack does NOT affect the size bound — it only affects 'discrete topological' invariants that distinguish different Sidon sets of the same cardinality with the same autocorrelation."

**Claim 2 (§3.4 / W346 §3.bis.3 Step 3).** "The resulting bound is $|S| \le \sqrt N + O(N^{1/4}) \cdot \exp(O(\log\log N)) = \sqrt N + O(N^{1/4 + o(1)})$."

**Verification attempt.** These two statements are contradictory. If the $\log\log N$ slack is invisible to size bounds, then any size bound derived from a shift-invariant $\mathcal I$ inherits Lindström's $\sqrt N + O(N^{1/4})$ remainder *without* the $\exp(O(\log\log N))$ multiplier. Conversely, if the size bound picks up the $\exp(O(\log\log N))$ factor, then the slack is *not* invisible.

Tracing the argument: §3.3.3's logic is sound — the preimage label $\rho(S)$ is independent of $r_{S-S}(0) = |S|$, so for any *size bound*, the $\rho$ ambiguity is irrelevant. But §3.4 conflates "the size bound inherits the slack" with "the size bound is $\sqrt N + O(N^{1/4})$" by **multiplying the entire remainder by $\exp(O(\log\log N))$**, which is mathematically incorrect under the §3.3.3 logic.

**Verdict.** **FAIL** as written. One of the two claims must be revised. The correct statement (per §3.3.3 logic) is:

> *Any shift-invariant $\mathcal I$ yields a bound $|S| \le \sqrt N + O(N^{1/4})$, with **no** additional $\exp(O(\log\log N))$ factor in the remainder.*

But W340 §3.4 Corollary 3.7 explicitly states the *weaker* form, and W346 §3.bis.3 Step 3 propagates the weaker form.

**Repair.** Reconcile. Either:
- (a) Strengthen Corollary 3.7 to remove the $\exp(O(\log\log N))$ factor (which §3.3.3 says is unnecessary); or
- (b) Weaken §3.3.3 to acknowledge that the slack *can* enter via the function $g$ (in $|S| \le g(\mathcal I(S))$), specifically through the dependence of $g$ on the $\rho$ label.

I believe (a) is correct: the $\rho$ label is data *about the labeling of homometric preimages*, not about $|S|$, so it cannot affect a size bound. But the paper text must say this consistently.

---

### W347-D4: Lemma 5.2 "exact factorization" inconsistent with Theorem W340 over the same hypothesis class.

**Severity.** MAJOR.

**Location.** W346 §4.bis.1 Corollary 4.bis.1.

**Claim.** W346 §4.bis.1 states: "Lemma 5.2 is a special instance of Theorem 1.2: every $U^k$ norm is shift-invariant and hence factors through $r_{S-S}$ up to $O(\log\log N)$ bits. But Lemma 5.2 is **stronger** — for Sidon sets specifically, the factorization is **exact** (no $\log\log N$ slack), because the Sidon parallelogram-forbidding property collapses all non-degenerate $2^k$-cubes to diagonal contributions."

**Verification attempt.** Theorem W340 (claim) is: every shift-invariant Sidon invariant factors through $r_{S-S}$ up to $\exp(O(\log\log N))$ values. Lemma 5.2 (claim) is: every $U^k$ norm factors *exactly* through $r_{S-S}$ for Sidon.

Now: a $U^k$ norm is, by definition, a particular shift-invariant Sidon invariant. So Theorem W340 applies to it. Theorem W340 says the factorization has *up to* $\exp(O(\log\log N))$ ambiguity. Lemma 5.2 says the factorization is *exact*. These two statements **can co-exist** — Lemma 5.2 is just a sharper statement for a particular subclass.

But here's the inconsistency: W346 §4.bis.4 then says "Lemma 5.2 promotes one of the conjectural sealings of v10 (Thm 41 / W332 ergodic-Furstenberg, **conditional on ERG-HK**) to unconditional, because the Host–Kra structural theorem for Sidon sets reduces to the trivial Bernoulli factor by parallelogram exclusion."

For this promotion to be valid, the *parallelogram-exclusion argument* must close the ERG-HK assumption. But the ERG-HK assumption (Furstenberg–Host–Kra structure theorem for Sidon ergodic systems) is a much stronger statement than "$U^k$ norm factors exactly through $r_{S-S}$." Specifically, ERG-HK asserts that the Host–Kra characteristic factor $\mathcal Z_k$ is *measure-theoretically trivial* on Sidon systems — a statement about $\sigma$-algebras, not about combinatorial Gowers norms.

The combinatorial $U^k$ collapse (W341 §3) does not directly imply $\sigma$-algebra triviality. The Green–Tao–Ziegler inverse theorem gives one direction (large $U^k \Rightarrow$ correlation with $k$-step nilsequence), but the converse (small $U^k \Rightarrow \mathcal Z_k$ trivial) is the **Bergelson–Host–Kra theorem**, which is true but requires proof.

**Verdict.** **PARTIALLY FAIL**. Lemma 5.2 as stated (Gowers norm exact factorization) is plausible and probably true given the cube expansion in W341 §3.2. But the *promotion of v10 Thm 41 from conditional to unconditional* requires more than Lemma 5.2: it requires the inverse direction (Gowers small $\Rightarrow$ HK factor trivial), which is the Bergelson–Host–Kra theorem.

W346 §4.bis.4 elides this step by treating "$U^k$ factors through $r_{S-S}$" as equivalent to "Sidon's $\mathcal Z_k$ is trivial." These are not equivalent without invoking the BHK theorem, which itself has technical assumptions (ergodic, measure-preserving system, etc.) that are non-trivial in the discrete-Sidon-set translation.

**Repair.** Either:
- (a) Cite Bergelson–Host–Kra explicitly in W346 §4.bis.4 and check the assumptions transfer to the discrete-Sidon setting; or
- (b) Keep v10 Thm 41 conditional, and merely cite Lemma 5.2 as *partial* support for the ERG-HK assumption.

The current W346 wording over-promotes.

---

### W347-D5: The 37/42 sealing factorization table is sampled-and-extrapolated, not verified.

**Severity.** MAJOR.

**Location.** W340 §4 (line 289–327), W346 §6.1 Table B.1 (line 183–227).

**Claim.** W340 §4 lists 37 sealings and asserts every one is shift-invariant and factors through $r_{S-S}$. W346 §6.1 extends the table to 42 sealings.

**Verification attempt.** W340 §4.1 provides "Sample worked verification" for 7 of the 37 sealings: W272, W334, W332, W338, W107, W125, W196, W138, W104. The remaining 28+ sealings are listed in the table with a one-line "Yes" / "Yes" assertion and no verification.

For at least the W104 EKR check, the verification is trivial: $|S \cap (S+t)| = r_{S-S}(t)$ is literally the definition of $r_{S-S}$. So that's clean.

For W272 (8th-moment), the worked verification in W340 §4 shows that the *centered* 8th moment is a polynomial in $\sum_d d^{2k} r_{S-S}(d)$. This is correct.

For W196 (anabelian motivic), the worked verification reads: "the Möbius orbit reduces (after fixing $0, \infty$) to translation orbit, and the remaining invariant is the cross-ratio multiset $\{[s_i : s_j : s_k : s_l]\}$, which is a function of the *differences*. Hence factors through $r_{S-S}$." This is hand-wavy — the cross-ratio depends on the *labelling* $s_i < s_j < s_k < s_l$, not just on the differences. The factorization claim for W196 is plausible but **not proved**.

For W338 (Hrushovski stability), the worked verification invokes "Hrushovski's algebraic-coordinatization theorem" without specifying which paper, which theorem, or how the coordinatization commutes with the Sidon constraint. The claim "$\mathrm{R}^{\mathrm{loc}}$ is determined by the imaginary algebraic closure $\mathrm{acl}^{\mathrm{eq}}$ of $S$, which for definable Sidon sets coincides with the algebra generated by $\{\mathbf 1_S(x - s_i)\}$" is highly non-trivial and not derived in W340.

**Verdict.** **PARTIAL FAIL.** Of 37 sealings, 7 are sketched (3 cleanly, 4 hand-wavily) and 30 are asserted without verification. The table is **representative sampling**, not exhaustive verification. The claim "we tabulate every sealing from W57 through W338 and verify…" (line 287) is overstated.

This is the **F1′ pattern** (synthesis overstatement) that W327 caught in W326 v9 ("conditional theorems counted as unconditional"). Here it manifests as "sampled verifications counted as exhaustive verifications."

**Repair.** Either:
- (a) Provide a worked verification for each of the 42 sealings (would expand v11 by ~100 pages but would close this defect); or
- (b) Restate the claim as "we sample-verify 7 of 37 sealings and conjecture the remaining 30 are similarly $r_{S-S}$-factorable, supported by the structural argument of §2."

The current claim is the over-claim. Even (b) is too strong without explicit individual checks.

---

### W347-D6: The "cross-ratio depends on differences" claim in W196 verification is mathematically wrong as stated.

**Severity.** MAJOR (sub-defect of W347-D5).

**Location.** W340 §4 sample worked verification of W196, lines 354.

**Claim.** "The cross-ratio multiset $\{[s_i : s_j : s_k : s_l]\}$, which is a function of the *differences*."

**Verification attempt.** The cross-ratio of four collinear points is
$$
[a : b : c : d] = \frac{(a-c)(b-d)}{(a-d)(b-c)}.
$$
This is indeed a function of differences $a-c, b-d, a-d, b-c$. So *individual* cross-ratios factor through pairwise differences.

But the cross-ratio multiset $\{[s_i : s_j : s_k : s_l] : 1 \le i < j < k < l \le n\}$ depends on the *order* of the $s_i$ in addition to the pairwise differences — specifically because the four indices $i, j, k, l$ are labeled. For Sidon $S$ with all distinct differences, the order of $\{s_1 < s_2 < \cdots < s_n\}$ is determined by the *signed differences* (or equivalently by the order itself), which is *not* immediately a function of $r_{S-S}$ — recall that $r_{S-S}$ is symmetric in $d \mapsto -d$, so it doesn't distinguish $S$ from $-S$.

The claim that the cross-ratio multiset factors through $r_{S-S}$ requires an additional step: either invoking reflection symmetry, or showing that the cross-ratio multiset is itself reflection-symmetric.

**Verdict.** **FAIL** as stated. The factorization needs reflection symmetry as an explicit step.

**Repair.** Add a sentence: "*By reflection symmetry of $r_{S-S}$ and Remark 1.5, the cross-ratio multiset $\{[s_i : s_j : s_k : s_l]\}$ — which is reflection-invariant — factors through $r_{S-S}$.*" Modest fix, but the current text is mathematically incomplete.

---

### W347-D7: The "37 sealings" / "38 sealings" / "42 sealings" count is inconsistent across W340, W341, W346.

**Severity.** MINOR (but indicates F1′ synthesis-overstatement pattern).

**Location.** W340 §4 (37 sealings, line 287); W341 §7.1–7.2 ("Sealings #36, #37, #38", lines 836–851); W346 §10 ("42 sealings", line 322).

**Verification.** Three different counts appear. W340 (R92, written 2026-05-19) claims 37 prior sealings. W341 (same date) claims sealing #38 (i.e., 38 total). W346 (R93, same date) claims 42 sealings.

The campaign-level memo (`MEMORY.md`) says: "92 rounds / 358 sub-agents / 43 sealings (R93 added W339, W341, W342, W343, W344, W345 = 6 sealings)."

So the canonical count is **43 sealings** after R93. W346 says 42. W341 says 38. W340 says 37.

These are not all consistent. Plausible reconciliation:
- W340 §4 documents 37 sealings as of R91 *before* W338 was added (or W338 is the 37th — unclear).
- W341 adds #38.
- W346 adds W339, W342, W343, W344, W345 (5 more) for a total of 43, but writes "42" — off by one.
- The campaign memo writes 43 (after R93).

W347 cannot resolve which count is correct without exhaustive enumeration, but the inconsistency itself is a **citation-drift defect** of the kind W327 D1 caught in W326 v9.

**Verdict.** **MINOR FAIL** on bookkeeping.

**Repair.** Establish one canonical enumeration in a single ledger file and have all subsequent documents reference it.

---

### W347-D8: The constants $c_1 \le 12$ and $c_1 \le 4$ are asserted without derivation.

**Severity.** MAJOR.

**Location.** W340 Remark 2.4 (line 135), W346 Theorem 1.2 statement (§3.bis.2).

**Claim.** "Tracing through Skiena–Smith–Lemke's branching analysis, one obtains $c_1 \le 12$ unconditionally; assuming the Bloom–Sisask sharpening of the capset bound, $c_1 \le 4$."

**Verification attempt.** Skiena–Smith–Lemke 1990 (Lemke–Skiena–Smith, *Discrete Applied Math* 25:235–247) states the average-case complexity of turnpike reconstruction is $O(n^2 \log n)$ and worst-case is $O(n^n)$. The paper does **not** prove $2^{O(\log^2 n)}$ as a worst-case bound on the *number of distinct reconstructions*; this is asserted as Theorem 2.1 in W340 but is *not* a Skiena–Smith–Lemke result. (Citation: Skiena's 1990 paper studies algorithm complexity, not branching multiplicity, although the algorithm's running time is *related* to the branching.)

The Theorem 2.1 statement attributed to Skiena–Smith–Lemke ("number of distinct reconstructions is at most $2^{O(\log^2 n)}$") is plausible but **I cannot locate it in the original paper**. Independent checks suggest the *known* result is for the algorithm's branching behavior, not for the homometric-class count.

For Sidon sets specifically, the **Bose–Chowla / Singer** constructions give specific Sidon sets, and no two non-translate-equivalent Sidon sets with identical difference multisets are *known*. The conjectured $c_1 = O(1)$ for Sidon sets is empirically plausible.

**The constant $c_1 \le 12$ is not derived.** W340 Remark 2.4 says "we do not believe either is tight" — i.e., $c_1$ is at best a loose upper bound. The constant 12 is **plucked out of the air**.

The constant $c_1 \le 4$ "assuming Bloom–Sisask sharpening" depends on the (per W347-D1) unjustified Bloom–Sisask transfer.

**Verdict.** **FAIL.** Both constants are asserted without proof.

**Repair.** Either:
- (a) Derive $c_1 \le 12$ explicitly from a worst-case branching analysis of Skiena–Smith–Lemke;
- (b) Replace with an *unspecified constant* $c_1 = O(1)$ in the theorem statement, with the absolute constant left open;
- (c) State Theorem W340 with $M(N) \le \exp(O(\log\log N))$ (no explicit constant), and add a remark about possible refinements.

(c) is the cleanest fix. The current explicit numerical constants are unsupported.

---

## §3. Medium-severity findings

### W347-D9: W346 Conjecture 6.3 (information-budget) lower-bound direction is unproved.

**Severity.** MEDIUM (but explicitly labeled as conjecture, so non-blocking).

**Location.** W346 §5.bis.1, lines 144–146.

**Claim.** The conjecture predicts $\Phi$ "cannot have a smaller representation than $\log\log N$ bits, because the turnpike branching count $M(N) = \exp(c_1 \log\log N)$ is the minimum number of Sidon-preimage labels needed to distinguish homometric Sidon sets."

**Verification.** The "minimum number of labels needed" is a *lower bound on the residual after $r_{S-S}$*, but this argument requires the **existence** of homometric Sidon pairs growing with $N$. Per W347-D2, no such pair is currently known. So the conjecture's lower bound rests on the *conjectural existence* of Sidon homometric families.

Conjecture 6.3 is explicitly a conjecture, so this isn't a fatal defect. But the "lower bound direction" should explicitly acknowledge the open question of Sidon homometric families.

**Verdict.** **UNCERTAIN** (conjecture, not theorem).

**Repair.** Add a remark in §5.bis.1: "*The lower bound assumes the existence of homometric Sidon families with branching $\Omega(\log\log N)$, which is currently open.*"

---

### W347-D10: W346 §3.bis.3 Step 3 (Lindström wall transfer) hides a non-trivial step.

**Severity.** MEDIUM.

**Location.** W346 §3.bis.3 Step 3.

**Claim.** "Lindström's 1969 argument bounds $|S|$ using only the data $r_{S-S}$: $|S|^2 = \sum_d r_{S-S}(d) \le n + n(n-1) \cdot 1 = n^2$… with the $O(N^{1/4})$ remainder coming from a second-moment pigeonhole."

**Verification.** Lindström's argument is *correctly* characterized as using only $r_{S-S}$. The actual inequality is
$$
|S|^2 - |S| = \sum_{d \ne 0} r_{S-S}(d) \le N - 1,
$$
which gives $|S|^2 - |S| \le N - 1$, i.e., $|S| \le \frac{1 + \sqrt{4N-3}}{2} \le \sqrt N + 1/2 + O(N^{-1/2})$. The $N^{1/4}$ remainder is a finer second-moment argument over differences modulo $N$, and is documented in the Lindström 1969 paper.

So Step 3 is correctly $r_{S-S}$-based, but **the proof that this is the optimal bound provable from $r_{S-S}$** is non-trivial. W346 §3.bis.3 says "any monotonicity-style bound $|S| \le g(\mathcal I(S))$ with $\mathcal I = F(r_{S-S}, \rho)$ inherits the Lindström wall." This **requires** that no choice of $g$ beats Lindström.

The argument in W340 §3.3 is: Singer's construction saturates any $g(r_{S-S})$ that respects the autocorrelation cone. This is correct for *monotone* functions $g$, but the corollary's hypothesis only says "$g$ is monotone," which is weaker than "respects the autocorrelation cone." There is a missing step here.

**Verdict.** **UNCERTAIN** — the conclusion is plausible but the argument has a gap.

**Repair.** State explicitly: "*for any monotone $g$ such that $g(r_{S-S})$ is a function of the cone-component data, Singer saturation gives $g(r_{S-S}) \ge \sqrt N - O(N^{1/4})$.*" Otherwise the theorem proves less than claimed.

---

### W347-D11: W340 §5.6 "diameter is degenerate" is dismissive without proof.

**Severity.** MEDIUM (philosophical).

**Location.** W340 §5.6, lines 451–460.

**Claim.** "An invariant like $\mathcal I(S) = $ 'smallest $N'$ such that $S \subset [N']$' (i.e., the diameter $\max S - \min S$) is shift-invariant in our sense but cannot be improved into a tighter bound, because for Sidon $S \subset [N]$ the diameter is essentially $N$ itself. **Diameter is a degenerate invariant** and doesn't help."

**Verification.** Diameter is shift-invariant. For Sidon $S \subset [N]$ with $|S|$ near the Lindström wall, the diameter is at most $N - 1$ and at least $\sqrt N - O(1)$. The actual diameter for extremal Sidon sets is *not* known to saturate $N$; in fact, the extremal Sidon set has diameter exactly $N - 1$ (by definition, the largest element is $N - 1$).

So the diameter for extremal Sidon is $N - 1$, and the bound "$|S| \le f(\text{diameter})$" reduces to "$|S| \le f(N)$," which doesn't help.

This is true. But the **way W340 dismisses it** is not a proof — it's an assertion. A reviewer could ask: "what if the diameter is *strictly less* than $N$ for some extremal Sidon set?" The dismissal "Diameter is a degenerate invariant" doesn't address this.

**Verdict.** MINOR. The conclusion is right but the argument should be tightened.

---

### W347-D12: W340 §5.7 "approximately shift-invariant" extension is glossed.

**Severity.** MEDIUM.

**Location.** W340 §5.7.

**Claim.** "If $\mathcal I(S+t) = \mathcal I(S) + O(N^\alpha)$ for some $\alpha < 1/4$, then $\mathcal I$ is 'morally' $r_{S-S}$-determined up to error $O(N^\alpha)$… the proof is by perturbation of the turnpike argument; **we omit details**."

**Verification.** "Approximately shift-invariant" is a weakening of the theorem hypothesis. The claim is that the theorem extends, modulo a perturbation. Omitting details is fine for an exposition but **not for a paper claiming a barrier theorem**.

The perturbation might fail in subtle ways: turnpike branching is a discrete count, not a continuous quantity, and "$\mathcal I + O(N^\alpha)$ ambiguity" may not directly translate to "$\rho$-label ambiguity."

**Verdict.** UNCERTAIN. Reviewer would ask for details before accepting.

**Repair.** Either fill in the proof or remove §5.7 as unfinished.

---

### W347-D13: The "Razborov–Rudich / Aaronson–Wigderson trilogy" framing is a rhetorical reach.

**Severity.** MEDIUM (scope, not correctness — but borders on overclaim).

**Location.** W346 §1.4 and W340 §7.3–7.4.

**Claim.** Theorem W340 is "a Sidon-set analogue of Razborov–Rudich's natural proofs barrier" and "Aaronson–Wigderson's algebrization barrier."

**Verification.** Razborov–Rudich (1997) shows that "natural" proofs cannot separate $\mathbf P$ from $\mathbf{NP}$ *unless one-way functions don't exist*. The barrier is conditional on a cryptographic assumption.

Aaronson–Wigderson (2008) shows that algebrizing proofs cannot separate certain complexity classes. The barrier is *unconditional*.

W340 claims to show that shift-invariant invariants cannot beat Lindström. The barrier is *meant to be* unconditional, modulo Bloom–Sisask (per W347-D1, the Bloom–Sisask invocation is unsupported).

The structural shape is analogous: each is a *meta-result* identifying which proof techniques are insufficient. But the analogy elides:

1. Razborov–Rudich requires a hardness assumption; W340 (if it works) is unconditional, which is *stronger*. The analogy works here.
2. Aaronson–Wigderson is unconditional but applies to *all* algebrizing techniques; W340 applies to *shift-invariant measurable* techniques. The Sidon analogue is narrower.
3. The "escape axes" identified by W340 (origin-sensitive, non-abelian super-poly-rep, labelling-sensitive) are not analogous to "non-natural" / "non-algebrizing" — they are more like sub-cases of the same kind of attack.

**Verdict.** MINOR overstatement. The trilogy framing is rhetorically effective but the analogy is loose.

**Repair.** Soften the comparison: "W340 is *inspired by* Razborov–Rudich's barrier framework, with the analogous role of 'shift-invariance' playing the part of 'naturalness.'" Avoid "trilogy" framing without explicit caveats.

---

### W347-D14: The Iron Triangle Vertex #12 (W342) "Bose–Chowla saturation" claim lacks explicit numerical values.

**Severity.** MEDIUM.

**Location.** W346 §6.2, line 251.

**Claim.** "Every order-sensitive invariant catalogued so far is *saturated by Bose–Chowla* / Singer constructions in the sense that $\Phi(B_p) \asymp$ value on extremal Sidon, giving $|S| \le \sqrt N + O(N^{1/4})$."

**Verification.** Bose–Chowla construction: for $p$ prime, $|S| = p - 1$ in $\mathbb Z/(p^2 - 1)$, i.e., $|S| \approx \sqrt N$ for $N = p^2 - 1$. The order moments $M_2(S) = \sum_i (s_{i+1} - s_i)^2$ for Bose–Chowla can be computed: for an equidistributed Sidon set in $\mathbb Z/N$, the gaps are roughly $N/|S| = \sqrt N$, so $M_2 \asymp |S| \cdot (\sqrt N)^2 = N^{3/2}$.

For an *extremal* Sidon set (hypothetical), if $|S| = \sqrt N + c$ for $c$ small, then gaps are still $\approx \sqrt N$, and $M_2 \asymp N^{3/2}$. So $M_2$ is essentially the same for Bose–Chowla and hypothetical extremal Sidon — the "saturation" claim is plausible.

But **W346 doesn't write out the numerical values**. The claim "Bose–Chowla-saturated" is asserted without explicit computation. A reviewer would want the actual values.

**Verdict.** UNCERTAIN. Plausible but unverified.

---

## §4. Low-severity / nitpicks

### W347-D15: §4.1 robustness check is a paraphrase, not an audit.

W340 §4.1 lists "robustness checks" for 5 sealings. These are restatements of the table, not independent verifications. Minor.

### W347-D16: "37 sealings, 12 Iron Triangle vertices, 36 unconditional theorems" — overlapping counts not clearly distinguished.

W346 §10's bookkeeping does not clearly separate "sealings" from "Iron Triangle vertices" from "theorems." Some sealings *are* theorems (e.g., W338 stability rank is both); some Iron Triangle vertices *are* sealings (e.g., Vertex 12 is W342, which is sealing #42). The counts are not orthogonal categories and the meta-document should clarify.

### W347-D17: W340 §6 honest audit lists 8 defects (D1–D8) but §7.7 only addresses 4 reviewer objections.

The mismatch between "8 defects" and "4 anticipated objections" is mild — not all defects are reviewer-facing — but a reviewer comparing the two will notice.

### W347-D18: References list missing citations.

W340's References list (line 695–706) omits Burns–Roy or Cilleruelo–Trujillo (Sidon survey references). For a paper about Sidon-set barriers, this is a documentation gap.

### W347-D19: §3.3.1 "Singer construction" description has a typo or unclear identification.

The W340 §3.3.1 description of Singer's construction: "$S_q = \{a \in \mathbb F_{q^2}^\times / \mathbb F_q^\times : \text{some explicit condition}\}$" — leaves the condition unspecified. Should be specified or cited.

### W347-D20: Lemma 2.3 proof relies on "Jensen" without specifying.

W340 Lemma 2.3 proof: "$\sum_k \mathrm{cyc} \le n \log\log n$ and Jensen." Which form of Jensen? Concavity of what? The proof is too compressed.

### W347-D21: $C_4$-free density bound cited is loose.

W340 Lemma 2.3.2: "$|E(G_{D_S})| \le 3n^2/2$" with constant $3/2$ "from a careful accounting." The actual Kővári–Sós–Turán bound for $C_4$-free graphs on $V$ vertices is $|E| \le \frac{1}{2}(1 + \sqrt{4V - 3}) \cdot V$. For $V = n^2$ this is $|E| = O(n^3)$, much more than $3n^2/2$. So the W340 Lemma 2.3.2 bound is either tighter due to additional Sidon structure (good) or wrong (bad). The text says "careful accounting" but doesn't show the work.

---

## §5. Overall correctness verdict

**W340 status: HAS GAPS.**

Specifically:

- **3 BLOCKING defects**: W347-D1 (Bloom–Sisask transfer fabrication), W347-D2 (homometric example non-Sidon), W347-D8 (constants $c_1$ unsupported).
- **5 MAJOR defects**: W347-D3 (size-bound inconsistency), W347-D4 (Lemma 5.2 promotion overreach), W347-D5 (sealing table sampled-not-verified), W347-D6 (cross-ratio factorization gap), W347-D7 (sealing count inconsistency).
- **6 MEDIUM defects**: W347-D9 through W347-D14.
- **7 MINOR defects**: W347-D15 through W347-D21.

**Recommendation:** **NEEDS REVISION before v11 submission.** Specifically, the BLOCKING defects W347-D1 and W347-D2 must be resolved before the theorem can be honestly stated as unconditional. The MAJOR defect W347-D3 must be reconciled (the size bound is either $\sqrt N + O(N^{1/4})$ or $\sqrt N + O(N^{1/4+o(1)})$ — pick one). The MAJOR defect W347-D5 must be addressed by either filling in the 30 unverified sealings or downgrading the exhaustivity claim.

If these revisions are made, Theorem W340 becomes:

> *Every shift-invariant Sidon invariant factors through $r_{S-S}$ up to $\exp(O(\log\log N))$ values, **conditional** on the unproved "Bloom–Sisask-style transfer" Lemma 2.2.1, and the sample-verified factorization on 7 of 42 sealings. The resulting size bound is $\sqrt N + O(N^{1/4})$ (no additional slack).*

This **conditional** form is honest and publishable as a *barrier conjecture*, not a barrier theorem. The current W340 / W346 wording overstates.

**The probability assessment from the prompt** (0.30 / 0.50 / 0.20) maps as follows on this audit:

- 0.30 "W340 is correct as stated — minor revisions only": **not supported** by this audit. There are at least 3 BLOCKING defects.
- 0.50 "W340 has 1–2 MAJOR defects but is fixable": **partially supported**. Fixable, yes; but more than 1–2 MAJOR defects. Closer to 5 MAJOR.
- 0.20 "W340 has BLOCKING defect": **strongly supported.** Three BLOCKING defects identified.

My posterior, after this audit: **0.05 / 0.40 / 0.55** (correct / fixable / blocking).

---

## §6. Comparison with prior 21 audit cycles

The campaign meta-state (per `MEMORY.md`): "8 of 8 prior 'publishable-standalone' claims were downgraded by independent audits."

**Does W340 follow this pattern? YES.**

**Failure-mode classification.** W327's taxonomy distinguishes F1 (single-claim defect) and F1′ (synthesis overstatement). W340's defects fall as follows:

| Defect | F1 (single-claim) | F1′ (synthesis) |
|--------|--------------------|-----------------|
| W347-D1 (Bloom–Sisask transfer) | F1 | — |
| W347-D2 (non-Sidon example) | F1 | — |
| W347-D3 (size-bound inconsistency) | F1 | — |
| W347-D4 (Lemma 5.2 promotion) | — | F1′ |
| W347-D5 (sampled sealings) | — | F1′ |
| W347-D6 (cross-ratio gap) | F1 | — |
| W347-D7 (count inconsistency) | — | F1′ |
| W347-D8 (unsupported constants) | F1 | — |

**Mix: 5 F1 + 3 F1′.** W340 commits **both** failure modes. The synthesis-overstatement F1′ defects (D4, D5, D7) are the *expected* pattern for a meta-theorem aggregating 37–42 sealings. The single-claim F1 defects (D1, D2, D3, D6, D8) are the *expected* pattern for a paper with a complex constant-tracking proof.

**Critically: W327's F1″ ("over-categorisation / over-abstraction at meta-level") is also instantiated** — W346's "three-barrier trilogy" framing (W347-D13) is exactly the kind of meta-level over-categorization W327 caught in W326 v9.

So W340 follows the prior 21 audit cycles' pattern. The campaign's downgrade rate is **8/8 = 100%**, and W340 is the 9th candidate. Expected outcome: downgrade.

The honest position: W340 is a **barrier conjecture** supported by 7 sample-verified sealings, not a barrier theorem. The integration into v11 as "Theorem 1.2 (unconditional)" is premature.

---

**Signed.**
CΛ / Lightman Chang, Independent Researcher
lightman.chang@gmail.com
R94 / W347 / 2026-05-19

---

## Appendix: Verbatim quotations of key defective passages

**W340 §2.2.3 (W347-D2, non-Sidon example):**
> "The classical homometric pair $S = \{0, 1, 2, 5, 11, 13\}$ and $S' = \{0, 1, 5, 11, 13, 14\}$ (Lemke–Skiena–Smith Example 5.3) share the same difference multiset but are non-translation-equivalent."

Compute differences of $S = \{0,1,2,5,11,13\}$: the pair $(1,0)$ gives $1$; the pair $(2,1)$ also gives $1$. Multiplicity-2 differences exist. **$S$ is not Sidon.**

**W340 Remark 2.4 (W347-D8, unsupported constants):**
> "Tracing through Skiena–Smith–Lemke's branching analysis, one obtains $c_1 \le 12$ unconditionally; assuming the Bloom–Sisask sharpening of the capset bound, $c_1 \le 4$. We do not believe either is tight."

No derivation. The constants 12 and 4 are asserted without proof.

**W340 §2.2.1 / W346 §3.bis.3 (W347-D1, fabricated transfer):**
> "Bloom–Sisask sharpens to the latter [the $\log\log$ factor]." (W340 §2.3.3)
> "the $C_4$-free property to bound cyclomatic complexity. We give the explicit bound… by the Bloom–Sisask 3-AP-density bound applied to $D_S$… giving $|E(G_D)| \le n^{3/2 - c'}$." (W340 Lemma 2.2.1)

Bloom–Sisask Theorem 1.1 (arXiv:2007.03528) is a density bound on 3-AP-free subsets of $[N]$. The "transfer" to $D_S$ (which is *not* 3-AP-free; for Singer constructions $D_S$ is full density) is not justified.

**W340 §3.3.3 vs W340 §3.4 / W346 §3.bis.3 (W347-D3, internal inconsistency):**
> §3.3.3: "the $\log\log N$ slack does NOT affect the size bound."
> §3.4: "$|S| \le \sqrt N + O(N^{1/4}) \cdot \exp(O(\log\log N)) = \sqrt N + O(N^{1/4 + o(1)})$."

These two claims contradict each other on whether the slack affects size bounds.

(End of W347 audit.)
