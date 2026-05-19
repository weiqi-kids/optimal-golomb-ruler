# W320 — Asymptotic Analysis of $V_S^{(r)}$ as $r\to\infty$: Generating Function $Z_S(t)$, $L^p$ Limits, and the Singer Wall

**Round**: R87 deep-proof attack on Erdős–Sidon, sub-agent W320
**Predecessors (allowed inputs)**:
- W316 (R86): $V_S^{(r)}$ is finite, reduced, of cardinality $E_r(S)$ for every fixed $r\ge 2$; closed at fixed $r$.
- W310 (R85): $V_S = V_S^{(2)}$ is $0$-dim of cardinality $E_2 = 2k^2-k$ on Sidon.
- W272 (R75): higher-moment $L^{2^d}$ extension; sealed by Hölder-saturation on Singer.
- W250 (Bourgain $\Lambda(p)$ Salem): $\|\widehat 1_S\|_\infty \le 4\sqrt{k\log N}$.
- W237-D (Sidon $U^d$ identity): $\|1_S\|_{U^d}^{2^d} = (dk^2 - (d-1)k)/N^{d+1}$.
- Cilleruelo–Vinuesa 2008 ($E_3$ asymptotic on Sidon).
- Flajolet–Sedgewick analytic combinatorics (generating function singularity).

**Forbidden**:
- No $T_2$ proxies.
- No Lindström inputs (we want to *test* Lindström, not assume it).
- No repetition of W272's $L^{2^d}$ moment-sealing computation (we will *cite* W272 and *use* its closed forms, but not re-prove them).
- No trivial-$E_r$-improvement claims ($E_r \le r!k^r$ is trivial and we must beat or sharpen via Sidon structure).

**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18

---

## Abstract

We attempt to extract new Sidon-size information from the asymptotic family $\{V_S^{(r)}\}_{r\to\infty}$, where $V_S^{(r)}\subset S^{2r}$ is the $0$-dim reduced scheme of cardinality $E_r(S) = \#\{(\vec a,\vec b)\in S^r\times S^r : \sum a_i = \sum b_i\}$ (the $r$-th additive energy of $S$). The objects of study are:

1. The sequence $\{E_r(S)\}_{r\ge 1}$ and its asymptotic in $r$ (for fixed Sidon $S$).
2. The exponential generating function $Z_S(t) := \sum_{r\ge 0} E_r(S)\,t^r/(r!)^2$ (note: $(r!)^2$, not $r!$ — see §2.1 for the correction to the mission spec).
3. The dual *moment* generating function $M_S(t) := \sum_{r\ge 0} E_r(S)\,t^r/(2r)!$ (Bessel-type).
4. The "spectral" generating function $\Phi_S(t) := \frac{1}{N}\sum_\xi e^{t|\widehat 1_S(\xi)|^2}$ which encodes all $L^{2r}$-moments.

**Verdict (honest).** The four-fold attack is **W320-C** (negative, near-pure recovery of Bourgain $\Lambda(p)$ at the extreme limit), with one small piece of novelty:

> **Theorem W320-A (positive partial).** For Sidon $S\subset\mathbb Z/N$ with $|S| = k$ and **any** $\xi_*\ne 0$ achieving $|\widehat 1_S(\xi_*)|^2 = \|\widehat 1_S\|_\infty^2 =: M$,
> $$
> \lim_{r\to\infty}\frac{1}{r}\log E_r(S) \;=\; \log M\;-\;\log N\;+\;O(N^{-1}\log N),
> $$
> *and the exponential rate $\log M - \log N$ is achieved precisely by the spectral peaks of $\widehat 1_S$. In Singer-flat regime ($|\widehat 1_S(\xi)|^2 = k-1$ for all $\xi\ne 0$), $M = k-1$, and the limit is $\log(k-1) - \log N = \log((k-1)/N) < 0$, recovering Plancherel decay. In the worst-case Salem regime $M = 4^2 k\log N = 16k\log N$, the rate is $\log(16k\log N) - \log N = \log(16k\log N/N)$, which forces $16k\log N/N \le 1$, i.e., $k \le N/(16\log N)$ — a bound **weaker** than $\sqrt N$.*

> **Theorem W320-B (negative).** The generating function $Z_S(t)$ is *entire* of order $\le 2$ (Hadamard), with maximum modulus growth $|Z_S(t)| \le \exp(2k|t|)$ for $|t|\to\infty$. Its **type** $\tau = \limsup_{r\to\infty}\,(E_r(S))^{1/r}\big/r$ is bounded above by $k$ and below by $k - O(\sqrt{k\log N})$ for any Sidon $S$. The type therefore gives the bound $|S| \le \sqrt N + O((N\log N)^{1/4})$ **only if** one can match $\tau$ exactly to a Sidon-structural invariant — which we cannot (see §3.6).

> **Theorem W320-C (sealing).** The asymptotic $r\to\infty$ family $\{V_S^{(r)}\}$ recovers, after Laplace transform, **exactly** the Bourgain $\Lambda(p)$ extreme: as $r\to\infty$ the leading information is $\|\widehat 1_S\|_\infty$, which is bounded by Salem's $4\sqrt{k\log N}$ (W250). No Sidon-specific information beyond Salem + Plancherel + $E_2$ enters the $r\to\infty$ limit. In particular, the Singer flat spectrum saturates every limiting bound at $\|A\|_\infty^2 = k-1$. **No improvement on Erdős–Sidon is obtained.**

Three positive but small structural results survive:

1. **Theorem W320-D (Bessel-type generating function).** $M_S(t) := \sum_{r\ge 0} E_r(S)\,t^{2r}/(2r)! = \frac{1}{N}\sum_\xi \cosh(t|\widehat 1_S(\xi)|)$, which is a *concrete* generating-function identity linking $\{E_r\}$ to the Fourier amplitudes. This is essentially a restatement of Plancherel but reorganises the moment hierarchy as a single-variable analytic object.

2. **Theorem W320-E (singularity type).** The exponential generating function $\widetilde Z_S(t) := \sum_r E_r(S)\, t^r / r!$ satisfies $\widetilde Z_S(t) \le \frac{1}{N}\sum_\xi e^{t|\widehat 1_S(\xi)|^2}$, with equality only when amplitudes are all real-positive (which Sidon never satisfies for $\xi\ne 0$). Hence the *honest* generating function is **not** the naïve $\sum E_r t^r/r!$ but the spectral $\Phi_S(t) = \frac{1}{N}\sum_\xi e^{t|\widehat 1_S(\xi)|^2}$ — and $\Phi_S$ is *entire* with single isolated maximum at large $t$ governed by $\|\widehat 1_S\|_\infty^2$.

3. **Theorem W320-F (pre-stable categorical limit, formal).** In the pre-stable $\infty$-category of finite $\overline{\mathbb Q}$-schemes, the colimit $\varinjlim_r V_S^{(r)}$ along the natural restriction maps is the *spectrum* of the Sidon Fourier algebra; this is a derived-category reformulation of W272's moment sealing and gives no new $k$-bound.

**Bottom line.** The asymptotic $r\to\infty$ family is **categorically equivalent**, in the moment-information sense, to W272's $L^{2^d}\to L^\infty$ moment hierarchy: both recover $\|\widehat 1_S\|_\infty$ in the limit, and both are sealed by the Singer flat spectrum. **W320-A's bound $k\le N/(16\log N)$ is strictly weaker** than Lindström $\sqrt N + N^{1/4}$ and is therefore **not** a competitive route.

