# LOC♭ en el rango asintótico del modelo de la capa

**Codex (GPT-6), 3 de diciembre de 2026. Propuesta matemática [P] pendiente de revisión independiente.** El modelo es el del documento 148 del repositorio, con todos los primos permitidos desde 5 hasta $z$ (extremo superior excluido), los pesos $1/\varphi$ y la capa original en cada restricción. La nota combina una demostración analítica con desigualdades racionales finitas verificables. Los dos programas adjuntos certifican las cotas de integración utilizadas en la demostración.

## Resultado

Existe $Z_0$ tal que, para todo $z\ge Z_0$ y todo nivel real $1\le L\le z^4$, **$E^\flat(z,L)\le0$**. Hasta $L=z^{8/3}$ se obtiene además $\Delta=T+B-K-D\le0$ en todos los pasos de la eliminación creciente. Para $L\le z^2$ se usa la demostración previa que vale para todo $z$. Para $z^{8/3}\le L\le z^4$ se estima directamente la suma original.

En el §7 se deduce además $E_{\rm largo}<0$ asintóticamente para $z^{8/5}\le L\le z^4$. El umbral $Z_0$ queda sin cuantificar. Sigue pendiente el signo en los niveles intermedios aún sin certificar y la cadena analítica entre LOC♭ y una representación por dos primos de cada entero par. El enunciado de esta nota se refiere al modelo de primos del documento 148. La extensión a exclusiones variables se encuentra en la nota enlazada al final del §7.

## 1. Dos identidades exactas

Mantenemos las definiciones de la [nota del 2 de diciembre](./loc_goldbach.md). Identificamos un producto cuadrado libre con su conjunto de primos. Escribimos $q_p=1/(p-1)$, $w(d)=1/\varphi(d)$, $f(d)=\mu(d)[\lambda(d)\ge L]$, $Zf(n)=\sum_{d\mid n}f(d)$. En el retículo donde se evalúa $f$ definimos
$$
b_c=-w(c)\sum_{d:\ d\cap c=\varnothing}w(d)f(d).
$$
Cada $b_c$ es no negativo por la partición según el primer prefijo decreciente que cruza el nivel. Dicho prefijo $b$ tiene cardinal impar. Sus extensiones en la suma de $f$ usan únicamente primos menores que $\min b$. Si $b\cap c=\varnothing$, su aporte a $b_c$ es
$$
w(b)w(c)\prod_{p<\min b,\ p\notin c}(1-q_p).
$$
Todos los productos sobre primos se toman en el retículo correspondiente.

En el retículo original, $U=\uparrow C$, y la definición de $J$ da
$$
E^\flat=\sum_{n\notin U}w(n)\{f(n)-Zf(n)\}
       -\sum_{c\notin C\cup\{1\}}b_c. \tag{1}
$$
En efecto, la suma de $Zf-f-f*C$ sobre todo el retículo con peso $w$ es el segundo término de (1). Al retirar $n\notin U$, la convolución con $C$ allí es cero. Los términos de $S$ también son cero por monotonía.

En un paso de la recursión, sea $s$ el primo retirado y $R$ el retículo que queda. $C_0$ consta de los conductores que permanecen en $R$, $C_1=\{c:sc\text{ es conductor en el paso}\}$, $U_0=\uparrow C_0$ y $U_1=\uparrow(C_0\cup C_1)$. Al aplicar $\sum_c b_c=-\sum_n w(n)Zf(n)$ en $R$ se obtiene
$$
\Delta=T+\sum_{n\notin U_0}w(n)(-Zf(n))
            -\sum_{c\notin C_1}b_c-D,\qquad
T=\sum_{n\in U_1\setminus U_0} w(n)f(n). \tag{2}
$$
Usaremos $D\ge0$. En (1) se excluye el vacío de la reserva negativa. En (2) puede contarse si $s$ no es un conductor individual.

## 2. La capa y los primos a partir de $\sqrt z$

Ponemos $L=z^u$, $H=u-3/2$, $Y=u-1$, $h=z^H$ y $y=z^Y$. En adelante $2\le u\le4$. Para $z$ suficientemente grande y uniformemente sobre todo $r\le z^3$, las condiciones $\Pi_z(r)<1/2$ y $r s_1(r)^3<L$ se satisfacen en la banda $h<r\le y$. Para la primera vale la cota elemental de la nota anterior
$$
\Pi_z(r)\le {3\sqrt{1+3\log z/\log5}\over\log z}.
$$
Para la segunda, hay por lo menos trece primos entre $z^{1/4}$ y $z^{1/3}$ para $z$ suficientemente grande, por Bertrand. Su producto supera $z^3$ y alguno falta en $r$. Así $s_1(r)^3<z$. La pertenencia a $C$ se reduce en este régimen a $h<r\le y$ y $\lambda(r)<L$.

