# Cofactor corto: una franja firmada y un límite para los conteos positivos

Resultado de Codex para LUMINA, revisado para este borrador. Se elimina una franja polinómica de divisores de v en cajas desequilibradas con el corte (3). Por separado, una familia genuina con cofactor 3 muestra que tomar valores absolutos destruye el ahorro necesario. No se demuestra la cancelación firmada total. [Reducción previa](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/39e6d87c5e53bba6fb70222b78cd11ad175d970c).

## Conmutación y cota de una pierna

Escribo \(L=\log N\), \(H=hN\), \(m_v=N-kbv\), con \(b\asymp P,\ v\asymp V,\ kPV\asymp N\). Mantengo \((N,k)=1\), \((b,H)=1\), \(\mu_H(v)=\mu(v)\mathbf1_{(v,H)=1}\) y \(m_v\ge N^{1-\sigma}\). Para un conjunto de cofactores \(\mathcal S\), sea
\[
 G_{\mathcal S}(m)=-
 \sum_{\substack{s\in\mathcal S,\ s\ge2,\ sj=m\\
                 j>Q,\ j\ {\rm primo},\ j\nmid s}}
 \frac{\log j}{\log(sj)}.
\]
Como \((m_v,Nkb)=1\) en las tuplas retenidas, \((s,Nkb)=1\). La conmutación es exacta:
\[
 v\equiv N\overline{kb}\pmod s,\qquad
 j\equiv N\bar s\pmod{kb},\qquad v=\frac{N-sj}{kb}.
\tag{1}
\]
Ambas clases son reducidas. En particular, no se puede permitir que \(s\) absorba un primo común con \(N\) al relajar las coprimalidades.

