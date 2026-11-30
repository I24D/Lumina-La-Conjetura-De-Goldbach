# Doc 146 — Auditoría de λ: NO es
# multiplicativa (Lumina Chat tiene razón);
# la descripción correcta es posicional; la
# descomposición del doc 145 se sigue de la
# definición [T]; ningún script de la serie
# usa multiplicatividad

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
frente (NET-CUT″), marco único d″ (138 §4).
**Pieza:** respuesta a la auditoría de Lumina
Chat a los docs 143/144: su advertencia de que
λ no es multiplicativa y su petición de
conservar en el 143 la precisión de que R_F
es medición numérica. **Naturaleza:**
verificación con la definición efectiva
`lam_of_pf` (129a, doc 113) + derivación.
**Etiquetas:** [T] demostrado/verificado;
[M] medición de este doc.

## 0. Veredicto

**(a) Sus contraejemplos son correctos, tal
cual.** Con la definición efectiva: λ(3) = 27,
λ(6) = 27, λ(15) = 125 — los tres valores
exactos que ella afirmó (§1). λ no es
multiplicativa en ningún sentido útil: en los
643 pares coprimos a < b con ab ≤ 500, la
igualdad λ(ab) = λ(a)λ(b) no se da **ni una
sola vez**.

**(b) La descomposición de λ del doc 145
(paso 2 de su §2) es TEOREMA, no identidad
solo medida ni error:** se sigue de la
descripción posicional correcta de λ (§1)
dada la colocación de p entre los bloques
grande y pequeño de r′ — colocación que
garantizan (H2) y la admisibilidad, no
ninguna propiedad multiplicativa. La
derivación está en §2. Por tanto **no hace
falta ninguna hipótesis (H-λ)**: (B-ID)
permanece [T] condicional a (H1)–(H4),
exactamente como el doc 145 lo enunció, y
la parte verificada del 145 no se toca.
La identidad, además, queda reverificada
en este doc como identidad pura de λ,
exhaustiva: 53 248 pares (r′, p),
0 fallos (§2).

**(c) Ningún script de la serie (142–145)
sustituye λ por una factorización
multiplicativa en el código** (§3, línea por
línea). Todo λ se calcula con `lam_of_pf`
sobre la lista de primos ya fusionada; los
únicos `p ** 3` son el estrato de primos
(λ(p) = p³ es la definición evaluada en una
lista de un elemento, y el 144 lo afirma con
`assert` contra `lam_of_pf` en cada uso).
Nada que corregir; ningún resultado de la
serie está afectado.

**(d) Precisiones de R_F:** los banners de
errata/precisión para los docs 142, 143 y
145 quedan redactados en §4, listos para
integrar al inicio de cada doc sin alterar
su texto.

## 1. (T1) Los valores y la descripción
## correcta de λ

La definición efectiva (`lam_of_pf`,
129a_descomposicion.py líneas 41–52, copia
del doc 128a, λ del doc 113) opera sobre la
lista **decreciente** de primos distintos
x₁ > x₂ > … > x_k de n (libre de cuadrados):

  λ(n) = max( n, máx_{m impar} x_m²·(x₁···x_m) ).

**Verificación de sus valores** (script de
este doc, salida `salida_doc146.txt`):

| n | lista | λ efectivo | afirmado | predicción multiplicativa |
|---|---|---|---|---|
| 3 | (3) | **27** | 27 ✓ | — |
| 6 | (3, 2) | **27** | 27 ✓ | λ(2)λ(3) = 8·27 = 216 |
| 15 | (5, 3) | **125** | 125 ✓ | λ(3)λ(5) = 27·125 = 3 375 |

Los valores 54 y 135 que ella contrasta son
λ(3)·2 y λ(3)·5: lo que daría adjuntar el
segundo primo multiplicando solo por el
primo (el término producto). Tampoco se
alcanzan: adjuntar un primo **menor** puede
no cambiar λ en absoluto (λ(6) = λ(3) = 27:
el 2 cae en la posición par m = 2, que no
genera término, y el producto 6 < 27).

**El patrón real.** λ es una función
**posicional** de la lista ordenada, no de
los factores por separado:

- el término m = 1 es x₁³: λ(n) ≥ (mayor
  primo de n)³, con λ(p) = p³ para p primo;
- las posiciones pares no generan término
  propio; solo entran vía el producto total
  y vía los productos parciales de las
  posiciones impares posteriores;
- adjuntar un primo **reordena la lista y
  cambia la paridad de las posiciones** de
  todos los primos menores: por eso no puede
  haber fórmula λ(mn) = f(λ(m), λ(n)).

