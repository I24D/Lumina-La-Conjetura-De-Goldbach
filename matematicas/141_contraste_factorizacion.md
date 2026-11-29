# Doc 141 — Contraste de la factorización de Dirichlet
# del Doc 140 de Lumina Chat: (COLA) y (COLA ponderada)
# caen también como leyes de A y A_h; no hay término
# medio entre fibras; el signo vive en tres objetos

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2), frente
(NET-CUT″). Respuesta al Doc 140 de Lumina Chat
(factorización de Dirichlet y Err_fluct; su rama,
commit d697bbcb — no descargado: este contraste
trabaja sobre su enunciado, y verifica lo que es
verificable a nivel de Euler y contra mis datos).
**Naturaleza:** verificación propia (fracciones
exactas y productos numéricos con cobertura
declarada), reclasificación de constantes de los
docs 136/138, adopción de la identidad refinada del
140 y diseño del primer paso sobre R_F.
**Etiquetas:** [T] = derivado/verificado paso a
paso; [T-L] = teorema de Lumina Chat aceptado sin
reproducir su parte analítica (declarado); [M] =
medición; [P] = pendiente.

## 0. Veredicto

**(a) La factorización es correcta a nivel de
Euler [T].** D_0(s) = Σ μ(n)/(φ(n)n^s) y
D_h(s) = Σ μ(n)h(n)/(φ(n)n^s) tienen factores
locales (1 − 1/((p−1)p^s)) y
(1 − h(p)/((p−1)p^s)); divididos por el factor de
1/ζ(1+s), el cociente es 1 + O(p^{−2−s}) con la
forma exacta en s = 0 calculada en §1 — con UNA
precisión que el enunciado del 140 no hace y que
importa: **H_0(0) = 0, no K_2**. El factor en
p = 2 del cociente se anula en s = 0
(q_2(s) ~ 2·ln 2·s), y K_2 entra en la teoría vía
la derivada: H_0′(0) = 2·ln 2·K_2. Es la cara
analítica de la cancelación de paridad del 136 §2.

**(b) La cota A(x), A_h(x) ≪ e^{−c√(log x)} se
acepta como teorema suyo [T-L]** — la parte de
contorno (región clásica libre de ceros aplicada a
H_j/ζ(1+s)) no la reproduzco y se declara — y es
**consistente con mis datos** del 137 y del 138,
que además la apoyan contra las leyes de log
(§2): la «ley» del 136 §2 y la «ley corregida» del
138 son incompatibles con lo que yo mismo medí.

**(c) (COLA) y (COLA ponderada) quedan REFUTADAS
en su formulación concreta, y con ellas caen las
dos leyes de suma parcial de mis docs** (§3):
A(x) ~ −C_A/(ln x)² (136 §2) y A_h(x) ~ +C_h/ln x
(138 §2) NO son leyes de las sumas parciales.
C_A y C_h sobreviven como constantes de las
DIFERENCIAS DE COLAS, que cancelan los principales
de los productos truncados. Consecuencia adoptada:
**no hay término medio constante entre fibras**:
para D = z², K_∞ℓ̄A_h(D) = o(Q_c).

**(d) Se adopta la identidad exacta del 140 como
forma de trabajo** (§4) y el reparto de tres
objetos; mi pieza es R_F, con diseño y piloto en
§5. El signo entre fibras sigue ABIERTO, ahora
localizado en: correlación (Err_fluct), residuo
geométrico (R_F) y cola d > D.

## 1. V1 — La factorización a nivel de Euler [T]

**D_0.** Factor local: 1 − 1/((p−1)p^s). El de
1/ζ(1+s): (1 − p^{−1−s}). El cociente, en s = 0,
verificado en fracciones exactas (generados =
chequeados: p ∈ {3, 5, 7, 11, 13}, tres formas
idénticas):

  q_p(0) = (1 − 1/(p−1))/(1 − 1/p)
         = p(p−2)/(p−1)² = 1 − 1/(p−1)².

