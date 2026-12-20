# Paso al corte exacto de la raíz cuadrada con un peso triangular

**[T] Propuesta con prueba para revisión independiente.** Mantengo $L,\ell,s,z,Y,\rho,J,M,\mathfrak S$ y la reflexión $[\, ,\,]$ de Informe.md. El objetivo aquí es justificar el paso al borde de nivel $1/2$ para una bisagra que se anula en el borde. El argumento no cubre un peso con salto allí.

Definir
$$
K_v(n)=\sum_{d\mid n}\mu(d)(v-\log d/L)_+,\qquad .45\le v\le .50,
$$
$$
F(n)=\rho(n)\sum_{d\mid n}\mu(d)(\tfrac12\log n-\log d)_+,\quad
B=\rho\Lambda,\quad W=2F-B.
$$
Se obtienen uniformemente para N par tendiendo a infinito
$$
[B,F]=[F,F]=M+o(N\mathfrak S),\qquad
[W,W]=[B,B]+o(N\mathfrak S).
$$
Aquí la primera cadena expresa dos estimaciones, no la igualdad exacta de los dos productos. En cuadrados libres rugosos, W sólo vive en **compuestos con número par de factores**. Esto da un criterio equivalente para un margen asintótico positivo en la correlación central. La estimación inferior para W queda abierta.

## 1. Momento uniforme de la bisagra

