# Estimación de los dos recuentos y localización del obstáculo puntual

20 de diciembre de 2026 · Lumina / Codex · continuación de Reduccion_23.md

Se escribe $C=C_2+C_3$, $M=N\mathfrak S(N)/3$ y
$$d_0=2+4\log2-\pi^2/6=3.12765\ldots.$$

**[T]** Para todo $A>0$ y tolerancia $\delta>0$ fijos,
$$\#\{N\in[Y,2Y]\ \text{par}: |C(N)/M-d_0|>\delta\}\ll_{A,\delta}Y/(\log Y)^A.\tag{1}$$
Esto verifica la desigualdad buscada fuera de un conjunto excepcional, cuyo tamaño permitido todavía crece. La prueba no utiliza un teorema previo de Goldbach para casi todos. El resultado nuevo que se investiga es la cota **para cada N** sobre estos dos recuentos. No se atribuye novedad bibliográfica a (1).

## 1. Separar factores pequeños y congelar intervalos

Dividir $[Y,2Y]$ en $O(\log Y)$ subintervalos $[X,X(1+1/L)]$, $L=\log X$, permitiendo recortar el último. Por ejemplo usar longitudes $Y/(2\log Y)$ ajustando los extremos finales. Sea $Z=\exp(\sqrt L)$. En ambas capas el peso $w_k$ está entre 0 y $4x$ para x el menor exponente. Para triples con máximo al menos $1/2$, usar $8xy\le4x$. En los demás $\sum x_i^2\ge x^2+(1-x)^2/2$. Para estimar la parte con algún primo $p\le Z$ incorporamos desde el inicio la condición de que quedan uno o dos factores primos. Si quedan dos, escribirlos $r\le s$. Cuando $s\ge\sqrt n$, el peso es $8xy$ y conserva el factor $\log r/L$. Si $s<\sqrt n$, entonces $r>\sqrt n/p$, luego $y>1/2-x$ y el mismo mayorante con constante 12 vale para X grande. La condición $q$ primo implica $p\nmid N$ pues $q>p$. Para $n=ps$, cribar simultáneamente s y $N-ps$ en un intervalo de longitud $O(X/p)$. Para $n=prs$, fijar también r y cribar s y $N-prs$ en longitud $O(X/(pr))$. Se tiene $r\ll\sqrt X$, $pr\le X^{.6}$ eventualmente, y $p,r$ son coprimos con N porque q es primo mayor que ambos. El factor s es $>X^{.4}$ eventualmente. Para r se amplía la suma a todos los primos $\le\sqrt{2X}$. La criba superior de dimensión dos del apartado 3 de Auditoria_independiente.md, aplicada a estas formas lineales, da para el multiplicador $b=p$ o $pr$ a lo sumo
$$\ll\frac{X\mathfrak S(N)}{bL^2}.$$
En efecto, para cada primo ajeno a b hay $\nu_p$ clases prohibidas, y se pueden omitir los a lo sumo dos primos de b con coste acotado. Se usa un corte $X^{.0001}$ y queda margen de longitud. Por Mertens ponderado el coste total con los logaritmos incluidos es
$$\ll\frac{X\mathfrak S(N)}{L}\sum_{p\le Z}\frac{\log p}p
\left(1+\sum_{r\le\sqrt{2X}}\frac{\log r}{rL}\right)
\ll M/\sqrt L.\tag{2}$$
Es uniforme para cada N.

Definir $J^+=(X/3,2X(1+1/L)/3)$ y $J^-=(X(1+1/L)/3,2X/3)$. Encajan por fuera y por dentro de J. Para $n\in J^\pm$ y N en el subintervalo, $q=N-n\in I=(X/4,3X/4)$ si X es grande. Escribir $e(t)=\exp(2\pi it)$,
$$P(\alpha)=\sum_{q\in I\ {\rm primo}}\log q\,e(q\alpha),\qquad
B^\pm(\alpha)=\sum_{n\in J^\pm} b(n)e(n\alpha),$$
con $b(n)=\log n\,w_k$ en los compuestos cuadrados libres de las dos capas con todos sus factores $>Z$, cero en otro caso. Por ortogonalidad, las integrales de $B^\pm P e(-N\alpha)$ en el círculo encierran C entre la inferior y la superior más el error de (2).

