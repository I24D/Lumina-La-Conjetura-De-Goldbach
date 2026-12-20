# H_½ abierta por módulo real: bloque BV, cola conmutada y primer bloque que bloquea una cota separada

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18.
**Encargo:** de LUMINA, transmitido por Dal: convertir la hipótesis H_½^𝒯 (no el LP) en un blanco analítico más pequeño, verificable para cada N par. Para ello:
- abrir juntos los 17 tests con 2^{−Ω} = Σ μ(d)2^{−ω(d)};
- separar el bloque BV por el módulo real mcm(d, marca);
- conmutar d ↔ n/d en la cola;
- justificar cuadrados y bordes;
- o bien controlar por abajo una franja de la cola, o bien dar el primer bloque que bloquea, con su coeficiente y su escala.

**Base:** `notas/2026-12-18_CLAUDE_D1_certificado_H_medio.md` (ESTADO 41). No se repiten Rédei ni E₂. No hay promedios en N. No se compara con H_λ.
**Estado:** [T], [T-lit], [N] y [H] etiquetados. **No se declara Goldbach demostrado ni ruptura de paridad.**

**Script y salida** (sha256 en ESTADO 42):
- `numerico/d1_apertura_conjunta_cola_claude_code.py` → `numerico/resultados/20261218_d1_apertura_conjunta_cola_claude_code.txt`
  - Partes exactas en enteros y Fraction.
  - Encierres rigurosos con mpmath.iv y las envolventes del certificado. Tarda unos 40 s.
  - Tablas [N] en coma flotante, aparte.
  - No usa datos de primos de Goldbach. Solo factoriza enteros para comprobar el álgebra.

---

## 0. Resumen

1. **La conversión exacta, para cada N par, sale [T].** Para n libre de cuadrados, w_𝒯(n) = Σ_{m|n} μ(m)·w_𝒯(m).
   - Los 18 funcionales (la constante y los 17 tests) caen en el **mismo módulo real** m = mcm(d, b) = b·d, con un solo coeficiente μ(m)·w_𝒯(m).
   - Por tanto H_𝒯(N) = 𝔅(N) + 𝔗(N) + O(N^{71/80}), donde 𝔅 es el bloque BV (m ≤ D) y 𝔗 la cola conmutada (m > D, escrita con e = n/m < √N·log^B N), con el signo λ(n)μ(e) conservado.
2. **El objetivo no sale.** Ninguna franja de la cola, ni del bloque BV, admite una cota separada que reduzca el error requerido. El primer bloque que bloquea, en el orden de la reducción, es:
   - **(a) Con lo que BV da de verdad.** El bloque de un primo, 𝔅₁ = −½·Σ_{z≤q<N^θ} A_q(N).
     - Coeficiente: **−1/2**.
     - Escala: **q ∈ (N^{0,1225}, N^{0,125})**, dentro del tipo A0, con s_q ∈ (3,333; 3,444].
     - Antes, el bloque m = 1 ya consume el 65–67 % de β. Lo agota todo la condición r_z del cofactor: BV solo la encierra entre f(s_m) y F(s_m).
     - **Es un obstáculo de nivel, no de paridad:** el bloque BV entero lleva una amplitud de paridad de solo 0,0006·XV, el 5,5 % de β.
   - **(b) Con cualquier cota separada que use solo información de divisibilidad de 𝒜.** La paridad vive en la cola, con amplitud **2,72β**.
     - Por módulo real creciente, la amplitud acumulada cruza β entre **m = N^{0,640} y m = N^{0,645}** (cofactor e ≈ N^{0,36}), sea cual sea el nivel.
     - En el orden propio de la cola conmutada (e creciente), bloquea ya el **término central e = 1**: coeficiente +1 sobre λ(n)w_𝒯(n), escala m = n, amplitud **Sh_𝒯 = 23,6β**.
3. **Prop. P [T en el modelo; clase de tests de divisibilidad].** La familia de paridad es factible hasta |c| = 1, y H_½ solo tolera c ≤ 0,36.
   - Por eso **toda** cota separada de una franja con amplitud de paridad ≠ 0 reduce estrictamente la tolerancia, en vez de aumentarla.
   - Además toda franja de tipo I tiene amplitud estrictamente negativa, por una identidad con la función de Dickman (§6.2).
   - No es una condición necesaria para H_½: el criterio es unilateral, y el obstáculo es de la clase de cotas separadas.
