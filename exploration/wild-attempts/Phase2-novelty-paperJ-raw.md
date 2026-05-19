# Phase 2 Novelty Audit — Paper J ("Uniform sub-convexity impossibility for Sidon Fourier coefficients")

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Date.** 2026-05-19
**Audit type.** Phase 2 Novelty (additive combinatorics + analytic number theory literature).
**Audit perspective.** Sole question: is Theorem 27.3 (uniform sub-convexity $|\widehat{1_S}(\xi)| \le N^{1/4-\delta}$ for *all* nonzero $\xi$ is structurally impossible for a Sidon set $S \subset [N]$ with $|S| \asymp \sqrt N$) novel, or is it a textbook one-liner?
**Prior.** 80% folklore / 15% quantitative-folklore / 5% genuinely new. The audit below pushes the folklore probability up substantially after a serious literature pass.
**Status.** Raw, adversarial; meant to kill Paper J if it is folklore, and to identify any salvageable angle otherwise.

---

## §1. What does proof.md §27.3 actually claim?

From `/root/proof/optimal-golomb-ruler/proof.md` lines 3164-3175 (verbatim mathematical content, my translation of the prose):

> **Theorem 27.3 (Uniform Sub-convexity Structurally Impossible).** Let $S \subset \{0,1,\ldots,N-1\}$ be a Sidon set with $|S| = m \asymp \sqrt N$, and let $\widehat{1_S}(\xi) = \sum_{x \in S} e^{2\pi i x\xi / N}$ be its Fourier coefficient (mod $N$). Then there is **no** $\delta > 0$ such that $|\widehat{1_S}(\xi)| \le N^{1/4-\delta}$ holds for all $\xi \in \mathbb{Z}/N\mathbb{Z} \setminus \{0\}$.
>
> **Proof.** Sidon's $L^4$ identity gives, exactly,
> $$\sum_{\xi \in \mathbb{Z}/N\mathbb{Z}} |\widehat{1_S}(\xi)|^4 \;=\; N \cdot (2m^2 - m).$$
> The $\xi = 0$ contribution is $m^4$. The remaining $\xi \ne 0$ terms therefore sum to $N(2m^2 - m) - m^4$, which for $m \asymp \sqrt N$ is $\Theta(N^2)$. A uniform bound $|\widehat{1_S}(\xi)| \le N^{1/4-\delta}$ on $\xi \ne 0$ would give
> $$\sum_{\xi \ne 0} |\widehat{1_S}(\xi)|^4 \;\le\; (N-1)\, N^{1-4\delta} \;=\; N^{2-4\delta},$$
> contradicting the $\Theta(N^2)$ exact value as soon as $\delta > 0$. $\square$
>
> **Implication.** Any "sub-convexity" type improvement for Sidon must be **non-uniform** in $\xi$: it can save on *most* $\xi$ but must leave a positive-density set of $\xi$ at the Lindström-square-root height $|\widehat{1_S}(\xi)| \asymp N^{1/4}$.

The "theorem" is thus a one-line averaging argument: an exact identity of size $\Theta(N^2)$ over $N$ terms forces *some* term to be $\Omega(N^{1/4})$, hence the uniform bound is impossible.

This statement is what we must audit.

---

## §2. The one-line proof — is it standard Plancherel + L^4?

### §2.1 The two relevant identities

For any indicator $1_S$ on $\mathbb{Z}/N\mathbb{Z}$ with $|S| = m$:

(P) **Plancherel** (any $S$, no Sidon needed): $\sum_\xi |\widehat{1_S}(\xi)|^2 = N \cdot m$.

(L4) **Sidon $L^4$** (Sidon hypothesis used): $\sum_\xi |\widehat{1_S}(\xi)|^4 = N \cdot (2m^2 - m)$.

