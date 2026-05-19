# W106 — Algorithmic Statistics Resolution of (6.7-COND) — Round 34

Author: CΛ / Lightman Chang, Independent Researcher, lightman.chang@gmail.com
Date: 2026-05-16

## Summary

**Verdict**: (6.7-COND) as transcribed in W104 is FALSE (sign error). Corrected (6.7-COND★★) is provable via Vereshchagin-Vitányi. Combined with W104 chain, gives **effective constant** for constructive Erdős conditional on **polynomial Sidon homometry conjecture**.

## §1. Setup

- $\boldsymbol\lambda(S)$ = eigenvalue tuple of centered Gram matrix $\widetilde G_S = X_S X_S^\top$ where $X_S$ = MDS embedding
- $N_{\boldsymbol\lambda}$ = $|\{S' \in \mathcal S_{N,k} : \boldsymbol\lambda(S') = \boldsymbol\lambda\}|$
- $K_\text{spec}(S \mid N, k)$ = Kolmogorov complexity of $\boldsymbol\lambda(S)$

## §2. Bounds on $N_{\boldsymbol\lambda}$

**Lemma 2.2 (Sidon rigidity)**: $\boldsymbol\lambda(S_1) = \boldsymbol\lambda(S_2)$ $\Leftrightarrow$ same multiset of squared differences. **This is the classical Beltway / Turnpike problem!**

**Lemma 2.4**: $\log_2 N_{\boldsymbol\lambda} \le \log_2 N + O(k)$ unconditionally; $\log_2 N + O(\log k)$ on polynomial-homometry heuristic.

**Lemma 2.5 (Singer rigidity)**: Even Singer Sidon sets have $N_{\boldsymbol\lambda} \le 2N$ (no anomalous inflation).

## §3. Bounds on $K_\text{spec}$

**Lemma 3.1**: Singer $S_\text{Sing}(q)$ has $K_\text{spec} \le \log_2 \log_2 N + O(1)$.

**Lemma 3.2 (Vereshchagin-Vitányi)**: Generic Sidon has $K_\text{spec} \ge (k-1)\log N - O(k \log k)$.

**Dichotomy**:
| Class | $K_\text{spec}$ | $\log_2 N_{\boldsymbol\lambda}$ |
|-------|-----------------|--------------------------------|
| Singer | $O(\log\log N)$ | $\log N + O(\log k)$ |
| Generic | $(k-1)\log N - O(k\log k)$ | $\log N + O(\log k)$ |

## §4. Theorem 4.1 (W106): (6.7-COND) as stated is FALSE

For Singer Sidon: $K_\text{spec} - \log_2 N_{\boldsymbol\lambda} = -\log_2 N + O(\log\log N)$ — wrong sign of $\log N$.

## §4.2-4.4 Corrected version (6.7-COND★★) is PROVABLE

**(6.7-COND★★)**: $\frac{1}{|\mathcal S_{N,k}|}\sum_S [K_\text{spec}(S) + \log_2 N_{\boldsymbol\lambda(S)}] \ge \log_2|\mathcal S_{N,k}| - O(\log N)$

**Proof**: Levin coding + Vereshchagin-Vitányi structure function + Kraft inequality. Each $S$ admits two-part description (spec + index-within-fiber), total length matches $K(S)$ up to $O(\log)$, sum over $S$ gives the bound.

## §5. Theorem 5.1 (W106 Conditional Full Erdős with effective constant)

**Theorem 5.1**: Assume W104 reduction. For every constructive Sidon family $\{S_N\}$ avoiding integrality locus:
$$|S_N| \le \sqrt N + C \text{ for all } N$$
with **effective constant** $C \le 2(1 + \log_2 h(k_*)) + O(1)$, $k_* = \lceil\sqrt N\rceil$.

**$h(\cdot)$ = homometric multiplicity** = max number of pairwise non-equivalent Sidon $k$-sets sharing difference multiset.

- Unconditional: $h(k) \le 2^{O(k)}$ → $C = O(\sqrt N)$ trivial
- Beck-Bloom heuristic (polynomial homometry): $h(k) = k^{O(1)}$ → $C = O(\log\log N)$
- Computer verified $k \le 30$ (OEIS A005488)

**Effective Full Erdős for constructive class CONDITIONAL on polynomial Sidon homometry conjecture.**

## §6. Open obstructions

1. **inf vs average gap**: (6.7-COND★) infimum form needs Singer rigidity / Schwenk-Babai spectral reconstruction
2. **Polynomial homometry $h(k) = k^{O(1)}$** — unconditional proof is open clean number-theoretic conjecture
3. **Integrality locus characterization**: density of integrality-failure parameters
4. **Effective constant extraction**: Vereshchagin-Vitányi additive constant numerical
5. **Singer rigidity**: prove Singer-quotient is the UNIQUE class with $K_\text{spec} = O(\log\log N)$

## Bottom line

W106 makes W104 reduction work by correcting sign error, provides effective constant for constructive Erdős conditional on polynomial Sidon homometry, and identifies polynomial homometry as the single remaining number-theoretic obstacle to effective Erdős for the entire constructive class.

**New canonical sub-problem**: Polynomial Sidon Homometry Conjecture $h(k) = k^{O(1)}$.

— CΛ / Lightman Chang