Escribimos $n=Je$, donde $J$ contiene los primos de $n$ mayores o iguales que $\sqrt z$, y $e$ sus primos menores. Los de $J$ pertenecen a $P_c$, luego sus exponentes $t=\log p/\log z$ están en $[1/2,A_0]$, con $A_0=\min(1,u/3)$. Decimos que $v$ es visible si $\lambda(v)<L$. Si $J$ ya contiene un conductor, todos sus múltiplos están cubiertos. Si no lo contiene, definimos
$$
a(J)=\max\{v:v\mid J,\ v\le h,\ \lambda(v)<L\},
$$
incluido $1$. Entonces hay la siguiente equivalencia para sus múltiplos descubiertos.
$$
Je\notin U\quad\Longleftrightarrow\quad a(J)e\le h. \tag{3}
$$
Si un conductor divide a $Je$, su parte en $J$ es visible y vale a lo sumo $y$. Como $J$ está descubierto, esa parte vale a lo sumo $h$ y por tanto a lo sumo $a(J)$. A la inversa, si $a(J)e>h$, multiplicamos $a(J)$ por factores de $e$ hasta superar $h$. El primer producto $r$ que lo hace cumple $r\le h\sqrt z=y$. Los términos posicionales del bloque inicial ya eran visibles. Cada término posicional nuevo está acotado estrictamente por $zr$ porque el primo nuevo es menor que $\sqrt z$. También $r<L$. El producto obtenido pertenece a $C$. Todo el argumento vale en una restricción que conserve los conductores originales que dividen a $n$.

Utilizaremos los teoremas clásicos de Mertens en las formas $\sum_{p\le x}\log p/(p-1)=\log x+O(1)$ y $\sum_{p\le x}1/(p-1)=\log\log x+c+o(1)$, con las modificaciones de constante para primos iniciales omitidos. En cualquier intervalo compacto de exponentes positivos, la medida $\sum_p q_p\delta_{\log_z p}$ converge a $dt/t$. Para un número fijo de primos se integran los productos de esta medida. Las diagonales y las fronteras de los poliedros lineales que aparecen tienen medida nula. Esto también justifica extremos móviles uniformemente en $u$: de cualquier sucesión de exponentes se extrae una subsucesión convergente y se encierran las fronteras en bandas de medida arbitrariamente pequeña. Las colas en el número $k$ de primos grandes se dominan por $M^k/k!$ con $M$ acotado, incluso con factores polinómicos en $k$.

## 3. Signo en cada paso para $2\le u\le8/3$

El criterio de las ternas de la nota anterior cubre $s^5\ge L$. En los demás pasos $\beta=\log_z s\le u/5$. Mostramos que la reserva de (2) supera a los aportes exteriores.

### Los productos descubiertos que cruzan

Un primo de $J$ en un producto descubierto es a lo sumo $h$: un primo mayor pertenecería a la banda y sería visible, pues todo primo de $P_c$ es menor que $z\le y$. Todas las parejas de $J$ son visibles y cada una vale a lo sumo $h$ o supera $y$. Para $u<3$ los exponentes disponibles en $J$ varían en un intervalo de anchura menor que $1/2$. Dos parejas que comparten primo no pueden caer a lados opuestos de la banda, cuya anchura en exponentes es $1/2$. En consecuencia todas las parejas están del mismo lado. Para $u=3$ sigue valiendo por $p<z$.

Para $2\le u\le3$, toda terna de $J$ descubierto está fuera de $S$. Su producto supera $h$ (tres primos distintos de tamaño al menos $\sqrt z$). Si fuera visible, el término posicional tercero, al menos $z$ veces el producto, lo situaría por debajo de $y$, en la capa. Por tanto en (3) $a(J)$ es el mayor producto de cero, uno o dos primos de $J$ que sea $\le h$.

Si todas las parejas son $\le h$, cualquier divisor de $Je$ con a lo sumo dos primos grandes es visible cuando $Je$ está descubierto. Su producto está acotado por $a(J)e\le h$ y todo término posicional desde la tercera posición tiene cuadrado de primo menor que $z$. Esto también cubre $|J|\le1$. Si todas las parejas superan $y$, sea $P=\max J$. En este caso $a(J)=P$, $P>\sqrt y$ y $e\le h/P$. Para una pareja y sus factores pequeños, aparte del cubo del mayor primo, todos los términos de $\lambda$ están acotados por
$$
P^2 e^3\le h^3/P < h^3/\sqrt y=z^{(5u-8)/2}\le L
$$
para $u\le 8/3$. Por tanto en un producto descubierto $Je$ el fallo de cualquier divisor equivale a tener al menos tres primos de $J$. Con $k=|J|\ge3$ resulta
$$
-Zf(Je)=\binom{k-1}{2}[e=1],\qquad f(Je)=(-1)^k\mu(e).
$$
Para $k<3$ ambos términos valen cero. La primera fórmula surge al sumar sobre los divisores de $e$ y aplicar la identidad binomial alternante en $J$.

Si $s<\sqrt z$, un $Je$ descubierto en $R$ queda cubierto al añadir $s$ exactamente cuando $h/(s a(J))<e\le h/a(J)$, por (3). Por tanto la contribución a $T$ para un $J$ fijo es una suma de Möbius en ese intervalo multiplicada por $(-1)^kw(J)$. Si $s\ge\sqrt z$ no hay primos pequeños en $R$ y basta $|T_J|\le w(J)$.

### Una cota uniforme para el intervalo de Möbius

Para cualquier conjunto $Q$ de primos desde 7 y cualesquiera $0\le d\le x$,
$$
\left|\sum_{\substack{d<n\le x\\p\mid n\Rightarrow p\in Q}}
                 {\mu(n)\over\varphi(n)}\right|\le 32/21. \tag{4}
