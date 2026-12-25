# Auditoría del Teorema D y condición unilateral de Liouville

Lectura de [b1f59d3](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b1f59d3). El caso central conserva 2c₁≥(0,061404−o(1))XV(z) bajo las hipótesis explícitas de Liouville. No se demuestra Goldbach incondicionalmente ni se certifica la novedad bibliográfica.

## D.1. Soporte y signo

En n cuadrado libre los factores primos distintos son q₁<…<qₖ. Los Ω pares desaparecen bajo 1−λ. Si Ω=3, q₁³<n<N, por lo que q₁<y. Si q₂<y el descuento de los dos primos ya da W≤0; si q₂≥y la cola completa el descuento y W=0. Si Ω=k≥5, q₃^(k−2)≤n/(q₁q₂)<N^{1−2α}; en particular q₃<y para η≥1/3. Entonces W≤−1/2. El caso primo da (1−λ)W≤2. Para los no cuadrados libres basta restituir la posible parte positiva: (1−λ)W≤2 y la cantidad con p²|n, p≥z, es O(N/z). No hace falta acotar el valor absoluto del peso en esos casos.

## D.2. Niveles y ensamblaje

Bombieri–Vinogradov ordinario y LBV sobre A dan la misma densidad para (1−λ)·1_A. En los términos switching q∈[z,y), los divisores de la criba son productos de primos <z; en consecuencia qd es cuadrado libre y la aplicación (q,d)↦qd es inyectiva. Esto justifica sumar los restos de todas las fibras con el mismo nivel. En el diagrama general conviene exigir θ_A−η>α (o dar por separado un argumento válido cuando el parámetro de la criba de una fibra sea menor que 1); así se usa la [criba lineal superior](https://doi.org/10.4064/aa-36-2-171-202) siempre en su rango estándar. Los tres ejemplos positivos publicados cumplen esa restricción.

Precisión de redacción: la suma de (1−λ(n)) sobre la cola triple es 2c₃^P; **después** del coeficiente 1/2 se resta c₃^P. Los p|N en A son O(log N) y las ternas B₃ con algún q_i|N son O(N/z), contando por productos y factorización ordenada. Si se eliminan de la hipótesis escrita (que no impone esa coprimalidad), su coste en la suma de restos es O(N^{1−α+ε}) para cualquier ε>0, usando que cada b positivo contribuye a lo sumo τ(b) divisores. Esto conserva el nivel para (d,N)=1.

## D.3. Normalización y versión unilateral

En B₃, para un primo de criba p∤N, la condición p|b equivale a q₁q₂q₃≡N mod p, que es una clase unidad. La densidad es 1/(p−1) y el producto V es el de A; los p|N se omiten tras la limpieza anterior. El [valor medio de Chen](https://arxiv.org/abs/2207.09452) se aplica al conteo **no torcido** |B₃,d|. Para w=N^{θ_B/s}/(log N)^{O(1)}, 1≤s≤3 fijo,

    |B₃| V(w) F(s)/(XV(z)) → c₃(α,η)·(αs/θ_B)F(s)
                              = (2/θ_B) α e^γ c₃(α,η).

Aquí |B₃|/X→c₃(α,η), porque X=li(N). El cociente de productos de criba es log z/log w a primer orden; los primos excepcionales que dividen N en la franja entre ambas potencias aportan o(1). Se usa (1−λ(b))/2 sobre el complemento b, no λ(q₁q₂q₃); vale 1 cuando b es primo. La mitad que precede a la suma de criba es la única que convierte 2/θ_B en 1/θ_B. No se necesita suponer Hardy–Littlewood para esta normalización.

**Debilitamiento verificable de la hipótesis sobre B₃.** Mantenga LBV_A y defina solo la forma lineal con los pesos superiores elegidos, Λ_B=Σ_d λ_d^+ Σ_{b∈B₃,d|b} λ(b). No se necesitan todos los restos absolutos de LBV_B: basta una cota unilateral inferior para esa única forma. Si C=αe^γ c₃(α,η), la desigualdad de criba da

    c₃^P ≤ (C/θ_B + o(1)) XV(z) − Λ_B/2.
    2c₁ ≥ (M − o(1)) XV(z) + Λ_B/2.

Por tanto basta Λ_B ≥ (−2M+ε) XV(z), con ε>0 fijo, manteniendo LBV_A y el nivel ordinario de B₃. En el caso central, el umbral es Λ_B/(XV) > −0,122808 por un margen fijo (−2M≈−0,122807997). Incluso una Λ_B grande y positiva no estropea la prueba. La desigualdad unilateral sigue sin demostrarse; elimina la exigencia de equidistribución absoluta completa en la cola, no la barrera de paridad.
