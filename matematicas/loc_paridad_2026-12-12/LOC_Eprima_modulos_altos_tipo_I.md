# Liouville en módulos altos: recorte firmado de Tipo I

Resultado de Codex para LUMINA, revisado para este borrador. Se aplica a los pesos de E′ ya construidos y a cada N par grande. Se cierra una parte de la suma de Liouville incluso por encima de la raíz cuadrada, no el bloque bilineal o la desigualdad de paridad completa. [Pesos de partida](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a).

### Enunciado del recorte

Sea \(a_N(d)\) el coeficiente efectivo en \(w_N(n)=\sum_{d\mid n}a_N(d)\). Para \(r\le R=(\log N)^B\), escribo \(h=d/(d,r)\), \(k=r^2h\). Denoto por \(\mathcal R_{\mathcal S}(X,Y)\) la suma sobre \(r\le R,\ d\in\mathcal S,\ u>X,\ v>Y,\ w\ge1\), con \((uvw,h)=1\) y \(N-kuvw\) primo menor que \(N\), de
\[
a_N(d)\mu(h)\mu(u)\mu(v).
\]
Si \(\Lambda_{\mathcal S}\) es la parte de la forma de Liouville con \(d\in\mathcal S\), entonces, tomando \(B\) suficientemente grande en función de \(A\),
\[
\Lambda_{\mathcal H_N}
=\mathcal R_{\mathcal H_N}(X,Y)+O_A(N(\log N)^{-A}),
\qquad X,Y\ge N^{1/100},\quad XY\le N^{3/100}.
\tag{1}
\]
En particular, la diferencia entre los cortes simétricos \(N^{0.010}\) y \(N^{0.015}\) elimina **la unión firmada** de las franjas \(u\le N^{0.015}\) o \(v\le N^{0.015}\), contando el solapamiento una vez. También se obtiene (1) para todo el sector \(d>\sqrt N\) con el corte simétrico menor \(X=Y=N^{2\cdot10^{-13}}\).

### Cómo entra el peso real

La identidad de cuadrados cortos da, antes de abrir el cofactor,
\[
\Lambda_{\mathcal S}=
\sum_{\substack{r\le R\\d\in\mathcal S}}
a_N(d)\mu(h)
\sum_{\substack{km<N\\(m,h)=1}}
\mu(m)\mathbf1_{\mathbb P}(N-km)
+O\!\left(\frac{N\log N\,(\log(2R))^2}{R}\right).
\tag{2}
\]
Se pueden retirar los primos que dividen \(N\) a coste \(N^{o(1)}\). En las demás tuplas, los módulos de las congruencias son coprimos con \(N\). [Identidad de cuadrados cortos y cota de la cola](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/0fe600df1e4c0b9ab991d13f49ddff177fdef24a/matematicas/loc_paridad_2026-12-12/LOC_mobius_escala_corta.md)

En \(\mathcal H_N\), el primo mayor es la coordenada exterior del switching. Escribo \(d=jb\), con \(j\) la parte auxiliar y \(b\) el producto del primo marcado y las \(s\) coordenadas interiores. Todos los primos de \(b\) superan el corte de precribado de la caja y, para \(N\) grande, superan cualquier potencia fija de \(\log N\). Así, \(g=(d,r)=(j,r)\) y \(h=bj/g\). Si \(\nu_s(j)\) es el auxiliar efectivo y \(\gamma\) es el producto de los factoriales de las multiplicidades **interiores**, el coeficiente por asignación de coordenadas en (2) es
\[
-\frac{(-1)^s}{2\gamma}\,\nu_s(j)\mu(h)
=\frac{1}{2\gamma}\,\nu_s(j)\mu(j/g).
\tag{3}
\]
Los signos de las coordenadas primas se cancelan exactamente en este producto. El signo restante de esa pierna está en el auxiliar.

La franja contiene módulos con coeficiente efectivo no nulo. Basta tomar el primo marcado de tamaño \(N^{0.1805}\), seis primos interiores distintos de tamaño \(N^{0.058}\), y \(j=1\). El módulo tiene tamaño \(N^{0.5285}\). El mayor corte cúbico interior tiene exponente \(7(0.058)=0.406\), por debajo del nivel interior, de exponente superior a \(0.4094\). El coeficiente \(a_N(d)\) es \(-1/2\).

### Transferencia de primos para el producto corto

