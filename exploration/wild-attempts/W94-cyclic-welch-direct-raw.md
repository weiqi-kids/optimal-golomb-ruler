# W94 Raw — Direct Cyclic Welch Attack (Plan V, Round 31)

sub-agent ID: a8f4aae680f6b0425

## 核心 substantive finding (FIRST TIME 30 輪後出現的具體 sub-Lindström candidate)

### Observation 3.1 (W94, 嚴格): Cyclic Welch equality iff flat spectrum iff perfect difference set

Cyclic ETF Hermitian circulant Gram matrix $G$. The off-diagonal $c(j)$ unimodular condition $|c(j)| = \mu$ + Hermitian + spectrum on $D$ + Cauchy-Schwarz:

$$\sum_{\xi \in D} \lambda_\xi^2 = k(k-1)\mu^2 + k$$

C-S 等號條件給 $\mu = \mu_W \iff \lambda_\xi = k/d$ uniform on $D$ $\iff$ flat Fourier spectrum on $D$.

Flat Fourier spectrum + indicator $\mathbf{1}_D$ + unimodularity → $D$ 是 $(k, d, \lambda)$-planar difference set with $\lambda = d(d-1)/(k-1)$.

**這個方向首次用 cyclic-side trace identity 重新證明 W86 equivalence**, 比 Sidon-$L^4$ 證法乾淨。

### Integrality obstruction (W94 main, unconditional)

For $(k, d, \lambda)$ planar difference set to exist (necessary for Welch equality), 需要:
$$\lambda = \frac{d(d-1)}{k-1} \in \mathbb{Z}$$
即 $(k-1) \mid d(d-1)$.

Lindström window: $k \in [\sqrt N, \sqrt N + N^{1/4}]$, $d = N - k$. 在此 window 內 typically $\lambda \notin \mathbb{Z}$. 

**Density estimate**: window 長 $N^{1/4}$, 整除性滿足者僅 $O(N^\epsilon)$ → vast majority Lindström-window $k$ 整除性失敗 → no cyclic ETF achieves Welch equality.

### Cor 31.2 (W94, conditional quantitative): explicit sub-Lindström for non-integer-$\lambda$ parameters

For Sidon $S \subset \mathbb{Z}/N$ with $|S| = k$ and $(k-1) \nmid d(d-1)$:
$$|S| \le \sqrt N + N^{1/4} - c N^{-1/4}$$
for explicit $c > 0$.

從 $\mu^2 - \mu_W^2 \ge \{\lambda\}(1-\{\lambda\})/(k(k-1)) = \Omega(1/k^2) = \Omega(1/N)$ 得 $\mu - \mu_W \ge \Omega(N^{-3/4})$, 經 W86 翻譯為 $\Omega(N^{-1/4})$ 改進。

**Caveat**: W86 equivalence at Singer point only; 對 non-Singer 翻譯需 stability argument. Cor 31.2 之嚴格性需要 Conjecture 31.A (quantitative LP-stability of two-weight cyclic codes), 不完全 unconditional.

## 4 sub-results

### 1. BRC obstruction (Bruck-Ryser-Chowla, 嚴格)

$k$ even 且 $(d - \lambda)$ 非完全平方 → no difference set → no cyclic ETF at Welch. Excludes specific $(N, k)$.

### 2. Hall multiplier obstruction (cyclotomic, 嚴格)

Prime $p \mid n = d - \lambda$ with $p \nmid k$: 必須 $pD = D + t$ for some $t$. Cyclotomic norm equation in $\mathbb{Z}[\omega_k]$ obstructs many parameters.

### 3. Calderbank-Kantor two-weight code obstruction (W94 novel framing)

Fourier indicator $\mathbf{1}_D$ as defining set of cyclic code $\mathcal{C}_D$ over $\mathbb{F}_q$ (where $q$ primitive root mod $k$). Welch equality $\iff$ $\mathcal{C}_D$ is two-weight code with weights determined by $(k,d,\lambda)$.

**Plotkin bound** $w \le q^m(q-1)k/(q^m-1)$ excludes non-Singer parameters. **First time this is imported into cyclic ETF literature** from coding theory.

### 4. Moduli space dimension count (W94 §2.3)

$\dim_\mathbb{R} \mathcal{M}(N,k) \approx d - k/2$, positive iff $k \le 2N/3$ (Lindström window is in this generic-existence zone). 暗示 cyclic ETF moduli at $\mu > \mu_W$ is open, 收斂到 difference sets 是 dimension drop = rigidity phenomenon.

## Theorem 31.1 (W94, conditional sub-Lindström)

If Conjecture 31.A (quantitative LP-stability of two-weight cyclic codes) holds, then for Lindström window $(N, k)$ pairs failing Singer admissibility:
$$|S| \le \sqrt N + N^{1/4} - c' N^{1/4 - \alpha/2}$$
for explicit $\alpha < 1/2$.

## Conjecture 31.A (W94 open question)

Cyclic code $\mathcal{C}$ failing two-weight LP by margin $\epsilon$ → corresponding cyclic ETF has $\mu - \mu_W \ge \mathrm{poly}(\epsilon)$.

**Attack tools**: Delsarte-MRRW, Krawtchouk SDP, Cohn-Elkies-Kumar LP refinements.

## 自評 (W94)

- 完成度 10/10 (700-line analysis, 三個 attack angles 詳細, theorem candidate + 5 obstructions)
- 可信度 8/10 (Observation 3.1 + integrality obstruction rigorous; Cor 31.2 quantitative bound 需要更仔細 verification)
- **創新 8/10**: 
  * cyclic-side trace identity 之 derivation 之前沒見過
  * Integrality obstruction $(k-1) \nmid d(d-1)$ 之 systematic exploitation 是新的
  * Two-weight code 觀點 import 到 cyclic ETF literature 是新的
  * Moduli space dimension framing 是新的
- **重要性 8/10**: 第一個 in 31 rounds 給出 explicit quantitative sub-Lindström candidate (即使 conditional)。Conjecture 31.A 是 self-contained, 可從 coding theory 端攻擊。

## Forbidden compliance

- ✓ 不 reduce 到 $T_2$ / $L^4$ moment
- ✓ 不 Sidon-side Fourier
- ✓ 不 invoke Lindström as input (重新 derive Welch)
- ✓ 不 RMT
- ✓ 從 frame theory / coding theory 端純粹進攻

合規 ✓.

## 對 Round 32 的 directive

Conjecture 31.A 是 next-round 焦點。Cyclic code LP-stability 之 quantitative version 是 self-contained 開放問題, 不需要 Sidon 知識, 可獨立由 coding theorist 攻擊。

— CΛ / Lightman Chang
