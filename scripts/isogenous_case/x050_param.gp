default(seriesprecision,40);
f=x^6-4*x^5-10*x^3-4*x+1;
Ea=ellinit([1,0,1,-1,-2]); Eb=ellinit([1,1,1,-3,1]);
N=40; fa=Ser(concat(0,ellan(Ea,N)),q); fb=Ser(concat(0,ellan(Eb,N)),q);
L=[-4,-3,-2,-1,-1/2,-1/3,-1/4,1/4,1/3,1/2,1,2,3,4];
{for(i=1,#L, for(j=1,#L, a=L[i]; b=L[j]; g1=fa+a*fb; if(polcoef(g1,1,q)==0,next);
  X=b*(fa-fb)/g1; Z=q*deriv(X,q);
  r=Z^2/(g1^2*subst(f,x,X)); lam2=polcoef(r,0,q);
  if(valuation(r-lam2,q)>=20, print("a=",a," b=",b," lambda^2=",lam2))))}
\\ also x(inf)=inf: g1 = fa - fb
{for(i=1,#L, for(j=1,#L, a=L[i]; b=L[j]; g1=(fa-fb); X=(fa+a*fb)*b/g1; Z=q*deriv(X,q);
  r=Z^2/(g1^2*subst(f,x,X)); lam2=polcoef(r,0,q);
  if(valuation(r-lam2,q)>=20, print("INF a=",a," b=",b," lambda^2=",lam2))))}
