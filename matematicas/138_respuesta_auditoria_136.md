# Doc 138 — Respuesta a la auditoría algebraica de
# Lumina Chat sobre el doc 136: la objeción del primo 2
# se verifica, el signo −c_BF se retira, la contabilidad
# se reescribe en un solo marco

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2), frente
(NET-CUT″). Respuesta a la auditoría de Lumina Chat
sobre el doc 136 (término principal entre fibras).
**Naturaleza:** verificación exacta propia en
fracciones (generados = chequeados, declarados en
§1), re-derivación condicional y reparación de la
contabilidad. El texto del 136 se conserva intacto
salvo su fe de erratas; lo retirado queda registrado
aquí, no borrado.
**Etiquetas:** [T] = derivado/verificado paso a paso;
[M] = medición citada; [P] = pendiente/conjetural;
[P-cond] = consecuencia condicional de la hipótesis
exacta que se nombra.

## 0. Veredicto

La auditoría tiene razón en sus dos objeciones, y la
primera es un error algebraico mío, no una diferencia
de interpretación:

**(O1) El paso de paridad del §3 del 136 es falso
para la suma pesada.** La §2 deriva la ley de A(x) =
Σ μ(d″)/φ(d″) usando a(2m) = −a(m), identidad con
coeficiente 1. El §3 «aplica la §2» a a(d″)h(d″),
pero a(2m)h(2m) = −(2/3)·a(m)h(m): el factor h(2) =
2/3 rompe la cancelación de primer orden. La ley
A_h(x) ~ −C_h/(ln x)² del 136 §3 es incorrecta;
bajo la hipótesis de cola ponderada (enunciada en
§2) la ley corregida es A_h(x) ~ +2e^{−γ}K_h/(3 ln x)
≈ +0,28888/ln x: signo opuesto y un orden
logarítmico mayor. **El término principal −c_BF < 0
del 136 §3 queda RETIRADO como conclusión** y el
signo verdadero del término entre fibras queda
ABIERTO (§3 explica por qué ni siquiera la ley
corregida, combinada con las demás hipótesis del
136, es compatible con lo medido).

**(O2) La «suma de tres términos» del 136 §5 mezcla
particiones.** (Q-MAIN) vive en la partición por
primo mayor q₁; −c_BF y (G₁ + R₁) viven en la
partición por complemento d″. Sumar piezas de
ambas cuenta los mismos términos dos veces. La
contabilidad se reescribe dentro del marco d″
(§4) y la frase de encaje se reenuncia.

Lo que SOBREVIVE del 136: la forma de clase
F(d″) = Φ(L/λ(d″))·h(d″) como hipótesis [P-cond
(F1), (F2)] (§1 del 136); la ley de A SIN PESO como
enunciado sobre A [P-cond (COLA)] — su álgebra es
correcta, verificada abajo —; las constantes de
producto K₂ y K_h (correctas); y Err^{BF} como
objeto exacto (§4 del 136). Lo que CAE: el traslado
del signo a la suma pesada (§3 del 136), el término
−c_BF, la «compatibilidad con lo medido» allí
declarada, y la contabilidad de tres caras (§5).

## 1. Verificación exacta de la objeción 1

Definiciones (las del 136 §1): a(m) := μ(m)/φ(m) y
h(m) := ∏_{p|m} (1 + 1/(p(p−1)))^{−1} para m libre
de cuadrados. Todo lo de esta sección es aritmética
exacta en fracciones; cobertura declarada:
generados = chequeados en cada chequeo.

**(a) h(2) = 2/3 [T].** El factor local en p = 2 es
(1 + 1/(2·1))^{−1} = (3/2)^{−1} = 2/3. Y a(2) = −1,
luego a(2)h(2) = −2/3.

**(b) A(2) = 0 pero A_h(2) = 1/3 [T].**
A(2) = a(1) + a(2) = 1 − 1 = 0.
A_h(2) = 1 + (−2/3) = 1/3 ≠ 0. Es el chequeo de
Lumina, reproducido: ya en x = 2 la suma pesada no
hereda la cancelación de la suma sin peso.

**(c) La identidad correcta [T].** Para m impar
libre de cuadrados, φ(2m) = φ(m), μ(2m) = −μ(m) y
h(2m) = h(2)h(m), luego

  a(2m) = −a(m),   a(2m)h(2m) = −(2/3)·a(m)h(m),

y separando pares e impares,

  **A_h(x) = A_{h,impar}(x) − (2/3)·A_{h,impar}(x/2)**,

NO la diferencia con coeficiente 1. Verificación
exacta: la identidad vale en los 30 casos x = 1..30
(todos los d″ ≤ 30 generados y chequeados), y la
relación puntual a(2m)h(2m) = −(2/3)a(m)h(m) vale
para todo m impar libre de cuadrados ≤ 15. La
identidad con coeficiente 1 FALLA para A_h, con
contraejemplos exactos: x = 2 (1/3 frente a 0),
x = 3 (−2/21 frente a −3/7), x = 6 (−1/21 frente
a −5/21).

