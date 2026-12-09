// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (79,68).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1617; V := 10744; W := 10865;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-106571863473439484,0,-11357561336376145479556225191116800,1210396476131493471107608077614880230068539175731200]);
T0 := E0![106571863473439484,0,1];
E := EllipticCurve([0,-426287453893757936,0,45430245345504581918224900764467200,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_79_68_U1617_V10744";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-106571863473439484,0,-11357561336376145479556225191116800,1210396476131493471107608077614880230068539175731200];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-426287453893757936,0,45430245345504581918224900764467200,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
