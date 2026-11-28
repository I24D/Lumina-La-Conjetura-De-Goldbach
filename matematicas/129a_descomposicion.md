# Doc 129a — Descomposición rigurosa de ℬ(L): la pieza Rem, los divisores extremos y la localización cuantitativa del residuo

**Errata integrada (doc 131, 2026-11-28): ver 131_pnear_negdelta.md.**

> **Nota de registro (auditoría de Lumina Chat al doc 129, 2026-11-28):** umbral de signo unificado a 27625 en §§1 y 4 (antes 1331, rango más restrictivo: ninguna afirmación cambia) y precisada la etapa flotante de la verificación (§1: la identidad es exacta en fracciones; el residuo 6,3·10⁻¹⁶ pertenece a la vía independiente Snet). Los porcentajes de localización y la caza del 129b quedan documentados con scripts y salidas en el repo, pendientes de reproducción independiente por la auditora.

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), continuación de los
docs 128a (Identidad C) y 128b ((EREM-SIGN)).
**Etiquetas:** [T] = teorema, [M] = medición en ventana, [P] = pendiente.

---

## 0. La pregunta

La Identidad C (doc 128a §2) [T] escribe el neto de capa como la
suma complementaria sobre el retículo de divisores de n = r·d′:

$$\sum_{r \in \mathrm{capa}} \frac{M(r)-P(r)}{\varphi(r)}
\;=\; \mathcal B(L) \;:=\;
\sum_{\lambda(n) \ge L} \frac{1}{\varphi(n)}
\sum_{\substack{r \,|\, n\\ r \notin \mathrm{capa}\ \mathrm{o}\\
r\lambda(n/r) < L}} \mu(n/r).$$

El doc 128a interpretó ℬ(L) como «suma de frontera» de los dos
cortes. La auditoría 128c de Lumina Chat aceptó la identidad pero
objetó la interpretación: el complementario incluye TODOS los
divisores externos de cada n, en particular los extremos r = 1
(contribución μ(n)/φ(n)) y r = n (contribución 1/φ(n)), que no
están cerca de ningún umbral, y contiene íntegra la contribución
Rem: B_Rem = −Σ_{r∈capa} E_Rem(r)/φ(r). La localización del
residuo en la frontera es hoy una hipótesis, no una consecuencia.

Este doc ejecuta la secuencia que fijó la auditoría:
(1) descomposición rigurosa ℬ(L) = ℬ_ext + B_Rem [T];
(2) los divisores extremos tratados por separado y explícito;
(3) localización cuantitativa del resto de ℬ_ext, con parámetro
de distancia explícito y distribución medida;
(4) (NET-CUT) reformulado pieza por pieza tras la descomposición.

**Veredicto (adelanto).** La descomposición es un teorema
verificado en enteros exactos: ℬ(L) = ℬ_ext + B_Rem, la
Pieza I es exactamente el conjunto de pares Rem, y el defecto
total de la capa ES ℬ_ext (la pieza Rem se cancela dentro de
δ) — (NET-LAYER) equivale a acotar ℬ_ext solo, sin
(EREM-SIGN). Pero la interpretación «frontera delgada» queda
**refutada como descripción del residuo**: la pieza extrema
(r′ = 1, n) es un término principal positivo de 0,24–0,61·Q_c
que se cancela contra la pieza externa no extrema
(−0,18…−0,51·Q_c); solo el 0,4 % de la masa no extrema está
cerca del corte 1 en el sentido ρ₁, y la masa κ-lejana es el
29–48 % del total, concentrada en el lado de conductores
grandes (complementos d″ pequeños). El residuo no vive en los
dos cortes: vive en la cancelación extremos ↔ externos
grandes. Detalle en §§2–3; (NET-CUT) reformulado en §4.

## 1. Descomposición rigurosa [T]

Fijado L, sea 𝒩(L) = {n libres de cuadrados : λ(n) ≥ L y n tiene
al menos un divisor en la capa} — incluye los n = r·d′ con
d′ ∈ Out(r) y los n = r·d′ con d′ ∈ Rem(r); fuera de 𝒩(L) la
suma interna complementaria es la suma completa de Möbius, 0,
y ninguna de las dos piezas de abajo aporta nada.
Para n ∈ 𝒩(L) y r′ | n, escribe d″ = n/r′. La suma interna de
ℬ(L) corre sobre el complementario del conjunto retenido
R(n) = {r′ | n : r′ ∈ capa, r′λ(d″) ≥ L}. Partimos el
complementario en dos piezas disjuntas según r′:

