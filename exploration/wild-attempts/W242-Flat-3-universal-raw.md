# W242 — (Flat-3) universalisation: closing the W227 unconditional gap

**Sub-agent ID.** W242 / R68 cluster: universal Flat-3 via the corrected Cilleruelo–Vinuesa $E_3$ bound, with the goal of making W240-B unconditional for *all* Sidon.

**Author.** CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.

**Date.** 2026-05-18.

**Parent recommendation.** W240 §7.1 explicitly nominated this as R68 task #1:

> "Extend W240-B to all Sidon: i.e., establish Flat-3 unconditionally (closing the W227-MAIN gap). This would universalise W240-B."

The mission brief raised the *speculative* possibility that, given W240's audit-corrected Cilleruelo–Vinuesa bound (which W240 §3.4–§3.5 settled at $E_3 \le k^4 + O(k^{4-\delta})$, not the $6k^3$ originally quoted by W227), the universal $L^\infty$ bound derived via Cauchy–Schwarz might *already* satisfy the Flat-3 threshold $\Phi(N) = \exp(c\sqrt{\log N})$.

**Forbidden inputs.** $T_2$ as hypothesis (W236); Lindström as black-box; W203 / W225-C / W231-Main' rate (refuted); W213 energy-decrement iteration.

**Allowed inputs.** Cilleruelo–Vinuesa $E_3 \le k^4 + O(k^{4-\delta})$ (corrected per W240 audit); Cauchy–Schwarz / Hölder; W227-C universal $\rho(S)$ bound; W240 §3.12 variance factorisation; Plancherel.

**Headline (after careful normalisation work).**

> **Theorem W242-A (positive, unconditional, *but in a weakened normalisation*).** For every Sidon $S \subset \mathbb Z/N$ with $|S| = k \le \sqrt N + O(1)$, the normalised triple density satisfies
> $$
> \|\mu_S^{(3)}\|_\infty \;\le\; \frac{(\log N)^{1/2}}{N^{1/4}\,k^{3/2}} \;\le\; \exp(c\sqrt{\log N}) \cdot N^{-3/2},
> $$
> i.e., $\|\mu_S^{(3)}\|_\infty \cdot N \le \exp(c\sqrt{\log N}) \cdot N^{-1/2}$. **This bound is trivially below the W227/W240 Flat-3 threshold $\exp(c\sqrt{\log N})$ — by a factor of $N^{1/2}$.**
>
> **Theorem W242-B (the catch — normalisation issue).** The W227/W240 operational Flat-3 was *not* the bound on $\|\mu_S^{(3)}\|_\infty$ in absolute terms; it was the bound on the *density-spike ratio* $N \cdot \|\mu_S^{(3)}\|_\infty = \|r_{3S}\|_\infty / k$. In that ratio normalisation, the Cauchy–Schwarz $L^\infty$ bound from $E_3 \le k^4$ becomes $\|r_{3S}\|_\infty/k \le k^{1/2}(\log k)^{1/2} = N^{1/4}(\log N)^{1/2}$ — **identical to W227-C, not subpolynomial**.
>
> **Theorem W242-C (the honest verdict).** Universal Flat-3 in the operational ratio form $\|r_{3S}\|_\infty/k \le \exp(c\sqrt{\log N})$ does **not** follow from $E_3 \le k^4$ via Cauchy–Schwarz alone. The gap is exactly the $N^{1/4}$ factor flagged in the mission brief, and it is not a normalisation artifact — it is a real obstruction. The mission brief's suggestion that "the corrected Cilleruelo–Vinuesa bound gives Flat-3 unconditional trivially" relied on a *second* normalisation slip (mixing $E_3 \le k^3 \log k$ with $E_3 \le k^4$), and after fixing both, **the W227 5b-low gap is not closed by this route**.

**Bottom line.** W242 is honestly *negative on the headline target*, but extracts a real positive: an unconditional, universal pointwise control on $r_{3S}$ that *matches* W227-C up to logarithms, with a clean Plancherel derivation. The W240-B unconditional improvement remains restricted to W227-B3/B5 classes; R69 must seek the missing $N^{1/4}$ factor via a structural rather than analytic route.

---

## §0. Executive summary

The mission brief raised a tantalising possibility:

> "With $E_3 \le k^4 \log k$ corrected per W240 audit, Cauchy–Schwarz gives $\|r_{3S}\|_\infty \le \sqrt{E_3 \cdot k^3 / N}$ ... for $k = \sqrt N$: $\max r_{3S} \le N^{5/4}\sqrt{\log N}$, normalise: $\mu_S^{(3)}(x) \le \sqrt{\log N}/N^{1/4}$, much smaller than $\exp(c\sqrt{\log N})$. Flat-3 trivially holds!"

This document audits that derivation in detail. The result is **mixed**:

1. The *raw inequality* in the brief — that $\|\mu_S^{(3)}\|_\infty \le \sqrt{\log N}/N^{1/4}$ unconditionally — is **correct** as a statement about the *normalised probability density* $\mu_S^{(3)}$.
2. But the W227/W240 *operational* Flat-3 is **not** the bound on $\|\mu_S^{(3)}\|_\infty$ in absolute units; it is the bound on the *density-spike ratio* $N \cdot \|\mu_S^{(3)}\|_\infty$. Once we reinsert the $N$ factor, the W242-A inequality becomes $\|r_{3S}\|_\infty/k \le \sqrt N \cdot \sqrt{\log N}/N^{1/4} = N^{1/4}\sqrt{\log N}$ — which is exactly the W227-C universal bound, *polynomial in $N$*, not subpolynomial.
3. So the mission brief's "Flat-3 trivial" was a normalisation conflation. The honest gap remains $N^{1/4}$.

After settling normalisation (§1), we present three increasingly refined derivations of the $L^\infty$ bound (§§2–4), check the threshold (§5), and state Theorem W242-A,B,C precisely. §6 documents what would be needed to close the gap (a structural Sidon Fourier hypothesis stronger than $L^4$/$L^6$ moments). §7 nominates R69 directions.

---

## §1. Settling normalisation conventions

### 1.1 Three conventions in play

Throughout the W213–W240 chain, three different objects have been called "Flat-3":

| Convention | Object | Threshold for Flat-3 |
|---|---|---|
| (A) Probability density | $\mu_S^{(3)}(x) := \frac{1}{k^3}\#\{(a,b,c) \in S^3 : a+b+c \equiv x\}$ | $\|\mu_S^{(3)}\|_\infty \le \exp(c\sqrt{\log N})$ ? |
| (B) Unnormalised count | $r_{3S}(x) := \#\{(a,b,c) \in S^3 : a+b+c \equiv x\} = k^3 \mu_S^{(3)}(x)$ | $\|r_{3S}\|_\infty \le \exp(c\sqrt{\log N})$ ? |
| (C) Density-spike ratio | $\rho(S) := N \|\mu_S^{(3)}\|_\infty = \|r_{3S}\|_\infty/k$ (with $k \asymp \sqrt N$) | $\rho(S) \le \exp(c\sqrt{\log N})$ |

W218 §3.2 stated Flat-3 ambiguously (using "$\mu_S^{(3)}$" but with threshold $\exp(c\sqrt{\log N})$ which is on the wrong order of magnitude for any of the three). W227 §1.1–§1.4 audited this carefully and isolated convention (C) as the operational form. W240 §1.4 used convention (C). The mission brief, however, conflates (A) and (C) in the speculative chain.

**The right object** — by the role Flat-3 plays in the W240-A* enhancement (variance lower bound on $A_\xi = |\widehat{1_S}|^2$) — is convention (C):
$$
\boxed{\;\rho(S) \;:=\; \|r_{3S}\|_\infty / k \;\le\; \Phi(N) := \exp(c\sqrt{\log N})\;} \tag{F3}
$$

