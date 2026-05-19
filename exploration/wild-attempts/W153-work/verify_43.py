"""
Verify: at N=43, what is max |S| modular Sidon? Print witness.
If max|S|=7 in Z/43, then we have an explicit non-PDS Sidon of size 7,
contradicting PDS-saturation since PDS DNE at (43,7,1) by BRC.

Wait — does a Sidon set of size 7 in Z/43 form a PDS automatically?
NO! PDS requires k(k-1) = lambda*(N-1) with lambda=1, i.e., 7*6=42=N-1. So YES,
if |S|=7 Sidon in Z/43, the differences cover each nonzero element exactly once
(by pigeon: 7*6=42 distinct nonzero differences = 42 = N-1 elements in Z/43\{0}).
So it IS a PDS!

But BRC says (43,7,1)-design DNE. Hence max|S| < 7 at N=43.

Hmm but our code said max|S|=7 with witness (0, 1, 3, 7, 12, 20, 30).
Let me check: is {0,1,3,7,12,20,30} Sidon in Z/43?
Differences (i<j): 1,3,7,12,20,30, 2,6,11,19,29, 4,9,17,27, 5,13,23, 8,18, 10.
Sorted: 1,2,3,4,5,6,7,8,9,10,11,12,13,17,18,19,20,23,27,29,30 = 21 values.
This is 7C2 = 21 differences. All distinct mod 43? Let me check if they cover Z/43\{0}.
"""

S = [0, 1, 3, 7, 12, 20, 30]
N = 43

# Compute all pairwise differences mod 43 (ordered)
diffs = set()
diffs_signed = []
for i in range(len(S)):
    for j in range(len(S)):
        if i == j: continue
        d = (S[j] - S[i]) % N
        diffs_signed.append(d)
diffs_signed.sort()
print("All ordered differences mod 43 (should be 42 = 7*6):", len(diffs_signed))
print("Distinct:", len(set(diffs_signed)))
print("Equal Z/43 \\ {0}?", set(diffs_signed) == set(range(1, N)))
print("Differences:", sorted(set(diffs_signed)))

# If this is Sidon mod 43, then it's a PDS at (43,7,1).
# But BRC says no such design. Let's check BRC.
# BRC for v=43, k=7, lambda=1:
# n = k - lambda = 6.
# Conditions: (v odd) require x^2 = n*y^2 + (-1)^((v-1)/2)*lambda*z^2 has nontrivial solution.
# v=43, (v-1)/2 = 21 odd, so (-1)^21 = -1.
# x^2 = 6*y^2 - 1*z^2, ie x^2 + z^2 = 6*y^2. nontrivial mod something.
# A solution: try y=1: x^2 + z^2 = 6. (x,z) = (1,?): 1+5=6? no. (2,?): 4+2=6, but 2 not square. No (x,z).
# y=5: x^2+z^2=150. (1,?): 149 not sq. (5,?): 125 not sq. (7,?): 101 not sq. (11,?): 29 not sq.
# Hmm hard to find. Let me check standard non-existence: (43,7,1) Bruck-Ryser-Chowla.
# Actually a non-cyclic symmetric (43,7,1) design DNE? But could there exist a different design?
# Wait: (v,k,1)-symmetric design is called projective plane of order n=k-1=6.
# BRC: projective plane of order n exists ⇒ (n ≡ 0,3 mod 4) or (n is a sum of 2 squares).
# n=6: 6 mod 4 = 2 (so not 0,3), and 6 is NOT a sum of two squares. So plane of order 6 DNE.
# Hence (43,7,1)-design DNE, in particular cyclic version DNE.

# So if {0,1,3,7,12,20,30} were a PDS in Z/43, we'd have a contradiction.
# Hence it CANNOT be a PDS!
# Hence either it's not Sidon, OR our diffs check is wrong, OR...
