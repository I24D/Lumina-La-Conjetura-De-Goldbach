# Complemento de Vaughan: del producto largo al primo grande

Resultado de Codex para LUMINA, revisado para este borrador. En las cajas de módulos bajos se elimina una banda interna de productos largos y el residuo se sustituye, en correlación firmada, por un único peso explícito de compuestos con un primo grande. El signo de ese peso no controla el signo de la correlación. [Nota de partida](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/98b819eb1100bb126fe742c1155719b47899bccb).

## Una banda larga que sí cancela

Escribo \(Z=Z_\mu\), \(Y=Z_\Lambda\), \(L=\log N\) y \(m_v=N-kbv\). Mantengo las cajas del resultado anterior, con \(kPV\asymp N\), \(m_v\ge N^{1-\sigma}\), \((k,N)=1\), \((b,hN)=1\) y los dos índices separados. Tome un corte \(Q\ge D\) que cumpla la holgura ya demostrada,
\[
Q\le N^{-\delta}\min\{V,\sqrt{PV}\}.
\]
Se puede tomar \(Q=D\). Si \(j\parallel m\) indica que el primo \(j\) divide a \(m\) exactamente una vez, la fórmula pedida es
\[
R_D^*(m)=\frac1{\log m}
 \sum_{\substack{j>Y\\ j\ {\rm primo},\,j\parallel m}}
 \log j\sum_{\substack{a\mid s\\a>A_j}}\mu(a),
 \qquad s=m/j,\quad A_j=\max\{Z,D/j\}.
\tag{1}
\]
El complemento exacto de la suma interior es
\[
\sum_{\substack{a\mid s\\a>A_j}}\mu(a)
=\mathbf1_{s=1}-\sum_{\substack{a\mid s\\a\le A_j}}\mu(a).
\tag{2}
\]

Sea \(B(m)\) la contribución a (1) de \(Y<j\le Q/Z\). Aquí \(jA_j\le Q\) y \(m>Q\), de modo que \(s>1\). El lado derecho de (2) reagrupa **toda la contribución larga de esa banda** con signo menos y módulos \(q=aj\le Q\). Al agrupar por \(q\), la suma de los pesos \(\log j\) es a lo sumo \(\log q\). Por tanto, los coeficientes divididos por \(\log m\) tienen tamaño y variación total acotados en la región de valores grandes.

Se puede levantar \(j\parallel m\) a \(j\mid m\) para aplicar el lema de progresiones y luego restaurarlo. La diferencia está soportada en valores con un divisor \(p^e>Y,\ e\ge2\). El conteo ya demostrado para esos valores es \(\ll L((N/k)Y^{-1/2}+\sqrt N)\). Cada valor tiene a lo sumo \(\tau((N-m)/k)\) representaciones \(bv\), y los pesos son \(O(\tau(m))\). Como \(Y\) es polinómico y \(k\le N^\kappa L^{4B}\), con \(\kappa<1/2\), el coste tiene ahorro de potencia. El lema anterior, aplicado a los módulos de la **suma complementaria**, da
\[
 \sum_b\sup_{I}
 \left|\sum_{v\in I}\mu_H(v)B(m_v)\right|
 \ll_A PVL^{-A},
\tag{3}
\]
donde \(I\) recorre los subintervalos de la caja. Si \(Z=N^\alpha,\ Y=N^\beta,\ Q=N^\gamma\) y \(\alpha+\beta<\gamma\), la banda de \(j\) tiene anchura polinómica. Incluye términos con \(t=1\) y \(aj=m\asymp N\), que el corte \(aj\le D\) no alcanzaba.

Hay una versión para \(t\le T\), con \(T\) entero. Como \(t=s/a\), el umbral en (2) pasa a ser \(\max(A_j,s/(T+1))\). Si \(T+1\ge N/Q\), el complemento sigue teniendo \(q\le Q\). La condición nueva es \(m\ge q(T+1)\), un corte monótono que conserva la variación acotada. Así, (3) vale también con ese techo en \(t\), y por diferencia para bandas entre dos techos admisibles.

Para \(t\) aún más corto hay una cancelación exacta por el menor primo. Si \(p=P^-(s)\), emparejar \(d\) con \(pd\), para \(p\nmid d\), da
\[
 \sum_{\substack{a\mid s\\a>A}}\mu(a)
 =-\sum_{\substack{d\mid s,\ p\nmid d\\A/p<d\le A}}\mu(d).
\tag{4}
\]
Los únicos representantes que sobreviven en la suma original tienen \(a=pd\) y \(A<a\le pA\). Con \(A=A_j\), queda \(t\ge m/(j p A_j)\). Por ejemplo, si \(j p A_j\le N^{1-\sigma-\zeta}\), se retiran todos los términos con \(t<N^\zeta\) **junto con sus parejas**. El emparejamiento cambia \(t\) por \(pt\) o \(t/p\), así que esa cancelación no se puede atribuir a una caja diádica aislada de \(t\).

## Un único peso residual de signo conocido

