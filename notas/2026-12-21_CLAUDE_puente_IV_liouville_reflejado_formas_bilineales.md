# Puente IV — Liouville reflejado contra formas bilineales: dónde está la paridad de T1′, dos puertas cerradas y evidencia a la escala de la paridad

Claude Code (Opus 5.5), 2026-12-21. Proyecto Goldbach — LUMINA.

**Encargo de Dal:** «concentra tus esfuerzos… crea una idea si es posible para romper la paridad… ataca donde tienes que atacar».

**Etiquetas:** [T] probado aquí · [T-lit] literatura · [P] propuesta con argumento · [L] lema estándar · [L-pend] lema por comprobar · [H] hipótesis · [N] numérico · [D] diagnóstico.

**No se demuestra Goldbach.** Esta nota identifica el dato exacto que falta, cierra dos rutas con prueba y aporta evidencia numérica pre-registrada.

## Resumen

1. La paridad de T1′ vive entera en sumas de **tipo II** de g(n) = λ(N − n)·r_z(N − n)·Ψ(N − n). El tipo I lo da Bombieri–Vinogradov para λ·r_z [L].
2. Por Cauchy–Schwarz, el tipo II se reduce a la «Chowla de pares de pendientes» Σ_{m,m′}|Σ_n λ(N − mn)λ(N − m′n)|. Es **el mismo objeto que Q2′** (ESTADO 32), al que llegó la vía LWW por reflexión. Las dos rutas se encuentran en un solo dato.
3. En lenguaje matricial, el dato es que A_N[u, v] = λ(N − uv) no tenga valor singular grande (CNR_N). El universo falso de reflexión λ̃(k) = λ(N − k) tiene los mismos datos de tipo I que λ, pero da una A_N de **rango uno**. CNR_N pasa el filtro de los dos universos.
4. **Dos puertas cerradas, con prueba:**
   - la cota por símbolo de Helson nunca baja de la trivial más que en una potencia fija pequeña de log (Prop. IV.2);
   - la ruta «norma de caja grande ⇒ correlación con un carácter multiplicativo» no alcanza la precisión necesaria, porque existe un χ completamente multiplicativo con |Σ_y λ(N − y)χ(y)| ≥ N/(3 log N) (Prop. IV.3).
5. **CNR_N implica una Corrádi–Kátai ponderada** (Prop. IV.4), que sigue abierta. Puente IV no es más fácil que eso; es su forma exacta.
6. **Experimento pre-registrado** (22 corridas, N hasta 10⁸): pasan Q1–Q5. A_N es indistinguible del azar en σ₁, caja, pares de pendientes y cuatro familias bilineales. En N = 10⁸ (variante pura) el experimento detecta una componente de rango uno de tamaño 1/log N, la escala de la paridad, y la verdadera no la tiene.

## 1. Dónde está la paridad de T1′

T1′ (certificado, ESTADO 46–48): G(N) ≥ (C − y_par·K − o(1))·XV si

  S := Σ_{p<N} r_z(N − p)·λ(N − p)·Ψ(N − p) ≤ K·XV, con K < K* (K* ≥ 0,021153289) y z = N^{9/80}.

Sea g(n) = λ(N − n)·r_z(N − n)·Ψ(N − n). Entonces S·log N ≈ Σ_n Λ(n)·g(n), salvo potencias de primos y el peso log.

**(1.1) Identidad de Heath-Brown (k = 3) [T-lit].** Σ_n Λ(n)g(n) se escribe como (log N)^{O(1)} sumas de dos clases, con coeficientes acotados por τ₆:
- **tipo I:** Σ_{d≤D} a_d Σ_m g(dm)·(peso liso en m), con D ≤ N^{1/2};
- **tipo II:** Σ_{m∼M} Σ_n α_m β_n g(mn), con M ∈ [N^{1/3}, N^{1/2}].

Es la combinatoria estándar: si ningún factor liso pasa de N^{1/2}, algún subproducto cae en [N^{1/3}, N^{2/3}].

**(1.2) Tipo I [L].**
- Σ_{m ≡ 0 (d)} g(m) es la suma de λ·r_z·Ψ sobre k ≡ N (mod d).
- λ·r_z = Σ_{j≤8} (−1)^j·1_{P_j}, donde P_j son los productos de j primos ≥ z. Cada uno es una convolución que cumple Siegel–Walfisz, así que el teorema general de Bombieri–Vinogradov (Motohashi; Bombieri, *Le grand crible*) da el nivel N^{1/2}/L^B con ahorro L^{−A} arbitrario.
- **No hay término principal:** λ no tiene «arcos mayores».
- Clases con mcd(d, N) > 1 y peso Ψ: [L-pend]. Si Ψ contiene pesos de criba de nivel D′, el presupuesto pasa a ser d·D′ ≤ N^{1/2}.

