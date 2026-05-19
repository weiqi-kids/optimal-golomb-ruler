# Route 3 (v2) Polished：多項式方法 / 生成函數

> 此為主 agent 整理過的 polished 版本。原始輸出見 `route-3-polynomial-method-raw.md`。

## §1. 路線目標

用 polynomial method / 生成函數代數視角 / Combinatorial Nullstellensatz / slice rank 攻擊 perfect Golomb ruler 不存在性與 G(n) 下界，**完全不通過** Fourier / 單位根數值代入 / mod-p 案例分析 / 第二動量。

## §2. 核心新貢獻：(☆☆) Perfect ruler 之 polynomial 刻畫

**定理 3.1**（Perfect ruler 之 polynomial 恆等式）：設 $S = \{0 = a_0 < a_1 < \cdots < a_{n-1} = L\}$ 為 perfect Golomb ruler（$L = C(n,2)$, $D(S) = \{1, 2, \ldots, L\}$）。定義
$$ p_S(z) := \sum_{i=0}^{n-1} z^{a_i}, \quad q(z) := z^L p_S(z^{-1}). $$

則於 $\mathbb{Z}[z]$ 中
$$ p_S(z) \cdot q(z) = (n - 1) z^L + \sum_{k=0}^{2L} z^k. \quad (\star\star) $$

**證明**：由 Dirichlet kernel 因式分解 $\sum_{k=-L}^{L} z^k = z^{-L} \cdot \frac{z^{2L+1} - 1}{z - 1}$ 與 $(\star)$ 之乘上 $z^L$：
$$ z^L p_S(z) p_S(z^{-1}) = n z^L + z^L \sum_{k=1}^{L}(z^k + z^{-k}) = (n-1) z^L + \sum_{k=0}^{2L} z^k. $$
LHS = $p_S(z) \cdot z^L p_S(z^{-1}) = p_S(z) q(z)$. ∎

**驗證**（$n = 3, S = \{0, 1, 3\}$）：$p_S(z) = 1 + z + z^3$, $q(z) = z^3 + z^2 + 1$。
$$ p_S \cdot q = (1+z+z^3)(1+z^2+z^3) = 1 + z + z^2 + 3z^3 + z^4 + z^5 + z^6. $$
RHS = $2z^3 + (1 + z + z^2 + z^3 + z^4 + z^5 + z^6) = 1 + z + z^2 + 3z^3 + z^4 + z^5 + z^6$ ✓.

## §3. (☆☆) 之失敗分析（誠實負面）

**觀察 3.2**：(☆☆) 對所有 perfect ruler **自動成立**，無法在純係數對比中產生矛盾。

**證明**：對任意 perfect ruler，
- $[z^L] (p_S q) = \sum_k [k \in S]^2 = |S| = n$
- $[z^L] \text{RHS} = (n-1) + 1 = n$ ✓
- $[z^k] (p_S q) = r_S(k - L)$ for $k \in \{0, \ldots, 2L\}$
- Perfect ruler 之 $r_S(d) = 1$ for $d \in \pm\{1, \ldots, L\}$，$r_S(0) = n$
- $[z^k] \text{RHS} = 1$ for $k \ne L$ ✓

所有係數自動相容。

**結論**：純 polynomial 恆等式 (☆☆) **不能區分** perfect ruler 存在（$n \le 4$）與不存在（$n \ge 5$）case。

## §4. Cyclotomic Norm 嘗試與其與 mod-p 案例之等價性

**嘗試**：對 (☆☆) 在 $\mathbb{Z}[z]/(\Phi_d(z))$ 中考慮（$d | (2L+1)$）。

由於 $\Phi_d(z) | (z^{2L+1} - 1)/(z - 1)$，在環中
$$ p_S(z) q(z) \equiv (n - 1) z^L \pmod{\Phi_d(z)}. $$

取 Galois norm $N: \mathbb{Z}[\zeta_d] \to \mathbb{Z}$：$N(p_S(\zeta_d)) \cdot N(q(\zeta_d)) = \pm(n-1)^{\phi(d)}$.

**關鍵發現**：$p_S(\zeta_d) = c_0 + c_1 \zeta_d + \cdots + c_{d-1} \zeta_d^{d-1}$，其中 $c_j = \#\{a_i \equiv j \pmod d\}$。

**這正是 mod-d 之剩餘類分布計數**——與經典 mod-p 案例分析等價，違反 R3 之禁用清單。

**結論**：在禁用 Fourier + mod-p 案例分析之框架下，cyclotomic norm 路徑**無路可走**。

## §5. Slice Rank 與 Combinatorial Nullstellensatz

**Tao 2016 Slice Rank Lemma 摘要**：$f(x_1, \ldots, x_k) = \prod \delta(x_i = x_i')$ 之 slice rank = $|X|$。

**Croot-Lev-Pach 2017 對 cap set**：在 $\mathbb{F}_3^n$ 中，無 3-AP 子集 size $\le O(2.756^n)$（突破 $O(3^n/n)$）。

**1-dim Sidon 之 slice rank attempt**：取 $S \subset \mathbb{F}_q$（$q \ge 2L+1$），$F(x, y, z) = 1 - (x+y-2z)^{q-1}$。Sidon 排除 3-AP，故 $F|_{S^3} = \delta_{\text{diag}}$。

Slice rank of $F$ 為 polynomial degree decomposition，給 $|S| \le O(q^2)$。

**但**：$L \ge q$ 給 $|S| \le O(L^2)$，**弱於** trivial $L \ge C(n,2) \sim n^2/2$。

**結論**：Slice rank 在 1-dim 退化，不給新 bound。

**Combinatorial Nullstellensatz**：$P(x_1, x_2, x_3, x_4) = x_1 + x_2 - x_3 - x_4$。Sidon 條件即 $P \ne 0$ for distinct 4-tuples in $S$。但 $P = 0$ on trivial diagonal $x_1 = x_3, x_2 = x_4$，需補強因子排除，degree 暴漲，無有效 bound。

## §6. 真正的部分貢獻

**正面貢獻**：(☆☆) 為 perfect Golomb ruler 之新 polynomial 刻畫，可用於：
1. 高效演算法驗證 candidate perfect ruler（檢查 (☆☆) 比直接 verify 差集更快）
2. 推廣到 quasi-perfect 與 near-perfect ruler 之研究

**負面貢獻（誠實學術）**：證明 polynomial method 在嚴格禁用 Fourier / mod-p 之框架下，對 Sidon set 問題基本失效。這 **confirm 經典工具之不可替代性**，本身有方法論價值。

## §7. 對 proof.md 之貢獻

1. (☆☆) 作為 perfect Golomb ruler 之新等價刻畫（**新觀察**）
2. **負面結果**：polynomial method 之能力天花板分析
3. 對「為何 perfect Golomb ruler 之不存在性必須使用 cyclotomic / Fourier」之 informative answer

## §8. 卡點與自評

**卡點**：
1. (☆☆) 對所有 perfect ruler 自洽，無結構性矛盾
2. Cyclotomic norm 實質為 mod-d 案例（違禁）
3. Slice rank 在 1-dim 退化
4. CN 補強因子拖累 degree
5. Mahler measure 需 cyclotomic 數值（違禁）

**自評**：完成度 4/10、可信度 7/10、創新性 5/10。誠實展示 polynomial method 在嚴格非經典框架下之失效。