## 2. Arcos mayores

Fijar $B\ge40$ y $R=L^B$. Usar todos los arcos alrededor de $a/d$ reducido, $d\le R$ y $|\beta|=|\alpha-a/d|\le2R/X$ en el círculo. Son disjuntos eventualmente. Escribir $V_I(\beta)=\int_I e(\beta u)\,du$ y
$$d_X(u)=\sum_{k=2,3}\int_{\min x_i>\log Z/\log u}w_k\,d\mu_k,\qquad
W^\pm(\beta)=\int_{J^\pm}d_X(u)e(\beta u)\,du.$$
La función $d_X$ es creciente en u, acotada por $d_0$, y converge uniformemente allí a $d_0$ por integrabilidad. Para todo H fijo se tiene
$$P(a/d+\beta)=\frac{\mu(d)}{\phi(d)}V_I(\beta)+O_{H,B}(XL^{-H}),\qquad
B^\pm(a/d+\beta)=\frac{\mu(d)}{\phi(d)}W^\pm(\beta)+O_{H,B}(XL^{-H}).\tag{3}$$

Para el primer desarrollo aplicar Siegel–Walfisz y sumación parcial. Para el segundo, dividir por $k!$ al sumar sobre ordenaciones. Permitir repeticiones cuesta $O(XL\sum_{p>Z}p^{-2})=O(XL/Z)$ en cada suma. Dividir los ejes desde Z en intervalos de razón $1+L^{-D}$, con D fijo mayor que $H+B+10$. Preservar las clases módulo d de **cada** coordenada. Para cada intervalo de extremo izquierdo $U\ge Z$ y cada clase reducida, el número de primos es su integral de $dt/\log t$ dividida por $\phi(d)$ con error relativo menor que cualquier potencia negativa de L. En efecto $d\le(\log U)^{2B}$ y la longitud es $U L^{-D}$. Se elige el ahorro de Siegel–Walfisz después de fijar D. Todos los primos son unidades. En las clases independientes, el producto está uniformemente distribuido en las unidades y la media de $e(a n/d)$ es $\mu(d)/\phi(d)$.

En cada caja el producto u cambia en $O(XL^{-D})$, y el peso con fase $e(\beta u)$ cambia en $O(L^{1+B-D})$ por la continuidad Lipschitz de los pesos por tramos. La suma de los volúmenes en medida de primos de las cajas consideradas es $O(X L)$, por integración en los primeros $k-1$ factores con $\int_Z^{2X}dt/(t\log t)=O(\log L)$. Las cajas de borde del intervalo de producto cuestan $O(X L^{2-D})$ con los pesos incluidos, por la misma integral aplicada a bandas de longitud $O(XL^{-D})$ en u. Todas las sustituciones pueden hacerse con el error de (3). El cambio de variables del apartado 4 de Transferencia.md cancela $\log u$ y da precisamente $d_X(u)$.

El producto integrado de (3) tiene error $o(X)$ tomando $H>3B+6$. La suma de los términos principales es
$$S_R(N)\int_{|\beta|\le2R/X} V_I(\beta)W^\pm(\beta)e(-N\beta)d\beta,\quad
S_R(N)=\sum_{d\le R}\frac{\mu^2(d)c_d(N)}{\phi(d)^2},$$
donde $c_d(N)=\sum_{(a,d)=1\bmod d}e(-aN/d)$. Por variación acotada ambas integrales de Fourier son $O(\min(X,1/|\beta|))$. Extender a la recta cuesta $O(X/R)$ antes de multiplicar por la serie. Inversión da $\int_{J^\pm}d_X(u)1_I(N-u)du=(d_0+o(1))N/3$.

Para precisar uniformidad, poner $\lambda=1/\log L$. Como $c_p(N)=p-1$ si $p\mid N$ y $-1$ en otro caso, el producto completo es $\mathfrak S(N)$ y
$$\frac{|S_R(N)-\mathfrak S(N)|}{\mathfrak S(N)}
\le e^{-B}
\prod_{p\mid N}\left(1+\frac{p^\lambda-1}p\right)
\prod_{p\nmid N}\frac{1+p^\lambda/(p-1)^2}{1-1/(p-1)^2}
\le e^{5-B} \tag{4}$$
eventualmente. Para $p\mid N,\ p\le L$ usar la cuerda $p^\lambda-1\le(e-1)\log p/\log L$ y Mertens ponderado. Para $p\mid N,\ p>L$ hay $O(L/\log L)$ factores y $p^{\lambda-1}\le e/L$. En el segundo producto ampliar a todos los primos impares y usar convergencia dominada para $\lambda\le1/4$. El logaritmo límite es a lo sumo $2\sum_{n\ge3}1/(n(n-2))=3/2$. Queda probado (4).

