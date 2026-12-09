// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (59,24).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 2905; V := 2832; W := 4057;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-229723372278908,0,28377275429602341545664577536,-6518923407775647654485288608343587383410688]);
T0 := E0![229723372278908,0,1];
E := EllipticCurve([0,-918893489115632,0,-113509101718409366182658310144,0]);
T := E![-110290399047184,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_59_24_U2905_V2832";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-229723372278908,0,28377275429602341545664577536,-6518923407775647654485288608343587383410688];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-918893489115632,0,-113509101718409366182658310144,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