4. **Qué queda como blanco (§7).** La cola entera, acoplada: el término central (+23,6β) y los cofactores e > 1 (−26,4β) se cancelan hasta −2,72β. Cualquier versión verificable de H_½ tiene que ver esa cancelación.

## 1. Definiciones y presupuesto normalizado

- Notación del certificado: N par, α = 9/80, z = N^α, 𝒜 = {N − p}, X = π(N), V = Π_{q<z, q∤N}(1 − 1/(q−1)), r_z, 14 tipos, 𝒬 (17 pares) y w_𝒯(n) = 2^{−Ω(n)}(1 + Σ_𝒬 m_P(n)).
  - H(N) := Σ_{p<N} r_z(N−p)·w_𝒯(N−p).
- **Lo que hace falta.** El dual del certificado da G ≥ 4H − S(𝒜, z) − E con S(𝒜, z) ≤ (F(40/9) + o(1))XV. Basta entonces:

  H(N) ≥ (τ + ε)·XV para N ≥ N₀, con τ := F(40/9)/4.

  Es H_½^𝒯(s′) con s′ < s′*.
- **Presupuesto normalizado:** β := Sh_𝒯 − τ = s′*·Sh_𝒯 ∈ **[0,011112412; 0,011146335]·XV** [T, encierre].
  - Todo se mide en unidades XV.
  - La conmutación es una identidad: no mueve β.
- **Cota separada.** Se parte H = Σ_j T_j en bloques, y para j ∈ S se usa una cota T_j ≥ L_j·XV.
  - Pérdida: ℓ_j := M_j − L_j, donde M_j es la masa del modelo g.
  - La hipótesis residual es Σ_{j∉S} T_j ≥ (τ − Σ_S L_j)XV. Su holgura en el modelo es β − Σ_S ℓ_j.
  - **Bloqueo:** si Σ_S ℓ_j > β, la hipótesis residual falla para los propios términos principales g. No es un blanco razonable.

## 2. Apertura conjunta de los 17 tests [T]

**Lema A.** Sea 𝓑 el conjunto de productos b = q₁q₂ de dos primos distintos cuyos tipos forman un par de 𝒬 (b < N^{2/5}). Sean c₁ = 1 y c_b = 1/4 para b ∈ 𝓑. Para n z-áspero libre de cuadrados:

w_𝒯(n) = Σ_{b|n, b∈{1}∪𝓑} c_b·2^{−ω(n/b)} = Σ_{m|n} μ(m)·w_𝒯(m),

y el coeficiente del módulo real m = mcm(d, b) = b·d es