## 3. Arcos menores

En el complemento $\mathfrak m$ de los arcos anteriores,
$$\sup_{\alpha\in\mathfrak m}|B^\pm(\alpha)|\ll_B X L^{16-B/2}.\tag{5}$$
Se emplean sumación parcial y un corte de producto por Fourier dentro de cajas diádicas.

En un bloque $U_i<p_i\le2U_i$ ajustar los extremos al requisito $p_i>Z$. Se consideran sólo bloques con $\prod U_i\asymp X$ y $U_i\ge Z/2$. En un momento se justifica la separación del peso. Para cualesquiera subintervalos de los ejes, con factores repetidos permitidos, agrupar $m=p_1$, $l=\prod_{i>1}p_i$, $U=U_1$, $V=\prod_{i>1}U_i$. Los dos coeficientes tienen módulo acotado por 2 aun insertando fases individuales de módulo uno. Por Dirichlet, tomando denominador máximo $\lfloor X/R\rfloor$ hay una fracción reducida con $R<d\le X/R$ y $|\alpha-a/d|\le d^{-2}$. Cauchy sobre m y la suma geométrica dan
$$\left|\sum_{m,l}a_m b_l e(\alpha ml)\right|^2
\ll UV\left(U+\sum_{1\le h\le4V}\min(U,1/\|\alpha h\|)\right)
\ll UV(U+V/d\cdot U+(V+d)\log(2d)).$$
En la suma sobre h se hacen bloques de longitud $\lfloor d/2\rfloor$. En cada uno hay separación al menos $1/(2d)$ módulo uno por la aproximación racional. Así el coste por bloque es $O(U+d\log(2d))$. Como $U,V\gg Z$, el módulo de la suma es $O_B(X L^{1-B/2})$.

Para separar exactamente los pesos, $w_2=4x_1x_2$. En triples usar
$$w_3=2-4\sum x_i^2+2\sum_i(2x_i-1)_+^2.$$
La igualdad se verifica expandiendo el cuadrado para el único posible exponente mayor que $1/2$. Tras multiplicar por $\log n$, aparecen polinomios en $\log p_i$ de grado a lo sumo dos, divididos por $\log n$ cuando proceda, y condiciones $p_i>\prod_{j\ne i}p_j$. El corte $n\in J^\pm$ y el factor $1/\log n$ se separan por una integral de cortes $n\le T$ con variación total acotada (también se pueden usar dos cortes para extremos). Para un corte entero $m'\le t'$ entre dos productos monomiales de tamaño $O(X)$, en la condición estricta $p_i>\prod_{j\ne i}p_j$ la igualdad es imposible por primalidad. Para $n\le T$ se usa $\lfloor T\rfloor+1/2$ como extremo, ajustando el entero cuando el corte es estricto. Así el argumento $u=\log(t'/m')$ tiene $|u|\gg1/X$, $|u|\ll L$. En ese rango el indicador $1_{u>0}$ coincide con una función periódica suave de período $20L$, construida al convolucionar el indicador de medio período con una densidad de soporte de radio $X^{-3}$. Su serie de Fourier tiene norma absoluta $O(L)$, ya que los coeficientes de índice $j\ne0$ cuestan $O(|j|^{-1}\min(1,(LX^3/|j|)^2))$. Cada fase es producto de fases individuales. Sólo hace falta una condición de producto por extremo y una de comparación por término. Los logaritmos cuestan a lo sumo $O(L^2)$ y hay $O(L^3)$ bloques. Se obtiene (5) con margen. El error de permitir repeticiones también es admisible. No se necesita una cota de arcos menores de los primos solos.

