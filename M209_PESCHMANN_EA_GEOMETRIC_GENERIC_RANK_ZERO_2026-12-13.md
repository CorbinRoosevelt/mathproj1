# M-209: geometric generic rank zero for Peschmann's distinguished elliptic quotient

Date: 2026-12-13

Status: proof by explicit quadratic base change and Shioda–Tate. This closes the generic-rank question for \(E_A\) only; it does not close the residual Kummer descent problem or the perfect-cuboid conjecture.

## Theorem

Let
\[
c(s)=\frac{s^4-6s^2+1}{(1+s^2)^2},\qquad A(s)=2-4c(s)^2,
\]
and let
\[
E_A/\mathbb Q(s):\quad y^2=(x+A(s))(x-2)(x+2).
\]
Then
\[
\boxed{\operatorname{rank}E_A(\overline{\mathbb Q}(s))=0.}
\]

This is the geometric generic-rank statement for the distinguished elliptic quotient in Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328, §4.3. That paper records rank-zero specializations as evidence and says a generic-rank proof would require an injective specialization or an elliptic-surface calculation.

## 1. Identify the family with a quadratic base change of M-204

Put
\[
r=\frac{2s}{s^2-1},\qquad
h(r)=\frac{1+r^2}{1-r^2}.
\]
Direct simplification gives
\[
c(s)=\frac{1-r^2}{1+r^2}=\frac1{h(r)}.
\]
Also
\[
1-c(s)^2=
\left(\frac{4s(1-s^2)}{(1+s^2)^2}\right)^2,
\]
so \(A+2=4(1-c^2)\) is a square in \(\mathbb Q(s)\).

For the cubic with roots \(-A,2,-2\), the Legendre parameter obtained by sending \(-A\mapsto0\) and \(2\mapsto1\) is
\[
\lambda_A=\frac{A-2}{A+2}
=-\frac{c^2}{1-c^2}
=\frac1{1-h(r)^2}.
\]
The six standard Legendre parameters are related by the \(S_3\)-action. There is a twist subtlety: the Legendre curves with parameters \(\lambda\) and \(1/(1-\lambda)\) differ by the quadratic-twist class \(\lambda-1\). Here \(\lambda=h^2\) and
\[
\lambda-1=h^2-1=z^2,\qquad z=\frac{2r}{1-r^2},
\]
so this twist is trivial over \(\mathbb Q(s)\). Also \(A+2=4(1-c^2)\) is a square, so the cubic-to-Legendre rescaling is defined over \(\mathbb Q(s)\). Hence \(E_A\) is \(\mathbb Q(s)\)-isomorphic to the pullback of the M-204 curve
\[
E_r:\quad Y^2=X(X-1)(X-h(r)^2)
\]
under \(r=2s/(s^2-1)\).

The map \(s\mapsto r\) has degree two. Its discriminant as a quadratic equation in \(s\) is \(4(1+r^2)\), so the extension is
\[
\mathbb Q(s)=\mathbb Q(r,\sqrt{1+r^2}).
\]
Thus the M-204 rank-zero theorem over \(\overline{\mathbb Q}(r)\) alone does not suffice; the rank after this base change must be controlled.

## 2. Singular fibres before base change

For the Legendre parameter \(\lambda=h(r)^2\), the discriminant is
\[
\Delta=16\lambda^2(1-\lambda)^2.
\]
The singular values are \(r=0,\infty,\pm1,\pm i\).

- At \(r=0\) and \(r=\infty\), \(1-\lambda\) has order two.
- At \(r=\pm i\), \(\lambda\) has order two.
- At \(r=\pm1\), \(\lambda\) has a pole of order two; applying the standard Legendre change \(\lambda\mapsto1/\lambda\) gives a local parameter with a zero of order two.

At each of these places the corresponding local minimal model has \(c_4\) a unit and minimal discriminant valuation four. Thus all six singular fibres are multiplicative of type \(I_4\). There are no other singular fibres. This is the six-\(I_4\) M-204 K3 elliptic surface.

## 3. Fibre configuration after the quadratic base change

The degree-two map
\[
r=\frac{2s}{s^2-1}
\]
is branched over \(r=\pm i\). Indeed,
\[
\frac{dr}{ds}=-\frac{2(s^2+1)}{(s^2-1)^2},
\]
and the two critical points \(s=\pm i\) map to \(r=\mp i\).

The four unramified singular values \(0,\infty,1,-1\) each have two preimages, so their eight fibres remain \(I_4\). At each of the two ramified singular values \(r=\pm i\), the ramification index is two. A ramified base change of index two sends a multiplicative fibre \(I_4\) to \(I_8\). No new singular fibres arise over smooth fibres.

Therefore the relatively minimal elliptic surface for \(E_A\) has fibre configuration
\[
I_4^8 I_8^2.
\]
Its Euler number is
\[
e=8\cdot4+2\cdot8=48,
\]
and hence \(\chi(\mathcal O)=e/12=4\).

## 4. Shioda–Tate bound

For a relatively minimal elliptic surface with section over \(\mathbb P^1\),
\[
q=0,\qquad p_g=\chi(\mathcal O)-1=3,
\]
and \(b_2=e-2=46\). Thus
\[
h^{1,1}=b_2-2p_g=46-6=40.
\]

The reducible-fibre root lattice is
\[
A_3^8\oplus A_7^2,
\]
of rank
\[
8\cdot3+2\cdot7=38.
\]
The Shioda–Tate formula over \(\overline{\mathbb Q}\) gives
\[
\rho=2+38+\operatorname{rank}E_A(\overline{\mathbb Q}(s)).
\]
Since the Néron–Severi rank satisfies \(\rho\le h^{1,1}=40\), the Mordell–Weil rank is at most zero. It is nonnegative, so it is exactly zero.

This proves the theorem.

## 5. Scope and consequences

- This proves geometric generic rank zero for Peschmann's distinguished \(E_A\), not for \(E'_A\) or \(E''_A\).
- It does not by itself eliminate the residual 2-descent class in Peschmann §6, nor does it classify the rational points on every specialized \(C_A\).
- It does not decompose the genus-five Prym \(\mathrm{Prym}_4\) in Peschmann §8.
- It does not prove the perfect-cuboid conjecture.
- The key local input is the fibre configuration \(I_4^8I_8^2\). The companion exact audit checks the parameter identities, the degree-two map and its branch values, and the Shioda–Tate arithmetic. The local Kodaira-type argument is supplied above and is not replaced by a finite sample computation.

## References

- R. Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328, §§4.1–4.3: https://arxiv.org/abs/2604.09328
- M-204, *Two-rotation genus-five fibration*: [TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md](TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md)
- M-208, literature comparison: [M208_LITERATURE_AUDIT_PESCHMANN_CIPOLLINI_2026-12-13.md](M208_LITERATURE_AUDIT_PESCHMANN_CIPOLLINI_2026-12-13.md)


## Verification record

The exact symbolic parameter/base-change and surface-arithmetic audit passed in GitHub Actions:
- Run 49195777248: https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49195777248
- The script checks the parameter identities, triviality of the Legendre twist, degree-two branch values, fibre Euler/root-lattice arithmetic, and the resulting Shioda–Tate rank bound. The local Kodaira fibre analysis remains the mathematical argument in §2–§3, not a finite-sample assertion.
