# Goldbach fuerte · fórmula de conteo y cotas del 21 de diciembre de 2026

**La conjetura sigue abierta.** La [fórmula exacta](FORMULA.md) cuenta las parejas de primos sin repetir el orden. Su positividad para todo par sigue pendiente. El [programa](formula_goldbach.py) comprobó los 499 999 pares de 4 a 1 000 000. El [registro](formula_1000000.txt) incluye 5 099 contrastes con recuentos directos.

La [nota de retención](Retencion.md) desarrolla las cotas de trabajo más recientes. Los valores del cuadro se refieren a límites sobre todos los enteros pares, con las definiciones de cada manuscrito. Cada hipótesis de la última columna sería suficiente para los pares grandes. Ninguna se ha probado.

| Suma | Cota propuesta | Hipótesis pendiente |
|---|---|---|
| [Seis factores](Seis.md) | $\liminf(D_6-G)/M\ge7.76836$ | $\liminf D_6/M\ge11.294$ |
| [Siete factores](Compuestos_25.md) | $\liminf(D_{23,7}-G)/M\ge12.34721$ | $\liminf D_{23,7}/M\ge14.167$ |

Las pruebas dependen de [Fase](Fase.md), [la cota bilateral](Formula_bilateral.md), [el mayorante de raíz](Mayorante_raiz.md) y [las energías](Energia34.md). Se puede consultar también la [fórmula por momentos](Formula_auxiliar.md). Los certificados verifican las constantes. La revisión independiente de todas las estimaciones analíticas sigue pendiente.

## Reproducción local

Con Python 3.10 o posterior, desde este directorio y sin paquetes externos, ejecutar

~~~shell
python -I -B formula_goldbach.py 1000000
python -I -B certificado_fase.py
python -I -B certificado_34.py
python -I -B certificado_retencion.py
~~~

El [registro de retención](registro_retencion.txt) incluye las estimaciones anteriores como control. Las cifras de la sección histórica reflejan la etapa del 20 de diciembre.

---

## Antecedentes de la segunda etapa del 20 de diciembre de 2026

**Resultado parcial.** La prueba para todos los pares sigue pendiente. Se ha pasado de una cola cualitativa de capas a criterios suficientes con recuentos especificados. La ruta más corta para revisar es [H-A] de Compuestos_25.md. La de menor número de factores entre las que sólo cuentan compuestos es [H-B].

## Lectura y dependencias

1. [Reduccion_23.md](Reduccion_23.md) demuestra la cota inferior asintótica propuesta de 3.572302 para $(G+C_2+C_3)/M$. G cuenta sólo pares de primos. Los otros dos términos cuentan un primo frente a dos o tres factores distintos con pesos explícitos. Usa [Transferencia.md](Transferencia.md), la estimación marcada de [Auditoria_independiente.md](Auditoria_independiente.md) y los momentos de [Informe.md](Informe.md). El coste obtenido para la parte positiva de capas altas es una **cota superior**, no una medición de su valor real.
2. [Compuestos_25.md](Compuestos_25.md) da dos criterios de suma positiva sin ninguna representación primo–primo en los recuentos de entrada. [H-A] se puede verificar en el manuscrito sin usar la constante 3.572302. [H-B] sí la usa, junto con la transferencia y el control de factores pequeños de [Casi_todos_23.md](Casi_todos_23.md), apartado 1. La energía de la medida de referencia sigue el formalismo de [Dualidad.md](Dualidad.md).
3. [Casi_todos_23.md](Casi_todos_23.md) proporciona argumentos de arcos mayores y menores para los tres criterios fuera de conjuntos excepcionales. Para cualquier A fijo el número de posibles excepciones en $[Y,2Y]$ es $O_A(Y/\log^A Y)$ para las tolerancias fijadas. El exponente no puede hacerse depender de Y sin controlar la constante. El obstáculo de la ruta unilateral se localiza en la estimación de un único coeficiente de Fourier con signo, $E^+(N)\le0.44M$ para cada N grande.
4. [Dualidad.md](Dualidad.md) prueba por qué la información de niveles parciales y las colas absolutas no bastan. [Semiumbral.md](Semiumbral.md) y [Via_independiente.md](Via_independiente.md) son vías auxiliares redactadas por otros agentes. Sus pruebas de momentos para el corte en la raíz cuadrada requieren revisión aparte y no se utilizan en las tres notas principales.

Manuscritos para revisión. Los certificados verifican cálculos concretos. Falta una revisión integral de las demostraciones analíticas y no hay una prueba de Goldbach para todos los pares.

## Reproducción

Desde esta carpeta con Python 3, biblioteca estándar, sin servicios externos, ejecutar

~~~powershell
python -I -B certificado_23.py
python -I -B certificado_25.py
python -I -B prueba_23.py
python -I -B prueba_25.py
~~~

Los archivos certificado usan fracciones exactas, con sus salidas en registro_23.txt y registro_25.txt. El primero acota series, potencias y constantes de la cola, y el segundo comprueba energías, márgenes y cuatro identidades de malla para cinco tamaños. No certifican por software las pruebas analíticas de distribución.

Los archivos prueba vuelven a escribir los CSV respectivos. Se usó Python 3.15.2. En prueba_23.py las comprobaciones de signos sobre la malla de 48 unidades son enteras. Los recuentos de enteros en ambos ensayos usan logaritmos en doble precisión. Para M se trunca el producto de primos impares en un millón, incorporando todos los factores correctores de N. La cola del producto absoluto se controla por el producto telescópico sobre todos los enteros posteriores a un millón, con error relativo a lo sumo $1/(10^6-1)$.

## Lo que muestran los ensayos [E]

- En [experimento_23.txt](experimento_23.txt) se comprobaron 61 903 perfiles no decrecientes de 1 a 11 factores. En siete factores aparecen ambos signos, lo que impide extender el descarte por signo del caso de cinco.
- En [muestras_23.csv](muestras_23.csv), 47 pares entre 10 000 y 10 000 000, el mayor $C/M$ fue aproximadamente 2.493. El mayor $(G+C)/M$ fue aproximadamente 3.481, todavía por debajo de 3.572302. La cota de límite inferior no se afirma para estos tamaños. En las columnas P se sustituye $w_3$ por su mayorante $18xyz$ y se conserva $w_2$. P_distintos usa factores distintos y P_todos añade repeticiones ponderadas por el inverso del producto de los factoriales de las multiplicidades.
- En [muestras_25.csv](muestras_25.csv) se evaluaron 11 pares de control. Los máximos observados de $D_{55}/M$ y $D_{23,7}/M$ fueron 11.287 y 7.629 aproximadamente. **No alcanzan** los umbrales asintóticos propuestos. En estas escalas los factores repetidos y los primos divisores de N pueden distorsionar los recuentos. No extrapolar los datos.

## Referencias y alcance

Se utilizan la criba cuadrática de Selberg, Siegel–Walfisz, Bombieri–Vinogradov y estimaciones clásicas de los primos, con referencias en Transferencia.md y Revision.md. Se contrastó el [teorema 3.2 de Liu, Park y Song](https://link.springer.com/article/10.1007/s40993-017-0089-3). Transferencia.md presenta el argumento que se necesita para las cajas, incluido el tratamiento de las repeticiones. Los resultados para [desplazamientos fijos de Hughes](https://arxiv.org/abs/2612.15815) o [Lichtman](https://arxiv.org/abs/2611.28392) no se usan para la reflexión de N variable. La [propuesta de prueba retirada](https://arxiv.org/abs/2611.09007) no se usa como evidencia. No hay umbral efectivo que conecte las estimaciones con una verificación finita.

