# Pre-registro: Hipótesis Puente III, contramodelo con Chowla binaria de reflexión

Claude Code (Opus 5.5), 2026-12-21, escrito ANTES de ejecutar `numerico/puente_III_contramodelo_claude_code.py`.

**Hipótesis H_λλ(θ):** para d, e ≤ N^θ, Σ_{n<N, d|n, e|N−n} λ(n)λ(N−n) toma el valor del modelo (≈ 0 sobre todos los enteros).

**Contramodelo propuesto [P]:**
- a_n = 1 − λ(n)λ(N−n)·φ(n), con φ = 1 si ni n ni N − n tienen factores primos en (N^θ, √N], y φ = −c en otro caso;
- c = P₀/(1 − P₀), donde P₀ es la proporción de pares sin factores medios. Requiere P₀ ≤ 1/2 para que a_n ≥ 0.
- Mata las parejas de primos (n, N − n) con n en el tercio central: allí no hay factores medios y λλ = +1, así que a = 0.
- Conserva, salvo ruido:
  - los datos de tipo I (Σ_{d|n, e|N−n} a_n, para cualquier d, e);
  - los momentos λλ con módulos ≤ N^θ;
  - los momentos λ unilaterales.
- Esto se apoya en la aleatoriedad tipo Chowla/Elliott de λλ frente a la divisibilidad media, que solo se puede comprobar numéricamente.

**Predicciones (N = 10⁷, θ = 1/4):**
- P1: Σ a_n sobre las parejas de primos del tercio central = 0. En el modelo verdadero (a = 1) hay más de 10⁴.
- P2: en los momentos λλ con d, e ≤ N^{1/4}, en los de tipo I con módulos de hasta ~10⁴ en cada lado y en los unilaterales λ(n), la desviación del contramodelo es de orden de ruido: |Δ| ≤ 4√(cuenta) en al menos el 90 % de las pruebas.
- P3: el contramodelo de Selberg (a = 1 − λλ) se desvía en los momentos λλ por ≈ −cuenta (|Δ|/cuenta ≥ 0,9).
- P4: P₀(θ) ≈ (2θ)², con error relativo ≤ 25 % para θ ∈ [0,2; 0,45]. El cruce P₀ = 1/2 cae en θ ∈ [0,30; 0,40] (la predicción asintótica es 1/(2√2) ≈ 0,354).

**Casos degenerados (definidos antes):**
- n con λ y φ indefinidos: no hay, porque todo n ≥ 1 tiene Ω.
- Pares con mcd(d, e) ∤ N: se excluyen, porque su cuenta es vacía.
- Los primos ≤ √N en el borde no cuentan como pares de Goldbach del tercio central.

**Regla de decisión:**
- Si fallan P1 o P3, el contramodelo está mal construido.
- Si falla P2, el contramodelo no es válido a esta escala y se informa.
- Si P4 sale fuera del rango, se informa la diferencia con el umbral asintótico.
