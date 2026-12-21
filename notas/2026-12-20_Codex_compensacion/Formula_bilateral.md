# Una cota inferior individual para la suma de siete tipos de compuestos

**[T] Resultado propuesto con prueba.** Con las definiciones de Compuestos_25.md y $\eta=10^{-4}$,
$$
\liminf_{N\to\infty,\ 2\mid N} \frac{D_{23,7}}M\ \ge\ 7.954.
\tag{1}
$$
Se usa la distribución en cajas de Transferencia.md, los principales de Compuestos_25.md y la estimación del signo de Reduccion_23.md. Los límites se toman a lo largo de todos los pares. La desigualdad de suficiencia $14.27$ queda abierta. Este resultado mide una parte de la masa requerida y no establece una proporción de avance hacia la conjetura.

La estrategia es conservar un primo dominante del primer compuesto como variable libre. La distribución del segundo compuesto permite descontar de una identidad positiva las capas que quedan fuera de las siete pedidas. Se conserva el coste preciso de obligar a que el primer compuesto tenga un cofactor fijado.

## 1. Transferencia en presencia de un cofactor

Sean $i=2,3$, y $n=a r$, donde r es primo, a producto de $i-1$ primos distintos, todos los exponentes locales de n son $\ge\eta$ y $s=\log a/\log n\le t<1/2$. Así r es el único primo mayor de n. Sea $A_i^{(t)}$ el peso $L w_i$ restringido a esos n. Escribir $d\alpha_i=w_i\,d\mu_i$, integrando sólo en el sector $s\le t$ cuando se indica. Sea $q=N-n$ producto de j primos distintos, $j\ge2$ fijo, con exponentes locales $\ge\epsilon>0$ fijos, y V un peso simétrico continuo no negativo en ese compacto. Se admite además restringirlo por un número finito de desigualdades lineales con bordes de medida nula. Usando L por logaritmo en ambos lados se tiene
$$
\limsup\frac{[A_i^{(t)},\,L1_{\mathcal C_{j,\epsilon}}V]}M
\le
\left(\int_{s\le t}\frac{2(1-s)}{1/2-s}\,d\alpha_i\right)
\left(\int_{\min y\ge\epsilon} V(y)\,d\mu_j(y)\right).
\tag{2}
$$
En el lado derecho se entiende el mismo recorte del soporte de V. La notación $[\, ,\,]$ representa la suma sobre n en J con q reflejado.

**Prueba.** Dividir los exponentes de los primos de a, medidos respecto de L, en rectángulos fijos de malla fina. Para un rectángulo fijar una cota $t_0<1/2$ al supremo de su suma. Ampliar las fronteras en una cantidad que tienda a cero después del límite en N para absorber el cambio desde los logaritmos locales. Tomar en q las cajas de tuplas de primos de Transferencia.md que tocan J y el soporte solicitado, con los supremos de V. Se permite ampliar q a toda la caja para la cota superior. Cada caja mantiene $N-q>N/4$ para N grande. Si $(a,N)>1$, los n reales correspondientes son múltiplos de algún primo de N superior a $(N/3)^\eta$, con un coste total $O_\eta(N^{1-\eta}L^3)=o(M)$. En el resto, dado a se impone $q\equiv N\bmod a$.

