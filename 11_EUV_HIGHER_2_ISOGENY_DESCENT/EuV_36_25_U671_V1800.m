// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (36,25).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 671; V := 1800; W := 1921;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-83169932167676,0,-6916580110134329241600000000,575251498592169160436367361114521600000000]);
T0 := E0![83169932167676,0,1];
E := EllipticCurve([0,-332679728670704,0,27666320440537316966400000000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_36_25_U671_V1800";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-83169932167676,0,-6916580110134329241600000000,575251498592169160436367361114521600000000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-332679728670704,0,27666320440537316966400000000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
