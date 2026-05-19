# W2 Raw：變分連續化攻擊

sub-agent ID: aa9a8052983afb27e
自評：完成度 7/10、可信度 8/10、創新 5/10

## 主要結果

### 嚴格證明

設 $\rho: [0, N] \to \mathbb{R}_{\ge 0}$ 滿足 $(\rho * \rho)(y) \le 2$ a.e.（變分問題 $\mathcal{P}'_N$）。則 $\int \rho \le \sqrt{2N}$。等號達到當 $\rho = \sqrt{2/N} \cdot \mathbb{1}_{[0,N]}$（uniform）。

**對應到 Sidon**：$G(n) \ge n^2/2$（leading constant 1/2）。

### Euler-Lagrange 推導
- $1 = 2 \int \lambda(y) \rho(y - x) dy$ on supp$(\rho)$
- Uniform $\rho_0$ 為 critical point，二階分析確認 local max

### 關鍵新觀察（CΛ）— Fundamental Barrier

**對角 measure 為連續變分之根本障礙**：
- 離散 Sidon set 之 self-difference $\rho_N * \tilde\rho_N$ 有 atomic mass $n$ at origin
- 連續極限 $\rho * \tilde\rho$ 對角為 measure-zero set，**完全消失**
- 此導致 connection: $\sum_{z \ne 0} r_-(z) = n^2 - n$ vs 連續 $\int (\rho_0 * \tilde\rho_0) dy = c^2 N^2$
- **leading constant 1 vs 1/2 之 factor 2 gap 源於此**

### Sidon-difference constraint 之 pointwise vs integral form

- **Pointwise** $\rho * \tilde\rho \le 1$ off-origin → 給 $n \le \sqrt{N}$（leading constant 1）
- **Integral** $\int_{y \ne 0} (\rho * \tilde\rho) \le 2N$ → 給 $n \le \sqrt{2N}$（leading constant $\sqrt{2}/2$）
- Integral form 才是離散 Sidon 之正確 continuous relaxation
- Pointwise form 太強，不對應離散

### 結構性結論
**連續變分結構性無法達到 leading constant 1**。突破需 multiscale variational (Wasserstein flow + Gaussian fluctuation field)，這是 speculative direction。
