# M-188: odd-edge gcds and common-hypotenuse scales

**Date:** 2026-12-12 (Idaho time)  
**Scope:** every hypothetical primitive integer perfect cuboid.  
**Status:** exact gcd theorem and cross-parametrization bridge; no nonexistence conclusion.

## 1. Primitive odd-edge skeleton

A primitive perfect cuboid has exactly one odd edge. Write its edges as
\[
a,\quad 2gb,\quad 2gc,
\]
where
\[
b^2+c^2=k^2,\qquad \gcd(b,c)=\gcd(b,k)=\gcd(c,k)=1,
\]
and \(g=\gcd(B,C)\) has been absorbed into \(B=gb,C=gc\). Primitivity gives
\[
\gcd(a,g)=1.
\]
Let
\[
V^2=a^2+4g^2b^2,\qquad
W^2=a^2+4g^2c^2,\qquad
D^2=a^2+4g^2k^2.
\]
The three common-hypotenuse triples are
\[
(2gb,W,D),\qquad(2gc,V,D),\qquad(a,2gk,D).
\]

Define the odd-edge gcds
\[
d_b=\gcd(a,b),\qquad d_c=\gcd(a,c),\qquad d_k=\gcd(a,k),
\]
and the common-hypotenuse scale factors
\[
H_b=\gcd(D,2gb),\qquad
H_c=\gcd(D,2gc),\qquad
H_a=\gcd(D,a).
\]

## 2. Exact bridge theorem

For every such primitive cuboid,
\[
\boxed{H_a=d_k.}
\tag{M188.1}
\]
Moreover,
\[
\boxed{\gcd(d_b,D)=\gcd(d_c,D)=1,}
\tag{M188.2}
\]
and the five integers
\[
\boxed{d_b,\ d_c,\ H_b,\ H_c,\ H_a}
\]
are pairwise coprime. They satisfy
\[
d_bH_b\mid b,\qquad d_cH_c\mid c,\qquad H_a=d_k\mid k,
\tag{M188.3}
\]
as well as
\[
d_bd_cH_a\mid a,\qquad H_bH_cH_a\mid D.
\tag{M188.4}
\]

### Proof

First, \(\gcd(D,g)=1\): if a prime \(p\mid D,g\), then
\[
D^2=a^2+4g^2k^2\equiv a^2\pmod p,
\]
so \(p\mid a\), contradicting \(\gcd(a,g)=1\). Since \(D\) is odd, this gives
\[
H_b=\gcd(D,b),\qquad H_c=\gcd(D,c).
\]
In particular, \(H_b\mid b\) and \(H_c\mid c\).

To prove \(H_a=d_k\), fix an odd prime \(p\), and put
\[
\alpha=v_p(a),\qquad \kappa=v_p(k).
\]
Because \(p\nmid g\),
\[
D^2=a^2+4g^2k^2.
\]
If \(\alpha\ne\kappa\), the two summands have unequal valuations, whence
\[
v_p(D)=\min(\alpha,\kappa).
\]
If \(\alpha=\kappa\), then \(v_p(D)\geq\alpha\). In both cases,
\[
\min(v_p(D),v_p(a))=\min(\alpha,\kappa).
\]
There is no 2-primary contribution because \(a,D\) are odd. Thus
\[
v_p(\gcd(D,a))=v_p(\gcd(a,k))
\]
for every prime, proving (M188.1).

Next, if an odd prime \(p\) divided \(d_b\) and \(D\), it would divide \(a,b,D\). The identity
\[
D^2-a^2=4g^2k^2
\]
and \(p\nmid g\) would force \(p\mid k\), contradicting \(\gcd(b,k)=1\). Hence \(\gcd(d_b,D)=1\); the proof for \(d_c\) is identical. This proves (M188.2).

The three \(d\)'s are pairwise coprime because \(b,c,k\) are pairwise coprime. The three \(H\)'s are pairwise coprime because
\[
H_b\mid b,\qquad H_c\mid c,\qquad H_a=d_k\mid k.
\]
Finally, \(d_b,d_c\) are both coprime to \(D\), while every \(H\) divides \(D\). Thus \(d_b,d_c\) are coprime to all three \(H\)'s. This proves the five-way pairwise coprimality. The divisibilities in (M188.3) follow from the definitions, and (M188.4) follows because the displayed factors are pairwise coprime divisors of \(a\) and \(D\), respectively. \(\square\)

A useful support corollary is that, for every prime \(p\mid k\),
\[
p\mid a\quad\Longleftrightarrow\quad p\mid D,
\]
which follows immediately from \(D^2\equiv a^2\pmod p\). The equality \(H_a=d_k\) strengthens this support equivalence to an exact gcd identity, including all prime-power exponents.

There is a complementary routing statement for all three odd-edge gcds:
\[
\boxed{
d_b\mid V,\quad d_c\mid W,\quad d_k\mid D,
\qquad
\gcd(d_b,WD)=\gcd(d_c,VD)=\gcd(d_k,VW)=1.
}
\tag{M188.7}
\]
The divisibilities follow by squaring: for example, \(d_b^2\mid a^2+4g^2b^2=V^2\), hence \(d_b\mid V\). For the coprimalities, if an odd prime divided \(d_b\) and \(W\), then it would divide \(a,W\), while \(W^2=a^2+4g^2c^2\) and \(p\nmid gc\) make this impossible modulo \(p\); the case with \(D\) is (M188.2). The other two cases follow cyclically, using pairwise coprimality of \(b,c,k\).

