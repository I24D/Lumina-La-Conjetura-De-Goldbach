# Conmutación simétrica para el término positivo de semiprimos

Continuación de [0a845f0](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0a845f0ab97b90087b5dab97e8877932dbd5b6cb). Aquí se mejora el coste bosquejado para la banda casi equilibrada y se justifica el nivel de distribución de la capa semiprima entera por una fuente específica para productos de dos primos. No se obtiene la cota uniforme de Liouville.

## 1. No fijar un factor primo

Para 0<a<1/2 fijo, definimos E_a(N) como el conjunto de enteros n=qℓ<N, con q,ℓ primos distintos y ambos ≥N^a. Es un conjunto, no un multiconjunto. Sea P_a(N)=#{n∈E_a(N): N−n primo}. El peso semiprimo de la nota de Claude satisface la identidad exacta

    𝒫₂^β = [P_α(N)+P_η(N)]/2,

con α=9/80, η=221/600. En efecto: si el factor menor está en [z,y) pesa 1/2, y si está en [y,∞) pesa 1. Por definición no se incluyen cuadrados. La banda P_bal(N;δ) de la nota anterior es exactamente P_(1/2−δ)(N).

La simetría evita imponer una desigualdad triangular q<ℓ a la distribución por separado. Para cada ε>0 fijo y con la frontera n<N, el [Teorema 3.2 de *Bounded gaps between products of distinct primes*](https://link.springer.com/article/10.1007/s40993-017-0089-3#Sec3) se aplica a dos intervalos **idénticos** [N^a,N], con u=1 y con todos los primos. Da, para cada A,

    Σ_{d≤N^(1/2−ε)} max_{(v,d)=1}
      | #{n∈E_a:n≡v(d)} − #{n∈E_a:(n,d)=1}/φ(d) |
      ≪_{a,A,ε} N/(log N)^A.

Esto usa la equidistribución de productos, no Bombieri–Vinogradov sólo en la variable larga. La clase v=N mod d está cubierta cuando (d,N)=1; el resultado no necesita promediar N. El intervalo exterior permitido puede usar [N^a,N] aun cuando n<N fuerce un extremo efectivo menor para ambos factores.

## 2. Descontar la coprimalidad del principal antes de usar la criba

Sea L=log N, X=N/L y D=N^θ, con θ=.5−ε fijo y .48<θ<.5. Cribamos N−n por los primos menores que w=N^(.2) que no dividen N. Si N−n es primo ≥w, sobrevive; los casos con primo menor que w cuestan O(w). En la suma de pesos superiores d≤D, |λ_d^+|≤1. Llamemos M_a=|E_a|. Para cada n∈E_a, sus únicos divisores primos q,ℓ son ≥N^a. Así, por intercambiar las dos sumas sin usar primalidad de N−n,

    Σ_{d≤D} (M_a−#{n∈E_a:(n,d)=1})/φ(d)
      ≤ Σ_{n∈E_a} Σ_{r|n, r primo} Σ_{d≤D,r|d} 1/φ(d)
      ≪ M_a N^(−a) log^{O(1)} N = o(XV_N(z)).

Aquí φ(rs)≥φ(r)φ(s), aun si r|s. La suma original sólo usa (d,N)=1 y los pesos tienen módulo a lo sumo uno, por lo que esta cota cubre su cambio de principal en valor absoluto.

El nivel de criba relativo a w satisface s=5θ∈(2.4,2.5). Con F(s)=2e^γ/s y V_N(w)log w=(1+o(1))V_N(z)log z, la criba lineal superior da

    P_a(N) ≤ (2α e^γ/θ + o(1)) (M_a/X) XV_N(z).

La dimensión uno se controla uniformemente al eliminar primos que dividen N; en el cociente de los productos de Mertens sólo importan divisores primos de N ≥min(w,z), de suma de recíprocos o(1).

Por la PNT y Mertens,

    M_a/X → J(a) = ∫_a^(1/2) dt/[t(1−t)] = log((1−a)/a).

Para verlo directamente, sumar π(N/q)−π(q) sobre N^a≤q<√N. La parte Σπ(q)=O(N/log²N) y la primera da X∑1/[q(1−log q/L)] con error o(X). Tomando primero limsup uniforme en N y luego θ↑.5 por valores fijos,

    P_a(N) ≤ [4αe^γ J(a)+o(1)] XV_N(z).

No se reclama un umbral efectivo ni una elección ε que dependa de N.

## 3. Dos consecuencias con verificación reproducible

- Banda casi equilibrada: J(.5−δ) ≤ δ/(.25−δ²), por lo que para δ=0.0001 el coste ahora es (0.000321+o(1)) XV, frente a (0.000642+o(1)) XV en la prueba que fijaba el menor factor y usaba BV clásico sólo para la variable larga. Para δ=0.0006, el coste es (0.001925+o(1)) XV: una banda polinómica seis veces más ancha con coste aún por debajo de la meta 0.002079. No se debe gastar toda la reserva si otros errores ya están comprometidos.
- Capa completa: 𝒫₂^β ≤ [2αe^γ(J(α)+J(η))+o(1)]XV, aproximadamente (1.043865+o(1))XV. Es alrededor de cuatro veces la masa de Hardy–Littlewood. Por tanto no contradice siquiera el testigo 47fb7bf, cuya masa par es el doble de la masa modelo. Mejorar sólo el factor en la franja de borde no rompe esa barrera.

Verificador de las dos cotas estrictas con racionales (e^γ<1.782):

```python
from fractions import Fraction as F
alpha, exp_gamma_upper = F(9,80), F(891,500)
for delta, cap in [(F(1,10000), F(321,10**6)),
                   (F(6,10000), F(1925,10**6))]:
    assert 4*alpha*exp_gamma_upper*delta/(F(1,4)-delta*delta) < cap
```

## Alcance

Esta prueba evita la duda de aplicar distribución de convoluciones a una región curva en (q,ℓ) además del corte qℓ<N: la condición de que el menor factor supere N^a se codifica por dos intervalos idénticos y el corte de producto ya pertenece al enunciado citado. No transfiere automáticamente ese resultado a la franja curva 𝒯₁ de tres primos de a440e47. La cota local elimina un tramo positivo a un coste explícito; el cierre exige una comparación firmada que no puede deducirse de este mayorante.