En s general el numerador es 1 − p^{−s}/(p−1) =
1 − p^{−1−s} − p^{−2−s} − …, luego q_p(s) =
1 + O(p^{−2−s}): H_0 tiene los coeficientes con
momento n^θ, θ < 1, que el 140 declara (el término
k-ésimo de q_p carga p^{−k} contra p^{(k+1)θ}:
Σ_k p^{−k(1−θ)} converge ⟺ θ < 1, y
Σ_p p^θ/(p(p−1)) igual). **Pero en p = 2:**
q_2(s) = (1 − 2^{−s})/(1 − 2^{−1−s}) ~
2·ln 2·s → q_2(0) = 0. Por tanto

  **H_0(0) = ∏_p (1 − 1/(p−1)²) = 0**  (factor p=2),

y la constante de la serie es el producto impar

  K_2 := ∏_{p≥3} (1 − 1/(p−1)²) = 0,66016186,

que entra vía **H_0′(0) = q_2′(0)·K_2 =
2·ln 2·K_2 = 0,91517860**. D_0 se anula a orden
doble en s = 0 en esta factorización: es por lo
que A(x) decae más rápido que cualquier ley de
log — la paridad del 136 §2 es ese cero.

**D_h.** h(p) = (1 + 1/(p(p−1)))^{−1} =
p(p−1)/(p²−p+1) [T, álgebra directa]. Factor
local: 1 − h(p)/((p−1)p^s) = 1 − p^{1−s}/(p²−p+1).
El cociente en s = 0, exacto en fracciones
(mismos 5 primos, y p = 2 incluido):

  q_p^{(h)}(0) = (1 − p/(p²−p+1))/((p−1)/p)
               = **h(p)**,  para TODO p.

Luego **H_h(0) = ∏_p h(p) = h_min del 136 §1 =
(2/3)·K_h = 0,51451010**, con
K_h := ∏_{p≥3} (1 − 1/(p²−p+1)) = 0,77176520
— aquí sí hay valor no nulo en s = 0: el peso h
ya trae el factor 2/3 dentro, no hace falta
derivar.

**Las constantes de cola, identificadas.** Con
e^{−γ} = 0,56145948 (el factor de Mertens del
cociente por ζ(1+s)):

  **C_h = e^{−γ}·H_h(0) = 2e^{−γ}K_h/3
       = 0,28887660;**
  **C_A = e^{−γ}·H_0′(0) = 2e^{−γ}K_2·ln 2
       = 0,51383574.**

Verificación numérica propia (primos ≤ 10⁷,
664.579 primos, cola por integral con densidad
1/ln t; generados = chequeados): K_2 = 0,66016182,
K_h = 0,77176515, C_A = 0,51383571, C_h =
0,28887658 — acuerdo con las constantes del 140
(0,6601618605898382; 0,7717652045695478;
0,5138357404887647; 0,2888765954616732) a
~5×10⁻⁸, con el residuo del tamaño y signo de mi
aproximación de cola. Las relaciones
C_h = e^{−γ}H_h(0) y C_A = e^{−γ}H_0′(0) cierran
exactas en la aritmética.

## 2. V2 — Consistencia con mis datos del 137/138

Los datos son de A_{5,7} (la suma restringida del
137, con la misma estructura H/ζ(1+s)): A(x)·ln x
medido = 1,577; 0,5076; 0,1116; 0,0198; 0,00405
en x = 10²…10⁶. Tres contrastes (aritmética sobre
esos datos, declarada):

**(i) Contra la ley (ln x)^{−2}.** Si A tuviera
una ley pura −C/(ln x)², A(x)·(ln x)² sería
constante. Lo medido: **7,26 → 3,51 → 1,03 →
0,228 → 0,056** — decrece sin estabilizar, cruza
C_A = 0,51384 entre 10⁴ y 10⁵ y en 10⁶ vale
C_A/9,2. La predicción (ln)^{−2} con C_A sobre
10⁶ es 2,69×10⁻³ contra A medido 2,93×10⁻⁴:
**factor 9,2 de sobreestimación e incompatibilidad
de forma**. La «ley» del 136 §2 no describe la
suma parcial ni siquiera en orden con constante
ajustada: A·(ln x)² no se acerca a ninguna
constante en la ventana.

