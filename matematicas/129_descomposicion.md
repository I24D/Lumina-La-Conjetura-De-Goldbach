# Doc 129 — Descomposición de ℬ(L), extremos y errata integrada del doc 128

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2).
**Fuentes:** doc 129a (descomposición y localización) y doc 129b
(errata del doc 128 y caza completa). **Etiquetas:** [T] = teorema,
[M] = medición/verificación, [P] = pendiente.

## 0. Veredictos

| Objeto | Estado tras el doc 129 |
|---|---|
| Descomposición de ℬ(L) | **Demostrada [T]:** ℬ(L) = ℬ_ext + B_Rem |
| Defecto total de capa | **Σ_capa δ/φ = ℬ_ext [T]** |
| Ruta de (NET-LAYER) | Ya no pasa por E_Rem ni por (EREM-SIGN) |
| Divisores extremos | Término principal positivo [T la forma; M el tamaño] |
| «Frontera delgada» | **Refutada como descripción [M]** |
| (NET-CUT) | Reformulado por piezas como **(NET-CUT′)** [P] |
| Errata del doc 128 | Seis puntos verificados e integrados (§4) |

## 1. La descomposición demostrada y su corolario

La Identidad C escribía el neto Σ_capa (M−P)/φ como ℬ(L), la suma
complementaria sobre los divisores externos de cada n = r·d′. El
doc 129a separa ese complementario en dos piezas disjuntas: los
divisores r′ ∈ capa que fallan el corte r′λ(n/r′) ≥ L y los
divisores r′ ∉ capa.

La primera pieza es exactamente el conjunto de pares Rem
[T]: para n con λ(n) ≥ L, fallar el corte equivale a pertenecer
a V̂⁽ʳ′⁾ ∖ V⁽ʳ′⁾ = Rem(r′). Su suma es, por definición de E_Rem,

$$
B_{\mathrm{Rem}}=-\sum_{r\in\mathrm{capa}}\frac{E_{\mathrm{Rem}}(r)}{\varphi(r)}.
$$

Definiendo ℬ_ext como la suma procedente solo de divisores
externos propiamente dichos, se obtiene

$$
\mathcal B(L)=\mathcal B_{\mathrm{ext}}(L)+B_{\mathrm{Rem}}
\qquad [T].
$$

**Corolario [T].** Como δ = E_Rem + M − P, la pieza Rem entra en
δ y en ℬ(L) con signos opuestos y se cancela dentro del total:

$$
\sum_{r\in\mathrm{capa}}\frac{\delta(r)}{\varphi(r)}
=\mathcal B_{\mathrm{ext}}(L)
\qquad [T].
$$

Por tanto, (NET-LAYER) equivale a acotar ℬ_ext solo. La ruta ya
no necesita una hipótesis de signo para E_Rem: **(EREM-SIGN)
sale de la ruta de (NET-LAYER)** y queda solo para ℬ(L) entero
o para preguntas puntuales sobre δ(r).

## 2. Los extremos como término principal

Para cada n del soporte de ℬ_ext, los divisores r′ = 1 y r′ = n
son siempre externos. Sus contribuciones conjuntas son

$$
\frac{\mu(n)}{\varphi(n)}+\frac{1}{\varphi(n)}
=\frac{1+\mu(n)}{\varphi(n)}
\qquad [T].
$$

Como n es libre de cuadrados, esta cantidad es 0 si μ(n) = −1 y
2/φ(n) si μ(n) = +1. La pieza extrema es por tanto una suma
positiva pura, sin cancelación interna:

$$
\mathcal B_{\mathrm{ext}}^{\mathrm{ext}}
=\sum_{\substack{n\in\mathcal N(L)\\ \mu(n)=+1}}\frac{2}{\varphi(n)}
\ge 0
\qquad [T].
$$

