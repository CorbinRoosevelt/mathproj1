# M-210: no nondegenerate rational section of Peschmann's genus-three curve

Date: 2026-12-13

Status: generic-section theorem. It combines M-209 with an independent torsion-completeness argument by good specialization, finite-field reduction, and the 2-descent halving criterion. It is not a statement about all rational points on every specialized fibre.

## Theorem

Let
\[
c(s)=\frac{s^4-6s^2+1}{(1+s^2)^2},\qquad
A(s)=2-4c(s)^2,
\]
and
\[
C_A:\quad w^2=\lambda^8+A(s)\lambda^4+1
\]
over \(\mathbb Q(s)\). Then \(C_A\) has no nondegenerate \(\mathbb Q(s)\)-rational point.

Here “nondegenerate” means \(\lambda\ne0,\pm1\), as in Peschmann's reduction.

## Proof

Peschmann's quotient map identifies a nondegenerate point on \(C_A\) with a point \(P\in E_A(\mathbb Q(s))\) for which
\[
f(P)=\frac{2y(P)}{(x(P)-2)(x(P)+2)}
\]
is a nonzero rational square different from \(1\), where
\[
E_A:\quad y^2=(x+A)(x-2)(x+2).
\]
This is Peschmann's Corollary 5.2.

By M-209,
\[
\operatorname{rank}E_A(\overline{\mathbb Q}(s))=0.
\]
Thus \(E_A(\mathbb Q(s))\) is its finite torsion subgroup. We determine that subgroup independently.

### 1. An upper bound of 16 for the rational torsion

Specialize at \(s=2\). Then
\[
A(2)=\frac{1054}{625},
\]
and the specialized curve is
\[
E_2:\quad y^2=x^3+\frac{1054}{625}x^2-4x-\frac{4216}{625}.
\]
This is a good fibre. The specialization map on torsion
\[
E_A(\mathbb Q(s))_{\rm tors}\longrightarrow E_2(\mathbb Q)_{\rm tors}
\]
is injective: its kernel lies in the formal group at the good place \(s=2\), and the formal group over the characteristic-zero local field \(\mathbb Q((s-2))\) has no nonzero torsion.

The reductions of \(E_2\) at \(p=11\) and \(p=13\) are good and satisfy
\[
\#E_2(\mathbb F_{11})=\#E_2(\mathbb F_{13})=16.
\]
For each prime \(\ell\), choose one of \(p=11,13\) different from \(\ell\). The prime-to-\(p\) reduction injection then bounds the \(\ell\)-primary torsion by the \(\ell\)-part of \(16\). Hence
\[
\#E_A(\mathbb Q(s))_{\rm tors}\mid16.
\]
The companion audit also checks four independent good specializations \(s=2,4,5,6\); each gives the same upper bound.

### 2. A subgroup of order eight

Put
\[
k(s)=\frac{4s(1-s^2)}{(1+s^2)^2};
\qquad 1-c(s)^2=k(s)^2.
\]
The four rational points
\[
P_\pm=(2+4k,\ \pm8k(1+k)),\qquad
Q_\pm=(2-4k,\ \pm8k(1-k))
\]
lie on \(E_A\), and direct duplication gives
\[
2P_\pm=2Q_\pm=T_2=(2,0).
\]
The other nonzero 2-torsion points are
\[
T_1=(-A,0),\qquad T_3=(-2,0).
\]
At \(s=2\), \(k=-24/25\), \(A=1054/625\), and
\[
P_+=\left(-\frac{46}{25},-\frac{192}{625}\right).
\]
Since \(T_1\ne T_2\), the point \(P_+\) and \(T_1\) generate a subgroup
\[
\mathbb Z/4\mathbb Z\times\mathbb Z/2\mathbb Z
\]
of order eight. Thus the rational torsion has order either eight or sixteen.

### 3. Exclude order sixteen

