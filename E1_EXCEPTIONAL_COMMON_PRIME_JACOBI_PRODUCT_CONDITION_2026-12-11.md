# Global exceptional-prime character forced by Hilbert reciprocity

**Date:** 2026-12-11  
**Claim:** M-187  
**Status:** exact conditional global consequence of E1. It combines M-183, M-185, M-186, and the dyadic Hilbert calculation. The resulting restricted Jacobi product is a new necessary condition, but the bounded audit below finds no exclusions through bound 200.

## 1. Setup

Retain
\[
K=\mathbb Q(\sqrt2),\quad
\epsilon=1+\sqrt2,\quad
\alpha=V_1+W_1\sqrt2,\quad
\theta=W_2-V_2\sqrt2,
\]
\[
\gamma=\frac{\alpha}{\epsilon H},\quad
Q=a^4+b^4,\quad N=V_2^2-U_2^2,
\]
and
\[
R=V_2\alpha+W_1\theta,\qquad
L=W_1\bar\theta-V_2\alpha.
\]
Assume E1. For each odd p|Q, put
\[
s_p=v_p(Q),\qquad e_p=v_p(N)
\]
with \(e_p=0\) if p does not divide N. Define the exceptional set
\[
\mathcal E=
\{p:\ p\mid Q,\ p\mid R,\ s_p<e_p\}.
\tag{1}
\]
All its primes satisfy p≡1 mod8 and p∤HW1.

## 2. Theorem (M-187): exceptional-prime Jacobi condition

E1 forces
\[
\boxed{
\prod_{p\in\mathcal E}
\left(\frac{H/W_1}{p}\right)^{s_p}=1.
}
\tag{2}
\]
Equivalently, since only the parity of \(s_p\) matters, the product may be restricted to exceptional primes with odd \(v_p(Q)\).

### Proof

Apply global Hilbert reciprocity in K to \((\gamma,\theta)\).

**Dyadic place.** The M-184 calculation did not use \(\gcd(N,Q)=1\) for the dyadic symbol. It gives
\[
(\gamma,\theta)_\lambda=\left(\frac2{W_2}\right).
\tag{3}
\]

**Primes dividing H.** Since \(\gcd(H,NQ)=1\), the M-184 norm calculation applies unchanged. The product over all prime ideals above q|H is
\[
\left(\frac{-N}{H}\right).
\tag{4}
\]

**Odd primes dividing N but not Q.** At the prime ideal dividing theta, alpha is a unit and M-183 gives \((\gamma/\mathfrak p)=1\). Hence the local Hilbert symbol is 1. The conjugate prime has both entries units. So these primes contribute 1.

**Odd primes dividing Q but not N.** The unique prime ideal dividing alpha has valuation \(s_p\) on gamma and theta is a unit. M-185 gives
\[
\left(\frac{\theta}{\mathfrak q}\right)
=\left(\frac{H/W_1}{p}\right).
\]
Thus the product over the two primes above p is
\[
\left(\frac{H/W_1}{p}\right)^{s_p}.
\tag{5}
\]

**Common primes p|NQ.** M-186 gives the exact contribution. It is 1 precisely in the exceptional orientation \(p|R,\ s_p<e_p\), and otherwise is \((H/W_1|p)^{s_p}\).

At all remaining odd primes both entries are units. The real places contribute 1 because gamma is totally positive. Combining these local factors, Hilbert reciprocity gives
\[
1=
\left(\frac2{W_2}\right)
\left(\frac{-N}{H}\right)
\left(\frac{H/W_1}{Q}\right)
\prod_{p\in\mathcal E}
\left(\frac{H/W_1}{p}\right)^{-s_p}.
\tag{6}
\]
The inverse is immaterial for a quadratic character.

The full product before removing the exceptional primes is already 1 by the arithmetic reduction in M-184, which is independent of \(\gcd(N,Q)\):
\[
\left(\frac2{W_2}\right)
\left(\frac{-N}{H}\right)
\left(\frac{H/W_1}{Q}\right)
=
\left(\frac2{W_2}\right)
\left(\frac{-N}{H}\right)
\left(\frac{H W_1}{Q}\right)
=1.
\tag{7}
\]
Indeed, \((NQ/H)=(2/H)\), H≡1 mod4, quadratic reciprocity gives \((H/Q)=(Q/H)\) and \((W_1/Q)=(2/W_1)\), and E1 gives \(W_1W_2/H\equiv1\pmod8\). Substituting (7) into (6) proves (2). \(\square\)

## 3. Exact bounded audit

For every Master-Hit through parameter bound 200, factor Q and N, identify primes in \(\mathcal E\), and compute the product in (2). The results are:

| Bound | Master-Hits | Hits with at least one exceptional prime | Exceptional prime occurrences | Product = -1 |
|---|---:|---:|---:|---:|
| 100 | 270 | 1 | 1 | 0 |
| 150 | 462 | 2 | 2 | 0 |
| 200 | 698 | 2 | 2 | 0 |

The only exceptional occurrences are:
\[
(a,b,m,n)=(21,8,99,70),\quad p=17,\quad
s_p=1,\ e_p=2,\quad
\left(\frac{H/W_1}{17}\right)=1,
\]
and
\[
(a,b,m,n)=(96,73,110,73),\quad p=17,\quad
s_p=1,\ e_p=2,\quad
\left(\frac{H/W_1}{17}\right)=1.
\]
Thus the new global condition is satisfied in both observed cases. This finite check does not establish that it is automatic.

## 4. Research consequence

M-184's Hilbert product was previously evaluated only on the coprime stratum. M-186 now supplies the common-prime local factors, and M-187 isolates exactly what remains after the known mod-8 cancellation: the restricted Jacobi character over primes p|R with \(v_p(Q)<v_p(N)\).

This is more precise than the unrestricted product, which is forced by the existing mod-8 condition. It is not yet a contradiction. The next question is whether the exceptional set has a structural characterization that forces an individual factor or the whole restricted product to be nontrivial, or whether a different prime ideal pairing is needed. No E1 proof is claimed.
