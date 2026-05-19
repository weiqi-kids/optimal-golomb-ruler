# Phase 2 Novelty Audit — Paper L (R32 ⭐⭐ pair: W099 Kolmogorov + W100 Krawtchouk)

**Auditor**: CΛ / Lightman Chang (Phase 2 Novelty Auditor)
**Date**: 2026-05-19
**Mandate**: Audit the two R32 ⭐⭐ candidate papers (Kolmogorov–surplus bound, Krawtchouk LP-stability) for (a) survival under later audit rounds R33–R94, (b) genuine novelty against external literature, (c) whether they merit one combined paper or two separate papers — or neither.
**Prior**: 9/9 R32 ⭐⭐ markings have been downgraded; this is the 10th and 11th audit of that vintage. Probability prior given by client: 40% L1 downgraded, 40% L2 partially folklore, 30% at least one survives.

---

## §0. Executive verdict (state up front)

Both R32 ⭐⭐ candidates have been **explicitly retracted by the internal audit campaign before this Phase 2 audit even began**. The retraction is documented in `proof.md` §35o (Round 39) and `decisions.md` Phase 17, attributed to sub-agents **W126** (audited W099) and **W127** (audited W100). Both retractions were repeated and reinforced in §35p (W130 finds the same generic-to-pointwise pattern in W106), Round 41 audit closure, and the R57 audit chain summary ("11 corrections": W122, W126, W127, W130, W134, W137, W187, W188, W189, W190-B, W203).

The campaign's own current best-honest unconditional state, as of R94 (decisions.md Phase 44):

> $|S_N| \le \sqrt N + N^{1/4} + 1$ (Lindström 1969, classical) — **no rigorous unconditional improvement** in 94 rounds.

**Verdict per paper**:

- **Paper L1 (W099 Kolmogorov)**: **NOT PUBLISHABLE as stated**. The headline theorem (Thm 35h.3) is provably broken (Lemma 2.2 counting off by factor $k$; "for every" upgrade circular). What survives is the $\Delta = 0$ generic-typicality statement, which is a **textbook Li–Vitányi counting argument** and not novel.
- **Paper L2 (W100 Krawtchouk)**: **NOT PUBLISHABLE as stated**. The bound survives qualitatively but is **quantitatively vacuous** ($-cN^{-9/4}/\log N$ correction to Lindström, i.e., the "improvement" is roughly $N^{-9/4}$ smaller than the bound itself). The mechanism conflates Galois-Carlitz determinant with combinatorial Krawtchouk determinant.
- **Combine into one paper?**: **No**. The salvageable cores are too thin to merit publication separately, and combined they would be a "lessons learned" methodology note (which the campaign already encodes as W340 / Theorem 35p.1 systematic-bias finding).

Both retractions were known to the campaign **before** this audit; the STATUS-REPORT lines 7489 and 7492 ("FIRST unconditional theorem … connecting algorithmic info to Sidon surplus" and "SECOND unconditional R32 theorem") are stale R32 self-marketing that has not been pruned from the document.

---

## §1. Has W099 been downgraded by later rounds? — YES, explicitly, in R39 (W126)

### 1.1 Document trail

The downgrade is on the record in three independent locations:

**Location A — `proof.md` §35o.1 (R39, lines 5060–5083), titled "W126 — W99 Theorem 4.3 FLAWED ⚠️⚠️ (R32 first unconditional downgrade)"**:

> Two independent gaps in W99 proof (W126):
>
> **Gap I — Lemma 2.2 counting INVALID**:
> - W99 claimed forbidden-augmentation count $\le 3k^2/2$ for Sidon $S$ of size $k$
> - Actually $O(k^3)$: $a = s' + s'' - s$ gives $k \cdot \binom{k+1}{2}$ triples (one per choice of $s$, not just one per pair)
> - At $k = \sqrt N$: $O(N^{3/2}) \gg N$, **Lemma 2.2 vacuous in Lindström regime**
>
> **Gap II — "For every" upgrade unjustified**:
> - W99 uses uncomputable peeling rule (depends on $K(\cdot)$ values), so $S \mapsto S_0$ non-computable
> - Subset specifier cost $O(\Delta \log k^*) = \Theta(\Delta \log N)$ — **same order** as bound being extracted
> - W99 silently absorbs into "$O(\log)$" — wrong by factor $\Delta$
> - Argument circular: gain claimed in P5 borrowed from quantity P5 owes
>
> What survives:
> - W99 Theorem 4.1 at $\Delta = 0$: generic $K(S \mid N) \ge \tfrac12\sqrt N \log N$ for typical $\sqrt N$-Sidon (rigorous)
> - Lemma 3.1, 3.2 standard Li-Vitányi (rigorous)
>
> What does NOT survive:
> - Theorem 4.2 ("for every" surplus extraction)
> - Theorem 4.3 (R32 "first unconditional theorem")
> - All Corollaries 5.1-5.6 (rely on pointwise 4.3)
> - **Cor 5.2 (Erdős for algebraic) — mechanism flawed**; conclusion may hold via direct explicit analysis but **not via W99 Kolmogorov machinery**

**Location B — `decisions.md` Phase 17 (R39 honesty checkpoint, lines 627–652)**:

> MAJOR DOWNGRADES:
> - **W126 ⚠️⚠️**: W99 Theorem 4.3 FLAWED. Two gaps: Lemma 2.2 counting invalid (O(k^3) not O(k^2)), "for every" upgrade circular. R32 "first unconditional theorem" status REMOVED. Cor 5.2 (Erdős for algebraic) — mechanism flawed; conclusion may hold via direct analysis but NOT W99 Kolmogorov.

**Location C — `TIMELINE.md` lines 511, 526**:

> - W99 Theorem 4.3 → Generic at $\Delta = 0$ only (W126)
> - **W126 ⚠️⚠️**: W99 Theorem 4.3 (R32 first unconditional) FLAWED — two independent gaps (Lemma 2.2 counting invalid, "for every" upgrade circular). Only generic at $\Delta = 0$ survives. R32 "Erdős for algebraic" via Kolmogorov mechanism: NOT rigorous.

### 1.2 The R32 ⭐⭐ marking is stale

STATUS-REPORT.md line 7489 still labels W099 with "FIRST unconditional theorem in 32 rounds connecting algorithmic info to Sidon surplus". This **predates W126** and has not been pruned. The campaign's own §35p.1 (W130) explicitly identifies W099 as one of three R32–R34 results that "**systematically inflated generic/average bounds to pointwise / "for every" claims**". The ⭐⭐ marking should be regarded as historical, not a current endorsement.

### 1.3 Further downstream sealings of the Kolmogorov branch

Beyond W126, the algorithmic / Kolmogorov branch has been sealed at higher scope:

- **W197 (R56, resource-bounded Kolmogorov)**: conditional reformulation.
- **W340' (R93)**, decisions.md Decision 43.2: Theorem W344 (Kolmogorov–Turnpike Equivalence) establishes that **resource-bounded Kolmogorov $K^t(S\mid N)$ factors through the autocorrelation $r_{S-S}$ up to $O(\log\log N)$ bits**, i.e., $K^t$ is a shift-invariant Fourier-ring invariant up to that slack. This is **Sealing #41** in the W340 hierarchy.
- decisions.md line 1636: "if Conjecture B fails, $K^t$ escapes and becomes Iron Triangle Vertex #14". So even conditionally, the algorithmic corridor is sealed unless Bloom–Sisask Conjecture B is false.

The campaign's view, with R93 hindsight: the **only** way for any Kolmogorov-style invariant to beat Lindström is to escape the Fourier ring (Vertex #12 order-sensitive) or to overturn Bloom–Sisask Conjecture B (Vertex #14). The W099 mechanism is in neither escape class.

### 1.4 R39 verdict, transcribed verbatim

`proof.md` §35o.5 (lines 5146–5156):

| Claim | R32 | After R39 audits |
|-------|-----|------------------|
| W99 Theorem 4.3 (Kolmogorov surplus bound) | UNCONDITIONAL | **Generic at $\Delta=0$ only** |
| W99 Cor 5.2 (Erdős for algebraic) | "First rigorous proof for class" | **Mechanism flawed**; conclusion possibly via direct analysis |
| W100 Conjecture 31.A (cyclic Welch LP-stability) | UNCONDITIONAL | **Qualitatively survives, quantitatively vacuous** |
| W100 Cor 5.1 (sub-Lindström for non-integrality) | $-N^{-3/4}/\log N$ | $-N^{-9/4}/\log N$ (negligible) |

**Status**: W099 downgraded. Confidence: ~100% (downgrade is documented in the same proof file).

---

## §2. Has W100 been downgraded by later rounds? — YES, in R39 (W127), and the branch is sealed at W94/W100/W102/W116

### 2.1 Direct downgrade

**`proof.md` §35o.2 (R39, lines 5085–5108), titled "W127 — W100 Conjecture 31.A partially flawed ⚠️ (R32 second unconditional downgrade)"**:

> W127 audit verdict: W100 partially survives.
>
> **Rigorous**:
> - Identity 3.1 (variance form of Welch defect): trace identity solid
> - §2.4 translation: sketched, reconstructible via MacWilliams
> - Lemma 3.2 injectivity
>
> **INCORRECT**:
> - **Lemma 3.2 singular value bound** via "Carlitz $q$-Vandermonde": structurally wrong
> - **§4.1 Carlitz sharpening**: conflates Galois-theoretic Carlitz determinant ($\det[\alpha^{jq^i}]$ with $q^{m(m-1)/2}$ formula) with combinatorial integer Krawtchouk determinant (no such formula)
> - §4.2 coset concentration: typicality vs worst-case error; W102 R33 explicitly constructed anomalous configurations spread over $\Theta(k/\log k)$ cosets
>
> Salvaged bound: $\mu^2 - \mu_W^2 \ge \epsilon_0^2 / (Ck^4 \log k)$ — degraded by factor $k^2 \log k$ from W100's claimed sharpened bound.
>
> Downstream Cor 5.1 degradation:
>
> | Claim | R37 | After W127 R39 audit |
> |-------|-----|----------------------|
> | Sub-Lindström general | $-cN^{-3/4}/\log N$ | $-cN^{-9/4}/\log N$ |
> | Sub-Lindström on $\eta \ge 1/2$ | (W102) | $-cN^{-7/4}/\log N$ |
>
> Qualitative claim survives, quantitatively vacuous — exponent $-9/4$ absurdly tiny vs Lindström's $+1/4$ scale.