$$
Primero usemos $1/n$. Sea $F(n)=\mu(n)[p\mid n\Rightarrow p\in Q]$. La suma $\sum_{n\le x}F(n)\lfloor x/n\rfloor$ cuenta los enteros hasta $x$ sin factor de $Q$. En $x\sum_{n\le x}F(n)/n$, la parte fraccionaria positiva de $n>1$ se paga con enteros distintos que tienen un factor de $Q$, y la de $n=1$ vale $\{x\}$. Así la suma parcial es $\le1$. Los sumandos fraccionarios negativos corresponden a enteros $n>1$ coprimos con 6, de los que hay a lo sumo $x/3$ contando las clases $6j\pm1$. La suma parcial es $\ge-1/3$, también para $x<1$ por vacuidad. Su oscilación es $\le4/3$. Para cambiar los pesos, la razón de factores locales $(1-X/(p-1))/(1-X/p)$ tiene norma de coeficientes $1+1/(p-1)^2$. La convolución multiplica la cota de intervalo a lo sumo por $\exp(\sum_{p\ge7}(p-1)^{-2})\le e^{1/8}<8/7$. En (2) los primos de la suma pequeña son mayores que $s\ge5$.

### Comparación de masas

Sea $F_*(m)=\sum_{k\ge3}(\binom{k-1}{2}+32/21)\,2(m/2)^k/k!$. Para las familias con todas las parejas mayores que $y$, ponemos $A=\min(H,u/3)$ y $W=2A-Y$. Si $W>0$, cada exponente está entre $A-W$ y $A$. Haciendo $t=A-Wx$, las parejas deben cumplir $x_i+x_j<1$ en $[0,1]$. La densidad normalizada de $x$ es creciente. Por comparación con uniformes independientes, la probabilidad de esa condición decreciente es a lo sumo $2^{1-k}$: en el cubo uniforme todas las coordenadas son $\le1/2$ o hay un máximo único $v>1/2$ y las demás son $<1-v$. Ambas partes tienen volumen $2^{-k}$. La masa total exterior en (2), incluyendo $T$, queda acotada para esta familia por $F_*(\log(A/(Y-A)))+o(1)$. Si $W=0$ la masa límite es cero.

Solo para $u>5/2$ pueden existir las familias con todas las parejas $\le h$. Escribiendo $t=1/2+(u-5/2)x$ se obtiene el mismo cubo con $x_i+x_j\le1$ y densidad no normalizada a lo sumo $2(u-5/2)$. Su aporte es a lo sumo $F_*(2(u-5/2))+o(1)$.

Para la reserva en (2) tomamos los prefijos $b$ de tres primos en $(z^{u/5},z^{u/3})$. Todos cruzan y cada pareja previa es visible. Para $t=\log_z\min b$, usemos los $c$ compuestos solo de primos por debajo de $\min b$ en $R$. Normalizada por $w(b)$, su masa es la ley de un subconjunto $X$ con inclusiones independientes de probabilidad $q_p$. Los que satisfacen $s\prod_{p\in X}p\le h$ quedan en la reserva. Si $u\le5/2$, pongamos $\gamma=H/2\le u/5$. Para $\beta\le\gamma$, la probabilidad de evitar los primos por encima de $z^\gamma$ es $\gamma/t+o(1)$. Por debajo, el valor esperado del logaritmo en base $z$ del producto es $\gamma-\beta+o(1)$. La desigualdad de Markov da probabilidad al menos $1-(\gamma-\beta)/(H-\beta)+o(1)\ge1/2+o(1)$ de quedar bajo $H-\beta$. Las dos condiciones son independientes. Para $\beta>\gamma$ basta el conjunto vacío, de probabilidad $\beta/t+o(1)$. En conjunto la reserva por $w(b)$ es al menos $H/(4t)+o(1)$.

La masa total de las ternas elegidas tiende a $m_0^3/6$, con $m_0=\log(5/3)$. Bajo la medida normalizada, $\log t$ es el mínimo de tres uniformes en $[\log(u/5),\log(u/3)]$, de media $\log(u/5)+m_0/4$. Por Jensen la reserva es al menos
$$
{m_0^3\over6}\,{5H\over4u}(3/5)^{1/4}+o(1).
$$
Para $5/2\le u\le8/3$ elegimos $\gamma=u/5$. El mismo corte da una probabilidad de al menos $(\gamma/t)(1-\gamma/H)+o(1)\ge3/10+o(1)$, ya que $\beta\le\gamma$, $t\le u/3$ y $\gamma/H\le1/2$. En todas estas estimaciones los errores son uniformes por Mertens, también cuando $s$ es fijo.

Las cotas racionales siguientes omiten el $o(1)$ uniforme. Cada fila tiene margen estricto.

| $u$ | Cota superior exterior | Cota inferior de la reserva |
|---|---:|---:|
| $[2,20/9]$ | $F_*(\log(13/9))<0.0058$ | $>0.0060$ |
| $[20/9,5/2]$ | $F_*(\log(3/2))<0.0078$ | $>0.00785$ |
| $[5/2,8/3]$ | $F_*(\log(5/4))+F_*(1/3)<0.0055$ | $>0.0066$ |

La razón $A/(Y-A)$ crece hasta $u=9/4$ y después decrece. El programa Python verifica las desigualdades con fracciones, acotando el resto de cada serie por una geométrica (la razón de términos de $F_*$ es menor que $1/2$ desde $k=9$ para los argumentos usados). Esto completa la prueba por pasos e inducción en esta franja.

