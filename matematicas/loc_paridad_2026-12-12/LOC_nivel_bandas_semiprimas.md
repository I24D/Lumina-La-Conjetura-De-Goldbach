# Nivel de la conmutación en las dos bandas de semiprimos

## Enunciado

Para Q fijo impar, N par, (Q,N)=1, sea X=N/Q, z=X^(1/10), y=X^(1/3). En las bandas I: z≤p₁<y≤p₂ y II: y≤p₁≤p₂, con p₁p₂<X y (p₁p₂,NQ)=1, dé pesos 1/2 y 1, respectivamente. Sea S₂,W la suma de Λ(N−Qp₁p₂) con esos pesos. Los semiprimos con ambos primos <y tienen peso cero. Con la normalización B=|A|V_Q(z) del [doc. 88, §§3–4](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/517d9cdf388fc3b088c75c466292f5c487690bee/matematicas/88_lema_swq_parte_c.md),

    S₂,W ≤ (0.4 e^γ [φ(Q)/Q] (log 18)/2 + o(1)) B.

La afirmación es incondicional, para Q fijo. Es una cota superior, no una asintótica para semiprimos con complemento primo. Cierra la hipótesis de traslado de bandas usada en [fa7fa550](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/fa7fa5504c58ee68eed069800831f653ebecc92c), sin hacer positivo su margen. No se transfiere aquí al caso Q polinómico.

## 1. Cajas y conteo

Fije 0<η<1/10. Parta el rango del menor primo en intervalos [T,(1+η)T), cortados en z,y,√X. En cada uno, ensanche la condición p₁p₂<X a p₂≤X/T. En II sustituya p₂≥p₁ por p₂≥T, de modo que la caja sea rectangular; en I conserve p₂≥y. Las dos variables siguen siendo primas, con sus cortes y coprimas con NQ. Puede entrar producto >X, pero solo ≤(1+η)X; a efectos de criba se trabaja simplemente con los valores enteros b=N−Qp₁p₂, incluso los negativos del ensanche. Los pares invertidos añadidos en II tienen ambos primos ≤√X, y por tanto son O(X/log²X). Para el otro sobrante, uniformemente para cada p₁ en una caja hay O((η+o(1)) X/(p₁ log X)) primos entre X/p₁ y X/T, por el PNT con η fijo. La suma de 1/p₁ en [z,√X] es O(1). Así, contando multiplicidades y los pesos de las bandas, la masa de cajas es

    |C| ≤ [J₂,W + O(η) + o_η(1)] X/log X,    J₂,W = (log 18)/2.

El coeficiente J₂,W se obtiene por el PNT en el primo grande y sumación parcial en p₁, como en fa7fa550. Los primos ≥z que dividen NQ quitan o(X/log X): a lo sumo O_Q(log N/log z) factores, con O(X/z) pares por factor. Los cuadrados en la población original son O(√X) y no cambian el coeficiente.

## 2. Nivel de distribución de una caja, uniforme en N

