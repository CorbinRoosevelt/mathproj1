// Magma V2.29+ audit for the L=Q(i), j3=j4=2 covering choice.
// Run in Magma. This computes the actual isogeny Selmer group over Q(i)
// and the elliptic rank bounds of every auxiliary H_s^delta.
//
// The p3 and p4 elliptic quotients are identified by x_E4=x_E3+7056.
// Under this identification, the j3=2 and j4=2 kernels both become
// P=(7225,0) on E: y^2=x(x-7056)(x-7225). Hence the two isogenies
// and their Selmer groups are the same. The product twist set is S itself.

SetSeed(1);
Q := Rationals();
K<i> := QuadraticField(-1);
E := EllipticCurve([ K | 0, -14281, 0, 7140^2, 0 ]);
P := E![7225, 0, 1];
phi := TwoIsogeny(P);

S, AtoS := SelmerGroup(phi);
print "Selmer group over Q(i):", S;
print "Selmer cardinality:", #S;

// The inverse of AtoS gives representatives in K^*/K^{*2}.
S_to_A := Inverse(AtoS);
Deltas := { S_to_A(s) : s in S };
print "Representatives in K*/K*2:", Deltas;

R<t> := PolynomialRing(K);
p3 := [
    t^2 - 2184*i*t + 28561,
    t^2 + 2184*i*t + 28561
];
p4 := [
    t^2 - 2210*i*t - 85^4,
    t^2 + 2210*i*t - 85^4
];

AllGood := true;
for delta in Deltas do
    for j in [1,2] do
        for k in [1,2] do
            q := p3[j]*p4[k]/delta;
            H := HyperellipticCurve(q);
            J, HtoJ := AssociatedEllipticCurve(H);
            lo, hi := RankBounds(J : Effort:=5);
            printf "delta=%o signs=(%o,%o): rank bounds [%o,%o]\n",
                delta, j, k, lo, hi;
            if hi ge 2 then
                AllGood := false;
            end if;
        end for;
    end for;
end for;

print "All four sign curves for every Selmer twist have rank < 2:", AllGood;
