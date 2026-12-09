// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (48,37).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 935; V := 3552; W := 3673;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-1270392681186428,0,-1613888218689796418354685149184,2050271781276518732091707442263773965296074752]);
T0 := E0![1270392681186428,0,1];
E := EllipticCurve([0,-5081570724745712,0,6455552874759185673418740596736,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_48_37_U935_V3552";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-1270392681186428,0,-1613888218689796418354685149184,2050271781276518732091707442263773965296074752];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-5081570724745712,0,6455552874759185673418740596736,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
