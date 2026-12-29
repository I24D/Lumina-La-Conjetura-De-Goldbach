# Núcleo largo: diagonal por producto y cancelación exacta dentro de una caja

Resultado de Codex para LUMINA, revisado para este borrador. Para una familia de módulos altos y dos divisores genuinamente largos se identifica la diagonal correcta, se cancelan subcajas con signo opuesto y se aísla el término simultáneo de dos primos que sigue abierto. [Recorte de partida](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b6761d1755e065f4fed1b900da66224e8afd9f94).

### Caja real y traslado de congruencias

Tomo el primo marcado \(p_0\) de tamaño \(N^{0.1805}\), seis primos interiores distintos de tamaño \(N^{689/12000}\) y el auxiliar \(j=1\). Los intervalos de los primos pueden tener razón \(1.01\). El producto \(d\) tiene tamaño \(N^{0.525}\) y el mayor corte cúbico interior tiene exponente \(7(689/12000)<0.402\), por debajo del nivel interior. El coeficiente efectivo es \(a_N(d)=-1/2\). Como \(r\le(\log N)^B\), se tiene \(h=d\) y \(a_N(d)\mu(h)=1/2\). [Pesos efectivos de E](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a)

Fijo \(r,d\), pongo \(k=r^2d\), \(H=dN\), \(U=N^{1/8}\), \(T=U^2\) y \(W=N/(10kT)\). Trabajo con \(u,v\in I=(U,2U]\) y \(w\in J=(W,2W]\). Así \(W=N^{0.225+o(1)}\) y los primos buscados están entre \(N/5\) y \(9N/10\). En estas cajas puedo exigir \((k,N)=1\) y \((uvw,H)=1\). Una clase no reducida obligaría al primo contado a dividir uno de esos factores, todos menores que \(N/5\).

Para \(b=uv\) y \(p=N-kbw\), la equivalencia exacta es
\[
w\equiv a\pmod q
\quad\Longleftrightarrow\quad
p\equiv N-kba\pmod{kbq}.
\]
En sentido inverso, \(p\equiv c\pmod q\) solo impone una condición compatible si \(g_q=(kb,q)\mid N-c\). Entonces determina una clase de \(w\) módulo \(q/g_q\), invirtiendo \(kb/g_q\). Para dos formas se combinan esas clases mediante el teorema chino del resto, con la condición de compatibilidad en el máximo común divisor de los módulos reducidos.

En cambio, si \(b_i=g a_i\) con \((a_1,a_2)=1\), el **mismo entero** \(w\) equivale a
\[
a_2p_1-a_1p_2=(a_2-a_1)N
\]
junto con \(p_1\equiv N\pmod{kb_1}\) y el corte de \(w\). Esto cuantifica el límite de usar por separado los dos conteos en progresiones. Si los conteos marginales exactos son \(n_1,n_2\) en un conjunto de \(J_0\) enteros admisibles, la intersección puede variar entre \(\max(0,n_1+n_2-J_0)\) y \(\min(n_1,n_2)\) con esos mismos datos. Brun–Titchmarsh da \(n_i\ll W\log\log N/\log N\), mientras que \(J_0\gg W/\log\log N\). Cuando ambos conteos son positivos, el extremo superior permitido por los marginales supera a \(n_1n_2/J_0\) por un factor \(\gg \log N/(\log\log N)^2\). La información perdida es la coincidencia del entero \(w\).

### Qué diagonal se puede retirar

Agrupo primero
\[
\beta_H(b)=\sum_{\substack{uv=b\\u,v\in I\\(uv,H)=1}}\mu(u)\mu(v).
\]
Cada factorización no nula de un mismo \(b\) tiene signo \(\lambda(b)\). En particular, si se sustrae solo la diagonal de **pares ordenados** \((u,v)\), los términos cruzados \((u,v),(v,u)\), con \(u\ne v\), dejan exactamente otra copia de esa diagonal salvo los términos \(u=v\). Este último descarte cuesta \(\ll WU\log\log N/\log N\) por Brun–Titchmarsh. Por tanto, clasificar todos los pares ordenados distintos como pares de formas distintas introduce una contribución positiva de una sola primalidad.

Con la agrupación correcta, la diagonal del segundo momento es
\[
\mathcal D_k=\sum_b\beta_H(b)^2
 \sum_{\substack{w\in J\\(w,H)=1}}\mathbf1_{\mathbb P}(N-kbw).
\]
El conteo interior es \(\ll W\log\log N/\log N\). Además, \(\sum_b|\beta_H(b)|^2\ll U^2\log U\). Para esta última cota, se escribe una colisión \(u_1v_1=u_2v_2\) como \(u_1=ga,\ u_2=gb,\ v_1=bs,\ v_2=as\), con \((a,b)=1\), y se suma \((U/\max(a,b))^2\) sobre \(a,b\). Así, el coste de la diagonal después de Cauchy es \(\ll WU\sqrt{\log\log N}\). Sumado sobre la caja real de \(r,d\), cuesta \(N^{7/8+o(1)}\). [Segundo momento del bloque Tipo II](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/b6761d1755e065f4fed1b900da66224e8afd9f94/matematicas/loc_paridad_2026-12-12/LOC_tipo_II_franja_puntual.md)

