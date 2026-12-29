# Parte de primos de E′: transferencia uniforme y margen sin Liouville

Resultado de Codex para LUMINA, revisado para este borrador. En el punto α=9/80, η=221/600, la parte de primos se transfiere uniformemente para los pesos concretos construidos abajo, con Bombieri–Vinogradov fuera de la banda mejorada. Combinada con la cota de la cola triple, la desigualdad deja un margen superior a 0,00265 en unidades XV_N(z) antes de restar la suma firmada. Esa suma sigue abierta para cada N par. No se demuestra Goldbach. [Transferencia de la cola triple](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ccf349c8210debc1a948dced50af8bdfaec99c5f).

### 1. Los pesos completos de cada fibra

Escribo \(L=\log N\), \(z=N^\alpha\), \(y=N^\eta\) y \(a_0=1/500\). Para la sucesión \(\mathcal A=\{N-\ell:\ell<N,\ \ell\text{ primo},\ \ell\nmid N\}\), sean \(X=|\mathcal A|\) y
\[
g_N(p)=\frac{\mathbf1_{p\nmid N}}{p-1},\qquad
V_N(w)=\prod_{p<w}(1-g_N(p)).
\]
Extiendo \(g_N\) multiplicativamente a los módulos cuadrados libres. En la aplicación, quitar o reponer los primos \(\ell\mid N\) cuesta \(N^{o(1)}\), pues los coeficientes por divisor de los pesos de E están acotados.

