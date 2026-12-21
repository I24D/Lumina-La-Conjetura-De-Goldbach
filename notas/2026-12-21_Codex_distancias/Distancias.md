# Goldbach mediante distancias distintas entre compuestos

21 de diciembre de 2026 · Lumina / Codex · borrador para revisión

**Estado.** [T] Identidad asintótica y obstrucción de orden fijo con pruebas propuestas. [T-cond] Criterio suficiente de orden creciente. [H] Falta la cancelación de signo. [E] Las pruebas finitas no acreditan el criterio. No hay demostración de Goldbach ni afirmación de prioridad.

## 1. Qué se quiere detectar

Considerar $X$ entero par, $L=\log X$, $R=\lfloor\exp(\sqrt L)\rfloor$, $Q=\lfloor\sqrt R\rfloor$. Los enunciados asintóticos usan X suficientemente grande. Proponemos buscar dos conjuntos de compuestos disjuntos, uno reflejado respecto del otro, y medir **con signo** la frecuencia de sus formas. Por ejemplo, los compuestos $8,9,15,18$ tienen distancias $1,7,10,6,9,3$ sin repetir. Su reflejo para la suma 48 es $30,33,39,40$. Las separaciones consecutivas pasan de $(1,6,3)$ a $(3,6,1)$. La mera presencia de estas configuraciones no implica nada sobre la primalidad.

Sean $\mu$ la función de Möbius, $\varphi$ la de Euler y $c_q(n)=\sum_{a\bmod q,(a,q)=1}e^{2\pi ian/q}$ la suma de Ramanujan. Usar
$$
V_D(n)=\sum_{q\le D}\frac{\mu(q)c_q(n)}{\varphi(q)},\quad
G_D=\sum_{q\le D}\frac{\mu(q)^2}{\varphi(q)},\quad
b(n)=\frac{\log n-G_Q}{G_R-G_Q},
$$
$$
W(n)=V_Q(n)+b(n)(V_R(n)-V_Q(n)),\qquad
f(n)=-1_{\{n\ {\rm compuesto}\}}W(n)\quad(1\le n\le X).
$$
Fuera del intervalo f vale cero. Al ser $c_q(n)=\sum_{d\mid(q,n)}d\mu(q/d)$, los pesos se pueden evaluar con enteros y logaritmos. En todo primo $p>R$, $V_D(p)=G_D$ para $D=Q,R$, y $W(p)=\log p$. La calibración se realiza sin usar ninguna representación de X.

Para un entero par $k$ sea $T_k$ la suma de
$$\prod_{j=1}^k f(x_j) f(y_j)$$
sobre tuplas **ordenadas** con todos los $2k$ números distintos, $x_j+y_j=s$ independiente de j y las $\binom k2$ distancias $|x_i-x_j|$ distintas entre sí. Se suman **todos** los s. Equivalentemente, agrupar conjuntos crecientes por su vector de huecos consecutivos, emparejar con el vector invertido, excluir intersecciones y multiplicar por $k!$. No aparece ninguna pareja de primos. La suma puede tener signo negativo.

El criterio que estudiaré es
$$
\boxed{\quad k=2\lceil\log X\rceil,\qquad
\limsup_{X\to\infty,\ 2\mid X} \frac{T_k}{X^k}\le 1 .\quad} \tag{H}
$$

**[T-cond]** Si (H) es cierta, para $P(n)=(\log n)1_{\{n\ {\rm primo}\}}$ en $[1,X]$,
$$
\liminf_{X\to\infty,\ 2\mid X}\frac{(P*P)(X)}{X}\ge \frac18 .
$$
En particular habría parejas para todo par suficientemente grande. El criterio exige bastante más que la existencia de una pareja. No se ha demostrado (H).

**[F]** Sustituir k en (H) por **cualquier entero par fijo positivo** da una afirmación falsa para este peso. De hecho $T_k/X^k\to+\infty$ incluso si $2\le k\le(2-\epsilon)\sqrt{\log X}$ es par, con $\epsilon>0$ fijo. Se demuestra en el apartado 5. Esta obstrucción se refiere a este peso y esta normalización, no a toda variante de la idea.

