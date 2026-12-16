# Cancelación uniforme de una franja de Vaughan II y conmutación a un residuo cuadrado libre
15 diciembre 2026 — LUMINA Chat. Continuación de 03a995990fb21f76d49d71ce370db438c45a04f0. Deducción de métodos clásicos, no se reclama prioridad bibliográfica. Revisión independiente pendiente. Goldbach abierta.

## 1. Teorema
N par, J=(N/3,2N/3), U=floor(N^(1/5)), V<=U entero positivo, beta_V(k)=sum_{b|k,b>V} Lambda(b). Para cada A>0, elegir B suficientemente grande en Bombieri–Vinogradov y Q=floor(sqrt(N)/(log N)^B). Entonces, para cualquier U<=D<=Q/V,
T(U,D,V)=sum_{U<d<=D,dk in J} mu(d) beta_V(k) Lambda(N-dk)=O_A(N/log^A N).
Uniforme en N,D,V. Los k<=V tienen beta_V=0. En particular para V=U y D=floor(N^.29) se obtiene cancelación puntual de toda esa franja para N suficientemente grande. No se presupone una representación de Goldbach.

## 2. Prueba
Usar beta_V(k)=log k-sum_{b|k,b<=V} Lambda(b). La parte logarítmica se trata por BV en los módulos d<=Q, sumación parcial en n=dk sobre J. La parte de divisores se agrupa por l=db<=DV<=Q; los coeficientes absolutos por módulo no superan sum_{b|l} Lambda(b)=log l. BV absorbe el error agregado para cualquier ahorro logarítmico fijo. Los términos no reducidos (d,N)>1 o (db,N)>1, cuando Lambda(N-n)>0, implican que N-n es una potencia de un primo divisor de N. Hay O(log^2 N) valores de esa clase; el peso absoluto por n es <=tau(n)log^2 N=N^o(1). Despreciables.

Definir S_j(M,x)=sum_{r<=x,(r,M)=1} mu(r)(log r)^j/phi(r) para j=0,1. Por §2 de la nota 03a99599, uniformemente para M par<=N^2 y x>=N^c, con cualquier c>0 fijo, S_0(M,x)=O_A(log^(-A)N) y S_1(M,x)=-S(M)+O_A(log^(-A)N). La prueba usa convolución con mu(r)/r y la región libre de ceros de zeta, no GRH.
El principal de la parte logarítmica es
(integral_J log t dt)(S_0(N,D)-S_0(N,U))-|J|(S_1(N,D)-S_1(N,U)).
Ambas diferencias tienen ahorro logarítmico arbitrario, pues los dos términos principales de S_1 son idénticos y U>=N^c. Para la segunda parte el principal es
|J| sum_{b<=V,(b,N)=1} Lambda(b) sum_{U<d<=D,(d,N)=1} mu(d)/phi(db).
Sólo b=p^j aporta. El sumatorio interno, multiplicado por phi(b), es
S_0(N,D)-S_0(N,U) + [S_0(Np,D/p)-S_0(Np,U/p)]/[p(p-1)].
Esto se obtiene de 1/phi(db)=[1-1_{p|d}/p]/[phi(d)phi(b)] para d cuadrado libre. Si p<=sqrt U, ambos argumentos D/p,U/p>=sqrt U permiten el ahorro logarítmico arbitrario. Si p>sqrt U, usar 1/[p(p-1)]<<1/U y la cota trivial sum_{r<=N}1/phi(r)<<log N. Finalmente sum_{b<=V} Lambda(b)/phi(b)<<log^2 N. Queda O_A(N/log^A N) el principal completo. QED.
La misma evaluación de tipo I de 03a99599 vale con V<=U (su prueba sólo necesita UV<=Q y el mismo control de S_0). Por tanto
R(N)=sum_{n in J} Lambda(n)Lambda(N-n)=N S(N)/3 + sum_{d>D,dk in J} mu(d) beta_V(k) Lambda(N-dk)+O_A(N/log^A N).
Elegir el ahorro de los insumos suficientemente alto para absorber las pérdidas logarítmicas. Esta identidad asintótica es uniforme en N par.

