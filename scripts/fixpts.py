# Count rho-fixed affine points of C: y^p = x^r(1-x) over F_l, l ≡ 1 mod 3p (so fibres split fully when c is a p-th power).
import sys
p=int(sys.argv[1]); r=next(u for u in range(2,p) if (u*u+u+1)%p==0); s=1
k=pow(r,-1,p); a0=(r*k-1)//p; b0=(s*k+r+s)//p
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
for l in [l for l in range(6*p+1,10**6,6*p) if isprime(l)][:3]:
    for eps in (1,-1):
        fixed=[]; ok=True
        for x in range(2,l):
            if x==1: continue
            c=pow(x,r,l)*(1-x)%l
            # p-th roots of c
            if pow(c,(l-1)//p,l)!=1: continue
            x2=pow(1-x,-1,l)
            if x2!=x: continue
            g=next(g for g in range(2,l) if all(pow(g,(l-1)//q,l)!=1 for q in {2,3,p} | {d for d in range(2,50) if (l-1)%d==0 and isprime(d)}))
            # find one root then multiply by zeta_p
            y0=next(y for y in range(1,l) if pow(y,p,l)==c)
            z=pow(g,(l-1)//p,l)
            for j in range(p):
                y=y0*pow(z,j,l)%l
                y2=eps*pow(y,k,l)*pow(pow(x,a0,l)*pow(1-x,b0,l),-1,l)%l
                if y2==y: fixed.append((x,y))
        # check rho maps C to C with this eps (on a random point)
        print(f"l={l} eps={eps}: fixed points {fixed}")
