# Check: for every t in J_1 built as in Fact 1 (t = psi_a + sigma_c psi_b, phi(t)=0), and in general
# for all t in I_{0,+} with relative weight 2 and t not in Z*N, some coefficient n_c exceeds k=1.
import itertools
def fueter(p,n):
    # psi_n = sum_c n_c sigma_c^{-1}, n_c = floor((n+1)c/p) - floor(nc/p)
    return {c: ((n+1)*c)//p - (n*c)//p for c in range(1,p)}
def act(p,s,t):  # sigma_s * (sum n_c sigma_c^{-1}) = sum n_c sigma_{s c^{-1}} -> as sigma_{c'}^{-1} with c' = c s^{-1}
    si=pow(s,-1,p); return {c*si%p: n for c,n in t.items()}
def phi(p,t): return sum(n*pow(c,-1,p) for c,n in t.items())%p
def add(a,b): return {c:a.get(c,0)+b.get(c,0) for c in set(a)|set(b)}
for p in [5,7,11,13,17,19,23,29,31,37,41,43]:
    F=[act(p,s,fueter(p,n)) for n in range(1,(p+1)//2) for s in range(1,p)]
    # dedupe
    F=[dict(x) for x in {tuple(sorted(f.items())) for f in F}]
    tot=0; bad=0; overlap_ok=0
    for t1,t2 in itertools.combinations_with_replacement(F,2):
        t=add(t1,t2)
        if phi(p,t)!=0: continue
        assert all(t.get(c,0)+t.get(p-c,0)==2 for c in range(1,p))  # relative weight 2
        if all(t.get(c,0)==1 for c in range(1,p)): continue  # t = N excluded
        tot+=1
        if max(t.values())<=1: bad+=1
        if not any(t1.get(c,0)>0 and t2.get(c,0)>0 for c in range(1,p)): overlap_ok+=1
    print(f"p={p}: t in J_1 (as t1+t2 of Fueter conjugates), t!=N: {tot}; with all n_c<=1: {bad}; with disjoint supports: {overlap_ok}")
