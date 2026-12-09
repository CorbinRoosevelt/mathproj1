// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (86,9).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 7315; V := 1548; W := 7477;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,11407010457519172,0,1050144981745723540129258684416,11979014788684748407748403726567362427817623552]);
T0 := E0![-11407010457519172,0,1];
E := EllipticCurve([0,45628041830076688,0,-4200579926982894160517034737664,0]);
T := E![-45719918195843344,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_86_9_U7315_V1548";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,11407010457519172,0,1050144981745723540129258684416,11979014788684748407748403726567362427817623552];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,45628041830076688,0,-4200579926982894160517034737664,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
