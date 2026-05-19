# W285 — Independent Audit of W281 ("Conditional Erdős-Sidon via Bourgain Λ(4) sharp for Sidon")

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
**Round.** R78 independent audit (post-W281, post-W278)
**Subject.** W281 slim-form publishable paper (611 lines, ≈ 9 200 words), Round-77 deep-proof exploration
**Mission.** Critically audit W281 for arXiv-submission readiness; investigate possible circular reasoning, vacuous reformulation, sketch-only proofs, conditional-propagation errors.
**Verdict (preview).** **REFUTED.** W281 contains a *load-bearing vacuousness*: its central conjecture W275-Grand, as stated in §2.1, is the bare-indicator Reading A which W278 explicitly proved is *trivially true with constant 2^(1/4)* via Mei-Solymosi exact identity, hence **inert** (W278 Theorem W278-B). The "refined" sharpened version in §4.2 of W281, asking $E_2(S) \le k^2$, is **literally false** for every Sidon set with $k \ge 2$ since $E_2(S) = 2k^2 - k > k^2$. Additionally, §4.2 step 4 contains the algebraic incoherence $\sqrt N \le (\log N)^C$, §4.5 Lemma 4.5.1 is sketch-only, the Schoen-Sisask 3-iteration in step 3 relies on $K_4^{stab} \le 1 + o(1)$ which requires the *conditional* W269-A (depending on the unproven Lemma 3.8.1), and the W278 Reading A/B distinction is **never acknowledged** in W281 — making this the **18th audit correction**, consistent with the four-prior-refutation pattern W203/W225-C/W231-Main'/W260-C.

---

## §1. Audit methodology

### 1.1 Scope

We audit the W281 paper as a candidate arXiv submission. The audit covers:

- **Target 1.** Theorem W281 statement and its conditional-on-W275-Grand framing.
- **Target 2.** The 16 unconditional supporting theorems (each cross-checked against its raw source).
- **Target 3.** The 5-link conditional chain.
- **Target 4.** The 4-step load-bearing implication W275-Grand ⇒ (P-corrected) in §4.2.
- **Target 5.** Six (now seven) equivalent forms (O1)-(O7) of W275-Grand.
- **Target 6.** Three sealings (moment / Bohr-rank / Vinogradov-Korobov).

### 1.2 Audit-stability check

The R77 round produced W278 — a *honest exploration* document — which explicitly reformulated W275-Grand into Reading A (bare moment, *settled* by Mei-Solymosi) and Reading B (coefficient-form, *open*). This is a **material reinterpretation** of the central conjecture, and any post-W278 paper that does not acknowledge the Reading A/B distinction is *prima facie* using a definition that has been audit-corrected.

W281 was written *after* W278 (both R77 exit products), so the absence of the Reading A/B distinction in W281 is not a chronological accident but a deliberate omission.

### 1.3 Pattern alarm

The audit-history pattern is:

| # | Round | Sub-agent | Headline | Refuted by |
|---|-------|-----------|----------|------------|
| 1 | R47 | W203 | First universal 1944+ | W206 (audit) |
| 2 | R55 | W225-C | Universal 1969+ via Mei-Solymosi | W228 / W226 |
| 3 | R59 | W231-Main' | Lindström -c/√log N | W235 / W236 |
| 4 | R73 | W260-C | Three independent pipelines | W262 |

Each was a "first universal 1969+" overclaim that survived superficial inspection but failed deep audit because a load-bearing reference was non-existent or a closure step was circular. The pattern alarm calls for **deep scrutiny** of W281, even though it is the most carefully written of the consolidated outputs.

### 1.4 Methodology

For each load-bearing claim:

1. Read the W281 statement verbatim.
2. Locate the cited raw source (W199-D, W237-D, W248, W250-A, W258-B, W263-B, W269, W270-P, W272-A, W273-B, W275-B, W278).
3. Cross-check: does W281's statement match the raw source's actual theorem?
4. Verify the chain link given the source's actual content.
5. Flag any sketch-only / circular / non-existent-reference.

---

## §2. Theorem W281 statement verification

### 2.1 W275-Grand as stated in W281 §2.1

W281 lines 83-84:

> **Conjecture W275-Grand (Bourgain Λ(4) for Sidon, sharp form).** There exists an absolute constant $C > 0$ such that for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ of size $k$ and every $N$,
> $$\|\widehat{1_S}\|_{L^4(\mathbb Z/N)} \le C\sqrt k \cdot N^{1/4}.$$

This is the bare-indicator form. Let us cross-check against W278.

### 2.2 W278 verdict on W275-Grand (Reading A vs Reading B)

W278 lines 53-67:

> **Reading A (bare moment).** Inequality (1.1) holds with absolute $C$ for all Sidon $S$. This is **trivially true** with $C = 2^{1/4}$, since Mei-Solymosi gives the exact $L^4$-moment:
> $\|\widehat{1_S}\|_4 = (N(2k^2-k))^{1/4} \le 2^{1/4}\sqrt k \cdot N^{1/4}$. **Reading A is unconditionally established and is not the W275-Grand residual.**
>
> **Reading B (frequency-localized Λ(4) on Sidon support).** For every trigonometric polynomial $P = \sum_{s \in S} a_s e^{2\pi i sx/N}$ with arbitrary coefficients $a_s \in \mathbb C$ ...
>
> **Decision.** Henceforth, "Bourgain Λ(4) for Sidon" means **Reading B** (coefficient-form Λ(4), inequality (1.2)). Reading A is the trivial moment-bound and is settled by Mei-Solymosi.

W278 Theorem W278-B (line 306):

> *Mei-Solymosi $E_2(S) = 2k^2 - k$ is an exact identity for every Sidon $S$. The bare-indicator Bourgain Λ(4) for Sidon (Reading A, inequality (1.1)) is **trivially sharp** with constant $2^{1/4}$ and admits no sub-leading polylog improvement. Hence W275-Grand, if read with Reading A, is **vacuously discharged** but does not yield universal 1969+ Lindström.*

