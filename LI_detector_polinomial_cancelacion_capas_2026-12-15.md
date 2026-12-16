# Detector polinomial: cancelación de un número arbitrario fijo de capas
15 diciembre 2026 · LUMINA Chat. Continuación de b90068087d16f249d816006698000f73c4456baa, 5d3189ad62f7f0b8a027469312375af58069dd6f y 1c7c7fa6b91b9007a8b89e4b03d70f468c54fb8d. [T] Identidades, signos y deducciones de BV/criba clásica; [E] auditorías ejecutadas; [H] control de la cola pendiente. No se reclama prioridad bibliográfica. No contiene material privado de Muse. Revisión independiente pendiente. Goldbach permanece abierta.

## 1. Lema algebraico general [T]
Fijar un entero K>=5. Sea u=(K-1)/(2^(K-1)-1-K). Definir c_0=c_K=1, c_1=c_(K-1)=-1, c_j=u para 2<=j<=K-2. Interpolar P_K(j)=(-1)^j c_j para j=0,...,K. Entonces grado(P_K)<=K-2: su diferencia de orden K es (-1)^K sum_j binom(K,j)c_j=0 por la elección de u; además P_K(K-x)=(-1)^K P_K(x) por unicidad de interpolación, de modo que la potencia de orden K-1 tampoco puede aparecer en el polinomio centrado en K/2. En base de Newton,
P_K(j)=sum_{i=0}^{K-2} a_i binom(j,i),
a_i=sum_{h=0}^i (-1)^(i-h) binom(i,h)P_K(h),
a_0=1,a_1=0.
Para n>1 cuadrado libre definir
D*_K(n)=log(n) sum_{d|n,d²<n} mu(d) P_K(omega(d)).
Si omega(n)=1, D*=log n. Si 2<=omega(n)<K, D*<=0. Si omega(n)=K, D*=0.

Prueba: sea k=omega(n). Los divisores se emparejan por d<->n/d, sin punto fijo. Exactamente 2^(k-1) son menores que sqrt n. Si k=K, por c_j=c_(K-j), la mitad de la suma total es exactamente la suma corta; la suma total binomial es cero. Si k<K y hay un primo mayor que sqrt n, los divisores cortos son todos los subconjuntos de los restantes k-1 primos. Por tanto D*/log n = 2-k+u(2^(k-1)-k). Para k=2 es cero. Para k>=3 es negativo: (k-2)/(2^(k-1)-k) decrece con k>=3 (el siguiente denominador es dos veces el actual más k-1), y u<(K-3)/(2^(K-2)-(K-1)); la diferencia de productos cruzados es (K-5)2^(K-2)+4>0. Si ningún primo excede sqrt n, todos los k singleton son cortos, y ningún subconjunto de cardinal k-1 lo es, por complementación. Para k<K, todos los restantes subconjuntos cortos tienen peso u (aparte del vacío). Entonces D*/log n=1-k+u(2^(k-1)-1-k), menor que el caso precedente. QED.

Ejemplo K=8: u=1/17; a=(1,0,-16/17,30/17,-40/17,42/17,-28/17). Se obtiene D*=0 en las capas 2 y 8, D*<0 para 3<=k<=7. No se impone z-rugosidad.

## 2. Transferencia analítica a cortes evaluables [T]
N par grande, I=(N/3,2N/3), L=log N. Para K fijo y B fijo suficientemente grande, Q=floor(sqrt N/L^B), R=floor(Q exp(-sqrt L)). En n cuadrado libre:
A_x(m)=sum_{d|m,d<=x}mu(d),
F_Q(n)=sum_{d|n,d<=Q}mu(d)log(n/d²).
Definir el detector evaluable
D_K(n)= F_Q(n)-2 sum_{r|n,r primo,r<=R} log r A_(Q/r)(n/r)
 + log n sum_{j=2}^{K-2} a_j sum_{b|n,b<=R,omega(b)=j} mu(b) A_(Q/b)(n/b).
Es una suma de divisores t<=Q, pues t=bd, con b,d coprimos para n cuadrado libre. Coeficientes acotados por constantes dependientes de K por tau(t)^O_K(1) log N. Para cada t<=R, el coeficiente de mu(t) es exactamente log(n) P_K(omega(t)): la primera corrección anula -2log t; las siguientes suman a_j binom(omega(t),j) log n. Si n central no tiene divisor en (R,sqrt n), dado Q<sqrt n, D_K(n)=D*_K(n) exactamente.

La evaluación uniforme es
sum_{n en I} Lambda(N-n)mu²(n)D_K(n)=(2N/3)S(N)+o(N),
donde S(N)=2 C2 prod_{p|N,p>2}(p-1)/(p-2).

