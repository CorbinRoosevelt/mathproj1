# Critical correction: product-only support split and normalized quotient

**Date:** 2026-12-09  
**Branch:** research/internet-update-2026-12-09  
**Status:** correction of an invalid support inference; corrected valuation structure proved below. No cuboid nonexistence result.

## 1. The error and a concrete diagnostic witness

The note PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md correctly proves the initial support-split lemma:
- for a prime dividing exactly one coordinate, \(v_p(s)\ge v_p(h)\);
- for a prime dividing exactly two coordinates, \(v_p(s)=0\);
- the equal-valuation bad-pair case is excluded.

A later section in that note incorrectly asserted that if \(p\) divides exactly one of \(x,y,z\), then all three factors of
\[
R=(x^2+y^2)(x^2-z^2)(y^2-z^2)
\]
are \(p\)-adic units. This is false: the other two coordinates can be units while their sum or difference of squares is divisible by \(p\).

For example,
\[
(x,y,z)=(355,331,325),\qquad p=13.
\]
The triple is odd, ordered, primitive, has \(y^2\ne xz\), has \(R=\kappa^2\) with \(\kappa=4\,349\,280\), and has \(Q>0\). The prime 13 divides \(z\) only, but
\[
v_{13}(x^2+y^2)=2,\qquad
v_{13}(x^2-z^2)=v_{13}(y^2-z^2)=0,
\]
so \(v_{13}(\kappa)=1=v_{13}(m)\), and \(13\mid h=\gcd(m,\kappa)\).
This is a counterexample to the factor-unit inference in the \(R\)-square candidate family, **not** a perfect cuboid: its branch value \(A^2=mS/(m-\kappa)\) is not a rational square.

The fetched finite audit script also found four one-coordinate instances with \(v_p(\kappa)\ge v_p(m)\) among its \(R\)-square, \(Q>0\) candidates up to \(x\le1500\):
\[
(355,331,325;13),\ (1081,589,551;29),\
(1273,1139,1039;17),\ (1447,1437,1307;3).
\]
This finite check is diagnostic only; the logical error is already established by the first witness.

## 2. Claims withdrawn

The invalid factor-unit inference was used to assert \(h_1=1\), then \(\gcd(h,s)=1\), \(\gcd(s,m)=1\), and the unnormalized common quotient
\[
t=(r^2+k)/s^2,\qquad Q=th^2.
\]
It was also used to claim
\[
h=\gcd(x,y)\gcd(x,z)\gcd(y,z),\quad
\operatorname{lcm}(x,y,z)=r^2,\quad
\operatorname{rad}(m)\mid r,\quad h^2\mid m,\quad
\gcd(Q,m)=h^2,
\]
and to define \(U=xz/h,V=yz/h,W=xy/h\).

**All of these claims are withdrawn in their old form.** In particular, do not use the old \(t\), the old \(Q=th^2\), or any downstream argument that assumes \(s\) is coprime to \(m\). The master-tuple conclusions \(q^2\mid z\) and \((g/s)^2\mid m\) are also withdrawn pending a new proof.

## 3. Correct support-split normalization

Keep the established product-only equations
\[
m=hr^2,\quad \kappa=hk,\quad
S=(r^2-k)s^2,\quad h^2(r^2+k)=s^2Q,
\]
with \(h=\gcd(m,\kappa)\), \(r^2=m/h\), \(0<k<r^2\), and \(\gcd(r,k)=1\).

Let \(h_1\) be the full prime-power part of \(h\) supported on primes dividing exactly one of \(x,y,z\), and put
\[
h_0=h/h_1.
\]
The initial support-split lemma gives
\[
\boxed{\gcd(h,s)=h_1,\qquad \gcd(s,m)=h_1.}
\]
The second equality follows prime by prime: at a one-coordinate prime, \(v_p(s)\ge v_p(h)\) and \(v_p(m)\ge v_p(h)\), so the gcd exponent is \(v_p(h)\); at a two-coordinate prime, \(v_p(s)=0\).

