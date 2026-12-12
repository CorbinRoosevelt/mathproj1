# Global Hilbert reciprocity cancellation including common primes

**Date:** 2026-12-11  
**Claim:** M-187  
**Status:** exact conditional no-go theorem for this Hilbert pairing. It combines M-183, M-185, M-186, and the dyadic Hilbert calculation. Once the local valuation parity is used, the exceptional correction is identically trivial, so the global product adds no obstruction even when gcd(N,Q)>1.

**Logical direction.** Conjecture E1 asserts that the normalized pair is not Pythagorean. This note assumes a hypothetical counterexample to Conjecture E1: a Master-Hit for which the normalized pair is Pythagorean, equivalently \(R/H\) and \(L/H\) are integer squares. Every local condition below is necessary for such a counterexample; none is being asserted as a consequence of Conjecture E1 itself.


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
Assume a hypothetical counterexample to Conjecture E1. For each odd p|Q, put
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

## 2. Theorem (M-187): full quadratic Hilbert product cancellation

the counterexample hypothesis forces
\[
\boxed{
\prod_{p\in\mathcal E}
\left(\frac{H/W_1}{p}\right)^{s_p}=1.
}
\tag{2}
\]
For every exceptional p, \(v_p(R)=s_p\), and the counterexample hypothesis makes \(R/H\) a square. Since p∤H, \(s_p\) is even. Thus every factor in (2) is individually 1.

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
Indeed, \((NQ/H)=(2/H)\), H≡1 mod4, quadratic reciprocity gives \((H/Q)=(Q/H)\) and \((W_1/Q)=(2/W_1)\), and the counterexample hypothesis gives \(W_1W_2/H\equiv1\pmod8\). Substituting (7) into (6) proves (2). Since every exceptional exponent \(s_p\) is even, (2) is automatic. Equivalently, the actual common-prime Hilbert contribution in M-186 agrees with the unrestricted factor \(\left(\frac{H/W_1}{p}\right)^{s_p}\) even in the exceptional case. Thus the full Hilbert product, over all odd primes and including common primes, is exactly the same product as in M-184 and cancels to the known mod-8 identity. \(\square\)

## 3. Exact bounded audit

For every Master-Hit through parameter bound 200, factor Q and N, identify primes in \(\mathcal E\), and compute the product in (2). The results are:

| Bound | Master-Hits | Hits with at least one exceptional prime | Exceptional prime occurrences | Product = -1 |
|---|---:|---:|---:|---:|
| 100 | 270 | 1 | 1 | 0 |
| 150 | 462 | 2 | 2 | 0 |
| 200 | 698 | 2 | 2 | 0 |

The only exceptional occurrences in the bounded Master-Hit enumeration are:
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
Both have odd \(s_p=1\), so both already fail the local valuation-parity condition required of an E1 counterexample \(v_p(R/H)\equiv0\pmod2\). The absence of a Jacobi failure is not evidence for a new obstruction; the proof above shows that the exceptional correction is automatically trivial for every hypothetical E1 solution.

## 4. Research consequence

M-184's cancellation on the coprime stratum extends to all common-prime cases. M-186 gives the common-prime local factors; M-187 shows that the only apparent correction occurs when \(p\mid R\) and \(s_p<e_p\), but then the counterexample hypothesis itself forces \(s_p\) even. The correction is therefore 1 term by term.

Conclusion: this particular quadratic Hilbert pairing contributes no obstruction beyond the mod-8 condition required by the counterexample hypothesis, globally and not merely on gcd(N,Q)=1. The next search must use a different global character, a higher-power residue symbol, or a descent retaining more than quadratic Hilbert data. No E1 proof is claimed.
