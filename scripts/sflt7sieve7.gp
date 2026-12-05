\\ 7-adic condition for the survivors of sflt7sieve.gp.  In Q_7(zeta_7), U_1^7 = U_8, and
\\ mu_6 are 7th powers, so a unit a is a 7th power iff a^6 = 1 mod lambda^8, lambda = 1-zeta.
\\ For d = 1 (7 | x+y) one has v_lambda(x + y z) = 1 exactly.
K = nfinit(polcyclo(7,z));
B = bnfinit(polcyclo(7,z),1);
U = B.fu;
tu = B.tu[2];
pr = idealprimedec(K, 7)[1];
twist(t) = tu^t[1] * U[1]^t[2] * U[2]^t[3] * (1-z)^t[4];
surv = [[0,0,0,0],[0,0,0,1],[0,1,0,0],[0,5,2,1],[1,0,0,0],[1,2,5,0],[6,5,2,1],[6,6,2,1]];
{
for(i=1,#surv, my(t = surv[i], m = twist(t), ok = 0, a, hit = []);
  for(x=0,48, for(y=0,48, if(x%7==0 && y%7==0, next);
     if(((x+y)%7==0) != (t[4]==1), next);
     a = Mod(lift((x + y*z)/m), polcyclo(7,z));
     if(nfeltval(K, lift(a^6 - 1), pr) >= 8, ok = 1; hit = [x,y]; break)); if(ok, break));
  print(t, "  7-adically possible: ", ok, "  e.g. (x,y) mod 49 = ", hit));
}
\\ classes of the trivial points
cls(a) = {my(r = bnfisunit(B, a)); r}
print("1+z  : ", bnfisunit(B, 1+z));
print("z    : ", bnfisunit(B, z));
print("(1-z): unit part of class d=1 is trivial by definition");
