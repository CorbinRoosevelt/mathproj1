nf=nfinit(y^2+1); i=Mod(y,y^2+1);
odd(f)=my(F=nffactor(nf,f),r=1);for(k=1,#F~,if(F[k,2]%2,r*=F[k,1]));r;
\\ branch points of class h(x) (rational function): odd-mult finite roots + infinity parity
br(h)=my(n=numerator(h),d=denominator(h),o=odd(n*d),inf=(poldegree(n)-poldegree(d))%2); poldegree(o)+inf;
V=[u->u,u->-u,u->1/u,u->-1/u]; M=[u->u,u->(u+1)/(u-1),u->(u+i)/(u-i),u->i*u,u->i*(u+1)/(u-1),u->i*(u+i)/(u-i)];
{for(a=1,4,for(b=1,6, g=V[a](M[b](x)); c1=x*g; c2=(x^2+1)*(g^2+1); c3=(x^2-1)*(g^2-1);
  \\ genus of components: sum over nonempty subsets of characters of (branch/2 -1) for double covers, over span
  gen=0; ntriv=0; for(m=1,7, h=1; if(m%2,h*=c1); if((m\2)%2,h*=c2); if((m\4)%2,h*=c3); nb=br(h); if(nb==0,ntriv++); if(nb>0,gen+=nb/2-1));
  dim=3-round(log(ntriv+1)/log(2)); \\ rank of span
  printf("g=%s  rank=%d  genus(component)=%s\n", g, dim, gen/(ntriv+1))))}