- **Pieza I (r′ ∈ capa, corte 1 fallado):** r′ ∈ capa y
  r′λ(d″) < L.
- **Pieza II (r′ ∉ capa):** cualquier d″.

**Lema de identificación [T].** La Pieza I es exactamente el
conjunto de pares Rem: {(r′, d″) : r′ ∈ capa, d′ ∈ Rem(r′)}.
En efecto, por las equivalencias de predicados de la serie
(doc 123b K0: V̂⁽ʳ⁾ = fibra de V⁺(L/r), sin discrepancias;
doc 128a §2): d″ ∈ V̂⁽ʳ′⁾ ⟺ r′λ(d″) < L, y
d″ ∈ V⁽ʳ′⁾ ⟺ r′d″ = n ∈ V⁺(L) ⟺ λ(n) < L. Como n ∈ 𝒩(L)
exige λ(n) ≥ L, se tiene d″ ∉ V⁽ʳ′⁾; luego
r′λ(d″) < L ⟺ d″ ∈ V̂⁽ʳ′⁾ ∖ V⁽ʳ′⁾ = Rem(r′). Recíprocamente,
todo par Rem (r′, d″) cumple λ(n) ≥ L (si λ(n) < L sería
d″ ∈ V⁽ʳ′⁾) y r′λ(d″) < L, así que aparece en la Pieza I
exactamente una vez. ∎

**La pieza I es B_Rem [T].** Su suma, con φ(n) = φ(r′)φ(d″)
((r′, d″) = 1) y a(d″) = μ(d″)/φ(d″):

