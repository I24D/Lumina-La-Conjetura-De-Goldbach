> **PRECISIÓN SOBRE λ (doc 146, 2026-11-29;
> auditoría de λ pedida por Lumina Chat).**
> λ NO es multiplicativa: con la definición
> efectiva `lam_of_pf`, λ(3) = 27,
> λ(6) = 27 y λ(15) = 125, mientras la
> multiplicatividad predeciría
> λ(2)λ(3) = 216 y λ(3)λ(5) = 3 375.
> Ningún paso de este doc ni ningún script
> de la serie (142–145) usa
> multiplicatividad de λ: todo λ se calcula
> con la definición efectiva (posicional,
> doc 113) sobre la lista de primos ya
> fusionada. En particular, la
> descomposición del paso 2 de §2,
> λ(r′p) = max(A(r′), 𝟙[j par]·p³Λ,
> p·D(r′)), **se sigue de la definición
> posicional** dada la colocación de p
> entre los bloques grande y pequeño de r′
> (garantizada por (H2) y la admisibilidad):
> es [T], no una identidad solo medida — el
> doc 146 escribe la derivación y la
> reverifica exhaustivamente como identidad
> pura de λ (53 248 pares, 0 fallos). Por
> tanto (B-ID) permanece [T] condicional a
> (H1)–(H4), sin ninguna hipótesis
> adicional sobre λ. El texto original no
> se altera.

# Doc 145 — La identidad de conjuntos B:
# (B-ID) demostrada desde las definiciones
# bajo (H1)–(H4), contrastada en 17 niveles
# de capa prima fina, y su frontera exacta
# (estrato y capa gruesa)

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
frente (NET-CUT″), marco único d″ (138 §4).
**Pieza:** el hueco (ii) del doc 144 §5: la
identidad de conjuntos de ruta B entre primos
de capa, allí solo medida [M].
**Naturaleza:** demostración desde las
definiciones del marco (144 §1, λ del doc
113) + contraste en fracciones exactas en
17 niveles de capa prima fina y 3 niveles
de capa gruesa o vacía. **Etiquetas:** [T]
demostrado; [T-cond] demostrado bajo
hipótesis explícitas verificadas nivel a
nivel; [M] medición de este doc.

## 0. Veredicto

**(B-ID) es [T] condicional a cuatro
hipótesis explícitas (H1)–(H4) sobre el
nivel, y las cuatro se verifican en los 17
niveles de capa prima fina contrastados**
(14 de ellos con ≥ 2 primos de capa: 33
primos de capa en total, conjuntos B
iguales elemento a elemento y F_B un mismo
racional exacto en todos). La demostración
(§2) usa solo las definiciones del 144 §1 y
la fórmula de λ del doc 113; no queda
ningún lema sin nombre. Lo que separa a
(B-ID) de un teorema incondicional del
marco no es un paso de esta prueba: es que
(H3) y (H4) son propiedades del nivel que
hoy se verifican nivel a nivel, no
consecuencias demostradas de la definición
de la capa (el hueco (i) del 144 §5). En
toda la malla explorada ocurre además una
regularidad medida [M]: **siempre que la
capa es prima fina, (H3) y (H4) valen y
todo primo de capa está en el estrato** —
la ventana donde (B-ID) podría fallar con
capa fina (capa fina + (H3) o (H4) falsa)
no apareció en ningún nivel escaneado;
al crecer L la capa se vacía o se engrosa
antes de que eso ocurra (§4).

**Frontera (§4):** fuera del estrato la
identidad muere por el término p³ de la
rama j = 0 — la hipótesis p³ < L se usa en
exactamente un paso de la prueba, y el
contraejemplo condicional es explícito
(r′ = 5) — pero el marco no realiza el
caso: en la malla escaneada ningún primo
de capa tiene p³ ≥ L. En capa gruesa la
identidad muere sin resto: hay niveles con
B(7) y B(11) **disjuntos** con el mismo
cardinal (2 046 + 2 046, intersección 0).

## 1. (T1) Enunciado exacto e hipótesis