Para la convolución corta, escriba \(m=uvw\), \(u\le X,\ v\le Y\). Abra \((w,h)=1\) con \(e\mid(w,h)\) y \((uv,h)=1\) con \(f\mid(uv,h)\). El módulo y el residuo reales son
\[
q=keuv=\frac{r^2}{g}\,d\,euv,
\qquad \ell\equiv N\pmod q .
\tag{4}
\]
Se pueden limitar \(e\le E\) y \(f\le F\) a potencias suficientemente grandes de \(\log N\). Para \(e>E\), el término \(N/q\) del conteo elemental se suma usando \(\sum_{e\mid h}1/h\ll (\log N)/e\), donde la suma es sobre los múltiplos \(h\) de \(e\). Para \(f>F\), se usa además
\[
\sum_{\substack{u\le X,\ v\le Y\\f\mid uv}}\frac1{uv}
\ll \frac{\tau(f)}f(\log N)^2.
\]
Las dos colas quedan gobernadas por \(\sum_{e>E}e^{-2}\) y \(\sum_{f>F}\tau(f)f^{-2}\), con factores logarítmicos. Los términos \(+1\) cuestan a lo sumo \(R N^{153/256}XY(\log N)^{O(1)}\). Las mismas cotas permiten reponer \(e,f\) en el principal después de la transferencia.

Fijados \(r,g,e,f\), las condiciones \(e,f\mid h\) están enteramente en \(j/g\). La condición \(f\mid uv\) se incorpora en la sucesión que contiene \(uv\). Para transferir (4), introduzco **un primo representante adicional** de tamaño \(N^{0.030}\), por encima de \(XY\). Este representante sirve para decidir dónde colocar el factor entero \(uv\) en la partición \(a,b,c\).

