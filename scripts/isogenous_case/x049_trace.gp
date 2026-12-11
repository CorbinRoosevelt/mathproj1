\\ l = 7: no P in X_0(49)(Q(i)) with P + conj(P) = T (the cusp 0); see docs/10.
K=nfinit(y^2+1); E=ellinit([1,-1,0,-2,-1],K); G=[0,Mod(-y,y^2+1)]; T=[2,-1];
print("tors over K: ",elltors(E));
print("rank of -1 twist: ",ellrank(ellinit(elltwist(ellinit([1,-1,0,-2,-1]),-4)))[1..2]);
for(i=0,1,for(j=0,1, Q=elladd(E,ellmul(E,G,i),ellmul(E,T,j)); print([i,j]," in 2E(K): ",ellisdivisible(E,Q,2))));
