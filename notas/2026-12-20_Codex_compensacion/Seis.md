# Criterio suficiente con cinco tipos de pares de compuestos y seis factores en total

Continuación de Compuestos_25.md y Fase.md · Lumina / Codex

## 1. Fórmula [T-cond]

N par, $J=(N/3,2N/3)$, $q=N-n$, $M=N\mathfrak S(N)/3$. Aquí $G$ es la suma de $\log n\log q$ sobre ambos sumandos primos en J. Fijar $\epsilon=10^{-6}$ y usar clases de productos de primos distintos con cada exponente local al menos $\epsilon$. Los perfiles x de n e y de q se definen en sus respectivas escalas locales. Escribir
$$v(t)=(1-4t)_+,\quad b(t)=\frac{v(t)+2v(t)^2+v(t)^3}4,\quad c(t)=\frac{v(t)+v(t)^2}2,$$
$$H_a(y)=\sum_{U\subseteq[j]}(-1)^{|U|}a\left(\sum_{i\in U}y_i\right).$$

Denotar por $D_6(N)$ la suma, para $n\in J$, del peso
$$\log n\log q\ w_i(x) H_{a_i}(y)^2,\qquad a_2=b,\quad a_3=c,$$
sobre las clases $(i,j)$ de números de factores de n y q siguientes
$$(2,2),\quad(2,3),\quad(2,4),\quad(3,2),\quad(3,3).$$
Aquí $w_2(x,y)=4xy$, $w_3(x,y,z)=8xy$ si $x\le y\le z$ y $z\ge1/2$, y $w_3=2-4(x^2+y^2+z^2)$ en otro caso con el mismo orden. Se cuenta cada n una sola vez. Los sumandos son no negativos y no contienen una pareja de primos como caso particular.

**[H] Pendiente.** Bastaría probar
$$\boxed{\liminf_{2\mid N,\,N\to\infty} D_6(N)/M\ \ge 11.30.}$$
Esta cota se refiere a D₆. No se debe comparar con las constantes de $D_{23,7}$ como si los pesos y los cortes fueran iguales.

## 2. Prueba de suficiencia

Sean $A_i$ los pesos de n del apartado 3 de Compuestos_25.md con el nuevo corte $\epsilon$. Aplicar su identidad (2) a cada lado i con su propio perfil suavizado en q. En $[A_i,F_{a_i}]$ separar la contribución de q primo y retirar sólo la masa no negativa de las clases de q incluidas aquí. En particular las clases descartadas pueden ser arbitrariamente numerosas. En el límite se usa $T_b=\int b'^2=151/30$ y $T_c=\int c'^2=13/3$. Para justificar el límite, aproximar b y c por perfiles suaves de soporte positivo estrictamente anterior a $1/4$, con valor 1 en cero y convergencia uniforme y de sus derivadas en $L^2$, como en Mayorante_raiz.md. En el dominio retenido sólo hay un número acotado de divisores y la criba superior para números rugosos permite el paso al límite en esas sumas. No se toma el límite de las clases omitidas.

Por la cota superior de cajas de Transferencia.md y el control de factores diminutos de Casi_todos_23.md §1, para $C=C_2+C_3$ la parte excluida en n cuesta a lo sumo $4(4+8\log 2)\epsilon M+o(M)$ en límite superior. Se usa la integración de los pesos del apartado 2 de Mayorante_raiz.md. Por tanto
$$\limsup\frac{C+D_6}{M}\le
2T_b+(4\log 2-\pi^2/6)T_c+4(4+8\log 2)\epsilon <14.953209.$$
Por Fase.md se tiene $\liminf(G+C)/M\ge3.660101$. Restar ambas sumas demuestra
$$\liminf\frac{G-D_6}{M}\ \ge -11.293108.$$
Así la hipótesis del apartado 1 implicaría $\liminf G/M\ge.006892>0$. Este paso no resuelve el rango finito y no prueba la hipótesis.