**(1.3) Hipótesis B_II(A) [H].** Para M ∈ [N^{1/3}, N^{1/2}] y |α_m|, |β_n| ≤ τ₆:

  |Σ_{m∼M} Σ_n α_m β_n g(mn)| ≤ N·(log N)^{−A}.

**(1.4) Proposición IV.1 [P].** Existe A₀ absoluto con BV(λ·r_z) + B_II(A₀) ⇒ S = o(XV).
- Por tanto se cumple T1′ con cualquier K > 0, y G(N) > 0 para N ≥ N₀.
- A₀ sale de contar las piezas de (1.1) y los momentos de τ₆ [L-pend].
- *Variante Harman [P]:* con coeficientes ásperos acotados, en algunos rangos bastaría un ahorro o(1) relativo a la masa de los coeficientes, en vez de L^{−A}. Los rangos sin información se descartan, con un coste ≤ (fracción descartada)·XV, que debe caber en K.

**(1.5) Cauchy–Schwarz [T].** B_II(A) se sigue de

  **C_avg:** Σ_{m,m′∼M} |Σ_{n∼N/M} g(mn)·g(m′n)| ≪ N·M·(log N)^{−2A−c},

con la suma interior en la variable larga. La diagonal m = m′ aporta N, que es despreciable. Por eso basta la versión promediada sobre pares de pendientes.

**(1.6) Es Q2′.** Con a = N − mn y b = N − m′n se tiene m′·a − m·b = N·(m′ − m).
- Es exactamente la recta b·u − a·v = N(b − a) de ESTADO (32), donde terminó el análisis de la vía LWW por reflexión.
- **Las dos rutas, el amplificador de LWW y la forma bilineal, piden el mismo dato:** la correlación de dos puntos a lo largo de rectas por (N, N), con desplazamiento ≍ N.
- Los resultados de desplazamiento fijo no lo cubren: la Chowla binaria atribuida a OpenAI, y Lichtman 2611.28392, que la mejora a X/(log X)^{1−ε} y da Σ_p μ(p + 2) ≪ π(X)/(log X)^{1/2−ε}.

**(1.7) Lenguaje de normas [T].**
- |αᵀAβ| ≤ ‖α‖·‖β‖·σ₁(A), y σ₁⁴ ≤ □(A) = ‖AAᵀ‖_F² = Σσ⁴ ≤ σ₁²·‖A‖_F².
- **CNR_N(A) — Chowla de reflexión en norma de operador:** σ₁(A_N) ≤ (log N)^{−A}·‖A_N‖_F en las formas de tipo II, con máscara r_z.
- CNR_N(A) ⇒ B_II(A − c). La norma de caja pequeña es equivalente, salvo potencias.

## 2. Filtro de los dos universos

- **Universo falso de reflexión [T].**
  - λ̃(k) := λ(N − k) se distribuye en progresiones como λ: la reflexión k ↦ N − k lleva progresiones a progresiones. Tiene, por tanto, todos sus datos de tipo I.
  - Pero λ̃(N − uv) = λ(uv) = λ(u)λ(v), así que **A_N es de rango uno**, con s1 = σ₁/‖A‖_F = 1.
  - CNR_N, C_avg y B_II **no se siguen de datos de tipo I**. Son datos de paridad genuinos, como debe ser.
- **Universo de Selberg desplazado [T, por lógica].** Un λ falso con λ(N − p) = −1 en los primos y compensado para cumplir BV viola T1′. Por la Prop. IV.1 tiene que violar B_II, a la escala 1/log N. Esa es la escala que el experimento debe resolver (§5).

## 3. Dos puertas cerradas

**Proposición IV.2 (la cota por símbolo de Helson es casi trivial) [T, con Ford T-lit].**
- *Cota.* Si φ en T^∞ tiene coeficientes de Fourier φ̂(y) = h(y) en el conjunto 𝒟 de productos de la caja, entonces |Σ α_u β_v h(uv)| = |∫ φ·A·B| ≤ ‖φ‖_∞·‖α‖·‖β‖.
- *Límite inferior.* ‖φ‖_∞ ≥ ‖φ‖₂ ≥ |𝒟|^{1/2} cuando |h| = 1, así que la cota nunca baja de (|𝒟|·UV)^{1/2}.
- *Comparación.* Frente a la trivial UV, el ahorro es como mucho (|𝒟|/UV)^{1/2}.
  - Por Ford (tabla de multiplicar; Koukoulopoulos para cajas desiguales), |𝒟| ≍ UV/((log)^δ(log log)^{3/2}) con δ ≈ 0,086.
  - El ahorro máximo es ≈ (log N)^{−0,043}: nunca L^{−A}.
