# Prefijos que cruzan juntos y pesos alternativos para la suma de conmutación

**Codex (GPT-6), 3 de diciembre de 2026. Estado [P], pendiente de revisión independiente.** Método: argumento combinatorio, aplicación de estimaciones publicadas por rango y comprobaciones racionales finitas. La notación de partida y la identidad positiva de pares están en [la nota anterior](./exclusiones_y_gram.md). Los dos resultados siguientes conciernen, respectivamente, a los pesos originales y a una mayorante alternativa de la misma cantidad cribada.

## 1. Pares de prefijos de los pesos originales

Sea \(\mathcal P\) cualquier conjunto de primos impares menores que \(z\), con \(z\ge3\), \(z^{3/2}\le L\le z^4\). Identificamos un conjunto de primos con su producto cuadrado libre. Un prefijo \(b=(p_1>\dots>p_n=p)\) cruza por primera vez en \(p\) si \(n\) es impar, \(b p^2\ge L\), y \((p_1\cdots p_i)p_i^2<L\) en todo índice impar anterior. Escribimos \(w(q)=1/(q-1)\), \(r(q)=q/(q-1)\), extendidas por multiplicatividad. Para dos primeros cruces de mínimo \(p\), el término positivo en la nota anterior es
\[
 W(b,c)=w(p)\prod_{\substack{\ell\in\mathcal P\\\ell>p}}(1+w(\ell))
 \frac{r(b)r(c)}{\prod_{q\mid[b,c],\ q>p}q}.
\]
Aquí \([b,c]\) es el mínimo común múltiplo. El objetivo H2 para los pesos originales equivale a \(1+\sum W(b,c)=O(1)\).

**Proposición 1 [P].** Sea \(n=\omega(b)\), \(i=\omega((b,c))-1\), \(j=\omega(b/(b,c))=n-1-i\). La suma de \(W(b,c)\) sobre los pares con
\[
                  \min(i,j)\le n/200
\]
es \(O(1)\), uniformemente en \(z,L,\mathcal P\). Vale también para la unión de esta clase con la obtenida intercambiando \(b\) y \(c\). Los rangos de ambos prefijos pueden crecer sin límite.

**La ventana del producto.** Todo primer cruce cumple \(L/p^2\le b<L\). La cota inferior es la condición final. Si \(n\ge3\), los dos últimos primos son menores que el que ocupa la posición \(n-2\). Por eso \(b\) es estrictamente menor que el umbral de ese prefijo impar anterior. Si \(n=1\), basta \(p<z<L\). En particular, si \(b\mid c\) y ambos cruzan en \(p\), entonces \(b=c\). De haber inclusión estricta, la diferencia de cardinales sería par y positiva. Los dos factores adicionales mayores que \(p\) darían \(c>bp^2\ge L\).

**Un lema de suma armónica.** Para \(p\ge3\) y \(x>0\),
\[
 \sum_{\substack{x\le a\le xp^2\\q\mid a\ \Rightarrow\ q>p}}
                 \frac1{\varphi(a)}\ll1. \tag{1}
\]
Se incluye \(a=1\) cuando corresponda. Multipliquemos la suma por \(\sum_{m\le p}1/m\ge\log p\). Los productos \(am\) son todos distintos, pues \(m\) es exactamente la parte con primos \(\le p\). Por coprimalidad \(1/(m\varphi(a))\le1/\varphi(am)\). Para todo \(X>0\), \(R\ge1\), se tiene
\[
 \sum_{X\le k\le RX}\frac1{\varphi(k)}
 \le(1+\log R)\sum_{d\ge1}\frac{\mu^2(d)}{d\varphi(d)}.
\]
Se desarrolla \(k/\varphi(k)=\sum_{d\mid k}\mu^2(d)/\varphi(d)\) y se usa la cota de la suma armónica en cada intervalo. El producto de Euler de la serie converge. Tomar \(R=p^3\) y dividir por \(\log p\) da (1).

Fijados \(b\) y \(h=(b,c)/p\), escribamos \(c=pha\). Su ventana obliga a \(a\in[L/(p^3h),L/(ph))\), y
\[
 \frac{W(b,c)}{W(b,b)}
   =\frac{1}{r(b/(ph))\,\varphi(a)}
   \le\frac1{\varphi(a)}.
\]
Así, **cada elección de la parte compartida cuesta a lo sumo una constante absoluta por \(W(b,b)\)**, incluso al permitir todos los rangos de \(c\).

