# Two further explicit positive-rank minus-factor examples

Date: 2026-12-13

These examples show that the Legendre-symbol sieve can leave a nontrivial class that is actually represented by a rational point, and that the point can be certified non-torsion by reductions at two good primes.

## Example A: (a,b)=(1,16)

Here
\[
d=257,\qquad e=-255=-3\cdot5\cdot17.
\]
The normalized prime set is \(e_1=5\cdot17\), and the only odd prime dividing ab is none. The 2-adic filter leaves the class \(17\) among the nontrivial candidates.

The covering quartic for delta=17 has the primitive solution
\[
(U,V,N)=(-65,1,1520).
\]
It gives the point
\[
Q=(71825,-1679600)
\]
on
\[
E:Y^2=X(X-257^2)(X-255^2).
\]
Its Kummer class is \([17]\), since \(71825=17\cdot65^2\).

The primes 7 and 31 are both of good reduction. Direct finite-field calculations give
\[
\#E(\mathbb F_7)=8,
\qquad
\operatorname{ord}(Q\bmod31)=16.
\]
If Q were rational torsion, its 2-primary component would inject into both reductions. The first group has 2-primary order 8, while the second reduction of Q has order 16. Contradiction. Thus Q is non-torsion and rank E(Q) is at least one.

## Example B: (a,b)=(4,13)

Here
\[
d=185,\qquad e=-153=-3^2\cdot17.
\]
The normalized prime set is \(e_1=17\), and the odd prime divisors of ab are 2 and 13. The Legendre condition is
\[
\left(\frac{17}{13}\right)=1.
\]
The 2-adic filter leaves the candidate 17.

The covering quartic for delta=17 has the primitive solution
\[
(U,V,N)=(-47,1,1664).
\]
It gives
\[
Q=(37553,-1329536)
\]
on
\[
E:Y^2=X(X-185^2)(X-153^2).
\]
Its Kummer class is \([17]\), since \(37553=17\cdot47^2\).

The primes 7 and 23 are both of good reduction. Direct finite-field calculations give
\[
\#E(\mathbb F_7)=8,
\qquad
\operatorname{ord}(Q\bmod23)=16.
\]
The same two-prime torsion argument proves that Q is non-torsion. Hence rank E(Q) is at least one.

## Significance

Together with the (1,14) example, these give three distinct parameter pairs for which a nontrivial normalized Kummer class is globally represented and yields positive rank. In particular, the first 2-isogeny descent is not uniformly rank zero, even within this structured Euclid-parameter family.

This is still only a statement about the elliptic minus factor. It does not by itself control the other elliptic factors or the genus-five Jacobian in Peschmann's Chabauty proposal.
