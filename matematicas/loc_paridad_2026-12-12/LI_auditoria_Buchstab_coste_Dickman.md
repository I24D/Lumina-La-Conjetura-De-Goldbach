# Auditoría de e458657: retirar fibras de Buchstab sin una identidad por cajas

Fecha: 2026-12-13. Alcance: Prop. V, no una prueba de E.2 ni de Goldbach. Basado en [e458657](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/e4586575763d3f1639a0b2a07fc7e8c839fbf4c7), §2 y §5. No se fusiona.

## 1. La Prop. V no necesita el Lema 2

Sea A={n=N−p : p<N primo}; sea r_b(m)=1 si m es coprimo con el producto de los primos de criba <b, y 0 si no. Denote por U_b(m) y L_b(m) mayorante y minorante puntuales válidos. Para la semilla b₀=N^a₀ y la fibra N^a₀≤b<z con b primo y b|n, las holguras respectivas son r_b₀(n)−L_b₀(n) y U_b(n/b)−r_b(n/b). Ambas son no negativas. La identidad de Buchstab en el peso inferior combinado expresa T⁻ exactamente como su suma. La contribución de la semilla y las fibras b≤N^t₁ a la suma firmada tiene valor absoluto ≤ la suma de aquellas holguras, por |λ(n)|=1. No se descompone λ(n) en un prefijo y un cofactor: no hacen falta el signo, la existencia ni el índice de una cadena.

Para la masa de las holguras usar r_b₀−L_b₀≤U_b₀−L_b₀ y U_b−r_b≤U_b−L_b en cada fibra. Con las cotas de distribución aplicables a **ambos** pesos, la cota del término principal es exactamente la expresión c⁻ de §5. A nivel 1/2 se usa BV con reserva logarítmica; en el nivel variable se requieren los restos uniformes de E.4(i) para los dos signos, y reserva en la caja y en la aproximación a F,f. Si se fijan los parámetros de caja, su error fijo debe presupuestarse antes del límite N→∞: en particular, para una cota estricta por encima de c⁻ se elige primero una reserva y luego parámetros suficientemente finos. Primos de la fibra que dividen N no tienen término principal g(b); para A los únicos n con b|n en esos casos vienen de p=b, despreciables en las escalas indicadas.

## 2. Qué índice se elimina

La condición de §5 es sobre b, el primo de la **fibra exterior** de Buchstab, no sobre el último primo p_j de la transición interna de una fibra. Una fibra que se conserva puede seguir teniendo p_j≤N^t₁. El 80% describe la longitud en exponentes de [a₀,α] que se elimina, no el 80% de las cadenas, del peso ni de la barrera.

Para extender el Lema 2 literal no basta el soporte bien factorizable. En [Lichtman (2021), §§5–5.1, (5.10)–(5.17)](https://arxiv.org/html/2109.02851v2#S5), el reemplazo de soportes por cajas y el cierre del producto de primos pequeños por lema fundamental son pasos adicionales al árbol exacto de Rosser. El Lema 2 para el peso final sigue pendiente: habría que descomponer o presupuestar esos términos y justificar específicamente el índice terminal y D'/(p₁⋯p_j)≤p_j² para los términos a los que se atribuya esa desigualdad. Nada de ello entra en la reparación de la Prop. V. La notación «independiente de H-caja» a nivel 1/2 se refiere a los pesos y su coste de ese nivel, no a un reemplazo gratuito del peso global de E.2 por otro.

## 3. Evaluación exacta del coste teórico por Dickman

Escriba Δ(s)=F(s)−f(s). Las condiciones de la criba lineal dan sΔ(s)=2e^γ para 1≤s≤2 y (sΔ(s))'=−Δ(s−1) para s>2. Por unicidad por intervalos y la ecuación de Dickman uρ'(u)=−ρ(u−1), se obtiene **sΔ(s)=2e^γρ(s−1)**. En la banda a₀≤t≤α=9/80, s(t)=θ(t)/t−1=1/(2t)−κ, con κ=1 para BV y κ=1/2 para el modelo de Lichtman, cuya primera rama cubre la banda. Aquí ds/dt=−1/(2t²), y una primitiva de Δ(s) es −2e^γρ(s) para s>1. Por tanto, con S=1/(2a₀)=250:

    c⁻(t₁)=4α e^γ [ρ(S−1)+ρ(1/(2t₁)−κ)−ρ(S−κ)].

En BV los términos de la semilla se cancelan **exactamente**: c⁻=4αe^γρ(1/(2t₁)−1). En el modelo de Lichtman la corrección de la semilla está entre 0 y 4αe^γ/249!: se usa ρ decreciente y uρ(u)=∫_{u−1}^u ρ(v)dv, que implica ρ(u)≤1/⌊u⌋! iterando. Esto evita extrapolar la cuadratura de F y f para s>60 y restar dos aproximaciones casi idénticas.

Con t₁=0,09 se obtienen las cotas estrictas c⁻<0,000251 en el modelo de Lichtman y c⁻<0,000955 en BV. En t₁=α el coste en el modelo de Lichtman es >0,00450; no cabe en el margen del proyecto. Para el peso con nivel variable, usando el margen conservador 0,00265 del proyecto en vez de 0,002821, queda **0,002399** antes de reservar error y δ tras retirar las fibras de la banda. Esta cifra es una meta suficiente para la suma residual, no una cota de dicha suma.

### Reproducción con enteros (Python 3)

La función ρ(u−1)/u es positiva y decreciente para u≥1. Entre dos puntos de la rejilla se encierra la integral de −ρ' mediante rectángulos evaluados en los extremos; el valor retardado está exactamente a m índices. Cada paso redondea hacia fuera. Se encierra e^γ entre 1,781 y 1,782, por ejemplo con H_n−log n−1/n≤γ≤H_n−log n para n=10000.

```python
from fractions import Fraction as Q
m, B = 100_000, 10**25
lo, hi = [B]*(m+1), [B]*(m+1)
for j in range(m+1, 510_001):
    A = hi[j-1-m]
    lo.append(max(0, lo[-1] - (A+j-2)//(j-1)))
    hi.append(hi[-1] - lo[j-m]//j)

def rho_box(u):
    x = m*u
    a, b = x.numerator, x.denominator
    return Q(lo[(a+b-1)//b], B), Q(hi[a//b], B)

Klo, Khi = Q(9,20)*Q(1781,1000), Q(9,20)*Q(1782,1000)
assert Khi*rho_box(Q(91,18))[1]+Q(1,10**100) < Q(251,10**6)
assert Khi*rho_box(Q(41,9))[1] < Q(955,10**6)
assert Klo*rho_box(Q(71,18))[0] > Q(450,10**5)
print("PASS: dos cotas superiores y una inferior")
```

## 4. Consecuencia para el frente de paridad

Al grupo formado por la semilla y las fibras exteriores pequeñas se le puede aplicar un presupuesto riguroso, sin afirmar una ruptura de paridad. La suma que queda debe conservar conjuntamente la masa áspera Λ₀, las fibras exteriores b>N^0,09 y las holguras de Chen. Descartar las dos partes por separado o tomar la cota de Λ₀ como necesaria para E.2 no está justificado.
