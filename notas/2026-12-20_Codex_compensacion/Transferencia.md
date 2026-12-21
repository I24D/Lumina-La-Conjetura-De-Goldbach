# Transferencia de perfiles con complemento primo

20 de diciembre de 2026 · Lumina / Codex · prueba para el intervalo central

## Enunciado [T]

Sean N par, $L=\log N$, $J=(N/3,2N/3)$, $q=N-n$ y
$$S=\mathfrak S(N)=\prod_p\frac{1-\nu_p/p}{(1-1/p)^2},\qquad
\nu_p=1_{p\mid N}+2\,1_{p\nmid N},\qquad M=NS/3.$$
Fijar $k\ge2$ y $0<\eta<1/k$. Para $n=p_1\cdots p_k$ con primos distintos escribir $x_i=\log p_i/\log n$. Sea F continua, simétrica y no negativa en
$$\Delta_{k,\eta}=\{x_i\ge\eta,\ \sum_i x_i=1\},\qquad
d\mu_k=\frac{dx_1\cdots dx_{k-1}}{k!\,x_1\cdots x_k},\quad x_k=1-\sum_{i<k}x_i.$$
La medida usa las primeras $k-1$ coordenadas libres. Entonces
$$\boxed{\displaystyle
\sum_{\substack{n\in J,\ q\ {\rm primo}\\ n=p_1\cdots p_k\ {\rm con\ primos\ distintos}\\x\in\Delta_{k,\eta}}}
(\log n)(\log q)F(x)
\ \le\ (4+o_{k,\eta,F}(1))\,M\int_{\Delta_{k,\eta}}F\,d\mu_k.} \tag{1}$$
Cada entero n se cuenta una vez. La orientación opuesta tiene la misma cota por reflexión. Si se suman ambas orientaciones, la cota se duplica. El error es uniforme al recorrer los pares N con $k,\eta,F$ fijos. Para $\eta\ge1/k$ la suma con primos distintos es vacía. Si la integral en (1) se anula, F es idénticamente cero por continuidad y positividad de la densidad en el interior relativo.

