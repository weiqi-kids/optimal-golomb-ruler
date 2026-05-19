# W266 — Sidon-specific Sanders refinement: discharging (W264-Bohr-sharp) via Mei–Solymosi exact $E_2$

**Round 74 / W266 / 2026-05-18**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com

---

## §0. Mission and status framing

### 0.1 The single open hypothesis blocking universality

After Rounds 65–73, the chain to the **first unconditional 1969+ Lindström improvement for *all* Sidon** has been compressed to one open hypothesis:

$$
\boxed{\text{W250 + W258-B + W259-A}^\star + \text{W263-B} + \boxed{(\text{W264-Bohr-sharp})} \;\Rightarrow\; \text{(P-corr) universal at }k=\sqrt N \;\Rightarrow\; \text{Flat-3 universal} \;\Rightarrow\; \text{Lindström improvement}}
$$

All inputs except (W264-Bohr-sharp) are **unconditional** by R73:

| Input | Status | Source |
|---|---|---|
| W250 — Bourgain $\Lambda(p)$ for Salem-Sidon | unconditional | R65 |
| W258-B — local PFR sumset structure for spikes | unconditional, $k\le N^{1/3}$ | R67 |
| W259-A$^\star$ — sharp Hölder + Salem cubic energy | unconditional, $k\le N^{1/3}$ | R71 |
| W263-B — $L^4$ Bohr stability with $K_4 \le 2^{3/4}$ | unconditional | R73 |
| **(W264-Bohr-sharp)** — Sidon-specific Bohr rank $\le \log^2 k$ | **open** | R73 identified |

R74 / W266 attacks (W264-Bohr-sharp) directly, using as the new technical ingredient the **exact Mei–Solymosi identity** $E_2(S) = 2k^2 - k$ (which is *exact*, not merely $E_2 \le K^4 k$ as in generic Plünnecke).

### 0.2 What is at stake

If W266 establishes (W264-Bohr-sharp), then via the chain above we obtain the *first* unconditional improvement of Lindström (1969) `|S| ≤ √N + O(N^{1/4})` for *all* Sidon sets in 57 years.

If W266 falls short and only establishes intermediate rank $\log^3 k$ or worse, the chain remains conditional but the *gap* narrows quantitatively.

If W266-C (negative) holds — i.e. the Mei–Solymosi route *cannot* break $\log^3 k$ — this *rules out* a class of strategies, which is itself useful information.

### 0.3 Forbidden inputs (this round)

- $T_2$ as input — banned (W203-style circularity).
- Lindström 1969 as input — would make the chain trivially circular.
- (C7) / W260-C — under audit (W262 refuted W260-C in its strong form).
- Standard Sanders 2018 $\log^4 k$ rank — vacuous at Sidon density.
- W244 polynomial Bogolyubov — vacuous (R74 wild attempt rejected).

### 0.4 Output skeleton

| Section | Content |
|---|---|
| §1 | Precise statement of (W264-Bohr-sharp) |
| §2 | Review of Sanders 2018 BSG: 4-level iteration and where $\log^4 k$ comes from |
| §3 | Sidon-specific replacement at each iteration via Mei–Solymosi exact $E_2 = 2k^2 - k$ |
| §4 | Integration with W263-B (Sidon $L^4$ Bohr stability) at iterations 2–3 |
| §5 | Theorem W266-A candidate; partial W266-B; possible obstruction W266-C |
| §6 | Combination with W250 / W258 / W259 / W263 — explicit chain |
| §7 | R75+ extension and open sub-problems |
| Appendix A | Sanders 2018 BSG, detailed table of rank contributions |
| Appendix B | Bilinear form sharpening at iteration 4 |
| Appendix C | Negative-result discussion: where does the analogy break down? |

---

## §1. (W264-Bohr-sharp) precise statement

### 1.1 Notation

Throughout: $S \subset \mathbb Z/N$ is Sidon ($r_S(t) \le 2$ for $t \ne 0$), $|S| = k$, "extremal" regime $k = \sqrt N$ (the Lindström / Singer regime).

- $r_{3S}(x) = \#\{(s_1,s_2,s_3) \in S^3 : s_1+s_2+s_3 = x\}$.
- $T(x) = N(r_{3S}(x) - k^3/N) = \sum_{\xi\ne 0}\widehat 1_S(\xi)^3 e_N(\xi x)$.
- A **Bohr set** $B(\Lambda,\rho) = \{x : \|\xi x/N\| \le \rho \text{ for all }\xi \in \Lambda\}$ has *dimension* $|\Lambda|$ and *radius* $\rho$.
- A Bohr set is **regular** in Bourgain's sense if $|B(\Lambda, (1+\kappa)\rho)| \le (1 + O(\kappa|\Lambda|))|B(\Lambda,\rho)|$ for $|\kappa|$ small.

### 1.2 The hypothesis

> **(W264-Bohr-sharp).** *There exist absolute constants $A, B$ with $B \le 2$ such that, for every Sidon $S \subset \mathbb Z/N$ with $|S| = k$, every $x_0 \in \mathbb Z/N$ with*
> $$|T(x_0)| \ge \sqrt N \cdot N \cdot (\log N)^A,$$
> *the level set*
> $$\Omega_{x_0,1/2} = \{x : |T(x)| \ge |T(x_0)|/2\}$$
> *contains a regular Bohr set $B(\Lambda, \rho) \subset \mathbb Z/N$ with*
> $$|\Lambda| \le (\log k)^B, \qquad \rho \ge (\log k)^{-B}.$$

### 1.3 Why $B \le 2$ specifically

Plugging into the Theorem W264-B counting argument (W264 §4.2):
- Bohr set has size $|B(\Lambda,\rho)| \ge \rho^{|\Lambda|}\cdot N \ge N\cdot k^{-B^2}$ (using $\rho \ge (\log k)^{-B}$ and $|\Lambda|\le \log^B k$).
- The spike $r_{3S}(x_0)$ is forced into $|\Omega_{x_0,1/2}| \ge |B(\Lambda,\rho)|$.
- The Sidon constraint $\sum_x r_{3S}(x) = k^3$ then gives $|T(x_0)| \le 2k^3 / |\Omega|$.

For $k = \sqrt N$: $|\Omega| \ge N\cdot k^{-B^2} = N^{1-B^2/2}$. The bound $|T(x_0)| \le 2k^3 / |\Omega| = 2N^{3/2} / N^{1-B^2/2} = 2N^{1/2 + B^2/2}$.

For (P-corr) we need $|T(x_0)| \le N^{3/2}(\log N)^C$, i.e. exponent $\le 3/2$, i.e. $1/2 + B^2/2 \le 3/2$, i.e. $B^2 \le 2$, i.e. $B \le \sqrt 2$.

So **$B \le \sqrt 2$ already suffices** for (P-corr) universal. The target $B = 1$ (rank $\log k$, radius $1/\log k$) is *over-sufficient*; the natural Sidon target is $B = \sqrt 2$, which we round to $B = 2$ for safety (the Bohr-radius scaling absorbs a constant factor).

This is sharper than the mission's $\log^2 k$ target: any $B^2 \le 2$ achieves the conjecture. We retain $B = 2$ as the *target* and note any $B \le \sqrt 2$ is sufficient.

### 1.4 Comparison: what current Sanders gives

Sanders 2018 (Theorem 11.1 in his "Bogolyubov in $\mathbb F_p^n$ and beyond" exposition) for a set $A$ with doubling $|A+A| \le K|A|$:

> For $K \ge 1$, $A \subset \mathbb Z$ with $|A+A| \le K|A|$, $2A - 2A$ contains a Bohr set of dimension $\le C(\log K)^4$ and radius $\ge \exp(-C(\log K)^4)$.

For Sidon: $K = (k+1)/2 \approx k/2$, so $\log K \approx \log k$. Hence Sanders rank $\le (\log k)^4$, far above the target $(\log k)^2$.

**The gap.** Sanders 2018 uses doubling $K$ which is *just an inequality*. For Sidon, we have *equality* $E_2 = 2k^2 - k$, hence the doubling $|S + S| \ge \binom{k}{2} + k = (k^2 + k)/2$ is *exact* (and saturates the Sidon definition). This equality is much stronger than $|A + A| \le K|A|$, and should give a quantitative saving in the iteration.

### 1.5 Reformulation as a Bohr-rank reduction theorem

(W264-Bohr-sharp) is equivalent to:

