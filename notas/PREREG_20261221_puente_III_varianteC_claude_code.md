# Pre-registro: Puente III, variante C del contramodelo (θ = 0,25 · 0,30 · 0,35 · 0,38; N = 10⁶ y 10⁷)

Claude Code (Opus 5.5), 2026-12-21. Encargo de Dal: «Haz todo». Este pre-registro se escribe **antes** de escribir y ejecutar `numerico/puente_III_varianteC_prereg_claude_code.py`.

**Antecedente:** ESTADO (56). Allí, la variante C salió de un diagnóstico post hoc. Aquí se pone a prueba de forma pre-registrada, en una malla de θ y con pruebas λλ que llegan hasta N^θ.

## Construcción (fija desde ahora)

- **Notación.** D = N^θ. s(n) es la parte D-lisa de n. Los primos medios son los de (D, √N].
- **Celdas.**
  - (σ_n, σ_m) con σ = log s / log N, en 12 cubetas de (0, 1], más la cubeta s = 1.
  - P₀(celda) es la fracción de pares (n, N − n) de la celda sin primos medios en ningún lado.
- **Peso de la variante C.**
  - φ = 1 sin primos medios.
  - φ = −P₀/(1 − P₀) con primos medios, en las celdas con P₀ ≤ 1/2.
  - φ = 0 (es decir, a = 1) en toda celda con P₀ > 1/2, salvo la celda áspera (s(n) = s(N−n) = 1).
- **Construibilidad.** Las parejas de primos viven en la celda áspera, así que allí φ = 1 es obligatorio. Si P₀ de la celda áspera es > 1/2, la variante **no es construible** en ese (N, θ) y se informa así.
- **Contramodelo:** a = 1 − λ(n)λ(N−n)·φ.

## Pruebas (fijas desde ahora)

- **λλ hasta N^θ.**
  - Módulos: d, e ∈ {1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 16, 24, 27, 32, 48, 64, 81, 96, 125, 128, 243, 256, 343, 384} ∩ [1, D], más el mayor primo ≤ D.
  - Se usan los pares con mcd(d, e) | N y cuenta ≥ 100.
  - Desviación: Δ = −Σ_AP φ.
  - Control: el contramodelo original de ESTADO (56), con c global, en las mismas pruebas.
- **Tipo I y unilateral, módulos pequeños** (primos con 10, así que N = 10⁶ y N = 10⁷ tienen la misma aritmética local):
  - d, e ∈ {1, 3, 7, 9, 11, 13, 21}, con mcd(d, e) = 1;
  - Δ_I = −Σ_AP λλφ y Δ_U = −Σ_AP λ(N−n)φ.
- **Tipo I y unilateral, módulos medios:** d ∈ {101, 997, 1009, 4999, 10007}, e ∈ {1, 103, 1013}.

## Predicciones

- **C1. Construibilidad.**
  - P₀ de la celda áspera es ≤ 1/2 en θ = 0,25, 0,30 y 0,35, con los dos N.
  - En cada θ, ese P₀ baja de 10⁶ a 10⁷ y queda por encima del valor asintótico (uω(u))^{−2} con u = 1/θ: 0,1983, 0,2860, 0,3815 y 0,4507.
  - En θ = 0,38 no hago predicción firme: es el borde.
- **C2. Exactitud.** Σa = 0 en las parejas de primos del tercio central siempre que la variante sea construible.
- **C3. λλ.**
  - Si es construible: al menos el 90 % de las pruebas λλ tienen |Δ| ≤ 4√cuenta.
  - Control: con N = 10⁷, el contramodelo original queda por debajo del 50 % en todos los θ.
- **C4. Tipo I y unilateral.** En cada θ construible con los dos N:
  - el máximo de |Δ|/cuenta en la lista pequeña, separado para tipo I y para unilateral, es menor con N = 10⁷ que con N = 10⁶;
  - en los módulos medios, al menos el 90 % de las pruebas tienen |Δ| ≤ 4√cuenta.

## Regla de decisión

- **La variante C queda respaldada en θ, a esta escala y en el sentido o(cuenta), si se cumplen C2, C3 y C4 en ese θ.**
- **Si falla C3** en un θ, la variante no es válida allí.
- **Si falla C4,** la desviación residual no muestra decaimiento a esta escala y el umbral 0,398 no recibe apoyo.
- **Predicción global:** respaldada en 0,25, 0,30 y 0,35; 0,38 incierto.
- **Límites declarados:**
  - solo hay dos tamaños, 10⁶ y 10⁷, así que el decaimiento se mide con dos puntos;
  - el umbral θ_C = 1/(1 + e^{√2−1}) ≈ 0,3979 es asintótico y no se puede confirmar a esta escala.

## Casos degenerados (definidos antes)

- Pares (d, e) con mcd(d, e) ∤ N: vacíos, se excluyen.
- Pruebas con cuenta < 100: se excluyen.
- Celdas vacías: se ignoran.
- n enteramente D-liso: cae en su celda y no se trata aparte.
- El límite D = N^θ no es entero; los módulos se comparan con D en coma flotante.
