"""For prime p and t in F_p, N(t) = #{n in 1..(p-3)/2 : phi_{p-2n}(t) != 0 mod p},
phi_m(t) = sum_{k=1}^{p-1} k^(m-1) t^k.  A first-case FLT solution forces N(t) <= i(p)
for t = -x/y (Kummer's congruences).  Report min N(t) over t not in the trivial set, and
compare with i(p) and floor(log_p h^-) (Kummer/Washington: p^i(p) | h^-)."""
import sys, math
def primes(a, b):
    return [n for n in range(max(a,3), b) if all(n % d for d in range(2, int(n**.5)+1))]
def bern_irreg(p):
    # i(p) via Bernoulli numbers mod p using standard recurrence on B_{2n} mod p (fractions mod p)
    B = [0]*(p)
    B[0] = 1
    inv = [0,1]+[0]*(p)
    for i in range(2, p+1): inv[i] = pow(i, p-2, p) if i % p else 0
    from math import comb
    for m in range(1, p-2):
        s = 0
        for k in range(m):
            s = (s + comb(m+1, k) * B[k]) % p
        B[m] = (-s * inv[m+1]) % p
    return sum(1 for n in range(1, (p-3)//2+1) if B[2*n] % p == 0)
def run(p):
    pw = [[pow(k, e, p) for e in range(p)] for k in range(p)]
    res = []
    for t in range(2, p-1):          # skip 0, 1, -1
        tk = [pow(t, k, p) for k in range(p)]
        N = 0
        for n in range(1, (p-3)//2+1):
            m = p - 2*n
            v = sum(pw[k][m-1] * tk[k] for k in range(1, p)) % p
            if v: N += 1
        res.append((N, t))
    res.sort()
    return res
if __name__ == "__main__":
    for p in primes(int(sys.argv[1]), int(sys.argv[2])):
        r = run(p)
        half = (p-3)//2
        low = [x for x in r if x[0] < half - 2][:6]
        print(f"p={p} slots={half} i(p)={bern_irreg(p)} minN={r[0][0]} lowest={low}", flush=True)
