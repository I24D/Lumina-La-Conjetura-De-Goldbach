# Auditoría independiente de la reducción simétrica y nuevas cotas de concentración

20 de diciembre de 2026 · Lumina / Codex · revisión local

## Dictamen

El término principal del CRT y las cotas de cola de los tres manuscritos revisados sobreviven a esta auditoría matemática. Preciso algunos enunciados y doy tres deducciones adicionales. Son una cota para los factores pequeños marcados, una cota para bandas de divisores y una mejora del corte suave. **[H] Sigue pendiente una cota inferior firmada en las capas centrales para cada N.**

Los resultados [T] de esta nota se refieren a argumentos matemáticos escritos. La revisión no incluye formalización en Lean. El uso del teorema de Bombieri–Vinogradov, Mertens y el teorema clásico de los números primos con resto de la región libre de ceros es el de los textos revisados. Las pruebas nuevas de concentración sólo necesitan Mertens y la criba elemental que se precisa abajo.

## 1. Auditoría de Informe.md

### Perfiles

La tabla de triples concuerda con la identidad
$$H=1-a(x)-a(y)-a(z')+a(x+y),\qquad x\le y\le z',\quad x+y+z'=1.$$
En efecto $x+z'\ge1/2$ y $y+z'\ge1/2$. En la fila con $x\le u<y\le v<z'$ y $x+y>v$, el mínimo queda controlado por $v-2/3>-1/3$. En la fila $u<x\le y\le v<z'$ y $x+y>v$, el resultado es estrictamente positivo. En la segunda fila $x+y>v$ pues $1-v>v$. Las conclusiones de la tabla también cubren las fronteras según las desigualdades débiles de la definición de a.

La hipótesis $\eta=\log(N/n)/\log N<.01$ para la tabla global es suficiente. El ejemplo $N=68072$ cae fuera de esa hipótesis. Su valor se comprueba por separado con potencias enteras, como hace el certificado. La identidad para A y B en la familia del informe se realiza en regiones abiertas alrededor de ambos perfiles sobre el simplex. Si a fuese arbitraria y discontinua precisamente en .2 o .4, la identidad algebraica en esos perfiles seguiría siendo válida pero su interpretación por paso al límite necesitaría hipótesis adicionales.

### Principal [T]

La línea 39 debe leerse como dos estimaciones distintas, $[B,I_a]=M+O_A(NL^{-A})$ y $[I_a,I_b]=M+O_A(NL^{-A})$. No se demostró igualdad exacta de los dos sumandos. Basta para $[T_a,I_b]=O_A(NL^{-A})$.

Sea $\delta=1/\log z$. El coste de truncar un divisor liso en $Y$ lleva $Y^{-\delta}=\exp(-\ell s)$. El coste del producto Euler absoluto es una potencia fija de L porque $p^\delta\le e$ para $p\le z$. Al aplicar Cauchy a los errores queda un exponente negativo fijo multiplicando $\ell s$, suficiente para cualquier potencia de L. La restricción $\rho(d)$ antes de truncar es necesaria para la descomposición única de los módulos. Los saltos de las funciones de x sólo cuestan $O(L)$ de variación por módulo. La versión local usa como máximo $N^{.47}Y$, la combinación con el corte D usa $\sqrt N/Y$ eventualmente. Los dos rangos satisfacen el nivel requerido y el error geométrico $O(Q^2 L^2)$ es admisible.

En el momento de Möbius, el factor corrector para un primo permitido y $w=1/\phi$ es $-p^{-k}/(p-1)$ en $p^k,\ k\ge1$. Por tanto su momento absoluto con exponente $\delta$ converge uniformemente en esos primos para $\delta\le1/4$. Entre primos excluidos, la contribución de los $p>z$ que dividen m es acotada por $\exp(O(Lz^{-1+\delta}))$ cuando $m\le N^2$. Para el resto cuesta $L^{O(1)}$. Se obtiene así el momento uniforme de la línea 52, pues en el corte $\sqrt t$ se gana $\exp(-c\ell^2)$ al reservar medio exponente. El signo del primer momento es negativo por diferenciación de $1/\zeta(1+w)$.

En el término bilateral $g=(d,e)$, $e=gj$ y $(j,d)=1$ dan $[d,e]=dj$ para divisores cuadrados libres. Reescribir $d=gf$ para la cola grande de g cuesta a lo sumo
$$ O\left(L^4\sum_{\substack{g\mid N\\g>N^{.01}}}1/g\right)=O(N^{-.01+o(1)}). $$
Los cortes menores de j para g pequeño son al menos $(N/3)^{.21}/N^{.01}>N^{.19}$ eventualmente. El factor de g en $\log(gj)$ se multiplica por el momento cero. Después de reponer la cola grande en el principal, la suma de $\mu(g)$ impone $(d,N)=1$. Es esencial que el factor $C_{1/j}(d)$ dependa de d antes de esa suma y sea independiente de g.

Para comprobar el producto final, en un primo $p\le z$ se obtiene $(1-\nu_p/p)/(1-1/p)^2$. En $p>z,\ p\mid N$ queda $(1-1/p)^{-1}$ y para $p>z,\ p\nmid N$ queda $(1-1/(p-1))/(1-1/p)=1-1/(p-1)^2$. Son los factores exactos de $\mathfrak S(N)$. El principal es uniforme para pares de parámetros fijos, o para promedios de variación total acotada. Una mezcla con coeficientes sin control conforme N crece requeriría contabilizar su norma. El impedimento puntual de la mezcla continúa siendo puramente algebraico.

## 2. Auditoría de Capas.md y Revision.md

La cota brusca usa $L^2/(\log z)^2=\ell^4$, $12\sum_{z<p\le N}1/p=24s+O(1)$ y una penalización adicional de orden $(10h)^{686}$. En la cola geométrica se obtiene $\ell^{28-28\log(7/2)}(1+s)^{686}$. La desigualdad estricta $28\log(7/2)>35$ es indispensable para absorber el polinomio. La constante implícita puede ser enorme.

En la línea 38 del apéndice conviene suprimir la frase que sugiere usar la cota trivial para $w<2$. El argumento efectivo en las líneas 40–47, con la progresión sin cribar y la expansión de los factores grandes, sí es suficiente. En esa expansión se suman exclusivamente d,e cuadrados libres, coprimos y con primos mayores que w. La desigualdad escrita antes de la suma se entiende con esas restricciones.

El alisamiento por convoluciones da efectivamente derivadas $O(C^{r+1}(r!)^2)$ y transformadas $O(\exp(-c\sqrt{|t|}))$. El crecimiento $\exp(O(B^3\log B))$ se deduce de la integral gamma sin intercambiar un límite no uniforme en B. Para retirar la rugosidad en el argumento de Revision.md hay que mantener el recuento $\omega(nq)$ y asignar un primo común a un solo divisor seleccionado. Las potencias propias se absorben para B fijo por Cauchy y momentos fijos del divisor.

**[E] Reproducción.** Se recompiló Certificado.cs con Add-Type y se comparó la salida completa con registro.txt. Coincidieron las seis filas y los dos controles exactos. Entraron 833 triples y 143247 perfiles de seis factores en la malla indicada. Esta comprobación es finita.

## 3. Lema de criba con margen variable [T]

En adelante $S=\mathfrak S(N)$, $L=\log N$, $\ell=\log L$, $s=\log\ell$ y $q=N-n$. Sea $0<\theta\le1$ fijo. Sobre una progresión ya fijada, de módulo $m\le N^{1-\theta}$ y longitud en puntos $\asymp N/m$, pueden cribarse cualesquiera primos $p\le w\le N^{\theta/1000}$ que no dividan m. La cuenta de puntos en J que evitan $p\mid nq$ para los primos elegidos es
$$\ll_\theta (N/m)\prod_{p\ {\rm elegidos}}(1-\nu_p/p).$$
Para comprobarlo en la prueba de Selberg de Capas.md, sustituir R por $N^{\theta/10}$. El logaritmo medio de un divisor del producto normalizado es $\le2\log w+O(1)$, menor que $\tfrac12\log R$ eventualmente. El resto $O(R^2L^5)$ es despreciable frente a $N^\theta L^{-2}$. La prueba sólo requiere que los primos cribados no dividan el módulo. Para el producto completo hasta w se tiene
$$\prod_{p\le w}(1-\nu_p/p)\ll S/(\log w)^2\quad(w\ge2),$$
pues los factores de la serie singular omitidos admiten una cota inferior absoluta positiva para el producto. El primo 2 se incluye con $\nu_2=1$.

## 4. Factores pequeños marcados y compacidad [T]

Para dos perfiles suaves f,g de Capas.md y $B\ge1$, $k\ge1$ fijos, sea
$$r_\eta(n,q)=\#\{p\mid nq:p\le N^\eta\}.$$
En esta sección $\eta$ es el ancho de la franja pequeña, independiente de la notación de la tabla de triples. Uniformemente para $0<\eta\le1$,
$$\sum_{\substack{\rm adm\\ r_\eta(n,q)\ge k}} B^h\, |T_f(n)T_g(q)|\ll_{f,g,B,k} \eta^k NS. \tag{1}$$

**Prueba.** Usar las fases del apéndice, $D=1+|t|+|u|$ y $m_p=\min(2B,2BD\log p/L)$. Poner $w=N^{1/(10000 k BD)}$. Para los primos mayores que w, el tercio inferior da el testigo de Capas.md, con $de\le N^{2/3}$, multiplicador $(2B)^3$ y peso $(2B)^{3\omega(de)}$. Se obtiene, sin exigir marcas, la cota de la suma a frecuencias fijas con el factor exterior $L^2$ incluido
$$\ll_{B,k} NS(1+D)^{2+16B^3}. \tag{2}$$
En efecto $\sum_{w<p\le N}1/p\le\log(10000kBD)+O(1)$ y la criba aleatoria hasta w, con probabilidad de exclusión $1-m_p$, cuesta $O(S/(\log w)^2)$ si $w\ge2$. Para $w<2$ no se criba y $L<10000 kBD\log2$. Si $N^\eta>w$, multiplicar (2) por $(10000 kBD\eta)^k\ge1$ basta.

Resta $N^\eta\le w$, con $N^\eta\ge2$ pues en otro caso no hay marcas. Mayorar el indicador por el número de formas de elegir k primos marcados distintos. Fijar un conjunto P de tales primos. Son ajenos a de y satisfacen $\prod_{p\in P}p\le w^k\le N^{.0001}$. Exigir $p\mid nq$ para cada marca reparte la progresión en $\prod_{p\in P}\nu_p$ clases de módulo $de\prod_{p\in P}p$. Queda margen $\theta=1/4$ para usar la sección 3 en todos los demás primos hasta w. Por independencia de la selección aleatoria para esos primos, y dejando explícitos los factores $m_p$ de P, el coste relativo frente al mayorante con producto completo es
$$\prod_{p\in P}\frac{m_p\nu_p/p}{1-(1-m_p)\nu_p/p}
\ \le\prod_{p\in P}\frac{6m_p}p.$$
Aquí $\nu_p/p\le2/3$ y $\nu_p\le2$. La suma sobre P cuesta como máximo
$$\frac1{k!}\left(6\sum_{p\le N^\eta}m_p/p\right)^k\ll_{B,k} (D\eta)^k,$$
por $\sum_{p\le x}(\log p)/p\ll\log x$ para $x\ge2$. La comparación se hace con los productos superiores de criba, sin dividir por un recuento real que pudiera anularse. Sumando sobre d,e y usando (2) queda un polinomio en D multiplicado por $\eta^k NS$. Integrar contra ambas transformadas de Schwartz demuestra (1).

**Consecuencia.** Con $\eta>0$ fijo pequeño se puede imponer $P^-(nq)>N^\eta$ en el **residual** con pérdida $O_{f,g}(\eta NS)$, además del error despreciable al retirar no admisibles. Así quedan $h<2/\eta$ y perfiles cuyos exponentes son mayores que $\eta$. No se ha sustituido z por $N^\eta$ en la prueba del principal. Esa sustitución allí invalidaría los ahorros de Rankin usados en Informe.md.

## 5. Bandas de divisores dentro de la zona compacta [T]

Sea $0<\eta<1/4$ fijo y $I\subset[0,1]$ un intervalo de longitud $\tau$. Sobre pares admisibles con $P^-(nq)>N^\eta$, la masa absoluta $|T_f(n)T_g(q)|$ donde existe $1<d<n$, $d\mid n$ y $\log d/\log n\in I$ es
$$\ll_{\eta,f,g} NS\,(\tau+1/L). \tag{3}$$
Vale también para los perfiles discontinuos y para el lado q. En efecto $h<2/\eta$ permite acotar directamente el peso por $O_{\eta,f,g}(L^2)$. Como $n/d>N^\eta$, cada d es menor que $N^{1-\eta}$. Cribar en $d\mid n$ hasta $N^{\eta/1000}$ mediante la sección 3 cuesta $O_\eta(NS/(dL^2))$. El intervalo para $\log d/L$ se amplía a lo sumo en $2\log 3/L$ al cambiar la escala. Escribir $d=rp$ con p primo y p y los factores de r mayores que $N^\eta$. Para cada r la suma de $1/p$ en el intervalo desplazado es $O_\eta(\tau+1/L)$ por Mertens con error $O(1/\log x)$, incluyendo extremos. La suma de $1/r$ está acotada por $\prod_{N^\eta<p\le N}(1-1/p)^{-1}\ll_\eta1$. Esto prueba (3).

En particular, tras elegir $\eta$ por (1), se pueden excluir bandas estrechas alrededor de un número fijo de umbrales de divisores a coste controlado. La constante de (3) depende de $\eta$. El orden de elección de $\eta$ y $\tau$ importa.

## 6. Mejora del corte para la media suave fija [T]

Para la media de clase Gevrey especificada en Revision.md y cada $\varepsilon>0$ fijo, se tiene
$$\sum_{\substack{\rm adm\\h>(14+\varepsilon)s/\log s}}|T_f(n)T_g(q)|
\ll_{\varepsilon,f,g}NS\ell^{-7}. \tag{4}$$
Elegir un número fijo $\alpha$ con $7/(14+\varepsilon)<\alpha<1/2$, y poner $\theta=1-2\alpha>0$. Entre los j primos mayores que $w=N^{\theta/(1000BD)}$, elegir los $\lfloor\alpha j\rfloor$ menores. La suma de sus logaritmos es a lo sumo $\alpha\log(nq)\le2\alpha L$. Su peso $(2B)^{\lfloor\alpha j\rfloor/\alpha}$ recupera $(2B)^j$ salvo un factor de a lo sumo $(2B)^{1/\alpha}$. Se obtiene el testigo anterior con $de\le N^{1-\theta}$ y peso por primo $(2B)^{1/\alpha}$. La sección 3 garantiza la criba pequeña, con $m_p\le.002$ para $p\le w$. Si $w<2$ se procede sin criba como en la sección 4.

El producto Euler de los primos grandes cuesta como máximo
$$\exp\{2(2B)^{1/\alpha}(\log(1000BD/\theta)+O(1))\}.$$
Sumados el factor $(2B)^{1/\alpha}$ y el coste exterior $O_\theta(B^2D^2)$, integrar contra las transformadas con decaimiento $\exp(-c\sqrt{|t|})$ da
$$\sum_{\rm adm} B^h|T_fT_g|\ll_{\alpha,f,g}NS\exp\{O_{\alpha,f,g}(B^{1/\alpha}\log B)\},\qquad B\ge2.$$
En efecto la integral de $(1+|t|)^A$ contra esa exponencial es $\exp(O_c(A\log(A+2)))$, por el cambio de variable raíz cuadrada. Con $B=s^\alpha/\log s$ el coste exponencial es $\exp(o(s))$ porque $1/\alpha>1$. La penalización de la cola alcanza $\exp(-((14+\varepsilon)\alpha+o(1))s)$, con $(14+\varepsilon)\alpha>7$. Esto demuestra (4). No se obtiene el extremo $14$ en esta prueba con $\alpha$ fijo.

## 7. Brecha restante

Si $G_\eta(N)$ denota la suma firmada admisible de $T_f(n)T_g(q)$ con $P^-(nq)>N^\eta$, entonces
$$R(N)=NS/3+G_\eta(N)+O_{f,g}(\eta NS)+O_A(N L^{-A}).$$
La constante del primer error es independiente de $\eta$. Para un margen fijo $\gamma>0$, bastaría probar $G_\eta(N)\ge-(1/3-\gamma)NS$ para todo N par suficientemente grande y $\eta$ fijo lo bastante pequeño en función de esa constante. (1)–(4) localizan esta desigualdad. No la demuestran. En particular, la región compacta conserva pares de signo negativo y no se ha deducido una compensación aritmética entre sus frecuencias y las de signo positivo.
