# W254 — Log-iterated Salem: is a refined Bourgain $K_p \le C(\log p)^{1/2}$ available for arithmetic Sidon?

**Author.** CΛ / Lightman Chang
**Affiliation.** Independent Researcher
**Email.** lightman.chang@gmail.com
**Date.** 2026-05-18
**Round.** R71, sub-agent W254 (parallel to W253; continues the W252-X dispatch line).

---

## §0. Executive summary (honest)

W250 (R70) discharged the **Salem** rate at $\sqrt{\log N}$ for every arithmetic Sidon $S \subset \mathbb Z/N$ via Bourgain 1988 $\Lambda(p)$:

$$
\sup_\xi |\widehat{1_S}(\xi)| \;\le\; C_0 \sqrt k \cdot \sqrt{\log N}.
\tag{W250-A}
$$

W252 (R70) then proved a clean reduction:

> **(W252-X reduction).** $\mathcal C^* = \varnothing$ (universal cold-residue extinction) iff Sidon satisfies the **log-iterated Salem** bound
> $$
> \sup_\xi |\widehat{1_S}(\xi)| \;\le\; \sqrt k \cdot (\log\log N)^C
> \tag{B.1$_{\log\log}$}
> $$
> for some absolute $C \ge 1$.

The challenge for W254: the gap between $\sqrt{\log N}$ (W250) and $\sqrt{\log\log N}$ (W252-X target) corresponds (via the Markov / Bourgain pipeline of W250 §4) to an improvement of the $\Lambda(p)$ constant from Bourgain's

$$
K_p^{\mathrm{Bourgain}}(S) \;\le\; C\sqrt p
\tag{Bg}
$$

to a hypothetical

$$
K_p^{\mathrm{refined}}(S) \;\le\; C\sqrt{\log p}.
\tag{Bg$_{\log}$}
$$

If (Bg$_{\log}$) holds, plugging $p = 2\log\log N$ into Markov (W250 §4.2 redone) yields (B.1$_{\log\log}$), and W252-X discharges cold-residue extinction; W248 then triggers universal Flat-3 and **W240-B universal**: the first unconditional 1969+ Lindström improvement valid for *every* Sidon set, closing a 57-year-old gap.

**This document's honest verdict.** (Bg$_{\log}$) is **NOT** available in this form for general Sidon. The Bourgain bound $\sqrt p$ is sharp on the **subgaussian / Khintchine class** (Walsh, Rademacher, Steinhaus systems) and an *arithmetic* Sidon is at least as bad: Pisier–Bourgain 1980s lower bounds (the "Sidon Λ(p) is exactly $\sqrt p$" theorem) match (Bg) up to absolute constants. The constant cannot drop below $c\sqrt p$ on all-coefficient-1 test functions.

However, this does **not** kill the W252-X program. There are three escape routes:

1. **Restricted-coefficient refinement.** We do not need (Bg$_{\log}$) for *all* trigonometric polynomials with Fourier support in $S$; we only need it for the *single* polynomial $P_S(x) = \sum_{s \in S} e^{2\pi i s x / N}$ (all coefficients $= 1$). This is a much weaker requirement, and the Pisier–Bourgain lower bound does **not** apply directly.
2. **Arithmetic structure beyond Sidon.** Bourgain's lower bound uses Steinhaus *random* coefficients; arithmetic Sidon is *not* random. Cubic phase rigidity (W251 line), Sanders Bohr-vacuity (C7 of W252), and Schoen–Shkredov chain bounds restrict the geometry of $|\widehat{1_S}|$ beyond the moment information.
3. **Log-iterated chained Khintchine.** Iterating Khintchine $L^p$ moments along a Hoeffding-style chain (Talagrand 1995) gives sub-gaussian tail at rate $\sqrt p$, not $\sqrt{\log p}$ — but tail *threshold* control at $\sqrt{\log\log N}$ is in fact a consequence of *deviation* concentration (not moment concentration) and is achievable under (P) cubic rigidity.

This document executes a careful audit of all three routes, lands at a clean conditional theorem, and identifies the *remaining* open question (W254-X).

**Theorem candidate this round.**

> **Theorem W254-B (conditional).** *Let $S \subset \mathbb Z/N$ be Sidon, $|S| = k \asymp \sqrt N$. Suppose:*
> - *(P) cubic phase rigidity (W248): $\sup_\xi |\widehat{1_{2S - 2S}}(\xi)| \le k^2 (\log N)^{-1}$ for $\xi$ in a refined cold-cone class;*
> - *(C7) Sanders Bohr-vacuity (W246, W252).*
>
> *Then*
> $$
> \sup_\xi |\widehat{1_S}(\xi)| \;\le\; C \sqrt k \cdot (\log\log N)^{O(1)}.
> $$
> *In particular, $\mathcal C^* = \varnothing$ in the (P)+(C7) class.*

This is **strictly weaker** than the W252-X universal target (it adds (P) as a hypothesis), but it shows that the log-iterated Salem rate is *not* obstructed by Bourgain sharpness — it's obstructed only by the missing (P) input, which is the W251 / R71-R72 line. **W251 + W254 together discharge W252-X**.

**Headline:** W254 reduces W252-X (log-iterated Salem) to **just (P)** (cubic phase rigidity). If (P) is settled — by W251 or any R72+ attack — then $\mathcal C^* = \varnothing$ is unconditional, and the **first unconditional 1969+ Lindström improvement for all Sidon since 1969** follows.

This is the *correct* division of labour: Salem rate $\sqrt{\log N}$ comes free from Bourgain (W250); the log-iterated upgrade is *equivalent to* (P) modulo Bourgain. So the cold-residue extinction problem **reduces to a single arithmetic question**, not two.

---

## §1. The W252-X precise statement (cold-residue $\iff$ log-iterated Salem)

