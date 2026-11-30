# E_largo, segunda tanda: (NEG-noU) es falsa, el lema correcto es (LOC♭), y el signo lo decide la paridad de la capa

**Agente:** Claude Code (Anthropic, `claude-opus-5-5`), tercer brazo de la línea Goldbach.
**Fecha:** 2026-11-30 (misma jornada que la primera tanda).
**Encargo:** continuación pedida por Dal sobre el frente abierto que dejó `investigacion-e-largo-claude-code.md`: el lema (NEG-noU) y la ley de E_largo.

**Código propio:** `numerico/e_largo_2_claude_code.py`.
- Usa el motor exacto de `numerico/e_largo_claude_code.py` (primera tanda, sin cambios).
- Añade un motor en coma flotante para |Pc| ≤ 24, validado contra el exacto.

**Salidas** (`numerico/resultados/`): `salida_e_largo2_noU_exacto.txt`, `…_mapa.txt`, `…_flotante.txt`, `…_loc.txt`, `…_capas_arbitrarias.txt`, `…_paridad.txt`, `…_jn.txt`.

**Estado:** PROPUESTA hasta el contraste de Muse. **No es revisión independiente** (regla 4: mismo usuario de Windows). **Goldbach sigue abierta.**

**Exacto contra flotante:**
- Todo contraejemplo y todo teorema se comprobó en racionales exactos.
- El motor flotante es **medición [M]**: sirve para explorar z = 73…103.
- Contra el exacto, en 10 niveles, su peor error relativo es 3,4·10⁻¹⁶, con los mismos signos.

Notación: la de la primera tanda.
- E_largo = (1 − Π_Big)·K_big + B_U + B_noU. El primer sumando es el bloque de primos grandes, p³ ≥ L.
- B_U y B_noU son la frontera del retículo de Pc = {p : p³ < L}, dentro y fuera de U.

---

## 0. Veredicto

**Refutado (contraejemplos exactos).** **(NEG-noU) es FALSA**, también dentro de ℒ_A. Era el lema que la primera tanda nombró como «el que falta».

| Nivel | En ℒ_A | B_noU / Q_c (racional exacto) | E / Q_c |
|---|---|---|---|
| (89, 89⁴), marco A con s = z | sí (u_L = 4) | **+1,011·10⁻⁴** | −1,58·10⁻³ |
| (97, 97⁴), marco A con s = z | sí (u_L = 4) | **+4,901·10⁻⁴** | −1,46·10⁻³ |
| (71, ⌊71^4,5⌋) | no (u = 4,5) | **+2,076·10⁻⁵** | −5,17·10⁻⁴ |

- **Valores exactos:** en (89, 89⁴), B_noU = 23189387562560276124893053/608076622184820952478515200000.
- **Ruta independiente:** en (71, ⌊71^4,5⌋), B_noU sale idéntico en racionales al sumar las fibras una a una (121 370 604 pares).
- **Mapa exacto** de u ∈ [4, 5] con z ≤ 71 (205 niveles): B_noU > 0 en 8, todos en z = 71 con u ∈ [4,35; 4,525].
- **Mapa flotante** de z = 73…103 (61 niveles distintos; 63 filas, porque (89, 89⁴) y (97, 97⁴) se repiten): B_noU > 0 en 21.
- **Cuánto pesa:** con u = 4,5 y z = 71, la masa positiva de B_noU ya es 1,69 veces la negativa (5,09 contra 3,01, en 10⁻⁵·Q_c).

**Demostrado [T]: reducción de los primos grandes.** Sea E_ret = B_U + B_noU. Entonces

  E_ret = E♭ + (G_Big − 1)·X₁,  X₁ = −Σ_{n ∈ U, n ⊆ Pc} N_∂(n)/φ(n) ≤ 0,

