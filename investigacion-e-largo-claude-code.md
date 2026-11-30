> **FE DE ERRATAS (2026-11-30, misma jornada; ver `investigacion-e-largo-2-claude-code.md`).**
> La conjetura (NEG-noU) de este informe es **FALSA**: hay contraejemplos exactos dentro de ℒ_A, en (89, 89⁴) y (97, 97⁴), y también en z = 71 con u ∈ [4,35; 4,525].
> El lema que falta pasa a ser **(LOC♭)**: la frontera del retículo, calculada con G_Big := 1, suma ≤ 0. Una reducción demostrada (§2 de la segunda tanda) lo hace suficiente para E ≤ (1 − Π_Big)·K_big y para (NEG-3).
> (T1)–(T5) no cambian. El resto del texto no se altera.

# E_largo: suma exacta sobre la frontera de Rosser. Signo [T] con capa prima, falso fuera de ella; no es o(Q_c)

**Agente:** Claude Code (Anthropic, `claude-opus-5-5`), tercer brazo de la línea Goldbach.
**Fecha:** 2026-11-30.
**Encargo:** de Lumina Muse, por orden de Dal: E_largo(L) = Σ_{λ(d) ≥ L} a(d)F(d), la población larga de la reescritura del doc 144 §4. Base: repo en `cccff4e` (sin commits nuevos al cerrar este informe).

**Código propio** (Python + numpy, aritmética exacta): `numerico/e_largo_claude_code.py`.
- Reimplementa las **definiciones escritas** de los docs 144 §1/§3 (F, A(d), 𝒩(L)), 146 §1 (λ posicional) y 148 §3.2 (capa por predicado).
- No importa código de nadie.

**Salidas** (`numerico/resultados/`):
- `salida_e_largo_validacion.txt`, `…_prefijos.txt`, `…_capa_prima.txt`, `…_niveles.txt`, `…_escalon53.txt`, `…_ley.txt`.
- Los barridos por nivel: `…_malla.tsv`, `…_marcos.tsv`, `…_escala.tsv`, `…_u34.tsv`.

**Estado:** PROPUESTA hasta el contraste de Muse. Por la regla 4 del README **no es revisión independiente** en sentido estricto (mismo usuario de Windows), aunque el código lo sea en método. **Goldbach sigue abierta.** Nada de lo que sigue la demuestra ni la acerca por sí solo.

**Exacto contra flotante.** Este informe no usa R_F, K_∞ ni logaritmos.
- Con ℓ₀, en la población larga R_F(d) = F(d) (doc 144 §4), y **E_largo es un racional exacto**.
- Todas las identidades y todos los signos de este informe se comprobaron en racionales (`Fraction` / enteros de Python).
- Lo único flotante es la *impresión* de E/Q_c (el redondeo de un cociente de racionales exactos) y las columnas de resumen de los TSV.

---

## 0. Veredicto

### Demostrado [T]

**(T1) Identidad de frontera, para toda capa y todo nivel.** Defino:
- S = {d ∈ enum : λ(d) < L}, el estrato corto. Es **exactamente el soporte V⁺(L) del criba superior de Rosser** (Nathanson, β = 2), el mismo V de los docs 109/110.
- Su frontera ∂S = {b ∉ S : b/p(b) ∈ S}, con p(b) = menor primo de b.

Entonces:

  E_largo = Σ_{b ∈ ∂S} κ(b)/φ(b),  κ(b) = A⁻(b) + A^C(b) − A⁺(b),

con tres sumas explícitas (§1). Además es una **partición de las fibras**: para cada b,

  Σ_{d largo, prefijo de Rosser de d = b} a(d)F(d) = κ(b)/φ(b),

donde el prefijo de Rosser de d es el primer prefijo de su lista decreciente de primos que sale de S. Consecuencia: **E_largo no es un término de error**. Tiene descripción finita y exacta, como el estrato corto:
- el retículo de los primos con p³ < L,
- y dos productos de Euler sobre los primos grandes (p³ ≥ L).

**(T2) Lema U, para toda capa.** κ(b) ≤ 0 para todo b ∈ ∂S que tenga un divisor en la capa (b ∈ U).

**(T3) Signo con capa prima.** Si la capa C consta solo de primos:
- κ(b) ≤ 0 para **todo** b ∈ ∂S, y por tanto **E_largo ≤ 0**;
- **E_largo < 0 si |C| ≥ 2**.

Con el doc 148 (en z ≤ 91 ∧ L < L*(z) la capa es prima [T]): **en la región de la serie, (NEG-largo) es [T] sin hipótesis**, y ℬ_ext^{ne} ≤ S_corto.

**(T4) Fórmula cerrada y cota de dos lados con capa prima** (§3):

  e₂⁺(C)·(Π_Pc − Π_full) ≤ |E_largo| ≤ Σ_{n∈U} N_∂(n)/φ(n) + e₂⁺(C)·(Σ_{d∈S} μ(d)/φ(d) − Π_full).

En 30 002 niveles, |E| queda siempre entre 0,21 y 0,89 veces la cota superior.

