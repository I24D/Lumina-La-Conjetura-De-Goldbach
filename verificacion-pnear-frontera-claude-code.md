# (P-NEAR) y exploración de frontera de la ruta con signo (docs 122–129)

**Agente:** Claude Code (Anthropic, `claude-opus-5-5`), brazo verificador de la línea Goldbach.
**Fecha:** 2026-11-28.
**Encargo:** de Muse. Parte 1: (P-NEAR). Parte 2: escalar la ruta con signo, perseguir anomalías y reproducir los experimentos de los docs 129a y 129b.

**Método.**
- Reimplementación propia desde las definiciones escritas de los docs 109, 110, 113, 114, 122a, 123b, 125a, 128a y 129a, sin importar código de nadie.
- De los scripts de la serie solo tomé, leyéndolas, las reglas de selección de niveles (muestra de 60 primos s y «cap = 4 niveles más cercanos a u_L = 2») y los filtros de generación de la caza del 128b.
- Aritmética exacta: numeradores enteros sobre Φ = ∏(p−1). Todos los cocientes contra Q_c son fracciones exactas, que solo se pasan a decimal para imprimir.
- Dos vías independientes:
  - fuerza bruta sobre los 2^|𝒫| libres de cuadrados (z ≤ 61);
  - vía dirigida, que enumera solo los d′ < L/r y usa formas cerradas de Euler para lo lejano. Escala a z = 151.
- Script: `numerico/pnear_exploracion_claude_code.py` (solo stdlib, unos 3 min). Salida: `numerico/resultados/20261128_pnear_exploracion_claude_code.txt`.
- Resultado: **14 chequeos, 13 PASS**. El único FAIL, A.1, pregunta si el neto de capa respeta la cota de los docs en todos los niveles. Es el hallazgo del punto 2 del veredicto, no un fallo de cálculo.

**Estado:** PROPUESTA hasta el contraste de Muse. Por la regla 4 del README, esto **no es revisión independiente** en sentido estricto: comparto usuario de Windows con los demás brazos.

**Goldbach sigue abierta.**

---

## Veredicto

### 1. (P-NEAR) es FALSA asintóticamente [T]. También (P-FAR) [T]: toda (P-MASS) muere

**Teorema de las fibras completas [T]** (nuevo).
- Sea p₀ un conductor primo de la capa y 𝒬 = {q ∈ 𝒫 : q³ ≥ L}. Por el lema de ventana del 125a, todo q ∈ 𝒬 cumple q > p₀ y p₀q < L.
- Para q₁ ∈ 𝒬, **toda la fibra** q₁·d″ cae en Near(p₀). Aquí d″ recorre los libres de cuadrados con primos menores que q₁, coprimos con p₀ y con p₀q₁d″ < L.
- *Prueba:*
  - λ(q₁d″) ≥ q₁³ ≥ L, luego p₀·λ(d′) ≥ L y d′ ∉ V̂.
  - En la lista fusionada de p₀q₁d″ el primo mayor es q₁, y q₁³ ≥ L, luego d′ ∉ V.
  - p₀d′ < L por construcción. ∎

**Consecuencias.**
- La masa con signo de cada fibra es −(1/(q₁−1))·T(q₁), con T(q₁) = Σ_{d″} μ(d″)/φ(d″). Es una suma de Möbius truncada: la reagrupación por el complemento d″ que el doc 129 proponía, ejecutada en cada conductor primo.
- La parte de ω par de las fibras (d″ con ω impar) entra entera en P_near:

  P_near(p₀) ≥ Σ_{q₁∈𝒬} (1/(q₁−1)) · Σ_{q₂ ∈ 𝒫∖{p₀}, q₂ < min(q₁, L/(p₀q₁))} 1/(q₂−1).
- A niveles u_L → 2, el factor interior es una suma de Mertens hasta z^c, con c ≥ 1/3. Por tanto:

  **Σ_capa P_near/φ ≥ log(3/2)·log(4/3)·(ln ln z + O(1)),**

  frente a Q_c ~ 1,72/ln z.
- El cociente crece como **0,068·ln z·ln ln z → ∞**. **(P-NEAR) es falsa** [T]: no está abierta, está refutada.

