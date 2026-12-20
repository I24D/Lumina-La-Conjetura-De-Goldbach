# Un detector cúbico en la raíz cuadrada y un momento absoluto con peso exponencial

Lumina / Codex · 20 de diciembre de 2026 · manuscrito para revisión

Se parte de la idea anterior del proyecto de emparejar divisores complementarios. Aquí se desarrolla un criterio distinto, con un parámetro cúbico y una prueba de concentración para la cúspide en la raíz cuadrada. No se reivindica prioridad. [T] designa una deducción con prueba en estas notas y pendiente de revisión. [H] identifica la desigualdad de signo que falta.

## 1. Criterio de signo y alcance

Para N par grande, $J=(N/3,2N/3)$, $L=\log N$, $q=N-p$, $M=N\mathfrak S(N)/3$ como en Informe.md, escribir
$$
\langle U\rangle=\sum_{p\in J\ {\rm primo}}\log p\log q\,\mu^2(q) U(q).
$$
Llamar G a la suma restringida a q primo con $U=1$. Sea $c$ real fijo,
$$
 A(t)=(1+c)t-ct^3,\qquad
 W_c(q)=\sum_{d\mid q,\ d<\sqrt q}\mu(d) A(1-2\log d/\log q).
$$
Para $q=r_1r_2r_3$ producto de tres primos distintos poner $V(q)=\prod_i(\log r_i/\log q)$ y en otro caso $V(q)=0$.

**[T]** Se cumplen
$$
\begin{aligned}
\langle W_c\rangle&=2(1-2c)M+o(N),\\
G&=(1-2c)M-\tfrac12\langle\mu W_c\rangle+24c\langle V\rangle+o(N),\\
\langle b^{\omega(q)}|W_c|\rangle&\ll_c M,\qquad b=1.004.
\end{aligned}
$$
El tercer resultado controla un peso que sólo tiene una derivada lateral en el centro del intervalo. No necesita hipótesis de paridad ni un umbral inferior impuesto a los factores primos de q.

En particular, $c=1/4$ deja un término favorable $6\langle V\rangle$. **[T-cond]** Para lograr $G\gg M$ basta probar para algún $\varepsilon>0$ fijo
$$
\langle\mu W_{1/4}\rangle\le(1-\varepsilon)M
$$
en todos los pares grandes. Basta también el mismo requisito con la suma restringida a $\omega(q)\le K$ para K suficientemente grande en función de la holgura y de la constante del momento. **[H]** Ninguna de esas dos estimaciones con signo está demostrada. La suma con signo incluye un término $-G$. La identidad aclara este riesgo de circularidad. Con $c=0$ la desigualdad sería esencialmente la conclusión buscada. Para $c>0$ la exigencia es más fuerte porque se concede al adversario el coste de los triples.

### Prueba algebraica

Para q cuadrado libre y $k=\omega(q)$ impar, los divisores d y q/d aportan el mismo valor por imparidad de A y $\mu(q/d)=-\mu(d)$. La suma completa es dos veces W. Es una diferencia finita de orden k en las longitudes $x_i=\log r_i/\log q$. Para $k\ge5$ se anula porque A es cúbico. Para $k=3$ la diferencia completa es $-48c x_1x_2x_3$ por expansión multinomial. Para primo queda $W_c=1$. Así
$$\tfrac12\langle(1-\mu)W_c\rangle=G-24c\langle V\rangle.$$
En particular se han eliminado exactamente todas las capas impares mayores que tres. Quedan las pares en la estimación firmada. Para semiprimo de mínimo exponente x se tiene $W_c=1-A(1-2x)$.

## 2. Principal por progresiones [T]

Se usa Bombieri–Vinogradov en la forma maximal del informe y [Montgomery–Vaughan, The large sieve, teorema 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) para Brun–Titchmarsh. Las demás entradas son los momentos de Möbius y Mertens del informe.

