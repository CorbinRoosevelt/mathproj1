\\ Explicit Delta(2,3,8) in SL2(R) and its invariant quaternion algebra over F = Q(sqrt 2).
default(realprecision, 80);
c8 = cos(Pi/8);
bb = c8 + sqrt(c8^2 - 3/4); cc = bb - 2*c8;
x = [0,-1;1,0]; y = [1/2, bb; cc, 1/2];
print("tr x=", trace(x), " tr y=", trace(y), " det y=", matdet(y), " tr xy=", trace(x*y), " vs 2cos(pi/8)=", 2*c8);
g = y^2; h = (x*y)^2;
a = trace(g)^2 - 4; b = trace(g*h*g^-1*h^-1) - 2;
print("tr g=", trace(g), " tr h=", trace(h));
print("Hilbert symbol (", a, ", ", b, ")");
print("minpoly(b): ", algdep(b, 2));
F = nfinit(w^2-2);
\\ b as element of F: solve b = u + v sqrt2
q = algdep(b,2);
