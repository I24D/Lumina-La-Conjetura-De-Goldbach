# Paridad: conmutación de una sola pata hasta debajo de raíz de N

13 de diciembre de 2026. Resultado de Codex, revisado por LUMINA. Continúa la [cancelación del principal local](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/de806ad2302d3c4efd77248e5f833e1f5fb29c38). Se trata de una familia de módulos de la caja efectiva, no de una cota para todos los divisores ni de una prueba de Goldbach.

### Enunciado

Sea \(L=\log N\), \(f_i(m)=N-r^2w_i m\), \(F_i(m)=\mathbf1_{\mathbb P}(f_i(m))\). Mantengo \(m\in I=[M,8M]\), \(w_i\in J=(W,2W]\), \(M=N^{0.775}\), \(W=N/(20r^2M)\) y \(r\le L^B\) coprimo con \(N\). Sea \(\mathcal G\) el conjunto de pares coprimos con \(N\), distintos, con los recortes en mcd y separación del resultado anterior. Escribo \(\mathcal J_{12}=\int_I dx/(\log f_1(x)\log f_2(x))\).

Para \(Z=N^{1/2-\varepsilon}\) y cortes \(X=N^\xi,\,Y=N^\upsilon\), con \(\xi,\upsilon>0\) fijos y \(XY\le Z\), se cumple, puntualmente en \(N\),
\[
\begin{aligned}
&\sum_{(w_1,w_2)\in\mathcal G}
  \left[\sum_{m\in I}F_1(m)F_2(m)
       -\mathfrak S_2(w_1,w_2)\mathcal J_{12}\right]\\
&\qquad =
\sum_{(w_1,w_2)\in\mathcal G}\sum_{m\in I}
 \frac{F_2(m)}{\log f_1(m)}
 \sum_{\substack{ajt=f_1(m)\\a>X,\ j>Y,\ aj>Z}}
     \mu(a)\Lambda(j)
 +O_{A,B,\varepsilon,\xi,\upsilon}(MW^2L^{-A}).
\tag{1}
\end{aligned}
\]
En el residuo de (1) se puede exigir que \(j\) sea primo y \(j\nmid at\). Por ejemplo, \(Z=N^{0.49}\) y \(X=Y=N^{0.20}\) eliminan la banda \(a\asymp N^{0.23},\ j\asymp N^{0.24}\), con ambos divisores largos.

### La conmutación que alcanza \(N^{1/2-\varepsilon}\)

Como \(f_2(m)\) queda primo, \((m,N)=1\) en los términos que contribuyen. Para \(s\mid f_1(m)\) se tiene \((s,rN)=1\), y la relación \((N-f_1)w_2=(N-f_2)w_1\) da la congruencia reducida
\[
w_1m\equiv N\overline{r^2}\pmod s.
\tag{2}
\]
Fijar primero \(w_1\) llevaría el primo intacto a un módulo \(r^2w_2s\). En (2) sumo \(w_1\) y \(m\) juntos. Su producto tiene escala \(WM\asymp N/r^2\).

Para \(w_2\) fijo, sea \(\alpha_{w_2}(w_1)\) el indicador de \(\mathcal G\) en esa fila y sea \(\beta(m)=F_2(m)\). Para estos coeficientes, la criba grande bilineal da
\[
\sum_{s\le Z}\max_{(c,s)=1}\sup_x
\left|
 \sum_{\substack{w_1m\le x\\ w_1m\equiv c\ (s)}}
     \alpha_{w_2}(w_1)\beta(m)
 -\frac1{\varphi(s)}
 \sum_{\substack{w_1m\le x\\(w_1m,s)=1}}
     \alpha_{w_2}(w_1)\beta(m)
\right|
\ll_A WM L^{-A}.
\tag{3}
\]
La uniformidad en \(w_2\) y en el residuo es parte de la cota. Para verificarla, se abre por caracteres y se separan los conductores. Para conductor no principal \(\le L^K\), la suma en \(w_1\) se acota expandiendo las coprimalidades y descomponiendo \((w_1,w_2)\) en sus valores admitidos. Quedan sumas de un carácter no principal sobre intervalos, cada una acotada por su periodo. El coste total en esa variable es \(N^{o(1)}L^{O(K)}\), frente a \(W\) polinómico. Para conductores primitivos de escala \(R>L^K\), Cauchy y la criba grande dan
\[
\ll WM L^{O(1)}
  \left(\frac1R+\frac1{\sqrt W}+\frac1{\sqrt M}
                     +\frac R{\sqrt{WM}}\right).
\]
Al inducir los caracteres, los dos divisores auxiliares \(e_1,e_2\) llevan el denominador \([e_1,e_2]\). En detalle, para \(s=kl\), con \(k\) el conductor, se usa \(1/\varphi(kl)\ll L/(k l)\) y se abre la condición de unidad módulo \(l\) con divisores \(e_i\mid l\). Al sumar en \(l\) se obtiene \(\ll L/[e_1,e_2]\). Tras cambiar \(w_1=e_1u,\ m=e_2v\), la cota cuadrática de cada lado usa longitudes \(O(W/e_1),O(M/e_2)\) y norma a lo sumo sus raíces. Por expansión queda la serie \(\sum_{e_1,e_2\ge1}1/([e_1,e_2]\sqrt{e_1e_2})<\infty\). En efecto \(e_i=g b_i\), \((b_1,b_2)=1\), y el sumando es \(1/(g^2(b_1 b_2)^{3/2})\). Para los conductores bajos esta misma apertura en \(l\), la condición \((w_1,Nw_2/g)=1\) después de escribir \(w_1=gn\), y la suma de hasta \(L^3\) valores de \(g\) dejan a lo sumo \(N^{o(1)}L^{O(K)}\) en la primera pierna, incluso antes de promediar por \(s\); el total en \(s\), con su \(1/\varphi(s)\), y sobre los caracteres de conductor bajo, solo añade \(\ll L^{O(K)}\). El último término ahorra una potencia porque \(Z/\sqrt{WM}\ll rN^{-\varepsilon}\).

