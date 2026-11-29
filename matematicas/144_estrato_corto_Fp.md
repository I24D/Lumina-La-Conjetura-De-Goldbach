# Doc 144 — El estrato corto tiene descripción
# finita exacta: F(p) por rutas de capa, el
# estrato completo por la misma descripción, y
# la reescritura del neto con un único error
# medido (el resto largo de los docs 142/143)

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
frente (NET-CUT″), marco único d″ (138 §4).
**Pieza:** ejecución del primer paso definido
en el doc 143 §3: descomponer F(p) (p primo,
λ(p) = p³ < L) según la definición de 𝒩(L) y
su dependencia de la capa.
**Naturaleza:** descripción finita exacta +
verificación en fracciones en los seis niveles
de los docs 142/143; ningún enunciado
asintótico. **Etiquetas:** [T] identidad
verificada; [M] medición de este doc.

## 0. Veredicto

**(a) SÍ: F(p) tiene descripción finita exacta
y utilizable [T en los niveles].** Para p primo
del marco (primo permitido, p < z, p ≠ 3) con
p³ < L, la fibra es la suma explícita

  F(p) = Σ_{r′ ∈ A(p)} 1/φ(r′),

con A(p) un subconjunto del universo finito
enum descrito por predicados decidibles
(§1), y A(p) se descompone de forma disjunta
por la **ruta** por la que n = r′p adquiere su
divisor de capa: ruta A (el divisor ya vive en
r′) y ruta B (el divisor usa a p: p·s ∈ capa
con s | r′). Verificado en fracciones exactas
contra la enumeración directa del marco en
los seis niveles: **33 fibras primo generadas
= chequeadas, diferencia racional 0 en las
33** (§2).

**(b) La estructura de rutas es rígida en los
niveles de capa fina [M]:** en los niveles
cuya capa consta de primos ({7, 11, 13} en
(53, 2585); {11, 13} en los demás capados y en
(61, 3450)), la ruta B es no vacía **solo si
p ∈ capa**, su único testigo es s = 1 (el
propio p es el divisor de capa de n), y los
conjuntos de ruta B son **idénticos como
conjuntos** para todos los p de la capa — luego
F_B(p) es exactamente el mismo racional para
todos ellos (0,478574… en (53, 2585);
0,600003… en los capados de capa {11, 13};
0,674224… en (61, 3450)). En el nivel grande
(capa de 197 conductores, ningún primo del
estrato en capa) la ruta B existe para todo
p ≥ 7 pero solo con testigos s > 1, y domina
F(p). Para p = 5 la ruta B es vacía en los
seis niveles.

**(c) La misma descripción cubre el estrato
completo [T en los niveles]:** el conjunto
A(d) de §3 define F(d) para todo d, sin
cambiar una coma; lo que deja de bastar al
pasar a ω ≥ 2 no es la descripción sino la
dicotomía de rutas (pasa a 2^ω − 1 partes
posibles). Verificación: la construcción de
𝒩(L) por predicados sobre enum reproduce el
𝒩(L) de la maquinaria **como conjunto** en
los seis niveles, y F coincide en las
81 705 fibras de la unión (0 discrepancias).

**(d) La reescritura pedida es exacta en los
seis niveles [T]:**

  ℬ_ext^{ne} = Σ_{λ(d)<L} a(d)F(d)  [exacto]
             + Σ_{λ(d)≥L} a(d)F(d)  [= el error]

con el modelo de clase sobre la población
larga idénticamente 0 en la variante primaria
ℓ₀ (ℓ₀(d) = 0 si λ(d) ≥ L), de modo que el
segundo término ES Σ_{λ≥L} a(d)R_F(d): el
resto de los docs 142/143, −0,030007 /
−0,016077 (×3) / −0,000252 / −0,018503 ·Q_c —
el encaje es exacto en fracciones, no una
coincidencia de redondeo (§4).

## 1. (T1) La descripción finita de F(p)

**El universo.** El marco del nivel (z, L)
trabaja sobre enum: todos los libres de
cuadrados sobre los primos permitidos
(p impar, p < z, 3 ∤ p — en la práctica
5 ≤ p < z), un conjunto finito (8 192
elementos en z = 53; 32 768 en z = 61). La
capa es el conjunto finito de conductores de
los `layer_records` (u_r ∈ [1, 3/2),
Π(r) < 1/2, V̂(r) ≠ {1}), y

  𝒩(L) = {n ∈ enum : λ(n) ≥ L, ∃ s | n con
          s ∈ capa}