For a curve \(y^2=(x-e_1)(x-e_2)(x-e_3)\) with full rational 2-torsion, the standard 2-descent halving criterion says:
- a 2-torsion point \((e_i,0)\) is divisible by \(2\) only if both \(e_i-e_j\) and \(e_i-e_k\) are squares;
- a non-2-torsion point \(R=(x_R,y_R)\) is divisible by \(2\) only if each \(x_R-e_i\) is a square.

Here the roots are \(-A,2,-2\). Since \(A+2=4k^2\), the two differences for \(T_2=(2,0)\) are
\[
2-(-A)=4k^2,\qquad 2-(-2)=4,
\]
both squares. For \(T_1=(-A,0)\), one difference is
\[
-A-2=-4k^2,
\]
and for \(T_3=(-2,0)\), one difference is
\[
-2-2=-4.
\]
Neither is a square in \(\mathbb Q(s)\), since \(-1\) is not a square there. Therefore \(T_2\) is the unique nonzero 2-torsion point divisible by \(2\).

Next, for each of the four order-four points displayed above, the coordinate difference \(x_R-2\) is either \(4k\) or \(-4k\). The rational function \(k(s)\) has a zero of order one at \(s=0\), so neither \(4k\) nor \(-4k\) is a square in \(\mathbb Q(s)\). Hence none of the order-four points is divisible by \(2\), and there is no rational point of order eight.

The torsion has order at most sixteen and contains \(\mathbb Z/4\times\mathbb Z/2\). If its order were sixteen, its 2-rank-two structure would have to be either \(\mathbb Z/8\times\mathbb Z/2\) or \(\mathbb Z/4\times\mathbb Z/4\). The first has a point of order eight, which has just been excluded. The second makes all three nonzero 2-torsion points divisible by \(2\), contrary to the unique-divisible-point calculation. Therefore
\[
E_A(\mathbb Q(s))_{\rm tors}\cong
\mathbb Z/4\mathbb Z\times\mathbb Z/2\mathbb Z.
\]
This agrees with the generic torsion structure recorded by Peschmann in Remark 4.3.

### 4. Evaluate the square-lifting function on all eight points

For the four order-four points, direct substitution gives
\[
f(P_+)=1,\quad f(P_-)=-1,\quad
f(Q_+)=-1,\quad f(Q_-)=1.
\]
Thus none has \(f(P)\) a nonzero rational square different from \(1\).

The divisor of \(f\) is
\[
\operatorname{div}(f)=(T_1)-(T_2)-(T_3)+(O).
\]
Consequently \(f\) vanishes at \(T_1,O\), and has poles at \(T_2,T_3\). These four points cannot satisfy the nonzero finite square condition either.

All rational points of \(E_A(\mathbb Q(s))\) have now been checked. By Peschmann's Corollary 5.2, \(C_A(\mathbb Q(s))\) has no nondegenerate point. ∎

## Scope and caveats

1. This excludes rational sections over the parameter function field \(\mathbb Q(s)\).
2. It does **not** exclude an isolated nondegenerate rational point on a specialized fibre \(C_{A(s_0)}\), since such a point need not extend to a section.
3. The generic rank-zero input is M-209. The torsion completeness argument above does not assume Peschmann's torsion classification; it independently recovers the stated group.
4. The likely \(T_1/T_2\) label swap in Peschmann's proof of Theorem 5.4(c), recorded in M-208 §8, is not used here.

## References

- R. Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328, §§4–5: https://arxiv.org/abs/2604.09328
- M-209: [M209_PESCHMANN_EA_GEOMETRIC_GENERIC_RANK_ZERO_2026-12-13.md](M209_PESCHMANN_EA_GEOMETRIC_GENERIC_RANK_ZERO_2026-12-13.md)
- M-208: [M208_LITERATURE_AUDIT_PESCHMANN_CIPOLLINI_2026-12-13.md](M208_LITERATURE_AUDIT_PESCHMANN_CIPOLLINI_2026-12-13.md)


## Verification record

The exact symbolic torsion/lift audit passed in GitHub Actions:
- Run 49196391740: https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49196391740
- It verifies the four order-four points, their duplication to \(T_2\), the values \(f(P)=\pm1\), the four-specialization finite-field torsion bound, and the symbolic halving obstructions.
