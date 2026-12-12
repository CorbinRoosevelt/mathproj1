# 73. Symmetric (t_i)-coordinate cross-check: exact identities and duplicate boundary

**Date:** 2026-12-12  
**Status:** exact algebraic cross-check and correction of a conversational derivation; no new obstruction and no cuboid nonexistence claim.

## 1. Starting residual system

The exploratory calculation used positive rationals (a_1,a_2,a_3), with
[
s=a_1+a_2+a_3,qquad q=s+2,
]
and
[
a_1a_2a_3=2q,qquad
Z^2=(a_1+1)(a_2+1)(a_3+1)+1,qquad
q=Nr^2Z^2.
]
Expanding the second equation and using (a_1a_2a_3=2q) gives
[
Z^2=(a_1a_2+a_1a_3+a_2a_3)+3q.
]
Also
[
(a_1+2)(a_2+2)(a_3+2)=2Z^2.
]
Both identities are exact.

Set
[
t_i=rac{a_i}{a_i+2}in(0,1).
]
Then
[
oxed{t_1t_2+t_1t_3+t_2t_3=1,}
]
and
[
oxed{prod_i t_i=Nr^2,qquad
prod_i(1-t_i)=rac4{Z^2}.}
]
For example, the product identities follow from
[
prod_i(a_i+2)=2Z^2,quad
prod_i t_i=rac{a_1a_2a_3}{prod_i(a_i+2)}
=rac{q}{Z^2}=Nr^2,
]
and (1-t_i=2/(a_i+2)).

**Correction to the conversational derivation:** the two products (prod t_i) and (prod(1-t_i)) are not equal in general. The latter is (4/Z^2), a square; the former has squareclass ([N]).

## 2. Two-coordinate chart

Put
[
u=t_1+t_2,qquad v=t_1t_2.
]
The pair-sum equation gives
[
t_3=rac{1-v}{u},
]
so
[
oxed{Nr^2=rac{v(1-v)}u.}
]
The first two parameters are rational precisely when
[
oxed{u^2-4v=w^2}
]
for some (winmathbb Q). The complementary-product identity gives
[
prod_i(1-t_i)
=rac{(1-u+v)(u-1+v)}u
=rac{v^2-(u-1)^2}{u},
]
hence the correct (Z)-equation is
[
oxed{Z^2=rac{4u}{v^2-(u-1)^2}.}
]
The denominator is positive in the real domain (0<t_i<1).

**Correction:** an earlier conversational expression (4u/(2u-u^2-v+v^2)) was an algebra error. The denominator is (v^2-(u-1)^2=v^2-u^2+2u-1).

## 3. Relation to the existing all-odd Kummer-(T) work

The symmetric core
[
0<t_i<1,qquad
t_1t_2+t_1t_3+t_2t_3=1,qquad
[t_1t_2t_3]=[N],qquad
prod_i(1-t_i)inmathbb Q^{	imes2}
]
is already present in the repository's all-odd Kummer-(T) branch. In particular:

- `ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md` proves the stronger local statement that for every prime (pmid N), exactly one of (v_p(t_1),v_p(t_2),v_p(t_3)) is nonzero.
- The same note derives the coordinatewise squareclass identities
  [
  [1-t_i^2]=[t_jt_k]qquad({i,j,k}={1,2,3}),
  ]
  from the three individual elliptic equations and the product Kummer class.
- `RANK_TWO_ALL_ODD_TORSION_T_BRANCH_REDUCTION_2026-12-09.md` already gives a split-cubic reduction, a one-root chart, and an explicit genus-one quartic model for the rational splitting condition.

The present (u,v) chart is therefore an alternative coordinate description of the same symmetric pair-sum/split-cubic geometry, not a new independent obstruction. The prior valuation observation that a unique least-valuation term cannot occur is weaker than the existing exactly-one-nonunit theorem.

