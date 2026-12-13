# Direct Magma experiment for the (2,19) class-17 covering

Date: 2026-12-13

## Mathematical target

The remaining question is whether the everywhere-locally-soluble 2-covering
\[
C_{17}: y^2=17x^4-260674x^2+998787825
\]
lifts to a locally soluble 4-covering of its Jacobian. Magma implements this as **FourDescent(C)** for a genus-one quartic **C**. The Magma Handbook says that an empty result means there is no locally soluble 4-covering above the input quartic. A nonempty result supplies 4-coverings to investigate.

This is the direct first-lift test; it avoids computing the entire 2-Selmer group and a Cassels–Tate matrix first.

## Minimal reproducible Magma input

```magma
Q := Rationals();
P<x> := PolynomialRing(Q);

Eprime := EllipticCurve([ Q!0, Q!521348, Q!0, Q!33362176, Q!0 ]);
f := 17*x^4 - 260674*x^2 + 998787825;
C := HyperellipticCurve(f);

"Four-descent above the class-17 covering:";
F := FourDescent(C);
"Number of locally soluble 4-coverings:";
#F;
```

The target elliptic curve is the long Weierstrass model
\[
E':Y^2=X^3+521348X^2+33362176X.
\]
The quartic's Jacobian is Q-isomorphic to this curve (the classical binary-quartic invariants agree with those of this model's associated genus-one model). The following second-stage code both checks the identification in Magma and searches each returned quadric intersection:

```magma
for i in [1..#F] do
    "Four-cover number:", i;
    _, m := AssociatedEllipticCurve(F[i] : E := Eprime);
    pts := PointsQI(F[i], 10^4);
    "Points found on this four-cover:";
    pts;
    "Images on Eprime:";
    [ m(pt) : pt in pts ];
end for;
```

Important API correction: **AssociatedEllipticCurve** in this context takes a quadric-intersection curve (the output of **FourDescent**), not the input hyperelliptic quartic. The earlier draft incorrectly called it on the quartic. That diagnostic call has been removed. The handbook's own example uses AssociatedEllipticCurve(S[1] : E:=E) and PointsQI(S[1], B).

## Interpretation

- If **#F eq 0**, the class-17 element is not in the image of Sel4 under Sel4 → Sel2. Hence it is not a rational Kummer class: every rational point class has a preimage under multiplication by 2. Combined with the already-derived dual 2-isogeny Selmer dimension 2 and the first-isogeny alternatives (dimension 1 or 2), this forces rank E(Q)=1 for the (2,19) pair.
- If **#F gt 0**, the class lifts to Sel4. This alone does **not** prove that the quartic has a rational point: a lift may itself represent a nontrivial 4-primary Sha class. The point searches are the next step. A rational point on one of these 4-coverings maps to a rational point on E' and settles the class as a Mordell–Weil class.
- If no point is found at height 10^4, that is only a search failure, not evidence of insolubility. One can increase the bound or continue with an 8-descent / Cassels–Tate computation on the 4-coverings.

The Magma Handbook documents FourDescent(C), its output as intersections of two quadrics, the associated elliptic-curve map, and PointsQI. It also describes 8-descent on these intersections of quadrics as a way to test for locally soluble 2-coverings above a 4-covering.

## Execution status

No Magma execution has been performed in this environment. The input is now aligned with the documented API; the returned count and any point coordinates must be recorded from an actual Magma run. An empty result is a descent conclusion; a failed bounded point search is not.

## References

- Magma Handbook, “Mordell–Weil Groups and Descent Methods,” Four-Descent and Quadric Intersections: https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/mordell-weil.html
- Magma Handbook index: https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/index-elliptic-curves-over-q-and-number-fields.html


## Independent arithmetic audit of local solubility

For the quartic polynomial f(T)=17T^4-260674T^2+998787825, direct exact-integer computation gives
\[
\operatorname{disc}(f)=302378481707126031935078400
=2^{20}3^2 5^2 7^2 17^2 19^8 73^2.
\]
Thus the only primes of bad reduction of this displayed quartic model are among 2,3,5,7,17,19,73. At every other prime, the smooth genus-one reduction has an F_p-point by the Hasse bound, hence the curve has a Q_p-point by smooth-point lifting.

