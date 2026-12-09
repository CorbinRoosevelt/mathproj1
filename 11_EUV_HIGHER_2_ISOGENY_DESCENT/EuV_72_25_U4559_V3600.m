// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (72,25).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 4559; V := 3600; W := 5809;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,384285801757444,0,2838234470699249698406400000000,1090693209148275870875434336086137241600000000]);
T0 := E0![-384285801757444,0,1];
E := EllipticCurve([0,1537143207029776,0,-11352937882796998793625600000000,0]);
T := E![-4224528807029776,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_72_25_U4559_V3600";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,384285801757444,0,2838234470699249698406400000000,1090693209148275870875434336086137241600000000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,1537143207029776,0,-11352937882796998793625600000000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
