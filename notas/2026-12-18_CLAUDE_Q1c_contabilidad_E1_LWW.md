# Q1c: E₁ (arcos mayores de LWW con |h| ≍ x) se cierra bajo cuasi-RH; mi objeción [D] de ESTADO (33) era un error de contabilidad

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** [P-rev], lectura del texto primario más reconstrucción propia con etiquetas.
**Encargo:** Dal: «sigue con Q1c».
**Pre-registro:** `notas/PREREG_20261218_Q1c_contabilidad_E1_LWW_claude_code.md` (sha256 f82817fd…), sellado antes de releer §2.3, §4.1 y §5.
**Fuente:** Lü–Wang–Wu, arXiv:2610.20242v2, §2.3 (pesos 𝒲), §4.1 ((4.1)–(4.14)) y §5 ((5.1)–(5.17), Lemas 5.1–5.2, Prop. 5.3). Texto completo extraído al scratchpad de la sesión.
**No se demuestra Goldbach. No es ruptura de paridad.**

---

## 1. Lo que dice el texto [T-lit]

- **(4.6)–(4.7):** |T_Y|² ≪ (X/Y)·Q_Y. Hace falta Q_Y ≪ XY·L^{−A}; la escala trivial de Q_Y es XY.
- **(4.13):** 𝔐₁ = ⋃_{k ≤ L^{A₀}} {‖φ − j/k‖ ≤ 2L^{A₀}/Y} y 𝔐₋₂ = {θ : −2θ ∈ 𝔐₁}.
  - El método del círculo actúa sobre la **variable pequeña t = bmn − ars**, con |t| ≤ 8Y por ψ₋₂(t/Y), no sobre bmn ~ XY.
  - La anchura de los arcos va con la escala de t.
- **(5.7):** con θ = h′/k + λ/Y queda **dθ = dλ/Y**, de donde Q_Y^maj = (1/Y)·Σ_{q,j}Σ_𝛘 c_𝛘 ∫S_𝛘(λ)dλ. La medida de los arcos aporta el factor 1/Y.
- **(5.8):** e(h′(bmn − ars + 2b − 2a)/k) se desarrolla en seis caracteres módulo k: χ₃(a)χ₄(b)χ₁(m)χ₂(n)χ₅(r)χ₆(s).
  - Se usa (abmnrs, k) = 1, que vale porque k < exp(L^{1/10}) < Z.
  - **(5.8′):** cota tosca Σ_𝛘|c_𝛘| ≤ k⁶ ≪ L^{6A₀}. Objetivo (5.9): |S_𝛘(λ)| ≪ XY²L^{−A}.
- **(5.10)–(5.16):** la ventana ψ₋₂(X(w − w′))·e(λX(w − w′)), con w = bmn/(YX), se separa por Fourier en exponentes w^{it}(w′)^{i(u−t)} con |t| hasta ≈ XL^{B₁}.
  - Es una **condición arquimediana fina**, de precisión 1/X en el cociente bmn/ars.
  - La suma del amplificador B_λ(t) = (1/Y)∏V_i^{−1}Σ_{b∈𝒜}η(b/Y)e(2λb/Y)χ₄(b)b^{it} queda como **factor separado**, con |B_λ| ≪ 1 por (5.1).
- **Lema 5.2:** el amplificador solo es grande (|𝒫(t)| > L^{−A₁}) en |ℐ| ≤ exp(O(L^{0,91})) intervalos unidad de t. En ese conjunto escaso, Σ_{I∈ℐ}sup|N_β|² ≪ L^{2C+1}. Es uniforme en χ.
  - Así trata LWW **el aspecto t**: donde el amplificador es grande, usa la cancelación de M_α (Prop. 2.2, uniforme en |t| ≤ x^C para módulo pequeño) más la media escasa de N_β.

## 2. Qué cambia con |h| ≍ x [P, reconstrucción mía]

La ecuación es b·mn − a·rs = h(a − b). Para Goldbach es h = −N, por H_refl.

1. **Arcos:** 𝔐_h = {θ : hθ ∈ 𝔐₁} son |h| trasladados de anchura ∝ 1/(|h|Y). Su medida total no depende de h.
   - Al sumar sobre los trasladados, Σ_{l mod h} e(lT/h) = h·1_{h|T}, que se reduce a **1_{h | bmn − ars}**.
   - El resto tiene exactamente la forma de (5.7) con t′ = (bmn − ars)/h en lugar de t, y arcos módulo q ≤ L^{A₀}.
   - **El factor 1/Y de la medida sigue ahí.**
2. **La condición arquimediana pasa a ser gruesa:**
   - |bmn − ars| ≤ 8|h|Y, frente a bmn ~ XY con X ≍ |h|; en Goldbach, en la banda X ≍ N.
   - La ventana tiene anchura O(1) en w − w′, así que bastan torsiones de Mellin con **|t| ≤ L^{O(A₀)}**.
   - **El aspecto t (Lema 5.2) desaparece** y lo sustituye el **aspecto carácter módulo h**.
3. **Ortogonalidad módulo h sin pérdida diagonal:** 1_{h|bmn−ars} = φ(h)^{−1}Σ_ψ ψ(bmn)ψ̄(ars).
   - Con u = mn ~ X ≍ |h|: φ(h)^{−1}Σ_ψ|Σ_u γ_uψ(u)u^{it}|² ≤ (1 + 4X/|h|)‖γ‖² [T]. Esa media queda a un factor O(L^C) de la contribución principal.
