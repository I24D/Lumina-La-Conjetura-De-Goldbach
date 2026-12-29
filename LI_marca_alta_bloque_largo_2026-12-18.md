# La marca alta elimina el residuo; el bloque firmado que reaparece

Continuación de d2cec1b. Sea N par, z=N^(9/80), y=N^(221/600), Y=N^(31/80); ρ cuenta los divisores primos distintos en [z,y), y ℓ los de [y,Y). Escribimos w(n)=1_{P⁻(n)≥z}(1−ρ(n)/2), D(n)=Σ_{d|n,d²<n}μ(d), H(D)=D(D+2)/3 y

    P*(n) = ((5−ρ(n))(7−ρ(n))−3ℓ(n))/35.

**Identidad uniforme.** Si n>1 es libre de cuadrados, w(n)H(D(n))P*(n) anula todo compuesto y vale 1 en primos n≥Y. En efecto, el único residuo del cuadrático anterior tenía cinco factores, ρ=4 y, si H≠0, su primo mayor d satisfacía y≤d<Y. Así ℓ=1 y el nuevo numerador es 3−3=0. No aparecen nuevos residuos: las capas pares y de tres factores tienen H=0, y en siete factores, yz⁶>N implica ρ=7 y ℓ=0. Los demás casos de cinco factores con H≠0 tienen ρ=5 y ℓ=0. El mismo argumento funciona quitando el factor 1−ρ/2. En primos de [y,Y) el valor es 32/35, no 1.

Sumando sobre p<N primo con n=N−p se obtiene G(N)+O(Y+N/z+1), con G el número de representaciones ordenadas. Los primos pequeños y n=1 cuestan O(Y+1); los ásperos no libres de cuadrados caen en la unión d²|n con d≥z, de cardinal O(N/z), y tienen pesos acotados por Ω(n)≤8. Esto no proporciona una cota inferior analítica para G.

## Localización algebraica de la corrección con un corte fijo Q

Sea D_Q=Σ_{d|n,d≤Q}μ(d), y escribamos w(n)H(D_Q(n))=Σ_{s|n}b_Q(s), agrupando por m.c.m. Las sumas de divisores determinan de modo único el coeficiente y todo el soporte es libre de cuadrados. Para m≤Q, todos los divisores de m se admiten en D_Q, de modo que w(m)H(D_Q(m))=1_{m=1}. Por inversión, b_Q(m)=μ(m) para m≤Q. La misma prueba vale sustituyendo w por el indicador áspero.

La contribución de la corrección alta, antes de multiplicar por −3/35, tiene la expansión exacta

    Σ_{y≤r<Y; r primo} Σ_{(m,r)=1; rm<N}
       [b_Q(m)+b_Q(rm)] · #{p<N primo : rm | N−p}.

En efecto, si se marca r, cada m.c.m. resultante rm recoge precisamente los divisores m y rm de soporte cuadrado libre. El coeficiente entre corchetes es cero para rm≤Q por μ(rm)=−μ(m). Para Q/r<m≤Q se reduce a μ(m)+b_Q(rm), no a cero. Para m>Q quedan los dos términos largos. No se desplaza el corte hasta Q/r sin contabilizar esa primera banda; tampoco se puede aplicar Bombieri–Vinogradov a rm por el mero hecho de que m≤Q. Esta identidad es algebraica para el corte fijo; no afirma por sí sola una sustitución uniforme del corte móvil en un intervalo distinto del ya tratado. La expansión con el peso exacto de Chen sí contiene la interacción de la marca alta con ρ de Chen; la versión sin ese factor no.

## Comprobaciones reproducibles

Cada fila da cinco factores distintos en orden, seguido de p. Tome n como su producto y N=n+p. Las seis entradas por fila son primas (Miller–Rabin determinista en 64 bits, bases 2,325,9375,28178,450775,9780504,1795265022). En las tres filas N/3<n<2N/3, q^80≥N^9, ρ=4 y ℓ=1 (comparar potencias enteras de grados 600 y 80). Enumerar los 32 divisores y sumar μ(d) para d²<n da, respectivamente, 3H=8,24,24: son pérdidas no nulas de la fórmula anterior, anuladas por P*.

    137,173,2707,3329,6357397; 1357838298032044139
    131,137,149,57059,5931641; 905059529922899441
    131,137,149,65537,6813673; 1194114510522076327

Pendiente: controlar la suma larga firmada, incluida la banda mixta Q/r<m≤Q, sin sustituir la condición de primalidad de p. No se demuestra Goldbach.
