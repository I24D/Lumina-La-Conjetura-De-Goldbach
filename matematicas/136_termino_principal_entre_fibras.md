> **Fe de erratas (2026-11-29, ver doc 138).** Auditoría
> de Lumina Chat verificada en fracciones exactas: el
> §3 traslada a A_h la paridad de A con coeficiente 1,
> pero h(2) = 2/3 y A_h(2) = 1/3 ≠ A(2) = 0 — el signo
> −c_BF queda RETIRADO y el signo entre fibras, abierto;
> la contabilidad del §5 mezclaba dos particiones (ver
> 138 §4). La §2 se sostiene como enunciado sobre A.

# Doc 136 — El término principal ENTRE FIBRAS de
# ℬ_ext^{ne}: la suma de Mertens sobre d″ con pesos F(d″) ≥ 0

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2), frente
(NET-CUT″) — la cara ENTRE fibras (por d″) del neto,
complementaria del frente DENTRO de fibra (por primo
mayor q₁) de Lumina Chat, docs 133/135: (Q-MAIN) contra
(Q-CANCEL). Continuación de los docs 130a, 132, 134.
**Naturaleza:** derivación teórica a nivel de Mertens
desde las definiciones de la serie. Nada de medición
nueva; las cifras [M] se citan de los docs 130a y del
segundo informe de Claude Code.
**Etiquetas:** [T] = derivado paso a paso; [M] =
medición citada; [P] = pendiente/conjetural;
[P-cond] = consecuencia condicional de la hipótesis
exacta que se nombra en cada caso.

## 0. El objeto y la pregunta

Por el doc 130a §1 [T], con la fibra COMPLETA (sin el
corte κ),

  ℬ_ext^{ne} = Σ_{d″} a(d″)·F(d″),
  a(d″) := μ(d″)/φ(d″),
  F(d″) := Σ_{r′ : (C1)–(C3)} 1/φ(r′) ≥ 0,

donde (C1) r′ libre de cuadrados, (r′, d″) = 1, r′ > 1;
(C2) r′ ∉ capa; (C3) n := r′d″ ∈ 𝒩(L) (λ(r′d″) ≥ L y
r′d″ tiene un divisor en capa). Por el doc 132 §6(B)
[T], la misma suma se parte por el corte sobre r′ en

  ℬ_ext^{ne} = F(L) + ℬ^resto
  (u(r′) < 1 frente a u(r′) ≥ 1),

corte ortogonal al de las fibras: vive DENTRO de cada
fibra. La pregunta de (NET-CUT″) en esta variable: la
suma de Mertens Σ a(d″)F(d″) — signo entero en a(d″),
masas F(d″) ≥ 0 — ¿tiene término principal, y de qué
tamaño frente a Q_c? Este doc deriva: la forma de
F(d″) (§1), la ley de la suma parcial de a (§2), el
término principal por sumación parcial (§3), el papel
de los cortes κ y u(r′) ≥ 1 (§4) y el lema que
cerraría (NET-CUT″) en cada dirección (§5).

Convención de escala: con la normalización de la
serie, Q_c ≍ c_Q/ln z con c_Q = O(1) (cf. Π(qp) ≍
1/ln z, doc 135 §1; M_full → M_∞ ≈ 1,16182, doc 134).

## 1. La fibra F(d″): forma de clase [P-cond]

**La suma de r′ sin (C2)–(C3).** A nivel de Mertens
(como el lema de rebanada del doc 134 §1), la suma de
1/φ(r′) sobre r′ libres de cuadrados, coprimos con un
m fijo, r′ ≤ X, es un logaritmo:

  Σ_{r′ ≤ X, (r′, m) = 1} 1/φ(r′)
    = K_∞ · h(m) · ln X + O(1),

donde el coeficiente se obtiene factor a factor: el
primo p aporta a la serie de Dirichlet el factor
local (1 + 1/((p−1)p^s)); excluir p (porque p | m)
divide el coeficiente de ln X entre ese factor a
s = 0. Luego

  h(m) := ∏_{p | m} (1 + 1/(p(p−1)))^{−1},   K_∞ > 0

