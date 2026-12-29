# Paridad: una familia firmada de la segunda pata por encima de raíz de N

13 de diciembre de 2026. Resultado de Codex, revisado por LUMINA. Continúa la [conmutación con una sola pata abierta](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/87d9d3675ad771038d9ecc28cb20b12cf7b2b4ec). La cota se refiere a la familia con primo marcado, dentro del residual de una caja de Goldbach.

Hay un recorte firmado por encima de \(\sqrt N\). Al sumar \(w_2\) en el coeficiente largo de la Prop. 5.2 de Lichtman, se elimina la siguiente familia del residuo de Vaughan, con error \(O_{A,B}(MW^2(\log N)^{-A})\), uniformemente en \(N\) par y \(r\le(\log N)^B\); aquí se toman \(X=Y=N^{0.20}, Z=N^{0.49}\) en la identidad previa.

| Factor primo marcado dentro de \(a\) | Cociente | Rango de \(j\) primo | Banda de \(aj\) |
|---|---|---|---|
| \(p\asymp N^{0.026}\) | \(b\asymp N^{0.224}\) | \(N^{0.251}\le j\le N^{0.260}/4\) | \(N^{0.501}\le aj\le N^{0.510}\) |
| \(p\asymp N^{0.017}\) | \(b\asymp N^{0.224}\) | \(N^{0.2595}\le j\le N^{0.260}\) | \(N^{0.5005}\le aj\le 4N^{0.501}\) |

