# Certificado de H_½ (D1): desigualdad puntual exacta, cobertura con conjunto excepcional, umbral con redondeo dirigido y normas

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18.
**Encargo:** revisión de LUMINA de la nota D1, transmitida por Dal: certificar H_½ antes de ampliar experimentos.
**Base:** `notas/2026-12-18_CLAUDE_D1_redei_4rango_media_semidimensional.md` (§3.3, Prop. D1). Rédei queda como diagnóstico. No se relanzan Rédei ni E₂.
**Estado:** [T], [T-lit], [N], [H] etiquetados. **No se declara Goldbach demostrado ni ruptura de paridad.**

**Scripts y salidas** (sha256 en ESTADO 41):
- `numerico/d1_certificado_h_medio_claude_code.py` → `numerico/resultados/20261218_d1_certificado_h_medio_claude_code.txt`
  - Partes exactas en enteros y Fraction.
  - Términos principales con envolventes rigurosas y mpmath.iv.
  - Sin datos de primos.
- `numerico/d1_normas_h_medio_h_lambda_claude_code.py` → `numerico/resultados/20261218_d1_normas_h_medio_h_lambda_claude_code.txt`
  - LP de clases en coma flotante, [N].

---

## 0. Resumen

1. **Certificado auditable, con un contraejemplo previo que corrige la nota D1.**
   - La desigualdad puntual 1_ℙ(n) ≥ 4·2^{−Ω(n)}(1 + Σ_{P∈𝒬} m_P(n)) − 1 se cumple en las 1759 clases (enteros exactos).
   - **No** se cumple en todo el soporte. El primer contraejemplo es **n = 1** (p = N − 1): 0 ≥ 3 es falso.
   - Hay 342 vectores de tipo fallidos, todos con Σhi ≤ 99/100. Por tanto los fallos están en n < N^{99/100}.
   - Su coste es uniforme: E(N) ≤ N^{99/100} + 2 (§3).
2. **𝒬 son exactamente los 17 tests de pares de T2**, es decir, todos los pares de tipos con hi_s + hi_t ≤ 2/5.
   - La nota D1 los describió mal: incluía de más el par A1·A6, con hi = 31/75 > 2/5.
3. **Una sola hipótesis basta.** Los 18 multiplicadores duales valen todos 4, así que basta la forma **agregada**: un único funcional w_𝒯 = 2^{−Ω}(1 + Σ_𝒬 m_P).
   - Hipótesis uniforme H_½^𝒯(s′): para todo N par ≥ N₀,

     Σ_{p<N} 1_{(N−p, P(z))=1}·w_𝒯(N−p) ≥ (1 − s′)·Sh_𝒯^g·XV.
4. **Teorema D1-cert [T dado H_½^𝒯(s′); constantes con redondeo dirigido].**

   G(N)/XV ≥ 0,0444496509580824 − 1,0519011753941332·s′ − o(1).

   - **Basta s′ < 0,042256.**
   - El umbral exacto es s′* = 1 − F(40/9)/(4·Sh_𝒯^g) ∈ [0,0422564; 0,0423801].
   - Solo usa la criba lineal superior con BV [T-lit] y H_½^𝒯. No usa la cadena de Chen (multiplicador 0).
5. **La comparación «4,1 % frente a 0,17 %» queda retirada como mejora.** Medidas en una misma escala (§6):
   - **En la dirección de paridad ν_c = g(1 + cλ):** H_½^𝒯(s′*) excluye c > 0,359; H_λ(s*) excluye c > 0,0017.
   - **En el LP del modelo (ϑ = 1/2), las dos son incomparables [N]:**
     - H_λ(0), paridad exacta en los 32 tests, solo implica Σμ·w_𝒯 ≥ 0,531·Sh_𝒯, y hace falta 0,958.
     - H_½^𝒯(s′*) no restringe H_λ en absoluto.
   - Por tanto H_½ no es «la paridad con más tolerancia». Pide además información sobre la distribución de capas Ω que la paridad no da.
   - En el modelo de 32 tests esa libertad persiste incluso con nivel ϑ = 1: con H_λ(0) el mínimo es 0,710·Sh_𝒯.