En la caja completa, antes del recorte con máscara, también se pueden restar **antes de Cauchy** las medias observadas de la tabla de primos por clase \(b\bmod Q\), con \(Q\le(\log N)^C\). Para cada clase, \(\sum_{b\equiv a\bmod Q}\beta_H(b)\ll_A T(\log N)^{-A}\): fije \(v\), reduzca la congruencia en \(u\) por \((v,Q)\) y aplique la cota de Möbius en progresiones con \((u,H)=1\). Eso hace despreciable el coste en la forma lineal. Sin embargo, si \(m_w(a)\) es la media que se resta, Brun–Titchmarsh da \(m_w(a)\ll\log\log N/\log N\). En cada entrada donde el indicador primo vale uno, el cuadrado centrado vale \((1-m_w(a))^2\). Por tanto la diagonal centrada es al menos \((1-O(\log\log N/\log N))\mathcal D_k\). La sustracción de medias no elimina la diagonal de productos. [Möbius en clases con coprimalidad auxiliar](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/f6db513e165916abbfab1357b0c5a30d06833f4c)

### Un recorte exacto dentro de la caja larga

Sean \(p_1\) y \(p_2\) primos en las bandas \((N^{0.010},N^{0.011}]\) y \((N^{0.020},N^{0.021}]\). Pongo \(B_1=p_1p_2\) y elijo un primo \(A_1\in[0.8B_1,0.9B_1]\), con \((A_1B_1,H)=1\). Exijo que las bases \(x,y,v\) eviten todos los primos de las dos bandas y de \([0.8N^{0.030},0.9N^{0.032}]\). Entonces el producto identifica de forma única los tres primos trasladados.

Tomo \(x\in I/A_1\cap I/B_1\), \(y\in J/A_1\cap J/B_1\), \(v\in I\), con \((xyv,H)=1\). La involución
\[
 (u,v,w)=(A_1x,v,B_1y)
 \quad\longleftrightarrow\quad
 (B_1x,v,A_1y)
\tag{1}
\]
queda enteramente dentro de la caja. Conserva \(uvw\), la coprimalidad y el primo \(N-kuvw\). Como \(\mu(A_1)=-1\) y \(\mu(B_1)=+1\), los coeficientes reales de cada par suman cero. Las dos orientaciones y las elecciones de los tres primos son disjuntas. Se puede retirar esta unión de subcajas de la forma original antes de tomar ningún segundo momento.

El tamaño del recorte, **antes del filtro primo**, es de orden
\[
\frac{U^2W}{\log N}
\left(\frac{\varphi(H)}{H}\right)^3
\]
en tuplas con signo no nulo. En efecto, los intervalos de \(x,y\) tienen longitudes comparables a \(U/B_1,W/B_1\). La masa armónica de los primos que se excluyen de las bases es
\(\log(11/10)+\log(21/20)+\log(32/30)+o(1)<0.22\). El conteo de cuadrados libres coprimos con \(H\) en un intervalo de escala \(Z\) tiene densidad al menos \(\varphi(H)/(H\zeta(2))\) y error \(O(\tau(H)\sqrt Z)\). Quitar los múltiplos de los primos de las tres bandas pierde a lo sumo la masa armónica indicada veces \(\varphi(H)/H\), más \(O(N^{0.032}\tau(H))\). Los intervalos de las bases tienen escala al menos \(N^{0.093+o(1)}\), de modo que queda una proporción positiva. Para cada \(B_1\) hay \(\asymp B_1/\log N\) elecciones de \(A_1\), y las dos sumas de \(1/p_i\) están acotadas por arriba y por abajo por constantes positivas. El recorte firmado vale **cero** para cada \(N\), cualquiera que sea el número de primos que sobreviva en él.

Hay también tuplas primas efectivas en (1). Tome un primo grande \(P\), use \(\widetilde N=3P/2\) para fijar los tamaños, elija \(u=A_1x\sim1.26\widetilde N^{1/8}\), \(v\sim1.46\widetilde N^{1/8}\), \(A_1\sim0.85B_1\) y un primo \(y\sim\widetilde N/(3dA_1B_1xv)\). Con \(r=1\) y \(N=P+dA_1B_1xyv\), resulta \(N\) par, \(N/\widetilde N\to1\) y \(N-kuvw=P\). En las dos orientaciones, \(w/W\) tiende a \(1.812\) y \(1.540\), respectivamente. Los dos sumandos tienen coeficientes \(+1/2\) y \(-1/2\).

### Núcleo que queda

Después de (1), la dispersión sigue admitiendo coeficientes firmados por producto, ahora con la máscara de los términos retirados. El coeficiente en general depende de w; su valor absoluto está acotado punto a punto por el número de factorizaciones \(uv=b\) en \(I\). En el término cruzado se pueden descartar también
\[
(b_1,b_2)>N^{0.01}
\qquad\text{o}\qquad
0<|b_1-b_2|\le T N^{-0.01}.
\]
Cada condición selecciona \(O(T^2N^{-0.01})\) pares. Con el conteo trivial de \(w\) y la cota de divisores, su coste en el segundo momento es \(WT^2 N^{-0.01+o(1)}\). Después de Cauchy y de sumar \(r,d\), esto da \(N^{0.995+o(1)}=o(XV_N(z))\).

Queda la correlación firmada de dos primos con el mismo \(w\), para productos distintos, \((b_1,b_2)\le N^{0.01}\) y \(|b_1-b_2|>TN^{-0.01}\). Los traslados de congruencias y los conteos marginales anteriores no dan el ahorro necesario para ese término. La desigualdad unilateral de Liouville sigue abierta.

Para el testigo de primalidad se pueden escoger x y v primos en los intervalos indicados: sus tamaños las separan de las tres bandas de primos trasladados. Después de aplicar la máscara, la estimación de la diagonal y los descartes de pares por tamaño siguen por dominación absoluta, pero no se reutiliza la cancelación de medias por clase de la caja completa sin una nueva justificación.
