// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (38,21).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1003; V := 1596; W := 1885;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-47858258372924,0,-2274024838206612096984268800,108830868253338737806756767827511857971200]);
T0 := E0![47858258372924,0,1];
E := EllipticCurve([0,-191433033491696,0,9096099352826448387937075200,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_38_21_U1003_V1596";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-47858258372924,0,-2274024838206612096984268800,108830868253338737806756767827511857971200];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-191433033491696,0,9096099352826448387937075200,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