Set
\[
s_0=s/h_1.
\]
Then \(s_0\) is an integer and
\[
\boxed{\gcd(h_0,s_0)=1.}
\]

There is a useful exact refinement at a one-coordinate prime. Let \(a=v_p(m)>0\), \(b=v_p(\kappa)\). Since \(Q\) is a p-adic unit,
\[
v_p(s)=
\begin{cases}
b,&b<a,\\
a,&b>a,\\
a+\frac12v_p(r^2+k),&b=a.
\end{cases}
\]
In the last case \(r,k\) are p-adic units and \(h^2(r^2+k)=s^2Q\) forces \(v_p(r^2+k)\) to be even. Thus
\[
v_p(s_0)=
\begin{cases}
0,&b\ne a,\\
\frac12v_p(r^2+k),&b=a.
\end{cases}
\]
This identifies exactly where \(s_0\) can still have support on \(m\): only at one-coordinate primes with equal valuations \(v_p(\kappa)=v_p(m)\). More precisely,
\[
\gcd(s_0,m)=
\prod_{\substack{p\mid m,\ p\text{ divides exactly one of }x,y,z\\
v_p(\kappa)=v_p(m)}}
p^{\min\left(v_p(m),\,\frac12v_p(r^2+k)\right)}.
\]
Do not infer \(\gcd(s_0,m)=1\).

The correct normalized system is
\[
\boxed{
m=h_1h_0r^2,\quad
\kappa=h_1h_0k,\quad
S=(r^2-k)h_1^2s_0^2,\quad
h_0^2(r^2+k)=s_0^2Q.
}
\]
Since \(\gcd(h_0,s_0)=1\), we obtain \(s_0^2\mid r^2+k\). Define
\[
t=\frac{r^2+k}{s_0^2}\in\mathbb Z_{>0}.
\]
Then
\[
\boxed{r^2+k=ts_0^2,\qquad Q=th_0^2.}
\]

## 4. Further corrected consequences

### 4.1 The pairwise-gcd factor and LCM

The factor \(h_0\) is exactly
\[
\boxed{h_0=\gcd(x,y)\gcd(x,z)\gcd(y,z).}
\]
Indeed, a prime dividing exactly one coordinate contributes only to \(h_1\); a prime dividing exactly two coordinates with valuations \(a,b\) contributes \(\min(a,b)\) to \(h_0\), exactly its valuation in the unique pairwise gcd containing it. The three pairwise gcds are pairwise coprime.

Consequently
\[
\boxed{\operatorname{lcm}(x,y,z)=m/h_0=h_1r^2.}
\]
Also \(h_0^2\mid m\) and \(h_0\mid r^2\). The old identities with \(h\) in place of \(h_0\) are not justified.

### 4.2 Primitive difference-of-three-squares representation

Define
\[
U=xz/h_0,\qquad V=yz/h_0,\qquad W=xy/h_0.
\]
These are positive odd integers. The pairwise-gcd factorization shows they are integers and \(\gcd(U,V,W)=1\). Since \(Q=th_0^2\),
\[
\boxed{t=U^2+V^2-W^2,\qquad \gcd(t,UVW)=1.}
\]
Here \(\gcd(t,UVW)=1\) follows from \(\gcd(t,m)=1\), proved next, and the fact that the prime support of \(UVW\) is contained in that of \(m\).

### 4.3 Coprimality of the normalized quotient

For every prime \(p\mid m\), the support-split cases give:
- if \(p\) divides exactly one coordinate, then \(p\nmid Q\) and \(p\nmid h_0\);
- if \(p\) divides exactly two coordinates, then \(v_p(Q)=2v_p(h_0)\).

As \(Q=th_0^2\), both cases imply \(p\nmid t\). Hence
\[
\boxed{\gcd(t,m)=\gcd(t,r)=1.}
\]
From \(r^2+k=ts_0^2\) and \(\gcd(r,k)=1\), it follows that
\[
\boxed{\gcd(t,k)=\gcd(t,r^2-k)=\gcd(s_0,k)=1.}
\]
For the last identity, a prime dividing \(s_0,k\) would divide \(r\), contradicting \(\gcd(r,k)=1\).

