> **FE DE ERRATAS (auditoría de Lumina Chat, 2026-11-30).**
> La afirmación «L*(z) = 9 626 (r = 77) en todo z ≥ 48» excede su dominio:
> por (C2), un compuesto r = 77 con L = 9 626 exige z·77 ≤ 9 626, es decir
> z ≤ 125 (p. ej. en z = 127 ningún compuesto puede entrar con L = 9 626).
> La forma correcta en el régimen demostrado es **48 ≤ z ≤ 91 ⟹ L*(z) = 9 626**,
> y los umbrales de z = 26…47 tienen carácter de enumeración exhaustiva.
> El teorema principal (z ≤ 91 ∧ L < L*(z)) no se afecta. El resto del texto no se altera.

# Doc 148 — Caracterización de la capa:
# (H1) es teorema bajo el umbral exacto de
# primer compuesto (L*(53) = 9626, r = 77,
# decidido por (C4)) y (H2) es teorema
# bajo (H1) por convexidad de la parte
# prima; sin (H1), (H2) literal es falsa
# ya en (71, 9626)

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
frente (NET-CUT″). **Pieza:** el resto del
hueco (i) del 144 §5 tras el doc 147: las
hipótesis de régimen (H1) y (H2) del doc
145, allí condiciones del nivel, aquí
derivadas del predicado efectivo (T0) del
147 §1 o caracterizadas con umbral exacto.
**Etiquetas:** [T] demostrado; [M] medición
de este doc (siempre con generados =
chequeados declarados).

## 0. Veredicto por hipótesis

**(H1) (capa prima): TEOREMA en la región
caracterizada, con umbral exacto.** Desde
(T0): todo compuesto en capa exige
L > 125·77 = 9625 (si 5 ∤ r) o
L > 343·35 = 12005 (si 5 | r); luego
**L ≤ 9625 ⟹ (H1) a todo z [T]**, y
**z ≤ 25 ⟹ (H1) a todo L [T]**. Para cada
z el primer compuesto entra exactamente
en L*(z), siempre decidido por (C4), con
(C3) como portero en z: L*(z) = ∞ en
z ≤ 25; 37 376 (r = 299) en z = 26;
14 876 (r = 119) en z = 43; **9 626
(r = 77) en todo z ≥ 48**, el mínimo
global, alcanzado primero en z = 48 (§1,
[M] con fracciones exactas y verificado
contra la maquinaria en los umbrales).

**(H2) (intervalo primo): TEOREMA bajo
(H1).** La parte prima de la capa es
siempre un intervalo de primos permitidos
consecutivos — convexidad [T] desde (T0),
sin suponer (H1) (§2.1) —; bajo (H1) la
capa es su parte prima y (H2) es esa
convexidad. **Sin (H1), (H2) literal es
FALSA**: el contraejemplo mínimo de la
malla es (71, 9626), C = {17, 19, 77} con
el primo 23 (y todos los permitidos
mayores) fuera, entre min C y max C [M,
confirmado por la maquinaria]; otro
fuera de la serie: (79, 10000) (§2.3).
El mecanismo es (C1): un compuesto paga
λ(r) = cubo de su mayor primo (λ(77) =
11³ = 1331), un primo paga su propio
cubo (23³ = 12167 > L).

**Estado de (B-ID) (§3.3): en la región
z ≤ 91 ∧ L < L*(z), (B-ID) es [T] sin
ninguna hipótesis de nivel sin demostrar**
— (H1) vale por el umbral, (H2) por
convexidad, (H3)/(H4) por el doc 147.

## 1. (T1) (H1): el umbral exacto del primer compuesto

El predicado (T0) del 147, con la
reducción de visibilidad del §3.1 de este
doc ((C1) ⟺ λ(r) < L):

  r ∈ C(z, L) ⟺ r ∈ enum, r > 1,
  λ(r) < L, z·r ≤ L, L² < z³r²,
  Π_z(r) < 1/2, r·s₁(r)³ < L.

### 1.1 Dos regiones [T] sin cómputo

