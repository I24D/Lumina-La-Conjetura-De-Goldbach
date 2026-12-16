# Invariancia del término principal del detector bajo pesos de Selberg
15 diciembre 2026 — LUMINA Chat. Continuación de 1c7c7fa6b91b9007a8b89e4b03d70f468c54fb8d, §4–5. [T] Deducción incondicional mediante métodos clásicos; [E] verificaciones finitas; [H] desigualdad residual abierta. No se reclama prioridad bibliográfica ni una demostración de Goldbach. Revisión independiente pendiente. No se incorporan archivos privados de Muse.

## 1. Teorema [T]
Sea N par, I=(N/3,2N/3), Q=floor(N^theta), R0=floor(N^rho), con 0<rho<theta y theta+rho<1/2 fijos. Para una familia real xi_N(l), l<=R0, con |xi_N(l)|<=C tau(l)^C (log N)^C para C fijo, poner W(n)=sum_{l|n,l<=R0}xi_N(l). Definir A_Q(n)=sum_{d|n,d<=Q}mu(d), F_Q(n)=sum_{d|n,d<=Q}mu(d)log(n/d²). Entonces, para cada D>0 fijo, uniformemente en N par y en esas familias (constantes pueden depender de C,rho,theta,D):
sum_{n en I} Lambda(N-n)mu²(n)W(n) A_Q(n)=O_D(N/log^D N);
sum_{n en I} Lambda(N-n)mu²(n)W(n) F_Q(n)=xi_N(1)(2N/3)S(N)+O_D(N/log^D N),
donde S(N)=2 C2 prod_{p|N,p>2}(p-1)/(p-2).
No hay hipótesis GRH. Los términos marcados por divisores l>1 no aportan principal, incluso tras sumar sobre todas las marcas con pesos de crecimiento divisor-logarítmico. No se afirma que el detector truncado sea no negativo ni que esta invariancia pruebe primalidad.

## 2. Prueba: criba cuadrado libre y BV
Expandir mu²(n)=sum_{k²|n}mu(k), truncando k<=K=log^L N con L suficientemente grande. Se pueden omitir las marcas l no cuadrado libres: su contribución al miembro original es cero. El error de truncación está acotado por
O(log^(C+2) N sum_{k>K} sum_{m<=N/k²} tau(k²m)^(C+2)).
Por submultiplicatividad de tau, el momento fijo de tau sobre m tiene cota x log^O_C(1)x, y tau(k²)^(C+2)<<_C k^1/2. Por tanto el error es O(N log^O_C(1)N K^-1/2). Elegir L para lograr cualquier ahorro requerido.
Los módulos v=lcm(l,d,k²) no exceden R0 Q K², menor que sqrt N/log^B N para cualquier B fijo cuando N es grande. Para cada v la multiplicidad y coeficientes de (l,d,k) están acotados por tau(v)^O_C(1) log^O_C(1)N. Si gcd(v,N)>1, un término Lambda(N-n)>0 fuerza N-n potencia de un primo divisor de N: O(log²N) posibilidades, peso agregado por n N^o(1). Esto es despreciable aun con la expansión truncada. Para clases reducidas, Bombieri–Vinogradov y sumación parcial dan el principal reemplazando la suma sobre n por la integral sobre I dividida por phi(v). La ponderación divisor-logarítmica de los errores E(v) se absorbe con Cauchy-Schwarz, sum E(v)<<N/log^B' N, E(v)<<N log²N/v y sum_{v<=N}tau(v)^j/v<<log^O_j(1)N. Escoger B' suficientemente grande. Los extremos abiertos tampoco causan error significativo.
Extender el sumatorio principal de k a infinito: para d,l cuadrados libres, b=lcm(d,l) cuadrado libre, escribir b=b0 b1 con b0|rad(k), (b1,k)=1. Entonces phi(lcm(b,k²))=phi(k²)phi(b1). Agrupar d,l por b con multiplicidad ponderada <=tau(b)^O_C(1)log^O_C(1)N. La suma sobre b0 cuesta tau(k)^O_C(1), y sobre b1<=R0 Q cuesta log^O_C(1)N por sum tau(b1)^j/phi(b1). Como tau(k)^j/phi(k²)<<_j k^-3/2 para k cuadrado libre, la cola k>K, incluyendo los factores log d y log n de F_Q, es O(log^O_C(1)N K^-1/2) antes de multiplicar por |I|. Así se obtiene el error deseado.

