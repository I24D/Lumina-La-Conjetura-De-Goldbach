# Qué pueden decidir los momentos bilaterales de tipo I

**[T] Resultado.** Hay medidas positivas sobre pares de perfiles con todos los momentos normalizados del informe, con ambas marginales fijadas e incluso con las cotas de cola allí utilizadas, para las que la masa primo–primo es cero. El resultado es una obstrucción a deducir la compensación a partir de esos datos. No construye un entero sin representación ni sustituye las restricciones de la ecuación aditiva sobre primos concretos.

## 1. Un certificado concentrado en la capa 5

En el espacio de perfiles $X=(x_1,\ldots,x_k)$ positivos con suma 1, escribir
$$
B(X)=1_{k=1},\quad \sigma(X)=(-1)^k,\quad
H_f(X)=\sum_{S\subseteq[k]}(-1)^{|S|} f\Big(\sum_{i\in S}x_i\Big),\quad T_f=B-H_f.
$$
Las funciones representan pesos divididos por el logaritmo local. Las masas se expresan en unidades de $M=N\mathfrak S(N)/3$. Sea $\mu$ la medida siguiente.

|Perfil|Coordenadas|Masa|
|---|---|---|
|P|$(1)$|1|
|S|$(.2,.8)$|$5/2$|
|A|$(.2,.2,.6)$|1|
|C|$(.2,.4,.4)$|$1/2$|

Usar la medida positiva
$$
d\nu(X,Y)=(1-\sigma(X)\sigma(Y))\,d\mu(X)d\mu(Y).
$$
Las masas pares e impares de $\mu$ son iguales. Por ello las marginales de $\nu$ coinciden con las de $\mu\otimes\mu$. En todo este texto $[F,G]_\nu=\int F(X)G(Y)d\nu$.

Para **todo** f con $f(0)=1$, $f(.2)=.8$ y soporte en $[0,.5]$ sobre la semirrecta positiva, vale
$$
H_f(P)=1,\quad H_f(S)=1/5,\quad 2H_f(A)+H_f(C)=-1.
$$
Así $\mu(H_f)=1$ y $\mu(\sigma H_f)=0$. De la fórmula
$[F,G]_\nu=\mu(F)\mu(G)-\mu(\sigma F)\mu(\sigma G)$ se deduce simultáneamente
$$
[H_f,H_g]_\nu=[B,H_f]_\nu=[H_f,B]_\nu=1,\qquad
[B,B]_\nu=0,\qquad [T_f,T_g]_\nu=-1.
$$
Como T se anula en P y la medida sólo acopla paridades opuestas, **todo el último producto está en $h=5$**. En la familia concreta del informe, $H(A)=H(C)=-1/3$ y cada contribución no nula es negativa. Esto viola la meta normalizada $-1/2$ incluso con cola exactamente nula.

### Versión sin coincidencias de exponentes ni átomos compuestos

Sean X e Y independientes uniformes en $[.198,.202]$, $Z=X+Y$ y $Z'$ una copia independiente de Z. Sustituir S, A y C por distribuciones de las mismas masas sobre
$$
(X,1-X),\qquad (X,Y,1-Z),\qquad (1-Z-Z',Z,Z').
$$
Usar dos extracciones independientes de la medida de perfiles antes de multiplicar por el factor de paridad. Si $f(t)=1-t$ hasta .21 y se anula después de .5, se tiene
$$
\mathbb E H_f(S)=.2,\quad H_f(A)=-1+Z+f(Z),\quad
H_f(C)=1-Z-Z'-f(Z)-f(Z').
$$
En efecto $1-Z-Z'\in[.192,.208]$. Por consiguiente la misma prueba funciona con $2\mathbb E H_f(A)+\mathbb E H_f(C)=-1$. Los perfiles compuestos tienen densidades acotadas en sus simplex y coordenadas distintas casi seguramente. Este primer modelo no pretende respetar las densidades aritméticas específicas en cada caja. El siguiente da una familia de marginales mucho más extensa.

## 2. Un aniquilador exacto de todos los datos de selección hasta nivel $m-2$