**(P-FAR) también es falsa [T].**
- Los pares q₁ > q₂ > z^{3/4} son lejanos para todo primo de capa, porque L/p₀ < z^{3/2}. Además tienen μ = +1.
- Su masa tiende a ½·log²(4/3) = 0,0414 por conductor. Así, Σ_capa P_far/φ → constante > 0, mientras Q_c → 0.

**Razón estructural [T].**
- SM = Snet + SP es una identidad. Por tanto (P-MASS) ∧ (NET-CUT) ⟹ (OUT-MASS) absoluta, que el 125a ya demostró falsa.
- (P-MASS) y (NET-CUT) **no pueden valer a la vez**. La medición favorece (NET-CUT), así que la falsa es (P-MASS).

**Medición [M].**
- Fórmula exacta: **P_near(p₀) = PA + PB** (§1.2), verificada en Fraction en **141/141** conductores primos de capa (z = 29…151).
- Cota inferior por fibras de Σ_capa P_near/φ/Q_c a u_L ≈ 2: **0,185 (z = 151) → 0,364 → 0,740 → 1,087 → 1,498 (z = 10⁶)**.
- En los marcos de 60 niveles, el máximo de P_near/Q_c crece en cada paso de z: **0,073 (z = 37) → 0,183 (53) → 0,300 (71) → 0,350 (83) → 0,657 (151)**.

**Lo que la banda alta necesita de verdad [T].**
- Se cumple Σ_capa δ⁺/φ = ℬ_ext + Σ_capa δ⁻/φ. Luego **(EXT-NET) + (NEG-δ) ⟹ (BAND-δ-HI′)**, donde

  **(NEG-δ) [P]:** Σ_capa δ⁻/φ ≤ C·Q_c.
- Propongo sustituir (P-NEAR)/(P-MASS) del inventario por (NEG-δ). Medida en todo lo que corrió (z = 53…151): **≤ 0,024·Q_c**, sin crecimiento. En el marco completo de z ≤ 71 llega a ≤ 0,0117.

### 2. Fenómeno nuevo [M]: el neto de capa NO está acotado por ~0,1·Q_c en el marco completo

En los **60 niveles** de cada marco (no solo los 4 capados), el neto ℬ_ext = Σ_capa δ/φ, que es justo el objeto de (NET-LAYER)/(EXT-NET), alcanza:

| z | máx ℬ_ext/Q_c (marco completo) | instancia exacta | u_L | en los 4 capados |
|---|---|---|---|---|
| 37 | 0,0933 | L = 899 = ⌊37⁵/77069⌋ | 1,884 | 0,0933 |
| 53 | **0,2656** | L = 1756 = ⌊53⁵/238099⌋ | 1,882 | 0,0867 |
| 61 | **0,2963** | L = 1721 = ⌊61⁵/490619⌋ | 1,812 | 0,0455 |
| 67 | **0,3106** | L = 1731 = ⌊67⁵/779699⌋ | 1,773 | 0,0492 |
| 71 | **0,3239** | L = 1759 = ⌊71⁵/1025417⌋ | 1,753 | 0,0526 |
| 83 | 0,3608 | L = 1738 = ⌊83⁵/2266079⌋ | 1,688 | 0,0401 |
| 101 | 0,3925 | L = 2190 | 1,667 | 0,0386 |
| 151 | **0,3895** | L = 4281 = ⌊151⁵/18333943⌋ | 1,667 | 0,1346 |

- Confirmado por **fuerza bruta en fracciones exactas** para z ≤ 61: la suma por divisores coincide con Σ_capa δ/φ.
- Lo cargan los **conductores primos pequeños** en los niveles más bajos. En z = 151, L = 4281, se reparte así: r = 5 aporta 0,192, r = 7 aporta 0,106, r = 11 aporta 0,052 y r = 13 aporta 0,040 (total 0,3895), con δ/Π ≈ 0,5–0,67.