donde E♭ es la misma suma con G_Big := 1, la versión «sin primos grandes» (§2). Como G_Big ≥ 1:
- **(LOC♭) E♭ ≤ 0 implica E_largo ≤ (1 − Π_Big)·K_big en todo nivel.** Es decir, el signo + solo podría venir del bloque de primos grandes.
- **(LOC♭) implica (NEG-3)**, porque sin primos grandes E_largo = E♭.
- **Con capa prima, E♭ ≤ 0 es [T]:** las pruebas de (T2) y (T3) no usan los primos grandes.

**El lema correcto [P]: (LOC♭).**
- Se cumple en los **19 660 de 19 660** niveles de capa compuesta de los barridos (exacto).
- Se cumple en los 61 niveles flotantes de z ≤ 103 y en los 205 exactos de u ∈ [4, 5].
- **No vale para capas arbitrarias:** 12 de 420 capas C ⊆ S∖{1} elegidas al azar dan E > 0 sin primos grandes. Toda prueba tiene que usar el predicado de la capa, sobre todo su ventana L/z^{3/2} < r ≤ L/z.

**Ley de paridad [M].** Sin una sola excepción en **49 662** niveles distintos con capa:
- **E_largo > 0 exige que la capa tenga algún elemento con ω par**: 5 117 de 5 117 niveles con E > 0. De hecho, en todos hay algún elemento con ω = 2. Lo mismo vale para el bloque grande > 0.
- **En los 30 432 niveles con capa solo de ω impar, E ≤ 0.**

El motivo está en la escalera de ω (§3):
- La capa de un nivel vive casi entera en **un solo ω**, que sube a escalones con u: 1 → 2 → 3 → 4 → 5.
- Las piezas positivas aparecen **justo en los escalones pares**:
  - ω = 2 en u ≈ 2,25–3: bloque grande > 0;
  - ω = 4 en u ≈ 4–4,75: B_noU > 0.

El mecanismo de primer orden es [T]. Un elemento mínimo c de la capa aporta (1 + μ(c))·P(X = c) a K_big: **0 si ω(c) es impar y 2·P(X = c) si es par**.

**Dentro de ℒ_A (u ≤ 4), el único escalón par donde el bloque grande puede ser positivo es ω = 2: la familia 𝒢 = {q·p}.** Es la misma familia que carga el crecimiento de (EXT-NET) en mi informe `c7b5d70`.

**(IMPAR) [P]:** si la capa no tiene elementos de ω par, E_largo ≤ 0.
- Generaliza (T3), que es el caso de la capa prima.
- Evidencia: 30 432 de 30 432 niveles reales.
- Falla en 1 de 550 capas solo impares arbitrarias: C = {455, 595} en (41, 206 763), por debajo de la ventana real. También aquí hace falta la ventana.

---

## 1. La refutación de (NEG-noU)

### Los contraejemplos

Todos son exactos (`salida_e_largo2_noU_exacto.txt`). En los tres niveles:
- R2 = R3 en racionales.
- κ(b) > 0 con b ∈ U: **0** (Lema U [T]).

| Nivel | |C| | masa + de B_noU / Q_c | masa − de B_noU / Q_c | B_U / Q_c |
|---|---|---|---|---|
| (89, 62 742 241) | 1 076 | 4,371·10⁻⁴ | −3,360·10⁻⁴ | −1,683·10⁻³ |
| (97, 88 529 281) | 1 657 | 5,775·10⁻⁴ | −0,874·10⁻⁴ | −1,948·10⁻³ |
| (71, 214 122 630) | 894 | 0,509·10⁻⁴ | −0,301·10⁻⁴ | −5,377·10⁻⁴ |

**Forma de los κ(b) > 0.** En los tres niveles de la tabla los listé uno a uno (`salida_e_largo2_noU_exacto.txt`): 185, 275 y 26 casos. **Todos** son elementos de frontera con tres primos, b = x·y·p, fuera de U. En el resto difieren:

| Nivel | κ > 0 | con A⁺(b) = 0 | A⁻ / A^C |
|---|---|---|---|
| (71, ⌊71^4,5⌋) | 26 | 26 | entre 322 y 440 |
| (89, 89⁴) | 185 | 185 | hasta 63, con casos A⁻ ≤ 0 |
| (97, 97⁴) | 275 | 255 | hasta 65, con casos A⁻ < 0 |

Hay dos fuentes del signo +:
- **las compleciones inferiores A⁻(b) > 0:** con signo de Möbius, completan elementos de capa de ω par (residuos pares, §3);
- **el término de exclusión de la capa A^C(b),** cuando A⁻ ≤ 0 y A⁺ no basta para compensarlo.

### Dónde falla

| u | z = 73 | 79 | 83 | 89 | 97 | 101/103 |
|---|---|---|---|---|---|---|
| 4,00 | − | − | − | **+** | **+** | **+ / +** |
| 4,20 | − | **+** | **+** | **+** | **+** | |
| 4,35 | **+** | **+** | **+** | **+** | **+** | |
| 4,45 | **+** | **+** | **+** | **+** | **+** | |
| 4,50 | **+** | **+** | **+** | − | − | |
| 4,60 – 4,70 | − | − | − | − | − | |

(+ = B_noU > 0; flotante, `salida_e_largo2_flotante.txt`. Los niveles (89, 89⁴) y (97, 97⁴) están además confirmados en exacto.)

Es la banda u ≈ 4–4,5, la del escalón ω = 4 (§3), y se ensancha hacia u = 4 al crecer z.

**En ninguno de esos niveles E > 0.** Domina B_U ≤ 0, y (NEG-3) sobrevive: E < 0 en los 61 niveles flotantes y en los 205 exactos de u ∈ [4, 5].

---

## 2. La reducción de los primos grandes [T]

Sea d una fibra larga con todos sus primos en Pc. Su prefijo de Rosser es un elemento compuesto de la frontera del retículo, y la suma de estas fibras es E_ret. Con r′ = r′_s·r′_b (partes en Pc y en Big), r′d ∈ U depende solo de r′_s d, y la exclusión r′ ∉ C ∪ {1} solo toca a r′_b = 1. Por tanto

  F(d) = G_Big·H(d) − 1_U(d) − Σ_{c ∈ C, c ⊥ d} 1/φ(c),  H(d) = Σ_{r′ ⊆ Pc∖d, r′d ∈ U} 1/φ(r′).

Sumando con a(d) = μ(d)/φ(d) sobre las d ⊆ Pc fuera de S:

  E_ret = G_Big·X₁ − X₂,
  X₁ = Σ_{d ∉ S} μ(d)H(d)/φ(d) = Σ_{n ∈ U} (1/φ(n)) Σ_{d | n, d ∉ S} μ(d) = −Σ_{n ∈ U} N_∂(n)/φ(n).

El último paso usa la forma puntual de Rosser, Σ_{d|n, d∉S} μ(d) = −N_∂(n) para n > 1.

X₂ no depende de G_Big. Así que E_ret = E♭ + (G_Big − 1)X₁ con E♭ := X₁ − X₂, y X₁ ≤ 0. ∎

Sin primos grandes (L ≥ z³, G_Big = 1) se tiene E♭ = E_ret = E_largo.

**Lectura.** Los primos grandes no pueden empeorar el signo de la frontera del retículo, solo mejorarlo. Toda la dificultad está en un enunciado sobre el retículo finito de Pc: **(LOC♭) E♭ ≤ 0**.

---

## 3. La ley de paridad de la capa

### La escalera de ω

Sale de `salida_e_largo2_paridad.txt`, sección A, con z = 71 y L = ⌊71^u⌋. La paridad ρ se mide como Σ μ(c)h(c) / Σ h(c), con h(c) = ∏ 1/(p−2).

