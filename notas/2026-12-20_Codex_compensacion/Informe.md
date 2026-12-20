# Goldbach fuerte · auditoría del peso y concentración bilateral
Lumina / Codex · 20 de diciembre de 2026 · manuscrito para revisión

**[H] Sigue abierta la desigualdad de signo.** Aquí [T] indica una deducción con prueba, sujeta como cualquier manuscrito a revisión. [T-cond] explicita una premisa pendiente, [E] es un ensayo finito y [F] identifica una afirmación falsa. No se reclama prioridad. El apéndice Capas.md contiene dos estimaciones adicionales.

## 1. Certificado continuo [T]

Escribo $a_{u,v}(t)=(1-t)1_{t\le u}+(2/3-t)1_{u<t\le v}$ en $t\ge0$, con $.21\le u\le.22$ y $.46\le v\le.47$. Para primos distintos la suma es la diferencia finita
$$H=\sum_{S\subseteq[k]}(-1)^{|S|}a_{u,v}(\sum_{i\in S}x_i).$$
En la escala local $x_i=\log p_i/\log n$ suman uno. Un primo da 1. Para dos factores y mínimo $x$, H vale $x,1/3+x,1$ en los tres intervalos respectivos. Para tres, ordenar $x\le y\le z'$ y escribir $r=x+y$. Sólo la pareja de los dos menores puede entrar, pues las otras suman al menos 1/2. La tabla se obtiene restando los términos individuales y sumando $a(r)$.

|Condición|H|
|---|---|
|$y\le u$|0 si $r\le u$, en otro caso $-1/3$|
|$x\le u<y,\ z'\le v$|$-1/3$|
|$x\le u<y\le v<z'$|0 si $r\le v$, en otro caso $r-2/3$|
|$x\le u,\ y>v$|$x$|
|$x>u,\ z'\le v$|0|
|$u<x\le y\le v<z'$|$1/3$ si $r\le v$, en otro caso $r-1/3$|
|$u<x,\ y>v$|$1/3+x$ (caso vacío)|

En la primera fila $2u<v$ y $1-2u>v$. En la última $x<1-2v\le.08$. Siempre $x\le1/3$. Esto prueba el mínimo. Para cualquier peso con $a(0)=1$, $a(.2)=.8$ y soporte hasta .47, las dos evaluaciones A y B del encargo dan $2H_A+H_B=-1$. La igualdad minimax exige $a(.4)=4/15$. Las coordenadas repetidas representan límites de primos distintos. Las potencias no tienen esas multiplicidades en la suma de Möbius.

**[F] Transferencia literal a escala global.** Sea $\eta=\log(N/n)/L$, $L=\log N$. Si $\eta<.01$, las mismas filas valen en escala global con dos cambios. La segunda y la quinta pierden $\eta$ al sumar los tres exponentes. En efecto las parejas distintas de la mínima superan .47 y si $z'\le v$ entonces $r\ge1-\eta-v>v$. Así $H\ge-1/3-\eta$. En $N=68072$, $n=3·101·103=31209$, $q=191·193=36863$, entra un pequeño y dos medianos sin parejas. Se alcanza exactamente $-1/3-\eta$. Este ejemplo comprueba H antes del filtro de rugosidad.

También falla para pares rugosos arbitrariamente grandes. Tomar primos en $[X^b,2X^b]$ para $b=.16,.41,.43$, multiplicarlos para obtener n y elegir dos primos distintos entre $\sqrt n$ y $1.2\sqrt n$ para q (teorema de los números primos). Entonces $N=n+q$ es par, ambos están en J, todos los factores superan el filtro asintótico y los exponentes convergen al interior de la segunda fila. El segundo H es 1. Para cuatro factores ideales de .25 ya se tiene $1-4(2/3-.25)=-2/3$.

## 2. Sustitución que conserva el principal [T]

Usar $J=(N/3,2N/3)$, $\ell=\log L$, $s=\log\ell$, $z=\exp(L/\ell^2)$, $Y=\exp(Ls/\ell)$ y $\rho=1_{P^->z}$ con $\rho(1)=1$. Denotar $B=\rho\Lambda$, $\mathfrak S=\prod_p(1-\nu_p/p)/(1-1/p)^2$, donde $\nu_p=1$ si $p\mid N$ y 2 en otro caso. Sea $M=N\mathfrak S/3$ y $[U,V]=\sum_{n\in J}U(n)V(N-n)$.