Pongo \(\kappa=7/32\) y \(\Theta=153/256\). En el intervalo que se usa, la envolvente de (6.2), con parámetro geométrico igual a \(1\), es
\[
L_1(t)=
\begin{cases}
(1+t)/2,& t\le25/128,\\
1-(\kappa+3t)/2,&25/128\le t\le57/224.
\end{cases}
\]
La tercera rama del mínimo de (6.2) cruza la ascendente en \(25/128\) y queda por debajo de la otra rama descendente en este intervalo. Su intersección con \(2t\) es \(t_*=57/224\). Elijo
\[
T=t_*-\frac1{70000}=\frac{5089}{20000},\qquad
\xi=10^{-7},\qquad \rho=\delta=10^{-10}.
\]
Para una caja \(p\in[P,P_+)\), con \(P=N^t\) y \(P_+\le P^{1+\rho}\), fijo primero los niveles
\[
D=N^{L_1(t)-\xi/2},\qquad C=\frac{D}{P_+}N^{-\xi/10}.
\]
El corte interior común es \(Z=z\) en el switching y \(Z=P\) en Buchstab. En ambos casos \(Z\le P\). En Buchstab esto da la desigualdad en el sentido requerido, \(S(\mathcal A_p,p)\le S(\mathcal A_p,P)\). [Lichtman 2023, §6](https://arxiv.org/html/2309.08522#S6)

Construyo un mayorante \(\omega^+_{P,Z}\) al nivel interior \(C\). Tomo \(u=C^{\varepsilon^2}\), \(\tau=\varepsilon^9\) y divido \([u,Z)\) en intervalos de razón logarítmica \(1+\tau\), recortados en \(Z\). En el soporte superior de Rosser los cortes cúbicos \(p_1\cdots p_{m-1}p_m^3<C\) corresponden a los índices **impares**. Para una caja interior de \(r\) coordenadas, los evalúo en los extremos inferiores cuando \(r\) es par, y en los superiores cuando \(r\) es impar. Así se incluyen todos los términos positivos admisibles y solo términos negativos admisibles. El coeficiente de la caja es \((-1)^r/\prod_J k_J!\), con \(k_J\) la multiplicidad de cada intervalo interior. Adjunto el peso auxiliar sobre primos \(<u\), de nivel \(C^\varepsilon\), superior para \(r\) par e inferior para \(r\) impar. El peso resultante mayora puntualmente \(\mathbf1_{(n,P(Z))=1}\). [Construcción de Iwaniec por cajas](https://arxiv.org/html/2109.02851#S5.SS1)

Su principal satisface, uniformemente en \(N\),
\[
\sum_{d\mid P(Z)}\omega^+_{P,Z}(d)g_N(d)
\ \le\ V_N(Z)\left(F\!\left(\frac{\log C}{\log Z}\right)+O(\varepsilon)+o(1)\right).
\tag{1}
\]
Para comprobarlo, use primero la densidad fija \(g_0(p)=1/(p-1)\) en primos impares y \(g_0(2)=0\). El mayorante de Rosser sobre \([u,Z)\), multiplicado por el indicador de ausencia de primos \(<u\), es a lo sumo el mayorante ordinario. Ambos coinciden cuando se cumple el indicador, y el ordinario es no negativo en los demás casos. Al tomar esperanzas se obtiene la cota ordinaria \(F\). El redondeo solo cambia cortes cúbicos dentro de \([C^{1/(1+\tau)},C^{1+\tau}]\). Fijadas las otras coordenadas, la masa del primo del corte es \(O(\tau/\varepsilon^2)+o(1)\). Hay \(O(\varepsilon^{-2})\) posiciones, y tanto la suma de productos sobre los primos restantes como \(V_0(u)/V_0(Z)\) son \(O(\varepsilon^{-2})\). La pérdida relativa es \(O(\tau\varepsilon^{-8})=O(\varepsilon)\). El lema fundamental da el principal del auxiliar con error relativo exponencial en \(-1/\varepsilon\), uniformemente bajo la condición superior de dimensión uno, que \(g_N\) hereda de \(g_0\). Por encima de \(u\), el cambio de densidad cuesta \(o(1)\) en términos relativos, pues \(\sum_{p\mid N,\,p\ge u}g_0(p)\ll L/u\). [Criba lineal y funciones \(F,f\)](https://arxiv.org/html/2109.02851#S2)

### 2. Transferencia uniforme al residuo \(N\)

Para cada caja y cada \(A>0\) la estimación que se necesita es
\[
\sum_{\substack{p\in[P,P_+)\\p\ {\rm primo}}}
\sum_{\substack{d\mid P(Z)\\(pd,N)=1}}
\omega^+_{P,Z}(d)
\left(\pi(N;pd,N)-\frac{\pi(N)}{\varphi(pd)}\right)
\ll_A \frac{N}{L^A}.
\tag{2}
\]
Las constantes pueden depender de las reservas fijas y de la construcción de la criba. Son independientes de \(N\), del primo exterior y de los extremos admisibles de las cajas.

**Soporte y coeficientes.** Marco \(p\) como coordenada exterior. Los extremos interiores cumplen los cortes cuadrados al nivel \(C^{1+\tau}\). En índice impar esto se deduce del corte cúbico y en el índice par siguiente, del orden de los extremos. Elijo un primo representante distinto por encima de cada extremo superior, respetando el orden, a distancia de un factor acotado en función de \(r\). Los cortes cuadrados del vector completo quedan acotados, salvo ese factor fijo, por \(P_+^2\) y \(P_+ C^{1+\tau}\). En todo el rango \(a_0\le t\le T\) se cumple \(L_1(t)-2t\ge 5\cdot10^{-5}\). Por tanto, para \(x\asymp N/L^{O(1)}\) los representantes pertenecen a \(\mathcal D^{\rm well}(D x^{-2\delta})\). El mayor representante tiene exponente \(t+O(\rho)+o(1)\) en base \(x\), de modo que \(\log D/\log x\) queda por debajo de (6.2) con holgura.

Una factorización \((a_*,b_*,c_*)\) de los representantes fija tres conjuntos de coordenadas. Las dos primeras sucesiones cuentan las asignaciones de primos de sus conjuntos con el producto prescrito. La tercera convoluciona el conteo correspondiente con el auxiliar. El auxiliar se recupera como la parte del producto con primos \(<u\). Las tres sucesiones tienen norma \(O_r(1)\), y se restringen individualmente a argumentos coprimos con \(N\). La coordenada exterior queda fuera de \(\prod_J k_J!\). Con factores distintos, ese divisor corrige exactamente las permutaciones interiores. Las repeticiones que admite la convolución cuestan, con multiplicidad \(O_r(1)\),
\[
\ll_r\sum_{q\le D}\ \sum_{\substack{\ell\ge u\ {\rm primo}\\\ell^2\mid q}}
  \left(\frac Nq+1+\frac N{\varphi(q)}\right)
\ll_r\frac{NL^2+D}{u}.
\]
Cada producto de la convolución ya satisface \(q\le P_+ C^{1+\tau+\varepsilon}<D\). El corte \(P(Z)\), el auxiliar y la reserva de nivel están así incorporados en las sucesiones desde su definición. [Lichtman 2023, Prop. 6.1](https://arxiv.org/html/2309.08522#S6)

**Descomposición de los primos.** Retiro primero los argumentos \(n\le N/L^B\), a coste \(O(NL^{1-B}+D)\) por caja, y trabajo en intervalos \([x,2x]\) del resto. La sumación parcial reduce a \(\Lambda(n)\mathbf1_{P^-(n)>z_x}\), con \(z_x=x^{1/(\log\log x)^3}\). Las potencias propias aportan \(N^{1/2+o(1)}\): para cada \(n<N\) la multiplicidad de los módulos en la congruencia es a lo sumo \(O_r(\tau(N-n))\), y para el principal se suma \(1/\varphi(q)\). Aplico Heath–Brown con \(k=3\), con signos \((-1)^{j-1}\binom3j\), y separo las dimensiones diádicamente. Cada factor hereda la condición \(P^->z_x\). [Lichtman 2023, prueba del Teorema 1.7](https://arxiv.org/html/2309.08522#S3)

- Si una escala \(M_1\) cae en \([x^{2\delta},x^{1/3+\delta/4}]\), la tomo como variable corta. En (6.3) pongo \(A_*=M_1x^{-\delta}\), que pertenece a \([x^\delta,x^{1/3-\delta/2}]\). Elijo \(\varepsilon\) de modo que el auxiliar sea \(\le x^{\delta/100}\). Las escalas de los módulos satisfacen \(Q_1\le a_*\le A_*\), \(Q_2\le b_*\), \(Q_3\le c_*x^{\delta/100}\). Las otras tres expresiones de la Prop. 5.2 quedan acotadas, en su orden, por
  \[
  x^{1-0.98\delta},\qquad x^{2-1.88\delta},\qquad x^{2-0.53\delta}.
  \]
  En la segunda usé \((N/x)^\kappa\le x^{0.1\delta}\). En la tercera, la potencia de \(Q_2\) es \(5-2\kappa>0\). Esto permite tomar \(\epsilon_{5.2}=\delta/100\), con \(N<x^{1+\epsilon_{5.2}}\). [Lichtman 2023, Prop. 5.2](https://arxiv.org/html/2309.08522#S5.SS2)

- Si ninguna escala cae en ese intervalo, los factores de Möbius son cortos, por su corte de Heath–Brown. Hay uno o dos factores largos, ambos de los factores con coeficiente \(1\) o \(\log\). Con uno, su escala es \(\gg x^{1-10\delta}\). Se suma primero por el Lema 3.4, en la clase reducida que deja el producto de las demás variables. Reponer la restricción coprima en su principal cuesta, por módulo, \(O(xL^{O(1)}/(\varphi(q)z_x))\). Con dos factores largos el producto de las demás escalas es \(M\ll x^{8\delta}\), y se aplica la Prop. 3.2, pues \(q\le x^{0.6}<(x/M)^{2/3-3\delta}\). Esta proposición admite el logaritmo en un factor largo y toma valores absolutos por módulo. [Lichtman 2023, Prop. 3.2 y Lema 3.4](https://arxiv.org/html/2309.08522#S3)

Para el caso corto, la condición de Siegel–Walfisz con coprimalidad auxiliar se conserva al imponer \(P^->z_x\). En efecto, los coeficientes cortos \(1\) y \(\mu\) cribados son, respectivamente, \(1*(\mu\mathbf1_{P^+\le z_x})\) y \(\mu*\mathbf1_{P^+\le z_x}\). Para divisores suaves \(e\le\sqrt{M_1}\) se usa Siegel–Walfisz en la variable restante, conservando \((e,dq)=1\). Para \(e>\sqrt{M_1}\), Rankin con exponente \(1/\log z_x\) da \(\sum 1/e\ll L^{-A}\) para todo \(A\), pues \(M_1\ge x^{2\delta}\). El logaritmo se incorpora por sumación parcial.

Para normalizar el otro coeficiente, de tamaño divisor-acotado, se trunca \(\tau(m)\) a una potencia de \(L\). El descarte se domina por \(L^{-H}\tau(nm)^{O(1)}\) con \(H\) tan grande como se necesite. Las cotas de Shiu en clases reducidas, sumadas sobre \(q\le D\), absorben ese descarte. Las mismas cotas permiten separar el corte del producto con rectángulos de anchura relativa \(L^{-J}\). Los rectángulos de frontera tienen sus productos en intervalos de longitud \(O(xL^{-J})\) junto a los extremos, y su coste es \(O_A(xL^{-A})\) al elegir \(J\) suficientemente grande. Las piezas completas son las de la Prop. 5.2. Al sumar las piezas y volver de \(\Lambda\) a primos se obtiene (2). El principal coprimo de la proposición difiere de \(\pi(N)/\varphi(q)\) en a lo sumo \(\omega(q)/\varphi(q)\) por módulo. Esta es la aplicación uniforme con \(a=N\). [Reparación de escala y frontera](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/75c119c7eb47aab283a2bdd46bd491ea32ee6840/matematicas/loc_paridad_2026-12-12/LOC_auditoria_lema_B_Lichtman.md) · [Lichtman 2023, §4](https://arxiv.org/html/2309.08522#S4)

### 3. Aplicación a E y margen

En la parte inferior de \(w_N\) uso la semilla de criba inferior a \(N^{a_0}\), y le resto los mayorantes de las fibras de Buchstab \(N^{a_0}\le p<z\). En el término con coeficiente \(-1/2\) uso los mayorantes de switching a \(Z=z\) para \(z\le p<N^T\), y los de BV para \(N^T\le p<y\). Esto da el minorante puntual de E.1 con los signos originales. El módulo de cada fibra tiene \(p\) como mayor primo, lo que permite sumar los restos de BV con multiplicidad uno.

Para la semilla y las fibras de BV se puede usar el mismo precribado con \(u=\exp((\log L)^2)\), auxiliar de nivel \(\exp((\log L)^4)\) y pesos ordinarios de Rosser en los primos restantes. El auxiliar se reserva del nivel \(N^{1/2}/L^B\) antes de construir el peso. El argumento del principal de (1) da \(f\) para la semilla y \(F\) para las fibras, con error \(o(1)\) uniforme. El parámetro más bajo de las fibras de BV tiende a \((1/2-\eta)/\alpha>1\). [Definición del peso y desigualdad E.1](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/eb6a1c0/investigacion-goldbach-liouville-claude-code.md)

Para \(t_p=\log p/L\), el parámetro interior de cada caja mejorada admite el nivel total efectivo \(L_1(t_p)-\xi\). Esto resulta de \(\log C/L=L_1(t)-\xi/2-\xi/10-\log P_+/L\), de \(t_p/t\le1+\rho\) y de que \(L_1\) es \(3/2\)-Lipschitz. En Buchstab, \(V_N(P)/V_N(p)\le1+\rho+o(1)\). Por Mertens, uniformemente en \(N\), sumar \(g_N(p)\) en estas bandas produce la medida \(dt/t\), y el cociente de productos de criba de Buchstab aporta \(\alpha/t\). Las reservas y las dos pérdidas de constante quedan así cuantificadas:

| Pérdida en unidades de \(XV_N(z)\) | Cota |
|---|---:|
| Reducir el nivel de Buchstab en \(\xi\) | \(4\cdot10^{-7}\) |
| Reducir el nivel del switching mejorado en \(\xi\) | \(3{,}7\cdot10^{-7}\) |
| Usar BV en \([T,t_*]\) | \(2{,}25\cdot10^{-6}\) |
| Congelar el corte de Buchstab, redondear los pesos y usar la semilla finita | \(1{,}8\cdot10^{-8}\) |

Para verificar la primera fila, con \(c=1/2-\xi\) la integral de Buchstab telescopa a
\[
LM_\xi=\frac{\alpha}{c}\left[s f(s)-\frac12\right]+O(10^{-10}),
\qquad s=\frac c\alpha+\frac12.
\]
La identidad es \((s f(s))'=F(s-1)\). El error de la semilla a \(a_0=1/500\) se acota por \(s(F(s)-f(s))=2e^\gamma\rho_{\mathrm D}(s-1)\), donde la función de Dickman satisface \(\rho_{\mathrm D}(u)\le1/\lfloor u\rfloor!\). La segunda fila usa \(|F'|\le1\) para \(s\ge2\), y cuesta a lo sumo \(\xi\log(T/\alpha)/(2\alpha)\). En la tercera, los dos argumentos de \(F\) superan \(2\) y difieren en menos de \(0{,}08\), lo que da \(0{,}04(t_*-T)/T\). En la última fila elijo \(\varepsilon\) para que el error fijo de (1) sea inferior a \(10^{-10}\). La razón de productos de Buchstab y este error cuestan conjuntamente menos de \(1{,}7\cdot10^{-8}\), ya que \(\int_{a_0}^\alpha\alpha\,dt/t^2=55{,}25\).

Como comprobación numérica, antes de esas pérdidas, con corte ideal en \(t_*\),
\[
0{,}99773305<LM_0<0{,}99773393,\qquad
0{,}84789507<Q_0<0{,}84789674,\qquad
\alpha e^\gamma c_3<0{,}04152958 .
\]
Estas cotas se obtienen por sumas de extremos. Para reproducir las dos primeras, escriba \(h(u)=\log(u-2)/(u-1)\). En \(LM_0\), con \(s=89/18\), se integra \(h(u)\log((s-1)/u)\) entre \(3\) y \(s-1\). En el switching, sobre cada tramo \([a,b]\) con argumento \((c-dt)/\alpha\), el término base es \(\alpha e^\gamma[K(b)-K(a)]\), con \(K(t)=c^{-1}\log(t/(c-dt))\). Si \((c-da)/\alpha>3\), se añade
\[
\alpha e^\gamma\int_3^{(c-da)/\alpha}
h(u)\left[K\!\left(\min\!\left(b,\frac{c-\alpha u}{d}\right)\right)-K(a)\right]du.
\]
En estos productos \(h\) crece y el segundo factor decrece. Bastan \(2^{16}\) paneles por integral y \(2^{18}\) para el integrando decreciente de \(c_3\). La serie de \(\log x\) en \((x-1)/(x+1)\), con 33 términos, acota el error de cada logaritmo por \(10^{-16}\) en \([1/4,4]\). El coste total es inferior a \(3{,}04\cdot10^{-6}\), de donde sale el \(0{,}14983325\) anunciado.

Finalmente, la prueba anterior de la cola da \(U_3<4-0{,}46+31\cdot10^{-4}+[31/(9e^\gamma)]10^{-4}<3{,}543294\). Con la normalización de E.1 queda
\[
2c_1(N)\ \ge\
(0{,}0026817-o(1))XV_N(z)
-\sum_{\ell<N,\ \ell\ {\rm primo}}\lambda(N-\ell)w_N(N-\ell).
\]
**H-\(\lambda\) sigue abierta.** Para estos pesos basta demostrar que la última suma es a lo sumo \(0{,}00265\,XV_N(z)\) para cada \(N\) par suficientemente grande. [Cota de la cola y criterio unilateral](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ccf349c8210debc1a948dced50af8bdfaec99c5f)

**Alcance.** Este es el enunciado para los pesos construidos en la nota y las escalas empleadas, no una lectura uniforme de todos los casos de (6.12). La cota unilateral debe demostrarse para estos mismos pesos; cambiar los pesos requiere volver a comprobarla. La diferencia aritmética conservadora es 0,14983325 − 3,544·0,04152958 = 0,00265241848.
