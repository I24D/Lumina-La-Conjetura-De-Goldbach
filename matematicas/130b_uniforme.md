# Doc 130b — Cota uniforme de las piezas de ℬ_ext: escalado,
# intento de teorema y caza de contraejemplos

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), continuación
de los docs 128a/129a. **Pregunta (auditoría de Lumina Chat
al doc 129):** la cancelación extremos ↔ ℬ_ext^{ne} está
medida en z ≤ 83; una medición no es una estimación uniforme.
¿Sobrevive cuando los parámetros crecen sin límite?

**Piezas (doc 129a, [T] las formas):**
ℬ_ext = ℬ_ext^{ext} + ℬ_ext^{ne}, con
ℬ_ext^{ext} = Σ_{n ∈ 𝒩(L), μ(n)=+1} 2/φ(n) (positiva pura),
ℬ_ext = Σ_{capa} δ/φ = Sd (corolario del 129a),
defecto := ℬ_ext (lo que (EXT-NET) pide acotar por C₁·Q_c).

**Veredicto (adelanto):** **cota parcial con el término
resistente nombrado.** Sin contraejemplo: en los 17 niveles
exhaustivos (z ≤ 97) el defecto nunca supera 0,093·Q_c.
Pero EXT-EXT/Q_c no decae (0,68 en z = 97) y el mayorante
de conteo queda refutado como ruta (FULL/Q_c ≈ 1,21–1,23).
La cota uniforme del defecto exige la cancelación conjunta
con la pieza lejana F(L) — la reagrupación por d″ del
doc 130a — y no existe por piezas separadas (§§2, 4).

## 1. Escalado [M]: z = 97, y el muro de memoria en z = 103

**Cobertura, declarada.** Niveles nuevos exhaustivos
(generados = chequeados dentro de cada nivel, sin
submuestreo): z = 97 con L = 8386 y L = 10507 (2 de los 4
niveles del marco; |𝒩(L)| ≈ 3,93 millones por nivel).
z ≥ 103 **no es computable en esta celda** con la
maquinaria de la serie: el constructor Level110 agota la
memoria (límite compartido ~6 GB; pico medido en z = 97:
3,2 GB en streaming, 4,2 GB con build_level) y el proceso
muere por OOM dentro de Level110, antes de cualquier
almacenamiento propio — verificado con una sonda sin
almacenamiento en z = 103, L = 9252. La variante streaming
de este doc (que no guarda npf por n) quedó **validada
exacta** contra build_level en los dos niveles de z = 97:
|𝒩| y npos idénticos, EXT-EXT con diferencia relativa
0,0 y FULL ~2·10⁻¹². Total de la línea: 17 niveles
exhaustivos (15 del doc 129a en z ≤ 83 + 2 nuevos).

| z | L | |𝒩(L)| gen = cheq | EXT-EXT/Q_c | ℬ_ext^{ne}/Q_c | defecto/Q_c | FULL/Q_c |
|---|---|---|---|---|---|---|
| 97 | 8386 | 3 932 142 | 0,6799 | −0,6703 | 0,0096 | 1,2329 |
| 97 | 10507 | 3 932 141 | 0,6799 | −0,6448 | 0,0351 | 1,2105 |

(Entre ambos niveles, 𝒩(L) difiere en exactamente un
elemento, de μ = −1: EXT-EXT es idéntico y el defecto se
mueve solo por el lado de la capa, Sd.)

**Lectura.** (a) El defecto **no crece**: los máximos por
z de toda la línea son 0,093; 0,087; 0,046; 0,049; 0,053;
0,040; 0,035 (z = 37…97) — se mantiene en la banda
0,03–0,09 del 129a y en su borde inferior al crecer z.
(b) La razón extremos/Q_c **no se estabiliza a la baja**:
la envolvente por z (máximos: 0,38; 0,60; 0,38; 0,41;
0,49; 0,61; 0,68) no decae en ninguna ventana; los ajustes
contra log z y contra log log z son débiles (R² ≈ 0,4),
así que la medición no nombra la ley de crecimiento —
pero excluye el decaimiento que haría trivial (EXT-EXT).
(c) FULL/Q_c ≈ 1,21–1,23: el mayorante sin signo supera
ya el presupuesto entero Q_c (§2).

