// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (56,37).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1767; V := 4144; W := 4505;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-2320228139407484,0,-5381938028027748115689452339200,12487324057177205486239753616084813545786572800]);
T0 := E0![2320228139407484,0,1];
E := EllipticCurve([0,-9280912557629936,0,21527752112110992462757809356800,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_56_37_U1767_V4144";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-2320228139407484,0,-5381938028027748115689452339200,12487324057177205486239753616084813545786572800];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-9280912557629936,0,21527752112110992462757809356800,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