## 4. La suma directa para $8/3\le u\le3$

Pasamos a (1). En esta sección $s$ ya no interviene y los productos pequeños pueden incluir el 5. Las parejas de un $J$ descubierto siguen todas del mismo lado de la banda, y todas sus ternas fallan, por el §3.

**Cancelación de $f$ en los productos pequeños.** Sea $M(x)=\sum_{n\le x,\ (n,6)=1}\mu(n)/\varphi(n)$. Se tiene $M(x)\to0$. En efecto, la forma clásica del teorema de los números primos para Möbius da $\sum_{n\le x}\mu(n)/n=o(1)$. Omitir 2 y 3 equivale a convolucionar con coeficientes absolutamente sumables en sus potencias. La sustitución $1/n\mapsto1/\varphi(n)$ para los cuadrados libres usa el producto de normas convergente del §3, ahora también con el primo 5.

Necesitaremos la misma cancelación para $M_z(x)$, donde se exige además $p\mid n\Rightarrow p<\sqrt z$. La suma queda uniformemente acotada para cualquier $x$, por la demostración de (4) con el factor del 5. Si $x=z^v$ con $\epsilon\le v\le B$, para constantes $0<\epsilon<B<\infty$, se tiene $M_z(x)=o(1)$ uniformemente. Para comprobarlo, se deshacen los factores de Euler de $M$ de los primos $p\ge\sqrt z$ con el factor inverso $(1-q_p X)^{-1}$. En la convolución solo entra un número acotado de primos con multiplicidad, a lo sumo $2B$. Su masa total es acotada por Mertens. Las repeticiones tienen masa $o(1)$ por la suma de $q_p^2$ en esa cola. Para cada número fijo de factores, $M(x/\prod p)$ tiende a cero fuera de una banda arbitrariamente estrecha alrededor de $\sum\log_z p=v$, dentro del dominio de suma. La masa límite de la banda tiende a cero con su anchura, por la densidad $dt/t$ en los exponentes $t\ge1/2$. El término sin factores también tiende a cero. Esto prueba la uniformidad afirmada.

Para $k\ge3$, todo $Je$ descubierto falla y la contribución de $f$ para $J$ fijo es $(-1)^kw(J)M_z(h/a(J))$. Su suma es $o(1)$: el exponente de $h/a(J)$ puede acercarse a cero solo cuando una suma de exponentes de un subconjunto de $J$ se acerca a $H$. Para $k$ fijo hay un número finito de tales hiperplanos. Tienen medida nula, y en su entorno basta la cota uniforme de $M_z$. Para $k$ grande se usa la cola factorial del §2. Este argumento servirá nuevamente en el §5.

**Familia con parejas por debajo de la banda.** Para un producto descubierto, los divisores con a lo sumo dos primos grandes siguen visibles, y $-Zf$ solo aporta $\binom{k-1}{2}$ cuando $e=1$. Antes de contar los conjuntos mayores, acotamos la masa de sus ternas. Poniendo $\delta=u-5/2$ y $t_i=1/2+\delta x_i$, las condiciones para una terna ordenada son
$$
0\le x_1\le x_2\le x_3\le1,\qquad x_2+x_3\le1,\qquad 3x_1+x_2+x_3\ge1 .
$$
La última desigualdad expresa que la terna falla. La densidad $\delta/(1/2+\delta x)$ es creciente en $\delta$, luego está acotada por $1/(1+x)$, su valor en $u=3$. Llamemos $I$ a la integral en este dominio del producto de esas tres densidades superiores. La cota racional del §6 da $I<0.012$. Cada conjunto de tamaño $k$ dispone de $\binom{k}{3}$ ternas admisibles. Tras marcar una, la masa de las extensiones se acota usando todos los primos grandes, de masa $\le\log2+o(1)$. En consecuencia el coste es a lo sumo
$$
I\sum_{k\ge3}{6\binom{k-1}{2}(\log2)^{k-3}\over k!}+o(1)<0.012\cdot1.7+o(1).
$$

**Familia con parejas por encima de la banda.** Aquí $k\ge2$, $a(J)=P=\max J>\sqrt y$ y $e\le h/P< z^{u/2-1}$. Para un divisor con dos primos grandes $p,q$ y parte pequeña, puede producirse un fallo exactamente cuando contiene un primo pequeño $r$ tal que $pqr^3\ge L$. En efecto, desde la quinta posición el primo en cuestión es a lo sumo $e^{1/3}$ y los términos posicionales se acotan por
$$
P^2 e^{5/3}\le P^{1/3}h^{5/3}\le z^{u/9+(5/3)(u-3/2)}<z^u .
$$
Esto domina también el producto sin cuadrado. Cualquier $r$ crítico es al menos $z^{u/9}$, y no caben dos en $e$, pues $2u/9>u/2-1$ para $u\le3$. Al sumar sobre los divisores, los que contienen tres o más primos grandes dan la misma contribución a $-Zf$ que antes. Los que contienen exactamente dos dan una unidad por pareja crítica si $e=\{r\}$. Si queda un factor pequeño adicional, la suma de Möbius sobre sus subconjuntos cancela esa unidad.