## 2. Intento de cota uniforme [T / fracaso localizado]

**Factorización por la capa [T].** Todo n ∈ 𝒩(L) se genera
como n = r·d′ con r ∈ capa(L), d′ ∈ lados(r), gcd(r, d′) = 1;
φ(n) = φ(r)φ(d′) y μ(n) = μ(r)μ(d′). Como μ(n) = +1 ⟺
μ(d′) = μ(r), la pieza extrema se reordena exactamente:

  EXT-EXT = Σ_{r ∈ capa} (2/φ(r)) · W(r),
  W(r) := Σ_{d′ ∈ lados(r), μ(d′) = μ(r), λ(r·d′) ≥ L} 1/φ(d′).

**Corrección integrada (doc 132, 2026-11-28).** La
igualdad anterior, tal como está impresa, es FALSA
(auditoría de Lumina Chat, verificada al dígito): la
generación n = r·d′ no es única — lados(r) contiene todo
d′ coprimo con r — y un n con varios divisores de capa
admisibles se cuenta varias veces (en z = 53, L = 2585:
suma por W(r) = 0,6304313·Q_c contra EXT-EXT =
0,5985623·Q_c por n únicos; sobreconteo 0,0318690·Q_c).
La factorización correcta [T] usa la fibra corregida
W̃(r) := Σ_{d′ ∈ lados(r), μ(d′) = μ(r), λ(r·d′) ≥ L}
(1/m(r·d′))·(1/φ(d′)), con m(n) = número de divisores de
capa admisibles de n: EXT-EXT = Σ_r (2/φ(r))·W̃(r),
verificada exacta en ese nivel (doc 132 §3). W̃(r) ≤ W(r).
El punto resistente (i) de la §4 se lee con W̃(r). Las
mediciones de este doc no usan la factorización y no se
ven afectadas.

**El mayorante de conteo no cierra.** Quitar la condición
de signo (y conservar λ ≥ L) da el mayorante FULL :=
Σ_{n ∈ 𝒩(L)} 2/φ(n) ≥ EXT-EXT, computable por nivel.
Medido: FULL/Q_c = 1,2329 (z = 97, L = 8386) y 1,2105
(L = 10507) — ya supera 1 y crece con la envolvente
de EXT-EXT. Un argumento de conteo tipo Mertens tendría
que dominar FULL/Q_c uniformemente sobre toda la familia
de marcos; la medición va en contra. Y el paso analítico
que faltaría no es clásico: Mertens controla Σ_{d ≤ x}
1/φ(d) sobre intervalos, pero W(r) suma sobre la fibra
lados(r) — que depende de r — con la condición de signo
μ(d′) = μ(r) y el corte λ(r·d′) ≥ L acoplando d′ con r.
No hay estimación de Mertens uniforme en r para esa fibra
en la literatura de la construcción: **ese es el primer
punto exacto de resistencia, para EXT-EXT sola.**

**El defecto no se acota por piezas separadas.** Por la
desigualdad triangular, |defecto| ≤ EXT-EXT + |ℬ_ext^{ne}|,
y ambas piezas miden ~0,7·Q_c con envolvente creciente:
la cota así obtenida es peor que inútil. La cancelación
medida vive entre EXT-EXT y la pieza lejana de ℬ_ext^{ne}
del lado de conductores grandes (complementos d″
pequeños, doc 129a §3). **Término resistente, nombrado:**
la suma con signo de esa pieza lejana,
  F(L) := Σ_{términos externos no extremos, lado u < 1}
         μ(d″)/φ(n),
no admite hoy cota uniforme separada, y EXT-EXT tampoco;
solo su combinación con los extremos es pequeña. Probar
la cota del defecto ES probar la cancelación conjunta —
es decir, (EXT-NET) — y la única ruta visible pasa por la
reagrupación por d″ (doc 130a, en paralelo), no por cotas
pieza a pieza. Sin asumirla, el veredicto de esta sección
es cota parcial: formas cerradas y factorización [T]
(corregida, doc 132), mayorante de conteo refutado como
ruta [M], y el término resistente F(L) identificado.

