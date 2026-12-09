// Clean fixed-seed no-GRH higher-descent proposal run: EuV fiber (79,28).
// The rank routine is applied to the exact Q-isogenous full-E[2] codomain.
SetSeed(20260908);
SetVerbose("cbrank", 2);
U := 5457; V := 4424; W := 7025;
assert W^2 eq U^2 + V^2;
E0 := EllipticCurve([0,482684064705796,0,12349072068107309134084997120000,5960700301178846430326333688910550307307520000]);
T0 := E0![-482684064705796,0,1];
E := EllipticCurve([0,1930736258823184,0,-49396288272429236536339988480000,0]);
T := E![-8059606911530000,0,1];
print "FIXED_LOCAL_SEED", 20260908;
print "TARGET", "EuV_79_28_U5457_V4424";
print "UVW", U, V, W;
print "ORIGINAL_RAW_AINVS", [0,482684064705796,0,12349072068107309134084997120000,5960700301178846430326333688910550307307520000];
print "ORIGINAL_T", T0;
print "ISOGENOUS_AINVS", [0,1930736258823184,0,-49396288272429236536339988480000,0];
print "T", T;
print "2T", 2*T;
r, im1, im2 := TwoPowerIsogenyDescentRankBound(E,T : Cutoff:=0, MaxSteps:=6);
print "RESULT rankbound", r;
print "IMAGE_DIMS_phi", im1;
print "IMAGE_DIMS_dual", im2;