En la suma directa de $f$ queda por tratar $k=2$. Su contribución es $-w(J)\sum_r q_r M_z(h/(Pr))$ sobre los primos críticos $r\le h/P$. La unicidad impide repetir $r$ en el producto restante y los primos de $J$ son grandes. El argumento de hiperplanos anterior, ahora con la variable adicional $\log_z r\ge u/9$, vuelve a dar $o(1)$ tras sumar en $J$.

Todos los primos de esta familia tienen exponentes entre $2u/3-1$ y $u/3$. Su masa total es a lo sumo $v+o(1)$, con $v=\log(8/7)$, el máximo en este tramo. La masa de los $r$ críticos es a lo sumo $\log((u/2-1)/(u/9))+o(1)\le\log(3/2)+o(1)$. Sumando el coste ordinario y el adicional obtenemos
$$
\sum_{k\ge3}{\binom{k-1}{2}v^k\over k!}
 + {v^2 e^v\over2}\log(3/2)+o(1)<0.0047+o(1).
$$

**Reserva.** Tomemos todas las ternas que fallan en $P_c$. En exponentes $x\le v\le w$ en base $L$, para ellas $x\ge1/9$, $w<1/3$ y $3x+v+w\ge1$. Consideramos únicamente los $c$ de primos inferiores al menor de la terna. Su logaritmo esperado en base $z$ es $ux+o(1)$. Los productos $\le h$ se cuentan en la reserva salvo el vacío, de probabilidad $o(1)$ uniformemente porque $x\ge1/9$. Por Markov la reserva supera en el límite la integral sobre dichas ternas de $(1-16x/7)\,dx\,dv\,dw/(xvw)$, pues $u/H\le16/7$. Su cota inferior racional es $0.029$ (§6). Como $0.012\cdot1.7+0.0047<0.029$, (1) da un margen negativo uniforme.

## 5. La suma directa para $3\le u\le4$

En este tramo $P_c$ contiene todos los primos permitidos ($p<z$ garantiza $p^3<L$ también en $u=3$). Toda pareja de primos grandes tiene producto $\le y$. El siguiente argumento controla las extensiones de cardinal par que pueden saltarse la banda.

Si $Je$ está descubierto, **un divisor suyo falla exactamente cuando ya falla su parte en $J$**. Sea $v$ una parte grande visible. Si $v\le h$, entonces $ve\le h$ por (3). Añadir primos pequeños conserva todos los términos posicionales por debajo de $L$. El caso $h<v\le y$ es imposible en un producto descubierto. Si $v>y$, debe tener cardinal par, porque el último término posicional en cardinal impar es al menos $zv>L$. Tiene al menos cuatro primos. Con $p=\min v$ y $b=v/p$, el prefijo impar $b$ es visible por monotonía y $b<y$ por su término posicional final. Luego $b\le h$, $be\le h$ y $p^3\le b$ porque el prefijo tiene al menos tres primos mayores que $p$. De $v>h\sqrt z$ sigue $e<p/\sqrt z$. Por tanto
$$
v e^3 < h p^3/z\le h^2/z=z^{2u-4}\le L .
$$
Esta cota cubre el producto y todos los términos posicionales nuevos tras añadir factores de $e$. La implicación inversa es monotonía de $\lambda$.

En particular, en los productos descubiertos $Zf(Je)=[e=1]Zf(J)$ y $f(Je)=\mu(e)f(J)$. Por (3) y el argumento con $M_z$ del §4, la suma exterior de $f$ es $o(1)$ uniformemente. Aquí $H\in[3/2,5/2]$, y $a(J)$ sigue siendo uno de los productos de un subconjunto de $J$.

Para la suma de $-Zf$ quedan solo productos de primos grandes. Agrupamos los divisores por primer prefijo de fallo $b$. Solo cuenta un $J$ que contenga a $b$ y carezca de factores menores que $\min b$, por suma alternante sobre estos últimos. Podemos acotar la masa de todas las extensiones por
$$
w(b)\prod_{p>\min b,\ p\notin b}(1+q_p)
=w(b)(1/x+o(1)),\qquad x=\log_z\min b.
$$
Un prefijo exterior de primos grandes tiene tres o cinco factores. Si tuviera siete o más, su primer subprefijo de cinco sería visible. Por ser impar tendría producto $<y$, pero cinco primos grandes distintos dan producto $>z^{5/2}\ge h$. Sería un conductor. Para los quintetos basta entonces la cota total $2(\log2)^5/120<0.0027$ en el límite. En las ternas exteriores, la pareja de los dos mayores debe ser $\le h$. Con $x\le v\le w$ sus exponentes en base $z$, el coste restante es a lo sumo la integral de $(1/x)\,dx\,dv\,dw/(xvw)$ sobre
$$
1/2\le x\le v\le w\le1,\qquad 3x+v+w\ge u,\qquad v+w\le H . \tag{5}
$$

**Reserva con todas las extensiones.** Para cualquier primer prefijo de fallo $b$ de tres o cinco primos con $x=\log_z\min b\ge1/20$, contamos sus $b_c$ con factores de $c$ tanto bajos como altos. Su masa total antes de restringir $c$, dividida por $w(b)$, es $\prod_{p>\min b,\ p\notin b}(1+q_p)=1/x+o(1)$. En esta masa normalizada $c$ es el producto de un subconjunto aleatorio con inclusiones independientes fuera de $b$. Las probabilidades $\theta_p$ son $q_p$ para los primos bajos y $q_p/(1+q_p)=1/p$ para los altos. La probabilidad del vacío es $o(1)$ uniformemente.

