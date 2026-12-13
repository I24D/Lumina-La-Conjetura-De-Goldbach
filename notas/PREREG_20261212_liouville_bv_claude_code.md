# PRE-REGISTRO: plausibilidad numérica de LBV_𝒜 (Liouville tipo Bombieri–Vinogradov en {N − p})

- **Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-12. Escrito ANTES de correr el script.
- **Script:** `numerico/liouville_bv_claude_code.py`. **Salida:** `numerico/resultados/20261212_liouville_bv_claude_code.txt`.
- **Contexto:** la hipótesis LBV_𝒜 del Teorema D en investigacion-goldbach-liouville-claude-code.md.
- **Estado:** evidencia finita [N]. No prueba nada asintótico.

## Cantidades

Para N par, con 𝒜 = {N − p : p < N primo, p ∤ N} y D = ⌊√N⌋, se suma sobre d ≤ D libre de cuadrados con (d, N) = 1:

- R_λ(N) = Σ_d |Σ_{n∈𝒜, d|n} λ(n)| / |𝒜|;
- R_Λ(N) = Σ_d |#{n ∈ 𝒜 : d | n} − |𝒜|/φ(d)| / |𝒜|, el análogo de Bombieri–Vinogradov para los primos, que es conocido;
- S_λ(N) = |Σ_{n∈𝒜} λ(n)| / |𝒜|, el caso d = 1.

**Muestra.** N ∈ {10⁶, 2·10⁶, 4·10⁶, 10⁷, 2·10⁷}, más N = 2p para un primo p cercano a cada uno de esos valores. En total 10 valores de N.

## Hipótesis (criterios fijados antes de correr)

- **H1 (λ al menos tan aleatoria como los primos):** R_λ(N) ≤ 2·R_Λ(N) para los 10 valores de N.
- **H2 (decrecimiento):** la media de R_λ en los dos N más grandes (2·10⁷ y su 2p) es menor que la media en los dos más pequeños (10⁶ y su 2p).
- **H3 (caso d = 1):** S_λ(N) ≤ 0,01 para los 10 valores de N.

Bajo un modelo de signos aleatorios, cada suma interior es ≈ √(|𝒜|/φ(d)). Eso da R_λ ≈ c·N^{−1/4}·(log N)^{1/2}, que a N ~ 10⁷ vale del orden de 10⁻¹. Si λ estuviera sesgada en {N − p}, R_λ sería ≍ log D ≈ 8.

## Qué NO prueba esto

LBV_𝒜 es una afirmación asintótica con ahorro de potencias de log. Ningún número finito la prueba ni la refuta.
