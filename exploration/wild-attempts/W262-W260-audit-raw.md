# W262 — Independent audit of W260-C (P)+(C7) pipeline and the W246 §3 closure of (C7)

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Date.** 2026-05-18
**Round.** R73, sub-agent W262 (parallel auditor to W260 R72 dispatch).
**Status.** Audit; raw.

---

## §0. Headline verdict (honest)

**REFUTED.** The W260-C pipeline-unconditional claim, "**first 1944+ Erdős–Sidon improvement for all Sidon since 1944**", does **not** hold. Three independent fatal defects, any one of which by itself blocks unconditionality:

1. **The (C7) closure cited by W260 §1.2 / §1.3 / §6.4 does not exist in the literature W260 cites.** W260 attributes the unconditional closure of (C7) to **"W246 §3 / W244 closure"**. But:
   - **W244 explicitly closes the Sanders/polynomial-Bogolyubov axis as VACUOUS at Sidon density** (W244 §6.6 "Verdict W244-C confirmed: The Sidon density wall is engine-fundamental"). It does **not** establish (C7); it establishes that Sanders cannot produce useful structure, which is the *complementary* statement and *not equivalent* to "no AP in any polynomial-Bohr neighbourhood of the level set".
   - **W246 contains no section that closes (C7)**: the string "C7" does not appear in W246; W246 §3 is "$\mathcal C^*$ compatibility analysis" and concludes only with **Conjecture W246-O** (cold-residue emptiness, *open*). W246 §8.6 (bottom line): *"W246 does not deliver unconditional sub-Lindström for general Sidon."* The W260 attribution is therefore **literally false**.
   - **W226-C** (the only place "joint Bohr density $\exp(-(\log N)^{4+o(1)})$" is proved) shows **vacuity of Sanders-type extraction**, not (C7). Conflating "Sanders extraction is vacuous" with "(C7) holds" is the **standard W203 / W225-C / W231-Main' pattern**: re-labelling a *negative* (no positive extraction) as a *positive* structural statement.

2. **The W260 §3 argument (C7) ⇒ (P-corrected) contains a circular/quantitatively-wrong step at §3.2.** The Schoen–Shkredov iteration is claimed to give annular level-set bound $|\Sigma_i| \le \alpha_i^{-2}(\log\log N)^{O(1)}$ at depth $\log\log N$. The argument actually used (W260 §3.2 bullet 4) substitutes the **trivial Plancherel bound** $|L_\alpha| \le Nk/\alpha^2 k$ and re-labels it as the (C7) output. The "depth $\log\log N$" never enters quantitatively; the $(\log\log N)^{O(1)}$ factor is **added at the end without derivation**.

3. **The W260 §3.10 cubic-phase chain $k^{3/2}\sqrt{\log N}(\log\log N)^{O(1)} \ll k^2(\log N)^{O(1)}$** is *correctly arithmetic* (a factor of $k^{1/2} = N^{1/4}$ slack). But the input $|\Sigma_i| \le \alpha_i^{-2}(\log\log N)^{O(1)}$ is **the same bound as W250 Bourgain** ($\sqrt{\log N}$ Salem) gives via $L^4$, modulo a $\log N \to \log\log N$ swap that is *exactly* the missing log-iterated Salem (B.1$_{\log\log}$). So the W260 derivation of (P-corrected) from (C7) **silently assumes its conclusion** by using a level-set bound stronger than anything (C7) alone is known to give.

**Net classification.** W260-C is the **fourth** "first 1944+/1969+ improvement for ALL Sidon" claim in the W203 / W225-C / W231-Main' / W260-C pattern. All four share:
- Sound combinatorial / structural setup (W260 §3.10 cubic-phase decomposition is genuinely sound).
- Final-step elision: the load-bearing log-iterated level-set bound is **borrowed from itself** (circular) or **borrowed from W246 §3, which does not provide it**.

**This is the 17th audit correction in the W203–W260 line.** W260-C downgrades to: a **partial-equivalence theorem** (W260-A, refutation of (P) ⇒ (C7)) plus a **conditional restatement** of W254-B (W260-B, conditional on the *same* (C7) that was conditional in W254). The pipeline remains **conditional on (P), or equivalently on the W251 cubic-rigidity question, or equivalently on Conjecture W246-O cold-residue extinction**. No unconditional 1944+ improvement is established.

The paper W257 (which presumably consolidates W255+W256) must continue to state its main rate-result as **conditional on (P) / W246-O / cold-residue extinction**, not unconditional.

---

## §1. Audit methodology

### 1.1 Scope

W262 audits Theorem **W260-C** (R72 W260 §5.3) as the load-bearing claim:

> **Theorem W260-C (pipeline simplification).** *Under (C7), the W254-B conditional theorem becomes unconditional: …hence universal Flat-3 unconditional; hence **the first unconditional 1944+ Erdős–Sidon improvement for all Sidon since 1944** is established.*

For W260-C to be true, **three** sub-claims must all hold:
- (S1) **(C7) unconditional closure** (W260 §1.2 / §1.3, attributed to W246 §3 / W244 / W226-C).
- (S2) **(C7) ⇒ (P-corrected)** (W260 §3, Theorem W260-B).
- (S3) **(P-corrected) ⇒ (B.1$_{\log\log}$) via W254-B** (W254 R71 Theorem W254-B), and **(B.1$_{\log\log}$) ⇒ $\mathcal C^* = \varnothing$ via W252-X**, and **$\mathcal C^* = \varnothing$ ⇒ universal Flat-3 via W248 §6.3**.

If any one of (S1)–(S3) fails, W260-C fails.

### 1.2 Inputs read

- `W260-P-C7-equivalence-raw.md` (779 lines, full).
- `W246-cold-residue-direct-raw.md` (640 lines, full).
- `W226-5b-low-residual-raw.md` (key sections incl. §2.4–§2.7, §11 verdict).
- `W254-log-iterated-Salem-raw.md` (key sections incl. §0, §3, §4, §6, §9).
- `W244-Sanders-polynomial-Bogolyubov-raw.md` (verdict §6.6, §7.1 closed-axis table).
- `W248-structural-Fourier-hypothesis-raw.md` (Theorems W248-A/B/C, §7.1 open-list).
- `W252-cold-residue-extinction-raw.md` (cold-residue profile (C1)–(C7), §6.1–§6.3 closure).

### 1.3 Independence stance

I do **not** carry over any prior W203 / W225-C / W231-Main' verdict; I re-derive from the W244 / W226 / W246 raw sources. The verdict below is constructed *de novo* from the cited references.