## 3. Control de pérdidas en el modelo de perfiles [T]

Sea $E_j(a,\epsilon)=\int_{\min y_i\ge\epsilon}H_a^2\,d\mu_j$, medida de Transferencia.md. La proyección polinomial de Energia34.md da, antes de cortar las franjas,
$$T_b-1-\sum_{j=2}^4 E_j(b,0)\le.0502780376,\qquad
T_c-1-\sum_{j=2}^3 E_j(c,0)\le.3088580548.$$
Para marcar una coordenada pequeña $s=j/m$ en la malla de Compuestos_25.md se usa la sucesión de diferencias de a con desplazamiento s. El coste de una marca, incluida su multiplicidad $m/(j(m-j))$, es a lo sumo
$$\frac1j\int_0^{1-s}|a'(t)-a'(t+s)|^2dt.$$
En efecto la identidad de energía sobre las partes restantes da $(m-j)$ por la suma de los cuadrados de primeras diferencias. En cada intervalo de longitud $1/m$ el cuadrado es a lo sumo $1/m$ por la integral del cuadrado de la derivada. La cota resulta tras multiplicar por la multiplicidad. Las derivadas de los dos perfiles tienen módulo $\le9$, son no positivas y tienen constante Lipschitz $\le48$ a cada lado de $1/4$. El intervalo que cruza el salto tiene longitud a lo sumo s. Resulta una cota de $81s+48^2s^2$ para la integral. Sumando sobre las marcas $1\le j\le m\epsilon$, y después tomando límite, se pierde a lo sumo $81\epsilon+48^2\epsilon^2$. El argumento vale también para el perfil lineal a trozos en la bisagra sin invocar continuidad de la derivada.

En el producto independiente el valor de referencia de $D_6/M$ es por tanto mayor que
$$(2-4\epsilon)(151/30-1-.051)+(4\log2-\pi^2/6-8\epsilon\log2)(13/3-1-.31)>11.373.$$
Las cifras se verifican con certificado_raiz.py junto a certificado_34.py. Esto deja margen para plantear la cota, pero no autoriza a sustituir por la medida independiente los perfiles aritméticos que suman un N dado. La prueba de Casi_todos_23.md §5 vale sin cambios de fondo para estos cinco tipos, ya que los perfiles son Lipschitz y el corte es fijo. Da la cota pedida salvo $O_A(Y/\log^A Y)$ posibles excepciones en $[Y,2Y]$.

## 4. Qué puede garantizarse para cada N antes de resolver el signo

El argumento de Mayorante_raiz.md admite usar separadamente $\lambda_2=.0025$ y $\lambda_3=.012$ en los dos términos. Se restan las energías malas de cada uno por su propia identidad de densidad, con pérdidas $\tau_b=.051$ y $\tau_c=.31$ del apartado anterior. Al sumar, las contribuciones de q primo sobre los dos sectores se acotan conjuntamente por C, pues los sectores son disjuntos. La cota superior de Formula_bilateral.md para $G+C$ da
$$
\liminf \frac{D_6-G}{M}\ge
T_b(2-4\lambda_2)+T_c(4\log2-\pi^2/6-8\lambda_3\log2)
-4.85054-\sum_{i=2,3}\tau_{a_i}\big(4+\log(1/(4\lambda_i))\big)>7.143.
$$
Queda una separación real entre lo demostrado y lo requerido. En el modelo de paridad opuesta de Dualidad.md incluso sin restricciones de capas el valor de la suma es a lo sumo
$$2(T_b-2)+(4\log2-\pi^2/6)T_c<11.30.$$
Para n de capa 2 se permite sólo q impar en el número de factores, retirando el primo, y en capa 3 sólo q de capa par. Se han usado las masas por paridad del cuadrado de Selberg, $T/2$ en cada una, con densidad doble en las parejas admitidas. Por lo tanto los momentos de tipo I y la positividad por sí solos siguen sin cerrar la desigualdad.