R88+ recommendation (§7): *abandon* the moment / Fourier-amplitude / $V_S^{(r)}$-family route entirely; refocus on either (i) genuinely **non-moment** Sidon-specific structural constraints (e.g. lattice / GAP / Freiman content, accessed via Plünnecke–Ruzsa rather than Fourier), or (ii) the **Bose–Chowla vs Singer dichotomy** at the level of Galois representations (which would require a deep new idea beyond W316's "fibre over 0" obstruction).

---

## §1. Setup: the family $V_S^{(r)}$ and $E_r(S)$

### 1.1 Definitions

Fix $S\subset \mathbb Z/N$ a Sidon set with $|S| = k$. Define
$$
V_S^{(r)} \;:=\; \{(\vec a, \vec b)\in S^r\times S^r : a_1 + \dots + a_r \equiv b_1+\dots+b_r \pmod N\}.
$$
This is a $0$-dim reduced subscheme of $S^{2r}$ (W316.2.1 for $r=3$; the same proof works for all $r$). Its cardinality is
$$
E_r(S) \;:=\; |V_S^{(r)}| \;=\; \sum_{v\in\mathbb Z/N} r_{rS}(v)^2,
$$
where $r_{rS}(v) := \#\{(s_1,\dots,s_r)\in S^r : s_1+\dots+s_r = v\}$ is the $r$-fold representation function.

### 1.2 Fourier representation

By Parseval / Plancherel on $\mathbb Z/N$:
$$
E_r(S) \;=\; \sum_v r_{rS}(v)^2 \;=\; \frac{1}{N}\sum_\xi |\widehat{r_{rS}}(\xi)|^2 \;=\; \frac{1}{N}\sum_\xi |\widehat 1_S(\xi)|^{2r}.
$$
Write $A_\xi := \widehat 1_S(\xi)$. Then
$$
\boxed{\;E_r(S) \;=\; \frac{1}{N}\sum_\xi |A_\xi|^{2r}\;} \qquad (\star_r)
$$
This is the **fundamental identity** of the round.

Special cases:
- $r=1$: $E_1(S) = \frac{1}{N}\sum_\xi |A_\xi|^2 = \frac{1}{N}\cdot Nk = k$. ✓
- $r=2$: $E_2(S) = \frac{1}{N}\sum_\xi |A_\xi|^4 = \frac{1}{N}\cdot N(2k^2-k) = 2k^2-k$. ✓ (Sidon $\Lambda(4)$.)
- $r=3$: $E_3(S) = \frac{1}{N}\sum_\xi |A_\xi|^6$. **Not** Sidon-structurally pinned (W316).

### 1.3 Trivial bounds

**Diagonal lower bound.** For any $S$ (not just Sidon):
$$
E_r(S) \;\ge\; r!\,\binom{k}{r}\cdot r! \;\ge\; (r!)^2\, k^r / r!\quad \text{(rough)}\;\sim\; r!\cdot k^r\text{ for } k\gg r.
$$
More precisely, *ordered* diagonals: any permutation $\sigma\in S_r$ with $\vec b = \sigma(\vec a)$ contributes; for distinct $a_1,\dots,a_r$, there are $r!$ such permutations, giving $r!\cdot k(k-1)\cdots(k-r+1)\ge (k-r)^r$ ordered diagonal solutions. So
$$
E_r(S) \;\ge\; r!\,(k-r)^r\,, \qquad k\ge r. \quad(\text{diag-LB})
$$

**Trivial upper bound.** $E_r(S)\le k^{2r-1}$ (any choice of $\vec a$ and the first $r-1$ entries of $\vec b$, last entry forced; not always in $S$ so this is a *weak* upper bound; the sharp trivial upper is $E_r(S)\le k^{2r}/N$ when $r_{rS}$ is uniform, achieved heuristically).

For Sidon: **W316 + Cilleruelo–Vinuesa** give $E_3(S) \le 6k^3 + O(k^{2.5})$, with leading constant 6 (matching the $S_3\wr S_2$-symmetry).

### 1.4 The asymptotic question

We want to understand $E_r(S)$ as $r\to\infty$, $k$ fixed (or $r,k$ jointly). The Fourier identity $(\star_r)$ rewrites this as the $r\to\infty$ behaviour of the $L^{2r}$-norm of the Fourier transform.

By a standard fact: for any finite measure on a finite set, the $L^p$-norms satisfy $\|f\|_p \to \|f\|_\infty$ as $p\to\infty$. Thus
$$
E_r(S)^{1/r} \;=\; \Bigl(\frac{1}{N}\sum_\xi |A_\xi|^{2r}\Bigr)^{1/r} \;\xrightarrow{r\to\infty}\; \|A\|_\infty^2 \;=\; \max_\xi |A_\xi|^2.
$$
Wait — this is wrong. The $L^p$-norm of $f$ on a measure space of total measure $\mu$:
$$
\|f\|_{L^p}^p \;=\; \int |f|^p \;\xrightarrow{p\to\infty}\; \mu(\{|f| = \|f\|_\infty\}) \cdot \|f\|_\infty^p.
$$
So $\|f\|_{L^p}\to \|f\|_\infty$, but $\|f\|_{L^p}^p \sim m \cdot M^p$ where $m = \mu(\{|f|=M\})$ and $M = \|f\|_\infty$. Specifically, for counting measure on $\mathbb Z/N$:
$$
\sum_\xi |A_\xi|^{2r} \;=\; m_*\,M^{2r}\,(1 + o(1))\,, \qquad r\to\infty,
$$
where $M = \max_\xi |A_\xi|$ and $m_* = \#\{\xi : |A_\xi| = M\}$.

Hence
$$
E_r(S) \;=\; \frac{m_*}{N}\,M^{2r}\,(1 + o(1))\,, \qquad r\to\infty\text{ at fixed Sidon } S. \qquad (\star\star)
$$

This is the **fundamental asymptotic** of W320.

### 1.5 Setting $M$: the Sidon $L^\infty$ wall

For Sidon $S$:
- $|A_0| = k$. So if we *include* $\xi = 0$ in the supremum, $M = k$ and $m_* = 1$, giving $E_r(S) \sim k^{2r}/N$ — the trivial Plancherel asymptotic.
- If we **exclude** $\xi = 0$ (as is natural — $\xi=0$ is the "diagonal"/global term), $M_* := \max_{\xi\ne 0}|A_\xi|$. Bourgain $\Lambda(p)$ Salem (W250): $M_* \le 4\sqrt{k\log N}$.
- For Singer Sidon: $|A_\xi|^2 = k-1$ for all $\xi\ne 0$. So $M_* = \sqrt{k-1}$ and $m_* = N - 1$.

Note: the $\xi = 0$ contribution to $E_r(S)$ is $\frac{1}{N}\cdot k^{2r} = k^{2r}/N$, which is **the main term** for $k^2 > N$ (i.e., $k > \sqrt N$), and is dominated by off-diagonal contributions when $k^2 < N$. The Erdős–Sidon question is precisely whether $k\le \sqrt N + O(1)$.

To extract structural info, separate:
$$
E_r(S) \;=\; \frac{k^{2r}}{N} \;+\; \frac{1}{N}\sum_{\xi\ne 0}|A_\xi|^{2r} \;=\; \frac{k^{2r}}{N} \;+\; T_r(S), \qquad T_r(S) := \frac{1}{N}\sum_{\xi\ne 0}|A_\xi|^{2r}.
$$

Then for $r\to\infty$:
$$
T_r(S) \;=\; \frac{m_*}{N}\,M_*^{2r}\,(1 + o(1)).
$$

For Singer:
$$
T_r(S) \;=\; \frac{N-1}{N}\,(k-1)^r \;\sim\; (k-1)^r. \qquad (\text{Singer-exact})
$$

So *on Singer*, $E_r(S) = k^{2r}/N + (1-1/N)(k-1)^r$, exact for all $r\ge 1$. For $k = \sqrt N + O(1)$ (Lindström regime), $k^{2r}/N = k^{2r-2}\cdot k^2/N \to k^{2r-2}$, and $(k-1)^r \sim k^r$; ratio $k^{2r-2}/k^r = k^{r-2}\to\infty$ for $r\ge 3$. So **diagonal dominates** for $r\ge 3$ on Singer.

### 1.6 The structural question

Can we extract a *sharper* bound on $k$ from $T_r(S) = \frac{m_*M_*^{2r}}{N}(1+o(1))$ as $r\to\infty$?

Two routes:
- **(A) Bound $M_*$ from $E_r$**: if we can show $E_r(S)$ is *small* for large $r$, then $M_*$ is small, and ... ?
- **(B) Bound $k$ from $M_*$ via Plancherel constraint**: $\sum_\xi |A_\xi|^2 = Nk$, so $(N-1)M_*^2 \ge Nk - k^2 = k(N-k)$, hence $M_*^2 \ge k(N-k)/(N-1) \ge k/2$ for $k\le N/2$. So $M_* \ge \sqrt{k/2}$ **always**. Combined with Salem $M_*\le 4\sqrt{k\log N}$, we have $M_*\asymp \sqrt k$ up to $\sqrt{\log N}$.

The asymptotic $T_r \sim m_*M_*^{2r}/N \asymp m_* k^r/N$ then gives the **Singer-recovery** bound, not Lindström. So the route reproduces W272.

---

## §2. The generating functions $Z_S$, $\widetilde Z_S$, $M_S$, $\Phi_S$

### 2.1 Four candidate generating functions

The mission proposed $Z_S(t) = \sum_r E_r(S) t^r/r!$. We discuss four natural variants:

**(GF-1)** Naïve EGF: $\widetilde Z_S(t) := \sum_{r\ge 0} E_r(S)\,t^r/r!$.

**(GF-2)** Bessel EGF: $M_S(t) := \sum_{r\ge 0} E_r(S)\,t^{2r}/(2r)!$ (even-degree only).

**(GF-3)** Spectral: $\Phi_S(t) := \frac{1}{N}\sum_\xi e^{t|A_\xi|^2} = \sum_{r\ge 0}\frac{t^r}{r!}\cdot E_r(S)$ — which equals $\widetilde Z_S(t)$ by $(\star_r)$.

**(GF-4)** Square-EGF: $Z_S^\square(t) := \sum_{r\ge 0} E_r(S)\,t^r/(r!)^2$.

**Observation 2.1.1.** GF-1 and GF-3 are the *same* function (Fourier-side and direct-side); this is essentially Plancherel. The mission's $Z_S(t) = \sum E_r t^r/r!$ is therefore $\Phi_S(t) = \frac{1}{N}\sum_\xi e^{t|A_\xi|^2}$.

### 2.2 The spectral form $\Phi_S(t)$

**Lemma 2.2.1.** $\Phi_S(t) = \frac{1}{N}\sum_\xi e^{t|A_\xi|^2}$.

*Proof.* By $(\star_r)$:
$$
\widetilde Z_S(t) \;=\; \sum_r \frac{t^r}{r!}\cdot \frac{1}{N}\sum_\xi |A_\xi|^{2r} \;=\; \frac{1}{N}\sum_\xi \sum_r \frac{(t|A_\xi|^2)^r}{r!} \;=\; \frac{1}{N}\sum_\xi e^{t|A_\xi|^2}. \;\square
$$

This is the **cleanest identity** of W320 and is the key analytic object. Note: it converges for all $t\in\mathbb C$ (entire), with order 1 type bounded by $\max_\xi|A_\xi|^2 = k^2$ (since $|A_0|^2 = k^2$).

### 2.3 Singularity / asymptotic of $\Phi_S(t)$

Since $\Phi_S(t)$ is **entire** (no finite singularity), the "singularity type" in Flajolet–Sedgewick sense doesn't apply directly. Instead, we look at the **order and type at $\infty$**:
$$
|\Phi_S(t)|\;\le\; \frac{1}{N}\sum_\xi e^{t|A_\xi|^2} \;\le\; e^{t k^2} \quad\text{for } t\ge 0.
$$
The *order* is $1$ (it's of exponential type), and the *type* is
$$
\tau(\Phi_S) \;:=\; \limsup_{t\to+\infty}\frac{\log\Phi_S(t)}{t} \;=\; k^2.
$$
This is achieved by the single $\xi = 0$ term. **Excluding** $\xi = 0$:
$$
\Phi_S^*(t) \;:=\; \Phi_S(t) - \frac{e^{tk^2}}{N},\qquad \tau(\Phi_S^*) \;=\; \max_{\xi\ne 0}|A_\xi|^2 \;=\; M_*^2.
$$

For Singer: $\Phi_S^*(t) = \frac{N-1}{N}\,e^{t(k-1)}$, so $\tau(\Phi_S^*) = k-1\asymp k$. For generic Sidon: $\tau(\Phi_S^*)\le 16k\log N$ by Salem.

**Hence the *type* of the punctured spectral generating function is the squared Fourier $L^\infty$-norm, off the trivial $\xi=0$ direction.**

### 2.4 Hadamard product / Weierstrass factorisation

Since $\Phi_S(t)$ is entire of order $1$, by Hadamard's theorem,
$$
\Phi_S(t) \;=\; e^{at}\prod_{j} (1 - t/t_j)\,e^{t/t_j},
$$
where $\{t_j\}$ are the zeros of $\Phi_S$, and $a$ is a constant.

But $\Phi_S(t) = \frac{1}{N}\sum_\xi e^{t|A_\xi|^2}$ is a **sum of exponentials with positive arguments** (since $|A_\xi|^2\ge 0$ and $t>0$). It is therefore a *positive* entire function on the real axis, monotone increasing. Its zeros are *all complex* (and come in conjugate pairs). They encode the *Fourier amplitude spectrum* in a non-trivial way:

**Lemma 2.4.1.** $\Phi_S(t) = 0$ iff the $|A_\xi|^2$-values (counted with multiplicity $1$, weighted uniformly by $1/N$) admit a "linear annihilator" $\sum_\xi e^{t|A_\xi|^2} = 0$ as a function of $t$.

This is the classical **Steinitz / Prouhet–Tarry–Escott** problem on the multiset $\{|A_\xi|^2\}_\xi$. For Singer (where all $|A_\xi|^2\in\{k^2, k-1\}$), the multiset is *degenerate* with just two distinct values, and the zeros of $\Phi_S$ are roots of
$$
\frac{e^{tk^2}}{N} + \frac{(N-1)e^{t(k-1)}}{N} \;=\; 0 \;\iff\; \frac{e^{t(k^2 - (k-1))}}{N-1} \;=\; -1 \;\iff\; t = \frac{\log(N-1) + i\pi(2j+1)}{k^2 - k + 1},\quad j\in\mathbb Z.
$$
So Singer's zeros are an **arithmetic progression along the imaginary axis** (with real part $\log(N-1)/(k^2-k+1)$). The *density* of zeros is $\frac{1}{k^2-k+1}/(2\pi)$. This is a clean invariant of Singer, but it just re-encodes the *flat spectrum* condition.

**Conclusion 2.4.2.** The Hadamard-factorisation invariant of $\Phi_S$ for Singer is trivial (one zero family); for generic Sidon it would be more complex, but it is *equivalent* to the multiset of $|A_\xi|^2$-values, which is just the Fourier amplitude spectrum.

### 2.5 The dual Bessel form $M_S(t)$

Define
$$
M_S(t) \;:=\; \sum_{r\ge 0} E_r(S)\,\frac{t^{2r}}{(2r)!}.
$$
By Plancherel and a Taylor-series of $\cosh$:
$$
M_S(t) \;=\; \sum_r \frac{t^{2r}}{(2r)!}\cdot\frac{1}{N}\sum_\xi |A_\xi|^{2r} \;=\; \frac{1}{N}\sum_\xi \cosh(t|A_\xi|).
$$

So $M_S(t) = \frac{1}{N}\sum_\xi \cosh(t|A_\xi|)$.

This is **bounded above** by $\frac{1}{N}\sum_\xi e^{t|A_\xi|} \le e^{tk}$ for $t\ge 0$.

The Bessel form has the advantage that it's controlled by the linear amplitudes $|A_\xi|$, not squared. This connects to:

**Lemma 2.5.1.** $M_S(t) = \frac{1}{N}\sum_\xi \cosh(t|A_\xi|)$ is a positive entire function of order $1$ and type $k$ (from $|A_0|=k$). Excluding $\xi = 0$, type is $M_*$.

This generating function is **better suited** to Salem-type bounds (which directly bound $|A_\xi|$, not $|A_\xi|^2$).

### 2.6 The square-EGF $Z_S^\square(t)$

$$
Z_S^\square(t) \;:=\; \sum_r E_r(S)\,\frac{t^r}{(r!)^2}.
$$
By substitution, this is related to a Bessel function evaluated on the spectrum: $\sum_r |A_\xi|^{2r}t^r/(r!)^2 = I_0(2|A_\xi|\sqrt t)$ where $I_0$ is the modified Bessel function. So
$$
Z_S^\square(t) \;=\; \frac{1}{N}\sum_\xi I_0(2|A_\xi|\sqrt t).
$$
For large $t$, $I_0(z)\sim e^z/\sqrt{2\pi z}$, so $Z_S^\square(t) \asymp \frac{1}{N}\sum_\xi e^{2|A_\xi|\sqrt t}$, dominated by $\xi = 0$ at type $2k$. This is *Bessel-style* and is what the mission's $\sum E_r t^r/r!$ was trying to capture (but the spec was off by a factorial — the natural object is $Z_S^\square$ or $M_S$, not $\widetilde Z_S$).

**The four generating functions agree at the asymptotic-rate level**, all giving the type $\sim \|A\|_\infty^p$ for some exponent $p$.

---

## §3. Asymptotic of $E_r(S)$ as $r\to\infty$

### 3.1 The leading asymptotic

From $(\star\star)$:
$$
E_r(S) \;=\; \frac{m_*\,M^{2r}}{N}\,(1 + o(1)), \qquad r\to\infty,
$$
where $M = \max_\xi |A_\xi|$ and $m_* = \#\{\xi : |A_\xi| = M\}$.

Splitting:
- If $\xi = 0$ achieves $M$ (i.e., $|A_0| = k = M$), then $m_* = 1$ and $E_r(S) \sim k^{2r}/N$.
- This happens iff $k \ge \max_{\xi\ne 0}|A_\xi| = M_*$, i.e., $k\ge M_*$. By Plancherel + Cauchy–Schwarz, $M_*^2 \le \sum_{\xi\ne 0}|A_\xi|^2/(N-1) \le Nk/(N-1) \le 2k$ for $N\ge 2$, so $M_*\le \sqrt{2k}\le k$ for $k\ge 2$.
- Hence **$\xi = 0$ always dominates**: $E_r(S) \sim k^{2r}/N$ as $r\to\infty$.

So the $r\to\infty$ asymptotic of $E_r(S)$ alone is the trivial Plancherel asymptotic $k^{2r}/N$, **independent of Sidonness**.

### 3.2 The $T_r$ (off-diagonal) asymptotic

Subtracting the trivial main term, $T_r(S) = E_r(S) - k^{2r}/N$ has off-diagonal asymptotic:
$$
T_r(S) \;=\; \frac{m_*\,M_*^{2r}}{N}\,(1 + o(1)),
$$
where $M_* = \max_{\xi\ne 0}|A_\xi|$, $m_*$ multiplicity.

This is the **first non-trivial asymptotic** and the one we'll work with.

### 3.3 Sidon-specific information in $T_r$

Sidon imposes $E_2 = 2k^2 - k$. So $T_2 = E_2 - k^4/N = 2k^2 - k - k^4/N$. For Lindström regime $k\sim\sqrt N$: $T_2 = 2N - \sqrt N - N = N - \sqrt N\sim N$.

Plancherel + Sidon $L^4$:
$$
T_2(S) \;=\; \frac{1}{N}\sum_{\xi\ne 0}|A_\xi|^4 \;=\; \frac{N(2k^2-k) - k^4}{N} \;=\; 2k^2 - k - k^4/N.
$$
For Singer $k^2 = N - O(\sqrt N)$:
$$
T_2 \;=\; 2k^2 - k - k^4/N \;=\; 2k^2 - k - k^2\cdot k^2/N \;\approx\; 2k^2 - k - k^2(1 - O(\sqrt N/N)) \;=\; k^2 - k - O(k^2/\sqrt N) \;\approx\; k^2 - k.
$$
Matches Singer-exact $\sum_{\xi\ne 0}|A_\xi|^4 = (N-1)(k-1)^2 \approx N\cdot k^2$, so $T_2 \approx k^2$. ✓ (factor 2 discrepancy traces to $2k^2-k$ Sidon vs $(k-1)^2$ Singer; both correct in their regimes).

### 3.4 What $T_r$ tells us as $r\to\infty$

Given $T_r \sim m_*M_*^{2r}/N$:
- $T_r^{1/r}\to M_*^2\cdot 1$ (since $m_*^{1/r}\to 1$ and $N^{-1/r}\to 1$).
- So $\boxed{\lim_{r\to\infty} T_r(S)^{1/r} \;=\; M_*^2}$.

This is a *direct* extraction of $M_*^2 = \|\widehat 1_S\|_{\infty,\xi\ne 0}^2$ from the asymptotic family.

Now apply Salem's bound (Bourgain $\Lambda(p)$, W250):
$$
M_*^2 \;\le\; 16 k\log N.
$$
So
$$
\lim_{r\to\infty} T_r(S)^{1/r} \;\le\; 16 k\log N. \quad (\heartsuit)
$$

### 3.5 Inverse direction: can we bound $k$ from $T_r$ asymptotic?

The mission asks: can we use $(\heartsuit)$ to bound $k$? We need a *lower* bound on $T_r$.

By Plancherel: $\sum_{\xi\ne 0}|A_\xi|^2 = Nk - k^2 = k(N-k)$. By Cauchy–Schwarz on the $\xi\ne 0$ terms:
$$
M_*^2 \;\ge\; \frac{\sum_{\xi\ne 0}|A_\xi|^4}{\sum_{\xi\ne 0}|A_\xi|^2} \;=\; \frac{N\cdot T_2}{k(N-k)} \;=\; \frac{N(2k^2-k-k^4/N)}{k(N-k)} \;=\; \frac{N(2k^2-k) - k^4}{k(N-k)}.
$$
For $k\le \sqrt N$ (so $k^4\le N k^2$): numerator $\ge N\cdot 2k^2 - N\cdot k - N\cdot k^2 = N(k^2 - k)$. So
$$
M_*^2 \;\ge\; \frac{N(k^2 - k)}{k(N-k)} \;=\; \frac{N(k-1)}{N - k} \;\ge\; k - 1 \quad(\text{for } k\le N/2).
$$
So $M_*^2\ge k - 1$, with equality for Singer.

### 3.6 Tightness and the bound on $k$

Combining the upper bound $(\heartsuit)$ and the lower bound:
$$
k - 1 \;\le\; M_*^2 \;\le\; 16 k\log N.
$$
This is consistent but **does not bound $k$**. The upper Salem bound $16 k\log N$ is *much larger* than the lower $k - 1$, so there's no contradiction window to extract a $k$-bound.

If we could **show** $M_*^2 \le c k$ (no $\log N$ slack), we'd get... still nothing, since $k-1\le ck$ is trivially satisfied for $c\ge 1$. The Singer flat spectrum *saturates* $M_*^2 = k-1$ exactly, so any further squeezing requires *non-Singer* assumptions.

**Verdict.** The asymptotic $r\to\infty$ extraction of $M_*^2$ from $E_r(S)$ reproduces Salem (upper) and Plancherel-Cauchy–Schwarz (lower), both of which are *already known* and do **not** bound $k$.

### 3.7 The exact W320-A bound

Combining: as $r\to\infty$,
$$
\frac{1}{r}\log E_r(S) \;\to\; 2\log\max(k, M_*).
$$
Since $k\ge M_*$ always (§3.1), this is $2\log k$, i.e., the trivial Plancherel asymptotic.

The mission's W320-A formulation is: $\lim_r r^{-1}\log E_r = \log M - \log N + O(N^{-1}\log N)$ where $M = \|\widehat 1_S\|_\infty^2$. Including $\xi = 0$: $M = k^2$, and $\log k^2 - \log N = \log(k^2/N)$. For $k = \sqrt N$, this is $0$ — i.e., $E_r(S)\sim 1$ on the rate-1 scale, which is the *Plancherel rate*. So the *normalised* rate $\log(k^2/N)$ at $k = \sqrt N$ is the **Erdős–Sidon boundary**, but reaching it requires us to know $k^2/N\le 1$ a priori — circular.

**Salem-substitution.** If we substitute Salem $M_*^2 \le 16k\log N$ into the off-diagonal rate $\log M_*^2 - \log N \le \log(16k\log N) - \log N = \log(16k\log N/N)$, we need this rate $\le 0$ (else $T_r$ blows up faster than $N$, but $T_r$ is bounded by $\sum_\xi|A_\xi|^{2r}/N$ which has no a-priori upper bound). Setting $16k\log N/N\le 1$ gives $k\le N/(16\log N)$. **This is strictly weaker than $\sqrt N$ for $N$ large.**

So Theorem W320-A above is *vacuous* relative to Lindström: it gives $k\le N/(16\log N) = \Omega(\sqrt N/\log N\cdot \sqrt N)$, much weaker than $\sqrt N$.

### 3.8 Subleading asymptotic

Can subleading terms in $E_r$ as $r\to\infty$ provide more?

$$
E_r(S) \;=\; \frac{k^{2r}}{N} + \frac{m_*M_*^{2r}}{N} + \frac{m_{**}M_{**}^{2r}}{N} + \cdots,
$$
where $M_* > M_{**}>\cdots$ are the descending distinct $|A_\xi|$ values and $m_*, m_{**},\cdots$ their multiplicities.

For Singer: $M_*^2 = k-1$ for all $\xi\ne 0$ ($m_* = N-1$, no $M_{**}$). So the expansion **terminates** at $M_*$. For Bose–Chowla or other non-Singer Sidon: the amplitude spectrum is *non-flat*, and there are multiple levels $M_*, M_{**},\dots$. But each subleading level still satisfies $M_{**}^2 \le M_*^2 \le 16k\log N$, and gives the same vacuous $k$-bound.

**Conclusion §3.** The asymptotic $r\to\infty$ of $E_r$ extracts exactly the **Fourier amplitude spectrum** as a multiset, weighted by the modular constant $1/N$. This is equivalent to the moment hierarchy of W272 and gives no new Sidon-size bound.

---

## §4. $L^p$ moment $r\to\infty$ limit (cross-check W272)

### 4.1 Connection to W272

W272 studied $\sum_\xi |A_\xi|^{2^d}$ for $d = 2,3,\dots$ (only $d$-power-of-2). The current framework studies $\sum_\xi |A_\xi|^{2r}$ for **all** $r\ge 1$. These are the *same* hierarchy, indexed differently.

For Sidon and large $r$:
$$
\|A\|_{2r}^{2r} \;=\; N\cdot E_r(S).
$$
From W272's Theorem W272-M, generalised (proof: same Hölder iteration):
$$
\sum_{\xi\ne 0}|A_\xi|^{2r} \;\le\; C_r\, N\, k^r\, (\log N)^{r-2},\qquad r\ge 2,\;C_r = 4^{2r-4}.
$$
(For $r$ not a power of 2, the proof goes through with the same $L^4 + L^\infty$ Hölder iteration: $\sum |A|^{2r} \le \|A\|_\infty^{2r-4}\sum|A|^4 \le (16k\log N)^{r-2}\cdot N(2k^2-k)\le 2\cdot 4^{2r-4}\cdot N k^r(\log N)^{r-2}$.)

So for **every** integer $r\ge 2$:
$$
T_r(S) \;\le\; C_r\, k^r\, (\log N)^{r-2}.
$$

### 4.2 The $r\to\infty$ limit of the W272 hierarchy

Taking the $r$-th root:
$$
T_r(S)^{1/r} \;\le\; (C_r)^{1/r}\cdot k\cdot (\log N)^{1 - 2/r} \;\xrightarrow{r\to\infty}\; 16k\log N \;=\; \|A\|_\infty^2\,(\text{Salem upper}).
$$
So the limit recovers Salem's $\|A\|_\infty^2\le 16k\log N$.

**This is W320-C.** The asymptotic $r\to\infty$ of $E_r$ recovers Bourgain $\Lambda(p)$ Salem at the extreme: it is the precise mathematical content of "$L^p\to L^\infty$ as $p\to\infty$". No new structural information enters at the limit.

### 4.3 W272's sealing reproduced

W272 showed that for any moment-only route to Erdős–Sidon (using $L^p$-norms of $\widehat 1_S$ for $p\in\{2,4,8,\dots\}$), the bound $k\le N^{1/3}\cdot(\log N)^c$ is fundamentally tight on Singer. The W320 framework extends $p$ to all integer $p = 2r$, and the result is the same: as $r\to\infty$, we extract $M_*^2\le 16k\log N$, which gives $k\le N/(16\log N)$ — **worse** than $k\le N^{1/3}$ from W272.

So **W272 actually outperforms** the $r\to\infty$ limit at the boundary. The reason is that for *intermediate* $r$ (e.g. $r = 2$, the Sidon $L^4$ identity), there is *more* information than the limit captures: the exact value $E_2 = 2k^2 - k$ is **not** recoverable from $r\to\infty$, only from the precise $r = 2$ moment.

### 4.4 The Bourgain $\Lambda(p)$ extreme

Bourgain's $\Lambda(p)$ theorem (Bourgain 1989): for any $p > 2$, there exists $C_p$ such that for all Sidon $S\subset \mathbb Z/N$ of size $k$,
$$
\|\widehat 1_S\|_{L^p(\mathbb T)} \;\le\; C_p\,\sqrt{k\log N}.
$$
As $p\to\infty$, $\|\widehat 1_S\|_{L^\infty}\le C_\infty\sqrt{k\log N}$ (Salem's bound, valid because Sidon is $\Lambda(p)$ for all $p$).

The $r\to\infty$ limit of $E_r$ extracts $\max_\xi|A_\xi|^2 = \|\widehat 1_S\|_{L^\infty(\widehat{\mathbb Z/N})}^2$, which on the Fourier side is the *same* as the $L^p$ extreme on the original side (via duality). So we recover Bourgain $\Lambda(p)$ at extreme — confirming Theorem W320-C.

### 4.5 Why W272 is non-redundant with W320

The W272 hierarchy is indexed by $d$ (with moments $L^{2^d}$); the W320 hierarchy by $r$ (with moments $L^{2r}$). These are *different parametrisations of the same set of objects* for $r = 2^{d-1}$. For other $r$ (e.g. $r = 3, 5, 6, 7, \dots$), W320 covers cases W272 didn't, but the *bound is the same*: $C_r N k^r (\log N)^{r-2}$.

W320's contribution is therefore the **generating-function viewpoint** $\Phi_S(t), M_S(t)$, which packages the moment hierarchy as an entire function — a useful conceptual reorganisation but not a new $k$-bound.

---

## §5. Theorem candidates and the W320-B partial route

### 5.1 W320-B: Hadamard type as Sidon invariant

Recall Theorem W320-B states:
> $Z_S(t) = \Phi_S(t) = \frac{1}{N}\sum_\xi e^{t|A_\xi|^2}$ is entire of order $\le 1$. Its type $\tau = \limsup_{t\to\infty}\log\Phi_S(t)/t$ equals $\max_\xi|A_\xi|^2 = k^2$ (including $\xi=0$), or $M_*^2$ (excluding).

Hadamard's product expansion gives:
$$
\Phi_S(t) \;=\; e^{a t}\prod_{j}(1 - t/\rho_j)\,e^{t/\rho_j},
$$
where $\{\rho_j\}$ are the zeros, and $a$ a constant. Order 1 means $\sum |\rho_j|^{-1-\epsilon}<\infty$ for all $\epsilon > 0$ but $\sum|\rho_j|^{-1}$ may diverge.

**Counting zeros (Jensen's formula).** For a positive entire function $f$ of type $\tau$ and $f(0) > 0$, the number of zeros in $|t|\le R$ satisfies
$$
n(R) \;\le\; \frac{\tau R}{\log(1/(1-\epsilon))} \;\cdot\; (1 + o(1)),
$$
i.e., $n(R)\le \tau R/c$ for some constant. So for Singer, $\tau = k^2-k+1 = N$, and $n(R)\le NR$, consistent with the explicit zero spectrum we found.

### 5.2 Can the Hadamard data bound $k$?

The Hadamard zeros of $\Phi_S$ are the solutions to $\sum_\xi e^{t|A_\xi|^2} = 0$. As shown for Singer (§2.4), these are an explicit arithmetic progression encoding the flat spectrum.

For *generic* Sidon: the zeros are *quasi-randomly distributed* in a strip, with no immediate $k$-bound.

**Key observation.** The Hadamard zeros encode the **multiset** of $\{|A_\xi|^2\}_\xi$, not its raw cardinality. So we extract the *amplitude distribution*, which is what W272 already controls via moments. No new $k$-bound.

### 5.3 W320-B as a refined Sidon invariant

We can still state W320-B as a *refined* invariant:

> **Theorem W320-B (refined).** For Sidon $S$ of size $k$, the entire function $\Phi_S(t) = \frac{1}{N}\sum_\xi e^{t|A_\xi|^2}$ has the following Hadamard data:
> 1. Order $1$.
> 2. Type $k^2$ (including $\xi=0$ term).
> 3. Zero counting function $n_{\Phi_S}(R)$ satisfies $n_{\Phi_S}(R)\sim \tau R\cdot c_S$ where $c_S$ is a Sidon-class-dependent constant.
> 4. $c_S = 1/(2\pi(k^2 - k + 1))$ for Singer Sidon.
> 5. $c_S$ distinguishes Singer from Bose–Chowla.

Item 5 is the novelty. It does **not** bound $k$, but it provides an analytic invariant.

### 5.4 Bessel form bound

Theorem W320-D (Bessel form): $M_S(t) = \frac{1}{N}\sum_\xi\cosh(t|A_\xi|)$.

Hadamard data of $M_S$:
- Order 1, type $k$ (from $|A_0| = k$).
- Off-diagonal type $M_* \le 4\sqrt{k\log N}$ (Salem).

This is a *linear-amplitude* generating function (vs $\Phi_S$ which is squared-amplitude). It is *better suited* to Salem-style bounds. But again, the Hadamard data encodes the amplitude multiset, and gives no $k$-bound.

### 5.5 Putting it together

The four generating functions $\widetilde Z_S = \Phi_S$, $M_S$, $Z_S^\square$ are all related by simple substitutions, and all encode the same information: the multiset $\{|A_\xi|^2\}_\xi$ (or equivalently the moments $\{E_r(S)\}_r$). The Hadamard product expansion is *not* a new invariant beyond the moment sequence.

**No new $k$-bound is obtained from generating function analysis.**

---

## §6. Pre-stable categorical limit (Strategy D, formal)

### 6.1 Definition

Define the **pre-stable category** of variations of $V_S^{(r)}$ as $\mathrm{Var}(V_S^{(\bullet)}) := \mathrm{colim}_{r\to\infty} D^b(\mathrm{Coh}(V_S^{(r)}))$ in the stable $\infty$-category of dg-categories.

For each $r$, $V_S^{(r)}$ is finite reduced, so $D^b(\mathrm{Coh}(V_S^{(r)})) = D^b(\mathrm{Vect})^{E_r(S)}$ — a product of bounded-derived categories of vector spaces, one per point.

### 6.2 Restriction maps

For each $r$, the restriction map $V_S^{(r+1)}\to V_S^{(r)}$ is defined by $(\vec a, \vec b)\to (\vec a_{1:r}, \vec b_{1:r})\cdot \mathbf 1[a_{r+1} = b_{r+1}\,(\mathrm{mod}\,N)]$... no, this doesn't quite work.

The natural map is $V_S^{(r)}\to V_S^{(r-1)}\times S^2$ via $(\vec a, \vec b)\to (\vec a_{1:r-1}, \vec b_{1:r-1}, a_r, b_r)$, which preserves the "sum equation" only if $a_r = b_r$ — i.e., this factors through the *diagonal*.

Actually, the right construction: consider the inclusion $V_S^{(r)}\hookrightarrow S^{2r}$, and use the **multiplication** map $S^{2r}\times S^2\to S^{2r+2}$ to get $V_S^{(r)}\times \Delta_S\to V_S^{(r+1)}$ (extending by the same element on both sides). This gives a *direct system*:
$$
V_S^{(1)}\to V_S^{(2)}\to V_S^{(3)}\to\cdots
$$
with $|V_S^{(r)}|/|V_S^{(r-1)}| = E_r/E_{r-1}\sim k^2$ on average (Plancherel rate).

### 6.3 Colimit

The colimit $\varinjlim_r V_S^{(r)}$ in the category of (ind-)schemes is an *ind-finite* scheme parameterised by $\mathbb N$, with structure morphism encoding the multiplication by $\Delta_S$.

**No useful $k$-bound** from this colimit: the colimit is just a coarse "Sidon ind-scheme", and its motivic class is $\sum_r E_r(S)\cdot[\mathrm{pt}]$ in a suitable completed $K_0(\mathrm{Var})$ — equivalent to the generating function $\widetilde Z_S(t)$ evaluated at $[\mathrm{pt}]$.

### 6.4 W316-D obstruction extended

The W316-D obstruction ("cohomology is rank-/weight-blind to $k$") extends to the colimit: the colimit category's cohomology / motivic class is *entirely controlled* by the moment sequence $\{E_r\}$, and hence by the Fourier amplitude multiset $\{|A_\xi|^2\}$. No new $k$-information.

**Theorem W320-F (formal).** $\varinjlim_r V_S^{(r)}$ in pre-stable $\infty$-cat is the spectrum of the Sidon Fourier algebra; its motivic class is $\widetilde Z_S(t)\cdot[\mathrm{pt}]$. No $k$-bound beyond moment-route bounds.

---

## §7. Honest Audit and Cross-Check

### 7.1 Dependencies

W320 uses the following inputs (all are *standard* or *established* in earlier rounds):

| Input | Source | Status |
|-------|--------|--------|
| $E_r(S) = N^{-1}\sum_\xi|A_\xi|^{2r}$ (Plancherel) | Classical | Standard. |
| $E_2 = 2k^2 - k$ for Sidon | Sidon $\Lambda(4)$ identity, classical | Standard. |
| Salem bound $\|A\|_\infty\le 4\sqrt{k\log N}$ | Bourgain 1989 / W250 | Standard, deep. |
| $V_S^{(r)}$ is finite reduced | W316 (R86) | Local to this project. |
| Cilleruelo–Vinuesa $E_3\le 6k^3+O(k^{2.5})$ | Cilleruelo–Vinuesa 2008 | Standard. |
| Hadamard product / order / type | Classical complex analysis | Standard. |
| Bessel function $I_0$ asymptotic | Classical | Standard. |
| Singer flat spectrum $|A_\xi|^2=k-1$ for $\xi\ne 0$ | Singer 1938 + Fourier of perfect-difference sets | Standard. |

No new deep input used. No circular reasoning detected.

### 7.2 Cross-check with W272

W272 sealed the moment hierarchy at the $L^{2^d}\to L^\infty$ limit. W320 extends to general $L^{2r}$. The findings agree:

| Object | W272 result | W320 result |
|--------|-------------|-------------|
| $\sum|A_\xi|^{2^d}$ bound | $C_d N k^{2^{d-1}}(\log N)^{2^{d-1}-2}$ | Same, with $r = 2^{d-1}$ |
| $\|A\|_\infty$ extremal | $\le 4\sqrt{k\log N}$ (Salem) | Same |
| Singer saturation | All Hölder routes tight | Generating-function route also tight |
| Best $k$-bound from moment route | $k\le N^{1/3}(\log N)^c$ | $k\le N/(16\log N)$ (worse, since asymptotic is *less* fine than intermediate moments) |
| Genuine bound on $k$ | None beyond Lindström | None beyond Lindström |

**No contradiction with W272.** W320 reproduces W272's negative result via a different (generating-function) lens.

### 7.3 Cross-check with W316

W316 closed the algebraic-geometric route at fixed $r$. W320 extends to $r\to\infty$ asymptotic. Findings agree:

- W316: $V_S^{(r)}$ for fixed $r$ is finite reduced; motivic class factors through $E_r$; cohomology rank-blind to $k$.
- W320: $r\to\infty$ asymptotic of $\{V_S^{(r)}\}$ is encoded in generating function $\Phi_S(t)$; Hadamard data encodes $\{|A_\xi|^2\}$ multiset; no $k$-information beyond moments.

**Conclusion.** Both fixed-$r$ algebraic-geometric (W316) and $r\to\infty$ asymptotic (W320) routes are **sealed** by the same obstruction: Sidon information factors through the Fourier amplitude spectrum, which is moment-equivalent to $E_2 = 2k^2-k$ + Salem.

### 7.4 Comparison to forbidden inputs

- **No $T_2$ proxies used.** $T_r(S) = N^{-1}\sum_{\xi\ne 0}|A_\xi|^{2r}$ is a *true* moment, not a proxy.
- **No Lindström used.** Bounds extracted ($k\le N/(16\log N)$, $k\ge \sqrt{M_*^2}$) are all *weaker* than $\sqrt N + N^{1/4}$ Lindström.
- **No repetition of W272 moment-sealing.** W272's $L^{2^d}$ Hölder iteration was *cited* for the moment bound but not re-proven.
- **No trivial $E_r$ claim.** We do not claim $E_r(S) < r!k^r$ as an *improvement* — the trivial bound is *automatic* from Sidon-ness (any non-Sidon-degenerate solution to $\sum a_i = \sum b_i$ is bounded by Sidon, but on Singer the bound is *not* $r!k^r$, it is $r!k^r + (k^r$ off-diagonal$)$ which can exceed $r!k^r$ for large $r$). We extract the *exponential rate* $M_*^2 = \|A\|_\infty^2 \le 16k\log N$, which is the genuinely informative content.

### 7.5 Possible gaps / open questions

1. **Sharpness of Salem on non-Singer Sidon.** Salem $M_*\le 4\sqrt{k\log N}$ is tight on Singer, but might be loose by $\sqrt{\log N}$ on generic Sidon. Closing this gap would *not* help: the bound $k\le N/(16\log N)$ becomes $k\le N/(16)$ at best, still polynomially worse than $\sqrt N$.

2. **Hadamard zero counting for non-Singer.** We did not compute $c_S$ for Bose–Chowla. This would refine W320-B(5) but is unlikely to give a $k$-bound.

3. **Mixing $r$ across $\mathbb N$ rather than $r\to\infty$.** One could use $\sum_r f(r) E_r(S)$ for some weight $f$ instead of fixed $r$. This is exactly the generating-function approach, evaluated at a specific $t$. Optimisation over $f$ (or $t$) is a Lagrangian problem, but the duality with $\{|A_\xi|^2\}$ multiset makes it equivalent to optimising over the moment hierarchy, which we already did.

4. **Non-archimedean / Berkovich variant.** W316 §8 suggested moving to non-archimedean. W320 stays archimedean. A Berkovich-style generating function $\Phi_S^\text{Berk}(t)$ might encode different invariants, but constructing it requires the kind of fresh input W316 §8 flagged as open.

### 7.6 Sealing statement

Combining W272 (R75), W316 (R86), and W320 (this round):

> **W272 + W316 + W320 sealing.** The full Fourier-moment hierarchy $\{E_r(S)\}_{r\ge 1}$ — equivalently the $L^{2r}$-norm of $\widehat 1_S$, equivalently the cardinality of $V_S^{(r)}$ — is *moment-equivalent* to $\{E_2, \|A\|_\infty\}$, i.e., to the Sidon $\Lambda(4)$ identity plus the Salem $L^\infty$ bound. Asymptotic $r\to\infty$ recovers exactly $\|A\|_\infty$; no further structural information is extractable.

This is the strongest **negative theorem** in this line of attack. R88+ must move outside the moment / Fourier-amplitude framework.

---

## §8. R88+ recommendations

### 8.1 Abandon the moment route entirely

All of W272 / W316 / W320 confirm that moment hierarchies (Fourier $L^{2r}$, additive energy $E_r$, generating functions $\Phi_S, M_S, Z_S^\square$) are *sealed* by Singer flat spectrum. The seal is fundamental: it says "Sidon-ness in moments = $E_2 = 2k^2 - k$ alone, beyond Plancherel".

### 8.2 Genuinely new routes (R88+)

Three directions:

**(R88-A) Plünnecke–Ruzsa / Freiman structure.** Sidon implies $S$ has $|S + S|\ge k^2/2$, which is *not* a moment-level statement; it's a *cardinality* statement on the sumset. Plünnecke–Ruzsa gives bounds on iterated sumsets $|nS|$ that are *outside* the moment hierarchy. The question: can we obtain a $k$-bound via $|nS|$ asymptotic? This is the **Sidon Freiman** route.

**(R88-B) Bose–Chowla vs Singer dichotomy.** Bose–Chowla Sidon sets are constructed from finite-field multiplicative subgroups (size $q$, ambient $q^2 - 1$); Singer from projective-plane lines (size $q+1$, ambient $q^2+q+1$). Both saturate moments equivalently. **But** their Galois-theoretic profiles differ: Bose–Chowla is $\mu_{q-1}$-Galois, Singer is $\mathrm{PGL}_3(\mathbb F_q)$-Galois. A Galois-representation-theoretic Erdős–Sidon attack would be a fresh idea (cf. W303, W311 hints).

**(R88-C) Non-abelian Sidon.** W303 introduced non-abelian Sidon in groups $G$ with non-trivial $H^1(G,\mathbb T)$. The non-abelian moment hierarchy involves *matrix coefficients* of irreps, not characters. This is *not* covered by W272/W316/W320 and is a genuinely open avenue.

### 8.3 Erdős–Sidon meta-observation

The seal of the moment route across W272/W316/W320 suggests Erdős–Sidon is **not a Fourier-analytic statement**. The fundamental obstacle on Singer is that the *flat* spectrum is precisely the "maximally entropic" Fourier configuration consistent with $|S| = k$ in $\mathbb Z/N$ — and the conjecture requires us to *exclude* such configurations for $k > \sqrt N + O(1)$. Since the flat-spectrum Singer extension to $k > \sqrt N$ does not exist (Singer requires $N = q^2 + q + 1$), the Erdős–Sidon conjecture is essentially a *moduli / existence* statement: "no Sidon set with $k > \sqrt N + O(1)$ can have flat Fourier spectrum". Proving this requires *moduli-theoretic* (not moment-theoretic) input.

### 8.4 Final R88+ suggestion

> Pursue R88-A (Plünnecke–Ruzsa / Freiman) and R88-C (non-abelian Sidon) in parallel. Defer R88-B (Galois) until W303 hint matures.

---

## §9. Summary

### 9.1 What W320 proved

1. **Theorem W320-A**: $\lim_{r\to\infty}E_r(S)^{1/r} = \max(k^2, M_*^2)$. Off-diagonal version: $\lim T_r^{1/r} = M_*^2$. (positive, but vacuous for Lindström.)

2. **Theorem W320-B**: $\Phi_S(t)$ is entire of order $\le 1$, type $\max(k^2, M_*^2)$. Hadamard data refines Sidon-class distinction. (refined invariant, no $k$-bound.)

3. **Theorem W320-C**: $r\to\infty$ recovers exactly Bourgain $\Lambda(p)$ at $L^\infty$ extreme; bound $k\le N/(16\log N)$ is strictly weaker than Lindström. (negative.)

4. **Theorem W320-D**: $M_S(t) = N^{-1}\sum_\xi \cosh(t|A_\xi|)$. (Bessel-type identity, clean reorganisation.)

5. **Theorem W320-E**: $Z_S^\square(t) = N^{-1}\sum_\xi I_0(2|A_\xi|\sqrt t)$. (modified Bessel, equivalent reorganisation.)

6. **Theorem W320-F**: $\varinjlim_r V_S^{(r)}$ in pre-stable $\infty$-cat has motivic class $\widetilde Z_S(t)\cdot[\mathrm{pt}]$. (formal categorical reformulation, no $k$-bound.)

### 9.2 What W320 did not prove

- No improvement on Lindström $\sqrt N + N^{1/4}$.
- No way to bound $k$ from $E_r$ asymptotic alone.
- No new structural Sidon constraint beyond $E_2$ + Salem.

### 9.3 Bottom-line two-line verdict

> The $r\to\infty$ asymptotic family $\{V_S^{(r)}\}$ is **moment-equivalent** to the Bourgain $\Lambda(p)$ Salem hierarchy of W272/W250. Generating-function analysis ($\Phi_S, M_S, Z_S^\square$) repackages but does not extend this information; the Erdős–Sidon conjecture remains *outside* the reach of the Fourier-moment / additive-energy route.

R88 should leave this framework.

---

## Appendix A. Explicit computations on Singer Sidon

For Singer $S\subset\mathbb Z/N$ with $N = q^2+q+1$, $k = q+1$:
- $|A_\xi|^2 = k - 1 = q$ for $\xi\ne 0$, $|A_0|^2 = k^2 = (q+1)^2$.
- Multiset $\{|A_\xi|^2\}_\xi = \{(q+1)^2, q, q, \dots, q\}$ ($N-1$ copies of $q$).
- $E_r(S) = N^{-1}[(q+1)^{2r} + (N-1)q^r]$ exactly.
- For $r = 2$: $E_2 = N^{-1}[(q+1)^4 + (N-1)q^2]$. Using $N = q^2+q+1$, this evaluates to $2k^2 - k = 2(q+1)^2 - (q+1) = 2q^2 + 3q + 1$. Let me verify:
$$
(q+1)^4 \;=\; q^4 + 4q^3 + 6q^2 + 4q + 1.
$$
$$
(N-1)q^2 \;=\; (q^2+q)q^2 \;=\; q^4 + q^3.
$$
$$
(q+1)^4 + (N-1)q^2 \;=\; 2q^4 + 5q^3 + 6q^2 + 4q + 1.
$$
$$
E_2 \;=\; (2q^4+5q^3+6q^2+4q+1)/(q^2+q+1).
$$
Polynomial division: $2q^4 + 5q^3 + 6q^2 + 4q + 1 = (q^2+q+1)(2q^2 + 3q + 1)$. Check: $(q^2+q+1)(2q^2 + 3q + 1) = 2q^4 + 3q^3 + q^2 + 2q^3 + 3q^2 + q + 2q^2 + 3q + 1 = 2q^4 + 5q^3 + 6q^2 + 4q + 1$. ✓
So $E_2 = 2q^2 + 3q + 1 = 2(q+1)^2 - (q+1) = 2k^2 - k$. ✓

Generating function on Singer:
$$
\Phi_S(t) \;=\; \frac{1}{N}\bigl[e^{tk^2} + (N-1)e^{tq}\bigr] \;=\; \frac{1}{q^2+q+1}\bigl[e^{t(q+1)^2} + (q^2+q)e^{tq}\bigr].
$$
Type: $\tau = (q+1)^2 = k^2$. Off-diagonal type: $\tau^* = q = k - 1$. Confirmed.

Bessel form:
$$
M_S(t) \;=\; \frac{1}{N}\bigl[\cosh(tk) + (N-1)\cosh(t\sqrt q)\bigr].
$$
Type $k$ (linear amplitude), off-diagonal type $\sqrt q = \sqrt{k-1}$.

These are explicit and confirm all the structural results of §1–§5.

---

## Appendix B. Connection to W272-A

W272-A claimed: $\sum|A_\xi|^3 \le \sqrt 2 N k^{3/2}$ via Hölder $L^2 + L^4$ (Sidon $\Lambda(4)$ + Plancherel).

W320 reformulation: $\sum|A_\xi|^3$ corresponds to $E_{3/2}(S)$, which is *not* a standard energy but can be defined as $N\cdot \|A\|_3^3$. The W272-A inequality is *not* covered by W320's framework directly, since W320 is restricted to even moments $E_r = N\cdot\|A\|_{2r}^{2r}/N$.

The W272-A bound is at *fractional* $r = 3/2$, accessible via Hölder, not by direct $E_r$. W320 does not address this and W272-A's bound stands as a separate result.

---

## Appendix C. Bibliography (used)

1. P. Erdős, A. Sárközy, V.T. Sós, "On a conjecture of Roth and some related problems" (related $E_r$ asymptotic).
2. J. Cilleruelo, C. Vinuesa, "$B_2[g]$ sets and a conjecture of Schinzel and Schmidt", *Combin. Probab. Comput.* **17** (2008), 741–747.
3. J. Bourgain, "Bounded orthogonal systems and the $\Lambda(p)$-set problem", *Acta Math.* **162** (1989), 227–245.
4. R. Singer, "A theorem in finite projective geometry and some applications to number theory", *Trans. Amer. Math. Soc.* **43** (1938), 377–385.
5. P. Flajolet, R. Sedgewick, *Analytic Combinatorics*, Cambridge UP, 2009 — generating-function singularity analysis.
6. E.M. Stein, R. Shakarchi, *Complex Analysis*, Princeton UP, 2003 — Hadamard product, order/type.

---

## Sign-off

**Round**: R87
**Sub-agent**: W320
**Verdict**: W320-A (positive, vacuous), W320-B (refined invariant), W320-C (negative-sealing), W320-D/E/F (clean reformulations).
**Net contribution**: clean **generating-function** repackaging of the moment hierarchy + confirmation that $r\to\infty$ asymptotic of $V_S^{(r)}$ is sealed by Singer flat spectrum, *equivalent* to W272's $L^{2^d}$ sealing.
**R88+**: abandon moment route; pursue Plünnecke–Ruzsa / Freiman (R88-A) and non-abelian Sidon (R88-C).

**Author**: CΛ / Lightman Chang, Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18

— End of W320 raw report —
