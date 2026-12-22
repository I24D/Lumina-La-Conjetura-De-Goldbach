# Doc 230 — La Bombe que sueña contramundos (etapa 1)

**Pregunta del experimento.** El doc 212 halló contramodelos del sistema T1′
relajado (J factorizado, 74 desigualdades de momentos por lado, cancelación
exacta de Liouville, masa primo–primo cero, marginal de primos 20.037%).
¿Sigue existiendo un contramodelo cuando se añaden las restricciones nuevas
de los docs 228–229 (fórmula exacta y escala de la celda (b)), del doc 205
(soporte efectivo ⌊42s⌋) y de los docs 199–200/218 (clasificaciones exactas
de signo para Ω ≤ 4 y la rigidez de S₀)? ¿Cierra el espacio de contramundos,
se estrecha, o sobrevive intacto?

**Veredicto (adelanto).** Sobrevive. Ninguna de las capas nuevas toca los
canales que el LP realmente usa: la celda (b) tiene masa **cero** en todos
los puntos extremos hallados (incluido el certificado reforzado del propio
doc 212); el soporte ⌊42s⌋ es vacuo a esta resolución; la positividad de S₀
es automática en forma factorizada; y el producto τ del par puede hacerse
negativo (−0.074 alcanzado; corchete riguroso [−0.126, −0.074]) a través de
pares mixtos — exactamente donde el doc 218 localizó el déficit. El
estrechamiento medido es nulo en el eje h·x y del 0.6% relativo en la masa
marginal máxima de primos. La conclusión operativa: **ningún sistema
suficiente basado solo en datos de signo por tipo + momentos unilaterales
compartidos puede cerrar el espacio de contramundos; hace falta al menos un
input genuinamente bilineal (ley conjunta de los dos lados).**

Etiquetas: [T] teorema/verificación exacta · [T-cond] exacto condicionado
al modelo declarado · [E] evidencia numérica · [P] traducción plausible
declarada · [H] hipótesis · [R] refutado · [N] chequeo numérico.

---

## 1. Reproducción del doc 212 [T]

Se corrió el verificador del autor (`212_recepcion/certificados/verificar.py`)
en sus dos modos, sin modificarlo:

| modo | rc | soporte (unión) | filas | margen mín. | momentos compartidos | h·x | h·y | hᵀJh | masa PP |
|---|---|---|---|---|---|---|---|---|---|
| testigo | 0 | 1587 | 74 | ≈ 0.0011851007277191249 | 16 (hi ≤ 67/200) | 0.3413298759341546 | −0.3440624442139356 | −0.11743879139714462 | 0 |
| reforzado | 0 | 84 | 74 | ≈ 9.999997386810651e-05 | 64 (hi ≤ 1/2) | 0.24841917816007042 | 0 | 0 | 0 |

Todos los valores coinciden dígito a dígito con el doc 212 y con
`212_recepcion/informe_puente3.md`. Registros: `g230/repro212_testigo.log`,
`g230/repro212_reforzado.log`. **El LP del doc 212 reproduce exactamente.**

## 2. Reconstrucción del sistema (declarada)

El verificador de 212 certifica puntos pero no reconstruye el LP; el sistema
se reconstruyó desde cero (`g230/build_system.py`) reutilizando las funciones
de criba del propio verificador (cotas idénticas dígito a dígito):

- **Enumeración de tipos: 1759** [T]. Las condiciones exactas son las del
  enumerador del proyecto (`d1_blanco_paridad_minimo_claude_code.py`,
  rama `claude-code/investigacion-2026-12-12-20`): suma de bordes inferiores
  ≤ 1 **y** suma de bordes superiores ≥ 1, en racionales exactos. Una
  primera transcripción con desigualdades estrictas (los *asserts* del
  verificador, que solo restringen certificados) dio 1647; la discrepancia
  se localizó y se resolvió con el conteo exacto: **1759**, con el tipo
  primo único (0,…,0,1) emergiendo sin imponerlo.
- 134 tests monomiales; 73 filas de momentos + Chen (m₀ = 0.0026817) = **74
  filas**; cotas al estándar del verificador (holgura 1e-6 interior);
  Ψ con 125 coeficientes (la clave constante es `'1'`); compartidos:
  **64** (hi ≤ 1/2) y **16** (hi ≤ 67/200). Todo coincide con el doc 212.
- Validación cruzada: ambos certificados de 212, evaluados en mi sistema,
  reproducen sus diagnósticos (masas, L· = 0, h·y, márgenes menos la holgura
  1e-6 de diseño, desviación de momentos compartidos ≤ 4.5e-16)
  (`g230/validacion.json`).