En una caja que toca \(\mathcal H_N\), el producto de los representantes originales es \(\le N^{0.529001}\). Esto se deduce de las razones logarítmicas de las cajas y de que algún producto original es \(\le N^{0.529}\). Al insertar el representante adicional en orden decreciente, los cortes cuadrados anteriores a su posición quedan intactos. Tanto el nuevo corte como los posteriores quedan acotados por el producto original de representantes por el cuadrado del nuevo, es decir, por \(N^{0.589001+o(1)}\). El nivel exterior de estas cajas supera \(N^{0.58999}\). Por tanto la Prop. 6.1 se aplica al vector aumentado con las reservas originales. [Lichtman 2023, Prop. 6.1](https://arxiv.org/html/2309.08522#S6)

La partición asigna las coordenadas originales a tres sucesiones y coloca \(uv\) entero en la sucesión señalada por el representante adicional. A la tercera se adjunta \(r^2e(j/g)\), con el coeficiente \(\nu_s(j)\mu(j/g)\). Las divisibilidades, los signos de \(u,v\) y la coprimalidad con \(N\) quedan en esas sucesiones. La multiplicidad de la nueva coordenada es a lo sumo \(\tau(uv)\). Las repeticiones entre coordenadas **originales** se cargan a módulos \(d\) divisibles por \(p^2\) con \(p\) por encima del precribado. Su coste, por el conteo \(N/q+1\), es \(O_A(N(\log N)^{-A})\). El corte en \(d\) se separa antes de agrupar mediante intervalos de anchura relativa \((\log N)^{-J}\) en las coordenadas originales y en la escala del auxiliar \(j\), incluida su parte fija para cada \(g\). Los rectángulos de frontera tienen \(d\) en intervalos de esa anchura junto a los dos extremos y cuestan \(O_A(N(\log N)^{-A})\) con \(J\) grande.

Para la aplicación analítica, sea \(M_1\in[x^{2\delta},x^{1/3+\delta/4}]\) la escala corta de Heath–Brown, con \(x\asymp N/(\log N)^{O(1)}\) y \(\delta=10^{-10}\). Tome \(A_*=M_1x^{-\delta}\) en (6.3). Se tiene \(Q_1\le a_*\le A_*\), \(Q_2\le b_*\), \(Q_3\le x^{0.02\delta}c_*\). Las tres expresiones restantes de la Prop. 5.2 quedan, en orden, por debajo de
\[
x^{1-0.96\delta},\qquad x^{2-1.86\delta},\qquad x^{2-0.51\delta}.
\]
Aquí se absorbe \((N/x)^{7/32}\le x^{0.1\delta}\). Basta \(\epsilon_{5.2}=\delta/100\), que también da \(N<x^{1+\epsilon_{5.2}}\). En el sector general \(d>\sqrt N\) se usan los representantes originales y se incorpora \(uv\) directamente en la tercera sucesión. Con \(XY\le N^{4\cdot10^{-13}}\), sigue valiendo la misma cota \(Q_3\le x^{0.02\delta}c_*\). [Lichtman 2023, Prop. 5.2](https://arxiv.org/html/2309.08522#S5.SS2)

El resto de la transferencia usa la descomposición de primos del commit. Los coeficientes nuevos son divisor-acotados. Truncarlos a potencias logarítmicas cuesta \(O_A(N(\log N)^{-A})\) por momentos de divisores y \(N/q+1\). Para las fronteras del producto de Heath–Brown se usan las cotas de Shiu. Con una sola variable larga se aplica el Lema 3.4, y con dos la Prop. 3.2, pues los módulos aumentados siguen por debajo de \(x^{0.6}\). Esto reemplaza el conteo de (4) por \(\pi(N)/\varphi(q)\) con error \(O_A(N(\log N)^{-A})\). Es una estimación de **primos ordinarios** después de que los divisores cortos se han incorporado al módulo. [Descomposición de primos de Lichtman](https://arxiv.org/html/2309.08522#S3) · [Transferencia de la parte de primos de E](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a)

### Cancelación y término que queda

Al reponer \(e,f\), el principal recupera \((uv,hN)=1\), y
\[
\sum_{e\mid h}\frac{\mu(e)}{\varphi(keuv)}
=\frac{\varphi(h)}{h\,\varphi(kuv)}.
\]
Para \(r,d,v\) fijos, la suma en \(u\le X\) de \(\mu(u)/\varphi(kuv)\), con \((u,hN)=1\), ahorra cualquier potencia de \(\log N\) respecto de \(1/\varphi(kv)\). En efecto, tras multiplicar por \(\varphi(kv)\), el coeficiente multiplicativo es \((\mu(n)/n)*G\). Para \(p\mid hN\), \(G(p^j)=p^{-j}\). Fuera de esos primos, \(G\) es cero en los primos que dividen \(kv\) y es \(O(p^{-j-1})\) en el resto. Se tiene \(\sum |G(n)|\ll(\log N)^{O(1)}\) y \(\sum |G(n)|n^{1/4}\le\exp(O((\log N)^{1/4}))\). Se aplica la cota de Mertens para \(\sum\mu(n)/n\) a los divisores de convolución \(\le\sqrt X\), y el segundo momento ponderado aquí indicado, que es un momento absoluto de orden \(1/4\), a la cola. La suma exterior de \(1/\varphi(kv)\) es \(O((\log N)^2)\). [Cancelación del principal en la reducción Tipo I](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/7e2c4f1815f663ed8742c50e667d271d8bdf7cf0/matematicas/loc_paridad_2026-12-12/LOC_tipo_I_rango_bajo.md)

Los términos lineales \(\mu_{\le X}\) y \(\mu_{\le Y}\) cuestan \(O(RN^{153/256}(X+Y))\). Por la identidad exacta
\[
\mu=\mu_{\le X}+\mu_{\le Y}
-\mu_{\le X}*\mu_{\le Y}*1+\mu_{>X}*\mu_{>Y}*1,
\]
queda (1). Como \(XV_N(z)\gg N/(\log N)^2\) en la notación de E, el recorte cuesta \(o(XV_N(z))\) en el margen unilateral.

En el residuo con \(u,v>N^{0.015}\), una condición suficiente para avanzar se ve al fijar \(r,d,u,w\) y poner \(b=r^2huw\). La pierna que queda es
\[
\sum_{\substack{v\in I,\ bv<N\\(v,hN)=1}}
\mu(v)\,\mathbf1_{\mathbb P}(N-bv),
\qquad (b,N)=1 .
\]
Una cota \(O_A(V(\log N)^{-A})\) en los subintervalos admisibles \(I\subset[V,2V]\), o un ahorro equivalente al sumar esas piernas con sus coeficientes reales, bastaría para esa franja. El signo es el de Möbius en el **cociente** \((N-\ell)/b\) de los primos de la clase \(\ell\equiv N\bmod b\). Esa correlación queda abierta. Por ejemplo, las escalas \(d\asymp N^{0.5285}\) y \(u,v\asymp N^{0.12}\) ya producen un módulo \(duv\asymp N^{0.7685}\) al intentar incorporar ambos factores. La factorización anterior cierra el recorte corto y deja intacto el problema de signo en esas escalas.

**Precisiones.** Para una cola de divisibilidad se pueden truncar primero los divisores de la variable libre y después el segundo filtro. Los factores de tamaño fijo o polilogarítmico se absorben en la reserva de potencia. El recorte solo elimina la unión *firmada* de franjas que se enuncia: no proporciona una cota absoluta para cada módulo ni para subcajas arbitrarias del residuo.
