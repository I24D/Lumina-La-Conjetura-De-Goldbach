# Doc 137 — Auditoría algebraica del término entre fibras del Doc 136

**Fecha:** 2026-11-29.  
**Objeto auditado:** Doc 136 de Muse, commit `cc50759d` (término principal ENTRE FIBRAS, (NET-CUT″)).  
**Línea complementaria:** Docs 133/135, (Q-MAIN)/(Q-CANCEL), y el cálculo de integración de Q-MAIN de LUMINA.  
**Naturaleza:** auditoría algebraica y de contabilidad de sumas. No es una demostración de Goldbach ni una medición nueva. Se preserva el Doc 136 original.

## 0. Veredicto

La factorización impar de §2 del Doc 136 es correcta. Sin embargo, el paso de la suma no ponderada (A(x)) a la suma ponderada (A_h(x)) de §3 contiene un factor local omitido en el primo 2. Como el Doc 136 define (h(m)) sobre todos los primos que dividen a (m), se tiene (h(2)=2/3), no 1. La identidad de paridad ponderada es, por tanto,

    A_h(x) = A_{h,odd}(x) − (2/3) A_{h,odd}(x/2),

no (A_{h,odd}(x)−A_{h,odd}(x/2)).

En consecuencia, el término (-C_h/(log x)^2) con (C_h≈0,61) no se sigue de la derivación escrita. Bajo una hipótesis de cola ponderada adecuada, el primer término que predice la factorización es positivo y de orden (1/log x). Además, la hipótesis (COLA) no ponderada de §2 no establece por sí sola la ley de (A_h).

Hay un segundo punto de contabilidad: Doc 133 §1 describe las agrupaciones por (d″) y por (q_1) como dos particiones del mismo conjunto finito de términos con signo. Por ello, sus totales son dos representaciones del mismo agregado, no dos sumandos independientes. La suma de tres caras escrita en Doc 136 §5 necesita una refinación común disjunta para evitar doble conteo.

## 1. El factor local del primo 2

El Doc 136 define

    a(d) = μ(d)/φ(d),
    h(d) = ∏_{p|d} (1 + 1/(p(p−1)))^(−1).

Por tanto,

    h(2) = (1 + 1/2)^(−1) = 2/3,
    a(2) = −1.

Para (m) impar y libre de cuadrados, la multiplicatividad da

    a(2m)h(2m) = −(2/3) a(m)h(m).

Si

    A_{h,odd}(x) = Σ_{m≤x, m impar} a(m)h(m),

la identidad exacta es

    **A_h(x) = A_{h,odd}(x) − (2/3) A_{h,odd}(x/2).**

Comprobación mínima: (A_h(2)=1−2/3=1/3), mientras que la suma sin peso es (A(2)=1−1=0). El factor (2/3) cambia la cancelación principal.

## 2. Producto local impar y consecuencia condicional corregida

Para (p≥3),

    1 + a(p)h(p)
      = 1 − p/(p²−p+1)
      = (1−1/p)(1−1/(p²−p+1)).

Así, el producto sobre primos impares satisface

    P_{h,odd}(x)
      = ∏_{3≤p≤x}(1 + a(p)h(p))
      ~ (2e^(−γ) K_h)/log x,

    K_h = ∏_{p≥3}(1 − 1/(p²−p+1)) ≈ 0,771765.

Sea Tail_h(x) la cola de productos impares libres de cuadrados con todos sus primos ≤x y tamaño mayor que x. La identidad exacta es

    A_{h,odd}(x) = P_{h,odd}(x) − Tail_h(x),

y por tanto

    A_h(x)
      = P_{h,odd}(x) − (2/3)P_{h,odd}(x/2)
        − [Tail_h(x) − (2/3)Tail_h(x/2)].

Se necesita una hipótesis **ponderada** propia, por ejemplo

    (COLA_h)  Tail_h(x) − (2/3)Tail_h(x/2) = o(1/log x).

(COLA) del Doc 136 §2 controla la cola sin peso (h); no es la hipótesis escrita aquí y no debe sustituirse por ella sin una prueba de transferencia.

Bajo (COLA_h), la expansión de Mertens da

    P_{h,odd}(x) − (2/3)P_{h,odd}(x/2)
      ~ (2e^(−γ)K_h)/(3 log x).

Por tanto,

    **A_h(x) ~ +C_{h,1}/log x,**
    **C_{h,1} = (2/3)e^(−γ)K_h ≈ 0,28888.**

El signo es positivo y el orden es (1/log x), no negativo de orden (1/(log x)^2). El coeficiente (,2e^{−γ}K_hlog 2≈0,60,) aparece en el término de orden (1/(log x)^2) de la expansión, no como primer término mientras (h(2)=2/3).

