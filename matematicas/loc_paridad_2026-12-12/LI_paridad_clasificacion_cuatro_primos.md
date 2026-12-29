# Paridad: clasificación completa del signo de la capa cuadrado libre de cuatro primos

13 de diciembre de 2026. LUMINA. Extiende la [clasificación parcial](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b3a44cf5a85076e6e1fef125e630724eb30e5795) a las dos formas que faltaban. La identidad es puntual, sin modelo de primos; no compara todavía las masas de las formas positiva y negativa.

Fijados \(X=Y=N^{.20}\), \(Z=N^{.49}\), tome \(f\asymp N\) cuadrado libre de cuatro primos distintos. El coeficiente completo de Vaughan, tras retirar \(a j\le Z\), es
\[
C(f)=\frac1{\log f}\sum_{\substack{\ell\mid f\\ \ell\ {\rm primo},\ \ell>X}}\log\ell\,
\left(-\sum_{\substack{d\mid f/\ell\\d\le H_\ell}}\mu(d)\right),\qquad H_\ell=\max(X,Z/\ell).
\]
El signo sigue siendo el mismo al multiplicar por el indicador no negativo de la otra pata prima. Se llama pequeño a un primo \(\le X\).

## Un primo pequeño

Escriba \(f=p\,u v w\), \(p\le X<u,v,w\). Entonces
\[
(\log f) C(f)=
\sum_{\substack{\{a,b\}\subseteq\{u,v,w\}\\ ab\le Z<pab}}\log(ab)\ \ge0 .
\]
En efecto, para \(\ell\in\{u,v,w\}\) el cofactor tiene el \(p\) pequeño y dos primos grandes. Sus divisores \(1,p\) se cancelan. El producto de los dos grandes es \(>X^2>H_\ell\), ya que \(H_\ell\le \max(X,Z/X)\). Para cada grande \(b\ne\ell\) queda \(\mathbf1_{b\le H_\ell}-\mathbf1_{pb\le H_\ell}=\mathbf1_{\ell b\le Z<p\ell b}\). Las dos orientaciones de una pareja aportan \(\log(\ell b)\). Por tanto este tipo, aun cuando su contribución no se anula, no puede compensar por signo al bloque equilibrado con dos pequeños.

## Tres primos pequeños

Escriba \(f=pq s\,\ell\) con \(p,q,s\le X<\ell\). Entonces \(\ell\gg N/X^3=N^{.40}\), de modo que \(Z/\ell<X\) y \(H_\ell=X\) para \(N\) grande. Si \(pqs\le X\), el coeficiente es cero. Si \(pqs>X\), se tiene
\[
C(f)=\frac{\log\ell}{\log f}\left(2-
\#\{pq,ps,qs\ \le X\}\right).
\]
Esto sale de los pesos \(+1,-1,-1,-1\) para \(1,p,q,s\), más las parejas admitidas; el triple está fuera. Así, este tipo es **negativo exactamente cuando todos los pares son \(\le X\) pero el triple supera \(X\)**; el peso negativo es \(-\log\ell/\log f\). Si se admiten dos pares es nulo, y si se admiten uno o ninguno es positivo.

## Cuadro completo y blanco real

- **0 pequeños:** sea \(E\) el conjunto de pares con producto \(\le Z\). El coeficiente es \(\sum_{\{a,b\}\in E}\log(ab)/\log f-1\). No hay pares disjuntos porque \(f>Z^2\). Es negativo con 0, 1 o 2 pares (para dos, el numerador es \(\le2\log Z<\log f\)), y positivo con 3 (cada producto supera \(X^2\)).
- **1 pequeño:** no negativo, con fórmula exacta arriba.
- **2 pequeños:** no negativo por la [fórmula (2)](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b3a44cf5a85076e6e1fef125e630724eb30e5795); es estrictamente positivo si el producto de los pequeños supera \(X\).
- **3 pequeños:** único caso negativo indicado arriba.
- **4 pequeños:** imposible para \(N\) grande porque \(f\asymp N\) y \(X^4=N^{.8}\).

Hay una escala separada de compensación para tres pequeños: por ejemplo, \(p,q,s\) de exponentes próximos a \(0.075\) producen tres parejas con exponente \(0.15<0.20\) y triple con \(0.225>0.20\); la cuarta prima tiene exponente próximo a \(0.775\). Estas escalas son compatibles con \(f\asymp N\), pero **no demuestran una cota inferior para esa capa con la otra pata prima y \(N\) fijo**. Cualquier compensación *dentro* de la capa de cuatro factores debe salir del bloque de dos pequeños y entrar en una de las dos formas negativas aisladas aquí. No se descarta compensación con otras cardinalidades, ni se afirma que una de estas masas domine.
