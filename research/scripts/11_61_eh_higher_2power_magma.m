// 11/61 project: higher 2-power descent on E_H.
// Run with Magma V2.30 or later. This is a proposed computation script;
// no output is claimed until it has actually been run in Magma.
//
// E_H: y^2 = x^3 + 13816559*x^2 - 202502599200*x.
// It has full rational 2-torsion at x = 0, 14641, -13831200.
// The three choices of rational 2-torsion point define the three
// non-equivalent 2-isogeny descent directions.

Q := Rationals();
A := Q!13816559;
B := Q!(-202502599200);
E := EllipticCurve([ Q!0, A, Q!0, B, Q!0 ]);

assert Discriminant(E) ne 0;
assert E![0,0] in E;
assert E![14641,0] in E;
assert E![-13831200,0] in E;

P4 := E![464882,1729825922];
assert 2*P4 eq E![14641,0];
assert 4*P4 eq E!0;

// The three 2-isogeny kernels. Run the complete higher 2-power
// descent for each and retain the smallest certified rank upper bound.
Torsion2 := [ E![0,0], E![14641,0], E![-13831200,0] ];
Bounds := [];
for i in [1..3] do
    T := Torsion2[i];
    printf "2-isogeny direction %o, kernel point %o\n", i, T;
    rb, covers, extra := TwoPowerIsogenyDescentRankBound(
        E, T : MaxSteps := 5, ReturnFourCoverings := true
    );
    Append(~Bounds, rb);
    printf "Certified rank upper bound in this direction: %o\n", rb;
    printf "Returned four-coverings: %o\n", #covers;
end for;

printf "Bounds from the three rational 2-torsion kernels: %o\n", Bounds;
printf "Best upper bound: %o\n", Minimum(Bounds);

// Independent basic checks on the visible non-torsion point from the
// research journal. These checks do not establish its infinite order;
// that is established separately by the Lutz-Nagell calculation there.
R := E![-116875,459131750];
assert R[1]^3 + A*R[1]^2 + B*R[1] eq R[2]^2;
