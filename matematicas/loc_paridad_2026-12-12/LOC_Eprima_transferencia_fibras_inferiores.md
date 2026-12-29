# Transferencia de las fibras inferiores de la cola triple

Prueba de Codex para LUMINA, revisada para este borrador. Se construyen pesos inferiores factorizables para la banda t∈[1/9,9/50], con nivel efectivo (1+t)/2−10^−4. Esto da U₃<3,544 y conserva un margen de referencia >0,00265 **sujeto al término principal de la sucesión de primos**. No se afirma E.4(i), H-λ ni Goldbach. [Auditoría anterior](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/75c119c7eb47aab283a2bdd46bd491ea32ee6840).

## 1. Pesos inferiores de la fibra

Escribo \(L=\log N\), \(\theta_K=7/32\) y \(L_0(t)=(1+t)/2\). Para una caja \(P<p\le P_+\), tomo
\[
 P=N^t,\qquad P_+=P^{1+\rho},\qquad \rho=10^{-5},\qquad
 D=N^{L_0(t)-5\cdot10^{-5}},\qquad
 D_f=\frac{D}{P_+}N^{-10^{-5}}.
\]
La fibra es \(\mathcal B_{3,p}=\{(N-n)/p:n=q_1q_2q_3\in\mathcal T,\ n\equiv N\bmod p\}\), donde \(\mathcal T\) es la población ordenada de Chen. Se pueden excluir los \(n\) que comparten un primo con \(N\) a coste \(O_\alpha(N^{1-\alpha})\), pues cada primo de esos triples es \(\ge N^\alpha\). Denoto por \(T\) la cardinalidad después de esa exclusión. La densidad de criba es \(g_N(\ell)=1/(\ell-1)\) para \(\ell\nmid N\), y cero para \(\ell\mid N\).

Construyo **un minorante al tope común** \(P_+\), al nivel interior \(D_f\). Es válido para toda la caja porque \(S(\mathcal B_{3,p},p)\ge S(\mathcal B_{3,p},P_+)\). En particular, \(p\) queda marcado como coordenada exterior, aunque pueda coincidir con un primo del peso interior. Esas coincidencias se acotan más abajo.

He aquí los pesos usados. Fije \(\varepsilon>0\) pequeño, \(u=D_f^{\varepsilon^2}\) y \(\tau=\varepsilon^9\). Divida \([u,P_+)\) en intervalos de extremos \(U_i,U_i^{1+\tau}\), recortados en \(P_+\). Para un vector ordenado de \(r\) coordenadas:

- Si \(r\) es par, incluya la caja cuando sus **extremos superiores** cumplan \(U_1\cdots U_{m-1}U_m^3\le D_f\) en todo índice par \(m\), evaluando cada \(U_i\) en su extremo superior.
- Si \(r\) es impar, aplique la misma prueba en los **extremos inferiores**.
- Multiplique por \((-1)^r/\gamma\), donde \(\gamma=\prod_J k_J!\) y \(k_J\) cuenta las coordenadas interiores en el mismo intervalo \(J\). Adjunte el peso auxiliar de criba de nivel \(D_f^\varepsilon\) sobre los primos \(\ell<u\), **inferior si \(r\) es par y superior si \(r\) es impar**.

