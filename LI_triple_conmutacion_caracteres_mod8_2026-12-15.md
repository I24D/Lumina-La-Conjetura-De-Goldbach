# Conmutación conjunta de los tres caracteres cuadráticos módulo 8
15 dic. 2026 · LUMINA. [T] Identidad y eliminación en el tramo corto para pesos de divisores. [P] Cota del tramo largo con los pesos que necesita Goldbach. No se afirma prioridad bibliográfica.

## Identidad exacta
Sea G=(ℤ/8ℤ)^×={1,3,5,7}. Para cada uno de sus tres caracteres no principales χ, extiéndase por cero a los pares y póngase h_χ=λ*(μχ). En impares,
h_χ(q^j)=(-1)^j(1+χ(q)), y λ(n)=∑_{dm=n}h_χ(d)χ(m),
por inversión de la convolución. Si H(d) es el subgrupo de G generado por q mod 8 para q|d, con H(1)={1}, entonces
3λ(n)=∑_{dm=n} K(d,m),
K(d,m)=(-1)^Ω(d)·2^ω(d)·([G:H(d)]1_{m mod 8∈H(d)}−1).
En efecto, h_χ(d) es cero salvo cuando χ es trivial en H(d), y en ese caso vale (-1)^Ω(d)2^ω(d). La ortogonalidad en G/H(d), restando el carácter principal, da la fórmula, incluidas las potencias de primos.
Consecuencia exacta: el coeficiente desaparece si d tiene dos factores primos en clases no triviales distintas entre 3, 5 y 7. No se aplica a los factores de m. Si d tiene rango uno, el factor entre paréntesis vale ±1; si H(d)={1}, vale 3 o −1. El cero es puntual, también en p+dm=N; no usa un promedio en N.

## Eliminación del tramo corto para cada par
Sea w_N(n)=∑_{e|n}b_N(e), con e≤E y |b_N(e)|≤τ(e)^K para K fijo. Para cualquier A>0 existe B tal que, si 8ED≤√N/(log N)^B, para cada N par grande se tiene
Σ_{p<N, p impar} w_N(N−p) λ(N−p)
= (1/3) Σ_{d>D, dm<N; d,m impares} K(d,m)w_N(dm) 1_{N−dm primo} + O_{A,K}(N/(log N)^A).
En la suma derecha N−dm es automáticamente impar. Los parámetros pueden depender de N satisfaciendo la condición de nivel.

Prueba del tramo d≤D. Antes de promediar caracteres, como h_χ(d)≠0 exige χ(d)=1, entonces χ(m)=χ(N−p) para d|N−p. Tras abrir el peso y agrupar por M=[e,d], resulta una suma de
Σ_{p<N, p impar; p≡N mod M} χ(N−p)
con coeficientes ≪ τ(M)^(K+3): ambos e,d dividen M y |h_χ(d)|≤τ(d). M es impar y M≤ED. Si (N,M)>1, p debe ser un primo divisor de N, por lo que todos esos términos son O(N^(1/2+o(1))). En el caso coprimo, para cada a∈G se usan las clases CRT p≡a mod 8, p≡N mod M. Las cuatro tienen el mismo término principal; ∑_{a∈G}χ(N−a)=0 porque N par hace de a↦N−a una permutación de G. El resto es ≪∑_{M≤ED}τ(M)^(K+3) E_π(N;8M), con E_π el máximo en clases reducidas. Bombieri–Vinogradov, en su versión para π por sumación parcial, paga la suma de errores sin peso. Para introducir el peso se aplica Cauchy–Schwarz, usando E_π(N;8M)≪N/M y ∑_{M≤x}τ(M)^(2K+6)/M≪_K(log(2x))^C para algún C(K); se aumenta B para pagar esas potencias logarítmicas. Omitir p=2 del lado izquierdo cuesta N^{o(1)} si se desea incluirlo.

## Primer blanco cuantitativo
En lugar de una suma de Liouville sobre primos desplazados, queda una suma firmada en p+dm=N, con m<N/D y d restringido a factores 1 mod 8 y, como máximo, una de las otras tres clases. El siguiente paso es controlar las contribuciones **positivas** de esas tres familias y el núcleo todo-1 antes de tomar valores absolutos. Para pesos que sean solo aproximaciones de r_zW₀, se requiere además una cota para el error de sustitución. Este lema no autoriza tratar r_zW₀ como un peso de soporte E ni prueba un ahorro para el residual largo.

## Control exacto
Para cada n impar 1≤n≤14999 se enumeraron sus divisores d y se comparó K(d,n/d) con la suma directa de h_χ(d)χ(n/d) en los tres caracteres, codificados sobre (1,3,5,7) como (+,+,−,−),(+,−,+,−),(+,−,−,+). Se comprobó además que el total por n es 3λ(n), y que K=0 cuando dos clases no triviales distintas aparecen entre los factores primos de d. Resultado: 7.500 identidades, 41.835 comparaciones de coeficiente, 10.898 ceros por clases mixtas; ninguna discrepancia. La prueba anterior no depende de la enumeración.
