// Fresh Magma Calculator replay for CA E_Z(80,33).
// Fixed local PRNG seed; no SetClassGroupBounds/GRH setting is used.
SetSeed(20260908);
SetVerbose("cbrank", 1);

U := 5311;
V := 5280;
W := 7489;
a := U^4 + V^4;
b := U^4 * V^4;
assert W^2 eq U^2 + V^2;
assert a eq 1572824296131841;
assert b eq 618359298485483766127656960000;

E := EllipticCurve([0,a,0,b,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "E_Z_CA_80_33_RAW_SPLIT";
print "UVW", U, V, W;
print "A_B", a, b;
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E, T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
