// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (100,59).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 6519; V := 11800; W := 13481;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-147878118032142716,0,-21815750131927769428287385600000000,3226072072968947715810591370915224601723289600000000]);
T0 := E0![147878118032142716,0,1];
E := EllipticCurve([0,-591512472128570864,0,87263000527711077713149542400000000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_100_59_U6519_V11800";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-147878118032142716,0,-21815750131927769428287385600000000,3226072072968947715810591370915224601723289600000000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-591512472128570864,0,87263000527711077713149542400000000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