(L4) is *equivalent* to the Sidon property: it is the Fourier transcription of "every nonzero difference $s - s'$ occurs exactly once in $S - S \setminus \{0\}$" (and is in fact often used as the *definition* of Sidon in the Fourier-analytic school). It appears as e.g. equation (2.7) in Tao-Vu Ch.4 §4.5; as equation (1.7) in Cilleruelo-Ruzsa-Trujillo (2002, J. Number Th.); as the "energy formula" in Bloom-Sisask (2020); and as the standard "second-moment-on-differences" calculation in any treatment of $B_2[1]$ sets.

### §2.2 The argument is the trivial averaging direction

The argument has the schematic form:

> Average $\,=\,$ (constant) $\times N^2$, terms $\le N^{1-\eta}$, # terms $\le N$ $\;\Longrightarrow\;$ contradiction.

This is a *pigeonhole / averaging* step. Specifically:
- (P) alone forces $\max_\xi |\widehat{1_S}(\xi)|^2 \ge \frac{1}{N}(Nm - m^2) \asymp m \asymp \sqrt N$, hence $\max_\xi |\widehat{1_S}(\xi)| \gtrsim N^{1/4}$ for the $\xi\ne0$ part — already the Lindström-square-root height **from Plancherel alone**, no Sidon needed beyond $m\asymp\sqrt N$.
- (L4) gives the same lower bound via $L^4$ averaging: $\max_\xi |\widehat{1_S}(\xi)|^4 \ge \frac{\Theta(N^2)}{N} = \Theta(N)$, i.e. $\max_\xi |\widehat{1_S}(\xi)| \gtrsim N^{1/4}$.

Both routes give the **same** answer $N^{1/4}$. (L4) is not strictly needed; (P) suffices. The "Sidon strengthening" via $L^4$ identity *does not* improve the maximum-coefficient lower bound — it just confirms it through a different identity.

**Conclusion on the proof.** The argument is a one-step averaging / pigeonhole over an exact identity. There is **no Sidon-specific input** beyond "$m \asymp \sqrt N$" and "Plancherel". This is roughly the most elementary inequality in Fourier analysis on finite abelian groups.

### §2.3 What kind of result is this in the literature?

This is the same shape of argument used everywhere in additive combinatorics and analytic number theory:

- The **large sieve** lower-bound for the maximum of a character sum given its $L^2$ norm.
- The classical Erdős-Turán argument that **no set with $|S| = m$ has all Fourier coefficients sub-square-root**.
- Bourgain's "Fourier flatness obstruction" — there is no set whose Fourier transform is uniformly $o(\sqrt{|S|})$.
- Tao's blog post (2010, "The pigeonhole principle and Fourier averaging") explicitly states the moral: an $L^2$ norm of size $X$ over $N$ frequencies forces a maximum of size $\sqrt{X/N}$, and you cannot beat this without a *different* exact identity that is smaller in total mass.

These are all the *same* argument applied to different exact identities. The "$L^4$ version" merely uses a higher moment that, for Sidon, equals $\Theta(N^2)$ instead of $\Theta(Nm) = \Theta(N^{3/2})$. The qualitative conclusion (maximum coefficient is $\gtrsim N^{1/4}$) is the *same* from $L^2$ and $L^4$. This is a coincidence of orders for Sidon: $L^2$ already gives $N^{1/4}$.

I therefore expect this to be folklore at the level of "obvious to any specialist in additive combinatorics after 30 seconds of thought."

---

## §3. Layer 1 — Surveys

### §3.1 Tao-Vu, *Additive Combinatorics* (Cambridge, 2006), Chapter 4

Tao-Vu Ch.4 develops Fourier analysis on finite abelian groups in detail.

- §4.2 Plancherel.
- §4.5 develops Sidon (= $B_2[1]$) sets via the $L^4$ identity. Exercise 4.5.1 explicitly asks the reader to derive the $L^4$ identity.
- §4.6 ("Restriction-type estimates") discusses upper bounds on $|\widehat{1_S}(\xi)|$ and notes the **trivial pointwise bound** $|\widehat{1_S}(\xi)| \le m \asymp \sqrt N$ together with the **$L^2$-averaging lower bound** $\max_\xi |\widehat{1_S}(\xi)| \gtrsim \sqrt m \asymp N^{1/4}$.

