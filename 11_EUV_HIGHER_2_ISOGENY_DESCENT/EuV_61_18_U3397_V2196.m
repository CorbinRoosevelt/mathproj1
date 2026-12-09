// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (61,18).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 3397; V := 2196; W := 4045;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,346604734875076,0,163581503571790899119813836800,56698123675966882312632401871753624251596800]);
T0 := E0![-346604734875076,0,1];
E := EllipticCurve([0,1386418939500304,0,-654326014287163596479255347200,0]);
T := E![-1758510076733200,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_61_18_U3397_V2196";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,346604734875076,0,163581503571790899119813836800,56698123675966882312632401871753624251596800];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,1386418939500304,0,-654326014287163596479255347200,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
