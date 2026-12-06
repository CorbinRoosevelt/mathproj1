K=nfinit(y^2+1); E=ellinit([1,-1,0,-2,-1],K);
cj(z)=subst(lift(z),y,-y);
found=0;
{for(c=1,10, for(a=-40,40, for(b=0,40,
  u=Mod((a+b*y)/c^2,y^2+1);
  r=nfroots(K, x^2+lift(u)*x-lift(u^3-u^2-2*u-1));
  if(#r, P=[lift(u),r[1]]; S=elladd(E,P,[cj(P[1]),cj(P[2])]);
    print([a,b,c]," P=",P," trace=",S); found++; if(found>12,return())))))}