$$\sum_{n} \frac{1}{\varphi(n)} \sum_{\text{Pieza I}} \mu(d'')
= \sum_{r' \in \mathrm{capa}} \frac{1}{\varphi(r')}
\sum_{d'' \in \mathrm{Rem}(r')} a(d'')
= -\sum_{r' \in \mathrm{capa}} \frac{E_{\mathrm{Rem}}(r')}{\varphi(r')}
=: B_{\mathrm{Rem}},$$

por la definición E_Rem(r) = −Σ_{d′∈Rem(r)} a(d′) (doc 128a §1).
En el rango L/r ≤ 27625 vale E_Rem ≤ 0 [T, doc 125b/128b], luego
B_Rem ≥ 0 en ese rango: la pieza Rem del complementario tiene
signo conocido, no es masa oculta sin signo.

**Definición [T].** ℬ_ext(L) := Σ_{n ∈ 𝒩(L)} (1/φ(n))
Σ_{r′ | n, r′ ∉ capa} μ(n/r′) — la parte del complementario
proveniente de los divisores externos propiamente dichos.
Entonces:

$$\mathcal B(L) \;=\; \mathcal B_{\mathrm{ext}}(L) \;+\; B_{\mathrm{Rem}}
\qquad [T].$$

**Corolario — el defecto total ES ℬ_ext [T].** Sumando las
piezas: Σ_capa δ/φ = Σ_capa E_Rem/φ + Σ_capa (M−P)/φ
(doc 122a: δ = E_Rem + M − P) = Σ_capa E_Rem/φ + ℬ(L)
[Identidad C] = Σ_capa E_Rem/φ + ℬ_ext + B_Rem = ℬ_ext,
porque B_Rem = −Σ_capa E_Rem/φ por definición. Es decir:

$$\sum_{r \in \mathrm{capa}} \frac{\delta(r)}{\varphi(r)}
\;=\; \mathcal B_{\mathrm{ext}}(L) \qquad [T].$$

La contribución Rem entra en ℬ(L) con el signo opuesto a su
entrada en δ y se cancela exactamente: **el defecto total de
la capa no contiene ninguna pieza Rem**. Consecuencia directa
para §4: (NET-LAYER) — la cota del defecto con signo
Σδ/φ ≤ C₁·Q_c — equivale a acotar ℬ_ext solo, sin hipótesis
de signo sobre E_Rem y sin pasar por (EREM-SIGN); el doc 128a
la deducía de (NET-CUT) solo en el rango E_Rem ≤ 0 y dejaba
el recíproco en territorio de (EREM-SIGN). La descomposición
cierra ese rodeo. (NET-CUT) sobre ℬ(L) entero sigue siendo
una afirmación más fuerte que (NET-LAYER): incluye B_Rem,
que en el rango L/r ≤ 27625 es ≥ 0 y por tanto solo puede
ayudar a la desigualdad ℬ(L) ≤ C₁Q_c si ℬ_ext ya la cumple…
no: B_Rem ≥ 0 hace ℬ(L) ≥ ℬ_ext; (NET-CUT) es estrictamente
más fuerte que la cota sobre ℬ_ext en ese rango.)

**Verificación exacta (K0 del script).** En los 15 niveles de
los marcos del doc 128a (z = 37, 53, 61; niveles capados cerca
de u_L = 2 más el nivel grande z⁵//5), con sumas internas en
enteros y totales en fracciones exactas: generados = chequeados
en cada nivel (254…28 630 valores de n; 12 862…13 367 340
términos externos clasificados uno a uno). En todos: la suma
completa de Möbius de cada n es 0 (entero); la suma retenida
por divisores coincide con la acumulación por pares Out
(diferencia entera 0); Pieza I = pares Rem como conjuntos
(exacto); ℬ_ext + B_Rem = ℬ(L) en fracciones exactas
(diferencia racional exactamente 0); el residuo
|ℬ(L) − Snet| ≤ 6,3·10⁻¹⁶ no pertenece a la identidad:
Snet se acumula por una vía independiente en flotante y la
comparación convierte con float() — es el error de esa vía,
no de la descomposición; |B_Rem + Σ_capa E_Rem/φ| = 0,0
exacto en fracciones;
**|ℬ_ext − Σ_capa δ/φ| ≤ 2,8·10⁻¹⁷** (el corolario, verificado
extremo a extremo); ningún n ∈ 𝒩(L) pertenece a la capa
(0 ocurrencias, como exige λ(n) ≥ L contra capa ⊆ V⁺(L)).

Valores por nivel (en unidades de Q_c): ℬ = ℬ_ext coincide
con el neto del doc 128a (0,0376–0,0933 en niveles capados
— precisión de alcance, doc 131: máximo sobre los niveles
capados medidos; en el marco completo el neto alcanza
0,27–0,39·Q_c; la misma precisión aplica a la cifra 0,093
citada más abajo);
B_Rem/Q_c = 0 en todos los niveles salvo z = 61, L = 3926 y
L = 4214, donde vale 0,0102 — exactamente los niveles donde
Rem ≠ ∅ (cf. el contraejemplo Rem(11) = {35} del doc 127 a
z = 61, L = 3926). En los niveles grandes (L = z⁵//5) todo es
≤ 0,0005·Q_c. La pieza Rem es, en ventana, despreciable
además de estar identificada y tener signo en el rango.

## 2. Los divisores extremos [T] + [M]

Dentro de ℬ_ext, los divisores r′ = 1 y r′ = n de cada
n ∈ 𝒩(L) son externos siempre: 1 ∉ capa (u_1 = log L/log z
= u_L ≥ 3/2 en los marcos de la línea, y r = 1 está excluido
del enum de banda), y n ∉ capa porque capa ⊆ V⁺(L) exige
λ(n) < L, incompatible con n ∈ 𝒩(L) (el script lo verifica:
0 ocurrencias). Sus términos no dependen de ningún umbral:

- r′ = 1: μ(n/1)/φ(n) = μ(n)/φ(n).
- r′ = n: μ(1)/φ(n) = 1/φ(n).

**Contribución conjunta por n [T]:** (1 + μ(n))/φ(n). Como
n es libre de cuadrados, μ(n) = ±1: la contribución es
**0 si μ(n) = −1 y 2/φ(n) si μ(n) = +1**. En particular es
≥ 0 siempre: la pieza extrema de ℬ_ext no tiene cancelación
interna; es una suma positiva pura,

$$\mathcal B_{\mathrm{ext}}^{\mathrm{ext}}(L)
:= \sum_{\substack{n \in \mathcal N(L)\\ \mu(n) = +1}}
\frac{2}{\varphi(n)} \;\ge\; 0 \qquad [T].$$

Escribimos ℬ_ext = ℬ_ext^{ext} + ℬ_ext^{ne} con
ℬ_ext^{ne} la suma sobre divisores externos no extremos
(1 < r′ < n, r′ ∉ capa). La pregunta de la auditoría — ¿la
pieza extrema está acotada por C·Q_c, se cancela con otra
pieza identificable, o es un término principal que hay que
cargar? — se responde midiendo ℬ_ext^{ext}/Q_c y comparando
con ℬ_ext^{ne}/Q_c nivel a nivel: como ℬ_ext total está
medido pequeño (es Σδ/φ, y el doc 128a midió el neto hermano
Σ(M−P)/φ ≤ 0,093·Q_c), cualquier exceso de la pieza extrema
sobre Q_c tendría que cancelarse contra ℬ_ext^{ne}, y el
script mide ambas piezas por separado, nivel a nivel y en
pooled, para z = 37…83 en los marcos del doc 128a.

**Medición (K0/K1 del script).** La identidad por n
(extremos = (1 + μ(n))/φ(n)) se verificó en enteros exactos
para cada n de cada nivel (desviación máxima 0). La pieza
extrema, por nivel capado, en unidades de Q_c:

| z | ℬ_ext^{ext}/Q_c (niveles) | ℬ_ext^{ne}/Q_c | ℬ_ext/Q_c |
|---|---|---|---|
| 37 | 0,2423 – 0,3826 | −0,1846…−0,2967 | 0,0578–0,0933 |
| 53 | 0,3269 – 0,5986 | −0,2893…−0,5119 | 0,0376–0,0867 |
| 61 | 0,3804 | −0,3349 | 0,0455 |
| 67 | 0,4064 | — (Sd/Q_c = 0,0492) | 0,0492 |
| 71 | 0,4309 – 0,4917 | — (Sd/Q_c = 0,0292–0,0526) | ≤ 0,0526 |
| 83 | 0,5817 – 0,6149 | — (Sd/Q_c = 0,0027–0,0401) | ≤ 0,0401 |

(Para z = 67, 71, 83 la pieza extrema se calcula por la forma
cerrada [T] sobre 𝒩(L) — 49 145…983 022 valores de n, la
mitad con μ(n) = +1 — y ℬ_ext = Σδ/φ es el contexto del
doc 128a vía el corolario de la §1.)

**Veredicto sobre los extremos.** La pieza extrema **es un
término principal que hay que cargar**: positiva pura, de
0,24–0,61·Q_c en ventana — el mismo orden que Q_c entero y
que la vieja constante absoluta 0,32 — con envolvente
lentamente creciente en z (máximos por z: 0,38; 0,60; 0,38;
0,41; 0,49; 0,61 — sin tendencia limpia nivel a nivel, pero
sin ningún decaimiento). No está acotada por una constante
pequeña, y si su cociente con Q_c crece como un logaritmo
lento, ni siquiera por constante absoluta: (EXT-EXT) queda
[P] con la medición en contra de toda esperanza de pequeñez.
Su cancelación es real pero es contra ℬ_ext^{ne} entera
(negativa en todos los niveles capados, −0,18…−0,51·Q_c):
extremos + no extremos = defecto de solo 0,03–0,09·Q_c.
Ninguna pieza identificable más pequeña la cancela: el
socio de cancelación de los extremos es la población externa
no extrema completa, y en particular (§3) su parte lejana
del lado de conductores grandes.

## 3. Localización cuantitativa de ℬ_ext^{ne}

Para cada término externo no extremo (n, r′), 1 < r′ < n,
r′ ∉ capa, definimos dos distancias explícitas:

- **Distancia al corte 1:** ρ₁(r′, n) := r′·λ(n/r′)/L ∈ (0, ∞).
  El lado retenido del corte 1 es ρ₁ ≥ 1 (con r′ ∈ capa).
  Cerca del corte 1 a parámetro κ: κ⁻¹ ≤ ρ₁ ≤ κ.
- **Distancia a la banda de capa:** con u(x) = log(L/x)/log z
  (la u de la serie: la capa es u ∈ [1, 3/2) más Π(r) < 1/2,
  visibilidad y |V̂⁽ʳ⁾| ≥ 2), sea
  du(r′) := dist(u(r′), [1, 3/2)) ≥ 0. Cerca de la banda a
  parámetro κ: z^{du(r′)} ≤ κ, es decir r′ dista del intervalo
  de conductores de la banda un factor multiplicativo ≤ κ
  en la escala de u.

Un término es **κ-cercano** si cumple alguna de las dos, y
**κ-lejano** si ρ₁ ∉ [κ⁻¹, κ] y z^{du} > κ. Medimos para
κ ∈ {1,5; 2; 4}, por nivel y en pooled: la masa absoluta y la
suma con signo de la pieza lejana, contra Q_c y como fracción
de la masa absoluta de ℬ_ext^{ne}; y el perfil en κ (cómo
decae la masa lejana al crecer κ). Los términos lejanos se
clasifican además por modo de lejanía: (i) u(r′) ≥ 3/2 con
margen (conductor pequeño, lejos bajo la banda), (ii) u(r′) ≤ 1
con margen (conductor grande, hacia el lado de n), (iii) u(r′)
dentro o cerca de la banda pero r′ ∉ capa por otra condición
(Π(r′) ≥ 1/2, invisibilidad, |V̂| = 1, o r′ fuera del enum).

**Intento de cota [T] de la pieza lejana.** Agrupando por n:
|pieza lejana| ≤ Σ_n (1/φ(n))·#{r′ | n : r′ κ-lejano}
≤ Σ_{n ∈ 𝒩(L)} τ(n)/φ(n), sin ganancia: τ(n) llega a
2^{ω(n)} y φ(n) no crece lo bastante sobre los n del marco
(λ(n) ≥ L no fuerza φ(n) grande: n con un primo grande y
resto pequeño lo cumple con φ(n) ≈ n). La vía de conteo
directo no acota la pieza lejana por C·Q_c; cualquier cota
tendría que usar el signo (Möbius) dentro de cada n, es decir
completar parcialmente la suma sobre sub-retículos — que es
exactamente el obstáculo X del doc 128a, ahora localizado en
la pieza lejana. Lo que sí da la medición es el perfil: si la
masa lejana decae con κ como una cola de Mertens, la
localización es cuantitativamente cierta en ventana aunque
siga sin demostración.

**Medición (K2 del script; pooled sobre los 15 niveles de
K0, masa absoluta total de ℬ_ext^{ne} = 5,2760 en unidades
crudas sumadas sobre niveles).**

- **Cerca del corte 1 (ρ₁ ∈ [1/2, 2], sin mirar la banda):
  0,0193, el 0,4 % de la masa.** La frontera del corte 1 no
  carga prácticamente nada: la imagen de «pares con
  r·λ(d′) ≈ L» como sede del residuo es falsa para ℬ_ext^{ne}.
- **Cerca de la banda (z^{du} ≤ 2, sin mirar el corte 1):
  3,1209, el 59,2 %.** La concentración real es respecto a
  la banda de la capa en la escala u, no respecto al corte 1.
- **Pieza κ-lejana (ambas distancias > κ):** κ = 1,5:
  2,5413 (48,2 %); κ = 2: 2,1525 (40,8 %); κ = 4: 1,5118
  (28,7 %). Decae con κ despacio — no es una capa límite:
  al cuadruplicar el grosor «cercano», la masa lejana solo
  baja del 48 % al 29 %.
- **Lado de la lejanía:** a κ = 2, de la masa lejana 2,1525,
  el lado u(r′) < 1 (conductores grandes, complementos d″
  pequeños) aporta 2,1391 (99,4 %) y el lado u(r′) > 3/2
  (conductores pequeños) solo 0,0133 (0,6 %). La pieza
  lejana es, casi íntegra, la población de divisores r′
  grandes — los vecinos del extremo r′ = n.
- **Signo de la lejana:** su suma con signo pooled es
  −1,0646 (κ = 1,5), −1,0550 (κ = 2), −0,7422 (κ = 4):
  negativa y del orden de la pieza extrema pooled — es el
  socio principal de cancelación de los extremos (§2).

**Veredicto de localización.** La localización «frontera
delgada de dos cortes» queda **refutada como descripción**
[M, con la estructura exacta de la §1 detrás]: el residuo
no vive junto a los cortes. Lo que sí hay es (a) una
concentración moderada junto a la banda en escala u
(59 % a factor 2), y (b) una población lejana ancha, del
lado de conductores grandes, cuyo signo cancela a los
extremos. Reformulación que sugiere la medición: reagrupar
ℬ_ext^{ne} por el complemento d″ (pequeño en el lado lejano)
en vez de por r′ — la pieza lejana es una suma sobre
complementos pequeños pesada por conteos de divisores, una
especie dual de la suma de capa, potencialmente tratable
por Mertens sobre d″. Esa reagrupación es el siguiente
paso natural; no se ejecuta en este doc.

## 4. (NET-CUT) reformulado tras la descomposición

Tras la §1, el blanco de la banda alta se reescribe pieza a
pieza, con el estado de cada una:

- **(NET-LAYER) ⟺ (EXT-NET) [T la equivalencia]:**
  ℬ_ext(L) ≤ C₁·Q_c(L). Por el corolario de la §1, el defecto
  total Σ_capa δ/φ ES ℬ_ext: acotar ℬ_ext es (NET-LAYER), sin
  hipótesis sobre E_Rem y sin (EREM-SIGN). (EREM-SIGN) sale
  de la ruta de (NET-LAYER); queda solo para ℬ(L) entero
  (vía B_Rem) y para preguntas puntuales sobre δ(r).
- **B_Rem [T identificada]:** pieza de ℬ(L), no de Σδ/φ.
  B_Rem = −Σ_capa E_Rem/φ; ≥ 0 en el rango L/r ≤ 27625 [T];
  su cota es la de (EREM-SIGN)-débil: Σ_capa |E_Rem|/φ en el
  rango de signo, medido en los docs 125b/128b. Para
  (NET-CUT) sobre ℬ(L) hace falta B_Rem ≤ C·Q_c además de
  (EXT-NET).
- **(EXT-EXT) [P, nueva]:** ℬ_ext^{ext}(L) =
  Σ_{n ∈ 𝒩(L), μ(n)=+1} 2/φ(n) ≤ C₂·Q_c(L). Pieza positiva
  pura [T la forma]; medida (§2): 0,24–0,61·Q_c, término
  principal con envolvente no decreciente — no es una pieza
  controlada; es la mitad positiva de la cancelación central
  de ℬ_ext y hay que cargarla explícita en cualquier ataque.
- **(EXT-FAR) [P, nueva]:** la pieza κ-lejana de ℬ_ext^{ne}
  ≤ C₃(κ)·Q_c(L) con C₃(κ) pequeña o decreciente en κ.
  Medida (§3): 29–48 % de la masa no extrema, casi toda del
  lado de conductores grandes, con signo negativo ≈ el de
  los extremos — es la otra mitad de la cancelación central.
  Su reagrupación por complementos d″ pequeños es la ruta
  candidata (dual de capa, especie Mertens sobre d″).
- **(EXT-NEAR) [P, nueva]:** la pieza κ-cercana de
  ℬ_ext^{ne}: medida (§3), su masa viene casi toda del
  criterio de banda (59,2 % a κ = 2), no del corte 1
  (0,4 %): es una concentración junto a la banda en escala
  u, no una frontera del corte 1.

(NET-CUT) [P] queda: ℬ(L) = ℬ_ext^{ext} + ℬ_ext^{ne} + B_Rem
≤ C₁·Q_c, con las tres piezas de ℬ_ext separadas y B_Rem
identificada y con signo en el rango.

## 5. Veredicto

**Descomposición: DEMOSTRADA [T] y verificada en enteros
exactos.** ℬ(L) = ℬ_ext + B_Rem con B_Rem identificada
término a término con los pares Rem (Pieza I = Rem, exacto
en 15 niveles, 254…28 630 n generados = chequeados por
nivel, hasta 13,4 millones de términos externos clasificados
por nivel). El corolario Σ_capa δ/φ = ℬ_ext [T] elimina a
(EREM-SIGN) de la ruta de (NET-LAYER): el defecto total de
la capa es un objeto puramente externo.

**Extremos: término principal, no frontera [T la forma,
M el tamaño].** (1 + μ(n))/φ(n) por n; la pieza suma
0,24–0,61·Q_c positiva en ventana, sin decaimiento. Hay que
cargarla; se cancela contra la pieza no extrema completa.

**Localización: la hipótesis de frontera delgada queda
REFUTADA como descripción [M]; localización cuantitativa
parcial en su lugar.** Cerca del corte 1: 0,4 % de la masa
no extrema. Cerca de la banda (factor 2 en u): 59,2 %.
Lejana a κ = 2: 40,8 %, decaimiento lento en κ, 99,4 % del
lado de conductores grandes, signo negativo que cancela a
los extremos. El obstáculo operativo de (NET-CUT) ya no es
«una suma sobre conjuntos delgados junto a dos cortes»:
es la cancelación entre una suma positiva explícita
(extremos, especie Σ 2/φ(n) sobre μ(n) = +1) y una población
externa ancha dominada por complementos pequeños — para la
que la reagrupación por d″ es la ruta candidata nombrada.

**(NET-CUT) tras el doc 129a:** (NET-LAYER) ⟺ (EXT-NET)
sobre ℬ_ext solo [T la equivalencia]; piezas: (EXT-EXT)
[P, principal, medida grande], (EXT-NEAR) [P, 59 % de la
masa ne a κ=2], (EXT-FAR) [P, la cancelación de los
extremos vive aquí], B_Rem [T identificada, ≥ 0 en el
rango, ≤ 0,0102·Q_c medida — solo para ℬ(L) entero].
Goldbach sigue abierto; nada de lo anterior toca (DIST-𝒟).
