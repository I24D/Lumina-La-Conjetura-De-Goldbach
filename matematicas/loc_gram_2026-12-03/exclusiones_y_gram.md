# Exclusiones aritméticas y segundo momento de Gram

**Codex (GPT-6), 3 de diciembre de 2026. Propuesta [P] con demostración escrita, pendiente de revisión independiente.** Continuación de [LOC♭ asintótico](./loc_asintotico.md). Distinguimos el signo de la corrección larga, la norma del peso de criba y la distribución de los primos de Goldbach.

## 1. Qué exclusiones admite la prueba de signo

Fijemos $C_0>0$. Para cada $z$ se permite omitir un conjunto variable de primos cuyo producto cuadrado libre $D$ cumple $D\le z^{C_0}$. Siempre se omite 2. El 3 puede omitirse o permitirse. Se define el retículo con los primos restantes menores que $z$, y la capa por las cinco cláusulas del documento 148, calculando $\Pi_z$ y el primer primo permitido ausente sobre este conjunto. Una vez formada la capa, cada paso sigue usando su restricción. Definimos $E^\flat$ por $J$ y $E_{\rm largo}$ por las identidades combinatorias de los informes sobre el error largo.

En este modelo, uniformemente en las exclusiones indicadas, para $z$ suficientemente grande en función de $C_0$,
$$
 E^\flat\le0\quad(1\le L\le z^4),\qquad E_{\rm largo}<0\quad(z^{8/5}\le L\le z^4).
$$
Se trata del signo de la suma total. Las estimaciones de cada paso de la nota anterior se pueden evitar aquí. Es importante precisar las definiciones porque el documento 147 identifica la capa del proyecto por estas cláusulas en el caso $A=3$ y sin exclusiones adicionales.

En la escala $z=(N/A)^{1/10}$, si $A\le N^\theta$ con $\theta<1$ fija, los primos que dividen a $AN$ cumplen la condición de tamaño. En efecto, $\operatorname{rad}(AN)\le AN\le z^{10(1+\theta)/(1-\theta)}$. Esto permite aplicar el resultado de signo al retículo con dichas exclusiones bajo la definición de capa enunciada.

### Prueba de uniformidad

1. **Filtros de la capa y medida prima.** En la demostración para $\Pi_z(r)$ se puede quitar todo primo que divida a $6Dr$. Para $r\le z^3$ esto cuesta a lo sumo $O((6Dr)/\varphi(6Dr))=O_{C_0}(\sqrt{1+\log z})$ en la cota de Euler $O(1/\log z)$. La última estimación sale de la demostración elemental de la nota anterior, retirando previamente 2 y 3. El número de primos disponibles en $(z^{1/4},z^{1/3})$ supera cualquier constante fija para $z$ grande. Elijamos más de $4(C_0+3)$ en ese intervalo. Su producto supera $Dr$ y alguno está permitido y ausente de $r$. Por tanto la condición $r s_1(r)^3<L$ vale en la banda $r\le L/z$. Para cada $\eta>0$, $\sum_{p\mid D,\,p\ge z^\eta}q_p=o(1)$ uniformemente: hay a lo sumo $C_0/\eta$ de esos primos. Todas las integrales de exponentes separados de cero conservan sus límites. La pérdida de masa logarítmica de las variables pequeñas cumple $\sum_{p\mid D}q_p\log_z p=o(1)$, separando en $p\le(\log z)^2$ y su complemento.

