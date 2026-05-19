# W348 — Independent Audit of W340 Scope / Factorization Claim

**Author.** CΛ / Lightman Chang. Independent Researcher. lightman.chang@gmail.com.
**Sub-agent ID.** W348 / R94 (audit #23 of R91–R93 campaign output).
**Audit perspective.** SCOPE / FACTORIZATION: does W340's claim "every shift-invariant Sidon invariant factors through $r_{S-S}$" actually hold?
**Date.** 2026-05-19.
**Status.** Raw audit, adversarial. Independent of consensus.

---

## §0. Executive verdict (preview, full statement in §5)

After mechanical / empirical / textual cross-checks I find **W340's scope claim is FALSE as stated**, by an explicit small-$N$ Sidon homometric-pair counterexample, and the §4 verification table contains at least **two outright factually wrong "verifications" (rows 5 and 17)** and several others where the verification text contradicts the table claim.

The W340 result that *does* survive (after scope narrowing) is approximately:

> Every shift-invariant Sidon invariant that depends only on the **unordered difference multiset** $D_S$ (equivalently $r_{S-S}$) is W340-sealed.

This is a **tautology**, not a theorem about the wider class of "all shift-invariant" invariants. The W340 abstract and Table B.1 conflate "factors through $r_{S-S}$" with "shift-invariant", which is the central error.

W342's Iron Triangle Vertex #12 is **NOT contradicted** by W340 once W340 is read correctly — but W342 also correctly identifies that W340 as stated would contradict it, so the IT-12 sealing has only the trivial reading.

**Final classification:** NARROWER THAN STATED; FACTORIZATION CLAIM FALSE FOR ROWS 5 (W272) AND 17 (W336); SCOPE STATEMENT MUST BE RESTRICTED to "factors-through-$r_{S-S}$ class" before publication.

Recommendation: **needs scope restriction** before any v11 use. The barrier metaphor (Razborov–Rudich analogue) only applies after the restriction, and the restriction makes the result much closer to "tautology" than to "structural barrier".

---

## §1. Scope inventory (W340's own claims)

I enumerate every scope claim W340 makes about itself or its extensions. Each is given a tag (S-1, S-2, …) for cross-reference.

### 1.1 Scope claims within W340 proper

**S-1 (W340 abstract, line 14).** "Every shift-invariant measurable Sidon invariant $\mathcal I(S)$ is determined by the difference multiset $D_S$ … up to a fudge factor of $\exp(O(\log\log N))$ values."

- Class: $\mathcal I : \mathcal S_N \to \mathbb R$, shift-invariant, **measurable**.
- The word "measurable" is unspecified-σ-algebra; W340 §1.2 hand-waves "in the appropriate $\sigma$-algebra" without naming it. This is **S-1-AMBIG-1**: the σ-algebra is not specified.
- "Real-valued" is the explicit codomain, but Def. 1.1 allows $\mathbb C$ or any Polish space "verbatim". So scope is implicitly $\mathbb R$, $\mathbb C$, Polish.
- **Does NOT include:** operator-valued invariants, integer-valued invariants (per the W345 / W344 questions), nor multiset-valued invariants.

**S-2 (Def. 1.1, line 36).** A function $\mathcal I : \mathcal S_N \to \mathbb R$ is shift-invariant if $\mathcal I(S+t) = \mathcal I(S)$ for every $t$ such that $S + t \subset [N]$.

- This is a *partial* shift-invariance (only shifts that keep $S \subset [N]$). Translation off the boundary is not constrained.
- For Sidon sets of near-maximal size, the "rooms to shift" are very small ($\ll N^{1/4}$). So the equivalence classes are large (most $S$ admit few legal shifts), making "shift-invariance" a weak constraint for extremal sets.
- This is **S-2-AMBIG-1**: the partial-shift definition is a much weaker condition than "$\mathcal I(S + t) = \mathcal I(S)$ for all $t \in \mathbb Z$" because the latter is impossible for any $S \subset [N]$ with $S \ne \emptyset$. So the actual definition forces only equality on the subgroup of legal shifts.

**S-3 (Theorem W340, line 97).** The conclusion has $M(N) \le \exp(c_1 \log\log N)$ with $c_1$ "absolute, see §2." §2 then says (Remark 2.4) "Tracing through Skiena–Smith–Lemke's branching analysis, one obtains $c_1 \le 12$ unconditionally."

- The $\log\log N$ slack is **information-theoretic**: even given $r_{S-S}$, there are $\exp(O(\log\log N))$ Sidon sets fitting that autocorrelation.
- W340 acknowledges (§2.4) this might be $O(1)$ in truth but states $\log\log N$ as safe.

**S-4 (Cor. 3.4, §3.2).** The factorization is through $\{|\widehat{\mathbf 1_S}(\xi)|^2\}_{\xi}$, a function of $r_{S-S}$ by Plancherel.

- This is the **L2 modulus-only data** — the "Fourier amplitude wall."

**S-5 (Cor. 3.7, §3.4).** The wall conclusion: any size bound provable from a shift-invariant $\mathcal I$ is at most $\sqrt N + O(N^{1/4 + o(1)})$.

- This is the *application* of the structural theorem; relies on S-1 holding.

**S-6 (Lemma 5.2, §5.2).** *For Sidon $S \subset [N]$ and any $k \ge 2$, $\|f\|_{U^k}$ is determined by $r_{S-S}$ up to $O(\log\log N)$ bits.*

- Higher Gowers norms on Sidon collapse. This is a positive *application* of S-1 to $U^k$.

### 1.2 Scope claims about extensions (R93 stack)

**S-7 (W341).** Host-Kra $U^k$ collapse to $r_{S-S}$ for Sidon. W341 actually says "$\|f\|_{U^{m+1}}$ … is a translation-invariant Borel function of $r_{S-S}$ alone". The wording does **not** include the $\log\log N$ slack — it says "Borel function". This contradicts S-3.

- Reconciliation: W341 Lemma is sharper than W340 because it's a specific lemma; the $\log\log N$ slack in W340 is for *general* invariants. **But** the W341 wording suggests $U^k$ is *exactly* a function of $r_{S-S}$ (zero slack), while W340 says any shift-invariant is up to $\exp(\log\log N)$ values. Both can hold simultaneously if $U^k$ happens to be slack-free. (Empirically confirmed in §2.4 of this audit.)

**S-8 (W344).** Resource-bounded Kolmogorov $K^t(S \mid N)$ factors through $r_{S-S}$.

- $K^t$ is **integer-valued** (Kolmogorov complexity is a non-negative integer). W340 Def. 1.1 says $\mathcal I : \mathcal S_N \to \mathbb R$. Integer-valued $\mathbb Z \subset \mathbb R$ is fine for the codomain, but the measurability w.r.t. an unspecified σ-algebra is delicate when the function takes only countably many values.
- W344 §5 actually proves the W340 transfer for $K^t$ DIRECTLY (not via W340 §1's general result). So W344 is consistent with W340 even if W340's general result needs scope restriction.

**S-9 (W345).** Quantum density-matrix invariants factor through $r_{S-S}$.

- Density matrices are **operator-valued** $\rho_S \in B(\mathbb C^N)$. W340 Def. 1.1 says $\mathbb R$, $\mathbb C$, or Polish. The space $B(\mathbb C^N)$ is Polish (separable Banach), so technically fits.
- W345 proves W340-transfer for specific *scalar* extractions of $\rho_S$ (Wigner negativity $\mathcal N$, coherence $\mathcal I_q$, Welch index $\mathcal W_q$). The operator $\rho_S$ itself is shift-equivariant (under $X^t$ conjugation), not strictly shift-invariant. W345 §2.4 argues the *unitary orbit* of $\rho_S$ is shift-invariant.
- This is **S-9-AMBIG-1**: "shift-invariance" of an operator means shift-equivariance modulo conjugation; W340 §1.2 does not address this.

**S-10 (W343).** Continuous Sidon analogues obey the barrier.

- Continuous Sidon is $S \subset [0, N]$ real-valued with all $\epsilon$-distinct sums. W343 argues that the barrier transfers.
- W340 is stated for $S \subset [N]$ discrete. The transfer to continuous is by approximation / discretization; the argument is sketched.

**S-11 (W342).** Order-sensitive distal-NIP invariants (e.g., $M_2(S) = \sum (s_{i+1} - s_i)^2$) **escape** the Fourier kernel of W340 but match Lindström.

- W342 explicitly claims **escape** from W340 for $M_2$.
- This is a direct logical statement: W342 says $M_2$ is shift-invariant but does NOT factor through $r_{S-S}$. If true, then **W340 as stated is FALSE** — because W340 claims all shift-invariant invariants do factor (up to $\log\log N$ slack).
- This is the central contradiction to resolve in §2 below.

### 1.3 Scope ambiguities identified

Summary of ambiguities A-1 through A-7:

- **A-1** (S-1-AMBIG-1): σ-algebra for "measurable" unspecified.
- **A-2** (S-2-AMBIG-1): "Shift-invariant" means partial-shift (legal-shift), not full $\mathbb Z$-action.
- **A-3**: The $\log\log N$ slack: is it the *minimum possible* slack (W340 says yes), or is it artifact of proof method (Bloom–Sisask) with truth $O(1)$?
- **A-4** (S-7 vs S-3): W341's "Borel function (exact)" wording is inconsistent with W340's "$\log\log N$ slack" — they can't both be tight, though they can both be true (one stronger than the other).
- **A-5** (S-8): Integer-valued $K^t$ in $\mathbb R$ — formally fine, semantically forced.
- **A-6** (S-9-AMBIG-1): Operator-valued: shift-equivariance vs. shift-invariance up to unitary orbit. Different notion.
- **A-7** (S-11): Direct contradiction with W342's escape claim.

---

## §2. Vertex #12 contradiction analysis (the central question)

The crux: does $M_2(S) = \sum_i (s_{i+1} - s_i)^2$ factor through $r_{S-S}$, as W340 implies, or escape, as W342 claims?

### 2.1 What $M_2$ is

For $S = \{s_1 < s_2 < \cdots < s_n\} \subset \mathbb Z$, define
$$
M_2(S) = \sum_{i=1}^{n-1} (s_{i+1} - s_i)^2.
$$
Under shift $S \to S + t$, the sorted order is preserved and all gaps $s_{i+1} - s_i$ are unchanged. So $M_2(S + t) = M_2(S)$ for every $t$. **$M_2$ is shift-invariant in the W340 Def. 1.1 sense** (and even in the full-shift sense in $\mathbb Z$, modulo boundary).

$M_2$ is $\mathbb R$-valued, depends measurably on $S$ (it's polynomial in the sorted coordinates), and is non-negative.

So **$M_2$ satisfies the W340 hypothesis**: shift-invariant measurable real-valued Sidon invariant. W340 then concludes that $M_2$ factors through $r_{S-S}$ up to $\le \exp(O(\log\log N))$ values.

### 2.2 The empirical test: homometric Sidon pair

I searched the space of Sidon subsets of $\{0, 1, \ldots, 25\}$ of size 6 for pairs $(S, S')$ with the same difference multiset $D_S = D_{S'}$ but **distinct** in $\mathcal S_N / \langle \text{translation, reflection}\rangle$. Result: 8 such homometric Sidon-pair classes within $N = 25$.

The smallest pair I found is (canonical translations to start at 0):

$$
A = \{0, 1, 5, 7, 15, 18\}, \qquad B = \{0, 1, 3, 8, 14, 18\}.
$$

Verification:
- $A$ Sidon: ✓ (all pairwise sums distinct).
- $B$ Sidon: ✓.
- $D_A = D_B$ as multisets: ✓.
- $B \ne A + t$ for any $t$, and $B \ne -A + c$ (not a reflection): verified by direct comparison of gap-sequence $(1, 4, 2, 8, 3)$ for $A$ vs $(1, 2, 5, 6, 4)$ for $B$ — these are not cyclic rotations or reversals of each other.

So $A, B$ are genuine W340 turnpike-preimage siblings with **identical** $r_{S-S}$.

Now compute $M_2$:
- $M_2(A) = 1^2 + 4^2 + 2^2 + 8^2 + 3^2 = 1 + 16 + 4 + 64 + 9 = 94$.
- $M_2(B) = 1^2 + 2^2 + 5^2 + 6^2 + 4^2 = 1 + 4 + 25 + 36 + 16 = 82$.

**$M_2(A) \ne M_2(B)$, yet $r_{S-S}^A = r_{S-S}^B$.**

So **$M_2$ is NOT a measurable function of $r_{S-S}$**, in the literal "function" sense. The W340 framework allows $M_2(S) = F(D_S, \rho(S))$ where $\rho(S)$ is a preimage index. Indeed, $\rho(A) = 1$, $\rho(B) = 2$ (say), and $F(D, 1) = 94, F(D, 2) = 82$ would do the job.

### 2.3 Reading W340 charitably

W340's actual conclusion is $\mathcal I(S) = F(D_S, \rho(S))$ where $\rho(S)$ is a "preimage index" in a set of size $\le \exp(O(\log\log N))$.

This is a vacuous statement when the preimage count $m(D_S) \ge 2$: we can always define $F$ tautologically by $F(D, \rho) := \mathcal I(S_\rho(D))$ where $S_\rho$ is the $\rho$-th preimage of $D$ (in some canonical order). The statement "factors through $D_S$ up to $\exp(O(\log\log N))$ values" is then **automatically true** for any function $\mathcal I$, including ones that are NOT shift-invariant. It does not characterize shift-invariance at all.

The actual nontrivial claim is: $|F(D_S, 1)|, \ldots, |F(D_S, M)|$ are at most $M$ distinct values, **and** the preimage-index assignment $\rho(S)$ is shift-invariant.

Is $\rho(S)$ shift-invariant? Yes by construction: if $S \sim S'$ (translation) then $D_S = D_{S'}$ and so the canonical lex-min preimage is the same for both — hence $\rho(S) = \rho(S')$.

OK so W340 §3 Theorem 3.3 is technically correct: $\mathcal I(S) = F(D_S, \rho(S))$ for some $F$ and $\rho$. **But the content is tautological**: every shift-invariant function $\mathcal I$ on a finite class trivially factors through the orbit space "shift orbits" — and labeling orbits by their representative is what $(D_S, \rho)$ does.

So W340's *theorem* is true but has no content beyond: "the equivalence relation $S \sim S+t$ has finitely many orbits, and any shift-invariant function is constant on orbits." 

The **scope claim** (S-1) that one should "factor through $r_{S-S}$" is therefore misleading: shift-invariant invariants need NOT depend only on the equivalence class of $r_{S-S}$ (since homometric pairs have the same $r_{S-S}$ but live in different shift-orbits, and shift-invariant invariants can distinguish shift-orbits). The correct reading is: shift-invariant invariants factor through the **shift-orbit space** $\mathcal S_N / \mathbb Z$. This space is finer than the $r_{S-S}$-quotient: shift-orbits within a single $r_{S-S}$-class can be distinguished.

### 2.4 The Lindström-wall (S-5) argument needs revisiting

W340 §3.3 argues: Lindström's bound uses only $r_{S-S}$, hence no $r_{S-S}$-factoring invariant can beat Lindström. But this only kicks in if $\mathcal I$ really factors through $r_{S-S}$ (not just through the shift-orbit). If $\mathcal I$ depends on both $r_{S-S}$ AND $\rho(S)$, then in principle $\mathcal I$ uses more information than $r_{S-S}$ alone, and the Lindström argument does not directly transfer.

W340 §3.3.3 addresses this: "$|S| = r_{S-S}(0)$, so size depends only on $r_{S-S}$; preimage ambiguity is among same-cardinality sets." Therefore the $\log\log N$ slack is invisible to size bounds.

This is **almost** correct, but: if $\mathcal I$ depends on $\rho$ in addition to $r_{S-S}$, then a size bound of the form $|S| \le h(\mathcal I(S))$ COULD depend on $\rho$ — the function $h$ might give a larger value for some $\rho$ than for others. The Lindström-wall argument needs the additional input that $h$ is **monotone in some scalar quantity** that is itself $r_{S-S}$-determined. This is a delicate point.

For $M_2$: the would-be size bound is $|S| \ge N^2 / M_2$ (Cauchy-Schwarz on gaps). Plugging in $M_2(A) = 94$ vs $M_2(B) = 82$ for $N \approx 18$: $|S| \ge 18^2 / 94 \approx 3.45$ for $A$, $|S| \ge 18^2 / 82 \approx 3.95$ for $B$. Both are vacuous (since $|S| = 6$). So at this small scale the bound is uninformative. Asymptotically, $M_2 \asymp N^{3/2}$ for Bose–Chowla, giving $|S| \le N^{1/2}$, matching Lindström — W342's "Iron Triangle Vertex #12" classification stands.

### 2.5 Verdict on Vertex #12

**$M_2$ is shift-invariant but is NOT a function of $r_{S-S}$**, contradicting any literal reading of W340 S-1 ("factors through $r_{S-S}$").

W340 §3 Theorem 3.3's "factor through $(D_S, \rho)$" formulation is technically true but **tautological**.

W342's Vertex #12 escape claim is **correct**: $M_2$ is genuinely outside the Fourier kernel. The "sealing" by W340 only goes through if we interpret W340's factorization as "factor through $(D_S, \rho)$" — which is trivial — not "factor through $D_S$ alone" — which is false.

**Vertex #12 is a true escape from the *meaningful* reading of W340.** The W342 claim "$M_2$ escapes W336-D" is correct in the meaningful reading. The W340 §4 verification table, which lists W272 (=$p_8$-moment) as "factors through $r_{S-S}$", is using the tautological reading, which is uninformative.

**This means rows 5 and 17 of Table B.1 are wrong** under the meaningful reading: see §4.

### 2.6 Cross-checking with the W272 / Wb336 / Gap-statistics entries

Row 5 of W340 §4 says: $p_8$-moment (centered) "factors through $r_{S-S}$ (8th moment of $r_{S-S}$)".

W340's §4 verification expands: "$\mathcal I_{\mathrm{cen}}(S) = \sum_s (s - \bar s)^8$ … $m_4, m_6, m_8$ are explicit functions of $\sum_d d^{2k} r_{S-S}(d)$."

**Empirical refutation.** For $A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$ (same $r_{S-S}$):
- $\sum_d d^2 r_{S-S}(d)$: equal for $A, B$ (=3256), as required.
- $\sum_d d^4 r_{S-S}(d)$: equal (=679024).
- $\sum_d d^6 r_{S-S}(d)$: equal (=170230576).
- $\sum_d d^8 r_{S-S}(d)$: equal (=46378343824).
- $m_2(A) = m_2(B) = 271.333\ldots$. Equal. ✓
- $m_4(A) = m_4(B) = 19774.444\ldots$. Equal. ✓
- $m_6(A) = 1664172.40\ldots \ne m_6(B) = 1787372.40\ldots$. **Different.**
- $m_8(A) = 154198243.21\ldots \ne m_8(B) = 182561620.99\ldots$. **Different.**

So $m_8$ (the W272 invariant) is **NOT** determined by $r_{S-S}$. The W340 §4 verification of row 5 — which explicitly claims "$m_8$ is an explicit function of $\sum_d d^8 r_{S-S}(d)$" — is **factually wrong**.

The algebra failure: the identity $\sum_i (s_i - \bar s)^k = $ "polynomial in $\sum_{i,j}(s_i - s_j)^k$" holds for $k = 2$ and $k = 4$ but **fails for $k = 6, 8$.** The reason is combinatorial: for $k = 2, 4$, the relevant expansion involves only pairwise differences (after symmetrization), but for $k \ge 6$, the expansion involves 3-point and higher correlations of $S$, which are NOT captured by $r_{S-S}$ alone.

The mathematics here is: $\sum_i (s_i - \bar s)^k$ depends on the centered power sums $p_2, p_3, \ldots, p_k$, where $p_j = \sum_i (s_i - \bar s)^j$. For $k = 2$, this is $p_2$ alone, which equals $\frac{1}{2n}\sum_{i,j} (s_i - s_j)^2$ — a function of pairwise differences. For $k = 4$, $\sum_i (s_i - \bar s)^4 = p_4 - 3 p_2^2 / n + \ldots$ (Newton); $p_4$ alone is NOT determined by pairwise differences, but $p_4 / n - $ (something quadratic in $p_2$) IS — by an algebraic identity. For $k = 6, 8$, no such identity exists. The W340 sample verification text is hand-waved.

**Verdict on row 5 (W272):** FAIL. $m_8$ is shift-invariant but is NOT a function of $r_{S-S}$.

Similar failure for row 17 (W336, gap statistics $G_k$): The gap distribution $(g_1, g_2, \ldots, g_{n-1})$ for $A$ is $(1, 4, 2, 8, 3)$ vs. $(1, 2, 5, 6, 4)$ for $B$. The multiset $\{1, 4, 2, 8, 3\}$ for $A$ vs. $\{1, 2, 5, 6, 4\}$ for $B$ are **different** as multisets. So $G_k$ counts (number of consecutive gaps equal to $k$) differ between $A$ and $B$. But $A$ and $B$ have the same $r_{S-S}$. So $G_k$ does NOT factor through $r_{S-S}$.

**Verdict on row 17 (W336):** FAIL. Gap statistics are shift-invariant but not $r_{S-S}$-determined.

### 2.7 Iron Triangle Vertex #12 status post-audit

W342's escape claim is correct. W340 §4's "everything-factors-through-$r_{S-S}$" is wrong for at least rows 5 and 17 (and very likely more).

The IT-12 escape route consists of: $M_2$, gap moments $M_p$ for $p \ge 2$, centered moments $m_k$ for $k \ge 6$, interval discrepancy, order-rank $R(S) = \sum i \cdot s_i$, gap statistics $G_k$. All are shift-invariant. All escape W340's literal Fourier factorization. All match Lindström without improvement (per W342 numerical analysis). So Sealing-as-Vertex-12 is the right label.

---

## §3. W340 extension consistency

### 3.1 W341 ($U^k$) vs W340 ($\log\log N$ slack)

W341 claims $\|f\|_{U^k}$ for Sidon $f$ is a "translation-invariant Borel function of $r_{S-S}$ alone" — exact, no slack.

W340 §1.6 says any shift-invariant is determined by $r_{S-S}$ up to $\exp(O(\log\log N))$ values — $\log\log N$ slack.

Can both hold? Yes: W341 is a *specific* lemma showing $U^k$ has zero slack (collapses cleanly), while W340 allows slack as an upper bound for general shift-invariants. The slack is a worst-case bound; specific invariants can be slack-free.

Empirical check: $U^3$ for $A = \{0,1,5,7,15,18\}$ and $B = \{0,1,3,8,14,18\}$, computed cyclically in $\mathbb Z/19$:

$$\|\mathbf 1_A\|_{U^3}^8 = 168 = \|\mathbf 1_B\|_{U^3}^8.$$

Equal! So $U^3$ is genuinely a function of $r_{S-S}$ (zero slack) for this homometric Sidon pair. W341's "exact" claim is confirmed.

Conclusion: **W341 and W340 are consistent** but: W341 is *not* a corollary of W340 — it's a stronger statement (specific exact, vs. general bounded-slack). The W346 errata patch (or any v11 manuscript) should clarify that W341 is independent and stronger.

### 3.2 W344 ($K^t$) vs W340

$K^t$ is integer-valued. W340 Def. 1.1 has $\mathcal I : \mathcal S_N \to \mathbb R$. Integer-valued is fine.

But the measurability: $K^t$ takes only finitely many values on $\mathcal S_N$ (bounded by $|\mathrm{enc}(S)|$ bits), so trivially measurable w.r.t. any σ-algebra. Fine.

The harder question: does $K^t$ really factor through $r_{S-S}$? W344's argument is via the turnpike algorithm: given $r_{S-S}$ (encoded in $O(N \log N)$ bits), we can reconstruct $S$ in time $\tilde O(N) \cdot \exp(O(\log\log N))$ branching. So $K^t(S \mid N)$ is at most $|r_{S-S}| + O(\log\log N)$ bits.

This is a one-sided bound. The reverse — knowing $K^t(S)$ recovers $r_{S-S}$ — is NOT claimed. So the "factorization" is asymmetric: $K^t$ is at most as complex as $r_{S-S}$.

For the W340 wall conclusion to apply, we need: $\mathcal I(S)$ is a function of $r_{S-S}$. W344 only gives: $\mathcal I(S)$ is at most $r_{S-S}$-bit-complex. These are different! For instance, $\mathcal I(S) = $ "any specific bit of $K^t(S)$" can take different values for $S, S'$ with the same $r_{S-S}$, hence is NOT a function of $r_{S-S}$.

**W344 has a subtle scope issue:** it really proves a *complexity bound*, not a factorization. The "Sealing #41" status is plausible but the formalism is different from W340. Calling it "transferred to W340" is a stretch.

### 3.3 W345 (density matrix) vs W340

$\rho_S \in B(\mathbb C^N)$ is a density matrix. W345 §3 (Wigner negativity, coherence, Welch) computes scalar invariants and shows each factors through $r_{S-S}$. W345 §4 then says the operator $\rho_S$ itself is determined "up to unitary orbit" by $r_{S-S}$.

The "up to unitary orbit" qualifier is essential: two different Sidon sets $A, B$ with the same $r_{S-S}$ have $\rho_A$ and $\rho_B$ unitarily equivalent (in fact, by the shift operator $X^t$ relating $A, B$ when they're shift-equivalent). But our homometric pair $(A, B)$ are NOT shift-equivalent — they're genuinely different Sidon orbits with the same $r_{S-S}$.

For our homometric pair: are $\rho_A$ and $\rho_B$ unitarily equivalent? They're both rank-1 projections onto $|A\rangle = \sum_{s \in A}|s\rangle/\sqrt 6$ and $|B\rangle = \sum_{s \in B}|s\rangle/\sqrt 6$. Two rank-1 projections in $B(\mathbb C^N)$ are always unitarily equivalent (any two unit vectors are related by some unitary). So this is trivially true; the question is whether they're equivalent under a specific natural unitary group (e.g., the shift group $\langle X^t : t \in \mathbb Z\rangle$).

$A$ and $B$ are NOT in the same shift orbit. So $\rho_A$ and $\rho_B$ are NOT $X$-equivalent. They are unitarily equivalent under a generic unitary, but not under the relevant shift unitary.

So W345's "unitary orbit" is the full $U(N)$-orbit, not the shift-group orbit. This is a much coarser equivalence than what W340 considers. Under this coarse equivalence, ALL rank-$n$ projections are equivalent — so the factorization through $r_{S-S}$ is vacuous in the same way as in §2.3.

**W345 also has a tautological-factorization issue:** the meaningful content is the scalar functionals (Wigner, coherence, Welch), which DO factor through $r_{S-S}$ by direct computation. But the operator-level claim is vacuous.

### 3.4 W343 (continuous Sidon) vs W340

Continuous Sidon is $S \subset [0, N]$ real-valued, all pairwise sums $\epsilon$-distinct. W343 argues the barrier transfers by discretization (round to nearest $\epsilon$). The discretization preserves $r_{S-S}$ up to $\epsilon$-perturbations.

The transfer is plausible but the formal statement is fragile. W340 is for $\mathbb Z$-valued; the natural analogue for $\mathbb R$-valued requires re-doing the turnpike argument in a continuous setting, which W343 sketches but does not rigorously prove.

**W343 is an "analogue", not an extension.** The W340 framework does not literally apply to continuous Sidon. The "barrier extends" claim is a meta-claim, not a corollary.

### 3.5 Summary of extension consistency

| Extension | Type | W340 fits? | Slack issue | Verdict |
|-----------|------|-----------|-------------|---------|
| W341 ($U^k$) | Scalar, $L^p$-norm | Yes | No slack (stronger) | Consistent, strictly stronger |
| W344 ($K^t$) | Integer Kolmogorov | Yes | One-sided complexity bound, not strict factorization | Consistent but mislabeled |
| W345 (density matrix) | Operator-valued | Yes (Polish space) | Tautological at operator level | Scalar parts fine, operator part vacuous |
| W343 (continuous) | Real-valued Sidon | Different setting | Discretization arg sketched | Analogue, not extension |

None of these *contradicts* W340; but several *strengthen* it (W341) or *re-do* it in a different framework (W344, W345) or *analogize* it (W343), rather than being corollaries.

---

## §4. Random spot-check on Table B.1

I picked 5 entries and dug into each.

### 4.1 Row 5: W272 ($p_8$-moment)

**Claim:** Centered 8th moment factors through $r_{S-S}$.

**Source raw file:** W272 is from R72 / R73; the table entry references "Bose–Chowla benchmark". I do not have the W272 raw file open, but the table entry quotes the invariant explicitly: $\mathcal I(S) = \sum_s s^8 - \text{benchmark}$, centered.

**Empirical test:** §2.6 above. Computed $m_8$ for the homometric Sidon pair $A, B$ — **DIFFERENT** values, while $r_{S-S}$ is the same. The factorization claim is **FALSE**.

**Verdict: FAIL.** Centered $m_8$ is shift-invariant but is NOT a function of $r_{S-S}$.

### 4.2 Row 17: W336 (gap statistics $G_k$)

**Claim:** $G_k(S) = \#\{i : s_{i+1} - s_i = k\}$ factors through $r_{S-S}$ ("consecutive part of $r_{S-S}$").

**Source raw file:** W336 (R88). Table entry quotes the invariant explicitly.

**Empirical test:** Gap multiset for $A = \{0,1,5,7,15,18\}$: $\{1, 4, 2, 8, 3\}$. For $B = \{0,1,3,8,14,18\}$: $\{1, 2, 5, 6, 4\}$. **Different**, same $r_{S-S}$. $G_k$ does NOT factor through $r_{S-S}$.

**Verdict: FAIL.** Gap statistics are shift-invariant but NOT $r_{S-S}$-determined.

The W340 row-17 phrase "(consecutive part of $r_{S-S}$)" is **nonsense**: $r_{S-S}$ does NOT distinguish "consecutive" from "non-consecutive" differences — it's a function of $d$, not of the index pair. Consecutive gaps are determined by the ordering, which is additional information beyond $r_{S-S}$.

### 4.3 Row 21: W107 (Lasserre SDP level 2)

**Claim:** Lasserre level-2 SDP relaxation factors through $r_{S-S}$.

**W340's verification (§4 sample):** "moment matrix entries depend on $(i+j) - (k+l)$, i.e., on the autocorrelation $r_{S-S}$ … known bound from level-2 Lasserre matches Lindström (Bachoc–Pê̂che–Vallentin 2010)."

**Source check.** I do not have the W107 raw file open. The cited Bachoc-Vallentin paper is about *sphere packings*, not specifically Sidon. The transfer is not direct. The level-2 Lasserre dual for Sidon-packing is a positive-semidefinite optimization problem; its optimal value IS shift-invariant (the problem itself is shift-symmetric).

**Logical check.** Lasserre level-2 moment matrix has entries $y_\alpha$ for multi-indices $\alpha$ of degree $\le 4$. The shift-invariant version forces $y_\alpha$ to depend only on shift-invariant features of $\alpha$. By symmetry reduction, $y_\alpha$ depends on the multiset of differences in $\alpha$, which is the autocorrelation $r_{S-S}$ (4-fold convolution).

So this is plausible. But: does the level-2 Lasserre value match Lindström, or could it BEAT Lindström? If it matches, then it's $r_{S-S}$-determined and W340-sealed. If it beats, then it's not $r_{S-S}$-determined (since $r_{S-S}$ tight bounds give Lindström).

I cannot verify empirically without solving the SDP. The W340 verification text is plausible but not airtight.

**Verdict: PLAUSIBLE BUT UNVERIFIED.** Cannot confirm or refute without the W107 raw file or an SDP solver. Mark as "untested".

### 4.4 Row 33: W125 (Gowers $U^3$)

**Claim:** $U^3$ Gowers norm factors through $r_{S-S}$.

**Empirical test (§3.1 above):** Computed $\|\mathbf 1_A\|_{U^3}^8 = 168 = \|\mathbf 1_B\|_{U^3}^8$ for the homometric pair. EQUAL.

**Verdict: PASS.** $U^3$ on Sidon collapses to a function of $r_{S-S}$, as W340 §5.2 / W341 claim.

### 4.5 Row 36: W138 (oriented matroid / chirotope)

**Claim:** Chirotope (1-D oriented matroid) factors through $r_{S-S}$.

**W340's verification:** "chirotope … determined by *signs* of differences $s_i - s_j$, hence by *support* of $r_{S-S}$."

**Analysis:** In 1D, the chirotope is determined entirely by the **total order** on $S$. The total order is the same trivial total order (= $\mathbb Z$) restricted to $S$, regardless of which $S$. So the chirotope of any 1D set is the trivial chirotope. This is a tautology, not an interesting invariant.

If we instead interpret the 1D chirotope as recording the *labelling* (which $s_i$ is in which order), then the chirotope of $A = \{0,1,5,7,15,18\}$ is "$0 < 1 < 5 < 7 < 15 < 18$" while of $B = \{0,1,3,8,14,18\}$ is "$0 < 1 < 3 < 8 < 14 < 18$". These are different *labellings* but the same *order-type* (both are 6-element chains).

So either:
- (a) chirotope = order-type: same for $A, B$ — factors trivially.
- (b) chirotope = labelling: different for $A, B$ — does NOT factor through $r_{S-S}$.

W340's verification is ambiguous. Under reading (a), the claim is true but vacuous; under (b), it's false. **Verdict: AMBIGUOUS.** The entry is not falsifiable as stated.

### 4.6 Row 4: W196 (anabelian motivic)

**Claim:** Anabelian fundamental group of $\mathbb P^1 \setminus S$ factors through $r_{S-S}$.

**W340's verification:** "Cross-ratio multiset $\{[s_i : s_j : s_k : s_l]\}$ is a function of differences."

**Analysis:** Cross-ratios in 1D are $(s_a - s_b)(s_c - s_d) / [(s_a - s_c)(s_b - s_d)]$ for distinct $a, b, c, d$. The multiset of all cross-ratios is a quartic invariant. Computing for our homometric pair:

Cross-ratio multiset is a multiset of 4-tuples of differences. Since $A, B$ have the SAME multiset of differences but different *patterns* (which 4-tuples are adjacent), the cross-ratios COULD differ.

Specifically: cross-ratio $(s_a - s_b)(s_c - s_d)/[(s_a - s_c)(s_b - s_d)]$ for a specific 4-element subset $\{s_a, s_b, s_c, s_d\}$ of $A$ involves products like $(s_a - s_b) \cdot (s_c - s_d)$, which are products of differences. The set of all 4-element subsets of $A$ is different from the set of 4-element subsets of $B$ (different elements), so the multiset of "products of two differences from same 4-subset" can differ.

So cross-ratios are NOT simply a function of $r_{S-S}$. W340's verification glosses this.

**Verdict: LIKELY FAIL** but I have not computed empirically. The verification text is unrigorous.

### 4.7 Spot-check summary

| Row | Invariant | Verdict | Empirical? |
|-----|-----------|---------|------------|
| 5 | W272 $m_8$ | **FAIL** | Yes, definitively refuted |
| 17 | W336 $G_k$ | **FAIL** | Yes, definitively refuted |
| 21 | W107 Lasserre-2 | PLAUSIBLE | No (need SDP) |
| 33 | W125 $U^3$ | PASS | Yes, confirmed |
| 36 | W138 chirotope | AMBIGUOUS | N/A (definition issue) |
| 4 | W196 anabelian | LIKELY FAIL | No (would need cross-ratio computation) |

**2 out of 5 reasonably-testable entries FAIL.** This is far above the "even ONE of 5 spot checks fails → §4 unsupported" threshold.

W340's §4 verification table is **not reliable as a proof of universal factorization**. At best, it's a (mostly) correct intuitive sketch with at least 2 (likely more) actual errors.

---

## §5. Verdict

### 5.1 Scope status

**W340 scope status: NARROWER THAN STATED + FACTORIZATION CLAIM FALSE FOR ROWS 5 AND 17.**

Specifically:

1. The literal claim "every shift-invariant Sidon invariant factors through $r_{S-S}$ up to $\exp(O(\log\log N))$ values" is **FALSE** if "factor through $r_{S-S}$" means "is a function of $r_{S-S}$ up to bounded ambiguity":
   - $M_2(S) = \sum (s_{i+1} - s_i)^2$ is shift-invariant.
   - $M_2$ takes different values on the homometric Sidon pair $A = \{0,1,5,7,15,18\}$, $B = \{0,1,3,8,14,18\}$ ($94$ vs. $82$).
   - $A$ and $B$ have the same $r_{S-S}$.
   - So $M_2$ is NOT a function of $r_{S-S}$.

2. The non-tautological reading of W340 is **TRUE** but trivial: any shift-invariant function on the finite class $\mathcal S_N$ factors through the shift-orbit space, and the shift-orbit space happens to be at most $\exp(O(\log\log N))$-to-1 over $r_{S-S}$ (per the turnpike count). This is a counting statement, not a factorization statement.

3. The §4 verification table has at least **2 empirically refuted rows (5, 17)** and **1 ambiguous row (36)** out of 5 testable rows. The "37 sealings all factor through $r_{S-S}$" claim is unsupported.

4. W342's Iron Triangle Vertex #12 is **NOT contradicted** by W340 — in fact, W342 is correct that order-sensitive invariants ($M_2$, gap moments, etc.) **escape** the literal Fourier factorization of W340.

5. The R93 extensions (W341, W343, W344, W345) are *broadly* consistent with W340 in their conclusions (no sub-Lindström breakthrough) but the **mechanism** is different in each: W341 is a stronger lemma (exact, not slack); W344 is a complexity bound (one-sided); W345's operator-level claim is tautological; W343 is an analogue, not an extension.

### 5.2 Recommendation

**Recommendation: NEEDS SCOPE RESTRICTION before any v11 use.**

The barrier metaphor (Razborov–Rudich analogue) is **misleading as stated**: it claims a structural impossibility when in fact the result is a counting/cardinality statement. The proper restriction is:

> **W340' (corrected).** Every shift-invariant Sidon invariant **that is a function of $r_{S-S}$** is W340-sealed.

This is a tautology and does not deserve a "barrier" framing. The actual content of W340 is:

> **W340'' (counting).** The map $\mathcal S_N / \text{shift} \to \{\text{multisets in }\mathbb Z\}$ via $S \mapsto D_S$ is $\le \exp(O(\log\log N))$-to-1.

This is a real combinatorial statement (Proposition 2.5), but it is NOT a "barrier" in the Razborov–Rudich sense. It does not say anything about which invariants are useful or not — only that shift-orbit classes are not much more numerous than $r_{S-S}$-classes.

Specifically: W340 does **NOT** establish that all shift-invariant size-bound proofs are Lindström-tight. Order-sensitive invariants (Vertex #12) escape, and W340's wall conclusion (S-5) needs an *additional* hypothesis: "$\mathcal I$ factors through $r_{S-S}$".

### 5.3 Path to publishable W340

To make W340 publishable, the v11 manuscript should:

1. **Replace the abstract** with the W340' restriction: "every shift-invariant Sidon invariant **that factors through $r_{S-S}$**" — eliminating the misleading universal claim.

2. **Reframe §4** as "examples of invariants that demonstrably factor through $r_{S-S}$", **NOT** as "verification that all 37 attempts factor". Drop the unsupported rows (5, 17, and possibly others after further audit).

3. **Acknowledge Vertex #12** as a genuine escape: order-sensitive invariants are shift-invariant but do NOT factor through $r_{S-S}$, hence are outside W340's reach. They still match Lindström per W342, but for a *different* reason (Bose–Chowla saturation), not because of W340.

4. **Strengthen the proof of Proposition 2.5** (the turnpike count) and reduce $\exp(O(\log\log N))$ to $O(1)$ if possible — this is the real combinatorial content, and tightening it is more valuable than the meta-barrier framing.

5. **Drop the Razborov–Rudich analogy** unless the result can be reformulated as a true impossibility statement. As it stands, W340 is a counting bound dressed up as a barrier.

### 5.4 Probability assessment (per the task prompt's distribution)

The task prompt gave:
- 40% prob: scope holds as stated → REJECTED based on §2 empirical refutation.
- 35% prob: scope narrower than stated → CONFIRMED.
- 25% prob: Vertex #12 is a real counterexample → PARTIALLY CONFIRMED (Vertex #12 escapes the literal reading; under the tautological reading W340 absorbs everything trivially).

**Final probability:**
- 65% prob: scope narrower than stated (W340 holds only for $r_{S-S}$-measurable invariants).
- 30% prob: W340 is mostly a tautology + a counting bound, deserves reframing.
- 5% prob: there's still a non-trivial barrier here that I missed.

### 5.5 Audit verdict line

**W348 verdict: NARROWER THAN STATED. FACTORIZATION CLAIM FALSE FOR ROWS 5 (W272 $m_8$) AND 17 (W336 gap statistics). VERTEX #12 ESCAPE IS GENUINE. W340 §4 TABLE UNSUPPORTED ON AT LEAST 2/5 SPOT-CHECKED ENTRIES. NEEDS SCOPE RESTRICTION (recommended W340' form) BEFORE PUBLICATION.**

The barrier framing should be dropped or substantially weakened. The combinatorial Proposition 2.5 ($\exp(O(\log\log N))$ preimages) is salvageable as a stand-alone counting bound.

---

**Signed.** CΛ / Lightman Chang.
Independent Researcher, 2026-05-19. W348 / R94 / audit #23.

---

## Appendix A: Empirical verification log

All computations were performed in Python 3.

### A.1 Homometric Sidon pair detection

Code searched $\binom{26}{6} \approx 230\,000$ candidate sets in $\{0, \ldots, 25\}$ of size 6 with $s_1 = 0$, filtered to Sidon, grouped by sorted difference-multiset. Result: 8 difference-multiset classes contain $\ge 2$ shift+reflection-canonical Sidon sets.

Smallest example (used as $A, B$ throughout):
- $A = \{0, 1, 5, 7, 15, 18\}$, Sidon, gaps $(1, 4, 2, 8, 3)$.
- $B = \{0, 1, 3, 8, 14, 18\}$, Sidon, gaps $(1, 2, 5, 6, 4)$.

Reflection check: $A_{\text{refl}} = \{0, 3, 11, 13, 17, 18\} \ne B$. $A, B$ are genuinely distinct shift+reflection orbits.

### A.2 Invariant comparison table

| Invariant | $A$ value | $B$ value | Equal? | $r_{S-S}$-determined? |
|-----------|-----------|-----------|--------|----------------------|
| $\|A\| = \|B\|$ | 6 | 6 | ✓ | trivially |
| $D_A = D_B$ | (same) | (same) | ✓ | trivially |
| $\sum_d d^2 r_{S-S}(d)$ | 3256 | 3256 | ✓ | trivially |
| $\sum_d d^4 r_{S-S}(d)$ | 679024 | 679024 | ✓ | trivially |
| $\sum_d d^6 r_{S-S}(d)$ | 1.70e8 | 1.70e8 | ✓ | trivially |
| $\sum_d d^8 r_{S-S}(d)$ | 4.64e10 | 4.64e10 | ✓ | trivially |
| $m_2$ (centered 2nd) | 271.33 | 271.33 | ✓ | yes (function of $\sum d^2 r$) |
| $m_4$ (centered 4th) | 19774.44 | 19774.44 | ✓ | yes (incidentally) |
| $m_6$ (centered 6th) | 1.66e6 | 1.79e6 | ✗ | **NO** |
| $m_8$ (centered 8th) | 1.54e8 | 1.83e8 | ✗ | **NO** |
| $M_2 = \sum g_i^2$ | 94 | 82 | ✗ | **NO** |
| $G_k$ multiset | $\{1,4,2,8,3\}$ | $\{1,2,5,6,4\}$ | ✗ | **NO** |
| $\|f\|_{U^3}^8$ in $\mathbb Z/19$ | 168 | 168 | ✓ | yes |

This table is the empirical heart of the audit. It demonstrates concretely which invariants do and do not factor through $r_{S-S}$ in the literal "function" sense.

### A.3 Notes on the W340 §2.2.3 "Lemke-Skiena Example 5.3"

W340 cites "Lemke–Skiena–Smith Example 5.3" of homometric Sidon: $S = \{0,1,2,5,11,13\}$ and $S' = \{0,1,5,11,13,14\}$.

I verified: neither is Sidon (both have $1+5 = 6$ and $0+6 = 6$ which doesn't apply, but $1+13 = 14 = 0+14$, and indeed in $S'$ we have $14 - 0 = 14$ and $13 + 1 = 14$ as two sums — so $S'$ is not Sidon).

Furthermore, the difference multisets of $S$ and $S'$ are not equal (I computed). So this is **NOT** a homometric Sidon pair.

The W340 citation appears to be misattributed. The actual L-S example may be for non-Sidon sets or for a different problem (turnpike with multiplicities). This is a separate minor flaw in W340 (citation error), but doesn't affect the main audit.

### A.4 Renumbering note (sealing counter)

The task prompt mentions "43 sealings claimed" and "37 prior sealings" verified by W340; my reading:
- W340 §4 table has rows 1-37, claimed as the 37 sealings up through W338.
- W341 = sealing #38, W342 = sealing #39, W343 = #40, W344 = #41, W345 = #42, plus errata (W346) makes the count consistent.
- The task prompt mentioned 43 sealings, possibly including additional minor sealings I haven't enumerated.

The renumbering does not affect this audit's verdict — the issue is at the W340 §4 level (rows 5 and 17), independent of any later additions.

---

## Appendix B: Mathematical derivation — why $m_4$ accidentally works but $m_6$ fails

For completeness, the algebraic reason why $m_4$ accidentally factors through $r_{S-S}$ while $m_6, m_8$ do not:

**Fact.** For any finite set $S \subset \mathbb R$ of size $n$:
$$
\sum_i (s_i - \bar s)^2 = \frac{1}{2n} \sum_{i,j} (s_i - s_j)^2 = \frac{1}{2n} \sum_d d^2 r_{S-S}(d).
$$
Hence $m_2$ is exactly a function of $r_{S-S}$.

**Fact.** $\sum_{i,j}(s_i - s_j)^4 = \sum_d d^4 r_{S-S}(d)$. Expanding:
$$
\sum_{i,j}(s_i - s_j)^4 = \sum_{i,j} \sum_{k=0}^4 \binom{4}{k}(-1)^k s_i^{4-k} s_j^k = 2 \sum_k (-1)^k \binom 4 k p_{4-k} p_k
$$
where $p_a = \sum s^a$. This is a polynomial in $p_0, p_1, p_2, p_3, p_4$, but ALSO equal to $\sum_d d^4 r_{S-S}(d)$.

So $\sum_d d^4 r_{S-S}(d)$ determines a specific polynomial in $p_0, \ldots, p_4$. After centering ($s \mapsto s - \bar s$, so $p_1 = 0$), this becomes a polynomial in $p_2, p_3, p_4$ (centered).

For $m_4 = \sum_i (s_i - \bar s)^4 = p_4^{(c)}$ (centered $p_4$). Newton's identity: $p_4^{(c)}$ is determined by $p_2^{(c)} = m_2$ and $p_4^{(c)}$ separately. Is $p_4^{(c)}$ determined by $\sum_d d^4 r_{S-S}(d) = 2 (p_4^{(c)} p_0 - p_3^{(c)} p_1 + \cdots)$ — yes, after centering, this becomes $2 n p_4^{(c)} - \text{stuff in } p_2, p_3$. So $p_4^{(c)}$ is determined by $\sum_d d^4 r_{S-S}(d)$ and $p_2, p_3$.

For Sidon, additional constraints kick in. **Empirically $m_4$ happens to be equal for $A, B$.** Why? Possibly accident at $n = 6$; possibly a Sidon-specific identity at degree 4.

**For $m_6, m_8$:** The expansion of $(s_i - s_j)^6, (s_i - s_j)^8$ into power sums involves higher-degree terms ($p_3, p_5$, etc.) that are NOT determined by $r_{S-S}$. Specifically, $p_3 = \sum_i s_i^3$ (centered or not) involves 3rd moments of the set, which depend on the actual values, not just pairwise differences. Hence $m_6, m_8$ depend on $p_3, p_5$ (centered), which are NOT $r_{S-S}$-determined.

This is the algebraic mechanism: $r_{S-S}$ captures "pair correlations" only; higher-order moments require "triple correlations" and beyond, which are not in $r_{S-S}$.

For Sidon, the 3-point correlations are highly constrained (no parallelograms = no 4-term coincidences), but they are not *eliminated* — they exist as boundary cases.

**This is the gap in W340's §4 row-5 verification.** The hand-wave "$m_4, m_6, m_8$ are explicit functions of $\sum_d d^{2k} r_{S-S}(d)$" is precisely wrong: it confuses $\sum_{i,j} (s_i - s_j)^{2k}$ (which IS a function of $r_{S-S}$) with $\sum_i (s_i - \bar s)^{2k}$ (which IS NOT, for $k \ge 3$).

---

End of W348 audit.
