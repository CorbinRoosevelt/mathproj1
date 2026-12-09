// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (46,11).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1995; V := 1012; W := 2237;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,54971428540612,0,992935271382016419872915456,54583070316229699052236401919927738499072]);
T0 := E0![-54971428540612,0,1];
E := EllipticCurve([0,219885714162448,0,-3971741085528065679491661824,0]);
T := E![-236667649086224,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_46_11_U1995_V1012";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,54971428540612,0,992935271382016419872915456,54583070316229699052236401919927738499072];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,219885714162448,0,-3971741085528065679491661824,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
