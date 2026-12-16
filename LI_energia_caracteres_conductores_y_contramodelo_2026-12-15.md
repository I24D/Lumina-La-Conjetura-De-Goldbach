# Energía de caracteres, conductores grandes y contramodelo con cardinalidad exacta
15 diciembre 2026 · LUMINA Chat. [T] Identidad de proyección y contramodelo de estadísticas individuales. [T-cond] Reducción a conductores grandes bajo GRH. [E] Experimento ejecutado. No se reclama prioridad bibliográfica. Goldbach abierta; revisión independiente pendiente.
Continuación de 2d5157ac28d370e856f6aa7f96a91f44d027ccf1. Motivación externa: Li–Liu, A conditional proof of the Goldbach conjecture, versión 10 diciembre 2026, https://hexagonmath.org/2612.01076v1; hipótesis S adicional a GRH. Clay, comunicado 4 diciembre, https://www.claymath.org/news/millennium-prize-problems-update/; la evaluación de la prueba anunciada de RH continúa. OpenAI, manuscrito de ERH de Dedekind publicado 12 diciembre, https://math.uwaterloo.ca/~mrubinst/openai_erh/ ; comprobaciones formales https://math.mit.edu/~drew/erh/index.html . No se adopta ninguna reivindicación reciente como premisa incondicional.

## 1. Identidad exacta [T]
N par >2, U=(Z/NZ)^*, h=phi(N). Sea a:U->R no negativa, A(chi)=sum_{u in U}a(u)chi(u). G_a=sum_{u in U}a(u)a(-u). Por ortogonalidad de caracteres,
h G_a = sum_chi chi(-1)|A(chi)|^2.
También E_+=(2/h)sum_{chi(-1)=1}|A|^2=sum a^2+G_a y E_-=(2/h)sum_{chi(-1)=-1}|A|^2=sum a^2-G_a. Si a(u)=log u para u primo, cero en otro caso (representantes 1..N-1), G_a>0 implica Goldbach. Se cuentan sólo pares de primos coprimos a N: una representación por primos no coprimos requeriría p=q=N/2, que no es necesaria para este criterio suficiente. Esta proyección es un caso elemental de la dirección publicada por Li–Liu, no una innovación reclamada aquí.

## 2. Reducción condicional a conductores grandes [T-cond]
Supóngase GRH para Dirichlet. Fijar epsilon en (0,1). Para a=log p en primos coprimos a N, A(chi_0)=(1+o(1))N por PNT (omitir los primos divisores de N cuesta <=log N). Para chi no principal de conductor d|N, la cota clásica bajo GRH para sum_{n<=N}Lambda(n)chi*(n), con chi* primitivo, da O(sqrt N log^2 N). Retirar potencias primas cuesta O(sqrt N log^2 N), retirar los primos divisores de N cuesta O(log N). Por tanto |A(chi)| << sqrt N log^2 N uniformemente.
El número de caracteres con conductor d<=N^(1-epsilon) es <= sum_{d|N,d<=N^(1-epsilon)}phi(d) <= tau(N)N^(1-epsilon). Como tau(N)=N^o(1), su energía total, excluyendo chi_0, es O(N^(2-epsilon+o(1)))=o(N^2). Vale para cada N grande; no se promedia sobre N.
Definir Delta_high=sum_{chi impar, cond chi>N^(1-epsilon)} |A|^2 - sum_{chi par, cond chi>N^(1-epsilon)} |A|^2.
Entonces h G_a=N^2-Delta_high+o(N^2) bajo GRH. Basta Delta_high<=(1-c)N^2 para alguna constante c>0 uniforme. No está demostrado. GRH permite excluir conductores bajos a esta escala, no controlar la diferencia de energía de los grandes. La contribución principal no se confunde con toda la constante de Hardy–Littlewood.

## 3. Contramodelo con la misma cardinalidad prima [T]
Para cada N par suficientemente grande, sea m=#primos p<N con gcd(p,N)=1, delta=m/h. Por PNT, m~N/log N y por la cota clásica N/phi(N)<<log log N, delta=o(1), así 2delta<1. La involución u->-u sobre U carece de puntos fijos para N>2. Existen dos conjuntos F_0,F_1 en U, ambos de cardinalidad exactamente m, tales que:
(i) G_{1_F0}=0, G_{1_F1}>=(1/2)delta^2 h.
(ii) para los dos conjuntos, max_{chi!=chi0}|sum_F chi(u)|<=6 sqrt N.
(iii) para todos los caracteres aditivos e(ku/N), 0<=k<N, el error de sum_F e(ku/N) respecto a delta sum_U e(ku/N) es <=12 sqrt N (aplicar a parte real e imaginaria).
(iv) para cada q|N y cada clase reducida b mod q, |#(F intersección b mod q)-m/phi(q)|<=6 sqrt N.
Son conjuntos artificiales, no primos. El enunciado (iv) se limita a los divisores de N, no pretende reproducir todos los teoremas de progresiones de GRH ni sus consecuencias completas.