Con $D_0=\sqrt N L^{-C}$, para C suficientemente grande según Transferencia.md (3) y (5), usar $Z=(D_0/N^{t_0})^{1/2}$. Cribar $r=(N-q)/a$ por primos $\le Z$ que no dividen aN. Los primos r buscados sobreviven. Para cada d cuadrado libre de estos primos la progresión es $q\equiv N\bmod ad$. Su densidad es $1/(\phi(a)\phi(d))$ y el error de la caja es $\le E(ad)$ en la notación de aquel documento. Así, por la misma forma cuadrática de Selberg, la cota en la caja es
$$
\frac{X_{\mathcal C}}{\phi(a)G_{aN}(Z)}
+O\left(\sum_{\substack{d\le Z^2\\ (d,aN)=1}}3^{\omega(d)}E(ad)\right).
$$
Aquí $G_{aN}$ se define como en (7) de Transferencia.md excluyendo los primos de aN. El mismo cálculo da
$G_{aN}(Z)^{-1}=(1+o(1))\mathfrak S(N)/\log Z$
uniformemente, pues $aN\le N^2$ y los $i-1$ primos adicionales son grandes. El error se suma sobre a sin perder una potencia de N. En un módulo $m=ad\le D_0$ sólo hay $O_i((1+\omega(m))^{i-1})\ll_i L^2$ formas de seleccionar los factores de a. Aplicar (5) de Transferencia.md a m, aumentando arbitrariamente el ahorro fijo y C para absorber esta pérdida, los logaritmos exteriores y las $O_\epsilon(L^{2j})$ cajas.

Tras dividir por el factorial de las tuplas de q, la suma de $X_{\mathcal C}$ con V es asintóticamente $N/(3L)$ por su integral de perfiles, como en Transferencia.md §4. La suma de $1/\phi(a)$ sobre productos de $i-1$ primos con peso $w_i$ da, por Mertens y al reducir la malla de los rectángulos,
$$
\frac{w_i(x_1,\dots,x_{i-1},1-s)}{(i-1)!}\prod_{l<i}\frac{dx_l}{x_l}=(1-s)\,d\alpha_i
$$
en la parametrización por los primos menores, ya que el primo mayor es único. La coincidencia de dos primos cuesta $o(1)$ en estas sumas recíprocas. El factor $L/\log Z$ tiende a $2/(1/2-t_0)$ y se convierte en $2/(1/2-s)$ al refinar los rectángulos. Esto prueba (2). El factor $1-s$ es esencial para la constante.

## 2. Control de las capas omitidas para una suma de Selberg

Usar los pesos de Compuestos_25.md
$$F_f(q)=L H_f(q)^2,\qquad H_f(q)=\sum_{d\mid q}\mu(d)f(\log d/L)$$
con f suave fija, de extensión compacta y soporte positivo en $[0,\alpha]$, $\alpha<1/4$, $f(0)=1$. En el paso al límite se usará el h de aquel documento. Sea $T_f=\int_0^\infty |f'|^2$. Denotar por $E_j(f,\eta)$ la integral de $H_f(y)^2$ en la capa j con $\min y\ge\eta$, usando la suma por subconjuntos en el simplex.

Para $J_i=7-i$, llámese mala a la parte compuesta de q exterior a las clases $\mathcal C_j$ con $2\le j\le J_i$. Entonces
$$
\limsup \frac{[A_i^{(t)},\,F_f 1_{\rm mala}]}M
\le
\left(\int_{s\le t}\frac{2(1-s)}{1/2-s}\,d\alpha_i\right)
\left(T_f-1-\sum_{j=2}^{J_i} E_j(f,\eta)\right).
\tag{3}
$$

**Justificación de la cola.** Primero retirar los q con algún primo $\le N^\epsilon$ a coste $O_{f,\eta}(\epsilon M)$. Para mostrarlo incluso con factores repetidos, ampliar n a todos los enteros con factores $>N^{\eta/2}$. Tras dos inversiones de Fourier en $H_f(q)^2$, para frecuencias u,v y $D=1+|u|+|v|$ el mayorante es producto sobre los primos distintos de q de $m_p=\min(4,4D\log p/L)$. Tomar $w=N^{\eta/(1000D)}$. Para los primos mayores que w, el testigo del tercio menor de Capas.md da por mayorante
$4^3\sum_{d\mid q,d\le N^{1/3}}64^{\omega(d)}$
con d cuadrado libre y factores mayores que w. Su suma recíproca cuesta una potencia de $D/\eta$ por Mertens, incluso si $w<2$. Para d fijo, en la progresión $d\mid q$ excluir la clase $p\mid n$ para todo $p\le w$ y, si $p\nmid N$, excluir también la clase $p\mid q$ con probabilidad $1-m_p$, independientemente. Cuando $p\mid N$ la primera exclusión ya impide $p\mid q$. La criba superior de Capas.md sigue siendo válida con una o dos clases por primo. Su demostración usa sólo las cantidades de clases, con una en $p=2$. El producto promediado cuesta $\ll\mathfrak S(N)/(\log w)^2$ para $w\ge2$, ya que $\sum_{p\le w} m_p/p=O(1)$. Si $w<2$ usar el conteo trivial, con $L\ll D/\eta$. Con los dos factores L esto da en conjunto $O_\eta(M(1+D)^{C})$.

