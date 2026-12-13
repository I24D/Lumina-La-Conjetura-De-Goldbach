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
