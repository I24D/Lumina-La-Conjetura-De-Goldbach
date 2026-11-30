# Doc 128b — La zona (EREM-SIGN): la frontera real del signo de E_Rem es 27625, no 1331

**Errata integrada (doc 129, 2026-11-28): ver 129b_errata128.md.**

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), continuación del
doc 125b §1 (lema de paridad, Lema 4, residuo (EREM-SIGN)).
**Script:** `128b_erem_sign.py` (stdlib; importa la maquinaria
de los docs 109/120a sin tocarla). **Salida:**
`salida_doc128b_local.txt` — chequeos KA–KC.
**Etiquetas:** [T] = teorema, [M] = medición/verificación,
[P] = pendiente.

---

## 0. Veredicto en breve

1. **La frontera 1331 del Lema 4 no era la frontera real.**
   Era solo lo que alcanza la condición de Nathanson en la
   posición 1 (q₁³). La condición en la posición 3 — que todo
   d′ ∈ V̂⁽ʳ⁾ con ω(d′) = 3 también debe cumplir — da por sí
   sola L/r > 9625, y compararla con la desigualdad del fallo
   da una condición nueva y más fina: **q₂ > q₃^{3/2}**
   (Lema 5). Con ella, un elemento de Rem con ω(d′) = 3
   fuerza **L/r > 27625** (mínimo en (q₁, q₂, q₃) =
   (17, 13, 5)). En particular la amenaza mínima nombrada
   en el doc 125b, d′ = 385 = 5·7·11, **no puede estar en
   Rem(r) para ningún r** [T]: su q₂ = 7 < 5^{3/2}.
2. **Teorema (signo extendido) [T]: E_Rem(r) ≤ 0 para todo
   conductor de capa con L/r ≤ 27625** — el Lema 4 extendido
   por un factor ≈ 20,7. La zona residual de (EREM-SIGN) se
   reduce a L/r > 27625, alcanzable en la capa solo si
   z^{3/2} > 27625, i.e. z ≥ 919. La nueva amenaza mínima es
   d′ = 1105 = 5·13·17 (solo daría E_Rem = +1/768).
3. **La frontera 27625 es exacta para el método de
   desigualdades** [T, §2]: el sistema {condiciones de V̂ +
   fallo + paridad del Lema 2} admite una instancia abstracta
   con ω(d′) = 3 en Rem a L/r = 27625 + 1/19. Cerrar
   (EREM-SIGN) más allá exige usar la estructura real de los
   marcos ℒ_A, no solo las desigualdades de Nathanson.
   (EREM-SIGN) **no** queda refutado: ninguna instancia de
   marco lo viola.
4. **Caza dirigida [M, §3]:** en los marcos A con
   z ∈ {127, 131, 137, 139, 149, 151} (60 niveles de la
   serie por z), la rebanada L/r > 1331 — que el Lema 4
   no cubría y que solo existe para z > 121 — contiene
   3210 instancias no degeneradas (887 con Rem ≠ ∅). En
   el experimento original, la región de control solo fue
   chequeada en 2242 de 26995 instancias (8,3%; 660 con
   Rem entre las chequeadas). La re-ejecución completa
   del doc 129b cubre las 30205 instancias (3210 objetivo
   y 26995 de control), **sin ningún E_Rem > 0 y sin
   ningún ω = 3 en fibra alguna**; esa es la versión
   válida. Los únicos elementos de Rem realizados son
   35, 55 y 77 (ω = 2).

Goldbach permanece abierto.

---

## 1. Condición exacta para un ω(d′) = 3 en Rem(r)

Notación y hechos del doc 125b §1, que se usan sin cambio:
r conductor de capa visible no degenerado; d′ ∈ Rem(r) con
primos q₁ > q₂ > … (todos ≥ 5, pues los marcos tienen
A = 3), Q_i = q₁···q_i, a(d′) = μ(d′)/φ(d′),
E_Rem(r) = −Σ_{d′∈Rem(r)} a(d′). Membresía en la fibra
modelo, en forma entera: d′ ∈ V̂⁽ʳ⁾ ⟺ (d′, r) = 1,
r·d′ < L y **r·q_i²·Q_i < L para todo i impar ≤ ω(d′)**.
Fallo: alguna posición impar m de la lista fusionada de
r·d′ cumple p_m²·P_m ≥ L (P_m = producto de los m mayores
primos de r·d′); el Lema 2 (paridad) dice que j, el número
de primos de d′ entre esos m mayores, es par, y j ≠ 0 por
el Lema 1.

