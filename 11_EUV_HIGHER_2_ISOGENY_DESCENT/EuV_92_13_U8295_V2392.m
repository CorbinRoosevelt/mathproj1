// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (92,13).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 8295; V := 2392; W := 8633;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,18675727245971332,0,9850919036771173569922840395776,183973077052885075960256920493200718524429893632]);
T0 := E0![-18675727245971332,0,1];
E := EllipticCurve([0,74702908983885328,0,-39403676147084694279691361583104,0]);
T := E![-75226708006747664,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_92_13_U8295_V2392";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,18675727245971332,0,9850919036771173569922840395776,183973077052885075960256920493200718524429893632];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,74702908983885328,0,-39403676147084694279691361583104,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