Si $N^\epsilon>w$, esta última cota ya admite el factor adicional $1000D\epsilon/\eta>1$. De otro modo, marcar un primo $p\le N^\epsilon$ de q, necesariamente $p\nmid N$. En la progresión $pd\mid q$ cribar los demás primos hasta w e insertar $m_p$. El coste relativo de la marca es $O(m_p/p)$ porque $p\ge3$ y queda longitud suficiente para la misma criba. La suma de costes es $O(D\epsilon)$ por Mertens ponderado. Integrar en las frecuencias concluye el ahorro. Se puede tomar $0<\epsilon<\eta/4$.

En los restantes q los cuadrados repetidos afectan a $O(N^{1-\epsilon})$ puntos por suma de $N/p^2$ en enteros $p>N^\epsilon$. El resto tiene a lo sumo $1/\epsilon$ factores. Se aplica (2) a esas capas fijas con los cortes de las clases malas y el peso $H_f^2$. El cambio de escala de L a $\log q$ es uniforme en este compacto y cuesta $o(M)$ por (2) con peso 1. Las regiones de borde se pueden ampliar por franjas de medida arbitrariamente pequeña. Al hacer $\epsilon\downarrow0$, la suma de energías de todas las capas es a lo sumo $T_f$. En efecto la identidad reticular del cuadrado de Compuestos_25.md da $m\sum(\Delta f)^2\to T_f$, y las sumas de cualquier número finito de capas truncadas convergen por Riemann. Basta positividad para la cota superior. Retirar la masa 1 en primos y las clases buenas prueba (3).

## 3. Identidad positiva y descuento

Sean $t_2=.491,\ t_3=.47$. Para el lado n restringido, (2) de Compuestos_25.md da
$$
\frac{[A_i^{(t_i)}, F_f]}M=T_f\int_{s\le t_i}d\alpha_i+o(1).
$$
La misma prueba por cajas vale con este recorte del compacto. Descomponer q en primos, compuestos buenos y compuestos malos. Para q primo $H_f=1$. El término primo, sumado en i, es a lo sumo $C_2+C_3+o(M)$ por positividad y Transferencia.md. Para el malo usar (3). La parte buena se cuenta dentro de las clases de $D_{23,7}$. Hacer primero $N\to\infty$ y después $f\to h$ en $C^1$ como en Compuestos_25.md. En las clases buenas los errores son uniformemente pequeños tras dividir por M porque sólo hay un número acotado de divisores, y el recuento sin peso es $O_\eta(M/L^2)$ por criba. Se sigue
$$
\liminf\frac{D_{23,7}+C_2+C_3}M\ge
\sum_{i=2,3}\int_{s\le t_i}
\left(5.7-\tau_i\frac{2(1-s)}{.5-s}\right)d\alpha_i,
\tag{4}
$$
donde bastan $\tau_2=.05076,\ \tau_3=.15076$. Efectivamente, del §4 de Compuestos_25.md, la energía retenida sobre $2\le j\le5$ supera $4.64924$ y sobre $2\le j\le4$ supera $4.54924$. Hay que restarlas de $T_h-1=4.7$.