Also
\[
\boxed{\gcd(r,s_0)=1.}
\]
Indeed, if \(p\mid s_0\) and \(p\nmid m\), then \(p\nmid r\) because \(r^2\mid m\). If \(p\mid s_0\) and \(p\mid m\), the exact one-coordinate formula above forces \(p\) to divide exactly one coordinate and \(v_p(\kappa)=v_p(m)\); hence \(v_p(h)=v_p(m)\) and \(v_p(r^2)=v_p(m)-v_p(h)=0\). Thus \(r,s_0,k\) are pairwise coprime:
\[
\boxed{\gcd(r,s_0)=\gcd(r,k)=\gcd(s_0,k)=1.}
\]
Since \(r,s_0\) are odd and \(16\mid k\),
\[
\boxed{t\equiv1\pmod8.}
\]

### 4.4 Shared-prime refinement

If \(p\mid\gcd(s_0,t)\), then \(p\nmid m\), \(p\) is odd, \(p^3\mid r^2+k\), and \(p\nmid rkh_0h_1\). Since \(p\mid s=h_1s_0\), the normalized equations give \(p\mid S,Q\). Modulo \(p\),
\[
z^2=x^2+y^2,\qquad (z^2-xy)(z^2+xy)=0.
\]
The resulting roots of \(u^2\pm u+1=0\) imply
\[
\boxed{p\mid\gcd(s_0,t)\Longrightarrow
p\equiv1\pmod3,\qquad \left(\frac{-k}{p}\right)=1.}
\]
Do not strengthen this to \(p\equiv1\pmod{12}\), or replace \((-k/p)=1\) by \((k/p)=1\) without an additional argument.

## 5. Corrected master-tuple crosswalk status

The direct Peschmann master-tuple formulas
\[
x=v(a-b)^2,\qquad y=u(m_0-n)^2,\qquad A=guv
\]
and the product-only identity \(A=rs\) remain valid, so
\[
rs=guv.
\]
However, the old inference \(s\mid g\) is not justified. Let
\[
\sigma=\prod_{p\nmid m}p^{v_p(s)}
\]
be the part of \(s\) supported outside \(m\). Since \(r^2\mid m\), \(u\mid y\), and \(v\mid x\), the identity \(rs=guv\) shows that \(\sigma\) is exactly the part of \(g\) supported outside \(m\). For \(p\mid\sigma\), one has \(p\nmid uv(a-b)(m_0-n)\) and \(p\mid U_1,U_2\), hence \(p\mid a+b,m_0+n\). Thus
\[
\boxed{\sigma\mid d_{++}:=\gcd(a+b,m_0+n),\qquad
\sigma\mid g_-,\qquad \sigma^2\mid L.}
\]
The direct cross-factor divisibilities
\[
d_{--}^2\mid\gcd(x,y),\qquad d_{+-}^2\mid y,\qquad d_{-+}^2\mid x
\]
remain valid. Put \(d_0=d_{--}d_{+-}d_{-+}\), so \(g/\sigma=d_0q_0\) and \(d_0,q_0\) are coprime. Then \(d_0^2\mid xy\).

The old stronger assertion \(q_0^2\mid z\) is not validly proved by the old argument. A corrected local estimate is
\[
\boxed{q_0^2\mid z s^2.}
\]
To see this, fix \(p^e\Vert q_0\), and write
\[
\alpha=v_p(a+b),\quad \gamma=v_p(m_0+n),\quad
e=\min(\alpha,\gamma),\quad M=\max(\alpha,\gamma),\quad d=|\alpha-\gamma|.
\]
The master tuple formulas give \(v_p(A)=M\), \(v_p(x)=\gamma-e\), and \(v_p(y)=\alpha-e\).

