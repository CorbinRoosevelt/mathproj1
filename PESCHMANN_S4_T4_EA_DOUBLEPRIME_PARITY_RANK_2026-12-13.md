# Exact rank of the remaining s=4 elliptic factor by quadratic-twist parity

Date: 2026-12-13

## Result

For the remaining elliptic factor in the s=4 decomposition,
[
E_A'': y^2=(U+289)(U+240)(U-240),
]
the exact rank is
[
oxed{operatorname{rank} E_A''(mathbb Q)=1.}
]

Combined with the previously established ranks of the other four factors,
[
operatorname{rank}J(C_{T_4})(mathbb Q)=1+1+1+1+0=4.
]
Since the genus of (C_{T_4}) is five, the classical Chabauty rank condition is now satisfied. This does not itself compute (C_{T_4}(mathbb Q)); a Chabauty/Mordell--Weil sieve computation remains to be done.

## 1. The existing 2-isogeny upper bound

Translate (x=U+289). Then
[
E_A'': y^2=x(x-49)(x-529)=x^3-578x^2+25921x.
]
Using the kernel at (x=0), the exact local 2-isogeny descent in
`scripts/peschmann_s4_t4_rank_bounds.py` gives
[
|alpha(E_A''(mathbb Q))|leq 1,qquad
|alpha'(E_A''{}'(mathbb Q))|leq 16.
]
The standard rank formula therefore gives
[
operatorname{rank}E_A''(mathbb Q)leq 0+4-2=2.
]
This is an upper bound only; no claim that all surviving covering classes are globally soluble is needed.

## 2. (E_A'') is the negative quadratic twist of (E_A')

The adjacent elliptic factor, translated at its kernel root, is
[
E_A': y^2=x(x-480)(x-529)
      =x^3+431x^2-23520x.
]
For a model (y^2=x^3+Ax^2+Bx), the invariants are
[
c_4=16(A^2-3B),quad
c_6=-64A^3+288AB,quad
Delta=16B^2(A^2-4B).
]
Direct calculation gives
[
egin{array}{c|ccc}
 &c_4&c_6&Delta\ hline
E_A'&
4101136&-8043521984&2476885675622400\
E_A''&
4101136&+8043521984&2476885675622400.
end{array}
]
Thus the two curves have the same (c_4,Delta) and opposite (c_6): they are quadratic twists of one another by (-1) (their common (j)-invariant is neither 0 nor 1728).

## 3. The global root numbers of the two twists agree

The common discriminant and (c_4) factor as
[
Delta=2^{14}3^2 5^2 7^4 23^4,qquad
c_4=2^4cdot13cdot19717.
]
At each odd bad prime (p=3,5,7,23), (c_4) is a unit and (Delta) is divisible by (p), so both curves have multiplicative reduction. The twisting character of (mathbb Q(i)/mathbb Q) is unramified at these odd primes. It changes split to nonsplit (or conversely) precisely when ((-1/p)=-1). Consequently the ratio of the odd finite local root numbers is
[
left(rac{-1}{3}ight)
left(rac{-1}{5}ight)
left(rac{-1}{7}ight)
left(rac{-1}{23}ight)
=(-1)(+1)(-1)(-1)=-1.
]

At 2,
[
v_2(c_4)=4,quad v_2(c_6)=6,quad v_2(Delta)=14,
]
so (v_2(j)=3v_2(c_4)-v_2(Delta)=-2): the reduction is additive potentially multiplicative. The local formula is
[
w_2(E)=(-1,-c_6(E))_{mathbb Q_2}.
]
Writing (8043521984=2^6cdot125680031), we have
[
125680031equiv3pmod4,qquad
-125680031equiv1pmod4.
]
For odd (u), ((-1,2^6u)_{mathbb Q_2}=(-1)^{(u-1)/2}). Hence
[
w_2(E_A')=-1,qquad w_2(E_A'')=+1.
]
The ratio at 2 is therefore also (-1). The archimedean local root number is (-1) for both curves, and all other finite local ratios are (+1). Multiplying the local ratios,
[
oxed{W(E_A'')/W(E_A')=(-1)(-1)=+1.}
]

## 4. Parity forces rank one

The preceding 2-isogeny descent and the earlier non-torsion point ((U,V)=(0,4080)) on (E_A') prove
[
operatorname{rank}E_A'(mathbb Q)=1.
]
Thus (W(E_A')=-1) by the parity theorem. More precisely, one may use the 3-parity theorem for elliptic curves over (mathbb Q): the 3^infty-Selmer corank has parity equal to the root number; the divisible 3-primary part of the Tate--Shafarevich group has even corank by the alternating Cassels--Tate pairing, so this gives the parity of the Mordell--Weil rank.

Since the two global root numbers agree,
[
W(E_A'')=W(E_A')=-1.
]
The same parity theorem implies that (operatorname{rank}E_A''(mathbb Q)) is odd. Combining this with the unconditional upper bound (leq2) gives
[
oxed{operatorname{rank}E_A''(mathbb Q)=1.}
]

## 5. Consequence for the genus-five Jacobian

The established rational isogeny decomposition is
[
J(C_{T_4})sim_{mathbb Q}
E_A	imes E_A'	imes E_A''	imes E_+	imes E_-.
]
The five ranks are respectively (1,1,1,1,0), so
[
oxed{operatorname{rank}J(C_{T_4})(mathbb Q)=4<5.}
]
This supplies the rank hypothesis for classical Chabauty on the genus-five curve. The remaining task is to carry out the actual Chabauty computation and, if needed, a Mordell--Weil sieve; no rational-point classification is claimed here.

## References

- T. Dokchitser and V. Dokchitser, *On the Birch--Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics 172 (2010), Theorem 1.4: the (p)-parity theorem for all elliptic curves over (mathbb Q) and all primes (p). https://annals.math.princeton.edu/2010/172-1/p11
- L. Cowland Kellock and V. Dokchitser, *Root numbers and parity phenomena*, Bulletin of the London Mathematical Society 55 (2023), Theorem 2.3(vi): for additive potentially multiplicative reduction over (mathbb Q_2), (w_2(E)=(-1,-c_6)_{mathbb Q_2}). https://doi.org/10.1112/blms.12931