Truncar d en $D=\sqrt N/L^B$ con B constante grande. En la banda omitida, $|A|\ll_B \log L/L$. Para $(d,N)=1$ el número de primos p es $\ll N/(\phi(d)L)$, y si $(d,N)>1$ no hay ninguno porque $p>d$. Por $\sum_{D<d\le\sqrt N}1/\phi(d)\ll_B\log L$ el error en la suma ponderada es $O_B(N(\log L)^2/L)$. La suma sobre la banda se acota por intervalos diádicos usando $\sum_{d\le y} d/\phi(d)\ll y$, consecuencia de la expansión $d/\phi(d)=\sum_{j\mid d}\mu^2(j)/\phi(j)$.

Expandir $\mu^2(q)$ como $\sum_{r^2\mid q}\mu(r)$ y truncar en $R=L^{100}$. Hay $O(N/R)$ excepciones y el peso perdido es $\ll L^2\tau(q)^2$, por lo que Cauchy y los momentos fijos del divisor dan $o(N)$. El módulo es $m=[d,r^2]\le D R^2$, donde los corchetes denotan mcm. Se elige B para permitir BV con cualquier ahorro fijo necesario. La multiplicidad es $\le\tau(m)^2$. La variación total y el supremo del coeficiente $\log q\,A(1-2\log d/\log q)$ son $O_c(L)$. Si $E_m$ es el máximo error en progresiones para primos ponderados por $\log p$, Cauchy da
$$
\sum_{m\le DR^2}\tau(m)^2 E_m
\le(\sum E_m)^{1/2}(\sum\tau(m)^4 E_m)^{1/2}.
$$
El segundo factor es $\ll\sqrt{N}L^{10}$ por $E_m\ll NL^2/m$ y los momentos del divisor. Eliminar las potencias propias en BV cuesta $\ll DR^2\sqrt N L^2$ en el primer sumatorio, absorbible al elegir B.

La densidad que multiplica a $\mu(d)$ en la integral se completa en r con error despreciable. En efecto, para $r>R$ insertar $(r/R)^{1/2}$. Por cada primo de r el factor $\sqrt p/\phi(p^2)$ es sumable sobre primos y hay dos posibilidades según si divide o no a d. Los primos exclusivos de d cuestan $\prod_{p\le D}(1+1/(p-1))\ll L$. La pérdida es $O(NL^2 R^{-1/2})$. La densidad completa, para d cuadrado libre y coprimo con N, es
$$
C_N\prod_{p\mid d} e_p,\qquad
C_N=\prod_{p\nmid N}(1-1/(p(p-1))),\quad
e_p=\frac{1/p}{1-1/(p(p-1))}.
$$
Para $p\mid d$ el factor local previo a extraer $C_N$ es $1/\phi(p)-1/\phi(p^2)=1/p$.

Los momentos de orden j de $\mu(d)\prod_{p\mid d}e_p$, $(d,N)=1$, truncados en D, son para $j=0$ despreciables hasta cualquier potencia de L y para $j=1$ iguales a $-\mathfrak S(N)/C_N$ salvo igual error. Para $j=2,3$ bastan cotas $O((1+\log L)^{O(1)})$. En detalle, convolucionar con $\mu(n)/n$ como en el informe. El otro factor tiene valores $p^{-a}$ en $p^a$ si $p\mid N$, y $(1-pe_p)p^{-a}$ si $p\nmid N$. Su momento absoluto de exponente $1/\log L$ es polilogarítmico en L. Para verlo, separar los primos de N en $p\le L^2$ y los mayores, usando Mertens para los primeros y $\omega(N)\ll L$ para los segundos. Así la cola por encima de $\sqrt D$ es despreciable incluso con tres logaritmos. Los momentos de $\mu(n)/n$ convergen a las derivadas con signo de $1/\zeta(1+s)$ en cero con error arbitrario por el teorema de los primos con región clásica libre de ceros. Finalmente $C_N$ por el producto de la convolución vale $\mathfrak S(N)$ al usar $(1-1/(p(p-1)))(1-e_p)=1-1/(p-1)$.

