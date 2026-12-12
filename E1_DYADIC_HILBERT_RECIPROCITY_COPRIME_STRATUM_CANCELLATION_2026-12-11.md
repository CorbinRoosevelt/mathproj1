# Dyadic Hilbert reciprocity cancels on the coprime counterexample stratum

**Date:** 2026-12-11  
**Claim:** M-184  
**Status:** exact conditional no-go theorem for one global reciprocity route. On the stratum \(\gcd(N,Q)=1\), the Hilbert reciprocity product built from the M-183 \(\mathbb Q(\sqrt2)\) character identity reduces exactly to the mod-8 congruence required by a hypothetical E1 counterexample \(W_1W_2/H\equiv1\pmod8\) and the structural fact \(H\equiv1\pmod4\). It gives no additional obstruction there.

**Logical direction.** Conjecture E1 asserts that the normalized pair is not Pythagorean. This note assumes a hypothetical counterexample to Conjecture E1: a Master-Hit for which the normalized pair is Pythagorean, equivalently \(R/H\) and \(L/H\) are integer squares. Every local condition below is necessary for such a counterexample; none is being asserted as a consequence of Conjecture E1 itself.


## 1. Setup

Use the notation
\[
\alpha=V_1+W_1\sqrt2,\quad
\theta=W_2-V_2\sqrt2,\quad
\epsilon=1+\sqrt2,\quad
Q=a^4+b^4,\quad N=V_2^2-U_2^2.
\]
Let \(K=\mathbb Q(\sqrt2)\), with its unique prime \(\lambda=(\sqrt2)\) above 2. Assume a hypothetical counterexample to Conjecture the counterexample hypothesis and the coprimality condition
\[
\gcd(N,Q)=1.
\tag{1}
\]
Then the ideals \((\alpha)\) and \((\theta)\) are coprime. Also \(\gcd(H,NQ)=1\).

Set
\[
\gamma=\frac{\alpha}{\epsilon H}.
\]
For every odd prime ideal \(\mathfrak p\mid(\theta)\), M-183 gives
\[
\left(\frac{\gamma}{\mathfrak p}\right)=1.
\tag{2}
\]
For every odd prime ideal \(\mathfrak q\mid(\alpha)\), the counterexample hypothesis and
\(R=V_2\alpha+W_1\theta\) give
\[
\left(\frac{\theta}{\mathfrak q}\right)
=
\left(\frac{H}{W_1}\middle/\mathfrak q\right).
\tag{3}
\]

## 2. The dyadic Hilbert symbol

**Lemma.**
\[
\boxed{(\gamma,\theta)_\lambda=\left(\frac2{W_2}\right).}
\tag{4}
\]

**Proof.** Write \(\pi=\sqrt2\). Since \(m,n\) have opposite parity, \(4\mid V_2=2mn\). Hence
\[
\frac{\theta}{W_2}=1-\frac{V_2}{W_2}\pi
\in1+\pi^5\mathcal O_{K_\lambda}.
\]
For \(K_\lambda=\mathbb Q_2(\sqrt2)\), every element of \(1+\pi^5\mathcal O_{K_\lambda}\) is a square. Thus \(\theta\) and \(W_2\) have the same local squareclass.

The rational unit H contributes trivially:
\[
(H,W_2)_{K_\lambda}
=(H^2,W_2)_{\mathbb Q_2}=1,
\]
by the projection formula for Hilbert symbols. Therefore
\[
(\gamma,\theta)_\lambda
=(\alpha/\epsilon,W_2)_{K_\lambda}
=(N_{K_\lambda/\mathbb Q_2}(\alpha/\epsilon),W_2)_{\mathbb Q_2}.
\]
Now
\[
N(\alpha)=-2Q,\qquad N(\epsilon)=-1,
\]
so \(N(\alpha/\epsilon)=2Q\). Because a primitive opposite-parity pair has \(Q=a^4+b^4\equiv1\pmod{16}\), Q is a square in \(\mathbb Q_2\). Hence
\[
(2Q,W_2)_{\mathbb Q_2}=(2,W_2)_{\mathbb Q_2}
=\left(\frac2{W_2}\right).
\]
\(\square\)

## 3. Hilbert reciprocity

At odd primes dividing \(\theta\), (2) makes the local Hilbert symbols \((\gamma,\theta)\) equal to 1.

At odd primes dividing \(\alpha\), (3) gives the product
\[
\left(\frac{H/W_1}{Q}\right).
\]
Here each odd prime q|Q splits in K and exactly one prime ideal above q divides \((\alpha)\), with exponent \(v_q(Q)\).

