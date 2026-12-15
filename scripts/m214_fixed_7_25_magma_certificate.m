// M-214: full Mordell-Weil certificate and exact finite search.
// Run with Magma V2.30-1 or later.
E := EllipticCurve([0, 576, 0, -30625, 0]);
P := E![-175, 4200, 1];

G, mp, rankKnown, groupKnown := MordellWeilGroup(E : Effort := 2);
assert rankKnown;
assert groupKnown;

gens := Generators(E);
assert #gens eq 3;
assert gens[1] eq E![49, 0, 1];
assert gens[2] eq E![0, 0, 1];
assert gens[3] eq P or gens[3] eq -P;

L, U := CPSHeightBounds(E);
assert L gt -6.887;
assert U lt 8.422;

"Certified Mordell-Weil group:", G;
"Rank certified:", rankKnown;
"Full group certified:", groupKnown;
"Generators:", gens;
"CPS height bounds:", L, U;
"Canonical height:", CanonicalHeight(P);

// Equal-absolute-index case: exact discriminants and rational-root checks.
PR<x> := PolynomialRing(Rationals());
equalIndexPolys := [
    x^2 + 30625,
    8*x^2 + 1575*x - 245000,
    9*x^2 - 5600*x - 275625
];
equalIndexDiscriminants := [-122500, 175^2*337, 4*175^2*337];
for i in [1..#equalIndexPolys] do
    assert Discriminant(equalIndexPolys[i]) eq equalIndexDiscriminants[i];
    assert #Roots(equalIndexPolys[i]) eq 0;
end for;
"Equal-index discriminants:", [ Discriminant(q) : q in equalIndexPolys ];
"Equal-index rational-root checks: PASS";

cutoff := Rationals()!2800 / 9;
tors := [E!0, E![49, 0, 1], E![0, 0, 1], E![-625, 0, 1]];
candidateCount := 0;
equalityComparisons := 0;
found := 0;

for n in [-8..8] do
    for m in [-8..8] do
        if Abs(n) ne Abs(m) then
            for T1 in tors do
                for T2 in tors do
                    candidateCount +:= 1;
                    R := n*P + T1;
                    S := m*P + T2;
                    if R[3] ne 0 and S[3] ne 0 then
                        X := R[1] / R[3];
                        if X gt cutoff and X ne 175 then
                            equalityComparisons +:= 1;
                            target := -175*(X + 175)/(X - 175);
                            Y := S[1] / S[3];
                            if Y eq target then
                                found +:= 1;
                                "SOLUTION:", n, m, T1, T2, X, Y;
                            end if;
                        end if;
                    end if;
                end for;
            end for;
        end if;
    end for;
end for;

assert candidateCount eq 4096;
assert equalityComparisons eq 826;
assert found eq 0;
"Bounded configurations:", candidateCount;
"Admissible exact x comparisons:", equalityComparisons;
"Solutions found:", found;
