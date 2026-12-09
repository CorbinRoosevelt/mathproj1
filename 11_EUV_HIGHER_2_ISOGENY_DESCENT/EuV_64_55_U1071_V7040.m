// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (64,55).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 1071; V := 7040; W := 7121;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-19645554744257276,0,-385947793512417073367571496960000,7582158505873492763126590892829424902691880960000]);
T0 := E0![19645554744257276,0,1];
E := EllipticCurve([0,-78582218977029104,0,1543791174049668293470285987840000,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_64_55_U1071_V7040";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-19645554744257276,0,-385947793512417073367571496960000,7582158505873492763126590892829424902691880960000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-78582218977029104,0,1543791174049668293470285987840000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
