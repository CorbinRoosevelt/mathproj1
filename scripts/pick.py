import cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
pari('P=polsubcyclo(31,10); K=bnfinit(P,1); pr=idealprimedec(K,31)[1]; gc=gcharinit(K,idealpow(K,pr,2));')
for a,b in [(17,2),(48,0),(79,1)]:
    chi=f'[{a},{b},-1,2,1,0,-1,0,0,0,0,-1/2]~'
    pari(f'L=lfuncreate([gc,{chi}])')
    for q in [5,2,3,7]:
        e=pari(f'lfuneuler(L,{q})')
        print((a,b),q, pari(f'bestappr(Vec(1/lfuneuler(L,{q})+O(x^11))*1.0,10^6)') if False else pari(f'my(v=Vec(1/lfuneuler(L,{q})+O(x^11)));apply(z->round(z*{q}^0,&e),v)') )
