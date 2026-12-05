import numpy as np
def zerosets(p):
    k=np.arange(1,p,dtype=np.int64)
    T=np.array([[pow(t,int(x),p) for x in k] for t in range(2,p-1)],dtype=np.int64)
    ms=list(range(3,p-1,2))
    M=np.array([[pow(int(x),m,p) for x in k] for m in ms],dtype=np.int64)
    C=(T@M.T)%p
    return ms,C==0
tot=0;exp=0
for p in [101,151,199,251,307,401,503,601,701,809,907,1009]:
    ms,Z=zerosets(p)
    c=int((Z[:,:-1]&Z[:,1:]).sum())
    e=Z.sum()**2/Z.size/1.0  # rough: pairs expected if independent ~ (#zeros)^2/(#cells)*(#pairs per row)/...
    rate=Z.mean(); expc=rate*rate*Z.shape[0]*(Z.shape[1]-1)
    tot+=c; exp+=expc
    print(p, "zeros",int(Z.sum()), "consecutive pairs",c, "expected if indep %.2f"%expc)
print("total",tot,"expected %.1f"%exp)
