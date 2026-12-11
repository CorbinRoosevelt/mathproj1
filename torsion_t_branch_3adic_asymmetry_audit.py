from fractions import Fraction

def vp_int(n, p=3):
    n = abs(n)
    if n == 0:
        return float("inf")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def vp(q, p=3):
    return vp_int(q.numerator, p) - vp_int(q.denominator, p)

def unit_mod(q, p=3):
    e = vp(q, p)
    num, den = q.numerator, q.denominator
    if e > 0:
        num //= p**e
    elif e < 0:
        den //= p**(-e)
    return (num % p) * pow(den % p, -1, p) % p

examples = {
    "positive": (
        Fraction(3, 10), Fraction(788, 1043), Fraction(74, 101)
    ),
    "negative": (
        Fraction(175, 699), Fraction(5, 8), Fraction(53, 55)
    ),
}

for label, ts in examples.items():
    t1, t2, t3 = ts
    assert t1*t2 + t1*t3 + t2*t3 == 1
    N = Fraction(3, 1)
    individual = [t*(1-t*t)/N for t in ts]
    assert all(vp(v) % 2 == 0 and unit_mod(v) == 1 for v in individual)

    q = t1*t2*t3
    A = (1+t1)*(1+t2)*(1+t3)
    B = (1-t1)*(1-t2)*(1-t3)
    assert vp(q/N) % 2 == 0 and unit_mod(q/N) == 1
    assert vp(A) % 2 == 0 and unit_mod(A) == 1
    assert vp(B) % 2 == 0 and unit_mod(B) == 1

    e = vp(t1)
    f2, f3 = vp(1-t2*t2), vp(1-t3*t3)
    assert e == (1 if label == "positive" else -1)
    assert sorted((f2, f3)) == [abs(e), 3]
    print(label, "e =", e, "f2,f3 =", (f2, f3),
          "individual valuations =", [vp(v) for v in individual])

print("All exact Q_3 square-class and compatibility checks passed.")
