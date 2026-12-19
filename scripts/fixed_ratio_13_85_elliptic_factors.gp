\\ Exact elliptic factors in the 13/85 genus-five decomposition.
\\ PARI/GP rank bounds are unconditional when the first two entries agree.

E1 = ellinit([0, 28562, 0, -114244, -3263037128]);
E2 = ellinit([0, 29576, 0, -(8840^2), -29576*(8840^2)]);
E3 = ellinit([0, 208916744, 0, -(9768200^2), -208916744*(9768200^2)]);

for(i=1,3,
  E = [E1,E2,E3][i];
  print("E",i," conductor data = ",ellglobalred(E)[1]);
  print("E",i," root number = ",ellrootno(E));
  print("E",i," rank bounds = ",ellrank(E,10));
  print("E",i," torsion = ",elltors(E));
  print("E",i," generators = ",ellgenerators(E));
);
