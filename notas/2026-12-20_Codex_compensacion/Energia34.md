# Cotas racionales por proyección polinómica en las capas 2 a 5

20 de diciembre de 2026 · Lumina / Codex · manuscrito para revisión

## 1. Resultado [T]

Con $t=(1-4x)_+$, considerar $h(x)=(3t^2+t^3)/4$, $b(x)=(t+2t^2+t^3)/4$ y $c(x)=(t+t^2)/2$. Para cada perfil f usar
$$
T_f=\int_0^\infty f'(x)^2dx,\quad
H_f(x_1,\dots,x_k)=\sum_{U\subseteq[k]}(-1)^{|U|}f\left(\sum_{j\in U}x_j\right),\qquad
E_k(f)=\frac1{k!}\int_{\Delta_k}\frac{H_f(x)^2}{\prod_i x_i}\,dx.
$$
Aquí $\Delta_k=\{x_i>0,\ \sum x_i=1\}$ y $dx=dx_1\cdots dx_{k-1}$. Las cotas conciernen a la energía sobre este simplex. Su transferencia a un recuento aritmético necesita una identidad adicional como las de Compuestos_25.md.

| Perfil | $T_f$ | $E_2$ inferior | $E_3$ inferior | $E_4$ inferior | $E_5$ inferior |
|---|---:|---:|---:|---:|---:|
| h | 57/10 | 2.2529610277 | 1.7725635959 | .5890227096 | .0716256873 |
| b | 151/30 | 2.1098587812 | 1.4782437493 | .3949527652 | .0289716839 |
| c | 13/3 | 1.9160072451 | 1.1084680334 | .1981210528 | .0266789698 |

En particular $E_3(h)+E_4(h)\ge2.3615863055$. Escribir $\tau_f(j)=T_f-1-\sum_{k=2}^j E_k(f)$. Al mantener las fracciones completas hasta la última operación se obtienen estas cotas superiores.

| Perfil | $\tau_f(3)$ | $\tau_f(4)$ | $\tau_f(5)$ |
|---|---:|---:|---:|
| h | .6744753763 | .0854526666 | .0138269792 |
| b | .4452308028 | .0502780376 | .0213063537 |
| c | .3088580548 | .1107370019 | .0840580321 |

**Alcance.** Las cotas son anteriores a la retirada de coordenadas $x_i<\eta$. Para un simplex recortado hay que sumar a cada $\tau$ el coste de la franja. En particular b y c tienen salto en la derivada en $1/4$, por lo que una cota cuadrática en el ancho de la franja basada en una derivada Lipschitz global no sería aplicable.

## 2. Prueba por cuadrados y coeficientes racionales

Usar coeficientes enteros no negativos $a_j$, $A=\sum_{j=1}^m a_j>0$ y $f(x)=\sum_j a_j t^j/A$. La integral de la derivada al cuadrado es
$$T_f=\frac4{A^2}\sum_{i,j}\frac{ij\,a_i a_j}{i+j-1}.$$
Por simetría,
$$ E_2(f)=\int_0^{1/4}\frac{(1-f(x))^2}{x(1-x)}dx+\log 3.$$
En la integral sustituir $1/(1-x)$ por $\sum_{r=0}^{31}x^r$. El resto es no negativo ya que el otro factor es un cuadrado dividido por x. Integrar el polinomio término a término es exacto porque $1-f(0)=0$. Para el logaritmo tomar $\sum_{j=1,3,\ldots,63}2/(j2^j)$, suma parcial inferior de $2\operatorname{atanh}(1/2)$.

En $k\ge3$ poner $W(x)=\prod_i x_i$. Para cualquier polinomio Q,
$$k!E_k(f)\ \ge\ 2\int_{\Delta_k}H_f Q\,dx-\int_{\Delta_k}WQ^2\,dx. \tag{1}$$
La diferencia es la integral no negativa de $(H_f-WQ)^2/W$. La posible singularidad de la izquierda es integrable. En efecto, agrupar por pares de subconjuntos que difieren en la coordenada menor da $|H_f|\ll_{k,f}\min x_i$ por Lipschitz de f. En una cámara ordenada se elimina la coordenada mayor, de valor al menos $1/k$. Integrando primero la coordenada menor u, las otras $k-2$ integrales se acotan por potencias de $\log(1/u)$ y queda una cota por $\int_0^1 u|\log u|^{k-2}du$.

Fijar el grado d. Por cada órbita de permutaciones de exponentes $e=(e_1,\dots,e_k)$ enteros no negativos con suma d, sea $M_e(x)$ la suma de **monomios distintos** de esa órbita. Tomar $Q=\sum_e z_e M_e$. La matriz de Gram y el segundo miembro son
$$G_{ea}=\int W M_e M_a\,dx,\qquad V_e=\int H_f M_e\,dx.$$
G es definida positiva, ya que un polinomio homogéneo que se anula en el simplex se anula por homogeneidad en todo el ortante positivo. La elección $z=G^{-1}V$ certifica $E_k(f)\ge V^\top G^{-1}V/k!$. Los grados usados son 24, 16 y 12 para $k=3,4,5$ respectivamente. No hace falta una estimación del error de aproximación polinómica para esta desigualdad unilateral.

### Integrales exactas

Sea $r=k+d$. Para dos exponentes $e,a$ de grado d, la integral de Dirichlet da
$$\int_{\Delta_k} W x^e x^a\,dx=\frac{\prod_{i=1}^k(e_i+a_i+1)!}{(2r-1)!}.$$
Para calcular V basta una integral por subconjunto U y un representante de cada órbita, por simetría de $H_f$. Poner $s=\sum_{i\in U}(e_i+1)$. Para $0<s<r$, la integral de $x^e f(\sum_{i\in U}x_i)$ es
$$\frac{\prod_i e_i!}{(s-1)!(r-s-1)!}
\int_0^{1/4} u^{s-1}(1-u)^{r-s-1}f(u)\,du.$$
Se obtiene fijando la suma u de las coordenadas de U y escalando los dos simplex restantes por u y $1-u$. Expandir la potencia de $1-u$ y usar
$$\int_0^{1/4}u^{a-1}(1-4u)^jdu=4^{-a}\frac{(a-1)!\,j!}{(a+j)!}.$$
El subconjunto vacío aporta $\prod e_i!/(r-1)!$ y el total aporta cero. Incorporar el signo $(-1)^{|U|}$ a cada contribución da el valor para el monomio. Multiplicar por el tamaño de la órbita da $V_e$.

## 3. Certificado reproducible

En esta carpeta ejecutar

~~~powershell
python -I -B certificado_34.py
~~~

La versión usada fue Python 3.15.2, sin bibliotecas externas. La salida está en registro_34.txt. El script usa enteros y fracciones exactas. Guarda $G'=(2r-1)!G$ y $V'=s_0V$ donde $s_0$ es el mínimo común múltiplo de los denominadores de V. La eliminación de Bareiss comprueba las divisiones exactas y los pivotes positivos. Al final se comprueba directamente la igualdad entera $G'z=\det(G')V'$ para cada vector obtenido por sustitución. La cota registrada es
$$\frac{(2r-1)!}{k!s_0^2}\frac{(V')^\top z}{\det(G')}.$$
Todas las cifras de energía se redondean hacia abajo y las de las diferencias $\tau$ hacia arriba. Los perfiles se parametrizan en PERFILES con una tupla $(a_1,\ldots,a_m)$ por fila. La base del polinomio siempre es $t=(1-4x)_+$. Las comprobaciones de umbrales al final del programa corresponden a los tres perfiles originales.