There is also an important scope distinction: the (a_i,Z) residual equations above give the displayed symmetric core and the square condition on (prod(1-t_i)), but they do not by themselves supply the three individual equations
[
Neta_i^2=t_i(1-t_i^2).
]
Those are additional hypotheses in the repository's all-odd Kummer-(T) branch and must not be silently inferred from the symmetric identities.

## 4. What survives and what does not

**Exact reusable output:** the (u,v) chart and the corrected formula for (Z^2) above.

**Not established:** a new local obstruction, a global descent, exclusion of the all-odd (T)-branch, or perfect-cuboid nonexistence. The chart does not improve the existing split-cubic/genus-one reduction unless it yields a genuinely new constraint from the coordinatewise elliptic squareclasses.

**Next meaningful test:** rewrite all three coordinatewise identities ([1-t_i^2]=[t_jt_k]) in the (u,v,w) chart and check whether they yield a squareclass condition independent of the existing split-cubic quartic and the rational-circle conditions. If they merely reproduce those conditions, close this chart as a reparametrization and return to the global support bottleneck.


## 5. Coordinatewise elliptic squareclasses in the (u,v,w) chart

In the all-odd Kummer-(T) branch the three individual curve equations imply, for each permutation ({i,j,k}={1,2,3}),
[
1-t_i^2=ho_i^2t_jt_k,qquad ho_iinmathbb Q.
]
Choose the sign of (w) so that
[
t_1=(u+w)/2,qquad t_2=(u-w)/2,qquad t_3=(1-v)/u,
quad w^2=u^2-4v.
]
Direct substitution gives
[
oxed{
ho_1^2=
rac{u(2-u^2-uw+2v)}{(u-w)(1-v)},qquad
ho_2^2=
rac{u(2-u^2+uw+2v)}{(u+w)(1-v)},
}
]
and
[
oxed{
ho_3^2=rac{u^2-(1-v)^2}{u^2v}.
}
]
These are the explicit coordinatewise square tests in this chart. They are not consequences established here from the split-cubic discriminant and the rational-circle condition; they are the extra individual Kummer/elliptic input.

Their product obeys
[
(ho_1ho_2ho_3)^2
=rac{prod_i(1-t_i^2)}{(t_1t_2t_3)^2}
=rac{AB}{q^2},
]
where (A=prod_i(1+t_i)), (B=prod_i(1-t_i)), and (q=t_1t_2t_3). In the full all-odd (T)-branch, (A) and (B) are both rational squares, so the product relation is automatic at the squareclass level. There are two independent coordinatewise squareclass conditions, not three independent ones.

This calculation does not yet simplify those two conditions to a contradiction or to a lower-genus curve. It makes explicit where the extra arithmetic sits relative to the split-cubic chart.


## 6. Singleton-(B) inert primes: the K± selector is the sign of (t_2)

