// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (48,41).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 623; V := 3936; W := 3985;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-1919437731303164,0,-3684240841251819862451080396800,7071670881906853506801100572112490998215475200]);
T0 := E0![1919437731303164,0,1];
E := EllipticCurve([0,-7677750925212656,0,14736963365007279449804321587200,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_48_41_U623_V3936";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-1919437731303164,0,-3684240841251819862451080396800,7071670881906853506801100572112490998215475200];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-7677750925212656,0,14736963365007279449804321587200,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
