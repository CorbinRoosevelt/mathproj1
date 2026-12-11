"""Mirror certificate for the genus-one pieces of Y_k.

A piece is  y^2 = g(s) = prod_{j in S} kappa_j (s - r_j)  for a set S of factors of Y_k
(|S| = 3: branch set S + {oo}; |S| = 4: branch set S).  A mirror is an anticonformal
octahedral reflection mu(s) = m(conj(s)), m a Moebius map with coefficients in K.

Certificate (reconstructed and checked here step by step):
 1. mu preserves the branch set B and lifts to a sigma-semilinear tau on the piece:
    g(m(z)) / g^sigma(z) = psi(z)^2 with psi in K(z)   [tau(s,y) = (m(s^sigma), psi(s^sigma) y^sigma)]
 2. tau^2 = 1, i.e. psi(m^sigma(z)) * psi^sigma(z) == 1  (otherwise no descent datum).
    Then the piece has two Q-forms (tau and iota*tau); with origin a branch point r0
    fixed by mu, E(K) (x) Q = E^tau(Q) (x) Q  +  E^{iota tau}(Q) (x) Q.
 3. One Q-form has rank 0, say P -/+ tau P is torsion for every P.  If E(K)_tors = E[2],
    then tau P = +-P + T with T a tau-fixed 2-torsion point, so s = pi(P) satisfies
    mu(s) = m_T(s), i.e. s is fixed by the anticonformal map m_T^{-1} o mu.
 4. Each such map is checked to be an octahedral mirror (or fixed-point free), so every
    K-point of the piece, hence of Y_k, has s on a mirror: a degenerate box.
The Q-forms are identified as twists E_e : y^2 = x^3 + 2e x^2 + 2e^2 x of the j = 128 curve.
"""
import sympy as sp
from functools import lru_cache
from .gauss import gmul, gprod, squarefree_part, factor_int, is_square_in_K
from .ec import rank_Q, pari, NF

z = sp.Symbol('z')
Ii = sp.I

CUSP_LIST = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]


def to_sp(g):
    return sp.Integer(g[0]) + sp.Integer(g[1]) * Ii


# Mirrors as (a, b, c, d): mu(s) = (a conj(s) + b)/(c conj(s) + d)
MIRRORS = {
    'Im=0': (1, 0, 0, 1),
    'Re=0': (-1, 0, 0, 1),
    '|s|=1': (0, 1, 1, 0),
    'Re=Im': (Ii, 0, 0, 1),
    'Re=-Im': (-Ii, 0, 0, 1),
    '|s-1|^2=2': (1, 1, 1, -1),
    '|s+1|^2=2': (-1, 1, 1, 1),
    '|s-i|^2=2': (Ii, 1, 1, Ii),
    '|s+i|^2=2': (-Ii, 1, 1, -Ii),
}
INF = sp.oo


def mob(m, w):
    a, b, c, d = m
    if w == INF:
        return INF if c == 0 else sp.nsimplify(sp.simplify(a / c))
    den = c * w + d
    if sp.simplify(den) == 0:
        return INF
    return sp.nsimplify(sp.simplify((a * w + b) / den))


def anti(m, w):
    return mob(m, INF if w == INF else sp.conjugate(w))


def same_anti(m1, m2):
    """Do two anticonformal maps agree (as maps of P^1)?"""
    pts = [0, 1, Ii, 2 + 3 * Ii, INF]
    return all(sp.simplify(anti(m1, p) - anti(m2, p)) == 0 if (anti(m1, p) != INF and anti(m2, p) != INF)
               else anti(m1, p) == anti(m2, p) for p in pts)


def is_mirror(mmap):
    for name, m in MIRRORS.items():
        if same_anti(mmap, m):
            return name
    return None


def compose_mob_anti(t, m):
    """t o (m o conj)  ->  coefficient tuple of the anticonformal map."""
    a, b, c, d = t
    A, B, C, D = m
    return (a * A + b * C, a * B + b * D, c * A + d * C, c * B + d * D)


