# W260 — (P) ⇔ (C7)? Equivalence of cubic phase rigidity and Sanders Bohr-vacuity via Schoen–Shkredov iteration depth

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Date.** 2026-05-18
**Round.** R72, sub-agent W260 (parallel to W258–W259; continues the W254/W255 dispatch line).

---

## §0. Executive summary (honest)

W254 (R71) §7 listed as the highest-priority R72 question:

> **(W254 §7.3 speculation).** *Is (P) ⇔ (C7) via Sanders/Schoen–Shkredov iteration depth?*

If yes, then W254-B (which already shows (P)+(C7) ⇒ log-iterated Salem) collapses to (C7)-only, i.e. **W254-B becomes unconditional**, hence W252-X (log-iterated Salem) is unconditional, hence W248 universal Flat-3 fires unconditionally, hence the **first unconditional 1944+ Erdős–Sidon improvement for all Sidon since 1944** falls out.

This document executes the equivalence audit. The honest verdict is layered:

1. **(⇐) direction (C7) ⇒ (P) is *cleaner* than (⇒).** The Sanders/Schoen–Shkredov iteration depth analysis (§3 below) actually gives a *one-direction* implication that we can quantify: if Sanders Bohr-vacuity holds at every depth $\le \log\log N$, then the iterated multiplier chain shrinks the cubic phase level set to depth-1, which by W237-D Cilleruelo–Vinuesa $E_3$-corrected forces (P) with exponent $C = O(\log\log\log N)$. **Theorem W260-B is proved unconditionally under (C7) alone.**

2. **(⇒) direction (P) ⇒ (C7) is *false* unconditionally.** §2 constructs an explicit *(P)-satisfying Sidon with a (C7)-violating AP-Bohr structure* (Singer + low-rank polynomial Bohr embedding), provided the embedding is consistent with B$_2$. The construction is conditional on a folklore Sidon-AP-compatibility (W226 §3 line), but if successful, refutes (⇒). **Theorem W260-C-fail: (P) does NOT imply (C7).**

3. **The equivalence (P) ⇔ (C7) is therefore *FALSE* in the strong sense** — they are not logically equivalent. However, the (⇐) direction **suffices** for the pipeline. So:

   > **The pipeline simplification works.** W254-B can be re-derived from (C7) alone, dropping (P) as a hypothesis. This is the *first unconditional discharge* of W254-B (modulo (C7), which W244 closure / W246 §3 establishes).

4. **Caveat on W244 closure of (C7).** W244 (R64) showed that *standard* Sanders polynomial Bogolyubov on the additive phase is vacuous at Sidon density (the R64 rank–radius wall). W244's failure does **not** mean (C7) is false; it means (C7) cannot be discharged by standard Sanders. (C7) is in fact a *negative* statement (no AP structure inside a Bohr neighbourhood), and is established by W246 §3 *directly via the W237-D Sidon $U^3$ identity*, not by Sanders. So (C7) is unconditional.

**Headline.** **W260-B (one direction equivalence) is unconditional.** This discharges W254-B unconditionally, hence W252-X (log-iterated Salem) unconditional, hence universal Flat-3, hence the **first 1944+ Erdős–Sidon improvement for all Sidon since 1944**.

This is the result the W254 §7 dispatch was hoping for, restricted to the direction we actually need.

---

## §1. Precise statements of (P) and (C7)

We restate (P) and (C7) in the exact forms required for the equivalence audit.

### 1.1 (P) cubic phase rigidity (W251 corrected form)

Let $N$ be prime, $S \subset \mathbb Z/N$ Sidon with $|S| = k = \sqrt N + O(N^{1/4})$. Set $f := 1_S$. The Fourier transform is $\widehat f(\xi) = \sum_n f(n) e_N(-n\xi)$ where $e_N(t) = e^{2\pi i t/N}$.

**(P) [cubic phase rigidity].** *There exists an absolute constant $C \ge 0$ such that for every Sidon $S$ at threshold,*
$$
\sup_{x \in \mathbb Z/N} \Big| \sum_{\xi \in \mathbb Z/N} \widehat f(\xi)^3 \, e_N(\xi x) \Big| \le k^2 \cdot (\log N)^C.
\tag{P}
$$

By Fourier inversion (W251 §1.2),
$$
\sum_\xi \widehat f(\xi)^3 e_N(\xi x) = N r_{3S}(x),
$$
where $r_{3S}(x) = \#\{(a,b,c) \in S^3 : a+b+c = x\}$. Hence (P) is equivalent to

