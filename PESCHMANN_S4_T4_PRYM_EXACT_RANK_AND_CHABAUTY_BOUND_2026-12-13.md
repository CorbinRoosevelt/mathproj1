# The (s=4) Peschmann (T_4)-cover: exact ranks of its two Prym elliptic factors

Date: 2026-12-13

## Result

For the (s=4) specialization of Peschmann's genus-five (T_4)-cover, the Prym of the unramified double cover
[
C_{T_4}longrightarrow C_A
]
splits over (mathbb Q) as (E_+	imes E_-), with
[
E_+:quad V^2=(U-578)(U+578)(U+322),
]
[
E_-:quad V^2=(U-578)(U+578)(U-322).
]
The exact 2-isogeny descents below give
[
oxed{operatorname{rank}E_+(mathbb Q)=1,qquad
operatorname{rank}E_-(mathbb Q)=0.}
]
Thus
[
oxed{operatorname{rank}operatorname{Prym}(C_{T_4}/C_A)(mathbb Q)=1.}
]

This is a rank computation on the Prym, not a determination of all rational points on the genus-five curve.

## 1. The two isogeny descents

For a curve
[
E:y^2=x(x^2+Ax+B),
]
the standard 2-isogenous curve is
[
E':y^2=x(x^2-2Ax+(A^2-4B)).
]
The 2-isogeny rank formula is
[
operatorname{rank}E(mathbb Q)
=dim_{mathbb F_2}alpha(E(mathbb Q))
+dim_{mathbb F_2}alpha'(E'(mathbb Q))-2.
]
The first Kummer image is contained in the signed squarefree divisors of (B), and the dual image in the signed squarefree divisors of (A^2-4B). For each candidate (d), the corresponding covering is
[
N^2=dU^4+AU^2V^2+rac Bd V^4.
	ag{1}
]
If (U,V) are primitive at a prime (p), at least one is a (p)-adic unit. Scaling by that unit normalizes either (U=1) or (V=1). Therefore, if neither normalized chart has a square right-hand side modulo (p^k), the class is impossible over (mathbb Q_p).

The residue calculations are exhaustive over the finite rings indicated. The script
`scripts/peschmann_s4_t4_rank_bounds.py`
reproduces every survivor set and every exclusion. It uses only exact integer arithmetic for the residue tests.

## 2. The (E_+) factor has rank exactly one

Translate the root (U=-578) to zero. The model becomes
[
y^2=x(x+1156)(x+256)=x^3-1412x^2+295936x.
]
Thus (A=-1412), (B=295936), and the dual coefficients are
[
A'=2824,qquad B'=810000.
]
Using the kernel at (-578), the local covering filters leave
[
alpha(E_+(mathbb Q))subseteq{1,34},
]
and
[
alpha'(E_+'(mathbb Q))subseteq{-15,-1,1,15}.
]
Hence
[
operatorname{rank}E_+(mathbb Q)le1+2-2=1.
]

The point
[
P_+=(646,8976)
]
lies on the displayed integral model. Its reduction modulo (19) is ((0,8)), of exact order (12). On the other hand, good reduction at (11) and (13), with
[
#E_+(mathbb F_{11})=#E_+(mathbb F_{13})=16,
]
shows that rational torsion has order dividing (16). Since (12
mid16), (P_+) is non-torsion. Therefore
[
operatorname{rank}E_+(mathbb Q)=1.
]

## 3. The (E_-) factor has rank zero

Translate the root (U=578) to zero:
[
y^2=x(x+1156)(x+256)=x^3+1412x^2+295936x.
]
Thus (A=1412), (B=295936), and the dual coefficients are
[
A'=-2824,qquad B'=810000.
]
For this kernel choice, the local filters give
[
alpha(E_-(mathbb Q))
subseteq{-34,-1,1,34},
]
while the dual covering classes reduce to
[
alpha'(E_-'(mathbb Q))subseteq{1}.
]
The rank formula gives
[
operatorname{rank}E_-(mathbb Q)
le2+0-2=0.
]
Thus the rank is zero.

The four first-side survivors are not being asserted to be all locally soluble merely from the residue scan; the rank upper bound only needs containment. The dual image is forced to be trivial by the local exclusions.

## 4. The base genus-three Jacobian: what is known and what remains

The genus-three quotient is exactly
[
C_A:quad w^2=lambda^8+A_0lambda^4+1,qquad
A_0=rac{63358}{83521}.
]
Its three elliptic quotients have integral models with roots
[
E_A: (0,334084,103684),quad
E_A': (-240,240,289),quad
E_A'': (-289,-240,240).
]
The same 2-isogeny residue method gives the following rank upper bounds with the indicated kernel choices:

| Factor | Kernel root | (|alpha|) upper | (|alpha'|) upper | Rank upper |
|---|---:|---:|---:|---:|
| (E_A) | (0) | 1 | 8 | 1 |
| (E_A') | (240) | 8 | 1 | 1 |
| (E_A'') | (-289) | 1 | 16 | 2 |

For (E_A), the non-torsion point in
`PESCHMANN_THEOREM_6_2A_SQUARECLASS_AUDIT_2026-12-12.md`
has (x+2=196/169=(14/13)^2), so it lies in the kernel of the chosen isogeny Kummer map. This gives rank at least one; hence (operatorname{rank}E_A=1).

For (E_A'), the point ((0,4080)) lies on its integral model. Its reduction has order (10) modulo (31), while good reductions at (11) and (13) both have group order (16). Thus it is non-torsion, and (operatorname{rank}E_A'=1).

For (E_A''), the present descent only gives
[
0leoperatorname{rank}E_A''(mathbb Q)le2.
]
No rank-zero or rank-one assertion is made.

Since
[
J(C_{T_4})sim J(C_A)	imes E_+	imes E_-,
qquad
J(C_A)sim E_A	imes E_A'	imes E_A'',
]
the rank bound obtained so far is
[
oxed{operatorname{rank}J(C_{T_4})(mathbb Q)le
1+1+2+1+0=5.}
]
Classical Chabauty on a genus-five curve requires rank strictly below five. Thus this is close, but it does **not** yet establish the Chabauty hypothesis. The remaining arithmetic bottleneck is the rank of (E_A''): proving it is at most one would give rank at most four for (J(C_{T_4})).

## 5. Scope

- The Prym rank result (1+0=1) is unconditional for this (s=4) specialization, conditional only on the standard 2-isogeny descent formula and the explicit modular computations reproduced by the script.
- The genus-five rational-point problem is not solved.
- No claim is made that the rational points on (C_{T_4}) are only the degenerate ones.
- The exact remaining Chabauty gap is one rank unit, concentrated in (E_A'').

