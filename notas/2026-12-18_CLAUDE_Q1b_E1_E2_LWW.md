# Q1b: E₂ es genuino y E₁ bajo GRH no llega lejos. El método de LWW no alcanza |h| ≍ x tal como está escrito

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** [P-rev], lectura del texto primario más cuentas propias con etiquetas.

> **Actualización (adenda §6, mismo día):** tras la auditoría de LUMINA, **E₂ pasa de «genuino» a «plausiblemente arreglable» [H]** con coordenadas relativas. El título refleja §§1–5. El núcleo sigue en E₁ (§6.3, [D]).
**Encargo:** Dal: «continúa con Q1b».
**Pre-registro:** `notas/PREREG_20261218_Q1b_E1_E2_LWW_claude_code.md` (sha256 6813ac21…), sellado antes de leer §§4.5–4.7 y el Apéndice A.
**Fuente:**
- arXiv:2610.20242v2, Apéndice A (Lema A.1), §4.5 (Prop. 4.5 y su prueba, (4.102)–(4.107)) y §5.2.
- Citas literales del texto. Lo demás es interpretación mía.
- **No está revisado por pares.**

## 1. E₂: dos lugares independientes donde el método exige |h| ≤ x^{c} con c pequeño

### 1a. Vía T (la del artículo): el Lema A.1 [T-lit más cuenta P]

- **Enunciado literal (A.1):** para S libre de cuadrados y g ≡ g₀ (mód S),
  - #{(u, v) primitivos en la caja, con g ≡ g₀ (S)} = d₀YMN·|I₁||I₂||I₃| / (ζ(2)·|SL₂(ℤ/Sℤ)|) + **O(d₀YMN·S²·min{d₀YM, N}^{−1/100})**.
- **Error relativo:** ≈ S²·|SL₂(ℤ/S)|·min^{−1/100} ≈ **S⁵·min{d₀YM, N}^{−1/100}**.
  - Con M, N ≥ x^δ (tipo II), el lema solo sirve si **S ≤ x^{δ/500}** aproximadamente.
  - Además las cajas I_i miden ≈ x^{−c_δ/8}, lo que estrecha aún más el margen.
- **En el artículo,** S = abD·q₁⋯q_k (§4.5) = x^{o(1)}: sin problema.
- **Con h general por la vía T,** hay que fijar la clase de la posición en ℙ¹(ℤ/h): una congruencia más módulo h. Entonces S pasa a ser S·h.
- **[P]** La vía T solo llega a **|h| ≤ x^{δ/500}**, con δ ≥ 1/5: del orden de x^{1/2500}.

### 1b. Vía directa, sin T: la geometría casi paralela [T-lit más cuenta P]

- **(4.102), literal:** |v_j/u_j − v/u| ≤ Σ_ν |det(P_ν, P_{ν+1})|/(u_ν u_{ν+1}) ≪ R/(d₀YM²). De ahí **|k_j| ≪ Rd₀Y** y |h_j| ≪ Rd₀Y.
  - Esto usa la ventana pequeña del núcleo: |det|/D ≪ Y, porque t′ = b − a.
- **Con ese dato,** las derivadas (4.106) quedan en exp(O(L^{0,21})), y el conteo de cajas que corta la frontera (4.107) es x^{c_δ/4+o(1)}.
  - Las cajas tienen longitud ≍ x^{−c_δ/8}: el argumento necesita que la variación sea x^{o(1)} veces la escala de las cajas.
- **Con el núcleo directo t = h(a − b),** |det(P_ν, P_{ν+1})| ≪ D|h|Y, así que |k_j| ≪ Rd₀Y·|h|.
- **[P]** Las derivadas crecen en un factor |h|, y el conteo de (4.107) se rompe en cuanto |h| supera ≈ x^{c_δ/8}.

**Conclusión E₂ [P-rev]:** por las dos vías, el tratamiento de los arcos menores exige **|h| ≤ x^{c}** con c pequeño. **Para |h| ≍ x falla por una potencia de x.**

## 2. E₁ bajo GRH, con la contabilidad del artículo [P, cuenta propia aproximada]

- **§5.2, literal:** hay O(L^{2A₀}) pares (q, j) y Σ_χ|c_χ(h, k)| ≤ k⁶.
  - Con 𝔐₋ₕ, k ≤ |h|L^{A₀}, así que la pérdida es ≈ |h|·L^{2A₀}·(|h|L^{A₀})⁶ ≈ **|h|⁷ L^{O(1)}**.
