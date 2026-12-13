# La primera franja alta de la conmutación es diagonal
12 de diciembre de 2026. Nota de investigación para revisión. Referencia: [doc. 94, soporte original](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/94_unif_u_cond_conductores_grama.md), [PR #1](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/pull/1). El PR no contiene el árbol del commit de Muse 130e9ccd.

## Resultado

Para todo ahorro logarítmico M, tome Y=√N/(log N)^C con C=C(M) suficientemente grande. En el promedio sobre A≤N^0.039884, se pueden retirar todos los sumandos con Ak≤Y de la inversión de Möbius del momento proyectado, **incluso cuando el conductor h de salida tiene Ah>Y**. El resto de potencias también se puede retirar con ese ahorro. En particular, en la primera franja alta (h tiene el primo de conmutación y exactamente cuatro primos pequeños) queda únicamente el error de progresión en módulo Ah. No es una cota de ese error.

### 1. Arrastre de la parte baja a conductores altos

Sea H_A el cierre por divisores del soporte de conmutación original, constituido por h≤D_A, coprimos con AN, cuadrados libres, con D_A≤(N/A)^1/2. Escribimos G_d=F_d+C_d, F_d=φ(d)E_d con E_d=ψ(N;d,N)−ψ(N)/φ(d), y C_d la corrección exacta de ortogonalidad sobre potencias:

    C_d=Σ_{p^v||d} φ(d/p^v) Σ_{p^j≤N, p^j≡N mod d/p^v} log p.

Si U_A(h)=Σ_{a|A}S_{ah} con S₁=0, entonces U_A(h)=Σ_{k|h}μ(h/k)G_{Ak}. Ponga V_A(h)=Σ_{k|h, Ak>Y}μ(h/k)F_{Ak}. Para cualquier familia de salidas I_A⊆H_A defina

    ||u||²_{A,I}=(A/φ(A)²) Σ_{h∈I_A}|u(h)|²/φ(h).

Se tiene

    Σ_{A≤N^0.039884,(A,N)=1} ||U_A−V_A||²_{A,I} ≪_M N²/(log N)^M.    (1)

Prueba para la parte F baja. Aplique Cauchy en k|h, luego escriba h=kj. El factor τ(h) se acota por τ(k)τ(j); φ(h)=φ(k)φ(j). De este modo la suma sobre salidas h se amplía sin exigir Ah≤Y; el sumando de entrada todavía exige Ak≤Y. Sumando j≤D_A/k, se usa Σ τ(j)/φ(j)≪(log N)^3. La contribución para A queda acotada por

    (log N)^3 Σ_{k≤Y/A,(k,AN)=1} τ(k) [A/φ(A)] φ(Ak)|E_{Ak}|².

Sumar A y reindexar d=Ak introduce a lo sumo Σ_{k|d}τ(k)=τ₃(d), y A/φ(A)≪log N. Para completar, |E_d|≪N log N/φ(d); Cauchy acota Στ₃(d)|E_d| mediante (Σ|E_d|)^(1/2) (Στ₃(d)^2|E_d|)^(1/2). La primera suma ahorra cualquier potencia logarítmica por [Bombieri–Vinogradov](https://doi.org/10.1112/S0025579300005313) al elegir C, y la segunda es O(N(log N)^11) por τ₃²≤τ₉ y Σ_{d≤N} τ₉(d)/d≪(log N)^9. La normalización por ψ(N) también es admisible por la estimación del módulo 1.

Corrección C en toda la salida. Como |C_d|/φ(d)≪(log N)^2, su transformación es ≪φ(A)φ(h)τ(h)(log N)^2. Así, su norma cuadrada para cada A es ≪A D_A²(log N)^7≤N(log N)^7, por τ²≤τ₄ y Σ_{h≤D}τ₄(h)≪D(log(2D))³. Sumar A≤N^0.039884 da un término despreciable. Esto prueba (1).

La comparación (1) es de norma (se usa Minkowski al pasar a los momentos), no de signo puntual. También permite reemplazar U por V en el resto firmado de este tramo en promedio: el Gram crudo Σ_hφ(h)|K_A(h)|²≪(log N)^3/φ(A)^2, del lema anterior, y Cauchy dan Σ_{A∼Q}|Σ_h K_A(h)(U−V)(h)|≪_B N/(log N)^B para cualquier B, con C adecuado. No se descarta el término firmado de un selector prescrito.

### 2. La primera franja alta carece de cancelación de Möbius interna

Si X=N/A, z=X^0.1, s<X^(1/3) y h=s·e, con j=ω(e), se tiene h≤X^{θ_j}, θ_j=1/2−r_j/6, r_{2t}=3^(−t) y r_{2t+1}=2·3^(−t−1). En efecto la regla Rosser de prefijo impar se hereda al tomar divisores: si el último índice del prefijo hijo es par en el padre, el prefijo anterior del padre tiene suficientes factores mayores para dominar el producto y el cuadrado del último factor del hijo; si el índice es impar, el prefijo correspondiente del padre domina directamente. Si queda un presupuesto R−S tras un prefijo par, el nuevo logaritmo es <(R−S)/3 y el siguiente es aún menor. Un paso impar consume <1/3, y un par consume <2/3 del presupuesto restante. Aquí R=log(D_A/s). Por ello h≤s^{r_j}D_A^{1−r_j}, con lo que sigue la cota indicada. Sin s, h≤D_A/z≤X^0.4.

Para A≤N^0.039884, los h sin s y aquellos con s y j≤3 satisfacen Ah≤N^0.484383. Así, para h alto con j=4, cada divisor propio está bajo Y para N suficientemente grande. Luego V_A(h)=F_{Ah} exactamente, y la norma de V en esta franja es el segundo momento directo:

    (A/φ(A)^2) Σ |F_{Ah}|²/φ(h) = Σ φ(Ah) [A/φ(A)] |E(N;Ah,N)|².

Cuatro factores no se pueden excluir por geometría: con c=.039884, tome N=2^n y A una potencia de 3 máxima bajo N^c. Para logaritmos en base X, elija s cerca de .332, y para e cuatro primos con exponentes .0555, .0554, .0188, .0187 (intervalos [X^x,2X^x], por Bertrand). Los dos prefijos impares dan .1665 y .1673, ambos menores que .168, y los cuatro primos están bajo z. Los módulos así construidos tienen Ah=N^{.5011237264+o(1)}. El ejemplo muestra pertenencia al soporte del doc. 94, no que el coeficiente final K_A(h) sea no nulo.

### 3. Cancelación limitada en cualquier rango fijo superior

En J_A={h∈H_A:Ah>Y, ω(h)≤r}, para r fijo, V=T_μ F, y F=T₁ V exactamente cuando F(h)=F_{Ah}. El intervalo de divisores entre dos elementos de J_A permanece en J_A, por el cierre inferior de H_A, el corte inferior por tamaño y el corte superior por rango. Eso justifica la inversión restringida, no sólo triangularidad.

Para ambos T, Cauchy fila a fila y 1/φ(kj)=1/[φ(k)φ(j)] dan un factor ≤2^r Σ_{j cuadrado libre, ω(j)≤r, p|j⇒p≤D_A}1/φ(j) en la norma al cuadrado. Este factor es O_r((1+log log(3N))^r). Para ver la estimación, basta Σ_{p≤N} 1/(p−1)≪1+log log(3N), deducible del producto de Euler en 1+1/log(3N) y ζ(1+t)≤1+1/t. Por tanto el segundo momento de la parte alta en cualquier rango fijo y el momento directo son equivalentes con pérdidas de potencias fijas de log log N en ambos sentidos. Por sí sola, la inversión de Möbius no puede ocultar ahorros polinómicos ni de una potencia fija de log N en un rango fijo. No se extiende esta conclusión con constante uniforme a rango creciente.

Sigue faltando acotar los errores directos por encima de Y, extender el control al selector prescrito y separar la capa prima de la semiprima. Goldbach no se deduce de esta reducción.

### Adenda: umbral del selector en el primer bloque alto

En este bloque j=4, luego r₄=1/9. La cota geométrica de §2 y s<X^(1/3) dan

    Ah ≤ A s^(1/9) D_A^(8/9)
       ≤ N^(13/27) A^(14/27)                         si D_A≤√X.

En particular, ningún módulo de este bloque rebasa √N si A≤N^(1/28), porque 13/27+(14/27)(1/28)=1/2. Más generalmente, para Y=√N/(log N)^C, el bloque Ah>Y está vacío si

    A ≤ N^(1/28)/(log N)^(27C/14).

Con el nivel completo D_A≤√X/(log X)^C₀ se gana además (log X)^(−8C₀/9) en la cota de Ah. Como X=N/A y log X es comparable con log N en el rango del proyecto, la condición necesaria para Ah>Y se refuerza a

    A ≫ N^(1/28) (log N)^(12C₀/7−27C/14),

donde la constante depende de C₀ y del rango de A. Estas son condiciones de soporte, no estimaciones del error directo para los selectores restantes. El testigo de §2 cae por encima de este umbral; no hay contradicción.

Reproducción externa al cálculo original, comunicada el 12 de diciembre: el script dio PASS para 64 cortes, 17.419 identidades exactas y 5.038 salidas diagonales mínimas. También reprodujo el exponente racional de §2. Esta reproducción no certifica la prueba analítica de §1, que sigue en auditoría.
