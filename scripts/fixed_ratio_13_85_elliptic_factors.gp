\\ Elliptic factors of the 13/85 genus-five curve.
\\ J(C) is isogenous to E_f x E_g x J(D), with E_f ~= E_g.
\\ The genus-three D has three genus-one V4 quotients.
\\ PARI ellrank bounds are unconditional when the first two entries agree.

x='x;
E1 = ellinit([0, 28562, 0, -114244, -3263037128]);
E0 = ellinit([0, 7056, 0, -1221025, 0]);
EDsigma = ellinit(ellfromeqn(y^2 - (169*x^2+28562*x+169)*(7225*x^2-13774*x+7225)));
EDtau = ellinit(ellfromeqn(y^2 - (169*x^2+28224)*(7225*x^2-28224)));
EDtautau = ellinit(ellfromeqn(y^2 - (169*x^2+28900)*(7225*x^2+676)));

Es = [E1,E0,EDsigma,EDtau,EDtautau];
for(k=1,5,{
  E = Es[k];
  print("factor ",k," conductor = ",ellglobalred(E)[1]);
  print("factor ",k," root number = ",ellrootno(E));
  print("factor ",k," rank bounds = ",ellrank(E,10));
  print("factor ",k," torsion = ",elltors(E));
});

\\ The correct auxiliary quartics from the diagonal-model covering are
\\ H1: y^2=(t^2+169)(t^2+14280*t+85^4)
\\ H2: y^2=(t^2+13^6)(t^2+14280*t+85^4).
\\ Their binary-quartic Jacobians are given by y^2=x^3+A*x+B below.
\\ The possible product twists are contained in {1,10,17,170}.
H1 = ellinit([0,0,0,-73572985002666672,7681108547667309709470336]);
H1_10 = ellinit([0,0,0,-73572985002666672*10^2,7681108547667309709470336*10^3]);
H1_17 = ellinit([0,0,0,-73572985002666672*17^2,7681108547667309709470336*17^3]);
H1_170 = ellinit([0,0,0,-73572985002666672*170^2,7681108547667309709470336*170^3]);
H2 = ellinit([0,0,0,-89717006217646512,9361490125634515887359616]);
H2_10 = ellinit([0,0,0,-89717006217646512*10^2,9361490125634515887359616*10^3]);
H2_17 = ellinit([0,0,0,-89717006217646512*17^2,9361490125634515887359616*17^3]);
H2_170 = ellinit([0,0,0,-89717006217646512*170^2,9361490125634515887359616*170^3]);
print("H1 twist 1 rank bounds = ",ellrank(H1,10)," torsion = ",elltors(H1));
print("H1 twist 10 rank bounds = ",ellrank(H1_10,10)," torsion = ",elltors(H1_10));
print("H1 twist 17 rank bounds = ",ellrank(H1_17,10)," torsion = ",elltors(H1_17));
print("H1 twist 170 rank bounds = ",ellrank(H1_170,10)," torsion = ",elltors(H1_170));
print("H2 twist 1 rank bounds = ",ellrank(H2,10)," torsion = ",elltors(H2));
print("H2 twist 10 rank bounds = ",ellrank(H2_10,10)," torsion = ",elltors(H2_10));
print("H2 twist 17 rank bounds = ",ellrank(H2_17,10)," torsion = ",elltors(H2_17));
print("H2 twist 170 rank bounds = ",ellrank(H2_170,10)," torsion = ",elltors(H2_170));
