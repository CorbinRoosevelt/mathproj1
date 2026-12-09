// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (85,12).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 7081; V := 2040; W := 7369;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,9917752113098884,0,2767431690882645580828016640000,27446701500108175759608413846573757917429760000]);
T0 := E0![-9917752113098884,0,1];
E := EllipticCurve([0,39671008452395536,0,-11069726763530582323312066560000,0]);
T := E![-39948111085355536,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_85_12_U7081_V2040";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,9917752113098884,0,2767431690882645580828016640000,27446701500108175759608413846573757917429760000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,39671008452395536,0,-11069726763530582323312066560000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
