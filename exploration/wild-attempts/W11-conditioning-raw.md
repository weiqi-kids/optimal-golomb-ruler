# W11 Raw：移除 /2 conditioning factor — 失敗分析

sub-agent ID: abdafa4dd87649ca0
自評：完成度 ambitious 目標未達、analysis 嚴謹

## 核心發現

**/2 不是 conditioning loss**：原 Theorem 14.1 之 /2 factor 來自 Chebyshev 之 conservative bound:
$$ \Pr(|S| < pN/2 | \bigcap \bar E) \le 4/(pN) < 1. $$

而非 conditioning 之 information loss。HSS 2011 distributional LLL 給 conditional expectation $\mathbb{E}[|S| | \bigcap \bar E] = pN(1 - O(1/D))$，已是 leading order pN.

## 各 Task 之 failure modes

**Task 1 (Chernoff + LLL union bound)**：$\Pr(\bigcap \bar E) = e^{-\Theta(N)}$ vs Chernoff lower tail $e^{-\Theta(pN\delta^2)} = e^{-\Theta(\sqrt N \delta^2)}$. 需 $\delta = \Omega(N^{1/4})$，meaningless.

**Task 2 (Lopsided LLL with size event)**：$E_{\text{size}}$ 與所有 bad events 為**正相關**（given small $|S|$，bad events less likely），lopsided 不放鬆 dependency. 需 $\delta = \Omega(N^{1/4})$，same failure.

**Task 3 (Moser-Tardos with martingale)**：每次 resample 改 4 variables，期望減 $4(1-p) \approx 4$ elements. $T = \Theta(N)$ resamples 累計減 $\Theta(N)$，遠超 initial $|S| \sim \sqrt N$ budget.

## Final rigorous theorem

**Theorem 14.1' (W11-refined)**：對所有 $n \ge n_0$，
$$ G(n) \le 2\sqrt{6e} \cdot n^2 + O(n^{3/2}). $$

**Lower-order improvement** 從 implicit $O(n^2)$ 到 explicit $O(n^{3/2})$。Leading constant $2\sqrt{6e}$ 在 LLL framework 內 tight.

## 真正 improvement 之路徑（超出本任務）

1. **Sharper LLL**（Bansal-Spencer 2020 entropy compression）：$ep^4 D \le 1/2$ 而非 $1/e$，給 $G(n) \le 2\sqrt{6e}/1.165 n^2 \approx 6.93 n^2$
2. **Nibble method** (Kahn 1996, Pippenger-Spencer 1989)：$\sqrt{6e}$ leading constant
3. **Deterministic prefix + random tail** (Trevisan 2003)

## Honest 結論

預期之 $\sqrt{6e} \approx 4.04$ via removing /2 為錯誤期望——/2 不是 conditioning factor 而是 Chebyshev artifact。real improvement 需 LLL framework 之外的工具。
