# M-200 — a quadratic twist activates nontrivial 2-primary Sha at the c=161/289 specialization

**Date:** 2026-12-13  
**Status:** exact algebraic identification plus PARI/GP 2-descent audit. This is a concrete twist-specific theorem attached to Peschmann's \(c=161/289\) specialization, not a general theorem about quadratic twists.

## Theorem

Let
\[
E_A':\quad y^2=x^3+\frac{289}{240}x^2-x-\frac{289}{240}
\]
be Peschmann's elliptic quotient at \(s=1/4\), which gives \(c=161/289\), the same (c)-value used for the repository's fixed \(s=4\) fibre. The auxiliary parameter \(V\) changes sign under (s\leftrightarrow1/s), so this note uses the exact \(s=1/4\) model from Peschmann's code. Let
\[
E_2:\quad y^2=x^3+\frac{431}{120}x^2+
\frac{279841}{57600}x
\]
be the rational 2-isogenous target obtained by quotienting \(E_A'\) at the rational 2-torsion point corresponding to \(x=49/240\) after translating one root to zero.

Then
\[
\operatorname{rank}E_A'(\mathbb Q)
=\operatorname{rank}E_2(\mathbb Q)=0,
\qquad
\Sha(E_A')[2]=\Sha(E_2)[2]=0.
\]
In particular neither curve has nonzero 2-primary Sha.

Now take the common quadratic twist by the squareclass \(15\) (represented by \(240\) or \(960\)). It gives the pair
\[
E:\quad y^2=x(x-49)(x-529),
\]
\[
J:\quad Y^2=X^3+3448X^2+4477456X.
\]
For this twisted pair,
\[
\boxed{\Sha(E)[2^\infty]\simeq(\mathbb Z/2\mathbb Z)^2}
\]
and
\[
\boxed{2\Sha(J)[4]=\Sha(J)[2]\simeq
(\mathbb Z/2\mathbb Z)^2.}
\]
Thus
\[
\Sha(J)\supseteq(\mathbb Z/4\mathbb Z)^2.
\]

The twist by \(15\) therefore changes the 2-primary Sha picture from trivial on both base curves to nontrivial on both twists, with different divisibility profiles on the two isogenous twists.

## 1. Exact identification of the base Peschmann model

At \(s=1/4\),
\[
c=\frac{s^4-6s^2+1}{(1+s^2)^2}=\frac{161}{289},
\qquad
V=\frac{8s(1-s^2)}{(1+s^2)^2}=\frac{480}{289}.
\]
Peschmann's quotient
\[
y^2=x^3+\frac{2}{V}x^2-x-\frac{2}{V}
\]
is therefore
\[
y^2=x^3+\frac{289}{240}x^2-x-\frac{289}{240}.
\]
Translate \(X=x+289/240\). The equation becomes
\[
y^2=X\left(X-\frac{49}{240}\right)
       \left(X-\frac{529}{240}\right).
\tag{1}
\]

The point \(X=49/240\) is rational 2-torsion. Translate this root to zero by putting \(u=X-49/240\). Equation (1) becomes
\[
y^2=u\left(u+\frac{49}{240}\right)(u-2)
=u^3-\frac{431}{240}u^2-\frac{49}{120}u.
\]
For \(y^2=x^3+A x^2+B x\), the standard 2-isogeny with kernel \((0,0)\) has target
\[
y^2=x^3-2A x^2+(A^2-4B)x.
\]
Here \(A=-431/240\), \(B=-49/120\), so the target is exactly \(E_2\) in the theorem.

## 2. The common quadratic twist

For a model \(y^2=x^3+A x^2+B x\), use the convention that its quadratic twist by \(d\) is
\[
y^2=x^3+dA x^2+d^2B x.
\]

For \(E_A'\), after translating as in (1), the coefficients are
\[
A=-\frac{578}{240},\qquad B=\frac{25921}{240^2}.
\]
Twisting by \(d=240\) gives
\[
y^2=x^3-578x^2+25921x
=x(x-49)(x-529),
\]
which is \(E\).

For \(E_2\), twisting by \(d=960=4\cdot240\) gives
\[
y^2=x^3+3448x^2+4477456x,
\]
which is \(J\). Since \(960/240=4\) is a square, both are twists by the same squareclass \(15\).

The curve \(E\) is the \(E_A''\) rank-zero factor in the repository's fixed-\(s=4\) genus-five decomposition. Thus the same-\(j\) relationship between the two genus-three elliptic quotients \(E_A'\) and \(E_A''\), recorded in the project's Klein-four quotient note, is sharpened here to an exact quadratic-twist identification by squareclass \(15\). This is an explicit model calculation, not merely a \(j\)-invariant match.

## 3. Exact descent invariants

The successful PARI/GP audit gives
\[
\begin{aligned}
\operatorname{ellrank}(E_A')&=[0,0,0,[]],\\
\operatorname{ellrank}(E_2)&=[0,0,0,[]],\\
\operatorname{ellrank}(E)&=[0,0,2,[]],\\
\operatorname{ellrank}(J)&=[0,2,0,[]].
\end{aligned}
\]
The first two entries are exact rank bounds. The third entry is PARI's
\[
s=\dim_{\mathbb F_2}\bigl(\Sha[2]/2\Sha[4]\bigr).
\]
The identities \(r_2=C-T-s\) and \(C=T+R+S\), where \(T=\dim E(\mathbb Q)[2]\), \(R=\operatorname{rank}E(\mathbb Q)\), and \(S=\dim\Sha[2]\), imply \(S=r_2+s-R\).

For the base pair:
- \(E_A'\) has three rational 2-torsion points, so \(T=2\); \(R=r_2=s=0\), hence \(S=0\).
- \(E_2\) has only one rational 2-torsion point, so \(T=1\); \(R=r_2=s=0\), hence \(S=0\).

For the twist pair:
- \(E\) has \(T=2\), \(R=0\), \(r_2=0\), \(s=2\), hence \(S=2\) and \(2\Sha(E)[4]=0\).
- \(J\) has \(T=1\), \(R=0\) by isogeny, \(r_2=2\), \(s=0\), hence \(S=2\) and \(2\Sha(J)[4]=\Sha(J)[2]\).

These are unconditional 2-descent conclusions; no BSD or GRH assumption is used. The order-four subgroup on \(J\) follows by lifting a basis of \(\Sha(J)[2]\) through multiplication by 2.

## 4. Literature boundary and relationship to the project

Peschmann's *Quartic reductions and elliptic obstructions for perfect Euler bricks* (arXiv:2604.09328) already supplies the genus-three family, its elliptic quotients, and the \(E_A'\) model. His rank-scan code includes the \(s=1/4\) specialization but records rank bounds, not the Sha filtration calculated here. The new content is the exact common twist by \(15\), its 2-isogenous target, and the contrasting Sha[2] divisibility profiles.

Peschmann's later *A torsion-intersection proof ... on 1,072 explicit master-tuple fibers* (arXiv:2604.28072) eliminates 1,072 of the 2,040 admissible \((m,n)\)-fibers with \(\max(m,n)\le100\). Ricky Cipollini's *Elimination of René Peschmann's 968 Remaining Hard Fibers ...* (arXiv:2609.14526) eliminates the complementary 968. Together these prove nonexistence on every one of those 2,040 bounded fibers, but do not prove the global perfect-cuboid conjecture because \(m\) is not globally bounded by 100.

The M-191 result in this repository is complementary in parameter direction: it classifies the entire genus-five curve at the fixed ratio \(s=4\), while the 2,040-fiber literature fixes \((m,n)\) and allows the other Pythagorean parameter pair to vary. It is not a substitute for the global theorem.

The result here is an elliptic/Sha arithmetic statement. It does not by itself eliminate additional perfect-cuboid fibers or prove the global conjecture.

## 5. Reproducibility

The PARI/GP script scripts/peschmann_s4_eadoubleprime_pari.gp computes all four ellrank outputs, checks the two j-invariant matches, and prints the derived Sha[2] dimensions. Successful GitHub Actions audit:
https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49180268361

Relevant references:
- Peschmann, arXiv:2604.09328: https://arxiv.org/abs/2604.09328
- Peschmann, arXiv:2604.28072: https://arxiv.org/abs/2604.28072
- Cipollini, arXiv:2609.14526: https://arxiv.org/abs/2609.14526
- PARI/GP ellrank documentation: https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank
- Companion code: https://github.com/renpe/euler-brick-obstructions
- M-199: [isogenous Sha divisibility profiles](M199_ISOGENOUS_SHA_2_DIVISIBILITY_PROFILES_2026-12-13.md)