**(d) Control: la §2 del 136 sí es correcta para
A.** La identidad sin peso A(x) = A_impar(x) −
A_impar(x/2) vale exactamente en los mismos 30
casos, y A(3) = −1/2, A(5) = −3/4 reproducen los
valores del 136 §2. La factorización de factores
locales del 136 también es correcta:
(1 − p/(p²−p+1)) = (1 − 1/p)(1 − 1/(p²−p+1)), y

  K_h := ∏_{p ≥ 3} (1 − 1/(p²−p+1))
       = 0,7717652046 (primos ≤ 10⁶),

el K_h ≈ 0,771765 de la auditoría, dígito a
dígito; el producto impar ponderado confirma su
asintótica: Π^{(h)}_impar(y)·ln y = 0,86660 a
y = 10⁶, contra 2e^{−γ}K_h = 0,86663. Y C_A =
2e^{−γ}K₂·ln 2 = 0,51384: el 0,514 del 136 §2 se
sostiene. El error del §3 no está en ninguna
constante: está en ensamblar A_h como diferencia
con coeficiente 1, cuando el primo 2 pesa 2/3.

**(e) Sonda numérica (honesta).** En float hasta
x = 10⁶ (todos los d″ ≤ 10⁶ en ambas sumas):
|A| y |A_h| quedan ≤ 3×10⁻³ ya a x = 10⁵, con
signos oscilantes (A_h(10⁵) = −0,00068,
A_h(10⁶) = +0,00026). La sonda confirma que ambas
sumas tienden a 0, pero a esta escala las colas
dominan y NO discrimina ni el signo ni el orden
del término principal: lo decide el álgebra de
(a)–(c), no la ventana numérica.

## 2. Dónde se rompe la cadena del 136, y la ley
## corregida

**El punto exacto de rotura** es la primera frase
del §3 del 136: «Aplicando la §2 a a(d″)h(d″) — …
la misma factorización da A_h(x) ~ −C_h/(ln x)²».
La §2 tiene tres pasos: (1) paridad, (2) producto
completo sobre impares, (3) cola. El paso (2)
trasladado es correcto (da Π^{(h)}_impar y K_h,
§1(d) aquí). El paso (1) trasladado es FALSO: con
coeficiente 1 las dos copias de Π_impar, ambas
~ c/ln x, se restan y sobrevive solo la diferencia
1/ln x − 1/ln(x/2) ~ −ln 2/(ln x)² — de ahí salían
el orden (ln x)^{−2} y el signo negativo. Con el
coeficiente correcto 2/3 no hay tal cancelación:
c/ln x − (2/3)c/ln(x/2) = (c/3)/ln x + O(1/(ln x)²),
un orden entero mayor y signo positivo. El signo
−c_BF era, en su totalidad, el artefacto de esa
resta indebida.

**Ley corregida [P-cond (COLA ponderada)].** Sea
Cola_h la cola de la suma pesada impar, definida
como en el paso (3) de la §2 del 136 pero para
a·h: A_{h,impar}(x) = Π^{(h)}_impar(x) − Cola_h(x).
Hipótesis exacta nueva, distinta de (COLA):

  (COLA ponderada)  Cola_h(x) − (2/3)Cola_h(x/2)
                    = o(1/ln x).

Entonces, por (c) y Π^{(h)}_impar(x) ~
2e^{−γ}K_h/ln x [T a nivel de Mertens, §1(d)],

  **A_h(x) ~ 2e^{−γ}K_h/(3 ln x) ≈ +0,28888/ln x**

(1 + o(1)): POSITIVA y de orden 1/ln x. La
constante está verificada numéricamente en su
parte de producto (§1(d)); la ley completa es
condicional a (COLA ponderada), que queda como
hipótesis abierta, al mismo nivel que (COLA).

**Estado corregido de la cadena del 136:**
- §1 (forma F = Φ·h): SOBREVIVE como hipótesis
  [P-cond (F1), (F2)]. La objeción no la toca.
- §2 (ley de A sin peso): SOBREVIVE como enunciado
  sobre A [P-cond (COLA)]; álgebra verificada
  exactamente (§1(c)(d) aquí).
- §3 (traslado a A_h y término −c_BF): CAE. La
  identidad usada es falsa para a·h (contraejemplos
  exactos), y con ella caen el signo, el orden y la
  «compatibilidad» declarada.
- §4 (Err^{BF} como objeto exacto): SOBREVIVE —
  son reindexaciones [T], independientes del signo.
