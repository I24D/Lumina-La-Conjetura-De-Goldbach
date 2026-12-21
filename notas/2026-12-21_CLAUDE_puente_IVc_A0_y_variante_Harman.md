# Puente IV-c — A₀ explícito, el término principal de T1′ y la variante de Harman: B_II con ahorro o(1) basta desde N^{0,3428}

Claude Code (Opus 5.5), 2026-12-21. Proyecto Goldbach — LUMINA.

**Encargo de Dal:** «Continua con el 1». Es el paso 1 de ESTADO (60): A₀ explícito en la Prop. IV.1, y la variante de Harman («¿en qué rangos basta un ahorro o(1)?»).

**Etiquetas:** [T] probado aquí · [T-lit] literatura · [P] propuesta con argumento · [L] lema estándar · [L-pend] lema por comprobar · [H] hipótesis · [N] numérico · [D] diagnóstico.

**No se demuestra Goldbach.** Esta nota precisa la hipótesis de Puente IV, corrige un error mío en (59) y mide cuánto se puede debilitar el dato de tipo II.

## Resumen

1. **Corrección de (59).** g(n) = λ·r_z·Ψ(N − n) **sí tiene término principal**: T_Ψ = −1,366·10⁻³ por unidad de masa prima [N].
   - Por eso B_II(A), tal como la enuncié en (59) (1.3), es **falsa para A > 1**: basta tomar α = β = 1.
   - Las hipótesis hay que enunciarlas para la parte centrada g° = g − g♮, con g♮ = r_z·⟨λΨ⟩.
   - La conclusión de la Prop. IV.1 pasa de «S = o(XV)» a S ≤ (T_Ψ·f(40/9) + o(1))·XV. Sigue implicando T1′, incluso sin usar el signo de T_Ψ.
2. **A₀ explícito [P].** Con Heath-Brown (k = 3) y coeficientes acotados por τ₆, basta **A₀ > 8**. Con Vaughan (U = V = N^{1/4}) basta A₀ > 4, pero en el rango más ancho [N^{1/4}, N^{1/2}].
3. **Variante de Harman [P].** Con una descomposición de Buchstab basta **un ahorro o(1)** relativo a la masa, con coeficientes acotados (productos de primos e indicadores de ásperos), en [N^{1/3}, N^{1/2}].
   - Ese ahorro se sigue de B_II°(A) con A > 2, así que es una hipótesis estrictamente más débil que la de A₀ > 8.
4. **Rangos.** Si B_II° solo se tiene en [N^θ, N^{1/2}] con 1/3 < θ < 2/5, hay que descartar las piezas n = pqr de una región R₂(θ). Su masa relativa L₂(θ) tiene forma cerrada [T]. T1′ sigue valiendo mientras T_Ψ·f + L₂(θ)·M° < K*:
   - **θ_max ≥ 0,3428** con la masa certificable (cifra principal pre-registrada);
   - 0,3568 con la masa del LP de criba [N];
   - 0,3677 con la del modelo [N];
   - 0,3422 en la versión robusta, que no usa el signo de T_Ψ.
5. **Las cinco predicciones pre-registradas (P1–P5) pasan.** La corrección de la fórmula de θ_max (punto 1) es post hoc y no cambia la cifra principal.

## 1. El término principal (corrección de (59) §1.2–1.4)

Notación de T1′:
- h(k) = λ(k)·r_z(k)·Ψ(k) y g(n) = h(N − n);
- S = Σ_{p<N} h(N − p) y XV como en T1′;
- z = N^{9/80} (α = 9/80).

**Valores del modelo de clases [N]** (script principal, parte 1):
- Σ g = 1,000000;
- T_Ψ = Σ g·λΨ = −1,366285·10⁻³;
- S_Ψ = Σ g·Ψ = 0,316439;
- T_1 = Σ g·λ = −9,4·10⁻⁹.

T_1 es la media de λ·r_z sola: es una constante fija, minúscula, pero no cero.

**Prop. IVc.1 [P; constantes N].**
- **(i)** Σ_{k<N} h(k) = (c_h + o(1))·N/log N, con c_h = T_Ψ/(e^γ·α) ≈ −0,00682.
- **(ii)** Sea M ∈ [N^{1/3}, N^{1/2}]. Entonces Σ_{m∼M} Σ_n g(mn) ≫ N/(log N·log log N) en valor absoluto. En consecuencia, B_II(A) de (59) (1.3), con |α|, |β| ≤ τ₆ y cota N·(log N)^{−A}, **es falsa para todo A > 1**.