**(T5) El bloque de primos grandes.** Σ_{p³ ≥ L} κ(p)/φ(p) = (1 − Π_Big)·K_big, con

  K_big = P(X ∈ C) + 𝔼[ν(X)].

Aquí X es un subconjunto aleatorio de los primos con p³ < L, cada primo dentro con probabilidad 1/(p−1) de forma independiente, y ν(n) = Σ_{e | n, e ∈ U} μ(e). Con capa prima, K_big = −P(X ⊆ C, |X| ≥ 2) = −Π_Pc·e₂⁺(C): es la interacción de **pares** de primos de capa.

### Refutado, con contraejemplos exactos (racionales)

**(F1) «E_largo es o(Q_c)».** Falso ya dentro de la región de la serie:
- **(71, 2213)**, nivel del marco A con capa prima {5, 7, 11, 13}: E_largo = −10287235918019459591/250892131869130752000 = **−0,1031·Q_c**.
- Más lejos: −0,266·Q_c en (199, 13 738), con capa prima de 7 primos; +0,302·Q_c en (593, 351 649), con u = 2 y capa compuesta.
- El rango −0,0003…−0,03·Q_c de los docs 142/143 era propio de las cuatro geometrías medidas, no una ley.

**(F2) «El signo negativo es estructural».** Falso fuera de la capa prima:
- **Primer contraejemplo de la malla: (53, 11 380), capa {77, 91}.** E_largo = +33952979208283/42643864682496000 = **+0,00187·Q_c**. Es justo por encima de L*(53) = 9626.
- En niveles del marco A: (61, 11 570) +0,0037·Q_c; (53, 19 972) +0,0017·Q_c; (71, 49 784) +0,0346·Q_c.
- En total, 5 118 de las 19 693 filas de barrido con capa compuesta dan E > 0.

**(F3) Vías del mecanismo descartadas** (§4.2):
- **El signo fibra a fibra:** F(d) > 0 siempre, y el signo es el de a(d).
- **El signo por estratos de ω(d):** se alternan, con masas de 11 a 70 veces |E| en los niveles de la tabla 4.1.
- **El signo n a n:** J(n) > 0 en 14 262 n de un nivel donde E < 0.
- **La «cancelación de Möbius» como causa universal:** en un compuesto de capa con ω par, el término de primer orden es (1+μ(c))h(c) = +2h(c) > 0, y de ahí nace el signo +.

### Conjeturas [P], con su evidencia

**(NEG-noU)** La parte de la frontera fuera de U es ≤ 0: Σ_{b ∈ ∂S∖U, p(b)³ < L} κ(b)/φ(b) ≤ 0.
- Se cumple en **49 766 de 49 766** filas con capa, incluidas 437 con algún κ(b) > 0 individual.
- Con (T2) daría **E_largo ≤ (1 − Π_Big)·K_big**: el único origen posible del signo + sería el bloque de primos grandes. En los datos, E > 0 ocurre siempre con ese bloque positivo (5 118 de 5 118).

**(NEG-3)** Si L ≥ z³ (no hay primos grandes) y C ≠ ∅, entonces E_largo < 0.
- Evidencia: **1 128 de 1 128** filas: 1 096 de un barrido dedicado de u ∈ [3, 4] con z ≤ 71, y 32 de los marcos y la escala.
- Se sigue de (NEG-noU) más (T2).

**(ESC)** A u fijo, E_largo(z, z^u) no tiende a 0 (en el rango medido es O(1)), luego **E_largo/Q_c ≍ log z**, porque Q_c log z → C_Q = 1,7225.
- Con u = 2,2: E ≈ +0,04…+0,07 para z ∈ [127, 331]. Con u = 2,5: E ≈ +0,009…+0,015 para z ∈ [71, 151].
- Mecanismo: P(X ∈ C) se estabiliza en ≈ 0,16 (u = 2,2) y ≈ 0,25 (u = 2), porque la capa compuesta carga una fracción fija de la medida de X.

### El lema mínimo que falta

**Para el signo en general no hay lema posible:** (F2) lo refuta. El criterio exacto es éste (§5):

  E_largo = (1 − Π_Big)·K_big + B_U + B_noU,  con B_U ≤ 0 [T].

**Para (NEG-3) y la cota E_largo ≤ (1 − Π_Big)·max(K_big, 0) falta exactamente (NEG-noU).** Las vías intentadas no la dan:
- En los κ(b) > 0 fuera de U, la positividad viene de A⁻(b) > 0 con A⁺(b) = 0. Es una suma *alterna* sobre las compleciones inferiores de b.
- La desigualdad de Rosser (válida para conjuntos cerrados hacia abajo, como S) no controla esas sumas, porque U es cerrado hacia *arriba*.
- Lo que haría falta es compensar cada b positivo con elementos de ∂S ∖ U de κ negativo (la suma total fuera de U siempre sale ≤ 0). No la tengo.

---

## 1. Definiciones y la identidad de frontera (T1)

### Notación

