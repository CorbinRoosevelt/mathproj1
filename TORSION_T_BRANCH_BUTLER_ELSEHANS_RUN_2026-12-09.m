// Run the Butler--Elsenhans rational-elliptic-surface section algorithm
// on the torsion-T branch family.
//
// Prerequisite: clone https://github.com/BlairButler/Rational-Elliptic-Surface
// and run this file from that checkout, so that
// Rational_SplittingFieldCode_Algo.m and AutSplit.m are in the working directory.
//
// This computes the geometric Mordell--Weil generators and their field of
// definition. The Galois representation output is needed to extract the
// Q(t)-rational (Galois-fixed) sublattice; geometric rank alone is not the
// arithmetic rank over Q(t).

load "Rational_SplittingFieldCode_Algo.m";

Q := Rationals();
F<t> := FunctionField(Q);

// Long Weierstrass invariants [a1,a2,a3,a4,a6].
E := EllipticCurve([
    F | 0,
    4 + 12*t,
    0,
    32*t^2 + 96*t,
    16*t^2*(t^2 - 8*t + 36)
]);

geometricRank, definitionField, galoisGroup, generators, torsionPoints,
    irreducibleConstituents, rationalCharacters :=
    RatESSolve(E : Verbose := true);

print "Geometric Mordell-Weil rank:", geometricRank;
print "Field of definition of the full geometric MW group:", definitionField;
print "Galois group:", galoisGroup;
print "Geometric free generators:";
for P in generators do
    print P;
end for;
print "Torsion sections:";
for T in torsionPoints do
    print T;
end for;
print "Galois irreducible constituents:";
print irreducibleConstituents;
print "Rational characters:";
print rationalCharacters;

// The arithmetic rank over Q(t) is the rank of the Galois-fixed sublattice.
// Inspect the trivial constituents in irreducibleConstituents (or the
// corresponding character multiplicities); do not identify it automatically
// with geometricRank when definitionField is larger than Q.
