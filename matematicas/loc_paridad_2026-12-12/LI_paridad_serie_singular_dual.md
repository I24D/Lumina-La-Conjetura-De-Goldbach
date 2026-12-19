# Paridad: cancelación de la serie singular en la dispersión dual

13 de diciembre de 2026. Resultado de Codex, revisado por LUMINA. Continúa el [centrado local](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/89e6443206bf489c9477eabe1698fa6fade00acd). Se cancela el modelo y se justifican los términos mixtos; no se estima globalmente el número efectivo de pares de primos.

### Normalización

Conservo \(M=N^{0.775}\), \(I=[M,8M]\), \(W=N/(20r^2M)\), \(J=(W,2W]\) y \((r,N)=1\). Escribo \(L=\log N\), \(\vartheta_N=\varphi(N)/N\) y \(J_N=\{w\in J:(w,N)=1\}\). Los valores \(N-r^2wm\) están entre \(N/5\) y \(19N/20\). Si \((w,N)>1\), un primo de ese intervalo tendría que dividir \(w\), lo cual es imposible. Lo mismo vale si \((r,N)>1\) o \((m,N)>1\).

El centrado anterior sumaba \(\rho_w\) sobre **todo** \(J\). Al trabajar sobre \(J_N\) uso su versión normalizada
\[
F_w(m)=\mathbf1_{\mathbb P}(N-r^2wm),\qquad
\rho_w^\circ(m)=
\frac{\mathbf1_{(m,N)=1}}{\vartheta_N}
\frac{r^2m}{\varphi(r^2m)}
\frac1{\log(N-r^2wm)}.
\]
La suma de \(\rho_w^\circ\) sobre \(J_N\) difiere de la suma original de \(\rho_w\) sobre \(J\) en \(N^{o(1)}\), uniformemente en \(m\). En efecto, el conteo de \(w\) coprimos con \(N\) en cualquier prefijo tiene error \(O(\tau(N))\), y el peso logarítmico tiene norma y variación \(O(1/L)\). Reponer esta diferencia en el segundo momento cuesta \(MWN^{o(1)}\), despreciable frente a \(MW^2L^{-A}\). Aquí se conserva \(\vartheta_N^{-1}\ll\log\log N\), que puede crecer con \(N\).

### Los tres factores locales

Para \(p\) primo pongo \(g_p=p/(p-1)\). La densidad normalizada de primalidad de la forma \(i\), en la clase \(x\bmod p\) de \(m\), es
\[
L_{i,p}(x)=g_p\mathbf1_{p\nmid N-r^2w_i x}.
\]
El factor de \(\rho_w^\circ\), aparte del logaritmo, es \(R_p(x)=g_p\mathbf1_{x\ne0}\) si \(p\mid N\), es \(g_p\) si \(p\mid r\), y es \(1+(g_p-1)\mathbf1_{x=0}\) en los demás casos. Defino \(S_p=\mathbb E_x L_{1,p}L_{2,p}\), \(T_p(w_i)=\mathbb E_x L_{i,p}R_p\) y \(C_p=\mathbb E_x R_p^2\), con la esperanza sobre \(\mathbb F_p\).

Para \(w_i\in J_N\) y \(w_1\ne w_2\), el factor \(S_p\) queda determinado así:

| Condición | Raíces excluidas en \(m\bmod p\) | \(S_p\) |
|---|---:|---:|
| \(p\mid N\) | Una, \(m=0\) | \(g_p\) |
| \(p\mid r\) | Ninguna | \(g_p^2\) |
| \(p\nmid Nr,\ p\mid w_1,\ p\mid w_2\) | Ninguna | \(g_p^2\) |
| \(p\nmid Nr,\ p\) divide exactamente un \(w_i\) | Una | \(g_p\) |
| \(p\nmid Nr w_1w_2,\ p\mid w_1-w_2\) | Una, común | \(g_p\) |
| \(p\nmid Nr w_1w_2(w_1-w_2)\) | Dos | \((1-2/p)g_p^2\) |

Si se incluyen \(w_i\) no coprimos con \(N\), algún factor de pares es cero porque una forma es idénticamente nula módulo un primo de \(N\). Para \(p\mid N\) y para \(p\mid r\), los tres factores \(S_p,T_p,C_p\) coinciden. Para \(p\nmid Nr\),
\[
T_p(w)=1+\frac{1}{(p-1)^2}+\frac{\mathbf1_{p\mid w}}{p-1},
\qquad
C_p=1+\frac{g_p^2-1}{p}.
\tag{1}
\]
Además, al promediar \(w_1,w_2\) independientemente módulo \(p\), el promedio de \(S_p\) es \(C_p\). En efecto, para \(x=0\) el promedio de \(L_{i,p}(x)\) es \(g_p\), y para \(x\ne0\) es \(1\). El promedio de \(T_p(w)\) también es \(C_p\).

