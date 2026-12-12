# Paired residue obstruction at primes of the first Euclid quartic

**Date:** 2026-12-11  
**Claim:** M-185  
**Status:** exact necessary condition for a hypothetical counterexample to Conjecture E1, complementary to M-183's N-prime test; exact bounded audit through parameter bound 200. It is not a proof of E1.

**Logical direction.** Conjecture E1 asserts that the normalized pair is not Pythagorean. This note assumes a hypothetical counterexample to Conjecture E1: a Master-Hit for which the normalized pair is Pythagorean, equivalently \(R/H\) and \(L/H\) are integer squares. Every local condition below is necessary for such a counterexample; none is being asserted as a consequence of Conjecture E1 itself.


## 1. Setup

Let
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
for primitive opposite-parity Euclid pairs. Put
\[
Q=a^4+b^4,\quad N=V_2^2-U_2^2,\quad H=q_Bq_C,
\]
\[
q_B=\gcd(W_2,V_1),\qquad q_C=\gcd(W_1,V_2),
\]
\[
R=W_1W_2+V_1V_2,\qquad L=W_1W_2-V_1V_2,
\qquad r=R/H,\quad \ell=L/H.
\]
The exact identities are
\[
RL=(W_1U_2)^2+(U_1V_2)^2,\qquad
R+L=2W_1W_2,\qquad R-L=2V_1V_2.
\]
On a Master-Hit, the counterexample hypothesis requires \(r,\ell\) to be integer squares.

## 2. Prime support of Q

**Lemma.** For every odd prime \(p\mid Q\),
\[
p\equiv1\pmod8,\qquad p\nmid abW_1V_1H.
\]

**Proof.** Since \(\gcd(a,b)=1\), p divides neither a nor b and
\[
(a/b)^4\equiv-1\pmod p.
\]
Thus \(a/b\) has order 8, so \(p\equiv1\pmod8\). Also
\[
W_1^2=Q+2a^2b^2\equiv2a^2b^2\not\equiv0\pmod p,
\]
and \(V_1=2ab\) is a p-unit. Hence p divides neither \(q_C=\gcd(W_1,V_2)\) nor \(q_B=\gcd(W_2,V_1)\), so p∤H. \(\square\)

The key product congruence is
\[
\boxed{RL\equiv-W_1^2N\pmod p.}
\tag{1}
\]
Indeed \(Q\equiv0\pmod p\) gives \(V_1^2=4a^2b^2\equiv2W_1^2\), whence
\[
RL=W_1^2W_2^2-V_1^2V_2^2
\equiv W_1^2(W_2^2-2V_2^2)
=-W_1^2N.
\]

## 3. Theorem (M-185): paired residue conditions

Assume a hypothetical counterexample to Conjecture E1. Let \(p\) be any odd prime divisor of Q with \(p\nmid N\). Then
\[
p\nmid H R L,
\]
and both normalized roots are p-adic units. the counterexample hypothesis therefore forces
\[
\boxed{
\left(\frac{R/H}{p}\right)
=\left(\frac{L/H}{p}\right)=1.
}
\tag{2}
\]
Multiplying (2) and using (1), \(p\nmid W_1H\), and \(p\equiv1\pmod8\), gives the simpler necessary condition
\[
\boxed{\left(\frac Np\right)=1.}
\tag{3}
\]

There is a stronger split-prime interpretation. Since \(p\equiv1\pmod8\), p splits in \(K=\mathbb Q(\sqrt2)\). Let
\[
\alpha=V_1+W_1\sqrt2,\qquad
\theta=W_2-V_2\sqrt2,\qquad
\bar\theta=W_2+V_2\sqrt2.
\]
The norm \(N_{K/\mathbb Q}(\alpha)=-2Q\), and primitivity implies that exactly one prime ideal \(\mathfrak q\mid p\) divides \((\alpha)\). Choose that \(\mathfrak q\). The exact identities
\[
R=V_2\alpha+W_1\theta,\qquad
L=W_1\bar\theta-V_2\alpha
\]
reduce modulo \(\mathfrak q\) to
\[
R\equiv W_1\theta,\qquad L\equiv W_1\bar\theta.
\]
Because \(R/H,L/H\) are rational integer squares and p∤W₁H, this yields the paired character equations
\[
\boxed{
\left(\frac{\theta}{\mathfrak q}\right)
=\left(\frac{\bar\theta}{\mathfrak q}\right)
=\left(\frac{H/W_1}{\mathfrak q}\right).
}
\tag{4}
\]
Multiplying the two equations gives
\[
\left(\frac{\theta\bar\theta}{\mathfrak q}\right)
=\left(\frac{-N}{p}\right)=1.
\]
Since p≡1 mod4, this is (3).