Marco del nivel (z, L) como en el 144 §1:
enum (libres de cuadrados sobre los primos
permitidos 5 ≤ q < z), capa C (conductores
de los `layer_records`), y para p primo la
ruta B de su fibra,

  B(p) := {r′ ∈ enum : r′ > 1, p ∤ r′,
    r′ ∉ C, λ(r′p) ≥ L, ningún divisor de
    r′ está en C, y ∃ s | r′ con p·s ∈ C},

con F_B(p) := Σ_{r′ ∈ B(p)} 1/φ(r′).

**(B-ID).** Si el nivel satisface (H1)–(H4)
y p, p′ ∈ C con p³ < L y p′³ < L, entonces
B(p) = B(p′) como conjuntos, y por tanto
F_B(p) = F_B(p′), un mismo racional exacto.

**(H1) Capa prima:** todo elemento de C es
primo. (La «capa prima fina» de los docs
143/144 es (H1) con |C| pequeño.)

**(H2) Intervalo primo:** ningún primo
permitido fuera de C cae estrictamente
entre min C y max C; es decir, todo primo
permitido q ∉ C cumple q < min C o
q > max C.

**(H3) Techo cúbico:** si q⁺ es el menor
primo permitido > max C, entonces
(q⁺)³ ≥ L.

**(H4) Sin estraddle pequeño:** para todo
r′ ∈ enum, r′ > 1, con todos sus primos
< min C, el número D(r′) de §2 (definido
solo desde r′) no cae en el intervalo
[L/max C, L/min C).

**Qué entra dónde, y el papel de L.** (H1)
se usa solo en el paso 1 (colapso del
testigo). (H2) solo en el paso 2 (la lista
fusionada de r′p tiene la misma forma para
todo p ∈ C). (H3) solo en el paso 3 (rama
j ≥ 1). La hipótesis de estrato p³ < L y
(H4) solo en el paso 4 (rama j = 0). **L no
entra solo vía p³ < L:** entra también en
la selección λ(r′p) ≥ L misma y en (H3) y
(H4); lo que la prueba muestra es que, bajo
(H1)–(H4), la dependencia en p de esa
selección se cancela exactamente. Las
hipótesis mínimas sobre la capa son (H1) y
(H2): sin (H1) el testigo no colapsa (§4,
capa gruesa) y sin (H2) la posición de p en
la lista de r′p depende de p.

## 2. (T2) Demostración

**Paso 1 (colapso del testigo; usa (H1)).**
Si p·s ∈ C con s | r′ (s ≥ 1 entero) y C
consta de primos, p·s es primo, luego
s = 1 y p ∈ C. Consecuencias: (a) si
p ∉ C, B(p) = ∅ (la ruta B exige un
divisor de capa de r′p que use a p, y los
divisores de r′p son los de r′ y los p·s);
(b) si p ∈ C, la condición de testigo es
automática (s = 1); (c) «ningún divisor de
r′ en C» equivale a «ningún primo q ∈ C
divide a r′» (un divisor en C es un primo
de C que divide a r′; y tal primo es él
mismo un divisor); (d) bajo (c), las
condiciones p ∤ r′ y r′ ∉ C son redundantes
(p ∈ C no divide a r′; r′ ∈ C se dividiría
a sí mismo). Por tanto, para p ∈ C:

  B(p) = {r′ ∈ enum : r′ > 1, ∀ q ∈ C :
          q ∤ r′, λ(r′p) ≥ L}.

El conjunto de r′ admisibles ya no depende
de p; solo depende la selección por λ.

**Paso 2 (descomposición de λ; usa (H2)).**
Sea r′ admisible, con primos decrecientes
divididos en **grandes** ℓ₁ > … > ℓ_j
(los > max C) y **pequeños** s₁ > … > s_t
(los < min C). La división es exhaustiva:
ningún primo de r′ está en C (admisible) y
ninguno cae en [min C, max C] ∖ C por
(H2). Como min C ≤ p ≤ max C, la lista
decreciente de r′p es, para todo p ∈ C,

  ℓ₁, …, ℓ_j, p, s₁, …, s_t.

