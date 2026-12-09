// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (38,29).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 603; V := 2204; W := 2285;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-188242619608124,0,-35435004158816503864337612800,6670378008680387096922660529676369646387200]);
T0 := E0![188242619608124,0,1];
E := EllipticCurve([0,-752970478432496,0,141740016635266015457350451200,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_38_29_U603_V2204";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-188242619608124,0,-35435004158816503864337612800,6670378008680387096922660529676369646387200];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-752970478432496,0,141740016635266015457350451200,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
