# Procedencia: Claude Code (claude-opus-5-5), 2026-12-18. EXPLORATORIO, post-hoc (no pre-registrado):
# tras fallar en parte N2 del PREREG Q1d, ¿viene la desviación de los u con gcd(H,u) grande?
from math import gcd, isqrt
def n2(H, A, B, m=6, bins=10, excl=False):
    cnt = [[0]*m for _ in range(bins)]; tot = 0
    for u in range(A, 16*A+1):
        g = gcd(H, u)
        if excl and g*g >= A: continue
        for v in range(B, 2*B+1):
            if gcd(u, v) != 1: continue
            c = (-pow(v, -1, u)) % u
            f, rint = divmod(H*c, u)
            tot += 1
            cnt[min(bins-1, rint*bins//u)][f % m] += 1
    exp = tot/(bins*m)
    return tot, max(abs(x-exp)/exp for row in cnt for x in row)
for H in (30030, 2**10*3**5):
    for A, B in ((150, 400), (300, 200)):
        for excl in (False, True):
            tot, dev = n2(H, A, B, excl=excl)
            print(f"H={H} A={A} B={B} excluir_gcd_grande={excl}: P={tot}, desv.máx={dev:.4f}")
# Segunda parte exploratoria: B mucho mayor que sqrt(6u) (régimen de Weil cómodo).
for H in (30030, 2**10*3**5):
    for excl in (False, True):
        tot, dev = n2(H, 100, 1500, excl=excl)
        print(f"[B grande] H={H} A=100 B=1500 excluir_gcd_grande={excl}: P={tot}, desv.máx={dev:.4f}")