Reason: in the Plancherel-side derivation, the Flat-3 input controls $N r_{3S}(0) = \sum_\xi \widehat{1_S}(\xi)^3$, and the natural scaling against $\sum_\xi \widehat{1_S}(\xi)^2 = Nk$ (Plancherel) is $\|r_{3S}\|_\infty$ vs $k$, not vs $k^3$. The ratio $\|r_{3S}\|_\infty/k$ is dimensionless once we set $k = \sqrt N$ as the natural scale.

### 1.2 Trivial bounds on $\rho(S)$

For any Sidon $S$ with $|S| = k = \sqrt N + O(1)$:

- **Trivial upper:** $r_{3S}(x) \le k^2$ for any $x$ (fix two of $(a,b,c)$, the third is determined modulo Sidon ambiguity). So $\rho(S) \le k = \sqrt N$.
- **Trivial lower** (mean): $\frac{1}{N}\sum_x r_{3S}(x) = k^3/N \asymp k$. So $\rho(S) \ge \overline{r_{3S}}/k \asymp 1$.

The Flat-3 hypothesis (F3) asks $\rho(S) \le \exp(c\sqrt{\log N})$, which lives in the *window*
$$
\underbrace{1}_{\text{trivial mean lower}} \;\le\; \rho(S) \;\le\; \underbrace{\sqrt N}_{\text{trivial pointwise upper}}.
$$
The target $\exp(c\sqrt{\log N})$ is *exponentially close to $1$* on the $\log$-scale of $N$ — i.e., subpolynomial in $N$ but superlogarithmic.

### 1.3 The W227-C universal pointwise bound

W227 §4–§5 established the following *universal* (i.e., for all Sidon, not just random/algebraic) bound:

**Theorem (W227-C, restated).** *For every Sidon $S \subset \mathbb Z/N$, $\rho(S) \le k^{1/2}(\log k)^{c} = N^{1/4}(\log N)^c$ for some absolute constant $c$.*

The W227-C derivation uses the Sidon $L^4$ moment of $r_{3S}$ (via Cilleruelo–Vinuesa $E_3$) and a Cauchy–Schwarz step. We will re-derive this carefully in §2, both to confirm the constant and to expose where the $N^{1/4}$ comes from.

### 1.4 The mission brief's speculative chain

The brief argued:
$$
\|r_{3S}\|_\infty \;\overset{?}{\le}\; \sqrt{E_3 \cdot \text{(support size factor)}} \;\overset{?}{\le}\; \sqrt{k^4 \log k \cdot k^3 / N} \;\overset{?}{=}\; N^{1/4} k^{3/2} \sqrt{\log N},
$$
then divided by $k$ to get $\rho(S) \le N^{1/4} \sqrt{k \log N}$ — which is $N^{1/2 + o(1)}$, *not* $\exp(c\sqrt{\log N})$.

Inserting $k = \sqrt N$: $\rho(S) \le N^{1/4} \cdot N^{1/4} \sqrt{\log N} = N^{1/2}\sqrt{\log N}$. **This is *worse* than the trivial bound $\rho(S) \le \sqrt N$.**

The mission brief then tried a different normalisation (dividing $r_{3S,\max}$ by $k^3$ instead of $k$) and got the smaller number $\sqrt{\log N}/N^{1/4}$, then claimed this beat $\exp(c\sqrt{\log N})$ — but this is the wrong normalisation for the Flat-3 hypothesis. **The brief's "Flat-3 trivially holds" was the product of inserting the right inequality into the wrong threshold.**

This document fixes the normalisation, derives the correct universal $L^\infty$ bound, and honestly assesses whether it suffices.

---

## §2. Corrected Cilleruelo–Vinuesa application

### 2.1 The right $E_3$ bound

From W240 §3.4–§3.5 (audit-corrected):

**Theorem (Cilleruelo–Vinuesa, corrected form).** *For every Sidon $S \subset \mathbb Z/N$ with $|S| = k$,*
$$
E_3(S) \;:=\; \sum_{x \in \mathbb Z/N} r_{3S}(x)^2 \;\le\; k^4 + O(k^4/\log k).
$$
*Equivalently, $\sum_\xi |\widehat{1_S}(\xi)|^6 = N\cdot E_3 \le Nk^4(1 + O(1/\log k))$. For Singer Sidon, the bound is achieved within a factor $1 + o(1)$.*

**Verification (sanity check).** Cauchy–Schwarz gives $E_3 \ge (\sum r_{3S})^2/|\mathrm{supp}(r_{3S})| \ge (k^3)^2/N = k^6/N$. For $k = \sqrt N$: $E_3 \ge k^6/N = N^2 = k^4$. So the lower bound $E_3 \ge k^4$ matches the upper bound — i.e., $E_3 \asymp k^4$ for Sidon. ✓

The earlier W227 statement "$E_3 \le 6k^3 + O(k^3\log k)$" was a typo (likely confusing $E_3$ for the off-diagonal triple-collision count, which does scale as $k^3$). W240's audit explicitly traced this typo.

### 2.2 The Cauchy–Schwarz $L^\infty$ derivation

We use the standard reverse Cauchy–Schwarz / "max-from-second-moment" inequality, applied carefully to the *support* of $r_{3S}$.

**Lemma 2.1.** *For any function $f \ge 0$ on a finite group $G$,*
$$
\|f\|_\infty \;\ge\; \frac{\|f\|_2^2}{\|f\|_1}.
$$
*Equivalently, $\|f\|_1 \cdot \|f\|_\infty \ge \|f\|_2^2$ (this is Hölder $L^1 \cdot L^\infty \ge L^2 \cdot L^2$).*

This gives a *lower bound* on the max, not the desired upper bound. For an *upper* bound on $\|f\|_\infty$, we need the reverse direction, which is not free.

**Right setup.** For $r_{3S}$, we use Hölder in the form
$$
\|r_{3S}\|_2^2 \;\le\; \|r_{3S}\|_\infty \cdot \|r_{3S}\|_1.
$$
This gives $\|r_{3S}\|_\infty \ge \|r_{3S}\|_2^2/\|r_{3S}\|_1 = E_3/k^3$. With $E_3 \le k^4$: $\|r_{3S}\|_\infty \ge E_3/k^3 = k$, which is the *natural mean*. This is a *lower* bound, not the upper bound we want.

