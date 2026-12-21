# Conservar parte del peso cuando hay uno o dos factores pequeños

21 de diciembre de 2026 · Lumina / Codex · manuscrito para revisión

## 1. Resultado y alcance

Se mantienen exactamente $D_6$ de [Seis.md](Seis.md), $D_{23,7}$ de [Compuestos_25.md](Compuestos_25.md) y $G,C=C_2+C_3,M=N\mathfrak S(N)/3$ de [Reduccion_23.md](Reduccion_23.md). Los límites se toman sobre todos los pares $N\to\infty$. $G$ pesa con $\log n\log(N-n)$ las parejas de primos del tercio central.

**[T] Cotas propuestas con prueba.** Se obtiene
$$
\liminf (D_6-G)/M\ge7.76836,\qquad
\liminf (D_{23,7}-G)/M\ge12.34721.
$$
Como $G\ge0$ también se obtienen las mismas cotas inferiores para $D/M$. En sentido contrario se obtiene
$$\limsup(C+D_6)/M<14.953167,\qquad
\limsup(C+D_{23,7})/M<17.826952.$$

**[T-cond]** Por [Fase.md](Fase.md), basta una cualquiera de las siguientes hipótesis **[H] pendientes**
$$
\liminf D_6/M\ge11.294\qquad\text{o}\qquad
\liminf D_{23,7}/M\ge14.167 .
$$
El margen resultante para $\liminf G/M$ sería al menos $.000934$ o $.000149$, respectivamente. No se deduce la hipótesis de las primeras dos cotas. Tampoco hay aquí umbral efectivo. El certificado numérico comprueba los cálculos de constantes y depende de las demostraciones analíticas de la carpeta.

## 2. Identidades de partida

Se utiliza $[A,B]=\sum_{n\in J}A(n)B(N-n)$, $J=(N/3,2N/3)$ y $L=\log N$. En el lado n se escribe $A_i=L w_i$ sobre el producto de i primos distintos con exponentes locales de mínimo $\ge\eta$ y cero fuera. Se escriben $d\alpha_i=w_i\,d\mu_i$ y $I_i=\int_{\min x\ge\eta}d\alpha_i$. En el lado $q=N-n$ se usa el cuadrado de Selberg $F_f$ y su energía $T_f$ de Compuestos_25.md. Denotar por $\mathcal B$ los q compuestos que no pertenecen a las clases buenas, de 2 a j primos distintos de exponentes $\ge\eta$. Usar
$$\tau\ \ge\ T_f-1-\sum_{k=2}^j E_k(f,\eta).$$

Las filas fijan los parámetros. La última cubre **juntas** las dos clases en n. Se descarta la clase $(2,5)$ sólo para la cota inferior.

| Suma | i | f | j | $\eta$ | $T_f$ | $\tau$ | $\lambda$ | $r$ | $z$ |
|---|---|---|---|---|---|---|---|---|---|
| $D_6$ | 2 | b | 4 | $.000001$ | $151/30$ | $.05036$ | $.159$ | $.43$ | — |
| $D_6$ | 3 | c | 3 | $.000001$ | $13/3$ | $.30894$ | $.054$ | $.37$ | $.417$ |
| $D_{23,7}$ | 2 y 3 | h | 4 | $.0001$ | $5.7$ | $.08546$ | $.030$ | $.43$ | $.485$ |

Para las dos primeras pérdidas se suma $81\eta+48^2\eta^2$ a las cotas de [Energia34.md](Energia34.md) por Seis.md §3. Para la tercera se suma $576\eta^2$ por Compuestos_25.md §4.

Por (2) de Compuestos_25.md, la suma $[A_i,F_f]/M$ tiene valor límite $T_f I_i$ en el sentido de aproximación indicado abajo. Retirando los q primos se paga, sumadas las clases, a lo sumo $C/M+o(1)$. El resto fuera de D sólo cuesta los q de $\mathcal B$. Para cada fila se acotará este último coste mediante tres herramientas.

1. Por (1) de [Mayorante_raiz.md](Mayorante_raiz.md), el coste con el cuadrado $F_g$ sobre n es a lo sumo $\tau T_g$ en el límite.
2. Para una fracción no negativa acotada del peso $A_i$, con único factor dominante en n y suma de los demás exponentes $s\le z_0<1/2$, el coste se acota integrando esa fracción contra $\tau K(s)d\alpha_i$, donde $K(s)=2+1/(1/2-s)$. Es (3) de [Formula_bilateral.md](Formula_bilateral.md). La prueba con supremos en rectángulos admite una fracción continua a trozos con fronteras de medida nula.
3. En cualquier zona se puede contar todo q con el mismo cuadrado. Por (2) de Compuestos_25.md se paga entonces $T_f$ por la integral de la fracción contra $d\alpha_i$.

