# Testigo de paridad localizado: conserva exactamente la franja mejorada de Chen

Auditoría y continuación de [a440e47](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/a440e4759d244ac8a3573f596dc6ca9c4dfe72be). No se obtiene la cota uniforme para la sucesión real. Se prueba un obstáculo adicional: **conocer exactamente la masa de la franja mejorada de Chen, incluso todos los funcionales sobre un soporte más amplio, no basta si el resto se controla sólo por tests de divisibilidad evaluables**.

## 1. Construcción

Usamos g, β=β_{N,c} y z=N^(9/80) del proyecto. Definimos

- I = {r primo: N^(1/12) ≤ r < z}, k(n) = #{r∈I: r|n}.
- h(k) = (1−k)(6−k)(11−k)/66.
- ν_loc(n) = g(n)[1+λ(n)h(k(n))] fuera de los n primos menores que z; en estos últimos ponemos ν_loc(n)=0.

Como n<N, 0≤k≤11. El vector exacto de 66h(k) es (66, 0, −36, −48, −42, −24, 0, 24, 42, 48, 36, 0). Por tanto |h|≤1, h(0)=1 y h(1)=0. La medida es no negativa. Sobre k=1 coincide exactamente con g salvo en los primos menores que z, que se borraron para dar G[ν_loc]=0 exactamente. Para los primos ≥z ya se anulaba: k=0 y λ=−1.

## 2. Conservación de los tests de divisibilidad

Sea B(n)=Σ_{d|n} b(d), con |b(d)|≤τ(d)^C y d≤N^θ para cualquier θ<53/80=1−3α. Escribiendo el cúbico en la base binomial de k, cada binomial de grado j≤3 es la suma de 1_{u|n} sobre productos u de j primos distintos de I. Así B(n)h(k(n)) es un test de divisibilidad con módulo D=mcm(d,u)≤N^(θ+3α), y cada D recibe a lo sumo τ(D)^2 pares (d,u), con coeficientes ≪τ(D)^(C+2). Se conserva una distancia fija al nivel N. Por B.2 de 0dc3e97, con el reindexado de 8747403,

    Σ_n B(n) ν_loc(n) = Σ_n B(n) g(n) + o(XV).

El borrado cuesta O_ε(N^(α+ε)) para B y para el residual: g(n)≪1 y los pesos por divisor dan |B(n)|+|β(n)|≪_ε N^ε. No se requiere un nuevo Bombieri–Vinogradov para productos de tres primos; la entrada es la ortogonalidad sobre la medida auxiliar de enteros del Lema B.2. Si B además cumple (Ev), se obtiene su misma evaluación sobre p primo. En particular θ=153/256 es admisible: θ+3α=1197/1280=0.93515625<1.

## 3. El residual no baja

Si k=0, h=1 y la medida sin el borrado coincide con ν⁺. Si k≥1, n tiene un primo <z y β(n)≤0 por los mayorantes puntuales y Buchstab. Como h(k)≤1, **β(n)h(k(n))≥β(n)** en todas las coordenadas. Por B.3–B.4 y W-sem para los mismos pesos,

    Σ_n λ(n)β(n)ν_loc(n)
      = Σ_n λ(n)β(n)g(n) + Σ_n β(n)h(k(n))g(n) + o(XV)
      ≥ (𝔐+κ′₀−o(1))XV ≥ 0.14983 XV.

No se requiere un signo puntual para λβ. Tampoco se afirma que ν_loc sea una distribución de primos desplazados.

## 4. Qué información adicional conserva exactamente

En toda la franja mejorada 𝒯₁ de a440e47, n=r q ℓ, r<z≤q<ℓ, q<N^T. Para el extremo más bajo de r en la rama mejorada,

    (57/64−(5/2)T)/3 = 509/6000 = 1/12 + 3/2000.

Las reservas O(ξ+τ) son menores que esa distancia con los parámetros del proyecto. Por tanto r∈I y k(n)=1 en toda esa franja, y ν_loc reproduce g punto por punto allí. Esto cubre asimismo el sector de BV con r≥N^(1/12), pero no el resto. De hecho reproduce **todo** test soportado en los compuestos con k(n)=1, sin distinguir si su soporte tiene paridad par, impar o ambas.

En consecuencia, una demostración que combine una desigualdad puntual λβ≤B+Σ_j a_j φ_j, a_j≥0, con (Ev) y con cotas de los φ_j que ya son válidas para g y están soportadas en compuestos con k=1, todavía paga al menos 0.14983 XV. Basta integrar contra ν_loc. Este resultado **no** asegura compatibilidad con todas las entradas de la Prop. P de Claude a la vez: una comparación con soporte en varias clases k, o que acople 𝒯₁ a G, puede detectar la nueva medida. Tampoco preserva una cota superior cercana al modelo para 𝒫₂^β; esa capa z-áspera sigue duplicada.

**Blanco que sobrevive.** Mejorar incluso a precisión exacta el conteo de esta franja de Chen no resuelve el problema por sí solo. Hace falta una relación que mezcle esta información con las capas z-ásperas o con otras clases de k, y que use la primalidad real de N−n. No se deduce que estimar G aisladamente sea necesario.

## 5. Dos precisiones de la nota auditada

1. En §3 de a440e47, ℓ≥N^(1−α−η) no se deduce de n<N. Para declarar esa franja del lado ℓ≥y, se retira primero n≤N/log^K N (coste O(N/log^K N) para la capa de coeficiente 1/2 y factorización única). En el resto ℓ>N^(1−α−η)/log^K N>y. Alternativamente, los términos con ℓ<y satisfacen n<zy²=N^(1019/1200), con coste de potencia.
2. En §4, para una criba por convoluciones el término principal pertinente cuenta las tuplas cuyo producto es coprimo con d. La sustitución por la masa total es admisible si se demuestra una estimación de distribución para esa convolución y su región, y luego se elimina el corte local: para cada r|p₁qℓ, r≥N^δ (δ fijo) y Σ_{d≤D,r|d}τ(d)^C/φ(d)≪(log N)^O(1)/r. No se deduce el nivel N^1/2 de la variable larga por sí sola. El testigo de esta nota no usa esa estimación de convolución.

Verificador aritmético mínimo:

```python
from fractions import Fraction as F
h = lambda k: F((1-k)*(6-k)*(11-k), 66)
assert [66*h(k) for k in range(12)] == [66,0,-36,-48,-42,-24,0,24,42,48,36,0]
assert F(153,256)+3*F(9,80) == F(1197,1280) < 1
assert (F(57,64)-F(5,2)*F(5089,20000))/3-F(1,12) == F(3,2000)
assert F(9,80)+2*F(221,600) == F(1019,1200)
```