**(a) L ≤ 9625 ⟹ (H1) a todo z.** Sea r
compuesto libre de cuadrados sobre
primos ≥ 5. Si 5 ∤ r, el menor tal r es
7·11 = 77 y s₁(r) = 5: (C4) exige
L > r·s₁(r)³ ≥ 125·77 = 9625. Si 5 | r,
el menor es 5·7 = 35 y s₁(r) = 7: (C4)
exige L > 343·35 = 12005. En ambos casos
L ≤ 9625 excluye todo compuesto. ∎

**(b) z ≤ 25 ⟹ (H1) a todo L.** (C4)
exige L > 125r (s₁(r) ≥ 5 siempre) y la
banda (C2) exige L < r·z^{3/2} ≤ 125r
si z ≤ 25 (z^{3/2} ≤ 125). Contradicción
para todo compuesto. ∎ (El cómputo del
§C lo confirma: ningún z ∈ [7, 25]
admite ventana de compuesto alguna.)

### 1.2 El umbral por z [M, exacto]

Para cada z, un compuesto r solo puede
entrar en la ventana entera
[max(z·r, λ(r)+1, r·s₁(r)³+1), ⌊√(z³r²−1)⌋]
y solo si Π_z(r) < 1/2 (fracciones
exactas; Π_z no depende de L). L*(z) es
el borde inferior mínimo sobre los
compuestos con ventana no vacía
(script §C, z ∈ [7, 71] exhaustivo):

| z | L*(z) | r* | ligante |
|---|---|---|---|
| ≤ 25 | ∞ (sin compuestos) | — | — |
| 26 | 37 376 | 299 = 13·23 | (C4) |
| 31 | 23 376 | 187 = 11·17 | (C4) |
| 37, 41 | 17 876 | 143 = 11·13 | (C4) |
| 43 | 14 876 | 119 = 7·17 | (C4) |
| 47 | 11 376 | 91 = 7·13 | (C4) |
| ≥ 48 | **9 626** | **77 = 7·11** | (C4) |

**El término ligante es (C4) en los 46
valores de z con compuestos** — nunca la
banda ni la visibilidad —; lo que (C3)
decide es qué r está disponible a cada
z (Π_z(r) decrece con z: 77 pasa (C3)
recién en z ≥ 48, 119 en z = 43, 299 en
z = 26 con Π = 0,4993, justo bajo 1/2).
Verificación contra la maquinaria
(build_level) en los umbrales (§B):
C(53, 9625) = ∅ y C(53, 9626) = {77};
C(43, 14875) = ∅ y C(43, 14876) = {119};
12 niveles generados = chequeados,
0 discrepancias (también contra el
Frame del 147 en 5 niveles).

### 1.3 El criterio exacto a un nivel

(H1) vale en (z, L) ⟺ L no cae en la
ventana de ningún compuesto con
Π_z(r) < 1/2. En particular (H1) vale a
todo L < L*(z) y falla en L = L*(z)
(con r*(z) ∈ C); por encima de L*(z)
puede valer o no según las ventanas —
la región limpia y útil para la serie
es L < L*(z), y dentro de la malla del
147 (13 508 niveles) no hay **ningún**
compuesto con L < L*(z) (§D: 0
violaciones de la región).

## 2. (T2) (H2): convexidad de la parte prima

### 2.1 Teorema [T]: C ∩ allow es un intervalo

Sean p₁ < q < p₂ primos permitidos con
p₁, p₂ ∈ C. Entonces q ∈ C. Cláusula a
cláusula desde (T0) (q ≥ 7, pues q > p₁
≥ 5; en particular s₁(q) = 5, y también
s₁(p₂) = 5 pues p₂ > q ≥ 7):

- **(C1):** q³ < p₂³ < L — p₂ primo en
  capa es visible, y su visibilidad es
  λ(p₂) = p₂³ < L (147 (R2)). ✓
- **(C2):** u_r = log(L/r)/log z decrece
  en r: u_{p₁} > u_q > u_{p₂}, luego
  1 ≤ u_{p₂} < u_q < u_{p₁} < 3/2. ✓
- **(C3):** sobre primos,
  Π_z(p) = Π_full/(1 − 1/(p−1)) decrece
  estrictamente en p (el denominador
  crece); q > p₁ da Π_z(q) < Π_z(p₁)
  < 1/2. ✓
