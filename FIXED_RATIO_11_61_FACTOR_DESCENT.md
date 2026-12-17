# Fixed ratio 11/61 — factor-gcd descent and the remaining 11-divisible branches

**Status: partial theorem proved; the fixed-ratio problem remains open.** This note strengthens the exact system and isolates a necessary exceptional branch. It does not claim nonexistence.

The exact reversible reduction is
\[
a^2+b^2=H^2,\quad
M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2,\quad
\gcd(a,b)=1,
\tag{R}
\]
with all variables positive integers. See [the reduction note](FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md).

## 1. Factor both Pythagorean identities

Since \((a,b,H)\) is a primitive Pythagorean triple, \(H\) is odd and the legs have opposite parity. Swap the two legs if necessary so that \(a\) is odd and \(b\) is even. Moreover, \(4\mid b\): if \(b\equiv2\pmod4\), then modulo 8 the sum \(a^2+b^2\) would be 5, whereas every odd square is 1 modulo 8. From (R),
\[
M^2=(11H)^2+(60a)^2,\qquad
N^2=(11H)^2+(60b)^2.
\]
Thus \(M,N\) are odd and greater than \(11H\). Define
\[
X_-=(M-11H)/2,\quad X_+=(M+11H)/2,
\]
\[
Y_-=(N-11H)/2,\quad Y_+=(N+11H)/2.
\]
Then
\[
X_-X_+=900a^2,\quad X_+-X_-=11H, \tag{1}
\]
\[
Y_-Y_+=900b^2,\quad Y_+-Y_-=11H. \tag{2}
\]

Also \(3\nmid H\): if \(3\mid H\), then \(a^2+b^2\equiv0\pmod3\), which forces \(3\mid a,b\), contradicting primitivity. In fact, every prime divisor $p$ of $H$ is congruent to $1$ modulo $4$: if a prime $p\equiv3\pmod4$ divided $H$, then $a^2\equiv-b^2\pmod p$ would force $p$ to divide both legs. Since $H$ is odd, it follows that
\\[
H\\equiv1\\pmod4. \\tag{3}
\\]

## 2. Exact gcd classification

Let \(g_a=\gcd(X_-,X_+)\). If a prime \(q\mid g_a\), then \(q\mid M\), \(q\mid11H\), and
\[
q\mid M^2-(11H)^2=3600a^2.
\]
The prime \(2\) is impossible because \(11H\) is odd; \(3\) is impossible because \(3\nmid H\). If \(q\notin\{2,3,5,11\}\), then \(q\mid H,a\), hence \(q\mid b\), impossible. The only possible prime divisors are therefore \(5\) and \(11\).

Neither can occur to exponent two. If \(25\mid g_a\), then \(25\mid M,H\), so \(625\mid3600a^2\), forcing \(5\mid a\). Since \(5\mid H\), the equation \(H^2=a^2+b^2\) then forces \(5\mid b\), contradiction. If \(121\mid g_a\), then \(121\mid M\) and \(11\mid H\), so \(11^4\mid3600a^2\), forcing \(11^2\mid a\); this again forces \(11\mid b\), contradiction. Hence
\[
g_a\in\{1,5,11,55\}. \tag{3}
\]

Moreover,
\[
5\mid g_a\iff5\mid H,\qquad 11\mid g_a\iff11\mid a. \tag{4}
\]
For the first equivalence, a common factor 5 divides the difference \(11H\); conversely, if \(5\mid H\), then (R) gives \(25\mid M^2\), hence \(5\mid M\), so 5 divides both \(X_\pm\). For the second, if \(11\mid g_a\), then \(11\mid M\), so \(121\mid M^2\); since \(121\mid(11H)^2\), the identity \(M^2-(11H)^2=3600a^2\) forces \(11\mid a\). Conversely, if \(11\mid a\), then \(121\mid M^2\), so \(11\mid M\), and \(11\mid11H\), giving \(11\mid X_\pm\).