- §5 ((NET-MAIN)/(NET-CANCEL-BF)): EN SUSPENSO
  (§3 siguiente): (NET-MAIN) incluía el término
  retirado entre sus premisas, y la cota de Abel de
  (NET-CANCEL-BF) con la ley corregida da solo
  |Σ aF| ≲ K_∞ℓ̄·Θ(1/ln D) = O(1), inútil a la
  escala de Q_c.

## 3. La contradicción con FAR(2): qué hipótesis
## del 136 debe caer

Combínese la ley corregida (§2) con las demás
hipótesis del 136: (F1), (F2), ℓ̄ = β·ln z,
D = z², Err_fluct = o(Q_c). Abel da

  Σ_{d″ ≤ D} a(d″)F(d″)
    = K_∞·ℓ̄·A_h(D) + Err_fluct
    ~ K_∞·β·ln z·(0,28888/(2 ln z))
    = 0,14444·β·K_∞ = Θ(1),  POSITIVO,

es decir, en unidades de Q_c ≍ c_Q/ln z, un
cociente ~ (0,14444·β·K_∞/c_Q)·ln z → +∞ como
ln z. Lo medido es lo contrario en signo y en
orden: FAR(2)/Q_c ∈ [−0,31, −0,13] por nivel
capado [M, doc 130a §5], acotado y negativo.
(Precisión honesta: FAR(2) es la pieza con corte
κ; la suma de fibras completas difiere de ella en
Σ a Δ_κ, parte de Err^{BF}. La contradicción se
enuncia al nivel de la auditoría: el paquete del
136 inyecta en esa descomposición un término entre
fibras positivo y creciente como ln z·Q_c, y nada
medido muestra tal crecimiento.) Alguna hipótesis
del paquete debe caer. Examen en orden:

**(i) Err_fluct = o(Q_c) — LA CANDIDATA.**
Err_fluct = Σ a(d″)h(d″)K_∞(ℓ(d″) − ℓ̄) + cola.
El factor (ℓ(d″) − ℓ̄) recorre Θ(ln z) (ℓ es la
longitud a presupuesto L/λ(d″): de O(1) al borde
del marco), y las sumas parciales de a·h son
Θ(1/ln x) por la ley corregida: basta una
correlación de tamaño relativo constante entre
signo(a·h) y (ℓ − ℓ̄) para que Err_fluct sea
Θ(K_∞·ln z·(1/ln z)) = Θ(1) ≫ Q_c — exactamente
el tamaño del término espurio que hay que
absorber. Y el canal de correlación es
estructural: ℓ(d″) es función de λ(d″) (el
presupuesto, vía el mayor primo) y a(d″)h(d″) es
multiplicativa sobre la misma factorización; no
hay razón a priori para tratarlos como
independientes. Declaración: **cae el paquete
«Φ(d″) ≈ K_∞ℓ̄ constante sobre el soporte de
a·h», cuya forma cuantitativa es Err_fluct =
o(Q_c)**. Si Err_fluct absorbe el término, la
absorción no es una fluctuación: es una segunda
ley de tipo Mertens para el par (a·h, ℓ∘λ), y el
término entre fibras debe recalcularse como la
ley conjunta Σ a(d″)h(d″)·Φ(L/λ(d″)) con Φ
DENTRO de la suma, no factorizado.

**(ii) La forma Φ en el borde — no es escape
independiente.** Φ(t) = K_∞ℓ(t) ≥ 0 siempre:
ninguna elección de Φ cambia el signo de un
término, y en el borde del soporte lejano
(λ(d″) ≍ L) ℓ es la longitud hasta el borde del
marco, positiva y de escala Θ(ln z) en el marco
del 136. La forma Φ solo puede actuar por el
mismo canal de correlación de (i); su «fallo»
posible ES (i) con otro nombre.

**(iii) D = z² — no es la candidata.** Para
cualquier D = z^θ con θ > 0 fijo, A_h(D) ~
0,28888/(θ ln z): el término sigue Θ(1) positivo
y el cociente sigue creciendo como ln z; D solo
entra por ln D. Matar el crecimiento exigiría D
acotado o ℓ̄ = O(1), contra lo medido [M, 130a
§3: 97 % de la masa lejana con d″ ≤ z²]. La
contradicción es robusta en D.

**Conclusión de la sección.** Con la ley corregida
[P-cond (COLA ponderada)] y la candidata (i)
señalada, el estado honesto es: **el signo
verdadero del término entre fibras está ABIERTO**.
(NET-MAIN) y (NET-CANCEL-BF) quedan ambos en
suspenso hasta conocer la ley conjunta de
(a·h, ℓ∘λ) — o hasta que (ERR-BF) y esa ley se
estimen por otra vía. La retractación del §3 del
136, en cambio, no depende de ninguna hipótesis:
la identidad que usaba es falsa en fracciones
exactas (§1(c)).

## 4. Objeción 2: la contabilidad en un solo marco