**Paso 1: j = 2 forzado [T].** Si ω(d′) = 3, toda posición
que falla tiene j par (Lema 2), j ≠ 0 (Lema 1) y j ≤ 3;
luego j = 2. Como el prefijo son los m mayores primos de
r·d′ y la membresía al prefijo es monótona en tamaño, los
primos de d′ en el prefijo son exactamente q₁, q₂. Así
P_m = q₁·q₂·R*, con R* el producto de los m − 2 primos
de r del prefijo (R* | r, pues r es libre de cuadrados),
m ≥ 3 impar, y p_m = mín(prefijo) ≤ q₂.

**Paso 2: la condición de la posición 3 da L/r > 9625
[T].** Si ω(d′) = 3, la membresía d′ ∈ V̂⁽ʳ⁾ exige la
condición de Nathanson en la posición impar i = 3:
r·q₃²·Q₃ < L, es decir
  L/r > q₃²·d′ = q₁·q₂·q₃³ ≥ 11·7·5³ = **9625**,
con igualdad de la cota en (q₁, q₂, q₃) = (11, 7, 5). El
Lema 4 del doc 125b usó solo la posición i = 1
(L/r > q₁³ ≥ 1331); la posición 3 es estrictamente más
fuerte para ω = 3. Ya aquí, 1331 no era la frontera real
ni siquiera para la membresía en la fibra modelo.

**Lema 5 (comparación fallo ↔ posición 3) [T].** Si
d′ ∈ Rem(r) con ω(d′) = 3, entonces **q₂ > q₃^{3/2}**.
*Prueba.* Por el Paso 1, el fallo en m da
p_m²·q₁·q₂·R* ≥ L, y la condición (V3) da
L > r·q₁·q₂·q₃³. Luego p_m²·R* > r·q₃³. Como R* | r con
ambos libres de cuadrados, r = R*·r′ con r′ ≥ 1 entero, y
cancelando R*: p_m² > r′·q₃³ ≥ q₃³. Pero p_m ≤ q₂ (q₂
está en el prefijo y p_m es su mínimo). Por tanto
q₂² > q₃³. ∎

**Paso 3: la frontera real del método, 27625 [T].** Un
d′ ∈ Rem(r) con ω(d′) = 3 cumple L/r > q₁q₂q₃³ (Paso 2)
con q₁ > q₂ > q₃ ≥ 5 primos distintos y q₂ > q₃^{3/2}
(Lema 5). Minimizando: q₃ = 5 fuerza q₂ ≥ 13
(5^{3/2} ≈ 11,18) y q₁ ≥ 17, cota 17·13·5³ = **27625**;
q₃ = 7 fuerza q₂ ≥ 19, q₁ ≥ 23, cota 149891; q₃ ≥ 11 es
peor. Luego **todo elemento de Rem con ω(d′) = 3 exige
L/r > 27625**. Corolario inmediato: **385 = 5·7·11 ∉
Rem(r) para ningún r ni ningún L** [T] — su terna
(11, 7, 5) viola el Lema 5 (7 < 5^{3/2} ≈ 11,18), aunque
sí puede pertenecer a V̂⁽ʳ⁾ si L/r > 9625: membresía no
es Rem. La amenaza mínima viva pasa a ser
d′ = 1105 = 5·13·17, que en solitario daría
E_Rem = +1/φ(1105) = +1/768.

**Paso 4: ω impar ≥ 5 muere mucho antes [T].** Todo
d′ ∈ V̂⁽ʳ⁾ con ω(d′) ≥ 5 cumple la condición en i = 5:
L/r > q₅²·Q₅ ≥ 5²·(5·7·11·13·17) = **2127125** (Q₅ es el
producto de los cinco mayores primos de d′, cada uno ≥
el correspondiente de la terna mínima, y q₅ ≥ 5). Luego
ningún ω impar ≥ 5 aparece en Rem si L/r ≤ 2127125.

