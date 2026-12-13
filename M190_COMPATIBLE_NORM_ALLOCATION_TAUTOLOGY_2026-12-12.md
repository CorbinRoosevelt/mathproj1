# M-190 — Compatible norm allocation and the linked-norm tautology

**Status:** proved factor-allocation lemma and a negative novelty result. This does not produce a descent, a contradiction, or a nonexistence proof. It corrects the attempted square/twice-square inference in the first version of this note.

## 1. Gap variables and the valid gcd statement

Use M-189's equations
\[
h^2=\alpha(b+c)+2bc,
\]
\[
x^2=\alpha(\alpha+4(b+c+h)),
\]
\[
Y^2=b(\alpha+b+2c+2h),\qquad
Z^2=c(\alpha+2b+c+2h),
\]
where \(Y=y/2,\ Z=z/2\), and \(\alpha,b,c,h\) are positive integers with \(\alpha\) odd.

The primitive-edge hypothesis gives
\[
\gcd(\alpha,b,c)=1. \tag{1}
\]
A prime dividing all three variables divides \(x,Y,Z\), hence all three edges. No pairwise coprimality follows.

Set
\[
A=\alpha+2b,\quad B=\alpha+2c,\quad
m=b+c,\quad d=b-c,\quad n=m+2\alpha.
\]
Then
\[
N(\alpha+h\sqrt{-2})=AB,\qquad
N(d+h\sqrt{-2})=mn. \tag{2}
\]

## 2. Individual factors are norms, with common factors retained

Let \(\mathcal O=\mathbb Z[\sqrt{-2}]\), a UFD. Each of \(A,B,m,n\) is a norm from \(\mathcal O\).

For an odd inert prime \(p\equiv5,7\pmod8\), divisibility of a norm by \(p\) forces both coefficients of the corresponding element to be divisible by \(p\), since the norm form is anisotropic modulo \(p\).

If \(p\mid A\), then \(p\mid AB=N(\alpha+h\sqrt{-2})\), hence \(p\mid\alpha,h\); then \(p\mid b\). If \(p\mid B\) as well, then \(p\mid c\), contradicting (1). Thus an inert prime divides at most one of \(A,B\). When it divides one, it divides both coefficients of \(\alpha+h\sqrt{-2}\), so its valuation in \(AB\), and hence in the one factor it divides, is even.

Similarly, if an inert \(p\mid mn=N(d+h\sqrt{-2})\), then \(p\mid d,h\). If \(p\mid m=b+c\), then \(p\mid b,c\); it cannot also divide \(n=m+2\alpha\), by (1). Its exponent in the one factor it divides is even.

Thus inert primes occur to even exponent in each of \(A,B,m,n\). Split primes and the ramified prime \(2=N(\sqrt{-2})\) are norms, so all four positive integers are norms.

## 3. Compatible allocation for the first norm

The UFD factorization can be allocated prime by prime to obtain \(\rho,\sigma\in\mathcal O\) such that
\[
N(\rho)=A,\qquad N(\sigma)=B,\qquad
\alpha+h\sqrt{-2}=\rho\sigma. \tag{3}
\]
For a split prime \(p=\pi\bar\pi\), distribute the \(\pi,\bar\pi\) exponents of \(\alpha+h\sqrt{-2}\) between \(\rho,\sigma\) to match the prescribed valuations in \(A,B\). For an inert prime, the preceding argument puts its full even exponent in exactly one of \(A,B\), matching the rational-prime factor in \(\alpha+h\sqrt{-2}\). The ramified prime is absent because \(A,B\) are odd. Absorb the unit sign into one factor.

Write
\[
\rho=r+s\sqrt{-2},\qquad \sigma=t+u\sqrt{-2}.
\]
Then
\[
\alpha=rt-2su,\qquad h=ru+st, \tag{4}
\]
\[
A=r^2+2s^2,\qquad B=t^2+2u^2. \tag{5}
\]
Since \(A,B\) are odd, \(r,t\) are odd.

## 4. The apparent second factorization is exactly the original norm

From (5),
\[
2m=(r-t)^2+2(s+u)^2,\qquad
2n=(r+t)^2+2(s-u)^2.
\]
Thus the elements
\[
\mu=(s+u)+\frac{r-t}{2}\sqrt{-2},\qquad
\nu=(s-u)+\frac{r+t}{2}\sqrt{-2}
\]
are integral and satisfy \(N(\mu)=m,\ N(\nu)=n\).

At first glance, multiplying \(\mu\) and \(\nu\) seems to give a second representation of \(mn\) with a new imaginary coefficient. But the correct orientation is decisive:
\[
\boxed{\mu\bar\nu=d-h\sqrt{-2}.} \tag{6}
\]
This follows by direct multiplication, using (4) and \(d=(A-B)/2\). Consequently,
\[
N(\mu)N(\nu)=N(d+h\sqrt{-2})
\]
is not a new compatibility condition at all: it is the original norm identity factored back into the two factors already constructed from \(\rho,\sigma\).

For completeness, the other orientation gives
\[
\mu\nu=R+k\sqrt{-2},
\quad
R=s^2-u^2-\frac{r^2-t^2}{2},
\quad k=rs+tu.
\]
Equality of its norm with \(d^2+2h^2\) yields only
\[
k^2-h^2=(r-t)(r+t)(s-u)(s+u),
\]
not \(k^2=h^2\). The right side need not vanish.

## 5. Disposition

The attempted inference that one of \(r=\pm t\) or \(s=\pm u\) must hold was based on an incorrect real-part calculation. It is withdrawn. In particular, the claimed square-or-twice-square alternative for \(m\) or \(n\) is false as a deduction from these norm identities.

What survives is:
- the individual norm property of \(A,B,m,n\);
- a compatible UFD allocation for \(\alpha+h\sqrt{-2}\);
- the exact identity (6), which exposes why the second norm does not add an independent factor-orientation constraint.

This closes the current norm-factor-allocation attempt as a false positive. Any further progress must use information beyond these two dependent norm identities—most likely the three separate edge-square conditions, with common factors retained.

**No contradiction, descent, or proof of nonexistence is claimed.**