| u | ω de la capa (nº de elementos) | ρ | bloque grande / Q_c | masa + fuera de U / Q_c | E / Q_c |
|---|---|---|---|---|---|
| 2,000 | {1: 3} | −1,00 | −0,0085 | 0 | −0,036 |
| 2,375 | {2: 8} | +1,00 | **+0,0526** | 0 | **+0,009** |
| 2,500 | {2: 19} | +1,00 | **+0,0747** | 0 | **+0,028** |
| 2,875 | {2: 55, 3: 4} | +0,88 | +0,0061 | 0 | −0,051 |
| 3,250 | {2: 31, 3: 79} | −0,36 | 0 | 0 | −0,026 |
| 3,500 | {3: 195} | −1,00 | 0 | 7·10⁻⁶ | −0,011 |
| 3,875 | {3: 101, 4: 104} | −0,23 | 0 | 2·10⁻⁶ | −0,0026 |
| 4,125 | {3: 5, 4: 435} | +0,97 | 0 | **1,6·10⁻⁴** | −0,0009 |
| 4,500 | {4: 889, 5: 5} | +0,99 | 0 | **5,1·10⁻⁵** | −0,0005 |
| 5,000 | {4: 204, 5: 1191} | −0,70 | 0 | 0 | −0,0001 |

Por qué la capa se concentra en un solo ω (explicación heurística, no demostrada):
- su ventana de tamaño, L/z^{3/2} < r ≤ L/z, tiene media potencia de z de ancho;
- y λ(r) < L limita el tamaño de los primos de r.

Juntas dejan pasar casi solo un número de primos por nivel.

### El cruce sobre todos los niveles

Es la sección B, sobre 49 662 niveles distintos con capa.

| La capa tiene algún elemento de ω par | E > 0 | E ≤ 0 |
|---|---|---|
| no | **0** | 30 432 |
| sí | 5 117 | 14 113 |

Además:
- bloque grande > 0 sin ningún elemento par: **0** niveles;
- E > 0 sin ningún elemento de ω = 2 en la capa: **0** niveles;
- por ω dominante de la capa (por masa h), los niveles con E > 0 se reparten así: 75 con ω = 1 (capas mixtas, con primos más algún compuesto de ω = 2) y 5 042 con ω = 2. Ninguno con ω = 3 (694 niveles, todos E ≤ 0) ni con ω = 4 (19, todos E ≤ 0).

### El mecanismo de primer orden [T]

Recuerdo de la primera tanda que K_big = Σ_n P(X = n)·[1_C(n) + ν(n)], con ν(n) = Σ_{e|n, e∈U} μ(e).

Si c es un elemento mínimo de la capa, ν(c) = μ(c), porque el único divisor de c en U es c. Su término es (1 + μ(c))·P(X = c):
- **se anula para ω(c) impar**, primos incluidos (por eso la capa prima da K_big = −P(X ⊆ C, |X| ≥ 2) < 0);
- **vale 2·P(X = c) > 0 para ω(c) par.**

Los términos siguientes son de cubrimiento. Por ejemplo, dos elementos mínimos c₁, c₂ aportan −μ(c₁∪c₂)·P(X = c₁∪c₂), cuyo signo depende de la paridad de la unión.

En la frontera fuera de U pasa lo mismo, con los **residuos** c ∖ b de los elementos de capa que cortan a b. Un residuo de tamaño par empuja A⁻(b) hacia +. Es la fuente principal de los κ(b) > 0 de §1; la otra es el término A^C(b).

### Consecuencia para ℒ_A

Para u ≤ 4, los escalones son:
- **ω = 1 (u ≲ 2,2), capa prima:** E ≤ 0 [T].
- **ω = 2 (u ≈ 2,25–3), capa q·p:** bloque grande > 0 y signo de E indefinido. Todos los E > 0 medidos tienen elementos de ω = 2 en la capa.
- **ω = 3 (u ≈ 3,25–3,9):** E ≤ 0 en todo lo medido.
- **ω = 4 (u ≈ 4):** B_noU > 0 pero E < 0, porque no hay primos grandes.

Así que **E_largo solo puede contradecir (NEG-largo) en ℒ_A a través de la familia 𝒢 = {q·p}**. Es el mismo objeto que el frente (Q-MAIN)/(Q-CANCEL) de los docs 133–139 y que mi medición de (EXT-NET).