Fijar un entero $m\ge5$. Para cada partición $\sum_{j=1}^m j c_j=m$ tomar $c_j$ coordenadas iguales a $j/m$ y definir
$$
k=\sum c_j,\qquad
\mu_m(c)=m\prod_{j=1}^m\frac{1}{j^{c_j} c_j!},\qquad
\nu_{m,\theta}=(1+\theta\sigma\otimes\sigma)(\mu_m\otimes\mu_m),
\quad -1\le\theta\le1.
$$
Los sumandos iguales son objetos distinguibles cuando se seleccionan subconjuntos. La medida no representa potencias de un mismo primo. Es un modelo finito de exponentes. La medida unitaria de referencia sería $\mu_m/m$. Para los momentos de primos conviene la normalización elegida.

Para $a=(a_1,\ldots,a_m)$ de enteros no negativos, sea
$$D_a(c)=\prod_j {c_j\choose a_j},\qquad r=\sum j a_j,\qquad b=\sum a_j.$$
Es el número de maneras de seleccionar cierta colección de factores de peso $r/m$. Para $\varepsilon=1,-1$ se tiene exactamente
$$
\mu_m(\varepsilon^k D_a)=
m\varepsilon^b \prod_j\frac{1}{j^{a_j}a_j!}
[u^{m-r}](1-u)^{-\varepsilon}.
$$
En efecto se resta a de c en cada factorial, luego se aplica
$\exp(\varepsilon\sum_{j\ge1}u^j/j)=(1-u)^{-\varepsilon}$ como serie formal. En particular $\mu_m(1)=m$, $\mu_m(\sigma)=0$ y $\mu_m(B)=1$.

Para todo $r\le m-2$ el momento firmado es cero. Por tanto **para toda función G del lado opuesto**,
$$
[D_a,G]_{\nu_{m,\theta}}=\mu_m(D_a)\mu_m(G)
$$
y lo mismo con los lados intercambiados. Esto vale incluso para coeficientes dependientes de m y para cualquier combinación lineal de selecciones de esa clase. Un producto de selecciones se reagrupa por la unión seleccionada. Su multiplicidad depende sólo del tipo de la unión y de los tipos pedidos, pues equivale a contar las maneras de recubrir un conjunto fijo por subconjuntos de los tamaños prescritos en cada clase j. Basta así que el peso de la unión sea $\le m-2$ en unidades enteras. En particular, la suma de los límites de selección en **uno** de los lados puede alcanzar $1-2/m$. El otro lado queda sin restricción. Esto cubre productos de pesos de divisores, incluso algunos momentos superiores. No cubre toda función no lineal de los datos parciales una vez que sus productos superan el nivel.

### Verificación explícita del principal

Para cualquier f, sin suavidad, las identidades anteriores implican
$$
\mu_m(H_f)=m(f(0)-f(1/m)),\qquad
\mu_m(\sigma H_f)=m(f(1)-f(1-1/m)).
$$
En efecto el polinomio de subconjuntos $\prod_j(1-v^j)^{c_j}$ tiene media con signo $\varepsilon^k$ igual a
$$
m[u^m]\left(\frac{1-uv}{1-u}\right)^\varepsilon,
$$
que da $m(1-v)$ o $m(v^m-v^{m-1})$. Reemplazar linealmente cada $v^j$ por $f(j/m)$.

Si $f(0)=1$, $f(1/m)=1-1/m$ y $f(1-1/m)=f(1)=0$, todo el conjunto de momentos se conserva para todos los parámetros $\theta$:
$$
[B,H_f]=[H_f,B]=[H_f,H_g]=1,\qquad
[T_f,H_g]=0,\qquad
[B,B]=1+\theta,\qquad [T_f,T_g]=\theta.
$$
En particular la cota inferior óptima para $[B,B]$ bajo estos datos es exactamente cero, por positividad y el ejemplo $\theta=-1$. El intervalo entero de valores entre 0 y 2 es compatible. La elección de $\theta$ no altera ninguna marginal ni las selecciones permitidas. Esto incluye la familia discontinua original, sus mezclas suaves y, tomando m suficientemente grande, cada familia finita de pesos iguales a $1-t$ cerca de cero y nulos cerca de uno.

## 3. La concentración absoluta tampoco excluye el segundo modelo

Tomar por ejemplo $m=\lfloor\ell^2/2\rfloor$ con $\ell=\log\log N$ y $s=\log\ell$. Así cada coordenada supera $1/\ell^2$, el filtro asintótico en exponentes locales con holgura. Se trata de una condición necesaria sobre exponentes, sin imponer que se materialicen en enteros concretos.

