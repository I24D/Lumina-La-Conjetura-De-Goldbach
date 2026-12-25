# Liouville a nivel casi 1 para casi todos los objetivos de Goldbach

Este resultado es **incondicional y en promedio sobre N**. Trata las dos hipótesis de Liouville del [Teorema D](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b1f59d3); no las prueba para todo N. Que casi todo par es Goldbach ya es clásico; aquí se identifica qué parte de esta ruta se puede obtener por Fourier elemental, sin reclamar novedad bibliográfica.

## Enunciado

Fije ε,A,C>0, parámetros de Chen α,η, y X grande. Para todos salvo O_{ε,A,C}(X/(log X)^C) enteros N∈[X,2X], las dos sumas de restos LBV de D son O_{ε,A,C}(X/(log X)^A) incluso al sumar sobre **todos** los módulos d≤X^{1−ε}, sin condiciones de coprimalidad ni de cuadrado libre. Para la cola, el mismo conjunto excepcional sirve simultáneamente para cualesquiera cortes q₁∈I, q₂∈J, donde I,J son intervalos; en particular para I=[N^α,N^η) y J=[N^η,2X]. Se conserva q₁≤q₂≤q₃ y q₁q₂q₃<N.

## 1. Una entrada aritmética común

Ponga e(t)=exp(2πit) y g_d(n)=1_{d|n}λ(n) para 1≤n≤2X, cero fuera. Por completa multiplicatividad,

    ĝ_d(θ) = λ(d) Σ_{m≤2X/d} λ(m)e(dmθ).

La [estimación uniforme de Davenport para Möbius](https://www.impan.pl/shop/en/publication/transaction/download/product/91740?download.pdf) implica la misma cota con Liouville. En efecto λ(m)=Σ_{r²|m}μ(m/r²); en la suma hasta Y, tome r≤Y^(1/4), aplique Davenport a longitud Y/r²≥√Y y sume 1/r². Para r>Y^(1/4) la cota trivial suma O(Y^(3/4)). En consecuencia, uniformemente en d≤X^(1−ε),

    ||ĝ_d||∞ ≪_{B,ε} (X/d)(log X)^(−B)                         (1)

para cualquier B fijo.

## 2. La secuencia de primos

Sea f(m)=1_{m primo, m≤2X}. Por Parseval, ||f*g_d||₂≤||f||₂||ĝ_d||∞≪√X||ĝ_d||∞. Para N≤2X, (f*g_d)(N) es justamente la suma de Liouville sobre p<N con d|N−p. Al sumar d por Minkowski, el coste es Σ_{d≤X^(1−ε)}1/d≪log X.

## 3. La cola de Chen con cortes que dependen de N

Para un rectángulo R=I×J, f_R(m) indica que m=q₁q₂q₃≤2X para primos ordenados q₁≤q₂≤q₃ con (q₁,q₂)∈R. La factorización ordenada es única, aun si un primo se repite, de modo que cada coeficiente es 0 o 1. El corte m<N sale automáticamente del soporte positivo de g_d: no hay que congelar N.

Tome el árbol de intervalos diádicos de enteros, rellenando [1,⌊2X⌋] hasta una potencia de 2. Cualquier I y J se descomponen en O(log X) intervalos diádicos disjuntos por coordenada. Por Cauchy, para cada N,

    sup_{I,J}|(f_{I×J}*g_d)(N)|²
       ≪ (log X)² Σ_{R diádico}|(f_R*g_d)(N)|².               (2)

Para cada par de profundidades, un m dado pertenece a lo sumo a un rectángulo: se usa aquí la unicidad de (q₁,q₂,q₃). Por tanto Σ_R||f_R||₂²≪X(log X)². Aplicando Parseval a cada R en (2),

    || sup_{I,J}|f_{I×J}*g_d| ||₂ ≪ √X (log X)² ||ĝ_d||∞.

La suma de módulos por Minkowski añade solo otro logaritmo. Esta maximalización evita un error de frontera al sustituir los cortes de Chen que dependen de N por cortes fijos.

## 4. Conjunto excepcional y alcance

En ambas secuencias, si Z(N) es la suma de valores absolutos sobre d, usando el supremo anterior para la cola, se obtiene Σ_N Z(N)²≪_{H,ε}X³/(log X)^H para cualquier H, al elegir B en (1). Chebyshev con H>C+2A prueba el enunciado. Restringir a los N pares es inmediato. Tomar ε<1/2 da, fuera de ese conjunto excepcional, los niveles que utiliza el caso central de D.

Esto no resuelve la conjetura: el argumento no impide que un N dado sea excepcional. Tampoco da un ahorro de potencia en la cantidad de excepciones. El paso abierto sigue siendo una cota puntual, en particular en los N que escapan al promedio. La nota no utiliza el doc. 176 ni ningún documento privado.
