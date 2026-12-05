# Jacobi sums J(chi^{ja}, chi^{jb}) over F_{q^2}, chi of order p, for q ≡ -1 mod p.
# Brief claims J = +q (pure Gauss sums, f=2), so Frobenius eigenvalue -J = -q.
import cmath
def run(p,q,a,b):
    # F_{q^2} = F_q[w]/(w^2 - n), n a non-residue
    n=next(x for x in range(2,q) if pow(x,(q-1)//2,q)==q-1)
    mul=lambda u,v: ((u[0]*v[0]+n*u[1]*v[1])%q,(u[0]*v[1]+u[1]*v[0])%q)
    Q=q*q-1
    # find generator
    def pw(u,e):
        r=(1,0)
        while e:
            if e&1: r=mul(r,u)
            u=mul(u,u); e>>=1
        return r
    fac=[d for d in range(2,Q+1) if Q%d==0 and all(d%k for k in range(2,int(d**.5)+1))]
    g=next((x,y) for x in range(q) for y in range(1,q) if all(pw((x,y),Q//d)!=(1,0) for d in fac))
    log={}; u=(1,0)
    for k in range(Q): log[u]=k; u=mul(u,g)
    z=cmath.exp(2j*cmath.pi/p)
    out=[]
    for j in range(1,p):
        J=0
        for x,k in log.items():
            y=((1-x[0])%q,(-x[1])%q)
            if y==(0,0): continue
            e=(j*a*k+j*b*log[y])*(Q//p)%Q   # chi(g)=zeta_Q^{Q/p}
            J+=cmath.exp(2j*cmath.pi*((j*a*k+j*b*log[y])%p)/p)
        out.append(round(J.real) if abs(J.imag)<1e-6 else J)
    return out
for q in [61, 433]:
    r=run(31,q,5,1); print(q, set(r))
