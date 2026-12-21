# Cuatro tareas: Teorema T1′ certificado, uniformidad de Lichtman, cola de Codex rigurosa y prueba de Gross–Zagier

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-20. **Encargo:** Dal: «desarrolla 1, 2, 3 y 4».
**Estado:** etiquetas en cada punto. **No se rompe la paridad. No se demuestra Goldbach.**

**Archivos** (sha256 en ESTADO 47):
- `numerico/certificado_T1prima_claude_code.py` → `resultados/20261220_certificado_T1prima_claude_code.txt` y `resultados/20261220_certificado_T1prima_multiplicadores.json` (≈ 11 s)
- `numerico/cola_codex_rigurosa_claude_code.py` → `resultados/20261220_cola_codex_rigurosa_claude_code.txt` (≈ 10 s)
- `numerico/gross_zagier_paridad_claude_code.py` → `resultados/20261220_gross_zagier_paridad_claude_code.txt` (≈ 7 s)
- pre-registro de la tarea 4: `notas/PREREG_20261220_gross_zagier_paridad_claude_code.md` (75640e7e…)

---

## 1. Teorema T1′, certificado en aritmética exacta

**Enunciado [T dadas las entradas (i)–(iii); (iv) es la hipótesis].** Sean N par grande, α = 9/80, z = N^α, X = π(N) y V = Π_{q<z, q∤N}(1 − 1/(q−1)). Sea Ψ(n) = Σ_k c_k m_k(n), con los 125 coeficientes racionales c_k del JSON:
- c₁ = 1;
- c = −4231/5000 en los tests de un primo A0–A5;
- c = −1827/2500 en A6;
- más términos menores.

Aquí m_k(n) cuenta los subconjuntos de factores primos de n con los tipos del test k. Supóngase:
- **(i) [T-lit]** BV con residuo N y la criba lineal: f a nivel 1/2, y F a nivel 1/2 salvo en (ii).
- **(ii) [L, Lichtman 2309.08522]** Las cotas superiores F de las fibras de un primo de tipo A0–A5, a los niveles exactos 0,556249 / 0,564999 / 0,574999 / 0,584999 / 0,575624 / 0,538124. Son ϑ(t) − 10⁻⁶, con θ = 7/32 y la barrera 2·hi < ϑ (§2).
- **(iii) [T del proyecto, 0fe600d / d0c6d8a]** Chen: Σ_p r_z(N−p)(W₀ − P_c)(N−p) ≥ (m₀ − o(1))·XV, con m₀ = 26817/10⁷.
- **(iv) [H]** Σ_p r_z(N−p)·λ(N−p)·Ψ(N−p) ≤ K·XV, con **K < K***, K* ≥ 0,021153289 (corregido el 21-12; antes 0,02115329, redondeado hacia arriba).

Entonces **G(N) ≥ (0,0137492941 − 0,649984·K − o(1))·XV > 0**. Las constantes van con redondeo dirigido.

**Prueba (certificado):**
- Multiplicadores racionales y ≥ 0 en 16 filas: la constante (F y f), F en A0…A9, f en A0·A0, F en A1³, Chen y la fila (iv).
- La desigualdad puntual 1_primo(v) + Σ_r y_r a_r(v) ≥ 0 se cumple en las **1759 clases**, con fracciones exactas (mínimo 0, una igualdad).
- Fuera de las clases (Σhi < 1 o v = 0) hay 79 vectores con déficit ≤ 1,3117. Esos n son < N^{599/600}, así que su coste es o(XV).
- Las constantes son rigurosas con mpmath.iv: F(s) y f(s) en forma cerrada, y Λ_k = Π_t log(hi_t/lo_t)^{a_t}/a_t!.
- Las filas de criba van en su forma rigurosa F(s_k)·Λ_k·XV, sin la holgura 10⁻³ del LP de T2. ∎

**Lectura en el modelo [N]:** T_Ψ ≈ −0,00137, margen K* − T_Ψ ≈ 0,0225·XV, y la familia ν_c tolera **c ≤ 0,0712**.

| hipótesis | c tolerado |
|---|---|
| T1, solo con BV (ESTADO 18) | 0,0066 |
| **T1′, este teorema** | **0,0712**, unas 11 veces más débil |

**Avisos:**
- La entrada (iii), m₀ = 0,0026817, viene de la cadena de Chen del proyecto. Hay que confirmar con LUMINA que su normalización es XV y no S₁^g(1 + 10⁻³). Si fuera la segunda, el cambio sería del orden de 10⁻³ en m₀.
- N₀ es inefectivo (Siegel).

## 2. Lema E.4(i): uniformidad de Lichtman en el residuo a = N

