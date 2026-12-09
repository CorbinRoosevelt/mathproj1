// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (73,64).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1233; V := 9344; W := 9425;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-60975513064889084,0,-3718013108054315886270396497920000,226707756845594807911024663280809638026836705280000]);
T0 := E0![60975513064889084,0,1];
E := EllipticCurve([0,-243902052259556336,0,14872052432217263545081585991680000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_73_64_U1233_V9344";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-60975513064889084,0,-3718013108054315886270396497920000,226707756845594807911024663280809638026836705280000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-243902052259556336,0,14872052432217263545081585991680000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
