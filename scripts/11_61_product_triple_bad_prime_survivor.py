#!/usr/bin/env python3
"""Exact bad-prime local-survivor audit for the 11/61 product-triple system.

This is deliberately a countertest, not a search for a global solution.
It verifies one primitive Pythagorean triple satisfying 399 | a*b and
gcd(671, a*b) = 671.  The three square right sides are locally soluble
at every prime in {2, 3, 5, 7, 11, 19, 61}, including the 61-adic
product-hypotenuse cancellation branch.  The same candidate is then
shown to fail at good primes 13 (M^2) and 881 (N^2).
An additional finite scan checks the all-unit ratio conditions for every prime p <= 5000, excluding the singular coefficient primes 11 and 61. The finite base cases for the Weil-bound proof of the complete one-prime support classification are also checked. Only the Python standard library is required.
"""

from math import gcd


R = 2856
S = 2185
BAD_PRIMES = (2, 3, 5, 7, 11, 19, 61)


def valuation_unit(n: int, p: int) -> tuple[int, int]:
    """Return v_p(n) and the p-adic unit after removing that power."""
    if n <= 0:
        raise ValueError("valuation_unit expects a positive integer")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def is_local_square(n: int, p: int) -> bool:
    """Exact criterion for a positive rational integer to be a Q_p square."""
    v, unit = valuation_unit(n, p)
    if v % 2:
        return False
    if p == 2:
        return unit % 8 == 1
    return pow(unit % p, (p - 1) // 2, p) == 1


def primes_up_to(limit: int) -> list[int]:
    """Return all primes at most limit by the sieve of Eratosthenes."""
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    p = 2
    while p * p <= limit:
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
        p += 1
    return [p for p, is_prime in enumerate(sieve) if is_prime]


def unit_ratio_survivors(p: int) -> list[int]:
    """t=a^2/b^2 values passing all four square tests when p does not divide ab."""
    squares = {x * x % p for x in range(p)}
    return [
        t for t in range(1, p)
        if t in squares
        and (1 + t) % p in squares
        and (3721 * t + 121) % p in squares
        and (121 * t + 3721) % p in squares
    ]


def unit_ratio_nonzero_survivors(p: int) -> list[int]:
    """t values for which all four linear forms are nonzero quadratic residues."""
    nonzero_squares = {x * x % p for x in range(1, p)}
    return [
        t for t in range(1, p)
        if t in nonzero_squares
        and (1 + t) % p in nonzero_squares
        and (3721 * t + 121) % p in nonzero_squares
        and (121 * t + 3721) % p in nonzero_squares
    ]


def main() -> None:
    a = 2 * R * S
    b = R * R - S * S
    h = R * R + S * S
    assert gcd(R, S) == 1 and (R - S) % 2 == 1
    assert h * h == a * a + b * b
    assert gcd(a, b) == 1
    assert (a * b) % 399 == 0
    assert gcd(671, a * b) == 671
    assert h % 5 != 0
    product_gcd = gcd(671 * h * h, 3600 * a * b)
    assert product_gcd == 671

    h2 = a * a + b * b
    m2 = 3721 * a * a + 121 * b * b
    n2 = 121 * a * a + 3721 * b * b

    print(f"(r,s)=({R},{S})")
    print(f"(a,b,H)=({a},{b},{h})")
    print(f"gcd(a,b)={gcd(a,b)}, 399 | ab: yes, gcd(671,ab)={gcd(671,a*b)}")
    print(f"5-adic branch: 5 does not divide H; exact product gcd={product_gcd}.")
    print("Local square tests:")
    for p in BAD_PRIMES:
        vals = (h2, m2, n2)
        checks = tuple(is_local_square(value, p) for value in vals)
        assert all(checks)
        print(f"  p={p}: valuations/units="
              f"{tuple(valuation_unit(value, p) for value in vals)}; PASS")

    # The q=11 and q=61 factors both occur to exponent exactly one in ab.
    assert valuation_unit(a * b, 11)[0] == 1
    assert valuation_unit(a * b, 61)[0] == 1

    # At 11, N^2 has valuation 2 and square unit part 5 mod 11.
    vn, un = valuation_unit(n2, 11)
    assert vn == 2 and un % 11 == 5
    assert is_local_square(n2, 11)

    # At 61, b=61*beta and M^2=61^2*(a^2+121*beta^2).
    beta = b // 61
    local_factor = a * a + 121 * beta * beta
    vf, uf = valuation_unit(local_factor, 61)
    vm, um = valuation_unit(m2, 61)
    assert vf == 2 and uf % 61 == 46
    assert vm == 4 and um % 61 == 46
    assert is_local_square(m2, 61)

    # The lifted cancellation condition in the primitive parameters is
    # d/r = 1768 (mod 61^2), where r-s=61*d.
    modulus = 61 ** 2
    assert R - S == 61 * 11
    d = (R - S) // 61
    assert (d * pow(R, -1, modulus)) % modulus == 1768
    p_roots = [
        x for x in range(modulus)
        if (1 - 122*x + 121*x*x + 61*x*x*x) % modulus == 0
    ]
    a_roots = [
        x for x in range(modulus)
        if (1 + 484*x*x) % modulus == 0
    ]
    assert p_roots == [1768, 1892]
    assert a_roots == [31, 3690]

    # The candidate is not a global solution: two good-prime obstructions.
    v13, _ = valuation_unit(m2, 13)
    v881, _ = valuation_unit(n2, 881)
    assert v13 == 1 and v881 == 1
    assert not is_local_square(m2, 13)
    assert not is_local_square(n2, 881)

    print("61-adic cancellation: v_61(a*b)=1, v_61(M^2)=4, "
          "M^2/61^4 mod 61=46 (a square).")
    print("Lifted Pythagorean-parameter condition: "
          "(r-s)/(61*r) = 1768 mod 61^2; root sets verified.")
    print("11-adic branch: v_11(a*b)=1, v_11(N^2)=2, "
          "N^2/11^2 mod 11=5 (a square).")
    print("Good-prime obstructions: v_13(M^2)=1 and v_881(N^2)=1.")
    print("Conclusion: all listed bad-prime tests pass, but this is not "
          "a global solution of the simultaneous-square system.")
    excluded = [
        p for p in primes_up_to(5000)
        if p not in (2, 11, 61) and not unit_ratio_survivors(p)
    ]
    assert excluded == [3, 7, 19]
    print("Finite all-unit ratio scan through p=5000: "
          f"no-survivor primes {excluded}; no others in this range.")

    # Finite base cases for the all-prime local-support theorem below.
    # The three exceptional primes have no t even when zero forms are allowed.
    for p in (3, 7, 19):
        assert not unit_ratio_survivors(p)

    # p=2: an explicit primitive local pair with all three right sides 1 mod 8.
    assert all(is_local_square(value, 2) for value in (17, 5657, 59657))

    # The singular coefficient primes have a simple all-unit witness t=3.
    for p in (11, 61):
        assert all(is_local_square(value, p)
                   for value in (3, 4, 3721*3 + 121, 121*3 + 3721))

    # At p=5, the only all-unit residue t is -1. Its lift is T=624;
    # the other local branch has 5|a, witnessed by (a,b)=(5,1).
    assert unit_ratio_survivors(5) == [4]
    assert all(is_local_square(value, 5) for value in (26, 93146, 6746))

    # The small primes without a nonzero-residue t use t=-1+p^e.
    special_t = {
        5: 624,
        13: 168,
        17: 288,
        29: 840,
        37: 1368,
        53: 2808,
    }
    for p, t in special_t.items():
        assert all(is_local_square(value, p)
                   for value in (t, 1+t, 3721*t+121, 121*t+3721))

    exceptional_small = {2, 3, 5, 7, 11, 13, 17, 19, 29, 37, 53, 61}
    generic_small = [
        p for p in primes_up_to(408) if p not in exceptional_small
    ]
    assert len(generic_small) == 67
    for p in generic_small:
        assert unit_ratio_nonzero_survivors(p), p

    # For these small primes, all-unit residue compatibility forces T=-1.
    for p in (5, 13, 29, 37, 53):
        assert unit_ratio_survivors(p) == [p - 1]
    assert unit_ratio_survivors(17) == [1, 16]

    # At p=17, the T=1 branch cannot lift: with T=1+17*k,
    # v_17(L3),v_17(L4) >= 2 require k=11 and k=6 respectively.
    assert (-5 * pow(15, -1, 17)) % 17 == 11
    assert (-5 * pow(2, -1, 17)) % 17 == 6
    assert 11 != 6

    # The Weil-bound lower estimate is already positive at p=409:
    # N >= (p - 17*sqrt(p) - 64)/16.
    assert 345**2 > 17**2 * 409
    print("All-prime local-support base cases: PASS "
          "(67 generic primes below 409; explicit exceptional constructions).")


if __name__ == "__main__":
    main()
