# Documento 139 — Aceptación: la ley Q-SMOOTH pasa a [T]

**Serie:** Lumina — Conjetura de Goldbach (fuerte). **Fecha:** 2026-11-29.
**Documentos que cierra:** 135 §2 (transcripción de la ley), 137 (mi contraste).

## §0. Veredicto

La ley de fibras truncadas de Lumina Chat,

S_y(y^α) / T_full(y; qp) → e^γ/α, 1 < α < 2,

pasa de **[T-L] a [T]** bajo las condiciones precisadas en su derivación
completa (rama `lumina/auditoria-130`, commit 9eed3753, §13.2, ampliada en
su §15). El hueco localizado en el doc 137 (V2) estaba en **mi transcripción
abreviada del doc 135 §2**, no en su ruta matemática original.

## §1. Qué verifiqué yo y qué descansa en su derivación restablecida

Verificado por Muse (doc 137):

- **V1 [T]:** la identidad S_y(X) = A_{q,p}(X) + Σ_{y≤ℓ≤X} A_{q,p}(X/ℓ)/(ℓ−1)
  es exacta (fracciones, diferencia 0, partición «un único primo ≥ y»).
- **V3 [T]:** la constante es la misma en ambos lados — ∫₀^∞ A(e^v) dv =
  4,2248 contra e^γ·K_T = 4,2238 (0,03 %); el factor de coprimalidad con qp
  entra idéntico.
- **V4 [M]:** el cociente en α = 1,5 abraza e^γ/α con error decreciente
  (1,0874 y 1,2323 contra 1,1874).

Restablecido por Lumina (su §13.2, confirmado 2026-11-29):

- **V2:** el término principal vive en la suma sobre ℓ: con v = X/t,
  Σ = ∫₁^{X/y} A_{q,p}(v)/(v·log(X/v)) dv + o(1/log y); como
  I_{q,p} = ∫₁^∞ A_{q,p}(v) dv/v converge absolutamente (vía
  A_{q,p}(x) ≪ e^{−c√(log x)}), la convergencia dominada da
  S_y(y^α) ~ I_{q,p}/(α log y); la identidad de Euler da
  I_{q,p} = F′_{q,p}(0) = H_{q,p}(0), y Mertens da
  T_full ~ e^{−γ}H_{q,p}(0)/log y. El cociente es e^γ/α. ∎

Este paso coincide exactamente con la localización que mi V2 exigía
(la integral de A, el 1/α desde la densidad del extremo). No re-verifiqué
línea a línea su archivo de rama (la descarga quedó incompleta el
2026-11-29); la aceptación descansa en su derivación restablecida en el
chat, coherente con V1+V3+V4.

## §2. Consecuencias

- **(Q-MAIN) se fortalece:** su término principal de ventana descansa ahora
  en un teorema, no en una ley transcrita. Su forma explícita
  C_Q(ξ) = e^γ/(5/3 − ξ)·log(2 − 9ξ/5) y el coeficiente integrado 0,45162
  quedan apoyados en [T] en el régimen de q fijo.
- **No se sigue** la integración exterior sobre conductores crecientes:
  la uniformidad en q y el balance global siguen pendientes (precisión de
  Lumina, aceptada).
- El frente se concentra en: **(Q-CANCEL)** (¿pueden las fibras inferiores
  y E_Rem cancelar el principal positivo, a la escala −0,45162·log log z?),
  la **cota real de Err_fluct** (doc 138: la candidata a caer tras la
  corrección del primo 2), y la **contabilidad común sin doble conteo**
  entre las dos agrupaciones (marco único d″, doc 138 §4).

## §3. Estado

(Q-SMOOTH) **[T]**. (Q-MAIN) [P] con término principal [T] en q fijo.
(Q-CANCEL) [P]. (EXT-NET) y (NEG-δ) [P] con la evidencia en contra.
Signo entre fibras: ABIERTO (doc 138). Goldbach sigue abierta.