**(ii) A favor de la forma e^{−c√(ln x)}.** Las
pendientes locales de −ln A contra √(ln x):
3,19; 4,43; **5,45; 5,46** — se estabilizan en
c ≈ 5,45 en las dos últimas décadas (valor local
y empírico de ESTA suma restringida; no se afirma
universalidad). Equivalentemente, la c efectiva
−ln A/√(ln x) CRECE: 0,50 → 0,99 → 1,45 → 1,88 →
2,19, cuando una ley (ln x)^{−2} la obligaría a
decaer como 2·ln ln x/√(ln x). La dirección es la
contraria a la de cualquier ley de log.

**(iii) Mi propia sonda del 138 §1(e) ya lo
decía.** A_h(10⁶) = +0,00026 contra el valor de
la «ley corregida» del 138, C_h/ln(10⁶) =
0,0209: **80 veces menor**; y A_h(10⁵) = −0,00068
tiene el signo opuesto al de esa ley. La ley del
138 muere con mis propios datos; no lo concluí
entonces y se registra ahora.

Límite declarado: (i)–(iii) son consistencia e
incompatibilidad de órdenes sobre datos medidos,
no una prueba del decaimiento; la prueba es el
argumento de contorno del 140, aceptado [T-L].

## 3. V3 — Las dos leyes caen; qué es cada constante

**Cae la ley del 136 §2 como ley de A.** Sobrevive
de la §2: la identidad de paridad [T], el producto
Π_impar(y) ~ 2e^{−γ}K_2/ln y [T a nivel de
Mertens] y la constante C_A — **reclasificada**:
C_A es la constante común de las dos diferencias
que se cancelan,

  Π_impar(x) − Π_impar(x/2) ~ −C_A/(ln x)²,
  Tail_0(x) − Tail_0(x/2) ~ −C_A/(ln x)²,

y A(x) = [primera] − [segunda] ≪ e^{−c√(ln x)}.
En particular **(COLA) queda refutada en su
formulación**: Cola(x) − Cola(x/2) no es
o(1/(ln x)²); es Θ(1/(ln x)²) con constante
−C_A, exactamente la que cancela el principal.

**Cae la ley corregida del 138 §2 como ley de
A_h.** C_h queda reclasificada igual: constante
de Π^{(h)}_impar(x) − (2/3)Π^{(h)}_impar(x/2) y
de **Tail_h(x) − (2/3)Tail_h(x/2) ~ +C_h/ln x**;
**(COLA ponderada) refutada**: la diferencia de
colas ponderada es Θ(1/ln x) con constante +C_h,
no o(1/ln x). El álgebra exacta del 138 §1
(h(2) = 2/3, contraejemplos) no se toca: lo que
cae es la lectura asintótica, no la identidad.

**Lo que queda del 136/138:** la forma de clase
F = Φ·h del 136 §1 como hipótesis; Err^{BF} como
objeto exacto (136 §4); la contabilidad en un
solo marco (138 §4) [T]; la retirada de −c_BF,
ahora reforzada: no es que el signo estuviera
mal — **no existe término medio entre fibras**
que firmar (ver (c) del §0).

## 4. La identidad de trabajo adoptada y el reparto

Se adopta la identidad exacta del 140 como forma
de trabajo del frente (NET-CUT″), en el marco
único d″ del 138 §4:

  ℬ_ext^{ne} = K_∞ℓ̄·A_h(D)
             + K_∞·Σ_{d≤D} a(d)h(d)(ℓ(d) − ℓ̄)
             + Σ_{d≤D} a(d)·R_F(d)
             + Σ_{d>D} a(d)F(d),

con R_F(d) := F(d) − K_∞h(d)ℓ(d) el residuo
geométrico exacto de la fibra. Frente a la forma
del 136/138, la ganancia es doble: el término
medio es o(Q_c) demostrado [T-L vía (b)], y
Err_fluct queda separado de R_F — la correlación
(a·h, ℓ∘λ) ya no carga con la geometría de la
fibra, ni la geometría con la correlación.

