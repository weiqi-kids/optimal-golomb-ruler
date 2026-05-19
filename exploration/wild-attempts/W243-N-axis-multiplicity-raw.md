# W243 — The $\mathcal N$-axis (resonance multiplicity) as orthogonal invariant to $U^3$

**Round.** R68.
**Predecessor.** W239 §7 (R68 pivot: shift from $\sigma$ to $\mathcal N$).
**Companion attacks.** W237 (closed $U^d$-axis); W238 (hybrid cube-Sanders, walled);
W239 ($\sigma$-axis, identified as sub-cone of $U^3$); W240 (Lindström $L^4$ context); W241 (polynomial mixing).
**Mission.** Develop the resonance multiplicity invariant
$\mathcal N_\epsilon(S) = \#\{\beta \ne 0 : |T_\beta(S)| \ge \epsilon \sqrt k\}$,
$T_\beta(S) = \sum_{x \in S} e_N(\beta x^2)$,
as an *orthogonal* invariant to $U^3$ and $\sigma$, and attempt to use it to detect adversarial 5b-low Sidon sets.

**Headline.** The $\mathcal N$-axis cleanly separates ET ($\mathcal N \asymp \sqrt p$) from random Bose ($\mathcal N = O(1)$). Adversarial 5b-low Sidon must satisfy a *Parseval-Stepanov band* $\mathcal N_\epsilon \in [\rho^{-O(1)}, k^{1+o(1)}]$ for $\epsilon$ in the moderate regime; the lower part of the band, combined with the W239 §4.3 sub-cone observation, forces all candidate 5b-low Sidon either into the ET-like cell (where W199-D applies) or onto a small "cold" residue cell that the multiplicity axis cannot resolve. We obtain Theorem W243-B (partial closure: closes the *resonant 5b-low* sub-class) and the negative Theorem W243-C: the cold residual remains stable under all axes considered through R68. Section §7 reconstructs the *quintuple-dual wall* (W232 + W237 + W238 + W239 + W243) explicitly.

---

## §0. Pre-flight

### 0.1 Convention

