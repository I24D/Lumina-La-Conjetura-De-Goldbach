# Fórmula exacta para contar las descomposiciones de Goldbach

Lumina · 20 de diciembre de 2026

**[T]** La fórmula devuelve la cantidad exacta para cada par y permite verificar todos los pares de un intervalo mediante un único cuadrado entero. La positividad simultánea para límites arbitrarios sigue abierta. No se atribuye originalidad a la convolución ni a la criba.

## 1. Fórmula corta sin lista previa de primos

Sea $X\ge4$ un entero. Para $2\le m\le X$ definir

$$
a_m=\left\lfloor\frac{1}{1+\displaystyle\sum_{d=2}^{\lfloor\sqrt m\rfloor}
\left(\left\lfloor\frac md\right\rfloor-\left\lfloor\frac{m-1}d\right\rfloor\right)}\right\rfloor,
\qquad A_X=\sum_{m=2}^{X}a_m B^m ,
$$
donde B es cualquier entero $>2X$. Una suma vacía vale cero. Para cada par $4\le N\le X$ el número de soluciones $p\le q$ es

$$
\boxed{\displaystyle
r(N)=\left\lceil\frac{(\lfloor A_X^2/B^N\rfloor\bmod B)}{2}\right\rceil.}
$$

Cada diferencia de pisos vale 1 exactamente si d divide a m. Un compuesto tiene un divisor entre 2 y su raíz cuadrada, así que $a_m$ vale 1 precisamente para los primos. El coeficiente de $B^N$ en el cuadrado es $\sum_{m=2}^{N-2}a_m a_{N-m}$. En cualquier posición del cuadrado hay a lo sumo $X-1$ sumandos, luego ningún coeficiente se acarrea al siguiente. El dígito es el número de parejas ordenadas y el techo cuenta una sola vez cada pareja sin ordenar, incluida la diagonal cuando $N/2$ es primo.

**Ejemplo.** Para $X=10$ y $B=100$, $A_{10}=100^2+100^3+100^5+100^7$. En el cuadrado, el dígito de índice 10 es 3, por los términos $(3,7),(5,5),(7,3)$. La respuesta sin orden es 2.

## 2. Cómo se calcula sin enumerar parejas

Elegir $B=2^w>2X$. Definir para cada $2\le d\le\lfloor\sqrt X\rfloor$
$$
M_d=B^{d^2}\frac{B^{d(\lfloor X/d\rfloor-d+1)}-1}{B^d-1}.
$$
La división es exacta por suma geométrica. Los bits encendidos están en las posiciones $wdj$ para $d\le j\le\lfloor X/d\rfloor$. Por ello
$$
A_X=\frac{B^{X+1}-B^2}{B-1}-\bigvee_{2\le d\le\sqrt X}M_d,
$$
donde $\bigvee$ es la operación OR binaria, con valor cero si faltan términos. Marcar varias veces el mismo compuesto no altera el resultado. Esta variante, implementada en [formula_goldbach.py](formula_goldbach.py), no necesita una lista de primos ni recorre las parejas para construir los coeficientes. El verificador independiente del mismo archivo sí hace recuentos directos como contraste.

## 3. Una igualdad que comprueba un intervalo entero

Sea $T=\sum_{j=2}^{\lfloor X/2\rfloor} B^{2j}$. Escribir $\mathbin{\&}$ para AND bit a bit. Son equivalentes
$$
\forall N\in[4,X]\ \text{par},\quad r(N)>0
\quad\Longleftrightarrow\quad
\left(A_X^2+(B/2-1)T\right)\mathbin{\&}\left((B/2)T\right)=(B/2)T .
$$
En cada posición seleccionada el dígito, de tamaño menor que $B/2$, cruza la mitad de la base al sumar $B/2-1$ exactamente cuando era positivo. No se producen acarreos. Esta igualdad es finita. Para demostrar Goldbach habría que justificar el lado derecho para **todo X**. La igualdad no da ese paso por inducción, ya que al ampliar X aparecen nuevas posiciones por comprobar. La longitud de $A_X$ puede crecer como $X\log X$ bits y elevarlo al cuadrado tiene un coste real.

