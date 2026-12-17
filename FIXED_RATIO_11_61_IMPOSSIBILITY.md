# Fixed ratio \(11/61\) is impossible

**Status: proved by an elementary descent; no computer algebra is used.**

This note excludes the fixed edge/body-diagonal ratio \(11/61\). It uses the exact equivalent integer system (R) derived in [the exceptional-case reduction](FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md):
\[
\begin{aligned}
a^2+b^2&=H^2,\\
M^2&=3721a^2+121b^2,\\
N^2&=121a^2+3721b^2,
\end{aligned}
\qquad \gcd(a,b)=1,\quad a,b,H,M,N>0.
\tag{1}
\]
We prove that (1) has no positive integer solution.

## 1. Normalize parity and expose two square products

Because \((a,b,H)\) is a primitive Pythagorean triple, \(H\) is odd and \(a,b\) have opposite parity. Interchange \(a,b\), and correspondingly \(M,N\), if necessary, so that \(a\) is odd and \(b\) is even.

Using \(H^2=a^2+b^2\), rewrite (1) as
\[
M^2=(11H)^2+(60a)^2,\qquad
N^2=(11H)^2+(60b)^2. \tag{2}
\]
Both \(M,N\) are odd. Define positive integers
\[
X_-=\frac{M-11H}{2},\quad X_+=\frac{M+11H}{2},
\]
\[
Y_-=\frac{N-11H}{2},\quad Y_+=\frac{N+11H}{2}.
\]
They are positive because (2) gives \(M,N>11H\). Their products and differences are
\[
X_-X_+=900a^2,\qquad X_+-X_-=11H, \tag{3}
\]
\[
Y_-Y_+=900b^2,\qquad Y_+-Y_-=11H. \tag{4}
\]

We next show that the gcd of each pair of factors is either \(1\) or \(5\), and that the same choice occurs in (3) and (4).

## 2. Gcd lemma

First, \(3\nmid H\). Indeed, if \(3\mid H\), then
\(a^2+b^2\equiv0\pmod3\). Since the only square residues modulo \(3\) are \(0,1\), this forces \(3\mid a,b\), contrary to \(\gcd(a,b)=1\).

Let \(q\) be a prime dividing both \(X_-\) and \(X_+\). By (3), \(q\mid M\) and \(q\mid11H\). Also (2) gives
\[
q\mid M^2-(11H)^2=3600a^2,
\]
so \(q\mid60a\).

- \(q\ne2\), since \(11H\) is odd.
- \(q\ne3\), since \(q\mid H\) but \(3\nmid H\).
- \(q\ne11\): if \(q=11\), then \(11\mid a,H\), and \(H^2=a^2+b^2\) gives \(11\mid b\), a contradiction.
- If \(q\notin\{2,3,5,11\}\), then \(q\nmid60\), so \(q\mid a,H\), again forcing \(q\mid b\), a contradiction.

Thus the only possible common prime divisor is \(5\). Moreover, \(25\) cannot divide \(\gcd(X_-,X_+)\). Otherwise \(25\mid M,H\), so
\[
625\mid M^2-(11H)^2=3600a^2.
\]
Since \(v_5(3600)=2\), this forces \(5\mid a\). Together with \(5\mid H\), the Pythagorean equation forces \(5\mid b\), contradicting primitivity. Therefore
\[
\gcd(X_-,X_+)\in\{1,5\}. \tag{5}
\]

The same proof, with \(N,b\) in place of \(M,a\), gives
\[
\gcd(Y_-,Y_+)\in\{1,5\}. \tag{6}
\]

Finally, \(5\) divides either gcd exactly when \(5\mid H\). One direction follows because a common divisor divides the difference \(11H\). Conversely, if \(5\mid H\), then (2) shows \(25\mid M^2,N^2\), hence \(5\mid M,N\); as \(2\) is invertible modulo \(5\), all four factors \(X_-,X_+,Y_-,Y_+\) are divisible by \(5\). Consequently the two gcds in (5) and (6) are equal. Write their common value as
\[
d\in\{1,5\}. \tag{7}
\]

## 3. The four factors have one common squarefree part

Since the two factors in each pair have gcd \(d\), equations (3) and (4) imply that
\[
\frac{X_-}{d}\frac{X_+}{d}=\left(\frac{30a}{d}\right)^2,\qquad
\frac{Y_-}{d}\frac{Y_+}{d}=\left(\frac{30b}{d}\right)^2.
\]
In each product the two factors are coprime positive integers. A product of coprime positive integers is a square only if each factor is a square. Thus there are positive integers \(x,y,u,v\) such that
\[
X_-=dx^2,\quad X_+=dy^2,\quad
Y_-=du^2,\quad Y_+=dv^2. \tag{8}
\]
In particular,
\[
dxy=30a,\qquad duv=30b, \tag{9}
\]
and, by subtracting the factors in (3) and (4),
\[
d(y^2-x^2)=11H=d(v^2-u^2).
\]
Hence
\[
y^2-x^2=v^2-u^2. \tag{10}
\]

Because \(M=X_-+X_+\) and \(N=Y_-+Y_+\) are odd, (8) shows that \(x,y\) have opposite parity and \(u,v\) have opposite parity.

## 4. Contradiction modulo \(8\)

The integer \(d\) is odd. Since \(a\) is odd, the first equation of (9) gives
\[
v_2(xy)=v_2(30a)=1.
\]
Thus exactly one of \(x,y\) is even, and that even number has 2-adic valuation exactly \(1\). Its square is \(4\pmod8\), while the odd square is \(1\pmod8\). It follows that
\[
y^2-x^2\equiv3\text{ or }5\pmod8. \tag{11}
\]

Since \(b\) is even, the second equation of (9) gives
\[
v_2(uv)=v_2(30b)\ge2.
\]
Exactly one of \(u,v\) is even; that even number is divisible by \(4\), so its square is \(0\pmod8\), while the odd square is \(1\pmod8\). Therefore
\[
v^2-u^2\equiv7\text{ or }1\pmod8. \tag{12}
\]

The residue sets \(\{3,5\}\) and \(\{1,7\}\) are disjoint, contradicting (10). This proves that (1) has no positive integer solution.

## 5. Conclusion

The exact reduction (1) is equivalent to a perfect cuboid with one edge/body-diagonal ratio \(11/61\). Since (1) has no positive solution,
\[
\boxed{\text{No perfect cuboid has a chosen edge/body-diagonal ratio }11/61.}
\]

The proof is elementary and uses no Magma, SageMath, elliptic-curve rank computation, or bounded search. The earlier genus-five and elliptic-quotient work is unnecessary for this conclusion; its auxiliary calculations are not being used here.
