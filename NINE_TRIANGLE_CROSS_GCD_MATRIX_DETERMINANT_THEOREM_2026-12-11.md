# Nine-triangle cross-gcd matrix determinant theorem

**Claim:** M-126  
**Status:** exact hand-proved determinant identities for every hypothetical primitive perfect cuboid with integral body diagonal. This theorem refines the M-123/M-124 cross-network gcd matrices used in M-125.

## 1. Common cubic

For positive integers (r,s,t), put
[
Phi(r,s,t)=1-rs-rt-st+2rst.
]
Then
[
oxed{Phi(r,s,t)ge 0,}
]
with equality if and only if at least two of (r,s,t) equal 1. Indeed, if all are at least 2, then
[
Phi=rstleft(2-rac1r-rac1s-rac1tight)+1>0.
]
If, for example, (r=1), then
[
Phi(1,s,t)=(s-1)(t-1),
]
and the other cases are symmetric. If (r,s,t) are odd, write (r=2a+1,s=2b+1,t=2c+1). Direct expansion gives
[
Phi(r,s,t)=4(4abc+ab+ac+bc),
]
so in fact (4mid Phi(r,s,t)).

## 2. Face/body cross-gcd determinant

Use M-123 notation:
[
Q=q_Aq_Bq_C,quad T=D/Q,quad
Delta_X=gcd(q_X,T),quad Delta=gcd(Q,T)=Delta_ADelta_BDelta_C.
]
Define the three positive integer quotients
[
lambda_A=q_A/Delta_A,quad
lambda_B=q_B/Delta_B,quad
lambda_C=q_C/Delta_C.
]
They are pairwise coprime and odd. The M-123 face/body gcd matrix is
[
C_{FB}=
egin{pmatrix}
Delta_A&q_A&q_A\
q_B&Delta_B&q_B\
q_C&q_C&Delta_C
end{pmatrix}
=
operatorname{diag}(Delta_A,Delta_B,Delta_C)
egin{pmatrix}
1&lambda_A&lambda_A\
lambda_B&1&lambda_B\
lambda_C&lambda_C&1
end{pmatrix}.
]
Therefore
[
oxed{
det C_{FB}=Delta,Phi(lambda_A,lambda_B,lambda_C).
}
	ag{1}
]
In particular,
[
det C_{FB}ge 0,qquad 4Deltamiddet C_{FB}.
]
The matrix is singular if and only if at least two of
(lambda_A,lambda_B,lambda_C) equal 1. Since (lambda_X=1) exactly when (q_Xmid T), this is equivalent to:

> **The face/body cross-gcd matrix is singular exactly when at least two of the three diagonal atoms (q_A,q_B,q_C) divide the residual body content (T).**

If it is nonsingular, then (det C_{FB}ge 8Delta).

## 3. Matching/face cross-gcd determinant

Use M-124 notation
[
r_{EF}=gcd(x_E,x_F),quad
r_{EG}=gcd(x_E,x_G),quad
r_{FG}=gcd(x_F,x_G),quad R=r_{EF}r_{EG}r_{FG}.
]
The three (r)-factors are pairwise coprime. Define
[
epsilon_E=rac{x_E}{r_{EF}r_{EG}},quad
epsilon_F=rac{x_F}{r_{EF}r_{FG}},quad
epsilon_G=rac{x_G}{r_{EG}r_{FG}}.
]
These are positive odd integers and are pairwise coprime. To see pairwise coprimality, a prime dividing, for example, both (epsilon_E) and (epsilon_F) would occur in both (x_E,x_F) beyond their minimum common exponent, which is impossible by the definition of (r_{EF}).

The M-124 matching/face gcd matrix is
[
C_{MF}=
egin{pmatrix}
r_{EG}r_{FG}&x_F&x_E\
x_G&r_{EF}r_{FG}&x_E\
x_G&x_F&r_{EF}r_{EG}
end{pmatrix}.
]
Substituting
[
x_E=r_{EF}r_{EG}epsilon_E,quad
x_F=r_{EF}r_{FG}epsilon_F,quad
x_G=r_{EG}r_{FG}epsilon_G
]
and expanding gives
[
oxed{
det C_{MF}=R^2,Phi(epsilon_E,epsilon_F,epsilon_G).
}
	ag{2}
]
Consequently,
[
det C_{MF}ge0,qquad 4R^2middet C_{MF}.
]
It is singular if and only if at least two of
(epsilon_E,epsilon_F,epsilon_G) equal 1. If nonsingular, then
(det C_{MF}ge8R^2).

