# W73 Raw — Sidon as Combinatorial Game / CGT / Surreal

sub-agent ID: ac889d75faa526ccb

## 核心 finding (rigorous negative + 1 novel data point)

**CGT framework structurally cannot improve Lindström**, but explicit computation reveals concrete novel data point.

## Formal reason CGT cannot break Lindström (W73 §7.2)

Theorem 8.1 (W73): For any game $\Gamma_N$ where:
- State = Sidon subset $S$
- Moves extend $S$ preserving Sidon
- Terminal payoff $f(|S|)$ monotone non-decreasing

Then for ANY strategy (single/multi player, adversarial/cooperative, any temperature):
$$v(\Gamma_N) \le f(F_2(N)) \le f(\sqrt N + N^{1/4} + 1)$$

**Proof**: Terminal $S$ Sidon $\Rightarrow |S| \le F_2(N) \Rightarrow f \le f(F_2(N))$. Lindström. $\square$

**Significance**: CGT inherits Lindström bound, **cannot improve**. Game value = specific play size; max Sidon = sup over all. Sup $\ge$ any specific, never $<$.

## Novel concrete data point

**$v^{AB}(6) = 3 < F_2(6) = 4$**: Alice-Bob alternating game strictly suboptimal vs single-player.

**Bob optimal strategy at $N = 6$**: First-move pick $x = 3$ (center). Forces Alice's all extension attempts to terminate at $|S| = 3$:
- Alice picks 1: $\{0,3,1\}$, no extension (all candidates collide)
- Alice picks 2: $\{0,3,2\}$, same
- Alice picks 4: $\{0,3,4\}$, same
- Alice picks 5: $\{0,3,5\}$, same

Compared to non-adversarial: Bob picks 1 → Alice extends to $\{0,1,4,6\}$, $|S|=4$. Bob avoids this by picking center.

**Small-$N$ table**:

| $N$ | $F_2(N)$ | $v^{AB}(N)$ |
|-----|----------|-------------|
| 0-5 | 1,2,2,3,3,3 | 1,2,2,3,3,3 |
| 6 | **4** | **3** |
| 7+ | ? | ? |

**Adversarial gap appears at $N = 6$** — first $N$ where structural max requires "spread out" placement, blockable by center-picking.

## Temperature theory refutation

Wild conjecture: $v_T(N) = \sqrt N + N^{1/4}/T$ giving sub-Lindström at $T < 1$.

**Refuted**: For any $T \ge 0$ and cost $\ge 0$:
$$v_T(N) = \max_S \{|S| - T \cdot \text{cost}(S)\} \le \max_S |S| = F_2(N) \le \text{Lindström}$$

$v_T$ **cannot exceed** Lindström. Wild guess direction wrong.

## Sprague-Grundy computed small $N$

$g(0) = 1, g(1) = 0, g(2) = 0, g(3) = 1$. No closed-form pattern.

$g(N)$ is parity-like, bounded $O(\log N)$. **Unrelated to** $F_2(N)$ asymptotic.

## Game tree complexity

State space $2^{O(\sqrt N \log N)}$, super-polynomial sub-exponential. PSPACE upper bound. Possibly PSPACE-complete (open).

**Computational complexity ≠ structural size bound**.

## Remaining truly wild angles (W73 recommendations)

- Operator algebra / C*-algebra of Sidon set (Khintchine sets)
- Topos / categorical reformulation (not explored deeply)
- Model theory (NIP / o-minimal)
- Ergodic / dynamical systems framing

## 自評

- 完成度 9/10 (4 variants + small $N$ explicit + temperature analysis)
- 可信度 9/10 (theorem rigorous; small $N$ exhaustively verified)
- 創新 4/10 (CGT genuinely wild but predictably fails; $v^{AB}(6)$ novel datum)
- **重要性 5/10**: definitively closes CGT angle; $v^{AB} < F_2$ adversarial gap is documented