con λ la del doc 113 (`lam_of_pf`). Esto no
es una reformulación: es la definición que la
maquinaria implementa vía productos
capa × lados, y este doc la verifica como
conjunto en los seis niveles (§3).

**La fibra.** Por el doc 130a §1, la fibra
completa de d es F(d) = Σ 1/φ(r′) sobre los
pares (n, r′) con n = r′d ∈ 𝒩(L), r′ > 1,
(r′, d) = 1, r′ ∉ capa ((C1)–(C3)). Para
d = p primo (λ(p) = p³, verificado:
`lam_of_pf((p,)) = p³`), el conjunto de la
fibra es exactamente

  A(p) := {r′ ∈ enum : r′ > 1, p ∤ r′,
           r′ ∉ capa, λ(r′p) ≥ L,
           ∃ s | r′p con s ∈ capa},

y F(p) = Σ_{r′ ∈ A(p)} 1/φ(r′). Cada n de la
fibra es n = r′p con r′ ∈ A(p), con peso
1/φ(r′); su aporte a ℬ_ext^{ne} es
a(p)·(1/φ(r′)) = −1/((p−1)φ(r′)). Los tres
recortes actúan así: (C1) p ∤ r′ (coprimalidad;
la libertad de cuadrados es automática en
enum); (C2) r′ ∉ capa retira los pares cuyo
r′ es un conductor de capa (esos pares viven
en la suma retenida, no en ℬ_ext^{ne});
(C3) es la conjunción λ(r′p) ≥ L ∧ (r′p con
divisor en capa) — como λ(p) = p³ < L, la
condición de λ es una exigencia real sobre
r′: la fibra de un primo corto no existe por
p solo, la puebla r′.

**La descomposición por rutas.** Los divisores
de r′p son los de r′ y los p·s con s | r′.
Por tanto «r′p tiene un divisor en capa» se
descompone, de forma disjunta por construcción:

  A_A(p) := {r′ ∈ A(p) : ∃ s | r′, s ∈ capa}
     — la capa entra por r′: n ∈ 𝒩(L) ya por
       su parte r′, para cualquier primo que
       se le adjunte (coprimo y con λ bastando);
  A_B(p) := {r′ ∈ A(p) : ningún divisor de r′
     está en capa, y ∃ s | r′ con p·s ∈ capa}
     — la capa entra solo al adjuntar p.

A(p) = A_A(p) ⊔ A_B(p), y F(p) = F_A(p) +
F_B(p) con la suma obvia sobre cada parte.
La descomposición está parametrizada por
(p, L, capa) y por nada más: dados esos tres
datos, A(p) y sus dos partes se enumeran sin
tocar el resto del nivel. El caso extremo de
la ruta B es s = 1: p ∈ capa, y entonces todo
r′ admisible sin divisor de capa propio entra
por B automáticamente (si λ(r′p) ≥ L).

## 2. (T2) Verificación exacta en los seis niveles

En cada nivel se calculó F(p) por la fórmula
de §1 (barrido literal por r′ sobre enum, con
el testigo p·s ∈ capa exigido y verificado en
cada r′ de ruta B) y por la enumeración
directa del marco (pares de 𝒩(L) de la
maquinaria 142/143). **Generados = chequeados
en todo: 33 fibras primo en total (4 + 4 + 4
+ 4 + 13 + 4), diferencia racional 0 en las
33.** Ningún nivel queda marcado.

**(53, 2585), capa = {7, 11, 13}:**

| p | F(p) | ruta A: nº r′ | F_A | ruta B: nº r′ | F_B |
|---|---|---|---|---|---|
| 5 | 0,189699 | 3 581 | 0,189699 | 0 | 0 |
| 7 | 0,626550 | 3 070 | 0,147977 | 1 022 | 0,478574 |
| 11 | 0,684725 | 3 070 | 0,206151 | 1 022 | 0,478574 |
| 13 | 0,701670 | 3 070 | 0,223096 | 1 022 | 0,478574 |

Los tres conjuntos de ruta B son idénticos
como conjuntos (verificado elemento a
elemento), y F_B es el mismo racional exacto
246476207689/515022520320 para p = 7, 11, 13.
Mecanismo: un r′ de ruta B no tiene divisor
en capa, luego es coprimo con 7, 11 y 13; el
testigo es s = 1 en los 1 022 casos (p ∈ capa
testifica por sí solo), y la selección por
λ(r′p) ≥ L resulta dar el mismo conjunto para
los tres p en este nivel [M, sin demostración
general — §5]. Para p = 5 ∉ capa ningún
elemento de capa es 5·s: ruta B vacía.

