// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (68,7).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 4575; V := 952; W := 4673;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,1745793156039172,0,22986726480988028676207804416,40130069770253300630568588042543789010583552]);
T0 := E0![-1745793156039172,0,1];
E := EllipticCurve([0,6983172624156688,0,-91946905923952114704831217664,0]);
T := E![-6996314815203344,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_68_7_U4575_V952";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,1745793156039172,0,22986726480988028676207804416,40130069770253300630568588042543789010583552];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,6983172624156688,0,-91946905923952114704831217664,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
