// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (87,20).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 7169; V := 3480; W := 7969;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,9392309296250884,0,23416505548241611138610135040000,219935062746460087329150164224906396959375360000]);
T0 := E0![-9392309296250884,0,1];
E := EllipticCurve([0,37569237185003536,0,-93666022192966444554440540160000,0]);
T := E![-39915825795563536,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_87_20_U7169_V3480";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,9392309296250884,0,23416505548241611138610135040000,219935062746460087329150164224906396959375360000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,37569237185003536,0,-93666022192966444554440540160000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
