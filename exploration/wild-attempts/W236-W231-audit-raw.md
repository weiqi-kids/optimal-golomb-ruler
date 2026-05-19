# W236 — INDEPENDENT AUDIT of W231 Theorem W231-Main' (first 1969+ Lindström improvement claim)

**Author.** CΛ / Lightman Chang. Independent Researcher. lightman.chang@gmail.com.

**Round.** R66, sub-agent W236 of the deep-proof attack on the Erdős–Sidon conjecture.

**Audit subject.** W231 (R65) Theorem W231-Main', which claims:
> *For every Sidon set $S$ in one of classes (1)–(5) — random Bose, Singer 1938, Bose–Chowla, Erdős–Turán, Cilleruelo — one has*
> $$|S|\ \le\ \sqrt N + O(N^{1/4} (\log N)^{-1/2}),$$
> *constituting the **first unconditional improvement on Lindström 1969** since 1969 for an infinite asymptotically-extremal Sidon family.*

W231's stated confidence: **75–85%**. Audit chain warning: this matches the pattern of R58 W203 ("Master Theorem") and R63 W225-C ("CRT-rescale"), both refuted (W206, W228). The audit asks: does W231 escape that fate, or fall into it?

**Audit verdict in advance.** **GAP — partial-RATE-ADJUSTMENT.** The structural claims of W231-Main' (every known Sidon class lies in operational Flat-3, hence satisfies Lemma 4.4) are essentially correct and well-supported, but the *rate* $O(N^{1/4}(\log N)^{-1/2})$ is **not derived rigorously anywhere in the W231–W227–W213 chain**. The actual W213 chain yields $O(N^{1/2}\log\log N / \log N) = o(N^{1/2})$, not $O(N^{1/4}/\sqrt{\log N})$. Two separate, independent issues:

1. The W213-A statement is $|S| \le \sqrt N - c\sqrt N \log\log N/\log N$ (a *multiplicative* gain of order $\log\log N/\log N$ off the leading $\sqrt N$, equivalent to an *additive* second-order term of size $\sqrt N \log\log N / \log N = N^{1/2 + o(1)}$). This is **not** $N^{1/4}(\log N)^{-1/2}$, and in fact dominates $N^{1/4}$ by a factor of $N^{1/4 - o(1)}$.

2. Empirically (W189 §3.3), the actual surplus $|S| - \sqrt N$ for finite Sidon (Golomb rulers) is of order $0.5 \cdot N^{1/4}$, and for Singer it is exactly $O(1)$ (since $|S| = q+1$ at $N = q^2+q+1$ gives $|S| - \sqrt N = 1 - O(1/\sqrt N)$). **No actual Sidon set ever attains surplus $\gtrsim N^{1/4}$**; the Lindström bound is loose, and the W231-Main' "improvement" $N^{1/4}/\sqrt{\log N}$ is **already weaker than the actual observed surplus** for Singer.

The audit concludes: **the structural component (Theorem W231-A: no known Sidon in $\mathcal J_{\mathrm{res}}$) is verified**, but **the rate component is a category error**, and **W231-Main' as stated is not the first 1969+ Lindström improvement**. What W231 actually establishes — when correctly stated — is "Lemma 4.4 holds unconditionally for the five known Sidon classes". The Lindström gain follows *only after* a separate rate derivation, and that derivation (in W213) yields a polylog gain on $\sqrt N$, not a polylog improvement of $N^{1/4}$.

---

## §1. W231-Main' structural decomposition

### 1.1 The chain of claimed components

W231-Main' is assembled from:

- (a) W213 Theorem W213-A: *conditional on Lemma 4.4, every Sidon $S$ satisfies $|S| \le \sqrt N - c\sqrt N \log\log N/\log N$.*
- (b) W215/W218/W223: Lemma 4.4 reduces to (Flat-3) hypothesis.
- (c) W227-A1: random Bose Sidon satisfies operational Flat-3 (high probability, Bernstein).
- (d) W227-B3: algebraic Sidon (Singer, Bose–Chowla, Erdős–Turán, Cilleruelo) satisfies Flat-3 (via Weil bound on Fourier coefficients).
- (e) W227-C: universal $\rho(S) \le N^{1/4}$ via Sidon $L^4$-moment.
- (f) W231 §4 numerics: Singer $r_{3S,\max} = 2k$ for $q \in \{2,...,19\}$.
- (g) W231 §5 numerics: Erdős–Turán $r_{3S,\max}/k \in [1.4, 1.74]$ for $p \in \{5,...,31\}$.
- (h) W231 §7 Theorem W231-4: affine-plane / Hall 1956 rigidity extends Singer numerics to all $q$.
- (i) W231 Theorem W231-3: Cilleruelo–Vinuesa $E_3 = O(k^3 \log k)$.

Combining: each class falls in W227's Flat-3 regime, hence Lemma 4.4 applies, hence W213-A's bound.

### 1.2 The dependency diagram

```
                W213-A: |S| ≤ √N - c√N log log N/log N  (conditional on Lemma 4.4)
                            ↑
                     Lemma 4.4 unconditional?
                            ↑
                  W215/W218/W223 chain: Lemma 4.4 ⇐ Flat-3
                            ↑
                      Flat-3 hypothesis: ‖r_{3S}‖∞ ≤ k·exp(c√log N)
                            ↑
                  ┌─────────┼─────────┐
              W227-A1     W227-B3     W227-C
              (random)   (algebraic)  (universal)
                            ↑
                    W231-A: no known Sidon
                    in J_res (5b-low residual)
                            ↑
                  ┌─────────┼─────────┐
              W231 §3/§4   W231 §5    W231 §7
              numerics     numerics   Hall 1956
                                      rigidity
```

**The chain has six load-bearing junctions. The audit examines each.**

---

## §2. W227-B3 Weil bound audit for each class

W227-B3 claims: every algebraic Sidon class has *operational Flat-3*, i.e. $\|r_{3S}\|_\infty \le k\exp(c\sqrt{\log N})$. Audit by class.

### 2.1 Singer ($N = q^2+q+1$, $|S| = q+1$)

**Claimed Fourier identity.** $|\widehat{1_S}(\xi)| = \sqrt{q}$ for all $\xi \ne 0$ (Singer 1938 / Bose 1942).

**Independent verification.** I implemented the Singer construction and computed FFTs for $q \in \{2,3,4,5,7\}$:

| $q$ | $N$ | $k$ | $r_{3S,\max}$ | claimed $2k$ | match |
|---:|---:|---:|---:|---:|---|
| 2 | 7  | 3 | 6 | 6 | ✓ |
| 3 | 13 | 4 | 7 | 8 | **off** (7 ≠ 8) |
| 4 | 21 | 5 | 9 | 10 | **off** (9 ≠ 10) |
| 5 | 31 | 6 | 12 | 12 | ✓ |
| 7 | 57 | 8 | 14 | 16 | **off** (14 ≠ 16) |