Se puede simplificar más la correlación completa. Trabaje primero con \(R_D\) sin asterisco, es decir, con \(\Lambda(j)\) y sin exigir \(j\parallel m\). Sea \(R_D^{[1]}\) la misma expresión con corte \(a>1\) en lugar de \(a>Z\). Como \(ZY\le D\), toda tupla con \(1<a\le Z\) y \(aj>D\) cumple automáticamente \(j>Y\). Al sumar \(j\) mediante \(\sum_{j\mid u}\Lambda(j)=\log u\) se obtiene exactamente
\[
 R_D^{[1]}(m)-R_D(m)
 =\frac1{\log m}\left[
   \sum_{\substack{a\mid m\\1<a\le Z}}\mu(a)\log(m/a)
   -\sum_{\substack{aj\mid m\\1<a\le Z,\ aj\le D}}
       \mu(a)\Lambda(j)\right].
\tag{5}
\]
Aunque el lado izquierdo cambia términos con \(aj>D\), todos los módulos del derecho son cortos. En \(R_D^{[1]}\), el complemento para \(j\le Q\) usa \(aj\le\max(j,D)\le Q\). Para \(j>Q\) el umbral es \(1\), por lo que (2) da exactamente \(-\mathbf1_{m>j}\). Restaurando la condición de primo simple, el peso que queda es
\[
 \boxed{\displaystyle
 G_Q(m)=-\frac1{\log m}
       \sum_{\substack{Q<j<m\\j\ {\rm primo},\,j\parallel m}}\log j.}
\tag{6}
\]
Está entre \(-1\) y \(0\), y solo suma un número acotado de primos por valor de \(m\), ya que \(Q\) es polinómico. La capa con \(P^-(m/j)>Z\) tiene también ese signo. Si \(QZ^2\ge N\), en esa capa \(1<m/j<Z^2\), así que el cofactor áspero es primo. La reducción estrecha el rango a \(j>Q\) y elimina el divisor firmado \(a\). Puede redistribuir masa a valores con \(m/j\le Z\), por lo que no es un recorte del soporte original punto por punto.

El signo de (6) **no era el signo puntual de \(R_D^*\)**. Para un testigo, tome \(Z=Y=N^{1/5}\), \(D=N^{17/40}\), \(Q=N^{9/20}\), y primos impares distintos
\[
 u,v\asymp x^{1/2},\quad p,q\asymp x^{3/20},\quad j\asymp x^{7/10}.
\]
Con \(N=uv+pqj\) y \(r=d=\ell=1\), se tiene \((uv,N)=1\), \(N\asymp x\) y una caja auténtica del residuo. Para \(m=pqj\), el único primo elegible en (1) es \(j\), y el único divisor admisible es \(a=pq\), con \(t=1\). Por tanto, \(R_D^*(m)=+\log j/\log m\), mientras que \(G_Q(m)=-\log j/\log m\). La sustitución se justifica por el ahorro de las sumas cortas de (5), no por una desigualdad puntual.

## Términos cruzados

Denote por \(\mathcal C(F_1,F_2)\) la correlación real separada, con coeficiente \(\mu_H(n)\mu_H(v)\) y pesos \(F_1(m_n)F_2(m_v)\). Antes de restaurar los primos simples, escriba \(R_D=G_Q^{\Lambda}+E_Q\), donde \(G_Q^{\Lambda}\) es (6) con \(\Lambda\) y \(E_Q\) es la combinación corta anterior. Entonces, exactamente,
\[
 \mathcal C(R_D,R_D)-\mathcal C(G_Q^{\Lambda},G_Q^{\Lambda})
 =\mathcal C(E_Q,R_D)+\mathcal C(G_Q^{\Lambda},E_Q).
\]
Las dos cruces cuestan \(O_A(PV^2L^{-A})\). Fijados \(b\) y el otro índice, la separación deja a lo sumo dos intervalos para la suma con \(E_Q\), que tiene la cota de una pierna (3). En la otra pierna se tiene \(\sum_v|R_D(m_v)|\ll VL\) por la identidad de Vaughan y el conteo \(O(V/q+1)\) de divisores cortos, o \(\sum_v|G_Q^\Lambda(m_v)|\ll V\) por su cota puntual. Restaurar los primos simples tiene el coste de potencias descrito arriba. Así, el único bloque que queda en la caja es
\[
 \mathcal C(G_Q,G_Q)
\]
salvo \(O_A(PV^2L^{-A})\), sin volver a estimar la serie singular.

Una cota de una pierna para \(G_Q\), con valor absoluto **por \(b\)** y uniforme en el intervalo, sí cerraría esta correlación, porque la otra pierna tiene masa absoluta \(O(V)\). Una cancelación global sumada en \(b\) no controla los pesos de la otra pierna. Si se separa la capa áspera del resto de (6), siguen apareciendo sus dos cruces firmadas: el signo puntual de ambos pesos no elimina los signos de Möbius. Esa estimación para los primos \(j>Q\), además de la contribución de los módulos altos, sigue pendiente.

En (5) y en la versión con \(G_Q^\Lambda\), se mantiene la multiplicidad de \(\Lambda\) para divisores que son potencias primas. El caso \(m=j\) se excluye por la identidad de Möbius, y solamente al final se retorna a los divisores primos simples. No se hace un recorte puntual de todos los términos con \(t=1\).