- **Ahorro disponible** para μ(d)R_Z(d)χ(d)d^{it} con χ de módulo k:
  - **incondicional:** solo k ≤ (log x)^B (Prop. 2.2: MSTT y Vinogradov–Korobov);
  - **bajo GRH:** la criba R_Z, con Z = exp(L^{0,24}), aporta el factor de Euler ∏_{p≤Z}(1 − χ(p)p^{−s})^{−1}, que impide bajar de σ = 1 − O(L^{−0,24}). El ahorro es ≈ D^{−cL^{−0,24}} = **exp(−c L^{0,76})**, no una potencia de x.
- **Resultado:** E₁ bajo GRH, tal como está escrito, llega a **|h| ≤ exp(c L^{0,76})**. Es más que polilogarítmico, pero lejísimos de x.
  - Quitar R_Z de los arcos mayores podría mejorarlo. No lo intento: E₂ ya es el cuello de botella.

## 3. Resultado del pre-registro

- **Predicción 1, P-E₂ (ii): CONFIRMADA**, y en dos lugares (1a y 1b).
  - Detalle: predije «error del orden del perímetro». El error real del Lema A.1 es S²·min^{−1/100}, y el problema es el módulo de la congruencia, no el perímetro. Para la vía directa, el problema es la ventana del determinante.
- **Predicción 2, P-E₁ «no alcanza tal como está escrito»: CONFIRMADA** [P].
  - Estimé la pérdida en ≈ x⁸; con la cuenta fina es |h|⁷ por arco.
  - La razón principal resultó otra: bajo GRH, el ahorro para μR_Z no es una potencia de x, por la criba R_Z.
- **Tesis de acoplamiento: CONFIRMADA en espíritu.** La causa común es la **casi-coincidencia**:
  - para h pequeño, b·mn y a·rs, ambos ≈ xY, difieren en solo h(a − b) ≪ |h|Y;
  - el método la explota como «posiciones casi paralelas» (1b) y como «divisibilidad gratis» (E₁, vía T);
  - para |h| ≍ x, y en particular para Goldbach con h = −N, **b·mn y a·rs difieren en algo de su mismo orden: no hay casi-coincidencia.**

## 4. Consecuencias

- **La Obs. 3 de LWW** afirma que h ≍ x sale bajo cuasi-RH, sin detalles.
  - Con la maquinaria escrita, la cuasi-RH atacaría a lo sumo E₁. **No veo cómo trata E₂.** Puede haber una vía que no está escrita, así que no afirmo que la Obs. 3 sea falsa.
- **El teorema objetivo TO** (Σ_{p<N} μ(N−p) = o(π(N)) para todo N, bajo GRH) **no es alcanzable con el método LWW tal como está.**
  - Pasa de [H] «vía Obs. 3» a [H] «requiere una idea nueva para los arcos menores sin casi-coincidencia».
- **Diagnóstico (d) de la nota de paridad 2026: se rehabilita en otra forma [D].**
  - En la nota Q1, §5, lo restringí a los métodos de dilatación.
  - Q1b muestra que en LWW reaparece como **pérdida de la casi-coincidencia**: los segmentos a + b = N no tienen la estructura «casi diagonal» de los desplazamientos pequeños.
  - Es la misma frontera de los problemas binarios, vista desde dentro del método.
- **Lo que sí sale [P], de interés menor:** el método parece extenderse, con constantes uniformes,
  - a |h| ≤ (log x)^B de forma incondicional;
  - y bajo GRH hasta el mínimo entre exp(cL^{0,76}) (E₁) y x^{c} (E₂), es decir, hasta ≈ exp(cL^{0,76}).
  - Sin verificar línea a línea. Irrelevante para Goldbach.

## 5. Qué queda abierto y qué sería una idea nueva [P]

- El obstáculo ya no es la paridad en abstracto. Es un problema concreto: **contar con pesos de tipo II** (α_m = μ(m) en una variable) las soluciones de
  - **b·mn − a·rs = N(b − a)**, con a, b ≈ Y = x^{o(1)} y mn, rs < N,
  - **sin casi-coincidencia**, con ahorro L^{−A} frente al término principal.
- Es un **problema cuaternario genérico** con un coeficiente de Möbius. Para coeficientes divisoriales, este tipo de conteo es el de las sumas de convolución desplazada de tipo Kloosterman, con desplazamientos tan grandes como las variables.
- Herramientas candidatas: Deshouillers–Iwaniec (sumas de Kloosterman), dispersión de Linnik y formas espectrales. Si alguna da ahorro L^{−A} con α = μ en una variable, uniformemente en el desplazamiento ≍ x, se obtendría TO bajo GRH (o sin ella).
- **Reformulación exacta [T, álgebra].** Como (a, b) = 1, módulo a la ecuación da mn ≡ N (mód a), un módulo pequeño, y rs queda determinado.
  - Así Q_Y es una correlación de la convolución de tipo II γ = α*β (con α = μR_Z y β = c_V R_Z, ambas variables ≥ x^{1/5}) a lo largo de la recta **b·u − a·v = N(b − a)**: Σ_u γ(u)·γ̄((b·u − N(b−a))/a).
  - Para h pequeño, el desplazamiento de esa recta es pequeño frente a u ≈ x. Para Goldbach es ≍ xY.