**Teorema (el signo de E_Rem, extendido) [T].** Para todo
conductor de capa r con **L/r ≤ 27625**, E_Rem(r) ≤ 0.
*Prueba.* Sea d′ ∈ Rem(r). ω(d′) ≠ 1 (corolario del
Lema 2 del doc 125b); ω(d′) ≠ 3 si L/r ≤ 27625 (Paso 3);
ω(d′) impar ≥ 5 es imposible si L/r ≤ 2127125 (Paso 4).
Todo d′ restante tiene ω(d′) par, luego μ(d′) = +1 y
a(d′) = 1/φ(d′) > 0. Por tanto
E_Rem(r) = −Σ_{d′∈Rem(r)} a(d′) ≤ 0. ∎

Esto extiende el Lema 4 del doc 125b (1331 → 27625,
factor 20,75) sin hipótesis nuevas: solo se añadió la
condición de Nathanson en la posición 3, que ya era parte
de la definición de la fibra modelo. **La zona residual
de (EREM-SIGN) es exactamente L/r > 27625.** Como la capa
cumple L/r < z^{3/2}, la zona solo es alcanzable si
z^{3/2} > 27625, i.e. z > 27625^{2/3} ≈ 913,83585 — el primer
primo posible es z = 919. En la ventana computable actual
(z ≤ 151, L/r < 1856) el signo es [T] con margen enorme.

**Enunciado residual mínimo (EREM-SIGN′) [P].** Para todo
L ∈ ℒ_A con z ≥ 919 y todo r no degenerado de la capa con
L/r > 27625: E_Rem(r) ≤ 0. Un contraejemplo exige un
elemento de Rem con masa negativa neta; el candidato
mínimo es d′ = 1105 con (m, j) = (3, 2) y r′ = 1 en la
notación del Lema 5.

## 2. Nitidez: 27625 es la frontera exacta del método [T]

Las desigualdades usadas — membresía en V̂ (posiciones
impares), fallo en una posición impar, paridad del
Lema 2, (d′, r) = 1, r ∈ V⁺(L) — **no pueden** empujar la
frontera más allá de 27625: el sistema admite la
instancia abstracta
  r = 19,  d′ = 1105 = 5·13·17,  L = 524876,
con L/r = 27625 + 1/19, verificada con aritmética entera
exacta (script KB): (d′, r) = 1; r·d′ = 20995 < L;
r·q₁³ = 19·4913 = 93347 < L; la condición (V3) es la
apretada: r·q₃²·Q₃ = 19·25·1105 = 524875 < L por margen
exactamente 1; la lista fusionada de r·d′ = (19, 17, 13,
5) no falla en m = 1 (19³ = 6859 < L) y **falla en
m = 3**: 13²·(19·17·13) = 709631 ≥ L, con j = 2 — par,
como el Lema 2 exige — y p₃ = 13 = q₂; r = 19 ∈ V⁺(L).
Es decir, d′ ∈ Rem(r) dentro del sistema abstracto, con
contribución +1/768 a E_Rem.

**Alcance exacto de esta nitidez.** La instancia es
abstracta: no se afirma que L = 524876 ∈ ℒ_A en algún
marco, ni que r = 19 sea conductor de capa de un marco
real (la capa exigiría además u_r ∈ [1, 3/2), i.e.
z ≤ L/r < z^{3/2} con z ≥ 919). Lo que demuestra es que
**ninguna demostración de (EREM-SIGN) puede basarse solo
en las desigualdades de Nathanson y la paridad**: cerrar
la zona L/r > 27625 requiere explotar la estructura
concreta de ℒ_A y de la capa a z ≥ 919, territorio fuera
de la ventana computable. (EREM-SIGN) queda así abierto
pero con su zona delimitada al dígito: no es refutado
por esta instancia, y su frontera de método es exacta.

## 3. Caza dirigida en la primera ventana abierta [M]

