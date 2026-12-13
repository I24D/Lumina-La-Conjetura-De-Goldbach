# Liouville de Chen: centrado cíclico después de sumar los módulos

13 de diciembre de 2026. Cálculo de Codex, revisado por LUMINA. Resultado puntual en \(N\), en una familia de la caja de [divisores largos](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/d0d343dcc1aaf7a42ef3d88e2528e0a3004e5218). Se controla la parte invariante por traslación diagonal, **no** la desviación en la posición original.

## Coeficientes y corte

Póngase \(D=N^{.525}, U=N^{1/8}, T=U^2, M=DT\). En la familia \(\mathcal D_N\), un módulo \(d=p_0 a\in[D,2D]\) coprimo con \(N\) tiene seis primos interiores distintos con exponentes en \([\nu-10^{-5},\nu+10^{-5}]\), \(\nu=689/12000\), y un primo marcado \(p_0\in[D/a,2D/a]\). Es la fibra de Chen con auxiliar 1; el exponente del marcado es \(.1805\pm .00006+O(1/\log N)\) y el mayor corte cúbico interior tiene exponente \(<.402\) para \(N\) grande. El peso del divisor es \(-1/2\) y \(\mu(d)=-1\). Aquí se usan [los pesos efectivos](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a). Para \(r\le(\log N)^B\), \(r\) es coprimo con \(d\). Sea \(W=N/(20r^2M)\), con \(W<w\le2W\), \((w,N)=1\), y \(U<u,v\le2U\). Al levantar \((w,d)=1\) se añaden, por \(d\), a lo sumo \(O(WN^{-\nu+10^{-5}}+1)\) valores de \(w\); la pérdida total en el primer momento, sumando en \(r\), es \(O(N^{1-\nu+10^{-5}+o(1)}+N^{.775+o(1)})\).

Defínase \(A(m)=\tfrac12\sum_{duv=m}\mu(u)\mu(v)\), con los cortes anteriores y \((uv,dN)=1\), y \(F_w(m)=\mathbf{1}_{\mathbb P}(N-r^2wm)\) en \(M<m\le8M\). Se trabaja con la caja completa; una involución que da cancelación exacta se puede restar allí. Este argumento no demuestra la cota Fourier para un coeficiente recortado según \(w\).

## Proposición

Córtese el intervalo de \(m\) en bloques de longitud \(H=\lfloor MN^{-.01}\rfloor\), rellenando con ceros el último. Cada bloque se identifica con \(\mathbb Z/H\mathbb Z\); los subíndices \(i,j\) indican el bloque, y
\[
K_{w;i,j}(x,y)=H^{-1}\sum_{z\bmod H}F_{w,i}(x+z)F_{w,j}(y+z).
\]
Para todo \(C>0\), uniformemente en \(N\) y \(r\) en el rango indicado,
\[
0\le \sum_{w,i,j,x,y} A_i(x) A_j(y)K_{w;i,j}(x,y)
 \ll_C WM^2(\log N)^{-C}.
\]
Así, en el segundo momento se puede reemplazar \(F_{w,i}(x)F_{w,j}(y)\) por \(F_{w,i}(x)F_{w,j}(y)-K_{w;i,j}(x,y)\), con el error anterior.

**Prueba.** En cada bloque se obtiene \(\sup_\theta|\sum_{m\in I_i} A(m)e(\theta m)|\ll_C H(\log N)^{-C}\). Fijados \(d,v\), el corte deja un intervalo en \(u\) de longitud \(O(UN^{-.01})\). La identidad \(\mu(n)\mathbf1_{(n,dN)=1}=(\mu*\mathbf1_{\text{primos divisores de }dN})(n)\) usa como segundo factor el indicador de enteros *todos* cuyos factores primos dividen \(dN\), incluidas sus potencias y 1. Para \(e\le N^{.05}\) en este segundo factor, la longitud de referencia \(UN^{-.01}/e\) supera \((U/e)^{.7}\). La cota lineal de Zhan, [ecuación (1.14) aquí](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/higher-uniformity-of-arithmetic-functions-in-short-intervals-i-all-intervals/6DF08E2A3EFABB2DD0DA6CDA38649B18), se aplica aun a cortes de menor longitud escribiéndolos como diferencia de dos intervalos con inicio común y longitud comparable a la de referencia. La suma de \(1/e\) sobre estos suaves es \(O((\log\log N)^{O(1)})\). Para \(e>N^{.05}\) hay a lo sumo \(O(U/e)\) enteros \(u\) divisibles por \(e\). Rankin da \(U N^{-.0125}\prod_{p\mid dN}(1-p^{-3/4})^{-1}=U N^{-.0125+o(1)}\). El producto es \(N^{o(1)}\) por separación en \(p\le\log N\) y \(p>\log N\). Finalmente se suman \(O(DU)\) elecciones de \(d,v\).

