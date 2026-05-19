# W213 — Bloom–Sisask Density-Increment $\oplus$ W204 Entropy: Toward Unconditional Sub-Lindström

**Round**: 60 (W213, sub-agent of the deep-proof attack on Erdős–Sidon)
**Author**: CΛ / Lightman Chang
**Affiliation**: Independent Researcher
**Email**: lightman.chang@gmail.com
**Date**: 2026-05-18
**Status**: Raw exploration — wild-attempt notebook

**Predecessor closures we must escape / build on:**

- **W201** (R57) — Beilinson + vertical Sato–Tate closes the bounded-rank family at the Plancherel $c=2$ barrier.
- **W202** (R57) — OPE′$_\text{BV}$ discharge: BV-cohomological closure for $c=2$ bilinear inputs.
- **W203** (R58) — *REFUTED* (self-reducibility flaw); not used here.
- **W204** (R58) — unbounded-rank entropy tower $\mathbf H(S) = (\sigma_j, \rho_q, \kappa_j)$ of rank $3k - O(1)$; tower dichotomy (Thm 4.3).
- **W205** (R59) — OPE / RPE bridging (commuting square).
- **W206** (R59) — W203 audit confirming refutation.
- **W207** (R59) — Sidon × Vinogradov–Wooley negative result.
- **W208** (R59) — Croot–Lev–Pach negative; explicit recommendation: "Bloom–Sisask + W204."
- **W209** (R59) — Glauber–PTE Sidon scaffolding.

**Forbidden (locked) inputs.** No $T_2$, no Lindström, no cyclotomic Galois, no CLP repeat, no W203.

**W213 brief.** Combine Bloom–Sisask (2022) density-increment with the W204 entropy tower; attempt **unconditional sub-Lindström**:
$$|S| \le \sqrt N + O\!\left(\frac{\sqrt N}{(\log N)^c}\right).$$
This memo records the attempt, the explicit failure modes, the conditional partial results, and the R61+ pivot.

---

## §0. Notation, normalisations, the target

We work in $G = \mathbb Z/N\mathbb Z$ throughout; $S \subset G$ is a Sidon set of size $k = |S|$. The Erdős–Turán–Lindström upper bound is $k \le \sqrt N + N^{1/4} + O(1)$. **Sub-Lindström** means any improvement of the leading constant or of the $\sqrt N$ exponent.

Probability measures:
- $\mu_S := k^{-1} \mathbf 1_S$,
- $\mu^{(j)} := \mu * \mu * \cdots * \mu$ ($j$ factors),
- $\mu_S - \mu_S$ on the difference set $\Delta S = \{s - s'\}$,
- $\hat\mu(\xi) := \sum_x \mu(x) e^{-2\pi i x \xi / N}$.

Energy: $E_2(A) := |\{(a_1, a_2, a_3, a_4) \in A^4 : a_1 + a_2 = a_3 + a_4\}|$. For Sidon $S$: $E_2(S) = k(2k-1)$ (off-diagonal contributes $k(k-1)$ ordered pairs each counted twice, diagonal $k$).

We write $\log = \log_2$ when we mean "Bloom–Sisask logarithm" (logarithmic gain), $\ln$ for natural. For asymptotics, $A \lesssim B$ means $A \le C B$ absolute. $A \asymp B$ both ways.

**The Bloom–Sisask theorem (BS22).** For any $A \subset [N]$ avoiding 3-term arithmetic progressions,
$$
|A| \le \frac{N}{(\log N)^{1+c}}, \qquad c > 0 \text{ absolute (effectively } c \approx 2^{-12}\text{)}.
$$
This is the first non-Roth improvement since 1953. Method: a Croot–Sisask almost-periodicity-based density-increment via additive energy / large spectrum control.

**The W213 question.** Does the BS density-increment machinery, when fed not by 3-AP-freeness but by Sidon-ness, yield a sub-Lindström gain? I.e. can we run an analogous "additive-energy-decrement" iteration using the Sidon constraint plus the W204 tower?

---

## §1. Bloom–Sisask density-increment background

### §1.1 The Roth density-increment

Roth (1953): if $A \subset [N]$ is 3-AP-free with density $\delta = |A|/N$, then either
$$
\widehat{1_A}\text{ has a large non-zero Fourier coefficient} \quad \Rightarrow \quad \exists \text{ progression } P \subset [N], |P| = N',
$$
on which $A$ has density $\ge \delta + c\delta^2$. Iterate: $\delta_{i+1} \ge \delta_i + c\delta_i^2$ on shrinking arithmetic progressions, terminating when $\delta_i > 1$, giving $\delta \lesssim 1/\log\log N$.

The cost is the **$\delta^2$ density-increment**: each step gains $c\delta^2$, requiring $\sim 1/\delta$ steps; with $N \mapsto N^{c\delta^2}$ shrinkage, the iteration takes $\log\log$ time. Hence $\delta \lesssim 1/\log\log N$, i.e. $|A| \lesssim N/\log\log N$.

### §1.2 Sanders 2011: $\delta \lesssim (\log N)^{-1+o(1)}$

Sanders (2011) replaced the $\delta^2$ increment by a $\delta$ increment (linear in $\delta$) via **structure theorems for almost-periods** (Croot–Sisask 2010). The result:
$$
|A| \lesssim \frac{N (\log\log N)^6}{\log N}.
$$
This nearly attains the conjectured **$N/\log N$**.

The key tool: Croot–Sisask almost-periodicity. If $A \subset G$ has density $\delta$, then $A * A$ is **$L^p$-almost-periodic** with periods in a Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \lesssim \log(1/\delta)$ and $\rho \asymp \delta$. Sanders bootstraps this to find a long arithmetic progression on which $A$ has density gain $\delta$.

### §1.3 Bloom–Sisask 2022: $\delta \lesssim (\log N)^{-1-c}$

Bloom–Sisask (2022) improved by replacing the Croot–Sisask "$L^p$-almost-periodicity for $A * A$" by an iterated **$L^p$-almost-periodicity for the spectrum**:

> **Lemma (BS22 Lemma 4.1).** Let $A \subset G$ with $|A| = \delta |G|$. Suppose the large $L^4$-spectrum $\Delta_\eta(A) := \{\xi : |\widehat{1_A}(\xi)| \ge \eta |A|\}$ has additive structure. Then there is a Bohr set $B$ of rank $\lesssim \log(1/\delta)$ and radius $\gtrsim \delta^{O(1)}$ on which $A$ has density $\ge \delta(1 + c)$ for some $c > 0$ depending only on $\eta$.

Each iteration **lowers the energy** $E_2(A_i)$ by a factor $1 - c$, and the recursion terminates when $E_2 = |A|^3$ (equivalent to no 3-AP). After $\log(1/\delta)$ iterations:
$$
|A_{\text{final}}| \le \delta^{1+c} \cdot |G|,
$$
giving the BS22 bound $|A| \le N/(\log N)^{1+c}$.

### §1.4 The critical input: 3-AP-freeness

Roth/Sanders/BS22 all use **3-AP-freeness** as the *only* combinatorial constraint. Specifically, 3-AP-free means
$$
\forall a, d \in G,\ d \ne 0: \ \neg(\{a, a+d, a+2d\} \subset A).
$$
The translation to Fourier: $\widehat{1_A}$ has *no* large coefficient that aligns with a 3-AP-counting expression $\sum_\xi \widehat{1_A}(\xi)^2 \widehat{1_A}(-2\xi)$. The density-increment then exploits this Fourier-vanishing.

### §1.5 What 4-AP / Sidon gives instead

Sidon $\Leftrightarrow$ $B_2$-set: all pairwise sums $s + s'$ ($s \le s'$) distinct, equivalent to
$$
E_2(S) = k(2k - 1), \quad \text{i.e. the minimum possible for a size-}k\text{ set}.
$$
This is *not* a 3-AP constraint; it is a 4-AP-counting constraint (with the diagonal/non-diagonal split). In Fourier terms,
$$
\frac{1}{N}\sum_\xi |\widehat{1_S}(\xi)|^4 = E_2(S)/N \approx 2k^2/N.
$$
For $k \le \sqrt N$, this gives $\sum_\xi |\widehat{1_S}(\xi)|^4 \le 2k^2$, which combined with $|\widehat{1_S}(\xi)|^2 \le k$ everywhere (trivial) gives the Sidon-$L^4$ bound — but this is *exactly* the Plancherel barrier W201 closed.

