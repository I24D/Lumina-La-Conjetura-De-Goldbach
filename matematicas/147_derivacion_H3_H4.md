# Doc 147 — (H3) y (H4) desde la construcción
# efectiva de la capa: (H4) es teorema para
# z ≤ 91; (H3) es teorema donde (B-ID) tiene
# contenido (|C| ≥ 2, z ≤ 91) y su único
# fallo real es la ventana (1331, 1375]
# con C = {7}

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
frente (NET-CUT″). **Pieza:** el hueco (i) del
144 §5 en la parte que el doc 145 dejó
nombrada: (H3) y (H4) se verificaban nivel a
nivel; aquí se derivan de la definición
efectiva de la capa (T0). Prioridad (H4)
primero, por fijación de la auditoría de
Lumina Chat al 145. **Etiquetas:** [T]
demostrado; [T-cond] bajo hipótesis
explícita; [M] medición de este doc.

## 0. Veredicto por hipótesis

**(H4): DERIVADA [T] para todo nivel con
z ≤ 91** — en particular en todo el marco
escaneado de la serie (z ≤ 71). La prueba
(§2) usa solo dos bordes de banda de (T0)
y un hueco aritmético en los valores de
D(r′): el intervalo prohibido vive dentro
de [z, z^{3/2}), los D de ω = 1 caen bajo
z y los de ω ≥ 2 saltan a ≥ 875 > z^{3/2}.
Para z ≥ 92 queda el lema mínimo
(H4-LEM) (§2.3), una lista finita de
ventanas de L excluidas. Márgenes medidos
en los 17 niveles del 145 [M]: los D(r′)
quedan a factor ≥ 21,7 del borde inferior
y ≥ 1,85 del superior — el lema general
es plausible y en el marco ni se necesita.

**(H3): DERIVADA [T] donde (B-ID) tiene
contenido: (H1) ∧ |C| ≥ 2 ∧ z ≤ 91.** Fuera
de ahí, (H3) es **falsa en general** y el
contraejemplo es real y exacto [M]: en
z ∈ {43, 53, 61, 71}, para cada
L ∈ (11³, 11·125] = (1331, 1375] la capa
es C = {7}, q⁺ = 11 y 11³ = 1331 < L —
176 niveles, todos con |C| = 1, donde
(B-ID) es vacua. El mecanismo es (C4): el
11 queda fuera solo porque 11·125 ≥ L.
El lema mínimo que falta en general es
(H3-LEM) (§3.2); su segunda ventana
(banda, z > (q⁺)²) vive fuera del marco
computable (|enum| ≥ 2³⁰). Caza densa
[M]: 13 508 niveles generados =
chequeados, 7 783 con capa prima fina no
vacía, **0 fallos de (H3) con |C| ≥ 2 y
0 fallos de (H4)**.

**Bono [T]: la hipótesis de estrato de
(B-ID) es redundante** — todo primo de
capa cumple p³ < L desde (T0) (§1.2);
0 excepciones en la caza.

**Estado de (B-ID) (§4): en el régimen de
la serie (z ≤ 71), (B-ID) es [T] bajo
(H1)(H2) solas.** (H3) y (H4) dejan de
ser hipótesis del nivel.

## 1. (T0) La definición efectiva de la capa

### 1.1 El predicado, tal como lo implementa la cadena

La capa sale de `layer_records` (123b) ←
`band_instances` (120a) ← `Level110`
(110/117b) ← primitivas del 109, siempre
con A = 3, excl = (). Fijado el nivel
(z, L): allow = {p primo : 5 ≤ p < z}
(2 excluido siempre; 3 excluido por 3 | A);
enum = libres de cuadrados sobre allow;
λ la posicional del doc 113. Entonces

  r ∈ C(z, L) ⟺
  (C0) r ∈ enum, r > 1;
  (C1) r es visible: algún d ∈ V lo divide,
       con V = {d ∈ enum : d < L,
       in_Vplus(pf(d), L)};
  (C2) 1 ≤ u_r < 3/2, u_r = log(L/r)/log z
       — i.e. L/z^{3/2} < r ≤ L/z;
  (C3) Π(r) < 1/2, con Π(r) =
       ∏_{s ∈ allow, s ∤ r} (1 − 1/(s−1));
  (C4) |V̂^(r)| ≠ 1, con V̂^(r) = {d′ ∈ enum :
       (d′, r) = 1, r·λ(d′) < L}.

