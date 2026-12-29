# Vaughan: eliminación puntual de los divisores cortos en la correlación de Tipo II

Resultado de Codex para el proyecto LUMINA. Se aplica a cada caja admisible y a cada N par grande. Si `D ≤ N^(−δ) min(V,√(PV))`, la parte corta de Vaughan se elimina con ahorro de cualquier potencia logarítmica en la correlación firmada. Queda un residuo de divisores compuestos largos, y no se demuestra Goldbach. [Centrado anterior](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/f6db513e165916abbfab1357b0c5a30d06833f4c).

## De primos a Vaughan

Escribo \(L=\log N\), \(H=hN\), \(\mu_H(v)=\mu(v)\mathbf1_{(v,H)=1}\) y \(m_v=N-kbv\). Trabajo en las cajas del residuo con \(P,V\ge N^\eta\), \(kPV\asymp N\), \((k,N)=1\) y \((b,H)=1\). Mantengo el corte \(m_v\ge N^{1-\sigma}\), con \(0<\sigma<1/2\), y la separación entre los dos índices. En el rango bajo, \(k=cg\le N^\kappa L^{4B}\), con \(\kappa<1/2\).

Antes de Cauchy, sustituyo \(\mathbf1_{m_v\ {\rm primo}}\) por \(F(m_v)=\Lambda(m_v)/\log m_v\). La diferencia en una potencia propia \(m_v=p^j\), \(j\ge2\), es \(1/j\). Para cada potencia y cada \(k\), la ecuación \(bv=(N-p^j)/k\) da a lo sumo \(\tau((N-p^j)/k)\) pares. Al deshacer la conmutación hay a lo sumo \(\tau(b)\) elecciones de \(u,\ell/g\). En la suma original completa, \(r,d,u,v,\ell\) dividen \(N-p^j\), por lo que incluso contando los pesos de criba el coste total es \(O_\nu(N^{1/2+\nu})\) para cualquier \(\nu>0\). En el segundo momento de una caja, el otro índice añade \(O(V)\) opciones. El coste \(O_\nu(VN^{1/2+\nu})\) tiene ahorro de potencia respecto de \(PV^2\), porque \(PV\asymp N/k\).

