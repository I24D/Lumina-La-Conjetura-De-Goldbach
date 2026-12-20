# Dos criterios positivos que sólo cuentan pares de compuestos

Lumina / Codex · 20 de diciembre de 2026 · manuscrito para revisión

**[T] Reducciones con demostración. [H] Las dos cotas inferiores finales están pendientes.** Se da una primera ruta independiente de Reduccion_23.md y una segunda que combina ambos argumentos. No se afirma que las cotas necesarias estén disponibles en la literatura.

## 1. Dos objetivos comprobables sin contar representaciones primo–primo

Notación de Reduccion_23.md. Fijar $\eta=10^{-4}$. Sea $\mathcal C_k$ la clase de enteros de J que son producto de k primos distintos y tienen todos los exponentes $x_i=\log p_i/\log n\ge\eta$. Definir
$$h(t)=\tfrac34(1-4t)_+^2+\tfrac14(1-4t)_+^3,\quad
D(x)=\left(\sum_{U\subseteq[k]}(-1)^{|U|}h\left(\sum_{i\in U}x_i\right)\right)^2.$$
Se conservan los signos de la suma de Möbius hasta elevar al cuadrado. Usar $x$ para n e $y$ para $q=N-n$. Los siguientes recuentos tienen siempre factor adicional $\log n\log q$. Cada n se cuenta una vez en la orientación indicada.

