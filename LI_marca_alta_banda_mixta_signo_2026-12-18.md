# Banda mixta de la marca alta: coeficientes exactos y signo doble

Continuación de la nota de la marca alta (6b1d5e49). Sean z=N^(9/80), y=N^(221/600), Y=N^(31/80), Q=√N/(log N)^B (B fijo positivo), y≤r<Y primo. En esta nota primero se restringe al soporte n=N−p libre de cuadrados y z-áspero, y se conserva esa restricción. Sea w(n)=1−ρ(n)/2 en el soporte, con ρ el número de factores en [z,y), D_Q(n)=Σ_{d|n,d≤Q}μ(d) y H(v)=v(v+2)/3.

## [T] Tabla de la banda Q/r < m ≤ Q

En el retículo de divisores de un n del soporte, defínase w(n)H(D_Q(n))=Σ_{s|n} b_Q(s). Tras marcar r, para m coprimo con r, el coeficiente del módulo rm es c_r(m)=b_Q(m)+b_Q(rm). Póngase k=ω(m), j=#{q|m:q≤Q/r} y l=ρ(m). Para N suficientemente grande:

| k | c_r(m) en Q/r < m ≤ Q |
|---|---|
| 1 | −(1−l/2)/3 (necesariamente j=0) |
| 2 | 0 si j=2; 1/6 si j=1 y l=2; 1/3 en los demás casos |
| 3 | −(1+binom(j,2))/3 |
| 4 | 1/3 |

No hay k≥5 porque z⁵>Q. Hasta Q/r el coeficiente es cero, como en la nota anterior.

**Prueba.** Para m≤Q, al invertir, se cancelan los términos sin r y queda c_r(m)=Σ_{t|m}μ(m/t)w(rt)H(D_Q(rt)). Como r z²>Q, los únicos divisores admitidos que contienen r son r y los rq con q≤Q/r. Para t>1 todos los divisores de t están admitidos y suman cero, de modo que D_Q(rt)=j(t)−1; para t=1, D_Q(r)=0. Además w(rt)=1−ρ(t)/2. Así, 3c_r(m) es μ(m) más el coeficiente multilineal completo en el polinomio (1−Σ_{q<y}x_q/2)((Σ_{q≤Q/r}x_q)²−1), con x_q²=x_q. El término μ(m) corrige el valor en el subconjunto vacío. Todos los primos ≤Q/r son menores que y; si k≥3, todos los factores son menores que y, pues yz²>Q. Desarrollar los términos de grados 1, 2, 3 y 4 da la tabla. Este argumento es una identidad de coeficientes; no intercambia una suma sobre n ásperos por una suma sobre todos los n.

## [T] En la capa de seis factores la banda agregada tiene ambos signos

Sea n=ru en el soporte con u producto de cinco primos distintos. Todos los cinco son <y (y²z⁴>N); todo divisor de u con hasta tres factores es ≤Q (el de tres factores es ≤N/(y z²), y los de uno y dos son menores que alguno de tres). Todo divisor con al menos dos factores supera Q/r. Sea j=#{q|u:q≤Q/r}, y a el número de divisores de u con cuatro factores y ≤Q. Sumando la tabla para los m|u de la banda se obtiene
```
Σ_{Q/r < m ≤ Q, m|u} c_r(m)
  = (a − 4 binom(j,2) − j(5−j)/2 − (5−j)/2)/3.
```
En efecto, las parejas dan (10−binom(j,2)−j(5−j)/2)/3 y las ternas dan −(10+3binom(j,2))/3; las de cuatro dan a/3. Los factores aislados aportan −(5−j)/6.

Ambos signos ocurren con primos verdaderos y con N/3<n<N/2. Tome X→∞, elija primos r y cinco q distintos de tamaños ≍X^t y ≍X^v, respectivamente, con t+5v=1 (intervalos disjuntos de razón dos bastan por Bertrand). Para n=r∏q, elija p primo entre n y 2n y defina N=n+p. Las holguras de exponente hacen que los factores sean z-ásperos, r∈[y,Y), y todos los q sean <y:
* t=.38, v=.124: j=0, a=5, saldo **+5/6**.
* t=.37, v=.126: j=5, a=0, saldo **−40/3**.

Por tanto, ni siquiera después de agrupar todos los módulos mixtos de esa capa por el mismo primo desplazado se obtiene signo uniforme. Multiplicar por el coeficiente negativo de la corrección (−3/35) solo invierte los signos. Esto descarta esa eliminación puntual de la banda mixta, no una desigualdad entre franjas que use la distribución de N−rm. No se acota el bloque m>Q ni se demuestra Goldbach.

## Verificación entera reproducible

El siguiente código compara la tabla con la inversión, sin usar la expansión polinómica. Los tipos 0,1,2 corresponden a primo pequeño (≤Q/r), primo de [z,y) no pequeño, y primo ≥y; se incluyen sobreconjuntos de los tipos realizables.
```python
from itertools import product, combinations
from math import comb
checks = 0
for k in range(1, 5):
    for types in product(range(3), repeat=k):
        if types.count(2) > 1 or (k >= 3 and 2 in types):
            continue
        j, l = types.count(0), k-types.count(2)
        total = 0
        for h in range(1, k+1):
            for t in combinations(range(k), h):
                jj = sum(types[i] == 0 for i in t)
                ll = sum(types[i] != 2 for i in t)
                total += (-1)**(k-h) * (2-ll) * (jj*jj-1)
        expected = [None, 0 if j else l-2,
                    0 if j == 2 else 1 if j == 1 and l == 2 else 2,
                    -2*(1+comb(j, 2)), 2][k]
        assert total == expected
        checks += 1
for j, a in product(range(6), repeat=2):
    types = [0]*j + [1]*(5-j)
    singles = -(5-j)
    pairs = sum(0 if t == (0,0) else 1 if t == (0,1) else 2
                for t in combinations(types, 2))
    triples = -2*sum(1+comb(t.count(0),2) for t in combinations(types,3))
    assert singles+pairs+triples+2*a == 2*a-8*comb(j,2)-j*(5-j)-(5-j)
    checks += 1
assert checks == 71
```
