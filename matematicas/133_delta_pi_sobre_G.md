# Doc 133 — Formulación del problema abierto: el límite de
# δ/Π sobre la familia 𝒢 = {r = q·p}

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), continuación
de los docs 118a, 130a, 131 y del segundo informe de Claude
Code ((EXT-NET)/(NEG-δ) a escala, en contraste).
**Naturaleza:** formulación y análisis estructural desde las
definiciones de la serie. No hay cómputo pesado nuevo; la
única verificación nueva es exacta y pequeña (§2).
**Etiquetas:** [T] = derivado paso a paso de las definiciones
citadas, [M] = medición en ventana, [P] = pendiente/conjetural.

> **Fe de erratas (2026-11-29, ver doc 135).** Tres
> correcciones de la auditoría de Lumina Chat: (1) la
> frase «todo el contenido vive en el error de
> truncación» (§§2–3) debe matizarse — las fibras
> completas sumadas sobre la ventana son ≍ Π(qp) en
> escala, no despreciables; (2) la lista ordenada
> correcta es A↓, p, B↓, q, C↓ — q no encabeza la
> lista (§3 (ii) corregido); (3) el anillo A_q queda
> degradado como dominante en la ventana q₁³ ≥ L.
> El texto original se conserva sin tocar.

## 0. La pregunta exacta

Fíjense un primo q ≥ 5, niveles L ∈ ℒ_A con u_L → 5/3, y
primos p con x_p := log p/log z ∈ (1/6, 5/9), p ≠ q, tales
que r = q·p ∈ capa(L) (u_r ∈ [1, 3/2), Π(r) < 1/2,
V̂⁽ʳ⁾ ≠ {1}). La familia de esos r es la 𝒢 del informe de
Claude Code. **Pregunta:** cuando z → ∞ por tales niveles,

  ¿δ(r)/Π(r) → 0? ¿a qué velocidad? ¿o lim inf > 0,
  con límite L_q > 0?

**Por qué es LA pregunta [T, condicional].** Por el doc
118a §1, Π(r)/φ(r) = Π_full·g(r) con
g(r) = ∏_{p|r} 1/(p−2), y Q_c = Π_full·M_full con
M_full(z) → M_∞ ∈ [1,16181601, 1,16182763]. Como
ℬ_ext = Σ_capa δ/φ (doc 129a, corolario [T]),

  ℬ_ext/Q_c = Σ_{r ∈ capa} (δ(r)/Π(r)) · g(r)/M_full.   (∗)

La masa g de 𝒢 diverge [T]: Σ_{r ∈ 𝒢} g(r) ≥
log(10/3)·(ln ln z − O(1)) — el factor log(10/3) =
log((5/9)/(1/6)) es la suma de Mertens sobre x_p ∈ (1/6, 5/9)
y el ln ln z viene del cofactor libre, el mecanismo del doc
118a §3. Supónganse (EXT-NET) (ℬ_ext ≤ C·Q_c en todo nivel)
y un control de la parte negativa Σ_capa δ⁻/φ ≤ C⁻·Q_c
(eso es (NEG-δ)). Entonces, separando δ = δ⁺ − δ⁻ en (∗),

  Σ_{r ∈ 𝒢} (δ⁺(r)/Π(r))·g(r)
    ≤ M_full·(ℬ_ext + Σ δ⁻/φ)/Q_c ≤ M_∞(C + C⁻) + o(1),

mientras Σ_𝒢 g → ∞: **el promedio de δ⁺/Π sobre 𝒢 con
peso g tiende a 0** [T, bajo (EXT-NET) + (NEG-δ)].

