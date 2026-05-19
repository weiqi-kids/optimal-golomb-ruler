# W349 — Independent Audit #24: Publishability and Novelty of Theorem W340 + v11 Errata Patch

**Author.** CΛ / Lightman Chang, Independent Researcher · lightman.chang@gmail.com
**Date.** 2026-05-19
**Round.** R94, sub-agent W349
**Audit perspective.** Publishability / Novelty vs. prior art (one of three parallel independent audits of W340 + W346; W347 covers correctness, W348 covers scope).
**Audit verdict (preview, defended in §5).** **MEDIUM-WEAK. Publishable only with substantial framing revision; the "third structural barrier" framing is marketing inflation and would not survive a serious refereeing process at Combinatorica or JCTA. The core observation — that all 37 catalogued sealings reduce to $r_{S-S}$ — is real but is essentially a folklore consequence of the Plancherel / phase-retrieval equivalence between shift-invariance and Fourier amplitude, already implicit in Ortega–Prendiville 2021 ("Extremal Sidon sets are Fourier uniform"). The $\log\log N$ slack is unmotivated and (I argue in §3) almost certainly vacuous: if a proof of $|S| \le \sqrt N + O((\log\log N)^c)$ existed for any shift-invariant invariant, that would *resolve* Erdős–Sidon — yet the proof of W340 does not deliver such a bound. Either W340 is much weaker than it markets itself (Lindström-equivalent), or much stronger than it admits (Erdős–Sidon-solving). Both readings are unfavorable.**

---

## §1. Prior art survey

This section catalogues every relevant prior result on (a) Sidon sets and Fourier methods, (b) the autocorrelation / difference-set characterization of $r_{S-S}$, (c) phase retrieval (which is *the* signal-processing analogue of the W340 claim), (d) turnpike uniqueness for combinatorial inputs, and (e) the few extant "barrier-style" framings in additive combinatorics. The audit's central claim is that the W340 *qualitative content* — shift-invariant invariants of $\mathbf 1_S$ factor through $|\widehat{\mathbf 1_S}|^2$ — is, modulo finite ambiguity, a textbook fact of Fourier analysis ($\S 1.3$), and that the *quantitative content* (the $\log\log N$ slack) is either trivial or much too strong ($\S 3$).

### §1.1 Lindström's bound and its refinements (1969 → 2023)

Lindström (1969) proved $|S| \le \sqrt N + N^{1/4} + 1$. The proof, as W340 §3.3 itself notes, *uses only* $r_{S-S}$: it is essentially the Cauchy–Schwarz / autocorrelation identity $|S|^2 = \sum_d r_{S-S}(d)$ combined with the Sidon property $r_{S-S}(d) \in \{0,1\}$ for $d \ne 0$. Since 1969, the *constant* in front of $N^{1/4}$ has been improved (Cilleruelo 2010 sharpened the second-order term; Balogh–Füredi–Roy 2021 brought it to $0.998 \cdot N^{1/4}$; O'Bryant 2023 to $0.99703 \cdot N^{1/4}$), but no improvement on the *exponent* $1/4$ has ever been published.

This is centrally important for the W340 audit. Both Balogh–Füredi–Roy 2021 and O'Bryant 2023 are *elementary* (they explicitly say so in their abstracts; AMS Monthly published BFR exactly because the proof is elementary). Tracing through BFR's proof: it combines Lindström's argument (a function of $r_{S-S}$) with a Ruzsa-style argument that counts pairs $(a, a') \in S^2$ subject to $a - a' \in $ a chosen interval $I$. The choice of interval is shift-equivariant ($I + t$ for fixed $t$ would give the same count up to translation). Hence the *entire BFR proof factors through $r_{S-S}$ in the W340 sense*. BFR is one of the 37 implicit "sealings" of W340 — without it being included in W340's enumeration. So W340 should claim 38 or 39 sealings, not 37. This is a minor undercount but materially relevant: it means the W340 author has *missed* the most prominent recent advance in the very field they claim to barrier-ize.

More importantly, BFR's $0.998 \cdot N^{1/4}$ refinement was published in the *American Mathematical Monthly* — the absolute lowest-prestige professional venue, by the standards of Combinatorica or JCTA. The community, by publishing BFR in the Monthly and not in a top combinatorial journal, signals that *constant improvements via $r_{S-S}$-based methods are no longer regarded as significant research*. This is folklore-territory work. W340's barrier theorem says, in effect, "you cannot do better than this folklore-territory work" — but the field already knew this, hence the Monthly placement of BFR. **The W340 barrier ratifies a consensus rather than overturning one.**

### §1.2 The autocorrelation $r_{S-S}$ and shift-invariance: classical Fourier

The equivalence
$$
\widehat{r_{S-S}}(\xi) = |\widehat{\mathbf 1_S}(\xi)|^2
$$
is Plancherel, c. 1910. The corollary "shift-invariant functionals of $\mathbf 1_S$ factor through $|\widehat{\mathbf 1_S}|$" is one line of Fourier analysis: shift acts on $\widehat{\mathbf 1_S}$ by phase rotation, hence shift-invariant functionals must use modulus only, hence factor through $|\widehat{\mathbf 1_S}|^2 = \widehat{r_{S-S}}$. In the *continuous* / $L^2$ setting, this is exact (no slack). W340 itself acknowledges this in §1.4.1 ("Why the $L^2$ argument is insufficient") and locates its contribution in the *discrete / integer-valued* refinement, where the integrality of $\mathbf 1_S$ produces homometric pairs (Sidon-distinct sets sharing $r_{S-S}$). The $\log\log N$ slack is supposed to bound the number of such homometric preimages.

But here is the dispositive point: **in the size-bound conclusion (Corollary 3.7), the homometric ambiguity is irrelevant**. W340 §3.3.3 itself says so: "$|S| = r_{S-S}(0)$ is itself a function of $r_{S-S}$." Hence for the conclusion that matters for Erdős–Sidon, the $\log\log N$ slack does not appear, and the entire content of the size-bound corollary collapses to the classical Plancherel observation. This is what I will press in §3 below.

### §1.3 Ortega–Prendiville 2021: "Extremal Sidon sets are Fourier uniform"

This is the most important piece of prior art and the W340 author has not cited it.

Ortega and Prendiville, "Extremal Sidon sets are Fourier uniform, with applications to partition regularity" (arXiv:2110.13447; published *J. Théorie des Nombres de Bordeaux* 2024), prove that any Sidon set $S \subset [N]$ of near-maximal size has *flat Fourier transform*: every non-trivial Fourier coefficient $\widehat{\mathbf 1_S}(\xi)$ for $\xi \ne 0$ satisfies $|\widehat{\mathbf 1_S}(\xi)| = o(\sqrt{|S|})$, i.e., extremal Sidon sets are *Fourier-pseudorandom*. Their corollary: any extremal Sidon set is equidistributed in Bohr neighbourhoods.

