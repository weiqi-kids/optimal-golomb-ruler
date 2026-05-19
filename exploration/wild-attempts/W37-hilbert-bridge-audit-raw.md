# W37 Raw — Hilbert Scheme Bridge Audit (under √ε exponent)

sub-agent ID: a24d8a824a0bc51a4

## 核心結論

**Hilbert scheme bridge (W30) definitively fails to attack Theorem 17.5 under corrected $\sqrt{\epsilon}$ exponent.**

- Bridge is **conceptual reframing**, not **substantive attack**
- Best-case Sidon bound from bridge: $|S| \le \sqrt{N} + C N^{1/4} \sqrt{\epsilon}$ → **reduces to Lindström (1969)** (no improvement)
- Theorem 17.5 AG barrier **remains intact**

## W30 之 technical errors identified

### Error 1 — Tangent space confusion

W30 wrote: $T_{[L]} \mathrm{Hilb} = H^0(\mathbb{P}^1, N_{\mathbb{P}^1/\mathbb{P}^2}) = H^0(\mathbb{P}^1, \mathcal{O}(1)) = k^2$.

**This is wrong** — confuses two different Hilbert schemes:
- $\mathrm{Hilb}^1(\text{lines in } \mathbb{P}^2)$: dim 2, $T = k^2$
- $\mathrm{Hilb}^{q+1}(\mathbb{P}^2)$ (0-dim length-$(q+1)$ subschemes): dim $2(q+1)$, $T = \bigoplus T_{p_i} \mathbb{P}^2$, dim $2(q+1)$

W30 似乎想用 latter (0-dim) but quote formula 屬於 former (lines).

### Error 2 — Spectrum to Hilbert metric translation

No canonical map $\Phi: \{\text{Sidon sets}\} \to \mathrm{Hilb}^{q+1}(\mathbb{P}^2)$. Even if defined, no theorem 把 $W_1$ Wasserstein on spectrum bound 翻譯到 Hilbert scheme metric bound.

### Error 3 — "Sidon locus" 不存在

Sidon condition (additive in $\mathbb{Z}/N$) **不是** algebraic condition on $\mathrm{Hilb}^{q+1}(\mathbb{P}^2)$ (因 $\mathbb{P}^2$ multiplicative structure $\mathrm{Pic}(\mathbb{P}^2) = \mathbb{Z}$ trivial). 所以無法 phrase Sidon-count as algebraic intersection / cohomology problem.

## Best case analysis

假設 bridge 全部 work:
- $|S| \le \sqrt{N} (1 + C\sqrt{\epsilon})$
- $\sqrt{\epsilon} \le 1$ always
- ⟹ $|S| \le \sqrt{N} + C \cdot N^{1/4}$ = **Lindström 1969 unconditional bound**
- **NO improvement** over 50-year-old result

## 3 alternative AG bridges 也 fail

| Approach | Promising under $\sqrt{\epsilon}$? | Obstruction |
|----------|----------------------------------|-------------|
| Hilbert scheme bridge | ✗ | No canonical Sidon → Hilb map |
| $\mathbb{F}_1$-zeta | ✗ | Sidon not naturally $\mathbb{F}_1$-geometric |
| Arithmetic QFT | ✗ | Sidon not natural QFT correlation |

**Common fundamental obstruction**: Sidon = $\mathbb{Z}/N$ additive condition. AG tools work for $\mathbb{F}_q$-multiplicative/Galois data. No algebraic morphism preserves Sidon information.

## Theorem 17.5 status

**STANDING, strengthened by W37 audit.**

W30's bridge proposal does not weaken Theorem 17.5's AG barrier — barrier remains fully intact.

## 建議

1. **Remove Conjecture 20.2'** from active proposals (already corrected by W34 to $\sqrt{\epsilon}$, but $\sqrt{\epsilon}$ still gives no new bound)
2. **Reframe W30 bridge** as "conceptual reframing, not substantive attack"
3. **Don't pursue Hilbert scheme / $\mathbb{F}_1$ / AQFT for Sidon** — all suffer same additive/multiplicative mismatch
4. **For future research**: try non-AG attacks (Tao-Vu entropic, polynomial method, probabilistic)

## 自評

- 完成度 9/10 (audit complete, alternatives surveyed)
- 可信度 9/10 (technical errors in W30 explicit, bridge failure rigorously argued)
- 創新 4/10 (mostly negative finding)
- **重要性 9/10**: avoids false promise of AG bridge approach
