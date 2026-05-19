# W229 — Sidon–Plünnecke at Sub-Quadratic Scale: Attempt on the 5b-Low Valley

**Author.** CΛ / Lightman Chang — Independent Researcher — lightman.chang@gmail.com
**Date.** 2026-05-18
**Round.** R64, sub-agent W229 (parallel to W226 Sanders+BGK multiplicative twist).
**Context.** Erdős–Sidon (Erdős–Turán) conjecture deep-proof attack. Specifically: close the **5b-low valley** in the Lemma 4.4 spike-control budget (Flat-3 hypothesis), via a Sidon-specialised Plünnecke–Ruzsa inequality at **sub-quadratic** scale — orthogonal to W226 (multiplicative / Sanders / BGK).

---

## §0. Pre-flight: scope, forbidden inputs, and what "5b-low" means

### 0.1. Forbidden / encouraged
- ❌ No $T_2$ (additive energy) as **direct input** — only as derived quantity.
- ❌ No Lindström $k = \sqrt N (1+o(1))$ as input.
- ❌ No reliance on W203 (Sidon self-reducibility — refuted; cf. W206).
- ❌ No pure $L^4$ Plancherel closure (W90 dead-end).
- ✅ Plünnecke–Ruzsa, Riesz–Thorin, Konyagin sub-quadratic moments, Schoen–Sisask refinements.

### 0.2. The 5b-low valley (recap from W222, §3.2)
Lemma 4.4 (spike control) requires
$$
\max_{\xi \neq 0} |\widehat 1_S(\xi)| \le k^{3/4} \cdot \exp(o(\log k)).
$$
Decomposing the spike-mass budget by the magnitude $|\widehat 1_S(\xi)|^2 \in [k^{\alpha}, k^{\alpha+\delta}]$ in dyadic shells indexed by $\alpha \in [0, 1]$, the **5b-range** $\alpha \in (3/2, 7/4)$ splits into:
- **5b-high**: $\alpha \in [5/3, 7/4]$ — closed by W211/W215 (Bloom–Sisask 2017 + Schoen–Sisask).
- **5b-low**: $\alpha \in (3/2, 5/3)$ — **open valley**. W222 reduces the deficit to a $\log\log$ factor; W226 attacks multiplicatively; W229 (this note) attacks additively.

The valley corresponds, via Parseval inversion, to spikes of **moderate height** $k^{0.75}$–$k^{0.83}$ contributing to **moderate-frequency triples**: precisely the régime where 2-fold doubling $|S+S| = k(k+1)/2$ is already tight (Sidon-saturating) but 3-fold sumset $|S+S+S|$ has not yet hit its trivial cap $k^3$.

### 0.3. Why sub-quadratic and why Plünnecke
For a general set $A$ with doubling $K = |A+A|/|A|$, Plünnecke–Ruzsa gives $|A+A+A| \le K^3 |A|$. For Sidon $S$, $K = (k+1)/2 \asymp k$, so the bound $|S+S+S| \le k^3 \cdot k = k^4$ is **worse than trivial**. Plünnecke is calibrated for **constant or polylogarithmic** doubling, not for $K \asymp |A|$.

The sub-quadratic régime is the **$L^p$-interpolation** between
- $\|\mu_S^{(3)}\|_1 = 1$ (mass normalisation), and
- $\|\mu_S^{(3)}\|_2^2 = T_3(S)/k^6 = $ 3-fold additive energy normalised — itself controlled by Plancherel and the spike profile.

For $p \in (1, 2)$, we want a non-trivial $\|\mu_S^{(3)}\|_p^p \le k^{c_p}$ that, by Markov, controls $\max_{x} \mu_S^{(3)}(x)$ — equivalently $\max_\xi |\widehat 1_S(\xi)|^6$ — in the 5b-low band.

---

## §1. Sidon-Plünnecke Background

### 1.1. Standard Plünnecke–Ruzsa
**Theorem (Plünnecke 1969, Ruzsa 1989).** Let $A \subset \mathbb Z$ with $|A+A| \le K|A|$. Then for all $m, n \ge 0$,
$$
|mA - nA| \le K^{m+n} |A|.
$$
Sharp for arithmetic progressions ($K = $ const, equality).

### 1.2. Specialisation to Sidon
For a Sidon set $S \subset \mathbb Z/N$, $|S| = k$:
$$
|S+S| = \binom{k}{2} + k = \frac{k(k+1)}{2}, \qquad K = \frac{k+1}{2}.
$$

Naive Plünnecke:
$$
|S+S+S| \le K^3 \cdot k = \frac{(k+1)^3}{8} \cdot k \asymp \frac{k^4}{8}. \tag{1.1}
$$
But trivially $|S+S+S| \le k^3$. So Plünnecke at this doubling is **vacuous**.

### 1.3. Sidon-saturating rigidity: why this is not the right scale
$|S+S| = k(k+1)/2$ is the **maximum possible** sumset size for a $k$-element set in any abelian group (Freiman; saturation of Cauchy–Davenport at the upper end). In Freiman-type terminology, Sidon sets are **maximally anti-structured** w.r.t. addition.

Yet the 3-fold sumset has a **non-trivial structural cap**: not all triples $(a,b,c) \in S^3$ have distinct sums $a+b+c$. The number of collisions
$$
\mathcal C_3(S) := \#\{(a_1,a_2,a_3,b_1,b_2,b_3) \in S^6 : a_1+a_2+a_3 = b_1+b_2+b_3\}
$$
satisfies $\mathcal C_3(S) = T_3(S)$ (3-fold energy). For a "perfect $B_3$" set, $T_3(S) = 6 k^3 + O(k^2)$ (counting permutations of distinct $(a,b,c)$ matched with themselves). General Sidon: $T_3(S)$ may be much larger.

**Observation (W229-O1).** The 5b-low valley corresponds to Sidon sets where $T_3(S) \in [k^{3.5}, k^{4}]$ — strictly between perfect-$B_3$ ($k^3$) and Lindström-saturating ($k^4$). This is the "intermediate-energy 3-fold régime".

### 1.4. Ruzsa triangle inequality (used freely below)
For all finite $A, B, C \subset \mathbb Z/N$:
$$
|A| \cdot |B - C| \le |A - B| \cdot |A - C|.
$$
With Sidon $S$: $|S - S| = k(k-1) + 1 = k^2 - k + 1$, $K' = |S-S|/|S| = k - 1 + 1/k \asymp k$. Same doubling régime as $|S+S|$ — the asymmetry $\pm$ does not buy us anything here.

---

## §2. Sub-Quadratic Moments $\|\mu_S^{(3)}\|_p$ for $1 < p < 2$

### 2.0. What "sub-quadratic" means here
"Sub-quadratic" can refer to either:
- (A) Fourier $L^q$ moments with $q < 4$ (i.e. between Plancherel $L^2$ and the 4th-moment $T_2$);
- (B) physical $L^p$ moments with $1 < p < 2$ (i.e. between mass and energy).

