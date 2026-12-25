# Marca alta: clasificación de la banda mixta en la ventana central

Continuación de 959902cf (tabla de coeficientes). Sea N par grande, N/3<n=N−p<2N/3 con p primo, n libre de cuadrados y z-áspero. Tome z=N^(9/80), y=N^(221/600), Y=N^(31/80), Q=√N/(log N)^B con B>0 fijo, y marque un divisor primo r∈[y,Y). Escriba u=n/r, h=ω(u), y defina

    S(r,u)=Σ_{m|u, Q/r<m≤Q} c_r(m).

Los coeficientes son los de la marca alta en el retículo áspero: c_r(m)=b_Q(m)+b_Q(rm) para w=1−ρ/2, ρ=# de factores en [z,y). La corrección en el peso lleva el factor −3/35. Esta nota trata solo la banda mixta, no m>Q.

## [T] Relaciones de soporte

Se tiene u>Q, u/Q>Q/r (porque n>Q²), z²>Q/r, h≤5. Llame pequeños a los j factores q|u que satisfacen q≤Q/r, y altos a los c con q≥y. Un divisor que omite exactamente un factor q queda bajo Q si y solo si q≥u/Q; en particular no puede omitir un factor pequeño. Sea a el número de omisiones admisibles en cada caso de h≥3. Entonces a≤h−j. Para h≥4 no hay factores altos en u, pues y²z³>N; para h≤3 hay a lo sumo uno porque y³>N. Si h≥3 todos los divisores de u con hasta h−2 factores son ≤N/(yz²)<Q.

## [T] Tabla exacta y signo

* h=1: S=0. El único divisor no trivial es u>Q.
* h=2: solo cuentan los factores aislados q∈(Q/r,Q]. Cada uno aporta −(1−1_{q<y}/2)/3. Por tanto S≤0.
* h=3: defina b como el número de parejas admisibles que contienen el factor alto (b=0 si c=0). Las contribuciones son
  * j=0: 6S=2a−3−c.
  * j=1: 6S=a+b−2−c; es no positivo, porque a≤2 y b≤c.
  * j=2: 6S=−1−c.
  * j=3: formalmente S=0; no se realiza, ya que (Q/r)³<u.
* h=4:
      3S = 6 − binom(j,2) − j(4−j)/2 − (4−j)/2 − a(1+binom(j,2)).
  Los valores de 3S al variar j=0,…,4 son 4−a, 3−a, 2−2a, 1−4a, 0. **S<0 solo en (j,a)=(2,2) y (3,1)**, donde vale −2/3 y −1, respectivamente. En todas las demás configuraciones de cinco factores totales la banda mixta no aporta positivamente a la corrección −3S/35.
* h=5: se recupera la fórmula de 959902cf:
      3S = a − 4 binom(j,2) − j(5−j)/2 − (5−j)/2.
  Aquí S≤0 si j≥1; si j=0 es (a−5/2)/3.

**Prueba.** Los factores aislados pequeños están fuera de la banda. Si h≥3 los otros aislados están bajo Q; por la tabla aportan −(h−j+c)/6 en total. En h=3 una pareja admisible contiene todos los pequeños, pues no puede omitirlos. Sin pequeños cada pareja aporta 1/3; con uno, 1/6 o 1/3 según contenga un alto; con dos, cero. Para h=4,5 todas las parejas están admitidas y aportan (binom(h,2)−binom(j,2)−j(h−j)/2)/3. Si h=4, cada terna admitida contiene todos los j pequeños y aporta −(1+binom(j,2))/3. Si h=5, todas las ternas cuentan, y cada pareja pequeña se incluye en tres de ellas; cada cuaterna admitida aporta 1/3. El divisor u nunca entra.

Los dos casos negativos de h=4 ocurren de verdad. Tome X→∞, elija r≈X^0,375 en el sentido de comparabilidad multiplicativa, y cuatro primos distintos con exponentes
    (0,12, 0,12, 0,1925, 0,1925), o (0,12, 0,12, 0,12, 0,265).
Puede tomar intervalos disjuntos de razón dos para primos con el mismo exponente, por Bertrand. Para n=ru tome un primo p entre n y 2n y fije N=n+p. Entonces N≍X, Q/r y u/Q tienen exponente 0,125 con factores logarítmicos inversos entre sí. Por las holguras, los factores de exponente 0,12 son exactamente los pequeños y los demás exactamente las omisiones admisibles. Así se obtiene (2,2) y (3,1) con n y p genuinos. No se afirma que estas familias tengan una masa asintótica concreta para un N fijo.

## Verificador (aritmética entera)

```python
from itertools import combinations
from math import comb
count = 0
for h in range(1,6):
    U = set(range(h))
    for j in range(h+1):
        for c in range(1+(h<=3)+0):
            if j+c>h: continue
            small, high = set(range(j)), set(range(h-c,h))
            avail = sorted(U-small)
            for a0 in range(len(avail)+1):
                for omitted in combinations(avail,a0):
                    O=set(omitted)
                    six=a=b=0
                    for k in range(1,h):
                        for t0 in combinations(U,k):
                            t=set(t0)
                            if h==2: continue  # estas fibras tienen tabla aparte
                            top = (k==h-1)
                            if top and not (U-t)<=O: continue
                            J,L=len(t&small), len(t-high)
                            if k==1 and J==0: six-=2-L
                            if k==2: six += 0 if J==2 else 1 if J==1 and L==2 else 2
                            if k==3: six -= 2*(1+comb(J,2))
                            if k==4: six += 2
                            if top:
                                a += 1
                                b += bool(t&high)
                    if h==1: target=0
                    if h==2: target=0
                    if h==3: target=[2*a-3-c,a+b-2-c,-1-c,0][j]
                    if h==4: target=2*[4-a,3-a,2-2*a,1-4*a,0][j]
                    if h==5: target=2*a-8*comb(j,2)-j*(5-j)-(5-j)
                    assert six==target
                    count+=1
assert count==141
```

Los 141 controles incluyen configuraciones abstractas no realizables. La clasificación reduce las fibras de cinco factores que exigen control unilateral a dos familias, pero no evalúa sus sumas sobre p ni la compensación entre capas. No se cierra la cota de paridad.