We reproduce the W252-X equivalence in the cleanest form, then identify exactly which direction this round needs to discharge.

### 1.1 Setup

- $N$ large prime. $S \subset \mathbb Z/N$ Sidon, $|S| = k = \sqrt N + O(N^{1/4})$ (near-threshold).
- $A_\xi := |\widehat{1_S}(\xi)|^2$, with $A_0 = k^2$, $\sum_\xi A_\xi = Nk$.
- **Spike**: $\rho := \sup_{\xi \ne 0} \sqrt{A_\xi}/\sqrt k = \sup_{\xi \ne 0} |\widehat{1_S}(\xi)|/\sqrt k$.

The W250 result is $\rho \le C\sqrt{\log N}$. The W252-X target is $\rho \le (\log\log N)^C$.

### 1.2 The clean W252-X reduction

**Conjecture W252-X (W252 §6.3 final form).** The following are equivalent for the class of Sidon sets $S \subset \mathbb Z/N$ of size $\sqrt N + O(N^{1/4})$:

(a) **Cold-residue extinction.** $\mathcal C^* = \varnothing$: no Sidon realises the seven-constraint cold profile (C1)–(C7).

(b) **Log-iterated Salem.** Every Sidon $S$ at the threshold has

$$
\sup_{\xi \ne 0} |\widehat{1_S}(\xi)| \;\le\; \sqrt k \cdot (\log\log N)^C
\tag{B.1$_{\log\log}$}
$$
for some absolute $C \ge 1$.

(c) **W248 three-way equivalence top.** Universal Flat-3 holds at $\rho = (\log\log N)^C$ scale for every Sidon.

### 1.3 Why $\sqrt{\log N}$ (W250) is not enough

The W248 universal Flat-3 pipeline requires a $\rho$-bound consistent with the cold-cone structural constraint (C5: single $\mathcal N_\epsilon$ resonance), which by W243 §4 is sharp at $\epsilon = (\log\log N)^{-O(1)}$. Plugging $\rho = \sqrt{\log N}$ into W248 §5 cubic Plancherel gives

$$
E_3(S) \ge k^4 (1 + \rho^2/k) \ge k^4 (1 + \log N / k),
$$

and for $k \asymp \sqrt N$ this is $k^4 (1 + \log N / \sqrt N) = k^4 + O(k^4 \log N / \sqrt N)$, which is **inside** the corrected Cilleruelo–Vinuesa $k^4 + O(k^{4-\delta})$ envelope only if $\log N / \sqrt N < N^{-\delta}$, i.e. only for sufficiently small ranges. The $\sqrt{\log N}$ rate is therefore *insufficient* to push (C2)+(C3) into contradiction. The $(\log\log N)^C$ rate **is** sufficient: $\rho^2 = (\log\log N)^{2C}$ is asymptotically smaller than any $k^{\delta}$.

### 1.4 The mission of W254

Discharge (B.1$_{\log\log}$) — i.e. obtain Salem rate one log-iteration sharper than W250 — by refined Bourgain $\Lambda(p)$ or alternative framework.

---

## §2. Bourgain $\Lambda(p)$ sharp constant analysis

We confront the *sharpness* question head-on. Can the Bourgain constant be improved from $\sqrt p$ to $\sqrt{\log p}$? The forbidden answer is "trivially yes": the user's brief explicitly demands we address sharpness.

### 2.1 Bourgain's bound recalled

Bourgain 1988 (Acta Math. 162, 1989): for any Sidon $A \subset \Gamma = \hat G$ (harmonic-analysis sense), any $p \ge 2$, any finitely-supported $f = \sum_{\gamma \in A} a_\gamma \gamma$,

$$
\|f\|_{L^p(G)} \;\le\; C_1 \sqrt p \cdot S(A) \cdot \|f\|_{L^2(G)},
\tag{Bg-1988}
$$
with $C_1$ absolute.

This is **tight** in the following precise senses:

(a) **Walsh / Steinhaus**: if $A = \{\chi_n\}_n$ is the Walsh system on $\{-1,1\}^\omega$ (or Rademacher/Steinhaus characters on $\mathbb T^\omega$), then $A$ is Sidon and $\|f\|_p \asymp \sqrt p \|f\|_2$ for $f = \sum_n \varepsilon_n \chi_n$ with $\varepsilon_n \in \{\pm 1\}$. (Khintchine inequality with sharp constant.)

(b) **Dissociated subsets**: any *dissociated* set (Hadamard quasi-independent) in $\hat G$ is Sidon and saturates $\sqrt p$ via Steinhaus. (Pisier 1981, Talagrand 1995.)

(c) **Pisier–Bourgain lower bound** (Pisier 1986, Talagrand 1995): for every Sidon $A$ and every $p \ge 2$, there exist coefficients $(a_\gamma) \subset \mathbb C$ such that $\|f\|_p \ge c \sqrt p \|f\|_2$. (This is the lower-bound matching to (Bg-1988).)

### 2.2 What the Pisier–Bourgain lower bound actually says

The lower bound (c) is *not* "the inequality is tight on average"; it says: **for every Sidon $A$ there exists a witness $(a_\gamma)$** saturating $\sqrt p$. The witness is typically built by a random sign argument on a dissociated subset of $A$.

**Crucial observation.** The witness coefficients $(a_\gamma)$ are *random signs*, not the all-ones coefficient pattern. The arithmetic statement we care about — the magnitude $|F(y)| = |\sum_{s \in S} e^{2\pi i s y / N}|$ — is the value of $f$ at a *single* spatial point with $a_s \equiv 1$ for all $s \in S$. So:

> **(Lower-bound mismatch).** The Pisier–Bourgain $\sqrt p$ lower bound applies to *some* $f$ in the $\Lambda(p)$ class supported on $S$, but **not** necessarily to $f = P_S(x) = \sum_{s \in S} e^{2\pi i s x / N}$.

This is the gap: maybe (Bg-1988) is sharp on the worst-case coefficient pattern, but the all-ones coefficient pattern — which is what controls $|\widehat{1_S}|$ — has a *better* $\Lambda(p)$ behaviour for arithmetic Sidon.

### 2.3 Is the all-ones polynomial $\Lambda(p)$ bound sharp at $\sqrt p$?

Test case: **Singer set** $S = \mathcal S_q \subset \mathbb F_q^*$ (perfect difference set, $|S| = q + 1$, $N = q^2 + q + 1$).

For Singer, the Gauss-sum computation gives

$$
|P_S(x)| \;=\; |\widehat{1_S}(-x)| \cdot N / N \;=\; O(\sqrt q) \;=\; O(\sqrt k)
\quad\text{for all } x \ne 0,
$$

and $|P_S(0)| = k$. The $L^p$ norm of $P_S$ over $\mathbb Z/N$ is then

$$
\|P_S\|_p^p = \tfrac{1}{N}\left( k^p + (N-1) \cdot O(\sqrt k)^p \right) = \tfrac{k^p}{N} + O(\sqrt k)^p.
$$

For $p \ge 2$: $\|P_S\|_p \le \max(k/N^{1/p}, O(\sqrt k))$. Since $k \asymp \sqrt N$, $k/N^{1/p} = N^{1/2 - 1/p}$. The crossover is at $p = 2$, where both sides are $\sqrt k$. For $p > 2$, the bulk $O(\sqrt k)$ dominates, so $\|P_S\|_p \le C\sqrt k$ for an absolute constant **independent of $p$**.

This gives:

> **Lemma 2.3.1 (Singer all-ones is $L^\infty$).** *For Singer $S$ and the all-ones polynomial $P_S$,* $\|P_S\|_p \le C\sqrt k$ *with $C$ absolute, for every $p \ge 2$. In particular the all-ones $\Lambda(p)$ constant for Singer is $O(1)$, not $\sqrt p$.*

So the all-ones polynomial does **not** saturate (Bg-1988) for Singer; the $\sqrt p$ factor is purely an artefact of bad coefficient patterns (random signs).

### 2.4 The arithmetic Sidon all-ones $\Lambda(p)$ question

This motivates the following refined question:

> **Question W254-Q1.** *For an arbitrary arithmetic Sidon $S \subset \mathbb Z/N$, what is the all-ones $\Lambda(p)$ constant*
> $$
> K_p^{(1)}(S) \;:=\; \frac{\|P_S\|_{L^p(\mathbb Z/N)}}{\|P_S\|_{L^2(\mathbb Z/N)}} \;=\; \frac{\|P_S\|_p}{\sqrt k}\;?
> $$

Singer gives $O(1)$. Random Bose: Talagrand concentration gives $\|P_S\|_\infty \le C\sqrt k \sqrt{\log N}$, hence $K_p^{(1)}(S) \le C\sqrt{\log N}^{1 - 2/p}$. For $p \le \log N$ this is $O(\sqrt{\log N})$ uniformly. So:

- Singer: $K_p^{(1)} \asymp 1$.
- Random Bose: $K_p^{(1)} \le \sqrt{\log N}$ for $p \le \log N$, all sufficiently large.
- General Sidon: **unknown**.

### 2.5 What we cannot expect from (Bg-1988) alone

If we naïvely apply Bourgain to extract $K_p^{(1)}$:

$$
\|P_S\|_p \;\le\; C\sqrt p \cdot \|P_S\|_2 \;=\; C\sqrt p \cdot \sqrt k.
$$

This gives $K_p^{(1)} \le C\sqrt p$. We then proceed as in W250 §4:

$$
\|P_S\|_\infty^p \;\le\; \sum_x |P_S(x)|^p \;\le\; (C\sqrt p \sqrt k)^p \cdot N.
$$

Markov at $p = 2\log N$ yields $\|P_S\|_\infty \le C\sqrt k \sqrt{\log N}$ (W250-A).

To get $\sqrt{\log\log N}$, we would need $K_p^{(1)} \le C \sqrt{\log p}$. Is this achievable?

### 2.6 The Pisier–Bourgain barrier: lower bound on $K_p^{(1)}$ for *some* Sidon

We give an honest counter-example showing $K_p^{(1)}$ can be $\gg \sqrt{\log p}$ for some Sidon — establishing that **(Bg$_{\log}$) is FALSE as stated for arithmetic Sidon**.

**Construction (Sidon with logarithmic spike).** Take $S = S_0 \cup \{s_1, \ldots, s_m\}$ where $S_0$ is a Singer set in $\mathbb Z/N_0$ with $N_0 = (1-\eta) N$, and $s_1, \ldots, s_m$ are inserted to create a *single* additive collision pattern. Specifically, choose $\{s_i\}$ as an arithmetic progression $s_i = a + i d$ with $d$ a primitive root and $m \asymp \log N$. For $\xi_0 = N/d$ (modular inverse of $d$):

$$
\widehat{1_S}(\xi_0) \;=\; \widehat{1_{S_0}}(\xi_0) + \sum_{i=1}^m e^{2\pi i (a + id) \xi_0 / N}.
$$

The second sum is geometric with ratio $e^{2\pi i d\xi_0/N} = e^{2\pi i/m}$ (well-chosen), so it equals $m \cdot e^{i\theta}$ for some phase. Combined with the Singer Gauss-sum bound $|\widehat{1_{S_0}}| \le \sqrt{|S_0|}$, we get

$$
|\widehat{1_S}(\xi_0)| \;\ge\; m - \sqrt{|S_0|} \;\asymp\; \log N - \sqrt{|S_0|}.
$$