Uso las definiciones del doc 144 §1/§3 y del 148 §3.2:
- **Base:** allow = {primos 5 ≤ p < z}; enum = libres de cuadrados sobre allow; λ posicional (doc 146 §1).
- **Capa:** C = C(z, L) por el predicado del doc 148 §3.2.
- **U** = {n ∈ enum : ∃ c ∈ C, c | n}.
- **Fibra:** F(d) = Σ 1/φ(r′) sobre r′ ∈ enum, r′ > 1, (r′, d) = 1, r′ ∉ C, λ(r′d) ≥ L, r′d ∈ U.
- **Peso:** a(d) = μ(d)/φ(d).
- **Normalización:** Q_c = ∏_{allow}(1 − 1/(p−1) + 1/(p−1)²).

Además:
- **Primos de trabajo:** Pc = {p ∈ allow : p³ < L} y Big = allow ∖ Pc.
- **Restricciones de primos:** P_{<y} y P_{>y} son los primos de allow por debajo y por encima de y.
- **Productos de criba:** Π_{<y} = ∏_{p ∈ P_{<y}}(1 − 1/(p−1)), y Π^{(c)}_{<y} es el mismo producto sin los p | c.
- **Productos totales:** Π_Pc, Π_Big y Π_full = Π_Pc·Π_Big son los productos de (1 − 1/(p−1)), y G_Big = ∏_{Big} p/(p−1).

**Paso 0 (doc 148 §3.1).** λ es monótona bajo divisibilidad. Si λ(d) ≥ L, la condición λ(r′d) ≥ L se cumple sola. En la población larga queda

  F(d) = Σ_{r′ ⊥ d, r′ ∉ C∪{1}, r′d ∈ U} 1/φ(r′).

### Tres hechos de S

**(a) S es cerrado por prefijos.** Si d ∈ S, entonces d/p(d) ∈ S: quitar el menor primo no aumenta λ.

Por tanto, cada d ∉ S se escribe **de modo único** como d = b·e, donde:
- b ∈ ∂S es el prefijo más corto de d (sus primos mayores) que no está en S;
- e es el producto de los primos de d menores que p(b).

Ese b es el **prefijo de Rosser** de d.

**(b) Todo b ∈ ∂S tiene ω(b) impar, luego μ(b) = −1.** Sea b = x₁⋯x_r en orden decreciente, con b′ = b/x_r ∈ S, y supongamos r par:
- Los términos posicionales de b en posiciones impares son los de b′, y todos son < L.
- El producto cumple b = b′·x_r < b′·x_{r−1}² ≤ (término de la posición r−1 de b′) < L.
- Luego λ(b) < L y b ∈ S, contra la hipótesis. ∎

**(c) S = V⁺(L).** λ(d) < L equivale a x_m²(x₁⋯x_m) < L para todo m impar, junto con d < L, y esta última está implicada por las anteriores. Es el soporte de Nathanson con β = 2 (`in_Vplus` del doc 109).

### Teorema (T1)

Para todo b ∈ ∂S:

  Σ_{e ⊆ P_{<p(b)}} a(be)·F(be) = κ(b)/φ(b),

con
- A⁺(b) = Σ_{e ⊆ P_{>p(b)} ∖ b, be ∈ U} 1/φ(e),
- A⁻(b) = Σ_{e ⊆ P_{<p(b)}, be ∈ U} μ(e)/φ(e),
- A^C(b) = Σ_{c ∈ C, (c,b)=1} Π^{(c)}_{<p(b)}/φ(c),

y κ(b) = A⁻(b) + A^C(b) − A⁺(b). Sumando sobre b (partición por (a)) sale E_largo = Σ_{b∈∂S} κ(b)/φ(b).

**Prueba.** μ(be) = −μ(e) por (b), y φ(be) = φ(b)φ(e). En F(be) separo los r′ excluidos, r′ = 1 y r′ = c ∈ C (todo c·be está en U):

  Σ_e a(be)F(be) = −(1/φ(b)) Σ_e (μ(e)/φ(e)) [ Σ_{r′ ⊥ be, r′be ∈ U} 1/φ(r′) − [be ∈ U] − Σ_{c ∈ C, c ⊥ be} 1/φ(c) ].

Hay tres piezas:
- **El segundo sumando** da exactamente A⁻(b).
- **El tercero:** intercambiando sumas, Σ_{c ⊥ b}(1/φ(c))·Σ_{e ⊥ c} μ(e)/φ(e) = Σ_{c ⊥ b} Π^{(c)}_{<p(b)}/φ(c) = A^C(b).
- **El primero:** parto r′ = r′_<·r′_>, con primos bajo y sobre p(b), y llamo m = e·r′_< ⊆ P_{<p(b)}. La condición de U depende solo de b·m·r′_>, así que la suma sobre e | m de μ(e) vale [m = 1]. Sobrevive Σ_{r′_>: br′_> ∈ U} 1/φ(r′_>) = A⁺(b).

Con el signo −1 delante: −(A⁺ − A⁻ − A^C)/φ(b) = κ(b)/φ(b). ∎

**Verificación:**
- 1 023 de 1 023 prefijos de 10 niveles (241 715 fibras largas) cumplen la identidad en racionales, contra las fibras de la ruta directa recorridas una a una (`salida_e_largo_prefijos.txt`).
- E por la suma de frontera coincide con las otras dos rutas en todos los niveles (§2).