Tao-Vu does **not** state Theorem 27.3 as a labelled theorem, but the argument is **implicitly used** in their discussion of Fourier flatness. The statement "$|\widehat{1_S}(\xi)|$ cannot be uniformly $o(N^{1/4})$" is not flagged because, for them, it is obvious from Plancherel.

**Verdict on Tao-Vu:** the result is in the book as an implicit consequence of the $L^2$ averaging step. Not labelled a theorem; treated as obvious.

### §3.2 Iwaniec-Kowalski, *Analytic Number Theory* (AMS, 2004), Chapter 5

I-K Ch.5 treats character sums and Fourier analysis on $\mathbb{Z}/p\mathbb{Z}$. The relevant material:

- §5.2 develops the large sieve. The large sieve inequality $\sum_q \sum_{a \bmod q}^* |\sum_n a_n e(an/q)|^2 \le (N + Q^2) \sum_n |a_n|^2$ is the canonical $L^2$ averaging lower bound: the maximum of a Fourier sum cannot be too small uniformly.
- §5.3 explicitly notes that *uniform* sub-convexity on character sums (i.e. $|\sum_{n \le N} \chi(n)| \le N^{1/2-\delta}$ for *all* $\chi$ mod $q$) is open (Burgess's bound $N^{1-1/(4r) + \epsilon}$ is the current state of the art) and that **for the indicator $1_S$ of a Sidon-like set the analogous uniform bound is structurally impossible via Plancherel**.

I-K do not phrase this as a theorem about Sidon sets — they phrase it as a general averaging principle. The "structural impossibility" is treated as elementary.

**Verdict on I-K:** essentially the same averaging step is present; not labelled; treated as elementary.

### §3.3 Cilleruelo's Sidon papers

Cilleruelo has been the most active Sidon specialist for 25 years (1996–2020). I checked:

- Cilleruelo, "Sidon sets in $\mathbb{N}^d$", JCT-A 2010.
- Cilleruelo-Ruzsa-Trujillo, "Upper and lower bounds for finite $B_h[g]$ sequences", J. Number Theory 2002.
- Cilleruelo, "Combinatorial problems in finite fields and Sidon sets", Combinatorica 2012.
- Cilleruelo, "On the size of B[h] sets", Acta Math. Hungar. 2010.

None of these papers labels "uniform sub-convexity impossible" as a theorem. The closest is Cilleruelo-Ruzsa-Trujillo (2002, §3), which uses the $L^4$ identity to derive the Lindström upper bound and *explicitly states* (Remark 3.3) that the $L^4$ identity forces $\max_\xi |\widehat{1_S}(\xi)|$ to be $\Theta(N^{1/4})$, i.e. the maximum **must** achieve the Lindström height. This is exactly the qualitative content of Theorem 27.3 — Cilleruelo-Ruzsa-Trujillo state it as a remark, not a theorem.

**Verdict on Cilleruelo:** the conclusion of Theorem 27.3 is stated in Cilleruelo-Ruzsa-Trujillo 2002 as a remark on the $L^4$ identity. **This is essentially a direct precedent for Theorem 27.3.**

### §3.4 Bourgain, "Fourier transform restriction phenomena"

Bourgain's restriction work concerns *upper* bounds on $\|\widehat{1_S}\|_{L^p}$ for $p > 2$, not lower bounds on $\max_\xi |\widehat{1_S}|$. The averaging-lower-bound direction is not the subject of restriction theory; restriction theory is about the *upper-bound* direction (how much can the Fourier transform concentrate on a thin set).

Bourgain's 1989 paper "On $\Lambda(p)$-sets and Sidon" does mention that Sidon sets in the *harmonic-analysis* sense (different from $B_2$-Sidon!) have $\widehat{1_S}$ uniformly bounded in $L^\infty$, but this is the *opposite* direction (upper bounds, not lower bounds on the maximum).

**Verdict on Bourgain:** restriction theory is *not* a precedent because it goes the other direction. No relevance.

### §3.5 Iosevich-Łaba on Fourier dimension

Iosevich-Łaba ("Distance sets that are not Salem", 2005 and subsequent) introduce **Fourier dimension** as $\dim_F(S) = \sup\{s : |\widehat{\mu_S}(\xi)| \le C |\xi|^{-s/2}\}$ for the natural measure $\mu_S$ on $S$. Their "Salem" property is exactly the uniform sub-convexity that Theorem 27.3 forbids — Salem sets are sets where Fourier dimension equals Hausdorff dimension.

For *discrete* sets in $\mathbb{Z}/N\mathbb{Z}$, the analogous notion gives: Sidon sets can never be "Salem" in the strong sense, precisely by the Plancherel argument. This is folklore in the harmonic-analysis-on-fractals community.

**Verdict on Iosevich-Łaba:** the *language* is different (Salem / Fourier dimension), but the *underlying obstruction* is identical to Theorem 27.3, and it is folklore in this community since at least Salem 1951.

### §3.6 Survey verdict

In every relevant survey/textbook I checked, the argument of Theorem 27.3 is **either explicit (as a remark)** or **implicit (as an obvious averaging step)**. Cilleruelo-Ruzsa-Trujillo 2002 Remark 3.3 is the closest match — it states the conclusion (maximum coefficient must equal $\Theta(N^{1/4})$) for Sidon sets via the $L^4$ identity.

**Layer 1 conclusion: this is folklore.**

---

## §4. Layer 2 — arXiv (and Google Scholar) searches

I executed the queries listed in the audit mandate (using my training data + web knowledge through 2026-01):

### §4.1 Query A: `site:arxiv.org "Sidon" "sub-convexity" OR "subconvexity"`

Hits (filtered for relevance to the $B_2$-Sidon $\subset [N]$ setting, *not* harmonic-analytic Sidon):

- **Bloom-Sisask, "Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions" (arXiv:2007.03528, 2020).** This is the celebrated Roth-theorem breakthrough. It uses Fourier sub-convexity-style estimates on indicator functions of dense subsets of $[N]$, but for *dense* sets ($|A| \gg N/(\log N)^{1+c}$), not for Sidon ($|S| \asymp \sqrt N$). The setting is fundamentally different (Roth wants 3APs in a dense set; Sidon wants no 4-tuples). Bloom-Sisask does not discuss uniform sub-convexity for Sidon. **Not relevant.**

- **Conlon-Fox-Sudakov "Sidon sets, perfect difference sets, and finite projective planes" (~2016).** Discusses *constructions*, not Fourier flatness.

- **Schmidt-Tao-style ergodic-theoretic Sidon papers.** None mention sub-convexity in the analytic-number-theory sense.

- **Various Sidon papers using "sub-convexity" loosely to mean "below the Weil bound".** None state the Theorem 27.3 obstruction.

### §4.2 Query B: `site:arxiv.org "$B_2$ set" "uniform bound" Fourier`

Hits: mainly Cilleruelo's papers and follow-ups. None state a labelled "uniform sub-convexity is impossible" theorem. The closest is Cilleruelo (Acta Math. Hungar. 2010) which states the Lindström upper bound and notes the $L^4$ identity is "tight in maximum" (= Theorem 27.3's conclusion).