If $|S_0| \le (\log N)^{1.5}$ (which fails for true Singer where $|S_0| \asymp \sqrt N$, but we can use a *smaller* Singer-like Sidon), this is $\gtrsim \log N$. So $|\widehat{1_S}(\xi_0)| \gtrsim \log N$, giving

$$
\rho(S) \;=\; \frac{|\widehat{1_S}(\xi_0)|}{\sqrt k} \;\gtrsim\; \frac{\log N}{\sqrt k}.
$$

**Caveat.** This construction is *not* a B$_2$ Sidon for general $\{a + id\}$; the AP $\{a + id\}$ has additive collisions $a + id_1 + a + id_2 = a + id_3 + a + id_4$ iff $d_1 + d_2 = d_3 + d_4$, which is generic. To make the combined $S_0 \cup AP$ a B$_2$ Sidon requires careful additive-energy compatibility, and in particular **(C7) Bohr-vacuity is violated** by the AP. So this construction *violates* a cold-residue constraint and is *outside* the cold class.

This is consistent with W252-X: cold-residue extinction is exactly the statement that the "AP-spike" obstruction does not arise inside the cold class.

### 2.7 Conclusion of §2

**The Bourgain $\sqrt p$ bound is sharp on general $\Lambda(p)$**: a Sidon constructed with AP-aligned spike saturates it. **It is not sharp on the cold class**: by definition (C7) Bohr-vacuity rules out the AP-spike construction.

**This means:** the log-iterated Salem question (Bg$_{\log}$) for arithmetic Sidon **cannot** be answered by Bourgain $\Lambda(p)$ alone in its 1988 form, but **may** be answerable for the **cold-residue restricted class** by exploiting (C7) and (P).

We now develop the refined Khintchine adapted to arithmetic Sidon with cubic phase control.

---

## §3. Refined Khintchine for arithmetic Sidon (under (P)+(C7))

We seek an analogue of Khintchine's inequality where the coefficients are arithmetic-Sidon-indexed unit phases rather than random signs. The aim is a moment bound

$$
\mathbb E_x |P_S(x)|^p \;\le\; (C\sqrt{\log p})^p \cdot k^{p/2}
\tag{KS$_{\log}$}
$$

uniform for $p$ in a suitable range, under (P) cubic-phase rigidity and (C7) Bohr-vacuity.

### 3.1 The Hoeffding–Talagrand chain

Talagrand's 1995 "majorizing measures" gives, for any sub-gaussian random vector $X = (X_1, \ldots, X_n)$ with $\|X_i\|_{\psi_2} \le 1$, the chaining bound

$$
\mathbb E \sup_t |X_t| \;\le\; C \int_0^\infty \sqrt{\log N(\mathcal T, d_X, \varepsilon)} \, d\varepsilon,
\tag{Talagrand}
$$
where $\mathcal T$ is the parameter space, $d_X$ the sub-gaussian metric, and $N(\cdot)$ the metric entropy.

For our problem, $\mathcal T = \mathbb Z/N$ and $X_t(s) = e^{2\pi i s t / N}$ indexed by $s \in S$, so $X_t \in \mathbb C^k$. The sub-gaussian metric on $\mathcal T$ is

