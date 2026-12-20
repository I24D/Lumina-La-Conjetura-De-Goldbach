# PRE-REGISTRO: blanco de paridad mínimo en el LP de clases de T2

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-20. **Encargo:** Dal: «Continúa, debemos encontrar esa solución».
**Contexto:** ESTADO 42 mostró que H_½ no se reduce por cotas separadas y que pide información de capas, además de paridad. La vía de paridad pura es T2: BV + Chen + H_λ(s) en 32 tests bilaterales, y basta s ≤ s* ≈ 0,0017. Su s* se validó en `d1_lp_media_semidimensional_claude_code.py`.
**Pregunta:** ¿cuál es el blanco de paridad **más pequeño** que, con BV y Chen, implica G > 0 en el modelo de clases? ¿Basta **una sola desigualdad unilateral** sobre un funcional de Liouville agregado? ¿Qué tests usa?

**Experimento:** solo LP en el modelo (sin datos de primos). Script `numerico/d1_blanco_paridad_minimo_claude_code.py`, escrito después de sellar este archivo.

## Definiciones fijadas antes de ejecutar

- **Clases:** las 1759 (todas las Σlo ≤ 1 ≤ Σhi, también las de masa nula). Masas g con Richardson h = 1/8000 y 1/16000, como en T2.
- **Filas de criba:** f/F de cada test con holgura 10⁻³ y nivel ϑ. **Chen:** Σμ(W₀ − P_c) ≥ m₀ = 0,0026817.
- **Tests:** los 32 de T2. En la variante «todos», todos los monomios de tipos no-S con Σhi < ϑ.
- **Casos degenerados:**
  - tests con S_k ≤ 10⁻¹² (sin fila de paridad);
  - filas con s ≤ 0 (sin cota superior) o f(s) = 0 (sin cota inferior).
- **Dual:** multiplicadores de HiGHS en s = s*/2. La fila agregada es la combinación de las filas de paridad con esos multiplicadores. Su tolerancia s_agg se mide respecto de Σ_k|c_k|·S_k.
- **Escalas comunes** (sin comparar porcentajes de normas distintas):
  - amplitud c excluida en ν_c = g(1 + cλ);
  - holgura absoluta en unidades XV.

## Predicciones

- **P1.** El dual de T2 en ϑ = 1/2 usa pocas filas de paridad: ≤ 6 de las 64 unilaterales, dominadas por la constante y por tests de grado 1 de tipos pequeños.
- **P2.** Una sola fila unilateral agregada reproduce G₀ en s*/2 (por dualidad, seguro) y tiene s*_agg ≥ s* en su propia norma. En la familia ν_c excluye una amplitud c del mismo orden que H_λ (≲ 0,01), no del orden de H_½ (0,36).
- **P3.** Con todos los monomios de nivel 1/2 y H_λ(0) en todos ellos, el mínimo de Σμ·w_𝒯 sigue por debajo de 0,958·Sh_𝒯: H_½ no queda implicada.
- **P4.** Con todos los monomios, G₀(s = 0) en ϑ = 1/2 sube respecto de 0,0067·G^g, pero menos de un factor 10.
- **P5.** Con ϑ = 1 y todos los monomios, Goldbach sale con s* > 0,067 (el valor con 32 tests).

## Criterio de interpretación

- Si P2 da c* ≲ 0,01, el blanco agregado es tan exigente como H_λ en la dirección de paridad. Su ventaja sería solo de forma: una desigualdad unilateral en vez de 64.
- Si da c* ≳ 0,1, sería un blanco de paridad realmente más débil. Habría que certificarlo con aritmética exacta, como D1.