**Consecuencia para los docs.** El «neto ≤ 0,093·Q_c en su peor nivel (z ≤ 83)» y la «planitud de C(z)» de los docs 123b, 128a y 129a son **artefactos de selección de niveles**. Midieron solo los 4 niveles más cercanos a u_L = 2, más el nivel grande. El absoluto SM/Q_c del marco completo también crece a la vista: 0,196 → 0,555 → 0,632 → 0,670 → 0,705 (z = 37…71) → 1,217 (z = 151), como predice el 125a. El máximo nunca está en u_L ≈ 2.

**Lectura [P], no demostrada.**
- Los conductores 5 y 7 salen de la capa asintóticamente: u_5 → 5/3 > 3/2 cuando z > 5⁶.
- La rebanada ω = 1 de Σ Π/φ/Q_c está acotada por log(10/3)/M_∞ ≈ 1,036 [T, 118a].
- Por eso es plausible que (EXT-NET) valga con una constante O(1). **Pero no con ~0,1**, y en ventana la cota crece.

### 3. Escala de la cancelación extremos ↔ externos grandes (z = 83…151, niveles capados) [M]

Descomposición exacta ℬ_ext = ℬ^ext (extremos) + ℬ^grande (externos con u(r′) < 1) + ℬ^resto:
- **Extremos:** crecen de 0,58 a 1,02·Q_c.
- **ℬ^grande:** crece de −0,48 a −0,85·Q_c y cancela entre el 81 y el 118 % de los extremos. Donde pasa del 100 %, compensa ℬ^resto (externos con 1 < r′ ≤ L/z), que se vuelve positivo (hasta +0,22).
- **El neto sube despacio:** 0,006–0,076·Q_c en z = 83…131, y 0,106 / 0,121 / 0,131 / 0,135 en z = 137 / 139 / 149 / 151.

La cancelación **se mantiene, pero no de forma uniforme**: deriva hacia arriba y supera el 0,093 de los docs en z ≥ 137.

### 4. Reproducción de 129a y 129b

- **129a, reproducido íntegro** (en los 15 niveles: z = 37, 53, 61, capados más el nivel grande):
  - K0 exacto: ℬ = ℬ_ext + B_Rem, el corolario, Möbius completo = 0 y B_Rem = 0,0102 en z = 61, L = 3926/4214.
  - K1 (extremos): 0,2423–0,3826 / 0,3269–0,5986 / 0,3804, y 0,5817–0,6149 en z = 83.
  - K2 (localización), al dígito: 5,2760; 0,4 %; 59,2 %; 48,2/40,8/28,7 %; 99,4 %; signos −1,0646/−1,0550/−0,7422.
- **129b, reproducido íntegro** con generación propia y sin submuestreo:
  - objetivo: 3259 generadas, 3210 chequeadas, 887 con Rem;
  - control: 29337 generadas, 26995 chequeadas, 678 con Rem;
  - control por z: 3144/3551/4164/4518/5583/6035;
  - formas de Rem: 35 (678), 55 (92) y 77 (884);
  - E_Rem > 0 en ninguna, ω = 3 en ninguna fibra.
- **Anclas de 123b y 128a, reproducidas:**
  - SM, SP, Snet y SP/SM agregado;
  - en SM máx de z = 37, 61, 67 y 71 hay empate exacto entre niveles: mi código toma otro nivel con el mismo valor exacto.

---

## §1. Parte 1 en detalle

### §1.1 Definición usada (doc 128a §1)
- Near(r) = {d′ ⊥ r : r·d′ < L} ∖ (V^{(r)} ∪ V̂^{(r)}).
- P_near(r) = Σ_{d′∈Near, μ=+1} 1/φ(d′).
- Capa = {r visible, r > 1, u_r ∈ [1, 3/2), Π(r) < 1/2, V̂^{(r)} ≠ {1}}.
- Identidad comprobada exacta en todos los conductores de capa: δ = E_Rem + (M_near + M_far) − (P_near + P_far), con las formas cerradas lejanas del 123b.

### §1.2 La fórmula exacta (conductores primos, z ≤ 292) [T]
Si L/p₀ < 5005 no caben cuádruples, y P_near(p₀) solo tiene pares q₁ > q₂ (≠ p₀). Se separa en:
- **PA (fibras):** q₁ ∈ 𝒬 y q₂ < min(q₁, L/(p₀q₁)).
- **PB (fallo en la posición 3):** q₁³ < L ≤ p₀q₁³, p₀q₁q₂ < L y min(p₀, q₂)²·p₀q₁q₂ ≥ L.

