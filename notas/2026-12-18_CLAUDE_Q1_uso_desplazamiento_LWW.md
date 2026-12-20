# Q1: dónde entra el desplazamiento en Lü–Wang–Wu y qué dice eso de N − p

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** [P-rev], lectura del texto primario con etiquetas.
**Encargo:** Dal: «Sigue con Q1».
**Pre-registro:** `notas/PREREG_20261218_Q1_uso_desplazamiento_LWW_claude_code.md` (sha256 cce5cb32…), escrito y sellado **antes** de leer.
**Fuente:**
- arXiv:2610.20242v2, HTML completo (≈ 488 000 caracteres), obtenido con Firecrawl y leído por mí.
- Las citas son literales del texto. Las demás frases son interpretación mía.
- **No está revisado por pares.**

## 1. La arquitectura de la prueba (lo que hay que saber para leer el resto)

1. **Vaughan con criba.** Prop. 2.1, con Z = exp(L^{0,24}) y U = V = x^{1/5}. Tipo I: μ(qk+2) en progresiones, por BV para μ. Tipo II: Σ α_m β_n μ(mn+2)𝒲(mn+2), con α_m = μ(m)R_Z(m).
2. **Amplificador.**
   - 𝒲 cuenta factores primos de mn + 2 en K conjuntos 𝒫_i = (exp(L^{a_i}), exp(2L^{a_i})], con 1/10 < a_i < 1/5.
   - Se escribe mn + 2 = a·h con a = p₁⋯p_K, así que μ(mn+2) = (−1)^K μ(h).
3. **Cauchy–Schwarz en h.** Elimina μ(h). Queda la cantidad Q_Y, que **cuenta sin μ** las soluciones de
   - (4.12) **b·mn − a·rs = 2(a − b)**, con a, b ∈ [Y, 4Y] y Y = x^{o(1)}.
4. **Método del círculo para (4.12).**
   - Arcos mayores 𝔐₋₂ = {θ : −2θ ∈ 𝔐₁}, de anchura L^{A₀}/Y y denominadores ≤ L^{A₀}.
   - El resto (Prop. 4.2) se acota con **operadores**: estados (P, 𝒑), posiciones P ∈ Ω = [d₀YM, 16d₀YM] × [N, 2N] y momentos de 𝒜𝒜*.
5. **De dónde sale la paridad.** En los arcos mayores, Prop. 5.3, de la cancelación de μ(m) con caracteres de módulo ≤ (log x)^B y torsión m^{it}, |t| ≤ x^C (Prop. 2.2, tomada de MSTT Lema 3.9(ii)). Los operadores no usan cancelación de μ.

## 2. Mapa de cada aparición del desplazamiento (clasificación pre-registrada)

| Lugar | Qué hace el 2 | Tipo | ¿Uniforme en \|h\| ≤ x? |
|---|---|---|---|
| §2.3, (2.14)–(2.25) | Pesos 𝒲(a+2) promediados en clases a mód P; densidad 1/φ(d) para d \| a+2 | **L** | Sí (los primos de 𝒫_i que dividen h son despreciables) |
| §3, tipo I | μ(qk+2) en progresiones; condición 2 ∤ k | **C** y **L** | Sí: BV para μ es uniforme en el residuo |
| §4.1, (4.12) | Ecuación amplificada b·mn − a·rs = **h(a − b)** | define el problema | — |
| §4.1, (4.13) y §4.3 | Ventana ψ₋₂(t/Y), \|t\| < 16Y; arcos 𝔐₋₂ = {θ : −2θ ∈ 𝔐₁} | **E₁** | **No.** Para h general: ventana \|h\|·Y y denominadores hasta \|h\|·L^{A₀} |
| §4.4, (4.67)–(4.76) | **T = (1 0; ½ −½)** lleva 𝒯₋₂ al núcleo de desplazamiento 1, 𝒯₁ | **E₂** | **No** (ver §3) |
| §5.2, (5.7)–(5.8) | Caracteres módulo k \| 2q, con k ≤ 2L^{A₀}; Σ\|c_χ\| ≤ k⁶ | **E₁** | **No.** Con k ≍ \|h\|L^{A₀}, Prop. 2.2 se sale de rango (q ≤ (log x)^B), y el factor k⁶ por arco destruye cualquier ahorro |
| §4.8, (4.155)–(4.162) | Vuelta atrás de T; t ∈ 2ℤ, O(Y) valores | **E₂** | Igual que §4.4 |
| §§4.5–4.7 | Momentos de 𝒯₁^{Ω′,odd}: **ya sin desplazamiento** | — | — |

## 3. Las dos apariciones esenciales

### E₁: divisibilidad por h y arcos mayores [T-lit, lectura directa]

- **h = 2.** Todas las variables son impares (sin factores ≤ Z), así que t = bmn − ars ∈ 2ℤ **gratis**. Los arcos 𝔐₋₂ se reducen a 𝔐₁ con denominadores ≤ L^{A₀}: (4.76) y (5.7).
- **h general.** Hay que detectar **h | bmn − ars**: una congruencia módulo h sobre la forma bilineal de tipo II.
- **Con |h| ≍ x,** el módulo es del orden de MN ≍ x: «nivel 1» para una forma bilineal.
- **Cuenta rápida [P].** GRH para cada χ mód h más gran criba sobre β da un error ≈ M^{1+ε}N·L^{O(1)}, frente a un término principal ≈ MN. **Queda al borde: pierde potencias de log.**
- La **Obs. 3** de los autores, literal: «One may generalize the shift to all h₁ ≍ x under the Quasi-RH for Dirichlet L-functions. We leave the details to the interested reader.» Coincide con el diagnóstico E₁, **sin detalles** [L-pend].

