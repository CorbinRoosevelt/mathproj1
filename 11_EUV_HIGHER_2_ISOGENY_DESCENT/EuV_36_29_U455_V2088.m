// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (36,29).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 455; V := 2088; W := 2137;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-151887504561788,0,-23069784651224194562903506944,3504012021452281636211722477675263135055872]);
T0 := E0![151887504561788,0,1];
E := EllipticCurve([0,-607550018247152,0,92279138604896778251614027776,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_36_29_U455_V2088";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-151887504561788,0,-23069784651224194562903506944,3504012021452281636211722477675263135055872];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-607550018247152,0,92279138604896778251614027776,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