**Cortes bruscos.** Para $|f|\le1$ y $T_f(P)=0$ se tiene $|T_f|\le 2^k$. Ahora
$$
\mu_m(7^k)=m[u^m](1-u)^{-7}=m{m+6\choose6}\ll m^7.
$$
Luego por $\nu_{m,\theta}\le2\mu_m\otimes\mu_m$ y $h=k+k'$ se obtiene
$$
\int_{h>28s}|T_f T_g|\,d\nu_{m,\theta}
\ll(2/7)^{28s}m^{14}\ll\ell^{-7},
$$
ya que $28\log(7/2)>35$. Esta estimación es uniforme en $\theta$.

**Cortes suaves.** Para toda f suave con extensión de soporte compacto a la recta y $A\ge1$ fijo,
$$\sup_m\mu_m(A^k |H_f|)<\infty.$$
En la inversión de Fourier, cada parte j aporta el factor $1-e^{itj/m}$, de módulo a lo sumo $\min(2,|t|j/m)$. Poner $w_j=A\min(2,|t|j/m)$ y $F(u)=\exp(\sum_{j\le m}w_j u^j/j)$. El mayorante a frecuencia t vale
$$
m[u^m]F(u)=\sum_{j=1}^m w_j [u^{m-j}]F(u)
\le2A F(1)\le2A\exp(CA)(1+|t|)^{2A}.
$$
La última cota sigue separando en $j\le m/(1+|t|)$ y su complemento y usando la suma armónica. Integrar contra $|\widehat f(t)|/(2\pi)$ prueba el resultado. Sustituir H por T cuesta a lo sumo A adicional. Al multiplicar los dos mayorantes se deduce el control uniforme de todos los momentos absolutos bilaterales ponderados por $A^h$. Para la elección con $|\widehat f(t)|\ll\exp(-c\sqrt{|t|})$ del archivo Revision.md, el coste es $\exp(O_f(A\log(2A)))$ por cambio de variable raíz cuadrada e integración de potencias enteras superiores. Por ejemplo $A=\sqrt{s}$ da una cola $O(\ell^{-7})$ para $h>22s/\log s$.

## 4. Paso continuo para pesos suaves

En cada capa fija k, la medida límite sobre las coordenadas ordenadas al azar es
$$
d\mu^{(k)}=\frac{dx_1\cdots dx_{k-1}}{k!\,x_1\cdots x_k},
\qquad x_i>0,\quad x_k=1-\sum_{i<k}x_i>0.
$$
Para $k=1$ es la masa en P. En efecto la suma discreta es la suma de Riemann sobre composiciones positivas de m, ponderada por $1/(k!m^{k-1}\prod x_i)$. Al probar con $H_f$, el cociente $H_f/\prod x_i$ se prolonga continuamente a la frontera por la fórmula de diferencias finitas
$$
H_f=(-1)^k\prod x_i\int_{[0,1]^k} f^{(k)}\Big(\sum t_i x_i\Big)\,dt_1\cdots dt_k.
$$
La cota de los momentos absolutos con $A>1$ permite pasar también a la suma de capas completa. Esto da medidas positivas continuas por capa, con el mismo factor de paridad y los mismos momentos de H y B para toda f suave admisible. Las medidas sin ponderar tienen masa infinita en la frontera, por lo que las afirmaciones de marginales finitas pertenecen al modelo discreto. Los productos de pesos indicados sí son absolutamente integrables. En particular no se necesita masa concentrada en coordenadas repetidas.

## 5. Qué dato falta

**[T]** Una deducción válida para todas las medidas con sólo estos datos no puede imponer $[T_f,T_g]\ge-1/2$. La obstrucción sigue presente aunque se conozca todo un lado y se ensayen selecciones simultáneas del otro de nivel estrictamente menor que uno. Por ejemplo duplicar un corte .47 da .94, todavía invisible para m suficientemente grande.

**[H]** Un ataque que use más información tendría que controlar algún dato fuera de ese espacio, por ejemplo una correlación con selección de nivel completo en ambos lados o una dependencia de residuos de los factores que use la suma exacta $n+q=N$. Salir del espacio aniquilado no garantiza por sí solo una cota. Estas medidas son contramodelos de momentos de perfiles y no establecen una barrera para todos los métodos aritméticos ni para todas las posibles desigualdades de criba.
