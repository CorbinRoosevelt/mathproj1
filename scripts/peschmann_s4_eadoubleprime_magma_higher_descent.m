// Higher 2-power isogeny descent for the unresolved factor E_A''.
//
// Model: y^2 = x(x-49)(x-529) = x^3 - 578*x^2 + 25921*x.
// T=(0,0) selects the 2-isogeny used in the project's descent.
//
// Run with Magma V2.30 or later. This file has NOT been executed in this
// environment; retain the output transcript before treating any result as
// computational evidence.

SetVerbose("cbrank", 1);

Q := Rationals();
E := EllipticCurve([ Q | 0, -578, 0, 25921, 0 ]);
T := E![0, 0, 1];

print "Curve:", E;
print "Chosen rational 2-torsion point:", T;
print "Check 2T is the identity:", 2*T eq E!0;

// E has full rational 2-torsion, so MaxSteps=6 asks for the optional
// sixth step (the 8-descent stage) documented by Magma.
rankBound, imageDimsPhi, imageDimsDual :=
    TwoPowerIsogenyDescentRankBound(
        E, T : MaxSteps := 6, Cutoff := 0
    );

print "Higher 2-power descent rank upper bound:", rankBound;
print "Dimensions of the two Selmer-image sequences:";
print imageDimsPhi;
print imageDimsDual;

// Separate request for the 4-coverings. Magma documents that this mode
// chooses the minimum steps needed to return those coverings and ignores
// Cutoff/MaxSteps. These are genus-one quadric intersections suitable for
// further point searches.
coverBound, coversPhi, coversDual :=
    TwoPowerIsogenyDescentRankBound(
        E, T : ReturnFourCoverings := true
    );

print "Rank bound associated with returned 4-covering data:", coverBound;
print "Number of coverings in first returned sequence:", #coversPhi;
print "Number of coverings in second returned sequence:", #coversDual;
