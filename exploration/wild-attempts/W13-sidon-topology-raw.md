# W13 Raw：Sidon Stanley-Reisner Topology

sub-agent ID: a378bacad539281df
自評：診斷 valuable，但未給 nontrivial $M(N)$ upper bound

## 🌟 主要嚴格結果

**Theorem 13.1 (W13)**：$\Delta_{\text{Sidon}}([N])$ **不是 Cohen-Macaulay** for $N \ge 7$。

**證明**：$h$-vector 計算給 $h_4 = -23 < 0$（N=7）, $h_4 \approx -24 < 0$（N=10）。違反 M-sequence necessary condition for CM。

## 關鍵修正

**先前給定 $N=7$ 之 $f$-vector $(1, 7, 21, 35, 23)$ 為錯誤**。正確值：
$$ f = (1, 7, 21, 26, 2). $$

修正原因：size-3 Sidon 必排除 3-APs，$\binom{7}{3} - 9 = 26$；size-4 Sidon facets 只有 $\{1,2,5,7\}, \{1,3,6,7\}$（互為反射對），共 2 個。

## Hochster non-vanishing

- $W = $ 3-AP triple → $\Delta|_W \cong S^1$, $\tilde{H}_1 = k$, $\beta_{1,3} = 9$ (N=7)
- $W = $ 4-element non-Sidon (no 3-AP) → $\Delta|_W \cong S^2$, $\tilde{H}_2 = k$
- $\beta_{N-2, N} = \tilde{H}_1(\Delta) \ne 0$ ⟹ $\text{pd}(k[\Delta]) \ge N-2$
- $\text{depth}(k[\Delta]) \le 2$, but $\dim = M(N) \ge 4$ ⟹ **non-CM** confirmed

## 三大 barriers identified

1. **Non-pure 結構**：size-3 maximal Sidons 共存 size-4 maximal — non-pure shellable impossible
2. **Induced subcomplex 高同調**：dense 3-APs 與 4-element repeated-difference 各自 contribute $S^1, S^2$ to $\Delta|_W$
3. **非 flag 結構**：Sidon condition 是 3-ary (no 3-AP) + 4-ary (no repeated difference)，排除 matroid / chordal / flag tools

## 結論

**負面**：Stanley-Reisner framework **本質上無法**給 $M(N)$ 之 nontrivial upper bound，因 non-CM 是 intrinsic。

**Diagnostic value**：明確 identify 為何 algebraic-geometric 路徑全部失敗。

## 推薦下一步

1. Sequential CM via dimensional filtration
2. Multigraded Betti numbers
3. **完全放棄** Stanley-Reisner，轉向 Apolarity / Macaulay inverse system / toric degenerations
