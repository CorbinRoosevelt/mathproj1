// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (59,40).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1881; V := 4720; W := 5081;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-3920542519432316,0,-15368146207846521502483087360000,60251470652714794472724084863138938235125760000]);
T0 := E0![3920542519432316,0,1];
E := EllipticCurve([0,-15682170077729264,0,61472584831386086009932349440000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_59_40_U1881_V4720";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-3920542519432316,0,-15368146207846521502483087360000,60251470652714794472724084863138938235125760000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-15682170077729264,0,61472584831386086009932349440000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
