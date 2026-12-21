# Goldbach mediante una matriz de momentos de divisibilidad

20 de diciembre de 2026 · Lumina / Codex · manuscrito para revisión

**Resultado.** [T] Para cada N par se construye una matriz simétrica de enteros usando sólo primos hasta $\sqrt{N-2}$ y longitudes de progresiones. Una dirección de forma cuadrática positiva certifica Goldbach para ese N. Con la dimensión completa, el criterio es necesario y suficiente. Una dimensión $(2+o(1))\log\log N$ basta para obtener una cota inferior con error uniforme $o(N/\log^2 N)$. **[H] No se ha probado que las matrices tengan una dirección positiva para todos los N.**

## 1. Fórmula finita [T]

Para $N\ge4$ par, usar todo $2\le n\le N-2$ y $q=N-n$. Sea $G(N)$ el número de representaciones ordenadas de N por dos primos. Escribir
$$D(n)=\sum_{\substack{p\ {\rm primo}\\p^2\le n}}1_{p\mid n},\quad
d_n=D(n)+D(q),\quad m_j=\sum_{n=2}^{N-2}d_n^j,\qquad m_0=N-3.$$
Las marcas de d son divisores primos pequeños de uno u otro sumando. Una marca común a ambos lados cuenta dos veces. Todo compuesto tiene un divisor primo no mayor que su raíz cuadrada. En consecuencia $d_n=0$ equivale a que n y q sean primos.

### Cálculo de los datos sin utilizar G

Para $j\ge1$, $m_j$ es la suma de los siguientes enteros **no negativos** sobre palabras ordenadas de longitud j en letras $(p,\mathrm{izq})$ o $(p,\mathrm{der})$ con $p\le\sqrt{N-2}$. Se permiten letras repetidas. Sean a y b los productos de los primos distintos citados a izquierda y derecha respectivamente (producto vacío 1), y
$$u=\max\big(\{2\}\cup\{p^2:p\ {\rm citado\ a\ izquierda}\}\big),\quad
v=N-\max\big(\{2\}\cup\{p^2:p\ {\rm citado\ a\ derecha}\}\big).$$
La palabra aporta cero si $u>v$ o $(a,b)\nmid N$. En los demás casos el CRT da una única clase $c\bmod m$ con $m=[a,b]$ (mínimo común múltiplo), $c\equiv0\bmod a$, $c\equiv N\bmod b$. Su aportación es
$$\left\lfloor\frac{v-c}{m}\right\rfloor-
\left\lfloor\frac{u-1-c}{m}\right\rfloor.$$
Esto se obtiene expandiendo la potencia ordinaria $d_n^j$ y sumando en n. No hay que evaluar la primalidad de ninguno de los complementos. La enumeración de palabras puede ser costosa. Esta fórmula proporciona datos aritméticos para la prueba, sin pretender eficiencia de cálculo en N grandes.

### Índice positivo y mejor cota a grado fijo

Sea $r\ge0$ entero. Formar la matriz
$$K_r=(m_{i+j}-m_{i+j+1})_{0\le i,j\le r}.$$
Si $v=(v_0,\ldots,v_r)$ y $P(X)=\sum_{i=0}^r v_i X^i$, entonces
$$v^\top K_r v=\sum_{n=2}^{N-2}(1-d_n)P(d_n)^2
=v_0^2 G(N)-\sum_{d_n\ge2}(d_n-1)P(d_n)^2. \tag{1}$$
Por tanto, en cada grado y para cada N,
$$Q_r(N):=\max_{v_0=1}v^\top K_r v\ \le\ G(N).$$
El máximo existe por mínimos cuadrados en la suma de la derecha. Es creciente en sentido amplio con r. Una dirección positiva exige $v_0\ne0$ y se puede normalizar. La matriz tiene a lo sumo un autovalor positivo porque es semidefinida negativa sobre $v_0=0$. Si se escribe
$$K_r=\begin{pmatrix} a&b^\top\\b&-C\end{pmatrix},$$
entonces $C\succeq0$ y $b$ pertenece a su imagen. En efecto, (1) impide que la función $a+2b^\top w-w^\top Cw$ crezca sin cota sobre una recta del núcleo de C. Para cualquier solución de $Cw=b$, $Q_r=a+b^\top w$. Las operaciones se pueden hacer con racionales y la cota entera es $\lceil Q_r\rceil$.

