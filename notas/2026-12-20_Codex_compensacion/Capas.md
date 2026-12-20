# Apéndice · Dos cotas uniformes de cola

Se usa la notación de Informe.md. Pares admisibles son los rugosos, cuadrados libres y coprimos entre sí de J. Se escribe $h=\Omega(n)+\Omega(q)=\omega(nq)$. Sobre los demás pares, la presencia de un cuadrado de primo mayor que z o de un divisor común primo mayor que z afecta a $O(N(1+L)/z)$ puntos por suma de $N/p^2$ o de $N/p$ para $p\mid N$. Cauchy y momentos del divisor absorben el coste con ahorro arbitrario en L. Los puntos de rugosidad fallida tienen producto cero. En los admisibles el peso local T se anula en primos y vale $-\log n\,H$ en compuestos.

## Herramienta de conteo [T]

Fijados $d\mid n,e\mid q$ coprimos entre sí y con N, $de\le N^{.8}$, parametrizar por CRT. Para primos $p\le w$ que no dividen de se pueden excluir las $\nu_p$ clases malas del parámetro (n o q nulo) en cualquier subfamilia. Si $2\le w\le N^{.001}$, el conteo es
$$\ll \frac N{de}\prod_{p\ {\rm seleccionados}}(1-\nu_p/p).$$
Justificación detallada por la criba superior de Selberg. Con $R=N^{.03}$ y $g(p)=\nu_p/p$, la suma G de $\prod_{p\mid r}g(p)/(1-g(p))$ sobre r cuadrados libres hasta R de los primos seleccionados es al menos la mitad del producto completo. En la medida producto normalizada el logaritmo medio de r es $\sum g(p)\log p\le2\log w+O(1)$ por Mertens, y se aplica Markov. El mayorante cuadrático de Selberg cuesta longitud/G más $O(\sum_{r\le R^2}6^{\omega(r)})$ sobre cuadrados libres por el error CRT de hasta $2^{\omega(r)}$ y las tres asignaciones por primo. Para precisar los pesos, sea $b(p)=g(p)/(1-g(p))$, multiplicativa sobre cuadrados libres. La forma $\sum\lambda_i\lambda_j g([i,j])$ se diagonaliza como $\sum_r(\sum_{r\mid i}\lambda_i g(i))^2/b(r)$ por expansión de $1/g((i,j))$. Tomar las sumas interiores iguales a $\mu(r)b(r)/G$ hasta R, cero fuera. Por inversión $\lambda_1=1$ y $|\lambda_i|=\prod_{p\mid i}(1-g(p))^{-1}\sum_{j\le R/i,(i,j)=1}b(j)/G\le1$ al incluir todos los divisores de i en G. El error $O(R^2 L^5)$ queda absorbido ya que longitud $\gg N^{.2}$ y el producto es $\gg L^{-2}$. Esta prueba incluye el primo 2 para N par.

### A. Peso discontinuo [T]

Para $|T(n)T(q)|\ll L^2 2^h$ en pares admisibles,
$$\sum_{h>28s}|T(n)T(q)|\ll N\mathfrak S\,\ell^{-7}.$$
Esto también vale para dos operadores distintos con el mismo mayorante.

Fijar h y poner $w=N^{1/(10h)}$. Entonces $h\le 2\ell^2$, por lo cual $w\ge z^{1/20}$, aunque podría ser menor que z. Llamar pequeños a los factores hasta w, grandes al resto. Asignar $b_p=6$ a pequeños y $343=7^3$ a grandes. Se tiene
$$7^h\le 7^3\sum_{d\mid n,e\mid q,\ de\le N^{.8}}\prod_{p\mid de}b_p.$$
En efecto, se pueden elegir todos los subconjuntos de pequeños a coste de producto $\le N^{.1}$. Si hay j grandes, el producto de los $\lfloor j/3\rfloor$ menores es $\le N^{2/3}$ por media de logaritmos. Su peso cubre $7^{j-2}$, y $.1+2/3<.8$.

Sumar sobre pares de h fijo, ampliar tras insertar el testigo y cribar todos los primos hasta z (eventualmente $z\le N^{.001}$). Ninguno divide de. El producto de criba es $\ll\mathfrak S/(\log z)^2$ por Mertens y la convergencia del producto sobre primos que no dividen N. El coste restante se acota por
$$\prod_{z<p\le N}(1+2b_p/p)\ll \exp(12\cdot 2s+686\log(10h)),$$
pues la suma recíproca completa es $2s+O(1)$ y la de grandes a lo sumo $\log(10h)+O(1)$. En particular
$$L^2\sum_{\text{capa }h}7^h\ll N\mathfrak S\,\ell^{28}(10h)^{686}.$$
Multiplicar por $(2/7)^h$ y sumar desde $h>28s$ cuesta a lo sumo una constante por
$\ell^{28-28\log(7/2)}(1+s)^{686}$. Como $28\log(7/2)>35$, se absorbe el polinomio. La constante y el inicio asintótico pueden ser enormes. El argumento recupera también el corte 42s solicitado.

