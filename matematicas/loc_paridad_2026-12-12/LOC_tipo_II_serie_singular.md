# Cancelación puntual de la serie singular en Tipo II

Resultado de Codex para el proyecto LUMINA, revisado para este borrador. En las cajas conmutadas, la contribución del modelo local cancela con ahorro de cualquier potencia logarítmica. El error del conteo de pares de primos permanece abierto. [Bloque de partida](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/c1b66423b4662607ca668059c6def96ceca8095d/matematicas/loc_paridad_2026-12-12/LOC_tipo_II_franja_puntual.md).

## Densidad local exacta

Fije \(r,d,g\) tras la conmutación, ponga \(k=cg\) y \(H=hN\), y escriba \(n=v_1,\ v=v_2\). Se tiene \(h\mid k\). Si \((N,k)>1\), los dos valores, cuando son primos, tienen que ser iguales al mismo primo divisor de \((N,k)\). Para \(n\ne v\) y \(b>0\) esto es imposible. En adelante supongo \((N,k)=1\), \((nv,H)=1\) y \(n\ne v\).

Sea \(\nu_p(n,v)\) el número de clases de \(b\bmod p\) excluidas por \((b,H)=1\) o por la divisibilidad de \(N-kbn\) o \(N-kbv\) entre \(p\). La serie singular sobre todos los enteros \(b\) es
\[
\mathfrak S(n,v)=\prod_p\frac{1-\nu_p(n,v)/p}{(1-1/p)^2}.
\]
Para \(p\mid N\), ambas formas excluyen la clase \(b=0\), que ya excluye \((b,H)=1\). Para \(p\mid h\), las formas son constantes no nulas módulo \(p\) y la coprimalidad excluye \(b=0\). En ambos casos \(\nu_p=1\). Si \(p\mid k\) y \(p\nmid H\), se tiene \(\nu_p=0\).

Para \(p\nmid Nk\), las raíces corresponden a las clases **distintas y no nulas** entre \(n,v\bmod p\). Por tanto,
\[
2-\nu_p=\mathbf1_{p\mid n}+\mathbf1_{p\mid v}
+\mathbf1_{p\mid n-v}-\mathbf1_{p\mid(n,v)}.
\tag{1}
\]
En particular, si \(p\) divide a ambos índices, el lado derecho vale \(2\). El primo \(2\) ya está en el caso \(p\mid N\). Fuera de los primos de \(Nkvn(n-v)\), el factor local es \(1-1/(p-1)^2\).

## Cancelación por divisores, uniforme en \(v_2\)

Sea \(L=\log N\), con \(N^\eta\le V\le N\) y \(k\le N^C\) para exponentes fijos \(\eta>0,C>0\). Estos rangos incluyen las cajas del residuo. Para todo \(A>0\), todo \(v\in[V,2V]\) coprimo con \(H\) y todo subintervalo \(I\subseteq[V,2V]\),
\[
\boxed{\quad
\left|\sum_{\substack{n\in I,\ (n,H)=1\\n\ne v}}
       \mu(n)\mathfrak S(n,v)\right|
\ll_{A,\eta,C} V L^{-A}.
\quad}
\tag{2}
\]

**Expansión.** Fijado \(v\), extraiga un factor \(K(v)\) independiente de \(n\). Este incluye los factores de la serie en \(p\mid Nk\), el producto base \(\prod_{p\nmid Nk}(1-1/(p-1)^2)\) y el factor \(1+1/(p-2)\) para cada \(p\mid v\) con \(p\nmid Nk\). Se tiene \(K(v)\ll_C L^2\), pues su producto está acotado por \((Nkv/\varphi(Nkv))^2\). Por (1), el factor restante en \(p\nmid Nk\) es exactamente
\[
\begin{cases}
1+\dfrac{\mathbf1_{n\equiv0\bmod p}}{p-1},&p\mid v,\\[6pt]
1+\dfrac{\mathbf1_{n\equiv0\bmod p}+\mathbf1_{n\equiv v\bmod p}}{p-2},&p\nmid v.
\end{cases}
\]
Al multiplicarlos resulta
\[
 \frac{\mathfrak S(n,v)}{K(v)}
 =\sum_{\substack{q\ {\rm cuadrado\ libre}\\(q,Nk)=1}}
       a_v(q)\,\mathbf1_{n\bmod q\in\Omega_v(q)}.
\tag{3}
\]
Aquí \(a_v\) multiplica los coeficientes \(1/(p-1)\) o \(1/(p-2)\), y \(\Omega_v(q)\) combina por el teorema chino del resto las clases indicadas. Hay a lo sumo \(2^{\omega(q)}\) clases, y si \(n\ne v\), los \(q\) que contribuyen dividen \(n|n-v|\).

**Cola.** Para \(0<\theta<1\) ponga \(F_\theta(m)=\prod_{p\mid m,\ p\ge3}(1+p^\theta/(p-2))\). Multiplicar por \((q/Z)^\theta\) en la cola de (3) la acota, para cada \(n\ne v\), por \(Z^{-\theta}F_\theta(n)F_\theta(|n-v|)\). Además,
\[
 \sum_{m\le x}F_\theta(m)^2\ll_\theta x.
\]
En efecto, \(F_\theta(m)^2=\sum_{e\mid m}\gamma_\theta(e)\), donde \(\gamma_\theta\) es no negativa, está soportada en cuadrados libres y \(\gamma_\theta(p)=O_\theta(p^{\theta-1})\). Así, \(\sum_e\gamma_\theta(e)/e\) converge. Cauchy, usando que cada diferencia absoluta positiva aparece a lo sumo dos veces con \(v\) fijo, da la cota \(O_{\theta,C}(VL^2 Z^{-\theta})\) para la cola **en valor absoluto**, incluida la constante \(K(v)\).

