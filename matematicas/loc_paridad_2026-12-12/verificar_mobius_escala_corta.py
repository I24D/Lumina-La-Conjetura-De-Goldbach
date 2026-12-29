from math import gcd, isqrt

def mu(n):
    sign = 1
    for p in range(2, isqrt(n) + 1):
        if p * p > n:
            break
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            sign = -sign
    return -sign if n > 1 else sign

def liouville(n):
    sign = 1
    for p in range(2, isqrt(n) + 1):
        if p * p > n:
            break
        while n % p == 0:
            n //= p
            sign = -sign
    return -sign if n > 1 else sign

cases = 0
for n in range(1, 513):
    for d in range(1, 61):
        if mu(d) == 0:
            continue
        got = 0
        for r in range(1, isqrt(n) + 1):
            b = d // gcd(d, r)
            mod = r*r*b
            if n % mod == 0 and gcd(n // mod, b) == 1:
                got += mu(b) * mu(n // mod)
        assert got == (liouville(n) if n % d == 0 else 0), (n, d, got)
        cases += 1
print(f"PASS: {cases} identidades exactas")