**Lectura literal (HTML v1).** La §7 no se pudo leer entera: la página se corta al empezar 7.1.
- La ec. (6.12) lleva «≪_{a,A,ε}», es decir a fijo en la notación.
- **Pero** en §2 el autor escribe que «with some additional technicalities, one may similarly handle uniformity in the residue |a| < x^α for the range α ≤ 1 + ε». Eso modifica el sistema (2.1) con un factor x^{αθ} (Lema 5.1) y da el nivel ϑ = min((5−4θ)/(8−6θ), (5−αθ)/8).
- La función de nivel de §7.1, ec. (7.2), es ϑ_α(t) con α, y con α = 1 coincide con la que uso.
- **El Teorema 1.2** (G(a) ≲ 3,3907·Π_a(a) para **todo** par a grande) necesita esa uniformidad en a = N.

**Estado:** el Lema E.4(i) pasa de [L-pend] a **[L, afirmado por el autor y necesario para su Teorema 1.2]**. Falta una comprobación línea a línea, que no he hecho.

**Corrección de ESTADO 43:** la mejor constante superior de Goldbach es **3,39** (Lichtman, Teorema 1.2), no la 3,91 de Wu que cité.

## 3. La cola de capas altas de Codex, rigurosa y afinada

| magnitud | Codex | ahora |
|---|---|---|
| A = Σ_{k≥7} A_k | < 0,24344364 | **≤ 0,24011190**, por celdas, con F decreciente y colas cerradas |
| S* = Σ_{k≥7} ∫H_f dμ_k | < 0,02174177 (primer término) | **∈ [0,015129; 0,015187]** (S_k exacto por capa, con intervalos) |
| D | > 0,05133682 | **≥ 0,05144177** (fórmula de Codex con C ∈ [1,490545; 1,491037] riguroso) |
| 4Σ∫(H_f)₊ ≤ 2(A + S* − D) | < 0,42769714 | **≤ 0,40771437** |
| **(1): liminf (G + C₂ + C₃)/M ≥** | 3,572302 | **3,592286** |
| tolerancia de (2) en ν_θ | c ≤ 0,507 | **c ≤ 0,533** |

- La fórmula de D es la de Codex. La evalué de forma rigurosa, pero **no** rehíce su derivación: queda en [L-Codex].
- **[N]** El valor real de la cola (Monte Carlo para k = 7 y 9, más 2(A_k + S_k) rigurosos para k ≥ 11) es ≈ 0,204. Certificarlo llevaría (1) a ≈ 3,80, y para eso hace falta integrar (H_f)₊ en el símplex de dimensión 6 con cotas.

## 4. Prueba decisiva de Gross–Zagier: **ciega** (pista cerrada)

- **Diseño:** pre-registrado (75640e7e…). Se usaron N ∈ {4002, …, 8002}, p ≡ 3 (mód 4) y n = N − p libre de cuadrados, con d₁ = −p y d₂ = −n.
- **Cálculo de J:** la factorización completa de |J(d₁, d₂)| sale de la fórmula de Gross–Zagier (Thm 1.3).
- **G0, implementación:** |J(−7,−8)| = 11375 y |J(−7,−11)| = 29393 **[pasan]**.
- **Resultados** (1601 pares):

  | magnitud | r | z |
  |---|---|---|
  | (−1)^{Ω(J)} | +0,012 | **+0,48** |
  | log\|J\| residualizado (R² = 0,80) | +0,028 | **+1,11** |
  | (−1)^{ω(J)} | +0,003 | **+0,13** |
  | control de géneros (−1)^{v₂(h(−n))} | −0,56 | **−22,5** |
  | λ permutada | — | −1,02 |

- **Conclusión [E, pre-registrada]:** Gross–Zagier **no ve** la paridad de N − p más allá de lo que ya da la teoría de géneros (el 2-rango, que es el propio recuento ω(n) − 1).
  - Concuerda con ESTADO 46 §2(d): sus ingredientes son caracteres de género.
  - **La pista queda cerrada.** Se cumplen G0, G1 (|z| < 3 en las tres magnitudes) y G2 (|z| = 22,5 > 5).

## 5. Qué queda

- **Teorema T1′:** Goldbach para N grande ⇐ (i) + (ii) + (iii) + **una** desigualdad de Liouville con sesgo c ≤ 0,071. Es el blanco de paridad más pequeño del proyecto en el canal de tipo I, ya certificado.
- **Pendiente para que (ii) sea [T]:** la comprobación línea a línea de la uniformidad en Lichtman, y la normalización de m₀.
- **La paridad sigue abierta** (ESTADO 46). Gross–Zagier queda descartado.