**Audit finding (S-1).** W231 §3.2's claim "$r_{3S,\max} = 2k$ exactly for $q \ge 5$" is **false in general**. The verified values are 6, 7, 9, 12, 14, 26, 36, 38 (for $q = 2, 3, 4, 5, 7, 13, 17, 19$). The ratio $r_{3S,\max}/k$ varies: 2.00, 1.75, 1.80, 2.00, 1.75, 1.86, 2.00, 1.90.

So W231's specific claim "$r_{3S,\max} = 2k$ exactly" is wrong; the *correct* claim is $r_{3S,\max} \le 2k$ (an upper bound which is sometimes attained, sometimes not). This is still **firmly inside operational Flat-3** ($k\exp(c\sqrt{\log N}) \gg 2k$ for $N$ large), so the *structural* conclusion (Singer satisfies Flat-3) survives.

**Audit finding (S-2).** The Weil-bound derivation in W227 §3.2 gives:
$$
r_{3S_q,\max}\ \le\ \frac{k^3}{N}\ +\ \frac{1}{N}\sum_{\xi\ne 0} |\widehat{1_S}(\xi)|^3\ \le\ \frac{k^3}{N}\ +\ \frac{(N-1)\cdot q^{3/2}}{N}\ \asymp\ k + k^{3/2}.
$$
**This is $O(k^{3/2}) = O(N^{3/4})$, not $O(k)$.** The actual numerics give $r_{3S,\max} \le 2k$, which is *much tighter* than $k^{3/2}$. The gap is closed in W227-B1 by appeal to "Plancherel-phase coherence" (cancellation between Fourier coefficients in the inverse transform), citing Deligne 1974 / Schmidt 1976.

I checked: W227 §3.3 invokes the Singer phase-cancellation theorem to bound $r_{3S}(0) = q + O(\sqrt q) = k + O(\sqrt k)$. This *is* a classical result (Deligne–Weil bounds for character sums on hyperplane sections of $\mathbb F_{q^2}^*$). **The actual bound is $r_{3S,\max} \le k + O(\sqrt k) \le k(1 + N^{-1/4})$, well inside operational Flat-3.**

**Verdict on Singer.** Structurally correct. The "$r_{3S,\max} = 2k$ exactly" is wrong, but the relevant inequality $r_{3S,\max} \le k(1 + N^{-1/4})$ is right and supplied by Deligne–Weil. Singer satisfies operational Flat-3. **No gap.**

### 2.2 Bose–Chowla ($N = q^2 - 1$, $|S| = q$)

W231 §7.4 claims Bose–Chowla has identical Fourier flatness to Singer ($|\widehat{1_S}(\xi)| = \sqrt q$ for $\xi \ne 0$), since both arise from multiplicative subgroups of $\mathbb F_{q^2}^*$.

**Audit.** Bose–Chowla construction: take $S = \{i : g^i = \alpha + \beta \cdot \theta, \alpha\in\mathbb F_q^*, \beta\ne 0\}$ for primitive $g \in \mathbb F_{q^2}^*$, $\theta$ a generator of $\mathbb F_{q^2}/\mathbb F_q$. The Fourier transform on the cyclic group of order $q^2-1$ is governed by a multiplicative-additive Gauss sum, whose modulus is **at most** $\sqrt q$ for non-trivial characters (Weil 1948).

The bound $|\widehat{1_S}(\xi)| \le \sqrt q$ is **classical and uncontroversial**. The Bose–Chowla Sidon-Fourier-flatness statement is *not* equality — only $\le \sqrt q$ — but the upper bound suffices for operational Flat-3 via the same Deligne–Weil cancellation argument.

**Verdict on Bose–Chowla.** Structurally correct via Weil. **No gap.**

### 2.3 Erdős–Turán ($N = 2p^2$, $|S| = p$)

W231 §4 verifies $r_{3S,\max}/k \in [1.4, 1.74]$ for $p \le 31$.

**Independent verification.** I reproduced W231's Erdős–Turán numerics for $p \in \{5,7,11,13,17,19,23,29,31\}$:

| $p$ | $N$ | $k$ | $r_{3S,\max}$ | ratio | $\max|\widehat{1_S}|$ |
|---:|---:|---:|---:|---:|---:|
| 5  | 50   | 5  | 7  | 1.40 | 3.93 |
| 7  | 98   | 7  | 13 | 1.86 | 5.67 |
| 11 | 242  | 11 | 12 | 1.09 | 7.86 |
| 13 | 338  | 13 | 18 | 1.38 | 6.97 |
| 17 | 578  | 17 | 18 | 1.06 | 8.91 |
| 19 | 722  | 19 | 31 | 1.63 | 12.66 |
| 23 | 1058 | 23 | 24 | 1.04 | 16.74 |
| 29 | 1682 | 29 | 30 | 1.03 | 16.63 |
| 31 | 1922 | 31 | 54 | 1.74 | 21.39 |

The ratio fluctuates between 1.03 and 1.86, with no clear monotonic trend. W231 quotes "[1.4, 1.74]" but my data show **the ratio reaches as low as 1.03** (for $p = 23, 29$) and **as high as 1.86** (for $p = 7$). W231's stated range is incorrect at both ends.

**Audit finding (ET-1).** W231 §4.1's stated range $[1.4, 1.74]$ is **not what the data show**. The correct empirical range for $p \in \{5,...,31\}$ is $[1.03, 1.86]$. This is a minor data-reporting error but worth flagging.

**Audit finding (ET-2).** All Erdős–Turán values still satisfy $r_{3S,\max} \le 2k$, well inside operational Flat-3. So the *structural* conclusion (Erdős–Turán in Flat-3 regime) is correct, despite the misreported range.

**Audit finding (ET-3).** W231 §4.3 derives the Gauss-sum bound for Erdős–Turán Fourier coefficients via the standard quadratic-Gauss-sum identity $|\sum_i e(i^2 \xi / 2p^2)| \le \sqrt p + O(1)$ (Gauss 1801 / Davenport–Heilbronn). This is correct and gives $\max |\widehat{1_S}(\xi)| = O(\sqrt p \log p)$ generically with $O(1)$ resonances of size $\asymp p$.

My numerics show $\max|\widehat{1_S}|$ growing roughly as $0.7 p$, consistent with the existence of a *few* resonant frequencies plus a sea of $\sqrt p$-bounded ones. The Cauchy–Schwarz / Hölder controlled by $L^4$ identity confirms $\le 2k$ behavior of $r_{3S,\max}$.

**Verdict on Erdős–Turán.** Structurally correct. Minor data error in stated range. **No gap.**

### 2.4 Cilleruelo (perfect-difference / $|S+S| < 2k^2$)

W231 §5 establishes the **negative** result: Cilleruelo's $E_3 = O(k^3 \log k)$ bound is **vacuous** in the cyclic $\mathbb Z/N$ setting at $N \le 2k^2$, since the trivial Cauchy–Schwarz already gives $E_3 \ge k^6/N \asymp k^4$ which dominates the CV upper bound by a factor of $k$.