## 4. Combined determinant/overlap statement

M-125 gives the normalized 36-pair gcd energy
[
rac{mathfrak G_9}{(DZ)^3}=R^4Delta,qquad gcd(R,Delta)=1.
]
Equations (1)–(2) give two additional, separately normalized cross-network invariants:
[
oxed{
rac{det C_{FB}}{Delta}=Phi(lambda_A,lambda_B,lambda_C),qquad
rac{det C_{MF}}{R^2}=Phi(epsilon_E,epsilon_F,epsilon_G).
}
	ag{3}
]
Both quotients are nonnegative even integers; each is either zero or at least 8, and if none of its three residual coordinates is 1 it is at least 140. The first measures the determinant-level nondegeneracy of the face/body incidence pattern after removing its diagonal-atom content; the second measures the corresponding nondegeneracy of the matching/face pattern after removing the pairwise-overlap content. Their singularity criteria are exact and arithmetically distinct.

This refines M-125: the aggregate gcd energy records the scale factors (R^4Delta), while the two determinants record whether the residual incidence matrices have full rank and quantify that rank through the same universal cubic (Phi).

No implication that (T) is square, that either matrix must be nonsingular, or that a perfect cuboid cannot exist is asserted.

## 5. Proof details

For (1), factor (Delta_A,Delta_B,Delta_C) from the three rows of (C_{FB}). The remaining determinant is
[
detegin{pmatrix}
1&lambda_A&lambda_A\
lambda_B&1&lambda_B\
lambda_C&lambda_C&1
end{pmatrix}
=1-lambda_Alambda_B-lambda_Alambda_C-lambda_Blambda_C
+2lambda_Alambda_Blambda_C.
]
This is (Phi(lambda_A,lambda_B,lambda_C)).

For (2), abbreviate (r=r_{EF}), (s=r_{EG}), (t=r_{FG}), and
((e,f,g)=(epsilon_E,epsilon_F,epsilon_G)). The matrix becomes
[
egin{pmatrix}
st&rtf&rse\
stg&rt&rse\
stg&rtf&rs
end{pmatrix}.
]
Direct expansion gives
[
r^2s^2t^2(1-ef-eg-fg+2efg)
=R^2Phi(e,f,g).
]
The positivity, parity, and singularity conclusions follow from §1. (square)

## 6. Literature boundary

Determinants of gcd matrices are a substantial established subject; see Li, *The determinants of GCD matrices* (1990), and Altınışık–Sagan–Tuğlu, *GCD matrices, posets, and nonintersecting paths*. Work on power-gcd matrices and divisor chains is also prior art. Those papers concern standard gcd matrices indexed by one set or divisor-closed structures. The two matrices here are **mixed cross-network matrices** whose entries are gcds between different families of three primitive hypotenuses; the factorized determinants (1)–(3) use the cuboid-specific M-123/M-124 coordinates.

A targeted search did not locate these two exact cuboid cross-matrix determinant factorizations or their joint residual-coordinate singularity criteria. The candidate novelty is the simultaneous application to the face/body and matching/face networks, not the general study of gcd-matrix determinants or the elementary cubic positivity lemma. This is provisional relative to the inspected corpus, not an absolute priority claim.

Relevant literature:
- Zhongshan Li, *The determinants of GCD matrices*, Linear Algebra and its Applications 134 (1990), 137–143: https://doi.org/10.1016/0024-3795(90)90012-2
- Altınışık, Sagan, and Tuğlu, *GCD matrices, posets, and nonintersecting paths*: https://users.math.msu.edu/users/bsagan/Papers/Old/gcd.pdf
- Tan et al., *Divisibility of determinants of power GCD matrices and power LCM matrices on finitely many quasi-coprime divisor chains* (2010): https://doi.org/10.1016/j.amc.2010.09.053
- M-123: NINE_FACE_BODY_HYPOTENUSE_GCD_MATRIX_2026-12-11.md
- M-124: MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md
- M-125: NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md

## 7. Scope

M-126 is conditional only on a hypothetical primitive perfect cuboid with integral body diagonal. It does not require E1 or any computational assumption. It is an exact determinant refinement of the cross-network gcd structure, not a nonexistence theorem.

\square