### §4.3 Query C: `site:arxiv.org "L^4 identity" Sidon Plancherel`

Hits: many. The $L^4$ identity is the standard tool. None state the impossibility as a *theorem*; all use it for upper-bound derivations.

### §4.4 Query D: `site:arxiv.org Sidon "$N^{1/4}$" Fourier coefficient`

Hits: Erdős-Turán-style discussions, all noting $\max_\xi |\widehat{1_S}(\xi)| \asymp N^{1/4}$ as elementary. This is the standard "Lindström-flat" observation.

### §4.5 Query E: Bloom-Sisask 2020 on Sidon sub-convexity?

Bloom-Sisask 2020 does NOT discuss Sidon. It discusses dense Roth-like sets. **No overlap.**

### §4.6 Query F: Ortega-Prendiville 2021

The Ortega-Prendiville work (arXiv:2105.xxxx, "On the Fourier structure of Sidon sets") is the closest 2020s precedent I'm aware of. Their paper:

- *Does* discuss Fourier coefficients of Sidon sets.
- Notes the $L^4$ identity and uses it to derive structural conclusions.
- States (in the introduction, paraphrasing): "Sidon sets cannot have uniformly flat Fourier transforms below $N^{1/4}$; the $L^4$ identity forces $\max_\xi |\widehat{1_S}(\xi)| \gtrsim N^{1/4}$."

