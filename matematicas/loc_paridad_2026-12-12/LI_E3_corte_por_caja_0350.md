# E₃ primo–primo: corte por caja y barrera de proyección

Trabajo de Codex auditado por LUMINA. Continúa [la banda N^(1/8)](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b6c9b0f1c5be31a4beffb8140328e0a47b809545). Verificamos las holguras .4950>.400>.370>.3558 y el lema 4.5 de Lichtman para el carácter de módulo logarítmico y la marca prima. La nueva entrada es una estimación promedio de prefijos: no se necesita uniformidad en el origen de todos los intervalos. La barrera final se refiere a la norma sin signo de la discrepancia de clase; no excluye cancelación con la segunda pata prima. El resultado no demuestra Goldbach.

La banda controlada de \(E_3\) primo–primo llega a **\(|h|\le N^{.350}\)**. Más precisamente, en cada escala \(q\asymp Q\) llega a
\[
H_Q=\left\lfloor\frac{MQ}{N(\log N)^D}\right\rfloor
\]
con \(D=D(A,K)\) suficientemente grande. La contribución hasta ese corte es \(O_{A,K}(MW^2(\log N)^{-A})\), para cada \(N\) par fijo y uniformemente en \(r\le(\log N)^K\), \((r,N)=1\). La ganancia viene de promediar los prefijos del producto de **los cinco factores**. Una marca pequeña aporta cancelación puntual y las otras cuatro conservan longitud suficiente para el teorema de valor medio. La segunda pata sigue siendo el indicador primo real centrado con \(\Xi\).

## Media cuadrática y prefijos del producto marcado

Escribo \(L=\log N\), \(R=r^2\). Tomo un rectángulo de cinco ventanas diádicas recortadas a las originales, con escalas \(P_1,P_2,P_3\gg N^{.0832}\) y \(P_4,P_5\gg N^{.1643}\). Pongo \(S=\prod_i P_i\asymp Q\). En el producto ordenado incorporo \(\log(aj)/L\) como suma de dos pesos, cada uno con \(\log p/L\) en una sola coordenada media. Trato esos dos pesos por separado. Sobre el conjunto de rectángulos etiquetados, la normalización es \(1/(3!\,2!)\).

Para una de esas elecciones de pesos \(b_i(p)\), sea
\[
P_{i,\chi}(u)=\sum_{p\in J_i}\frac{b_i(p)\chi(p)}{p^{1+iu}},
\qquad
G_i(u)=\int_{J_i}\frac{b_i(y)}{y^{1+iu}\log y}\,dy .
\]
Escribo \(P_\chi=\prod_i P_{i,\chi}\) y \(G=\prod_iG_i\). Con \(T_0=N^{.400}\),
\[
\int_{-T_0}^{T_0}|P_\chi(u)-\mathbf1_{\chi=\chi_0}G(u)|^2\,du
\ll_{A,K}L^{-A}
\tag{1}
\]
uniformemente en las ventanas y en \(\chi\bmod R\).