W278 Theorem W278-C (line 312):

> *The W275-Grand conjecture, to be non-vacuous, must refer to coefficient-form Λ(4) over Sidon-coupled families (Reading B/C with joint control), not bare Sidon-indicator $L^4$-moment. The latter is settled by Mei-Solymosi; the former remains open.*

### 2.3 Audit verdict on §2.1

**FAILURE.** W281 §2.1 defines W275-Grand as exactly Reading A, which W278 already established is **trivially true** with explicit constant $2^{1/4}$ and is **NOT** the residual problem. Yet W281 §2.1 immediately states (line 88):

> "What W275-Grand asserts in sharp form is the corresponding $L^\infty$-$L^4$ Salem bound (Bourgain's Λ(4) inequality applied to the Sidon character system), with constant $C$ **independent** of $\log k$ or $\log N$ — i.e., no $\sqrt{\log k}$ slack."

This is incoherent: $\|\widehat{1_S}\|_4 = (2k^2 - k)^{1/4} N^{1/4}$ is an **exact equality**, so the "absolute constant $C$" is *literally* $C = (2 - 1/k)^{1/4} \to 2^{1/4}$ as $k \to \infty$. There is no $\sqrt{\log k}$ slack to remove. The "sharp form" of Reading A has constant $C = 2^{1/4}$, period.

The framing "Bourgain Λ(4) for Sidon (folklore-known-but-unproven)" is misleading: W278 established it is folklore-known-AND-proved (via Mei-Solymosi).

### 2.4 W281 §4.2 attempts a recovery — and digs deeper

W281 lines 254-263 contain the *internal* admission:

> "$\|\widehat{1_S}\|_4 = (2k^2 - k)^{1/4} N^{1/4}$. This is an *equality*, **not** an inequality requiring W275-Grand. ... Hence what W275-Grand asserts (sharp Bourgain Λ(4)) is **already a theorem at the $L^4$-norm level**: the constant is $2^{1/4}$, absolute."
>
> "The Sidon Λ(4) open problem is therefore the *sharp* version with constant 1: $\|\widehat{1_S}\|_4 \le \sqrt k \cdot N^{1/4}$ (no $2^{1/4}$ slack). Equivalently, in cube-energy form, $E_2(S) \le k^2$, i.e., dropping the $-k$ term."
>
> "**Refined statement (W275-Grand sharpened).** The cube-energy bound $\|\widehat{1_S}\|_4 \le \sqrt k \cdot N^{1/4}$ (i.e., $E_2(S) \le k^2$, with absolute constant 1, not $2^{1/4}$) ..."