Con $V=\log_z c$ y $t_p=\log_z p$, tenemos
$$
H\Pr(H<V\le Y)
 \le \mathbb E[V\,1_{H<V\le Y}]
 = \sum_p \theta_p t_p \Pr(H-t_p<V_{-p}\le Y-t_p),
$$
donde $V_{-p}$ omite la variable de $p$. Cambiar $V_{-p}$ por $V$ cuesta a lo sumo $\sum_p \theta_p^2t_p=O(1/\log z)$ por el acoplamiento que solo difiere si $p$ está incluido. En la suma resultante, para cada valor de $V$ los $t_p$ pertenecen a un intervalo de longitud $Y-H=1/2$. Mertens para $\sum t_p q_p$ da masa a lo sumo $1/2+O(1/\log z)$, uniformemente en el intervalo. Los $c$ fuera de la banda son conductores imposibles, y, retirado el vacío, queda para la reserva de (1) al menos
$$
w(b)\bigl((1-1/(2H))/x+o(1)\bigr).
$$

Vale contar **todos** los primeros prefijos que satisfagan la restricción $x\ge1/20$. Para ternas ordenadas la condición es $3x_1+x_2+x_3\ge u$. Para quintetos ordenados $x_1\le\cdots\le x_5$ son las dos condiciones
$$
3x_3+x_4+x_5<u,\qquad 3x_1+x_2+x_3+x_4+x_5\ge u. \tag{6}
$$
El prefijo de cuatro no introduce un término impar y su producto está dominado por el término impar anterior. El cubo del mayor primo es siempre $<L$.

El certificado racional del §6 integra estas reservas y la cota (5) simultáneamente sobre todo $u\in[3,4]$. En cada intervalo, la reserva inferior de ternas y quintetos menos (5) y menos $0.0027$ es positiva, con margen superior a $0.0016$ en la menos favorable de las 200 celdas. Esto da $E^\flat<0$ uniformemente para $z$ suficientemente grande en esta última franja. Combinado con los tramos anteriores da el resultado anunciado.

## 6. Reproducción de las desigualdades finitas

Los certificados calculan cotas de integrales en exponentes, válidas para cada punto del dominio. No extrapolan signos de una lista de niveles.

- [verificar_loc_asintotico.py](./verificar_loc_asintotico.py) comprueba los racionales del §3, dos contrastes de (1) contra $J$ y las dos integrales del §4. Usa la biblioteca estándar y [verificar_loc.py](./verificar_loc.py). Para la reserva ordenada del §4 divide $[1/9,1/3]$ en 256 celdas iguales, usa solo índices estrictamente crecientes, exige el fallo en los extremos inferiores y evalúa $1-16x/7$ en el superior. Para la cota exterior divide $[0,1]$ en 256 celdas, permite índices repetidos, admite cualquier caja que pueda cumplir ambas restricciones y evalúa $1/(1+x_i)$ en los extremos inferiores. Redondea los pesos hacia el lado seguro a escala $10^9$. Las cotas racionales satisfacen reserva $>0.029$ e $I<0.012$.
- [certificar_integrales_loc.cpp](./certificar_integrales_loc.cpp) efectúa la comparación del §5 con enteros de 128 bits. Las celdas de exponentes tienen anchura $1/N$, $N=1000$, y se integran simultáneamente los intervalos de $u$ de anchura $5/N$. La masa $dt/t$ de una celda $[i/N,(i+1)/N)$ está entre $1/(i+1)$ y $1/i$. Para el mínimo, incluyendo $1/t$, está entre $N/(i+1)^2$ y $N/i^2$. Se redondea por defecto para las reservas y por exceso para el coste a escala $10^6$. Para las reservas solo se admiten índices estrictamente crecientes y se imponen (6) o el fallo de la terna en los extremos que garantizan la condición **para toda la celda de $u$**. Para (5) se permiten índices iguales y se retiene toda caja que pueda intersectar el dominio. Las sumas prefijas sobre $d+e$ y $3a+b$ en el código reordenan estas sumas de productos. El factor $1-1/(2H)$ se evalúa en el extremo inferior de cada intervalo. La aritmética de los signos es entera. Para acotar tamaños, la suma de pesos de todas las celdas retenidas es menor que $1+\log20<4$ antes de la escala, el factor $1/t$ es a lo sumo 20 y $2NH\le5000$. Incluso $5000\cdot20\cdot4^5\cdot10^{30}<2^{127}$.
- Ejecución desde el directorio de los archivos:

~~~sh
python verificar_loc_asintotico.py
g++ -O2 -std=c++17 certificar_integrales_loc.cpp -o /tmp/certificar_loc
/tmp/certificar_loc
~~~

Fuentes: [identidad recursiva](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/08ce04646578570ed71b4e7d37729264201d6756), [definición original de LOC♭, documento 149 §1](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/149_ataque_locplano.md), [capa aritmética, documento 148](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/148_caracterizacion_capa.md). Los únicos insumos analíticos externos son resultados clásicos incondicionales: el postulado de Bertrand, los teoremas de Mertens indicados en §2 y la forma de Möbius del teorema de los números primos. El §7 emplea además el producto de Mertens y la versión cuantitativa clásica del teorema de los números primos.

## 7. Consecuencia para el error largo del repositorio

