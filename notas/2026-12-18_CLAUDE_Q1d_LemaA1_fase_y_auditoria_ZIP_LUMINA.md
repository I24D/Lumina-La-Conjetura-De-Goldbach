# Q1d: el Lema A.1 con fase {Hc/(eu)} (R2 de LUMINA) es correcto en estructura [P]; el ensamblaje sobre caminos sigue abierto [H]; BIL es neutra en el total

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** [P-rev], [N] etiquetados.
**Encargo:** Dal: «Haz 2 y 3 … Ok también realiza 1».
**Pre-registro:** `notas/PREREG_20261218_Q1d_LemaA1_fase_multiplicada_claude_code.md` (sha256 d125a8b7…).
**Material de LUMINA:** extraído con comprobación de rutas en el scratchpad de la sesión. Se leyó; **no se ejecutó**. Las comprobaciones son mías e independientes.
- LUMINA_Q1b_privado.zip (sha256 504eaead…): nota.md, control.py, control.log.
- LUMINA_bilateral_20261218_privado.zip (sha256 b2fa2792…): nota.md, test_bilateral.py, test_bilateral.log.

**Código mío:**
- `numerico/verificacion_Q1d_claude_code.py`: pre-registrado.
- `numerico/verificacion_Q1d_exploratorio_claude_code.py`: posterior, exploratorio.

**No se demuestra Goldbach. No es ruptura de paridad.**

---

## 1. Q1d-a: la Proposición R2 de LUMINA

**Enunciado de LUMINA (Q1b_privado §2), resumido.**
- Datos: S libre de cuadrados y m enteros, ambos X^{o(1)}; g₀ ∈ SL₂(ℤ/S); intervalos I₁, I₂ de las coordenadas normalizadas; I₃ ⊂ [0,1); l mód m.
- Se cuentan los P = (u,v) primitivos de la caja con g ≡ g₀ (mód S), r = {Hc/u} ∈ I₃ y f = ⌊Hc/u⌋ ≡ l (mód m).
- Resultado:

  AB·|I₁||I₂||I₃| / (m·ζ(2)·|SL₂(ℤ/S)|) + O(AB·D^{−1/100}·X^{o(1)}),

  **sin exigir (H,u) = 1**.

**Mi verificación, paso a paso:**

| Paso de la prueba | Verificación | Estado |
|---|---|---|
| Imponer (r ∈ I₃, f ≡ l mód m) equivale a imponer {Hc/(mu)} ∈ (l + I₃)/m | Con f = qm + f₀: Hc/(mu) = q + (f₀ + r)/m | **[T]** |
| Levantar c a módulo muS (m levantamientos c + uS·i): la suma sobre levantamientos de e(ac′/(muS) + tHc′/(mu)) vale m·1_{m \| a+tHS}·e(((a+tHS)/m)·c/(uS)) | Σ_i e(i(a + tHS)/m) = m·1_{m\|a+tHS} | **[T]** |
| Las frecuencias transformadas ((a+tHS)/m, b) no se anulan a la vez si (a,b,t) ≠ 0 y \|a\|,\|b\|,\|t\| ≤ T < HS | Si b = 0 y a = −tHS, entonces \|a\| < HS obliga a t = 0 = a | **[T]** |
| Weil: \|Σ_{R_u} e((a′c + bv)/(uS))\| ≪ S²u^{1/2+o(1)}gcd(a′,b,u)^{1/2} para frecuencias cualesquiera | Es una suma de Kloosterman (cv ≡ −1 mód u) más CRT para el factor S. Weil vale para frecuencias arbitrarias módulo u | **[T-lit]** (forma estándar) |
| Σ_{u≤16A} gcd(n,u)^{1/2} ≤ 16A·τ(n), uniforme en n | Σ_{e\|n}√e·⌊16A/e⌋ ≤ 16A·Σ_{e\|n}e^{−1/2} | **[T]** |
| Erdős–Turán–Koksma en 3 coordenadas con T = D^{1/20}: error ≪ AB·X^{o(1)}(T^{−1} + A^{−1/2}) | La suma de pesos de frecuencias es O(log³T); n = X^{O(1)} da τ(n) = X^{o(1)} | **[P]** |
| Caso B < A: cambio a d/v con Hc/(mu) = Hd/(mv) − H/(muv) | Ver abajo; el término H/(muv) tiene derivadas O(1) en coordenadas normalizadas porque H ≪ AB | **[P]** |
| Los u con gcd(H,u) grande (r degenerado) | Los absorbe la suma Σ√gcd: su fracción es ≤ Σ_{g\|H, g≥G}1/g ≤ τ(H)/G. Con G = A^{1/2} ≥ X^{δ/2} y τ(H) ≤ X^{O(1/log log X)}, es o(1) **uniformemente en H** | **[P]** |