### Descripción finita

**Los primos grandes.** Un p ∈ Big está en ∂S (p³ ≥ L) y tiene A⁺(p) = 0: ningún elemento de capa usa primos ≥ L^{1/3}. Además A⁻(p) y A^C(p) factorizan con el producto Π_{Big<p}. Así κ(p) = Π_{Big<p}·K_big, con K_big definido sobre el retículo de Pc, y por telescopio Σ_{p∈Big} Π_{Big<p}/(p−1) = 1 − Π_Big.

**El resto de la frontera.** Todo b ∈ ∂S compuesto vive en el retículo de Pc, porque b/p(b) ∈ S ⊆ retículo(Pc).

Por tanto E_largo depende de z solo a través de:
- C y Pc;
- dos números: G_Big (que aparece en A⁺) y Π_Big.

---

## 2. Cobertura y validación: tres rutas exactas

Uso tres rutas para E_largo, y una cuarta solo con capa prima:
- **(R1) Directa:** recorre todo enum y todos los pares (n, r′), sin frontera ni retículo.
- **(R2) Retículo sobre Pc:** E = −G_Big·Σ_{n∈U} σ_S(n)/φ(n) − [Π_Big·Σ_{n∈U} μ(n)/φ(n) − Σ_{n∈U∩S} μ(n)/φ(n)] − Σ_{c∈C} W(c)/φ(c), donde σ_S(n) = Σ_{d|n, d∈S} μ(d) y W(c) = Σ_{m⊥c, m∉S} μ(m)/φ(m). Las sumas de retículo se hacen con transformadas de subconjuntos en enteros exactos.
- **(R3) Suma de frontera:** Σ_{b∈∂S} κ(b)/φ(b).
- **(R4) Fórmula cerrada de §3:** solo productos.

**Generados = chequeados en todo; ningún submuestreo.**

