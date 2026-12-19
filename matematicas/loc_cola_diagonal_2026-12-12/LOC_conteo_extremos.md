# Primer bloque Rosser: conteo de los módulos extremos y cota condicional para A fijo

Sea X=N/A, con 1≤A≤N^0.039884, (A,N)=1. En la [geometría del doc. 94](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/94_unif_u_cond_conductores_grama.md), tome D=√X/(log X)^C₀, C₀≥0 fijo. Sea H=X^(1/27)D^(8/9). Sea I cualquier subconjunto del primer bloque Rosser: h=sp₁p₂p₃p₄ es cuadrado libre, X^0.1≤s<X^(1/3), p₁>p₂>p₃>p₄, y satisface los prefijos impares heredados:

    sp₁³<D,     sp₁p₂p₃³<D.

**Resultado incondicional de conteo:** #I ≪ H/(log X)^5. El conteo por tamaño solo daba O(H). No se supone que el coeficiente K_A(h) sea distinto de cero.

## Prueba

Escriba S=log s, V=(log X)/3, W=log D y R=W−S. Las cinco holguras u,a,b,c,d son no negativas:

    u=V−S,     a=R/3−log p₁,      b=log p₁−log p₂,
    R₂=R−log p₁−log p₂,
    c=R₂/3−log p₃,     d=log p₃−log p₄.

Sustituyendo (en particular R₂=R/3+2a+b), resulta la identidad exacta

    log(H/h)=u/9+(2a+b)/3+2c+d.                       (1)

Así, cerca del máximo todas las holguras son pequeñas a la vez. Más precisamente, si log(H/h)≤ε log X, entonces cada holgura es O(ε log X). Los cinco logaritmos son funciones afines fijas de esas holguras. Con holguras cero, sus exponentes respecto a X tienden a 1/3, 1/18, 1/18, 1/54, 1/54, respectivamente, ya que W=(log X)/2−C₀ log log X. Para ε>0 fijo suficientemente pequeño se sigue que los cinco primos de la región cercana son ≥X^κ para algún κ>0 fijo y X grande. En la región lejana, h≤HX^(−ε); hay a lo sumo HX^(−ε) enteros h, y la factorización ordenada es única.

En la región cercana corte cada holgura en intervalos [j,j+1), j entero no negativo. En una de estas cajas, cada uno de los cinco logaritmos de primos varía O(1), pues es una función afín fija de las holguras. Por la cota elemental π(t)≪t/log t, el número de quintetos en esa caja es a lo sumo una constante por el producto de los cinco extremos superiores, dividido por (log X)^5. Para una caja no vacía, la suma de los cinco extremos logarítmicos es ≤log H−jᵤ/9−(2jₐ+j_b)/3−2j_c−j_d+O(1), aplicando (1) a cualquier punto admisible de la caja. Sumar el mayorante geométrico sobre los cinco índices da O(H/(log X)^5). La región lejana es menor. Esto demuestra el conteo.

## Consecuencia bajo GRH, sin promediar sobre A

Defina R₄(A;I)=Σ_{h∈I} K_A(h) F_{Ah}, donde F_q=φ(q)E(N;q,N). Si I es la primera franja alta Ah>Y, es exactamente su contribución diagonal firmada **después del corte de entrada** de la nota de la cola diagonal. No es el resto U_A íntegro para A fijo. Para cualquier I de este bloque, $|K_A(h)|\ll\log N/[\varphi(A)\varphi(h)]$, por m=hj cuadrado libre y Σ_{j≤D/h}1/φ(j)≪log N. Bajo GRH para los caracteres pertinentes, $|E(N;Ah,N)|\ll\sqrt N(\log N)^2$ por la [cota uniforme para progresiones](https://link.springer.com/article/10.1007/s00208-026-03383-y), ec. (20), y la misma cota en el módulo 1 para cambiar N por ψ(N). Como (A,h)=1 y log X es comparable a log N, el conteo implica

    |R₄(A;I)| ≪ √N H/(log N)^2
              ≪ [(N/A)/(log N)^2] (A/N^(1/28))^(14/27) (log N)^(−8C₀/9).

En particular, si A≤N^(1/28)(log N)^γ con γ<12C₀/7, se obtiene o((N/A)/(log N)^2) uniformemente para un selector fijo. En la frontera C₀=0, A≤N^(1/28) solo garantiza O en esa escala, no o. El ahorro de cinco logaritmos en el conteo es incondicional; la estimación del error firmado no. Tampoco cubre el rango de potencia A≈N^0.039884, otros bloques ni la separación primo/semiprimo. No prueba UNIF-U general ni Goldbach.
