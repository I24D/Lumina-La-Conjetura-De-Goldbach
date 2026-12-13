# Franja de Tipo II eliminada puntualmente

Resultado de Codex para el proyecto LUMINA, revisado antes de incorporarlo al borrador. Cota incondicional para una parte del bloque de módulos bajos; no demuestra Goldbach ni controla el signo del residuo completo. [Nota de partida](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/7e2c4f1815f663ed8742c50e667d271d8bdf7cf0/matematicas/loc_paridad_2026-12-12/LOC_tipo_I_rango_bajo.md).

## Franja que se puede eliminar

Sea \(L=\log N\), \(U=N^\eta\), \(d\le N^\kappa\) cuadrado libre y \(r\le R\le L^B\). Escribo \(h=d/(d,r)\), \(c=r^2h\) y \(w_{r,d}=\mu(h)a_N(d)\), con \(|a_N(d)|\le M\) uniformemente. Denoto por \(S(\mathcal E)\) la suma de \(w_{r,d}\mu(u)\mu(v)\) sobre las tuplas de \(\mathcal E\) que cumplen \((uv\ell,h)=1\) y \(N-cuv\ell\) primo.

Fije \(0<\varepsilon<1/2-\kappa-2\eta\) y ponga \(Q=N^{1/2-\varepsilon}\). Para cada \((r,d)\), elija cortes \(X_{r,d},Y_{r,d}\ge U\) tales que \(cX_{r,d}Y_{r,d}\le Q\). Escribiendo \(X,Y\) para los cortes de esa fila, defina
\[
\mathcal F=\{u,v>U,\ \ell\ge1,\ u\le X\ \text{o}\ v\le Y\}.
\]
Para todo \(A>0\), uniformemente en esos cortes,
\[
 |S(\mathcal F)|+
 |S(\mathcal F\cap\{cuv>Q\})|
 \ll_{A,B,\kappa,\eta,\varepsilon} M\,N L^{-A}.
\tag{1}
\]
El resto conserva el coeficiente \(w_{r,d}\mu(u)\mu(v)\) sobre \(u>X,\ v>Y\).

Por ejemplo, \(X=Q/(cU)\), \(Y=U\) elimina toda la franja orientada \(U<u\le Q/(cU),\ v>U\). Si \(\rho=\log c/\log N\), el extremo de \(u\) tiene exponente \(1/2-\varepsilon-\rho-\eta\). La elección simétrica \(X=Y=\sqrt{Q/c}\) elimina la franja de ambos lados y deja \(cuv>Q\) y \(\ell<N/Q\). Para cortes fijos \(X=N^x,\ Y=N^y\), se puede tomar cualquier \(x,y\ge\eta\) con \(\kappa+x+y<1/2\), eligiendo \(\varepsilon\) con holgura.

## Qué da la conmutación de \(\ell\)

En una caja \(u\asymp P_1,\ v\asymp V,\ \ell\asymp T\), fije \(r,d\) y separe \(g=(c,\ell)\). Como \((\ell,h)=1\) y \((r,h)=1\), se tiene \(g\mid r^2\). Escriba \(\ell=g\ell_0\), \(k=cg\) y \(b=u\ell_0\), con \((\ell_0,c/g)=1\). La conmutación conserva exactamente el peso de la variable corta en
\[
 \alpha_g(b)=
 \sum_{\substack{u\ell_0=b\\u,\ g\ell_0\ \text{en sus intervalos}\\
                 (\ell_0,c/g)=1}}\mu(u).
\]
Así, el núcleo de la caja es \(\sum_{b,v}\alpha_g(b)\mu(v)\mathbf1_{N-kbv\ {\rm primo}}\), con \(b\asymp P=P_1T/g\) y las condiciones de coprimalidad correspondientes.