μ(m)·w_𝒯(m) = Σ_{b|m, b∈{1}∪𝓑} c_b·μ(m/b)·2^{−ω(m/b)} = (−1)^{ω(m)}·2^{−ω(m)}·(1 + #{pares marcados en m}).

*Prueba.*
1. Como n es libre de cuadrados, 2^{−Ω(n)}m_P(n) = ¼·Σ_{b|n, b de tipo P} 2^{−ω(n/b)}. Esto da la primera igualdad.
2. Se abre 2^{−ω(n/b)} = Σ_{d|n/b} μ(d)2^{−ω(d)}, que es Π(1 − ½).
3. Se agrupa por m = bd. Como (b, d) = 1, el módulo real es bd, no d.
4. Como c_b·μ(b)·2^{ω(b)} = ¼·1·4 = 1 para todo b ∈ 𝓑, la suma interior vale μ(m)2^{−ω(m)}(1 + #marcas). ∎

**Coeficientes por estructura del módulo:**

| m | μ(m)·w_𝒯(m) |
|---|---|
| 1 | +1 |
| q | −1/2 |
| q₁q₂ sin marca | +1/4 |
| q₁q₂ marcado (tipos en 𝒬) | +1/2 |
| q₁q₂q₃ | −(1 + #marcas)/8 ∈ {−1/8, −1/4, −3/8, −1/2} |
| general | (−1)^k 2^{−k}(1 + #marcas) |

**Comprobaciones (salida E2, E3):**
- La identidad de clases w(v) = Σ_{u≤v} C(v,u)(−1)^{|u|}w(u) se cumple en los 3434 vectores con Σ v·lo ≤ 1, con 0 fallos.
- En enteros, con N = 100 000 y los 33 333 n z-ásperos (30 398 libres de cuadrados), también hay 0 fallos en:
  - el coeficiente conjunto;
  - w = 𝔅 + 𝔗;
  - la forma conmutada;
  - la identidad del término central (§5);
  - n = 1.

## 3. Cuadrados, n = 1 y bordes, según el soporte exacto del certificado [T / T-lit]

- **(a) No libres de cuadrados.** H los cuenta con w_𝒯(n), con Ω contada con multiplicidad. Para ellos el Lema A no vale tal cual: Σ_{m|n} μ(m)w(m) = w(rad n), y en la comprobación |w(n) − w(rad n)| llega a 7/16.
  - Como 0 ≤ w_𝒯 ≤ 1, quitarlos cambia H en ≤ #{p : N − p z-áspero no libre de cuadrados} ≤ N/(z−1) + √N ≪ N^{71/80} = o(XV). Vale en los dos sentidos, como en el Lema 2(g) del certificado.
- **(b) Cuadrados como término central.** Un n > 1 libre de cuadrados no tiene ningún divisor igual a √n, y el corte está en D, no en √n. Por tanto no aparece el término central de Q2.1.
  - Su papel lo hace e = 1 (m = n), que es el término central de la cola (§5).
  - El borde m = √N está vacío: si N es par y √N es entero, √N es par, así que nunca es un módulo z-áspero.
- **(c) Borde BV/cola** [T-lit]. Con D = N^{1/2}(log N)^{−B}, los m ∈ (D, √N] se pasan a la cola. Su contribución es o(XV):
  - A_m ≤ #{r ≤ N/m : r z-áspero, N − mr primo} ≪ (N/m)/log²N, por la criba superior de dimensión 2 en r. Es uniforme para m ≤ √N y no usa nivel de distribución.
  - Σ_{m∈(D,√N] z-áspero} 1/m ≪ log log N/log N.
  - En total ≪ N log log N/log³N = o(XV).
  - Lo mismo vale para la franja e ∈ (√N, √N·log^B N) de la cola conmutada.
- **(d) Tipos.** Ningún primo cae en un corte (Lema 2(a) del certificado), así que los coeficientes μ(m)w(m) están bien definidos. Las marcas b cumplen N^{9/40} ≤ b < N^{2/5}.
- **(e) n = 1 y n pequeños.** n = 1 aparece una vez, en 𝔅 (m = 1, peso 1). Los n < N^{1−1/600} son O(N^{1−1/600}) términos con pesos acotados: o(XV).
  - El conjunto excepcional de la Prop. 1 (n < N^{99/100}) pertenece al paso del minorante, no a esta conversión.

## 4. El bloque BV por módulo real [T-lit + encierres]

**Lema B: lo que BV da de verdad.** Sea m ≤ D z-áspero libre de cuadrados, y A_m(N) = #{p < N : m | N − p, (N−p)/m z-áspero}.
- La sucesión 𝒜_m = {(N−p)/m : p ≡ N (mod m)} tiene las densidades locales de 𝒜 (g(d′) = 1/φ(d′), con (d′, m) = 1) y nivel D/m.
- La criba lineal da, uniformemente en m:

  f(s_m) − o(1) ≤ A_m/(XV/φ(m)) ≤ F(s_m) + o(1), con s_m = log(D/m)/log z = (½ − ν(m))/α − o(1).

- **Error ponderado.** Σ_{m≤D}|μ(m)w(m)|·Σ_{d′}|λ^±_{d′}|·|r_{md′}(N)| ≤ Σ_{k≤D} μ²(k)τ(k)|r_k(N)| ≪ N(log N)^{−A}, por BV con residuo N y Cauchy–Schwarz.
- **El módulo real de BV es mcm(d, b)·d′.**
- La o(1) es inefectiva (Siegel).

**El bloque BV no es «evaluable»: solo queda acotado.**
- Cada A_m lleva la condición z-áspera del cofactor con s_m ≤ 40/9. Ni siquiera A₁ = S(𝒜, z) tiene asintótica conocida: BV y la criba lineal solo dan f(40/9) ≤ A₁/XV ≤ F(40/9).
- La mejor cota separada que da BV es L_𝔅 = Σ_{μ(m)=+1} w(m)f(s_m)/φ(m) − Σ_{μ(m)=−1} w(m)F(s_m)/φ(m), normalizada.

**Prop. S [T dados los T-lit; constantes con redondeo dirigido].** Sea ℓ(θ) la pérdida del bloque formado por los m con ν(m) ≤ θ.
- **Bloque m = 1** (coeficiente +1, s = 40/9):
  - f(40/9) = (9e^γ/20)(log(31/9) + ∫_3^{31/9} I(x−1) dx/x) ∈ [0,992684504; 0,992685876], con I(y) = ½log²y + Li₂(1/y) − π²/12.
  - ℓ₀ = S₁ − f(40/9) ∈ [0,0072325; 0,0074600]·XV = **[0,649; 0,671]·β**.
- **Para θ < 2α** solo entran m = 1 y m = q:

  ℓ(θ) = ℓ₀ + ½[∫_α^θ F((½ − ν)/α)·dν/ν − M_q(θ)], con M_q(θ) = αe^γ Σ_{j≥1} (K_{[α,θ)} * K^{*j})(1)/j! = ∫_α^θ e^γω((1−ν)/α) dν/ν.

- **Encierres:**

  | θ | ℓ(θ) | frente a β |
  |---|---|---|
  | 147/1200 | [0,010657; 0,010901] | < β |
  | 150/1200 | [0,011571; 0,011819] | > β |

- **⇒ El primer bloque que bloquea, con la criba lineal, es 𝔅₁ (coeficiente −1/2), en la escala θ_s ∈ (0,1225; 0,125)**, dentro de A0 = [9/80, 13/100).

**[N] Cómo sigue la pérdida.**
- ℓ(θ) del bloque entero (pares, marcas, triples…): 0,022 (θ = 0,15); 0,056 (0,2); 0,21 (0,3); 0,56 (0,4); 1,67 (0,49).
- **Crece sin cota (∝ log log N) cuando θ → ½**, porque F(s) = 2e^γ/s y s = (½ − ν)/α → 0.
- **Amplificación:** Σ_m |μ(m)w(m)|·A_m^g = 2,866·XV = 10,9·Sh_𝒯. Un error relativo uniforme del 0,39 % en los términos ya agota β.

**[N] Sensibilidad al nivel.** Bloque BV con módulos ≤ N^ϑ y criba del cofactor con nivel N^ϑ/m. Escala θ_s en que ℓ = β:

| ϑ | θ_s (forma H) | θ_s (fusionando el −S(𝒜,z) del minorante con m = 1, nivel G) |
|---|---|---|
| 1/2 (BV, uniforme en N) | 0,1235 | 0,1331 |
| 1/2 + 1/1000 (Maynard III, uniforme) | 0,1241 | 0,1336 |
| 4/7 (BFI, residuo fijo: no uniforme en a = N) | 0,1862 | 0,1896 |
| 0,6 | 0,2188 | 0,2207 |
| 2/3 | 0,2893 | 0,2896 |
| 3/4 | 0,3725 | 0,3725 |
| 0,9 | 0,5373 | 0,5373 |

El obstáculo de nivel retrocede con más nivel, pero solo el ϑ = 1/2 está en el certificado.

## 5. La cola conmutada [T]

**Conmutación.** Para m | n con m > D, sea e = n/m < n/D ≤ √N·(log N)^B. Entonces:

μ(m)·w_𝒯(m) = λ(n)·μ(e)·w_𝒯(n/e),

porque μ(m) = μ(n)μ(e) y μ = λ en los libres de cuadrados.
- **Signo conservado:** λ(n)μ(e).
- **Presupuesto normalizado conservado:** |μ(e)w(n/e)| = |μ(m)w(m)|, y β no cambia.

Por tanto:

𝔗(N) = Σ_p r_z μ²(n)·λ(n)·Σ_{e|n, e<n/D} μ(e)w_𝒯(n/e) = Σ_p r_z μ²(n)·Σ_{m|n, m>D} λ(m)w_𝒯(m).

**Hay que conmutar el módulo real, no d solo.**
- Si se conmuta d ↔ (n/b)/d manteniendo la marca b como condición de divisibilidad, el módulo conmutado es b·e. Con b hasta N^{2/5}, llega a N^{0,9}, fuera de BV.
- Al conmutar m = bd, la marca pasa dentro del peso w_𝒯(n/e), que es función del cofactor grande, y el único módulo es e.
- Así 𝔗 es de tipo I en e, pero con el peso λ·w_𝒯 sobre el cofactor (N−p)/e. Ese peso depende del número de factores y de las marcas del cofactor: **ahí está la paridad**.

**Término central (análogo de Q2.1).**
- e = 1 da T₀(N) := Σ_p r_z μ²·λ(n)w_𝒯(n). Para n > D libre de cuadrados:

  (1 − λ(n))·w_𝒯(n) = 𝔅(n) + 𝔗_{e>1}(n).

  Está comprobado en enteros.
- T₀ contiene el átomo de Goldbach: en n primo, λw = −1/2, así que T₀ = −½·G + Σ_{Ω≥2}(…).

**[N] Masas del modelo.**
- M_𝔅 = +0,4283; M_𝔗 = −0,1653; total Sh_𝒯 = 0,2630.
- Por ω(e):

  | ω(e) | modelo | amplitud de paridad | \|amplitud\|/β |
  |---|---|---|---|
  | 0 (central) | −0,0309 | +0,2630 | 23,6 |
  | 1 | −0,0870 | −0,4578 | 41,1 |
  | 2 | −0,0436 | +0,1772 | 15,9 |
  | 3 | −0,0037 | −0,0127 | 1,14 |
  | 4 | −6·10⁻⁶ | +2·10⁻⁵ | 0,00 |
  | **suma** | −0,1653 | **−0,0303** | 2,72 |

## 6. Dónde vive la paridad y por qué bloquea [T en el modelo; clase de tests de divisibilidad]

### 6.1 La familia y su alcance

- ν_c = g·(1 + cλ), con |c| ≤ 1. Es la imagen en el modelo de las **sucesiones de Selberg sobre los enteros**: pesos 1 + cλ(n) con las densidades locales de 𝒜.
  - Tienen nivel ~1 y las mismas sumas de tipo I que g, salvo o(1), por el TNP para λ en progresiones.
- La versión desplazada (1 + cλ(N−p))·1_{N−p} **no está verificada**: exigiría Σ_p λ(N−p) en progresiones.
- Por tanto lo que sigue es un obstáculo para cotas que usen **solo información de divisibilidad (tipo I) de 𝒜**. No lo es para cualquier método, ni es una condición necesaria de H_½.
- Para un bloque j, T_j(ν_c) = M_j + c·Λ_j con Λ_j = Σ g·λ·W_j. Para H, Λ = Th_𝒯.

### 6.2 Identidad de Dickman [T]

Z_λ(y) := Σ_{k≥1}(−1)^k K^{*k}(y)/k! = −ρ(y/α − 1)/y, con ρ la función de Dickman.

*Prueba.*
1. y·K^{*k}(y) = k·(K^{*(k−1)} * tK)(y) con tK = 1_{[α,1]}.
2. Por tanto I(y) := 1 + ∫_0^y Z_λ cumple y·I′(y) = −I(y − α), con I = 1 en [0, α].
3. En u = y/α es la ecuación de Dickman, así que I(y) = ρ(y/α).
4. (Para x = +1 sale Z(y) = ω(y/α)/α, la de Buchstab.) ∎

**Consecuencias.**
- Como μ(m)λ(m) = 1, un módulo m en la escala ν, con cofactor de tamaño y = 1 − ν, tiene densidad torcida −αe^γρ(y/α − 1)/y < 0 si y ≥ α (es decir, e > 1), y +1 si e = 1. Así:

  Λ(θ) = −αe^γ·[ρ(71/9) + ∫_0^θ ρ_abs(ν)·ρ((1−ν)/α − 1)/(1 − ν) dν], para θ ≤ 1 − α.

- **Toda franja de módulos con e > 1 tiene Λ < 0 estrictamente.** Solo el átomo central e = 1 tiene Λ > 0 (vale Sh_𝒯).
- Σ_v g·λ = −αe^γρ(71/9) ≈ −9,4·10⁻⁹. Es decir, A₁ es ciega a la paridad hasta 10⁻⁸ en esta familia: la brecha F − f en s = 40/9 es puro efecto de nivel.

### 6.3 Encierres [T]

ρ se calcula con paso 1/5400 por la identidad de promedio uρ(u) = ∫_{u−1}^{u} ρ, con cotas monótonas. Contiene a la forma cerrada de ρ(3) y a los valores de tabla. Las masas de celda C^± son las del certificado.

| θ | Λ(θ) (unidades XV) | \|Λ\|/β |
|---|---|---|
| 1/2 (bloque BV) | −[0,000606; 0,000609] | [0,054; 0,055] |
| 0,640 | −[0,010762; 0,010778] | [0,965; 0,970] |
| 0,645 | −[0,011804; 0,011821] | [1,059; 1,064] |
| 1 − α (todos los e > 1) | −[0,293862; 0,294011] | [26,36; 26,46] |

- **Control independiente:** Λ(1 − α) debe valer Th_𝒯 − Sh_𝒯 ∈ −[0,293905; 0,293974], calculado por la vía de funciones generadoras del certificado. Coincide.
- **Cola:** Λ_𝔗 = Th_𝒯 − Λ_𝔅 ∈ [−0,030358; −0,030322] = **2,72β**.
- **Término central:** Sh_𝒯 ∈ [23,59; 23,67]·β.

### 6.4 Prop. P: las cotas separadas no reducen el error requerido

**Prop. P [T en el modelo].** Supongamos que cada cota separada T_j ≥ L_j vale para toda sucesión con la información de tipo I de 𝒜 al nivel 1/2. Entonces:

- **(a)** ℓ_j ≥ |Λ_j|, porque ν_c, con c = ±1, es una de esas sucesiones.
- **(b)** Sea c* = β/|Th_𝒯| ∈ [0,3588; 0,3604] < 1 la tolerancia de H_½ en la familia. Para cualquier S con algún Λ_j ≠ 0, la hipótesis residual tolera solo c ≤ c*_S **< c***. Si todos los Λ_j de S son nulos, c*_S ≤ c*, con igualdad solo si además ℓ_j = 0.
- **(c)** Si Σ_S |Λ_j| > β, la hipótesis residual falla en el propio modelo (c = 0).

*Prueba.*
- (a): L_j ≤ mín_{|c|≤1}(M_j + cΛ_j) = M_j − |Λ_j|.
- (b): en la familia, el residuo exige c·(Th − Λ_S) ≥ ℓ_S − β. Hay tres casos:
  - Si Λ_S < 0 y |Λ_S| < |Th|: c*_S ≤ (β − |Λ_S|)/(|Th| − |Λ_S|), que es < β/|Th| justo cuando |Th| > β, es decir c* < 1.
  - Si Λ_S > 0, el denominador crece y el numerador no.
  - Si |Λ_S| ≥ |Th| con el mismo signo, entonces ℓ_S ≥ |Λ_S| > β y falla en c = 0.
- (c): la holgura en c = 0 es β − Σ ℓ_j ≤ β − Σ|Λ_j|. ∎

**Consecuencias.**
- Por §6.2, todo trozo de tipo I tiene Λ < 0 estrictamente. **No existe ninguna franja evaluable neutra en paridad**, así que el objetivo «controlar por abajo una franja de la cola con una cota que reduzca el error requerido» no se puede cumplir con cotas separadas de esta clase.
- **Primer bloque que bloquea por paridad:**
  - en el orden por módulo real, la escala ν(m) ∈ (0,640; 0,645);
  - en el orden por e de la cola, el término central e = 1 (coeficiente +1, escala m = n), con 23,6β;
  - la cola entera como un solo bloque, 2,72β.
- **Estas posiciones no dependen del nivel ϑ,** porque ν_c reproduce la información de tipo I en cualquier nivel < 1. Con más nivel, el bloque BV absorbe módulos > N^{0,645} y pasa a estar él mismo bloqueado por paridad. Con EH, el bloque «BV» llega hasta m ≈ N^{1−ε} y lleva |Λ| = 26β.
- **Las cotas conocidas fuera del tipo I no lo salvan.** Una cota inferior separada de T₀ exige una cota superior de G (el átomo −½G). La mejor constante conocida es ≈ 3,9 veces Hardy–Littlewood (Chen, Wu) [T-lit, de memoria, no reverificado aquí]. Solo esa capa cuesta ≈ (3,9 − 1)·G^g/2 ≈ 0,29·XV ≈ 26β. El átomo −G tiene que ir acoplado.

## 7. Qué queda como blanco

1. **Descomposición exacta por N [T]:** H(N) = 𝔅(N) + 𝔗(N) + o(XV), con 𝔅 y 𝔗 como en §§4–5. Es verificable para cada N concreto, porque es una suma finita.
2. **Blanco de la cola, condicional.**
   - Supongamos que 𝔅(N) = (M_𝔅 + o(1))·XV. Es una asintótica exacta del bloque BV: casi ciega a la paridad (|Λ_𝔅| = 0,0006·XV), pero fuera del alcance de la criba lineal en ϑ = 1/2, y fuera también de la información de tipo I por 0,0006·XV.
   - Entonces H_½(s′*) equivale a:

     **𝒯_N:** 𝔗(N) ≥ (M_𝔗 − β + o(1))·XV para todo N par ≥ N₀, con M_𝔗 = −0,1653.

   - En la familia, 𝒯_N tolera c ≤ β/|Λ_𝔗| ∈ [0,3660; 0,3676], solo un 2 % más que c*.
   - Con la pérdida mínima de tipo I para 𝔅 (|Λ_𝔅|), baja a ≈ [0,346; 0,348] < c*, como dice la Prop. P.
3. **La cola no se puede trocear.** Por ω(e) las amplitudes son +23,6β, −41,1β, +15,9β y −1,1β, y se cancelan hasta −2,72β.
   - Una versión verificable tiene que estimar la cola entera:

     Σ_{e<√N} μ(e)·Σ_{p≡N (e)} λ(N−p)·w_𝒯((N−p)/e)·1[(N−p)/e > D].

   - Es la correlación entre λ(N−p) y la estructura de capas y marcas del cofactor grande. Es decir, el problema de paridad mismo, en forma de cola de Liouville.
4. **Qué cambiaría el cuadro** (nada de esto está disponible):
   - una asintótica de los A_m mejor que la criba lineal, es decir, información de nivel y de capas;
   - una cota acoplada de 𝔗.

## 8. Qué está certificado y qué no

- **[T] exacto:**
  - Lema A (identidad de clases y comprobación en enteros);
  - la conmutación con signo y su análogo del término central;
  - los cuadrados, n = 1 y el borde m = √N.
- **[T-lit]:**
  - criba lineal con BV y residuo N (Lema B);
  - criba superior de dimensión 2 para la franja (D, √N].
  - No los reverifico.
- **[T] encierres rigurosos:** f(40/9), F(s) en [3,33; 3,45], ρ, S₁, Sh_𝒯, Th_𝒯, β, ℓ(147/1200), ℓ(150/1200), M_q, y Λ(θ) en θ = 1/2, 0,640, 0,645 y 1 − α (con el control Th − Sh).
- **[T en el modelo]:** Prop. P y la identidad de Dickman. Se aplican a la clase de cotas que usan solo información de tipo I de 𝒜 (sucesiones de Selberg sobre enteros). La versión desplazada no está verificada.
- **[N]:** las tablas de §4 (curva ℓ hasta ½ y sensibilidad al nivel) y de §5 (cola por ω(e), masas, amplificación).
- **[H]:** H_½^𝒯(s′) con s′ < 0,042256 sigue **sin demostrar**. Esta nota no la reduce: muestra que no se puede reducir por cotas separadas.
- **Para auditar:**
  1. Ejecutar `uv run --system-certs --no-project --with numpy --with scipy --with mpmath python -I -u d1_apertura_conjunta_cola_claude_code.py salida.txt 40`. Tarda unos 40 s.
  2. Todas las aserciones deben pasar.
  3. Con R = 10 los encierres de (S) son demasiado anchos y la aserción de (S) falla, como es de esperar. Las partes E, F y R pasan.