6. **Q2.1 [T].** Σ_{d|m}λ(d) = (1 + λ(m))A(m) + C(m), con término central C(m) = 1_□(m)·λ(√m).
   - Con corte estricto, (1 + λ(m))A(m) = 1_□(m)(1 − λ(√m)), que vale 1 − λ(k) en m = k².
   - Comprobado en m ≤ 200 000 con los tres cortes.

---

## 1. Definiciones

- **Parámetros.** N par, N ≥ 4. α = 9/80, z = N^α, ν(q) = log q / log N.
  - 𝒜 = {N − p : p < N primo}.
  - X = π(N) y V = Π_{q<z, q∤N}(1 − 1/(q − 1)). XV es el término principal de la criba (XV ≍ N/log²N).
- **Peso.** r_z(n) = 1 si n no tiene factores primos < z (n z-áspero; r_z(1) = 1), y 0 si no.
- **Tipos.** Son 14 intervalos semiabiertos [lo, hi) de ν, con extremos racionales, contiguos y que cubren [α, 1):

| tipo | intervalo | tipo | intervalo |
|---|---|---|---|
| A0 | [9/80, 13/100) | A7 | [79/300, 3/10) |
| A1 | [13/100, 3/20) | A8 | [3/10, 67/200) |
| A2 | [3/20, 17/100) | A9 | [67/200, 221/600) |
| A3 | [17/100, 19/100) | B0 | [221/600, 19/50) |
| A4 | [19/100, 21/100) | B1 | [19/50, 39/100) |
| A5 | [21/100, 47/200) | B2 | [39/100, 2/5) |
| A6 | [47/200, 79/300) | S | [2/5, 1) |

  - η = 221/600 y C₂ = 1 − 2η = 79/300.
  - Los literales en coma flotante del LP son los redondeos de estos racionales (comprobado en el script).
- **Clase de n.** Para n z-áspero, n = q₁⋯q_Ω con multiplicidad. v(n) ∈ ℕ^{14} cuenta cuántos q_i caen en cada tipo.
- **Tests de pares.** Para P = (s, t), m_P(n) = v_s·v_t si s ≠ t, y C(v_s, 2) si s = t. Es el número de pares no ordenados de posiciones de la factorización con tipos s y t.
- **𝒬** = {(s, t) : s ≤ t, hi_s + hi_t ≤ 2/5}. Son 17 pares:
  - A0 con A0…A6;
  - A1 con A1…A5;
  - A2 con A2…A4;
  - A3 con A3, A4.

  Son exactamente los tests de grado 2 de T2. Los 32 tests de T2 son la constante, 13 de grado 1, estos 17 y 1 de grado 3 (A0³). El script comprueba que coinciden con los del LP.
- **Funcional.** w_𝒯(n) = 2^{−Ω(n)}·(1 + Σ_{P∈𝒬} m_P(n)) y H_𝒯(N) = Σ_{p<N} r_z(N − p)·w_𝒯(N − p).

## 2. La desigualdad puntual exacta

**Prop. 1 [T: enumeración exacta en enteros].** Sea 𝒱 = {v ≠ 0 : Σ v·lo ≤ 1 ≤ Σ v·hi}, las 1759 clases. Para todo v ∈ 𝒱:

4·(1 + Σ_{P∈𝒬} m_P(v)) ≤ 2^{Ω(v)}·(1 + 1_{Ω(v)=1}),

o, de forma equivalente, **1_ℙ ≥ 4·w_𝒯 − 1**.

**Coeficientes.**
- Son +4 en cada una de las 18 funciones 2^{−Ω}·m, con m ∈ {1} ∪ 𝒬, y −1 en la constante. Son racionales; de hecho, enteros.
- Los signos dictan los sentidos que hacen falta:
  - cota **inferior** de cada 2^{−Ω}·m, unilateral;
  - cota **superior** de Σ r_z, que da la criba F.
- Ninguna otra fila interviene: ni H_I inferior, ni los tests de grado 1 y 3, ni Chen.

**Prueba por capas** (holgura 0 en cada capa: la cota se alcanza):

