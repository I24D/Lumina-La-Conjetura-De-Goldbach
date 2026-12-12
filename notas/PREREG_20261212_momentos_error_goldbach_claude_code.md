# PRE-REGISTRO — momentos 2 y 4 del error de Goldbach (barrera de Bessel)

- **Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-12 (America/New_York).
- **Escrito ANTES de correr** `numerico/momentos_error_goldbach_claude_code.py`.
- **Estado:** PROPUESTA. No es revisión independiente (regla 4).

## Objeto

- G(N) = Σ_{p+q=N} log p · log q, sobre pares ordenados de primos (incluye p = q). Es la misma G que el repositorio Lean-Goldbach (Alpha Squared Labs).
- S2(N) = 2·C2·Π_{ℓ|N, ℓ>2} (ℓ−1)/(ℓ−2), con C2 = Π_{ℓ>2} (1 − 1/(ℓ−1)²).
- err(N) = G(N) − N·S2(N), para N par.
- Momentos por bloque diádico B_k = (2^k, 2^{k+1}], solo N pares: M_{2j}(k) = Σ_{N∈B_k} |err(N)|^{2j}, con j = 1, 2.
- Rango: k = 14 … 23 (N hasta 2^24 ≈ 1,68·10⁷).

## Por qué importa

- Bessel/Chebyshev: #{N ∈ B_k : G(N) ≤ (1−c)·N·S2(N)} ≤ M_{2j}(k) / (c·2^k·min S2)^{2j}.
- Si el error típico es de tamaño √N·log N, entonces M_2 ≍ X²·log²X. El segundo momento solo permite acotar el número de excepciones por bloque por ≍ log²X, no por cero.
- M_4 ≍ X³·log⁴X; para tener ninguna excepción basta M_4 ≪ X^{4−η}. El margen es X^{1−η}.

## Hipótesis (con criterios fijados de antemano)

- **H1 (techo de Bessel).** El cociente M_2(k) / (X_k²·(ln X_k)²), con X_k = 2^k, está en [0,05; 20] para todo k, y su razón máx/mín es ≤ 10. Si sale fuera: H1 refutada.
- **H2 (escala del cuarto momento).** El exponente local e4(k) = log₂(M_4(k+1)/M_4(k)) cae en [2,7; 3,5] para todo k ≥ 16. Si algún k cae fuera: H2 refutada en ese k (se informa cuál).
- **H3 (margen del cuarto momento).** El cociente M_4(k) / (c·X_k)⁴, con c = 1/2 y S2 ≥ 1,32, es < 1 desde algún k₀ ≤ 18 y decrece con k. Si no: H3 refutada.
- **H4 (puntual).** max_{N∈B_k} |err(N)| / (√N·ln N) ≤ 10 para todo k.

## Controles

- G(N) por FFT, contrastado con suma directa en 200 N al azar (semilla 20261212). Criterio: error absoluto ≤ 1e-3·N.
- Contraste de S2 con factorización directa en esos mismos 200 N.
- Ningún N par de 4 a 2^24 tiene G(N) = 0. Es solo un control de cordura (Goldbach está verificada hasta 4·10¹⁸).

## Qué NO se afirma

Pase lo que pase, nada de esto demuestra ni refuta Goldbach. Solo calibra qué momento tendría que controlar una prueba.

## Addendum (después de correr; no cambia las hipótesis)

- **Prueba previa.** Antes de la corrida principal hice una prueba de humo con kmax = 16. Vi los valores de k = 14–16 antes de la corrida completa. Las hipótesis H1–H4 no se tocaron.
- **Control corregido.** El umbral del control «G(N) = 0» era 0,5. Daba un FAIL espurio en N = 4, porque G(4) = (ln 2)² ≈ 0,48. Lo cambié a 0,25, por debajo de cualquier representación posible.
- **Rango.** En el script, B_k excluye 2^k y empieza en 2^k + 2.
- **Resultados** (`numerico/resultados/20261212_momentos_error_goldbach_claude_code.txt`):
  - H1: PASS.
  - H2: REFUTADA en k = 16 y 18 (3,512 y 3,518 > 3,5).
  - H3: REFUTADA (k₀ = 20, no ≤ 18; el cociente sí decrece desde k₀).
  - H4: PASS (máx 6,59).