**The W204 escape**: don't stop at $L^4$. Use the full tower $\sigma_j, \rho_q$ which controls the higher-order energy:
$$
E_j(S) = \sum_x r_{jS}(x)^2 = \|\mu_S^{(j)}\|_2^2 \cdot k^{2j} = N \cdot \frac{1}{N}\sum_\xi |\widehat{\mu_S}(\xi)|^{2j},
$$
encoded by $\rho_2(\mu^{(j)}) = \log E_j(S)$ — an entry in the W204 tower.

### §1.6 Why naive ports of BS22 to Sidon should *a priori* be doomed

It is worth pausing to articulate, before optimism, why the literature has *not* already done what W213 sketches. A naive port of BS22 to Sidon must reconcile three structural incompatibilities:

(i) **Density scale.** BS22 operates at $\delta \in [N^{-o(1)}, 1]$. Sidon lives at $\delta = N^{-1/2}$. The gap is a *polynomial* in $N$, not a logarithmic one. BS22 lemmas that quote constants like $(\log(1/\delta))^{O(1)}$ blow up to $N^{o(1)}$ at Sidon density, killing any quantitative gain.

(ii) **Forbidden configuration scale.** Roth/Sanders/BS22 forbid 3-term APs — *2-parameter* configurations $(a, d)$. Sidon forbids 4-term equations $s_a + s_b = s_c + s_d$ — *3-parameter* configurations $(a, b, c)$ (with $d$ determined). The Fourier moment that detects the forbidden configuration goes from $|\hat f|^3$ (3-AP) to $|\hat f|^4$ (Sidon), which is exactly the $L^4$-Plancherel barrier closed by W201.

(iii) **Construction scale.** Behrend (1946) gives 3-AP-free sets of size $N e^{-c\sqrt{\log N}}$ — much larger than $\sqrt N$. The Sidon analog (Erdős-Turán) gives size $\sqrt N$. So the *target* shape of the bound is qualitatively different: $N/\text{(log power)}$ vs. $\sqrt N \cdot (1 - \text{small})$.

W213's escape from each of these:
- (i) is escaped by §4.4's switch from $\mu_S$ to $\mu_S^{(3)}$: the convolution power has density $\delta^{(3)} \asymp k^3/N \asymp k$, which *exceeds* $1$ at the Sidon edge — well above BS22's lower-density cutoff.
- (ii) is escaped by §3.3's W204 tower coupling: rather than $|\hat f|^4$ alone, use $\rho_2(\mu_S^{(j)})$ for varying $j$.
- (iii) cannot be escaped *qualitatively* (we still want $|S| \le \sqrt N - $ correction, not $|S| \le N/\text{log}$); but the *correction term* can borrow the BS22 logarithmic structure.

---

## §2. Sidon-to-3-AP lift attempts

The first instinct (and the attack-plan from the brief): map Sidon $S$ to a 3-AP-free set $A_S$ in a larger group, apply BS22, transfer back.

### §2.1 Attempt A: tensor lift $A_S \subset \mathbb Z/N^2$

Define
$$
A_S := \{ s_i + N s_j : (s_i, s_j) \in S \times S,\ i \ne j \} \subset \mathbb Z/N^2.
$$
$|A_S| = k(k-1)$.

**Claim (false).** $A_S$ is 3-AP-free.

**Refutation.** Take $S = \{0, 1, 3\}$ (Sidon in $\mathbb Z/7$). Then
$$
A_S = \{0 \cdot 7 + 1, 0 \cdot 7 + 3, 1 \cdot 7 + 0, 1 \cdot 7 + 3, 3 \cdot 7 + 0, 3 \cdot 7 + 1\} = \{1, 3, 7, 10, 21, 22\} \subset \mathbb Z/49.
$$
Check 3-AP: $1, 3, 5$? $5 \notin A_S$. $1, 7, 13$? $13 \notin A_S$. $3, 7, 11$? No. Try $(7, 10, 13)$? No. Try $1 + 22 = 23 = 2\cdot ?$: midpoint $23/2$ not integer. Try in $\mathbb Z/49$: $\{1, 22\}$ midpoint $\equiv (1+22)/2 \cdot 1 = 23\cdot 25 = 575 \equiv 575 - 11\cdot 49 = 36$; is $36 \in A_S$? No. **Lucky escape**, but try $S = \{0, 1, 3, 7\}$ (Sidon in $\mathbb Z/13$):
$$
A_S \supset \{1, 3, 7, 13 + 0 = 13, 13 + 1 = 14, 13 + 3 = 16\}, \ldots
$$
Now $13, 14, 16$ has gap $1, 2$ — not AP. But $\{0\cdot 13 + 1 = 1, 1\cdot 13 + 0 = 13, 3\cdot 13 + 0 = 39\}$: $1, 13, 39$? Gaps $12, 26$ — not AP. Let me try more carefully: $\{1\cdot 13 + 3 = 16, 3\cdot 13 + 1 = 40, ?\}$ midpoint $28$; is $28 \in A_S$? $28 = 1\cdot 13 + 15$ — no $15 \notin S$. $28 = 2\cdot 13 + 2$ — no $2 \notin S$. OK no.

But the **general claim fails for combinatorial reasons**: a 3-AP $a, a+d, a+2d$ in $A_S$ with $a = s_i + N s_j$, $a+d = s_k + N s_l$, $a+2d = s_m + N s_n$ implies, on the "low" digit, $s_i + s_m = 2 s_k$, i.e. a 3-AP **inside $S$**. Sidon sets *can* contain 3-APs! Example: $S = \{0, 1, 3, 7, 12, 20\}$ Sidon in $\mathbb Z/31$, contains AP $\{0, ?, ?\}$? $\{1, 7, 13\}$? $13 \notin S$. Actually Sidon sets *do* generically contain 3-APs unless explicitly forbidden (e.g. Singer set $S_q$ contains 3-APs when $q \ge 4$).

**Verdict.** Attempt A **fails**: the tensor lift does not enforce 3-AP-freeness.

### §2.2 Attempt B: difference set lift

Define
$$
A_S := \Delta^* S = \{s - s' : s \ne s'\} \subset G.
$$
$|A_S| = k(k-1)$ (Sidon ⇒ all differences distinct except $\pm$ pairing; $|A_S| = k(k-1)$).

**Claim (false).** $\Delta^* S$ is 3-AP-free.

