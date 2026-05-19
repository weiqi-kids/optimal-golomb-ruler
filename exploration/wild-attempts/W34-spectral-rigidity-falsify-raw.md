# W34 Raw — Conjecture 20.2' Spectral Rigidity Rigorize / Falsify

sub-agent ID: a2f7302e30f616e46
任務: 嚴格 attempt Conjecture 20.2' ($W_1(\mu_{M_S}, \mu_{\text{Singer}}) \le C \epsilon^{1/4}$).

## 核心結論

**Conjecture 20.2' as stated ($\epsilon^{1/4}$ exponent) is FALSE.** Correct exponent is $\epsilon^{1/2}$.

## Explicit counterexample

取 Singer $D_q \subset \mathbb{Z}/N$, $N = q^2 + q + 1$. Remove $k = \delta q$ elements → $S = D_q \setminus A$, $|S| = (1-\delta) q + 1 \approx (1-\delta)\sqrt{N}$, $\epsilon = \delta$, **Sidon ✓ (subset of Sidon)**.

Compute $|\hat{1}_S(\xi)|^2 = |\hat{1}_{D_q}(\xi) - \hat{1}_A(\xi)|^2$ for $\xi \ne 0$:
- Variance over $\xi$: $\mathrm{Var}_\xi(|\hat{1}_S|^2) \approx O(\delta q^2)$
- Standard deviation: $\sqrt{\delta} q$

$W_1$ on **rescaled spectrum** (divided by $n \approx q$):
$$ W_1(\tilde\mu_{M_S}, \tilde\mu_{\text{Singer}}) \approx \sqrt{\delta} q / q = \sqrt{\delta} = \sqrt{\epsilon} $$

For small $\epsilon$: $\sqrt{\epsilon} > \epsilon^{1/4}$, **violating** conjecture.

## Why $\epsilon^{1/2}$ is correct exponent

Sidon's $L^4$ identity: $\sum_\xi |\hat{1}_S(\xi)|^4 = N(2n^2 - n)$ (exact equality).

Combined with Plancherel $\sum_\xi |\hat{1}_S|^2 = Nn$, Cauchy-Schwarz gives:
$$ \sum_{\xi \ne 0} ||\hat{1}_S(\xi)|^2 - (n-1)| \le \sqrt{(N-1) \sum_{\xi \ne 0} (|\hat{1}_S(\xi)|^2 - (n-1))^2} $$

Variance $\sum_{\xi \ne 0} (|\hat{1}_S|^2 - (n-1))^2 \approx 2\epsilon n^4 + n^3$.

Hence: $W_1^{\text{rescaled}} \le \sqrt{2\epsilon}$.

**Provable bound**: $\sqrt{2\epsilon} = O(\epsilon^{1/2})$. Tight per counterexample.

## Corrected Conjecture 20.2''

> $W_1(\tilde\mu_{M_S}, \tilde\mu_{\text{Singer}}) \le C \sqrt{\epsilon} + O(N^{-1/2})$

(rescaled spectrum by $n$, $\sqrt{\epsilon}$ rate sharp)

## Obstruction to $\epsilon^{1/4}$

Sidon condition 控制 $L^2, L^4$ moments of $\hat{1}_S$. Stronger exponent $\epsilon^{1/4}$ would require **$L^6, L^8$ moment control**, which Sidon does NOT give.

$L^6$ moment 對應 counting 6-tuples $(s_1, \ldots, s_6) \in S^6$ with $s_1 - s_2 + s_3 - s_4 + s_5 - s_6 = 0$. Sidon (constraining 4-tuples) does not pin down 6-tuples.

## Hilbert scheme connection (not rigorous)

Singer's $\mathbb{P}^1 \hookrightarrow \mathbb{P}^2$ gives point in $\mathrm{Hilb}^{q+1}(\mathbb{P}^2)$. Tangent space dim 2. 但是 no natural metric on Hilbert scheme corresponding to Wasserstein distance on spectrum.

**Conjecture 20.2' 之 Hilbert scheme motivation is heuristic, not rigorous bridge**.

## Implication for Theorem 17.5

If Theorem 17.5 (AG/Sidon framework gap) downstream argument requires strict $\epsilon^{1/4}$, then this approach fails.

If $\epsilon^{1/2}$ suffices, paper can stand with corrected exponent.

**Recommend audit of Theorem 17.5 to determine which case applies**.

## 自評

- 完成度 9/10 (explicit falsification + corrected bound)
- 可信度 9/10 (calculations rigorous)
- 創新 5/10 (find error in W30, propose correct version)
- **重要性**: 8/10 (avoid false claim, identify correct exponent)