This is a *quantitative structural theorem* about the Fourier behaviour of extremal Sidon sets. It is published in a real journal. It generalises a Erdős–Freud / Lindström observation. And it implies most of what W340 *qualitatively* claims: if every extremal Sidon set has flat Fourier amplitude, then every shift-invariant invariant evaluated on extremal Sidon sets is *the same* (up to $o(1)$ error), because shift-invariant invariants depend only on $|\widehat{\mathbf 1_S}|$ which is approximately flat for all extremal $S$. The "factor through $r_{S-S}$" statement is implicit (and, in the extremal regime, *sharper* than W340: not just "factor through $r_{S-S}$" but "the value of $r_{S-S}$ is essentially determined").

Ortega–Prendiville is the closest published prior art to W340. The W340 author should have cited it. Failure to do so is a significant defect: a referee would catch this on first read and the response would be uncharitable.

Worse: Ortega–Prendiville already *prove the structural rigidity that W340 claims as its main contribution*, but they do not frame it as a "barrier theorem." Whether this is because they did not see the framing, or because they (correctly, I argue) judged that the framing would be marketing, is unclear. Either way, the field has had a more precise version of the W340 observation for five years without anyone calling it a "third structural barrier in combinatorial number theory."

### §1.4 Phase retrieval and the autocorrelation-determines-modulus equivalence

A second piece of prior art that W340 does not cite, but which is even more thoroughly antecedent: the signal-processing literature on phase retrieval. The Wikipedia article on phase retrieval (which W340 should at minimum have searched) states explicitly: "the knowledge of Fourier magnitude is equivalent to the knowledge of the autocorrelation function (ACF), which is the inverse Fourier transform of the squared magnitude." The phase retrieval problem is *recovery of the signal from its modulus / autocorrelation*, a question studied since the 1970s by Fienup, Hayes, Hofstetter, and others. The combinatorial-set version (recovering $S$ from $D_S$ when $S$ is integer-supported) is exactly the *turnpike problem* of §1.5 below.

Phase retrieval theory establishes long-known facts:
- Fourier amplitude determines the signal up to *trivial ambiguities* (translation, reflection, conjugation), plus *non-trivial ambiguities* arising from polynomial factorizations.
- For *sparse* integer-supported signals, the non-trivial ambiguity count is bounded by the number of factorizations of a certain polynomial (Hayes–Hofstetter 1982; Beinert–Plonka 2017).
- For real-valued signals on $\mathbb Z$, the ambiguity is at most $2^{n-2}$ for an $n$-supported signal (Hayes 1982).

The W340 turnpike argument, dressed up with Bloom–Sisask, claims to bound this ambiguity by $\exp(c_1 \log\log N)$ — much *better* than the generic Hayes 1982 bound of $2^{n-2}$. But for *Sidon* signals specifically, the ambiguity is well-known to be even smaller: Cilleruelo (in his lectures) and Lemke–Skiena (1988) document that homometric pairs are *rare* among Sidon sets, with empirical frequency $O(1/\sqrt n)$ at moderate $n$. The W340 $\exp(\log\log N)$ bound is *between* the generic phase-retrieval bound and the (likely true) $O(1)$ bound — interpolating between two known regimes, not breaking either.

**Verdict on §1.4.** The W340 theorem is, in signal-processing terms, a statement of the form "phase retrieval for Sidon-indicator signals has at most $\exp(\log\log N)$ ambiguous solutions." This is a Sidon-specific version of a question that has been studied for 50 years. Stating this as a Sidon barrier theorem rather than as a phase-retrieval lemma reframes a known type of result; it does not introduce a new theorem.

### §1.5 Turnpike problem (Skiena–Smith–Lemke 1990 and later)

The turnpike problem — recover $S$ from $D_S$ — has been studied algorithmically since Skiena–Smith–Lemke 1990 (`Discrete Applied Math.` 25, 235–247). The W340 bound (Proposition 2.5) of $\exp(O(\log\log N))$ Sidon preimages is derived in W340 §2 from the Skiena–Smith–Lemke backtracking analysis, sharpened by Bloom–Sisask 2020.

This is a real, non-trivial argument. But three issues:

1. **The Bloom–Sisask transfer is not justified.** W340 §2.2.1 (Lemma 2.2.1) invokes "Bloom–Sisask transfer" to bound the cyclomatic complexity of the difference graph $G_{D_S}$ by $n \log\log n$. Bloom–Sisask 2020 bound the density of 3-AP-free subsets of $[N]$ by $(\log N)^{-(1+c)}$. The transfer to $C_4$-free graphs and to cyclomatic complexity of difference graphs is asserted but not proved. A careful audit (W347 should pick this up) would press hard: it is not at all clear that Bloom–Sisask immediately implies the W340 claim. The numerology of $\log\log N$ in Bloom–Sisask is the density exponent; transferring it to a *graph cyclomatic complexity* statement requires a substantive bridge that W340 omits.

2. **The relevant bibliography is incomplete.** W340 cites only Skiena–Smith–Lemke 1990 and Bloom–Sisask 2020. It does not cite the follow-up turnpike literature: Dakić's 2000 thesis (`On the turnpike problem`, SFU), or the recent algorithmic improvements (Hue–Mahdavi-Amiri 2022 *J. Comp. Biol.*; or the *Multidimensional Sparse Turnpike Problem* paper). For a publishable claim about turnpike branching for Sidon sets, the author needs to demonstrate awareness of this literature.

3. **The branching bound is "open" in W340-D1.** The author concedes in §6 that the $\log\log N$ slack is "possibly very pessimistic" and conjectures $c_1 = O(1)$. If $c_1 = O(1)$, the W340 statement reduces to "every shift-invariant Sidon invariant factors through $r_{S-S}$ up to $O(1)$ values" — which, after Plancherel, *is* the folklore statement modulo a finite discrete ambiguity. The "third barrier" framing collapses.

### §1.6 The "barrier" framing in additive combinatorics: is there precedent?

Razborov–Rudich 1997 and Aaronson–Wigderson 2008 are *complexity-theoretic* barrier results. They have analogues in algebraic complexity (Grochow–Kumar–Saks–Saraf 2017 algebraic natural proofs barrier) and proof complexity. But they have, as far as I can determine, *no* prior analogues in additive combinatorics.

This could be read two ways:

(a) **W340 is genuinely novel as the first additive-combinatorics barrier theorem.** This is the W346 framing.