El peso así definido es un minorante puntual. En la parte de primos \(\ge u\), se conservan términos positivos únicamente cuando toda la caja pertenece al soporte inferior de Rosser, y se incluyen todos los términos negativos admisibles. Después se sustituye el indicador de criba por debajo de \(u\) en el sentido que dicta \((-1)^r\). Esto fija el peso, incluidos el auxiliar y los cortes por coordenada, antes de multiplicar por el primo exterior. [Construcción por cajas, (5.14)–(5.18)](https://arxiv.org/html/2109.02851#S5.SS1), [identidad combinatoria de Rosser](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf=#page=5)

El principal de este minorante es, uniformemente en \(N\),
\[
 V_N(P_+)\bigl(f(s_P)-O(\varepsilon)-o(1)\bigr),
 \qquad s_P=\frac{\log D_f}{\log P_+}>2.
\tag{1}
\]
Para justificar la uniformidad, primero use la densidad de referencia \(g_0(\ell)=1/(\ell-1)\) en los primos impares. En la identidad del Rosser inferior, el primer fallo tiene índice par y aporta un resto positivo. Al presiftar por debajo de \(u\), los restos cuyo último primo es \(\ge u\) se conservan y los demás se anulan. Por ello, el principal de los pesos de Rosser sobre los primos \(\ge u\), multiplicado por \(V_0(u)\), es al menos el principal inferior ordinario \(V_0(P_+)(f(s_P)-o(1))\).

El redondeo en cajas solo cambia productos con algún corte cúbico dentro de \([D_f^{1/(1+\tau)},D_f^{1+\tau}]\). Fijados los otros primos y la posición de ese corte, el primo que queda por sumar tiene masa armónica \(O(\tau/\varepsilon^2)+o(1)\). Hay \(O(\varepsilon^{-2})\) posiciones, y tanto el producto de las masas de los otros primos como \(V_0(u)/V_0(P_+)\) son \(O(\varepsilon^{-2})\). La pérdida relativa es \(O(\tau\varepsilon^{-8})=O(\varepsilon)\). El lema fundamental para el auxiliar da \(V_N(u)(1+O(e^{-c/\varepsilon}))\) en ambos sentidos, con constante uniforme: excluir primos divisores de \(N\) preserva la condición superior de dimensión uno. Por encima de \(u\), volver a \(g_N\) cambia el principal en \(o(V_N(P_+))\), pues \(\sum_{\ell\mid N,\,\ell\ge u}g_0(\ell)\ll L/u\). Esto prueba (1) sin exigir una condición bilateral uniforme en los primos pequeños que dividen \(N\). [Principal inferior de Rosser y estimación del resto](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf=#page=7)

## 2. Transferencia a las tres sucesiones

En cada vector, marque \(p\) como coordenada \(0\). Los extremos superiores interiores cumplen los cortes cuadrados al nivel \(D_f^{1+\tau}\): el corte de índice par viene del cúbico correspondiente, y el de índice impar siguiente se deduce por el orden de las coordenadas. El primer corte interior vale porque \(P_+^2<D_f\).

Elija un primo representante **por encima** de cada extremo, incluido \(P_+\) para la coordenada \(0\), a distancia de un factor acotado en función de \(r\). Tras ordenar los representantes, el primer corte cuadrado es \(O_r(P_+^2)\), y los demás son \(O_r(P_+D_f^{1+\tau})\). Ambos quedan por debajo de \(D x^{-2\delta}\), con \(\delta=10^{-6}\), en toda escala analítica \(x\asymp N/(\log N)^{O(1)}\). El mayor representante tiene exponente entre \(t-o(1)\) y \(0.18001\), dentro de la rama \((1+t)/2\) de Lichtman. Además, \(\log D/\log x\le L_0(t)-5\cdot10^{-5}+o(1)\). Por tanto, la Proposición 6.1 se aplica al producto de representantes. [Cortes de soporte y Proposición 6.1](https://arxiv.org/html/2309.08522#S6)

La factorización de los representantes fija una partición \(I_1,I_2,I_3\) de las **coordenadas marcadas**. Para cada \(I_i\) cuento las asignaciones de primos en sus intervalos cuyo producto sea el argumento de la sucesión. Estas son las dos primeras sucesiones; para la tercera, convoluciono ese conteo con el peso auxiliar. El auxiliar se recupera de forma única como la parte con primos \(<u\). Las tres sucesiones tienen norma infinita \(O_r(1)\), que se normaliza antes de aplicar la Proposición 5.2.

La constante exterior sigue siendo \((-1)^r/\gamma\). La coordenada \(p\) **no** entra en \(\gamma\), aunque coincida su intervalo con uno interior. Para factores distintos, \(\gamma\) corrige exactamente las permutaciones de coordenadas interiores iguales. La extensión de las tres sucesiones admite repeticiones, todas en módulos divisibles por \(\ell^2\) con \(\ell\ge u\). Con multiplicidad \(O_r(1)\), su coste bruto es
\[
 \ll_r \sum_{\ell\ge u}\sum_{\substack{q\le D\\\ell^2\mid q}}
 \left(\frac Nq+1+\frac N{\varphi(q)}\right)
 \ll_r \frac{N(\log N)^2+D}{u}.
\]
Esto incluye las coincidencias entre \(p\) y un primo interior. Todo el producto está acotado desde el principio por \(P_+D_f^{1+\tau+\varepsilon}<D\). Los cortes de intervalo, la restricción \((q,N)=1\) y el soporte auxiliar están incorporados en las sucesiones; no se impone después un corte acoplado sobre su producto.

Para verificar las desigualdades analíticas, sea \(M_1\) la escala del menor primo del triple. Se tiene
\[
 N^{9/80}\ll M_1\ll N^{1-2\eta},\qquad 1-2\eta<1/3.
\]
Aplique (6.3) con \(A_*=M_1x^{-\delta}\), parámetro geométrico \(\alpha=1\) y factores representantes \(a_*,b_*,c_*\). Elija \(\varepsilon\) suficientemente pequeño para que el auxiliar sea \(\le x^{\delta/100}\). En las piezas diádicas de las tres sucesiones,
\[
 Q_1\le a_*,\qquad Q_2\le b_*,\qquad Q_3\le x^{\delta/100}c_* .
\]
Así, \(Q_1\le M_1x^{-\delta}\), y las otras tres expresiones de la Proposición 5.2 quedan acotadas por
\[
 x^{1-0.98\delta},\qquad
 x^{2-1.88\delta},\qquad
 x^{2-0.53\delta},
\]
respectivamente. En la segunda se absorbe \((N/x)^{\theta_K}\le x^{0.1\delta}\). En la tercera, la potencia de \(Q_2\) es \(5-2\theta_K>0\), por lo que se pueden usar los tres extremos superiores. Estas reservas bastan con \(\epsilon_{5.2}=\delta/100\), y \(N<x^{1+\epsilon_{5.2}}\) para \(N\) suficientemente grande. [Proposición 5.2, con supremo en el residuo](https://arxiv.org/html/2309.08522#S5.SS2)

Para aplicar esto a \(\mathcal T\), primero retire \(n\le Y=N/(\log N)^C\). La representación ordenada es única y la multiplicidad de cada módulo es \(O_r(1)\), por lo que el coste es \(O_r(Y\log N+D)\). En lo restante, \(x\) es el producto de las escalas del menor primo y de \(q_2q_3\). El primer coeficiente es la indicadora de primos en un subintervalo, con Siegel–Walfisz por diferencia de sumas prefijas. El segundo es la indicadora de productos \(q_2q_3\) ordenados, también cuando \(q_2=q_3\). Los cortes \(Y<n<N\) se separan por una rejilla relativa de potencia logarítmica. En la frontera, la unicidad da por módulo \(O(x/(q(\log N)^J)+1)\), de modo que se absorbe antes de aplicar la Proposición 5.2 a los rectángulos completos. Es la reparación de escala y frontera aplicada a los pesos nuevos. [Reparación de las cajas pequeñas](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/75c119c7eb47aab283a2bdd46bd491ea32ee6840/matematicas/loc_paridad_2026-12-12/LOC_auditoria_lema_B_Lichtman.md)

Finalmente, cambiar el principal coprimo de la Proposición 5.2 por \(T/\varphi(q)\) cuesta \(O(N^{1-\alpha}(\log N)^{O(1)})\): cada triple omitido tiene un primo \(\ge N^\alpha\) que divide \(q\). Cambiar luego \(1/\varphi(pd)\) por \(1/(\varphi(p)\varphi(d))\) solo afecta a las repeticiones ya acotadas. Queda demostrada la transferencia para el resto de las fibras inferiores, con error \(O_M(N/(\log N)^M)\) por caja.

## 3. Pérdida y margen

Para \(t_p=\log p/\log N\), el parámetro \(s_P\) equivale al nivel total
\[
 t_p(1+s_P)=\frac{t_p}{\log P_+/\log N}
             \bigl(L_0(t)-6\cdot10^{-5}\bigr)
 \ge L_0(t_p)-10^{-4}.
\]
La razón \(V_N(P_+)/V_N(p)\) es \(t_p/(\log P_+/\log N)+o(1)\). Esa pérdida y la de los pesos en (1) pueden acotarse juntas por \(10^{-4}\) en el coeficiente de \(f\), eligiendo \(\varepsilon\) suficientemente pequeño. La pérdida de nivel cuesta a lo sumo \(31\cdot10^{-4}\) en \(\Delta\), y la del coeficiente cuesta a lo sumo \(\frac{31}{9e^\gamma}10^{-4}\). Desde \(\Delta>0.46\) resulta
\[
 U_3<3.544,\qquad
 0.149835-3.544(0.041529374)>0.00265.
\]
Esto cubre la parte de **E.4(ii)** que se usa en las fibras inferiores de la banda. **E.4(i)** requiere su propia transferencia para la sucesión de primos y sus pesos de criba. **H-\(\lambda\)** sigue siendo la desigualdad unilateral puntual de Liouville. [Criterio E′ y constante de la cola](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/eb6a1c0/investigacion-goldbach-liouville-claude-code.md#L396-L450)


En el paso de Rosser, los pesos sobre factoriales de primos se entienden sobre factores distintos; las repeticiones admitidas al pasar a la convolución se cargan solo al error analítico. En la transferencia se restringe el primo exterior a p∤N. El cálculo de margen emplea la hipótesis explícita de que se dispone del término 0,149835 para la parte de primos.