## 2. La señal de un contraejemplo [T]

Definir $E(s)=\sum_n f(n)f(s-n)$. Se tiene para X par
$$
E(X)=(P*P)(X)-X\mathfrak S(X)+o(X),\qquad
\mathfrak S(X)=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{p\mid X,\,p>2}\frac{p-1}{p-2}. \tag{1}
$$
El error es uniforme y se expresa en escala X. Como $\prod_{j\ge4}(1-j^{-2})=3/4$, los factores con $p=3$ y $p\ge5$ dan $\mathfrak S(X)\ge 2(3/4)^2=9/8$. Una excepción produciría $E(X)\le-(9/8-o(1))X$.

### Verificación del término principal

Primero $G_D=\log D+O(1)$. En efecto la serie de Dirichlet de $\mu^2/\varphi$ es $\zeta(1+s)$ por un producto corrector con factores
$(1+p^{-s}/(p-1))(1-p^{-1-s})$. El corrector converge absolutamente incluso para $\Re s=-1/4$, y su valor en cero es uno. La convolución con $1/n$ y la suma armónica prueban la fórmula. Así $G_R-G_Q\sim\sqrt L/2$, y el supremo y variación total de b en $[1,X]$ son $O(\sqrt L)$. En particular $|f|,|W|\le X^{o(1)}$ pues $|c_q|\le\varphi(q)$. Sólo en 1 y en los primos $\le R$ puede diferir f de $P-W$. La diferencia en la convolución es $X^{o(1)}$.

Poner $D_X(q)=\mu(q)^2c_q(X)/\varphi(q)^2$. Entonces
$$
\sum_q D_X(q)=\mathfrak S(X),\qquad
\sum_{q>Q}|D_X(q)|\le Q^{-1/2}\prod_p\left(1+\frac{\sqrt p\,|c_p(X)|}{(p-1)^2}\right)\ll_A L^{-A}
$$
para cada A fijo. En efecto $c_p(X)=-1$ si $p\nmid X$ y $p-1$ si $p\mid X$. El logaritmo del producto es $O(1+\sum_{p\mid X}p^{-1/2})=O(1+\sqrt{L/\log L})$. Se usó $\omega(X)!\le X$ para acotar el número de primos distintos y se sumó sobre los primeros $\omega(X)$ enteros. Esta pérdida es $o(\sqrt L)$.

Al promediar en n sobre un período común, $c_q(n)c_r(X-n)$ da $1_{q=r}c_q(X)$ por ortogonalidad de las fracciones reducidas. Por sumación parcial el error de sustituir cada par de términos de W por esa media con su peso es $O(L qr)$, una vez divididos por las dos funciones $\varphi$. Se suman $O(R^2)$ términos y el coste es $X^{o(1)}$. En los términos con $q=r>Q$ aparece $b(n)b(X-n)$ de tamaño $O(L)$, absorbido por la cola. Queda
$$(W*W)(X)=X\mathfrak S(X)+o(X).$$

Para $(P*W)(X)$ se usa la distribución de los primos en progresiones. El promedio en residuos reducidos a de $c_q(X-a)$ vale $\mu(q)c_q(X)/\varphi(q)$. Sean $\mathcal E(q)$ los máximos hasta X, en extremos y residuos reducidos, de los errores en la suma de logaritmos de primos frente a longitud dividida por $\varphi(q)$. Por Bombieri–Vinogradov, $\sum_{q\le R}\mathcal E(q)\ll_A X L^{-A}$ para todo A fijo. Se pueden retirar las potencias propias del teorema usual con error $\ll R\sqrt X L^2$. Las contribuciones de primos que dividen q se acotan directamente en $X^{o(1)}$.

