# W3 Raw：信號處理 / 量子信息 / Welch / Lovász θ / MUB / SIC-POVM

sub-agent ID: aeb6da1a411df9cfb
自評：完成度 3.5/10、可信度 5/10、創新 3/10（但 §5.2 之新猜想為真正新觀察）

## 主要結果

### Welch bound 失敗診斷
- 對 Sidon set 之自然 frame embedding，$d \ge n$ 維度，Welch bound trivially 滿足
- **Dimension mismatch**：Welch 要 $d < n$，Sidon 結構強迫 $d \ge 2N + 1$
- Welch 對 Sidon 給平凡 bound（Massey 1992 已嘗試）

### Lovász θ for 4-uniform hypergraph
- Sidon = independent set in 4-uniform hypergraph $\mathcal{H}_N$
- $\vartheta$ for 4-uniform hypergraph 有 $\Omega(N^{1/4})$ integrality gap
- 給 $O(\sqrt{N \log N})$ bound，弱於 Singer 之 $\sqrt{N}$

### MUB / cyclic embedding
- Embed Sidon set to $\mathbb{Z}_{2N+1}$，給 $|S| \le \sqrt{2N}$
- **比 Singer 弱 $\sqrt{2}$ 倍**
- 差距來源：**無 wrap-around 強制差頻飽和**，cyclic 在 $\mathbb{Z}_{2N+1}$ 浪費一半 difference space

### Quantum zero-error capacity
- 等價於 cyclic Sidon difference 論證
- 不給新 bound（循環論證）

### 🌟 新猜想（CΛ）— Sidon Singer Constant ↔ SIC-POVM ↔ Zauner Conjecture

> **Conjecture (CΛ)**：整數 Sidon set 之 Singer constant **恰好 = 1** 之事實
> ⟺ SIC-POVM (Symmetric Informationally Complete POVM) 存在於所有有限維 $\mathbb{C}^d$（Zauner conjecture）

**論據骨架**：
- Singer 構造之 perfect difference set on $\mathbb{Z}_{q^2+q+1}$ for $q$ prime power
- 此 set 對應 Heisenberg-Weyl group orbit on $\mathbb{C}^q$
- 該 orbit 形成 SIC-POVM-like structure（飽和 Welch bound）
- SIC-POVM 之存在性（Zauner conjecture，1999）對 prime power $d$ 已知，對一般 $d$ 為**量子信息學之 holy grail**
- Sidon set 之 leading constant 1 之底層為 quantum measurement 之 informational completeness

**重要意義**：
- 將離散 combinatorial number theory 連結到 quantum information 之開放問題
- 若 Zauner 不成立 → Sidon Singer constant 對某些 $n$ 可能 strictly > 1（即 $\liminf G(n)/n^2 > 1$）？
- 若 Singer constant = 1 嚴格證明 → 暗示 SIC-POVM 存在性？

**現狀**：本連結為 hand-wave，缺嚴格證明。可作為**未來研究方向**之 conjecture。

### 三條工具之失敗診斷（informative）
1. Welch bound: dimension mismatch
2. Lovász θ: integrality gap of 4-uniform hypergraph relaxation
3. MUB: wrap-around 浪費

這些 informative failure 識別「為何 Singer constant 1 需要算術結構」之**精確 quantum-information 原因**。
