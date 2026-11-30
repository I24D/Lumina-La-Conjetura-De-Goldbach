# Doc 149 — Ataque a (LOC♭): dos lemas demostrados
# (b ∈ U y residuos unitarios), la identidad Ψ, el
# lugar exacto de los κ♭(b) > 0 y la reducción a
# (W5) + (M3); (LOC♭) verificada con maquinaria
# propia en 60 niveles de capa compuesta, sin
# contraejemplo

**Fecha:** 2026-11-30. **Línea:** E_largo /
(NET-CUT″). **Pieza:** el lema (LOC♭) que el
informe `investigacion-e-largo-2-claude-code.md`
(§4) de Claude Code dejó como «el lema que
falta», atacado con la ventana del doc 148:
la capa es la franja completa de su banda,
no una selección adversaria.
**Etiquetas:** [T] demostrado; [P] conjetura
con evidencia exacta declarada; [M] medición
de este doc (siempre con generados =
chequeados declarados).

## 0. Veredicto

**(LOC♭) NO queda demostrada en general.**
Queda reducida [T] a dos enunciados nombrados,
(W5) y (M3) (§8), ambos [P] con evidencia
exacta amplia, y su contenido positivo queda
localizado con precisión de un primo (§6–§7).
Lo que sí se demuestra aquí:

- **Lema 1 [T]:** si b ∈ U, entonces
  κ♭(b) ≤ 0 — la prueba de (T2) del informe 1
  pasa literal a G_Big := 1, porque todo primo
  de la capa vive en Pc (§4).
- **Identidad Ψ [T]:** una reescritura exacta
  de κ♭(b) que separa el papel de los residuos
  (§5).
- **Lema 2 [T]:** si b ∉ U y todo residuo
  minimal de b es unitario, entonces
  A⁻(b) = Π_{<p(b)} − Π^{(Q)}_{<p(b)} ≤ 0:
  el motor de positividad de A⁻ se apaga
  exactamente cuando la franja satura a b
  con residuos de un primo (§5).

Y lo que se mide con maquinaria propia,
validada contra lo publicado (§2):

- **(LOC♭) se cumple en los 60 niveles de
  capa compuesta de una malla declarada de
  63** (los otros 3 tienen capa vacía), en
  fracciones exactas, sin ningún contraejemplo
  (§3). Los valores de E♭ en (89, 89⁴),
  (97, 97⁴) y (71, ⌊71^4,5⌋) reproducen los
  E/Q_c publicados por Claude Code
  (−1,58·10⁻³, −1,46·10⁻³, −5,17·10⁻⁴).
- En 14 niveles descompuestos, **7 214
  elementos de frontera generados =
  chequeados, 74 con κ♭(b) > 0, y los 74
  cumplen** ω(b) = 3 ∧ A⁺_Pc(b) = 0 ∧ b ∉ U.
  **Ningún elemento con ω(b) ≥ 5 tiene
  κ♭(b) > 0 (5 440 chequeados).** Ningún
  positivo tiene todos sus residuos minimales
  unitarios (§6).
- La saturación ingenua **no** funciona:
  las agrupaciones por familia b′ = b/p(b),
  por columna p(b) y por clase ω tienen
  sumas positivas en niveles concretos
  (§7). La compensación es difusa y con
  margen: donde hay masa ω ≥ 5, supera a la
  masa positiva ω = 3 por un factor
  11–140 (§8).

## 1. El enunciado, citado de la fuente

Del informe `investigacion-e-largo-2-claude-code.md`
§4, el enunciado exacto de (LOC♭):

> Para todo nivel, la frontera del retículo
> de Pc, calculada con G_Big := 1, suma ≤ 0.
> Es decir:
>
>   Σ_{n ∈ U∖S, n ⊆ Pc} J(n)/φ(n) ≤ 0,
>   J(n) = Σ_{d | n, d ∉ S, n/d ∉ C∪{1}} μ(d).