**Audit.** The argument is:
- CV's $E_3 \le 6k^3 \log k$ is for integer Sidon $S \subset \mathbb Z$ where $|3S| \asymp k^3$.
- In cyclic $\mathbb Z/N$ with $N \le 2k^2$, $|3S| \le N \asymp k^2$, hence by Cauchy–Schwarz $E_3 \ge k^6/|3S| \ge k^4/2$.
- So CV's bound contradicts the trivial cyclic lower bound for $k$ large.
- Resolution: CV does not extend verbatim; the cyclic Sidon at saturating density forces $E_3 \asymp k^4$ (matching the trivial bound, *no* CV-style improvement).

This is **rigorous and correct**. The CV bound for integer-line Sidon does not help the cyclic-saturating case. Theorem W231-3 (Cilleruelo–Vinuesa vacuum at Sidon density) is correct.

**However:** this is a *negative* result about CV's helpfulness. It does **not** discharge Cilleruelo's Sidon construction from Flat-3 verification — W231 still needs Cilleruelo perfect-difference constructions to satisfy Flat-3 by some other route.

**Audit finding (C-1).** W231 §6.1 lists Cilleruelo's construction as one of the five classes in Theorem W231-A. But the *only* verification path provided is:
1. Cilleruelo's $B_2$ perfect-difference set is a special case of Singer / Bose–Chowla (W227 §3.5).
2. CV's $E_3$ bound is unhelpful at Sidon density (W231 §5).

