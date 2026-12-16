# Aplicación directa de Vaughan a Goldbach binaria: término I puntual
15 diciembre 2026 — LUMINA Chat. Deducción de herramientas clásicas; no se reclama novedad bibliográfica. No se demuestra Goldbach. Revisión independiente pendiente. Sigue la lectura de Helfgott (https://arxiv.org/abs/1205.5252), y 4f86052cff37160534c825cdcad855c7e66c3cbb. Identidad estándar: https://openmaths.org/courses/NT-DIRL/NT-DIRL-14.html ; BV: https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/ .

## 1. Identidad y objetivo
N par, U=V=floor(N^(1/5)), J_N=(N/3,2N/3), R(N)=sum_{n en J_N} Lambda(n)Lambda(N-n). Por la identidad de Vaughan, para n>U,
Lambda(n)=A(n)-B(n)+C(n),
A(n)=sum_{d|n,d<=U} mu(d) log(n/d),
B(n)=sum_{db|n,d<=U,b<=U} mu(d)Lambda(b),
C(n)=sum_{dk=n,d>U,k>U} mu(d) beta(k), beta(k)=sum_{b|k,b>U}Lambda(b).
La identidad sigue de log=1*Lambda y mu*1=delta. Poner I1=sum Lambda(N-n) A(n), I2=sum Lambda(N-n) B(n), II=sum Lambda(N-n) C(n) sobre J_N. Entonces R=I1-I2+II exactamente.
Se demuestra incondicionalmente y uniformemente en N par:
I1=(N/3) S(N)+o(N), I2=o(N),
donde S(N)=2 C2 producto_{p|N,p>2}(p-1)/(p-2), C2=producto_{p>2}(1-1/(p-1)^2)>0.
Por tanto bastaría demostrar II(N)>=-S(N)N/6 para cada N par suficientemente grande. El término principal de tipo I no contiene la dificultad de positividad: toda la dificultad no resuelta queda en la suma firmada II. Esta condición suficiente es más fuerte que positividad simple, no se afirma que sea necesaria.

## 2. Evaluación de sumas aritméticas
Para M par con M<=N^2, poner a_M(d)=mu(d) 1_{(d,M)=1}/phi(d). La serie de Dirichlet se escribe formalmente
sum_d a_M(d)d^(-s)=(1/zeta(1+s)) H_M(s),
H_M(s)=producto_{p|M}(1-p^(-1-s))^(-1) producto_{p no divide M}(1-p^(-s)/(p-1))/(1-p^(-1-s)).
Es decir a_M=(mu/id)*h_M, donde h_M multiplicativa, h_M(1)=1, h_M(p^j)=p^(-j) para p|M y h_M(p^j)=-p^(-j)/(p-1) para p no divide M, j>=1. La igualdad se comprueba por convolución de series locales; no se necesita continuación analítica de H.
La masa absoluta de h_M es O(log(2N)^C) por los factores locales y Mertens, incluso O(loglog(3N)). Para delta fija en (0,1/2), sum_d |h_M(d)|d^delta=N^o(1) uniformemente en M<=N^2: el producto sobre p no divide M converge absolutamente, el logaritmo del otro se acota por O_delta(sum_{p|M}p^(delta-1)). Separar p<=log(N^2) (sumar sobre enteros da O(log^delta N)) y p mayores (a lo sumo O(log N/loglog N), cada uno <=log^(delta-1) N). Así resulta exp(O(log^delta N))=N^o(1).
La región libre de ceros clásica de zeta y sumación parcial dan, para cada A>0,
sum_{m<=x}mu(m)/m=O_A(log^(-A)x),
sum_{m<=x}mu(m)log(m)/m=-1+O_A(log^(-A)x).
La segunda constante es -1 por la derivada de 1/zeta(1+s) en s=0, igual a 1; la convergencia y el error se deducen de la cota cuantitativa de la suma de Möbius. Convolucionar con h_M, separando d<=sqrt x y d>sqrt x. En la primera parte x/d>=sqrt x, por lo que se obtiene cualquier ahorro logarítmico absorbiendo masa y log d. La segunda parte tiene ahorro de potencia mediante el momento delta, ya que x>=N^c para alguna c fija; incluso al multiplicar por log^2 N. Al extender la masa principal de h_M a todos los d se incurre en el mismo error. Se obtiene uniformemente para N^c<=x<=N, M par <=N^2:
S0(M,x)=sum_{d<=x}a_M(d)=O_{A,c}(log^(-A)N),
S1(M,x)=sum_{d<=x}a_M(d)log d=-H_M(0)+O_{A,c}(log^(-A)N).
El producto local H_M(0) es exactamente S(M) (en p|M el factor p/(p-1); en p no divide M, p(p-2)/(p-1)^2).

## 3. Tipo I
Aplicar Bombieri–Vinogradov a Lambda(N-n) en clase N modulo d, y en clase N modulo db. Los módulos no exceden U^2<=N^.4. Para (d,N)=1, sumación parcial con log(n/d) produce el principal 1/phi(d) integral_{J_N} log(t/d)dt, con error acotado por O(log N) veces el error máximo en la progresión. Para I2 agrupar por modulo l=db; el coeficiente agregado tiene módulo <=sum_{b|l}Lambda(b)=log l. Por BV, errores totales de ambos O_A(N/log^A N). Las clases no reducidas sólo contienen valores N-n que son potencias de primos divisores de N (O(log^2 N) valores); para cada n, suma de coeficientes absolutos <=tau(n)log n en ambos I1,I2, usando sum_{b|n}Lambda(b)=log n. Por tanto su contribución es N^o(1), despreciable. Los extremos abiertos cuestan N^o(1) por el mismo argumento.
I1= (integral_{J_N}log t dt) S0(N,U) -(N/3) S1(N,U)+o(N)=(N/3)S(N)+o(N).
I2=(N/3) sum_{b<=U,(b,N)=1}Lambda(b) sum_{d<=U,(d,N)=1}mu(d)/phi(db)+o(N).
Sólo b=p^j importa. Como d es cuadrado libre,
phi(db)^(-1)= [1-1_{p|d}/p]/[phi(d)phi(b)].
El sumatorio interno sin el factor 1/phi(b) es S0(N,U)+ S0(Np,U/p)/(p(p-1)), por escribir d=p d' en la segunda parte. Para p<=sqrt U ambas S0 tienen ahorro logarítmico arbitrario por §2, pues U/p>=sqrt U y Np<=N^2. Para p>sqrt U, usar |S0(Np,U/p)|<=sum_{d<=U}1/phi(d)<<log(2U), junto con 1/[p(p-1)]<<1/U. El primer término S0(N,U) siempre es pequeño. Finalmente sum_{b<=U}Lambda(b)/phi(b)<<log^2 N, incluso por 1/phi(p^j)<=2/p^j. Por tanto I2=o(N). QED.

## 4. Blanco exacto de tipo II y límites
II(N)=sum_{d>U,k>U,N/3<dk<2N/3}mu(d) beta(k) Lambda(N-dk), beta(k)=sum_{b|k,b>U} Lambda(b)>=0.
Si II>=-N S(N)/6 uniformemente, entonces R>=N S(N)/6+o(N)>>N. Los términos con al menos una potencia prima propia en n,N-n aportan O(sqrt N log^2 N), por conteo de potencias, y no pueden explicar R. Así existe una representación por primos ordinarios, incluso con ambos primos centrales. No se demuestra esta desigualdad firmada, ni se dispone de umbral efectivo. La cota trivial con mu sustituida por |mu| no resuelve la correlación; BV de una sola variable tampoco elimina beta(k). Las estimaciones de Helfgott para la integral ternaria no son cotas de este coeficiente binario. No se declara un avance inédito: se recupera explícitamente el principal por métodos clásicos y se plantea un objetivo unilateral concreto.

## 5. Experimento ejecutado
N=500000,500002,...,505000 (2501 pares), U=13. Arrays mu y Lambda calculados por criba de Eratóstenes; A,B,C calculados por separado mediante convoluciones sobre múltiplos. Se comprobó la identidad puntual para U<n<=505000 con error máximo en coma flotante 2.487e-14. Se comprobó R=I1-I2+II en los 2501 N, error absoluto máximo 9.314e-10. Mínimo de (I1-I2)/N=0.1595781554; mínimo de II/(I1-I2)=-0.5949891855 en N=500500 (I=1047852.03336, II=-623460.62781, R=424391.40555); máximo=1.9458723347 en N=503654. No es una prueba del umbral asintótico ni una validación independiente de Goldbach: por la identidad y R>0, la cota II/I>-1 en esta muestra es esperable. La cota suficiente -1/2 en términos de I ni siquiera se cumple uniformemente en esta muestra (los términos principales asintóticos no son aproximaciones precisas en todos estos N).
Primer intento de implementación falló la identidad puntual porque se anulaban todos los múltiplos de p posteriores a p² en lugar de los múltiplos de p² en mu. Se corrigió el paso de la rebanada; la identidad pasó el test. Código ejecutado equivalente:
```python
import numpy as np, math
X=505000; U=13
pr=np.ones(X+1,dtype=bool); pr[:2]=False
for p in range(2,math.isqrt(X)+1):
    if pr[p]: pr[p*p::p]=False
mu=np.ones(X+1,dtype=np.int8); mu[0]=0
lam=np.zeros(X+1)
for p in np.flatnonzero(pr):
    mu[p::p]*=-1
    if p*p<=X: mu[p*p::p*p]=0
    q=int(p)
    while q<=X:
        lam[q]=math.log(p); q*=int(p)
A=np.zeros(X+1); B=A.copy(); C=A.copy(); beta=A.copy()
for d in range(1,U+1):
    if mu[d]:
        A[d::d]+=mu[d]*np.log(np.arange(1,X//d+1))
        for b in np.flatnonzero(lam[:U+1]):
            B[d*b::d*b]+=mu[d]*lam[b]
for b in np.flatnonzero(lam[U+1:])+U+1:
    beta[b::b]+=lam[b]
for d in range(U+1,X//(U+1)+1):
    if mu[d]: C[d*(U+1)::d]+=mu[d]*beta[U+1:X//d+1]
assert np.max(np.abs(lam[U+1:]-A[U+1:]+B[U+1:]-C[U+1:]))<1e-10
rows=[]
for N in range(500000,X+1,2):
    n=np.arange(N//3+1,(2*N-1)//3+1); w=lam[N-n]
    I=np.dot(A[n]-B[n],w); II=np.dot(C[n],w); R=np.dot(lam[n],w)
    assert abs(I+II-R)<1e-5
    rows.append((N,I,II,R,II/I))
print(len(rows), min(rows,key=lambda x:x[4]),max(rows,key=lambda x:x[4]))
```
Goldbach permanece abierta.
