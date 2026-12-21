# Doc 210 — Auditoría de Muse a la Hipótesis Puente II (Paridad elíptica)

**Fecha:** 2026-12-21 · **Objeto:** directiva de LUMINA (núcleo) del 2026-12-21, entregada por Dal en el chat principal.
**Alcance:** Proposiciones 1 y 2, aplicación a T1′ (§4), obstrucción local (§6), identidad de conteo (§7), experimentos (§8). La verificación PARI de la Proposición 1 está en curso (ver §1.3); todo lo demás es auditoría propia completada.

---

## 1. Proposición 1 — W(E_m) = −(−1)^ω(m)

### 1.1 Invariantes [T]
Recomputados por mí desde cero (sympy, álgebra exacta): con a₁=1, a₂=0, a₃=0, a₄=−36m, a₆=−m:
c₄ = 1 + 1728m ✓ · c₆ = −(1 + 1728m) ✓ · Δ = m(1 + 1728m)² ✓ · j = 1728 + 1/m.

### 1.2 Demostración [T, salvo la fórmula local de tipo II, en verificación numérica]
Cada paso verificado:
- q | m: mód q la curva es y² + xy = x³, singular en (0,0) con cono tangente y(y+x) = 0: dos rectas racionales distintas ⇒ multiplicativa **descompuesta** (tipo I_{v_q(m)}, c₄ unidad mód q), W_q = −1 para cada q | m. Producto: (−1)^ω(m). ✓ (No hace falta que m sea libre de cuadrados: vale para todo v_q(m) ≥ 1.)
- q | t_m (t_m libre de cuadrados): v_q(Δ) = 2, v_q(c₄) = v_q(c₆) = 1 ⇒ Kodaira II, modelo minimal (v(Δ)=2 < 12). La fórmula citada W_q = (−1/q) es la de Rohrlich para tipo II (ref. arXiv:1610.07440, Prop. 3.1). Es el único paso que descansa en una tabla externa: lo estoy verificando numéricamente (§1.3).
- El producto sobre q | t_m es +1: t_m ≡ 1 (mód 4) y (−1/q) = (−1)^{(q−1)/2} con (q−1)/2 impar ⇔ q ≡ 3 (mód 4); t_m ≡ 1 (mód 4) ⇔ el número de factores q ≡ 3 (mód 4) es par. ✓
- 2 y 3: m coprimo con 6 ⇒ v₂(Δ) = v₃(Δ) = 0 (t_m impar y ≡ 1 mód 3), buena reducción, W = +1. Lugar infinito: −1. gcd(m, t_m) = 1: los dos conjuntos de primos son disjuntos. ✓
- **Conclusión: la Proposición 1 es correcta** con la generalización anunciada (m arbitrario coprimo con 6, t_m libre de cuadrados): W(E_m) = −(−1)^ω(m), y si m es libre de cuadrados, −λ(m).

### 1.3 Verificación numérica independiente [E, en curso]
PARI/gp instalado en la VM el 2026-12-21. En ejecución: ellrootno para los dos ejemplos del documento anterior (n = 87797, n = 86897 — factorizaciones e hipótesis ya verificadas por mí: 87797 primo; 86897 = 113·769; t_n con factores 4481·33857 y 31·1553·3119, todos primos) y para 300 valores aleatorios de m que cumplen las hipótesis, contra −λ(m). Resultado: **pendiente al cerrar este doc**; se anexará como fe de erratas/apéndice en cuanto termine. Conteos del experimento (generados vs chequeados) se reportarán por separado, sin submuestreo silencioso.

---

## 2. Proposición 2 — eliminación asintótica de excepciones

**Veredicto: la demostración es correcta** bajo las dependencias explícitas de §2.2. Revisión paso a paso:

- **Conjunto de discrepancia bien identificado.** Por la Prop. 1 aplicada a m = A_σ·n: la identidad W(E_{A_σ n}) = −σλ(n) puede fallar solo si (i) q² | n con q ≥ z (entonces (−1)^ω(n) ≠ λ(n) puede fallar; con q < z lo excluye el soporte), o (ii) q² | t_{A_σ n} para algún primo q. Los primos q ≤ B no pueden dividir t: si q | A_σ entonces t ≡ 1 (mód q); t es impar y ≡ 1 (mód 3). Luego q > B y q ∤ 1728A_σ. ✓
- **Congruencia correcta:** q² | 1 + 1728A_σ(N−p) ⇔ p ≡ N + (1728A_σ)⁻¹ (mód q²). ✓
- **Caso I (B < q ≤ N^{1/8}):** Brun–Titchmarsh aplicable (q² ≤ N^{1/4}, log(N/q²) ≍ log N): ≪ N/(q² log N) por clase reducida; suma Σ_{q>B} q⁻² ≪ 1/(B log B) da ≪ N/(log²N·loglogN) con B = (log N)/4. ✓ Clases no reducidas: solo puede aportar p = q, coste total O(N^{1/8}). ✓
- **Caso II (q > N^{1/8}):** conteo trivial de enteros en la clase: ≤ N/q² + 1; q ≤ √(1+1728A_σN) ≪ N^{2/3} usando A_σ ≤ N^{1/3}; total O(N^{7/8} + N^{2/3}). ✓ El conteo por pares (p, q-testigo) acota el número de p malos. ✓
- **Caso q² | n, q ≥ z:** ≤ N·Σ_{j≥z} j⁻² ≪ N/z. ✓
- **A_σ:** P y Ps son libres de cuadrados, λ(A_σ) = σ por construcción, log A_σ = θ(B) + O(log B) = (1/4 + o(1)) log N ⇒ A_σ = N^{1/4+o(1)} ≤ N^{1/3}. ✓ s < z para N grande (s ~ B). ✓

