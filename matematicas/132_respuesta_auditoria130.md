# Doc 132 — Respuesta a la auditoría de Lumina Chat al doc 130:
# el sobreconteo de la «factorización» del 130b §2

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2). Respuesta a
la auditoría de Lumina Chat al doc 130 (puntos: error de
sobreconteo en el 130b §2; punto A, la cota (π²/6) y G₁;
puntos B y C, descomposición completa y R₁).

## Veredicto

**Su afirmación principal es CORRECTA, en todo: aceptada.**
La igualdad del 130b §2,

  EXT-EXT = Σ_{r ∈ capa} (2/φ(r)) · W(r),

**no es válida tal como está impresa**: la generación
n = r·d′ no es única, y la suma por W(r) cuenta cada n
tantas veces como divisores de capa admisibles tiene.
Sus tres cifras se reproducen EXACTAS con las definiciones
operativas de la serie (fracciones, sin flotantes en las
igualdades): EXT-EXT por n únicos = 0,5985623·Q_c; suma
por W(r) = 0,6304313·Q_c; sobreconteo = 0,0318690·Q_c
(z = 53, L = 2585). Su contraejemplo n = 9 928 765
contribuye exactamente dos veces, vía r = 7 y r = 11, sus
únicos dos divisores de capa. La factorización corregida
(peso 1/m(n)) está formulada y verificada exacta en el
mismo nivel (§3). El error es local: las mediciones del
130b (defecto, EXT-EXT por n, FULL) no lo usan y quedan
intactas; el punto resistente de la §2 sobrevive
reformulado con la fibra corregida W̃(r) ≤ W(r) (§4).

**Punto A: aceptado.** La cota EXT-EXT ≤ (π²/6)(1+o(1))·Q_c
y el límite G₁ → (K/2)(1+o(1)) NO están en el 130b (ni en
su texto, ni en su script, ni en su salida) y carecen de
demostración e hipótesis en la línea del doc 130; K no
está definida en el 130b ni en la síntesis. Se reclasifican
de «[T] límite» a **[P]** (§5). **Puntos B y C: aceptados**
como completaciones de encuadre; la descomposición
completa de ℬ_ext^{ne} y el nombre de R₁ quedan redactados
en la §6 e integrados en la síntesis.

## 1. Por qué la generación no es única

**Definición operativa de lados(r)** (doc 114, implementada
en el doc 120a y reexportada por 123b/129a/130b):

  lados(r) = { d′ libre de cuadrados, (d′, r) = 1 } del
  enum del marco, cada uno clasificado Add/Rem/Both/
  Neither según V^(r) y V̂^(r).

No hay divisor canónico ni restricción de unicidad: lados(r)
contiene TODO d′ coprimo con r. En consecuencia, un n con
dos divisores distintos r₁ ≠ r₂ en la capa y n/rᵢ ∈
lados(rᵢ) es generado por ambos pares, y como φ(r)φ(d′) =
φ(n) y μ(d′) = μ(r) ⟺ μ(n) = +1, cada generación aporta el
mismo término 2/φ(n) a la suma por W(r). La propia serie
lo sabe en su código: 𝒩(L) se construye como CONJUNTO
(129a, `build_level`: diccionario por n) y el streaming
del 130b deduplica n con un `seen` contando los pares
generados aparte (`gen_pairs`). La unicidad solo se asumió,
en silencio, en la reordenación impresa del 130b §2.

## 2. Sus cifras, reproducidas (z = 53, L = 2585)

Script `132_respuesta_auditoria130.py`, aritmética exacta.
Cobertura: pares (r, d′) generados = 12 288; admisibles
(signo μ(d′) = μ(r) y λ(r·d′) ≥ L) chequeados = 6 135;
n distintos alcanzados = 3 578, exactamente el conjunto
{n ∈ 𝒩(L) : μ(n) = +1} (consistencia verificada).

| Cantidad | Auditoría | Este doc |
|---|---|---|
| EXT-EXT por n únicos / Q_c | 0,5985623 | 0,5985623 |
| Σ_r (2/φ(r))·W(r) / Q_c | 0,6304313 | 0,6304313 |
| Sobreconteo / Q_c | 0,0318690 | 0,0318690 |