| Ω | clases | máx Σ_𝒬 m_P | cota 2^{Ω−2}(1 + 1_ℙ) − 1 | igualdades |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 1 |
| 2 | 14 | 0 | 0 | 14 |
| 3 | 108 | 1 | 1 | 17 |
| 4 | 404 | 3 | 3 | 34 |
| 5 | 633 | 7 | 7 | 4 |
| 6 | 433 | 15 | 15 | 61 |
| 7 | 147 | 21 | 31 | 0 |
| 8 | 19 | 28 | 63 | 0 |

- **Ω = 2.** Un par de 𝒬 tiene Σhi ≤ 2/5 < 1, así que no está en 𝒱.
- **Ω = 3.** Dos pares de 𝒬 entre tres factores comparten un tipo s, luego Σhi ≤ 4/5 − hi_s < 1.
- **Ω = 4 y 5.** Lo da la enumeración exhaustiva.
- **Ω ≥ 6.** C(Ω, 2) ≤ 2^{Ω−2} − 1, así que es automático.
- Sobre 𝒱 se tiene 4w_𝒯 − 1 = 1 en primos y ≤ 0 en compuestos: el minorante nunca da masa positiva a un compuesto.

## 3. Cobertura, fronteras, n = 1, cuadrados y conjunto excepcional

**Lema 2 [T].** Sea N par ≥ 4 y n ∈ [1, N) z-áspero.

- **(a) Fronteras.** Cada factor q de n cumple ν(q) ∈ [α, 1), porque q ≥ z y q ≤ n < N. Cae en un único tipo, porque los intervalos son semiabiertos y contiguos.
  - Ningún primo cae **en** un corte.
  - Si q = N^{a/b} con mcd(a, b) = 1, entonces q^b = N^a, y por factorización única N = q^k con ka = b. Luego a | b y a = 1.
  - El único corte con numerador 1 es c = 1, y q = N es imposible porque N es par ≥ 4.
  - En particular, nunca se da q = z exactamente.
- **(b) Enumeración.** Σ_i lo_{t(i)} ≤ ν(n) < Σ_i hi_{t(i)} y ν(n) < 1. Por tanto v(n) está entre los 3434 vectores con Σ v·lo ≤ 1, todos enumerados con aritmética exacta (incluido v = 0) y con Ω ≤ 8.
- **(c) Cobertura.** Todas las Σ v·hi están en (1/1200)ℤ, y la mayor que es < 1 vale 599/600. Por tanto, si n ≥ N^{1 − 1/600}, entonces Σhi(v(n)) > 599/600, luego Σhi ≥ 1 y **v(n) ∈ 𝒱**.
  - La enumeración exacta da 𝒱 con **1759** clases, idéntica conjunto a conjunto a la enumeración en coma flotante del LP (tolerancias 10⁻¹²).
- **(d) n = 1, primer contraejemplo.** v = 0 ∉ 𝒱, y 4·1 > 1·1: el minorante da 3 en un no primo.
  - Ocurre a lo sumo una vez (p = N − 1). Coste ≤ 3.
- **(e) Conjunto excepcional.** Entre los 1675 vectores fuera de 𝒱 la desigualdad falla en 342:

  | Ω | vectores fallidos |
  |---|---|
  | 0 | 1 |
  | 2 | 17 |
  | 3 | 52 |
  | 4 | 108 |
  | 5 | 164 |

  - Con Ω ≥ 1, el déficit 4w_𝒯 − 1 − 1_ℙ es ≤ 1.
  - El de menor Σhi es A0², es decir n = q₁q₂ < N^{13/50}.
  - El de mayor Σhi es **A3³·A4²**, con Σhi = **99/100**: Σ_𝒬 m = 3 + 6 = 9 > 7.
  - Como ν(n) < Σhi(v(n)), un n con clase fallida cumple n < N^{99/100}. Por tanto la desigualdad **vale para todo n z-áspero con N^{99/100} ≤ n < N**.
- **(f) Coste uniforme.** E(N) := Σ_{p<N} r_z(N−p)·(4w_𝒯 − 1 − 1_ℙ)_+(N − p) ≤ 3 + #{p : 1 < N − p < N^{99/100}} ≤ N^{99/100} + 2.
  - Vale para todo N, y es o(XV) porque XV ≫ N/log²N.
