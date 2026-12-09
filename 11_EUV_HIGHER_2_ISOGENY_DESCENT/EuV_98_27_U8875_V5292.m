// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (98,27).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 8875; V := 5292; W := 10333;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,18541736232884932,0,272042574947845212363770853605376,5044141668797776264346810959907864478205944594432]);
T0 := E0![-18541736232884932,0,1];
E := EllipticCurve([0,74166944931539728,0,-1088170299791380849455083414421504,0]);
T := E![-86715661918894864,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_98_27_U8875_V5292";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,18541736232884932,0,272042574947845212363770853605376,5044141668797776264346810959907864478205944594432];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,74166944931539728,0,-1088170299791380849455083414421504,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
