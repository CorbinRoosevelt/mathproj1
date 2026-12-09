// Independent fresh Magma Calculator replay for CA E_Z(94,93).
// Fixed local PRNG seed. No GRH/class-group-bound setting is used.
SetSeed(20260908);
SetVerbose("cbrank", 1);

U := 187;
V := 17484;
W := 17485;
a := U^4 + V^4;
b := U^4 * V^4;
assert W^2 eq U^2 + V^2;
assert a eq 93446533836176497;
assert b eq 114269313277695163211940096;

E := EllipticCurve([0,a,0,b,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "E_Z_CA_94_93_RAW_SPLIT";
print "UVW", U, V, W;
print "A_B", a, b;
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E, T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