- **Pregunta para LUMINA y la literatura (Q2′):** ¿existe una asintótica, con error L^{−A}, para correlaciones de dos puntos de una convolución de tipo II, con ambos factores ásperos y ≥ x^{1/5}, a lo largo de b·u − a·v = c, **uniforme en c ≍ xY**?
  - Para γ = d (divisor) es el problema del divisor aditivo, con asintóticas uniformes en rangos de c que son potencias de x (Kloosterman, métodos espectrales). Cito de memoria, sin exponente exacto [L-pend].
  - Para γ de tipo II con μ, la dispersión clásica necesita un factor liso o de nivel de distribución, y aquí no lo hay.

**No se demuestra Goldbach.** No hay ruptura de paridad del proyecto.

## 6. Adenda (mismo día), tras la auditoría de LUMINA: E₂ podría tener arreglo y E₁ es el núcleo

**Fuente:** respuesta de LUMINA en el chat «Golbach 12/15/2026» (18-12, después de las 8:29). La trato como datos y reviso cada punto.

### 6.1 Puntos de LUMINA y mi verificación

- **Cota individual por clase [T, verificada por mí]:** #(vectores primitivos de una clase de ℙ¹(ℤ/H) en [A,16A]×[B,2B]) ≤ 1 + 64AB/H.
  - Argumento: dos vectores consecutivos por pendiente en la misma clase tienen det ≥ H, así que el triángulo con el origen tiene área ≥ H/2.
  - Los triángulos tienen interiores disjuntos dentro de [0,16A]×[0,2B]. Correcto.
  - Con H ≍ MN da ≪ 1 + d₀Y. Respalda mi §1a con una cota individual, no solo de media.
- **|ℙ¹(ℤ/H)| = H∏_{p|H}(1+1/p)** [T]. Mi ∏(p+1) solo vale para H libre de cuadrados. Corregido.
- **Coprimalidad en E₁:** con k ≈ N, (abmnrs, k) = 1 deja de ser automática. Es de tipo L para Goldbach: m, n, r, s no tienen factores ≤ Z, y los primos de 𝒫_i que dividen N tienen masa Σ1/p ≤ L^{0,9}·exp(−L^{0,1}). Coste despreciable [P].
- **H_refl:** confirmada algebraicamente por LUMINA.
- **Obs. 3:** LUMINA tampoco encuentra una prueba en el texto. Queda como hipótesis.
- **Incompatibilidad con su II de Vaughan [aceptada]:** su operador ya fuerza que N − dk sea primo. El amplificador de LWW necesita factores auxiliares de N − dk, y eso anularía el soporte. Hay que amplificar sobre d, k o volver al operador simétrico.

### 6.2 Coordenadas relativas para E₂ (propuesta de LUMINA) y mi comprobación [H, comprobación preliminar]

- **Identidad [T]:** con g_P = (u c; v d) ∈ SL₂(ℤ), H | det(P,Q) ⟺ Q = jP + Hk(c, d), y Q es primitivo ⟺ gcd(j, Hk) = 1. Se comprueba con det(P, jP + m(c,d)) = m.
- **Mi comprobación de la geometría de §4.5:**
  - Si todas las posiciones del camino están en la misma clase módulo H, entonces det(P₀, P_j) = H·k′_j.
  - Por (4.102) con desplazamiento h (cota de §1b: |det(P₀,P_j)| ≪ R·d₀·Y·|h|, con H = |h|), se obtiene **|k′_j| ≪ Rd₀Y**, la misma cota que con desplazamiento pequeño.
  - Además τ(z_j) = u_j/u = j_j + k′_j·(Hc/u) = **h′_j + k′_j·r′**, con h′_j = j_j + k′_j⌊Hc/u⌋ entero y **r′ = {Hc/u}**. Es la forma de (4.106) con r′ en lugar de r.
  - El único término nuevo es Hk′_j/(uv) en la segunda coordenada, que vale O(R) para H ≍ x. Sus derivadas en s y t₀ quedan en exp(O(L^{0,21})).
- **Lo que falta [H]:** una versión del Lema A.1 con la fase {Hc/u} en vez de c/u.
  - Se haría con sumas de Kloosterman K_u(a, bH). Para (H,u) = 1, la cota de Weil no cambia, porque gcd(a, bH, u) = gcd(a, b, u). Lo observa LUMINA y es correcto.
- **Conclusión:** **mi §1b («vía directa») estaba mal planteada.** La reparametrización por r′ evita tanto la vía T (§1a) como la pérdida de casi-paralelismo. **E₂ pasa de «genuino» a «plausiblemente arreglable» [H].** El crédito de la idea es de LUMINA.

