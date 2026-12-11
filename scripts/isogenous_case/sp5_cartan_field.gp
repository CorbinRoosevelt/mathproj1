default(parisizemax, 4000000000);
num=(t+5)^3*(t^2-5)^3*(t^2+5*t+10)^3; den=(t^2+5*t+5)^5;
P5=polmodular(5);  \\ variables x,y
g=numerator(subst(P5,y,num/den));
f=factor(g);
for(i=1,#f~, print("deg in x ",poldegree(f[i,1],x), "  deg in t ",poldegree(f[i,1],t)));
q=0; for(i=1,#f~, if(poldegree(f[i,1],x)==2, q=f[i,1]));
D=poldisc(q,x); print(factor(D));
F=factor(D); r=D; for(i=1,#F~, r=r/F[i,1]^F[i,2]); r=simplify(r); print("constant: ",r, "  core:", core(numerator(r)*denominator(r)));