**La medición va en contra [M].** Claude Code mide δ/Π
sobre 𝒢 sin decaer: r = 35 pasa de 0,60 (z bajo) a 0,99
(z = 15601) y r = 55 de 0,84 a 0,96, con la media de capa
δ/Π oscilando en 0,44–0,71 sin tendencia hasta z = 25013;
mi contraste independiente da δ/Π(77) = +0,7488 exacto en
z = 97. Si ese comportamiento persiste, al menos una de
(EXT-NET), (NEG-δ) es falsa. Este doc localiza, desde las
definiciones, **dónde** tendría que vivir la persistencia:
en el error de truncación de las fibras (§§2–3), y formula
los dos lemas que la decidirían (§4). No se declara
(EXT-NET) falsa: la cota inferior uniforme δ/Π ≥ c sobre
𝒢 es exactamente lo que falta.

## 1. Las dos agrupaciones de fibras y su dualidad

Los términos elementales son los mismos: fracciones con
signo ±1/φ(·) sobre pares divisor/complemento del retículo
de divisores de cada n, gobernados a n fijo por la
identidad C del doc 128a, Σ_{d | n} μ(d) = [n = 1]. Sobre
ese conjunto finito de términos hay dos particiones
distintas, y «dónde vive la cancelación» es una propiedad
de la partición, no de la suma.

**(a) Por complemento d″ fijo (doc 130a).** Los términos de
ℬ_ext^{ne} se agrupan por pares (n, r′) con el mismo
d″ = n/r′. La fibra es F(d″) = Σ_{r′ ∈ A(d″)} 1/φ(r′) ≥ 0
[T]: todos los pesos internos son positivos y el signo
vive entero en el factor externo a(d″) = μ(d″)/φ(d″). En
esta partición ninguna fibra cancela internamente [T,
130a §2]; toda cancelación es ENTRE fibras, de tipo
Mertens en d″.

**(b) Por primo mayor q₁ fijo (doc 131).** Para conductor
r fijo, los términos de M(r) − P(r) =
Σ_{d′ ∈ Out(r)} (−μ(d′))/φ(d′) se agrupan por el primo
mayor q₁ de d′. Escribiendo d′ = q₁·d″ con primos de d″
menores que q₁, μ(d′) = −μ(d″) y φ(d′) = (q₁−1)φ(d″), la
fibra de q₁ aporta

  (1/(q₁−1)) · T_r(q₁),
  T_r(q₁) := Σ_{d″ ∈ D_r(q₁)} μ(d″)/φ(d″),              (†)

donde D_r(q₁) es el conjunto de d″ admisibles (libres de
cuadrados, primos < q₁, coprimos con r, con q₁d″ en la
contabilidad de Out(r)). Aquí el signo vive DENTRO de la
fibra: T_r(q₁) es una suma alternante, y M y P no se
estudian por separado sino conjuntamente — es la suma que
el teorema de fibras del doc 131 acota por abajo en
conductores primos para refutar (P-NEAR).

**Por qué no se contradicen [T].** Son particiones
distintas de conjuntos finitos de términos con signo; la
suma total de cada partición es la cantidad reordenada en
su dominio, y ninguna afirmación de una es una afirmación
sobre las fibras de la otra. El teorema del 130a dice que
las fibras de (a) son signo-definidas — no dice nada de
las de (b). El teorema del 131 dice que, en conductores
primos, las fibras de (b) caen enteras en Near — una
afirmación de contención, no de cancelación. La pregunta
de cancelación en la partición (b) es exactamente el
tamaño de T_r(q₁), y es la que abre la §2: en la fibra
COMPLETA la cancelación de Möbius sí actúa y T → 0; todo
el contenido está en lo que los cortes del marco quitan.

## 2. La fibra completa y su producto; el error de truncación

Sea 𝒟(S) = {d″ libres de cuadrados : p | d″ ⇒ p ∈ S}.

**Producto de la fibra completa [T].** Para S finito,

  Σ_{d″ ∈ 𝒟(S)} μ(d″)/φ(d″) = ∏_{p ∈ S} (1 − 1/(p−1)).

*Derivación:* μ/φ es multiplicativa sobre libres de
cuadrados y 𝒟(S) es cerrado por productos de subconjuntos
disjuntos de S; la suma factoriza como
∏_{p ∈ S} (1 + μ(p)/φ(p)) = ∏_{p ∈ S} (1 − 1/(p−1)). ∎
*Verificación exacta (nueva, pequeña):* S = {5, 7, 11}:
ambos lados 9/16; S = {5, 7, 11, 13}: 33/64;
S = {5, …, 19}: 935/2048; diferencia exactamente 0 en los
tres casos (enumeración de los 2^|S| valores de d″).