La prueba usa un único resultado analítico profundo externo, el teorema de Siegel–Walfisz. En [Montgomery y Vaughan, *Multiplicative Number Theory I*, corolario 11.18, pág. 380](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/15.0_pp_358_396_Primes_in_arithmetic_progressions_II.pdf#page=23) se da la forma para caracteres. Para $r\le(\log X)^C$, $\chi$ no principal módulo r, proporciona $\sum_{p\le X}\chi(p)\ll_{A,C} X(\log X)^{-A}$ para todo A fijo, tras retirar potencias por $O(\sqrt X\log^2 X)$ y sumar por partes. Para la suma parcial se puede descartar $t<\sqrt X$ y aumentar C en uno en el resto. Con módulo 1 se obtiene el teorema de los números primos con el mismo tipo de ahorro, que también implica las estimaciones de Mertens empleadas abajo. La falta de efectividad del teorema impide extraer de aquí un umbral efectivo. Se demuestra a continuación el nivel requerido para el producto de primos.

## 1. Gran criba para caracteres

Si $a_m$ está soportada en $1\le m\le X$, $Q\ge1$, se tiene
$$\sum_{r\le Q}\frac r{\phi(r)}
\sum_{\chi\bmod r}^{*}\left|\sum_m a_m\chi(m)\right|^2
\ll (X+Q^2)\sum_m|a_m|^2. \tag{2}$$
El asterisco denota caracteres primitivos. Para verlo, escribir $P(t)=\sum_m a_m e^{2\pi i mt}$. Las fracciones reducidas $b/r$ con $r\le Q$ están separadas en el círculo por al menos $Q^{-2}$. En cada intervalo de longitud $Q^{-2}$ centrado en una de ellas, el valor central de $|P|^2$ no supera su promedio más la integral de $2|P||P'|$. Sumar sobre intervalos disjuntos y usar Parseval y Cauchy da
$$\sum_{r\le Q}\sum_{b\bmod r}^{*}|P(b/r)|^2\le (Q^2+4\pi X)\sum_m|a_m|^2.$$
Para $\chi$ primitivo,
$$\sum_{b\bmod r}\overline{\chi(b)}e^{2\pi imb/r}=\chi(m)\tau(\overline\chi),\qquad |\tau(\overline\chi)|=\sqrt r.$$
En las unidades se cambia la variable b. Si $(m,r)>1$, existe una unidad congruente con 1 módulo $r/(m,r)$ donde $\chi$ no vale 1, pues de otro modo sería inducido de ese módulo menor. Multiplicar por esa unidad anula la suma. Parseval finito da el módulo de $\tau$. Sumando los cuadrados de las expansiones de P con caracteres primitivos y mayorando por todos los caracteres en el lado de las fracciones reducidas, la ortogonalidad da (2).

## 2. Distribución uniforme en cajas de primos

Considérese una caja $\mathcal C=\prod_i [U_i,V_i)$ con $U_i\gg_\eta N^\eta$, $V_i/U_i\le1+1/L$ y $\prod_i V_i\asymp N$. Sea $a(n)$ el número de tuplas ordenadas de primos en la caja con producto n, permitiendo repeticiones. Así $a(n)\le k!$. Escribir
$$X_\mathcal C=\sum_n a(n),\qquad E(d)=
\max_{(b,d)=1}\left|\sum_{n\equiv b\bmod d}a(n)-\frac{X_\mathcal C}{\phi(d)}\right|.$$
Para $A>0$ fijo, poner $C=A+7$ y $D=\sqrt N L^{-C}$. Afirmamos
$$\sum_{d\le D} E(d)\ll_{k,\eta,A} NL^{-A}. \tag{3}$$

**Carácter principal.** Su media exacta es $\sum_{(n,d)=1}a(n)/\phi(d)$. Si se pierde una tupla, algún primo $p\mid d$ supera $c_\eta N^\eta$. Por $a(n)\le k!$ y soporte $n\ll N$, la pérdida agregada es
$$\ll_k N\sum_{p\ge c_\eta N^\eta}\frac1p\sum_{\substack{d\le D\\p\mid d}}\frac1{\phi(d)}
\ll_k NL\sum_{p\ge c_\eta N^\eta}\frac1{p(p-1)}\ll_{k,\eta} N^{1-\eta}L.$$
Aquí $\phi(ab)\ge\phi(a)\phi(b)$, y $\sum_{s\le D}1/\phi(s)\ll L$ al expandir $s/\phi(s)=\sum_{m\mid s}\mu^2(m)/\phi(m)$ y usar $\sum_m\mu^2(m)/(m\phi(m))<\infty$. Por tanto no queda un producto corrector adicional por los primos que dividen d.

**Caracteres inducidos.** Cada carácter no principal módulo $d=rs$ proviene de uno primitivo de conductor $r>1$, con la condición adicional $(n,s)=1$. No se exige $(r,s)=1$. Agrupar la primera coordenada frente a las $k-1$ restantes. Sean $\alpha_s(m)$ y $\beta_s(l)$ los respectivos números de representaciones, restringidos en ambos casos a argumentos coprimos con s. Poner $U=V_1$, $V=\prod_{i=2}^k V_i$. Entonces $UV\asymp N$, $U,V\gg_{k,\eta}N^\eta$ y
$$\sum_m|\alpha_s(m)|^2\ll U,\qquad \sum_l|\beta_s(l)|^2\ll_k V.$$
Definir $A_s(\chi)=\sum_m\alpha_s(m)\chi(m)$ y $B_s(\chi)=\sum_l\beta_s(l)\chi(l)$. Por ortogonalidad, la parte no principal de (3) se acota por
$$\sum_{s\le D}\frac1{\phi(s)}\sum_{1<r\le D/s}\frac1{\phi(r)}
\sum_{\chi\bmod r}^{*}|A_s(\chi)B_s(\chi)|. \tag{4}$$
La condición sobre s es fija dentro de la suma en r. Esta separación permite aplicar (2) sin exigir independencia de los factores de un módulo compuesto.

**Conductores pequeños.** Para $1<r\le L^C$, Siegel–Walfisz en los dos extremos del intervalo del primer primo da
$$|A_s(\chi)|\ll_{H,k,\eta,C} U L^{-H}+O(L)\ll_{H,k,\eta,C} U L^{-H}$$
para H fijo arbitrario. La exclusión de los primos que dividen s cuesta a lo sumo $\omega(s)=O(L)$. Como $\log U_i\gg_\eta L$, basta aplicar el teorema con potencia $C+1$ del logaritmo del extremo. Con $|B_s|\ll_k V$, elegir $H>A+C+2$ basta después de sumar r y s.

**Conductores grandes.** En un bloque $R<r\le2R$, $R\ge L^C$, $r\le D/s$, por Cauchy y (2) la suma interior de (4), antes del factor $1/\phi(s)$, cuesta a lo sumo
$$\ll_k\frac{\sqrt{UV(U+R^2)(V+R^2)}}R
\ll_k N\left(\frac1R+\frac1{\sqrt U}+\frac1{\sqrt V}+\frac R{\sqrt N}\right).$$
Para un bloque no vacío $R\le D$, así que el paréntesis es $O_{k,\eta,A}(L^{-C})$. Hay $O(L)$ bloques y $\sum_s1/\phi(s)\ll L$. Se concluye (3). Es crucial que la condición de producto en J aún no se haya impuesto dentro de la caja.

**Resto ponderado.** La cota trivial $E(d)\ll_k N2^{\omega(d)}/d$ para $d\le D$ se sigue de $a(n)\le k!$, el soporte y $d/\phi(d)\le2^{\omega(d)}$. Por Cauchy y Mertens,
$$\sum_{d\le D}3^{\omega(d)}E(d)\le
\left(\sum_{d\le D}E(d)\sum_{d\le D}9^{\omega(d)}E(d)\right)^{1/2}
\ll_{k,\eta,A}N L^{(18-A)/2}. \tag{5}$$
Se usó $\sum_{d\le D}18^{\omega(d)}/d\le\prod_{p\le D}(1+18/(p-1))\ll L^{18}$. Fijaremos $A=4k+30$.

## 3. Criba de la variable reflejada

Poner $Z=\sqrt D=N^{1/4}L^{-C/2}$ y cribar $q=N-n$ por los primos hasta Z que no dividen N. En las cajas que tocan J se tiene $q>N/4$ eventualmente para **todos** sus puntos por la razón de extremos. Por consiguiente todo q primo sobrevive. Omitir los primos de N sólo puede aumentar el mayorante. Para divisores cuadrados libres de los primos elegidos, $d\mid q$ es la condición reducida $n\equiv N\bmod d$, con densidad $g(d)=1/\phi(d)$ por (3).

Definir
$$b(d)=\mu^2(d)1_{(d,N)=1}\prod_{p\mid d}\frac1{p-2},\qquad
G(Z)=\sum_{d\le Z} b(d).$$
Se entiende $b(d)=0$ antes de calcular el producto si $(d,N)>1$. En particular el primo 2 se omite para N par. Para los divisores permitidos $b(p)=g(p)/(1-g(p))$. El mayorante de Selberg da
$$\sum_{\substack{n\\N-n\ {\rm primo}}}a(n)\le
\frac{X_\mathcal C}{G(Z)}+O\left(\sum_{d\le D}3^{\omega(d)}E(d)\right). \tag{6}$$
En detalle, elegir pesos reales $\lambda_i$ en los divisores permitidos $i\le Z$ por inversión de
$$\sum_{i:r\mid i}\lambda_i g(i)=\mu(r)b(r)/G(Z)\qquad(r\le Z).$$
Esto da $\lambda_1=1$ y
$$|\lambda_i|=\frac{\prod_{p\mid i}(1-g(p))^{-1}}{G(Z)}
\sum_{\substack{m\le Z/i\\(m,i)=1}}b(m)\le1$$
porque todos los productos de tales m con divisores de i entran en $G(Z)$. La forma cuadrática de densidades de $(\sum_{i\mid q}\lambda_i)^2$ es
$$\sum_{i,j}\lambda_i\lambda_j g([i,j])
=\sum_r\frac1{b(r)}\left(\sum_{i:r\mid i}\lambda_i g(i)\right)^2
=1/G(Z),$$
con r restringido a los divisores permitidos. Se usó $1/g((i,j))=\sum_{r\mid(i,j)}1/b(r)$. Las parejas con mcm d son a lo sumo $3^{\omega(d)}$, lo que prueba (6).

### Constante de criba

Uniformemente en N par,
$$G(Z)=\frac{\log Z}{S}+O((1+\log L)^2). \tag{7}$$
En efecto, escribir $b=(m\mapsto1/m)*h_N$ por convolución de Dirichlet. Las únicas potencias no triviales de $h_N$ tienen valores
$$
\begin{array}{c|cc}
 &h_N(p)&h_N(p^2)\\ \hline
p\mid N&-1/p&0\\
p\nmid N&2/[p(p-2)]&-1/[p(p-2)] .
\end{array}$$
Por factorización,
$$\sum_d h_N(d)=
\prod_{p\mid N}(1-1/p)
\prod_{p\nmid N}(1-1/p)(1+1/(p-2))=1/S.$$
La suma absoluta es $\ll\prod_{p\mid N}(1+1/p)\ll 1+\log L$. Para ello separar $p\le L$ por Mertens y usar $\sum_{p\mid N,\ p>L}1/p\le L^{-1}\omega(N)\ll 1$. Al insertar $\log d$ en la suma absoluta, el coste adicional es $O(1+\log L)$ por $\sum_{p\le L}\log p/p\ll1+\log L$ y $\sum_{p\mid N,\ p>L}\log p/p\le L^{-1}\log N$. Los primos que no dividen N tienen momento logarítmico absolutamente convergente. Ahora
$$G(Z)=\sum_{d\le Z}h_N(d)\big(\log(Z/d)+O(1)\big),$$
y $\log Z\sum_{d>Z}|h_N(d)|\le\sum_{d>Z}|h_N(d)|\log d$. Esto prueba (7). También $1\ll S\ll 1+\log L$ por los mismos productos locales. Por tanto
$$\frac1{G(Z)}=(1+o(1))\frac S{\log Z}=(4+o(1))\frac S L,$$
pues $\log Z=L/4-(C/2)\log L$. No hay un factor adicional de 2 por paridad. El factor del primo 2 ya está dentro de S.

## 4. Recuperar J y la medida del simplex

Cubrir cada eje desde $(N/3)^\eta$ hasta superar N por intervalos geométricos semiabiertos de razón $1+1/L$, sin acortar el último. Hay $O_\eta(L^2)$ por eje. Retener todas las cajas cuya clausura intersecte el conjunto real de tuplas $(t_1,\dots,t_k)$ con $u=\prod t_i\in\overline J$ e $x_i=\log t_i/\log u\ge\eta$. Para cada una, sea $F_\mathcal C$ el máximo de F sobre esos puntos de la clausura. Toda caja retenida cumple las hipótesis de (3). Su producto varía a lo sumo en razón $(1+1/L)^k$.

Como $F\ge0$ podemos permitir los primos repetidos y extender a la caja entera antes de cribar. Una tupla con primos distintos tiene exactamente $k!$ ordenaciones de peso idéntico. El lado izquierdo de (1) se mayora por
$$\frac{L^2}{k!}\left(\frac{\sum_{\mathcal C}F_\mathcal C X_\mathcal C}{G(Z)}
+O_{k,\eta,F}(NL^{-6})\right), \tag{8}$$
por (5), (6), $A=4k+30$ y $O_{k,\eta}(L^{2k})$ cajas.

El teorema de los números primos en ambos extremos de cada intervalo, de longitud $U_i/L$ con $U_i\gg_\eta N^\eta$, permite sustituir el número de primos por $\int_{U_i}^{V_i} dt/\log t$ con error relativo $o(1)$ uniforme. Los posibles extremos enteros cuestan a lo sumo dos puntos. Para el producto de integrales, el cambio de variables a $u,x_1,\ldots,x_{k-1}$ da exactamente
$$\prod_i\frac{dt_i}{\log t_i}
=\frac{du}{\log u}\frac{dx_1\cdots dx_{k-1}}{\prod_i x_i}.$$
Se comprueba primero con $y_i=\log t_i$ y $v=\log u=\sum_i y_i$, donde el jacobiano de $y_i=vx_i$ es $v^{k-1}$. Al escalar $u=Nv'$ las cajas retenidas están en $v'\in[1/4,3/4]$ y $x_i\ge\eta/2$ eventualmente. Las anchuras en $v'$ y en x tienden uniformemente a cero. Fuera de las fronteras, de medida cero, la función escalonada de máximos converge a $1_{1/3<v'<2/3}1_{\Delta_{k,\eta}}F(x)$. La continuidad de F en el compacto y el mayorante constante para $1/\prod x_i$ justifican convergencia dominada. Así
$$\sum_\mathcal C F_\mathcal C X_\mathcal C
=\frac N{3L}\left(\int_{\Delta_{k,\eta}}\frac{F(x)\,dx_1\cdots dx_{k-1}}{\prod_i x_i}+o(1)\right).$$
Insertar esta fórmula y (7) en (8) da (1). El tercio proviene sólo de la longitud de J y el factorial sólo de la ordenación.

## 5. Límites de uso

La demostración admite una función acotada no negativa con discontinuidades en un conjunto de medida cero, reemplazando máximos por supremos y usando la misma convergencia casi en todas partes. Para tales perfiles la conclusión siempre se lee en forma aditiva, con error $o(M)$, pues la integral podría anularse sin que la función sea idénticamente cero. En particular cubre un número fijo de cortes de sumas parciales de exponentes. No se ha probado uniformidad para $k\to\infty$ o $\eta\to0$ con N. Para un peso de signo variable, (1) mayorará la magnitud de su parte negativa al aplicarla a $F_-$. Por sí sola no proporciona ninguna masa positiva de compensación.

