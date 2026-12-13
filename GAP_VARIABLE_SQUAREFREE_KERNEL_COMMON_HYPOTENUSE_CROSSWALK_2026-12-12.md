# Gap-variable squarefree kernels and the common-hypotenuse gcd scales

**Status:** exact crosswalk and redundancy audit. This is not a new nonexistence obstruction; its gcd content is already contained in the common-hypotenuse scale theorem M-188.

## 1. Gap variables as three Pythagorean triples

Use the parity normalization \(x\) odd, \(y,z\) even, and the gap variables
\[
\alpha=D-u,\qquad b=(D-v)/2,\qquad c=(D-w)/2,
\]
where \(u^2=y^2+z^2,\ v^2=x^2+z^2,\ w^2=x^2+y^2\). Put \(Y=y/2,\ Z=z/2\). Then
\[
x^2=\alpha(2D-\alpha),\qquad
Y^2=b(D-b),\qquad
Z^2=c(D-c). \tag{1}
\]
Let \(\delta_\alpha,\delta_b,\delta_c\) be the squarefree kernels of \(\alpha,b,c\). Equation (1) says that the corresponding companion factors have the same squarefree kernels:
\[
\operatorname{sf}(2D-\alpha)=\delta_\alpha,\quad
\operatorname{sf}(D-b)=\delta_b,\quad
\operatorname{sf}(D-c)=\delta_c. \tag{2}
\]

## 2. Exact identification with common-hypotenuse gcd scales

Define
\[
g_x=\gcd(D,x),\qquad g_y=\gcd(D,y),\qquad g_z=\gcd(D,z).
\]
Then
\[
\boxed{\delta_\alpha=\operatorname{sf}(g_x),\quad
\delta_b=\operatorname{sf}(g_y),\quad
\delta_c=\operatorname{sf}(g_z).} \tag{3}
\]

Here is the p-adic argument for the first equality. For an odd prime \(p\), put \(r=v_p(D)\), \(s=v_p(x)\). Since \(u^2=D^2-x^2\), if \(r\ne s\) then \(v_p(u)=\min(r,s)\). If \(r=s\), then \(v_p(u)\ge r\). The two factors \(D-u,D+u\) have valuations whose sum is \(2s\), and both are at least \(\min(r,s)\). If \(r\ge s\), both valuations equal \(s\). If \(r<s\), their difference is \(2u\), of valuation \(r\), so one valuation is \(r\) and the other is \(2s-r\). In either case,
\[
v_p(D-u)\equiv\min(v_p(D),v_p(x))\pmod2.
\]
If \(p\nmid g_x\), an odd valuation in \(D-u\) would, because \((D-u)(D+u)=x^2\), force \(p\mid D,x\), a contradiction. Thus the squarefree kernel of \(D-u=\alpha\) is exactly that of \(g_x\).

The other two equalities follow in the same way from
\[
(D-v)(D+v)=y^2,\qquad (D-w)(D+w)=z^2.
\]
The factors \(b=(D-v)/2\) and \(c=(D-w)/2\) have the same odd-prime valuations as \(D-v,D-w\). There is no extra factor 2: \(D\) is odd, so \(g_y,g_z\) are odd, and (1) forces \(v_2(b),v_2(c)\) to be even.

Also \(g_x\mid u,\ g_y\mid v,\ g_z\mid w\), since \(g_x^2\mid D^2-x^2=u^2\), and cyclically. Thus these are precisely the three common-hypotenuse gcd scales:
\[
g_x=H_a,\qquad g_y=H_b,\qquad g_z=H_c
\]
in M-188's notation.

## 3. Pairwise coprimality and divisibility are inherited, not new

The three \(g\)'s are pairwise coprime. For example, if a prime divided \(g_x\) and \(g_y\), it would divide \(D,x,y\), and then \(D^2=x^2+y^2+z^2\) forces it to divide \(z\), contradicting \(\gcd(x,y,z)=1\). The other pairs are identical. Since each \(g\) divides \(D\),
\[
g_xg_yg_z\mid D.
\]
Consequently their squarefree kernels are pairwise coprime and
\[
\delta_\alpha\delta_b\delta_c\mid D. \tag{4}
\]
This is already a direct corollary of the common-hypotenuse gcd decomposition in M-188; it should not be presented as an independent obstruction or a new M-theorem.

For completeness, \(D\) has no prime divisor \(p\equiv3\pmod4\): from \(D^2=x^2+u^2\), such a prime dividing \(D\) must divide \(x,u\); then \(u^2=y^2+z^2\) forces it to divide \(y,z\), contradicting primitive edges. Hence all prime divisors of the \(\delta\)'s are \(1\bmod4\), and \(\alpha,b,c\) are sums of two squares.

## 4. The crossed sum-of-two-squares coordinates

Write
\[
\alpha=\delta_\alpha a_1^2,\quad
2D-\alpha=\delta_\alpha a_2^2,
\]
\[
b=\delta_b b_1^2,\quad D-b=\delta_b b_2^2,
\]
\[
c=\delta_c c_1^2,\quad D-c=\delta_c c_2^2.
\]
Since \(\delta_\alpha\delta_b\delta_c\mid D\), write
\[
D=\delta_\alpha\delta_b\delta_c D_0.
\]
Adding each pair of complementary factors gives
\[
a_1^2+a_2^2=2\delta_b\delta_cD_0,
\]
\[
b_1^2+b_2^2=\delta_\alpha\delta_cD_0,\qquad
c_1^2+c_2^2=\delta_\alpha\delta_bD_0. \tag{5}
\]
The edges are
\[
x=\delta_\alpha a_1a_2,\qquad
Y=\delta_b b_1b_2,\qquad
Z=\delta_c c_1c_2. \tag{6}
\]
This is an explicit gap-variable expression of the three common-hypotenuse Pythagorean triples. It may be a convenient coordinate chart for later work, but by itself it adds no obstruction beyond M-188 and the original triple equations.

## 5. Research disposition

The useful takeaway is the exact dictionary (3): the squarefree kernels of the three gap variables are the squarefree parts of the common-hypotenuse gcd scales. The pairwise-coprime divisor statement and the prime-support restrictions are inherited from that gcd structure. The crossed system (5) is a coordinate translation, not an independent descent.

No contradiction or proof of nonexistence is claimed.