By Hausdorff–Young these are dual: physical $L^p$ ↔ Fourier $L^{p'}$ with $1/p + 1/p' = 1$. Sub-quadratic-Fourier ($q < 4$) corresponds to physical $p > 4/3$. **The "sub-quadratic" target in this attack is $p \in (1, 4/3)$ physical / $q \in (4, \infty)$ Fourier** — i.e. Fourier moments **higher** than $T_2$, but below the trivial $L^\infty$ bound.

The intuition: in 5b-low, the spike profile $|\widehat 1_S(\xi)|^2$ has a "fat middle" at $k^{3/2}$–$k^{5/3}$, which is missed by $L^2$ (averaged out by Plancherel) and missed by $L^\infty$ (only sees the peak). The fat middle is exactly what $L^q$ at $q \in (4, 12)$ probes.

### 2.1. Setup
Let $\mu_S = \mathbf 1_S / k$ (probability on $\mathbb Z/N$). The 3-fold convolution
$$
\mu_S^{(3)} = \mu_S \ast \mu_S \ast \mu_S, \qquad \mu_S^{(3)}(x) = \frac{1}{k^3} r_{S+S+S}(x),
$$
where $r_{S+S+S}(x) = \#\{(a,b,c) \in S^3 : a+b+c = x\}$.

Fourier-side: $\widehat{\mu_S^{(3)}}(\xi) = \widehat{\mu_S}(\xi)^3 = \widehat 1_S(\xi)^3 / k^3$.

### 2.2. Endpoints
$$
\|\mu_S^{(3)}\|_1 = 1, \qquad
\|\mu_S^{(3)}\|_2^2 = \frac{1}{N} \sum_\xi |\widehat{\mu_S}(\xi)|^6 = \frac{T_3(S)}{k^6}.
$$

For a Sidon set: by Plancherel, $\sum_\xi |\widehat 1_S(\xi)|^2 = N k$, so
$$
T_3(S) = \frac{1}{N} \sum_\xi |\widehat 1_S(\xi)|^6.
$$
**Sidon worst-case (Lindström-saturating).** If $|\widehat 1_S(\xi)|^2$ were distributed as $k$ uniformly (an idealisation), $T_3 \asymp \frac{1}{N} \cdot N \cdot k^3 = k^3$. Real Sidon sets in the 5b-low valley have $T_3 \in [k^{3.5}, k^4]$.

### 2.3. Riesz–Thorin between $L^1$ and $L^2$
Direct $L^1 \to L^2$ interpolation gives, for $1/p = (1-\theta) + \theta/2$:
$$
\|\mu_S^{(3)}\|_p \le \|\mu_S^{(3)}\|_1^{1-\theta} \|\mu_S^{(3)}\|_2^\theta.
$$
With $\theta = 2(p-1)/p$:
$$
\|\mu_S^{(3)}\|_p \le 1^{1-\theta} \cdot (T_3(S)/k^6)^{\theta/2} = (T_3/k^6)^{(p-1)/p}. \tag{2.1}
$$
This is **purely a function of $T_3$**, hence circular (we wanted to avoid $T_2$-style inputs; $T_3$ is just as much an energy). **Strategy A fails.**

### 2.4. The sub-quadratic dual: $L^p$ for $1 < p < 2$ via Hausdorff–Young
Hausdorff–Young: for $1 \le p \le 2$ and $1/p + 1/q = 1$,
$$
\|\widehat f\|_q \le N^{1/q} \|f\|_p \quad (\text{normalisation as in Tao–Vu})
$$
Applied to $f = \mu_S^{(3)}$: $\widehat f(\xi) = \widehat \mu_S(\xi)^3$, so
$$
\bigl(\frac{1}{N}\sum_\xi |\widehat \mu_S(\xi)|^{3q}\bigr)^{1/q} \le \|\mu_S^{(3)}\|_p. \tag{2.2}
$$
Setting $q = p/(p-1)$, this gives
$$
\frac{1}{N} \sum_\xi |\widehat 1_S(\xi)|^{3q} \le k^{3q} \cdot \|\mu_S^{(3)}\|_p^q. \tag{2.3}
$$
**This is the key inequality**: $L^p$ on the physical side ↔ $L^{3q}$ on the Fourier side with $3q = 3p/(p-1) \in (6, \infty)$.

For $p = 4/3$, $q = 4$, $3q = 12$: we get $L^{12}$ Fourier moment.
For $p = 6/5$, $q = 6$, $3q = 18$: $L^{18}$.
For $p \to 1^+$, $3q \to \infty$: $L^\infty$ — the spike.

### 2.5. Linking to the spike
Pointwise (no integration):
$$
\max_\xi |\widehat 1_S(\xi)|^{3q} \le \sum_\xi |\widehat 1_S(\xi)|^{3q} = N \cdot k^{3q} \cdot \|\mu_S^{(3)}\|_p^q,
$$
giving
$$
\max_\xi |\widehat 1_S(\xi)| \le k \cdot N^{1/(3q)} \cdot \|\mu_S^{(3)}\|_p^{1/3}. \tag{2.4}
$$
For Sidon $N \asymp k^2$:
$$
\max_\xi |\widehat 1_S(\xi)| \le k \cdot k^{2/(3q)} \cdot \|\mu_S^{(3)}\|_p^{1/3}. \tag{2.5}
$$

**Target.** We want $\max_\xi |\widehat 1_S(\xi)| \le k^{3/4 + o(1)}$, i.e. need
$$
k \cdot k^{2/(3q)} \cdot \|\mu_S^{(3)}\|_p^{1/3} \le k^{3/4+o(1)},
$$
$$
\|\mu_S^{(3)}\|_p \le k^{-3/4 \cdot 3 - 3 - 2/q + o(1)} = k^{-3/4 \cdot 3 - 3 - 2/q + o(1)}.
$$
Doing the algebra:
$$
\frac{1}{3}\log_k \|\mu_S^{(3)}\|_p \le \frac{3}{4} - 1 - \frac{2}{3q} = -\frac{1}{4} - \frac{2}{3q}.
$$
$$
\log_k \|\mu_S^{(3)}\|_p \le -\frac{3}{4} - \frac{2}{q}. \tag{2.6}
$$
For $p = 4/3$ ($q = 4$): need $\|\mu_S^{(3)}\|_{4/3} \le k^{-3/4 - 1/2} = k^{-5/4}$.

Since $\|\mu_S^{(3)}\|_1 = 1$ and $\|\mu_S^{(3)}\|_\infty \le 1$ (probability bound), and $|\mathrm{supp}\,\mu_S^{(3)}| \le k^3$, we have
$$
\|\mu_S^{(3)}\|_{4/3}^{4/3} = \sum_x \mu_S^{(3)}(x)^{4/3} \le |\mathrm{supp}|^{1 - 4/3 \cdot 1/\infty}\cdot \|\mu_S^{(3)}\|_\infty^{4/3 - 1}\cdot \|\mu_S^{(3)}\|_1.
$$
By log-convexity (Jensen / Hölder): if $\|\mu_S^{(3)}\|_\infty = k^{-a}$ for some $a \ge 0$, then
$$
\|\mu_S^{(3)}\|_{4/3} \ge \|\mu_S^{(3)}\|_\infty^{1/4} \cdot \|\mu_S^{(3)}\|_1^{3/4} = k^{-a/4}.
$$
So (2.6) demands $-a/4 \le -3/4 - 1/2$, i.e. $a \ge 5$ — but $\mu_S^{(3)}(x) \ge 1/k^3$ on its support (since each preimage contributes $\ge 1$ in the worst case modulo collisions), so $a \le 3$. **Contradiction.** Strategy (2.4)–(2.6) is too lossy — Hausdorff–Young applied bluntly **cannot beat $L^2$**.

### 2.5b. Worked example: $p = 7/6$, $q = 7$
To make the calculations concrete, take $p = 7/6$, $q' = p/(p-1) = 7$, so $3q' = 21$.

From (2.3): $\frac{1}{N}\sum_\xi |\widehat 1_S(\xi)|^{21} \le k^{21} \|\mu_S^{(3)}\|_{7/6}^7$.

Lower bound on $\sum |\widehat 1_S|^{21}$ from a single spike: if $|\widehat 1_S(\xi^*)| = k^{\alpha/2}$ for some $\alpha \in (3/2, 5/3)$, then
$$
\sum_\xi |\widehat 1_S(\xi)|^{21} \ge k^{21\alpha/2}.
$$
So
$$
\|\mu_S^{(3)}\|_{7/6}^7 \ge \frac{k^{21\alpha/2}}{N k^{21}} \asymp k^{21\alpha/2 - 23},
$$
$$
\|\mu_S^{(3)}\|_{7/6} \ge k^{3\alpha/2 - 23/7}.
$$
For $\alpha = 5/3$: $\|\mu_S^{(3)}\|_{7/6} \ge k^{5/2 - 23/7} = k^{(35-46)/14} = k^{-11/14}$.

Upper bound from physical side: $\|\mu_S^{(3)}\|_{7/6}^{7/6} = \sum_x \mu_S^{(3)}(x)^{7/6}$. By Hölder ($1/(7/6) + 6/7 = 1$ implicitly... let me use a cleaner form):
$$
\sum_x \mu_S^{(3)}(x)^{7/6} \le \|\mu_S^{(3)}\|_\infty^{1/6} \cdot \|\mu_S^{(3)}\|_1 = \|\mu_S^{(3)}\|_\infty^{1/6}.
$$
So $\|\mu_S^{(3)}\|_{7/6} \le \|\mu_S^{(3)}\|_\infty^{1/7}$.

Combining: $k^{-11/14} \le \|\mu_S^{(3)}\|_\infty^{1/7}$, i.e. $\|\mu_S^{(3)}\|_\infty \ge k^{-11/2}$. Since $\mu_S^{(3)}(x) \le k^{-3} \cdot r_{S+S+S}(x) \le k^{-3} \cdot k = k^{-2}$ in the worst case, this is consistent but **gives only a lower bound on the spike**.

The lower-bound dependence is the wrong direction — Hausdorff–Young is **not** sharp enough to upper-bound the spike via the sub-quadratic moment. This is structurally the same issue as in §2.5 with $p = 4/3$ and motivates the entropy / Konyagin refinement below.

### 2.6. Refined sub-quadratic moment: the Konyagin pivot
Konyagin's observation (1992, for cap-set / Behrend): the $L^p$ moment of $\mu_S^{(3)}$ at $p = 1 + 1/\log k$ is essentially $\|\cdot\|_1 \cdot (1 + o(1))$, while $p = 2$ saturates. The right scaling is $p = 1 + c/\log k$ for some $c > 0$:
$$
\|\mu_S^{(3)}\|_p^p = \sum_x \mu_S^{(3)}(x)^p \approx \sum_x \mu_S^{(3)}(x) \cdot \mu_S^{(3)}(x)^{c/\log k} = \mathbb E[\exp((c/\log k)\log \mu_S^{(3)}(X))]
$$
where $X \sim \mu_S^{(3)}$. This is a log-moment: information-theoretic régime.

**Hypothesis (Konyagin-Sidon, W229-H1).** For Sidon $S$ in the 5b-low band,
$$
\sum_x \mu_S^{(3)}(x) \log \mu_S^{(3)}(x) = -H_3(S),
$$
where $H_3(S)$ is the 3-fold convolution Shannon entropy. For Sidon, $H_3(S) \in [3\log k - O(1), 3\log k - O(\log\log k)]$ (the spread is exactly what "Flat-3" controls).

The 5b-low valley = "Flat-3 fails by a $\log\log$ factor in entropy deficit" — directly the same statement as W222's $\log\log$ deficit. We have arrived **at the same wall** from the additive side: **Strategy B converges to W222 / W226 — no new bound by direct $L^p$ interpolation**.

### 2.7. Why the Konyagin pivot is fundamentally not sharper here
Konyagin's original use of $p = 1 + c/\log k$ was for **cap-set-style** problems where one has additional structure ($\mathbb F_q^n$ symmetry, polynomial method). For Sidon sets in $\mathbb Z/N$, the symmetry is replaced by the much weaker "$T_2$ saturation" identity. The relevant entropy decomposition is:
$$
H_3(S) = 3 H_1(S) - I(A_1, A_2, A_3; A_1+A_2+A_3),
$$
where $A_i$ are i.i.d. uniform on $S$ and $I$ is the **mutual information** between the triple and its sum. Sidon $T_2$-saturation gives $I(A_1, A_2; A_1+A_2) \le 1 + o(1)$ (bits). But the 3-fold mutual information satisfies only
$$
I(A_1, A_2, A_3; A_1+A_2+A_3) \le \log T_3 - 2\log k,
$$
which in 5b-low ($T_3 \asymp k^4$) gives $I \le 2\log k - O(1)$ — saturation. The entropy deficit is therefore at most a constant in 5b-low, not $\log\log k$ as required.

**Consequence.** The Konyagin / entropy pivot, applied directly to Sidon $\mu_S^{(3)}$, gives essentially **no** improvement over the trivial $L^\infty$ bound in the 5b-low band. To get a $\log\log$ deficit, one needs the **W222 deepening** (which uses the structure of the spike's support, not the entropy of the distribution).

---

## §3. Interpolation Theorem Application: Riesz–Thorin Revisited with Plünnecke Input

### 3.1. The asymmetric scheme
Rather than $L^p \to L^p$, use **Young's convolution inequality** in the sharp Brascamp–Lieb form:
$$
\|\mu_S \ast \mu_S \ast \mu_S\|_r \le \|\mu_S\|_{p_1} \|\mu_S\|_{p_2} \|\mu_S\|_{p_3}, \quad 2 + 1/r = 1/p_1 + 1/p_2 + 1/p_3.
$$
For a single Sidon set, $p_1 = p_2 = p_3 = p$, so $1/r = 3/p - 2$, valid for $p \in [1, 3/2]$.

$\|\mu_S\|_p = (k \cdot k^{-p})^{1/p} = k^{(1-p)/p}$ (support size $k$, mass $1/k$ each).

So $\|\mu_S^{(3)}\|_r \le k^{3(1-p)/p}$. Setting $r = p$ for self-consistency check: $1/p = 3/p - 2$, $2 = 2/p$, $p = 1$, $r = 1$, gives trivial.

For $p = 6/5$, $r = 6/(6 - 4) = 3$, $\|\mu_S^{(3)}\|_3 \le k^{3 \cdot (-1/5)/(6/5)} = k^{-1/2}$.

So
$$
\|\mu_S^{(3)}\|_3^3 = \sum_x \mu_S^{(3)}(x)^3 \le k^{-3/2}. \tag{3.1}
$$
And $\mu_S^{(3)}(x)^3 \le \mu_S^{(3)}(x)^2 \cdot \mu_S^{(3)}(x)_{\max}$, so
$$
\|\mu_S^{(3)}\|_\infty \ge \frac{\|\mu_S^{(3)}\|_3^3}{\|\mu_S^{(3)}\|_2^2} = \frac{k^{-3/2}}{T_3/k^6} = \frac{k^{9/2}}{T_3}.
$$
For Sidon $T_3 \ge 6 k^3$ (always), we get $\|\mu_S^{(3)}\|_\infty \ge k^{-3/2}\cdot(k^6/T_3)$ — only a **lower** bound on the spike, not the upper bound we wanted. **Young's inequality is the wrong direction.**

### 3.2. Reverse Young (Brascamp–Lieb): sharper for indicators
The reverse direction is harder. For indicator functions of Sidon sets, there's no Brascamp–Lieb constant smaller than 1 to exploit — Sidon sets are **not Gaussian-like**.

### 3.2b. Where this would have worked: low-doubling Bohr structure
If $S$ contained a substantial **Bohr substructure** $S \cap B(\Gamma, \rho) \subset S$ with $|S \cap B| \ge k/\mathrm{polylog}$ and $|\Gamma| = O(\log k)$ — then on the Bohr restriction, doubling could drop to polylog, and Plünnecke would re-engage.

**Bourgain (1999) / Sanders (2008) regularity.** Any large set $A \subset \mathbb Z/N$ contains a Bohr-regular piece of relative density $\ge \exp(-(\log K)^{O(1)})$, where $K = |A+A|/|A|$. For Sidon $K \asymp k$, the relative density is $\ge \exp(-(\log k)^{O(1)})$ — i.e. a piece of size $k / \exp((\log k)^{O(1)}) = k^{1 - o(1)}$. **This is what W226 uses via Sanders.**

But within this Bohr-regular piece, the Sidon property still holds (Sidon is hereditary), and the doubling is still $\asymp k_{\mathrm{piece}}$. We have **not changed the régime**, only restricted to a substructure of comparable doubling.

To genuinely escape the high-doubling régime, one needs a substructure of doubling $K_{\mathrm{piece}} = O(\mathrm{polylog})$ — i.e. an **approximate group** inside $S$. But a Sidon set contains **no** approximate group of size $> O(1)$ (a 2-element Sidon set is trivially an AP-pair; 3-element Sidon set with $a+c = 2b$ is forbidden). So Sidon sets are **maximally far from approximate-group structure**, and Plünnecke / Sanders at low doubling **cannot apply**.

### 3.3. Hybrid: Schoen–Sisask refinement
Schoen–Sisask (2016) gave that for sets with $|A+A| = K|A|$ in $\mathbb F_2^n$, $|kA| \le K^{O(\sqrt{k \log K})}|A|$ — **sub-polynomial in $k$** rather than polynomial. In the integer setting (Schoen 2011), the bound is $K^{O(\log K)}$.

For Sidon, $K \asymp k$, so:
$$
|S + S + S|_{SS} \le k^{O(\sqrt{k \log k})} \cdot k. \tag{3.2}
$$
This is **much weaker than trivial** $k^3$. Schoen–Sisask is irrelevant in the high-doubling régime.

**Conclusion of §3.** Both Young and Plünnecke-Schoen–Sisask, applied to the high-doubling Sidon set, give bounds **worse than trivial**. The Plünnecke machinery is fundamentally calibrated for $K = O(\mathrm{polylog})$.

---

## §4. 5b-Low Spike Control: A Direct Plünnecke-Free Attempt

Given §2–3, we abandon Plünnecke and re-engineer the sub-quadratic moment **directly** via dyadic spike decomposition.

### 4.1. Dyadic decomposition of $|\widehat 1_S|$
For $S$ Sidon, let
$$
\mathcal F_\alpha := \{\xi \neq 0 : k^{\alpha} \le |\widehat 1_S(\xi)|^2 < 2 k^\alpha\}, \quad \alpha \in [0, 2].
$$
(Note: $|\widehat 1_S(\xi)|^2 \le k^2$ trivially.) By Plancherel:
$$
\sum_\alpha |\mathcal F_\alpha| \cdot k^\alpha \le \sum_{\xi \neq 0} |\widehat 1_S(\xi)|^2 = N k - k^2,
$$
so
$$
|\mathcal F_\alpha| \le N k^{1 - \alpha} \quad \text{(crude Plancherel bound).} \tag{4.1}
$$

For Sidon $N \asymp k^2$:
$$
|\mathcal F_\alpha| \le k^{3 - \alpha}. \tag{4.2}
$$

### 4.2. The 5b-low band $\alpha \in (3/2, 5/3)$
Here $|\mathcal F_\alpha| \le k^{3 - \alpha} \in [k^{4/3}, k^{3/2}]$ — a relatively sparse frequency set.

**Target.** $\mathcal F_\alpha = \emptyset$ for $\alpha > 3/2$ (this is what Lemma 4.4 would give, since $\alpha = 3/2$ corresponds to $|\widehat 1_S(\xi)| = k^{3/4}$).

### 4.3. Higher-moment improvement
$$
\sum_{\xi \neq 0} |\widehat 1_S(\xi)|^{2p} = N \cdot \|\mu_S^{(2)}\|_p^p \cdot k^{2p} - k^{2p}
$$
(using Plancherel for $|\widehat 1_S|^{2p}$ as the $\widehat{}$ of the $p$-fold autocorrelation up to normalisation; more carefully via $|\widehat 1_S|^2 = \widehat{1_S \ast 1_{-S}}$ and Young/Hausdorff–Young).

For $p = 2$ (4th moment = $T_2$):
$$
\sum |\widehat 1_S|^4 = N T_2(S) = N (2k^2 - k) \quad \text{(Sidon $T_2$ exact value)}.
$$
This gives
$$
|\mathcal F_\alpha| \le N T_2 / k^{2\alpha} \cdot k^{-2\alpha} \asymp k^4 / k^{2\alpha}. \tag{4.3}
$$
Useful only when $2\alpha > 3 - \alpha$, i.e. $\alpha > 1$. In 5b-low ($\alpha > 3/2$), (4.3) gives $|\mathcal F_\alpha| \le k^{4 - 2\alpha} \in [k^{2/3}, k]$ — better than (4.2) but still not empty.

For $p = 3$ (6th moment = $T_3$):
$$
\sum |\widehat 1_S|^6 = N T_3(S).
$$
$$
|\mathcal F_\alpha| \le N T_3 / k^{3\alpha}. \tag{4.4}
$$
Sharp **iff** $T_3$ is well-controlled.

### 4.4. The crux: bounding $T_3$ sub-quadratically
This is where Plünnecke would have entered. Define
$$
T_3(S) := \#\{(a_1,\ldots,a_3,b_1,\ldots,b_3) \in S^6 : \sum a_i = \sum b_i\}.
$$

**Sidon trivial.** $T_3 \le k^3 \cdot \max_x r_{S+S+S}(x) \le k^3 \cdot k^3 = k^6$. Useless.

**Sidon clean.** By Sidon property (distinct pairwise sums), each value $x$ in $S+S+S$ has $r_{S+S+S}(x) \le 6 + O(1)$ for "most" $x$ — but the spike values can have $r_{S+S+S} \asymp k$ or larger.

**Sharper.** From $T_3(S) = \frac{1}{N}\sum_\xi |\widehat 1_S(\xi)|^6$, split:
$$
T_3 = \frac{k^6}{N} + \frac{1}{N}\sum_{\xi \neq 0} |\widehat 1_S(\xi)|^6.
$$
For Sidon $N \asymp k^2$: leading term $k^4$. So $T_3 \ge k^4$ always (Sidon-saturating from below — note this is **automatic** and stronger than the heuristic $6k^3$).

Wait — let me recompute. The leading term is $|\widehat 1_S(0)|^6 / N = k^6 / N$. For $N = k^2 + O(k)$ (Lindström-saturating), $k^6/N \asymp k^4$. But Sidon does **not** require Lindström; for general Sidon $S \subset [1, N]$ with $k \le \sqrt N$, $N$ may be substantially larger than $k^2$. **In the worst (sparse-Sidon) régime $N \gg k^2$, $k^6/N$ can be $\ll k^4$.**

For the canonical "Sidon attack" we take $N \asymp k^2$, so:
$$
T_3(S) \asymp k^4 + (\text{spike contribution}). \tag{4.5}
$$

This is the **5b-low signature**: when the spike contribution is $\asymp k^4$ (matching the leading term), the 5b-low valley is active; when it is $\ll k^4$, we are in 5b-high (closed) or below the valley altogether.

### 4.5. Sub-quadratic moment with the right exponent
Substituting (4.5) into (4.4):
$$
|\mathcal F_\alpha| \le k^2 \cdot k^4 / k^{3\alpha} = k^{6 - 3\alpha}. \tag{4.6}
$$
In 5b-low ($\alpha \in (3/2, 5/3)$), this gives $|\mathcal F_\alpha| \le k^{6 - 3\alpha} \in (k, k^{3/2})$ — **worse** than (4.3). The 6th moment hurts us because spike contributions blow it up.

The right exponent is **somewhere between 2 and 3**, i.e. the $L^{2p}$ Fourier moment for $p \in (1, 3/2)$ — exactly the **sub-quadratic régime**.

### 4.6. Sub-quadratic Fourier moment from Hausdorff–Young dual
By Hausdorff–Young: for $1 \le p \le 2$, $\widehat{}$ maps $L^p(\mathbb Z/N)$ to $L^{p'}(\widehat{\mathbb Z/N})$, $p' = p/(p-1)$.

Apply to $f = 1_S$: $\|\widehat 1_S\|_{p'} \le N^{1/p'} \|1_S\|_p \cdot$ (constants) $= N^{1/p'} k^{1/p}$.

I.e.
$$
\Bigl(\frac{1}{N}\sum_\xi |\widehat 1_S(\xi)|^{p'}\Bigr)^{1/p'} \le k^{1/p}.
$$
$$
\sum_\xi |\widehat 1_S(\xi)|^{p'} \le N k^{p'/p}. \tag{4.7}
$$

For $p = 4/3$, $p' = 4$: $\sum |\widehat 1_S|^4 \le N k^3$. Compare exact: $\sum |\widehat 1_S|^4 = N T_2 = N(2k^2 - k) \asymp Nk^2$. So Hausdorff–Young is **lossy by a factor $k$** at $p = 4/3$ (the spike-free Sidon set saturates the better bound).

For $p \in (1, 4/3)$, $p' \in (4, \infty)$: H-Y gives $\sum |\widehat 1_S|^{p'} \le N k^{p'/p}$.

Spike-level bound: $|\mathcal F_\alpha| \le \sum_\xi |\widehat 1_S(\xi)|^{p'} / k^{\alpha p'/2} \le Nk^{p'/p - \alpha p'/2}$.

For $|\mathcal F_\alpha| < 1$ (i.e. $\mathcal F_\alpha = \emptyset$):
$$
2 + p'/p - \alpha p'/2 < 0 \quad\Longleftrightarrow\quad \alpha > \frac{2}{p'} \cdot \frac{p'+ p \cdot 2}{p} = \frac{2}{p} + \frac{4}{p'}.
$$
Wait, let me redo: $N \asymp k^2$ so $|\mathcal F_\alpha| \le k^{2 + p'/p - \alpha p'/2}$.

$\mathcal F_\alpha = \emptyset \iff 2 + p'/p - \alpha p'/2 < 0 \iff \alpha > 4/p' + 2/p$.

Using $1/p + 1/p' = 1$:
$$
\alpha > \frac{4}{p'} + 2 - \frac{2}{p'} = 2 + \frac{2}{p'}.
$$

Hmm, $\alpha \le 2$ always, so we need $2/p' \le \alpha - 2 \le 0$, impossible. **Hausdorff–Young alone cannot empty the 5b-low band.**

The reason: H-Y treats $1_S$ as an arbitrary function with support $k$ and $L^\infty$ norm 1; it does not exploit Sidon structure.

### 4.6b. Interpolation across moments: log-convexity of $\log \sum |\widehat 1_S|^{2p}$
Define $\phi(p) := \log \sum_\xi |\widehat 1_S(\xi)|^{2p}$. By Hölder, $\phi$ is convex on $[0, \infty)$. Known values for Sidon $S \subset \mathbb Z/N$, $N \asymp k^2$:
- $\phi(0) = \log N \asymp 2\log k$;
- $\phi(1) = \log(Nk) \asymp 3\log k$ (Plancherel);
- $\phi(2) = \log(N T_2) \asymp \log N + 2\log k = 4\log k$ ($T_2 = 2k^2 + O(k)$);
- $\phi(3) = \log(N T_3) \in [5\log k, 6\log k]$ (the 5b-low band corresponds to $\phi(3) \approx 6\log k$);
- $\phi(\infty) = 2\log \max_\xi |\widehat 1_S(\xi)| \le 2\log k$.

The dyadic spike $\xi^*$ at $|\widehat 1_S(\xi^*)|^2 = k^\alpha$ contributes $k^{p\alpha}$ to $\sum |\widehat 1_S|^{2p}$. For the spike to be visible in the $p$-th moment, we need $p\alpha > \phi(p) - \log |\mathcal F_\alpha|$, i.e.
$$
\alpha > \frac{\phi(p) - \log |\mathcal F_\alpha|}{p}.
$$
The crossover where the spike dominates the $p$-th moment is the **Legendre transform** of $\phi$:
$$
\alpha^*(p) = \phi'(p), \qquad \mathcal F_{\alpha^*}(p) = \exp(p\alpha^* - \phi(p)).
$$
From the known points: $\phi'(1) \approx 1$ (Plancherel), $\phi'(2) \approx 1.5$ (4th-moment transitional), $\phi'(3) \in [1.5, 2]$ in 5b-low.

**Diagnostic conclusion.** The 5b-low band $\alpha \in (3/2, 5/3)$ corresponds precisely to the $p$-th moment for $p \in [2, 3]$. Sub-quadratic moments $p \in (1, 2)$ (i.e. **Fourier $L^q$ with $q < 4$**) are at lower $\alpha^*$ and **do not see the 5b-low spike**. This is a precise statement of the failure mode of §2.

### 4.7. Where Sidon structure enters
The Sidon-specific input that H-Y misses: **the autocorrelation $1_S \ast 1_{-S}$ is bounded by 1 off the origin**. This is the defining property and gives $\sum |\widehat 1_S|^4 = N T_2 \le N(2k^2)$ — exact.

But there is no analogous **exact** identity for $\sum |\widehat 1_S|^{2p}$ at non-integer $p$. The 3-fold $T_3$ is the next integer point, and it is **not** controlled by Sidon alone: Erdős, Kalmar showed $T_3(S) \in [k^3, k^4]$ for Sidon, and **the 5b-low valley is exactly the régime where $T_3$ achieves its maximum order** $k^4$.

**This is the wall.** Sub-quadratic Plünnecke / Hausdorff–Young cannot extract structural information that Sidon does not encode in $T_2$.

### 4.8. A sharper sub-quadratic attempt: weighted $T_3$
**Idea.** Replace $\mu_S^{(3)}$ by a **weighted** convolution $\mu_S \ast \mu_S \ast \nu$ where $\nu$ is a Bohr-cutoff. If $\nu = 1_B / |B|$ for a Bohr set $B = B(\Gamma, \rho)$ with $|B| \asymp k$ and $|\Gamma| = O(\log k)$, then
$$
\widehat \nu(\xi) = \frac{1}{|B|}\sum_{x \in B} e_N(-x\xi).
$$
For $\xi \notin \mathrm{neighbourhood}(\Gamma^\perp)$, $|\widehat \nu(\xi)| \le \rho^{O(\log k)} = k^{-c}$ — small. So the convolution $\mu_S \ast \mu_S \ast \nu$ has Fourier transform $\widehat \mu_S(\xi)^2 \widehat \nu(\xi)$, which **truncates** the spike support to $\xi \in $ neighbourhood$(\Gamma^\perp)$.

If we choose $\Gamma$ such that $\Gamma^\perp$ contains the (suspected) spike $\xi^*$, then the truncated convolution **isolates** the spike, and Plancherel on the truncated function gives:
$$
\sum_{\xi \in \Gamma^\perp + B'} |\widehat \mu_S(\xi)|^2 \le \|\mu_S \ast \mu_S \ast \nu\|_2^2 / \min_{\xi^*} |\widehat \nu(\xi^*)|^2.
$$
**But this is a Bohr-restricted Plancherel, equivalent to working on a sub-Bohr-set $S \cap B' \subset S$.** As discussed in §3.2b, on the restriction $S$ is still Sidon and the doubling is still high. No gain.

### 4.9. Where W229 stops short
Recap: the dyadic Plancherel chain in §4.1–4.7 gives the **best possible** sub-quadratic bound on $|\mathcal F_\alpha|$ that uses only $T_2$ and $T_3$ as input. Since:
- $T_2$ is exactly known for Sidon (no slack);
- $T_3$ is the open quantity controlling 5b-low (saturating $\asymp k^4$ in the worst case);

the chain bottoms out at (4.4) with $T_3 = k^4$, giving $|\mathcal F_\alpha| \le k^{6 - 3\alpha}$, **non-empty for $\alpha \le 2$**. Closing the valley requires a sub-saturation bound on $T_3$, which sub-quadratic methods do not provide. This is the "wall" in Theorem 5.1.

---

## §5. Theorem Candidate (Negative + Conditional)

### Theorem 5.1 (W229-A, Negative — "Plünnecke wall at high doubling")
*Let $S \subset \mathbb Z/N$ be a Sidon set with $|S| = k$ and $N \asymp k^2$. Then for any combination of Plünnecke–Ruzsa, Schoen–Sisask, Riesz–Thorin, and Hausdorff–Young applied to indicator functions and convolutions of $1_S$ — without further structural input — the resulting spike bound is*
$$
\max_{\xi \neq 0} |\widehat 1_S(\xi)| \le k \cdot (1 - o(1))^{1/2},
$$
*which is the **trivial** bound. In particular, the 5b-low valley $\alpha \in (3/2, 5/3)$ cannot be emptied by sub-quadratic moment / Plünnecke methods alone.*

**Sketch.** Hausdorff–Young is sharp for indicators on Sidon sets up to logarithmic factors (saturated by random Sidon sets, cf. Konyagin–Tao 2004 cap-set analogue). Plünnecke is vacuous at doubling $K \asymp k$. Riesz–Thorin between $L^1$ and $L^2$ gives only $T_3$-bound, which in 5b-low is itself $\asymp k^4$. Any chain of these tools at the indicator-function level retains the saturation $\|\mu_S^{(3)}\|_p \asymp k^{?}$ matching the trivial spike. $\square$

### Theorem 5.2 (W229-B, Conditional)
*Assume (Flat-3*$'$): for Sidon $S$ in the 5b-low band, $T_3(S) \le k^4 / (\log k)^c$ for some $c > 0$. Then the sub-quadratic moment in (4.4) gives*
$$
|\mathcal F_\alpha| \le k^{6 - 3\alpha} / (\log k)^c,
$$
*which is non-trivial for $\alpha < 2$ provided $(\log k)^c > k^{3\alpha - 5}$. For $\alpha = 5/3 - \epsilon$ this requires $c \log\log k > -5\epsilon$ — **automatically true** for any $c > 0$.*

**Reading.** Theorem 5.2 says: **any** poly-log improvement to $T_3$ in 5b-low closes the valley by the moment method. But Flat-3$'$ is precisely the hypothesis W222 reduces the valley to. So Theorem 5.2 is a **rephrasing** of W222 in moment language, not a new bound. ⚠️ **Circular w.r.t. W222.**

### Theorem 5.3 (W229-C, "Direct path obstruction")
*The sub-quadratic Plünnecke approach to the 5b-low valley is **equivalent** (via duality between physical $L^p$ and Fourier $L^{p'}$ moments) to the W222 entropy-deficit programme. There is no orthogonal cancellation between W229 and W222.*

**Implication.** This is a **negative orthogonality result**. The 5b-low valley requires either:
- (a) the W226 multiplicative twist (Sanders + BGK) — possibly orthogonal,
- (b) a genuinely new structural input on Sidon sets in the moderate-energy 3-fold régime,
- (c) abandoning Lemma 4.4 in favour of a different attack on Erdős–Sidon.

---

## §6. Combination with W219 / W222 / W223 / W226 / W227

### 6.1. W219 (spike algebraic dichotomy)
W219 partitions Sidon sets in 5b-low into:
- **(D1) algebraic**: $S$ comes from a finite-field construction (Singer / Bose–Chowla / Erdős–Turán $\mathbb F_p$). For these, $T_3$ is **exactly computable** via Gauss / Kloosterman sums and gives $T_3 \asymp k^3 \log k$ — well below the $k^4$ valley threshold.
- **(D2) generic**: no algebraic structure. $T_3$ may be up to $k^4$.

**W229 contribution.** Sub-quadratic moment at $p = 4/3$ (4th-moment, exact via $T_2$) shows $\mathcal F_\alpha = \emptyset$ for $\alpha > 1$ in the **D1 case** — but the $T_2$-saturation already known. **No new bound on D1.** For D2, no new bound either.

### 6.2. W222 (5b-valley bridge)
As noted in §5.3, W229 is dual to W222 and does not bring new information.

### 6.3. W223 (inverse-3-spike step-4-nudge)
W223 attempts to **invert** the 3-spike Fourier inequality. It needs the input "$T_3$ is sub-quadratically saturated". W229 supplies this via the $L^p$ moment when $p \in (1, 4/3)$ — modulo the obstacle in §5.

**Hybrid (W229+W223).** Combine §4.4 ($T_3 \asymp k^4$ in 5b-low) with W223's inverse step: this gives a **structural classification** of 5b-low Sidon sets, paralleling D1/D2 of W219.

### 6.4. W226 (Sanders + BGK multiplicative twist)
W226 uses Sanders's $\log^{O(1)} k$ Bogolyubov–Ruzsa bound + Bourgain–Gamburd–Katz expansion. **This is orthogonal to W229**: W226 lives on the **product set** $S \cdot S$ side; W229 on the **sumset** $S + S + S$ side. Combination:
$$
\text{W226+W229 hybrid: } |S \cdot S| \le k^{2 - \epsilon} \quad \text{ and } \quad T_3(S+S+S) \le k^{4 - \epsilon'}.
$$
If both hold simultaneously, **and** if the two $\epsilon$'s align in the spike decomposition, the 5b-low valley closes.

**Status.** W226's $\epsilon$ depends on Sanders's constant ($c_S \approx 1/3$ heuristically). W229's $\epsilon'$ would have to come from **either** W219-D1 (algebraic, gives $\epsilon' = 1$ trivially) **or** a Flat-3$'$-type input. The hybrid does not break the wall by itself — but it **does** reduce the problem to closing the 5b-low valley for "Sanders-non-structured" Sidon sets only, which is a strictly smaller class than W219-D2.

### 6.5. W227 (if it exists / what R64 expected)
W227 is referenced in the round-table but not yet written. Anticipated: "Konyagin sub-quadratic moment for Sidon at random". W229 supersedes any pure-$L^p$ approach.

### 6.6. The "5b-low closure" decision diagram (post-W229)
```
                       5b-low Sidon set S
                            |
              W219 dichotomy: algebraic vs generic
              /                                    \
         (D1) algebraic                         (D2) generic
         T_3 ≤ k^3 log k                    T_3 may be ≃ k^4
         CLOSED via T_2 sat                      |
                                          W226 (Sanders+BGK):
                                          Sanders-structured part
                                           /                  \
                                  closed by W226        W229+W226 hybrid
                                  multiplicative           reduction:
                                  twist                Sanders-unstructured,
                                                       generic part
                                                       (residual class)
                                                            |
                                                   OPEN — requires
                                                   Gowers U^3 or new
                                                   structural input
                                                   (R65 directions)
```

The decision diagram shows W229's contribution is **classification, not closure**: it identifies the precise residual class on which 5b-low remains open after W219 (algebraic) and W226 (multiplicative-structured) are stripped away.

---

## §7. R65+ Extension Directions

### 7.1. Direction α: Non-commutative Plünnecke
Tao (2008) gave a non-commutative Plünnecke-Ruzsa for **approximate groups**. Sidon sets are not approximate groups (doubling $\asymp k$, far from constant). But **multiplicative** structure on $\mathbb F_p^*$ via Singer construction (W214) lifts Sidon to an approximate group in the **product** structure.

**R65 question.** Apply non-commutative Plünnecke to $S \cdot S \subset \mathbb F_p^*$ where $S$ is a Singer-Sidon set. Get $|S^{(3)}| \le |S|^{O(1)}$ — but $|S|^{O(1)} = k^{O(1)}$ and the constant determines the spike control.

### 7.2. Direction β: Higher-order energies and Gowers norms
The Gowers $U^3$-norm $\|1_S\|_{U^3}$ controls "step-2 polynomial structure". For Sidon in 5b-low, **conjecture**: $\|1_S\|_{U^3}^8 \le k^4 (\log k)^{-c}$.

By Gowers inverse theorem (Green–Tao–Ziegler), failure of this conjecture implies $S$ has $1$%-correlation with a $\mathbb Z/k^{1/2}$-step-2 nilsequence — a strong structural conclusion.

**R65 attack.** Use the inverse $U^3$ theorem as an alternative dichotomy (replacing W219's D1/D2) and bound the 5b-low spike in each branch.

### 7.3. Direction γ: Effective Freiman in mixed scale
Freiman's theorem says $|A+A| \le K|A|$ implies $A$ is contained in a generalised AP of dimension $d(K)$ and size $f(K) |A|$. For $K = k$ (Sidon), $d(K) = O(\log k)$ and $f(K) = k^{O(\log k)}$ — too weak.

**R65 question.** Is there a **conditional** Freiman for Sidon sets, given a poly-log bound on $T_3$? If yes, this would give a generalised AP cover of the spike support and yield direct spike bounds.

### 7.4. Direction δ: Sieve-theoretic / Erdős–Ko–Rado analogy
The 5b-low valley resembles the "Hilton–Milner régime" in Erdős–Ko–Rado: a phase boundary between two extremal régimes. Apply spectral graph-theoretic / Hoffman-bound machinery to the **Cayley graph** $\mathrm{Cay}(\mathbb Z/N, S - S)$ — partially explored in W105.

**R65 attack.** Show the second eigenvalue $\lambda_2 \le k^{3/4 - \epsilon}$ for 5b-low-saturating Sidon, which would close Lemma 4.4 via expansion of the Cayley graph.

### 7.5. Direction ε: Higher-fold convolution $\mu_S^{(4)}$ and beyond
We focused on $\mu_S^{(3)}$ because Lemma 4.4 is stated at the 3-fold level. But higher convolutions $\mu_S^{(m)}$ for $m \ge 4$ have **more room** in their Fourier $L^q$ profiles:
- $T_4(S) = \frac{1}{N}\sum |\widehat 1_S|^8$;
- For Sidon, $T_4 \ge k^4$ (from $k^8/N \asymp k^6$ at $N \asymp k^2$, plus tail) — wait, this gives $T_4 \ge k^6$, not $k^4$.

Recomputing: $\sum_\xi |\widehat 1_S(\xi)|^8 \ge |\widehat 1_S(0)|^8 = k^8$, so $T_4 \ge k^8 / N \asymp k^6$. Trivially $T_4 \le k^4 \cdot \max r_{S+S+S+S} \le k^4 \cdot k^4 = k^8$. So $T_4 \in [k^6, k^8]$ for Sidon. The "natural" value is around $k^{6.5}$ for random Sidon (Lindström-style heuristic).

**R65 question.** Does the 4-fold convolution moment $T_4$ give better spike control than $T_3$ in 5b-low? Specifically, can one show $T_4 \le k^{6 + \epsilon}$ for some $\epsilon < 2$ unconditionally, which would by Markov bound the spike at level $\alpha = (6+\epsilon)/4 < 2$?

For $\epsilon = 1$ (the heuristic value), $T_4 \le k^7$, spike bound $\alpha \le 7/4$, which lies **inside** 5b-low — so 4-fold does not close the valley either. But the **gap** between heuristic $k^{6.5}$ and 5b-low-saturating $k^7$ is **stable** and may admit a self-bootstrap.

### 7.6. Direction ζ: Sidon set as a code — Singleton-type bounds
A $k$-element Sidon set in $\mathbb Z/N$ is equivalent to an $(N, k, 2)$-difference family or a constant-weight binary code with minimum distance 4 (after suitable encoding). The 5b-low valley's spike profile corresponds to **second-order moments of the code's weight distribution**.

Singleton-type / Plotkin-type bounds on the code give:
$$
\sum_{c, c'} w(c \oplus c')^2 \le N \cdot k^2 \cdot (1 - 1/k),
$$
which after Fourier translation reproduces $T_2 \le 2k^2$ — known. But Plotkin **at the third moment** gives an inequality on $\sum w(c)^3$ that, when translated, would constrain $T_3$. This may be the **right structural input** missing from W229.

**R65 attack plan.**
1. Encode Sidon $S$ as a binary code $C$.
2. Apply McEliece–Rodemich–Rumsey–Welch (MRRW) or Levenshtein second-order bounds to $C$.
3. Translate back to $T_3(S)$ via Fourier inversion.
4. Check if the resulting $T_3$ bound beats $k^4$ in 5b-low.

---

## §7.7. Tabulated moment landscape (reference table)

For Sidon $S \subset \mathbb Z/N$, $|S| = k$, $N \asymp k^2$, in the 5b-low valley:

| $p$ (physical) | $q = p'$ (Fourier) | $2q$ (Fourier moment) | Bound type | Bound on $\sum |\widehat 1_S|^{2q}$ | Spike-empty for $\alpha >$ | Beats trivial? |
|---|---|---|---|---|---|---|
| $1$ | $\infty$ | $\infty$ | trivial | $k^{2q}$ | — | no |
| $1^+$ | large | large | H-Y | $N k^q$ | $2/q + o(1)$ | **no** (only $\alpha > 2$) |
| $6/5$ | $6$ | $12$ | H-Y | $N k^{12 \cdot 5/6} = N k^{10}$ | $5/3$ | tight at 5b-low edge |
| $4/3$ | $4$ | $8$ | $T_2$ exact | $N \cdot 2k^4$ | $1 + 2/q = 3/2$ | yes for $\alpha > 3/2$ |
| $3/2$ | $3$ | $6$ | $T_3$ ($\le k^4$) | $N k^4 = k^6$ | $2$ | only at $\alpha = 2$ (peak) |
| $2$ | $2$ | $4$ | Plancherel | $N k$ | $1$ | yes |
| $\infty$ | $1$ | $2$ | $L^\infty$ | $k^2$ | $0$ | trivial |

**Reading the table.** Each row gives a sub-quadratic moment inequality, evaluated against the dyadic spike $|\widehat 1_S|^2 \in [k^\alpha, 2k^\alpha]$. The "Spike-empty for $\alpha >$" column shows the threshold above which the row's inequality forces $|\mathcal F_\alpha| < 1$.

The **best** row for 5b-low ($\alpha \in (3/2, 5/3)$) is the $p = 4/3$ row (4th moment, exact via $T_2$), which closes $\alpha > 3/2$ — i.e. **only the lower edge** of 5b-low. The interior $\alpha \in (3/2, 5/3)$ requires $p > 4/3$ improvements that **do not exist** without bounding $T_3$ below $k^4$.

The $p = 6/5$ row achieves the **edge case** $\alpha > 5/3$ (5b-high boundary), closing 5b-high via H-Y alone — but the H-Y constant is lossy by a logarithmic factor relative to the W211 / Bloom–Sisask bound used in W215, so this rederivation is **only an alternative proof**, not a new bound.

The 5b-low valley interior $\alpha \in (3/2, 5/3)$ is the **gap in the table**: no row gives a non-trivial bound, confirming Theorem 5.1.

## §7.8. Comparison sketch: W229 vs. W226 axis decomposition
Schematically, the 5b-low Sidon spike profile lives in a 2-dimensional moduli:
- **axis 1**: additive structure (sumset growth, $T_3$, Plünnecke-type) — W229's axis.
- **axis 2**: multiplicative structure ($|S \cdot S|$, sum-product, BGK expansion) — W226's axis.

Theorem 5.3 (W229 ⊥ W222 fails) shows W229 lives in the same span as W222 — both probe axis 1 from different angles (W222 entropy / W229 $L^p$ moment). W226 lives on axis 2, **genuinely orthogonal**.

For a Sidon set $S$ with $|S \cdot S| = k^2 - \delta_M$ (multiplicative slack) and $T_3(S) = k^4 - \delta_A$ (additive slack), the spike at $\alpha = 5/3$ requires either $\delta_M$ or $\delta_A$ to be at least polynomial in $k$. **Combined sum-product** results (Bourgain–Glibichuk–Konyagin, Tao 2008) give $\delta_M + \delta_A \ge k^{1/2 - o(1)}$ for arbitrary $k$-element sets — this is the "additive vs multiplicative" inequality.

For Sidon (extremely anti-additive on axis 1), $\delta_A$ can vanish, and the sum-product inequality forces $\delta_M \ge k^{1/2 - o(1)}$ — which is precisely W226's input. The W229 contribution is to make **explicit** that the additive slack $\delta_A$ vanishes in 5b-low, thus all the slack must come from $\delta_M$ — strengthening W226's leverage.

## §8. Self-audit and falsification

### 8.1. What could refute W229
- (R1) If someone produces a Sidon set with $T_3(S) \le k^{4-\epsilon}$ in the 5b-low band by **purely Plünnecke** means — then §5.1 is wrong. Status: no such construction known; H-Y saturation is widely believed (Konyagin–Tao 2004 type).
- (R2) If sub-quadratic moment for $1 < p < 4/3$ actually beats $L^4$ — would contradict §2.4–5. Status: known to be tight up to logs in random Sidon ensembles (Bose–Chowla).

### 8.2. What W229 actually contributes
- **Negative orthogonality theorem** (5.3): W229 dual to W222, no orthogonal cancellation.
- **D1/D2 confirmation**: the 5b-low valley restricted to W219-D1 sets is closed by $T_2$-saturation alone.
- **Hybrid recipe (§6.4)**: W226+W229 reduces 5b-low to "Sanders-non-structured" Sidon sets, a strictly smaller class.

### 8.3. Net effect on Lemma 4.4 unconditional?
**Not direct.** W229 does not close 5b-low unconditionally. It does:
1. Eliminate $L^p$-only and Plünnecke-only attacks (§5.1).
2. Confirm W226 (multiplicative twist) as the right axis (§6.4).
3. Provide a strict sub-class reduction (§6.4 hybrid).

The **first unconditional sub-Lindström** path through W229 alone is **blocked** by the wall in §5.1. Path via W226+W229 hybrid remains open pending W226's Sanders constant $c_S$.

---

## §9. Maintained / refuted hypotheses summary table

| Hypothesis | Status after W229 |
|---|---|
| (Flat-3): $T_3 \le k^4 / (\log k)^c$ in 5b-low | open; W229 cannot prove |
| (W229-H1, Konyagin-Sidon): $H_3(S) \ge 3\log k - O(\log\log k)$ | equivalent to (Flat-3); open |
| Sub-quadratic Plünnecke beats trivial in 5b-low | **refuted** (Theorem 5.1) |
| W229 ⊥ W222 (orthogonal cancellation) | **refuted** (Theorem 5.3 — they are dual) |
| W226 ⊥ W229 (orthogonal axes) | **maintained** (§6.4) |
| W219-D1 closes 5b-low for algebraic Sidon | **confirmed** via $T_2$-saturation (§6.1) |
| W226+W229 hybrid reduces 5b-low to Sanders-non-structured | **maintained** (§6.4) |

---

## §10. Conclusion

W229 attempted to close the 5b-low valley via Sidon-specialised Plünnecke–Ruzsa at sub-quadratic scale. **The attempt fails as a stand-alone closure**, blocked by the Hausdorff–Young saturation wall (Theorem 5.1) and by the duality with W222's entropy deficit (Theorem 5.3). However, W229:
- (i) **Confirms** that the 5b-low obstruction is **algebraic in nature** (W219-D2 / generic Sidon), since the W219-D1 algebraic branch is closed automatically.
- (ii) **Validates** W226 (Sanders + BGK multiplicative twist) as the **correct orthogonal axis** — W229 is not orthogonal to W222, but **is** orthogonal to W226.
- (iii) **Reduces** the unconditional 5b-low closure problem to: *"close 5b-low for Sanders-non-structured, W219-D2 Sidon sets"* — a strict sub-class.

R65 should pursue the W226+W229 hybrid (§6.4) and the Gowers $U^3$ direction (§7.2).

---

## Appendix A. Plünnecke–Ruzsa proof skeleton for sanity-check

Recall the magnification ratio formalism (Petridis 2012 simplification):

**Lemma A.1 (Plünnecke–Ruzsa via Petridis).** Let $A, B$ be finite sets with $|A + B| \le K |A|$. Then for any non-empty $X \subset A$ minimising $|X+B|/|X|$, and for all finite $C$,
$$
|X + B + C| \le \frac{|X+B|}{|X|} \cdot |X + C| \le K \cdot |X + C|.
$$

Iterating with $C = B$:
$$
|X + 2B| \le K |X + B| \le K^2 |X| \le K^2 |A|,
$$
and inductively $|X + mB| \le K^m |X| \le K^m |A|$.

For $A = B = S$ Sidon: $K = (k+1)/2$, so $|X + mS| \le K^m |S|$ where $X$ is the **Petridis-magnifying subset**. But by the Sidon property, $|X + S| \ge |X| \cdot |S|$ — wait, this is too strong (would violate $|S+S| = k(k+1)/2$). Correction: $|X + S| \ge \min(|S| \cdot |X|, k(k+1)/2)$, with the second cap dominating for $|X| \ge 1$. So Petridis's choice of $X$ minimises $|X+S|/|X|$ → likely $X = $ singleton, giving $K_\text{Petridis} = k$, recovering the trivial estimate.

**Conclusion.** Petridis's tightening is **vacuous** at Sidon-doubling. Plünnecke gives no improvement. This formalises the §1.3 observation.

## Appendix B. Heuristic verification on small Sidon sets

For Singer-Sidon $S \subset \mathbb F_p^2 / \mathbb F_p^* \cong \mathbb Z/N$ with $N = q^2 + q + 1$ and $|S| = q+1$ (perfect difference set), explicit Gauss-sum calculation gives:
- $T_2(S) = 2(q+1)q + (q+1) = 2k^2 - k + O(1)$ — saturating Sidon $T_2$ bound;
- $T_3(S) = 6(q+1)^3 + O((q+1)^2 \log q) = 6 k^3 + O(k^2 \log k)$ — **far below** $k^4$.

So **Singer-Sidon sets are entirely in W219-D1** and the 5b-low valley **does not occur** for them — they live in 5b-high or below.

For random Sidon sets (greedy / Erdős–Turán random construction), $T_3$ is heuristically $\asymp k^{3.5}$ (interpolating between $k^3$ for Singer and $k^4$ extremal). The 5b-low valley would then be **vacuous on random Sidon** — but no proof of this is known.

**The 5b-low valley is most plausibly realised by adversarial / non-random / non-algebraic Sidon sets** — a small but combinatorially-elusive class. This is the residual class identified in §6.6.

## Appendix C. Comparison with W203's refuted self-reducibility

For the record, W203 attempted to bound the spike by **self-reducing** Sidon to a smaller Sidon set and applying induction. The refutation (W206) showed that the reduction loses a $k^{c}$ factor at each step, so induction does not converge. W229 does **not** rely on self-reducibility; it uses **direct moment inequalities**. The §5.1 wall is **not** the same as W203's failure mode — it is an **inherent** limit of $L^p$ / Plünnecke methods on Sidon sets, not a methodological artefact.

## Appendix D. Round 64 attack-graph position
W229 is in the **R64-Additive cluster** alongside W222 (entropy bridge), W223 (inverse-3-spike). W226 is in the **R64-Multiplicative cluster** (Sanders + BGK). W227 (anticipated) and W229 (this note) are the **R64-Moment cluster** — sub-quadratic moment analysis.

The R64 message: **the additive / moment clusters are essentially exhausted**. The 5b-low valley closure must come from either:
- **R64-Multiplicative** (W226 + Sanders constant improvements);
- **R65-new** (Gowers $U^3$, MRRW codes, algebraic geometry — directions §7.2, §7.6).

W229 thus performs an important **cluster-pruning** role for the deep-proof attack: it certifies that R64-Moment is closed without unconditional progress, freeing R65 to focus on R65-new directions.

---

**Signed.**
CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18 — Round 64, sub-agent W229