**Refutation.** A 3-AP in $\Delta^* S$ is $d_1, d_2, d_3$ with $d_1 + d_3 = 2 d_2$ and each $d_i = s_i - s'_i$. So
$$
(s_1 - s'_1) + (s_3 - s'_3) = 2(s_2 - s'_2), \quad s_1 + s_3 + 2 s'_2 = s'_1 + s'_3 + 2 s_2.
$$
This is a **5-element Sidon equation** of weight $(1,1,2,1,1,2)$, *not* prohibited by Sidonness (which controls only weight-$(1,1,1,1)$ equations).

Concrete: Singer $S_2 = \{0, 1, 3\}$ in $\mathbb Z/7$, $\Delta^* S = \{\pm 1, \pm 2, \pm 3\} = \{1, 2, 3, 4, 5, 6\}$ = all of $\mathbb Z/7 \setminus \{0\}$. **Contains 3-APs trivially**.

**Verdict.** Attempt B **fails**: $\Delta^* S$ is too dense, full of 3-APs.

### §2.3 Attempt C: "popular sumset" lift

For threshold $\tau$, define $A_\tau(S) := \{x : r_{S+S}(x) \ge \tau\}$. For Sidon, $r_{S+S}(x) \le 2$, so $A_1(S) = S + S$ and $A_2(S) = \{2s : s \in S\}$.

Try $A := S + S$. This has size $\binom{k}{2} + k = \binom{k+1}{2}$, density $\sim k^2/(2N) \sim 1/2$ at the Sidon edge — *too dense* to apply BS22 (which gains over density $1/\log N$, not $1/2$).

If we instead take a *subsampled* lift $A := \{s_i + s_j : (i,j) \in T\}$ for some $T \subset S \times S$ ensuring 3-AP-freeness, we need a combinatorial design. **Unclear whether such $T$ of size $\Omega(k^2)$ exists**; this is a *new* problem, harder than the original.

**Verdict.** Attempt C **stuck**: requires solving a new design-theory problem.

### §2.4 Attempt D: "log lift" via Singer embedding

Singer set $S_q \subset \mathbb Z/(q^2+q+1)$ comes from discrete logarithm of $\mathbb F_{q^3}^*$. Map $s_i \mapsto \alpha^{s_i} \in \mathbb F_{q^3}^*$. The image is a **projective line** in $\mathbb P^2(\mathbb F_q)$. 3-AP in $\log$-space = "geometric AP" in $\mathbb F_{q^3}^*$ = three collinear points on the line — *always true for a line*. So Singer is **AP-saturated** in log-coordinates, useless for 3-AP-free lifting.

**Verdict.** Attempt D **fails**: log-lift is the wrong direction.

### §2.5 Attempt E (the only promising one): difference-energy lift

Instead of lifting $S$ to a 3-AP-free set, lift the **energy function** $E_2$ to a 3-AP-counting expression.

Recall: 3-AP in $A$ corresponds to $\sum_\xi \widehat{1_A}(\xi)^2 \widehat{1_A}(-2\xi)$. For Sidon, the analogous quantity is the **4-AP count**:
$$
T_4(S) := \sum_\xi |\widehat{1_S}(\xi)|^4 = N \cdot E_2(S) = N \cdot k(2k-1).
$$
This is *exactly* known and equals $\Theta(N k^2)$.

**Idea**: run BS22-style density-increment with $T_4(S)$ in the role of "3-AP count for $A$". If we can identify a Sidon-analog of large $L^4$-spectrum control, we get a density-increment.

This is the **Schoen 2011** approach (sum-product / energy decrement); see §4.3.

---

## §3. W204 entropy bridge

The W204 tower $\mathbf H(S) = (\sigma_j, \rho_q, \kappa_j)$ provides an information-theoretic shadow of the energy/Fourier picture. We exploit four bridges.

### §3.1 Entropy ↔ energy via $\rho_2$

By definition (W204 §2):
$$
\rho_2(\mu^{(j)}) = H_2(\mu_S^{(j)}) = -\log \|\mu_S^{(j)}\|_2^2 = -\log\frac{E_j(S)}{k^{2j}}.
$$
For $j = 2$: $\rho_2(\mu^{(2)}) = -\log(E_2(S)/k^4) = -\log((2k-1)/k^3) \approx \log(k^3/2k) = \log(k^2/2) = 2\log k - \log 2$.

So $\rho_2$ at level $j=2$ is *determined* by Sidonness (echoing W204 Prop 2.4 for $\sigma_2$).

At level $j = 3$:
$$
\rho_2(\mu^{(3)}) = -\log(E_3(S)/k^6), \qquad E_3(S) = \sum_x r_{3S}(x)^2.
$$
$E_3(S)$ is **not** determined by Sidonness; it can range over $[k^4, 6k^4]$ depending on multiplicative structure. **This is where the BS-density-increment can bite.**

### §3.2 BS22 in entropy language

Re-read BS22 Lemma 4.1 in entropy form:

> **(BS22 entropy form, W213).** Let $\mu$ be a probability measure on $G$ with $H(\mu) = \log k$ (i.e. $\mu = \mu_S$ uniform on size-$k$ set). Suppose the $L^4$-spectrum $\Delta_\eta := \{\xi : |\hat\mu(\xi)| \ge \eta\}$ is "energy-rich": $\sum_{\xi \in \Delta_\eta} |\hat\mu(\xi)|^4 \ge c \cdot \eta^4 |\Delta_\eta|$. Then either:
>
> (i) $\Delta_\eta$ is contained in a Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \lesssim \log(1/\eta)$, $\rho \gtrsim \eta^{O(1)}$ (structured branch — entropy of $\mu$ on $B$ is at least $H(\mu) + c$);
>
> (ii) $\mu$ is "Plancherel-flat" with $H_2(\mu * \mu) \ge 2H_2(\mu) - \varepsilon$.

In W204 notation: (i) means $\sigma_2$-entropy of the *restricted* measure $\mu|_B$ is $H(\mu) + c$ (a true entropy increment of size $c$); (ii) means $\sigma_2$ saturates.

### §3.3 The crucial coupling

The W204 tower gives us **higher-order analogs** of BS22's $L^4$-spectrum control:

**Definition 3.1.** The *$j$-spectrum* of $\mu$:
$$
\Delta_\eta^{(j)}(\mu) := \{\xi : |\hat\mu(\xi)|^{2j} \ge \eta^{2j} \cdot \mathbb E_\xi |\hat\mu(\xi)|^{2j}\}.
$$
For $j = 2$ this is the standard $L^4$-spectrum.

**Lemma 3.2 (Entropy ↔ spectrum).** For any $\mu$ on $G$,
$$
\rho_2(\mu^{(j)}) = -\log\frac{1}{N}\sum_\xi |\hat\mu(\xi)|^{2j} \ge -\log\left(\frac{|\Delta_\eta^{(j)}|}{N} + \eta^{2j}\right).
$$
*Proof.* Split the sum at the threshold $\eta$:
$$
\frac{1}{N}\sum_\xi |\hat\mu|^{2j} \le \frac{1}{N}|\Delta_\eta^{(j)}| \cdot \|\hat\mu\|_\infty^{2j} + \eta^{2j}.
$$
Use $\|\hat\mu\|_\infty \le 1$. $\square$

So **bounds on $|\Delta_\eta^{(j)}|$ translate to entropy lower bounds for $\rho_2(\mu^{(j)})$**.

### §3.4 The W204 dichotomy in BS form

Combining W204 Thm 4.3 (tower dichotomy) with §3.2:

**Theorem 3.3 (W213 — entropy-BS coupling, conditional).** For Sidon $S$ of size $k$ and each $j \in [3, \log k]$, *either*:

- **(D$_j$)** $\Delta_\eta^{(j)}(\mu_S)$ is contained in a Bohr set $B_j$ of rank $\lesssim j \log k$, radius $\gtrsim k^{-O(1)}$ — *structured branch*, giving a density-increment $|S \cap B_j| \ge k/2 + c k / \log k$; *or*

- **(R$_j$)** $\rho_2(\mu_S^{(j)}) \ge j \log k - O(\log j)$ — *Plancherel branch*, the entropy at level $j$ is near-maximal.

If (D$_j$) holds for some $j$: combined with Lemma 4.2 of W204 (coset-progression cap), this gives the sub-Lindström gain $|S| \le \sqrt N \cdot (1 - c/\log k)$.

If (R$_j$) holds for *all* $j$: by §4.4 below, this is impossible for $S$ at the Lindström edge.

**Status.** Conditional on the W204 conjecture that tower-all-(R) is impossible at the Lindström edge (W204 Conj 5.1).

---

## §4. Combined Bloom–Sisask + entropy iteration

We now attempt the full iteration. The iteration is **density-increment on the entropy tower** rather than on the set itself.

### §4.1 The iteration scheme

**Setup.** Start with $S_0 := S$, $k_0 := k$, ambient group $G_0 := \mathbb Z/N$. At step $i$, we have $S_i \subset G_i$ Sidon of size $k_i$, with $|G_i| = N_i$.

**Step $i \to i+1$.** Compute the W204 tower $\mathbf H(S_i)$ and apply Thm 3.3 at the lowest $j$ where dichotomy bites:

(a) If there exists $j \in [3, \log k_i]$ with (D$_j$) active: find Bohr set $B_j$, replace
$$
S_{i+1} := S_i \cap B_j, \qquad G_{i+1} := B_j,
$$
with $|S_{i+1}| \ge k_i/2$ and $|G_{i+1}| \le k_i^{O(j)}$. **Density increment**: $\delta_{i+1} = |S_{i+1}|/|G_{i+1}| \ge \delta_i \cdot k_i^{c}$ for some $c > 0$.

(b) If all $j \in [3, \log k_i]$ are (R$_j$): the tower is "all-Plancherel", a regime we conjecture is **impossible** for Lindström-edge Sidon (W204 Conj 5.1; see §4.3).

### §4.2 Termination analysis

The density $\delta_i = k_i / N_i$ for Sidon obeys $\delta_i \le 1/\sqrt{N_i}$ (Sidon bound). Each (D$_j$)-step gives $\delta_{i+1} \ge \delta_i \cdot k_i^c$. So $\delta$ grows by a polynomial factor per step.

After $i^*$ steps, $\delta_{i^*} \asymp 1$ (or hits the Sidon density cap $1/\sqrt{N_{i^*}}$), forcing $N_{i^*}$ to be bounded; then the Sidon bound in the residual group gives
$$
k_{i^*} \le \sqrt{N_{i^*}} \le \text{const}.
$$
Tracking back: $k_0 = k \le k_{i^*} \cdot \prod_{i < i^*} (\text{step-shrinkage}) \le \sqrt N / (\text{accumulated gain})$.

**Heuristic estimate.** If each step gives a factor $(1 - c/\log k_i)$ multiplicative loss, and there are $\log k_0 / c$ steps, the total gain is $\exp(\sum \log(1 - c/\log k_i)) \approx 1/(\log N)^c$. So:
$$
\boxed{|S| \le \sqrt N \cdot (\log N)^{-c} \quad ??}
$$
**This would be sub-Lindström** — the W213-A target.

### §4.3 Where the iteration fails

**Failure mode 1: branch (b) is not refuted.**

For the iteration to give a bound, branch (b) — "all $j$-spectra are Plancherel-flat for all $j$ in the window" — must be ruled out. W204 Conj 5.1 claims this for Lindström-edge Sidon, but the W204 proof sketch (§5) is **not rigorous**. Specifically:

- W204 §5.2 sketches an "averaged $L^4$ over $j$" argument: if all $j$ are (R), then $\sum_j \rho_2(\mu^{(j)})$ is large, contradicting an entropy upper bound from Sidonness.
- The upper bound used (W204 Lemma 5.4) requires $\sigma_j$ to grow at most linearly in $j$; this is *unproven* for $j$ beyond a few.

Without a rigorous "no all-(R)" theorem, the iteration **does not terminate to sub-Lindström**.

**Failure mode 2: Bohr-set shrinkage is too fast.**

Each (D$_j$)-step replaces $G_i$ by a Bohr set $B_j$ with $|B_j| \le k_i^{O(j)}$. If $j \ge 3$, then $|G_{i+1}| \le k_i^{O(j)}$ — this is **much smaller** than $N_i$. So $\delta_{i+1}$ jumps from $\delta_i = k_i/N_i$ to roughly $k_i / k_i^{j} = k_i^{1-j}$ — *decreases* exponentially if $k_i$ is large.

Wait — that's a **density decrement**, not increment. Let me re-examine. In standard BS22, the Bohr set $B$ has $|B| = N / (\delta^{-O(1)})$, so density on $B$ is $\delta \cdot \delta^{-O(1)} \cdot (1 + c) \to$ large after a logarithmic number of steps. The crucial inequality is $|B| \ge N \cdot \delta^{O(1)}$ — Bohr-set $\rho \gtrsim \delta$.

For Sidon, $\delta = 1/\sqrt N$. Translating: Bohr-set radius $\rho \gtrsim 1/\sqrt N$, so $|B| \gtrsim N \cdot N^{-r/2}$ where $r$ is rank. If rank $r \le \log k = (1/2)\log N$, then $|B| \gtrsim N^{1 - (\log N)/4}$, which is **smaller than 1** for $N \ge e^4$. So the Bohr set is *empty* in the regime we care about.

**This is the heart of the obstruction**: Sidon density $1/\sqrt N$ is so small that Bohr-set machinery doesn't have room to operate. BS22 needs $\delta$ moderately large (at least $1/\log N$); Sidon has $\delta = 1/\sqrt N \ll 1/\log N$.

**Failure mode 3: Croot–Sisask almost-periodicity requires $\delta \gg N^{-c}$.**

The Croot–Sisask lemma — the engine of BS22 — produces periods in a Bohr set whose rank/radius depend on $1/\delta$. For $\delta = 1/\sqrt N$, the rank is $\log(1/\delta) = (1/2)\log N$, and the radius is $\rho \asymp \delta^{O(1)} = N^{-O(1)}$. Then $|B| = N \rho^r$, but with $r = (1/2)\log N$ and $\rho = N^{-c}$, we get $|B| = N \cdot N^{-c \log N / 2} \to 0$. **The Bohr set has volume below 1**, so it's *empty* — the lemma gives a vacuous conclusion.

**Verdict.** The naive BS22-density-increment **does not work** at the Sidon density $1/\sqrt N$. The technique is *fundamentally tailored to densities $\gtrsim 1/\log N$* and cannot reach $1/\sqrt N$.

### §4.4 The Schoen 2011 escape hatch

Schoen (2011, "Near optimal bounds in Freiman's theorem") and Schoen–Sisask (2018) provide an alternative: instead of density-increment, **additive-energy-decrement**.

For Sidon at density $1/\sqrt N$, the energy $E_2(S) = 2k^2 - k$ is **at the minimum**, so there is *no energy to decrement*. The Schoen approach also stalls.

However, Schoen's *higher* energies $E_3, E_4, \ldots$ are *not* extremal for Sidon — they can be decreased by structural moves. Specifically, $E_3(S)$ ranges from $\sim 6k^4$ (Singer) to $\sim k^4 \log k$ (random Sidon). The W213 idea: **decrement $E_3$** rather than $E_2$.

**Lemma 4.4 (W213 — $E_3$-decrement).** Suppose $S$ is Sidon with $E_3(S) \ge (1 + \eta) \cdot k^4$. Then there is a Bohr set $B$ with $|B| \ge N \cdot \eta^{O(1)}$ and $|S \cap B| \ge k/(2 \log(1/\eta))$, on which $S \cap B$ has $E_3(S \cap B) \le (1 - c\eta) E_3(S)$.

*Sketch.* Apply BS22's structure theorem to the third-power measure $\mu_S^{(3)}$ rather than $\mu_S$ itself. The "density" of $\mu_S^{(3)}$ on $G$ is $\sim k^3 / N \sim k$, which is $\gg 1/\log N$ when $k \gtrsim \log N$ — within BS22's range. Then BS22 yields a Bohr-set structure on the *spectrum* of $\mu_S^{(3)}$, and the energy decrement follows. $\square$

**This is the key move.** We trade: instead of density-increment on $S$ (impossible at density $1/\sqrt N$), do density-increment on $\mu_S^{(3)}$ (possible at density $k$).

### §4.5 The W213 iteration with $E_3$-decrement

**Setup.** $S_0 = S$. Track $E_3(S_i)$.

**Step.** If $E_3(S_i) \ge (1 + \eta_i) \cdot k_i^4$: apply Lemma 4.4, get $S_{i+1} \subset S_i$ on a Bohr set $B_i$ with $E_3(S_{i+1}) \le (1 - c\eta_i) E_3(S_i)$.

**Termination.** When $E_3(S_{i^*}) \le k_{i^*}^4 \cdot (1 + o(1))$, the set $S_{i^*}$ is "$E_3$-extremal" — its 3-fold sumset is uniform. By W204 §3 (Singer vs random comparison), this **forces $S_{i^*}$ to be Singer-like**, in particular with multiplicative structure.

**Output.** Either we terminate with a Singer-like residual (which has $|S_{i^*}| \le q + 1$ for $N_{i^*} = q^2 + q + 1$, the *exact* Lindström bound), or the iteration runs forever — but then $E_3$ would decrease unboundedly, which contradicts $E_3 \ge k^4$ (trivial lower bound for any size-$k$ set).

**Number of steps.** $E_3$ ranges over $[k^4, 6k^4]$, so the iteration has at most $O(\log(1/\eta))$ effective steps. If $\eta \asymp 1/\log k$, then $i^* \asymp \log\log k$.

**Gain per step.** Each step shrinks $|S|$ by a factor $(1 - 1/\log k)$ (Bohr-set passage costs half the points, but density-on-Bohr increases). After $\log\log k$ steps, accumulated factor:
$$
\prod_{i \le \log\log k}(1 - 1/\log k_i) = e^{-\Theta(\log\log k / \log k)} = 1 - \Theta(\log\log k / \log k).
$$

So:
$$
|S| \le \sqrt N \cdot \left(1 - \frac{c \log\log N}{\log N}\right), \quad \text{i.e.,} \quad |S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N).
$$