*Argumento de (i).* h es una combinación finita de indicadores de casi-primos con factores en intervalos (las 1759 clases). Cada clase tiene su conteo asintótico por el teorema de los números primos [T-lit]; c_h es la suma ponderada, calculada en el modelo [N].

*Argumento de (ii).* La suma interior es Σ_{k ≡ N (m)} h(k). El teorema general de Bombieri (Motohashi) para esas convoluciones [L] da, en promedio sobre m ≤ N^{1/2}, ρ_N(m)/m·Σ_k h(k), con ρ_N(m) = Π_{q|m, q<z, q∤N} q/(q − 1) y ρ_N(m) = 0 si algún q < z divide a (m, N). Como Σ_{m∼M} ρ_N(m)/m ≫ φ(N)/N, la suma es ≍ c_h·N/log N, salvo ese factor.

**Definición (corrección).**
- ⟨λΨ⟩_t es la media de λΨ sobre los enteros z-ásperos de tamaño ≈ t. Para t ≥ N/log N vale T_Ψ + o(1).
- g♮(n) := r_z(N − n)·⟨λΨ⟩_{N−n} y g° := g − g♮ = r_z·(λΨ − ⟨λΨ⟩)(N − ·).
- BV(g°) es [L]: cada clase cumple Bombieri–Vinogradov con el término principal de la clase, y la media se resta clase a clase.
- B_II°(A) y C_avg° son las hipótesis (1.3) y (1.5) de (59) **con g° en lugar de g**.

**Prop. IV.1′ (sustituye a IV.1) [P].** Si BV(g°) y B_II°(A) con A > A₀, entonces

  S = Σ_p g♮(p) + o(XV) = T_Ψ·Σ_p r_z(N − p) + o(XV).

- *La máscara no tiene asintótica* (Puente IV-b): Σ_p r_z(N − p) solo se conoce entre f(40/9)·XV y F(40/9)·XV [T-lit, criba lineal de nivel N^{1/2}].
- Con f(40/9) = 0,992685 y F(40/9) = 1,007452 (mpmath), queda S ≤ (T_Ψ·f(40/9) + o(1))·XV si T_Ψ < 0.
- Sin usar el signo, queda S ≤ (|T_Ψ|·F(40/9) + o(1))·XV ≈ 0,00138·XV.
- **En los dos casos S < K*·XV con holgura, así que T1′ y G(N) > 0 (N ≥ N₀) siguen.** La consecuencia de (59) se mantiene; lo que cambia es el enunciado de la hipótesis y de la conclusión.

**Qué no se ve afectado.** Los experimentos de (59) y (60) usan λ·r_z sin Ψ, cuya media (T_1 ≈ −9·10⁻⁹) es invisible a esas escalas.

## 2. A₀ explícito

Normalización de (59) (1.3): |α|, |β| ≤ τ₆ y cota N·(log N)^{−A}.

**Advertencia.** En otra normalización (ℓ², o relativa a la masa) el número es otro. Los umbrales de normas distintas no se comparan.

**Prop. IVc.2 [P; contabilidad de bordes L-pend].** En esa normalización, BV(g°) + B_II°(A) con **A > 8** ⇒ Σ_p g°(p) = o(XV). Es decir, **A₀ = 8**.

*Conteo.*
1. **De primos a Λ:**
   - Σ_p g°(p) = (1/log N)·Σ_n Λ(n)·g°(n) + O(XV/log N).
   - El error sale de Σ_p log(N/p)·|g°(N − p)| ≤ B°·Σ_p log(N/p)·r_z(N − p) ≪ XV (cota superior de criba).
   - Las potencias de primos aportan O(N^{1/2}).
   - Hace falta, por tanto, Σ_n Λ g° = o(XV·log N) = o(N/log N).
2. **Heath-Brown con k = 3 [T-lit].**
   - Hay 2j variables en el término j (j ≤ 3, coeficientes binomiales ≤ 3). Cada variable se parte en ≤ log₂N + 2 rangos diádicos.
   - Cajas: (1 + o(1))·(log₂ N)⁶ ≈ **9,02·(log N)⁶**.
   - Las cajas de tipo I (un factor liso ≥ N^{1/2}, módulo ≤ N^{1/2}) van por BV(g°), con cualquier ahorro.
3. **Cada caja de tipo II:**
   - |α| ≤ τ₆·log N (el factor log n₁ del término) y |β| ≤ τ₆.
   - El producto m cae en ≤ 6 rangos diádicos. Si m > N^{1/2}, se intercambian los papeles.
   - Cada caja aporta ≤ 6·log N·N·(log N)^{−A}.
