import math
from collections import defaultdict

def factorize(n):
    f=[]; d=2
    while d*d<=n:
        while n%d==0:
            f.append(d); n//=d
        d+=1 if d==2 else 2
    if n>1: f.append(n)
    return f

def Tval(n,D):
    # exact divisor sum, float logs; n squarefree in checks below
    fac=factorize(n); divs=[1]
    for p in fac: divs += [d*p for d in divs]
    return sum(((-1)**(len(factorize(d))))*math.log(n/d) for d in divs if d>D)

def cell(n,q,D):
    fn,fq=factorize(n),factorize(q)
    if len(fn)!=2 or len(set(fn))!=2 or len(fq)!=3 or len(set(fq))!=3:
        return None
    r,s=sorted(fn)
    if not (r<=D<s): return None
    small=[p for p in fq if p<=D]; large=[p for p in fq if p>D]
    if len(large)==1 and len(small)==2 and small[0]*small[1]>D:
        return ('b', -math.log(r)*math.log(large[0]))
    if len(large)==2 and len(small)==1:
        return ('3d', math.log(r)*math.log(small[0]))
    return ('other23', Tval(n,D)*Tval(q,D))

generated=checked=0; fails=0; totals=defaultdict(float); counts=defaultdict(int)
# exhaustive toy ranges (identity check only, not asymptotic regime)
for N in range(200, 2001, 2):
    D=int(math.isqrt(N)//2)
    for n in range(N//3+1, (2*N)//3):
        q=N-n
        c=cell(n,q,D)
        if c is None: continue
        generated+=1
        name,val=c
        prod=Tval(n,D)*Tval(q,D)
        checked+=1
        if abs(prod-val)>1e-9:
            fails+=1
        totals[name]+=val; counts[name]+=1
        # W(q) disjointness: a q cannot be both 3c and 3d (by construction of cell)
print(f"generated={generated} checked={checked} fails={fails}")
print("counts",dict(counts))
print("totals",{k:round(v,6) for k,v in totals.items()})
assert generated==checked and fails==0 and counts['b']>0 and counts['3d']>0

# Integral scale check [N]: I(l)=int_{1/l^2}^{1/2} du/(u(1/2-u)) truncated endpoint formula
for ell in [5,10,20,50,100,1000]:
    delta=1/ell**2
    I=(4)*math.log((0.5-delta)/delta)  # int du/(u(1/2-u)) = 2/(1/2) log((1/2-d)/d)
    print(f"ell={ell} logell={math.log(ell):.4f} (logell)^3/ell={math.log(ell)**3/ell:.6f} (logell)^2/ell={math.log(ell)**2/ell:.6f} I={I:.4f} I/logell={I/math.log(ell):.4f}")
