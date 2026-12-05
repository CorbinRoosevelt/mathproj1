# Irregular pairs (p, m): p | B_m, m even, 2 <= m <= p-3. Which irregular p ≡ 1 mod 6 have
# NO irregular index m ≡ 2 (mod 6)?  (Those are the primes a "B_m, m≡2 mod 6" criterion would add.)
def bern_mod(p):
    # B_m mod p for even m <= p-3 via  sum_{j=0}^{m} C(m+1,j) B_j = 0
    B=[0]*(p-1); B[0]=1
    inv=[0,1]+[0]*(p)
    for i in range(2,p+1): inv[i]=(p-(p//i)*inv[p%i]%p)%p
    C=[1]  # row of binomials C(n, j) mod p, built incrementally
    rows=[[1]]
    for n in range(1,p-1):
        prev=rows[-1]; row=[1]+[(prev[j-1]+prev[j])%p for j in range(1,n)]+[1]; rows.append(row)
    for m in range(1,p-2):
        row=rows[m+1] if m+1<len(rows) else None
        s=sum(row[j]*B[j] for j in range(m))%p
        B[m]=(-s*inv[m+1])%p
    return B
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
res=[]
for p in range(7,1200):
    if not isprime(p) or p%6!=1: continue
    B=bern_mod(p)
    irr=[m for m in range(2,p-2,2) if B[m]==0]
    if irr:
        bad=[m for m in irr if m%6==2]
        res.append((p,p%24,irr,bad))
print("irregular p ≡ 1 mod 6 below 1200:",len(res))
good=[r for r in res if not r[3]]
print("of these, with no irregular index ≡ 2 mod 6:",len(good))
for r in res: print(r[0],"p mod 24 =",r[1],"irr idx",r[2],"| idx ≡2 mod 6:",r[3])
