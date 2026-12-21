"""Cuenta exacta simultánea de particiones de Goldbach. Sólo enteros Python 3.10+."""
from math import isqrt
from argparse import ArgumentParser
from pathlib import Path
from hashlib import sha256
import csv

def check(value, label):
    if not value:
        raise ArithmeticError(label)

def repunit(step, count):
    """(2**(step*count)-1)//(2**step-1), construido por duplicación."""
    if step <= 0 or count < 0:
        raise ValueError("paso o cantidad")
    value=0
    for bit in bin(count)[2:]:
        if value:
            value |= value << (value.bit_length()+step-1)
        if bit=="1":
            value=(value<<step)|1
    return value

def sieve_number(X,w):
    all_positions=repunit(w,X-1)<<(2*w)
    composites=0
    for d in range(2,isqrt(X)+1):
        multiples=repunit(w*d,X//d-d+1)<<(w*d*d)
        composites |= multiples
    return all_positions-composites

def digits(X):
    if X<4:
        raise ValueError("X debe ser entero y >= 4")
    width=((2*X).bit_length()+7)//8
    w=8*width
    a=sieve_number(X,w)
    square=a*a
    marker=repunit(2*w,X//2-1)<<(4*w)
    top=marker<<(w-1)
    seen=(square+top-marker)&top
    check(seen.bit_count()<=X//2-1,"test de bloques")
    packed=square.to_bytes((2*X+1)*width,"little")
    return width,packed,seen==top

def read_digit(width,packed,n):
    offset=width*n
    return int.from_bytes(packed[offset:offset+width],"little")

def exact(N):
    if N<4 or N%2:
        raise ValueError("Se requiere un par >= 4")
    w,d,_=digits(N)
    return (read_digit(w,d,N)+1)//2

def reference(X):
    # Verificador separado por la criba de Eratóstenes y suma directa de parejas.
    prime=bytearray([1])*(X+1)
    prime[:2]=bytes(2)
    for p in range(2,isqrt(X)+1):
        if prime[p]:
            prime[p*p::p]=bytes((X-p*p)//p+1)
    plist=[n for n in range(2,X+1) if prime[n]]
    return prime,plist

def main(X,output):
    for step in [1,2,3,7,16,41]:
        for count in range(100):
            check(repunit(step,count)==((1<<(step*count))-1)//((1<<step)-1),"repunit")
    for n in [4,5,7,8,9,25,48,49,50,121,127,128,129,255,256,257,1023,4096]:
        prime,_=reference(n)
        a=sieve_number(n,8)
        check(a.to_bytes(n+1,'little')==prime,"marcas en "+str(n))
    w,data,all_ok=digits(X)
    prime,plist=reference(X)
    def direct(n):
        pairs=0
        for p in plist:
            if 2*p>n:
                break
            pairs+=prime[n-p]
        return pairs
    if output:
        out=Path(output).open('x',newline='',encoding="utf-8")
        writer=csv.writer(out)
        writer.writerow(("N","ordenadas","sin_orden"))
    counts=tests=0
    zero=[]
    best=None
    for n in range(4,X+1,2):
        ordered=read_digit(w,data,n)
        pairs=(ordered+1)//2
        if output:
            writer.writerow((n,ordered,pairs))
        check(ordered%2==prime[n//2],"paridad en "+str(n))
        if n<=10000 or n%10000==0 or n in (X-X%2,68072):
            check(direct(n)==pairs,"contraste en "+str(n))
            tests+=1
        if n in (4,6,8,10,12,20,26,42,100,1000,10000,68072,100000,X-X%2):
            print("N",n,"ordenadas",ordered,"sin orden",pairs)
        if not pairs:
            zero.append(n)
        if n>=10000 and (best is None or pairs<best[0]):
            best=(pairs,n)
        counts+=pairs
    if output:
        out.close()
    check(all_ok==(not zero),"indicador global")
    check(sum(read_digit(w,data,n) for n in range(2*X+1))==len(plist)**2,"masa del cuadrado")
    print("X",X,"bits por bloque",8*w,"pares verificados",X//2-1)
    print("contrastes directos",tests,"total de representaciones sin orden",counts)
    print("mínimo en [10000,X] (cantidad,N)",best)
    print("ceros",len(zero),"primeros",zero[:10],"indicador global",all_ok)
    print("SHA256 de los dígitos binarios",sha256(data).hexdigest())

if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("X",type=int,nargs="?",default=10000)
    parser.add_argument("--csv",help="ruta de un archivo nuevo")
    args=parser.parse_args()
    main(args.X,args.csv)