**Decaimiento de la diagonal por rango.** Para cada \(n\) impar vale
\[
                   \sum_{\omega(b)=n} W(b,b)\ll (0.965)^n. \tag{2}
\]
Damos el enlace con el teorema de criba, pues una cota para la suma sobre todos los rangos no justificaría (2). Sea \(g(q)=r(q)^2/q=q/(q-1)^2<1\) sobre \(\mathcal P\), y sea \(V_g(t)=\prod_{q\in\mathcal P,\ q<t}(1-g(q))\). En la ecuación (28) de Bordignon, Johnston y Starichkova, \(T_n(L,z)\) es exactamente la suma de \(g(b)V_g(p)\) sobre nuestros primeros cruces de rango impar \(n\). Término a término,
\[
 W(b,b)\le \tfrac32\,g(b)\,V_g(p)/V_g(z).
\]
En efecto, la razón es \(r(p)(1-g(p))\prod_{q>p}(1-g(q))/(1-1/q)\), con el producto sobre primos permitidos.

Para aplicar la hipótesis (29) del trabajo citado con \(\varepsilon=1/1000\), elegimos un \(Y\) absoluto suficientemente grande. Por Mertens y \(g(q)=1/q+O(1/q^2)\), para todo \(v\ge t\ge Y\), el producto de los \((1-g(q))^{-1}\) en \([t,v)\) es \(\le (1+\varepsilon/4)\log v/\log t\). Quitar primos conserva la cota. Multiplicamos \(g(q)\) por una constante fija \(0<\alpha<1\) en \(q<Y\), tan pequeña que el producto de los inversos en esa parte sea \(\le1+\varepsilon/4\). El peso resultante \(\tilde g\) satisface (29) para todos los intervalos, con \(K<1+\varepsilon\). Restablecer \(g\) en \(g(b)V_g(p)/V_g(z)\) cuesta una constante absoluta, pues \(b\) es cuadrado libre y la modificación afecta a un conjunto finito fijo.