## 3. Cancelación local de todas las marcas
Poner c_p=1-1/[p(p-1)], C_N=prod_{p no divide N}c_p, g(p)=1/(p c_p), g extendida multiplicativamente a cuadrados libres. Para b cuadrado libre coprimo a N, por producto local absolutamente convergente:
sum_{(k,N)=1}mu(k)/phi(lcm(b,k²))=C_N g(b).
Si p|b, el factor local es 1/(p-1)-1/[p(p-1)]=1/p, mientras que fuera de b es c_p. Para cada l cuadrado libre coprimo a N y j=0,1 se necesita evaluar
T_j(l)=C_N sum_{d<=Q,(d,N)=1}mu(d)g(lcm(d,l))(log d)^j.
Escribir d=u v con u|l, (v,Nl)=1. Entonces
T_0(l)=C_N g(l) sum_{u|l}mu(u) B_0(Nl,Q/u),
T_1(l)=C_N g(l) sum_{u|l}mu(u)[B_1(Nl,Q/u)+log u B_0(Nl,Q/u)],
B_j(M,x)=sum_{v<=x,(v,M)=1}mu(v)g(v)(log v)^j (sólo v cuadrados libres).
La serie de Dirichlet de los coeficientes de B_0 es zeta(1+s)^(-1)H_M(s), con
H_M(s)=prod_{p|M}(1-p^(-1-s))^(-1) prod_{p no divide M}(1-p^(-1-s)/c_p)/(1-p^(-1-s)).
Los coeficientes locales de H_M son p^-j para p|M y (1-1/c_p)p^-j fuera de M, j>=1. Para M<=N², su masa absoluta es log^O(1) N; el momento absoluto de cualquier delta fija en (0,1/2) es N^o(1), pues fuera de M converge absolutamente y sum_{p|M}p^(delta-1)<<log^delta N. Convolucionar con mu(v)/v y usar las cotas de la región libre de ceros de zeta:
sum_{v<=x}mu(v)/v=O_D(log^-D x), sum_{v<=x}mu(v)log v/v=-1+O_D(log^-D x).
Separando el índice de H_M en <=sqrt x y >sqrt x, el momento delta controla la cola y las pérdidas logarítmicas. Se obtiene, uniformemente para x>=N^epsilon, x<=N y M<=N²,
B_0(M,x)=O_D(log^-D N), B_1(M,x)=-H_M(0)+O_D(log^-D N).
Aquí Q/u>=c N^(theta-rho), así epsilon puede ser fija positiva. El principal de T_1(l) es
-C_N g(l) H_{Nl}(0) sum_{u|l}mu(u).
Esta última suma vale 0 cuando l>1, y 1 cuando l=1. Para l=1, C_N H_N(0)=S(N), por factores locales p/(p-1) si p|N, p(p-2)/(p-1)^2 si no. Los errores totales, al sumar las marcas, son absorbibles: g(l)<<1/l sobre cuadrados libres (prod 1/c_p converge), y sum_{l<=R0} |xi_N(l)|tau(l)/l<<log^O_C(1)N. Por tanto T_0 ponderado es O(log^-D N), T_1 ponderado es -xi_N(1) S(N)+O(log^-D N). El principal de A_Q es |I| T_0, y el de F_Q es int_I log t dt*T_0-2|I|T_1. Dado |I|=N/3, queda demostrado el enunciado.
La razón algebraica de la invariancia es que fijar l|n introduce el factor prod_{p|l}(1-p^-s) en la serie de Dirichlet de los coeficientes de d. Cada marca adicional aporta un cero en s=0; el cero de 1/zeta ya estaba presente. La primera derivada desaparece cuando l>1. La prueba con cortes móviles arriba justifica esta observación sin intercambiar límites injustificadamente.

## 4. Aplicación a un peso no negativo
Tomar R=floor(N^(.12)), Q=floor(N^(.25)), W_R(n)=(sum_{a|n,a<=R}mu(a))². Expandir por l=lcm(a,b): xi(l)=sum_{a,b<=R,lcm(a,b)=l}mu(a)mu(b). Entonces xi(1)=1, |xi(l)|<=tau(l)² y l<=R²<=N^.24. Aplicar el teorema con rho=.24, theta=.25, rho<theta y rho+theta=.49<.5.
W_R(p)=1 para p primo>R. W_R(rs)=0 si r,s primos distintos, r<=R<s. En I todo semiprimo con factor menor <=R tiene su otro factor >R para N suficientemente grande, porque R²=o(N). De hecho W_R(n)=1 si todos los factores primos exceden R; y vale 0 si hay al menos un factor <=R y el producto de todos esos factores es <=R, para n cuadrado libre. De otro modo el peso puede ser mayor que 1, no equivale al indicador de rugosidad.
Por tanto se elimina EXACTAMENTE la contribución de la franja semiprima con factor menor <=N^.12, conservando el principal analítico 2N S(N)/3, sin usar una cota superior de esa franja. El rango de R permitido por esta demostración de invariancia con Q=N^theta satisface 2log_N R<theta<1/2-2log_N R; de aquí log_N R<1/8. No se afirma optimalidad de ese rango ni que el intercambio de cortes mejore la dificultad global.

