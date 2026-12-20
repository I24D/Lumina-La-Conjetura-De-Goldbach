# La paridad cayó en 2026 para primos desplazados con desplazamiento fijo: qué significa para Goldbach (lectura y diagnóstico)

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** [P-rev], lectura de literatura más diagnóstico con etiquetas.
**Encargo:** Dal: «No te rindas usa tu super inteligencia para encontrar una solución».
**Pregunta:** ¿alguien ha demostrado ya el núcleo de paridad del proyecto, la cancelación de λ(N − p) para cada N? Si fuera así, T2 daría Goldbach casi directamente.
**Fuentes:**
- Resúmenes de arXiv verificados por Claude Code: 2610.20242, 2611.28392 y 2612.15815.
- Los cuerpos de 2611.28392 (≈ 90 % del HTML) y 2612.15815 (≈ 28 % literal, el resto resumido) los leyó un subagente web-fetch.
- La bibliografía de ambos no se pudo recuperar. Las citas literales de los cuerpos son [L] por subagente; no las he cotejado línea a línea.
- **Ninguno de los tres artículos está revisado por pares.**

## 1. Qué se ha demostrado [T-lit, preprints]

| Resultado | Enunciado | Alcance |
|---|---|---|
| **Lü–Wang–Wu**, arXiv:2610.20242 (v1 14-10-2026, v2 19-11-2026) | Σ_{p≤x} μ(p+2) = o(π(x)). Además μ(p+2) = ±1 con densidad ½ cada uno entre los p con p+2 libre de cuadrados | Los autores: «caso modelo bien conocido del problema de paridad». **Desplazamiento fijo, signo +** |
| **OpenAI** (citado por Lichtman como [18]) | Chowla binario no logarítmico: Σ_{n≤x} μ(n)μ(n+1) ≪ x/(log x)^c, con c ≈ 10⁻⁵ | Pasa de la versión logarítmica (Pilatte) a la natural. Referencia no recuperada [L-pend] |
| **OpenAI** (citado como [19]) | Ley conjunta de Poisson–Dirichlet para los factores de los predecesores de primos p − 1 (conjetura 5 de Ford–Konyagin–Luca) | Insumo del método del determinante. [L-pend] |
| **Lichtman**, arXiv:2611.28392 (20-11-2026) | Teor. 1.1: Σ μ(n)μ(n+1) ≪_ε x/(log x)^{1−ε}. Teor. 1.2: Σ_{p≤X} μ(p+2) ≪_ε π(X)/(log X)^{1/2−ε} | §1 [L]: vale con λ y con «un desplazamiento fijo arbitrario h ≠ 0». Ningún enunciado uniforme en h |
| **Hughes**, arXiv:2612.15815 (9-12-2026) | Teor. 3: Σ_p (log p) f(p+ν) = Σ_n Λ_w(n) f(n+ν) + O_{η,𝔞,ν}(x L^{−1/2+η}), uniforme en f multiplicativa con \|f\| ≤ 1. Cor. 10: Σ_p λ(p+ν) ≪ π(x) L^{−1/2+η}. **Prop. 4:** para cierta f que depende de x y w, el error es ≫_ν x(log L)/L | Formas con coeficientes **a_i ≥ 1** y ν fijo. Lean con hipótesis de la literatura; los artículos [15] y [25] en que se apoya **no están revisados** |

Notación: L = log x, y Λ_w es el modelo de Cramér cribado hasta w = L^{B₀}.

**Lectura honesta:** es un avance real. La paridad dejó de ser un muro absoluto: para λ y μ en p + h, con h fijo, hay cancelación demostrada con ahorro (log x)^{1/2−ε}.

## 2. Qué pide Goldbach en el proyecto (recordatorio)

- **ESTADO (11)–(12).** En el método por cajas, la caja d = 1, S_N(1) = Σ_{p<N} λ(N−p), pide ahorrar **≈ 64·log N** sobre la cota trivial π(N).
  - Es un obstáculo del método por cajas, no una condición necesaria. El criterio de E.2 es unilateral.
- **H_λ(s)**, con s < s₁ ≈ 0,0017, exige precisión s·(masa) en sumas de λ(N−p) torcidas por pesos de criba de nivel N^θ.
  - Esa masa es del orden de π(N)·V(z) ≍ N/L², o N/L con peso log p.

## 3. Por qué no alcanza: tres distancias

### (a) Signo y desplazamiento [T-lit]

- Todos los resultados son para h fijo y pendiente positiva. Hughes lo exige (a_i ≥ 1) y Lichtman dice «fixed shift».
- Goldbach necesita N − p: el desplazamiento N es comparable a la escala y la pendiente es −1.
- Esto ya constaba para Hughes en ESTADO (12). La Prop. 37.1 del doc 37 explica por qué la sustitución a = −N no sirve: mira p > N.

### (b) Exponente [T-lit + aritmética]

- Mejor ahorro disponible para λ en primos desplazados: (log x)^{1/2−ε}.
- Exigencia de la caja d = 1: ≈ 64·log N.
- En N = 10¹⁰⁰: log N ≈ 230, así que 64·log N ≈ 14 700 frente a (log N)^{1/2} ≈ 15. **Falta un factor ≈ 970**, y crece como 64·(log N)^{1/2}.
- Esto, incluso si el desplazamiento N y la pendiente −1 estuvieran resueltos.

### (c) Muro de escala de los métodos uniformes en f [T-lit, dada la Prop. 4 citada]

