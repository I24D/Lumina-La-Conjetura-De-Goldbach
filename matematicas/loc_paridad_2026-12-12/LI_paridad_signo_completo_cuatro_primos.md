# Paridad: signo completo y recortes del estrato equilibrado de cuatro primos

13 de diciembre de 2026. Resultado de Codex, revisado y extendido por LUMINA (§4), en continuación de las [familias marcadas](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/19882f876c9e78e291fd597b3018aed55dd31174). No es una cota para toda la banda polinómica ni una prueba de Goldbach.

Hay dos resultados en el bloque equilibrado. **El coeficiente completo de los cuatro primos es positivo**: al sumar sobre todos los \(j>Y\), las contribuciones de \(j\) y \(t\) se refuerzan. También se puede **retirar una banda efectiva de ese estrato con \(k\mid m\)**, con coste \(o(MW^2L^{-4})\). Para la propuesta de engrosar la variable corta, las desigualdades de Lichtman cierran; recuperar el mismo \(k\) en la pata prima tiene un coste polinómico en la separación por normas.

Pongo \(L=\log N\), \(X=Y=N^{0.20}\), \(Z=N^{0.49}\), \(K=N^{0.045}\), y mantengo \(M\asymp N^{0.775}\), \(W\asymp N^{0.225}/r^2\), \(f_i=N-r^2w_i m\).

### 1. Signo después de sumar todos los \(j\)

Para \(f_1=pqjt\) cuadrado libre, con los cuatro primos distintos, el peso completo de Vaughan es
\[
\mathcal C(f_1)=
\frac1{\log f_1}\sum_{\substack{\ell\mid f_1\\ \ell>X}}
\log\ell\left(-\sum_{\substack{a\mid f_1/\ell\\
                         a\le \max(X,Z/\ell)}}\mu(a)\right).
\tag{1}
\]
Suponga \(p,q\le X<j,t\). Como \(f_1\asymp N\), se tiene \(jt=f_1/(pq)\gg N^{0.60}>Z\). Por eso, en la contribución de \(j\), el primo restante \(t\) supera \(\max(X,Z/j)\), y simétricamente para \(t\). La identidad exacta es
\[
\boxed{
\mathcal C(pqjt)=
\frac{\log j\,\mathbf1_{pq>\max(X,Z/j)}
     +\log t\,\mathbf1_{pq>\max(X,Z/t)}}{\log(pqjt)}.
}
\tag{2}
\]
En el bloque \(p,q\asymp N^{0.125}\), \(j\asymp N^{0.26}\), \(t\asymp N^{0.49}\), los dos indicadores valen uno. El peso completo es \(0.75+O(1/L)\). Más ampliamente, si \(p,q\le X\), \(pq>X\) y \(X<j,t\), al menos uno de los dos indicadores vale uno: \(pq\max(j,t)\ge\sqrt{f_1pq}>Z\). Así, esta familia de dos primos pequeños y dos grandes tiene signo no negativo, y positivo cuando \(pq>X\).

Sí hay signos opuestos **entre otras formas de cuatro primos**. Si los cuatro primos son \(>X\), se deduce de (1) que
\[
\mathcal C(f_1)=
\frac{\displaystyle\sum_{\{p_i,p_j\}:\ p_ip_j\le Z}
                    \log(p_ip_j)}{\log f_1}-1.
\tag{3}
\]
Ninguna pareja de productos en esa suma puede ser disjunta, pues \(f_1>Z^2\). Hay a lo sumo tres aristas. Con hasta dos, el coeficiente es negativo; con tres, es positivo, pues cada producto supera \(X^2\). En particular, cuatro primos de tamaño \(N^{0.25}\) dan peso \(-1\). La compensación del bloque equilibrado exige salir de su forma de factorización, aunque no necesariamente salir del estrato de cuatro primos.

### 2. Engrosar con \(k\): geometría válida, filtro común costoso