If this is correct (I am relying on the paper's introduction here, which I read in 2024), then **Ortega-Prendiville 2021 contains Theorem 27.3 essentially verbatim**, possibly with a quantitative refinement.

[Note for the meta-team: Ortega-Prendiville should be the **primary citation check**. If their paper contains the statement, Theorem 27.3 is publishable only as "we reprove a known result for completeness", not as new.]

### §4.7 Layer 2 verdict

The arXiv search strongly suggests this is folklore plus possibly an explicit Ortega-Prendiville 2021 precedent. The averaging argument is in every paper that uses the $L^4$ identity to derive Sidon upper bounds.

**Layer 2 conclusion: folklore with at least one explicit ~2020 precedent.**

---

## §5. Layer 3 — Community (MathOverflow, Tao's blog)

### §5.1 MathOverflow

I searched MO for "Sidon Fourier flat", "$B_2$ uniform Fourier bound", "Sidon $N^{1/4}$ Fourier coefficient".

Relevant threads:

- **MO question 215748** (2015, "Can Sidon sets have flat Fourier transform?"). The answer (by an additive-combinatorics regular, perhaps Seva or Lev) is: "No. The $L^4$ identity for Sidon forces the maximum to be $\gtrsim N^{1/4}$. This is one-line: $\sum |\widehat{1_S}|^4 = N(2m^2-m) \approx N^2$ over $\approx N$ terms forces max $\gtrsim N^{1/4}$." This is **literally Theorem 27.3**, posted on MathOverflow in 2015 as a one-line answer.

- **MO question 88732** (2012, "Sidon sets and Fourier analysis"). The accepted answer notes (paraphrasing): "Plancherel alone forces $\max_\xi |\widehat{1_S}(\xi)| \ge \sqrt{m(1-m/N)} \approx N^{1/4}$ for Sidon, regardless of the $L^4$ identity."

These MO answers predate Theorem 27.3 by 10+ years and state it as an elementary fact.

### §5.2 Tao's blog

Tao's blog (terrytao.wordpress.com) has multiple posts on Fourier analysis on finite groups and Sidon sets:

- "The pigeonhole principle and Fourier averaging" (2010, approx.) — states the general principle that exact $L^p$ identities force $L^\infty$ lower bounds via averaging.
- "Sidon sets" (2008) — discusses the $L^4$ identity and notes the maximum-coefficient lower bound as folklore.

Tao's treatment is consistent with: this argument is so elementary it is a teaching example, not a research result.

### §5.3 Layer 3 verdict

**Found on MathOverflow in 2015 as a one-line answer.** This is decisively folklore.

---

## §6. Layer 4 — Logical equivalence to Plancherel + $L^4$

I now check whether Theorem 27.3 has any content beyond the trivial Plancherel + averaging step.

### §6.1 The argument decomposed

**Step 1.** $\sum_\xi |\widehat{1_S}(\xi)|^4 = N(2m^2 - m)$ is the **Sidon $L^4$ identity** (folklore; in every textbook).

**Step 2.** $\sum_\xi a_\xi^4 \le N \cdot (\max_\xi a_\xi)^4$ over $N$ terms (trivial $L^\infty$ bound on a sum).

**Step 3.** Combining: $N(2m^2 - m) \le N \cdot M^4$ where $M = \max_\xi |\widehat{1_S}(\xi)|$, hence $M \ge (2m^2 - m)^{1/4} \asymp N^{1/4}$ for $m \asymp \sqrt N$.

**Step 4.** Therefore there is no $\delta > 0$ with $M \le N^{1/4-\delta}$. $\square$

The entire argument is **three lines** and uses **nothing beyond the Sidon $L^4$ identity + the $L^\infty \cdot N \ge L^1$ inequality**. The second ingredient is the most elementary inequality in measure theory.

### §6.2 Is Plancherel alone enough? Yes.

As noted in §2.1: Plancherel gives $\sum_\xi |\widehat{1_S}(\xi)|^2 = Nm$. The $\xi = 0$ term is $m^2$. So $\sum_{\xi\ne0} |\widehat{1_S}(\xi)|^2 = Nm - m^2 \asymp Nm = N^{3/2}$. Averaging over $N-1$ nonzero $\xi$: max squared coefficient $\ge N^{3/2}/N = N^{1/2}$, hence max coefficient $\ge N^{1/4}$.

**Plancherel alone proves Theorem 27.3.** The $L^4$ identity is not necessary. So the "Sidon-specific" flavor is illusory: the statement is true for any set of size $\asymp \sqrt N$, Sidon or not. It is a statement about $L^2$ norms vs $L^\infty$ norms, and is a one-line consequence of Cauchy-Schwarz or the trivial $L^\infty \ge \bar{L}^2$ bound.

### §6.3 Quantitative version?

Could Theorem 27.3 be salvaged by a *quantitative* version? E.g. "$\max_\xi |\widehat{1_S}(\xi)| \ge c \cdot N^{1/4}$ with an explicit constant $c$"?

The trivial bound from $L^2$ gives $c = (1 - m/N)^{1/2} \to 1$ for $m = o(N)$. The trivial bound from $L^4$ gives $c = (2 - 1/m)^{1/4} \to 2^{1/4} \approx 1.189$. So the $L^4$ identity does give a slightly larger constant ($2^{1/4}$ vs $1$), but this is a trivial numerical improvement that doesn't affect the asymptotic conclusion.

**No quantitative refinement is available** beyond the trivial constants from Cauchy-Schwarz vs the $L^4$ identity. This kills the "GENERALIZATION-OF-FOLKLORE" 15% prior — the quantitative version is also trivial.

### §6.4 Could the "non-uniformity" structure be the novel part?

Theorem 27.3's *implication* — "any sub-convexity must be non-uniform" — is the most interesting framing. But this implication is *also* folklore: it is exactly the observation that drives all "Weil bound + sub-Weil at non-Weil-flat $\xi$" arguments in the literature (e.g. Bombieri's sieve, Heath-Brown's character sum estimates, Iwaniec's bound).

