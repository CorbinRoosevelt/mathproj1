// 11/61 project: certified higher 2-power descent on E_H.
// Run with Magma V2.30-1 or later.
//
// IMPORTANT API distinction:
// ReturnFourCoverings:=true switches to the minimum descent sequence needed
// to produce 4-coverings; it ignores MaxSteps and Cutoff.  Therefore the
// rank-bound run below deliberately leaves ReturnFourCoverings at false.
//
// E_H: y^2 = x^3 + 13816559*x^2 - 202502599200*x.
// It has full rational 2-torsion at x = 0, 14641, -13831200.

Q := Rationals();
A := Q!13816559;
B := Q!(-202502599200);
E := EllipticCurve([ Q!0, A, Q!0, B, Q!0 ]);

assert Discriminant(E) ne 0;
P4 := E![464882,1729825922];
assert 2*P4 eq E![14641,0];
assert 4*P4 eq E!0;

Torsion2 := [ E![0,0], E![14641,0], E![-13831200,0] ];
Bounds := [];
ReturnedData := [];

SetVerbose("cbrank", 1);
for i in [1..3] do
    T := Torsion2[i];
    assert 2*T eq E!0 and T ne E!0;
    printf "\n=== 2-isogeny direction %o, kernel point %o ===\n", i, T;

    // MaxSteps=6 requests the possible sixth step (8-descent) when
    // E or its 2-isogenous curve has full rational 2-torsion.
    // Cutoff=0 prevents early termination at rank bound 0 or 1.
    rb, dimensions, extra := TwoPowerIsogenyDescentRankBound(
        E, T : MaxSteps := 6, Cutoff := 0
    );
    Append(~Bounds, rb);
    Append(~ReturnedData, <dimensions, extra>);
    printf "Final certified rank upper bound: %o\n", rb;
    printf "Descent dimension data: %o\n", dimensions;
    printf "Additional descent data: %o\n", extra;
end for;

printf "\nRank upper bounds for the three kernels: %o\n", Bounds;
printf "Best certified upper bound: %o\n", Minimum(Bounds);

// Optional follow-up, only after reviewing the rank-bound output:
// rb4, fourcovers, data4 := TwoPowerIsogenyDescentRankBound(
//     E, Torsion2[1] : ReturnFourCoverings := true
// );
// Note: this separate mode returns the 4-coverings and ignores MaxSteps.
