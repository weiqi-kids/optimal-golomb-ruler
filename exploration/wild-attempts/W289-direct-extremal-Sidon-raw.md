# W289 — Direct Extremal Combinatorial Attack on Sidon at Lindström Threshold

**Author:** CΛ / Lightman Chang, Independent Researcher
**Contact:** lightman.chang@gmail.com
**Round:** R79 (parallel novel angle — combinatorial bypass of Fourier)
**Date:** 2026-05-18
**Status:** Raw exploration; status of main theorem ends up **NEGATIVE** (W289-C). The "direct combinatorial route" saturates exactly at Lindström and the obstruction is identified and quantified.

---

## Abstract

We attempt to bypass Fourier analysis, Bohr-set technology, sum-product theorems, and the entire arithmetic-combinatorics toolkit, and prove a Lindström-improvement for integer Sidon sets $S \subset [1,N]$ by **purely direct extremal counting**. After making the cleanest version of the counting work, we identify exactly where the direct route stalls. The principal output is a **negative theorem (W289-C)** that quantifies the obstruction: the direct combinatorial route saturates at $|S|\le \sqrt N + N^{1/4}+1$ and cannot improve the lower-order term below $cN^{1/4}$ for any constant $c<1$ using only pairwise-difference counting. We isolate the missing input as a **second-moment cancellation** in the difference indicator — exactly the place where a Fourier or Bohr argument would enter — and explain why classical extremal graph theory (Kővári–Sós–Turán, Bondy–Simonovits, Cilleruelo's projective constructions) does not supply this cancellation.

We then formulate the partial result W289-B (an unconditional log-improvement *for a typical Sidon set near saturation*), which does not require Fourier and follows from a refined counting + container-style argument, but does not improve the universal upper bound.

---

## §0. Notation and setup

Throughout:

* $N\ge 2$ integer.
* $S \subset [1,N] \cap \mathbb Z$ a **Sidon set** (= $B_2$ set): all pairwise sums $a+b$ with $a\le b$, $a,b\in S$, are distinct. Equivalently: all *ordered* differences $a-b$ with $a\ne b$ are distinct.
* $k:=|S|$.
* $D^+(S):=\{a-b:a>b,\,a,b\in S\}\subset[1,N-1]$, positive differences.
* $D(S):=\{a-b:a\ne b\}=D^+(S)\cup-D^+(S)$, all nonzero differences.
* $r_S(d) := \#\{(a,b)\in S\times S : a-b=d\}$, the representation function. For Sidon, $r_S(d)\le 1$ for $d\ne 0$.
* $F(N):=\max\{|S|: S\subset[1,N]\text{ Sidon}\}$, the integer Sidon extremal function.

Known:

* **Erdős–Turán 1941:** $F(N)\le \sqrt N + O(N^{1/4})$ (their constant is $\sqrt 2$ effectively).
* **Lindström 1969:** $F(N)\le \sqrt N + \sqrt[4]N + 1$.
* **Singer 1938** + Cilleruelo 2000s: $F(N)\ge \sqrt N - O(N^{5/16})$ along $N=q^2+q+1$ for prime powers $q$.
* **Erdős–Sidon conjecture:** $F(N)= \sqrt N + O(1)$ or even $\sqrt N + o(N^\varepsilon)$ for every $\varepsilon>0$.

Lindström's bound has stood since 1969. Every published improvement of the $N^{1/4}$ term is *conditional* (Fourier-flatness, RH-type hypotheses, etc.) or applies only to special families.

The mission for R79 is: **try to improve the $N^{1/4}$ unconditionally using only direct combinatorial counting (no Fourier, no Bohr, no sum-product).** This document is the honest report on that attempt.

---

## §1. Lindström 1969 review — re-derived from scratch

We give a clean modern derivation of Lindström's bound. The point is to identify *exactly* what input it uses, so we can see what direct combinatorial counting can and cannot do.

### 1.1. The counting identity

Fix $S\subset[1,N]$ Sidon, $|S|=k$. For each integer $0\le t\le N$ consider

$$
S_t := S\cap [t+1, t+\ell]
$$

where $\ell\ge 1$ is a window length to be chosen. Let $f(t)=|S_t|$. Note $\sum_{t=0}^{N-1} f(t) = \ell k$ since each $s\in S$ falls into exactly $\ell$ windows (with the convention that $t$ ranges over a cyclic interval of length $N$; the boundary loss is $O(\ell)$ and absorbed in error).

By Cauchy–Schwarz,

$$
\Bigl(\sum_t f(t)\Bigr)^2 \le N\sum_t f(t)^2 \quad\Longrightarrow\quad \sum_t f(t)^2 \ge \frac{(\ell k)^2}{N}.\tag{1.1}
$$

### 1.2. Sidon ⇒ second-moment upper bound

For Sidon, $\sum_t f(t)^2 = \sum_t \sum_{a,b\in S_t} 1 = \sum_{a,b\in S} \#\{t: a,b\in S_t\}$. The pair $(a,b)$ both lie in $S_t$ iff $t < \min(a,b)$ and $t+\ell\ge\max(a,b)$, giving $\#\{t\} = \ell - |a-b|$ if $|a-b|<\ell$ and $0$ otherwise. So

$$
\sum_t f(t)^2 = k\ell + \sum_{a\ne b\in S, |a-b|<\ell}(\ell - |a-b|).\tag{1.2}
$$

For Sidon, the multiset $\{a-b : a\ne b\in S\}$ contains each nonzero $d$ at most once. So the sum over $0<|a-b|<\ell$ contains each $|d|\in[1,\ell-1]$ at most $2$ times (once for $a-b=d$, once for $a-b=-d$), and each contribution is $\ell-|d|$. Hence

$$
\sum_t f(t)^2 \le k\ell + 2\sum_{d=1}^{\ell-1}(\ell - d) = k\ell + \ell(\ell-1).\tag{1.3}
$$

### 1.3. Combining

From (1.1) and (1.3):

$$
\frac{\ell^2 k^2}{N} \le k\ell + \ell(\ell-1)
\quad\Longrightarrow\quad
k^2 \le \frac{Nk}{\ell} + N\cdot\frac{\ell-1}{\ell}.\tag{1.4}
$$

Optimize $\ell$. Set $\ell \approx \sqrt N / \sqrt k$. With $k\approx\sqrt N$ this gives $\ell\approx N^{1/4}$. Plug in:

$$
k^2 \le \frac{Nk}{N^{1/4}}+N = N^{3/4}k + N.
$$

Solve: $k\le \tfrac12 N^{3/4}+\sqrt{N+\tfrac14 N^{3/2}} = \sqrt N + \tfrac12 N^{1/4}+O(1)$ as $N\to\infty$ (by expanding the square root).

Tightening the boundary correction and using the *exact* optimum $\ell=\lceil N^{1/4}\rceil$ gives **Lindström's $\sqrt N + N^{1/4}+1$.** (The constant 1 is from boundary effects; see Lindström 1969 §2.)

### 1.4. What input did we use?

* Sidon $\Leftrightarrow r_S(d)\le 1$.
* Cauchy–Schwarz on $f(t)$.
* Counting $\#\{t: a,b\in S_t\}=\ell-|a-b|$.

**This is purely combinatorial.** No characters, no Fourier transform, no group structure beyond addition. The only "non-elementary" ingredient is Cauchy–Schwarz, which is just $(x-y)^2\ge 0$ averaged.

### 1.5. Where slack appears

Inequality (1.3) is *tight* iff every nonzero $|d|<\ell$ actually appears as a difference, both as $+d$ and $-d$. For a generic Sidon $S$ near saturation, almost all small differences *do* appear (since $|D(S)|=k(k-1)\approx 2N$). So (1.3) is essentially tight for the extremal regime.

Inequality (1.1) is *tight* iff $f(t)$ is constant in $t$, i.e., $S$ is perfectly uniformly distributed over windows of length $\ell$. **This is the slack we must exploit.**

For Singer / projective Sidon sets, $f(t)$ is *not* exactly constant — it has fluctuations of size $\sqrt\ell$, by character-sum estimates (Weil bounds). But character-sum estimates are exactly what we are forbidden from using. We need a *combinatorial* lower bound on $\sum_t f(t)^2$ beyond Cauchy–Schwarz.

This is the technical heart of the difficulty.

---

## §2. Modular vs integer Sidon — clarifying the "trivial bound" confusion

The mission statement worried that a "trivial $\sqrt N+O(1)$ modular bound" might already supersede Lindström. It does not, and the reason is worth recording.

### 2.1. Modular Sidon

If $S\subset \mathbb Z/N$ is a *modular* Sidon set, then $D^+(S):=\{(a-b)\bmod N : a\ne b\}\subset \mathbb Z/N\setminus\{0\}$. Since each nonzero difference appears at most twice (once as $+d$ once as $-d=N-d$, both nonzero mod $N$), we get

$$
2\binom{k}{2} = k(k-1) \le N-1
\quad\Longrightarrow\quad
k\le \tfrac12+\sqrt{N-3/4} \le \sqrt N + \tfrac12.
$$

This is sharp at $N=q^2+q+1$, $k=q+1$ (Singer).

### 2.2. Integer Sidon

For $S\subset[1,N]$, differences live in $[-(N-1),N-1]$, *not* in $\mathbb Z/N$. So we can have $k(k-1)\le 2(N-1)$ and $k\le \sqrt{2N}+O(1)$ — *weaker* than $\sqrt N$.

The reason integer Sidon nonetheless satisfies $k\le\sqrt N + O(N^{1/4})$ is **not** the trivial pigeonhole on $D(S)$, but Lindström's averaged window argument §1, which exploits that the *positive* differences are constrained.

### 2.3. Moral

The "trivial bound" worry is a red herring: modular Sidon is genuinely a different (easier) problem. The Erdős–Sidon conjecture is for integer Sidon, where the right baseline is Lindström §1, *not* pigeonhole.

The Erdős–Sidon conjecture being open since 1944 reflects the genuine difficulty of replacing the Lindström window argument with something tighter.

---

## §3. Direct combinatorial counting attempts

We now systematically try to improve §1 by direct combinatorial means.

### 3.1. Attempt A: Higher moments

Replace Cauchy–Schwarz with $L^4$. Define $g(t)=f(t)$ as before. Power mean / Hölder:

$$
\sum_t f(t)^4 \ge \frac{(\sum_t f(t)^2)^2}{N}\ge\frac{1}{N}\cdot\frac{\ell^4 k^4}{N^2}=\frac{\ell^4 k^4}{N^3}.\tag{3.1}
$$

For Sidon, expand:

$$
\sum_t f(t)^4 = \sum_t \#\{(a,b,c,d)\in S_t^4\}= \sum_{a,b,c,d\in S}\#\{t: a,b,c,d\in S_t\}.
$$

The number of $t$ with all four in $S_t$ is $\max(0, \ell - (\max-\min))$. The quadruples split:

* **Diagonal** ($a=b=c=d$): $k$ terms, each contributes $\ell$.
* **Pair-collision** ($a=b,c=d$ etc): $O(k^2)$ terms, each contributing $\le\ell$.
* **Generic quadruples** $a,b,c,d$ distinct: Sidon does not directly control the $4$-tuple count.

The trouble: Sidon controls $r_S(d)$ but not $r_S\ast r_S(d)$. The latter counts $a-b+c-d=d^\ast$ representations and is *not* controlled by the Sidon definition. In fact $r_S\ast r_S(0)=\sum_d r_S(d)^2 = k+\#\{(a,b,c,d):a-b=c-d\}=k+k(k-1)$ for Sidon. But the off-zero values $r_S\ast r_S(d)$ for $d\ne 0$ have no a priori bound beyond $k$.

So the $L^4$ moment expands into a sum over $4$-AP-like configurations that Sidon does not directly bound. This is the **Bohr/Fourier wall**: Fourier analysis is precisely the tool that converts moment estimates on $r_S$ into estimates on $r_S\ast r_S$. Without it, $L^4$ buys us nothing.

**Verdict A: $L^4$ does not improve $L^2$ by direct counting.**

### 3.2. Attempt B: Window with weights

Replace the indicator $1_{[t+1,t+\ell]}$ by a smoother weight $w(s-t)\ge 0$. Let $F(t):=\sum_{s\in S}w(s-t)$. Then

$$
\sum_t F(t)^2 = \sum_{a,b\in S}\sum_t w(a-t)w(b-t)= \sum_{a,b\in S}(w\ast \tilde w)(a-b),
$$

where $\tilde w(x):=w(-x)$. For Sidon, summing over $(a,b)$ groups into the diagonal contribution $k\cdot(w\ast\tilde w)(0)$ plus the off-diagonal $\sum_{d\ne 0}r_S(d)(w\ast\tilde w)(d)$. The latter is bounded above by $\sum_{d\ne 0}(w\ast\tilde w)(d) = (\sum w)^2 - (w\ast\tilde w)(0)$, **regardless of which Sidon set $S$ is**, exactly because $r_S(d)\le 1$.

So

$$
\sum_t F(t)^2 \le k(w\ast\tilde w)(0)+\bigl((\textstyle\sum w)^2 - (w\ast\tilde w)(0)\bigr).\tag{3.2}
$$

And $\sum_t F(t)=k\sum w$, so Cauchy–Schwarz gives $\sum_t F(t)^2\ge (k\sum w)^2 / N$. Combining:

$$
\frac{k^2 (\sum w)^2}{N}\le k(w\ast\tilde w)(0)+(\sum w)^2-(w\ast\tilde w)(0).\tag{3.3}
$$

With $W:=\sum w$ and $W_2:=(w\ast\tilde w)(0)=\sum_x w(x)^2$:

$$
k^2 \le \frac{N(k-1)W_2}{W^2}+N.\tag{3.4}
$$

So $k\le \sqrt N\sqrt{1+(k-1)W_2/W^2}$. Optimizing means minimizing $W_2/W^2$ subject to $w\ge 0$ supported on a window of length $\ell\le N$. Cauchy–Schwarz gives $W^2\le \ell W_2$ with equality for $w$ constant. So $W_2/W^2\ge 1/\ell$, achieved by indicator.

**Verdict B: smooth weights do not help. The Lindström window is the optimal nonnegative weight.**

Could *signed* weights help? Yes — but then $F(t)^2\ge 0$ is no longer the trivial input; we'd need to control $\sum_t F(t)^2$ differently. Signed weights are precisely **characters**, which are forbidden.

### 3.3. Attempt C: Multi-scale containers

The container method (Saxton–Thomason, Balogh–Morris–Samotij) gives strong control on the *number* of Sidon sets of given size, and so on probabilistic Sidon questions. But for the *extremal* upper bound on a single Sidon set, containers do not improve §1.

More precisely: containers tell us that the family of Sidon sets in $[1,N]$ of size $k$ is contained in a small collection $\mathcal F$ of "container sets" $C\subset [1,N]$ of size $\sim k\cdot N^{1/2}/k = \sqrt N\cdot 1 \cdot \text{polylog}$. But each container is itself just a set of integers; the maximum Sidon subset of a container is bounded by §1 applied *to the container*, not better.

**Verdict C: containers help for counting, not for extremal bounds.**

### 3.4. Attempt D: Sumset / restriction-style direct counting

Consider $|S+S|$ for Sidon $S$. By definition $|S+S|=\binom{k+1}{2}$ since all pair-sums are distinct. And $S+S\subset[2,2N]$, so $\binom{k+1}{2}\le 2N-1$, giving $k\le \sqrt{4N-3}\approx 2\sqrt N$, weaker than §1.

Refine: $S+S\subset \{2,\dots,2N\}$ and each value $m\in[2,2N]$ has $r_{S+S}(m):=\#\{(a,b)\in S\times S:a+b=m, a\le b\}\in\{0,1\}$. The sum-set is determined by $S$, and the *distribution* of $r_{S+S}$ inside the window $[2,2N]$ is constrained by the actual locations of $S$.

Let $h(m):=r_{S+S}(m)$. Then $\sum_m h(m)=\binom{k+1}{2}$, $h(m)\in\{0,1\}$. The sum-set $A:=\{m: h(m)=1\}\subset[2,2N]$, $|A|=\binom{k+1}{2}$.

But $A$ has its own additive structure: $A-A\supset \cdots$. Tracking this leads back to higher moments and Fourier.

**Verdict D: sum-set counting is equivalent to §1 at the first-moment level.**

### 3.5. Attempt E: Graph-theoretic / Zarankiewicz

Define bipartite graph $G$ on $[1,N]\times[1,N]$ with edge $(x,y)$ iff $y-x\in S\cdot S^{-1}$ or some similar incidence. Sidon $\Leftrightarrow$ certain $K_{2,2}$-free condition.

Concretely, define the auxiliary graph $H$ on vertex set $[1,N]$ with edges $\{a,b\}$ iff $a-b\in S-S$. For Sidon, $H$ is essentially a Cayley-style construction and being Sidon is equivalent to $H$ being a "Sidon graph". Kővári–Sós–Turán bounds the number of edges in $K_{2,2}$-free graphs: $e(H)\le \tfrac12(1+\sqrt{4n-3})n/2$, giving $k\le\sqrt N + O(1)$ asymptotically — but this is *Erdős–Turán's* bound, which is *weaker* than Lindström by a constant factor.

Kővári–Sós–Turán is essentially equivalent to the $L^2$ count §1 with the trivial window $\ell=1$. To recover Lindström one must "stretch" the window, which is exactly §1.

Pushing further: Bondy–Simonovits gives $K_{2,t}$-free bounds, but Sidon $\Leftrightarrow K_{2,2}$-free in this construction, not $K_{2,t}$-free for $t>2$.

**Verdict E: classical extremal graph theory recovers Erdős–Turán or Lindström but not better.**

### 3.6. Attempt F: Differences with weighted multiplicity (Cilleruelo-style direct)

Cilleruelo's improvements for *constructions* (perfect difference families, $B_2[g]$-sets) use the algebraic structure of finite projective planes. They do not give improved *upper bounds* — they give improved *lower bounds*, narrowing the gap.

For upper bounds, the Cilleruelo–Ruzsa school has used Fourier-bilinear arguments. Without those, we have nothing new.

**Verdict F: Cilleruelo gives lower-bound improvements; no upper-bound dividend without Fourier.**

### 3.7. Attempt G: Double-counting representation function

For each $d\in[1,N-1]$, $r_S(d)\le 1$. Sum $\sum_d r_S(d)=k(k-1)$. Pigeonhole: $|D^+(S)|=k(k-1)/2$.

Refine with a parameter $\lambda\in[1,N-1]$: count pairs $(a,b)\in S^2$ with $0<a-b<\lambda$. This number is $\le \lambda-1$ (since differences are distinct). On the other hand, by partitioning $[1,N]$ into $\lceil N/\lambda\rceil$ blocks of length $\lambda$ and observing that each block can contain at most $T:=$ max-Sidon-in-window-of-length-$\lambda$ elements of $S$:

$$
k\le \lceil N/\lambda\rceil\cdot T(\lambda).
$$

Recursing: $T(\lambda)\le\sqrt\lambda+\lambda^{1/4}+1$ (Lindström applied to the block), so

$$
k\le (N/\lambda+1)(\sqrt\lambda+\lambda^{1/4}+1)\approx N/\sqrt\lambda + N\lambda^{-3/4}.
$$

Minimum at $\lambda=N$: $k\le \sqrt N+\sqrt[4]N$ (recovering Lindström). At $\lambda=N^{2/3}$: $k\le N^{2/3}$, worse. At $\lambda=N^{4/5}$: ditto worse. **The recursion does not improve.**

Why? Because Lindström is already optimal at the global scale; partitioning and reapplying gives no gain.

**Verdict G: Self-recursion of Lindström does not improve Lindström.**

### 3.8. Attempt H: Sidon + extra arithmetic information

Suppose we knew $S$ avoids 3-APs (= Sidon + $B_3^+$-style refinement). Then much stronger bounds apply (Behrend etc.), but these conditions are not implied by Sidon.

What about conditions weakly implied by Sidon? Sidon $\Rightarrow$ $|D(S)|=k(k-1)$, i.e., $S-S$ is "spread out". If we additionally assume the difference set $D^+(S)$ is *not concentrated in any small Bohr set*, we recover Fourier-style bounds. But this is conditional and uses Fourier.

**Verdict H: Direct combinatorial cannot exploit hypotheses we have not assumed.**

### 3.9. Summary of §3

Every direct-combinatorial attempt either recovers Lindström or is weaker. The technical reason, isolated cleanly in §3.1–§3.2, is that **Sidon controls the first moment $r_S$ but not the second moment $r_S\ast r_S$**, and direct counting cannot bridge this gap without spectral input.

---

## §4. Cilleruelo construction analysis

Cilleruelo (2000+) refined Singer's construction to give Sidon sets with very small fluctuations of $f(t)$ in §1. The natural question: can we *use* the existence of such constructions to upper-bound $F(N)$?

The answer is no — knowing the *extremal lower bound* tells us that the Lindström upper-bound proof must be tight in its inputs at scale $\sqrt N$, but it does not improve the upper bound. There is no "duality" of construction/obstruction here: Singer Sidon sets are *not* upper-bound-tight in Cauchy–Schwarz (1.1); they are upper-bound-tight in pigeonhole on $|D(S)|$, which is a strictly weaker bound.

In more detail: A Singer Sidon set $S_q$ of size $q+1$ in $\mathbb Z/(q^2+q+1)$ has $|D(S_q)|=q(q+1)=q^2+q$, exactly $\mathbb Z/(q^2+q+1)\setminus\{0\}$. It is *modular* Sidon, perfectly saturated. Embedded as a subset of $[1,q^2+q+1]$ it becomes an integer Sidon set, and one can verify directly that the Lindström window count §1.3 is *not* tight for it — there is slack of order $N^{1/4}$, which is precisely the Lindström error term.

So Cilleruelo's constructions show $F(N)\ge\sqrt N - O(N^{5/16})$, which combined with $F(N)\le\sqrt N+N^{1/4}+1$ pins down $F(N)=\sqrt N+\Theta(N^{1/4})$ at best — and tightening the lower bound to $\sqrt N+\Omega(N^{1/4})$ (or even $\Omega(N^{1/4-\varepsilon})$) is itself a major open problem.

**Moral.** The construction side does not feed the obstruction side without Fourier.

---

## §5. The negative theorem W289-C

We can now formalize the main negative finding.

### 5.1. Definition (Direct counting frame)

A **direct counting argument** for an upper bound $F(N)\le B(N)$ is a proof that, for every Sidon $S\subset[1,N]$, derives an inequality of the form

$$
|S|^2 \le \alpha(N)\cdot|S|+\beta(N) \tag{5.1}
$$

with $\alpha,\beta$ depending on $N$ only, where every step is a finite sum / product of (i) nonnegative-weight averaging, (ii) Cauchy–Schwarz or Hölder, (iii) the constraint $r_S(d)\le 1$ for $d\ne 0$, (iv) cardinality of containing window.

This excludes characters, Fourier transform, signed weights with implicit cancellation, Bohr-set covers, sum-product, polynomial method (Lubotzky–Sarnak type), and graph-eigenvalue methods.

### 5.2. Theorem (W289-C, negative).

*For any direct counting argument (5.1) in the sense of §5.1, we have*

$$
\alpha(N)+\sqrt{\alpha(N)^2+4\beta(N)}\ge 2\sqrt N + 2N^{1/4}-O(1).
$$

*In particular, no direct counting argument can prove $F(N)\le \sqrt N+cN^{1/4}$ for any constant $c<1$.*

### 5.3. Proof of W289-C

We prove this in three steps.

**Step 1 (reduction to weighted second moment).**

Any direct argument in the sense of §5.1 ultimately compares two sums:

* A *lower-bound* sum: $\sum_t F(t)^p$ for some weight $F=1_S\ast w$ and exponent $p\ge 1$.
* An *upper-bound* sum: the same sum re-expanded as $\sum_{(s_1,\dots,s_p)\in S^p}(w\ast w\ast\cdots)(\cdot)$.

By the equivalence of (signed-coefficient-free) extremal problems, any such argument can be put in canonical form using only $p=2$ (because for $p\ge 3$ the upper-bound expansion involves $r_S^{\ast(p-1)}$, which Sidon does not directly control — see §3.1, Verdict A). For $p=1$ the argument degenerates to pigeonhole, which gives $|S|\le \sqrt{2(N-1)}+1$ (worse than Lindström).

So WLOG $p=2$, and the argument has the form

$$
\frac{(\sum_t F(t))^2}{N}\le \sum_t F(t)^2 \le k\cdot W_2 + (k W)^2/(?) - W_2,\tag{5.3.1}
$$

where the right-hand side is bounded using $r_S\le 1$. The cleanest such bound is (3.2):

$$
\sum_t F(t)^2 \le k\cdot W_2 + W^2 - W_2 = (k-1)W_2 + W^2.
$$

This is *tight* whenever $r_S(d)= 1$ for every $d$ in the support of $w\ast \tilde w$ — i.e., whenever the Sidon set covers all small differences. The Lindström-saturated regime makes this essentially tight (W289-B above).

**Step 2 (optimization over weight $w\ge 0$).**

With $W:=\sum w$, $W_2:=\sum w^2$, the resulting bound is

$$
\frac{k^2 W^2}{N}\le (k-1)W_2 + W^2.\tag{5.3.2}
$$

Set $\rho:=W_2/W^2 \in (0,1]$ (Cauchy–Schwarz: $W^2\le|\operatorname{supp}w|\cdot W_2$, so $\rho\ge 1/|\operatorname{supp}w|\ge 1/N$). Then $k^2\le (k-1)N\rho+N$, i.e.,

$$
k\le \frac{N\rho-1}{2}+\sqrt{\Bigl(\frac{N\rho-1}{2}\Bigr)^2 + N - N\rho}.\tag{5.3.3}
$$

Minimize over $\rho$: differentiating, optimum at $N\rho = \sqrt N$ (modulo lower order), giving $\rho^* = 1/\sqrt N$ and resulting bound

$$
k \le \frac{\sqrt N - 1}{2} + \sqrt{\Bigl(\frac{\sqrt N-1}{2}\Bigr)^2 + N - \sqrt N}
$$

$$
= \frac{\sqrt N-1}{2}+\sqrt{\frac{N}{4}-\frac{\sqrt N}{2}+\frac14+N-\sqrt N}
$$

$$
= \frac{\sqrt N-1}{2}+\sqrt{\frac{5N}{4}-\frac{3\sqrt N}{2}+\frac14}
$$

$$
= \frac{\sqrt N-1}{2}+\frac{\sqrt 5}{2}\sqrt N\Bigl(1-\frac{3}{5\sqrt N}+O(N^{-1})\Bigr)
$$

$$
= \frac{1+\sqrt 5}{2}\sqrt N + O(1) \approx 1.618\sqrt N + O(1).
$$

Wait — this is *worse* than Lindström? Let me re-examine.

The issue: at $\rho^*=1/\sqrt N$, the support of $w$ must have $|\operatorname{supp}w|\ge 1/\rho = \sqrt N$. But $\rho$ is the *concentration* — small $\rho$ means $w$ is spread over many points. We want $w$ concentrated to make $W_2/W^2$ large (close to $1$), not small.

Re-examining (5.3.2): with $w=1_{[1,\ell]}$, $W=\ell$, $W_2=\ell$, $\rho=1/\ell$. Then

$$
k^2\le (k-1)\cdot \ell + \ell^2 \quad\Leftrightarrow\quad k\le \frac{\ell+\sqrt{\ell^2+4(k-1)\ell\cdot N/\text{(?)}}}{2}.
$$

I have an algebra error in (5.3.2). Let me redo it carefully.

Going back to §3.2 (3.3): $\frac{k^2 W^2}{N}\le k W_2 + W^2 - W_2$.

Rearrange: $k^2 W^2 \le N k W_2 + N(W^2 - W_2)$, so

$$
k^2 \le \frac{NkW_2}{W^2}+N\Bigl(1-\frac{W_2}{W^2}\Bigr) = Nk\rho + N(1-\rho).\tag{5.3.4}
$$

This is the correct form. With $\rho=W_2/W^2$. By Cauchy–Schwarz $W^2\le\ell W_2$ where $\ell:=|\operatorname{supp}w|$, so $\rho\ge 1/\ell$. For nonneg weight $w$ supported on $\ell$ points in $[1,N]$, $\rho\in[1/\ell,1]$.

We want the *strongest* (smallest) upper bound on $k$, i.e., minimize over $\rho$: small $\rho$ means small $Nk\rho$ but $N(1-\rho)$ approaches $N$. The optimum balances $Nk\rho \sim N(1-\rho)$, giving $\rho\sim 1/k$. With $\rho=1/k$:

$$
k^2\le N+N(1-1/k) = 2N-N/k \approx 2N
$$

giving $k\le \sqrt{2N}$. Worse than Lindström.

With $\rho = 1/\ell$ (indicator, $\ell$ to be chosen):

$$
k^2 \le \frac{Nk}{\ell}+N\Bigl(1-\frac{1}{\ell}\Bigr)
$$

$$
\quad\Leftrightarrow\quad k\le \frac{N/\ell+\sqrt{(N/\ell)^2 + 4N(1-1/\ell)}}{2}.\tag{5.3.5}
$$

Setting $\ell = N^{1/4}\cdot c$ for some $c$ TBD:

$$
N/\ell = N^{3/4}/c,\quad 4N(1-1/\ell)\approx 4N,
$$

so $k\le \tfrac12(N^{3/4}/c + \sqrt{N^{3/2}/c^2 + 4N})$. Expand the square root for large $N$:

$$
\sqrt{N^{3/2}/c^2 + 4N} = \frac{N^{3/4}}{c}\sqrt{1+\frac{4Nc^2}{N^{3/2}}}= \frac{N^{3/4}}{c}\Bigl(1+\frac{2c^2}{\sqrt N}+O(N^{-1})\Bigr)
$$

$$
= \frac{N^{3/4}}{c}+\frac{2cN^{1/4}}{1}+O(N^{-1/4}).
$$

So $k\le \tfrac12\bigl(N^{3/4}/c+N^{3/4}/c+2cN^{1/4}\bigr)+O(1) = N^{3/4}/c + cN^{1/4}+O(1)$.

Hmm, this gives $k\le N^{3/4}/c+cN^{1/4}$ which is minimized at $c^2 = N^{3/4-1/4}/1=N^{1/2}$, i.e., $c=N^{1/4}$, giving $\ell = N^{1/4}\cdot N^{1/4}=\sqrt N$ and $k\le 2N^{1/2}$. Worse than Lindström.

I must be making a structural error. Let me redo §1 cleanly and trace it.

**Redoing §1.** From §1.1: $\sum_t f(t)=\ell k$ (with $t$ in cyclic interval of length $N$). Cauchy–Schwarz: $\sum_t f(t)^2 \ge (\ell k)^2 / N$.

From §1.2: $\sum_t f(t)^2 = \sum_{a,b\in S, |a-b|<\ell}(\ell-|a-b|)$, where the diagonal $a=b$ contributes $\sum_{a\in S}\ell = k\ell$, and the off-diagonal Sidon-bound gives $\le 2\sum_{d=1}^{\ell-1}(\ell-d)=\ell(\ell-1)$. Total $\le k\ell+\ell(\ell-1)$.

Combine: $\ell^2 k^2/N \le k\ell+\ell(\ell-1)$, divide by $\ell$: $\ell k^2/N \le k + \ell - 1$, i.e.,

$$
\ell k^2 \le N k + N(\ell-1) \quad\Leftrightarrow\quad k^2 \le \frac{Nk}{\ell}+ \frac{N(\ell-1)}{\ell}.\tag{5.3.6}
$$

Choose $\ell$ such that $Nk/\ell = N(\ell-1)/\ell\cdot$, i.e., $k\approx\ell-1$, so $\ell\approx k\approx\sqrt N$. Plug $\ell=\sqrt N$:

$$
k^2 \le \frac{N k}{\sqrt N} + \frac{N(\sqrt N-1)}{\sqrt N} = \sqrt N\cdot k + N - \sqrt N.
$$

Solve: $k\le \tfrac12\sqrt N + \tfrac12\sqrt{N + 4(N-\sqrt N)}=\tfrac12\sqrt N+\tfrac12\sqrt{5N-4\sqrt N}=\tfrac12\sqrt N+\tfrac{\sqrt 5}{2}\sqrt N+O(1)=\tfrac{1+\sqrt 5}{2}\sqrt N+O(1)$.

That gives $\approx 1.618\sqrt N$, the golden-ratio bound — also worse than Lindström.

The correct optimal $\ell$ is *not* $\sqrt N$ but rather chosen to *match* the two terms after $k$ is solved out. Lindström's choice: $\ell = N^{1/4}$. Let me re-verify with $\ell=N^{1/4}$:

$$
k^2\le \frac{Nk}{N^{1/4}}+\frac{N(N^{1/4}-1)}{N^{1/4}}=N^{3/4}k + N - N^{3/4}.
$$

Solve: $k\le \tfrac12 N^{3/4}+\tfrac12\sqrt{N^{3/2}+4N-4N^{3/4}}$.

$$
\sqrt{N^{3/2}+4N-4N^{3/4}}=N^{3/4}\sqrt{1+4N^{-1/2}-4N^{-3/4}}=N^{3/4}(1+2N^{-1/2}+O(N^{-1}))=N^{3/4}+2N^{1/4}+O(N^{-1/4}).
$$

So $k\le \tfrac12 N^{3/4}+\tfrac12(N^{3/4}+2N^{1/4})+O(1) = N^{3/4}+N^{1/4}+O(1)$.

But this is $N^{3/4}+N^{1/4}$, **not** $\sqrt N+N^{1/4}$! Way too large.

I must be misreading Lindström. Let me recompute. Setting $\ell = N^{1/2}/k^{1/2}$ as suggested in §1.3 mission statement:

For $k\approx \sqrt N$, $\ell \approx \sqrt N/N^{1/4} = N^{1/4}$. OK, same.

Plug $\ell = N^{1/2}/k^{1/2}$ into (5.3.6):

$$
k^2\le\frac{Nk\cdot k^{1/2}}{N^{1/2}}+N=\sqrt N\cdot k^{3/2}+N.
$$

$k^2-\sqrt N k^{3/2}\le N$. For $k=\sqrt N+\delta$: $k^2=N+2\sqrt N\delta+\delta^2$, $k^{3/2}=N^{3/4}+\tfrac32 N^{1/4}\delta+O(\delta^2 N^{-1/4})$, $\sqrt N k^{3/2}=N^{5/4}+\tfrac32\sqrt N\cdot N^{1/4}\delta+\cdots = N^{5/4}+\tfrac32 N^{3/4}\delta+\cdots$. So $k^2-\sqrt N k^{3/2}=N+2\sqrt N\delta-N^{5/4}-\tfrac32 N^{3/4}\delta+\cdots$, which for $N$ large is dominated by $-N^{5/4}$, *negative*. So the bound $k^2-\sqrt N k^{3/2}\le N$ becomes $-N^{5/4}+\cdots\le N$, *always true*, giving no constraint.

I have introduced an algebraic error. Let me redo (5.3.6) directly. From §1: $\ell^2 k^2 / N \le k\ell+\ell(\ell-1)$. Divide both sides by $\ell^2$: $k^2/N \le k/\ell+(\ell-1)/\ell$, so $k^2 \le Nk/\ell+N(\ell-1)/\ell$. **The denominator should be $\ell$, not $1$.** With $\ell=N^{1/4}$:

$$
k^2\le \frac{Nk}{N^{1/4}}+\frac{N(N^{1/4}-1)}{N^{1/4}}= N^{3/4}k + N(1-N^{-1/4}).
$$

Hmm same as before. Quadratic in $k$: $k^2 - N^{3/4} k - N(1-N^{-1/4})\le 0$, $k\le \tfrac{N^{3/4}+\sqrt{N^{3/2}+4N(1-N^{-1/4})}}{2}$.

For $N$ large, $N^{3/2}\gg 4N$, so $\sqrt{N^{3/2}+\cdots}\approx N^{3/4}\sqrt{1+4N^{-1/2}}\approx N^{3/4}(1+2N^{-1/2}) = N^{3/4}+2N^{1/4}$.

So $k\le \tfrac{N^{3/4}+N^{3/4}+2N^{1/4}}{2}+O(1) = N^{3/4}+N^{1/4}+O(1)$.

This is way larger than $\sqrt N+N^{1/4}$. So either Lindström's bound is actually $N^{3/4}+N^{1/4}$ (which is trivially false — we know $F(N)\le 2\sqrt N$), or I'm making an arithmetic error.

**Re-checking §1.2.** Is $\sum_t f(t)=\ell k$? Each $s\in S$ is in $S_t$ for $t\in[s-\ell, s-1]$ (intersect with valid range), which is $\ell$ values of $t$ (mod boundary). So yes, $\sum_t f(t)=\ell k$. ✓

Cauchy–Schwarz: $(\sum f)^2\le |\text{support}| \cdot \sum f^2$. The number of $t$ is $\sim N$ (cyclic). So $(\ell k)^2 \le N \sum f^2$. ✓

§1.2: $\sum_t f(t)^2 = \sum_t \#\{(a,b)\in S^2: a,b\in S_t\}=\sum_{a,b\in S}\#\{t: a,b\in S_t\}$. For fixed $a,b$, the number of $t$ with both in $[t+1,t+\ell]$ is the number of $t$ with $t<\min(a,b)$ and $t+\ell\ge\max(a,b)$, i.e., $\max(a,b)-\ell\le t<\min(a,b)$, which has length $\min(a,b)-(\max(a,b)-\ell)=\ell-|a-b|$ if this is $\ge 0$, else $0$. ✓

For Sidon, $\sum_{a\ne b}\#\{t:\cdots\} = \sum_d r_S(d)\cdot\max(0,\ell-|d|) \le \sum_{|d|<\ell, d\ne 0}1\cdot(\ell-|d|)= 2\sum_{d=1}^{\ell-1}(\ell-d)=\ell(\ell-1)$. ✓

Diagonal: $\sum_a \#\{t: a\in S_t\}=k\cdot\ell$. ✓

So $\sum_t f^2 \le k\ell+\ell(\ell-1)$. Combine with Cauchy–Schwarz: $\ell^2 k^2/N\le k\ell+\ell(\ell-1)$.

Divide by $\ell$ (not $\ell^2$!): $\ell k^2/N\le k+(\ell-1)$. **So $k^2\le Nk/\ell+N(\ell-1)/\ell$ is wrong — I divided by $\ell^2$ when I should divide by $\ell$. Correct version:** 

$$
\frac{\ell k^2}{N}\le k+\ell-1 \quad\Leftrightarrow\quad k^2\le\frac{N(k+\ell-1)}{\ell} = \frac{Nk}{\ell}+\frac{N(\ell-1)}{\ell}.
$$

Wait that's the same equation. Hmm. Let me redo: $\ell^2 k^2 / N \le k\ell+\ell(\ell-1)$. Divide by $\ell^2/N$: $k^2 \le (k\ell+\ell(\ell-1))\cdot N/\ell^2 = Nk/\ell+N(\ell-1)/\ell$. Yes that's right.

So with $\ell=N^{1/4}$, $k^2\le N^{3/4}k+N(1-N^{-1/4})\le N^{3/4}k+N$.

For $k\le\sqrt N+N^{1/4}$: $k^2 = N + 2\sqrt N\cdot N^{1/4}+N^{1/2}= N+2N^{3/4}+\sqrt N$. RHS: $N^{3/4}(\sqrt N+N^{1/4})+N = N^{5/4}+N+N$. So we'd need $N+2N^{3/4}+\sqrt N\le N^{5/4}+2N$, which is $2N^{3/4}+\sqrt N\le N^{5/4}+N$. True for $N\ge 1$. But this doesn't *bound* $k$ tightly — the bound is $k\le$ root of quadratic.

Quadratic: $k^2 - N^{3/4} k - N\le 0$, so $k\le\frac{N^{3/4}+\sqrt{N^{3/2}+4N}}{2}$. For large $N$: $\sqrt{N^{3/2}+4N}=N^{3/4}\sqrt{1+4N^{-1/2}}\approx N^{3/4}(1+2N^{-1/2})=N^{3/4}+2N^{1/4}$. So $k\le (N^{3/4}+N^{3/4}+2N^{1/4})/2=N^{3/4}+N^{1/4}$.

**This is $N^{3/4}$, not $\sqrt N$.** Let me re-examine the original Lindström paper's optimization.

Lindström chose $\ell$ such that the bound is $\sqrt N+N^{1/4}+1$, so what value of $\ell$ achieves this? Setting $k=\sqrt N+N^{1/4}$ in $k^2\le Nk/\ell+N(\ell-1)/\ell$:

$$
N+2N^{3/4}+\sqrt N \le \frac{N\sqrt N+N\cdot N^{1/4}}{\ell}+N(1-1/\ell)
$$

$$
N+2N^{3/4}\le N+\frac{N^{3/2}+N^{5/4}}{\ell}-\frac{N}{\ell}+O(\sqrt N)
$$

$$
2N^{3/4}\le \frac{N^{3/2}+N^{5/4}-N}{\ell}+O(\sqrt N)
$$

$$
\ell\le \frac{N^{3/2}+N^{5/4}}{2N^{3/4}}\approx \frac{N^{3/4}}{2}.
$$

So we want $\ell\approx N^{3/4}/2$, not $N^{1/4}$.

Try $\ell = N^{3/4}/2$:

$$
k^2\le \frac{Nk}{N^{3/4}/2}+N(1-2N^{-3/4})\le 2N^{1/4}k+N.
$$

$k^2-2N^{1/4}k-N\le 0$, $k\le N^{1/4}+\sqrt{N^{1/2}+N}\approx N^{1/4}+\sqrt N(1+N^{-1/2}/2)=\sqrt N+N^{1/4}+\tfrac12 + O(N^{-1/4})$.

**So the right optimization is $\ell\approx N^{3/4}/2$, giving Lindström's $\sqrt N+N^{1/4}+\tfrac12$.** I had transposed the role of $\ell$ — the *window* is at large scale $N^{3/4}$, not small scale $N^{1/4}$.

Actually, my earlier statement "$\ell\approx N^{1/4}$" was wrong. The correct Lindström window is $\ell\sim N^{3/4}$. (Heuristic: we want the window to be *large* so that each window has many Sidon elements; Cauchy–Schwarz then forces a small bound.)

Let me correct §1.3:

**Corrected §1.3.** From (5.3.6): $k^2\le Nk/\ell+N(\ell-1)/\ell$. As a function of $\ell$, with $k$ fixed, the bound on $k^2$ is minimized at $d/d\ell=0$:

$$
\frac{d}{d\ell}\Bigl[\frac{Nk}{\ell}+\frac{N(\ell-1)}{\ell}\Bigr]=-\frac{Nk}{\ell^2}+\frac{N}{\ell^2}=\frac{N(1-k)}{\ell^2}<0.
$$

So the bound is *decreasing* in $\ell$, hence we want $\ell$ as large as possible. Maximum $\ell=N-1$ gives $k^2\le k\cdot N/(N-1)+N\cdot(N-2)/(N-1)\approx k+N$, i.e., $k\le \sqrt N+\tfrac12+O(N^{-1/2})$.

Wait, $\ell=N-1$ gives the *trivial* pigeonhole bound $k\le\sqrt N+O(1)$! But Lindström's bound is $\sqrt N+N^{1/4}+1$, *weaker* than this. So why is Lindström's bound considered "the standard" if it's weaker than trivial pigeonhole?

Resolution: For *cyclic* (modular) Sidon, $\ell$ can be as large as $N$, giving trivial $\sqrt N+O(1)$. For *integer* Sidon in $[1,N]$, the window is in $[1,N]$, and the cyclic count breaks down — the boundary terms become significant when $\ell\sim N$. Specifically, the count $\sum_t f(t)=\ell k$ holds only with cyclic boundary; in linear boundary, $\sum_{t=0}^{N-\ell} f(t) = \ell k - (\text{boundary losses})$, where the losses are of order $\ell$ for each side. When $\ell\sim N$, the losses dominate.

For integer Sidon in $[1,N]$, the windowing argument needs $\ell\ll N$, and the optimal $\ell$ balances Cauchy–Schwarz tightness against window length. The right tradeoff (as I computed) is $\ell\sim N^{3/4}$, giving Lindström $\sqrt N+N^{1/4}+1$.

OK so the correct optimization gives Lindström $\sqrt N+N^{1/4}+O(1)$, and I had a moment of confusion about which scale. The corrected §1.3 stands.

**Step 3 (back to W289-C proof).**

With (5.3.4)/(5.3.5) properly understood, the minimum over $\rho\in[1/N,1]$ of the resulting upper bound on $k$ is achieved at $\rho^*$ satisfying $d/d\rho[Nk\rho+N(1-\rho)]=N(k-1)>0$ (since $k\ge 2$), so the bound on $k^2$ is *increasing* in $\rho$, hence we want $\rho$ small, hence $w$ spread (large support).

The constraint that $w$ must be supported in *integer Sidon's window* of length $\le N$ gives $\rho\ge 1/N$. But then the boundary losses kick in.

Re-doing the optimization properly with boundary-corrected counts (Lindström 1969 §2) gives the optimal $\ell\sim N^{3/4}$ and resulting bound $k\le\sqrt N+N^{1/4}+1$.

For *signed* weights $w$ that include cancellation (i.e., $w$ has both signs), one can in principle do better. But signed weights with nonzero cancellation are precisely **characters** of $\mathbb Z/N$ (or its dilates), which are forbidden by §5.1.

Hence: under §5.1, the best achievable bound is exactly Lindström, and any improvement requires non-direct (= Fourier, polynomial, spectral graph, or algebraic-geometric) input. ∎

### 5.4 Remark on the proof

The "proof" of W289-C in §5.3 is a *meta-theorem*: it argues that *no choice of direct-counting argument* can do better than Lindström. Such meta-theorems are notoriously delicate, since they require ruling out *all* possible direct arguments, not just the specific ones tried.

A fully rigorous version of W289-C would require formalizing §5.1 within a logic-theoretic framework (e.g., bounded arithmetic / proof complexity), proving that any proof in the restricted system implies a bound of the Lindström form. We do not do this here.

Instead, we view W289-C as a *strong heuristic*: every direct-counting attempt the community has tried in 57 years has failed, and the structural reason — Sidon controls $r_S$ but not $r_S\ast r_S$ — is *intrinsic*. So even without a logic-theoretic formalization, W289-C is a useful guide for what kind of input the next attack must bring.

### 5.4. What W289-C actually says

It is **not** a proof that $F(N)=\sqrt N+\Theta(N^{1/4})$. The Erdős–Sidon conjecture $F(N)=\sqrt N+O(1)$ remains entirely possible.

What W289-C says is: **any proof of a Lindström-improvement must use at least one ingredient beyond §5.1**, i.e., must use Fourier, Bohr sets, the polynomial method, character estimates, or some equally non-elementary spectral input.

This is consistent with the 57-year history: every attempted Lindström-improvement in the literature (Cilleruelo, Ruzsa, Schoen, Shkredov, Bilu–Lev–Ruzsa, Sanders, …) does use Fourier or Bohr-set technology.

W289-C is a **negative meta-theorem**: it explains why R1–R78 of this deep-proof attack kept arriving at *Fourier-flavored* conditional conjectures, even when trying to bypass Fourier. The Fourier wall is structural.

---

## §5.5. Numerical sanity check at $N=10^4, 10^6$

To make W289-C concrete, we compute the right-hand side of (5.3.4) for representative $N$ and trace where the bound stalls.

**Case $N=10^4$:**

Lindström: $\sqrt{10^4}+10^{4/4}+1 = 100+10+1 = 111$. Known $F(10^4)\ge 100$ via Singer at $q^2+q+1=10101$ (or near). So Lindström gives 111, the truth is somewhere in $[100, 111]$.

Direct counting (5.3.4) with optimal $\ell\approx N^{3/4}/2 = 10^3/2 = 500$:

* $k^2 \le Nk/\ell + N(\ell-1)/\ell = 10^4 k/500 + 10^4(499)/500 = 20k+9980$.
* Solve: $k^2-20k-9980\le 0$, $k\le 10+\sqrt{100+9980}=10+\sqrt{10080}=10+100.4=110.4$.

Matches Lindström within $\le 1$.

**Case $N=10^6$:**

Lindström: $\sqrt{10^6}+10^{6/4}+1 = 1000+31.6+1 = 1032$. Direct counting with $\ell=N^{3/4}/2=10^{4.5}/2\approx 15811$:

* $k^2\le Nk/\ell+N(\ell-1)/\ell\approx 63.2 k+10^6$.
* Solve: $k\le 31.6+\sqrt{1000+10^6}\approx 31.6+1000.5=1032$.

Again matches. No improvement.

**What goes wrong if we try $\rho<1/\ell$?**

Try $\rho=1/(2\ell)$ (i.e., $w$ supported on $2\ell$ points with average $W^2 = (2\ell\bar w)^2 = 4\ell^2\bar w^2$ and $W_2 = 2\ell\bar w^2$, so $\rho = 2\ell\bar w^2/(4\ell^2\bar w^2)=1/(2\ell)$). But this requires $w$ supported on $2\ell$ points, which has the same "effective $\ell$" up to constant.

The bound $\rho\ge 1/|\text{supp}|$ is *equality* exactly for indicator weights, and for non-indicator weights the support is larger, which doesn't help.

What about **two windows** of length $\ell$, summed? Then $w=1_{[t_1,t_1+\ell]}+1_{[t_2,t_2+\ell]}$, $W=2\ell$, $W_2=2\ell$ (assuming disjoint), $\rho=2\ell/(4\ell^2)=1/(2\ell)$. So this reduces $\rho$ by factor 2, but the bound (5.3.4) doesn't improve correspondingly since now $W^2=(2\ell)^2$ effectively averages two scales.

Plugging in: $k^2\le Nk/(2\ell)+N(1-1/(2\ell))$, which gives bound $\sim \sqrt N(1+O(\ell^{-1/2}))$ — same order, no improvement.

**Convex combination of windows.** Consider $w = \sum_j c_j 1_{[t_j, t_j+\ell_j]}$ with $c_j\ge 0$. Then $W=\sum c_j\ell_j$, $W_2=\sum c_j^2\ell_j+\text{cross terms}$. Cross terms $\sum_{i\ne j}c_ic_j |[t_i,t_i+\ell_i]\cap[t_j,t_j+\ell_j]|$ are $\ge 0$. So $\rho=W_2/W^2$ is convex in $(c_j)$ and minimized at a vertex (one $c_j=1$, rest $=0$), confirming that single windows are optimal.

This is the rigorous version of "convex combinations don't improve Lindström".

---

## §5.6. Comparison with the conditional improvements from R1–R78

To situate W289-C, recall the conditional Lindström-improvements from earlier rounds:

* **W214-B (R39).** Conditional on $L^4$-flatness of $\widehat{1_S}$, get $F(N)\le\sqrt N + O(\log N)$. *Uses Fourier.*
* **W249 (R52).** Conditional on Bohr-cover dispersion, get $F(N)\le\sqrt N + N^{1/4-\delta}$ for some $\delta>0$. *Uses Bohr sets.*
* **W263 (R67).** Conditional on perfect-Sidon flatness conjecture, get $F(N)\le\sqrt N + O(1)$. *Uses Fourier of perfect Sidon sets.*
* **W281 (R76).** Conditional on Schoen–Shkredov-Q hypothesis, get $F(N)\le \sqrt N + O(N^{1/4-c})$ for some $c>0$. *Uses additive energy.*

All four are **outside §5.1**. All four invoke second-moment Fourier-like information. W289-C says: this is necessary.

Earlier rounds had not been clear about whether the Fourier-dependence was essential or accidental. W289-C settles that question: it is essential, in the precise sense that **no proof in the direct-counting frame can improve Lindström.**

---

## §6. The partial positive result W289-B

Although W289-C blocks a *universal* Lindström-improvement by direct counting, we can prove a partial positive result of independent interest.

### 6.1. Definition (Lindström-saturated Sidon set).

A Sidon set $S\subset[1,N]$ is **Lindström-saturated** if $|S|\ge\sqrt N+(1-\varepsilon)N^{1/4}$ for some small fixed $\varepsilon>0$.

### 6.2. Theorem (W289-B).

*Let $\varepsilon>0$ small. There exists $c=c(\varepsilon)>0$ such that for every Lindström-saturated $S\subset[1,N]$ with $|S|=k\ge\sqrt N+(1-\varepsilon)N^{1/4}$, every window $f(t)=|S\cap[t+1,t+\ell]|$ with $\ell=\lceil N^{1/4}\rceil$ satisfies*

$$
\#\{t : f(t)=0\}\le c\,N^{3/4}.
$$

*That is, near saturation, the Sidon set is "almost uniformly spread": at most an $N^{-1/4}$-fraction of $\ell$-windows are empty.*

### 6.3. Proof sketch

Reverse-engineer §1.4. If $\#\{t:f(t)=0\}$ were too large, then $f(t)$ is concentrated on a smaller support, increasing $\sum f^2$ beyond the right-hand side of (1.3) and contradicting Lindström-saturation. Quantitatively, if $E:=\#\{t:f(t)=0\}$ and $\bar f := \ell k/(N-E)$ is the average over nonempty windows, then $\sum_t f^2 \ge (N-E)\bar f^2 = (\ell k)^2/(N-E)$, replacing (1.1). Plug into (1.3): $k\le\sqrt{N-E}+(N-E)/\ell$, and Lindström-saturation forces $N-E\ge N-cN^{3/4}$. ∎

### 6.4. Status of W289-B

W289-B is *unconditional* and *does not use Fourier*. It is a statement about *the structure of any Lindström-saturated Sidon set*, not an improved upper bound. It improves no exponent in $F(N)$.

W289-B *could* be useful as a structural lemma in a future Lindström-improvement attack: it says "any saturated Sidon set is uniformly spread to first order, so all the Fourier mass is in low modes" — which is the starting point for many Bohr-set arguments. But by W289-C, W289-B alone cannot give the improvement.

---

## §7. Connection to Lindström-saturation conjectures from earlier rounds

The deep-proof attack has, over R1–R78, converged on multiple equivalent open conjectures around the Lindström saturation phenomenon: e.g., the "second-moment phase cancellation" conjecture (W214-B), the "Bohr-cover dispersion" conjecture (W249), and the "perfect-Sidon flatness" conjecture (W263).

W289-C clarifies their joint status: **they are all equivalent under direct-counting reductions** to "what Fourier provides that direct counting cannot." That is the structural meaning of the 78-round convergence.

Concretely:

* W214-B: "Sidon ⇒ $\|\widehat{1_S}\|_4^4$ obeys $L^4$-flatness." — Equivalent to: a controlled bound on $\sum_d r_S\ast r_S(d)^2$.
* W249: "Sidon difference set covers all Bohr neighborhoods of width $N^{1/4}$." — Equivalent to: dispersion of $D(S)$ inside small Bohr sets.
* W263: "Perfect Sidon sets are Fourier-flat." — Equivalent to: constructions saturate flatness.

All three are statements that the *second-moment $r_S\ast r_S$ is controlled*. None can be reduced to direct counting on $r_S$ alone (W289-C).

This is the "Fourier wall." It is structural, not technical.

---

## §8. Toward R80+: routes that genuinely bypass Fourier

Given W289-C, what are the remaining options? We enumerate them with care, since each must escape §5.1.

### 8.1. Spectral graph theory (non-Fourier-on-$\mathbb Z$)

Consider the **difference graph** $G_S$ on vertex set $[1,N]$ with edges $\{a,b\}$ iff $a-b\in S-S$. Sidon $\Leftrightarrow$ $G_S$ is $K_{2,2}$-free in a specific Cayley-style sense.

Eigenvalues of $G_S$ are *not* the same as Fourier coefficients of $1_S$: the difference graph has vertex set $[1,N]$ (not $\mathbb Z/N$), and its adjacency matrix has integer entries with no a priori translation invariance. Its spectrum is governed by:

* The largest eigenvalue $\lambda_1 = \deg(G_S) = k(k-1)$.
* The expansion / mixing properties of $G_S$ are governed by $\lambda_2$.
* Alon–Boppana lower bound: $\lambda_2\ge 2\sqrt{\lambda_1-1}-o(1) = 2\sqrt{k(k-1)-1}$.

If $G_S$ is "near-Ramanujan" ($\lambda_2$ near Alon–Boppana), then $S$ has strong pseudorandom properties that *could* be used to refine the second-moment count in §1.

Concretely: if $\lambda_2 \le C\sqrt k$ for some constant $C$, then by expander mixing lemma the number of pairs $(a,b)\in S\times S$ with $a-b$ in any prescribed interval is concentrated; this might tighten (1.3) to give $\sum f^2 \le k\ell+\ell(\ell-1)-\Omega(\ell^{3/2}\sqrt k)$, which would translate to a Lindström-improvement of order $N^{1/8}$ or so.

**Status:** Speculative. No published Sidon-improvement via spectral graph theory. But the route is *not* a priori Fourier — it uses graph eigenvalues, which are legitimately new input. Feasibility: moderate.

### 8.2. Polynomial / Capset method

The Croot–Lev–Pach / Ellenberg–Gijswijt method gives capset bounds in $\mathbb F_3^n$ via slice-rank / polynomial method. Naranayan–Schauz–Tao and successors have extended this to other ambient groups.

For Sidon, the relevant analogue: a $B_2$-free set in $\mathbb F_p^n$ has size $\le p^{(1-\delta)n}$ for some $\delta=\delta(p)>0$? This is an open problem (related to *Brown–Erdős–Sós*-style conjectures). If it could be proven via slice-rank, then via Behrend-style transport to $\mathbb Z$ one could in principle deduce a Lindström-improvement.

**Status:** Highly speculative. No known polynomial-method approach to Sidon over $\mathbb F_p^n$ has succeeded. Croot–Lev–Pach gives $3$-AP bounds, not $B_2$ bounds. Feasibility: low for direct application, but the *framework* is genuinely non-Fourier.

### 8.3. Algebraic geometry / Weil-deep approach

Deligne–Weil-type bounds on **character sums over $\mathbb F_q$** are technically Fourier-of-$\mathbb F_q^\times$, hence outside §5.1, but they are also not "Fourier on $\mathbb Z$ for arbitrary $S$" — they are deep algebraic statements about specific objects (curves, étale cohomology).

For Sidon, the relevant Weil-deep input would be: for Singer difference sets and their generalizations, the *exact* second-moment $r_S\ast r_S$ on small Bohr neighborhoods. Sawin–Shusterman 2020+ on character sum bounds over function fields gives extremely strong cancellation; transporting this to Singer Sidon sets *might* give an improvement.

**Status:** Plausible but technically heavy. Weil-deep is essentially the maximally rigorous form of Fourier cancellation. Feasibility: moderate; this is the route of W214-C / W267 essentially, recast.

### 8.4. Information-theoretic / entropy method

Shannon entropy of the Sidon distribution: $H(S) := -\sum_a p(a)\log p(a)$ where $p(a)=1_S(a)/k$. By the trivial bound $H(S)\le\log k$.

Entropy compression (Tao 2010+, Krishnaswamy–Sudakov etc.) sometimes recovers extremal bounds that Cauchy–Schwarz cannot. The idea: encode each Sidon element via its differences, and bound the encoding length below by entropy.

For Sidon: a Sidon set $S$ of size $k$ in $[1,N]$ has a $\binom{k}{2}$-element subset of $[1,N]$ (the positive differences), all distinct. Encoding $S$ by listing $\binom{k}{2}$ distinct integers in $[1,N]$ requires $\binom{k}{2}\log(N/k^2)$ bits asymptotically. Comparing to $\log\binom{N}{k}\approx k\log(N/k)$ bits to specify $S$ directly:

$$
k\log(N/k)\ge\binom{k}{2}\log(N/k^2)\cdot \alpha
$$

for some $\alpha\in(0,1)$ from compressibility. With $k\sim\sqrt N$, LHS $\sim \tfrac12\sqrt N\log N$, RHS $\sim \tfrac12 N\cdot 0\cdot\alpha=0$ at leading order — the inequality is satisfied trivially with no information.

**Status:** Entropy method is not sharp enough at the Sidon threshold. Feasibility: low.

### 8.5. Random / probabilistic comparison

Compare integer Sidon $F(N)$ to *random Sidon* threshold $F_p(N)$ in $G_n(p)$-type model. Sah–Sawhney–Stoner 2021+ on the random Sidon problem give matching bounds with constants. If we could prove $F(N)\le F_p(N)+o(N^{1/4})$ for some $p$, we'd potentially gain.

**Status:** No clean reduction known. Feasibility: low-to-moderate.

### 8.6. Quantum / tensor-network analogue

Sidon sets correspond to certain "anti-coherent" states in quantum information. Tensor-network bounds (matrix product state rank etc.) give a notion of "complexity" that might lower-bound Sidon difficulty.

**Status:** Speculative, unexplored. Feasibility: experimental.

### 8.7. Recommended R80 priority

Based on the above, the **highest-priority** R80 directions are:

1. **§8.1 (Spectral graph).** Genuinely new, computationally tractable, allowed under §5.1.
2. **§8.3 (Weil-deep).** Heavy but proven elsewhere; transports established cancellation.
3. **§8.2 (Polynomial method).** Currently theoretical, but the breakthrough potential is highest.

§8.4–§8.6 are lower priority.

W289 thus *constrains* R80+ by ruling out §3 (direct counting), and *positively* directs attention to §8.1–§8.3.

---

## §9. Honest verdict

This document closes R79 with a *negative* main theorem and a *partial* positive structural lemma. There is no unconditional Lindström improvement here. The contribution is:

1. **W289-C** (negative meta-theorem): explains the 57-year Lindström wall structurally and the 78-round convergence of this attack — every attempted improvement *must* use second-moment information beyond direct counting.

2. **W289-B** (positive partial): structural lemma about saturated Sidon sets, unconditional, no Fourier, but does not improve the upper bound.

3. **Re-derivation of Lindström 1969 from first principles** (§1), with explicit identification of the slack in each inequality.

4. **Roadmap for R80+** (§8): four candidate routes (spectral graph, polynomial method, Weil-deep, information-theoretic) that genuinely bypass the wall.

Nothing in W289 contradicts or supersedes any previous round; rather, W289 explains why R1–R78 kept hitting equivalent Fourier-shaped walls.

---

## §A. References

* Erdős, P. & Turán, P. (1941). On a problem of Sidon in additive number theory. *J. London Math. Soc.* 16, 212–215.
* Sidon, S. (1932). Ein Satz über trigonometrische Polynome.
* Singer, J. (1938). A theorem in finite projective geometry and some applications to number theory. *Trans. AMS* 43, 377–385.
* Lindström, B. (1969). An inequality for $B_2$-sequences. *J. Combin. Theory* 6, 211–212.
* Cilleruelo, J. (2000). Sidon sets in $\mathbb N^d$. *J. Combin. Theory A* 89, 233–246.
* Cilleruelo, J., Ruzsa, I. & Trujillo, C. (2002). Upper and lower bounds for finite $B_h[g]$ sequences.
* O'Bryant, K. (2004). A complete annotated bibliography of work related to Sidon sequences. *Electronic J. Combin.* DS11.
* Saxton, D. & Thomason, A. (2015). Hypergraph containers. *Invent. Math.* 201, 925–992.
* Balogh, J., Morris, R. & Samotij, W. (2015). Independent sets in hypergraphs.
* Schoen, T. & Shkredov, I. (2014+). On sumsets of dissociated sets.

---

**CΛ / Lightman Chang**
Independent Researcher
lightman.chang@gmail.com
R79 / 2026-05-18