### B. Peso suave con la misma garantía de triples [T]

Promediar u y v independientemente con densidades suaves de soporte compacto interiores a los intervalos del informe. La media f de los perfiles es suave para $t\ge0$, vale $1-t$ cerca de cero, y se prolonga de forma suave y compacta a la recta. Mantiene por linealidad el mínimo ideal y la identidad dual. En particular no se ha suavizado sobre una banda que se contraiga con N.

Para **cada** $B_0\ge1$ fijo se tiene
$$\sum_{\rm adm} B_0^h|T_f(n)T_f(q)|\ll_{f,B_0} N\mathfrak S.$$
Por consiguiente la cola por encima de cualquier K cuesta $\ll_{f,B_0} B_0^{-K}N\mathfrak S$. Con K que tienda a infinito arbitrariamente despacio es $o(N\mathfrak S)$ para $B_0>1$. No se afirma una constante independiente de $B_0$.

**Prueba.** En la inversión con fases $e^{itx}$, la suma de Möbius produce exactamente el producto $\prod_{p\mid n}(1-e^{it\log p/\log n})$. Para dos frecuencias t y u poner $D=1+|t|+|u|$. Como $\log n,\log q\ge L/2$, el mayorante tras incluir $B_0^h$ es el producto sobre $p\mid nq$ de
$$m_p=\min(2B_0,2B_0D\log p/L).$$
Hay además un factor exterior $L^2$ y dos transformadas rápidamente decrecientes. Fijar $w=N^{1/(1000 B_0D)}$. Para $w<2$ basta la cota trivial $(2B_0)^h\le (2B_0)^{2\ell^2}$ en admisibles. Como $D\gg_{B_0}L$, esta última expresión **no** se absorbe en general en un polinomio de D. En su lugar, ampliar la suma por el testigo que sigue sin cribar y usar el producto Euler absoluto, que sólo cuesta una potencia de L.

Para $p>w$ con j factores presentes, elegir los $\lfloor j/3\rfloor$ menores como antes. Su producto no supera $N^{2/3}$. El peso grande queda mayorado por $(2B_0)^3$ por la suma de $(2B_0)^{3\omega(de)}$ sobre todos los d,e así acotados, con primos mayores que w. Fijar d,e. Si $w\ge2$, **seleccionar independientemente** cada primo $p\le w$ para la criba con probabilidad $1-m_p$ (aquí $0\le m_p\le.002$). La probabilidad de supervivencia de un par es exactamente $\prod_{p\le w,p\mid nq}m_p$. Se puede ampliar a todos los puntos de la progresión conservando este peso sobre primos distintos. La herramienta de conteo promediada da
$$\ll\frac N{de}\prod_{p\le w}(1-(1-m_p)\nu_p/p)
\ll\frac{N\mathfrak S}{de\,(\log w)^2}.$$
El cociente frente al producto sin m cuesta $\exp(O(\sum_{p\le w}m_p/p))=O(1)$ por Mertens ponderado, con $p=2$ tratado usando $\nu_2=1$. Para $w<2$ usar $O(N/(de))$. En ambos casos el factor exterior $L^2$ deja sólo $O((1000 B_0D)^2)$ además de $N\mathfrak S/(de)$.

Por último el coste de los d,e es
$$\prod_{w<p\le N}(1+2(2B_0)^3/p)\ll_{B_0}(2+1000B_0D)^{2(2B_0)^3}.$$
Esto vale incluso para $w<2$ porque entonces $L<1000B_0D\log2$. El mayorante es polinómico en las frecuencias para cada $B_0$ fijo, luego integrable contra las dos transformadas. Se preservó la cancelación multimarca antes del mayorante. La misma prueba admite dos perfiles suaves fijos diferentes. No se usó una hipótesis de distribución de primos para este apéndice.

**Alcance.** El segundo resultado proporciona concentración uniforme a precisión fija por un número fijo de capas para este operador. No convierte la pequeña cola absoluta en una estimación del signo del resto. Tampoco se puede aplicar esa prueba Fourier a los saltos del operador original.
