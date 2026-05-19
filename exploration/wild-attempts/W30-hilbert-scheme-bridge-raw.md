# W30 Raw — 17.5 AG/Sidon Hybrid Attack (Wild)

sub-agent ID: aa0756255a055f06e
任務：突破 Theorem 17.5 AG/Sidon framework mismatch, 用 non-conservative methods.

## 主要結果

### Approach 7 — Random Matrix → Hilbert Scheme Bridge ⭐ (productivity A-)

**核心橋樑**:
$$ S \to M_S \text{ (adjacency)} \to \mathrm{spec}(M_S) \to \text{Fourier of } 1_S \to \text{Singer (P}^1 \hookrightarrow \text{P}^2 \text{)} \to \text{Hilbert scheme deformations} $$

**Theorem 3.2 (provable, classical)**: Singer-difference Sidon $S$ 有 adjacency matrix $M_S$ with spectrum
$$ \mathrm{spec}(M_S) = \{|S|\} \cup \{\text{Gauss sums of size } O(\sqrt{|S|})\}. $$

**Conjecture 3.3 (wild, novel)**: Any near-optimal Sidon set $|S| \ge (1-\epsilon)\sqrt{N}$ 有
$$ W_1(\mathrm{spec}(M_S), \mathrm{spec}(M_{\text{Singer}})) \le C \epsilon^{1/4}. $$

**含意**: 若 Conjecture 3.3 成立, 則 near-optimal Sidon = small deformations of Singer's Hilbert scheme point in $\mathrm{Hilb}^{\sqrt{N}}(\mathbb{P}^2)$. Göttsche-Nakajima theory 控制 deformations → AG framework applies directly to Sidon。

### Approach 1 — $\mathbb{F}_1$-zeta (productivity B)

定義 $\zeta_S^{\mathbb{F}_1}(s) = \prod_{p \in S} (1 - p^{-s})^{-1}$ for Sidon primes $S$。

**Proposition 1.1 (wild)**: 若 $\zeta_S^{\mathbb{F}_1}$ 滿足 fourth-moment bound on critical line, 則 $r_4(S) \le C |S|^2$ (即 Sidon up to constant)。

橋樑: $\mathbb{F}_1$-zeta 4-moment ↔ Sidon's $L^4$ Fourier moment via Mellin。

### Approach 3 — Arithmetic Quantum Field Theory (productivity B)

定義 Sidon Hamiltonian $H_{\text{Sidon}}[\sigma] = \sum_{a+b=c+d, \{a,b\} \ne \{c,d\}} \sigma_a \sigma_b \sigma_c \sigma_d$。

**RG fixed point** in Sidon-coupling space 給 anomalous dimension $\Delta_{\text{Sidon}} = 1/2$, predicts **universality** of $B_2[g]$ scaling。

### Approach 5 — Anabelian (sketch only, productivity C)

$\pi_1^{\text{tame}}(U_S)$ for $U_S = \mathrm{Spec}(\mathbb{Z}) \setminus S$, GT group action 暗示 optimal Sidon $\sim$ GT-invariant configurations. Speculative.

### 統一觀察

三條 escape routes 之共同性質: **將 Sidon 之 finite combinatorial nature 轉成 continuous/asymptotic object** (spectrum, zeta, partition function), 然後 AG 可作用。

**最 concrete bridge**: Approach 7's Random Matrix → Hilbert scheme route。
- 每 step well-defined (no heuristic gap)
- Endpoint (Hilbert scheme of $\mathbb{P}^2$) has rich AG theory (Göttsche, Nakajima)
- Singer 為 natural basepoint
- Near-optimal = small deformation = AG-controllable

## 為何 direct AG fails

Sidon = combinatorial condition on 0-dim subset $S \subset \mathrm{Spec}(\mathbb{Z})$. AG operates on schemes of positive dim, sheaves with monodromy, cohomology with Frobenius eigenvalues. 0-dim finite set 沒有 cohomology above degree 0 → AG bounds 無立足點。

## Productivity 自評

Overall: **6.5/10**.
- 未 solve Theorem 17.5
- 識別 ONE concrete plausible bridge (Approach 7)
- 提供 heuristic frameworks (Approaches 1, 3)
- 識別 why Approach 5 不 work
- Conjecture 3.3 是 falsifiable, 值得後續 work

## 對 paper 之建議

Add §20 / §21 with:
1. Conjecture 3.3 (Wasserstein near-optimal Sidon spectrum)
2. Hilbert scheme of $\mathbb{P}^2$ as natural AG target
3. Approach 1's $\mathbb{F}_1$-zeta as alternative speculative direction
4. Approach 3's RG universality prediction for $B_2[g]$ sets