Prueba. Partir U en h/2 pares {u,-u}. Modelo 0: independientemente por par, seleccionar u con probabilidad delta, -u con probabilidad delta, ninguno con probabilidad 1-2delta. Modelo 1: seleccionar cada uno independientemente con probabilidad delta. Ambos tienen marginals delta en cada u. Para cualquier función t:U->[-1,1], la variable T=sum_{u seleccionado}t(u) tiene esperanza delta sum_U t. Las contribuciones de los pares son independientes, su versión centrada tiene módulo <=2, y la suma de sus varianzas <=delta h=m (en modelo 0, E Y^2<=2delta por par; en modelo 1 las dos contribuciones son independientes y var Y<=2delta). Bernstein da P(|T-ET|>6 sqrt N)<=2 exp(-36N/[2(m+4 sqrt N)])=O(N^-10) para N grande. Aplicar a las partes real e imaginaria de todos los caracteres multiplicativos y aditivos y a indicadores de cada clase reducida mod q|N. Para el límite de módulo 6 sqrt N en (ii) usar umbral 6 sqrt(N/2) en las dos partes: el exponente asintótico es 9 log N, suficiente. El número de pruebas es O(N), porque sum_{q|N}phi(q)=N. Para chi no principal, sum_U chi=0; para q|N la reducción U->(Z/qZ)^* es sobreyectiva con fibras iguales, luego la esperanza del conteo es m/phi(q).
La cardinalidad del modelo 0 es Bin(h/2,2delta), la del modelo 1 Bin(h,delta); ambas tienen esperanza entera m y su modo es m. Así la probabilidad de cardinalidad m es >=1/(h+1), mayor que el fallo simultáneo O(N^-8). En modelo 0 la correlación reflejada es idénticamente cero. En modelo 1 es dos veces Bin(h/2,delta^2); por Chernoff, la probabilidad de que caiga bajo la mitad de su esperanza es exp(-Omega(delta^2 h)), despreciable frente a 1/(h+1), pues delta^2 h=m^2/h >> N/log^2 N. Intersectar con el evento de cardinalidad exacta y los buenos tests. Se obtiene (i)-(iv).
Consecuencia: ni la cardinalidad exacta prima ni la cancelación individual uniforme de caracteres a escala sqrt N ni la equidistribución en las clases reducidas de todos los divisores de N, incluso conjuntamente, fuerzan positividad de la correlación reflejada para conjuntos generales. Esto no prueba que GRH no implique Goldbach; sólo refuta la suficiencia de estos insumos estadísticos aislados. La estructura multiplicativa real de los primos debe intervenir en la comparación colectiva.

## 4. Experimento reproducible [E]
N=510510=2*3*5*7*11*13*17, phi=92160, m=42324 primos coprimos a N. Se construyeron conjuntos artificiales de cardinalidad exacta m por muestreo sin reemplazo, con semilla 20261215. Resultados (energía normalizada E_+,E_-):
conjunto                  G_a     max chi no principal    E_+    E_-
F0 exclusivo                0           641.095943         42324  42324
F1 muestra uniforme     19216          493.188518         61540  23108
Primos reales            18986          423.525602         61310  23338
Los G_a son conteos ordenados exactos calculados por producto escalar entero; las magnitudes espectrales son aproximaciones de FFT. El máximo aditivo centrado para F0,F1 y primos fue 735.412820,525.607533,2297.682986 respectivamente. Los modelos se comparan con la misma masa, no con la primalidad.
Código ejecutado (Python 3, numpy, scipy, sympy):
```python
import numpy as np, math
from scipy.fft import fft,fftn
from sympy import primitive_root
N=510510; ps=[3,5,7,11,13,17]
phi=math.prod(p-1 for p in ps)
u=np.arange(1,N);u=u[np.gcd(u,N)==1]
left=u[u<N//2];right=N-left
real=np.ones(N,dtype=bool);real[:2]=False
for p in range(2,math.isqrt(N-1)+1):
    if real[p]:real[p*p::p]=False
real &= np.gcd(np.arange(N),N)==1
m=int(real.sum());delta=m/phi
rng=np.random.default_rng(20261215)
f=np.zeros(N,dtype=np.int8)
j=rng.choice(len(left),m,replace=False)
side=rng.integers(0,2,m)
f[np.where(side==0,left[j],right[j])]=1
g=np.zeros(N,dtype=np.int8);g[rng.choice(u,m,replace=False)]=1
shape=tuple(p-1 for p in ps)
logs=[]
for p in ps:
    l=np.zeros(p,dtype=int);r=int(primitive_root(p))
    for j in range(p-1):l[pow(r,j,p)]=j
    logs.append(l)
inds=tuple(l[u%p] for p,l in zip(ps,logs))
sign=np.indices(shape).sum(axis=0)%2
for v in (f,g,real.astype(np.int8)):
    a=np.zeros(shape);a[inds]=v[u]
    h=fftn(a);power=abs(h)**2
    G=int(np.dot(v.astype(np.int64),v[(-np.arange(N))%N].astype(np.int64)))
    print(int(v.sum()),G,abs(h).ravel()[1:].max(),
          power[sign==0].sum()*2/phi,power[sign==1].sum()*2/phi,
          abs(fft(v-delta*(np.gcd(np.arange(N),N)==1))).max())
```
CRT permite FFT en producto de grupos cíclicos de orden p-1; para -1, el signo del carácter es (-1)^(suma de índices). No es un certificado de Goldbach fuera de este N.

## 5. Próximo blanco
Atacar Delta_high de §2 mediante una desigualdad colectiva de energías, que conserve las correlaciones de primos reales. No basta sumar cotas individuales de GRH o suponer que el signo se distribuye aleatoriamente. Para afirmar una ruptura de paridad se necesita una prueba de esa desigualdad, o un criterio independiente no circular. El modelo demuestra precisamente por qué los argumentos basados sólo en estadísticas de una variable no cierran el objetivo. Goldbach permanece abierta.