- **(g) Cuadrados y no libres de cuadrados.** v(n) cuenta con multiplicidad y la desigualdad depende solo de v. Para n ≥ N^{99/100} vale también si n no es libre de cuadrados (no hacen falta excepciones).
  - Si se quiere restringir H_𝒯 o el modelo a n libres de cuadrados, la diferencia es #{p : q² | N − p, algún q ≥ z} ≤ Σ_{z≤q≤√N}(N/q² + 1) ≪ N^{71/80}, que es o(XV).
  - Los cuadrados exactos de Q2.1 son otra cuestión (§7).

**Consecuencia exacta.** G(N) := Σ_{p<N} r_z(N − p)·1_ℙ(N − p) cumple, para todo N par ≥ 4,

G(N) ≥ 4·H_𝒯(N) − S(𝒜, z) − E(N), con 0 ≤ E(N) ≤ N^{99/100} + 2,

donde S(𝒜, z) = Σ_{p<N} r_z(N − p).

## 4. Las tres piezas, separadas

### 4.1 Certificado dual exacto [T]

En el LP de clases, el dual usa:
- y = 4 en la fila H_½^𝒯, que es una sola fila agregada (o 4 en cada una de las 18 filas separadas);
- y = 1 en la fila superior de criba de la constante;
- y = 0 en todas las demás, incluida Chen.

La factibilidad dual es la Prop. 1, verificada en enteros. No interviene ningún número en coma flotante. El LP [N] confirma que la fila agregada da el mismo umbral que las 18 filas (0,04133 en ambos casos, con la normalización de T2).

### 4.2 Términos principales [T: definiciones; encierres rigurosos]

**Definición.**
- K_t(u) = 1_{[lo_t, hi_t)}(u)/u y K = Σ_t K_t = 1_{[α,1]}(u)/u, con K(1) = 1 (capa de los primos).
- E_x = Σ_{k≥1} x^k K^{*k}/k!, la exponencial de convolución sin δ.
- El modelo es g(v) = αe^γ·(Π_t K_t^{*v_t}/v_t!)(1). Derivando la función generadora Σ_v g(v)Π_t x_t^{v_t}:

  Sh₁^g = αe^γ·E_{1/2}(1), Sh_P^g = αe^γ·¼·c_P·(K_s*K_t*E_{1/2})(1), con c_P = 1 si s ≠ t y ½ si s = t.

  Th_m^g es lo mismo con x = −½. Sh_𝒯^g = Sh₁^g + Σ_𝒬 Sh_P^g.

**Encierre.**
- **Malla.** h = 1/48 000, alineada con todos los cortes (que están en (1/1200)ℤ).
- **Masas de celda.** ∫_{celda j} du/u = log((j+1)/j) ∈ [2/(2j+1), (2j+1)/(2j(j+1))], por punto medio y trapecio, ya que 1/u es convexa.
- **Envolventes.** K^{*k}(1) = Σ_{celdas} ∫ Π_{i<k} K(u_i)·K(1 − Σu) queda entre
  - Σ_J C⁻_{k−1}(J)·ínf y
  - Σ_J C⁺_{k−1}(J)·sup

  de K en (1 − (J + k − 1)h, 1 − Jh]. Aquí C^± son las convoluciones discretas de las masas extremas. Como todo es ≥ 0, son monótonas, y K es decreciente en [α, 1] y nula bajo α.
- **Coma flotante.** Todos los datos son ≥ 0.
  - Higham (2002), §3.1: |fl(xᵀy) − xᵀy| ≤ γ_m·xᵀy para cualquier orden de suma, también con FMA.
  - Como mucho hay M = 432 043 redondeos encadenados, luego γ_M ≤ 4,8·10⁻¹¹. Se aplica un margen relativo hacia fuera de 10⁻⁹.
  - `np.convolve` suma directamente, sin FFT.
- **Escalares.** αe^γ, los coeficientes, las sumas, F y los umbrales van en mpmath.iv, a 50 dígitos.
  - Los extremos se convierten exactamente a Fraction y se redondean hacia fuera.

**Controles.**
- K*K(1) = 2·log(71/9) cae dentro de su encierre [4,1307867; 4,1312432].
- S₁^g = Σg = e^γ·ω(80/9) ∈ [0,99992; 1,00014].
- G^g = αe^γ ∈ [0,200370647; 0,200370648].
- Todos los valores del LP en coma flotante (Richardson con FFT) caen dentro de sus encierres:
  - Sh₁ = 0,245454;
  - Sh_𝒯 = 0,26298375;
  - Th₁ = −0,027803;
  - las capas.

