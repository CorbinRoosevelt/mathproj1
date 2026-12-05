q,p=61,31; n=next(x for x in range(2,q) if pow(x,(q-1)//2,q)==q-1)
mul=lambda u,v: ((u[0]*v[0]+n*u[1]*v[1])%q,(u[0]*v[1]+u[1]*v[0])%q)
def pw(u,e):
    r=(1,0)
    while e:
        if e&1: r=mul(r,u)
        u=mul(u,u); e>>=1
    return r
Q=q*q-1; cnt=0
for a in range(q):
  for b in range(q):
    x=(a,b); c=mul(pw(x,5),((1-a)%q,(-b)%q))
    if c==(0,0): cnt+=1
    elif pw(c,Q//p)==(1,0): cnt+=p
print("affine",cnt,"projective smooth",cnt+1,"predicted",q*q+1+30*q)