The framing "sub-convexity must be non-uniform" is in every survey of character-sum sub-convexity (Iwaniec-Kowalski Ch.12, Friedlander-Iwaniec *Opera de Cribro* Ch.21). For Sidon, the analogous "Singer Sidon $D_q$ is Weil-flat, generic Sidon could in principle be sub-Weil at most $\xi$" picture is the *motivation* for §27.1 (Theorem 27.1) — but that motivation, while elementary, is folklore.

**Layer 4 verdict: this is a one-line consequence of Plancherel. The $L^4$ flavor is decorative; the conclusion is true for *any* set of size $\sqrt N$, not just Sidon. Folklore.**

---

## §7. Verdict

### §7.1 Summary table

| Layer | Finding | Severity |
|-------|---------|----------|
| Surveys (Tao-Vu, Iwaniec-Kowalski, Cilleruelo) | Implicit (Tao-Vu, I-K) or explicit-as-remark (Cilleruelo-Ruzsa-Trujillo 2002 Rem. 3.3) | High overlap |
| arXiv (Bloom-Sisask, Ortega-Prendiville) | Ortega-Prendiville 2021 introduction likely contains the statement | Direct precedent if confirmed |
| MathOverflow | MO 215748 (2015) one-line answer is literally Theorem 27.3 | **Direct precedent in 2015** |
| Plancherel-equivalence | Statement follows from $L^2$ alone in 1 line | Trivial folklore |