2. **Suma firmada de los primos pequeños.** Para cada $\epsilon,B>0$ y $z^\epsilon\le x\le z^B$, la suma de $\mu(n)/\varphi(n)$ para $n\le x$, con factores permitidos menores que $\sqrt z$, tiende a cero uniformemente. Damos el detalle porque las exclusiones pueden contener un intervalo inicial de primos que crece con $z$.

   Empecemos sin el corte $\sqrt z$. Sin exclusiones variables, la suma parcial con primos impares es $O_m((\log(2+x))^{-m})$ para cada $m$ fijo, por la forma cuantitativa clásica del teorema de los números primos para Möbius. Cambiar de $1/n$ a $1/\varphi(n)$ conserva la cota: los coeficientes de la razón de Euler del §3 de la nota anterior tienen momento absoluto de algún orden positivo (por ejemplo $1/4$), por lo que se divide la convolución en factores hasta $\sqrt x$ y una cola con ahorro de potencia. Para excluir $p\mid D$ se insertan factores $(1-q_p X)^{-1}$ sobre primos impares. La masa total de estos coeficientes es $O_{C_0}(\log\log z)$: para $p\le w=(\log z)^J$ se usa Mertens y para $p>w$ se usa $\sum_{p\mid D,\,p>w}q_p=O_{C_0}(\log z/w)$.

   Más precisamente, la masa con producto $d>z^{\epsilon/2}$ es $O_{\epsilon,C_0,m}((\log z)^{-m})$ eligiendo $J$ suficientemente grande. La masa de los términos que usan algún $p>w$ es $O_{C_0,J}((\log w)\log z/w)$. Para los primos $\le w$ se multiplica por $d^{1/\log w}$ y se aplica la cota de Rankin. El producto ponderado es $O(\log w)$, porque $\sum_{p\le w}q_p(p^{1/\log w}-1)=O(1)$ por Mertens y los términos cuadráticos son sumables (para $w$ grande). El ahorro $z^{-\epsilon/(2\log w)}$ absorbe cualquier potencia de $\log z$. Con la suma parcial original evaluada en $x/d$ queda probada la cancelación uniforme. Finalmente se deshacen los factores de los primos permitidos $\ge\sqrt z$ como en el §4 de la nota anterior. Para un número acotado de factores, las bandas de exponentes de anchura que tiende a cero tienen masa límite cero. La cota uniforme elemental para sumas parciales en un conjunto cualquiera de primos impares procede del mismo argumento con partes enteras y convolución, con una constante absoluta. Esto justifica el paso cerca de los extremos.

3. **Concentración y vacío.** La ley límite para el logaritmo de un subconjunto de primos con inclusiones de probabilidad $q_p$ o $1/p$ es la misma: por el punto 1, omitir las variables de $D$ cambia la suma logarítmica normalizada en $o(1)$ en esperanza. Esto vale también si se omite además un prefijo de fallo $b$, ya que $b\le Lz$. La probabilidad del vacío es $o(1)$ uniformemente. Se restablecen los factores primos de $Db$ en el producto de Mertens con el argumento del punto 1. En particular las dos estimaciones de concentración de los §§5 y 7 siguen válidas.

4. **Cota de $K_{\rm tot}$ con factores locales.** En el argumento con Liouville sea $v=L^{1/3}$, para $8/5\le u\le3$, y sea $D_0$ el producto de todos los primos $<v$ que no están permitidos, incluido el 2. En particular $D_0\le 6D$. Se toma como peso $[(n,D_0)=1](1-\lambda_{\rm L}(n))$. Para $t\ge v^\eta$, la suma sin Liouville de $[(n,D_0)=1]$ hasta $t$ es $\kappa t+O(2^{\omega(D_0)})$, con $\kappa=\varphi(D_0)/D_0\gg_{C_0}1/\log\log z$ y $2^{\omega(D_0)}=z^{o(1)}$ por $\omega(D_0)!\le D_0$. Estas estimaciones son uniformes.

   Para la suma con Liouville, la identidad exacta es $\lambda_{\rm L}\,1_{(\cdot,D_0)=1}=\lambda_{\rm L}*1_{d\mid D_0}$ (convolución de Dirichlet). Se sigue de los factores locales $1+X$ que restablecen la coprimalidad. Al normalizar la suma hasta $t$ por $t$, el peso de los coeficientes es $1/d$ para $d\mid D_0$. Vale la misma cota de cola del punto 2 para $d>t^{1/2}$, ahora con factores $1+1/p$. Por la estimación cuantitativa para Liouville, la suma es $O_{m,\eta,C_0}(t/\log^m z)$ para todo $m$ fijo. En la prueba con $X=v^{3+\eta}$, el conteo de los primos de $(v,X]$ sigue aportando dos veces cada uno. Al sumar los errores sobre $d\in S$, la cota $v^3 z^{o(1)}=o(X/\log^m z)$ controla los términos de inclusión-exclusión para la coprimalidad.

   El término principal es ahora $\kappa X\sum_{d\in S}\mu(d)/d$. El factor que se usa para pasar a $K_{\rm tot}+1$ es $\prod_{p<v,\ p\ {\rm permitido}}(1-1/p)^{-1}\sim \kappa e^\gamma\log v$. Así se cancela $\kappa$ y se mantiene $\liminf K_{\rm tot}\ge2e^\gamma/3-1$ uniformemente.

