# Cancelación firmada del factor dominante y desaparición del cuarto coeficiente
15 diciembre 2026 · LUMINA Chat. [T] Identidades exactas; [E] auditoría finita; [H] comparación unilateral pendiente. Goldbach permanece abierta. No se reclama prioridad bibliográfica.

Continuación de 097e03b457b47e904f0567fe9269bc7e461f6fdc (franja semiprima) y eed5b00b8a714e6de773c89a8e849ead0144f719 (núcleo diádico).

## 1. Lema algebraico [T]
N par, z=N^(9/80), y=N^(221/600). Para n impar z-áspero, libre de cuadrados, a=omega de los factores en [z,y), b=omega de los factores >=y. Entonces w_N(n)lambda(n)=(-1)^b F(a), F(a)=(-1)^a(1-a/2).
Por el binomio y su derivada en x=-2,
F(a)=sum_{j=0}^a (-2)^j(1-j/4) C(a,j).
El coeficiente j=4 desaparece. P3(a)=1-3a/2+2 C(a,2)-2 C(a,3).
Para a=0,...,8, F(a)-P3(a) vale respectivamente 0,0,0,0,0,8,16,40,64. Si b=1, a<=5 por tamaño; por tanto w_N(n)lambda(n)=-P3(a)-8*1_{a=5}. Esta identidad no controla por sí sola las sumas sobre p.

## 2. Franja ampliada [T]
Sea Q=N^(11/20), D=sqrt(N). Se consideran exclusivamente p impar primo, n=N-p z-áspero, q=P+(n)>=Q. Como q>sqrt(N), n=qr, q no divide r y r<N^(9/20)=z^4. Para r libre de cuadrados, omega(r)<=3. Si omega(r)>=2, cada factor de r es <N^(27/80)<y. Para cualquier r, q>=y.
La involución de LUMINA tiene H(n)=product_{ell=1 mod 4}(1+2 v_ell(n)); al adjuntar q, H(qr)=3H(r) si q=1 mod 4 y H(qr)=H(r) si q=3 mod 4. En ambos casos el signo cambia, en acuerdo con lambda(qr)=-lambda(r).
Los divisores d>D de n son exactamente qc, c|r. Para cada carácter no principal chi módulo 8, h_chi=lambda*(mu chi) y h_chi(qc)=-(1+chi(q))h_chi(c), aun con potencias en r. Sumando c|r, la identidad de convolución da -(1+chi(q))lambda(r). Promediando los tres caracteres, se obtiene -eta8(q)lambda(r)=eta8(q)lambda(n), con eta8(q)=2 si q=1 mod 8 y 2/3 en las otras clases.
Así, el residual largo de esta franja R es exactamente sum eta8(q)w_N(n)lambda(n), incluyendo potencias. En la parte libre de cuadrados:
- r=1: -1 antes de eta8.
- omega(r)=1: +1/2 si r<y y +1 si r>=y.
- omega(r)=2: 0.
- omega(r)=3: -1/2.
Definir G=sum eta8(q) para r=1, B1=sum eta8(q) para omega(r)=1, BH igual restringido a r>=y, B3=sum eta8(q) para omega(r)=3. Todas las sumas conservan las restricciones iniciales y la condición libre de cuadrados.
R=-G+(B1+BH-B3)/2+E.
E es el aporte exacto de n no libres de cuadrados en la franja. Como |w_N(n)|<=3, eta8<=2 y todo cuadrado primo divisor tiene base >=z, |E|<=6N sum_{ell primo>=z} ell^(-2)=O(N^(71/80))=o(N/log^2 N).
Equivalentemente, para r>1 libre de cuadrados, w_N(n)lambda(n)=w_N(n) (la única capa compuesta de signo negativo tiene peso cero). C0=sum eta8(q), C1=sum eta8(q)rho1(r) sobre esos compuestos. R=-G+C0-C1/2+E. Se conserva G; no se presupone una cota inferior de Goldbach.

## 3. Auditoría finita [E], repetida antes de publicar
Columnas multiplicadas por 3; los umbrales son techos de potencias calculados mediante enteros exactos.
|N|z techo|y techo|Q techo|3G|3(B1+BH)/2|3B3/2|3E|3R|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1000000|5|163|1996|32268|22870|0|-862|-10260|
|1000002|5|163|1996|48642|40862|72|-2458|-10310|
|1000004|5|163|1996|24932|20771|29|-1262|-5452|
|10000002|7|379|7080|357092|284881|171|-10523|-82905|
Ambas identidades coincidieron exactamente en los cuatro casos. Testigo: 1000002=1697+5*7*11*2593; los factores y p son primos, el peso firmado es -1/2 antes de eta8.

### Código reproducible (Python 3, sin paquetes externos)
```python
from array import array
from math import isqrt
def ceil_power(n,a,b):
    lo,hi=0,n
    target=n**a
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**b>=target: hi=mid
        else: lo=mid
    return hi
Ns=[1000000,1000002,1000004,10000002]
M=max(Ns)
spf=array('I',range(M+1))
for i in range(2,isqrt(M)+1):
    if spf[i]==i:
        for j in range(i*i,M+1,i):
            if spf[j]==j: spf[j]=i
for N in Ns:
    z,y,Q=(ceil_power(N,a,b) for a,b in [(9,80),(221,600),(11,20)])
    G=B1=BH=B3=E=R=C0=C1=0
    for p in range(3,N,2):
        if spf[p]!=p: continue
        n=N-p
        if n<2 or spf[n]<z: continue
        m=n; a=k=0; sf=True; q=0
        while m>1:
            q=spf[m]; e=0
            while m%q==0: m//=q; e+=1
            a+=int(q<y); k+=e; sf=sf and e==1
        if q<Q: continue
        h=6 if q%8==1 else 2
        v=h*(2-a)//2*(-1 if k%2 else 1)
        R+=v
        if not sf: E+=v; continue
        if k==1: G+=h
        else:
            C0+=h; C1+=h*a
            if k==2:
                B1+=h
                if a==0: BH+=h
            if k==4: B3+=h
    assert R==-G+(B1+BH-B3)//2+E
    assert R==-G+C0-C1//2+E
    print(N,z,y,Q,G,(B1+BH)//2,B3//2,E,R)
```
La ejecución de auditoría se realizó con una implementación equivalente en C++ y techos enteros exactos. Este código Python reproduce el algoritmo.

## 4. Obstáculo y siguiente blanco [H]
Para financiar esta región hace falta una cota conjunta B1+BH-B3 <= 2 epsilon X V(z), con epsilon compatible con el margen del criterio de Chen y con el resto del residual. No está probada.
Para obtener B3 inferior fijando d=r1*r2*r3=N^t, el nivel clásico de distribución para cribar q sería D_d aproximadamente N^(1/2)/(d log^B N); la primalidad exige cribar hasta sqrt(N/d). El parámetro s aproximadamente (1-2t)/(1-t) <= (1-6 alpha)/(1-3 alpha)=0.490566..., fuera del rango de positividad de la criba lineal inferior. La criba directa no basta. Los cuatro experimentos muestran compensación pequeña, no un comportamiento asintótico ni un contraejemplo a toda comparación posible.
Siguiente objetivo: acotar conjuntamente C0-C1/2, sin estimar los momentos de forma independiente ni suponer una cota inferior de G. La región q<N^0.55 sigue fuera de esta identidad de franja y el margen global de Chen no está verificado. No se ha demostrado Goldbach.