Aplicando la definición de λ (doc 113:
máx sobre posiciones impares m de
x_m²·(x₁···x_m), y el producto total) a
esta lista, los términos se agrupan en
tres familias que no se mezclan:

  λ(r′p) = max( A(r′), 𝟙[j par]·p³Λ,
                p·D(r′) ),

donde Λ = ℓ₁···ℓ_j (1 si j = 0),
A(r′) = máx sobre i ≤ j impar de
ℓ_i²(ℓ₁···ℓ_i) (0 si j = 0), y
D(r′) = max( r′, máx sobre h con
j+1+h impar de s_h²·Λ·(s₁···s_h) ).
En efecto: las posiciones i ≤ j dan los
términos de A; la posición j+1 (el propio
p) da p²·(Λp) = p³Λ y cuenta solo si j+1
es impar, i.e. j par; las posiciones
j+1+h dan s_h²·Λ·p·(s₁···s_h) = p·(…), y
el producto total es Λ·p·(s₁···s_t) =
p·r′, absorbido en D vía el término r′.
A, D, Λ y j dependen solo de r′ (j es el
nº de primos de r′ mayores que max C, el
mismo para todo p ∈ C por (H2)). — Esta
identidad se verificó además por cómputo
sobre todo r′ admisible y todo p ∈ C en
cada nivel del §3 (≈ 1,2·10⁵ chequeos,
0 fallos).

**Paso 3 (rama j ≥ 1; usa (H3)).** Si
j ≥ 1, A(r′) ≥ ℓ₁³ (el término i = 1), y
ℓ₁ ≥ q⁺, luego A(r′) ≥ (q⁺)³ ≥ L por
(H3). Así λ(r′p) ≥ L para todo p ∈ C:
todo r′ admisible con un primo grande
está en B(p) para todo p ∈ C a la vez.

**Paso 4 (rama j = 0; usa p³ < L y (H4)).**
Si j = 0, la fórmula del paso 2 se reduce
a λ(r′p) = max(p³, p·D(r′)) (Λ = 1, j par,
A = 0). Como p³ < L, la selección es
λ(r′p) ≥ L ⟺ D(r′) ≥ L/p. Al variar
p ∈ C, L/p recorre valores en
[L/max C, L/min C], y el valor de verdad
de D ≥ L/p solo puede cambiar si
D(r′) ∈ [L/max C, L/min C) — exactamente
lo que (H4) excluye para todo r′ pequeño
(los de esta rama son pequeños por
definición: j = 0 y (H2)). Luego la
selección coincide para todo p ∈ C con
p³ < L.

De los pasos 3 y 4, B(p) es el mismo
conjunto para todo p ∈ C del estrato, y
F_B(p) = Σ_{r′ ∈ B(p)} 1/φ(r′) es el
mismo racional. ∎

**Observación.** La prueba no usa el
tamaño de C ni que sus primos sean
pequeños en ningún sentido absoluto: usa
(H1)–(H4). En particular (B-ID) vale
también con un solo primo de capa
(trivialmente) y con capas como {11, 13,
17} o {17, 19}, que el §3 contrasta.

## 3. (T3) Contraste computacional

En cada nivel: capa clasificada, (H1)–(H4)
verificadas por inspección directa del
nivel, B(p) calculado por la definición
directa (testigo p·s ∈ C exigido en cada
r′) para **todo** primo de capa —
generados = chequeados en cada fila — y
comparado como conjunto. Los 6 niveles del
doc 144 (salvo el grande, grueso) más 2
marcos nuevos pedidos ((43, 2500) y
(61, 2745), con capas {11, 13} y
{7, 11, 13}) y 9 niveles adicionales de la
exploración de frontera del §4. En todos:
testigos de ruta B exclusivamente s = 1
para p ∈ C, y B(p) = ∅ para los primos
fuera de capa chequeados (5 y 7 cuando
∉ C), como manda el paso 1.