Notación (informes 1–2 y docs 144–148):
allow = {primos 5 ≤ p < z}; enum = libres de
cuadrados sobre allow; λ posicional (doc 146);
S = {d ∈ enum : λ(d) < L}; C = C(z, L) por el
predicado del doc 148 §3.2; U = {n : ∃c ∈ C,
c | n}; Pc = {p ∈ allow : p³ < L};
∂S = {b ∉ S : b/p(b) ∈ S} con p(b) el menor
primo de b. Por (T1) del informe 1 con
G_Big := 1, E♭ = Σ_{b ∈ ∂S, b ⊆ Pc}
κ♭(b)/φ(b) con κ♭(b) = A⁻(b) + A^C(b) −
A⁺_Pc(b), donde A⁻ suma μ(e)/φ(e) sobre
e ⊆ P_{<p(b)} con be ∈ U, A^C suma
Π^{(c)}_{<p(b)}/φ(c) sobre c ∈ C con
(c, b) = 1, y A⁺_Pc suma 1/φ(e) sobre
e ⊆ Pc_{>p(b)}∖b con be ∈ U. La reducción
del informe 2 (E_ret = E♭ + (G_Big − 1)X₁,
X₁ ≤ 0) hace que (LOC♭) baste para
E_largo ≤ (1 − Π_Big)·K_big y para (NEG-3).

**Residuo de b:** para c ∈ C, ρ_c = c∖b
(el producto de los primos de c fuera de b).
Los residuos que ve A⁻(b) son los de
ρ_c ⊆ P_{<p(b)}; un residuo es **minimal**
si ningún otro residuo lo divide
estrictamente.

## 2. Maquinaria propia y validación

Implementación independiente
(`149_maquinaria.py`), desde las definiciones
escritas: λ posicional por la recurrencia de
posiciones del doc 146, capa por el predicado
del doc 148 §3.2 iterando el retículo de Pc
(todo elemento de capa cumple x₁³ ≤ λ < L,
luego vive en Pc), E♭ por dos rutas —
la fórmula J vía convolución de subconjuntos
por rangos, y la suma de frontera κ♭ con
programación dinámica por columnas — y
E_largo por la ruta directa R1 (fibras una a
una) en los niveles pequeños. Salida:
`salida_doc149_validacion.txt`.

- λ(3) = 27, λ(6) = 27, λ(15) = 125 (doc 146);
  λ por arrays = λ por lista en 64/64
  máscaras; monotonicidad de λ (doc 148
  §3.1): 729 pares, 0 violaciones.
- **R1 reproduce la fracción exacta
  publicada** de E_largo en (53, 11380):
  33952979208283/42643864682496000, dígito a
  dígito; y E/Q_c = −0,030007 en (53, 2585).
- Umbrales del doc 148: C(53, 9625) = ∅,
  C(53, 9626) = {77}, C(53, 11380) = {77, 91}.
- La capa de `Nivel` coincide **como
  conjunto** con una enumeración DFS exacta
  e independiente en 8 niveles, y con los
  conteos publicados por Claude Code:
  |C| = 894 en (71, ⌊71^4,5⌋), 1 076 en
  (89, 89⁴), 1 657 en (97, 97⁴).
- E♭ vía J = E♭ vía frontera en (53, 2585),
  (53, 11380), (61, 11570), en racionales;
  J por convolución = J por fuerza bruta en
  todo el retículo de esos niveles;
  E_ret = E♭ + (G_Big − 1)X₁ verificado
  (X₁ < 0); E_largo = E_ret + (1 − Π_Big)·K_big
  verificado contra R1.

**Nota de honestidad (error propio, cazado
y corregido).** La primera versión de mi
constructor de capa llevaba un signo errado
en el filtro flotante de Π_z (log Π_z =
log Π_full − log R en vez de + log R), que
admitía elementos con Π_z(r) > 1/2 en los
niveles grandes: |C| salía 1 019 en
(71, ⌊71^4,5⌋) frente a los 894 publicados.
El cruce de conteos lo cazó; corregido el
signo, la capa coincide con la enumeración
DFS exacta y con los tres conteos publicados,
y **todos los números de este doc son de la
maquinaria corregida** (la batería completa
se re-ejecutó). En los niveles pequeños de
la validación el error no cambiaba ningún
conjunto, por eso R1 y los umbrales ya
salían bien.

## 3. (LOC♭) en malla: 60/60 niveles de capa compuesta [M]

