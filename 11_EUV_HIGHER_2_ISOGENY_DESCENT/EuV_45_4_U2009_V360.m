// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (45,4).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 2009; V := 360; W := 2041;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,65025430074244,0,17492895544940744048640000,1137483056053598743121337516347228160000]);
T0 := E0![-65025430074244,0,1];
E := EllipticCurve([0,260101720296976,0,-69971582179762976194560000,0]);
T := E![-260370458856976,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_45_4_U2009_V360";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,65025430074244,0,17492895544940744048640000,1137483056053598743121337516347228160000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,260101720296976,0,-69971582179762976194560000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
