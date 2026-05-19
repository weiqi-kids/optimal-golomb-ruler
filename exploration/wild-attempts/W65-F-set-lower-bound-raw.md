# W65 Raw — F(S) Lower Bound Rigorization Attempt

sub-agent ID: aabf7458b0bc32ecd

## 核心 finding (negative — Plan I dead end identified)

**W63 之 "50% density barrier" rigorize 後 等價 Lindström itself**, no new theorem.

## Key results

### 1. Trivial lower bound (only achievable)
$|F(S)| \ge |S - S| = n^2 - n + 1$ (WLOG $0 \in S$, take $s_2 = 0$).

### 2. Stronger bounds fail

- $|F(S)| \ge cN$ for $c > 1$ uniformly: **FALSE** (compact Sidon counterexample)
- Singer $S_q$ 達 $|F(S_q)| \approx 2N$, **NOT $3N$** as W63 implied
- W63 之 "saturate 3N" claim **incorrect** for Singer family

### 3. Energy bound $E_3$

$E_3(S) = \Theta(n^4)$ for Singer (達 trivial bound).
Cauchy-Schwarz gives $|F(S)| \ge n^6/E_3 \ge n^2 = N$ — only recovers trivial.

### 4. Reduction to Lindström

> "Extension in $[0, N]$ impossible" $\iff$ "$G(n+1) > N$" $\iff$ Lindström-type tightness

W63 之 probability $2^{-\sqrt N}$ heuristic 之 strength 全來自 ambient restriction $[0, N]$. Relax to $[0, N + 2\sqrt N]$ → Singer 直接 give extension, probability 不再 small.

## Verdict

**Plan I (W65 angle) dead end**. 50% density barrier 是 Lindström 換個說法, no substantive new content.

## Singer explicit (q=7)

$S_7 = \{0, 1, 3, 13, 32, 36, 43, 52\}$ in $[0, 56]$:
- $N = 56$, $n = 8$
- $|F(S_7)| \approx 100$-$130$ (heuristic, not brute-force)
- Ratio $|F|/N \approx 2$, not 3

## Implication

Plan I 主要 angle 確認 dead end. 但:
- W66 之 Singer-specific extension (integer level) 仍可能 give 不同結論
- W67 之 Lindström constant fitting (1.3 vs 2) 可能 give substantive theorem

## 自評

- 完成度 8/10
- 可信度 8/10 (Lindström equivalence solid; Singer numeric heuristic OK)
- 創新 2/10 (negative reduction)
- **重要性 5/10**: closes false avenue, redirects effort
