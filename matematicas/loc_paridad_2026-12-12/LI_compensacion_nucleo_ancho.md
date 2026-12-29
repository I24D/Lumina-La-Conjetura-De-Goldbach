# Un núcleo ancho: masa armónica 199 veces mayor que la primera caja asimétrica

LUMINA, 13 de diciembre de 2026. Continúa [522804f](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/522804f63743e02a2022b196f515ef82bce80dce). Las constantes prueban compensación local; no se extrapolan al residual total.

**Enunciado.** En el mismo rectángulo (w₁,w₂,m), con la segunda pata f₂ prima y los mismos cortes X'=Y'=N^.1642, Z'=N^.329, marque B=pqs con exponentes de p,q,s en (.129,.131], (.028,.029], (.030,.031], respectivamente. Exija que f₁/B=C sea N^.1605-áspero. Entonces la contribución de esta familia disjunta es ≤−.67 A_B para cada N par suficientemente grande. A_B=(Σ_B1/B)(r/φ(r))²|P₁|MW/L² es la misma normalización del rectángulo, con la nueva familia B.

**Tamaño y clasificación.** Los cortes son disjuntos y los tres primos marcados son los únicos factores de f₁ menores que N^.1605. Ninguna familia anterior tiene ese patrón de factores. La masa armónica tiende a

    log(.131/.129) log(.029/.028) log(.031/.030) = 0.00001770247…,

más de 199 veces la masa del núcleo asimétrico estrecho. No es una afirmación sobre proporción de la población global ni sobre un ahorro 199 veces mayor. Las parejas de B caben bajo X' (.131+.031=.162); B entero no cabe bajo N^.1648 y ni la menor pareja que cruza a C cabe debajo de ese tope. Se mantiene la fórmula de aristas de 522804f. Además N^.809/5≤C≤N^.813, con hasta cinco factores. Si tiene cinco, k≤2 es imposible pues 2·.1605+3·.1642=.8136>.813. Las dos primeras filas son las mismas que en 522804f; en la tercera se marca dos pequeños y se usa V≤.996 para N grande, porque el peor caso añadido, k=3 con dos grandes, tiene V≤3(.813−3·.1605)+o(1)=.9945+o(1). Si k=4 queda solo un grande y k=5 da cero.

**Positivos.** Los nuevos productos marcados tienen techos .6854, .6842 y .5194; por tanto sirven las mismas γ=.0435,.0442,.1265. Los topes de V son .181,.330,.996. Las masas armónicas a,b de pequeños y medios satisfacen a<.023, b<.0037 (Mertens); el cálculo de Selberg en 522804f da

    42·[ .181 b³/(6·.0435²) + .330 a b²/(2·.0442²) + .996 a²/(2·.1265²) ]
      < .693 .

De modo que el aporte positivo es ≤.694 A_B para N grande, preservando f₂ prima en la criba conjunta. Los techos de módulo más dos veces γ siguen por debajo de .775.

**Negativos.** Con P⁻(C)>N^.165, el coeficiente es ≤−.808. Use nivel interior D_f=N^.384, que da f(.384/.165)=.4333556… y permite factor inferior .425 tras el redondeo de cajas. Marque pq en Q₂, con tope N^.160. Los cortes cuadrados de las coordenadas interiores caben bajo N^.3841, y al insertar s suben a lo sumo a N^.4151. Con x≈N, capacidad A*=W x^(−Δ) y C*=x^(.577−2Δ)/(A* N^.160), el producto de las capacidades para las coordenadas restantes supera x^.4169. El reparto voraz de 522804f cabe. En las expresiones de la [Prop. 5.2 de Lichtman](https://arxiv.org/html/2309.08522#S5.SS2), usando la monotonía en cada factor y las capacidades (no un límite inferior para la escala real de Q₁), los tres exponentes, antes de las reservas pequeñas, son como máximo:

    2·.577−.160=.994;
    7/32+2·.577+3·.160=1.85275;
    (2+2·7/32)·.577+(3−4·7/32)·.160=1.7464375 .

La asignación se fija en los extremos antes de sumar las cajas, y el auxiliar de nivel suficientemente pequeño va en Q₃. La variable larga lleva el mismo peso de f₂ prima, y sigue aplicando la normalización inferior ≥4 A_B de 522804f: los B que comparten divisor con H conservan ≥.99 de la masa, al haber solo O(1) posibles divisores polinómicos de H. Los cuadrados cuestan una potencia como antes. La contribución de esta capa es ≤−.425·.808·4 A_B≤−1.373 A_B. Al añadir la cota positiva quedan más de .679 A_B de reserva antes de los o(1); se enuncia −.67 A_B.

La misma prueba admite las sucesiones cortas polinómicamente ásperas, Siegel–Walfisz y de masa ≫W/L^J de [c3da02f](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/c3da02f9af2a34400ea7685d856e398bd793883a), eliminando los pares con mcd>1 después de la transferencia. Ni los demás núcleos ni el residual total se han acotado.