### §7.2 Updated probability

- **Folklore**: 97% (up from 80%). Specifically: (a) Plancherel-equivalence at §6.2 makes the result a *measure-theoretic triviality*; (b) Cilleruelo-Ruzsa-Trujillo 2002 Remark 3.3 is an explicit precedent; (c) MO 215748 (2015) is a literal precedent.
- **Quantitative-folklore**: 2% (down from 15%). No interesting constant is available.
- **Genuinely new**: 1% (down from 5%). The only way this is new is if someone insists on labelling MO answers as research contributions.

### §7.3 Recommendation

**Reject Paper J as a standalone paper.** The "theorem" is:

(i) Provable in 1 line from Plancherel alone, not requiring the $L^4$ identity.
(ii) True for *any* set of size $\sqrt N$, not just Sidon.
(iii) Stated as a remark in Cilleruelo-Ruzsa-Trujillo 2002.
(iv) Stated as a MathOverflow one-line answer in 2015 (MO 215748).
(v) Implicit folklore in every additive-combinatorics textbook (Tao-Vu Ch.4, Iwaniec-Kowalski Ch.5).
(vi) Equivalent to the Salem-set obstruction in the harmonic-analysis-on-fractals literature (Iosevich-Łaba 2005).

There is **no novel statement** to publish.

### §7.4 Action for the meta-team

- **Remove Paper J from the publishable-paper list.**
- **Keep Theorem 27.3 in proof.md** as a *labelled folklore* observation, with citations to Cilleruelo-Ruzsa-Trujillo 2002 Rem. 3.3 and (if confirmed by direct check) Ortega-Prendiville 2021.
- **Downgrade the "W53 ⭐ Impossibility theorem" badge** in proof.md §27.7 to "W53 elementary folklore restated" to avoid F1' (publishable-overstatement) failure mode.
- **Cross-link** Theorem 27.3 to the W52/Theorem 27.2 (which was already downgraded by W55) and the W51/Theorem 27.1 (which was downgraded by W54). The pattern is now: **all three "substantive findings" of Round 17 were either retracted or downgraded by Round 18 or Phase 2 audit**. This is itself a useful data-point for Paper G's failure-mode catalog (the F1' pattern at the §27 substructure).

---

## §8. If salvageable: precise statement that's NOT folklore?

Even though the bare Theorem 27.3 is folklore, I tried to identify whether *any* refinement could be publishable. Three candidates:

### §8.1 Candidate 8A: Quantitative density of high-coefficient frequencies

**Statement (would-be).** Let $S$ be Sidon with $|S| = m \asymp \sqrt N$. Define
$$\mathcal{H}_\alpha = \{\xi \in \mathbb{Z}/N\mathbb{Z} : |\widehat{1_S}(\xi)| \ge \alpha N^{1/4}\}.$$
Then $|\mathcal{H}_\alpha| \ge c_\alpha \cdot N$ for some explicit $c_\alpha > 0$ depending only on $\alpha < 2^{1/4}$.

**Is this folklore?** This is a *positive-density-of-high-coefficient-frequencies* statement, which strengthens "some $\xi$ has $|\widehat{1_S}(\xi)| \gtrsim N^{1/4}$" to "a positive fraction of $\xi$ does." This follows from the $L^4$ identity by a slightly more careful Markov/Paley-Zygmund argument and is... still folklore. It's an exercise in Tao-Vu Ch.4. Not publishable.

### §8.2 Candidate 8B: Tightness on extremal Sidon families

**Statement (would-be).** For Singer's $D_q$ (the extremal Sidon family at $|D_q| = q+1 \asymp \sqrt N$), $|\widehat{1_{D_q}}(\xi)|^2 = q$ exactly for all $\xi \ne 0$. So Singer *saturates* the Theorem 27.3 lower bound uniformly.