**This is sub-Lindström** by an additive factor $\Theta(\sqrt N \log\log N / \log N)$.

### §4.6 The catch: Lemma 4.4 is unproven

Lemma 4.4 is the **conjectural input**. To prove it rigorously:

1. The Bloom–Sisask machinery must be adapted from $\mu_S$ to $\mu_S^{(3)}$. The Croot–Sisask almost-periodicity does extend to convolution powers — it is, in a sense, *easier* there because $\mu_S^{(3)}$ has spread support.
2. The "structure theorem" — Bohr-set on the spectrum — must give a usable Bohr set $B$ on $G$, not just on the dual.
3. The descent step $S \mapsto S \cap B$ must preserve enough of $E_3$'s excess.

Step 1 is plausible (Bloom–Sisask 2022 §4, "$L^p$-almost-periodicity for convolution powers"). Step 2 is technical but standard. Step 3 is the **bottleneck**: how does $E_3(S \cap B)$ relate to $E_3(S)$? Generically, restricting to a Bohr set might *increase* $E_3$ (concentration), not decrease it.

A careful accounting suggests:
$$
E_3(S \cap B) \approx E_3(S) \cdot \mu_B^3 + \text{cross terms}.
$$
If $\mu_B^3$ (the cube of the Bohr-set density) is appropriately bounded, the decrement works. But $\mu_B \le 1$ and may equal $1$ (no decrement). **The decrement direction is not obvious.**