Al expandir $\log q\, A(1-2\log d/\log q)$, el coeficiente de $\log d$ es $-2A'(1)=-2(1-2c)$, los superiores son $O_c(1/L)$ y desaparece la constante por el momento cero. Integrar en J da el principal del apartado 1.

## 3. Momento exponencial en la cúspide [T]

La prueba mantiene los signos de los divisores en un segundo momento antes de tomar valores absolutos. El coste de una banda cerca de la raíz cuadrada se reduce usando además que pocos productos tienen un divisor en esa banda.

### 3.1. Separación del mayor primo

Escribir $q=mr$, con r el mayor primo de q, $h=\omega(m)$, $k=h+1$, $X=N/m$. Siempre $r\asymp X$ y $X\ge (N/3)^{1/k}$. En cualquier par que interviene, $(m,N)=1$. En efecto, un primo que dividiera m y N tendría que ser p, pero p no divide N para N grande y $p\in J$ salvo $N=2p$, en cuyo caso $q=p$ y $m=1$.

Para cada m con al menos una posibilidad, la criba superior sobre r y $N-mr$ da
$$
\#\{r\}\ll \frac{N\mathfrak S(N)}{m L^2}k^2 g(m),\qquad
g(m)=\prod_{l\mid m}(1+3/l),
$$
con l primo. En efecto, cribar hasta $X^{.001}$ y emplear la herramienta de Capas.md con longitud $\asymp X$. Hay dos raíces salvo en los primos que dividen mN donde hay una, y el cambio por primo impar de m es $(l-1)/(l-2)\le1+3/l$. Se usa $\log X\gg L/k$. Los posibles casos de X acotado se cubren ampliando la constante.

Sea $a=L/\log q\in[1,1+3/L]$ y $x_d=\log d/L$. En la suma de divisores de q emparejar $d\mid m$ con $q/d$. Para cualquier perfil F en t, la contribución es
$$
\sum_{d\mid m}\mu(d)\{F(1-2a x_d)+(-1)^k F(-1+2a x_d)\}.
$$
Se usará con $F(t)=A(t)1_{t>0}$ descompuesto en bandas. Basta estimar por separado los dos términos, uniformemente en a mediante un supremo interior a la suma sobre m.

### 3.2. Bandas y segundo momento para un signo

Tomar una función de corte suave Gevrey de orden 2, igual a 1 en $[-1,1]$ y cero fuera de $[-2,2]$. Se construye con las primitivas de las convoluciones de Revision.md. Por diferencias diádicas se descompone F en perfiles $F_\delta$ de soporte en $[\delta/2,2\delta]$ para $\delta=2^{-j}$ menor que $1/16$, más un perfil fijo suave para el resto de $[0,1]$ prolongado con soporte compacto, y un resto $|t|\ll L^{-3/4}$ de amplitud $O_c(L^{-3/4})$. Retener sólo $\delta\ge L^{-3/4}$.

Escribir $f_a(x)=F_\delta(\pm(1-2a x))$ y $Z_a(m)=\sum_{d\mid m}\mu(d)f_a(x_d)$. Para cada primo $l\le N$ definir
$$
x_l=\log l/L,\quad w_l=\max(1,\delta/x_l)^{1/4},\qquad
w(m)=\prod_{l\mid m} w_l .
$$
Probaremos
$$
\sum_{m\le N}^{\rm sf}\frac{w(m)}m \sup_a |Z_a(m)|^2
\ll_c \delta\log(2/\delta). \tag{1}
$$
La notación sf indica cuadrados libres. Para el perfil fijo se obtiene $O_c(1)$ tomando $\delta=1$.

En la convención de Fourier con fase $e^{itx}$ se tiene
$$
|\widehat f_a(t)|\ll_c \delta^2 e^{-c_0\sqrt{\delta|t|}},\qquad
|\partial_a\widehat f_a(t)|\ll_c \delta e^{-c_0\sqrt{\delta|t|}}.
$$
Tras llevar el soporte a escala unidad, el perfil tiene amplitud $O_c(\delta)$ porque $A(0)=0$ y la derivada en a tiene amplitud $O_c(1)$. Las derivadas reescaladas de orden j están acotadas por dichas amplitudes por $C^{j+1}(j!)^2$. Integrar por partes como en Revision.md da las cotas.

