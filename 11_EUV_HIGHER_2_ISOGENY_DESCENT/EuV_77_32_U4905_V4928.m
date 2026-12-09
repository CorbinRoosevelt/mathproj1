// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (77,32).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 4905; V := 4928; W := 6953;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-2402814559508348,0,-412687300394004696816475439104,991611053910909685605699635762270771653640192]);
T0 := E0![2402814559508348,0,1];
E := EllipticCurve([0,-9611258238033392,0,1650749201576018787265901756416,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_77_32_U4905_V4928";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-2402814559508348,0,-412687300394004696816475439104,991611053910909685605699635762270771653640192];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-9611258238033392,0,1650749201576018787265901756416,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