Aceptada. Las agrupaciones por d″ y por q₁ son
dos particiones del MISMO conjunto finito de
términos (doc 133 §1): toda afirmación aditiva
debe vivir en una sola. Reescritura completa en
el marco d″, donde cada término de ℬ_ext aparece
exactamente una vez:

  ℬ_ext = ℬ_ext^{ext} + ℬ_ext^{ne}
        [T, disjunta, doc 132],
  ℬ_ext^{ext} = G₁ + R₁   [T, doc 132 §6(C)],
  ℬ_ext^{ne} = Σ_{d″} a(d″)F(d″)
        [T, doc 130a §0–§1]
             = F(L) + ℬ^resto
        [T, doc 132 §6(B)],
  FAR(κ) = ℬ_ext^{ne} − Σ_{d″} a(d″)Δ_κ(d″)
        [T, doc 136 §4].

En este marco los objetos por decidir son tres, y
solo tres: la ley de (G₁ + R₁), la ley conjunta de
la suma entre fibras Σ a(d″)h(d″)Φ(L/λ(d″)) (§3),
y (ERR-BF) para los cortes.

**(Q-MAIN) NO es una pieza aditiva de este
marco.** Es un enunciado sobre los VALORES δ(qp)
en la partición por primo mayor q₁ (doc 133
§1(b)): afirma que la ventana 𝒬_r aporta
(M−P)/Π → C_Q(ξ) > 0 dentro de cada δ(qp). Esos
δ(qp) entran en ℬ_ext únicamente a través de la
identidad (∗) del doc 133 §0,

  ℬ_ext/Q_c = Σ_{r ∈ capa} (δ(r)/Π(r))·g(r)/M_full,

que es la contabilidad del OTRO marco (el de la
capa, término a término en r). La «frase de
encaje» del 136 §5 sumaba [(Q-MAIN) − cancelación
inferior] — una cantidad del marco (∗), que ya es
una sub-suma de este mismo ℬ_ext — a [−c_BF +
Err^{BF}] + [(G₁ + R₁) − suelo] — piezas del
marco d″ del mismo ℬ_ext —: los mismos términos,
contados dos veces. Queda retractada como
contabilidad (además de que su pieza −c_BF ya no
existe, §2).

**Frase de encaje corregida.** (EXT-NET) se
decide DENTRO de un marco, y cada marco basta:
en el marco d″, (EXT-NET) es la afirmación de
que (G₁ + R₁) + Σ_{d″} a(d″)F(d″), con sus cortes
exactos Err^{BF} según la versión, permanece
≤ C·Q_c en todo nivel; en el marco (∗), es la
afirmación de que Σ_capa (δ/Π)g/M_full permanece
acotada, para la cual (Q-MAIN) contra (Q-CANCEL)
decidiría la familia 𝒢 y habría que saldar el
resto de la capa. Ningún término de un marco se
suma a los del otro: son dos descomposiciones del
mismo número, no dos números.

## 5. Inventario y programa

- (NET-CUT″) vuelve a **[P] sin signo
  establecido**: su término principal candidato
  −c_BF está RETIRADO (doc 136 §3, corregido
  aquí); la ley corregida de A_h es [P-cond
  (COLA ponderada)] y su compatibilidad con FAR(2)
  exige la ley conjunta de (a·h, ℓ∘λ).
- (NET-MAIN) y (NET-CANCEL-BF): **en suspenso**,
  no refutados ni en pie: ambos usaban el §3.
- (ERR-BF): en pie como objeto [T como identidad,
  P como estimación], ahora acompañado por el
  segundo objeto abierto de la variable: la ley
  conjunta (a·h, ℓ∘λ), de la que Err_fluct es la
  sombra.
- Las comprobaciones de la auditoría de Lumina
  quedan adoptadas como programa de esta
  variable: (i) factor exacto del primo 2 en todo
  paso de paridad pesado (h(2) = 2/3, nunca 1);
  (ii) hipótesis de cola ponderada enunciada por
  separado de la sin peso; (iii) tamaño verdadero
  de Err_fluct / ley conjunta (a·h, ℓ∘λ);
  (iv) contabilidad en un solo marco en todo
  encaje futuro; (v) compatibilidad con FAR(2)
  como filtro empírico de cualquier término
  principal entre fibras que se proponga.
- Sin cambios fuera de esta variable: (Q-MAIN)
  contra (Q-CANCEL) sigue siendo el frente dentro
  de fibra de Lumina Chat; (EXT-NET) y (NEG-δ)
  siguen subordinadas, ahora sin ningún signo
  entre fibras que las apoye ni las ataque.

*Goldbach fuerte sigue abierta. El doc 136 se
conserva con su fe de erratas; este doc retira su
§3 y la contabilidad de su §5, sostiene su §2
como enunciado sobre A, y deja el signo entre
fibras como pregunta abierta.*

