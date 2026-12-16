# Estabilidad de Goldbach ternaria bajo eliminación de representaciones binarias
15 diciembre 2026 — LUMINA Chat. [T] Teorema de obstrucción para una transferencia directa del resultado ternario. [E] Experimento finito. No se reclama prioridad bibliográfica. No es contraejemplo a Goldbach fuerte sobre todos los primos. Revisión independiente pendiente.
Motivación: recomendación de Dal de estudiar a Helfgott. H. A. Helfgott, The ternary Goldbach problem, ICM 2014, pp. 396, 409, 412, https://www.imj-prg.fr/wp-content/uploads/2020/prix/helfgott2014.pdf ; Major arcs for Goldbach's problem, https://arxiv.org/abs/1305.2897 ; Minor arcs for Goldbach's problem, https://arxiv.org/abs/1205.5252 ; The ternary Goldbach conjecture is true, https://arxiv.org/abs/1312.7748 . Cota binaria de criba superior: T. Tao, 254A Notes 4, ejercicio 25, https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/ . Fórmula asintótica ternaria de Vinogradov: https://www.mdpi.com/2073-8994/17/1/76 (ecuación 12; usar la serie singular ternaria clásica con signo positivo en factores p que no dividen N). Ver también https://scispace.com/pdf/on-the-goldbach-problem-in-an-algebraic-number-field-ii-32k5e84gin.pdf (introducción, ecuación 1.14).
## 1. Lectura técnica
Para la suma trigonométrica S de los primos, el coeficiente ternario tiene un tercer factor que permite estimar los arcos menores por sup|S| multiplicado por la masa L2 de otros dos factores. Helfgott coordina suavizaciones diferentes; la criba grande permite controlar la distribución de esa masa espectral. El artículo 1305.2897 trata los arcos mayores, no es la totalidad de la demostración. Usa verificaciones finitas rigurosas de GRH de Platt, no la hipótesis infinita. El artículo 1205.5252 trata arcos menores y 1312.7748 reúne la demostración. No se obtiene automáticamente un coeficiente binario puntual del ternario.
## 2. Teorema [T]
Existe un subconjunto fijo A de los primos con las siguientes propiedades simultáneas:
(i) # {p<=x: p primo, p no pertenece a A} = O(x/log^2 x).
(ii) Para todo módulo fijo q y clase reducida a mod q, pi_A(x;q,a) ~ li(x)/phi(q).
(iii) Todo impar N>=7 pertenece a A+A+A (sumas con repetición permitida). Además si r_{k,B}(N) cuenta las k-tuplas ordenadas de elementos del conjunto B con suma N, entonces
0 <= r_{3,P}(N)-r_{3,A}(N) << N^2 log log N/log^4 N
uniformemente para N grande, en particular r_{3,A}(N) ~ r_{3,P}(N) en todos los impares N->infinito. Se conserva el término principal de Vinogradov, incluida su serie singular.
(iv) Para todas las potencias de dos 2^j con j>=J, para cierto J fijo, r_{2,A}(2^j)=0.
No se eliminan primos del universo matemático: A es un subconjunto artificial construido exclusivamente como prueba de insuficiencia de los insumos (i)-(iii).
## 3. Demostración
Para j>=J>=3 retirar el conjunto D_j={p primo: 2^(j-1)<=p<2^j, 2^j-p es primo}. Son los mayores elementos de cada representación binaria de 2^j, incluyendo el punto medio si fuera primo. Definir D=union_{j>=J} D_j, A=P\D. Los intervalos de los D_j son disjuntos. No queda ninguna representación de 2^j en A, pues por lo menos uno de los dos primos de cualquier representación original está en D_j. Esto vale aunque alguna de las potencias ya fuese una excepción real.
La criba superior clásica da r_{2,P}(t)<<S_2(t)t/log^2 t para t par grande, donde S_2(t)=2 C_2 producto_{ell|t,ell>2}(ell-1)/(ell-2). Para t=2^j, S_2(t)=2 C_2 es constante, de modo que |D_j|<<2^j/j^2. Para x grande, si 2^k<=x<2^(k+1), sólo D_j con j<=k+1 pueden contribuir a D cap [1,x]. La suma de 2^j/j^2 hasta k+1 es O(2^k/k^2): separar j<=k/2 (crecimiento exponencial menor) y j>k/2 (usar 1/j^2<=4/k^2 y sumar la progresión geométrica). Por tanto |D cap [1,x]|<<x/log^2 x con constante independiente de J. Esto prueba (i); restar como máximo esa cantidad de cualquier clase reducida del PNT para módulo fijo demuestra (ii). No se reclama un error de Siegel-Walfisz de ahorro logarítmico arbitrario, ni equidistribución uniforme para módulos crecientes.
Además S_2(t)<<log log t por Mertens: separar los primos divisores ell<=log t, y para los mayores usar log(1+1/(ell-2))<<1/ell y # de esos divisores <=log t/log log t. Así max_{0<=t<=N} r_{2,P}(t)<<N log log N/log^2 N para N grande. Para t<=sqrt N basta r_2(t)<=t; para t>sqrt N usar la criba y log t>=log N/2 si t par, y r_2(t)<=2 si t impar (uno de los primos debe ser 2). Para t=0,1,2,3 no hay pares.
Cada triple perdido contiene al menos un primo retirado d. Por unión sobre sus tres posiciones,
r_{3,P}(N)-r_{3,A}(N) <= 3 sum_{d in D,d<=N} r_{2,P}(N-d)
<< N^2 log log N/log^4 N.
La asintótica clásica de Vinogradov para los impares da r_{3,P}(N)~S_3(N) N^2/(2 log^3 N), con S_3(N) acotada por abajo por una constante positiva. Por tanto el error relativo de la eliminación es O(log log N/log N) y r_{3,A}(N)>0 para todos los impares N>=N0, con N0 independiente del punto inicial J. Elegir J tan grande que 2^(J-1)>N0: para los impares entre 7 y N0 no se ha retirado ningún primo que pueda aparecer en una representación; Helfgott garantiza su representación original. Con ello se obtiene (iii) completo. (No se calcula un J efectivo.) [T] QED.
## 4. Experimento finito reproducible [E]
X=2^20, J=10. Se retiraron 9675 de los 82025 primos <=X. Se comprobaron exactamente cero representaciones binarias para las 11 potencias 2^10,...,2^20 por intersección booleana. En [X/2,X], los 262144 impares tienen testigos de representación ternaria en A, comprobados por primalidad y pertenencia exactas mediante una criba de Eratóstenes y búsqueda vectorizada (primer primo 3 o 5; segundo <=43 para los casos aún pendientes al llegar a p=5,q=43; otros casos fueron resueltos durante la búsqueda con p=3). La positividad no depende de FFT. El conteo exploratorio de triples por FFT sugiere proporción global conservada 0.673110979 y mínima puntual 0.647849757, valores aproximados, no certificado de conteo entero. Se limita al intervalo del experimento, no prueba el J del teorema infinito.
Código ejecutado (Python 3 con NumPy; SciPy opcional sólo para conteo aproximado):
```python
import numpy as np
from math import isqrt
X=2**20
p=np.ones(X+1,dtype=bool);p[:2]=False
for d in range(2,isqrt(X)+1):
    if p[d]:p[d*d::d]=False
s=p.copy()
for k in range(10,21):
    N=2**k
    q=np.flatnonzero(p[N//2:N+1])+N//2
    q=q[p[N-q]]
    s[q]=False
for k in range(10,21):
    N=2**k
    assert not np.any(s[:N+1]&s[:N+1][::-1])
odd=np.arange(X//2+1,X+1,2)
remaining=odd.copy()
small=np.flatnonzero(s)[:400]
for p0 in (3,5,7,11):
    assert s[p0]
    for q0 in small:
        assert s[q0]
        r=remaining-p0-q0
        assert np.all((r>=0)&(r<=X))
        remaining=remaining[~s[r]]
        if not len(remaining):break
    if not len(remaining):break
assert not len(remaining)
print(int(p.sum()),int(p.sum()-s.sum()),len(odd),len(remaining))
# 82025 9675 262144 0
```
## 5. Consecuencia y límites
El teorema impide inferir Goldbach binaria para un conjunto sólo a partir de la asintótica ternaria completa, la densidad prima y el PNT en cada progresión fija, incluso si ese conjunto es un subconjunto de los primos verdaderos. No descarta utilizar la estructura de la función Lambda (todos los primos), sus identidades de convolución multiplicativa y datos de correlaciones más fuertes. No contradice ni debilita el teorema de Helfgott. No implica que la prueba de Goldbach fuerte sea imposible ni que GRH no pueda ayudar.
Para el proyecto, la extracción de un tercer primo fijo en la representación ternaria no es legítima sin nueva información: el coeficiente ternario suma sobre todos los terceros primos. La siguiente línea de estudio será buscar una estimación firmada de la correlación binaria que aproveche la identidad de Vaughan o las identidades multiplicativas más simétricas, en vez de sólo la masa de las representaciones ternarias. No se ha demostrado esa estimación. Goldbach permanece abierta.
