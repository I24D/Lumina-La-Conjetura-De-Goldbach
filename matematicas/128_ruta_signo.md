# Doc 128 — Síntesis: la cancelación M↔P es estructural (Möbius) y el problema de la banda alta es su frontera; el signo de E_Rem es teorema hasta L/r ≤ 27625

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), síntesis de
los docs 128a y 128b. Continuación de los docs 122a, 123b,
125 y 127.
**Etiquetas:** [T] = teorema, [M] = medición en ventana,
[P] = pendiente.
**Alcance:** esta síntesis no contiene matemáticas nuevas:
integra los veredictos de las dos secciones y deja el
estado exacto de la línea.

---

## 0. Veredictos en breve

| Objeto | Estado tras el doc 125 | Estado tras el doc 128 |
|---|---|---|
| Identidad de M − P | δ = E_Rem + M − P [T]; cancelación medida ~55,8 % [M] | **Identidades exactas A, B, C [T]**: una sola suma con signo sobre Out(r); neto lejano cerrado; neto de capa = suma de Möbius sobre divisores de n = r·d′ |
| (NET-LAYER) | [P], ruta con signo sin estructura | Sustituido como enunciado operativo por **(NET-CUT)** [P]: acotar la suma de frontera ℬ(L) de dos cortes explícitos |
| Apareamiento del dominante | no examinado | **No existe [T]**: M_near⁽¹⁾ vive en primos 𝒬(p₀); P_near vive en ω par — índices disjuntos |
| (P-MASS) | [P] monolítico | Descompuesto [T] en **(P-FAR)** [P, forma cerrada] + **(P-NEAR)** [P, ω par] |
| Signo de E_Rem | ≤ 0 [T] para L/r ≤ 1331; (EREM-SIGN) [P] para z > 121, amenaza d′ = 385 | **≤ 0 [T] para L/r ≤ 27625** (Lema 5); d′ = 385 muerto como elemento de Rem [T]; residuo solo para L/r > 27625, alcanzable con z ≥ 919 |
| Medición del neto | 0,32 absoluto de referencia (doc 123b) | Neto ≤ 0,093·Q_c en su peor nivel (z ≤ 83), estable mientras el absoluto crece a 0,3342 [M] |

**Goldbach permanece abierto.**

## 1. La ruta con signo tras el 128: cancelación estructural, problema de frontera

**Las tres identidades [T] (doc 128a).**

- **Identidad A.** M − P no son dos objetos: son las dos
  partes por signo (μ(d′) = −1 contra μ(d′) = +1) de UNA
  suma con signo sobre el mismo conjunto Out(r) y con el
  mismo peso a(d′) = μ(d′)/φ(d′):
  M(r) − P(r) = −Σ_{d′ ∈ Out(r)} a(d′).
- **Identidad B.** Partiéndolo en lejos/cerca, el neto
  lejano es cerrado: M_far − P_far = T_<(r) − Π(r), una
  diferencia de dos sumas explícitas. El resto del neto es
  exactamente el desacuerdo cercano 𝒩(r) entre las fibras
  V⁺(L) y V⁺(L/r), sin forma cerrada.
- **Identidad C.** Sumando sobre la capa y sustituyendo
  n = r·d′, el neto es una suma de Möbius sobre el
  retículo de divisores de n:
  Σ_capa (M−P)/φ = −Σ_{λ(n) ≥ L} (1/φ(n)) ·
  Σ_{r | n, r ∈ capa, r·λ(n/r) ≥ L} μ(n/r),
  verificada en enteros exactos en z = 37 (sumas de Möbius
  completas exactamente 0; |ℬ(L) − Snet| ≤ 4,2·10⁻¹⁷).

**La cancelación es estructural en el interior [T].** Si
los dos cortes desaparecieran — r sobre TODOS los
divisores de n, sin la condición r·λ(n/r) ≥ L — la suma
interna sería Σ_{d′|n} μ(d′) = [n = 1] = 0 para todo
n > 1, y λ(n) ≥ L excluye n = 1: **el neto sería
exactamente 0**. La cancelación de fondo no es un promedio
estadístico ni un fenómeno de ventana: es la cancelación
de Möbius sobre el retículo de divisores. El neto es
idénticamente la suma de frontera ℬ(L) de exactamente dos
cortes:

- **Corte 1 (lado modelo):** r·λ(n/r) ≥ L — acopla r con
  λ(d′), un máximo sobre las posiciones de Nathanson de
  d′; no es condición sobre n, ni sobre r, ni sobre d′
  por separado, y por eso la suma de Möbius no se completa
  sin resto.
- **Corte 2 (la capa misma):** r ∈ capa — u_r ∈ [1, 3/2),
  Π(r) < 1/2, r visible, V̂⁽ʳ⁾ ≠ {1}.

ℬ(L) es una suma con signo sobre conjuntos delgados de la
especie ya conocida en la línea (pares con r·λ(d′) ≈ L;
conductores junto a la frontera de la capa en u_r y en
Π(r)). Ningún objeto previo de (H2) la acota: (FC-2),
(FLOW-COMP) y (SLAB-V′) no hablan del retículo de
divisores de n, y el conteo de la capa volvería aquí con
signo, no en el valor absoluto que murió en el doc 125.

**(NET-CUT) [P] — enunciado operativo de la banda alta.**
ℬ(L) ≤ C₁·Q_c(L) para todo L ∈ ℒ_A. Se tiene
ℬ(L) = Σ_capa (M−P)/φ exactamente [T]; (NET-LAYER) se
sigue de (NET-CUT) en el rango donde E_Rem ≤ 0 [T] — y
ese rango acaba de crecer (§2). El recíproco exigiría una
cota inferior de Σ_capa E_Rem/φ, territorio de
(EREM-SIGN).

**El dominante no se cancela por parejas [T].** La pieza
dominante de M, M_near⁽¹⁾(p₀) = Σ_{q ∈ 𝒬(p₀)} 1/(q−1),
vive en primos individuales; P no tiene pieza ω = 1
(μ(q) = −1) y su pieza cercana vive en ω par ≥ 2 — en
conductores primos, una doble suma sobre pares de
Nathanson. Índices disjuntos: no hay biyección ni
telescopio que cancele el dominante término a término.
Toda cancelación del dominante, si la hay, es agregada —
y por la Identidad C pasa por ℬ(L).

**(P-MASS) = (P-FAR) + (P-NEAR) [T la descomposición].**
(P-FAR): la pieza lejana tiene forma cerrada por conductor
(P_far = ½[(B_r − U_<) + (Π(r) − T_<)], doc 123b), del tipo
contable de (LAYER-COUNT) pero ya como pieza del blanco
verdadero, no como suficiente de un blanco falso.
(P-NEAR): la pieza cercana vive solo en ω par ≥ 2; es la
parte genuinamente nueva de (P-MASS), y cualquier
demostración de (P-MASS) tiene que ganarla sin ayuda de
una ventana de primos.

**Medición [M] (doc 128a §4).** En marcos extendidos
(z ≤ 83, anclas del absoluto del doc 123b reproducidas
exactas), el neto en su nivel peor vale 0,056–0,093 de Q_c
— entre 2,1 y 5,0 veces menor que el absoluto al mismo z —
sin tendencia de crecimiento, mientras el absoluto alcanza
en z = 83 un nuevo máximo (0,3342), coherente con su
divergencia [T] del doc 125a. La fracción de cancelación
pooled crece en ventana (SP/SM: 0,52 → 0,84). Apoyo [M]
para (NET-LAYER) con C₁ ~ 0,1; demostración, ninguna: la
ventana no distingue «constante ≈ 0,1» de un crecimiento
más lento que el del absoluto.

## 2. El signo de E_Rem: teorema extendido a 27625 y residuo remoto

**La frontera 1331 era un artefacto del método (doc
128b).** El Lema 4 del doc 125b usó solo la condición de
Nathanson en la posición 1 (q₁³). La condición en la
posición 3 — que todo d′ ∈ V̂⁽ʳ⁾ con ω(d′) = 3 también
debe cumplir — da por sí sola L/r > 9625, y compararla con
la desigualdad del fallo produce una condición nueva:

**Lema 5 [T]: q₂ > q₃^{3/2}.** Si d′ ∈ Rem(r) con
ω(d′) = 3, el fallo fuerza j = 2 (Lemas 1 y 2 del doc
125b), el prefijo contiene exactamente q₁, q₂, y de
p_m²·R* > r·q₃³ con R* | r y p_m ≤ q₂ se sigue
q₂² > q₃³. ∎

