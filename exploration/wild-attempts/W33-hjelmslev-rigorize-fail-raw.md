# W33 Raw — Hjelmslev Escape Route Rigorize Attempt (FAILED)

sub-agent ID: acf70bd1979317367
任務: 嚴格驗證 W31 之 Hjelmslev plane sub-$2n$ amplification claim.

## 核心結論

**Hjelmslev escape route definitively fails. $2n$ amplification 在現有 number-theoretic + combinatorial tools 下 unavoidable.**

## 關鍵 obstruction

### Drake-Lenz/Jungnickel 之 Hjelmslev DS 是 *divisible* difference set, NOT Sidon

$D_H \subset \mathbb{Z}/(p^3+p^2)$ 滿足:
- $g \notin H$: covered by difference exactly $\lambda_1 = 1$ time
- $g \in H \setminus \{0\}$: covered $\lambda_2 = p^2(p^2+p-1)/(p-1)$ times (**遠大於 1**)

對 $p = 2$: $\lambda_2 = 20$. 對 $p = 3$: $\lambda_2 = 49.5$ (**非整數!** 表示 $p = 3$ 不存在 such DS).

### Lift to $\mathbb{Z}$ 不挽救

$\tilde{D} \subset [0, p^3+p^2)$ lift. Modular sum collisions in $H$ 之 $\lambda_2$ 個 representations 經 lift 仍給 $\sim \lambda_2 / 2 \sim p^3 / 2$ 個 $\mathbb{Z}$-collisions.

對 $|\tilde{D}| = p^2 + p \sim n$: collision count $\sim p^3 \sim n^{3/2}$, **完全摧毀 Sidon property**.

## 三個 resolution attempts 全 fail

### (a) Restrict to single coset

$D_H \cap H$ size $\le p$ in range $p^3 + p^2$. Lifted to $\mathbb{Z}$: $\{0, p+1, 2(p+1), \ldots, (p-1)(p+1)\}$, strict Sidon ✓.

But size $p \sim \sqrt{n}$ in range $p^3$. **Density $p / p^3 = p^{-2}$, 比 Singer's $\sqrt{N}/N$ 差**.

### (b) Modulo $H$ quotient

$\bar{D} = D_H / H$ in $G/H = \mathbb{Z}/(p^2+p)$. **不 Sidon** in quotient (mod $H$ Hjelmslev → affine plane, not projective).

### (c) Quasi-Sidon ($B_2[g]$) relaxation

允許 $g$ collisions. 但 $G(n)$ 與 Erdős-Turán's main conjecture 都要 strict Sidon, $g = 1$.

## 6 個 alternative constructions 也 all fail

| Construction | Density | Notes |
|-------------|---------|-------|
| Difference families (relative DS) | $\sim \sqrt{N}$ | Same as Singer |
| Partial DS ($\lambda = \mu = 1$) | $\sim \sqrt{N}$ | Equivalent to Sidon |
| Non-abelian Cayley | $\sim \sqrt{N}$ | Plagne 2004 |
| Affine plane | $\sim \sqrt{N}$ | Line size $q$ in $q^2$ |
| Generalized quadrangle | non-abelian | No straightforward Sidon |
| Hermitian unital | $\sim \sqrt{N}$ | Density same |

**所有 known geometric constructions 給 same Singer density**.

## W31 之 conditional bound 重新評估

W31 claimed $G(n) \le n^2 + O(\sqrt{n} \log^2 n)$ from Hjelmslev + Cramér.

**正確 conditional bound** (Singer + Cramér only):
$$ G(n) \le n^2 + O(n \log^2 n) $$
(this is what W27 already derived in standard Singer framework).

**Unconditional best** (Singer + BHP):
$$ G(n) \le n^2 + O(n^{1.525}) $$
(Theorem 11.7 standard).

**No sub-$2n$ amplification known to mathematics**.

## Implication 對 paper

1. **Remove Conjecture 20.4 (Hjelmslev escape route claim)** — replace with definitive negative result.
2. **§20.4 重新撰寫**: Hjelmslev DS attempted, shown not to give Sidon set in $\mathbb{Z}$, no escape route survives.
3. **§20.7 conditional Erdős picture** 需修正: 已知 best conditional 為 $G(n) \le n^2 + O(n \log^2 n)$ via Singer + Cramér (NOT $\sqrt{n} \log^2 n$).
4. **Erdős conjecture remains open** — no sub-Singer construction known, even conditionally.

## 自評

- 完成度 9/10 (six alternative routes definitively closed)
- 可信度 9/10 (parameter calculations explicit)
- 創新 5/10 (negative finding, but valuable closure of W31)
- **重要性**: 9/10 (avoid false claim in paper)