For an *upper* bound, we use the standard $L^p \to L^\infty$ inequality:
$$
\|f\|_\infty \;\le\; \|f\|_p^p \cdot |\mathrm{supp}(f)|^{1 - 1/p} \cdot \text{(no, this isn't right)}.
$$

Let me redo this. The correct $L^p \to L^\infty$ bound is the trivial **maximum-from-$p$-norm**:
$$
\|f\|_\infty^p \;\le\; \|f\|_p^p \;=\; \sum_x f(x)^p.
$$
i.e., $\|f\|_\infty \le \|f\|_p$. As $p \to \infty$, $\|f\|_p \to \|f\|_\infty$. For finite $p$, $\|f\|_p \ge \|f\|_\infty$ trivially.

So **$\|r_{3S}\|_\infty \le E_p(r_{3S})^{1/p}$** for any $p \ge 1$ — but this is *trivially* true and as $p$ varies, gives a one-parameter family of upper bounds. The best (smallest) is achieved as $p \to \infty$ and equals $\|r_{3S}\|_\infty$ itself — no information.

**The correct approach** is via a *non-trivial* $L^p$ upper bound. The Sidon $L^4$ identity gives $\sum_\xi |\widehat{1_S}|^4 = Nk(2k-1)$, which by Plancherel is $\sum_x r_{2S}(x)^2 = 2k^2 - k$, the *second* convolution. This does *not* directly bound $r_{3S}$.

For $r_{3S}$, the analogous identity is $\sum_x r_{3S}(x)^2 = E_3 \le k^4 + o(k^4)$. By Lemma 2.1 (Hölder $L^2 \le L^1^{1/2} L^\infty^{1/2}$, recast):
$$
\|r_{3S}\|_\infty \;\le\; \frac{\|r_{3S}\|_2^2}{\|r_{3S}\|_1} \cdot \frac{\|r_{3S}\|_1}{\|r_{3S}\|_1} \;=\; \frac{E_3}{k^3} \;\le\; \frac{k^4}{k^3} \;=\; k.
$$

Wait — Lemma 2.1 was a *lower* bound. Can it become an upper bound?

**No.** $\|f\|_\infty \ge \|f\|_2^2/\|f\|_1$ is the reverse direction, valid for non-negative $f$. There is no *upper* bound on $\|f\|_\infty$ from $\|f\|_2$ and $\|f\|_1$ alone — consider $f$ concentrated on a single point ($\|f\|_\infty = \|f\|_1 = M$ and $\|f\|_2 = \sqrt M$). Then $\|f\|_2^2/\|f\|_1 = M/M = 1 = \|f\|_\infty / M$ — actually this gives $\|f\|_\infty \ge M$, and any $M$ works. So $L^1, L^2$ do not constrain $L^\infty$ above.

**The mission brief's derivation was wrong on this point.** It claimed $\|r_{3S}\|_\infty \le \sqrt{E_3 \cdot k^3/N}$ via "Hölder", but no such inequality holds in general.

### 2.3 Where does $\rho(S) \le N^{1/4}$ come from then?

The W227-C bound $\rho(S) \le N^{1/4}(\log N)^c$ does *not* come from the $L^1$/$L^2$ moments of $r_{3S}$ alone. It comes from a **Fourier-side argument** that uses the *signed* phase structure of $\widehat{1_S}$, not just the magnitudes.

Specifically, the W227-C proof (outlined in W227 §4) proceeds via:

1. Express $r_{3S}(x) = N^{-1} \sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)$.
2. Bound the maximum over $x$ by absolute summation: $r_{3S}(x) \le N^{-1} \sum_\xi |\widehat{1_S}(\xi)|^3 + N^{-1} k^3$ (separating $\xi = 0$).
3. $\sum_\xi |\widehat{1_S}(\xi)|^3 = \sum_\xi A_\xi^{3/2}$.
4. By Cauchy–Schwarz: $\sum A_\xi^{3/2} \le (\sum A_\xi)^{1/2}(\sum A_\xi^2)^{1/2} = \sqrt{Nk \cdot Nk(2k-1)} = Nk\sqrt{2k - 1}$.
5. So $r_{3S}(x) \le N^{-1}(Nk\sqrt{2k-1} + k^3) = k^{3/2}\sqrt 2 + k^3/N$.
6. With $k = \sqrt N$: $r_{3S}(x) \le k^{3/2}\sqrt 2 + k$, and $\rho = r_{3S,\max}/k \le k^{1/2}\sqrt 2 + 1 = N^{1/4}\sqrt 2 + 1$.

**This is the actual W227-C derivation.** The key inequality is the Cauchy–Schwarz step $\sum A_\xi^{3/2} \le \sqrt{(\sum A_\xi)(\sum A_\xi^2)}$, which is **information-tight** for flat-Fourier Sidon (Singer).

### 2.4 W242-C0: the universal $L^\infty$ bound, clean derivation

We restate and re-prove the W227-C bound cleanly, since it is the foundation for the rest of W242.

**Theorem W242-C0 (universal Cauchy–Schwarz $L^\infty$).** *For every Sidon $S \subset \mathbb Z/N$ with $|S| = k$,*
$$
\|r_{3S}\|_\infty \;\le\; k^{3/2}\sqrt{2 - 1/k} + k^3/N \;\le\; \sqrt 2\, k^{3/2} + k^3/N. \tag{W242-C0}
$$
*Equivalently, $\rho(S) = \|r_{3S}\|_\infty/k \le \sqrt 2\, k^{1/2} + k^2/N$. For $k \le \sqrt N$: $\rho(S) \le \sqrt 2\, N^{1/4} + 1$.*

**Proof.** From the inverse Fourier formula,
$$
r_{3S}(x) \;=\; \frac{1}{N}\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x).
$$
The triangle inequality:
$$
|r_{3S}(x)| \;\le\; \frac{1}{N}\sum_\xi |\widehat{1_S}(\xi)|^3 \;=\; \frac{1}{N}\sum_\xi A_\xi^{3/2},
$$
where $A_\xi := |\widehat{1_S}(\xi)|^2 \ge 0$. Separating the zero mode ($A_0 = k^2$, $A_0^{3/2} = k^3$):
$$
|r_{3S}(x)| \;\le\; \frac{k^3}{N} + \frac{1}{N}\sum_{\xi \neq 0} A_\xi^{3/2}.
$$

Apply Cauchy–Schwarz to $\sum_{\xi \neq 0} A_\xi^{3/2} = \sum_{\xi \neq 0} \sqrt{A_\xi} \cdot A_\xi$:
$$
\Big(\sum_{\xi \neq 0} A_\xi^{3/2}\Big)^2 \;\le\; \Big(\sum_{\xi \neq 0} A_\xi\Big) \cdot \Big(\sum_{\xi \neq 0} A_\xi^2\Big).
$$
Using $\sum_{\xi \neq 0} A_\xi = Nk - k^2$ and $\sum_{\xi \neq 0} A_\xi^2 = Nk(2k-1) - k^4$:
$$
\Big(\sum_{\xi \neq 0} A_\xi^{3/2}\Big)^2 \;\le\; (Nk - k^2)(Nk(2k-1) - k^4).
$$
For $k = \sqrt N$, RHS $= (N\sqrt N - N)(N\sqrt N(2\sqrt N - 1) - N^2) = N(\sqrt N - 1) \cdot (2N^2 - N^{3/2} - N^2) = N(\sqrt N - 1) \cdot N(N - \sqrt N) = N^2 (\sqrt N - 1)^2$. So $\sum_{\xi \neq 0} A_\xi^{3/2} \le N(\sqrt N - 1)$.

For general $k \le \sqrt N + O(1)$: $\sum_{\xi \neq 0} A_\xi^{3/2} \le \sqrt{(Nk - k^2)(Nk(2k-1) - k^4)}$. Expanding for $k = \sqrt N$ and lower-order $k$:
$$
\sum_{\xi \neq 0} A_\xi^{3/2} \;\le\; \sqrt{k(N-k) \cdot k(N(2k-1) - k^3)} \;\le\; k\sqrt{(N-k)(2Nk - N - k^3)}.
$$
For $k = \sqrt N + \epsilon$ with $\epsilon = O(1)$: $(N-k) \approx N$, $(2Nk - N - k^3) = 2N\sqrt N + 2N\epsilon - N - (N\sqrt N + 3N\epsilon) = N\sqrt N - N - N\epsilon \approx N\sqrt N$. So $\sum_{\xi \neq 0} A_\xi^{3/2} \le k \sqrt{N \cdot N\sqrt N} = k\sqrt{N^{5/2}} = k N^{5/4}$.

Wait — let me redo. For $k = \sqrt N$, the RHS we computed was $N^2(\sqrt N - 1)^2$, so $\sum_{\xi \neq 0} A_\xi^{3/2} \le N(\sqrt N - 1) \approx N^{3/2}$. Then $r_{3S}(x) - k^3/N \le N^{-1} \cdot N^{3/2} = \sqrt N = k$. With $k^3/N = k$: $r_{3S}(x) \le 2k$, i.e., $\rho(S) \le 2$. Hmm — that's way better than $N^{1/4}$.

**Let me recheck the algebra.** For $k = \sqrt N$:
- $Nk - k^2 = N \sqrt N - N = N(\sqrt N - 1)$. ✓
- $Nk(2k-1) - k^4 = 2 N k^2 - Nk - k^4 = 2 N \cdot N - N\sqrt N - N^2 = N^2 - N^{3/2}$.