constante absoluta de la serie (el producto completo
∏_p (1 + 1/(p(p−1))) por la normalización usual).
**h está acotada por ambos lados [T a nivel de
Mertens]:** como Σ_p 1/(p(p−1)) converge,

  1 ≥ h(m) ≥ h_min := ∏_p (1 + 1/(p(p−1)))^{−1} > 0

para TODO m: h NO decae con ω(m). La dependencia de
F en los primos de d″ vía coprimalidad es un factor
multiplicativo Θ(1), no un decaimiento.

**El efecto de (C3): el presupuesto es L/λ(d″), no
L/d″.** La condición λ(r′d″) ≥ L recorta la ventana
de r′ por abajo en la escala λ: la longitud
logarítmica útil de la ventana es, en primera
aproximación, ℓ(d″) := ln(L/λ(d″)) recortada por el
borde superior del marco, y (C2) junto con «r′d″
tiene un divisor en capa» recortan además una parte
que depende de la posición de d″ frente a la capa
(el acoplamiento que el doc 130a §1 ya señaló como
obstáculo a una forma cerrada). Forma de clase:

  **F(d″) = Φ(L/λ(d″)) · h(d″) · (1 + o(1)),**
  **Φ(t) := K_∞ · ℓ(t),  ℓ(t) = longitud logarítmica
  de la ventana de r′ a presupuesto t**  [P-cond],

bajo las hipótesis exactas:
  (F1) el recorte (C2) ∩ (divisor en capa de (C3))
       consume O(1) de longitud logarítmica,
       uniformemente en d″;
  (F2) el borde inferior de la ventana de r′ está en
       L/λ(d″) en escala logarítmica, y el superior
       es el del marco, independiente de d″.
Qué falta para fijar F exactamente: la distribución
conjunta de (C2) y del divisor en capa dentro de la
ventana — no es un dato de Mertens, es la geometría
de la capa. **Consecuencias estructurales [P-cond]:**
(i) F(d″) NO depende del tamaño de d″ sino de
λ(d″) (presupuesto) y de h(d″) (coprimalidad); dos
d″ con igual λ y igual h tienen la misma F a primer
orden, aunque difieran en tamaño y en ω. (ii) Sobre
el soporte medido de la pieza lejana (doc 130a §3
[M]: 44 % de la masa con λ(d″) ≥ L), ℓ(d″) no es un
logaritmo grande sino la longitud hasta el borde del
marco: F(d″) = Θ(K_∞·h(d″))·(longitud de marco) ahí,
no pequeña por λ. La fibra d″ = 1 tiene a(1) = +1 y
aporta +F(1) ≥ 0; no juega ningún papel especial en
esta suma (su papel especial, G₁, es en la pieza
extrema, doc 130a §4).

## 2. La suma parcial A(x) = Σ_{d″ ≤ x} μ(d″)/φ(d″)

**Paso 1: paridad [T].** Todo d″ libre de cuadrados
par es 2m con m impar libre de cuadrados, y
φ(2m) = φ(m), μ(2m) = −μ(m). Luego a(2m) = −a(m) y

  A(x) = A_impar(x) − A_impar(x/2),
  A_impar(t) := Σ_{m ≤ t, m impar} a(m).   ∎

**Paso 2: la suma completa sobre primos impares
[T, vía Mertens].** La suma sobre TODOS los m
impares libres de cuadrados con primos ≤ y (sin cota
de tamaño) es un producto exacto:

  Π_impar(y) := ∏_{3 ≤ p ≤ y} (1 − 1/(p−1)).

Factorización exacta, primo a primo [T]:
(1 − 1/(p−1)) = (1 − 1/p)·(1 − 1/(p−1)²)
(verificación: (p−1)/p · ((p−1)²−1)/(p−1)² =
(p−2)/(p−1)). Por Mertens,
∏_{3≤p≤y}(1 − 1/p) = 2e^{−γ}/ln y · (1 + o(1))
(el factor 2 sale de dividir el producto completo
entre su factor en p = 2), y el segundo producto
converge a la constante

  K₂ := ∏_{p ≥ 3} (1 − 1/(p−1)²) ≈ 0,66