**Comprobación de la identidad del caso B < A:**
- De ud − vc = 1 se obtiene d/v − c/u = 1/(uv).
- Multiplicando por H/m: Hc/(mu) = Hd/(mv) − H/(muv). **[T]**

**Veredicto Q1d-a: R2 es correcta en estructura [P].** Coincide con mi predicción (≈ 70 %). Quedan pendientes de redacción:
- la constante exacta del término principal con S;
- los extremos de los intervalos.

### 1.1 Comprobaciones numéricas [N]

| Comprobación | Predicción | Resultado |
|---|---|---|
| N1: regla de primitividad y coordenadas (1.332.810 casos) | 0 fallos | **0 fallos** ✓ |
| N2: H = 30030, A = 150, B = 400 | desviación ≤ 15 %; fracción con gcd(H,u) ≥ √A < 5 % | desviación 8,4 % ✓; fracción **21 %** ✗ |
| N2: H = 2¹⁰·3⁵, A = 150, B = 400 | ídem | desviación **17,0 %** ✗; fracción **9,1 %** ✗ |
| N3: T_F + W₀ = 0 en 3000 semiprimos reales de la banda (N = 10¹²) | 0 fallos | **0 fallos** ✓ |
| N4: identidad de Euler de BIL (2000 casos, aritmética exacta) | 0 fallos | **0 fallos** ✓ |

**Fallo de N2 (honesto):** mi cota τ(H)·A^{−1/2} vale ≈ 5 a esta escala; es asintótica y no sirve con A = 150. La predicción numérica estaba mal calibrada.

**Exploratorio (posterior, no pre-registrado), con B grande (A = 100, B = 1500):**

| H | Todos los u | Excluyendo gcd(H,u) ≥ √A |
|---|---|---|
| 30030 | 14,1 % | **5,7 %** |
| 2¹⁰·3⁵ | 28,5 % | **8,5 %** |

- La desviación viene de los u degenerados, en los que r solo toma valores en (g/u)ℤ.
- Con B < A (A = 300, B = 200) la desviación no baja (19–23 %). Es coherente con que Weil necesite B ≫ √(mu); aquí B/√(6u) ≈ 1.
- **Conclusión [N, inconclusivo a esta escala]:** los datos son coherentes con R2 una vez separados los u degenerados. No la confirman, y no hay contraejemplo.

---

## 2. Q1d-b: ¿basta R2 para gcd(j,H) = 1 a lo largo de los caminos?

**No tal como está [H].** Se confirma la predicción (≈ 75 %).
- **Lo que R2 da:** para **una** posición, la equidistribución conjunta de (r, f mód e) con e ≤ X^{o(1)}. Eso basta para la criba de primos pequeños de H en un paso: lema fundamental de nivel E = exp((A+2)(log L)²), como en la respuesta a la directiva, Tarea 2.
- **Lo que falta:**
  1. **Equidistribución conjunta a lo largo del camino.** En LWW, los caminos de §4.5 tienen exp(O(L^{0,21})) posiciones. Según la nota de LUMINA (§1), la fase en la posición siguiente es τ(w′)/τ(z) mód 1, con derivada 1/τ(z)² en r [P]. Hay que mostrar que las condiciones e_ν | j_ν en cada paso se pueden imponer simultáneamente con un producto de módulos ∏e_ν ≤ E^{O(R)}, que sigue siendo X^{o(1)} si R ≤ L^{0,21}·O(1).
  2. **Positividad.** El cambio de primos grandes de H por una mayorante exige que §§4.6–4.7 acoten operadores de pesos ≥ 0. Lo parecen: ν_i ≥ 0 y la proyección (4.119). No está verificado línea a línea.
  3. **Colas** de la criba con ω(H) grande: Σ_{p|H, p>W}1/p ≤ ω(H)/W ≤ L^{−A−1} con W = L^{A+2}. **[T]**
- **E₂ sigue en [H].** Lo que avanza: R2 (la pieza por posición) pasa a [P].

---

## 3. Q1d-c: auditoría de BIL (bilateral)

