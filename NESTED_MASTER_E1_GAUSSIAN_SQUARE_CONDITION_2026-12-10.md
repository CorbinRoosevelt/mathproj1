# The nested Gaussian-square condition linking the master norm and E1

**Date:** 2026-12-10  
**Claim:** M-39  
**Status:** unconditional algebraic reduction under the two square assumptions; no contradiction yet.

## 1. The exact difference-of-squares identity

Use the standard Euclid coordinates
\[
U_i=a_i^2-b_i^2,\quad V_i=2a_ib_i,\quad W_i=a_i^2+b_i^2
\]
with \((a_1,b_1)=(a,b)\), \((a_2,b_2)=(m,n)\). Let
\[
M=(V_1U_2)^2+(U_1V_2)^2=T^2
\]
be the master-square condition, and let
\[
f_1=(W_1U_2)^2+(U_1V_2)^2.
\]
Since \(W_1^2-V_1^2=U_1^2\), there is the exact identity
\[
\boxed{f_1-M=(U_1U_2)^2.}
\]
Consequently, if the E1 condition also holds, say \(f_1=S^2\), then
\[
\boxed{S^2=T^2+K^2,\qquad K=U_1U_2.}
\]

Because the Euclid pairs are primitive and opposite parity, \(U_1,U_2\) are odd. Thus \(K\) is odd. The two terms in \(M\) are even, so \(T\) is even. Set
\[
h=\gcd(T,K).
\]
Then \(h\) is odd, \(h\mid S\), and
\[
\left(\frac{T}{h}\right)^2+
\left(\frac{K}{h}\right)^2=
\left(\frac{S}{h}\right)^2,
\qquad
\gcd(T/h,K/h)=1.
\]
The primitive Pythagorean parametrization therefore gives coprime integers \(r>s>0\) of opposite parity with
\[
\boxed{
\frac{K}{h}=r^2-s^2,\quad
\frac{T}{h}=2rs,\quad
\frac{S}{h}=r^2+s^2.}
\]
This is a new necessary condition for a perfect cuboid in master coordinates. It does not assume or invoke the exponent-one blocker conjecture.

Equivalently, the primitive Gaussian integer
\[
\frac{T+iK}{h}
\]
is a Gaussian square up to a unit:
\[
\boxed{\frac{T+iK}{h}=i(r-is)^2}
\]
after choosing the signs of \(r,s\) consistently. The unit \(i\) occurs because \(T/h\) is even and \(K/h\) is odd.

## 2. The master and E1 Gaussian squares are coupled

Let
\[
d=\gcd(V_1U_2,U_1V_2),\qquad
g_0=\gcd(W_1U_2,U_1V_2).
\]
The master square condition makes
\[
\left(\frac{V_1U_2}{d}\right)^2+
\left(\frac{U_1V_2}{d}\right)^2=
\left(\frac{T}{d}\right)^2
\]
a primitive Pythagorean triple. Thus
\[
\frac{V_1U_2+iU_1V_2}{d}
\]
is also a Gaussian square up to a unit.

The E1 gcd split already proved in `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md` gives
\[
g_0=\delta c,\quad
\delta=\gcd(U_1,U_2),\quad c=\gcd(W_1,V_2),\quad
\gcd(\delta,c)=1.
\]
If \(f_1=S^2\), the E1 primitive pair
\[
\xi=\frac{W_1U_2}{g_0},\qquad
\eta=\frac{U_1V_2}{g_0}
\]
satisfies \(\xi^2+\eta^2=(S/g_0)^2\). Since \(\xi\) is odd and \(\eta\) even, it has its own coprime opposite-parity parameters \(r_1>s_1>0\):
\[
\boxed{\xi=r_1^2-s_1^2,\quad \eta=2r_1s_1.}
\]
Thus a hypothetical perfect cuboid produces **two linked Gaussian-square representations**:
\[
\frac{V_1U_2+iU_1V_2}{d}=\text{unit}\cdot(p+iq)^2,
\qquad
\frac{W_1U_2+iU_1V_2}{g_0}=(r_1+is_1)^2.
\]
The shared imaginary numerator gives the exact coupling
\[
\boxed{
\frac{2r_1s_1}{(U_1V_2)/d}=\frac{d}{g_0}.}
\]
The master primitive pair can have either parity orientation; the formula is intentionally stated without assuming its imaginary coordinate is even.