There is one exact local bridge worth retaining between M-180 and M-25/M-182. Assume an odd prime (p) satisfies
[
pequiv7pmod8,qquad pmid V^2-U^2,
]
and lies in the singleton-(B) physical support stratum
[
pmid B,qquad p
mid ACD.
]
Here (U=A/u, V=C/u), and (p
mid u). Write (b=v_p(B)>0), and define
[
Uequivkappa Vpmod p,qquad Eequiv-sigma Gpmod p,
quad kappa,sigmain{pm1}.
]
Since (E^2=A^2+B^2) and (G^2=B^2+C^2), there are signs
(epsilon_E,epsilon_Gin{pm1}) with
[
Eequivepsilon_E A,qquad Gequivepsilon_G Cpmod p.
]
Using (Aequivkappa C) and (Eequiv-sigma G) gives
[
epsilon_Eepsilon_G=-sigmakappa,
qquad
EGequiv-sigmakappa,ACpmod p.
]
But
[
(EG+AC)(EG-AC)=B^2D^2
]
has valuation (2b), and (p) is odd, so exactly one factor is a unit and the other has valuation (2b). It follows that
[
oxed{
v_p(t_2)=
egin{cases}
-b,&kappa=sigma,\
+b,&kappa
esigma,
end{cases}
qquad
t_2=rac{BD}{EG+AC}=rac{EG-AC}{BD}.
}
]
M-180 selects (K_+=VE+UG) exactly when (kappa=sigma). Therefore
[
oxed{K_+	ext{ selected}iff v_p(t_2)<0,qquad
K_-	ext{ selected}iff v_p(t_2)>0.}
]
If in addition (pmid N) (equivalently (b) is odd in this singleton-(B) stratum), M-25's signed half-angle rule identifies the corresponding labelled pair factor:
[
oxed{
K_+	ext{ selected}iff pmidDelta_2^+,qquad
K_-	ext{ selected}iff pmidDelta_2^-.
}
]
Here (Delta_2^pm) are the numerator/denominator pair factors defined in `TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md).

This is an exact selector crosswalk, obtained by composing the physical congruences with M-180 and M-25. It does **not** identify the leading unit of the selected (K_pm) with either E1 root character ((R/Hmid p)) or ((L/Hmid p)). M-182 already shows the fifth Kummer valuation vector is the affine prediction of the earlier quotients; the remaining gap is still at the unit-character level. The argument also applies only to the singleton-(B) support case: in the ordinary-AC and no-edge-support cases, (p) need not divide (N), and no (t_i)-sign conclusion follows from M-25.


## 7. Leading unit of the selected weighted factor

The selector bridge also gives an exact formula for the *unit part* of (K_{m sel}), which is a more precise target for the M-181/M-182 gap. Retain the singleton-(B) hypotheses of §6, put
[
e=v_p(V^2-U^2),qquad N_p=(V^2-U^2)/p^e,
]
and write (b=v_p(B)). Let (delta=-1) when (K_+) is selected and (delta=+1) when (K_-) is selected. The unselected factor satisfies
[
K_{m other}equiv2deltakappa VGpmod p.
]
Using (K_+K_-=(V^2-U^2)B^2), it follows that
[
rac{K_{m sel}}{p^{2b+e}}
equiv
rac{N_p}{2deltakappa VG}
left(rac{B}{p^b}ight)^2
pmod p.
]
Now (Gequivepsilon_G C=epsilon_G uVpmod p), and the sign calculation in §6 gives
[
deltakappaepsilon_G=kappaepsilon_E.
]
In the master tuple,
[
epsilon_Eequiv E/Aequiv W_1/U_1pmod p,qquad
u=U_1/g.
]
Because (pmid V_1=2ab), (p) divides exactly one of (a,b), so (W_1=a^2+b^2) is a nonzero square modulo p. Since (2) and (V^2) are also squares modulo (p) for (pequiv7pmod8), the exact Legendre-symbol simplification is
[
oxed{
left(rac{K_{m sel}/p^{2b+e}}pight)
=
left(rac{kappa g,N_p}{p}ight).
}
]
Here (g=gcd(U_1,U)), with (U=U_2,V=V_2). This formula is valid in the singleton-(B) stratum; it does not assert that the selected leading unit is a square.

On the E1 side, (pmid V_1) gives
[
R=W_1W_2+V_1V_2equiv W_1W_2,qquad
L=W_1W_2-V_1V_2equiv W_1W_2pmod p.
]
Since (W_1) is a nonzero square and (p
mid H), E1's two root-square conditions at this prime reduce to the single unit condition
[
oxed{left(rac{W_2H}{p}ight)=1.}
]
Thus the remaining local unit-level comparison can be stated concretely:
[
left(rac{kappa g,N_p}{p}ight)
quad	ext{versus}quad
left(rac{W_2H}{p}ight).
]
No identity equating these characters has been proved here. In particular, M-182's valuation-vector compatibility does not settle this comparison. A direct relation, or a global product law coupling these characters over all relevant primes, is still required.
