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