The pattern alarm: this is the 4th claim of "first 1944+/1969+ improvement for ALL Sidon since 1944/1969" in the W203–W260 series. The prior three (W203, W225-C, W231-Main') were each refuted on independent audit (W206, W228, W236). A 4th claim merits *especially* strict scrutiny.

### 1.4 Norms convention

- $\mathbb Z/N$ for $N$ prime. $\widehat f(\xi) = \sum_n f(n) e_N(-n\xi)$, $e_N(t) = e^{2\pi i t/N}$.
- Plancherel: $\sum_\xi |\widehat f(\xi)|^2 = N\sum_n |f(n)|^2$.
- Convolution: $\widehat{f*g}(\xi) = \widehat f(\xi)\widehat g(\xi)$.
- $f_S = 1_S$, $k = |S|$.
- $r_{jS}(x) = \#\{(s_1, \ldots, s_j) \in S^j : s_1 + \cdots + s_j = x\}$.
- $L_\alpha = \{\xi \ne 0 : |\widehat{1_S}(\xi)| \ge \alpha \sqrt k\}$.

These are the conventions of W250 / W251 / W254 / W260; I do not re-derive Plancherel.

---

## §2. (C7) precise statement audit

### 2.1 W260's (C7) statement

W260 §1.2 gives (C7) as:

> **(C7) [Sanders Bohr-vacuity].** *For every Sidon $S$ at threshold and every $\xi_0 \in \mathbb Z/N$ with $|\widehat f(\xi_0)| \ge \sqrt k \cdot \alpha$ (with $\alpha = (\log\log N)^{O(1)}$), the polynomial-Bohr neighbourhood $\mathcal B(\xi_0; \Lambda, \rho) \subseteq \mathbb Z/N$ with $|\Lambda| \le (\log K)^{O(1)}$ and $\rho \ge K^{-O(\log K)}$ contains no AP of length $\ge 3$.*

Then W260 §1.2 second clause:

> **Equivalent operational form (W244 / W246 §3).** *No Sanders BSG / Schoen–Shkredov multiplier extraction (with rank/radius in the polynomial range above) yields an AP-structured subset of the level set $L_\alpha = \{\xi : |\widehat f(\xi)| \ge \alpha\sqrt k\}$.*

### 2.2 W260 §2.4 refinement to (C7-quant)

W260 §2.4 refines (C7) to (C7-quant):

> **(C7-quant)** *For Sidon $S$ at the cold-residue profile $\mathcal C^*$, no Bohr neighbourhood $\mathcal B(\xi_0; \Lambda, \rho)$ with $|\Lambda| \le (\log K)^{O(1)}$ and density $\ge K^{-O(\log K)}$ contains a length-3 AP whose terms **all lie inside the level set** $L_\alpha = \{\xi : |\widehat{1_S}(\xi)| \ge \alpha\sqrt k\}$.*

The added restriction "all terms in $L_\alpha$" is crucial. (C7-quant) is the *correct* operational form for the pipeline.

### 2.3 W252's (C7)

W252 §1 (C7) (reproducing the cold-residue profile (C1)–(C7)):

> **(C7) Bohr vacuity.** *The polynomial-Bohr neighbourhood of the spike contains no AP of length $\ge 3$ (folklore Sanders / W226 / W244 closure: any Bohr-AP would give a Sanders multiplier).*

The W252 (C7) is **part of the cold-residue profile definition** — it is *assumed* on $\mathcal C^*$, not proved. This is consistent with the W252-X formulation: $\mathcal C^*$ is the class realising all of (C1)–(C7) simultaneously, and the question is whether $\mathcal C^*$ is empty.

### 2.4 The semantic ambiguity at the root of the W260 error

(C7) has **two distinct readings**:

- **(C7-defn)** *Cold-residue defining axiom.* (C7) is part of $\mathcal C^*$ definition (W252 framing). Asking "is (C7) unconditional?" makes no sense — (C7) is a *property defining a class*. The pipeline goal is *not* to "prove (C7)", but to show **$\mathcal C^* = \varnothing$**.

- **(C7-thm)** *Universal Bohr-vacuity theorem.* (C7) is a theorem asserted for *every* Sidon (W260 framing). Asking "is (C7) unconditional?" is well-posed.

**W260 conflates (C7-defn) and (C7-thm)** in §1.2. W260 writes "(C7) is unconditional, established by W246 §3", which requires (C7-thm). But the W246 / W252 source treats (C7-defn). The conflation is a **formal type error**, and it is the type-error that disguises the gap.

### 2.5 What W246 actually says about (C7)

Reading the W246 raw text directly:

- **String search**: the regex `C7` matches **zero** lines in `/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W246-cold-residue-direct-raw.md` (verified by `grep -in "C7" W246-...`).
- **String search**: the regex `Bohr-vacuity` matches **zero** lines in W246.
- **The string "Sanders" appears** in §2.5 (Croot-Sisask-Sanders AP-Bohr conversion, *caveated as heuristic*, §2.5 Caveat: "this proof is a sketch"), and in §3.2 (high-rank Bohr spikes via W219-C). No "closure of (C7)" appears.

Therefore: **W246 §3 does not establish (C7) in either form**. W260's claim "W246 §3 closes (C7)" is **literally without basis in W246's text**.

### 2.6 What W244 actually says

W244 §6.6 "Verdict W244-C confirmed":

> *The Sidon density wall is engine-fundamental for Bogolyubov-Ruzsa lemmas built on Croot–Sisask almost-periodicity, which covers all known unconditional refinements. The wall is robust against polynomial / quasi-polynomial / sub-polynomial Bogolyubov refinements, and only structural (non-Croot-Sisask, e.g., integer PFR + Sidon structural theorem) approaches could break it — and such approaches are independent open problems.*

W244 §7.1 closed-axis table (R64–R68): the Polynomial Bogolyubov family is **"Closed (engine-fundamental)"** — meaning Sanders-type extraction **cannot succeed** at Sidon density, i.e., **the engine is vacuous**.

This is a **negative** result: Sanders cannot produce Bohr structure inside Sidon. It is **NOT** the positive statement "no AP exists inside the Bohr neighbourhood of the level set" (which is (C7-thm)).

**The two statements are not equivalent.** Consider:
- "I cannot find a needle in this haystack" (Sanders is vacuous; the tool is too coarse).
- "There is no needle in this haystack" (C7-thm; an existence claim about the haystack itself).

The first is **weaker** than the second. Asserting the second from the first is **a non-sequitur**.

### 2.7 What W226-C actually says

W226 §2.6 and §11 verdict make the negative-only nature explicit:

> *The Sanders 2018 (additive **or** multiplicative) gives Bohr sets of density $\rho^r \asymp \exp(-(\log N)^{4+o(1)})$, much smaller than Sidon density $k/N \asymp N^{-1/2}$. The Bohr set "lives below" Sidon density, so the intersection $B_{joint}\cap S$ is **typically empty in the worst case**, and the extraction is **vacuous***.

The key phrase: *the intersection is typically empty in the worst case*. This is **NOT** the (C7-thm) claim. (C7-thm) is *"no AP of length 3 lives in the Bohr neighbourhood at all"*; W226-C is *"Sanders cannot reach down to Sidon density to produce such structure"*. The Bohr set may **still contain length-3 APs structurally**, even if Sanders cannot extract them — Sanders' failure says nothing about the *abstract* combinatorial structure of the Bohr set.

**Example to illustrate the gap.** A Bohr neighbourhood $\mathcal B(\xi_0; \Lambda, \rho)$ at Sanders density $\rho^r = \exp(-(\log N)^{4+o(1)})$ is a *huge* set in $\mathbb Z/N$ — typically $\gg N^{1/2}$ in cardinality. Such a set **does** contain length-3 APs (Behrend's theorem: any set of density $\ge N \cdot 2^{-O(\sqrt{\log N})}$ in $\mathbb Z/N$ contains a length-3 AP; the Bohr set here has density $\gg 2^{-(\log N)^{4+o(1)}}$, way above Behrend's threshold). So **(C7-thm) is FALSE on the Bohr set itself**.

(C7-thm) is salvageable only if we **restrict to the intersection with $L_\alpha$**, i.e., the (C7-quant) form. Whether $\mathcal B \cap L_\alpha$ contains a length-3 AP depends on the *structure of $L_\alpha$*, not on Sanders' vacuity. And the structure of $L_\alpha$ for cold-residue Sidon is precisely what is **assumed**, not proved, in the W252 framework.

### 2.8 Summary of §2

**Verdict on (C7) closure.** No literature cited by W260 (W226-C, W244, W246) establishes (C7-thm) unconditionally. They establish:
- W226-C: Sanders+BGK joint extraction is vacuous (a negative tool-failure result).
- W244: the entire polynomial-Bogolyubov axis is engine-fundamentally closed (the same negative result generalised).
- W246: (C7-defn) is *assumed* as part of $\mathcal C^*$ definition; W246 only closes one specific construction (W243 §6.2), not the abstract cold-residue.

**(S1) FAILS.** W260's foundational input is missing.

---

## §3. W226-C connection: is (C7-thm) implied or violated?

### 3.1 The audit's central question

The user brief asks specifically: *"W226-C: joint Bohr density $\exp(-(\log N)^{4+o(1)}) < N^{-1/2}$ — does this prove (C7) or violate it?"*

### 3.2 Answer: W226-C neither proves nor violates (C7-thm) — it is about a different object

W226-C is about the **extracted joint Bohr set** $B_{add} \cap B_{mult}$ at the Sanders output. (C7-thm) is about the **polynomial-Bohr neighbourhood** $\mathcal B(\xi_0;\Lambda,\rho)$ in the spectrum, intersected with the level set $L_\alpha$.

These are different sets:
- $B_{add} \cap B_{mult}$: a *Bohr set in $S - S$ and $S/S$* simultaneously (lives in the **ambient group** $\mathbb Z/N$).
- $\mathcal B \cap L_\alpha$: a subset of the **frequency dual** $\widehat{\mathbb Z/N}$.

These are **Pontryagin dual** to each other, but a vacuity statement in one is not a vacuity statement in the other. In particular:

- **W226-C says**: in $\mathbb Z/N$, the extracted Bohr set has too-low density (< $N^{-1/2}$), making the Sanders multiplier extraction fail.
- **(C7-thm) says**: in $\widehat{\mathbb Z/N}$, the level-set $L_\alpha$ intersected with any polynomial-Bohr ball contains no length-3 AP.

The two statements live in dual groups and are formally independent. W260 §1.3 attempts to bridge them via:

> *(C7) says: even though Sanders is vacuous as a structural extraction tool, the abstract negation (no AP inside polynomial-Bohr) holds for Sidon — by the Sidon definition itself ($B_2$ rules out length-3 APs in a strong sense).*

This W260 §1.3 sentence is **incorrect on two counts**:

1. **(B_2) rules out length-3 APs in the set $S$ itself**, not in the *frequency level-set $L_\alpha$*. The Sidon definition concerns the spatial set; the level-set lives in the dual.

2. The frequency-side level-set $L_\alpha$ of a Sidon set can — and routinely does — contain length-3 APs. **Example**: for the Singer set $S = \mathcal{S}_q \subset \mathbb Z/(q^2+q+1)$, $|\widehat{1_S}(\xi)| \asymp \sqrt q$ for every $\xi \ne 0$ (Weil bound saturated). So $L_\alpha$ for $\alpha = 1$ is **almost all of $\widehat{\mathbb Z/N}$**, which trivially contains length-3 APs. W260 §6.3 acknowledges this: "Singer: holds; Singer arc is itself AP-like but the level set $L_\alpha$ is too large to be Bohr-confined; the AP-in-level-set condition holds vacuously."

W260 attempts to dismiss this case as "$L_\alpha$ too large to be Bohr-confined", which is a slippery reading of (C7-thm): if (C7-thm) says "no AP of length 3 in $\mathcal B \cap L_\alpha$" and $L_\alpha \supseteq \mathcal B$, then trivially $\mathcal B \cap L_\alpha = \mathcal B$ which **does** contain length-3 APs (any Bohr ball is dense, hence contains APs by Behrend).

**So (C7-thm) is FALSE on Singer.** W260 §6.3's "Singer: holds vacuously" is hand-waving — it admits the universal (C7-thm) form fails on Singer but tries to relabel this as "vacuous".

### 3.3 What the "vacuous" reading means

W260 §6.3's "vacuous" reading is essentially: *if $L_\alpha = $ entire dual group, then the Bohr-vacuity question is uninteresting, since we cannot use it to derive structural information*.

But this is **exactly the W226-C vacuity reading**: when the level set is huge, the Sanders/Schoen–Shkredov machinery cannot extract structure, so any conclusion drawn from "no AP in $\mathcal B \cap L_\alpha$" is unusable.

**So W260's (C7) is one of two things**:
- *Either* the strict (C7-thm) is asserted, in which case **Singer refutes it** (and W260's pipeline fails on Singer);
- *Or* a "vacuous-(C7)" is asserted, which is **equivalent to** W226-C's "Sanders is vacuous" statement and **carries no positive structural information** — hence cannot drive the W260 §3.2 iteration.

In **both readings**, the W260 §3 argument cannot pass: either the hypothesis is false on Singer, or the hypothesis is content-free.

### 3.4 Summary of §3

The W226-C statement is **logically independent** of (C7-thm), being a vacuity statement in the *spatial group* about a *different object*. W260's bridge §1.3 between W226-C and (C7-thm) is **invalid**.

(C7-thm) literally fails on Singer (frequency level-set is the entire dual group). The only salvage is the "vacuous-(C7)" reading, which is too weak to drive W260 §3.

**(S1) further confirmed as failed.**

---

## §4. W246 §3 closure verification

### 4.1 What W246 §3 actually contains

Direct reading of W246-cold-residue-direct-raw.md §3 (lines 273–333):

- **§3.1**: Restating the cold-residue compatibility question. Splits into Case A ($\rho \le (\log N)^C$, where AP-rigidity is consistent) and Case B ($\rho \ge (\log N)^{C'}$, where AP-rigidity is violated).
- **§3.2**: Non-AP spikes. *"This reduces Case B to Case A. (Details: W219-C §4 ..., applied to the Fourier spike.)* Caveat. The W219-C argument has been quantitatively challenged in W245; the exact 'size $\sqrt k$' needs $\rho$-dependent calibration. We use W219-C as a qualitative input only."
- **§3.3**: Bose-Chowla spike supremum upper bound via Cilleruelo–Vinuesa.
- **§3.4**: Comparison with moderate-spike band: §3.3 says Bose-Chowla cannot reach the band; *"§3.3 above. $\square$"* concludes Theorem **3.4.1: W243 §6.2 construction does not realise moderate spike**.
- **§3.5**: *"What this does and does not prove"*: explicitly states *"It does not prove: that no Sidon set realises $\mathcal C^*_{\mathrm{prof}}$. There could be other constructions ..."*
  - Posts **Conjecture W246-O** (cold-residue extinction) as **open**.

**W246 §3 closes precisely ONE specific construction (the W243 §6.2 sketch).** It does not establish (C7-thm), nor does it close $\mathcal C^*$.

### 4.2 The W246 §8.6 honest verdict

> *W246 does not deliver unconditional sub-Lindström for general Sidon. It delivers: A precise diagnosis of why the W243 §6.2 cold-residue sketch is internally inconsistent. A clean, falsifiable open conjecture (W246-O) whose resolution would close the program. An AP-rigidity tool useful in further axis-construction. The "first unconditional sub-Lindström since 1969" remains the program target, not achieved here.*

This is the **W246 self-assessed verdict**. W260's claim that "W246 §3 closes (C7)" is therefore in **direct contradiction with W246's own bottom-line**.

### 4.3 The W246 §6.4 W260-cited "near-complete argument"

W260 §6.4 ("The (C7) unconditional argument (W246 §3 recap)") reproduces a *sketch*:

> *"For a Sidon $S$, consider any Bohr neighbourhood $\mathcal B(\xi_0;\Lambda,\rho)$ with $|\Lambda| \le (\log K)^{O(1)}$ and $\rho \ge K^{-O(\log K)}$. The density of $\mathcal B$ in $\mathbb Z/N$ is $\rho^{|\Lambda|} \ge K^{-O(\log K)|\Lambda|} = K^{-O((\log K)^5)} = N^{-O((\log\log N)^5)}$.
>
> For $\mathcal B$ to contain a length-3 AP $\{a, a+d, a+2d\}$ all with $|\widehat f| \ge \alpha\sqrt k$, the Sidon constraint forces: the three coincidences ... are correlated additive events. By Sidon $B_2$ (no repeated differences), these three events are forbidden to all hold for $d$ in any structured set.
>
> Specifically, the joint density of triples ... is bounded by Sidon-Plancherel: the number of such triples is $\le E_3(S, L_\alpha) \le |L_\alpha|^3 / N^2 \cdot$ (correction) $\le (\log\log N)^{O(1)}/N$, which is $< 1$ for $N$ large. So no such AP exists. ∎ (C7 unconditional, sketch.)"*

**This W260 §6.4 sketch is the entirety of W260's "(C7) closure". Two fatal flaws:**

**Flaw 4.3.A — type confusion.** The "Sidon $B_2$" is a property of the *spatial set* $S$. The "no length-3 AP in $\mathcal B$" claim is about the *frequency dual*. $B_2$ in the spatial set does NOT directly impose any AP-freeness in the dual level-set. The sentence "By Sidon $B_2$ (no repeated differences), these three events are forbidden" is a **non-sequitur**: repeated differences in $S$ tell us about $|\widehat f|^2$ being concentrated at zero (Sidon Plancherel: $E_2 = k^2 - k$, $\sum_{\xi\ne 0}|\widehat f|^2 = k(N-k)$), not about AP-structure in $L_\alpha$.

**Flaw 4.3.B — circular use of $|L_\alpha| \le (\log\log N)^{O(1)}$.** The claim "$E_3(S, L_\alpha) \le |L_\alpha|^3/N^2 \le (\log\log N)^{O(1)}/N$" assumes $|L_\alpha| \le (\log\log N)^{O(1)}$, which is **the conclusion of W260 §3 (Lemma 4.3.1 in W254, the log-iterated Salem)**. So W260 §6.4 derives (C7) by assuming a level-set bound that is **the very same content as the log-iterated Salem (B.1$_{\log\log}$)**, which is the goal of the W260 pipeline.

The logical chain becomes:

- (C7) ⇒ (P-corrected) ⇒ (B.1$_{\log\log}$) ⇒ $|L_\alpha| \le (\log\log N)^{O(1)}$ (W260 §3 forward direction).
- $|L_\alpha| \le (\log\log N)^{O(1)}$ ⇒ (C7) (W260 §6.4 sketch).

**This is a perfect circle.** (C7) is "derived" from a level-set bound that requires (C7) (via W260 §3) to obtain.

### 4.4 Verdict on §4

**The W260 §6.4 "near-complete argument" for (C7) is internally circular.** It uses the level-set bound $|L_\alpha| \le (\log\log N)^{O(1)}$ as input, but that bound is **the very statement that the W260 pipeline is trying to prove** (it's W254 Lemma 3.2.1 conditional on (P)+(C7), and W260 §3 derives it from (C7)).

**(S1) is REFUTED.** The (C7) unconditional closure is **not established** by W246 §3 or W260 §6.4; the cited argument is circular.

---

## §5. W260 §3.10 (C7) ⇒ (P-corrected) verification

Assume for the sake of argument that (C7-quant) is taken as a **hypothesis**, not derived. Does W260 §3 then validly derive (P-corrected)?

### 5.1 The argument structure

W260 §3.10 decomposes:
$$
G(x) - k^3 = \sum_i \sum_{\xi \in \Sigma_i} \widehat f(\xi)^3 e_N(\xi x), \qquad \Sigma_i = L_{\alpha_i}\setminus L_{\alpha_{i+1}},
$$
with $\alpha_i = 2^i$, $D = \log_2 \sqrt{\log N}$.

Bounds:
- $|\sum_{\xi \in \Sigma_i}\widehat f(\xi)^3 e_N(\xi x)| \le |\Sigma_i|\alpha_{i+1}^3 k^{3/2}$ (trivial $L^\infty$ on each annulus).
- $|\Sigma_i| \le \alpha_i^{-2}(\log\log N)^{O(1)}$ (W260 claim from "Lemma 3.2.1 of W254 §3.2, refined by W260 §3.2 (C7)-iteration depth").
- Summing: $|G(x)-k^3| \le 8(\log\log N)^{O(1)} k^{3/2} \sum_i \alpha_i \le 16(\log\log N)^{O(1)}k^{3/2}\sqrt{\log N}$.
- Compare to (P-corrected) threshold $k^2(\log N)^C$: $k^{3/2}\sqrt{\log N}/k^2 = N^{-1/4}\sqrt{\log N}$, much less than $(\log N)^C$. **Pass.**

### 5.2 Sub-claim audit: the annular bound $|\Sigma_i| \le \alpha_i^{-2}(\log\log N)^{O(1)}$

This is the load-bearing claim. Two possible derivations:

#### 5.2.a Naive Plancherel
$\sum_\xi |\widehat f|^2 = Nk$. On $\Sigma_i$, $|\widehat f|^2 \ge \alpha_i^2 k$. So
$$
|\Sigma_i| \le \frac{\sum_{\xi \in \Sigma_i}|\widehat f|^2}{\alpha_i^2 k} \le \frac{Nk}{\alpha_i^2 k} = \frac{N}{\alpha_i^2}.
$$
This is **WAY larger** than $\alpha_i^{-2}(\log\log N)^{O(1)}$ — by a factor $N/(\log\log N)^{O(1)}$.

So naive Plancherel **gives a vacuous bound** at the $(\log\log N)^{O(1)}$ scale.

#### 5.2.b Sharper $L^4$ Plancherel (W250 Bourgain)

W250 (R70) gives via Bourgain $\Lambda(p)$: $\sup_\xi |\widehat f| \le C\sqrt k \sqrt{\log N}$, equivalently $L_{\sqrt{\log N}} = \varnothing$, i.e. $\Sigma_i = \varnothing$ for $\alpha_i \ge \sqrt{\log N}$. For $\alpha_i \le \sqrt{\log N}$, $L^4$ Plancherel ($\sum |\widehat f|^4 = NE_2(S) = N(k^2 - k)$) gives
$$
|\Sigma_i| \le \frac{NE_2(S)}{\alpha_i^4 k^2} \le \frac{N k^2}{\alpha_i^4 k^2} = \frac{N}{\alpha_i^4}.
$$
For $\alpha_i = \sqrt{\log N}$: $|\Sigma_i| \le N/(\log N)^2$. Still **way larger** than $(\log\log N)^{O(1)}/\alpha_i^2$.

#### 5.2.c What does W254 Lemma 3.2.1 say?

W254 §3.2 Lemma 3.2.1:
> *Assume (P) and (C7). Then for every $\alpha \in [1, \sqrt{\log N}]$, $|L_\alpha| \le (\log\log N)^{O(1)}\alpha^{-2}$.*

**W254's lemma assumes BOTH (P) AND (C7)**, not (C7) alone.

The proof sketch in W254 §3.2:
> *(P) controls the additive energy $E_3$ to corrected Cilleruelo–Vinuesa. (C7) prevents Bohr-cylinder concentrations. The Schoen–Shkredov chain then improves the naive level-set bound $\alpha^{-2}(\log N)^{O(1)}$ to $\alpha^{-2}(\log\log N)^{O(1)}$: each AP-Sanders multiplier saves a $\log$ factor, and (C7) closes off the recursion at depth $O(\log\log N)$.*

The proof requires (P) as input. W260 is trying to derive (P) from (C7) via this Lemma — but the Lemma requires (P) as one of its hypotheses.

**Verdict 5.2.c — circular.** W260 uses W254 Lemma 3.2.1 as a tool to derive (P-corrected), but Lemma 3.2.1 has (P) as a hypothesis. **W260 §3.2's annular bound is circularly grounded.**

### 5.3 W260 §3.2 own derivation

W260 §3.2 attempts to derive the level-set bound from (C7) alone, by claiming:

> *(C7) at level $\alpha_i$ says no length-3 AP lives in $\mathcal B_i$. The Schoen–Shkredov multiplier step requires a length-3 AP to advance; absence of AP means the iteration cannot deepen at this level unless $\mathcal B_i$ is broken into singletons. After $\log\log N$ steps, $\mathcal B_i$ shrinks (in cardinality) by the volume-preserving Plancherel: $|\mathcal B_i| \le |\mathcal B_0| \cdot 2^{-i}$. Starting from $|\mathcal B_0| \le (\log\log N)^{O(1)}/\alpha^2 \cdot N$ (level-set bound), at depth $i = 2\log\log N$, $|\mathcal B_i| \le 1$.*

**Two fatal flaws here:**

**Flaw 5.3.A — Starting point is the conclusion.** The line *"Starting from $|\mathcal B_0| \le (\log\log N)^{O(1)}/\alpha^2 \cdot N$ (level-set bound)"* uses **the conclusion as the starting point**. There is no derivation; it is assumed.

**Flaw 5.3.B — "Volume-preserving Plancherel"** is not a derivation. Plancherel does not halve the cardinality of a level-set per iteration step. The Schoen–Shkredov iteration *advances rank/radius*, not cardinality directly. Cardinality halving $|\mathcal B_i| \le |\mathcal B_0| \cdot 2^{-i}$ at each step is asserted without proof; the genuine Schoen–Shkredov 2016 statement is **about Bohr-rank/radius**, not directly about $|L_\alpha|$.

**Flaw 5.3.C — confused object switch.** The $\mathcal B_i$ at iteration step $i$ is a *Bohr set* in $\mathbb Z/N$ — not the *level set* $L_{\alpha_i}$. W260 §3.2 conflates these throughout. The Bohr sets shrink in rank/radius as Schoen–Shkredov iterates; the level sets shrink as $\alpha$ doubles. These are different shrinkages with different mechanisms.

### 5.4 Net 5.2 + 5.3 verdict

The W260 §3.2 derivation of $|\Sigma_i| \le \alpha_i^{-2}(\log\log N)^{O(1)}$ from (C7) is **not a derivation**. Either:
- It uses the conclusion as input (Flaw 5.3.A);
- Or it relies on W254 Lemma 3.2.1, which has (P) as an additional hypothesis (Verdict 5.2.c);
- Or it conflates Bohr sets with level sets and asserts a Plancherel-cardinality halving without proof (Flaws 5.3.B, 5.3.C).

In all three readings, **(S2) fails: (C7) ⇒ (P-corrected) is not established**.

### 5.5 An honest re-reading: what (C7) alone *can* give

Without circular use, (C7) alone (as a hypothesis on Sidon $S$, assuming it has a sensible (C7-quant) form) gives only:
- *No length-3 AP exists in $\mathcal B(\xi_0;\Lambda,\rho) \cap L_\alpha$ for $\alpha \ge (\log\log N)^{O(1)}$ and rank/radius in polynomial-Sanders range.*

This is an **AP-freeness statement on a Bohr-restricted level-set**. To convert it to a *level-set cardinality bound* requires either:
- A **density-increment iteration** (Schoen–Shkredov), which moves through rank/radius — but the iteration depth and saved factors depend on additional inputs (specifically the Sidon $E_3$ identity AND the cubic phase rigidity (P)). This is precisely the W254 Lemma 3.2.1 setup, which requires (P).
- A **direct Behrend-type bound**, which gives $|L_\alpha \cap \mathcal B| \le |\mathcal B| \cdot 2^{-O(\sqrt{\log |\mathcal B|})}$ from AP-freeness — but this is not $\alpha^{-2}(\log\log N)^{O(1)}$; it's a Behrend-density saving, much weaker.

Neither route gives the desired level-set bound from (C7) alone. **(S2) confirmed failed.**

---

## §6. (P-corrected) form: an additional defect

### 6.1 The (P) form mismatch

W260 §3.7–§3.8 admits that the *original W251 (P)* is **incorrectly stated**: the bound $\sup_x |\sum_\xi \widehat f^3 e_N(\xi x)| \le k^2$ is violated by the trivial $\widehat f(0)^3 = k^3$ contribution. W260 then "corrects" to (P-corrected):
$$
\sup_x \big|\sum_{\xi \ne 0}\widehat f(\xi)^3 e_N(\xi x)\big| \le k^2(\log N)^C.
$$

This is the *de-meaned* form. W260 §3.9 verifies it is consistent with Cilleruelo–Vinuesa.

**Audit observation.** W251 (R71) Theorem W251 / W248 statements use the **uncorrected** (P) form. If W251's (P) and W260's (P-corrected) are different statements, then W260-B (Theorem) is **not** what W254-B uses as hypothesis. W254-B uses the W248 (P), which W260 calls "uncorrected (P)".

W260 §0 acknowledges:
> *The corrected (P). W251 §1.2's original statement of (P) was incorrect ... The correct statement removes the $\xi = 0$ term ... This is the form W254-B uses (W254 §3.2: $\widehat{1_{2S-2S}}$ is the de-meaned form). Verified.*

I am unable to verify this without checking W251 directly, but the W254-B Theorem statement W254 §0 reads:
> *(P) cubic phase rigidity (W248): $\sup_\xi |\widehat{1_{2S-2S}}(\xi)| \le k^2 (\log N)^{-1}$ in the cold-cone class.*

This uses $\widehat{1_{2S-2S}}$, not $\sum_{\xi \ne 0}\widehat f(\xi)^3 e_N(\xi x)$. Are these the same?

**$1_{2S-2S}$** is the indicator of the difference set $2S - 2S = (S+S) - (S+S)$. Its Fourier transform is $\widehat{1_{2S-2S}}(\xi) = \sum_{x \in 2S-2S} e_N(-x\xi)$. By the convolution identity, $1_{2S-2S}$ is related to $|\widehat{1_S}|^4$ via:
$$
\widehat{(1_S \star 1_S \star \tilde 1_S \star \tilde 1_S)}(\xi) = |\widehat{1_S}(\xi)|^4
$$
where $\star$ is convolution and $\tilde f(x) = f(-x)$. So $1_S * 1_S * \tilde 1_S * \tilde 1_S$ has Fourier transform $|\widehat{1_S}|^4$. This is the **autocorrelation of $1_S * 1_S$**, not the indicator of $2S - 2S$.

The relationship to $1_{2S-2S}$ is more delicate: $2S - 2S$ is the support of $r_{2S - 2S}(x) = (1_S * 1_S * \tilde 1_S * \tilde 1_S)(x)$, but $1_{2S-2S}$ is the *indicator* of the support, not the autocorrelation function.

**$\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)$**, by contrast, equals $N r_{3S}(x)$ (cubic representation), a different object.

The two statements **may not be equivalent**. Specifically:
- W260 (P-corrected): bounds $\sup_x|\sum_{\xi \ne 0}\widehat f(\xi)^3 e_N(\xi x)| = N\sup_x |r_{3S}(x) - k^3/N|$ (deviation of cubic-count from mean).
- W254 (P): bounds $\sup_\xi |\widehat{1_{2S-2S}}(\xi)|$ (a Fourier transform of an *indicator*, not a *representation*).

These are different normalisations. Without a careful unification, W260-B might not even be the same theorem as W254-B's hypothesis.

### 6.2 Verdict on §6

There is a **possible normalisation mismatch** between W260's (P-corrected) and W254's (P). W260 §0 caveat 1 asserts they are the same (*"W254-B uses (W254 §3.2: $\widehat{1_{2S-2S}}$ is the de-meaned form). Verified."*) but does not give the verification.

Two outcomes:
- **If equivalent**: W260-B passes if its derivation passes. But we already saw (§4, §5) that the derivation does **not** pass.
- **If not equivalent**: W260-B does not feed into W254-B; the pipeline breaks at the W260-B → W254-B junction.

In either case, the pipeline does not close unconditionally.

---

## §7. Pipeline chain audit (S3): assuming (P-corrected) holds

For completeness, suppose (S1) and (S2) had succeeded and (P-corrected) held unconditionally. Does (S3) — the chain from (P-corrected) to "first 1944+ improvement" — go through?

### 7.1 (P-corrected) ⇒ (B.1$_{\log\log}$) via W254-B

W254-B (R71) Theorem:
> *Under (P)+(C7) [+(W237-D)], $\sup_\xi |\widehat{1_S}(\xi)| \le C\sqrt k(\log\log N)^{O(1)}$.*

This is conditional on **both** (P) and (C7). If W260 only delivers (P-corrected) [conditionally on (C7)], we still need (C7) as a *separate* unconditional input. But (C7) unconditional is exactly (S1), which failed.

So **even if W260-B were valid, the chain fails at W254-B**: we'd have "$\text{(C7)} \Rightarrow \text{(P)+(C7)} \Rightarrow \text{(B.1$_{\log\log}$)}$", which is a tautology in the antecedent — *given (C7)*, the conditional theorem gives (B.1$_{\log\log}$). But (C7) unconditional is precisely what fails.

### 7.2 (B.1$_{\log\log}$) ⇒ $\mathcal C^* = \varnothing$ via W252-X

W252-X (R70) reduction:
> *(B.1$_{\log\log}$) holds for all Sidon $S$ ⟺ $\mathcal C^* = \varnothing$.*

This is **one of three equivalent forms** in W252-X. Verified in W252 (R70). Pipeline-internal step.

### 7.3 $\mathcal C^* = \varnothing$ ⇒ universal Flat-3 via W248 §6.3

W248 Theorem W248-B:
> *$(B.1)\land(P)$ ⇒ $\mathcal C^* = \varnothing$ (operationally equivalent).*

W248 §6.3 carries the converse direction: $\mathcal C^* = \varnothing$ ⇒ universal Flat-3 [for the (B.1)+(P) hypothesis pair to hold universally]. **This is conditional on (B.1)+(P) being universal**.

### 7.4 Verdict on §7

Assuming (S1)+(S2) were valid, (S3) would pass — the W252-X and W248 §6.3 chains are internally sound (verified in prior rounds W252 and W248).

But (S1) and (S2) **both fail** independently. Without (S1) (unconditional (C7)), the entire pipeline is conditional on (C7); and (C7) reduces to $\mathcal C^* = \varnothing$ via W246-O or the analogous structural conjecture.

So **even with (S3) granted, W260-C reduces to: $\mathcal C^*$ extinction is open**. This is *the same status as W252-X / W246-O entering R72*.

**The W260 program has not advanced the status of $\mathcal C^*$ extinction.**

---

## §8. Verdict: REFUTED — what remains and what is salvageable

### 8.1 Final verdict on Theorem W260-C

**W260-C is REFUTED as an unconditional theorem**, on three independent grounds:

- **(R1)** Sub-claim (S1) — "(C7) unconditional closure" — is **not established** by the cited W246 §3 / W244 / W226-C. The cited closures are about *Sanders-tool vacuity* (a negative statement); they do not imply (C7-thm) (a positive structural statement). The W260 §6.4 sketch is **circular** (uses level-set bound it tries to prove).

- **(R2)** Sub-claim (S2) — "(C7) ⇒ (P-corrected)" — is **not established** by W260 §3. The annular level-set bound $|\Sigma_i|\le\alpha_i^{-2}(\log\log N)^{O(1)}$ either (a) uses W254 Lemma 3.2.1 which itself requires (P), or (b) is asserted as a Plancherel-cardinality halving that is not actually a theorem.

- **(R3)** Normalisation mismatch between W260's (P-corrected) and W254's (P) is plausible but unverified; even if verified, (R1)+(R2) suffice to refute.

### 8.2 What W260 actually achieved

Stripping away the unconditional claim, what W260 **legitimately** delivers:

- **Theorem W260-A** (negative: (P) ⇏ (C7)). The forward direction is refuted at intermediate amplitude levels $\alpha \in [(\log\log N)^{O(1)}, N^{1/12}]$. **This is a sound observation** and a genuine refutation of one direction of the W254 §7.3 speculation.

- **Theorem W260-D** (refutation of full equivalence). Combines W260-A with the absence of full reverse. **Also sound**.

- **A correct identification** that W251's (P) was misnormalised, with the corrected (P-corrected) form (W260 §3.7–§3.9). **This is a useful clarification.**

- **The Schoen–Shkredov annular-decomposition framework** (W260 §3.10): a *correct combinatorial sound architecture* assuming the annular level-set bounds hold. **This is reusable scaffolding**, but only useful once (P) or (B.1$_{\log\log}$) is established by other means.

### 8.3 Classification with prior audit corrections

| Round | Claim | Audit | Outcome |
|---|---|---|---|
| W203 | Master Theorem unconditional 1969+ | W206 | REFUTED (sound setup + unsubstantiated final step) |
| W225-C | CRT-rescale 1969+ unconditional | W228 | REFUTED (rescaling exponent error) |
| W231-Main' | Rate 1969+ unconditional | W236 | REFUTED (rate-power mismatch) |
| **W260-C** | **1944+ unconditional for all Sidon** | **W262 (this)** | **REFUTED ((C7) closure missing + circular derivation)** |

**This is the 17th audit correction** in the W203–W260 line (counting all prior W2XX audits including more minor ones).

The pattern matches precisely: each "first unconditional 1969+/1944+ improvement for ALL Sidon" claim has had a sound mathematical core surrounded by a final unsubstantiated step. The W260 final step is *especially* clever (it conflates Sanders-vacuity with (C7-thm), then circularly uses the conclusion as input) and required two complementary readings (W226-C / W244 in one direction, W254 Lemma 3.2.1 in the other) to detect.

---

## §9. Where the gap precisely lies — repair recommendations

### 9.1 The minimum required to upgrade W260-C from REFUTED to GAP/VERIFIED

W260-C requires **either**:

- **(R-A) Direct proof of (C7-thm)** — a positive, unconditional structural theorem on Sidon level-sets: *no length-3 AP exists in $\mathcal B(\xi_0;\Lambda,\rho) \cap L_\alpha$ for $\alpha \ge (\log\log N)^{O(1)}$*. This is **strictly stronger** than W226-C / W244, and **distinct from** $\mathcal C^*$ extinction (W246-O). I do not see how to obtain it from current Sidon machinery; it would require novel structural input.

- **(R-B) Direct proof of (P-corrected)** without going through (C7) — i.e., W251-type Gauss-sum cancellation methods, or a new approach. This is the original W251 R71 line; it remains an open problem.

- **(R-C) Direct proof of $\mathcal C^*$ extinction (W246-O)** — by either combinatorial enumeration, structural classification of Sidon, or quantitative entropy methods. W252 surveyed this and identified W250 Bourgain $\Lambda(p)$ + log-iterated Salem as the candidate route (conditional on (P)).

All three routes are **open** as of R72 (W260) and remain **open** post-W260. W260 has not advanced any of them.

### 9.2 Recommended R73+ direction

Drop the W260 §3.2 circular derivation. **Restate W260-B as conditional**:

> **Theorem W260-B-conditional.** *Under (C7-quant) PLUS the W254 Lemma 3.2.1 level-set bound (which itself requires (P)+(C7)), the annular decomposition argument gives (P-corrected) consistent with (P) up to log factors.*

This is **not** a new theorem; it's a re-derivation within the (P)+(C7) world. It demonstrates the sound combinatorial scaffolding without claiming unconditionality.

The R73 priority then becomes:
- **(a) Resolve $\mathcal C^* = \varnothing$ directly** via W250 Bourgain $\Lambda(p)$ refinement (the W252-X route), or
- **(b) Resolve (P-corrected) directly** via W251 Gauss-sum approach, or
- **(c) Resolve (C7-thm) directly** via novel structural Sidon Fourier theorem.

These are the three open problems, and they remain co-equal in difficulty.

### 9.3 What can be reused

- W260 §2.5–§2.6 partial (P) ⇒ (C7) at high amplitudes ($\alpha \ge N^{1/12}$) **is sound**. This is a genuine partial result with no circularity. It says: cubic-phase rigidity does control high-amplitude AP-coincidences. Reusable in W248 §5 / W254 §3.
- W260 §3.7–§3.9 (P-corrected) form clarification **is sound**. The de-meaned (P) is what the pipeline actually needs.
- W260 §3.10 annular decomposition **is a sound architecture** — *given* level-set bounds. Reusable in any future (B.1$_{\log\log}$) approach.
- W260 §6.3 Singer / Bose-Chowla verification **is sound** for those classes (with caveat that "(C7) holds vacuously" really means the level-set is too large for (C7-thm) to apply).

### 9.4 Counterexample: Singer refutes (C7-thm) strict form

Singer $\mathcal S_q \subset \mathbb Z/(q^2+q+1)$ has $|\widehat{1_{\mathcal S_q}}(\xi)| \asymp \sqrt q$ for $\xi \ne 0$. So $L_1$ (level $\alpha = 1$) equals **$\widehat{\mathbb Z/N} \setminus \{0\}$** = almost the entire dual group.

Take any polynomial-Bohr $\mathcal B(\xi_0; \Lambda, \rho)$ with $|\Lambda| = (\log K)^{O(1)}$, $\rho \ge K^{-O(\log K)}$, so $|\mathcal B| \ge N^{1 - o(1)}$.

By Behrend / Roth: any subset of $\widehat{\mathbb Z/N}$ of density $\ge N^{-o(1)}$ contains a length-3 AP. So $\mathcal B \cap L_1 = \mathcal B$ contains length-3 APs.

**(C7-thm) at level $\alpha = 1$ is FALSE on Singer.**

The salvage: (C7) operationally applies at level $\alpha \ge (\log\log N)^{O(1)}$, not $\alpha = 1$. For Singer, the level set $L_\alpha$ at $\alpha \ge (\log\log N)^{O(1)}$ is **empty** ($\sup|\widehat{1_S}| = \sqrt k$, so $L_{(\log\log N)^{0.51}} = \varnothing$ for large $N$). So (C7) holds **vacuously** on Singer (no $L_\alpha$ to speak of).

This salvages (C7) on Singer **only** in the sense that the level-set itself is empty. But this means W260 §3 cannot extract structure from (C7) on Singer either — Singer satisfies W260's pipeline by a *different mechanism* (the level-set is empty, the pipeline trivially passes). The Sidon classes where (C7) is *content-bearing* (level set non-empty) are exactly the **cold-residue candidates**, which are *exactly* the class W260 is trying to address — and these classes are *not* known to satisfy (C7-thm) unconditionally.

The circularity reasserts itself.

---

## §10. Implications for paper W257 and program status

### 10.1 Paper status

W257 (R72 consolidation) presumably uses W260-C as its main "unconditional 1944+ improvement" theorem. With W260-C refuted:

- **The main rate result must remain conditional** on (P), on (C7-thm), or on $\mathcal C^*$ extinction. These are equivalent in the operational sense (W248-B / W252-X).
- The paper should adopt the W254-B framing: *"Conditional on (P)+(C7), the first sub-Lindström 1944+ improvement holds."* This is the **honest** state of the program.

### 10.2 What's salvageable for the paper

Several genuinely strong **conditional** theorems remain:

| Theorem | Status | Conditional on |
|---|---|---|
| W250 (Bourgain $\Lambda(p)$ Salem $\sqrt{\log N}$) | Unconditional | — |
| W254-B (log-iterated Salem) | Conditional | (P)+(C7) |
| W260-A (partial (P)⇒(C7) at high amplitude) | Unconditional | — |
| W260-D (refutation of (P)⇔(C7)) | Unconditional | — |
| W252-X (cold-residue extinction ⟺ log-iterated Salem) | Unconditional | — |
| W248-B ((B.1)+(P) ⟺ $\mathcal C^* = \varnothing$) | Unconditional | — |

The strongest **honest** headline is:

> **W250 (R70) unconditional**: Salem rate $\sqrt{\log N}$ for every Sidon. This is a genuine R70 result with no caveats.

> **W254-B / W260-B-conditional (R71-R72)**: Log-iterated Salem $(\log\log N)^{O(1)}$ conditional on (P)+(C7) — i.e., conditional on $\mathcal C^*$ extinction. This is a reduction of the Erdős–Sidon conjecture's first improvement to a **single arithmetic question**.

> **W260-A + W260-D (R72)**: (P) and (C7) are **NOT** equivalent universally; the W254 §7.3 speculation is refuted in the (⇒) direction.

These are real, honest contributions. The "first unconditional 1944+ improvement for ALL Sidon since 1944" is **NOT** among them.

### 10.3 Program status post-W262 audit

The Erdős–Sidon program stands precisely where W254 (R71) left it:

- **Open**: (P) cubic phase rigidity for cold-residue class (W251 line).
- **Open**: $\mathcal C^* = \varnothing$ (W246-O, equivalent to (P) modulo Bourgain).
- **Open**: log-iterated Salem (B.1$_{\log\log}$) unconditional (W252-X equivalent to $\mathcal C^* = \varnothing$).

W260 has **not advanced** these problems. It has provided useful clarifications (the (P-corrected) form, the partial refutation of (P) ⇒ (C7)) and a reusable combinatorial scaffold (W260 §3.10 annular decomposition), but the headline claim is refuted.

### 10.4 R73 priorities

1. **Audit the W255 / W256 papers** for the same circular-Sanders pattern. If they assert similar unconditional closures via "W246 §3 / W244 closure of (C7)", they share W260's defect.
2. **Strengthen W254-B's quantitative constants** — current $(\log\log N)^{O(1)}$ should be sharpenable to $(\log\log N)^{1/2}$ matching Singer.
3. **Direct attack on $\mathcal C^* = \varnothing$** via W250 Bourgain $\Lambda(p)$ refinement on the cold class — this is the W252 main suggestion.
4. **Drop circular Sanders attacks**. The polynomial-Bogolyubov axis is W244-closed as engine-fundamental vacuous. Future attempts to revive Sanders-style closure for cold residue should be treated as suspect.

### 10.5 Pattern alarm for future rounds

The W203 / W225-C / W231-Main' / W260-C pattern is **stable**: a sound mathematical core (combinatorial setup, partial implications, structural observations) plus a load-bearing unsubstantiated step that asserts an unconditional closure. The unsubstantiated step is typically a *re-labelling* of a known *negative* result (Sanders vacuity, R64 wall) as a *positive* structural input.

**Recommendation for R73+**: explicit "no-Sanders" rule — any claim that a closure follows from "Sanders vacuity" or "W226-C" or "W244" should be flagged immediately as suspect, since these references are all **negative** (tool-failure) results that **cannot** drive **positive** structural conclusions about Sidon Fourier level-sets.

---

## §11. Verdict line

**Status:** REFUTED.

**Specific refutation:** Theorem W260-C requires the unconditional closure of (C7) — i.e., the existence of an unconditional theorem "no length-3 AP in any polynomial-Bohr neighbourhood of any high-level Sidon Fourier coefficient". W260 attributes this to **W246 §3 / W244**; but:
- W246 §3 contains **no such theorem** (the closest is the OPEN Conjecture W246-O).
- W244 closes the Sanders-Bogolyubov axis as **vacuous** (a negative result, opposite in logical type).
- W226-C proves Sanders+BGK joint extraction is **vacuous at Sidon density** (again negative).

W260's own §6.4 "near-complete argument" for (C7) is **circular**, deriving (C7) from the level-set bound $|L_\alpha| \le (\log\log N)^{O(1)}$ which W260 §3 derives from (C7).

W260 §3.2's derivation of $|\Sigma_i| \le \alpha_i^{-2}(\log\log N)^{O(1)}$ from (C7) alone is **not a derivation**; it either (a) uses W254 Lemma 3.2.1 (which requires (P) as a separate hypothesis), or (b) confuses Bohr-set Schoen-Shkredov iteration with level-set cardinality halving, or (c) tacitly assumes the conclusion.

**No unconditional 1944+ improvement is established.** Paper W257 should retain the W254-B framing: *conditional* on (P) / (C7) / $\mathcal C^*$ extinction.

The genuine unconditional headline remains **W250 (Salem rate $\sqrt{\log N}$ for all Sidon, R70)**.

---

## §12. Appendix: dispositive textual evidence

For maximum auditability, the following direct quotes from the cited sources support the verdict.

### 12.1 W246 §0.5 "Honest verdict" (lines 59–64)

> *Outcome: partial / sub-class closure.
> What was hoped: $\mathcal C^*$ empty $\Rightarrow$ unconditional sub-Lindström for general Sidon.
> What was achieved: $\mathcal C^*$ as constructed in W243 §6.2 cannot realise spikes $\rho \ge (\log N)^C$ purely from AP-rigidity. The Bose-Chowla base must supply the spike, and that contradicts known Bose-Chowla bounds for the Fourier supremum (Cilleruelo-Vinuesa 2008; Schoen-Shkredov 2016).
> Where it falls short: the "moderate spike from $\rho \in [\exp(c\sqrt{\log N}), (\log N)^C]$" is not excluded by this argument; it requires a separate (possibly novel) treatment of small-perturbation Bose-Chowla. We flag this as Conjecture W246-O.*

### 12.2 W246 §3.5 (lines 324–333)

> *What this does and does not prove:
> It proves: the specific construction in W243 §6.2 sketch cannot exhibit the cold-residue profile in the moderate-spike regime.
> **It does not prove**: that no Sidon set realises $\mathcal C^*_{\mathrm{prof}}$. There could be other constructions (not based on Bose-Chowla perturbation) that achieve the profile.
> Conjecture W246-O. No Sidon set realises $\mathcal C^*_{\mathrm{prof}}$.*

### 12.3 W246 §8.6 (line 614)

> *W246 does not deliver unconditional sub-Lindström for general Sidon.*

### 12.4 W226 §11 honest verdict (lines 985–989)

> *The first unconditional sub-Lindström for all Sidon since 1969 **remains open**, but the residual class is now sharply isolated, characterised by Theorem W226-B, and provably out of reach of Sanders+BGK alone by Theorem W226-C.*

### 12.5 W244 §6.6 "Verdict W244-C confirmed" (line 1086–1094)

> *The Sidon density wall is engine-fundamental for Bogolyubov-Ruzsa lemmas built on Croot–Sisask almost-periodicity, which covers all known unconditional refinements. The wall is robust against polynomial / quasi-polynomial / sub-polynomial Bogolyubov refinements, and only structural (non-Croot-Sisask) approaches could break it.*

### 12.6 W254 Theorem W254-B (§4.5, lines 467–477)

> ***Theorem W254-B (conditional log-iterated Salem).** Let $S \subset \mathbb Z/N$ be Sidon of size $k = \sqrt N + O(N^{1/4})$. **Suppose**: (P) cubic phase rigidity ... (C7) Sanders Bohr-vacuity ... (W237-D) Sidon $U^3$ at identity value ... Then $\sup_{\xi \ne 0}|\widehat{1_S}(\xi)| \le C\sqrt k(\log\log N)^{O(1)}$.*

W254-B is **explicitly conditional on (P) AND (C7)**, both as hypotheses.

### 12.7 W260 §3.2 own admission (line 540)

> *For the iteration to reach depth $\log\log N$, the cumulative radius must satisfy $\prod \rho_i \ge N^{-1/2}$, i.e. the Bohr set at depth $d$ has density $\ge N^{-1/2}$ — the Sidon density floor.
> Sanders 2018 BSG gives rank $\le (\log K)^4 = O((\log\log N)^4)$ and radius $\ge K^{-O(\log K)}$. With the Sidon density floor $N^{-1/2}$, the iteration survives depth $\log\log N$ if and only if (C7) is the precise statement of "no AP-Bohr at this density". This is exactly W244 closure (W246 §3). So (C7) — properly interpreted — does support the iteration. The (⇐) theorem holds unconditionally.*

The line "This is exactly W244 closure (W246 §3)" is **the precise place of the W260 error**: W244 is the *closure-by-vacuity* of Sanders, NOT a positive (C7) statement. W260 conflates the two.

---

**Date.** 2026-05-18.
**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

**Status.** Raw audit (W262 R73). Verdict: REFUTED. Pattern: matches W203 / W225-C / W231-Main' "first unconditional 1944+/1969+ improvement" failure mode. Recommend W257 paper retain W254-B conditional framing; do not advance W260-C as unconditional. R73 program priorities: (a) audit W255/W256 for same circular-Sanders pattern; (b) direct attack on $\mathcal C^*$ extinction; (c) honest unconditional headline remains W250 Salem $\sqrt{\log N}$ for all Sidon.

—— END W262 audit ——
