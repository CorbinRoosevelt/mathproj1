// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (73,32).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 4305; V := 4672; W := 6353;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-2437655323613948,0,-4054584077061269770794333896704,9883678460488750238859410414779477462605627392]);
T0 := E0![2437655323613948,0,1];
E := EllipticCurve([0,-9750621294455792,0,16218336308245079083177335586816,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_73_32_U4305_V4672";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-2437655323613948,0,-4054584077061269770794333896704,9883678460488750238859410414779477462605627392];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-9750621294455792,0,16218336308245079083177335586816,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