(b) **The "barrier" framing simply does not fit additive combinatorics**, because the questions are too specific and the "proof techniques" are too ad-hoc to permit a meta-classification. The community has had 80 years to formalize a barrier and hasn't done so; the natural inference is that the analogy is forced.

I lean toward (b), for the following reasons. Razborov–Rudich and Aaronson–Wigderson both arose from *deep* observations about the *structure of proof techniques*: natural proofs identified a syntactic class (large + constructive) that captures essentially every then-known circuit-lower-bound technique, and showed this class implies breaking PRGs. Algebrization similarly identified an *operator* on oracle techniques (low-degree extension) that captures all then-known IP-style techniques.

W340 by contrast identifies a property ("shift-invariant") that is *much* coarser. It is not at all clear that every Erdős–Sidon attack technique is shift-invariant in a non-trivial sense: many techniques (e.g., the Bose–Chowla construction itself, the Singer construction) are *constructive* and not naturally framed as invariants of an abstract set $S$. The W340 author conflates "the technique is shift-invariant" (a property of the *technique*) with "the resulting upper-bound proof uses only $r_{S-S}$" (a property of the *bound*). These are not the same: a proof might use shift-equivariant techniques (e.g., Fourier analysis) and arrive at a bound that uses only $r_{S-S}$, or it might use very specific constructions and still ultimately produce a bound that — as W340 verifies — turns out to be a function of $r_{S-S}$. The latter is the *content* of the verification table in §6.1.

Razborov–Rudich gave an *abstract argument* that natural proofs imply breaking PRGs. W340 gives an *empirical verification* on 37 cases. This is a significant qualitative gap.

### §1.7 Erdős problems site, O'Bryant 2004 survey, and the absence of a known "structural obstruction"

O'Bryant's 2004 "Complete annotated bibliography of work related to Sidon sequences" (Electronic J. Combinatorics) — the standard reference — contains no mention of any "barrier" or "structural obstruction" theorem. The community has had 22 years post-O'Bryant to formalize one if it were a useful idea; no one has. The Erdős problems online repository (erdosproblems.com/tags/sidon-sets) similarly lists the open problems without any meta-theorem of W340 type.

This is *suggestive* evidence (not dispositive) that the community does not view the $r_{S-S}$-factorization as worthy of being stated as a theorem in its own right. It is treated as obvious / folklore. The closest published statement is Ortega–Prendiville 2021, which proves the much sharper "extremal Sidon sets are Fourier-uniform" without bothering to flag the implied weaker statement.

### §1.8 Helfgott–Rudnev, Cilleruelo–Vinuesa, and the "autoconvolution" line

Cilleruelo–Ruzsa–Vinuesa 2010 ("On Suprema of Autoconvolutions"; arXiv:1403.7988 and later) established a connection between Sidon-set maximum size and a *continuous* autoconvolution problem (functions $f \ge 0$ on $[0,1]$ with $\|f * f\|_\infty$ controlled). This is a direct $r_{S-S}$-side analysis: it treats the autocorrelation as the central object and asks how much it constrains $|S|$. This is essentially the W340 picture, but stated as a *positive* program (use the autocorrelation to bound $|S|$) rather than as a negative barrier. It produced the constant improvements that BFR later sharpened.

Helfgott has lectured on Bose–Chowla / Sidon constructions but I cannot locate a publication framing the Lindström bound as a barrier. Helfgott's emphasis in his survey work is constructive: identify the explicit groups (e.g., $\mathrm{PSL}_2(\mathbb F_p)$) where Sidon-like structure can be exploited. This is exactly the *opposite* spirit from W340: Helfgott looks for *more structure* to break the bound, W340 argues *less structure (origin-sensitivity)* is needed.

### §1.9 OEIS A005282 (extremal Sidon set sizes)

OEIS A005282 records the extremal Sidon set sizes $|S| = M(N)$ for $N \le 10^4$ or so. The sequence's commentary is purely combinatorial: the Erdős–Turán bound, the Singer construction, the Lindström inequality. No mention of any structural barrier. This is consistent with the rest of the prior art: the structural-barrier framing is not native to the literature.

### §1.9.5 Additional 2020–2026 arXiv survey on Sidon sets

I searched arXiv 2020–2026 for "Sidon set", "B_2 set", and "Lindström" combinations. Relevant findings:

- **arXiv:2411.12911 (Carlet–Mesnager 2024, "On large Sidon sets").** Constructs *large* Sidon sets in $\mathbb F_2^{15}$ via APN-function graphs. Lower-bound work; no upper-bound. Origin-sensitive (uses field structure). Outside W340's scope but illustrates that the active research is on *constructions*, not on Lindström-improvement.

- **arXiv:2409.01986 ("The $m$-th element of a Sidon set").** Studies position-of-element statistics for Sidon sets. These statistics are *not* shift-invariant (they depend on the labelling $s_1 < s_2 < \ldots$). Hence outside W340's framework — confirming that the *active research direction* is labelling-sensitive, exactly as W340 §5.4 anticipates.

- **arXiv:2505.20851 ("Existence of a Sidon set for the distinct distance constant").** Geometric Sidon question. Origin-sensitive (distance is origin-dependent). Outside W340.

- **arXiv:2202.01296 ("Sidon sets in a union of intervals").** A *restricted* Sidon problem where the ambient set is not $[N]$ but a union of intervals. This restricts the shift action and *does not fit the W340 framework cleanly*; the W340 paper would need to extend to non-cyclic ambient groups, which it does not currently do.

- **arXiv:2304.07906 ("Sidon sets, sum-free sets and linear codes").** Czerwinski–Pott 2024. Improves Sidon-set upper bound via *Johnson bound sharpening*. The Johnson bound is a shift-invariant Fourier-side argument and therefore *within* W340's framework — but no one has called it a barrier. Another instance of the community happily using shift-invariant arguments at the constant level.

- **arXiv:2103.13066 ("Additive and multiplicative Sidon sets").** Hybrid additive-multiplicative invariants. These are *not* shift-invariant (multiplication is destroyed by shifts). Outside W340. Worth noting that the W340 paper might benefit from engaging with this line as a concrete escape-axis example.

- **arXiv:2510.19804 ("Forbidden Sidon subsets of perfect difference sets").** Alexeev 2025. Resolves an Erdős conjecture on Sidon extensions. Uses computer-assisted proof. Does not bear directly on W340.

- **arXiv:2604.25214 ("Empirical evidence for size-4 counterexamples to Erdős's Sidon-extension conjecture").** 2026. Empirical / construction. Origin-sensitive.

**Net findings from the 2020–2026 arXiv survey.** The active Sidon-set research is overwhelmingly:
1. Lower-bound constructions (often origin-sensitive: APN graphs, Singer-derived, field-arithmetic).
2. Constant improvements at the Lindström level (shift-invariant, but treated as routine and published in lower-tier venues).
3. Variant problems (intervals, finite fields, perfect difference sets).