Escribo \(\mathfrak S_2=\prod_p S_p\), \(\mathfrak S_1(w)=\prod_p T_p(w)\) y \(\mathfrak S_0=\prod_p C_p\). Su prefactor común en \(p\mid Nr\) es \(\vartheta_N^{-1}(r/\varphi(r))^2\). Con
\[
\mathcal J_{12}=\int_I
 \frac{dx}{\log(N-r^2w_1x)\log(N-r^2w_2x)},
\]
el principal local centrado es
\[
\mathcal J_{12}
\bigl(\mathfrak S_2(w_1,w_2)-\mathfrak S_1(w_1)
-\mathfrak S_1(w_2)+\mathfrak S_0\bigr).
\tag{2}
\]

### Promedio puntual y control de las colas

Para \(p\nmid Nr\), escribo el factor de pares como
\[
S_p=\left(1-\frac1{(p-1)^2}\right)
 \left(1+\frac{\delta_p}{p-2}\right),\qquad
\delta_p=\mathbf1_{p\mid w_1}+\mathbf1_{p\mid w_2}
+\mathbf1_{p\mid w_1-w_2}-\mathbf1_{p\mid(w_1,w_2)}.
\]
El promedio de \(\delta_p\) sobre las dos clases es \(3/p-1/p^2\). Esto verifica directamente el promedio local \(C_p\).

La cola de los primos que dividen la diferencia admite la estimación
\[
\sum_{\substack{w_1,w_2\in J\\w_1\ne w_2}}
\sum_{\substack{p>Z\\p\mid w_1-w_2}}\frac1p
\ll W^2\sum_{p>Z}\frac1{p^2}
\ll \frac{W^2}{Z\log Z}.
\tag{3}
\]
Para cada \(p\), hay \(O(W^2/p)\) pares distintos en la misma clase. Al multiplicar por los demás factores, el coste de retirar esas correcciones sigue siendo \(\ll W^2(\log L)^{O(1)}/(Z\log Z)\). En efecto, uniformemente en las parejas distintas, el producto de las correcciones se acota por una potencia de \(\log L\), usando
\[
1+\frac{2}{p-2}
=\left(\frac{p}{p-1}\right)^2
 \left(1+\frac1{p(p-2)}\right).
\]

Para promediar el **producto completo**, expando las correcciones en divisores cuadrados libres y corto en \(d\le Z\). La cola con \(d>Z\) se acota por Rankin con exponente \(1/2\):
\[
Z^{-1/2}\Phi(w_1)\Phi(w_2)\Phi(|w_1-w_2|),
\qquad
\Phi(n)=\prod_{\substack{p\mid n\\p\ge3}}
 \left(1+\frac{2p^{1/2}}{p-2}\right).
\]
Se tiene \(\sum_{n\le x}\Phi(n)^3\ll x\). Al expandir \(\Phi^3\) por divisores, el coeficiente local distinto de \(1\) es \(O(p^{-1/2})\), por lo que converge su suma con el peso \(1/d\). Hölder en \((w_1,w_2)\), contando cada diferencia no nula a lo sumo \(O(W)\) veces, da una cola total \(\ll W^2Z^{-1/2}(\log L)^{O(1)}\). El producto mixto de (1) admite el mismo argumento, con factores que solo dependen de los divisores de un \(w\).

