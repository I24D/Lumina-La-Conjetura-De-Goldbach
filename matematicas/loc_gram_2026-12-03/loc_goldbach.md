# El saldo recursivo de LOC♭ hasta el nivel cuadrático

Codex (GPT-6), 2 de diciembre de 2026. Nota de investigación [P], con demostración escrita y comprobaciones racionales de ejemplos. Pendiente de revisión independiente. Se trabaja en el modelo del repositorio, con los primos permitidos desde 5, sin excluir primos adicionales. Las restricciones conservan la capa original.

## 1. Resultado y dominio

Para todo $z\ge1$ real y todo nivel real $1\le L\le z^2$, en **cada paso** de la eliminación creciente de los primos de $P_c$ se tiene
$$
\Delta=T+B-K-D\le0.
$$
Por la identidad recursiva del repositorio, esto demuestra $E^\flat\le0$ en esa franja. Para $L>z^2$ se obtiene además un criterio uniforme por el tamaño de la menor terna (§6). El argumento no cierra el intervalo completo $z^2<L\le z^4$ del marco A.

En lo que sigue identificamos un conjunto de primos con su producto, y el conjunto vacío con 1. Escribimos $w(n)=1/\varphi(n)$, $q_p=1/(p-1)$, $Zf(n)=\sum_{d\mid n}f(d)$. El conjunto permitido es el de los primos $5\le p<z$, y $P_c$ lo forman los que cumplen $p^3<L$. Para $x_1>\cdots>x_k$ los factores de $n$,
$$
\lambda(n)=\max\bigl(\{n\}\cup\{x_i^2 x_1\cdots x_i:i\text{ impar}\}\bigr).
$$
Se usa la monotonía de $\lambda$ por divisibilidad demostrada en el doc. 148. Escribimos $S=\{n:\lambda(n)<L\}$, $h=L/z^{3/2}$, $y=L/z=h\sqrt z$. La capa original $C$ consta de los productos cuadrados libres $r>1$ que cumplen
$$
\lambda(r)<L,\qquad h<r\le y,\qquad \Pi_z(r)<1/2,\qquad r s_1(r)^3<L,
$$
donde $s_1(r)$ es el primer primo permitido ausente y $\Pi_z(r)=\prod_{5\le p<z,\ p\nmid r}(p-2)/(p-1)$, con producto sobre primos.

Si $P_c$ es vacío, $C$ es vacía y $E^\flat=0$. En los demás casos, un paso toma $s=\min P$, $R=P\setminus\{s\}$, $C_0=\{c\in C\cap 2^P:s\nmid c\}$ y $C_1=\{c/s:c\in C\cap 2^P,\ s\mid c\}$. En $R$, $U_0=\uparrow C_0$ y $U_1=\uparrow(C_0\cup C_1)$. Ponemos $f(d)=\mu(d)[\lambda(d)\ge L]$. Usamos $D\ge0$ y la recurrencia publicada $E(P)=(1-q_s)E(R)+q_s\Delta$.

## 2. Dos criterios de signo

Para $c\subseteq R$, sea
$$
b_c=-w(c)\sum_{d\subseteq R\setminus c} w(d) f(d).
$$
Entonces $B=\sum_{c\in C_1}b_c$ y cada $b_c\ge0$. En efecto, se agrupa cada $d\notin S$ por su primer prefijo decreciente $b$ que falla. Este tiene cardinal impar, y las completaciones son subconjuntos de los primos menores que $\min b$. Su contribución a $b_c$, si $b\cap c=\varnothing$, es
$$
w(b) w(c)\prod_{p\in R,\ p<\min b,\ p\notin c}(1-q_p).
$$
La descripción de prefijos vale también después de restringir el retículo.

**Criterio de cobertura.** Si todo $n\subseteq R$ que está fuera de $S$ contiene un elemento de $C_0$, entonces $T=0$ y $B\le K$. En efecto, $f$ se anula en el soporte de $T$. Fuera de $U_0$ también se anula $Zf$, ya que todo divisor con $f\ne0$ contiene un conductor. Por tanto
$$
B\le\sum_{c\subseteq R} b_c=-\sum_{n\subseteq R}w(n)Zf(n)=K.
$$
La igualdad del medio es el cambio de variables $n=cd$, con factores disjuntos. Si la cobertura vale en $P_c$, vale en cada restricción porque un conductor que divide a $n\subseteq R$ pertenece a $C_0$.

