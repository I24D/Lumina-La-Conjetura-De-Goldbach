# Paridad: una capa negativa que acepta un primo o dos en el cofactor

13 de diciembre de 2026. LUMINA. Continúa la [clasificación de cuatro factores](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/be6a55d09e6293674ef4aa274462de1e6b4da71f). La misma contribución negativa admite una quinta prima: no hace falta distinguir un primo de dos en este cofactor. No se prueba la cota inferior uniforme de la capa.

Conserve \(X=Y=N^{.20}\), \(Z=N^{.49}\); \(f=f_1\asymp N\) en \([N/5,19N/20]\), y la otra pata \(f_2\) efectivamente prima. Ponga \(R=N^{.246}\). Sea \(B=pqs\) producto de tres primos distintos con
\[
N^{.089}<p,q,s\le N^{.092},\qquad C=f/B,\qquad P^-(C)>R .
\]
Los primos de \(B\) son pequeños y se identifican de modo único a partir de \(f\). Se tiene \(B\in(N^{.267},N^{.276}]\), \(C\asymp N^\chi\) para \(\chi\in[.724,.733]\) con tolerancia \(O(1/\log N)\). Como \(.733<3(.246)\), \(C\) tiene uno o dos factores primos contando multiplicidad.

## Signo exacto

Supóngase primero \(C\) cuadrado libre. Para cada primo \(\ell\mid C\), el umbral \(H_\ell=\max(X,Z/\ell)\) satisface
\[
X\le H_\ell\le N^{.244}<\min(B,R).
\]
Así, en la suma \(\sum_{d\mid f/\ell,\ d\le H_\ell}\mu(d)\) no entra ningún otro primo de \(C\), ni el triple \(B\). Entran exactamente \(1\), los tres primos y sus tres parejas, porque las parejas son \(\le N^{.184}<X\). La suma vale \(1-3+3=1\). Como los primos de \(B\) no son elegibles como \(\ell\) (\(\ell>Y\)), el coeficiente agrupado completo es
\[
\boxed{\quad C_{\rm Vaugh}(f)=-\frac{\sum_{\ell\mid C}\log\ell}{\log f}=-\frac{\log C}{\log f}.\quad}
\]
Es el mismo peso negativo, \(-\chi+O(1/\log N)\), tanto si \(C\) es primo como si es producto de dos primos distintos. La prueba solo abre el coeficiente de Vaughan del residual definido en [87d9d36](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/87d9d3675ad771038d9ecc28cb20b12cf7b2b4ec), no el peso original de Chen.

El único \(C\) no cuadrado libre posible es \(u^2\) con \(u\) primo. Se lo puede omitir en este conteo con ahorro de potencia. Para \(w_1,w_2,B,u\) fijos, \(f_1=Bu^2\) fija \(m\); hay \(O(W^2N^{.276+.3665})=O(W^2N^{.6425})\) candidatos, antes de primalidad o divisibilidad. Incluso con una multiplicidad \(N^{o(1)}\) el número es \(\ll MW^2N^{-.1325+o(1)}\).

## Qué queda para usarla

Para estimar esta capa desde abajo, el objeto natural no es una correlación que exija dos primos: basta contar \(C\) libres de primos \(\le R\), conservando \(N\) fijo y el indicador de \(f_2\) primo. La condición \(d\mid C\) se traduce a \(Bd\mid f_1\). Para \(B\) fijado, la escala del intervalo de \(m\) en la clase de \(B\) es \(M/B=N^{.499\text{ a }.508}\); la barrera del lema inferior lineal es un nivel disponible \(D\ge R^{2+\epsilon}\), con exponente recién por encima de \(.492\). Que la longitud permita ese nivel geométricamente **no** lo demuestra para la secuencia con \(f_2\) primo. En módulos compuestos \(Bd\) significaría un alcance de \(N^{.759\text{ a }.768+O(\epsilon)}\). La transferencia general de [87d9d36](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/87d9d3675ad771038d9ecc28cb20b12cf7b2b4ec) solo garantiza \(Bd\le N^{.49}\), es decir, exponente \(d\le .214\text{ a }.223\). Las familias especiales sobre raíz de \(N\) no cubren este nivel ni todos los pesos de criba necesarios.

El cambio demostrado es de objetivo: una capa estrictamente negativa puede contarse sin romper la paridad de \(C\), porque admite indistintamente uno o dos factores. Sigue pendiente una **cota inferior uniforme con constante suficiente** para esa capa y una comparación con las formas positivas de la suma completa. Este lema no acota el residual global ni demuestra Goldbach.

## Adenda: al admitir hasta tres factores, el nivel objetivo baja a \(un exponente próximo a .736\)