## 3. Caza de contraejemplos [M]

**Defecto > 0,15·Q_c: ninguno.** En los 17 niveles
exhaustivos de la línea (z = 37…97) el defecto máximo es
0,0933·Q_c (z = 37); en los niveles nuevos, 0,0096 y
0,0351. Ningún nivel se acerca al umbral 0,15.

**EXT-EXT/Q_c creciente: la envolvente sube, y su motor
tiene nombre.** Descomposición de EXT-EXT por ω(n) en
z = 97 (idéntica en ambos niveles, pues 𝒩(L) casi no
cambia):

| ω(n) | fracción de EXT-EXT | nº de n con μ = +1 |
|---|---|---|
| 2 | 0,8217 | 64 |
| 4 | 0,1755 | 4 255 |
| 6 | 0,0029 | 56 049 |
| ≥ 8 | < 0,0001 | 1 905 698 |

El 82 % de la pieza extrema lo cargan **64 valores de n**
con exactamente dos factores primos, y el 99,7 % vive en
ω ≤ 4, mientras que el grueso de la población (ω ≥ 8,
~1,9 millones de n) no aporta nada medible: sus 1/φ(n)
son demasiado pequeños. La pieza extrema no es una masa
difusa: es una subfamilia pequeña y explícita. Esto
refina (EXT-EXT) en dos sub-blancos nombrados —
**(EXT-2)** la subfamilia ω(n) = 2 y **(EXT-4)** la de
ω(n) = 4, con la cola ω ≥ 6 despreciable en ventana —
cuya cota uniforme es una pregunta finita y estructural
(qué n = pq entran en 𝒩(L) y cuánto suma 2/φ sobre
ellos), no un problema de conteo masivo. [M en z = 97;
la descomposición por ω en niveles del 129a no se midió
y queda como chequeo pendiente, no como afirmación.]

**Subfamilias por nivel extremo:** el nivel de mayor L
de z = 97 (L = 10507) da el defecto más grande de los
nuevos (0,0351) sin acercarse al umbral; el de menor L
da 0,0096. No hay nivel patológico en el rango corrido.

## 4. Veredicto

**Cota parcial, con el término resistente nombrado.**
- (EXT-NET) — la cota uniforme del defecto — sigue [P]:
  la medición ampliada (z ≤ 97, 17 niveles) la apoya con
  margen creciente (defecto ≤ 0,093·Q_c y decreciente al
  crecer z), pero medirla no es demostrarla, como exigió
  la auditoría.
- (EXT-EXT) sigue [P] y su ruta de conteo queda cerrada
  en negativo [M]: FULL/Q_c > 1,21 y la envolvente no
  decae. Su refinamiento útil es (EXT-2) + (EXT-4) [P]:
  la masa vive en ω ≤ 4 [M, z = 97].
- El término exacto que se resiste es doble y está
  nombrado en la §2: (i) la estimación de Mertens
  uniforme en r de la fibra signada corregida W̃(r)
  sobre lados(r) (§2, corrección del doc 132);
  (ii) la suma con signo F(L) de la pieza lejana de
  ℬ_ext^{ne} (lado de conductores grandes, d″ pequeños),
  cuya cancelación contra los extremos es el contenido
  real de (EXT-NET) y cuya única ruta visible es la
  reagrupación por d″ (doc 130a).
- Sin contraejemplo: ningún defecto > 0,15·Q_c ni
  subfamilia con defecto desbocado en lo corrido; el
  crecimiento lento de EXT-EXT/Q_c queda explicado en
  ventana por la subfamilia ω = 2, no por una explosión
  de la población.
- Límite de infraestructura, declarado: z ≥ 103 no es
  computable en esta celda con Level110 (OOM en el
  constructor); extender la ventana exige una máquina
  con más memoria o una reimplementación fiel de
  Level110 validada como la del streaming de este doc.

Goldbach sigue abierto. El obstáculo de la banda alta
queda, tras este doc, en su forma más pequeña conocida:
una cancelación conjunta extremos ↔ pieza lejana, con
los extremos concentrados en ω(n) ≤ 4.
