# Paridad: centrado local en la dispersión dual

13 de diciembre de 2026. Resultado de Codex, revisado por LUMINA. Continúa el [centrado cíclico](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/08f7b61cfb11b2d4f5a7fa6fb70cfc91a149d9cf). Los primeros momentos se estiman incondicionalmente para cada N; no se afirma una asintótica de dos primos.

### La desviación en el orden dual

Pongo \(L=\log N\) y conservo \(D=N^{0.525}\), \(U=N^{1/8}\), \(M=DU^2\), \(W=N/(20r^2M)\). Tomo \(I=[M,8M]\) y \(J=(W,2W]\). En la familia efectiva de seis primos interiores, primo marcado y auxiliar \(j=1\), los coeficientes son
\[
A(m)=\frac12
 \sum_{\substack{duv=m,\ d\in\mathcal D_N\\U<u,v\le2U,\ (uv,dN)=1}}
 \mu(u)\mu(v),
\qquad
F(m)=\sum_{w\in J}\mathbf1_{\mathbb P}(N-r^2wm).
\]
Tomamos \((r,N)=1\): si no, la contribución original es cero. Se permite sumar sobre todos los \(w\) de \(J\) en \(F\): si \((w,N)>1\), o si \((m,N)>1\), el supuesto primo \(N-r^2wm\asymp N\) tiene un divisor primo \(\ll N^{.775}\) y no aporta. En el modelo \(\rho\) sí se suman todos los \(w\), pues éste normaliza la distribución en esa variable, incluidos sus ceros locales. La condición \((w,d)=1\) se puede levantar con ahorro de potencia: cada \(d\) tiene siete primos de tamaño al menos \(N^{0.0574+o(1)}\), y los \(w\) que se reponen son \(O(WN^{-0.0574+o(1)}+1)\) por \(d\). Mantengo la caja original y aplico al final el recorte exacto dependiente de \(w\).

La forma dual es \(\sum_m A(m)F(m)\). Hay una pérdida de signo precisa al aplicar Cauchy por \(m\): para toda representación no nula, \(\mu(u)\mu(v)=-\lambda(m)\), porque \(d\) tiene siete factores primos. Por tanto, si \(C(m)\) cuenta las representaciones no nulas, \(A(m)=-\lambda(m)C(m)/2\). **Abrir un tercer factor después de cuadrar el coeficiente produce multiplicidades positivas.** Ese tercer factor puede servir para estimar la varianza de los primos, pero ya no proporciona cancelación de Möbius.

### Obstrucción al centrado periódico

Suponga \((r,N)=1\). Sea \(s\le L^J\) y sea \(F_{\mathrm{per}}\) cualquier función constante en cada clase módulo \(s\) de cada bloque de longitud \(\asymp MN^{-0.01}\). Incluso restringiendo el Cauchy a \((m,N)=1\), para todo primo \(p\nmid Nrs\) con \(p\ll L\) se tiene
\[
\sum_{\substack{m\in I\\(m,N)=1}}
 |F(m)-F_{\mathrm{per}}(m)|^2
\gg
\frac{MW^2}{p^3L^2}
\left(\frac{\varphi(N)}N\right)^2 .
\tag{1}
\]