There is also a direct link to the first reduction: because \(K=U_1U_2\), the E1 square forces \(K/h\) to be a difference of two coprime squares. This is the additional constraint not visible in the signed-gcd character table alone.

## 3. Exact checks on the two M-38 Master-Hits

The two opposite-sign Master-Hits from M-38 are useful controls. Both satisfy the master Gaussian-square condition, but neither satisfies E1, as expected.

| Quantity | Positive-sign hit | Negative-sign hit |
|---|---:|---:|
| \((a,b,m,n)\) | \((13,2,32,13)\) | \((72,23,94,39)\) |
| \(T=\sqrt M\) | 144300 | 41855100 |
| \(d=\gcd(V_1U_2,U_1V_2)\) | 780 | 7980 |
| Master primitive legs | \((57,176)\) | \((3036,4277)\) |
| Master primitive hypotenuse | 185 | 5245 |
| Master Gaussian square parameters | \((11,8)\) | \((69,22)\) |
| \(g_0\) | 15 | 665 |
| E1 primitive pair \((\xi,\eta)\) | \((9861,9152)\) | \((62843,51324)\) |
| \(h=\gcd(T,U_1U_2)\) | 75 | 3325 |
| \(U_1U_2/h\) | 1881 | 10241 |
| E1 norm square? | no | no |

For the first hit,
\[
57+176i=(11+8i)^2.
\]
For the second,
\[
3036+4277i=i(69-22i)^2.
\]
These exact decompositions independently confirm the master-square normalization. The E1 Gaussian integers are primitive but have nonsquare norms, so they do not yet furnish the second Gaussian square.

The script `master_e1_nested_gaussian_square_audit.py` verifies all displayed values and the exact identity \(f_1=M+(U_1U_2)^2\).

## 4. What this achieves and what remains

The E1 condition is now sharpened from “another sum of two squares is square” to a **nested Gaussian-square compatibility problem**:

1. The master pair \((V_1U_2,U_1V_2)\), after primitive normalization by \(d\), is a Gaussian square because \(M\) is square.
2. The E1 pair \((W_1U_2,U_1V_2)\), after primitive normalization by \(g_0=\delta c\), must be a Gaussian square because \(f_1\) is square.
3. Their shared second coordinate forces the parameter-product relation displayed above.
4. Simultaneously, \((T,U_1U_2,S)\) is a primitive Pythagorean triple after division by \(h\).

This is a genuine necessary-condition package, but not an obstruction. The remaining task is to combine the two Gaussian-square parameterizations with the signed gcd decomposition and the explicit factorization of \(\delta c\), and prove that the shared-coordinate product relation has no admissible positive coprime solutions—or find a solution. No such incompatibility is claimed here.

## 5. Reproducibility and crosslinks

- Audit: `master_e1_nested_gaussian_square_audit.py`.
- Master/E1 gcd split: `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md`.
- Signed q_A channels and opposite-sign Master-Hits: `QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md`.
- E1 universal obstruction remains Peschmann's Conjecture 4.14 / G-03 in the repository; it is not assumed proved.


## M-40 geometric identification

The normalizations introduced here have exact physical meanings: (d=ge), (g_0=gq_C), and (h=gq_A), where (e=gcd(B,C)), (q_C=gcd(E,C)), (q_A=gcd(A,G)). Consequently the three Gaussian integers are exactly the normalized cuboid triangles ((B+iC)/e), ((E+iC)/q_C), and ((G+iA)/q_A). This shows M-39 is a master-coordinate repackaging of the three standard right triangles, not an additional obstruction. The full side-gluing system is recorded in `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md`.


## M-41 Gaussian signed-channel crosslink (2026-12-10)

The q_A torsion sign rho_1 is now identified with Peschmann's Gaussian gcd bundle: rho_1=+1 iff p divides G_-=gcd(am-bn,an-bm)=d_{++}d_{--}, and rho_1=-1 iff p divides G_+=gcd(am+bn,an+bm)=d_{+-}d_{-+}. Peschmann 2604.28072 Theorem 2.1 already gives the disjoint product g_+g_-=g; M-41 resolves the four signed subchannels and links them to M-38. Since G_±²|f1, q_A primes have f1 valuation at least two and cannot be generic exponent-one blockers. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md.


## M-44 Brahmagupta coprime factor refinement

The E1 norm also factors as f1=R L with R=W1W2+V1V2 and L=W1W2−V1V2. The exact gcd is q_Bq_C, so after removing that common content the two factors are coprime and E1 is equivalent to both normalized factors being squares separately. See BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md.