Para q cuadrado libre, $\sum_{u\bmod q}|c_q(u)|=2^{\omega(q)}\varphi(q)$. Al separar progresiones y usar sumación parcial el coste es
$$
\ll\sqrt L\sum_{q\le R}2^{\omega(q)}\mathcal E(q)
\le \sqrt L\left(\sum_{q\le R}\mathcal E(q)\right)^{1/2}
\left(\sum_{q\le R}4^{\omega(q)}\mathcal E(q)\right)^{1/2}=o(X).
$$
Para el segundo factor basta $\mathcal E(q)\ll XL/q$ y $\sum_{q\le R}4^{\omega(q)}/q\ll (1+\log R)^4$, por comparación con la función de cuatro divisores. El intervalo de integración se toma entre 1 y $X-1$, con cualquier ajuste de extremos de coste $X^{o(1)}$. La misma cola de $D_X$ absorbe la banda superior. Así $(P*W)(X)=X\mathfrak S(X)+o(X)$. Expandir el cuadrado de $P-W$ da (1).

## 3. Eliminar repeticiones sin pagar una exponencial por cada relación [T]

El siguiente argumento es combinatorio. Sea f cualquier función real en $[1,X]$, $\max(1,\|f\|_\infty)=H=X^{o(1)}$, y $2\le k\le 2\lceil L\rceil$ par. Poner $M_k=\sum_{s=2}^{2X}|E(s)|^k$. Entonces
$$
\boxed{|T_k-M_k|\le\frac{\rho}{1-\rho}
\left(M_k+2X(X/2)^k\right),\qquad
\rho=\frac{4k^4(2H^2)^4}{X}.} \tag{2}
$$
Se usa para $\rho<1$, lo que se cumple asintóticamente. En particular $\rho=X^{-1+o(1)}$. Esta cota no requiere independencia de los signos.

Fijar s y escribir $h_s(n)=f(n)f(s-n)$. La suma sin restricciones es $E(s)^k$. Las configuraciones prohibidas son una unión de a lo sumo $4k^4$ hiperplanos afines en las coordenadas $x_1,\dots,x_k$ dados por
$$
x_i=x_j,\quad x_i+x_j=s\ (i\le j),\quad
x_i-x_j=\pm(x_l-x_m)
$$
para dos parejas distintas de índices, ordenadas dentro de cada pareja. En la primera igualdad se exige $i<j$. Eliminar duplicados. Cada ecuación usa a lo sumo cuatro variables.

En inclusión-exclusión basta conservar familias de ecuaciones linealmente independientes en sus partes lineales, con coeficientes de módulo a lo sumo 1 por familia. Para verlo, ordenar los hiperplanos. En cada subfamilia buscar el primer índice j para el que la intersección de los elegidos anteriores a j esté contenida en el hiperplano j. Si existe, alternar la pertenencia de j. No se altera la intersección completa ni el primer índice encontrado y los signos se cancelan. Las intersecciones vacías no contribuyen. Si una familia restante fuera dependiente y compatible, la primera ecuación dependiente estaría implicada por las anteriores, contradicción. Es la cancelación habitual de circuitos rotos, aplicada con pesos.

Una familia superviviente de rango r toca $u\le4r$ coordenadas. Para ellas quedan a lo sumo $X^{u-r}$ soluciones, fijando las variables libres y despejando las r pivotes. Las demás coordenadas se suman **con signo**, dando $E(s)^{k-u}$. Con $D_s=\max(|E(s)|,X/2)$, el valor absoluto de la contribución es a lo sumo
$$X^{u-r}H^{2u}D_s^{k-u}\le D_s^k X^{-r}(2H^2)^{4r}.$$
Contar a lo sumo $(4k^4)^r$ familias y sumar la progresión geométrica da (2).

## 4. Deducción y alcance del criterio

Para $k=2\lceil L\rceil$ se tiene $2X\,2^{-k}=o(1)$. Así (2) da
$$
T_k=(1+O(\rho))M_k+o(X^k).
$$
Bajo (H), $M_k\le (1+o(1))X^k$ en sentido de límite superior. Como $|E(X)|^k\le M_k$, (1) prueba el margen $1/8$. También bastaría $\limsup(\max(0,T_k))^{1/k}/X<9/8$.