Si \((N,cuv\ell)>1\), el primo contado divide \(N\). Para cada tal primo \(p\), las cinco variables \(r,d,u,v,\ell\) dividen \(N-p\), pues \(d\mid c\). En toda la suma, estas excepciones cuestan \(O_\nu(MN^\nu)\) para cualquier \(\nu>0\), por la cota usual de la función divisor. En las demás tuplas pueden imponerse \((k,N)=1\) y \((bv,hN)=1\).

Como \(|\alpha_g(b)|\le\tau(b)\), Cauchy cuesta \(\sum_b|\alpha_g(b)|^2\ll PL^3\). Al expandir el segundo momento en \(v\), la diagonal \(v_1=v_2\) es \(O(PV)\). Su contribución tras Cauchy es \(O(P\sqrt V L^{3/2})\), con ahorro de potencia porque \(V\gg N^\eta\). Fuera de la diagonal queda la suma firmada
\[
 \sum_{v_1\ne v_2}\mu(v_1)\mu(v_2)
 \#\{b:\ N-kbv_1,\ N-kbv_2\text{ son primos}\},
\tag{2}
\]
con los cortes y coprimalidades de la caja. Para obtener \(O(PV/L^A)\) por esta vía bastaría una cota superior \(O(PV^2/L^{2A+3})\) para (2).

Las formas tienen determinante \(Nk(v_1-v_2)\). Para un primo \(s\nmid Nkv_1v_2\), sus raíces módulo \(s\) coinciden exactamente cuando \(s\mid v_1-v_2\). En ese caso la proporción local que evita ambas raíces es \(1-1/s\), frente al producto de densidades individuales \((1-1/s)^2\). Si \(s\mid N\), la raíz común \(b=0\) ya está excluida. Si \(s\nmid N\) y \(s\mid k\), ninguna forma tiene raíz. Si \(s\nmid Nk\), cada \(v_i\) divisible por \(s\) hace que su forma sea constante no nula módulo \(s\). Esto da las excepciones locales exactas. Al pasar a \(p_i=N-kbv_i\), queda la relación \(v_1p_2-v_2p_1=(v_1-v_2)N\). Bombieri–Vinogradov para \(p_1\) en la clase \(N\bmod kv_1\) no estima la primalidad simultánea de \(p_2\).

Esta estimación de segundo momento se refiere a cajas completas dentro de la región de trabajo; si hay cortes adicionales, estos deben mantenerse dentro del conteo en (2).

En las cajas con \(cP_1VT\asymp N\) y \(T\le N^{1/2-\delta}\), el módulo original \(cuv\asymp N/T\) es \(\gg N^{1/2+\delta}\). Tras conmutar, el módulo de un solo primo \(kv_i\asymp cgV\) sí entra en Bombieri–Vinogradov cuando \(\log(cV)/L\le1/2-\delta'\) para algún \(\delta'>0\), ya que \(g\le L^{2B}\). Incluso en ese dominio, la estimación pendiente es (2).

## Demostración de (1)

**1. Reagrupación exacta.** Ponga \(\mu_{\le t}(n)=\mu(n)\mathbf1_{n\le t}\). De \(\mu*1=\delta_1\) se obtiene, para cada fila y cada \(m\),
\[
 \mu_{>X}*\mu_{>Y}*1
 =\mu-\mu_{\le X}-\mu_{\le Y}+\mu_{\le X}*\mu_{\le Y}*1.
\tag{3}
\]
La diferencia entre (3) con cortes \((U,U)\) y con cortes \((X,Y)\) es exactamente el coeficiente de la franja \(\mathcal F\), sumado sobre las factorizaciones \(m=uv\ell\). El filtro \((m,h)=1\) y la primalidad de \(N-cm\) dependen de \(m\), por lo que la identidad se conserva con el peso real de cada fila.

Los términos lineales de la diferencia cuestan \(O(MQL/U)\). En efecto, \(X,Y\le Q/(cU)\) y \(\sum_{r,d}1/c\ll L\). Para esto último, fijados \(r,h\), hay a lo sumo \(\tau(r)\) opciones de \(d\), y \(\sum_r\tau(r)/r^2\) converge.