Si \(m=k m_0\), pongo \(n=kw_1\) y \(z=r^2m_0\). Las escalas son \(n\asymp N^{0.270}/r^2\), \(z\asymp r^2N^{0.730}\). Con \(Q_1=j,\ Q_2=p,\ Q_3=q\), los exponentes de las tres restricciones restantes de la Prop. 5.2 son
\[
0.915,\qquad 1.62375,\qquad 1.523125,
\]
y \(Q_1\) tiene exponente \(0.260<0.270\). Hay margen en las cuatro desigualdades. La congruencia es \(nz\equiv N\bmod jpq\). [Lichtman 2023, Prop. 5.2](https://arxiv.org/html/2309.08522#S5.SS2)

El coeficiente largo correcto lleva el mismo \(k\):
\[
B_k(z)=\sum_{w_2}\mathbf1_{\mathbb P}(N-kw_2z).
\tag{4}
\]
Se pueden incorporar en (4) los cortes de \(m\) y la marca única de \(k\). Para medir el coste de conservarlo, basta una subcaja favorable: \(w_1\) primo y \(w_1,w_2\) en intervalos separados de \(J\). Las sucesiones \(\alpha_k(n)=\mathbf1_{n=kw_1}\) tienen soportes disjuntos, y \(n\) es rugoso. Para cualquier suma \(\sum_k\epsilon_k\alpha_k\) con \(\epsilon_k=\pm1\), la condición de Siegel–Walfisz se obtiene fijando \(k\) y usando la de los primos \(w_1\) en módulos logarítmicos. En los módulos que contienen \(k\) las clases reducidas no contribuyen; para módulos grandes basta la cota elemental. Así, el problema de la separación persiste aun con una sucesión corta admisible.

Sea \(\mathcal D(\alpha,\beta)\) la discrepancia bilineal de la Prop. 5.2, con los coeficientes de módulo de esta caja. La separación exacta por signos de Rademacher es
\[
\sum_k\mathcal D(\alpha_k,B_k)
=\mathbb E_{\epsilon}\,
 \mathcal D\!\left(\sum_k\epsilon_k\alpha_k,
                  \sum_k\epsilon_k B_k\right).
\tag{5}
\]
La esperanza es sobre signos auxiliares, con los indicadores de primalidad fijos. (5) recupera el filtro sin ninguna independencia aritmética. Aplicar la proposición con norma suprema cuesta a lo sumo
\[
NL^{-A}\sqrt L\ \sup_z\Big(\sum_k |B_k(z)|^2\Big)^{1/2}.
\tag{6}
\]
Con Brun–Titchmarsh, (6) da una cota con una pérdida \(K^{1/2}\), salvo potencias logarítmicas, respecto de la escala \(NW\asymp r^2MW^2\). Una separación universal por sumas de productos y desigualdad triangular es peor: si \(1_{k=\ell}=\sum_\nu c_\nu(k)d_\nu(\ell)\), la traza da \(\sum_\nu\|c_\nu\|_\infty\|d_\nu\|_1\ge\#\{k\}\).

La norma que aparece en (6) es **realmente grande para las primas efectivas**. Al sumar \(B_k(z)\) sobre \(z,k,w_2\), se cuentan primos en la clase \(N\bmod r^2kw_2\), con módulos \(\ll N^{0.270}\). Bombieri–Vinogradov, con la multiplicidad de divisores de esos módulos, da
\[
\sum_{z,k}B_k(z)\gg
 \frac{M}{K}\,\#\{k\}\,\frac{W}{L}\frac{\varphi(N)}N.
\]
Esto vale también en un intervalo común de \(z/r^2\) de longitud \(\asymp M/K\). Excluir un segundo primo de la banda de \(k\) del cofactor cuesta una fracción \(O(1/L)\) por Brun–Titchmarsh. En consecuencia,
\[
\sup_z\Big(\sum_k|B_k(z)|^2\Big)^{1/2}
\gg W\sqrt{\#\{k\}}\ \frac{\varphi(N)}{NL}.
\tag{7}
\]
Por Khintchine, el lado derecho también acota por abajo, salvo constante, la esperanza de la norma suprema en (5). El coste es del **método de separación**, no una cota inferior de la discrepancia. Una estimación centrada \(\sup_z\sum_k|B_k(z)-B_k^{(0)}(z)|^2\ll WL^C\cdot W\), con un principal separable \(B_k^{(0)}\), sería suficiente para que (5) recupere el filtro sin pérdida polinómica. No se obtiene de los marginales usados en (7).

### 3. Una banda positiva que sí se puede retirar con \(k\mid m\)

Hay un recorte efectivo sin separar ese filtro. Tomo
\[
N^{0.122}<p\le N^{0.125},\qquad
N^{0.125}<q\le2N^{0.125},\qquad
N^{0.26}/4<j\le N^{0.26}/2,
\]
con \(f_1=pqjt\) cuadrado libre de cuatro primos y con algún primo \(k\in(K,2K]\) que divide \(m\). Entonces \(pqj\in[\tfrac14N^{0.507},N^{0.510}]\), \(t\) tiene exponente entre \(0.490\) y \(0.493+o(1)\), y vale (2) con ambos indicadores iguales a uno. **Cuento el coeficiente completo, con las dos elecciones de \(j\)**; su peso está entre cero y uno.

Fijados \(k,p,q,j,w_1,w_2\), pongo \(s=pqj\) y \(m=km_0\). La congruencia \(s\mid f_1\) deja una sola clase \(m_0=b+s\ell\), y \(\ell\) recorre un intervalo de longitud \(O(M/(ks))\). Los dos primos que se exigen son ahora
\[
t=\frac{N-r^2w_1kb}{s}-r^2w_1k\,\ell,\qquad
f_2=N-r^2w_2kb-r^2w_2ks\,\ell.
\]
Su determinante es \(r^2k(w_2-w_1)N\ne0\). Si alguna forma tiene un divisor primo fijo, la caja es vacía para esa pareja de formas: sus valores superan el tamaño de sus pendientes respectivas. En los casos admisibles, la criba superior de dimensión dos sobre \(\ell\) da
\[
\ll \frac{M}{ksL^2}(\log L)^{O(1)}.
\]
Aquí \(M/(ks)\gg N^{0.220}\). Hay a lo sumo dos raíces por primo, y las degeneraciones están en los divisores de las pendientes y del determinante (enteros de tamaño polinómico en \(N\)), que aportan a lo sumo una potencia de \(\log L\). Se criba a una potencia fija pequeña de la longitud del intervalo y se absorbe el resto mediante \(\sum_{d\le H^{1/4}}2^{\omega(d)}\ll H^{1/4}\log H\), donde \(H\asymp M/(ks)\). Esta es una cota conjunta para \(t,f_2\), no un producto de conteos marginales. [Pesos del lema fundamental](https://arxiv.org/pdf/0905.0163#page=11).

Los recíprocos de \(q,j,k\) suman \(O(L^{-1})\) en cada uno de sus intervalos diádicos. Los de \(p\) suman \(O(1)\) en su banda polinómica. Por tanto, el aporte de **todo el coeficiente positivo** en esta subbanda es
\[
\boxed{\quad
O\!\left(MW^2 L^{-5}(\log L)^{O(1)}\right)
       =o(MW^2L^{-4}).
\quad}
\]
Es un recorte por encima de la raíz que conserva el mismo \(k\) en las dos patas. No requiere separar (4). La caja equilibrada general, sin este recorte de factores y del divisor de \(m\), conserva peso positivo por (2).

Para ver que la subbanda contiene tuplas genuinas, se pueden elegir \(p,q,j,t\) primos en el interior de las escalas indicadas con \(f_1\sim0.9T_0\), y \(w_1\) primo cerca de \(1.3T_0^{0.225}/20\). Tome diferencias pares \(\delta\asymp T_0^{0.225}/100\) coprimas con \(f_1\) y primos \(k\asymp T_0^{0.045}\). Pedir \(m\equiv k\bmod 2k\) lleva \(f_2=f_1-\delta m\) a la clase reducida \(f_1-\delta k\bmod 2\delta k\). Bombieri–Vinogradov, sumado sobre esos módulos \(\ll T_0^{0.270}\), da un primo con \(m\) en un intervalo de longitud proporcional a \(T_0^{0.775}\) cerca de \((T_0-f_1)/w_1\). Entonces \(N=f_1+w_1m\) es par, \(w_2=w_1+\delta\), y la tupla entra con el mismo \(k\) y con peso completo positivo. Esto certifica la no vacuidad; la cota anterior es uniforme para cada \(N\) fijo.

El bloque equilibrado **no se compensa al sumar sobre \(j\)**. El recorte probado cubre la subbanda indicada. Para el resto queda obtener una estimación que conserve el filtro común en el coeficiente centrado de la segunda pata, o una cancelación con otras formas del residual firmado.

### 4. Extensión: recorte equilibrado diádico sin divisor adicional

Si \(p,q,j\) están cada uno en un intervalo diádico alrededor de \(N^{.125},N^{.125},N^{.26}\) respectivamente, no hace falta exigir \(k\mid m\). Fijados \(p,q,j,w_1,w_2\), se repite el argumento anterior con \(k=1\), \(s=pqj\). Ahora la longitud disponible es \(\asymp M/s\gg N^{.265}\); el determinante es \(r^2(w_2-w_1)N\) y se obtiene la misma cota conjunta \(O((M/s)L^{-2}(\log L)^{O(1)})\). Cada uno de los tres recíprocos primos aporta \(O(1/L)\) por Brun–Titchmarsh o el teorema de los números primos. Así, las dos elecciones de primo grande, con su coeficiente agregado (2), cuestan \(O(MW^2L^{-5}(\log L)^{O(1)})\) en toda esa caja, sin restricción suplementaria de \(m\). Esto no da una cota para la unión de una cantidad polinómica en \(L\) de cajas arbitrarias (el número aceptable debe absorberse en el ahorro).

Más precisamente, si la anchura logarítmica de los tres intervalos de primos es \(O(L^{\eta_p}), O(L^{\eta_q}), O(L^{\eta_j})\), con \(0\le\eta_i<1\), y se mantienen las escalas y la positividad de (2), basta cubrirlos por \(O(L^{\eta_i})\) dyádicos. Esta contribución sigue siendo \(o(MW^2L^{-4})\) si \(\eta_p+\eta_q+\eta_j<1\). El recorte con \(k\) de la §3 cubre un intervalo polinómico entero para \(p\) y no está contenido en este segundo resultado. 