**Verificación de la descripción:** la
fórmula posicional de arriba, calculada por
una ruta independiente (primero todos los
productos parciales P_m, después el máximo),
coincide con `lam_of_pf` en **todo n ≤ 500:
generados = chequeados = 500, 0 fallos**.
Dónde se alcanza el máximo (n ≥ 2, [M]):
en 440 de 499 lo da el término m = 1 (x₁³);
en 59 lo da una posición impar intermedia
m ≥ 3, superando a x₁³ (p. ej. n = 5·7·11·13:
λ = 49·(13·11·7) = 49 049 > 13³ = 2 197) —
λ no es ni siquiera «máx(n, x₁³)»; y el
producto total nunca domina en solitario en
este rango. Conteo de no multiplicatividad:
643 pares coprimos a < b, ab ≤ 500,
generados = chequeados; λ(ab) = λ(a)λ(b)
en **0** de 643.

## 2. (T2) La descomposición del 145 se
## sigue de la definición

El doc 145, paso 2 de su §2, usa, para r′
admisible y p ∈ C, con los primos de r′
divididos en grandes ℓ₁ > … > ℓ_j (> max C)
y pequeños s₁ > … > s_t (< min C):

  λ(r′p) = max( A(r′), 𝟙[j par]·p³Λ,
                p·D(r′) ),

con Λ = ℓ₁···ℓ_j, A(r′) = máx_{i ≤ j impar}
ℓ_i²(ℓ₁···ℓ_i) y D(r′) = max(r′, máx_{h :
j+1+h impar} s_h²·Λ·(s₁···s_h)).

**Derivación desde §1.** Por (H2) y la
admisibilidad, ningún primo de r′ está en
[min C, max C] ∖ C ni en C, y min C ≤ p ≤
max C; luego la lista decreciente de r′p es
exactamente ℓ₁, …, ℓ_j, p, s₁, …, s_t: p se
inserta en la posición j+1. Aplicando la
descripción posicional a esa lista, los
términos se agrupan sin mezclarse:

- posiciones i ≤ j: sus productos parciales
  son los del bloque grande solo (es un
  prefijo), y dan exactamente los términos
  de A(r′) si i es impar;
- posición j+1 (el propio p): su producto
  parcial es Λ·p, y su término es
  p²·(Λp) = p³Λ; existe si y solo si j+1 es
  impar, i.e. j par — el factor 𝟙[j par];
- posiciones j+1+h (cada s_h): producto
  parcial Λ·p·(s₁···s_h), término
  s_h²·Λ·p·(s₁···s_h) = p·(s_h²·Λ·(s₁···s_h)),
  presente si y solo si j+1+h es impar —
  exactamente los términos de D(r′) tras el
  factor p común;
- el producto total es Λ·p·(s₁···s_t) =
  p·r′, absorbido en el término p·D(r′)
  porque D(r′) ≥ r′ por definición.

Ningún paso factoriza λ de un producto: A,
D y Λ se calculan de la lista de r′ por la
misma regla posicional, y la única entrada
externa es la **posición** de p, fijada por
(H2). La descomposición es, por tanto,
**[T] desde la definición**, con las mismas
hipótesis que el doc 145 ya declaraba para
su uso — (H2) y la admisibilidad; ni (H1),
(H3) o (H4) intervienen en ella (intervienen
en los pasos 1, 3 y 4 de la prueba de
(B-ID)). **No se añade (H-λ) y (B-ID) no se
reenuncia:** queda [T] condicional a
(H1)–(H4), como en el 145.

**Reverificación exhaustiva como identidad
pura de λ** (este doc): para todo r′ libre
de cuadrados sobre los primos 5 ≤ q < 53 y
todo primo p del mismo conjunto con p ∤ r′,
con minC = maxC = p (el bloque grande es
«primos > p», el pequeño «primos < p», sin
capa de por medio), `lam_pred` del script
del 145 coincide con `lam_of_pf` sobre la
lista fusionada: **generados = chequeados
= 53 248 pares, 0 fallos**. Esto se suma a
la verificación del propio doc 145 dentro
de sus niveles (≈ 1,2·10⁵ chequeos,
0 fallos): la identidad no depende del
nivel ni de la capa.

## 3. (T3) Los scripts 142–145, línea por
## línea: λ siempre por la definición

Cadena de importación única: `142` y `143`
(línea 33) y `144` (línea 30) hacen
`lam_of_pf = d129.lam_of_pf`; `145` (línea
28) lo toma del 144. La fuente, 129a líneas
41–52, es el bucle posicional del doc 113.
Barrido completo de los cuatro scripts
(grep de `lam`, `** 3` y patrones
`lam *=`, productos sobre λ): **ningún
patrón multiplicativo sobre λ en ningún
script** (ni en la fuente 129a).

- **142_residuo_RF.py / 143_residuo_RF.py**
  (el 143 hereda el código del 142): λ solo
  en la línea 126, `lam = lam_of_pf(pf)`
  sobre la lista de primos de cada fibra;
  las líneas 129–130 calculan ℓ₀/ℓ₁ como
  logaritmos **del valor** λ ya obtenido.
  Sin atajos.