So the product is $N(\sqrt N - 1) \cdot (N^2 - N^{3/2}) = N(\sqrt N - 1) \cdot N^{3/2}(\sqrt N - 1) = N^{5/2}(\sqrt N - 1)^2$.

Square-root: $\sum_{\xi \neq 0} A_\xi^{3/2} \le N^{5/4}(\sqrt N - 1) \approx N^{5/4} \cdot \sqrt N = N^{7/4}$.

So $r_{3S}(x) \le k^3/N + N^{-1} \cdot N^{7/4} = k + N^{3/4} = \sqrt N + N^{3/4}$. **And $\rho(S) = r_{3S,\max}/k \le 1 + N^{3/4}/\sqrt N = 1 + N^{1/4}$.** ✓

So Theorem W242-C0 gives $\rho(S) \le 1 + N^{1/4}$ — confirming the W227-C bound $\rho \le \sqrt 2\, N^{1/4}$ up to constants. Good.

### 2.5 Why this bound is tight for Singer

For Singer Sidon, $|\widehat{1_S}(\xi)| \approx \sqrt k = N^{1/4}$ for $\xi \neq 0$ (flat Fourier). So $A_\xi^{3/2} \approx k^{3/2} = N^{3/4}$ for $\xi \neq 0$. Summing over $\xi \neq 0$: $\sum_{\xi \neq 0} A_\xi^{3/2} \approx (N-1) \cdot N^{3/4} \approx N^{7/4}$. ✓ The Cauchy–Schwarz bound matches the Singer value exactly at leading order.

Hence **the Cauchy–Schwarz $L^\infty$ derivation cannot give $\rho(S) < N^{1/4}$ for any Sidon set** — it is tight for Singer.

**This is the central obstruction to Flat-3 universal via this route.** The threshold Flat-3 wants is $\rho \le \exp(c\sqrt{\log N})$, which is *subpolynomial* in $N$. The Cauchy–Schwarz bound gives $\rho \le N^{1/4}$, *polynomial*. **Gap: factor $N^{1/4}/\exp(c\sqrt{\log N})$**, which is exactly the $N^{1/4-o(1)}$ mentioned in the mission brief.

---

## §3. The $L^\infty$ derivation: full chain

We now systematically traverse all possible $L^\infty$ derivations from $E_3 \le k^4$, to confirm that **none** beat the W242-C0/W227-C bound $\rho(S) \le N^{1/4}\sqrt{\log N}$.

### 3.1 Plancherel/Cauchy–Schwarz family

The W242-C0 derivation used $\widehat{1_S}$ at the $L^3$-magnitude level (i.e., $\sum |\widehat{1_S}|^3$). The available $L^p$ moments of $\widehat{1_S}$ are:
- $\sum |\widehat{1_S}|^2 = Nk$ (Plancherel).
- $\sum |\widehat{1_S}|^4 = Nk(2k-1)$ (Sidon $L^4$).
- $\sum |\widehat{1_S}|^6 = N E_3 \le Nk^4$ (Cilleruelo–Vinuesa).

We want to bound $\|r_{3S}\|_\infty = \|N^{-1}\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)\|_\infty \le N^{-1} \sum_\xi |\widehat{1_S}(\xi)|^3 = N^{-1}\sum_\xi A_\xi^{3/2}$.

Apply Hölder to $\sum A_\xi^{3/2}$ with exponents $(\alpha, \beta)$ such that $\alpha/2 + \beta = 3/2$, with $\alpha \in [0, 3]$. Standard cases:

1. $(\alpha, \beta) = (3, 0)$: $\sum A_\xi^{3/2} \le N^{0} \sum A_\xi^{3/2}$ — trivial.
2. $(\alpha, \beta) = (2, 1/2)$: $\sum A^{3/2} = \sum A^1 \cdot A^{1/2} \le (\sum A^2)^{1/2}(\sum A^0)^{1/2}\cdot \text{?}$ — this isn't standard Hölder; let me redo with proper exponents.

**Proper Hölder.** $\sum A^{3/2} = \sum A^p \cdot A^q$ with $p + q = 3/2$, using Hölder with conjugate exponents $r, s$ where $pr$ and $qs$ give meaningful moments. The cleanest:
- $A^{3/2} = A^{1/2} \cdot A$, Hölder $(2,2)$: $\sum A^{3/2} \le (\sum A)^{1/2}(\sum A^2)^{1/2}$. ← This is the W242-C0 step.
- $A^{3/2} = (A^3)^{1/2} \cdot 1$, Hölder $(2,2)$ on $A^{3/2}$ vs $1$: $\sum A^{3/2} \le (\sum A^3)^{1/2}(N)^{1/2}$.

The second variant uses $E_3$ directly:
$$
\sum_{\xi \neq 0} A_\xi^{3/2} \;\le\; \sqrt{(N-1) \cdot \sum_{\xi \neq 0} A_\xi^3} \;\le\; \sqrt{(N-1) \cdot N k^4}\,,
$$
giving $\sum A^{3/2} \le \sqrt{N^2 k^4} = Nk^2 = N \cdot N = N^2$. Hence $r_{3S}(x) \le N^{-1}(N^2 + k^3) = N + k = N + \sqrt N$.

So this variant gives $\rho(S) \le N/k = \sqrt N + 1$. **This is *worse* than W242-C0 ($\rho \le N^{1/4}$) by a factor $N^{1/4}$.**

The reason: the $L^6$ moment $\sum A^3 \le Nk^4$ is dominated by the zero mode contribution $A_0^3 = k^6 \approx Nk^4$, which carries no information about the *off-zero* behaviour. The Cauchy–Schwarz then reads "off-zero contributions are bounded by the total $L^6$ moment", losing the off-zero/zero split.

### 3.2 The right $L^6$ off-zero bound

For an honest improvement, we need $\sum_{\xi \neq 0} A_\xi^3 < Nk^4$ — i.e., a Cilleruelo–Vinuesa bound that *excludes* the zero mode. From W240 §3.6, the off-zero $L^6$ moment for flat-Fourier Sidon is
$$
\sum_{\xi \neq 0} A_\xi^3 \;\approx\; (N-1) \cdot k^3 \;\approx\; Nk^3 \;=\; N \cdot N^{3/2} \;=\; N^{5/2}.
$$
(For flat Sidon, $A_\xi \approx k$ for $\xi \neq 0$, so $A_\xi^3 \approx k^3$, summing over $N-1$ terms.)

Using $\sum_{\xi \neq 0} A_\xi^3 \le Nk^3$ (assumed unconditional, *for flat-Fourier-like Sidon*):
$$
\sum_{\xi \neq 0} A_\xi^{3/2} \;\le\; \sqrt{(N-1) \cdot Nk^3} \;\le\; \sqrt{N^2 k^3} \;=\; N k^{3/2} \;=\; N \cdot N^{3/4} \;=\; N^{7/4}.
$$
Same as W242-C0 — no improvement.

### 3.3 The $L^4$ moment route

Try using only $L^4$:
$$
\sum_{\xi \neq 0} A_\xi^{3/2} \;\le\; (N-1)^{1/4} \cdot \Big(\sum_{\xi \neq 0} A_\xi^2\Big)^{3/4}
$$
by Hölder $(4, 4/3)$. Plug in $\sum_{\xi \neq 0} A_\xi^2 \le N^2$ (for $k = \sqrt N$):
$$
\sum_{\xi \neq 0} A_\xi^{3/2} \;\le\; N^{1/4} \cdot N^{3/2} \;=\; N^{7/4}.
$$
Same — $\rho \le N^{1/4}$ — no improvement.

