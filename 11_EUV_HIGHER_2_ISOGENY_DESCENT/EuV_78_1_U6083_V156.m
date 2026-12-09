// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (78,1).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 6083; V := 156; W := 6085;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,5476850439458116,0,51897859432316543261491200,284236814238818390520355696047418102579200]);
T0 := E0![-5476850439458116,0,1];
E := EllipticCurve([0,21907401757832464,0,-207591437729266173045964800,0]);
T := E![-21907411233686800,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_78_1_U6083_V156";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,5476850439458116,0,51897859432316543261491200,284236814238818390520355696047418102579200];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,21907401757832464,0,-207591437729266173045964800,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