Elija cortes polinómicos \(Z_\mu,Z_\Lambda>1\) con \(Z_\mu Z_\Lambda\le D\) y \(Z_\Lambda<N^{1-\sigma}\). La identidad exacta es
\[
\Lambda=\Lambda_{\le Z_\Lambda}
+\mu_{\le Z_\mu}*\log
-\mu_{\le Z_\mu}*\Lambda_{\le Z_\Lambda}*1
+\mu_{>Z_\mu}*\Lambda_{>Z_\Lambda}*1.
\tag{1}
\]
Se obtiene de \(\log=\Lambda*1\) y \(\mu*1=\delta_1\). En los valores grandes, el primer sumando se anula. Agrupo en \(I_D(m)\) los dos términos Tipo I divididos por \(\log m\), más la porción del último término con \(aj\le D\). Así,
\[
F(m)=I_D(m)+R_D(m),\qquad
R_D(m)=\frac1{\log m}
 \sum_{\substack{ajt=m\\a>Z_\mu,\ j>Z_\Lambda\\aj>D}}
       \mu(a)\Lambda(j).
\tag{2}
\]
Cada sumando de \(I_D(m)\) está soportado en \(s\mid m\), \(s\le D\). Sus pesos son \(\mu(s)\log(m/s)/\log m\) o un coeficiente de tamaño a lo sumo \(\log s\) dividido por \(\log m\). Esta última cota usa \(\sum_{j\mid s}\Lambda(j)=\log s\) y que los dos conjuntos de factores que entran con signos opuestos son disjuntos. [Identidad de Vaughan](https://encyclopediaofmath.org/wiki/Vaughan_identity)

## Por qué se cierra el tramo Tipo I

La congruencia relevante es \(bv\equiv N\bar k\bmod s\). Es reducida: en las tuplas retenidas \((m_v,Nk)=1\), de modo que un divisor \(s\mid m_v\) es coprimo con \(Nk\). Promediar los módulos después de sumar **ambas** variables permite usar \(\sqrt{PV}\) como escala, en vez de aplicar una estimación individual a la progresión de \(v\).

Más precisamente, para cualquier \(|f(b)|\le1\) y para intervalos diádicos de escalas \(P,V\), vale
\[
\sum_{s\le D}\max_{(a,s)=1}\sup_x
\left|\sum_{\substack{bv\le x\\bv\equiv a\bmod s}}
 f(b)\mu_H(v)\right|\ll_A PVL^{-A}
\qquad\bigl(D\le \sqrt{PV}N^{-\delta}\bigr).
\tag{3}
\]
Las sumas en \(b,v\) pueden llevar subintervalos fijos de sus cajas.

Para verlo primero en rectángulos, la ortogonalidad de caracteres da productos de dos sumas, una en \(b\) y otra en \(v\). Si el conductor primitivo \(r\) es \(\le L^J\), la suma en \(v\) se acota por Davenport con \(\mu_{Hs}\) y un carácter de período \(r\). La uniformidad en \(Hs\le N^{O(1)}\) se obtiene de \(\mu_{Hs}=\mu*\mathbf1_{\{e:\,p\mid e\Rightarrow p\mid Hs\}}\). Para \(e\le\sqrt V\), se aplica Davenport a la fase dilatada y se suma \(1/e\ll L\) sobre esos divisores. Para \(e>\sqrt V\), la suma de \(1/e\) es \(\ll V^{-1/8}\exp(O(L^{1/4}))\). Descomponer el carácter de período \(r\) en clases solo cuesta una potencia de \(L\). [Cota uniforme de Davenport, ecuación (1.2)](https://www.impan.pl/shop/en/publication/transaction/download/product/91740?download.pdf)

Para conductores \(r\asymp R>L^J\), escriba \(s=rj\). Al inducir desde el carácter primitivo, se expanden las dos restricciones de coprimalidad mediante \(e_1,e_2\mid j\). Los divisores que comparten un primo con \(r\) aportan cero en el carácter primitivo. Para cada \(e_1,e_2\),
\[
 \sum_{\substack{j\le D/r\\[e_1,e_2]\mid j}}\frac1{\varphi(rj)}
 \ll \frac{L^2}{r[e_1,e_2]}.
\]
Cauchy y la criba grande multiplicativa para las sucesiones \(f(e_1 b')\) y \(\mu_H(e_2 v')\) acotan el bloque de conductores por
\[
 \frac{L^2}{R}\sum_{e_1,e_2}
 \frac{(P/e_1+R\sqrt{P/e_1})(V/e_2+R\sqrt{V/e_2})}{[e_1,e_2]}
 \ll L^2PV\left(\frac1R+\frac1{\sqrt P}+\frac1{\sqrt V}
                         +\frac R{\sqrt{PV}}\right).
\]
Las series en \(e_1,e_2\) convergen: al escribir \(e_1=gu,e_2=gv\) con \((u,v)=1\), el denominador tiene potencias al menos \(2\) en \(g\) y \(3/2\) en \(u,v\). La suma diádica ahorra cualquier potencia de \(L\) al elegir \(J\) grande y usar la holgura en \(D\). [Criba grande multiplicativa para caracteres primitivos](https://www.renyi.hu/~gharcos/large_sieve.pdf#page=2)

Para incluir \(bv\le x\), se divide el rectángulo en una cuadrícula de \(O(L^{2K})\) celdas. Las celdas completas se estiman por el resultado rectangular. En las celdas que cortan la frontera, fijada la variable de menor escala, la otra recorre una longitud \(O(\max(P,V)L^{-K})\). Como la clase es reducida, hay a lo sumo una progresión módulo \(s\) para esa variable. Sumando sus conteos triviales, el coste es \(O(PVL^{1-K}+\min(P,V)D)\). Esto prueba (3) uniformemente en \(x\).

Los pesos logarítmicos de \(I_D\), incluido el corte de valores grandes, tienen variación total acotada como funciones de \(bv\). Por sumación parcial en (3) y dualidad en \(f\), para cada intervalo fijo \(J\) de \(v\) se obtiene
\[
\sum_{b:(b,H)=1}
 \left|\sum_{v\in J}\mu_H(v) I_D(m_v)\right|\ll_A PVL^{-A}.
\]
También se puede tomar el supremo sobre \(J\) **dentro** de la suma en \(b\). Basta discretizar los extremos en una malla de paso \(VL^{-K}\). Para cada \(b\), el coste de un intervalo de ese tamaño es
\(\ll\sum_{s\le D}(VL^{-K}/s+1)\ll VL^{1-K}+D\). Aquí se usa el segundo límite \(D\le VN^{-\delta}\).

Esto elimina \(I_D\) en el segundo momento real. En efecto, \(\sum_v|I_D(m_v)|\ll VL+D\), y por (2) también \(\sum_v|R_D(m_v)|\ll VL\). En la identidad
\[
 F(m_n)F(m_v)-R_D(m_n)R_D(m_v)
 = I_D(m_n)F(m_v)+R_D(m_n)I_D(m_v),
\]
fijados \(b\) y el otro índice, la separación deja a lo sumo dos intervalos en la variable que lleva \(I_D\). El supremo recién demostrado acota ambos términos cruzados por \(O_A(PV^2L^{-A})\). El ahorro proviene de la suma firmada con \(\mu_H\); la otra variable y los coeficientes originales se conservan en la identidad.

## El bloque que queda

Se puede precisar (2) un poco más. **En el residuo basta tomar \(j\) primo y \(j\nmid at\)**. Los términos excluidos obligan a que \(m\) tenga un divisor \(p^e>Z_\Lambda\) con \(e\ge2\). Como \(m\equiv N\bmod k\), el número de tales \(m\le N\) es
\[
 \ll L\left(\frac Nk Z_\Lambda^{-1/2}+\sqrt N\right).
\]
Para cada potencia coprima con \(k\) se usa \(N/(kp^e)+1\) por el teorema chino del resto. La suma de los recíprocos se acota por intervalos diádicos. Cada \(m\) tiene a lo sumo \(\tau((N-m)/k)\) representaciones \(bv\), y \(|R_D(m)|\le\tau(m)\). Así, incluso en la correlación de dos residuos, la exclusión cuesta
\[
 O_\nu\!\left(VN^\nu L\left((N/k)Z_\Lambda^{-1/2}+\sqrt N\right)\right),
\]
con ahorro de potencia respecto de \(PV^2\).

Llame \(R_D^*\) a (2) con esa restricción adicional. Usando la sustracción local ya demostrada en la nota, el error centrado firmado se reduce, salvo \(O_A(PV^2L^{-A})\), a
\[
 \sum_{\substack{b,n,v\ \text{en la caja}\\
                  (b,H)=1,\ n,v\ \text{separados}}}
 \mu_H(n)\mu_H(v)\,R_D^*(N-kbn)\,R_D^*(N-kbv).
\]
Al abrir el producto quedan las dos ecuaciones
\[
 kbn+a_1j_1t_1=N,\qquad kbv+a_2j_2t_2=N,
\]
con \(a_i>Z_\mu\), \(j_i>Z_\Lambda\) primo, \(a_i j_i>D\), \(t_i\le N/D\) y los signos \(\mu(a_i)\). La condición \(a_i j_i>D\) deja precisamente los módulos fuera del tramo estimado en (3).

Ese resto tiene términos de tamaño uno en cajas auténticas. Tome \(r=d=\ell=1\), cuatro primos impares distintos \(u,v,p,q\asymp W\) y \(N=uv+pq\). Entonces \(N\) es par, \((uv,N)=1\), la caja está en el residuo y \(m=pq\asymp N\). Con cortes de exponentes estrictamente menores que \(1/2\), las dos factorizaciones supervivientes son \((a,j,t)=(p,q,1),(q,p,1)\), y dan \(R_D^*(pq)=-1\). Por tanto, el resto requiere cancelación en la suma. La cota superior firmada \(O_A(PV^2/L^{2A+1})\) para ese bloque, su recombinación con los coeficientes de criba y la contribución de los módulos altos siguen pendientes para el criterio puntual de Goldbach.

**Precisiones de la revisión.** Las dos disposiciones de la cuadrícula se aplican a cajas diádicas positivas; los intervalos frontera están contenidos en una banda de anchura proporcional a la malla en la variable de mayor escala. El sumando `+1` por módulo se absorbe por `D ≤ √(PV)N^(−δ)` en el corte hiperbólico y por `D ≤ VN^(−δ)` al tomar el máximo por intervalo dentro de la suma en `b`. La existencia de términos no nulos no impone el signo del total. En particular no se afirma un ahorro para las cajas de módulos altos del problema original.