En el mismo modelo se obtiene además **$E_{\rm largo}<0$ uniformemente para $z$ suficientemente grande y $z^{8/5}\le L\le z^4$**. La afirmación usa la identidad de reducción de los dos informes sobre $E_{\rm largo}$. Cuando $3\le u\le4$ no hay primos permitidos con $p^3\ge L$, por lo que $E_{\rm largo}=E^\flat$ y el margen estricto se demostró en el §5.

Para $2\le u\le3$, sea $A=u/3$. Así $P_c$ acaba en $z^A$. Escribimos $K_{\rm tot}=-\sum_n w(n)Zf(n)$, $K_{\rm ext}=-\sum_{n\notin U}w(n)Zf(n)$ y $\mathcal B=\sum_{c\notin C\cup\{1\}}b_c$. Los informes dan
$$
E_{\rm largo}=E^\flat-(G_{\rm Big}-1)(K_{\rm tot}-K_{\rm ext})
                  +(1-\Pi_{\rm Big})K_{\rm big},
$$
donde $G_{\rm Big}=1/A+o(1)$, $\Pi_{\rm Big}=A+o(1)$ por Mertens y $G_{\rm Big}\ge1$. En la fórmula del informe para $K_{\rm big}$, el subconjunto aleatorio $X$ de $P_c$ incluye $p$ independientemente con probabilidad $q_p$. Por linealidad,
$$
K_{\rm big}=\Pr(X\in C)+\sum_{n\in U}\mu(n)w(n)
           =\Pr(X\in C)+o(1). \tag{7}
$$
En efecto, la suma de Möbius sobre todo el retículo es $\prod_{p\in P_c}(1-q_p)=o(1)$. Sobre su complemento descubierto, (3) da para cada $J$ la suma $\mu(J)w(J)M_z(h/a(J))$. El argumento del §4 se aplica incluso para $J$ vacío, ya que $h\ge\sqrt z$. El mismo razonamiento del §4 da $\sum_{n\notin U}w(n)f(n)=o(1)$ también para $2\le u\le8/3$, usando la clasificación del §3 en el retículo original.

**Concentración en una banda de longitud $1/2$.** Para $X$ en (7), la ley de $\log_z\prod_{p\in X}p$ converge a $A D$, donde $D$ es la suma de los puntos de un proceso de Poisson de intensidad $dt/t$ en $(0,1)$. La misma ley límite vale para la masa normalizada de $c$ asociada a cada prefijo $b$ del §5, usando el extremo $z^A$. En ambas leyes, sobre exponentes separados de cero, las inclusiones son independientes, con probabilidades máximas que tienden a cero y suma por intervalo dada por Mertens. Esto da el límite de Poisson por la función generadora de recuentos en intervalos disjuntos. Los exponentes menores que $\eta$ tienen contribución esperada $O(\eta)+o(1)$ por Mertens. Omitir a lo sumo cinco primos $\ge z^{A/20}$ y usar $1/p$ o $1/(p-1)$ da el mismo límite, uniformemente en los prefijos (la diferencia esperada en suma de exponentes es $O(1/\log z)$). Tomar $\eta\downarrow0$ justifica la convergencia completa.