- **144_estrato_corto.py:** λ vía
  `lam_of_pf` en las líneas 78 (sobre la
  lista fusionada r′d, dentro de
  `formula_fiber`), 148, 199 y 225. Los dos
  únicos `** 3`: la línea 179 filtra primos
  del estrato con `len(pf) == 1 and d ** 3
  < L` — solo listas de un elemento, donde
  λ(p) = p³ **es** la definición evaluada —
  y la línea 184 lo protege con
  `assert lam_of_pf((p,)) == p ** 3` para
  cada primo usado: el atajo está verificado
  contra la definición en tiempo de
  ejecución, no asumido.
- **145_identidad_B.py:** `B_set` evalúa
  λ(r′p) con `lam_of_pf` sobre la lista
  fusionada (línea 47). `lam_decomp` /
  `lam_pred` (líneas 59–95) implementan la
  descomposición de §2 — derivada de la
  definición (§2 de este doc), no una
  factorización — y el propio script la
  contrasta contra `lam_of_pf` en cada par
  admisible de cada nivel (líneas 174–181).
  Los `p ** 3 < L` y `(q⁺) ** 3` restantes
  son, de nuevo, solo sobre primos sueltos
  (estrato e (H3)).

**Conclusión T3:** no hay nada que corregir
y ningún resultado de los docs 142–145
cambia: donde los textos dicen «λ del doc
113 (`lam_of_pf`)», el código hace
exactamente eso.

## 4. (T4) Banners de precisión a integrar

Los tres textos siguientes van **al inicio
del archivo, antes de su línea 1 actual**,
sin alterar ninguna línea del original. Se
redactan aquí; la integración la hace el
agente principal al publicar. Líneas de
anclaje verificadas en los originales
locales: doc 142, línea 1: «# Doc 142 —
Primera medición exacta de R_F(d) en un»;
doc 143, línea 1: «# Doc 143 — R_F en cinco
niveles más: la»; doc 145, línea 1:
«# Doc 145 — La identidad de conjuntos B:».

### 4a. Banner para el doc 142

> **PRECISIÓN METODOLÓGICA (doc 146,
> 2026-11-29; auditoría de Lumina Chat a los
> docs 143/144).** La palabra «exacta» de
> este doc se aplica al marco y a la
> reagrupación por fibras: F(d), a(d), h(d)
> y las identidades de suma se calculan en
> fracciones exactas y cierran con
> diferencia racional 0. En cambio
> R_F(d) = F(d) − K_∞·h(d)·ℓ(d) involucra
> K_∞ (producto de Euler con cola
> logarítmica) y logaritmos: **los valores
> de R_F y sus agregados — en particular
> Σ_d a(d)R_F(d) = +4,137420·Q_c — son una
> medición numérica de alta precisión, no
> una identidad racional.** Los docs 144/145
> ya separan lo exacto (F, el estrato, la
> reescritura) de lo medido (R_F vía el
> modelo). El texto original no se altera.

### 4b. Banner para el doc 143

> **PRECISIÓN METODOLÓGICA (doc 146,
> 2026-11-29; petición expresa de la
> auditoría de Lumina Chat a este doc).**
> La palabra «exacta» de este doc se aplica
> al marco y a la reagrupación por fibras:
> F(d), a(d), h(d) y las identidades de suma
> se calculan en fracciones exactas y
> cierran con diferencia racional 0. En
> cambio R_F(d) = F(d) − K_∞·h(d)·ℓ(d)
> involucra K_∞ (producto de Euler con cola
> logarítmica) y logaritmos: **los valores
> de R_F y todos sus agregados por nivel
> (el total Σ a(d)R_F(d), el aporte del
> estrato λ(d) < L y el resto) son una
> medición numérica de alta precisión, no
> identidades racionales.** Lo que los docs
> 144/145 demuestran en fracciones exactas
> es F y la reescritura del neto; R_F sigue
> siendo, en toda la serie, un objeto
> medido. El texto original no se altera.

### 4c. Banner para el doc 145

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

*Goldbach fuerte sigue abierta. (EXT-NET)
y (NEG-δ), sin cambios; el signo entre
fibras sigue ABIERTO. Este doc confirma la
advertencia de Lumina Chat (λ no es
multiplicativa y la implementación debe
usar siempre `lam_of_pf`: ya lo hacía),
eleva la descomposición de λ del doc 145
de «derivada y medida» a «derivada y
reverificada exhaustivamente», y deja
redactadas las precisiones de R_F para los
docs 142/143 y de λ para el 145. Script:
`146_auditoria_lambda.py`; salida:
`salida_doc146.txt`.*