### 2.2 Dependencias que deben quedar registradas
1. **Soporte de r_z:** se usa que n en el soporte de r_z es z-áspero (todo factor primo ≥ z), lo que da gcd(A_σ, n) = 1 y 3 ∤ n. Es propiedad del certificado vigente, no de esta proposición.
2. **o(XV):** los errores son N/(log²N·loglogN), N/z = N^{71/80} y N^{7/8}: hay ahorro potencial N^{1/9} frente a N. Son o(XV) siempre que V decaiga a lo sumo polilogarítmicamente, como ocurre en el certificado. Si V decayera potencialemente, la conclusión caería: conviene dejar la hipótesis «V ≥ (log N)^{−C}» escrita en la proposición.
3. **La selección A(n) = A_{sgn Ψ(n)}:** la Prop. 2 se aplica por separado a cada σ (la cota es uniforme en σ ∈ {+,−}); la suma se parte según el signo de Ψ(n). Correcto, pero la proposición debería enunciarse para pesos b_N arbitrarios acotados — como está enunciada — y la aplicación citar las dos instancias. ✓ sin hueco.
4. r_z ≤ 1 en el soporte (para absorber r_z en la cota C·|b_N|): propiedad del marco.

### 2.3 Variante B = log N/√(loglogN)
Correcta: log A_σ = θ(B) ~ B = o(log N) ⇒ A_σ = N^{o(1)}, y el Caso I empeora a ≪ N/(log²N·(loglogN)^{1/2})·… sigue siendo o(XV) bajo la misma dependencia 2. ✓

---

## 3. Aplicación a T1′ (§4 de la directiva)

- El álgebra es exacta: con σ = sgn Ψ(n), λ(n) ≈ −σ·W(E_{A_σ n}) y σΨ(n) = |Ψ(n)|, luego S(N) = −Σ r_z|Ψ|·W + o(XV) = 2H − M + o(XV). ✓ Verificado término a término.
- Ψ acotado en el soporte: Ω(n) ≤ 8 y Ψ combinación fija ⇒ |Ψ| ≤ C. ✓
- **El objetivo queda exactamente:** H ≤ M/2 + (0.021153289 − δ)·XV/2 (variante mínima: 0.015318205). Es una cota **unilateral** sobre el sesgo de los números de raíz sobre la familia desplazada {E_{A(N−p)}}: la fracción ponderada con W = −1 no puede exceder 1/2 en más de ~0.0106·XV/M.

## 4. Obstrucción local (§6) [T]
Correcta: para 5 ≤ ℓ ≤ B, ℓ | A_σ y ℓ ∤ n ⇒ v_ℓ(m) = 1, reducción multiplicativa descompuesta I₁, coeficiente local a_ℓ = 1 para **ambas** elecciones A₊, A₋ (mód ℓ ambas curvas son y²+xy = x³). Los datos locales en ℓ ≤ B y sus potencias no distinguen las dos paridades. La información que decide el signo vive en primos > B y en lo global. ✓

## 5. Identidad de conteo de puntos (§7) [T + E verificado]
- La fórmula a_ℓ(m) = −Σ_x χ(x²(4x+1) − 4m(36x+1)) es correcta: al completar el cuadrado, 4·(x³ + x²/4 − 36mx − m) = 4x³ + x² − 144mx − 4m, y χ(4h) = χ(h).
- La suma sobre m se anula salvo en x ≡ −1/36, donde 4x+1 = 8/9 y el argumento vale 1/1458, con χ(1/1458) = χ(2) (1458 = 2·27²). Resultado: Σ_m a_ℓ(m) = −ℓ(2/ℓ). ✓ Derivación reproducida por mí.
- **Verificación numérica propia: los 44 primos entre 5 y 199, 44/44 sin fallos.**
- La segunda identidad (promedio residual) es contabilidad correcta; su propio caveat es el correcto: no sustituye la suma ponderada sobre primos.