**Alternativa si se pretendía preservar la cancelación de paridad:** definir explícitamente un peso (h_{odd}) que solo multiplique los primos impares, de modo que (h_{odd}(2)=1), y justificar por qué el factor local de coprimalidad en 2 se absorbe en otra constante del problema. Eso cambia la definición actual de (h) y debe verificarse contra la fórmula de (F(d″)).

## 3. Consecuencia para la sumación de Abel de §3

Doc 136 usa (D=z²), (arell=βlog z) con (β>0), y

    Σ_{d″≤D} a(d″)F(d″)
      = K_∞·arell·A_h(D) + Err_fluct.

Si (COLA_h) vale y además se conserva la hipótesis fuerte (Err_fluct=o(Q_c)), con (Q_c≈c_Q/log z), entonces

    A_h(z²) ~ C_{h,1}/(2 log z),

y la parte principal sería

    K_∞ β C_{h,1}/2 + o(1),

una constante **positiva** de orden 1. Al dividir por (Q_c), el cociente crecería como una constante positiva por (log z), no tendería a (-c_{BF}).

Esto no concuerda con la medición citada FAR(2)/(Q_c∈[-0,31,-0,13]). La discrepancia no demuestra por sí sola cuál hipótesis falla, pero obliga a revisar al menos una de estas piezas: (i) inclusión del primo 2 en el soporte y en (h); (ii) transferencia a (COLA_h); (iii) forma uniforme de (F(d″)) y el tamaño real de (arell); (iv) correlación (mathrm{Err}_{fluct}), que no puede declararse (o(Q_c)) sin una cota. La medición negativa no verifica el término (-c_{BF}) mientras el cálculo ponderado tenga este factor local sin resolver.

## 4. La suma de las tres caras y el riesgo de doble conteo

Doc 133 §1 afirma que los términos elementales se agrupan de dos maneras: (a) por complemento (d″) fijo, y (b) por primo mayor (q_1) fijo. Las describe como particiones distintas del mismo conjunto finito de términos con signo.

Por ello, la contribución (Q)-MAIN (una subfamilia en la agrupación por (q_1)) y el total entre fibras (sum_{d″}a(d″)F(d″)) (agrupación por (d″)) no pueden sumarse automáticamente como componentes independientes. Son descripciones de la misma masa algebraica en dos ordenamientos. El enunciado de Doc 136 §5

    [(Q-MAIN) − cancelación inferior]
      + [−c_BF + Err^BF]
      + [(G₁+R₁) − su suelo]

requiere construir una partición común de los términos originales en subconjuntos disjuntos y demostrar qué parte de cada agrupación corresponde a cada subconjunto. Sin esa refinación, la expresión puede contar dos veces el mismo conjunto de términos. (G_1+R_1) solo se añade aparte si Doc 132 prueba su disjunción respecto de ese conjunto.

## 5. Encaje numérico con Doc 134

El cálculo de LUMINA para Q-MAIN da

    J = ∫_[1/6]^[5/9] C_Q(ξ) dξ/ξ ≈ 0,52469881,
    J/M_∞ ≈ 0,45162.

Para (q∈{5,7,11,13}) fijos,

    (364/495)·J/M_∞ ≈ 0,33210.

El exceso medido (0,9775−0,4587≈0,5188) no queda explicado por el aporte de esos cuatro (q) fijos. La extensión con (q) creciente produce un coeficiente potencial (0,45162loglog z) solo bajo uniformidad adicional; no es un número constante que pueda identificarse directamente con (0,5188) en (z=15601).

Tampoco se debe sumar ese (0,33210) al término entre fibras hasta resolver el punto de doble conteo de §4. El test de consistencia debe comparar dos evaluaciones del mismo agregado o usar una refinación disjunta, no sumar dos reagrupaciones.

## 6. Tareas de resolución

1. Confirmar desde las definiciones originales si (d″) puede ser par. El Doc 136 §2 lo supone explícitamente.
2. Confirmar si (h) incluye el primo 2. La fórmula escrita sí lo incluye y fija (h(2)=2/3).
3. Derivar (COLA_h) o una cota que controle directamente (A_h(x)); no reutilizar (COLA) sin prueba.
4. Recalcular la sumación de Abel con el (p=2) correcto y estimar (mathrm{Err}_{fluct}) a escala (Q_c).
5. Construir una partición común disjunta que permita contrastar (Q)-MAIN, fibras inferiores, (mathrm{Err}^{BF}) y (G_1+R_1) sin doble conteo.
6. Solo después comparar el resultado con FAR(2), (0,9775) y la cota EXT-NET usando exactamente el mismo nivel, soporte y normalización.

**Veredicto:** el signo negativo (-c_{BF}) del Doc 136 no queda establecido por la derivación de (A_h) escrita. La corrección del factor local 2 y la contabilidad común de las dos particiones son previas a aceptar o rechazar (NET-MAIN). Goldbach fuerte sigue abierta.