If p also divides N, it is the common-prime case already covered by M-183: exactly one of R,L is divisible by p, and the full p-adic square condition, including the leading unit, must be imposed. Thus the Q-prime test has a complete dichotomy:
- \(p\mid Q,\ p\nmid N\): the two unit-root residue conditions (2)/(4);
- \(p\mid Q,\ p\mid N\): the M-183 common-prime p-adic conditions.

## 4. Exact bounded audit

The updated e1_all_prime_root_square_sieve.py tests:
1. M-183's full p-adic square criterion at every odd p|N;
2. at every odd p|Q with p∤N, both Legendre conditions (2);
3. at p|Q∩N, the common-prime condition already tested in the N loop.

Exact enumeration results:

| Exact audit | Bound 100 | Bound 150 | Bound 200 |
|---|---:|---:|---:|
| Primitive Euclid pairs | 2,040 | 4,582 | 8,156 |
| Master-Hits | 270 | 462 | 698 |
| Odd p-occurrences over N | 905 | 1,625 | 2,527 |
| Common occurrences p|N,Q | 38 | 60 | 91 |
| Disjoint occurrences p|N, p∤Q | 867 | 1,565 | 2,436 |
| Master-Hits failing an N-prime test | 266 | 454 | 683 |
| Master-Hits passing all N-prime tests | 4 | 8 | 15 |
| Odd p-occurrences over Q | 481 | 834 | 1,338 |
| Common occurrences p|Q,N | 38 | 60 | 91 |
| Disjoint occurrences p|Q, p∤N | 443 | 774 | 1,247 |
| Master-Hits failing a Q-prime test | 230 | 392 | 606 |
| Master-Hits passing all Q-prime tests | 40 | 70 | 92 |
| Master-Hits passing both N- and Q-prime tests | 0 | 1 | 1 |

At bound 200, 592 Master-Hits fail both families, 91 fail only the N-family, 14 fail only the Q-family, and exactly one passes both. No Master-Hit through bound 200 satisfies both global square conditions \(r,\ell\in\mathbb Z^2\).

The unique combined local survivor through bounds 150 and 200 is
\[
(a,b,m,n)=(117,44,48,25).
\]
For it,
\[
H=25,\quad Q=191136817,\quad N=2940959=7\cdot103\cdot4079,
\]
\[
r=2819041=1679^2,\qquad \ell=842209.
\]
The Q-prime is \(p=191136817\), and
\[
\left(\frac r p\right)=\left(\frac\ell p\right)=1.
\]
At each \(p\in\{7,103,4079\}\), both r and \(\ell\) are p-adic squares (valuation zero and square unit). Nevertheless \(\ell\) is not an integer square:
\[
917^2=840889<842209<842724=918^2.
\]
So the combined N- and Q-prime conditions are still not sufficient.

Reproduce the audit with
python3 e1_all_prime_root_square_sieve.py 200.

## 5. Research consequence

M-183 and M-185 give a symmetric primewise picture:
- at \(p\mid N,\ p\nmid Q\), the counterexample hypothesis forces Q to be a quadratic residue modulo p (and in fact forces both normalized roots to be residues);
- at \(p\mid Q,\ p\nmid N\), the counterexample hypothesis forces N to be a quadratic residue modulo p (and both normalized roots to be residues);
- at common primes \(p\mid NQ\), the leading-unit p-adic conditions of M-183 apply.

The coprime-stratum Hilbert product in M-184 aggregates these local data and cancels to the mod-8 condition required by a hypothetical counterexample. M-187 shows that the full quadratic Hilbert pairing cancels even after common-prime leading units are included. Any further obstruction must use finer data than this quadratic character. No E1 proof is claimed.
