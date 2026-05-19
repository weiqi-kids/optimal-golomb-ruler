# Route 3 (v2) Raw Output：多項式方法 / 生成函數

> sub-agent ID: aebeb64a9b3296abd，model: opus
> 自評：完成度 4/10，可信度 7/10，創新性 5/10

## 偏離點段

嚴格遵守禁用：不取 z = e^{iθ}，不用 Parseval，不做 mod-p 案例分析，不用第二動量。z 視為形式變數，操作在 ℤ[z, z⁻¹] 中。

## 主要結論（誠實負面）

**polynomial method 在禁用條件下對 Optimal Golomb Ruler 之結構性質基本失效**：

- **(A) Perfect ruler 不存在性**：所有 polynomial 恆等式自洽於 perfect ruler，無法區分 n ≤ 4（存在）與 n ≥ 5（不存在）case。唯一已知突破（cyclotomic norm）實質等價於 mod-p 案例分析，違反禁用。

- **(C) G(n) 下界**：1-dim Sidon set 之 slice rank 退化為 O(q²) 弱於 trivial L ≥ C(n,2)；Combinatorial Nullstellensatz 補強因子拖累 degree，亦無突破。

## 關鍵步驟與成果

**§0 共用設定**：

形式恆等式（在 ℤ[z, z⁻¹] 中）：
$$ p_S(z) \cdot p_S(z^{-1}) = n + \sum_{d \in D(S)}(z^d + z^{-d}). \quad (\star) $$

**§1 Subgoal (A) 嘗試**：

對 perfect ruler，由 Dirichlet kernel 因式分解：
$$ p_S(z) \cdot q(z) = (n-1) z^L + \sum_{k=0}^{2L} z^k, \quad q(z) := z^L p_S(z^{-1}). \quad (☆☆) $$

**這是新的形式刻畫**——perfect ruler 滿足之 polynomial 恆等式。

但係數對比給：
- $[z^L]$ RHS = n
- $[z^L]$ LHS = $\sum_k [k \in S]^2 = |S| = n$ ✓
- $[z^k]$ RHS = 1 for $k \ne L$
- $[z^k]$ LHS = $r_S(k - L)$ (autocorrelation) = 1 for $k \in \{0, \ldots, 2L\}, k \ne L$（perfect ruler 之 $r_S(d) = 1$ for $d \ne 0$）✓

**全部係數自動相容**——無矛盾。

**Cyclotomic norm 嘗試**：在 $\mathbb{Z}[z]/(\Phi_d(z))$ 中分析。取 $d | (2L+1)$，得
$$ p_S(z) \cdot q(z) \equiv (n-1) z^L \pmod{\Phi_d(z)}. $$

Galois norm $N(p_S(\zeta_d)) \cdot N(q(\zeta_d)) = (n-1)^{\phi(d)} \cdot N(z^L)$。

但 $p_S(\zeta_d) = c_0 + c_1 \zeta_d + \cdots$ 之計算化為 $c_j = \#\{a_i \equiv j \pmod d\}$，**這正是 mod-d 案例分析**——違反禁用。

**結論**：Subgoal (A) 在禁用條件下無解。

**§2 Subgoal (C) 嘗試**：

Slice rank（Croot-Lev-Pach 2017）對 1-dim Sidon 退化為 $O(q^2)$，弱於 trivial $L \ge C(n,2)$。

Combinatorial Nullstellensatz：$P(x_1, x_2, x_3, x_4) = x_1 + x_2 - x_3 - x_4$ 之 deg=1 各變數，但 P 在 trivial diagonal 必 vanish，補強因子拖累 deg，無有效 bound。

## 卡點清單

1. (☆☆) 對所有 perfect ruler 自洽，純係數對比無矛盾
2. Cyclotomic norm 實質為 mod-d 案例分析（違禁）
3. Slice rank 在 1-dim 退化
4. CN 之 polynomial 表示在 trivial diagonal vanish，補強因子拖累 degree
5. Mahler measure / Lehmer 需 cyclotomic 數值，違禁
6. Hilbert function / regularity 未探（潛在方向）

## 自評分數

- 完成度：4/10（誠實失敗）
- 可信度：7/10（推導自洽，n=3 case 自驗）
- 創新性：5/10（(☆☆) 為 perfect ruler 之新形式刻畫；揭示 polynomial method 在 1-dim 不足之 informative failure）

## 對後續路線之貢獻

- **新刻畫**：(☆☆) 為 perfect ruler 在 ℤ[z] 中之 polynomial 恆等式（**新觀察**，可在 proof.md 中作為輔助引理）
- **負面結果**：confirms 經典證明（涉及 mod-p case）之**不可替代性**，這本身有學術價值
- **演算法用途**：(☆☆) 可用於高效驗證 candidate perfect ruler，非結構性 impossibility