def mobius_swapping(r0, r1, q1, q2):
    """Moebius involution with r0<->r1, q1<->q2 (all finite or one infinite), as (a,b,c,d)."""
    # solve with sympy: w = (a z + b)/(c z + d)
    a, b, c, d = sp.symbols('a b c d')
    eqs = []
    for x, y in [(r0, r1), (r1, r0), (q1, q2), (q2, q1)]:
        if x == INF and y == INF:
            continue
        if x == INF:
            eqs.append(a - y * c)
        elif y == INF:
            eqs.append(c * x + d)
        else:
            eqs.append(a * x + b - y * (c * x + d))
    sol = sp.solve(eqs, [a, b, c], dict=True)
    for s_ in sol:
        tup = tuple(sp.simplify(s_.get(v, v).subs(d, 1)) for v in (a, b, c)) + (sp.Integer(1),)
        if any(x != 0 for x in tup[:3]):
            return tup
    sol = sp.solve(eqs + [d], [a, b, c, d], dict=True)
    for s_ in sol:
        tup = tuple(sp.simplify(s_.get(v, v).subs(c, 1)) for v in (a, b, c, d))
        return tup
    raise ValueError("no involution")


def square_root_in_Kz(R):
    """If R in K(z) is a square, return a square root, else None."""
    R = sp.factor(sp.together(R), extension=Ii)
    num, den = sp.fraction(R)
    out = sp.Integer(1)
    const = sp.Integer(1)
    for part, sign in ((num, 1), (den, -1)):
        c, facs = sp.factor_list(part, z, extension=Ii)
        const = const * (c if sign == 1 else 1 / c)
        for f, e in facs:
            if e % 2:
                return None
            out = out * f ** (sign * (e // 2))
    const = sp.nsimplify(sp.simplify(const))
    re, im = sp.re(const), sp.im(const)
    # const = (re + im i): need it a square in K
    rr, ri = sp.Rational(re), sp.Rational(im)
    den = sp.ilcm(rr.q, ri.q)
    g = (int(rr * den * den), int(ri * den * den))
    if not is_square_in_K(g):
        return None
    w = sp.sqrt(const)
    w = sp.nsimplify(sp.expand_complex(w))
    if sp.simplify(w * w - const) != 0:
        # find Gaussian rational square root by search
        cands = [sp.Rational(a, den) + sp.Rational(b, den) * Ii for a in range(-200, 201) for b in range(-200, 201)]
        w = next(x for x in cands if sp.simplify(x * x - const) == 0)
    return sp.simplify(w * out)


def piece_poly(fac_subset):
    """g(z) = prod kappa_j (z - r_j)."""
    g = sp.Integer(1)
    for kap, roots in fac_subset:
        g = g * to_sp(kap)
        for r in roots:
            g = g * (z - to_sp(r))
    return sp.expand(g)


def conj_poly(g):
    return sp.expand(sp.conjugate(g).subs(sp.conjugate(z), z))


def branch_set(fac_subset):
    roots = [to_sp(r) for _, rs in fac_subset for r in rs]
    B = set(roots)
    if len(roots) % 2 == 1:
        B.add(INF)
    return B


def lift(fac_subset, m):
    """Return psi if mu = m o conj lifts to a descent datum tau (tau^2 = 1), else None/'quaternionic'."""
    g = piece_poly(fac_subset)
    a, b, c, d = m
    w = (a * z + b) / (c * z + d)
    gm = sp.together(g.subs(z, w))
    R = sp.together(gm / conj_poly(g))
    psi = square_root_in_Kz(R)
    if psi is None:
        return None
    msig = (sp.conjugate(a), sp.conjugate(b), sp.conjugate(c), sp.conjugate(d))
    wsig = (msig[0] * z + msig[1]) / (msig[2] * z + msig[3])
    prod = sp.simplify(psi.subs(z, wsig) * conj_poly(psi))
    if sp.simplify(prod - 1) == 0:
        return psi
    if sp.simplify(prod + 1) == 0:
        return 'quaternionic'
    raise ValueError("tau^2 not +-1: %s" % prod)


def weierstrass(fac_subset, r0):
    """Weierstrass a-invariants over K (sympy numbers) by sending branch point r0 to infinity."""
    g = piece_poly(fac_subset)
    x = sp.Symbol('x')
    deg = sp.degree(g, z)
    G = sp.expand(sp.together(g.subs(z, r0 + 1 / x)) * x ** 4)
    G = sp.Poly(sp.expand(G), x)
    assert G.degree() == 3, G
    A3, A2, A1, A0 = [G.coeff_monomial(x ** k) for k in (3, 2, 1, 0)]
    # W^2 = A3 x^3 + A2 x^2 + A1 x + A0  ->  Y^2 = X^3 + A2 X^2 + A3 A1 X + A3^2 A0
    return [0, sp.expand(A2), 0, sp.expand(A3 * A1), sp.expand(A3 * A3 * A0)]


def sp_to_pari(v):
    # Exact: the a-invariants are Gaussian rationals.  (sp.nsimplify was used here before; on large
    # exact rationals it can return spurious radical forms such as 2**(14/19)*7**(11/19).)
    v = sp.expand(v)
    re, im = v.as_real_imag()
    re, im = sp.Rational(sp.expand(re)), sp.Rational(sp.expand(im))
    return "(%s)+(%s)*y" % (re, im)


def twist_class_e(ainvs):
    """Rational e (squarefree int) with E ~ E_e over K, or None if E is not a twist by a rational class."""
    E = pari.ellinit(pari("[" + ",".join(sp_to_pari(a) for a in ainvs) + "]"), NF)
    c4, c6 = E[9], E[10]
    E0 = pari.ellinit([0, 2, 0, 2, 0])
    d = pari.nfeltdiv(NF, pari.nfeltmul(NF, c6, E0[9]), pari.nfeltmul(NF, c4, E0[10]))
    d = pari.nfbasistoalg(NF, d)
    dd = pari.lift(d)
    re = pari.polcoef(dd, 0)
    im = pari.polcoef(dd, 1)
    re, im = sp.Rational(str(re)), sp.Rational(str(im))
    den = sp.ilcm(re.q, im.q)
    g = (int(re * den * den), int(im * den * den))
    N = g[0] ** 2 + g[1] ** 2
    primes = sorted(set([2]) | set(factor_int(N)))
    from itertools import product as P_
    for bits in P_((0, 1), repeat=len(primes)):
        e = 1
        for p, bb in zip(primes, bits):
            if bb:
                e *= p
        if is_square_in_K(gmul(g, (e, 0))):
            return e, E
    return None, E


def certify_piece(fac_subset):
    """Try the mirror certificate on one piece; return (ok, info)."""
    B = branch_set(fac_subset)
    finite = [b for b in B if b != INF]
    for name, m in MIRRORS.items():
        if set(anti(m, b) for b in B) != B:
            continue
        lf = lift(fac_subset, m)
        if lf is None or lf == 'quaternionic':
            continue
        fixedB = [b for b in finite if anti(m, b) == b]
        if not fixedB:
            continue
        r0 = fixedB[0]
        ainvs = weierstrass(fac_subset, r0)
        e, E = twist_class_e(ainvs)
        if e is None:
            return False, "lift exists but twist class not rational?!"
        tors = int(pari.elltors(E)[0])
        r_plus = rank_Q([0, 2 * e, 0, 2 * e * e, 0])
        r_minus = rank_Q([0, -2 * e, 0, 2 * e * e, 0])
        if tors != 4:
            return False, "torsion %d" % tors
        if r_plus[0] != 0 and r_minus[0] != 0:
            continue
        # tau-fixed 2-torsion: branch points fixed by mu other than r0
        maps = [m]
        others_fixed = [b for b in B if b != r0 and anti(m, b) == b]
        for r1 in others_fixed:
            rest = [b for b in B if b not in (r0, r1)]
            t = mobius_swapping(r0, r1, rest[0], rest[1])
            maps.append(compose_mob_anti(t, m))
        names = []
        for mm in maps:
            nm = is_mirror(mm)
            if nm is None:
                # check fixed-point-freeness is hard in general; refuse
                return False, "non-mirror fixed locus"
            names.append(nm)
        which = 'E_%d' % e if r_plus[0] == 0 else 'E_%d' % (-e)
        how = r_plus[1] if r_plus[0] == 0 else r_minus[1]
        return True, (name, names, which, how)
    return False, None


def j128_pieces(F):
    """The 12 j=128 pieces of Y_k given its 5 factors F (order: s, s-1, s+1, s-i, s+i)."""
    from itertools import combinations
    out = []
    antip = [{sp.Integer(0), INF}, {sp.Integer(1), sp.Integer(-1)}, {Ii, -Ii}]
    for k in (3, 4):
        for S in combinations(range(5), k):
            sub = [F[j] for j in S]
            B = branch_set(sub)
            npairs = sum(1 for a in antip if a <= B)
            if npairs == 1:
                out.append((S, sub))
    assert len(out) == 12
    return out


def certify_selmer_element(F):
    for S, sub in j128_pieces(F):
        ok, info = certify_piece(sub)
        if ok:
            return S, info
    return None
