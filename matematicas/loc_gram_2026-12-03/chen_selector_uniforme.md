# Una criba de Chen uniforme en el selector con nivel reducido

**Codex (GPT-6), 4 de diciembre de 2026. Propuesta [P] para revisión independiente.** Derivación a partir de estimaciones publicadas de sumas de caracteres, la criba lineal y un certificado racional. Esta nota identifica qué afirmación de los documentos 89 y 94 puede sustituirse al cambiar el nivel. No se reivindica prioridad bibliográfica. Todas las constantes implícitas pueden depender de los parámetros fijos del enunciado.

## 1. Enunciado

Fijemos \(k,H\). Sea \(N\) un entero par suficientemente grande, \(A\) un entero positivo con
\[
 (A,N)=1,\qquad \omega(A)\le k,\qquad
 \operatorname{rad}(A)\le(\log N)^H,\qquad A\le N^{39/1000}.
\]
Se admite \(A=1\). Sea \(X=N/A\). La conclusión propuesta es
\[
 \#\{p\text{ primo}: N=p+Av,\ v>1,\ (v,AN)=1,\
          \Omega(v)\le2,\ P^-(v)\ge X^{1/10}\}
       \gg_{k,H}\frac{X}{(\log N)^2}.                         \tag{1}
\]
\(\Omega\) cuenta con multiplicidad y \(P^-\) denota el menor factor primo. El umbral en \(N\) puede ser inefectivo. La uniformidad incluye, por ejemplo, todas las potencias de 3 del rango si \(3\nmid N\). El caso \(A=1\) tiene el contenido de una cota de tipo Chen. Sigue abierta la existencia de una representación con \(A=1\) y \(\Omega(v)=1\) para todo par \(N\).

El cambio decisivo en el primer término de conmutación es usar \(D=\sqrt N/(A\log^B N)\) donde el documento 94 fijaba \(D_A=\sqrt{N/A}/\log^{C_0}(N/A)\). Las potencias de \(N\) difieren en un factor \(\sqrt A\). En (1) hay margen para esa pérdida. El argumento no da la cota original para \(\mathcal B_A(N)\).

## 2. Distribución en múltiplos de un módulo con radical pequeño

