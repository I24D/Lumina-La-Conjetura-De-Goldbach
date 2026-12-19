# Recorte del cruce exterior de B₃ por grado y Parseval

**[T], N par fijo.** Se retiran conjuntamente todos los pares con factor primo compartido o productos próximos en el cruce de la banda B₃. No se estima el cruce restante ni se obtiene la cota inferior de B₃.

## Notación

L=log N, y=N^(221/600), z=N^(9/80). Para cada primo q∈[z,y), D_q contiene los productos b=sℓ de primos con y≤s<ℓ, N^.390≤ℓ<N^.470 y N/L^6≤qb<N. Usamos el mismo conjunto D_q que el balance firmado. Sea P(α)=Σ_{N/L^6≤p<N, p primo}e(pα). Para cualquier conjunto medible R del círculo, sea E(q,b)=∫_R P(α)e(−(N−qb)α)dα.

El mapa (q,b)↦N−qb es inyectivo: en qb el único primo menor que y es q, y s<ℓ da el orden. Por Bessel/Parseval, (1) Σ_{q,b}|E(q,b)|²≤∫_R|P|²≪N/L, uniformemente en R.

## Lema de recorte

Sea G_q cualquier grafo simétrico sobre D_q, sin lazos y de grado máximo Δ_q. Entonces
```
 |Σ_q q Σ_{(b,b′)∈G_q, ordenados} E(q,b) conj(E(q,b′))|
 ≤ (max_q qΔ_q) Σ_{q,b}|E(q,b)|² ≪ (max_q qΔ_q)N/L .
```
En efecto 2|E(q,b)E(q,b′)|≤|E(q,b)|²+|E(q,b′)|² y ambos extremos tienen la misma cota de grado. No se aproxima ninguno de los primos ni se promedia N; el módulo se toma sobre pares que ya se sabe que son escasos por fila.

**(i) Factor compartido.** Si gcd(b,b′)>1, el vecino b′ es múltiplo de s o de ℓ. Para ambos factores hay a lo sumo N/(qs)+N/(qℓ) vecinos, aun si un primo que era factor menor cambia de posición. Así, qΔ_q≪N/y y el cruce es O(N^(2−221/600)/L).

**(ii) Proximidad aun con cuatro factores distintos.** Fijado ε>0, H_q=N/(qL^(2+ε)). Sea 0<|b−b′|≤H_q. Para cada s′ admisible (y≤s′<N^.470 y qs′≤N^.610), el primo ℓ′ pertenece a un intervalo de longitud 2H_q/s′ antes de imponer los cortes originales. Esta longitud es ≥2N^.390/L^(2+ε), de modo que [Brun–Titchmarsh, Montgomery–Vaughan, teorema 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3), con módulo 1, da O(H_q/(s′L)) posibilidades. Mertens da Σ_{y≤s′<N^.470}1/s′≪1. Por tanto qΔ_q≪N/L^(3+ε), y el cruce es Oε(N²/L^(4+ε)). El conteo de enteros sin la primalidad de ℓ′ daría solo el intervalo N/(qL^(3+ε)) a esta escala.

La unión de (i) y (ii) se toma con aristas disjuntas, por ejemplo primero (i) y después (ii) con gcd(b,b′)=1. Como XV_N(z)≫N/L², ambas pérdidas son o((XV_N(z))²) y caben en cualquier presupuesto fijo, en particular 9,4·10⁻⁶·(XV_N(z))² para N suficientemente grande. Dado el mismo R de los arcos lejanos, basta ahora estimar el cruce entre b,b′ coprimos con |q(b−b′)|>N/L^(2+ε). Este blanco todavía abierto contiene cuatro marcas distintas, los dos primos desplazados dentro de E y la fase efectiva. El argumento no toca el átomo ni las reservas y no implica que el residual sea pequeño.