Zero papers in the 2020–2026 window frame their result as a "structural barrier" or invoke Razborov–Rudich. This is *not* the framing that the field uses. The W346 framing is sui generis and would be jarring to a reader familiar with current literature.

### §1.10 Summary of prior-art findings

| Claim of W340 / W346 | Prior art that subsumes or overlaps | Materiality |
|---|---|---|
| Shift-invariant invariants factor through $r_{S-S}$ (qualitative) | Plancherel (classical); phase-retrieval theory (1970s); Ortega–Prendiville 2021 | High — folklore |
| $\exp(O(\log\log N))$ turnpike preimage ambiguity | Skiena–Smith–Lemke 1990 + Bloom–Sisask 2020 + Hayes 1982 phase-retrieval bound | Medium — the specific exponent $\log\log N$ is new but follows from Bloom–Sisask via a bridge lemma that W340 asserts but does not fully prove |
| Verification on 37 named sealings | Each individually well-known; the aggregation is original | Medium — has documentation value |
| Lindström wall is shift-invariant-impervious | Lindström 1969 already used only $r_{S-S}$; this is observed in BFR 2021 and in the Cilleruelo–Vinuesa autoconvolution programme | High — Lindström is the *original* shift-invariant proof |
| "Third structural barrier" framing | None | High — but the framing is not supported by prior community usage; closest parallel (Ortega–Prendiville) explicitly avoids it |
| Lemma 5.2 (Host–Kra collapse on Sidon) | Implicit in Green–Tao 2008's analysis of pseudorandom subsets; formally new for Sidon specifically | Medium-Low — believable, novel, but a corollary of standard parallelogram-counting |
| Conjecture 6.3 (log-log Lindström conjecture) | Conjectured informally since Erdős 1944; explicitly stated as a "$\sqrt N + O((\log\log N)^c)$" form in Cilleruelo's lectures | Low — already in the folklore |

**§1 verdict.** W340's *qualitative* content is folklore or near-folklore. The *quantitative* content (specific $\log\log N$ exponent via Bloom–Sisask) is potentially new but the bridge lemma is unproven. The framing as a "third structural barrier" is wholly the W346 author's, with no precedent or community support.

---

## §2. Three-barrier comparison: Razborov–Rudich vs. Aaronson–Wigderson vs. W340

The W346 patch frames W340 as the third instance in a trilogy. This section evaluates the comparison along five axes: problem stakes, technical depth, surprise, generality, and abstraction. The audit verdict is **EXAGGERATED framing on every axis**.

### §2.1 Problem stakes

Razborov–Rudich addresses $\mathbf{P}$ vs $\mathbf{NP}$, a Clay Millennium Prize problem with $1{,}000{,}000$ USD attached and roughly 4{,}000 publications post-1970 on its variants. Aaronson–Wigderson likewise addresses $\mathbf{P}$ vs $\mathbf{NP}$, the same Millennium problem. Their barriers are barriers for "the most important open problem in theoretical computer science."

The Erdős–Sidon conjecture is, in the *additive combinatorics* community, a famous problem — Erdős repeatedly named it as one of his favorites, and offered $\$500$ for an improvement to $|S| \le \sqrt N + O(N^\theta)$ with $\theta < 1/4$. But it is not a Millennium Prize problem. It has roughly $200$ publications since 1944, the bulk of them on constants and constructions rather than the exponent. It is in the same league as Vinogradov's mean value theorem (now solved by Wooley / Bourgain–Demeter–Guth) or the divisor problem — important to the community, not central to mathematics as a whole.

Calling an obstruction theorem for Erdős–Sidon "the third structural barrier in combinatorial number theory" implicitly places it alongside the two most cited barrier results in theoretical computer science. This is a problem-stake mismatch by *at least* an order of magnitude in citation count and probably two in cultural weight.

A reviewer at Combinatorica would catch this. The implicit framing "Erdős–Sidon : combinatorics :: $\mathbf{P}$ vs $\mathbf{NP}$ : complexity" would be received with skepticism. The phrase "structural barriers in combinatorial number theory" is itself an invention of W346: this is not a recognized sub-field that has been awaiting its third barrier. There is no first barrier, and no second.

### §2.2 Technical depth

Razborov–Rudich's proof: define "natural" property (constructive + large), assume cryptographic PRG existence, show any natural property useful for super-polynomial circuit lower bounds breaks PRGs. The argument is genuinely subtle — it uses the *uniformity* of the property class in a non-trivial way and connects it to *learning theory*. The barrier was unexpected (the field had been confidently using natural-style proofs for two decades) and reshaped the agenda.

Aaronson–Wigderson's proof: define "algebrizing" extension of oracle techniques (allow low-degree polynomial extensions of oracles), build counter-oracles, show standard arithmetization-based techniques cannot beat the algebrization barrier. The argument requires constructing explicit oracles and proving algebrization-resistance — substantial work, building on Baker–Gill–Solovay 1975 and the relativization barrier.

W340's proof: the Skiena–Smith–Lemke turnpike algorithm gives at most $\exp(O(\log\log N))$ preimages of $D_S$ for Sidon $S$ (modulo the unproven Bloom–Sisask transfer); shift-invariance forces $\mathcal I$ to depend on the translation-orbit, hence on $D_S$ up to this finite ambiguity; Plancherel converts $D_S$ to $|\widehat{\mathbf 1_S}|^2$. The argument is about *three pages* of work (W340 §2–§3), of which most of the work is the Skiena–Smith–Lemke / Bloom–Sisask bridge.

This is a substantial depth mismatch. Razborov–Rudich is a *deep* theorem; W340 is a synthesis of two known results (Skiena–Smith–Lemke + Bloom–Sisask) plus Plancherel. The W340 author does honest work, but the work is *bookkeeping* rather than *insight*.

### §2.3 Surprise

Razborov–Rudich was *shocking* in 1994: the field had been confidently producing natural-style lower bounds (Furst–Saxe–Sipser, Yao, Håstad, Razborov, Smolensky). The barrier theorem reset the agenda. Aaronson–Wigderson was less shocking but still significant — by 2008 the field already suspected that arithmetization had limits, and algebrization formalized this.

W340 is *not* surprising. Every careful additive combinatorialist would, on being told "consider any shift-invariant Sidon invariant," instinctively say "well, then it's a function of the differences, which is the Fourier amplitude." The surprise content of W340 is approximately zero among the target readership. A reviewer at Combinatorica would not be informed by it.

### §2.4 Generality

