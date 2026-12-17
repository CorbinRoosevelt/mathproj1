# Exact rank of the genus-one quotient of D

Let
\[
D:\quad z^2=Q(\rho^2),\qquad
Q(t)=(t-5184)^4+18720^2t^2.
\]
The involution \((\rho,z)\mapsto(-\rho,z)\) has quotient
\[
E_Q:\quad Z^2=Q(t),\qquad t=\rho^2,
\]
a genus-one quartic with rational points. This note gives an explicit Weierstrass model and an exact 2-isogeny descent.

## 1. Weierstrass model

Put
\[
c_0=5184^2+\frac{18720^2}{2}=202093056,\qquad
X=Z+t^2-10368t-c_0.
\]
The quartic equation is equivalent to
\[
A(X)t^2+B(X)t+C(X)=0,
\]
where
\[
\begin{aligned}
A(X)&=-2X-808372224,\\
B(X)&=20736X+4747857887232,\\
C(X)&=X^2+404186112X+40119399147110400.
\end{aligned}
\]
Its discriminant in \(t\) is
\[
B(X)^2-4A(X)C(X)
=8(X+185836032)(X+228966912)(X+447316992).
\]
Set
\[
x=\frac X{512}+362961,\qquad
y=\frac{2A(X)t+B(X)}{32768}.
\]
Since \(8\cdot512^3=32768^2\), this gives the Weierstrass model
\[
\boxed{E_Q:\quad y^2=x(x+84240)(x+510705).}
\]
The inverse is rational on a dense open set: recover \(X=512(x-362961)\), then
\[
t=\frac{32768y-B(X)}{2A(X)},\qquad
Z=X-t^2+10368t+c_0.
\]
Thus the quartic and \(E_Q\) are birational smooth genus-one curves.

Useful exact points are:
\[
(t,Z)=(0,5184^2)\longmapsto(20736,34012224),
\]
\[
(t,Z)=(5184,\;18720\cdot5184)
\longmapsto(105300,-110880900),
\]
\[
(t,Z)=(5184,\;-18720\cdot5184)
\longmapsto(-273780,-110880900).
\]

## 2. Exact 2-isogeny descent

Write
\[
E_Q:y^2=x^3+Ax^2+Bx,\quad
A=594945,\quad B=43021789200.
\]
The 2-isogenous curve is
\[
E_Q':y^2=x^3-1189890x^2+181872396225x.
\]
The squarefree-divisor candidates for the first descent are the signed squarefree divisors supported on
\[
\{2,3,5,13,97\},
\]
because
\[
B=2^4\,3^8\,5^2\,13^2\,97.
\]
The exact primitive-quartic tests give:
- modulo \(2^8\), every candidate containing \(2\) is obstructed;
- modulo \(3^8\), every candidate containing \(3\) is obstructed;
- after those tests the 16 survivors are \(H\cup(-H)\), where
\[
H=\{1,97,13,1261,-5,-485,-65,-6305\};
\]
- the class \(-1\) is obstructed modulo \(3^9\).

All eight classes in \(H\) are globally represented:
- \(1\): \(O\);
- \(97\): \((0,0)\);
- \(-65\): \((-84240,0)\);
- \(-6305\): \((-510705,0)\);
- \(13\): \((105300,-110880900)\);
- \(-5\): \((-273780,-110880900)\);
- \(1261=13\cdot97\) and \(-485=(-5)\cdot97\) follow by multiplication in the Kummer image.

Since the image is a subgroup and \(H\) is represented, excluding \(-1\) excludes the entire other coset \(-H\). Therefore
\[
|\operatorname{Im}\alpha_{E_Q}|=8.
\]

For \(E_Q'\), the squarefree-divisor candidates are the signed divisors supported on \(\{3,5,13\}\), since
\[
181872396225=3^{16}5^2 13^2
\]
is a square. The exact primitive-quartic tests modulo \(2^8,5^3,13^2\) eliminate every nontrivial candidate. Thus
\[
|\operatorname{Im}\beta_{E_Q'}|=1.
\]
The standard 2-isogeny rank formula gives
\[
2^r=\frac{|\operatorname{Im}\alpha_{E_Q}|
|\operatorname{Im}\beta_{E_Q'}|}{4}
=\frac{8}{4}=2,
\]
so
\[
\boxed{\operatorname{rank}E_Q(\mathbb Q)=1.}
\]
The exhaustive local tests and every global representative are checked by the companion standard-library script.

## 3. A non-torsion point certificate

The point
\[
P=(105300,-110880900)\in E_Q(\mathbb Q)
\]
is non-torsion. The good reductions have
\[
\#E_Q(\mathbb F_7)=12,\quad
\#E_Q(\mathbb F_{11})=16,\quad
\#E_Q(\mathbb F_{17})=20,\quad
\#E_Q(\mathbb F_{19})=12.
\]
For each of the four primes, the gcd of the other three group orders is also \(4\). Prime-to-\(p\) injectivity therefore excludes \(7,11,17,19\) as torsion primes, while the gcd of all four orders excludes every other odd prime and bounds the 2-primary part by \(4\). Hence every rational torsion order divides \(4\).
But \(P\bmod7\) has order \(6\), so \(P\) cannot be torsion. The exact point counts and modular group addition are checked in the script.

## 4. Consequence for the genus-three curve D

The curve D has the commuting involutions
\[
\alpha:(\rho,z)\mapsto(-\rho,z),\qquad
\beta:(\rho,z)\mapsto(-\rho,-z).
\]
Their quotient curves are \(E_Q\) and \(C_2:v^2=tQ(t)\), respectively; the product is the hyperelliptic involution. The V4 quotient decomposition gives
\[
J(D)\sim E_Q\times J(C_2).
\]
The exact previous result \(\operatorname{rank}J(C_2)(\mathbb Q)=3\), together with the rank-one result above, yields
\[
\boxed{\operatorname{rank}J(D)(\mathbb Q)=1+3=4.}
\]
Since \(g(D)=3\), ordinary Chabauty on D is unavailable. This is a rank computation, not a rational-point classification or an impossibility proof for 5/13.

Full exact audit: [script](scripts/5_13_D_genus3_jacobian_descent.py).