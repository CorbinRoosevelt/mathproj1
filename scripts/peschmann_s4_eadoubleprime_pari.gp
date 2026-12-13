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
