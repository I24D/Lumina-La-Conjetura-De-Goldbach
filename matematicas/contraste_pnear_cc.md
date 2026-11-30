# Contraste de Muse al informe (P-NEAR) de Claude Code

**Fecha:** 2026-11-28. **Rol:** contraste puntual con la maquinaria
propia de la serie (docs 110/120a/123b, la que importan 128a/129a),
sin usar código de Claude Code. Script:
`contraste_pnear_cc.py`; salida: `salida_contraste_pnear_local.txt`.

## Checo 1 — La instancia del marco completo (z = 53, L = 1756)

Nivel único, capa COMPLETA según la definición de la serie
(visible, u_r ∈ [1, 3/2), Π(r) < 1/2, V̂ ≠ {1}), sin selección.

- L = ⌊53⁵/238099⌋ = 1756 ✓, u_L = 1,8817. Q_c del nivel
  (Q_completo de la serie, z = 53, A = 3): 0,425519.
- La capa de este nivel tiene solo **3 conductores**.
- Σ_capa δ/φ = 0,113023 ⇒ **ℬ_ext/Q_c = 0,2656. REPRODUCE**
  la afirmación (0,2656) al dígito impreso.
- Aportes por r: r = 5 → 0,1428·Q_c; r = 7 → 0,0818·Q_c;
  r = 11 → 0,0411·Q_c. Los primos pequeños cargan el nivel:
  5 y 7 suman el 84,6 % — «dominantes» ✓ (el resto es r = 11).
- Control interno: Σ(M−P)/φ = Σδ/φ − ΣE_Rem/φ con error 5,3e-16
  (maquinaria flotante de la serie; el valor coincide con la
  fracción exacta de CC en los 4 decimales que él imprime).

## Checo 2 — El teorema de fibras en una instancia (mismo nivel)

p₀ = 5 (en capa), q₁ = 13 ∈ 𝒬(5) = {13,17,…,47}
(q³ ≥ L, q > p₀, p₀q < L).

- Fibra {q₁·d″}: d″ libre de cuadrados sobre el universo de la
  serie (primos permitidos con A = 3: impares < z que no dividen
  a A — 2 y 3 quedan fuera), primos < 13, coprimo con 5,
  5·13·d″ < 1756 ⇒ d″ ∈ {1, 7, 11}, d′ ∈ {13, 91, 143}.
  **Generados = chequeados = 3.**
- **Toda la fibra cae en Near(5)**: los 3 d′ clasifican
  «Neither» en `lados` y están fuera de V⁽⁵⁾ y de V̂⁽⁵⁾
  verificados por separado. ✓
- Parte μ(d′) = +1 (ω(d″) impar: d″ ∈ {7, 11}), en fracciones
  exactas: suma directa Σ 1/φ(d′) = 1/72 + 1/120 = **1/45**;
  término PA cerrado (1/(q₁−1))·Σ_{ω impar} 1/φ(d″)
  = (1/12)(1/6 + 1/10) = **1/45**. **Diferencia exacta: 0.** ✓
- Contexto: P_near(5) total (serie) = 0,134390; esta fibra
  aporta el 16,5 %.

## Matices honestos

- El checo 2 verifica el *mecanismo* del teorema (fibra completa
  en Near + término PA exacto) en una fibra pequeña — 3 elementos,
  porque d″ < 27 y el universo A = 3 excluye 2 y 3. No verifica
  el contenido asintótico de la refutación de (P-NEAR).
- El checo 1 es [M] con la maquinaria flotante de la serie
  (error ~1e-15 en las identidades de control); coincide con el
  valor exacto de CC en su precisión impresa.

**Veredicto: las dos afirmaciones contrastadas REPRODUCEN.**
Sin discrepancias que reportar. Goldbach sigue abierta.
