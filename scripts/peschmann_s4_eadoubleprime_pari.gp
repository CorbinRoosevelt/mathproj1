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

J = ellinit([0,3448,0,4477456,0]);
print("M-196 Jacobian J = ", J);
/* Peschmann Paper 1 specialization s=1/4 (equivalent to s=4):
   c=161/289, V=480/289. E_A' is first translated to
   y^2=x^3-(289/120)x^2+(25921/57600)x. Its 2-isogenous
   target is obtained by quotienting at the root 49/240. */
EAp = ellinit([0,-289/120,0,25921/57600,0]);
EAp2 = ellinit([0,431/120,0,279841/57600,0]);
EAp_rank = ellrank(EAp);
EAp2_rank = ellrank(EAp2);
/* Actual Jacobian model of the paper's quartic quotient
   E'_A: u^2=eta^4-4 eta^2+(A+2), obtained by
   z=u+eta^2, X=2z-4, Y=2 eta X. */
F1 = ellinit([0,2312/289,0,414736/83521,0]);
/* The 2-isogenous target via the root -196/289. */
F2 = ellinit([0,-3448/289,0,4477456/83521,0]);
F1_rank = ellrank(F1);
F2_rank = ellrank(F2);
print("Actual Peschmann quartic E_A' Jacobian ellrank = ", F1_rank);
print("Actual quartic E_A' 2-isogenous target ellrank = ", F2_rank);
print("Actual quartic E_A' Jacobian j = ", F1.j);
print("Actual quartic target j = ", F2.j);
print("Peschmann s=4 E_A' ellrank = ", EAp_rank);
print("Peschmann s=4 2-isogenous target ellrank = ", EAp2_rank);
if(EAp_rank != [0,0,0,[]], error("unexpected Peschmann E_A' rank output"), 0);
if(EAp2_rank != [0,0,0,[]], error("unexpected Peschmann target rank output"), 0);
/* E_A' has three rational 2-torsion points (T=2); target has
   only one (T=1). For both, rank=0 and s=0 imply Sha[2]=0. */
print("Peschmann E_A' Sha[2] dimension = ", EAp_rank[2] + 2 + EAp_rank[3] - 2);
print("Peschmann target Sha[2] dimension = ", EAp2_rank[2] + 1 + EAp2_rank[3] - 1);
print("Peschmann s=4 E_A' j = ", EAp.j);
print("Peschmann s=4 target j = ", EAp2.j);
print("M-199 E and Peschmann E_A' have same j = ", E.j == EAp.j);
print("M-199 J and Peschmann target have same j = ", J.j == EAp2.j);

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
