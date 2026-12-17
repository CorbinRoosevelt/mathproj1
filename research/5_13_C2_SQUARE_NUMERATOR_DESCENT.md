# Square-coordinate descent on the 5/13 genus-two quotient

**Result:** every rational point on
\[
C_2:\quad v^2=\tau\bigl((\tau-5184)^4+18720^2\tau^2\bigr)
\]
has \(\tau\in\mathbb Q^2\). In particular, a positive point in the relevant interval has
\[
\tau=\rho^2,\qquad 0<\rho<32.
\]
This is a necessary descent, not a determination of \(C_2(\mathbb Q)\). The exact residue/algebra checks are in research/scripts/5_13_c2_square_numerator_descent.py.

## 1. Clear denominators and isolate the squarefree numerator

Take a rational point with \(\tau\ne0\), write
\[
\tau=\frac mn,\qquad \gcd(m,n)=1,\quad n>0,
\]
and set
\[
Q_h=(m-5184n)^4+18720^2m^2n^2.
\]
The curve equation gives
\[
(n^3v)^2=mn\,Q_h.
\tag{1}
\]
The left side is a rational square and the right side is an integer, so \(n^3v\) is in fact an integer.

The two gcd identities are
\[
\gcd(n,Q_h)=\gcd(n,m^4)=1,
\]
and
\[
\gcd(m,Q_h)=\gcd(m,5184^4n^4)=\gcd(m,5184^4).
\]
Since \(\gcd(m,n)=1\), equation (1) implies:
- every prime dividing \(n\) occurs to even exponent, so \(n=s^2\);
- every prime dividing \(m\) but not \(5184\) occurs to even exponent.

Now \(5184=2^6 3^4\). Thus the positive squarefree part \(d\) of \(m\) belongs to
\[
d\in\{1,2,3,6\},\qquad m=dr^2,\quad n=s^2.
\]
Substitution in (1), followed by removing the square factor \(r^2s^2\), gives
\[
(m-5184n)^4+18720^2m^2n^2=d\,w^2
\]
for some \(w\in\mathbb Q\). Dividing by \(n^4\), every rational point with \(\tau\ne0\) therefore gives
\[
\boxed{(\tau-5184)^4+18720^2\tau^2=d\,w_0^2,\qquad
d\in\{1,2,3,6\}.}
\tag{2}
\]
The point \(\tau=0\) is itself a square, so it needs no separate descent.

## 2. Eliminate \(d=3,6\) by the two-squares theorem

The left side of (2) is
\[
A^2+B^2,\qquad A=(\tau-5184)^2,\quad B=18720\tau.
\]
If \(d=3\) or \(6\), then
\[
\left(\frac A{w_0}\right)^2+
\left(\frac B{w_0}\right)^2=d.
\]
Neither 3 nor 6 is a sum of two rational squares: the prime \(3\equiv3\pmod4\) occurs to odd valuation in each. For \(\tau\ne0\), \(B\ne0\), so \(w_0\ne0\). This excludes \(d=3,6\).

## 3. Eliminate \(d=2\) over \(\mathbb Q_5\)

It remains to show that
\[
2w_0^2=(\tau-5184)^4+18720^2\tau^2
\tag{3}
\]
has no solution in \(\mathbb Q_5\).

Write \(a=5184\equiv4\pmod5\) and \(18720=5\cdot3744\), with \(5\nmid3744\).

**Case 1: \(\tau\in\mathbb Z_5\) and \(\tau\not\equiv4\pmod5\).** Then
\[
(\tau-5184)^4+18720^2\tau^2
\equiv(\tau-4)^4\pmod5.
\]
The right side is a nonzero fourth power modulo 5. Dividing by 2 gives a nonsquare, because \(2\) is a nonsquare modulo 5. This contradicts (3).