Todo lo demás se deriva de (C0)–(C4), no
de la intuición sobre la capa. Las
condiciones (C2) y (C3) se computan en
float en la maquinaria; este doc las lee
como desigualdades de reales y valida el
predicado resultante contra la maquinaria
misma: **conjuntos de capa idénticos en
24/24 niveles** (los 17 del 145, la
ventana de §3, (53, 10000) y (53, 20000)
de capa gruesa) [M, script §A].

### 1.2 Dos reducciones exactas [T]

**(R1) V = {d ∈ enum : λ(d) < L}.**
in_Vplus(pf, L) exige el primer primo < L
y cada término de posición impar
p_m²·(p_1···p_m) < L; λ(d) es el máximo de
esos términos y del producto total d, y
la lista de V exige además d < L. Luego
d ∈ V ⟺ λ(d) < L. ∎ (Verificado [M]
contra `lv.Vset` en 3 niveles.)

**(R2) min{λ(d) : p | d} = p³, y el lema
de (C4).** Si p | d, el término de
posición 1 de λ(d) es (p_1)³ con p_1 el
mayor primo de d, luego λ(d) ≥ p_1³ ≥ p³,
con igualdad en d = p. Por (R1):
**p visible ⟺ p³ < L**, y como (C1) es
necesaria, **todo primo de capa cumple
p³ < L [T]** — la hipótesis de estrato
de (B-ID) es redundante dentro del
marco. (La caza de §3.3 lo confirma:
0 primos de capa fuera del estrato en
7 783 niveles finos.) Para (C4): d′ = 1
siempre está en V̂^(r) (r < L por (C2)),
así que |V̂^(r)| ≠ 1 ⟺ existe d′ > 1
coprimo con r y r·λ(d′) < L. El mínimo
de λ(d′) sobre esos d′ es s₁(r)³, con
s₁(r) = min{s ∈ allow : s ∤ r}: todo
primo de d′ es ≥ s₁(r), el mayor p_1
cumple λ(d′) ≥ p_1³ ≥ s₁(r)³, y d′ = s₁
lo alcanza. Luego

  (C4) ⟺ r·s₁(r)³ < L. ∎

(Verificado [M] contra `Shat_of` por
fuerza bruta: acuerdo en todo r visible
de 3 niveles, 26/26.)

## 2. (T1) (H4): derivada para z ≤ 91

(H4) habla de r′ ∈ enum, r′ > 1, con
todos sus primos < min C, y de
D(r′) = max(r′, máx_{h par} s_h²·(s_1···s_h))
sobre la lista decreciente de r′ (el D
del paso 2 del 145 con j = 0, Λ = 1).
El intervalo prohibido es
I = [L/max C, L/min C).

### 2.1 La prueba [T]

**Paso 1: I ⊆ [z, z^{3/2}).** El borde
inferior: L/max C ≥ z ⟺ max C·z ≤ L
⟺ u_{max C} ≥ 1, que es (C2) para
max C ∈ C. El superior: L/min C < z^{3/2}
⟺ L < min C·z^{3/2} ⟺ u_{min C} < 3/2,
que es (C2) para min C ∈ C. ∎

**Paso 2: los D de ω = 1 caen por
debajo.** Si r′ = s primo, no hay h par
≥ 2 y D(r′) = s < z (s ∈ allow). Por el
paso 1, D(r′) < z ≤ L/max C: fuera de I,
por debajo. ∎

**Paso 3: los D de ω ≥ 2 saltan por
encima.** Si ω(r′) ≥ 2, el término h = 2
existe en la definición de D:
D(r′) ≥ s_1·s_2³ con s_1 > s_2 ≥ 5 los
dos mayores primos de r′, luego
D(r′) ≥ 7·5³ = 875. Si z ≤ 91,
z^{3/2} ≤ 868,1 < 875, y por el paso 1
D(r′) > z^{3/2} > L/min C: fuera de I,
por encima. ∎

De los pasos 1–3: **ningún D(r′) cae en
I; (H4) vale para todo nivel con
z ≤ 91**, sin mirar L ni la forma de C
(solo se usan los dos bordes (C2) de los
primos extremos). El caso |C| = 1 queda
subsumido (I es vacío y la prueba ni lo
necesita). ∎

### 2.2 Márgenes medidos [M]