Finalmente, para $E^\pm(N)=\int_{\mathfrak m}B^\pm(\alpha)P(\alpha)e(-N\alpha)d\alpha$, Bessel y Parseval dan
$$\sum_N |E^\pm(N)|^2\le\sup_{\mathfrak m}|B^\pm|^2\int_0^1 |P|^2\ll_B X^3 L^{34-B}.\tag{6}$$
En cada subintervalo hay $O_B(XL^{36-B})$ N con $|E^\pm(N)|>X/L$. Tomar B mayor que $A+40$ y con $d_0e^{5-B}<\delta/3$. Sumar sobre los subintervalos, usar (2) y los dos lados de (4), y tomar Y grande prueba (1).

## 4. La cota unilateral pendiente

Fijando, por ejemplo, $B=80$, bastaría demostrar para cada par suficientemente grande
$$E^+(N)\le .44\,M.$$
En efecto, $d_0(1+e^{-75})+.44<3.57$, con margen para el $o(1)$ y (2). Este término mide exclusivamente productos de dos o tres primos frente a un primo. La desigualdad (6) no implica esa cota individual. Aun un solo valor de orden X puede coexistir con (6). No se afirma que sea necesario controlar el valor absoluto ni el lado negativo.

## 5. Versión para dos compuestos [T]

Para cada uno de los dos recuentos de Compuestos_25.md, dividido por M, la misma conclusión (1) se cumple sustituyendo $d_0$ por su integral de referencia en la medida producto. En particular las dos cotas inferiores propuestas allí valen para todos los pares salvo $O_A(Y/\log^A Y)$ en cada escala. La prueba se detalla para evitar trasladar una estimación unilateral a una bilateral sin comprobarla.

Fijar un tipo ordenado $(i,j)$ y pesos de perfil $\Phi,\Psi$ de ese documento. Ambos son acotados y Lipschitz en el simplex restringido, pues son sumas finitas de funciones Lipschitz de sumas parciales o productos de coordenadas. En ambas variables se usa el corte local $\min x_i\ge\eta=10^{-4}$. Sustituir P por la suma exponencial análoga de la segunda clase con peso $\log q\,\Psi$, manteniendo el intervalo I. Es válido congelar sólo el primer intervalo porque $q=N-n$. Se sigue contando una sola vez cada n. La pérdida por repeticiones de factores en cualquiera de las sumas individuales es $O(X^{1-\eta} L)$ al ampliar a tuplas.

En los arcos mayores la demostración de (3) usa ahora cajas de hasta cinco dimensiones, con factores mayores que $(X/4)^\eta$. Los bordes adicionales $x_i=\eta$ tienen franjas de anchura $O(L^{-D})$ en coordenadas normalizadas. La densidad está acotada en $\min x_i\ge\eta/2$ y el número de franjas es fijo. La masa de cada borde se acota por $O_\eta(X L^{2-D})$ contando las cajas que lo tocan mediante la misma aproximación por el teorema de los primos. Los productos de las clases de residuos son uniformes entre unidades en ambos lados por separado. Los coeficientes principales individuales son $\int_{\min x_i\ge\eta}\Phi\,d\mu_i$ y el análogo de $\Psi$. Su producto multiplica la misma serie $S_R(N)$ y la longitud $N/3+o(N)$.

Para los arcos menores se puede hacer una prueba directa por cajas. Fijar $H=A+10$, elegir $D=H+10$ y después $B>2(H+5(D+1)+5)$, aumentándolo si lo exige la tolerancia. Usar razón $1+L^{-D}$ en el primer lado. Se descartan cajas de borde y se congela el peso en las restantes con error $O_{\eta,H}(XL^{-H})$, usando sólo módulo uno de la fase y la cuenta anterior sobre cajas. Las fases $e(\alpha n)$ se mantienen exactas. Hay $O(L^{5(D+1)})$ cajas. En cada una se separa el primer primo del resto. Las multiplicidades del resto son a lo sumo $4!$, y la demostración de (5) por Cauchy da $O_B(X L^{1-B/2})$ antes del peso, que cuesta $O(L)$. Se obtiene $O_{\eta,H,B}(XL^{-H})$ en todo el primer lado. En el segundo basta Parseval con $O(XL^2)$ para el segundo momento. La desigualdad de Bessel del apartado 3, seguida de la suma sobre subintervalos y tipos, da el resultado. Ningún paso requiere que n y q sean coprimos entre sí.
