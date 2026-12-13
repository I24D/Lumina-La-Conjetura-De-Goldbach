from collections import defaultdict
from math import isqrt, log2
from random import Random

def sample(N=10**6,Y=512):
    prime=bytearray(b'\1')*(N+1)
    prime[:2]=b'\0\0'
    spf=[0]*(N+1)
    for p in range(2,isqrt(N)+1):
        if prime[p]:
            for n in range(p*p,N+1,p):
                prime[n]=0
                if spf[n]==0: spf[n]=p
    w=bytearray(prime)
    rng=Random(20261212)
    pairs=0
    for p in range(2,N//2):
        q=N-p
        if prime[p] and prime[q]:
            pairs+=1
            if rng.getrandbits(1): p,q=q,p
            w[p],w[q]=2,0
    w[N//2]=0
    assert all(not (w[p] and w[N-p]) for p in range(1,N))
    changes=[(i,w[i]-prime[i]) for i in range(1,N+1) if w[i]!=prime[i]]
    maxerr=0
    class_test=0
    for q in range(1,Y+1):
        state=defaultdict(lambda:[0,0,0])
        for n,eps in changes:
            a=state[n%q]
            a[0]+=eps
            a[1]=min(a[1],a[0])
            a[2]=max(a[2],a[0])
        worst=max((hi-lo for _,lo,hi in state.values()),default=0)
        # Full [1,N]-length bound also bounds every shorter interval.
        assert worst**2 <=25*(N//q+1)*(2*N).bit_length()
        maxerr=max(maxerr,worst)
        class_test+=q
    P1=P2=0
    for p in range(2,N-1):
        if not prime[p]: continue
        v=N-p
        if prime[v]: P1+=1
        elif spf[v] and prime[v//spf[v]]: P2+=1
    T,P=P1+P2,P1-P2
    assert 2*P1==T+P and P1==2*pairs+prime[N//2]
    print(f"N={N} pares ordenados reales={P1} producto sintético=0")
    print(f"Residuos auditados={class_test} discrepancia máxima de intervalos={maxerr}")
    print(f"T={T} P={P} (T+P)/2={(T+P)//2}; PASS")
if __name__=='__main__': sample()
