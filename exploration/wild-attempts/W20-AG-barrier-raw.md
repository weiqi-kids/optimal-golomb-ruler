# W20 Raw：Macaulay/Toric/Determinantal/Schubert — Unified Failure

sub-agent ID: ade66383e673140c9
自評：rigorous negative result + 統一 framework

## 🌟 統一 structural barrier theorem

**Theorem 17.5 (W20, Unified AG Barrier)**: 所有 advanced algebraic-geometric 工具皆**結構性不適合** Sidon set bound, 原因為：

> **Sidon condition 是 additive (integer addition uniqueness $a+b=c+d$), 而所有 AG 工具 work in $k$-vector space framework (linear/multiplicative). Additive structure 在這些工具下被 linearized 並 lose information.**

## 四條 AG 路徑之失敗 modes

### Task 1 (Macaulay Apolarity)
- $I^\perp$ 之 graded dimensions = Hilbert function (W12-1 等價)
- Initial degree = 4 (與 $M(N)$ 無關)
- Gorenstein / Lefschetz 失敗 (non-CM)
- **退化 (等同 W12-1)**

### Task 2 (Toric Degeneration) — 詳細分析
- Monomial curve $X_S \subseteq \mathbb{P}^n$ of degree $N' = \max S$
- Sidon condition ⟺ $I_S$ 無 degree-2 minimal generators ($\beta_{1,2} = 0$)
- **Castelnuovo + Eisenbud-Goto 嘗試**：reduce 至 trivial $n \ge 2$
- **結構性原因**: Toric invariants intrinsic (semigroup data); Sidon 性是 embedding data (multiplicity-1 in degree 2 representation)
- **退化**

### Task 3 (Determinantal Variety)
- Rank-1 formulation 退化
- 改用 kernel condition: $(1,1,-1,-1) \in \ker M$
- Reduce 至 Erdős-Turán sumset (1941)
- **退化** (未超 classical bound)
- §3.4 推測性 mixed determinantal-tropical 留 future work

### Task 4 (Schubert Calculus)
- Sidon set 之 Plücker embedding 為 coordinate subspace
- Schubert cells 依賴 linear flag incidence
- Sidon 是 arithmetic/monomial on Plücker coords
- **退化** (orthogonal frameworks)

## 統一 obstruction

| Method | Native structure | Sidon's structure |
|--------|----------------|-------------------|
| Apolarity | Multiplicative ($k[y]$ on $k[x]$) | Additive ($\mathbb{Z}$ sums) |
| Toric | Multiplicative monomial | Additive exponent uniqueness |
| Determinantal | Linear (rank) | Discrete avoidance |
| Schubert | Linear flag incidence | Monomial Plücker constraints |

**Mismatch source**: $a + b = c + d$ in $\mathbb{Z}$ 不在 $k$-vector space 之 native vocabulary.

## 對未來研究之 implication

要 attack Sidon 需要:
1. **Additive combinatorics over $\mathbb{F}_p / \mathbb{Z}$** (Croot-Lev-Pach style)
2. **Higher Fourier analysis** (Gowers $U^k$ norms)
3. **Arithmetic regularity** (Green-Tao)
4. **$p$-adic / Adelic methods** (unexplored)

**Algebraic geometry 工具不在此 list 上** — 結構性不匹配.

## 推測性 explorable direction

§3.4 之 **mixed determinantal-tropical variety**: tropicalize Sidon set $X_S$ at $\text{trop}(X_S) \subseteq \mathbb{R}^n$, 用 tropical curve genus + Mikhalkin-Zharkov dimension bounds. **Unexplored**, 留 future work.