En los 17 niveles del doc 145 (script
§D): el mayor D por debajo del intervalo
queda a factor ≥ 21,67 del borde inferior
(peor caso (53, 7000)) y el menor D por
encima a factor ≥ 1,847 del superior
(peor caso (61, 9000): D = 875 de r′ = 35
frente a L/min C = 9000/19 ≈ 473,7). En
los 17 niveles, **ningún valor D cae en
[z, z^{3/2})** — el hueco de la prueba es
el hueco real. Los márgenes no son
asintóticos (si L creciera con min C
fijo, el borde superior se acercaría a
875), pero la capa no hace eso: al crecer
L los primos extremos se mueven (doc 145
§3). La prueba de §2.1 no usa márgenes:
usa que el hueco [z^{3/2}, 875) no
contiene ningún D posible.

### 2.3 El lema mínimo para z general

Para z ≥ 92, z^{3/2} > 875 y los valores
D = 875 (r′ = 35), 1375 (55), 1625 (65),
3773 (77), … pueden entrar en
[z, z^{3/2}). Álgebra directa: para un
r′ con D(r′) ∈ [z, z^{3/2}),
D(r′) ∈ I ⟺ D·min C < L ≤ D·max C.
Luego, dados los pasos 1–2 (válidos para
todo z) y el paso 3 para D ≥ z^{3/2}:

**(H4-LEM)** Para todo r′ pequeño con
D(r′) ∈ [z, z^{3/2}): L ∉ (D(r′)·min C,
D(r′)·max C].

**(H4) ⟺ (H4-LEM) bajo (T0)** [T], y
(H4-LEM) es vacuo para z ≤ 91 [T, §2.1].
El conjunto de r′ peligrosos es finito
y computable por z; (H4-LEM) es la
forma exacta de lo que faltaría fuera
del marco de la serie.

## 3. (T2) (H3): derivada donde importa;
## su fallo real es una ventana con |C| = 1

Sea q⁺ el menor primo permitido > max C
(bajo (H1), max C es primo). Supongamos
(q⁺)³ < L — si no, (H3) es trivial — y
veamos qué cláusulas de (T0) cumple q⁺.

### 3.1 Lo que (T0) sí da [T]

- **(C1) vale:** q⁺ visible ⟺ (q⁺)³ < L,
  por (R2). ✓
- **(C3) vale:** Π(q⁺) < Π(max C) < 1/2.
  En efecto, Π(p) = Π_full/(1 − 1/(p−1))
  para p primo, y 1 − 1/(p−1) crece con
  p; como q⁺ > max C, Π(q⁺) < Π(max C),
  y max C ∈ C da Π(max C) < 1/2 por (C3).
  ✓ (Numéricamente holgado [M]:
  Π(7) = 0,4413, Π(11) = 0,4086 en z = 53.)
- **La mitad superior de (C2) vale:**
  u_{q⁺} < u_{max C} < 3/2 (u decrece en
  r y q⁺ > max C). ✓

Luego **q⁺ ∉ C ⟺ falla la mitad inferior
de (C2) o falla (C4)**, i.e. ⟺
L < q⁺·z (u_{q⁺} < 1) o L ≤ 125·q⁺
((C4) por (R2): s₁(q⁺) = 5, pues q⁺ > 5).

### 3.2 El lema mínimo (H3-LEM) y su filo

**(H3-LEM)** Si (q⁺)³ < L, entonces
125·q⁺ < L y q⁺·z ≤ L.

**Bajo (H1) y C ≠ ∅: (H3) ⟺ (H3-LEM)**
[T]. (⟸) Si (q⁺)³ < L y vale (H3-LEM),
§3.1 + las dos cláusulas restantes dan
q⁺ ∈ C, contra q⁺ > max C. (⟹, filo)
Si falla un conjunto de (H3-LEM) con
(q⁺)³ < L, q⁺ queda fuera de C por esa
cláusula sola — (C4) si L ≤ 125 q⁺, la
banda si L < q⁺ z — y (H3) es falsa:
cada conjunto del lema es un mecanismo
real de exclusión, no una condición
de conveniencia. ∎

Las dos ventanas de fallo posibles:
**W1 (por (C4)):** (q⁺)³ < L ≤ 125 q⁺,
no vacía ⟺ (q⁺)² < 125 ⟺ q⁺ ∈ {7, 11}.
**W2 (por banda):** (q⁺)³ < L < q⁺·z,
no vacía ⟺ z > (q⁺)².