At the bad primes the following checks are explicit:

- At 2 and over R, the point at infinity on the quartic model has leading coefficient 17; equivalently the affine chart with V=0 gives N^2=17. Since 17 is positive and 17≡1 (mod 8), it is a square in R and Q_2.
- At p=3,7,5,73, respectively, set U=1 and V=1,3,2,36. Substitution into the homogeneous quartic gives N^2≡1 modulo p in each case; N=1 is a nonsingular point because 2N is nonzero modulo p, so Hensel lifting applies.
- At p=17, set U=V=1. The right-hand side is 4 modulo 17, a nonzero square, and the derivative with respect to N is nonzero at N=±2.
- At p=19, set U=1,V=0. The right-hand side is 17 modulo 19, and 17≡6^2 (mod 19), again a nonsingular point.

This closes the local-solubility audit for this particular quartic, assuming the stated smooth-reduction/Hasse argument at primes not dividing its discriminant. It does not decide global solubility or the four-descent output.


## Elementary global obstruction at 73 (stronger than the proposed four-descent experiment)

The class-17 quartic admits the exact factorisation
[
17U^4-260674U^2V^2+998787825V^4
=(U^2-7497V^2)(17U^2-133225V^2),
]
where (7497=17\cdot21^2) and (133225=365^2). Put
[
A=U^2-7497V^2,qquad B=17U^2-133225V^2.
]
I now have a short proof that this quartic has **no rational point**, despite the local-solubility checks above.

Suppose a rational point existed. Clear denominators and divide out the common gcd of (U,V), so (U,V\in\mathbb Z), (gcd(U,V)=1), and (N\in\mathbb Z) with (N^2=AB). Neither (A) nor (B) can vanish: either equality would make (U/V) a rational multiple of (\sqrt{17}). Also
[
B-17A=-5776V^2,qquad \gcd(A,V)=1.
]
Consequently (g=\gcd(A,B)) divides (5776=2^4\cdot19^2).

Since (A/g) and (B/g) are coprime integers and their product is a square, they are signed squares with the same sign. Writing (g=d t^2) with (d) squarefree gives
[
A=\varepsilon d r^2,qquad B=\varepsilon d s^2,
]
for integers (r,s), a common sign (\varepsilon\in\{1,-1\}), and
[
d\in\{1,2,19,38\}.
]
But every one of (1,2,19,38,-1,-2,-19,-38) is a square modulo 73:
[
\left(\frac2{73}\right)=1,\qquad
\left(\frac{19}{73}\right)
=\left(\frac{73}{19}\right)
=\left(\frac{16}{19}\right)=1,qquad
\left(\frac{-1}{73}\right)=1.
]
Thus a rational point would force **both** (A) and (B) to be quadratic residues modulo 73 (zero allowed).

That is impossible. Since (365\equiv0\pmod{73}) and (7497\equiv51\pmod{73}),
[
B\equiv17U^2\pmod{73},\qquad
A\equiv U^2+22V^2\pmod{73}.
]
The symbols satisfy
[
\left(\frac{17}{73}\right)
=\left(\frac5{17}\right)=-1,qquad
\left(\frac{22}{73}\right)
=\left(\frac2{73}\right)\left(\frac{11}{73}\right)
=\left(\frac7{11}\right)=-1.
]
If (U\not\equiv0\pmod{73}), then (B) is a nonzero nonresidue. If (U\equiv0\pmod{73}), primitivity forces (V\not\equiv0\pmod{73}), and then (A\equiv22V^2) is a nonresidue. In either case (A,B) cannot both be residues. Contradiction.

So (C_{17}(\mathbb Q)=\varnothing). This is a genuine local-global failure: for example, the previously exhibited local point at 73, (U=1,V=36,N=1\pmod{73}), has (A\equiv43) and (B\equiv17\pmod{73}), both nonresidues, while their product is a square.

**Consequence for the descent:** the locally soluble class 17 is not in the rational Kummer image. This makes the proposed Magma four-descent unnecessary for deciding this particular class. Subject to the already-recorded enumeration of the other first-isogeny classes and the dual descent, it selects the rank-one branch for the ((a,b)=(2,19)) elliptic factor. It does not prove anything by itself about all perfect cuboids.
