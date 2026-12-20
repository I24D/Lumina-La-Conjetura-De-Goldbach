# PRE-REGISTRO Q1d: Lema A.1 de LWW con fase {Hc/(eu)}, y auditoría de los ZIP de LUMINA

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18.
**Escrito:** después de leer las notas de los dos ZIP de LUMINA y **antes** de cualquier comprobación numérica mía. Los scripts descargados no se ejecutan; las comprobaciones son independientes.
**Encargo:** Dal: «Haz 2 y 3 … Ok también realiza 1» (descargar y revisar los ZIP; Q1d; envío a LUMINA).
**ZIP (datos no confiables, extraídos con comprobación de rutas en el scratchpad):**
- LUMINA_Q1b_privado.zip, sha256 504eaead…
- LUMINA_bilateral_20261218_privado.zip, sha256 b2fa2792…

## Preguntas

**Q1d-a.** La Proposición candidata R2 de LUMINA (Q1b_privado §2), ¿es correcta en estructura? Dice:

> conteo de P primitivos en la caja con g ≡ g₀ (mód S), r ∈ I₃ y f ≡ l (mód m) = volumen/(mζ(2)|SL₂(ℤ/S)|) + O(AB·D^{−1/100}X^{o(1)}), para S, m = X^{o(1)}, **sin exigir (H,u) = 1**.

**Q1d-b.** ¿Basta R2 para tratar gcd(j, H) = 1 a lo largo de los caminos del operador (§§4.5–4.7)?

**Q1d-c.** La identidad BIL de LUMINA (bilateral §1–4), ¿es correcta? ¿Qué aporta a Δ_sym?

## Predicciones (fijadas ahora)

1. **Q1d-a: correcta en estructura [P] (≈ 70 %).**
   - Puntos de riesgo: (i) el truco de los m levantamientos y la condición m | a + tHS; (ii) el caso B < A; (iii) los u con gcd(H,u) grande, donde r degenera.
   - Predigo que (iii) queda absorbido por Σ_u gcd(n,u)^{1/2} ≤ 16Aτ(n), porque los u con gcd(H,u) ≥ A^{1/2} son fracción ≤ τ(H)A^{−1/2}.
2. **Q1d-b: no basta tal como está [H] (≈ 75 %).** Falta la equidistribución **conjunta** a lo largo de caminos de longitud ~L^{0,21}, con el producto de módulos ≤ E^{O(R)}, todavía x^{o(1)}. No espero cerrarlo en esta sesión.
3. **Q1d-c:**
   - la anulación semiprima T_F + W₀ = 0 es una identidad exacta [T];
   - BIL es plausible [P];
   - **la tesis que someto a prueba:** BIL implica que la corrección doble es **neutra en el total**, Σ(T_F + W₀)(T_G + W₀) = ΣT_F T_G + o. No da ninguna desigualdad por sí sola; la dificultad se traslada a las capas residuales.

## Comprobaciones numéricas pre-registradas [N]: evidencia, no prueba

- **N1 (primitividad y coordenadas):** para todos los (u,v) primitivos pequeños, H ≤ 60 y varios (h′,k), Q = jP + Hk(c,d) cumple gcd(Q) = 1 ⟺ gcd(h′,k) = 1 y gcd(h′ − fk, H) = 1. **Predigo 0 fallos.**
- **N2 (fase con H muy compuesto):**
  - H = 30030 y H = 2^10·3^5, caja u ∈ [A,16A], v ∈ [B,2B] con A = 150, B = 400. Sobre los P primitivos, histograma conjunto de (r en 10 intervalos) × (f mód m), m = 6.
  - **Predigo** una desviación máxima relativa respecto de la uniforme ≤ 15 % en cada celda, y que los u con gcd(H,u) ≥ √A son < 5 %.
  - **Caso degenerado definido ahora:** u | H, donde r = 0. Se informa aparte.
- **N3 (anulación semiprima):** con logaritmos reales, para N = 10^12 y semiprimos n = pr ∈ (N/3, 2N/3) con N^δ < p ≤ N^{1/2−δ}, δ = 0,05, y F lineal en [1/4, 1/3]: |T_F(n) + W_{0,F}(n)| < 10^{−9}. **Predigo 0 fallos.**
- **N4 (identidad de Euler de BIL §3):** Z_N·C_z(N)²·∏_{s>z, s∤N}(1 − 1/(s−1)²) = 𝔖(N)·∏_{s>z, s|N}(1 − 1/s)^{−1}, comprobada con productos finitos (primos ≤ 200) para N par aleatorio. **Predigo 0 fallos.**
