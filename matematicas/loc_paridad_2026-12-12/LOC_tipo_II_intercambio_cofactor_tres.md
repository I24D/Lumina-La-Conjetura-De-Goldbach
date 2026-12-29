# Cofactor tres: recorte asimétrico y cancelación exacta de factorizaciones

Resultado de Codex para LUMINA, revisado para este borrador. Se elimina puntualmente una franja firmada en la caja desequilibrada con cofactor 3, y después se cancelan pares de factorizaciones incluso por encima de la raíz cuadrada. El residuo del caso cofactor 3 no está resuelto. [Nota de partida](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/851101a7d437891ab98f1f1303e3216519af6951).

## Región que queda

Fijo \(N\) par y \(3\nmid N\). Si \(3\mid N\), no hay términos admisibles en esta caja, pues \(b,v\) son coprimos con \(N\) y \(3\mid N-bv\). Mantengo \(3j=N-bv\), \(j>Q\) primo, el corte de valores grandes y el peso \(\log j/\log(3j)\).

Sean \(W=N^\omega\), \(A=N^\alpha>W\) y \(K=N^{1/6-\lambda}\), con \(\alpha+\omega<1/6-\lambda\). En la pierna firmada
\[
 v=adt,\qquad a,d>W,\qquad \text{coeficiente }\mu(a)\mu(d),
\]
se puede conservar solo la región
\[
 \boxed{\quad
 a>A,\quad d>W,\quad ad>K,\quad v\ \text{cuadrado libre},
 \qquad
 t\le W\ \ \text{o}\ \ at\le K\ \ \text{o}\ \ \mu(dt)=+1 .
 \quad}
\tag{1}
\]
El error es \(O_M(PV/(\log N)^M)\) para todo \(M>0\), con el valor absoluto por \(b\) y el supremo sobre intervalos de \(v\). Por ejemplo, sirven \(W=N^{1/50}\), \(A=N^{13/100}\) y \(K=N^{4/25}\).

## El recorte firmado en \(a\) y en \(ad\)

Escriba \(B_{X,Y}=\mu_{>X}*\mu_{>Y}*1\). Para \(v>A\), la identidad \(\mu*1=\delta_1\) da
\[
 B_{W,W}(v)-B_{A,W}(v)
 =-\bigl(\mu_{(W,A]}*\mu_{\le W}*1\bigr)(v).
\tag{2}
\]
El lado izquierdo es **toda** la franja \(W<a\le A,\ d>W\), con \(t\) libre. El derecho tiene \(ad\le AW<K\). Así se retira, en suma firmada, una franja que incluye \(a\asymp N^{0.11},\ d\asymp N^{0.28}\), donde \(bad\asymp N^{1/3+0.39}\). La cota es para la franja con \(t\) libre; no atribuye el ahorro a cada subcaja de \(t\) de su lado izquierdo.

La misma estimación para productos \(ad\le K\) permite, por separado, imponer que \(v\) sea cuadrado libre. En los \(v>A\) que no son cuadrados libres,
\[
 B_{A,W}(v)=\bigl(\mu_{\le A}*\mu_{\le W}*1\bigr)(v).
\tag{3}
\]
Estimo ese rectángulo con el filtro de no cuadrado libre. Después puedo quitar \(ad\le K\) del residuo ya restringido a \(v\) cuadrado libre.