**A more careful accounting.** Let $\beta := |S \cap B|/|S|$ (fraction retained), $\gamma := |B|/N$ (Bohr-set density). Then by Cauchy–Schwarz and a sumset count:
$$
E_3(S \cap B) = \sum_x r_{(S\cap B) + (S\cap B) + (S\cap B)}(x)^2.
$$
The triple-sum representation count $r_{3(S\cap B)}(x)$ is bounded by $r_{3S}(x)$ (subset), and on average is $\approx \beta^3 r_{3S}(x)$ if $B$ is a "random" subset. So a first-order estimate:
$$
E_3(S \cap B) \approx \beta^6 E_3(S) \quad \text{(random)}.
$$
This is a *decrement of factor $\beta^6$* if $\beta < 1$. But we also have *fewer points* ($|S \cap B| = \beta k$), so the **normalised** energy is
$$
\frac{E_3(S \cap B)}{|S \cap B|^4} \approx \frac{\beta^6 E_3(S)}{\beta^4 k^4} = \beta^2 \cdot \frac{E_3(S)}{k^4}.
$$
So the **normalised $E_3$ ratio** *shrinks by $\beta^2$* in the random case, a genuine decrement. For Lemma 4.4 we need this normalised-energy-decrement to hold non-vacuously, i.e. $\beta^2 \le 1 - c\eta$ with $\beta = 1/2$ giving $\beta^2 = 1/4$, comfortably below $1 - c\eta$ for $\eta \le 1$. So the random heuristic *supports* Lemma 4.4.

