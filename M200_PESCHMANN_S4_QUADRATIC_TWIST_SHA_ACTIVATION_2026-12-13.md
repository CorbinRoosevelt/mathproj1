# M-200 — the negative twist of Peschmann's s=4 quotient has nontrivial 2-primary Sha

**Date:** 2026-12-13  
**Status:** exact birational model, exact 2-isogeny, and PARI/GP rank/2-descent certificates. This is a concrete twist-specific theorem, not a general theorem about quadratic twists.

## Theorem

At the reciprocal representative (s'=1/4) (corresponding to (s=4) under (s\mapsto1/s), with (c(s)=c(1/s))), so (c=161/289), Peschmann's quartic quotient
\[
\mathcal E_A':\quad u^2=\eta^4-4\eta^2+\frac{230400}{83521}
\]
has Jacobian
\[
F_1:\quad y^2=x\left(x+\frac{196}{289}\right)
                 \left(x+\frac{2116}{289}\right).
\]
A rational 2-isogeny from \(F_1\), using the rational 2-torsion root \(-196/289\), has target
\[
F_2:\quad y^2=x^3-\frac{3448}{289}x^2
                    +\frac{4477456}{83521}x.
\]

Both curves have Mordell–Weil rank exactly one and **no nonzero 2-primary Sha classes**:
\[
\operatorname{rank}F_1(\mathbb Q)
=\operatorname{rank}F_2(\mathbb Q)=1,
\qquad
\boxed{\Sha(F_1)[2^\infty]=\Sha(F_2)[2^\infty]=0.}
\]

Their common quadratic twist by \(-1\) is the M-199 pair:
\[
E:\quad y^2=x(x-49)(x-529),
\]
\[
J:\quad Y^2=X^3+3448X^2+4477456X.
\]
For that twist,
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

So, in this explicit isogeny pair, twisting by \(-1\) changes rank one to rank zero and creates nontrivial 2-primary Sha with different divisibility profiles on the two isogenous curves.

## 1. Deriving the actual Jacobian of the paper's quartic quotient

For the reciprocal representative (s'=1/4) of the paper's (s=4) parameter, the family parameter is
\[
c=\frac{161}{289},\qquad A=2-4c^2,
\qquad A+2=\frac{230400}{83521}.
\]
The paper's quotient is
\[
u^2=\eta^4-4\eta^2+(A+2).
\]
Set
\[
z=u+\eta^2,\qquad X=2z-4,\qquad Y=2\eta X.
\]
Substitution gives
\[
Y^2=X\bigl((X+4)^2-4(A+2)\bigr).
\]
Since \(2\sqrt{A+2}=960/289\), the cubic factors as
\[
Y^2=X\left(X+\frac{196}{289}\right)
       \left(X+\frac{2116}{289}\right),
\]
which is \(F_1\). This is a birational transformation over \(\mathbb Q\), so it identifies the Jacobian model, not just its \(j\)-invariant.

For the 2-isogeny, translate the root \(-196/289\) to zero. The source becomes
\[
y^2=x^3+\frac{1724}{289}x^2-\frac{376320}{83521}x.
\]
The standard 2-isogeny formula gives the target \(F_2\) displayed above.

## 2. The exact \(-1\)-twist relationship

The \(-1\)-twist of \(E\) is
\[
E^{(-1)}:\quad y^2=x^3+578x^2+25921x.
\]
The change of scale with \(u^2=289/4\) identifies \(F_1\) with \(E^{(-1)}\).

Similarly, the \(-1\)-twist of \(J\) is
\[
J^{(-1)}:\quad y^2=x^3-3448x^2+4477456x.
\]
Scaling \(x\) by \(289=17^2\) identifies \(F_2\) with \(J^{(-1)}\).

Thus M-199's \(E,J\) pair is exactly the common \(-1\)-twist of the actual quartic-quotient Jacobian pair \(F_1,F_2\). PARI's exact database identification gives \(F_1=38640\mathrm{cf}4\), \(F_2=38640\mathrm{cf}5\), \(E=4830\mathrm{bh}3\), and \(J=4830\mathrm{bh}6\). Thus the untwisted pair lies in isogeny class 38640.cf and its common \(-1\)-twist lies in 4830.bh.

## 3. Exact descent data

The successful PARI/GP audit returns
\[
\begin{aligned}
\operatorname{ellrank}(F_1)&=[1,1,0,[[-4,1920/289]]],\\
\operatorname{ellrank}(F_2)&=[1,1,0,[[4,2704/289]]],\\
\operatorname{ellrank}(E)&=[0,0,2,[]],\\
\operatorname{ellrank}(J)&=[0,2,0,[]].
\end{aligned}
\]
The first two entries prove exact ranks. The third entry is
\[
s=\dim_{\mathbb F_2}\bigl(\Sha[2]/2\Sha[4]\bigr).
\]
For the actual quotient pair, \(T_1=2,T_2=1\), \(R=1\), \(r_2=1\), and \(s=0\) on both curves. Hence \(S=\dim\Sha[2]=r_2+s-R=0\). Any nonzero element of 2-power order has a nonzero multiple of order two, so this proves \(\Sha(F_i)[2^\infty]=0\) for both curves, without assuming finiteness of Sha.

For the M-199 twist pair, \(T_E=2,T_J=1\), \(R=0\), and the descent outputs give:
\[
\dim\Sha(E)[2]=2,\quad 2\Sha(E)[4]=0,
\]
\[
\dim\Sha(J)[2]=2,\quad 2\Sha(J)[4]=\Sha(J)[2].
\]
The order-four subgroup on \(J\) follows by lifting a basis of \(\Sha(J)[2]\) through multiplication by 2.

The returned rank-one points displayed by PARI are
\[
P_1=(-4,1920/289)\in F_1(\mathbb Q),\qquad
P_2=(4,2704/289)\in F_2(\mathbb Q).
\]

## 4. Literature boundary

Peschmann's Paper 1 gives the genus-three curve and the quartic quotient \(\mathcal E_A'\). The explicit birational transformation above reconstructs its actual Jacobian and corrects a model-identification issue in the companion rank-scan script; see M-201 for the exact discrepancy. M-202 further proves that the actual (E_A') family has generic rank at least one via a non-torsion rational section. The paper itself describes its rank scan as computational evidence, not as an unconditional nonexistence theorem. More generally, the existence of quadratic twists with changed Mordell–Weil rank or 2-Selmer rank is classical and is studied systematically by Mazur–Rubin; this note claims only the exact arithmetic of this particular quotient pair and its \(-1\)-twist, not a new general twist phenomenon.

The result here is an elliptic/Sha arithmetic statement at one specialization. It does not eliminate further perfect-cuboid fibers or prove the global conjecture.

## 5. Reproducibility

The PARI/GP script scripts/peschmann_s4_eadoubleprime_pari.gp computes the actual quartic Jacobian and target, the companion-code twist, and the M-199 pair. Successful GitHub Actions audit (including the explicit Sha[2] dimension calculations and Cremona/LMFDB identifications):
https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49184008505

Relevant references:
- Peschmann, arXiv:2604.09328: https://arxiv.org/abs/2604.09328
- B. Mazur and K. Rubin, *Ranks of twists of elliptic curves and Hilbert's tenth problem*, Invent. Math. 181 (2010), 541–575: https://link.springer.com/article/10.1007/s00222-010-0252-0
- PARI/GP ellrank documentation: https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank
- PARI/GP ellidentify documentation: https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellidentify
- Companion code: https://github.com/renpe/euler-brick-obstructions
- M-199: [isogenous Sha divisibility profiles](M199_ISOGENOUS_SHA_2_DIVISIBILITY_PROFILES_2026-12-13.md)
- M-201: [companion-code model discrepancy](M201_PESCHMANN_EAP_COMPANION_MODEL_TWIST_DISCREPANCY_2026-12-13.md)