Malla declarada (`149_malla_locplano.py`,
salida `salida_doc149_malla.txt`): z ∈
{43, 53, 61, 71, 79, 89} × u ∈ {2,25; 2,5;
2,75; 3,0; 3,25; 3,5; 3,75; 4,0; 4,5} con
L = ⌊z^u⌋; z = 97 × u ∈ {2,25; 2,5; 2,75};
y los nombrados (53, 11380), (61, 11570),
(71, 49784), (89, 89⁴), (97, 97⁴),
(71, ⌊71^4,5⌋). **Generados = 63 niveles;
calculados = 63.** De ellos: 3 con capa
vacía (E♭ = 0 trivial) y **60 con capa
compuesta no vacía: E♭ < 0 en los 60**,
con E♭ ∈ [−2,2·10⁻², −6,1·10⁻⁵]. Ningún
contraejemplo a (LOC♭) dentro de ℒ_A ni
fuera de él en esta malla. Cruces con lo
publicado (a L ≥ z³ no hay primos grandes
y E♭ = E_largo): (89, 89⁴): E♭/Q_c =
−1,582·10⁻³; (97, 97⁴): −1,458·10⁻³;
(71, ⌊71^4,5⌋): −5,169·10⁻⁴ — los tres
valores del informe 2.

## 4. Lema 1 [T]: b ∈ U ⟹ κ♭(b) ≤ 0

Es la prueba de (T2) del informe 1, y pasa
literal a G_Big := 1 por un hecho previo:
**todo primo de un elemento de capa está
en Pc** — si c ∈ C, su mayor primo x₁
cumple x₁³ ≤ λ(c) < L (el término de la
posición 1), luego x₁ < L^{1/3}. ∎

Sea b ∈ ∂S ∩ retículo(Pc), b ∈ U, p₀ = p(b).
Como b ∈ U, todo e ⊆ P_{<p₀} tiene be ∈ U:
A⁻(b) = Σ_{e ⊆ P_{<p₀}} μ(e)/φ(e) =
Π_{<p₀}. En A^C(b) = Σ_{c ⊥ b}
Π^{(c)}_{<p₀}/φ(c), escríbase c = c_<·c_>
con c_< ⊆ P_{<p₀} y c_> ⊆ Pc_{>p₀}
(posible por el hecho previo, y p₀ ∤ c
porque (c, b) = 1). Con X_< el subconjunto
aleatorio de P_{<p₀} con P(p ∈ X_<) =
1/(p−1) independiente, se tiene
Π^{(c)}_{<p₀}/φ(c) = P(X_< = c_<)·g(c_>),
con g(t) = ∏_{p | t} 1/(p−1) — la misma
identidad del informe 1. Agrupando por
t = c_>:

- t = ∅: A⁻(b) + Σ_{c ⊆ P_{<p₀}} P(X_< = c)
  = P(X_< = ∅) + P(X_< ∈ C) ≤ 1, sucesos
  disjuntos (1 ∉ C).
- t ≠ ∅: Σ_{c : c_> = t} P(X_< = c_<)·g(t)
  ≤ g(t), pues los sucesos {X_< = c_<} son
  disjuntos dos a dos.

Luego A⁻(b) + A^C(b) ≤ 1 + Σ_{∅ ≠ t ⊆
Pc_{>p₀}∖b} g(t) = ∏_{p ∈ Pc_{>p₀}, p ∤ b}
(1 + 1/(p−1)) = A⁺_Pc(b), donde la última
igualdad usa b ∈ U (todo e ⊆ Pc_{>p₀}∖b
cumple be ∈ U). ∎ κ♭(b) ≤ 0. En los datos:
0 positivos con b ∈ U en 7 214 elementos
(§6), como manda el lema.

**Consecuencia:** (LOC♭) solo puede fallar
fuera de U — como ya sabía el informe 2 —
y el resto del doc se concentra ahí.

## 5. La identidad Ψ [T] y el Lema 2 [T]

**Identidad Ψ.** Para b ∈ ∂S ∩ retículo(Pc),
con Π^{(c)}_{<p₀} = Σ_{e ⊆ P_{<p₀}, e ⊥ c}
μ(e)/φ(e) (el producto ∏_{p < p₀, p ∤ c}
(1 − 1/(p−1)) desarrollado), sustituyendo
en A^C(b) y juntando con A⁻(b):

  κ♭(b) = Σ_{e ⊆ P_{<p(b)}} (μ(e)/φ(e))·Ψ(be)
          − A⁺_Pc(b),
  Ψ(n) := [n ∈ U] + Σ_{c ∈ C, c ⊥ n} 1/φ(c).

La positividad de κ♭(b) se lee ahí: la suma
alterna en e de Ψ(be), menos las
compleciones superiores. ∎ (identidad
exacta, sin aproximación).