**Consecuencias [T].** Minimizando q₁q₂q₃³ bajo
q₁ > q₂ > q₃ ≥ 5 y q₂ > q₃^{3/2}: el mínimo se alcanza en
(q₁, q₂, q₃) = (17, 13, 5) y vale **27625**. Luego todo
elemento de Rem con ω(d′) = 3 exige L/r > 27625.
Corolario: **385 = 5·7·11 no puede estar en Rem(r) para
ningún r** — su q₂ = 7 < 5^{3/2} ≈ 11,18; la amenaza
mínima nombrada en el doc 125b está muerta. La nueva
amenaza mínima viva es 1105 = 5·13·17, que en solitario
daría E_Rem = +1/768. Y ω impar ≥ 5 muere mucho antes:
la condición en i = 5 fuerza L/r > 2127125.

**Teorema (signo extendido) [T]: E_Rem(r) ≤ 0 para todo
conductor de capa con L/r ≤ 27625** — el rango del Lema 4
multiplicado por ≈ 20,7, sin hipótesis nuevas: solo se
añadió la posición 3, que ya era parte de la definición
de la fibra modelo. La provisión (i′) de la cadena
(δ⁺ ≤ M vía E_Rem ≤ 0) es ahora [T] en todo ese rango.

**La frontera es exacta para el método [T].** El sistema
{condiciones de V̂ + fallo + paridad} admite la instancia
abstracta (r, d′, L) = (19, 1105, 524876), con
L/r = 27625 + 1/19 y la condición (V3) apretada con
margen exactamente 1: ninguna demostración basada solo
en desigualdades de Nathanson y paridad puede pasar de
27625. La instancia es abstracta — no se afirma que ese L
pertenezca a un marco real — así que (EREM-SIGN) no queda
refutado: cerrar más allá exige la estructura concreta de
los marcos ℒ_A, no más Nathanson.

**Residuo (EREM-SIGN′) [P].** El signo de E_Rem solo
queda abierto para L/r > 27625. Como la capa cumple
L/r < z^{3/2}, esa zona exige z^{3/2} > 27625, i.e.
z ≥ 919: fuera de la ventana computable actual y de
cualquier enumeración presente.

**Caza [M] (doc 128b §3).** En z ∈ {127, …, 151} — la
primera ventana que el Lema 4 dejaba abierta — sobre un
superconjunto de la rebanada de capa: 5452 instancias no
degeneradas (3210 en la rebanada L/r > 1331, 2242 de
control), 887 + 660 con Rem ≠ ∅. **E_Rem > 0 en
ninguna**; ningún d′ con ω = 3 en fibra alguna; los
únicos elementos de Rem realizados son 35, 55 y 77
(ω = 2, signo correcto). La caza no prueba nada fuera de
su ventana — su papel era buscar el contraejemplo donde
el Lema 4 ya no protegía, y esa ventana es hoy territorio
[T] por el teorema extendido.

## 3. Inventario de (H2) tras el doc 128

**Vivos [P]:**
- **(FC-2)** — sin cambios.
- **(NET-CUT)** — la forma operativa de la banda alta:
  acotar ℬ(L), la suma de frontera de los dos cortes de
  la Identidad C (r·λ(n/r) ≥ L; r ∈ capa). Sustituye a
  (NET-LAYER) como enunciado de trabajo: (NET-LAYER) se
  sigue de (NET-CUT) en el rango E_Rem ≤ 0, hoy [T] hasta
  L/r ≤ 27625.
- **(P-NEAR)** — la pieza cercana de (P-MASS): masa
  μ = +1 solo en ω par ≥ 2, sin pieza prima; en
  conductores primos, doble suma sobre pares de
  Nathanson.
- **(EREM-SIGN′)** — el signo de E_Rem solo para
  L/r > 27625, alcanzable únicamente con z ≥ 919;
  amenaza mínima viva d′ = 1105 (+1/768), con la frontera
  de método exacta en 27625.
- **(BAND-LOW-NONDEG)** — sin cambios.
- **(SLAB-V′)** — con la familia (POS) y el **estrato 5
  cerrado [T]**: c ∈ {1, 5, 7}.

**Resueltos o reducidos en este doc:**
- Identidades A, B, C [T]: M − P es una sola suma con
  signo; el neto lejano es cerrado (T_< − Π(r)); el neto
  de capa es la suma de frontera ℬ(L) de dos cortes, y
  sin cortes valdría exactamente 0 por Möbius.
