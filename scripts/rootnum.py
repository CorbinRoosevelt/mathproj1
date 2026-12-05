# Compare Yanagihara Thm 1.3 (N=delta=1) with the brief's Witt-carry reformulation.
def leg(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
def primerange(a,b):
    return [n for n in range(a,b) if n>1 and all(n%d for d in range(2,int(n**.5)+1))]
def W_paper(l,r,s):
    t=l-r-s; x=r**r*s**s*(r+s)**t
    a=pow(x,l-1,l*l)-1
    if a%(l*l): # v=1
        c0=(-(a//l))%l
        return -leg(r*s*t*c0%l,l)
    return leg(2,l)
def Q(u,l): # (u^l+1-(u+1)^l)/l mod l, computed exactly mod l^2
    m=l*l; return ((pow(u,l,m)+1-pow(u+1,l,m))%m)//l
def W_brief(l,r,s):
    u=r*pow(s,-1,l)%l; q=Q(u,l)
    return leg(2,l) if q==0 else -leg(u*(u+1)*q%l,l)
bad=0; n=0
for l in primerange(5,400):
    for r in range(1,l):
        for s in range(1,l-r):
            if (l-r-s)%l==0: continue
            n+=1
            if W_paper(l,r,s)!=W_brief(l,r,s): bad+=1; 
print("checked",n,"mismatches",bad)