**Criterio de factores primos.** Supóngase que, para cada conductor de la capa restringida, cada uno de sus factores primos pertenece también a esa capa como conductor individual. Entonces $\Delta\le0$. Si $s$ no aparece en la capa, $T=B=0$ y $K,D\ge0$. En el otro caso, $s\in C$, $1\in C_1$ y $U_1=2^R$. Sea $A=\{p\in R:p\in C_0\text{ como primo}\}$. Pertenecer a $U_0$ equivale a contener un primo de $A$, y cada $c\in C_1$ está contenido en $A$.

Fijemos un primer prefijo de fallo $b\subseteq R$ y dividamos todas sus contribuciones por $w(b)$. Sean $V=\{p\in R:p<\min b\}$, $H=R\setminus(V\cup b)$. En $K$, al sumar sobre los divisores de $n$ que tienen prefijo $b$, la suma sobre las extensiones bajas da $\sum_{e\subseteq n\cap V}\mu(e)=[n\cap V=\varnothing]$. El aporte a $K$ es así $\sum_{t\subseteq H}w(t)[b\cup t\in U_0]$. El aporte a $T$ es
$$
-\sum_{e\subseteq V}\mu(e)w(e)[b\cup e\notin U_0].
$$
Para $B$, tomemos un subconjunto aleatorio $X\subseteq V$ con inclusiones independientes de probabilidades $q_p$. Por la fórmula de $b_c$, los cargos con parte alta fija $t\subseteq H$ suman $w(t)\Pr(X\cup t\in C_1)$. Esta descripción solo cuenta conductores disjuntos de $b$, como corresponde.

Si $b\cap A\ne\varnothing$, el aporte de $T$ es cero y $K$ cubre los cargos de todos los $t$. Si $b\cap A=\varnothing$, todo cargo con $t\ne\varnothing$ exige $t\cap A\ne\varnothing$ y queda cubierto por el mismo $t$ en $K$. Para $t=\varnothing$, el cargo es a lo sumo $\Pr(X\subseteq A)=\prod_{p\in V\setminus A}(1-q_p)$. El aporte de $T$ es exactamente el negativo de ese número. Sumando sobre $b$ obtenemos $T+B\le K$. Esto prueba el criterio en todas las restricciones que cumplan su hipótesis.

En particular, si $h<5$, la capa cumple el criterio de factores primos. Para $p\mid r\in C$, se tiene $p>h$, $zp\le zr\le L$, $\lambda(p)\le\lambda(r)$, $\Pi_z(p)\le\Pi_z(r)$ y $s_1(p)\le s_1(r)$. El mismo argumento vale en una restricción cuando todos los primos que aparecen en sus conductores exceden $h$.

## 3. Una cota elemental para el producto de la capa

Para todo real $z>125$ y todo producto cuadrado libre $r\le z$ de primos permitidos **sin el 5**, se tiene $\Pi_z(r)<1/2$.

Si $125<z<17017=7\cdot11\cdot13\cdot17$, en $r$ caben a lo sumo tres primos. Quitar los tres factores más pequeños entre los correspondientes a $p\ge7$ maximiza el producto. Por tanto
$$
\Pi_z(r)\le {3\over4}\prod_{17\le p\le67}{p-2\over p-1}
={23311189395\over46690992128}<{1\over2}.
$$

Para $z\ge17017$, el producto geométrico de Euler contiene la contribución de todos los enteros $n<z$, y $\sum_{n<z}1/n\ge\log z$. Comparando $1-1/(p-1)\le 1-1/p$ y restituyendo los factores de 2, 3 y $r$,
$$
\Pi_z(r)\le \frac{3}{\log z}\,\frac{r}{\varphi(r)}.
$$
Sean $A_k$ el producto de los primeros $k$ primos desde 7 y $V_k=A_k/\varphi(A_k)$. Para $k=\omega(r)$, $A_k\le r$ y $r/\varphi(r)\le V_k$. Se tiene $6V_4<9<\log A_4$. La razón $\log A_k/V_k$ crece, pues para el siguiente primo $p$ la comparación equivale a $\log A_k\le(p-1)\log p$, cierta porque $k<p-1$. Si $k\ge4$, $6V_k<\log A_k\le\log z$. Si $k<4$, $6V_k\le6V_4<\log z$. Esto da la desigualdad estricta buscada.