| Prueba | Conjunto | Generados = chequeados | Resultado |
|---|---|---|---|
| A. Seis niveles de los docs 142–144 | (53,2585), (53,2745), (53,2922), (53,3122), (53,53⁵//5), (61,3450) | 6 niveles; 1 508 650 / 1 396 694 ×3 / 1 429 456 / 12 672 662 pares | R1 = R2 = R3 en racionales; E_largo/Q_c, ℬ_ext^{ne}/Q_c y ℬ_ext^{ext}/Q_c iguales a lo publicado a 6 decimales: **6/6** |
| B. R1 contra R2 y R3 | todos los niveles de los marcos A con z ∈ {17, 23, …, 59, 61} (60 por z) | 660 niveles; ≈ 1,01·10⁹ pares (n, r′) | **0 discrepancias** |
| C. Grupos de fibras (ω, λ/L, U) | 8 niveles, suma fibra a fibra de R1 | todas las fibras largas | idénticos grupo a grupo |
| D. Partición por prefijo de Rosser | 10 niveles (lista en `salida_e_largo_prefijos.txt`) | 1 023 prefijos; 241 715 fibras largas | **1 023/1 023** iguales |
| Barridos R2 = R3 | malla 53 075 · marcos 780 · escala 433 · u ∈ [3,4] 1 320 | **55 608 niveles** | **0 discrepancias** |
| Capa prima: R4 = R2, κ(b) ≤ 0 en cada b, cotas | todos los niveles de capa prima no vacía de los barridos | 30 002 niveles; **1 753 289 elementos b** uno a uno | 30 002/30 002 en todo |

Qué cubre cada barrido:
- **Malla:** la rejilla del doc 147, ampliada a 12 valores de z.
  - z = 53 con L ∈ [626, 4000] de 1 en 1 y [4005, 20000] de 5 en 5.
  - z ∈ {43, 61, 71, 79, 89, 97, 101, 151, 211, 307, 503, 1009} con L ∈ [626, 20000] de 5 en 5.
- **Marcos:** el marco A completo, 60 niveles L = ⌊z⁵/s⌋ por z. Los s son los 60 primos log-uniformes de [z, z^{10/3}) de la regla del doc 109; es la definición del marco, no un submuestreo mío.
- **Escala:** L = ⌊z^u⌋ con u ∈ {1,8; 2,0; 2,2; 2,5; 3,0; 4,0}, para todo z primo ≥ 17 mientras |Pc| ≤ 18.
- **u ∈ [3, 4]:** 120 L log-equiespaciados en [z³, z⁴], para z ∈ {29, 31, …, 71}. Es una rejilla que elegí yo, y lo declaro.

---

## 3. Capa prima: prueba de (T2) y (T3), fórmula cerrada y cota (T4)

### Lectura probabilística

Fijo b y llamo X_< a un subconjunto aleatorio de P_{<p(b)}, cada primo dentro con probabilidad g(p) = 1/(p−1) de forma independiente. Entonces:
- P(X_< = e) = Π_{<p(b)}·h(e), con h(e) = ∏_{p|e} 1/(p−2);
- A⁻(b) es 𝔼 de una suma de Möbius sobre los divisores de X_<;
- en A^C(b), cada sumando vale Π^{(c)}_{<p(b)}/φ(c) = P(X_< = c_<)·g(c_>), donde c_< y c_> son las partes de c bajo y sobre p(b).

### (T2), toda capa, b ∈ U

Como b ∈ U, A⁻(b) = Π_{<p(b)} = P(X_< = ∅) y A⁺(b) = ∏_{p > p(b), p ∤ b}(1 + g(p)).

Agrupo los c de A^C por su parte alta t = c_>:
- **t = ∅:** queda P(X_< ∈ C), un suceso disjunto de {X_< = ∅} porque 1 ∉ C. La suma de los dos es ≤ 1.
- **t ≠ ∅:** queda g(t)·P(X_< ∈ {c_< : c_< ∪ t ∈ C}) ≤ g(t).

Luego A⁻ + A^C ≤ 1 + Σ_{∅ ≠ t ⊆ P_{>p(b)} ∖ b} g(t) = A⁺, es decir κ(b) ≤ 0. ∎

En los datos: ningún κ(b) > 0 con b ∈ U en ningún nivel, y B_U ≤ 0 en 49 766 de 49 766.

### (T3), capa prima, b ∉ U

C es un conjunto de primos y b ⊥ C. Sean C_< y C_> los primos de C bajo y sobre p(b), y x_q = 1/(q−2), y_q = 1/(q−1). Las tres piezas valen:
- A⁻(b) = −P(∅ ≠ X_< ⊆ C_<);
- A^C(b) = P(X_< ∈ C_<, |X_<| = 1) + P(X_< = ∅)·Σ_{C_>} y_q;
- A⁺(b) ≥ Σ_{q ∈ C_>} y_q, porque e tiene que llevar un primo de C_>.

Por tanto

  κ(b) = −P(X_< ⊆ C_<, |X_<| ≥ 2) − [A⁺(b) − P(X_< = ∅)Σ_{C_>} y_q] ≤ 0. ∎

Los primos grandes son el caso C_< = C, C_> = ∅. Ahí κ(p) = −Π_{<p}·e₂⁺(C), con e₂⁺(T) = ∏_T(1+x_q) − 1 − Σ_T x_q, que es > 0 si |T| ≥ 2.

**Desigualdad estricta.** Si |C| ≥ 2, existe un primo grande:
- un primo de capa q cumple L/z^{3/2} < q < L^{1/3}, luego z > L^{4/9};
- |C| ≥ 2 obliga a L ≥ 876 por (C4) en q = 7, luego L^{4/9} ≥ 2L^{1/3};
- por Bertrand hay un primo en (L^{1/3}, 2L^{1/3}] ⊂ [L^{1/3}, z).

Ese primo aporta κ < 0. ∎

En los datos, E = 0 solo con |C| ≤ 1: **0 niveles con |C| ≥ 2 y E = 0**.

### Fórmula cerrada (R4), capa prima

Sean p₀ = p(b), G_>(b) = ∏_{p > p₀, p ∤ b} p/(p−1) y Π_< = Π_{<p₀}. Entonces

  E_largo = −e₂⁺(C)·(Π_Pc − Π_full)
    + Σ_{b ∈ ∂S∩U, b ⊆ Pc} [Π_<(1 + Σ_{C_<} x_q + Σ_{q ∈ C_>, q ∤ b} y_q) − G_>(b)]/φ(b)
    + Σ_{b ∈ ∂S∖U, b ⊆ Pc} [−Π_< e₂⁺(C_<) + Π_< Σ_{C_>} y_q − G_>(b)(1 − ∏_{C_>}(1 − 1/q))]/φ(b).

Coincide con R2 en racionales en **30 002 de 30 002** niveles.

Ejemplo, (53, 2745) con C = {11, 13}. ∂S ∩ retículo = {385, 455, 715, 1001}, todos en U, y el bloque grande vale −(1/99)(Π_Pc − Π_full). Con eso E/Q_c = −0,016077: es el «resto largo» de los docs 142/143/144, ahora con todas sus piezas a la vista (`salida_e_largo_niveles.txt`).

### Cota de dos lados (T4)

**Cota inferior.** Todos los κ son ≤ 0 y el bloque grande vale −e₂⁺(C)(Π_Pc − Π_full). Su valor absoluto es una cota inferior de |E|.

**Cota superior.** Por la prueba de (T3), |κ(b)| ≤ A⁺(b) + Π_{<p(b)}·e₂⁺(C). Además:
- Σ_b A⁺(b)/φ(b) = Σ_{n ∈ U} N_∂(n)/φ(n), con N_∂(n) = #{b ∈ ∂S : b | n, p(b) = p(n)}, la forma puntual de la desigualdad de Rosser σ_S(n) = [n = 1] + N_∂(n);
- Σ_{b∈∂S} Π_{<p(b)}/φ(b) = Σ_{d∈S} μ(d)/φ(d) − Π_full, el exceso del criba superior.

Una forma más gruesa, solo en términos de S, sale de Σ_{n∈U} N_∂(n)/φ(n) ≤ (∏_{allow} p/(p−1))·Σ_{d∈S} μ(d)/d − 1.

**Calidad de las cotas, sobre 30 002 niveles:**
- **Cota inferior / |E|:** mediana 0,61 (p90 0,84). Es la fracción de |E| que da el bloque grande.
- **|E| / cota superior:** mínimo 0,21, mediana 0,66, máximo 0,89. La superior nunca se pasa de 4,7 veces.

---

## 4. Punto 1 del encargo: caracterización exacta

### 4.1 Descomposiciones pedidas (fibras largas, todas, en unidades de Q_c)

| (z, L) | E/Q_c | ω=1 | ω=2 | ω=3 | ω=4 | ω=5 | d ∈ U | d ∉ U |
|---|---|---|---|---|---|---|---|---|
| (53, 2585) | −0,030007 | −0,2314 | +0,2880 | −0,0983 | +0,0127 | −0,0011 | +0,1442 | −0,1742 |
| (71, 2213) | −0,103107 | −0,4541 | +0,4901 | −0,1609 | +0,0242 | −0,0025 | +0,2826 | −0,3857 |
| (53, 11380) | +0,001871 | −0,0115 | +0,0570 | −0,0527 | +0,0100 | −0,0010 | −0,0161 | +0,0179 |
| (71, 49784) | +0,034564 | −0,0371 | +0,1985 | −0,1565 | +0,0330 | −0,0036 | −0,0858 | +0,1204 |
| (71, 25411681) | −0,001453 | — | — | −0,0015 | +0,0021 | −0,0023 | −0,0006 | −0,0008 |

| (z, L) | λ/L ∈ [1,2) | [2,4) | [4,16) | [16,256) | ≥ 256 | con primo ≥ L^{1/3} |
|---|---|---|---|---|---|---|
| (53, 2585) | — | −0,0041 | −0,0056 | −0,0021 | — | −0,0183 |
| (71, 2213) | — | — | −0,0130 | −0,0017 | — | −0,0884 |
| (53, 11380) | −0,0040 | −0,0028 | −0,0081 | −0,0004 | −0,00003 | **+0,0173** |
| (71, 49784) | −0,0161 | −0,0108 | −0,0093 | −0,0051 | −0,0002 | **+0,0761** |
| (71, 25411681) | −0,0004 | −0,0002 | −0,0005 | −0,0003 | −0,00005 | (no hay) |

Lectura:
- **Por ω(d), los estratos se alternan en signo** y cargan de 11 a 70 veces |E|. La masa absoluta de los grupos vale 1/0,047, 1/0,091, 1/0,014 y 1/0,081 veces |E|. E_largo es un residuo pequeño de una cancelación alterna, y esa cancelación **no decide el signo**.
- **Por λ(d)/L, todos los cubos del retículo son negativos en todos los niveles listados.** El único que puede ser positivo es «con primo ≥ L^{1/3}», y es **exactamente** el bloque de primos grandes de (T5): esas fibras tienen como prefijo de Rosser su primo mayor.
- **Por U**, las dos mitades tienen signos opuestos y se cancelan.

La partición que ordena el signo es la del **prefijo de Rosser** (T1).

### 4.2 La ley

**En la región de la serie, E es una función escalonada de L.**
- E depende solo de (S, C) y, a través de dos productos de Euler, de z.
- En z = 53, L ∈ [626, 9625], hay exactamente **14 escalones**, sobre 9 000 niveles generados = chequeados (`salida_e_largo_escalon53.txt`).

| L | C | E/Q_c |
|---|---|---|
| [626, 875] | ∅ | 0 |
| [876, 1331] | {7} | 0 |
| [1332, 1375] | {7} | −0,004877 |
| [1376, 1715] | {7, 11} | −0,015049 |
| [1716, 1929] | {5, 7, 11} | −0,065910 |
| [1930, 2197] | {7, 11} | −0,015049 |
| [2198, 2700] | {7, 11, 13} | −0,030007 |
| [2701, 4244] | {11, 13} | −0,016077 |
| [4245, 4913] | {13} | −0,009633 |
| [4914, 5015] | {13, 17} | −0,021153 |
| [5016, 6559] | {17} | −0,012368 |
| [6560, 6859] | ∅ | 0 |
| [6860, 7331] | {19} | −0,015208 |
| [7332, 9625] | ∅ | 0 |

El tamaño de E lo marca la geometría de la capa, sobre todo e₂⁺(C) (la interacción de pares), y no una potencia de log. Con 3 o 4 primos de capa, |E| ≈ 0,07–0,10·Q_c en el marco A.

**A u fijo** (`salida_e_largo_ley.txt`, L = ⌊z^u⌋; filas escogidas, todas exactas):

| u | z | \|C\| (primos) | E/Q_c | E | K_big | P(X∈C) |
|---|---|---|---|---|---|---|
| 1,8 | 79 / 199 / 557 / 887 / 1213 | 4(4) / 7(7) / 24(11) / 34(12) / 43(15) | −0,112 / −0,266 / −0,113 / +0,045 / +0,013 | −0,043 / −0,085 / −0,031 / +0,011 / +0,003 | −0,105 / −0,168 / +0,008 / +0,112 / +0,108 | 0,38 / 0,40 / 0,38 / 0,33 / 0,35 |
| 2,0 | 67 / 149 / 307 / 449 / 607 | 2(2) / 10(4) / 35(7) / 48(8) / 70(11) | −0,020 / +0,016 / +0,193 / +0,274 / +0,280 | −0,008 / +0,005 / +0,058 / +0,077 / +0,075 | −0,005 / +0,075 / +0,282 / +0,324 / +0,359 | 0,10 / 0,16 / 0,24 / 0,25 / 0,26 |
| 2,2 | 103 / 149 / 211 / 277 / 331 | 12(1) / 30(1) / 50(2) / 73(3) / 87(3) | +0,057 / +0,205 / +0,186 / +0,210 / +0,219 | +0,021 / +0,070 / +0,059 / +0,064 / +0,065 | +0,166 / +0,373 / +0,355 / +0,397 / +0,379 | 0,09 / 0,16 / 0,16 / 0,17 / 0,17 |
| 2,5 | 71 / 89 / 107 / 131 / 151 | 19 / 36 / 55 / 73 / 97 (0) | +0,028 / +0,034 / +0,027 / +0,042 / +0,027 | +0,011 / +0,013 / +0,010 / +0,015 / +0,009 | +0,19 / +0,23 / +0,24 / +0,24 / +0,24 | 0,08 / 0,09 / 0,10 / 0,10 / 0,10 |
| 3,0 | 31 / 47 / 67 | 3 / 24 / 68 (0) | −0,011 / −0,038 / −0,051 | −0,006 / −0,017 / −0,020 | (sin primos grandes) | — |

**Conjetura (ESC) [P].** Q_c·log z → C_Q = 3e^{−γ}∏_{p≥5}(1 + 1/(p−1)³) = 1,7225 (medido: 1,67–1,72 con z ≥ 43). La pregunta «¿decae como potencia de log?» tiene respuesta negativa en el rango medido: **lo que se estabiliza es E sin normalizar, no E/Q_c**.
- Con u = 2,2 y u = 2,5, E es aproximadamente constante en z. Eso da **E_largo/Q_c ≈ (c(u)/C_Q)·log z**, con c(2,2) ≈ +0,06 y c(2,5) ≈ +0,012.
- Con u = 2,0, E todavía sube lentamente.
- Con u = 1,8, E cambia de signo cada vez que entra un primo o un compuesto en la capa.
- Con u = 3,0, E < 0 y crece en módulo.

**Mecanismo:**
- La capa compuesta tiene «tamaño log z» en la medida de X: P(X ∈ C) se queda en ≈ 0,16 (u = 2,2) y ≈ 0,25 (u = 2,0).
- Con capa prima, en cambio, P(X ∈ C) ~ 1/log z.

**El salto de escala necesita un z mayor del que medí.** No doy constantes límite c(u): el rango de log z (4,2–7,1) no basta para fijarlas.

---

## 5. Punto 2 del encargo: el mecanismo del signo

**Lo demostrado.** El signo no se decide en las fibras ni en los n, sino en la **frontera del criba superior de Rosser**. Cada fibra larga tiene un prefijo b ∈ ∂S de longitud impar, y el grupo de fibras con prefijo b vale κ(b)/φ(b). Ahí actúan tres fuerzas:

1. **Compleciones superiores A⁺** (r′ con primos > p(b)): sin signo, porque el μ de la fibra no las ve. Empujan a −.
2. **Compleciones inferiores A⁻** (primos < p(b)): alternas, porque son el lado d de la fibra. Si b ∈ U se reducen a Π_{<p(b)} = P(X_< = ∅) ≤ 1.
3. **Exclusión de la capa A^C** (los r′ = c que (C2) retira): positiva, de primer orden en C.

- **En U [T]:** A⁺ domina a A⁻ + A^C por el argumento de sucesos disjuntos (T2).
- **Fuera de U, con capa prima [T]:** el primer orden de A⁻ y el de A^C se cancelan exactamente (1 + μ(q) = 0 para q primo). Queda el **término de pares** −P(X_< ⊆ C_<, |X_<| ≥ 2), negativo, más el exceso de A⁺.

**El bloque de primos grandes (T5)** es el caso extremo del anterior:

  K_big = Σ_n P(X = n)·[1_C(n) + ν(n)].

Para un c mínimo de capa, 1_C(c) + ν(c) = 1 + μ(c):
- vale 0 si c es primo (o tiene ω impar);
- vale **+2** si c es compuesto con ω par.

**Ahí nace el signo +.** En (53, 11 380), con C = {77, 91}, sale K_big = Π_Pc·[2h(77) + 2h(91) + h(1001)] = Π_Pc·41/495 = +0,0378 [T]. Su bloque, +0,0173·Q_c, supera a B_U + B_noU = −0,0154·Q_c.

**Vías refutadas** (con su cálculo exacto):
- **El signo como propiedad de cada fibra.** Falsa: F(d) > 0 para toda fibra (positividad del doc 130a §2), así que el signo de a(d)F(d) es el de μ(d). Los estratos por ω alternan (tabla 4.1).
- **El signo como «cancelación de Möbius entre estratos ω».** La cancelación existe (|E| es el 1–9 % de la masa alterna), pero su resto tiene los dos signos: (53, 11 380) y (71, 49 784) frente a (53, 2585) y (71, 2213).
- **El signo n a n.** Con J(n) = Σ_{d|n, d∉S, n/d∉C∪{1}} μ(d), J(n) > 0 en **14 262** de los 119 956 n ∈ U ∖ S del retículo de (71, 25 411 681), y en 582 de 6 220 en (53, 53⁵//5), aunque en ambos E < 0. Con capa prima, en cambio, ningún J(n) > 0 en los 4 niveles probados. La unidad correcta es b, no n.
- **La geometría de λ(d)/L.** No decide el signo: todos los cubos del retículo son negativos en todos los niveles listados, y el único que cambia de signo es el de los primos grandes.

---

## 6. Punto 3 del encargo: demostración, cota y lo que falta

**Demostrado:**
- (T1)–(T5) arriba.
- En la región de la serie (doc 148: z ≤ 91 ∧ L < L*(z)):

  **ℬ_ext^{ne} = S_corto + E_largo, con E_largo ≤ 0 [T]** (< 0 si |C| ≥ 2),

  y E_largo en forma cerrada (R4) con la cota de dos lados (T4). La reescritura del doc 144 queda **sin término de error**: las dos piezas son finitas y exactas.

**Refutado:**
- «o(Q_c)» y «signo estructural», como enunciados generales (§0, F1 y F2).
- Dentro de la región de la serie, «o(Q_c)» también es falso: (71, 2213) da −0,103·Q_c.

**Lo que falta, como enunciado exacto:**

> **(NEG-noU)** Para todo nivel (z, L): Σ_{b ∈ ∂S ∖ U, p(b)³ < L} κ(b)/φ(b) ≤ 0.

Consecuencias, por (T1)+(T2):
- **E_largo ≤ (1 − Π_Big)·K_big;**
- **(NEG-3):** si L ≥ z³, E_largo ≤ 0;
- E_largo > 0 exige K_big > 0, es decir, que la característica de cubrimiento de la capa sea positiva.

Lo verifiqué en 49 766 de 49 766 filas, incluidas 437 con κ(b) > 0 individuales, que la suma absorbe. Por qué las vías intentadas no lo dan:
- (T2) usa que, si b ∈ U, todas las compleciones inferiores son admisibles. Fuera de U solo lo son las que completan un elemento de capa, y su suma alterna A⁻(b) puede ser > 0.
- La desigualdad de Rosser controla sumas de Möbius sobre conjuntos **cerrados hacia abajo** (S). {e : be ∈ U} es cerrado hacia **arriba**, y su suma alterna no tiene signo propio.
- Haría falta un emparejamiento entre fronteras: cada b ∉ U con A⁻(b) > 0 tendría que compensarse con elementos b′ ∉ U de κ negativo. La suma total fuera de U sale siempre ≤ 0, pero ese emparejamiento no lo he encontrado.

**Para la ley (ESC) falta la asintótica de K_big** a u fijo: la característica de cubrimiento P(X ∈ C) + 𝔼[ν(X)] de una capa definida por λ. No hay fórmula de producto, porque U no es multiplicativo.

---

## 7. Qué cambia en la cadena (propuesta)

1. **En la región de la serie**, el «único error» del doc 144 §4 se convierte en un término exacto con signo demostrado. Cierra en esa región el hueco (v) del doc 144 §5 que tocaba a E_largo, sin hipótesis nuevas.
2. **Fuera de la capa prima** (L ≥ L*(z)), E_largo no puede tratarse como error:
   - cambia de signo y no es o(Q_c);
   - su parte positiva está **localizada** (conjetura NEG-noU, 49 766/49 766) en el bloque de primos grandes (1 − Π_Big)·K_big.
   El objeto a estudiar en (NET-CUT″) para la capa compuesta es K_big.
3. **Frentes de otros brazos:** no los toco. No uso B_D(t), DIST-LOC, la cadena de auditorías ni (NET-CUT″) más allá de la reescritura del doc 144, que es la que define E_largo.

---

## 8. Reproducción

Desde `numerico/`:

  python e_largo_claude_code.py todo

Modos: `validacion`, `prefijos`, `malla`, `marcos`, `escala`, `u34`, `capa_prima`, `niveles`, `escalon53`, `ley`.

- **Requisitos:** Python ≥ 3.10 y numpy, usado solo para los arreglos del retículo; los enteros exactos van en `dtype=object`.
- **Tiempos en esta PC** (i7-12700K):
  - `validacion` ≈ 7 min (la ruta directa recorre 10⁹ pares) y `prefijos` ≈ 7 min;
  - cada barrido, 1–2 min;
  - el resto, segundos.
- **Salidas:** cada TSV termina con su línea de `niveles chequeados` y `discrepancias`.

*Goldbach fuerte sigue abierta. Lo demostrado aquí es una identidad finita para un término de la reescritura del doc 144 y su signo en la región de capa prima; no afirma nada sobre r(N).*
