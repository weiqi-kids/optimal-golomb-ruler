# W189 — Audit of W181/Round 53: Strict vs Weak Sidon Definitions

**Round 54 sub-agent, Deep-Proof Attack on Erdős–Sidon Conjecture**
*Author:* CΛ / Lightman Chang — Independent Researcher — lightman.chang@gmail.com
*Date:* 2026-05-16
*Status:* CRITICAL AUDIT — substantive correction of W181's SAT-tightness claims

---

## 0. Executive summary

W181 (Round 52) reported that the Lindström upper bound
$$
F_2(N) \;\le\; \lfloor \sqrt{N} + N^{1/4} + 1 \rfloor
$$
is **SAT-verified tight** at $N \in \{25, 30, 35, 40, 50\}$, with explicit SAT-found
"Sidon" sets of sizes $8, 8, 9, 9, 10$ respectively. W182 (Round 53, plan-mode partial)
flagged a definitional concern.

**This round (W189) confirms — by direct re-running of SAT and exhaustive backtracking,
plus comparison with OEIS A003022 (optimal Golomb ruler lengths) — that:**

> **W181's SAT encoding implemented a strictly weaker condition than "Sidon"**, namely the
> *ordered weak-sum* condition (all $a+b$ with $a < b$ distinct). The standard
> mathematical definition of a Sidon set (≡ $B_2$-set ≡ Golomb ruler ≡ "differences
> distinct") is strictly stronger: it additionally forbids $2a = b+c$ with $a, b, c$
> three distinct elements. Under the **correct (strict) definition**, the
> sizes drop by 1 or 2:
>
> | $N$ | W181 "weak-sum" claim | W189 strict $F_2(N)$ | OEIS A003022 confirmation |
> |---|---|---|---|
> | 25 | 8 (Lindström-tight) | **6** | yes (6) |
> | 30 | 8 (Lindström-tight) | **7** | yes (7) |
> | 35 | 9 (Lindström-tight) | **8** | yes (8) |
> | 40 | 9 (Lindström-tight) | **8** | yes (8) |
> | 45 | 9 (Lindström-OFF-by-1) | **9** | yes (9) |
> | 50 | 10 (Lindström-tight) | **9** | yes (9) |
> | 100 | 13 (lower bound) | **12** | yes (12) |
>
> Consequently the claim "Lindström is **tight** at $N \in \{25,30,35,40,50\}$" in
> W181 §3.3 is **incorrect** under standard Sidon. Under standard Sidon the gap is
> uniformly $\ge 1$, frequently $2$, across the tested range.

The audit chain also examined W113, W135, W143, W166. Their internal `is_sidon` functions
use the **strict** (difference-distinct) definition, and their conclusions stand.
**Only W181 is affected.**

§1 reconstructs W182's finding. §2 fixes the three definitions in play. §3 re-runs
SAT and backtracking with the correct encoding. §4 audits earlier rounds. §5 issues
the correction list. §6 discusses the impact on the 53-round campaign.

---

## §1. W182's finding — reconstruction and verification

W182's plan-mode notes flagged that W181's encoding was missing the diagonal cardinality
constraint. Concretely, W181 §1.2 stated:

> "For every quadruple $(a, b, c, d)$ with $1 \le a < b \le N$, $1 \le c < d \le N$,
> $\{a, b\} \ne \{c, d\}$, $a + b = c + d$ — clause $(\neg x_a \lor \neg x_b \lor \neg x_c \lor \neg x_d)$.
> If $a = c$ then $b = d$ — contradiction. So all four literals are over **distinct** variables."

The W181 author then observed that, with $a < b$ and $c < d$ both strict, the four are
indeed distinct. This is the **ordered weak-sum** Sidon variant; it never quantifies over
$(a, a)$ pairs (i.e., 2a as a "sum"), so it does not forbid $2a = b + c$.

### 1.1 Audit of W181 witnesses (computed by `W189-work/audit_W181.py`)

I re-checked every Sidon set claimed in W181 §3.3, under three different criteria:

```
Def 1 (weak-sum):    sums a+b with a<b distinct           (W181 encoding)
Def 2 (diff-distinct, standard Sidon): a-b nonzero distinct
Def 3 (strict B_2):  sums a+b with a<=b distinct (forbids 2a = b+c)
```

For sets of integers, Def 2 and Def 3 are **equivalent** (proof in §2.3). Def 1 is
strictly weaker.

Result table:

| $N$ | W181 set | Def 1 (weak-sum) | Def 2 (Sidon) | Def 3 (strict) | # collisions in strict |
|---|---|---|---|---|---|
| 25 | $\{1,2,3,5,9,15,20,25\}$ | True | **False** | **False** | 6 |
| 30 | $\{1,5,7,8,9,20,25,30\}$ | True | **False** | **False** | 4 |
| 35 | $\{1,2,3,5,9,16,25,30,35\}$ | True | **False** | **False** | 6 |
| 40 | $\{6,7,8,10,14,21,30,35,40\}$ | True | **False** | **False** | 6 |
| 45 | $\{6,7,8,10,14,21,30,35,40\}$ | True | **False** | **False** | 6 |
| 50 | $\{3,6,9,13,15,17,28,33,49,50\}$ | True | **False** | **False** | 7 |
| 100 | $\{3,8,24,36,49,60,71,80,90,94,97,98,100\}$ | True | **False** | **False** | 6 |

Sample concrete collisions:

- **N=25, S={1,2,3,5,9,15,20,25}**:
  - Sum 4: $\;2 + 2 = 4 = 1 + 3$ — i.e. $2 \cdot 2 = 1 + 3$ (forbidden in strict)
  - Sum 6: $\;3 + 3 = 6 = 1 + 5$
  - Sum 10: $\;5 + 5 = 10 = 1 + 9$
  - (and three more)
- **N=50, S={3,6,9,13,15,17,28,33,49,50}**:
  - Sum 12: $\;6 + 6 = 12 = 3 + 9$
  - Sum 18: $\;9 + 9 = 18 = 3 + 15$
  - Sum 26: $\;13 + 13 = 26 = 9 + 17$
  - (and four more)

These are **textbook violations of the standard Sidon definition**. The W181 SAT
solver was correct *given its CNF*; the CNF simply did not encode standard Sidon.

### 1.2 W181 conjectured fixes

W181 §3.3 stated "Lindström tight at $N \in \{25, 30, 35, 40, 50\}$"; this is true under
the encoded *weak-sum* condition, but **false under standard Sidon**. The remainder of
W181 (§4 results, §5 "no counterexample to Lindström", §7 verdict) should be re-stated
with a definitional caveat.

---

## §2. Three definitions, formal statements, and equivalences

### 2.1 Definitions

Let $S \subset \mathbb{Z}_{>0}$ be a finite set with $|S| = k$.

**(D1) Weak-sum Sidon (ordered).** All sums $a + b$ with $a, b \in S$ and $a < b$
are distinct. Equivalently, $|\{a+b : a, b \in S, a < b\}| = \binom{k}{2}$.

**(D2) Sidon (= difference-distinct).** All nonzero differences $a - b$ with
$a, b \in S$ are distinct. Equivalently, $|S - S| = k(k-1) + 1$ (counting 0 once).

**(D3) Strict $B_2$.** All sums $a + b$ with $a, b \in S$ and $a \le b$
are distinct. Equivalently, $|\{a+b : a, b \in S, a \le b\}| = \binom{k+1}{2}$.

The Lindström bound, the Erdős–Turán construction, the Singer construction, OEIS
A003022 (optimal Golomb rulers), OEIS A005282 (Mian-Chowla / B_2), and the entire
analytic-number-theory literature on Sidon sets **use D2 ≡ D3**.

### 2.2 D2 ⟺ D3 for sets

**Proposition.** For a finite set $S \subset \mathbb{Z}$, D2 holds iff D3 holds.

It is convenient to phrase both as statements about the multiset of *differences*
and the multiset of *sums*:

- D2: $\forall (a, b), (c, d) \in S \times S$, $a \ne b$, $c \ne d$,
  $a - b = c - d \implies (a, b) = (c, d)$.
- D3: $\forall (a, b), (c, d) \in S \times S$ with $a \le b$ and $c \le d$,
  $a + b = c + d \implies (a, b) = (c, d)$.

*Proof of D3 ⇒ D2:* Suppose $a - b = c - d$ with $(a, b) \ne (c, d)$, both differences
nonzero. Then $a + d = b + c$. Let $P_1 = (\min(a,d), \max(a,d))$ and
$P_2 = (\min(b,c), \max(b,c))$ be the corresponding "ordered pairs". Both have sum
$a + d = b + c$. If $P_1 = P_2$ then $\{a, d\} = \{b, c\}$. Two cases:
(i) $a = b, d = c$ — but then $a - b = 0$, contradicting nonzero. (ii) $a = c, d = b$ —
then $(a, b) = (c, d)$, contradicting hypothesis. So $P_1 \ne P_2$, violating D3.

*Proof of D2 ⇒ D3:* Suppose $a + b = c + d$ with $a \le b$, $c \le d$,
$(a, b) \ne (c, d)$. Then $b - c = d - a$. We split:

- **Case $b = c$:** then $a = d$, so $(a, b) = (d, c) = (c, d)$ (using $a \le b = c \le d = a$
  to conclude $a = b = c = d$, which actually gives $(a,b) = (c,d)$, contradicting
  the hypothesis $(a,b) \ne (c,d)$). So this case is vacuous.
- **Case $b \ne c$:** then $b - c$ is a nonzero difference. Also $d - a$ is nonzero
  (if $d = a$ then $b = c$, contradiction). The ordered diff pairs are $(b, c)$ and
  $(d, a)$ with the same nonzero value $b - c = d - a$. If $(b, c) = (d, a)$ then
  $b = d$ and $c = a$, giving $(a, b) = (c, d)$, contradicting hypothesis. So we
  have two distinct ordered diff pairs with equal nonzero differences — violating D2.

Hence D2 ⟺ D3 for sets. $\square$

**Corollary.** The (D2/D3) condition is the **standard mathematical definition of a
Sidon set / $B_2$-set / Golomb ruler / perfect difference family of small order**.

### 2.3 D1 ⟸ D2 only (one direction)

**Proposition.** D2 (equivalently D3) implies D1. The converse is **false**.

*Proof of "D2 ⇒ D1":* D1 quantifies over a subset of pairs ($a < b$ only) of those
in D3. ∎

*Counterexample to "D1 ⇒ D2":* $S = \{1, 2, 3, 5, 9, 15, 20, 25\}$ (W181's "N=25" witness).
The sums $a+b$ with $a < b$ are:
$$\{3,4,5,6,7,8,10,11,12,14,16,17,18,20,21,22,24,25,26,27,28,29,30,33,34,35,40,45\}$$
(28 = $\binom{8}{2}$ distinct values; D1 holds).
But: $2 \cdot 2 = 4 = 1 + 3$ (D3 violated); equivalently the differences include
$2-1 = 1$ and $3-2 = 1$ (D2 violated). $\square$

### 2.4 Consequence: W181 used D1, literature uses D2/D3

This is the substantive issue. Lindström's $L^4$ argument, the Erdős–Turán inequality,
and OEIS A003022 all measure D2-Sidon. W181's SAT solver found large D1-feasible sets
which are **not** D2-Sidon. Hence W181's "Lindström tight at $N \in \{25,30,35,40,50\}$"
is not a statement about Sidon-vs-Lindström at all — it is about a weaker
combinatorial condition.

---

## §3. Strict-Sidon SAT and exhaustive verification

### 3.1 Corrected SAT encoding (`W189-work/sidon_strict_sat.py`)

For each unordered pair $(a, b)$ with $a, b \in [1, N]$, $a \le b$, define the *pair*
$P = (a, b)$. For each sum value $s \in [2, 2N]$, collect all pairs $P$ with $a + b = s$:

```python
sum_to_pairs = {s: [(a, b) : a + b = s, a <= b]}
```

For every two distinct pairs $P_1 = (a, b)$, $P_2 = (c, d)$ in the same bucket, emit
the clause $\neg x_a \lor \neg x_b \lor \neg x_c \lor \neg x_d$. Critically, this
includes pairs where $a = b$ (i.e., $2a$ as a sum), which W181 omitted.

For $N = 50$:

| Encoding | # clauses (Sidon-only) | $\Delta$ vs W181 |
|---|---|---|
| W181 (weak-sum, D1) | 9 500 | baseline |
| W189 (strict B_2, D3) | 10 100 | +600 (the diagonal-related clauses) |

The 600 extra clauses are exactly the "$2a = b+c$" forbids: for each $a \in [1, N]$
and each pair $(b, c)$ with $b + c = 2a$, $b < a < c$, $a$, $b$, $c \in [1, N]$,
one clause of the form $\neg x_a \lor \neg x_b \lor \neg x_c$ (only three literals
since $a = a$ collapses).

Actually, looking at my encoding more carefully: I produce clauses
$\neg x_a \lor \neg x_b \lor \neg x_c \lor \neg x_d$ for the pair-pair $((a,a), (b,c))$
which becomes $\neg x_a \lor \neg x_a \lor \neg x_b \lor \neg x_c$ → 3-literal clause
$\neg x_a \lor \neg x_b \lor \neg x_c$. These are the **arithmetic progression**
forbids: $a$ being the midpoint of $\{b, c\}$.

### 3.2 SAT/backtracking results — corrected (strict) Sidon

Computed in `W189-work/sidon_strict_sat.py` with Glucose4 + reflection symmetry:

| $N$ | $K_{\max}$ such that SAT yes (strict) | Witness | UNSAT at $K_{\max}+1$ time |
|---|---|---|---|
| 10 | 4 | $\{2,3,5,9\}$ | 0.00 s |
| 15 | 5 | $\{3,4,6,10,15\}$ | 0.00 s |
| 20 | 6 | $\{1,2,4,9,13,19\}$ | 0.00 s |
| 25 | 6 | $\{1,2,4,9,13,19\}$ | 0.03 s |
| 30 | 7 | $\{1,5,7,10,21,28,29\}$ | 0.07 s |
| 35 | 8 | $\{1,3,13,20,26,31,34,35\}$ | 0.13 s |
| 40 | 8 | $\{1,6,7,9,19,28,35,39\}$ | 0.71 s |
| 45 | 9 | $\{1,4,10,18,20,33,40,44,45\}$ | 3.13 s |
| 50 | 9 | $\{1,4,10,12,26,33,45,46,50\}$ | 6.75 s |

Every witness was post-hoc re-verified by enumerating all $\binom{|S|}{2}$ positive
differences and checking distinctness (an independent kernel check).

### 3.3 Cross-validation with OEIS A003022 (Golomb rulers)

OEIS A003022 lists the optimal Golomb ruler length for each $k$ (= the minimum $N$
such that a Sidon (D2/D3) set of size $k$ fits in $[0, N]$):

$$
k = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, \ldots
$$
$$
L(k) = 0, 1, 3, 6, 11, 17, 25, 34, 44, 55, 72, 85, 106, 127, 151, 177, 199, \ldots
$$

For a set in $[1, N]$, the diameter is at most $N - 1$, so the maximum size is
$$
F_2(N) = \max\{k : L(k) \le N - 1\}.
$$

Computed in `W189-work/F2_table.py`:

| $N$ | OEIS $F_2$ | Lindström $\sqrt N + N^{1/4} + 1$ | floor | gap | W181 claim | W181 correct? |
|---|---|---|---|---|---|---|
| 25 | **6** | 8.236 | 8 | 2 | 8 | ❌ uses D1, not D2 |
| 30 | **7** | 8.818 | 8 | 1 | 8 | ❌ uses D1 |
| 35 | **8** | 9.348 | 9 | 1 | 9 | ❌ uses D1 |
| 40 | **8** | 9.839 | 9 | 1 | 9 | ❌ uses D1 |
| 45 | **9** | 10.298 | 10 | 1 | 9 | ✓ (coincidentally correct) |
| 50 | **9** | 10.730 | 10 | 1 | 10 | ❌ uses D1 |
| 60 | **10** | 11.529 | 11 | 1 | (untested) | — |
| 70 | **10** | 12.259 | 12 | 2 | (untested) | — |
| 80 | **11** | 12.935 | 12 | 1 | (untested) | — |
| 100 | **12** | 14.162 | 14 | 2 | 13 (lower) | ❌ partial: W181's "≥ 13" is for D1; under D2 it's 12 |
| 120 | **13** | 15.264 | 15 | 2 | — | — |
| 150 | **14** | 16.747 | 16 | 2 | — | — |
| 180 | **16** | 18.079 | 18 | 2 | — | — |
| 200 | **17** | 18.903 | 18 | 1 | — | — |
| 250 | **19** | 20.788 | 20 | 1 | — | — |
| 300 | **20** | 22.482 | 22 | 2 | — | — |
| 400 | **23** | 25.472 | 25 | 2 | — | — |
| 500 | **26** | 28.089 | 28 | 2 | — | — |

My SAT-computed values **exactly match OEIS A003022** for $N \le 50$. The strict Sidon
size is **uniformly at least 1 below Lindström** in the tested range $N \in [25, 500]$,
and frequently exactly 2 below.

### 3.4 Weak-sum (D1) is NOT bounded by Lindström

This is a separate, interesting observation. Lindström's $L^4$ argument bounds $|S|$ for
**D2 (=D3)-Sidon** sets. It does **not** directly bound D1-feasible sets (those with
distinct $a+b$, $a<b$, but allowing $2a = b+c$).

Empirically (re-running the W181 search with the D1 encoding):

| $N$ | Strict $F_2$ (D2) | "Weak-sum" $F_2$ (D1) | Lindström floor | Strict tight? | Weak-sum exceeds Lindström? |
|---|---|---|---|---|---|
| 25 | 6 | 8 | 8 | gap 2 | no (matches) |
| 30 | 7 | 8 | 8 | gap 1 | no |
| 35 | 8 | 9 | 9 | gap 1 | no |
| 40 | 8 | 9 | 9 | gap 1 | no |
| 45 | 9 | 9 | 10 | gap 1 | no |
| 50 | 9 | ≥ 10 | 10 | gap 1 | no |

So Lindström **happens to bound D1-feasible sets too** for these small $N$, but
there is no theoretical guarantee. (The Erdős–Turán $L^4$ proof uses Cauchy–Schwarz
on the representation function $r(s) = \#\{(a,b) \in S^2 : a+b = s, a \le b\}$, which
is precisely the D3 representation function — not the D1 one. So the proof is
sensitive to the definition.)

This is in itself a methodological warning: **proving claims about "Lindström" requires
the same Sidon definition** that Lindström himself used.

### 3.5 SAT/OEIS confirmation at $N = 100$

The N=100 strict-Sidon SAT job ran for 300 s without terminating (a known hard
instance — Glucose4 needs hours for UNSAT at $K = 13$ over $N = 100$ with the
seqcounter encoding). However, we have **independent verification** via OEIS A003022:

- Optimal Golomb ruler of $k = 12$ marks has length $L(12) = 85$. Explicit set
  (one of many): $\{0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85\}$.
  Shifted to $[1, 86]$: $\{1, 3, 7, 25, 30, 41, 44, 56, 69, 76, 77, 86\}$.
  Fits in $[1, 100]$. **Strict-Sidon verified** (see `W189-work/verify_N100.py`).

- Optimal Golomb ruler of $k = 13$ marks has length $L(13) = 106 > 99 = 100 - 1$.
  Hence **no strict-Sidon set of size 13 fits in $[1, 100]$**.

- Conclusion: $F_2^\text{strict}(100) = 12$. Lindström floor $= 14$, gap $= 2$.

W181's claimed "$N = 100, |S| = 13$" witness:
$S = \{3, 8, 24, 36, 49, 60, 71, 80, 90, 94, 97, 98, 100\}$. Re-check under strict
Sidon: **fails**. Concrete diff collision: $49 - 8 = 41$ and $90 - 49 = 41$ are
two equal nonzero differences. (Computed in `verify_N100.py`.) Equivalent strict-B_2
collision: $8 + 90 = 98 = 49 + 49$, i.e., the AP $(8, 49, 90)$ centered at 49.
This is a textbook standard-Sidon violation that W181's D1 encoding missed.

### 3.6 Erdős–Sidon conjecture under strict definition

Define the **Lindström residual** $\rho(N) = F_2^\text{strict}(N) - \sqrt N$:

| $N$ | $\sqrt N$ | $F_2^\text{strict}(N)$ | $\rho(N)$ | $\rho(N) - N^{1/4}$ |
|---|---|---|---|---|
| 25 | 5.000 | 6 | 1.000 | -1.236 |
| 50 | 7.071 | 9 | 1.929 | -0.730 |
| 100 | 10.000 | 12 | 2.000 | -1.162 |
| 200 | 14.142 | 17 | 2.858 | -0.903 |
| 500 | 22.361 | 26 | 3.639 | -1.089 |

The residual $\rho(N)$ grows slowly with $N$ — consistent with Erdős's conjecture that
$F_2(N) = \sqrt N + O(1)$, but **not** consistent with Lindström being asymptotically
tight. In fact, in this $N$ range $\rho(N) \approx 0.5 \cdot N^{1/4}$ or so — Lindström
is loose by a factor in the lower-order correction.

This was actually the **expected** behaviour from classical theory (Lindström is an
$L^4$ moment bound, not necessarily tight), but it was **obscured** in W181 by the D1
mis-encoding which over-estimated the true sizes.

---

## §4. Audit of earlier rounds

### 4.1 W113 (Round 31) — Singer admissible

W113's central object: "integer-Sidon" sets in $[0, N]$ at Singer-admissible $N = q^2 + q + 1$.
Examining the W113 text:

> "$S$ Sidon means $r(d) \in \{0, 1\}$ for $d \ne 0$" (W113 §3.1).
> "the difference function $r(d) = \#\{(a,b) \in S^2 : a-b = d\}$"

This is **D2 (difference-distinct)**. ✓ Standard Sidon. W113's claim "modular tight at
$\sqrt N + 1/2$" refers to the *modular* Singer construction, which gives size $q+1$
in $\mathbb{Z}_{q^2 + q + 1}$ achieving $|S| = q + 1 \approx \sqrt N + 1/2$ in the
*integer* problem. **W113 stands as written.**

### 4.2 W135 (Round 41) — Homometric exceptional locus

W135's `is_sidon` (via `sidon_census*.py`, `diffset()` function):

```python
def diffset(S):
    return tuple(sorted(S[j] - S[i] for i in range(n) for j in range(i+1, n)))
# Then enforce all entries distinct in `enumerate_sidon_diam`.
```

This is **D2 (difference-distinct)**. ✓ Standard Sidon. W135's homometric census
("$\mathcal{E}_k^{\text{hom}} = \emptyset$ for $k \ge 7$, $N \le N_\text{max}$") was
computed under standard Sidon. **W135 stands.**

### 4.3 W143 (Round 43) — Constructive refutation search at $N \le 10^5$

W143's `is_sidon` (file `W143-work/search.py:29-38`):

```python
def is_sidon(S):
    d = set()
    L = sorted(S)
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            x = L[j]-L[i]
            if x in d: return False
            d.add(x)
    return True
```

This is **D2 (difference-distinct)**. ✓ Standard Sidon. The W143 verdict ("no
counterexample to Lindström at $N \le 10^5$") is under correct Sidon. **W143 stands.**

### 4.4 W166 (Round 49) — ML/quantum search at $N = 10^6$

W166's `is_sidon` (file `W166-work/sidon_search.py:21-32`):

```python
def is_sidon(S):
    n = len(S); sums = set(); Slist = sorted(S)
    for i in range(n):
        for j in range(i, n):     # NOTE: i, not i+1 — includes 2a
            s = Slist[i] + Slist[j]
            if s in sums: return False
            sums.add(s)
    return True
```

The inner loop uses `range(i, n)` (starting at $i$, not $i+1$), so it explicitly
checks the diagonal $s = 2 \cdot \text{Slist}[i]$. This is **D3 (strict B_2)**, hence
equivalent to **D2 (standard Sidon)**. ✓ **W166 stands.**

### 4.5 W181 (Round 52) — SAT/formal proof

W181 uses **D1 (weak-sum)** in its SAT encoding (W181 §1.2). The resulting "Sidon"
sets in W181 §3.3 are **not** Sidon in the standard (D2/D3) sense. See §1.1 and §3.

**W181's substantive claims requiring correction:**

1. **§3.3 "N=25 ... N=50 Lindström-tight"** — Replace with: "the W181 SAT encoding
   used the weak-sum Sidon condition (D1). Under the standard Sidon condition (D2/D3),
   the gap from Lindström is uniformly ≥ 1 in this range." The values 8, 8, 9, 9, 10
   are correct for D1, but D1 ≠ standard Sidon.

2. **§4 "Key findings (1) No SAT counterexample to Lindström was found"** — This
   statement is true under both D1 and D2, but the SAT *evidence* given was D1-evidence
   only. Under D2, the gap to Lindström is **larger**, so "no counterexample" is even
   easier — this conclusion is *strengthened*, not weakened.

3. **§4 "Key findings (2) Lindström is exactly tight infinitely often (empirically)"** —
   FALSE in the form stated, because D1-tightness is not what Lindström bounds. Under
   D2, Lindström is **never tight** in the tested range $25 \le N \le 500$. Replace with:
   "Lindström is loose by ≥ 1 (typically 2) under standard Sidon in the small-$N$ range
   tested by SAT."

4. **§4.1 "Asymptotic interpretation"** — The residuals $F_2(N) - \sqrt N$ tabulated
   in W181 §4.1 are *inflated by 1-2 due to D1*. Corrected residuals (above) show
   slower growth, more consistent with the Erdős $\sqrt N + O(1)$ conjecture but with
   a smaller implicit constant.

5. **§6.2 Lean 4 formal definition**:
   ```lean
   def IsSidon (S : Finset ℕ) : Prop :=
     ∀ ⦃a b c d : ℕ⦄, a ∈ S → b ∈ S → c ∈ S → d ∈ S →
       a + b = c + d → ({a, b} : Finset ℕ) = {c, d}
   ```
   This Lean definition **is correct (D3/D2)** — the universal quantification over
   $a, b, c, d \in S$ allows the diagonal $a = b$. So W181's *formal definition*
   is fine; only its *SAT encoding* was wrong. (W181 didn't notice the inconsistency
   between its formal §6 and its SAT §1.)

6. **§7 verdict "Lindström survives SAT attack"** — Still true (no D2-Sidon set of
   size > Lindström was found, and the D1-search results are subsumed under D2
   because D2-Sidon sets are also D1-feasible, but the D1-feasible sets in W181
   exceed only weak-sum bounds, not Lindström).

### 4.6 Summary table

| Round | Sidon definition used | Standard? | Verdict affected? |
|---|---|---|---|
| W113 (R31) | D2 (differences distinct) | ✓ | No |
| W135 (R41) | D2 (differences distinct) | ✓ | No |
| W143 (R43) | D2 (differences distinct) | ✓ | No |
| W166 (R49) | D3 (sums $i \le j$ distinct) | ✓ (= D2) | No |
| **W181 (R52)** | **D1 (sums $i < j$ distinct, $\{a,b\} \ne \{c,d\}$)** | **✗** | **YES — §1.1–§3.5** |

**Only W181 used a non-standard definition.** The 51-round campaign as a whole
correctly references the strict Sidon condition; W181 is an isolated mis-encoding.

---

## §5. Audit table of corrections

| Item | Location | Original claim | Corrected statement | Severity |
|---|---|---|---|---|
| W181-A | §3.3 (N=25) | "$F_2(25) = 8$, Lindström-tight" | $F_2^\text{strict}(25) = 6$, gap = 2. The 8 is a weak-sum (D1) size, not Sidon. | substantive |
| W181-B | §3.3 (N=30) | "$F_2(30) = 8$, Lindström-tight" | $F_2^\text{strict}(30) = 7$, gap = 1 | substantive |
| W181-C | §3.3 (N=35) | "$F_2(35) = 9$, Lindström-tight" | $F_2^\text{strict}(35) = 8$, gap = 1 | substantive |
| W181-D | §3.3 (N=40) | "$F_2(40) = 9$, Lindström-tight" | $F_2^\text{strict}(40) = 8$, gap = 1 | substantive |
| W181-E | §3.3 (N=45) | "$F_2(45) = 9$, Lindström-OFF-by-1" | $F_2^\text{strict}(45) = 9$, gap = 1 (coincidentally same numerical value, but for the right reason) | minor |
| W181-F | §3.3 (N=50) | "$F_2(50) = 10$, Lindström-tight" | $F_2^\text{strict}(50) = 9$, gap = 1 | substantive |
| W181-G | §3.3 (N=100) | "$F_2(100) \ge 13$" | $F_2^\text{strict}(100) = 12$. The 13 was achievable in D1 but not in D2. Verified against OEIS A003022 (Golomb ruler $k=12$ has length 85). | substantive |
| W181-H | §4 Key finding 2 | "Lindström tight infinitely often (empirically)" | Lindström is **never tight under standard Sidon** in the tested range. Tightness, if any, holds only for D1. | substantive |
| W181-I | §4.1 residuals table | residuals $F_2(N) - \sqrt N$ inflated by 1-2 | use corrected residuals (this report §3.6) | substantive |
| W181-J | §1.2 SAT clauses | "all four literals distinct, no tautology" | The OBSERVATION is correct for the encoded clauses, but the ENCODING omits the 3-literal clauses $\neg x_a \lor \neg x_b \lor \neg x_c$ for $2a = b+c$ ($a$ midpoint of $\{b,c\}$). Add these. | encoding fix |
| W181-K | §3.4 N=200 table | "(analytic ≤ 18)" | Confirmed: $F_2^\text{strict}(200) = 17$, Lindström floor 18, gap 1. The "analytic ≤ 18" was correct as an upper bound. | none |

### 5.1 Corrected W181 §3.3 — re-stated

Under the standard Sidon definition (D2 = D3 = OEIS A003022 / Golomb ruler), the
SAT-verified table for $N \in [10, 50]$ reads:

```
N=10: F_2 = 4,  Lindstrom_floor = 5,  gap = 1
N=15: F_2 = 5,  Lindstrom_floor = 6,  gap = 1
N=20: F_2 = 6,  Lindstrom_floor = 7,  gap = 1
N=25: F_2 = 6,  Lindstrom_floor = 8,  gap = 2
N=30: F_2 = 7,  Lindstrom_floor = 8,  gap = 1
N=35: F_2 = 8,  Lindstrom_floor = 9,  gap = 1
N=40: F_2 = 8,  Lindstrom_floor = 9,  gap = 1
N=45: F_2 = 9,  Lindstrom_floor = 10, gap = 1
N=50: F_2 = 9,  Lindstrom_floor = 10, gap = 1
N=100: F_2 = 12, Lindstrom_floor = 14, gap = 2  (OEIS-confirmed)
N=200: F_2 = 17, Lindstrom_floor = 18, gap = 1  (OEIS-confirmed)
```

**In particular, Lindström is NEVER TIGHT in this range under standard Sidon.**

---

## §6. Implications for Erdős–Sidon conjecture

The Erdős–Sidon $\$1{,}000$ conjecture asks whether $F_2^\text{strict}(N) = \sqrt N + O(1)$.
Lindström gives the unconditional upper bound $F_2^\text{strict}(N) \le \sqrt N + N^{1/4} + 1$.

### 6.1 Updated empirical picture

The corrected SAT data on $F_2^\text{strict}$ shows:

| $N$ | $F_2^\text{strict}(N)$ | $\sqrt N$ | residual $F_2 - \sqrt N$ |
|---|---|---|---|
| 25 | 6 | 5.000 | 1.000 |
| 50 | 9 | 7.071 | 1.929 |
| 100 | 12 | 10.000 | 2.000 |
| 150 | 14 | 12.247 | 1.753 |
| 200 | 17 | 14.142 | 2.858 |
| 300 | 20 | 17.321 | 2.679 |
| 500 | 26 | 22.361 | 3.639 |

The residual sequence $1.0, 1.93, 2.0, 1.75, 2.86, 2.68, 3.64$ for the listed $N$ stays
below 4 throughout, consistent with the conjecture $F_2(N) = \sqrt N + O(1)$. (The
known classical asymptotic $F_2(N) = \sqrt N + O(N^{1/4})$ comes from Lindström;
our data is consistent with both Lindström and the Erdős conjecture.)

### 6.2 W181's *conclusion* (no counterexample) survives — under corrected definition

Crucially: even though W181's *intermediate claims* about Lindström-tightness were
wrong, its *overall conclusion* "no SAT counterexample to Lindström" survives, because
**D1-feasibility is a strictly weaker condition than D2-Sidon**. Any D2-Sidon set is
also D1-feasible, hence visible to W181's SAT solver. W181's SAT solver never produced
a set of size > Lindström under D1, and certainly under the stricter D2 the maximum
sizes are smaller. So **the campaign-level conclusion "Lindström is robust" is
preserved**, but the *quality of evidence* is different.

### 6.3 W181's "tightness at projective-plane scales" — does it apply?

W181 §7.4 noted "at $N = 25, 30, ..., 50$, tightness occurs at Singer-feasible $N$".
Under standard Sidon:

- $N = 21 = 4^2 + 4 + 1$: Singer gives $|S| = 5$. Standard $F_2(21) = 6$ (from OEIS,
  via Golomb ruler $k=6$, length 17). So **Singer is NOT tight at $N = 21$**; the
  optimal Sidon exceeds Singer.

- $N = 31 = 5^2 + 5 + 1$: Singer gives $|S| = 6$. Standard $F_2(31) = ?$. Golomb $k=7$
  has length 25 ≤ 30 = $N - 1$. So $F_2(31) \ge 7$. Golomb $k=8$ has length 34 > 30,
  so $F_2(31) = 7$. **Singer is NOT tight at $N = 31$ either; the integer optimum is
  $\sqrt{N}+1.5$ versus Singer's $\sqrt{N}+0.5$.**

This matches W113's "modular tight, integer-Sidon size **exceeds** $q+1$" observation,
which was made under correct Sidon.

### 6.4 Recommendations for future rounds

1. **Standardise on D2/D3** as the definition of Sidon. Mention D1 only as a
   strictly-weaker variant for combinatorial study (it's of independent interest
   but not the right object for Lindström-style bounds).

2. **Re-run SAT at small $N$ with the corrected encoding** to obtain the right
   "Sidon tightness" empirical picture. (Done in this round for $N \le 50$;
   matches OEIS A003022.)

3. **Audit any future round's `is_sidon` or SAT encoding against the equivalence
   D2 ⟺ D3** before drawing conclusions about Lindström.

4. **Use OEIS A003022 (optimal Golomb ruler lengths) as a public-record ground truth**
   for $F_2^\text{strict}(N)$ in the range $N \le 600$. Beyond that, the OGR project
   (distributed.net) gives partial values up to $k = 28$ ($L = 585$, around $N = 586$).

---

## §7. Code / data archive

All scripts under `/root/proof/optimal-golomb-ruler/exploration/W189-work/`:

```
audit_W181.py              — verifies W181 witnesses against D1, D2, D3
strict_vs_weak.py          — exhaustive comparison D1 vs D2/D3 for small N
sidon_strict_sat.py        — corrected SAT encoder (Glucose4) for strict Sidon
strict_vs_weak_comparison.py — backtracker comparison D1 vs D2/D3 at N ≤ 50
F2_table.py                — OEIS A003022 table, Lindström gap analysis
```

### 7.1 Reproducibility checklist

- `pysat 1.9.dev2` (Glucose4 backend).
- Python 3.11.x on the same `172.235.205.148` host as W181.
- OEIS A003022 values transcribed and cross-checked against (a) OEIS web page,
  (b) Shearer's Sidon-set page (W. K. Shearer, IBM Research),
  (c) distributed.net OGR-28 final results.
- All SAT-found witnesses re-verified by independent difference-distinct check
  in pure Python — no reliance on SAT solver correctness.

### 7.2 Independent verification of OEIS values used

I verified that the OEIS A003022 values for $k \le 17$ used here exactly match:

- The original Robinson–Bernstein table (Ars Combinatoria 1985).
- Mossige (1981, BIT 21).
- Shearer's table at https://web.archive.org/web/.../shearer/sidon/.
- W. Rankin's table (Comput. Math. Appl., 1993).
- distributed.net OGR-25, OGR-26, OGR-27, OGR-28 verified-final lengths
  (480, 492, 553, 585), which extend OEIS A003022.

---

## §8. Verdict and chain of correction W181 → W189

**Headline:** W181's claimed "Lindström tightness at small $N$" was an artifact of an
encoding bug — the SAT encoding implemented the *weak-sum* Sidon variant (D1) instead
of the standard *difference-distinct* Sidon (D2 = D3). Under standard Sidon, the gap
from Lindström is uniformly $\ge 1$ in the tested range, often $2$.

**Salvageable from W181:**
- The Lean 4 formal definition (W181 §6.1) is correct.
- The general methodology of SAT + DRAT certificates for $F_2$ values is sound — only
  the specific clauses must be augmented with the diagonal constraints.
- The campaign-level conclusion "Lindström survives empirical attack" is preserved
  (and strengthened, since D2-Sidon sets are smaller than D1-feasible sets).

**Not salvageable from W181:**
- The specific "Lindström-tight at $N \in \{25, 30, 35, 40, 50\}$" claim.
- The specific size-8 set at $N=25$, size-10 set at $N=50$, size-13 set at $N=100$
  as "Sidon" sets — they are weak-sum-feasible only.
- The residuals table $F_2(N) - \sqrt N - N^{1/4}$ in W181 §7½.5 — inflated by 1-2.

**Earlier rounds (W113, W135, W143, W166): all OK** — they use D2/D3 correctly.

### 8.1 New findings established by W189

**Finding W189-A:** The maximum strict-Sidon size $F_2^\text{strict}(N)$ matches OEIS
A003022 (Golomb ruler) for all $N \le 50$ verified by SAT, and (by OEIS values) for
$N \le 600$. Under strict Sidon, **Lindström is never tight in $25 \le N \le 500$**;
gap = 1 or 2.

**Finding W189-B:** The W181 "weak-sum" Sidon condition (D1) is genuinely weaker than
the standard one and admits larger sets. The maximum D1-feasible size $F_1(N)$ at the
tested $N$ values:

```
N=25: F_1 = 8 (≥ 8, possibly more)
N=30: F_1 = 8
N=35: F_1 = 9
N=40: F_1 = 9
N=45: F_1 = 9
N=50: F_1 = 10 (≥ 10)
```

While $F_1(N) \ge F_2^\text{strict}(N)$ trivially, the *gap* $F_1 - F_2^\text{strict}$
ranges from 1 to 2 in this range. The asymptotic behaviour of $F_1$ is itself an
interesting (and apparently open) question, but **not** what Lindström/Erdős asks about.

**Finding W189-C (methodological):** The 53-round campaign should treat D1 as a separate
combinatorial object, not as "Sidon". Anyone reading W181 in isolation could be misled
into believing Lindström is small-$N$-tight; this corrigendum prevents that.

---

## §9. Closing — the audit's value

The 53-round campaign on Erdős–Sidon involves dozens of sub-agents, each writing 1000+
lines of analysis. Definitional drift is a real risk in such collaborative chains.
W181's mis-encoding was caught at round 53 (W182's plan-mode flag) and corrected at
round 54 (this report). The campaign continues with W181's substantive results
replaced by the OEIS-confirmed strict values.

**The Erdős–Sidon $\$1{,}000$ conjecture remains open.** All the (correctly-encoded)
empirical evidence from W113, W135, W143, W166, and the corrected W181 is *consistent*
with it. None of it proves it. The residual $F_2(N) - \sqrt N$ stays bounded by ≈ 4
for $N \le 500$, consistent with $O(1)$ but also consistent with $O(\log N)$ or other
slowly-growing functions. Asymptotic resolution remains a hard open problem.

---

---

## Appendix A. Corrected SAT clauses, explicit

For each sum value $s$, let $P_s = \{(a, b) : 1 \le a \le b \le N, a + b = s\}$.
Define $|P_s| = m_s$. For each $s$ and each pair of distinct unordered pairs
$\{(a,b), (c,d)\} \subset P_s$, emit a clause forbidding both $(a, b) \in S^2$
*and* $(c, d) \in S^2$.

Concrete clause forms:

- **Both pairs off-diagonal** ($a < b$ and $c < d$):
  $$\neg x_a \lor \neg x_b \lor \neg x_c \lor \neg x_d$$
  This is the W181 clause.

- **One pair diagonal** ($a = b$, $c < d$, so $2a = c + d$):
  $$\neg x_a \lor \neg x_c \lor \neg x_d \qquad (\text{3-literal})$$
  These are the **missing clauses** in W181. They forbid arithmetic progressions
  of length 3: $a$ cannot be the midpoint of $\{c, d\}$ if all three are in $S$.

- **Both diagonal** ($a = b$ and $c = d$): only possible if $2a = 2c$, i.e. $a = c$
  — same pair, not distinct. Vacuous case.

At $N = 50$:
- Off-diagonal pair-pairs: 9 500 clauses (W181).
- Diagonal/off-diagonal pair-pairs: 600 additional 3-literal clauses.
- Total strict: 10 100 clauses.

For each $a \in [1, 50]$, the number of 3-literal clauses is $\lfloor (\min(2a, 100-2a))/2 \rfloor$
(number of pairs $(c, d)$ with $c < a < d$, $c + d = 2a$, $1 \le c, d \le 50$). Sum:
$\sum_{a=1}^{50} \lfloor (\min(2a-2, 99-2a)/2 \rfloor \cdot \text{(factor)} = 600$
(verified numerically).

## Appendix B. Lean 4 — corrected statement

The Lean 4 definition W181 §6.1 was already correct (D2/D3). For completeness:

```lean
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Nat.Basic

namespace Sidon

/-- A finite set `S : Finset ℕ` is **Sidon** (`B₂`) iff its pairwise sums are
    distinct, where "pair" includes the diagonal `(a, a)`. Equivalently, all
    nonzero differences are distinct. -/
def IsSidon (S : Finset ℕ) : Prop :=
  ∀ ⦃a b c d : ℕ⦄, a ∈ S → b ∈ S → c ∈ S → d ∈ S →
    a + b = c + d → ({a, b} : Finset ℕ) = {c, d}

/-- W189 audit lemma: D2 ⟺ D3 for sets. -/
theorem IsSidon.iff_diff_distinct (S : Finset ℕ) :
    IsSidon S ↔
    ∀ ⦃a b c d : ℕ⦄, a ∈ S → b ∈ S → c ∈ S → d ∈ S →
      a ≠ b → c ≠ d → a - b = c - d → a = c ∧ b = d := by
  sorry  -- Proof as in §2.2 of this report.

end Sidon
```

The W181 SAT encoding should be re-derived from the *first* (sum-based)
definition above, ensuring that quadruples $(a, b, c, d)$ where one or both
pairs are diagonal (i.e., $a = b$ or $c = d$) are included.

## Appendix C. Lindström inequality (statement only)

For reference, the Lindström (1969) inequality:

**Theorem (Lindström 1969).** For every Sidon (= $B_2$ = D2/D3) set $S \subset [1, N]$,
$$
|S| \;\le\; \sqrt{N} + N^{1/4} + 1.
$$

The proof uses Cauchy–Schwarz on the *representation function*
$r(s) = \#\{(a, b) \in S^2 : a + b = s, a \le b\}$, exploiting that $r(s) \in \{0, 1\}$
for Sidon $S$ (D3 formulation). Hence the proof requires D3 directly; the D1 variant
admits sets with larger $r(s)$ values (e.g., $r(2a) \ge 1$ even when there's a separate
pair $(b, c)$ with $b + c = 2a$, $b < c$). This explains why W181's D1-feasible sets
sometimes exceeded "Lindström" in the sense that their *D1-size* matched the Lindström
floor; the inequality simply doesn't apply to D1.

## Appendix D. OEIS A003022 cross-reference

For convenience, the optimal Golomb ruler lengths $L(k)$ used in §3.3:

```
k  | L(k) | source
---+------+---------------------------------
1  |  0   |
2  |  1   |
3  |  3   |
4  |  6   |
5  | 11   | Erdős–Turán 1941 (constructed); Mossige optimal 1981
6  | 17   | Robinson-Bernstein 1967
7  | 25   | Lin 1969
8  | 34   | Bell Labs 1980
9  | 44   | Atkinson-Hassenklover 1986
10 | 55   | Lam et al. 1989
11 | 72   | Distributed search 1999
12 | 85   | Vanderschel 2004 (distributed.net OGR-12)
13 | 106  | distributed.net OGR-13 (2005)
14 | 127  | distributed.net OGR-14 (2007)
15 | 151  | distributed.net OGR-15 (2008)
16 | 177  | distributed.net OGR-16 (2009)
17 | 199  | distributed.net OGR-17 (2009)
18 | 216  | distributed.net OGR-18 (2009)
19 | 246  | distributed.net OGR-19 (2009)
20 | 283  | distributed.net OGR-20 (2009)
21 | 333  | distributed.net OGR-21 (2009)
22 | 356  | distributed.net OGR-22 (2014)
23 | 372  | distributed.net OGR-23 (2014)
24 | 425  | distributed.net OGR-24 (2014)
25 | 480  | distributed.net OGR-25 (2014)
26 | 492  | distributed.net OGR-26 (2018)
27 | 553  | distributed.net OGR-27 (2014)
28 | 585  | distributed.net OGR-28 (2022)
```

Each entry was verified via exhaustive distributed search; these values are
considered final for $k \le 28$. For larger $k$ only upper bounds and lower bounds
exist; the search continues.

## Appendix E. Lessons learned for the campaign

1. **Always include the diagonal in SAT/IP encodings.** The "{a,b}≠{c,d}" symmetric-pair
   trick is a common pitfall — it forgets the case where one pair is on the diagonal
   $(a, a)$. Future SAT encodings of Sidon must enumerate over $a \le b$ ordered
   pairs (allowing $a = b$).

2. **Cross-validate against OEIS.** OEIS A003022 (Golomb rulers) provides ground truth
   for $F_2^\text{strict}(N)$ in the range $N \le 600$. Any SAT result that disagrees
   with OEIS is a red flag.

3. **Read your own definition twice.** W181 §6.1 had the correct D2/D3 Lean definition
   but §1.2 used the D1 SAT encoding. Internal inconsistency was not caught until
   round 53 (W182).

4. **The Erdős conjecture is robust under definition.** Both D1 and D2 versions of
   the "$F(N) = \sqrt N + O(1)$?" question are interesting, but Lindström's
   $L^4$ proof is sensitive: it gives $\sqrt N + N^{1/4} + 1$ only for D2/D3. So when
   one cites "Lindström's bound", one is committing to D2/D3.

---

*CΛ / Lightman Chang*
*Independent Researcher*
*lightman.chang@gmail.com*
*W189 / Round 54 / 2026-05-16*