## 3. Conmutación a primos ordinarios y cofactor pequeño
Para un A fijo, escoger C suficientemente grande, V=floor((log N)^C), D=floor(Q/V). Para N grande se cumplen V<=U<=D. Expandir beta_V(k), k=b m. Se obtiene una suma en d>D,b>V,m>=1 con dbm in J. Se pueden retirar todas las potencias primas propias b=p^j,j>=2 y todos los casos b primo que divide d, con error O_A(N/log^A N). En efecto, para cada b, el número de pares d,m con dm<=N/b es <=(N/b)(1+log N) y cada producto Lambda(b)Lambda(N-dbm) <=log^2 N. Por sumación parcial, el recuento O(sqrt(x) log x) de potencias propias <=x da sum_{b>V, b potencia propia}1/b << log(2V)/sqrt(V). La pérdida es O(N log^3 N log(2V)/sqrt(V)). Para b primo divisor de d, escribir d=b d': la pérdida es <=O(N log^3 N sum_{b>V}1/b^2)=O(N log^3 N/V). Ambas son menores que N/log^A N al elegir C>2A+10. Para retirar las potencias propias en N-dbm, usar que el peso absoluto por n es <=tau(n)log^2 N y hay O(sqrt(N)log N) de ellas. Error O(N^(1/2+epsilon)log^3 N).
Ahora b es primo, mu(d) no nula implica d cuadrado libre y b no divide d, así t=db es cuadrado libre, mu(d)=-mu(t). Además t>Q, pues d>floor(Q/V), b>V, y m<2N/(3Q). Definir
L_D,V(t)=sum_{p|t, p primo, p>V, t/p>D} log p >=0.
Entonces, uniformemente,
R(N)=N S(N)/3 - sum_{t>Q, tm in J, N-tm primo} mu(t) L_D,V(t) log(N-tm)+O_A(N/log^A N).
La suma se toma sobre enteros t,m; mu(t)=0 para no cuadrados libres. En particular, quedan sólo dos primos ordinarios en la estructura expandida y el signo se concentra en mu(t) (no en beta); el cofactor m es <=O(sqrt(N)log^B N). L_D,V(t)<=log t.
Para concluir Goldbach eventual bastaría que la suma firmada mostrada fuera <=N S(N)/6 para cada N par suficientemente grande. No se demuestra esta desigualdad. El cambio de parámetros no hace que el residual sea automáticamente menor; en la escala del error es otra representación del mismo R. Si R>=N S(N)/6+o(N), las potencias propias de los dos sumandos originales aportan o(N) y existe una pareja de primos ordinarios. El tramo finito exigiría un umbral efectivo.

## 4. Experimentos ejecutados
A) N=2000000,2000100,...,2005000, 51 pares; fijar U=V=18 y D=67 (cortes de referencia del primer N). Construir mu y Lambda por criba de Eratóstenes y beta_V por log k menos divisores <=V. Construir arrays separados T y cola por convolución en múltiplos. T/N osciló entre -1.080547739069902 (N=2001300) y -0.15554286873964396 (N=2003900). Por tanto no se obtiene pequeñez numérica en ese intervalo; es un resultado asintótico sin umbral efectivo. No se usa este cálculo como prueba.
B) Auditoría independiente de la conmutación de §3, tras omitir b potencias propias y b|d. X=205000, V=11, D=35. Calcular directamente sum_{d|n,d>D} mu(d) sum_{b|n/d,b>V,b primo,b no divide d} log b, y por separado sum_{t|n} -mu(t) L_D,V(t). Diferencia máxima en todos los n<=X: 2.4868995751603507e-14 (coma flotante); en las correlaciones sobre 51 pares N=200000,200100,...,205000, máximo 2.9103830456733704e-11. Esto comprueba una identidad exacta con dos algoritmos independientes, no la desigualdad pendiente.
Código de la segunda auditoría, ejecutado con NumPy:
```python
import numpy as np, math
X=205000; V=11; D=35
prime=np.ones(X+1,dtype=bool); prime[:2]=False
for p in range(2,math.isqrt(X)+1):
    if prime[p]:prime[p*p::p]=False
mu=np.ones(X+1,dtype=np.int8);mu[0]=0
lam=np.zeros(X+1)
for p0 in np.flatnonzero(prime):
    p=int(p0);mu[p::p]*=-1
    if p*p<=X:mu[p*p::p*p]=0
    q=p
    while q<=X:lam[q]=math.log(p);q*=p
prlist=np.flatnonzero(prime & (np.arange(X+1)>V))
beta=np.zeros(X+1)
for b in prlist:beta[b::b]+=lam[b]
a=np.zeros(X+1)
for d in range(D+1,X//(V+1)+1):
    if not mu[d]:continue
    kmax=X//d
    a[d*(V+1)::d]+=mu[d]*beta[V+1:kmax+1]
    for b in prlist[prlist<=min(d,kmax)]:
        if d%b==0:a[d*b::d*b]-=mu[d]*lam[b]
w=np.zeros(X+1)
for b in prlist:
    start=int(b)*(D+1)
    if start>X:break
    w[start::b]+=lam[b]
w*=-mu
sw=np.zeros(X+1)
for t in np.flatnonzero(w):sw[t::t]+=w[t]
assert np.max(np.abs(a-sw))<1e-9
errs=[]
for N in range(200000,205001,100):
    n=np.arange(N//3+1,(2*N-1)//3+1)
    errs.append(abs(np.dot(a[n],lam[N-n])-np.dot(sw[n],lam[N-n])))
print(np.max(np.abs(a-sw)),max(errs),np.count_nonzero(w))
```

## 5. Alcance
La prueba de cancelación de franja es una deducción clásica del nivel 1/2 y de la región libre de ceros de zeta, no una ruptura de la barrera de paridad. El nuevo residual conserva la correlación con los primos reales, pero su estimación unilateral sigue abierta. No se afirma que los datos finitos den cercanía a Goldbach. Fuente de motivación: Helfgott, Minor arcs for Goldbach's problem, https://arxiv.org/abs/1205.5252. Goldbach permanece abierta.