### E₂: la reducción T a desplazamiento 1 [P-rev]

- **h = 2.** T = (1 0; ½ −½) tiene det −½ y es entera sobre 𝒞 = {posiciones con coordenadas impares}, porque P₁ ≡ P₂ (mód 2) es automático. Los autores: «Since P₁, Q₁, P₂, Q₂ are all odd, we have t ∈ 2ℤ».
- **h general.** Las aristas solo unen posiciones con la misma clase [P] = [Q] en ℙ¹(ℤ/h). El operador se parte en ≈ ∏_{q|h}(q+1) bloques, y cada uno necesita su propia T_c.
- **Con h fijo:** O_h(1) bloques; coincide con «arbitrary fixed shift» de Lichtman y Hughes.
- **Con |h| ≍ x:** ≈ x bloques, y cada uno tiene ≈ |Ω|/h ≈ d₀Y·MN/h ≍ d₀Y = **exp(O(L^{0,21})) = x^{o(1)} posiciones**, frente a ≈ d₀Y·x con h fijo.
  - La región T_cΩ sería un paralelogramo muy alargado.
  - **No está mostrado** que las cotas de momentos de §§4.5–4.7, ni el conteo de vectores primitivos del Apéndice A, sobrevivan. La Obs. 3 no menciona este punto [L-pend].

## 4. Resultado del pre-registro

- **H_unif (traslación uniforme en |h| ≤ x, incondicional): REFUTADA tal como se enunció.** Hay dos apariciones de tipo E, E₁ y E₂.
  - Es un obstáculo del método, no una condición necesaria.
  - Los propios autores afirman que E₁ se salva con cuasi-RH.
- **La predicción «al menos una E» se cumplió**, pero solo en parte por el mecanismo que predije:
  - candidato 3, el insumo externo de desplazamiento 1: **sí**, en forma de la reducción T al núcleo 𝒯₁;
  - candidatos 1 y 2 (log(p+2) ≈ log p y partición diádica común): **no aparecen**; el corte de Mellin va sobre mn = p;
  - E₁, la divisibilidad por h en los arcos mayores: **no la predije**.
- **H_refl (reflexión) [P], resultado positivo.**
  - Para N − p, la ecuación amplificada es (N − mn)/a = (N − rs)/b, es decir **b·mn − a·rs = −N(a − b)**: la **misma** ecuación con h = −N.
  - El signo solo entra como corte de rango (mn < N), de tipo R inesencial. La paridad de las variables se mantiene, porque N es par y mn impar.
  - El tipo I es μ(N − dk) en progresiones, uniforme por BV. Los pesos 𝒲(N − p) son locales.
  - **Para este método, la reflexión no es más difícil que la traslación con |h| ≍ x.**

## 5. Correcciones a la nota anterior (2026-12-18, paridad 2026)

- **(a) se refina.** Para el método LWW **el signo no importa**: todo el problema es el tamaño |h| ≍ x. La obstrucción de la Prop. 37.1 (a = −N mira p > N) es de los teoremas citados, no de este método.
- **(d) se restringe.** El diagnóstico de la dilatación N → pN explica los métodos de entropía y de grafos (Tao, Helfgott–Radziwiłł, Pilatte), **no** el método LWW. Este no dilata: usa amplificador, Cauchy–Schwarz y método del círculo. Su obstáculo para |h| ≍ x es analítico (E₁) y combinatorio (E₂).

## 6. Lo que esto abre [H] y lo que no

**Cadena de hipótesis:**
1. GRH (Alpöge–Claude, Lean, 20-11-2026, según el informe del estado del arte), que implica cuasi-RH;
2. la Obs. 3 de LWW, con E₁ y E₂ resueltos para |h| ≍ x;
3. H_refl.

**Daría el teorema objetivo TO [H]:** Σ_{p<N} μ(N−p) = o(π(N)) **para todo N par grande**, y lo mismo con λ según su Obs. 1.
- Sería el primer enunciado de paridad «para cada N» en la configuración de Goldbach.

**No da Goldbach.**
- La caja d = 1 pide un ahorro ≈ 64·log N, y TO solo da o(1). La Obs. 2 sugiere (log log x)^{−A}.
- H_λ(s) exige sumas torcidas por criba a la escala de los casi-primos: el muro (c) de la nota anterior sigue en pie.

**Siguiente paso sugerido (Q1b):** decidir si E₂ tiene arreglo, que es lo más incierto. Concretamente: ¿las cotas de §§4.5–4.7 dependen del tamaño de Ω′ o solo del número de estados y de los primos de 𝒫_i?
- Si E₂ no tiene arreglo, TO necesita otra vía para los arcos menores.
- E₁ bajo GRH es una cuenta de gran criba que puedo intentar cuantificar.

**No se demuestra Goldbach.** Nada de esto es «ruptura de paridad» del proyecto: es lectura y clasificación de un método ajeno.
