// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (48,35).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1079; V := 3360; W := 3529;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-1014218716855676,0,-1028610209396911077127618560000,1043235726719183356546461546893221098946560000]);
T0 := E0![1014218716855676,0,1];
E := EllipticCurve([0,-4056874867422704,0,4114440837587644308510474240000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_48_35_U1079_V3360";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-1014218716855676,0,-1028610209396911077127618560000,1043235726719183356546461546893221098946560000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-4056874867422704,0,4114440837587644308510474240000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
