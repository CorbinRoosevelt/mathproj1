// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (47,4).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 2193; V := 376; W := 2225;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,92355606388996,0,29560407448651607736320000,2730069355026013371257802612917534720000]);
T0 := E0![-92355606388996,0,1];
E := EllipticCurve([0,369422425555984,0,-118241629794606430945280000,0]);
T := E![-369742220330000,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_47_4_U2193_V376";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,92355606388996,0,29560407448651607736320000,2730069355026013371257802612917534720000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,369422425555984,0,-118241629794606430945280000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