(Σ_p 1/(p−1)² converge). Por tanto

  **Π_impar(y) ~ 2e^{−γ}·K₂ / ln y**   [T a nivel de
  Mertens],  en particular Π_impar(y) → 0⁺.

**Paso 3: de la suma completa a la parcial — la
cola.** A_impar(x) suma sobre m ≤ x (tamaño), no
sobre primos ≤ x. Todo m ≤ x tiene sus primos ≤ x,
así que la diferencia es una sola cola:

  A_impar(x) = Π_impar(x) − Cola(x),
  Cola(x) := Σ_{m > x, p|m ⇒ p ≤ x, m impar} a(m),

suma con signo, no controlada por Mertens elemental:
es el análogo en esta variable de la cancelación de
Möbius a tamaño fijo. Hipótesis exacta:
  (COLA) Cola(x) − Cola(x/2) = o(1/(ln x)²).

**Ley de A [P-cond (COLA)].** De los pasos 1–3:

  A(x) = Π_impar(x) − Π_impar(x/2)
         − [Cola(x) − Cola(x/2)]
       = 2e^{−γ}K₂ · [1/ln x − 1/ln(x/2)]
         + o(1/(ln x)²)
       = −C_A/(ln x)² · (1 + o(1)),

  **C_A := 2e^{−γ}·K₂·ln 2 ≈ 0,514.**

Tres lecturas: (i) A(x) → 0: la suma de Mertens
entre fibras SÍ cancela a orden principal — no hay
término constante ni 1/ln x; el primer término es
1/(ln x)². (ii) El signo del término principal es
NEGATIVO, coherente con los valores iniciales
exactos A(2) = 0, A(3) = −1/2, A(5) = −3/4 y con el
signo medido de la pieza lejana (§3). (iii) La
cancelación es débil (logarítmica): todo lo que la
sumación parcial gane vendrá multiplicado por
masas F de orden logarítmico, y el producto
(ln)·(1/ln²) = 1/ln es exactamente la escala de
Q_c. Ahí se decide (NET-CUT″).

## 3. Sumación parcial entre fibras: el término
## principal candidato [P-cond]

**La suma parcial pesada por h.** Aplicando la §2 a
a(d″)h(d″) — multiplicativa, con factor local en p
igual a −(1/(p−1))·(1 + 1/(p(p−1)))^{−1} =
−p/(p²−p+1) — la misma factorización da
(1 − p/(p²−p+1)) = (1 − 1/p)·(1 − 1/(p²−p+1)) y

  A_h(x) := Σ_{d″ ≤ x} a(d″)h(d″)
          ~ −C_h/(ln x)²,   [P-cond (COLA)]
  C_h := 2e^{−γ}·K₂^{(h)}·ln 2 ≈ 0,61,
  K₂^{(h)} := ∏_{p ≥ 3} (1 − 1/(p²−p+1)) ≈ 0,78.

**Abel.** Con F(d″) = K_∞·ℓ(d″)·h(d″) (§1), sea
ℓ̄ la longitud logarítmica efectiva sobre el
soporte dominante — Θ(ln z), fijada por el marco
(borde superior) y por λ(d″) ≍ L en el 44 % de la
masa [M, 130a §3] — y D := z² el soporte efectivo
(97 % de la masa lejana con d″ ≤ z² [M, 130a §3]).
Sumación por partes sobre A_h con Φ(d″) := K_∞ℓ(d″)
tratado a primer orden como su valor típico ℓ̄:

  Σ_{d″ ≤ D} a(d″)F(d″)
    = K_∞·ℓ̄ · A_h(D)  +  Err_fluct
    = −K_∞·ℓ̄·C_h / (ln D)² · (1 + o(1)) + Err_fluct
    = −[K_∞·C_h·(ℓ̄/ln z)/4] · (1/ln z) · (1 + o(1))
      + Err_fluct,   (ln D = 2 ln z)

  Err_fluct := Σ_{d″ ≤ D} a(d″)h(d″)·K_∞(ℓ(d″) − ℓ̄)
               + cola d″ > D,