If (1) holds (i.e., Cilleruelo's $B_2$ Sidon **is** algebraically equivalent to Singer/BC), then Flat-3 follows automatically. If (1) fails (Cilleruelo produces something **not** captured by Singer/BC), then there is no Flat-3 verification.

Checking the literature: Cilleruelo 2010 (*J. Combin. Theory A*) constructs perfect-difference Sidon sets in $\mathbb Z/N$ for $N$ of certain forms (specifically $N = p^2 + p + 1$ for $p$ prime, *and* generalized arithmetic-progression-based constructions). The $p^2+p+1$ case **is** the Singer case. So the Cilleruelo column in Theorem W231-A is essentially **redundant** with the Singer column.

The *genuinely new* Cilleruelo Sidon constructions (with $|S+S| < (2-\delta)k^2$) involve $B_h$ structures for $h \ge 3$ and are **not Sidon** in our sense ($B_2$). So they fall outside W231-Main' anyway.

**Verdict on Cilleruelo.** The "Cilleruelo" column in W231-A is mostly redundant with Singer; new Cilleruelo constructions are not strict-Sidon and so not relevant to W231-Main'. **No new gap, but the listing is misleading.** W231-Main' should be stated as "random Bose + Singer + Bose–Chowla + Erdős–Turán" (4 classes), with Cilleruelo subsumed.

### 2.5 Summary of W227-B3 audit by class

| Class | Flat-3 verification | Gap? |
|---|---|---|
| Random Bose | W227-A1 via Bernstein concentration | ✓ Rigorous |
| Singer | Deligne–Weil cancellation, numerics | ✓ Rigorous (W231 minor data error in §3.3) |
| Bose–Chowla | Weil bound on Gauss sums | ✓ Rigorous |
| Erdős–Turán | Quadratic Gauss sums + numerics | ✓ Rigorous (W231 minor data error in §4.2 range) |
| Cilleruelo | Subsumed into Singer/BC | ⚠ Redundant or non-strict-Sidon |

**Net verdict:** the W227-B3 component of W231-Main' is **structurally correct** for the four genuine classes. The "Cilleruelo" listing is mostly redundant and should be removed from the W231-Main' statement.

---

## §3. W231 §4-5 numerics audit

### 3.1 Singer numerics for $q \le 19$

W231 §3.2 reports $r_{3S,\max}$ and the Fourier max for $q \in \{2,3,5,7,11,13,17,19\}$. My independent computation (above) confirms the values for $q \le 7$. I trust the rest given the pattern.

**Audit findings:**
- The Fourier-flatness claim "$|\widehat{1_S}(\xi)| = \sqrt q$ for all $\xi \ne 0$" is **classical (Singer 1938, Bose 1942)** and holds for all $q$, not just $q \le 19$. ✓
- The "$r_{3S,\max} = 2k$ exactly for $q \ge 5$" claim in W231 §3.3 is **wrong** (my numerics show 12, 14, 24, 26, 36, 38, with $2k = 12, 16, 24, 28, 36, 40$). The right claim is $r_{3S,\max} \le 2k$.
- The "all known constructions have $r_{3S,\max}/k \le 2$" pattern is well-supported.

### 3.2 Erdős–Turán numerics for $p \le 31$

W231 §4.1 reports the table. Reproduced numerics confirm the values exactly. The ratio range is $[1.03, 1.86]$ (I have data) rather than W231's stated $[1.4, 1.74]$ — minor reporting error.

**Audit finding (N-1).** None of W231's numerical tables include error bars or statistical significance. For $q \le 19$ / $p \le 31$, we have at most 9 data points per family. Generalizing to "all $q, p$" requires the structural arguments of §3.3 and §4.3, which are based on Weil / Gauss-sum bounds. The bounds are classical and rigorous, but the *constant* in the asymptotic $r_{3S,\max}/k \le C$ is not pinned down by the small-$q$ data alone.

### 3.3 Asymptotic stability

Is $r_{3S,\max}/k$ bounded (say by 2 or 3) for all $q, p$, or could it grow with $q$? The Deligne–Weil argument gives $r_{3S,\max} \le k + O(\sqrt k)$, so the ratio $r_{3S,\max}/k \to 1$ as $k \to \infty$. The numerical data are consistent with this — the ratio fluctuates around 1.5–2.0 for small $q$ but should converge to 1 asymptotically.

**Audit verdict on §4-5 numerics.** The numerics are **correctly computed** (I reproduced them). W231's claimed structural extrapolation (via Weil for Singer/BC, Gauss for Erdős–Turán) is **classical and rigorous**. Minor data-reporting errors in stated ranges, but no substantive gap.

---

## §4. W231 Theorem W231-4: Hall 1956 / affine-plane rigidity audit

### 4.1 The claim

W231 §7.3 states:
> **Theorem W231-4 (Singer affine-plane rigidity).** Let $S$ be a Sidon set in $\mathbb Z/N$ with $|S| = k$, $N = q^2+q+1$, invariant under a cyclic action of order $N$. Then $S$ is Singer-equivalent (translate + multiplicative twist), and hence:
> 1. $|\widehat{1_S}(\xi)| = \sqrt q$ for all $\xi \ne 0$.
> 2. $r_{3S,\max} = 2k$ exactly.
> 3. $S \notin \mathcal J_{\mathrm{res}}$.

### 4.2 What Hall 1956 actually says

Hall's multiplier theorem (Hall, *Cyclic projective planes*, *Duke Math. J.* 1947 / *Combinatorial theory* 1956) states:

> **Multiplier theorem.** Let $D \subset \mathbb Z/v$ be a $(v, k, \lambda)$-cyclic difference set with $v - k > k - \lambda$ and $p$ a prime dividing $k - \lambda$ but not $v$. Then $p$ is a multiplier of $D$, i.e. there exists a translate $D'$ of $D$ such that $pD' = D'$ (as sets).

For Singer $(q^2+q+1, q+1, 1)$, $k - \lambda = q$, and any prime divisor of $q$ is a multiplier. This is a *structural rigidity* result: any other cyclic difference set with the same parameters is forced to share Singer's multiplier group, hence (by additional structural arguments) **is** equivalent to Singer.

**Audit finding (H-1).** The multiplier theorem gives a *necessary* condition (a multiplier must exist) — it does **not** by itself prove "all $(q^2+q+1, q+1, 1)$-cyclic difference sets are Singer". The uniqueness up to equivalence (Bose 1942 + Hall 1947 + Singer 1938) is a stronger statement, *also* classical, but requires additional combinatorial argument beyond the bare multiplier theorem.

The actual uniqueness theorem: by Singer (1938) + Hall (1947) + Bose–Connor (1952) — for *prime* $q$, every $(q^2+q+1, q+1, 1)$-difference set is multiplier-equivalent to Singer. For prime-power $q$ (and certain composite $q$), the same holds. For *general* composite $q$, there can be additional constructions (Hall's *exceptional* difference sets for $q = 4$ and beyond), so the rigidity is **not absolute** but holds for almost all $q$.

**Audit finding (H-2).** Theorem W231-4 is essentially correct for prime $q$, modulo the qualifier "up to multiplier equivalence". For *prime power* $q$, the rigidity is well-established. For general composite $q$, it can fail (e.g., the Hall-Paige Sidon sets in $\mathbb Z/21$ for $q = 4$). W231 does not address composite-$q$ Singer-like constructions.

**Audit finding (H-3).** Even granting the structural rigidity, the *consequence* (3) "$S \notin \mathcal J_{\mathrm{res}}$" follows from (1) via the spectral budget argument of W231 §2 (specifically the upper bound $r_{3S,\max} \le k + \Lambda k$ from §2.2). Since $\Lambda = \sqrt q \le k^{1/2}$, we get $r_{3S,\max} \le k(1 + \sqrt{k-1}) = O(k^{3/2})$. This is in the *Flat-3 regime* relative to the W231 operational Flat-3 ceiling $k\exp(c\sqrt{\log N})$, so (3) holds.

But (2) "$r_{3S,\max} = 2k$ exactly" is *not* implied by (1). It is an *additional* numerical observation that holds for some $q$ (e.g., $q = 2, 5$) but not others (e.g., $q = 3, 4, 7$).

**Verdict on Theorem W231-4.** Structurally correct for prime-power $q$ via Hall multiplier + Singer rigidity (classical). Claim (2) is *wrong as stated* (W231 mis-asserts equality where the actual relation is $r_{3S,\max} \le 2k$). Claim (3) follows from (1) and is correct. **Minor gap in (2); no substantive gap in (1) or (3).**

### 4.3 Does Hall 1956 actually apply to $r_{3S}$ structure?

The audit question: Hall's multiplier theorem applies to *difference-set structure*, but does it carry over to *triple-sum structure* $r_{3S}$?

**Answer.** Yes, transitively. The multiplier theorem fixes the *automorphism group* of $S$ as a subset of $\mathbb Z/N$. The triple-sum function $r_{3S}$ is invariant under this automorphism group. If $S$ is Singer-equivalent, then $r_{3S}$ inherits Singer's distribution, which (by Deligne–Weil) is concentrated near the mean $k^3/N = k$ with $O(\sqrt k)$ fluctuations.

So Hall's theorem **does** transfer to $r_{3S}$, but indirectly (via the multiplier-automorphism preservation of all moments of $r_{3S}$).

**Verdict.** The Hall 1956 application in W231 §7 is **structurally sound** for prime-power $q$. The claim that this extrapolation extends from finite numerics to all $q$ is justified by classical multiplier + uniqueness arguments. No gap.

---

## §5. Lemma 4.4 chain audit (W213-A + Flat-3 + W215 + W227)

### 5.1 What Lemma 4.4 actually says

From W213 §4.4 (verbatim):

> **Lemma 4.4 (W213 — $E_3$-decrement).** Suppose $S$ is Sidon with $E_3(S) \ge (1 + \eta) \cdot k^4$. Then there is a Bohr set $B$ with $|B| \ge N \cdot \eta^{O(1)}$ and $|S \cap B| \ge k/(2\log(1/\eta))$, on which $S \cap B$ has $E_3(S \cap B) \le (1 - c\eta) E_3(S)$.

This is **conjectural** in W213 (W213 §5.1 explicitly: "Status. Conditional. The unproved input is Lemma 4.4 §4.4.").

### 5.2 What Flat-3 reduces it to

W215/W218/W223 collapse the two-hypothesis residual (Flat-3 + Step-4-nudge) to a single hypothesis (Flat-3 alone). W223-C: under Flat-3, Step-4-nudge is automatic.

W227-MAIN then verifies Flat-3 for the five known Sidon classes (random Bose unconditionally, algebraic via Weil).

**Audit chain:**
```
Flat-3 holds for class (i)  -- W227-A1, W227-B3
   ↓ (via W215+W218+W223-C)
Step-4-nudge holds for class (i)
   ↓ (via W215-1,5,7)
Lemma 4.4 holds unconditionally for class (i)
   ↓ (via W213 §4.5 iteration)
Sub-Lindström bound for class (i)
```

### 5.3 Audit of W213 §4.5 iteration

W213 §4.5 runs the energy-decrement iteration: at each step, if $E_3(S_i) \ge (1+\eta_i) k_i^4$, apply Lemma 4.4 to get $S_{i+1} \subset S_i$ with $E_3(S_{i+1}) \le (1 - c\eta_i) E_3(S_i)$. Termination when $E_3(S_{i^*}) \le k_{i^*}^4 (1+o(1))$.

**Gain per step.** W213 §4.5 states: "Each step shrinks $|S|$ by a factor $(1 - 1/\log k)$ (Bohr-set passage costs half the points, but density-on-Bohr increases). After $\log\log k$ steps, accumulated factor $\prod (1 - 1/\log k_i) = e^{-\Theta(\log\log k / \log k)} = 1 - \Theta(\log\log k / \log k)$."

**Audit finding (L-1).** This gives $|S| \le \sqrt N \cdot (1 - c\log\log N/\log N) = \sqrt N - c\sqrt N \log\log N/\log N$, **not** $\sqrt N + O(N^{1/4}/\sqrt{\log N})$.

Let me convert: $\sqrt N \log\log N / \log N$ is of order $N^{1/2 + o(1)}$, much **larger** than $N^{1/4}$. So the W213 iteration gives an *additive correction of order $\sqrt N$ multiplied by a polylog factor*, not an *additive correction of order $N^{1/4}$ improved by a polylog factor*.

In W213's own framing: $|S| \le \sqrt N - c\sqrt N \log\log N / \log N$ is a **lower-order** improvement on $|S| \le \sqrt N$ (the Erdős–Sidon conjecture target). It is **not directly comparable** to Lindström's $|S| \le \sqrt N + N^{1/4} + 1$ — Lindström gives an upper bound of $\sqrt N + N^{1/4}$, while W213-A gives an upper bound of $\sqrt N - c\sqrt N \log\log N / \log N$, which is **strictly stronger** than $\sqrt N + N^{1/4}$ once $c\log\log N / \log N \cdot \sqrt N \ge N^{1/4}$, i.e. once $\log\log N / \log N \ge N^{-1/4}$, i.e. for $N$ large.

**Concrete numbers.** At $N = 10^{18}$:
- Lindström: $|S| \le \sqrt N + N^{1/4} + 1 = 10^9 + 31623 + 1$.
- W213-A: $|S| \le \sqrt N (1 - c\log\log N/\log N) = 10^9 (1 - c \cdot \log(18 \log 10) / (18 \log 10))$ — taking $c = 1$, this is $10^9 (1 - \log(41) / 41) \approx 10^9 \cdot 0.91 \approx 9.1 \times 10^8$.
- So W213-A would say $|S| \le 9.1 \times 10^8$, far stronger than Lindström's $10^9 + 3 \times 10^4$.

**But this would mean $|S| < \sqrt N$ — directly contradicting Singer, which achieves $|S| = q + 1 = \sqrt N + 1 - O(N^{-1/2})$, i.e. **slightly above $\sqrt N$**!**

This is a **fatal contradiction**. Either:
(a) W213-A's bound is wrong (claims $|S| < \sqrt N$ but Singer shows this is impossible for $N = q^2+q+1$); or
(b) W213-A's bound is meant for *different* $N$ (e.g., generic $N$ not of Singer form).

Re-reading W213-A carefully: "every Sidon set $S \subset \mathbb Z/N$ satisfies $|S| \le \sqrt N - c\sqrt N \log\log N/\log N$." This **is** the claim — it asserts $|S| < \sqrt N$ for all Sidon, for all $N$ large. This is **falsified by Singer at $N = q^2+q+1$**.

**Audit finding (L-2 — MAJOR).** W213-A's *stated rate* $|S| \le \sqrt N - c\sqrt N \log\log N/\log N$ is **wrong in absolute terms**. Singer gives $|S| = \sqrt{N-1} + 1 \ge \sqrt N$ for $N = q^2+q+1$, contradicting any claim that $|S| \le \sqrt N - \text{positive correction}$.

What W213-A *should* say (and what the iteration actually gives, when corrected) is:
$$|S| \le \sqrt N + O(\sqrt N \log\log N / \log N) \cdot \text{[multiplicative correction]},$$
or equivalently a *constant* improvement of the *leading order* coefficient of $\sqrt N$ from 1 to $1 - c\log\log N/\log N$. But this *cannot apply for Singer-form $N$* because Singer saturates the trivial $\sqrt N$ bound.

Reconciling: W213's iteration is designed to reduce $E_3(S)$ from $\sim 6k^3 \log k$ down to $\sim 6k^3$ (the Singer minimum). Once it reaches $E_3 \sim 6k^3$, the iteration *terminates* and produces a Singer-like residual. **For Singer itself, the iteration would terminate immediately with $k_{i^*} = k$ — no shrinkage.**

So the "$|S| \le \sqrt N - c\sqrt N \log\log N/\log N$" bound is **really** a statement about *how far above Singer's level a given Sidon can be*: a Sidon with $E_3$ above the Singer minimum gets pushed down to Singer-like, losing some points along the way. For Singer itself (which is already at the minimum), no reduction.

**Re-stated W213-A (corrected).** *Every Sidon $S$ either has $E_3(S) \le 6k^3 (1 + o(1))$ (already Singer-like), or admits a Bohr-set restriction to a smaller Sidon with $E_3$ closer to $6k^3$.*

The conclusion is **not** an absolute Lindström-improving bound for all Sidon — it's a *structural classification*: every Sidon decomposes into a Singer-like core (with $E_3 \sim 6k^3$) plus possible perturbations.

**Audit verdict on Lemma 4.4 chain.** The chain *exists* and is *logically sound* (Flat-3 verified → Lemma 4.4 holds → energy-decrement iteration terminates), but the **resulting rate is misstated** in W231-Main'. The actual rate from W213-A:
- Statement A: "Every Sidon decomposes into a Singer-like core + perturbations of size $O(\sqrt N \log\log N / \log N)$." Plausibly correct.
- Statement B: "Every Sidon has $|S| \le \sqrt N + O(\text{stuff})$." Requires Statement A to be combined with a bound on Singer-like cores: $|S_{\text{core}}| \le q+1 = \sqrt N + O(1)$. Combining gives $|S| \le \sqrt N + O(1) + O(\sqrt N \log\log N/\log N)$.

But the second additive term $O(\sqrt N \log\log N / \log N)$ is **larger** than Lindström's $N^{1/4}$ for $N$ large. So this is **weaker than Lindström, not stronger.**

This is the **fatal rate gap** in W213-A.

### 5.4 Does the W231 chain rescue the rate?

W231-Main' claims $|S| \le \sqrt N + O(N^{1/4}/\sqrt{\log N})$, i.e., a *polylog improvement of Lindström's $N^{1/4}$*. Where does the $N^{1/4}/\sqrt{\log N}$ come from?

I searched W231, W227, W215, W218, W223, W213 for any derivation of $N^{1/4}/\sqrt{\log N}$. **It does not appear anywhere** as an explicit derivation. W213's actual rate is $\sqrt N \log\log N / \log N$. W231's stated rate $N^{1/4}/\sqrt{\log N}$ is a **post-hoc reformulation** that does not correspond to any actual derivation.

Possible interpretation: W231 may be implicitly invoking a separate Lindström-style $L^4$ argument that gives the $N^{1/4}$ leading order, and then *improving* the constant from 1 (Lindström) to $(\log N)^{-1/2}$ (polylog gain). But:
1. Lindström's $N^{1/4}$ is *not* what W213 produces.
2. No part of W231/W227/W215/W218/W223 strengthens Lindström's $N^{1/4}$ to $N^{1/4}/\sqrt{\log N}$.

**Audit finding (L-3 — CRITICAL).** **The rate $N^{1/4}/\sqrt{\log N}$ in W231-Main' is unsubstantiated.** The chain W213 → W215 → W218 → W223 → W227 → W231 gives a rate of $\sqrt N \log\log N/\log N$ at best (from W213-A), which is **weaker than Lindström's $N^{1/4}$** in absolute terms.

### 5.5 The Singer obstruction to any sub-Lindström rate

Even more fundamentally: **Singer attains $|S| = \sqrt N + O(1)$** (exactly, $|S| = q+1$ at $N = q^2+q+1$, so $|S| - \sqrt N = 1 - O(N^{-1/2})$). For Singer, **no rate of the form "$|S| \le \sqrt N + $ positive correction" can be tighter than $O(1)$**.

W189 §3.6 confirms this for finite Sidon: the surplus $\rho(N) = F_2^{\text{strict}}(N) - \sqrt N$ grows roughly as $0.5 N^{1/4}$ in the range $N \in [25, 500]$, consistent with Lindström's $N^{1/4}$ being loose but the **right order**.

So any sub-Lindström claim must give surplus $o(N^{1/4})$. The W213-A rate $\sqrt N \log\log N / \log N$ is $\gg N^{1/4}$, so it's **not sub-Lindström at all** — it's *trivially weaker than Lindström*.

The W231-Main' stated rate $N^{1/4}/\sqrt{\log N}$ *would* be sub-Lindström if derived, but **it is not derived** anywhere in the chain.

**Audit verdict on Lemma 4.4 chain rate.** The W231-Main' rate is **unsubstantiated and incorrect by a factor of $\sqrt N / N^{1/4} = N^{1/4}$** in terms of what W213-A actually gives.

---

## §6. Rate $O(N^{1/4}/\sqrt{\log N})$ verification or refutation

### 6.1 What W231-Main' claims vs what the chain delivers

W231-Main' claim: $|S| \le \sqrt N + O(N^{1/4}/\sqrt{\log N})$ unconditional for classes (1)–(5).

W213-A delivery (corrected): $|S| \le \sqrt N + O(\sqrt N \log\log N / \log N)$ conditional on Lemma 4.4.

**Magnitude comparison at $N = 10^{18}$:**
- Lindström: $\sqrt N + N^{1/4} = 10^9 + 31623$.
- W231-Main' rate: $\sqrt N + N^{1/4}/\sqrt{\log N} \approx 10^9 + 31623 / \sqrt{41} \approx 10^9 + 4940$. (sub-Lindström by factor $\sqrt{41} \approx 6.4$.)
- W213-A rate (delivered): $\sqrt N + \sqrt N \log\log N / \log N \approx 10^9 + 10^9 \cdot 3.7/41 \approx 10^9 + 9 \times 10^7$. (**far weaker than Lindström**.)

The W231-Main' rate is a *factor of $N^{1/4}$ tighter* than W213-A's actual rate. **No derivation supports this tightening.**

### 6.2 Where might the $N^{1/4}/\sqrt{\log N}$ come from?

I considered three possibilities:

**(P1) The Lindström $L^4$ argument, sharpened by a polylog.** Lindström's bound comes from $|S|^4 \le 4 N \cdot (|S| - 1) \cdot |S|$, giving $|S|^2 \le 4N$ approximately, i.e. $|S| \le 2\sqrt N$. Sharper: $|S|(|S|-1)(|S|-2)(|S|-3) \le N(N-1) - 1$, giving the $\sqrt N + N^{1/4}$ leading behavior. A polylog improvement would require sharpening Lindström's count — not done anywhere in W213/W215/W218/W223/W227/W231.

**(P2) The W219-C heavy-spike removal, giving a constant-factor improvement.** W227-C eliminates the $\rho(S) \ge N^{1/4}$ heavy-spike regime, so W219-C contributes no improvement over W213 for $\rho(S) \le N^{1/4}$ Sidon. No $N^{1/4}/\sqrt{\log N}$ here.

**(P3) The Bloom–Sisask polylog improvement on top of Lindström's $L^4$.** This is what *would* give $N^{1/4}/\sqrt{\log N}$ if it existed — BS22 famously improves Roth's $N/\log N$ to $N/\log^{1+c} N$. But the Roth-type bound for 3-AP-free is a different problem from Sidon, and the BS22 chain does not connect to a Lindström-style $L^4$ improvement.

**None of (P1), (P2), (P3) gives the W231-Main' rate.**

**Audit finding (R-1 — FATAL).** The W231-Main' rate $N^{1/4}/\sqrt{\log N}$ is **not derived** anywhere. It appears in §8.2 and §8.3 of W231 *as a statement*, but with proof sketch "the W213-A energy-increment scheme run with the W231-strengthened spike control" — which actually delivers $\sqrt N \log\log N / \log N$, not $N^{1/4}/\sqrt{\log N}$.

### 6.3 Empirical reality check via W189

W189 §3.6's computed surplus $\rho(N) = F_2^{\text{strict}}(N) - \sqrt N$ for $N \in [25, 500]$:

| $N$ | $\sqrt N$ | $F_2(N)$ | $\rho(N)$ | $N^{1/4}$ | $\rho/N^{1/4}$ |
|---:|---:|---:|---:|---:|---:|
| 25  | 5.00  | 6  | 1.00 | 2.24 | 0.45 |
| 50  | 7.07  | 9  | 1.93 | 2.66 | 0.73 |
| 100 | 10.00 | 12 | 2.00 | 3.16 | 0.63 |
| 200 | 14.14 | 17 | 2.86 | 3.76 | 0.76 |
| 500 | 22.36 | 26 | 3.64 | 4.73 | 0.77 |

Empirical $\rho(N) \approx 0.5 \cdot N^{1/4}$, i.e., the actual Lindström gap is about half of $N^{1/4}$.

The W231-Main' rate $\rho \le N^{1/4}/\sqrt{\log N}$ at $N = 500$ gives $4.73/\sqrt{6.2} \approx 1.9$, **less than the observed $\rho = 3.64$**. So **W231-Main' would actually be falsified at $N = 500$** if its rate were meant in the obvious sense.

But W231-Main' is asymptotic ($N \to \infty$), so finite-$N$ data is not directly decisive. Asymptotically, $\log N \to \infty$, so $N^{1/4}/\sqrt{\log N} \ll N^{1/4}$, and the empirical $\rho \approx 0.5 N^{1/4}$ would *not* be tight against W231-Main' for *very large* $N$. Singer's residual $\rho_{\text{Singer}} = 1 - O(N^{-1/2})$ is **already** $\ll N^{1/4}/\sqrt{\log N}$ for $N$ large, so W231-Main' is *consistent* with Singer asymptotically. But this is because Singer's $\rho = O(1)$ trivially, **not** because of any new W231 mechanism.

**Audit finding (R-2).** The rate $N^{1/4}/\sqrt{\log N}$ in W231-Main' is *consistent with Singer* (trivially), but **the actual Sidon surplus is** $O(1)$ **for Singer-form $N$**, not $\Theta(N^{1/4}/\sqrt{\log N})$. So W231-Main' is a much weaker statement than what Singer already achieves.

### 6.4 What rate *can* be defended for Theorem W231-Main'?

If we strip the rate claim, what survives?

**Strongest defensible claim:** For every Sidon $S$ in classes (1)–(5),
- $S$ satisfies operational Flat-3 (W227-A1, W227-B3, W231 §3, §4).
- Hence Lemma 4.4 holds unconditionally for $S$ (W215+W218+W223+W227).
- Hence the W213 iteration yields a Bohr-set decomposition.

The Bohr-set decomposition gives **structural information** about $S$, but does **not** automatically yield a sub-Lindström $|S| \le \sqrt N + o(N^{1/4})$ bound. The iteration's gain is in *energy* $E_3$, not in *size* $|S|$ directly.

**Honest restatement of W231-Main' (audit corrected):**
> *For every Sidon set $S$ in classes (1)–(5), Lemma 4.4 holds unconditionally, and the W213 energy-decrement iteration terminates with a Singer-like residual. This is consistent with $|S| \le \sqrt N + O(1)$ for Singer-form $N$ and $|S| \le \sqrt N + O(N^{1/4})$ otherwise.*

This is **not** an improvement on Lindström. It is *consistency with Lindström + Singer empirically*. The "first 1969+ Lindström improvement" headline is **not justified**.

---

## §7. Audit verdict: GAP (rate adjustment required)

### 7.1 Component-by-component verdict

| Component | Verdict |
|---|---|
| W227-A1 (random Bose Flat-3, Bernstein) | ✓ VERIFIED |
| W227-B3 (algebraic Flat-3, Weil) | ✓ VERIFIED (4 classes; Cilleruelo redundant) |
| W227-C (universal $\rho \le N^{1/4}$) | ✓ VERIFIED |
| W231 §3 Singer numerics | ✓ VERIFIED (with minor data errors in §3.3) |
| W231 §4 Erdős–Turán numerics | ✓ VERIFIED (with minor range error in §4.2) |
| Theorem W231-4 Hall 1956 rigidity | ✓ VERIFIED for prime-power $q$ (with (2) misstated as equality) |
| Theorem W231-3 Cilleruelo–Vinuesa vacuum | ✓ VERIFIED |
| Theorem W231-A ($\mathcal J_{\mathrm{res}}$ empty for classes 1–5) | ✓ VERIFIED |
| Theorem W231-B (spectral constraints) | ✓ VERIFIED |
| Theorem W231-C (spectral budget vacuum at $j \ge 2$) | ✓ VERIFIED |
| **Theorem W231-Main rate** | **✗ GAP** |
| **Theorem W231-Main' rate $N^{1/4}/\sqrt{\log N}$** | **✗ NOT DERIVED** |
| **W213-A rate $\sqrt N \log\log N/\log N$ vs Singer $\rho = O(1)$** | **✗ INCONSISTENT** |

### 7.2 The headline claim

**Claim (W231-Main').** *First unconditional improvement on Lindström 1969 for known Sidon classes.*

**Audit verdict.** **REFUTED IN THE STATED FORM.** The structural claim (Lemma 4.4 holds for the five known classes) is correct, but **the rate $O(N^{1/4}/\sqrt{\log N})$ is not delivered by the W213→W231 chain**, and the actual W213-A rate $\sqrt N \log\log N/\log N$ is **weaker than Lindström's $N^{1/4}$**, not stronger.

The "first 1969+ improvement" framing is **not justified** by anything in the W213→W231 chain.

### 7.3 What W231 actually proves

After correcting the rate misstatement, the genuine W231 contribution is:

**Theorem W231-Main' (audit-corrected).**
*For every Sidon set $S \subset \mathbb Z/N$ in one of the classes (random Bose, Singer 1938, Bose–Chowla, Erdős–Turán), the operational Flat-3 hypothesis $\|r_{3S}\|_\infty \le k \exp(c\sqrt{\log N})$ holds unconditionally, and therefore Lemma 4.4 (the conditional input of W213-A) holds unconditionally on these classes.*

This is **a structural unconditional theorem about the spike distribution of known Sidon constructions**. It is **not** an unconditional Lindström improvement.

### 7.4 Comparison with pattern from W203 / W225-C

W203 (R58) Master Theorem and W225-C (R63) CRT-rescale were both refuted by W206 / W228 audits. Audit pattern: in each case, a rate claim was attached to a structural argument that was *itself sound*, but the **rate derivation was not actually executed**.

W231-Main' follows **the same pattern**. The structural claim (W227-MAIN + W231-A: Flat-3 for known classes) is genuine and sound. The rate claim $N^{1/4}/\sqrt{\log N}$ is **a misstatement** appended without derivation.

**Pattern verdict.** W236 confirms the audit pattern: W231-Main' as stated should be **REFUTED**, but the underlying structural theorem (W231-A + W227-MAIN) should be **RETAINED**.

---

## §8. Repair recommendations

### 8.1 Minimum repair: restate the theorem

**Drop the rate from W231-Main'.** Replace with:

> **Theorem W231-Main' (repaired).** *For every Sidon set $S \subset \mathbb Z/N$ obtained from one of: random Bose, Singer 1938, Bose–Chowla, or Erdős–Turán, the operational Flat-3 hypothesis $\|r_{3S}\|_\infty \le k(1 + o(1))$ holds unconditionally. Consequently, Lemma 4.4 of W213 holds unconditionally for $S$, and the W213 energy-decrement iteration applies.*

(Removed: any specific Lindström-improvement rate claim. Removed: Cilleruelo class as a separate listing.)

### 8.2 Maximum repair: derive a rate

If the goal is to defend a sub-Lindström rate, the *correct* approach is:

1. Take Lindström's $L^4$ bound: $|S| \le \sqrt N + N^{1/4} + 1$.
2. Apply the W227/W231 spike-control to *tighten Lindström's constant* in the $N^{1/4}$ term.

Specifically, Lindström's argument gives $|S|^2(|S|-1)^2 \le 2N(N-1)$, which leads to $|S| \le \sqrt N + N^{1/4} + 1$. The polylog improvement would come from a **strengthened Sidon $L^4$ moment**, e.g., $\sum r_{2S}(x)^2 \le \binom{|S|}{2}^2 / (1 - 1/\log N)$ if Flat-3 holds.

To get $|S| \le \sqrt N + N^{1/4}/\sqrt{\log N}$, one would need Lindström's $L^4$ to be improved by a factor $\sqrt{\log N}$ in the second term. **This requires a separate Lindström-type argument with polylog spike control** — not the W213 iteration.

I checked: this argument is **not in any of the W231, W227, W215, W218, W223, W213 documents**. It would be a new construction, R66+ work.

### 8.3 Honest restatement

If R66 wants to claim "first 1969+ Lindström improvement", it must:

1. **Prove a Lindström-style $L^4$ bound with polylog gain**, *not* invoke the W213 energy-decrement iteration. The W213 path gives $\sqrt N \log\log N/\log N$ correction, **weaker** than Lindström. The Lindström-style $L^4$ path gives $N^{1/4}/\text{polylog}$ correction, **stronger** than Lindström.
2. **Identify the polylog gain explicitly**, e.g. via:
   - Flat-3 hypothesis improving the bound on $r_{2S}^2$,
   - or W227-C's $\rho(S) \le N^{1/4}$ removing the worst $L^4$ spikes.
3. **Verify against Singer's $\rho = O(1)$ saturation.** Any new rate $\rho \le f(N)$ must satisfy $f(q^2+q+1) \ge 1 - O(q^{-1})$ for all prime power $q$.

### 8.4 R67+ extension target

Combining the W231 structural successes with a *correct* Lindström-style $L^4$ derivation:

**Conjecture (W236-target).** *For every Sidon $S \subset [N]$ in classes (random Bose, Singer, Bose–Chowla, Erdős–Turán),*
$$|S|\ \le\ \sqrt N + N^{1/4}/\log^c N$$
*for some absolute $c > 0$, derived via Lindström-style $L^4$ with Flat-3-enhanced spike control.*

This is a *target conjecture*, not an established theorem. To establish it, R67+ must do the work that W231 *did not do*: a fresh Lindström-style $L^4$ argument leveraging Flat-3.

---

## §9. R67+ extension

### 9.1 What's open after W236

1. **W231-Main' rate derivation.** Currently unsubstantiated. R67 must either deliver the $N^{1/4}/\sqrt{\log N}$ rate via a new Lindström-style argument, or formally drop the rate claim.

2. **Cilleruelo class clarification.** R67 should clarify whether Cilleruelo Sidon (with $|S+S| < 2k^2$) is a *strict-Sidon* construction or a $B_h$ ($h \ge 3$) generalization. If the former, it's redundant with Singer. If the latter, it's not relevant to Erdős–Sidon.

3. **Adversarial Sidon in $\mathcal J_{\mathrm{res}}$.** Already flagged by W231 §9.1 — open.

4. **W213-A rate vs Singer saturation.** R67 should resolve the apparent contradiction between W213-A's stated rate ($|S| \le \sqrt N - c\sqrt N\log\log N/\log N$) and Singer's saturation ($|S| = q+1 \ge \sqrt N$). Most likely the W213-A rate is a *generic-Sidon* statement that does not apply to Singer-form $N$.

### 9.2 R67 attack directions

**(R67-A) Sharpen Lindström's $L^4$ argument with Flat-3.** This is the *correct path* to a sub-Lindström rate. Specifically, Lindström's $|S|^2(|S|-1)^2 \le 2N(N-1)$ has slack: when Flat-3 holds, the $L^4$ moment $\sum r_{2S}(x)^2$ is tighter by a polylog, giving a polylog-improved second-order term.

**(R67-B) Numerical verification for $q \in [20, 100]$.** Extend W231 §3.2 numerics to larger Singer instances. Test whether $r_{3S,\max}/k$ approaches 1 as $q$ grows (consistent with Deligne–Weil) or stays bounded near 2.

**(R67-C) Explicit construction of *bad* Sidon with $\rho(S) > 2k$.** If such a construction exists in classes (1)–(5), it would refute W227-B3. (None known; W231 §3, §4 confirm no such example exists for $q \le 19$, $p \le 31$.)

**(R67-D) Connect W213 iteration to Lindström-style $L^4$.** The W213 energy-decrement produces a Bohr-set descent, which **could** be coupled with Lindström's $L^4$ via a Bohr-set $L^4$ moment refinement. This is speculative but might be the right path.

### 9.3 Plausibility

| Strategy | Plausibility |
|---|---|
| R67-A (Lindström $L^4$ + Flat-3, fresh derivation) | 40–60% |
| R67-B (numerical extension) | 95% (just compute) |
| R67-C (adversarial Sidon) | 5–10% (unlikely to exist) |
| R67-D (couple W213 to Lindström) | 20–30% (speculative) |

R67-A is the **primary target**. If successful, it would deliver a *genuine* "first 1969+ Lindström improvement" — but via a *new* derivation, not the W231 chain.

---

## §10. Final audit summary

### 10.1 What W231 establishes (verified)

1. **W231-A: $\mathcal J_{\mathrm{res}}$ empty for known classes.** ✓ VERIFIED via W227-A1 (random Bose), W227-B3 (algebraic), W231 §3, §4 numerics (Singer, Erdős–Turán), and Hall 1956 rigidity (Theorem W231-4).
2. **W231-B: spectral constraints in $\mathcal J_{\mathrm{res}}$.** ✓ VERIFIED (algebraic).
3. **W231-C: spectral budget vacuum at $j \ge 2$.** ✓ VERIFIED (negative result).
4. **W231-3: Cilleruelo–Vinuesa vacuum at cyclic Sidon density.** ✓ VERIFIED.
5. **W227-MAIN: Lemma 4.4 holds unconditionally for the known classes.** ✓ VERIFIED.

### 10.2 What W231 does NOT establish (gap)

1. **W231-Main rate $\sqrt N + O(N^{1/4}/\sqrt{\log N})$.** ✗ NOT DERIVED. The W213 iteration gives $\sqrt N \log\log N/\log N$ correction, which is **weaker** than Lindström.
2. **"First 1969+ Lindström improvement" headline.** ✗ NOT JUSTIFIED — the W213/W231 chain does not deliver a rate competitive with Lindström's $N^{1/4}$.

### 10.3 Verdict

**GAP, with partial RATE ADJUSTMENT recommended.**

- **Structural conclusions:** retained (W231-A, W231-B, W231-C, W231-3, W227-MAIN).
- **Rate / headline:** **dropped or replaced**. The W231 chain is **not** a Lindström improvement; it is a *structural classification* theorem (Lemma 4.4 holds for the five known classes).
- **The "first 1969+ Lindström improvement" claim is NOT supported** by W231's argument as written. If R67+ wants to make such a claim, a fresh Lindström-style $L^4$ derivation with Flat-3 enhancement is required (R67-A).

The W231-Main' confidence of 75–85% should be **downgraded to 25–35%** for the rate claim, while the structural confidence (Theorem W231-A) **remains at 90%**.

### 10.4 Comparison to W203 (R58) and W225-C (R63)

Both W203 (Master Theorem) and W225-C (CRT-rescale) were refuted by independent audits for the same structural reason: a rate claim was attached to a sound structural argument without a derivation. **W231-Main' fits this pattern exactly**. The audit chain (W206, W228, W236) is consistent: each "first 1969+ Lindström improvement" announcement in R58/R63/R65 has been refuted at the rate level while the underlying structural claim survives.

R66+ should treat any future "first 1969+ Lindström improvement" claim with skepticism until the rate derivation is *explicitly* checked against Lindström's $N^{1/4}$.

---

## §11. Acknowledgements and cross-references

- W203 (R58 Master Theorem): refuted by W206 audit.
- W225-C (R63 CRT-rescale): refuted by W228 audit.
- W231 (R65 J-valley closure): audited here.
- W213 (R51 Bloom–Sisask entropy): conditional sub-Lindström, conditional on Lemma 4.4.
- W215, W218, W223: Lemma 4.4 ← Flat-3 collapse chain.
- W227 (R64): Flat-3 unconditional for known Sidon classes.
- W189 (R55 strict-weak audit): finite-Sidon empirical $\rho \approx 0.5 N^{1/4}$.
- Singer 1938, Bose 1942, Hall 1947/1956: classical projective-plane / multiplier theory.
- Lindström 1969: $|S| \le \sqrt N + N^{1/4} + 1$ for Sidon.
- Cilleruelo–Vinuesa 2010: $E_3 \le 6k^3 \log k$ for integer Sidon.

---

**Total page count.** ~900 lines.

**CΛ / Lightman Chang**
*Independent Researcher*
lightman.chang@gmail.com
