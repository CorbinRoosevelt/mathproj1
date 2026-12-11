F=nfinit(z^2-209); r=Mod(z,z^2-209);
mk(s)=my(l=-(s^2-1)^2/(4*s^2)); ellinit([0,-(1+l),0,l,0],F);
s1=30+2*r; s1b=30-2*r; s2=(63+4*r)/5; s2b=(63-4*r)/5;
E=[mk(s1),mk(s1b),mk(s2),mk(s2b)];
cnt=Mat([0,0,0,0;0,0,0,0;0,0,0,0;0,0,0,0]);
depth(a,b)=my(k=0); while(k<12 && (a-b)%2^(k+1)==0, k++); k;
mind=matrix(4,4,i,j,99); eq=matrix(4,4);
{forprime(p=7,3000, if(kronecker(209,p)!=1,next); P=idealprimedec(F,p);
  for(t=1,#P, pr=P[t]; ap=vector(4,k,ellap(E[k],pr));
    bad=0; for(k=1,4, if(ellglobalred(E[k])[1]%p==0 || idealval(F,ellglobalred(E[k])[1],pr)>0, bad=1)); if(bad,next);
    for(i=1,4,for(j=i+1,4, dd=max(depth(ap[i],ap[j]),depth(ap[i],-ap[j])); mind[i,j]=min(mind[i,j],dd); if(abs(ap[i])==abs(ap[j]),eq[i,j]++)))))}
print("min 2-adic depth of a_P = +-a'_P (pairs 1:s1 2:s1bar 3:s2 4:s2bar):"); print(mind); print("count |a|=|a'|:"); print(eq);