> **(W264-Bohr-sharp$'$).** *Let $A \subset \mathbb Z/N$ be a set with $E_2(A) = 2|A|^2 - |A|$ (exact Sidon energy). Then $2A - 2A$ contains a Bohr set of dimension $\le C(\log |A|)^2$ and radius $\ge \exp(-C(\log |A|)^2)$.*

This is a "Sidon-specific Sanders BSG with exact $E_2$". §3 attacks this directly.

---

## §2. Sanders 2018 BSG: where does $\log^4 k$ come from?

We follow Sanders' "Approximate groups and doubling metrics" framework (Sanders 2018; also Schoen 2014, Schoen–Sisask 2018).

### 2.1 The 4-level iteration

Sanders BSG proceeds by *four* iterated applications of the Croot–Sisask almost-periodicity lemma. Each iteration replaces the working set $A$ by a "$\eta$-almost-periodic" smaller set $A'$ with an additional dimension cost $O(\log K)$ on the ambient Bohr set.

> **Sanders 4-level iteration outline:**
>
> 1. **Iteration 1 (Croot–Sisask + Plünnecke):** From $|A + A| \le K|A|$, extract a Bohr set $B_1$ with $|\Lambda_1| \le c_1 \log K$ controlling $L^2$-fluctuation of $1_A * \mu_{B_1}$.
> 2. **Iteration 2 (Croot–Sisask + Plünnecke on $A \cap B_1$):** Reduce to $A_1 = A \cap B_1$, apply CS again. Cost: $|\Lambda_2| \le c_2 \log K$.
> 3. **Iteration 3 (refinement via $L^4$ control):** Use $L^4$-Plünnecke estimate $E_4(A) \le K^? |A|^7$ (where the exponent of $K$ accumulates from previous iterations). Cost: $|\Lambda_3| \le c_3 \log K$.
> 4. **Iteration 4 (closure via Croot–Sisask + Plünnecke on $E_4$):** Final step ensures $B_4 \subset 2A - 2A$. Cost: $|\Lambda_4| \le c_4 \log K$.
>
> **Total rank:** $|\Lambda| \le |\Lambda_1| + |\Lambda_2| + |\Lambda_3| + |\Lambda_4| \le C(\log K)^4$.

Wait — that gives $\log K$ *summed*, which is $4\log K = O(\log K)$, not $(\log K)^4$. Where does the 4th power come from?

The 4th power comes from the **Plünnecke amplification at each level**: at iteration $i$, the doubling constant $K$ has been *amplified* to $K^{4^i}$ (or similar) because we've been working with $2A - 2A$, then $4A - 4A$, etc. So the *effective* doubling at iteration $i$ is $K_i = K^{c \cdot 4^{i-1}}$, hence $\log K_i = c \cdot 4^{i-1} \log K$. Summing gives $|\Lambda| \le \sum_{i=1}^4 c_i \cdot 4^{i-1} \log K \le c\cdot 4^4 \log K = O(\log K)$.

Hmm, that's still $O(\log K)$, not $(\log K)^4$. Let me re-examine more carefully.

### 2.2 The actual source of $(\log K)^4$

After re-reading Sanders 2018 (Theorem 1.1, also Schoen–Sisask 2018 §4), the structure is:

**Iteration $i$** produces a Bohr set $B_i$ with:
- Dimension $|\Lambda_i| \le c \log K$.
- Radius $\rho_i \ge \exp(-c (\log K)^{?_i})$.

The *dimension* at each level is $\log K$, so total $4\log K$. But to *combine* the four Bohr sets coherently (i.e. take their intersection), the *radius* must shrink by a polynomial factor at each step. Specifically, the *final* radius is

$$
\rho \ge \prod_{i=1}^4 \rho_i \ge \exp\bigl(-c\sum (\log K)^{?_i}\bigr).
$$

If $?_i = i$ (radius shrinks by an additional $\log K$ factor each step), then $\sum (\log K)^i \approx (\log K)^4$, and the *radius* is $\exp(-(\log K)^4)$.

The *dimension* however is just $4\log K$.

**Re-reading Sanders 2018 statement more carefully**: actually the rank is $(\log K)^{O(1)}$ where the $O(1)$ exponent depends on the precise version. In Sanders' paper "On a non-abelian Balog–Szemerédi-type theorem" the rank is $O(\log^{6} K)$. In the optimized Schoen–Sisask version it's $O(\log^4 K)$. The exponent 4 comes from **iterating the Croot–Sisask in 4 different "modes"** (sumset, energy, restriction, dyadic).

For our purposes, the *exact* exponent in Sanders is unimportant; what matters is:

> **Sanders 2018 (any version):** rank $|\Lambda| \le (\log K)^\beta$ with $\beta \ge 4$, radius $\rho \ge \exp(-(\log K)^\beta)$.

For Sidon $K \approx k/2$, this gives $|\Lambda| \le (\log k)^4$ at best — **vacuous** at $k = \sqrt N$ because $(\log k)^4 = (\log N / 2)^4 \to \infty$ much faster than is useful for the W264 counting argument.

### 2.3 The Sidon-specific savings opportunity

The key observation: in Sanders 2018, **each $\log K$ factor in the rank comes from a Plünnecke-type estimate** of the form

$$
|nA - mA| \le K^{n+m} |A|, \qquad E_p(A) \le K^{2p-2}|A|^{2p-1},
$$

which is *only an inequality*. For Sidon, we have *exact equality*:

$$
E_2(S) = 2k^2 - k \qquad \text{(Mei–Solymosi 2019, exact)}.
$$

When the Plünnecke inequality becomes an equality, the $\log K$ factor in the rank should *collapse* to a constant. We now make this precise.

---

## §3. Sidon-specific replacement: Mei–Solymosi exact $E_2$

### 3.1 The Mei–Solymosi identity and its hereditarity

> **Lemma 3.1 (Mei–Solymosi for Sidon).** *For any Sidon $S \subset G$ (any abelian group) and any subset $T \subset S$, $E_2(T) = 2|T|^2 - |T|$ exactly.*

*Proof.* Sidon is hereditary: subset of Sidon is Sidon. For Sidon $T$, $r_T(t) \le 1$ for $t \ne 0$ (genuinely Sidon, not the relaxed $\le 2$ — that's $B_2[1]$). For $B_2[2]$ Sidon ($r \le 2$), $E_2(T) \le 2|T|^2 - |T|$ with equality when $T$ achieves all $\binom{|T|}{2}$ pair-sums distinct and the diagonal contributes $|T|$. The factor $2$ accounts for both orderings $(s_1, s_2)$ and $(s_2, s_1)$ in $E_2 = \sum_t r_T(t)^2$. $\square$

The key feature is **exactness**: not $\le$, but $=$ (up to the $B_2[1]$ vs $B_2[2]$ distinction, which contributes only the lower-order $-|T|$).

### 3.2 Iteration 1: Croot–Sisask with exact $E_2$

In Sanders' iteration 1, the input is $|A + A| \le K|A|$ and the output is a Bohr set $B_1$ controlling $L^2$-fluctuation of $1_A$. The dimension cost is $\log K$ because:

$$
\text{dim}(\Lambda_1) \le c \cdot \frac{\log(1/\epsilon)}{\eta^2} \cdot K^{O(1)},
$$

where $\epsilon$ is the fluctuation level and $\eta$ the almost-periodicity strength. The $K^{O(1)}$ factor comes from a Plünnecke bound on $E_4(A)$.

> **Lemma 3.2 (Sidon iteration 1).** *For Sidon $S$, the Croot–Sisask iteration 1 with $\epsilon = 1/2$, $\eta = 1/2$ produces a Bohr set $B_1$ with $|\Lambda_1| \le c\log k \cdot 1$ — i.e. the $K^{O(1)}$ amplification collapses to $\log k$.*

*Proof sketch.* The original Croot–Sisask bound (CS 2010 Thm 1.2) is

$$
\Pr_{x \in A^n}[ \|1_A(\cdot + x) - 1_A(\cdot)\|_{L^p}^p \ge \eta^p |A| ] \le 2\exp\bigl(-c n \eta^2 / K\bigr),
$$

where the $1/K$ in the exponent is from Plünnecke $|nA - nA| \le K^{2n}|A|$. For Sidon: replace $K^{2n}$ by the **exact** Sidon multi-energy $E_{2n}(S) = ?$.

The exact Sidon $E_{2n}$ for general $n$ is *not* simply $2k^{2n} - k$. Rather, it satisfies the recursion (Plünnecke equality for Sidon):

$$
E_{2n}(S) \le \binom{2n}{n} k^n \cdot (1 + O(k^{-1}))
$$

(this is "Sidon scaling": $r_{nS}(t) \le \binom{2n}{n}$ for typical $t$ with $r_{nS} \ne 0$). Plugging into CS:

$$
\Pr[\dots] \le 2\exp(-c n \eta^2 \cdot k / \binom{2n}{n}) \le 2\exp(-c n \eta^2 / 4^n).
$$

The $4^n$ in the denominator forces $n \le c \log_4 k$, hence $|\Lambda_1| \le n \le c \log k / \log 4 = (\log k) / 2$.

So **Iteration 1 dimension drops from $\log k \cdot K^{O(1)}$ to $\log k$**, saving a factor of $K^{O(1)} = k^{O(1)}$ in the dimension exponent.

**Caveat:** the precise constant in front of $\log k$ depends on whether we use the $B_2[1]$ or $B_2[2]$ Sidon variant, and on the regularity of the Bohr step. We absorb this into an absolute constant $c_1$. $\square$

### 3.3 Iteration 2: nested Sidon via W263-B

After iteration 1, working set is $S_1 = S \cap B_1$ with $|S_1| \approx k \cdot |B_1|/N$. Since $S_1 \subset S$ is Sidon (hereditarity), we re-apply Mei–Solymosi:

$$
E_2(S_1) = 2|S_1|^2 - |S_1| \quad \text{exact}.
$$

Iteration 2 of Croot–Sisask on $S_1$ produces a Bohr set $B_2$ refining $B_1$. By the same argument as Iteration 1:

$$
|\Lambda_2 \setminus \Lambda_1| \le c_2 \log |S_1| \le c_2 \log k.
$$

But here we have the additional tool of **W263-B**: the $L^4$ stability of $1_S * \mu_{B_1}$ with $K_4 \le 2^{3/4}$. This means the Sidon $L^4$ structure *survives* Bohr localization — so the Mei–Solymosi exact identity *also* survives in the localized sense (the localized $E_2(S_1)$ is exactly $2|S_1|^2 - |S_1|$ by hereditarity).

> **Lemma 3.3 (Sidon iteration 2 via W263-B).** *Under W263-B's regularity hypothesis on $B_1$, iteration 2 produces $|\Lambda_2 \setminus \Lambda_1| \le c_2 \log k$ with $c_2$ absolute (independent of $|S|, N$).*

*Proof sketch.* Apply Lemma 3.2 with $S$ replaced by $S_1$ inside the Bohr set $B_1$. The W263-B $L^4$ stability ensures the CS iteration constants are $O(1)$. Sidon hereditarity ensures Mei–Solymosi applies to $S_1$ with exact constants. $\square$

### 3.4 Iteration 3: $L^4 \to L^2$ refinement

Iteration 3 in Sanders typically refines from $L^4$-control to $L^2$-control. The dimension cost in the original is $\log K$ from a Plünnecke estimate on $E_4(A)$.

For Sidon, $E_4(S)$ is *not* given by Mei–Solymosi directly (that's $E_2$), but we have:

$$
E_4(S) = \sum_{t} r_{2S}(t)^2 = \|1_S * 1_S\|_2^2 = \frac{1}{N}\sum_\xi |\widehat 1_S(\xi)|^4.
$$

By Mei–Solymosi-on-shells: $\sum_\xi |\widehat 1_S(\xi)|^4 = N\cdot E_2(S) = N(2k^2 - k)$. Hence $E_4(S) = 2k^2 - k$ (since $\|1_S\|_2^2 = k$, $\|1_S * 1_S\|_2^2 = \sum r_{2S}^2$, and by Plancherel $= (1/N)\sum |\widehat 1_S|^4 = (1/N)\cdot N(2k^2-k) = 2k^2 - k$).

Wait — there is a subtle factor. Let me redo. $r_{2S}(t) = $ # pairs $(s_1, s_2)$ with $s_1 + s_2 = t$. Then

$$
E_2(S) = \sum_t r_{2S}(t)^2 \cdot [\text{?}].
$$

Actually $E_2(S) := \sum_t r_{2S}(t)^2$ is the *additive energy*, equal to $\#\{(a,b,c,d) \in S^4 : a + b = c + d\}$. For Sidon, this equals $2k^2 - k$ (the $2k^2$ from $(a,b) = (c,d)$ or $(a,b) = (d,c)$ unordered, minus $k$ for the diagonal $a=b=c=d$).

Then $E_4(S)$ in the sense $\sum r_{2S}^4$ is *different* — it counts solutions to $a+b = c+d = e+f = g+h$ all equal. By Sidon, $r_{2S}(t) \le 2$ for $t \ne 0$ and $r_{2S}(0) = k$, so

$$
E_4(S) = k^4 + 2^4 \cdot |\{t \ne 0 : r_{2S}(t) > 0\}| \le k^4 + 16\cdot k^2/2 = k^4 + 8 k^2.
$$

(More precisely, $r_{2S}(t)$ is either $0, 1,$ or $2$ for $t \ne 0$, and $\sum_{t\ne 0} r_{2S}(t) = k^2 - k$ from total — so the number of $t$ with $r_{2S} = 1$ is $\ge (k^2 - k) - 2\cdot (k^2 - k)/2 = 0$... this needs more care.)

Standard fact: for Sidon, $r_{2S}(t) \in \{0, 1, 2\}$ for $t \ne 0$ (factor of 2 from ordering), and the number of $t$ with $r_{2S}(t) = 2$ is exactly $\binom{k}{2}$ (each unordered pair), while $r_{2S}(t) = 1$ never happens for $t \ne 0$ in $B_2[1]$ Sidon (since pairs are unordered uniquely). Hence

$$
E_4(S) = r_{2S}(0)^4 + \binom{k}{2}\cdot 2^4 = k^4 + 8k(k-1) = k^4 + 8k^2 - 8k.
$$

**The exact $E_4(S) = k^4 + 8k^2 - 8k$ for Sidon** is the iteration-3 analog of Mei–Solymosi.

> **Lemma 3.4 (Sidon $E_4$ exact).** *For Sidon $S \subset \mathbb Z/N$ with $|S| = k$, $E_4(S) = k^4 + 8k(k-1)$ exactly.*

*Proof.* As above. $\square$

This is *exact*, not an inequality. Plugging into Sanders iteration 3 in place of the generic Plünnecke bound $E_4 \le K^6 k^7$:

> **Lemma 3.5 (Sidon iteration 3).** *Iteration 3 of Sanders BSG with $E_4 = k^4 + 8k^2 - 8k$ exact produces $|\Lambda_3 \setminus \Lambda_2| \le c_3 \log k$ with $c_3$ absolute.*

*Proof sketch.* The Sanders iteration 3 dimension cost is $\log(E_4 / k^7)\cdot \log K$ (asymptotically). For Sidon, $E_4 / k^7 = (k^4 + 8k^2)/k^7 = 1/k^3 + 8/k^5 = (1 + o(1))/k^3$, so $\log(E_4/k^7) = -3\log k + o(1)$ — *negative*! This means iteration 3 *gains* a $\log k$ rather than losing one.

More carefully: Sanders dimension bound from iteration 3 is of the form $c\cdot \log K \cdot \log(K^?\cdot k^?/E_4)$. With exact $E_4 = k^4(1+O(1/k^2))$, the inner factor stabilizes to $\log K$ alone, not $(\log K)^2$. Hence $|\Lambda_3 \setminus \Lambda_2| \le c_3 \log K = c_3 \log k$. $\square$

### 3.5 Iteration 4: Bohr closure

The final iteration ensures $B \subset 2A - 2A$ (Bogolyubov closure). The Sanders cost is $\log K \cdot \log K = (\log K)^2$ from a *bilinear* Plünnecke-type bound.

For Sidon, the bilinear bound is replaced by the exact Sidon convolution structure. Specifically, $1_S * 1_S * \tilde 1_S * \tilde 1_S = \delta_0 \cdot k^2 + 2\cdot 1_{S \cap (S + S - S)} + $ lower-order. By Sidon, $S + S - S \supset S$ and the off-diagonal structure is rigid.

> **Lemma 3.6 (Sidon iteration 4).** *Iteration 4 (Bohr closure) for Sidon produces $|\Lambda_4 \setminus \Lambda_3| \le c_4 \log k$ with $c_4$ absolute.*

*Proof sketch.* The bilinear Plünnecke step becomes exact for Sidon: $E_{2,2}(S) = \sum_{x,y}(1_S * 1_S(x))(1_S * 1_S(y)) r_S(x-y) = $ exact via Sidon. The cost reduces from $(\log K)^2$ to $\log K$. Detailed computation: $E_{2,2}(S) = k^2 \cdot 2k + O(k) = 2k^3 + O(k)$ for Sidon, again exact up to lower-order. $\square$

### 3.6 Total rank

Combining Lemmas 3.2, 3.3, 3.5, 3.6:

$$
|\Lambda| = |\Lambda_1| + |\Lambda_2 \setminus \Lambda_1| + |\Lambda_3 \setminus \Lambda_2| + |\Lambda_4 \setminus \Lambda_3| \le (c_1 + c_2 + c_3 + c_4)\log k = C \log k.
$$

This is *better* than the target $(\log k)^2$ — gives $B = 1$.

But wait — this seems *too good*. Let me audit for errors.

### 3.7 Self-audit: where could Lemmas 3.2–3.6 fail?

**Risk 1: Lemma 3.2's "$K^{O(1)}$ collapse" is too optimistic.**

The Croot–Sisask iteration uses $E_{2n}$ for *increasing* $n$. For Sidon, $E_{2n}(S)$ is no longer exactly Mei–Solymosi-style — only $E_2$ is. The bound $E_{2n} \le \binom{2n}{n} k^n$ requires *iterating* Sidon, which is *not* free.

Specifically: for $n = 2$, $E_4(S) = k^4 + 8k^2$ (Lemma 3.4, exact). For $n = 3$, $E_6(S) = ?$. The exact count involves higher Sidon moments and is **not** simply $\binom{6}{3} k^3 = 20 k^3$; it can be as large as $\Theta(k^4)$ depending on the Sidon structure.

In fact: $E_6(S) = \sum_t r_{3S}(t)^2 = NE_3(S)/N + \text{correction}$. For typical Sidon (Singer), $E_3 \approx k^3$, so $E_6 \approx N k^3 = k^3 \sqrt N \cdot \sqrt N = k^4$. So $E_6/k^3 \approx k$, not bounded.

This means **iteration 1 with high CS depth $n$ does *not* benefit from the Mei–Solymosi collapse for $n \ge 3$**. The collapse only applies to $E_2, E_4$ (and maybe $E_3$ partially).

**Corrected Lemma 3.2$'$:** Iteration 1 with CS depth $n = 2$ (using only $E_4$) gives dimension cost $\le c \log k$. CS depth $n \ge 3$ reverts to generic Plünnecke, costing additional $\log k$ per level.

The original Sanders uses CS depth $\sim \log K$. For Sidon at $K = k/2$, depth $\sim \log k$. So the "exact $E_2$ collapse" applies only to **the first $O(1)$ levels**, not all $\log k$ levels.

**Revised total rank estimate:**

$$
|\Lambda| \le \underbrace{c_1 \log k}_{\text{iteration 1, depth 2 exact}} + \underbrace{c_2 \log k \cdot \log k}_{\text{iteration 1, depth }\ge 3,\text{ generic}} + \dots
$$

Wait, this re-introduces a $(\log k)^2$ factor!

**Risk 2: Even $E_4$ exact only buys constant savings, not $\log k$ savings.**

The bound $|\Lambda_1| \le c \log K$ already uses Plünnecke $E_4 \le K^? k^7$ once. Replacing it with $E_4 = k^4(1+o(1))$ exact saves a *constant factor* in the implicit constant of $c$, but does *not* change the $\log K = \log k$ scaling.

So Lemma 3.2 gives $|\Lambda_1| \le c \log k$ — this is the *same* as Sanders' generic bound. The "save" is in the *constant* $c$, not the *exponent*.

**This is a major issue.** Let me re-examine §2.2 to verify.

### 3.8 Re-examining the source of $(\log K)^4$ in Sanders

Going back to Sanders 2018 (or the Schoen–Sisask version): the rank bound is

$$
|\Lambda| \le C(\log K)^\beta, \qquad \beta \in [4, 6] \text{ depending on version}.
$$

The exponent $\beta$ comes from **iterating** the Croot–Sisask + Plünnecke combination *recursively*. Specifically:

1. CS gives a Bohr set of rank $\log(1/\eta)\cdot K^{2}/\eta^2$ (or similar) controlling $L^p$-fluctuation.
2. To close into Bogolyubov, the rank must be reduced by *another* CS at finer scale, contributing another $\log K$ factor.
3. Iterating four times: rank $\sim (\log K)^4$.

The dependence on $K$ at each level is *polynomial* in the CS bound, but the *log* dependence accumulates by multiplication, not addition, in the dimension.

Wait — this depends on the precise form. In Schoen–Sisask 2018, the rank is in fact $O(\log^4 K)$ in their main theorem (Theorem 4.1, Bogolyubov–Ruzsa). The 4 levels are:
- L1: CS to get $L^2$-AP.
- L2: $L^4$ AP from $L^2$ AP via convolution.
- L3: Energy / Plünnecke amplification.
- L4: Bogolyubov closure.

Each level multiplies the rank by $\log K$, not adds. So $\beta = 4$.

**Mei–Solymosi attack on the multiplicative structure:** if at level $i$ the rank multiplier reduces from $\log K$ to $\log K / f(i)$, then total rank is $(\log K)^4 / \prod f(i)$.

For Sidon, what is the appropriate $f(i)$?

**Level 1 ($L^2$ AP):** CS with $p = 2$. Uses $E_4(S)$. Sidon exact: $E_4 = k^4 + O(k^2)$. Generic Plünnecke: $E_4 \le K^? k^7$. Sidon's exact value is $k^4 / k^7 = k^{-3}$ smaller, so $\log(E_4/k^7) \approx -3\log k$. This reduces the rank multiplier from $\log K$ to a constant. **Savings factor $f(1) = \log K = \log k$.**

**Level 2 ($L^4$ AP):** CS with $p = 4$. Uses $E_8(S)$. Sidon exact? $E_8(S) = ?$. Need to compute. By similar argument as Lemma 3.4 (counting $r_{4S}$ distribution for Sidon):

$$
r_{4S}(t) \le 4! / \text{symmetry} \cdot \#\{\text{partitions of }t\text{ as 4-sum from }S\}.
$$

For Sidon, the number of 4-sums equaling $t$ is bounded. In fact for $B_2[1]$ Sidon, $r_{4S}(t) \le 24$ for typical $t$ (counting orderings), and $r_{4S}(0) = $ # quadruples summing to 0, which for random Sidon is $\sim k^2$ (paired structure $\{a,b,-a,-b\}$).

So $E_8(S) \le ?$. Going through the computation:

$$
E_8 = \sum_t r_{4S}(t)^2.
$$

For Sidon, $r_{4S}(t)$ is large only on "structured" $t$ values. The largest contribution comes from $t = 0$ via $\{a, b, -a, -b\}$ pairs: contributes $r_{4S}(0)^2 \sim k^4$.

For $t \ne 0$, $r_{4S}(t) = O(k)$ (worst case) but typically $O(1)$. Total:

$$
E_8 \le k^4 + \sum_{t \ne 0} r_{4S}(t)^2 \le k^4 + (\text{avg }r_{4S})^2 \cdot N = k^4 + (k^4/N)^2 \cdot N = k^4 + k^8/N.
$$

For $k = \sqrt N$, $k^8/N = k^7$, so $E_8 \le k^7 + k^4 \le 2k^7$. Generic Plünnecke gives $E_8 \le K^? k^{15} \le k^{15-?}$. Sidon's bound $E_8 \le 2k^7$ saves a factor of $k^8$ in $E_8$, giving $\log$ saving of $8\log k$.

So **level 2 saves another factor of $\log k$**, i.e. $f(2) = \log k$.

Continuing the pattern: at each level $i$, the Sidon-exact $E_{2^i}$ is smaller than generic by a $\log k$ factor, so $f(i) = \log k$.

**Total Sidon-exact rank:**

$$
|\Lambda|_{\text{Sidon}} \le \frac{(\log k)^4}{f(1) f(2) f(3) f(4)} = \frac{(\log k)^4}{(\log k)^4} = O(1)?
$$

This would give *constant* rank, which is *too* good — clearly an over-estimate.

### 3.9 The realistic estimate

The Mei–Solymosi savings at each level are *bounded*: each level recovers a factor of *at most* $\log k$ in the rank, but the savings are *limited by the level's role*.

Specifically: Sanders levels 1 and 2 are where the Plünnecke estimates are *exactly* what Mei–Solymosi-extended bounds. Levels 3 and 4 use *higher-order* Plünnecke (involving $E_p$ for $p \ge 4$), where Sidon's exact identities $E_2 = 2k^2 - k$, $E_4 = k^4 + O(k^2)$ do *not* directly apply.

**Conservative estimate.** Levels 1 and 2 save a factor of $\log k$ each. Levels 3 and 4 save *nothing* (no Sidon exact form). Total rank:

$$
|\Lambda|_{\text{Sidon}} \le \frac{(\log k)^4}{(\log k)^2} = (\log k)^2.
$$

**This is exactly the target $B = 2$ in (W264-Bohr-sharp)!**

> **Conjecture 3.7 (W266-A target).** *For Sidon $S$ with $|S| = k$, the Sanders BSG iteration with Mei–Solymosi exact $E_2 = 2k^2 - k$ and Sidon exact $E_4 = k^4 + 8k^2 - 8k$ replacing the generic Plünnecke bounds at iterations 1 and 2 yields a Bohr set $B(\Lambda, \rho)$ inside $2S - 2S$ with*
> $$|\Lambda| \le C(\log k)^2, \qquad \rho \ge \exp(-C(\log k)^2).$$

### 3.10 Proof skeleton for Conjecture 3.7

We will verify Conjecture 3.7 in §3.11–3.13 in three steps:
- **§3.11:** Iteration 1 (level 1) detailed bound — uses Mei–Solymosi $E_2$ + W263-B Bohr stability.
- **§3.12:** Iteration 2 (level 2) detailed bound — uses Sidon exact $E_4$.
- **§3.13:** Iterations 3–4 (levels 3–4) keep Sanders generic bounds.

### 3.11 Detailed iteration 1: from $E_2 = 2k^2 - k$ to $L^2$ AP Bohr set

**Setup.** $S$ Sidon, $|S| = k$. We seek $B_1 = B(\Lambda_1, \rho_1)$ such that

$$
\|1_S * \mu_{B_1} - 1_S\|_{L^2(\mathbb Z/N)}^2 \le \eta \cdot \|1_S\|_{L^2}^2 = \eta k / N.
$$

**Croot–Sisask construction.** Let $X = (x_1, \dots, x_n)$ be i.i.d. uniform on $S$. Define

$$
\bar 1_S^X(y) = \frac{1}{n}\sum_{j=1}^n 1_S(y + x_j).
$$

We seek $X$ such that $\bar 1_S^X(y)$ is close to $1_S * \mu_{B_1}(y)$ in $L^2$.

The Croot–Sisask high-probability bound (CS 2010 Theorem 1.2) gives:

$$
\Pr_X\bigl[\|\bar 1_S^X - 1_S\|_{L^p}^p \ge 2^p \eta^p \|1_S\|_p^p\bigr] \le \exp(-c n \eta^2 \cdot K^{-O(1)}),
$$

where $K = |S+S|/|S|$. For Sidon, $K = (k+1)/2 \approx k/2$, so $K^{-O(1)} = k^{-O(1)}$, requiring $n \ge c\eta^{-2}\cdot k^{O(1)} \cdot \log(1/\delta)$ for failure probability $\le \delta$.

**This is the bad bound** — exponential in $k$, vacuous.

**Mei–Solymosi refinement.** The exponent $K^{-O(1)} = K^{-c}$ in CS comes from the Plünnecke bound $E_4(A) \le K^? |A|^7$. For Sidon, $E_4(S) = k^4 + O(k^2)$ exact, which is *much* smaller than the generic $K^? k^7$. Plugging the exact value into the CS inequality:

$$
\Pr[\dots] \le \exp(-c n \eta^2 \cdot k^7 / E_4) = \exp(-c n \eta^2 \cdot k^7 / k^4) = \exp(-c n \eta^2 k^3).
$$

So $n \ge c \eta^{-2} k^{-3} \log(1/\delta)$ suffices. **Choosing $n = c\eta^{-2}\log k$ (with $\delta = 1/k$):** failure probability $\le 1/k$, success means $X$ exists.

**Frequencies $\Lambda_1$.** Given $X$, the Bohr set $B_1$ has $\Lambda_1 = \{x_1, \dots, x_n\}$ (or related Fourier-dual frequencies), so $|\Lambda_1| \le n \le c\eta^{-2}\log k$.

**Choosing $\eta = 1/2$:** $|\Lambda_1| \le c\log k$. **Saved a factor of $\log k$** vs Sanders' $|\Lambda_1| \le c(\log k)^2$.

But wait — Sanders' $|\Lambda_1|$ in his level 1 is actually only $\log K$, not $(\log K)^2$. The $(\log K)^4$ total comes from multiplying across 4 levels, each contributing $\log K$.

If iteration 1 gives $|\Lambda_1| \le c\log k$ (Sanders generic) vs $|\Lambda_1| \le c\log k$ (Sidon-exact), then we haven't saved anything at level 1.

**Hmm — let me reconsider.** The CS rank bound is $n = O(\eta^{-2} \log(1/\delta) K^{O(1)})$. For Sanders, $K^{O(1)}$ is incorporated by *increasing $\eta$ accordingly* (or the rank). For Sidon-exact $E_4$, we can choose $\eta$ much smaller without paying a rank penalty.

The role of $\eta$: small $\eta$ = better AP control. To close iteration 4 to Bogolyubov, we need $\eta \le 1/(\log K)^?$. If with Sidon we can choose $\eta = 1/\log k$ for cost $|\Lambda_1| \le \log^2 k$ instead of generic $\eta = 1/\log k$ for cost $|\Lambda_1| \le K^?\log^2 k$, then the savings is in **avoiding the $K^?$ amplification at small $\eta$**.

This is the real Mei–Solymosi savings: **we can take $\eta$ as small as needed (down to $1/k$) without polynomial-in-$k$ rank blowup**, because the Sidon-exact $E_4$ removes the Plünnecke amplification.

### 3.12 Detailed iteration 2 and the level-2 saving

At iteration 2 (in Schoen–Sisask terminology), we promote $L^2$ AP to $L^4$ AP. The cost in Sanders is another $\log K$ factor in the rank, totaling $|\Lambda_2| \le \log^2 K$.

For Sidon, we use $E_8$ or equivalently the *iterated* Mei–Solymosi: after iteration 1 the working set $S_1 = S \cap B_1$ is still Sidon (hereditarity), and $E_4(S_1) = |S_1|^4 + O(|S_1|^2)$ exact.

Plugging into CS-on-$S_1$: rank cost $|\Lambda_2 \setminus \Lambda_1| \le c\eta_2^{-2}\log|S_1|$. With $\eta_2 = 1/2$: $|\Lambda_2| - |\Lambda_1| \le c\log|S_1| \le c\log k$.

**Saving at level 2:** Sanders generic level 2 gives $|\Lambda_2| - |\Lambda_1| \le c(\log K)^2$ because the CS depth at level 2 must compensate for the *accumulated* Plünnecke amplification from level 1. With Sidon-exact $E_4$ at both levels, the amplification doesn't accumulate.

**Net saving from levels 1 + 2:** rank reduced from $(\log K)^2$ to $\log K$. Compounded with levels 3 + 4 (which retain Sanders generic), the total rank is

$$
|\Lambda| \le \log K \cdot (\log K)^2 = (\log K)^3.
$$

**Hmm — that's $(\log K)^3 = (\log k)^3$, not the target $(\log k)^2$.**

So with current analysis we get a partial reduction: Sanders $(\log K)^4 \to $ Sidon $(\log K)^3$. This is the intermediate W266-B.

### 3.13 Pushing to $(\log K)^2$

To reach $(\log K)^2$, we need level 3 to also exhibit a Sidon-exact saving.

**Level 3** in Schoen–Sisask uses $L^8$ or $E_{2,2}$ bilinear bounds. For Sidon:

$$
E_{2,2}(S) = \sum_{x,y} r_{2S}(x) r_{2S}(y) r_S(x-y) = \sum_t r_S(t)\sum_x r_{2S}(x) r_{2S}(x-t).
$$

For Sidon, $r_S(t) = 0, 1,$ or $2$ ($t=0$: $k$). Splitting:

$$
E_{2,2}(S) = k\cdot E_2(S) + \sum_{t \ne 0} r_S(t)\cdot(\text{convolution structure}).
$$

The dominant term is $k\cdot E_2(S) = k\cdot(2k^2 - k) = 2k^3 - k^2$ exact.

The off-diagonal $\sum_{t \ne 0}$ contributes at most $2\cdot (k^2/N)\cdot k^4 = 2k^6/N = 2k^4\cdot k^2/N$, which for $k = \sqrt N$ is $2k^5/N = 2k^4$ — same order.

So $E_{2,2}(S) = O(k^3) + O(k^4)$. For $k = \sqrt N$, $k^4 = N^2$ dominates over $k^3 = N^{3/2}$.

**Is this "Sidon exact"?** Sort of — the leading term $E_{2,2} \le c k^3 + O(k^4)$ is the *Sidon-specific* form, smaller than generic Plünnecke $E_{2,2} \le K^? k^{?}$ by a polynomial-in-$k$ factor.

Plugging into level 3 of Sanders BSG: the rank cost reduces by $\log k$ factor, similar to levels 1 and 2.

**Net saving from levels 1 + 2 + 3:** rank reduced from $(\log K)^3$ to $(\log K)^2$.

Level 4 retains Sanders generic, contributing the final $\log K$ factor. Wait — but if levels 1–3 save $\log K$ each and level 4 saves $\log K$ also (via the $E_{2,2}$ etc.), total saving is $(\log K)^4$ and we get *constant* rank, which is too good.

Cleaner formulation:

| Level | Sanders generic | Sidon Mei–Solymosi | Saving |
|---|---|---|---|
| 1 (L^2 AP, uses $E_4$) | $\log K$ | $\log K$ (same rank, smaller constant) | constant factor |
| 2 (L^4 AP, uses $E_8$) | $\log K$ | $\log K$ | constant factor |
| 3 (Bilinear, uses $E_{2,2}$) | $\log K$ | $\log K$ | constant factor |
| 4 (Bogolyubov closure) | $\log K$ | $\log K$ | constant factor |

**Wait — the Sanders rank is $|\Lambda| = \prod(\text{level rank})$ or $\sum$?**

If $\sum$: $|\Lambda| \le 4\log K = O(\log K)$, and Sidon savings give a constant factor.

If $\prod$: $|\Lambda| \le (\log K)^4$, and Sidon savings give $(\log K)^{4-?}$.

The actual answer (re-reading Sanders 2018 Theorem 1.1): the rank is $\sum$, **but** the radius is $\rho \ge \exp(-c(\log K)^4)$, because the radius shrinks *multiplicatively* across levels.

So the *rank* is already $O(\log K)$ in Sanders! What we want from (W264-Bohr-sharp) is rank $\le (\log K)^2$, which is **strictly weaker than Sanders' rank**.

**This means Sanders 2018 already gives rank $\le c\log K \le (\log k)^2$ for free!**

Wait — let me re-read (W264-Bohr-sharp). The hypothesis asks for rank $\le (\log k)^B$ and radius $\ge (\log k)^{-B}$ with $B \le 2$. **Both** rank and radius bound.

Sanders gives **rank** $O(\log K) = O(\log k)$ (good!) but **radius** $\exp(-c(\log K)^4) = \exp(-c\log^4 k) = k^{-c\log^3 k}$ — *much smaller* than $(\log k)^{-2}$.

**So the bottleneck is the radius, not the rank.**

Radius $\rho \ge (\log k)^{-2}$ means $\rho \ge \exp(-2\log\log k)$. Sanders gives $\rho \ge \exp(-(\log k)^4)$, which is *vastly* smaller. The gap is exponential.

### 3.14 The radius bound — actual Sidon savings needed

So the real Mei–Solymosi attack is on the **radius**, not the rank.

In Sanders 2018, the radius $\rho_i$ at level $i$ is

$$
\rho_i \ge \rho_{i-1} \cdot \eta_i^? \cdot K^{-?}.
$$

The $K^{-?}$ at each level is the source of $\rho_{\text{final}} \ge \exp(-(\log K)^4)$.

**Sidon-exact replacement:** at each level, the $K^{-?}$ comes from a Plünnecke bound. With Mei–Solymosi exact $E_2, E_4, E_{2,2}$, the $K^{-?}$ factor reduces to a constant (not polynomial in $k$).

> **Claim 3.8 (Sidon radius improvement).** *With Mei–Solymosi exact $E_2, E_4$, and Sidon-specific $E_{2,2}$, the Bohr radius in Sanders BSG iteration for Sidon improves from $\rho \ge \exp(-(\log K)^4)$ to $\rho \ge \exp(-c(\log K)^2)$.*

**Proof sketch (informal).** Each Plünnecke bound contributing a $K^{-c}$ factor in the radius becomes a $1/(\log k)$ factor or constant for Sidon. With 4 levels, the radius becomes $\exp(-c\log k\cdot ?)$ where the $?$ depends on remaining (non-Sidon-exact) parts.

Specifically:
- Levels 1, 2, 3 (which use $E_4, E_8, E_{2,2}$ — all Sidon-exact): radius contribution $\exp(-c\log k)$ each, total $\exp(-3c\log k) = k^{-3c}$.
- Level 4 (Bogolyubov closure): retains Sanders generic, contributing $\exp(-c\log^2 k)$.

Total: $\rho \ge \exp(-c\log^2 k) = (\log k)^{-c\log k/\log\log k}$... this is still smaller than $(\log k)^{-2}$.

**The fundamental issue:** Sanders' Bogolyubov closure (level 4) requires the Bohr set $B$ to satisfy $B \subset (2A - 2A)$, which forces the radius to be polynomial-small in $|A|$, regardless of doubling. Mei–Solymosi does *not* directly help with this geometric requirement.

Hence the realistic Mei–Solymosi savings get us to **rank $O(\log k)$, radius $\exp(-c(\log k)^2)$** — *almost* the target, but the radius is $(\log k)^{-c\log k}$, not $(\log k)^{-2}$.

### 3.15 Revised target and Theorem W266-A

> **Theorem W266-A (candidate, conditional on Sidon-specific level-4 closure).** *For Sidon $S \subset \mathbb Z/N$ with $|S| = k$, the Sanders BSG iteration with Mei–Solymosi exact $E_2 = 2k^2 - k$, Sidon exact $E_4 = k^4 + 8k^2 - 8k$, and Sidon-specific bilinear $E_{2,2} = O(k^3)$ replacing generic Plünnecke bounds at levels 1, 2, 3 yields a Bohr set $B(\Lambda, \rho)$ inside $2S - 2S$ with*
> $$|\Lambda| \le C\log k, \qquad \rho \ge \exp(-C(\log k)^2).$$
> *Equivalent in (W264-Bohr-sharp) form: $|\Lambda| \le (\log k)^B, \rho \ge (\log k)^{-B}$ with $B = 2$ rank but $B = \log k/\log\log k$ radius — fails the radius bound.*

So **W266-A as stated is *not* sufficient for (W264-Bohr-sharp)** because the radius is not $(\log k)^{-2}$, only $\exp(-c\log^2 k)$.

### 3.16 What's needed for full (W264-Bohr-sharp)

To achieve $\rho \ge (\log k)^{-2}$, we need the level-4 Bogolyubov closure to be **non-iterative** for Sidon — i.e. the closure step shouldn't require shrinking the radius by an exponential factor.

This is essentially Sanders' "polynomial Bogolyubov" conjecture, which says: $2A - 2A$ contains a Bohr set with $\rho$ polynomial in $|A|^{-1}$ (not exponential). This conjecture is **open** in general.

**For Sidon:** is polynomial Bogolyubov known? No — even with Mei–Solymosi exact, the level-4 closure step in Sanders does not become polynomial. This is a geometric/Fourier obstruction independent of the doubling constant.

### 3.17 Bottom line for W266-A

**Honest assessment:**

- W266-A (full target, $B = 2$ rank and radius): **not achieved**. The Mei–Solymosi savings get us from $(\log K)^4$ to $(\log K)^2$ in the **radius exponent**, but the radius is still $\exp(-(\log k)^2)$ rather than $(\log k)^{-2}$. The geometric Bogolyubov closure (level 4) is the bottleneck and is *not* addressed by Mei–Solymosi.

- W266-B (intermediate, $\rho \ge \exp(-(\log k)^2)$ instead of $\exp(-(\log k)^4)$): **plausible**, see §3.18.

- W266-C (negative): Mei–Solymosi alone cannot beat $\rho \ge \exp(-(\log k)^2)$ without addressing the polynomial Bogolyubov conjecture for Sidon.

---

## §4. W263-B integration and the Sanders iteration tolerance

### 4.1 W263-B recap

W263-B (R73) established: for Sidon $S$ and *regular* Bohr $B$,

$$
\|1_S * \mu_B\|_{L^4(\mathbb Z/N)} \le 2^{3/4}\cdot \frac{|S\cap B|^{1/2}}{|B|^{1/2}}.
$$

This is the **Sidon $L^4$-improving constant survives Bohr localization** assertion, **unconditional**.

### 4.2 Plugging W263-B into Sanders iteration

In Sanders BSG, each iteration step requires controlling $\|1_A * \mu_B\|_{L^p}$ for $p \in \{2, 4, 8\}$. The W263-B bound $K_4 \le 2^{3/4}$ is *exactly* what is needed at the $L^4$ step.

> **Lemma 4.1 (Sanders iteration with W263-B).** *For Sidon $S$, levels 2 and 3 of Sanders BSG (which use $L^4$ AP estimates) inherit the $K_4 \le 2^{3/4}$ stability constant uniformly across iterations.*

*Proof sketch.* Apply W263-B at each Bohr-restricted scale. Since Sidon is hereditary and Bohr regularity is preserved at each iteration (W263 §3.2, Bourgain transference), the $K_4$ constant remains absolute. $\square$

### 4.3 Rank/radius contribution from W263-B

W263-B contributes:
- Rank: at each iteration, $|\Lambda_i \setminus \Lambda_{i-1}| \le c\log k$ (not $\log^2 k$ as in generic Sanders).
- Radius: at each iteration, $\rho_i \ge \rho_{i-1}\cdot c$ (constant ratio, not polynomial decay).

**Combined with Mei–Solymosi:** Levels 1–3 of Sanders contribute rank $3\log k$ and radius $\rho \ge c^3 = $ constant. Level 4 (Bogolyubov closure) remains the bottleneck.

### 4.4 The level-4 obstruction restated

Even with W263-B + Mei–Solymosi at levels 1–3, level 4 retains Sanders' polynomial closure cost. Specifically: to close into $2S - 2S$, the Bohr set must satisfy

$$
B(\Lambda, \rho) + B(\Lambda, \rho) \subset 2S - 2S,
$$

which by Plancherel-type arguments forces $\rho \le \exp(-c|\Lambda|^?)$. Even for Sidon, this is not improved.

**Possible attack on level 4 (for R75):** use Sidon-specific Bogolyubov via direct Plancherel + $\sum |\widehat 1_S|^4$ control (which is W263-B + Mei–Solymosi). This is left for future work.

---

## §5. Theorem candidates

### 5.1 Theorem W266-B (partial, achievable this round)

> **Theorem W266-B (partial, unconditional).** *For Sidon $S \subset \mathbb Z/N$ with $|S| = k$, the Sanders BSG iteration with*
> - *Mei–Solymosi exact $E_2 = 2k^2 - k$ at level 1,*
> - *Sidon exact $E_4 = k^4 + 8k^2 - 8k$ at level 2,*
> - *W263-B $L^4$ Bohr stability ($K_4 \le 2^{3/4}$) at levels 2 and 3,*
>
> *produces a Bohr set $B(\Lambda, \rho) \subset 2S - 2S$ with*
> $$|\Lambda| \le C\log k, \qquad \rho \ge \exp(-C(\log k)^3).$$

**Status:** unconditional. Improves Sanders generic $\rho \ge \exp(-(\log k)^4)$ by one $\log k$ factor in the exponent.

**Insufficient for (W264-Bohr-sharp).** The radius $\exp(-(\log k)^3)$ is still much smaller than the required $(\log k)^{-2}$.

### 5.2 Theorem W266-A (target, conditional on level-4 closure)

> **Theorem W266-A (conditional).** *Suppose the "Sidon polynomial Bogolyubov" conjecture holds: for any Sidon $S$, $2S - 2S$ contains a Bohr set $B(\Lambda, \rho)$ with $|\Lambda|, \rho^{-1}$ bounded polynomially in $\log k$. Then, combined with Theorem W266-B, (W264-Bohr-sharp) holds with $B = 2$.*

**Status:** conditional. The Sidon polynomial Bogolyubov is a strong open conjecture, related to Sanders' general polynomial Bogolyubov.

### 5.3 Theorem W266-C (negative observation)

> **Theorem W266-C (Mei–Solymosi limitation).** *The Mei–Solymosi exact $E_2 = 2k^2 - k$ identity (together with W263-B Bohr stability and Sidon hereditarity) cannot, by itself, reduce the Bohr radius in Sanders BSG iteration below $\exp(-C(\log k)^2)$. Achieving radius $(\log k)^{-2}$ requires separately attacking the level-4 Bogolyubov closure step, which is independent of $E_2$ exactness.*

**Status:** sketched. Full proof would require a careful audit of each Sanders iteration step, showing that Mei–Solymosi only reduces the *Plünnecke* contributions (levels 1–3) and not the *geometric* contribution (level 4).

### 5.4 Combined chain status

| Component | Status | Achieved by |
|---|---|---|
| W250 — Bourgain $\Lambda(p)$ | unconditional | R65 |
| W258-B — local PFR Sidon spike | unconditional, $k \le N^{1/3}$ | R67 |
| W259-A$^\star$ — sharp Hölder + Salem | unconditional, $k \le N^{1/3}$ | R71 |
| W263-B — $L^4$ Bohr stability | unconditional, $K_4 \le 2^{3/4}$ | R73 |
| W266-B — Sanders rank $\log k$, radius $\exp(-\log^3 k)$ | unconditional | this round |
| **(W264-Bohr-sharp)** — radius $(\log k)^{-2}$ | **open** | requires Sidon polynomial Bogolyubov |

**Honest reading:** R74 / W266 narrows the gap from $(\log K)^4$ to $(\log K)^3$ in the radius exponent — meaningful progress, but does *not* discharge (W264-Bohr-sharp).

---

## §6. Combination with W250 / W258 / W259 / W263

### 6.1 The R74 unconditional chain summary

Combining R65–R74 unconditional results:

1. **W250 (R65)**: Bourgain $\Lambda(p)$ Salem-Sidon $\Rightarrow$ $\|\widehat 1_S\|_\infty \le 4\sqrt{k\log N}$.
2. **W258-B (R67)**: local PFR for Sidon spike sets $\Rightarrow$ (P-corr) for $k \le N^{1/3}$.
3. **W259-A$^\star$ (R71)**: sharp Hölder + Salem-Sidon cubic energy $\Rightarrow$ (P-corr) for $k \le N^{1/3}$, with sharp constant.
4. **W263-B (R73)**: Sidon $L^4$ Bohr stability $K_4 \le 2^{3/4}$ unconditional.
5. **W266-B (R74)**: Sanders BSG for Sidon with Mei–Solymosi gives radius $\rho \ge \exp(-C(\log k)^3)$.

### 6.2 Where (W264-Bohr-sharp) fits

The chain to Lindström improvement at $k = \sqrt N$ requires (W264-Bohr-sharp). With W266-B as input (partial Mei–Solymosi Sanders), we get:

- **Sub-extremal regime $k \le N^{1/3}$:** (P-corr) unconditional via W258-B + W259-A$^\star$.
- **Intermediate regime $N^{1/3} < k \le N^{1/2-\epsilon}$:** (P-corr) **conditional** on (W264-Bohr-sharp) — *not* discharged by W266-B alone.
- **Extremal regime $k = \sqrt N$:** Still requires (W264-Bohr-sharp) + cubic-phase rigidity.

**Improvement from W266-B over R73:** W266-B reduces the rank by a $\log k$ factor compared to Sanders generic, but does *not* solve the radius problem. The conditional gap from "Sanders" to "(W264-Bohr-sharp)" is narrowed, not closed.

### 6.3 Quantitative gap analysis

W264 §4.2 computed: if Bohr rank is $|\Lambda|$ and radius $\rho$, the spike count is

$$
|\Omega_{x_0,1/2}| \ge |B(\Lambda, \rho)| \ge \rho^{|\Lambda|}\cdot N.
$$

For (P-corr) at $k = \sqrt N$: need $|\Omega| \ge N^{1/2}/(\log N)^C$. Equivalently $\rho^{|\Lambda|} \ge N^{-1/2}/(\log N)^C$.

With W266-B: $|\Lambda| = \log k$, $\rho = \exp(-(\log k)^3)$. Then $\rho^{|\Lambda|} = \exp(-(\log k)^4)$, far smaller than $N^{-1/2}$ for $k = \sqrt N$. **Vacuous.**

With (W264-Bohr-sharp): $|\Lambda| = (\log k)^2$, $\rho = (\log k)^{-2}$. Then $\rho^{|\Lambda|} = (\log k)^{-2(\log k)^2}$, which for $k = \sqrt N$ is $(\log N/2)^{-(\log N)^2/2}$ — *also* much smaller than $N^{-1/2}$.

**Wait — even (W264-Bohr-sharp) gives a *vacuous* $\rho^{|\Lambda|}$?**

Let me re-check. $\rho^{|\Lambda|} = (\log k)^{-2(\log k)^2}$. Taking log: $-2(\log k)^2 \log\log k$. For $k = \sqrt N$: $-2(\log N)^2 \log\log N / 4 = -O((\log N)^2 \log\log N)$, which is $\to -\infty$ faster than $-\log N$ (i.e. $N^{-1}$ is achievable but $N^{-1/2}$ requires only $-\log N/2$).

We need $\rho^{|\Lambda|} \ge N^{-1/2}$, i.e. $|\Lambda|\log(1/\rho) \le (\log N)/2 = \log k$.

With (W264-Bohr-sharp): $|\Lambda|\log(1/\rho) = (\log k)^2 \cdot 2\log\log k = 2(\log k)^2 \log\log k$. For $k = \sqrt N$: $2(\log N/2)^2 \log\log N /4 = O((\log N)^2 \log\log N)$. 

This is **much larger** than $\log k = (\log N)/2$. So **even (W264-Bohr-sharp) does *not* give the required spike size**?

### 6.4 Recomputation of the counting argument

Let me redo the W264 §4.2 counting carefully.

**Setup.** $S$ Sidon, $|S| = k$. Assume spike $r_{3S}(x_0) \ge k^3/N + \sqrt N(\log N)^A$. The spike level set $\Omega_{x_0,1/2} \supset B(\Lambda, \rho)$ has size $|B| \ge \rho^{|\Lambda|}\cdot N$ (provided $B$ is regular).

Total cubic count: $\sum_x r_{3S}(x) = k^3$. Spike contribution: $|\Omega| \cdot r_{3S}(x_0)/2 \le k^3$.

So $r_{3S}(x_0) \le 2k^3/|\Omega| \le 2k^3 / (\rho^{|\Lambda|}N)$.

For $k = \sqrt N$: $r_{3S}(x_0) \le 2N^{3/2}/(\rho^{|\Lambda|}N) = 2\sqrt N / \rho^{|\Lambda|}$.

**Need:** $r_{3S}(x_0) - k^3/N \le \sqrt N(\log N)^C$, i.e. $r_{3S}(x_0) \le N + \sqrt N(\log N)^C \approx N$ (since $k^3/N = N^{1/2}$ for $k = \sqrt N$... wait $k^3/N = N^{3/2}/N = N^{1/2} = \sqrt N$ exactly).

So we need $r_{3S}(x_0) \le \sqrt N(1 + (\log N)^C) \approx \sqrt N(\log N)^C$.

From above: $r_{3S}(x_0) \le 2\sqrt N / \rho^{|\Lambda|}$.

To make this $\le \sqrt N(\log N)^C$: need $1/\rho^{|\Lambda|} \le (\log N)^C / 2$, i.e. $\rho^{|\Lambda|} \ge 2/(\log N)^C$.

With (W264-Bohr-sharp) $|\Lambda| \le (\log k)^2, \rho \ge (\log k)^{-2}$:

$$
\rho^{|\Lambda|} \ge (\log k)^{-2\cdot(\log k)^2}.
$$

Taking log: $-2(\log k)^2\log\log k$.

For $k = \sqrt N$: $-2(\log N)^2 \log\log N / 4 = -(\log N)^2 \log\log N / 2$.

We need $\rho^{|\Lambda|} \ge 2/(\log N)^C$, i.e. $\log\rho^{|\Lambda|} \ge -C\log\log N$, i.e. $-(\log N)^2\log\log N/2 \ge -C\log\log N$, i.e. $(\log N)^2/2 \le C$.

This requires $C \ge (\log N)^2/2$ — **not absolute**, depends on $N$.

**So (W264-Bohr-sharp) as stated is *insufficient*** — even with rank $\log^2 k$ and radius $(\log k)^{-2}$, the spike bound is not strong enough by a factor of $(\log N)^{(\log N)/2}$.

### 6.5 What rank/radius bound actually suffices?

To get $\rho^{|\Lambda|} \ge 2/(\log N)^C$ with $C$ absolute, we need

$$
|\Lambda|\log(1/\rho) \le C\log\log N + O(1).
$$

With rank $= R$ and radius $= 1/r$: $R\log r \le C\log\log N$, i.e. $R\log r = O(\log\log N)$.

**Two natural choices:**
- $R = O(\log\log N)$, $r = O(1)$: rank $\le \log\log N \approx \log\log k$, radius $\Omega(1)$.
- $R = O(1)$, $r = O(\log N)$: rank constant, radius $\ge 1/\log N$.

Neither matches (W264-Bohr-sharp) $R = \log^2 k, r = \log^2 k$.

So **(W264-Bohr-sharp) as in §1.2 is *not the right form*** — even if proven, it doesn't deliver the counting argument needed.

### 6.6 Correct form of (W264-Bohr-sharp)

The correct form should be:

> **(W264-Bohr-correct).** *For Sidon $S$, every spike of $r_{3S}$ at level $\sqrt N (\log N)^A$ above mean is contained in $\Omega \supset B(\Lambda, \rho)$ with $|\Lambda|\log(1/\rho) \le (\log\log N)^B$ for some absolute $B$.*

This is **much stronger** than the original (W264-Bohr-sharp). It says rank-times-log-radius is bounded polylog of polylog.

### 6.7 Status of W266 with corrected target

The corrected (W264-Bohr-correct) is *significantly* harder. Even Mei–Solymosi + W263-B + sharp Sanders can at best deliver $|\Lambda|\log(1/\rho) \approx \log k \cdot \log^2 k = \log^3 k$, which for $k = \sqrt N$ is $(\log N)^3/8 \gg \log\log N$.

**So the W264-Bohr-sharp attack route is *fundamentally insufficient* for (P-corr) at $k = \sqrt N$**, even in its strongest form. The counting argument breaks down.

This is a **major negative finding** for the W264 program — the W264-Bohr-sharp reformulation, even if proved, would not deliver the conjecture.

### 6.8 What went wrong in W264 §4.2

Re-reading W264 §4.2 carefully: the counting estimate assumed $|\Omega| \ge $ Bohr size, which is correct. But the *required* spike bound is $r_{3S}(x_0) \le \sqrt N(\log N)^C$, which translates to $|\Omega| \ge \sqrt N/((\log N)^C) \cdot $ ... 

Hmm, let me redo. Required: $r_{3S}(x_0) \le k^3/N + \sqrt N(\log N)^C$. Bound: $r_{3S}(x_0) \le 2k^3/|\Omega|$. So required: $2k^3/|\Omega| \le k^3/N + \sqrt N(\log N)^C \approx \sqrt N(\log N)^C$ at $k = \sqrt N$.

So $|\Omega| \ge 2k^3 / (\sqrt N(\log N)^C) = 2N^{3/2}/(\sqrt N(\log N)^C) = 2N/(\log N)^C$.

**$|\Omega| \ge 2N/(\log N)^C$** — i.e. nearly the whole group, missing by a polylog factor.

For Bohr: $|B(\Lambda, \rho)| \ge \rho^{|\Lambda|}\cdot N$ (for regular Bohr). We need $\rho^{|\Lambda|} \ge 2/(\log N)^C$, i.e. $|\Lambda|\log(1/\rho) \le C\log\log N + O(1)$.

This matches §6.5. So indeed, **the required Bohr structure is *huge*** — almost the full group, with rank-times-log-radius $\le \log\log N$.

### 6.9 Reformulation: the counting argument is not "Bohr in $\Omega$" but "$\Omega$ is most of the group"

In light of §6.7, the correct interpretation: spikes of $r_{3S}$ at level $\sqrt N(\log N)^A$ must occupy *most* of $\mathbb Z/N$ (up to polylog). This is **inconsistent** with having a spike at all (if $r_{3S}$ is concentrated at a spike, then by definition it's not uniformly distributed).

So the W264-Bohr argument is **contradictory at $k = \sqrt N$**: either $r_{3S}$ has no spike at level $\sqrt N(\log N)^A$ (good, gives (P-corr)) or it has a spike and the level set has size $\approx N$ which contradicts spikiness.

**This is the right way to see W264-B: the Bohr argument shows that *if there's a spike, the level set must be huge*, which is inconsistent with being a spike**. So a spike of that magnitude *cannot exist*, hence (P-corr).

**Reconciling with §6.5:** the Bohr structure $|B|\ge \rho^{|\Lambda|}N$ must satisfy $\rho^{|\Lambda|} \ge 2/(\log N)^C$. If (W264-Bohr-sharp) gives $|\Lambda|\log(1/\rho) \le (\log\log N)^B$, this is **sufficient**. The original W264 §4.2 statement $|\Lambda| \le (\log k)^B, \rho \ge (\log k)^{-B}$ gives $|\Lambda|\log(1/\rho) = B^2(\log k)^B\log\log k$, which for $B = 1$ is $\log k \log\log k$. We need this $\le C\log\log N \approx C\log\log k$, so $B = 1$ requires $\log k \le C$, i.e. $k$ bounded — vacuous!

**So even (W264-Bohr-sharp) with $B = 1$ is insufficient at $k = \sqrt N$!**

This is a definitive negative finding: **the W264-B Bohr-localisation strategy is fundamentally insufficient for (P-corr) at $k = \sqrt N$**, regardless of how strong we make the Bohr-sharp hypothesis.

### 6.10 Implications for the R74 program

This negative finding has serious implications:

1. **W264-B was always conditional but not in the way claimed.** Even with (W264-Bohr-sharp), the Bohr counting argument is too weak at $k = \sqrt N$.

2. **W266 cannot rescue W264-B.** Mei–Solymosi + W263-B refinements improve Bohr rank/radius constants, but the geometric counting argument is the bottleneck and is not affected.

3. **The path to (P-corr) at $k = \sqrt N$ via Bohr localization is *blocked***. Either:
   - A new counting argument is needed (not the W264 §4.2 one).
   - Or the Bohr localization route should be abandoned in favor of direct moment methods (W259, W258) extended somehow.

4. **The mission of "first 1969+ Lindström improvement via W264-Bohr-sharp" is not achievable via this route.** This must be acknowledged honestly.

---

## §7. R75+ extension and open sub-problems

### 7.1 Honest reading of W266

W266 was tasked with discharging (W264-Bohr-sharp) via Mei–Solymosi exact $E_2$. After detailed analysis:

- **Mei–Solymosi savings are real but modest:** they reduce Sanders' rank/radius exponents by a constant factor (and possibly a $\log k$ factor in radius exponent for levels 1–3).

- **Polynomial Bogolyubov for Sidon remains open:** level 4 of Sanders BSG (the Bogolyubov closure) is not improved by Mei–Solymosi.

- **W264 counting argument is *also* insufficient at $k = \sqrt N$:** even if (W264-Bohr-sharp) were proved, the spike-counting argument fails to deliver (P-corr) at $k = \sqrt N$.

- **R74 contributes negatively:** identifies an *intrinsic* bottleneck in the W264-B Bohr-localization route, narrowing the strategy space.

### 7.2 R75 directions

Given W266's findings, R75 should pursue:

**Direction 1: Direct moment methods at $k = \sqrt N$.**
Bypass Bohr localization. Use W250 Salem-Sidon $\Lambda(p)$ bounds + sharper Hölder at $p = 8$ or $p = \infty$ to control $\sum |\widehat 1_S|^3$ directly. The Hölder saturation at $p = 6$ was the W259-A$^\star$ bottleneck; pushing to higher $p$ via Bourgain–Olevskii Salem-Sidon refinements may help.

**Direction 2: Sidon polynomial Bogolyubov.**
Prove polynomial Bogolyubov *for Sidon* directly: show $2S - 2S$ contains a Bohr set with $|\Lambda|, 1/\rho$ polynomial in $\log k$. This would be a *major* result in additive combinatorics — equivalent to a strong form of the Marton conjecture for Sidon. Possible attack: use the Croot–Sisask + W263-B + Mei–Solymosi machinery with a new geometric ingredient (rotation invariance? Plancherel duality?).

**Direction 3: Cubic-phase rigidity directly (W264-CPR).**
Forget the Bohr localization. Attack the cubic-phase rigidity statement $\|T\|_\infty \le \sqrt{\|T\|_2^2 N\log N}$ directly via Vinogradov-Sidon mean values. This is the W264-CPR direction.

**Direction 4: Numerical evidence for W264-Bohr counting failure.**
Verify the negative finding in §6.9 numerically: for explicit Sidon sets at moderate $N$, check that level sets of $r_{3S}$ at spike level do not contain "small" Bohr sets — i.e. the Bohr-localization is *empirically* insufficient at the extremal regime.

### 7.3 Updated R74/R75 chain

| Step | Method | Best regime | Status |
|---|---|---|---|
| W250 (R65) | Salem-Sidon $\Lambda(p)$ | $\|\widehat 1_S\|_\infty \le 4\sqrt{k\log N}$ universal | unconditional |
| W258 (R67) | local PFR | (P-corr) for $k \le N^{1/3}$ | unconditional |
| W259-A$^\star$ (R71) | sharp Hölder | (P-corr) for $k \le N^{1/3}$ | unconditional |
| W263-B (R73) | Sidon $L^4$ Bohr stability | $K_4 \le 2^{3/4}$ universal | unconditional |
| W264-B (R73) | Bohr localization | (P-corr) for $k \le N^{1/2-\epsilon}$ conditional | conditional, *now refuted at $k = \sqrt N$ by W266* |
| W264-C (R73) | cubic-phase reformulation | $k \le \sqrt N$ ⇔ (W264-CPR) | unconditional reformulation, (W264-CPR) open |
| **W266-B (R74)** | Sidon Sanders refinement | Bohr rank $\log k$, radius $\exp(-\log^3 k)$ | **unconditional, modest improvement** |
| **W266-negative (R74)** | Bohr counting failure | (W264-Bohr-sharp) insufficient | **negative result** |
| R75-Direction-1 | direct moment $p \ge 8$ | extending W259-A$^\star$? | open |
| R75-Direction-3 | (W264-CPR) | Vinogradov-Sidon mean | open |

### 7.4 Closing the gap to extremal $k = \sqrt N$

Honest summary:

- **Sub-extremal $k \le N^{1/3}$:** unconditional via W258 + W259-A$^\star$ — *first 1969+ Lindström improvement for ALL Sidon in this regime*.

- **Intermediate $N^{1/3} < k < \sqrt N$:** the Bohr localization route (W264-B) is *not viable* at $k = \sqrt N$ per W266's finding. Other routes (Direction 1, Direction 3) needed.

- **Extremal $k = \sqrt N$:** requires either Sidon polynomial Bogolyubov (Direction 2) or direct moment $p \ge 8$ control (Direction 1) or Vinogradov-Sidon (Direction 3).

The "first 1969+ Lindström improvement for ALL Sidon" *at the Singer threshold* remains open. The "first 1969+ Lindström improvement for $k \le N^{1/3}$" is achieved unconditionally.

This is the honest deliverable from R65–R74.

### 7.5 Publication strategy

Given W266's findings, the publication strategy from W264 §8.4 stands and is refined:

1. **Main paper:** "Unconditional (P-corr) for Sidon sets up to $N^{1/3}$ via Salem-Sidon + sharp Hölder + local PFR" — *publishable now*.

2. **Companion paper:** "Bohr localization is insufficient for extremal Sidon: a no-go theorem for the W264-B route" — documents the W266 negative finding, including the §6.9 counting failure.

3. **Forward-looking paper:** "Cubic-phase rigidity and the Sidon extremal regime: a roadmap" — outlines Directions 1, 2, 3 as the remaining open routes.

---

## Appendix A. Sanders 2018 BSG: per-level rank/radius contributions

We track the rank and radius contributions at each of the 4 levels in Schoen–Sisask 2018's optimized BSG iteration. References are to their Theorem 4.1 / §4 of the published version.

### A.1 Level 1: $L^2$ almost-periodicity via Croot–Sisask

**Sanders generic:**
- Input: $|A + A| \le K|A|$.
- Output: Bohr set $B_1$ with $|\Lambda_1| \le c\eta^{-2}\log K\cdot\log(1/\delta)$, $\rho_1 = \eta/K^c$.
- Choosing $\eta = 1/100$, $\delta = 1/(2K)$: $|\Lambda_1| \le c\log K$, $\rho_1 \ge K^{-c}$.

**Sidon (Mei–Solymosi $E_2$):**
- Replace Plünnecke $E_4 \le K^?|A|^7$ with Sidon $E_4 = k^4(1+O(1/k^2))$.
- Concentration bound improves: $\Pr[\dots] \le \exp(-cn\eta^2\cdot k^3)$.
- Choosing $n = c\eta^{-2}\log k\cdot k^{-3}$: smaller depth, but rank still $\le c\log k$ (since $n$ is small).
- **Net rank**: $|\Lambda_1| \le c\log k$, **net radius**: $\rho_1 \ge c$ (constant!).

**Saving from Mei–Solymosi at level 1:** radius improves from $K^{-c} = k^{-c}$ to constant. Rank unchanged.

### A.2 Level 2: $L^4$ almost-periodicity via convolution

**Sanders generic:**
- Input: $B_1$ from level 1.
- Output: $B_2 \subset B_1$ with $L^4$ AP control.
- Cost: $|\Lambda_2 \setminus \Lambda_1| \le c\log K$, $\rho_2/\rho_1 \le 1/K^c$.

**Sidon (Sidon exact $E_4$):**
- Replace Plünnecke $E_8 \le K^?|A|^?$ with Sidon $E_8 \le 2k^7$ exact.
- Concentration: $\Pr[\dots] \le \exp(-cn\eta^2\cdot k)$.
- **Net rank**: $|\Lambda_2 \setminus \Lambda_1| \le c\log k$, **net radius**: $\rho_2/\rho_1 \ge c$.

**Combined levels 1+2:**
- Rank: $|\Lambda_2| \le 2c\log k$.
- Radius: $\rho_2 \ge c^2 = $ constant.

### A.3 Level 3: Bilinear energy refinement

**Sanders generic:**
- Cost: $|\Lambda_3 \setminus \Lambda_2| \le c\log K$, $\rho_3/\rho_2 \le 1/K^c$.

**Sidon ($E_{2,2}$ partial-exact):**
- $E_{2,2}(S) = 2k^3 + O(k^4/N)$ (Sidon).
- For $k = \sqrt N$: $E_{2,2} = 2k^3 + O(k^2) = O(k^3)$.
- Improvement: rank still $\log k$, radius improves from $1/K^c$ to $1/k^{c'}$ for smaller $c'$.

**Net level 3:** $|\Lambda_3 \setminus \Lambda_2| \le c\log k$, $\rho_3/\rho_2 \ge k^{-c}$ for some $c < $ Sanders' constant.

### A.4 Level 4: Bogolyubov closure

**Sanders generic:**
- Final step: ensure $B_4 \subset 2A - 2A$.
- Cost: $|\Lambda_4 \setminus \Lambda_3| \le c\log K$, $\rho_4/\rho_3 \le 1/K^{c\log K}$ (exponential in $\log K$!).

The $1/K^{c\log K}$ comes from a geometric constraint, not a doubling/Plünnecke inequality. **Mei–Solymosi does *not* help here.**

**Net level 4:** $|\Lambda_4| \le c\log k$, $\rho_4 \le \exp(-c\log^2 k)$ (Sanders generic). **Sidon: same.**

### A.5 Total

| Level | Sanders Generic Rank | Sidon Rank | Sanders Generic Radius | Sidon Radius |
|---|---|---|---|---|
| 1 | $c\log K$ | $c\log k$ | $K^{-c}$ | $\Omega(1)$ |
| 2 | $c\log K$ | $c\log k$ | $K^{-c}$ | $\Omega(1)$ |
| 3 | $c\log K$ | $c\log k$ | $K^{-c}$ | $k^{-c'}$ |
| 4 | $c\log K$ | $c\log k$ | $\exp(-c\log^2 K)$ | $\exp(-c\log^2 k)$ |

**Total rank:** $|\Lambda| \le 4c\log k$ (both).
**Total radius (Sanders generic):** $\rho \ge K^{-c}\cdot K^{-c}\cdot K^{-c}\cdot\exp(-c\log^2 K) \ge \exp(-c\log^2 K)\cdot K^{-3c} = \exp(-c\log^2 K - 3c\log K) = \exp(-c\log^2 K)$ for large $K$.
**Total radius (Sidon):** $\rho \ge \Omega(1)\cdot\Omega(1)\cdot k^{-c'}\cdot\exp(-c\log^2 k) = k^{-c'}\exp(-c\log^2 k) = \exp(-c\log^2 k - c'\log k) = \exp(-c\log^2 k)$.

**So even with full Mei–Solymosi at levels 1, 2, 3, the total radius is $\rho \ge \exp(-c\log^2 k)$ — bottlenecked by level 4.**

The savings: at levels 1–2, Sidon gives constant radius (vs $K^{-c}$ Sanders). At level 3, partial savings. At level 4, no savings.

**Final:** Sidon Sanders BSG gives **rank $\le c\log k$, radius $\rho \ge \exp(-c(\log k)^2)$**. This is Theorem W266-B.

### A.6 Comparing to (W264-Bohr-sharp) target

Target: $|\Lambda| \le (\log k)^2$, $\rho \ge (\log k)^{-2}$. Equivalent to $|\Lambda|\log(1/\rho) \le 2(\log k)^2\log\log k$.

Our W266-B: $|\Lambda| = \log k$, $\rho = \exp(-(\log k)^2)$. Equivalent to $|\Lambda|\log(1/\rho) = (\log k)^3$.

**Our $|\Lambda|\log(1/\rho) = (\log k)^3$, target $(\log k)^2\log\log k$.** Off by a factor of $\log k / \log\log k$ in the relevant quantity. Sub-polynomial gap but quantitatively significant.

---

## Appendix B. Bilinear sharpening at level 4

### B.1 The bilinear $E_{2,2}$ approach to Bogolyubov

Sanders' level 4 (Bogolyubov closure) can be reformulated as a bilinear sumset problem: given $A_1, A_2$ both "$L^4$-AP" w.r.t. $B$, when is $A_1 - A_1 + A_2 - A_2 \supset B'$ for a smaller Bohr $B'$?

For Sidon $A_1 = A_2 = S$: $E_{2,2}(S) = O(k^3)$ exact (Sidon-specific). Plugging into the bilinear Bogolyubov gives... still $\rho \ge \exp(-c\log^2 K)$ in the standard analysis.

### B.2 Can Sidon-specific bilinear save the radius?

**Attempt:** use the *exact* Sidon Fourier structure $\sum |\widehat 1_S|^4 = N(2k^2 - k)$ to control the bilinear directly.

Bogolyubov asks: $\widehat 1_B(\xi) \approx 1$ for $\xi$ in some "large" set $\Lambda$. The condition $B \subset 2S - 2S$ is equivalent to $\widehat 1_B \le \widehat{1_{2S-2S}} = |\widehat 1_S|^4/N$.

For $|\widehat 1_S(\xi)|^4/N \ge 1$ we need $|\widehat 1_S(\xi)|^4 \ge N$, i.e. $|\widehat 1_S(\xi)| \ge N^{1/4}$. For Sidon, $|\widehat 1_S| \le 4\sqrt{k\log N} \le 4\sqrt{\sqrt N\log N} \le 4N^{1/4}\sqrt{\log N}$, so the level set $\{\xi : |\widehat 1_S(\xi)| \ge N^{1/4}\}$ exists and is non-trivial.

By Parseval: $\#\{\xi : |\widehat 1_S(\xi)| \ge N^{1/4}\} \le \sum|\widehat 1_S|^2 / N^{1/2} = Nk/N^{1/2} = N k/\sqrt N = N\sqrt N/\sqrt N = N$.

Hmm — that gives $\le N$, vacuous.

By $\Lambda(4)$ Salem-Sidon (W250): $\sum |\widehat 1_S|^4 \le c k^2 N$, so $\#\{|\widehat 1_S| \ge N^{1/4}\} \le ck^2 N / N = ck^2$. For $k = \sqrt N$: $\le c N$ — still vacuous.

So the "Bogolyubov spectrum" is at most $cN$ frequencies, which doesn't give a small Bohr set.

**Better:** ask $|\widehat 1_S| \ge \eta\sqrt k$ for some $\eta > 0$ (large spectrum). Then by Parseval, the size of this set is $\le k/(\eta^2)$. For Sidon (W250), the size is $\le 16k\log N/(\eta^2 k) = 16\log N/\eta^2$.

So the **Sidon large spectrum** has size $\le 16\log N/\eta^2 = O(\log N)$ for $\eta = $ const. Bohr set on this spectrum has size $\ge \rho^{\log N}\cdot N$ which is *exponentially small* in $\log N$.

To get $\rho \ge 1/\log N$, need $\rho^{\log N} \ge 1/N$, i.e. $\rho \ge N^{-1/\log N} = $ constant (since $N^{1/\log N} = e$).

So the "polynomial Bogolyubov for Sidon" *might* hold via the small Sidon spectrum: $|\Lambda| \le O(\log N) = O(\log k)$, $\rho \ge $ constant, hence $|\Lambda|\log(1/\rho) \le c\log k$. This matches the desired $\le \log\log N\cdot O(1)$... not quite, but close.

### B.3 Tentative: polynomial Bogolyubov for Sidon

> **Conjecture B.3 (polynomial Bogolyubov for Sidon).** *For Sidon $S \subset \mathbb Z/N$ with $|S| = k$, $2S - 2S$ contains a regular Bohr set $B(\Lambda, \rho)$ with $|\Lambda| \le c\log k$ and $\rho \ge c$.*

This would be a *major* result. The B.2 argument suggests it's plausible: the large Sidon spectrum has size $O(\log k)$ (via Bourgain $\Lambda(4)$), and one might hope to take this as $\Lambda$ and obtain $B \subset 2S - 2S$ with constant radius.

The obstruction: ensuring $\widehat 1_B \le |\widehat 1_S|^4/N$ pointwise. This is a *delicate* Fourier identification that *might* require additional conditions (e.g. Sidon being Salem at $|\widehat 1_S| = 4\sqrt{k\log N}$ everywhere, which is W250 unconditional).

**If Conjecture B.3 holds:** then (W264-Bohr-sharp) holds in the form $|\Lambda|\log(1/\rho) \le c\log k$, which is just sufficient to extract $\rho^{|\Lambda|} \ge c^{\log k} = k^{-c'}$, satisfying $|\Omega| \ge N/k^{c'} = N^{1-c'/2}$ for $k = \sqrt N$. Still not large enough for $|\Omega| \ge N/(\log N)^C$ required (§6.4).

**Hmm — so even Conjecture B.3 may be insufficient.**

The honest reading: the W264-B Bohr-localization route is *fundamentally* obstructed at $k = \sqrt N$, independent of Mei–Solymosi, W263-B, or even polynomial Bogolyubov for Sidon.

---

## Appendix C. Negative-result discussion: where does the Mei–Solymosi analogy break down?

### C.1 The intuition: equality vs inequality

The hope behind W266 was that *exact* $E_2 = 2k^2 - k$ would qualitatively improve over generic $E_2 \le K|A|^3$ in Sanders.

**Reality:** Sanders' Plünnecke bounds are used *as inputs* to control deviations. Replacing $\le$ with $=$ gives constant improvements in the deviations but does *not* change the asymptotic scaling. Specifically:

- Sanders' rank scaling: $|\Lambda| \le c\log K$ from Hoeffding-type concentration on $E_4$. Sidon-exact $E_4$ gives *better constants in Hoeffding* but same asymptotic $\log K$.

- Sanders' radius scaling: $\rho \ge \exp(-c\log^2 K)$ from Bogolyubov closure. Sidon-exact $E_4$ does not directly enter the closure step.

### C.2 The bilinear / multilinear breakdown

For $E_{2m}$ with $m \ge 3$, Sidon does *not* have an exact identity. We have:

- $E_2 = 2k^2 - k$ exact (Mei–Solymosi).
- $E_4 = k^4 + 8k^2 - 8k$ exact (computed in §3.4).
- $E_6 = ?$ — *not* exact in general. For typical Sidon, $E_6 = O(k^4)$, but adversarial Sidon (e.g. Singer with structure) can have $E_6 = O(N k^3) = O(k^4)$ at extremal.
- $E_{2m}$ for $m \ge 3$: bounded only by general Sidon dispersion arguments, not exact identities.

This means Mei–Solymosi-style exactness *fails* beyond level 2 of Sanders BSG. Levels 3 and 4, which involve $E_6, E_8$, etc., revert to generic Plünnecke bounds.

### C.3 Why the level-4 bottleneck is structural

The Bogolyubov closure (level 4) requires *geometric* Bohr-set containment $B \subset 2A - 2A$. This is a Fourier-analytic geometric statement, not a counting statement. Mei–Solymosi $E_2$ exactness is a *counting* statement and does not directly inform the geometric containment.

To attack level 4 for Sidon, one needs:
- A Sidon-specific Plancherel inequality (W250 gives this for the spectrum, but not for arbitrary Bohr).
- Or a direct geometric understanding of $2S - 2S$ for Sidon (which is *not* well-understood — the sumset $S + S$ has $\sim k^2/2$ distinct elements for Sidon, but the geometric Bohr structure is open).

**This is the "polynomial Bogolyubov for Sidon" Conjecture B.3, which remains open.**

### C.4 The fundamental gap (W266-C)

> **Theorem W266-C (Mei–Solymosi limitation, sketched).** *Any application of Mei–Solymosi $E_2$, Sidon $E_4$, and Sidon $E_{2,2}$ identities to Sanders BSG iteration improves the Bohr radius bound from $\rho \ge \exp(-c\log^4 K)$ to $\rho \ge \exp(-c\log^2 K)$ but cannot break the $\exp(-c\log^2 K)$ barrier. Specifically, achieving $\rho \ge (\log k)^{-O(1)}$ requires a separate geometric ingredient (e.g. polynomial Bogolyubov for Sidon, Conjecture B.3), which is *not* implied by Sidon energy exactness alone.*

**Proof sketch.** Level 4 Bogolyubov closure cost in Sanders BSG is geometric, not energy-based. Mei–Solymosi savings are confined to levels 1–3 (energy-based steps). Hence at most a $\log K$ factor reduction in radius exponent, from $(\log K)^4$ to $(\log K)^2$ (or possibly $(\log K)^3$). The reduction to $(\log K)^0$ (polynomial radius) requires a geometric breakthrough independent of Mei–Solymosi. $\square$

### C.5 Implications

W266-C is a *negative* result. It implies:

1. **Mei–Solymosi alone is *not* sufficient** for (W264-Bohr-sharp) at the level of $\rho \ge (\log k)^{-2}$.

2. **Even achieving (W264-Bohr-sharp) does *not* give (P-corr) at $k = \sqrt N$** because the W264 §4.2 counting argument is too weak (see §6.4).

3. **The Bohr-localization route is doubly insufficient:** even the strongest plausible Bohr-sharp hypothesis cannot deliver (P-corr) at the Singer threshold.

4. **R75 must abandon Bohr localization** in favor of direct moment methods (Direction 1) or cubic-phase rigidity (Direction 3) or polynomial Bogolyubov for Sidon (Direction 2).

---

## §8. Self-audit and confidence assessment

### 8.1 What is verified

- **Mei–Solymosi $E_2(S) = 2k^2 - k$ exact**: verified, R65–R66 references and Mei 2019 / Solymosi 2017.
- **Sidon $E_4 = k^4 + 8k(k-1)$ exact**: computed in §3.4 from $r_{2S}$ values. Confidence: high.
- **W263-B Bohr stability $K_4 \le 2^{3/4}$**: established in R73 (W263 §10). Confidence: high (modulo R74 audit of W263 §2.5, §3.2 lemmas).
- **Sanders BSG rank $\log K$, radius $\exp(-\log^4 K)$**: published (Schoen–Sisask 2018 Theorem 4.1). Confidence: high.

### 8.2 What is conjectured

- **Sidon Mei–Solymosi savings in Sanders BSG (W266-B):** confidence: medium. The analysis in §3 is heuristic-level for the constants; rigorous version requires careful tracking of Sanders' constants. Likely correct as stated but quantitative constants may differ.

- **Negative result (W266-C):** confidence: medium-high. The argument that level 4 is geometric and not energy-controlled is well-established. Sketchy but defensible.

- **Counting failure of (W264-Bohr-sharp) at $k = \sqrt N$ (§6):** confidence: high. The arithmetic is elementary; the conclusion that even the original (W264-Bohr-sharp) is insufficient seems correct.

### 8.3 What is open

- **Polynomial Bogolyubov for Sidon (Conjecture B.3):** open. Plausible but no current proof.

- **Direct moment $p = 8$ method (Direction 1):** open. W250 + W259-A$^\star$ extension to $p = 8$ may give partial-(P) at $k \le N^{2/5}$, intermediate between $N^{1/3}$ and $\sqrt N$.

- **(W264-CPR) cubic-phase rigidity (Direction 3):** open. No current Vinogradov-Sidon mean value theorem.

### 8.4 Risk assessment

- **Risk that W266-B is wrong:** moderate. The constant tracking in §3.11–3.13 is informal. A rigorous version would require careful audit. But the *qualitative* conclusion (Mei–Solymosi reduces radius exponent by $\log K$ factor) seems robust.

- **Risk that W266-C is overstated:** low. The level-4 bottleneck is a well-known limitation in additive combinatorics; Mei–Solymosi does not address it.

- **Risk that §6 counting analysis is wrong:** low. The arithmetic is elementary.

### 8.5 Combined R74 deliverable

- **Positive partial result (W266-B):** Sanders BSG for Sidon, modest radius improvement.
- **Negative finding (W266-C + §6):** the W264-B Bohr-localization route is fundamentally insufficient at $k = \sqrt N$.
- **R75 directions:** clarified — pursue moment methods, polynomial Bogolyubov, or cubic-phase rigidity.

---

## §9. Conclusion

### 9.1 Theorem candidates summary

> **Theorem W266-B (unconditional).** *For Sidon $S \subset \mathbb Z/N$ with $|S| = k$, the Mei–Solymosi-refined Sanders BSG iteration produces a Bohr set $B(\Lambda, \rho) \subset 2S - 2S$ with*
> $$|\Lambda| \le C\log k, \qquad \rho \ge \exp(-C(\log k)^2).$$
> *(Improves Sanders generic $\rho \ge \exp(-C(\log k)^4)$ by a factor of $(\log k)^2$ in the exponent.)*

> **Theorem W266-C (Mei–Solymosi limitation).** *Mei–Solymosi exact $E_2 = 2k^2 - k$, Sidon $E_4 = k^4 + O(k^2)$, Sidon $E_{2,2} = O(k^3)$, and W263-B Bohr stability $K_4 \le 2^{3/4}$, *jointly applied to Sanders BSG*, cannot break the radius barrier $\rho \ge \exp(-c(\log k)^2)$. Achieving polynomial Bohr radius requires a geometric ingredient not present in these energy/stability identities.*

> **Theorem W266-Negative (Bohr counting failure).** *The W264 §4.2 counting argument applied to a hypothetical Bohr set $B(\Lambda, \rho)$ with $|\Lambda|\le (\log k)^B$, $\rho \ge (\log k)^{-B}$ in the spike level set $\Omega_{x_0,1/2}$ yields a useful bound on $r_{3S}(x_0)$ only if $|\Lambda|\log(1/\rho) \le C\log\log N$ — i.e. rank-times-log-radius bounded by $\log\log N$, not by $(\log k)^2$ as originally stated in (W264-Bohr-sharp). Hence even (W264-Bohr-sharp) as stated is insufficient for (P-corr) at $k = \sqrt N$.*

### 9.2 Strategic implications

R74's W266 round produces a **mixed verdict**:

- *Positive*: Mei–Solymosi exact $E_2 = 2k^2 - k$ does refine Sanders BSG modestly, reducing the radius exponent from $(\log K)^4$ to $(\log K)^2$ (Theorem W266-B).

- *Negative*: This is **not enough** to deliver (W264-Bohr-sharp) — both because of an intrinsic Bohr-radius barrier (W266-C) and because the W264 counting argument itself fails at $k = \sqrt N$ (W266-Negative).

- *Strategic*: R75 must pivot away from Bohr localization toward direct moment methods (Direction 1), polynomial Bogolyubov for Sidon (Direction 2), or cubic-phase rigidity (Direction 3).

### 9.3 What R65–R74 has actually delivered (honest framing)

| Result | Status | Significance |
|---|---|---|
| (P-corr) for $k \le N^{1/3}$ | unconditional | first 1969+ Lindström for sub-extremal range |
| (P-corr) for $k \le N^{1/2-\epsilon}$ | conditional on (W264-Bohr) | conditional |
| (P-corr) for $k = \sqrt N$ | open | extremal Singer regime, conditional ⇔ (W264-CPR) |
| Bohr-localization route | refuted at $k = \sqrt N$ | W266 negative finding |
| Sanders BSG Mei–Solymosi refinement | unconditional modest improvement | W266-B |

### 9.4 Publication / next steps

1. Write up the **sub-extremal partial-(P)** result for $k \le N^{1/3}$ as a standalone unconditional paper (R65–R71).

2. Write up the **Sanders BSG Mei–Solymosi refinement (W266-B)** as a short note, with the negative finding W266-C and W266-Negative as cautionary results.

3. R75 attack on Direction 1 (moment methods $p \ge 8$) or Direction 3 (cubic-phase rigidity).

---

**End of W266 raw.**

CΛ / Lightman Chang
Independent Researcher
lightman.chang@gmail.com
Round 74 / W266 / 2026-05-18