**Comportamiento al crecer S [T, vía Mertens].** Con
S = 𝒫_{<q₁} = {p ∈ 𝒫 : p < q₁} (𝒫 = primos ≥ 5),

  T_full(q₁) := ∏_{p < q₁} (1 − 1/(p−1))
             = ∏_{p < q₁} (p−2)/(p−1).

El factor se reescribe (p−2)/(p−1) = (1 − 1/p)·
(1 − 1/(p−1)²), y ∏_p (1 − 1/(p−1)²) converge a una
constante C₂ ∈ (0, 1) porque Σ_p 1/(p−1)² < ∞. Por
Mertens sobre 𝒫, ∏_{p < q₁} (1 − 1/p) ≍ 1/ln q₁. Luego

  T_full(q₁) ≍ 1/ln q₁ → 0.

Excluir los primos que dividen a r (un conjunto finito)
multiplica por factores fijos (1 − 1/(p−1))⁻¹: con
T_full(q₁; r) denotando el producto sobre p < q₁, p ∤ r,
sigue T_full(q₁; r) ≍ 1/ln q₁. **Conclusión estructural
[T]: en la fibra completa la cancelación de Möbius SÍ
actúa — T → 0 a velocidad 1/ln q₁ — para cualquier r.**

**El error de truncación como objeto exacto [T].** La
fibra real D_r(q₁) ⊆ 𝒟(𝒫_{<q₁} ∖ {p : p | r}) impone,
además, que q₁d″ pase los cortes de la contabilidad de
Out(r). Defínase

  Err_r(q₁) := T_full(q₁; r) − T_r(q₁)
             = Σ_{d″ excluidos} μ(d″)/φ(d″),

una suma finita exacta con signo, sin aproximación.
Partiendo el conjunto excluido por el primer corte que
muerde, en el orden fijo (tamaño, V, V̂):

  Err_r(q₁) = Err^{tam}_r(q₁) + Err^{V}_r(q₁)
              + Err^{V̂}_r(q₁),

con Err^{tam} = suma sobre d″ con r·q₁·d″ ≥ L;
Err^{V} = suma sobre los restantes con q₁d″ ∈ V⁽ʳ⁾;
Err^{V̂} = suma sobre los restantes con q₁d″ ∈ V̂⁽ʳ⁾.
Por (†), la aportación de la fibra q₁ a M(r) − P(r) es

  (1/(q₁−1)) · [ T_full(q₁; r) − Err_r(q₁) ],

y como T_full → 0, **todo el contenido de δ/Π sobre 𝒢
— en particular cualquier no-decaimiento — vive en
Err**, fibra a fibra. La §3 descompone Err para r = qp.

## 3. δ(qp) en la agrupación (b): qué se trunca y por qué

Por el doc 122a, δ(r) = E_Rem(r) + M(r) − P(r) [T].
Aplicando (†) con r = qp:

  δ(qp) = E_Rem(qp)
          + Σ_{q₁} (1/(q₁−1)) · T_{qp}(q₁),             (‡)

la suma sobre primos q₁ ≠ q, p con fibra no vacía.
Sustituyendo T_{qp} = T_full − Err_{qp} (§2):

  δ(qp) = E_Rem(qp)
          + Σ_{q₁} (1/(q₁−1)) · T_full(q₁; qp)
          − Σ_{q₁} (1/(q₁−1)) · Err_{qp}(q₁).

**Piezas completas (cancelan por §2).** El segundo término
es la parte de fibras completas: cada T_full(q₁; qp) ≍
1/ln q₁ [T], con el factor de exclusión de los primos de
qp absorbido en la constante. Ninguna fibra completa
puede sostener un δ/Π que no decae: su aportación por
fibra decae como 1/((q₁−1) ln q₁). [T, módulo la suma en
q₁, que es finita en cada nivel.]

