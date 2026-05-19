# W80 Raw — Topological Data Analysis / Persistent Homology

sub-agent ID: a2a2745839c2a9f01

## 核心 finding (negative + ontological mismatch identification)

**TDA fundamentally cannot detect Sidon condition** — TDA designed for geometric shape (clusters/loops/voids), Sidon is additive equation $a+b=c+d$. **Ontological mismatch**.

## Concrete results

### 1-dim Vietoris-Rips persistence

對 1-dim point cloud (Bauer-Edelsbrunner 2017): $H_1 \equiv 0$.

Sidon PD reduces to $H_0$ persistence with $k-1$ finite deaths summing to $N$ (MST = sorted gaps). **No more information than $|S| - 1$ deaths**.

Best derivable bound: $\binom{k}{2} \le N$ → $k \le \sqrt{2N}$. **WORSE than Lindström** $\sqrt N + N^{1/4}$.

### Higher-dim polynomial embedding

$\phi(s) = (s, s^2, s^3)$: pairwise distance
$$\|\phi(s_i) - \phi(s_j)\|^2 = \delta^2[1 + (s_i+s_j)^2 + (s_i^2+s_is_j+s_j^2)^2]$$
**Automatically distinct** for $i \ne j$ — embedding **erases Sidon specialty**.

### 4-tuple defect filtration

For Sidon $S$: $K_\epsilon(S)$ never gets 4-simplex (Sidon forbids). Filtration topology trivially constant. **No information**.

### Configuration space $\Sigma_N$

$\Sigma_N = $ simplicial complex of Sidon subsets. $\dim \Sigma_N = F_2(N) - 1$.

- Mayer-Vietoris simple cover fails (cross-boundary simplices missed)
- Nerve cover by stars → nerve = $\Sigma_N$ self-referential
- Sheaf cohomology / discrete Morse: critical cells $\ge$ Betti, but $\le$ Sidon count = self-referential

### Root cause

TDA invariants are **topological** (clusters, loops, voids). Sidon is **algebraic** (sum equation non-solution). These are **fundamentally orthogonal**.

Lindström proof uses $T_2 = \sum r(n)^2$ via Cauchy-Schwarz — $L^2$-analytic, **no topological surrogate**.

## Bound comparison

| Approach | Bound |
|----------|-------|
| Lindström (forbidden) | $\sqrt N + N^{1/4} + 1$ |
| TDA best | $\sqrt{2N}$ (worse) |
| Trivial | $\sqrt{2N + 1}$ |

TDA gives **worse-than-trivial** bound.

## No theorem candidate

All 6 sub-approaches dead end. No improvement, no novel theorem (even modest).

## 自評

- 完成度 9/10
- 可信度 9/10
- 創新 5/10 (ontological mismatch identification)
- **重要性 5/10**: rigorously rules out TDA angle; future research needn't repeat