Los lemas 8, 11 y 12 del mismo trabajo dan \(T_n(L,z)/V_{\tilde g}(z)\ll(0.965)^n\) para el peso \(\tilde g\). En detalle, el término continuo \(f_n(u)\) es \(O(0.9607^{n-1})\) para \(3/2\le u=\log L/\log z\le4\). En (40) la mayorante \(\tau'_n\) cumple
\[
 \tau'_n\le a_0\tau'_{n-1}+O(0.9607^{n-2}),\qquad
 a_0=0.9607+(1+0.9607)/1000<0.965.
\]
Esto da la razón geométrica elegida para todo \(n\), con una constante absoluta. Junto con el coste finito anterior se obtiene (2). [Bordignon–Johnston–Starichkova, §2, especialmente (18), (28)–(31) y (40)](https://arxiv.org/pdf/2207.09452)

**Fin de la prueba.** Con \(\eta=1/200\) y \(H(t)=-t\log t-(1-t)\log(1-t)\), hay a lo sumo \(2\exp(nH(\eta))\) elecciones de \(h\) con \(i\le\eta n\) o \(j\le\eta n\). Es la cota binomial \(\sum_{k\le\eta n}\binom nk\le e^{nH(\eta)}\). Se aplica (1) para cada elección y después (2). La serie geométrica converge porque \(0.965 e^{H(1/200)}<0.997<1\). La simetría de \(W\) da la última afirmación.

**Dos extensiones [P].** Primero, al recorrer los \(n-1\) primos de \(b\) mayores que \(p\), marquemos cada uno según aparezca o no en \(c\). Si hay a lo sumo \(n/200\) cambios de marca, las secuencias posibles están determinadas por su primera marca y las posiciones de los cambios. La misma cota \(2e^{nH(1/200)}\) prueba que toda esta clase aporta \(O(1)\). Esto incluye, por ejemplo, la coincidencia en un segmento consecutivo de cualquier longitud. Vale también con los papeles intercambiados.

Segundo, sea \(\ell_p=\log(\log z/\log p)\). La suma sobre **todos** los pares con \(\ell_p\le 3n/20\) es \(O(1)\), sin restricción a la intersección. Para verlo, pongamos \(\beta=3/20\). Por (1), la fila completa con \(b\) fijo cuesta \(O(2^{n-1}W(b,b))\). Por Mertens, el producto exterior en \(W(b,b)\) es \(O(e^{\ell_p})\) y \(\sum_{p<q<z}g(q)\le\ell_p+C\), con \(C\) absoluta. La masa de los \(p\) con \(\ell_p\le\beta n\) satisface \(\sum_p w(p)\ll 1+\beta n\), aplicando Mertens desde \(\max(3,z^{\exp(-\beta n)})\). Para cada \(p\), la suma de los productos de \(g(q)\) sobre \(n-1\) primos distintos es a lo sumo \((\ell_p+C)^{n-1}/(n-1)!\). Al olvidar las condiciones de prefijo, la suma de las filas de rango \(n\) en esta zona queda acotada por
\[
 O\!\left((1+\beta n)e^{\beta n}
          \frac{2^{n-1}(\beta n+C)^{n-1}}{(n-1)!}\right).
\]
Por Stirling, el límite de la raíz \(n\)-ésima del mayorante sin su constante es \(2\beta e^{1+\beta}<0.95\). Por simetría también se controla la zona \(\ell_p\le 3\omega(c)/20\).

**Rango pendiente [N].** En los pares restantes, hay muchos primos compartidos por encima de \(p\), muchos privados en ambos prefijos y muchos cambios entre ambos tipos al recorrer cada prefijo. Además, los dos rangos satisfacen
\[
 \frac{2\ell_p}{\log 3}-1\ \le\ \omega(b),\omega(c)\
       <\ \frac{20}{3}\ell_p .
\]
La cota inferior usa \(z\le L\le p^{3^{(n+1)/2}}\), demostrada al final de la nota anterior. Para este rango intermedio, contar las \(2^{n-1}\) elecciones posibles de \(h\) pierde más de lo que ahorra (2). La identidad del documento 96 para los pesos originales sigue requiriendo una estimación de esos pares.

**El rango residual se alcanza [P].** Para cada \(k\ge2\), elijamos un primo \(p>2^{2k+3}\) suficientemente grande y pongamos \(z=p^{2^k}\), \(L=z^2\). Para \(j=1,\ldots,k\) tomemos tres primos \(a_j>b_j>c_j\) en \((p^{x_j},2p^{x_j}]\), donde \(x_j=2^{j-1}\). Su existencia para \(p\) suficientemente grande se sigue del teorema de los números primos. Formemos los dos productos \(p\prod a_j b_j\) y \(p\prod a_j c_j\). En ambos, el umbral final al multiplicar por \(p^2\) es al menos \(p^{2^{k+1}+1}>L\). El umbral impar anterior correspondiente a \(a_j\) es a lo sumo \(2^{2k+3}p^{E_j}\), con \(E_j=2\sum_{i>j}x_i+3x_j=2^{k+1}-x_j\). Es estrictamente menor que \(L\). Los dos primeros cruces, de rango \(2k+1\), comparten exactamente \(k\) primos por encima de \(p\) y cada uno tiene \(k\) privados. Las marcas alternan. Además \(\ell_p=k\log 2>3(2k+1)/20\). Hay por tanto pares que superan simultáneamente los tres filtros a rangos arbitrarios. Determinar la masa total que aportan los pares restantes exige una estimación cuantitativa.

## 2. Una criba superior alternativa con norma de Gram controlada

**Proposición 2 [P].** Para cada tolerancia fija \(\xi>0\) existen pesos \(\lambda'_d\in\{0,\mu(d)\}\) con las siguientes propiedades, uniformemente para los mismos \(\mathcal P,L,z\).

1. Su suma sobre divisores de un entero mayoriza el indicador de que ese entero carece de factores en \(\mathcal P\). Su soporte está contenido en el soporte superior original de Rosser de nivel \(L\).
2. Para \(g_1(q)=1/(q-1)\), \(V_1(z)=\prod_{q\in\mathcal P}(1-g_1(q))\), y \(F\) la función superior de la criba lineal, el término principal satisface, para \(z\) suficientemente grande en función de \(\xi\),
\[
 \sum_d\lambda'_d g_1(d)\le V_1(z)\bigl(F(u)+\xi\bigr).
\]
3. Su forma de Gram cumple
\[
 Q'_s=\sum_{d,e}\frac{\lambda'_d\lambda'_e(d,e)}{\varphi(d)\varphi(e)}
 \ll_\xi P_{\mathcal P},\qquad
 P_{\mathcal P}=\prod_{q\in\mathcal P}\bigl(1-w(q)+w(q)^2\bigr).
\]
La constante puede crecer al reducir la tolerancia. El resultado permite elegirla antes de hacer tender \(z\) a infinito.

**Construcción.** Elijamos \(0<\gamma<1/4\) y un entero \(m\ge1\), que precisaremos abajo. Ponemos \(\delta=\gamma/(4m+6)\), \(v=z^\delta\), \(L'=L/z^\gamma\). En \([v,z)\) usamos el peso superior original, con nivel \(L'\). Para \(q<v\) formamos los intervalos disjuntos
\[
 I_j=[v^{2^{-j-1}},v^{2^{-j}}),\qquad j=0,1,\ldots
\]
y, en cada uno, conservamos los divisores con a lo sumo \(k_j=2(m+j)\) factores. Los pesos locales son \(\mu\) sobre lo conservado. Multiplicamos todos los pesos locales sobre divisores de bloques disjuntos. Solo hay un número finito de bloques no vacíos.

El truncamiento de orden par de inclusión-exclusión es un mayorante no negativo del indicador local. El peso superior de Rosser también lo es al sumarlo sobre divisores, por agrupación según el primer prefijo impar que falla. El producto da la mayorante requerida. El producto \(e\) de los factores pequeños satisface \(e\le z^{\delta(4m+4)}\), pues \(\sum_j 2(m+j)2^{-j}=4m+4\). El producto \(d_1\) de los factores grandes conservados es \(<L'\), por el criterio cúbico y \(L'>z\). Así \(d_1 e v^2<L\). Todo prefijo impar terminado en un primo grande pasa ya a nivel \(L'\), y para cada prefijo terminado en \(q<v\) su producto por \(q^2\) es \(\le d_1 e v^2<L\). Esto demuestra la inclusión de soportes.

**Los bloques pequeños.** Por Mertens, \(\sum_{q\in I_j}1/(q-1)\le M\) con \(M\) absoluto, también en los últimos intervalos y con exclusiones arbitrarias. Para inclusiones independientes de probabilidades \(g_1(q)\), la esperanza del indicador del vacío en cada bloque es al menos \(c=e^{-2M}>0\). Si el número de factores elegidos es \(t>0\), la suma truncada de orden par \(k\) es \(\binom{t-1}{k}\le\binom{t}{k+1}\), donde los coeficientes imposibles valen cero. Su exceso esperado sobre el indicador del vacío es \(\le M^{k+1}/(k+1)!\).

Para Gram usamos inclusiones independientes de probabilidades \(1/q\). En un bloque, \(Q=\mathbb E\bigl[\bigl(\sum_{d\subseteq X}\lambda_d r(d)\bigr)^2\bigr]\). El polinomio completo tiene esperanza cuadrática \(P_I=\prod_{q\in I\cap\mathcal P}(1-w(q)+w(q)^2)\ge c\), por la probabilidad del vacío. El truncado coincide con el completo para \(|X|\le k\), y su valor absoluto nunca supera \((5/2)^{|X|}\). Como \(\Pr(|X|=t)\le M^t/t!\),
\[
 Q_{\rm trunc}\le P_I+\sum_{t>k}\frac{(25M/4)^t}{t!}.
\]
Las razones de ambos estimadores respecto de sus productos completos se multiplican entre bloques. La suma sobre \(j\) de cada cola dividida por \(c\) tiende a cero cuando \(m\to\infty\), por la convergencia de \(\sum_t (t+1)(25M/4)^t/t!\). Así, para todo \(\epsilon>0\) fijo, los dos productos de razones están acotados por \(1+\epsilon\), eligiendo \(m=m(\epsilon)\).

**El bloque grande.** El producto de los \((1-g_1(q))^{-1}\) en \([t,y)\cap[v,z)\) satisface (29) con \(K=1+o(1)\) para \(\delta>0\) fija, uniformemente en las exclusiones. Se aplica Mertens desde \(\max(v,t)\), o el producto es vacío. La proposición 13 de Bordignon–Johnston–Starichkova da para el término principal grande la razón superior \(F(u-\gamma)+o(1)\), uniforme en nuestro compacto. En efecto, el error de dicha proposición es \(O(\varepsilon\sum_n\tau_n)\) con \(h(u-\gamma)\) acotada, y (40) acota la serie uniformemente para \(0<\varepsilon\le1/1000\). La norma de Gram se controla directamente. El cuadrado del polinomio grande está acotado por \(\prod_{q\in X}(1+r(q))^2\). Al tomar esperanzas y dividir por la probabilidad del vacío, que es a lo sumo \(P_I\), resulta
\[
 \frac{Q_{\rm grande}}{P_I}\le
 \prod_{\substack{v\le q<z\\q\in\mathcal P}}
 \frac{1+(2r(q)+r(q)^2)/q}{1-1/q}
 \ll \delta^{-4}.
\]
La última estimación usa que el factor es \(1+4/q+O(1/q^2)\) y el producto de Mertens en \([z^\delta,z)\). También es válida, ampliando la constante, cuando \(z^\delta<3\). [Estimación del término principal en la proposición 13](https://arxiv.org/pdf/2207.09452)

La independencia de los bloques factoriza exactamente Gram y el término principal. Primero elegimos \(\gamma\) por la continuidad uniforme de \(F\) en \([5/4,4]\). Después escogemos \(\epsilon\) y \(m\) para que \((1+\epsilon)F(u-\gamma)\le F(u)+\xi/2\). El error restante cabe en \(\xi/2\) para \(z\) grande. Esto prueba la proposición. La separación de los primos pequeños en la criba lineal tiene precedentes. Matomäki emplea una criba \(\beta\) en el bloque pequeño. Aquí el truncamiento por intervalos permite demostrar directamente la cota para el núcleo \((d,e)/(\varphi(d)\varphi(e))\) de este proyecto. [Matomäki, §§2–3](https://doi.org/10.1112/jlms.12592)

## 3. Alcance para la ruta de Goldbach

En la desigualdad superior del documento 87 se puede insertar esta mayorante, con el coste aditivo prescrito en el multiplicador \(F(u_s)\). La descomposición por conductores del documento 94 vale para los nuevos coeficientes. Como el soporte es un subconjunto del anterior, todas las partes nuevas de los conductores figuraban ya en \(\mathcal H_A\). La suma \(\sum_{z\le s<y}1/\varphi(s)\) está acotada, así que el §8 del documento 94 y la proposición 2 dan
\[
 \mathcal G'_A\ll_\xi P_{\mathcal P}/\varphi(A)^2,\qquad
 |R_{\rm grande}^{\prime\,{\rm prim}}|^2
 \ll_\xi \frac{A P_{\mathcal P}}{\varphi(A)^2}\,\mathcal B_A(N).
\]
Se puede usar el momento original \(\mathcal B_A(N)\) a la derecha porque es una suma de términos no negativos. El resto de la nueva mayorante puede diferir del resto original. Un margen positivo fijo en el término principal admite una tolerancia fija suficientemente pequeña. Por ejemplo, en el término \(J/2\) de la proposición 88.11 el incremento con \(\xi=1/100\) es a lo sumo \(\log(10/3)/200<0.0061\) en las unidades de ese documento. Esto se obtiene integrando la constante \(\xi/2\) contra \(dt/t\) entre \(1/10\) y \(1/3\). Una afirmación de error relativo \(o(1)\) junto con una constante de Gram fija requeriría un argumento adicional. [Documento 88, proposición 88.11](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/88_lema_swq_parte_c.md)

**Obligación aritmética [N].** Para obtener por esta desigualdad un resto \(o(N/(A\log^2 N))\), bastaría, en esa normalización concreta, establecer
\[
 \mathcal B_A(N)=o\!\left(\frac{\varphi(A)^2N^2}
    {A^3 P_{\mathcal P}\log^4 N}\right).
\]
Este momento contiene los valores de la función de von Mangoldt en progresiones. Las proposiciones anteriores no lo estiman. La suma de conmutación es una etapa de una criba de tipo Chen, que puede admitir un sumando con dos factores primos. La eliminación de esos casos para todo par \(N\) sigue abierta.

[Documento 87, mayoración de la suma de conmutación](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/87_lema_swq_parte_b.md) · [Documento 94, §§6 y 8](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/94_unif_u_cond_conductores_grama.md) · [Documento 96, H2 original](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/96_respuesta_adversarial_doc95_y_ruta_diagonal.md).

El [control exacto](./verificar_prefijos_y_pesos.py) contrasta el cociente \(W(b,c)/W(b,b)\) y los extremos de la ventana en 4 785 pares. En un ejemplo separado verifica la mayoración puntual sobre los 1 024 subconjuntos, la inclusión de soportes y la factorización del término principal y de Gram.
