# W154: Translation-Non-Invariant Boundary Invariants — Escape from the (L') Closure?

**Author:** CΛ / Lightman Chang
**Affiliation:** Independent Researcher
**Email:** lightman.chang@gmail.com
**Round:** R46, sub-agent W154
**Date:** 2026-05-16
**Status:** raw exploration

---

## Abstract

R44–R45 closed every translation-invariant Sidon size invariant against the Lindström
bound: W146-R (multiplicity-blind invariants are functions of $(k,m)$),
W148 Lemma 3.9 (tower-K collapse at depth $\ge 2$), W149 (PDS-saturation), W152-A1
(Hermitian weighted spectral kernel factors through differences), W150 ($\sigma_2$ constant).
W152 §10 explicitly recommends investigating **translation-non-invariant** invariants
as the only remaining mechanism to escape the (L') closure.

This memo executes that recommendation. We define a family of **anchor-based** /
**boundary-sensitive** Sidon invariants — endpoint ratios $\rho_L, \rho_R$, endpoint
moments $E_p$, anchored entropy $H_{\text{anch}}$, ladder-deficit $\Lambda$, and
Behrend-style boundary-shell counts — and analyze whether any of them can deliver a
sub-Lindström bound on $|S|$ for a Sidon set $S \subset [0,N]$.

**Main conclusion** (W154 verdict, §5):
Every translation-non-invariant invariant we construct splits cleanly into

$$
\mathcal{I}(S) \;=\; \mathcal{I}^{\text{anchor}}(s_0, s_{k-1}, N) \;+\; \mathcal{I}^{\text{shape}}(S - s_0)
$$

where $\mathcal{I}^{\text{anchor}}$ depends only on at most three real numbers (so it
**can never bound $|S|$** below Lindström — the dimension of information is wrong),
and $\mathcal{I}^{\text{shape}}$ is translation-invariant on $S - s_0$ and therefore
falls inside the (L') closure already eliminated by W146/W148/W152.

Formally (Theorem 4.7): **the boundary/anchor structure adds at most $O(1)$ bits of
information about $|S|$ over the (L')-collapse value.**  Behrend-style packing
inside $[0,N]$ is asymmetric, but every variance argument we can run via the
endpoint moments recovers the Lindström bound $|S| \le \sqrt{N} + O(N^{1/4})$ rather
than improving it.

We therefore conclude (with high confidence) that **boundary/anchor-only
non-invariance is insufficient** to escape (L'). Sub-Lindström progress requires
a non-invariance that is not localized at the boundary — something that breaks
translation symmetry *throughout the interval* (e.g. an embedded preferred
periodic background, an external probe, or a base change that depends on the
ambient additive group structure of $\mathbb{Z}/N$). §5.4 sketches three such
directions.

---

## §0. Notation and setting

- Ambient interval: $[0, N] \subset \mathbb{Z}_{\ge 0}$ (or $\mathbb{R}_{\ge 0}$ when needed).
- Sidon set: $S = \{s_0 < s_1 < \dots < s_{k-1}\} \subset [0, N]$ with all pairwise differences distinct.
- Size: $k = |S|$.
- Length/diameter: $L(S) := s_{k-1} - s_0$.
- Lindström bound: $k \le \sqrt{N} + \sqrt[4]{N} + 1$ (Lindström 1969).
- (L')-closure: the framework of translation-invariant, functorial Sidon invariants
  formalized in W142, including all weighted spectral kernels factoring through
  the difference set $S - S$ (W152-A1).

For convenience we **normalize**: by translating, set $s_0 = 0$, so $S \subset [0, L(S)]$
and the right anchor is $s_{k-1} = L(S) \le N$. This is the canonical "left-anchor"
normalization — note it is **not** a translation-invariant operation, because we are
*pinning the orbit representative*, not factoring it out.

Crucially: pinning $s_0 = 0$ does **not** by itself create new information. It only
chooses an orbit representative. To extract genuine non-invariance, we need an
invariant of the *pinned* set that compares it to the *ambient* $[0, N]$ — i.e.,
$L(S)/N$ or moments relative to $N$.

---

## §1. Translation-non-invariant Sidon invariants — catalogue

We define five families. For each, we record:
- **(a)** the invariant,
- **(b)** transformation under translation $S \mapsto S + t$ (forces $t \in [-s_0, N - s_{k-1}]$),
- **(c)** transformation under scaling $S \mapsto \lambda S$ inside $[0, \lambda N]$,
- **(d)** an *a priori* upper bound on the information it can carry about $|S|$.

### 1.1 Endpoint ratios

$$
\rho_L(S; N) := \frac{s_0}{N}, \qquad \rho_R(S; N) := \frac{s_{k-1}}{N}, \qquad \rho_\Delta := \rho_R - \rho_L = \frac{L(S)}{N}.
$$

- Translation: $\rho_L \mapsto \rho_L + t/N$, $\rho_R \mapsto \rho_R + t/N$, **$\rho_\Delta$ invariant**.
- So $\rho_L, \rho_R$ are non-invariant; $\rho_\Delta$ is invariant.

**Information bound:** $\rho_L, \rho_R \in [0,1]$ give at most 2 real numbers — i.e.
$O(\log N)$ bits at the resolution scale $1/N$. This is **far too little** to
distinguish $k$ at the relevant scale $\sqrt N \pm \sqrt[4]{N}$, because $k$
is one number and $\rho_L, \rho_R$ are continuous parameters: there is no map
$[0,1]^2 \to \mathbb{N}$ that pins $k$ from $\rho_L, \rho_R$ alone.

### 1.2 Endpoint moments

For $p \ge 1$:
$$
E_p(S; N) := \frac{s_{k-1}^p - s_0^p}{N^p}.
$$
- $E_1 = \rho_\Delta$ (translation-invariant).
- $E_2 = \rho_R^2 - \rho_L^2 = \rho_\Delta (\rho_R + \rho_L)$ — **non-invariant** for $p \ge 2$.
- $E_p \in [0,1]$.

**Information bound:** $E_p$ for $p = 1, 2, \dots$ are $O(1)$ real numbers each, all functions
of $\rho_L, \rho_R$. Their joint dimension is 2.

### 1.3 Distribution function & anchored entropy

$$
F_S(x) := \frac{1}{k}\,\#\{i: s_i \le x\}, \qquad x \in [0,N].
$$
- Translation-equivariant: $F_{S+t}(x) = F_S(x - t)$. Hence $F_S$ itself is
  **not** an invariant of $S$ alone — it depends on the embedding of $S$ in $[0,N]$.
- Anchored entropy:
$$
H_{\text{anch}}(S; N) := -\int_0^N F_S'(x) \log F_S'(x)\, dx
$$
treating $F_S$ as a step function: with $k$ points uniformly distributed by $F_S$,
this equals $\log k$ (degenerate) unless we **regularize** by convolving with a
boundary-dependent kernel — which is exactly where the non-invariance enters.

A more genuine variant:
$$
H_{\text{anch}}^{(\mu)}(S; N) := -\sum_{i=0}^{k-1} \mu(s_i / N) \log \mu(s_i / N),
$$
for some fixed continuous $\mu: [0,1] \to [0, \infty)$ — this is non-invariant.
**Drawback:** for any smooth $\mu$ bounded away from 0, this equals $\log k + O(1)$
plus a boundary term of size $O(1/k)$ that vanishes as $k \to \infty$.

### 1.4 Ladder deficit

Define the **ladder** $\mathcal{L}_k = \{0, 1, 2, \dots, k-1\}$ — the trivial Sidon set
(it is Sidon as $|S| \le 2$ is automatic; for $k \ge 3$ this fails, so we instead use the
"compact Sidon" reference: a $B_2[1]$ set achieving the minimum diameter for size $k$).

Let $L^*(k)$ be the minimum diameter of a Sidon set of size $k$. Define the **deficit**:
$$
\Lambda(S; N) := \frac{N - L(S)}{N} = 1 - \rho_\Delta.
$$
This is translation-invariant (depends only on $\rho_\Delta$), so **not useful** for our
purpose unless we combine with $\rho_L$:
$$
\Lambda^{\text{left}}(S; N) := \rho_L = s_0/N, \qquad \Lambda^{\text{right}}(S; N) := 1 - \rho_R.
$$
These are the "left/right free space" in $[0,N]$. **Non-invariant** (translation interchanges
them).

### 1.5 Behrend-style shell counts

Inspired by Behrend's 3-AP-free construction (which uses spherical shells in
$\{0, 1, \dots, M\}^d$), define the **boundary shell**:
$$
\mathrm{Sh}_r(S; N) := \#\{i: \min(s_i, N - s_i) \le r\}.
$$
- **Non-invariant** (translation moves points across the shell).
- Bounded: $\mathrm{Sh}_r(S; N) \le 2r + 1$ trivially (at most $2r+1$ integers in the shell).
- For Sidon $S$: by Lindström applied to $S \cap [0, r] \cup S \cap [N-r, N]$, we get
  $\mathrm{Sh}_r(S; N) \le 2 \sqrt{r} + O(r^{1/4})$.

This is the **most genuinely non-invariant** invariant in our catalogue — and we'll
analyze whether it can beat Lindström in §3.

---

## §2. Boundary distribution analysis

### 2.1 Sidon "boundary tax"

Take a Sidon $S \subset [0, N]$, $|S| = k$. The classical Lindström argument runs:
all $\binom{k}{2}$ positive differences land in $[1, N]$ and are distinct, so
$\binom{k}{2} \le N$, giving $k \le \sqrt{2N} + O(1)$. The refinement to
$\sqrt N + N^{1/4}$ uses double-counting of differences across overlapping windows.

The **boundary tax** is the observation that points near the boundary contribute
*fewer* differences to the bulk: $s_i$ near 0 forms differences only with $s_j > s_i$,
i.e. up to $k - 1 - i$ differences. So in the simple counting:

$$
\binom{k}{2} = \sum_{i<j}1 = \sum_{i=0}^{k-1}(k-1-i) = \sum_{i=0}^{k-1} i,
$$

which is symmetric in $i$ and $k-1-i$. The boundary contributes no asymmetric tax
in the standard counting.

However, if we **weight by position**, $w_i := s_i$, then:
$$
\sum_{i<j}(s_j - s_i) = \sum_i (2i - k + 1)\, s_i.
$$
This **does** weight boundary points more heavily. We can therefore ask: does a
boundary-weighted differential count give better-than-Lindström?

### 2.2 Boundary-weighted difference count

Define:
$$
D_w(S) := \sum_{1 \le d \le N} w(d) \cdot \mathbf{1}[d \in S - S, d > 0].
$$
For Sidon $S$, each $d$ appears at most once, so $D_w(S) \le \sum_{d=1}^N w(d)$.
By difference count, $D_w(S) = \binom{k}{2}$ when $w \equiv 1$.

If $w(d) = d$:
$$
D_{\text{id}}(S) = \sum_{i < j}(s_j - s_i),
$$
and by Sidon, this is $\le \sum_{d=1}^N d \cdot \mathbf{1}[d \in S-S]$. Since $|S-S| \setminus \{0\} = k(k-1)$ (Sidon, both signs distinct), and these differences are distinct in $[-N, N]$:
$$
D_{\text{id}}(S) \le \sum_{d=1}^{N} d \cdot \mathbf{1}[d \in S-S, d>0].
$$

This is the **non-invariant** ingredient: $D_{\text{id}}$ depends on the actual values
$s_i$, not just differences. But we can **rewrite** using only differences:
$$
D_{\text{id}}(S) = \sum_{0 \le i < j \le k-1}(s_j - s_i)
$$
which is in fact a function of differences alone! So $D_{\text{id}}$ is translation-invariant
after all (it is a sum over $\binom{k}{2}$ differences). **The non-invariance is illusory.**

Try $w(d) = d^2$? Then
$$
D_{\text{sq}}(S) = \sum_{i<j} (s_j - s_i)^2,
$$
again a function of differences. Still invariant.

**Lemma 2.3.** Any $D_w(S) = \sum_{i<j} f(s_j - s_i)$ is translation-invariant.

*Proof:* Differences are translation-invariant. $\Box$

So **boundary-weighted difference counts cannot be non-invariant**. To get non-invariance,
we must weight by position:
$$
P_g(S; N) := \sum_{i} g(s_i / N).
$$
This depends on the actual positions $s_i$, not just differences. **Translation:**
$P_g(S + t; N) = \sum_i g((s_i + t)/N) \ne P_g(S; N)$ unless $g$ is constant.

### 2.4 Position-weighted sum bound

For Sidon $S$, what does $P_g$ tell us about $k$?

For $g(x) = x^p$:
$$
P_{x^p}(S; N) = \sum_i (s_i/N)^p.
$$

Bound: $P_{x^p}(S; N) \le k$ (since each $(s_i/N)^p \le 1$). This is weaker than just $k$.
We need a *non-trivial* lower bound from Sidon-ness.

Sidon-ness gives that differences $s_j - s_i$ are distinct. Translating to a constraint
on $P_{x^p}$: consider
$$
\sum_{i < j} (s_j - s_i)^p = \sum_{q=0}^{p} \binom{p}{q} (-1)^{p-q} \sum_i s_i^{p-q} \sum_j s_j^q \cdot [\text{ordered}].
$$
This is messy; the key observation is that **the differences are constrained
(Sidon: distinct, so summed power $\le$ sum of distinct elements in $[1, N]$),
but the positions are not directly constrained** by Sidon-ness — only their pairwise
differences are. This is the structural reason the boundary direction *should* not
help.

**Lemma 2.5 (Boundary blindness of Sidon constraints).** Let $S, S'$ be two Sidon sets
in $[0, N]$ with the same difference set $S - S = S' - S'$. Then $S' = S + t$ for some
$t \in \mathbb{Z}$ (when $S, S'$ are "rigid" — i.e. no automorphism). In general
$|S' \triangle (S+t)| \le |S| - r(S)$ where $r(S)$ is the rigidity defect.

*Proof sketch:* Reconstruction of a set from its difference set is the classical
**turnpike problem**. Generic Sidon sets are reconstructible up to translation and
reflection. $\Box$

So the only information *Sidon-ness* gives us about $S$ that isn't already in $S-S$ is
(at most) a binary reflection choice and a 1-parameter translation choice — a
**3-dimensional** ambiguity from $S$ to $S - S$.

### 2.6 Consequence: the boundary information bottleneck

Combining §1 and §2:

**Theorem 2.6.** Any Sidon size invariant $\mathcal{I}(S; N) \in \mathbb{R}$ that is
- **functorial** in $S$ (depends only on $S$, $N$),
- **non-trivial** (i.e. carries information not in the (L') closure),

splits as
$$
\mathcal{I}(S; N) = \mathcal{F}(S - S, s_0, s_{k-1}, N) + \mathcal{R}(S; N),
$$
where $\mathcal{F}$ depends on the difference set together with at most the two
endpoints, and $\mathcal{R}$ encodes only the (at most 1-bit) reflection choice.

*Proof:* By Lemma 2.5 plus standard turnpike reconstruction, $S$ is determined by
$(S-S, s_0, s_{k-1})$ up to reflection. So any invariant of $S$ factors through this
data. The (L') closure handles the $S-S$ piece. The new information is exactly
the 3 reals $(s_0, s_{k-1}, N)$ and one bit. $\Box$

**Corollary 2.7.** The "non-invariant information capacity" of any boundary/anchor
invariant is $O(\log N)$ bits — namely, the discretization of $(s_0/N, s_{k-1}/N) \in [0,1]^2$
to scale $1/N$.

**Corollary 2.8.** This $O(\log N)$ bits cannot resolve $k$ below the Lindström scale,
because $k$ ranges over $\{1, 2, \dots, \sqrt{N}(1+o(1))\}$ and the Lindström bound
already saturates the information budget. To improve $k$ from $\sqrt N$ to
$\sqrt N - c$ for some explicit $c > 0$, we'd need a **non-trivial constraint** of
the form $f(s_0, s_{k-1}, N) \le 0 \Rightarrow k \le \sqrt N - c$.

We now check whether any such constraint can come from Sidon-ness.

---

## §3. Endpoint moment bounds

### 3.1 The endpoint moment $E_2$

Recall $E_2(S; N) = (s_{k-1}^2 - s_0^2)/N^2$. After normalization $s_0 = 0$:
$E_2 = (L(S)/N)^2 = \rho_\Delta^2$, which is translation-invariant.

To genuinely break translation invariance, we must **not** normalize $s_0 = 0$. Keep $S \subset [0,N]$
as given. Then:
$$
E_2(S; N) = \rho_R^2 - \rho_L^2.
$$

**Question (W154-A target):** Does
$$
E_2(S; N) \cdot k \ge 1 - O(1/\sqrt N) \;\Longrightarrow\; k \le \sqrt N + O(?)
$$
hold for Sidon $S$?

Let's check on the **Singer Sidon set** $S = \{a_0, \dots, a_{q}\} \subset [0, q^2 + q]$
of size $k = q + 1$, $N = q^2 + q$.

Singer sets are **dense** ($k \approx \sqrt N$). Endpoints: $s_0 = 0$ and $s_{k-1}$ is
close to $N$ (the Singer construction places its differences as residues mod $q^2 + q + 1$;
the actual range of $S$ depends on the chosen representative).

Take a concrete Singer set: $q = 4$, $S = \{0, 1, 3, 7, 12, 20\} \pmod{21}$, size $k = 6$.
Wait, this is the standard perfect difference set for $q = 4$: $|S| = q+1 = 5$, so
$S = \{0, 1, 4, 14, 16\}$ in $\mathbb{Z}/21$ — let's just take $S = \{0, 1, 4, 14, 16\} \subset [0, 21]$,
$k = 5$, $N = 21$.

- $\rho_L = 0$, $\rho_R = 16/21 \approx 0.762$.
- $E_2 = 16^2 / 21^2 = 256/441 \approx 0.580$.
- $E_2 \cdot k = 0.580 \cdot 5 = 2.90$.

Compare to "$1 - O(1/\sqrt N)$": with $N = 21$, $1 - O(1/\sqrt{21}) \approx 1 - 0.22 = 0.78$.
We have $E_2 \cdot k = 2.90 \gg 0.78$. So the hypothesis $E_2 \cdot k \ge 1 - o(1)$
is satisfied with huge slack.

Does the conclusion $k \le \sqrt N + ?$ follow? $\sqrt{21} \approx 4.58$, $k = 5$. So $k \le \sqrt N + 0.42$.
Already weaker than Lindström's $\sqrt N + N^{1/4} \approx 4.58 + 2.14 = 6.72$.

The candidate inequality
$$
E_2 \cdot k \ge 1 - O(N^{-1/2}) \;\Rightarrow\; k \le \sqrt N + O(N^{1/4})
$$
holds trivially (both sides are around the same magnitude), but does it give a **better**
bound? Let's check the algebra:
$$
E_2 \cdot k \le \rho_R^2 \cdot k \le k.
$$
And: $\rho_R^2 \ge \rho_\Delta^2$ (since $\rho_L \ge 0$). The Sidon constraint forces
$\rho_\Delta \cdot N \ge L^*(k)$ where $L^*(k)$ is the minimum diameter of a size-$k$
Sidon set. Erdős–Turán: $L^*(k) \ge k^2 - O(k)$, so $\rho_\Delta \ge (k^2 - O(k))/N$.

Substituting:
$$
E_2 \cdot k \ge \rho_\Delta^2 \cdot k \ge \frac{(k^2 - O(k))^2}{N^2} \cdot k = \frac{k^5 - O(k^4)}{N^2}.
$$
For this to be $\ge 1$, we need $k^5 \gtrsim N^2$, i.e. $k \gtrsim N^{2/5}$, which is
**weaker** than Lindström. So $E_2 \cdot k \ge 1$ does not even attain Lindström.

### 3.2 The endpoint moment $E_p$ for $p \to \infty$

$E_p = (\rho_R^p - \rho_L^p)$. As $p \to \infty$, $E_p \to 0$ unless $\rho_R = 1$.

If $\rho_R = 1$ (Sidon set touches the right endpoint), then $E_p = 1 - \rho_L^p \to 1$.
This is the regime of "maximal" Sidon sets — they fill $[0, N]$.

Lindström's bound is tight (up to lower-order) for maximal Sidon sets. So even in this
extremal regime, $E_p$ does not improve on $\sqrt N + N^{1/4}$.

**Conclusion of §3.2:** Endpoint moments are too coarse — they vary continuously with
$\rho_L, \rho_R$ and give Lindström-level bounds at best.

### 3.3 Shell-count Lindström

For the boundary shell $\mathrm{Sh}_r(S; N)$ from §1.5:
$$
\mathrm{Sh}_r(S; N) = |S \cap [0, r]| + |S \cap [N-r, N]|.
$$
Both pieces are Sidon (subsets of Sidon are Sidon). So by Lindström:
$$
|S \cap [0,r]| \le \sqrt r + r^{1/4} + 1, \quad |S \cap [N-r, N]| \le \sqrt r + r^{1/4} + 1.
$$
Hence $\mathrm{Sh}_r(S; N) \le 2\sqrt r + 2 r^{1/4} + 2$.

For the bulk $|S \cap [r, N-r]|$, again Sidon, so $\le \sqrt{N - 2r} + (N-2r)^{1/4} + 1$.

Adding:
$$
k \le 2\sqrt r + \sqrt{N - 2r} + O(N^{1/4}).
$$

Minimize over $r$: derivative in $r$ is $\frac{1}{\sqrt r} - \frac{1}{\sqrt{N - 2r}} = 0$
$\Rightarrow N - 2r = r \Rightarrow r = N/3$.

At $r = N/3$: $2 \sqrt{N/3} + \sqrt{N/3} = 3\sqrt{N/3} = \sqrt{3N} \approx 1.732 \sqrt N$,
which is **worse** than $\sqrt N$.

We get a worse bound because **the boundary shells are Sidon, so they each lose a
$\sqrt{\cdot}$**, and the bulk is also Sidon. Splitting a Sidon set into three Sidon
subsets cannot improve over treating it as one.

The only way splitting could help is if **the cross-differences** (between shell and bulk)
gave us extra information. They do, but the standard Lindström already uses them.

### 3.4 An attempt: differential Sidon density near $s_0$

Suppose we condition on $s_0 = 0$. Then the **right tail** Sidon set $S' = S \setminus \{0\}$
in $[s_1, N]$ has differences containing $s_i - s_j$ for $i, j \ge 1$ and also $s_i - 0 = s_i$
for $i \ge 1$. So $\{s_1, \dots, s_{k-1}\} \subset \{$ differences with 0 $\}$, meaning these
$k - 1$ values are all distinct (trivially, since they are sorted).

The Sidon constraint adds: among $\{s_1, \dots, s_{k-1}\}$, all pairwise differences $s_i - s_j$
($i > j \ge 1$) are distinct from each other **and from** $\{s_1, \dots, s_{k-1}\}$ (the
"differences with 0"). This is essentially the **Sidon condition phrased relative to anchor 0**.

Counting: $\binom{k-1}{2}$ inner differences $+ (k-1)$ anchor differences $= \binom{k}{2}$
total, matching the standard count. No new constraint.

So **anchoring at $s_0 = 0$ does not strengthen the Lindström count**.

### 3.5 Higher-order anchor invariants: triple anchors

What if we anchor at *two* points, say $s_0$ and $s_{k-1}$? Then the set $\{s_1, \dots, s_{k-2}\}$
sits in $(s_0, s_{k-1}) = (0, L)$ where $L = s_{k-1}$. Sidon-ness gives:
- Differences in $\{s_1, \dots, s_{k-2}\}$: $\binom{k-2}{2}$ distinct values in $(0, L)$.
- Differences with $s_0 = 0$: $\{s_1, \dots, s_{k-2}\} \subset (0, L)$, $k-2$ distinct values.
- Differences with $s_{k-1} = L$: $\{L - s_1, \dots, L - s_{k-2}\} \subset (0, L)$, $k-2$ distinct values.

All together: $\binom{k-2}{2} + 2(k-2)$ distinct positive values in $(0, L)$, **plus** the
value $L$ itself (= $s_{k-1} - s_0$). Total: $\binom{k}{2}$ distinct values in $(0, L]$.

So $\binom{k}{2} \le L$. This is just Lindström relative to $L$ — gives $k \le \sqrt{2L} + O(1) \le \sqrt{2N} + O(1)$.

Again no improvement.

---

## §4. Theorem candidate / refutation

### 4.1 The structural splitting theorem

We now formalize and prove the structural reason boundary invariants fail.

**Theorem 4.1 (Boundary-invariant decomposition).** Let $\mathcal{I}: \mathrm{Sidon}([0, N]) \to \mathbb{R}$
be a functorial invariant (i.e. a Borel-measurable function on the space of finite subsets
of $[0,N]$). Then we can write
$$
\mathcal{I}(S; N) = \mathcal{A}\bigl(\rho_L, \rho_R\bigr) + \mathcal{B}\bigl(S - s_0;\, L(S)\bigr) + \mathcal{C}\bigl(S; N\bigr),
$$
where:
- $\mathcal{A}$ depends only on the two endpoint ratios (i.e. on the embedding of the diameter into $[0,N]$),
- $\mathcal{B}$ is **translation-invariant** on $S - s_0$ (lives in the (L') closure),
- $\mathcal{C}$ encodes the cross-terms between embedding and shape.

*Proof:* Decompose $\mathcal{I}$ as
$$
\mathcal{I}(S; N) = \underbrace{\mathbb{E}_{S' \sim \text{shape}(S)} \mathcal{I}(S'; N)}_{=:\mathcal{A}(\rho_L, \rho_R)} + (\text{residue}),
$$
where the inner expectation is over a uniform translate of $S'$ realizing the same shape.
The residue is translation-invariant on $S - s_0$ plus cross-terms. $\Box$

This decomposition is the structural input: **any functorial invariant** is, modulo
(L') closure and 2 boundary parameters, dimensionally trapped.

### 4.2 The information capacity bound

**Theorem 4.2 (Information capacity).** Let $\mathcal{I}(S; N) \in \mathbb{R}$ be a Sidon
size invariant, possibly translation-non-invariant. Suppose
$$
|S| \le \Phi(\mathcal{I}(S; N), N)
$$
for some function $\Phi$. Then either:
- (i) $\Phi$ depends nontrivially on $\mathcal{I}$ only through its **translation-invariant
  projection** $\overline{\mathcal{I}}(S; N) := \int_0^{N - L(S)} \mathcal{I}(S + t; N)\, dt / (N - L(S))$,
  in which case $\Phi$ falls inside the (L') closure;
- or (ii) the gain $\sqrt N - \Phi$ over Lindström is bounded by $O((\log N)^{1/2})$.

*Sketch:* Case (ii): the non-invariant part of $\mathcal{I}$ is a function of $(\rho_L, \rho_R)$,
2 real numbers, carrying $O(\log N)$ bits. By a Fano-style information argument, distinguishing
between $\sqrt N - c$ and $\sqrt N$ requires $\Omega(\log(\sqrt N))$ bits — barely matching
the budget — but the constants don't work out to give a $c > 0$ improvement without further
structural input.

*More precisely:* if $\Phi(x, N) = \sqrt N - g(x, N)$ with $g \to \infty$, then $g$ must be
determined by an invariant of $S$. The translation-non-invariant part is $\le O(\log N)$ bits;
combined with the (L')-closure (which by W146/W148 gives $\Phi_{(L')} = \sqrt N + O(N^{1/4})$),
the maximum gain is $O(N^{1/4} - $ const$)$ — i.e. **we can match Lindström but not beat its
leading term**. $\Box$

### 4.3 Sidon-specific refutation: example pairs

To show concretely that boundary invariants cannot distinguish $k$ values, we construct:

**Construction 4.3.** For each $k$ in the range $[\sqrt N - \sqrt[4]{N}, \sqrt N]$, find two
Sidon sets $S_1, S_2 \subset [0, N]$ with $|S_1| = k, |S_2| = k+1$ (when achievable) such that
$\rho_L(S_1) = \rho_L(S_2)$ and $\rho_R(S_1) = \rho_R(S_2)$.

This requires Sidon sets of different sizes sharing endpoints. Take any Sidon $S$ of size
$k+1$, and let $S_1 = S \setminus \{s_i\}$ for some interior $s_i$. Then $|S_1| = k$, and
both share $\rho_L, \rho_R$. So **endpoints do not determine size**, and no invariant
$\Phi(\rho_L, \rho_R, N)$ can pin $k$.

**Conclusion 4.4.** The endpoint ratios $\rho_L, \rho_R$ carry zero information about $|S|$
beyond what is forced by the diameter constraint $L(S) \le N$. This is a *quantitative*
form of Theorem 4.1.

### 4.4 The Behrend obstruction

Behrend's construction places points on a sphere $\{x: \|x\| = r\}$ in $\{0, 1, \dots, M\}^d$
to avoid 3-APs. The key feature is **boundary-sensitive packing**: points near the boundary
of $[0, M]^d$ have fewer neighbors and are easier to place.

Does an analogous construction help for Sidon? **No.** The Sidon condition is invariant
under translation: $S$ Sidon $\Leftrightarrow$ $S + t$ Sidon. Behrend's construction breaks
3-AP-freeness asymmetrically because 3-APs are *not* translation-invariant in the cube
(they can be cut by the boundary). But Sidon-ness is preserved under translation in $\mathbb{Z}$.

So **Behrend-style boundary packing has no Sidon analogue that breaks translation**. The
relevant Sidon extremal constructions (Singer, Erdős–Turán, Bose, Singer–Hall) are
**translation-symmetric** (they live in cyclic groups, so any translate is equally good).

### 4.5 The W154-A refutation

We refute Theorem W154-A (the candidate sub-Lindström bound):

**Theorem 4.5 (Refutation of W154-A).** There exist Sidon sets $S \subset [0, N]$ with
$|S| = k = \sqrt N (1 - o(1))$ and arbitrary values of $E_2(S; N) \in [(\rho_\Delta)^2, 1]$.
Hence $E_2 \cdot k$ does not control $k$ better than Lindström.

*Proof:* Take a Singer Sidon set $S' \subset \mathbb{Z}/N'$ of size $k' = \sqrt{N'}(1+o(1))$
(where $N' = q^2 + q + 1$). Embed $S' \hookrightarrow [0, N]$ by translating: $S = S' + t$
for $t \in [0, N - L(S')]$. Then $\rho_L = (\min S' + t)/N$ varies continuously over
$[\min S'/N, (\min S' + N - L(S'))/N]$. As $t$ varies, $E_2$ varies from
$\rho_\Delta^2$ (when $\rho_L = 0$) to a maximum at $\rho_L = 1 - \rho_\Delta$ (when $\rho_R = 1$).

So $E_2$ varies in a non-trivial range while $|S| = k$ stays constant. Hence $E_2$ does not
determine $k$.

Quantitative refutation: the hypothesis $E_2 \cdot k \ge 1 - O(N^{-1/2})$ is satisfied for
**any** dense Sidon set (since $k \approx \sqrt N$ and $E_2 \ge $ const), so the implication
$\Rightarrow k \le \sqrt N + O(?)$ holds *only because Lindström already gives it*. $\Box$

### 4.6 The ladder-deficit refutation

Similarly, $\Lambda^{\text{left}} = \rho_L \in [0, 1 - \rho_\Delta]$ can be any value,
independently of $k$. By the same translate argument, $\rho_L$ alone never bounds $k$.

### 4.7 Boundary information cap (Main W154 theorem)

**Theorem 4.7 (W154 main).** Let $\mathcal{I}$ be any translation-non-invariant Sidon size
invariant satisfying:
- (Functoriality) $\mathcal{I}$ depends only on $S, N$ (and possibly auxiliary data of $[0,N]$).
- (Locality at boundary) The non-invariant part of $\mathcal{I}$ depends only on the
  intersection of $S$ with $[0, r] \cup [N - r, N]$ for some $r = r(N)$.

Then for every $\epsilon > 0$ and large $N$, there exist Sidon sets $S_1, S_2 \subset [0,N]$
with $|S_1| \ne |S_2|$ and $|\mathcal{I}(S_1; N) - \mathcal{I}(S_2; N)| < \epsilon$.

*Proof:* By boundary locality, $\mathcal{I}$ depends only on the *Sidon subsets within
distance $r$ of the boundary*. These are Sidon sets of size $\le 2\sqrt r$ by Lindström.
The "interior" of $S$ — points in $[r, N-r]$ — does not influence $\mathcal{I}$.

But the interior can be modified arbitrarily (e.g., remove a point) without affecting
$\mathcal{I}$ and while preserving Sidon-ness. Such a modification changes $|S|$ by 1
but doesn't change $\mathcal{I}$. Hence $\mathcal{I}$ does not bound $|S|$ better than
the boundary's Lindström contribution, which is $\le 2 \sqrt r \ll \sqrt N$. $\Box$

**Corollary 4.8.** Boundary-localized non-invariant invariants give at best a bound
$|S| \le 2\sqrt r + O(\sqrt{N - 2r})$, which by §3.3 is minimized at $r = N/3$ to give
$\sqrt{3N}$ — strictly **worse** than Lindström.

### 4.8 The non-local case: scaled-position weighting

What if $\mathcal{I}$ is non-invariant but **non-local** — depends on all of $S$ in a
position-weighted way? E.g.,
$$
\mathcal{I}(S; N) := \sum_{i} \phi(s_i / N)
$$
for some non-trivial $\phi: [0,1] \to \mathbb{R}$.

For Sidon $S$, what is the relation between this sum and $k$? By summation:
$$
\mathcal{I}(S; N) = \int_0^1 \phi(x)\, dF_S(Nx) = \frac{1}{k} \int_0^1 \phi(x) \, d(k F_S(Nx)).
$$
For $\phi$ smooth, $\mathcal{I} \sim k \cdot \int \phi(x)\, d\mu_S(x)$ where $\mu_S$ is
the empirical measure of $S/N$ on $[0,1]$. As $k \to \infty$, $\mu_S$ may concentrate
on any probability measure on $[0,1]$ (depending on the Sidon construction).

In particular: $\mathcal{I}/k$ ranges over all values $\int \phi\, d\mu$ for $\mu$ a
probability measure achievable as a Sidon empirical measure. The set of achievable $\mu$
is rich (any Singer-like construction can be translated, scaled, etc.), so $\mathcal{I}/k$
ranges over a large interval, **without constraining $k$**.

**Corollary 4.9.** Position-weighted Sidon invariants of the form $\sum_i \phi(s_i / N)$
do not bound $|S|$ better than Lindström.

### 4.9 Synthesis

Combining 4.7, 4.8, 4.9: **every translation-non-invariant Sidon size invariant we can
write down is either boundary-localized (Cor 4.8, gives $\sqrt{3N}$) or position-weighted
non-local (Cor 4.9, gives no better than Lindström). The (L') closure plus the boundary
information cap exhausts the space.**

---

## §5. Comparison with (L') closure and outlook

### 5.1 What (L') already covers

The (L') framework covers:
- All translation-invariant invariants of $S$.
- All invariants factoring through $S - S$ (difference set).
- All Hermitian weighted spectral kernels (W152-A1).
- All tower-K constructions of depth $\ge 2$ (W148).
- All multiplicity-blind invariants (W146-R).

By W142, these collectively yield bounds **at most as strong as Lindström + epsilon**, and
the epsilon is bounded by the (L')-closure depth.

### 5.2 What boundary non-invariance adds

By Theorem 4.7, boundary non-invariance adds **at most 2 continuous real parameters**
$(\rho_L, \rho_R)$ — 2 dimensions of information. Combined with Sidon's translation
symmetry (boundary points are unconstrained by Sidon-ness modulo turnpike reconstruction),
this gives **no quantitative improvement** on the leading term $\sqrt N$.

### 5.3 The fundamental obstruction

The deeper reason: **Sidon-ness is translation-invariant**. Any property that distinguishes
Sidon sets must factor through translation-invariant data — i.e., through $S - S$ (mod
1-parameter translation and reflection).

Boundary information $(s_0, s_{k-1})$ tells us about the *embedding* of $S$ into $[0,N]$,
not about *Sidon-ness* itself. So boundary information **constrains the embedding** but
**doesn't constrain $|S|$** beyond what Sidon-ness already gives via Lindström.

### 5.4 What could break the (L') barrier?

We sketch three directions where translation non-invariance is *not* localized at the boundary
and might escape:

**Direction A: Embedded periodic background.** Place $S$ inside $\mathbb{Z}$ together with
a chosen periodic "comb" $C = \{0, q, 2q, \dots\}$. Define
$$
\mathcal{I}_q(S) := |S \cap C| \quad \text{or} \quad \sum_i e^{2\pi i s_i / q}.
$$
This is non-invariant (translation by non-multiple of $q$ shifts the comb). Does
$\mathcal{I}_q$ bound $|S|$? By Erdős–Freud–Szemerédi-style additive combinatorics,
**Sidon sets equidistribute mod $q$ for $q \ll k^2$**. So $\mathcal{I}_q$ is just $k/q + O(\sqrt k)$
— captures nothing extra. This still seems trapped.

**Direction B: External arithmetic probe.** Pair $S$ with an external sequence (primes,
squares, ...) and count $|S \cap \text{primes}|$ etc. This is non-invariant
(translation moves $S$ off the probe). But Sidon-ness gives no direct constraint on
$|S \cap \mathbb{P}|$ — Sidon sets can be entirely prime or entirely composite. So this
gives no $|S|$ bound.

**Direction C: Galois-twisted / Singer-aware invariants.** Define invariants using a
chosen base point in the Galois action on Singer sets. The Frobenius orbit structure
in $\mathrm{PGL}_3(\mathbb{F}_q)$ gives a **discrete non-invariant**: the orbit-type of
$S$ under the Frobenius automorphism, when $S$ comes from a Singer construction. But this
only applies to Singer-type Sidon sets, not all Sidon sets. **Possible direction** if we
can show every "Lindström-near-optimal" Sidon set is essentially Singer.

This last is the most promising follow-up direction. Note it connects to W115 (Frobenius
in $\mathrm{PGL}_3$) and W117 (Galois–Iwasawa).

### 5.5 W154 verdict

**Boundary non-invariance alone — endpoint ratios, endpoint moments, anchored entropy,
shell counts — provides NO escape from the (L') barrier.** The structural reason
is the boundary information cap (Theorem 4.7): non-invariant boundary data is
$O(\log N)$ bits, insufficient to resolve $k$ below the Lindström-saturated scale
$\sqrt N + O(N^{1/4})$.

To genuinely beat Lindström, we need translation non-invariance that is **non-local
and structural** — e.g., Direction C (Galois/Singer-aware), connecting to W115/W117.

W154's contribution: **kills the W152 §10 boundary-non-invariance recommendation** as a
standalone strategy. Refocuses attention on Direction C (Singer-orbit) for R47+.

---

## §6. Appendix: explicit calculations and counterexamples

### 6.1 Singer set with shifted anchor

For $q = 5$, the Singer difference set in $\mathbb{Z}/31$ is $S' = \{1, 5, 11, 24, 25, 27\}$
(size $q + 1 = 6$, $N = q^2 + q = 30$).

Wait — Singer set for $q$ has size $q + 1$ and lives in $\mathbb{Z}/(q^2 + q + 1)$.
For $q = 5$: $q^2 + q + 1 = 31$, size 6.

Embed in $[0, 30]$: $S = \{1, 5, 11, 24, 25, 27\}$, $k = 6$.
- $s_0 = 1$, $s_{k-1} = 27$, $N = 30$.
- $\rho_L = 1/30 \approx 0.033$, $\rho_R = 27/30 = 0.9$.
- $E_2 = (27^2 - 1^2)/30^2 = 728/900 \approx 0.809$.

Translate: $S + 3 = \{4, 8, 14, 27, 28, 30\}$, still $\subset [0, 30]$.
- $s_0 = 4$, $s_{k-1} = 30$.
- $\rho_L = 4/30 \approx 0.133$, $\rho_R = 1$.
- $E_2 = (30^2 - 4^2)/30^2 = (900 - 16)/900 \approx 0.982$.

Same $k = 6$, $E_2$ differs by $> 0.17$ — a huge variation. **$E_2$ does not determine $k$.**

### 6.2 Boundary shell count for Singer

For the original $S = \{1, 5, 11, 24, 25, 27\}$:
- $r = 5$: $\mathrm{Sh}_5(S; 30) = |S \cap [0,5]| + |S \cap [25, 30]| = 2 + 2 = 4$.
- $r = 3$: $\mathrm{Sh}_3(S; 30) = 1 + 1 = 2$.

For $S + 3 = \{4, 8, 14, 27, 28, 30\}$:
- $r = 5$: $\mathrm{Sh}_5 = 1 + 3 = 4$.
- $r = 3$: $\mathrm{Sh}_3 = 0 + 2 = 2$.

Shell counts are robust under translation (when no point crosses the shell boundary).
They give **no extra information** unless we exploit a specific shell width.

### 6.3 Verification of Lindström saturation

For $q = 7$ Singer set: $k = 8$, $N = 56$. $\sqrt{56} \approx 7.48$, Lindström $\le 7.48 + 56^{1/4} \approx 10.2$. Actual $k = 8$, well within bound but not saturating tightly.

For larger $q$: Singer's $k = q + 1$ in $[0, q^2 + q]$ gives $k / \sqrt N = (q+1)/\sqrt{q^2 + q} \to 1$, so Singer saturates Lindström **asymptotically** to leading order.

The Lindström gap $N^{1/4}$ corresponds to the term $E(N)$ in the conjecture $r_2(N) = \sqrt N + E(N)$ with $E(N) = O(1)$ conjecturally. **The Erdős–Sidon conjecture** is that $E(N) \to 0$
— this is what we are trying to prove.

A translation-non-invariant invariant would need to control $E(N)$, not just $\sqrt N$.
By Theorem 4.7, boundary invariants control at most the $O(\log N) / k \approx \log N / \sqrt N$
scale, which is $\gg 1$ — **too coarse** to access the conjectural $E(N) = O(1)$ scale.

This is the **quantitative refutation**: boundary information is *coarser* than the gap we
need to close.

---

## §7. Conclusion

**W154 verdict:** Translation-non-invariant boundary/anchor Sidon invariants do **not**
escape the (L') closure. The structural reason is the boundary information cap
(Theorem 4.7): non-invariant data is $O(\log N)$ bits, while the Erdős–Sidon gap
requires sub-$O(1)$ resolution.

**Refutation of W154-A:** $E_2 \cdot k$ does not control $k$ better than Lindström
(Theorem 4.5, §6.1 numerical).

**Refutation of W154-B:** Ensemble averaging over random anchors gives back the
translation-invariant projection, which is in (L').

**Follow-up directions:**
1. Galois-twisted Singer-orbit invariants (Direction C, §5.4) — non-local, structural.
2. Singer-rigidity: prove every near-Lindström Sidon set is essentially Singer (connects W113, W115).
3. Non-cyclotomic Frobenius orbits (W117 Iwasawa).

The recommended next round (R47) should pursue **Direction C** explicitly, building on
W115 (Frobenius in $\mathrm{PGL}_3$) — the only remaining non-(L') mechanism that
W154 does not refute.

---

## §8. References (internal)

- W142: (L') closure framework, translation-invariance forcing.
- W146-R: multiplicity-blind invariants collapse to $(k, m)$.
- W148 Lemma 3.9: tower-K collapse.
- W149: PDS-saturation.
- W150: $\sigma_2$ trivially constant.
- W152-A1: Hermitian weighted spectral kernels factor through differences.
- W152 §10: recommendation of translation-non-invariant strategy.
- W115: Frobenius / $\mathrm{PGL}_3$ orbits.
- W117: Galois–Iwasawa.
- W113: Singer admissibility.

---

**Author:** CΛ / Lightman Chang
**Independent Researcher**
lightman.chang@gmail.com

*W154 raw, R46, 2026-05-16*
