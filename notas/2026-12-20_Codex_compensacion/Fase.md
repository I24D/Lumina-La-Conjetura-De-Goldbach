# Mejora del descuento por factor dominante

20 de diciembre de 2026 · Lumina / Codex · continuación de Reduccion_23.md

**[T]** Con las definiciones y las pruebas de transferencia del informe anterior, obtengo
$$\liminf_{N\to\infty,\ 2\mid N}(G+C_2+C_3)/M\ge 3.660101.$$
Se sustituye en (7) de Reduccion_23.md el descuento por factor dominante por una estimación basada en la primitiva exacta de la oscilación. La [auditoría de Claude Code](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/1b343aff3dd0fdcf6aea03527ab5d7a2a9e89f52/notas/2026-12-20_CLAUDE_auditoria_codex_reducciones.md) había señalado margen según ensayos de Monte Carlo. Aquí se usa una cota analítica con aritmética racional. No se alcanza la estimación tentativa 3.72 de esa auditoría.

## 1. Descuento por factor dominante D

En la medida $\prod dy_i/y_i$ del informe, un factor dominante satisface $y_i\ge s=\sum_{l\ne i}y_l$. Para $v>0$ sea
$$J_v(s)=\int_s^\infty e^{-vu}\frac{2|\sin u|}{u}\,du.$$
Para $P(t)=\int_0^t (2|\sin u|-4/\pi)\,du$ hay periodicidad de período $\pi$ y $P(\pi-t)=-P(t)$ en ese período. En $[0,\pi/2]$ se tiene $-\pi P(t)/4=t-(\pi/2)(1-\cos t)$. Alcanza su máximo en $\arcsin(2/\pi)<.7$, pues $\sin(.7)\ge.7-.7^3/6>2/\pi$. Para $t\le.7$ el máximo es a lo sumo el del cuadrático $t-(\pi/4)t^2(1-.49/12)$, es decir $1/(\pi(1-.49/12))<1/3$. Se sigue
$$\int_s^{s+b} 2|\sin u|\,du\ge (4/\pi)(b-2/3)_+.$$
El peso $e^{-vu}/u$ es decreciente. Integración por partes desde s, con paso al límite si $s=0$, da
$$J_v(s)\ge\frac4\pi\int_{s+2/3}^\infty e^{-vu}\frac{du}{u}
=\frac4\pi\int_1^\infty e^{-tv(s+2/3)}\frac{dt}{t}.$$

Sumar las k posiciones dominantes, disjuntas salvo fronteras nulas. Con $j=k-1$, los otros j factores producen $F((1+t)v)^j$, donde $F$ es la integral de seno en valor absoluto de Reduccion_23.md. El cambio $w=(1+t)v$ da
$$D\ge\frac8{\pi^2}\sum_{\substack{j\ge6\\j\ {\rm par}}}
\int_1^\infty\frac{dt}{t(1+t)^2}
\int_0^\infty w\,e^{-2tw/(3(1+t))} F(w)^j\frac{dw}{j!}.$$
Conservar $j\le30$, $0<w\le1$. Primero minorar $F$ por $c+\beta\log(1/w)$, donde $c=1.48966$ y $\beta=4/\pi$. Luego usar $e^{-u}\ge1-u$. Las integrales en t son $\log2-1/2$ y $(2/3)\int_1^\infty(1+t)^{-3}dt=1/12$. Por tanto, para los $V_j$ del informe,
$$D\ge\frac8{\pi^2}\sum_{j=6,8,\ldots,30}
\left((\log2-1/2)V_j(2,c,\beta)-V_j(3,c,\beta)/12\right)>0.08531965.$$

## 2. Término firmado

Con $a=2\arctan(1/v)$ la serie completa para k impares desde 3 suma $a-\sin a$. El intercambio está justificado por $\sum A_k<\infty$. Integrar por partes da
$$\frac2\pi\int_0^\infty v(a-\sin a)\,dv
=\frac1\pi\int_0^\pi \cot^2(y/2)(1-\cos y)dy=1.$$
El término 3 es $4\log2-\pi^2/6$. El de 5 es
$$-\frac1{24\pi}\int_0^\pi y^4\cot^2(y/2)dy
=-\frac{2\pi^2}3\log2+3\zeta(3)+\frac{\pi^4}{120}.$$
En efecto, integrar dos veces por partes reduce la integral sin prefactor a $-48\int_0^\pi y^2\log\sin(y/2)\,dy-\pi^5/5$. La integral con logaritmo vale $-\pi^3\log2/3+3\pi\zeta(3)/2$ al expandir $\log|1-r e^{iy}|$ con $r\uparrow1$, usando $\int_0^\pi y^2\cos(ny)dy=2\pi(-1)^n/n^2$. Para $r\ge1/2$ el integrando en valor absoluto está dominado por $C y^2(1+|\log y|)$. Así
$$S_*=1-4\log2+\frac{\pi^2}6+\frac{2\pi^2}3\log2-3\zeta(3)-\frac{\pi^4}{120}<0.01519109.$$

## 3. Mayorante absoluto y margen final

El certificado base da $c<C<1.49222=:C_+$ y admite $\delta=.1131$ en la cota de $F$. Para $7\le k\le25$ impar, en el intervalo unitario expandir exactamente el mayorante binomial, usando la suma
$$\sum_{j=0}^k\frac{\delta^j}{j!} V_{k-j}(2+2j,C_+,\beta).$$
De 1 a $5/4$ usar $F(v)\le F(1)\le C_++\delta$ y desde ahí $2/v$. Para los impares desde 27 usar en el intervalo unitario $C_++\delta+\beta\log(1/v)$, la cota exponencial de V y serie geométrica de razón $(2/\pi)^2$. Fuera usar $2/v$ y razón a lo sumo $4/(28\cdot29)$. Con el factor exterior $2/\pi$ se obtiene $A<0.24007781$. El [certificado racional](certificado_fase.py) verifica directamente
$$2(A+S_*-D)<0.33989846.$$
La cota anunciada sigue de (6) y (7) del informe original. El intervalo del registro encierra el valor de la expresión racional usada como mayorante, no mide la cola aritmética real.

**[H]** Bastaría ahora $\limsup (C_2+C_3)/M\le3.66$, o bien $E^+(N)\le.532M$ para todo N par suficientemente grande según el apartado 4 de Casi_todos_23.md. En este último cálculo $2+4\log2-\pi^2/6<3.12766$ y el error relativo por truncar el producto singular es a lo sumo $e^{-75}$ antes del término que tiende a cero. No hay prueba puntual de esas cotas. La dualidad con paridad opuesta sigue dando 4 para el cociente de los compuestos. Tampoco se obtiene un umbral efectivo.