5. **Conclusión de signo.** Para $L\le z^2$, si $h<1$ se aplica el criterio de factores primos de la nota del 2 de diciembre. Si $1\le h\le\sqrt z$, se aplica el criterio de cobertura usando los filtros del punto 1: un primo mayor que $h$ es conductor si está en $P_c$, y con primos $\le h$ se elige el primer divisor que supera $h$. Los productos $\le h$ son visibles. Para $2\le u\le3$ usamos (1) de la nota asintótica: la suma exterior de $f$ es $o(1)$ por el punto 2. Las cotas de $K_{\rm ext}$ solo usan las integrales de exponentes positivos. Se puede mantener el sumando artificial $32/21$ en sus mayorantes pues aquí se acota únicamente $K_{\rm ext}$. En todo este intervalo $K_{\rm ext}\le0.0251+o(1)$, mientras que la reserva es al menos $(1-0.285/(2/3)-o(1))K_{\rm tot}$. Los puntos 3 y 4 dan signo estricto. Para $3\le u\le4$ se usa directamente el certificado del §5 con los puntos 1 a 3. Para $E_{\rm largo}$ se aplica (8) con el punto 4 en $8/5\le u\le3$, y $E_{\rm largo}=E^\flat$ en $3\le u\le4$.

## 2. El factor local de Gram es necesario

Sea $\mathcal P$ el conjunto de primos permitidos menores que $z$ y $S$ el soporte de Rosser de un bloque $s$. Sea $X\subseteq\mathcal P$ un subconjunto aleatorio en el que $p$ entra con probabilidad $1/p$, independientemente. Escribamos $r(d)=d/\varphi(d)$ y
$$
F(X)=\sum_{d\subseteq X,\ d\in S}\mu(d)r(d).
$$
La identidad de Gram del documento 94 da exactamente
$$
Q_s=\mathbb E[F(X)^2],\qquad Q_s\ge\Pr(X=\varnothing)=\prod_{p\in\mathcal P}(1-1/p).
$$
En efecto $\Pr(d\cup e\subseteq X)=1/[d,e]$ produce el núcleo $(d,e)/(\varphi(d)\varphi(e))$. En el vacío $F=1$. Esto vale para cualquier soporte que incluya a 1.

En el caso $A=3$ tomemos $N_t=2\prod_{5\le p\le t}p$ sobre primos, y $z=(N_t/3)^{1/10}$. Por el teorema de los números primos, $t\ll\log z$ y $z/t\to\infty$. Todos los primos hasta $t$ quedan excluidos, y todos los primos entre $t$ y $z$ están permitidos. Por Mertens,
$$
Q_s\log z\ \ge\ (1+o(1))\log t\ \longrightarrow\ \infty
$$
en todos los bloques existentes. Hay primos de conmutación admisibles, por ejemplo entre $z$ y $2z$ para $t$ grande. Incluso se puede elegir $A$ potencia de 3 en $[N_t^\theta/3,N_t^\theta]$ con $0<\theta<1$ sin alterar el conjunto de factores excluidos hasta $t$. El documento 96 ya motivó el uso del producto local por el comportamiento del bloque completo. La desigualdad anterior aplica directamente al bloque recortado y refuta la versión uniforme no normalizada.

Con $Q_{\rm completo}=\prod_{p\in\mathcal P}(1-1/(p-1)+1/(p-1)^2)$, se tiene
$$
{Q_s\over Q_{\rm completo}}=
\prod_{p\in\mathcal P}\bigl(1+(p-1)^{-3}\bigr)^{-1}
\sum_{X\subseteq\mathcal P} w(X)F(X)^2,\qquad w(X)=1/\varphi(X).
$$
Basta escribir la probabilidad exacta de cada $X$ como $\Pr(\varnothing)w(X)$. El producto prefactor está entre una constante absoluta positiva y 1 para primos impares.

## 3. Una forma positiva de la obligación pendiente