- **(C4):** p₂ ∈ C da 125·p₂ = p₂·s₁(p₂)³
  < L; q < p₂ da 125·q < L, y 125·q es
  q·s₁(q)³. ✓

∎ La parte prima de cualquier capa es
un intervalo de primos permitidos
consecutivos (posiblemente vacío o un
singleton). En la malla del 147: **0
fallos de convexidad en 13 508 niveles**
generados = chequeados (§D).

### 2.2 Corolario [T]: (H1) ⟹ (H2)

Bajo (H1), C = C ∩ allow y min C, max C
son primos; todo primo permitido entre
ellos tiene a min C y max C como primos
de capa a ambos lados, y §2.1 lo mete en
C. Eso es (H2). ∎ Con esto (H2) deja de
ser hipótesis del nivel en todo el
régimen de capa prima.

### 2.3 Sin (H1), (H2) literal es falsa [M]

La convexidad no salva el enunciado
literal cuando la capa tiene compuestos:
un compuesto puede sentarse sobre los
primos ausentes. El mecanismo es (C1)
asimétrica: el compuesto 77 es visible
con λ(77) = 11³ = 1331, mientras el
primo 23 paga λ(23) = 23³ = 12167.

**Contraejemplo mínimo de la malla:**
(71, 9626) — el mismo nivel donde entra
el primer compuesto — con
C = {17, 19, 77} (confirmado por
build_level, §B): los primos permitidos
23, 29, …, 67 caen estrictamente entre
min C = 17 y max C = 77 y ninguno está
en C. En la malla hay 349 niveles con
fallo literal de (H2), todos con
compuestos en capa; el mínimo por
(L, z) es este.

**Segundo contraejemplo, fuera de la
serie** (§E, verificación elemento a
elemento exacta): (79, 10000): los
únicos elementos de enum bajo 17 son
{5, 7, 11, 13}, todos fuera por la
banda; 17 ∈ C (minλ = 4913), 19 ∈ C
(6859), 77 ∈ C (minλ = 1331), y
23 ∉ C (minλ = 12167 ≥ L). Luego
min C = 17 < 23 < 77 ≤ max C con
23 ∉ C.

Consecuencia para la serie: (H2) solo
debe enunciarse bajo (H1) — que es como
el doc 145 la usa — y fuera del régimen
primo el objeto correcto es la
convexidad de §2.1, no (H2).

## 3. (T3) Síntesis: la capa sin layer_records

### 3.1 Lema [T]: λ es monótona bajo divisibilidad

Si r | d entonces λ(r) ≤ λ(d). En
efecto: el término de λ(r) que lo realiza
es o el producto r (y λ(d) ≥ d > r si
d ≠ r) o un término posicional
x_m²·P_m con m impar sobre la lista
decreciente de r. En la lista de d, el
prefijo que termina en x_m tiene
posición m + t (t = primos insertados
sobre x_m, todos > x_m). Si m + t es
impar, el término x_m²·P′ con P′ ≥ P_m
lo domina. Si m + t es par (t ≥ 1), el
término de la posición impar anterior,
con primo y > x_m y prefijo P′/x_m
≥ P_m·(insertados)/x_m, da
y²·P′/x_m > x_m²·P_m: si y es insertado,
y³ > x_m³; si y es el primo de r sobre
x_m, el factor insertado en el prefijo
excede x_m y el cuadrado de y excede
x_m². ∎

Consecuencias: min{λ(d) : r | d} = λ(r),
y la visibilidad (C1) de (T0) se reduce
a **λ(r) < L** — la forma usada en §1.
Cómputo (§A): 0 violaciones en
177 147 + 1 594 323 + 14 348 907 pares
(r, d) con r | d (z = 43, 53, 61,
exhaustivo) y en 20 000 pares muestrales
en z = 71.

### 3.2 La caracterización

Con §3.1, la capa queda descrita por
cinco condiciones explícitas en
(r, z, L), sin pasar por layer_records:

  C(z, L) = {r ∈ enum_z : r > 1,
    λ(r) < L, z·r ≤ L, L² < z³r²,
    Π_z(r) < 1/2, r·s₁(r)³ < L},