**Sistema 𝒞** (el contramodelo «reforzado» como punto de partida): x, y ≥ 0
sobre los 1759 tipos, masas 1, las 74 filas por vector, L·x = L·y = 0,
x_primo = 0, y_primo = 0.400741338842 (= 2 × 0.200370669421; libre solo en el
LP de marginal máxima), 64 momentos compartidos, h·y = 0, y la condición de
contramodelo **h·x ≥ 0.021153289** (umbral de T1′).

**Funcionales τ (traducción [P] de los docs 199/200/218/228).** Para cada
tipo v, τ̂(v) = T(v)/L calculado por suma de divisores sobre sub-multiconjuntos
con exponentes de banda: τ̂(v) = Σ_{S : Σ_S e > γ} (−1)^|S| (E_tot − Σ_S e),
γ = 0.5 (primario; 0.4 en sensibilidad), exponentes = puntos medios de banda
(primario), con variantes lo/hi y una variante con corrección de ventana
`tau_wc` (en tipos (3c) el factor S se evalúa en el exponente verdadero
≈ 1/2, no en el punto medio 0.7 de su banda). τ_C = τ̂ restringido a Ω ≤ 4;
τ_U = τ̂ restringido a Ω ≥ 5; τ₀ = la forma cerrada del doc 199.
- Chequeo [N]: la forma cerrada de τ (tablas de los docs 199/200/228,
  implementada independientemente) contra la suma de divisores, con
  asignaciones de exponentes aleatorias dentro de banda, γ ∈ {0.4, 0.5}:
  **24 312 generados = 24 312 chequeados, 0 fallos**.
- Clases de celda (puntos medios) [P]: A = {Ω = 2, v_S = 1} (13 tipos; la
  clase del factor −log r de la celda (b)); B = {Ω = 3, v_S = 1, suma de los
  otros dos exponentes > γ} (31 tipos con γ = 0.5; 51 con γ = 0.4; la clase
  (3c), T = +log p₃). Masa de celda (b) del par factorizado:
  **M_b = (x_A·y_B + x_B·y_A)/2**.

## 3. Capa (b) del doc 205 — soporte ⌊42s⌋: VACUA [T]

La enumeración tiene Ω(v) ≤ 8 por lado y Ω(v) + Ω(w) ≤ 16 por par.
⌊42s⌋ ≥ 16 ⟺ s ≥ 8/21 ⟺ N ≥ 76 (a N = 76, 42s = 16.059; a N = 10⁶,
42s = 40.5). Para todo N ≥ 76 la restricción de soporte del doc 205 no
elimina **ningún** par del modelo: la capa es vacua a esta resolución y no
cambia el LP. (El contenido real del doc 205 — cola decaída de los perfiles
con muchos primos pequeños — no es expresable con 14 bandas y Ω ≤ 8.)

## 4. Capa (c-i) — rigidez de S₀: AUTOMÁTICA en forma factorizada [T]

τ₀ ≤ 0 punto a punto sobre los 1759 tipos (máximo = 0, calculado
exactamente; y τ₀ coincide con la suma de divisores en todo el régimen
m ≤ D: 0 discrepancias). Por tanto, para **todo** x, y ≥ 0 se tiene
(τ₀·x)(τ₀·y) ≥ 0 automáticamente: la desigualdad S₀ ≥ 0 del doc 218 no
impone nada al LP factorizado. Su contenido verdadero es la ley conjunta
(un mismo n determina ambos lados), que la factorización J = (xyᵀ + yxᵀ)/2
destruye por construcción. Ambos certificados de 212 lo confirman:
τ₀·x, τ₀·y < 0 en los dos, producto > 0.

## 5. Capa (a) — la celda (b) del doc 228 no cuesta nada [E sobre 𝒞]

Escala que motivaría la cota [P]: por el doc 229, |S_(b)| ≍ c·N(log ℓ)²/ℓ
con c = O(1) no fijada; con los extremos del doc 228
(|T(n)T(q)| > L²/(2ℓ²)) la fracción de pares de la celda está acotada por
≈ 6c·ℓ(log ℓ)²/L²: 1.77e-3·c a N = 10¹⁰⁰, 3.67e-5·c a N = 10¹⁰⁰⁰. Se probó
la rejilla β ∈ {1e-2, 1e-3, 1e-4, 0}, muy por encima de esa escala, mediante
las cuatro ramas suficientes (dos masas de clase ≤ β implican M_b ≤ β):

