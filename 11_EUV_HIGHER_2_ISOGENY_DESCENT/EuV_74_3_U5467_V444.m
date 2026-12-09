// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (74,3).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 5467; V := 444; W := 5485;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,3572880555467716,0,2221719648005129195051827200,7937938930058104468149842626692956410675200]);
T0 := E0![-3572880555467716,0,1];
E := EllipticCurve([0,14291522221870864,0,-8886878592020516780207308800,0]);
T := E![-14292144023510800,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_74_3_U5467_V444";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,3572880555467716,0,2221719648005129195051827200,7937938930058104468149842626692956410675200];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,14291522221870864,0,-8886878592020516780207308800,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