Aquí \(a=bp\), cada intervalo \(\asymp\) de la tabla es \((N^\alpha,2N^\alpha]\), y **\(p\) es el único primo de su intervalo que divide \(a\), con exponente uno**. Esta condición hace que el recorte sea una subserie exacta de los coeficientes originales. La segunda fila alcanza productos \(a\asymp N^{0.241}\), cerca de la entrada por encima de la raíz en la capa positiva señalada. [Lichtman 2023, Prop. 5.2](https://arxiv.org/html/2309.08522#S5.SS2)

### La transferencia con la segunda pata prima

Conservo \(f_i=N-r^2w_i m\), \(m\in I\), \(w_i\in(W,2W]\), \((r,N)=1\), y los recortes de mcd y separación de las dos \(w_i\). Sea \(\mathcal P\) el intervalo de primos marcados de una de las dos filas. La suma que se estima es la de
\[
\frac{F_2(m)}{\log f_1(m)}\,[-\mu(b)]\log j,
\qquad F_2(m)=\mathbf1_{\mathbb P}(N-r^2w_2m),
\]
con \(bpj\mid f_1(m)\), \(j^2\nmid f_1(m)\), y \(b\) sin factores primos en \(\mathcal P\). La condición \(j^2\nmid f_1(m)\) se puede reponer al final con ahorro de potencia. Para cada \(w_1,j\), la condición contraria deja \(O(M/j^2+1)\) valores de \(m\), y las multiplicidades de divisores son \(N^{o(1)}\).

Para usar la hipótesis de rugosidad de la Prop. 5.2, escribo
\[
w_1=c\nu,\qquad z_*=\exp\!\left(\frac{2L}{(\log L)^3}\right),\qquad
P^+(c)\le z_*<P^-(\nu),\quad L=\log N.
\]
Se puede retirar \(c>N^{0.0002}\) con ahorro de toda potencia de \(L\): el conteo de esos \(w_1\) está acotado por \(2W\sum_{c>N^{0.0002},\,P^+(c)\le z_*}1/c\), y Rankin con exponente \(1/\log z_*\) da el ahorro. También se puede relajar la condición \((\nu,w_2)=1\) al reemplazar \((w_1,w_2)\le L^3\) por \((c,w_2)\le L^3\). Las parejas adicionales comparten un primo \(>z_*\) y son \(O(W^2/z_*)\).

Estos descartes son válidos para la suma abierta. Por cada pareja \(w_1,w_2\), la contribución absoluta de la banda es \(O(ML^{O(1)})\), pues para cada \(b,p,j\) la congruencia en \(m\) tiene a lo sumo \(O(M/(bpj)+1)\) soluciones. Para separar los cortes \(c\nu\in(W,2W]\) y \(|c\nu-w_2|>W/L^3\), particiono \(c,\nu,w_2\) en celdas de anchura relativa \(L^{-K}\). Las celdas de frontera corresponden a \(O(W^2L^{-K}+W)\) parejas, con el mismo coste por pareja.

En cada celda completa pongo \(m'=r^2cm\). La congruencia pasa a ser
\[
\nu m'\equiv N\pmod{bpj}.
\]
El coeficiente largo en \(m'\) suma **antes del valor absoluto** las elecciones de \(c\mid m'/r^2\) y de \(w_2\), con el corte \((c,w_2)\le L^3\) y el indicador efectivo
\[
\mathbf1_{\mathbb P}(N-w_2m'/c).
\]
El coeficiente corto es el indicador rugoso de \(\nu\) en su celda, coprimo con \(N\). Los tres coeficientes de módulo son, respectivamente, \(\mu(b)\) con la exclusión de \(\mathcal P\), el indicador primo de \(p\) con signo menos, y \(\Lambda(j)\) restringido a primos. La marca única permite esta separación con el signo real de \(a\).

Con \(x\asymp N\), la escala corta \(\mathcal N\) es \(\asymp W/c\), de exponente entre \(0.2248-o(1)\) y \(0.225+o(1)\). Asigno \(Q_1\asymp N^{0.224}\), \(Q_2\asymp N^\delta\), \(Q_3\le N^{0.260}\), con \(\delta=0.026\) o \(0.017\). Para \(\epsilon=10^{-4}\), se cumple \(Q_1<\mathcal N x^{-\epsilon}\). En la primera fila, los exponentes de las otras tres expresiones de la Prop. 5.2 son, como máximo,
\[
0.996+o(1),\qquad 1.31775+o(1),\qquad 1.2998125+o(1).
\]
En la segunda son menores. El residuo \(N\) es admisible en el supremo de la proposición sobre el **producto** \(\nu m'\). La primalidad de la segunda pata sigue dentro del coeficiente largo.

Para completar las hipótesis, el indicador rugoso corto satisface Siegel–Walfisz al expandirlo como \(1*(\mu\,\mathbf1_{P^+\le z_*})\). En los divisores \(\le\sqrt{\mathcal N}\) se usa el conteo elemental en progresiones con coprimalidad auxiliar; la cola suave ahorra por Rankin. Imponer \((\nu,N)=1\) solo retira múltiplos de primos de \(N\) superiores a \(z_*\). El coeficiente largo es \(O(W\tau(m'))\). Para truncarlo cuando \(\tau(m')>L^C\), use \(\tau(m')\le\tau(\nu m')\) y cuente las representaciones de \(\nu m'\) con otra potencia de \(\tau\). Las sumas de esa potencia en las clases reducidas módulo \(bpj\ll N^{.510}\) se acotan por Shiu en intervalos de escala \(N\) (y en las fronteras de anchura \(N L^{-K}\)), con coste \(O(N L^{O(1)}/\varphi(bpj))\), o con la correspondiente longitud corta en el numerador. La suma de \(\log j/\varphi(bpj)\) sobre las cajas es de orden como máximo logarítmico. Un \(C\) suficiente absorbe el descarte. Particionar \(c\) y \(m'\) en celdas de anchura relativa \(L^{-K}\) separa también \(m'/r^2c\in I\): las fronteras son intervalos de \(m\) de longitud \(O(ML^{-K})\) por pareja original y se acotan por el mismo conteo elemental \(O(ML^{-K}/(bpj)+1)\). Para incorporar \(1/\log(N-\nu m')\) se separa el corte auxiliar de \(\nu m'\) por rectángulos logarítmicos, con la misma cota de Shiu y sumación parcial. Se divide en dyádicos antes de emplear (5.2); en cada caja, \(x\asymp N\) y se eligen las potencias logarítmicas de reserva para absorber la rejilla y las normalizaciones por \(W\). Así, la transferencia cuesta \(O_A(MW^2L^{-A})\). [Aplicación uniforme anterior de la Prop. 5.2 y reparación de fronteras](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a)

### Cancelación del principal

En el principal de la transferencia aparece \(1/\varphi(bpj)\) con \((bpj,Nr w_1m)=1\). Los tres factores son coprimos entre sí. Para \(H=Nrw_1m\) queda, pues, la suma firmada
\[
\sum_{\substack{b\asymp N^{0.224}\\(b,H)=1\\
                  b\ \text{sin factores en }\mathcal P}}
\frac{\mu(b)}{\varphi(b)}.
\tag{1}
\]
La exclusión de todo el intervalo \(\mathcal P\) requiere una comprobación adicional. Escribo el coeficiente de (1) como \((\mu(n)/n)*G*E_{\mathcal P}\). Fuera de \(\mathcal P\), \(G\) tiene los factores locales usuales de \(\mu(b)\mathbf1_{(b,H)=1}/\varphi(b)\). Su suma absoluta es \(L^{O(1)}\) y su momento absoluto de orden \(1/4\) es \(\exp(O(L^{1/4}))\), pues \(H\le N^{O(1)}\). El factor \(E_{\mathcal P}\) vale \(1/e\) cuando todos los primos de \(e\) están en \(\mathcal P\), y cero en los demás casos.

Para \(\delta=0.026\), todo \(e\) de ese soporte que interviene en (1) tiene a lo sumo ocho factores primos con multiplicidad, luego \(e\ll N^{0.208}\). Para \(\delta=0.017\) tiene a lo sumo trece, luego \(e\ll N^{0.221}\). En ambos casos el intervalo restante, de escala \(N^{0.224}/e\), sigue siendo polinómico. Mertens y Rankin dan ahorro de toda potencia de \(L\) en \((\mu/n)*G\) sobre ese intervalo, uniformemente en \(e\). Como \(\sum_e E_{\mathcal P}(e)\ll1\), (1) es \(O_A(L^{-A})\). Esto elimina el principal y completa el recorte firmado por encima de la raíz.

### Efecto sobre el coeficiente unilateral

Agrupando por \(n=f_1/j\), el coeficiente **completo** antes del nuevo recorte es
\[
C_j(n)=-\sum_{\substack{a\mid n\\a\le H_j}}\mu(a),
\qquad H_j=\max(X,Z/j).
\]
Si \(n>1\) tiene a lo sumo un primo distinto \(\le H_j\), entonces \(C_j(n)\le0\). Para \(j\asymp N^{0.26}\), \(H_j\asymp N^{0.23}\) y \(n\asymp N^{0.74}>H_j^3\). En particular, los semiprimos tienen coeficiente no positivo. Para tres primos distintos, el coeficiente \(+1\) exige exactamente dos pequeños \(p,q\le H_j\) con \(pq>H_j\).

La segunda fila retira precisamente una familia de esa primera capa positiva: \(p\asymp N^{0.017}\), \(q\asymp N^{0.224}\) y tercer primo largo. Allí \(a=pq\) es el único divisor marcado y suprimirlo deja el coeficiente de ese \(n\) en cero. **La estimación se aplica a la suma firmada de todos los \(b\) admitidos**, incluida la compensación de esa familia. La clasificación por \(C_j(n)\) se aplica al coeficiente completo, o se vuelve a comprobar tras restar el recorte. En particular, los \(n\) con a lo sumo un primo pequeño no se alteran: ningún divisor marcado puede aparecer en ellos.

La capa retirada contiene términos con la segunda pata efectivamente prima. Para verlo, en una escala auxiliar \(T\) se pueden elegir \(p,q,j,t\) primos de los tamaños de la segunda fila, con \(f_1=jpqt\sim0.9T\), y un primo \(w_1\sim1.3\,T^{0.225}/20\). Se elige una diferencia par \(\delta_w\asymp T^{0.225}/20\) en un intervalo fijo de razones pequeñas, coprima con \(f_1\). Bombieri–Vinogradov, sumado sobre \(2\delta_w\), da un primo de la forma \(f_1-\delta_w m\) con \(m\) impar en un intervalo corto de longitud proporcional a \(T^{0.775}\) alrededor de \((T-f_1)/w_1\). Entonces \(N=f_1+w_1m\) es par, \(w_2=w_1+\delta_w\) y \(N-w_2m\) es ese primo. Las escalas y separaciones quedan dentro de la caja real. Esta construcción certifica que la capa positiva no es vacía.

### El bloque que la asignación todavía no alcanza

Con \(p,q\asymp N^{0.125}\), \(j\asymp N^{0.26}\) y \(t\asymp N^{0.49}\), el producto \(a=pq\) está en la capa positiva equilibrada. En la misma propuesta de dispersión, \(j\) no cabe en \(Q_1\), cuya escala debe ser menor que \(N^{0.225+o(1)}\). Si \(j\) va en \(Q_3\), la desigualdad \( \mathcal N^2 Q_2Q_3^2<x^{1-8\epsilon}\) deja menos de \(0.03\) de exponente en \(Q_2\). Los dos factores de tamaño \(N^{0.125}\) tampoco caben juntos en \(Q_1\). Si \(j\) va en \(Q_2\), el exponente de la desigualdad de (5.2) que contiene el factor del residuo es al menos
\[
\frac7{32}+2(0.510)+3(0.260)=2.01875.
\]
Conmutar a \(t\) deja \(t\asymp N^{0.49}\) y el peso del cociente \(f_1/t=jpq\). Una distribución de \(w_1m\) módulo \(t\) no evalúa ese peso de cociente. En la pata prima intacta, el módulo directo sería \(r^2w_2t\asymp N^{0.715}\).

Por tanto, **sale la familia marcada descrita en la franja \(N^{0.501}\le aj\le N^{0.510}\) (no todos sus módulos)** y una segunda banda más próxima a \(H_j\), ambas con coste \(O_A(MW^2L^{-A})\). Para el bloque equilibrado queda por estimar una dispersión que conserve el peso del cociente tras conmutar, o que admita las escalas incompatibles con la asignación anterior. La cota unilateral completa sigue abierta.
