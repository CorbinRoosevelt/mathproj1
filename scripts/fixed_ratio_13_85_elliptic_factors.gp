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

\\ Alternative L=Q(i) factorization choice j3=1,j4=2.
\\ The two auxiliary Jacobians descend to Q; rank over Q(i) is
\\ rank(E^d/Q)+rank(E^{-d}/Q). We audit d in the rational candidate set.
HA1 = ellinit([0,0,0,-47230097173281792, -12547918688175268415668224]);
HA_10 = ellinit([0,0,0,-47230097173281792*10^2, -12547918688175268415668224*10^3]);
HA_m10 = ellinit([0,0,0,-47230097173281792*10^2, 12547918688175268415668224*10^3]);
HA_17 = ellinit([0,0,0,-47230097173281792*17^2, -12547918688175268415668224*17^3]);
HA_m17 = ellinit([0,0,0,-47230097173281792*17^2, 12547918688175268415668224*17^3]);
HA_170 = ellinit([0,0,0,-47230097173281792*170^2, -12547918688175268415668224*170^3]);
HA_m170 = ellinit([0,0,0,-47230097173281792*170^2, 12547918688175268415668224*170^3]);
print("HA d=1 / -1 ranks = ",ellrank(HA1,10)," / ",ellrank(ellinit([0,0,0,-47230097173281792,12547918688175268415668224]),10));
print("HA d=10 / -10 ranks = ",ellrank(HA_10,10)," / ",ellrank(HA_m10,10));
print("HA d=17 / -17 ranks = ",ellrank(HA_17,10)," / ",ellrank(HA_m17,10));
print("HA d=170 / -170 ranks = ",ellrank(HA_170,10)," / ",ellrank(HA_m170,10));

HB1 = ellinit([0,0,0,-61005095809782192,-15285057367148190020951424]);
HB_m1 = ellinit([0,0,0,-61005095809782192,15285057367148190020951424]);
HB_10 = ellinit([0,0,0,-61005095809782192*10^2,-15285057367148190020951424*10^3]);
HB_m10 = ellinit([0,0,0,-61005095809782192*10^2,15285057367148190020951424*10^3]);
HB_17 = ellinit([0,0,0,-61005095809782192*17^2,-15285057367148190020951424*17^3]);
HB_m17 = ellinit([0,0,0,-61005095809782192*17^2,15285057367148190020951424*17^3]);
HB_170 = ellinit([0,0,0,-61005095809782192*170^2,-15285057367148190020951424*170^3]);
HB_m170 = ellinit([0,0,0,-61005095809782192*170^2,15285057367148190020951424*170^3]);
print("HB d=1 / -1 ranks = ",ellrank(HB1,10)," / ",ellrank(HB_m1,10));
print("HB d=10 / -10 ranks = ",ellrank(HB_10,10)," / ",ellrank(HB_m10,10));
print("HB d=17 / -17 ranks = ",ellrank(HB_17,10)," / ",ellrank(HB_m17,10));
print("HB d=170 / -170 ranks = ",ellrank(HB_170,10)," / ",ellrank(HB_m170,10));

\\ Second L=Q(i) factorization choice j3=2,j4=2.
HC1 = ellinit([0,0,0,-46682033707193472,-12674011883500785631758336]);
HC_m1 = ellinit([0,0,0,-46682033707193472,12674011883500785631758336]);
HC_10 = ellinit([0,0,0,-46682033707193472*10^2,-12674011883500785631758336*10^3]);
HC_m10 = ellinit([0,0,0,-46682033707193472*10^2,12674011883500785631758336*10^3]);
HC_17 = ellinit([0,0,0,-46682033707193472*17^2,-12674011883500785631758336*17^3]);
HC_m17 = ellinit([0,0,0,-46682033707193472*17^2,12674011883500785631758336*17^3]);
HC_170 = ellinit([0,0,0,-46682033707193472*170^2,-12674011883500785631758336*170^3]);
HC_m170 = ellinit([0,0,0,-46682033707193472*170^2,12674011883500785631758336*170^3]);
print("HC d=1 / -1 ranks = ",ellrank(HC1,10)," / ",ellrank(HC_m1,10));
print("HC d=10 / -10 ranks = ",ellrank(HC_10,10)," / ",ellrank(HC_m10,10));
print("HC d=17 / -17 ranks = ",ellrank(HC_17,10)," / ",ellrank(HC_m17,10));
print("HC d=170 / -170 ranks = ",ellrank(HC_170,10)," / ",ellrank(HC_m170,10));

HD1 = ellinit([0,0,0,-60280085340381312,-15387911431296073671407616]);
HD_m1 = ellinit([0,0,0,-60280085340381312,15387911431296073671407616]);
HD_10 = ellinit([0,0,0,-60280085340381312*10^2,-15387911431296073671407616*10^3]);
HD_m10 = ellinit([0,0,0,-60280085340381312*10^2,15387911431296073671407616*10^3]);
HD_17 = ellinit([0,0,0,-60280085340381312*17^2,-15387911431296073671407616*17^3]);
HD_m17 = ellinit([0,0,0,-60280085340381312*17^2,15387911431296073671407616*17^3]);
HD_170 = ellinit([0,0,0,-60280085340381312*170^2,-15387911431296073671407616*170^3]);
HD_m170 = ellinit([0,0,0,-60280085340381312*170^2,15387911431296073671407616*170^3]);
print("HD d=1 / -1 ranks = ",ellrank(HD1,10)," / ",ellrank(HD_m1,10));
print("HD d=10 / -10 ranks = ",ellrank(HD_10,10)," / ",ellrank(HD_m10,10));
print("HD d=17 / -17 ranks = ",ellrank(HD_17,10)," / ",ellrank(HD_m17,10));
print("HD d=170 / -170 ranks = ",ellrank(HD_170,10)," / ",ellrank(HD_m170,10));