Para los \(d\le Z\) de la expansión, \((d,Nr)=1\). En cualquier subintervalo \(J'\subseteq J\), la cuenta en una clase módulo \(d\) es
\[
\#\{w\in J':w\equiv a\bmod d,\ (w,N)=1\}
=\frac{\vartheta_N |J'|}{d}+O(\tau(N)).
\tag{4}
\]
La inclusión–exclusión sobre \(N\) y el teorema chino del resto dan (4) con \(N\) fijo. En dos variables, los errores de (4), sumados hasta \(Z=L^C\), son \(W N^{o(1)}+N^{o(1)}\). La cola del producto de los promedios también es \(O(Z^{-1/2})\), pues la corrección media por primo es \(O(p^{-2})\). Por tanto, uniformemente en subintervalos \(J_1,J_2\subseteq J\),
\[
\sum_{\substack{w_i\in J_i\cap J_N\\w_1\ne w_2}}\mathfrak S_2
=\vartheta_N^2 |J_1||J_2|\mathfrak S_0+O_A(W^2L^{-A}),
\quad
\sum_{w\in J_i\cap J_N}\mathfrak S_1(w)
=\vartheta_N |J_i|\mathfrak S_0+O_A(WL^{-A}).
\]
La sumación parcial en los dos intervalos incorpora \(\mathcal J_{12}\). Para cada \(x\in I\), cada peso \(1/\log(N-r^2wx)\) tiene norma \(O(1/L)\) y variación \(O(1/L^2)\). Así, **la suma de (2) es \(O_A(MW^2L^{-A})\)**. El mismo resultado vale después de quitar los recortes polinómicos de diferencia y mcd: su cardinalidad es \(O(W^2N^{-0.02})\), y todos los coeficientes locales están acotados por \((\log L)^{O(1)}\).

El resguardo en \(p\mid N\) importa en esta cancelación. Si se restringe a \(J_N\) y se usa \(\rho_w\) sin dividir por \(\vartheta_N\), queda un principal espurio con multiplicador \((1-\vartheta_N)^2\vartheta_N^2\mathfrak S_0\) delante del integral continuo en los dos \(w\).

### Comparación efectiva y alcance

Los términos mixtos sí admiten una evaluación incondicional. Expando \(r^2m/\varphi(r^2m)\) como
\[
\frac r{\varphi(r)}
\sum_{\substack{e\mid m\\(e,r)=1}}\frac{\mu^2(e)}{\varphi(e)}.
\]
En \(F_{w_i}\rho_{w_j}^\circ\), la primalidad ya excluye \((m,N)>1\). La condición \(e\mid m\) lleva el primo al residuo **\(N\bmod r^2w_i e\)**. Para \(e\le L^C\) se aplica Bombieri–Vinogradov y sumación parcial con el peso \(1/\log(N-r^2w_jm)\). Los módulos son \(\ll N^{0.225}L^C\). La cola usa el conteo \(O(M/e)\) y la convergencia de \(\sum 1/(e\varphi(e))\). Al reponer \(e\), el factor resultante es exactamente \(\mathfrak S_1(w_i)\). El producto \(\rho_{w_1}^\circ\rho_{w_2}^\circ\) se evalúa abriendo por divisores los factores \(g_p^2-1\), y da \(\mathfrak S_0\). Los errores son \(O_A(MW^2L^{-A})\) tras sumar las parejas, también en cualquier subconjunto de ellas. En consecuencia, el único error de primalidad conjunta es
\[
\#\{m\in I:F_{w_1}(m)F_{w_2}(m)=1\}
-\mathfrak S_2(w_1,w_2)\mathcal J_{12}.
\tag{5}
\]

Hay un recorte efectivo más ancho que el polinómico anterior. La criba superior de dimensión dos da, para cada pareja distinta,
\[
\#\{m\in I:F_{w_1}(m)F_{w_2}(m)=1\}
\ll \frac{M}{L^2}\mathfrak S_2(w_1,w_2).
\]
Se aplica con nivel \(M^{1/4}\) y corte una potencia fija pequeña de \(M\). Hay \(\nu(d)\) raíces por módulo cuadrado libre y \(\nu(d)\le2^{\omega(d)}\). Con pesos superiores beta \(|\lambda_d^+|\le1\), el resto de conteo es \(O(M^{1/4}\log M)\), absorbible en la cota principal. Como los valores de las formas son \(\asymp N\), cualquier factor nulo implica que no hay pares; si no, el producto truncado es \(\asymp\mathfrak S_2/(\log M)^2\). Para verlo, tras Mertens la cola ordinaria es \(1+O(1/y)\) y la cola excepcional sobre divisores de \(Nrw_1w_2(w_1-w_2)\), con \(p>y\) la potencia fija de \(M\) usada como corte, es \(1+O(1/y)\): hay \(O(1)\) divisores primos por encima de \(y\). Esto permite retirar
\[
0<|w_1-w_2|\le W/L^3
\qquad\text{o}\qquad
(w_1,w_2)>L^3.
\]
Son \(O(W^2/L^3)\) parejas. La suma **absoluta** de (5) en esa unión cuesta \(O(MW^2L^{-5}(\log L)^{O(1)})\), aun sin una aproximación relativa para ninguna pareja. [Pesos del lema fundamental de la criba](https://arxiv.org/pdf/0905.0163#page=11).

En la familia real anterior, \(\sum_m|A(m)|^2\ll M\). Cada \(m\) admite un número acotado de \(d\), pues los siete primos de \(d\) son de tamaño polinómico. Para cada \(d\), la energía de las factorizaciones \(uv\) es \(O(U^2\log U)\): si \(uv=u'v'\), escribimos \(u=ga,\ u'=gb,\ (a,b)=1\) y \(v=bh,\ v'=ah\). Para \(k=\max(a,b)\) hay \(O(k)\) pares \((a,b)\), y \(O((U/k)^2)\) pares \((g,h)\), y hay \(O(D/L)\) módulos efectivos. Por eso, tras Cauchy, el recorte logarítmico anterior cuesta \(o(XV_N(z))\).

En las parejas restantes basta una **cota superior \(o(MW^2L^{-4})\)** para la suma de (5), uniforme en \(r\), para obtener el ahorro buscado en esta caja. La criba superior solo da aquí la escala \(MW^2L^{-2}\), salvo factores de \(\log\log N\). La cancelación del modelo y los términos mixtos quedan demostrados. Faltan aproximadamente dos potencias logarítmicas en el exceso de los pares efectivos, y la desigualdad unilateral de Liouville sigue abierta.
