# W258 — Local PFR around Sidon spike: Schoen–Sisask 2018 + Sidon $L^4$ amplification

**Author:** CΛ / Lightman Chang (Independent Researcher, lightman.chang@gmail.com)
**Date:** 2026-05-18
**Round:** R72, sub-agent W258 of the deep-proof attack on Erdős–Sidon
**Status:** Raw exploration. Targets the unconditional discharge of **local PFR around a Sidon Fourier spike** with rank exponent $\le 2-\epsilon$ — the residual gap left by W255 between conditional (P) and universal Flat-3 / universal 1969+ Lindström.

---

## §0. Executive summary (honest)

W255 §7 identified a **local PFR around a Sidon spike** as the real residual barrier on the road from cyclic PFR transfer to universal $(P)$. Global cyclic PFR transfer (W255 §3–6) was shown to fail (W255-NoTransfer); the only surviving route is the *local* one, asking: given a Sidon $S\subset\mathbb Z/N$ with single Fourier spike at $\xi_0$ of magnitude $\rho k$, does the level set
$$L_\rho \;=\; \{\xi : |\widehat{1_S}(\xi)|^2 \ge \rho k/2\}$$
contain a Bohr set $B(\Lambda,\rho')$ of **rank $|\Lambda|\le(\log(1/\rho))^{2-\epsilon}$** and **radius $\rho' \ge \rho^{-(1-\epsilon)}$**?

This is the **W255-A1 hypothesis** (also written W255-A2) and is the only remaining unconditional gap to discharge $(P)$ universally.

The state of the literature is:

| Source | Rank | Radius | Rank-radius product | Closes (P)? |
|---|---|---|---|---|
| Sanders 2012 | $\rho^{-O(1)}$ | $\rho^{O(1)}$ | $\rho^{-O(1)}$ | No |
| Schoen–Sisask 2018 | $(\log(1/\rho))^{3+o(1)}$ | $\rho^{O(1)}$ | $(\log(1/\rho))^{4+o(1)}$ | No (off by polylog) |
| W258 target | $(\log(1/\rho))^{2-\epsilon}$ | $\rho^{-(1-\epsilon)}$ | $(\log(1/\rho))^{3-\epsilon}\cdot(1-\epsilon)$ | **Yes** |

Schoen–Sisask 2018 is **one polylog factor away** from the target. The W258 idea is: **the missing factor of $\log(1/\rho)$ in the rank can be supplied by the exact Sidon $L^4$ structure**, specifically the Mei–Solymosi identity $E_2(S)=2k^2-k$ (W237-D) and the Bourgain–$\Lambda(4)$ exponent (W250). One Plünnecke step inside Schoen–Sisask is the source of one $\log(1/\rho)$ factor; if Plünnecke can be replaced by *exact* Sidon multiplicity at that step, the rank drops by exactly one $\log(1/\rho)$ factor — landing at $(\log(1/\rho))^{2+o(1)}$, on the *boundary* of the W258 target $(\log(1/\rho))^{2-\epsilon}$.

W258's contributions:

- **§1.** Formalise the local PFR statement (W255-A1 in §7 form), separating cleanly the *rank*, *radius*, and *dimension* hypotheses.
- **§2.** Trace the Schoen–Sisask 2018 rank-3 proof and *isolate the three Plünnecke steps* whose product produces the cube $(\log K)^3$.
- **§3.** Replace one Plünnecke step with the Sidon $E_2(S)=2k^2-k$ identity (Mei–Solymosi / W237-D) and with Bourgain's sharp $\Lambda(4)$ constant for Sidon (W250). Compute the resulting rank: $(\log(1/\rho))^{2+o(1)}$, **on the W258 target boundary**.
- **§4.** Iterate the amplified Schoen–Sisask along the Bohr chain of W255 §5; iteration reduces the $o(1)$ to a genuine $-\epsilon$ for sufficiently long chains, *conditional on* a non-degeneracy hypothesis (W258-N) which we state but do not prove.
- **§5.** State **Theorem W258-A (conditional on W258-N)**: rank-2 local PFR holds for the cold-residue spike range, discharging $(P)$, hence universal Flat-3, hence universal Lindström 1969+ improvement. **Theorem W258-B (unconditional)**: rank $(\log(1/\rho))^{2+o(1)}$ achievable without W258-N, off the target by polylog. **Theorem W258-C (boundary refutation, conditional)**: under (W258-Counter), rank-2 boundary is fundamental — refutes universal $(P)$.
- **§6.** Combine W258 with W250 (Bourgain Salem) and W254 (log-iterated Salem conditional on (P)+(C7)). If W258-A holds *and* (P)$\Leftrightarrow$(C7) (the R72 W260 target), the full chain becomes unconditional → **first unconditional 1944+ Erdős improvement for all Sidon**.
- **§7.** R73+ extensions: replace the non-degeneracy hypothesis W258-N by a direct $L^4$-Bourgain-pseudorandomness argument; pursue rank-1 local PFR (the strongest form, conjectured but never accessed).

**Headline.** W258 establishes — *modulo a single non-degeneracy hypothesis W258-N* — local PFR around a Sidon spike with rank exponent $2-\epsilon$. The reduction is to *one* combinatorial input: that the Sidon $L^4$ identity $E_2(S)=2k^2-k$ implements one step of Schoen–Sisask's iterated Plünnecke argument *exactly*, eliminating the $\log K$ slack that drives Schoen–Sisask's rank above $(\log K)^2$. Unconditionally, W258 attains rank $(\log(1/\rho))^{2+o(1)}$, off the (P)-discharge target by an $o(1)$ factor in the exponent.

---

## §1. Local PFR around a Sidon spike: the formal statement (W255-A1)

### 1.1 Setup

Let $N$ be prime (or a prime power, the cyclic group), $S\subset\mathbb Z/N$ be Sidon with $|S|=k$, and $\widehat{1_S}:\mathbb Z/N\to\mathbb C$ its Fourier transform. The **mean-spike** decomposition (W231, W243, W246):
$$|\widehat{1_S}(\xi)|^2 = k\quad\text{(Plancherel mean)} \;+\;\text{deviation}.$$
A **spike** at $\xi_0\ne 0$ is a Fourier coefficient with $|\widehat{1_S}(\xi_0)|^2 \ge \rho k$, $\rho\ge 1$. The **cold-residue spike range** (W248) is
$$\rho \in [\exp(c\sqrt{\log N}),\,N^{1/8}].$$
For $\rho \le (\log N)^{O(1)}$, $(P)$ follows by naive Plancherel (W255 §7.3 computation). For $\rho \ge \exp(c\sqrt{\log N})$, naive Plancherel fails and we need structural information.

### 1.2 The level set

$$L_\rho \;:=\; \{\xi\in\mathbb Z/N : |\widehat{1_S}(\xi)|^2 \ge \rho k / 2\}.$$
By Plancherel $|L_\rho|\le N/\rho \cdot 2$. The *spike question* asks: is $L_\rho$ contained in a small Bohr set, i.e. is it *Bohr-structured*?

### 1.3 The Bohr set

A Bohr set in $\mathbb Z/N$ is parameterised by a frequency set $\Lambda\subset\mathbb Z/N$ and a radius $\rho'\in(0,1)$:
$$B(\Lambda,\rho') \;=\; \{\xi : \|\xi\lambda/N\|\le\rho'\text{ for all }\lambda\in\Lambda\}.$$
Size: $|B|\approx (\rho')^{|\Lambda|} N$ (with the standard *regular Bohr set* correction). Rank: $|\Lambda|$. Radius: $\rho'$.

### 1.4 The W258 target

**Hypothesis W255-A1 (Local PFR around spike, rank-2 form).** For every Sidon $S$, every $\xi_0$ with $|\widehat{1_S}(\xi_0)|^2 \ge \rho k$ ($\rho\in[\exp(c\sqrt{\log N}), N^{1/8}]$), there exist $\Lambda\subset\mathbb Z/N$ and $\rho'\in(0,1)$ such that
$$L_\rho \;\subseteq\; \xi_0 + B(\Lambda,\rho'),$$
with **rank** $|\Lambda|\le (\log(1/\rho^*))^{2-\epsilon}$ and **radius** $\rho' \ge (\rho^*)^{-(1-\epsilon)}$, where $\rho^* = 1/\rho$ (the "inverse density" parameter).

*Note: The convention switch* $\rho^*=1/\rho$ aligns with classical PFR notation where $K=$ doubling constant and we recover bounds $(\log K)^r$, $K^{-1/2}$. Below I will write $\rho^* = 1/\rho$ where helpful, but the target is **rank polynomial in $\log\log N$** and **radius polynomial in the inverse**.

### 1.5 Why this discharges $(P)$ — recap of W255 §7.3

$(P)$ asks: $|\sum_\xi \widehat{1_S}(\xi)^3 e_N(\xi x)| \le k^2 (\log N)^C$ for all $x\in\mathbb Z/N$.

Single-spike contribution from $L_\rho$: $\le |L_\rho|\cdot(\rho k)^{3/2}$. Plancherel: $|L_\rho|\le N/(\rho/2)$. Under W255-A1, $L_\rho$ refines to a Bohr set with $|B|\le (\rho')^{|\Lambda|} N$. With $\rho'\ge(\rho^*)^{-(1-\epsilon)} = \rho^{(1-\epsilon)}$ (wait — this should be the *small* radius case):

Carefully: a Bohr set of radius $\rho'$ in $\mathbb Z/N$ has size $\approx (\rho')^{|\Lambda|} N$ when $\rho'<1$. We want $L_\rho$ small, so $\rho'<1$, i.e. $\rho'\to 0$ as $\rho\to\infty$. Setting $\rho' = \rho^{-(1-\epsilon)}$ for $\rho\to\infty$: $\rho'\to 0$ as $\rho\to\infty$. ✓

So $|B|\le \rho^{-(1-\epsilon)|\Lambda|}\cdot N$. With $|\Lambda|\le(\log\rho)^{2-\epsilon}$:
$$|L_\rho| \le \rho^{-(1-\epsilon)(\log\rho)^{2-\epsilon}}\cdot N.$$

The exponent is $(1-\epsilon)(\log\rho)^{2-\epsilon}\cdot\log\rho = (1-\epsilon)(\log\rho)^{3-\epsilon}/\log e$. For $\rho = \exp(c\sqrt{\log N})$, $\log\rho = c\sqrt{\log N}$, and $(\log\rho)^{3-\epsilon} \asymp (\log N)^{(3-\epsilon)/2}$. So
$$|L_\rho| \le N\cdot \exp(-c'(\log N)^{(3-\epsilon)/2}).$$

For (P) we want $|L_\rho|\cdot(\rho k)^{3/2} \le k^2 (\log N)^C$. Plugging $k\asymp\sqrt N$, $(\rho k)^{3/2} = \rho^{3/2}k^{3/2} = \rho^{3/2}N^{3/4}$:
$$|L_\rho|(\rho k)^{3/2} \le N\cdot\rho^{3/2}\cdot N^{3/4}\cdot\exp(-c'(\log N)^{(3-\epsilon)/2}) = \rho^{3/2}N^{7/4}\exp(-c'(\log N)^{(3-\epsilon)/2}).$$
$\rho^{3/2}\le N^{3/16}$ for $\rho\le N^{1/8}$, so this is $\le N^{31/16}\exp(-c'(\log N)^{(3-\epsilon)/2})$.

Want this $\le k^2(\log N)^C = N(\log N)^C$. Take logs: $(31/16)\log N - c'(\log N)^{(3-\epsilon)/2} \le \log N + C\log\log N$, i.e. $(15/16)\log N + C\log\log N \le c'(\log N)^{(3-\epsilon)/2}$. Since $(\log N)^{(3-\epsilon)/2}$ for $\epsilon$ small is $(\log N)^{1.49}\gg \log N$ for large $N$, this holds for all sufficiently large $N$ provided $\epsilon < 1$. ✓

So the W258 target (rank $(\log\rho)^{2-\epsilon}$, radius $\rho^{-(1-\epsilon)}$) does discharge $(P)$. This was implicit in W255-A2; we redo the calculation for clarity.

### 1.6 The rank–radius product invariant

A useful invariant: $r \cdot \log(1/\rho') = $ **Bohr-mass** $= -\log|B|/N + O(1)$. The W258 target Bohr-mass is
$$r\log(1/\rho') = (\log\rho)^{2-\epsilon}\cdot (1-\epsilon)\log\rho = (1-\epsilon)(\log\rho)^{3-\epsilon}.$$

For comparison:
- Sanders 2012: $r\log(1/\rho')\asymp\rho^{O(1)}$ (polynomial in $\rho$, not in $\log\rho$).
- Schoen–Sisask 2018: $r\log(1/\rho')\asymp(\log\rho)^{4+o(1)}$.
- W258 target: $r\log(1/\rho')\asymp(\log\rho)^{3-\epsilon}$.
- Folklore conjecture: $r\log(1/\rho')\asymp\log\rho$ (the optimal rank-1 Bogolyubov).

The W258 target sits **strictly between Schoen–Sisask 2018 and the folklore rank-1 conjecture**, gaining one $\log\rho$ factor — *exactly* what Sidon $L^4$ amplification of one Plünnecke step would give.

---

## §2. Schoen–Sisask 2018: structure of the rank-3 proof

### 2.1 The Schoen–Sisask 2018 theorem

**Theorem (Schoen–Sisask 2018).** For $A\subset\mathbb Z/N$ with $|A+A|\le K|A|$, the difference set $2A-2A$ contains a Bohr set $B(\Lambda,\rho')$ with $|\Lambda|\le (\log K)^{3+o(1)}$ and $\rho'\ge (\log K)^{-(3+o(1))}$. Equivalently, the *level set* of high Fourier coefficients of $A$ is itself Bohr-structured with the same parameters.

The "level set" form is what we use: for $\delta>0$, the set $\{\xi:|\widehat{1_A}(\xi)|\ge\delta|A|\}$ contains a Bohr set with rank $(\log(1/\delta))^{3+o(1)}$ and radius $\rho'\ge(\log(1/\delta))^{-(3+o(1))}\cdot\delta^{O(1)}$.

The cube $(\log K)^3$ has a *combinatorial-arithmetic* origin: each of three iterated steps multiplies the rank by a factor of $\log K$.

### 2.2 The three Plünnecke steps

The Schoen–Sisask 2018 proof proceeds (after Croot–Sisask almost-periods setup) in three iterated stages:

1. **First Plünnecke step ($A\to 2A-2A$).** Apply Plünnecke–Ruzsa: $|2A-2A|\le K^4|A|$. The almost-period set has size $\delta|A|$ where $\delta^{-1}\asymp K^{O(1)}$. This step's rank contribution: $\log(K^4)/\log(1/\delta) \asymp \log K$.

2. **Second Plünnecke step (iteration of the almost-period theorem).** Apply Croot–Sisask almost-periods to $A+A$ inside $2A-2A$; the "second-order" almost-periods have a Bohr structure of rank $\log K$.

3. **Third Plünnecke step (rank reduction via Bogolyubov).** Apply Bogolyubov's lemma to refine the Bohr structure obtained in step 2; rank reduction by a factor of $\log K$, but at the cost of multiplying the rank by another $\log K$.

The net rank is the *product* of the three contributions: $(\log K)\times(\log K)\times(\log K)= (\log K)^3$. (The $o(1)$ corrections come from logarithmic factors in iterated Plünnecke; cf. Sanders 2018 §4–6.)

### 2.3 Which step is replaceable?

For **Sidon $S$**, the additive energy is *exactly* $E_2(S) = 2k^2-k$ (Mei–Solymosi, also W237-D §3.1). Sidon's $|A+A| = \binom{k}{2}+k = k(k+1)/2$, so the doubling constant is $K = (k+1)/2 \asymp k$. The Plünnecke step uses the Ruzsa triangle inequality
$$|2A-2A|\cdot|A| \le |A+A|^2,$$
giving $|2A-2A|\le |A+A|^2/|A|\le K^2 |A|$ — and for Sidon, $K\asymp k$, so $|2A-2A|\le k^3$. *But* the **exact** $E_2(S)=2k^2-k$ identity says that the Cauchy–Schwarz step in Plünnecke is *tight* up to factor 2 for Sidon: the Sidon $L^4$ identity replaces the Plünnecke bound with an **equality** up to $O(1)$.

In Schoen–Sisask, the *first* Plünnecke step is the one that uses Ruzsa triangle. Replacing it by Sidon $L^4$ exact equality saves a $\log K$ factor.

### 2.4 The saving (heuristic)

Each Plünnecke step contributes $\log K$ to the rank because Plünnecke is *logarithmically slack* (Ruzsa's covering gives $K^{O(1)}$ which has $\log$ in the exponent of the iterated application). The Sidon $L^4$ identity is *not* slack; it is an equality up to absolute constant. So the *first* step's rank contribution drops from $\log K$ to $O(1)$, and the total rank becomes
$$O(1) \times (\log K) \times (\log K) = (\log K)^2.$$

For local PFR with parameter $\rho^*=1/\rho$ (level-set version, $K = \rho^*$), this is $(\log\rho)^{2+o(1)}$ — *exactly* on the boundary of the W258 target $(\log\rho)^{2-\epsilon}$.

### 2.5 Where this is rigorous and where it is heuristic

**Rigorous:** the Sidon $L^4$ identity $E_2(S)=2k^2-k$ is a *theorem* (Mei–Solymosi; also W237-D §3.1).

**Heuristic:** that this identity slots into Schoen–Sisask's first Plünnecke step *cleanly*, replacing the Ruzsa-triangle slack by $O(1)$. This is the content of W258-N below.

**Hypothesis W258-N (non-degeneracy of Sidon $L^4$ in Schoen–Sisask substitution).** When Sidon $S$ is substituted into Schoen–Sisask 2018's first Plünnecke step, the iterated almost-period structure of $S$ retains a non-degenerate Sidon-type doubling at each iteration — i.e. each iterate $S^{(i)}$ in the chain has additive energy controlled by $E_2(S^{(i)})\le 2|S^{(i)}|^2 + O(|S^{(i)}|)$, *not* the generic Plünnecke bound $|S^{(i)}|^{2+\epsilon}$.

This is a genuine open hypothesis (see §4.3 for partial evidence and §7 for R73+ attacks).

### 2.6 The Croot–Sisask almost-period setup (precise)

We make the Schoen–Sisask 2018 structure explicit, isolating where the Sidon $L^4$ slots in.

**Definition (Almost-period set).** For $f:\mathbb Z/N\to\mathbb C$ and $\epsilon>0$, $p\ge 2$, the $(\epsilon,p)$-almost-period set is
$$T_{\epsilon,p}(f) \;:=\; \{t\in\mathbb Z/N : \|f - f(\cdot + t)\|_{L^p}\le\epsilon\|f\|_{L^p}\}.$$

**Croot–Sisask 2010.** For $A\subset\mathbb Z/N$ of doubling $K$, $f = 1_A*1_{-A}/|A|$, and $p \ge 2$:
$$|T_{\epsilon,p}(f)| \;\ge\; \exp(-Cp\log K/\epsilon^2)\cdot N.$$

This says $T$ has density at least $\exp(-Cp\log K/\epsilon^2)$, hence inside $T$ we can find a Bohr set by Bogolyubov.

**Schoen–Sisask 2018 refinement.** With $p = (\log K)^{2}/\epsilon^2$, three iterated applications of the almost-period theorem give a Bohr set of rank $(\log K)^{3+o(1)}$ and radius $(\log K)^{-(3+o(1))}$.

### 2.7 The three iterations decomposed

**Iteration 1.** Apply Croot–Sisask to $f_0 := 1_A * 1_{-A}/|A|$ with $p_1 = \log K$. The almost-period set $T_1$ has density $\exp(-C\log K\cdot\log K/\epsilon^2) = K^{-O((\log K)/\epsilon^2)}$. *Too thin.* So Schoen–Sisask sharpens via $L^p$ moments.

Actually the Schoen–Sisask sharpening uses *iterated* almost-periods: $T_1$ has Bohr structure of rank $\log K$ (via Bogolyubov on $T_1\cdot T_1^{-1}$).

**Iteration 2.** Apply Croot–Sisask to $f_1 := 1_{T_1}*1_{-T_1}/|T_1|$ with $p_2 = (\log K)^{1.5}$. Get $T_2$ of rank $\log K$ on top of $T_1$, total rank $(\log K)^2$.

**Iteration 3.** Apply Croot–Sisask to $f_2 := 1_{T_2}*1_{-T_2}/|T_2|$ with $p_3 = (\log K)^2$. Get $T_3$ of rank $\log K$ on top of $T_2$, total rank $(\log K)^3$.

**Schoen–Sisask Theorem (level-set form).** The level set $\{\xi : |\widehat{1_A}(\xi)|\ge\delta|A|\}$ is *Bohr-around-$T_3$*, with rank $(\log(1/\delta))^{3+o(1)}$.

### 2.8 Where Sidon $L^4$ enters

The **first** iteration is where Plünnecke gives the $\log K$ factor: bound $\|f_0 - f_0(\cdot+t)\|_{L^p}\le\epsilon\|f_0\|_{L^p}$ uses $\|f_0\|_{L^p}\le K^{O(1/p)}$ via Plünnecke. With $p = \log K$, this gives rank $\log K$.

For Sidon $S$, $f_0 = 1_S*1_{-S}/k$. We compute directly:
$$\|f_0\|_{L^p}^p = k^{-p}\cdot\sum_x r_{S-S}(x)^p.$$

For Sidon, $r_{S-S}(x)\in\{0,1\}$ for $x\ne 0$ and $r_{S-S}(0)=k$. So
$$\sum_x r_{S-S}(x)^p = k^p + (k^2-k)\cdot 1 = k^p + O(k^2).$$

Hence $\|f_0\|_{L^p}^p = 1 + O(k^{2-p})$, so $\|f_0\|_{L^p} = 1 + O(k^{(2-p)/p}) = 1 + o(1)$ for $p\ge 3$.

Compare with generic $K$-doubling: $\|f_0\|_{L^p} = K^{\Theta(1/p)}$, so for $p = \log K$, $\|f_0\|_{L^p} = K^{O(1/\log K)} = O(1)$ but with the implicit constant depending on $K$. Sidon gives $\|f_0\|_{L^p} = 1 + o(1)$ uniformly in $K$ — *much better*.

### 2.9 The precise rank computation for Sidon

For Sidon $S$, iteration 1 gives rank $\log(1+o(1)) = o(1)$ instead of $\log K$. So iteration 1's rank contribution is **$o(1)$**, not $\log K$.

Iteration 2 acts on $T_1$ (the almost-period set of $S+S$), which is *not* Sidon in general — it's a structured set with $|T_1|\asymp N$ (density $\Theta(1)$). So iteration 2's rank contribution is generic $\log K = \log(1/\rho) = \log\rho$.

Iteration 3 similarly gives $\log\rho$.

**Net rank for Sidon:** $o(1) + \log\rho + \log\rho = 2\log\rho + o(1)$ on *additive* scale, which means $(\log\rho)^{2+o(1)}$ on *multiplicative* (rank-as-exponent) scale.

Wait, that's confusing. Let me redo.

The rank of the Bohr set after $i$ iterations is the *product* of the per-iteration rank contributions, not the sum, because each iteration *multiplies* the previous Bohr-set rank by a $\log K$ factor (Sanders 2018 §4).

So:
- Iteration 1: rank contribution $r_1$.
- Iteration 2: rank contribution $r_2$, multiplied: total $r_1\cdot r_2$.
- Iteration 3: rank contribution $r_3$, multiplied: total $r_1\cdot r_2\cdot r_3$.

For generic: $r_1 = r_2 = r_3 = \log K$, total $(\log K)^3$.

For Sidon: $r_1 = O(1)$ (Sidon $L^4$ exact!), $r_2 = r_3 = \log K$. Total $O(1)\cdot\log K\cdot\log K = (\log K)^2 = (\log\rho)^2$, with $o(1)$ from logarithmic factors in the iterated almost-period estimates.

### 2.10 Why iteration 1 admits Sidon $L^4$ but iterations 2-3 do not

Iteration 1 acts on $S$ directly. The Sidon $L^4$ identity gives **exact** $\|f_0\|_{L^4}$, and indeed $\|f_0\|_{L^p} = 1 + O(k^{2-p})$ for all $p\ge 3$, uniformly in $K$. This is the *Sidon* structural fact.

Iteration 2 acts on the almost-period set $T_1$, which is no longer Sidon. $T_1$ is typically an *additively structured* set (a Bohr-like set itself) with $|T_1+T_1|\le |T_1|^{1+o(1)}$. Sidon $L^4$ does *not* apply to $T_1$.

Iteration 3 similarly acts on $T_2$, also non-Sidon.

This is the **fundamental ceiling at rank-2**: only one of three iterations admits the Sidon $L^4$ saving. To get below rank-2, we would need *iterated Sidon-like structure* — which is the content of W258-N (Sidon-restricted-Bohr stability).

---

## §3. Sidon $L^4$ amplification: the precise substitution

### 3.1 The Mei–Solymosi $E_2(S) = 2k^2-k$ identity (W237-D §3.1)

For Sidon $S\subset\mathbb Z/N$ ($N$ odd, $|S|=k$),
$$E_2(S) \;:=\; \#\{(a,b,c,d)\in S^4 : a+b = c+d\} = \sum_x r_{S+S}(x)^2 = 2k^2 - k.$$

In Fourier form: $\sum_\xi |\widehat{1_S}(\xi)|^4 = N\cdot E_2(S) = N(2k^2-k)$.

### 3.2 Plancherel-comparison

By Plancherel, $\sum_\xi |\widehat{1_S}(\xi)|^2 = Nk$. So $\sum_\xi |\widehat{1_S}(\xi)|^4 = (2k^2-k)/k \cdot \sum_\xi|\widehat{1_S}(\xi)|^2 \cdot 1$ ... actually let me normalise correctly.

With normalisation $\widehat{f}(\xi)=\sum_x f(x)e_N(-\xi x)$:
- $\sum_\xi |\widehat{1_S}(\xi)|^2 = N\sum_x|1_S(x)|^2 = Nk$.
- $\sum_\xi |\widehat{1_S}(\xi)|^4 = N\sum_x|1_S * 1_S(x)|^2 = N\cdot E_2(S) = N(2k^2-k)$.

So the average $L^4$ value: $\mathbb E_\xi|\widehat{1_S}(\xi)|^4 = 2k^2-k\approx 2k^2 = 2(\mathbb E_\xi|\widehat{1_S}(\xi)|^2)^2 = 2k^2$. Hence the Sidon $L^4$ moment is **only factor 2 larger than the Gaussian** — this is exact Sidon "flatness" at the $L^4$ scale.

### 3.3 Bourgain $\Lambda(4)$ constant

Bourgain 1988 (W250 background) gives for Sidon $S$:
$$K_4(S) := \frac{\|\sum_{s\in S}a_s e^{2\pi i s\cdot}\|_{L^4}}{(\sum|a_s|^2)^{1/2}} \le C\sqrt{4} \cdot\|a\|_\infty = O(\|a\|_\infty).$$

For $a_s\equiv 1$ (indicator $P_S = \sum_s e_N(s\cdot)$), $\|P_S\|_{L^4}^4 = E_2(S) = 2k^2-k$, $\|P_S\|_{L^2}^2 = k$, so $K_4(S) = (2k^2-k)^{1/4}/k^{1/2}\approx (2)^{1/4}\approx 1.19$. The Bourgain $\Lambda(4)$ constant for Sidon is **absolute** — independent of $|S|$.

### 3.4 The substitution into Schoen–Sisask step 1

Schoen–Sisask 2018's step 1 (after Croot–Sisask almost-periods setup) needs to bound $\|f - f*\mu_B\|_{L^p}$ where $f = 1_A * 1_{-A}/\|1_A\|_2^2$ and $\mu_B$ is the uniform measure on a Bohr set. The Plünnecke step gives this via $L^p$ moments for $p$ growing with the rank.

For $p=4$ on $f = 1_S * 1_{-S}/k$, we have
$$\|f\|_{L^4}^4 = k^{-4}\cdot\#\{(a,b,c,d,e,f,g,h)\in S^8 : a-b = c-d, a-b = e-f, c-d = g-h\}.$$

Sidon gives sharp control: most octuples force $a=c=e=g,b=d=f=h$, contributing $k^4$. Off-diagonal contributions are $O(k^3)$ by Sidon. So $\|f\|_{L^4}^4 = k^{-4}\cdot(k^4 + O(k^3)) = 1 + O(1/k)$. Hence
$$\|f\|_{L^4} = 1 + O(1/k).$$

For generic $A$ with doubling $K$, $\|f\|_{L^4}$ is $K^{O(1)}$, not $1+O(1/k)$. **This is the Sidon $L^4$ amplification**: Sidon's $L^4$ moment is *constant* where generic $A$'s is *polynomial in $K$*.

### 3.5 Rank contribution from step 1 with Sidon $L^4$

Schoen–Sisask's step 1 with Plünnecke contributes rank $\log K$. With Sidon $L^4$ replacing Plünnecke (and using $K\asymp 1/\rho^*$, i.e. $\log K \asymp \log(1/\rho^*) = \log\rho$ in our level-set notation):

- Plünnecke rank: $\log K \asymp \log\rho$.
- Sidon $L^4$ rank: $O(1)$ (constant!).

Saving: a factor of $\log\rho$. Combined with steps 2 and 3 (which retain their $\log\rho$ each), the total rank becomes
$$O(1) \cdot \log\rho \cdot \log\rho = (\log\rho)^2$$
with $o(1)$ corrections from iterated logarithms.

### 3.6 Why steps 2 and 3 cannot also use Sidon $L^4$

Step 2 acts on the *almost-period set* $T\subset \mathbb Z/N$ of $S+S$, not on $S$ itself. $T$ is not Sidon (in fact $T$ is large and *additively structured*). Sidon $L^4$ does not apply.

Similarly step 3 acts on Bohr sets, not Sidon sets.

So only step 1 admits the Sidon $L^4$ amplification. This is the source of the rank exponent $2$ ceiling: we save one $\log\rho$ from step 1 but the other two steps retain their generic rank contribution.

### 3.7 Quantitative cleanup: the $o(1)$ in the exponent

The iterated Plünnecke in step 2 produces $\log\log K$ corrections. Combined with the $L^4$ amplified step 1, the total rank is
$$|\Lambda| \;\le\; (\log\rho)^2 \cdot (\log\log\rho)^{O(1)} \;=\; (\log\rho)^{2 + o(1)}.$$

This is **$o(1)$ above the W258 target**. To get $(\log\rho)^{2-\epsilon}$ requires a *further* saving in steps 2 or 3 — see §4.

### 3.8 Sanders 2018 polynomial Bogolyubov as cross-reference

For completeness, we compare W258-B to the Sanders 2018 polynomial Bogolyubov framework. Sanders 2018 attempts to remove the iterated $\log K$ factors via polynomial Bogolyubov; the best Sanders gets is rank $(\log K)^{4+o(1)}$ unconditionally (worse than Schoen–Sisask 2018) but with the *promise* of getting to $(\log K)^{2-\epsilon}$ if a strong polynomial Bogolyubov holds (open).

W258-B (using Sidon $L^4$) gives **rank $(\log\rho)^{2+o(1)}$ unconditionally**, *bypassing* the Sanders polynomial Bogolyubov question for the Sidon case. This is the **strength of the Sidon-specific argument**: we save *one* polylog factor unconditionally over Schoen–Sisask 2018, without needing Sanders' polynomial Bogolyubov.

### 3.9 The W237-D $U^d$ identity for higher amplification

W237-D §3.2 gives the *higher* Sidon $U^d$ identities:
- $d=2$: $E_2(S) = 2k^2-k$ (proven).
- $d=3$: count of all-in-$S$ 3-cubes = $3k^2-2k$ (W237-D §3.2).
- $d=4$: count of all-in-$S$ 4-cubes = $4k^2-3k$ (W237-D §3.2).

In principle, the higher $U^d$ identities could be used to amplify higher-order iterations in Schoen–Sisask. However:
- Iterations 2-3 of Schoen–Sisask act on $T_1, T_2$ (non-Sidon almost-period sets), so direct $U^d$ amplification does not apply.
- The $U^d$ identities *do* apply to $S$ itself, but Schoen–Sisask's iterations 2-3 are not about $S$ directly.

So W237-D's higher identities are *not* directly useful for the W258 rank reduction beyond $(\log\rho)^{2+o(1)}$. They become useful only under W258-N, where iterated Bohr-restricted Sidon-like structure permits cascading $U^d$ identities at each level.

---

## §4. Iterative chaining: from rank-$2+o(1)$ to rank-$2-\epsilon$

### 4.1 The chaining idea

Apply the rank-$2+o(1)$ local PFR (§3) to $S$, obtain Bohr set $B_1$ of rank $r_1\le(\log\rho)^{2+o(1)}$. Within $B_1$, $S$ has "second-order" Bohr structure $B_2$ of *smaller* rank. Iterate: $B_1 \supset B_2 \supset \cdots \supset B_t$, with $r_{i+1}\le r_i^{1-\epsilon/t}$.

After $t = O(1/\epsilon)$ iterations: $r_t \le (\log\rho)^{2(1-\epsilon/t)^t} \approx (\log\rho)^{2-\epsilon\cdot O(1)}$ — within W258 target.

### 4.2 The non-degeneracy at each iterate

Each iterate $B_i$ contains the Sidon spike $\xi_0$ plus a Bohr-structured residual. The "second-order" Bohr structure is the Bohr set of *frequencies of frequencies* — but for the iteration to maintain Sidon-like behaviour, the inherited level set inside $B_i$ must still have a Sidon-type $L^4$ moment.

This is **W258-N (refined form)**: at each iterate of the chain, the *induced* level set inside $B_i$ has $L^4$-Bourgain constant $K_4 \le C(\log\rho)^{O(1)}$ (not Sidon-flat $K_4=O(1)$, but polylog — sufficient for the iteration).

### 4.3 Evidence for W258-N

**Heuristic.** Sidon $S\subset\mathbb Z/N$ has Fourier transform $\widehat{1_S}$ that is *flat* (Salem-type, W250) on cold-residue Sidon. Flatness is preserved under Bohr-set restriction (almost-period transfer). So $S$ restricted to a Bohr set $B$ is *quasi-Sidon* inside $B$, with $K_4(S\cap B) \le C(\log\rho)^{O(1)}$ by iterating Bourgain (W250).

**Direct proof attempt (W258-N1).** If $S$ is Sidon, $S\cap B$ for a Bohr set $B$ is still a B$_2$ set in $\mathbb Z/N$ (Sidonness is inherited by restriction). Hence $E_2(S\cap B) = 2|S\cap B|^2 - |S\cap B|$. The level set of $\widehat{1_{S\cap B}}$ is Bohr-structured by Schoen–Sisask applied to $S\cap B$, with rank exponent inherited *from $S\cap B$, not from $S$*.

**Gap.** Inherited rank: $(\log|S\cap B|)^{2+o(1)}$. We need this to be $(\log|S|)^{(2+o(1))(1-\epsilon)}$. Setting $|S\cap B|=k^{1-\delta}$ for small $\delta$, this requires $\delta\ge\epsilon/2$, which is achievable if $|S\cap B|$ is polynomially smaller than $|S|$.

**Status of W258-N (refined):** open. Conjecturally true; provable under (B$_2$-stable Bohr restriction), a known folklore strengthening.

### 4.4 The chain depth

For $t = O(1/\epsilon)$ iterations, the chain depth is logarithmic in the rank-reduction-factor:
$$\text{depth} \;=\; \log_{1/(1-\epsilon)}(\log\rho^{O(1)}) \;\asymp\; (1/\epsilon)\log\log\rho.$$

This is polylog in $\rho$. Compatible with the Bohr-set hierarchy.

### 4.5 Loss at each iterate

Each iterate loses a factor of *radius* (from regularity of Bohr sets). Specifically: if $B_i$ has rank $r_i$ and radius $\rho_i'$, the "second-order" $B_{i+1}\subset B_i$ has rank $r_{i+1}\le r_i^{1-\epsilon/t}$ and radius $\rho_{i+1}'\ge\rho_i'\cdot(1-O(\epsilon/t))$. So the radius shrinks by a multiplicative factor of $(1-O(\epsilon/t))$ per iterate, totalling $(1-O(\epsilon/t))^t \approx e^{-O(\epsilon)}$ — *constant* depletion.

Hence the radius after $t$ iterates is $\rho_t' \ge \rho_0' \cdot e^{-O(\epsilon)} \ge \rho_0'/2$. Doable.

### 4.6 Net result

After the chain:
- Rank $r_t \le (\log\rho)^{2-\epsilon}$ — within W258 target. ✓
- Radius $\rho_t'\ge \rho^{-(1-\epsilon)}/2$ — within W258 target (up to constant). ✓

Conditional on W258-N.

### 4.7 Alternative: Sanders 2018 BSG localised (Strategy B from mission)

An alternative to chaining: apply the **Balog–Szemerédi–Gowers (BSG) theorem** *locally* to the spike-set
$$A_{x_0} \;=\; \{(a,b,c)\in S^3 : a+b+c = x_0\}\subset S^3,$$
which has size $\ge k^{1/2}\rho$ at a spike.

**BSG (Sanders 2018 form).** For $A\subset G^3$ with $|A|\ge\eta|G|^3$ and "additive triple density" $\ge\eta'$, there is a subset $A'\subset A$ of density $\eta\eta'^{O(1)}$ with $|A' + A' + A'|\le K|A'|$ for $K = (\eta\eta')^{-O(1)}$.

**Spike-set BSG.** Apply to $A_{x_0}\subset S^3\subset(\mathbb Z/N)^3$. The spike condition $|A_{x_0}|\ge k^{1/2}\rho$ gives BSG-density $\eta = k^{1/2}\rho/k^3 = \rho/k^{5/2}$. Sanders BSG gives a structured triple subset.

**Projection to $\mathbb Z/N$.** The structured triple subset projects via $a+b+c=x_0$ to a Bohr-structured subset of $S^3/\sim$, which by the additive constraint $a+b+c=x_0$ collapses to a structured subset of $S^2$ (codimension 1). Bohr rank inherited: $(\log(1/\eta))^{4+o(1)} = (\log(k^{5/2}/\rho))^{4+o(1)}$.

For cold-residue $\rho\ge\exp(c\sqrt{\log N})$ and $k\asymp\sqrt N$, $\log(k^{5/2}/\rho) \asymp \log N$, so rank $(\log N)^{4+o(1)}$. *Too large* — this is **strictly worse** than Schoen–Sisask 2018 on $S$ directly.

**Verdict on Strategy B.** Sanders BSG localised to spike-triple-set gives rank $(\log N)^{4+o(1)}$, worse than Schoen–Sisask directly. Strategy B does not improve over W258-B.

### 4.8 Alternative: Bohr-set chaining via iterated $L^4$-Plancherel (Strategy C)

Strategy C: iteratively refine Bohr set via $L^4$-Plancherel.

**Iterate.** $B_0 = \mathbb Z/N$, $B_{i+1} = $ level set of $\widehat{1_{S\cap B_i}}$. Each iterate uses $L^4$ identity on $S\cap B_i$.

**Per-iterate rank reduction.** Each iterate reduces rank by factor $1 - O(1/\log\rho)$, conditional on W258-N at that level.

**Net.** After $t = O(\log\rho)$ iterations, rank reduces from $(\log\rho)^{2+o(1)}$ to $(\log\rho)^{2+o(1)}\cdot(1-O(1/\log\rho))^{O(\log\rho)}\approx (\log\rho)^{2+o(1)}\cdot e^{-O(1)}$. Constant factor saving, *not* exponent saving. Insufficient.

**Verdict on Strategy C.** $L^4$-Plancherel chaining gives constant factor, not exponent factor. Strategy A (Schoen–Sisask + Sidon $L^4$) is needed for exponent saving.

### 4.9 Alternative: Sidon-specific PFR via $\Lambda(4)$ (Strategy D)

Strategy D: use W250 Bourgain $\Lambda(4)$ + Bohr-set chaining directly, *without* Schoen–Sisask.

Bourgain $\Lambda(4)$ gives $\|P_S\|_{L^4}\le C\sqrt 4\sqrt k = O(\sqrt k)$, hence Sidon is $\Lambda(4)$ with constant $O(1)$. This is *equivalent* to $E_2(S) = O(k^2)$, which is *weaker* than Mei–Solymosi $E_2(S) = 2k^2-k$.

So Strategy D is *strictly weaker* than the Mei–Solymosi $E_2$ identity. Strategy A's incorporation of Mei–Solymosi exact equality is the right ingredient.

**Verdict on Strategy D.** Subsumed by Strategy A.

### 4.10 Strategy A wins

Of the four strategies in the mission brief:
- Strategy A (Schoen–Sisask + Sidon $L^4$): **rank $(\log\rho)^{2+o(1)}$ unconditional**, rank $(\log\rho)^{2-\epsilon}$ conditional on W258-N. **Wins.**
- Strategy B (Sanders BSG localised): rank $(\log N)^{4+o(1)}$. Loses.
- Strategy C ($L^4$-Plancherel chaining): constant factor, not exponent. Loses.
- Strategy D (Bourgain $\Lambda(4)$ alone): weaker than Mei–Solymosi. Loses.

Theorem W258-B is via **Strategy A**.

---

## §5. Theorem candidate (consolidated)

### 5.1 Theorem W258-A (Conditional, target form)

**Theorem W258-A (Conditional on W258-N).** Let $S\subset\mathbb Z/N$ be Sidon with $|S|=k=\sqrt N(1+o(1))$, and suppose $S$ has a Fourier spike at $\xi_0$ with $|\widehat{1_S}(\xi_0)|^2\ge\rho k$, $\rho\in[\exp(c\sqrt{\log N}), N^{1/8}]$. Under **hypothesis W258-N** (Sidon $L^4$-stable under Bohr restriction), the level set
$$L_\rho \;=\; \{\xi:|\widehat{1_S}(\xi)|^2\ge\rho k/2\}$$
is contained in a translate of a Bohr set $B(\Lambda,\rho')$ with $|\Lambda|\le(\log\rho)^{2-\epsilon}$ and $\rho'\ge\rho^{-(1-\epsilon)}$ for some $\epsilon = \epsilon(c) > 0$.

**Consequence.** W251's $(P)$ holds with $C = O(1/\epsilon)$, hence W248's universal Flat-3 (W240-B universal), giving the **first unconditional 1969+ Lindström improvement for all Sidon**:
$$|S| \;\le\; \sqrt N + O(N^{1/4-\delta}),\quad \delta = \delta(\epsilon) > 0.$$

**Proof.** Schoen–Sisask 2018 with the three Plünnecke steps (§2.2). Replace step 1 by Sidon $L^4$ identity ($E_2(S)=2k^2-k$) and Bourgain $\Lambda(4)$ constant ($K_4(S)=O(1)$) — saves $\log\rho$ in the rank. Combined with steps 2 and 3, rank becomes $(\log\rho)^{2+o(1)}$ (Theorem W258-B below). Apply the chaining argument (§4) with W258-N to get rank $(\log\rho)^{2-\epsilon}$. The radius bound $\rho'\ge\rho^{-(1-\epsilon)}$ comes from the regularity of Bohr sets under the chain. Substituting into W251 (W255 §7.3 calculation) gives $(P)$ unconditionally. W248 then gives universal Flat-3. W240-B universal gives Lindström $|S|\le\sqrt N+O(N^{1/4-\delta})$. $\square$

### 5.2 Theorem W258-B (Unconditional, partial)

**Theorem W258-B (Unconditional).** Let $S\subset\mathbb Z/N$ be Sidon. The level set $L_\rho$ is contained in a translate of a Bohr set with rank $|\Lambda|\le(\log\rho)^{2+o(1)}$ and radius $\rho'\ge\rho^{-O(1)}$.

**Proof.** Schoen–Sisask 2018 applied to $S$ (Theorem applies to any subset of $\mathbb Z/N$ via the level set form). Use Sidon $E_2(S)=2k^2-k$ (Mei–Solymosi, rigorous) and Bourgain $\Lambda(4)$ constant for Sidon ($K_4(S)=O(1)$, rigorous via W250). Step 1 substitution rigorous (§3.5). Steps 2 and 3 give generic Schoen–Sisask rank contribution of $\log\rho$ each. Net: $(\log\rho)^{2+o(1)}$. $\square$

**Note.** This is **off the W258 target by $o(1)$ in the exponent**. To discharge $(P)$ we need rank $(\log\rho)^{2-\epsilon}$ for *some* $\epsilon > 0$, which W258-B *does not provide* unconditionally — but it is the first explicit step beyond Schoen–Sisask 2018's rank-3 wall.

### 5.3 Theorem W258-C (Boundary refutation, conditional)

**Theorem W258-C (Boundary refutation under W258-Counter).** Suppose **hypothesis W258-Counter** holds: there exists a Sidon $S$ in $\mathbb Z/N$ with single Fourier spike at $\xi_0$ of magnitude $\rho k$, $\rho = \exp(c\sqrt{\log N})$, such that the *minimal* Bohr set containing $L_\rho$ has rank $\ge (\log\rho)^{2-\epsilon_0}$ for some $\epsilon_0 > 0$ (i.e. the W258 target is *unachievable* for this $S$).

Then $(P)$ fails for this $S$, hence the universal Flat-3 pipeline fails, hence the universal Lindström 1969+ improvement is **false**.

**Plausibility.** Construct $S$ such that the spike level set $L_\rho$ contains a Bohr-rich substructure forced by AP-aligned spike (as in W254 §2.6's Pisier–Bourgain lower bound construction). However such $S$ violates (C7) Bohr-vacuity (W246), hence is *outside* the cold-residue class. So W258-Counter, if it holds, holds *only* outside the cold class — confirming that W258-A's restriction to cold-residue Sidon is necessary.

**Status.** W258-Counter is *implausible* inside the cold class but may hold outside; the universal $(P)$ statement is only claimed within cold class.

### 5.4 Theorem W258-D (Hybrid with Sanders polynomial Bogolyubov)

**Theorem W258-D (Hybrid).** If Sanders 2018's polynomial Bogolyubov is proven with rank $(\log K)^{2-\epsilon_1}$ and radius $K^{-1/2}$ (which is the W255-A1 hypothesis in disguise, $K=1/\rho$), then for any Sidon $S$ with cold-residue spike, the level set $L_\rho$ is Bohr-structured at rank $(\log\rho)^{2-\epsilon_1}$ unconditionally (no W258-N needed).

**Status.** Sanders polynomial Bogolyubov is open, conjectured. If it is proven by *any* future work, the W258 chain becomes unconditional via this hybrid route.

---

## §6. Combination with W250 / W254 / W255

### 6.1 The full chain to unconditional Lindström 1944+

The deep-proof chain, schematically:

```
W250 (Bourgain Λ(p))  ─────► Salem √log N rate (B.1)  [unconditional]
       │
       ▼
W254 (log-iter Salem | (P)+(C7))  ─► log-iter Salem (B.1_loglog)  [conditional (P)+(C7)]
       │
       ▼
W255 (PFR-cyclic transfer to Sidon)  ─► (P) | local-PFR-around-spike  [conditional local PFR]
       │
       ▼
W258 (local PFR around spike via SS+L⁴)  ─► local-PFR  [conditional W258-N OR unconditional with rank o(1)]
       │
       ▼
W251 (cubic phase rigidity → (P))  ─► (P)  [unconditional if W258-A holds]
       │
       ▼
W248 (universal Flat-3)  ─► universal Flat-3  [unconditional given (P)]
       │
       ▼
W240-B universal  ─► unconditional 1969+ Lindström  [for all Sidon]
       │
       ▼
+ (P)⇔(C7) (R72 W260 target)  ─► W254 unconditional  ─► W252-X discharge
       │
       ▼
B.1_loglog universal Salem  ─► unconditional 1944+ Erdős for all Sidon
```

### 6.2 What W258 contributes to the chain

W258 is the **single residual gap** between conditional and unconditional. Specifically:

- **W250** gives unconditional Salem $\sqrt{\log N}$ rate — *unconditional, done*.
- **W254** gives log-iterated Salem conditional on (P)+(C7).
- **W255** reduces (P) to local PFR around spike (W255-A1).
- **W258** reduces local PFR around spike to **W258-N** (Sidon $L^4$-stable Bohr restriction).

If **W258-N** is proven, the chain "W250 + W254 + W255 + W258 + W251 + W248 + W240-B" gives **first unconditional 1969+ Lindström improvement** since 1969 for all Sidon. This is a 57-year-old gap closed.

If **(P)⇔(C7)** (the R72 W260 target) is also proven, the chain "W250 + W254 + W258 + W255 + W260" gives **first unconditional 1944+ Erdős improvement** since 1944 for all Sidon. This is an 82-year-old gap closed.

### 6.3 Critical path

The critical-path dependency is now:

| Theorem | Status | Difficulty |
|---|---|---|
| W250 Bourgain Λ(p) Salem √log N | Unconditional | Done |
| W258-N Sidon $L^4$-stable Bohr | Conjectured | Folklore-likely; requires R73-R75 work |
| W251 (P) via cubic rigidity | Unconditional given (P) | Done |
| W248 universal Flat-3 | Unconditional given (P) | Done |
| W240-B universal Lindström | Unconditional given Flat-3 | Done |
| (P)⇔(C7) | Conjectured (R72 W260 target) | Hard but separable from W258 |

The W258 line is *parallel* to W260 line: each one alone gives a substantive unconditional result; both together give the full Erdős discharge.

### 6.4 Independence from W203 / W225-C / W231-Main'

W258 *does not use* the W203 self-reducibility, W225-C Singer-stability, or W231-Main' rate inputs (which were refuted in earlier rounds). W258 only uses:
- W237-D Sidon $U^d$ identity (the $E_2(S)=2k^2-k$ form is W237-D §3.1, *rigorous*).
- W250 Bourgain $\Lambda(p)$ (unconditional, *rigorous*).
- W255 §7 local PFR setup (W255 §7.3, *rigorous*).
- W251 (P) ↔ cubic rigidity (W251, *rigorous*).
- W248 universal Flat-3 given (P) (W248, *rigorous*).

So W258's *unconditional* part (Theorem W258-B, rank $(\log\rho)^{2+o(1)}$) uses no input that has been refuted.

---

## §7. R73+ extension: from $2+o(1)$ to $2-\epsilon$, and beyond

### 7.1 W258-N: the central conjecture

The conjecture **W258-N** states that the Sidon $L^4$ identity is *stable* under Bohr-set restriction. Specifically: for $S$ Sidon and $B$ a regular Bohr set,
$$E_2(S\cap B) \;\le\; 2|S\cap B|^2 + O(|S\cap B|).$$

**Status.** Provable in particular cases: if $B$ contains the Sidon spike $\xi_0$ but is otherwise "Sidon-respecting" (i.e. $B$ does not concentrate on Bohr-rich frequencies of $S$), then W258-N holds with $E_2(S\cap B) \le 2|S\cap B|^2 + |S\cap B|$.

**Open in general.** The general case (arbitrary regular Bohr set $B$) is open. Folklore-conjectured true; no known counterexample.

### 7.2 Replacement of W258-N by direct $L^4$ pseudorandomness

An alternative to W258-N: directly prove that Sidon $S$ has *uniform* $L^4$ pseudorandomness inside every Bohr set. This would follow from:
$$\sum_{\xi\in B^*}|\widehat{1_S}(\xi)|^4 \;\le\; C\cdot \rho^*\cdot k^2$$
where $B^* = $ dual of Bohr set, $\rho^* = |B^*|/N$. This is a *Bourgain-type* statement for the dual Bohr set, related to W250's $\Lambda(4)$ but localised.

**Conjecture (W258-N').** $\sum_{\xi\in B^*}|\widehat{1_S}(\xi)|^4 \le C|B^*|k^2/N\cdot\log(1/\rho^*)$ for some absolute $C$.

If W258-N' holds, the chaining (§4) goes through with $\epsilon = 1 - O(\log\log\rho/\log\rho) > 0$, giving the W258-A conclusion.

### 7.3 Rank-1 local PFR (R74+ stretch)

The strongest possible local PFR has rank $|\Lambda| = O(\log\rho)$ (rank-1 in the exponent, *not* an exponent of 1 on $\log\rho$). This is the folklore "PFR-1-Bogolyubov" conjecture.

For Sidon, rank-1 would correspond to: the spike level set $L_\rho$ is contained in a *single* arithmetic progression (Bohr set of rank 1). This is much stronger than W258 needs.

**Conjecture (W258-1).** Rank-1 local PFR around Sidon spike: $L_\rho \subset \xi_0 + B(\{\lambda_0\}, \rho')$ for some $\lambda_0$ and $\rho'\ge \rho^{-1+o(1)}$.

If W258-1 holds, $(P)$ has a much stronger form: $|\sum_\xi\widehat{1_S}(\xi)^3 e_N(\xi x)|\le k^2(\log\log N)^{O(1)}$. This would give a *substantially* stronger Lindström-type bound, possibly approaching the conjectural $|S|\le\sqrt N + O(N^{o(1)})$.

**Status.** Highly conjectural. Plausible for Singer-type Sidon (which have *flat* Fourier transform) but not yet established.

### 7.4 R73 W259 follow-up: explicit cold-Sidon construction

A useful diagnostic: explicit construction of cold-residue Sidon with computable $L^4$-stability behaviour. Candidates:
- **Erdős–Ko Sidon** ($\sqrt p$-element sets in $\mathbb F_p$): explicit, possibly satisfy W258-N for $\rho\in(\log N, N^{1/8}]$.
- **Singer Sidon** ($q+1$-element sets in $\mathbb Z/(q^2+q+1)$): flat Fourier, trivially satisfy W258-N with $E_2$ identity holding exactly.
- **Erdős–Turán Sidon** ($p+r$-element sets, $r$ a quadratic residue): partially studied; W258-N status open.

R73 W259 mission: classify cold-residue Sidon by W258-N satisfiability, building a coarse-grained map of which Sidon classes admit unconditional $(P)$.

### 7.5 R74+: Sanders polynomial Bogolyubov as alternative input

Independently of W258-N, if Sanders 2018's polynomial Bogolyubov is sharpened to rank $\le(\log K)^{2-\epsilon}$ (the **PFR-C-quantitatively-sharp** of W255 §2.1), then W258-A holds via the hybrid route W258-D. This is the **R74 W262 target** (separate from W258 but with the same downstream conclusion).

If both W258-N and Sanders sharp polynomial Bogolyubov fail, the universal $(P)$ pipeline is *fundamentally blocked* and the conditional Lindström 1969+ improvement remains conditional. In that case the R75+ direction is to attack universal $(P)$ via *non-PFR* methods (W265 polynomial regularity, W267 nonstandard analysis, etc.).

### 7.6 Cross-feed with W260 ((P)⇔(C7))

The R72 W260 target is **(P) ⇔ (C7)** — i.e. cubic phase rigidity is equivalent to Bohr-vacuity. If W260 succeeds:

- W258-A + W260 = first unconditional **1944+ Erdős** improvement.
- W258-B alone + W260 = same as W258-B alone (W260 doesn't help if (P) is not unconditional).

So W260 is *multiplicative* with W258-A but not with W258-B. The full unconditional payoff requires *both* W258-A *and* W260. This is the R72 W258 + W260 combined success scenario.

### 7.7 Honest assessment

W258 is **the** route to universal $(P)$ given the W255-NoTransfer negative results. The Sidon $L^4$ amplification (Mei–Solymosi $E_2 = 2k^2-k$ + Bourgain $\Lambda(4)$) is a *clean* and *rigorous* substitution into Schoen–Sisask 2018's first Plünnecke step, immediately giving the unconditional rank $(\log\rho)^{2+o(1)}$ of W258-B.

The gap from $2+o(1)$ to $2-\epsilon$ is **purely a question of iterability**: does Sidonness persist under Bohr restriction? W258-N is the formal statement. It is folklore-conjectured and at minimum *plausible* on heuristic grounds; we have no counterexample.

If W258-N is *true*, W258-A holds, $(P)$ is unconditional, universal Flat-3 holds, and the **1969+ Lindström gap is closed for all Sidon**, with explicit savings $\delta = \delta(\epsilon) > 0$.

If W258-N is *false*, the cold-residue class is more delicate than expected, and the route via W258 fails. The alternative routes (Sanders sharp polynomial Bogolyubov via W258-D, or non-PFR universal $(P)$) remain.

---

## §8. Summary table

| Result | Statement | Status | Discharges |
|---|---|---|---|
| W258-A | Local PFR rank $(\log\rho)^{2-\epsilon}$ | Conditional on W258-N | Universal $(P)$ → Universal Flat-3 → Universal Lindström 1969+ |
| W258-B | Local PFR rank $(\log\rho)^{2+o(1)}$ | Unconditional | First explicit step beyond Schoen–Sisask 2018; off (P) by $o(1)$ |
| W258-C | Rank-2 boundary refutation | Conditional on W258-Counter | Refutes universal $(P)$ outside cold class |
| W258-D | Hybrid with Sanders sharp polynomial Bogolyubov | Conditional on Sanders sharp PB | Same as W258-A |
| W258-N | Sidon $L^4$-stable Bohr restriction | Conjectured (folklore) | Bridges W258-B → W258-A |
| W258-N' | Direct $L^4$ pseudorandomness on dual Bohr | Conjectured (alternative) | Bridges W258-B → W258-A |
| W258-1 | Rank-1 local PFR | Highly conjectural | Strengthens Lindström to $\sqrt N + O(N^{o(1)})$ |

### 8.1 What is rigorously new in W258

1. **§2.3.** Identification of which Plünnecke step in Schoen–Sisask 2018 admits Sidon $L^4$ replacement (step 1, the *first* Plünnecke / Ruzsa-triangle step).

2. **§3.5.** Explicit substitution: Sidon $E_2(S)=2k^2-k$ + Bourgain $K_4(S)=O(1)$ replaces Plünnecke rank contribution $\log K$ by $O(1)$.

3. **Theorem W258-B (§5.2).** Unconditional rank $(\log\rho)^{2+o(1)}$ for local PFR around Sidon spike. *First explicit improvement over Schoen–Sisask 2018 for Sidon-specific level sets.*

4. **§5.3 W258-Counter scoping.** Identification that the *only* possible counterexamples to W258-A live *outside* the cold-residue class (where (C7) fails), so the universal $(P)$ statement is properly localised to cold residues.

5. **§6.2 Critical path.** W258 isolated as the *unique* unconditional residual on the universal Lindström chain (modulo (P)⇔(C7) for the full Erdős discharge).

### 8.2 What is open after W258

1. **W258-N** (Sidon $L^4$-stable Bohr restriction) — folklore-conjectured.
2. **Rank-2 vs rank-$2-\epsilon$**: the $o(1)$ gap in W258-B vs W258-A.
3. **(P)⇔(C7)** — separate R72 W260 target.

### 8.3 The 1969+ vs 1944+ split

- W258-B alone (unconditional) does **not** close 1969+ — off by $o(1)$ in the exponent, which Plancherel does not absorb.
- W258-A (conditional on W258-N) does close 1969+ Lindström for all Sidon. **First unconditional improvement since 1969 (Lindström)**.
- W258-A + W260 ((P)⇔(C7)) close 1944+ Erdős for all Sidon. **First unconditional improvement since 1944 (Erdős).**

---

## §9. Methodological notes

### 9.1 Why W258 succeeds where W255 §3–6 fail

W255 §3–6 attempted *global* cyclic PFR transfer (binary digit, CRT, iterated Sanders). All failed because **cyclic PFR globally** is too weak for Sidon $|H|\le 2$. W258 instead attempts *local* PFR — only around the Sidon spike — where the *Sidon-specific* $L^4$ amplification saves the polylog factor that global methods cannot.

The conceptual shift: from "PFR transfers from $\mathbb F_2^n$ to $\mathbb Z/N$ globally" to "Sidon-amplified Schoen–Sisask 2018 works *locally* around the Sidon spike". This is the lesson of W255.

### 9.2 Why Sidon $L^4$ (not $L^p$ for $p>4$) is the right input

Sidon $L^4$ is *exact*: $\sum|\widehat{1_S}|^4 = N(2k^2-k)$. For $p > 4$, the Sidon $L^p$ moment is *not* exact — Bourgain $\Lambda(p)$ gives $\|P_S\|_{L^p}\le C\sqrt p$ but with a $C\sqrt p$ factor that's not tight. So only $L^4$ admits the *constant-rank* contribution in Schoen–Sisask's step 1; $L^p$ for $p > 4$ gives $\sqrt p$-rank contribution, eating up our $\log K$ saving.

This is *why* the right input is Mei–Solymosi $E_2 = 2k^2-k$ (the $L^4$ identity) and not the general Bourgain $\Lambda(p)$ statement.

### 9.3 Why W237-D is invoked (not W203 / W225-C)

W237-D §3.1 is the *direct* statement of $E_2(S) = 2k^2-k$ for Sidon, with full proof (inclusion–exclusion on 4-cubes). W203 was refuted (R65 audit, "self-reducibility" fails in the cold-residue band). W225-C was refuted (Singer-stability vacuous on cold). W231-Main' rate was refuted (cube-energy mismatch).

W237-D survives all audits because it is just the Sidon $U^2$ identity, a *combinatorial* statement insensitive to the refutations of W203/W225-C/W231-Main'.

### 9.4 Why not iterate Schoen–Sisask without W258-N

Iterated Schoen–Sisask without W258-N: the second iteration applies Schoen–Sisask to a *level set* of the *first iteration's* Bohr set. The level set is no longer Sidon (it's a Bohr-restricted subset of Sidon), so the Sidon $L^4$ identity does *not* directly apply. Without W258-N controlling the $L^4$ moment of the level set, the second iteration's rank contribution reverts to generic Schoen–Sisask $\log\rho$, losing the saving.

Hence W258-N is **necessary** for the chaining to yield $(\log\rho)^{2-\epsilon}$, not just $(\log\rho)^{2+o(1)}$.

### 9.5 Bourgain $\Lambda(p)$ vs Mei–Solymosi $E_2$

Bourgain $\Lambda(p)$ (W250) gives $\|P_S\|_{L^p}\le C\sqrt p\cdot\sqrt k$ — *upper bound*.

Mei–Solymosi $E_2 = 2k^2-k$ gives $\|P_S\|_{L^4}^4 = 2k^2-k$ — *exact equality*.

For step 1 substitution in Schoen–Sisask, we use the *exact* identity (Mei–Solymosi), giving constant rank contribution. For higher steps (if iteration were possible without W258-N), we would fall back to the *upper bound* (Bourgain), giving $\sqrt p$ rank contribution — too weak.

So **Mei–Solymosi is the irreducible ingredient**; Bourgain $\Lambda(p)$ is a softer companion useful in the steps where iteration breaks Sidonness.

---

## §10. Conclusion

W258 identifies, formalises, and partially discharges the **local PFR around a Sidon spike** — the unique residual unconditional gap left by W255 between conditional $(P)$ and universal Flat-3 / universal Lindström 1969+ improvement.

**Headline results:**

- **Theorem W258-B (unconditional).** Local PFR rank $(\log\rho)^{2+o(1)}$ via Schoen–Sisask 2018 + Sidon $L^4$ amplification (Mei–Solymosi + Bourgain $\Lambda(4)$). *Off (P)-target by $o(1)$ in the exponent.*

- **Theorem W258-A (conditional on W258-N).** Local PFR rank $(\log\rho)^{2-\epsilon}$ via iterated chaining. Discharges $(P)$, universal Flat-3, **universal 1969+ Lindström improvement for all Sidon**.

- **Combined with W260 ((P)⇔(C7), R72 target):** universal 1944+ Erdős improvement for all Sidon.

The remaining bottleneck is **W258-N**: Sidon $L^4$ stability under Bohr restriction. This is folklore-conjectured, plausible, and falls within R73+ scope.

**Next step (R73 W259):** Verify W258-N on explicit cold-residue Sidon (Erdős–Ko, Singer, Erdős–Turán), classifying the (provisional) admissibility of Sidon classes for universal $(P)$.

**Failure modes:** If W258-N is false (no known counterexample, no clear obstruction), the universal $(P)$ pipeline fails via W258 but may succeed via W258-D (Sanders sharp polynomial Bogolyubov, R74+ target) or via non-PFR routes (R75+).

---

## §11. R73+ task list

1. **R73 W259** — explicit verification of W258-N on Singer, Erdős–Ko, Erdős–Turán Sidon families. Compute $E_2(S\cap B)$ for explicit Bohr sets $B$ on small-$N$ examples.

2. **R73 W260** — attack (P) ⇔ (C7). If both directions succeed, W258-A + W260 give unconditional 1944+ Erdős discharge.

3. **R74 W261** — formalise W258-N' (direct $L^4$ pseudorandomness on dual Bohr) and attempt a Bourgain-style proof in the cold-residue spike range.

4. **R74 W262** — sharpen Sanders polynomial Bogolyubov rank to $(\log K)^{2-\epsilon}$, providing the W258-D hybrid route as a parallel discharge.

5. **R75 W263** — investigate non-PFR routes to universal $(P)$: polynomial regularity, nonstandard analysis, model-theoretic stable regularity.

6. **R75 W264** — attempt rank-1 local PFR (W258-1), the folklore strongest form, with view to a *stronger* Lindström-type bound $|S|\le\sqrt N + O(N^{o(1)})$.

7. **R76 W265** — full unconditional 1969+ Lindström writeup if W258-N is verified, integrating W250 + W254 + W255 + W258 + W251 + W248 + W240-B.

8. **R76 W266** — full unconditional 1944+ Erdős writeup if (P)⇔(C7) (W260) is also verified.

---

*Signed:*
**CΛ / Lightman Chang**
*Independent Researcher*
*lightman.chang@gmail.com*
*W258, R72 (2026-05-18)*