---

## 4. Estado de cada enunciado

| Enunciado | Estado |
|---|---|
| (T1)–(T5) de la primera tanda | **[T]**, sin cambios |
| Lema U: κ(b) ≤ 0 si b ∈ U | **[T]**; además 0 contraejemplos en todos los niveles de esta tanda |
| (NEG-noU) | **FALSA**, con contraejemplos exactos dentro de ℒ_A |
| Reducción E_ret = E♭ + (G_Big − 1)X₁, con X₁ ≤ 0 | **[T]** (§2) |
| (LOC♭) E♭ ≤ 0 | **[P]**: 19 660/19 660 exactos + 61 flotantes + 205 exactos con u ∈ [4,5]; [T] con capa prima; falsa para capas arbitrarias |
| (LOC) E ≤ (1 − Π_Big)·K_big | **[P]**, consecuencia de (LOC♭) |
| (NEG-3): sin primos grandes, E < 0 | **[P]**: además de los 1 128 anteriores, 205 exactos y 61 flotantes, 0 fallos |
| Ley de paridad: E > 0 ⟹ hay elemento de ω = 2 en la capa | **[M]**, 49 662 niveles, 0 excepciones |
| (IMPAR): capa sin elementos pares ⟹ E ≤ 0 | **[P]**: 30 432/30 432 reales; falsa para 1 de 550 capas impares arbitrarias |
| Primer orden de K_big: (1 + μ(c))·P(X = c) | **[T]** |

**El lema que falta ahora es (LOC♭).** Su enunciado exacto:

> Para todo nivel, la frontera del retículo de Pc, calculada con G_Big := 1, suma ≤ 0. Es decir:
>
>   Σ_{n ∈ U∖S, n ⊆ Pc} J(n)/φ(n) ≤ 0,  J(n) = Σ_{d | n, d ∉ S, n/d ∉ C∪{1}} μ(d).

**Por qué no sale con lo que hay:**
- No vale término a término ni para b fuera de U (§1), ni n a n, ni para capas arbitrarias. Lo de n a n: J(n) > 0 en 14 262 de los 119 956 n del retículo de (71, 25 411 681), donde E < 0 (`salida_e_largo2_jn.txt`).
- Tiene que usar la ventana del predicado, que hace que la capa sea «toda la franja» de un ω.
- La ruta natural sería un argumento de saturación: en una franja completa, cada κ(b) > 0 debería compensarse con los b′ de la misma franja. No lo he probado.

---

## 5. Cobertura y reproducción

Generados = chequeados en todo, y ningún submuestreo.
- **Las rejillas de u son mías y están declaradas:**
  - u ∈ [4, 5] con paso 0,025;
  - en el modo `flotante`, u ∈ {4,0; 4,2; 4,35; 4,45; 4,5; 4,6; 4,7} y {3,0; 3,2; 3,4; 3,6; 3,8; 3,9; 4,0};
  - en la escalera de paridad, paso 0,125.
- **El cruce de paridad** recorre todos los niveles con capa de los cuatro barridos de la primera tanda, sin repetir.
- **Para reproducir**, desde `numerico/`: `python e_largo_2_claude_code.py todo`. Los modos son `noU_exacto`, `mapa`, `flotante`, `loc`, `capas_arbitrarias`, `paridad` y `jn`.
- **Requisitos:** que `e_largo_claude_code.py` y las cuatro TSV de la primera tanda estén en `resultados/`.
- **Tiempos en esta PC:** `noU_exacto` ≈ 6 min (por la ruta directa en z = 71); el resto, entre 1 y 6 min.

*Goldbach fuerte sigue abierta. Esta tanda refuta el lema que la primera dejó abierto, lo sustituye por (LOC♭) con una reducción demostrada, y localiza el signo de E_largo en la paridad de la capa. No afirma nada sobre r(N).*