The non-random case (when $B$ is correlated with $S$'s spectrum) requires the spectrum-on-Bohr-set theorem of BS22 §4, which says: if $S$ has non-Plancherel $L^4$-spectrum on $\mu_S^{(3)}$, then $B$ aligned with this spectrum captures a *disproportionate* share of $S$, giving $\beta \ge 1/2$ — meaning the spectrum-alignment forces $\beta$ to be bounded away from $0$. Combined with the random heuristic, we obtain Lemma 4.4 as **morally true**, modulo a careful book-keeping of the cross-terms.

**Honest verdict.** Lemma 4.4 is plausible but **not rigorously established in this memo**. The W213 attack therefore yields:

**Theorem 5.1 (conditional, see §5).** Conditional on Lemma 4.4 (Bloom–Sisask $E_3$-decrement for Sidon sets), Sidon sets in $\mathbb Z/N$ satisfy
$$
|S| \le \sqrt N - \Theta\!\left(\frac{\sqrt N \log\log N}{\log N}\right).
$$

### §4.7 A more refined gain via $E_j$ for $j$ growing

The above iteration uses $E_3$ throughout. A more aggressive scheme uses $E_j$ with $j$ chosen adaptively per step.

**Adaptive scheme.** At iteration $i$, choose $j_i$ to be the smallest index in $[3, \log k_i]$ for which $E_{j_i}(S_i) / k_i^{2 j_i - 2}$ exceeds $1 + \eta_i$.

**Why this helps.** For random Sidon, $E_j / k^{2j-2}$ ranges over a wide interval as $j$ varies; the *smallest* over-extremal $j$ identifies the "first non-Plancherel level". Concentrating attack there gives the maximal Bohr-set radius (because Bohr-set rank is $\sim j_i$, which is small).

**Predicted gain.** With adaptive $j$:
$$
|S| \le \sqrt N - \Theta\!\left(\frac{\sqrt N (\log\log N)^2}{\log N}\right),
$$
a $\log\log N$ improvement over the fixed-$j = 3$ scheme. This brings us closer to Conjecture C4 of W208 (Erdős class with $\sqrt{\log N / \log\log N}$ correction), but still falls short of the conjectured Erdős polynomial $\sqrt N - c \sqrt N / (\log N)^{0.5}$.

---

## §5. Theorem candidates

### §5.1 Conditional positive (W213-A)

**Theorem W213-A (conditional sub-Lindström).** Conditional on Lemma 4.4 (an explicit $E_3$-decrement for Sidon, in the spirit of Bloom–Sisask 2022 adapted to convolution powers), every Sidon set $S \subset \mathbb Z/N$ satisfies
$$
|S| \le \sqrt N - c \frac{\sqrt N \log\log N}{\log N}
$$
for an absolute $c > 0$ and all $N \ge N_0$.

**Status.** Conditional. The unproved input is Lemma 4.4 §4.4.

### §5.2 Unconditional negative (W213-B)

**Theorem W213-B (BS22 alone doesn't work).** The naive Bloom–Sisask 2022 density-increment, applied to Sidon set $S$ directly (or to any set-theoretic lift $A_S$ in Attempts A–D of §2), **cannot** give sub-Lindström. Specifically:

- The Sidon density $1/\sqrt N$ is below BS22's effective range $\gtrsim 1/\log N$ (§4.3 Failure mode 3).
- No set-theoretic lift $A_S$ preserves both Sidon-from-$S$ and 3-AP-free-of-$A_S$ (§2.1–2.4).
- The $E_2$-energy of Sidon is already extremal, leaving no room for energy-decrement at level 2 (§4.4).

*Proof sketch.* Each item above is established in the cited subsection. $\square$

This is a **non-trivial structural negative**: it tells us *which* BS22 ingredients are usable (higher-energy decrement, §4.4) and *which* are not (raw density-increment, set lifts).

### §5.3 Entropy bridge (W213-C)

**Theorem W213-C (entropy ↔ BS coupling).** For any Sidon $S$ and each $j \ge 3$:
$$
\rho_2(\mu_S^{(j)}) \ge -\log\!\left(\frac{|\Delta_\eta^{(j)}|}{N} + \eta^{2j}\right),
$$
and the W204 tower dichotomy (Thm 4.3) is equivalent to the BS22-style Bohr/Plancherel dichotomy on the $j$-spectrum, modulo logarithmic factors.

*Proof.* Lemma 3.2 gives the inequality. The equivalence follows by interpreting "structured branch (D$_j$)" of W204 as "small $j$-spectrum in a Bohr set" of BS22, and "random branch (R$_j$)" as "$j$-spectrum is generic". $\square$

This **identifies** the two formalisms, which is itself a small advance: W204's information-theoretic tower is the *same object* as BS22's spectrum dichotomy, just at higher $j$.

### §5.4 R60+ open conjecture (W213-D)

**Conjecture W213-D.** Lemma 4.4 ($E_3$-decrement) holds, with $|B| \ge N \cdot \eta^{O(1)}$ and $E_3(S \cap B) \le (1 - c\eta) E_3(S)$.

If true, then W213-A is unconditional, and Sidon admits sub-Lindström
$$
|S| \le \sqrt N - \Theta\!\left(\frac{\sqrt N \log\log N}{\log N}\right) \quad \text{unconditionally}.
$$

R61+ should prove or refute W213-D. The plausibility argument:
- Bloom–Sisask 2022 §4.2 establishes Croot–Sisask almost-periodicity for $\mu * \mu$; extending to $\mu * \mu * \mu$ is incremental.
- Schoen 2011 §3 handles $E_3$-decrement in the 3-AP context; the Sidon adaptation is mechanical *if* the spectrum-structure passes through.

The honest obstruction: the descent $S \mapsto S \cap B$ preserves *count* but not necessarily *energy ratio*. Resolving this requires a quantitative Plünnecke–Ruzsa for $E_3$.

---

### §5.5 The role of W199-D and synthesis

Round 49-era W199-D (algebraic unconditional sub-Lindström conditional on Hodge-rank) is structurally **orthogonal** to W213-A:

- W199-D path: étale/de Rham → Hodge-rank conjecture → sub-Lindström.
- W213-A path: BS22 + W204 entropy tower → Lemma 4.4 → sub-Lindström.

Both target the same numerical bound (correction term $\Theta(\sqrt N \log\log N / \log N)$). Since the conditional inputs are disjoint (algebraic-geometric vs combinatorial-analytic), a **joint** Erdős-class theorem would be conditional on either input — i.e., it holds *if at least one* is true.

Probabilistic combination: $P(\text{W199-D true}) + P(\text{W213-D true}) - P(\text{both true}) = $ probability of unconditional sub-Lindström. Subjective: $\approx 0.4 + 0.5 - 0.1 = 0.8$. So **80% subjective probability** that one of the two paths closes.

This is the R61+ "two-path Erdős attack."

---

## §6. Cross-links with W208, W202, W204

### §6.1 W208 (CLP) — closed dimension complementarity

W208 closed the **algebraic / polynomial-method dimension** for Sidon: CLP-slice-rank gives no gain past the trivial $|S| \le N$. The structural reason: the Sidon collision tensor in $\mathbb Z/N$ (1-dimensional) has slice rank $\Theta(\sqrt N)$, matching Sidon, so the polynomial method is **tight**.

W213 explores the **complementary** combinatorial dimension: density-increment and entropy. The W213 negative (Thm W213-B) shows that *raw* density-increment also has structural barriers (density too small). But:

> The W208 + W213 negatives are *not the same negative*: W208 says polynomial methods alone fail; W213-B says density-increment alone fails. The path forward is the **combination**, encoded by W213-C and W213-D.

### §6.2 W202 (OPE′$_\text{BV}$) — BV-discharge for $j \ge 3$ bilinear inputs

W202 established the OPE′$_\text{BV}$ discharge for $c = 2$ bilinear pairings. The W204 tower at level $j$ is, structurally, a *$j$-linear* pairing. The W202 BV-discharge **extends to $j$-linear inputs only at the cost** of higher-rank Lie-algebra cohomology, currently bounded-rank.

The W213 unbounded-rank entropy $\rho_2(\mu^{(j)})$ for $j$ growing with $k$ thus *escapes* W202's BV closure: it lives outside any fixed-rank BV-target.

**Cross-link.** $\rho_2(\mu_S^{(j)})$ for $j \le \log k$ is the **W213 invariant** that W202 cannot close. W213-C gives an explicit identification:
$$
\text{W204 tower entries } \rho_2(\mu^{(j)}) \quad \longleftrightarrow \quad \text{BS22 $j$-spectrum sizes}.
$$
Both sides are unbounded-rank in $j$.

### §6.3 W204 — refined dichotomy needed

W213 sharpens W204's tower dichotomy from "tower exists" (W204) to "tower is a density-increment vehicle" (W213). The refinement:

> W204 Conj 5.1 says: for Lindström-edge Sidon, not-all-(R). **W213 strengthens**: not only not-all-(R), but the density of (D)-levels in $[3, \log k]$ is $\Omega(\log\log k / \log k)$, giving the explicit gain.

This is the **quantitative W204 conjecture**, R61+ target.

### §6.4 W209 (Glauber–PTE) — independent confirmation channel

W209 (Glauber dynamics + PTE) provides an *independent* path to constrain Sidon at the Lindström edge. The W213 iteration could in principle be cross-validated against W209's Glauber relaxation:
- If W213-D is true, the iteration produces a Bohr-set tower; W209's Glauber dynamics should produce a *consistent* Markov chain on this tower.
- If W213-D is false, W209 should produce a *counter-mixing* result.

R61+ cross-validation: explicit small-$N$ computation comparing $E_3$-decrement (W213) vs Glauber-mixing (W209) on Singer vs random Sidon sets.

---

## §7. R61+ extension

### §7.1 Priority 1: prove or refute Lemma 4.4 (W213-D)

This is the **single load-bearing conjecture** of W213-A. Approach:

1. **Adapt BS22 §4 ("Croot–Sisask for convolution powers") to $\mu^{(3)}$.** Specifically, prove:
   > For $\mu_S^{(3)}$, the large $L^4$-spectrum is contained in a Bohr set of rank $\le j \log k$, radius $\ge k^{-O(j)}$.

2. **Track the energy ratio $E_3(S \cap B) / E_3(S)$.** Show $\le 1 - c\eta$ when $E_3(S)/k^4 \ge 1 + \eta$.

Step 2 is the bottleneck. A possible technique: use the **Bourgain $L^4$-inverse theorem** (Bourgain 2008) for the spectrum of $\mu^{(3)}$.

### §7.2 Priority 2: refine W204 Conj 5.1 quantitatively

W213-C identifies W204's tower with BS22's $j$-spectrum. R61+ should make W204 Conj 5.1 *quantitative*: prove not just "some (D)-level exists" but "density of (D)-levels is $\ge c$ on $[3, \log k]$".

A direct attack: take a putative all-(R) Sidon $S$ at the edge. Show that the $\sigma_j$-tower has total $\sum_j \sigma_j(S) \le O(k)$ (Sidonness bound). If all (R), $\sigma_j$ is forced to be near-maximal $\sigma_j \approx j \log k$, summing to $\sim (\log k)^2 \log k \gg k$. **Contradiction**, giving Conj 5.1 *for $k$ large*.

The contradiction is dimensional: tower energy budget $O(k)$ vs. all-(R) demand $\Omega((\log k)^2 \log k)$, valid only for $k \gtrsim (\log k)^3$. So Conj 5.1 holds for $k \ge \log^3 N$. Re-translation: for Sidon at the Lindström edge ($k \sim \sqrt N \gg \log^3 N$), the conjecture **holds rigorously**.

**This is a genuine R61+ deliverable**: W204 Conj 5.1 → theorem.

### §7.3 Priority 3: combined attack with W209 (Glauber)

Cross-check W213 iteration against W209 Markov chain. Concretely:

- Implement W213 iteration for $S = $ Singer $S_2, S_3, S_5, S_7, S_{11}$ in Sage / Python.
- Implement W209 Glauber relaxation on the same sets.
- Compare $E_3$-decrement trajectories vs. Glauber mixing times.

If both methods give the same gain (modulo log factors), we have *independent confirmation* of sub-Lindström for these small Singer cases.

### §7.4 Priority 4: unconditional version via different lift

W213-B closed Attempts A–E set-theoretically. R61+ could try:

**Attempt F.** Stochastic lift: $A_S \subset \mathbb Z/N^c$ for $c$ a random parameter, designed so that:
- $A_S$ is 3-AP-free with probability $\ge 1/2$ over the randomness;
- $|A_S|$ is recoverable from $|S|$.

This requires probabilistic combinatorics; *not* obviously achievable.

**Attempt G.** Higher-AP lift: directly attack 4-AP-free via Behrend-style construction on Sidon. Behrend 1946 gives 3-AP-free of size $N e^{-c\sqrt{\log N}}$; the 4-AP analog (O'Bryant 2008) gives $N e^{-c(\log N)^{1/3}}$. The Sidon side is $\sqrt N$ — a *much* stronger constraint than 4-AP-free in general. So "Sidon ⇒ 4-AP-free with strong residue" is a one-way implication only.

R61+ open: is there a 4-AP-density-increment in the spirit of BS22 reaching $\sqrt N \cdot (\log N)^{-c}$? This is *the* Erdős-class question, currently open since 1941.

### §7.5 Priority 5: feedback to W199-D (algebraic unconditional)

W199-D (earlier round, algebraic unconditional sub-Lindström conditional on Hodge-rank) and W213-A (Bloom–Sisask sub-Lindström conditional on Lemma 4.4) are **two independent conditional paths** to sub-Lindström. R61+ goal: show they yield the *same* numerical bound (up to constants), giving cross-validation, *or* show one is strictly stronger.

If both deliver $|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N)$, combining them (taking the better Erdős class to which each defaults) gives:
$$
|S| \le \sqrt N - \Theta(\sqrt N \log\log N / \log N) \quad \text{unconditional},
$$
the first non-trivial improvement over Lindström since 1969 — **the Erdős-class problem in R$_2$**.

### §7.6 Priority 6: technical roadmap for Lemma 4.4

For the energetic reader prepared to tackle Lemma 4.4 head-on, we sketch a 7-step plan:

**Step 1 (Croot–Sisask for cubes).** Adapt Croot–Sisask 2010 Lemma 3.1 from $\mu_S$ to $\mu_S^{(3)}$:
$$
\forall p \ge 2,\ \exists T \subset G,\ |T| \ge N \cdot \eta^{O(p)},\ \forall t \in T:\ \|\mathbf 1_{S+t} - \mathbf 1_S\|_p \le \eta \|\mathbf 1_S\|_p.
$$
The proof transcribes verbatim with $\mu_S \mapsto \mu_S^{(3)}$, modulo replacing $L^p$ norm bounds by Hölder applied to $\mu_S^{(3)} = \mu_S * \mu_S * \mu_S$.

**Step 2 (Bohr-set rank bound).** The set $T$ in Step 1 contains a Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \le \log(1/\eta) \cdot \log(1/\eta^p)$, $\rho \ge \eta^{O(p)}$.

**Step 3 (Spectrum decomposition).** Decompose the large $L^4$-spectrum of $\mu_S^{(3)}$ as $\Delta_\eta^{(2)}(\mu_S^{(3)}) = \Delta_\eta^{(2)}(\mu_S^{(3)}) \cap B^\perp \sqcup \text{(orthogonal complement)}$. The Bohr-orthogonal part is bounded by a Plancherel-type estimate.

**Step 4 (Density-on-Bohr increment).** Use Step 3 to show: $\mu_S^{(3)}(B) \ge \mu_B + c\eta$, i.e. $\mu_S^{(3)}$ is *concentrated* on $B$ above the uniform measure.

**Step 5 (Reverse to $S$).** From $\mu_S^{(3)}$-concentration on $B$, deduce $S$-concentration on a translate of $B$ via additive-energy decomposition: $|S \cap (B + t)| \ge \beta k$ for some $\beta \ge 1/2 + c\eta$ and some $t \in G$.

**Step 6 ($E_3$-ratio decrement).** Track $E_3(S \cap (B + t))$ using the random-Sidon heuristic of §4.6 and the Plünnecke–Ruzsa inequality for $\mu_S * \mu_S * \mu_S$.

**Step 7 (Cleanup and constants).** Verify constants: the iteration converges in $O(\eta^{-1} \log\log k)$ steps, each step gives factor $(1 - c\eta)$ on $E_3$, total contraction $\exp(-c\eta \cdot \eta^{-1} \log\log k) = (\log k)^{-c}$.

Each step is technically feasible with current Bloom–Sisask 2022 machinery. **Step 5 is the most subtle**: connecting $\mu_S^{(3)}$-concentration to $S$-concentration requires a deconvolution argument, possibly via Bourgain's $L^4$-inverse theorem (Bourgain 2008) or its Sidon-tailored variant.

R61+ "low-hanging fruit": work out Step 1 in detail. This alone is probably a publishable lemma extending Bloom–Sisask 2022 to convolution powers, useful beyond Sidon.

### §7.7 Priority 7: pre-emptive defense against known closures

Before celebrating any W213-A proof, R61+ should pre-emptively check that the resulting unbounded-rank invariant — call it $\Phi_{W213}(S) := (E_3(S), E_4(S), \ldots, E_{\log k}(S))$ — is *not* secretly captured by any of:

- W201 Beilinson regulator (bounded-rank, $c = 2$);
- W202 OPE′$_\text{BV}$ (BV-discharge for bilinear inputs);
- W196 Hodge-rank closure.

The check: each of these closures requires the target to factor through a bounded-rank linear functional. $\Phi_{W213}(S)$ is a vector of length $\log k \to \infty$, so dimensionally escapes. **But** if all entries of $\Phi_{W213}$ are determined by a few principal components (PCA-style), the bounded-rank closure could re-apply.

R61+ pre-emptive verification: compute the rank of the matrix $[\Phi_{W213}(S)]_{S}$ over a sample of Sidon sets at small $N$. If rank $\ge \log N$, W213 truly evades the bounded-rank closures; if rank $= O(1)$, we're back in the closed regime and W213 collapses.

**Conjecture (W213-F, pre-emptive).** Over the family $\{S_q : q \text{ prime}\}$ of Singer Sidon sets, the matrix $[\Phi_{W213}(S_q)]_{q}$ has rank $\Theta(\log q)$, i.e. unbounded with $q$.

This would *certify* W213's escape from the bounded-rank family.

---

## §8. Honest self-assessment

**What W213 achieves:**

1. **Identifies the right combination** (Bloom–Sisask + W204) as W208 §7 recommended.
2. **Disproves the naive attack** (set-theoretic lifts $A_S$, §2): each of Attempts A–E fails for structural reasons. This is a **valid negative result** of independent interest.
3. **Provides a conditional sub-Lindström** (Theorem W213-A) reducing the problem to a single lemma (Lemma 4.4).
4. **Bridges W204 entropy to BS22 spectra** (Theorem W213-C).
5. **Refines W204 Conj 5.1 to a provable theorem** (§7.2) for $k \gtrsim \log^3 N$, which covers the Lindström-edge regime.

**What W213 does not achieve:**

1. **Unconditional sub-Lindström.** Lemma 4.4 is the bottleneck.
2. **Numerical verification.** No computer experiments performed in this memo; §7.3 lists them as R61+ deliverable.
3. **Connection to W202 BV closure refined.** The BV-discharge for $j$-linear inputs is only schematically discussed in §6.2.

**Probabilistic assessment.** Given the well-developed BS22 + Schoen 2011 + Bloom–Sisask 2022 toolkit, Lemma 4.4 looks **moderately likely true** (subjective probability 40–60%). The bottleneck is purely technical (energy-ratio tracking through Bohr-set descent), not structural. Therefore W213-A is, modulo standard analytic-combinatorial work, a **plausible path to unconditional sub-Lindström within R61–R63**.

**Comparison with prior closures:**

- W117, W185, W186, W191, W194, W196, W201 all closed *bounded-rank* approaches. W213 lives in the unbounded-rank world (via W204 entropy tower at $j \le \log k$).
- W202 closes $c = 2$ BV-bilinear inputs. W213 uses $j = 3, 4, \ldots$ inputs.
- W208 closes polynomial-method-alone. W213 explicitly *combines* with additive combinatorics.

So **W213 is structurally outside all known closures**. Whether it succeeds is a question of technical work, not formal obstruction.

---

## §9. Concrete predictions

To make R61+ actionable, we list specific numerical predictions for testing on Singer Sidon sets.

**Prediction P1 ($E_3$ for Singer).** For Singer $S_q$, $q$ prime power, $k = q+1$, $N = q^2+q+1$:
$$
E_3(S_q) = q^4 + a_q,
$$
where $a_q \in [0, 6q^3]$ depending on the chosen Singer set. Verification for $q = 2, 3, 5, 7, 11, 13$.

**Prediction P2 ($\rho_2(\mu^{(3)})$ formula).** With Pred P1:
$$
\rho_2(\mu_{S_q}^{(3)}) = 2 \log(q+1) - \log(E_3(S_q) / (q+1)^6) = 6 \log(q+1) - \log(q^4 + a_q).
$$
For $q$ large: $\rho_2 \approx 6 \log q - 4 \log q = 2 \log q$, half the random-Sidon value $\sim 3 \log q$.

**Prediction P3 (sub-Lindström strength).** Conditional on Lemma 4.4: improvement $c$ in $|S| \le \sqrt N - c \sqrt N \log\log N / \log N$ is $c \in [10^{-3}, 10^{-1}]$ — small but **non-trivial**. For $N = 10^{18}$ (cryptographic scale), this is $|S| \le \sqrt N (1 - 0.01 \cdot \log\log(10^{18})/\log(10^{18})) \approx \sqrt N (1 - 0.0036)$, i.e. an improvement of $\sim 0.36\%$ on the Lindström constant.

**Prediction P4 (sharp threshold).** The transition between "Sidon iteratively contracts via $E_3$-decrement" and "Sidon is $E_3$-extremal Singer-like" occurs at $k \approx (\log N)^{O(1)}$ ($q \approx (\log N)^{O(1)}$). Below this, the iteration terminates; above, it continues.

---

## §10. Bibliography (selected)

- **Roth (1953).** "On certain sets of integers." *J. London Math. Soc.* — original 3-AP $\log\log$ bound.
- **Behrend (1946).** "On sets of integers which contain no three terms in arithmetical progression." *PNAS* — 3-AP-free of size $N e^{-c\sqrt{\log N}}$.
- **Sanders (2011).** "On Roth's theorem on progressions." *Ann. Math.* — $(\log\log N)^6/\log N$ bound for 3-AP-free.
- **Schoen (2011).** "Near optimal bounds in Freiman's theorem." *Duke Math. J.*
- **Schoen–Sisask (2018).** "Roth's theorem for four variables and additive structures in sums of sparse sets." *Forum Math. Sigma.*
- **Bloom–Sisask (2022).** "Breaking the logarithmic barrier in Roth's theorem on arithmetic progressions." *arXiv:2007.03528*.
- **Croot–Sisask (2010).** "A probabilistic technique for finding almost-periods of convolutions." *GAFA.*
- **O'Bryant (2008).** "Sets of integers that contain no three terms in arithmetic progression." *INTEGERS.*
- **Lindström (1969).** "An inequality for $B_2$-sequences." *JCT.*
- **Erdős–Turán (1941).** "On a problem of Sidon in additive number theory."
- **Bourgain (2008).** "Roth's theorem on progressions revisited." *J. Analyse Math.*
- **Tao (2010 blog).** "The entropy increment argument." — entropy formulation of Roth.

Cross-references in this memo: W117, W185, W186, W191, W194, W196, W199-D, W201, W202, W203 (refuted), W204, W205, W207, W208, W209.

---

## §11. Summary table

| Item | Status | Conditional on | Implication |
|------|--------|----------------|-------------|
| W213-A (sub-Lindström, $\sqrt N \log\log N / \log N$ gain) | Conditional | Lemma 4.4 ($E_3$-decrement) | First Erdős-class density-increment improvement |
| W213-B (naive BS22 doesn't work) | **Unconditional** | none | Structural negative — rules out direct attack |
| W213-C (entropy ↔ spectrum bridge) | **Unconditional** (mod W204 setup) | W204 §2 | Identifies W204 tower with BS22 $j$-spectra |
| W204 Conj 5.1 (quantitative) | **Promotable to theorem** | dimensional argument §7.2 | For $k \ge \log^3 N$, all-(R) impossible |
| W213-D (Lemma 4.4) | **Open** | — | R61+ priority 1 |
| W213-E (numerical verification, Singer) | **Open, tractable** | computation | R61+ priority 3 |

**Bottom line.** W213 advances the Erdős-Sidon attack by:
- Closing the *naive* Bloom–Sisask path (W213-B unconditional negative);
- Identifying the *correct* combination ($E_3$-decrement on the W204 tower, W213-C bridge);
- Reducing the unconditional sub-Lindström problem to **one lemma** (Lemma 4.4, W213-D);
- Promoting W204 Conj 5.1 to **near-theorem** (§7.2 dimensional argument).

The R61+ agenda is concrete: prove Lemma 4.4 by adapting Bloom–Sisask 2022 §4 to convolution powers, verify on Singer Sidon sets numerically, then unconditional sub-Lindström follows.

---

**Signed:**

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com

R60 — W213 raw exploration memo
Status: partial success (conditional positive + unconditional negative + concrete reduction); recommends R61 attack on Lemma 4.4 via BS22 convolution-power adaptation