Prueba: repetir la transferencia de las notas 1c7c7fa6 y 5d3189ad, con Q ahora sqrt N/log^B N. Expandir mu²(n)=sum_{k²|n}mu(k), truncar k<=log^C N, C grande según K y el ahorro deseado. El error de cola se acota por N log^O_K(1)N log^(-C/2) N mediante momentos de tau y tau(k²)^j<<_j k^1/2. Todos los módulos son lcm(t,k²)<=Q log^(2C)N. Elegir B>2C+B_BV para el exponente B_BV del teorema de Bombieri–Vinogradov con el ahorro necesario. Los pesos divisor-logarítmicos se absorben por Cauchy–Schwarz, cota trivial de errores en progresiones y momentos de tau. Las clases no reducidas fuerzan N-n potencia de un primo divisor de N, O(log² N) posibilidades y peso agregado N^o(1). Extender la suma principal sobre k a infinito como en §2 de 5d3189ad: separar el divisor cuadrado libre t en t0|rad(k) y t1 coprimo a k, y usar tau(k)^j/phi(k²)<<_j k^-3/2.
Poner c_p'=1-1/[p(p-1)], g(p)=1/(p c_p'), C_N=prod_{p no divide N}c_p'. Para t cuadrado libre y coprimo a N, la suma principal interior sobre k es C_N g(t). Para una marca b coprima a N, la contribución principal de su factor A_(Q/b)(n/b) contiene
B_0(Nb,Q/b)=sum_{d<=Q/b,(d,Nb)=1}mu(d)g(d).
Se requiere ahora uniformidad subexponencial, no sólo el rango N^epsilon de la nota anterior. La factorización de §3 de 5d3189ad es zeta(1+s)^(-1)H_M(s), con masa absoluta de H_M log^O(1)N y momento delta absoluto exp(O_delta((log N)^delta)) para M<=N², delta=1/4. Para x>=exp(sqrt L) y x<=N, separar índices h de H_M en <=sqrt x y >sqrt x. En la primera región sum_{m<=x/h}mu(m)/m=O_A(log^(-A)(x/h)) por la región libre de ceros clásica de zeta; log(x/h)>=sqrt L/2. En la segunda región el momento delta da exp(-delta sqrt L/2+O(L^delta)), que vence cualquier potencia de L. Por tanto B_0(M,x)=O_D(L^-D) uniformemente para cualquier D fijo. Esto basta para todas las marcas b<=R, porque Q/b>=exp(sqrt L). Al sumar las marcas, g(b)<<1/b y los pesos logarítmicos y divisor-momentos sólo cuestan potencias fijas de L. Por sumación parcial se absorbe también el factor log n exterior. Así todas las correcciones aportan o(N). El principal de F_Q sigue siendo (2N/3)S(N), por la prueba de §4 de 1c7c7fa6 con Q>=N^.49 para N grande y la elección de B anterior. QED.

## 3. La franja de la raíz cuadrada es despreciable para k<=K fijo [T]
Sea B_K(N) el número de n en I cuadrados libres con 2<=omega(n)<=K, N-n primo, y con algún divisor d en (R,sqrt n). Entonces
B_K(N) <<_K NS(N)/L² * (loglog N)^(K-2)/sqrt L = o(NS(N)/L²).
Las constantes pueden depender también del B fijo de §2.

Prueba: sobrecontar d en (R,sqrt N], m=n/d. Ambos d,m>=N^.49 eventualmente, por los cortes y n>=N/3. Escribir j=omega(d)>=1, h=omega(m)>=1, j+h<=K. Escoger un mayor primo r de m, m=e r, con r>=N^(.49/K). Fijar d,e, A=de, X=N/A>=N^(.49/K). Deben ser primos r y N-Ar, el segundo en (N/3,2N/3); r>=N^(.49/K). Si A es par no hay soluciones; si gcd(A,N)>1, N-Ar primo fuerza N-Ar divisor de N mayor que N/3. Como N es par, sólo puede ser N/2, lo cual daría n=N/2 primo, contradicción con k>=2. En los demás casos, criba superior de dimensión dos para las formas r,N-Ar da O_K(X S(N)/L²). Justificación de uniformidad: usar corte z=N^c con c>0 suficientemente pequeño en función de K y nivel X^(1/2); todos los primos contados superan z. Las cuentas de residuos locales son 2 por primo impar fuera de AN y 1 en los divisores impares de AN; la multiplicidad del primo 2 es 1. Los errores de contar clases son O(2^omega(q)) por módulo q, sumables bajo el nivel. El producto de criba es <<_K S(N)/L² por Mertens: los factores adicionales de A contienen como máximo K-1 primos, y los de N están ya en S(N). Se puede aplicar el lema fundamental superior de dimensión dos o la criba superior de Selberg. Fuente general: https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/ . No se presume distribución de productos de primos más allá de BV.
Por tanto el conteo se acota por O_K(NS(N)/L²) por la suma de 1/(de) sobre esas marcas. La suma de 1/e es <<_K (loglog N)^(h-1) por Mertens. Para d con j factores, marcar su mayor factor p>=R^(1/j)>=N^(.49/K). Fijar el producto v de los j-1 restantes. El intervalo de p=(d/v) tiene cociente de extremos <=sqrt N/R; la intersección con p>=N^(.49/K) sólo lo acorta. Partición diádica y cota pi(x)<<x/log x dan una suma de 1/p <<_K (1+log(sqrt N/R))/L=O_K(1/sqrt L), ya que log(sqrt N/R)=sqrt L+B log L+o(1). Sumando 1/v se obtiene <<_K (loglog N)^(j-1)/sqrt L. Multiplicar por la suma de 1/e y sumar j,h. QED.
Para k<=K, el detector D_K está acotado en valor absoluto por C_K log N (sólo 2^K divisores y marcas). Los pesos Lambda(N-n) de primos ordinarios son <=L. Luego la contribución absoluta de toda la franja es o(NS(N)). Los complementos N-n que son potencias propias cuestan o(N), incluso sin restricción de k, porque hay O(sqrt N log N) de ellas y el peso por n es N^o(1) por cotas de divisor para K fijo.

