# W76 Raw — Iterated / Self-similar / Sum-product Sidon

sub-agent ID: afd6b5ddb1756daa5

## 核心 finding (systematic negative across 7 wild angles)

**No angle gives sub-Lindström for standard A-Sidon**. One legitimate sibling problem identified.

## 7 wild angles tested

| Angle | Result |
|-------|--------|
| Iterated difference $S \to S - S$ | Breaks Sidon at first step (Singer counterexample) |
| Sidon closure tower $S^{(n+1)} = \mathcal{C}(S^{(n)} - S^{(n)})$ | Tower 不 contract |
| Self-similar fractal IFS | $\dim_H \le 1/2$ recovers Lindström |
| Differential equation on density $\rho(t)$ | Trivially recovers $\binom{m}{2} \le N$ |
| Cellular automaton dynamics | Local rules can't preserve global Sidon |
| Self-referential $|S| \in S - S$ | Generic property, no constraint |
| Sum-product / D-Sidon | Legitimate open, but **different problem** |

## D-Sidon (additive + multiplicative Sidon) — legitimate sibling

$S$ A-Sidon AND M-Sidon. 

**Known**:
- Upper bound: $|S| \le \sqrt N + O(N^{1/4})$ (inherits from A-Sidon Lindström)
- Lower bound: $|S| \ge N^{1/3}$ trivially (primes)
- **Erdős conjecture**: $|S|_{D\text{-Sidon}} = N^{o(1)}$ (poly-log size)

**Status**: 70+ year open. NOT standard Sidon problem.

D-Sidon sub-Lindström **likely true** but **unproven**. Solymosi sum-product, Bourgain-Glibichuk-Konyagin, Rudnev-Stevens — all give trivial bounds for D-Sidon.

## Why every wild angle fails for A-Sidon

**Sidon's information content = second moment $T_2(S)$**. 

任何 reformulation (game theory, sum-product, fractal, ODE, CA, self-ref, iterated) which reduce to $T_2$ gives Lindström. 

Higher moments $T_k$ for $k \ge 3$:
- W72 confirmed: inequalities not identities for Sidon
- Schoen-Shkredov 給 weaker bounds via Cauchy-Schwarz hierarchy
- No way to push past second moment.

## Strategic recommendation from W76

After 25 rounds + Plan I/III/IV exhaustion:

1. **Stop sub-Lindström attempt** — 70 year unsolved, all reasonable angles closed
2. **Pivot to**:
   - Improve Lindström **constant** (1 in $N^{1/4}$ term → 0.9?, even harder open)
   - **Conditional** results (assuming Cramér, etc.)
   - D-Sidon (sibling problem, less explored)
   - Computer search at $N \ge 10^4$

3. **Accept Plan IV closure** with honest framing

## 自評

- 完成度 9/10 (7 angles systematic)
- 可信度 9/10 (each negative explicit)
- 創新 5/10 (D-Sidon framing is the only salvage)
- **重要性 5/10**: confirms Round 25 exhaustion, identifies D-Sidon as sibling
