from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction as F
from math import prod
s=spec_from_file_location("m","130_lumina_prefijos_entero.py"); m=module_from_spec(s); s.loader.exec_module(m)
for z in [2999,4999,10007]:
    P=m.primes(z); qc=prod((1-F(1,p-1)+F(1,(p-1)**2) for p in P),start=F(1))
    for target in [3*z*z//4,z*z]:
        L,s=m.frame_level(z,target); C=m.layer(z,L,P); a,n,k=m.net(z,L,P,C); v=a/qc
        print(f"z={z} L={L} s={s} layer={len(C)} prefixes={n} active={k} ratio={float(v):.12f} >0.32={v>F(8,25)}",flush=True)