### 3.3 Qué ventanas viven y cuáles mueren

**W1 con q⁺ = 7 muere [T]:** exige
max C = 5, pero 5 ∈ C exige su (C4):
5·s₁(5)³ = 5·7³ = 1715 < L ≤ 875.
Contradicción.

**W1 con q⁺ = 11 vive [M]:** exige
max C = 7 (compatible: 7 ∈ C pide
L > 875) y L ∈ (1331, 1375]. Verificado
con la maquinaria: en z ∈ {43, 53, 61,
71} y **cada** L ∈ [1332, 1375], la capa
es exactamente C = {7}; en L = 1376 el
11 entra y (H3) se restablece. Son 44
valores de L por z, ni uno más: la
ventana medida es la ventana teórica.

**W2 no se exhibe:** necesita z > (q⁺)²
≥ 121, con |enum| = 2^{π(z)-2} ≥ 2³⁰ —
fuera del marco computable de la serie.
Queda como ventana teórica del lema.

**Corolario [T]: (H1) ∧ |C| ≥ 2 ∧
z ≤ 91 ⟹ (H3).** Si (q⁺)³ < L: W2
exige z > (q⁺)²; con |C| ≥ 2 se tiene
max C ≥ 7 y q⁺ ≥ 11, luego (q⁺)² ≥ 121
> 91 ≥ z — cerrada (y max C = 5 daría
|C| = 1). W1 exige q⁺ = 11 y max C = 7
con L ≤ 1375; entonces todo primo de C
es ≤ 7, y 5 ∈ C es imposible por su
(C4) (1715 < L): C ⊆ {7}, |C| = 1,
contra la hipótesis. ∎

### 3.4 La caza [M]

13 508 niveles (z ∈ {43, 53, 61, 71};
L paso 1 en [626, 4000] para z = 53 y
en la ventana, paso 5 en el resto hasta
12 000–20 000) generados = chequeados
con el predicado validado de §1.1:
7 783 con capa prima fina no vacía.
Fallos de (H3): **exactamente 176** =
4 z × 44 L, todos C = {7}, q⁺ = 11,
L ∈ [1332, 1375]; **con |C| ≥ 2: 0**.
Fallos de (H4): **0**. Primos de capa
fuera del estrato: **0** (el bono de
(R2)). La ventana donde (H3) puede
fallar con capa fina existe, es la
predicha, y en ella (B-ID) no tiene
enunciado que perder: |C| = 1.

## 4. (T3) Estado final de (B-ID)

**(B-ID)′.** Sea el nivel (z, L) con
z ≤ 91, capa C no vacía satisfaciendo
(H1) (capa prima) y (H2) (intervalo
primo). Entonces para todo p, p′ ∈ C:
B(p) = B(p′) como conjuntos y
F_B(p) = F_B(p′), un mismo racional
exacto. **[T] bajo (H1)(H2) solas:**
la prueba del doc 145 §2 con (H4)
sustituida por §2.1 de este doc y (H3)
sustituida por §3.3 (corolario) cuando
|C| ≥ 2; con |C| = 1 la identidad es
trivial. La hipótesis p³ < L sale de
(R2), no se postula.

Lo que sigue condicional, hipótesis por
hipótesis, fuera de ese régimen:
(H3) para z > (q⁺)²: condicional a
(H3-LEM) — ventana W2, no exhibida,
fuera del marco computable. (H4) para
z ≥ 92: condicional a (H4-LEM) — lista
finita de ventanas de L por z. (H1) y
(H2) quedan como estaban: propiedades
del nivel, no derivadas aquí (son el
resto del hueco (i) del 144 §5: la capa
como dato). Del §5 del 144 quedan
además (iii) uniformidad en L, (iv) la
ruta B gruesa y (v) el error largo,
intactos.

*Goldbach fuerte sigue abierta.
(EXT-NET) y (NEG-δ), sin cambios; el
signo entre fibras sigue ABIERTO. Este
doc descarga (H3) y (H4) en el régimen
de la serie: (B-ID) ya no depende de
verificaciones nivel a nivel. Script:
`147_derivacion_H3_H4.py`; salidas:
`salida_doc147_validacion.txt`,
`salida_doc147_scan.txt`,
`salida_doc147_margenes.txt`.*