If \(d>0\) and \(p\mid z\), then exactly two coordinates are divisible by p, with valuations \(d,c=v_p(z)\). The equal-valuation case is either excluded as bad or gives \(v_p(A)=d/2<M\), impossible. In the unequal case the support-split lemma gives \(v_p(s)=0\), while \(m/h=r^2\) and \(A=rs\) give \(\max(d,c)/2=M\). Since \(d<M\), this forces \(c=2M\), so \(2e\le c\).

If \(d>0\) and \(p\nmid z\), exactly one of x,y is divisible by p, to exponent d. The one-coordinate valuation table and \(v_p(A)=M>d\) force \(v_p(\kappa)=d=v_p(m)\) and \(v_p(s)=M\). Hence \(2e\le2v_p(s)\).

If \(d=0\), x and y are p-units and p divides z only. Put \(c=v_p(z)\), \(b=v_p(\kappa)\). The one-coordinate valuation table, together with \(v_p(A)=e\), gives:
- if \(b<c\), then \(c+b=2e\) and \(c+2v_p(s)=2e+b\);
- if \(b>c\), then \(c=e\) and \(v_p(s)=c\);
- if \(b=c\), then \(v_p(s)=e\) and \(c\le e\).
In every case \(c+2v_p(s)\ge2e\).

The same case split gives the sharper support statement
\[
\boxed{q_0\mid z s_0.}
\]
Indeed, for \(d>0\), either \(p\mid z\) with \(v_p(z)=2M\), or \(p\nmid z\) with \(v_p(s_0)=e\). For \(d=0\), the three cases above give respectively \(v_p(z)=2e-b>e\), \(v_p(z)=e\), or \(v_p(z)+v_p(s_0)=e\).

The same calculation records the local allocation more precisely:
- If \(d>0\) and \(p\mid z\), then \(v_p(z)=2M\), \(v_p(s)=0\), and \(v_p(h_1)=0\).
- If \(d>0\) and \(p\nmid z\), then \(v_p(\kappa)=v_p(m)=d\), \(v_p(h_1)=d\), \(v_p(s)=M\), and \(v_p(s_0)=e\).
- If \(d=0\), put \(c=v_p(z)\), \(b=v_p(\kappa)\). Then:
  - \(b<c\): \(c+b=2e\), \(v_p(h_1)=v_p(s)=b\), \(v_p(s_0)=0\);
  - \(b>c\): \(c=e\), \(v_p(h_1)=v_p(s)=e\), \(v_p(s_0)=0\);
  - \(b=c\): \(v_p(s)=e\), \(v_p(h_1)=c\), \(v_p(s_0)=e-c\), with \(c\le e\).

Thus \(p^{2e}\mid z s^2\) for every p-power in q0, proving \(q_0^2\mid z s^2\). Combining with \(d_0^2\mid xy\) gives the corrected divisibility
\[
\boxed{(g/\sigma)^2\mid xyz\,s^2=m s^2.}
\]
This does not imply \((g/\sigma)^2\mid m\). The old conclusion \(q_0^2\mid z\) and \((g/s)^2\mid m\) remain withdrawn.

## 6. One-coordinate h_1 transfer through the master tuple

The direct master-tuple identities are
\[
x=v(a-b)^2,\qquad y=u(m_0-n)^2,\qquad A=guv,
\]
with \(u=U_1/g\), \(v=U_2/g\), \(\gcd(u,v)=1\), and \(A=rs\).

The one-coordinate part \(h_1\) has the precise placement
\[
\boxed{h_1=h_{1,x}h_{1,y}h_{1,z},\quad
h_{1,x}=\gcd(h_1,v),\quad h_{1,y}=\gcd(h_1,u),\quad h_{1,z}\mid d_{++}:=\gcd(a+b,m_0+n).}
\]
The three factors are pairwise coprime. Here \(h_{1,x}\) is supported on primes dividing x only, \(h_{1,y}\) on primes dividing y only, and \(h_{1,z}\) on primes dividing z only.

