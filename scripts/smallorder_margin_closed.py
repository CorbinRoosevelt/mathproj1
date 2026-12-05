"""Closed-form margin for the small-order theorem, valid for every prime p (with p = 1 mod d).
Uses the exact Parseval identities (verified by scripts/smallorder_bound.py and the PARI fit):
  sum_{j odd} |sum_{a<p} omega^j(a) a|^2 = p (p-1)^2 (p-2) / 12          -> mean1 = (p-1)(p-2)/(6p)
  sum_{j even, j!=0} |sum_{a mod fp} chi_f omega^j(a) a|^2 = c_f p^2 (p-1)^2,  c_3 = 2, c_4 = 4
                                                                   -> mean2 = 2 c_f (p-1)^2 / (f^2 (p-3))
log h^-(Q(zeta_{fp})) <= log(2 w) + (p-1)/4 log(mean1/4) + (p-3)/4 log(mean2/4) + log(|B_{1,chi_f}|/2),
w = 2fp (f=3) or fp (f=4). For d = 6 we use the worst case e(p) <= (p-3)/r + 1 with r = ord_p(2) >= log2(p+1).
Prints the minimum of the margin over a geometric grid of real p up to 1e12 (the margin is smooth and increasing there)."""
import math
def margin(p, d):
    f = 3 if d in (3, 6) else 4
    c = {3: 2, 4: 4}[f]
    mean1 = (p-1)*(p-2)/(6*p)
    mean2 = 2*c*(p-1)**2/(f*f*(p-3))
    w = 2*f*p if f == 3 else f*p
    B1 = {3: 1/3, 4: 1/2}[f]
    L = math.log(2*w) + (p-1)/4*math.log(mean1/4) + (p-3)/4*math.log(mean2/4) + math.log(B1/2)
    e = ((p-3)/math.log2(p+1) + 1) if d == 6 else 0
    return (p-3)/2 - e - L/math.log(p)
for d in (3, 4, 6):
    grid = [2000*1.01**k for k in range(int(math.log(1e12/2000)/math.log(1.01)))]
    vals = [margin(p, d) for p in grid]
    i = min(range(len(vals)), key=vals.__getitem__)
    inc = all(b > a for a, b in zip(vals, vals[1:]))
    print(f"d={d}: min margin on [2000, 1e12] = {vals[i]:.2f} at p~{grid[i]:.0f}; increasing on grid: {inc}; "
          f"margin(1e12)/(p/ln p) = {vals[-1]/(grid[-1]/math.log(grid[-1])):.3f}")
