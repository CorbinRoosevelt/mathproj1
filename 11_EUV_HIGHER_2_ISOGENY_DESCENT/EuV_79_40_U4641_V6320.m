// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (79,40).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 4641; V := 6320; W := 7841;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-10907468963151356,0,-115529280523233117614791720960000,1260132041642371680579943757830260980197621760000]);
T0 := E0![10907468963151356,0,1];
E := EllipticCurve([0,-43629875852605424,0,462117122092932470459166883840000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_79_40_U4641_V6320";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-10907468963151356,0,-115529280523233117614791720960000,1260132041642371680579943757830260980197621760000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-43629875852605424,0,462117122092932470459166883840000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
