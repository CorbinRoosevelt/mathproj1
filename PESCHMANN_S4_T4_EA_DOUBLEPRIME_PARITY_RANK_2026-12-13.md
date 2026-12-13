# The remaining s=4 elliptic factor: twist relation and root-number parity

Date: 2026-12-13

## Result and scope

For the remaining factor
[
E_A'':quad y^2=(U+289)(U+240)(U-240),
]
the existing 2-isogeny descent proves
[
0leq operatorname{rank}E_A''(mathbb Q)leq2.
]
A new exact calculation shows that (E_A'') is the negative quadratic twist of (E_A'), and that both curves have global root number (-1). Consequently their (3^infty)-Selmer coranks are odd by the Dokchitser--Dokchitser (3)-parity theorem.

**This does not unconditionally prove that the Mordell--Weil rank of (E_A'') is odd.** The difference between the (3^infty)-Selmer corank and the Mordell--Weil rank is the corank of the divisible part of (Sha(E_A'')[3^infty]). Without proving that this divisible part vanishes (for example, by proving finiteness of (Sha(E_A'')[3^infty])), the rank may not be identified with the Selmer corank. Thus the rank-one conclusion and the genus-five Chabauty condition remain conditional.

## 1. The existing unconditional 2-isogeny upper bound

Translate (x=U+289). Then
[
E_A'':quad y^2=x(x-49)(x-529)=x^3-578x^2+25921x.
]
Using the kernel at (x=0), the exact local 2-isogeny descent in
`scripts/peschmann_s4_t4_rank_bounds.py` gives
[
|alpha(E_A''(mathbb Q))|leq1,qquad
|alpha'(E_A''{}'(mathbb Q))|leq16.
]
The standard rank formula gives the unconditional bound
[
operatorname{rank}E_A''(mathbb Q)leq0+4-2=2.
]
The surviving covering classes are upper-bound candidates only; they are not asserted to be globally soluble.

## 2. (E_A'') is the negative quadratic twist of (E_A')

The adjacent factor, translated at its kernel root, is
[
E_A':quad y^2=x(x-480)(x-529)=x^3+431x^2-23520x.
]
For (y^2=x^3+Ax^2+Bx),
[
c_4=16(A^2-3B),quad
c_6=-64A^3+288AB,quad
Delta=16B^2(A^2-4B).
]
The invariants are
[
egin{array}{c|rrr}
 &c_4&c_6&Delta\
E_A'&4101136&-8043521984&2476885675622400\
E_A''&4101136&+8043521984&2476885675622400.
end{array}
]
So (c_4,Delta) agree and (c_6) changes sign. Since the common (j)-invariant is neither 0 nor 1728, this identifies the two curves as quadratic twists by (-1).

## 3. Direct root-number calculation

The common invariants factor as
[
Delta=2^{14}3^2 5^2 7^4 23^4,qquad
c_4=2^4cdot13cdot19717.
]
At the odd bad primes (3,5,7,23), (c_4) is a unit and (Delta) is divisible by (p), so the reduction is multiplicative.

For (E_A'), use the model (y^2=x(x-480)(x-529)). At the singular point modulo each bad odd prime, the tangent cone is (y^2=c z^2). The exact coefficients and split tests are:

| (p) | double root mod (p) | (c) mod (p) | split? | (w_p(E_A')) |
|---:|---:|---:|---|---:|
| 3 | 0 | (-529equiv2) | no | (+1) |
| 5 | 0 | (-529equiv1) | yes | (-1) |
| 7 | 4 | (4) | yes | (-1) |
| 23 | 0 | (-480equiv3) | yes | (-1) |

Thus the product of the odd finite local root numbers for (E_A') is (-1).

At 2, (v_2(c_4)=4), (v_2(c_6)=6), (v_2(Delta)=14), so (v_2(j)=-2): the reduction is additive potentially multiplicative. The local formula is
[
w_2(E)=(-1,-c_6(E))_{mathbb Q_2}.
]
Since
[
8043521984=2^6cdot125680031,quad
125680031equiv3pmod4,
]
we obtain (w_2(E_A')=-1), while (w_2(E_A'')=+1). (For an odd unit (u), ((-1,2^6u)_{mathbb Q_2}=(-1)^{(u-1)/2}).)

The real local root number is (-1) for both. Therefore
[
W(E_A')=(-1)_infty(-1)_2(-1)_{{3,5,7,23}}=-1.
]
The 2-adic ratio between the twists is (-1). At odd bad primes the unramified twist by (-1) changes the local root number by ((-1/p)), whose product is
[
left(rac{-1}{3}ight)
left(rac{-1}{5}ight)
left(rac{-1}{7}ight)
left(rac{-1}{23}ight)=-1.
]
The two ratio contributions cancel, so
[
oxed{W(E_A'')=W(E_A')=-1.}
]

The exact invariant and residue calculations are reproduced by
`scripts/peschmann_s4_eadoubleprime_parity.py`.

## 4. What parity gives, and what it does not

Dokchitser--Dokchitser prove that for every elliptic curve over (mathbb Q) and every prime (p), the (p^infty)-Selmer corank has parity equal to the analytic rank, hence to the root number. Applying this with (p=3) gives
[
operatorname{rk}_3(E_A'/mathbb Q)equiv
operatorname{rk}_3(E_A''/mathbb Q)equiv1pmod2.
]
Here
[
operatorname{rk}_3(E/mathbb Q)
=operatorname{rank}E(mathbb Q)
+operatorname{corank}_{mathbb Z_3}Sha(E/mathbb Q)[3^infty].
]
It is not valid to drop the second term without an additional finiteness/vanishing result. In particular, the root number (-1) alone does not prove a positive Mordell--Weil rank.

If (Sha(E_A'')[3^infty]) is finite, then its (3^infty)-Selmer corank equals its Mordell--Weil rank. In that case the rank is odd, and the unconditional upper bound (leq2) forces
[
operatorname{rank}E_A''(mathbb Q)=1.
]
Without that extra hypothesis or an explicit non-torsion rational point, the rank remains in ({0,1,2}).

## 5. Consequence for the genus-five Jacobian

The rational isogeny decomposition is
[
J(C_{T_4})sim_{mathbb Q}
E_A	imes E_A'	imes E_A''	imes E_+	imes E_-.
]
The four resolved factor ranks are (1,1,1,0); hence the unconditional total bound remains
[
operatorname{rank}J(C_{T_4})(mathbb Q)leq5.
]
If the missing factor has rank one, then the total rank is four and classical Chabauty applies to the genus-five curve. But the actual Chabauty computation and rational-point classification have not been done.

## References

- T. Dokchitser and V. Dokchitser, *On the Birch--Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics 172 (2010), Theorem 1.4: the (p)-parity theorem for (p^infty)-Selmer coranks of all elliptic curves over (mathbb Q). https://annals.math.princeton.edu/2010/172-1/p11
- L. Cowland Kellock and V. Dokchitser, *Root numbers and parity phenomena*, Bulletin of the London Mathematical Society 55 (2023), Theorem 2.3(vi): (w_2(E)=(-1,-c_6)_{mathbb Q_2}) for additive potentially multiplicative reduction. https://doi.org/10.1112/blms.12931
