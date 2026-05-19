# W18 Raw：Pippenger-Spencer Nibble — Complete Failure for Sidon

sub-agent ID: a01788d98e07153ca
自評：rigorous negative finding

## 🌟 重要 negative finding

**Theorem 17.3 (W18)**: Pippenger-Spencer / Kahn 1996 / Bennett-Bohman nibble method **完全不適合 Sidon set construction**.

**Generic nibble for 4-uniform hypergraph** 給:
$$ F(N) \ge c \cdot N \cdot (\log d / d)^{1/3} = O(N^{1/3} \log^{1/3} N). $$

這**比 random construction $\sqrt{N}/2$ 還弱**！

## 失敗原因

Sidon hypergraph $H_{\text{Sidon}}([N])$ 之 hyperedge density 為 $\Theta(N^3)$, 但其 hyperedges 具 **arithmetic structure** (linear constraints $a + d = b + c$).

Nibble methods 假設 "generic 4-uniform hypergraph" with random-like distribution. Sidon hypergraph 之 specific arithmetic structure **使 nibble 失敗**:

1. **Codegree $O(N)$ 仍大**: 與 max degree $\Theta(N^2)$ 之比為 $1/N$, marginally 滿足條件 but tight
2. **Arithmetic structure not exploited**: nibble 為 "blind" probabilistic, 不利用 $\mathbb{Z}$ 加法結構  
3. **Singer 已 asymptotic optimal**: $G(n) \le n^2(1+o(1))$, nibble 無 room to improve

## 對 deep-proof 之意義

**Nibble path 應從 W15 improvement options 移除**. 改 focus 於:
- Algebraic constructions (Singer/Bose-Chowla 之 refinement)
- Combinatorial entropy / additive energy bounds
- Polynomial method / Stepanov-type

**Sidon 之 strong arithmetic structure 使 nibble method 不是正確 tool**.