**For p dividing x only.** Since \(x(E+B)=A^2\), p divides A. Since p does not divide y, it does not divide u or \(m_0-n\).
- If \(p\nmid v\), then \(p\mid a-b\). As \(p\nmid u\), it follows that \(p\mid g\); and since \(p\nmid m_0-n\), one has \(p\mid m_0+n\). The valuations of \(a-b\) and \(m_0+n\) must then be equal (because \(p\nmid v\)), say \(\alpha\). Thus \(v_p(x)=2\alpha\), \(v_p(A)=\alpha\). The one-coordinate valuation table forces \(v_p(\kappa)=0\), so \(v_p(h_1)=0=v_p(v)\).
- If \(p\mid v\) but \(p\nmid g\), then \(p\nmid U_1\), \(p\mid m_0+n\), and \(v_p(x)=v_p(A)=v_p(v)\). The one-coordinate table gives \(v_p(h_1)=v_p(m)=v_p(v)\).
- If \(p\mid v\) and \(p\mid g\), then p divides \(U_1,U_2\), while \(p\nmid m_0-n\). If p divides \(a-b\), put \(\alpha=v_p(a-b)\), \(\gamma=v_p(m_0+n)\). The unit condition on u gives \(\alpha\le\gamma\), and
  \[
  v_p(x)=\alpha+\gamma,\quad v_p(A)=\gamma,\quad v_p(v)=\gamma-\alpha.
  \]
  The one-coordinate table forces \(v_p(\kappa)=\gamma-\alpha\), hence \(v_p(h_1)=v_p(v)\). If p divides \(a+b\) instead, the same calculation gives \(v_p(x)=\gamma-\alpha\), \(v_p(A)=\gamma\), and the table forces \(v_p(h_1)=\gamma-\alpha=v_p(v)\).
Thus \(v_p(h_1)=v_p(v)\) at every x-only prime.

**For p dividing y only.** The symmetric argument, using \(y(F+C)=A^2\) and \(y=u(m_0-n)^2\), gives \(v_p(h_1)=v_p(u)\).

**For p dividing z only.** Since \(z(D+G)=A^2\), p divides A. As p divides neither x nor y, it divides neither u nor v, so it must divide g. It divides \(U_1\) and \(U_2\) but neither \(a-b\) nor \(m_0-n\), hence it divides \(a+b\) and \(m_0+n\). The valuations of these two sums are equal to \(v_p(g)\), so \(v_p(d_{++})=v_p(g)\). The one-coordinate valuation table then gives \(v_p(h_1)\le v_p(g)\), hence \(h_{1,z}\mid d_{++}\). Since these primes divide m, they lie in the m-supported part \(q_0=d_{++}/\sigma\).

This proves the displayed factorization and, in particular, \(h_1\mid guv\). Since \(A=rs=guv\) and \(s=h_1s_0\), we obtain the corrected exact relation
\[
\boxed{r s_0=\frac{guv}{h_1}.}
\]
This replaces the old relation \(r=(g/s)uv\), which relied on the invalid assumption \(h_1=1\).

There is a useful fully integral form. Let \(\tau\) be the part of \(s_0\) supported on primes dividing \(m\), so \(s_0=\sigma\tau\), and write \(g=\sigma g_m\). Since \(g=d_0d_{++}=d_0\sigma q_0\), one has \(g_m=d_0q_0\). Cancelling \(\sigma\) in \(r s_0=guv/h_1\) gives
\[
\boxed{r\tau=\frac{d_0q_0uv}{h_1}
=d_0\left(\frac{q_0}{h_{1,z}}\right)
\left(\frac{u}{h_{1,y}}\right)
\left(\frac{v}{h_{1,x}}\right).}
\]
Every quotient on the right is an integer by the h1 placement just proved. This is an exact factorization; no pairwise-coprimality among its four displayed factors is asserted.