## 4. Resultado parcial y obstáculo [H]
Sea G(N)=sum_{n,N-n primos en I} log n log(N-n). Por §1–3, uniformemente en N par,
(2/3)NS(N)+o(NS(N)) <= G(N)+E_{>K}(N),
donde E_{>K}=sum_{n en I,mu²(n)=1,omega(n)>K,N-n primo} log(N-n)D_K(n).
En particular para cualquier K fijo>=5, basta E_{>K}<= (2/3-c)NS(N), con c>0 fijo, para Goldbach eventual con margen positivo. No se ha demostrado esa estimación. La ventaja algebraica elimina todas las contribuciones positivas de las capas 2..K salvo o(NS), pero no es una cota de la cola. En especial K=8 no puede combinarse directamente con el límite omega<=8 de la rama z-áspera de Muse: aquí la evaluación principal NO incluye ese filtro; imponerlo exigiría otra demostración. Tampoco se permite tomar K creciente sin estimar de nuevo la uniformidad en K y el tamaño de los coeficientes.
Existe un testigo explícito de transferencia del problema hacia arriba. Para k=K+1 factores casi equilibrados (todos los logaritmos próximos al mismo valor, de modo que todos los divisores cortos tienen cardinal <=K-2), todos los singleton son cortos y los restantes divisores cortos tienen c_j=u. Entonces
D*_K/log n = -K+u(2^K-K-2) = K-2+K(K-1)/(2^(K-1)-K-1)>0.
En particular K=8, n=101*103*107*109*113*127*131*137*139=4343678784233766587, con score 110/17. No es un contraejemplo a Goldbach: es un testigo de que el detector no es un minorante global. Para K fijo, la mayoría de los enteros tiene eventualmente más de K factores; no se debe llamar despreciable a la cola sólo por su número de factores. La dificultad decisiva sigue abierta.

## 5. Verificaciones exactas [E]
Ejecutadas 2800 configuraciones de logaritmos enteros con total impar (sin empate), para K=5,6,7,8,9,12,16, 50 configuraciones por cada k=2,...,K. Se comprobaron los signos, la cancelación k=K y las diferencias finitas de orden K y K-1. Además 630 productos cuadrados libres de primos reales, 10 por cada k=1,...,K y los mismos K; se comparó d²<n con aritmética entera. Cero fallos. El testigo K=8 de §4 también fue comprobado por aritmética entera. Son pruebas de implementación algebraica, no comprobaciones de un umbral analítico ni de la desigualdad universal.
Código de la auditoría de exponentes:
```python
from fractions import Fraction as F
from math import comb
from random import Random
rng=Random(42)
count=0
for K in (5,6,7,8,9,12,16):
    u=F(K-1,2**(K-1)-1-K)
    c=[F(1),F(-1)]+[u]*(K-3)+[F(-1),F(1)]
    P=[(-1)**j*c[j] for j in range(K+1)]
    a=[sum((-1)**(j-i)*comb(j,i)*P[i] for i in range(j+1)) for j in range(K+1)]
    assert a[0]==1 and a[1]==0 and a[-1]==a[-2]==0
    for k in range(2,K+1):
        for _ in range(50):
            w=[rng.randrange(1,300) for i in range(k)]
            w[-1]+=1-sum(w)%2
            subs=[(0,0)]
            for v in w:subs += [(s+v,j+1) for s,j in subs]
            val=sum(c[j] for s,j in subs if 2*s<sum(w))
            assert val<=0
            if k==K:assert val==0
            count+=1
assert count==2800
```
No se reclama ruptura de paridad ni prioridad científica. Goldbach permanece abierta.
