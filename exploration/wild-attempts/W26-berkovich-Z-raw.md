# W26 Raw — Berkovich Analytic Space over $\mathbb{Z}$（Poineau-Lemanissier）

sub-agent ID: ad93fe9332d078af7
任務：speculative 探索 Berkovich-over-$\mathbb{Z}$ 作為 Sidon 攻擊框架。

## 主要結果（負面結論）

### Setup (Poineau established)

$X^{\mathrm{an}}_\mathbb{Z} = \mathcal{M}(\mathbb{Z}[x])$ as bounded multiplicative seminorms is well-defined. Base $\mathcal{M}(\mathbb{Z})$ 形成 branched tree: 1 archimedean branch + 1 branch per prime.

### Sidon embedding

每個 $s \in S$ 給 evaluation seminorm at each place. Archimedean: classical Sidon. $p$-adic: $|s|_p = p^{-v_p(s)}$.

### 關鍵負面 Proposition 3.2

$S$ Sidon in $\mathbb{Z}$ 不 imply $\bar S_p := S \mod p$ Sidon in $\mathbb{Z}/p$.

**Counterexample**: $S = \{1, 2, 5, 11\}$ (Sidon), $\bar S_7 = \{1, 2, 5, 4\}$, sums mod 7: $1+5 \equiv 2+4 \equiv 6$, 不 Sidon.

### Adelic product formula 之失敗

$\prod_v |s|_v = 1$ for $s \in \mathbb{Q}^*$. **這是 multiplicative 結構**, 但 Sidon 是 **additive**. Fundamental mismatch.

### 三大 obstacle

1. **Archimedean dominance**: $|s|_p \le 1$ uniformly for $s \in \mathbb{Z}_{>0}$, no spread.
2. **Multiplicative vs additive mismatch**: Adelic 結構 multiplicative, Sidon 結構 additive.
3. **No Sidon sheaf**: 不存在 known sheaf on $X^{\mathrm{an}}_\mathbb{Z}$ controlling Sidon-ness.

### Concrete partial bound (rigorously weak)

**Theorem 9.1**. $S \subset [1, N]$ Sidon $\Rightarrow$ $|S| \le 2\sqrt{N+1}$.

證明: 取 prime $p \in (2N, 4N]$. Mod $p$ no wrap-around, 故 $E_p(S) = E_\infty(S) = 2n^2 - n$. By Cauchy-Schwarz $E_p \ge n^4/p$, 得 $n^2 \le 2p < 8N$.

**Strictly worse than Lindström** ($\sqrt{N} + N^{1/4}$). 此 framework **無法改進 leading constant**.

### Verdict

Berkovich-over-$\mathbb{Z}$ **不 productively attack** Sidon。建議 redirect to:
- Bourgain-Demeter $\ell^2$-decoupling restriction estimates
- Combinatorial Nullstellensatz (Alon)
- Tropical schemes (Maclagan-Rincón)

## 自評

- Speculation 7-8/10 overall
- Rigor 6/10 (negative result rigorous, framework rigor 2/10)
- 創新 4/10 (negative result identifying obstruction is valuable)