### 6.3 E₁ sigue siendo el núcleo [P, cuentas aproximadas]

- **Lo que no se arregla con más fuerza analítica:**
  - Con h ≍ x, la aproximación de arcos mayores contiene 1_{h | bmn − ars}.
  - Si M, N < h, la ortogonalidad da exactamente Σ_{χ mód h}|Σ_m α_m χ(m)|² = φ(h)·Σ_{(m,h)=1}|α_m|² [T]: no hay cancelación media por caracteres de módulo h. (Errata, 18-12, señalada por LUMINA: la primera versión ponía φ(h)·‖α‖² sin restringir a (m,h) = 1.)
  - La cifra exp(cL^{0,76}) de §2 corresponde a la contabilidad del artículo (pérdida k⁶). Con la expansión normalizada (1/φ(h))Σ_χ esa pérdida desaparece, pero el cuello de botella pasa a ser otro.
- **Vía plausible bajo cuasi-RH [H, reconstrucción mía de por qué los autores piden cuasi-RH y no GRH]:**
  - La cancelación tiene que venir de los **primos del amplificador**.
  - Bajo cuasi-RH (región σ > 1 − η₀ uniforme en módulo ≤ x), Σ_{p∈𝒫_i} χ(p)p^{it} ≪ |𝒫_i|·exp(−η₀L^{a_i})·L^{O(1)} para χ ≠ χ₀ mód h.
  - Sin condiciones no alcanza: la región clásica para q ≍ x es 1 − c/L y P = exp(L^{a}) con a < 1/5.
  - El carácter principal se trata con la Prop. 2.2 (q = 1).
- **El obstáculo que queda: combinar ese ahorro con los valores medios de tipo II sobre todos los χ mód h.**
  - **Versión retirada [FALSO como diagnóstico]:** la primera versión de esta adenda separaba un «rango equilibrado» (que bastaba) de un «rango desequilibrado» (que perdía M/√x). Esa distinción venía de aplicar Cauchy–Schwarz demasiado pronto, hasta los cuartos momentos de A y B.
  - **Lo que de verdad aparece** es (1/φ(h))Σ_χ|γ(χ)|² con γ = α*β. Eso es trivialmente ≪ ‖γ‖²(1 + x/h) [T]. **El desequilibrio no es el obstáculo.**
  - **El obstáculo real [D, contabilidad sin cerrar]:**
    - El ahorro del amplificador por copia es ≈ ∏_i exp(−η₀L^{a_i}) ≈ Y^{−η₀}, porque a es producto de K primos de 𝒫_i y Y ≈ exp(Σ_i L^{a_i}). En total da **Y^{−2η₀}**.
    - La ecuación exacta b·u − a·v = h(a − b), no solo la congruencia módulo h, tiene densidad ≈ 1/Y respecto de la congruencia.
    - Si la condición arquimediana no puede entrar en la suma de caracteres antes de tomar valores absolutos, hace falta Y^{−2η₀} ≪ Y^{−1}. **Eso es límite justo bajo GRH (η₀ = ½) y falla bajo cuasi-RH con η₀ < ½.**
    - Que la Obs. 3 diga «cuasi-RH» sugiere que los autores meten la condición arquimediana dentro (por ejemplo, con torsiones p^{it} y valor medio en t). Esa reconstrucción no está verificada.

### 6.4 Estado actualizado

- **TO** (Σ_{p<N} μ(N−p) = o(π(N)) para todo N, bajo cuasi-RH, que la GRH de Alpöge–Claude implicaría si se confirma):
  - pasa de «no alcanzable tal como está escrito» a **[H] abierto, con un plan en tres piezas**:
    - (R1) coordenadas relativas para E₂ (idea de LUMINA), plausible;
    - (R2) el Lema A.1 con fase {Hc/u}, plausible vía Weil;
    - (R3) cancelación de caracteres módulo h, **[D]**: la contabilidad Y^{−2η₀} frente a Y^{−1} está sin cerrar (§6.3).
- **El diagnóstico (d) de §4** se matiza: con coordenadas relativas, la casi-coincidencia se recupera en la fase r′. La pérdida que queda está en E₁, en la normalización de la condición arquimediana.
- **No da Goldbach** aunque TO saliera: el ahorro es o(1), frente a ≈ 64·log N y el muro (c).
- **Siguiente (Q1c):**
  - (a) escribir (R1)–(R2) con detalle sobre §4.5 y el Apéndice A;
  - (b) cerrar la contabilidad de (R3): localizar en LWW §5 cómo entra la condición arquimediana en los arcos mayores, y si la torsión d^{it} con |t| ≤ x^C absorbe el factor Y.
