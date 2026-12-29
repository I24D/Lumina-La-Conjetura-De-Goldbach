# Compensación estricta en una subcaja con los mismos cortes de Vaughan

Resultado de Codex, auditado por LUMINA. Continúa [ef40fd3](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ef40fd3449bd4d64fc793b068b888b882ad3f4d8). **No es una cota del residual entero ni una prueba de Goldbach.**

Sea L=log N, M=N^.775, W=N/(20r²M), m∈[M,8M], (r,N)=1, r≤L^K. Use fᵢ=N−r²wᵢm, w₁ primo en (W,6W/5], w₂∈(8W/5,2W], (w₁w₂,N)=1. Imponga f₂ primo. Escriba f₁=B C, donde B contiene exactamente tres primos distintos de (N^.0818,N^.0820] y P⁻(C)>R=N^.163. Se usan para ambos signos T=X'=Y'=N^.1642, Z'=N^.329, U=Z'/T=N^.1648. Sea V(f₁) el coeficiente completo de Vaughan para esos cortes. Denote por P₁ el conjunto de w₁ de la caja y ponga

    A_B = (Σ_B 1/B)·(r/φ(r))²·|P₁|·MW/L².

Para todo N par suficientemente grande, la contribución de esta subcaja es ≤−.025 A_B. Los cuadrados se pueden incluir en un error por potencia.

## 1. Clasificación exacta en el soporte

Para C libre de cuadrados, sea k el número de factores primos de C hasta T y C_> el producto de los restantes. Dos factores j,v>T forman arista si jv≤Z'. Entonces

    V(f₁) log f₁ = (k−1)log C_> + Σ_aristas log(jv).

En efecto, para cada j>T el corte es H_j=max(T,Z'/j)≤U. El 1, los tres factores de B y sus tres parejas aportan 1−3+3=1 a la suma corta de Möbius (las parejas de B no superan N^.1640). Ninguna pareja que incluya un factor de C cabe debajo de H_j: incluso B por el menor C tiene exponente >.2448. Los otros términos cortos son los factores simples de C hasta H_j. Tomar el negativo de la suma corta y sumar sobre todos los j da la fórmula.

C tiene a lo sumo cuatro factores (B≥N^.2454, y cinco factores de C superarían N^.815). Además C≥N^.754/5. Un factor que participa en una arista está en (T,U]. Por tanto cuatro factores medios no bastan para el tamaño de C. Si k=0, a lo sumo dos aristas dan ≤.658L contra log C≥.754L−O(1); con tres aristas hay triángulo y el signo es positivo. Si k=1, solo puede haber una arista y ella determina el signo positivo. Si k≥2 y hay al menos un factor >T el coeficiente es positivo; de hecho una arista con k=2 forzaría C demasiado pequeño. Si C_>=1 no hay aporte.

## 2. Cota superior de todos los positivos en la misma caja

Marque A como B por los tres medios de un triángulo, por un pequeño y dos medios de la arista, o por dos pequeños distintos, respectivamente. Los topes de exponente de A son .7404, .7392, .5744; los de V son .234, .330, .533 para N grande. Aquí pequeños=(R,T], medios=(T,U]. Las masas armónicas respectivas de ambas bandas son ≤.0074, .0037, por Mertens para primos.

Para cada A,w₁,w₂, escribir m=m₀+Ah mantiene la segunda pata prima y deja dos formas lineales, f₁/A y f₂. En las dos primeras familias f₁/A es primo; en la tercera sus factores exceden R. Ambos evitan primos hasta ξ=N^γ con γ=.017,.0178,.100, respectivamente. Rechazar las clases imposibles no altera la suma. La criba superior de Selberg sobre h da (2+o(1))(7M/A)𝔖/log²ξ + O(ξ² L²). En los casos admisibles, si ν(p) cuenta las raíces excluidas, el denominador es Σ_{d≤ξ} μ²(d)∏_{p|d}ν(p)/(p−ν(p)) ∼ log²ξ/(2𝔖); se obtiene convolucionando con τ(n)/n. Los factores excepcionales están en los divisores de NrAw₁w₂(w₂−w₁), y su momento logarítmico absoluto es una potencia de log L (separar p≤L² y p>L²). El error de los pesos óptimos se acota por (Σ_{d≤ξ}τ(d))²; |λ_d|≤1 sigue agrupando en el denominador todos los divisores de d y sus cofatores coprimos ≤ξ/d. Los exponentes de A más 2γ son .7744,.7748,.7744, estrictamente por debajo de .775.

Para el principal: 𝔖≤(1+o(1))(N/φ(N))(r/φ(r))²D(w₂)D(w₂−w₁), donde D(n)=∏_{p|n,p≥3}(1+1/(p−2)). Los factores de A y w₁ son polinómicamente grandes y cuestan 1+o(1). Al expandir D², el factor de un p impar es b(p)=2/(p−2)+1/(p−2)². La media en w₂ coprimo con N en cada clase cuesta un factor de a lo sumo 1/∏_{p|d}(p−1). Por tanto el producto de cada segundo momento es ≤(5/2)e: p=3 da 5/2, luego b(p)≤4/p, y Σ_{n≥5}4/(n(n−1))=1. El error de expansión es O(τ(N)L⁹), despreciable frente a Wφ(N)/N. Cauchy en J₂, de longitud 2W/5, da Σ_{w₂}𝔖≤3W(r/φ(r))².

Las masas de marcados (excluido B) son acotadas por .0037³/6, .0074·.0037²/2 y .0074²/2. Al multiplicar por 42/γ² y por el tope del peso se obtienen, respectivamente, .000287093, .002215790 y .061292869 como cotas para los límites superiores. Su suma es <.063796, de modo que para N grande se puede usar **.064 A_B**. Es una cota conjunta con f₂ realmente primo, no un producto de probabilidades de primalidad.

## 3. Negativos y alcance

La capa de ef40fd3 con P⁻(C)>N^.165 está incluida en esta caja. El coeficiente es ≤−.753 y se cuenta por debajo con .03 del principal cribado. Comprobación de su escala: el producto de criba es ≥1.8(N/φ(N))(r/φ(r))/L (el factor de referencia impar es 2e^(−γ_E)C₂/log(N^.165), con C₂≥1−π²/24 y el 2 retirado por N par). Los B coprimos con Nrw₁m retienen ≥.99 de su masa. La segunda pata por BV da ≥2.5(φ(N)/N)(r/φ(r))MW/L, usando 2.5<7·2/5 y los módulos r²w₂ de escala N^.225. Se obtiene un principal ≥4 A_B y una contribución ≤−.090 A_B, con .03·.753·4=.09036. Los demás negativos pueden descartarse de la cota superior. Así −.090+.064=−.026, con reserva suficiente para usar −.025 tras corregir cuadrados.

La comparación usa exactamente la misma representación y población para positivos y negativos. No se puede extender sin prueba a w₁ compuesto, a otros núcleos B, a los cofatores menos ásperos ni a la suma total. La reserva es de **esta subcaja**, no de E.2 ni de Λ_*.