- *Diagnóstico.* Es la misma trampa L²–L^∞ que el método del círculo binario. A diferencia de Hankel (u + v), en uv casi no hay repetición.

**Proposición IV.3 (Elliott binaria global, uniforme en χ, es falsa a la escala de la paridad) [T].**

*Enunciado.* Para N grande existe χ: ℕ → S¹ completamente multiplicativo con |Σ_{y<N} λ(N − y)·χ(y)| ≥ (π(N) − π(N/2)) − √N ≥ N/(3 log N).

*Prueba.*
1. Pon χ(p) := λ(N − p) para los primos p ∈ (N/2, N).
2. Toma χ(q) uniformes e independientes en S¹ para q ≤ N/2 (Steinhaus).
3. Si y < N no es primo de (N/2, N), no tiene factores primos > N/2 (si p > N/2 divide a y < N, entonces y = p). Así χ(y) es un monomio en los χ(q) con q ≤ N/2, y monomios distintos son ortogonales.
4. Por tanto E|Σ_{y∉(N/2,N)∩ℙ} λ(N − y)χ(y)|² ≤ N, y alguna realización tiene ese resto ≤ √N.
5. Los primos aportan Σ_p λ(N − p)² = π(N) − π(N/2). ∎

*Consecuencia.* La ruta «caja grande ⇒ (teorema inverso) correlación con un carácter ⇒ contradicción con Elliott» exige Elliott uniforme en χ con ahorro L^{−A}, y eso es **falso**: un carácter puede copiar λ(N − p) en los primos grandes, es decir, el problema mismo.
- Solo sobrevive una Elliott **localizada en la caja**: Σ_{m∼M, n∼N′} λ(N − mn)·χ(m)χ(n). Ahí todos los y = mn son compuestos y el truco no se aplica. Pero esa versión es un caso particular de B_II (α = β = χ), no una reducción.
- **No repetir la ruta global.**

## 4. Qué tan fuerte es el dato

**Proposición IV.4 (CNR_N ⇒ Corrádi–Kátai ponderada) [T].**
- Con r(y) = #{(u, v) en la caja: uv = y} se tiene Σ_y r(y)·λ(y)·λ(N − y) = λ_Uᵀ·A_N·λ_V.
- Por tanto su valor absoluto es ≤ s1(A_N)·UV.
- La conjetura de Corrádi–Kátai (Σ_{a<N} λ(a)λ(N − a) = o(N) para cada N) sigue **abierta**. Así lo dicen Caolin–Yang, arXiv:2611.10499, que añaden que la forma (a, N − a) no se deduce de Chowla de desplazamiento fijo por cambio de variables. Esto lo leí vía resumen de su §4; no está verificado de primera mano.
- **Puente IV pide al menos una versión ponderada de un problema abierto.** No es un atajo. Es la forma exacta del dato que falta, y el experimento la mide: la familia (λ, λ).

**Ventaja estructural, y su precio [D].**
- Los amplificadores con primos pequeños (LWW, Tao, MRT) no ven los N^{9/80}-ásperos: es el muro de Hughes, 2612.15815, Prop. 4 [T-lit], ESTADO 43.
- B_II no usa amplificador ni primos pequeños: mira N − mn con m, n en rangos de tipo II.
- La máscara r_z se puede tratar con pesos de criba de nivel D, como torsiones de tipo I de A_N (subretículos mn ≡ N mod d) [P]. El error del lema fundamental es ≈ e^{−s}, con s = log D/log z; con D = N^{1/2}, s ≈ 4,4 y e^{−s} ≈ 0,012. Debe caber en K* ≈ 0,021 [P, ajustado].
- El precio: no se conoce ninguna técnica para B_II con desplazamiento ≍ N.

## 5. Experimento pre-registrado