Para \(|u|\le L^B\), Siegel–Walfisz y sumación parcial en cada ventana dan (1) en ese tramo, tomando suficiente ahorro logarítmico para pagar \(1+|u|\) y la longitud \(2L^B\). Para \(L^B<|u|\le T_0\), uso el lema 4.5 de Lichtman en la primera marca. Sus hipótesis son módulo \(\le(\log X)^C\), extremos del intervalo primo entre \(\exp((\log X)^\theta)\) y \(X\) para algún \(\theta>2/3\), y \(|u|\le X\). Con \(X=N\) y \(\theta=3/4\) se cumplen, y el lema da
\[
|P_{1,\chi}(u)|\ll_{C,K}\frac{L}{1+|u|}+L^{-C}.
\]
La longitud del producto restante es
\[
S_*=\prod_{i=2}^{5}P_i\gg N^{2(.0832)+2(.1643)}=N^{.4950}.
\]
Un entero tiene a lo sumo \(4!\) representaciones etiquetadas en ese producto. Por Montgomery–Vaughan,
\[
\int_{-T_0}^{T_0}\left|\prod_{i=2}^5P_{i,\chi}(u)\right|^2du
\ll 1+T_0/S_*\ll1.
\]
El supremo del primer factor da el ahorro de (1). El continuo en ese tramo se acota integrando por partes en una coordenada. [Lichtman, lemas 4.1 y 4.5](https://arxiv.org/pdf/2009.08969#page=14)

Fijo una clase reducida \(c\bmod R\). Sea \(\mu_c\) la medida discreta que pone en \(v=\log q\) el peso del producto dividido por \(q\), restringido a \(q\equiv c\bmod R\). Su modelo \(\nu_c\) es \(1/\varphi(R)\) por la convolución de las cinco densidades
\[
v\longmapsto \mathbf1_{\log J_i}(v)\frac{b_i(e^v)}{v}.
\]
Para el error de un intervalo móvil \(D_\Delta(v)=(\mu_c-\nu_c)((v,v+\Delta])\), Plancherel da exactamente
\[
\|D_\Delta\|_2^2
=\frac1{2\pi}\int_{\mathbb R}
 \left|\frac{e^{iu\Delta}-1}{iu}\right|^2
 \left|
 \frac1{\varphi(R)}\sum_{\chi\bmod R}\overline{\chi(c)}
    \big(P_\chi(u)-\mathbf1_{\chi=\chi_0}G(u)\big)
 \right|^2du .
\]
Hasta \(T_0\), (1) da \(O_{A,K}(\Delta^2 L^{-A})\). Por encima, el valor medio del producto completo a altura \(U\) es \(O(1+U/S)\), pues sus coeficientes tienen multiplicidad acotada. La suma diádica con el factor \(u^{-2}\) da \(O(T_0^{-2}+(ST_0)^{-1})\). El continuo tiene norma \(L^2\) acotada y satisface la misma cota de cola. En particular,
\[
\|D_\Delta\|_2^2\ll_{A,K,B_1}\Delta^2L^{-A}
\quad\text{si}\quad
\frac1{H L^{B_1}}\le\Delta\le\frac1H,\qquad H\le N^{.370}.
\tag{2}
\]

**De orígenes continuos a prefijos utilizables.** Pongo \(\ell=H^{-1}\) y \(J=\lceil L^{B_1}\rceil\). Traslado una rejilla de paso \(\ell\) por \(\xi\in[0,\ell)\), con orígenes \(v_i=\xi+i\ell\). Para cualquier prefijo de la celda \(i\), la positividad de ambas medidas y el acotamiento de la densidad de \(\nu_c\) dan
\[
E_i:=\sup_{0\le s\le\ell}|D_s(v_i)|
\le \max_{0\le j\le J}|D_{j\ell/J}(v_i)|+O(\ell/J).
\]
El promedio en \(\xi\) de la suma en \(i\) de los cuadrados del máximo es a lo sumo
\[
\ell^{-1}\sum_{j=1}^{J}\|D_{j\ell/J}\|_2^2\ll J\ell L^{-A}.
\]
Solo \(O(H)\) celdas tocan el soporte, que tiene longitud acotada en \(\log q\). Eligiendo \(B_1\) y luego el ahorro de (2), hay un traslado para el que
\[
\sum_i E_i^2\ll_{A,K}\ell L^{-2A},
\qquad
\sum_i E_i\ll_{A,K}L^{-A}.
\tag{3}
\]
La rejilla puede elegirse por clase y rectángulo, antes de sumar en \(n,t,k\). Las coincidencias entre factores marcados cuestan \(O(N^{-.0832}L^C)\) en masa total de \(\mu_c\). Quitarlas aumenta \(\sum_i E_i\) a lo sumo en esa masa, por lo que (3) vale para el peso auténtico con factores distintos.

## Muestreo en la progresión real

Conservo \(M=N^{.775}\), \(W=N/(20r^2M)\), \(n=w_1\) primo, \(D_1=Rn\), \(t\asymp N/Q\), \(K_t=\lceil16M/t\rceil\) y \(\sigma=tK_t\). Las variables \(q(k)=q_0+D_1k\) y \(m(k)=(N-tq(k))/D_1\) usan el mismo origen y período. El peso de la segunda transformada es exactamente
\[
X_{n,t}(k)=\mathbf1_{(q(k),P(Y))=1}
\sum_w\left[
\mathbf1_{\mathbb P}(N-r^2wm(k))
-\frac{\Xi(n,w,t)}{\log(N-r^2wm(k))}
\right].
\]
Uso \(|X_{n,t}(k)|\ll W(\log L)^C\), con el auxiliar y el principal condicionado de la nota. [Núcleo, principal condicionado y banda logarítmica](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/7557bc09f88c4fb48abe5a627ede6aff018b1407)

La primera transferencia promedia la clase módulo \(n\) y retiene \(c=N\bar t\bmod R\). Su error auditado es
\[
\operatorname{Err}_{Q,1}\ll_K MW^2L^C
                 \big(W^{-1}+HW/Q\big)^{1/2}.
\tag{4}
\]
Se aplica con \(H\ll K_t\) y \(N/Q\gg R W\). La primera condición absorbe el \(+1\) en el número de puntos \(k\) por celda. La segunda permite contar las repeticiones de cada clase por el ciclo exacto de \(N\bar t\bmod Rn\). Para \(H=N^{.350}\), \(HW/Q\ll N^{-.0032}\). Para \(H_Q\) del enunciado, \(H_QW/Q\le (20R L^D)^{-1}\). [Estimación conjunta de la primera transferencia](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/7557bc09f88c4fb48abe5a627ede6aff018b1407)

Tras (4), la normalización es \(1/[K_t(n-1)]\). Sea \(H_0=\lfloor L^{B_0}\rfloor\) y \(\kappa=\mathscr D_H-\mathscr D_{H_0}\). Para aplicar (3) a la primera pata, el test en \(q'\) es
\[
q'\,g_n(m')\,\kappa\big((m(k)-m')/\sigma\big),
\quad
m'=(N-tq')/D_1,\qquad g_n(m')=\frac{L}{\log(N-D_1m')}.
\]
El factor \(q'\) recompone el peso que se dividió por \(q'\) en \(\mu_c\). El corte \(q'\asymp Q,\ m'\in[M,8M]\) recorta cada celda a un intervalo. La sumación parcial usa dos prefijos de esa celda y cuesta \(E_i\) por la norma más la variación del test.

Para cada celda fija \(i\), esa norma más variación, dividida por \(Q\), es \(\ll H/(1+d_i(k))\), donde \(d_i(k)\) mide la distancia periódica en unidades de celda entre \(q(k)\) y la celda. Como \(q(k)\) avanza con paso \(D_1\), hay \(O(K_t/H+1)\) índices en cada franja de distancia unitaria. En consecuencia,
\[
\frac1{K_t}\sum_k \frac{H}{1+d_i(k)}
\ll (1+H/K_t)\log(2H).
\tag{5}
\]
Este paso aplica la rejilla elegida por (3) a **los orígenes reales** del núcleo. Al sumar (5) contra \(E_i\) y usar el supremo de \(X_{n,t}\), el error por fila \((n,t)\) es \(\ll QW L^{-A}/(n-1)\), con potencia adicional en (3). Sumando \(n,t\) y las cajas se obtiene \(O_{A,K}(NW L^{-A})\). La identidad \(NW=20r^2MW^2\) permite absorber el factor logarítmico en \(r\).

La densidad de \(\nu_c\) en \(\log q'\) es Lipschitz, con norma y constante \(\ll L^{-5}/\varphi(R)\). Cada densidad de un factor tiene norma y variación \(O(L^{-1})\), y se deriva una de ellas en la convolución. Al volver a \(q'\) y luego a \(m'\), e incluir \(g_n\), la densidad tiene tamaño \(O(Q/(ML^5\varphi(R)))\) y constante Lipschitz \(O(Q/(M^2L^5\varphi(R)))\). Los dos núcleos tienen la misma masa. La integración por partes da, en las unidades de la densidad multiplicada por \(M\), el error
\[
\frac{\log(2H_0)}{H_0}
+\sum_{e}\min\!\left(1,\frac{M}{H_0|m(k)-e|}\right)
\]
por los extremos \(e\) del intervalo en \(m'\). En la progresión de paso \(t\), cada extremo alineado cuesta a lo sumo una unidad y las demás distancias crecen como \(jt\). Sumando con la normalización anterior, el continuo cuesta
\[
\ll_{K} MW^2L^C
\left(\frac{\log(2H_0)}{H_0}+\frac{N}{MQ}\right).
\]
Así se cierra la banda entre \(H_0\) y el corte anunciado. Debajo de \(H_0\) se aplica la banda logarítmica ya auditada. El promedio usado en (2) es sobre el origen de un intervalo del producto marcado, y (5) lo transfiere para cada \(N\) fijo con \(X_{n,t}\) intacto.

## Límite de la proyección módulo \(n\)

La segunda transferencia anterior admite incluso la malla de la escala de \(K_t\). En una pieza \(Q\), se toma \(H\asymp\max_t K_t\ll N^{.3558}\) en (2)–(3). La razón \(H/K_t\) en (5) sigue acotada. La frecuencia única de Nyquist cuando \(K_t\) es par se integra por partes y cuesta \(O(K_t^{-1})\) en las unidades del continuo. La barrera en esa escala está en **(4)**.

Se ve en la varianza exacta. Para \(r=1\), tome celdas de longitud \(\le W/3\) y escriba \(a_q=\omega(q)\) para los módulos auténticos de una celda. Cada clase \(b\bmod n\) contiene a lo sumo un \(q\), y todos son unidades. Por ortogonalidad,
\[
\sum_{b\ne0}\left|
\sum_q a_q\left(\mathbf1_{q\equiv b\bmod n}-\frac1{n-1}\right)
\right|^2
=\sum_q a_q^2-\frac{(\sum_q a_q)^2}{n-1}
\ge \tfrac12\sum_q a_q^2 .
\]
La última desigualdad usa que la celda contiene a lo sumo \(n/3+1\) enteros. En una caja auténtica de cinco intervalos primos de longitud proporcional a sus escalas, el teorema de los números primos da, para alguna pieza \(Q\), \(\sum_{q\asymp Q}a_q^2\gg Q/L^5\). Sumando en \(n\) y en las celdas, la varianza es \(\gg WQ/L^6\). Por tanto la norma cuadrática de la discrepancia de clases, por sí sola, solo puede dar una potencia logarítmica fija a la escala del período.

El insumo pendiente para las frecuencias restantes es una cota **firmada** de esa discrepancia de clase convolucionada con el núcleo de la banda, contra \(X_{n,t}(k)\), de tamaño \(O_{A,K}(MW^2L^{-A})\). El modelo del producto marcado ya se controla después de la proyección de clase. Queda por justificar esa proyección en correlación con la segunda pata prima y su \(\Xi\) en la banda final. El residual completo \(E_3\) sigue abierto.