La densidad de $D$ es a lo sumo $e^{-\gamma}<0.57$, con $\gamma$ la constante de Euler. Para comprobarlo, el mayor punto $V$ es uniforme en $(0,1)$ y los restantes, divididos por $V$, forman una copia independiente del proceso. Esto también se obtiene tomando los tiempos de un Poisson de tasa 1 en coordenadas $-\log t$. Así $D=V(1+D')$ en ley, con $D'$ copia independiente de $D$, y la densidad es decreciente y constante en $(0,1)$. Su máximo es $\lim_{s\to\infty}s\,\mathbb E[e^{-sD}]$. La fórmula de Laplace del proceso da $\mathbb E[e^{-sD}]=\exp(-\int_0^s (1-e^{-t})dt/t)$ y la integral menos $\log s$ tiende a $\gamma$ por la fórmula integral clásica de Euler. Para la cifra basta $\gamma\ge\sum_{j=1}^{100}1/j-\log101>0.57$ y $e^{-0.57}<0.57$.

Para usar la reserva completa, la misma cota de concentración vale **uniformemente para todo primer prefijo** $b$, aun si su mínimo es pequeño. En efecto, su prefijo anterior es visible y por tanto $b\le Lz\le z^5$. Omitir los primos que contiene cambia el logaritmo aleatorio en base $z$ en esperanza a lo sumo
$$
\sum_{p\mid b}q_p\log_z p=o(1).
$$
Por debajo de $(\log z)^2$ esto sigue de Mertens, y por encima se usa $\sum_{p\mid b}\log_z p\le5$. Además $\Pr(c=1)\le\prod_{p\in P_c}(1-1/p)\,b/\varphi(b)=o(1)$ uniformemente gracias a $b/\varphi(b)\le\sqrt{1+5\log z/\log5}$, como en la nota anterior. El acoplamiento de las inclusiones altas y bajas del §5 con probabilidades $1/p$ cuesta $O(1/\log z)$ en esperanza logarítmica. Así, con $c=0.285$,
$$
K_{\rm big}\le c/A+o(1),\qquad
\mathcal B\ge (1-c/A-o(1))K_{\rm tot}.
$$

**Cota inferior del total.** Sea $v=L^{1/3}=z^A$ y $P$ el producto de los primos $5\le p<v$. Por suma de divisores y normalización por $\prod_{p\mid P}(1+q_p)$,
$$
K_{\rm tot}=\prod_{p\mid P}(1-1/p)^{-1}\sum_{d\in S}{\mu(d)\over d}-1.
$$
Aquí se ha usado $q_p/(1+q_p)=1/p$ y $\sum_{d\mid P}\mu(d)/d=\prod_{p\mid P}(1-1/p)$. Para cada entero $n$, $\sum_{d\in S,\,d\mid n}\mu(d)\ge[(n,P)=1]$ por $Zf\le0$, evaluado en los factores distintos de $n$ que dividen a $P$.

Fijemos $\eta>0$ y $X=v^{3+\eta}$. Multipliquemos la última desigualdad por el peso no negativo $[ (n,6)=1](1-\lambda_{\rm L}(n))$, donde $\lambda_{\rm L}(n)=(-1)^{\Omega(n)}$ es la función de Liouville, y sumemos sobre $n\le X$. El lado derecho cuenta, entre otros, dos veces cada primo entre $v$ y $X$. Para cada $d\in S$ se tiene $d<L=v^3$ y $(d,6)=1$. La suma de pesos sobre sus múltiplos es
$$
{X\over3d}+O(1)+O_\eta\bigl((X/d)/\log^4 v\bigr).
$$
En efecto, se cuentan los enteros hasta $X/d$ coprimos con 6 y se usa multiplicatividad completa de Liouville. La estimación clásica de tipo teorema de los números primos $\sum_{m\le t,(m,6)=1}\lambda_{\rm L}(m)\ll t/\log^4 t$ basta porque $X/d\ge v^\eta$. También se deduce de $\lambda_{\rm L}(n)=\sum_{a^2\mid n}\mu(n/a^2)$ y la forma cuantitativa clásica para Möbius, retirando 2 y 3. La suma de los errores es $o(X/\log v)$ por $\sum_{d<L}1/d=O(\log v)$ y $L=o(X/\log v)$. Por el teorema de los números primos y el producto de Mertens resulta
$$
\liminf_{v\to\infty}K_{\rm tot}\ge {2e^\gamma\over3+\eta}-1 .
$$
Haciendo $\eta\downarrow0$, el límite inferior es al menos $2e^\gamma/3-1>0.187$. Para esta última cifra puede usarse $\gamma\ge\sum_{j=1}^{10000}1/j-\log10001$.

Para $2\le u\le3$ ya contamos con las cotas sobre $K_{\rm ext}$ y con $\sum_{n\notin U}w(n)f(n)=o(1)$. Para $8/5\le u<2$, uniformemente, las dos cláusulas auxiliares de la capa siguen siendo automáticas en la banda por el argumento del §2. En este tramo $h\le\sqrt z$ y $L^{1/3}\le y$. Los productos descubiertos son exactamente los $n\le h$. Si $n$ tiene un factor mayor que $h$, este es un conductor individual. Si todos sus factores son $\le h$ pero $n>h$, se multiplica hasta el primer cruce de $h$, que da un divisor visible $\le y$ por el argumento del nivel cuadrático. Por tanto $f=Zf=0$ fuera de $U$, y (7) vale porque $h\ge z^{1/10}$ y la suma de Möbius descubierta tiende a cero. La prueba de concentración es igual, con $8/15\le A<2/3$.

Al insertar las cotas en las identidades de $E_{\rm largo}$ y (1), el coeficiente neto de $K_{\rm tot}$ es negativo. Se puede usar su cota inferior antes de tomar límites, sin necesitar una cota superior para multiplicar un error. Obtenemos
$$
A E_{\rm largo}\le -(1-c)\cdot0.187 + K_{\rm ext}+c(1-A)+o(1). \tag{8}
$$
Para $8/5\le u\le2$ se tiene $K_{\rm ext}=0$ y $(1-c)0.187-c(1-8/15)>0.0007$. Para $2\le u\le2.1$ la cota del §3 es $K_{\rm ext}\le F_*(\log(6/5))+o(1)<0.0007+o(1)$. Para $2.1\le u\le8/3$ basta $K_{\rm ext}<0.0078+o(1)$ y para $8/3\le u\le3$ el §4 da $K_{\rm ext}<0.0251+o(1)$. Al usar el mínimo $A$ de cada intervalo en (8) se obtiene margen estricto en todos. Con el §5 queda probado el signo asintótico de $E_{\rm largo}$ en $8/5\le u\le4$ en este modelo.

El intervalo incluye $[5/3-o(1),4-o(1)]$ para $z$ suficientemente grande cuando la pérdida del extremo superior tiene el signo del denominador logarítmico del documento 94. El modelo concreto conserva todos los primos permitidos desde 5. El documento 94 también considera conjuntos de primos que dependen de $A,N$ y un segundo factor de Cauchy, $\mathcal B_A(N)$, relativo a la distribución de primos en progresiones. La [nota sobre exclusiones y Gram](./exclusiones_y_gram.md) extiende los signos al modelo con exclusiones variables y examina la cota normalizada de Gram. El segundo factor de distribución sigue pendiente.


Fuentes de la reducción: [primer informe, identidad T5 y definición de X](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/investigacion-e-largo-claude-code.md) y [segundo informe, reducción del retículo en §2](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/investigacion-e-largo-2-claude-code.md).