En todas las aplicaciones se usan primero aproximaciones suaves de f y g de valor inicial 1 y soporte positivo estrictamente anterior a $1/4$. Los límites en N se toman con estas funciones fijas. Después se pasa a los perfiles de la tabla y al g siguiente, con convergencia uniforme y de las derivadas en $L^2$ por la construcción de Mayorante_raiz.md §2. Las energías de las clases fijas recortadas convergen por compacidad. Para justificar la mayoración en n, el efecto de sustituir $H_g^2$ por la versión suave con escala L en cada clase retenida es $O(\delta)+o(1)$ si el error uniforme es $\delta$, porque hay a lo sumo ocho divisores. Tras multiplicar por $L F_f$ la suma normalizada de ese error es $O_\eta(\delta)+o(1)$ por (2) con peso de perfil 1. Así no se requiere una desigualdad estricta ni se aplica distribución al nivel límite. Los cambios de logaritmos en las clases buenas tienen el mismo control que en Compuestos_25.md §3.

## 3. Mayoración con pérdida variable

Sea $u(t)=1-g(t)$ definido por
$$
u(t)=
\begin{cases}
2\sqrt\lambda\,v(1+r-rv),\quad v=t/\lambda,& 0\le t\le\lambda,\\
\min(2\sqrt t,1),&t>\lambda.
\end{cases}
$$
Entonces $T_g=4+4r^2/3+\log(1/(4\lambda))$ al integrar el cuadrado de la derivada. Poner $\psi(v)=v(1+r-rv)^2$ en $[0,1]$. Crece de 0 a 1 porque su derivada es $(1+r-rv)(1+r-3rv)\ge0$. Escribir $x$ para la coordenada menor. Si $x\ge\lambda$, $H_g^2\ge w_i$ por Mayorante_raiz.md §1.

En lo que sigue $x<\lambda$. Para dos factores $H_g^2=u(x)^2=4x\psi(x/\lambda)\ge w_2\psi(x/\lambda)$. Para tres, sea y la segunda coordenada. El mayor exponente es al menos $1/3$, por lo que
$$H_g=u(x)+u(y)-u(x+y),\qquad w_3\le8xy.$$
Si $y\ge1/4$, $H_g=u(x)$ y basta $y\le1/2$. Si $\lambda\le y<1/4$, se tiene $u(x+y)-u(y)\le x/\sqrt y$ y $u(x)\ge2x/\sqrt\lambda$. Por tanto
$$H_g\ge u(x)(1-\sqrt\lambda/(2\sqrt y))\ge u(x)\sqrt{2y}.$$
En efecto $1/\sqrt y-\sqrt\lambda/(2y)$ decrece en ese intervalo y en $1/4$ vale $2-2\sqrt\lambda\ge3/2$ porque las filas de triples tienen $\lambda\le1/16$. Esto da de nuevo $H_g^2\ge w_3\psi(x/\lambda)$.

**Dos pequeñas.** Para $x\le y<\lambda$ vale
$$H_g\ge 4r_0xy/\lambda^{3/2},\qquad r_0=.29.$$
Con $a_1=x/\lambda,\ a_2=y/\lambda,\ v=a_1+a_2$, la extensión cuadrática de u daría exactamente $4rxy/\lambda^{3/2}$. Cuando $1<v\le2$ el exceso de la raíz sobre esa extensión, en unidades $2\sqrt\lambda$, es
$$
\sqrt v-v(1+r-rv)
=v(v-1)\left(r-\frac1{\sqrt v(1+\sqrt v)}\right)
\le 2a_1a_2(r-r_0).
$$
Aquí $v-1\le a_1a_2$, $r\ge r_0$ y $1/(2+\sqrt2)>r_0$. El exceso se resta al calcular $H_g$, lo que prueba la cota. Definir
$$
a=\lambda^2(1+r)^2/(2r_0^2)\le\lambda.
$$
Como $\psi(x/\lambda)\le (1+r)^2 x/\lambda$, se obtiene $H_g^2/w_3\ge\psi(x/\lambda)y/a$ en esta zona. Por consiguiente el déficit relativo frente a $w_3$ queda cubierto, para todo $x<\lambda$, por
$$
1-\psi(x/\lambda)+\psi(x/\lambda)(1-y/a)_+ .
$$
El segundo sumando tiene soporte en $x\le y<a$. No se carga dos veces el déficit entero.

## 4. Integración de las pérdidas

Escribir $V=\int_0^1(1-\psi(v))dv$, $U=\int_0^1 v(1-\psi(v))dv$. Además del coste único $\tau T_g$ de cada fila se suman los siguientes costes según sus sectores.

**Sector 2.** La densidad ordenada es $4\,dx$ y $s=x$. Como $K(x)=4+4x/(1-2x)$, la segunda herramienta da el coste
$$B_2=4\tau\left(4\lambda V+\frac{4\lambda^2U}{1-2\lambda}\right).$$