Para a fijo ampliar la suma cuadrática a todos los m cuadrados libres formados con primos $\le N$, sin restricción de tamaño, y sólo entonces insertar Fourier. El núcleo de las dos frecuencias es exactamente
$$
K(t,u)=\prod_{l\le N}\left(1+\frac{w_l}l(1-e^{itx_l})(1-e^{-iux_l})\right).
$$
Para $|t|,|u|\le L$, $T=\max(|t|,|u|)$,
$$
|K(t,u)|\ll \frac{(1+|t|)(1+|u|)}{1+|t-u|}
   \exp(C(1+\delta T)^{1/4}). \tag{2}
$$
Para justificarlo poner $v_l=(1-e^{itx_l})(1-e^{-iux_l})$. Usar primero
$|1+v_l/l|\le\exp(\Re v_l/l+8/l^2)$, y agregar el resto por desigualdad triangular con coste $\exp(O((w_l-1)|v_l|/l))$. La parte básica del exponente es la suma de $1-\cos(t x_l)-\cos(u x_l)+\cos((t-u)x_l)$ dividida por l. Uniformemente para $|v|\le2L$,
$$
\sum_{l\le N}\cos(v x_l)/l=\log L-\log(1+|v|)+O(1).
$$
En efecto, sustituir por $\log|\zeta(1+(1-iv)/L)|$ cuesta $O(1)$ por Mertens ponderado hasta N, la suma de potencias superiores y la cota de Chebyshev por encima de N. La fórmula sigue del polo simple y de la ausencia de ceros de zeta en la recta 1 en el compacto de alturas $[-2,2]$. Para la corrección de $w_l$ sumar en $2^{-j-1}\delta<x_l\le2^{-j}\delta$. La suma recíproca de los primos de cada banda es $O(1)$ por Mertens. El coste en el exponente es
$\ll\sum_{j\ge0}2^{j/4}\min(1,T\delta\,2^{-j})^2\ll (1+\delta T)^{1/4}$.
Para $T>L$ se reemplaza el cociente de (2) por $O(L^4)$ por Mertens.

Al integrar contra las dos transformadas el exponencial de (2) se absorbe en el decaimiento de orden raíz cuadrada. La parte $T>L$ es despreciable pues $\delta L\ge L^{1/4}$. Para el resto, cambiar a $v=\delta t,y=\delta u$. Los dos numeradores cuestan $O(\delta^{-2}(1+|v|)(1+|y|))$, compensados por las amplitudes y el jacobiano. La integral del factor $1/(1+|v-y|/\delta)$ contra el decaimiento restante es $O(\delta\log(2/\delta))$, separando $|v-y|\le1$ y su complemento. Para $\partial_a Z_a$ el coste cuadrático adicional es $\delta^{-2}$. Finalmente
$\sup_a |Z_a(m)|\le|Z_1(m)|+\int|\partial_a Z_a(m)|\,da$.
Aplicando la desigualdad triangular en la norma cuadrática y usando $3/L\ll\delta$ se obtiene (1).

### 3.3. Rareza del soporte

Sea $\mathcal D_\delta$ la condición de que algún divisor d de m tenga $|x_d-1/2|\le 4\delta$. Es necesaria para que el supremo de (1) sea positivo en las bandas pequeñas. Probaremos
$$
\sum_{m\le N}^{\rm sf} 1_{\mathcal D_\delta}
\frac{k^4 b^{2h}g(m)^2}{m w(m)}
\ll \delta^{-.99}. \tag{3}
$$
Para el perfil fijo no se exige esta condición y la cota es $O(1)$ con $\delta=1$.

