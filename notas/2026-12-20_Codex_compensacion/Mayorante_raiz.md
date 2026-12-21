# Transferencia por una raíz cuadrada y una cota para cada N grande

Lumina / Codex · continuación de las notas del 20 de diciembre de 2026

**[T]** Con la normalización de Compuestos_25.md y $G$ del tercio central, se obtiene
$$\liminf_{N\to\infty,\ 2\mid N} (D_{23,7}-G)/M \ge 12.116.$$
La estimación se obtiene primero con la pérdida del documento Compuestos_25 y luego con la cota de energía de Energia34.md. La deducción conserva sólo los tipos $(2,2),(2,3),(2,4),(3,2),(3,3),(3,4)$. En particular se puede omitir $(2,5)$ en esta **cota inferior**. Si se cambia la suma en un criterio de suficiencia se debe comprobar también el margen que queda en la referencia.

## 1. Cubrir las capas 2 y 3 con un mismo cuadrado

Fijar $\eta=10^{-4}\le\lambda<.01$. Para $t\ge\lambda$ tomar $g(t)=(1-2\sqrt t)_+$ y en $[0,\lambda]$ interpolar linealmente entre 1 y $1-2\sqrt\lambda$. La energía es
$$T_g=\int |g'|^2=4+\log(1/(4\lambda)).$$
Si un perfil tiene todos los exponentes al menos $\lambda$, sólo se usan los valores originales de g en sus sumas no vacías. Para dos o tres factores afirmamos
$$w_i(x)\le H_g(x)^2,\qquad H_g=\sum_{U}(-1)^{|U|}g\left(\sum_{j\in U}x_j\right).$$

En semiprimos el mínimo x da $H_g^2=\min(4x,1)\ge4x(1-x)$. En triples $x\le y\le z$ siempre $w_3\le8xy$ porque cuando $z<1/2$ el exceso de $8xy$ es $2(1-2z)^2$. Si ningún exponente es menor que $1/4$, $H_g=1$ y $w_3\le1$ por la expresión de las dos ramas (en la rama equilibrada usar $\sum x_i^2\ge1/3$). Si hay sólo uno, $H_g^2=4x$ basta pues $y\le1/2$. En los demás casos poner $a=2\sqrt x,\ b=2\sqrt y$. Entonces $8xy=a^2b^2/2$ y
$$H_g=a+b-\min(1,\sqrt{a^2+b^2}).$$
Si $a^2+b^2\le1$, la diferencia es $2ab/(a+b+\sqrt{a^2+b^2})\ge2ab/(1+\sqrt2)$. Si $a^2+b^2\ge1$, es al menos $\sqrt{1+2ab}-1\ge2ab/(1+\sqrt3)$ dado $ab\le1$. Ambas cotas exceden $ab/\sqrt2$.

## 2. La parte descartada se calcula por diferencia

Escribir $A^\lambda$ para el peso $L w_i$ en las dos capas restringidas al mínimo $\lambda$. Sea $\mathcal B$ el conjunto de compuestos de J que no pertenecen a ninguna clase $\mathcal C_j$, $2\le j\le4$, con el umbral original $\eta$. En el otro lado conservar el perfil h de Compuestos_25.md. Definir
$$\tau=5.7-1-\sum_{j=2}^4 E_j(h,\eta),\qquad
E_j(h,\eta)=\int_{\min x_i\ge\eta} H_h^2\,d\mu_j.$$
Se sabe que $0\le\tau<.15076$. Para dos perfiles suaves f y b con valor inicial 1 y soporte positivo estrictamente anterior a $1/4$, se tiene
$$\frac{[F_b,F_f 1_{\mathcal B}]}M
=T_b\left(T_f-1-\sum_{j=2}^4 E_j(f,\eta)\right)+o(1).\tag{1}$$
En efecto usar $[F_b,F_f]/M=T_b T_f+o(1)$, por la prueba de productos de Euler de Compuestos_25.md con un perfil por lado. Restar $[F_b,P]$ y las tres clases finitas, aplicando su fórmula (2) por reflexión. En los compactos se sustituye $F_f$ por $L H_f(x)^2$ con error uniforme $O_f(1)$ por la escala local. Multiplicado por $F_b$ y sumado, el error es $o(M)$ por la misma fórmula (2) de ese documento con peso de perfil 1. Esta resta evita estimar por separado una infinidad de capas.