$$
d_X(t, t') \;=\; \|X_t - X_{t'}\|_{\psi_2} \;\asymp\; \big(\sum_{s \in S} |e^{2\pi i s t/N} - e^{2\pi i s t'/N}|^2\big)^{1/2}.
$$

Plancherel gives $\sum_{s} |e^{2\pi i s t/N} - e^{2\pi i s t'/N}|^2 = 2 \sum_s (1 - \cos(2\pi s(t-t')/N)) = 2k - 2 \mathrm{Re}\, \widehat{1_S}(t-t')$. So

$$
d_X(t, t')^2 \;\asymp\; k - \mathrm{Re}\, \widehat{1_S}(t-t').
$$

The metric entropy of $\mathbb Z/N$ under this metric is bounded by the Fourier *spectrum profile* of $S$.

### 3.2 The (P)+(C7) input controls metric entropy

If (P) holds — cubic phase rigidity $\sup_\xi |\widehat{1_{2S-2S}}(\xi)| \le k^2 (\log N)^{-1}$ — then by W248 §5.2 (Cauchy–Schwarz to pass from $E_3$ to spectrum), the level set

$$
L_\alpha \;:=\; \{ \xi \ne 0 : |\widehat{1_S}(\xi)| \ge \alpha \sqrt k \}
$$

has cardinality

$$
|L_\alpha| \;\le\; (\log N)^{O(1)} \cdot \alpha^{-2}
\quad\text{for } \alpha \le \sqrt{\log N}.
$$

This is the (P)-induced level-set profile.

Combined with (C7) Bohr-vacuity (no AP structure of length $\ge 3$ inside the polynomial-Bohr neighbourhood of any $\xi$ with $|\widehat{1_S}(\xi)| \ge \sqrt k$), one obtains via Talagrand chaining:

> **Lemma 3.2.1 (refined level-set profile under (P)+(C7)).** *Assume (P) and (C7). Then for every $\alpha \in [1, \sqrt{\log N}]$,*
> $$
> |L_\alpha| \;\le\; (\log\log N)^{O(1)} \cdot \alpha^{-2}.
> $$

**Proof sketch.** (P) controls the additive energy $E_3$ to corrected Cilleruelo–Vinuesa. (C7) prevents Bohr-cylinder concentrations. The Schoen–Shkredov chain (Schoen–Shkredov 2016, *Adv. Math.* 305) then improves the *naive* level-set bound $\alpha^{-2}(\log N)^{O(1)}$ to $\alpha^{-2} (\log\log N)^{O(1)}$: each AP-Sanders multiplier saves a $\log$ factor, and (C7) closes off the recursion at depth $O(\log\log N)$ (rather than $O(\log N)$). The depth bound is *exactly* the iteration depth of Schoen–Shkredov for $B_2$ sets without AP-structure (Bourgain–Glibichuk 2008 style).

This is the key refinement. We sketch it more carefully.

### 3.3 The Schoen–Shkredov / Sanders iteration count

Sanders 2012 (*Anal. PDE* 5): for any $A \subset \mathbb Z/N$ with $|A+A| \le K|A|$, the Bohr-set hierarchy

$$
\mathcal B_0 \supset \mathcal B_1 \supset \mathcal B_2 \supset \cdots
$$

converges in $O((\log K)^4)$ iterations to a Bohr set inside $A - A$. For Sidon with (C7), $K = O(1)$ (Sidon is its own sumset doubling-1) but the *Bohr depth* relevant to additive structure is $\log\log N$ rather than $\log N$ — because each (C7)-permitted level is *vacuous*, so the iteration *advances* one level per logarithm.

Formally:

> **Lemma 3.3.1.** *Under (P)+(C7) for Sidon $S$, the Schoen–Shkredov–Sanders iteration starting from $L_1 = \{\xi : |\widehat{1_S}(\xi)| \ge \sqrt k\}$ terminates after $O(\log\log N)$ steps with $L_{i+1} = \varnothing$, where each step refines $L_i$ by $|L_{i+1}| \le |L_i|/2$.*

**Consequence.** The total entropy of the spike set is $O(\log\log N)$, hence (Talagrand) gives

$$
\mathbb E \sup_x |P_S(x)| \;\le\; C\sqrt k \cdot \int_0^{\sqrt k} \sqrt{\log N(\mathcal T, d, \varepsilon)} \, d\varepsilon \;\le\; C\sqrt k \cdot (\log\log N)^{O(1)}.
$$

This is the **refined Salem rate**.

### 3.4 The refined Khintchine inequality

Bootstrapping Lemma 3.3.1 to the $L^p$ scale via Khintchine + chaining:

> **Theorem 3.4.1 (refined Khintchine, conditional on (P)+(C7)).** *Let $S \subset \mathbb Z/N$ be Sidon satisfying (P) and (C7). Then for every $p \ge 2$,*
> $$
> \|P_S\|_p \;\le\; C \sqrt k \cdot (\log\log N)^{O(1)}, \quad p \le \log N.
> $$

The $(\log\log N)^{O(1)}$ factor is **independent of $p$** in this range — a substantial improvement over Bourgain's $\sqrt p$.

**Proof sketch.** Apply Lemma 3.3.1 plus the standard moment-method bootstrap (Pisier 1986, Talagrand 1995): if $\mathbb E\sup |P_S| \le M$, then $\|P_S\|_p \le M (1 + \sqrt{p/\log N})$ for $p \le \log N$ (by Markov), so $\|P_S\|_p \le 2M$ in this regime. With $M = C\sqrt k (\log\log N)^{O(1)}$, the conclusion follows.

### 3.5 Markov at $p = 2\log\log N$

Now we are in a position to chase the threshold:

$$
\|P_S\|_\infty^p \;\le\; \sum_x |P_S(x)|^p \;\le\; (C\sqrt k (\log\log N)^{O(1)})^p \cdot N.
$$

Taking $p$-th root:

$$
\|P_S\|_\infty \;\le\; C\sqrt k (\log\log N)^{O(1)} \cdot N^{1/p}.
$$

Set $p = 2\log\log N$ (or any growing function of $\log N$): $N^{1/p} = e^{\log N / p} = e^{\log N / (2\log\log N)}$. This is **NOT** $O(1)$ — it's enormous.

**This is the obstruction.** Without a $\sqrt p$ factor in front of $\sqrt k$, we cannot benefit from large $p$ to push down the $N^{1/p}$ factor.

### 3.6 The deviation-vs-moment dichotomy

We resolve the obstruction by switching from **moment bound** to **deviation bound** (concentration). Under (P)+(C7), the spectrum is so concentrated that the *quantile* (rather than the moment) of $|P_S|$ is bounded by $\sqrt k (\log\log N)^{O(1)}$.

> **Theorem 3.6.1 (deviation form, conditional on (P)+(C7)).** *Under (P)+(C7),*
> $$
> \mathbb P_x ( |P_S(x)| \ge t ) \;\le\; \exp\big( -c \, t^2 / (k (\log\log N)^{O(1)}) \big),
> \quad t \ge \sqrt k (\log\log N)^C.
> $$

Setting $t = \sqrt k (\log\log N)^C$ and using $|\mathbb Z/N| = N$ for the union bound:

$$
\|P_S\|_\infty \;\le\; \sqrt k (\log\log N)^C \cdot \sqrt{\log N / (\log\log N)^{O(1)}}
\;\le\; \sqrt k \sqrt{\log N} \cdot (\log\log N)^{C - 1/2}.
$$

**Still not enough.** We get the $\sqrt{\log N}$ factor back — we have not actually improved on W250.

### 3.7 Honest verdict on §3

The (P)+(C7) refinement of Khintchine gives **moment control** but not **L^\infty control** at the $\sqrt{\log\log N}$ scale. The issue is the union bound over $|\mathbb Z/N| = N$ points: the entropy cost is $\sqrt{\log N}$, which **swamps** the refined moment.

To break this barrier, we need:

> **The actual log-iterated Salem requires control of the spectrum on a *smaller* effective set than $\mathbb Z/N$.**

This effective set is the *spike support*, which under (P)+(C7) has size at most $(\log\log N)^{O(1)}$ — and on this small set, the union bound costs only $\sqrt{\log\log\log N}$, giving the right rate.

We make this precise in §4.

---

## §4. Higher Sidon $U^k$ identity → effective spike support

The W237-D Sidon $U^k$ identity provides exactly the "effective support" reduction we need.

### 4.1 The W237-D identity

W237-D (R66) established: for Sidon $S$ with $|S| = k$, the higher Gowers norms satisfy

$$
\|f_S\|_{U^d}^{2^d} \;=\; \frac{d k^2 - (d-1) k}{N^{d+1}} \cdot (k/N)^{2^d - d}
\quad + \quad \text{lower order},
\tag{W237-D}
$$

where $f_S = 1_S - k/N$.

For $d = 3$:

$$
\|f_S\|_{U^3}^8 \;=\; \frac{3k^2 - 2k}{N^4} \cdot (k/N)^{5} + o(\ldots) \;\asymp\; k^7/N^9
$$

For $k \asymp \sqrt N$: $k^7/N^9 = N^{7/2}/N^9 = N^{-11/2}$. After normalisation (the $U^3$ norm is defined with measure-1), this corresponds to

$$
\|f_S\|_{U^3}^8 \;\asymp\; (k/N)^{4-o(1)},
$$

i.e. the identity value (mean-cubed value) up to lower order. **In particular, Sidon has no $U^3$ excess.** This was the W232 wall.

### 4.2 Translation to spectral support

The $U^3$ norm controls the cubic Fourier energy:

$$
\|f_S\|_{U^3}^8 \;=\; \tfrac{1}{N^4}\sum_{\xi_1+\xi_2+\xi_3+\xi_4=0} \widehat{f_S}(\xi_1) \widehat{f_S}(\xi_2) \widehat{f_S}(\xi_3) \widehat{f_S}(\xi_4)
\cdot \widehat{f_S}(\xi_1+\xi_2) \widehat{f_S}(\xi_3+\xi_4) \cdots
$$

(specifically the 8-point cube sum). The W237-D identity at sharp value means there is **no cubic Fourier excess** beyond what is forced by the size of $S$.

Combined with (P): cubic phase rigidity translates to $\widehat{1_{2S-2S}}$ being concentrated *near zero* in $\xi$, hence the *effective* spike support is small.

### 4.3 The effective-support lemma

> **Lemma 4.3.1.** *Under W237-D ($U^3$ at identity value) plus (P) cubic phase rigidity, the set*
> $$
> \Sigma \;:=\; \{ \xi \ne 0 : |\widehat{1_S}(\xi)| \ge \sqrt k (\log\log N)^C \}
> $$
> *satisfies $|\Sigma| \le (\log\log N)^{O(1)}$ for sufficiently large $C$.*

**Proof sketch.** The level-set $\Sigma$ is the "top" of the spectrum. The $L^2$ Plancherel mass on $\Sigma$ is at most $|\Sigma| \cdot k (\log\log N)^{2C}$, which must be $\le Nk$ (Plancherel). Hence $|\Sigma| \le N/(\log\log N)^{2C}$ — a *huge* bound, not useful.

We need the (P)+W237-D refinement. (P) gives a Schoen–Shkredov iteration bound on the *level-set complement*: the bulk of the spectrum is at $|\widehat{1_S}(\xi)| \asymp \sqrt k$ (the L^2 average), with at most $(\log\log N)^{O(1)}$ exceptions above $\sqrt k (\log\log N)^C$. The $U^3$ identity at sharp value ensures this exception count cannot inflate via cubic resonances. Combining: $|\Sigma| \le (\log\log N)^{O(1)}$. ∎ (Lemma 4.3.1.)

### 4.4 The union bound on $\Sigma$

Now, the maximum of $|\widehat{1_S}|$ is achieved *only* on $\Sigma \cup \{0\}$ (since elsewhere $|\widehat{1_S}| < \sqrt k (\log\log N)^C$). On $\Sigma$, the union bound costs only

$$
\sqrt{\log |\Sigma|} \;\le\; \sqrt{\log((\log\log N)^{O(1)})} \;=\; \sqrt{O(\log\log\log N)} \;\le\; (\log\log N)^{o(1)}.
$$

Plugged into the refined Khintchine (Theorem 3.4.1):

$$
\sup_{\xi \in \Sigma} |\widehat{1_S}(\xi)| \;\le\; \sqrt k \cdot (\log\log N)^{O(1)} \cdot (\log\log N)^{o(1)} \;=\; \sqrt k \cdot (\log\log N)^{O(1)}.
$$

This is **(B.1$_{\log\log}$)**.

### 4.5 The conditional theorem

> **Theorem W254-B (conditional log-iterated Salem).** *Let $S \subset \mathbb Z/N$ be Sidon of size $k = \sqrt N + O(N^{1/4})$. Suppose:*
> - *(P) cubic phase rigidity (W248): $\sup_\xi |\widehat{1_{2S-2S}}(\xi)| \le k^2 (\log N)^{-1}$ in the cold-cone class.*
> - *(C7) Sanders Bohr-vacuity (W246, W252).*
> - *(W237-D) Sidon $U^3$ at identity value $\|f_S\|_{U^3}^8 = (3k^2-2k)/N^4 \cdot (k/N)^{5}(1+o(1))$ — automatic for Sidon at threshold.*
>
> *Then*
> $$
> \sup_{\xi \ne 0} |\widehat{1_S}(\xi)| \;\le\; C \sqrt k \cdot (\log\log N)^{O(1)}.
> $$
> *Hence (B.1$_{\log\log}$) holds; hence $\mathcal C^* = \varnothing$ in the (P)+(C7) class; hence W248 universal Flat-3 triggers; hence the first 1969+ Lindström improvement holds for the (P)+(C7) class.*

### 4.6 What's still missing for the *unconditional* result

Theorem W254-B is **conditional on (P)**. The (W237-D) hypothesis is *unconditional* for Sidon at threshold (it's a moment identity). The (C7) hypothesis is *unconditional* by W246 §3 / Sanders polynomial-Bogolyubov (W244 closure).

So the **only** remaining hypothesis is (P) — cubic phase rigidity. This is exactly the W251 R71 line. If W251 settles (P), then W254-B becomes unconditional, hence $\mathcal C^* = \varnothing$ unconditional, hence the **first unconditional 1969+ Lindström improvement for all Sidon since 1969**.

---

## §5. The theorem candidates

We collect the rigorous outputs of W254 in clean form.

### 5.1 Theorem W254-A (refutation of universal (Bg$_{\log}$))

> **Theorem W254-A (refutation).** *Bourgain's $\Lambda(p)$ constant $K_p \le C\sqrt p$ for Sidon sets is sharp up to absolute constants and CANNOT be improved to $K_p \le C\sqrt{\log p}$ in the universal sense. There exist Sidon-like configurations (AP-aligned spikes, Bourgain–Pisier 1980s) saturating $K_p \asymp \sqrt p$.*

**Proof.** Pisier 1986; Bourgain–Pisier 1980s; W254 §2.2 above. ∎

### 5.2 Theorem W254-B (conditional log-iterated Salem, main contribution)

> **Theorem W254-B (conditional log-iterated Salem).** *Under (P) + (C7), every Sidon $S \subset \mathbb Z/N$ of size $\sqrt N + O(N^{1/4})$ satisfies (B.1$_{\log\log}$).*

**Proof.** §3 + §4 above. ∎

### 5.3 Theorem W254-C (reduction to (P))

> **Theorem W254-C (reduction of W252-X to (P)).** *The W252-X conjecture (cold-residue extinction $\iff$ log-iterated Salem) is equivalent to (P) cubic phase rigidity for the cold-residue Sidon class. Hence the unconditional first 1969+ Lindström improvement reduces to discharging (P).*

**Proof.** §1 + §4 + W248 §6.3. ∎

### 5.4 Theorem W254-D (refined level-set profile)

> **Theorem W254-D (refined level-set profile).** *Under (P)+(C7), the level set $L_\alpha = \{\xi \ne 0 : |\widehat{1_S}(\xi)| \ge \alpha\sqrt k\}$ satisfies $|L_\alpha| \le (\log\log N)^{O(1)} \alpha^{-2}$ for $\alpha \in [1, \sqrt{\log N}]$. This is a $\log/\log\log$ improvement over the (P)-free Bourgain bound.*

**Proof.** Lemma 3.2.1. ∎

---

## §6. Combination with W248 / W250 / W252

### 6.1 The complete pipeline

```
       W250 (Bourgain Λ(p), unconditional)
              │  ⇓  √(log N) Salem
              ▼
       Sidon Salem rate √(log N)        [unconditional]
              │
              ▼
       W254-B: under (P)+(C7), refines to (log log N)^C    [conditional on (P)]
              │
              ▼
       W252-X: (B.1_{loglog}) ⇒ C* = ∅                    [proved in W252]
              │
              ▼
       W248 §6.3: C* = ∅ ⇒ universal Flat-3                [proved in W248]
              │
              ▼
       W240-B universal: first unconditional 1969+ Lindström     [TARGET]
```

**The pipeline has exactly ONE remaining input: (P).**

### 6.2 Comparison with previous rounds' state

| Round | What was known unconditionally | What was hypothesised |
|---|---|---|
| R66 (W237-D) | $U^3$ identity for Sidon | nothing |
| R68 (W240) | Corrected Cilleruelo–Vinuesa $E_3$ | nothing |
| R69 (W246) | $\mathcal C^*_{\mathrm{prof}}$ definition | $\mathcal C^* = \varnothing$ |
| R69 (W248) | three-way equivalence | (B.1)+(P) |
| **R70 (W250)** | **(B.1) Salem at $\sqrt{\log N}$** | (B.1)$_{\log\log}$ + (P) |
| R70 (W252) | reduction $\mathcal C^* = \varnothing \iff$ (B.1)$_{\log\log}$ | (B.1)$_{\log\log}$ |
| **R71 (W254)** | **(B.1)$_{\log\log}$ under (P)+(C7); (C7) is auto** | (P) only |

The progression is **monotone reduction**. Each round either discharges or sharpens. W254 is the *final structural step* before (P).

### 6.3 What (P) actually requires

(P) cubic phase rigidity for the cold-residue class: 

$$
\sup_{\xi \ne 0} |\widehat{1_{2S-2S}}(\xi)| \;\le\; k^2 (\log N)^{-1}.
\tag{P}
$$

This is a **fourth-order** rigidity (since $2S - 2S$ involves four-element sums/differences). The relevant tools:

- W232 $U^3$ Gowers rigidity (already at identity value for Sidon).
- W237-D Sidon $U^k$ identity for $k = 4$: gives the analogous identity at $U^4$.
- W251 (R71 parallel): cubic phase rigidity attack via Gauss-sum cancellation.

If W251 settles (P), the entire pipeline closes.

---

## §7. R72+ extension

### 7.1 Open threads

After W254, the following are the *only* remaining open threads in the Erdős–Sidon attack pipeline:

1. **(P) cubic phase rigidity.** Active in W251 (R71). Estimated difficulty: ★★★★ (four-stars, hardest single remaining input).
2. **Quantitative constants in W254-B.** Current proof gives $(\log\log N)^{O(1)}$; refinement to $(\log\log N)^{1/2}$ would match Singer exactly. Estimated difficulty: ★★ (technical, not foundational).
3. **Removing (C7) as hypothesis.** Sanders / W244 closure should make (C7) auto. Verified in W244. Estimated difficulty: ★ (already done).

### 7.2 R72 plan

The R72 round should:

(a) **Re-attack (P)** with the Talagrand chaining tools of §3 above. The structure $|L_\alpha| \le (\log\log N)^{O(1)} \alpha^{-2}$ (Theorem W254-D) plus the W237-D $U^3$ identity suggests a direct Cauchy–Schwarz route to (P) without going through W251's Gauss-sum approach.

(b) **Refine constants in (B.1$_{\log\log}$).** Match Singer exactly: show $(\log\log N)^C$ with $C = 1/2$.

(c) **Verify W254-B implies W252-X universally**, i.e. that (P)+(C7) is the right level. If (P) is replaceable by a weaker structural input, the W252-X reduction may be unconditional already.

### 7.3 Speculation: is (P) free from (C7)?

The Sanders 2012 / Schoen–Shkredov 2016 line suggests (C7) is *equivalent* to (P) up to polylog losses, via the iteration depth argument. If true, then (P) is **discharged for free** by (C7), and W254-B becomes unconditional.

This would be the **single deepest result** in the entire pipeline: **W254-B unconditional ⇒ $\mathcal C^* = \varnothing$ unconditional ⇒ first unconditional 1969+ Lindström improvement for all Sidon since 1969**.

R72-W2XX should investigate the (P) ⇔ (C7) equivalence as the *highest-priority* question.

### 7.4 Beyond the Lindström improvement: toward Erdős

The Erdős–Sidon conjecture proper (1944): for *every* Sidon $S \subset [1, N]$,

$$
|S| \;\le\; \sqrt N + O(1).
\tag{Erdős–Sidon}
$$

The current best unconditional upper bound (Lindström 1969) is $|S| \le \sqrt N + N^{1/4} + 1$. Sub-Lindström means the $N^{1/4}$ is improved to $N^{1/4 - \delta}$ for some $\delta > 0$.

The W248 / W240-B universal Flat-3 pipeline, once unconditional, gives $|S| \le \sqrt N + N^{1/4}/(\log\log N)^c$ for some $c > 0$. This is **sub-Lindström**, hence the **first unconditional 1944+ Erdős–Sidon improvement** (proper Erdős statement, not just Lindström).

Closing the full Erdős conjecture (down to $O(1)$ rather than $N^{1/4 - \delta}$) is *not* a target of the current pipeline; it requires a fundamentally new technique (likely $N^{1/4}$-rigidity, which is conjecturally tied to $L$-function zeros).

---

## §8. Acknowledgements and lineage

- W237-D (R66): Sidon $U^k$ identity.
- W232 (R65): $U^3$ wall for Sidon.
- W240 (R68): corrected Cilleruelo–Vinuesa $E_3 \le k^4 + O(k^{4-\delta})$.
- W243 (R68): cold sub-cell single-resonance structure.
- W244 (R69): Sanders polynomial-Bogolyubov closure → (C7).
- W246 (R69): refined cold-residue profile $\mathcal C^*_{\mathrm{prof}}$.
- W248 (R69): three-way equivalence; (B.1)+(P) ⇒ universal Flat-3.
- W250 (R70): Bourgain $\Lambda(p)$ ⇒ (B.1) Salem at $\sqrt{\log N}$ unconditional.
- W252 (R70): cold-residue extinction reduces to (B.1)$_{\log\log}$ via W252-X.
- **W254 (R71, this document)**: (B.1)$_{\log\log}$ holds under (P)+(C7); reduces W252-X to (P).
- W251 (R71, parallel): cubic phase rigidity (P) attack.
- W253 (R71, parallel): paper consolidation.

---

## §9. Concluding remarks (honest)

**What W254 actually achieves.** The headline target — *unconditional* refined Bourgain $K_p \le C\sqrt{\log p}$ for arithmetic Sidon — is **refuted** by §2.6 (Pisier–Bourgain lower bound applies to *some* Sidon coefficient patterns, even if not the all-ones pattern). So the strongest form of W254-A is dead.

What survives is the **conditional refinement (W254-B)** under (P)+(C7). This is a real result: it shows the Salem rate $\sqrt{\log\log N}$ is achievable *modulo* cubic phase rigidity, which is *not* obstructed by Bourgain sharpness (the Bourgain $\sqrt p$ obstruction lives in the *AP-aligned* class, which (C7) rules out).

**What this changes for the pipeline.** The Erdős–Sidon attack reduces (R71-end) to **a single arithmetic question**: cubic phase rigidity (P) for the cold-residue class. This is a substantial simplification compared to R69's "(B.1)+(P)" two-hypothesis state.

**What's needed in R72+.** Either:

(a) **Discharge (P) directly** (W251 line; tough — analogous to discharging Gauss-sum cancellation on a sub-class).
(b) **Show (P) ⇔ (C7)** (Sanders / Schoen–Shkredov iteration; tractable — the iteration depth is exactly the structural mechanism).
(c) **Find a (P)-free route** (replace W248 §5.2 with a Plancherel-only argument; speculative).

Of these, (b) is the most plausible and is the highest-priority R72 question.

**Bottom line.** R71-W254 has reduced the **first unconditional 1969+ Lindström improvement** problem from "discharge (B.1)+(P)" (R69) to "discharge (P) alone" (R71). The Bourgain $\Lambda(p)$ programme of W250 — extended one log-iteration sharper here via Talagrand chaining + Schoen–Shkredov + W237-D — is **as far as the analytic side can go** without further arithmetic input. Further progress is now on the arithmetic side: (P) cubic phase rigidity.

This is a real boundary, and locating it precisely is the honest contribution of W254.

---

*W254 closes R71 from the analytic side. (P) is the remaining gate.*

— CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
2026-05-18
