// 11/61 project: proposed certified higher 2-power descent on E_-
// Run with Magma V2.30-1 or later, matching the API used in
// 11_61_eh_higher_2power_magma.m.
//
// E_- is the unresolved rational twist in the degree-two Stoll model
// T=[D_02-D_14], K=Q(sqrt(-3842)).  This file is a reproducible
// run specification; it has NOT been executed in the current environment.
//
// Integral model from team/journals/ChatB.md, Entry 37:
// y^2 = x^3 - 2250578286*x^2 + 1182162329325823824*x.
// Full rational 2-torsion roots are 0, 1415312118, 835266168.

Q := Rationals();
A := Q!(-2250578286);
B := Q!1182162329325823824;
E := EllipticCurve([ Q!0, A, Q!0, B, Q!0 ]);

assert Discriminant(E) ne 0;
assert B eq 1415312118 * 835266168;
assert A eq -(1415312118 + 835266168);

Torsion2 := [
    E![0,0],
    E![1415312118,0],
    E![835266168,0]
];

for T in Torsion2 do
    assert 2*T eq E!0 and T ne E!0;
end for;
assert Torsion2[1] + Torsion2[2] eq Torsion2[3];

// The independent exact 2-Selmer computation gives |Sel_2(E)|=16,
// so the elementary 2-Selmer upper bound is rank(E/Q) <= 2.
// MaxSteps=6 requests the possible sixth step (8-descent) when E or
// an isogenous curve has full rational 2-torsion.  Cutoff=0 prevents
// early termination at a rank bound 0 or 1.  Run all three kernel
// directions because their isogeny chains can yield different bounds.

SetVerbose("cbrank", 1);
Bounds := [];
ReturnedData := [];

for i in [1..3] do
    T := Torsion2[i];
    printf "\n=== E_- direction %o, kernel point %o ===\n", i, T;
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
printf "Stoll threshold for the quadratic field is rank(E_-/Q)=0.\n";
printf "A returned bound 0 would certify the needed rank-zero claim.\n";
printf "A positive bound does not prove positive rank; it leaves the candidate open.\n";

// Optional separate 4-covering-return mode, only after reviewing the
// rank-bound output.  As documented in the companion E_H script,
// ReturnFourCoverings:=true ignores MaxSteps and Cutoff.
// rb4, fourcovers, data4 := TwoPowerIsogenyDescentRankBound(
//     E, Torsion2[1] : ReturnFourCoverings := true
// );
