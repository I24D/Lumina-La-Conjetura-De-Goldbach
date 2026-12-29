from fractions import Fraction as F
import sys

def log_lower(s):
    t = (s-1)/(s+1)
    return 2*(t+t**3/3)

rows=[]
for line in sys.stdin:
    p=line.split()
    if len(p)!=3: continue
    h0, r, e=map(int,p)
    H=F(h0,1000); Y=H+F(1,2)
    ell=log_lower(H) if H<=2 else log_lower(F(2))+log_lower(H/2)/2
    multipliers=(1-1/(2*H),1-F(57,200)*(1-ell),1-(5-H)*(1/H+1/Y)/16)
    rows.append((h0,*[(m*r-e)/10**30 for m in multipliers]))
assert [r[0] for r in rows]==list(range(1500,2500,5))
for i,lower in enumerate(('0.00160375','0.00335653','0.002643'),1):
    worst=min(rows,key=lambda row:row[i])
    assert worst[i]>F(lower)
    print(i, worst[0]+1500, float(worst[i]), worst[i])
epsilon=189*32*(F('0.0288')/10**6+F(1,10**10))+32*288*F(3,10**8)
assert epsilon < F(1,2000)
print("Möbius:",epsilon,float(epsilon))