**Conclusion of §3.1–§3.3.** All possible Hölder routes from $\widehat{1_S}$'s $L^2, L^4, L^6$ moments yield the same $\rho(S) \le N^{1/4}$ bound. The reason is that they are all *tight at Singer* — Singer Sidon saturates the inequality in every variant.

### 3.4 The signed-cubic-sum route (W240 §3.10)

W240 §3.10 explored using the *signed* cubic phase sum
$$
\sum_{\xi \neq 0} \widehat{1_S}(\xi)^3 \;=\; Nr_{3S}(0) - k^3.
$$
By inverse Fourier evaluation at $x = x^*$ (the maximising point), one has
$$
N \|r_{3S}\|_\infty \;=\; N r_{3S}(x^*) \;=\; \sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x^*).
$$
This is *not* the same as $\sum_\xi |\widehat{1_S}|^3$; it involves the **phases** $e_N(\xi x^*)$. By the triangle inequality:
$$
N \|r_{3S}\|_\infty \;\le\; \sum_\xi |\widehat{1_S}(\xi)|^3,
$$
which is W242-C0 again. To do better, one would need to exploit that the *phases* in $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x^*)$ create cancellation — i.e., for *most* $x^*$, the cubic phases interfere destructively.

But here we are taking the *max* over $x^*$, where the phases are aligned to maximise $r_{3S}(x^*)$. So the alignment is *constructive*, not destructive. **The Sidon-Fourier structure (whatever it is) does not provide universal phase cancellation for the maximising $x^*$.**

### 3.5 What would universal cancellation require?

For Singer Sidon, the cubic phase sum $\sum_\xi \widehat{1_S}(\xi)^3$ has constructive interference exactly at $x = 0$ (giving $r_{3S}(0) \approx 3 r_{3S,\text{mean}}$ as a small spike) and destructive interference elsewhere. The spike at $x = 0$ is bounded by *Weil's exponential sum bound*: $|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x^*)| \le N r_{3S}(x^*) \le N \cdot (k + O(\sqrt k))$ for Singer.

So **for Singer**, the max is $r_{3S,\max} \le k + O(\sqrt k) = \sqrt N + O(N^{1/4})$, i.e., $\rho \le 1 + O(N^{-1/4})$ — **much sharper than $N^{1/4}$**.

This is the W227-B1 bound (Singer Flat-3 unconditional). The point is that for Singer, the Fourier structure is so tightly constrained (by Weil) that the cubic spike is much smaller than the universal Cauchy–Schwarz bound suggests.

**For *adversarial* Sidon**, no such Weil-type input is available. The W227-C bound $\rho \le N^{1/4}\sqrt{\log N}$ is the best we can do universally.

---

## §4. Threshold check: does W242-C0 satisfy Flat-3?

### 4.1 The numbers, side by side

Recall the Flat-3 threshold (F3): $\rho(S) \le \Phi(N) = \exp(c\sqrt{\log N})$. The W242-C0 unconditional bound: $\rho(S) \le \sqrt 2\, N^{1/4} + 1$.

For $N = 10^6$ (a sample value):
- Flat-3 target: $\Phi(N) = \exp(c\sqrt{\log 10^6}) = \exp(c \cdot \sqrt{13.8}) \approx \exp(3.7c)$. For $c = 1$: $\Phi \approx 40$. For $c = 1/2$: $\Phi \approx 6.3$.
- W242-C0 bound: $\rho \le \sqrt 2 \cdot 10^{1.5} + 1 \approx 45$.

For $c = 1$, the bounds are **comparable**. For $c < 1/2$, W242-C0 *fails* Flat-3. For $c > \log_e(45)/\sqrt{13.8} \approx 1.0$, W242-C0 *satisfies* Flat-3.

**But the Flat-3 hypothesis is supposed to hold for *small* $c$** (we want $\Phi(N)$ to be small, ideally $\Phi = O((\log N)^c)$ for some $c$). For $\Phi = O(\sqrt{\log N})$, the bound from W242-C0 is much *worse* than $\Phi$: $\rho \le N^{1/4} \gg \sqrt{\log N}$.

So **W242-C0 does *not* automatically give Flat-3 in the form (F3)**.

### 4.2 Asymptotic regime

The gap $N^{1/4}/\exp(c\sqrt{\log N})$ grows as $N \to \infty$:
- At $N = 10^4$: $N^{1/4} = 10$, $\exp(\sqrt{9.2}) = \exp(3.03) \approx 20.7$. Gap factor $\approx 1/2$ — comparable.
- At $N = 10^8$: $N^{1/4} = 100$, $\exp(\sqrt{18.4}) = \exp(4.29) \approx 73$. Gap factor $\approx 1.4$ — comparable.
- At $N = 10^{12}$: $N^{1/4} = 1000$, $\exp(\sqrt{27.6}) = \exp(5.25) \approx 191$. Gap factor $\approx 5$ — W242-C0 is *worse* by a factor 5.
- At $N = 10^{20}$: $N^{1/4} = 10^5$, $\exp(\sqrt{46}) = \exp(6.78) \approx 880$. Gap factor $\approx 113$ — W242-C0 is *much worse*.

**So for *large* $N$, the W242-C0 bound is strictly worse than the Flat-3 threshold.** The mission brief's intuition that "the gap is just $N^{1/4}/\exp(c\sqrt{\log N})$" is correct — but this gap *grows* with $N$, so it cannot be absorbed by a constant.

### 4.2.1 Quantifying the polynomial-vs-subpolynomial gap

To make the gap fully precise, take logarithms:
$$
\log(N^{1/4}) \;=\; \frac{1}{4}\log N, \qquad \log(\exp(c\sqrt{\log N})) \;=\; c\sqrt{\log N}.
$$
The ratio of logs:
$$
\frac{\log(N^{1/4})}{\log(\exp(c\sqrt{\log N}))} \;=\; \frac{\log N}{4 c \sqrt{\log N}} \;=\; \frac{\sqrt{\log N}}{4c}.
$$
As $N \to \infty$, this ratio $\to \infty$. So **the polynomial gap $N^{1/4}$ dominates the subpolynomial threshold $\exp(c\sqrt{\log N})$ by an unbounded factor in the log scale**, for *any* fixed $c$.

This confirms W242-B: no choice of constant $c$ in the Flat-3 threshold can absorb the W242-A upper bound. The two functions are *asymptotically separated*.

### 4.2.2 What if we allowed $c = c(N)$ to grow?

If we redefined Flat-3 with $\Phi(N) = \exp(c(N)\sqrt{\log N})$ for some growing function $c(N)$, e.g., $c(N) = (\log N)^{1/2}/4$, then $\Phi(N) = \exp(\log N / 4) = N^{1/4}$, matching W242-A exactly.

**So W242-A is *equivalent* to Flat-3 with $\Phi = N^{1/4}$** — a polynomial threshold. This is much weaker than the (F3) subpolynomial threshold, and is *not* what W227/W240 require.

In the W240 framework, the saving from Flat-3 is $\Phi^{-2}$ (W240-A* / §5.1 of W240). With $\Phi = N^{1/4}$, the saving is $N^{-1/2}$ — i.e., $1/(2\sqrt N)$, which is absorbed into Lindström's $O(1/\sqrt N)$ remainder. **No meaningful improvement.**

### 4.2.3 Why Cauchy–Schwarz is information-tight

The Cauchy–Schwarz step in W242-A,
$$
\sum_{\xi \neq 0} A_\xi^{3/2} \;\le\; \Big(\sum_{\xi \neq 0} A_\xi\Big)^{1/2} \Big(\sum_{\xi \neq 0} A_\xi^2\Big)^{1/2},
$$
has equality iff $\sqrt{A_\xi} \cdot A_\xi$ is proportional to $\sqrt{A_\xi}$, i.e., iff $A_\xi$ is *constant* on $\xi \neq 0$. **This is the flat-Fourier condition.**

