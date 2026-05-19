# W49 Raw — Algorithmic Information Theory (Kolmogorov)

sub-agent ID: a79b347c2719c68ea

## 核心 finding

**AIT 是 representation-agnostic, 不 access $L^4$ Fourier structure of Sidon. 故 AIT bounds reduce to combinatorial counting, no improvement over Lindström.**

## Kolmogorov upper bounds

| Sidon type | $K(S)$ |
|-----------|--------|
| Singer / Erdős-Turán | $O(\log N)$ |
| Generic sorted list | $\frac{1}{2}\sqrt{N}\log N + O(\sqrt{N})$ |
| Difference encoding | $\frac{N}{2}\log(2e) + O(\log N)$ |

## Sub-Lindström $K$-paradox attempt — fails

**Upper bound**: $K(S) \le n \log(eN/n) + O(\log n)$
**Lower bound (counting)**: $K(S) \ge \log M_n - O(1)$ where $M_n = $ count of Sidon sets

By Lindström, $M_n = 0$ for $n > \sqrt{N} + N^{1/4}$. So lower bound vacuous; counting gives **no contradiction**.

## Information capacity argument

$\binom{n}{2} \le e(N-1) \Rightarrow n \le \sqrt{2eN} \approx 2.33\sqrt{N}$

**Weaker than Lindström** ($\sqrt{N} + N^{1/4}$). No improvement.

## Solomonoff prediction (qualitative insight)

Universal prior $\mathbf{m}(S) \propto 2^{-K(S)}$:
- Singer: $\mathbf{m} \ge N^{-O(1)}$
- Random Sidon: $\mathbf{m} \le 2^{-\sqrt{N}\log N}$

**Solomonoff predicts**: 若 breakthrough exists, **likely algebraic** (Singer-style) **not random**.

這 consistent with 14 rounds 之 finding。

## Why AIT 不能 improve Lindström

**Fundamental obstacle**: $K(S)$ for subsets reduces to $\log\binom{N}{n}$ up to $O(\log)$。Sidon's $L^4$ structure 在 AIT 框架下 invisible。

AIT 之 strength (representation-agnostic counting) 對 capture Fourier $L^4$ identity 是 weakness。

## Verdict

(Likely case) — AIT informative but not bound-improving。

**Root cause**: Lindström barrier 是 **Fourier / $L^4$**, AIT 是 counting-based。Different mathematical structures。

## 自評
- 完成度 9/10
- 可信度 9/10
- 創新 4/10 (mostly negative confirmation)
- **重要性 6/10**: confirms AIT not productive for this problem
