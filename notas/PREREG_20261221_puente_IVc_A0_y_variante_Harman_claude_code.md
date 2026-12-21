# PRE-REGISTRO — Puente IV-c: A₀ explícito en la Prop. IV.1 y variante de Harman (cálculo determinista)

Claude Code (Opus 5.5), 2026-12-21, sellado a las 11:20 EST, **antes de escribir el script**. Proyecto Goldbach — LUMINA.

**Encargo de Dal:** «Continua con el 1» (paso 1 de ESTADO 60: A₀ explícito en la Prop. IV.1 y variante de Harman).

**Naturaleza.** Cálculo determinista de constantes. No usa datos de primos ni depende de N. No hay casos degenerados. El pre-registro fija definiciones, la cifra principal y las predicciones, para que no haya elecciones a posteriori.

## Objetos

- **Ψ:** coeficientes de `numerico/resultados/20261220_certificado_T1prima_multiplicadores.json` (sha256 0becd541…), solo lectura.
- **Medida de clases g y tests:** prefijo de `numerico/d1_blanco_paridad_minimo_claude_code.py` (sha256 9faf60e1…), cargado como en el certificado de T1′, con el hash comprobado. No se vuelve a ejecutar el certificado (escribiría el JSON).
- **h = λ·r_z·Ψ**, g(n) = h(N − n), XV como en T1′.

## Cantidades

- **Q1.** Σ_v g_v, T_Ψ = Σ g·λΨ, S_Ψ = Σ g·Ψ y T_1 = Σ g·λ (sin Ψ).
- **Q2.** Tres constantes de masa |Ψ| por unidad de masa prima:
  - M_Ψ = Σ g·|Ψ| [N, modelo];
  - M_LP = máx Σ_v w_v|Ψ(v)| sobre w ≥ 0 con las filas de criba lineal a nivel BV 1/2 en los 134 tests (fila F si hi_k < 1/2, fila f si s_k > 2) [N, coma flotante; cota de criba sin certificar];
  - M_cr = B_Ψ·F(40/9), con B_Ψ = máx |Ψ(v)| en las 1759 clases, en fracciones exactas [T, salvo T-lit de criba].
- **Q3.** L₂(θ), masa relativa (con multiplicidad) de las piezas descartadas cuando B_II solo se tiene en [N^θ, N^{1/2}]:

  L₂(θ) = 2∫_{1−2θ}^{(1−θ)/2} ln(θ/(1−θ−b)) db/(b(1−b)) + 2∫_{(1−θ)/2}^{1/3} ln((1−2b)/b) db/(b(1−b)),  1/3 ≤ θ < 2/5.

  Se calcula con mpmath (30 dígitos) y, por separado, con la integral doble original por punto medio. Deben coincidir a 10⁻⁶.
- **Q4.** θ_max(M, K*) = sup{θ ∈ [1/3, 2/5) : T_Ψ + L₂(θ)·(M − T_Ψ) < K*}, para M ∈ {M_Ψ, M_LP, M_cr} y K* ∈ {0,021153289 (T1′), 0,015318205 (variante mínima)}. Se informa redondeado hacia abajo a 4 decimales.

**Cifra principal:** θ_max(M_cr, 0,021153289), la conservadora. Las otras dos son lecturas [N].

## Predicciones

- **P1.** Σg ∈ [0,99; 1,01]. Se reproducen T_Ψ = −1,366·10⁻³ (|Δ| ≤ 2·10⁻⁶) y S_Ψ = 0,31644 (|Δ| ≤ 2·10⁻⁵).
- **P2.** |T_1| < 10⁻³ y T_Ψ ≠ 0.
- **P3.** M_Ψ ≤ M_LP ≤ M_cr, y M_Ψ ∈ [0,32; 0,8].
- **P4.** L₂(1/3) = 0, L₂ creciente y L₂(0,35) ∈ [0,008; 0,015] (estimación a mano: 0,0113).
- **P5.** θ_max(M_Ψ, T1′) ∈ [0,36; 0,39] y θ_max(M_cr, T1′) ∈ (1/3; 0,37].

## Parte analítica (sin números)

- Término principal de h y corrección de B_II.
- A₀ con Heath-Brown (k = 3) y con Vaughan, por conteo de cajas.
- Variante de Harman: bastaría un ahorro o(1) con coeficientes estructurados.

Se redacta en la nota, con etiquetas.