Thus a prime shared by \(a\) and \(b\) occurs in the face diagonal \(V\) but in neither \(W\) nor \(D\); a prime shared by \(a,c\) occurs only in \(W\); and a prime shared by \(a,k\) occurs only in \(D\). This is an exact allocation of the odd-edge gcd supports among the three diagonal lengths.

## 3. How the two Euclidean parametrizations meet

The odd-edge triples
\[
(a,2gb,V),\quad(a,2gc,W),\quad(a,2gk,D)
\]
have respective gcd scales \(d_b,d_c,d_k\). The common-hypotenuse triples
\[
(2gb,W,D),\quad(2gc,V,D),\quad(a,2gk,D)
\]
have respective scales \(H_b,H_c,H_a\). M-188.1 says that the third scale is literally the same in both parametrizations:
\[
d_k=H_a.
\]
The other two odd-edge scales are coprime to the entire common hypotenuse \(D\), hence to all three common-hypotenuse scales.

Consequently, if the three odd-edge Euclidean pairs are denoted \((r,s),(p,q),(m,n)\), then
\[
\begin{aligned}
a/d_b&=r^2-s^2,& gb/d_b&=rs,\\
a/d_c&=p^2-q^2,& gc/d_c&=pq,\\
a/H_a&=m^2-n^2,& gk/H_a&=mn.
\end{aligned}
\]
The third line is simultaneously the third common-hypotenuse Euclidean parametrization. This identifies exactly where the two gcd architectures overlap.

Writing
\[
\ell=\frac{a}{d_bd_cH_a}\in\mathbb Z_{>0},
\]
the three odd-leg difference equations become
\[
\boxed{
r^2-s^2=d_cH_a\ell,\qquad
p^2-q^2=d_bH_a\ell,\qquad
m^2-n^2=d_bd_c\ell.
}
\tag{M188.5}
\]
The products and the primitive Pythagorean identity for \((b,c,k)\) give the simultaneous cross-equation
\[
\boxed{(d_brs)^2+(d_cpq)^2=(H_amn)^2.}
\tag{M188.6}
\]
Indeed, \(d_brs=gb\), \(d_cpq=gc\), and \(H_amn=gk\). These equations are the concrete coupled system to test next; by themselves they are still equivalent to the three shared-odd-leg triples and \(b^2+c^2=k^2\).

## 4. Audit of the equal-sum factor-pair route

Set
\[
X_-=(D-W)/2,\quad X_+=(D+W)/2,\qquad
Y_-=(D-V)/2,\quad Y_+=(D+V)/2.
\]
Then
\[
X_-+X_+=Y_-+Y_+=D,
\]
and
\[
X_-X_+=g^2b^2,\qquad Y_-Y_+=g^2c^2.
\]
These are not an independent new system. For example, if the primitive reduction of \((2gb,W,D)\) is parametrized by \((m_1,n_1)\), then
\[
D/H_b=m_1^2+n_1^2,\quad
W/H_b=m_1^2-n_1^2,\quad
2gb/H_b=2m_1n_1,
\]
so
\[
X_-=H_bn_1^2,\qquad X_+=H_bm_1^2.
\]
The analogous formulas hold for \(Y_-,Y_+\) using \(H_c\). Thus the squarefree factors of the two pairs are just the squarefree parts of the already-existing common-hypotenuse scales. This factor-pair reformulation supplies no additional obstruction by itself.

For completeness, the correct consequence of the equal-sum identities and
\(V^2+W^2=D^2+a^2\) is
\[
\boxed{a^2=D^2-4(X_-X_++Y_-Y_+).}
\]
A tempting cross-product expression in \(X_\pm,Y_\pm\) is not equivalent and must not be used.

## 5. Research value and next target

M-188 is a genuine cross-parametrization theorem: it pins down the third odd-edge gcd as the third common-hypotenuse scale, and proves that the other two odd-edge gcds lie wholly outside \(D\). It does **not** force any of the five pairwise-coprime factors to be 1, bound their sizes, or yield a contradiction.

The next worthwhile test is to feed the five-way coprimality and the exact identity \(d_k=H_a\) into the three odd-edge Euclidean equations and the three common-hypotenuse Euclidean equations simultaneously. The specific unresolved issue is whether the two parameter pairs attached to the same face diagonals \(V,W\), together with the shared third pair, force a nontrivial compatibility among \(d_b,d_c,H_b,H_c,H_a\) beyond the already-known primitive-triple equations.

**Novelty boundary:** the common-hypotenuse scale decomposition and its three Euclidean parametrizations are already in UNRESTRICTED_COMMON_HYPOTENUSE_REDUCTION_2026-12-09.md. M-188 adds the exact identification with the odd-edge gcds; it does not claim the underlying common-hypotenuse reduction as new.