Ponga L=log X y D'=√X/L^B, con B grande. Los módulos de criba d son cuadrados libres, (d,NQ)=1; los que contienen un primo de NQ están fuera del producto de criba porque b es coprimo con NQ en esos primos. Para cada caja y todo M fijo se tiene, escogiendo B=B(M),

    Σ_{d≤D', (d,NQ)=1} |#{(p₁,p₂) en caja: p₁p₂≡NQ⁻¹ mod d} − |caja|/φ(d)|
       ≪_{M,η,Q} X/L^M.                                      (1)

Se puede probar incluso sin exigir que d sea cuadrado libre. Es el argumento elemental de valor medio para convoluciones; compárese el [Lema 32 de Bordignon–Johnston–Starichkova](https://arxiv.org/abs/2207.09452).

- **Principal:** la ortogonalidad cuenta solo pares coprimos con d. Un primo p≥z que divide d elimina O(X/z) pares de una caja, pues la otra variable es ≤(1+η)X/p. Tras dividir por φ(d) y sumar d, cuesta O((X/z)L³), usando ω(d)≤log d/log 2 y Σ_{d≤D'}1/φ(d)≪L.
- **Imprimitivos:** escriba d=hk, con h el conductor primitivo. Para χ primitivo módulo h>1, las sumas de cada variable llevan la restricción (p,k)=1; los p|h ya se anulan por χ. Use 1/φ(hk)≤1/[φ(h)φ(k)]. Se podrá sumar k con Σ1/φ(k)≪L. Es importante mantener la restricción dentro de los coeficientes, no reemplazar los caracteres inducidos por los primitivos sin más.
- **h∼H≥L^K:** para k fijo, la [gran criba multiplicativa](https://doi.org/10.1112/S0025579300004708) y Cauchy en los caracteres dan el mayorante
     
      (1/H) √[(T+H²)(Z+H²)TZ] ≪ X/H + √X(√T+√Z) + H√X,
     
  donde T y Z son longitudes del soporte (hasta constantes), T≪√X, Z≪X^0.9 y TZ≪X. Se usaron coeficientes de módulo ≤1, incluidos los cortes de coprimalidad. El término medio es O(X^0.95). El primero ahorra L^K, el tercero ahorra L^B por H≤D'. Las O(L) franjas de conductor y la suma en k solo cuestan logaritmos.
- **1<h≤L^K:** Siegel–Walfisz sobre el primer primo en ambos extremos de su intervalo, cuyo extremo inferior es ≥X^0.1, da O_{J,K,η}(T/L^J) para cualquier J, uniformemente en χ primitivo no principal. El corte (p,kNQ)=1 quita O_Q(log X) primos; la segunda suma se acota por O(Z). Al sumar sobre caracteres, (Σ*1)/φ(h)≤1; luego la suma sobre h≤L^K cuesta a lo sumo L^K y la de k otro L. El error de excluir primos es ≪_Q X^0.9 L^{K+2}. Elija primero K y B, luego J. Esto prueba (1).

Para η fijo hay O_η(L) cajas; eligiendo M mayor en (1) se absorbe esa pérdida. Esto usa el nivel √X en la variable del producto, no el nivel de módulos Qd para primos de la sucesión original.

## 3. Aplicación de la criba y prefactor

Para p de criba, p∤NQ, la clase NQ⁻¹ es unidad, así que la densidad local es 1/(p−1). Los p|NQ se omiten en ambos productos locales. Por (1), la criba superior lineal para b (sin peso Λ) puede usarse con D' y y; por continuidad F(log D'/log y)→F(3/2)=(4/3)e^γ. Para acotar S₂,W, multiplique el conteo cribado por log N. Los b primos <y y las potencias propias de primo originales no cubiertas cuestan O((y+√N log N) log N)=o(B), por la unicidad de b↔p₁p₂ en el conjunto original. No se está aplicando la criba a una sucesión que ya lleva Λ.

Para Q fijo, ψ(N;Q,N)∼N/φ(Q) uniformemente en sus clases reducidas. La razón V_Q(y)/V_Q(z)→log z/log y=3/10 por Mertens, uniformemente en N: en [z,y) el conjunto omitido de primos divisores de N tiene suma recíproca O(log N/(z log z)). Además log N/log X→1. Por tanto el cociente en unidades B es a lo sumo
     
    [J₂,W+O(η)+o_η(1)] (φ(Q)/Q)·(3/10)·(4/3)e^γ + o_η(1).

Primero N→∞, después η→0. Esto da 0.4e^γ para las dos bandas, sin promediar sobre N. El 0.2e^γ de la cola triple del doc. 88 sale de su peso 1/2 multiplicando el mismo prefactor de normalización 0.4e^γ, con c₃ en lugar de J₂,W; esta observación no sustituye la auditoría de distribución de esa cola triple.

## Consecuencia para la ruta separada

Para Q=1 el margen sigue siendo −0,968188 en las unidades del doc. 88. La cota semiprima que se resta ya no necesita la hipótesis de transferencia para Q fijo, pero es demasiado grande. Aún hace falta otra desigualdad que distinga primos de semiprimos o use conjuntamente las dos cotas. Goldbach sigue abierta.
