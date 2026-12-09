// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (71,46).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 2925; V := 6532; W := 7157;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,-14271004619570108,0,-203575844012050113352166320881664,2905231810328850876586261004981439933271219699712]);
T0 := E0![14271004619570108,0,1];
E := EllipticCurve([0,-57084018478280432,0,814303376048200453408665283526656,0]);
T := E![0,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_71_46_U2925_V6532";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,-14271004619570108,0,-203575844012050113352166320881664,2905231810328850876586261004981439933271219699712];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,-57084018478280432,0,814303376048200453408665283526656,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