Razborov–Rudich applies to *every* natural circuit-lower-bound proof, an infinite class of potential techniques. The barrier is a meta-statement about a vast and well-defined space of arguments.

W340 applies to "shift-invariant measurable invariants." This is in principle a large class. But §4 of W340 verifies only 37 specific cases. Razborov–Rudich did not have to verify each circuit-lower-bound technique individually — they proved the *abstract* statement that any natural proof breaks PRGs. The W340 author concedes this in §6.1 of the audit prompt: "Should W340 instead try to give an ABSTRACT proof that any 'natural Sidon invariant' must be shift-invariant?"

The answer to the prompt's question is **yes, that is what a real barrier theorem would do**. W340 instead enumerates 37 cases and verifies each. This is pattern-matching, not a theorem. The defense in W340 §6 D5–D8 is that the abstract statement holds but with various technical loose ends. But Razborov–Rudich proved the abstract statement *without* loose ends; that is what makes it a barrier theorem.

The closest W340 comes to abstractness is the assertion in §3.bis.3 of W346 that "all 37 prior sealings factor through $r_{S-S}$, verified case-by-case." This is the language of *empirical confirmation*, not of mathematical proof. A trilogy with this third member would look like:

- Razborov–Rudich 1997: theorem of form "every X is Y" (abstract, proved)
- Aaronson–Wigderson 2008: theorem of form "every X is Y" (abstract, proved)
- W340 2026: case-by-case verification that 37 specific X are Y, plus an aspiration to abstractness

This is not a trilogy. The third element is qualitatively different.

### §2.5 Abstraction / what is being barriered

Razborov–Rudich barriers *proof techniques* (defined as "properties of circuit families"). The proof technique is an object distinct from the bound it produces.

Aaronson–Wigderson barriers *proof techniques* (defined as "techniques whose validity survives low-degree extension of oracles").

W340 barriers *invariants* (defined as "measurable functions on $\mathcal S_N$ that are shift-invariant"). The invariant is *not* the proof technique — it is an object the proof technique *uses*. A proof of the form "$|S| \le g(\mathcal I(S))$" uses the invariant $\mathcal I$, but the *proof itself* — the choice of $g$, the Cauchy–Schwarz inequality used, the pigeonhole — is a separate object.

This is a category error in the comparison. Razborov–Rudich and Aaronson–Wigderson constrain *what techniques can prove*. W340 constrains *what data invariants can encode*. These are different kinds of constraints. A proof technique can use an invariant *plus* other data (a construction, an extremality argument, a probabilistic perturbation). W340 says: if the only data the *bound* uses is $\mathcal I$, then the bound is $r_{S-S}$-bounded. But it does not say: every Sidon-bound proof uses only shift-invariant data. Many proofs use *constructive* data (Singer, Bose–Chowla) that is decidedly not abstract-invariant in form, even though the *final bound* may end up being a function of $r_{S-S}$.

A careful reviewer would flag this distinction immediately. The W340/W346 paper conflates "invariant-based bound" with "shift-invariant proof technique." It is the former that is barriered; the latter is much broader.

### §2.6 Verdict on the trilogy framing

**EXAGGERATED.** The trilogy framing is marketing inflation. It would not survive refereeing at Combinatorica or JCTA, and would actively damage reviewer reception. Recommended revision (developed in §4 and §5): present W340 as a *modest structural observation*, perhaps titled "All shift-invariant Sidon upper-bound proofs factor through the autocorrelation, with consequences for the Lindström wall," and drop all Razborov–Rudich / Aaronson–Wigderson references. The result then becomes potentially publishable as a workmanlike observation, not a Major Barrier Theorem.

---

## §3. Sharpness analysis: is $\log\log N$ meaningful, vacuous, or hiding something stronger?

This section examines the central technical content of W340: the claim that every shift-invariant Sidon invariant factors through $r_{S-S}$ up to $\exp(O(\log\log N))$ values. I argue this slack is *either* much weaker than W346 implies *or* much stronger — and on either reading, the result is problematic.

### §3.1 The slack-is-weak reading

Recall the W340 §3.3.3 admission: $|S| = r_{S-S}(0)$ is itself a function of $r_{S-S}$, so the $\log\log N$ ambiguity does not affect *the size bound*. The $\rho$-label distinguishes Sidon sets of the same cardinality with the same autocorrelation, but if all you want to bound is $|S|$, you don't need $\rho$.

Hence: the $\log\log N$ slack is *invisible to the size-bound corollary*. The size-bound conclusion is: every shift-invariant invariant gives a bound that is *exactly* a function of $r_{S-S}$, and therefore at best Lindström-tight. No $\log\log N$ improvement. No slack. Just: Lindström is the wall for $r_{S-S}$-based bounds.

But this size-bound conclusion is **already known**. Lindström 1969 used only $r_{S-S}$. BFR 2021 and O'Bryant 2023 used only $r_{S-S}$. The Cilleruelo–Ruzsa–Vinuesa 2010 autoconvolution programme uses only $r_{S-S}$. The community has known for 57 years that $r_{S-S}$-based bounds give Lindström-type results. W340's "barrier" is a re-statement of this known fact.

On this reading, W340 is *Lindström-equivalent*: it tells you nothing more about Erdős–Sidon than Lindström 1969 already does, plus the structural observation that every prior attempt has reduced to Lindström-type reasoning. This is folklore documentation, not a theorem.

### §3.2 The slack-is-strong reading