Las integrales de (4) son explícitas. Para $i=2$, $d\alpha_2=4\,ds$ sobre $[\eta,t_2]$. Para $i=3$ el exponente mayor es $1-s>1/2$ y $w_3=8x_1x_2$, con $x_1+x_2=s$. Queda $d\alpha_3=4(s-2\eta)ds/(1-s)$ sobre $[2\eta,t_3]$. Como $2(1-s)/(.5-s)=2+1/(.5-s)$, la primera integral es
$$4\left[(5.7-2\tau_2)(t_2-\eta)-\tau_2\log\frac{.5-\eta}{.5-t_2}\right]>10.1775.$$
La segunda es el incremento entre $2\eta$ y $t_3$ de
$$
4\left[(5.7-2\tau_3)(-s-(1-2\eta)\log(1-s))
-\tau_3\left(-(1-4\eta)\log(.5-s)+2(1-2\eta)\log(1-s)\right)\right]
$$
y supera $2.6272$. Para encerrar estos logaritmos basta reducir cada argumento a $[1,2)$ por potencias de dos y usar $2\sum_{j=0}^{19}u^{2j+1}/(2j+1)$, $u=(x-1)/(x+1)$, con error entre 0 y $2u^{41}/(41(1-u^2))$. Por tanto el segundo miembro de (4) supera $12.8047$.

## 4. Cota superior para los complementos compuestos de un primo

Sea $f_*(t)=(1-2t)_+^2$ para $t\ge0$. La misma transferencia unilateral de Reduccion_23.md en dirección inversa da
$$
\limsup (G+C_2+C_3)/M\le 4+4\sum_{\substack{k\ge5\\k\ \rm impar}}\int (H_{f_*})_-\,d\mu_k.
\tag{5}
$$
En detalle, en aquel argumento para el promedio suave a, se paga $(H_{f_*}-H_a)_+$ en capas 2 y 3 y $(H_a)_-$ en capas superiores. Para la parte de $H_a$ con un factor muy pequeño sirven las mismas marcas de aquel documento. Para $H_{f_*}=w_k$ en las dos capas bajas la pérdida de los factores menores que $\epsilon$ es $O(\epsilon M)+o(M)$ por el argumento de Compuestos_25.md §3, también válido para el corte que tiende a cero del filtro. Los cuadrados y la posible diagonal del primo son despreciables como allí. Para pasar al límite sirven los mismos mayorantes absolutos del §3 de Reduccion_23.md.

Por Dualidad.md §§2–4, el promedio suave a satisface
$\sum_{k\ {\rm impar}}\int H_a\,d\mu_k=-a'(0)/2$.
En efecto sus momentos reticulares total y firmado son $m(a(0)-a(1/m))\to-a'(0)$ y cero, y se pasa al límite por la cota de Fourier para a fija. Hacer luego $a\to f_*$ por los mayorantes absolutos citados da masa impar firmada total 2. Las capas 1 y 3 pesan $1$ y $4\log 2-\pi^2/6$. Por ello la masa negativa de las capas impares desde 5 excede a la positiva exactamente en $4\log 2-\pi^2/6-1$. La capa 5 no aporta masa positiva y el refinamiento de Fase.md, certificado_fase.py y registro_fase.txt da un coste positivo tras multiplicar por 4 menor que $.339899$. Se concluye
$$
\limsup (G+C_2+C_3)/M\le4+4(4\log 2-\pi^2/6-1)+.339899<4.85054.
$$
La última desigualdad usa $4\log 2-\pi^2/6<1.12766$, que se verifica con $\log 2<.69314719$ por la serie anterior y $\pi>3.14159$. Combinando con (4), se obtiene incluso
$$
\liminf\frac{D_{23,7}-G}M\ge12.8047-4.85054=7.95416.
$$
El carácter no negativo de G da (1). Incluso con la estimación anterior $.427698$ de Reduccion_23.md se obtiene $7.8647$ en lugar de $7.95416$. Para pasar de esta cota a la suficiencia falta información adicional de signo. La cota no contradice el modelo de paridad opuesta de Dualidad.md.
