# W1 Raw：自旋玻璃 / 統計力學攻擊

sub-agent ID: a07f8f7ae417cabc4
自評：完成度 6/10、可信度 4/10、創新 7/10

## 核心 framework
- Hamiltonian 4-spin glass at zero temperature: $H[\sigma] = -h \sum \sigma_i + (J/4) \sum_s r_S(s)^2$
- Sidon problem 為 **dilute 4-spin glass with sub-extensive ground state**

## 主要新結果

1. **Sub-extensive scaling**：entropy $\sim \sqrt{N} \log N$ vs energy $\sim N$ — 標準 spin glass scaling 完全失效，需 rescaled free energy $\phi(\beta, \kappa)/\sqrt{N}$

2. **REM 過悲觀** → GREM 修正給 $\kappa^* = 1$（重現經典）

3. **新預測（CΛ）**：
$$ F(N) = \sqrt{N} - c_1 (N \log N)^{1/4} + o(N^{1/4} (\log N)^{1/4}), \quad c_1 \sim 1/(2\sqrt{6}) \approx 0.204 $$
   - 形式為新（已知 Lindström 上界 $\sqrt{N} + N^{1/4} + 1$；本預測為下界精細項）
   - $c_1$ 之常數來自 REM 失敗近似，scaling form 可信但常數不可信

4. **新猜想（CΛ）— Dynamical transition**：$\kappa_d^* < \kappa^* = 1$ 對應到 algorithmic hardness
   - **$\kappa < \kappa_d^*$**：random/greedy 可達 in poly time
   - **$\kappa_d^* < \kappa < \kappa^*$**：存在但 random methods 不可達（clustered phase, RSB）
   - **$\kappa > \kappa^*$**：不存在
   - 預測 $\kappa_d^* = 1 - O(1/\sqrt{\log N})$
   - **物理解釋為何 Sidon problem requires number-theoretic constructions**

5. **可驗證實驗預測**：
   - Monte Carlo simulated annealing 之 ground state size scaling
   - Overlap distribution $P(q)$ 結構（檢測 RSB）
   - Dynamical susceptibility $\chi(t)$ at $\kappa_d^*$