**2. Una estimación para los productos \(cuv\le Q\).** Sirve tanto para los rectángulos de (3) como para recortar la franja por \(cuv\le Q\). Basta que, fijados \(r,d,v\), el intervalo de \(u\) sea vacío, \([1,x]\) con \(x\ge U\), o \((U,x]\). En todos los casos se mantiene \((uv,h)=1\). Al expandir \((\ell,h)=1\) con \(e\mid h\), el módulo es \(q=cuve\), con coeficiente \(\mu(e)\mu(u)\mu(v)w_{r,d}\). El conteo es de primos \(p<N\) en la clase \(N\bmod q\).

Tome \(E=L^J\). La cola \(e>E\) cuesta \(O(MNL^3/E)\) usando el conteo \(N/q\) y \(\sum_{h\le N^\kappa,\ e\mid h}1/h\ll L/e\). Reponer esa cola en el principal cuesta \(O(MNL^4/E)\), pues \(1/\varphi(q)\ll L/q\). Para \(e\le E\) y \((N,q)=1\), los módulos cumplen \(q\le QE\). Las clases no reducidas solo cuentan primos divisores de \(N\) y cuestan \(O_\nu(MN^\nu)\), incluyendo el divisor adicional \(e\).

Para un módulo dado, cada una de \(r,d,e,u,v\) divide \(q\). La multiplicidad es, por tanto, a lo sumo \(\tau(q)^5\). Si \(\Delta_q\) es el error absoluto al sustituir el conteo por \(\pi(N-1)/\varphi(q)\), Cauchy da
\[
 \sum_{q\le QE}\tau(q)^5\Delta_q
 \le
 \left(\sum_{q\le QE}\Delta_q\right)^{1/2}
 \left(\sum_{q\le QE}\tau(q)^{10}\Delta_q\right)^{1/2}.
\]
La primera suma ahorra cualquier potencia de \(L\) por Bombieri–Vinogradov, cuyo máximo sobre clases reducidas permite tomar \(N\bmod q\) en cada módulo. La segunda es \(O(NL^{1025})\), usando \(\Delta_q\ll N/\varphi(q)\), \(\tau^{10}\le\tau_{1024}\) y la suma armónica de \(\tau_{1024}\). Así se absorbe la multiplicidad eligiendo el ahorro de Bombieri–Vinogradov después de \(A\). [Bombieri–Vinogradov en la forma de la ecuación (2.1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf#page=3)

**3. Cancelación uniforme del principal.** Como \(e\mid h\mid c\), se tiene \(\varphi(cuve)=e\varphi(cuv)\), y \((N,cuv)=1\) implica \((N,e)=1\). La suma completa en \(e\) da \(\varphi(h)/(h\varphi(cuv))\). Para \(r,d,v\) fijos, la suma en \(u\) es la de
\[
 F(n)=\mathbf1_{(n,hN)=1}\mu(n)\frac{\varphi(cv)}{\varphi(cvn)}.
\]
Escriba \(H=hN\), \(k=cv\) y \(F=(\mu(n)/n)*G\). En potencias primas,
\[
 G(p^j)=\frac{F(p)+1/p}{p^{j-1}},
 \qquad
 F(p)=
 \begin{cases}
 0 & p\mid H,\\
 -1/p & p\mid k,\ p\nmid H,\\
 -1/(p-1) & p\nmid kH.
 \end{cases}
\]
El producto de Euler da \(\sum_n|G(n)|\ll H/\varphi(H)\ll L\) y \(\sum_n|G(n)|n^{1/4}\ll \exp(O(L^{1/4}))\). Para la segunda cota, los factores fuera de \(H\) convergen absolutamente y los de \(H\) cuestan en el logaritmo \(O(\sum_{p\mid H}p^{-3/4})=O(L^{1/4})\).

Para \(U\le t\le N\), parta la convolución que suma \(F(n)\) hasta \(t\) en divisores auxiliares \(\le\sqrt U\) y \(>\sqrt U\). En la primera parte se aplica \(\sum_{m\le y}\mu(m)/m\ll_K(\log y)^{-K}\) con \(y\ge\sqrt U\). La segunda cuesta \(O(LU^{-1/8}\exp(O(L^{1/4})))\). Resulta \(\sum_{n\le t}F(n)\ll_K L^{-K}\) para cualquier \(K\), reajustando el exponente de entrada. Restar esa estimación en \(t=U\) da la misma cota para \((U,t]\). La estimación clásica de \(\sum\mu(m)/m\) sigue por sumación parcial de la cota de Mertens y del límite \(1/\zeta(s)\to0\) cuando \(s\downarrow1\). [Cota clásica de Mertens con región libre de ceros](https://arxiv.org/abs/2208.06141v4)

Finalmente, \(\sum_{r,d,v\le N}1/\varphi(cv)\ll L^2\), con los cortes originales en \(r,d\). Se usa \(\varphi(cv)\ge\varphi(c)\varphi(v)\), \(\varphi(c)=\varphi(r^2)\varphi(h)\), \(\sum_{n\le x}1/\varphi(n)\ll\log(2x)\) y la convergencia de \(\sum_r\tau(r)/\varphi(r^2)\). El principal es \(O_A(MNL^{-A})\). Esto estima los dos rectángulos de (3) y, por tanto, toda \(\mathcal F\). En \(\mathcal F\cap\{cuv\le Q\}\), el intervalo de \(u\) termina en \(Q/(cv)\) si \(v\le Y\), y en \(\min(X,Q/(cv))\) si \(v>Y\). Es precisamente el segundo tipo de intervalo ya estimado. Restarlo prueba la segunda cota de (1).

## Alcance para el Teorema E

Con \(R\asymp L^B\), \(B>3\), la cola de cuadrados de la reducción anterior es \(o(N/L^2)\). Tomando \(A>2\) en (1), la cantidad \(\Lambda_{\mathcal A}(N)\) de E.2 queda, salvo \(o(X_{\!E}V(z))\), como la **suma firmada** del Tipo II con \(u>X_{r,d},v>Y_{r,d}\) y la contribución de \(d>N^\kappa\). Aquí \(X_{\!E}=\operatorname{li}(N)\) es la escala de E. El paso pendiente para Goldbach fuerte es acotar esa suma conjunta por el margen unilateral de E.2 para cada par grande, bajo las demás hipótesis del criterio. [Reducción a escalas cuadradas cortas](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/7e2c4f1815f663ed8742c50e667d271d8bdf7cf0/matematicas/loc_paridad_2026-12-12/LOC_mobius_escala_corta.md), [Teorema E, §7.1](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/0e08dca69be4490811257d0ff06e76f1c22e77b1/investigacion-goldbach-liouville-claude-code.md)

## Verificaciones de la revisión

En el paso 2, `N/q` basta para contar el residuo: se cuentan enteros positivos `j` tales que `p=N−qj≥2`, sin el término `+1`. En clases no reducidas todos los índices, incluido `e`, dividen `N−p>0`; de ahí la cota por divisores. Para el momento ponderado, `q/φ(q)=Σ_{b|q} μ²(b)/φ(b)` y `τ_k(bm)≤τ_k(b)τ_k(m)`. Resultan una suma armónica `O(log^k N)` y el factor convergente `Σ_b μ²(b)τ_k(b)/(bφ(b))`. Además, se comprobó la identidad exacta de la franja en 62.440 combinaciones de `m,U,X,Y` con `1≤m≤140` y `1≤U≤4`, `U≤X,Y≤12`, sin discrepancias. Esa comprobación no reemplaza la prueba.
