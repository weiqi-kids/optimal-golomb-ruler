# W71 Raw — Gowers U³ Higher-Order Fourier on Sidon

sub-agent ID: abee067e355ed5e6b

## 核心 finding

**Negative for Lindström-breaking**, but produces **one modest new explicit identity**.

## Sidon $U^3$ identity (likely novel)

For Sidon $S \subset \mathbb{Z}/N$ with $|S| = k$, $N$ odd:

$$\boxed{\|1_S\|_{U^3}^8 = \frac{3k^2 - 2k}{N^4}}$$

equivalently $N^4 \|1_S\|_{U^3}^8 = 3 E(S,S) - 3k^2 + k$ via inclusion-exclusion.

## Proof outline

$N^4 \|1_S\|_{U^3}^8 = $ #{affine 3-cubes $\{s_\omega = x + \omega \cdot h\}_{\omega \in \{0,1\}^3}$ all in $S$}.

Sidon condition + $N$ odd forces all such cubes to **degenerate** (some $h_i = 0$).

Inclusion-exclusion on $\{h_1 = 0\} \cup \{h_2 = 0\} \cup \{h_3 = 0\}$:
- Single $h_i = 0$ contribution: $N^3 \|1_S\|_{U^2}^4 = 2k^2 - k$, times 3
- Double $h_i = h_j = 0$ contribution: $k^2$, times 3
- Triple: $k$

Total: $3(2k^2 - k) - 3k^2 + k = 3k^2 - 2k$. $\square$

## Why doesn't break Lindström

Cauchy-Schwarz hierarchy: $\|1_S\|_{U^3}^8 \ge \|1_S\|_{U^2}^8$ gives
$\frac{3k^2}{N^4} \ge \frac{4k^4}{N^6}$ → $|S| \le \frac{\sqrt 3}{2} N$, **trivially weak**.

$U^3$ identity is **trivial consequence** of $U^2$ identity — Sidon condition (parallelogram, 2-dim) forces 3-cubes (3-dim) to degenerate, no independent constraint.

## Higher $T_k$ Schoen-Shkredov analysis

$T_k(S) = \#\{a_1 + \cdots + a_k = a_{k+1} + \cdots + a_{2k}\}$:
- $T_2$ → $|S| \le \sqrt{2N}$ (Sidon)
- $T_3$ → $|S| \le O(N^{2/3})$ (weaker)
- $T_k$ → $|S| \le O(N^{(k-1)/k})$ (monotone weaker)

**Higher $T_k$ systematically weaker than $T_2 = U^2$**.

## Erdős-Turán quadratic phase analysis

$E_p = \{2pk + (k^2 \bmod p)\}$ correlate with quadratic phase $e(\beta x^2/N)$:
- Cubic exponential sum $\sum_k e(2k^3/p) \le 2\sqrt p$ (Weil)
- Correlation $|\langle 1_{E_p}, \phi \rangle| = O(p^{-1/2})$
- 比 random Sidon $U^2$ correlation $O(p^{-1})$ 大

**Erdős-Turán 有 detectable quadratic structure**, 但此 give classification not size bound.

## Plan III 23 rounds 確認 exhaustion

- $U^k$ for $k \ge 3$: 都被 Sidon (2-dim) condition trivially constrained
- Higher $T_k$: weaker than $T_2$
- Restriction theorems / $\Lambda(p)$: weaker than $L^4$
- Sum-product: explored W41-W44

**No higher Fourier angle breaks Lindström**.

## 自評

- 完成度 9/10 (9 sections systematic)
- 可信度 9/10 (inclusion-exclusion rigorous)
- 創新 5/10 (modest new $U^3$ identity; otherwise negative)
- **重要性 5/10**: confirms Plan III exhaustion + footnote-level Sidon $U^3$ identity

## Recommendation

- Include Sidon $U^3$ identity as §34 (Theorem 34.1) — modest new contribution
- Otherwise confirm Plan III dead end
- Proceed to Plan IV finalize