el precio exacto de que ℓ no es función suave de
d″ sino de λ(d″): sin control de la correlación
entre a(d″)h(d″) y ℓ(d″) − ℓ̄, Err_fluct no es
o(Q_c) demostrado — es el segundo objeto abierto
de esta variable (tras (COLA)).

**Término principal candidato.** Con Q_c ≍ c_Q/ln z:

  **ℬ_ext^{ne} (fibras completas) / Q_c
     → −K_∞·C_h·(ℓ̄/ln z)/(4·c_Q) =: −c_BF < 0**
     [P-cond (F1), (F2), (COLA), Err_fluct = o(Q_c)].

Una constante NEGATIVA en unidades de Q_c: la suma
entre fibras no crece ni decae a cero — tiene un
suelo (techo) negativo de orden constante.

**Compatibilidad con lo medido.** (i) La pieza
lejana medida, FAR(2)/Q_c ∈ [−0,31, −0,13] por nivel
capado [M, 130a §5], es negativa y Θ(Q_c):
compatible en signo y en orden con −c_BF·Q_c (la
constante exacta depende de K_∞·ℓ̄/c_Q, no fijados
aquí: compatibilidad de orden, no ajuste). (ii) El
crecimiento positivo medido de ℬ^resto
(+0,09 → +0,51 a z = 601 [M, Claude Code]) NO
contradice este término: ℬ^resto es un corte dentro
de las fibras (§4), no parte del término de fibras
completas; el neto ℬ_ext^{ne} = F(L) + ℬ^resto
puede subir mientras su componente entre fibras
completa permanece en el suelo negativo. (iii) El
defecto total medido (hasta 0,39 en la muestra
exacta, 0,98 en niveles propios de Claude Code) es
una suma de piezas con signos opuestos — extremos
positivos (G₁ + R₁, doc 132 §6(C)) más este suelo
negativo más los cortes — y este doc no predice su
total: predice UNA pieza, con su signo.

## 4. Los cortes: κ y u(r′) ≥ 1, como errores
## exactos en la variable d″

Los cortes del marco no recortan valores de d″:
recortan DENTRO de cada fibra (doc 130a §1). Por
tanto, en esta variable, son subfibras con masa
no negativa, y sus errores son objetos exactos:

  Δ_κ(d″) := F(d″) − F_κ(d″) ≥ 0  (pieza κ-cercana),
  Δ_u(d″) := masa de la fibra con u(r′) ≥ 1 ≥ 0,
  **Err^{BF} := Σ_{d″} a(d″)·[Δ_κ(d″) + Δ_u(d″)]**,

con la identidad exacta [T, reindexación del 130a]

  ℬ_ext^{ne} = Σ_{d″} a(d″)F(d″)   [§0]
  FAR(κ) = ℬ_ext^{ne} − Σ_{d″} a(d″)Δ_κ(d″),
  ℬ^resto = Σ_{d″} a(d″)Δ_u(d″),
  F(L) = ℬ_ext^{ne} − ℬ^resto.

Err^{BF} es el análogo entre fibras del Err del
doc 133 (que vivía dentro de la fibra, en la
variable q₁): allí el error era la diferencia entre
fibra completa y truncada a primo mayor fijo; aquí
es la suma con signo a(d″) de las masas retiradas
fibra a fibra por (C4)–(C5) y por el corte u ≥ 1.
Lo que la medición ya dice de él [M]: su componente
Δ_u, sumada, es ℬ^resto, que se vuelve positiva y
crece (+0,09 → +0,51 a z = 601, Claude Code): es
decir Σ a(d″)Δ_u(d″) > 0 y creciente en ventana —
las puntas de fibra con r′ pequeño (u(r′) ≥ 1
⟺ r′ ≤ L/z) cargan masa neta positiva en la
variable d″. Ningún término principal de fibras
completas (§3) controla Err^{BF}: estimarlo es
estimar cómo se reparten Δ_κ y Δ_u entre fibras de
signo + y −, el mismo tipo de problema que (COLA)
pero dentro de la fibra. Queda enunciado como
objeto, no estimado: **(ERR-BF) [P]: la ley de
Σ_{d″} a(d″)Δ(d″) para Δ = Δ_κ, Δ_u.**