**Case 2: \(\tau=4+5h\in\mathbb Z_5\).** Since \(5184=4+5\cdot1036\),
\[
(\tau-5184)^4+18720^2\tau^2
=25\left(25(h-1036)^4+3744^2(4+5h)^2\right).
\]
The bracket is congruent to \(1\pmod5\). Thus the left side of (3) has 5-adic valuation exactly 2, and after removing the square factor \(25\), its unit part divided by 2 is \(1/2\equiv3\pmod5\), a nonsquare. Again (3) is impossible.

**Case 3: \(v_5(\tau)<0\).** Put \(t=1/\tau\in5\mathbb Z_5\) and divide (3) by \(\tau^4\). The equation becomes
\[
2(w_0/\tau^2)^2=(1-5184t)^4+18720^2t^2.
\]
The right side is congruent to \(1\pmod5\), so the square on the left would have residue \(1/2\equiv3\pmod5\), again impossible.

These three cases exhaust \(\mathbb Q_5\). Hence \(d\ne2\).

Combining the three exclusions leaves \(d=1\), proving
\[
\boxed{\tau\in\mathbb Q^2\quad\text{for every }(\tau,v)\in C_2(\mathbb Q).}
\]

## 4. The resulting genus-three cover and the C5 discriminant condition

Write \(\tau=\rho^2\) and \(z=v/\rho\). Then every rational point of \(C_2\) lifts to
\[
D:\quad z^2=(\rho^2-5184)^4+18720^2\rho^4.
\]
The positive interval \(0<\tau<1024\) becomes
\[
0<\rho<32.
\]
The map \(D\to C_2\) is \((\rho,z)\mapsto(\tau,v)=(\rho^2,\rho z)\). Thus this is a genuine rational-point lift, not merely a necessary local condition.

There is a second necessary condition when the point comes from the original genus-five curve \(C_5\). Its quotient coordinate is
\[
\tau=x+\frac{6305^2}{x}+13634.
\]
Since \(\tau=\rho^2\), the quadratic equation for \(x\) has discriminant
\[
(\rho^2-13634)^2-4\cdot6305^2
=(\rho^2-1024)(\rho^2-26244).
\]
Therefore every original solution also gives a rational point on the genus-one quartic
\[
D_0:\quad z_0^2=(\rho^2-32^2)(\rho^2-162^2),
\qquad 0<\rho<32.
\]
It maps by \(X=\rho^2,\ Y=\rho z_0\) to
\[
E_Q:\quad Y^2=X(X-1024)(X-26244).
\]
This extra condition is not implied by the square-coordinate descent alone; it comes from requiring the point to lift through \(C_5\).

## 5. The simultaneous D,D0 cover is the full X9

The discriminant condition is not a separate test followed by another lift. The fiber product of D and D0 over the \(\rho\)-line is birational to the full genus-nine curve \(X_9\). The maps are
\[
\rho=-y/x,\quad z=W/x^2,\quad z_0=x-6305^2/x
\]
and
\[
x=(\rho^2-13634+z_0)/2,\quad y=-x\rho,\quad W=x^2z.
\]
The identities \(f=x^2\tau\) and \(H=x^4((\tau-5184)^4+18720^2\tau^2)\), with \(\tau=x+6305^2/x+13634=\rho^2\), prove the claim. See [the full rho-model derivation](5_13_X9_RHO_FIBER_PRODUCT_MODEL.md).

For an original positive solution, the branch is
\[
0<\rho<32,\qquad z>0,\qquad z_0<0.
\]
Thus the square-coordinate descent plus the D0 discriminant condition already reconstructs the full \(X_9\) point. There is no further C5/X9 lifting step after both conditions are imposed. The primitive gcd and forced-support constraints remain to be imposed.

**Historical scope update:** at the time of this note, the simultaneous \(D,D_0\) rational-point problem was open. It is now solved by the genus-two quotient \(H\) in [the final 5/13 impossibility proof](../FIXED_RATIO_5_13_IMPOSSIBILITY.md). The square-coordinate descent here remains a necessary first step in that proof.