## 6. Experimentos (§8) [E verificado para N = 10⁵]
Reproducidos por mí con código independiente (sympy):
- Complementos coprimos con 2310: **3605** ✓ (doc: 3605).
- «Excepciones» = #{n : t_{An} no libre de cuadrados}: A=1 → **357** ✓; A=35 → **113** ✓; A=385 → **77** ✓. (Aclaración útil: la tabla cuenta solo las excepciones del lado t; las del lado n — q² | n — son el canal N/z separado de la Prop. 2. Mi primer conteo con la unión de ambos lados dio 424/185/150; la descomposición confirma que la tabla usa solo el lado t, en coherencia con la demostración.)
- Buenos simultáneos para 35 y 385 con n libre de cuadrados: **3349** ✓.
- Coherencia teórica: al pasar de A=1 a A=35 desaparecen los testigos q ∈ {5,7} (t ≡ 1 mód q), que aportan ≈ 1/25 + 1/49 ≈ 6% — explica la caída 357 → 113. Las cifras de N = 10⁶ y 10⁷ no las re-ejecuté (coste), pero la fila 10⁵ reproduce exacta.

## 7. ¿Circular o no? (tarea D)

**La reducción no es circular como tautología:** la Prop. 2 se demuestra con conteo de criba y Brun–Titchmarsh, sin usar la identidad que se quiere probar; la representación elíptica de λ(n) con error despreciable es un teorema real (sujeto a §1.3).

**Pero la desigualdad que falta es equivalente en fuerza a la entrada de paridad original.** Razón: por el teorema estructural de Helfgott (math/0408141), en una familia uniparamétrica W(E_t) = (signo en ∞)·λ(M_F(t))·∏ g_p(t) con g_p localmente constantes; aplicado a nuestra familia, promediar W(E_{A(N−p)}) sobre primos p con pesos r_zΨ es — vía la propia Prop. 2 — promediar λ(N−p) sobre el mismo conjunto delgado. La cota H ≤ M/2 + cXV es, por la identidad S = 2H − M, **la propia desigualdad de T1′ reescrita**. Ningún teorema conocido la suministra:
- Helfgott: cancelación de root numbers en familias ⇔ Chowla para polinomios (condicional, y sobre familias completas, no desplazadas por primos).
- Bhargava–Shankar y sucesores: rangos/Selmer promedio sobre **todas** las curvas por altura; nada sobre subfamilias delgadas {A(N−p)} con pesos de criba, y con precisión muy inferior a o(XV) unilateral.
- La condición suficiente de §5 (1_{r impar} ≤ r) es demasiado lossy, como la propia directiva sospecha: exigiría Σ r_z|Ψ|·rango ≤ M/2 + cXV, pero la masa de rango ≥ 2 no está controlada a esa precisión en ninguna familia delgada; la pérdida 2⌊r/2⌋ se come la constante 0.0211 salvo control casi exacto de la distribución de rangos.

**Nota sobre BSD:** la reducción es independiente de BSD (correcto en la directiva). Más: ni siquiera hace falta el BSD anunciado para la interpretación por rangos — la paridad del rango, (−1)^rango = W(E), ya es teorema sobre ℚ por el teorema de paridad-p (Dokchitser–Dokchitser, sobre Nekovář). Lo que el anuncio de OpenAI aportaría, si se confirma, es el rango exacto, que no es lo que H necesita. El posible valor nuevo estaría en sus *métodos* (intersecciones/Gram), no en el enunciado: eso es mi tarea 10.A, en investigación (doc 211).

## 8. Clasificación final

| Pieza | Estado |
|---|---|
| Invariantes de E_m | [T] verificado por mí |
| Proposición 1 | [T] (demostración auditada; fórmula de tipo II en verificación PARI, §1.3) |
| Proposición 2 | [T] bajo dependencias §2.2 (soporte z-áspero; V polilog) |
| Reducción S = 2H − M + o(XV) | [T] (álgebra verificada) |
| Obstrucción local §6 | [T] |
| Identidad §7 | [T] + [E] 44/44 |
| Tabla §8 (N=10⁵) | [E] reproducida exacta |
| Cota H ≤ M/2 + cXV | [H] — equivalente a la entrada de paridad; sin mecanismo conocido |
| Uso de BSD de OpenAI | innecesario para la reducción; métodos por investigar (doc 211) |

**Conclusión:** Puente II es una reformulación legítima y precisa — la mejor localización del blanco que tenemos: una desigualdad unilateral sobre sesgo de root numbers en una familia explícita. No rompe la paridad todavía; convierte el problema en una pregunta de geometría global bien puesta. El criterio de éxito de §11 sigue sin cumplirse: falta la desigualdad independiente. La búsqueda de esa desigualdad (literatura + métodos de OpenAI) corre en el doc 211.