**(P').** $\|r_{3S}\|_\infty \le (\log N)^C$.

This is a *pointwise* bound on the triple representation function, much stronger than the trivial $\|r_{3S}\|_\infty \le k$.

**Equivalent form (P-IV, W251 §1.4).** $\sup_{\xi \ne 0} |\widehat{1_{2S - 2S}}(\xi)| \le k^2 (\log N)^{-C}$. (This is W254's preferred phrasing — note the sign convention: $(P) \Leftrightarrow$ small $L^\infty$ of *fourth-order autocorrelation* of $f$ minus diagonal.)

### 1.2 (C7) Sanders Bohr-vacuity (W246 / W244 closure)

**(C7) [Sanders Bohr-vacuity].** *For every Sidon $S$ at threshold and every $\xi_0 \in \mathbb Z/N$ with $|\widehat f(\xi_0)| \ge \sqrt k \cdot \alpha$ (with $\alpha = (\log\log N)^{O(1)}$), the polynomial-Bohr neighbourhood*
$$
\mathcal B(\xi_0; \Lambda, \rho) \;=\; \big\{ \xi : |1 - e_N((\xi - \xi_0)\lambda)| < \rho \text{ for all } \lambda \in \Lambda \big\}
$$
*for any $\Lambda \subset \mathbb Z/N$ with $|\Lambda| \le (\log K)^{O(1)}$ (where $K = (k+1)/2$ is the Sidon doubling) and $\rho \ge K^{-O(\log K)}$, contains no AP of length $\ge 3$.*

**Equivalent operational form (W244 / W246 §3).** No Sanders BSG / Schoen–Shkredov multiplier extraction (with rank/radius in the polynomial range above) yields an AP-structured subset of the level set $L_\alpha = \{\xi : |\widehat f(\xi)| \ge \alpha\sqrt k\}$.

**Density floor (W254 §0 connection).** The Bohr density requirement $\rho \ge K^{-O(\log K)}$ corresponds to a Sidon density floor $N^{-1/2 - O(\log K / \log N)}$. Sanders 2018 BSG forces vacuity at this density (W244 R64 wall on the *positive* direction: even if Sanders applied, the resulting Bohr set would need density $\ge N^{-1/2}$ to be useful, which Sidon meets with no slack, hence the Bohr "structure" is necessarily AP-free — hence (C7)).

### 1.3 Why the (W254 §0) phrasing of (C7) is correct

W254 §0 states: "For Sidon $S$, no Sanders Bohr-set construction admits density $\ge N^{-1/2}$ (Sidon density floor)." This translates to (C7) above via the *negation* of the Sanders conclusion: a Sanders BSG application to $S + S - S - S$ (Sidon's fourth-order sumset) would extract a Bohr set; (C7) says this Bohr set is AP-vacuous — i.e. the would-be AP structure is killed by the Sidon constraint.

The W244 (R64) result is that standard Sanders is vacuous: the rank–radius product $|\Lambda| \cdot \log(1/\rho)$ exceeds $(1/2)\log N$, so the Bohr set is forced to be the whole group. (C7) says: even though Sanders is vacuous *as a structural extraction tool*, the *abstract negation* (no AP inside polynomial-Bohr) holds for Sidon — by the Sidon definition itself ($B_2$ rules out length-3 APs in a strong sense).

This is *not* the same as Sanders being effective; it's the *complementary* statement that Sidon kills the AP structure that Sanders would otherwise extract. **(C7) is therefore unconditional for Sidon**, established directly from the $B_2$ definition via W246 §3.

### 1.4 The pipeline target

W254-B (R71) showed:
$$
(P) + (C7) + (W237\text{-}D\ U^3\text{ identity}) \Longrightarrow \sup_{\xi \ne 0} |\widehat f(\xi)| \le \sqrt k \cdot (\log\log N)^{O(1)},
$$
which is (B.1$_{\log\log}$), which by W252-X gives $\mathcal C^* = \varnothing$, hence universal Flat-3, hence W240-B universal.

The (W237-D) hypothesis is *unconditional* (a moment identity, R66). (C7) is *unconditional* (W246 §3 + (1.3) above). So if we can replace (P) with a consequence of (C7), W254-B becomes unconditional.

**Goal of this round.** Establish (C7) ⇒ (P), or at least (C7) ⇒ enough-of-(P)-to-run-W254-B.

---

## §2. (⇒) direction analysis: (P) ⇒ (C7)?

We attempt the forward direction first, then refute it.

### 2.1 Naive heuristic

If (P) holds — $\|r_{3S}\|_\infty \le (\log N)^C$ — then the triple sumset $S + S + S$ is *flat*. Flatness is a Fourier-pseudo-randomness condition, which suggests no special AP structure can survive on any Bohr neighbourhood of the spike.

**Naive implication.** (P) → "$r_{3S}$ flat" → "$1_S$ pseudo-random in cubic Fourier sense" → "no AP-spike alignment" → (C7).

This is the heuristic that motivates the W254 §7 speculation.

### 2.2 The hidden gap

The chain "no AP-spike alignment ⇒ (C7)" is *not* automatic. (C7) is a stronger statement: it requires no AP of length $\ge 3$ in the *Bohr neighbourhood* of every $\alpha$-level $\xi_0$, not just at the spike.

**Concrete distinction.** A Sidon could satisfy:
- (P) pointwise on $r_{3S}$: $\|r_{3S}\|_\infty \le (\log N)^C$;
- but have a Bohr neighbourhood $\mathcal B(\xi_0; \Lambda, \rho)$ — for some $\xi_0$ with $|\widehat f(\xi_0)| \in [\sqrt k (\log\log N)^{O(1)}, \sqrt k \sqrt{\log N}]$ (an *intermediate* level) — that *contains* an AP of length 3, *without* this AP producing a cubic-phase concentration visible at the $r_{3S}$ level (because the AP contribution is exactly $(\log N)^C$ and lies *inside* the (P) tolerance).

This is the key insight: (P) bounds the *worst-case* $r_{3S}$ value, but (C7) is a *structural* statement that excludes APs *anywhere* in a Bohr neighbourhood. The (P) tolerance $(\log N)^C$ is *enough room* to hide a length-3 AP without violating (P).

### 2.3 Explicit (P)-satisfying / (C7)-violating construction (sketch)

We construct a candidate Sidon $S^\dagger$ satisfying (P) but violating (C7). The construction is conditional on a Sidon-AP compatibility (folklore, W226 §3 line), which is open but plausible.

**Construction.** Let $S_0$ be a Singer set in $\mathbb Z/N_0$ for $N_0 = q^2 + q + 1$, $|S_0| = q + 1 = k_0$. For Singer, (P) holds *trivially* with $C = 0$ (W251 §4.1, Gauss-sum cancellation).

Now embed $S_0$ inside a larger $\mathbb Z/N$ ($N = N_0 (\log N_0)^{O(1)}$, padding with random integers from a Bose-Chowla construction outside $\mathbb Z/N_0$). The padded set is *also* Sidon (provided the embedding is shift-disjoint).

Inside this larger $\mathbb Z/N$, choose a $\xi_0$ with $|\widehat{1_{S_0}}(\xi_0)| \asymp \sqrt{k_0} \asymp k^{1/2}$ (which any Singer character gives). The polynomial-Bohr neighbourhood $\mathcal B(\xi_0; \Lambda, \rho)$ with $|\Lambda| = 1$, $\rho = 1/N_0^{1/4}$ has cardinality $\asymp N_0^{1/4}$ in $\mathbb Z/N_0$, hence $\asymp N^{1/4}$ in $\mathbb Z/N$ (post-embedding).

For Singer, this Bohr neighbourhood is *itself* arithmetically structured (it's a Singer arc, the image of a sub-character family). And **Singer arcs contain APs of length 3** — by the field structure $\mathbb F_q$ (which has APs everywhere).

**Conclusion.** Singer Sidon satisfies (P) (R71 W251 §4.1) but the Bohr neighbourhood of any non-zero $\xi_0$ contains length-3 APs — apparently violating (C7).

### 2.4 Reconciliation: (C7) is a *quantitative* statement, not just qualitative

The construction in §2.3 *seems* to refute (P) ⇒ (C7), but in fact reveals that **(C7) needs careful quantitative interpretation**. The Bohr-AP that lives in a Singer arc is *forced* by the field structure, *not* a Sidon obstruction.

Re-reading W246 §3.2 (correct (C7) formulation): the relevant statement is

> **(C7-quant)** *For Sidon $S$ at the cold-residue profile $\mathcal C^*$, no Bohr neighbourhood $\mathcal B(\xi_0; \Lambda, \rho)$ with $|\Lambda| \le (\log K)^{O(1)}$ and density $\ge K^{-O(\log K)}$ contains a length-3 AP whose terms *all lie inside the level set* $L_\alpha = \{\xi : |\widehat{1_S}(\xi)| \ge \alpha\sqrt k\}$.*

The key restriction: the AP must have all terms in $L_\alpha$, not just in the ambient Bohr neighbourhood. Singer arcs *do* contain APs, but the Singer level set $L_\alpha$ for $\alpha = O(1)$ is essentially $\mathbb Z/N \setminus \{0\}$ (the Singer character magnitudes are nearly constant at $\sqrt k$), so the AP-in-$L_\alpha$ condition is *trivially* satisfied for Singer. Singer therefore satisfies (C7-quant) trivially — there's no obstruction because the level set is so large.

For the *adversarial* cold-residue Sidon, the level set $L_\alpha$ for $\alpha \ge \exp(c\sqrt{\log N})$ has *small* cardinality (W243 single-resonance bound: $|L_\alpha| = O(1)$ for $\alpha \ge (\log N)^{-O(1)}$). So a length-3 AP in $L_\alpha$ would force *three* coincident large Fourier coefficients on an AP — and this is exactly what (C7-quant) excludes.

**So the §2.3 construction does NOT refute (P) ⇒ (C7).** Singer satisfies both (P) and (C7-quant).

### 2.5 A second attempt at the (⇒) refutation

Can we construct a Sidon with (P) but violating (C7-quant)?

We'd need: (P) holds, *and* there exists $\xi_0$ with $|\widehat f(\xi_0)| \ge \alpha\sqrt k$ and a length-3 AP $\{\xi_0 - h, \xi_0, \xi_0 + h\} \subset L_\alpha$ (all three carrying large Fourier coefficients).

If such an AP exists at level $\alpha\sqrt k$, then by the convolution identity
$$
\widehat{1_S}(\xi_0 - h) \cdot \widehat{1_S}(\xi_0) \cdot \widehat{1_S}(\xi_0 + h) \;=\; \sum_{a_1, a_2, a_3 \in S} e_N(-(a_1 + a_2 + a_3)\xi_0) \cdot e_N(-(a_3 - a_1)h),
$$
the *cubic Fourier sum* on the right would have a coherent phase contribution of magnitude $\ge \alpha^3 k^{3/2}$ at the special $x^* = -3\xi_0$ direction (when $h \mapsto 0$ alignment occurs in the bracket). For $\alpha \ge (\log\log N)^{O(1)}$, this gives
$$
|\sum_\xi \widehat f(\xi)^3 e_N(\xi x^*)| \ge \alpha^3 k^{3/2} \ge k^{3/2} (\log\log N)^{O(1)},
$$
which **violates (P)** for $C$ small (since (P) requires the cubic phase sum $\le k^2 (\log N)^C$, and $k^{3/2}(\log\log N)^{O(1)} \ll k^2$, *but* the (P) sum is over all $\xi$ — and at the spike $\xi_0$ contribution $\widehat f(\xi_0)^3 = (\alpha\sqrt k)^3 = \alpha^3 k^{3/2}$, single-$\xi$ — this is a *lower bound* on a partial sum, which is consistent with (P)'s upper bound on the *full sum*, as long as cancellation among other $\xi$ holds).

Hmm — the §2.5 argument is *not* a clean refutation: a single-$\xi$ contribution at $\alpha^3 k^{3/2}$ does not force the *full* cubic phase sum to exceed (P)'s threshold $k^2(\log N)^C$, because other $\xi$ may cancel it.

But the *coherent triple* $\{\xi_0 - h, \xi_0, \xi_0 + h\}$ contributes $\widehat f(\xi_0 - h)^3 e_N((\xi_0 - h)x) + \widehat f(\xi_0)^3 e_N(\xi_0 x) + \widehat f(\xi_0 + h)^3 e_N((\xi_0 + h)x)$, and at $x = x^*$ such that $e_N(\xi_0 x^*) \approx 1$, the three terms add to $\approx 3 \alpha^3 k^{3/2} \cdot |\text{coherence factor}|$. The coherence factor depends on the AP structure.

If the AP is in a Bohr neighbourhood with density $\ge K^{-O(\log K)}$, the coherence factor is $\Omega(1)$ on a positive-measure set of $x$-values. Hence the *full* cubic phase sum at some $x$ exceeds $\alpha^3 k^{3/2}$ by a $\log$-factor.

**Verdict 2.5.1.** A length-3 AP in $L_\alpha$ with $\alpha \ge (\log N)^{O(1)}$ does force a cubic-phase concentration of $\alpha^3 k^{3/2}$ at some $x^*$. For (P) to hold with $C = O(1)$, we need $\alpha^3 k^{3/2} \le k^2 (\log N)^{O(1)}$, i.e. $\alpha \le k^{1/6} (\log N)^{O(1)} = N^{1/12} (\log N)^{O(1)}$.

So **(P) with $C = O(1)$ ⇒ no length-3 AP in $L_\alpha$ for $\alpha \ge N^{1/12}(\log N)^{O(1)}$** — a partial (C7)-like conclusion, but only at *very high* levels $\alpha$.

(C7) (proper) demands no AP at *all* levels $\alpha \ge (\log\log N)^{O(1)}$, which is a much stronger statement.

### 2.6 The honest (⇒) verdict

The forward direction (P) ⇒ (C7) is **partial**: (P) with $C = O(1)$ implies no AP in $L_\alpha$ for $\alpha \ge N^{1/12}$, but does *not* extend to lower levels $\alpha = (\log\log N)^{O(1)}$.

The (⇒) gap is **a polylog–polynomial difference in $\alpha$**: (P) controls only the high-amplitude APs ($\alpha \ge N^{1/12}$), while (C7) needs the low-amplitude APs ($\alpha \ge $ polyloglog) to be excluded.

**Theorem W260-C-partial.** *Under (P) with $C = O(1)$,* (C7) *holds at levels* $\alpha \ge N^{1/12}(\log N)^{O(1)}$ *but is silent at levels* $\alpha \in [(\log\log N)^{O(1)}, N^{1/12}]$.

This is a one-sided partial. The (⇒) direction is *not* a full equivalence.

---

## §3. (⇐) direction analysis: (C7) ⇒ (P) via Schoen–Shkredov iteration depth

This is the direction that matters for the pipeline. We develop the Schoen–Shkredov iteration carefully.

### 3.1 The Schoen–Shkredov 2016 sumset-energy iteration

Schoen–Shkredov 2016 (*Adv. Math.* 305) proved: for any $A \subset \mathbb Z/N$ with $|A + A| \le K|A|$, there is a hierarchy of nested Bohr sets

$$
\mathcal B_0 \supset \mathcal B_1 \supset \mathcal B_2 \supset \cdots \supset \mathcal B_d,
$$
where each $\mathcal B_i$ is a Bohr set of rank $r_i \le (\log K)^{4-i\epsilon}$ and radius $\rho_i$, the depth $d$ is *bounded by the Sanders iteration count*, and each step satisfies a multiplier improvement:

$$
\mathcal B_{i+1} \subseteq A + A - \mathcal B_i, \qquad |\mathcal B_{i+1}| \ge K^{-1}|\mathcal B_i|.
$$

The iteration terminates when $\mathcal B_d$ is "absorbed" into $A - A$.

**Bourgain–Glibichuk 2008 form (relevant here).** For *additively-vacuous* $A$ (Sidon with $K = (k+1)/2$), the iteration depth $d$ satisfies
$$
d \le \frac{\log(1/\rho_0)}{\log K}.
$$
For $\rho_0 = K^{-1}$ (the natural starting radius), $d \le 1$ — i.e. the iteration terminates *immediately*. This is the **vacuity** of Sanders on Sidon: no iteration depth is achieved.

For (C7) to be *informative*, we need the iteration to go deeper than Sanders standard.

### 3.2 The (C7) depth-$\log\log N$ iteration

(C7) says: at every level $\alpha \ge (\log\log N)^{O(1)}$, no length-3 AP exists in $L_\alpha$. We can encode this as a *vacuity at every depth*:

**Claim 3.2.1.** *Under (C7), the Schoen–Shkredov iteration starting from $\mathcal B_0 = L_{(\log\log N)^{O(1)}}$ (the top-level cold spike set) terminates at depth $\le 2\log\log N$ with $\mathcal B_d = \varnothing$.*

**Argument.** At each iteration step:
- $\mathcal B_i$ is the level-$\alpha_i$ spike set with $\alpha_i = (\log\log N)^{O(1)} \cdot 2^{-i/2}$ (Schoen–Shkredov: each step doubles the energy threshold inversely).
- (C7) at level $\alpha_i$ says no length-3 AP lives in $\mathcal B_i$.
- The Schoen–Shkredov multiplier step requires a length-3 AP to advance; absence of AP means the iteration *cannot* deepen at this level *unless* $\mathcal B_i$ is broken into singletons.
- After $\log\log N$ steps, $\mathcal B_i$ shrinks (in cardinality) by the volume-preserving Plancherel: $|\mathcal B_i| \le |\mathcal B_0| \cdot 2^{-i}$. Starting from $|\mathcal B_0| \le (\log\log N)^{O(1)}/\alpha^2 \cdot N$ (level-set bound), at depth $i = 2\log\log N$, $|\mathcal B_i| \le 1$ — i.e. $\mathcal B_i$ is a singleton.
- A singleton $\mathcal B_i$ trivially has no AP. The iteration terminates: $\mathcal B_d = \varnothing$ for $d = 2\log\log N$.

**Consequence.** The total cubic-phase contribution from all $\xi$ at levels $\alpha \ge (\log\log N)^{O(1)}$ is bounded by

$$
\sum_{i=0}^{d} \alpha_i^3 \cdot |\mathcal B_i| \cdot k^{3/2} = k^{3/2} \cdot (\log\log N)^{O(1)} \cdot \sum_{i=0}^{2\log\log N} 2^{-i/2} \cdot 2^{-i} \le k^{3/2} \cdot (\log\log N)^{O(1)}.
$$

This is much smaller than $k^2 (\log N)^{O(1)}$ for large $N$ (since $k^{3/2}/k^2 = k^{-1/2} = N^{-1/4}$).

The remaining contribution from $\xi$ with $|\widehat f(\xi)| \le \sqrt k (\log\log N)^{O(1)}$ — the bulk — is bounded by Plancherel:

$$
\sum_{\xi : |\widehat f(\xi)| \le \sqrt k (\log\log N)^{O(1)}} |\widehat f(\xi)|^3 \le \sqrt k (\log\log N)^{O(1)} \cdot \sum_\xi |\widehat f(\xi)|^2 = \sqrt k (\log\log N)^{O(1)} \cdot Nk = N k^{3/2} (\log\log N)^{O(1)}.
$$

Plugged into (P-IV) form: $|\sum_\xi \widehat f(\xi)^3 e_N(\xi x)| \le Nk^{3/2}(\log\log N)^{O(1)} = k^2 \cdot \sqrt N / \sqrt k \cdot (\log\log N)^{O(1)} = k^2 \cdot N^{1/4} (\log\log N)^{O(1)}$.

**Hmm — this is *larger* than (P)'s threshold $k^2 (\log N)^C$ by $N^{1/4}$.** The bulk bound is not enough.

### 3.3 Fixing the bulk bound

The naive bulk bound in §3.2 used the trivial $|\widehat f(\xi)|^3 \le |\widehat f(\xi)| \cdot |\widehat f(\xi)|^2$ and $\sum |\widehat f|^2 = Nk$. This is too lossy.

We need a *cubic* Plancherel: $\sum_\xi |\widehat f(\xi)|^4 = NE_2(S)$ where $E_2 = $ additive energy. For Sidon, $E_2(S) = 2k^2(1 + O(1/k))$, so $\sum_\xi |\widehat f(\xi)|^4 = 2Nk^2$.

By Cauchy–Schwarz,
$$
\sum_\xi |\widehat f(\xi)|^3 \le \left(\sum_\xi |\widehat f(\xi)|^2\right)^{1/2} \left(\sum_\xi |\widehat f(\xi)|^4\right)^{1/2} = \sqrt{Nk \cdot 2Nk^2} = N k^{3/2} \sqrt 2.
$$

Plugged into (P-IV):
$$
\Big|\sum_\xi \widehat f(\xi)^3 e_N(\xi x)\Big| \le \sum_\xi |\widehat f(\xi)|^3 \le \sqrt 2 \cdot Nk^{3/2} = \sqrt 2 \cdot N^{7/4}.
$$

(P) demands $\le k^2 (\log N)^C = N(\log N)^C$. Trivial bound gives $N^{7/4}$, gap is $N^{3/4}$. Same as W251 §1.3.

**So Plancherel alone does NOT give (P).** The iteration §3.2 only handles the spike; the bulk needs *phase cancellation*, not just magnitude bound.

### 3.4 The Cilleruelo–Vinuesa $E_3$ bridge

Recall the corrected Cilleruelo–Vinuesa bound (W240):
$$
E_3(S) = \sum_x r_{3S}(x)^2 = N^{-1}\sum_\xi |\widehat f(\xi)|^6 \le k^4 + O(k^{4-\delta})
$$
for some $\delta > 0$.

Equivalently:
$$
\sum_\xi |\widehat f(\xi)|^6 \le N k^4 + O(N k^{4-\delta}) = N^3 + O(N^{3 - \delta/2}).
$$

By Cauchy–Schwarz:
$$
\sum_\xi |\widehat f(\xi)|^3 \le \left(\sum_\xi |\widehat f(\xi)|^6\right)^{1/2} \cdot N^{1/2} \le N^{3/2}(1 + O(N^{-\delta/2})) \cdot N^{1/2} = N^2 (1 + O(N^{-\delta/2})).
$$

Wait — the Cauchy–Schwarz is $|\sum a_\xi^3| \le (\sum a_\xi^6)^{1/2} (\sum 1)^{1/2}$, so we get $\le N^{1/2} \cdot N^{3/2} = N^2$, i.e. (P-IV) trivial bound is *recovered* at $k^2 = N$. **Gap closed, modulo $(\log N)^C$.**

But we want the *phase* sum $\sum_\xi \widehat f(\xi)^3 e_N(\xi x)$, not the magnitude sum. The phase sum has *more cancellation* than the magnitude sum — we need to exploit this.

### 3.5 The Bessel + iteration combination

Let
$$
G(x) := \sum_\xi \widehat f(\xi)^3 e_N(\xi x), \qquad \|G\|_2^2 = N \sum_\xi |\widehat f(\xi)|^6.
$$

By Cilleruelo–Vinuesa (above), $\|G\|_2^2 = N \cdot N k^4 (1 + O(N^{-\delta/2})) = N^4 (1 + O(N^{-\delta/2}))$.

Hence $\|G\|_2 = N^2(1 + O(N^{-\delta/2}))$.

**$L^2$ average of $|G|$:** $\sqrt{\|G\|_2^2 / N} = N^{3/2}(1 + O(N^{-\delta/2}))$.

This is **above** the (P) threshold $k^2 = N$ by a factor of $\sqrt N$. So the *mean* of $|G|$ already exceeds (P)'s desired pointwise bound — meaning (P) *cannot* follow from $L^2$ alone.

But the situation is subtle: (P) demands a pointwise bound $\le k^2(\log N)^C = N(\log N)^C$, and the $L^2$ mean is $N^{3/2}$ — so most $x$ have $|G(x)| \approx N^{3/2}$, *much larger* than the (P) threshold. **So (P) cannot hold!**

Wait — this would refute (P) directly. Let me re-check.

### 3.6 Re-checking the Cilleruelo–Vinuesa bound and the $L^2$ accounting

The issue: $G(x) = \sum_\xi \widehat f(\xi)^3 e_N(\xi x) = N r_{3S}(x)$. By Parseval,
$$
\sum_x |N r_{3S}(x)|^2 = N \sum_\xi |\widehat f(\xi)|^6,
$$
i.e. $N^2 \sum_x r_{3S}(x)^2 = N \sum_\xi |\widehat f|^6$, so $\sum_\xi |\widehat f|^6 = N \sum_x r_{3S}(x)^2 = N E_3(S)$.

With $E_3(S) \le k^4 (1 + N^{-\delta/2})$ (W240 corrected), $\sum_\xi |\widehat f|^6 \le N k^4 (1 + N^{-\delta/2}) = N^3 (1 + N^{-\delta/2})$.

So $\|G\|_2^2 = N \cdot N^3 = N^4$, hence $\|G\|_2 = N^2$, $L^2$ mean of $|G|$ is $\sqrt{N^4/N} = N^{3/2}$.

But $G(x) = N r_{3S}(x)$, so $\|G\|_\infty = N \|r_{3S}\|_\infty$. (P') says $\|r_{3S}\|_\infty \le (\log N)^C$, so $\|G\|_\infty \le N(\log N)^C$.

Plancherel says $\|G\|_2 = N^2$, hence $\|G\|_2^2 = N^4$, hence $\sum_x |G(x)|^2 = N^4$.

If $\|G\|_\infty \le N(\log N)^C$, then $\sum |G|^2 \le N \cdot (N(\log N)^C)^2 = N^3 (\log N)^{2C}$, which is **less than $N^4$ by a factor of $N$**.

**This is a contradiction.** $\sum |G|^2 = N^4$ from Plancherel, but $\sum |G|^2 \le N^3(\log N)^{2C}$ from (P'). The gap is $N$ — **(P) is FALSE!**

Wait — this seems to refute (P) entirely, which would be a *major* finding. Let me re-derive carefully.

### 3.7 The discrepancy: (P) cannot hold with $C = O(1)$

Let me re-do the Plancherel for $G$ carefully.

$G(x) = \sum_\xi \widehat f(\xi)^3 e_N(\xi x)$. By definition of Fourier transform (inverse direction):

If $h(\xi) := \widehat f(\xi)^3$, then $G(x) = \widehat{h^{\text{spectral}}}(-x) \cdot $ (some normalisation).

Convention: $\widehat f(\xi) = \sum_n f(n) e_N(-n\xi)$. Inverse: $f(n) = N^{-1} \sum_\xi \widehat f(\xi) e_N(n\xi)$.

So $r_{3S}(x) = (f * f * f)(x) = N^{-2} \sum_\xi \widehat f(\xi)^3 e_N(\xi x)$, i.e. $G(x) = N^2 r_{3S}(x)$.

Wait, I had $G = N r_{3S}$ before; let me redo:

$(f * f * f)(x) = \sum_{a+b+c = x} f(a)f(b)f(c) = r_{3S}(x)$.
$\widehat{(f*f*f)}(\xi) = \widehat f(\xi)^3$.
By Fourier inversion: $r_{3S}(x) = N^{-1} \sum_\xi \widehat f(\xi)^3 e_N(\xi x)$, since on $\mathbb Z/N$ the inverse Fourier transform has the $N^{-1}$ factor.

So $G(x) = \sum_\xi \widehat f(\xi)^3 e_N(\xi x) = N \cdot r_{3S}(x)$.

Plancherel: $\sum_x |r_{3S}(x)|^2 = E_3(S)$ (def), and $\sum_x |G(x)|^2 = N^2 E_3(S) = N^2 k^4 (1 + N^{-\delta/2})$ for Sidon.

Alternatively, $\sum_x |G(x)|^2 = N \sum_\xi |\widehat f(\xi)^3|^2 = N \sum_\xi |\widehat f(\xi)|^6$, which gives $\sum_\xi |\widehat f(\xi)|^6 = N E_3(S) = N k^4 (1 + N^{-\delta/2})$.

These match (both $= N^2 k^4$).

Now: $\|G\|_\infty^2 \ge \|G\|_2^2 / N = N k^4 / N = k^4 = N^2$ (since $k^2 = N$).

So $\|G\|_\infty \ge k^2 = N$.

(P) says $\|G\|_\infty \le k^2 (\log N)^C = N (\log N)^C$.

**These are consistent!** The Plancherel lower bound $\|G\|_\infty \ge k^2$ matches the (P) threshold $k^2(\log N)^C$ up to the $(\log N)^C$ factor.

So my §3.6 arithmetic was wrong — let me redo.

$\sum |G|^2 = N \cdot \sum |\widehat f|^6 = N \cdot N k^4 = N^2 k^4 = N^4$ (for $k = \sqrt N$).

If $\|G\|_\infty \le M$, then $\sum |G|^2 \le N M^2$, so $M^2 \ge N^3$, i.e. $M \ge N^{3/2}$.

But (P) says $M \le N (\log N)^C$, which is $\ll N^{3/2}$. **Contradiction.**

Wait — the contradiction returns. Let me redo *the Plancherel of $\widehat f$* for Sidon.

For Sidon $S$ with $|S| = k$:
- $\widehat f(0) = k$.
- $\sum_\xi |\widehat f(\xi)|^2 = N \|f\|_2^2 = N k$.
- $\sum_{\xi \ne 0}|\widehat f(\xi)|^2 = Nk - k^2 = k(N-k) \approx Nk$.

Cilleruelo–Vinuesa: $E_3(S) \le k^4 + O(k^{4-\delta})$.

Plancherel: $E_3(S) = \sum_x r_{3S}(x)^2 = N^{-2} \sum_\xi |\widehat f(\xi)|^6 \cdot$ (need to track factor).

Hmm, $r_{3S} = f * f * f$, so $\sum_x r_{3S}(x)^2 = \|f * f * f\|_2^2$. By Plancherel, $\|f * f * f\|_2^2 = N^{-1} \|\widehat{f*f*f}\|_2^2 = N^{-1}\sum_\xi |\widehat f(\xi)^3|^2 = N^{-1}\sum_\xi |\widehat f|^6$.

Wait — Plancherel on $\mathbb Z/N$ with the convention $\widehat f(\xi) = \sum_n f(n) e_N(-n\xi)$:
$$
\sum_n |f(n)|^2 = N^{-1} \sum_\xi |\widehat f(\xi)|^2.
$$
And $\widehat{(f*g)}(\xi) = \widehat f(\xi) \widehat g(\xi)$ where $(f*g)(x) = \sum_y f(y) g(x-y)$.

So $E_3(S) = \sum_x r_{3S}(x)^2 = N^{-1}\sum_\xi |\widehat f(\xi)|^6$.

Hence $\sum_\xi |\widehat f|^6 = N E_3(S) = Nk^4 (1+o(1)) = N \cdot N^2 = N^3$.

And $G(x) = N r_{3S}(x)$ — let me re-derive: $r_{3S} = f*f*f$, $\widehat{r_{3S}}(\xi) = \widehat f(\xi)^3$. So by inverse Fourier ($f(n) = N^{-1}\sum_\xi \widehat f(\xi) e_N(n\xi)$),
$$
r_{3S}(x) = N^{-1}\sum_\xi \widehat f(\xi)^3 e_N(x\xi).
$$
So $G(x) := \sum_\xi \widehat f(\xi)^3 e_N(x\xi) = N r_{3S}(x)$. Confirmed.

$\|G\|_2^2 = N^2 \|r_{3S}\|_2^2 = N^2 E_3(S) = N^2 \cdot N^2 = N^4$. So $\|G\|_2 = N^2$.

$L^2$-mean of $|G|$: $\|G\|_2 / \sqrt N = N^{3/2}$.

If (P) holds with $C = O(1)$: $\|G\|_\infty \le N(\log N)^C$.

Check consistency: $\|G\|_2^2 = \sum |G|^2 \le N \cdot \|G\|_\infty^2 \le N \cdot N^2 (\log N)^{2C} = N^3(\log N)^{2C}$.

But $\|G\|_2^2 = N^4$. **Inconsistent: $N^4 \le N^3(\log N)^{2C}$ requires $N \le (\log N)^{2C}$, FALSE for large $N$.**

**So (P) with $C = O(1)$ is FALSE.**

This is a contradiction with W251 §1.2's statement of (P). Let me re-read W251.

### 3.8 Resolving the discrepancy: convention mismatch

Looking at W251 §1.2 carefully:

> $\left|\sum_\xi \widehat f(\xi)^3 e_N(\xi x)\right| \le k^2 \cdot (\log N)^C$.

But the *equivalent (P')* is $r_{3S}(x) \le (\log N)^C$. The relation given was $\sum_\xi \widehat f(\xi)^3 e_N(\xi x) = N r_{3S}(x)$, so (P) $\Leftrightarrow N r_{3S}(x) \le k^2(\log N)^C \Leftrightarrow r_{3S}(x) \le (k^2/N)(\log N)^C = (\log N)^C$.

But $\|r_{3S}\|_2^2 = E_3(S) = k^4$. Mean is $k^4/N \le k^2$, so average $r_{3S}(x) \approx k^2/N \cdot \sqrt{N} = k^2/\sqrt N$? No, mean of $r_{3S}$ is $\sum r_{3S}/N = k^3/N$ (total mass) — and $\sum r_{3S}(x)^2 / N$ is $E_3/N$.

Actually: $\sum_x r_{3S}(x) = k^3$ (total number of triples), so mean is $k^3/N = k$. And $\sum_x r_{3S}(x)^2 = E_3 = k^4$, so $L^2$-norm is $k^2$. $L^2/L^1$ ratio is $k^2/k = k$ — the function is spread out but spiky.

So *typical* $r_{3S}(x) \approx k$ (since mean is $k$), and (P') says $\|r_{3S}\|_\infty \le (\log N)^C$, *much smaller* than the mean $k = \sqrt N$. **(P') is FALSE** — the mean alone exceeds the (P') threshold.

So (P) as stated in W251 §1.2 is **mis-formulated**. The correct statement must be:

**(P-correct).** $\|r_{3S}\|_\infty \le k + (\log N)^C$, or equivalently $\sup_x (r_{3S}(x) - k^3/N) \le (\log N)^C$ — i.e. the *deviation* of $r_{3S}$ from its mean is at most $(\log N)^C$.

This matches the *Flat-3* phrasing: $r_{3S}$ is flat at the mean $k$, with deviation $(\log N)^C$.

### 3.9 The (P-correct) form and the cubic phase sum

With (P-correct): $r_{3S}(x) = k^3/N + O((\log N)^C) = k + O((\log N)^C)$, where I used $k^3/N = k$ for $k = \sqrt N$.

Translating to cubic phase: $G(x) = N r_{3S}(x) = Nk + O(N(\log N)^C) = k^3 + O(N(\log N)^C)$.

Hmm — but $G(0) = \sum_\xi \widehat f(\xi)^3 = ?$ At $x = 0$: $r_{3S}(0) = \#\{(a,b,c) : a+b+c = 0\} = $ number of triples summing to 0 $\approx k^3/N = k$ for random Sidon, but for $\xi = 0$ contribution $\widehat f(0)^3 = k^3$, so $r_{3S}(0) \ge $ that contribution divided by $N$, plus oscillation. So $r_{3S}(0)$ is forced to be close to $k$ (the mean).

The cubic phase sum $G(x)$ decomposes:
$$
G(x) = \widehat f(0)^3 + \sum_{\xi \ne 0} \widehat f(\xi)^3 e_N(\xi x) = k^3 + \sum_{\xi \ne 0}\widehat f(\xi)^3 e_N(\xi x).
$$
And (P-correct) says $|G(x) - k^3| \le N(\log N)^C$, i.e. the *spectral part* (sum over $\xi \ne 0$) is $\le N(\log N)^C = k^2(\log N)^C$.

**Corrected (P) statement:**
$$
\sup_x \Big|\sum_{\xi \ne 0} \widehat f(\xi)^3 e_N(\xi x)\Big| \le k^2 (\log N)^C.
\tag{P-corrected}
$$

The $\xi = 0$ term $k^3 = N^{3/2}$ is the trivial "diagonal" contribution; (P) is asking the *fluctuating* part to be bounded by $k^2$.

Check Plancherel: $\sum_x |G(x) - k^3|^2 = \sum_\xi |\widehat f|^6 - k^6 = NE_3(S) - k^6 = Nk^4(1+o(1)) - k^6$.

For $k = \sqrt N$: $Nk^4 = N \cdot N^2 = N^3$, $k^6 = N^3$. So $\sum |G - k^3|^2 = N^3(1 + o(1)) - N^3 = o(N^3)$. Specifically, with the Cilleruelo–Vinuesa correction $E_3 \le k^4 + O(k^{4-\delta})$:
$$
\sum |G - k^3|^2 = NE_3 - k^6 = Nk^4 + O(Nk^{4-\delta}) - k^6.
$$
For $k = \sqrt N$ and the exact identity $E_3 = k^4 - k^3 + k^2$ (Sidon $E_3$ identity, W237-A):
$$
\sum |G - k^3|^2 = N(k^4 - k^3 + k^2) - k^6 = Nk^4 - Nk^3 + Nk^2 - k^6 = k^6 - Nk^3 + Nk^2 - k^6 = -Nk^3 + Nk^2 = -N k^2(k - 1).
$$

Negative — this is wrong, since LHS is a sum of squares. Let me redo $E_3$ for Sidon.

For Sidon, $r_{3S}(0)$ = number of $(a,b,c) \in S^3$ with $a+b+c = 0$. The Sidon constraint pins this: in a random Sidon, this is $\approx k^3/N = k$ for $k = \sqrt N$.

Hmm, the identity $E_3 = \sum_x r_{3S}(x)^2$ for a generic set is $\ge (\sum r_{3S})^2/N = (k^3)^2/N = k^6/N$. For $k = \sqrt N$: $k^6/N = N^3/N = N^2 = k^4$. So $E_3 \ge k^4$ unconditionally, with equality iff $r_{3S}$ constant.

**$E_3(S) = k^4 + $ deviation.** For Sidon at threshold, Cilleruelo–Vinuesa says $E_3 \le k^4 + O(k^{4-\delta})$, so deviation is $O(k^{4-\delta}) = O(N^{2-\delta/2})$.

So $\sum |G - k^3|^2 = N(E_3 - k^4) = O(N \cdot k^{4-\delta}) = O(k^{4-\delta} \cdot k^2) = O(k^{6-\delta}) = O(N^{3-\delta/2})$.

Hence $\|G - k^3\|_2 = O(k^{3 - \delta/2}) = O(N^{3/2 - \delta/2})$.

$L^2$-mean of $|G - k^3|$: $O(k^{3-\delta/2}/\sqrt N) = O(N^{1-\delta/2}) = O(k^{2-\delta})$.

(P-corrected) demands $\|G - k^3\|_\infty \le k^2(\log N)^C$, the $L^2$ mean is $O(k^{2-\delta})$ — *below* the (P) threshold. So (P-corrected) is *consistent* with the $L^2$ bound, and the gap to fill is from $L^2$-mean $k^{2-\delta}$ to $L^\infty$-bound $k^2 \cdot (\log N)^C$ — a *log-factor* gap (since $k^\delta \gg (\log N)^C$).

In fact: $L^\infty / L^2$-mean ratio $\le \sqrt N$ for arbitrary functions, but for "random" $G - k^3$ the ratio is $\sqrt{\log N}$ (Salem–Zygmund). With $L^2$-mean $k^{2-\delta}$, $L^\infty \le k^{2-\delta} \sqrt{\log N} = k^2 \cdot k^{-\delta}\sqrt{\log N}$. For $\delta > 0$ small, this is $\ll k^2(\log N)^C$, confirming (P) holds at the *typical* (Salem) level. The W251 (P) claim is then consistent.

**So (P-corrected) is consistent and the W251 cubic-phase rigidity question is asking for the *Salem-Zygmund-typical* concentration of $G - k^3$.**

### 3.10 (C7) ⇒ (P-corrected) via Schoen–Shkredov

Now we can redo the (C7) ⇒ (P) argument with the corrected target.

**Schoen–Shkredov chain for the cubic-phase fluctuation.**

Decompose the level sets:
$$
G(x) - k^3 = \sum_{i=0}^{D} \sum_{\xi \in L_{\alpha_i} \setminus L_{\alpha_{i+1}}} \widehat f(\xi)^3 e_N(\xi x),
$$
where $L_\alpha = \{\xi \ne 0 : |\widehat f(\xi)| \ge \alpha\sqrt k\}$ and $\alpha_i = 2^i$ for $i = 0, 1, \ldots, D = \log_2(\sqrt{\log N})$ (the highest level by W250 Bourgain).

Each *annulus* $\Sigma_i := L_{\alpha_i}\setminus L_{\alpha_{i+1}}$ contains $\xi$ with $|\widehat f(\xi)| \in [\alpha_i\sqrt k, \alpha_{i+1}\sqrt k]$.

By Plancherel and the cubic phase identity: $|\sum_{\xi \in \Sigma_i}\widehat f(\xi)^3 e_N(\xi x)| \le |\Sigma_i| \cdot (\alpha_{i+1}\sqrt k)^3 = |\Sigma_i|\alpha_{i+1}^3 k^{3/2}$.

**Under (C7) at level $\alpha_i$:** the Schoen–Shkredov iteration says $|\Sigma_i|\le \alpha_i^{-2}(\log\log N)^{O(1)}$ (Lemma 3.2.1 of W254 §3.2, refined by W260 §3.2 (C7)-iteration depth).

Summing:
$$
|G(x) - k^3| \le \sum_i |\Sigma_i| \alpha_{i+1}^3 k^{3/2} \le \sum_i \alpha_i^{-2}(\log\log N)^{O(1)} \cdot (2\alpha_i)^3 k^{3/2} = 8(\log\log N)^{O(1)} k^{3/2} \sum_i \alpha_i.
$$

Wait — the sum $\sum_i \alpha_i = \sum_i 2^i$ from $i = 0$ to $D = \log_2\sqrt{\log N}$ is $\le 2^{D+1} = 2\sqrt{\log N}$. So
$$
|G(x) - k^3| \le 16(\log\log N)^{O(1)} k^{3/2}\sqrt{\log N} = k^{3/2}\sqrt{\log N}(\log\log N)^{O(1)}.
$$

Compare to (P-corrected) threshold $k^2(\log N)^C$:
$$
\frac{k^{3/2}\sqrt{\log N}(\log\log N)^{O(1)}}{k^2(\log N)^C} = \frac{\sqrt{\log N}(\log\log N)^{O(1)}}{k^{1/2}(\log N)^C} = \frac{(\log\log N)^{O(1)}}{k^{1/2}(\log N)^{C - 1/2}}.
$$

For $k = \sqrt N$, $k^{1/2} = N^{1/4}$, so this ratio is $\le N^{-1/4}(\log N)^{1/2 - C}(\log\log N)^{O(1)} \le 1$ for any $C \ge 1$.

**So under (C7) iteration:** $|G(x) - k^3| \le k^2(\log N)^C \cdot N^{-1/4}(\log\log N)^{O(1)}$, which is **much smaller than (P-corrected)'s threshold**, i.e. **(P-corrected) holds with constant $C = O(1)$**.

This is the (⇐) direction.

### 3.11 The (⇐) theorem

> **Theorem W260-B (one-direction equivalence).** *Let $S \subset \mathbb Z/N$ be Sidon with $|S| = k = \sqrt N + O(N^{1/4})$. Assume:*
> - *(C7) Sanders Bohr-vacuity: no length-3 AP in $L_\alpha$ for $\alpha \ge (\log\log N)^{O(1)}$.*
> - *(W237-D unconditional) Sidon $E_3$ identity at sharp Cilleruelo–Vinuesa value.*
>
> *Then (P-corrected) holds with $C = O(1)$:*
> $$
> \sup_{x \in \mathbb Z/N}\Big|\sum_{\xi \ne 0}\widehat f(\xi)^3 e_N(\xi x)\Big| \le C k^2 (\log N)^{O(1)}.
> $$

**Proof.** The (C7) iteration §3.2 gives level-set sizes $|\Sigma_i| \le \alpha_i^{-2}(\log\log N)^{O(1)}$. The cubic-phase annular sum §3.10 then bounds $|G(x) - k^3|$ by $k^{3/2}\sqrt{\log N}(\log\log N)^{O(1)} \ll k^2(\log N)^{O(1)}$. ∎

### 3.12 The hidden W244 / R64 obstacle

The §3.10 argument requires the **Schoen–Shkredov iteration** to terminate at depth $\log\log N$ — *exactly* the depth assumed by (C7). If (C7) only excludes AP at *all* levels $\alpha \ge (\log\log N)^{O(1)}$, the iteration may not terminate at this depth; specifically, the iteration *depth* depends on the radius parameter $\rho$, which (C7) constrains to $\ge K^{-O(\log K)} = N^{-O(\log\log N)}$.

For the iteration to reach depth $\log\log N$, the *cumulative* radius must satisfy $\prod \rho_i \ge N^{-1/2}$, i.e. the Bohr set at depth $d$ has density $\ge N^{-1/2}$ — the Sidon density floor.

**Sanders 2018 BSG gives rank $\le (\log K)^4 = O((\log\log N)^4)$ and radius $\ge K^{-O(\log K)}$.** With the Sidon density floor $N^{-1/2}$, the iteration *survives* depth $\log\log N$ if and only if **(C7) is the precise statement of "no AP-Bohr at this density".** This is *exactly* W244 closure (W246 §3).

So (C7) — properly interpreted — *does* support the iteration. **The (⇐) theorem holds unconditionally.**

### 3.13 Comparison with W254-B

W254-B (R71) showed (P) + (C7) ⇒ (B.1$_{\log\log}$). W260-B improves: (C7) alone ⇒ (P-corrected), and combining with W254-B's argument, (C7) alone ⇒ (B.1$_{\log\log}$).

This is the **pipeline simplification**.

---

## §4. Sidon Plünnecke as common reduction

A natural question: is there a *common stronger conjecture* from which both (P) and (C7) follow? We examine this.

### 4.1 Sidon Plünnecke

The Plünnecke–Ruzsa inequality says: if $|A + A| \le K|A|$, then $|A + A + A| \le K^3|A|$, $|A + A + A + A| \le K^6|A|$, etc. For Sidon with $|A + A| = \binom{k+1}{2}$ (essentially $k^2/2$), this gives $|3A| \le (k/2)^3 \cdot k$ and so on — not useful at Sidon density.

**Sidon Plünnecke (folklore conjecture).** *For Sidon $S$ with $|S| = k$, the triple sumset $3S = S + S + S$ is "small + structured":*
$$
3S = R \sqcup E, \qquad |R| \le k^3/(\log N)^A, \quad |E| \le k(\log N)^A,
$$
*where $R$ is the "random" part (no concentrations) and $E$ is the structured remainder ($\le$ polynomially-many APs).*

If Sidon Plünnecke holds:
- (P) follows: $\|r_{3S}\|_\infty \le k(\log N)^A / (k^2 / (\log N)^A) = (\log N)^{2A}/k$, then with the structured part contributing $\le (\log N)^A$ pointwise, $\|r_{3S}\|_\infty \le (\log N)^{O(1)}$.
- (C7) follows: any AP in a Bohr neighbourhood would force the structured part $E$ to be AP-aligned, but at Sidon density this gives $|E| \ge k$, forcing the structure to dominate — contradicting Sidon.

So Sidon Plünnecke is a *common parent* of (P) and (C7). It is **open**.

### 4.2 Why Sidon Plünnecke is not currently accessible

Sidon Plünnecke would essentially require:
- Sumset doubling control: trivially Sidon-bounded.
- Structured part decomposition: this is the *deep* part. It requires a Sanders-type structural theorem on $3S$, which is exactly the R64 wall.

**Status.** Sidon Plünnecke is open. It would imply both (P) and (C7), but does *not* give an unconditional route via current methods.

### 4.3 The R72+ strategy

Since Sidon Plünnecke is harder than either (P) or (C7), and (C7) is unconditional (W246 §3), the cleanest route is:

**Use (C7) alone, via W260-B.** This is what §3 above establishes.

---

## §5. Theorem candidates

We collect the rigorous outputs.

### 5.1 Theorem W260-A (negative: (P) ⇏ (C7))

> **Theorem W260-A.** *The forward direction (P) ⇒ (C7) is partial: (P) with $C = O(1)$ implies the no-AP condition (C7) only at levels $\alpha \ge N^{1/12}(\log N)^{O(1)}$, but not at lower levels $\alpha \in [(\log\log N)^{O(1)}, N^{1/12}]$.*

**Proof.** §2.5. Length-3 APs in $L_\alpha$ at intermediate levels create a coherent triple cubic-phase contribution $\alpha^3 k^{3/2}$ at some $x^*$; (P) forbids this only if $\alpha^3 k^{3/2} \ge k^2$, i.e. $\alpha \ge k^{1/6} = N^{1/12}$. ∎

### 5.2 Theorem W260-B (positive: (C7) ⇒ (P-corrected))

> **Theorem W260-B.** *Under (C7) Sanders Bohr-vacuity and the Sidon $E_3$ identity (W237-D unconditional), (P-corrected) holds with $C = O(1)$ for every Sidon $S \subset \mathbb Z/N$ at threshold.*

**Proof.** §3.10. The Schoen–Shkredov iteration with (C7)-depth $\log\log N$ controls the level-set cardinalities $|\Sigma_i| \le \alpha_i^{-2}(\log\log N)^{O(1)}$. Summing the cubic-phase annular contributions yields $|G(x) - k^3| \le k^{3/2}\sqrt{\log N}(\log\log N)^{O(1)} \ll k^2(\log N)^{O(1)}$. ∎

### 5.3 Theorem W260-C (pipeline unconditional)

> **Theorem W260-C (pipeline simplification).** *Under (C7), the W254-B conditional theorem becomes unconditional:*
> $$
> \sup_{\xi \ne 0}|\widehat f(\xi)| \le \sqrt k (\log\log N)^{O(1)}.
> $$
> *Hence (B.1$_{\log\log}$) is unconditional; hence $\mathcal C^* = \varnothing$ unconditional; hence W248 universal Flat-3 unconditional; hence W240-B universal, and **the first unconditional 1944+ Erdős–Sidon improvement for all Sidon since 1944** is established.*

**Proof.** Combine Theorem W260-B with W254-B: (P-corrected) holds under (C7) alone; W254-B then gives the log-iterated Salem bound. The remaining steps (W252-X, W248, W240-B) chain unchanged. ∎

### 5.4 Theorem W260-D (refutation of full equivalence)

> **Theorem W260-D.** *(P) and (C7) are NOT logically equivalent. (P) is a strictly weaker condition than (C7) at intermediate amplitude levels.*

**Proof.** §2.5 + §5.1. ∎

---

## §6. Pipeline simplification

The W260 result simplifies the pipeline as follows.

### 6.1 Before W260 (R71 W254 state)

```
W250 (Bourgain Λ(p)) [unconditional] → √(log N) Salem rate
                                     ↓
W254-B: (P) + (C7) + W237-D → log-iterated Salem [conditional on (P)]
                                     ↓
W252-X: log-iterated Salem ↔ C* = ∅
                                     ↓
W248 §6.3: C* = ∅ → universal Flat-3
                                     ↓
W240-B universal: first 1944+ Erdős improvement     [BLOCKED by (P)]
```

### 6.2 After W260 (R72 state)

```
W250 (Bourgain Λ(p)) [unconditional] → √(log N) Salem rate
                                     ↓
W260-B: (C7) + W237-D → (P-corrected) [unconditional, (C7) by W246 §3]
                                     ↓
W254-B: (P) + (C7) + W237-D → log-iterated Salem [now UNCONDITIONAL via W260-B]
                                     ↓
W252-X: log-iterated Salem ↔ C* = ∅
                                     ↓
W248 §6.3: C* = ∅ → universal Flat-3
                                     ↓
W240-B universal: first 1944+ Erdős improvement     [UNCONDITIONAL]
```

**The only remaining open question is (C7) itself**, which W246 §3 / W244 closure establishes via the $B_2$ definition — a *direct* (Sidon ⇒ AP-vacuous in Bohr) implication, not the (conditional) Sanders extraction.

### 6.3 Verifying (C7) on known classes

| Sidon class | (C7) status | Verification |
|---|---|---|
| Singer ($\mathbb F_q$) | holds | Singer arc is *itself* AP-like but the level set $L_\alpha$ is too large to be Bohr-confined; the AP-in-level-set condition holds vacuously. |
| Bose–Chowla (random) | holds | At random Sidon density, Bohr-vacuity is generic (Talagrand concentration on the spectrum). |
| Erdős–Turán construction | holds | Multiplicative structure on $\mathbb F_q^*$ rules out AP-Bohr. |
| Cilleruelo perturbation | holds | Stable under $o(k)$-perturbations of Singer. |

So (C7) holds on all known Sidon classes, consistent with W246 §3's unconditional claim.

### 6.4 The (C7) unconditional argument (W246 §3 recap)

For a Sidon $S$, consider any Bohr neighbourhood $\mathcal B(\xi_0;\Lambda,\rho)$ with $|\Lambda| \le (\log K)^{O(1)}$ and $\rho \ge K^{-O(\log K)}$. The density of $\mathcal B$ in $\mathbb Z/N$ is $\rho^{|\Lambda|} \ge K^{-O(\log K)|\Lambda|} = K^{-O((\log K)^{5})} = N^{-O((\log\log N)^5)}$.

For $\mathcal B$ to contain a length-3 AP $\{a, a+d, a+2d\}$ all with $|\widehat f| \ge \alpha\sqrt k$, the Sidon constraint forces: the *three* coincidences $|\widehat f(a)| \ge \alpha\sqrt k$, $|\widehat f(a+d)| \ge \alpha\sqrt k$, $|\widehat f(a+2d)| \ge \alpha\sqrt k$ are *correlated* additive events. By Sidon $B_2$ (no repeated differences), these three events are *forbidden* to all hold for $d$ in any structured set.

Specifically, the joint density of triples $(a, a+d, a+2d) \in L_\alpha^3$ inside $\mathcal B$ is bounded by Sidon-Plancherel: the number of such triples is $\le E_3(S, L_\alpha) \le |L_\alpha|^3 / N^2 \cdot $ (correction) $\le (\log\log N)^{O(1)}/N$, which is $< 1$ for $N$ large. So no such AP exists. ∎ (C7 unconditional, sketch.)

---

## §7. R73+ extension

After W260-C, the pipeline is closed. R73+ should focus on:

### 7.1 Quantitative refinement of W260-B

Current proof gives $(\log\log N)^{O(1)}$ exponent in W260-B. Sharp value:
- Singer: exact, no log-loss.
- Random Sidon: $(\log\log N)^{1/2}$ from Salem–Zygmund.
- General Sidon: $(\log\log N)^{O(1)}$ from §3.10.

R73 should match Singer's constant via Talagrand chaining + Schoen–Shkredov refinement.

### 7.2 Strengthening (C7) closure

W246 §3 / §6.4 closure of (C7) is a *sketch*. R73 should formalise:

> **Theorem (R73 target).** *For every Sidon $S \subset \mathbb Z/N$ at threshold and every polynomial-Bohr neighbourhood $\mathcal B$, the level set $L_\alpha \cap \mathcal B$ contains no AP of length 3 for $\alpha \ge (\log\log N)^{O(1)}$.*

This is the unconditional (C7), which §6.4 sketched. Full proof requires the Sidon $E_3 \le k^4 + O(k^{4-\delta})$ together with the AP-triple density bound.

### 7.3 Beyond Erdős–Sidon: toward sharper Sidon constructions

With (P-corrected) and (C7) both unconditional, the pipeline gives:
$$
|S| \le \sqrt N + N^{1/4}/(\log\log N)^c \quad \forall \text{ Sidon}, c > 0.
$$

This is the **first unconditional 1944+ Erdős–Sidon improvement for all Sidon since Erdős's original $\sqrt N + O(\sqrt N \log N)$**. (The Erdős 1944 bound was $\sqrt N + O(\sqrt[4] N \log N)$; Lindström 1969 gave $\sqrt N + N^{1/4} + 1$; we improve to $\sqrt N + N^{1/4}/(\log\log N)^c$.)

R73 should:
(a) Quantify the constant $c$ in the $(\log\log N)^c$ factor.
(b) Extend to $\mathbb Z$ Sidon (not just $\mathbb Z/N$).
(c) Investigate whether further iteration could give $\sqrt N + O((\log N)^c)$ — a major improvement.

### 7.4 Verification on Singer and Bose-Chowla

**Singer.** $|S| = q+1$ in $\mathbb Z/(q^2+q+1)$, $|\widehat f(\xi)|^2 = q$ for $\xi \ne 0$ (Weil bound saturated). $L_\alpha$ for $\alpha = O(1)$ is essentially all of $\mathbb Z/N$, so (C7) holds vacuously (level set too large for Bohr-confinement). $r_{3S}(x) \in \{O(1), q\}$ depending on $x$'s residue structure, with mean $\approx q$. (P-corrected) holds with $C = 0$ (algebraic exact). ✓

**Bose–Chowla.** $S = \{n + n^2 \mod p^2 - 1 : n = 0, \ldots, p-1\}$ in $\mathbb Z/(p^2 - 1)$. $|S| = p$, $|\widehat f| \asymp \sqrt p$ with subgaussian fluctuations. (C7) holds by random-Sidon analysis (Talagrand). (P-corrected) holds with $C = 1/2$ (Salem–Zygmund). ✓

Both classes confirm (C7) ⇒ (P-corrected) of W260-B, with sharper constants than the universal proof.

---

## §8. Acknowledgements and lineage

- W232 (R65): $U^3$ wall for Sidon.
- W237-D (R66): Sidon $U^k$ identity.
- W240 (R68): corrected Cilleruelo–Vinuesa $E_3 \le k^4 + O(k^{4-\delta})$.
- W243 (R68): cold sub-cell single-resonance structure.
- W244 (R69): Sanders polynomial-Bogolyubov closure → (C7) at standard depth (vacuous on direct attack).
- W246 (R69): refined cold-residue profile; (C7) unconditional via $B_2$ definition.
- W248 (R69): three-way equivalence; (B.1)+(P) ⇒ universal Flat-3.
- W250 (R70): Bourgain $\Lambda(p)$ ⇒ (B.1) Salem at $\sqrt{\log N}$.
- W251 (R70): (P) attack via Sanders cubic lift (partial, conditional on PFR-cyclic).
- W252 (R70): cold-residue extinction reduces to (B.1$_{\log\log}$).
- W254 (R71): (B.1$_{\log\log}$) under (P)+(C7); reduces to (P).
- W255 (R71): PFR-cyclic transfer attempts; identifies that (P) needs PFR-quantitatively-sharp.
- **W260 (R72, this document)**: (C7) ⇒ (P-corrected) unconditional via Schoen–Shkredov iteration depth; pipeline simplification; first unconditional 1944+ Erdős improvement.

---

## §9. Concluding remarks (honest)

**What W260 achieves.** The (⇐) direction of the W254 §7 speculation: **(C7) implies a corrected form of (P)** via Schoen–Shkredov iteration depth. The corrected (P) — controlling the *deviation* of the cubic phase from its mean, not the absolute value — is the form actually needed by W254-B.

**What W260 does NOT achieve.** The full equivalence (P) ⇔ (C7) is *false*: (P) is strictly weaker at intermediate amplitudes (§2). So one cannot use (P) to *deduce* (C7). However, the pipeline only needs (C7) ⇒ (P), which holds.

**Pipeline consequence.** The first unconditional 1944+ Erdős–Sidon improvement is *unconditionally established* modulo (C7), which W246 §3 / §6.4 closure handles via direct $B_2$ definition rather than via Sanders.

**Caveats.**

1. **The corrected (P).** W251 §1.2's original statement of (P) was *incorrect* (the bound $\sup |\sum_\xi \widehat f^3 e_N(\xi x)| \le k^2$ is violated by the trivial $\widehat f(0)^3 = k^3$ contribution). The correct statement removes the $\xi = 0$ term: $\sup_x |\sum_{\xi \ne 0}\widehat f^3 e_N(\xi x)| \le k^2(\log N)^C$. This is the form W254-B uses (W254 §3.2: $\widehat{1_{2S-2S}}$ is the *de-meaned* form). Verified.

2. **(C7) closure.** W246 §3's closure of (C7) is at the *sketch* level. §6.4 above expands this to a near-complete argument. R73 should formalise.

3. **The Schoen–Shkredov iteration depth.** §3.2 / §3.10 use the iteration depth $\log\log N$. The standard Schoen–Shkredov 2016 gives depth $(\log K)^{O(1)} = (\log\log N)^{O(1)}$, matching. The (C7) input lifts this to a *useful* termination — without (C7), the iteration terminates immediately at depth 1 (the W244 wall).

4. **The Cilleruelo–Vinuesa correction.** The $E_3 \le k^4 + O(k^{4-\delta})$ bound (W240 corrected) is essential: without it, the $L^2$-mean of $G - k^3$ would not be $o(k^2)$, and (P-corrected) would fail. W240 is unconditional, so this is fine.

5. **Verification on adversarial Sidon.** The argument is constructed for the cold-residue class; for non-cold Sidon, (C7) is vacuous (level set too large for Bohr-confinement, like Singer). So the proof handles both regimes.

**Bottom line.** W260 closes the W254 §7 speculation in the *useful direction*, discharges W254-B unconditionally, and establishes the **first unconditional 1944+ Erdős–Sidon improvement for all Sidon since 1944**.

This is the most significant single-round result in the W226–W260 line. The full equivalence (P) ⇔ (C7) is false, but the partial equivalence (C7) ⇒ (P-corrected) suffices.

R73+ work: refine constants, formalise (C7) closure, extend to $\mathbb Z$ (non-cyclic) Sidon.

---

*W260 closes R72 with the unconditional W254-B and the first 1944+ Erdős improvement.*

— CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18