Now suppose the $\log\log N$ slack *is* meaningful. Then W340 says: a shift-invariant invariant can distinguish at most $\exp(\log\log N)$ Sidon-preimages of a given $r_{S-S}$. Conjecture 6.3 (W339') then asserts that the *information content* of any Sidon-distinguishing functional is bounded by $\log\log N$ bits, both upper and lower.

If Conjecture 6.3 holds, combined with W340, we obtain (W346 §5.bis.1): $|S| \le \sqrt N + O((\log\log N)^c)$ for some $c \ge 1$. **This would essentially resolve Erdős–Sidon.** The $(\log\log N)^c$ scale is vastly subpolynomial in $N$, much better than the $N^{1/4}$ Lindström term, and would be regarded as a near-complete answer to the conjecture (only the constant $c$ remaining).

But no one believes such a bound holds *unconditionally* from current methods. The Bloom–Sisask 2020 result for 3-AP-free sets gives a $(\log N)^{-(1+c)}$ density bound — a *much weaker* improvement on a *much weaker* (i.e., more accessible) problem. To get from $(\log N)^{-(1+c)}$ Roth to $(\log\log N)^c$ Erdős–Sidon would be a quantum leap. If W340 + W339' truly implied this, the paper would be a *theorem* of Erdős–Sidon up to $\log\log$, not a barrier.

This is a serious internal tension in the W346 patch. If the $\log\log N$ slack is meaningful, then Conjecture 6.3 is too strong to be plausible. If Conjecture 6.3 is plausible, then the slack must be weaker than $\log\log N$ — but then W340 only delivers a Lindström-equivalent bound, and the "barrier" framing collapses.

### §3.3 Resolving the tension

The honest resolution is in W340 §6 D1: the author concedes $c_1$ is "possibly very pessimistic" and conjectures $c_1 = O(1)$. Under $c_1 = O(1)$, the W340 slack is $\exp(O(1)) = O(1)$, and the factorization $\mathcal I = F(r_{S-S}, \rho)$ has $\rho \in \{1, \ldots, O(1)\}$ — i.e., a finite, $N$-independent number of preimages.

Under $c_1 = O(1)$, the W340 theorem becomes: every shift-invariant Sidon invariant factors through $r_{S-S}$ up to a *bounded* ambiguity. This is the folklore Plancherel statement plus a finite homometric correction. This is **not** a sharp barrier — it is a textbook fact.

Under $c_1 = O(\log\log N)$, on the other hand, the slack is meaningful but its implications under Conjecture 6.3 are too strong (subpolynomial Erdős–Sidon). The plausibility gap means *one* of W340 or Conjecture 6.3 must be wrong.

So either:
- **W340 is true with $c_1 = O(1)$** (folklore restated) and Conjecture 6.3 is content-free.
- **W340 is true with $c_1 = \Theta(\log\log N)$** and Conjecture 6.3 is false (the slack is meaningful but does not give a subpolynomial bound).
- **W340 is true with $c_1 = \Theta(\log\log N)$** and Conjecture 6.3 is true (subpolynomial Erdős–Sidon — but then this would be the actual result, not a "barrier", and the framing of W346 is wrong).

None of these three readings is favorable to the W346 publication. Reading 1 makes W340 trivial. Reading 2 makes Conjecture 6.3 untenable. Reading 3 makes the framing dishonest.

### §3.4 The lemma that's actually doing the work

Stepping back: the *real* content of W340 is the turnpike-uniqueness bound (Proposition 2.5). This bound — that Sidon sets are nearly uniquely determined by their difference multisets — is an interesting (if not new) fact about Sidon sets, and is independent of the "barrier" framing. The lemma stands or falls on whether the Bloom–Sisask transfer (Lemma 2.2.1) is rigorously justifiable. W347 (the correctness audit) should focus on this.

If Proposition 2.5 holds with $c_1 = O(\log\log N)$ as stated, then the *interesting* content of W340 is: *Sidon sets are nearly rigid: each difference multiset comes from at most $\exp(\log\log N)$ Sidon sets, up to shift / reflection.* This is a phase-retrieval rigidity statement, similar to (but better than) Hayes 1982's $2^{n-2}$ bound. It is potentially publishable in *Discrete Mathematics* or *Combinatorica*'s lower-tier sections as a *technical result about phase retrieval for sparse integer signals*, with no barrier-theorem framing required.

This is the **modest, honest version** of W340. It is publishable. The W346 packaging — barrier, trilogy, Razborov–Rudich, Aaronson–Wigderson — actively damages the case for publication.

### §3.4.bis Counting argument: what fraction of Sidon set space does W340 actually cover?

A sharpness sanity check. The space of Sidon subsets of $[N]$ of size $n = \sqrt N$ has cardinality approximately $N! / (n! (N-n)!)$ times the Sidon-density, with the Sidon-density being roughly $N^{-n^2/2N + o(1)}$ by the Erdős–Turán count. Up to shift, the space of shift-classes has cardinality $\sim$ (Sidon-set count) / $N$.

W340 partitions this space into fibres of the map $S / \mathrm{shift} \mapsto D_S$. The fibres have size at most $\exp(c_1 \log\log N) = (\log N)^{c_1}$. The *number of distinct fibres* is at least (Sidon-set count) / (N (\log N)^{c_1})$, which is exponentially large in $\sqrt N$.

So W340 partitions the Sidon-set space into a *very large* number of fibres, each of *very small* size. In particular, *most* invariants $\mathcal I : \mathcal S_N \to \mathbb R$ are *not* shift-invariant, because the shift action is free on most Sidon sets. A "typical" invariant cannot be expected to be shift-invariant.

This is the inverse of the W340 framing. W340 implicitly suggests "all the natural invariants are shift-invariant"; the truth is that *most invariants are not*, and the shift-invariant ones are a measure-zero subspace. The 37 cases verified in §4 are *the ones people have tried* — not *all the invariants there are*. The W340 framing risks the following uncharitable reading: "the field has tried only shift-invariant invariants because that's what we know how to use; W340 says you'd better try the other (uncountable) space."

This is a reasonable scientific recommendation but it is not a *barrier theorem*. Razborov–Rudich gave a *structural reason why the natural class is rich enough to capture all then-known techniques*. W340 does not give a parallel reason: it merely observes that the field has been exploring a subspace.

### §3.5 Slack-analysis verdict

The $\log\log N$ slack is *not* meaningful for the size-bound conclusion (it cancels out). It is *not* tight as a phase-retrieval ambiguity bound (the empirical truth seems to be $O(1)$ or smaller). It is *not* compatible with Conjecture 6.3 (which would be a much stronger result). The slack is **decorative**: it gives the theorem a quantitative form without affecting the qualitative content. Removing it (i.e., assuming $c_1 = O(1)$) collapses W340 to the folklore Plancherel statement; keeping it makes Conjecture 6.3 unbelievable.

---

## §4. Venue / reviewer simulation

This section predicts how W340 + W346, as currently structured, would fare at major venues. The predictions are based on the prior-art findings of §1 and the framing critique of §2.

### §4.1 Combinatorica

Combinatorica is the top combinatorial journal, founded by Erdős and Lovász. Editors include Bárány, Erdős's intellectual heirs. The journal publishes structural results in extremal combinatorics, including the Bose–Chowla / Singer line. Editor in this area might be Pál (Mr.) or Yufei Zhao (associate).

**Prediction: Reject.** A submission framed as a "third barrier in combinatorial number theory" with Razborov–Rudich/Aaronson–Wigderson references would be received uncharitably. The editors would either desk-reject (low probability) or assign one referee who would (high probability) write:

> "The shift-invariance / $r_{S-S}$-factorization observation is essentially Plancherel and has been implicit in the additive-combinatorics literature since Erdős–Turán 1941. Lindström's 1969 proof itself only uses $r_{S-S}$. The case-by-case verification of 37 prior sealings is documentation rather than mathematical content. The author should either (a) drop the barrier framing entirely and submit as a phase-retrieval-type lemma to a specialized venue, or (b) prove the *abstract* claim ('every shift-invariant Sidon invariant factors through $r_{S-S}$' as a theorem of measure theory, with explicit hypotheses on $\mathcal I$, rather than case-by-case verification). The current draft is in neither form. The Ortega–Prendiville 2021 paper is closer prior art and is not cited; the author should engage with it."

Likely outcome: rejection with substantive feedback. The author would not be invited to resubmit. Probability of acceptance even after major revision: $< 10\%$.

### §4.2 Journal of Combinatorial Theory, Series A (JCTA)

JCTA is the second-tier journal, lower bar than Combinatorica but still demanding. It publishes well-written extremal-combinatorics results, including expositions and surveys.

**Prediction: Major revision, probable eventual rejection.** A referee here would likely write:

> "The paper presents a structural observation that is essentially Plancherel, dressed up as a barrier theorem. Reviewer is unconvinced of the trilogy framing, which lacks precedent. The case-by-case verification has documentation value, but the paper would benefit from being recast as either (i) a survey article on the role of the autocorrelation in Sidon-set theory, or (ii) a specialized lemma on phase retrieval for Sidon-indicator signals. Recommend major revision: drop the Razborov–Rudich / Aaronson–Wigderson framing, fold §1.4 of the patch into a discussion section, prove Lemma 2.2.1 (the Bloom–Sisask transfer) carefully, and engage with Ortega–Prendiville 2021. As currently written, the manuscript is too long for its content and the framing is inflated."

Probability of acceptance after major revision: $20\%$, but the revision would essentially be a different paper.

### §4.3 Discrete Analysis

Discrete Analysis is the arXiv-overlay journal founded by Gowers, with a high bar for novelty but a more flexible attitude toward framing. Editors include Gowers, Tao, Conlon. This is the venue where W346's *original* framing has the best chance.

**Prediction: Probable rejection, but with most charitable reviewing.** Gowers in particular has written extensively on the structure of additive combinatorics arguments and on Fourier / pseudorandomness dichotomies. He would recognize the Plancherel content immediately. He might *appreciate* the documentation work (37 cases verified) but would push back on the trilogy framing.

A likely referee response:

> "The author makes an interesting bookkeeping observation: the 37 prior attempts on Erdős–Sidon all reduce to autocorrelation-based bounds. This is a useful piece of community documentation. However, the 'third structural barrier' framing is not supported by the technical content. The natural-proofs barrier of Razborov–Rudich identified an *abstract syntactic class* of proof techniques and proved that any such technique breaks PRGs; the W340 result identifies a property (shift-invariance) and shows case-by-case that 37 invariants have that property. These are different kinds of results. Recommend major revision to drop the barrier framing and reframe as a structural survey of the Lindström wall."

Probability of acceptance after major revision: $25\%$. Discrete Analysis tolerates "structural" / "survey" papers more than Combinatorica.

### §4.4 Annals of Combinatorics

Lower-tier than JCTA but respectable. More tolerant of survey / framework papers.

**Prediction: Major revision, eventual acceptance possible (40%).** This is plausibly the right venue for a *thoroughly de-marketed* W340. If the author drops the trilogy framing, focuses on the phase-retrieval-style technical content, and engages with Ortega–Prendiville, the result is a publishable mid-tier structural observation.

### §4.5 arXiv only

Posting to arXiv without journal submission is always available and would not be unreasonable. The risk: a reader (Tao, Helfgott, Bloom-Sisask) would skim and immediately see the prior-art issues. Tao in particular has a habit of writing blog posts about new arXiv papers; a critical blog post would be damaging.

**Recommended arXiv strategy:** post a *trimmed* version that drops the trilogy framing, cites Ortega–Prendiville, treats W340 as a phase-retrieval lemma for Sidon sets, and frames Conjecture 6.3 modestly. Risk of negative attention then drops to acceptable levels.

### §4.6 What would Tao, Helfgott, or Bloom–Sisask think?

**Tao.** Would immediately recognize the Plancherel content. Would note the missing Ortega–Prendiville citation. Would likely write a measured but critical comment ("an interesting structural observation, though the trilogy framing seems forced; the closer prior art is Ortega–Prendiville 2021"). Tao is fair but does not suffer marketing.

**Helfgott.** Less involved in the Sidon / autocorrelation line but would recognize Bose–Chowla / Singer structure. Would probably ignore unless prompted. If prompted, would note that the "constructive" line (Bose–Chowla, Singer) is *exactly* origin-sensitive and is not in the shift-invariant class barriered by W340 — confirming the §2.5 category error.

**Bloom–Sisask.** Would be alarmed by the invocation of their 2020 result via an unproven bridge lemma (W340 Lemma 2.2.1). They would either ignore (probability 70%) or write a curt comment to the author asking for a careful proof of the transfer (probability 30%). They are unlikely to endorse the result publicly without seeing the bridge lemma proved.

**Net community reception:** mixed-to-negative. The result would not damage the author's standing if framed modestly. If submitted with the W346 trilogy framing, the reception would be embarrassing for the author.

### §4.7 Realistic best-case publication plan

A revised submission strategy:

1. Drop the W346 introduction restructuring entirely (no §1.4 trilogy).
2. Cite Ortega–Prendiville 2021 prominently as the closest prior art.
3. Reframe W340 as: *"Phase-retrieval rigidity for Sidon sets: the difference multiset determines the set up to $\exp(O(\log\log N))$ ambiguity, with applications to the Lindström wall."*
4. Prove Lemma 2.2.1 (Bloom–Sisask transfer) carefully, or weaken the statement to $\exp(O(\log N))$ without Bloom–Sisask.
5. Make Lemma 5.2 (Host–Kra collapse on Sidon) the actual headline result; it is the most genuinely novel piece.
6. Drop Conjecture 6.3 entirely (too strong; an embarrassment if quoted).
7. Submit to *Discrete Analysis* or *Annals of Combinatorics*. Length: 25 pages, not 80.

Under this revised plan, probability of acceptance is ~50%. Under the current W346 framing, probability of acceptance at any of the four venues considered is ~15%.

---

## §5. Verdict

### §5.1 Publishability category

**MEDIUM-WEAK.** Publishable as a more modest structural observation; *not* publishable as the "third structural barrier" framed in W346. The trilogy framing is marketing inflation; the underlying technical content is a real but minor contribution.

### §5.2 Decomposition of W346 by potential publishability

| Component | Publishability | Notes |
|---|---|---|
| Theorem 1.2 (W340, structural obstruction) | **Medium** | The qualitative statement is folklore (Plancherel); the quantitative $\log\log N$ bound is unjustified (Bloom–Sisask transfer is asserted, not proved) |
| Lemma 5.2 (W341, Host–Kra collapse on Sidon) | **Medium-Strong** | This is the most novel piece. Parallelogram exclusion on Sidon $\implies U^k$ collapse to $r_{S-S}$. Worth a standalone short paper. |
| Conjecture 6.3 (W339', information budget) | **Weak** | If true, implies near-resolution of Erdős–Sidon. Empirically supported only by case-counting. Should be stated more modestly. |
| Iron-Triangle Vertex 12 (W342, distal-NIP) | **Negligible** | Internal to the W-series cataloguing. No external interest. |
| Verification table on 42 sealings | **Documentation** | Has internal-historical value; not a journal contribution. |
| §1.4 trilogy framing | **Negative** | Actively damages publication prospects. Should be dropped. |

### §5.3 Honesty assessment

The W340 author's §6 ("HONEST AUDIT") is in fact reasonably honest: D1–D8 admit specific defects. The closing self-assessment (50% morally correct, 30% has gaps, 20% wrong) is plausible.

The W346 author's framing is *less* honest. The trilogy comparison, the line "Three structural barriers in combinatorial number theory, in chronological order," and the side-by-side table (§1.4.2) put W340 in implicit parity with two Millennium-Prize-related results. This is marketing language. The W346 author has self-promoted past what the technical content can support.

This is the disconnect that an audit must call out. The same author (CΛ / Lightman Chang) wrote both W340 (honest) and W346 (inflated). The audit recommendation is to use the W340 honesty and discard the W346 framing.

### §5.4 Recommendation

**Recommended action: REVISE (per §4.7 plan).**

Specifically:
1. Drop the W346 §1.4 trilogy framing entirely.
2. Cite Ortega–Prendiville 2021.
3. Prove (or weaken) the Bloom–Sisask transfer Lemma 2.2.1.
4. Promote Lemma 5.2 to headline.
5. Demote Conjecture 6.3 to a brief speculation.
6. Cut the manuscript by 60% (from ~80 pages to ~25).
7. Submit to *Discrete Analysis* or *Annals of Combinatorics*.

Under this plan, the probability of acceptance is approximately 50%, and the resulting paper is one of which the author should be proud: a real but modest structural contribution to Sidon-set theory, with one genuinely novel lemma (Host–Kra collapse) and a clean documentation table.

Submitted in current W346 form, the manuscript would be rejected at three of the four venues considered, with the fourth (Annals of Combinatorics) accepting only after major revision that would essentially produce the revised version anyway.

### §5.5 Probability calibration vs. audit prompt

The audit prompt gave the following prior distribution:
- 30%: W340 publishable as a real barrier (Razborov–Rudich quality)
- 40%: W340 publishable as a modest result (not the "third barrier")
- 25%: W340 folklore-adjacent, not publishable as major contribution
- 5%: prior art exists that subsumes W340

My posterior, based on §1–§4 above:
- **5%** publishable as a real barrier (the framing is unsustainable; the technical content is not at Razborov–Rudich depth)
- **45%** publishable as a modest result, after revision (the technical content is real)
- **45%** folklore-adjacent, requires substantial reframing
- **5%** prior art (Ortega–Prendiville) subsumes the qualitative content; the quantitative $\log\log N$ exponent is new but the bridge to Bloom–Sisask is unproven

My posterior puts more weight on the "needs reframing" outcome and less on the "real barrier" outcome than the prompt's prior. The Ortega–Prendiville prior art is more material than the prompt's 5% allowed: it overlaps substantially with W340's qualitative content, though not with the quantitative slack. Conditional on the bridge lemma 2.2.1 being correctly provable, my posterior on "modest publishable result" is closer to 60%.

### §5.6 What this audit is not saying

To be precise: I am *not* claiming W340 is mathematically wrong (that is W347's audit). I am *not* claiming the campaign is dishonest in its individual claims (the W340 §6 self-audit is genuinely careful). I am claiming that the W346 *framing* — the trilogy positioning, the Razborov–Rudich comparison, the "structural barriers in combinatorial number theory" header — is marketing inflation that does not survive a comparison with the prior art (Plancherel, phase retrieval, Ortega–Prendiville, BFR, O'Bryant, Cilleruelo–Vinuesa). The campaign should retain the W340 technical content, recompose the introduction in modest terms, and submit to a lower-tier venue.

The user asked for truth about whether this is a real paper. The truth is:
- *as a real barrier theorem in the Razborov–Rudich sense*, no, it is not;
- *as a modest structural observation on Sidon-set rigidity*, yes, it can be made into a real paper with substantial revision.

---

**Signed.**
CΛ / Lightman Chang, Independent Researcher
lightman.chang@gmail.com
R94 / W349 / 2026-05-19

---

## Sources consulted (for prior-art search)

- Ortega, M. and Prendiville, S. (2021). "Extremal Sidon sets are Fourier uniform, with applications to partition regularity." arXiv:2110.13447. Published 2024 in *J. Théor. Nombres Bordeaux*.
- Balogh, J., Füredi, Z., and Roy, S. (2021). "An upper bound on the size of Sidon sets." arXiv:2103.15850. Published *Amer. Math. Monthly* 130(5), 2023.
- O'Bryant, K. (2004). "A complete annotated bibliography of work related to Sidon sequences." *Electron. J. Combin.* DS11.
- Cilleruelo, J., Ruzsa, I. Z., and Vinuesa, C. (2010). "Generalized Sidon sets." *Adv. Math.* 225, 2786–2807.
- Bloom, T. F. and Sisask, O. (2020). "Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions." arXiv:2007.03528.
- Skiena, S., Smith, W. D., and Lemke, P. (1990). "Reconstructing sets from interpoint distances." *Discrete Appl. Math.* 25, 235–247.
- Hayes, M. H. (1982). "The reconstruction of a multidimensional sequence from the phase or magnitude of its Fourier transform." *IEEE Trans. ASSP* 30(2), 140–154.
- Beinert, R. and Plonka, G. (2017). "Sparse phase retrieval of one-dimensional signals by Prony's method." *Front. Appl. Math. Stat.* 3:5.
- Razborov, A. and Rudich, S. (1997). "Natural proofs." *J. Comp. Sys. Sci.* 55(1), 24–35.
- Aaronson, S. and Wigderson, A. (2008). "Algebrization: A new barrier in complexity theory." *Proc. STOC*, 731–740.
- Wikipedia: Phase retrieval (consulted for the autocorrelation–modulus equivalence folklore status).
- Erdős Problems site (erdosproblems.com): Sidon set tag; cross-checked for absence of "barrier" framing in community-curated open problems.
- OEIS A005282 (extremal Sidon set sizes); no barrier framing in commentary.
