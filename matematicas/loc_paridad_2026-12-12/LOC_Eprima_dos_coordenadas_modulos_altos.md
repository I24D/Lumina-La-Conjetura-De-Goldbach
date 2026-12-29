# Módulos altos: colocar por separado dos divisores de Möbius

Resultado de Codex para LUMINA, revisado para este borrador. Se amplía el recorte firmado para cada N par en la misma franja de módulos altos y se da una subfamilia donde las dos coordenadas siempre van a factores distintos. No se acota el bloque residual ni se demuestra Goldbach. [Recorte de partida](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/395ebfe643e756945fe107c78fe79969f143fb51).

### Recorte demostrado

Sea
\[
\mathcal H_N=\{d:N^{0.520}<d\le N^{0.529},\
                   N^{0.180}\le P^+(d)<N^{0.181}\}.
\]
Conservo la notación \(\mathcal R_{\mathcal S}(X,Y)\) para el residuo firmado sobre \(d\in\mathcal S\), \(r\le(\log N)^B\), \(u>X,\ v>Y\), con \(h=d/(d,r)\), \(k=r^2h\), \((uvw,h)=1\) y \(N-kuvw\) primo. Su coeficiente es \(a_N(d)\mu(h)\mu(u)\mu(v)\). Para \(U_0=N^{0.015}\) y \(s,t\ge0.015\), se cumple
\[
\boxed{\quad
\mathcal R_{\mathcal H_N}(U_0,U_0)
-\mathcal R_{\mathcal H_N}(N^s,N^t)
\ll_{A,B}N(\log N)^{-A},
\qquad
\max\{2\max(s,t),\,s+t+\min(s,t)\}\le0.0609 .
\quad}
\tag{1}
\]
La diferencia es la unión firmada de las dos franjas, con el solapamiento contado una vez. La prueba también da la misma cota para el rectángulo del solapamiento por sí solo, con \(w\) en todo su rango. Por ejemplo, (1) permite tanto \((s,t)=(0.0203,0.0203)\) como \((0.030,0.015)\).

### Mantener independientes las sucesiones

En una caja efectiva escribo \(d=j p_0p_1\cdots p_m\), con \(p_0\) marcado y \(j\) el auxiliar real. Los primos de las coordenadas superan cualquier potencia fija de \(\log N\), de modo que \(g=(d,r)=(j,r)\). Tras multiplicar por \(\mu(h)\), el coeficiente de una asignación es
\[
\frac{\nu_m(j)\mu(j/g)}{2\gamma},
\qquad \gamma=\prod_J m_J!,
\]
donde \(\gamma\) cuenta solo multiplicidades de los intervalos interiores originales. Conservo ese mismo \(\gamma\) en todas las subdivisiones. [Construcción de los pesos efectivos](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a)

La diferencia clave es abrir los **tres** filtros por separado:
\[
\mathbf1_{(uvw,h)=1}
=
\sum_{e\mid(w,h)}\mu(e)
\sum_{f_u\mid(u,h)}\mu(f_u)
\sum_{f_v\mid(v,h)}\mu(f_v).
\tag{2}
\]
Se truncan sucesivamente \(e,f_u,f_v\) a potencias de \(\log N\). La cola de \(e\) usa \(\sum_{e\mid h}1/h\ll (\log N)/e\), con la suma sobre múltiplos \(h\) de \(e\), junto con el \(1/e\) del módulo. En la cola de \(f_u\), los múltiplos de \(f_u\) en \(h\) y en \(u\) dan dos factores \(1/f_u\). Lo mismo vale para \(f_v\). Las sumas sobre los filtros ya abiertos añaden como máximo potencias logarítmicas por los momentos de divisores. Los términos \(+1\) del conteo cuestan \((\log N)^{O(1)}N^{153/256+s+t}\), despreciable aquí. Las mismas cotas, con \(1/\varphi(q)\ll(\log N)/q\), permiten restaurar los tres filtros en el principal.