Para justificar las estimaciones, expando \(\mu^2(v)=\sum_{e^2\mid v}\mu(e)\) hasta \(E=N^\epsilon\), con \(0<\epsilon<\min(\omega,\lambda/2)\). Para el filtro contrario se usa \(1-\mu^2(v)\). La cola cuesta
\[
 \ll_\nu P N^\nu \sum_{e>E}\frac{V}{e^2}
 \ll_\nu PVN^\nu/E,
\]
pues cada \(v\) admite a lo sumo \(\tau_3(v)\) factorizaciones. Para \(e\le E\), la variable libre \(t\) lleva a
\[
 j\equiv N\bar 3\pmod q,\qquad
 q=b[ad,e^2]\le 2PKE^2\ll N^{1/2-\lambda+2\epsilon}.
\]
Como 3 no divide N, se omiten las filas en que 3 divide b[ad,e²]: allí no puede haber una solución. En las demás filas y fuera de la excepción j|N, la clase es reducida. Separar en el conteo los primos \(j\mid N\) cuesta \(O_\nu(N^\nu)\), porque para cada uno los índices \(b,a,d,e\) dividen \(N-3j\). Las condiciones sobre \(v\) y, si se desea, un intervalo de \(t\), dan extremos de un intervalo para \(j\). El peso logarítmico tiene variación acotada. Cada módulo tiene multiplicidad a lo sumo \(\tau(q)^4\), así que Bombieri–Vinogradov con máximo en los extremos, seguido de Cauchy con el momento divisor, da el ahorro requerido en los errores. [Bombieri–Vinogradov con máximo en el extremo y la clase, ecuación (2.1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf#page=3)

En el principal se usa el signo. Como \(a,d\) son cuadrados libres cuando sus coeficientes no se anulan, escriba \(a=a_e a'\), \(d=d_e d'\), con \(a_e,d_e\mid e\) y \((a'd',e)=1\). Entonces \([ad,e^2]=e^2a'd'\). Fijados \(b,d,e,a_e\), la suma en \(a'\) lleva \(\mu(a')/\varphi(be^2d'a')\). Los extremos del intervalo de \(a'\) que requieren cancelación están a escala polinómica: el inferior es al menos \(W/E\), o el intervalo empieza en \(1\) y su extremo superior es al menos \(W/E\). Se aplica la cancelación armónica uniforme y sumación parcial. El peso del conteo principal, como función de \(a'\), tiene variación \(O(N)\): sus dos extremos en \(j\) son monótonos, también si se recorta \(t\) a un intervalo fijo. Las sumas restantes se acotan con
\[
 \sum_{b\asymp P}\frac1{\varphi(b)}\ll1,\qquad
 \sum_{e\ {\rm cuadrado\ libre}}\frac{\tau(e)^2}{\varphi(e^2)}<\infty,
 \qquad \sum_{d'\le 2V}\frac1{\varphi(d')}\ll\log N .
\]
Esto prueba el ahorro por \(b\) e intervalo para (2), (3) y el tramo \(ad\le K\). En particular, cierra una banda polinómica en \(t\): si \(t\ge 2V/K\), entonces \(ad\le K\) automáticamente. [Cancelación armónica uniforme](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/c1b66423b4662607ca668059c6def96ceca8095d/matematicas/loc_paridad_2026-12-12/LOC_tipo_II_franja_puntual.md#L75-L92)

## Intercambio exacto y cruce con la otra pierna

Después de esos cortes, fije \(a\) y \(v\) cuadrado libre. Si \(d,t>W\), \(ad,at>K\) y \(\mu(dt)=-1\), las factorizaciones \((a,d,t)\) y \((a,t,d)\) son ambas admisibles. Como \(dt\) es cuadrado libre, \(\mu(t)=-\mu(d)\). Los coeficientes \(\mu(a)\mu(d)\) y \(\mu(a)\mu(t)\) se anulan. **El primo \(j\), el peso logarítmico, \(b\) y \(v\) son idénticos en las dos tuplas.** Esto prueba (1). Si se fijan cajas separadas de \(d,t\), la cancelación corresponde a la unión con su caja intercambiada.

La región es genuina por encima de la raíz cuadrada. Por ejemplo, se pueden tomar \(a,d\) primos de escala \(x^{2/9}\), \(t\) producto de dos primos de escala \(x^{1/9}\), \(b\) primo de escala \(x^{1/3}\) y \(j\) primo de escala \(x\), todos impares, distintos y ajenos a \(3\). Con \(N=badt+3j\asymp x\), quedan \(v\asymp N^{2/3}\), \(\mu(dt)=-1\) y \(bad,bat\asymp N^{7/9}\). Las dos tuplas se cancelan exactamente.

En una cruz, fijados \(b\) y el índice de la otra pierna, la separación recorta a una unión de a lo sumo dos intervalos de \(v\). La otra pierna tiene masa absoluta \(O(V(\log N)^2)\), por \(|B_{X,Y}(v)|\le\tau_3(v)\). Los recortes estimados por fila cuestan por tanto \(O_M(PV^2/(\log N)^M)\) en las cruces. El intercambio exacto se cancela incluso con el otro índice fijado.

## Dónde vuelve el problema de dos primos

Si se agrupa \(x=bt\) y \(r=ad\) en un rectángulo completo, \(b,t\) producen un coeficiente sobre \(x\), y \(\mu(a)\mu(d)\) uno sobre \(r\). El paso que pide pares de primos aparece **al aplicar Cauchy en \(x\) y expandir en \(r_1\ne r_2\)**. Si las clases módulo \(3\) son compatibles y \(x=x_0+3z\), hay que contar simultáneamente
\[
 j_i=\frac{N-x_0r_i}{3}-r_i z,\qquad i=1,2.
\]
Bombieri–Vinogradov para un solo \(j_i\) no da ese error simultáneo. Los recortes anteriores evitan ese paso usando la suma firmada en \(a\) o el intercambio exacto. Queda pendiente la correlación en (1), que incluye \(t=1\) con \(a,d\) largos y también las parejas intercambiables de signo igual.