q=(x-2)*(x^3-4*x^2-3*x-2);
for(n=-2000,2000, for(d=1,60, if(gcd(n,d)!=1,next); X=n/d; v=subst(q,x,X); if(issquare(v), print("X=",X," Y=+-",sqrtint(numerator(v))/sqrtint(denominator(v)), "   X^2-4 = ", X^2-4, "  core ",core(numerator(X^2-4)*denominator(X^2-4))))));