**Lema 2 (residuos unitarios).** Sea
b ∈ ∂S ∩ retículo(Pc), b ∉ U, y supóngase
que todo residuo minimal de b tiene ω = 1.
Sea Q el conjunto de esos primos. Entonces

  A⁻(b) = Π_{<p(b)} − Π^{(Q)}_{<p(b)} ≤ 0.

**Prueba.** Para e ⊆ P_{<p₀}: be ∈ U ⟺
algún c ∈ C divide a be ⟺ algún residuo
ρ_c divide a e ⟺ algún residuo minimal
divide a e (todo residuo contiene uno
minimal, y si ρ | e entonces be ⊇ c).
Con minimales unitarios: be ∈ U ⟺ e ∩ Q
≠ ∅. Por tanto A⁻(b) = Σ_{e ⊆ P_{<p₀}}
μ(e)/φ(e) − Σ_{e ⊆ P_{<p₀}∖Q} μ(e)/φ(e)
= Π_{<p₀} − Π^{(Q)}_{<p₀} ≤ 0, porque
Π^{(Q)}_{<p₀} se obtiene de Π_{<p₀}
quitando factores (1 − 1/(p−1)) ∈ (0, 1),
lo que solo puede aumentar el producto. ∎

Confirmación [M]: en los 14 niveles de §6,
todo b ∉ U con residuos minimales unitarios
cumple A⁻(b) ≤ 0 (cientos de casos, 0
excepciones; conteos por nivel en
`salida_doc149_estructura.txt`).

**Lectura.** El motor A⁻ de los κ♭ > 0 del
informe 2 («residuos pares») necesita un
residuo minimal de ω ≥ 2: un primo solo no
basta, porque la franja, cuando está
completa alrededor de b, le opone el
residuo unitario del elemento mixto. La
pregunta que queda es exactamente cuándo
la franja NO produce ese residuo unitario.
Eso se mide en §6–§7.

## 6. El lugar de los positivos [M]

