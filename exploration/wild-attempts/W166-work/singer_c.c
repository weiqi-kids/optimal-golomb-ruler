/* Fast Singer set construction in C.
   Build Sidon difference set of size q+1 in Z/(q^2+q+1)Z.

   Strategy: try irreducible cubics f(x) = x^3 + a*x^2 + b*x + c over GF(q) until
   we find one where x is a primitive element of GF(q^3).
   Then the orbit of x under multiplication has length q^3 - 1.
   The 2-dim subspace V = span{1, x} contains q^2 - 1 nonzero elements.
   Indices i in [0, N_mult) with x^i in V (i.e., e2 = 0) give Singer set i mod M.

   Compile: gcc -O3 -o singer_c singer_c.c
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

static int q;

static int has_root_q(int a, int b, int c) {
    for (int x = 0; x < q; x++) {
        long v = ((long)x*x*x + (long)a*x*x + (long)b*x + c) % q;
        if (v == 0) return 1;
    }
    return 0;
}

/* Multiply (u0+u1*x+u2*x^2)*(v0+v1*x+v2*x^2) mod (x^3+a*x^2+b*x+c) over GF(q).
   x^3 = -a*x^2 - b*x - c
   x^4 = (a^2-b)*x^2 + (a*b-c)*x + a*c
*/
static int gf_a, gf_b, gf_c;

static inline void mul3(long u0, long u1, long u2, long v0, long v1, long v2,
                       long *r0, long *r1, long *r2) {
    long p0 = u0*v0;
    long p1 = u0*v1 + u1*v0;
    long p2 = u0*v2 + u1*v1 + u2*v0;
    long p3 = u1*v2 + u2*v1;
    long p4 = u2*v2;
    /* Reduce x^4 */
    p0 += p4 * gf_a * gf_c;
    p1 += p4 * (gf_a*gf_b - gf_c);
    p2 += p4 * (gf_a*gf_a - gf_b);
    /* Reduce x^3 */
    p0 += p3 * (-gf_c);
    p1 += p3 * (-gf_b);
    p2 += p3 * (-gf_a);
    *r0 = ((p0 % q) + q) % q;
    *r1 = ((p1 % q) + q) % q;
    *r2 = ((p2 % q) + q) % q;
}

static void pow3(long g0, long g1, long g2, long e,
                 long *r0, long *r1, long *r2) {
    long a0=1, a1=0, a2=0;
    long b0=g0, b1=g1, b2=g2;
    while (e > 0) {
        if (e & 1) {
            long n0, n1, n2;
            mul3(a0,a1,a2, b0,b1,b2, &n0,&n1,&n2);
            a0=n0; a1=n1; a2=n2;
        }
        long n0,n1,n2;
        mul3(b0,b1,b2, b0,b1,b2, &n0,&n1,&n2);
        b0=n0; b1=n1; b2=n2;
        e >>= 1;
    }
    *r0 = a0; *r1 = a1; *r2 = a2;
}

/* Factor N into distinct primes (small ones), returns count. */
static int factor_distinct(long N, long *primes_out) {
    int k = 0;
    for (long p = 2; p*p <= N; p++) {
        if (N % p == 0) {
            primes_out[k++] = p;
            while (N % p == 0) N /= p;
        }
    }
    if (N > 1) primes_out[k++] = N;
    return k;
}

/* Check if g has multiplicative order exactly N_mult: for each prime p | N_mult,
   g^(N_mult/p) != identity. */
static int is_primitive(long g0, long g1, long g2, long N_mult, long *primes, int nprimes) {
    for (int i = 0; i < nprimes; i++) {
        long e = N_mult / primes[i];
        long r0, r1, r2;
        pow3(g0, g1, g2, e, &r0, &r1, &r2);
        if (r0 == 1 && r1 == 0 && r2 == 0) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Usage: %s q\n", argv[0]); return 1; }
    q = atoi(argv[1]);
    long M = (long)q*q + q + 1;
    long N_mult = (long)q*q*q - 1;
    long primes[64];
    int nprimes = factor_distinct(N_mult, primes);
    fprintf(stderr, "N_mult = %ld, distinct primes: ", N_mult);
    for (int i = 0; i < nprimes; i++) fprintf(stderr, "%ld ", primes[i]);
    fprintf(stderr, "\n");

    /* Iterate over irreducible cubics, find one where x is primitive. */
    int found = 0;
    for (int c_coef = 1; c_coef < q && !found; c_coef++) {
        for (int a_coef = 0; a_coef < q && !found; a_coef++) {
            for (int b_coef = 0; b_coef < q && !found; b_coef++) {
                if (has_root_q(a_coef, b_coef, c_coef)) continue;
                /* f(x) = x^3 + a*x^2 + b*x + c is irreducible. */
                gf_a = a_coef; gf_b = b_coef; gf_c = c_coef;
                /* Check x is primitive in GF(q^3) = GF(q)[x] / f. */
                if (is_primitive(0, 1, 0, N_mult, primes, nprimes)) {
                    fprintf(stderr, "Primitive cubic: x^3 + %d*x^2 + %d*x + %d over GF(%d)\n",
                            a_coef, b_coef, c_coef, q);
                    found = 1;
                }
            }
        }
    }
    if (!found) {
        fprintf(stderr, "ERROR: no primitive irreducible found (impossible)\n");
        return 1;
    }

    int a = gf_a, b = gf_b, c = gf_c;

    /* Build Singer set */
    char *seen = calloc(M, 1);
    if (!seen) { fprintf(stderr, "calloc seen failed\n"); return 1; }
    long *S = calloc(q+5, sizeof(long));
    long S_count = 0;

    /* Iterate x^i = c0 + c1*x + c2*x^2 for i = 0,1,...,N_mult-1.
       At each step, if c2 == 0, append (i mod M) to S.
       Multiply by x: (c0 + c1*x + c2*x^2) * x = c0*x + c1*x^2 + c2*x^3
                    = -c2*c + (c0 - c2*b)*x + (c1 - c2*a)*x^2 */
    long c0 = 1, c1 = 0, c2 = 0;
    clock_t t0 = clock();
    for (long i = 0; i < N_mult; i++) {
        if (c2 == 0) {
            long r = i % M;
            if (!seen[r]) {
                seen[r] = 1;
                if (S_count < q+5) S[S_count++] = r;
            }
        }
        long n0 = ((-c2*c) % q + q) % q;
        long n1 = ((c0 - c2*b) % q + q) % q;
        long n2 = ((c1 - c2*a) % q + q) % q;
        c0 = n0; c1 = n1; c2 = n2;
    }
    fprintf(stderr, "Exp loop: %.1f s, |S| = %ld, expected %d\n",
            (double)(clock()-t0)/CLOCKS_PER_SEC, S_count, q+1);
    free(seen);

    /* Sort */
    int cmp_long(const void *a, const void *b) {
        long la = *(long*)a, lb = *(long*)b;
        return (la > lb) - (la < lb);
    }
    qsort(S, S_count, sizeof(long), cmp_long);

    for (long i = 0; i < S_count; i++) printf("%ld\n", S[i]);
    printf("M=%ld\n", M);
    free(S);
    return 0;
}
