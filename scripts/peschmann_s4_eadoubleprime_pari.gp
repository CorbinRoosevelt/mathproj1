default(realprecision, 80);
E = ellinit([1,-144,0,1548,396]);
print("E_A'' = ", E);
print("global reduction data = ", ellglobalred(E));
print("E_A'' global root number = ", ellrootno(E));
print("E_A'' ellrank effort 0 = ", ellrank(E));
print("E_A'' ellrank effort 10 = ", ellrank(E,10));
print("E_A'' analytic rank and leading derivative = ", ellanalyticrank(E));

Ep = ellinit([0,431,0,-23520,0]);
print("E_A' global root number = ", ellrootno(Ep));
print("E_A' ellrank effort 10 = ", ellrank(Ep,10));

J = ellinit([0,3448,0,4477456,0]);
print("M-196 Jacobian J = ", J);
print("M-196 Jacobian global reduction data = ", ellglobalred(J));
print("M-196 Jacobian global root number = ", ellrootno(J));
print("M-196 Jacobian ellrank effort 0 = ", ellrank(J));
print("M-196 Jacobian ellrank effort 10 = ", ellrank(J,10));
/* Enumerate a basis of the everywhere locally soluble 2-covers of J. */
Jcovers = ell2cover(J);
print("M-196 Jacobian locally soluble 2-cover basis size = ", #Jcovers);
if(#Jcovers != 3, error("unexpected 2-cover basis dimension"));
for(i=1,#Jcovers, print(Jcovers[i][1]));
R196 = 2*x^4 - 1724*x^2 - 188160;
print("M-196 defining quartic = ", R196);
print("M-196 quartic exact match in ell2cover basis = ", sum(i=1,#Jcovers, if(Jcovers[i][1] == R196,1,0)));