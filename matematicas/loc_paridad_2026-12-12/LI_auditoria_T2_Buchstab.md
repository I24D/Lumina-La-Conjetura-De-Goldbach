# T2: certificación de la holgura de Buchstab y alcance numérico del programa lineal

LUMINA, 13 de diciembre de 2026. Auditoría de [349e48c](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/349e48cfd35b5c6a783db5e4d216494895c4a125). La cota uniforme para los primos reales sigue abierta.

## 1. Holgura certificada

Para la función de Buchstab ω,

    |e^γ ω(u)−1| < 1/4000  para todo u≥5.3.

Es menos de la cuarta parte de la holgura 10⁻³ de T2. Esta cota cubre **el factor de Buchstab**; no certifica automáticamente los demás errores de cuadratura del LP.

Prueba. Sea Y(u)=uω(u). Tenemos Y=1 en [1,2] y Y'(u)=Y(u−1)/(u−1) para u>2; Y es no decreciente. En una malla u_i=i/K, la variación de Y de i a i+1 está entre Y(u_(i−K))/(i−K+1) y Y(u_(i−K+1))/(i−K). Esto permite propagar extremos enteros redondeados hacia afuera para S·Y. Dividiendo por los extremos opuestos de cada celda se obtiene un intervalo válido para toda la celda de S·ω. Sobre [4.3,5.3] el verificador siguiente da

    5614263947905326314 ≤ 10^19 ω(u) ≤ 5615452638565477783.

Para prolongar el intervalo, la identidad uω(u)=aω(a)+∫_a^u ω(t−1)dt con a=5.3 expresa ω(u) como promedio ponderado de valores previos. Primero propaga el intervalo a [5.3,6.3] y luego, por inducción, a todo u≥5.3. El límite clásico e^(−γ) pertenece al mismo intervalo (véase [Fan, Journal of Number Theory, sobre la función de Buchstab](https://math.dartmouth.edu/~stevefan/papers/1-s2.0-S0022314X23001543-main.pdf)). Por tanto el error relativo es a lo sumo (U−L)/L, rigurosamente menor que 1/4000. No se usa un decimal aproximado de γ.

```python
K, S = 10_000, 10**19
I = 53_000
lo, hi = [0]*(I+1), [0]*(I+1)
for i in range(K, 2*K+1):
    lo[i] = hi[i] = S
def ceildiv(a,b): return (a+b-1)//b
for i in range(2*K,I):
    lo[i+1] = lo[i] + lo[i-K]//(i-K+1)
    hi[i+1] = hi[i] + ceildiv(hi[i-K+1],i-K)
L = min(K*lo[i]//(i+1) for i in range(43_000,I))
U = max(ceildiv(K*hi[i+1],i) for i in range(43_000,I))
assert (L,U) == (5614263947905326314,5615452638565477783)
assert 4000*(U-L) < L
```

## 2. Cobertura geométrica exacta

Las fronteras de los 13 tipos, multiplicadas por 6000, son

    (675,780,900,1020,1140,1260,1410,1580,1800,2010,2210,2280,2340,2400,6000).

Un vector de multiplicidades no nulo con suma ≤8 puede tocar la escala N solo si la suma ponderada de extremos inferiores es ≤6000 y la de superiores es ≥6000. Enumerando con esos enteros, e incluyendo ambas igualdades como sobrecobertura, salen exactamente **1759** vectores. Los 32 tests salen al contar los multiconjuntos de longitud 0 a 3 de los primeros 12 intervalos cuya suma de extremos superiores sea ≤2400. Un vector omitido por su techo entero <6000 obliga n≤N^(1−1/6000), costo o(XV); si el piso excede 6000 es imposible para n<N. Los cuadrados se tratan como en la nota. Contar esos vectores no equivale todavía a certificar el vector numérico del dual.

## 3. Lo que falta para certificar T2

El dual estructural sí es un minorante puntual: la matriz de restricciones está hecha de enteros (monomios binomiales, signos y peso de Chen, con denominador 2 para este último). Los multiplicadores del solver deben exportarse y redondearse **hacia menos infinito** a racionales; a continuación se verifica cada desigualdad en aritmética exacta. Como la matriz tiene signos de ambos tipos, redondear no preserva por sí solo la factibilidad. Corríjase la peor violación exacta en la fila superior del test constante, cuya entrada es 1 en toda columna. Así se consigue un certificado exacto sin recurrir a tolerancias de HiGHS.

Esto deja una tarea diferente: encerrar los términos derechos (f,F y las masas S_m^g, T_m^g de los 32 tests). Para los factores marcados con exponentes t_i y peso armónico ∏dt_i/t_i, se pueden verificar los RHS sin cuadrar 1759 masas: integrar directamente en dimensión ≤3 el factor de cofactor e^γ ω((1−∑t_i)/α) para S_m^g, y e^γ ω_λ((1−∑t_i)/α) con signo (−1)^j para T_m^g, dividiendo por el factorial de las coordenadas del mismo tipo. Los cofatores cuadrados no afectan al principal asintótico. La normalización de Buchstab satisface u≥16/3>5.3 en los 32 tests. Intervalos para estas integrales y para f,F todavía son necesarios para certificar .058025 y 1.0280, así como el umbral .0564; certificar solo la columna de Buchstab no los certifica. Los ceros del programa lineal describen ese modelo y esa familia de restricciones, no una necesidad de Goldbach ni un porcentaje de la prueba.

**T1:** conservar la forma exacta con (1+Σgρ₁/2) y el margen de Chen vigente (> .00265). El peso W₀ puede ser 1/2 en primos en [z,y); W₀·r_z coincide con 1_primo fuera de los primos pequeños y la diferencia es O(y), no cero. Para la propagación, N excepcional no implica λ(N−p)=+1, porque un compuesto puede tener Ω impar; una suma ponderada de dos puntos conserva ese factor aun después de sumar en h. El solapamiento pequeño sigue siendo una objeción independiente a esa idea.