| Afirmación | Verificación | Estado |
|---|---|---|
| T_F(pr) = −A_F(p, pr) y W₀(pr) = W₁(pr) = A_F(p, pr) para p ∈ P, r > N^{1/2−δ} | Divisores 1, p, r, pr; F(0) = 0; F(log r/L) = 1; solo a = 1 está en el soporte de K. También N3 | **[T]** |
| T_F(n) = 0 en primos n ∈ J | Σ_{d\|n}μ(d)log(n/d)F(log d/L) = log n·F(0) = 0 | **[T]** |
| S₀ = O(L^{−A}) y S₁ = −C_z(M) + O(L^{−A}) (momentos ásperos, DOC197–198) | Coherente con la serie de Dirichlet ζ(s)^{−1}∏_{p≤z}(1 − p^{−s})^{−1}: el cero en s = 1 anula S₀ y deja −E_z(1) en S₁. Error de tipo lema fundamental, exp(−u log u) con u ≍ ℓ² | **[P]** |
| CRT con módulos pa·rb·[r₀,s₀] ≤ N^{1−δ+o(1)} < N | Conteo exacto salvo O(1) por tupla; O(N^{1−δ}Y²) tuplas | **[P]** |
| Q_j(v,m) = j·C_z(vN)/log m + O(L^{−A}) | Q₀ es de tipo S₀; Q₁ = −(log v·S₀ + S₁)/log m | **[P]** |
| Identidad de Euler: Z_N·C_z(N)²·∏(1 − 1/(s−1)²) = 𝔖(N)·∏_{s>z, s\|N}(1 − 1/s)^{−1} | N4, comparación local exacta | **[T]** (local) |
| **(BIL)** Σ_J W_{j,F}(n)W_{k,G}(N−n) = jk·𝔖(N)∫B_F B_G + O(NL^{−A}) | Suma de lo anterior | **[P]** |
| Σ_J (T_F + W₀)(T_G + W₀) = Σ_J T_F T_G + O(NL^{−A}) | Usa además la ortogonalidad (A), Σ W·T_G = O(NL^{−A}), vía BV. No la he auditado | **[P]**, condicionada a (A) |

**Observación crítica [P-rev], la tesis pre-registrada, confirmada:**
- La última fila dice que la corrección doble es **neutra en el total**: el valor de Σ T_F T_G, que es el núcleo de Δ_sym, **no cambia**.
- Lo que cambia es el soporte puntual: los pares con un semiprimo de la banda dejan de contribuir, pero su masa **reaparece** en otras capas.
  - Por ejemplo, en n = pp′r con p, p′ ∈ P: W₀(n) = A_F(p,n) + A_F(p′,n) > 0, porque p′ > N^{δ/2} deja solo a = 1.
- **Por tanto BIL no da ninguna desigualdad por sí sola.** Para Δ_sym ≥ −N𝔖/6 hay que acotar la masa residual con signo, y su valor total es el mismo que antes.
- Las herramientas que usa BIL (CRT por debajo de N, Mertens, Rankin, BV) son de nivel de criba. Una cota de la masa residual que solo use esas herramientas tendría que superar la paridad por otra vía.
  - **No afirmo un contraejemplo concreto.** El ejemplo de Selberg desplazado no cumple los axiomas en esta configuración (lección del proyecto).
  - Lo que sí afirmo: **la desigualdad decisiva sigue exactamente donde estaba.**
- LUMINA lo reconoce en parte («La corrección puede reubicar masa en otras capas»). Mi aportación es la formulación exacta: **reubicación con suma cero**, salvo O(NL^{−A}).
- **Sugerencia constructiva [H]:** la redistribución solo serviría si la masa reubicada cayera en configuraciones con **signo conocido**, por ejemplo positivas por construcción, y la masa negativa original quedara anulada.
  - Habría que comprobar el signo de (T_F + W₀)(T_G + W₀) en la capa de tres factores contra tres factores.
  - Pregunta concreta para LUMINA: ¿hay alguna elección de F, G, K, δ con la que la masa reubicada sea ≥ 0 en todas las capas, salvo un conjunto de masa O(N𝔖/7)?

---

## 4. Correcciones aceptadas

- **Ortogonalidad en mi Q1b §6.3 (lo señala LUMINA, Q1b_privado §3):** debe decir Σ_{χ mód h}|Σ_m α_mχ(m)|² = φ(h)·Σ_{(m,h)=1}|α_m|² cuando M < h. Mi versión no restringía a índices coprimos. **Corregido en la nota Q1b.**
- **Mi predicción numérica de N2 estaba mal calibrada** (§1.1).

## 5. Estado

- **E₁:** cerrado bajo QRH [P] (Q1c, Prop. Q1c′).
- **E₂:** la pieza por posición (R2) es [P]. El ensamblaje sobre caminos, con positividad y criba conjunta, sigue en [H].
- **BIL:** correcta en lo verificable [T]/[P], pero **neutra en el total**. No acerca Δ_sym ≥ −N𝔖/6 por sí sola.
- **Siguiente natural:**
  - (Q1e) leer §§4.5–4.7 de LWW línea a línea para el ensamblaje sobre caminos;
  - o pedir a LUMINA el signo de la masa reubicada (§3).
- **No se demuestra Goldbach.**
