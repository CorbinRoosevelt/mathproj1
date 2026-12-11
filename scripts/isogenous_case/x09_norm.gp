\\ l = 3: X_0(9) Hauptmodul t=(eta(tau)/eta(9tau))^3 satisfies t*w9(t)=27; need N(t)=27 in Q(i): impossible (3 inert).
tau=0.1+0.9*I; t9(z)=(eta(z,1)/eta(9*z,1))^3; print(t9(tau)*t9(-1/(9*tau)));
print("27 a norm from Q(i)? ", bnfisnorm(bnfinit(y^2+1),27));