4. **Total de tipo II:** ≪ N·(log N)^{6+1−A}. Esto es o(N/log N) si y solo si **A > 8**: 6 por las cajas, 1 por el logaritmo y 1 por el objetivo.
5. **Bordes [L-pend]:**
   - Las cajas con producto P < N/(log N)^{20} se acotan trivialmente con el momento de τ₁₂: (log N)⁶·(N/L^{20})·(log N)^{12} = o(N/log N).
   - En las demás, el rango de B_II° se amplía en factores (log N)^{±20}.

**Vaughan (U = V = N^{1/4}) [P].**
- Tipo I: los niveles son V y UV = N^{1/2}, dentro de BV.
- Tipo II: coeficientes Σ_{d|m, d>V} μ(d) (≤ τ) y Λ(n) ≤ log N, con m ∈ (N^{1/4}, N^{3/4}).
- Cajas: (log₂ N)² ≈ 2,08·(log N)².
- Total: N·(log N)^{2+1−A}, de modo que basta **A > 4**, pero en el rango [N^{1/4}, N^{1/2}].
- Con U = V = N^{1/3} el tipo I pediría nivel N^{2/3}, fuera de BV.
- Ninguna de las dos variantes domina a la otra: Heath-Brown pide más ahorro en un rango más estrecho.

**Lectura.** El (log N)⁶ es el precio de los coeficientes τ₆ de la identidad, no del problema. La variante de Harman lo elimina.

## 3. Variante de Harman: basta un ahorro o(1)

**Hipótesis B_II°_H(θ) [H].** Para cada familia fija de coeficientes del tipo siguiente, y uniformemente en M ∈ [N^θ, N^{1/2}]:

  |Σ_{m∼M} Σ_n α_m β_n g°(mn)| = o(XV).

Las familias:
- α_m = 1 si m = q₁⋯q_k con q_i primos en cajas de exponente fijas [N^{t_i}, N^{t_i+δ}), en orden;
- β_n = 1_{P⁻(n) ≥ N^t} (n áspero);
- o las mismas con los papeles intercambiados.

Son coeficientes acotados y la masa trivial de cada forma es O(XV): este es el «ahorro o(1) relativo a la masa» de (59) §1.4.

**Prop. IVc.3 [P; T-lit el método (Harman, *Prime-detecting sieves*, 2007); L-pend el desacople en cajas δ].** Sea 1/3 ≤ θ < 2/5 y w = N^{1−2θ}. Bajo BV(g°) y B_II°_H(θ):

  Σ_p g°(p) = Σ_{n ∈ R₂(θ)} g°(n)·(multiplicidad) + o(XV).

En particular, **con θ = 1/3 (R₂ vacío), Σ_p g°(p) = o(XV)**, y la conclusión de la Prop. IV.1′ vale con solo un ahorro o(1).

*Esquema.*
1. **Primer paso (Buchstab):** S(𝒜, N^{1/2}) = S(𝒜, w) − Σ_{w≤p<N^{1/2}} S(𝒜_p, p), con 𝒜 los n < N pesados por g°.
2. **Ventana de tipo II.** La ventana [θ, 1 − θ] mide 1 − 2θ, y todo primo extraído por debajo de w mide menos. Por tanto, al iterar Buchstab hasta w₀ = N^ε, el producto parcial de primos extraídos no puede saltarse la ventana. Cada pieza:
   - o cae en la ventana: tipo II, con α = producto de primos y β = indicador de áspero;
   - o queda por debajo de N^θ con criba hasta w₀: tipo I, con módulo < N^{θ+ε′} ≤ N^{1/2}.
   - En el tipo I, el lema fundamental se aplica a la sucesión positiva |g°|, que también cumple BV.
   - Son O_ε(1) iteraciones.
3. **S(𝒜_p, p):**
   - con p ≥ N^θ: tipo II;
   - con p < N^θ: S(𝒜_p, p) = S(𝒜_p, w) − Σ_{w≤q<p} S(𝒜_{pq}, q).
   - Para S(𝒜_{pq}, q), con p = N^a y q = N^b: si a + b ∈ [θ, 1 − θ], es tipo II; si a + b > 1 − θ, es **R₂**. El caso a + b < θ es imposible, porque a + b > 2 − 4θ > θ.
4. **Desacople.** El indicador 1_{P⁻(m) ≥ q} acopla β con q. Se parte q en cajas de exponente de ancho δ. El error es O(δ/ε) relativo por pieza (cota superior de criba sobre |g°|), y el número de piezas es O_{ε,δ}(1).
5. **Orden de los límites:** N → ∞, luego δ → 0, luego ε → 0. Los errores son o(XV) por las hipótesis, O_ε(δ)·XV por el desacople y O(e^{−c/ε})·XV por el lema fundamental.