con Π_z(r) = ∏_{s ∈ allow, s ∤ r}
(s−2)/(s−1) (fracción exacta) y s₁(r)
el menor primo permitido que no divide
a r. La parte prima es el intervalo de
§2.1: sobre primos, (C3) es un umbral
p ≥ p_Π(z) (Π_z(p) estrictamente
decreciente en p; p. ej. p_Π(53) = 5,
pues Π_53(5) = 0,4903 < 1/2) y las demás
condiciones son cotas explícitas
p³ < L, L/z^{3/2} < p ≤ L/z,
p·s₁(p)³ < L. La parte compuesta es
exactamente la unión de las ventanas
de §1.2, vacía si L < L*(z).

Verificación de la caracterización
contra la maquinaria (§B + §D): capa
rápida idéntica a build_level en 12/12
niveles nombrados (incluidos los
umbrales 9625/9626 y 14875/14876 y el
contraejemplo (71, 10000)) e idéntica
al Frame del 147 en 5/5; barrido de la
malla completa del 147 por ventanas:
13 508 niveles generados = chequeados,
10 808 con capa no vacía, 7 783 solo de
primos (el mismo conteo del 147),
3 025 con compuestos, 0 fallos de
convexidad, 0 compuestos bajo L*(z);
primer compuesto en la malla: 9630 en
z = 53 (la malla pasa de 5 en 5 sobre
4000; el umbral exacto 9626 se verificó
directo contra la maquinaria), 9626 en
z = 61 y 71, ninguno en z = 43 (la
malla llega a 12 000 < L*(43) = 14876).

### 3.3 Estado final de (B-ID), hipótesis por hipótesis

- **(H1):** caracterizada — [T] si
  z ≤ 25, o L ≤ 9625, o en general
  L < L*(z) (§1); fuera, condición
  genuina del nivel, y allí (B-ID) ya
  es falsa por la frontera del 145 §4.
- **(H2):** [T] bajo (H1) (§2.2); el
  enunciado sin (H1) es falso y se
  sustituye por la convexidad [T] de
  la parte prima (§2.1).
- **(H3):** [T] donde (B-ID) tiene
  contenido (|C| ≥ 2, z ≤ 91) — doc
  147; fuera queda (H3-LEM), ventana
  W2 no exhibida (z > (q⁺)²).
- **(H4):** [T] para z ≤ 91 — doc 147;
  fuera queda (H4-LEM), lista finita
  de ventanas por z.

**(B-ID) final.** Sea (z, L) con
z ≤ 91 y L < L*(z) (en particular
cualquier nivel de la serie con
L ≤ 9625). Entonces la capa es prima,
y para todo p, p′ ∈ C: B(p) = B(p′)
como conjuntos y F_B(p) = F_B(p′) un
mismo racional exacto — **[T] sin
hipótesis de nivel sin demostrar**:
(H1) por §1, (H2) por §2.2, (H3) y
(H4) por el doc 147, y la condición de
estrato p³ < L sale de (T0) (147 (R2)).
El hueco (i) del 144 §5 — la capa como
dato — queda cerrado en el régimen de
la serie: la capa ya no se obtiene de
layer_records, se caracteriza (§3.2).

Lo que sigue abierto, sin cambios:
z > 91 ((H3-LEM)/(H4-LEM)), el régimen
grueso (ruta B por testigos, hueco
(iv) del 144), la uniformidad en L
(hueco (iii)) y el error largo (hueco
(v)). Nada de esto toca lo demostrado
aquí: son fronteras declaradas, no
dependencias ocultas.

*Goldbach fuerte sigue abierta.
(EXT-NET) y (NEG-δ), sin cambios; el
signo entre fibras sigue ABIERTO. Este
doc cierra la caracterización de la
capa en el régimen de la serie: (H1)
con umbral exacto y (H2) derivada, y
(B-ID) queda [T] sin hipótesis de
nivel en z ≤ 91 ∧ L < L*(z). Script:
`148_caracterizacion_capa.py`; salidas:
`salida_doc148_validacion.txt`,
`salida_doc148_umbrales.txt`,
`salida_doc148_malla.txt`,
`salida_doc148_z79.txt`.*