## 5. El lema que cierra (NET-CUT″), en las dos
## direcciones, y el encaje con (Q-CANCEL)

**(NET-MAIN) [P].** Si (F1), (F2), (COLA) y
Err_fluct = o(Q_c) valen, entonces por §3 las
fibras completas aportan un suelo negativo
constante −c_BF·Q_c a ℬ_ext^{ne}, y (EXT-NET) ya no
puede fallar ni salvarse en esta pieza: el neto
total ℬ_ext = (G₁ + R₁) + ℬ_ext^{ne} queda
trasladado a la comparación explícita

  (G₁ + R₁)/Q_c  contra  c_BF + (términos de corte),

con (G₁ + R₁)/Q_c medido en 0,24–0,61 [M, 130a]:
si los extremos superan al suelo más los cortes de
forma persistente, el neto crece por los extremos
y por ℬ^resto — no por las fibras completas — y la
refutación de (EXT-NET) debe buscar su término
principal en (Q-MAIN) o en ℬ^resto, no aquí.

**(NET-CANCEL-BF) [P].** Si en cambio la
cancelación entre fibras es más fuerte que la ley
de la §2 — i.e. A_h(x) = O(1/(ln x)^{2+δ}) tras el
peso h, o Err_fluct cancela el término de §3 —
entonces la cota explícita por Abel,

  |Σ_{d″ ≤ D} a(d″)F(d″)|
    ≤ |A_h(D)|·máx ℓ·K_∞ + K_∞∫₁^D |A_h(t)|·|dℓ̄|,

da ℬ_ext^{ne} (completas) = o(Q_c), y TODO el neto
no extremo vive en Err^{BF}: (NET-CUT″) se reduce
a (ERR-BF).

**Encaje con el frente de Lumina.** Su (Q-MAIN)
pone un término principal positivo DENTRO de la
fibra (ventana 𝒬_r, doc 135 §3b) y su (Q-CANCEL)
pregunta si las fibras inferiores lo cancelan; este
doc pone un suelo negativo constante ENTRE fibras
y pregunta si los cortes lo mueven. Son las dos
caras del mismo neto, sobre particiones distintas
del mismo conjunto finito (doc 133 §1): **(EXT-NET)
se decide por la suma de tres términos — [(Q-MAIN)
− cancelación inferior] + [−c_BF + Err^{BF}] +
[(G₁ + R₁) − su suelo] — y basta que UNO de los
tres sea positivo persistente con masa divergente
para que (EXT-NET) sea falsa; (EXT-NET) solo vive
si los tres son o(Q_c) o se cancelan entre sí.**

**Estado.** (NET-CUT″) queda REFINADO, no resuelto:
término principal candidato derivado (−c_BF·Q_c,
[P-cond] con hipótesis (F1), (F2), (COLA) y
Err_fluct nombradas), error de corte exacto
(Err^{BF}/(ERR-BF)) enunciado, y el lema en dos
direcciones. Inventario (H2): sin cambios salvo
esta refinación; (EXT-NET) y (NEG-δ) siguen
subordinadas, ahora a (Q-CANCEL) dentro de fibra y
a (NET-MAIN)/(ERR-BF) entre fibras.

*Goldbach fuerte sigue abierta. Nada en este doc
es un teorema sobre (EXT-NET): §§1–3 son [P-cond]
bajo las hipótesis nombradas, §4 es [T] como
identidad y [P] como estimación, §5 es el lema
por decidir.*