Para obtener un grado exacto, ordenar todos los primos $p\le\sqrt{N-2}$ con una copia adicional si $p\mid N$. Sea H la longitud máxima de un prefijo cuyo producto no supera $N^2/4$, admitiendo el prefijo vacío. Cada marca divide al sumando en que aparece y sólo pueden repetirse primos divisores de N. El producto de todas las marcas divide $nq\le N^2/4$. Por ello $d_n\le H$. El polinomio
$$P_*(X)=\prod_{j=2}^{H}(1-X/j)$$
da igualdad en (1). Con $r_*=\max(0,H-1)$ resulta
$$\boxed{G(N)=Q_{r_*}(N),\qquad G(N)>0\ \Longleftrightarrow\ K_{r_*}\ {\rm tiene\ un\ autovalor\ positivo}.} \tag{2}$$
El caso $N=4$ da $K_0=(1)$. Como el i-ésimo elemento de la lista es al menos $1+\lceil i/2\rceil$, se tiene $H=O(\log N/\log\log N)$ por la cota factorial. La utilidad del método está en poder buscar una dirección positiva sin alcanzar el grado completo.

**[E] Control de un caso.** Para $N=20$ se tiene $(m_0,m_1,m_2,m_3)=(17,24,50,114)$. Así $K_1=\left(\begin{smallmatrix}-7&-26\\-26&-64\end{smallmatrix}\right)$. El vector $(1,-1/2)$ ya da 3. La optimización racional da $Q_1=-7+26^2/64=57/16$, por lo que $G(20)\ge4$. Las cuatro representaciones ordenadas son $(3,17),(7,13)$ y sus reflexiones.

## 2. Un momento uniforme auxiliar [T]

En adelante $L=\log N$ y $\ell=\log L$, con N suficientemente grande. Existe una constante absoluta C tal que para todo $0\le B\le9$,
$$\sum_{n=2}^{N-2}(1+d_n)B^{d_n}\ll N L^{2(B-1)}\ell^C, \qquad 0^0=1. \tag{3}$$
La dependencia uniforme en B, incluso cuando es menor que 1, permitirá aprovechar la fase compleja de una función generadora. Usaremos Mertens y el lema de criba de la sección 3 de Auditoria_independiente.md. En dicho lema se puede reemplazar J por $[2,N-2]$, pues la única condición sobre la longitud de partida es que sea comparable a N.

**Retirada de colas grandes.** Poner $h=\omega(n)+\omega(q)$, con $\omega$ el número de primos distintos. Por Cauchy
$$\sum_n18^h\le\sum_{m\le N}324^{\omega(m)}
\le N\prod_{p\le N}(1+323/p)\ll NL^{323}.$$
La segunda desigualdad usa $324^{\omega(m)}=\sum_{a\mid m}\mu^2(a)323^{\omega(a)}$. Cuando $h>600\ell$, el peso de (3) se acota por $(1+h)2^{-h}18^h$ y su suma por $O(N\ell L^{323-600\log2})$, menor que $O(NL^{-3})$. En el resto basta estimar $B^{d_n}$ y pagar $1+600\ell$ al final.

**Caso $0\le B\le1$.** Descartar los extremos $\min(n,q)<N^{.01}$ cuesta $O(N^{.01})$ en esta última suma. Para los demás, todo primo $p\le w=N^{.001}$ que divide nq aporta al menos una marca. Seleccionar independientemente cada primo hasta w con probabilidad $1-B$. La probabilidad de supervivencia de un par al excluir los primos seleccionados que dividen nq es una cota superior de $B^{d_n}$. Promediar la criba de la nota citada, con módulo inicial 1 y margen 1, da la cota
$$\ll N\prod_{p\le w}\left(1-(1-B)\frac{\nu_p}p\right)
\ll NL^{-2(1-B)}\ell^{O(1)},$$
donde $\nu_p=1$ si $p\mid N$, y 2 en otro caso. Se usó $\sum_{p\le w}1/p=\ell+O(1)$ y $\sum_{p\mid N}1/p\le\log\ell+O(1)$, separando los primos hasta L de los mayores.

**Caso $1\le B\le9$.** Poner $y=N^{1/(6000\ell)}$. Definir un peso multiplicativo sobre cuadrados libres por
$$b_p=B-1\quad(p\le y,\ p\nmid N),\qquad
b_p=B^2-1\quad(p\le y,\ p\mid N),\qquad
b_p=9^6\quad(p>y).$$
Para $h\le600\ell$ se cumple
$$B^{d_n}\le B^h\le 9^4
\sum_{\substack{a\mid nq,\ \mu^2(a)=1\\a\le N^{.8}}}\prod_{p\mid a}b_p.$$
En efecto todos los subconjuntos de los primos pequeños tienen producto a lo sumo $N^{.1}$. Sumando sus pesos se recupera el factor pequeño de $B^h$, pues un primo común implica $p\mid N$ y, recíprocamente, si $p\mid N$ y $p\mid nq$ divide ambos sumandos. Entre los j primos distintos mayores que y que dividen nq elegir los $\lfloor j/3\rfloor$ menores. Su producto no supera $N^{2/3}$ y su peso es al menos $9^{2j-4}$, suficiente aun si cada uno divide los dos sumandos.