The arithmetic of vacuity: Lindström is $\sqrt N + N^{1/4} + 1$. R37 W100 was claiming a $-cN^{-3/4}/\log N$ correction; W127 audit gives $-cN^{-9/4}/\log N$. For $N = 10^9$, the W100 "improvement" is roughly $10^{-20}$ smaller than the floor function rounding error in Lindström itself. This is a "true theorem" only in the trivial sense that subtracting an infinitesimal positive quantity from an upper bound gives a smaller upper bound — but the result rounds to zero in any concrete instance.

### 2.2 Pre-W127 internal warning

`decisions.md` line 623 (R38, W122 audit closure) already flagged:

> Critical lesson: Sub-agent claims need careful peer review. W119 §5.3 sketch passed initial R37 review but W122 audit found gap. **Need similar audits for W99 anchor, W100 Krawtchouk coercivity, W106 Vereshchagin-Vitányi application**.

So W127's findings on W100 were *predicted* before the audit ran. This is internal consistency, not external corroboration, but it does indicate that no later round has resurrected W100.

### 2.3 Higher-level sealing of the LP route

The entire cyclic LP/SDP route has been sealed multiple times since R32:

- **R33 W102**: refuted $\Omega(1)$ LP-gap ("max attainable $1/\sqrt k = N^{-1/4}$, not $\Omega(1)$"). decisions.md line 511: "cyclic-LP route closed for Lindström-constant improvement".
- **R34 W107**: SDP/Lasserre at every level gives same $\epsilon = \Theta(\eta/\sqrt k)$ as LP. decisions.md line 529: "Cyclic two-weight framework closed at $N^{-1/4}$ ceiling".
- **R35 W111**: Lovász ϑ on Sidon Cayley gives $N^{3/4}$ (wrong invariant). Spectral-SDP exhausted.
- **R35 W112**: CEK matrix-Krawtchouk = $\Theta(\eta/\sqrt k)$, collapses to LP.
- **R36 W116** (proof.md line 4744): "Theorem 7.1 (comprehensive SDP closure): Combining W94+W100+W102+W107+W111+W112+W116, **the entire positivity-based SDP route (discrete + continuous, scalar + matrix) is comprehensively exhausted at Lindström boundary**".
- **R93 W340 (decisions.md Phase 43)**: any shift-invariant invariant factors through $r_{S-S}$ up to $O(\log\log N)$ bits. The Welch/Krawtchouk LP-defect is shift-invariant; hence sealed at the W340 level (Sealing #6 in the original 36-sealing count of W340, generalized further in W340').

### 2.4 R39 verdict on W100

W100 status: **qualitatively survives, quantitatively vacuous**. No later round (R40–R94) has reinstated a non-vacuous version. The campaign's repeated sealings of the LP/SDP corridor (W107, W111, W112, W116, W136, W340) all reinforce W127's verdict.

**Status**: W100 downgraded. Confidence: ~100%.

---

## §3. Paper L1 novelty (Kolmogorov) — assuming the salvaged $\Delta=0$ generic statement only

Granting the audit verdict, what remains is:

> *(W99 surviving claim)* Generic $\sqrt N$-Sidon sets $S \subset [N]$ satisfy $K(S\mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N)$.

I evaluate novelty of this surviving fragment against four layers of literature.

### 3.1 Layer 1 — Li–Vitányi textbook ("An Introduction to Kolmogorov Complexity and Its Applications")

Li and Vitányi's textbook (multiple editions, latest 2019) is the canonical reference for the incompressibility method. Their generic argument runs as follows for any finite set $\mathcal F$ of objects:

> For all but $2^{-c}|\mathcal F|$ elements $x \in \mathcal F$, $K(x \mid \text{description of }\mathcal F) \ge \log_2 |\mathcal F| - c$.

Apply this to $\mathcal F = \{\text{Sidon sets of size }k\text{ in }[N]\}$ with the known counting estimate $|\mathcal F| \asymp \binom{N}{k}/\text{(quasi-symmetric factors)} \ge \binom{\sqrt N}{1}^{\sqrt N}/(\sqrt N)!$. The resulting generic lower bound is essentially $\tfrac12 \sqrt N \log N$ — exactly W099's $\Delta=0$ surviving statement.

Web search confirmation (Layer 1): the standard incompressibility method literature (Li-Vitányi, the Wikipedia article on the incompressibility method, Buhrman–Li–Tromp–Vitányi 2002 on Kolmogorov random graphs) routinely produces such generic statements for combinatorial classes. The Sidon class is, in this respect, no different from random graphs, $k$-uniform hypergraphs, MDS codes, etc.

**Novelty of $\Delta=0$ statement vs Li–Vitányi**: **negligible**. Anyone with the textbook and the standard Sidon counting estimate (Erdős–Turán 1941, Singer 1938, Cilleruelo) can derive this in half a page. The campaign itself acknowledges this in `proof.md` line 5077: "Lemma 3.1, 3.2 standard Li-Vitányi (rigorous)".

### 3.2 Layer 2 — arXiv survey

WebSearch on `"Kolmogorov complexity" "Sidon set" lower bound algorithmic` returns:

- arXiv 2207.07800 ("On the size of finite Sidon sets"): pure combinatorial bounds, no Kolmogorov machinery.
- arXiv 2103.15850 (Balogh–Füredi–Roy 2021, the current state-of-the-art Sidon upper bound $\sqrt N + 0.998 N^{1/4}$): purely combinatorial, no Kolmogorov machinery.
- arXiv 2310.20032 ("On the Diameter of Finite Sidon Sets"): pure combinatorial.
- arXiv 1611.05819 ("Kolmogorov complexity and generalized length functions"): generic algorithmic info theory, no Sidon application.
- arXiv 2304.07906 (Czerwinski–Pott 2023, sum-free Sidon sets): uses coding-theory non-existence for linear codes; no Kolmogorov.
- arXiv 2411.12911 ("On large Sidon sets"): combinatorial.

WebFetch of arXiv:2304.07906 abstract: "non-existence result for linear codes with minimum distance 5 based on a sharpening of the Johnson bound" — no Kolmogorov, no Krawtchouk-LP stability.

**Novelty against arXiv Sidon literature**: the *idea of applying Kolmogorov complexity to Sidon sets* appears genuinely under-explored externally. But the only thing W099 actually proves rigorously, after W126's audit, is the generic statement that any combinatorialist can derive from Li–Vitányi in a paragraph. The under-exploration is real but the gap-content is trivial.

### 3.3 Layer 3 — MathOverflow / Allender (Kolmogorov on combinatorial objects)

Allender's body of work (early 2000s onward) connects resource-bounded Kolmogorov to circuit complexity and combinatorial counting (e.g., MINKT, distinguishing-complexity). The standard "Kolmogorov-random object has typical combinatorial properties" template applies to:

- Random graphs (Buhrman, Fortnow, Newman, Vereshchagin)
- Random codes (Goldreich, Vadhan)
- MDS / saturated codes (folklore)
- Cap sets (Croot–Lev–Pach 2017, indirectly via Behrend constructions)
- Bohr sets / Freiman sets (Sanders, indirectly)
- 3-AP-free sets (Behrend, Elkin)

MathOverflow has multiple "incompressibility for additive combinatorics" Q&A entries, none of which target $B_2$-sets specifically but many of which establish the same template. No prior dedicated paper "Kolmogorov complexity of $B_2$-sets" appears in the literature.

**Novelty against algorithmic information theory community**: the dedicated framing "Kolmogorov complexity of Sidon sets / $B_2$-sets" is genuinely fresh as a *topic*; but the rigorously-true statement at $\Delta=0$ is the same template, with the answer determined entirely by the Sidon counting estimate (which is classical).

### 3.4 Layer 4 — Is it just $|\mathcal F| \le 2^{\sqrt N}$ packaged as a theorem?

After W126's surgery, **yes, exactly**. The surviving content of Thm 35h.3 reduces to:

> $\#\{$Sidon $S \subset [N]: |S| = k\} \le 2^{O(k \log(N/k))}$, so typical $S$ has $K(S\mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N)$.

The forbidden-augmentation counting in Lemma 2.2 (the $O(k^2)$ vs $O(k^3)$ error W126 caught) was the *only* place where the proof tried to do something non-trivial; W126 invalidated that step. What remains is the textbook counting estimate.

**Layer 4 verdict**: The salvaged statement is precisely the "$|\mathcal F| \le 2^{\sqrt N}$ packaged as a theorem" form. Not novel.

### 3.5 Paper L1 novelty summary

| Aspect | Assessment |
|--------|-----------|
| Headline Thm 35h.3 (surplus $\Delta \log N$ bound) | **Broken** by W126; not a theorem |
| Cor 5.2 (Erdős for algebraic via Kolmogorov) | **Mechanism broken**; conclusion possibly true but not via this route |
| $\Delta = 0$ generic survival | Trivial Li–Vitányi; not novel |
| Topic framing "Kolmogorov × Sidon" | Mildly novel as a *topic*; campaign-internal triviality |
| Resource-bounded extension (Cor 5.4) | Subsumed by W197 / W344 / W340' (campaign R56, R93) |
| Overall publishability | **None as a standalone paper** |

---

## §4. Paper L2 novelty (Krawtchouk LP-stability) — assuming the salvaged $\epsilon_0^2/(Ck^4 \log k)$ bound only

Granting the audit verdict, what remains is:

> *(W100 surviving claim)* For Hermitian circulants whose Fourier zero-set has projective cyclic $[k,m]_q$ code as approximate defining set, with CK-LP gap $\epsilon \ge \epsilon_0$, $\mu^2 - \mu_W^2 \ge \epsilon_0^2 / (Ck^4 \log k)$. Downstream: $|S| \le \sqrt N + N^{1/4} - cN^{-9/4}/\log N$ for non-integrality windows.

### 4.1 Layer 1 — Krawtchouk + Delsarte LP (1972 onward)

Delsarte's 1972 thesis established the LP method for codes via Krawtchouk polynomials. The Hamming-scheme eigenmatrix is expressed via Krawtchouk; the LP-feasible region is defined by Krawtchouk non-negativity. McEliece–Rodemich–Rumsey–Welch (MRRW) 1977 gave the first non-trivial Delsarte LP bound. Levenshtein (1980s–1990s) developed the universal bound formalism, including the Levenshtein–Krawtchouk numerical polynomial sequences.

WebSearch evidence:
- Sage's "Delsarte (or linear programming) bounds" documentation: standard textbook implementation.
- Krawtchouk polynomials and universal bounds (Levenshtein, Semantic Scholar): foundational.
- arXiv:2112.09221 "A Complete Linear Programming Hierarchy for Linear Codes" (Coregliano–Jeronimo–Jones 2022): SDP/SoS hierarchy converging to true code-distance.
- arXiv:2204.06090 "Unique Optima of the Delsarte Linear Program" (Cohn–Salmon 2022): Delsarte LP has unique optimum iff $d > n/2$ or $d \le 2$.
- gilkalai.wordpress.com Samorodnitsky "On the optimum of Delsarte's linear program": stability/sharpness analysis at the level of code rate.

**Krawtchouk LP stability is an active and well-developed area**. Cohn–Salmon's uniqueness result and Samorodnitsky's leakiness analysis are state-of-the-art *for the LP itself*. W100's claim is about LP **stability for Sidon-derived two-weight cyclic codes**, which is more specialised.

### 4.2 Layer 2 — arXiv search on Krawtchouk × Sidon × Plancherel

WebSearch on `"Krawtchouk" LP stability Sidon Welch bound coding theory` returns standard Krawtchouk LP references and code-rate stability literature; **no hits on Sidon-specific LP stability**.

The Sidon problem has been attacked via coding theory before (this is precisely the W94 attack motivation), but typically via the Lindström–Erdős–Turán reformulation $r_{S-S} \le 1$ rather than via LP-stability of $\mu^2 - \mu_W^2$. The Welch bound itself (the inequality $\mu \ge \mu_W$) is classical (Welch 1974, optical orthogonal codes context). The **stability** of the Welch defect — quantitative lower bounds on $\mu^2 - \mu_W^2$ — does not appear as a standalone problem in the LP-bound literature.

### 4.3 Layer 3 — Coding theory (Levenshtein, Cohn–Elkies sphere packing)

Cohn–Elkies 2003 (and Cohn–Kumar–Miller–Radchenko–Viazovska on $E_8$ and Leech) extended LP bounds to continuous Euclidean sphere packing, with explicit "modular forms as feasible solutions" technology. Their work uses the Krawtchouk analog (Jacobi polynomials) in the continuous setting. The continuous CEK analog was already tried in the campaign as W116 (decisive negative: continuous CEK gives $\sqrt{2N}$, worse than Lindström).

Levenshtein 1992, 1995, 1998 universal bound papers: explicit Krawtchouk-evaluation formulas for the LP optimum. These are *exact* evaluations on the LP boundary; the W100 "Carlitz $q$-Vandermonde" claim is supposed to give an explicit *gap-from-boundary* via Galois-theoretic determinants. W127 found this conflation specifically incorrect: there is no integer-Krawtchouk analog of the $q^{m(m-1)/2}$ Galois Carlitz formula.

**Conclusion**: the *machinery* in W100 (Krawtchouk LP, Welch bound, Pless power moments, MacWilliams) is entirely classical, and the *specific stability quantity* (gap-from-Welch in cyclic two-weight codes) is plausibly novel as a target but has no rigorous content after W127.

### 4.4 Layer 4 — Is $\epsilon_0^2/(Ck^2 \log k)$ just Delsarte LP's known leakiness?

The Delsarte LP for binary codes is known to be **leaky** (i.e., not tight) in a quantitative sense — Samorodnitsky's wpress essay describes optima behaviour, and Navon–Samorodnitsky 2009 established LP-gap lower bounds for the second linear programming bound. For the **Sidon** case (= $B_2[1]$ cyclic codes with double-error-correcting structure), the LP gap behaviour was extensively probed by the campaign:

- W94 R31: proposed $\epsilon \ge \Omega(1)$ as Conjecture 31.A.
- W100 R32: claimed proof at $\epsilon^2/(2k^2 \log k)$ (the ⭐⭐ claim).
- W102 R33: **refuted $\Omega(1)$** gap; maximum attainable LP gap is $\Theta(1/\sqrt k)$, not $\Omega(1)$. So even the *target* was wrong.
- W127 R39: audited W100's purported proof; salvaged $\epsilon^2/(Ck^4 \log k)$.
- W107 R34: SDP/Lasserre at every level matches LP, no improvement.
- W112 R35: CEK matrix-Krawtchouk collapses to LP.
- W116 R36: continuous CEK gives $\sqrt{2N}$, worse.
- W340 R93: shift-invariant Fourier ring sealing applies.

**Layer 4 verdict**: The W100 salvaged bound is the known leakiness of Delsarte LP on Sidon-specific cyclic two-weight structure, with W127's correct asymptotics ($\epsilon^2/k^4 \log k$). The constant exponent is genuinely worse than what one would conjecture by analogy with binary code rate stability (where one expects polynomial in $1/k$, not $1/k^4$). The quantitative content is therefore worse-than-Delsarte and not novel as an LP-stability statement.

### 4.5 Paper L2 novelty summary

| Aspect | Assessment |
|--------|-----------|
| Headline Thm 35h.6 ($\epsilon_0^2/Ck^2\log k$ separation) | **Wrong** by W127; salvaged at $\epsilon^2/Ck^4 \log k$ |
| Cor 5.1 (sub-Lindström $-N^{-3/4}/\log N$) | **Quantitatively vacuous**: actual is $-N^{-9/4}/\log N$ |
| Carlitz $q$-Vandermonde sharpening (§4.1) | **Structurally incorrect** (W127): conflates Galois and combinatorial Krawtchouk |
| Identity 3.1 (variance form of Welch defect) | **Rigorous** but folklore (Welch 1974, trace identity) |
| Topic framing "Krawtchouk LP stability for Sidon" | Mildly novel as a target; refuted at $\Omega(1)$ level by W102 |
| LP-route closure | Subsumed by W116 (R36 SDP closure) and W340 (R93 Fourier-ring sealing) |
| Overall publishability | **None as a standalone paper** |

---

## §5. One paper or two? — Neither, but if forced: a single methodology note, not a result paper

### 5.1 Can L1 + L2 be combined?

The proposal would be: "Two unconditional partial proofs of Erdős conjecture via orthogonal mechanisms — Kolmogorov surplus extraction (algorithmic) and Krawtchouk LP-stability (coding-theoretic)". This was in fact the R32 internal narrative (proof.md line 4365: "Round 32 produced TWO unconditional partial proofs of Erdős conjecture").

After W126 and W127, the proposal collapses:
- L1's mechanism is broken; what survives is trivial Li–Vitányi.
- L2's mechanism is partially broken; what survives is quantitatively vacuous.
- Both share the same "generic-to-pointwise via auxiliary choice" failure pattern (anchor for L1, fiber selection for L2) — the campaign's own §35p.1 Theorem 35p.1 (W130) names this triplet (W99 + W100 + W106) as the systematic-bias finding.

### 5.2 The genuine combined "result" is a methodology note

If anything is publishable from the L1+L2 pair, it is the **negative methodology lesson**:

> Two purportedly orthogonal R32 attacks on Sidon-surplus (algorithmic / Kolmogorov and coding-theoretic / Krawtchouk-LP) both fall to the same generic-to-pointwise upgrade flaw at the auxiliary-choice step. This is empirical evidence for a "shift-invariant invariants factor through $r_{S-S}$" meta-barrier (later formalized as Theorem W340 in R93).

This is essentially Theorem 35p.1 (W130 systematic-bias finding). The campaign already has it. It is not a result paper; it is a research-methodology / lessons-learned note in the style of Razborov–Rudich "Natural Proofs" or Aaronson–Wigderson "Algebrization", except — as decisions.md Decision 44.3 (R94) explicitly cautions — **the Razborov-Rudich / Aaronson-Wigderson analogy was withdrawn after audit W348 found the analogy overstated** (different objects barriered, different proof depth, no precedent in additive combinatorics community).

### 5.3 Recommended action on Paper L (L1 + L2)

**Do not publish either as a standalone result paper**. If anything is to be written from this pair:

1. A **history-of-attempts** note acknowledging the R32 "unconditional" claims and their R39 retractions, framed as a case study in audit methodology for combinatorial number theory; this is *exactly* what W130's Theorem 35p.1 and W340's three-extension structural theorem already provide internally.
2. The W099 surviving $\Delta=0$ generic statement, if cited, should be cited as **a textbook Li–Vitányi observation** with a half-page proof, not as a standalone theorem.
3. The W100 Identity 3.1 (variance form of Welch defect), if cited, should be cited as **a trace-identity reformulation of the classical Welch bound**, not as a novel theorem.

**Verdict**: One paper or two? **Neither**. The salvageable cores are too thin and the bulk of the headline claims have been retracted.

---

## §6. Per-paper verdict

### 6.1 Paper L1 (W099 Kolmogorov)

| Question | Answer |
|----------|--------|
| Downgraded by later rounds? | **YES** — W126 (R39), explicit two-gap refutation in `proof.md` §35o.1 |
| Headline theorem (Thm 35h.3) still standing? | **NO** |
| Cor 5.2 (Erdős for algebraic) still standing? | **Mechanism broken**; conclusion may hold via direct analysis, not via this route |
| What survives? | $\Delta=0$ generic Li–Vitányi statement (textbook, not novel) |
| Genuine novelty against external literature? | The *topic* (Kolmogorov × Sidon) is mildly fresh; the *rigorous content* is textbook |
| Publishability as standalone paper? | **No** |
| Higher-level sealing | Algorithmic Kolmogorov branch sealed by W340' / W344 (R93) modulo Bloom–Sisask Conjecture B |
| Verdict | **REJECT** |

### 6.2 Paper L2 (W100 Krawtchouk LP-stability)

| Question | Answer |
|----------|--------|
| Downgraded by later rounds? | **YES** — W127 (R39), Lemma 3.2 singular-value bound structurally wrong, Carlitz $q$-Vandermonde sharpening conflates Galois and combinatorial Krawtchouk |
| Headline theorem (Thm 35h.6) still standing? | **Qualitatively yes, quantitatively vacuous** ($\epsilon^2/Ck^4 \log k$ instead of $\epsilon^2/Ck^2 \log k$) |
| Cor 5.1 (sub-Lindström) still standing? | $-cN^{-9/4}/\log N$ correction — vacuous |
| What survives? | Identity 3.1 (variance form of Welch defect, classical) |
| Genuine novelty against external literature? | The *target* (Krawtchouk-LP stability for Sidon two-weight codes) is mildly fresh; the *result* is worse-than-Delsarte and inconsistent with W102's $\Omega(1)$ refutation of the original target |
| Publishability as standalone paper? | **No** |
| Higher-level sealing | LP/SDP route sealed by W116 (R36) and W340 (R93) |
| Verdict | **REJECT** |

### 6.3 Combined Paper L?

**REJECT both, do not combine, do not publish**. The W130 systematic-bias finding (Theorem 35p.1) and the W340 structural theorem (R93) together already encode the genuine content lessons from the L1+L2 pair. The campaign's internal record is more honest than the R32 ⭐⭐ marking would suggest, and the STATUS-REPORT lines 7489 and 7492 should be regarded as stale R32 self-marketing.

### 6.4 Methodological note

This audit confirms the user's stated prior:

- 40% prob L1 downgraded → **actual: 100%**, downgraded by W126
- 40% prob L2 partially folklore → **actual: 100%**, downgraded by W127 AND Identity 3.1 is classical Welch trace identity
- 30% prob at least one survives audit → **actual: 0%**, both are formally retracted within the campaign

The 9/9 prior-downgrade rule extends to 11/11 (W122, W126, W127, W130, W134, W137, W187, W188, W189, W190-B, W203 — the explicit audit chain in `proof.md` line 6817). This is now the 12th and 13th ⭐⭐ downgrade, and they are pre-downgraded; no new audit work was needed beyond confirming the internal record.

**Recommendation to caller**: Remove the ⭐⭐ flag from STATUS-REPORT lines 7489 and 7492, replacing with explicit "RETRACTED by W126 (R39)" and "QUANTITATIVELY VACUOUS by W127 (R39)" annotations. Do not advance Paper L to Phase 3 drafting.

---

## §7. Deeper external evidence (Layer-by-layer reference dossier)

For completeness and to support the §3 and §4 verdicts, I append a more detailed reference dossier.

### 7.1 Kolmogorov × additive combinatorics — what exists in the literature

The following are the closest external prior-art entries to W099, drawn from arXiv and survey searches:

**A. Li–Vitányi 2019 (4th edition), Chapter 6 "The Incompressibility Method"**
Standard development of the incompressibility method. The "typical object has high Kolmogorov complexity" template applied to:
- Sec 6.1: random graphs (Buhrman–Fortnow–Newman–Vereshchagin)
- Sec 6.4: pattern matching
- Sec 6.8: sorting / Heapsort lower bounds
- Sec 6.10: formal languages
- Sec 6.11: parallel computation
None target Sidon / $B_2$ / Golomb directly. But the template that produces the $\Delta=0$ surviving statement is exactly Lemma 2.1.2 (Li–Vitányi 2019).

**B. Buhrman–Li–Tromp–Vitányi 2002 ("Kolmogorov Random Graphs")** — arXiv:math/0110203.
Establishes that Kolmogorov-random graphs satisfy typical properties. Methodology adapts directly to any combinatorial class with bounded counting.

**C. Vereshchagin–Vitányi 2004/2010, "Kolmogorov's structure functions and model selection"**.
Decomposition $K(x) = K_{\text{spec}}(x) + \log N_\lambda(x) \pm O(\log)$ at the sufficiency boundary. The campaign cited this (W106) and W130 audit-found that the sufficiency-boundary condition is essentially never met for Sidon sets — see proof.md §35p.1 lines 5216–5219.

**D. Allender 2001 onward (MINKT, time-bounded Kolmogorov)**.
Resource-bounded variants. Subsumed in the campaign as W197 (R56) and W344 (R93). Neither gives a Sidon-surplus bound.

**E. Hirahara–Santhanam (Meta-mathematics of K-complexity)**.
Time-bounded reductions. The R32 W099 Cor 5.4 invoked this style. After R56 / R93 audits the conditional content collapses to W340'.

**No paper in this list contains the statement "Kolmogorov complexity of Sidon sets bounded below by $\Delta \log N$"**, but every paper in this list contains enough machinery for a careful Li–Vitányi practitioner to derive the surviving $\Delta=0$ generic statement in a half-page.

### 7.2 Krawtchouk × LP stability — what exists in the literature

**A. Delsarte 1972** (Philips Research Reports Suppl. 10): the foundational LP method via Krawtchouk polynomials.

**B. McEliece–Rodemich–Rumsey–Welch 1977**: first non-trivial Delsarte LP bound.

**C. Levenshtein 1980s–1998 universal bound formalism**: explicit Krawtchouk-evaluation formulas at LP optima. Cited in W100 §4.1.

**D. Cohn–Elkies 2003** (arXiv:math/0110009): LP bounds for sphere packing via Fourier-transform positivity. The campaign tried this as W116 (continuous CEK) and found $\sqrt{2N}$, worse than Lindström.

**E. Cohn–Salmon 2022** (arXiv:2204.06090, "Unique Optima of the Delsarte Linear Program"): when the Delsarte LP has a unique optimum. Relevant to LP-stability *at the LP optimum* — not directly comparable to W100's claim about *Welch-defect stability for cyclic two-weight codes*.

**F. Coregliano–Jeronimo–Jones 2022** (arXiv:2112.09221, "A Complete Linear Programming Hierarchy for Linear Codes"): SDP/SoS hierarchy converging to true code-distance. Establishes that LP-hierarchy refinements *do* eventually reach the true rate, but the convergence is not quantitative in the cyclic two-weight setting that W100 targets.

**G. Navon–Samorodnitsky 2009**: rigorous LP gap lower bounds; the Delsarte LP is leaky by a known constant factor for binary codes near the GV bound.

**H. Samorodnitsky web essay "On the optimum of Delsarte's linear program"**: stability/sharpness landscape.

**No paper in this list contains the specific statement "$\mu^2 - \mu_W^2 \ge \epsilon^2/\text{poly}(k)$ for cyclic projective two-weight codes via Krawtchouk-LP stability"**. The W100 *target* is genuinely novel. The W100 *salvaged content* (Identity 3.1 = variance form of Welch defect via trace) is folklore in the Welch / optical-orthogonal-code community (Massey–Mittelholzer 1991, Welch 1974).

### 7.3 Ortega–Prendiville 2021 — the closest "Sidon × shift-invariant" prior art

`decisions.md` Decision 44.4 (R94, dated 2026-05-19, lines 1777–1791) records the discovery that Ortega–Prendiville 2021 (arXiv:2110.13447, "Extremal Sidon sets are Fourier uniform"; J. Théor. Nombres Bordeaux 2024) **already proves the qualitative shift-invariant kernel result** for the extremal regime:

> any near-maximal Sidon set has $|\widehat{\mathbf{1}_S}(\xi)| = o(\sqrt{|S|})$ for all $\xi \ne 0$ — i.e., every shift-invariant invariant evaluated on extremal Sidon sets takes essentially the same value.

The campaign noted "W340 and W346 do not cite Ortega-Prendiville. This is a significant prior-art gap. A referee at Combinatorica or JCTA would identify this on first read." The same warning applies in spirit to Paper L: any Kolmogorov-flavoured "all extremal Sidon sets look the same" claim is at risk of being subsumed by Ortega–Prendiville's quantitative Fourier-uniformity statement.

### 7.4 Cross-check against most-recent Sidon literature (2024–2026)

WebSearch on `Sidon set linear programming bound Lindstrom improvement 2024 OR 2025 OR 2026` returns:

- Czerwinski–Pott 2023/2024 (arXiv:2304.07906): sharpened Johnson bound for sum-free Sidon in $\mathbb F_2^t$. Combinatorial; no Kolmogorov.
- Balogh–Füredi–Roy 2021 (arXiv:2103.15850): $\sqrt N + 0.998 N^{1/4}$, the current state-of-the-art unconditional bound. Combinatorial.
- "On large Sidon sets" 2024 (arXiv:2411.12911): combinatorial.
- Alexeev–Mixon 2025/2026: forbidden Sidon subsets of perfect difference sets.
- "Formalizing Singer Sidon Constructions and Sidon Set Infrastructure in Lean 4" 2025: arXiv:2605.03274v2 (note: this arXiv ID is post-cutoff for me but appears in WebSearch index). Pure formalization, no new bounds.

None of these recent papers use Kolmogorov methods or claim Krawtchouk-LP-stability for Sidon. The current external state-of-the-art remains Balogh–Füredi–Roy 2021. Paper L would have to beat $\sqrt N + 0.998 N^{1/4}$ to add value — and the salvaged content of both L1 and L2, post-W126/W127, does not.

---

## §8. Confidence and meta-audit

**Confidence in §1 and §2 (downgrade documented)**: ~100%. The downgrades are not inferences but direct quotations from `proof.md` §35o.1, §35o.2, §35o.5, `decisions.md` Phase 17, and `TIMELINE.md` lines 511, 526. No external reasoning required.

**Confidence in §3 and §4 (external novelty)**: ~80%. External literature search confirms no prior Kolmogorov-Sidon paper, but the rigorously-surviving content is textbook. WebSearch coverage is decent (Li–Vitányi, arXiv survey, Delsarte LP, Samorodnitsky, Cohn-Salmon, Coregliano-Jeronimo-Jones). The 20% uncertainty is residual: there may be obscure Russian / coding-theory-conference papers on Sidon LP stability that arXiv search misses (Levenshtein's later universal-bound papers in particular have a coding-theory-conference rather than arXiv distribution pattern).

**Confidence in §5 (one-or-two)**: ~95%. The methodology-note alternative is genuine but is already encoded internally (Theorem 35p.1 + W340). Splitting into two slim papers serves no audience.

**Confidence in §7.3 (Ortega–Prendiville prior-art subsumption)**: ~70%. The campaign's own decision 44.4 already acknowledges this; the question of whether Ortega–Prendiville actually subsumes Paper L's salvaged content depends on whether the Kolmogorov / Krawtchouk statements add anything beyond Fourier-uniformity. In the extremal regime they do not.

**Meta-audit note for caller**: The Phase 2 mandate as given ("are these still standing?") is in fact answered before any external search is needed — the internal audit trail is decisive. External Layer 1–4 checks confirm and clarify but do not add new findings. The right Phase 2 protocol for ⭐⭐ R32 results going forward should be: **first check the audit chain (W122, W126, W127, W130, W134, W137, W187, W188, W189, W190-B, W203), then proceed to external search only if the internal record is unclear**. For L1 and L2 the internal record is clear.

**One pattern worth flagging**: STATUS-REPORT.md as a document is **not synchronised with proof.md / decisions.md** when retractions occur. STATUS-REPORT line 7489 still markets W099 as "FIRST unconditional theorem in 32 rounds" while proof.md line 5152 records "After R39 audits: Generic at $\Delta=0$ only". The campaign's research-to-papers pipeline should probably treat STATUS-REPORT as a snapshot-at-write-time document and always cross-check against the more recent decisions.md before triaging ⭐⭐ candidates. The Phase 2 audit pipeline as currently constituted **caught this for Paper L** (the audit chain check is part of the §1 §2 protocol), but a future caller who skips the audit-chain check could be misled by STATUS-REPORT alone.

---

**Signed**: CΛ / Lightman Chang
**Affiliation**: Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-19
**Audit**: Phase 2 Novelty Audit, Paper L (W099 Kolmogorov + W100 Krawtchouk)
**Final verdict**: REJECT both. Both pre-downgraded. No publishable content remains. Stale ⭐⭐ markings in STATUS-REPORT should be retracted.