At q|H, both \(\alpha\) and \(\theta\) are q-units, while \(v_{\mathfrak q}(\gamma)=-v_q(H)\) at every prime ideal \(\mathfrak q\mid q\). Multiplying the local Hilbert symbols over all primes above q gives
\[
\left(\frac{N_{K/\mathbb Q}(\theta)}q\right)^{v_q(H)}
=\left(\frac{-N}{q}\right)^{v_q(H)}.
\]
Thus the total q|H contribution is \((-N/H)\). This calculation also covers inert primes of \(K\), not just split ones: q is unramified in \(K\); if q is inert, the unique residue field is \(\mathbb F_{q^2}\), and its quadratic character on the residue of \(\theta\) is the Legendre character of its norm \(N_{K/\mathbb Q}(\theta)=-N\) in \(\mathbb F_q\). If q splits, multiplying the two local symbols gives the same norm character. Hence the stated factor \((-N/q)^{v_q(H)}\) is valid in either splitting case.

At all other odd primes both entries are units, so the Hilbert symbol is 1. At the real places \(\gamma\) is totally positive, so the infinite contribution is 1. The dyadic contribution is (4). Hilbert reciprocity therefore gives the necessary identity
\[
\boxed{
1=
\left(\frac2{W_2}\right)
\left(\frac{-N}{H}\right)
\left(\frac{H W_1}{Q}\right).
}
\tag{5}
\]

## 4. The product is already forced by the known mod-8 condition

First, every prime divisor of H is \(1\pmod4\). Indeed:
- if q|q_B, then q|W_2 and q∤U_2V_2, so \((U_2/V_2)^2\equiv-1\pmod q\);
- if q|q_C, then q|W_1=a^2+b^2 and q∤ab, so \((a/b)^2\equiv-1\pmod q\).

Consequently
\[
H\equiv1\pmod4.
\tag{6}
\]

Next, for q|q_B, \(N\equiv2V_2^2\pmod q\) and Q is a fourth power modulo q. For q|q_C, \(N\equiv-U_2^2\pmod q\), \((-1/q)=1\), and \(Q\equiv2a^4\pmod q\). Thus in either case
\[
\left(\frac{NQ}{q}\right)=\left(\frac2q\right),
\]
and multiplicativity gives
\[
\boxed{\left(\frac{NQ}{H}\right)=\left(\frac2H\right).}
\tag{7}
\]

Also \(Q\equiv1\pmod4\), \(W_1\equiv1\pmod4\), and
\[
Q\equiv2b^4\pmod{W_1}.
\]
Quadratic reciprocity yields
\[
\left(\frac{H}{Q}\right)=\left(\frac{Q}{H}\right),\qquad
\left(\frac{W_1}{Q}\right)=\left(\frac2{W_1}\right).
\]
Substituting these and (7) into (5), its right-hand side becomes
\[
\left(\frac2{W_2}\right)
\left(\frac{-2}{H}\right)
\left(\frac2{W_1}\right).
\tag{8}
\]

Finally, the counterexample hypothesis already gives
\[
\frac{W_1W_2}{H}\equiv1\pmod8.
\tag{9}
\]
Indeed, \(R/H\) is an odd square, while
\[
\frac{V_1V_2}{H}=\frac{4abmn}{H}\equiv0\pmod8
\]
because abmn is divisible by 4. Thus
\[
\left(\frac2{W_1}\right)\left(\frac2{W_2}\right)
=\left(\frac2H\right).
\]
Expression (8) is therefore \((-1/H)=1\) by (6). The Hilbert reciprocity condition (5) is automatic.

## 5. Research conclusion

This closes one tempting global route: on the coprime stratum \(\gcd(N,Q)=1\), the quadratic Hilbert product formed from \(\alpha/(\epsilon H)\) and \(\theta\) adds no condition beyond the already-mod-8 condition required by the counterexample hypothesis and \(H\equiv1\pmod4\).

The calculation shows that this particular aggregate Hilbert product is too coarse. M-185 extracts paired local characters at the Q-primes that are not recorded by the product as a separate obstruction. A stronger global argument would have to preserve that prime-by-prime information, retain M-183's leading-unit data at common primes when \(\gcd(N,Q)>1\), or use a different global object coupling the E1 roots to the signed Gaussian/Kummer factors.

M-186 extends the local calculation across common primes, and M-187 shows that the full quadratic Hilbert product still cancels to the mod-8 condition required by a hypothetical counterexample. No E1 proof or perfect-cuboid nonexistence result is claimed.