**Qué cambia frente al conductor primo (doc 131).** En
r = p₀ primo, el teorema de fibras muestra que sobre la
ventana 𝒬 los cortes V y V̂ no excluyen nada (el mecanismo
q₁³ ≥ L sobre la lista fusionada de p₀q₁d″) y solo muerde
el corte de tamaño, con presupuesto d″ < L/(p₀q₁). Para
r = qp hay dos cambios estructurales:

  (i) **Presupuesto dividido por q.** El corte de tamaño
      es d″ < L/(q·p·q₁): a igual p y q₁, el rango de d″
      admisible es q veces menor que en el caso primo.
  (ii) **El corte V̂ con q en la cabeza de la lista.** λ y
      las pertenencias a V, V̂ se evalúan sobre la lista
      fusionada de qp·q₁·d″, donde q ocupa la primera
      posición y desplaza una posición a todos los primos
      posteriores. El argumento de contención del doc 131
      (que sobre 𝒬 daba Err^{V} = Err^{V̂} = 0) está
      probado para la lista de un primo; con q en la
      cabeza hay que rehacerlo, y el desplazamiento de
      posiciones es exactamente donde puede fallar.

**Pieza truncada dominante candidata [P].** El anillo de
tamaño entre los dos presupuestos:

  A_q(q₁) := Σ_{d″ ∈ 𝒟_{q₁}, L/(qpq₁) ≤ d″ < L/(pq₁)}
               μ(d″)/φ(d″)
           = S(L/(pq₁); q₁) − S(L/(qpq₁); q₁),

donde S(x; q₁) := Σ_{d″ ∈ 𝒟_{q₁}, d″ < x} μ(d″)/φ(d″) es
la suma parcial de la fibra. S interpola entre S = 1 a
x = 1 y S → T_full(q₁) ≍ 1/ln q₁ al crecer x por el rango
de la fibra: la cancelación de Möbius es un fenómeno de
la suma *completa*, y un segmento inicial corto aún no ha
cancelado. En el régimen de 𝒢 (u_L → 5/3, x_p ∈ (1/6,
5/9), q₁ hasta la parte alta de su ventana) la altura
inferior L/(qpq₁) puede ser ≍ z^θ con θ pequeño, o
incluso O(1): ahí S(L/(qpq₁); q₁) es un segmento inicial
de tamaño O(1), no la cola 1/ln q₁, y A_q(q₁) hereda ese
tamaño O(1) con su signo. La aportación candidata a δ(qp)
es Σ_{q₁} (1/(q₁−1))·A_q(q₁). Segunda candidata:
Err^{V̂}_{qp}, el bloque excluido por el desplazamiento
de posiciones de (ii), sin forma cerrada hoy. E_Rem(qp)
es una pieza aparte, no generada por fibras; en ventana
sus elementos tienen ω ≤ 2 y E_Rem ≤ 0 para L/r ≤ 27625
[T, docs 125–128], así que no explica por sí sola un
δ/Π > 0 que no decae en ese rango, pero tampoco está
probado que sea o(Π(qp)) en general: queda como pieza
secundaria a vigilar.

**Pregunta reducida [P].** ¿Es
Σ_{q₁} (1/(q₁−1))·[A_q(q₁) + Err^{V̂}_{qp}(q₁)]
≍ L_q·Π(qp) con L_q > 0 a lo largo de 𝒢, o es o(Π(qp))?
Eso es todo lo que queda de la banda alta por esta vía.

## 4. Los dos lemas que lo cerrarían: (TRUNC-G)

**(TRUNC-G-MAIN) — dirección (i), término principal.**
*Enunciado buscado:* existen q fijo, c_q > 0 y una
subfamilia de la ventana de q₁ de masa de Mertens
relativa positiva tales que, a lo largo de los niveles
de 𝒢,

  Σ_{q₁} (1/(q₁−1)) · [A_q(q₁) + Err^{V̂}_{qp}(q₁)]
    ≥ c_q · Π(qp) · (1 − o(1)),

