f=x^6-4*x^5-10*x^3-4*x+1;
H=hyperellcharpoly(Mod(1,3)*f); \\ check vs 50a*50b
Ea=ellinit([1,0,1,-1,-2]); Eb=ellinit([1,1,1,-3,1]);
print("50a cond ",ellglobalred(Ea)[1]," 50b cond ",ellglobalred(Eb)[1]);
for(p=3,40, if(isprime(p)&&p!=5, ch=hyperellcharpoly(Mod(1,p)*f); pr=(x^2-ellap(Ea,p)*x+p)*(x^2-ellap(Eb,p)*x+p); print(p," ",ch==pr)));
g=x^3-4*x^2-3*x-2;
for(s=-1,1,if(s==0,next); q=g*(x+2*s); W=ellfromeqn(y^2-q); E=ellinit(W); print("sign ",s,": cond ",ellglobalred(E)[1]," rank ",ellrank(E)[1..2]," tors ",elltors(E)[1], " isog to 50b? ", ellap(E,3)==ellap(Eb,3) && ellap(E,7)==ellap(Eb,7) && ellap(E,11)==ellap(Eb,11)));
