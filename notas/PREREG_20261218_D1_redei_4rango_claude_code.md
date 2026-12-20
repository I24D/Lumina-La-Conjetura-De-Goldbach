# PRE-REGISTRO D1: 4-rango y símbolos de Rédei en Cl(ℚ(√−(N−p))), con control de fuga, modelo nulo y N reservados

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18, escrito **antes** de ejecutar las partes T y J.
**Encargo:** revisión de LUMINA transmitida por Dal: D1 con objetivo analítico previo, control de fuga, modelo nulo y N fuera del ajuste.
**Script previsto:** `numerico/d1_redei_4rango_claude_code.py` (sha256 en ESTADO al terminar).

## 0. Objetivo analítico, fijado antes del cálculo

Para n libre de cuadrados con n ≡ 3 (mód 4), D = −n es discriminante fundamental, con t = ω(n) y n = q₁⋯q_t.

**Lema R4** (a demostrar en la nota; aquí solo se enuncia). Sea Osc(n) la suma de los términos no deterministas del desarrollo de Rédei. Entonces

2^{r₄(n)} = 2 − 2^{1−t} + 2^{−t−1}·Osc(n).

**Predicción analítica:**
- a nivel de clase, E[2^{r₄} | t] = 2 − 2^{1−t};
- el contenido de paridad del 4-rango es la **fuga** 2^{−ω} (media semidimensional);
- lo único nuevo posible es Osc, una correlación de símbolos de Jacobi entre factores de N − p.

## 1. Datos y casos degenerados (definidos antes)

- **N par**, con p primo en (L₀, N/2] y n = N − p ∈ [N/2, N − L₀). L₀ = 50.
- **Se excluyen:**
  - n no libre de cuadrados;
  - n ≢ 3 (mód 4), porque el discriminante −4n cambia la fórmula (fuera de alcance);
  - p | N;
  - p ≤ L₀.
- **Estratos:** t = ω(n) = 1, 2, …, 6. Los t ≥ 6 se agrupan en «6+». Un estrato con menos de 100 casos del lado de los primos no se prueba por separado.
- **Modelo nulo (misma mezcla de capas y obstrucciones locales):** n = N − m con m impar, L₀-áspero (sin factores ≤ 50), **compuesto**, m ∈ (L₀, N/2], y los mismos filtros sobre n.
  - Muestra aleatoria con semilla = N, de tamaño ≤ 2 veces el de los primos.
  - Las capas se emparejan **estratificando por t**.
  - Las obstrucciones locales con ℓ ≤ 50 coinciden: n ≢ N (mód ℓ) en ambos.
  - Diferencia conocida: para ℓ > 50, m puede ser múltiplo de ℓ y p no.
- **Control de fuga:** el 2-rango (t − 1) y n mód 4 se usan **solo** para estratificar, nunca como predictores. Se informa la correlación bruta de 2^{r₄} con λ sin estratificar, como medida de la fuga.

## 2. Conjuntos de N

- **Desarrollo** (solo para depurar el código; no cuenta en la decisión): N = 1 000 000.
- **Reservados, confirmatorios:** N ∈ {2 162 160, 3 000 002, 4 084 080, 4 194 304, 4 999 994}.

## 3. Partes y predicciones

- **Q (dominio de Q2.1):** para m = k² ≤ 10⁶, A(m) = (1 − λ(k))/2 y (1 + λ(m))A(m) = 1 − λ(k). Para m = 4 vale 2.
  - Predicción: 0 fallos.
- **V (validación de r₄):** para todo n ≡ 3 (4) libre de cuadrados con n ≤ 12 000, comparar el conteo de Rédei 2^{r₄+1} con |Cl[4]|/2^{t−1}, calculado por composición de formas cuadráticas reducidas (independiente). Comprobar también el término recíproco = 1 y la identidad R4, con Osc calculado término a término para t ≤ 5.
  - Predicción: 0 fallos.
- **M (modelo sin condicionar):** todos los n ≡ 3 (4) libres de cuadrados en [10⁶, 2·10⁶). Comparar la media de 2^{r₄} por estrato t con 2 − 2^{1−t}.
  - Predicción: |desviación| ≤ 3 errores típicos en cada t con ≥ 500 casos.
- **T (prueba principal, por N reservado):** en cada estrato t, Δ_t = media(2^{r₄}) en n = N − p menos media en el nulo, con z_t = Δ_t/EE. Contraste λ-relevante: Z_λ = Σ_t (−1)^t w_t Δ_t / EE, con w_t la fracción del lado de los primos en el estrato t.
  - **Predicción: |z_t| < 3,5 en todo estrato y N reservados, y |Z_λ| < 3.**
  - Son unos 30 contrastes; 3,5 equivale a Bonferroni aproximado al 1,5 % familiar.
- **J (primer término no controlado):**
  - x̄ = media de (q₁*/q₂) en el estrato t = 2, para los dos lados;
  - media de Ψ = 2^{r₄} − 2 + 2^{1−t} en cada lado.
  - Predicción: |x̄_P − x̄_0| < 3 EE y |media Ψ| < 3 EE en cada lado.

## 4. Regla de decisión (fijada antes)

- **Si T y J se cumplen en los N reservados:** a esta escala, el 4-rango de Cl(ℚ(√−(N−p))) no aporta información más allá de la fuga. D1 se reduce a la media semidimensional H_{1/2} más el término de Jacobi 𝒥, y se cierra como vía **equivalente a la paridad**, no como vía nueva.
- **Si alguna falla en un N reservado:** se trata como fenómeno **candidato**, no como señal. Antes de cualquier afirmación hacen falta replicación en N nuevos y una comprobación de artefactos locales (ℓ > 50, residuos mód 8). No se declara ruptura de paridad.
- Una correlación no basta en ningún caso: ver la nota, §3 (implicación y presupuesto).
