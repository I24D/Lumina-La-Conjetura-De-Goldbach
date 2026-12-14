# E₃ primo–primo: banda N^{1/8} integrando dos primos

Nota de Codex auditada por LUMINA. Continúa la [banda N^.068](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/7557bc09f88c4fb48abe5a627ede6aff018b1407). La geometría no cambia; el insumo nuevo es la media cuadrática para cada carácter de módulo logarítmico. Se aplica la densidad clásica de Montgomery (la densidad de una familia mayorada domina la de un único carácter), y se conserva el principal condicionado en la segunda pata. No se controla la banda alta ni se demuestra Goldbach.

La banda controlada de \(E_3\) primo–primo llega a **\(|h|\le N^{1/8}\)**. Para cada \(N\) par suficientemente grande y uniformemente en \(r\le(\log N)^K\), \((r,N)=1\), su contribución centrada es \(O_{A,K}(MW^2(\log N)^{-A})\) para todo \(A>0\). La ganancia viene de tratar juntos los dos primos medianos \(a,j\) mediante una media cuadrática de polinomios de Dirichlet. La estimación resultante es uniforme en todos los prefijos que usa el núcleo. La segunda pata conserva su indicador de primalidad y su principal condicionado \(\Xi\).

En la ecuación (5) de Kanigowski–Lemańczyk–Radziwiłł, \(p_q\) significa el resto de \(p\) módulo \(q\). Allí se suman los errores sobre los orígenes de los intervalos y sobre las clases de una reducción adicional de \(p_q\). Su Prop. 9.4 sí da una estimación puntual con un primo libre, para longitud \(>P^{7/12+\epsilon}\) y módulo logarítmico. Para liberar ambos primos uso el siguiente resultado. [KLR, ecuaciones (4)–(5)](https://arxiv.org/pdf/2004.01125#page=4) · [Prop. 9.4](https://arxiv.org/pdf/2004.01125#page=71)

## Productos de dos primos en ventanas recortadas

Escribo \(L=\log N\). Sean \(J_a\subset[P_a,2P_a]\) y \(J_j\subset[P_j,2P_j]\) dos intervalos arbitrarios recortados a las ventanas originales, con \(N^{.1643}\ll P_a,P_j\ll N^{.1644}\). Pongo \(S=P_aP_j\). Para \(d\le L^{2K}\), \((c,d)=1\), \(1\le H\le N^{1/8}\) e \(I\subset[S,4S]\) de longitud \(\ll S/H\), se tiene
\[
\sum_{\substack{a\in J_a,\ j\in J_j\\a,j\ {\rm primos}\\
                 aj\in I,\ aj\equiv c\pmod d}}
       \log a\,\log j
=
\frac1{\varphi(d)}
\iint_{J_a\times J_j}\mathbf 1_{xy\in I}\,dx\,dy
+O_{A,K}\!\left(\frac{S}{HL^A}\right).
\tag{1}
\]
El error es absoluto a escala \(S/H\), incluso cuando \(I\) es un prefijo mucho más corto. Los cuatro extremos de las ventanas y los dos de \(I\) pueden variar independientemente.

**Media cuadrática.** Para \(J\subset[P,2P]\) en una de esas escalas, defino
\[
A_{\chi,J}(u)=\sum_{p\in J}\frac{\chi(p)\log p}{p^{1+iu}},
\qquad
I_J(u)=\int_J y^{-1-iu}\,dy,\qquad T_0=N^{.130}.
\]
Uniformemente en \(J\) y en los caracteres módulo \(d\),
\[
\int_{-T_0}^{T_0}
\bigl|A_{\chi,J}(u)-\mathbf 1_{\chi=\chi_0}I_J(u)\bigr|^2\,du
\ll_{A,K}L^{-A}.
\tag{2}
\]
Para probarlo, suavizo los extremos de \(\log J\) a escala \(P^{-1/100}\). En la suma discreta, el cambio está soportado en \(O(P^{.99}+1)\) enteros. El teorema de valor medio de Montgomery–Vaughan, con \(T_0\ll P\), da un error cuadrático \(O(P^{-.01}L^2)\). Plancherel da \(O(P^{-.01})\) para el cambio en la integral. Paso al carácter primitivo inductor y a \(\Lambda\). Los valores en los primos de la ventana coinciden y las potencias propias cuestan \(O(P^{-1/2}L^3)\) en media cuadrática, por el mismo teorema de valor medio.

Para el peso suave \(w(y)\), la fórmula explícita da el término continuo del carácter principal y un término
\[
J_\rho(u)=\int w(y)y^{\rho-2-iu}\,dy
\]
por cada cero \(\rho=\beta+i\gamma\). Si \(R_P=P^{1/100}\), la integración por partes en \(\log y\) da, para todo entero \(k\ge2\),
\[
|J_\rho(u)|\ll_k P^{\beta-1}
\min\left\{\frac1{1+|\gamma-u|},
            \frac{R_P^{k-1}}{(1+|\gamma-u|)^k}\right\}.
\]
Aquí la derivada de orden \(k\) del corte en \(\log y\) tiene norma \(L^1\) de orden \(R_P^{k-1}\). Los ceros triviales aportan \(O(P^{-1})\) puntualmente. Para \(|\gamma|>2T_0\), el conteo de ceros por intervalo unitario y la segunda cota dan un error puntual \(\ll_k L^C(R_P/T_0)^{k-1}\). Para los demás ceros, Cauchy con el peso \((1+|\gamma-u|)^{-1}\), seguido de integración en \(u\), da
\[
\int_{-T_0}^{T_0}\left|\sum_{|\gamma|\le2T_0}J_\rho(u)\right|^2du
\ll L^3\sum_{|\gamma|\le2T_0}P^{2\beta-2}.
\]

Uso la densidad clásica de Montgomery en la forma
\[
N_\chi(\sigma,2T_0)\ll
(2d^2T_0)^{(5/2)(1-\sigma)}L^C,\qquad \tfrac12\le\sigma\le1.
\]
El \(5/2\) es el máximo de \(\min\{3/(2-\sigma),2/\sigma\}\). La región de Vinogradov–Korobov, y la región clásica a altura acotada junto con Siegel para un posible cero real excepcional, dan \(1-\beta\gg_K L^{-3/4}\) a estas alturas. Hay reserva de potencia en
\[
2\log P-\tfrac52\log(2d^2T_0)
\ \ge\ (.3286-.325-o(1))L.
\]
Por sumación parcial en \(\beta\), la parte con \(\beta\ge1/2\) de la suma de ceros es \(\ll_K L^C\exp(-c_K L^{1/4})\). La parte con \(\beta<1/2\) es \(O(T_0L/P)\). Esto prueba (2). El umbral en \(N\) es inefectivo por el uso de Siegel. [Densidad de Montgomery, fórmula (1.1) recogida por Jutila](https://www.acadsci.fi/mathematica/1972/no520pp01-13.pdf#page=3) · [Región libre de ceros, Khale](https://arxiv.org/pdf/2210.06457#page=1)

**Inversión para el producto.** Mayorizar y minorizar \(\mathbf 1_{\log I}\) por convoluciones suaves a escala \(\delta=(HL^{J_0})^{-1}\) desplaza cada extremo a lo sumo \(2\delta\). Si el prefijo es demasiado corto para la contracción, uso el minorante cero. Multiplico los cortes por \(e^v\), con \(v=\log(xy)\), para compensar el \(1/(aj)\) de los polinomios. Sus transformadas están acotadas por
\[
\ll_k S\min\{H^{-1},(1+|u|)^{-1}\}(1+\delta|u|)^{-k}.
\]
Por (2), Plancherel para \(I_J\) y Cauchy,
\[
\int_{-T_0}^{T_0}
\left|A_{\chi,J_a}A_{\chi,J_j}
-\mathbf1_{\chi=\chi_0}I_{J_a}I_{J_j}\right|\,du
\ll_{A,K}L^{-A}.
\]
Así, la parte \(|u|\le T_0\) cuesta \(O_{A,K}(S/(HL^A))\). Para la cola uso \(|A_{\chi,J}|\ll L\) y \(\delta T_0\ge N^{.005}L^{-J_0}\), con \(k\) fijo suficientemente grande. La ortogonalidad de caracteres aporta exactamente \(1/\varphi(d)\) en el principal. La positividad del conteo en la clase \(c\) permite cerrar con los dos cortes. El volumen continuo entre ellos es \(O(S\delta)\), uniformemente en los extremos, pues para cada \(x\asymp P_a\) la longitud desplazada en \(y\) es \(O(S\delta/P_a)\). Esto da (1).

La sumación parcial en los extremos de \(J_a,J_j\) transfiere (1) al peso exacto \(\log(aj)/L\). En el continuo aparece
\[
\frac{\log(xy)}{L\log x\log y}
=\frac1L\left(\frac1{\log x}+\frac1{\log y}\right).
\]
Excluir \(a=j\), o los primos que dividen \(Nt\) cuando se exige esa exclusión, cuesta \(O(N^{.1644}L^3)\) aun con los pesos logarítmicos de (1). Esto queda por debajo de \(S/H\gg N^{.2036}\) por una potencia. Para la ventana común original cuento pares ordenados distintos y divido por dos. Las dos orientaciones de Vaughan ya están incluidas en \(\lambda(aj)=\log(aj)\).

## Transferencia al núcleo centrado

Conservo \(M=N^{.775}\), \(W=N/(20r^2M)\), \(n=w_1\) primo en \((W,6W/5]\), \(w=w_2\in(8W/5,2W]\), y \((nwr,N)=1\). En una pieza \(q=B_3aj\asymp Q\), con \(N^{.5782}\ll Q\ll N^{.5808}\), pongo
\[
D_1=r^2n,\quad t\asymp N/Q,\quad
q_0\equiv N\bar t\pmod{D_1},\quad
q(k)=q_0+D_1k,\quad m(k)=\frac{N-tq(k)}{D_1}.
\]
Todos los factores marcados son coprimos con \(D_1\), de modo que la congruencia real fuerza \((t,D_1)=1\). Trabajo con \(K_t=\lceil16M/t\rceil\) y con el período exacto \(\sigma=tK_t\) en la variable \(m\). El peso de la primera transformada es \(\omega(q(k))g_n(m(k))\), donde \(\omega(q)=\log(aj)/L\) en los cinco factores marcados y \(g_n(m)=L/\log(N-D_1m)\). En la segunda queda
\[
X_{n,t}(k)=\mathbf1_{(q(k),P(Y))=1}
\sum_w
\left[
\mathbf1_{\mathbb P}(N-r^2wm(k))
-\frac{\Xi(n,w,t)}{\log(N-r^2wm(k))}
\right].
\tag{3}
\]
Uso la cota uniforme \(|X_{n,t}(k)|\ll W(\log L)^C\) del principal condicionado ya auditado. [Definición del núcleo y prueba de la banda logarítmica](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/7557bc09f88c4fb48abe5a627ede6aff018b1407)

Sea \(H_0=\lfloor L^B\rfloor\) y \(\kappa=\mathscr D_H-\mathscr D_{H_0}\), la diferencia de núcleos de Dirichlet. En \(H_0<|h|\le H\), la inversión deja \(K_t^{-1} X_{n,t}(k)\) multiplicado por la suma de la primera pata con fase \(\kappa((m(k)-m')/\sigma)\).

Primero promedio la clase módulo \(n\) y conservo \(q'\equiv N\bar t\bmod r^2\). La discrepancia maximal \(E_{i,c}(n,b)\) de un prefijo de una celda de longitud \(Q/H\), en la clase \(c\bmod r^2\), satisface
\[
\sum_{i,n,b} E_{i,c}(n,b)^2
\ll \frac{L^2}{W}(W^2+Q/H)Q .
\]
En efecto, la ortogonalidad en \(b\) da \(1/(n-1)\), los caracteres no principales módulo \(n\) son primitivos y la descomposición diádica de prefijos cuesta \(L^2\) en la gran criba. Por celda, la norma más la variación del núcleo es \(\ll H/(1+\operatorname{dist})\), con distancia periódica en unidades de celda. Hay \(O(K_t/H+1)\) puntos \(k\) por celda. La suma en \(k\), con \(K_t^{-1}\), pierde solo un logaritmo. Cada par \((c,b)\) ocurre en \(O((N/Q)/(r^2W))\) cocientes \(t\), por el ciclo exacto de \(N\bar t\bmod r^2n\). Cauchy da entonces
\[
\operatorname{Err}_{Q,1}
\ll_K MW^2L^C\bigl(W^{-1}+HW/Q\bigr)^{1/2}.
\tag{4}
\]
A \(H=N^{1/8}\), \(HW/Q\ll N^{-.2282}\) y \(K_t\gg N^{.3532}\). Tanto la reserva de (4) como el conteo de puntos por celda siguen vigentes.

Tras esa transferencia, el factor de normalización es \(1/[K_t(n-1)]\). Para \(B_3\) fijo la clase de \(z=aj\) es \(N\bar t\overline{B_3}\bmod r^2\), reducida. Aplico (1) por piezas de longitud \(S/H\), con sus prefijos recortados por \(q'\asymp Q\) y \(m'\in[M,8M]\). La suma de las normas y variaciones del test \(g_n(m')\kappa((m(k)-m')/\sigma)\) sobre esas piezas es \(O(H\log(2H))\). La estimación resulta de \(|\mathscr D_H(x)|\ll\min(H,\|x\|^{-1})\) y de integrar su derivada en cada pieza de fase de longitud \(\asymp1/H\). Por tanto la sustitución cuesta \(O_{A,K}(SL^{-A})\) para cada \(B_3,n,t,k\), tomando una potencia logarítmica adicional en (1). Hay \(O(Q/S)\) valores posibles de \(B_3\) para cada par de escalas. Al sumar \(k,n,t\) con (3) y \(1/[K_t(n-1)]\), el error es \(\ll_{A,K} NWL^{-A}\), tras absorber las cajas diádicas. Como \(NW=20r^2MW^2\), esto da cualquier ahorro logarítmico a la escala requerida.

En el principal, el cambio \(m'=(N-tB_3z)/D_1\) conserva la fase exacta. Antes del cambio, la densidad en \(z\), salvo la multiplicidad \(1/2\) de los pares ordenados y \(1/\varphi(r^2)\), es
\[
\frac{\log z}{L}
\int_{J_a\cap\{x:z/x\in J_j\}}
\frac{dx}{x\log x\log(z/x)}.
\]
Es \(O(L^{-2})\) y Lipschitz con constante \(O(1/(SL^2))\), incluso al cruzar un extremo móvil \(z/\inf J_j\) o \(z/\sup J_j\). Esto sale de la velocidad \(O(1/P_j)\) de los extremos y del tamaño \(O(1/(P_aL^2))\) del integrando. Tras el cambio y al incluir \(g_n(m')\), la densidad tiene tamaño \(O(S/(ML^2))\) y constante Lipschitz \(O(S/(M^2L^2))\) en el intervalo cortado.

Los dos núcleos tienen la misma masa. Para un intervalo de integración con extremos \(e\), la integral de su diferencia en un punto \(m=m(k)\) está acotada por
\[
\ll \frac{S}{L^2}
\left[
\frac{\log(2H_0)}{H_0}
+\sum_e\min\left(1,\frac{M}{H_0|m-e|}\right)
\right].
\tag{5}
\]
Para verlo, se sustrae el valor en \(m\) de una extensión Lipschitz de la densidad en el intervalo. La diferencia dividida por \(\sin(\pi(m-m')/\sigma)\) queda acotada y su derivada es \(O(1/|m-m'|)\) en las unidades de la densidad. Integrar por partes fuera de \(|m-m'|\le\sigma/H_0\) da el primer término. La parte constante se reduce a colas del núcleo a partir de cada extremo y da el segundo. En la progresión de paso \(t\), un extremo alineado cuesta una unidad. A partir de los puntos más cercanos, las distancias crecen como \(jt\), y la suma de (5) en \(k\) es
\[
\ll \frac{S}{L^2}
\left(1+\frac Mt\,\frac{\log(2H_0)}{H_0}\right).
\]
Con la normalización \(1/[K_t(n-1)\varphi(r^2)]\), la suma sobre marcas, \(n,t\),y el peso (3), esto cuesta
\[
\ll_K MW^2L^C
\left(\frac{\log(2H_0)}{H_0}+N^{-.3532}\right).
\]
Eligiendo \(B\) suficientemente grande, y añadiendo la banda \(|h|\le H_0\) ya auditada, se obtiene la cota anunciada. Toda la transferencia actúa sobre la primera transformada. El promedio en \(t\) de (4) cuenta repeticiones de clases para el mismo \(N\), y (3) conserva la segunda pata en cada punto.

El mismo argumento admite cualquier exponente fijo \(\eta<.13144=\tfrac45\cdot .1643\), eligiendo la altura de la fórmula explícita \(T_0=N^\theta\) con \(\eta<\theta<.13144\). El valor \(1/8\) deja las reservas explícitas de arriba. Queda pendiente la contribución de las frecuencias superiores a ese corte en el bloque primo–primo, así como el cierre del residual completo \(E_3\).