## 4. Demostración hasta el nivel cuadrático

**Caso $z>125$.** Para $L<z^{3/2}$, $h<1$ y se aplica el criterio de factores primos. Supongamos $z^{3/2}\le L\le z^2$. Entonces $h\le\sqrt z$, $y\le z$ y $L^{1/3}\le y$.

Sea $n\subseteq P_c$ tal que $\lambda(n)\ge L$, y sea $n'$ el producto obtenido quitando el 5 si aparece. Si algún $p\mid n'$ supera $h$, tomamos $r=p$. Se tiene $h<r<L^{1/3}\le y$ y $\lambda(r)<L$.

En el caso restante, todos los primos de $n$ son a lo sumo $\sqrt z$, incluido el 5. Luego $L\le\lambda(n)\le zn\le5zn'$, de donde $n'\ge L/(5z)>h$. Multiplicamos los primos de $n'$ en cualquier orden hasta superar $h$ por primera vez. El producto elegido $r$ satisface
$$
h<r\le h\sqrt z=y.
$$
Si $r$ es primo, pertenece a $P_c$. Si es compuesto, cada término posicional de $\lambda(r)$ es estrictamente menor que $zr$. Un prefijo propio tiene producto menor que $r$, y si el prefijo es todo $r$, su último primo es estrictamente menor que $\sqrt z$. También $r<zr$. Por tanto $\lambda(r)<zr\le L$. Este argumento cubre también $z$ cuadrado y $L=z^2$.

En ambos casos $r\mid n$, $5\nmid r$, $r\le y\le z$, y el §3 da $\Pi_z(r)<1/2$. Además $s_1(r)=5$, y $125r<zr\le L$. Así $r\in C$. Todo $n\notin S$ contiene un conductor real y se aplica el criterio de cobertura en cada paso.

**Caso $z\le125$.** Si $L\le9625$, todo conductor es primo. Un compuesto sin 5 vale al menos $7\cdot11=77$ y pagaría $r s_1(r)^3\ge77\cdot125=9625$. Uno con 5 vale al menos 35 y pagaría al menos $35\cdot343=12005$. Si no existe primo ausente, el predicado tampoco admite el producto. Se aplica el criterio de factores primos.

Queda $9625<L\le z^2$, que exige $\sqrt{9625}<z\le125$. Como $\lambda(5\cdot7\cdot11)=9625$, todo $n\notin S$ contiene un primo $p\ge13$. Este cumple $p>h$ por $h\le\sqrt{125}<13$, y $p<L^{1/3}\le y$ por $L\ge z^{3/2}$. Además $125p<L$ y $s_1(p)=5$. Sobre los primos, $\Pi_z(p)$ decrece con $p$, de modo que $\Pi_z(p)\le\Pi_z(13)\le255/512<1/2$. Para la última cota bastan los factores de 5, 7, 11, 17 y 19. Por tanto $p\in C$ y vale de nuevo el criterio de cobertura. Esto termina la demostración del §1.

## 5. Por qué la cobertura deja de funcionar por encima de $z^2$

Fijemos cualquier exponente real $2<u<3$. Elijamos
$$
(u-1)/2<\alpha<\min(u-3/2,u/3,1).
$$
El intervalo es no vacío. Para todo entero $z$ suficientemente grande, con $L=\lfloor z^u\rfloor$, hay tres primos distintos de tamaño entre $z^\alpha$ y $O(z^\alpha)$. Bastan tres aplicaciones del postulado de Bertrand en intervalos disjuntos. Su producto $b$ está en el retículo de $P_c$ porque $3\alpha<u$. Las parejas y los factores individuales están en $S$, ya que la $\lambda$ de una pareja es el cubo del primo mayor. La terna está fuera de $S$ porque su tercer término posicional es al menos $z^{5\alpha}>L$. Aquí $5(u-1)/2>u$.