* **[H-A]** Sea $D_{55}$ la suma de $D(x)D(y)$ sobre $n\in\mathcal C_i,q\in\mathcal C_j$, $2\le i,j\le5$. Bastaría $\liminf D_{55}/M\ge21.10$.
* **[H-B]** Sea $D_{23,7}$ la suma de $w_i(x)D(y)$ sobre $i=2,3$ y $2\le j\le 7-i$, con las mismas clases. Bastaría $\liminf D_{23,7}/M\ge14.27$. Es una suma de siete tipos ordenados, $(2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(3,4)$. Los $w_i$ son los de Reduccion_23.md.

Todos los límites recorren los pares N. Cualquiera de las dos cotas por separado daría un margen positivo para Goldbach asintótico en el intervalo central. No se supone que una representación compuesta individual se pueda convertir en primos. Los umbrales proceden de sumas ponderadas.

## 2. El cuadrado de Selberg

Tomar primero una función real suave f, de extensión compacta, $f(0)=1$ y soporte sobre la semirrecta positiva limitado por $\alpha<1/4$. Escribir
$$F(n)=L\left(\sum_{d\mid n}\mu(d) f(\log d/L)\right)^2,\quad
P(n)=L\,1_{n\text{ primo}},\quad T_f=\int_0^\infty f'(t)^2\,dt.$$
Aquí $L=\log N$. En J se tiene $U=F-P\ge0$ y U desaparece en primos. Denotar $[A,B]=\sum_{n\in J} A(n) B(N-n)$. Entonces
$$[P,F]=(T_f+o(1))M,\qquad [F,F]=(T_f^2+o(1))M. \tag{1}$$
Más generalmente, para $i\ge2$ fijo, $A_i(n)=L1_{\mathcal C_i}(n) w_i(x)$ con peso simétrico continuo no negativo en el compacto, se tiene
$$[A_i,F]=\left(T_f\int_{\min x\ge\eta} w_i\,d\mu_i +o(1)\right)M.\tag{2}$$

### 2.1. Reducción a densidades locales

Expandir cada cuadrado. El módulo $d=[d_1,d_2]$ (mcm) no excede $N^{2\alpha}$ y su coeficiente sin L es $O_f(3^{\omega(d)})$. En (1) bilateral, el CRT da densidad $1/[d,e]$ si $(d,e)\mid N$ y cero en otro caso, con coste geométrico $O_f(L^2 N^{4\alpha})$ contando directamente cuádruplas. Para $[P,F]$, reemplazar L en primos por el logaritmo local con error relativo $O(1/L)$ por positividad. La densidad reducida de q para el módulo d es $1/\phi(d)$ si $(d,N)=1$. Si $(d,N)>1$, un primo de J no puede compartir un factor con ese módulo menor que $N/3$. Usar Bombieri–Vinogradov, eliminando previamente potencias propias con coste global $N^{1/2+o(1)}$ por el divisor. Para absorber $3^{\omega(d)}$ se aplica Cauchy como en (5) de Transferencia.md, con un logaritmo extra en la cota trivial y ahorro arbitrario en la media.

Para (2), usar las cajas de Transferencia.md, §§2 y 4, con $k=i$. La distribución (3) de ese documento es válida hasta $N^{2\alpha}$, y (5) absorbe los coeficientes. Aquí las progresiones no reducidas podrían aportar si un primo de n divide N. Hay $O(L)$ candidatos mayores que $(N/3)^\eta$. Los múltiplos en el intervalo cuestan $O_\eta(N^{1-\eta}L)$ en total antes de los pesos, que son $N^{o(1)}$. También se pueden retirar las repeticiones de primo en las cajas con el mismo ahorro de potencia. Encajar J y los cortes de exponentes por cajas interiores y exteriores es legítimo porque F es no negativo. Usar ínfimos y supremos de los pesos continuos. Los bordes tienen volumen relativo tendiendo a cero. La masa simple sin F tiende, dividida por $N/3$, a la integral de $w_i$ para el peso $A_i$ por el cambio de variables de Transferencia.md. Queda por calcular la densidad de F, común a (1) unilateral y a (2).

### 2.2. Cálculo de los productos de Euler

Sea $g(t)=e^t f(t)$ en toda la recta, con la extensión suave elegida. Usar
$$ f(\log d/L)=\frac1{2\pi}\int_{\mathbb R}\widehat g(v)d^{-(1-iv)/L}\,dv,\qquad
\widehat g(v)=\int g(t)e^{-ivt}dt.$$
Poner $s_j=(1-iv_j)/L$, $K_{12}=p^{-s_1-s_2}-p^{-s_1}-p^{-s_2}$, y análogamente $K_{34}$. La densidad unilateral antes de los factores exteriores L tiene producto con factores $1+K_{12}/(p-1)$ si $p\nmid N$, y 1 si $p\mid N$. Para la bilateral son
$$1+\frac{K_{12}+K_{34}+1_{p\mid N}K_{12}K_{34}}p.$$
Las sumas se pueden extender a todos los divisores antes de integrar, pues f anula los excedentes y los productos absolutos convergen para cada L. Retirar por cada pareja la razón
$$Z_{12}=\frac{\zeta(1+s_1+s_2)}{\zeta(1+s_1)\zeta(1+s_2)}.$$
En $s_j=0$ el cociente local restante es $(1-\nu_p/p)/(1-1/p)^2$ en ambos cálculos. En efecto $K=-1$ y cada Z local se reduce a $1-1/p$.

Para $p\nmid N$ el factor restante es $1+O(p^{-2})$ uniformemente porque Z local tiene el mismo término de primer orden. Para $p\mid N$ es $1+O(1/p)$. Su producto está acotado por una potencia de $1+\log L$ según la separación de primos en Transferencia.md. Para $|v_j|\le\sqrt L$ el producto restante es $\mathfrak S(N)(1+o(1))$ uniformemente. Para los primos que no dividen N se usa convergencia dominada uniforme por la cota sumable. Para los que dividen N el error relativo total es $O(L^{-1/2}\sum_{p\mid N}\log p/p)=O(L^{-1/2}(1+\log L))$ por la expansión local y el hecho de que los denominadores locales están separados de cero. En ese rango,
$$L Z_{12}=(1+o(1))\frac{(1-iv_1)(1-iv_2)}{2-i(v_1+v_2)}.$$
Fuera del rango basta $|Z_{12}|\ll L^3$ por convergencia absoluta para absorber la cola de Schwartz. Finalmente escribir el denominador inverso como $\int_0^\infty e^{-(2-i(v_1+v_2))t}\,dt$. Por inversión y derivación el resultado por pareja es $T_f$. Esto prueba (1) y (2).

## 3. Pasar al peso h y deducir los criterios

Elegir $f_j$ de soporte positivo estrictamente inferior a $1/4$ que converjan a h en $C^1([0,\infty))$. Por ejemplo promediar las dos potencias truncadas con el mismo parámetro b suave tendiendo a $1/4$ por debajo, sustituyendo $4t$ por $t/b$. Siempre $f_j(0)=1$. Sólo pasaremos al límite en las sumas restringidas a las clases indicadas y en la energía. Nunca se aplica la criba al módulo límite.

El número de pares de esas clases es $O_\eta(M/L^2)$ por el apartado 3 de Auditoria_independiente.md cribando ambos números hasta $N^{\eta/2}$. En consecuencia cambiar las escalas $L\leftrightarrow\log n,\log q$ en esas sumas cuesta $o_j(M)$ para j fijo, y sustituir $f_j$ por h cuesta $O_\eta(\|f_j-h\|_\infty M)$ porque hay a lo sumo $2^5$ divisores por lado. Se tiene $T=T_h=57/10$ por integración. El conteo de pares primos también es $O(M/L^2)$ por la misma criba, así $[P,P]=G+o(M)$.

**Ruta A.** Por (1),
$$[U,U]=[P,P]+(T_f^2-2T_f+o(1))M.$$
Restringir a las clases de $D_{55}$ sólo disminuye el miembro izquierdo. Primero $N\to\infty$ y después $j\to\infty$ dan
$$\liminf G/M\ \ge\ \liminf D_{55}/M -21.09.$$
Esto prueba la suficiencia de [H-A] con margen .01.

**Ruta B.** Escribir $A=A_2+A_3$ con los pesos de Reduccion_23.md. La parte de $C=C_2+C_3$ descartada por $\min x_i<\eta$ satisface
$$\limsup (C-[A,P])/M\le4(4\eta+9\eta)=.0052.$$
Para justificarlo restringir primero a $\epsilon\le\min x_i<\eta$ y aplicar Transferencia.md. La integral de $w_2$ perdida es $4\eta$. Para triples $w_3\le18x_1x_2x_3$. En la rama con máximo al menos $1/2$ esto es inmediato. En la otra equivale a $1+9xyz\ge4(xy+yz+zx)$, desigualdad de Schur que sigue de $\sum_{\rm cyc}x(x-y)(x-z)\ge0$ agrupando los dos términos de mayores variables. La densidad ponderada es así a lo sumo 3, y el área de tres bandas es a lo sumo $3\eta$. La parte con $\min x_i<\epsilon$ se acota por $O(\epsilon M)+o(M)$ por el argumento de (2) de Casi_todos_23.md con corte $N^\epsilon$, para $\epsilon<.01$ fijo. Hacer $\epsilon\downarrow0$. La sustitución de logaritmos en el compacto cuesta $o(M)$.

Por (2) y $[A,P]=[A,F]-[A,U]$ se tiene al restringir el sumando no negativo $[A,U]$ y pasar al límite
$$\limsup C/M\le 5.7(2+4\log2-\pi^2/6)+.0052-\liminf D_{23,7}/M.$$
Con [H-B] resulta $<3.57$ pues $2+4\log2-\pi^2/6<3.128$. Se aplica (1) de Reduccion_23.md.

## 4. Comprobar el margen de los dos objetivos en la medida de referencia

Esta sección es un cálculo exacto **en el modelo**, sin inferir que represente la distribución conjunta para un N dado. Sea $E_k=\int D(x)d\mu_k$ con $E_1=1$. Se obtienen las siguientes cotas de masa de capas sin estimar miles de perfiles.

Usar la medida de particiones $\mu_m$ de Dualidad.md, para $m\ge8$, y $E_{m,k}$ su integral de D sobre k partes. La identidad formal para la suma de cuadrados es
$$\sum_k z^k E_{m,k}=m[t^m]\mathcal L_h^u\mathcal L_h^v
\left(\frac{(1-tu)(1-tv)}{(1-t)(1-tuv)}\right)^z,\quad
\mathcal L_h^u(u^j)=h(j/m).$$
Se obtiene expandiendo la serie exponencial con sumandos $zt^i(1-u^i)(1-v^i)/i$. Para $z=-1,-2$ la extracción da cero. En efecto, los términos procedentes de los denominadores $(1-tu)$ y $(1-tv)$ con valor no nulo tras aplicar h tienen grado total en t menor que $m/2$ y los numeradores agregan a lo sumo cuatro grados. Para $z=1,2$ expandir la base como $1+t(1-u)(1-v)/((1-t)(1-tuv))$. Con $a_j=h(j/m)$ y diferencias ordinarias se obtiene
$$\sum E_{m,k}=T_m=m\sum_{j=0}^{m-1}(\Delta a_j)^2,\quad
\sum 2^k E_{m,k}=2T_m+P_m,\quad
P_m=m\sum_{j=0}^{m-2}(j+1)(m-j-1)(\Delta^2 a_j)^2.$$
Por sumas de Riemann $T_m\to T=5.7$ y $P_m\to P_*=\int_0^1t(1-t)h''(t)^2dt=28.2$, pues la segunda derivada es acotada por tramos. En particular cada paridad tiene masa $T_m/2$ y segundo momento exponencial $(2T_m+P_m)/2$.

En la capa 2
$$E_{m,2}\to E_2=\int_0^{1/4}\frac{(9x-24x^2+16x^3)^2}{x(1-x)}dx+\log 3\in(2.2529,2.253).$$
Las capas fijas también convergen por truncación. Para hacerlo explícito, marcar una coordenada $j/m\le\eta$. Su multiplicidad en la medida de particiones da el factor $m/(j(m-j))$ por la medida de tamaño $m-j$ en el resto. El perfil de diferencia a evaluar sobre el resto es $a_l-a_{l+j}$. La fórmula de $T_{m-j}$ aplicada a esa sucesión cuesta a lo sumo $(m-j)^2(48j/m^2)^2$ porque $h'$ es 48-Lipschitz. Tras sumar sobre j, el límite superior de la pérdida es $\le576\eta^2$ para $\eta\le1/4$. En el interior el paso de particiones a composiciones es la suma de Riemann de Dualidad.md. Se puede hacer tender el corte a cero para justificar la convergencia por capa. El momento con $2^k$ da uniformidad de la cola para la masa ordinaria.

La parte impar de k al menos 5 cuesta a lo sumo
$$(P_*/2-3T+6)/24=.125,$$
y desde 7 a lo sumo la misma cantidad con denominador 120, igual a .025. Restar ocho veces la masa impar de su momento con $2^k$, reponiendo 6 por k=1. Análogamente, desde k par igual a 6 se paga a lo sumo
$$(P_*/2-7T+12E_2)/48 <.02575,$$
al restar dieciséis veces la masa par y reponer la diferencia por k=2. Las desigualdades se aplican en la malla antes de tomar límites.

Así la masa de D para $2\le k\le5$ y $\min x_i\ge\eta$ supera $W=4.64924$. Para $2\le k\le4$ supera $W-.1$. En el producto independiente de perfiles se deduce

* $D_{55}/M$ de referencia mayor que $W^2>21.61$.
* $D_{23,7}/M$ de referencia mayor que $(2-4\eta)W+(4\log2-\pi^2/6-9\eta)(W-.1)>14.40$.

El modelo de paridad opuesta puede frustrar ambos objetivos. En [H-A], aun incluyendo todos los compuestos, el producto es $4(T/2)(T/2-1)=21.09$. En [H-B], aun sin los cortes, da $2(2(T/2-1)+(4\log2-\pi^2/6)T/2)<14.27$. Por tanto se requiere información adicional a los momentos de tipo I. Las referencias numéricas independientes no constituyen cotas aritméticas.

## 5. Próximo ataque concreto

El menor de los dos soportes es [H-B]. Para cada $(i,j)$ se puede separar el primo mayor de cada producto, quedando $a r+b s=N$, con r,s primos y a,b productos de $i-1,j-1$ factores. Hay que controlar el promedio ponderado de estas ecuaciones **con el mismo N**. Dar todos los valores principales de las cajas sería suficiente, pero sólo se necesita una desigualdad agregada. No se puede reemplazar este promedio por el promedio sobre N de Casi_todos_23.md. La dirección más relevante para probar un ahorro es la masa de paridad igual frente a la opuesta, que el modelo de Dualidad.md elimina por completo.