In fact the local table proves the stronger divisibility
\[
\boxed{\tau h_{1,z}\mid q_0.}
\]
For support, if \(p\mid\tau\), then p is a one-coordinate prime with \(v_p(\kappa)=v_p(m)\). In the x-only case, the case analysis in §6 forces p into \(d_{++}\): the \(p\nmid v\), \(p\mid v,\ p\nmid g\), and \(p\mid a-b\) subcases would force \(v_p(\kappa)\ne v_p(m)\); the remaining \(p\mid a+b,m_0+n\) subcase is \(d_{++}\). The y-only case is symmetric, and a z-only prime is already in \(d_{++}\). Thus \(\tau\) is supported on q0.

For exponents at \(p^e\Vert q_0\), the local table above gives \(v_p(\tau)+v_p(h_{1,z})\le e\): if \(d>0,p\nmid z\), then \(v_p(\tau)=e\) and \(h_{1,z}\) is p-unit; if \(d>0,p\mid z\), both are p-units; if \(d=0\), the three cases \(b<c,b>c,b=c\) give respectively \(0+b\le e\), \(0+e=e\), and \((e-c)+c=e\). Hence \(\tau h_{1,z}\mid q_0\).

Set
\[
s^\sharp=s_0h_{1,z}=\frac{s}{h_{1,x}h_{1,y}}=\sigma\tau h_{1,z}.
\]
Then \(s^\sharp\mid d_{++}=\sigma q_0\). In fact
\[
\boxed{s^\sharp=\gcd(s,d_{++}).}
\]
Prime by prime: outside m, \(\sigma\) is the full outside-m part of both s and d++; for \(p\mid m,d_{++}\), the local table gives \(v_p(s^\sharp)=\min(v_p(s),v_p(d_{++}))\); and for \(p\mid m,p\nmid d_{++}\), the x-only/y-only case analysis in §6 shows that the p-part of s is exactly canceled by \(h_{1,x}\) or \(h_{1,y}\), while two-coordinate primes have \(v_p(s)=0\) and z-only primes lie in d++.

Define
\[
q_1=\frac{d_{++}}{s^\sharp}=\frac{q_0}{\tau h_{1,z}}.
\]
The local table identifies this quotient exactly:
\[
\boxed{q_1=\gcd(r,d_{++}).}
\]
For \(d>0,p\mid z\), \(v_p(r)=M\ge e\); for \(d>0,p\nmid z\), \(v_p(r)=0\); for \(d=0\), the cases \(b<c,b>c,b=c\) give \(v_p(r)=e-b,0,0\), respectively. These are exactly the exponents of \(q_1\). Outside m, both \(q_1\) and \(\gcd(r,d_{++})\) are p-units.

The same local table proves
\[
\boxed{q_1^2\mid z.}
\]
For \(d>0,p\mid z\), \(v_p(q_1)=e\) and \(v_p(z)=2M\ge2e\); for \(d>0,p\nmid z\), \(q_1\) is p-unit; for \(d=0\), the only nontrivial case is \(b<c\), where \(v_p(q_1)=e-b\) and \(v_p(z)=2e-b\ge2(e-b)\).