**Sector 3.** Con $s=x+y$ se tiene $d\alpha_3\le 8\,dx\,ds/(1-s)$ en $2x\le s\le(1+x)/2$. Para $1-\psi$ usar la segunda herramienta hasta z y la tercera después. Se cumple $2\lambda<z<1/2$. La integral interior, sin el 8, se acota por
$$
\tau\int_{2x}^z\frac{K(s)}{1-s}ds+T_f\int_z^{(1+x)/2}\frac{ds}{1-s}
\le B_0+\left(\frac{T_f}{1-\lambda}-8\tau\right)x,
$$
$$
B_0=2\tau\log\frac1{1-2z}+T_f\log(2(1-z)).
$$
En efecto $K(s)/(1-s)=2/(1/2-s)$, $\log(1-4x)\le-4x$ y $-\log(1-x)\le x/(1-\lambda)$. Para el segundo déficit usar $s\le2a$ y la segunda herramienta. Se integra $x(1-y/a)$ en $0\le x\le y\le a$ con resultado $a^3/24$. Así el coste añadido de los triples es a lo sumo
$$
B_3=8\left[B_0\lambda V+\left(\frac{T_f}{1-\lambda}-8\tau\right)\lambda^2U
+\frac{\tau K(2a)(1+r)^2a^3}{24\lambda(1-2a)}\right].
$$
Aquí se amplían las regiones de déficit hasta $x=0$ sólo en las integrales de cotas no negativas. La transferencia usa siempre el corte fijo $\eta$.

Para cada fila la contribución inferior a $(D+C)/M$ es por tanto
$$
T_f\sum_{i\ {\rm de\ la\ fila}} I_i-\tau T_g-\sum_{i\ {\rm de\ la\ fila}} B_i .
$$
Usar $I_2=2-4\eta$, $I_3\ge4\log2-\pi^2/6-8\eta\log2$ por Mayorante_raiz.md §2. Las dos filas de seis factores aportan conjuntamente más de $9.78362632+2.83528298$. La última aporta más de $17.19775088$. Restar $\limsup(G+C)/M\le4.85054$ por Formula_bilateral.md §4 da las dos cotas anunciadas.

## 5. Reducir también el umbral suficiente

Sea $m_2=2$ y $m_3=4\log2-\pi^2/6$. En la cota superior de $C+D$, la masa con $\min x<\eta$ que se debe reponer en $C_i$ cuesta como máximo $4(m_i-I_i)$ en el límite por Transferencia.md y Casi_todos_23.md §1, tal como en Compuestos_25.md §3. En la parte retenida se usa $[A_i,F_f]$. Esta vez se incluye también $(2,5)$ en D cuando corresponde. Por tanto
$$
\limsup(C+D)/M\le\sum_{i=2,3}\big(T_{f_i}m_i-(T_{f_i}-4)(m_i-I_i)\big).
$$
Conservar el descuento exacto para $i=2$ y descartar el de $i=3$, que es no negativo. Esto prueba las cotas superiores del encabezado. La implicación condicional se sigue al restarlas de $\liminf(G+C)/M\ge3.660101$ y añadir la hipótesis correspondiente. El argumento no intercambia límite superior e inferior.

## 6. Reproducibilidad y límite del método

[certificado_retencion.py](certificado_retencion.py) usa fracciones exactas, ejecuta a su vez certificado_raiz.py y encierra los logaritmos con series de resto explícito. Ver [registro_retencion.txt](registro_retencion.txt). Las entradas de energía y de fase se justifican por separado en [Energia34.md](Energia34.md) y [Fase.md](Fase.md). Ningún certificado de constantes valida automáticamente los argumentos de distribución.

**[F]** Sería falso que las identidades de tipo I y la positividad por sí solas obligaran a estos umbrales en el modelo de [Dualidad.md](Dualidad.md). Para $D_6$ la cota allí con paridad opuesta es $2(T_b-2)+m_3 T_c<10.96$. Para $D_{23,7}$ la análoga es $2(5.7-2)+5.7m_3<13.83$. Ambas son menores que los nuevos umbrales. Es un obstáculo para esos argumentos, no un contraejemplo aritmético.

**[H] Siguiente cuestión.** En la ruta de seis factores, separar $D_6$ según la paridad de $i+j$. En la parte par quedan sólo $(2,2),(2,4),(3,3)$. Si $D^{\rm impar}$ es la otra parte, el déficit que se debe cubrir es $(11.294 M-D^{\rm impar})_+$, salvo $o(M)$. Una estimación útil tendría que distinguir la masa real de esas tres clases de la del modelo de paridad opuesta para cada N. El cálculo de energías por separado no realiza esa distinción.