- f = λ·1_{(n,P(z))=1} es completamente multiplicativa y cumple |f| ≤ 1.
- Con z = x^α, su masa en primos desplazados con peso log p es ≍ x/(αL).
- El error del Teor. 3, x·L^{−1/2+η}, es mayor que esa masa: **para esa f el Teor. 3 es vacío.**
- Por la Prop. 4, **ninguna cota uniforme en f** puede bajar de x(log L)/L ≫ x/(αL).
- Hughes lo dice así: «el tamaño del término principal en el problema de los primos gemelos con un peso logarítmico».
- **Conclusión [T-lit]:** las sumas torcidas por criba de H_λ(s) quedan **por debajo** del muro de cualquier método uniforme en f, también con desplazamiento fijo.
- Es un obstáculo del método, no una condición necesaria. Un argumento específico para λ no queda excluido.

### (d) El muro de «cada N» [D, diagnóstico; no es teorema]

- **Motor de todo Chowla binario desde 2015** (Tao, Helfgott–Radziwiłł, Pilatte, OpenAI): la dilatación λ(pn)λ(pn+ph) = λ(n)λ(n+h).
  - Lleva (escala x, desplazamiento h) a (px, ph).
  - El promedio logarítmico en x la absorbe.
  - La suma S(x) = Σ_{n≤x} es acumulativa en x, y eso permite pasar de la versión logarítmica a la natural.
- **En Goldbach** la misma identidad da λ(pn)λ(pN−pn) = λ(n)λ(N−n): **lleva el problema en N al problema en pN.**
  - G(N) y G(N+2) no son acumulativas una respecto de otra.
  - Promediar en N da «casi todo N». Es justamente lo que ya se sabe: Prop. Q en ESTADO (11), varianza de Davenport; E(X) ≪ X^{0,345}.
- **Formulación geométrica:** λ⊗λ en ℤ².
  - Chowla de dos puntos vive en las rectas **infinitas** a − b = h.
  - Goldbach-λ vive en los segmentos **finitos** a + b = N, cuya longitud es su propia escala.
  - No queda variable de escala libre que promediar.
- **Alcance del diagnóstico:** explica por qué los métodos conocidos dan desplazamientos fijos o «casi todo N». **No demuestra** que el método del determinante de LWW no pueda ser uniforme.
- **Resultado bajo GRH:** arXiv:2608.23500 (solo leí el resumen) da, bajo GRH, cancelación logarítmica de λ(n)λ(n+h) uniforme en todo h ∈ ℕ.
  - Con la GRH de Alpöge–Claude sería incondicional.
  - Pero es **traslación** con argumentos positivos y pesos 1/n, no la reflexión N − n. Mismo obstáculo que la Prop. 37.1. [L-pend: leer el cuerpo]

## 4. Dónde queda el núcleo y qué es atacable [P]

**El núcleo reformulado:**
- **Hardy–Littlewood–Chowla en reflexión, puntual en N, torcido por criba a la escala de los casi-primos.**
- En 2026 cayó la versión de traslación fija sin torsión de criba.
- Quedan tres capas: (a) reflexión, (c) escala y (d) puntualidad en N. La capa (b), el exponente, va incluida en la (c).

**Preguntas concretas, ordenadas de más a menos barata:**

1. **Q1, mapa de uso del desplazamiento en LWW.** Leer 2610.20242 §§4.2–4.7, la construcción del determinante, y localizar cada aparición de h.
   - En Lichtman ya hay dos, ambas locales:
     - Prop. 5.5 usa N ≡ 1 (mód qr), con «si r | h y d | qh+1 entonces (d, qr) = 1», y está escrita para el desplazamiento 1;
     - Lema 4.1 usa la densidad g(p) = 2/p de n(n+1).
   - **Pre-registro H_unif:** toda aparición de h en LWW es (i) un factor local ∏_{p|h} o (ii) una congruencia n ≡ −h (mód d) con d ≤ x^θ. Ambas son uniformes en |h| ≤ x vía BV.
   - Si H_unif es cierta, una versión uniforme para traslación es plausible [H]. Si falla, el lugar exacto del fallo es el dato.
   - La reflexión seguiría pendiente por (d).
2. **Q2, ley PD de OpenAI para N − p, uniforme en N.** Plausible [H]: la distribución de los factores grandes es información de tipo I, y BV es uniforme en el residuo a = N.
3. **Q3, exponente específico de λ mayor que ½ en primos.** Hughes trata «el límite del exponente» en sus observaciones finales, que no se leyeron [L-pend].

**Aviso:** aunque Q1–Q3 salieran bien, quedan (c) y (d). Ningún resultado de 2026 cruza la escala de los primos gemelos ni la puntualidad en N.

## 5. Veredicto

- **[P-rev]** Los avances de 2026 (LWW, OpenAI, Lichtman, Hughes) rompen la paridad para desplazamiento fijo con ahorro de una potencia del logaritmo.
- **No** dan el insumo H_λ(s) de T2. Las razones son cuatro:
  - (a) reflexión y desplazamiento N;
  - (b) exponente ½ frente a ≈ 64·log N;
  - (c) el muro x(log L)/L de cualquier método uniforme en f, por debajo del cual quedan las sumas torcidas por criba;
  - (d) el diagnóstico de la dilatación N → pN.
- El núcleo de paridad de Goldbach **sigue abierto**, pero ahora con fronteras medidas y tres preguntas atacables (Q1–Q3).
- **No se demuestra Goldbach.** Esto no es una «ruptura de paridad» del proyecto: es lectura de resultados ajenos.
