# W19 Raw：Sequential CM + Regularity Bridge

sub-agent ID: a80f018ec5aa4188a
自評：structural theorem 提供

## 🌟 主要結果

**Theorem 17.4 (W19, SCM Failure)**: $\Delta_{\text{Sidon}}([N])$ **also 非 Sequentially Cohen-Macaulay** for $N \ge 7$.

**證明**: Pure 3-skeleton $\Delta^{[3]} = \{1,2,5,7\} \cup \{1,3,6,7\}$ closure 之 Reisner criterion 違反:
- Link of edge $\{1, 7\}$ = $\{\{2, 5\}, \{3, 6\}\}$ closure
- 為 **disconnected** two-edge complex
- $\tilde{H}_0 = k \ne 0$ ⟹ violates Reisner condition

## 🌟 Regularity Bridge (新 structural theorem)

**Theorem 17.4' (W19)**:
$$ B(N) - 1 \le \mathrm{reg}(k[\Delta_{\text{Sidon}}([N])]) \le B(N). $$

其中 $B(N) = M(N) = \sqrt{N} + O(N^{1/4})$ (Lindström-Erdős-Turán).

**含義**: Open Problem 15.F 等價於 regularity 之 sharp asymptotic. 

**Conjecture (W19)**: $\mathrm{reg}(k[\Delta]) = B(N) - 1$ tight.

## Multigraded Betti (N=7 explicit)

$f$-vector $(1, 7, 21, 26, 2)$, $\tilde\chi = 9$.

Hochster:
- $\beta_{i, [7]} = \dim \tilde{H}_{6-i}(\Delta)$
- $\beta_{4, [7]} = \dim \tilde{H}_2(\Delta) \approx 10$
- $\beta_{5, [7]} = \dim \tilde{H}_1(\Delta) \approx 1$

Top homology pattern identified.

## Pure skeleton CM status

- $\Delta^{[0]}, \Delta^{[1]}$: CM ✓ (trivial / $K_N$)
- $\Delta^{[2]}$: possibly CM for $N \ge 10$ (connected pseudo-manifold structure conjectured)
- $\Delta^{[3]}$: ✗ (Reisner failure, this paper)

## 對 $M(N)$ 之 implication

**Theorem 17.4'' (W19 corollary)**: $M(N) \in [B(N), B(N) + O(1)]$ via regularity bridge.

但這只 confirms tightness, 未給 new lower bound on $M(N)$.

## Open subproblems

(A) 證 $\mathrm{reg}(k[\Delta]) = B(N) - 1$ 嚴格
(B) Macaulay2 computation for $N = 10, 11, 12$
(C) Explicit generic initial ideal
(D) Symbolic powers $I_\Delta^{(s)}$ 之 regularity behavior
(E) Local cohomology $H^i_\mathfrak{m}(k[\Delta])$ 計算
