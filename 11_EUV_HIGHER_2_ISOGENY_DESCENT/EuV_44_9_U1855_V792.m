// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (44,9).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1855; V := 792; W := 2017;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,44214931196932,0,288256893894971278840037376,12745258730607482969418496501787296530432]);
T0 := E0![-44214931196932,0,1];
E := EllipticCurve([0,176859724787728,0,-1153027575579885115360149504,0]);
T := E![-183155086798864,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_44_9_U1855_V792";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,44214931196932,0,288256893894971278840037376,12745258730607482969418496501787296530432];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,176859724787728,0,-1153027575579885115360149504,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