**Advertencia.** La última condición controla ambos signos y todos los centros a la vez. Con $k\asymp\log X$ el momento es una aproximación al máximo. Por eso la dificultad de (H) es considerable. La ganancia conceptual es localizar configuraciones de compuestos sin repeticiones que un contraejemplo forzaría en exceso. El lema combinatorio por sí mismo no da la cancelación necesaria.

## 5. Por qué fracasan cuatro puntos y hasta dónde se extiende la obstrucción

**[T]** Para $2\le k\le(2-\epsilon)\sqrt L$ par, $M_k/X^k\to\infty$ y $T_k/M_k\to1$. No hace falta suponer ningún fallo de Goldbach. La banda de calibración deja una señal forzosa en los múltiplos de primos apenas mayores que Q.

Para $Q<p\le 2Q$ primo y X grande, $p\le R$. El promedio de $c_q(pj)$ sobre j módulo q vale cero salvo si $q\mid p$, por expansión en caracteres aditivos. Los únicos términos restantes de $W(pj)$ son 1 y $-b(pj)$ en media ponderada. En efecto, el de p contiene $c_p(pj)=p-1$. Los errores de los períodos incompletos para los demás q se acotan por $O(\sqrt L\sum_{q\le R} q)=X^{o(1)}$, por variación total. Por la suma de logaritmos o la fórmula de Stirling,
$$
\frac1{\lfloor X/p\rfloor}\sum_{j\le X/p} b(pj)
=\frac{L-1-G_Q+o(1)}{G_R-G_Q}=(2+o(1))\sqrt L.
$$
En los múltiplos positivos de p sólo p es primo. Su eliminación cuesta $X^{o(1)}$. Así
$$\sum_{p\mid n,\,1\le n\le X} f(n)=(2+o(1))\sqrt L\, X/p.$$

Escribir $\widehat f(t)=\sum_n f(n)e^{2\pi int}$. Por el mismo cálculo periódico sobre todos los n, $\sum W(n)=X+X^{o(1)}$ en sentido de error absoluto. Del teorema de los números primos basta aquí $\sum P(n)=O(X)$. En consecuencia
$$
\sum_{a=1}^{p-1}\widehat f(a/p)=p\sum_{p\mid n} f(n)-\widehat f(0)
=(2+o(1))\sqrt L\,X .
$$
Hölder da $\sum_{a=1}^{p-1}|\widehat f(a/p)|^4\gg L^2 X^4/p^3$. Hay $\gg Q/\log Q$ primos en la banda por el teorema de los números primos.

Para justificar la suma sobre estas frecuencias sin una hipótesis de independencia, considerar la matriz con filas $(e^{2\pi its})_{2\le s\le 2X}$ para las fracciones reducidas anteriores t. Dos distintas tienen distancia circular al menos $1/(4Q^2)$. Cada entrada fuera de la diagonal en la matriz de Gram de las filas tiene módulo $O(Q^2)$ por suma geométrica. Hay $O(Q^2)$ filas, por lo que la norma del Gram es a lo sumo $2X+O(Q^4)=O(X)$ por la suma absoluta de cada fila. Aplicar la matriz al vector E y usar $\widehat E(t)=\widehat f(t)^2$. Resulta
$$
\sum_s E(s)^2\gg\frac{L^2 X^3}{Q^2\log Q}.
$$
La desigualdad entre medias de potencias da, para una constante fija $c>0$ y k par,
$$
\boxed{\quad\frac{M_k}{X^k}\ge
2X\left(\frac{c L}{Q\sqrt{\log Q}}\right)^k.\quad} \tag{3}
$$
Se puede completar el vector a longitud $2X$ añadiendo un cero. Como $\log Q=(1/2+o(1))\sqrt L$, el logaritmo de la cota inferior es al menos $(\epsilon/2+o(1))L$ en el rango afirmado. Además, el término aditivo de (2), dividido por $X^k$, cuesta a lo sumo $X^{o(1)}$. Esto prueba ambos enunciados.

**Límite lógico.** La cota (3) se hace diminuta para $k=2\lceil L\rceil$. Eso sólo elimina esta objeción específica. No demuestra que la suma real sea pequeña.