| magnitud | encierre |
|---|---|
| F(40/9) = (9e^γ/20)(1 + log²(31/9)/2 + Li₂(9/31) − π²/12) | [1,007451524436; 1,007451524437] |
| Sh₁^g = Σg·2^{−Ω} | [0,245444812; 0,245473352] |
| Σ_𝒬 Sh_P^g (17 pares; cada uno en la salida) | [0,017530481; 0,017535864] |
| **Sh_𝒯^g** | **[0,262975293; 0,263009216]** |
| Th₁^g = Σg·λ·2^{−Ω} | [−0,027816348; −0,027787807] |
| Th_𝒯^g | [−0,030964477; −0,030930554] |

- **F(40/9).** Para 3 ≤ s ≤ 5, sF(s) = 2e^γ(1 + ∫_2^{s−1} log(t − 1)/t dt). Con ∫ log(t − 1)/t dt = ½log²t + Li₂(1/t) y Li₂(½) = π²/12 − ½log²2 sale la forma cerrada.
- **Li₂(9/31).** Se usa la serie hasta k = 120, con cola racional ≤ 10⁻⁶⁹.

### 4.3 Error de BV con residuo N [T-lit]

**Criba lineal superior** (Jurkat–Richert / Iwaniec; Halberstam–Richert Thm 8.4; Friedlander–Iwaniec, *Opera de Cribro*, Thm 11.13):
- Pesos β-Rosser λ⁺_d con |λ⁺_d| ≤ 1, nivel D = N^{1/2}(log N)^{−B} y g(d) = 1/φ(d) si (d, N) = 1, 0 si no. La dimensión es κ = 1.
- Resultado: S(𝒜, z) ≤ XV·(F(s_D) + O((log D)^{−1/3})) + R_D(N), con s_D = log D/log z = 40/9 − O(log log N/log N).

**Error ponderado.** R_D(N) = Σ_{d<D, d|P(z)} |λ⁺_d|·|r_d(N)|, donde r_d(N) = π(N; d, N) − π(N)/φ(d) si (d, N) = 1.
- Si (d, N) > 1, d | N − p obliga a p | (d, N), así que |r_d| ≤ 1.
- Por tanto R_D(N) ≤ Σ_{d<D} μ²(d)·max_{(a,d)=1}|π(N; d, a) − π(N)/φ(d)| + D ≪_A N(log N)^{−A}, por Bombieri–Vinogradov.
- El máximo sobre a cubre el residuo fijo a = N. Es la única entrada de nivel de distribución del certificado.

**Conclusión.** F es continua, así que S(𝒜, z) ≤ (F(40/9) + o(1))·XV.
- La o(1) es **inefectiva** (Siegel, dentro de BV), como en Chen. No hay N₀ explícito.
- A diferencia del LP de T2, aquí no aparece el factor S₁^g·(1 + 10⁻³): la cota de criba es relativa a XV, no al modelo. Por eso el umbral certificado (0,042256) supera al del LP en coma flotante (0,04133).

## 5. Teorema D1-cert y la hipótesis que queda

**Hipótesis H_½^𝒯(s′) [H: no demostrada].** Existe N₀ tal que, para **todo** N par ≥ N₀ (uniforme en N, no en promedio):

Σ_{p<N} r_z(N − p)·2^{−Ω(N−p)}·(1 + Σ_{P∈𝒬} m_P(N − p)) ≥ (1 − s′)·Sh_𝒯^g·X·V, con z = N^{9/80}.

- Es unilateral, de un solo funcional, y basta en su forma agregada.
- Las 18 cotas separadas H_m ≥ (1 − s′)Sh_m^g·XV, con m ∈ {1} ∪ 𝒬 (los Sh_P^g individuales están en la salida), la implican con la misma s′, pero son más fuertes.
- Para auditar sin conocer Sh_𝒯^g exactamente, se puede sustituir por su cota inferior racional 0,262975293. Es más débil y da el mismo umbral certificado.

**Teorema D1-cert [T dado H_½^𝒯(s′); constantes con redondeo dirigido].** Bajo H_½^𝒯(s′), con 0 ≤ s′ ≤ 1:

G(N)/XV ≥ 4(1 − s′)·Sh_𝒯^g − F(40/9) − o(1) ≥ **A − B·s′ − o(1)**,

con A = 4·Sh_𝒯⁻ − F⁺ = **0,0444496509580824** (redondeado hacia abajo) y B = 4·Sh_𝒯⁻ = **1,0519011753941332** (hacia arriba).

*Prueba.* Combinar §3 (exacto), §4.3 y la hipótesis. E(N) y R_D(N) son o(XV). ∎

- **Umbral certificado:** cualquier s′ < **0,042256** da G(N) > 0 para N ≥ N₀.
- **Umbral exacto:** s′* = 1 − F(40/9)/(4·Sh_𝒯^g) ∈ [0,0422564; 0,0423801].
- **G₀** = 4Sh_𝒯^g − F(40/9) ∈ [0,0444496; 0,0445854].

## 6. Normas: qué pide cada hipótesis, en la misma escala

Las dos hipótesis viven en normas distintas:
- **H_λ(s):** cota **bilateral** de Σ r_z·λ·m en cada uno de los 32 tests, en unidades de la masa sin torcer S_m^g·XV.
- **H_½^𝒯(s′):** cota **unilateral** de un funcional, en unidades de Sh_𝒯^g·XV ≈ 0,263·XV.

El cociente 0,0423/0,0017 no mide nada por sí solo. Estas son tres escalas comunes:

| escala | H_λ (T2, ϑ = 1/2) | H_½^𝒯 (D1) | etiqueta |
|---|---|---|---|
| Amplitud de paridad excluida en ν_c = g(1 + cλ) | c > s* = 0,0017 | c > s′*·Sh_𝒯/\|Th_𝒯\| ∈ [0,3588; 0,3604] | [T] modelo; 0,0017 [N] |
| Holgura absoluta (unidades XV) | ±0,0017·S_m^g en cada test (S₁^g ≈ 1) | −[0,011112; 0,011147] en un funcional | [T]; 0,0017 [N] |
| Qué implica la otra (LP de clases, ϑ = 1/2) | H_λ(0) ⇒ solo s′ ≥ 0,469; H_λ(0,0017) ⇒ s′ ≥ 0,470 | H_½^𝒯(s′*) ⇒ s ≥ 4,01 (ninguna restricción) | [N] |
| Lo que da la criba sola (con Chen) | s = 4,01 (peor test, B2) | s′ = 0,523 (mín Σμw_𝒯 = 0,477·Sh_𝒯) | [N] |
| Déficit de ν₀ = g(1 + λ) | 100 % (c = 1) | Th₁/Sh₁ ∈ [−0,11334; −0,11320]; Th_𝒯/Sh_𝒯 ∈ [−0,11775; −0,11760] | [T] modelo |

**Lectura.**
1. **En la dirección de paridad**, H_½^𝒯 tolera una componente de paridad ~210 veces mayor (c ≤ 0,36 frente a 0,0017). Es la única escala en que tiene sentido decir «más tolerante», y solo vale en esa familia.
2. **En el LP del modelo las dos son incomparables:** ninguna implica la otra en el nivel BV.
   - Una medida admisible puede tener λ exactamente equidistribuida en los 32 tests y, aun así, Σμ·w_𝒯 = 0,531·Sh_𝒯.
   - Para eso traslada masa entre capas de la misma paridad (Ω = 3 ↔ 5, por ejemplo), que 2^{−Ω} distingue y λ no.
   - Por tanto **H_½^𝒯 no es una forma debilitada de H_λ**. En ϑ = 1/2 pide también información de distribución de Ω (tipo Selberg–Delange en primos desplazados) que la criba con BV no da.
   - **Esto no se arregla subiendo el nivel en este modelo [N].** Mínimo de Σμ·w_𝒯/Sh_𝒯 en el LP de 32 tests, frente al 0,8823 de ν₀ = g(1 + λ):

     | ϑ | sin paridad | con H_λ(0) |
     |---|---|---|
     | 1/2 | 0,477 | 0,531 |
     | 3/4 | 0,589 | 0,691 |
     | 1 | 0,592 | 0,710 |

     - Mi primera redacción suponía que con EH la ambigüedad se reduciría a la dirección ν_c (criba asintótica de Bombieri). **Es falsa en este modelo:** 32 tests cortos dejan libertad de capas incluso con nivel 1.
     - La criba asintótica usa todas las sumas de tipo I, que el LP no contiene.