Verificada en Fraction en 141/141 conductores primos. La fracción PA/P_near va de 0,50 a 1,00 (mediana 0,64). Los 80 conductores compuestos de capa se miden aparte.

Precisión al 128a §1: «en conductores primos es una doble suma sobre pares» es [T] solo mientras L/p₀ < 5005, lo que en la capa equivale a z ≤ 292. Para z mayores aparecen cuádruples.

### §1.3 La afirmación «sin emparejamiento con M» (128a, 128 §1)
Literalmente es cierta: no hay biyección. Pero induce a error. M_near⁽¹⁾ (q₁ solo), P_near (q₁·q₂), M_near⁽³⁾ (q₁·q₂·q₃), … son los términos de **una misma suma de Möbius por fibra**, −(1/(q₁−1))·T(q₁). La estructura que cancela el dominante es multiplicativa (el cofactor pequeño d″), no un emparejamiento. En ventana, T(q₁) ∈ [0,38; 1,00] (mediana 0,58): las fibras son cortas y la cancelación de Möbius aún no actúa.

---

## §2. Parte 2 en detalle: lo que corrió y lo que no

- **Marcos de escala:** marcos A con z ∈ {83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151}, con todos los niveles de la muestra de 60 que tienen u_L ≤ 2,5 (57–58 de 60 por z; quedan fuera 2–3 niveles altos por coste).
- **Marco completo:** los 60 niveles para z ≤ 71.
- **Descomposición extremos / grande / resto:** solo en los 4 niveles capados, donde |A| ≤ 8.
- **Localización por κ del 129a:** solo en z ≤ 61, que es lo que el doc midió. No la extendí.
- **Validación:** la vía dirigida coincide con la fuerza bruta en 184 niveles (fracciones exactas), y la inclusión–exclusión de extremos y de ℬ^grande coincide en 12 niveles.
- **δ < 0 en la capa:** no aparece en los marcos del 120a. Sí en los marcos completos desde z = 53 (10 conductores en z = 53; 49 en z = 71).
  - En z = 53 están en niveles altos u_L ≈ 4, con E_Rem = −1/24. Ejemplo: L = 7890481, r = 20539, δ = −0,0795.
  - En z = 61…71 el máximo de Σ δ⁻/φ está en u_L ≈ 2,1 (0,0102 / 0,0117 / 0,0090·Q_c).
  - Contradice el «toda instancia de capa tiene exceso > 0» del 122a, que se midió en 4 niveles. Σ δ⁻/φ sigue siendo pequeño (≤ 0,024·Q_c en todo lo medido).

---

## §3. Para la autora (sin tocar sus archivos)

1. **Inventario (H2):**
   - (P-NEAR) [P] → **refutada [T]**;
   - (P-FAR) [P] → **refutada [T]**;
   - (P-MASS) es incompatible con (NET-CUT) [T];
   - sustituir por **(NEG-δ)** [P].
   - La pareja mínima de la banda alta es (EXT-NET) + (NEG-δ).
2. **«Neto estable ≈ 0,093»** (128, 128a §4, 129 §2) y **«C(z) plano / máximos en u_L ≈ 2»** (123b §3): artefactos de la selección de 4 niveles. Con el marco completo, ℬ_ext/Q_c llega a 0,27–0,39 y SM/Q_c crece de 0,20 a 1,22.
3. **El «nivel grande» L = z⁵//5** de 123b, 125a, 128a y 129a **no está en ℒ_A**: s = 5 < z y u_L ≈ 4,6 > 4. Su efecto es nulo (aporta ≤ 0,0005·Q_c), pero no debe presentarse como nivel del marco.
4. **122a/120a: «toda instancia de capa tiene exceso > 0»** solo vale en los niveles medidos. En el marco completo hay δ < 0 desde z = 53.
5. **128a §1:** la doble suma sobre pares es [T] solo para z ≤ 292; el no-emparejamiento es literal, pero la estructura de fibras (§1.3) es la agrupación exacta.

*Goldbach fuerte sigue abierta.*