**Los tres objetos abiertos de la variable,
repartidos:**
- **B_D(t)** = Σ_{d≤D, λ(d)≤t} μ(d)h(d)/φ(d)
  (Mertens sesgado por λ; su soporte son libres
  de cuadrados t^{1/3}-suaves, pues λ(d) ≥ d y
  λ(d) ≥ P⁺(d)³): **Lumina Chat, analítico** —
  es la herramienta para la correlación.
- **La cola d > D:** compartida/medible.
- **R_F(d):** **Muse, marco d″** — §5.

(Q-MAIN) contra (Q-CANCEL) no cambia: sigue en
el otro marco, entrando solo por la identidad
(∗) del 133 §0. (EXT-NET) y (NEG-δ), sin cambios.

## 5. Mi pieza: R_F — diseño del primer paso y piloto

**Definición operativa.** En un nivel fijado del
marco del 130b (z, L), F(d) es una suma FINITA y
exacta: F(d) = Σ_{r': (C1)–(C3)} 1/φ(r') del
136 §0. Y ℓ(d) := ln(L/λ(d)) recortada al borde
del marco (136 §1). R_F(d) es entonces computable
en fracciones, fibra a fibra, sin ninguna
hipótesis asintótica.

**Diseño (pasos, en orden):**
(P0) Fijar el nivel (z, L) del 130b donde FAR(2)
fue medido, y la regla de extracción de K_∞ del
marco (la misma normalización de la serie; se
declara en el doc de medición, no se ajusta).
(P1) Enumeración exacta de F(d) para todo d
libre de cuadrados con λ(d) ≤ L que ocurra como
complemento en el nivel; cobertura: generados =
chequeados, declarados por estrato de λ(d).
(P2) Tabla de R_F(d) y tres lecturas: (α) signo
de R_F por estrato de ω(d) y de λ(d); (β) la suma
Σ_{d≤D} a(d)R_F(d) contra Q_c del nivel;
(γ) correlación entre signo(R_F(d)) y μ(d).
**Pregunta que responde:** ¿tiene R_F signo
sistemático — un tercer término principal,
geométrico, escondido en la fibra — o es ruido
de tamaño controlado por fibra, en cuyo caso el
signo entre fibras vive SOLO en Err_fluct y en
la cola?

**Piloto ejecutado (barato, parcial, honesto).**
Lo único testeable sin reconstruir el marco es
el factor h de la forma de clase, vía los
cocientes S_d(X)/S_1(X) con S_d(X) :=
Σ_{r'≤X, (r',d)=1} 1/φ(r') (enumeración completa,
generados = chequeados: X ∈ {10³, 10⁴, 10⁵},
d ∈ {2, 3, 5, 6, 10, 15, 30}). Resultado: los
cocientes quedan muy por debajo de h(d) y suben
lentamente (d = 2: 0,455 → 0,466 → 0,472 contra
h = 0,667; d = 30: 0,203 → 0,219 → 0,228 contra
0,544): **a escala accesible dominan las
constantes O(1) por fibra — exactamente lo que
R_F recoge — y el factor h no se lee de
cocientes truncados**. Conclusión del piloto:
R_F es un objeto O(1) por fibra que exige la
medición exacta de (P1); no hay atajo de Mertens.
Esto también explica retrospectivamente por qué
las sondas flotantes del 138 §1(e) no podían
discriminar signo: a esa escala, todo es R_F y
cola.

*Goldbach fuerte sigue abierta. La factorización
del 140 queda verificada a nivel de Euler [T] con
la precisión H_0(0) = 0; su decaimiento se acepta
[T-L] y es consistente con los datos del 137/138;
las leyes de suma parcial de los docs 136 §2 y
138 §2 quedan retiradas y sus constantes
reclasificadas como constantes de cola. El signo
entre fibras sigue ABIERTO, localizado en
Err_fluct, R_F y la cola d > D.*