Descomposición exacta (`149_descomposicion.py`,
`149_estructura.py`, `149_residuos.py`,
`149_malla_locplano.py`; salidas
`salida_doc149_{descomposicion,estructura,
residuos,masas}.txt`) en 14 niveles de capa
compuesta: (53, 11380), (61, 11570),
(71, ⌊71^2,25⌋), (71, ⌊71^2,5⌋),
(71, ⌊71^3,0⌋), (71, ⌊71^3,5⌋),
(71, ⌊71^4,5⌋), (53, 53⁵//5), (53, ⌊53^4,5⌋),
(61, ⌊61^4,0⌋), (43, ⌊43^4,5⌋),
(89, ⌊89^2,5⌋), (97, ⌊97^2,75⌋),
(79, ⌊79^2,5⌋). En cada nivel, **todo
b ∈ ∂S ∩ retículo(Pc) generado = chequeado**:
7 214 en total.

- **κ♭(b) > 0: 74 elementos. Los 74
  cumplen ω(b) = 3, A⁺_Pc(b) = 0 y b ∉ U.**
  Sin una sola excepción. En particular
  κ♭(b) > 0 obliga a que b no tenga
  **ninguna** compleción superior en U.
- **Los 5 440 elementos con ω(b) ≥ 5
  cumplen κ♭(b) < 0.** Sin excepción.
  (ω(b) es siempre impar en ∂S — hecho (b)
  del informe 1, reverificado — y ω(b) = 1
  no ocurre en el retículo de Pc: un primo
  p ∈ Pc tiene λ(p) = p³ < L, está en S.)
- **Ningún positivo tiene todos sus
  residuos minimales unitarios** (0 de 74),
  como sugiere el Lema 2: hace falta un
  residuo minimal de ω ≥ 2.
- Los positivos solo aparecen con
  ω(C) ≥ 3, salvo el ejemplo mínimo de
  abajo. Por nivel: 26 en (71, ⌊71^4,5⌋),
  20 en (71, ⌊71^3,5⌋), 14 en (61, ⌊61^4⌋),
  5 en (53, ⌊53^4,5⌋), 4 en (53, 53⁵//5),
  4 en (43, ⌊43^4,5⌋), 1 en (71, ⌊71^2,25⌋),
  0 en los demás.

**El ejemplo mínimo, con la aritmética
completa.** (71, 14632), C = {77, 91},
Pc = {5, 7, 11, 13, 17, 19, 23}. El único
positivo es b = 17·19·23 = 7429 — los tres
primos mayores de Pc, luego Pc_{>17}∖b = ∅
y A⁺_Pc(b) = 0 por vacuidad. Sus residuos
son ρ = {7, 11} (de 77) y ρ = {7, 13}
(de 91), ambos de ω = 2 y compartiendo el 7:

  A⁻(b) = 1/60 + 1/72 − 1/240 − 1/288
          − 1/720 + 1/2880 = 7/320,
  A^C(b) = 11/960 + 9/960 = 1/48,
  κ♭(b) = 7/320 + 1/48 = 41/960 > 0,
  κ♭(b)/φ(b) = +6,74·10⁻⁶,

absorbido por los otros 32 elementos del
nivel (E♭ = −31003/4561920 < 0). ¿Por qué
no hay residuos unitarios? El elemento
mixto que los daría, 7·17 = 119 (residuo
{7} vía c = 119 con c∩b = {17}), cumple la
banda (119 ≤ 14632/71 = 206) y λ(119) =
4913 < L y Π_z(119) < 1/2, pero **falla
(C4) por un pelo: 119·s₁(119)³ = 119·125
= 14 875 > 14 632 = L**. Todos los demás
mixtos q·x (q ∈ {7, 11, 13}, x ∈ b) fallan
(C4) igual o salen de la banda. La
saturación no es una metáfora: es (C4)
decidiendo primo a primo.

## 7. Saturación: dónde funciona y dónde se rompe

**Donde funciona (la franja 𝒢).** En
(71, ⌊71^2,5⌋ = 42476), C = la franja
completa de ω = 2 (19 elementos), no hay
**ningún** κ♭(b) > 0 en 68 elementos. El
mecanismo, verificado par a par: hay 61
pares (b, c) con residuo ρ = c∖b de
ω(ρ) = 2 y ω(c) = 2, y **los 61 tienen
sub-residuos unitarios propios**: si
ρ = {q₁, q₂} viene de c = q₁q₂ con
c ∩ b = ∅, los elementos mixtos q₁x,
q₂x ∈ C (x ∈ b) dan los residuos {q₁},
{q₂} — la franja contiene los mixtos
porque está en su zona gruesa. Ejemplo:
b = 17·23·29 tiene A⁻(b) = −0,484: los
residuos {7, 11}, {7, 13}, {11, 13} quedan
absorbidos por los unitarios {5}, {7},
{11}, {13} de 85, 119, 187, 221, 115,
161, … El Lema 2 es la forma general de
este fenómeno.

**Donde se rompe.** En el borde superior
de la franja — b producto de tres primos
grandes de Pc — los mixtos q·x salen de
la banda (r > L/z) o fallan (C4)/(C3), los
residuos minimales quedan pares, y además
A⁺_Pc(b) = 0 porque ya no quedan primos
arriba. Es exactamente la configuración
de los 74 positivos.

**Las agrupaciones ingenuas no saturan**
(exacto, de `salida_doc149_descomposicion.txt`):

- **FAM(b′), familias {b : b/p(b) = b′}:**
  9 familias con suma > 0 en (71, ⌊71^4,5⌋)
  (de 899) y 3 en (53, 53⁵//5) (de 243).
  Las familias positivas son singletons
  {b′·p} con b′ = q₁q₂ de primos grandes:
  no hay compañero de familia que compense.
  (Con b′ ∈ U sí vale: todo término es ≤ 0
  por el Lema 1; 0 familias positivas con
  b′ ∈ U en los 14 niveles.)
- **COL(p₀), columnas {b : p(b) = p₀}:**
  columnas positivas en (71, ⌊71^3,5⌋)
  (p₀ = 47, 53, 59), en (71, ⌊71^4,5⌋)
  (41, 43, 47, 53, 59) y en (53, 53⁵//5)
  (37, 41).
- **Clases ω:** la clase ω(b) = 3 tiene
  suma > 0 en (71, ⌊71^4,5⌋) (+2,02·10⁻⁵,
  exactamente la masa positiva: no hay
  ω = 3 negativos allí) y en (53, 53⁵//5);
  la compensación viene de la clase
  ω(b) = 5, difusa (2 903 elementos en
  (71, ⌊71^4,5⌋), todos negativos).

## 8. La reducción: (LOC♭) ⟸ (W5) + (M3)

Como ω(b) ∈ {3, 5, 7, …} en ∂S ∩ Pc,

  E♭ = Σ_{ω(b)=3} κ♭(b)/φ(b)
     + Σ_{ω(b)≥5} κ♭(b)/φ(b),

identidad exacta. Nombro los dos enunciados
que faltan:

**(W5) [P].** Para todo nivel y todo
b ∈ ∂S ∩ retículo(Pc) con ω(b) ≥ 5:
κ♭(b) ≤ 0. *Evidencia:* 5 440/5 440
elementos en 14 niveles, todos con
κ♭(b) < 0 estricto.

**(M3) [P].** Para todo nivel:
Σ_{ω(b)=3} κ♭(b)/φ(b) ≤ Σ_{ω(b)≥5}
|κ♭(b)|/φ(b). *Evidencia:* en los niveles
con positivos y con estrato ω ≥ 5 no vacío,
la masa negativa ω ≥ 5 supera a **toda**
la masa positiva ω = 3 por un factor
11,2 (71, ⌊71^4,5⌋), 33,1 (53, 53⁵//5),
35,1 (61, ⌊61^4⌋), 44,4 (53, ⌊53^4,5⌋),
99,8 (43, ⌊43^4,5⌋), 140,2 (71, ⌊71^3,5⌋);
en los niveles sin estrato ω ≥ 5 en ∂S,
el propio estrato ω = 3 se autoabsorbe
(p. ej. (71, 14632): positivo único de
+6,74·10⁻⁶ frente a E♭ = −6,80·10⁻³).

**Reducción [T].** (W5) ∧ (M3) ⟹ (LOC♭):
bajo (W5), Σ_{ω≥5} κ♭/φ = −Σ_{ω≥5} |κ♭|/φ,
y (M3) es entonces exactamente E♭ ≤ 0.
Recíprocamente, bajo (W5), (LOC♭) ⟺ (M3).
Y por el Lema 1, en ambas sumas solo los
b ∉ U pueden aportar signo +; por el
Lema 2 y §6, en la práctica solo los
b con ω(b) = 3, A⁺_Pc(b) = 0 y un residuo
minimal de ω ≥ 2. **El lema mínimo que
falta ya no es «la frontera suma ≤ 0»:
es (W5) — un signo puntual en el estrato
ω ≥ 5 — más (M3) — una comparación de
masas con margen medido de 1–2 órdenes
de magnitud.** Ninguno de los dos está
demostrado aquí; (LOC♭) sigue [P], ahora
con la obstrucción localizada en un
único tipo de elemento y con la
compensación medida, no conjeturada a
ciegas.

Vías que este doc descarta para (W5)/(M3):
la saturación por familias, columnas o
clases ω (§7), y cualquier argumento que
no use el predicado completo — (LOC♭) es
falsa para capas arbitrarias (informe 2:
12 de 420), y aquí la diferencia la hacen
(C3) y (C4) primo a primo (§6).

## 9. Cobertura y reproducción

Generados = chequeados en todo, sin
submuestreo silencioso:

- Validación: conjuntos y conteos
  declarados en §2 (salida
  `salida_doc149_validacion.txt`).
- Malla: 63 niveles generados = 63
  calculados; 60 de capa compuesta
  chequeados para (LOC♭)
  (`salida_doc149_malla.txt`). Los
  «candidatos» por nivel son las máscaras
  del retículo de Pc en la banda
  (L/z^{3/2}, L/z]: la restricción a Pc es
  el hecho probado de §4 (x₁³ ≤ λ(c) < L),
  verificado además por la coincidencia
  con la enumeración DFS sobre allow en
  8 niveles.
- Descomposición: 14 niveles, 7 214
  elementos de frontera generados =
  chequeados (`salida_doc149_descomposicion.txt`,
  `salida_doc149_estructura.txt`,
  `salida_doc149_residuos.txt`,
  `salida_doc149_masas.txt`).

Scripts: `149_maquinaria.py`,
`149_validacion.py`, `149_malla_locplano.py`,
`149_descomposicion.py`, `149_estructura.py`,
`149_residuos.py`. Todo en fracciones
exactas; los únicos flotantes son filtros
con margen (Π_z y el borde de banda en el
constructor de capa), con reverificación
exacta en los casos cercanos al umbral —
y la capa final se contrastó como conjunto
contra una enumeración DFS exacta en
8 niveles (§2).

*Goldbach fuerte sigue abierta. Este doc
no demuestra (LOC♭): demuestra dos lemas
que la rodean (b ∈ U; residuos unitarios),
la verifica con maquinaria independiente
en 60 niveles de capa compuesta, localiza
su obstrucción en los b = producto de tres
primos grandes sin compleción superior, y
la reduce a (W5) + (M3).*