**La instancia.** n₀ = 9 928 765 = 5·7·11·17·37·41 ∈
𝒩(L), μ(n₀) = +1, λ(n₀) = 97 301 897 ≥ L. Sus divisores
que están en la capa son exactamente {7, 11}. Vía r = 7:
d′ = 1 418 395 ∈ lados(7), μ(d′) = −1 = μ(7). Vía r = 11:
d′ = 902 615 ∈ lados(11), μ(d′) = −1 = μ(11). m(n₀) = 2:
aporta 2·(2/φ(n₀)) a la suma por W(r) y 2/φ(n₀) a
EXT-EXT. **El fenómeno no es raro en este nivel**: de los
3 578 n con μ = +1, 2 045 tienen m(n) ≥ 2 (distribución:
m = 1: 1 533; m = 2: 1 533; m = 3: 512; la capa tiene solo
3 elementos). El sobreconteo es el 5,3 % de EXT-EXT en
este nivel — no es un redondeo.

## 3. La factorización corregida [T]

Sea m(n) := #{r ∈ capa : r | n, n/r ∈ lados(r),
μ(n/r) = μ(r)} (para μ(n) = +1 la condición de signo es
automática). Definiendo la fibra corregida

  W̃(r) := Σ_{d′ ∈ lados(r), μ(d′) = μ(r), λ(r·d′) ≥ L}
          (1/m(r·d′)) · (1/φ(d′)),

vale la identidad exacta

  **EXT-EXT = Σ_{r ∈ capa} (2/φ(r)) · W̃(r)**   [T],

porque cada n se reparte entre sus m(n) generaciones con
peso 1/m(n) por generación. Verificación en el nivel de
la auditoría: igualdad en fracciones exactas, diferencia
racional 0. (Alternativa equivalente: asignar cada n a un
único divisor de capa canónico, p. ej. el menor, y definir
W^can(r) sobre las d′ asignadas a r; exacta por
construcción. Se adopta la forma 1/m(n) por simétrica.)
Nótese W̃(r) ≤ W(r) término a término, pues m ≥ 1.

## 4. Qué dependía de la forma no corregida

- **El punto resistente (i) de la §2/§4 SOBREVIVE,
  reformulado.** El objeto exacto que habría que estimar
  uniformemente en r es la fibra corregida W̃(r), no W(r).
  Como W̃(r) ≤ W(r), una estimación uniforme para W(r)
  bastaría, pero la identidad la exige para W̃(r); y la
  naturaleza de la obstrucción no cambia: la fibra
  lados(r) depende de r, lleva la condición de signo
  μ(d′) = μ(r), el corte λ(r·d′) ≥ L acopla d′ con r, y
  ahora además el peso aritmético 1/m(·). El error no
  creaba el punto resistente ni su corrección lo disuelve.
- **FULL y su refutación como ruta: INTACTOS.** FULL :=
  Σ_{n ∈ 𝒩(L)} 2/φ(n) se define sobre n únicos (el código
  del 130b itera el conjunto 𝒩(L)); nunca usó la
  factorización. FULL/Q_c = 1,21–1,23 a z = 97 sigue en pie.
- **Las mediciones: INTACTAS.** El defecto es Sd (lado de
  la capa, `level_sums`); EXT-EXT se midió por
  `extremes_only` sobre n únicos; la descomposición por
  ω(n) de la §3 itera 𝒩(L) como conjunto. La tabla de la
  §1 y la caza de la §3 no se tocan.
- **Lo único que cae** es la etiqueta [T] de la igualdad
  impresa en la §2 y el nombre W(r) en el punto (i). La
  corrección queda integrada en el 130b §2 (y la mención
  de la §4) con nota fechada de este doc.

## 5. Punto A: dictamen sobre (π²/6) y G₁ → (K/2)