Defínase \(B_w(z)=\sum_{i,x} A_i(x)F_{w,i}(x+z)\). Para un bloque, con Fourier no normalizada, su norma cuadrática normalizada en \(z\) es \(H^{-2}\sum_\xi|\widehat A_i(\xi)|^2|\widehat F_{w,i}(\xi)|^2\). Parseval y \(|F_w|\le1\) dan \(\ll_C H^2(\log N)^{-C}\). Minkowski sobre \(O(M/H)\) bloques da \(\mathbb E_z|B_w(z)|^2\ll_C M^2(\log N)^{-C}\). Sumar en \(w\) demuestra la proposición. La traslación modifica los índices para el **mismo** \(N\); no demuestra que \(z=0\) sea típico.

## Pares removibles y módulo efectivo

Con \(\ell_i=N-qm_i,\ q=r^2w,\ m_i=d_i b_i,\ b_i=u_i v_i\), se pueden retirar del núcleo centrado los pares con \(|m_1-m_2|\le MN^{-.02}\), con \((b_1,b_2)>N^{.02}\), y con un primo de un \(d_i\) compartido por \(d_jb_j\), \(j\ne i\). En los proximales hay \(O(M^2N^{-.02}+M)\) pares de productos y multiplicidad \(N^{o(1)}\). Los otros dos conteos usan \(\sum_{h>N^{.02}}h^{-2}\) y \(\sum_{p\ge N^{\nu-10^{-5}}}p^{-2}\) respectivamente: basta contar múltiplos en \(b_1,b_2\), o en \(d_i\) y uno de \(d_j,b_j\); todos los divisores que figuran en cada conteo son como máximo del tamaño de la variable que dividen. El coste absoluto del núcleo (indicador menos promedio) es \(WM^2N^{-.02+o(1)}\). Tras Cauchy y sumando en \(r\) cuesta \(N^{.99+o(1)}\) en la cota del primer momento.

Para el resto, \(g=(b_1,b_2)\le N^{.02}\), \(\overline b_i=b_i/g\) y \((d_1b_1,d_2b_2)=g\). Fijar \(q,b_1,b_2\) y \(\ell_2-\ell_1=qg\Delta\) obliga a \(d_1\equiv\Delta\,\overline b_1^{-1}\pmod{\overline b_2}\); el módulo de \(\ell_1\) es \(q b_1 b_2/g\gg N^{.705}\), y se exige primalidad también en la otra pierna. Si se fijan además los seis primos interiores de cada lado, \(b_1a_1p_{0,1}-b_2a_2p_{0,2}=g\Delta\). La clase de \(p_{0,1}\) tiene módulo \(a_2\overline b_2\gg N^{.5744}\), frente a una longitud \(O(N^{.18056})\), con a lo sumo una elección para cada diferencia. Los pares de marcados, aun permitiendo enteros, generan \(O(N^{.36112})\) diferencias en la escala natural \(M/g\gg N^{.755}\); densidad \(O(N^{-.393})\). No se deduce de ello que la suma por diferencias agrupadas sea grande o pequeña.

**Residual abierto.** Una cota superior \(\ll_C WM^2(\log N)^{-2C}\) para la suma ponderada del núcleo centrado en los pares supervivientes daría ahorro logarítmico en esta caja. Siguen abiertos ese residual, el paso al conjunto íntegro de módulos y la cota unilateral de Liouville que haría falta para Goldbach.