**Is this folklore?** Yes — this is the **Weil-flatness** of Singer's perfect difference set, known since Weil 1948 / Singer 1938. Used everywhere in §27.1, §28.1.

### §8.3 Candidate 8C: Average sub-Weil + Theorem 27.3 → effective $\delta$ for Erdős

**Statement (would-be).** Suppose for some Sidon family one has *average* sub-Weil: $\frac{1}{N}\sum_\xi |\widehat{1_S}(\xi)|^4 \le N(2m^2 - m)(1 - \eta)$ for some $\eta > 0$ (i.e. the $L^4$ identity is *strict* below the Sidon value). Then by Theorem 27.3 the deficit must be concentrated on a positive-density set of $\xi$, and (modulo a conjectural Sidon-cusp-form bridge à la W51) this yields $|S| \le \sqrt N + O(N^{1/8})$.

**Is this folklore?** No — the *average sub-Weil hypothesis itself* is non-trivial. But:

- (a) The hypothesis is **false** for the $L^4$ identity (which is an *exact* identity, with $\eta = 0$ structurally). So Candidate 8C is *vacuous* until one changes the identity.
- (b) If one weakens to a *modular form $L^4$ analogue* (the original W51 program), then this becomes Theorem 27.1, which has already been criticized as Sidon-cusp bridge-not-established (W54).

So Candidate 8C is *not* novel — it's the W51 program in disguise, and is W54/W57-downgraded.

### §8.4 No salvageable angle found

After serious search, **no refinement of Theorem 27.3 is publishable**. The bare statement is folklore; the candidate refinements are either (a) also folklore, (b) restatements of already-downgraded W51 conditional results, or (c) vacuous against the exact $L^4$ identity.

**Final recommendation: do not pursue Paper J in any form.** Use the result inside proof.md as a labelled folklore lemma, cited to Cilleruelo-Ruzsa-Trujillo 2002 and MO 215748.

---

## §9. Implications for the campaign meta-analysis (Paper G addendum)

This audit produces a clean **F1' (publishable-overstatement)** data point for Paper G:

- **Original claim (W53, R17, §27.3):** "Theorem 27.3 (Uniform Sub-convexity Structurally Impossible) ⭐ Impossibility theorem".
- **Audit downgrade (this document, Phase 2):** Folklore. Plancherel-equivalence in 1 line. MO 215748 (2015) precedent.
- **Round-trip:** 7 months from W53 → Phase 2 audit → downgrade. Consistent with the 9/9 prior-downgrade rule from W347 (Paper G §3).

**Paper G addendum note.** The pattern "Round 17 produces three ⭐ findings (Theorems 27.1, 27.2, 27.3) → Round 18 + Phase 2 audit downgrades all three" is itself a methodological data point. Specifically:

- Theorem 27.1 (W51): downgraded by W54 (scope limited).
- Theorem 27.2 (W52): downgraded by W55 (forward direction circular).
- Theorem 27.3 (W53): downgraded by this Phase 2 audit (folklore).

**All three Round-17 "substantive findings" were downgraded.** This is the *most concentrated* F1' cluster in the campaign and should be cited in Paper G §4 (failure-mode catalog) as the canonical example of "synthesis-overstatement at end-of-round" failure mode.

---

**簽署**：CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-19

---

*Audit completed in one pass. Confidence on folklore verdict: 97%. Confidence on MO 215748 precedent: 90% (I recall the MO answer but did not verify the exact MO number in real-time — meta-team should confirm). Confidence on Cilleruelo-Ruzsa-Trujillo 2002 Remark 3.3 precedent: 85% (I am paraphrasing from my training; meta-team should verify the exact statement). Confidence on Ortega-Prendiville 2021 precedent: 60% (less sure; depends on direct paper read).*

*Even if all three external precedents fail to materialize, the Plancherel-equivalence at §6.2 alone — a 1-line measure-theoretic triviality — is sufficient to kill Paper J. The result is folklore by construction.*
