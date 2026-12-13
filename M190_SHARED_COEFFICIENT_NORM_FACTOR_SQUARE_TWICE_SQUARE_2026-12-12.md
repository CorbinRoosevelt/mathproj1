# M-190 — Shared-coefficient norm factorization and square/twice-square alternative

**Status:** proved conditional reduction for a hypothetical primitive perfect cuboid. It is not a contradiction and does not prove nonexistence. This note corrects the coprimality overreach in the earlier exploratory norm discussion.

## 1. Gap-variable system

Use the notation of M-189:
\[
h^2=\alpha(b+c)+2bc,
\]
\[
x^2=\alpha\bigl(\alpha+4(b+c+h)\bigr),
\]
\[
Y^2=b(\alpha+b+2c+2h),\qquad
Z^2=c(\alpha+2b+c+2h),
\]
where \(Y=y/2,\ Z=z/2\), and \(\alpha,b,c,h\) are positive integers with \(\alpha\) odd.

The only immediate coprimality consequence of edge primitiveness needed below is
\[
\gcd(\alpha,b,c)=1. \tag{1}
\]
Indeed, a prime dividing all three variables divides \(x,Y,Z\) by the three edge-square identities, hence divides all three edges. **Pairwise** coprimality does not follow: a prime dividing two edges is not thereby forced to divide the third.

Set
\[
A=\alpha+2b,\quad B=\alpha+2c,\quad
m=b+c,\quad d=b-c,\quad n=m+2\alpha.
\]
The M-189 identities give
\[
N(\alpha+h\sqrt{-2})=AB,\qquad
N(d+h\sqrt{-2})=mn. \tag{2}
\]

## 2. The four rational factors are norms

Let \(\mathcal O=\mathbb Z[\sqrt{-2}]\), a UFD. I claim that each of \(A,B,m,n\) is a norm from \(\mathcal O\), without assuming pairwise coprimality of \(\alpha,b,c,h\).

For an odd inert prime \(p\) (equivalently \(p\equiv5,7\pmod8\)), divisibility of a norm by \(p\) forces both coefficients of the element to be divisible by \(p\): the norm form is anisotropic modulo an inert prime.

If \(p\mid A\), then \(p\mid AB=N(\alpha+h\sqrt{-2})\), so \(p\mid\alpha,h\). Since \(p\mid A=\alpha+2b\), also \(p\mid b\). If \(p\mid B\) as well, then \(p\mid c\), contradicting (1). Thus an inert prime divides at most one of \(A,B\). Whenever it divides one, the element \(\alpha+h\sqrt{-2}\) is divisible by \(p\), so its norm has even \(p\)-adic valuation. The exponent of \(p\) in the one factor it divides is therefore even.

Likewise, if an inert prime \(p\) divides \(mn=N(d+h\sqrt{-2})\), then \(p\mid d,h\). If \(p\mid m=b+c\), then \(p\mid b,c\). It cannot also divide \(n=m+2\alpha\), by (1). Hence it divides at most one of \(m,n\), and its exponent in that factor is even.

All inert-prime exponents in each of \(A,B,m,n\) are consequently even. Split primes and the ramified prime \(2=N(\sqrt{-2})\) are norms, so each of the four positive integers is a norm.

## 3. Allocate the factors compatibly

The UFD factorization can be allocated prime by prime so that there are \(\rho,\sigma\in\mathcal O\) with
\[
N(\rho)=A,\qquad N(\sigma)=B,\qquad
\alpha+h\sqrt{-2}=\rho\sigma. \tag{3}
\]
For split primes, distribute the two conjugate prime-ideal exponents between \(\rho\) and \(\sigma\) to give the prescribed valuations in \(A\) and \(B\). For an inert prime, the preceding argument shows that it occurs in only one of \(A,B\), to an even exponent, and its rational-prime factor in \(\alpha+h\sqrt{-2}\) is assigned wholly to the corresponding factor. The ramified prime does not occur because \(A,B\) are odd. A unit sign is absorbed into one factor.

Write
\[
\rho=r+s\sqrt{-2},\qquad \sigma=t+u\sqrt{-2}.
\]
Since \(A,B\) are odd, \(r,t\) are odd. Comparing coefficients in (3),
\[
\alpha=rt-2su,\qquad h=ru+st, \tag{4}
\]
\[
A=r^2+2s^2,\qquad B=t^2+2u^2. \tag{5}
\]

## 4. The shared coefficient forces coordinate alignment

From (5) and the definitions of \(m,n\),
\[
2m=A+B-2\alpha=(r-t)^2+2(s+u)^2,
\]
\[
2n=A+B+2\alpha=(r+t)^2+2(s-u)^2.
\]
As \(r,t\) are odd, the elements
\[
\mu=(s+u)+\frac{r-t}{2}\sqrt{-2},\qquad
\nu=(s-u)+\frac{r+t}{2}\sqrt{-2}
\]
belong to \(\mathcal O\), with
\[
N(\mu)=m,\qquad N(\nu)=n.
\]
Their product is
\[
\mu\nu=-d+(rs+tu)\sqrt{-2}.
\]
Taking norms and using (2),
\[
d^2+2(rs+tu)^2=mn=d^2+2h^2.
\]
Therefore
\[
(rs+tu)^2=h^2.
\]
Using \(h=ru+st\), this becomes
\[
\bigl((r-t)(s-u)\bigr)\bigl((r+t)(s+u)\bigr)=0.
\]
Hence at least one of the following four exact alternatives holds:
\[
\boxed{r=t,\quad r=-t,\quad s=u,\quad s=-u.} \tag{6}
\]

## 5. Consequence: one of \(m,n\) is a square or twice a square

The four alternatives give:

- If \(r=t\), then \(m=(s+u)^2\).
- If \(r=-t\), then \(n=(s-u)^2\).
- If \(s=u\), then \(n=(r+t)^2/2=2((r+t)/2)^2\).
- If \(s=-u\), then \(m=(r-t)^2/2=2((r-t)/2)^2\).

Thus every hypothetical primitive perfect cuboid in this parity normalization satisfies
\[
\boxed{\text{at least one of }m=b+c,\ n=b+c+2\alpha
\text{ is a square or twice a square.}} \tag{7}
\]

This is a genuine consequence of the *shared imaginary coefficient* in the two linked norms. It does not follow from applying unique factorization independently to the two norm identities.

## 6. What remains open

The four branches in (6) have not been eliminated. In particular, the primitive condition gives only \(\gcd(\alpha,b,c)=1\), not \(\gcd(b,c)=1\) or pairwise coprimality of \(\alpha,b,c,h\). The square/twice-square alternative (7) is a necessary reduction, not a contradiction. The next task is to combine each branch with all three edge-square conditions while retaining the possible common factors.

**No descent or proof of nonexistence is claimed.**