- No-apareamiento del dominante [T]: la cancelación de
  M_near⁽¹⁾ no puede ser término a término.
- (P-MASS) descompuesta [T] en (P-FAR) — reducida a su
  forma cerrada por conductor — y (P-NEAR).
- E_Rem ≤ 0 [T] extendido de L/r ≤ 1331 a L/r ≤ 27625
  (Lema 5); d′ = 385 excluido de Rem para todo r [T];
  frontera 27625 demostrada exacta para el método de
  desigualdades [T].

**Muertos [T] (sin cambios desde el doc 125):**
(PRIME-WINDOW) como pieza de la ruta absoluta;
(OUT-MASS) absoluta; (LAYER-COUNT) como condición
suficiente; la forma uniforme «E_Rem = 0 en la capa» —
a los que este doc añade la amenaza d′ = 385 como
elemento de Rem.

## 4. Qué significa para la cadena del doc 115

La cadena no se mueve: **(DIST-𝒟) + (H2) ⇒ UNIF-U-COND**
(doc 115, con la precisión (DIST-D + DIST-P) del doc
108; G0 sigue fuera). (DIST-𝒟) sigue en su frontera
delimitada: falta un segundo momento con ahorro X^{2c*}
sobre los pesos exactos. Lo que cambia con este doc es la
naturaleza del cuello (H2) en la banda alta, por tercera
vez en tres documentos — y cada vez con más estructura:

- Tras el doc 122, la banda alta era «una cota absoluta»
  (OUT-MASS): resultó **falsa** (doc 125).
- Tras el doc 125, era «una cancelación con signo»
  (NET-LAYER) + (P-MASS): verdadera como enunciado, pero
  sin saber si la cancelación era estructural o un
  promedio de ventana.
- Tras el doc 128, es **una suma de frontera sobre un
  retículo de Möbius**: la cancelación del interior es un
  teorema (sin cortes, el neto es 0 en enteros exactos),
  y todo el contenido del problema vive en ℬ(L) — dos
  cortes explícitos, con conjuntos delgados nombrados —
  más la pieza cercana (P-NEAR) en ω par y un residuo de
  signo (EREM-SIGN′) empujado a z ≥ 919.

La banda alta ya no es ni una cota imposible ni una
esperanza estadística: es un objeto con estructura,
ℬ(L), del mismo tipo que los objetos que la línea ya ha
sabido acotar o refutar cuando han tenido nombre propio.
Eso no es un cierre — ℬ(L) no está acotada y (P-NEAR)
sigue intacta — pero es la primera vez que el obstáculo
de la banda alta tiene una definición cerrada en vez de
una desigualdad deseada. Los demás frentes de (H2) —
(FC-2), (BAND-LOW-NONDEG), (SLAB-V′) con (POS) — quedan
como estaban.

## 5. Siguientes pasos naturales (sin asignar)

1. **Acotar ℬ(L) por los dos cortes, por separado:** el
   corte 1 (pares con r·λ(d′) ≈ L, la frontera del mundo
   modelo) y el corte 2 (conductores junto a la frontera
   de la capa en u_r y Π(r)). Son sumas con signo sobre
   conjuntos delgados distintos; no hay razón para que un
   solo argumento las gane a ambas.
2. **(P-NEAR) sobre ω par:** la doble suma sobre pares de
   Nathanson en conductores primos es su forma mínima;
   cualquier cota debe explotar la región
   λ(q₁q₂) ≥ L/p₀, p₀q₁q₂ < L sin aparearla con 𝒬(p₀),
   que ya se sabe disjunta [T].
3. Nada en (EREM-SIGN′) es atacable por enumeración
   antes de z ≥ 919; su cierre, si llega, vendrá de la
   estructura de ℒ_A, no de más caza.

## 6. Reproducibilidad

Secciones: `128a_signo_mp.md` (script
`128a_signo_mp.py`, PASS K0–K3; salida
`salida_doc128a_local.txt`) y `128b_erem_sign.md` (script
`128b_erem_sign.py`, chequeos KA–KC; salida
`salida_doc128b_local.txt`). Esta síntesis no añade
chequeos propios.

**Goldbach permanece abierto.**
