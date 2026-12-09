// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (75,56).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 2489; V := 8400; W := 8761;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-39676190703181436,0,-1574176540909170218891673600000000,62457328637586730901110691260265370491289600000000]);
T0 := E0![39676190703181436,0,1];
E := EllipticCurve([0,-158704762812725744,0,6296706163636680875566694400000000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_75_56_U2489_V8400";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-39676190703181436,0,-1574176540909170218891673600000000,62457328637586730901110691260265370491289600000000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-158704762812725744,0,6296706163636680875566694400000000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
