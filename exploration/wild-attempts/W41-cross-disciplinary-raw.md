# W41 Raw — Cross-disciplinary (CS / Welch-Costas / Neural)

sub-agent ID: a30d584d727bf0a9c

## 核心 finding

**三 disciplines 全部 recover Lindström $\sqrt{N} + N^{1/4} + 1$, 無 sub-Lindström**。

## Per-discipline assessment

### Compressed Sensing
- Sidon $\Phi_S$ 為 Welch coherence-saturating partial Fourier matrix
- Singer = Welch-equiangular tight frame (ETF) 1D dual
- Best bound: $|S| \le \sqrt{N} + O(1)$ via Welch coherence
- **No improvement**

### Welch-Costas (Fourier code)
- 2D Costas array $\Gamma_f \subseteq [n] \times [n]$ = 2D Sidon
- Welch-Costas via primitive root $\mathbb{F}_p^*$ = multiplicative twin of Singer's additive
- Welch bound on $\hat{1}_S$ saturated by Singer
- Best bound: $|S| \le \sqrt{N} + O(N^{1/4})$ via Fourier $L^4$ identity = Lindström

### Neural combinatorial coding
- 1D Sidon trivializes in convex code framework
- Convex realizability in $\mathbb{R}^1$ unconstrained
- **No useful bound**

## Common second-moment barrier

三 disciplines 共同 trace 至:
$$ \sum_\xi |\hat{1}_S(\xi)|^4 = N(2m^2 - m) $$

此為 Sidon 公理之 $L^4$ Fourier 表述。**所有從此 identity 出發之 argument，sharpest bound = Lindström**.

**突破需 $L^6$ moment information** which Sidon axiom 本身不 enforce.

## Meta-finding: PG(2, q) 三重 identification

Singer Sidon set 同時為:
1. CS Welch-equiangular tight frame (1D)
2. Welch-Costas character-theoretic twin (additive vs multiplicative)
3. Trivial 1D projection of neural convex code

三 axes 不同切入但 converge 到同一 PG(2, q) 結構 → 無 axis 可繞過 Singer 飽和。

## 對 paper 之 implication

**16 輪 wild attempts (13 + 3 cross-disciplinary) 全部 trace to $L^4$ identity barrier**. 此為 paper 之 **collective evidence** for Lindström 之 structural tightness in current Fourier-analytic paradigm。

## 自評
- 完成度 9/10 (3 disciplines systematically explored)
- 可信度 9/10 (each discipline's failure mechanism explicit)
- 創新 6/10 (PG(2,q) triple identification 為 nice observation)
- **重要性 8/10**: confirms Lindström as multi-framework barrier
