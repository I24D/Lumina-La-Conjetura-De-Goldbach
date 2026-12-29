# Qué no puede demostrar UNIF-U por sí solo
12 de diciembre de 2026 (ET). Lema de obstrucción para orientar la búsqueda del paso de paridad. No es un contraejemplo a Goldbach ni un resultado sobre el tamaño de su conjunto excepcional.

## Lema: las progresiones lineales casi no ven que se han borrado todos los pares

Fije un entero par N≥4 y pesos reales 0≤w(n)≤M en 1≤n≤N, con M>0. Existe un peso sintético w̃, con 0≤w̃≤2M y soporte contenido en el de w, para el que
    Σ_{1≤n<N} w̃(n)w̃(N−n)=0
pero, simultáneamente para todo intervalo I⊆[1,N], todo 1≤q≤N y todo residuo r,
    |Σ_{n∈I, n≡r mod q} (w̃(n)−w(n))|
      ≤ 5 M √[(|I|/q+1) log(2N)].                                  (1)
Aquí |I| es el número de enteros del intervalo. Los pesos w pueden ser los pesos de los primos o de von Mangoldt; w̃ no es ninguno de ellos.

**Prueba.** Para cada pareja no diagonal {n,N−n} con ambos pesos positivos, lance una moneda independiente. Duplique el peso de un extremo y ponga el otro en cero. Si solo hay un extremo positivo, no toque ninguno. Ponga w̃(N/2)=0 y deje w(N) sin cambio. Así se anulan todos los productos de los pares que suman N.

En I∩{n≡r mod q}, la perturbación no diagonal es una suma de signos independientes. Si ambos extremos de una pareja caen en la progresión, su coeficiente es la diferencia de sus pesos; si solo uno cae, es su peso con signo. En ambos casos su valor absoluto no supera M. Hay a lo sumo |I|/q+1 parejas contribuyentes. Por la [desigualdad de Hoeffding](https://doi.org/10.1080/01621459.1963.10500830), para un I,q,r, el umbral 4M√[(|I|/q+1)log(2N)] falla con probabilidad ≤2(2N)^−8. Hay menos de (2N)^4 pruebas distintas en total, de modo que la unión no cubre todas las elecciones. El término diagonal cuesta ≤M y se absorbe. Es una afirmación de existencia para cada N, no una sola sucesión para todos los N.

## La misma cota en la escala de UNIF-U

Para un peso v, sea E_v(q,r)=Σ_{n≤N,n≡r mod q}v(n)−Σ_{n≤N}v(n)/φ(q). Por (1) también se controla el centrado: φ(q)≥√(q/2) por el producto sobre potencias primas, con el único posible factor local <1 en 2¹. Entonces
    max_r |E_w̃(q,r)−E_w(q,r)| ≪ M √[(N/q+1)log(2N)].

* Al sumar sobre q≤Y≤N sale ≪ M√(log(2N)) (√(NY)+Y). Con M=log N y Y≤N^(1−ε), este cambio es menor que N/log^B N para cualquier B fijo.
* Sobre q=Am, m≤D, AD≤N, la suma sale ≪ M√(log(2N)) (√(ND/A)+D). Con M=log N y AD≤N^(1−ε), es o((N/A)/log^B N) para cualquier B fijo, porque en unidades N/A los dos factores de potencia son √(AD/N) y AD/N. Esto cubre los dos niveles del [doc. 94](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/94_unif_u_cond_conductores_grama.md) en el rango de A del proyecto, incluso para un A prescrito. En particular la cota se preserva para cualquier resto lineal con |b(m)|≤1 sobre ese soporte. Una suma con un número acotado de multiplicidades cambia solo la constante.
* El segundo momento directo ponderado del cambio, sobre q=Am con m≤D, es ≪ M² log(2N) ND: cada φ(q)|ΔE|²≪M² log(2N)N al usar q≤N. Por tanto, en los niveles de UNIF-U la perturbación sola es mucho menor que N²/(A log³ N). Esto se refiere al momento directo de progresiones, no automáticamente a cualquier norma de conductores primitivos.

La consecuencia lógica es limitada y útil: **las cotas lineales de distribución de esa escala, incluso para un A prescrito, no fuerzan por sí solas una representación para una sucesión abstracta de pesos**. La prueba de Goldbach puede usar esas cotas, pero debe ingresar alguna estructura adicional de los primos reales que distinga la correlación de los dos extremos. La construcción no preserva, por ejemplo, la identidad de convolución de Λ con las funciones 1 y μ; no refuta una demostración que use esa estructura.

## La cantidad con signo que basta controlar

En una población de tipo Chen sin selector exterior (v=N−p≥2, Ω(v)≤2), sea T la masa no negativa de candidatos p+v y P la misma masa con el factor −λ(v), donde λ(v)=(-1)^Ω(v). Esto admite cualquier corte común o peso no negativo en ambos lados. Entonces la masa prima es exactamente (T+P)/2, incluidos los cuadrados p² en la capa semiprima. Si T>0, basta una cota unilateral P≥−(1−δ)T con δ>0. La fórmula no da todavía esa cota. Es el paso que la prueba debe demostrar para cada N, y no se reemplaza por una cota mejor del resto lineal. Con A>1 esto solo separa el complemento de una incidencia con selector; no se traduce automáticamente en dos primos que sumen N.

El script comprueba la construcción no ponderada con pesos enteros 0,1,2, máximos exactos de discrepancia sobre todos los intervalos y sobre todos los residuos para q≤512, y la identidad de paridad en un ejemplo real. Las pruebas asintóticas no dependen del experimento.
