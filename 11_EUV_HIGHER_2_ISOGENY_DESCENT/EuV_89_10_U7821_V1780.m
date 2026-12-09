// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (89,10).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 7821; V := 1780; W := 8021;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,14885806890630724,0,2397410048632480919174359040000,35687383021600723599952879804231114031144960000]);
T0 := E0![-14885806890630724,0,1];
E := EllipticCurve([0,59543227562522896,0,-9589640194529923676697436160000,0]);
T := E![-59703847699482896,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_89_10_U7821_V1780";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,14885806890630724,0,2397410048632480919174359040000,35687383021600723599952879804231114031144960000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,59543227562522896,0,-9589640194529923676697436160000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
