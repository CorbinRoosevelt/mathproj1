// Magma V2.29+ audit for the common-field choice j3=3, j4=2.
// The factorization fields are both K=Q(i).
//
// On the common elliptic model
//   E: y^2=x(x-7056)(x-7225),
// the j3=3 kernel (-7056,0) on E3 maps to (0,0), while the
// j4=2 kernel is (7225,0). These are distinct rational 2-isogenies.

SetSeed(1);
K<i> := QuadraticField(-1);
E := EllipticCurve([ K | 0, -14281, 0, 7140^2, 0 ]);
P3 := E![0, 0, 1];
P4 := E![7225, 0, 1];
phi3 := TwoIsogeny(P3);
phi4 := TwoIsogeny(P4);

S3, AtoS3 := SelmerGroup(phi3);
S4, AtoS4 := SelmerGroup(phi4);
print "Selmer group phi3:", S3, " cardinality ", #S3;
print "Selmer group phi4:", S4, " cardinality ", #S4;

S3toA := Inverse(AtoS3);
S4toA := Inverse(AtoS4);
D3 := { S3toA(s) : s in S3 };
D4 := { S4toA(s) : s in S4 };

// We deliberately use the full product S3*S4, without quotienting by
// trivial points. This is a safe superset of the product twist set.
Deltas := { d3*d4 : d3 in D3, d4 in D4 };
print "Number of product twist representatives:", #Deltas;

R<t> := PolynomialRing(K);
p3 := [ t^2 + 169, t^2 + 13^6 ];
p4 := [ t^2 - 2210*i*t - 85^4, t^2 + 2210*i*t - 85^4 ];

AllGood := true;
for delta in Deltas do
    for j in [1,2] do
        for k in [1,2] do
            H := HyperellipticCurve(p3[j]*p4[k]/delta);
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

print "All auxiliary ranks < 2 for this full Selmer-product superset:", AllGood;