- Pre-registro: notas/PREREG_20261221_puente_IV_caja_bilineal_claude_code.md (sha256 afa7c766…, sellado a las 05:09, antes del script).
- Script: numerico/puente_IV_caja_bilineal_claude_code.py (sha256 126dde19…).
- Resultados: numerico/resultados/20261221_puente_IV_caja_bilineal_claude_code.txt (sha256 2e017332…).
- 22 corridas, hechas entre las 05:11:19 y las 05:11:58; la más larga, 29 s.
- Antes hubo una prueba de humo en N = 10⁵, fuera del registro y solo para depurar.

**Resultado: Q1, Q2, Q3, Q4 y Q5 PASAN en las 22 corridas.**

| Predicción | Resultado |
|---|---|
| Q1: s1(ver)/s1(azar) ∈ [0,92; 1,08] | 0,957–1,028; en N = 10⁸, 0,996–1,003 |
| Q2: falso/azar ≥ 2,5 | 3,08–29,67 |
| Q3 (N = 10⁸, puro): falso_ε/azar ≥ 1,05 y ver < falso_ε | cuadrada 1,763, tercio 1,374, cuarto 1,104 |
| Q4: E_off, c_avg y c_max dentro de tolerancia | en N = 10⁸, cuadrada pura, E_off 0,9999 y c_avg 0,9998 |
| Q5: \|z\| ≤ 4 en las 88 familias | máx \|z\| = 3,41 |

Notas sobre la tabla:
- **Q3.** BBP predecía 1,77, 1,37 y 1,106 (cuadrada, tercio, cuarto); la teoría de matrices aleatorias acierta al tercer decimal. El experimento **ve** una componente de rango uno de tamaño 1/log N = 0,054, y la λ verdadera no la tiene.
- **Q5.** El máximo, |z| = 3,41, es la familia (λ, λ) en N = 10⁷ + 2, cuadrada pura. Con 88 valores, que alguno pase de 3 tiene probabilidad ≈ 0,2 bajo la nula.
- La familia (λ, λ) es la Corrádi–Kátai ponderada de la Prop. IV.4. En el modelo falso da z = +82 a +2366, frente a |z| ≤ 3,41 en el verdadero.

**Límite honesto: la variante rugosa, que es la que pide T1′.**
- La máscara (densidad d ≈ 0,09–0,20) reduce la sensibilidad. El umbral BBP pasa a (UV)^{−1/4}/√d:
  - en N = 10⁶ y 10⁷, ε* = 0,083–0,16, por encima de 1/log N, que es 0,062–0,072;
  - en N = 10⁸, ε* ≈ 0,051, apenas por debajo de 1/log N = 0,054.
- Medido en N = 10⁸, variante rugosa: falso_ε/azar = 1,124 (cuadrada), 1,024 (tercio), 1,003 (cuarto).
- **En la variante rugosa, la escala de la paridad solo se resuelve en N = 10⁸, en la forma cuadrada, y por poco.**

**Lectura [N].**
- En todo lo medible, A_N[u, v] = λ(N − uv) se comporta como una función aleatoria de N − uv.
- En N = 10⁸, en la variante pura, no esconde ninguna componente de rango uno del tamaño de la paridad. Es la condición que CNR_N exige.
- Es evidencia, no prueba: N fijo, una semilla, escala finita. No dice nada sobre ahorros L^{−A} asintóticos.

## 6. Qué cambia y qué sigue

**Cadena actual.** Goldbach (N ≥ N₀) ⇐ T1′ [T certificado, con sus insumos] ⇐ BV(λ·r_z) [L] + B_II [H] ⇐ C_avg = Q2′ ⟺ CNR_N salvo potencias [H] ⇒ Corrádi–Kátai ponderada (abierta).

**Aportaciones de hoy:**
- las dos vías vivas (LWW por reflexión y la bilineal) se encuentran en un solo dato;
- dos rutas cerradas con prueba (IV.2 y IV.3), que no hay que repetir;
- evidencia pre-registrada, con sensibilidad demostrada a la escala de la paridad, de que ese dato es verdadero numéricamente.

**Siguientes pasos concretos:**
1. A₀ explícito en la Prop. IV.1, y la variante de Harman: ¿en qué rangos basta un ahorro o(1)? [L-pend]
2. C_avg con las torsiones de criba (subretículos mn ≡ N mod d) en N = 10⁸–10⁹, para cubrir la variante rugosa con sensibilidad suficiente.
3. Para el expediente del experto, una pregunta concreta: ¿hay alguna técnica (dispersión, espectral, entropía) que dé C_avg con desplazamiento ≍ N, aunque sea con ahorro o(1) y solo en la forma cuadrada?

**No se demuestra Goldbach.**