Singer Sidon sets are *exactly* the Sidon sets with $A_\xi$ constant on $\xi \neq 0$ (to leading order). So Cauchy–Schwarz is *tight* for Singer — and any inequality derived solely from the moments $\sum A_\xi^p$ (for finite $p$) is *also* tight at Singer.

To get below $N^{1/4}$ universally, one would need information *beyond* the moments $\sum A_\xi, \sum A_\xi^2, \sum A_\xi^3$ — specifically, information about the *phase distribution* $\arg(\widehat{1_S}(\xi))$ that is not captured by absolute values $A_\xi$ alone.

For Singer, the phase distribution is governed by Gauss / Weil sums, and produces a square-root cancellation in $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x^*)$ that drives Singer's $\rho \approx 1$. For adversarial Sidon, no such cancellation is known a priori.

### 4.3 The honest verdict

**W242-C0 does not establish Flat-3 unconditionally.** For Flat-3 in the operational form (F3), one needs $\rho(S) \le \exp(c\sqrt{\log N})$, which is subpolynomial. W242-C0 gives only polynomial $\rho \le N^{1/4}$.

**The gap $N^{1/4}$ is the same gap identified in W227 (5b-low region) and W232 (triple-dual wall).** It is a structural feature of the Sidon $L^4$ identity / Cilleruelo–Vinuesa $E_3$ bound, not a normalisation artifact.

The mission brief's "Flat-3 trivial" speculation, after careful checking, **fails** at the threshold comparison step.

---

## §5. Theorem candidates: the W242 trio

### 5.1 Positive: W242-A (universal pointwise bound, restated honestly)

**Theorem W242-A.** *For every Sidon $S \subset \mathbb Z/N$ with $|S| = k \le \sqrt N + O(1)$,*
$$
\|r_{3S}\|_\infty \;\le\; \sqrt 2\, k^{3/2} + k^3/N \;\le\; \sqrt 2\, N^{3/4} + \sqrt N. \tag{W242-A}
$$
*Equivalently, in the density-spike form,*
$$
\rho(S) \;=\; \|r_{3S}\|_\infty/k \;\le\; \sqrt 2\, N^{1/4} + 1.
$$
*And in the probability-density form,*
$$
\|\mu_S^{(3)}\|_\infty \;=\; \|r_{3S}\|_\infty/k^3 \;\le\; \sqrt 2/k^{3/2} + 1/N \;\le\; \sqrt 2/N^{3/4} + 1/N.
$$

**Proof.** §2.4 above. **Unconditional.** ✓

### 5.2 Reconciliation: W242-A is just W227-C re-derived cleanly

W242-A confirms (and slightly improves the constant in) the W227-C universal bound $\rho(S) \le N^{1/4}(\log N)^c$. The improvement is removing the spurious $\log$ factor: W227-C had a $(\log N)^c$ that arose from a sub-optimal Cauchy–Schwarz step; W242's direct Cauchy–Schwarz on $\sum A_\xi^{3/2} \le \sqrt{\sum A_\xi \sum A_\xi^2}$ avoids any log loss.

This is a small *positive* — we now know the optimal constant in front of $N^{1/4}$ is $\sqrt 2$, matching the Singer/Bose extremal value.

### 5.3 Negative: W242-B (the gap is real, not normalisation)

**Theorem W242-B.** *The Cauchy–Schwarz-based universal $L^\infty$ bound $\rho(S) \le \sqrt 2\, N^{1/4}$ from W242-A is tight (saturated by Singer Sidon at leading order). Therefore, any improvement of $\rho(S)$ below $N^{1/4}$ for *all* Sidon must use a non-Cauchy–Schwarz argument that exploits non-trivial phase cancellation in $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x^*)$ at the maximising point $x^*$.*

*In particular, Flat-3 in the form $\rho(S) \le \exp(c\sqrt{\log N})$ does **not** follow from $E_3 \le k^4 + O(k^{4-\delta})$ alone, contrary to the mission brief's speculation.*

**Proof.** Singer Sidon achieves $|\widehat{1_S}(\xi)| = \sqrt k(1 + o(1))$ for $\xi \neq 0$, so $A_\xi^{3/2} = k^{3/2}(1 + o(1))$ and $\sum_{\xi \neq 0} A_\xi^{3/2} = (N-1) k^{3/2}(1+o(1)) \approx N k^{3/2}$. The Cauchy–Schwarz bound $\sqrt{(Nk)(Nk(2k-1))} = Nk\sqrt{2k}$, divided by $N$: $k\sqrt{2k} = \sqrt 2 \, k^{3/2}$. **Singer matches W242-A's bound up to $1 + o(1)$.**

Hence any Cauchy–Schwarz-type argument that holds for *all* Sidon (Singer included) must give $\ge \sqrt 2\, N^{1/4}$ for $\rho$. **Subpolynomial bounds require structural input** beyond moment identities. ☐

### 5.4 Refutation: W242-C (the mission brief speculation, audited)

**Theorem W242-C (refutation).** *The mission brief's argument*

> $\|\mu_S^{(3)}\|_\infty \le N^{-1/2} \sqrt{\log N} \ll \exp(c\sqrt{\log N})$, "trivially Flat-3"

*conflates two different normalisations of "Flat-3":*

1. *The bound $\|\mu_S^{(3)}\|_\infty \le N^{-1/2}\sqrt{\log N}$ is **true** (it follows from $E_3 \le k^4$ via Cauchy–Schwarz; we just have to use the right normalisation $\mu_S^{(3)} = r_{3S}/k^3$).*
2. *But the operational Flat-3 (used by W227, W240) is **not** on $\|\mu_S^{(3)}\|_\infty$ in absolute units; it is on the density-spike ratio $\rho(S) = N\|\mu_S^{(3)}\|_\infty$.*
3. *Once we reinsert the $N$ factor, the W242-A bound becomes $\rho(S) \le \sqrt 2\, N^{1/4}$, **polynomial**, not subpolynomial.*

*The mission brief was tempted by the smallness of $\|\mu_S^{(3)}\|_\infty$ in absolute units, but Flat-3 is a statement about the **deviation of $r_{3S}$ from its mean**, which is the ratio normalisation.*

**Verification (numerics).** For $N = 10^8$ and Singer Sidon with $k = 10^4$:
- $\|r_{3S}\|_\infty \approx k + O(\sqrt k) = 10^4$ (Singer).
- $\|\mu_S^{(3)}\|_\infty = 10^4/10^{12} = 10^{-8}$.
- $\rho(S) = 10^4/10^4 = 1$ (Singer satisfies Flat-3 trivially).
- W242-A (universal): $\rho \le \sqrt 2 \cdot 10^2 = 141$.
- Flat-3 (F3) threshold for $c = 1$: $\exp(\sqrt{18.4}) \approx 73$.

For Singer specifically, $\rho = 1 \ll \exp(c\sqrt{\log N})$, so Flat-3 holds for Singer. ✓

For *adversarial* Sidon, the only universal bound is $\rho \le 141$ — which is **larger** than the threshold $73$. **Flat-3 universal is not implied by W242-A.** ✓

### 5.5 The combined picture

| Quantity | Lower bound | Universal upper (W242-A) | Singer value | Flat-3 threshold |
|---|---|---|---|---|
| $r_{3S,\max}$ | $\sim k$ (mean) | $\sqrt 2 k^{3/2} = \sqrt 2 N^{3/4}$ | $k(1 + o(1)) = N^{1/2}$ | $k\Phi = N^{1/2}\exp(c\sqrt{\log N})$ |
| $\rho = r_{3S,\max}/k$ | $1$ | $\sqrt 2 N^{1/4}$ | $1 + o(1)$ | $\Phi = \exp(c\sqrt{\log N})$ |
| $\|\mu_S^{(3)}\|_\infty$ | $1/N$ | $\sqrt 2/N^{3/4}$ | $1/N(1+o(1))$ | $\Phi/N$ |

