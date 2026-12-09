// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (69,22).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 4277; V := 3036; W := 5245;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,658827372656836,0,1357517331192021346335585484800,894369576645359304725018148073810573094092800]);
T0 := E0![-658827372656836,0,1];
E := EllipticCurve([0,2635309490627344,0,-5430069324768085385342341939200,0]);
T := E![-3994646219453200,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_69_22_U4277_V3036";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,658827372656836,0,1357517331192021346335585484800,894369576645359304725018148073810573094092800];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,2635309490627344,0,-5430069324768085385342341939200,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