**Módulos pequeños.** Escriba \(\mu_H(n)=\mu(n)\mathbf1_{(n,H)=1}\). La identidad exacta \(\mu_H=\mu*\mathbf1_{\{d:\,p\mid d\Rightarrow p\mid H\}}\) permite aplicar Davenport con la restricción de coprimalidad. Para \(d\le\sqrt V\), se aplica a la fase \(dm\alpha\) en una suma de longitud comparable a \(V/d\), y \(\sum_{p\mid d\Rightarrow p\mid H}1/d=H/\varphi(H)\ll_C L\). Para \(d>\sqrt V\), la cota trivial pierde a lo sumo
\[
 O_C\!\left(V^{7/8}\prod_{p\mid H}(1-p^{-3/4})^{-1}\right)
 =O_C\!\left(V^{7/8}\exp(O_C(L^{1/4}))\right).
\]
La última estimación se obtiene ordenando los primos de \(H\) y usando \(p_j\ge j+1\). Por ortogonalidad aditiva, para toda clase \(a\bmod q\), incluso si \((a,q)>1\), resulta \(\sum_{n\in I,\ n\equiv a\bmod q}\mu_H(n)\ll_{D,\eta,C}VL^{-D}\) para cualquier \(D>0\). [Cota uniforme de Davenport, ecuación (1.2)](https://www.impan.pl/shop/en/publication/transaction/download/product/91740?download.pdf)

En (3), \(a_v(q)|\Omega_v(q)|\le2\), porque para \(p\ge5\) cada factor es a lo sumo \(2/(p-2)<1\). Sumar hasta \(Z\), excluyendo \(n=v\) con coste de a lo sumo un término por módulo, da \(O(L^2 Z(VL^{-D}+1))\). Tomando \(Z=L^J\), primero \(J\) grande para la cola y luego \(D\) grande, se obtiene (2). En particular, al sumar con el segundo signo \(\mu(v)\), el principal local completo es \(O_A(V^2L^{-A})\).

## Qué queda de la correlación de primos

Sea \(\mathcal B\) el intervalo de \(b\), de longitud \(O(P)\), y sea \(C(n,v)\) el conteo real de los dos primos con \((b,H)=1\). El principal local con su factor de tamaño también cancela. En efecto, defina
\[
 J(n,v)=\int_{\mathcal B}
 \frac{\mathbf1_{N-kbn\ge2,\ N-kbv\ge2}}
      {\log(N-kbn)\log(N-kbv)}\,db,
\]
con integrando cero fuera de la región indicada. Para \(b,v\) fijos, el peso en \(n\) tiene variación total \(O(1)\). Por sumación parcial en (2), integración y suma en \(v\), la contribución firmada de \(\mathfrak S(n,v)J(n,v)\) es \(O_A(PV^2L^{-A})\). Por tanto, se puede sustituir \(C(n,v)\) por el error exacto \(C(n,v)-\mathfrak S(n,v)J(n,v)\) en la suma fuera de la diagonal con ese coste. Esta sustracción no presupone una asintótica de pares de primos.

Hay además un ahorro en el coste de Cauchy de la caja conmutada. Si \(u\asymp P_1\), \(\ell_0\asymp T/g\) y \(P=P_1T/g\), entonces \(\sum_b|\alpha_g(b)|^2\ll P\log(2+T/g)\). Para verlo, cuente coincidencias \(u_1\ell_{0,1}=u_2\ell_{0,2}\). Escribiendo \(\ell_{0,i}=e s_i\) con \((s_1,s_2)=1\), se tiene \(u_1=s_2j,\ u_2=s_1j\). Para cada \(e\) hay \(O((T/(ge))^2)\) pares \((s_1,s_2)\) y \(O(P_1eg/T)\) opciones para \(j\). La suma cuesta \(O(P\sum_{e\le 2T/g}1/e)\).

Así, para obtener \(O(PV/L^A)\) en una caja basta una **cota superior \(O(PV^2/L^{2A+1})\)** para la suma firmada del error centrado. En cajas con \(kPV\asymp N\), se pueden quitar antes dos subrangos del conteo real. Los pares con \(0<|n-v|\le V^{1-\sigma}\) cuestan \(O(PV^{2-\sigma})\). Los pares con alguno de los primos menor que \(N^{1-\sigma}\) cuestan \(O(PV^2(N^{-\sigma}+P^{-1}))\), contando \(b\) en un intervalo de longitud a lo sumo \(N^{1-\sigma}/(kV)\) por par. El principal local sigue cancelando en esos recortes porque, fijados \(b,v\), restringen \(n\) a intervalos. La cota pendiente concierne así a pares separados y con ambos valores grandes, con los signos y los pesos originales.

**Alcance.** La sustracción se aplica cuando la región de la caja deja un intervalo en la variable sumada al fijar las demás, como en los recortes descritos. No se afirma una asíntota de pares de primos ni una demostración de Goldbach.