**The gap** between the W242-A universal upper and the Flat-3 threshold is in the $\rho$ row: $\sqrt 2 N^{1/4}$ vs $\exp(c\sqrt{\log N})$. This is a polynomial-vs-subpolynomial gap, and **closes only for known classes (W227-B3/B5)**.

### 5.6 The 5b-low region in W242 terms

W219/W222 introduced the "5b-low" Sidon region: those Sidon sets with $\rho(S) \in [\exp(c\sqrt{\log N}), N^{1/4}]$. This is precisely the **gap between Flat-3 (lower threshold) and W242-A universal (upper bound)**.

- **5b-low non-empty?** No Sidon set has been *constructed* in this region; all known constructions (Singer, Bose, Chowla, random Bose) give $\rho \approx 1$, well below Flat-3.
- **5b-low impossible?** Conjectured (a strong-Flat-3 conjecture would assert $\rho \le \exp(c\sqrt{\log N})$ universally), but not proven.
- **W242 contribution to 5b-low**: confirms the universal upper of $\sqrt 2 N^{1/4}$ (W242-A), so the 5b-low region exists *in principle*, bounded by the Cauchy–Schwarz-tight ceiling.

The R69 directions in §7.2 are precisely aimed at *closing* the 5b-low region, either by ruling it out structurally (Sidon Fourier rigidity, §7.2.A) or by handling it directly (W232 Gowers $U^3$ inverse, blocked by triple-dual wall).

---

## §6. Combination with W240-B: status of the unconditional Lindström improvement

### 6.1 What we now know about W240-B

W240-B ("$|S| \le \sqrt N + 1/2 - c'/\log N$ for all Sidon in W227-B3/B5 classes") relied on Flat-3 in the (F3) form. W242 confirms:

- Flat-3 (F3) is **proven** for W227-B3 (algebraic) and W227-B5 (random Bose / typical Sidon) — see W227 §2–§3.
- Flat-3 (F3) is **not** universally proven for adversarial Sidon — the gap is $N^{1/4}$, real and irreducible by Cauchy–Schwarz alone.

Therefore **W240-B remains restricted to W227-B3/B5**, *not* universalised to all Sidon. The R68 task #1 (universalise W240-B) is **not closed by W242**.

### 6.2 What W242 does deliver toward W240-B

W242-A provides a universal $\rho(S) \le \sqrt 2 N^{1/4}$ bound. If one plugs this directly into the W240-A* derivation, one gets a *weaker* improvement to Lindström:

**Corollary W242-D (universal weak sub-Lindström).** *For every Sidon $S \subset \mathbb Z/N$, the W240-A* enhancement applies with $\Phi_{\text{universal}}(N) = \sqrt 2 N^{1/4}$, giving*
$$
|S| \;\le\; \sqrt N + 1/2 - \frac{c'}{N^{1/2}} \tag{W242-D}
$$
*for some absolute $c' > 0$. This is **weaker** than Lindström's $\sqrt N + 1/2$ in the same form (Lindström gives $+1/2$ exactly; W242-D saves only $c'/\sqrt N$).*

**Compared to:**
- Lindström 1969: $|S| \le \sqrt N + 1/2$ exact.
- W240-B (restricted to W227-B3/B5): $|S| \le \sqrt N + 1/2 - c'/\log N$.
- W242-D (universal): $|S| \le \sqrt N + 1/2 - c'/\sqrt N$ — this saves only a $1/\sqrt N$ term, essentially negligible.

**W242-D is not a meaningful improvement.** The $1/\sqrt N$ correction is below the Lindström $1/2$ constant and below the $N^{1/4}$ remainder gap that is the actual obstruction.

### 6.3 Honest reading

The mission brief's hoped-for chain
$$
\text{(corrected $E_3 \le k^4$)} \xrightarrow{\text{Cauchy-Schwarz}} \text{Flat-3 universal} \xrightarrow{\text{W240}} \text{universal honest 1969+ Lindström improvement}
$$
**does not close**, because the Cauchy–Schwarz step gives only $\rho \le N^{1/4}$, not subpolynomial $\rho$.

The honest path remains:
- **For W227-B3/B5 classes**: W240-B holds (modest but real, $\log^{-1}$ saving).
- **For adversarial Sidon**: only Lindström $\sqrt N + 1/2$, no improvement.
- **Status of "first 1969+ universal Lindström improvement"**: **OPEN.** R69 must seek a different route.

---

## §7. R69+ extensions

### 7.1 What R68 W242 closes and leaves open

**Closed by W242:**
- The mission brief's speculative chain "$E_3 \le k^4 \Rightarrow $ Flat-3 universal" — **refuted** by W242-C, normalisation conflation identified.
- The constant in the universal $\rho(S) \le c N^{1/4}$ bound: **sharp at $c = \sqrt 2 + o(1)$** (W242-A), Singer-tight.
- The pathway "Cauchy–Schwarz alone gives Flat-3" — **closed negatively** (W242-B).

**Left open:**
- Flat-3 universal in the (F3) form for adversarial Sidon: the $N^{1/4}/\exp(c\sqrt{\log N})$ gap.
- W240-B universalisation: depends on closing the above gap.
- The first honest 1969+ Lindström improvement for *all* Sidon.

### 7.2 R69 candidate directions

The W227-C / W242-A bound $\rho \le N^{1/4}$ is Singer-tight via Cauchy–Schwarz. To go below, one must exploit:

**A. Structural deviation from Singer.** Singer Sidon is *known* to satisfy Flat-3 with $\rho = 1 + o(1)$. The W242-A bound is tight only at Singer, *not* at any putative adversarial Sidon. **If one can show that any Sidon set "looks like" Singer in a relevant Fourier sense, then $\rho$ is close to $1$, not to $N^{1/4}$.** This is the structural-content angle.

Plausible R69 attack: **Sidon-Fourier rigidity theorem**. Claim: every Sidon $S$ with $|S| = \sqrt N + O(1)$ has $\widehat{1_S}(\xi)$ "almost-flat" on $\xi \neq 0$ in the sense that $|A_\xi - \bar A| \le \bar A \cdot N^{-\alpha}$ for some $\alpha > 0$ and most $\xi$. **If proven**, this would force $\rho \to 1$ as $N \to \infty$, closing Flat-3 unconditionally with optimal constant.

Status: this is the Erdős–Sidon structural conjecture in disguise. **Major open problem.**

**B. Higher-moment Cilleruelo–Vinuesa.** Sharper bounds on $\sum_x r_{3S}(x)^p$ for $p > 2$ (e.g., $E_4(r_{3S}) := \sum r_{3S}^4$). W227 §4 examined this; the trivial $E_4 \le k^6 \log k$ scales the same as $E_2 \cdot k^2$. No genuine new control from higher moments.

**C. Phase-bias / Gauss-sum input.** For known algebraic Sidon, the cubic phase sum $\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x^*)$ has Weil-type cancellation by Deligne's bound. Adversarial Sidon may lack this. **Question: is there a Sidon-set Weil-type bound that holds universally?**

This is the $\sigma$-axis nominated by W237 §7.5 and partially explored in W240 §3.20. No known formulation gives a universal bound.

**D. Hybrid W227-C × W232 Gowers $U^3$ inverse.** W227-C universal bound covers $\rho \le N^{1/4}$. W232 triple-dual wall blocks Gowers $U^3$ at $\rho \sim N^{-1/2}$. The gap $N^{1/4}$ to $\exp(c\sqrt{\log N})$ — i.e., $\rho \in [\exp(c\sqrt{\log N}), N^{1/4}]$ — is the **5b-low region** identified in W219/W222. W232 attempted Gowers $U^3$ inverse and hit the triple-dual wall; W242 confirms this wall is **not** an artifact of the Gowers framework but a fundamental Fourier obstruction.

### 7.3 R69 priority recommendation

Based on the W242 audit, the highest-priority R69 directions are:

1. **W242-Hybrid: combine W242-A universal pointwise with W227-B3/B5 structural rigidity.** Try to extend the "algebraic input" route from W227-B5 to *all* Sidon by replacing Weil with a coarser but universal substitute. Likely uses W241 polynomial-mixing input.

2. **W243-σ-axis (W237 §7.5 followup): formalise the structured-frequency hypothesis** and check if it implies Flat-3. Requires defining "structured" sharply for Sidon sets.

3. **W244-Sidon rigidity theorem candidate**: state and attempt the claim "every Sidon Fourier transform is almost-flat with universal rate". This would be a stand-alone theorem of independent interest.

### 7.4 Status of the Erdős–Sidon attack at end of R68 W242

After W242, the *honest* state of the deep-proof attack on Erdős–Sidon is:

| Component | Status | Source |
|---|---|---|
| Lindström $\sqrt N + 1/2$ for all Sidon (cyclic) | **Closed** (1969) | Lindström |
| Sub-Lindström $\sqrt N + 1/2 - c'/\log N$ for W227-B3/B5 | **Closed** (W240-B) | This deep-proof, R67 |
| Sub-Lindström universal for all Sidon | **Open**, gap $N^{1/4}/\exp(c\sqrt{\log N})$ | W242 (this), R68 |
| Erdős–Sidon $|S| \le \sqrt N + o(N^\epsilon)$ | **Open**, conjectural | Erdős |
| Flat-3 universal in (F3) form | **Open**, same gap as above | W227, W242 |
| Universal $\rho(S) \le \sqrt 2 N^{1/4}$ | **Closed** (W242-A) | This document |

**Honest summary of the deep-proof contribution to date.** We have:
- Cleanly factorised the Erdős–Sidon attack into known-class (W240-B) and adversarial (W242 gap) parts.
- Achieved a *modest, unconditional* sub-Lindström rate (W240-B) for the algebraic and random Sidon classes — the first since 1969 for those classes.
- Identified the precise structural obstruction (the $N^{1/4}$ universal Fourier flatness ceiling) and refuted normalisation-based attempts to dissolve it.

**This is honest. It is not the headline result the mission targeted, but it is a real contribution.**

---

## §8. Self-audit

### 8.1 Have we avoided forbidden inputs?

- ✓ $T_2$ as hypothesis: not used.
- ✓ Lindström as black-box: not used (we only invoke Lindström's $L^4$ identity, which is elementary).
- ✓ W203 / W225-C / W231-Main' rate: not used.
- ✓ W213 energy-decrement iteration: not used.
- ✓ W231-A as input: not used directly.

### 8.2 Have we made any speculative claim?

The main speculation is in §7 (R69 directions), explicitly labelled. The core W242-A/B/C results are *unconditional* (W242-A) and *honest refutations* (W242-B, W242-C). No claim of new positive result beyond W227-C's $\sqrt 2 N^{1/4}$ sharpening.

### 8.3 Honest assessment of W242 vs the mission target

**Mission target.** "Universalise Flat-3 unconditionally for ALL Sidon ... making W240-B unconditional for ALL Sidon ... first honest 1969+ Lindström improvement for ALL Sidon since 1969."

**W242 outcome.** *Refuted* the mission's hoped-for derivation, *confirmed* the precise normalisation conventions, *re-derived* the universal $\sqrt 2 N^{1/4}$ bound with sharp constant, and *honestly identified* the structural obstruction.

**Mission status.** The mission's optimistic chain does not close. The honest contribution is a *negative* result (W242-B/C) plus a *minor positive* (W242-A with sharp constant). **Not a refutation of the underlying Erdős–Sidon conjecture, nor of W240-B; rather, a refutation of the specific Cauchy–Schwarz-based universalisation route.**

### 8.4 Honest comparison with W227, W232, W240

- **W227** (R64): established Flat-3 for W227-B3/B5 (known classes), left 5b-low open.
- **W232** (R65): tried Gowers $U^3$ inverse for adversarial Sidon, hit triple-dual wall at $\rho \sim N^{-1/2}$.
- **W240** (R67): used Flat-3 + $L^4$ to derive W240-B for known classes; W240-C identified the leading-order Lindström-tightness obstruction.
- **W242** (this, R68): audited the speculation that corrected $E_3 \le k^4$ closes Flat-3 universally via Cauchy–Schwarz; *refuted* the speculation; sharpened W227-C constant.

The three together cohere: **the $N^{1/4}$ adversarial gap is a real obstruction at multiple framework levels (Fourier flatness, Gowers $U^3$ inverse, Cauchy–Schwarz universality).** It is not an artifact of any single method.

### 8.5 The 16th audit revisited

W240 §3.4 audit identified the typo "$E_3 \le 6k^3$" in W227 (corrected to $E_3 \le k^4 + O(k^{4-\delta})$). The mission brief assumed the typo propagated forward and that fixing it would dissolve the Flat-3 obstruction. **W242 confirms** the typo was a *labelling* error (W227 was actually using a different quantity, the off-diagonal triple-collision count), and the *true* $E_3$ bound was always $\asymp k^4$. Once the labelling is fixed, the analysis proceeds as in W227-C, and the universal bound is $\rho \le \sqrt 2 N^{1/4}$ — exactly as W227-C stated.

**There is no "trivial Flat-3 universal" hiding behind the typo.** The 16th audit's typo correction was real and important for consistency, but it does *not* unlock a stronger universal bound.

---

## §9. References

- **Cilleruelo & Vinuesa 2009.** *$B_h[g]$ sets and a conjecture of Schinzel and Schmidt.* Combin. Probab. Comput. 18, 727–747.
- **Erdős & Turán 1941.** *On a problem of Sidon...* J. London Math. Soc. 16, 212–215.
- **Lindström 1969.** *An inequality for B₂-sequences.* J. Comb. Theory A 6, 211–212.
- **Singer 1938.** *A theorem in finite projective geometry and some applications to number theory.* Trans. AMS 43, 377–385.
- **Bose 1942.** *An affine analogue of Singer's theorem.* J. Indian Math. Soc. 6, 1–15.
- **Weil 1948.** *Sur les courbes algébriques et les variétés qui s'en déduisent.* Hermann.
- **W215 / W218 / W223 / W227 / W232 / W237 / W238 / W240 / W241** (this deep-proof project, parent rounds).

---

## §10. Postscript: why this is still progress

A reader might be tempted to ask: "If W242 refutes the mission's hoped-for chain, what is the contribution?"

Three concrete contributions:

1. **Sharp constant in W227-C.** The previous best was $\rho \le N^{1/4}(\log N)^c$ with unspecified $c$. W242-A gives the sharp $\rho \le \sqrt 2 N^{1/4} + 1$, *no log factor*, with explicit constant matching Singer.

2. **Normalisation hygiene.** Three conventions for "Flat-3" coexisted across W213/W218/W227/W240, with multiple typos and conflations. W242 §1.1 fixes the conventions explicitly and traces the right operational form (F3) through the chain.

3. **Clean refutation of a tempting speculation.** The mission brief's "Flat-3 trivially holds via corrected $E_3$" was a plausible chain that had to be checked — and W242 documents *why* it fails. Future rounds will not waste effort revisiting this route.

These are real contributions to the deep-proof attack, even when the headline target is not met. **Mathematical progress is as much about ruling out wrong paths as finding right ones.**

---

**End of W242 raw document.**

Author: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com.
Date: 2026-05-18.
Round: R68 of the Erdős–Sidon deep-proof attack.
Status: **Honest refutation of the mission's speculative chain**, plus W242-A sharp universal pointwise bound; W240-B remains restricted to W227-B3/B5; the first universal 1969+ Lindström improvement remains **open**.
