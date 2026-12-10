"""Local exponent regression for the corrected product-only support split.

This is a bounded consistency check of the written prime-by-prime formulas.
It is not a proof of the perfect-cuboid conjecture and does not search for
cuboids. The proofs are in PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md.
"""

from itertools import product


def check_one_coordinate():
    # a = v_p(m), b = v_p(kappa), delta = v_p(r^2 + k) in the b=a case.
    for a in range(1, 17):
        for b in range(0, 17):
            if b < a:
                h = b
                r2_exp = a - b
                if r2_exp % 2:
                    continue  # this local pattern is excluded by m/h being a square
                s_exp = b
                A_exp = (a + b) // 2
                assert (r2_exp // 2) + s_exp == A_exp
                s0_exp = 0
            elif b > a:
                h = a
                r2_exp = 0
                s_exp = a
                A_exp = a
                assert s_exp == A_exp
                s0_exp = 0
            else:
                h = a
                r2_exp = 0
                for delta in range(0, 17, 2):
                    s_exp = a + delta // 2
                    A_exp = a + delta // 2
                    assert A_exp == s_exp
                    s0_exp = delta // 2
                    assert s0_exp == (s_exp - h)
                    # In this case r is p-adically a unit.
                    assert r2_exp == 0
                continue
            assert s_exp >= h
            assert s_exp - h == s0_exp


def check_d_minus_minus():
    # p^A || a-b and p^D || m0-n; the other signed factors are units.
    for A, D in product(range(1, 9), repeat=2):
        e = min(A, D)
        vx = 2 * A + D - e
        vy = A - e + 2 * D
        h = min(vx, vy)  # exactly x,y are p-divisible
        r2_exp = vx + vy - h
        assert r2_exp % 2 == 0
        r_exp = r2_exp // 2
        assert r_exp >= e
        assert 2 * e <= vx + vy


def check_d_plus_minus():
    # p^A || a+b and p^D || m0-n.
    for A, D in product(range(1, 9), repeat=2):
        e = min(A, D)
        vx = D - e
        vy = A - e + 2 * D
        if vx == 0:  # y-only
            h = A - D
            r2_exp = vy - h
        else:  # x,y both
            h = min(vx, vy)
            r2_exp = vx + vy - h
        assert r2_exp % 2 == 0
        assert r2_exp // 2 >= e
        assert 2 * e <= vx + vy


def check_d_minus_plus():
    # p^A || a-b and p^G || m0+n.
    for A, G in product(range(1, 9), repeat=2):
        e = min(A, G)
        vx = G - e + 2 * A
        vy = A - e
        if vy == 0:  # x-only
            h = G - A
            r2_exp = vx - h
        else:  # x,y both
            h = min(vx, vy)
            r2_exp = vx + vy - h
        assert r2_exp % 2 == 0
        assert r2_exp // 2 >= e
        assert 2 * e <= vx + vy


def check_d_plus_plus_residual():
    # p^e || q0, with A=v_p(a+b), G=v_p(m0+n).
    for A, G in product(range(1, 9), repeat=2):
        e = min(A, G)
        M = max(A, G)
        d = abs(A - G)

        if d > 0:
            # If z is p-divisible, the two-coordinate branch has v_p(z)=2M.
            z_exp = 2 * M
            tau_exp = 0
            h1z_exp = 0
            q1_exp = e
            r_exp = M
            assert 2 * q1_exp <= z_exp
            assert q1_exp == min(r_exp, e)

            # If z is a p-unit, the one-coordinate branch puts p^e in s0.
            z_exp = 0
            tau_exp = e
            h1z_exp = 0
            q1_exp = 0
            r_exp = 0
            s_exp = M
            assert tau_exp + h1z_exp <= e
            assert q1_exp == min(r_exp, e)
            assert e - q1_exp == min(s_exp, e)
        else:
            e = A
            # b<c with b+c=2e.
            for b in range(1, e):
                c = 2 * e - b
                tau_exp = 0
                h1z_exp = b
                q1_exp = e - b
                assert tau_exp + h1z_exp <= e
                r_exp = e - b
                s_exp = b
                assert 2 * q1_exp <= c
                assert q1_exp == min(r_exp, e)
                assert e - q1_exp == min(s_exp, e)

            # b>c with c=e.
            for b in range(e + 1, 17):
                c = e
                tau_exp = 0
                h1z_exp = e
                q1_exp = 0
                assert tau_exp + h1z_exp <= e
                r_exp = 0
                s_exp = e
                assert 2 * q1_exp <= c
                assert q1_exp == min(r_exp, e)
                assert e - q1_exp == min(s_exp, e)

            # b=c with c<=e.
            for c in range(1, e + 1):
                tau_exp = e - c
                h1z_exp = c
                q1_exp = 0
                assert tau_exp + h1z_exp == e
                r_exp = 0
                s_exp = e
                assert 2 * q1_exp <= c
                assert q1_exp == min(r_exp, e)
                assert e - q1_exp == min(s_exp, e)


def main():
    check_one_coordinate()
    check_d_minus_minus()
    check_d_plus_minus()
    check_d_minus_plus()
    check_d_plus_plus_residual()
    print("corrected support-split local exponent regressions passed")


if __name__ == "__main__":
    main()