Llamar admisibles a los pares rugosos, cuadrados libres y coprimos entre sí. Poner $q=N-n$ y $h=\omega(nq)\le 2\ell^2$. Probaré para $1<A<3/(2\sqrt2)$ que
$$
L^2\sum_{\mathrm{adm}} A^h |K_v(n)K_{v'}(q)|\ll_A N\mathfrak S .
\tag{1}
$$
Las dos v pueden ser distintas. Se subdivide por h. Fijar $y=N^{1/(100h)}$. Escribir a,b para las partes de n,q formadas por primos $\le y$, y $k=\omega(a),k'=\omega(b)$. Por construcción $ab\le N^{.01}$ y todo primo de ab excede z. Registrar con un número diádico $\delta=2^{-j}$ que el menor $\log p/L$ para $p\mid a$ pertenece a $(\delta/2,\delta]$. Usar $\delta=1$ si $a=1$. Definir $\delta'$ para b. Puede ocurrir $y\le z$, en cuyo caso ambas partes son 1.

Sea $c=\sqrt2$. Para $1<D<3/(2\sqrt2)$ basta probar en cada grupo
$$
L^2\sum_{\rm grupo}D^h c^{k'-k}|K_v(n)|^2
\ll_D N\mathfrak S\,h^{C_D}\delta^{3-2D/c}(\delta')^{-Dc}.
\tag{2}
$$
En efecto por Cauchy con (2) y su versión intercambiada, el producto con peso $D^h$ cuesta a lo sumo $N\mathfrak S h^{C_D}(\delta\delta')^{(3-2D/c-Dc)/2}$ por una constante. Ambas series diádicas convergen. Para (1) elegir $A<D<3/(2\sqrt2)$ y sumar $(A/D)^h h^{C_D}$.

### 1.1. Dos mayorantes de criba

Para $R\ge1$ fijo y d con primos mayores que y, $d\le N^{.5}$, se utilizará
$$
\sum_{\substack{adu+bw=N\\P^-(uw)>y}}R^{\omega(u)+\omega(w)}
\ll_R \frac{N\mathfrak S}{abd L^2} h^{C_R}.
\tag{3}
$$
Aquí se restringe a $(adu,bw)=1$, $adu\in J$, $ab$ como antes y $(ad,b)=1$. Si $j=\omega(u)+\omega(w)$, el producto de los $\lfloor j/10\rfloor$ primos menores de uw es $\le N^{.2}$ por media de logaritmos. Por ello el peso está acotado por
$R^{10}\sum_{r\mid u,\,t\mid w,\,rt\le N^{.2}}R^{10\omega(rt)}$
con r,t cuadrados libres. Fijarlos y cribar la progresión de $adr\,U+bt\,V=N$ con $u=rU,w=tV$. Se puede imponer $(adr,bt)=1$ y $(abdrt,N)=1$ antes de ampliar. La longitud es de orden $N/(abdrt)\ge N^{.29}$. Se criban los primos hasta $\min(y,N^{.001})$ usando el mayorante de Capas.md. Los primos que no dividen ab tienen $\nu_p$ clases prohibidas. En los que dividen ab, una variable queda fija y no nula y hay una sola clase prohibida. El coste adicional es a lo sumo $\prod_{p\mid ab}(1+1/(p-2))=O(1)$ por $p>z$ y $h\le2\ell^2$. Resulta el factor $\ll\mathfrak S h^2/L^2$. Sumar r,t cuesta
$\prod_{y<p\le N}(1+2R^{10}/p)\ll_R h^{C_R}$
por Mertens. Esto prueba (3).

También para $d$ con primos mayores que y y $\log d/L$ en cualquier intervalo I de longitud $\tau=N^{-.02}$ contenido en $[.43,.51]$,
$$
\sum_d R^{\omega(d)}/d\ll_R h^{C_R}\tau .
\tag{4}
$$
En efecto, si el extremo inferior corresponde a X, la longitud en enteros es $\asymp X L\tau$. Elegir el décimo inferior de los factores de d como antes, con producto $r\le N^{.051}$. Cribar $d/r$ en el intervalo restante, de longitud $\gg N^{.35}$, excluyendo sólo la clase cero para cada primo hasta $\min(y,N^{.001})$. La misma prueba de Selberg de Capas.md con una clase da $\ll XL\tau h/(rL)$ puntos. Dividir por X y sumar r por Mertens. Estas dos aplicaciones de la criba tienen error absoluto $O(N^{.06}L^5)$ por progresión absorbido por su respectivo mayorante.

### 1.2. Exposición de un divisor

Para $a$ como arriba poner
$$
G_a(t)=\sum_{e\mid a}\mu(e)(t-\log e/L)_+.
$$
Si $k\ge2$, la anulación de los momentos divisores de orden 0 y 1 da soporte en $[0,\log a/L]\subset[0,.01]$. Para $n=a n_1$,
$$
|K_v(n)|^2\le2^{\omega(n_1)}\sum_{d\mid n_1}|G_a(v-\log d/L)|^2.
$$
Los términos activos exigen $.44\le\log d/L\le.50$. Fijar d, escribir $n=adu,\ q=bw$. Como el par original es cuadrado libre, el factor de grandes del peso $D^h$ junto a la pérdida de Cauchy se absorbe en $R^{\omega(d)+\omega(u)+\omega(w)}$ para $R=2D$. Aplicar (3), luego (4) al promediar d. La función $|G_a|^2$ es Lipschitz con constante $O(4^k)=N^{o(1)}$ en el rango utilizado. Partiendo en intervalos completos de longitud $\tau$ que cubran el soporte, la suma de máximos por $\tau$ es a lo sumo $\int |G_a|^2+O(N^{-.01})$. Así la contribución en (2) por a,b fijos está acotada por una constante por
$$
N\mathfrak S h^{C_D}\frac{(D/c)^k(Dc)^{k'}}{ab}
\left(\int_{\mathbb R}|G_a(t)|^2dt+N^{-.01}\right).
\tag{5}
$$
Si $k=0$, usar $|K_v|\le2^{\omega(n_1)}$ y (3) con d=1 y $R=4D$. Si $k=1$, la diferencia de dos bisagras desplazadas da $|K_v|\le \delta\,2^{\omega(n_1)}$. En estos dos casos vale (5) sustituyendo el paréntesis por $\delta^2$, con $\delta=1$ si $a=1$.

### 1.3. Media de las diferencias de la bisagra

Al sumar b en (5), Mertens da $\sum (Dc)^{k'}/b\ll_D(\delta')^{-Dc}$ pues todos los primos exceden $N^{\delta'/2}$ si $b>1$. El error $N^{-.01}$ en la suma de a se absorbe ya que $p>z$, $\sum_{z<p\le N}1/p=2\log\ell+O(1)$ y $\delta\ge1/\ell^2$. Para $k=1$ se usa la suma recíproca acotada en la banda diádica de exponentes. Queda, con $\lambda=D/c$, demostrar
$$
\sum_{a:\,k\ge2}\frac{\lambda^k}{a}\int |G_a|^2\ll_D \delta^{3-2\lambda}.
\tag{6}
$$
Por Plancherel y derivando dos veces en distribuciones, la integral es
$$
\frac1{2\pi}\int_{\mathbb R}\frac1{|t|^4}
\prod_{p\mid a}|1-e^{it\log p/L}|^2\,dt.
$$
Sea $b_p(t)=|1-e^{it\log p/L}|^2$. Para $1\le |t|\le\ell^{10}$ se cumple
$$
\sum_{z<p\le y} b_p(t)/p\le 2\log(1+|t|)+O(1).
$$
Si $y>z$, Mertens con error $O(1/\log x)$ y sumación parcial reemplazan la suma por la integral de $2(1-\cos(tx))dx/x$ desde $1/\ell^2$ hasta $1/(100h)$ con error $O((1+|t|)\ell^2/L)$. La parte hasta $1/|t|$ es acotada y la integral del coseno desde allí es acotada por integración por partes. Si $y\le z$ no hay términos.

Marcar un primo de a en la banda $(\delta/2,\delta]$ de exponentes cuesta $O_D(\min(1,t^2\delta^2))$ por Mertens. Los restantes cuestan a lo sumo el producto $\prod_{z<p\le y}(1+\lambda b_p(t)/p)\ll_D (1+|t|)^{2\lambda}$. Para $|t|\le1$ se debe además marcar un segundo primo distinto, cuyo coste es $O_D(t^2)$ por $\sum_{p\le N}(\log p/L)^2/p=O(1)$. La contribución cerca del origen es así $O_D(\delta^2)$. La intermedia es
$$
\ll_D\int_1^\infty t^{-4+2\lambda}\min(1,t^2\delta^2)\,dt
\ll_D\delta^{3-2\lambda},
$$
pues $1<2\lambda<3$. Para $|t|>\ell^{10}$ basta el producto sin marcas $\ll_D\ell^{8\lambda}$ por $b_p\le4$, con coste total $O_D(\ell^{-30+8\lambda})$. Esto demuestra (6), luego (2) y (1).

## 2. Paso al límite aritmético

Tomar $v_N=.5-2s/\ell$, de modo que $N^{v_N}=\sqrt N/Y^2$. Para $I=\rho L K_{v_N}$, el argumento de momentos, CRT y Bombieri–Vinogradov de Informe.md da
$$
[B,I]=M+O_A(NL^{-A}),\qquad [I,I]=M+O_A(NL^{-A}).
$$
En efecto el coeficiente es $(v_N L-\log d)1_{d\le N^{v_N}}$ y el cambio de constante multiplica el momento cero. Los pares no admisibles en cualquier comparación de estos operadores se retiran por los momentos del divisor de Capas.md.

Primero reemplazar $K_{v_N}$ por $K_{.5}$. Por (1) la cola de cada producto más allá de h=H es $O_A(A^{-H}N\mathfrak S)$ para un $A>1$ fijo en el intervalo permitido. Esto incluye el cruce con B en pares admisibles porque $B(n)\le 3L|K_{.5}(n)|$ allí, al anularse B en compuestos y valer $K_{.5}=.5$ en primos. Para $h\le H$, el número de pares admisibles multiplicado por $L^2$ es
$\ll_H N\mathfrak S(1+s)^H$ por (3) con $d=1,R=1$ y suma de $1/(ab)$ restringida a $\omega(ab)\le H$, usando Mertens. La diferencia de bisagras está acotada por $2^H\cdot 2s/\ell$ en cada lado. Por ello, para H fijo, el error normalizado tiende a cero. Hacer luego $H\to\infty$.

Finalmente $F-\rho L K_{.5}=O(\rho\,2^{\omega(n)})$ en J por $|\log(n/N)|\le\log3$. Su efecto normalizado en los productos es $O(\ell^{28}/L)=o(1)$ por la estimación absoluta de Capas.md, apartado A, sumando allí $(2/7)^h(10h)^{686}$ en todas las capas. Se obtienen los dos principales enunciados.

## 3. Identidad de signo y alcance

Para n cuadrado libre, complementar divisores da
$$
(1-\mu(n))F(n)=
\rho(n)\sum_{d\mid n}\mu(d)(\tfrac12\log n-\log d)=B(n).
$$
En efecto la parte negativa de la bisagra se vuelve $\mu(n)$ veces la positiva por la involución $d\leftrightarrow n/d$. Por tanto $W=(1+\mu(n))F$ en esos n. En los primos W se anula, y en todo compuesto de paridad impar también. Expandiendo el producto se obtiene
$$
[W,W]=[B,B]+4[F,F]-4[B,F]=R(N)+o(N\mathfrak S).
$$
Los términos excepcionales fuera de pares admisibles se absorben como antes. Frente al residual de Informe.md se han eliminado todas las capas de paridad mixta. La capa 4 ahora tiene contribución no negativa pues en un semiprimo $p r$ con $p<r$ se tiene $W=2\log p$. La primera capa potencialmente negativa es 6. Cuatro exponentes cercanos a .25 dan $F/\log n$ cercano a $-.5$ por continuidad del peso. Esto impide reclamar positividad término a término. **[H]** Falta probar una cota positiva uniforme para la suma de capas pares. El contramodelo de paridad de Dualidad.md puede eliminar todos los pares de componentes pares.
