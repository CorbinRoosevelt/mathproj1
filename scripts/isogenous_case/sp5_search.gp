\\ t on circle t^2+y^2=20: param from (4,2): t = 4 - 2k*(...)  use standard: points (4,2)+ line slope k
js(t)=(t+5)^3*(t^2-5)^3*(t^2+5*t+10)^3/(t^2+5*t+5)^5;
res=List();
{forstep(den=1,200,1, for(num=-400,400, if(gcd(num,den)!=1,next); k=num/den;
  \\ line through (4,2): (t,y)=(4+s,2+k s); (4+s)^2+(2+k s)^2=20 => s(8+4k + s(1+k^2))=0
  s=-(8+4*k)/(1+k^2); t=4+s; if(t^2+5*t+5==0,next);
  j=js(t);

  rr=nfroots(,(u+16)^3-j*u);
  if(#rr, listput(res,[t,j,rr]); print("t=",t,"  j=",j,"  u=",rr))))}
print(#res," hits");
