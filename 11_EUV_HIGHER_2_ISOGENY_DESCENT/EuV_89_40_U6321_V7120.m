// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (89,40).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 6321; V := 7120; W := 9521;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-14173756325633276,0,-160119210201532681008916725760000,2269490668449378015103926633237693180422389760000]);
T0 := E0![14173756325633276,0,1];
E := EllipticCurve([0,-56695025302533104,0,640476840806130724035666903040000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_89_40_U6321_V7120";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-14173756325633276,0,-160119210201532681008916725760000,2269490668449378015103926633237693180422389760000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-56695025302533104,0,640476840806130724035666903040000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