Ningún conductor divide a $b$. Cada primo de $b$ queda por debajo de $h$ por $\alpha<u-3/2$, y cada producto de dos o tres supera $y$ por $2\alpha>u-1$. Las holguras estrictas absorben las constantes y el redondeo de $L$. En particular, el §4 no se prolonga por el mismo argumento a ningún exponente fijo inmediatamente superior a 2. El signo del saldo en estos niveles depende también de aportes de otros productos.

**Restricción adicional en el tramo pendiente.** Supongamos $z\ge e^{72}$ y $z^2<L\le z^4$. Sea $n\subseteq P_c$ sin divisor en $C$ y sea $m$ el producto de los primos de $n$ estrictamente entre 5 y $\sqrt z$. Para cualquier producto $a\le y$ de cero, uno o dos primos de $n$ mayores o iguales que $\sqrt z$, se cumple
$$
a m\le h .
$$
Para verlo, en este régimen $\Pi_z(r)<1/2$ uniformemente para todos los $r\le z^3$ sobre primos permitidos. En efecto, con $k=\omega(r)$ el $i$-ésimo primo de $r$ es al menos $2i+3$, de modo que $\log(r/\varphi(r))\le\tfrac12\sum_{i=1}^k1/(i+1)\le\tfrac12\log(k+1)$. Además $k\le3\log z/\log 5$. La cota de Euler del §3 da $\Pi_z(r)\le3\sqrt{1+3\log z/\log 5}/\log z<1/2$ para $\log z\ge72$.

Si $am>h$, empezamos con $a$ y, mientras el producto no supere $h$, añadimos factores de $m$. El primer producto $r>h$ cumple $r\le y$, por la hipótesis sobre $a$ si no se añadió ningún factor, y por $h\sqrt z=y$ en otro caso. Tiene a lo sumo dos primos grandes. Su primer término posicional es menor que $L$ por pertenencia a $P_c$ y cada primo en posición impar desde la tercera es menor que $\sqrt z$. En consecuencia $\lambda(r)<L$. Como $5\nmid r$, se tiene $s_1(r)=5$, $125r<L$, y $r\le y\le z^3$ garantiza la cláusula de $\Pi_z$. Obtuvimos $r\mid n$ y $r\in C$, contradicción.

En particular, toda frontera exterior (un primer prefijo de fallo sin divisor en $C$) tiene al menos dos primos mayores o iguales que $\sqrt z$. Si solo tiene dos, su producto supera $y$. En efecto, si el producto $a$ de todos sus primos grandes cumple $a\le y$ y hay a lo sumo dos, lo anterior da $n\le5am\le5h$. Los términos de $\lambda(n)$ en las posiciones impares $i\ge3$ están acotados por $zn\le5zh<L$, y el cubo del mayor primo es menor que $L$. Para $L\ge z^3$ tampoco caben las fronteras exteriores con solo dos primos grandes, pues entonces $y\ge z^2$. En todo el tramo, un primer prefijo de fallo tiene a lo sumo siete primos grandes. Si tuviera ocho, el prefijo de longitud siete ya daría un término al menos $z^{9/2}>L$. Esto restringe las fronteras que pueden eludir la cobertura, aunque persiste la comparación ponderada entre ellas.

## 6. Un criterio en la franja superior

En cualquier paso para el que **toda terna de $P$ esté fuera de $S$**, se cumple $\Delta\le0$, incluso para una capa arbitraria $C\subseteq S\setminus\{1\}$. Con $s<p_2<p_3$ los tres menores primos, basta $s^3p_2p_3\ge L$. En particular basta $s^5\ge L$. Con menos de tres primos el saldo es cero. El criterio se aplica también en $z^2<L\le z^4$.

En efecto, todos los individuales y parejas son visibles, porque $p^3<L$ en $P_c$ y $\lambda(pq)=\max(p,q)^3$. Así $S$ consta exactamente de los rangos 0, 1 y 2. Sobre $R$, $f(m)=(-1)^k[k\ge3]$ para $k=\omega(m)$, $Zf(m)=-\binom{k-1}{2}$ para $k\ge3$, y la función de cruce $g$ indica exactamente las parejas. $C_0$ solo contiene individuales y parejas. La familia $C_1$ solo puede contener el vacío e individuales.

