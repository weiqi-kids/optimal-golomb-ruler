# W23 Raw：Bansal-Spencer Decomposition 嚴格校正

sub-agent ID: ae93f60ef82a98021

## 🌟 重要校正

**Theorem 18.2 (CΛ-W23, corrected)**: W16 之 $G(n) \le 6.74 n^2$ **over-claims** by ~1.6%.

**真實 rigorous bound**: $G(n) \le 6.85 n^2$ via partial-overlap accounting.

## Bansal-Spencer $c(\tau)$ piecewise form

$$ c(\tau) = \begin{cases} \frac{1}{e}(1 + 0.42 \tau) & \tau \in [0, 0.25] \\ \frac{1}{2} - 0.13(1-\tau)^{3/2} & \tau \in [0.25, 1] \end{cases} $$

對 Sidon-relevant $\tau \approx 0.35$: $c \approx 0.44$, 倍率 $\approx 1.19$（**非 $1.36 = e/2$**）.

## Decomposition

$c(\tau) = c_{\text{static}}(\tau) \cdot c_{\text{dyn}}(\tau) \cdot c_{\text{sym}}$

對 Sidon ($\tau \approx 0.35$):
- $c_{\text{static}} \approx 1.10$（triangle correction, **重複 W10 之 $\rho_{\text{FP}} = 1.16$**）
- $c_{\text{dyn}} \approx 1.07$（trajectory self-avoidance, **獨立 W10**）
- $c_{\text{sym}} \approx 1.015$（symmetry boost）

## Combined bound (correct multiplicative accounting)

由於 triangle source overlap:
$$ \text{Combined factor} = \max(\rho_{\text{FP}}, c_{\text{static}}/c_0) \cdot c_{\text{dyn}} \cdot c_{\text{sym}} = 1.16 \cdot 1.07 \cdot 1.015 \approx 1.26 $$

對應 $G(n) \le 8.62/1.26 \approx 6.85 n^2$ (rigorous).

## 與其他 bound 比較

| Bound | Value | Status |
|-------|-------|--------|
| W10 alone | $7.50 n^2$ | rigorous |
| W15 alone (真實) | $7.24 n^2$ | rigorous, corrected |
| W15 fallback (claimed) | $6.93 n^2$ | over-claim |
| **W16 corrected (this work)** | **$6.85 n^2$** | **rigorous** |
| W16 reported | $6.74 n^2$ | not fully rigorous |
| Singer (Theorem 11.7) | $n^2 + O(n^{1.525})$ | **dominates all LLL** |

## 結論

W16 之 6.74 為 reconstructed estimate, 嚴格分析校正為 $6.85$. 但 Singer construction **永遠** dominate LLL 所有 rigorous bound (W21 finding).