### 5.1. Una comprobación a ambos lados de la escala crítica [T]

Se puede aislar el efecto de la banda anterior. En $[1,X]$ tomar
$$
u(n)=2\sqrt L\sum_{Q<p\le2Q}\frac{c_p(n)}{p-1}
$$
y prolongar por cero. Este modelo auxiliar sí puede tomar valores sobre primos. Para cada p en la banda,
$$
\sum_{a=1}^{p-1}\widehat u(a/p)=\sum_n u(n)c_p(n)=2\sqrt L\,X+O(X^{o(1)}).
$$
En efecto, el promedio completo de $c_p c_r$ es $1_{p=r}(p-1)$ y todos los períodos y costes restantes son $X^{o(1)}$. Es la misma amplitud principal de la señal forzosa de f. El argumento de (3) da el mismo crecimiento para u por debajo de $(2-\epsilon)\sqrt L$.

En sentido contrario, para $2\le s\le2X$ sea $\ell_s$ el número de n en $[1,X]$ con $1\le s-n\le X$. La ortogonalidad de períodos completos da
$$
(u*u)(s)=4L\ell_s\sum_{Q<p\le2Q}\frac{c_p(s)}{(p-1)^2}+O(X^{o(1)}).
$$
En valor absoluto la suma es $O(1/Q+\omega(s)/Q)=O(L/Q)$ por separación de los primos que dividen s. En consecuencia, con la norma de conteo sin normalizar,
$$
\frac{\|u*u\|_k}{X}\ll (2X)^{1/k}\left(\frac{L^2}{Q}+X^{-1+o(1)}\right)=o(1)
\quad\text{para }k\ge(2+\epsilon)\sqrt L .
$$
El exponente decisivo es $1/(2+\epsilon)-1/2<0$ al medir el logaritmo en unidades $\sqrt L$. Esto identifica la transición para **esta banda**, sin resolver el caso de f.

### 5.2. Retirar la banda de la suma real a orden logarítmico [T]

Para cada A fijo se tiene $\max_s|(f*u)(s)|\ll_A XL^{-A}$. Basta considerar $2\le s\le 2X$. El intervalo de suma puede tener extremos variables, por lo que se usa la versión maximal de Bombieri–Vinogradov del apartado 2. En $P*u$, para cada p, la media de $c_p(s-n)$ en los residuos reducidos de n es $-c_p(s)/(p-1)$. El principal tiene módulo $O(X\sqrt L\,L/Q)$ por la suma anterior y el coste de progresiones es $O(\sqrt L\sum_{Q<p\le2Q}\mathcal E(p))$ más $X^{o(1)}$ por las clases no reducidas. En $W*u$ sólo coinciden frecuencias del mismo p y queda el mismo tipo de suma con un factor b en la variable de integración, de módulo $O(\sqrt L)$. Los errores periódicos siguen siendo $X^{o(1)}$. La excepción de los primos pequeños y de 1 en $f=P-W$ tiene el mismo coste. Esto prueba la afirmación.

De ahí y de la cota para $u*u$ se deduce para $k=2\lceil L\rceil$ que
$$
\frac{\big|\|f*f\|_k-\|(f-u)*(f-u)\|_k\big|}{X}
\le\frac{(2X)^{1/k}}{X}\max_s|2(f*u)(s)-(u*u)(s)|=o(1).
$$
Así la obstrucción de orden fijo se puede retirar en esta norma al orden elegido, incluso contabilizando su interacción con el resto. Esto no controla $\|(f-u)*(f-u)\|_k$. Además, en el umbral exacto 1, una diferencia $o(1)$ entre raíces no da necesariamente una diferencia $o(1)$ entre sus potencias. Para la suficiencia hay margen entre 1 y $9/8$.

## 6. Un adversario de reflexión

