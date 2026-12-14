default(realprecision, 80);
E = ellinit([1,-144,0,1548,396]);
print("E_A'' = ", E);
print("global reduction data = ", ellglobalred(E));
print("E_A'' global root number = ", ellrootno(E));
E_rank0 = ellrank(E);
E_rank10 = ellrank(E,10);
print("E_A'' ellrank effort 0 = ", E_rank0);
print("E_A'' ellrank effort 10 = ", E_rank10);
/* E_A'' has full rational 2-torsion: roots 0,49,529, so T=2.
   PARI: r2=C-T-s and C=T+R+S. Since R=0, S=r2+s. */
T_E = 2;
C_E = E_rank0[2] + T_E + E_rank0[3];
S_E = C_E - T_E;
print("E Sha data T,C,S,s,d2 = ", [T_E,C_E,S_E,E_rank0[3],S_E-E_rank0[3]]);
print("E_A'' analytic rank and leading derivative = ", ellanalyticrank(E));

Ep = ellinit([0,431,0,-23520,0]);
print("E_A' global root number = ", ellrootno(Ep));
print("E_A' ellrank effort 10 = ", ellrank(Ep,10));

print("LMFDB/Cremona identification E = ", ellidentify(E));
print("LMFDB/Cremona identification F1 = ", ellidentify(F1));
print("LMFDB/Cremona identification F2 = ", ellidentify(F2));
J = ellinit([0,3448,0,4477456,0]);
print("LMFDB/Cremona identification J = ", ellidentify(J));
print("M-196 Jacobian J = ", J);
/* Exact Jacobian of the paper's quartic quotient
   E'_A: u^2=eta^4-4 eta^2+(A+2), from
   z=u+eta^2, X=2z-4, Y=2 eta X. */
F1 = ellinit([0,2312/289,0,414736/83521,0]);
/* The 2-isogenous target via the root -196/289. */
F2 = ellinit([0,-3448/289,0,4477456/83521,0]);
F1_rank = ellrank(F1);
F2_rank = ellrank(F2);
print("Actual quartic Jacobian ellrank = ", F1_rank);
print("Actual quartic 2-isogenous target ellrank = ", F2_rank);
/* PARI's identities: C=T+R+S and r2=C-T-s.
   Hence S=r2+s-R.  Vanishing S rules out all 2-primary Sha,
   not just elements killed by 2. */
T_F1 = 2;
T_F2 = 1;
S_F1 = F1_rank[2] + F1_rank[3] - F1_rank[1];
S_F2 = F2_rank[2] + F2_rank[3] - F2_rank[1];
print("Actual F1 Sha data [T,R,s,S] = ", [T_F1,F1_rank[1],F1_rank[3],S_F1]);
print("Actual F2 Sha data [T,R,s,S] = ", [T_F2,F2_rank[1],F2_rank[3],S_F2]);
if(S_F1 != 0, error("unexpected F1 Sha[2] dimension"), 0);
if(S_F2 != 0, error("unexpected F2 Sha[2] dimension"), 0);
if(F1_rank[1] != 1, error("unexpected F1 lower rank"), 0);
if(F1_rank[2] != 1, error("unexpected F1 upper rank"), 0);
if(F1_rank[3] != 0, error("unexpected F1 Sha invariant"), 0);
if(F2_rank[1] != 1, error("unexpected F2 lower rank"), 0);
if(F2_rank[2] != 1, error("unexpected F2 upper rank"), 0);
if(F2_rank[3] != 0, error("unexpected F2 Sha invariant"), 0);
print("Actual quartic Jacobian j = ", F1.j);
print("Actual quartic target j = ", F2.j);
/* Companion script model and its 2-isogenous target. These are
   different quadratic twists from F1,F2; see M-201. */
Ecode = ellinit([0,289/240,0,-1,-289/240]);
Ecode2 = ellinit([0,431/120,0,279841/57600,0]);
Ecode_rank = ellrank(Ecode);
Ecode2_rank = ellrank(Ecode2);
print("Peschmann companion-code Weierstrass model ellrank = ", Ecode_rank);
print("Companion-code 2-isogenous target ellrank = ", Ecode2_rank);
if(Ecode_rank != [0,0,0,[]], error("unexpected companion-code model output"), 0);
if(Ecode2_rank != [0,0,0,[]], error("unexpected companion-code target output"), 0);
print("Companion-code model j = ", Ecode.j);
print("Companion-code target j = ", Ecode2.j);
print("M-199 E and code model have same j = ", E.j == Ecode.j);
print("M-199 J and code target have same j = ", J.j == Ecode2.j);
c6code = -(4*289/240)^3 + 36*(4*289/240)*(2*(-1)) - 216*(4*(-289/240));
c6F1 = -(4*2312/289)^3 + 36*(4*2312/289)*(2*414736/83521);
print("c6(code)/c6(actual quartic Jacobian) = ", c6code/c6F1);

c6code2 = -(4*431/120)^3 + 36*(4*431/120)*(2*279841/57600);
c6F2 = -(4*(-3448/289))^3 + 36*(4*(-3448/289))*(2*4477456/83521);
print("c6(code target)/c6(actual target) = ", c6code2/c6F2);
if(F1.j != E.j, error("F1 and E j-invariants differ"), 0);
if(F2.j != J.j, error("F2 and J j-invariants differ"), 0);
if(Ecode.j != F1.j, error("code model and F1 j-invariants differ"), 0);
if(Ecode2.j != F2.j, error("code target and F2 j-invariants differ"), 0);
if(c6code/c6F1 != -24137569/884736000, error("unexpected code-model twist class"), 0);
if(c6code2/c6F2 != -24137569/884736000, error("unexpected target twist class"), 0);


print("M-196 Jacobian global reduction data = ", ellglobalred(J));
print("M-196 Jacobian global root number = ", ellrootno(J));
J_rank0 = ellrank(J);
J_rank10 = ellrank(J,10);
print("M-196 Jacobian ellrank effort 0 = ", J_rank0);
print("M-196 Jacobian ellrank effort 10 = ", J_rank10);
/* J has exactly one rational 2-torsion point: the quadratic factor
   X^2+3448X+4477456 has negative discriminant. Hence T=1. */
T_J = 1;
C_J = J_rank0[2] + T_J + J_rank0[3];
S_J = C_J - T_J;
print("J Sha data T,C,S,s,d2 = ", [T_J,C_J,S_J,J_rank0[3],S_J-J_rank0[3]]);
/* Enumerate a basis of the everywhere locally soluble 2-covers of J. */
Jcovers = ell2cover(J);
print("M-196 Jacobian locally soluble 2-cover basis size = ", #Jcovers);
for(i=1,#Jcovers, print(Jcovers[i][1]));
R196 = 2*x^4 - 1724*x^2 - 188160;
print("M-196 defining quartic = ", R196);
print("M-196 quartic exact match in ell2cover basis = ", sum(i=1,#Jcovers, if(Jcovers[i][1] == R196,1,0)));
