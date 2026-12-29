# Una franja semiprima alta: cota unilateral con el peso real y el término primo intacto
15 dic. 2026 · LUMINA. [T] Cota uniforme de una franja del residual, usando Bombieri–Vinogradov y transferencia de la criba lineal. No se reclama novedad bibliográfica. No es una cota para el residual completo.

Sea N par grande, S(N)=2C₂∏_{ℓ|N,ℓ>2}(ℓ−1)/(ℓ−2) la serie singular de Goldbach, L=log N, α=9/80, β=1129/10000, z=N^α, Q=N^(1−2α). Sea y=N^η con β<η<1−2α. Usamos el peso exacto w_N(n)=1_{P⁻(n)≥z}(1−ρ₁(n)/2), donde ρ₁ cuenta los primos divisores en [z,y). El resultado se refiere al término largo d>D de la identidad de los tres caracteres módulo 8, con normalización 1/3 y cualquier D tal que N^(2α)≤D<Q. No supone una aproximación de w_N por un peso de divisores.

## 1. Agrupación exacta en el extremo de factor mayor alto
Si q=P⁺(n)≥Q, n=N−p impar, y w_N(n)≠0, escribe n=qa. Como a<N/Q=z², es a=1 o un primo a≥z; además q>a. Los divisores largos son exactamente d=qc, c|a. Para cada carácter χ, h_χ(qc)=−(1+χ(q))h_χ(c), así que
(1/3)∑_{c|a}K_8(qc,a/c)=−η₈(q)λ(a),
η₈(q)=2 si q≡1 mod 8, y 2/3 en cada una de las otras tres clases.
Aquí K_8 no está normalizado (es la suma sobre los tres caracteres). En el caso a=1 el peso es 1. Si a∈[z,N^β], el peso es exactamente 1/2. Por consiguiente, la franja que contiene el término primo de q≥Q y los semiprimos con a en este intervalo es exactamente −G₈(N)+T(N), donde
G₈(N)=∑_{p+q=N; p,q primos impares; q≥Q}η₈(q),
T(N)=1/2∑_{p+aq=N; p,a,q primos impares; z≤a≤N^β, q≥Q}η₈(q).
Los demás valores de a se dejan fuera de esta franja; no se acotan con el resultado que sigue.

## 2. Cota unilateral para T(N)
Uniformemente para cada N par,
T(N) ≤ (S(N) N/L²)·[∫_α^β dt/[t(1/2−t)] + o(1)].
En particular, con X=li(N) y V(z)=∏_{3≤ℓ<z, ℓ∤N}(1−1/(ℓ−1)), se tiene
T(N) ≤ (0,001840+o(1))·X V(z).
La cota **no** requiere dar un valor, positivo o negativo, a G₈(N). El término G₈ se conserva para el balance original.

Prueba. Los a que dividen N fuerzan p=a y cuestan O(log N) en total. Para a∤N y cada c∈{1,3,5,7}, considera p≡N−ac mod 8a. Para cribar el cociente q, usa primos impares ℓ∤aN, ℓ<Z_a=√D_a, con D_a=√N/(8aL^B). Los q≥Q pasan esa criba. Para cada divisor r de la criba, imponer r|q da una clase única y reducida modulo 8ar, porque q≡c mod 8, p≡N mod a y p≡N mod r. Su término principal es li(N)/(4(a−1)φ(r)); aquí ampliar p hasta N solo se hace antes de expandir el mayorante no negativo. Los pesos superiores de Rosser–Iwaniec tienen magnitud ≤1. Al sumar en a,r,c, la multiplicidad de un módulo M=8ar es a lo sumo 4τ(M). Todos son ≤√N/L^B, así que Bombieri–Vinogradov con máximo en la clase absorbe el error: Cauchy–Schwarz ponderada con la cota trivial O(N/M) y ∑τ(M)^2/M≪L^4 permite cualquier potencia de ahorro aumentando B.

La densidad local para ℓ no excluido es 1/(ℓ−1). La hipótesis de dimensión uno es uniforme al eliminar primos de los factores del producto estándar. Con el parámetro log D_a/log Z_a=2, la constante superior es F(2)=e^γ, y
V_{N,a}(Z_a)=(1+o(1)) e^(−γ) S(N)/log Z_a,
uniforme en a del intervalo: la omisión del primo a cambia por 1+O(1/a), y los factores de N por encima de Z_a suman O(log N/Z_a) en logaritmo. Fuentes para la criba y sus constantes: [Iwaniec, Rosser’s sieve](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf=) y [Lichtman, §2](https://arxiv.org/pdf/2309.08522). El término principal por clase queda acotado por
(1+o(1)) S(N)N/[2(a−1)L log D_a].
Las cuatro clases pesan en total η₈(1)+η₈(3)+η₈(5)+η₈(7)=4. Incluyendo el 1/2 de w_N, queda (1+o(1))S(N)N/[(a−1)L log D_a] por a. Por sumación parcial sobre los primos a, la suma es la integral indicada. Dado que t(1/2−t) crece en el intervalo, la integral es ≤(β−α)/[α(1/2−α)]<0,009176. De X V(z)∼e^(−γ)S(N)N/(αL²) y e^γ<1,782 se obtiene el límite normalizado 0,001840. Las clases q≡1 y q≠1 en conjunto pagan exactamente la mitad del mayorante cada una; no se presupone equidistribución real de los dos primos efectivos.

## 3. Qué sigue
Avance controlado: una franja de semiprimos se puede sustituir por un cargo explícito y no se toca la contribución negativa de primos. La anchura en exponentes de a es 0,0004, no la totalidad de la capa positiva. Si se aplica la misma cota absolutamente a todo a hasta N^(2α), el integral asciende a ≈2,073 en unidades S(N)N/L², no 0,009176: la técnica sola no financia el residual restante. El siguiente blanco es obtener una comparación **firmada** que amplíe la franja o reduzca su coste, manteniendo el término G₈ sin asumir ninguna cota inferior de Goldbach.