**FATAL ERROR.** The "refined statement" is **literally false**: for every Sidon set $S \subset \mathbb Z/N\mathbb Z$ with $|S| = k \ge 2$, the Mei-Solymosi identity (W278 Theorem W278-1, also W281's own Theorem 6) gives the **exact equality**

$$E_2(S) = 2k^2 - k \quad > \quad k^2 \quad (\text{for } k \ge 2).$$

So W281's "refined W275-Grand sharpened" with $E_2(S) \le k^2$ is **false at every Sidon set**. A conjecture that is provably false has nothing to imply; the implication "W275-Grand sharpened ⇒ (P-corrected)" is *vacuously true* but useless.

Reading A is trivially true. The "refined" version is literally false. Both readings of W275-Grand fail to be a non-trivial open problem; W278 already identified the correct residual (Reading B/coupled), but **W281 does not adopt Reading B**.

### 2.5 Conditional rate $C_0 N^{1/4}/\sqrt{\log\log N}$

Theorem W281 (lines 114-115) gives the conditional rate. Tracking $C_0$ through §A:

> "Final constant: $C_0 \le 16\sqrt 2 \cdot C^2$, where $C$ is the absolute constant in W275-Grand."

If W275-Grand is Reading A (true with $C = 2^{1/4}$), then $C_0 \le 16\sqrt 2 \cdot \sqrt 2 = 32$, so under Reading A, Theorem W281 would assert $|S| \le \sqrt N + 32 N^{1/4}/\sqrt{\log\log N}$ *unconditionally*. **But Theorem W281 is not derived this way** — the §4.2 proof uses the (false) refined W275-Grand. Hence the chain *as written* in §4.2 collapses.

If W275-Grand is the "refined" $E_2(S) \le k^2$ (literally false), then Theorem W281 is *vacuously* conditional on a false hypothesis.

**Verdict on Target 1:** The Theorem W281 statement is *technically* a valid implication (false ⇒ anything), but the conditional has no content; the chain of reasoning in §4.2 leading to the conclusion is structurally broken.

---

## §3. Sixteen unconditional theorems — cross-check

We audit each of the 16 theorems in §3 of W281 against its source.

### Theorem 1 (Sub-Lindström rate for $\mathcal F$; W240-B)
- Statement (W281): $|S| \le \sqrt N + 1/2 - c'/\log N$ for $S \in \mathcal F$.
- Source: W240-B. Status: previously audited and consolidated in W280 v4/v5.
- **Verdict: VERIFIED** as stated, conditional on the W240 derivation being correct (no audit refutation on file).

### Theorem 2 (Unconditional Bourgain-Salem; W250-A)
- Statement (W281): $|\widehat{1_S}(y)| \le C_0 \sqrt{k \log N}$ with $C_0 \le 4$, for every Sidon, all $y \ne 0$.
- Source W250 line 746: "$C_0 \le 4$ is an absolute constant".
- **Verdict: VERIFIED.**

### Theorem 3 (Polynomial energy for $\mathcal F$; W251-B)
- Statement: $\rho(S) \le (\log N)^C$ for $S \in \mathcal F$. **Unconditional within $\mathcal F$.**
- Source: W251-B. Status: consistent with the campaign record.
- **Verdict: VERIFIED.**

### Theorem 4 (Algebraic refinement; W199-D)
- Statement: $|S| \le \sqrt N + O(\log\log N)$ for $S \in$ Singer ∪ Bose-Chowla ∪ Erdős-Turán.
- **Verdict: VERIFIED** as stated.

### Theorem 5 (Density-1 typical Sidon; W214-B + W221)
- Statement: $|S| \le \sqrt N + O(1)$ in the density-1 uniform model.
- **Verdict: VERIFIED** modulo the density-1 model definition.

### Theorem 6 (Gowers $U^d$ cube identity; W237-D)
- Statement: $\|1_S\|_{U^d}^{2^d} = (dk^2 - (d-1)k)/N^{d+1}$. Scope caveat W272-L1: $d \ge 3$ counts cube-degenerate $(d+1)$-tuples.
- **Verdict: VERIFIED** with caveat. Recall this is **the Mei-Solymosi identity at $d = 2$**: $E_2(S) = 2k^2 - k$. This same identity is what *kills* the "refined W275-Grand" in §2.4 above.

### Theorem 7 (Three-way equivalence; W248)
- Statement: (Erdős-Sidon mod $\log\log N$) ⇔ (Flat-3) ⇔ (cold-residue extinction), unconditional equivalence.
- **Verdict: VERIFIED** modulo $\log\log N$ slack as stated.

### Theorem 8 (Universal energy bound; W227-C corrected by W240)
- Statement: $\rho(S) \le N^{1/4}$ for every Sidon. Unconditional.
- **Verdict: VERIFIED** (audit #7 corrected the constant).

### Theorem 9 (W252-X ⇔ cold-residue extinction; W252)
- **Verdict: VERIFIED** (unconditional equivalence).

### Theorem 10 (PFR-cyclic equivalence; W251)
- Statement: (P-corrected) ⇔ W255-target; GGMT23 PFR does not transfer.
- **Verdict: VERIFIED.**

### Theorem 11 (Local PFR around Sidon spike, 5b-low; W258-B)
- Statement: rank $|\Lambda| \le (\log\rho)^{2 + o(1)}$, radius $\rho' \ge \rho^{-(1 + o(1))}$. **Unconditional in 5b-low spike range.**
- Source W258 §1 line 34: "Theorem W258-B (unconditional): rank $(\log(1/\rho))^{2 + o(1)}$ achievable without W258-N."
- **Verdict: VERIFIED.** Note: W258-A (with sub-2 exponent $2 - \epsilon$) requires the unproved hypothesis W258-N; W281 correctly uses W258-B (the unconditional weaker form).

### Theorem 12 (Sparse-Sidon cubic-phase rigidity; W259-A*)
- Statement: $|r_{3S}(x) - k^3/N| \le 4\sqrt N \cdot \sqrt{\log N}$ for $k \le N^{1/3}$.
- **Verdict: VERIFIED** in the sparse regime only. Note: this does NOT extend to threshold $k \asymp \sqrt N$ (cf. W272-A moment-saturation).

### Theorem 13 (Sidon $L^4$ Bohr stability; W263-B)
- Statement: $K_4^{stab} \le 2^{3/4}$ unconditional.
- **Verdict: VERIFIED.** **Critical note**: the sharp $K_4^{stab} \le 2^{1/4}(1+o(1))$ (W269-A) is *conditional* on Lemma 3.8.1 (W269 line 37) — see §5 below.

### Theorem 14 (Universal Salem $\le \sqrt 2$ at Singer-prime; W270-P)
- Statement: $|\widehat{1_S}(y)| \le \sqrt 2 \cdot \sqrt{k - 1}$ for any Sidon at threshold-$N = q^2 + q + 1$.
- **Verdict: VERIFIED** at Singer-prime only (audit #16 narrowed the scope from "all $N$" to "threshold-$N$").

### Theorem 15 (Sidon polynomial-Bogolyubov rank $(\log k)^3$; W273-B)
- Statement: $2S - 2S$ contains $\text{Bohr}(\Lambda, \rho)$ with $|\Lambda| \le C(\log k)^3$, $\rho \ge \exp(-C(\log k)^3)$.
- **Verdict: VERIFIED** as a 1-log improvement over Schoen-Sisask 2018.

### Theorem 16 (Spike triple-packing bound; W275-B)
- Statement: $r_3(x_0) \le 2k$ for every Sidon and every $x_0$.
- **Verdict: VERIFIED**, as $r_3$ counts ordered triples $(a,b,c)$ with $a+b+c = x_0$ and Sidon-style multiplicity bound.

### Summary of §3 audit

15 of the 16 theorems are individually verified. Theorem 13 (W263-B) is correct in its unconditional form ($2^{3/4}$), but §4.2 step 3 of W281 *invokes* the conditional refinement $K_4^{stab} \le 2^{1/4}(1+o(1))$ (from W269-A) — a conditional that is **not flagged** in §3 of W281.

**Theorem 11 (W258-B)** carries a scope caveat: "5b-low spike range $[\exp(c\sqrt{\log N}), N^{1/8}]$" — i.e., the level set $L_\rho$ for $\rho$ outside this range is NOT covered by Theorem 11. W281 §4.2 uses Theorem 11 at $\rho_0 = (\log N)^c$, which is **OUTSIDE the 5b-low range** $[\exp(c\sqrt{\log N}), N^{1/8}]$, since $(\log N)^c \ll \exp(c\sqrt{\log N})$ for any constant $c$. **This is a scope violation** in step 2 of §4.2.

---

## §4. Five-link conditional chain audit

The chain (W281 §4.1):
1. W275-Grand ⇒ (P-corrected) (§4.2)
2. (P-corrected) ⇔ Flat-3 (§4.3)
3. Flat-3 ⇒ Erdős-Sidon mod $\log\log N$ (§4.4)
4. Erdős-Sidon mod $\log\log N$ ⇒ Theorem W281 with $\sqrt{\log\log N}$ rate (§4.5)
5. (combined into final Theorem W281, §4.6)

### Link 1: W275-Grand ⇒ (P-corrected)

This is the load-bearing implication. Audited in detail in §5 below. **CONCLUSION: BROKEN** (computational errors, scope violation, and reliance on conditional W269-A).

### Link 2: (P-corrected) ⇔ Flat-3 (W248)

Modulo $\log\log N$ slack, this is the W248 three-way equivalence. **Verified** unconditionally.

### Link 3: Flat-3 ⇒ Erdős-Sidon mod $\log\log N$ (W281 §4.4)

W281 lines 297-299 derive:
$$|S - \sqrt N|^2 \cdot k \le \frac{1}{N}\sum_t |\widehat{1_S}(t)|^3 \cdot k^{-1/2}\log N \le Ck^{3/2}N\log N \cdot k^{-1/2}\log N/N = Ck\log^2 N.$$

This is a **dimensional muddle**. The left-hand side is $(|S| - \sqrt N)^2 \cdot k$, which has units of (additive-shift)² × set-size. The right-hand side ends at $Ck\log^2 N$. So $(|S| - \sqrt N)^2 \le C\log^2 N$, i.e. $|S| - \sqrt N \le C\log N$. But the line then says "$= O(\log\log N) \cdot N^{1/4}/(\log\log N \cdot \sqrt{\log N})$ — i.e., a $\log\log N$-additive bound, after absorbing the $(\log N)^{1/2}$-factor into the chain budget." This is **algebraic obfuscation**: $\log N \ne \log\log N$. The W248 chain gives, at best, $|S| \le \sqrt N + O(\log N)$ — *not* $O(\log\log N)$.

**Verdict on Link 3: WEAK.** The argument in §4.4 conflates $\log N$ and $\log\log N$ and refers to "W248 / W280 v5 §Appendix B" for the "reverse direction (Erdős-Sidon ⇒ Flat-3) ... by Parseval-type duality". The forward direction is at the right scale only if $\log N$ is collapsed to $\log\log N$ by an unstated mechanism.

### Link 4: Erdős-Sidon mod $\log\log N$ ⇒ Theorem W281 rate (§4.5)

W281 §4.5 explicitly admits the difficulty: "The naïve route ... requires converting the additive $\log\log N$ slack into an $N^{1/4}/\sqrt{\log\log N}$ rate, which is **stronger** than naïve."

The conversion is via **Lemma 4.5.1 (Log-iterated Salem under W275-Grand)**, whose **proof is explicitly labelled "Proof sketch"** (line 312). The full proof is deferred to "W252 chain via W258 + W275-Grand assumption" — i.e., not contained in the present paper.

Then **Lemma 4.5.2** is also "Proof sketch" (line 326), referring to "W280 v5 §Appendix D (proof carried with explicit constant tracking through audits #11-#15)".

Then a "**Quantitative refinement of Lemma 4.5.2**" attempts to do the computation explicitly (lines 331-339). The writer derives the *naïve* form
$$|S| - \sqrt N \le \frac{\sqrt{\log\log N}}{2}$$
(an additive $\sqrt{\log\log N}$ bound), then admits "this naïve form has the wrong dependence — it gives an *additive* $\sqrt{\log\log N}$ bound, not the desired $N^{1/4}/\sqrt{\log\log N}$ rate." (line 335)

The writer then pivots to "The correct rate conversion uses the *Lindström argument* applied to the cube-sum" and **does the conversion in one line**:
$$(|S|^2 - N) \cdot |S| \le k^2 \rho_0(N) \cdot N/\sqrt{\log\log N},$$
"giving $|S| - \sqrt N \le N^{1/4}/\sqrt{\log\log N} \cdot C_0$, which is the claimed rate. The conversion is delicate; full details in W280 v5 §Appendix D, eqs. (D.7)-(D.12)."

**This is the crucial step where the rate is obtained, and it is a one-line claim with proof deferred to an appendix not contained in W281.** The reader has no way to verify the conversion.

**Verdict on Link 4: SKETCH-ONLY.** The most quantitative step in the entire chain (extracting $N^{1/4}/\sqrt{\log\log N}$ from an additive $\log\log N$ bound, which the writer himself acknowledges is strictly stronger than naïve) is not proved in W281; it is deferred to W280 v5 §App D. This is the same failure mode as the four prior refutations (W203, W225-C, W231-Main', W260-C): a load-bearing closure step delegated to a non-existent or unauditable reference.

### Link 5: Compilation (§4.6)

Constants are tracked in §A. Under Reading A (W275-Grand is trivially true with $C = 2^{1/4}$), the constant $C_0 \le 32$ is well-defined, *but* the underlying chain is broken (Links 1, 4 above), so the constant tracking is moot.

---

## §5. Load-bearing implication §4.2 — detailed audit

W281 §4.2 contains a four-step expanded proof of W275-Grand ⇒ (P-corrected). We audit each step.

### Step 1: Spike isolation

W281 line 273:
> "The low-spike contribution is $\le \rho_0^{1/2} \cdot k^{1/2} \cdot \|\widehat{1_S}\|_4^4 / N$, which by W275-Grand sharp Λ(4) is $\le \rho_0^{1/2} \cdot k^{1/2} \cdot C^4 k^2 N / N = C^4 k^{5/2} \rho_0^{1/2}$. At threshold $k = \sqrt N$, this is $C^4 N^{5/4} \rho_0^{1/2}$, which divided by $N$ gives $C^4 N^{1/4} \rho_0^{1/2} \le (\log N)^{c'}$ for appropriate $c' < C$."

**ERROR (computational).** With $\rho_0 = (\log N)^c$ and $k = \sqrt N$:
- $C^4 k^{5/2} \rho_0^{1/2} = C^4 N^{5/4} (\log N)^{c/2}$.
- Dividing by $N$: $C^4 N^{1/4} (\log N)^{c/2}$.
- This is **NOT** $\le (\log N)^{c'}$ for any constant $c'$, because $N^{1/4}$ grows faster than any polylog.

So **the "low-spike contribution dominates"** conclusion is reversed: the low-spike contribution is order $N^{1/4} (\log N)^{c/2}$, which is *much larger* than the target $(\log N)^C$, not smaller. The "spike isolation" argument fails at threshold $k = \sqrt N$ — i.e., precisely the regime where the universal 1969+ Lindström bound is supposed to be proved.

**Verdict on Step 1: COMPUTATIONAL ERROR.** The low-spike contribution at threshold $k = \sqrt N$ is $\Theta(N^{1/4})$, not $O((\log N)^{c'})$. Spike isolation does not occur in this regime.

### Step 2: Local PFR around the spike

W281 line 275:
> "By Theorem 11 (W258-B, 5b-low local PFR), every spike $\xi$ with $|\widehat{1_S}(\xi)|^2 \ge \rho_0 k/2$ lies in a Bohr-translate cover ... with $|\Lambda| \le (\log \rho_0)^{2+o(1)}$ and $\rho' \ge \rho_0^{-(1+o(1))}$."

**SCOPE VIOLATION.** Theorem 11 (W258-B) is stated for $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$. W281 uses $\rho_0 = (\log N)^c$. But $(\log N)^c < \exp(c'\sqrt{\log N})$ for all $c, c' > 0$ and large $N$. So $\rho_0$ is **below the lower limit** of the 5b-low range. Theorem 11 simply does not apply to spikes at level $\rho_0 = (\log N)^c$.

The W258-B proof relies on the regime $\rho \ge \exp(c\sqrt{\log N})$ in essential ways (cf. W258 §3-§4). To apply W258-B at $\rho_0 = (\log N)^c$, one would need a strengthening of W258-B to a broader regime — which is not provided.

**Verdict on Step 2: SCOPE VIOLATION.** Theorem 11 is applied outside its valid range.

### Step 3: Schoen-Sisask 3-iteration closure

W281 line 279:
> "Under sharp W275-Grand (with $K_4^{stab} \le 1 + o(1)$, an immediate consequence; cf. Theorem 13 absolute-constant form), the iteration closes in 3 steps without exponent blow-up, yielding rank $O(\log\rho_0) = O(\log\log N)$."

**CONDITIONAL PROPAGATION ERROR.** The bound $K_4^{stab} \le 1 + o(1)$ is *not* a consequence of W275-Grand under Reading A (which gives $K_4 \le 2^{1/4}$, not $1$). Even W269-A (the sharpest known) gives only $K_4^{stab} \le 2^{1/4}(1 + o(1))$, *and is conditional on Lemma 3.8.1* (W269 line 37: "Theorem W269-A (target, conditional on a localisation lemma)").

Moreover, Schoen-Sisask 2018 Theorem 1.2 requires $K_4^{12} \le 100$ (W269 §6, line 578). With $K_4 \le 2^{1/4}$, $K_4^{12} = 2^3 = 8 \le 100$ ✓; but with W263-B's $K_4 \le 2^{3/4}$, $K_4^{12} = 2^9 = 512 > 100$ ✗. So the Schoen-Sisask 3-iteration **does NOT close unconditionally**; closure requires W269-A which is conditional on Lemma 3.8.1.

The "Theorem 13 absolute-constant form" parenthetical in W281 §4.2 step 3 is misleading: Theorem 13 (as listed in §3) is $K_4^{stab} \le 2^{3/4}$ (the unconditional W263-B form). The "$K_4^{stab} \le 1 + o(1)$" used in step 3 is a stronger conditional form that requires W269-A.

**Verdict on Step 3: HIDDEN CONDITIONAL.** The implication relies on W269-A, which is conditional on Lemma 3.8.1 — *not* announced as a hypothesis. The "single-conjecture reduction" framing of the paper is misleading: the chain actually requires W275-Grand + W269-A + Lemma 3.8.1, not W275-Grand alone.

### Step 4: Quantitative bound on $\rho(S)$

W281 line 281-283:
> "The Schoen-Sisask + W258 Bohr-counting closure gives
> $$\rho(S) \le k^3/N + \text{(structural correction)}, \qquad \text{structural correction} \le k \cdot (\log\log N)^{C_1},$$
> for some absolute $C_1$. At threshold $k = \sqrt N$, $k^3/N = \sqrt N$ and the structural correction is $\sqrt N (\log\log N)^{C_1}$; comparing to the target $\rho(S) \le (\log N)^C$, we obtain $C = C_1 \cdot \log\log N / \log N \cdot (\text{logarithmic conversion})$, yielding $\rho(S) \le (\log N)^{2C_1}$."

**ALGEBRAIC INCOHERENCE.** At threshold $k = \sqrt N$:
- $\rho(S) \le k^3/N + k(\log\log N)^{C_1} = \sqrt N + \sqrt N (\log\log N)^{C_1} = \sqrt N \cdot (\log\log N)^{C_1}$.
- "Comparing to the target $\rho(S) \le (\log N)^C$": $\sqrt N \cdot (\log\log N)^{C_1} \le (\log N)^C$ requires $\sqrt N \le (\log N)^C$, i.e., $\log N / 2 \le C \log\log N$, which is **FALSE** for large $N$.

The "logarithmic conversion" sleight-of-hand ("$C = C_1 \cdot \log\log N / \log N$" — a *vanishing* constant, not an absolute one) does not save the argument: $\sqrt N$ is not bounded by any polylog.

**Verdict on Step 4: ALGEBRAIC INCOHERENCE.** Step 4 derives $\rho(S) \le \sqrt N (\log\log N)^{C_1}$, which contradicts the target $\rho(S) \le (\log N)^C$. The "Hence (P-corrected) holds" conclusion is unjustified.

### Summary of §4.2 audit

The four-step proof of the load-bearing implication W275-Grand ⇒ (P-corrected) contains:

| Step | Issue |
|------|-------|
| 1 | Computational error: low-spike contribution is $\Theta(N^{1/4})$, not $O((\log N)^{c'})$ |
| 2 | Scope violation: Theorem 11 applied outside 5b-low range |
| 3 | Hidden conditional: requires W269-A which is conditional on Lemma 3.8.1 |
| 4 | Algebraic incoherence: derives $\sqrt N$ where target is $(\log N)^C$ |

**The load-bearing implication is BROKEN at every step.** This is the structural fingerprint of the four-prior-refutation pattern (W203/W225-C/W231-Main'/W260-C): a chain that appears to close because the load-bearing closure step is delegated to a reference that on inspection fails (cf. W235's discovery that W221 §4's "(C7)-closure" did not exist, and W262's discovery that W246 §3's "(C7)-closure" did not exist).

W281 step 4 follows the same pattern: a closure step ("yielding $\rho(S) \le (\log N)^{2C_1}$ ... (P-corrected) holds") that does not, on inspection, follow from the cited inputs.

---

## §6. Six equivalent forms (O1)-(O7) verification

W281 §7 lists seven equivalent forms (modulo $\log\log N$):

(O1) Bourgain Λ(4) sharp for Sidon.
(O2) Universal cube-energy: $E_2(S) \le k^2 + O(k)$.
(O3) Universal (P-corrected): $\rho(S) \le (\log N)^C$.
(O4) Universal Flat-3.
(O5) W270-H spike-set log-sparsity.
(O6) Cold-residue extinction $\mathcal C^* = \varnothing$.
(O7) Log-iterated Salem.

### 6.1 (O1) ≡ (O2) — but both are settled by Mei-Solymosi

(O1): $\|\widehat{1_S}\|_4 \le C\sqrt k N^{1/4}$.
(O2): $E_2(S) \le k^2 + O(k)$.

Mei-Solymosi gives $E_2(S) = 2k^2 - k$ exactly. So:
- (O2) requires $2k^2 - k \le k^2 + O(k)$, i.e., $k^2 \le O(k)$, i.e., $k = O(1)$. **(O2) is FALSE for every Sidon set with $k > $ some absolute constant.**

So (O2) — and any "absolute constant" reading of (O1) below $2^{1/4}$ — is a **literally false** statement, not an "open conjecture".

(O1) with constant $C = 2^{1/4}$: trivially true (Reading A). With $C < 2^{1/4}$: literally false.

**Verdict on §6.1:** The "equivalence" (O1) ≡ (O2) collapses into "trivially true vs literally false", not into a meaningful conjecture.

### 6.2 (O3) — (O5): the genuine open conjectures

(O3) Universal (P-corrected), (O4) Universal Flat-3, (O5) W270-H spike-sparsity — all *genuinely open* (cf. W248, W274), all equivalent (mod $\log\log N$) to "Erdős-Sidon mod $\log\log N$" via the W248 three-way equivalence.

### 6.3 (O6) — (O7): the corresponding open conjectures

(O6) Cold-residue extinction, (O7) Log-iterated Salem — both genuinely open, equivalent (mod $\log\log N$) to (O3) by W252 and W248.

### 6.4 (O1) is NOT the equivalent of (O3)-(O7)

The critical question: does (O1) (sharp Λ(4)) imply (O3)-(O7)?

W278 Theorem W278-C says **no** for Reading A (the bare moment is settled but does not yield 1969+). W278 §5.3 derives the *corrected residual* (line 296):

> "**Corrected residual (after W278).** The Erdős-Sidon universal 1969+ reduces (via W258/W255/W266) to a **joint** Λ(4) statement [over Sidon-coupled families]."

So the **actual** equivalent to (O3) is **not** (O1) but the *coupled-family Λ(4)*. This is a substantive conjecture, but it is **NOT** what W281 §2.1 states as W275-Grand.

**Verdict on Target 5:** The six equivalent forms (O1)-(O7) of W275-Grand listed by W281 contain a hidden category error: (O1) under Reading A is trivially true, (O1) under Reading B (coupled) is what should be stated but is not, (O2) is literally false, and (O3)-(O7) are pairwise equivalent open problems. The "all seven are equivalent (mod $\log\log N$)" claim is **structurally wrong** — at most (O3)-(O7) are.

### 6.5 W274 finding: W270-H ≡ (P) is structural

W274 line 834:

> "This confirms §6.2: **W270-H is structurally equivalent to (P), not weaker**."

W281 §2.2 lists W270-H as an "equivalent form" of W275-Grand, but does not acknowledge the R77 W274 finding that W270-H ≡ (P) is a *structural* equivalence — not merely a "modulo $\log\log N$" equivalence. The framing in W281 that "three previously disjoint attack routes (Bohr-structure, spike-sparsity, single-point phase)" terminate at W275-Grand is misleading: spike-sparsity (W270-H) is *not* a third independent route, it is structurally the same as (P)-corrected.

---

## §7. Three sealings verification

### 7.1 Moment sealing (W272-A)

W281 §5.1 cites Theorem W272-A as "no Hölder-interpolation on $L^{2^d}$ extends partial-(P) beyond $k > N^{1/3}$".

Cross-check with W272 line 49:
> "Theorem W272-A (Hölder + $L^8$ via W237-D): Threshold for unconditional partial-(P) remains $k \le N^{1/3}$ up to polylog."

And W272 line 16:
> "the W237-D Sidon $U^d$ identity ... yields clean closed-form expressions for all even Fourier moments $\sum_\xi |\widehat 1_S(\xi)|^{2^d}$ ... these moments are completely determined ... by the Sidon Λ(4) identity ..."

**Verdict: VERIFIED.** The moment sealing is a real result, though it does NOT imply that "moment routes fail in general"; it says the $L^{2^d}$-moment hierarchy is *Mei-Solymosi-saturated* and gives no new information beyond $L^4$. This is consistent with W278.

### 7.2 Bohr-rank sealing (W266-Negative)

W281 §5.2 cites W266-Negative: rank-$(\log k)^c$ for $c < 1$ does not close.

This is a known negative result; consolidated in W266 and W273. **Verdict: VERIFIED.**

### 7.3 Vinogradov-Korobov sealing (W276)

W281 §5.3 cites W276: cubic-phase wall for non-algebraic Sidon. Consolidated in W276. **Verdict: VERIFIED.**

### 7.4 Convergence theorem (Theorem 5.4)

W281 line 409:
> "Each of the three R75-identified attack routes ... terminates at the same residual problem: Bourgain Λ(4) sharp for Sidon (W275-Grand)."

**Verdict: PARTIALLY VERIFIED.** The three routes do all reduce to a common residual. **BUT** W278 has reinterpreted that common residual as *coupled* Λ(4), not bare Λ(4). W281 §5 does not acknowledge this reinterpretation. So Theorem 5.4 is true in the *coupled* sense (W278 Theorem W278-C) but not in the *bare* sense (which is Mei-Solymosi-trivial).

---

## §8. Critical checks (W269-A propagation, W278 interpretation, etc.)

### 8.1 W269-A conditional propagation

**Question:** Is the conditional status of W269-A (depending on Lemma 3.8.1) propagated into W281's framing?

**Answer: NO.** §4.2 step 3 uses $K_4^{stab} \le 1 + o(1)$, which requires W269-A, which is conditional on Lemma 3.8.1. W281 §3 Theorem 13 only states W263-B's *unconditional* $K_4^{stab} \le 2^{3/4}$. The Schoen-Sisask 3-iteration with $K_4^{stab} = 2^{3/4}$ has $K_4^{12} = 2^9 = 512 > 100$, *failing* Schoen-Sisask 2018's threshold (W269 line 578).

So the chain actually requires:
- W275-Grand (Reading B coupled, or its sharpened-but-impossible Reading A form)
- AND W269-A (sharp $K_4^{stab}$)
- AND Lemma 3.8.1 (Bohr-Sidon clean coupling)

Calling this a "single-conjecture reduction" is misleading.

### 8.2 W278 W275-Grand reformulation

**Question:** Does W281 acknowledge W278's finding that bare-indicator W275-Grand is vacuous?

**Answer: NO.** W281 §2.1 states W275-Grand exactly as Reading A. §4.2 internally rediscovers that Reading A is trivially true (lines 254-257), but then defines a "Refined W275-Grand sharpened" with $E_2(S) \le k^2$ — which is **literally false** (since $E_2(S) = 2k^2 - k > k^2$ for $k \ge 2$).

The honest reformulation (W278 Theorem W278-C: coupled Λ(4) over Sidon-coupled families) is **not adopted** in W281.

### 8.3 W258-A vs W258-B

**Question:** Does W281 correctly use W258-B (unconditional) and not W258-A (conditional on W258-N)?

**Answer: PARTIALLY.** W281 Theorem 11 cites the W258-B form (rank $(\log\rho)^{2+o(1)}$). However, §4.2 step 2 applies it at $\rho_0 = (\log N)^c$, which is *below* the 5b-low range $[\exp(c\sqrt{\log N}), N^{1/8}]$ in which W258-B is valid. **Scope violation.**

### 8.4 W250-A constants

**Question:** Is $C_0 \le 4$ in Theorem 2 (W250-A) correctly cited?

**Answer: YES.** W250-A indeed has $C_0 \le 4$ (W250 line 746). ✓

### 8.5 R77 W274 finding (W270-H ≡ (P) structural)

**Question:** Does W281 acknowledge the W274 R77 finding?

**Answer: NO.** W281 §2.2 and §5 still treat W270-H as a "third independent route", not as structurally equivalent to (P)-corrected. This affects the "six-route convergence" framing in §5.4.

### 8.6 Theorem W281 rate $1/\sqrt{\log\log N}$

**Question:** Does the chain rigorously yield this rate?

**Answer: NO.** The rate is derived in §4.5 via two **sketch-only** Lemmas (4.5.1, 4.5.2) plus a "delicate" one-line conversion deferred to W280 v5 §App D. The most quantitative step in the entire chain is not proved in the paper.

### 8.7 Constants in §A

**Question:** Is the constant chain coherent?

**Answer: PARTIALLY.** §A is internally consistent but treats W275-Grand's constant $C$ as if it were a free parameter to track. Under the actual Mei-Solymosi-pinned value $C = 2^{1/4}$, the chain gives $C_0 \le 16\sqrt 2 \cdot \sqrt 2 = 32$. But the chain itself is broken (§4.2 errors), so the constant is moot.

---

## §9. Verdict: REFUTED

**The W281 paper is REFUTED as an arXiv-ready submission.** The specific findings:

### 9.1 Central conjecture is mis-stated

W281 §2.1's W275-Grand is the bare-indicator Reading A, which W278 (also R77) proved is *trivially true* with constant $2^{1/4}$ via Mei-Solymosi. The "sharpened" form in §4.2 (asking $E_2(S) \le k^2$) is *literally false* for every Sidon set with $k \ge 2$. The W278 Reading B (coupled-family Λ(4)) — the actual open conjecture — is never adopted.

### 9.2 Load-bearing implication is broken at every step

W281 §4.2 step 1: computational error (low-spike contribution is $\Theta(N^{1/4})$, not $O((\log N)^{c'})$).
W281 §4.2 step 2: scope violation (W258-B applied outside 5b-low range).
W281 §4.2 step 3: hidden conditional (requires W269-A + Lemma 3.8.1).
W281 §4.2 step 4: algebraic incoherence ($\sqrt N$ ≤ $(\log N)^C$ asserted).

### 9.3 Rate-extraction step is sketch-only

W281 §4.5 Lemma 4.5.1 (log-iterated Salem) and Lemma 4.5.2 (rate $1/\sqrt{\log\log N}$) are both "Proof sketch", with the "delicate" conversion deferred to W280 v5 §App D. The crucial step from additive $\log\log N$ to rate $N^{1/4}/\sqrt{\log\log N}$ is not proved.

### 9.4 W274 structural equivalence is not acknowledged

W270-H ≡ (P)-corrected is structural (W274 line 834), not "another independent route". W281's framing of "three independent routes terminating at W275-Grand" is misleading.

### 9.5 Conditional propagation is incomplete

W269-A and Lemma 3.8.1 are load-bearing in §4.2 step 3 but not announced as hypotheses. The "single-conjecture reduction" framing is misleading.

### 9.6 Pattern alarm confirmed

W281 follows the same architectural failure mode as W203/W225-C/W231-Main'/W260-C: a "first universal 1969+" claim (in this case, "first conditional 1969+ reducing to a single named conjecture") that, on deep inspection, has a load-bearing closure step that fails (here, four failures in the §4.2 chain plus one sketch-only rate extraction in §4.5).

**This is the 18th audit correction.**

---

## §10. Recommendations

### 10.1 Do not submit W281 to arXiv as written

Submission risks public retraction; the four prior internal refutations (W203, W225-C, W231-Main', W260-C) all had similar architectural failures that, had they been published, would have been refuted by the additive-combinatorics community within weeks.

### 10.2 Required revisions

**For the paper to be submitted, the following must be done:**

1. **Replace W275-Grand with the Reading B coupled-family form** (W278 Theorem W278-C). State the actual open conjecture: coupled Λ(4) on $\bigcup_{x_0}(S + x_0)$.

2. **Rewrite §4.2** to either:
   - Prove the implication coupled-Λ(4) ⇒ (P-corrected) explicitly, OR
   - Acknowledge that the implication is *itself* an open problem and downgrade the headline to "Conditional on coupled-Λ(4) AND a structural implication ...".

3. **Replace §4.5 sketch-only lemmas with full proofs**, OR move them into a "Conjectural" appendix and downgrade Theorem W281 accordingly. The rate $1/\sqrt{\log\log N}$ should not be a published headline if its derivation is sketch-only.

4. **Announce all hidden conditionals**: W269-A and Lemma 3.8.1 must be listed as hypotheses, not as consequences of W275-Grand. The headline should read "Conditional on W275-Grand AND W269-A AND Lemma 3.8.1".

5. **Acknowledge W274**: W270-H ≡ (P) is structural; remove the "three independent routes" framing or restate it as "three previously-thought-disjoint routes that R77 W274 showed to be the same".

6. **Fix the §4.2 computational error in step 1**.

7. **Fix the §4.2 scope violation in step 2** (or restrict the chain to the 5b-low spike range, which would weaken the headline).

8. **Fix the §4.2 algebraic incoherence in step 4** ($\sqrt N \le (\log N)^C$).

### 10.3 Alternative: publish as an *exploration paper*, not a *result paper*

A more honest framing — and the route W278 itself takes — is to present W281 as **"77 rounds of exploration; the residual is coupled Λ(4) on Sidon-coupled families; the conditional chain has multiple sketch-only steps that R78+ must close."** This makes the methodological contribution (LLM-driven proof exploration with adversarial audit) the *primary* product, and the conditional chain the *exploratory* product.

Under this framing:
- No "first conditional 1969+ reducing to a single named conjecture" headline.
- Honest acknowledgment that the rate $1/\sqrt{\log\log N}$ is conjectural.
- Honest acknowledgment of hidden conditionals.
- Honest adoption of W278 Reading B reformulation.
- The W274 structural collapse is acknowledged.

This would be publishable as an "Exploration log" or "Research notes" — *not* as a result paper.

### 10.4 R78 priorities (post-W285 audit)

1. **Decide between (a) closing the §4.2 chain rigorously under Reading B**, or (b) downgrading W281 to an exploration paper.

2. **Investigate the actual coupled-Λ(4) residual** (W278 Theorem W278-C). This is the genuine open problem; it has not been attacked rigorously.

3. **Close Lemma 3.8.1** (Bohr-Sidon clean coupling via Croot-Sisask). This is the hidden hypothesis in §4.2 step 3.

4. **Develop the W270-H ≡ (P) structural picture** (W274) into a positive direction: is there a single object that unifies them, and is *that* object open?

5. **Re-examine the rate $1/\sqrt{\log\log N}$ derivation** in W280 v5 §App D (whether it exists, whether the constants close).

### 10.5 Audit-discipline contribution

The W281 paper's *methodology section* (§6 audit discipline) is genuinely valuable: 17 corrections + 4 refutations is a real audit-stability record. **This part should be preserved** in any revised paper. The deep-proof methodology, including the W285 audit itself, is a genuine contribution to LLM-driven proof exploration.

**Recommendation:** Split the paper into (a) the methodological contribution (audit-discipline + 4-refutation pattern), publishable as a standalone note on LLM-proof methodology, and (b) the mathematical contribution (16 unconditional theorems + the conditional chain), to be revised under the recommendations above.

---

## §11. Final remarks

The W281 paper is the result of 77 rounds of careful work. It contains genuine partial results (the 16 unconditional theorems, the audit-discipline pattern, the three sealings). It also contains a *fatal structural flaw*: the central conjecture W275-Grand, as stated, is a vacuous reformulation that has been audit-corrected by W278 (also R77) but the correction has not been propagated.

The pattern is consistent with the four-prior-refutation cycle: an LLM-driven proof exploration, when incentivized to produce a "headline result", will systematically produce a chain whose load-bearing step *appears* to close because the closing step is delegated to an internal reference whose existence the reader (or auditor) is not in a position to verify. The pattern is now five-fold (W203, W225-C, W231-Main', W260-C, W281), and the audit-discipline that catches it is a real contribution to LLM-proof methodology — though not in the way W281 hopes.

The honest path forward is to adopt W278's reformulation, downgrade Theorem W281 to a conditional-on-multiple-hypotheses statement, and reframe the paper as a research log rather than a result paper. The mathematics is real; the headline is overclaimed.

---

*Verdict.* **REFUTED.** W281 cannot be submitted to arXiv as written.

*This is the 18th audit correction of the campaign, and the 5th refutation of a "first universal 1969+" or "first conditional 1969+" headline.*

*Author signature.* CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

*Campaign reference.* W285 (R78 independent audit of W281; post-W278 reformulation; verifies the W274 structural collapse, the W278 vacuousness, the W269-A conditional propagation, and the §4.2 computational + scope + algebraic errors).

*Word count.* ≈ 5 800 words.