| (z, L) | capa | primos gen. = cheq. | |B| | F_B común (exacto) |
|---|---|---|---|---|
| (53, 1500) | {7, 11} | 2 | 2 046 | 3847968850357/6180270243840 ≈ 0,622621 |
| (53, 1800) | {5, 7, 11} | 3 | 1 023 | 3847968850357/7725337804800 ≈ 0,498097 |
| (53, 2000) | {7, 11} | 2 | 2 046 | 3847968850357/6180270243840 ≈ 0,622621 |
| (53, 2200) | {7, 11, 13} | 3 | 1 022 | 246476207689/515022520320 ≈ 0,478574 |
| (53, 2585) | {7, 11, 13} | 3 | 1 022 | 246476207689/515022520320 ≈ 0,478574 |
| (53, 2745) | {11, 13} | 2 | 2 045 | 264869869129/441447874560 ≈ 0,600003 |
| (53, 2922) | {11, 13} | 2 | 2 045 | 264869869129/441447874560 ≈ 0,600003 |
| (53, 3122) | {11, 13} | 2 | 2 045 | 264869869129/441447874560 ≈ 0,600003 |
| (53, 4000) | {11, 13} | 2 | 2 045 | 264869869129/441447874560 ≈ 0,600003 |
| (53, 6000) | {17} | 1 | 4 091 | 199203244901/300987187200 ≈ 0,661833 |
| (53, 7000) | {19} | 1 | 4 090 | 164329226263/267544166400 ≈ 0,614213 |
| (43, 2500) | {11, 13} | 2 | 509 | 2686490467/5255331840 ≈ 0,511193 |
| (61, 2745) | {7, 11, 13} | 3 | 4 094 | 29041050901307/53562342113280 ≈ 0,542192 |
| (61, 3450) | {11, 13} | 2 | 8 189 | 30953991691067/45910578954240 ≈ 0,674224 |
| (61, 5000) | {11, 13, 17} | 3 | 4 093 | 1581705441931/2869411184640 ≈ 0,551230 |
| (61, 7000) | {17, 19} | 2 | 8 187 | 83159646889/133772083200 ≈ 0,621652 |
| (61, 9000) | {19} | 1 | 16 378 | 1493977247033/2140353331200 ≈ 0,698005 |

**Totales:** 17 niveles de capa prima
fina, 36 pares (nivel, primo de capa)
generados = chequeados, **0 contraejemplos**:
en los 14 niveles con ≥ 2 primos los
conjuntos B son idénticos elemento a
elemento y F_B coincide en fracciones
exactas; en los 3 niveles de un solo primo
la identidad es trivial pero (H1)–(H4) y
el colapso del testigo se verifican igual.
(H4) se chequeó enumerando todo r′ pequeño
de cada nivel (de 0 a 31 según el nivel):
ningún D(r′) en el intervalo prohibido.
La identidad de descomposición del paso 2
se verificó en ≈ 1,2·10⁵ pares
(r′ admisible, p ∈ C), 0 fallos.

**Regularidad observada [M].** Las capas
finas «escalan» con L ({7, 11} → {7, 11,
13} → {11, 13} → {17} → {19} en z = 53;
{11, 13, 17}, {17, 19} en z = 61) y en
ningún nivel de la malla (z ∈ {43, 53, 61,
71}, L de 100 a 83 639 098 en los valores
escaneados) un primo de capa quedó fuera
del estrato ni falló (H3) o (H4) con capa
fina. Convertir esta regularidad en
teorema es el hueco (i) del 144 §5 (la
capa como dato), no un paso de §2.

## 4. (T4) Frontera