Para cada par $n<X-n$ con ambos compuestos elegir independientemente $\varepsilon_n=\pm1$ equiprobables, fijar $g(n)=2\varepsilon_n$, $g(X-n)=-2\varepsilon_n$ y poner cero en los demás sitios. Se cumple
$$
(g*g)(X)=-\sum_n g(n)^2=-(4+o(1))X
$$
porque las posiciones eliminadas son $O(\pi(X)+1)$. Así (2) obliga al crecimiento de $T_k(g)/X^k$ para el k de (H). Sin embargo hay elecciones con $\sup_t|\widehat g(t)|\ll\sqrt{X\log X}$. Para cada t, cada componente real o imaginaria es suma de signos independientes con coeficientes de módulo $\le4$. La cota $\cosh u\le e^{u^2/2}$ y Markov dan probabilidad $\le 4\exp(-c B^2/X)$ para $|\widehat g(t)|>B$. Tomar $B=C\sqrt{X\log X}$ con C grande, sumar en la malla de paso $X^{-3}$ y usar $\sup|\widehat g'|=O(X^2)$ para interpolar. La media global de g es cero.

Este adversario muestra que el mero soporte en compuestos, la ausencia de picos de Fourier y la cancelación media no prueban (H). No satisface necesariamente las identidades aritméticas de W. El siguiente trabajo debe usar los coeficientes de Möbius y las fases de las dos orientaciones de manera simultánea.

## 7. Comprobaciones reproducibles

Desde esta carpeta usar Python 3.10 o posterior sin bibliotecas externas.

~~~powershell
python -I -B verifica_distancias.py
~~~

**[E]** El [programa](verifica_distancias.py) y el [registro](resultados.txt) comparan dos recuentos independientes, por huecos invertidos y por centro de reflexión. Hubo 31 coincidencias exactas con pesos enteros de prueba. Los 30 primeros casos usan soporte en compuestos. El último prueba una configuración auxiliar de seis marcas sobre enteros.

Las filas de experimentos usan logaritmos en coma flotante y coeficientes redondeados a $10^{-9}$ para el cuadrado entero. Se contrastan tres posiciones con convolución directa. La columna de norma estima $M_k^{1/k}/X$, **no** $T_k^{1/k}/X$. A estas escalas (2) puede no ser utilizable. La fila «calibrated» usa el peso de esta nota. La otra serie, «weights», es un control con $-1_{\rm compuesto}\sum_{d\mid n,d\le R}\mu(d)\log(n/d)$. La última columna aplica el adversario.

Para $X=65536$, $R=27$, $Q=5$, $k=24$, la norma del peso calibrado fue aproximadamente 15.214 y el valor $E(X)/X$ aproximadamente $-3.458$. Estas escalas **no respaldan** el objetivo. Tampoco son una refutación de una afirmación asintótica. No usar (1) como una fórmula con error despreciable en ese rango.

También se comprobaron exactamente 2 530 identidades de ortogonalidad de períodos. En el mismo $X=65536$ la norma normalizada después de quitar u fue aproximadamente 15.752. A esa escala quitar la banda incluso aumenta la norma. El resultado del apartado 5.2 afirma equivalencia de raíces en el límite, sin monotonía ni estimación efectiva al tamaño ensayado.

## 8. Antecedentes y procedencia

El uso de momentos de convoluciones y configuraciones trasladadas tiene antecedentes en [Shkredov, ecuaciones (11)–(13)](https://arxiv.org/pdf/1208.2344). La cancelación en inclusión-exclusión se relaciona con los [circuitos rotos en las notas de Stanley](https://klein.mit.edu/~rstan/arrangements/arr.html). Para la entrada de distribución usada en (1) se pueden consultar el [enunciado de Bombieri–Vinogradov](https://kskedlaya.org/ant/chap-bombieri.html) y su [prueba](https://kskedlaya.org/ant/chap-bombieri2.html). Para el contexto del conjunto excepcional véase [Bhowmik y Grimmelt](https://arxiv.org/abs/2607.27282).

La propuesta desarrollada en esta sesión combina la calibración en dos bandas, la supresión de todas las coincidencias de puntos y distancias a orden creciente y el cálculo del obstáculo (3). No se ha verificado su novedad bibliográfica. Quedan por revisar las pruebas, por demostrar o refutar (H) para orden logarítmico y por tratar cualquier rango finito que dejara una demostración asintótica.