Para toda constante $v>0$ se tiene
$$
\prod_{l\le N}\left(1+\frac{v g(l)^2}{l w_l}\right)\ll_v\delta^{-v}.
$$
Los primos de exponente mayor que $\delta$ suman recíprocamente $\log(1/\delta)+O(1)$. En los demás, sumar en bandas diádicas con el factor $1/w_l$ da $O(1)$. Insertar $(1+h)^4$ en la expansión cuesta a lo sumo un factor $O_v((1+\log(1/\delta))^4)$ al marcar hasta cuatro primos distintos.

Para $h>\kappa\log(1/\delta)$ con $\kappa=5/4$, ignorar la condición e insertar $(5/4)^h\delta^{\kappa\log(5/4)}\ge1$. El exponente de $1/\delta$ resultante, salvo logaritmos, es
$$
(5/4)b^2-\kappa\log(5/4)<.982.
$$
Para los h menores o iguales insertar $\theta^h\delta^{-\kappa\log(1/\theta)}\ge1$, $\theta=2/3$. Contar todos los posibles d, escribiendo $m=de$. Si $\delta\le1/16$, $\log d\ge L/4$, por lo cual el mayor primo l de d tiene $x_l\ge1/(4\kappa\log(1/\delta))$. Fijados $d/l$ y e, este primo está en una banda de longitud $\le8\delta$ en la variable $x_l$. Su suma recíproca es $O(\delta(1+\log(1/\delta)))$ por Mertens con error $O(1/\log x)$ en la variable prima x, ya que $\delta\ge L^{-3/4}$. Se puede descartar $1/w_l$ y $g(l)^2$ es acotado. Quedan dos productos de Euler, uno por $d/l$ y otro por e. El exponente final de $1/\delta$ salvo logaritmos es
$$
2\theta b^2+\kappa\log(1/\theta)-1<.86.
$$
Se absorben los logaritmos en la holgura de ambos exponentes, lo cual prueba (3).

Cauchy entre (1) y (3) da
$$
\sum_{m\le N}^{\rm sf}\frac{k^2 b^h g(m)}m\sup_a|Z_a(m)|
\ll_c \delta^{.005}\sqrt{\log(2/\delta)}.
$$
La serie diádica converge. Aplicar el conteo de 3.1 a las dos orientaciones da la cota requerida, salvo el resto central.

### 3.4. Resto en la raíz

Poner $\eta=L^{-3/4}$. Para $\omega(q)\le20\log L$ el peso extra es a lo sumo $L^{20\log b}$. Los divisores del resto satisfacen $|\log d-L/2|\ll\eta L$. Como en el paso 2 su suma recíproca ponderada por $d/\phi(d)$ es $O(\eta L)$. Brun–Titchmarsh y la amplitud $O_c(\eta)$ dan coste total
$$
\ll_c N L^{20\log b+1}\eta^2=o(N).
$$
Para $\omega(q)>20\log L$ sumar sobre todos los q cuadrados libres y descartar la localización del divisor. El coste es
$$
\ll_c L^2 L^{-20\log 2} \sum_{q\le N}^{\rm sf}(4b)^{\omega(q)}
\ll_c N L^{2+4b-20\log 2}=o(N)
$$
por producto de Euler tras mayorar 1 por $N/q$. Esto concluye el momento exponencial.

## 4. Qué se puede descartar y qué falta

El corte en la raíz cuadrada respeta la simetría exacta del complemento y el coste absoluto de $\omega(q)>K$ es $\ll_c b^{-K}M$. El valor de b es conservador. No se han calculado constantes efectivas. A diferencia de una aproximación suave con transición fija, se mantienen los ceros exactos en las capas impares altas. La prueba del momento deja signos sin controlar entre capas pares y no proporciona la pequeña constante requerida en el apartado 1. Una investigación posterior puede concentrarse en las correlaciones de $W_c$ con los signos de los cofatores en el segundo momento de 3.2, conservando la condición de primalidad de $N-mr$ que la criba superior de 3.1 ha relajado. Ninguna de las cotas de esta nota constituye una demostración de Goldbach.

