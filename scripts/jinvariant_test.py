import numpy as np, cypari2; pari=cypari2.Pari()
CM=[0,1728,-3375,8000,-32768,54000,287496,-884736,-12288000,16581375,-884736000,-147197952000,-262537412640768000]
def events(p):
    k=np.arange(1,p,dtype=np.int64); ts=list(range(2,p-1))
    T=np.array([[pow(t,int(x),p) for x in k] for t in ts],dtype=np.int64)
    ms=list(range(2,p-2,2)); M=np.array([[pow(int(x),m,p) for x in k] for m in ms],dtype=np.int64)
    Z=((T@M.T)%p)==0; idx={t:i for i,t in enumerate(ts)}; out=[]
    for t in ts:
        if t in (2,(p+1)//2,p-1) or (t*t-t+1)%p==0: continue
        u=(1-t)%p
        if u in idx:
            for j in np.nonzero(Z[idx[t]]&Z[idx[u]])[0]: out.append((t,ms[j]))
    return out
hits=0; n=0; nonCM=[]
for p in [int(q) for q in pari('primes([11,420])')]:
    for t,m in events(p):
        num=256*pow(t*t-t+1,3,p)%p; den=(t*t*(t-1)*(t-1))%p
        j=num*pow(den,p-2,p)%p
        cm=[c for c in CM if c%p==j]
        n+=1; hits+=bool(cm)
        print(p,t,m,'j=',j,'CM' if cm else '', cm)
print('events',n,'CM hits',hits,'expected by chance ~',round(sum(0 for _ in [])+n*13/300,2))