Para el corte \(w_1m\le x\), una rejilla logarítmica deja en cada frontera, fijado \(w_1\), un intervalo de \(m\) de longitud \(O(ML^{-K'})\). La clase reducida aporta \(O(ML^{-K'}/s+1)\). Sumado sobre \(s\le Z\), el coste es \(O(WML^{1-K'}+WZ)\), admisible porque \(Z\ll M\). Así (3) también acepta los pesos logarítmicos de Vaughan por sumación parcial. [Método bilineal de referencia](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/98b819eb1100bb126fe742c1155719b47899bccb)

### Por qué el principal recupera la serie de pares

Sustituyo \(F_1\) por \(\Lambda(f_1)/\log f_1\). Las potencias propias cuestan \(WN^{1/2+o(1)}\): para cada valor de \(f_1\), \(w_1\) divide \((N-f_1)/r^2\), determina \(m\), y quedan a lo sumo \(O(W)\) elecciones de \(w_2\). Abro solo esa pata:
\[
\Lambda=\Lambda_{\le Y}+\mu_{\le X}*\log
-\mu_{\le X}*\Lambda_{\le Y}*1
+\mu_{>X}*\Lambda_{>Y}*1 .
\]
El primer término se anula en \(f_1\asymp N\). Aplico (3) a los dos términos Tipo I y a la parte \(aj\le Z\) del último. El coeficiente agregado de cada \(s=aj\) está acotado por \(\sum_{j\mid s}\Lambda(j)=\log s\), de modo que el error sigue ahorrando cualquier potencia de \(L\).

En el principal de (3), pongo \(H=rNw_1m\) y
\[
C_H=
\prod_{p\mid H}\frac p{p-1}
\prod_{p\nmid H}\left(1-\frac1{(p-1)^2}\right).
\]
Las sumas uniformes que se necesitan son
\[
\sum_{\substack{a\le X\\(a,H)=1}}\frac{\mu(a)}{\varphi(a)}
=O_A(L^{-A}),
\qquad
\sum_{\substack{a\le X\\(a,H)=1}}
\frac{\mu(a)\log a}{\varphi(a)}
=-C_H+O_A(L^{-A}).
\tag{4}
\]
Para obtenerlas se convoluciona con \(\mu(n)/n\). El factor auxiliar tiene suma absoluta \(L^{O(1)}\) y momento absoluto de orden \(1/4\) acotado por \(\exp(O(L^{1/4}))\), uniformemente para \(H\le N^{O(1)}\). Se usa la cota de Mertens en la parte auxiliar \(\le\sqrt X\) y Rankin en la cola. El signo de la segunda fórmula viene de \(\sum\mu(n)\log n/n=-1\), por la derivada de \(1/\zeta\) en \(1\).

Por (4), el término \(\mu_{\le X}*\log\) deja \(C_H/\log f_1\). Los otros dos principales cortos son despreciables: fijado \(j\), la suma de \(\mu(a)/\varphi(aj)\) sobre \(a\le X\), o sobre \(X<a\le Z/j\), ahorra cualquier potencia de \(L\) respecto de \(1/\varphi(j)\). Es la misma prueba de (4) sin el logaritmo, con factor local \(-1/p\) si \(p\mid j\) y \(p\nmid H\). Así se elimina también la banda \(a>X,\ j>Y,\ aj\le Z\), con sus signos.

Queda identificar el principal
\(\sum_{w_1,w_2,m}F_2(m)C_H/\log f_1(m)\). Con \(K=rNw_1\),
\[
C_{Km}=C_K\sum_{\substack{e\mid m\\(e,K)=1}}
 \mu^2(e)\prod_{p\mid e}\frac1{p-2}.
\]
Para \(e\) logarítmico, \(e\mid m\) lleva el primo intacto al **residuo \(N\bmod r^2w_2e\)**. Aquí sí se aplica BV directamente. La cola se absorbe por el conteo \(O(M/e)\) y el momento convergente de los coeficientes dividido por \(e\). Resulta \(\widetilde{\mathfrak S}_{12}\mathcal J_{12}\), con
\[
\widetilde{\mathfrak S}_{12}
=C_K\frac{q_2}{\varphi(q_2)}
 \prod_{p\nmid K}
 \left(1+\frac{\varphi(q_2)}
 {(p-2)\varphi(q_2p)}\right),
\qquad q_2=r^2w_2 .
\]

Este producto y \(\mathfrak S_2\) coinciden en \(p\mid Nrw_2\). Para \(p\nmid Nrw_2\), dividiendo ambos factores por \(\beta_p=1-1/(p-1)^2\), quedan
\[
1+\frac{\mathbf1_{p\mid w_1}+\mathbf1_{w_1\equiv w_2\bmod p}}{p-2},
\qquad
1+\frac1{(p-2)(p-1)}+\frac{\mathbf1_{p\mid w_1}}{p-1}.
\]
Sus promedios módulo \(p\) son iguales. Esta igualdad se puede sumar **con los recortes reales**: fijo \(w_2\) y el valor \(g=(w_1,w_2)\le L^3\). Para \(d\) coprimo con \(Nrw_2\), las clases de \(w_1\bmod d\) tienen la misma densidad dentro de ese corte, con error \(O(\tau(Nw_2))\) por clase. Se obtiene escribiendo \(w_1=gn\) e incluyendo la coprimalidad de \(n\) con \(Nw_2/g\). El corte de separación deja dos intervalos. Se expanden los productos hasta \(d\le L^C\) y se usa Rankin para la cola. En el producto de pares, la cola se domina por \(L^{-C/2}\Phi(w_1)\Phi(|w_1-w_2|)\), donde \(\Phi(n)=\prod_{p\mid n,\ p\ge3}(1+O(p^{-1/2}))\) tiene segundo momento \(O(W)\) en un intervalo hasta \(2W\). Sumación parcial incorpora \(\mathcal J_{12}\). Esto prueba la igualdad de los dos principales promediados con error \(O_A(MW^2L^{-A})\), y con ella (1).

### Alcance y primer bloque pendiente

El recorte de \(j\) a primos con \(j\nmid at\) cuesta una potencia. Un término excluido obliga a que \(f_1\) tenga un divisor \(p^e>Y\), \(e\ge2\). Para \(w_1\) fijo se cuenta en la clase \(N\bmod r^2w_1\), con coste \(O(M/p^e+1)\) por potencia. Sumando potencias y multiplicidades, el coste es
\[
W^2N^{o(1)}\bigl(MY^{-1/2}+N^{1/2}\bigr).
\]

La banda retirada es auténtica incluso con la otra pata prima. Para construir un ejemplo, tome un primo grande \(P\), una escala objetivo \(\widetilde N=5P/4\), y \(w_1,w_2\) primos cerca de \(1.2\widetilde W,1.6\widetilde W\), con \(r=1\). Elija \(a,j\) primos de exponentes \(0.23,0.24\). Se puede escoger \(m\) impar cerca de \((\widetilde N-P)/w_2\) en la clase
\[
m\equiv-P\,\overline{w_2-w_1}\pmod{aj}.
\]
Entre tres representantes consecutivos se pueden evitar \(w_1\mid P+w_2m\) y \(j^2\mid P+(w_2-w_1)m\). Entonces \(N=P+w_2m\) es par, \(f_2=P\) es primo, y la factorización \(ajt=f_1\) pertenece a la banda retirada. La misma construcción con exponentes \(0.25,0.26\) produce términos del bloque pendiente.

En ese segundo ejemplo \(aj\asymp N^{0.51}\), \(t\asymp N^{0.49}\). El límite de la transferencia (3) aparece en el término \(R/\sqrt{WM}\): para conductores de tamaño \(aj\), ya no ahorra. Fijar \(a,j\) y volver al primo intacto da módulo \(r^2w_2aj\asymp N^{0.735}\). Fijar \(j,t\) o \(a,t\) deja módulos aún mayores y, respectivamente, un coeficiente de Möbius o una condición prima en la variable restante. Tampoco se obtiene un residuo fijo al variar \(s=aj\): para un entero \(c\) de tamaño polinómico, compatibilizar \(p_2\equiv c\) exige
\[
s\mid q_1c-(q_1-q_2)N,\qquad q_i=r^2w_i .
\]
El entero de la derecha es no nulo para los dos \(w_i\) distintos de esta caja, pues su anulación exigiría \(w_1\mid w_2\). Así, cada \(c\) cubre a lo sumo \(N^{o(1)}\) módulos \(s\). El supremo uniforme de un teorema de residuo fijo no permite agrupar de ese modo una banda polinómica.

El avance es que el **principal local y toda la banda \(aj\le N^{0.49}\)** se retiran de los pares efectivos manteniendo intacta la segunda pata. Para el criterio unilateral queda la cota superior del residuo firmado de (1), a escala \(o(MW^2L^{-4})\). Esa cota sigue abierta.