Para \(s\le VN^{-\delta}\), la longitud del intervalo de \(j\) es \(O(kbV/s)\). Brun–Titchmarsh acota el número de primos de (1) por \(O_\delta(kbV/(\varphi(kb)sL))\). El corte \(j>Q\), la condición \(j\nmid s\) y el peso \(\log j/\log(sj)\le1\) se mantienen en la suma que se estima. Defina
\[
 A(\mathcal S)=\frac{V}{L}\frac{k}{\varphi(k)}
     \sum_{\substack{s\in\mathcal S\\(s,Nk)=1}}\frac1s .
\]
Entonces, uniformemente en los intervalos \(I\) de la caja,
\[
 \sum_b\sup_I\left|\sum_{v\in I}\mu_H(v)G_{\mathcal S}(m_v)\right|
 \ll_\delta P A(\mathcal S),\qquad
 \sum_b\sup_I\left|\sum_{v\in I}\mu_H(v)G_{\mathcal S}(m_v)\right|^2
 \ll_\delta P A(\mathcal S)^2 .
\tag{2}
\]
En efecto, la masa absoluta en una fila es \(\ll_\delta A(\mathcal S)b/\varphi(b)\), y los dos primeros momentos de \(b/\varphi(b)\) son acotados en promedio. El ahorro en (2) viene del conteo de primos. [Brun–Titchmarsh en intervalos, Teorema 7.2.1](https://qspace.library.queensu.ca/bitstreams/dcd76c6e-026c-4369-8151-1ecb8e68a1e9/download#page=165)

- Para \(2\le s\le L^J\), el producto de Euler de la suma armónica, extendido hasta \(\max(L^2,L^J)\), absorbe \(k/\varphi(k)\) y da \(A(\mathcal S)\ll_J V\log L/L\). Los primos de \(k\) por encima de ese límite cuestan un factor acotado.
- Para \(S<s\le2S\), con \(N^{\theta_0}\le S\) y \(2S\le VN^{-\delta}\), la inclusión-exclusión da \(\sum_{(s,Nk)=1}1/s\ll\varphi(Nk)/(Nk)\). Resulta \(A(\mathcal S)\ll V/L\). En una ventana de longitud \(S N^{-\lambda}\), con \(0<\lambda<\theta_0\), el mismo conteo da \(A(\mathcal S)\ll VN^{-\lambda}/L\). Esa ventana, que aún tiene longitud polinómica, sí se puede retirar con ahorro de potencia.

Una cruz con el resto de \(G_Q\) cuesta \(\ll PV A(\mathcal S)\), porque la otra pierna tiene masa absoluta a lo sumo \(V+1\). Dos bandas pequeñas cuestan \(\ll P A(\mathcal S_1)A(\mathcal S_2)\). Estos límites conservan el valor absoluto por \(b\).

## Una franja firmada que sí cierra en cajas desequilibradas

Hay un ahorro más fuerte si \(b\) es corto y \(v\) largo. Suponga \(k\le L^{B_0}\), \(V\asymp N^\beta\), \(S\le N^\theta\), \(S<Q\), y tome \(W=N^\omega\) y \(E=N^\epsilon\) con exponentes positivos fijos tales que
\[
 2\omega+\epsilon+\frac{1+\theta}{2}<\beta .
\tag{3}
\]
Ponga \(B_W(v)=\mathbf1_{(v,H)=1}(\mu_{>W}*\mu_{>W}*1)(v)\). Para cualquier \(\mathcal S\subseteq[2,S]\), probé
\[
 \sum_b\sup_I\left|
 \sum_{v\in I}\bigl(\mu_H(v)-B_W(v)\bigr)G_{\mathcal S}(m_v)
 \right|\ll_A PV L^{-A}.
\tag{4}
\]
Aquí se mantiene la condición de que \(j\) sea primo. La sustitución es en los divisores de \(v\).

En efecto, \(v>W\), así que la diferencia de (4) es el negativo de \(\mu_{\le W}*\mu_{\le W}*1\), con el filtro \((v,H)=1\). Escriba \(v=ad t\) con \(a,d\le W\). Se exige \((ad,Hs)=1\), y se expande \((t,H)=1\) por \(e\mid(t,H)\). Se puede imponer \(j\nmid N\) desde el inicio, porque eso ya vale en la suma original. Si \(e\) comparte un primo con \(N\), el término expandido es vacío. Para los demás queda \(e\mid h\), y la progresión reducida para \(j\) tiene módulo
\[
 q=kbade,\qquad j\equiv N\bar s\pmod q.
\]
El intervalo de \(j\) y el peso \(\log j/\log(sj)\) dependen de \(b,s,I\), con independencia de \(a,d,e\).

Para \(e>E\), el conteo \(V/(sade)+1\) da un error
\[
 \ll PVL^3\sum_{\substack{e\mid h\\e>E}}e^{-1}
       +PSW^2\tau(h).
\]
La primera cola es \(N^{-\epsilon/4+o(1)}\), y el segundo término ahorra una potencia por (3). Para \(e\le E\), se tiene \(q\ll kPW^2E\), por debajo de \(\sqrt{N/S}\) con holgura. **Fijado \(s\)**, Bombieri–Vinogradov se aplica a los conteos de \(j\) hasta \(N/s\), con máximo en ambos extremos del intervalo. La multiplicidad por módulo es a lo sumo \(\tau(q)^4\), pues \(b,a,d,e\mid q\). Cauchy con el momento divisor y la cota trivial para el error de progresión da \(O_A((N/s)L^{-A})\). Sumar en \(s\) conserva el ahorro requerido porque \(k\) es polilogarítmico y \(PV\asymp N/k\). [Bombieri–Vinogradov con máximo en el extremo y en la clase, ecuación (2.1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf#page=3)

En el principal se repone la cola de \(e\) por la misma cota armónica. Como \(e\mid h\mid k\), la suma en \(e\) da \(\varphi(h)/(h\varphi(kbad))\). **El signo de Möbius sigue en la suma sobre \(a\)**. Para \(b,d,s\) fijos, se aplica la cancelación armónica uniforme a
\(\mu(a)\mathbf1_{(a,Hs)=1}\varphi(kbd)/\varphi(kbda)\) hasta \(W\). El resto de sumas cuesta solo potencias de \(L\) y la escala \(N/k\). Esto prueba (4) antes de tomar el valor absoluto por fila. [Lema armónico uniforme, con \(Hs\) como restricción de coprimalidad](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/c1b66423b4662607ca668059c6def96ceca8095d/matematicas/loc_paridad_2026-12-12/LOC_tipo_II_franja_puntual.md#L75-L94)

Por ejemplo, \(k=1\), \(P\asymp N^{1/3}\), \(V\asymp N^{2/3}\), \(s\le N^{1/6}\), \(Q=N^{2/5}\) y \(E=N^{1/100}\) permiten los dos cortes \(W_1=N^{1/100}\) y \(W_2=N^{1/50}\). Restar (4) para ambos cortes elimina la **banda firmada real** de factorizaciones \(v=ad t\) con \(a,d>W_1\) y \(\min(a,d)\le W_2\). También se elimina en términos cruzados: fijada la otra variable, la separación deja a lo sumo dos intervalos, y la otra pierna tiene masa \(O(V)\) con \(\mu_H\), u \(O(VL^2)\) con \(B_W\). Quedan los dos divisores \(a,d>W_2\) en esa descomposición.

## Qué impide cerrar por conteos positivos

En el segundo momento, fije \(v_1=n,v_2=v\) y dos cofactores \(s_1,s_2\). Las congruencias para \(b\) son compatibles exactamente cuando \(n\equiv v\bmod g\), con \(g=(s_1,s_2)\), una vez impuestas las coprimalidades. Si \(b=b_0+[s_1,s_2]z\), los dos primos son formas lineales en \(z\) cuyo determinante es \(Nk(v-n)/g\), salvo el signo. Contar una sola progresión de primos no estima el error firmado de la primalidad simultánea. Para \(s\) polilogarítmico, Davenport cancela la densidad suave de cada progresión al sumarla con \(\mu_H(v)\), pero deja la fluctuación real ponderada por Möbius.

La escala del segundo momento **en valor absoluto** se alcanza en cajas genuinas. Tome \(N=2^r\), \(k=1\), \(s=3\), \(P\asymp N^{1/3}\), \(V=\lfloor N/(16P)\rfloor\), y \(b\asymp P\) cuadrado libre y coprimo con \(6\). Entonces \(j=(N-bv)/3\asymp N\). Incluso exigiendo \(v\) cuadrado libre, la masa positiva es \(\gg PV/L\). Para verlo, expanda \(\mu^2(v)=\sum_{d^2\mid v}\mu(d)\) hasta \(d\le L^3\). Los primos se cuentan en la clase reducida \(j\equiv N\bar3\bmod bd^2\), con \(d\) coprimo con \(6\). Bombieri–Vinogradov controla los errores porque \(bd^2\ll N^{1/3}L^6\). El principal tiene, tras extraer \(1/\varphi(b)\), un producto con factores \(1-1/p^2\) si \(p>3\) divide \(b\), y \(1-1/(p(p-1))\) en los demás primos \(p>3\). Está uniformemente separado de cero. La cola de \(d\) cuesta \(O(PV/L^3)\).

Por Cauchy, esa masa da \(\gg PV^2/L^2\) en el segundo momento positivo. Quitar la diagonal y los pares con \(|n-v|\le V^{1-\zeta}\) cuesta \(O(PV^{2-\zeta})\). Por tanto, la pérdida al tomar valores absolutos persiste **en los pares separados de la caja auténtica**. Para cerrar la pierna completa queda acotar con signo la correlación que lleva \(B_W(v)\), incluso con \(s=3\), y controlar los cofactores fuera del rango tratado.

**Alcance de la obstrucción.** La cota inferior no refuta cancelación firmada: usa el conteo positivo restringido a índices cuadrados libres. El lema (4) presupone la desigualdad estricta de exponentes y no se aplica a una caja equilibrada por este argumento.
