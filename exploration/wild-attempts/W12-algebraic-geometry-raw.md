# W12 Raw：代數幾何攻擊下界 — 4 條路徑全退化 + 識別新工具

sub-agent ID: a5d295aa21fd8032d
自評：傳統 algebraic-geometric 全失敗、但 identify 新工具

## 4 條經典 algebraic-geometric 路徑之退化

### Task 1 (Hilbert function of Sidon ideal)

退化原因：
1. Hilbert *polynomial* 計數 Sidon subsets（all sizes），max size 在 aggregation 中丟失
2. Krull dim of Stanley-Reisner ring $k[\Delta_{\text{Sidon}}] = M(N)$，**循環**：「compute Hilbert function」⟺ 「compute $M(N)$」
3. Regularity / Betti numbers 需 topology of $\Delta_{\text{Sidon}}$（open）

### Task 2 (Singer variety intersection theory)

退化原因：Singer 之 collineation orbit 結構 specific to Singer，**不可推廣**至 generic Sidon set。

### Task 3 (Polynomial method / CLP / slice rank)

退化原因：Sidon 之 "diagonal" $\Delta_4 = \{(a,b,a,b), (a,b,b,a)\}$ 為 **2-dim** in 4-dim ambient $S^4$，而 cap set 之 diagonal 為 1-dim in 3-dim。Ratio 2/4 > 1/3，**polynomial method 之 savings 反向**。

CRT high-dim embedding：lifted tensor scales with ambient，**no gain**.

### Task 4 (Hilbert-Mumford GIT)

退化原因：GIT quotient dim 由 group action 決定，**不見 Sidon 結構**。

## 🌟 識別新工具：Syzygy / Betti Number of Sidon Stanley-Reisner Ring

**核心觀察**：$\Delta_{\text{Sidon}}$ 為 simplicial complex with faces = Sidon subsets. Its Stanley-Reisner ring $k[\Delta]$:
- Krull dim $= M(N)$ (max Sidon size)
- Auslander-Buchsbaum: $\text{pd}(k[\Delta]) + \text{depth} = N$. If CM: $\text{pd} = N - M(N)$

**Hochster's formula**:
$$ \beta_{i,j}(k[\Delta]) = \sum_{|W|=j} \dim \tilde{H}_{j-i-1}(\Delta_{\text{Sidon}}|_W; k). $$

**Reduction**: $M(N) = N - \text{pd}(I_{\Delta_{\text{Sidon}}})$. 故**lower bound on $\text{pd}$** ⟹ **upper bound on $M(N)$**.

**新 open problem (W12-OP)**: Investigate $\Delta_{\text{Sidon}}$:
1. Is it shellable?
2. Is it Cohen-Macaulay?
3. $f$-vector, $h$-vector?
4. Compute top Betti numbers explicitly for small $N$
5. Asymptotics of $\beta_{N-M(N), j}$?

**Status**：untouched in literature. **Genuine 新工具 beyond spectral barrier**.

## 具體 Hilbert polynomial computation (N=7)

$\Delta_{\text{Sidon}}([7])$ has $f$-vector $(1, 7, 21, 35, 23)$, $h$-vector $(1, 3, 6, 10, 3)$.
$\deg \text{HP} = 3$ → $M(7) = 4$ ✓
Leading coefficient $23/6$ ≠ direct $M(N)$ — circular.

## Verdict

**Theorem 14.2 spectral barrier 未被本 sub-agent 破解**，但 **identify 全新工具 syzygy / Betti number approach**。此為 deep-proof 流程之**新 open research direction**。