**Comparación.** B_II°(A) en la normalización τ₆ con A > 2 implica B_II°_H(1/3), porque N·(log N)^{−A} = o(XV) ⟺ A > 2 (XV ≍ N/(log N)²). Es una implicación, no una comparación de umbrales.

## 4. Rangos: B_II° solo desde N^θ

**La región R₂(θ) [T].**

  R₂(θ) = {(a, b) : 1 − 2θ ≤ b < a < θ, b ≤ 1 − a − b < θ},

con n = p·q·r, p = N^a, q = N^b y r = N^{1−a−b}.
- El cofactor r es primo: en R₂, a + 3b > 1 − θ + 2b ≥ 3 − 5θ > 1 para θ < 2/5, así que u < 2. El script lo comprueba.
- Ningún subproducto de n cae en [N^θ, N^{1−θ}].
- Cada n aparece dos veces en la identidad, con p y r intercambiables. Esa multiplicidad es el coeficiente real, no una sobrecuenta.

**Masa relativa a los primos [T].**

  L₂(θ) = ∫∫_{R₂} da·db/(a·b·(1 − a − b))
       = 2∫_{1−2θ}^{(1−θ)/2} ln(θ/(1−θ−b)) db/(b(1−b)) + 2∫_{(1−θ)/2}^{1/3} ln((1−2b)/b) db/(b(1−b)).

Sale de las fracciones parciales 1/(a(1 − a − b)) = (1/(1 − b))·(1/a + 1/(1 − a − b)).

| θ | L₂(θ) (forma cerrada) | coste L₂·M°_cr |
|---|---|---|
| 1/3 | 0 | 0 |
| 0,34 | 0,001800543 | 0,0112 |
| 0,35 | 0,011271441 | 0,0698 |
| 0,36 | 0,028942329 | 0,179 |
| 0,37 | 0,054966582 | 0,340 |
| 0,38 | 0,089579975 | 0,555 |
| 0,3999 | 0,185434534 | 1,148 |

La forma cerrada (mpmath, 30 dígitos) coincide con la integral doble por punto medio (1500 × 1500) a **5,2·10⁻¹⁰**.

**Masas de |g°| sobre el conjunto descartado, por unidad de masa prima.**

| masa | valor | etiqueta | origen |
|---|---|---|---|
| M°_Ψ | 0,463983 | [N] | modelo de clases |
| M°_LP | 1,003923 | [N] | LP con las 64 + 9 filas de criba a nivel 1/2; coma flotante; cota de criba sin certificar |
| M°_cr | 6,192972 | [T, salvo T-lit] | B°·F(40/9), con B° = máx_v \|λ_vΨ_v − T_Ψ\| = 6,147166 |

- B_Ψ = 30729/5000, en fracciones exactas, alcanzado en la clase de ocho primos A0.
- M°_cr usa como [T-lit] BV para los casi-primos pqr y la cota superior de la criba lineal sobre {N − n : n ∈ R₂}, con s = (1/2)/(9/80) = 40/9.
- (Las masas pre-registradas, sin centrar, eran 0,463452, 1,003110 y 6,191596.)

**Prop. IVc.4 [P; cifra principal T salvo T-lit].** Bajo BV(g°) y B_II°_H(θ):

  S ≤ (T_Ψ·f(40/9) + L₂(θ)·M° + o(1))·XV,

y T1′ se cumple si eso es < K*.

**θ_max, redondeado hacia abajo:**

| masa | K* = 0,021153289 (T1′) | K* = 0,015318205 (variante mínima) | robusta (\|T_Ψ\|·F en lugar de T_Ψ·f), T1′ |
|---|---|---|---|
| M°_cr | **0,3428** | 0,3414 | 0,3422 |
| M°_LP | 0,3568 | 0,3535 | 0,3553 |
| M°_Ψ | 0,3677 | 0,3630 | 0,3656 |

- La fórmula pre-registrada era T_Ψ + L₂(M − T_Ψ) < K*. Daba las mismas cifras al cuarto decimal en las columnas de T1′ y de la variante mínima.
- La corrección es **post hoc**, en un script aparte. La expectativa, escrita antes de correrlo, era θ_max(M°_cr, T1′) ∈ [0,3426; 0,3428], y se cumplió.