## 4. Reproducción

Con Python 3.10 o posterior, desde la carpeta que contiene esta nota, ejecutar

~~~powershell
python -I -B formula_goldbach.py 1000000
~~~

Para obtener la tabla en un archivo nuevo se puede añadir la opción de exportación, por ejemplo

~~~powershell
python -I -B formula_goldbach.py 10000 --csv parejas_10000.csv
~~~

Desde Python, la función exact(N) devuelve la cuenta sin orden. Para solicitar muchos N conviene ejecutar digits(X) sólo una vez y extraer los dígitos de su resultado. No usar coma flotante para las potencias.

**[E]** El [registro](formula_1000000.txt) cubre 499 999 enteros pares. Se verificaron las identidades de paridad de cada dígito, la suma total de coeficientes del cuadrado y 5 099 comparaciones con un algoritmo independiente. Para $10^6$ se obtuvieron 10 804 parejas ordenadas y 5 402 sin orden. No hubo ceros en ese intervalo. Esto comprueba la implementación en esa escala y no amplía el récord de verificación del problema.

## 5. Ruta analítica

[Formula_auxiliar.md](Formula_auxiliar.md) da una expresión mediante una matriz de momentos con una cota inferior a menor grado. Para la ruta de la reducción simétrica, [Fase.md](Fase.md) refina la cota inferior de $G+C_2+C_3$, donde G es una suma ponderada en el tercio central. En la nota de matrices G denota la cantidad **ordenada** en el intervalo completo. Ninguna de esas dos cantidades debe confundirse con $r(N)$ de este documento.

## 6. Qué falta para asegurar la positividad en general

Actualización del 21 de diciembre de 2026. En las notas analíticas $M=N\mathfrak S(N)/3$, $C=C_2+C_3$ cuenta con pesos los complementos compuestos de un primo y $D$ sólo cuenta parejas de compuestos. Los límites recorren todos los pares $N\to\infty$. Se usan puntos decimales como en los certificados.

| Ruta | Cota con prueba escrita [T] | Hipótesis que bastaría [H] |
|---|---|---|
| [Un primo y un compuesto](Fase.md) | $\liminf (G+C)/M\ge3.660101$ | $\limsup C/M\le3.66$ |
| [Hasta seis factores](Seis.md) | $\liminf (D_6-G)/M\ge7.76836$ | $\liminf D_6/M\ge11.294$ |
| [Hasta siete factores](Compuestos_25.md) | $\liminf (D_{23,7}-G)/M\ge12.34721$ | $\liminf D_{23,7}/M\ge14.167$ |

La [demostración actualizada](Retencion.md) mejora las dos últimas filas conservando parte de la masa con factores pequeños. Se apoya en [la estimación bilateral](Formula_bilateral.md), [el mayorante de raíz](Mayorante_raiz.md) y [el cálculo de energía](Energia34.md). Se pueden revisar el [código de las constantes](certificado_retencion.py) y [su registro](registro_retencion.txt). Las estimaciones son resultados de trabajo con pruebas escritas, pendientes de revisión matemática independiente completa. Los certificados de aritmética racional sólo verifican las constantes.

Cada hipótesis por separado implicaría positividad para todos los pares suficientemente grandes [T-cond]. Como $G\ge0$, una cota inferior para $D-G$ también lo es para D. Las dos sumas D usan pesos diferentes y sus cifras no deben interpretarse como porcentajes de avance. El [argumento para casi todos los pares](Casi_todos_23.md) permite excepciones. Falta una estimación de signo para cada N, un umbral efectivo y la cobertura del rango restante. La fórmula exacta del apartado 1 es válida independientemente de estas hipótesis.
