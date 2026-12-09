// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (65,48).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1921; V := 6240; W := 6529;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-12074622035527676,0,-145793530154952893693857628160000,1760401771846362921400910784266372523396956160000]);
T0 := E0![12074622035527676,0,1];
E := EllipticCurve([0,-48298488142110704,0,583174120619811574775430512640000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_65_48_U1921_V6240";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-12074622035527676,0,-145793530154952893693857628160000,1760401771846362921400910784266372523396956160000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-48298488142110704,0,583174120619811574775430512640000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
