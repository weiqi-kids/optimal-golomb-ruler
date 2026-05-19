# W67 Raw — Lindström Constant Fitting from G(n) Data

sub-agent ID: abce07a954d13aa43

## 核心 finding (negative — confirms Plan I dead end)

**$c_n \approx 1.3 \pm 0.08$ across $n = 5..28$** for $G(n) = n^2 - c_n n^{1.5}$ fit, but rigorize this 至 substantive theorem 等同 improving Lindström constant from 1 to 0.65 in $N^{1/4}$ term — **50+ year open**.

## Constant fitting data

$c_n := (n^2 - G(n))/n^{1.5}$ for $n = 5..28$:
- Mean: 1.305
- Std: 0.078
- Range: [1.122, 1.423]

Stable, 不 obvious asymptotic trend up or down.

## Three hypotheses tested

| Hypothesis | Form | Error at $n=28$ |
|------------|------|------------------|
| Erdős-Turán | $G(n) = n^2 - n + o(n)$ | 171 (29%) |
| Lindström tight | $G(n) = n^2 - 2 n^{1.5}$ | 97 (17%) |
| Data fit | $G(n) = n^2 - 1.3 n^{1.5}$ | 6 (1%) |

Data fit (M) much better than either extreme. But $n \le 28$ 不 distinguish asymptotic.

## Singer construction comparison

對 prime-power $n = q+1$:
- Singer 給 $G(n) \le n^2 - n$
- 但 actual $G(n)$ 比 Singer 小 $\Theta(n^{1.5})$:
  - $n=8$: $G=34$ vs Singer 56, slack 22
  - $n=14$: $G=127$ vs Singer 182, slack 55
  - $n=24$: $G=425$ vs Singer 552, slack 127

Singer 不 capture truth of $G(n)$. Slack $\sim n^{1.5}$ growth.

## Theorem candidates (all fail to be substantive)

1. **Numerical inequality** $G(n) \ge n^2 - 1.5 n^{1.5}$ for $n \in [5, 28]$ — trivial finite check, no asymptotic.
2. **Iterative extension** $\delta(S, 1) \le n^2$ — standard Lindström counting.
3. **Lindström constant improvement** 從 2 至 1.99 — 50+ year open, beyond W67 scope.
4. **Density barrier inversion** — W63 之 50% 在此 angle 不 actionable.

**結論**: W67 之 angle 沒 substantive new theorem.

## Implication for Plan I overall

W65 + W66 + W67 三個 angle 全部 fail:
- W65: F(S) general bound equivalent Lindström
- W66: Singer extension easy in integer
- W67: Lindström constant improvement open

**Plan I 完全 dead end**.

## Recommended pivot

1. Plan III: algebraic curves higher genus (Garcia-Stichtenoth) — only remaining hope
2. Or accept Plan IV (finalize paper with negative findings 系統化)

## 自評

- 完成度 9/10 (28 data points 系統 fit, 3 hypothesis tested)
- 可信度 8/10 (numerical fit solid, asymptotic conclusion 不可)
- 創新 2/10 (constant 1.3 已 implicit in literature)
- **重要性 4/10**: confirms Plan I dead end, points to need for genuinely new technique