Para $\delta>0$, elegir b suave tan cercano a g que $A^\lambda\le(1+\delta) F_b$ en J para N suficientemente grande. En su soporte el mínimo de cada $w_i$ es estrictamente positivo por compacidad y las fórmulas de los pesos. Hay como máximo ocho divisores y $\log n/L\to1$ uniformemente. Fuera del soporte no se requiere dominación estricta. Se puede aproximar g uniformemente y en energía, contrayendo el soporte por una dilatación y convolucionando con densidades suaves de radio más pequeño que la holgura, después de extender linealmente junto a cero y con corte compacto. Normalizar en cero si hace falta. La convergencia de derivadas es en $L^2$, no se presume continua la derivada de g. El mismo procedimiento sirve para h.

De $[A^\lambda,F_f]$ retirar el término primo a costa de $C_2+C_3+o(M)$ y el malo por (1) y la mayoración. El resto, al pasar $f\to h$, está en $D_{23,7}$. Primero se toma el límite en N con perfiles fijos y luego las aproximaciones y $\delta\downarrow0$. La comparación de logaritmos en las capas conservadas sigue de la cota de pares rugosos $O_\eta(M/L^2)$. Resulta
$$\liminf\frac{D_{23,7}+C_2+C_3}M\ge
5.7\int_{\min x_i\ge\lambda}(w_2\,d\mu_2+w_3\,d\mu_3)-\tau\,T_g.$$

La parte omitida de la integral doble es $4\lambda$. En la triple fijar la coordenada mínima $x<\lambda$ y ordenar $x\le y\le z$. El factorial se cancela en el dominio ordenado. Como $w_3\le8xy$, integrar $8/(1-x-y)$ de $x$ a $(1-x)/2$ cuesta a lo sumo $8\log 2$. Se pierde a lo sumo $(4+8\log 2)\lambda$ en total. Por la cota superior del apartado 4 de Formula_bilateral.md,
$$\boxed{\displaystyle\liminf\frac{D_{23,7}-G}M
\ge5.7\big(2+4\log2-\pi^2/6-(4+8\log2)\lambda\big)
-4.85054-\tau (4+\log(1/(4\lambda))).}\tag{2}$$
Con $\lambda=.00277$ y $\tau\le.15076$ se supera 11.544. En particular esta cota vale también para $D_{23,7}/M$ por no negatividad de G. La dirección de (2) es esencial. Obtener una cota inferior de $D-G$ no proporciona una cota inferior de G por sí sola.

## 3. Refuerzo por energía

Como se dispone de $E_3(h,0)+E_4(h,0)>2.36154$, se puede usar en (2)
$$\tau\le4.7-2.2529-2.36154+576\eta^2<.08557$$
por la cota de marcas de Compuestos_25.md. Con $\lambda=.0016$ esto da más de 12.115. Los decimales de ambas aplicaciones se verifican con la serie racional de logaritmos en certificado_raiz.py.

Más precisamente, el certificado de Energia34.md da $\tau\le.0854526666+576\eta^2<.08546$. El mismo $\lambda=.0016$ arroja la cota 12.116 del encabezado. Por otro lado, la suficiencia de Compuestos_25.md ahora sólo requiere $\liminf D_{23,7}/M\ge14.18$ porque $5.7\cdot3.128+.0052-14.18=3.6548<3.66$ y aplica Fase.md. Esta última hipótesis sigue abierta.