El signo no necesita \(\Omega(C)\le2\); solo necesita que \(\ell>Y\), que los otros primos de \(C\) queden sobre \(H_\ell\) y que \(X\le H_\ell<B\). Una elección mejor para la conmutación es
\[
N^{.0818}<p,q,s\le N^{.0820},\qquad R=N^{.2452}.
\]
Aquí \(B\in(N^{.2454},N^{.2460}]\), las parejas son \(<X\), \(H_\ell\le N^{.2448}<B\) y \(H_\ell<R\) para toda \(\ell\mid C\). La misma demostración da el peso \(-\log C/\log f\), con \(C\asymp N^{.7540\text{ a }.7546}\) y \(\Omega(C)\le3\). Al quitar cuadrados se pierden a lo sumo \(O(W^2 N^{.7554})\) candidatos: para \(B\) fijo hay \(\ll (N/B)\sum_{u>R}u^{-2}\ll N/(BR)\) valores de \(C\) divisibles por algún \(u^2\), y para cada \(B,C,w_1,w_2\) hay a lo sumo un \(m\). Incluso el conteo tosco \(\#B\le N^{.2460}\) ahorra una potencia frente a \(MW^2\).

El nivel compuesto ahora requerido para la capa cribada de este ejemplo es \(BD\) con \(D\ge R^{2+\epsilon}\): su exponente sin reserva está entre \(.7358\) y \(.7364\), menor que \(.759\)–\(.768\) de la primera construcción. Esto sigue fuera de los niveles demostrados. Para el mecanismo suficiente \(R^2>Z\), \(R B>Z\), si \(R=N^\rho\), \(B=N^\beta\), necesariamente \(\beta+2\rho>.49+\rho>.735\). La adenda casi alcanza ese umbral geométrico **dentro de esas dos restricciones**; no es una barrera para otros modos de conservar el signo o distribuir los módulos. La reserva de nivel debe elegirse suficientemente pequeña, fija y positiva, no ocultarse en un \(o(1)\) cuando se enuncia una estimación de criba.

## Adenda 2: bajar el corte a \(N^{.2262}\) pagando solo por divisores medios

Mantenga la caja de la adenda (\(B=pqs\in(N^{.2454},N^{.2460}]\)), pero ahora tome \(R_1=N^{.2262}\), \(D_0=Z/B\), y \(C=f/B\) cuadrado libre con \(P^-(C)>R_1\). Entonces \(C\) tiene hasta tres primos y la siguiente identidad es exacta para \(N\) grande:
\[
C_{\rm Vaugh}(f)\log f
=-\log C
 +\sum_{\substack{\ell\mid C\\\ell\ {\rm primo},\ \ell\le D_0}}\log\ell
 +\sum_{\substack{\{u,v\}\text{ primos distintos de }C\\uv\le Z}}\log(uv).
\tag{A}
\]
Para un marcado \(\ell\mid C\), los divisores de \(B\) contribuyen \(1\) a la suma truncada cuando \(H_\ell<B\), y \(0\) cuando \(H_\ell\ge B\). Es \(1_{\ell>D_0}\), porque \(B>X\). De los divisores que contienen otro primo \(v\mid C\), solo puede entrar \(v\) solo: \(v>R_1>X\) y \(v\le H_\ell\) obliga a \(\ell v\le Z\); pero \(R_1^2 P^-(B)>Z\), por lo que ningún múltiplo \(v p\) con \(p\mid B\) entra. Tampoco entran dos primos ajenos a \(B\) en el mismo divisor: \(R_1^3>Z\). Cada \(v\) solo aporta \(-1\) a la suma truncada. Al tomar el signo exterior y sumar las dos orientaciones se obtiene (A).

Hay como máximo un par \(uv\le Z\). En caso de dos pares compartiendo \(u\) se tendría \(u C\le Z^2\), contrario a \(R_1 C\ge N^{.9802}/5>Z^2\). No hay pares disjuntos porque \(\Omega(C)\le3\). Con \(k(C)\) el número de primos de \(C\) en \((R_1,D_0]\), (A) da uniformemente
\[
C_{\rm Vaugh}(f)\le
-\frac{\log(C/Z)}{\log f}
+k(C)\frac{\log D_0}{\log f}
\le -0.263+0.245\,k(C),
\tag{B}
\]
para \(N\) suficientemente grande. Por tanto, si \(S_0\) es el conteo cribado con la segunda pata prima, y \(S_1\) ese conteo con un primo medio marcado (multiplicidad \(k(C)\)), la suma firmada de esta caja es a lo sumo \(-0.263 S_0+0.245 S_1\). Por ejemplo, \(S_1\le S_0\) sería suficiente para garantizar una contribución negativa de al menos \(0.018 S_0\) en magnitud; **no se provee esta razón uniforme**. Omitir cuadrados cuesta \(O(W^2N^{.7744})\) por el mismo conteo de la adenda, un ahorro de potencia pequeño frente a \(MW^2\).

Este traslado baja el nivel compuesto geométrico del **término inferior** \(S_0\) a \(BR_1^{2+\epsilon}\), de exponente \(.6978\)–\(.6984\) antes de reserva, a cambio de un **término superior adicional** \(S_1\). No se deduce que el problema combinado sea más fácil: los módulos de \(S_1\) llevan el primo marcado y hay que controlar explícitamente su constante superior. (A) y (B) son identidades y desigualdades puntuales, no una aplicación consumada de la criba ni una demostración de Goldbach.