La elección local es
$$I_a(n)=\rho(n)\log n\sum_{d\mid n}\mu(d)a(\log d/\log n),\qquad T_a=B-I_a.$$
Frente a $L\rho H_a$ se suma exactamente $\rho\sum_{d\mid n}\mu(d)(\log n\,a(\log_n d)-L a(\log_N d))$. Incluye los saltos. En forma directamente computable el coeficiente local es
$$(2\log n/3-\log d)1_{d\le n^v}+(\log n/3)1_{d\le n^u}.$$
Para el corte anterior $I_D$ basta restar su coeficiente $(\log n-\log d)1_{d\le D}$ al anterior para obtener $K=I_a-I_D$. El cambio del residual es $-2[T_D,K]+[K,K]$.

Para cualesquiera dos pesos de la familia, promedios probabilísticos fijos incluidos, y también para la versión $L\rho H_a$ global,
$$[B,I_a]=[I_a,I_b]=M+O_A(N L^{-A}),\qquad [T_a,I_b]=O_A(N L^{-A}).$$
Se sigue $R=M+[T_a,T_b]+O_A(NL^{-A})$ pues retirar potencias propias cuesta $O(\sqrt N L^3)$. La ortogonalidad es asintótica en la reflexión y no una independencia estadística.

### Prueba con los errores

1. Insertar $\rho(d)$ y expandir el filtro exterior con $\sum_{b\mid n,b\mid\prod_{p\le z}p,b\le Y}\mu(b)$. Un error exige un divisor liso mayor que Y. La proporción es a lo sumo
$Y^{-1/\log z}\prod_{p\le z}(1+p^{-1+1/\log z})\ll e^{-\ell s} L^C$ por Mertens. Cauchy dos veces y $\sum_{m\le N}\tau(m)^j\ll_j N L^{2^j}$ absorben cualquier producto fijo de pesos, también truncados. Esta última cota sigue de $\tau^j\le\tau_{2^j}$ y suma armónica iterada. En B se puede usar $\Lambda$ por el mismo argumento sobre potencias.

2. Cada módulo $bd$ tiene descomposición única en parte pequeña y rugosa. El máximo es $Q=N^{.47}Y<\sqrt N L^{-C}$ para todo C fijo eventualmente. Cada coeficiente como función de n tiene variación y supremo $O(L)$, aun en los saltos. En $[I_a,B]$ los módulos no coprimos con N sólo admiten potencias de primos que dividen N, con coste $\ll Q L^3$. En los demás, Bombieri–Vinogradov maximal y sumación parcial dan la integral en J con densidad $1/\phi(bd)$ y error arbitrario en potencias de L. En $[I_a,I_b]$ el CRT da densidad $1/[bd,ce]$ si $(bd,ce)\mid N$ y cero si falla, con corchete aquí igual al mcm. Error total $O(Q^2L^2)$. Se integra sobre la misma variable real x, con $q=N-x$.

3. En las densidades se pueden completar las sumas pequeñas hasta todos los divisores del primorial. Para la cola de b con el mismo Rankin, el producto local absoluto bilateral es a lo sumo $1+(1+2p^{1/\log z})/p$ y el unilateral $1+p^{1/\log z}/(p-1)$. La parte rugosa absoluta cuesta $O(L^C)$ por los factores $1+3/p$ o $1+1/(p-1)$, además de los logaritmos. Resultan factores pequeños
$$U=\prod_{p\le z,p\nmid N}(1-1/(p-1)),\qquad V=\prod_{p\le z}(1-\nu_p/p).$$

4. Para $m\le N^2$, $t\in[N^{.19},N]$ y $w(j)=1/j$ o $1/\phi(j)$ los momentos de $\mu(j)\rho(j)1_{(j,m)=1}w(j)$ hasta t son $O_A(L^{-A})$ y, al insertar $\log j$, $-C_w(m)+O_A(L^{-A})$. Aquí
$$C_w(m)=\prod_{p\le z\ {\rm o}\ p\mid m}(1-1/p)^{-1}
\prod_{p>z,p\nmid m}\frac{1-w(p)}{1-1/p}.$$
En efecto, convolucionar $\mu(j)/j$ con la función multiplicativa de valores $p^{-k}$ en potencias excluidas y $(1-pw(p))p^{-k}$ en las restantes. Su momento absoluto con exponente $1/\log z$ es $\ll L^C$ por Mertens y porque hay $O(L)$ primos adicionales mayores que z. La cola más allá de $\sqrt t$ incluso con un logaritmo cuesta $O(L^C e^{-c\ell^2})$ reservando medio exponente. En el resto usar los momentos clásicos 0 y −1 de $\mu(j)/j$ con error arbitrario por el teorema de los primos con región clásica libre de ceros, sumación parcial y el cero simple de $1/\zeta(1+w)$ en $w=0$ con derivada 1. Esto prueba la uniformidad requerida. El coeficiente de $-\log d$ es 1 en el corte largo, las constantes desaparecen.