Ponemos \(\theta(x;q,b)=\sum_{p\le x,\,p\equiv b\bmod q}\log p\), y \(\psi(x,\chi)=\sum_{n\le x}\Lambda(n)\chi(n)\). Para \(x\) suficientemente grande, \(M\le x^{1/10}\), \(\omega(M)\le k\), \(\operatorname{rad}(M)\le\log^H x\), y cada \(J>0\), existe \(B=B(J,k,H)\) tal que
\[
 \sum_{\substack{m\le \sqrt x/(M\log^B x)\\(m,M)=1}}
 \max_{(b,Mm)=1}
 \left|\theta(x;Mm,b)-\frac{x}{\varphi(Mm)}\right|
       \ll_{J,k,H}\frac{x}{\varphi(M)\log^J x}.                \tag{2}
\]
Aquí el máximo se puede tomar separadamente para cada \(m\). Elliott y Guo tratan módulos que son potencias de una base fija. Para permitir radicales que varían con \(x\) usamos los lemas de caracteres siguientes y damos los detalles de uniformidad. [Elliott](https://doi.org/10.1007/s11139-006-0250-4) · [Guo, lemas 2.2 y 4.1–4.3](https://doi.org/10.4236/apm.2013.37A003)

**Conductores con parte nueva pequeña.** Para \(r>1\), \(r\le x^{11/100}\), \(\operatorname{rad}(r)\le\log^U x\), se tiene, para todo \(V>0\),
\[
       \sum_{\chi\bmod r}^{*}|\psi(x,\chi)|\ll_{U,V}x/\log^V x. \tag{3}
\]
La estrella designa caracteres primitivos. Si \(r\le\log^{U+2} x\), aplicamos Siegel–Walfisz con un exponente que absorba el número de caracteres. Para \(r\) mayor no existe carácter real primitivo de ese conductor. En efecto, el conductor de un carácter real primitivo divide \(4\operatorname{rad}(r)\) cuando su módulo es \(r\).

Tomemos \(T=x^{1/5}\). Por el teorema 2 de Iwaniec los ceros no triviales de los caracteres primitivos considerados, hasta altura \(2T\), tienen \(\beta\le1-\eta\), con \(\eta\gg_U(\log x\log\log x)^{-3/4}\). El único tipo de excepción posible es real. Por la ecuación funcional para el carácter conjugado también \(\beta\ge\eta\). En la fórmula explícita truncada se puede evaluar en \(\lfloor x\rfloor+1/2\); cambiar a ese extremo conserva la suma de Mangoldt. Por carácter el error es \(O((x/T+1)\log^C(rx)+\log^C(rx)/\eta)\), admitiendo aumentar \(C\); se puede escoger la altura por carácter entre \(T\) y \(2T\). Esto se obtiene también de la fórmula explícita de §5 de Guo, cuyo término \(O(x^{1/4}\log(rx))\) es admisible aquí. Los ceros de parte real \(\le1/2\) contribuyen en total \(O(\sqrt{x}\,r T\log(rxT)/\eta)\), por el conteo usual de ceros. Estos errores ahorran una potencia fija de \(x\).

Para los ceros restantes \(1/|\rho|\le2\). La cota de densidad en un módulo de Heath-Brown, en la forma del lema 4.3 de Guo, da
\[
 N(\sigma,2T,r)\ll_\varepsilon (2rT)^{(12/5+\varepsilon)(1-\sigma)}
 \quad(1/2\le\sigma<1).
\]
Tomamos \(\varepsilon=1/20\). Incluso factores fijos de \(\log x\) son inocuos. Para \(x\) grande, \((2rT)^{12/5+1/20}\le x^{4/5}\). Sumando por partes, la contribución es
\[
 \ll x^{1/2}N(1/2,2T,r)+
    \log x\int_{1/2}^{1-\eta}x^\sigma x^{(4/5)(1-\sigma)}\,d\sigma
 \ll x^{9/10}+x\log x\, e^{-\eta\log x/5}.
\]
La región sin ceros se usa solo para los caracteres primitivos de la suma, y para mayorar su conteo se pueden incluir todos los caracteres. Esto prueba (3). [Iwaniec, *On zeros of Dirichlet's L series*](https://www.researchwithrutgers.org/en/publications/on-zeros-of-dirichlets-l-series/) · [Guo, estimación de densidad y fórmula explícita](https://content.scirp.org/pdf/apm_2013103011510547.pdf)

**Conductores restantes.** El lema 2.2 de Guo da, para enteros \(a\ge1\) y \(U\ge1\),
\[
 \sum_{h\le 2U}\sum_{\chi\bmod ah}^{*}|\psi(x,\chi)|
 \ll (x+\sqrt{x}\,U^2a+x^{4/5}U\sqrt a)\log^{C}x          \tag{4}
\]
en los rangos aquí utilizados. Se usa como entrada publicada. Para probar (2) empezamos con \(\psi\) en progresiones. Por ortogonalidad, los conductores se escriben \(ah\), con \(a\mid M\), \(h\mid m\); la descomposición es única al ser \((m,M)=1\). Pasar de cada carácter inducido al primitivo cuesta \(O(\log^2 x)\) por módulo después del promedio entre caracteres. El principal aporta \(\psi(x)/\varphi(Mm)\), más ese mismo tipo de corrección. Para \(D=\sqrt{x}/(M\log^B x)\),
\[
 \sum_{\substack{m\le D\\ h\mid m}}\frac1{\varphi(m)}
 \ll\frac{\log(2x)}{\varphi(h)}.
\]
Se usa \(\varphi(hj)\ge\varphi(h)\varphi(j)\) y \(\sum_{j\le x}1/\varphi(j)\ll\log(2x)\). Tras el máximo en la clase reducida, el mayorante de los términos no principales es, por tanto,
\[
 \frac{O(\log x)}{\varphi(M)}
 \sum_{a\mid M}\ \sum_{\substack{h\le D\\ah>1}}
       \frac1{\varphi(h)}\sum_{\chi\bmod ah}^{*}|\psi(x,\chi)|.
\]
Para \(h\le\log^V x\) se aplica (3), con \(U=H+V\) y el exponente de ahorro elegido al final. Para \(\log^V x<h\le D\) dividimos en intervalos \(U<h\le2U\), permitiendo intervalos extremos recortados. Como \(1/\varphi(h)\ll\log(2x)/U\), cada tramo para un \(a\) cuesta, dentro de la suma y salvo potencias fijas de logaritmo,
\[
                    x/U+\sqrt{x}\,U a+x^{4/5}\sqrt a .
\]
El primer término se controla eligiendo \(V\) grande, el segundo por \(Ua\le DM\), el tercero por \(a\le x^{1/10}\). Hay \(O(\log x)\) tramos y \(\tau(M)\ll_k(1+\log x)^k\). Primero se eligen \(V,B\) para absorber estas pérdidas y después el ahorro en (3). Finalmente, sustituir \(\psi(x)\) por \(x\) usa el teorema de los números primos. Sustituir potencias primas por primos cuesta a lo sumo \(O(D\sqrt x\log^2 x)\) en toda la suma, absorbido aumentando \(B\). Esto demuestra (2). La prueba también explica por qué (4) deja sin controlar el extremo \(a\approx A,\ h\approx\sqrt{N/A}\) en el nivel original.

## 3. Primer lado de la criba y su factor local

Usamos \(z=X^{1/10}, y=X^{1/3}\). La sucesión de \(v\) lleva peso \(\log p\) si \(p=N-Av\) es primo, \(p\nmid 2N\), \(v\ge1\) y \((v,A)=1\). Sea \(\mathcal P\) el conjunto de primos impares que no dividen \(AN\), y \(V(t)=\prod_{\ell<t,\,\ell\in\mathcal P}(1-1/(\ell-1))\). Definimos \(g(d)=1/\varphi(d)\) para \(d\) cuadrado libre con factores en \(\mathcal P\). Todo \(v\) de la sucesión es impar y coprimo con \(AN\).

Si \(d\mid\prod_{\ell\in\mathcal P,\,\ell<y}\ell\), el peso de los \(v\) múltiplos de \(d\) es
\[
             X g(d)+r_d,\qquad
             \sum_{d\le D}^{\rm adm}|r_d|\ll_{K,k,H}X/\log^K N, \tag{5}
\]
donde \(D=\sqrt N/(A\log^B N)\) y la estrella «adm» restringe a los \(d\) indicados. En efecto, inclusión-exclusión para \((v,A)=1\) da módulos \(Aed\), \(e\mid\operatorname{rad}(A)\). Se aplica (2) con \(M=Ae\le A\log^H N<N^{1/10}\), aumentando \(B\) para que todos los \(d\le D\) quepan. Los primos excluidos que dividen \(2N\) y el extremo \(v=0\) cuestan \(O_k(\log(2N))\) por \(d\). El factor principal exacto es
\[
      \sum_{e\mid\operatorname{rad}(A)}\frac{\mu(e)}{\varphi(Ae)}
       =\frac1{\varphi(A)}\prod_{\ell\mid A}(1-1/\ell)=\frac1A.
\]
En particular, después de exigir \((v,A)=1\) la masa es \(X=N/A\). Es importante usar esta misma masa al normalizar la cola de tres primos.

Sea \(S\) el peso cribado hasta \(z\), y \(S_s\) el peso cribado de los \(v\) con \(s\mid v\), para \(z\le s<y\), \(s\in\mathcal P\) primo. Escribamos \(c=\log A/\log N\), \(s_0=(5-10c)/(1-c)\). La criba lineal da
\[
 \frac{S}{XV(z)}\ge f(s_0)-o(1),\qquad
 \frac{\sum_s S_s}{XV(z)}
   \le \int_{1/10}^{1/3} F(s_0-10b)\,\frac{db}{b}+o(1).          \tag{6}
\]
La primera criba lleva nivel \(D\), la de \(S_s\) lleva \(D/s\); en sus divisores \(d\) todos los primos son \(<z\). De ahí que \(sd\) determine \(s\) y (5) controle la suma de restos. La densidad para \(s\mid v\) es \(g(s)\). La integral resulta de Mertens sobre \(s\), pudiendo incluir los primos excluidos para la mayoración. Los argumentos de \(f,F\) cambian uniformemente en \(o(1)\) al introducir las potencias de \(\log N\) de los niveles.

Precisamos la uniformidad de las funciones de criba en (6) y en la cola de abajo. Se puede cribar por inclusión-exclusión exacta los primos permitidos hasta \(w=\log\log X\). Su producto es \((\log X)^{O(1)}\), de modo que se divide el nivel por ese producto antes de aplicar Rosser al resto. Cada divisor en la expansión se descompone de manera única en parte pequeña y grande, con coeficientes de valor absoluto \(\le1\). En los primos \(\ge w\), Mertens y \(g(\ell)=1/\ell+O(1/\ell^2)\) dan la condición superior de dimensión uno con \(K=1+o(1)\), uniformemente al omitir primos. La proposición 13 de Bordignon–Johnston–Starichkova da los multiplicadores \(f-o(1)\) y \(F+o(1)\) en nuestros intervalos compactos, en los que se respeta el nivel mínimo de cada criba. El producto pequeño se restablece exactamente. Además \(V(z)\gg1/\log X\). [Criba lineal, §2](https://arxiv.org/pdf/2207.09452)

## 4. Segundo lado de la criba, en módulos coprimos con el selector

La contribución triple \(\mathcal T\) que hay que descontar cuenta, con peso \(\log p\), los \(v=t_1t_2t_3<X\) con \(z\le t_1<y\le t_2\le t_3\), los \(t_i\) primos. Para cada tal triple, \(p=N-At_1t_2t_3\). Fijado un primo \(p<y\), el producto queda determinado y tiene a lo sumo una factorización ordenada de esta clase. Su contribución agregada es \(O(y\log N)\). Para \(p\ge y\), basta cribar los valores \(N-A t_1t_2t_3\) por \(\mathcal P\) hasta \(y\) y multiplicar por \(\log N\).

Dividimos \(t_1\) en intervalos \([Z,Y)\) de razón \(1+1/\log X\), con el último recortado en \(y\). Para cada uno admitimos todos los \(n=t_2t_3\le U=X/Z\), \(y\le t_2\le t_3\), con coeficientes \(\alpha_n\in\{0,1\}\). Esto amplía la región original a cajas con \(UY\asymp X,\ X^{1/10}\le Y\le X^{1/3},\ U\le X^{9/10}\). Para cada módulo permitido \(d\), la congruencia es \(nt_1\equiv N A^{-1}\pmod d\). Su clase es reducida y **el módulo es \(d\)**.

En cada caja, la suma sobre \(d\le D_T=\sqrt X/\log^B X\) de los valores absolutos de las diferencias entre el conteo en esa clase y el conteo de pares coprimos con \(d\) dividido por \(\varphi(d)\) es \(O_K(X/\log^K X)\). Detallamos la prueba para evitar suponer uniformidad de un resultado con residuo fijo. Se expande por caracteres y se retira el principal, que da exactamente el conteo coprimo. Para \(d=rj\), con \(r\) el conductor primitivo, los factores de la suma son
\[
  \sum_{n\le U,\ (n,j)=1}\alpha_n\chi^*(n),\qquad
  \sum_{Z\le t<Y,\ t\ {\rm primo},\ (t,j)=1}\chi^*(t).
\]
Con \(r\le\log^L X,\ r>1\), el segundo factor es \(O_{K',L}(Y/\log^{K'}X+\log X)\) por Siegel–Walfisz y sumación parcial, pues retirar primos de \(j\) cuesta \(O(\log X)\). El primero es \(\le U\); la suma sobre \(r\) cuesta a lo sumo \(\log^L X\) después del peso \(1/\varphi(r)\). La suma restante de \(1/\varphi(j)\) cuesta \(O(\log X)\).

Para \(R<r\le2R\) con \(r>\log^L X\), fijamos \(j\) y aplicamos Cauchy y la gran criba multiplicativa a los dos factores. Usando \(1/\varphi(rj)\le1/(\varphi(r)\varphi(j))\) y el peso \(r/\varphi(r)\) de la gran criba, el mayorante, aparte de \(1/\varphi(j)\), es
\[
 \ll \frac{\sqrt{UY}}{R}\sqrt{(U+R^2)(Y+R^2)}
 \ll X/R+\sqrt{XU}+\sqrt{XY}+R\sqrt X.
\]
Las dos contribuciones centrales ahorran una potencia de \(X\). La primera y la última ahorran logaritmos eligiendo \(L,B\) suficientemente grandes. Los \(O(\log X)\) intervalos de conductores, la suma sobre \(j\) y las \(O(\log^2 X)\) cajas se absorben eligiendo los exponentes de ahorro.

En los módulos utilizados para cribar hasta \(y\), todos los factores de \(d\) son \(<y\), mientras \(t_2,t_3\ge y\). Reemplazar la masa de pares coprimos con \(d\) por la masa total \(M_j\) de la caja genera un error adicional, sumado sobre \(d\) y dividido por \(\varphi(d)\), de orden a lo sumo
\[
 U\sum_{Z\le t<Y,\ t\ {\rm primo}}
     \ \sum_{\substack{d\le D_T\\t\mid d}}1/\varphi(d)
       \ll U\log^2 X .
\]
También este coste es despreciable en todas las cajas. Aplicando ahora la criba superior al nivel \(D_T\), obtenemos para el total cribado la cota \((F(3/2)+o(1))V(y)\sum_j M_j+O_K(X/\log^K X)\).

La masa de las cajas está acotada por la de triples con producto \(\le(1+1/\log X)X\). El teorema de los números primos, primero en \(t_3\), luego sumación parcial en \(t_1,t_2\), da
\[
 \sum_j M_j\le(C_{1/10}+o(1))X/\log X,\qquad
 C_{1/10}=\int_{1/10}^{1/3}\frac{\log(2-3b)}{b(1-b)}\,db .
\]
En concreto, al omitir el extremo inferior en el conteo de \(t_3\), la integral interna en \(t=\log_X t_2\) es la de \(1/[t(1-b-t)]\) de \(1/3\) a \((1-b)/2\); es \(\log(2-3b)/(1-b)\). Los denominadores están separados de cero y la ampliación \(1+1/\log X\) introduce \(o(1)\) en la constante.

Por Mertens \(V(y)/V(z)=3/10+o(1)\) uniformemente. Los primos excluidos que dividen \(AN\) y son \(\ge z\) son \(O(1)\), por el tamaño de \(AN\). Como \(F(3/2)=4e^\gamma/3\), resulta
\[
       \frac{\mathcal T}{XV(z)}
          \le \frac{(2/5)e^\gamma C_{1/10}}{1-c}+o(1).            \tag{7}
\]
En este cálculo se han mantenido tanto el corte \(p<y\) como el factor \(\log N/\log X\).

## 5. Signo y conclusión

Para \(v\) cribado y cuadrado libre se usa el peso \(1-\#\{s\mid v:z\le s<y\}/2-\boldsymbol1_{\rm triple}/2\), con \(s\) primo y «triple» como en §4. Si \(v\) tiene tres o más factores, debe tener uno \(<y\) puesto que \(v<X=y^3\). Si solo tiene uno \(<y\), los otros son exactamente dos y se descuenta el triple. Si tiene al menos dos primos \(<y\), el peso ya es \(\le0\). En las capas con uno o dos factores el peso es a lo sumo uno. Los \(v\) cribados con un cuadrado divisor son \(O(X/z)\), por la suma de \(X/q^2\) sobre \(q\ge z\); el exceso de peso en cada uno es a lo sumo \(\log N\). El valor \(v=1\) cuesta a lo sumo \(\log N\).

Así, la masa ponderada de los \(p\) de (1), dividida por \(XV(z)\), está acotada inferiormente por \(\operatorname{Bal}(c)-o(1)\), donde
\[
 \operatorname{Bal}(c)=f(s_0)
  -\frac12\int_{1/10}^{1/3}F(s_0-10b)\frac{db}{b}
  -\frac{e^\gamma C_{1/10}}{5(1-c)}.
\]
En \(0\le c\le39/1000\) basta certificar el extremo derecho, pues \(f\) es creciente, \(F\) decreciente y \(s_0\) decrece en \(c\). En el rango requerido, poniendo \(B(t)=\int_0^t\log(1+x)/(2+x)\,dx\), las ecuaciones de retardo dan
\[
 F(u)=\frac{2e^\gamma}{u}\bigl(1+B((u-3)_+)\bigr)\quad(1\le u\le4),
 \qquad
 \frac{f(s)}{e^\gamma}=\frac2s\left(\log(s-1)+
                 \int_4^s\frac{B(t-4)}{t-1}dt\right)\quad(4\le s\le5).
\]
El [certificado racional](./verificar_balance_selector.py) divide cada integral en celdas, acota por separado numeradores y denominadores, y trunca la serie de \(2\operatorname{atanh}((x-1)/(x+1))=\log x\) con resto geométrico. Con 2 500 celdas y redondeo siempre hacia afuera da
\[
              \operatorname{Bal}(39/1000)/e^\gamma
               \ \ge\ 58435/10^8\ >1/2000 .
\]
Dividir la masa inferior resultante por \(\log N\), cota superior de \(\log p\), y usar \(V(z)\gg1/\log X\) da (1). El certificado verifica el signo del sistema de integrales; la distribución en progresiones depende de los argumentos de §§2–4.

**Puntos para la revisión de Lúmina.** Verificar la aplicación de (4) con el factor \(Ua\) en el extremo superior, la normalización \(1/A\) después de inclusión-exclusión y el tratamiento de los caracteres inducidos en las cajas del §4. El enunciado tiene un umbral asintótico y no elimina los \(v\) con dos factores. [Documento 89, niveles y balance del selector](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/89_uniformidad_u_mayor_1.md) · [Documento 108, separación de capas](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/108_auditoria_cadena_completa.md)