Script KC. Marcos A, z ∈ {127, 131, 137, 139, 149, 151},
con los 60 niveles por z que da `frame_levels` de la
serie. Como la maquinaria de niveles del doc 120a no es
viable a estos z (la enumeración completa de V⁺(L) crece
como 2^{#primos permitidos}), los conductores se
caracterizan por el Lema 1 del doc 125b: todo conductor
de capa es visible, luego está en V⁺(L); se enumeran los
libres de cuadrados sobre los primos permitidos con
r ∈ V⁺(L) (vía `in_Vplus` de la serie) y L/r en la
rebanada, y Rem(r) se calcula exacto por DFS sobre la
fibra modelo con la forma entera del doc 125b §1. Es un
**superconjunto** de la rebanada de capa de
`band_instances` (omite solo el filtro Π(r) < 0,5):
válido como caza de falsación — un contraejemplo en la
capa aparecería en el superconjunto. Se exige no
degeneración (|V̂⁽ʳ⁾| ≥ 2).

**Rebanada objetivo, L/r ∈ (1331, z^{3/2})** — territorio
que el Lema 4 dejaba abierto y que nace en z = 127:
3210 instancias no degeneradas, 887 con Rem ≠ ∅.
**Control, L/r ∈ (343, 1331]:** en el experimento
original solo se chequearon 2242 de 26995 instancias no
degeneradas (8,3%), con 660 con Rem ≠ ∅ entre las
chequeadas. La re-ejecución completa del doc 129b
chequeó las 26995 (678 con Rem ≠ ∅) y, junto con las
3210 objetivo, suma 30205 instancias sin hallazgos;
esa es la versión válida. Resultados, uniformes en los
seis z:

- **E_Rem(r) > 0: ninguna, en las 30205 instancias.**
  Todo E_Rem realizado es ≤ 0, como el Teorema de la §1
  manda (la caza vive en L/r < 1856 ≪ 27625).
- **Ningún d′ con ω(d′) = 3 aparece en ninguna fibra
  V̂⁽ʳ⁾ de ninguna de las dos rebanadas** — confirmación empírica
  del Paso 2 (la membresía ω = 3 exige L/r > 9625, y la
  caza llega a L/r < 151^{3/2} ≈ 1856). Máximo ω en Rem:
  2 en todos los z.
- Los únicos elementos de Rem realizados son
  **35 = 5·7, 55 = 5·11 y 77 = 7·11** (ω = 2, contribución
  −1/φ(d′) < 0 cada uno). A los L/r de esta ventana ya no
  solo vive la configuración mínima 35 del doc 125b:
  aparecen también 55 y 77, siempre con el signo correcto.

La caza no prueba nada más allá de su ventana — no hace
falta: su papel era buscar el contraejemplo donde el
Lema 4 ya no protegía, y la ventana z ≤ 151 es hoy
territorio [T] por el Teorema extendido. La zona
genuinamente abierta (EREM-SIGN′) empieza en z ≥ 919,
fuera del alcance de cualquier enumeración actual.

## 4. Veredicto

- **(EREM-SIGN): NO cerrado en general, NO falso; su
  zona queda reducida y delimitada con exactitud.** El
  signo E_Rem ≤ 0 es ahora [T] para L/r ≤ 27625 (antes
  1331): el residuo (EREM-SIGN′) vive solo en
  L/r > 27625, alcanzable únicamente con z ≥ 919.
- La amenaza nombrada en el doc 125b (d′ = 385) está
  **muerta como elemento de Rem** [T, Lema 5]; la nueva
  amenaza mínima es d′ = 1105, y exige además la
  configuración (m, j) = (3, 2) con r′ = 1 y L/r ↓ 27625.
- La frontera 27625 es la frontera exacta del método de
  desigualdades (§2): todo cierre ulterior de
  (EREM-SIGN′) es un problema sobre la estructura de los
  marcos ℒ_A a z ≥ 919, no sobre Nathanson/paridad.
- La caza de la §3 confirma el panorama en la primera
  ventana que el Lema 4 dejaba abierta (z = 127…151,
  30205 instancias en la re-ejecución completa, 1565
  con Rem ≠ ∅): E_Rem > 0 en
  ninguna, ω máximo en Rem = 2, y los únicos elementos
  realizados son 35, 55, 77.

Inventario de (H2) tras esta sección: sin cambios salvo
(EREM-SIGN) → (EREM-SIGN′): signo de E_Rem para
L/r > 27625 (z ≥ 919), con la provisión (i′) de la
cadena ahora [T] hasta 27625.
**Goldbach permanece abierto.**

## 5. Reproducibilidad

`python3 128b_erem_sign.py | tee salida_doc128b_local.txt`
— solo stdlib; importa `120a_banda_delta_hi.py`
(maquinaria de los docs 110/114/117b) y
`109_ataque_h2_gram.py` (`in_Vplus`, `allowed_primes`)
sin tocarlos. KA: aritmética de las fronteras (1331,
9625, 27625, 2127125) y umbrales de z. KB: la instancia
abstracta de nitidez con aritmética entera exacta y
contraste contra `in_Vplus` de la serie. KC: caza
dirigida en z ∈ {127, …, 151} sobre la rebanada
L/r > 1331.
