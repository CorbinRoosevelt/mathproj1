#!/usr/bin/env python3
"""Independent exact audit of ChatC Journal Entries 77-79.

Reproduces the q=0, k=1 normalized B3/paired-square system over Z_2,
Z_11 and Z_61 using independent simple-root and two-variable Hensel lifts.
Only the Python standard library is required.

The three completions are local points at different places, not one global
tuple. Finite residual checks are modulo 2^20, 11^4 and 61^4. Hensel's
lemma and the displayed unit derivatives/Jacobian determinants establish
the corresponding exact p-adic roots. No global point is asserted.
"""

from __future__ import annotations

from math import gcd


def hensel_simple(f, df, x0: int, p: int, digits: int) -> int:
    """Lift a simple root from mod p to a root mod p**digits."""
    x = x0 % p
    assert f(x) % p == 0
    assert df(x) % p != 0
    for k in range(1, digits):
        pk = p**k
        fx = f(x)
        assert fx % pk == 0
        derivative = df(x) % p
        assert derivative != 0
        correction = (-(fx // pk) * pow(derivative, -1, p)) % p
        x += correction * pk
    return x % (p**digits)


def hensel_two(F, J, x0: int, y0: int, p: int, digits: int) -> tuple[int, int]:
    """Lift a nonsingular two-variable root from mod p to mod p**digits."""
    x, y = x0 % p, y0 % p
    assert all(value % p == 0 for value in F(x, y))
    for k in range(1, digits):
        pk = p**k
        f1, f2 = F(x, y)
        assert f1 % pk == 0 and f2 % pk == 0
        a, b, c, d = J(x, y)
        determinant = (a * d - b * c) % p
        assert determinant != 0
        inverse_det = pow(determinant, -1, p)
        rhs1 = (-(f1 // pk)) % p
        rhs2 = (-(f2 // pk)) % p
        dx = ((rhs1 * d - b * rhs2) * inverse_det) % p
        dy = ((a * rhs2 - rhs1 * c) * inverse_det) % p
        x += dx * pk
        y += dy * pk
    return x % (p**digits), y % (p**digits)


def inverse(a: int, modulus: int) -> int:
    return pow(a, -1, modulus)


def valuation(n: int, p: int) -> int:
    """p-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("valuation of zero is infinite")
    n = abs(n)
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def normalized_residuals(M0, M1, U, v, D0, V, K0, L, p, digits,
                         quotient61=None):
    """Normalized and original B3/paired-square residuals.

    At p=61, quotient61 is M0/61 modulo 61**digits; this avoids
    inverting 61 in Z_61.
    """
    modulus = p**digits
    Q = 8 * M0 * M1
    m, n, u = 4 * M0, 11 * M1, 16 * U
    r, s, g, h = 4 * D0, 121 * V, 4 * K0, L
    if p == 61:
        assert quotient61 is not None
        D0V_residual = D0 * V - quotient61 * M1
    else:
        D0V_residual = D0 * V - M0 * M1 * inverse(61, modulus)
    residuals = {
        "D0V": D0V_residual,
        "Uv": U * v - 15 * M0 * M1,
        "v_square": v * v - 16 * M0 * M0 - 121 * M1 * M1 - 256 * U * U,
        "K0_square": K0 * K0 - M0 * M0 - 16 * U * U,
        "L_square": L * L - 121 * M1 * M1 - 256 * U * U,
        "K0L": K0 * L - 61 * M0 * M1,
        "difference_pair": 16 * D0 * D0 - 121**2 * V * V
                           - 16 * M0 * M0 + 121 * M1 * M1,
        "11Q_2mn": 11 * Q - 2 * m * n,
        "uv_30Q": u * v - 30 * Q,
        "v2_u2_m2_n2": v * v - u * u - m * m - n * n,
        "m2_n2_r2_s2": m * m - n * n - r * r + s * s,
        "m2_n2_g2_h2": m * m - n * n - g * g + h * h,
        "g2_m2_u2": g * g - m * m - u * u,
        "h2_n2_u2": h * h - n * n - u * u,
        "61rs_11mn": 61 * r * s - 11 * m * n,
        "11gh_61mn": 11 * g * h - 61 * m * n,
    }
    return {name: value % modulus for name, value in residuals.items()}


def check_z2():
    p, digits = 2, 20
    modulus = p**digits

    F = lambda y: 256 * y * y + 137 * y - 225
    dF = lambda y: 512 * y + 137
    G = lambda z: 16 * 61**2 * z * z + 105 * 61**2 * z - 121**2
    dG = lambda z: 61**2 * (32 * z + 105)

    assert F(25) % 128 == 0 and dF(25) % 2 == 1
    assert G(113) % 128 == 0 and dG(113) % 2 == 1
    y = hensel_simple(F, dF, 1, p, digits)
    Z = hensel_simple(G, dG, 1, p, digits)
    assert y % 128 == 25 and Z % 128 == 113

    # U=5+64z; the induced polynomial has odd derivative.
    tU = (y - 25) // 128
    zU = hensel_simple(
        lambda z: 5 * z + 32 * z * z - tU,
        lambda z: 5 + 64 * z,
        tU % 2, p, digits - 7
    )
    U = (5 + 64 * zU) % modulus
    assert (U * U - y) % modulus == 0

    # D0=25+64w and D0^2=Z; 25^2=625=113+4*128.
    tD = (Z - 625) // 128
    zD = hensel_simple(
        lambda z: 25 * z + 32 * z * z - tD,
        lambda z: 25 + 64 * z,
        tD % 2, p, digits - 7
    )
    D0 = (25 + 64 * zD) % modulus
    assert (D0 * D0 - Z) % modulus == 0

    radK = (1 + 16 * U * U) % modulus
    radL = (121 + 256 * U * U) % modulus
    assert radK % 128 == 17 and radL % 128 == 121

    # K0=41+64z and L=53+64z select the positive product K0*L=61.
    tK = (1681 - radK) // 128
    zK = hensel_simple(
        lambda z: tK + 41 * z + 32 * z * z,
        lambda z: 41 + 64 * z,
        tK % 2, p, digits - 7
    )
    K0 = (41 + 64 * zK) % modulus
    tL = (2809 - radL) // 128
    zL = hensel_simple(
        lambda z: tL + 53 * z + 32 * z * z,
        lambda z: 53 + 64 * z,
        tL % 2, p, digits - 7
    )
    L = (53 + 64 * zL) % modulus
    assert (K0 * K0 - radK) % modulus == 0
    assert (L * L - radL) % modulus == 0
    assert (K0 * L - 61) % modulus == 0

    V = inverse(61 * D0, modulus)
    v = (15 * inverse(U, modulus)) % modulus
    residuals = normalized_residuals(1, 1, U, v, D0, V, K0, L, p, digits)
    assert all(value == 0 for value in residuals.values()), residuals

    ratio = (121 * U * inverse(915 * D0, modulus)) % 64
    s_minus_h = (121 * V - L) % 64
    s_plus_v = (121 * V + v) % 64
    assert U % 64 == 5 and D0 % 64 == 25
    assert ratio == 39 and D0 * K0 % 8 == 1
    assert s_minus_h == 0 and s_plus_v == 56
    return {
        "precision": modulus,
        "y": y, "Z": Z, "U": U, "D0": D0, "V": V,
        "K0": K0, "L": L, "v": v,
        "ratio_mod64": ratio, "D0K0_mod8": D0 * K0 % 8,
        "s_minus_h_mod64": s_minus_h, "s_plus_v_mod64": s_plus_v,
        "residual_count": len(residuals),
    }


def check_z11():
    p, digits = 11, 4
    modulus = p**digits
    fM = lambda M: 1711 * M * M + 65792
    dfM = lambda M: 3422 * M
    assert fM(3) == 121 * 671 and dfM(3) % 11 == 3
    M1 = hensel_simple(fM, dfM, 3, p, digits)
    U = 4
    v = (15 * M1 * inverse(4, modulus)) % modulus

    K0 = hensel_simple(lambda k: k * k - 257, lambda k: 2 * k, 2, p, digits)
    L = hensel_simple(
        lambda ell: ell * ell - (121 * M1 * M1 + 4096),
        lambda ell: 2 * ell, 9, p, digits
    )
    assert K0 % 121 == 35 and L % 121 == 64 and M1 % 121 == 3

    G = lambda Z: (16 * 61**2 * Z * Z
                   - 61**2 * (16 - 121 * M1 * M1) * Z
                   - 121**2 * M1 * M1)
    dG = lambda Z: 32 * 61**2 * Z - 61**2 * (16 - 121 * M1 * M1)
    assert G(1) % 121 == 0 and dG(1) % 11 == 4
    Z = hensel_simple(G, dG, 1, p, digits)
    D0 = hensel_simple(lambda d: d * d - Z, lambda d: 2 * d, -1, p, digits)
    V = (M1 * inverse(61 * D0, modulus)) % modulus
    assert D0 % 121 == 120

    residuals = normalized_residuals(1, M1, U, v, D0, V, K0, L, p, digits)
    assert all(value == 0 for value in residuals.values()), residuals
    Q = 8 * M1
    s = 121 * V
    assert valuation(Q, 11) == 0 and valuation(s, 11) == 2
    return {
        "precision": modulus,
        "M1": M1, "U": U, "v": v, "K0": K0, "L": L,
        "Z": Z, "D0": D0, "V": V,
        "q_v11_Q": valuation(Q, 11), "v11_s": valuation(s, 11),
        "residual_count": len(residuals),
    }


def check_z61():
    p, digits = 61, 4
    modulus = p**digits
    B = 23

    F = lambda x: ((x * x + 16) * (121 + 256 * p * p * B * B)
                   - p * p * x * x)
    dF = lambda x: 2 * x * (121 + 256 * p * p * B * B) - 2 * p * p * x
    assert F(17) % p == 0 and dF(17) % p == (-2 * 17) % p != 0

    # Lift x one extra digit so A=M0/61 is known mod 61^4.
    x = hensel_simple(F, dF, 17, p, digits + 1)
    A_full = (x * B) % (p**(digits + 1))
    M0_full = (p * A_full) % (p**(digits + 1))
    A = A_full % modulus
    M0 = M0_full % modulus
    U = (p * B) % modulus

    radL = 121 + 256 * p * p * B * B
    L = hensel_simple(lambda ell: ell * ell - radL, lambda ell: 2 * ell,
                      11, p, digits)
    K0 = (p * p * A * inverse(L, modulus)) % modulus
    v = (15 * x) % modulus

    Fpair = lambda D, V: (
        D * V - A,
        16 * D * D - 121**2 * V * V - 16 * M0 * M0 + 121
    )
    Jpair = lambda D, V: (
        V, D, 32 * D, -2 * 121**2 * V
    )
    jacobian_det = (
        Jpair(1, 25)[0] * Jpair(1, 25)[3]
        - Jpair(1, 25)[1] * Jpair(1, 25)[2]
    ) % p
    assert jacobian_det == p - 1
    D0, V = hensel_two(Fpair, Jpair, 1, 25, p, digits)

    residuals = {
        "D0V_A": D0 * V - A,
        "61D0V_M0": 61 * D0 * V - M0,
        "Uv": U * v - 15 * M0,
        "v_square": v * v - 16 * M0 * M0 - 121 - 256 * U * U,
        "K0_square": K0 * K0 - M0 * M0 - 16 * U * U,
        "L_square": L * L - 121 - 256 * U * U,
        "K0L": K0 * L - 61 * M0,
        "difference_pair": 16 * D0 * D0 - 121**2 * V * V
                           - 16 * M0 * M0 + 121,
        "11Q_2mn": 11 * (8 * M0) - 2 * (4 * M0) * 11,
        "uv_30Q": (16 * U) * v - 30 * (8 * M0),
        "v2_u2_m2_n2": v * v - (16 * U)**2 - (4 * M0)**2 - 11**2,
        "m2_n2_r2_s2": (4 * M0)**2 - 11**2 - (4 * D0)**2 + (121 * V)**2,
        "m2_n2_g2_h2": (4 * M0)**2 - 11**2 - (4 * K0)**2 + L**2,
        "g2_m2_u2": (4 * K0)**2 - (4 * M0)**2 - (16 * U)**2,
        "h2_n2_u2": L**2 - 11**2 - (16 * U)**2,
        "61rs_11mn": 61 * (4 * D0) * (121 * V) - 11 * (4 * M0) * 11,
        "11gh_61mn": 11 * (4 * K0) * L - 61 * (4 * M0) * 11,
    }
    assert all(value % modulus == 0 for value in residuals.values()), {
        name: value % modulus for name, value in residuals.items()
    }

    assert x % p == 17 and L % p == 11
    assert D0 % p == 1 and V % p == 25
    assert valuation(M0, p) == valuation(U, p) == valuation(8 * M0, p) == 1
    assert valuation(K0, p) == 2
    for unit in (1, D0, V, L, v):
        assert unit % p != 0
    return {
        "precision": modulus,
        "x": x % modulus, "A": A, "M0": M0, "U": U,
        "L": L, "K0": K0, "v": v, "D0": D0, "V": V,
        "q_v61_Q": valuation(8 * M0, p), "v61_K0": valuation(K0, p),
        "jacobian_det_mod61": jacobian_det,
        "residual_count": len(residuals),
    }


def main():
    z2 = check_z2()
    z11 = check_z11()
    z61 = check_z61()
    print("Z_2: PASS", z2)
    print("Z_11: PASS", z11)
    print("Z_61: PASS", z61)
    print("Conclusion: the separate local Hensel constructions reproduce;")
    print("no global rational/integer solution is asserted.")


if __name__ == "__main__":
    main()