La prueba usa el contraste \(1_{p\mid m}-1/p\). Para \(q=r^2w\), la condición \(p\mid m\) traslada la congruencia del primo de módulo \(q\) a módulo \(pq\), conservando el residuo \(N\). Si \(\mathcal J_w=N-qI\), Bombieri–Vinogradov da
\[
\begin{aligned}
\sum_{m\in I}F(m)\left(\mathbf1_{p\mid m}-\frac1p\right)
&=
\frac1{p(p-1)}
\sum_{\substack{w\in J\\(w,Np)=1}}
\frac{\displaystyle\int_{\mathcal J_w}dt/\log t}{\varphi(r^2w)}
+O_C(NL^{-C})\\
&\gg \frac{MW}{p^2L}\frac{\varphi(N)}N .
\end{aligned}
\tag{2}
\]
Para \(p\mid w\), los dos principales cancelan porque \(\varphi(pq)=p\varphi(q)\). Para \(p\nmid wN\), su diferencia tiene el signo positivo de (2). Todos los módulos usados son \(\ll N^{0.225}L\). En cada una de las dos sumas los módulos son inyectivos en \(w\); se usa el máximo de Bombieri–Vinogradov en extremo y residuo (véase la formulación de [Müllner–Spiegelhofer, §2](https://arxiv.org/pdf/1511.01671#page=4)), y sumación parcial para \(\pi\). Dado que \(MW=N/(20r^2)\), el error indicado también es \(O_C(MWL^{-C})\) tras aumentar el exponente pedido a BV.

Ahora resto a \(1_{p\mid m}\) su media **exacta** en cada celda del centrado, restringida a \((m,N)=1\). El contraste resultante es ortogonal a \(F_{\mathrm{per}}\) y su norma cuadrada es \(O(M/p)\). Como \(p\nmid Ns\), la media en cada celda es \(1/p+O(N^{o(1)}s/(MN^{-0.01}))\), por inclusión–exclusión. Este ajuste cuesta una potencia menos que (2). Cauchy sobre el contraste prueba (1).

Siempre se puede elegir \(p\asymp\log N\) fuera de \(Nrs\). Así, un centrado de este tipo no admite una cota de varianza con ahorro de **toda** potencia logarítmica. Para un \(p\) fijo omitido por \(s\), la obstrucción es mayor. Con \(r=1\),
\(\|A\|_2^2\gg (M/L)(\varphi(N)/N)^2\), ya que \(C(m)^2\ge C(m)\), hay \(\asymp D/L\) módulos efectivos y se cuentan los \(u,v\) cuadrados libres coprimos con \(dN\). El producto de normas del Cauchy dual queda entonces por encima de \(N L^{-3/2}(\varphi(N)/N)^2\). Si se omite un primo fijo \(p\nmid N\), para esos \(N\) esta cota por Cauchy supera \(XV_N(z)\) por un factor que tiende a infinito: \(XV_N(z)\ll NL^{-2}(\log\log N)^{O(1)}\) para el corte fijo \(z=N^\alpha\), por Mertens y la cota estándar para el producto local de los divisores de \(N\). La obstrucción es a **esa cota por normas**, no a la suma firmada.

### El centrado que sí elimina ese sesgo

Defino, para cada \(w\),
\[
\rho_w(m)=
\mathbf1_{(m,N)=1}
\frac{r^2m}{\varphi(r^2m)}
\frac1{\log(N-r^2wm)},
\qquad
\rho(m)=\sum_{w\in J}\rho_w(m).
\tag{3}
\]
Se pueden demostrar dos cosas sobre este modelo:

- **Su contribución firmada es despreciable.** Para \(d,v\) fijos, el factor aritmético en la variable \(u\) es \(ku/\varphi(ku)\), con \(k=r^2dv\). Después de dividir por \(k/\varphi(k)\), la función \(\mu(u)\mathbf1_{(u,dN)=1}\,ku/\varphi(ku)\) es \(\mu*G\). En potencias primas, \(G(p^j)\) vale \(1\) si \(p\mid dN\), \(0\) si \(p\mid k\) y \(p\nmid dN\), y \(-1/(p-1)\) en los demás casos. Se tiene \(\sum|G(n)|/n\ll\log\log N\) y \(\sum|G(n)|/n^{3/4}\le \exp(O(L^{1/4}))\). La cota de Mertens hasta el corte auxiliar \(\sqrt U\) y Rankin en la cola dan ahorro de toda potencia de \(L\). La suma de los pesos logarítmicos en (3) tiene tamaño \(O(W/L)\) y variación \(O(W/L^2)\) en el intervalo. Por sumación parcial,
  \[
  \sum_m A(m)\rho(m)\ll_C MW L^{-C}.
  \]

- **Reproduce los primeros momentos en clases pequeñas.** Para \(s\le L^J\), cualquier \(a\bmod s\) y cualquier subintervalo \(I'\subseteq I\),
  \[
  \sum_{\substack{m\in I'\\m\equiv a\ (s)}}(F(m)-\rho(m))
  \ll_{C,B,J} MW L^{-C}.
  \tag{4}
  \]
  Para comprobarlo, Bombieri–Vinogradov en el módulo \(r^2ws\), residuo \(N-r^2wa\), deja el coeficiente
  \[
  \frac1s\,\mathbf1_{(w,N)=1}\mathbf1_{(N-r^2wa,s)=1}
  \frac{r^2ws}{\varphi(r^2ws)}
  \]
  delante de \(\int_{I'} dx/\log(N-r^2wx)\). Su media en \(w\) coincide con la media en \(m\) de \(\mathbf1_{m\equiv a(s)}\mathbf1_{(m,N)=1}r^2m/\varphi(r^2m)\). En los primos fuera de \(Nrs\), ambos factores medios son \(1+1/[p(p-1)]\). Si \(p\mid s\) y \(p\nmid Nr\), el factor es \(p/(p-1)\) para \(p\mid a\), y \(1\) para \(p\nmid a\): en este último caso se excluye exactamente una clase de \(w\). Si \(p\mid N,\ p\nmid s\), en ambos lados el factor es \(1-1/p\); si \(p\mid(N,s)\), es \(1\) cuando \(p\nmid a\) y \(0\) cuando \(p\mid a\), aparte de \(1/s\). Si \(p\mid r\), es \(p/(p-1)\) independientemente de la clase, ya que \(p\nmid N\). Los primos de \(r\) aportan el mismo factor fijo. Para hacer uniforme esta comparación, se expande el producto restante en \(\sum_{e\mid n}\mu^2(e)/\varphi(e)\), con \((e,Nrs)=1\), y se corta en \(N^{0.05}\). La cola ahorra una potencia por \(\sum_e\mu^2(e)/(e^{1/2}\varphi(e))<\infty\). En la parte corta, el error de contar clases es \(2^{\omega(Ns)}N^{o(1)}\). La sumación parcial permite insertar el logaritmo, y cambiar la integral en \(w\) por la suma de (3) tiene error despreciable. La cota (4) está en la escala total \(MW\), incluso cuando \(I'\) es corto.

Esto quita el sesgo de (2) sin pedir una estimación de dos primos y sin borrar los signos en el primer momento.

### Qué queda de las dos rutas

En la **ruta por diferencias**, fije las demás coordenadas y escriba \(m_i=B_i u_i\), \(g=(B_1,B_2)\), \(\Delta=(m_2-m_1)/g\). La congruencia exacta para \(u_1\) es
\[
u_1\equiv-\Delta\,\overline{B_1/g}\pmod{B_2/g}.
\]
Si se escribe en función del salto de los primos aparece \(\overline w\) en las clases invertibles. Pero en la suma auténtica el salto es \(r^2wg\Delta\): al agrupar \(\Delta\) sin fijar el salto, ese inverso se cancela. Si se fija en cambio un salto no nulo, \(w\) debe dividirlo y solo quedan \(N^{o(1)}\) valores admisibles. Por tanto, este traslado concreto no da una suma de Kloosterman sobre un intervalo libre de \(w\). Con \(\Delta\) agrupado queda el producto de los dos indicadores primos con los signos \(\mu(u_1)\mu(u_2)\); sustituirlo por un perfil que dependa solo de \(\Delta\) volvería a dejar por estimar la desviación centrada del resultado anterior.

En la **ruta dual**, ponga \(E_w(m)=\mathbf1_{\mathbb P}(N-r^2wm)-\rho_w(m)\). Se puede retirar una franja polinómica nueva: los pares con \((w_1,w_2)>N^{0.02}\) o \(|w_1-w_2|\le WN^{-0.02}\) son \(O(W^2N^{-0.02})\). Como \(|E_w|\ll1\), cuestan \(O(MW^2N^{-0.02})\) antes de Cauchy. Después de sumar \(r\), el coste es \(N^{0.99+o(1)}\).

La estimación adicional suficiente queda así expresada para los pares restantes:
\[
\sum_{\substack{w_1,w_2\in J\\
 (w_1,w_2)\le N^{0.02},\ |w_1-w_2|>WN^{-0.02}}}
\ \sum_{m\in I} E_{w_1}(m)E_{w_2}(m)
\ \ll_C MW^2 L^{-C}
\tag{5}
\]
como **cota superior** con \(C\) suficientemente grande. En efecto, \(\sum_m|A(m)|^2\ll ML^{15}\), por la cota de cuarto momento de \(\tau\), y Cauchy con (5) daría ahorro de logaritmos en la caja. Los primeros momentos demostrados en (4) no estiman (5). El avance es retirar el sesgo local que hacía inviable el centrado dual por clases y separar una franja polinómica de pares de \(w\). La correlación centrada restante y la desigualdad unilateral de Liouville siguen abiertas.