Since every prime dividing \(d_{--}\) divides exactly x and y, the support-split lemma gives \(\gcd(s,d_{--})=1\). With \(g_-=d_{--}d_{++}\), this shows
\[
\boxed{s^\sharp=\gcd(s,d_{++})=\gcd(s,g_-).}
\]
Since \(g=d_0d_{++}=g_+d_{--}d_{++}\),
\[
\frac{g}{s^\sharp}=d_0q_1=g_+d_{--}q_1.
\]
The exact factorization of r is
\[
\boxed{r=d_0q_1\left(\frac{u}{h_{1,y}}\right)
\left(\frac{v}{h_{1,x}}\right).}

Since \(\gcd(r,g)=d_0q_1\), this is equivalently
\[
\boxed{\frac{r}{\gcd(r,g)}
=\frac{u}{h_{1,y}}\frac{v}{h_{1,x}}.}
\]
The two factors on the right are coprime, with \(u/h_{1,y}\mid y\), \(v/h_{1,x}\mid x\), and both dividing r.
\]
Thus \(d_0q_1\mid r\), and \(d_0^2\mid xy,\ q_1^2\mid z\) give the corrected square-divisor statement
\[
\boxed{\frac{g}{\gcd(s,g_-)}=\frac{g}{\gcd(s,d_{++})}\mid r,\qquad
\left(\frac{g}{\gcd(s,g_-)}\right)^2\mid\frac{m}{h}.}
\]
Equivalently, the primewise allocation can be written
\[
\boxed{d_{++}=\gcd(s,d_{++})\,\gcd(r,d_{++}),\qquad
\gcd(r,g)=\frac{g}{\gcd(s,g_-)}.}
\]
The two gcd factors in the product for \(d_{++}\) are not asserted to be coprime; at a prime with \(b<c\), both can carry positive valuation.
Here \(g_+\mid r\), \(d_{--}\mid r\), and \(g_-=d_{--}d_{++}\); the identity \(\gcd(s,g_-)=\gcd(s,d_{++})\) uses \(\gcd(s,d_{--})=1\). In particular,
\[
\boxed{g_-=\gcd(s,g_-)\,\gcd(r,g_-),\qquad
\gcd(r,g)=g_+\gcd(r,g_-).}
\]

This is the clean replacement for the withdrawn \((g/s)^2\mid m\) claim. Since \(d_0=d_{--}g_+\) with \(g_+=d_{+-}d_{-+}\), it also gives
\[
\boxed{d_{--}g_+q_1\mid r,\qquad
g_+\mid r,\qquad
\frac{g_-}{\gcd(s,g_-)}=d_{--}q_1\mid\frac{r}{g_+}.}
\]
## 7. Research status

The primary product-only valuation synthesis \(m/h=r^2\) and the initial support-split lemma remain intact. The corrected normalized quotient \(t\) is integral and coprime to \(m\), and \(r,s_0,k\) are pairwise coprime.

The one-coordinate contribution is now placed in the master tuple by
\[
h_1=h_{1,x}h_{1,y}h_{1,z},\quad
h_{1,x}=\gcd(h_1,v),\quad h_{1,y}=\gcd(h_1,u),\quad h_{1,z}\mid d_{++}.
\]
The corrected residual gcd identity is
\[
\gcd(r,g)=\frac{g}{\gcd(s,g_-)},\qquad
\left(\frac{g}{\gcd(s,g_-)}\right)^2\mid m/h.
\]
In particular \(g_+\mid r\), and \(q_1=\gcd(r,d_{++})\) satisfies \(q_1^2\mid z\).

This is not a contradiction to the existence of a perfect cuboid. The next primary target is to exploit these exact divisibilities together with the primitive representation \(t=U^2+V^2-W^2\) and the pairwise-coprime Peschmann factors. Do not restore any withdrawn claim such as \(h_1=1\), \(\gcd(s,m)=1\), or \((g/s)^2\mid m\).
## 8. Local exponent regression

A deterministic companion script, product_only_support_split_local_regression.py, checks the one-coordinate table, the \(d_{--},d_{+-},d_{-+},d_{++}\) local exponent cases, and the \(q_1=\gcd(r,d_{++})\) complementary-gcd exponent identity over small positive exponent ranges. The same assertions were executed in Python and passed. This is a regression guard against transcription or case-splitting errors, not a proof; the prime-by-prime arguments above are the proof.


## Cross-program links (second-generation)

Cross-program links: PRODUCT_ONLY_M1_SQUARE_VALUATION_SYNTHESIS_2026-12-09.md is the subsequent valuation consequence; CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md supplies physical gcd meanings of partial coordinates; ATOM_VISIBILITY_MATRIX_2026-12-09.md identifies the exact F2 information carried by those selectors. Preserve the explicit withdrawals here; do not revive claims from PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md that this correction supersedes.