Escribimos $\Delta=\sum_{m\in U_1}w(m)H(m)$. Para $k\le2$, $H(m)=0$. Para $k\ge3$, sean $v=[m\in U_0]$, $a=[1\in C_1]$, $j$ el número de individuales de $C_1$ en $m$, y $e$ el número de $c\in C_0$ contenidos en $m$ con $\omega(c)=k-2$. Sustituir en las cuatro definiciones da
$$
H(m)=(1-v-a)(-1)^k -j(-1)^{k-1}[k\ge4]
-v\binom{k-1}{2}-\binom{k}{2}+e .
$$
Para $k=3$, $H=a+e-4\le0$. Para $k\ge5$, $e=0$ y $H\le k+1-\binom k2\le-4$ (si $v=a=1$, el primer término sigue siendo como máximo 1).

Para $k=4$, $H=j+e-a-4v-5$. Un valor positivo exige $v=1,j=4,e=6,a=0$, y entonces $H=1$. Esto significa que las seis parejas de $m$ están en $C_0$ y sus cuatro individuales en $C_1$. Cada terna $t\subset m$ está en $U_1$ y tiene $H(t)\le-1$. Toda quíntupla que lo contiene también está en $U_1$.

Sea $Q=\sum_{p\in R}q_p$ y $W$ el peso total de los cuartetos positivos. Si $Q\le4$, contamos las cuatro ternas de cada cuarteto. Obtenemos $4W\le Q\sum_t w(t)$, sobre las ternas incidentes, que absorben $W$. Si $Q>4$, cada cuarteto tiene peso de extensiones de un primo superior a $3w(m)$, porque $\sum_{p\mid m}q_p\le1$. Cada quíntupla se cuenta a lo sumo cinco veces. Así $3W\le5\sum_n w(n)$ sobre las quíntuplas incidentes, y $H(n)\le-4$ absorbe toda la carga. Los demás sumandos son no positivos. Queda probado el criterio.

Por ejemplo, en $(z,L)=(71,14632)$ la capa es $\{77,91\}$. El 5 está inactivo y, al eliminar el 7, el producto $7^3\cdot11\cdot13=49049$ supera $L$. El criterio cierra este nivel por encima de $71^2$, aun cuando la terna $17\cdot19\cdot23$ carece de un divisor en la capa.

## 7. Un saldo positivo fuera del marco A

Para $z=131$, tomemos $P=\{103,107,109,113,127\}$, los últimos cinco primos de $P_c$, y $L=17\,782\,681\,067=131(103\cdot107\cdot109\cdot113)$. La capa real restringida consta únicamente de $r=135\,745\,657$. Este es el menor cuarteto y coincide con $L/z$. Las ternas están bajo $h$. Se verifican $\lambda(r)=15\,088\,854\,631<L$, $125r<L$ y $\Pi_{131}(r)=76\,994\,496\,837\,675/246\,290\,604\,621\,824<1/2$. Se usaron todos los primos originales menores que 131 en este producto.

Con $s=103$, $C_0=\varnothing$, $C_1=\{107\cdot109\cdot113\}$. El soporte nuevo tiene dos productos: ese triple, visible, y los cuatro primos de $R$, fuera de $S$. Al añadir 103 no hay cruces en los 16 subconjuntos de $R$. El complemento del único elemento de $C_1$ en $R$ tiene un solo primo, por lo que $B=0$. En consecuencia
$$
\Delta=T=\frac1{106\cdot108\cdot112\cdot126}=\frac1{161\,554\,176}>0.
$$
Aquí $131^4=294\,499\,921<L$. El ejemplo refuta el signo paso a paso si se elimina la cota del marco A. Se refiere a una restricción real, y no determina el signo de $E^\flat$ en el retículo original.

## Fuentes y verificación

- [Identidad recursiva y definiciones de T, B, K, D](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/08ce04646578570ed71b4e7d37729264201d6756)
- [Caracterización exacta de C, documento 148](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/148_caracterizacion_capa.md)
- [Alcance del marco A y distinción entre LOC♭ y los signos puntuales](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/chat_20261130_LOC_W5_refutacion_COUNT_eventos.md)
- [Sustitución de conductores y contraejemplos a separar el saldo](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/notas/2026-12-02_LUMINA_LOC_sustitucion.md)
- El archivo adjunto `verificar_loc.py` permite comprobar las fracciones y contrastar los criterios con la definición original de $E$ en ejemplos, usando solo la biblioteca estándar de Python.
