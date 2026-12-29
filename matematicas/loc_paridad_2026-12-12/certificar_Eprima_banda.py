from fractions import Fraction as Q

def g_interval(s):
    if s <= 2:
        return Q(0), Q(0)
    w = (s-2)/s
    v = sum(2*w**(2*k+1)/(2*k+1) for k in range(12))
    tail = 2*w**25/(25*(1-w*w))
    return v/s, (v+tail)/s

l, r, n = Q(25,9), Q(9,2), 128
step = (r-l)/n
lo = hi = Q(0)
for j in range(n):
    a, b = l+j*step, l+(j+1)*step
    lo += g_interval(a-Q(1,2))[0]-g_interval(b-1)[1]
    hi += g_interval(b-Q(1,2))[1]-g_interval(a-1)[0]
lo *= 4*step
hi *= 4*step
assert Q(46,100) < lo < hi < Q(49,100)
print("PASS: ahorro certificado entre 0.46 y 0.49")
print(f"intervalo más fino [{float(lo):.9f}, {float(hi):.9f}]")