Para cada a, el CRT da $\prod_{p\mid a}\nu_p$ clases para $a\mid nq$. Como $a\le N^{.8}$, el número de puntos es a lo sumo $2N\prod_{p\mid a}(\nu_p/p)$. Tras ampliar la suma y factorizar, el coste es
$$\ll N\prod_{p\le N}(1+\nu_p b_p/p)
\ll NL^{2(B-1)}\ell^{O(1)}.$$
En los primos hasta y basta $2(B-1)\sum_{p\le y}1/p$ en el logaritmo del producto, más $O(\sum_{p\mid N}1/p)$. En los restantes se usa $\sum_{y<p\le N}1/p=\log(6000\ell)+O(1)$. Todas las constantes pueden fijarse para el rango completo de B. Esto termina (3).

## 3. Descenso del grado mediante una función generadora [T]

Tomar $\lambda=\lfloor2\ell\rfloor$ y un entero $r\ge2\ell$. Definir
$$A_r=\sum_{j=0}^r\frac{\lambda^j}{j!},\qquad
P_r(X)=\frac{[z^r]\,e^{\lambda z}(1-z)^{X-1}}{A_r}
=\frac1{A_r}\sum_{j=0}^r(-1)^j\binom{X-1}{j}\frac{\lambda^{r-j}}{(r-j)!}.$$
El numerador es un polinomio de la familia de Charlier en $X-1$, aquí definido por la fórmula. La elección de $\lambda$ sólo se usa para construir el vector. No se asume que las marcas tengan distribución de Poisson. Los coeficientes son racionales, $P_r(0)=1$ y $A_r\gg e^\lambda/\sqrt{\ell}$ por el sumando de índice $\lambda$ y Stirling.

Para $d\ge2$ entero, $e^{\lambda z}(1-z)^{d-1}$ es entera. Usar la integral de Cauchy en $z=R e^{it}$, $1<R\le2$, y Cauchy–Schwarz en t. Con $B=|1-z|^2\le9$,
$$|P_r(d)|^2\le
\frac{R^{-2r}}{A_r^2(R-1)^2}
\int_0^{2\pi} e^{2\lambda\Re z}\,B^d\,\frac{dt}{2\pi}.$$
No se desplaza el contorno en $d=0$, donde hay un polo. Aplicar (3) después de sumar en (1). Como $B-1=R^2-2\Re z$ y $\lambda=2\ell+O(1)$, la dependencia exponencial en $\Re z$ se cancela:
$$0\le G(N)-Q_r(N)\le G(N)-v(P_r)^\top K_r v(P_r)
\ll \frac{N\ell^{C+1}}{(R-1)^2}
\exp\{2\ell(R^2-2)-2r\log R\}, \tag{4}$$
donde $v(P_r)$ es el vector de coeficientes en potencias ordinarias.

Elegir
$$r=\left\lceil 2\ell+\sqrt\ell\log\ell\right\rceil,\quad
t=\frac r{2\ell}-1,\quad R=\sqrt{1+t}.$$
Entonces $0<t<1$ eventualmente y $(R-1)^{-2}\ll\ell$. El exponente de (4) es
$$-2\ell-2\ell\big((1+t)\log(1+t)-t\big)
\le-2\ell-\tfrac18(\log\ell)^2,$$
porque $\int_0^t\log(1+u)\,du\ge t^2/4$. Al absorber las potencias fijas de $\ell$ se obtiene, por ejemplo,
$$\boxed{\displaystyle 0\le G(N)-Q_r(N)\ll
\frac{N}{(\log N)^2}\exp\left(-\frac{(\log\ell)^2}{16}\right).} \tag{5}$$
La misma aproximación desde abajo vale para la dirección explícita. Aunque la constante y el inicio asintótico pueden ser enormes, sólo aparecen momentos hasta $2r+1=(4+o(1))\log\log N$. Esta dimensión se refiere a la matriz y a sus datos. El número de palabras para calcular los datos puede ser mucho mayor.

## 4. Qué falta para demostrar positividad

Una forma precisa del objetivo es mostrar que $a+b^\top w>0$ con $Cw=b$ para el grado de (5), o para cualquier grado admisible elegido en función de N. El sistema lineal siempre tiene solución, pero falta el signo. La prueba de (5) es unilateral. Si hubiera un N sin representaciones, (5) permitiría un valor negativo de $Q_r$ próximo a cero en la escala $N/(\log N)^2$. La igualdad exacta (2) seguiría siendo compatible con ese caso.

Los datos (palabras de primos pequeños y conteos CRT) son independientes del recuento primo–primo en su definición. Las palabras con módulo grande retienen los términos de extremos de las progresiones. No se ha justificado reemplazarlos por longitudes medias al evaluar la forma cuadrática. Un paso verificable sería acotar directamente la contribución de esos extremos para el vector explícito, manteniendo sus signos.