**(53, 2745) = (53, 2922) = (53, 3122),
capa = {11, 13}** (los tres capados comparten
𝒩(L), capa y F, como ya vio el doc 143):

| p | F(p) | ruta A: nº r′ | F_A | ruta B: nº r′ | F_B |
|---|---|---|---|---|---|
| 5 | 0,125889 | 3 070 | 0,125889 | 0 | 0 |
| 7 | 0,147977 | 3 070 | 0,147977 | 0 | 0 |
| 11 | 0,684725 | 2 047 | 0,084722 | 2 045 | 0,600003 |
| 13 | 0,701670 | 2 047 | 0,101667 | 2 045 | 0,600003 |

De nuevo conjuntos B idénticos entre los dos
primos de capa, testigo único s = 1, y
F_B = 264869869129/441447874560 exacto para
ambos. El contraste con (53, 2585) es fino:
los totales F(11) y F(13) son exactamente el
mismo racional en ambos niveles, pero el
reparto cambia por compensación exacta — la
ruta A pierde Δ = −0,12142894176609871 y la
ruta B gana exactamente +Δ, con el mismo Δ
para los dos primos (verificado en
fracciones): al salir el 7 de la capa, los r′
cuyo único divisor de capa era 7 migran de la
ruta A a la ruta B sin cambiar de peso. En
cambio F(5) cae de 0,189699 a 0,125889 (solo
ruta A, empobrecida) y F(7) de 0,626550 a
0,147977 — el 7 pierde entera su ruta B y su
ruta A queda intacta (Δ_A = 0 exacto). La
dependencia de la capa que el doc 143 midió
en F(5) entre capas de 3, 2 y 197 conductores
queda así localizada: vive en la ruta A para
p = 5 y en la pertenencia p ∈ capa para
p = 7.

**(61, 3450), capa = {11, 13}:** mismo patrón:
p = 5: F = 0,137270 (A: 12 286 r′, B vacía);
p = 7: F = 0,160170 (A: 12 286, B vacía);
p = 11: F = 0,765131 (A: 8 191, F_A = 0,090908;
B: 8 189, F_B = 0,674224, testigo s = 1);
p = 13: F = 0,783313 (A: 8 191, F_A = 0,109089;
B: 8 189, mismo F_B exacto
30953991691067/45910578954240).