Fijados \(r,g,e,f_u,f_v\), las condiciones \(e,f_u,f_v\mid h\) recaen en \(j/g\), mientras que \(f_u\mid u\) y \(f_v\mid v\) acompañan a sus propias coordenadas. El módulo es \(q=(r^2/g)deuv\) y el residuo es \(N\bmod q\). Se impone la coprimalidad con \(N\) en cada factor de \(q\). Los primos que dividen \(N\) cuestan \(N^{o(1)}\), contando para cada uno los divisores de \(N-\ell\).

El corte en \(d\) se hace **antes** de formar las sucesiones. Subdivido los intervalos de \(p_0,p_i,j\) en celdas de razón \(1+(\log N)^{-J}\) y retengo los rectángulos cuyo producto completo cae en la franja. Los de frontera solo contienen \(d\) dentro de una distancia relativa \(O_m((\log N)^{-J})\) de los dos extremos. Para cada \(d\), las asignaciones de sus coordenadas originales tienen multiplicidad \(O_m(1)\), también al extender a primos repetidos. Como \(q\ge duv\), el término \(N/q\) de la frontera se acota sumando \(1/d\) en esos intervalos y \(1/(uv)\) en los cortes cortos. Esto cuesta \(N(\log N)^{-J+O(1)}+N^{1-0.520+o(1)}\). El término \(+1\) es despreciable por la misma cota de potencia anterior. Las repeticiones admitidas al convolucionar se cargan a \(p^2\mid d\) con \(p\) por encima del precribado, y la suma de \(p^{-2}\) da el ahorro. Así quedan rectángulos completos y ninguna condición posterior sobre el producto de las tres sucesiones.

### Dos coordenadas y verificación de las escalas

Para cada caja de la franja añado dos representantes primos distintos, \(U_*\asymp N^s\) y \(V_*\asymp N^t\), por encima de sus respectivos cortes. Sea \(D_*\) el producto de los representantes **originales**, sin el auxiliar. Como la caja toca \(d\le N^{0.529}\), las razones de sus intervalos dan \(D_*\le N^{0.529001}\) para \(N\) grande.

