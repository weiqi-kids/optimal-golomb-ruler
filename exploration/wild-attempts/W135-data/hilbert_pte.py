"""
W135 - Hilbert series and dimension of V(I_k^PTE) computation.

For I_k^PTE = (Φ_1, Φ_2, Φ_4) in Q[s_1, ..., s_{k-2}, t_1, ..., t_{k-2}, N]:
- Φ_1 = sum(s_i) - sum(t_i): degree 1
- Φ_2 = sum(s_i^2) - sum(t_i^2) + N^2 - N^2: degree 2
- Φ_4 = sum(s_i^4) - sum(t_i^4) + N^4 - N^4: degree 4

We compute Gröbner basis for small k and check it's a complete intersection (Hilbert series).
"""
import sympy as sp
from sympy.polys.orderings import grevlex
from sympy.polys.groebnertools import groebner

def compute_pte_groebner(k, fix_N=None, verbose=True):
    """
    Compute Gröbner basis of I_k^PTE.
    """
    # Variables: s_1, ..., s_{k-2}, t_1, ..., t_{k-2}, optionally N
    s_vars = [sp.Symbol(f's{i}') for i in range(1, k-1)]
    t_vars = [sp.Symbol(f't{i}') for i in range(1, k-1)]
    if fix_N is None:
        N = sp.Symbol('N')
        all_vars = s_vars + t_vars + [N]
    else:
        N = fix_N
        all_vars = s_vars + t_vars

    # S = (0, s_1, ..., s_{k-2}, N), T = (0, t_1, ..., t_{k-2}, N)
    S = [0] + s_vars + [N]
    T = [0] + t_vars + [N]

    Phi_1 = sum(S[i] for i in range(k)) - sum(T[i] for i in range(k))
    Phi_2 = sum(S[i]**2 for i in range(k)) - sum(T[i]**2 for i in range(k))
    Phi_4 = sum(S[i]**4 for i in range(k)) - sum(T[i]**4 for i in range(k))

    if verbose:
        print(f"k={k}, fix_N={fix_N}")
        print(f"  Variables: {all_vars}")
        print(f"  Phi_1 has {len(sp.Poly(Phi_1, *all_vars).terms())} terms, degree {sp.Poly(Phi_1, *all_vars).total_degree()}")
        print(f"  Phi_2 has {len(sp.Poly(Phi_2, *all_vars).terms())} terms, degree {sp.Poly(Phi_2, *all_vars).total_degree()}")
        print(f"  Phi_4 has {len(sp.Poly(Phi_4, *all_vars).terms())} terms, degree {sp.Poly(Phi_4, *all_vars).total_degree()}")

    G = sp.groebner([Phi_1, Phi_2, Phi_4], *all_vars, order='grevlex')
    if verbose:
        print(f"  Gröbner basis has {len(G)} elements")
        for i, g in enumerate(G):
            p = sp.Poly(g, *all_vars)
            print(f"    g_{i}: degree {p.total_degree()}, {len(p.terms())} terms")
    return G, all_vars

def is_complete_intersection_check(k):
    """
    Check whether (Phi_1, Phi_2, Phi_4) is a regular sequence (i.e., complete intersection).
    For a complete intersection in dim 2k-3 (with N free): codim = 3, hence dim = 2k - 6.
    For fixed N: codim = 3 in dim 2k-4, hence dim = 2k - 7.
    The Hilbert series would be (1-z)(1-z^2)(1-z^4) / (1-z)^{2k-4} for fixed N.
    """
    G, vars_ = compute_pte_groebner(k, fix_N=sp.Symbol('N'), verbose=False)
    # If the Gröbner basis has exactly 3 generators of degrees 1, 2, 4, it's a complete intersection.
    degs = sorted([sp.Poly(g, *vars_).total_degree() for g in G])
    return degs, len(G)

if __name__ == "__main__":
    for k in [4, 5, 6, 7]:
        degs, ng = is_complete_intersection_check(k)
        print(f"k={k}: Gröbner basis size = {ng}, degrees = {degs}")