5. La densidad unilateral es $U C_{1/\phi}(N)=\mathfrak S$. Para la bilateral, fijar d rugoso cuadrado libre y separar $e=gj$, $g=(d,e)\mid N$, $(j,d)=1$. El denominador rugoso es $dj$. Separar primero $g>N^{.01}$, cuya contribución absoluta es a lo sumo $O(L^4\sum_{g\mid N,g>N^{.01}}1/g)=O(N^{-.01+o(1)})$ escribiendo $d=gf$. Para el resto los cortes de j exceden $N^{.19}$ eventualmente y el logaritmo extra de g multiplica el momento cero. Los errores se suman con coste polilogarítmico por $\sum_{d\le N}\tau(d)/d$. Reponer g grande en el principal cuesta el mismo ahorro con factores logarítmicos. La suma $\sum_{g\mid(d,N)}\mu(g)$ impone $(d,N)=1$. Ahora $C_{1/j}(d)/d=\prod_{p\le z}(1-1/p)^{-1}/\phi(d)$. El último momento da
$$V\prod_{p\le z}(1-1/p)^{-1} C_{1/\phi}(N)=\mathfrak S.$$
Integrar sobre longitud $N/3$ concluye. El mismo cálculo admite $D=\lfloor\sqrt N/Y^2\rfloor$ para N suficientemente grande, con $Q\le\sqrt N/Y$ al combinar cortes. Así el cambio por K es despreciable en suma, aunque grande en puntos particulares.

## 3. Obstrucción y objetivo firmado

**[T] Certificado dual bilateral.** Considerar cualquier combinación real finita $\sum c_{ij} T_i(n)T_j(q)$ con $\sum c_{ij}=1$ en la familia local. En compuestos cuadrados libres rugosos dividir por $\log n\log q$. Frente al perfil semiprimo $(.49,.51)$ todos los H derechos son 1. Los perfiles A y B izquierdos imponen la misma identidad $2K_A+K_B=-1$ al núcleo combinado, incluso para otros pesos con los extremos del apartado 1 y soporte hasta .47. En la familia del apartado 1 ambos valen $-1/3$. Esto descarta la positividad punto a punto por mezcla, incluso con coeficientes firmados. No afirma que ambos perfiles se realicen para el mismo N. La construcción asintótica anterior sí produce pares negativos reales. Para cada N, el cambio de peso conserva la suma hasta error despreciable. Mejorar un sector exige contabilizar su contrapartida.

**[T] Restricción por capas.** En la escala local los primos tienen T nulo. Sobre pares admisibles de compuestos, h=4 sólo aporta masa positiva. Para h=5, el negativo está acotado por un tercio de la masa de los semiprimos enfrentados a triples de las filas negativas, contando ambas orientaciones y ponderando por $\log n\log q$ y H del semiprimo. La tabla da la magnitud exacta en cada fila. No extender a h=6.

**[T-cond] Próximo ataque.** Para un peso suave del apéndice, sea $P_h$ la masa positiva y $D_h$ la magnitud negativa en la capa h de los pares admisibles. Si para algún entero fijo K suficientemente grande se demuestra uniformemente
$$\sum_{h=5}^K D_h \le P_4+\sum_{h=5}^K P_h+N\mathfrak S/7,$$
y la constante de cola del apéndice por $2^{-K}$ es menor que $1/50$, queda margen pues $1/7+1/50<1/6$. La estimación de cola garantiza existencia del segundo requisito. **[H]** El primero sigue sin prueba. Una vía concreta es separar triples con dos pequeños y los de tres individuales activos, luego comparar las sumas de semiprimos reflejados con la capa 4 mediante el mismo núcleo. Se necesita distribución conjunta en cada N. La identidad dual descarta una prueba basada sólo en el signo de los perfiles. Ni la reducción ni el recorte distinguen por sí solos todos los contramodelos de paridad. Tampoco hay umbral efectivo para cerrar el rango finito.