**(a) p ∈ C con p³ ≥ L (fuera del
estrato).** En la prueba, p³ < L se usa en
un único sitio: la rama j = 0 del paso 4,
donde λ(r′p) = max(p³, p·D(r′)). Si
p³ ≥ L, **todo** r′ admisible pequeño
entra en B(p) por el término p³, mientras
que para p′ ∈ C en estrato la entrada de
un r′ pequeño exige D(r′) ≥ L/p′. El
contraejemplo condicional es explícito:
si 5 ∉ C (i.e. min C > 5) y p′ ∈ C está en
el estrato, entonces r′ = 5 es admisible
con D(5) = 5, y max(p′³, 5p′) < L (p′³ < L
por estrato y 5p′ < p′³ para p′ ≥ 3),
luego 5 ∉ B(p′); pero 5 ∈ B(p) en cuanto
p³ ≥ L. Es decir, sin la hipótesis de
estrato (B-ID) es falsa ya en la rama
j = 0. **El marco, sin embargo, no realiza
el caso:** en la malla escaneada (z ∈
{43, 53, 61, 71}; L ∈ {100, …, 700} paso
grueso, {900, …, 4000}, {5000, …, 20000},
y los niveles de la serie) la capa es
vacía a L pequeño y, cuando un primo entra
en la capa, ya cumple p³ < L (p. ej. en
z = 53 el 13 entra en la capa exactamente
en L = 2200 > 2197 = 13³, y el 11 nunca
está en capa con L ≤ 1331 = 11³). Queda
como regularidad medida, pendiente del
hueco (i): si la definición de la capa
implica p³ < L para sus primos, la
hipótesis de estrato de (B-ID) es
redundante dentro del marco; la prueba de
§2 no lo necesita saber.

**(b) Capa gruesa.** Sin (H1) el paso 1 no
colapsa: el testigo p·s ∈ C con s > 1 es
posible, B(p) pasa a depender de la
estructura multiplicativa de C alrededor
de p (qué productos p·s caen en C), y
ninguna identidad de conjuntos sobrevive.
Mediciones (testigos todos con s > 1;
ningún primo del estrato pertenece a C):

- (53, 53⁵//5), |C| = 197 (el nivel grande
  del 143/144): |B(7)| = 288, |B(11)| = 360,
  |B(13)| = 392, con |B(7) Δ B(11)| = 76 y
  |B(11) Δ B(13)| = 120 — solape parcial,
  F_B distintos (0,000120 / 0,000351 /
  0,000517): la identidad muere ya en el
  cardinal.
- (53, 10000), C = {un compuesto}:
  |B(7)| = |B(11)| = 2 046 pero
  **B(7) ∩ B(11) = ∅** (|Δ| = 4 092) y
  F_B = 0,062262 ≠ 0,103770 — el cardinal
  coincide y los conjuntos son disjuntos:
  la forma más fuerte de muerte de (B-ID).
- (53, 20000), |C| = 5 compuestos:
  |B(11)| = |B(13)| = 1 276 con
  intersección de solo 254 (|Δ| = 2 044),
  F_B = 0,088426 ≠ 0,096402.

¿Qué forma podría tomar (B-ID) en capa
gruesa? Ninguna de conjuntos: B(p) queda
determinado por los pares (p, s) con
p·s ∈ C, un dato de la factorización de
C, distinto para cada p. Lo más que el
marco sugiere es una contabilidad por
testigos (sumar sobre s con pesos), que es
el hueco (iv) del 144 §5 (controlar la
ruta B gruesa), no una identidad. Se
declara: **(B-ID) es un fenómeno de capa
prima fina; en capa gruesa no tiene
análogo de conjuntos [M en 3 niveles].**

*Goldbach fuerte sigue abierta. (EXT-NET)
y (NEG-δ), sin cambios; el signo entre
fibras sigue ABIERTO. Este doc cierra el
hueco (ii) del 144 §5 en el régimen de
capa prima fina: la igualdad de conjuntos
B y de F_B entre primos de capa del
estrato es ahora [T] bajo (H1)–(H4),
verificadas en 17 niveles; quedan del
§5 del 144: (i) la capa como dato —
del que (H3), (H4) y la regularidad
«primo de capa ⇒ estrato» deberían salir
—, (iii) uniformidad en L, (iv) la ruta B
gruesa, (v) el error largo. Script:
`145_identidad_B.py`; salidas:
`salida_doc145_main.txt`,
`salida_doc145_bound.txt`,
`salida_doc145_hunt.txt`,
`salida_doc145_scan.txt`,
`salida_doc145_gruesa.txt`.*