En ventana mide **0,24–0,61·Q_c**, sin decaimiento [M]. No es
una frontera pequeña ni una pieza controlada por una constante
pequeña: es un término principal que cualquier ataque debe
cargar explícitamente. La pieza externa no extrema lo cancela
hasta dejar un defecto total de solo **0,03–0,09·Q_c** en los
niveles capados medidos. La cancelación central de ℬ_ext es,
por tanto, **extremos ↔ externos de conductor grande**, no una
cancelación local junto a un corte.

## 3. Localización: la «frontera delgada», refutada como descripción

El doc 129a mide la masa no extrema con dos distancias: ρ₁,
la distancia multiplicativa al corte r′λ(n/r′) = L, y la
distancia a la banda de capa en la escala u. Cerca del corte 1
(ρ₁ ∈ [1/2, 2]) hay solo el **0,4 %** de la masa absoluta no
extrema [M]. La imagen de dos fronteras delgadas como sede del
residuo es falsa como descripción.

La pieza κ-lejana representa el **48 %** para κ = 1,5, el
**41 %** para κ = 2 y el **29 %** para κ = 4 de la masa no
extrema [M]: decae despacio, no como una capa límite. A κ = 2,
el **99,4 %** de esa masa lejana está del lado de conductores
grandes, es decir, de **complementos d″ pequeños**, y su signo
negativo la convierte en el socio principal de cancelación de
los extremos. Sí existe concentración moderada junto a la
banda en escala u (59,2 % a factor 2), pero no junto al corte 1.

**(NET-CUT) reformulado.** El blanco pasa a ser acotar ℬ_ext
por piezas: (i) los extremos explícitos
ℬ_ext^{ext}; (ii) la pieza externa no extrema cercana a la
banda en escala u; y (iii) la pieza lejana, cuya reagrupación
natural es por el complemento pequeño d″. Esa reagrupación es
la ruta candidata para tratar la pieza lejana; no se ejecuta
todavía en este doc.

## 4. La errata del doc 128, aplicada

El doc 129b verificó las seis correcciones de la auditoría
128c; todas se sostienen y ninguna tumba un teorema del 128:

1. **Aritmética [T]:** 23·19·7³ = **149891**, no 149899; y
   27625^{2/3} = **913,83585**, no 914,24. El mínimo global
   27625 y el primer primo posible no cambian.
2. **Umbral de z:** se retira la afirmación «z > 998»; lo
   demostrado queda en **z ≥ 919**.
3. **Umbral de signo en el 128a:** donde el registro decía
   L/r ≤ 1331 para E_Rem ≤ 0 debe leerse **27625**, tras el
   Teorema de signo extendido del 128b.
4. **Cifra de z = 83:** el 0,0670 del 128a es el **máximo
   sobre los cuatro niveles capados**, no una exploración
   global de los niveles del marco.
5. **Salvedad de K1:** en el 128a las sumas ponderadas se
   comparan en **flotante**; solo las sumas internas de
   Möbius son exactas en enteros.
6. **Caza completa:** la re-ejecución cubre **26995/26995**
   instancias de control y **3210/3210** objetivo, sin ningún
   E_Rem > 0 y sin ningún ω = 3 en fibra alguna. La submuestra
   original era engañosa en composición: contenía **660 de
   las 678** instancias de control con Rem, con densidad
   aparente del 29 % frente a la real del **2,5 %**.

## 5. Inventario (H2) actualizado

- **(FC-2)** [P].
- **(NET-CUT′)** [P]: acotar ℬ_ext con la descomposición
  del §3 — extremos explícitos, pieza cercana a la banda en
  escala u y pieza lejana reagrupable por d″. La ruta de
  (NET-LAYER) ya no pasa por E_Rem.
- **(P-NEAR)** [P].
- **(EREM-SIGN′)** [P]: solo para z ≥ 919; tras el §1 ya
  solo es relevante fuera de la ruta del neto.
- **(BAND-LOW-NONDEG)** [P].
- **(SLAB-V′)** [P], con la familia (POS); estrato 5 [T].

Goldbach sigue abierto.