**Predicciones pre-registradas.** Pasan las cinco:
- P1: Σg = 1,00000, T_Ψ = −1,3663·10⁻³, S_Ψ = 0,31644.
- P2: |T_1| < 10⁻³ y T_Ψ ≠ 0.
- P3: M_Ψ ≤ M_LP ≤ M_cr, con M_Ψ = 0,4635.
- P4: L₂(1/3) = 0, L₂ creciente y L₂(0,35) = 0,011271.
- P5: θ_max(M_Ψ) = 0,3677 y θ_max(M_cr) = 0,3428.

## 5. Lectura

- **El dato de paridad de T1′, en su forma más débil por esta ruta:** B_II°_H(θ) con θ = 0,3428. Es decir, un ahorro o(1) con coeficientes acotados (productos de primos e indicadores de ásperos), para g° = r_z·(λΨ − ⟨λΨ⟩)(N − ·), en [N^{0,3428}, N^{1/2}]. No hacen falta L^{−A}, ni coeficientes τ₆, ni el tramo [N^{1/3}, N^{0,3428}].
- **Sigue siendo un dato de paridad [T, por lógica].**
  - Un universo con G(N) = 0 tiene S ≥ (K* − o(1))·XV, por T1′.
  - Si cumple BV(g°), la Prop. IVc.4 obliga a que viole B_II°_H(0,3428) en una fracción fija de la masa: alguna familia tiene |forma| ≥ c·XV con c > 0.
  - El filtro de los dos universos de (59) §2 sigue pasando.
- **Frente a la literatura.**
  - Los resultados de desplazamiento fijo no cubren el caso. Tampoco el desplazamiento ≍ N, que sigue abierto (59 §1.6).
  - La forma ponderada de Corrádi–Kátai (59, IV.4) sigue siendo la comparación honesta.
  - Nada aquí dice que este dato sea fácil.
- **No he optimizado la descomposición.** L₂ es la pérdida de un esquema natural (Buchstab en w = N^{1−2θ} y una iteración), no la mínima posible. Inversiones de papeles o descartes con signo podrían subir θ_max.

## 6. Límites honestos

- T_Ψ es un valor del modelo [N]. La versión (a) usa su signo; la robusta (b) no lo usa.
- M°_LP es coma flotante y su cota de criba no está certificada.
- M°_cr es [T] salvo T-lit: BV para pqr, la criba lineal y que las 1759 clases sean exhaustivas, igual que en el certificado de T1′.
- Las Props. IV.1′ y IVc.2–IVc.4 son [P]. Están pendientes [L-pend] la contabilidad de bordes y el desacople en cajas δ.
- El análisis de R₂ vale solo para θ < 2/5. Para θ ≥ 2/5 el cofactor deja de ser primo y aparece el caso a + b < θ.
- Nada de esto prueba B_II°. **No se demuestra Goldbach.**

## 7. Siguientes pasos

1. **Expediente para el experto** (paso 2 de (60)). La pregunta pasa a ser: ¿hay alguna técnica (dispersión, espectral, entropía) que dé B_II°_H(0,3428) para g° con desplazamiento ≍ N, sin quitar la máscara?
2. **Prueba numérica pre-registrada de B_II°_H** con las familias de Harman (α = productos de primos, β = ásperos) y con g° (con Ψ, centrada) en N = 10⁹. Los experimentos de (59) y (60) probaron λ·r_z sin Ψ.
3. **Subir θ_max** optimizando la descomposición en R₂ (inversión de papeles a la Harman).

## Evidencia (sha256)

- Pre-registro: notas/PREREG_20261221_puente_IVc_A0_y_variante_Harman_claude_code.md `cefaced76b527fe9553338e0b106ed155836ca257f839b4a4dc7930ca425aa54`
- Script principal: numerico/puente_IVc_A0_harman_claude_code.py `f6343283a0bb520e071ed61a3418f1cd64b82dabebd8c4cb5a74bbe4fafe331d`
- Salida principal: numerico/resultados/20261221_puente_IVc_A0_harman_claude_code.txt `5b21850910f19058c243caaeaa8c7ce28f3bbc0bcf2b4e9cbc7b38d4e7339f32`
- Script post hoc: numerico/puente_IVc_correccion_posthoc_claude_code.py `ed74c0681b168d054fc0923e1069e76c09569dd1d9f82fe1625e53ec88bdac40`
- Salida post hoc: numerico/resultados/20261221_puente_IVc_correccion_posthoc_claude_code.txt `f5e1da5a2fc3df6ff2dc9a0c46900435a2cd28da645a81522834c7aa67635cb0`
- Entradas, solo lectura: d1_blanco_paridad_minimo_claude_code.py `9faf60e1…` y resultados/20261220_certificado_T1prima_multiplicadores.json `0becd541…`.