| restricción | ¿𝒞 viable? | máx h·x | máx marginal de primos |
|---|---|---|---|
| base 𝒞 | sí | 0.83770913 | 0.21753520 |
| + M_b ≤ 1e-2 | sí | 0.83770913 | 0.21628301 |
| + M_b ≤ 1e-3 | sí | 0.83770913 | 0.21618266 |
| + M_b ≤ 1e-4 | sí | 0.83770913 | 0.21617262 |
| + M_b = 0 | sí | 0.83770913 | 0.21617150 |

- **min M_b sobre 𝒞 = 0 exacto**: lo alcanzan el certificado reforzado de
  212, el punto de máx h·x, el de máx marginal y los puntos de producto τ
  mínimo — con las clases a γ = 0.5 **y** a γ = 0.4 (verificado en los 10
  puntos guardados; la rama β = 0 con clases γ = 0.4 también da
  máx h·x = 0.83770913).
- Por qué: en todos los extremos, **x no pone masa en A ∪ B**. La masa
  negativa de τ la carga x en la celda semiprima v_S = 2 (ambos factores
  > D; el tipo T = −log n de las celdas (c)/(d) del doc 228) y en las
  celdas (3d)/(4b−); la positiva de y vive en (3a)/(4a)/(4b+). La celda (b)
  — un factor ≤ D — sencillamente no es el canal del contramodelo.
- Estrechamiento total de la capa (a): **0** en h·x; **−0.00136 absoluto
  (−0.63% relativo)** en la marginal máxima de primos.

## 6. Capa (c-ii) — el producto τ del par SÍ puede ser negativo [E sobre 𝒞]

Sin reserva τ fijada por el modelo finito (declarado en §8), la pregunta
medible es el mínimo alcanzable de (τ̂·x)(τ̂·y) sobre 𝒞. Corchetes
[cota inferior rigurosa por envolventes de McCormick, valor alcanzado por
barrido paramétrico sobre w = τ̂·y con LP exacto en cada t]:

| funcional τ̂ | rango de τ̂·x | rango de τ̂·y | mín producto ∈ |
|---|---|---|---|
| mid, γ = 0.5 (primario) | [−1.10791, 0.14556] | [−0.81557, 0.11495] | **[−0.12595, −0.07416]** |
| ventana corregida (wc) | [−1.08698, 0.33529] | [−0.81557, 0.11495] | [−0.22684, −0.07090] |
| solo clasificado τ_C | [−0.73775, 0.23299] | [−0.59797, 0.13329] | [−0.12808, −0.06543] |
| exp. inferiores (lo) | [−0.28460, 0.65739] | [−0.36949, 0.24680] | [−0.21864, −0.14854] |
| exp. superiores (hi) | [−1.34834, 0.19135] | [−0.81153, 0.21583] | [−0.25600, −0.11091] |
| mid, γ = 0.4 | [−0.89455, 0.17250] | [−0.49328, 0.35678] | [−0.24422, −0.09222] |

El signo es robusto a todas las convenciones: **las clasificaciones de
signo por tipo no fuerzan (τ·x)(τ·y) ≥ 0 en la relajación factorizada**.

Punto exhibido (τ̂ mid, barrido fino de 81 puntos): h·x = 0.54938
(26.0× el umbral de T1′), M_b = 0, producto = −0.07416, con descomposición
por bloques CC = −0.05455, CU = +0.00158, UC = −0.02183, UU = +0.00063.
La negatividad la cargan el bloque clasificado×clasificado y el cruzado
U×C: τ_C·y = +0.10640 > 0 (perfiles positivos con m > D: (3a)/(4a)/(4b+))
contra τ_C·x = −0.51270. Es decir, **pares mixtos**, en total acuerdo con
la anatomía del doc 218 (S₀ ≥ 0 intacto en el mismo punto:
(τ₀·x)(τ₀·y) > 0). Archivo: `g230/contraejemplo_230_tau.csv`.

## 7. El contramodelo ampliado exhibido

`g230/contraejemplo_230.csv` (formato del doc 212, releído y reverificado
desde disco): punto de 𝒞 con **M_b = 0** y **h·x = 0.83770913 = 39.6× el
umbral 0.021153289 de T1′**, y_primo = 0.40074134, soporte 89 tipos,
residuos de igualdades 0 a 8 decimales. Los óptimos LP saturan filas
(margen mínimo ≈ 0, vértices); el margen positivo lo aportan los
certificados de 212 (reforzado ≈ 1e-4), que ya satisfacen todas las capas
nuevas. En resumen, el espacio ampliado contiene puntos con:

- h·x hasta 0.83771 (base: 0.83771 — sin estrechamiento);
- marginal de primos hasta 0.21617 con M_b = 0 (base: 0.21754);
- producto τ̂ hasta −0.07416 con h·x = 0.54938 y M_b = 0 simultáneos.

**El espacio de contramundos no cierra ni se estrecha de forma material
con las restricciones de los docs 228–229/199–205 traducidas al modelo.**
[T-cond: exacto dentro del modelo del doc 212 + las traducciones [P]
declaradas en §2.]

## 8. Caveats honestos y siguiente término sin controlar

1. **El modelo es una relajación.** Que el contramundo sobreviva dentro de
   él no produce ningún contramodelo aritmético de Goldbach: mapea dónde
   NO puede apoyarse un sistema suficiente. Nada aquí toca la conjetura.
2. **No hay reserva τ en el modelo finito** [laguna declarada]: el análogo
   de N𝔖(N)/6 para el funcional τ̂ a bandas fijas no está fijado por
   ningún doc; por eso el §6 reporta el mínimo alcanzable como número, sin
   declarar «objetivo derrotado». Lo que sí queda establecido: ninguna
   combinación de signos por tipo fuerza el producto ≥ 0.
3. **Resolución de bandas** [P]: la ventana (3c) del doc 228 (exponentes a
   distancia ε de 1/2) no la resuelven 14 bandas; B es un proxy. La
   variante `tau_wc`, γ = 0.4 y los barridos lo/hi confirman el signo de
   todas las conclusiones.
4. **τ̂ por puntos medios**: dentro de una banda el T verdadero varía; las
   variantes lo/hi acotan esa dependencia y el producto mínimo permanece
   ≤ −0.092 en todas.
5. **La factorización es la limitación estructural**: J factorizado +
   momentos unilaterales compartidos no ven correlaciones entre los dos
   lados (p. ej., p | n y p | N−n a la vez solo si p | N).

**Siguiente término sin controlar (el que sobrevive a la etapa 1):** la ley
conjunta de (n, N−n). Toda restricción que la Bombe actual puede expresar
— signo por tipo, soporte, masas por celda, 64 momentos unilaterales
compartidos — deja vivo el contramundo. La etapa 2 natural: añadir momentos
**bilineales** (productos de tests sobre ambos lados a la vez, o
congruencias conjuntas mod q), que es la primera clase de input que el
modelo actual estructuralmente no puede falsear; en el lenguaje del
doc 229, es el mismo muro (I229) — un ahorro con signo sobre una forma
bilineal pesada — ahora certificado también desde el lado del
contramodelo.

## 9. Cobertura declarada (generados vs chequeados, sin submuestreo)

| chequeo | generados | chequeados | fallos |
|---|---|---|---|
| verificar.py del doc 212 (2 modos) | 2 corridas | 2 (rc = 0) | 0 |
| enumeración de tipos (racionales exactos) | 1759 | 1759 | 0 (coincide con el proyecto) |
| τ forma cerrada vs suma de divisores [N] | 24 312 | 24 312 | 0 |
| τ₀ ≤ 0 punto a punto | 1759 tipos | 1759 | 0 (máx = 0) |
| τ₀ vs τ̂ en régimen m ≤ D | todos los tipos | todos | 0 discrepancias |
| validación de certificados 212 en mi sistema | 2 | 2 | 0 |
| resoluciones LP (HiGHS) | ≈ 800 (rejillas de barrido 21/41/81 × 2 signos declaradas) | cada óptimo es un vértice devuelto; cada viabilidad, un punto devuelto | — |

## 10. Archivos (todo local, `~/workspace/goldbach/g230/`)

`build_system.py` (reconstrucción + validación), `solve_lp.py` (base,
capa (a), τ), `solve_lp2.py` (McCormick corregido, sensibilidades, γ = 0.4,
exportación), `system.npz`, `system_meta.json`, `validacion.json`,
`resultados.json`, `resultados2.json`, `contraejemplo_230.csv`,
`contraejemplo_230_tau.csv`, `punto_*.npy`, y los registros
`repro212_*.log`, `build_system.log`, `solve_lp*.log`.

*Documento local. No publicado, no subido, no enviado a ningún chat
(prohibición de Dal, 2026-12-21: ningún documento privado nuevo se publica
sin su permiso expreso).*
