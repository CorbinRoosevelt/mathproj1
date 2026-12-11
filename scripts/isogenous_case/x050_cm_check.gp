\p 60
Ea=ellinit([1,0,1,-1,-2]); Eb=ellinit([1,1,1,-3,1]);
M=4000; A=ellan(Ea,M); B=ellan(Eb,M);
FF(t)={my(q=exp(2*Pi*I*t),s=0.,u=0.,ds=0.,du=0.,qn=1.); for(n=1,M, qn*=q; s+=A[n]*qn; u+=B[n]*qn; ds+=n*A[n]*qn; du+=n*B[n]*qn);
  my(c=2*Pi*I); [(s+u)/(u-s), c*((ds+du)*(u-s)-(s+u)*(du-ds))/(u-s)^2]};
newt(t0,target)={my(t=t0,w); for(k=1,80, w=FF(t); if(abs(w[1]-target)<1e-45,return(t)); if(abs(w[2])<1e-30,return(0)); t=t-(w[1]-target)/w[2]; if(imag(t)<0.015||imag(t)>3,return(0))); 0};
{for(re=0,40, for(ii=1,10, t0=re/40+I*(0.02+ii*0.05); r=newt(t0,I);
  if(r!=0, d=algdep(r,2); print("algdep=",d, "   j=",round(real(ellj(r))*1.)," + ",round(imag(ellj(r)))))))}
