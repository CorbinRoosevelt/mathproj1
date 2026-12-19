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

\\ The rational-factorization auxiliary curve H has binary quartic
\\ (t^2+169)(85*t^2+168*t+85). Its Jacobian is
\\ y^2=x^3-5646921264*x+162126289411200.
\\ The covering Selmer classes found in the companion audit are 1,10,17,170.
EH1 = ellinit([0,0,0,-5646921264,162126289411200]);
EH10 = ellinit([0,0,0,-5646921264*10^2,162126289411200*10^3]);
EH17 = ellinit([0,0,0,-5646921264*17^2,162126289411200*17^3]);
EH170 = ellinit([0,0,0,-5646921264*170^2,162126289411200*170^3]);
print("H twist 1 rank bounds = ",ellrank(EH1,10)," torsion = ",elltors(EH1));
print("H twist 10 rank bounds = ",ellrank(EH10,10)," torsion = ",elltors(EH10));
print("H twist 17 rank bounds = ",ellrank(EH17,10)," torsion = ",elltors(EH17));
print("H twist 170 rank bounds = ",ellrank(EH170,10)," torsion = ",elltors(EH170));
