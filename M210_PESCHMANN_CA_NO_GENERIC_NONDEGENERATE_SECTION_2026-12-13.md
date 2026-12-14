# M-210: no nondegenerate rational section of Peschmann's genus-three curve

Date: 2026-12-13

Status: generic-section result, using M-209 and the generic rational torsion structure stated in Peschmann arXiv:2604.09328, Remark 4.3. This is not a statement about all rational points on every specialized fibre.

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
\operatorname{rank}E_A(\overline{\mathbb Q}(s))=0,
\]
so in particular \(E_A(\mathbb Q(s))\) is its torsion subgroup. Peschmann records the generic rational torsion group as
\[
E_A(\mathbb Q(s))_{\rm tors}\cong
\mathbb Z/4\mathbb Z\times\mathbb Z/2\mathbb Z.
\]
The eight points can be checked directly.

Put
\[
k(s)=\frac{4s(1-s^2)}{(1+s^2)^2};
\qquad 1-c(s)^2=k(s)^2.
\]
Then \(A+2=4k^2\). The nonzero 2-torsion points are
\[
T_1=(-A,0),\quad T_2=(2,0),\quad T_3=(-2,0).
\]
The unique divisible 2-torsion point is \(T_2\); the four points of order four are
\[
P_\pm=(2+4k,\ \pm8k(1+k)),\qquad
Q_\pm=(2-4k,\ \pm8k(1-k)).
\]
Direct substitution verifies that these lie on \(E_A\), and the duplication formula gives \(2P_\pm=2Q_\pm=T_2\).

For the first pair,
\[
f(P_+)=1,\qquad f(P_-)=-1,
\]
and for the second pair,
\[
f(Q_+)=-1,\qquad f(Q_-)=1.
\]
Thus none of the order-four points has \(f(P)\) a nonzero square different from \(1\).

The divisor of \(f\) is
\[
\operatorname{div}(f)=(T_1)-(T_2)-(T_3)+(O).
\]
Consequently \(f\) vanishes at \(T_1\) and \(O\), and has poles at \(T_2,T_3\). Those four points cannot satisfy the nonzero finite square condition either. This exhausts the eight rational torsion points, so no nondegenerate point on \(C_A(\mathbb Q(s))\) exists. ∎

## Scope and caveats

1. The rank-zero input is proved in M-209 by a quadratic base change and Shioda–Tate.
2. The torsion structure \(\mathbb Z/4\times\mathbb Z/2\) is the generic rational torsion statement recorded by Peschmann. The displayed points verify the subgroup and the values of \(f\); a separate independent completeness proof for the torsion subgroup would strengthen this note.
3. This excludes rational sections over the parameter function field. It does **not** exclude an isolated nondegenerate rational point on a specialized fibre \(C_{A(s_0)}\), since such a point need not extend to a section.
4. The likely \(T_1/T_2\) label swap in Peschmann's proof of Theorem 5.4(c), recorded in M-208 §8, is not used here.

## References

- R. Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328, §§4–5: https://arxiv.org/abs/2604.09328
- M-209: [M209_PESCHMANN_EA_GEOMETRIC_GENERIC_RANK_ZERO_2026-12-13.md](M209_PESCHMANN_EA_GEOMETRIC_GENERIC_RANK_ZERO_2026-12-13.md)
- M-208: [M208_LITERATURE_AUDIT_PESCHMANN_CIPOLLINI_2026-12-13.md](M208_LITERATURE_AUDIT_PESCHMANN_CIPOLLINI_2026-12-13.md)