4. **Caracteres de conductor ≤ (log x)^B**, incluidos el principal y los inducidos desde divisores pequeños de N: van por la Prop. 2.2 (μR_Z), como en el artículo.
   - Coprimalidad (punto de LUMINA): los términos con (bmnars, N) > 1 tienen masa ≪ L^{0,76}/Z + L·e^{−L^{1/10}}, despreciable.
5. **Caracteres de conductor mayor:**
   - Por Cauchy–Schwarz en ψ y el punto 3, su contribución total es ≪ XY·L^{O(A₀)+C}·sup_{ψ≠ψ₀}|B_ψ(t)·B̃_ψ̄(u − t)|.
   - **Basta un ahorro L^{−A′} en las sumas del amplificador**, uniforme en ψ de conductor ≤ xL^{A₀} y |t| ≤ L^{O(A₀)}.
6. **Ese ahorro lo da la cuasi-RH:**
   - Con L(s,ψ) sin ceros en σ > 1 − η₀, Σ_{p∈𝒫_i}ψ(p)p^{it}/p ≪ exp(−η₀L^{a_i})·L^{O(1)}, y en el producto sobre i el ahorro es ≈ Y^{−η₀}. Sobra.
   - **Sin condiciones no alcanza:** la región clásica para conductor ≍ x tiene anchura c/L, y el ahorro exp(−cL^{a_i−1}) es ≈ 1.
   - **Esto explica la Obs. 3 de LWW** («under the Quasi-RH»): es la hipótesis justa para el amplificador con conductores ≍ x.
7. **La vía μ sola no basta [P]:** si la cancelación sale de M_α(ψ) (μR_Z) y la media en ψ se hace sobre (b, n), la gran criba módulo h pierde |h|/(YN) ≈ M/Y, una potencia de x. **El amplificador es esencial en E₁ para h grande.**
8. **Hipótesis más débil, solo en parte del rango [H]:**
   - Sea ℰ el conjunto de caracteres con amplificador grande. Por estimaciones de valores grandes (análogo en caracteres de [11, Lema 8]), |ℰ| ≤ exp(O(L^{0,9}log L)).
   - En ℰ basta la cancelación de μR_Z, que pide solo una región libre de ceros de anchura C·log L/L, más una gran criba escasa en n. Esto funciona si N ≥ X^{1/2+ε}.
   - Para N < X^{1/2} hace falta la cuasi-RH, u otra descomposición combinatoria.

## 3. Autocorrección

- **Mi objeción [D] de ESTADO (33), «Y^{−2η₀} frente a Y^{−1}», es [FALSO].**
  - La densidad 1/Y de la ecuación exacta la aporta la medida de los arcos ((5.7): dθ = dλ/Y), y esa medida multiplica igual al término principal y al error.
  - El ahorro necesario es **polilogarítmico**, no Y^{−1}.
  - Es la segunda autocorrección del día sobre E₁. La primera fue el diagnóstico «equilibrado / desequilibrado».
- **La pérdida |h|⁷ de Q1b §2** viene de aplicar la cota tosca (5.8′) con k ~ |h|q y |h| arcos. La ortogonalidad normalizada del punto 3 la elimina.
- **El techo «exp(cL^{0,76})» de Q1b §2** valía para esa contabilidad tosca, no para el método.

## 4. Resultado del pre-registro

| Hipótesis | Predicción | Resultado |
|---|---|---|
| H_c1 (la medida de los arcos aporta 1/Y; basta la cuasi-RH en el amplificador) | VERDADERA (≈ 60 %) | **Confirmada, y más fuerte de lo predicho:** solo hace falta un ahorro L^{−A′}, no Y^{−η₀}. Con |h| ≍ x además desaparece el aspecto t |
| H_c2 (la anchura de los arcos va con la escala de la fase) | VERDADERA | **Confirmada**, con el matiz de que la escala relevante es la de t = bmn − ars (~Y; ~|h|Y para h general), no la de bmn |
| H_c3 (§5 trata a, b trivialmente) | alternativa | **Refutada:** (5.8) y (5.16) separan a y b en caracteres y Mellin; el amplificador es un factor propio (B_λ, B̃_λ) |
| Casos degenerados 1–3 | definidos antes | Tratados: Prop. 2.2, coprimalidad despreciable, arcos módulo q·h |
| Caso degenerado 4 (Y/\|𝒜\|) | definido antes | (5.1): ∏V_i^{−1}Σ1/a = 1; la normalización es O(1); no hay pérdida |

## 5. Consecuencias

- **E₁ queda cerrado bajo cuasi-RH [P]**, salvo escribir los detalles:
  - arcos módulo q·h;
  - la expansión (5.8) con ψ módulo h solo sobre (bmn) y (ars);
  - la separación de Mellin gruesa.
- **TO** (Σ_{p<N}μ(N − p) = o(π(N)) para todo N par grande, bajo GRH):
  - depende ahora **solo de E₂ (arcos menores)**: (R1) coordenadas relativas de LUMINA y (R2) el Lema A.1 con fase {Hc/u}, ambos [H];
  - (R3) pasa de [D] a [P].
- **Lo que no cambia:** aunque TO saliera, el ahorro es o(1) frente a ≈ 64·log N para la caja d = 1, y queda el muro de Hughes (c). **No da Goldbach.**
- **Siguiente natural (Q1d):** (R2), una versión del Lema A.1 con fase {Hc/u}, H ≍ x, y control de (H,u) > 1. Es el único eslabón [H] que queda en el camino a TO bajo GRH.
