// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (98,13).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 9435; V := 2548; W := 9773;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,31360489588575172,0,21263223713172623096002911420416,666825105876494755958400551989016445196111511552]);
T0 := E0![-31360489588575172,0,1];
E := EllipticCurve([0,125441958354300688,0,-85052894852690492384011645681664,0]);
T := E![-126116358533955344,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_98_13_U9435_V2548";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,31360489588575172,0,21263223713172623096002911420416,666825105876494755958400551989016445196111511552];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,125441958354300688,0,-85052894852690492384011645681664,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