*con las hipótesis de control explícitas:* las piezas
restantes de (‡) — fibras completas, Err^{tam} fuera del
anillo A_q, Err^{V} — suman o(Π(qp)), y
E_Rem(qp) ≥ −o(Π(qp)).
*Consecuencia si se prueba:* lim inf δ(qp)/Π(qp) ≥
L_q := c_q > 0 sobre una subfamilia de 𝒢 de masa g
divergente; por el forzamiento de la §0 [T], eso
contradice (EXT-NET) + (NEG-δ): **(EXT-NET) sería
falsa [T]** (y con ella la pareja mínima del doc 131;
(BAND-δ-HI′) necesitaría otra ruta).

**(TRUNC-G-TAIL) — dirección (ii), colas de Mertens.**
*Enunciado buscado:* uniformemente en r = qp ∈ 𝒢 y en
q₁, el error de truncación está dominado por colas:

  |Err_{qp}(q₁)| ≤ cola Mertens(q₁) + términos sumables
  contra los pesos 1/(q₁−1) y la masa g,

de modo que δ(qp)/Π(qp) = O(1/ln ln z) (o mejor)
uniformemente sobre 𝒢.
*Consecuencia si se prueba:* el obstáculo identificado
en este doc se disuelve — el promedio de δ⁺/Π sobre 𝒢
sí puede tender a 0 — y la pareja (EXT-NET) + (NEG-δ)
revive como frente vivo. Ojo: (TRUNC-G-TAIL) por sí solo
NO prueba (EXT-NET); quedaría pendiente la estimación
entre fibras de (NET-CUT″) del doc 130a en la partición
(a). Lo que hace es retirar la única obstrucción con
nombre propio que hoy pesa contra la pareja.

Los dos lemas son excluyentes en su conclusión sobre
δ/Π y ambos tienen hipótesis exactas: (i) exige exhibir
el término principal del anillo; (ii) exige uniformidad
en (r, q₁) de las colas. Ninguno está probado; ambos son
[P]. La disyunción (TRUNC-G-MAIN) ∨ (TRUNC-G-TAIL) es,
a día de hoy, el contenido completo de la pregunta de
la §0.

## 5. Estado y división del trabajo

**Medición (Claude Code, en curso).** Su encargo vigente
mide la ley de δ/Π por q fijo con la descomposición
δ(qp) = E_Rem + M − P. Lo que esa medición SÍ discrimina
entre (i) y (ii): el tamaño y la velocidad del total por
q, y qué pieza gruesa (E_Rem frente a M − P) carga el
no-decaimiento si lo hay. Lo que NO discrimina sin una
pasada adicional: A_q frente a Err^{V̂}_{qp} dentro de
M − P — eso requiere la medición resuelta por fibra q₁
de Err, un posible encargo siguiente si la ley por q
confirma el no-decaimiento.

**Teoría (esta línea).** Dos frentes concretos: (α)
evaluar las sumas parciales S(x; q₁) y el término
principal del anillo A_q(q₁) en el régimen de 𝒢;
(β) rehacer el argumento de contención del doc 131 con
q en la cabeza de la lista fusionada, para acotar o
exhibir Err^{V̂}_{qp}.

**Inventario (H2).** Sin cambios salvo la subordinación
explícita: **(EXT-NET) y (NEG-δ) quedan subordinadas a
(TRUNC-G)** — la pareja vive o muere con la disyunción
de la §4. El resto del inventario queda como en el
doc 132: (FC-2) [P]; (NET-CUT″) [P] en su forma
entre-fibras; (BAND-LOW-NONDEG) [P]; (SLAB-V′) [P] con
(POS), estrato 5 [T]; (EREM-SIGN′) fuera de la ruta del
neto.

*Goldbach fuerte sigue abierta. (EXT-NET) no se declara
falsa: la medición es [M], el forzamiento de la §0 es
[T] condicional a la pareja, y los lemas de la §4
son [P].*