The identical argument for \(g_b=\gcd(Y_-,Y_+)\) gives
\[
g_b\in\{1,5,11,55\},\quad
5\mid g_b\iff5\mid H,\quad
11\mid g_b\iff11\mid b. \tag{5}
\]
In particular, the 5-parts of \(g_a,g_b\) agree, while at most one of \(g_a,g_b\) has a factor 11, because \(\gcd(a,b)=1\).

## 3. The factors are squares after their gcds are removed

The two factors \(X_-/g_a,X_+/g_a\) are coprime positive integers and their product is
\[
\frac{900a^2}{g_a^2}=\left(\frac{30a}{g_a}\right)^2.
\]
The displayed rational square is an integer because it equals the product of two integers; a rational number whose square is an integer is an integer. A product of coprime positive integers that is a square has each factor a square. Thus
\[
X_-=g_a x^2,\quad X_+=g_a y^2
\]
for positive integers \(x,y\). Likewise there are positive integers \(u,v\) with
\[
Y_-=g_b u^2,\quad Y_+=g_b v^2.
\]
Consequently
\[
g_a xy=30a,\quad g_buv=30b, \tag{6}
\]
\[
g_a(y^2-x^2)=11H=g_b(v^2-u^2). \tag{7}
\]
Since \(M=X_-+X_+\) and \(N=Y_-+Y_+\) are odd, \(x,y\) have opposite parity, as do \(u,v\).

## 4. A conditional mod-8 contradiction

Suppose \(11\nmid ab\). Then (4)–(5) give \(g_a=g_b=d\in\{1,5\}\). Equation (7) becomes
\[
y^2-x^2=v^2-u^2. \tag{8}
\]
Because \(d\) is odd, (6) and the parity of \(a,b\) imply
\[
v_2(xy)=v_2(30a)=1,\qquad
v_2(uv)=v_2(30b)\ge3,
\]
Thus exactly one of \(x,y\) is even, and that even number is \(2\pmod4\). Since the other is odd,
\[
y^2-x^2\equiv3\text{ or }5\pmod8.
\]
Exactly one of \(u,v\) is even and it is divisible by \(8\), so
\[
v^2-u^2\equiv7\text{ or }1\pmod8.
\]
These residue sets are disjoint, contradicting (8).

Therefore every positive solution of (R), if one exists, must satisfy the new necessary condition
\[
\boxed{11\mid ab.} \tag{9}
\]
Combined with the independently established local support condition \(399\mid ab\), this gives
\[
\boxed{4389=3\cdot7\cdot11\cdot19\mid ab.} \tag{10}
\]

## 5. The remaining branches

The only cases not covered by the mod-8 contradiction are:

- If \(11\mid a\), then \(g_a=11d,\ g_b=d\), where \(d\in\{1,5\}\), and
  \[
  v^2-u^2=11(y^2-x^2),\qquad H=d(y^2-x^2).
  \]
- If \(11\mid b\), then \(g_a=d,\ g_b=11d\), where \(d\in\{1,5\}\), and
  \[
  y^2-x^2=11(v^2-u^2),\qquad H=d(v^2-u^2).
  \]

The congruence \(H\equiv1\pmod4\) sharpens the parity orientation. In the \(11\mid a\) branch, \(d\equiv1\pmod4\) and \(v_2(xy)=1\), so \(H=d(y^2-x^2)\equiv1\pmod4\) forces \(x\) even. Consequently \(y^2-x^2\equiv5\pmod8\), hence \(v^2-u^2\equiv7\pmod8\), forcing \(v\) even. Since \(v_2(uv)\ge3\), in fact \(8\mid v\).

In the \(11\mid b\) branch, \(d\equiv1\pmod4\) and \(v_2(uv)\ge3\), so \(H=d(v^2-u^2)\equiv1\pmod4\) forces \(u\) even. Then \(v^2-u^2\equiv1\pmod8\), so \(y^2-x^2\equiv3\pmod8\), forcing \(y\) even.

These orientation restrictions still do not eliminate either branch. No claim of \(11/61\) nonexistence is made.

The companion elliptic/Selmer calculations remain auxiliary; this factorization argument uses none of them. The next task is to analyze the two \(11\)-divisible branches, retaining the primitive Pythagorean condition and the already proved \(399\mid ab\).
