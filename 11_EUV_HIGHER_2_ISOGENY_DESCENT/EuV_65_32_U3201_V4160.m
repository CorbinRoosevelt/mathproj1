// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (65,32).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 3201; V := 4160; W := 5249;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-1975915397068796,0,-3727879509941165027712040960000,7365974522110025741140065804405138689884160000]);
T0 := E0![1975915397068796,0,1];
E := EllipticCurve([0,-7903661588275184,0,14911518039764660110848163840000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_65_32_U3201_V4160";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-1975915397068796,0,-3727879509941165027712040960000,7365974522110025741140065804405138689884160000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-7903661588275184,0,14911518039764660110848163840000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