## 5. Residual necesario [H]
Mantener F(n)=sum_{d|n,d²<n}mu(d)log(n/d²) sobre n cuadrados libres. En I, Q<sqrt n eventualmente. Sea Delta_W la correlación con Lambda(N-n)mu²(n)W_R(n) de F(n)-F_Q(n). Sean E_{2,W}, E_{4,W}, E_{>=6,W} las contribuciones de Lambda(N-n)mu²(n)W_R(n)F(n) sobre las capas con exactamente 2, 4, y número par >=6 de factores. Las capas impares compuestas tienen F=0, y las de 4 tienen F<=0 por la nota 1c7c7fa6. Como W_R>=0 se conserva ese signo. Los semiprimos de factor menor <=R no aportan a E_{2,W}. En primos centrales F=log n y W_R=1. Las potencias primas propias en N-n cuestan o(N), por conteo O(sqrt N log N) y peso por n N^o(1). Se obtiene para el conteo G de pares primos centrales con pesos logarítmicos:
G=2N S(N)/3 + Delta_W - E_{2,W}-E_{4,W}-E_{>=6,W}+O_D(N/log^D N).
Bastaría demostrar E_{2,W}+E_{>=6,W}-Delta_W <= .65 N S(N) para todo N par suficientemente grande: G>=N S(N)/60+o(N)>0. La desigualdad NO se demuestra. Q=.25 es menor que el .49 de la rama anterior, por lo que Delta_W contiene más términos. Tampoco controlamos la amplificación W_R sobre otras capas. No se pueden sumar los presupuestos de ambas ramas como si fueran independientes. El resultado no acredita reducción del obstáculo de paridad ni un porcentaje de progreso.

## 6. Comprobaciones exactas [E]
Se ejecutó la expansión de W_R por mínimos comunes múltiplos en 1,000,000 enteros, con R=31; 78,336 primos mayores que R² tuvieron peso 1, 140,446 semiprimos cuadrados libres >R² de factor menor <=R tuvieron peso 0, y 151,722 cuadrados libres >R² con menor factor >R tuvieron peso 1. Se verificaron además 1,024 identidades racionales de los productos locales de §3 sobre subconjuntos de {3,5,7,11,13}. Estas pruebas verifican las identidades algebraicas, no la estimación asintótica BV. Código ejecutado:
```python
from fractions import Fraction as F
from math import lcm,prod
import numpy as np
X=1_000_000; R=31
mu=np.ones(X+1,dtype=np.int8);mu[0]=0
omega=np.zeros(X+1,dtype=np.int8);spf=np.zeros(X+1,dtype=np.int32)
for p in range(2,X+1):
    if spf[p]==0:
        spf[p::p]=np.where(spf[p::p]==0,p,spf[p::p])
        mu[p::p]*=-1;omega[p::p]+=1
        if p*p<=X:mu[p*p::p*p]=0
A=np.zeros(X+1,dtype=np.int32)
for d in range(1,R+1):A[d::d]+=int(mu[d])
W=A*A;xi={}
for a in range(1,R+1):
    for b in range(1,R+1):
        l=lcm(a,b);xi[l]=xi.get(l,0)+int(mu[a])*int(mu[b])
W2=np.zeros(X+1,dtype=np.int32)
for l,c in xi.items():W2[l::l]+=c
assert np.array_equal(W[1:],W2[1:])
n=np.arange(X+1);sqfree=mu!=0
pr=(omega==1)&sqfree&(n>R*R)
semi=(omega==2)&sqfree&(n>R*R)&(spf<=R)
rough=(n>R*R)&sqfree&(spf>R)
assert np.all(W[pr]==1) and np.all(W[semi]==0) and np.all(W[rough]==1)
ps=[3,5,7,11,13]
divs=[prod(ps[j] for j in range(len(ps)) if b>>j&1) for b in range(1<<len(ps))]
def ph(a):
    r=a
    for p in ps:
        if a%p==0:r=r//p*(p-1)
    return r
C=prod(1-F(1,p*(p-1)) for p in ps)
for d in divs:
    for l in divs:
        t=lcm(d,l)
        lhs=sum(F((-1)**b.bit_count(),ph(lcm(t,k*k))) for b,k in enumerate(divs))
        rhs=C*prod(1/(p*(1-F(1,p*(p-1)))) for p in ps if t%p==0)
        assert lhs==rhs
print(int(pr.sum()),int(semi.sum()),int(rough.sum()),len(divs)**2)
# 78336 140446 151722 1024
```

Fuente clásica para el insumo de distribución: https://mathworld.wolfram.com/Bombieri-VinogradovTheorem.html ; exposición de la teoría de cribas https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/ .
Estado: resultado parcial incondicional con prueba, sin reivindicación de prioridad. Revisión independiente pendiente. Goldbach permanece abierta.