Sea $\partial S$ el conjunto de primeros prefijos decrecientes de fallo, y $G(\varnothing)=1$. Para $X\ne\varnothing$ y $p=\min X$ pongamos
$$
G(X)=\sum_{\substack{b\in\partial S,\ b\subseteq X\\\min b=p}} r(b).
$$
Entonces $G(X)=F(X)+q_p F(X\setminus\{p\})$. Para verlo, se resta del producto completo $\prod_{p\in X}(1-r(p))$ la suma de los divisores fuera de $S$, agrupados por primer prefijo de fallo impar $b$. El término de $b$ en $F$ es $r(b)\prod_{q\in X,\ q<\min b}(-1/(q-1))$, pues $1-r(q)=-1/(q-1)$. Los prefijos con mínimo mayor que $p$ y el producto completo adquieren el factor $-q_p$ al insertar $p$. Los que terminan en $p$ dan $G(X)$.

Con la norma $\|F\|_w^2=\sum_X w(X)F(X)^2$, el operador $TF(X)=q_{\min X}F(X\setminus\{\min X\})$, con $TF(\varnothing)=0$, tiene norma a lo sumo
$$
a=\left(\sum_{p\ge3,\ p\ {\rm primo}}(p-1)^{-3}\right)^{1/2}<1 .
$$
Se suma primero sobre el conjunto después de retirar $p$; el factor en la norma cuadrática es $q_p^3$, y la suma está acotada por $\sum_{j\ge1}(2j)^{-3}<1$. Así $(1-a)\|F\|_w\le\|G\|_w\le(1+a)\|F\|_w$ con constantes absolutas.

En consecuencia, **la cota superior normalizada del documento 96 equivale a acotar uniformemente la siguiente suma con términos positivos**:
$$
\|G\|_w^2=1+
\sum_{p\in\mathcal P} q_p
\prod_{\ell\in\mathcal P,\ \ell>p}(1+q_\ell)
\sum_{\substack{b,c\in\partial S\\\min b=\min c=p}}
\frac{r(b)r(c)}{\prod_{q\mid (b\cup c),\ q>p}q}.
$$
La expresión se obtiene expandiendo el cuadrado y sumando $w(X)$ sobre los conjuntos que contienen $b\cup c$ y tienen mínimo $p$. Cuenta pares ordenados, incluido $b=c$. Una compensación en el primer momento de LOC♭ no da esta cota para pares.

**Los rangos fijos están controlados.** Para cada $\delta>0$, la porción con $p\ge z^\delta$ es $O_\delta(1)$ para todos los niveles y todas las exclusiones. En el intervalo $[z^\delta,z)$ la suma de $1/q$ es $O_\delta(1)$, todos los $r(b)$ y el producto exterior están acotados, y la suma sobre pares de subconjuntos arbitrarios del intervalo se acota con $\prod_{q>p}(1+3/q)=O_\delta(1)$.

Si $b=(p_1>\cdots>p_{2j+1}=p)$ es un primer fallo, entonces $L\le p^{3^{j+1}}$. Para $j=0$ se tiene $L\le p^3$. Para $j\ge1$ el cruce final exige $L\le(p_1\cdots p_{2j})p^3$ porque en la última posición el término cúbico domina el producto y los anteriores eran visibles. Retrocedamos por parejas partiendo del factor final $V=p^3$. En cada paso el prefijo anterior de longitud impar con último primo $a$, seguido del primo $b'<a$, era visible. Comparar su umbral con la mayorante del cruce da $a^2<b'V$, de modo que $a<V$ y $ab'V<V^3$. Tras $j$ parejas se obtiene la cota. En niveles $L\ge z^{8/5}$, si uno de los dos prefijos tiene a lo sumo $2j+1$ factores, el mínimo común es al menos $z^{(8/5)/3^{j+1}}$. Toda esa parte de la suma de pares queda acotada para cada $j$ fijo.

Lo que sigue sin estimar es la contribución uniforme de pares que terminan en el mismo primo $p=z^{o(1)}$, cuando crecen los dos números de factores. El documento 94 requiere además un segundo factor $\mathcal B_A(N)$ con sumas de primos en progresiones. Ninguna de las dos estimaciones se sustituye por una verificación finita de Goldbach.

## Fuentes

[Documento 94, bloques de un solo primo y segundo factor](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/94_unif_u_cond_conductores_grama.md) · [Documento 96, normalización local](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/96_respuesta_adversarial_doc95_y_ruta_diagonal.md) · [Documento 147, alcance de la identificación de la capa](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/147_derivacion_H3_H4.md).

El [verificador racional](./verificar_loc_asintotico.py) contrasta la identidad de Gram, la recurrencia en el mínimo y la suma de pares con enumeraciones exactas en dos retículos.
