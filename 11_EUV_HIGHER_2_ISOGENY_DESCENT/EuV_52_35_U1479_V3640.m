// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (52,35).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1479; V := 3640; W := 3929;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-1385275608766076,0,-1918622188240623402313154560000,2657820519807130445417007603052424672706560000]);
T0 := E0![1385275608766076,0,1];
E := EllipticCurve([0,-5541102435064304,0,7674488752962493609252618240000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_52_35_U1479_V3640";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-1385275608766076,0,-1918622188240623402313154560000,2657820519807130445417007603052424672706560000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-5541102435064304,0,7674488752962493609252618240000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
