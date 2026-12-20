# PRE-REGISTRO: el cociente P/T en la realidad (paridad P₁ frente a P₂)

- **Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-12 (America/New_York). Escrito ANTES de correr el script.
- **Script:** `numerico/paridad_P_T_claude_code.py`. **Salida:** `numerico/resultados/20261212_paridad_P_T_claude_code.txt`.
- **Estado:** pre-registro. Los números que salgan son evidencia finita [N], no prueba.

## Definiciones

Para N par y 0 < β ≤ 1/3, se consideran los n = N − p, con p primo, tales que n ≥ N^β y n no tiene factores primos < N^β. De ellos:

- **c₁(N)** cuenta los n primos (capa P₁);
- **c₂(N)** cuenta los n = q₁q₂ con N^β ≤ q₁ ≤ q₂ primos (capa P₂).

Además:

- T = c₁ + c₂ y P = c₁ − c₂, así que masa(P₁) = c₁ = (T + P)/2.
- R(N) = c₁/T = (1 + P/T)/2. P > −T equivale a R > 0.
- Con β = 1/3 no hay más capas: tres factores ≥ N^{1/3} darían n ≥ N. Con β = 1/8 se ignoran las capas P₃ y superiores; Chen las trata con pesos.

**Predicción de Hardy–Littlewood (sin ajuste).**
- Las condiciones locales de «n primo» y de «n = q₁q₂ con factores grandes» frente a «N − n primo» son iguales: n mod ℓ es uniforme en las clases no nulas en ambos casos. Por eso la serie singular S(N) se cancela en el cociente.
- c₂/c₁ ≈ ρ(N) := Σ_{q₁ primo, N^β ≤ q₁ ≤ √N} (π(N/q₁) − π(q₁) + 1) / (π(N) − π(N^β)).
- R_pred(N) = 1/(1 + ρ(N)).
- Límite: ρ → log((1−β)/β). Da R_∞ = 1/(1 + log 2) = 0,5906 para β = 1/3 y 1/(1 + log 7) = 0,3395 para β = 1/8.

## Muestra

- 120 valores pares de N en [10⁶, 2·10⁷].
- Incluye potencias de 2, primoriales y sus múltiplos (S(N) grande) y N = 2p (S(N) mínimo).
- β ∈ {1/3, 1/8}.

## Hipótesis (criterios fijados antes de correr)

- **H1 (modelo aleatorio):** |R(N)/R_pred(N) − 1| ≤ 0,05 para todo N de la muestra y ambos β.
- **H2 (margen):** min_N R(N) ≥ 0,25 para ambos β, es decir, P ≥ −0,5·T en toda la muestra.
- **H3 (estabilidad):** la desviación estándar relativa de R(N)/R_pred(N) sobre la muestra es ≤ 0,02 para cada β.

## Qué NO prueba esto

Que R(N) esté lejos de 0 en la muestra no dice nada sobre N grandes. La barrera de paridad es de demostración, no de datos: el experimento solo mide el margen real que una prueba tendría que capturar.