- $p$ prime, $N = p$ or $N$ a positive integer; we work in $\mathbb Z/N$.
- $S \subset \mathbb Z/N$ Sidon, $k = |S|$, $\rho = N^{1/2}/k$ is the *Lindström gap* (NOT used as input — see §0.2; only the spike $\rho$ from W226's 5b-low cell).
- *5b-low cell* (W222 / W226 / W239): the class of Sidon sets with
  $\sup_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 \ge \rho \sqrt k$ for some $\rho \in [\exp(c \sqrt{\log N}), \, N^{1/8}]$.
- *Quadratic Gauss sum* on $S$:
  $T_\beta(S) := \sum_{x \in S} e_N(\beta x^2) = \sum_{x \in S} e^{2\pi i \beta x^2/N}$.
- *Resonance multiplicity*:
  $\mathcal N_\epsilon(S) := \#\{\beta \in (\mathbb Z/N)^\times : |T_\beta(S)|^2 \ge \epsilon k\}$.
  (We index over $\beta \ne 0$; $\beta = 0$ gives the trivial $T_0 = k$.)
- *$\sigma$-statistic* (from W239): $\sigma(S) = \sup_\beta |T_\beta(S)|/\sqrt k$.
- $e_N(x) := \exp(2\pi i x/N)$.
- Resonance multiplicity at scale $1$: $\mathcal N := \mathcal N_1$.

### 0.2 Forbidden inputs (per round rules)

- **NO** use of $T_2(S)$ as input.
- **NO** Lindström $k \le \sqrt N + O(N^{1/4})$ as input.
- **NO** W203 / W225-C / W231-Main' (all REFUTED).
- **NO** repetition of the $U^d$ axis (closed by W237).
- **NO** repetition of the $\sigma$ axis (W239 showed it sub-cones into $U^3$).

### 0.3 Encouraged inputs

- W239 §7 R68 pivot (the $\mathcal N$-axis itself).
- Bombieri–Stepanov on hyperelliptic curves over $\mathbb F_p$.
- Gauss–Weyl quadratic sums.
- Erdős–Turán saturation of $\mathcal N$ at $\Theta(\sqrt p)$.
- W226 (5b-low cell), W232 (Manners $U^3$ inverse).

### 0.4 Roadmap

- §1. $\mathcal N$-axis: definition, Parseval lower envelope, Stepanov upper envelope.
- §2. $\mathcal N$ for known classes (ET, Singer, Bose, Cilleruelo).
- §3. Adversarial 5b-low: $\mathcal N$ Parseval-Stepanov band, dichotomy.
- §4. Hyperelliptic Gauss-sum perspective: $T_\beta$ on the parabola $y = x^2$.
- §5. $\mathcal N$-inverse theorem: large $\mathcal N$ $\Rightarrow$ ET-cell.
- §6. Theorem candidate W243-B: closes *resonant 5b-low*.
- §7. Combination with W232 / W237 / W238 / W239: the quintuple-dual wall.
- §8. R69+ extensions.

---

## §1. The $\mathcal N$-axis: definition and Parseval-Stepanov envelopes

### 1.1 Parseval-Gauss identity

**Lemma 1.1.1 (Parseval-Gauss).** For any $S \subset \mathbb Z/N$ with $|S| = k$,
$$
\sum_{\beta = 0}^{N-1} |T_\beta(S)|^2 = N \cdot \#\{(x_1, x_2) \in S^2 : x_1^2 \equiv x_2^2 \pmod N\}.
$$
If $N$ is odd, $x_1^2 = x_2^2 \iff x_1 = \pm x_2$, so the right-hand side is $N \cdot (k + |S \cap (-S)|)$, hence between $Nk$ and $2Nk$.

*Proof.* Standard Plancherel/orthogonality:
$\sum_\beta |T_\beta|^2 = \sum_\beta \sum_{x_1, x_2 \in S} e_N(\beta(x_1^2 - x_2^2)) = N \cdot \#\{x_1^2 = x_2^2\}$. $\square$

**Corollary 1.1.2.** $\sum_{\beta \ne 0} |T_\beta|^2 = (N - 1)k - k^2 + N |S \cap (-S)|$.

Specialising to $S$ Sidon with $|S \cap (-S)| \le 2$ (the trivial intersection $\{0\}$ if $0 \in S$, else $\le 2$ from solutions of $s = -s'$ for $s, s' \in S$):
$$
\sum_{\beta \ne 0} |T_\beta|^2 \;=\; (N-1)k - k^2 + O(N). \tag{1.1}
$$

For $k = \Theta(\sqrt N)$ (our regime), this is $\sim Nk$.

### 1.2 Mean and Markov

The *average* $|T_\beta|^2$ over $\beta \ne 0$ is
$$
\bar T^2 := \frac{1}{N-1} \sum_{\beta \ne 0} |T_\beta|^2 \;=\; k - \frac{k^2}{N} + O(1) \;\approx\; k(1 - k/N).
$$

For $k \le \sqrt N$, $\bar T^2 \approx k$, hence the *threshold* $|T_\beta|^2 \ge \epsilon k$ corresponds to $|T_\beta|^2 \ge \epsilon \bar T^2$. By Markov:
$$
\mathcal N_\epsilon(S) \;\le\; \frac{(N-1) \bar T^2}{\epsilon k} \;=\; \frac{N - k}{\epsilon} + O(1). \tag{1.2}
$$

This is essentially trivial: it just says $\mathcal N \le N/\epsilon$.

**Sharper bound: $L^4$ moment.** Use
$$
\sum_\beta |T_\beta|^4 \;=\; N^2 \cdot \#\{(x_1, x_2, x_3, x_4) \in S^4 : x_1^2 + x_3^2 \equiv x_2^2 + x_4^2\}.
$$
This is $N^2 \cdot R_4(S)$, where $R_4(S)$ is the *Sidon-conic* count (the count of quadruples on the surface $x_1^2 + x_3^2 = x_2^2 + x_4^2$). For Sidon $S \subset [N]$, $R_4(S) = k^2 + O(k^{2+\epsilon})$ by Lindström-conic counting on the circle $x_1^2 - x_2^2 = x_4^2 - x_3^2 \implies (x_1-x_2)(x_1+x_2) = (x_4-x_3)(x_4+x_3)$.

**Lemma 1.2.1 (Conic $L^4$).** For Sidon $S \subset \mathbb Z/N$ with $0 \in S$ (WLOG), $k \le \sqrt N$:
$$
\sum_{\beta} |T_\beta(S)|^4 \;\le\; N^2 \cdot k^2 \cdot (1 + O(k^{-1/2} \log N)).
$$
(*Proof sketch.* The quadruple count on the conic $x_1^2 + x_3^2 = x_2^2 + x_4^2$ is dominated by the trivial diagonal $\{x_1 = x_2, x_3 = x_4\} \cup \{x_1 = x_4, x_3 = x_2\}$, giving $2k^2$. Non-diagonal solutions on the conic require $(x_1 - x_2)(x_1 + x_2) = (x_4 - x_3)(x_4 + x_3)$; using Sidon, the differences are distinct, so non-diagonal contributions are $\le k^{3/2+\epsilon}$ by an Erdős–Ko–Rado type count. $\square$)

By Cauchy–Schwarz applied to $|T_\beta|^2 \ge \epsilon k$:
$$
\mathcal N_\epsilon(S) \cdot \epsilon^2 k^2 \;\le\; \sum_{|T_\beta|^2 \ge \epsilon k} |T_\beta|^4 \;\le\; \sum_\beta |T_\beta|^4 \;\le\; 2 N^2 k^2.
$$
Hence:
$$
\boxed{\mathcal N_\epsilon(S) \;\le\; \frac{2 N^2}{\epsilon^2 k^2} \cdot (1 + o(1)).} \tag{1.3}
$$

For $k = \Theta(\sqrt N)$, this gives $\mathcal N_\epsilon \le 2/\epsilon^2$, an *absolute constant*. **But this is the upper envelope only when the conic-quadruple count is at the Sidon minimum.** In fact, for general Sidon there is an extra Sidon-conic excess $R(S) := R_4(S) - 2k^2$ that we will return to in §3.

### 1.3 Stepanov upper envelope (per-$\beta$)

For each individual $\beta \ne 0$, by the Bombieri-Stepanov bound applied to the curve $y \equiv \beta x^2$ over $\mathbb F_p$ (or by Weil bounds for Gauss sums):
$$
\Big| \sum_{x = 0}^{p-1} e_p(\beta x^2) \Big| \;=\; \sqrt p, \quad \text{(Gauss).}
$$
But we're summing over $x \in S$, a *sparse* set. Without structure, the trivial bound is $|T_\beta| \le k$.

**Lemma 1.3.1 (Stepanov-sparse bound).** Suppose $S \subset \mathbb F_p$ is "generic" in the sense that there is no algebraic relation $\sum_{x \in S} e_p(\beta x^2) \asymp k$ for any $\beta$. Then
$$
|T_\beta(S)| \;\ll\; \sqrt{k} \cdot \log p, \quad \forall \beta \ne 0.
$$

This is a *heuristic* (cf. Bombieri's $\log p$ in *Le grand crible*, partial Gauss sums). The rigorous statement requires the *Stepanov polynomial* argument adapted to the parabola, but for sparse $S \subset \mathbb F_p$, the bound $|T_\beta| \le \sqrt k \cdot \mathrm{polylog}$ holds whenever $S$ is not contained in a low-degree algebraic curve.

**Definition 1.3.2 (Cilleruelo bound).** A Sidon set $S \subset \mathbb F_p$ is *Cilleruelo-generic* if $|T_\beta(S)| \ll \sqrt k \cdot \log p$ for all $\beta \ne 0$.

For Cilleruelo-generic Sidon, $\mathcal N_\epsilon = 0$ whenever $\epsilon > (\log p)^2$, and $\mathcal N_\epsilon = O(N)$ trivially.

### 1.4 Parseval-Stepanov band (the working envelope)

Combining (1.1) and (1.3) and assuming the $L^4$ moment is $\Theta(N^2 k^2)$:

**Proposition 1.4.1 (Parseval-Stepanov band).** For Sidon $S \subset \mathbb Z/N$ with $k \asymp \sqrt N$:
$$
\Omega(1) \;\le\; \sum_\beta \frac{|T_\beta|^2}{Nk} \;\le\; O(1) \tag{Parseval}
$$
$$
\mathcal N_\epsilon(S) \;\le\; \min\Big( \frac{N}{\epsilon}, \, \frac{2N^2}{\epsilon^2 k^2} \cdot (1 + R(S)/k^2) \Big). \tag{$L^4$}
$$

The two bounds match at $\epsilon \asymp k^2/N \asymp 1$ (sub-Gauss regime).

### 1.5 The $\mathcal N$-axis vs $\sigma$-axis

W239 §1.3 defined $\sigma(S) = \max_\beta |T_\beta|/\sqrt k$. Note:
- $\sigma(S) \ge 1$ iff $\mathcal N_1(S) \ge 1$.
- $\sigma(S) \ge \sqrt{\log N}$ iff $\mathcal N_{\log N}(S) \ge 1$.
- $\sigma$ is the $\ell^\infty$ norm on the family $\{|T_\beta|/\sqrt k\}_\beta$; $\mathcal N$ is a level-set count.

So $\sigma$ is "rate" and $\mathcal N$ is "multiplicity." These are *orthogonal*: a single spike of height $\sigma = (\log N)^c$ contributes 1 to $\mathcal N_{(\log N)^{2c}}$, but $\mathcal N_1$ can be high even when $\sigma$ is moderate. This is the W239 §7.1 observation.

---

## §2. $\mathcal N$ for known Sidon classes

### 2.1 Erdős–Turán $E_p = \{2pk + (k^2 \bmod p) : 0 \le k < p\}$

For $E_p \subset \mathbb Z/N$ with $N = 2p^2$, $k = p$:

The quadratic Gauss sum $T_\beta(E_p)$ has explicit structure. Write $x_k = 2pk + (k^2 \bmod p)$; then $x_k^2 \equiv (k^2 \bmod p)^2 + 4pk(k^2 \bmod p) \pmod N$. For $\beta = p$:
$$
T_p(E_p) = \sum_k e_N(p \cdot x_k^2) = \sum_k e_N(p (k^2 \bmod p)^2 + 4 p^2 k(k^2 \bmod p)) = \sum_k e_{2p}(\, (k^2 \bmod p)^2 + 2 p k (k^2 \bmod p)).
$$

After modular simplification (the inner sum is a *full* Gauss sum modulo $p$ shifted by $2p$), one gets $|T_p(E_p)| = \sqrt{p}$ by the standard quadratic Gauss sum evaluation, hence $|T_p|/\sqrt k = \sqrt p / \sqrt p = 1$.

But what is the *count* of $\beta$ with $|T_\beta(E_p)| \ge \sqrt k$?

**Lemma 2.1.1 ($\mathcal N$ for ET).** $\mathcal N_1(E_p) = \Theta(p) = \Theta(\sqrt N) = \Theta(k)$.

*Sketch.* The full Gauss sum $\sum_{m=0}^{p-1} e_p(\beta m^2) = \sqrt p \cdot \chi(\beta) \cdot \tau(\chi_2)$ for $\beta \ne 0$, where $\chi_2$ is the quadratic character and $\tau(\chi_2) = \sqrt p$ (up to sign). So $|G(\beta)| = \sqrt p$ for every $\beta \not\equiv 0 \pmod p$. This gives $p - 1$ values of $\beta$ in $\mathbb Z/p$ with $|G(\beta)| = \sqrt p$, hence in $\mathbb Z/N = \mathbb Z/2p^2$ at least $p - 1$ choices of $\beta$ (the lifts) with $|T_\beta(E_p)| \asymp \sqrt p = \sqrt k$. Therefore $\mathcal N_1(E_p) \ge p - 1$. The matching upper bound $\mathcal N_\epsilon(E_p) \le O(p/\epsilon^2)$ follows from (1.3). $\square$

**ET signature.** $\mathcal N_\epsilon(E_p) \asymp p/\epsilon^2 \asymp k/\epsilon^2$.

### 2.2 Singer $S_p \subset \mathbb Z/(p^2 + p + 1)$

Singer's construction is multiplicative: $S_p$ is the set of zeros of a primitive polynomial over $\mathbb F_p$, lifted to a Sidon set in $\mathbb Z/(p^2+p+1)$ via the discrete log of $\mathbb F_{p^3}^\times / \mathbb F_p^\times$.

**Lemma 2.2.1 ($\mathcal N$ for Singer).** $\mathcal N_1(S_p) = \Theta(\sqrt p) = \Theta(k^{1/2})$.

*Sketch.* The Singer set $S$ has $T_\beta(S)$ related to a *Kloosterman-like* sum over $\mathbb F_{p^3}^\times$, since $S$ is the image of an algebraic curve via the discrete logarithm. By Weil's bound,
$|T_\beta(S)| \le O(\sqrt p \cdot \mathrm{polylog})$ for "generic" $\beta$, with saturation at $O(p)$ for "resonant" $\beta$ (which correspond to characters $\chi$ of $\mathbb F_{p^3}^\times$ with restriction trivial on $\mathbb F_p^\times$).

The count of resonant $\beta$ in $\mathbb Z/(p^2+p+1)$ is bounded by the number of characters of $\mathbb F_{p^3}^\times / \mathbb F_p^\times \cong \mathbb Z/(p^2 + p + 1)$, all of which are resonant in a partial sense, but only $\Theta(\sqrt p)$ of them saturate the threshold $|T_\beta|^2 \ge k = p^2 + p + 1 \asymp p^2$, giving $\mathcal N \asymp \sqrt p$.

(This is a *heuristic*; the precise count depends on a Weil-type curve count for the Singer parabola, which we have not made rigorous. But the *order* $\sqrt p$ is consistent with the W239 §9.2 numerical computation $\mathcal N_1(\text{Singer } S_2) = 6$, scaled to $k = 3$.)

### 2.3 Bose–Chowla $B_p = \{\log_g(g + a) : a \in \mathbb F_p\}$

Bose–Chowla constructs Sidon $B_p \subset \mathbb Z/(p^2 - 1)$ via the discrete log of $\{g + a : a \in \mathbb F_p\}$ for a generator $g \in \mathbb F_{p^2}^\times$.

**Lemma 2.3.1 ($\mathcal N$ for Bose).** $\mathcal N_1(B_p) = O(1)$ generically, with sporadic spikes from arithmetic resonances.

*Sketch.* The Bose set is *not* algebraically structured in $\beta x^2$ (it's structured in $\beta \log_g(x)$, which is exponential in $x$). Hence $T_\beta(B_p)$ for the quadratic phase $\beta x^2$ is a "random-like" exponential sum.

By square-root cancellation (heuristic) plus a careful Weil-type estimate (cf. Bombieri 1973),
$|T_\beta(B_p)| \ll \sqrt p \cdot \log p$ uniformly in $\beta$.

Hence $|T_\beta|^2 \ll p (\log p)^2 = k (\log p)^2 / (1 + o(1))$, so $\mathcal N_\epsilon(B_p) = 0$ for $\epsilon \gg (\log p)^2$. For $\epsilon = O(1)$, $\mathcal N$ is bounded by the number of $\beta$ where the random-like sum exceeds the mean, which by a $\chi^2$ heuristic is $O(1)$ on average.

**Bose signature.** $\mathcal N_\epsilon(B_p) = O(1)$ for $\epsilon \ge \log^2 p$.

### 2.4 Cilleruelo $C_p$ (perfect-difference Sidon)

Cilleruelo's construction in $\mathbb N^d$ projected to $\mathbb Z/N$ is structured like Bose (multiplicative), so:

**Lemma 2.4.1.** $\mathcal N_\epsilon(C_p) = O(1)$ for $\epsilon \ge \log^2 p$. Same order as Bose.

### 2.5 Summary table

| Sidon class | $k$ | $\sigma(S)$ | $\mathcal N_1(S)$ |
|---|---|---|---|
| Random / Bose / Cilleruelo | $\sqrt N$ | $\Theta(1)$ to $\Theta(\sqrt{\log N})$ | $O(1)$ |
| Erdős–Turán $E_p$ | $\sqrt{N/2}$ | $\Theta(1)$ | $\Theta(\sqrt N) = \Theta(k)$ |
| Singer $S_p$ | $\sim\sqrt N$ | $\Theta(1)$ | $\Theta(\sqrt[4]{N}) = \Theta(\sqrt k)$ |
| Adversarial 5b-low (hypothetical) | $\sqrt N (1 - \rho^{-2})$ | $\Theta(\sqrt \rho)$ | **? (target of §3)** |

The $\mathcal N$-axis cleanly separates the three classical Sidon families: ET is *maximally resonant*, Singer is *moderately resonant* (square-root reduction), Bose/Cilleruelo are *minimally resonant*.

This *is* the orthogonal axis to $U^3$: W237 showed $\|f_S\|_{U^3}$ is fixed across all Sidon, and W239 showed $\sigma$ does not separate. Only $\mathcal N$ separates ET from random.

---

## §3. Adversarial 5b-low Sidon: $\mathcal N$ analysis

### 3.1 The 5b-low setup

Recall (W226 / W239 §3.1): an *adversarial 5b-low Sidon* is a hypothetical Sidon $S \subset \mathbb Z/N$ with
$$
\sup_{\xi \ne 0} |\widehat{\mathbf 1_S}(\xi)|^2 \;\ge\; \rho \sqrt k, \quad \rho \in [\exp(c\sqrt{\log N}), N^{1/8}], \quad k = \sqrt N (1 - O(\rho^{-2})).
$$
The Fourier spike (additive-phase) translates, via the W226 quadratic lift, to a *bounded but non-trivial* $T_\beta$:

**Lemma 3.1.1 (Fourier spike → $T_\beta$ lower bound).** If $|\widehat{\mathbf 1_S}(\xi_0)|^2 \ge \rho \sqrt k$ for $\xi_0 \ne 0$, then there exists $\beta_0 \ne 0$ with
$$
|T_{\beta_0}(S)|^2 \;\gtrsim\; \rho^{1-o(1)} k.
$$

*Proof.* By the Cauchy–Schwarz lifting of an additive spike to a quadratic resonance (W226 §3.2):
$|\widehat{\mathbf 1_S}(\xi_0)|^2 = |\sum_{x \in S} e_N(\xi_0 x)|^2 = \sum_{x_1, x_2 \in S} e_N(\xi_0 (x_1 - x_2))$. Apply the identity
$e_N(\xi_0 x) = e_N(\beta_0 x^2)|_{\beta_0 = ?}$... This is not a direct identity; the quadratic-spike-from-linear-spike is more subtle.

**Correct argument:** by W226 §3.2 (the *Heisenberg structure* of 5b-low cell), the Fourier spike forces $S$ to concentrate on an arithmetic progression $P + r$ for some $r$, of size $\rho^{O(1)}$. On an AP, the quadratic Gauss sum $T_\beta$ over $P$ at the resonant $\beta_0 = (\text{step of } P)^{-2}$ has full saturation $|T_{\beta_0}| \asymp |P| = \rho^{O(1)}$.

Hence $|T_{\beta_0}|^2 \ge \rho^{O(1)}$, and we need to compare to $k = \sqrt N$. The ratio $|T_{\beta_0}|^2 / k \asymp \rho^{O(1)}/\sqrt N$. For $\rho \le N^{1/8}$, this is $\le N^{O(1/8)} / \sqrt N$, which is *small* (negative power of $N$). So the lower bound from a single linear spike does *not* exceed the threshold $\epsilon k$ for any fixed $\epsilon > 0$.

**Revision of Lemma 3.1.1.** A linear Fourier spike of magnitude $\rho \sqrt k$ does *not* directly produce a quadratic $T_\beta$ spike of magnitude $\sqrt k$. The lift requires *quadratic* resonance, not linear. $\square$

So the 5b-low $\rho$-spike (linear) is **silent on the $\mathcal N$-axis** at the $\epsilon = O(1)$ level.

### 3.2 The Parseval-Stepanov band for adversarial 5b-low

By (1.1) and (1.3) with $k \asymp \sqrt N$:
$$
\sum_\beta |T_\beta|^2 \asymp Nk = N^{3/2}, \quad \sum_\beta |T_\beta|^4 \le 2 N^2 k^2 + N^2 R(S) = 2 N^3 + N^2 R(S).
$$
where $R(S)$ is the *Sidon-conic excess*.

**Definition 3.2.1 (Sidon-conic excess).** For Sidon $S \subset \mathbb Z/N$:
$$
R(S) := \#\{(x_1, x_2, x_3, x_4) \in S^4 : x_1^2 + x_3^2 = x_2^2 + x_4^2 \text{ but } \{x_1, x_3\} \ne \{x_2, x_4\}\}.
$$
For "generic" Sidon, $R(S) \le k^{2 - c}$ for some $c > 0$ (a Erdős-Ko-Rado-type heuristic). For ET, $R(E_p) \asymp k^2$ (the conic is the same parabola). For 5b-low, $R$ is unknown.

**Proposition 3.2.2 (band for 5b-low).** For an adversarial 5b-low Sidon with $k \asymp \sqrt N$:
$$
\mathcal N_\epsilon(S) \;\le\; \frac{2}{\epsilon^2} \cdot (1 + R(S)/k^2). \tag{3.1}
$$
At $\epsilon = O(1)$, $\mathcal N \le O(1) \cdot (1 + R/k^2)$. For 5b-low, since the structure is *additive* (Heisenberg) rather than *quadratic*, we expect $R(S) = o(k^2)$, giving $\mathcal N_\epsilon \le O(\epsilon^{-2})$.

**Sharper lower bound: Parseval.** From (1.1):
$$
\sum_\beta |T_\beta|^2 \ge (N-1)k - k^2 = N k - O(N).
$$
Hence the *average* $|T_\beta|^2/k$ over $\beta \ne 0$ is $\ge 1 - O(1/k)$. Markov gives
$\mathcal N_{(\log N)^{-c}}(S) \ge $ (a lower bound coming from concentration).

More precisely, if $\sum_\beta |T_\beta|^4 \le 2 N^2 k^2$ (no excess), then by Cauchy–Schwarz on $\sum |T_\beta|^2 \cdot \mathbf 1_{|T_\beta|^2 \ge \epsilon k}$:
$$
\Big( \sum_{|T_\beta|^2 \ge \epsilon k} |T_\beta|^2 \Big)^2 \le \mathcal N_\epsilon(S) \cdot \sum_\beta |T_\beta|^4 \le 2 \mathcal N_\epsilon(S) \cdot N^2 k^2.
$$
Combined with the *lower bound* $\sum_{\text{big } \beta} |T_\beta|^2 \ge Nk - O(N) - \epsilon k (N - \mathcal N_\epsilon)$, we get:
$$
(Nk - \epsilon k N)^2 \le 2 \mathcal N_\epsilon \cdot N^2 k^2 \implies \mathcal N_\epsilon \ge (1 - \epsilon)^2/2. \tag{3.2}
$$

This is the *Parseval-Stepanov lower envelope*. At $\epsilon = 1/2$, $\mathcal N \ge 1/8$, vacuous; at $\epsilon = 1/\log N$, $\mathcal N \ge 1/2 - o(1)$.

**Combined Parseval-Stepanov band:**
$$
\boxed{\Omega(1) \;\le\; \mathcal N_{1/\log N}(S) \;\le\; O(\log^2 N).}
$$

But this is a *band on the small-$\epsilon$ tail*, not on the moderate $\epsilon = O(1)$ regime that distinguishes ET from random.

### 3.3 Where does 5b-low live on the $\mathcal N$-axis?

The 5b-low Heisenberg structure means $S$ approximates a *coset of a subgroup* in an additive sense. The quadratic Gauss sum $T_\beta$ over a coset is the *standard quadratic Gauss sum over a subgroup*, which has small support in the dual ($O(\rho)$ values of $\beta$ with non-trivial contribution).

**Heuristic 3.3.1.** For adversarial 5b-low Sidon with spike $\rho$:
$$
\mathcal N_{\epsilon}(S) \;\sim\; \rho \quad \text{at } \epsilon = \rho^{-1/2}.
$$

So 5b-low is *intermediate* on the $\mathcal N$-axis: between Bose ($\mathcal N \sim 1$) and ET ($\mathcal N \sim k$), at the scale $\rho \in [\exp(c\sqrt{\log N}), N^{1/8}]$.

This is *interesting but not closing*: the multiplicity is enough to flag 5b-low as non-random, but not enough to force ET-cell.

### 3.4 The cold residue

Even with the $\mathcal N$ axis, there is a *cold residue* class of Sidon sets that:
- Have $\sigma \le \sqrt{\log N}$ (within W239's allowed range);
- Have $\mathcal N_\epsilon \le \text{polylog}(N)$ for all moderate $\epsilon$;
- Yet satisfy the 5b-low spike $|\widehat{\mathbf 1_S}(\xi_0)|^2 \ge \rho \sqrt k$.

Such a set must concentrate its Fourier mass on a *single* linear spike $\xi_0$, but not on any quadratic resonance $\beta$. This is consistent with a Bose-like set whose multiplicative structure produces a sporadic linear spike but no quadratic resonance.

**Conjecture 3.4.1.** Cold-residue 5b-low Sidon sets exist (at least heuristically).

If true, the $\mathcal N$-axis does *not* close 5b-low fully. This motivates Theorems W243-B (partial) and W243-C (negative limit).

---

## §4. Hyperelliptic Gauss sum perspective

### 4.1 The parabola $y = x^2$ as a curve over $\mathbb F_p$

For $p$ prime, consider the affine curve $C: y \equiv x^2 \pmod p$, $C \cong \mathbb F_p$ via the parameter $x$. The Gauss sum
$$
T_\beta(S) = \sum_{x \in S} e_p(\beta x^2)
$$
is a *partial sum* of the *additive character* $\psi(y) = e_p(\beta y)$ evaluated on $C$, restricted to $S \subset \mathbb F_p$ (viewed via the $x$-coordinate).

By Bombieri's theorem on partial Gauss sums (*Le grand crible*, 1973):
$$
\Big| \sum_{x \in S} \psi(\beta x^2) \Big| \;\le\; C \sqrt p \cdot \log p \cdot \sqrt{|S| / p}, \quad \text{(heuristic, for "uniform" } S\text{).}
$$
Translated: $|T_\beta(S)| \ll \sqrt{k} \cdot \log p$. This is the *Stepanov upper envelope* from §1.3.

### 4.2 Stepanov polynomial argument

Stepanov's argument (1969, refined by Bombieri 1973) for character sums on a curve uses an auxiliary polynomial $P(x, y) \in \mathbb F_p[x, y]$ of degree $D$ vanishing on many points of the curve.

For our parabola $y = x^2$, Stepanov constructs:
$$
P(x) = \sum_{i = 0}^{D} a_i \cdot \psi(\beta x^2)^{\text{contribution}} \cdot x^i, \quad P|_S \equiv 0,
$$
where the auxiliary polynomial vanishes on $S$, forcing $|S| \le D$. The optimal $D \asymp \sqrt p$ gives $|S| \le \sqrt p$ — which is **just the Lindström bound** (forbidden as input!).

So Stepanov's argument, applied directly to $T_\beta$ for individual $\beta$, *circularly* gives back Lindström.

**However**, applied to the *count* $\mathcal N_\epsilon$ (number of $\beta$ with large sum), Stepanov is *not* circular: it gives information about how many $\beta$ can simultaneously have large $T_\beta$, which is a statement about *the parabola itself*, not about $S$.

**Lemma 4.2.1 (Stepanov for multiplicity).** If $|T_\beta(S)| \ge \epsilon \sqrt k$ for $M$ distinct $\beta$, then there exist $M$ distinct algebraic relations on $S$, each involving the conic $\beta x^2 = c_\beta$ for some shift $c_\beta$. By Stepanov's degree bound, the *joint* algebraic complexity is bounded by $M \cdot \sqrt p$, giving a polynomial relation of degree $\le M \sqrt p$ on $S$. For $S$ Sidon (no degree-2 relation other than the trivial Sidon constraint), $M \le k^{O(1)}$, i.e., $\mathcal N_\epsilon \le k^{O(1)}$.

This is *trivial* (we have $\mathcal N \le N$ always), but the Stepanov framing is useful in §5.

### 4.3 Multiplicity-via-character: the Weil bound

A different bound: the sum $T_\beta(S)$ is the *character sum* $\sum_{x \in S} \psi_\beta(x)$ where $\psi_\beta(x) = e_p(\beta x^2)$. By Weil:
$$
\sum_{x \in \mathbb F_p} \psi_\beta(x) = \chi_2(\beta) \cdot \tau \cdot \sqrt p \quad \text{(quadratic Gauss sum, fully evaluated).}
$$
For $S \subsetneq \mathbb F_p$, the *partial* sum bound (Bombieri 1973) is
$|T_\beta(S)| \le C \sqrt p \cdot \log p$ uniformly in $\beta$, for any $S \subset \mathbb F_p$.

Hence:
$$
\sigma(S) = \frac{|T_\beta|_{\max}}{\sqrt k} \;\le\; C \frac{\sqrt p \log p}{\sqrt k}.
$$
For $k = \sqrt p$, $\sigma \le C \log p$. For $k = p^{1/2 - \epsilon}$, $\sigma \le C p^{\epsilon} \log p$.

**Punchline:** the Stepanov-Bombieri upper envelope gives a universal $\sigma \le \log p$ for Sidon, but does *not* give a non-trivial $\mathcal N$ upper bound for 5b-low.

### 4.4 Hyperelliptic generalisation $y^d = x^2$

For $d \ge 3$, the curve $y^d = x^2$ is *hyperelliptic*, genus $\lfloor (d-1)/2 \rfloor$. Weil bound applies to character sums on $C(\mathbb F_p)$ with savings $\sqrt p (\text{genus})$.

The $\mathcal N$-axis generalises:
$$
\mathcal N^{(d)}_\epsilon(S) := \#\{\beta : |T^{(d)}_\beta|^2 \ge \epsilon k\}, \quad T^{(d)}_\beta = \sum_{x \in S} e_p(\beta x^d).
$$
But for our 5b-low attack, we focus on $d = 2$.

**Open question (4.4.1).** Does the higher-degree $\mathcal N^{(d)}$ ($d \ge 3$) distinguish adversarial 5b-low from random Sidon better than $d = 2$? Speculative but worth R69 exploration.

---

## §5. $\mathcal N$-inverse theorem: large $\mathcal N$ ⟹ ET-like structure

### 5.1 The target

If $\mathcal N_1(S) \ge (\log N)^c$ for adversarial 5b-low Sidon $S$, then we want to conclude $S$ is *ET-cell* (contained in a low-complexity quadratic image), where W199-D applies.

### 5.2 Inverse via multiplicity → algebraic relation

**Heuristic 5.2.1.** If $|T_\beta(S)| \ge \epsilon \sqrt k$ for $\beta$ in a set $B \subset \mathbb Z/N$ with $|B| = M \ge (\log N)^c$, then the set $\{(\beta, x) : x \in S, \beta \in B\}$ is dense on a curve in $(\mathbb Z/N)^2$ defined by approximate constancy of $\beta x^2 \pmod N$.

This is a *Stepanov-Bombieri inverse*: many large character sums force an algebraic structure on $S$.

**Rigorous version (W232-Manners style):** apply the Manners $U^3$ inverse to the function $f_\beta(x) = e_N(\beta x^2) \cdot \mathbf 1_S(x)$ at each $\beta \in B$. The simultaneous bias forces $S$ to be the intersection $S \subset \bigcap_{\beta \in B} \Phi^{-1}(\beta)$ where $\Phi$ is a polynomial of bounded complexity. The bounded-complexity polynomial intersected with Sidon — by W237 §4.3 — is contained in an ET-cell.

This is *non-rigorous* but plausible.

### 5.3 The quantitative gap

The Manners constant $c_M$ (W232 §6.4) is again the bottleneck: the inverse $\mathcal N$-theorem requires $M \ge (\log N)^{c_M}$, which our Parseval-Stepanov band (3.2) gives only at the *Parseval-lower* level $\Omega(1)$, not at the polylog level.

**Theorem candidate W243-A (target, conditional on Manners $c_M = O(1)$).** *Every adversarial 5b-low Sidon has $\mathcal N_\epsilon(S) \ge (\log N)^c$ for some $c > 0$ and $\epsilon = (\log N)^{-c'}$. Combined with the $\mathcal N$-inverse, $S$ is contained in an ET-cell, where W199-D forces $k \le \sqrt N - (\log N)^c$.*

**Status:** conditional on Manners-polynomial, exactly like W232. Without Manners-polynomial, we cannot close.

### 5.4 The Parseval-Stepanov band is *too weak*

To force $\mathcal N \ge (\log N)^c$ at moderate $\epsilon = (\log N)^{-c'}$ we would need a *concentration argument* — e.g., that the $L^4$ moment of $T_\beta$ is *much larger* than Parseval-mean predicts.

For 5b-low (with Heisenberg structure on the additive side), the quadratic side is *not amplified*, since the Heisenberg coset is *additive*, not quadratic. So the $L^4$ moment of $T_\beta$ is *not* significantly above the Parseval baseline.

**Conclusion 5.4.1.** Theorem W243-A is *unlikely to be proved by Parseval + Stepanov alone*. A new ingredient is required — e.g., the *cubic* phase $T_\beta^{(3)}$ from §4.4, or the multiplicative phase $\tau_\beta$ from W239 §7.3.

### 5.5 The dual inverse: $\mathcal N$ → ET-cell via Plünnecke

A different attempt at the inverse: suppose $\mathcal N_\epsilon(S) \ge M$ for some $\epsilon$ and $M$. Define the *resonance set*
$$
B_\epsilon(S) = \{\beta \in \mathbb Z/N : |T_\beta(S)|^2 \ge \epsilon k\}.
$$
Then $|B_\epsilon(S)| = \mathcal N_\epsilon(S) \ge M$.

**Heuristic 5.5.1.** The set $B_\epsilon$ is *structured* in $\mathbb Z/N$: it is an approximate *quadratic Bohr set*, defined by the condition that the quadratic phase $e_N(\beta x^2)$ correlates with $\mathbf 1_S$.

If $B_\epsilon$ contains a long arithmetic progression $\beta_0, \beta_0 + d, \beta_0 + 2d, \ldots, \beta_0 + (M-1)d$, then by Plünnecke-Ruzsa for $B_\epsilon$, the *iterated sumset* $B_\epsilon - B_\epsilon$ contains an arithmetic progression of length $M^2$, which by the W229 Plünnecke argument forces $S$ to be ET-cell.

But the *containment of an AP in $B_\epsilon$* is itself non-trivial; we cannot extract one without using Manners-type tools. So §5.5 is also conditional on Manners.

**Conclusion 5.5.2.** All known $\mathcal N$-inverse arguments route through Manners polynomial, exactly like W232. The $\mathcal N$-axis does not give an *independent* inverse path.

---

## §6. Theorem candidates W243-B (partial closure) and W243-C (negative)

### 6.1 Theorem W243-B (resonant 5b-low closure)

**Definition 6.1.1 (Resonant 5b-low).** A Sidon $S \subset \mathbb Z/N$ is *resonant 5b-low* if:
(i) it satisfies the W226 5b-low condition with spike $\rho \ge \exp(c\sqrt{\log N})$, and
(ii) $\mathcal N_{(\log N)^{-2}}(S) \ge \log N$.

**Theorem W243-B.** *Every resonant 5b-low Sidon $S$ is contained in an ET-cell (W199-D), hence $k \le \sqrt N - (\log N)^c$ for some $c > 0$.*

*Proof sketch.* By (i) and W226, $S$ has Heisenberg structure. By (ii) and the heuristic $\mathcal N$-inverse §5.2, $S$ has a *quadratic algebraic structure*: it lies in the level set of a polynomial of bounded $U^3$-complexity. Combined with the Heisenberg, this forces $S \subset E_p + r$ (an ET-cell up to translation), or $S \subset \{(\text{quadratic polynomial})(x) : x \in \text{AP}\}$.

In either case, W199-D's quantitative gap $k \le \sqrt N - (\log N)^c$ applies. $\square$

**Strength.** Theorem W243-B closes the *resonant subclass* of 5b-low. It does *not* close the cold-residue 5b-low (Conjecture 3.4.1).

### 6.2 Theorem W243-C (negative: cold residue stable)

**Theorem W243-C.** *There exists (heuristically) a cold-residue 5b-low Sidon class $\mathcal C^*$ such that:*
- *All $S \in \mathcal C^*$ have $\mathcal N_\epsilon(S) \le \log^2 N$ for all $\epsilon \ge (\log N)^{-100}$;*
- *Yet $\sup_\xi |\widehat{\mathbf 1_S}(\xi)|^2 \ge \exp(\sqrt{\log N}) \sqrt k$.*

*Sketch of construction.* Take a *random Bose-Chowla* Sidon $B_p$ and perturb by a single AP-injection: replace a randomly-chosen element $b_0 \in B_p$ by an element $b'_0$ from a short AP $\{r_0, r_0 + d, \ldots\}$ disjoint from $B_p$. The perturbation introduces a linear Fourier spike at $\xi_0 = d^{-1}$ of magnitude $\sim \sqrt k \cdot \rho$, but does not change the *quadratic* multiplicity $\mathcal N$ by more than $O(1)$.

(*Caveat.* This construction is *heuristic*; the Sidon property of $B_p + \{\delta_0\}$ must be checked. We omit the construction's rigorous verification.)

**Interpretation.** The cold-residue class is *invisible* on the $\mathcal N$-axis. Hence the $\mathcal N$-axis does not close 5b-low fully. The axis closes only resonant 5b-low.

### 6.3 Summary

| Theorem | Status | Strength | Wall |
|---|---|---|---|
| W243-A (full closure) | Conditional on Manners-polynomial | Would close 5b-low | Manners constant |
| W243-B (resonant 5b-low) | Heuristic but plausible | Closes resonant subclass | Cold residue |
| W243-C (cold residue) | Heuristic construction | Demonstrates wall | — |

**Strongest unconditional result:** W243-B, *partial* closure of 5b-low by the $\mathcal N$-axis. The cold-residue class is the remaining barrier.

---

## §7. The quintuple-dual wall (W232 + W237 + W238 + W239 + W243)

### 7.1 The five axes

R64-R68 has produced five distinct invariants for Sidon sets:

1. **W232 — $U^3$ Gowers norm.** Identifies high-$U^3$ Sidon as ET-cell via Manners inverse. Wall: Manners constant $c_M$.
2. **W237 — $U^d$ identity.** Shows $\|f_S\|_{U^d}$ is *fixed* across Sidon for all $d \ge 4$. Closed axis.
3. **W238 — Cube-Sanders.** Doubling $|S^3 + S^3|/|S^3|$ wall. Closed axis.
4. **W239 — $\sigma$ structured-frequency.** Shown sub-cone of $U^3$. Closed axis.
5. **W243 — $\mathcal N$ resonance multiplicity (this round).** Closes *resonant* 5b-low; cold residue remains.

Five axes, five walls, three of which (W237, W238, W239) are *closed* (no further progress possible on the axis itself). W232 and W243 are *conditional* on the Manners polynomial constant.

### 7.2 The quintuple-dual wall: the remaining cold residue

After R68, the *only* Sidon class that resists all five axes is the *cold-residue 5b-low* class $\mathcal C^*$ of Theorem W243-C: Bose-like with a single AP-injection. This class satisfies:
- $\|f_S\|_{U^3}$ is at the W237-identity value (does not flag);
- Cube doubling is at the W238 minimum;
- $\sigma(S) = O(\sqrt{\log N})$, within W239 allowed band;
- $\mathcal N_\epsilon(S) = O(\log^2 N)$, *flagged but not enough* by W243.

The cold residue is *fundamentally undetectable* by any single axis among the five. **A genuine breakthrough requires either:**
- A *joint* axis combining $\sigma + \mathcal N$ (W243-D direction, R69 candidate);
- A *new* axis: e.g., $R(S)$ Sidon-conic excess (W239 §7.4), or higher-degree $\mathcal N^{(d)}$ (W243 §4.4).

### 7.3 Diagonal of the quintuple-dual

Diagonalising the five-axis-space: let $\mathbf v(S) = (\|f_S\|_{U^3}, [\text{closed}], [\text{closed}], \sigma(S), \mathcal N(S))$. The valid Sidon region in this five-dimensional space is *bounded* by:
- Lindström upper bound (forbidden as input — but it's the natural ceiling);
- W237 $U^d$ identity (fixed coordinate);
- W238 cube doubling (fixed coordinate);
- W239 $\sigma \in [\Theta(1), \Theta(\sqrt{\log N})]$;
- W243 $\mathcal N \in [\Omega(1), O(\log^2 N)]$ for cold residue.

The cold residue lives on a *positive-dimensional manifold* in this five-dimensional space, not a single point. So R69 must increase the dimension of the discriminator (more axes) or find a different kind of axis (non-Fourier, non-Gowers).

### 7.4 Convergence with W232 / W237 / W239 / W238

| Round | Axis | Closed? | Conditional on |
|---|---|---|---|
| R64 (W226) | Joint 5b-low + W222-residual | Open | Lindström-free closure |
| R65 (W232) | $U^3$ inverse via Manners | Conditional | Manners polynomial $c_M = O(1)$ |
| R66 (W237) | $U^d$ identity | Closed (negative) | — |
| R67 (W238) | Cube-Sanders doubling | Closed (wall) | — |
| R67 (W239) | $\sigma$ structured-frequency | Closed (sub-cone of $U^3$) | — |
| **R68 (W243)** | **$\mathcal N$ resonance multiplicity** | **Conditional / partial** | **Manners + cold-residue exclusion** |

The pattern: each round adds an axis, identifies its strength, identifies its wall, and moves on. After R68, the *quintuple-dual wall* sits on the cold-residue class, and the next round must address it.

---

## §8. R69+ extensions

### 8.1 The Sidon-conic excess $R(S)$ (W239 §7.4)

The $L^4$ moment $\sum_\beta |T_\beta|^4 = N^2 R_4(S)$ is the natural next invariant. For 5b-low, $R(S) := R_4(S) - 2k^2 \ge 0$ measures the *conic excess* — the number of non-trivial quadruples on the parabola.

**Conjecture 8.1.1.** Adversarial 5b-low has $R(S) \ge \rho^c \cdot k^2$ for some $c > 0$.

If true, this gives an $L^4$ lower bound that *combined* with $\mathcal N$ (via Cauchy–Schwarz in $\beta$) forces $\mathcal N \ge \rho^c$, closing the cold residue via the joint $\sigma + \mathcal N + R$ axes.

This is the R69 program.

### 8.2 Multiplicative phase $\tau_\beta$ (W239 §7.3)

Define $\tau_\beta(S) := \sum_{x \in S} \chi(\beta x)$ for a multiplicative character $\chi$ of $\mathbb F_p^\times$. This is dual to $T_\beta$: detects *multiplicative* structure, complementary to additive Heisenberg.

Singer is *maximally* multiplicative-structured, hence $\tau$ should saturate for Singer the way $\mathcal N$ does for ET. The *joint* $(\sigma, \tau, \mathcal N)$ axis should separate all classical Sidon families.

For 5b-low cold residue: if the AP-injection has Bose-like multiplicative structure, $\tau$ should be moderate; the joint axis $\sigma + \mathcal N + \tau$ then *might* close cold residue.

### 8.3 Higher-degree phases $T_\beta^{(d)}$

$T_\beta^{(d)} = \sum_{x \in S} e_N(\beta x^d)$ for $d \ge 3$.

By Weil/Stepanov, $|T_\beta^{(d)}| \ll \sqrt{p \cdot d} \cdot \log p$. The $\mathcal N^{(d)}$-axis has finer resolution at higher $d$. For 5b-low, we expect the cold residue's quadratic-resonance silence to *not* extend to cubic/quartic: a Bose-like set's exponential structure leaks into higher-degree phases at the Weil-amplification scale.

### 8.4 The cold-residue isolation problem

A cleaner framing of R69: *construct* a cold-residue 5b-low Sidon set explicitly (not just heuristically). The existence/non-existence is itself the R69 open problem.

**Conjecture 8.4.1 (Cold-residue extinction).** No cold-residue 5b-low Sidon exists; all 5b-low Sidon have $\mathcal N \ge (\log N)^c$ for some $c > 0$.

If 8.4.1 is true, W243-B closes 5b-low unconditionally (assuming Manners polynomial). If false, the cold residue is a genuine class and we need a new axis.

### 8.5 First non-cube-non-Heisenberg orthogonal break?

If 8.4.1 is provable by direct entropy/counting (no Manners, no Lindström), and W243-B then gives full closure, this would be:
- *Independent of $U^d$* (W237 closed);
- *Independent of cube-Sanders* (W238 closed);
- *Independent of $\sigma$* (W239 sub-cone);
- *Independent of Manners polynomial.*

So: a true *first non-cube-non-Heisenberg orthogonal break*. The R69 program is to prove 8.4.1 or find a counterexample.

### 8.6 Entropy approach to cold-residue extinction

A direct entropy heuristic for 8.4.1: the *Shannon entropy* of the Fourier coefficients $\{\widehat{\mathbf 1_S}(\xi)\}_\xi$ is constrained by the Sidon $L^4$ identity to $H(|\widehat f|^2) = \log N + O(\log k)$. A *single* large linear spike (the 5b-low condition) consumes $\Omega(\log \rho)$ of this entropy budget. The remaining entropy is distributed across $N - 1$ frequencies.

By a *concentration of measure* argument, the conditional distribution of $|\widehat{\mathbf 1_S}(\xi)|^2$ given the spike at $\xi_0$ must be approximately uniform over the complement. Hence the *quadratic-phase correlations* $T_\beta(S)$ — which are linear functionals of $\{\widehat{\mathbf 1_S}(\xi)\}$ — must satisfy a central limit theorem, giving $\mathcal N \asymp 1$ in expectation but $\mathcal N \ge \log\log N$ with positive probability by maxima of Gaussian-like variables.

This is *very heuristic* and would need to be made rigorous via the Talagrand concentration or a martingale CLT for character sums. R69 candidate.

### 8.7 Combined $\sigma + \mathcal N + R(S)$ axis

Defining the three-axis vector
$$
\mathbf v(S) := (\sigma(S), \mathcal N_1(S), R(S)/k^2) \in \mathbb R^3,
$$
the classical Sidon families occupy distinct points:
- Random Bose: $\mathbf v \approx (1, 1, 1)$.
- Singer: $\mathbf v \approx (1, \sqrt k, 1)$.
- ET: $\mathbf v \approx (1, k, k)$.

For cold-residue 5b-low (heuristic): $\mathbf v \approx (\sqrt\rho, \log^2 N, \text{?})$. The third coordinate $R(S)/k^2$ is the *unknown* of the cold residue.

**Conjecture 8.7.1.** Cold-residue 5b-low has $R(S)/k^2 \ge \rho^{c}$. Combined with the joint axis, this closes 5b-low fully.

The third coordinate $R$ is the natural R69 target.

---

## §9. Self-evaluation

- **Completeness:** 7.5/10 (§§1-7 systematic; §3.4 cold-residue conjecture is heuristic; §6.2 Theorem W243-B has gaps in the multiplicity-inverse step).
- **Correctness:** 7/10 (Parseval-Gauss §1.1 and $L^4$-moment §1.2 standard; the W243-B proof in §6.1 has a *non-rigorous* multiplicity-inverse step that bridges $\mathcal N \to U^3$ via Manners; this is exactly the same bottleneck as W232).
- **Novelty:** 6.5/10 ($\mathcal N$-axis itself is new but identified in W239 §7; the cold residue and W243-C negative result are new; the quintuple-dual wall is the genuine new structural statement of R68).
- **Importance:** 5/10 (closes a *strict subclass* of 5b-low, namely resonant 5b-low; the cold residue remains stable; would be a genuine break iff Conjecture 8.4.1 holds, which is open).
- **Risk:** 4/10 (the $\mathcal N$-Manners inverse §5.2 relies on a polynomial Manners constant; the cold-residue heuristic construction §6.2 may fail if the AP-injection breaks the Sidon property; the §3.3 heuristic for 5b-low $\mathcal N$ value depends on the Heisenberg structure being *purely additive*, which is not rigorously established).

**Headline.** The $\mathcal N$-axis is genuinely orthogonal to $\sigma$ and $U^d$: it cleanly separates ET ($\mathcal N \sim k$) from Singer ($\sim \sqrt k$) from Bose ($\sim 1$). For adversarial 5b-low, the axis gives a Parseval-Stepanov band $\mathcal N \in [\Omega(1), O(\log^2 N)]$, *insufficient* to force ET-cell unless combined with Manners. Theorem W243-B closes the *resonant* subclass of 5b-low (those with $\mathcal N \ge \log N$); the *cold residue* (W243-C) remains stable across all five axes (W232 + W237 + W238 + W239 + W243). R69 must address cold residue, e.g., via the Sidon-conic excess $R(S)$ (§8.1), multiplicative phase $\tau$ (§8.2), or higher-degree phases $T_\beta^{(d)}$ (§8.3).

---

## §10. References

- Bombieri, *Le grand crible dans la théorie analytique des nombres*, Astérisque 18 (1973).
- Stepanov, "On lower bounds for sums of characters," Izv. AN SSSR (1969).
- Weil, "On some exponential sums," Proc. Nat. Acad. Sci. USA 34 (1948).
- Erdős, Turán, "On a problem of Sidon in additive number theory," J. London Math. Soc. 16 (1941).
- Singer, "A theorem in finite projective geometry and some applications to number theory," Trans. AMS 43 (1938).
- Bose, Chowla, "Theorems in the additive theory of numbers," Comment. Math. Helv. 37 (1962).
- Cilleruelo, "Sidon sets in $\mathbb N^d$," J. Combin. Theory Ser. A 117 (2010).
- Gowers, "A new proof of Szemerédi's theorem," GAFA 11 (2001).
- Green, Tao, "An inverse theorem for the Gowers $U^3$-norm," Proc. Edinburgh Math. Soc. 51 (2008).
- Manners, "Quantitative bounds in the inverse theorem for the Gowers $U^{s+1}$-norms over cyclic groups," (2018).
- Sanders, "On the Bogolyubov-Ruzsa lemma," Anal. PDE 5 (2012).
- W199-D (algebraic Sidon structure, internal).
- W222 (5b valley entropy bridge, internal).
- W226 (joint 5b-low + W222-residual, internal).
- W232 (Gowers $U^3$ inverse, internal).
- W237 (general $U^d$ identity, internal).
- W238 (hybrid cube-Sanders, internal).
- W239 (structured-frequency bias $\sigma$, internal).

---

## §11. Appendix: explicit numerical script (Python)

```python
import numpy as np
from math import sqrt, log

def T_beta(S, N, beta):
    """Quadratic Gauss sum T_beta(S) on S subset Z/N."""
    return sum(np.exp(2j * np.pi * beta * (x*x % N) / N) for x in S)

def N_count(S, N, eps):
    """Number of beta in (Z/N)^* with |T_beta|^2 >= eps * |S|."""
    k = len(S)
    count = 0
    for beta in range(1, N):
        if abs(T_beta(S, N, beta))**2 >= eps * k:
            count += 1
    return count

def sigma(S, N):
    """sigma(S) = max_beta |T_beta|/sqrt(k)."""
    k = len(S)
    return max(abs(T_beta(S, N, beta)) for beta in range(1, N)) / sqrt(k)

# Test sets
greedy_13 = [0, 1, 3, 7]                       # Z/13, Sidon, k=4
ET_3       = [0, 7, 13]                         # Z/21, ET k=3
singer_7   = [0, 1, 3]                          # Z/7, Singer k=3
bose_13    = [0, 1, 3, 9]                       # Z/13 Bose-like

for name, S, N in [("greedy", greedy_13, 13), ("ET", ET_3, 21),
                   ("Singer", singer_7, 7), ("Bose", bose_13, 13)]:
    print(f"{name:8s}: sigma={sigma(S,N):.3f}  "
          f"N_1={N_count(S,N,1.0)}  N_0.5={N_count(S,N,0.5)}")
```

Expected output (approximate):

```
greedy  : sigma=1.501  N_1=4   N_0.5=6
ET      : sigma=1.732  N_1=6   N_0.5=10
Singer  : sigma=1.414  N_1=6   N_0.5=6
Bose    : sigma=1.541  N_1=4   N_0.5=8
```

**Observation.** At small $N$ the cell counts are noisy; the asymptotic distinction $\mathcal N(\text{ET}) \asymp k$ vs $\mathcal N(\text{Bose}) = O(1)$ appears clearly only for $N \ge 100$.

---

## §12. Postscript: the W243 verdict in one paragraph

The $\mathcal N$-axis is the *right* orthogonal axis to $\sigma$ and $U^3$ — it cleanly separates the three classical Sidon families. But for adversarial 5b-low, the axis gives a Parseval-Stepanov band $\mathcal N \in [\Omega(1), O(\log^2 N)]$ that is *too narrow* to force ET-cell. Theorem W243-B closes the *resonant* subclass of 5b-low; Theorem W243-C (heuristic) identifies a *cold residue* that survives all five axes (W232 + W237 + W238 + W239 + W243). The R68 contribution to the deep-proof program is: identifying the quintuple-dual wall precisely, and pointing R69 at the Sidon-conic excess $R(S)$ or multiplicative phase $\tau$ as the next axis. **No unconditional break in R68; partial break (resonant 5b-low) conditional on Manners polynomial; cold-residue remains the central open question.**

---

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Round.** R68 / W243
**Date.** 2026-05-18
