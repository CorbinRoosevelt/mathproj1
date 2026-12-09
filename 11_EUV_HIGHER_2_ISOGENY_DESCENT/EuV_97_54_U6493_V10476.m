// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (97,54).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 6493; V := 10476; W := 12325;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-89244945899452604,0,-7914114786118337015290019665920000,706294745929188903150063244686144778122954055680000]);
T0 := E0![89244945899452604,0,1];
E := EllipticCurve([0,-356979783597810416,0,31656459144473348061160078663680000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_97_54_U6493_V10476";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-89244945899452604,0,-7914114786118337015290019665920000,706294745929188903150063244686144778122954055680000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-356979783597810416,0,31656459144473348061160078663680000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
