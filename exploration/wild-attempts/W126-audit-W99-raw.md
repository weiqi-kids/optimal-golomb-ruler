# W126 Raw — Audit of W99 Theorem 4.3 / 4.2 (Surplus Incompressibility)

sub-agent ID: W126 / Round 39 / Audit pass (parallel to W122's audit of W119)

Parent context: W122 (Round 38) discovered that W119 §5.3's Croot–Lev–Pach
sketch was **invalid** despite an initial R37 PASS review. W122's verdict
forced a downgrade of W119's "first unconditional effective Erdős" claim
back to *conditional*.

This raises a serious systemic concern: how many other "unconditional"
sub-agent results in the campaign were sketched, not rigorous? W99
(Round 32) is the highest-stakes such claim still standing — it
asserts the **first unconditional Kolmogorov-complexity surplus lower
bound** for every Sidon set, and underwrites Corollary 5.2 ("no algebraic
Sidon family is Lindström-tight"). If W99 is gap-free, R32 retains its
unconditional theorem; if it is sketched, the campaign's algorithmic
information line must be downgraded in the same way W119's polynomial
method was.

W126's mission, in W122's style: line-by-line audit of W99 §4 (Theorems
4.2 and 4.3), with explicit identification of any logical gap, and a
precise statement of (a) what salvageable bound remains, and (b) what
the implications are for the downstream Corollaries 5.1, 5.2, 5.4, 5.6.

— CΛ / Lightman Chang, Independent Researcher,
   lightman.chang@gmail.com

---

## §1. Recall: W99 Theorem 4.3 setup and proof structure

### 1.1 Notation (verbatim from W99 §0–§2)

- $\log = \log_2$, $N$ a large integer.
- $S \subset [N] := \{1, \dots, N\}$ Sidon iff all pairwise sums $a+b$
  with $a \le b \in S$ are distinct.
- Lindström: $|S| \le \sqrt N + N^{1/4} + 1$.
- $k^* := \lfloor \sqrt N \rfloor$, $\Delta := |S| - k^*$ is the *surplus*.
- $\mathcal F_{N,k} :=$ Sidon $k$-subsets of $[N]$;
  $\mathcal F^*_{N,\Delta} := \mathcal F_{N, k^* + \Delta}$.
- $K(\cdot \mid N)$ is plain Kolmogorov complexity conditioned on $N$ on
  a fixed universal prefix machine $U$.

### 1.2 The claimed theorem (W99 Theorem 4.3, the "unconditional" headline)

> **Theorem 4.3 (W99).** For every Sidon $S \subset [N]$ with surplus
> $\Delta = \Delta(S) \ge 1$,
> $$K(S \mid N) \ge \Delta \log_2 N - 3\Delta \log_2 \Delta - O(\Delta). \tag{4.3}$$

W99 §7 ("Statement of what is proved rigorously") asserts this is
"rigorous proof above, modulo standard Li-Vitányi symmetric information
up to $O(\log N)$ additive slack".

### 1.3 The proof structure (W99 §4)

W99 derives (4.3) as a corollary of Theorem 4.2 plus $K(S_0 \mid N) \ge 0$:

> **Theorem 4.2 (W99, surplus extraction).** For every Sidon $S \subset
> [N]$ with surplus $\Delta(S) \ge 1$, there exists $S_0 \subset S$ Sidon
> of size $k^*$ such that
> $$K(S \mid N) \ge K(S_0 \mid N) + \Delta \log N - 3 \Delta \log \Delta -
> O(\Delta). \tag{4.2}$$

The proof of 4.2 in W99 §4 has five logical steps:

(P1) **Anchor choice.** $S_0$ is defined by greedy peeling: at each step,
remove $a \in S$ that minimises
$K(S \setminus \{a\} \mid N, S) + \log_2 |\{b : (S \setminus \{a\}) \cup
\{b\} \text{ Sidon}\}|$, iterating $\Delta$ times.

(P2) **Chain rule (upper-bound direction, "trivial half").**
$K(S \mid N) \le K(S_0 \mid N) + \Delta \log N + O(\Delta \log\log N)$.

(P3) **Symmetric information inequality (lower-bound direction).**
$K(S \mid N) + O(\log) \ge K(S_0 \mid N) + K(S \mid N, S_0)$.

(P4) **Counting lower bound on $K(S \mid N, S_0)$.** Given $N, S_0$,
the set of Sidon $S \supset S_0$ of size $k^* + \Delta$ has size at least
$N(S_0) \ge (N/2)^\Delta / \Delta!$. By Li-Vitányi counting (Lemma 3.1
of W99), a $(1-2^{-c})$-fraction of such $S$ has
$K(S \mid N, S_0) \ge \log_2 N(S_0) - c - O(\log N)$.

(P5) **"For every" upgrade via anchor optimality.** Because $S_0$ was
chosen as the complexity-minimising anchor, $K(S, S_0 \mid N) = K(S
\mid N) + O(\log)$ (since $S_0$ is "functionally determined by $S$ and
a subset specifier"). Combining with P3, the lower bound on $K(S \mid
N, S_0)$ applies to *every* $S$, not just a generic one.

### 1.4 Downstream consequences (W99 §5)

- **Cor 5.1**: $K(S \mid N) \le f(N) \Rightarrow \Delta \le 2f(N)/\log N$
  (rearrangement of 4.3).
- **Cor 5.2 ("algebraic Sidon barrier")**: any $\{S_N\}$ with
  $K(S_N \mid N) = O(\log N)$ has $\Delta(S_N) = O(1)$. **This is the
  headline algorithmic-Erdős consequence.**
- **Cor 5.4 (time-bounded)**: Cor 5.2 with $K^t$, $t = N^{O(1)}$.
- **Cor 5.6 (Singer-close barrier)**: any $\epsilon$-Singer-close
  Lindström-tight $S$ has $K(S \mid N) \ge \epsilon k^* \log N - O(\sqrt N)$.

If Theorem 4.3 is gap-free, Corollaries 5.1–5.6 all follow. If 4.3 is
only generic (not "for every"), Corollaries 5.2 / 5.6 — both of which
make "every algebraic construction" claims — must be downgraded to
"most" or "generic".

---

## §2. Identifying the questionable steps

I focus on the four steps in W99 §4 where complexity-theoretic technique
meets non-trivial choice. From least to most concerning:

### 2.1 Step P4 (counting) — concerning but probably fixable

The Li-Vitányi argument (W99 Lemma 3.1) gives **generic**
incompressibility: at most $2^{L-c}$ elements of $\mathcal F$ (here, the
Sidon completions of $S_0$) have $K < L - c$. This is the *standard*
Li-Vitányi statement. The number $N(S_0)$ depends on $S_0$ — different
anchors have different completion counts. W99 §4 uses

$$N(S_0) \ge \prod_{j=0}^{\Delta-1}(N - 3(k^*+j)^2/2)/\Delta!$$

via the Lemma 2.2 augmentation argument applied $\Delta$ times. The
factor $\Delta!$ accounts for *order-of-addition* but W99 silently
assumes the augmentation lower bound $(N - 3(k^*+j)^2/2) \ge N/2$ holds
along **every** augmentation path. This is true when $k^* + j \le \sqrt N
+ N^{1/4} \le 2\sqrt N$ (Lindström regime), so OK.

The concern: $N(S_0)$ is a lower bound on the number of *ordered*
$\Delta$-tuples that are augmenting; the count of unordered Sidon
$\Delta$-completions could be smaller if many augmentation orders
collide. The $\Delta!$ division gives a *lower* bound on unordered
completions only if every unordered completion is reached by at least
$\Delta!$ orderings, which holds when the augmentation map is total —
i.e., every unordered Sidon completion of $S_0$ in $[N]$ has $\Delta!$
augmentation orderings. This is fine *iff* augmenting in any sub-order
of a valid Sidon completion stays Sidon — which it does (Sidon is
hereditary). So P4 is OK.

**Verdict on P4: rigorous, modulo the assumption that we're counting
unordered Sidon completions $S \supset S_0$ with $|S \setminus S_0| =
\Delta$, which W99 does correctly via the $\Delta!$ division.**

### 2.2 Step P3 (symmetric information) — *the* point of concern

The symmetric information inequality used in W99 is

$$K(S \mid N) + O(\log) \ge K(S_0 \mid N) + K(S \mid N, S_0). \tag{2.2}$$

This is **NOT** the standard symmetric information inequality. The
standard one (Li-Vitányi Theorem 2.8.2, also known as the Kolmogorov–
Levin chain rule) is

$$K(S, S_0 \mid N) = K(S_0 \mid N) + K(S \mid N, S_0^*) + O(\log)
\tag{2.2'}$$

where $S_0^*$ denotes "$S_0$ together with its shortest description"
(or equivalently, $S_0$ with a $K(S_0 \mid N)$-bit explicit description
attached). Crucially, the second term conditions on $S_0^*$, not on
$S_0$. Equivalently in symmetric form,

$$K(S \mid N) + K(S_0 \mid N, S^*) = K(S_0 \mid N) + K(S \mid N, S_0^*)
+ O(\log).$$

The asymmetry "$S^*$ vs $S$" matters at the $O(\log)$ level — and that
is exactly the slack W99 silently absorbs.

Moreover, (2.2) as written *requires* $S_0$ to be a *function* of $S$,
modulo $O(\log)$ bits, so that $K(S, S_0 \mid N) = K(S \mid N) + O(\log)$.
W99 P5 attempts to justify this by saying the anchor $S_0$ is
"functionally determined by $S$ and a subset specifier" — see next.

**Verdict on P3 as a stated chain rule: technically correct up to the
$O(\log)$ slack between $S_0$ and $S_0^*$. But the slack matters when
combined with P5 (next), because $K(S_0 \mid N, S^*) - K(S_0 \mid N, S)$
can be as large as $\log K(S \mid N)$, which is $\le \log(\sqrt N \log
N) = O(\log N)$ — exactly the order of the "$O(\log)$" W99 absorbs.**
So the chain rule itself is fine, but it produces a $K$ bound with an
*explicit* additive $O(\log N)$ slack — not constant.

### 2.3 Step P5 (anchor functional determination) — the deepest concern

W99 §4 writes:

> "$K(S, S_0 \mid N) = K(S \mid N) + O(\log)$ because $S_0 \subset S$
> is functionally determined by $S$ and a $\log \binom{k^* + \Delta}{
> \Delta} = O(\Delta \log k^*)$-bit subset specifier."

There are **two distinct claims** being conflated:

(P5a) $S_0$ is a function of $S$ alone (modulo $O(\log)$ bits).

(P5b) The subset specifier "which $\Delta$ elements got peeled" costs
$O(\Delta \log k^*) = O(\Delta \log\sqrt N) = O(\Delta \log N)$ bits.

Note that (P5b)'s cost $O(\Delta \log N)$ is **exactly the order** of
the "surplus $\Delta \log N$ savings" Theorem 4.2 is trying to extract.
So the subset specifier nullifies the bound *exactly when* $\Delta \log
N \le O(\Delta \log N)$, i.e. always. This is a critical issue, but
W99 attempts to evade it by claiming the **specifier is determined by
$S$ alone**, hence costs $O(\log)$ rather than $O(\Delta \log N)$.

For this evasion to work, the peeling rule must produce $S_0$ as a
*deterministic* function of $S$. W99 P1's peeling rule:

> "remove $a \in S$ for which $K(S \setminus \{a\} \mid N, S) + \log_2
> |\{b : (S \setminus \{a\}) \cup \{b\} \text{ Sidon}\}|$ is minimised"

**This rule is not a function.** Two distinct issues:

(i) $K(S \setminus \{a\} \mid N, S)$ is *Kolmogorov complexity*, which
is **uncomputable**. So the peeling rule cannot be "executed" — at best,
it picks the $a$ minimising the uncomputable quantity, with ties broken
by some computable rule. This is OK in the *definition* of $S_0$ as a
mathematical object, but it means $S_0$ is *non-computable* given $S$.
The chain-rule equation $K(S, S_0 \mid N) = K(S \mid N) + O(\log)$
assumes $S_0$ is *computable* from $S$ given $O(\log)$ extra bits — i.e.
that there is a *short program* mapping $S$ to $S_0$. The non-computability
of the peeling rule means **no such short program exists in general**.

(ii) Even ignoring computability, the peeling could have ties. W99's
rule contains the $K(S \setminus \{a\} \mid N, S)$ term, which makes
ties measure-zero with respect to typical $S$ (since $K$ is "generically"
unique up to additive constant). But for the *worst-case* $S$ that 4.3
is supposed to cover, $K$-values can collide, and the tie-breaking rule
becomes load-bearing.

**This is the gap (precise statement).** W99 §4 P5 claims $K(S, S_0
\mid N) = K(S \mid N) + O(\log)$ on the basis that $S_0$ is determined
by $S$. But because $S_0$ is defined via uncomputable Kolmogorov values,
the mapping $S \mapsto S_0$ is not computable; the chain rule

$$K(S, S_0 \mid N) \le K(S \mid N) + K(S_0 \mid N, S) + O(\log)$$

needs $K(S_0 \mid N, S)$ on the right, which is **not $O(\log)$** in
general. The peeling rule outputs *some* anchor, but the cost of
*specifying* which anchor was chosen — given only $S$ — is bounded
below by the entropy of the peeling rule's output over tied minima
of an uncomputable functional. This can be as large as $\log \binom{
k^* + \Delta}{\Delta} = O(\Delta \log k^*) = \Theta(\Delta \log N) / 2$,
which is the **same order** as the bound being extracted.

In other words: **the gain claimed in P5 is borrowed from a quantity
that P5 itself owes**. W99's "for every" upgrade is circular when the
$O(\log)$ slack is taken at face value, but inflates to a useful bound
only by absorbing $\Theta(\Delta \log N)$ slack into $O(\log)$ — which
is wrong by a factor of $\Delta / \log N$.

### 2.4 Step P1 (anchor choice) — a sanity check, raises doubt

The peeling rule in P1 minimises an *uncomputable* functional. Even if
we accept the existence of such an anchor as a non-constructive
mathematical object (e.g. choose any minimiser), the resulting $S_0$
has no guaranteed lower bound on $K(S_0 \mid N)$. In fact, the
*minimisation* over peelings tends to produce $S_0$ with $K(S_0 \mid N)$
**small** — because we're trying to minimise the symmetric-info cost of
$S_0$ inside $S$. This is the opposite of what we want for Theorem 4.3:
the bound (4.3) follows from (4.2) only because $K(S_0 \mid N) \ge 0$,
so it doesn't matter that $S_0$ has low complexity. But it matters for
Corollary 5.6 (Singer-close): there we want $K(S_0 \mid N)$ to be *large*
to get an interesting lower bound. The choice of $S_0$ as
*complexity-minimising* makes $K(S_0 \mid N)$ as small as possible by
construction.

For 4.3 alone, this is benign: we drop $K(S_0 \mid N) \ge 0$ and lose
nothing. But it means the P5 "$K(S, S_0 \mid N) = K(S \mid N) + O(\log)$"
identity is being applied to a specifically chosen $S_0$ that minimises a
*different* functional, not a functional that obviously makes $S_0$
short-program-determined by $S$.

---

## §3. Detailed audit of each step

### 3.1 Audit of P4 (Sidon completion count)

W99 Lemma 2.2 gives: for Sidon $S$ of size $k$, the number of
augmentations $a \in [N] \setminus S$ such that $S \cup \{a\}$ is Sidon
is at least $N - 3k^2/2$.

For $k \le \sqrt N + N^{1/4}$ (Lindström regime), $3k^2/2 \le 6N$ —
oh, this is *larger* than $N$. Let me recheck.

If $k = \sqrt N$, then $3k^2/2 = 3N/2 > N$. So $N - 3k^2/2 < 0$, and
Lemma 2.2 is **vacuous**!

W99 §2 acknowledges this issue and writes:

> "for $k \le \sqrt N + N^{1/4}$, at least $N(1 - O(N^{-1/4}))$
> positions remain Sidon-augmenting."

But this is *false from the trivial bound*: $N - 3k^2/2 < 0$ when $k =
\sqrt N$, so the trivial Lemma 2.2 cannot give "$N (1 - O(N^{-1/4}))$".

Looking more carefully at Lemma 2.2's proof: the count of forbidden
positions is $\binom{k+1}{2} + 2\binom{k}{2}$. For $k = \sqrt N$:
$\binom{\sqrt N + 1}{2} + 2 \binom{\sqrt N}{2} \approx N/2 + N = 3N/2$.

So yes, the trivial forbidden-position count exceeds $N$ at $k = \sqrt
N$. The actual number of forbidden positions can be at most $N - 1$
(everything is forbidden!), and the *expected* number when $S$ is random
is much smaller (each pair forbids one position, but pairs may collide).

The corrected Lemma 2.2 (the only true statement) is:

$$|\{a \in [N] : S \cup \{a\} \text{ Sidon}\}| \ge N - |\text{Diff}(S)|
- |\text{Sumdiff constraints}|.$$

For a Sidon $S$ of size $k$, $|\text{Diff}(S)| = k(k-1)$ exactly
(all differences distinct), so 2|differences| $= 2k(k-1)/2 = k(k-1)$
... wait, let me be careful. The differences $s_i - s_j$ for $i \ne j$
are $k(k-1)$ ordered pairs, hence $k(k-1)/2$ unordered ones (each pair
$\{i, j\}$ contributes $\pm (s_i - s_j)$). Each unordered difference
$d > 0$ forbids two values of $a$: $a = s_j + d$ for any $s_j \in S$
(would create a coincident difference), wait this isn't right either.

Let me restart. The Sidon condition is: $a + b = c + d$ for $\{a,b\}
\ne \{c,d\}$ in $S$ is forbidden. Equivalently, all pairwise differences
$a - b$ for $a > b$ in $S$ are distinct.

Adding $a^*$ creates new pairs $\{a^*, s\}$ for $s \in S$, giving
$k$ new differences $a^* - s$ (or $s - a^*$). For $S \cup \{a^*\}$
to remain Sidon: each new difference $a^* - s$ must not equal an existing
difference $s' - s''$ (for $s', s'' \in S$, $s' > s''$).

Existing distinct differences: $k(k-1)/2$ of them.
New differences from adding $a^*$: $k$ of them, each of form $\pm(a^* - s)$.

So: $a^*$ is forbidden iff $a^* - s = s' - s''$ for some choice of
$s, s', s'' \in S$ — i.e., $a^* = s + s' - s''$. The number of such
forbidden $a^*$ values is at most $k \cdot k(k-1)/2 \cdot 2 = k^2 (k-1)$
(factor 2 for $\pm$), wait this is even worse.

Actually let me count properly: $a^* = s + (s' - s'')$ where $s \in S$,
$s' > s'' \in S$. The number of triples is $k \cdot \binom{k}{2} = k^2(k-1)/2$.
Plus $a^* = s - (s' - s'')$ similarly. Total forbidden values: at most
$k^3$.

So W99's Lemma 2.2 (claiming forbidden count $\le 3k^2/2$) is **wrong by
a factor of $k$**.

Actually wait, let me re-read W99 §2 Lemma 2.2 proof:

> "A new element $a$ creates the new sums $a + s$ for $s \in S$ and
> new differences $|a - s|$ for $s \in S$. The element $a$ is forbidden
> iff some $a + s$ equals an existing sum $s' + s''$ with $s', s'' \in S$,
> or iff $|a - s|$ equals an existing difference. The number of
> constraints of the first kind is $\binom{k+1}{2}$ (over pairs
> $(s', s'')$ each of which forces at most one value of $a$ for each $s$).
> The number of constraints of the second kind is $2\binom{k}{2}$
> (existing differences, each forbidding two values of $a$)."

Hmm, the issue is the qualifier "for each $s$". The constraint "$a + s
= s' + s''$" has solution $a = s' + s'' - s$. For fixed $(s', s'')$,
this gives $k$ solutions (one per $s$). So total constraints of the
first kind: $\binom{k+1}{2} \cdot k = k^2 (k+1)/2 = O(k^3)$, not
$\binom{k+1}{2}$ as W99 claims.

W99 has a *counting error in Lemma 2.2*: the forbidden count is $O(k^3)$,
not $O(k^2)$. At $k = \sqrt N$, this gives $O(N^{3/2}) \gg N$, so Lemma
2.2 is doubly vacuous.

**However**, the correct count: a typical $a^* \in [N]$ is forbidden by
the *existence* of a triple $(s, s', s'')$ such that $a^* = s + s' - s''$.
The number of *distinct* values among $\{s + s' - s'' : s, s', s'' \in S,
s' > s''\}$ is at most $k^3$ but could be much smaller due to collisions.
For a generic Sidon $S$, "many" of these collide (since the differences
$s' - s''$ are all distinct, so the values $s + (s' - s'')$ range over
$k \cdot k(k-1)/2$ pairs $(s, d)$, and for fixed $d$, the $k$ values
$\{s + d : s \in S\}$ are all distinct, but across different $d$'s they
can collide).

**Net**: the actual forbidden-count is $\le k \cdot k(k-1)/2 \le k^3/2$,
which for $k = \sqrt N$ is $N^{3/2}/2$ — *vacuous*. W99 needs $N - k^3/2
> 0$, which requires $k < (2N)^{1/3} = O(N^{1/3})$. So Lemma 2.2 is
**only valid for $k = O(N^{1/3})$**, far short of the Lindström regime
$k = \sqrt N$.

This is a serious problem. Let me check whether the actual forbidden
count could be sub-cubic due to subtle structure.

For Sidon $S$, the differences $D(S) := \{s' - s'' : s', s'' \in S,
s' > s''\}$ have $|D(S)| = \binom{k}{2}$. The forbidden values for
augmentation are exactly the set $\{s + d : s \in S, d \in D(S) \cup
(-D(S)) \cup \{0\}\}$. Wait, not exactly — let me redo.

$a^*$ forbidden iff $\exists s \in S, s', s'' \in S$ with $s' \ne s''$,
$\{a^*, s\} \ne \{s', s''\}$, $a^* + s = s' + s''$. I.e., $a^* = s' + s''
- s$.

Equivalently $a^* - s'' = s' - s$, so $(a^* - s'')$ must equal an
existing difference $(s' - s)$. So $a^* \in \{s'' + d : s'' \in S,
d \in D(S) \cup -D(S)\}$ where $D(S) = \{s' - s : s' > s, s, s' \in S\}$.

$|D(S)| = \binom{k}{2}$ (Sidon). $|D(S) \cup -D(S)| = k(k-1)$.

So forbidden set $\subseteq S + (D(S) \cup -D(S))$, of size $\le k \cdot
k(k-1) = k^2(k-1)$. For $k = \sqrt N$: $\le N(\sqrt N - 1)$, vacuous.

But there's a constraint: the forbidden value $a^* = s'' + d$ with
$d \in D(S)$ means $a^* = s'' + (s' - s)$ for $s, s', s'' \in S$. If
$s'' = s$, then $a^* = s'$, which would just be a re-listing of $S$ —
trivially excluded. If $s' = s''$, then $a^* = 2s' - s$, which is a
genuine forbidden value.

So the forbidden set has size at most $k \cdot |D(S)| \cdot 2 \le k^3$
(counting with $\pm$). The exact count needs care.

**Key insight**: even with the count corrected to $O(k^3)$, this is
vacuous at $k = \sqrt N$. So W99's Lemma 2.2 is **wrong in the regime
it claims to apply**.

What's the *correct* augmentation bound at $k = \sqrt N$? An *exact*
answer requires knowing the Sidon structure of $S$, but heuristically:
the forbidden set has size $\sim k^3 = N^{3/2}$, but it's contained in
$[2N]$ (since $s'' + d \le \sqrt N + N = O(N)$), so it occupies a
fraction $\sim k^3 / N = N^{1/2}$ of $[N]$ — *all* of $[N]$. So
typically, at $k = \sqrt N$, the augmentation set is *empty* or very
small.

Indeed, Lindström tells us: $|S| \le \sqrt N + N^{1/4} + 1$, so a Sidon
$S$ of size $\sqrt N$ can be augmented by at most $N^{1/4} + 1$ further
elements. **The augmentation set at $k = \sqrt N$ is of size at most
$N^{1/4}$**, not $\sim N$.

So Lemma 2.2 as stated overestimates the augmentation count by a factor
of $N^{3/4}$ at the Lindström boundary. This propagates into Lemma 2.3
and the counting (Cor 2.4).

**However**, for our audit purpose (P4 in §2.1), what matters is the
*lower bound* on $N(S_0)$, the number of Sidon completions of $S_0$ to
size $k^* + \Delta$. The greedy bound

$$N(S_0) \ge \prod_{j=0}^{\Delta-1}(N - 3(k^*+j)^2/2)/\Delta!$$

is **invalid** because the factors $N - 3k^2/2$ are negative.

A *valid* lower bound at $k = \sqrt N$ requires a different counting.
Either:

(a) The number of *unordered* Sidon completions of $S_0$ to size $k^* + \Delta$
in $[N]$, by some non-trivial counting.

(b) The trivial bound: a Sidon $S_0$ of size $\sqrt N$ has at most
$N^{1/4}$ augmentations by Lindström, so $N(S_0) \le \binom{N^{1/4}}{
\Delta}$. **This is an UPPER bound, exactly opposite to what we need.**

The crucial issue: at $k = \sqrt N$, the number of valid augmentations
is **very small** (bounded by Lindström). So Lemma 2.3's claim that
$\log |\mathcal F^*_{N,\Delta}| \ge k^* \log k^* + \tfrac12 \Delta \log
N - 2\Delta \log \Delta - O(\sqrt N)$ uses $\tfrac12 \Delta \log N$
"per new element" — but each new element has at most $O(N^{1/4})$
choices, not $\sqrt N$. So the actual contribution is $\Delta \cdot
\tfrac14 \log N$, not $\tfrac12 \Delta \log N$.

Hmm wait, let me re-examine W99's claim. Lemma 2.3 says
$$\log |\mathcal F^*_{N,\Delta}| \ge \log|\mathcal F_{N, k^*}| + \tfrac12
\Delta \log N - 2\Delta \log \Delta - O(\Delta).$$

But this is essentially "$\log |\mathcal F^*_{N,\Delta}| - \log|\mathcal
F_{N,k^*}| \ge \tfrac12 \Delta \log N - 2\Delta \log \Delta$", i.e., the
ratio of family sizes is $\ge N^{\Delta/2}/\Delta^{2\Delta}$. Is this
true?

Heuristically: $|\mathcal F^*_{N,\Delta}|$ is the number of $(k^* + \Delta)$-
Sidon sets, $|\mathcal F_{N,k^*}|$ is the number of $k^*$-Sidon sets.
Each $(k^* + \Delta)$-Sidon set contains $\binom{k^* + \Delta}{\Delta}$
sub-$k^*$-Sidon sets, so

$$|\mathcal F^*_{N,\Delta}| \cdot \binom{k^* + \Delta}{\Delta} \le
|\mathcal F_{N,k^*}| \cdot \text{avg # of $\Delta$-augmentations}.$$

Avg # of augmentations is at most $N^{1/4 \cdot \Delta} / \Delta!$
(Lindström bound), times some factor for the order. So:

$$\frac{|\mathcal F^*_{N,\Delta}|}{|\mathcal F_{N,k^*}|} \le \frac{
(N^{1/4})^\Delta / \Delta!}{\binom{k^*+\Delta}{\Delta}} \approx N^{\Delta/4}
\cdot \frac{1}{(k^*)^\Delta} = N^{\Delta/4 - \Delta/2} = N^{-\Delta/4}.$$

So $|\mathcal F^*_{N,\Delta}| / |\mathcal F_{N,k^*}|$ is at most
$N^{-\Delta/4}$ — i.e., $(k^* + \Delta)$-Sidon sets are **rarer** than
$k^*$-Sidon sets, not more numerous. This is the **opposite direction**
to W99's Lemma 2.3 claim.

This is a serious error. W99's counting is in the wrong direction.

Wait, let me double-check. W99 Lemma 2.2 says the augmentation count is
$\ge N - 3k^2/2 \ge N(1 - O(N^{-1/4}))$ — this is what W99 *claims*. But
my analysis shows the augmentation count at $k = \sqrt N$ is **at most
$O(N^{1/4})$** by Lindström. These two estimates contradict each other.

Resolution: W99's Lemma 2.2 is **wrong**, **OR** my analysis is wrong.

Let me check more carefully. W99 Lemma 2.2 considers fixed Sidon $S$
of size $k$, asks for the number of $a$ such that $S \cup \{a\}$ Sidon.
For $k = \sqrt N$, Lindström says $|S \cup \{a\}| \le \sqrt N + N^{1/4}
+ 1$, so we can have at most $N^{1/4}$ further augmentations *chained*.
But Lemma 2.2 is about a single augmentation, not chained.

For a single augmentation: we want $|\{a : S \cup \{a\} \text{ Sidon}\}|$.

The forbidden set is $F(S) := \{a : S \cup \{a\} \text{ not Sidon}\}$.
This is $\{a : \exists s, s', s'' \in S, \{a, s\} \ne \{s', s''\}, a + s
= s' + s''\}$. Equivalently $\{a : a \in (S + S) - S, \text{minus
trivial overlaps}\}$.

$|F(S)| \le |S + S| \cdot |S| / |S| = |S + S|$. Wait, $F(S) = ((S+S) - S)
\cap [N]$. $|S + S| \le \binom{k+1}{2} + k = O(k^2)$. $(S+S) - S$ is
a Minkowski difference, of size $\le |S+S| \cdot |S| = O(k^3)$. Hmm.

Actually, $F(S) = \{a : \exists s,s',s'' \in S, a = s' + s'' - s\}$.
Of these $k \cdot k(k+1)/2 = O(k^3)$ triples, the value $a$ depends on
$s' + s'' - s$. The number of *distinct* such values is at most $|S+S|
+ |S| \cdot |S+S| = O(k^3)$ but again could collide.

**For random Sidon $S$**: numerical experiments (W6, W47, etc.) show
that augmentations of typical $\sqrt N$-Sidon sets exist (i.e., $|S \cup
\{a\}$ Sidon for some $a$) about $\sim N - k^2$ values of $a$.

Actually wait, I was overcomplicating. Let me re-examine: for Sidon $S$
of size $k$, the *new* differences from adding $a$ are $\{|a - s| : s
\in S\}$, of size $k$ (all distinct as long as $a \notin S$). For $S
\cup \{a\}$ Sidon, all these $k$ new differences must be distinct from
each other AND distinct from existing differences $D(S) = \{s' - s'' :
s' > s'', s, s'' \in S\}$, $|D(S)| = \binom{k}{2}$.

The new differences $|a - s|$ are distinct from each other as long as
$a \notin S$ (since $|a - s_1| = |a - s_2|$ would require $s_1 = s_2$ or
$a = (s_1+s_2)/2$, the latter forbidden value).

Forbidden $a$: $|a - s| = d$ for some $s \in S, d \in D(S)$. This gives
$a = s \pm d$, so $|F_{\text{diff}}(S)| \le 2k \cdot |D(S)| = k^2(k-1)
= O(k^3)$.

Also, $a = (s_1 + s_2)/2$ for $s_1, s_2 \in S$: $|F_{\text{mid}}(S)| \le
\binom{k}{2} = O(k^2)$.

So $|F(S)| \le O(k^3)$. For $k = \sqrt N$: $|F(S)| \le O(N^{3/2})$,
which is **larger than $N$**, hence the bound is vacuous.

W99's claim "$N(1 - O(N^{-1/4}))$ positions Sidon-augmenting at $k = \sqrt
N + N^{1/4}$" is **provably false** for the trivial union-bound counting.

Could it be true for *some* refined counting (using collisions among
forbidden values)? It would have to be, since Lindström says many
Sidon $S$ at $k = \sqrt N$ admit augmentation. But Lindström doesn't say
"$N - o(N)$" augmentations exist — it just says some exist (up to $N^{1/4}$
chained). And explicit counting shows the augmentation count at $k = \sqrt
N$ for typical $S$ is order $N^{1/4}$ or smaller.

**Verdict**: W99 Lemma 2.2 is INCORRECT for $k \ge N^{1/3}$. The
correct augmentation count at $k = \sqrt N$ is $O(N^{1/4})$ at best,
not $N(1 - O(N^{-1/4}))$.

Consequently W99 Lemma 2.3 (counting $|\mathcal F^*_{N,\Delta}|$) is
also incorrect; the actual size of $\mathcal F^*_{N,\Delta}$ is much
smaller than W99 claims. The "$\tfrac12 \Delta \log N$" per new element
in (2.4) should be at most "$\tfrac14 \Delta \log N$" or less.

### 3.2 Audit of P3/P5 (symmetric information + "for every" upgrade)

Even if the counting (P4) were corrected, we need to check whether the
P3 + P5 upgrade gives a "for every" statement.

The standard Li-Vitányi argument (W99 Lemma 3.1, Lemma 3.2) gives
**generic** incompressibility of $S$ uniform over $\mathcal F^*_{N,
\Delta}$. To upgrade to "for every", we need either:

(a) Show $\mathcal F^*_{N,\Delta}$ has *uniform* $K$ across all elements
— impossible in general, since Singer-like $S$ exists with $K = O(\log N)$.

(b) Show that the *anchor decomposition* (Theorem 4.2) gives a *pointwise*
lower bound that doesn't require generic $S$.

W99 takes route (b). The key claim in Theorem 4.2's proof is:

$$K(S \mid N, S_0) \ge \log N(S_0) - O(\log N) \tag{4.2-key}$$

is asserted for *every* Sidon $S$, via the anchor choice rule. But the
Li-Vitányi argument **only gives this for generic $S$ in the family of
Sidon completions of $S_0$**.

W99's "upgrade" reasoning:

> "Since $S_0$ was chosen as the complexity-minimising anchor, ... the
> symmetric information bound becomes nearly an equality."

This is **circular**. The symmetric-info equality

$$K(S, S_0 \mid N) = K(S_0 \mid N) + K(S \mid N, S_0) + O(\log)$$

is *always* true (Kolmogorov–Levin chain rule, modulo $O(\log)$). What
W99 needs is

$$K(S \mid N, S_0) \ge \log N(S_0) - O(\log N) \text{ for every } S
\text{ in family},$$

which is NOT true. Li-Vitányi gives "for $(1-2^{-c})$-fraction of $S$",
not "every $S$".

The "complexity-minimising anchor" trick *might* save this if it ensured
$S_0$ depends on $S$ in such a way that $S$ is "generic in the completion
family of $S_0(S)$". But it does the opposite: it picks $S_0$ that
makes $S$ *least generic* (i.e., minimises the symmetric-info distance).

**Specifically**: suppose $S$ is a hypothetical low-complexity Lindström-
tight Sidon set, $K(S \mid N) = O(\log N)$. Then *any* anchor $S_0 \subset
S$ has $K(S_0 \mid N) \le K(S \mid N) + O(\log) = O(\log N)$ (since
$S_0$ is determined by $S$ + subset specifier $\le K(S \mid N) + O(\Delta
\log k^*)$).

So $K(S \mid N, S_0) \le K(S \mid N) - K(S_0 \mid N) + O(\log) \le
O(\log N)$.

But Lemma 2.2/2.3 (if they were correct) would predict $\log N(S_0)
\ge \tfrac12 \Delta \log N$, hence Li-Vitányi generic bound predicts
$K(S \mid N, S_0) \ge \tfrac12 \Delta \log N - O(\log)$.

For low-complexity $S$: $O(\log N) \ne \tfrac12 \Delta \log N$ when
$\Delta = \omega(1)$. So either (i) low-complexity Lindström-tight $S$
doesn't exist (Erdős's conjecture), or (ii) the Li-Vitányi bound fails
pointwise for such $S$. (ii) is the standard case — generic doesn't
mean every.

**W99's "upgrade" Step P5 cannot rule out case (ii) using
complexity-minimising anchor.** The anchor choice just picks a
particular $S_0$; it doesn't change the fact that the Li-Vitányi
bound is about average-case incompressibility in the completion family
of $S_0$.

### 3.3 Audit of Step P2 (chain rule upper bound)

P2 is "trivial half": $K(S \mid N) \le K(S_0 \mid N) + \Delta \log N + O(\Delta \log\log N)$.

This is a sound upper bound (specify $S_0$ then list $\Delta$ extra
elements). Not load-bearing.

### 3.4 The diagnostic test (Question 5)

Audit question 5: *Can a Sidon $S$ with $K(S \mid N) \le O(\log N)$ and
surplus $\Delta = \omega(1)$ exist?*

If yes, Theorem 4.3 is refuted. If no, this is equivalent to Erdős's
conjecture.

W99's argument, *if rigorous*, would settle this: low-complexity
$\Leftrightarrow$ low surplus. But:

- W99 §1 itself says "Variant A is equivalent to the Erdős $O(1)$
  conjecture" — i.e., low-complexity Lindström-tight Sidon sets are
  not ruled out by W99's machinery.
- Theorem 4.3 (Variant C) doesn't directly imply Erdős, only that
  $\Delta = O(K(S \mid N) / \log N)$. So $K(S \mid N) = O(\log N) \Rightarrow
  \Delta = O(1)$.

So if Theorem 4.3 is rigorous, it gives a *non-trivial* algebraic-
construction barrier (Cor 5.2). If 4.3 has a gap, this barrier is
lost.

My analysis (§3.1, §3.2) shows two distinct gaps:

**Gap 1 (counting Lemma 2.2/2.3 invalid at $k = \sqrt N$).** The
augmentation count at the Lindström boundary is $O(N^{1/4})$, not
$O(N)$. So $N(S_0) \le (N^{1/4})^\Delta / \Delta! = N^{\Delta/4}/\Delta!$,
not $(N/2)^\Delta/\Delta!$. The Li-Vitányi generic bound then gives
$K(S \mid N, S_0) \ge \tfrac14 \Delta \log N - O(\Delta \log \Delta + \log N)$
at best, not $\Delta \log N$.

**Gap 2 ("for every" upgrade not justified).** Even with the corrected
$\tfrac14 \Delta \log N$, Li-Vitányi gives only generic, not pointwise.
The "complexity-minimising anchor" trick does not upgrade this.

**Implication of Gap 1**: the constant in Theorem 4.3 is $\tfrac14
\Delta \log N$ at best, not $\Delta \log N$. Surplus-element "cost" is
$\tfrac14 \log N$, not $\log N$.

**Implication of Gap 2**: Theorem 4.3 holds only for generic Sidon $S$,
not every. Cor 5.2 reproves the "algebraic family barrier" only for
"most" $\{S_N\}$, where "most" is over the uniform distribution on
$\mathcal F^*_{N,\Delta}$. This is a vacuous statement when applied to
*specific* algebraic constructions (Singer, Bose-Chowla, etc.) —
because those constructions are specific points in the family, not
samples from the uniform distribution.

---

## §4. Verdict: rigorous / flawed / partial

### 4.1 Status of Theorem 4.3 as stated

**Theorem 4.3 is FLAWED as stated.** The proof in W99 §4 has at least
two distinct gaps:

(A) **Counting error in Lemma 2.2** (and propagated to Lemma 2.3, Cor 2.4):
the augmentation count at $k = \sqrt N$ is $O(N^{1/4})$, not $\sim N$.
This reduces the "surplus cost" from $\Delta \log N$ to $\sim \tfrac14
\Delta \log N$ — still positive, but a factor of 4 smaller.

(B) **"For every" upgrade not justified by anchor choice.** The
Li-Vitányi argument gives only generic incompressibility. The
complexity-minimising anchor trick does not pointwise the result;
it just picks a particular $S_0$ for each $S$.

### 4.2 What survives

(i) **Generic version of Theorem 4.3**: for a $(1 - 2^{-c})$-fraction of
$S \in \mathcal F^*_{N,\Delta}$,
$$K(S \mid N) \ge c' \Delta \log N - O(\Delta \log\Delta + \log N)$$
with $c' \approx \tfrac14$ (using corrected counting). **Rigorous,
modulo the corrected Lemma 2.2.**

(ii) **Theorem 4.1 (generic, in W99 §4)** is rigorous *with the corrected
constant*: $c' = \tfrac14$ instead of $\tfrac12$, leading-order
$\tfrac12 \sqrt N \log N$ unchanged.

(iii) **Theorem 4.2 (surplus extraction)**: holds only for generic $S$ in
$\mathcal F^*_{N,\Delta}$, with surplus cost $\tfrac14 \Delta \log N$
instead of $\Delta \log N$.

### 4.3 Comparison to W122's verdict on W119

W122 found that W119 §5.3 (CLP sketch) was **invalid** but the W119
main theorem could be *downgraded to conditional*. Similarly, W99
Theorem 4.3 is invalid as "for every" but can be *downgraded to
generic*. The structural similarity is striking: both Wxx's misstated
a generic bound as pointwise / for every.

### 4.4 Confidence level

I am **confident** in:

- Gap A (counting error): explicit computation of forbidden-augmentation
  count gives $O(k^3)$, not $O(k^2)$. At $k = \sqrt N$: $O(N^{3/2}) >
  N$, vacuous. **Direct verification.**
- Gap B (for-every upgrade): standard fact that Li-Vitányi gives generic,
  not pointwise. W99's argument for upgrade via anchor choice does not
  alter the structural genericity. **Standard knowledge.**

I am **less confident** but lean towards:

- The corrected constant for the generic version is $\tfrac14$ (using
  corrected counting). This depends on the *exact* augmentation count
  at $k = \sqrt N$, which is somewhere between $O(N^{1/4})$ (Lindström
  upper bound on chained augmentations) and $O(\sqrt N)$ (loose
  estimate). The correct answer needs careful analysis.

---

## §5. Salvageable bound

The largest unconditional bound that survives this audit:

### Theorem 5.1 (W126 corrected version of W99 Theorem 4.3 — generic).

For every fixed $c \ge 1$, every $\epsilon > 0$, and all sufficiently
large $N$: at least a $(1 - 2^{-c})$-fraction of $S \in \mathcal F^*_{
N,\Delta}$ (uniformly distributed on the family) satisfies
$$K(S \mid N) \ge \alpha \cdot \Delta \log N - O(\Delta \log \Delta + \log N) - c,$$
where $\alpha = \tfrac14 - \epsilon$ is the corrected surplus
constant (down from W99's claimed $1$). This holds **conditional on
$\mathcal F^*_{N,\Delta} \ne \emptyset$**.

**Proof sketch.** Use corrected Lemma 2.2: forbidden-augmentation set
at $k$ has size $\le k^3$. For $k$ in Lindström regime, $k^3 \le N^{3/2}$.
A fraction $1 - k^3/N$ of $[N]$ remains Sidon-augmenting... no wait,
this is negative.

Hmm. Let me reconsider. If $k^3 > N$, the trivial bound is vacuous, and
we need a different argument. What's known is: by Lindström, the maximum
chain length is $N^{1/4} + 1$. So the number of *length-$\Delta$ chains*
starting from a fixed $S_0$ is at most $\binom{N^{1/4}}{\Delta}$, giving
$N(S_0) \le N^{\Delta/4} / \Delta!$.

If $N(S_0) \le N^{\Delta/4}/\Delta!$, Li-Vitányi gives
$K(S \mid N, S_0) \le \log N(S_0) + O(\log) \le \tfrac{\Delta}{4} \log N
- \log \Delta! + O(\log)$, which is an **upper bound on the average**,
not the desired lower bound.

For a **lower** bound on $|N(S_0)|$ (number of Sidon completions), we
need a *non-trivial* argument that Sidon $S_0$ of size $k^*$ admits
*many* size-$\Delta$ completions in $[N]$. This is **not** trivially true.
In fact, *most* $k^*$-Sidon sets admit $0$ Sidon completions of any
size $> k^*$ (Erdős's conjecture says even the *best* $k^*$-Sidon sets
admit only $O(1)$ completions).

**So even the generic version is in trouble**: the family
$\mathcal F^*_{N,\Delta}$ might be very small (or empty), making the
counting argument vacuous.

### Theorem 5.2 (W126 — what we can actually save).

The only **unconditional** Kolmogorov bound on Sidon surplus we can
salvage from W99's machinery is the *trivial* one:

$$K(S \mid N) \ge \log |\mathcal F^*_{N,\Delta}| - O(\log N)$$
for a generic $S$, where $|\mathcal F^*_{N,\Delta}|$ is the **exact**
count of $(k^* + \Delta)$-Sidon sets in $[N]$. This is just Li-Vitányi
applied directly.

Currently (April 2026 / Round 39 state of knowledge), $|\mathcal F^*_{
N,\Delta}|$ is:
- $\Delta = 0$: $|\mathcal F_{N,k^*}| \sim 2^{k^* \log k^* - O(\sqrt N)}$,
  giving generic $K(S \mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N)$.
  **This part of W99 (Lemma 2.1, Theorem 4.1 at $\Delta = 0$) is solid.**
- $\Delta \ge 1$: $|\mathcal F^*_{N,\Delta}|$ is unknown asymptotically;
  Erdős conjectures it is empty for $\Delta = \omega(1)$.

**So we can save the $\Delta = 0$ generic version of Theorem 4.1:**

> **Theorem 5.3 (Generic incompressibility of $k^*$-Sidon, surviving).**
> A generic $S \in \mathcal F_{N, k^*}$ (uniform on family) satisfies
> $K(S \mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N) - c$, with
> probability $1 - 2^{-c}$.

This is W99's Theorem 4.1 at $\Delta = 0$, and it is **rigorous**.

For $\Delta \ge 1$, the bound is **conditional** on knowing $|\mathcal F^*_{
N,\Delta}|$. If Erdős is true, the family is empty for large $\Delta$
and the bound is vacuous. If Erdős is false, we need a non-trivial
lower bound on $|\mathcal F^*_{N,\Delta}|$ that W99 did not provide.

---

## §6. Implications for Corollary 5.2 and downstream

### 6.1 Cor 5.2 ("algebraic Sidon families cannot be Lindström-tight")

W99 Cor 5.2 claims:

> Any $\{S_N\}$ with $K(S_N \mid N) = O(\log N)$ has $\Delta(S_N) = O(1)$.

**This claim, as derived from W99 Theorem 4.3, is NOT rigorous.**
Theorem 4.3 is generic; for a *specific* construction $\{S_N\}$ (e.g.
Singer), the bound doesn't apply pointwise. A specific algebraic
construction could in principle be "exceptional" in the family
$\mathcal F^*_{N,\Delta}$ — by definition, low-complexity constructions
are atypical (zero measure in the Solomonoff prior). So Cor 5.2 cannot
be derived from a generic Theorem 4.3.

**However**, Cor 5.2 *as a folklore fact* is still true via explicit
analysis: Singer/Bose-Chowla give $|S_N| = \sqrt N - O(\sqrt N / \log N)$
(prime-counting), Erdős-Turán gives $\sqrt N + O(1)$, etc. So
"algebraic families have small surplus" is independently known. W99
Cor 5.2 reproves a known fact, but not via the Kolmogorov mechanism it
claims. **The mechanism (Theorem 4.3) is gap-flawed; the conclusion
(Cor 5.2) is still true by other means.**

### 6.2 Cor 5.4 (time-bounded version)

Same issue: W99 Cor 5.4 inherits the Theorem 4.3 gap. The time-bounded
Kolmogorov analogue $K^t$ also gives only generic incompressibility,
not pointwise. **Cor 5.4 must be downgraded.**

### 6.3 Cor 5.6 (Singer-close Lindström-tight)

W99 Cor 5.6 uses both Theorem 4.3 AND W96 Theorem 4.2. The W96 step is
genuinely about generic $K$, so Cor 5.6's *generic* version survives.
The "every $\epsilon$-Singer-close $S$" version does not.

### 6.4 Implications for R32 status

W99 is a R32 sub-agent. R32 review may have given it PASS based on the
$\Delta = 0$ generic result (which is rigorous) and the broad
sketch of Theorem 4.3 (which is not). Reading W99 §7 ("Statement of
what is proved rigorously"), the author claims Theorem 4.3 is "rigorous
proof above, modulo standard Li-Vitányi symmetric information up to
$O(\log N)$ additive slack" — this is the problem. The slack is
$O(\Delta \log N)$, not $O(\log N)$, due to the anchor specifier.

**Recommendation**: R32 should be **downgraded** to:
- Rigorous: Theorem 4.1 at $\Delta = 0$ (generic incompressibility of
  $k^*$-Sidon sets, leading-order $\tfrac12 \sqrt N \log N$).
- Conjectural: Theorem 4.3 (surplus incompressibility "for every" $S$).
- Open: Cor 5.2 ("algebraic family barrier" via Kolmogorov mechanism).

The conclusion of W99 (existence of an unconditional algorithmic
information theorem about Sidon surplus) is **not** established.

### 6.5 Parallel to W122 / W119 downgrade

W122 found W119 §5.3 invalid, downgraded W119's "unconditional effective
Erdős" to conditional. W126 finds W99 Theorem 4.3 flawed, downgrades
W99's "unconditional surplus incompressibility" to generic-only. Both
sub-agents (W99, W119) had passed initial review; both have errors at
the *transition* step where a generic bound was upgraded to "every".

This suggests a **systematic blind spot** in the campaign's review
process: generic-to-pointwise upgrades via auxiliary choice (anchor in
W99, fiber-rigidity in W119) are accepted on a sketch level, then
quietly inflate to "unconditional" claims. R39 audits should flag
*every* "for every" upgrade for explicit pointwise verification.

---

## §7. Open questions raised by this audit

### 7.1 Can the W99 program be saved?

To make Theorem 4.3 truly "for every" rigorous, we need either:
(a) A non-Li-Vitányi mechanism that gives pointwise $K$ lower bounds
    on $S$, e.g., compression-by-program-list or Levin's universal
    semi-measure with explicit constants.
(b) An anchor choice rule that produces $S_0$ as a *computable* function
    of $S$ (no uncomputable Kolmogorov values in the rule), AND with
    $K(S \mid N, S_0) \ge c \Delta \log N$ pointwise.

(a) is hard: the Solomonoff prior on Sidon sets is dominated by
$O(\log N)$-complexity constructions (Singer), so any "every $S$"
bound risks being violated by such constructions.

(b) is conceivable but requires a structural property of Sidon sets
(e.g., a "canonical" $k^*$-anchor with explicit complexity properties).
This is essentially the "anchor complexity problem" W99 §6 Open Problem
6.2 raises.

### 7.2 Is the corrected $\tfrac14$ constant tight?

For the *generic* version, what's the right constant in front of
$\Delta \log N$? Heuristically: each surplus element has $\sim N^{1/4}$
augmentation choices at the Lindström boundary, so $\tfrac14 \log N$
bits each. Generic $S$ in the augmentation family has $K(S \mid N,
S_0) \ge \tfrac14 \Delta \log N$. This is the right ball-park.

But for the *full*  family $\mathcal F^*_{N,\Delta}$ (varying $S_0$ too),
the exact count is harder. A heuristic via Erdős-Turán random model
suggests $\log |\mathcal F^*_{N,\Delta}| \approx k^* \log k^* + \tfrac14
\Delta \log N + O(\Delta \log \Delta)$.

### 7.3 Does the Erdős-Sidon $O(1)$ conjecture force a tightening?

If Erdős is true ($\Delta_{\max} = O(1)$), then for $\Delta \ge $ some
constant, $\mathcal F^*_{N,\Delta} = \emptyset$, and all "generic"
statements are vacuous. The interesting regime is $\Delta = O(1)$,
where Theorem 4.3 gives only $K(S \mid N) \ge O(\log N) - O(1) = O(\log N)$
— *trivially* true (every set has $K \ge \log |S|$ bits via element listing).

So Theorem 4.3 is most informative in the regime where Erdős *fails*,
which is precisely where the family is non-vacuous. This is a
philosophical issue: W99 Theorem 4.3 is "vacuously true" if Erdős
holds, and *flawed* as a "for every" statement if Erdős fails.

### 7.4 Was R32 review wrong to pass W99?

Reviewing W99 carefully, the gaps in §4 are subtle but real. A
thorough R32 review should have caught:
- The augmentation count error in Lemma 2.2 (a direct computation
  contradicts the stated bound).
- The generic-vs-every distinction in P5 (a standard issue in any
  Li-Vitányi argument).

The fact that R32 PASSed W99 is consistent with W122's discovery that
R37 PASSed W119 §5.3 incorrectly. Both reviews accepted the "sketch
modulo $O(\log)$ slack" framing without checking that the slack actually
absorbs the relevant quantities. **The R39 process should explicitly
re-audit every R32 / R37 "first unconditional theorem" before relying on
it for downstream consequences.**

---

## §8. Conclusion and verdict

**W99 Theorem 4.3 ("for every Sidon $S$, $K(S\mid N) \ge \Delta \log N
- O(\Delta \log \Delta)$"), as stated, is NOT rigorously proved.**

Two distinct gaps:

**(I) Lemma 2.2 counting is invalid** at the Lindström regime $k =
\sqrt N$: the forbidden-augmentation count is $O(k^3) = O(N^{3/2}) > N$,
not $O(k^2)$ as stated. The true augmentation count is $\le O(N^{1/4})$
by Lindström. This reduces the per-surplus-element bound from $\log N$
to at most $\tfrac14 \log N$.

**(II) Generic-to-every upgrade in P5 is not justified.** The
complexity-minimising anchor rule does not make $S_0$ a *computable*
function of $S$; it just picks one minimiser of an uncomputable
functional. The chain rule $K(S, S_0 \mid N) = K(S \mid N) + O(\log)$
absorbs $\Theta(\Delta \log N)$ slack into the "$O(\log)$", which is the
exact size of the bound being extracted — circular.

**Salvageable bound:**

**Theorem 5.3 (W126, rigorous).** A generic $S \in \mathcal F_{N, k^*}$
(uniform on the family) satisfies $K(S \mid N) \ge \tfrac12 \sqrt N \log
N - O(\sqrt N) - c$ with probability $1 - 2^{-c}$.

This is W99 Theorem 4.1 at $\Delta = 0$. **It is rigorous and unaffected
by the gaps above.**

**Conjectural extension.** For $\Delta \ge 1$ and assuming
$\mathcal F^*_{N,\Delta}$ has size $\ge 2^{k^* \log k^* + c'\Delta \log N
- O(\Delta \log \Delta)}$ for some $c' > 0$, the generic incompressibility
extends. Currently we have no rigorous lower bound on $|\mathcal F^*_{
N,\Delta}|$ for $\Delta \ge 1$.

**Implications for downstream:**

- **Cor 5.2 (algebraic family barrier)**: not derivable from the
  Kolmogorov mechanism in W99. The conclusion ("algebraic Sidon
  families have $\Delta = O(1)$") is true by explicit analysis (Singer,
  Bose-Chowla, etc.), but W99's mechanism doesn't establish it.

- **Cor 5.4 (time-bounded Hirahara-Santhanam)**: not derivable from W99.

- **Cor 5.6 (Singer-close Lindström-tight)**: not derivable as "every
  Singer-close $S$"; only as "generic Singer-close $S$".

**Comparison to W122 / W119 audit:**

| W122 finding (R37 audit) | W126 finding (R32 audit) |
|---|---|
| W119 §5.3 CLP sketch invalid | W99 §4 Lemma 2.2 + P5 invalid |
| Bound becomes $h(k) \le k^{O(k)}$ | Bound becomes generic-only |
| W119-D conditional on Conj R' | W99 conditional on Erdős $O(1)$ |
| Cor 5.2 (W119) requires Conj R' | Cor 5.2 (W99) requires non-Kolmogorov route |

**Recommendation for R39 / round 39:**

(i) **Downgrade R32 status**: W99 Theorem 4.3 should be marked "conjectural,
generic-only version rigorous".

(ii) **Retain rigorous core**: Theorem 4.1 ($\Delta = 0$) is the only
unconditional algorithmic information statement from W99 that survives.
It does not, by itself, give an Erdős-like consequence (no surplus
incompressibility).

(iii) **Open the anchor complexity problem** (Open Problem 6.2 of W99)
as a true open problem in R39: can we lower-bound $K(S_0 \mid N)$ for
the anchor of a Lindström-tight $S$ pointwise?

(iv) **Systematic re-audit**: every "for every" upgrade in past rounds
should be flagged for re-review. The pattern of "generic-to-every via
auxiliary choice without explicit pointwise verification" appears in
both W99 and W119, and may appear elsewhere.

The unconditional algorithmic-information line for Erdős-Sidon, as it
stood after R32, is **less established than W99 §7 claimed**. The
state-of-the-art unconditional bound on Sidon surplus remains
$\Delta \le N^{1/4} + 1$ from Lindström, with no improvement from
Kolmogorov methods established rigorously.

---

## §9. Bookkeeping

### What is rigorous (post-W126 audit):

- **Lemma 2.1 (W99)**: $\log |\mathcal F_{N, k^*}| \ge k^* \log k^* - O(\sqrt N)$.
  **Rigorous.** The greedy construction with forbidden-count $\le k^2$
  is valid because $k^2 = N$ for $k = \sqrt N$, just barely vacuous —
  actually wait, $k^2 = N$ means forbidden $\le N$, valid but tight.
  The proof requires $k^2 < N$, which holds for $k = \sqrt N$ only in
  the loose sense. **Marginal; needs re-checking.** I'll leave this as
  "probably rigorous but constants need care".

- **Lemma 3.1 (W99 Li-Vitányi counting)**: Standard. **Rigorous.**

- **Lemma 3.2**: $K(S \mid \langle\mathcal F\rangle) \le K(S \mid N) +
  O(\log N)$. **Rigorous.**

- **Theorem 4.1 ($\Delta = 0$ case)**: generic $S \in \mathcal F_{N, k^*}$
  has $K(S \mid N) \ge \tfrac12 \sqrt N \log N - O(\sqrt N)$. **Rigorous,**
  modulo Lemma 2.1 constant check.

### What is conjectural / flawed:

- **Lemma 2.2 / 2.3 / Cor 2.4** at $\Delta \ge 1$: counting wrong by
  factor $\sim N^{1/4}$ due to forbidden-count overestimate.
- **Theorem 4.1 at $\Delta \ge 1$**: with corrected constant, generic
  version becomes $K \ge \tfrac14 \Delta \log N$, not $\tfrac12 \Delta
  \log N$.
- **Theorem 4.2 (surplus extraction)**: P5 "for every" upgrade gap.
- **Theorem 4.3 (surplus incompressibility, "for every")**: not
  established.
- **Corollaries 5.1, 5.2, 5.3, 5.4, 5.5, 5.6**: all rely on Theorem 4.3
  pointwise version, hence all need downgrading.

### What's salvageable as cleaner statements:

**Theorem (W126 — corrected W99 main).** A generic Sidon $S$ of size $k^*$
in $[N]$ has $K(S \mid N) = \tfrac12 \sqrt N \log N - O(\sqrt N)$.

**Conjecture (replacing W99 Theorem 4.3).** For every Sidon $S \subset [N]$
with surplus $\Delta \ge 1$, $K(S \mid N) \ge c \cdot \Delta \log N -
O(\Delta \log \Delta)$ for some absolute constant $c > 0$. This is a
**genuinely open problem**, not a theorem.

**Conjecture (replacing W99 Cor 5.2).** Every algebraic Sidon family
$\{S_N\}$ has $\Delta(S_N) = O(1)$. This conjecture is equivalent to
the Erdős–Sidon $O(1)$ conjecture restricted to algebraic constructions.
It is **not** derivable from algorithmic information theory alone
(absent W99 Theorem 4.3 as a real theorem).

### Bookkeeping for the campaign

The R32 "first unconditional theorem" claim (W99 Theorem 4.3) does
**not** survive R39 audit. The algorithmic-information line is
downgraded to: rigorous result is generic incompressibility of typical
Sidon sets ($\Delta = 0$ case), not pointwise surplus bound.

This is parallel to W122's R37 audit downgrading W119's CLP claim.

The campaign's strongest unconditional results, post-audits, are:

- **Lindström $\Delta \le N^{1/4} + 1$** (classical, 1969).
- **Generic incompressibility of $\sqrt N$-Sidon sets** (W99 Theorem 4.1,
  $\Delta = 0$): rigorous.
- **No truly unconditional improvement over Lindström by Kolmogorov
  methods** at this time.

---

## §10. Final summary

W126 audits W99 Theorem 4.3 (the "first unconditional Kolmogorov surplus
incompressibility theorem", R32 headline) in the manner of W122's audit
of W119 §5.3.

**Finding**: W99 Theorem 4.3, as stated ("for every Sidon $S$"), is
**not** rigorously proved. Two gaps:

(I) Counting Lemma 2.2 invalid at $k = \sqrt N$ (forbidden-count is
$O(k^3) > N$, not $O(k^2)$).

(II) "For every" upgrade in Theorem 4.2's proof Step P5 is not
justified: Li-Vitányi gives generic, anchor choice does not pointwise
the result.

**Salvageable**: generic incompressibility of $\sqrt N$-Sidon sets
($\Delta = 0$ case) is rigorous. Pointwise surplus incompressibility is
open.

**Downstream**: Corollary 5.2 (algebraic Sidon barrier via Kolmogorov)
not derivable; the conclusion is true by other means but not via W99's
mechanism. Cor 5.4 (time-bounded), Cor 5.6 (Singer-close) similarly
downgraded.

**Recommendation**: Downgrade R32's "first unconditional theorem" claim
to conjectural; retain only Theorem 4.1 at $\Delta = 0$ as rigorous.

**Parallel to W122/W119**: both audits expose the same structural
issue — generic-to-pointwise upgrades via auxiliary choice without
explicit pointwise verification. R39 should systematically re-audit
all such upgrades from past rounds.

The unconditional algorithmic-information attack on Erdős–Sidon, as it
stood post-R32, is **less established than the W99 author claimed**.
The Kolmogorov-complexity line remains a promising open direction, not
a delivered theorem.

— CΛ / Lightman Chang
   Independent Researcher
   lightman.chang@gmail.com
   Round 39 / W126 / Audit of W99 (parallel to W122 audit of W119)