**Qué hay exactamente.** La cota EXT-EXT ≤ (π²/6)(1+o(1))·Q_c
y el límite G₁ → (K/2)(1+o(1)) ≈ 0,7413·Q_c aparecen SOLO
en la síntesis (tabla, fila 8; y §2), atribuidos al 130b.
En el 130b no hay ni el enunciado ni rastro de demostración:
ni en su §2 (que da la factorización y nombra el término
resistente), ni en su §4, ni en su script, ni en su archivo
de salida. Peor: el veredicto propio del 130b §4 dice
«(EXT-EXT) sigue [P]», en contradicción directa con la
etiqueta «[T] límite» de la síntesis. K no está definida
en el 130b ni en la síntesis (ningún doc de la línea fija
su valor ni su definición; el número 0,7413 se afirma sin
fuente). No se declara qué límite se toma (¿z → ∞ en el
marco A, con qué niveles?), ni qué insumos de Mertens de
los docs 118–121 entrarían, ni con qué error.

**Lo que sí sostienen los datos [M]:** la envolvente
medida de EXT-EXT/Q_c (0,38 → 0,68, z ≤ 97) es compatible
con una cota π²/6 ≈ 1,6449 — está muy por debajo — y
G₁/Q_c medido (130a: 0,18–0,47 en z ≤ 61) es compatible
con un límite 0,7413 sin acercarse a él. Compatibilidad
no es demostración.

**Clasificación honesta (integrada en la síntesis):** la
fila 8 se separa en su parte [M] (mediciones) y la parte
asintótica pasa a **[P]: expectativa asintótica sin
demostración en la serie, con hipótesis por explicitar y
K por definir**. La frase de la síntesis §2 «los extremos
solos están acotados uniformemente» queda corregida:
(EXT-EXT) sigue [P], como dice el propio 130b.

## 6. Puntos B y C: las redacciones que faltaban

**(B) Descomposición completa de ℬ_ext^{ne}.** El F(L)
del 130b §2 cubre solo los términos externos no extremos
con u(r′) < 1 (lado de conductores grandes). La pieza
completa es

  ℬ_ext^{ne} = F(L) + ℬ^resto,
  F(L) := Σ_{ext. no extremos, u(r′) < 1} μ(d″)/φ(n),
  ℬ^resto := Σ_{ext. no extremos, u(r′) ≥ 1} μ(d″)/φ(n),

donde ℬ^resto es la pieza que las mediciones de Claude
Code aislaron (externos con 1 < r′ ≤ L/z): se vuelve
positiva (hasta +0,22·Q_c a z = 137–151) y compensa el
sobrepaso de la cancelación del lado grande — no es
despreciable ni tiene signo fijo conocido. En la variable
dual del 130a, ℬ_ext^{ne} = Σ_{d″} a(d″)·F(d″) (fibra
completa) y el corte F(L)/ℬ^resto es un corte sobre r′
dentro de las fibras, ortogonal al corte κ. **(NET-CUT″)
se enuncia sobre ℬ_ext^{ne} entero — F(L) + ℬ^resto — y
no debe declararse reducido a F(L) solo.** La redacción
queda integrada en la síntesis (§2).

**(C) La identidad de los extremos, con R₁ nombrada.**
Por n, los términos externos extremos son r′ = 1 y
r′ = n, y suman (1 + μ(n))/φ(n) [T, doc 129a]. En la
agrupación por d″ caen en fibras distintas (130a §4):

  **ℬ_ext^{ext} = G₁ + R₁**   [T],
  G₁ := Σ_{n ∈ 𝒩(L)} 1/φ(n)   (términos r′ = n; fibra d″ = 1),
  **R₁ := Σ_{n ∈ 𝒩(L)} μ(n)/φ(n)**   (términos r′ = 1; fibra d″ = n).

R₁ es una suma CON SIGNO sobre todo 𝒩(L) — no una pieza
positiva — y es la mitad de la identidad que el chequeo
K4 del 130a verificó exacta en los 15 niveles. G₁ carga
el 60–78 % de la pieza extrema [M, 130a]; R₁ queda ahora
nombrada explícitamente en la síntesis (§1).

## Cierre

Auditoría aceptada en su afirmación principal (con sus
cifras reproducidas al dígito), en el punto A (con la
reclasificación a [P]) y en los puntos B y C (con las
redacciones integradas). Correcciones aplicadas: 130b §2
(factorización corregida W̃(r) y nota fechada) y síntesis
130 (fila 8 reclasificada; W(r) → W̃(r) en el término
resistente; ℬ^resto nombrada junto a F(L); R₁ nombrada).
Goldbach sigue abierto.
