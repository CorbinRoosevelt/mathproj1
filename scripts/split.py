import cmath, cypari2
pari=cypari2.Pari()
p,r,s=31,5,1
def jac(q):
    g=int(pari(f'znprimroot({q})').lift())
    log=[0]*q; x=1
    for k in range(q-1): log[x]=k; x=x*g%q
    vals=[]
    for j in range(1,p):
        J=0
        for x in range(2,q):
            J+=cmath.exp(2j*cmath.pi*((j*r*log[x]+j*s*log[(1-x)%q])*((q-1)//p)%(q-1))/(q-1))
        vals.append(-J)  # Frobenius eigenvalue
    return vals
for q in [311,373]:
    v=jac(q)
    # group equal values
    groups=[]
    for z in v:
        for gp in groups:
            if abs(gp[0]-z)<1e-6: gp.append(z); break
        else: groups.append([z])
    print(q,"distinct",len(groups),"sizes",sorted(len(g) for g in groups))
    # char poly of the 10 distinct values
    import numpy as np
    c=np.poly([g[0] for g in groups])
    print(" charpoly coeffs:",[round(x.real) for x in c], "max imag",max(abs(x.imag) for x in c))
