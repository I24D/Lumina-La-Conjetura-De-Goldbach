# Auditoría de 16f4f7b: coste certificado de la banda y diagnóstico de d=1

13 de diciembre de 2026. Revisión de [16f4f7b](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/16f4f7b941d4e2e9d2d2e4542fc6aa8b282001b9). No demuestra E.2 ni Goldbach.

## 1. Qué permite concluir la caja d=1

En la forma R=Σ_d C_N(d)S_N(d), el coeficiente de d=1 es 1. Ni el coeficiente positivo ni los soportes separados de las dos familias exteriores fijan el signo de S_N(d). La magnitud de S_N(1) es un obstáculo para la estrategia que pone valor absoluto en cada caja, no una condición necesaria para la cota unilateral del total. De hecho, para todo 2≤w≤c hay la identidad exacta

    Σ_{d|P(w), d<N} S_N(d) = Σ_{p<N} λ(N−p) r_w(N−p),

por λ(d)μ(d)=1 para divisores cuadrados libres. Esto puede agrupar d=1 con otras cajas antes de estimar. Por ejemplo w=3 cancela a nivel de cada n todos los n pares dentro de S_N(1)+S_N(2), sin ninguna cota de S_N(1). Para N par eso solo elimina la contribución p=2; no es un ahorro asintótico ni prueba una compensación suficiente. La equivalencia útil, una vez justificado el principal, es con el **residual firmado en arcos menores**, no con una estimación aislada de S_N(1). El criterio es unilateral: una cota absoluta de I_m es suficiente, no necesaria. La Prop. 1 exacta no requiere positividad de los pesos transformados; su propiedad de signo para las cajas depende de la construcción concreta.

## 2. Coste de la banda 0,09<t≤0,095 con aritmética de intervalos

Con la identidad de [273bb89](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/273bb89e592eaf563c490944b9f99a8160639467), el coste adicional es exactamente

    4αe^γ [ρ(a)−ρ(b)] = 4αe^γ ∫_a^b ρ(u−1)/u du,
    a=1/(2·0,095)−κ, b=1/(2·0,09)−κ.

La semilla se cancela para ambos niveles al restar. En el término principal la banda cuesta menos que **0,000301 X V_N(z)** en el modelo de Lichtman, y menos que **0,001083 X V_N(z)** para los pesos a nivel BV. La validez asintótica sigue dependiendo de los restos correspondientes para los dos signos, como en 273bb89; el cálculo no elimina esa condición. En el modelo de Lichtman, restar a la meta previa 0,00238 el coste adicional certificado deja la nueva meta suficiente **0,002079**. La reserva anterior de 0,000019 se conserva. No se sustrae el coste BV de un margen calculado para otros pesos como si se tratara de la misma demostración.

```python
from fractions import Fraction as Q
from math import ceil, floor
m,B=200_000,10**22
lo,hi=[B]*(m+1),[B]*(m+1)
for j in range(m+1,ceil(m*Q(91,18))+1):
    lo.append(max(0,lo[-1]-(hi[j-1-m]+j-2)//(j-1)))
    hi.append(hi[-1]-lo[j-m]//j)
for k,limit in [(Q(1,2),Q(301,10**6)), (Q(1),Q(1083,10**6))]:
    a, b=Q(100,19)-k,Q(50,9)-k
    upper=sum((hi[j-1-m]+j-2)//(j-1)
              for j in range(floor(m*a)+1,ceil(m*b)+1))
    assert Q(9,20)*Q(1782,1000)*Q(upper,B)<limit
print("PASS")
```

## 3. El coeficiente propuesto del principal es pequeño, con una salvedad en la prueba del principal

La ecuación diferencial de §4 da exactamente uω_λ(u)=−ρ(u−1). En particular éste es un coeficiente negativo, no solo un signo observado. Sea M(t)=∫₀^∞ e^{tu}ρ(u)du. La cota factorial garantiza convergencia y permite integrar por partes en uρ'(u)=−ρ(u−1) (extendiendo ρ por 0 para u<0). Resulta t M'(t)=(e^t−1)M(t) y M(0)≤e, de modo que M(3)<exp(1+8,26): en la integral ∫₀³ (e^t−1)/t dt=Σ_{j≥1}3^j/(j·j!), sumar hasta j=16 y acotar la cola por una progresión geométrica con razón 3/18 basta. Por la identidad integral de Dickman, vρ(v)≤e^{−3(v−1)}M(3). Con u=100/9, v=91/9, e^γ<1,782 y α/0,09=5/4, la constante propuesta |κ₀| = e^γ (5/4)ρ(v)/u es <3·10⁻¹⁰. Así se certifica la **constante propuesta** sin restar numéricamente cantidades próximas.

No se certifica aquí la Prop. M tal como está escrita. El enunciado de Ω no puede ser uniforme en todo u∈[1,U]: tomando x=w, el conteo firmado es O(1), pero su término principal sería −x/log x. Incluso en 1<u<2, el término de borde π(w^−) aparece exactamente porque los únicos n son 1 y los primos de [w,x]. Para conservar el resto exponencial en progresiones, hay que comparar la suma en cada clase admisible con el **total exacto** dividido por φ(q), no con la aproximación de primer orden. En arcos mayores también debe justificarse la integración y los extremos por separado. Una reparación natural es restringir primero a x≥c·N^ε para el asintótico con c=N^0,09, y obtener la equidistribución respecto del total exacto por Siegel–Walfisz en el mayor primo de cada factorización; eso no requiere atribuir a la aproximación por ω_λ un error exponencial. No usar la Prop. Q como puente hacia «cada N».

Finalmente, el [preprint de Hughes, arXiv:2612.15815](https://arxiv.org/abs/2612.15815) enuncia un resultado para desplazamiento **fijo** y con signo + en el argumento p+ν. No autoriza su paso al desplazamiento móvil y reflejado N−p ni suple el ahorro para E.2. No se presupone su verificación.