**(53, 53⁵//5 = 83 639 098), capa de 197
conductores (ningún primo del estrato en
capa):** los 13 primos con p³ < L, todos con
diferencia 0; F(p) crece con p de 0,000173
(p = 5) a 0,003032 (p = 47). La ruta B es
vacía solo para p = 5; para p ≥ 7 tiene
288–502 r′, **todos con testigo s > 1**
(ningún s = 1, coherente con p ∉ capa), y
domina la fibra: p. ej. p = 47: F_A = 0,000266
(2 880 r′) contra F_B = 0,002766 (486 r′) —
pocos r′ con pesos 1/φ(r′) mucho mayores,
porque el testigo s > 1 fuerza r′ múltiplo de
s con p·s en una capa gruesa y variada. En la
capa gruesa la ruta B deja de ser un fenómeno
de pertenencia y pasa a ser la vía principal.

## 3. (T3) El estrato completo: qué generaliza
## y dónde ω = 1 deja de bastar

La descripción de §1 no usa que d sea primo
salvo en dos sitios. Para d general (libre de
cuadrados, el estrato es λ(d) < L):

  A(d) := {r′ ∈ enum : r′ > 1, (r′, d) = 1,
           r′ ∉ capa, λ(r′d) ≥ L,
           ∃ s | r′d con s ∈ capa},
  F(d) = Σ_{r′ ∈ A(d)} 1/φ(r′).

Esto es, palabra por palabra, la fibra
completa del doc 130a §1 con 𝒩(L) sustituido
por su definición: la descripción **cubre el
estrato entero sin modificación**. La
verificación en los seis niveles es doble:

(i) **Lado conjunto:** 𝒩_def(L) := {n ∈ enum :
λ(n) ≥ L, n con un divisor en capa}, construido
por predicados directos sobre enum (sin pasar
por layer_records × lados), es **igual como
conjunto** al 𝒩(L) de la maquinaria en los
seis niveles (|𝒩| = 7 159 / 6 137 / 6 137 /
6 137 / 6 220 / 24 569).

(ii) **Lado fibra:** F calculado desde
𝒩_def coincide con el F directo en la unión
de fibras de cada nivel — 8 187 / 8 188 /
8 188 / 8 188 / 8 190 / 32 764 fibras, **0
discrepancias en las 81 705** — en particular
en todo el estrato corto (10 / 10 / 10 / 10 /
1 613 / 10 fibras). Además, en los cinco
niveles de estrato fino el barrido literal
por fibra (orden por d, la fórmula de §1
aplicada a cada d del estrato, incluidos los
compuestos d = 35, 55, 65, 77, 91, 143)
reproduce F(d) con diferencia 0; en el nivel
grande el estrato (1 613 fibras) se verifica
por el barrido por n del punto (ii), declarado
así: generados = chequeados en ambos órdenes,
pero el orden literal por fibra solo se
ejecutó en 5 de 6 niveles.

**Dónde ω = 1 deja de bastar.** En la
descomposición por rutas. Para d primo, un
divisor de r′d o vive en r′ o es p·s: dos
rutas. Para ω(d) = ω general, todo divisor de
r′d es s′·t con s′ | r′ y t | d, y la ruta de
un r′ queda clasificada por la parte t del
testigo de capa: hay 2^ω − 1 partes no vacías
posibles (t = 1 es la ruta A; las demás son
rutas B_t). La dicotomía A/B del primo es el
caso ω = 1 de una clasificación con 2^ω − 1
casos, y cualquier contabilidad por rutas del
estrato compuesto debe o bien agregar todas
las rutas B_t en una sola «ruta B» (perdiendo
la información de qué primos de d testifican)
o bien llevar la clasificación fina. Nada de
esto afecta a la descripción de A(d) ni a la
exactitud de F(d): afecta solo al desglose.
Segundo punto, menor: para ω = 1 la condición
de estrato es p³ < L, un criterio sobre un
solo primo; para ω ≥ 2, λ(d) < L es una
condición global sobre la lista ordenada de
primos de d (λ del doc 113), no factorizable
primo a primo — el estrato compuesto no se
genera primo a primo, se filtra sobre enum.

## 4. (T4) La reescritura del neto

En el marco d″ (doc 138 §4), con los extremos
ya separados (doc 132: ℬ_ext = ℬ_ext^{ext} +
ℬ_ext^{ne}, ℬ_ext^{ext} = G₁ + R₁), la
identidad de trabajo que este doc verifica es

  ℬ_ext^{ne}
    = Σ_{λ(d)<L} a(d)F(d)          [estrato
                                   corto EXACTO]
    + Σ_{λ(d)≥L} a(d)·K_∞h(d)ℓ₀(d) [modelo en
                                   la población
                                   larga]
    + Σ_{λ(d)≥L} a(d)R_F(d)        [único error]

El término de modelo es **idénticamente cero**
en la variante primaria del diseño 142/143:
ℓ₀(d) = máx(0, ln(L/λ(d))) = 0 para todo
λ(d) ≥ L. Por tanto el error no es una mezcla:
es exactamente Σ_{λ≥L} a(d)F(d) =
Σ_{λ≥L} a(d)R_F(d), el resto largo medido en
los docs 142/143. (Con la variante de borde
ℓ₁ el modelo largo no es cero y la identidad
se reescribe con otro error; el diseño fijó
ℓ₀ como primaria y este doc se atiene a ella.)

Verificación en fracciones exactas, los seis
niveles (S_corto y S_largo son las sumas
ponderadas exactas Σ a(d)F(d) por estrato;
la identidad S_corto + S_largo = ℬ_ext^{ne}
vale con igualdad racional, no aproximada):

| (z, L) | S_corto/Q_c | S_largo/Q_c | ℬ^ne/Q_c | ℬ^ext/Q_c | ℬ_ext/Q_c |
|---|---|---|---|---|---|
| (53, 2585) | −0,481860 | −0,030007 | −0,511867 | +0,598562 | +0,086695 |
| (53, 2745) | −0,273197 | −0,016077 | −0,289274 | +0,326853 | +0,037579 |
| (53, 2922) | −0,273197 | −0,016077 | −0,289274 | +0,326853 | +0,037579 |
| (53, 3122) | −0,273197 | −0,016077 | −0,289274 | +0,326853 | +0,037579 |
| (53, 53⁵//5) | +0,000445 | −0,000252 | +0,000193 | +0,000252 | +0,000445 |
| (61, 3450) | −0,316403 | −0,018503 | −0,334905 | +0,380408 | +0,045503 |

**Encaje con lo ya medido.** La columna
S_largo reproduce el «resto: ΣaR_F» de los
docs 142/143 en los seis niveles: −0,030007
(142, nivel (53, 2585)); −0,016077 en los
tres capados; −0,000252 en el nivel grande;
−0,018503 en (61, 3450). Las diferencias
contra las cifras publicadas (≤ 3,4·10⁻⁷) son
el redondeo a 6 decimales de aquellos docs:
aquí S_largo se calcula en fracciones desde
F y la identidad por estratos cierra exacta.
El rango del error es el ya conocido,
0,0003–0,03 ·Q_c, negativo en los seis
niveles (cuatro geometrías). Cobertura:
pares externos no extremos generados =
chequeados = 19 800 850 en total sobre los
seis niveles, sin muestreo.

**Lectura.** El neto entre fibras queda
reducido, en cada nivel, a tres piezas de
naturaleza distinta: los extremos (suma
positiva pura G₁ + R₁, doc 132), el estrato
corto — un objeto finito, explícito y ya
descompuesto por rutas de capa en su parte
dominante (las fibras primo) — y un único
error sobre la población larga que en todo
lo medido es o(Q_c) negativo y pequeño. Lo
que el doc 143 vio como «el residuo vive en
el estrato corto» se convierte ahora en: el
estrato corto es contabilidad exacta, y el
único término con comportamiento de error
genuino es el largo.

## 5. Qué falta para cerrar el estrato como
## teorema

La descripción de §1/§3 es un teorema finito
por nivel en cuanto la capa y 𝒩(L) se dan
por sus definiciones — y este doc verifica
que la maquinaria implementa esas
definiciones (igualdad de conjuntos en seis
niveles). Para elevar el estrato a pieza de
la cadena general faltan, en orden:

**(i) La capa como dato, no como cómputo.**
Todo lo anterior está parametrizado por la
capa del nivel (u_r ∈ [1, 3/2), Π < 1/2,
V̂ ≠ {1}). Un teorema del estrato necesita la
capa caracterizada en función de (z, L) con
la misma explicitud que A(d): hoy la capa se
obtiene de los `layer_records`, y su
estructura (¿por qué {11, 13}? ¿por qué 197
conductores en el nivel grande?) no está
demostrada en la serie.

**(ii) La identidad de conjuntos de ruta B.**
En los niveles de capa prima fina, los
conjuntos de ruta B de los distintos p ∈ capa
son idénticos elemento a elemento [M]. Falta
la demostración: que para r′ coprimo con
todos los primos de la capa, la selección
λ(r′p) ≥ L no dependa de p ∈ capa — o el
contraejemplo en un nivel con capa prima más
rica. Sin ella, la igualdad de F_B entre
primos de capa es un hecho medido, no usable
en una cadena.

**(iii) Uniformidad en L.** Las verificaciones
son por nivel, con 4 geometrías efectivas.
Cerrar el estrato «para todo L del marco»
exige que la descripción se transporte entre
niveles: al variar L cambian a la vez 𝒩(L),
la capa y el propio estrato {λ < L} (el doc
143 ya vio el estrato pasar de 10 a 1 613
fibras), y las compensaciones exactas de §2
(invariancia de F(11), F(13) entre dos capas)
son el primer fenómeno de transporte medido,
no un teorema de transporte.

**(iv) La ruta B en capa gruesa.** En el nivel
grande la ruta B (testigos s > 1) domina las
fibras primo del estrato. Una descripción del
estrato como teorema necesita controlar esa
ruta — cuántos pares (p, s) con p·s ∈ capa
hay y con qué pesos — es decir, la estructura
multiplicativa de la capa gruesa, que es el
punto (i) en su forma más dura.

**(v) El error largo como teorema.** La
reescritura de §4 deja el signo entre fibras
apoyado en: estrato corto exacto (este doc) +
extremos (doc 132) + un error largo medido
o(Q_c) negativo en 4 geometrías. Convertir
ese error en teorema — Σ_{λ≥L} a(d)F(d) =
o(Q_c) con signo, uniformemente — es
exactamente el frente (NET-CUT″) restante;
este doc no lo toca, solo lo aísla.

*Goldbach fuerte sigue abierta. (EXT-NET) y
(NEG-δ), sin cambios; el signo entre fibras
sigue ABIERTO — este doc convierte el estrato
corto en contabilidad exacta verificada y
localiza su dependencia de la capa en las
rutas A y B, no decide ningún signo
asintótico. Scripts: `144_estrato_corto.py`
(descripción y verificaciones T1–T4);
salida: `salida_doc144.txt`. Los chequeos
cruzados entre niveles de §2 (igualdad exacta
de F_B dentro de un nivel; compensación
exacta Δ_A = −Δ_B entre (53, 2585) y
(53, 2745)) se verificaron en fracciones con
el mismo script en modo interactivo.*