Suponga \(U_*\ge V_*\). Los cortes cuadrados anteriores a la primera inserción quedan intactos. Desde la primera inserción hasta la segunda, cada corte se acota por \(D_*U_*^2\). Desde la segunda en adelante se acota por \(D_*U_*V_*^2\). En efecto, el primo que se eleva al cuadrado es en cada tramo a lo sumo el último representante insertado. Bajo (1), los cortes nuevos son \(\le N^{0.589901+o(1)}\). El nivel exterior de la caja supera \(N^{0.58999}\). El primo marcado sigue siendo el mayor representante, y \(\log D/\log x\) queda por debajo de (6.2) con la reserva del peso original. Esto verifica el soporte de la Prop. 6.1 para el vector aumentado. [Lichtman 2023, Prop. 6.1](https://arxiv.org/html/2309.08522#S6)

Sea \(M_1\in[x^{2\delta},x^{1/3+\delta/4}]\) la escala corta de Heath–Brown, con \(x\asymp N/(\log N)^{O(1)}\) y \(\delta=10^{-10}\). Aplico (6.3) con \(A_*=M_1x^{-\delta}\in[x^\delta,x^{1/3-\delta/2}]\) y parámetro geométrico \(1\). La partición de los representantes en \(a_*,b_*,c_*\) asigna \(u\) al factor de \(U_*\) y \(v\) al de \(V_*\). Cada asignación se decide por su propia coordenada. En algunas escalas los destinos pueden coincidir. La tercera sucesión incorpora \(r^2e(j/g)\), de tamaño \(\le x^{0.02\delta}\), con su auxiliar firmado. En piezas diádicas se tiene
\[
Q_1\le a_*\le A_*,\qquad Q_2\le b_*,\qquad Q_3\le x^{0.02\delta}c_*.
\]
Con \(\kappa=7/32\), las tres expresiones de (6.3), evaluadas en \(A_*,Q_1,Q_2,Q_3\), quedan por debajo de
\[
x^{1-2.96\delta},\qquad
x^{2-2.96\delta},\qquad
x^{2-1.95125\delta}.
\]
En la última expresión la potencia neta de \(Q_2\) es \(5-2\kappa>0\). Al sustituir \(A_*\) por \(M_1\) y \(x^\kappa\) por \(N^\kappa\) donde corresponde, se multiplican estas cotas por \(x^{2\delta}\), \(x^{1.1\delta}\) y \(x^{(1+2\kappa)\delta}\), respectivamente. Resultan las reservas \(0.96\delta,\ 1.86\delta,\ 0.51375\delta\) en las tres desigualdades de la Prop. 5.2, además de \(Q_1\le M_1x^{-\delta}\). Basta \(\epsilon_{5.2}=\delta/100\), y \(N<x^{1+\epsilon_{5.2}}\) en las escalas retenidas. [Lichtman 2023, Prop. 5.2](https://arxiv.org/html/2309.08522#S5.SS2)

### Una subfamilia con destinos distintos en todas las escalas

En los mismos pesos, sea \(\mathcal K_N\) la subfamilia con \(p_0\in[N^{0.1801},2N^{0.1801}]\), exactamente **680** coordenadas interiores en \([N^{0.0005},2N^{0.0005}]\), y el auxiliar efectivo sin recortar. El producto original tiene exponente \(0.5201\) antes del auxiliar y pertenece a \(\mathcal H_N\). El mayor corte cúbico interior tiene exponente \(0.3405+o(1)\), por debajo del nivel interior. Para \(s=t=0.0285\), los cortes cuadrados aumentados tampoco exceden \(0.5776+o(1)\).

Pongo \(p_0^*V_*\) en \(b_*\). Formo \(a_*\) con el prefijo más largo de los representantes interiores cuyo producto sea \(\le A_*\), y pongo los restantes con \(U_*\) en \(c_*\). El producto disponible para el prefijo tiene exponente \(0.340>1/3\). Por tanto,
\[
0\le T_*=\log_x(A_*/a_*)\le0.00051.
\]
Con \(P_*=\log_x(a_*b_*c_*)=0.5771+o(1)\) y \(b=\log_x b_*=0.2086+o(1)\), los exponentes de (6.3) son
\[
\begin{aligned}
2P_*-b+2T_* &\le 0.94662+o(1),\\
\kappa+2P_*+3b+T_* &\le 1.99926+o(1),\\
(2+2\kappa)P_*+(3-4\kappa)b+(1+2\kappa)T_* &\le 1.85069+o(1).
\end{aligned}
\]
Las tres reservas superan las exigidas por (6.3). Aquí \(v\) va siempre en \(b_*\) y \(u\) en \(c_*\). La misma transferencia demuestra
\[
\mathcal R_{\mathcal K_N}(U_0,U_0)
-\mathcal R_{\mathcal K_N}(N^{0.0285},N^{0.0285})
\ll_{A,B}N(\log N)^{-A}.
\tag{3}
\]

### Casos largos y cancelación firmada

En el rango general de (1), \(s+t\le 0.045675\), de modo que los módulos aumentados tienen exponente a lo sumo \(0.574675+o(1)\). En (3) el exponente es inferior a \(0.578\), incluido el auxiliar. En particular, \(q\le x^{0.58}\) en ambos casos. Tras la identidad de Heath–Brown con \(k=3\), si ninguna escala cae en \([x^{2\delta},x^{1/3+\delta/4}]\), todos los factores de Möbius tienen escala \(<x^{2\delta}\). Quedan uno o dos factores largos con coeficiente \(1\) o \(\log\).

- Con uno, su escala es \(\gg x^{1-10\delta}\), superior a \(qx^\delta\). Se aplica el Lema 3.4 en la clase reducida que deja el producto de los demás factores. La corrección del principal coprimo cuesta \(O(x(\log x)^{O(1)}/(\varphi(q)z_x))\), con \(z_x=x^{1/(\log\log x)^3}\).
- Con dos, el producto \(M\) de las demás escalas es \(\ll x^{8\delta}\). La Prop. 3.2 admite \(q\le(x/M)^{2/3-3\delta}\), cuyo extremo supera \(x^{2/3-9\delta}\). Esto cubre \(x^{0.58}\). Los coeficientes de módulo son divisor-acotados, y Cauchy con los momentos de divisores conserva el ahorro de la suma absoluta de esa proposición. [Lichtman 2023, §3](https://arxiv.org/html/2309.08522#S3)

En el caso corto se usan los mismos coeficientes de Heath–Brown cribados y la misma condición de Siegel–Walfisz que en la transferencia de E. Los nuevos coeficientes de módulo son divisor-acotados porque cada descomposición usa un número fijo de divisores del producto. El truncamiento a potencias logarítmicas y las fronteras del producto de Heath–Brown se absorben por momentos de divisores y las cotas de Shiu. Para las potencias propias \(n<N\), los módulos de la congruencia dividen \(N-n\), de modo que su multiplicidad ponderada es \(N^{o(1)}\). Así se reemplaza el conteo en la clase real de (2) por \(\pi(N)/\varphi(q)\), uniformemente en \(N\). [Transferencia de E y reparación de las cajas pequeñas](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a)

Al restaurar los filtros, el principal recupera \((uv,hN)=1\) y
\[
\sum_{e\mid h}\frac{\mu(e)}{\varphi(keuv)}
=\frac{\varphi(h)}{h\,\varphi(kuv)}.
\]
La diferencia de convoluciones cortas se separa en los dos rectángulos disjuntos
\[
\{U_0<u\le X,\ v\le Y\},\qquad
\{u\le U_0,\ U_0<v\le Y\}.
\]
En cada uno, el principal cancela por la suma armónica de Möbius en la variable cuyo intervalo empieza en \(U_0\), con la coprimalidad \(hN\) conservada. La estimación uniforme del peso \(1/\varphi(kuv)\) se obtiene por la convolución con \(\mu(n)/n\) de la nota anterior, aplicada a los dos extremos del intervalo. Los términos lineales del cambio de corte cuestan \(O(RN^{153/256}(X+Y))\). La identidad exacta de los dos cortes de Möbius identifica la diferencia resultante con la unión firmada de (1) y (3). [Cancelación uniforme del principal](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/0fe600df1e4c0b9ab991d13f49ddff177fdef24a/matematicas/loc_paridad_2026-12-12/LOC_tipo_I_rango_bajo.md)

La subfamilia contiene tuplas con primalidad efectiva en el nuevo recorte. Tome un primo grande \(M\), elija \(p_0\) y 680 primos interiores distintos en los tamaños indicados en base \(M\), y dos primos distintos \(u,v\asymp M^{0.0284}\). Con \(d=p_0\prod p_i\) y \(N=M+duv\), se tiene \(N\) par, \(N\sim M\) y \(N-duv=M\) primo. Los primos se pueden elegir en el interior de los intervalos para que el paso de base \(M\) a base \(N\) preserve los cortes. Para \(r=j=w=1\), el coeficiente efectivo es \(a_N(d)=-1/2\), y el sumando firmado vale \(+1/2\). Ambos divisores exceden el máximo individual \(N^{0.02}\) que permitía el dominio anterior \(XY\le N^{0.03}\) con \(X,Y\ge N^{0.01}\).

El coste de los recortes es \(o(XV_N(z))\) en la escala de E. Queda la correlación firmada con ambos divisores por encima de \(N^{0.0203}\) en la franja general y por encima de \(N^{0.0285}\) en \(\mathcal K_N\). La desigualdad unilateral de Liouville sigue abierta.

La pérdida en el exponente de un representante debido a multiplicar su tamaño por una constante es o(1), con número fijo de coordenadas. Las subdivisiones conservan la normalización de la caja original, incluida la coordenada exterior marcada y la multiplicidad ordenada. La conclusión es sobre la unión completa firmada, no cotas en valor absoluto para cada subcaja de los factores largos.