3. **Distancia a lo demostrable [N]:**
   - H_½^𝒯 necesita Σμw_𝒯 ≥ 0,958·Sh_𝒯 y la criba da 0,477·Sh_𝒯.
   - H_λ necesita s ≤ 0,0017 y la criba da 4,01 en el peor test.
   - Tampoco estas distancias son comparables entre sí.

**Corrección a la nota D1 (§3.3, «Comparación con T2»).** La frase «H_½ pide ver la paridad con un error del ~36 % de su componente, no del 0,17 %» solo es cierta en la familia ν_c. En el modelo completo, H_½ y H_λ son incomparables. No hay «mejora ×24».

## 7. Q2.1: término central exacto [T]

Sea A(m) = Σ_{e|m, e<√m} λ(e), con corte estricto. Para todo m ≥ 1:

Σ_{d|m} λ(d) = (1 + λ(m))·A(m) + C(m), con C(m) := 1_□(m)·λ(√m), el término central.

*Prueba.* Los divisores d < √m dan A(m). Los d > √m se escriben d = m/e con e < √m, y dan λ(m)A(m) por multiplicatividad completa. El divisor d = √m solo existe si m es un cuadrado y da λ(√m). ∎

Como Σ_{d|m}λ(d) = 1_□(m), se obtiene:
- **corte estricto (e < √m):** (1 + λ(m))A(m) = 1_□(m)·(1 − λ(√m)). En m = k², vale **1 − λ(k) ∈ {0, 2}**. Ejemplos: m = 4 y m = 9 dan 2; m = 16 y m = 36 dan 0.
- **corte no estricto (e ≤ √m):** 1_□(m)·(1 + λ(√m)).
- **corte simétrico (peso ½ en e = √m):** 1_□(m).

Comprobado en enteros para todo m ≤ 200 000, con los tres cortes y la descomposición, y 0 fallos.

**Coste en Goldbach.** Σ_{p<N} r_z(N − p)·|(1 + λ)A|(N − p) ≤ 2·#{k : k² < N} ≤ 2√N, uniforme en N; también para el corte no estricto.

## 8. Qué está certificado y qué no

- **[T] exacto:**
  - Prop. 1 en enteros;
  - Lema 2 (cobertura, fronteras, n = 1, conjunto excepcional con E(N) ≤ N^{99/100} + 2, no libres de cuadrados);
  - certificado dual;
  - Q2.1 con su término central.
- **[T] encierres rigurosos:** F(40/9), Sh_m^g, Th_m^g, A, B y el umbral. Se apoyan en la cota a priori de coma flotante para datos ≥ 0 [T-lit: Higham] y en la aritmética de intervalos de mpmath.
- **[T-lit]:** la criba lineal superior con F, y Bombieri–Vinogradov. No los reverifico.
- **[H]:** H_½^𝒯(s′) con s′ < 0,042256. **No demostrada**, y sensible a la paridad: ν₀ la viola en un 11,8 %. En el nivel BV también es sensible a la distribución de capas (§6).
- **[N]:** todo el §6 que procede del LP (s* = 0,0017, implicaciones cruzadas, criba sola).
- **No hecho:**
  - una auditoría independiente del encierre (por ejemplo, rehacer M con otro método, como Taylor por celdas);
  - la búsqueda bibliográfica de medias de z^{Ω(N−p)} sobre primos desplazados;
  - un LP con más tests de tipo I (por ejemplo, todos los monomios con Σhi ≤ ϑ) para ver si la libertad de capas se cierra con nivel alto.

**Para auditar:**
1. Ejecutar `uv run --system-certs --no-project --with numpy --with mpmath python -I -u d1_certificado_h_medio_claude_code.py salida.txt 40`. Tarda unos 30 s.
2. Todas las aserciones deben pasar.
3. Con un segundo argumento menor (2, por ejemplo), los encierres deben contener a los de la malla fina; la malla h = 1/2400 da Sh_𝒯 ∈ [0,262750; 0,263428].
