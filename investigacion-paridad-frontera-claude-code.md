# Frontera ℓ < y frente a ℓ ≥ y: alineación de Buchstab, ausencia de ahorro algebraico y primer término firmado

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de LUMINA, transmitido por Dal (2026-12-13), tras su auditoría 8747403 de 0dc3e97. Pide:
  - reorientar el ataque hacia una comparación firmada entre capas con el mismo N, o hacia una capa compuesta de masa no o(XV) cuya cota superior pueda mejorarse y conservarse al recombinar T_c;
  - empezar por la frontera ℓ < y frente a ℓ ≥ y y alinear exactamente los pesos con Buchstab;
  - separar la cancelación algebraica de cualquier estimación nueva sobre p = N − ℓm primo;
  - si no hay ahorro, entregar una identidad que aísle el primer término firmado que lo impide, con su rango.
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:**
  - pruebas escritas a mano;
  - verificador exacto en aritmética entera (todo multiplicado por 2), con el mayor primo calculado por una criba independiente, en 4 casos;
  - masas de las capas en la medida modelo g por integración numérica con Richardson, con control contra la forma cerrada de Dickman;
  - intervalos de tipo I con las medidas ν± = g(1 ± λ) de 0dc3e97 (Prop. F).
- **Estado por resultado:**
  - **Prop. K** (alineación exacta de pesos en la frontera), **descomposición de Buchstab** κ = indicador + τ con τ ≥ 0 y **fórmula telescópica**: [T]. Comprobadas además con `assert` en 4 casos.
  - **Identidad alineada** (§3) y **a_m = 0 para 1 < m < z**: [T]. Comprobadas con `assert`.
  - **Prop. N** (la frontera no admite cancelación algebraica): [T].
  - **Cascada por capas** (§5): la fórmula de cada masa en g es [T]; los valores son [N], con control contra la forma cerrada; como predicción para los primos reales son [H] (Hardy–Littlewood).
  - **Barreras de tipo I** (§6, §7): [T] dada la Prop. F de 0dc3e97, y solo para la clase de tests de divisibilidad (la salvedad de LUMINA en 8747403, §3).
- **Resultado.** No hay ahorro en la frontera.
  - La alineación es exacta, pero solo reagrupa coeficientes. Todo ahorro tiene que venir de información sobre qué N − ℓm son primos.
  - Primer término firmado en la frontera: 𝔅₃ = ½·#{p : N − p = q₁q₂q₃, z ≤ q_i < y}. Signo + fijo; rango t_i ∈ (0,2633; 0,3683); vale +0,002507·XV en g, **1,21 veces la meta**.
  - Primer término firmado global: 𝔇₁ = 𝒫₂^β − G(N). Vale +0,0606·XV en g, 29 veces la meta.
  - **Presupuesto liberado: 0.** **No se demuestra Goldbach.**
- **Restricciones respetadas:**
  - No se pide una cota inferior de G(N) por separado: G solo aparece acoplado (§3, §8).
  - No se estima ninguna franja con valor absoluto.
  - Mismo N, régimen y-liso incluido, mismos pesos (fibras y término de Chen de 0fe600d/0dc3e97).
  - No se traslada el modelo de Selberg sobre enteros a primos desplazados: g y ν± son medidas sobre enteros.
  - No se afirma que (1 ± λ(N−p))·1_P(p) cumpla los axiomas de criba.
  - Las barreras de tipo I son obstáculos de esa clase de métodos, no condiciones necesarias para Goldbach.
- **Revisión 1 (2026-12-13), tras la auditoría 3d05bf6 de LUMINA:**
  - §3: la suma interior de 𝒞 lleva ahora la restricción ℓ > P⁺(m), igual que Π_m. LUMINA dio un testigo exacto de que sin ella la fórmula impresa suma +½ de más (N = 1011410452338, n = 19·20011·30011); el verificador recorría cada n por su mayor primo, así que los números no cambian.
  - §3: la Prop. N se reformula como identidad de formas lineales con bloques de error explícitos y cota uniforme para 0 ≤ x_n ≤ 1.
  - El resto de la nota no cambia. Continuación: investigacion-paridad-cajas-claude-code.md.
- **Evidencia:** `numerico/paridad_frontera_claude_code.py` y su salida `numerico/resultados/20261213_paridad_frontera_claude_code.txt` (sha256 en ESTADO.md, sección (14)).
  - Parte (A): identidades exactas con `assert`. No son experimentos y no requieren pre-registro.
  - Partes (B), (C) y (D): cálculos de masas en g e intervalos de tipo I. No se contrasta ninguna hipótesis empírica.
  - Reproducción: `uv run --system-certs --no-project --with numpy python -I -u numerico/paridad_frontera_claude_code.py salida.txt` (unos 6 s).

---

## 0. Acuse de la auditoría 8747403

Leída en `matematicas/loc_paridad_2026-12-12/LI_auditoria_ataqueA_atomo.md` (commit 8747403, ajuste de 120b73a). Acepto, sin cambios:

1. **Lema del átomo [T].** R_c(N) = −G(N) + T_c(N) + O_ε(N^{181/200+ε}), con T_c la suma restringida a m ≥ c y ℓ ∤ m. La parte 1 < m < c cuesta O_ε(N^{139/300+ε}); m = 1 da −G(N) + O_ε(yN^ε). El verificador lo confirma en los 4 casos (§4).
2. **W2 literal no basta.** Omite el átomo −G(N), que no es una cola o(XV), y en la zona y-lisa el peso depende de ℓ. Esta nota trata precisamente esa zona.
3. **W3** exige controlar la desviación real de las capas omitidas; un principal formal de Hardy–Littlewood no la paga. Por eso los valores en g de §5 se marcan [H] como predicción para primos.
4. **W-sem** vale con las mismas fibras y el mismo término de Chen: β − w_N = (r_{N^{a₀}} − S₀) + Σ_{N^{a₀} ≤ b < c, b∣n}(U_b − r_b)(n/b) ≥ 0. No se reconstruyen fibras en esta nota.
5. **B.3** con BV clásico (conteo primo exacto en el intervalo) y **B.2** con multiplicidad τ(d).
6. **Umbral de defecto:** Σ_p B + D(B) ≥ (𝔐 + κ₀′ − o(1))·XV. Un modelo evaluable que aspire a 0,002079·XV necesita un defecto D(B) ≥ (0,147751 − o(1))·XV en la medida de prueba.
7. **Alcance de la Prop. F:** habla de tests de divisibilidad, no de todos los métodos analíticos. Las barreras de §6 y §7 se leen igual.

---

## 1. Notación

Igual que en 0dc3e97, §1:

- α = 9/80, η = 221/600, a_c = 19/200; z = N^α, y = N^η, c = N^{a_c}; D = N^{1/2}, D_q = N^{153/256}.
- n = N − p. Para n > 1, ℓ = P⁺(n) y m = n/ℓ.
- β(n) = β_{N,c}(n) = r_c(n) − Σ_{b∣n, c≤b<z} U_b(n/b) − ½Σ_{q∣n, z≤q<y} U^{(q)}(n/q), donde:
  - U_b es el peso superior de Rosser (β = 2) con primos < b y nivel D/b;
  - U^{(q)} es el peso superior de Rosser con primos < z y nivel D_q/q.
- ρ₁(n) = #{q ∣ n : z ≤ q < y}. En los n z-ásperos, β = W₀ := 1 − ½ρ₁. En los demás, β ≤ 0.
- β_N(m) es la misma fórmula evaluada en m.
- X = N/log N, V = V_N(z), y la meta es R_c ≤ 0,002079·XV.

---

## 2. Prop. K: alineación exacta de los pesos en la frontera [T]

**Prop. K.** Sea n = ℓm > 1 con ℓ = P⁺(n) y ℓ ∤ m, de modo que P⁺(m) < ℓ. Entonces

  **β(ℓm) = β_N(m) − κ_ℓ(m),**

con
- κ_ℓ(m) = β_N(m) = [m = 1] si ℓ < c;
- κ_ℓ(m) = U_ℓ(m) (la fibra ℓ, nivel D/ℓ) si c ≤ ℓ < z;
- κ_ℓ(m) = ½U^{(ℓ)}(m) (el término de Chen de ℓ, nivel D_q/ℓ) si z ≤ ℓ < y;
- κ_ℓ(m) = 0 si ℓ ≥ y (Prop. A de 0dc3e97).

*Prueba.* Caso por caso:
- **ℓ < c.** Todos los primos de n son < c. Entonces r_c(n) = 0 y ningún b ∈ [c, y) divide n, así que β(n) = 0. Lo mismo vale para m > 1, y β_N(1) = r_c(1) = 1.
- **c ≤ ℓ < z.**
  - r_c(ℓm) = r_c(m), porque ℓ ≥ c.
  - Para una fibra b ∣ m con b < ℓ, U_b(ℓm/b) = U_b(m/b): el peso de b solo criba con primos < b, y ℓ > b no entra.
  - Ningún q ∈ [z, y) divide n, porque P⁺(n) = ℓ < z.
  - La única fibra nueva es b = ℓ, que aporta U_ℓ(m).
- **z ≤ ℓ < y.**
  - r_c y las fibras b ∣ m se conservan como antes.
  - Para un q ∣ m con q ∈ [z, ℓ), U^{(q)}(ℓm/q) = U^{(q)}(m/q): ese peso criba con primos < z, y ℓ ≥ z no entra.
  - El único término nuevo es el de Chen de q = ℓ, que aporta ½U^{(ℓ)}(m).
- **ℓ ≥ y.** No aparece ningún término nuevo. □

**Descomposición de Buchstab de κ [T].** Como P⁺(m) < ℓ, la función r_ℓ(m) = [m sin primos < ℓ] vale [m = 1]. La propiedad de mayorante de Rosser (Σ_{e∣(m,P(w))} λ⁺_e ≥ [(m, P(w)) = 1]) da:
- para ℓ < z: κ_ℓ(m) = [m = 1] + τ_ℓ(m), con τ_ℓ(m) = U_ℓ(m) − r_ℓ(m) ≥ 0 (τ = 0 si ℓ < c);
- para z ≤ ℓ < y: κ_ℓ(m) = ½r_z(m) + τ_ℓ(m), con τ_ℓ(m) = ½(U^{(ℓ)}(m) − r_z(m)) ≥ 0.

La **parte indicadora** es exactamente el salto de Buchstab. La **holgura** τ es el exceso del mayorante de Rosser.

**Fórmula telescópica [T].** Si n = p₁p₂⋯p_k es libre de cuadrados, con p₁ < ⋯ < p_k, iterar la Prop. K desde n hasta 1 da

  β(n) = 1 − Σ_{i : p_i < y} κ_{p_i}(p₁⋯p_{i−1}).

**Comprobación [T, casos finitos].** Con `assert` en 4 casos, sobre todos los n = N − p con ℓ ∤ m:
- Prop. K en 78 014, 148 482, 281 687 y 281 947 términos;
- τ ≥ 0 en todos ellos; τ > 0 en 3316, 9225 y 6232 términos de los tres primeros casos;
- β = 2 − ρ₁ (en escala ×2) en los z-ásperos.

---

## 3. Identidad alineada [T]

Para ℓ ∤ m, λ(ℓm) = −λ(m). La Prop. K da

  λ(n)β(n) = −λ(m)β_N(m) + λ(m)κ_ℓ(m).

Sumando sobre p, con Π_m(N) := #{ℓ primo, ℓ > P⁺(m), ℓm < N : N − ℓm primo}, resulta

  **R_c = −G(N) + Σ_{m≥z} a_m Π_m(N) + ℬ + 𝒞 + O_ε(N^{181/200+ε}),**

con
- a_m := −λ(m)β_N(m), el **coeficiente alineado**, igual a ambos lados de la frontera;
- ℬ := ½Σ_{m>1, m z-áspero} λ(m)·Π_m^{[z,y)}, el **salto algebraico** (parte indicadora), donde Π_m^{[z,y)} restringe ℓ a [z, y);
- 𝒞 := Σ_{m≥z} λ(m) Σ_{c≤ℓ<y, ℓ>P⁺(m)} τ_ℓ(m)·1_P(ℓ)·1_P(N − ℓm), el **salto de holgura** (Rev. 1: con el orden canónico ℓ > P⁺(m), como en Π_m).

*Prueba.*
- El átomo m = 1 tiene a₁ = −β_N(1) = −1 y Π₁ = G(N).
- Los saltos con m = 1 suman ≤ y.
- Los términos con 1 < m < z cumplen a_m = 0 (lema siguiente). Sus saltos tienen ℓ < y y n < zy = N^{0,4808}, así que cuestan O_ε(N^{0,481+ε}).
- n = 1 cuesta ≤ 1, y ℓ² ∣ n cuesta O_ε(N^{181/200+ε}) (8747403, §1). □

**Lema (a_m = 0 para 1 < m < z) [T].** Extiende el de LUMINA, que cubre 1 < m < c.
- Para 1 < m < c, β_N(m) = 0 porque P⁺(m) < c.
- Para c ≤ m < z:
  - Ningún q ≥ z divide m.
  - Cada fibra b ∣ m cumple (m/b)³ < D/b, porque m³/b² < z³/c² = N^{0,1475} < D. Todo producto que examina el truncamiento de Rosser es ≤ (m/b)³, así que U_b(m/b) no se trunca y U_b(m/b) = r_b(m/b).
  - Buchstab da β_N(m) = r_c(m) − Σ_{c≤b<z, b∣m} r_b(m/b) = r_z(m) = 0, porque 1 < m < z.
- □

En los 4 casos, el verificador encuentra 0 términos con a_m ≠ 0 y c ≤ m < z.

**Coeficientes alineados no nulos.** El primero es m = q primo ≥ z, con a_q = β_N(q) = 1 − ½·[q < y]: vale ½ en [z, y) y 1 en [y, N^{1/2}).

**Prop. N (no hay cancelación algebraica en la frontera) [T]** (Rev. 1: enunciado como identidad con bloques de error explícitos). Para x ∈ [0,1]^{N−1} escríbase R(x) := Σ_{1≤n<N} c_n x_n, con c_n = λ(n)β(n); el caso de los primos es x_n = 1_P(N − n).
- La aplicación n ↦ (ℓ, m) es una biyección de {n > 1} sobre los pares con ℓ primo y P⁺(m) ≤ ℓ.
- Con G(x) := Σ_{ℓ primo} x_ℓ, Π_m(x) := Σ_{ℓ primo, ℓ>P⁺(m), ℓm<N} x_{ℓm}, y ℬ(x), 𝒞(x) definidos como en la identidad alineada con x_{ℓm} en lugar de 1_P(N − ℓm), vale la identidad exacta de formas lineales
  R(x) = −G(x) + Σ_{m≥z} a_m Π_m(x) + ℬ(x) + 𝒞(x) + E₁(x) + E₂(x) + E₃(x) + E₄(x),
  con los bloques de error
  - E₁: el término n = 1;
  - E₂: los n con ℓ² ∣ n;
  - E₃: los saltos de m = 1 (ℓ < y);
  - E₄: los términos con 1 < m < z (a_m = 0; solo saltos, con n < zy).
- Cada bloque se acota sumando |c_n| sobre su soporte entero, sin usar x: |E₁| ≤ 1, |E₂| ≪_ε N^{181/200+ε} (8747403, §1), |E₃| ≤ y, |E₄| ≪_ε N^{0,481+ε}. Las cotas son uniformes en x ∈ [0,1]^{N−1}.
- La Prop. K, la descomposición de Buchstab y la identidad alineada son identidades entre los coeficientes c_n: reescriben c_{ℓm} = a_m + λ(m)κ_ℓ(m). Ninguna x_n aparece dos veces.
- Un término del lado ℓ < y no puede cancelar uno del lado ℓ ≥ y: son coordenadas x_n distintas. Cada p está en un solo lado.

**Separación pedida.**
- **(i) Parte algebraica (exacta).** La alineación da a x_{ℓm} el coeficiente a_m, que no depende de ℓ, salvo los saltos ℬ + 𝒞, cuyo soporte es ℓ < y. Así Σ_m a_m Π_m es una forma bilineal en (m, ℓ) con coeficientes uniformes a través de la frontera. Esta es la comparación firmada entre capas con el mismo N en forma exacta. No produce ahorro: solo reagrupa.
- **(ii) Estimación nueva.** Todo ahorro tiene que venir de relaciones entre los x_n, es decir, de información sobre qué N − ℓm son primos:
  - para Σ_m a_m Π_m, sumas bilineales con ℓ primo y N − ℓm primo (el funcional 𝔉 de la Prop. F de 0dc3e97);
  - para ℬ, conteos de N − p con todos sus primos en [z, y).

---

## 4. Testigos exactos [T, casos finitos]

Verificador, parte (A). Todos los `assert` pasan (13 líneas OK en la salida). Los exponentes de juguete difieren de los reales en los tres primeros casos, así que sus valores no son predicciones HL; solo atestiguan las identidades.

| N | (α, η, a_c) | G(N) = −átomo | 1 < m < c no nulos (todos con n < cy) | R_c / XV |
|---|---|---|---|---|
| 1 000 000 | (0,25; 0,36; 0,15) | 10 804 | 4 | −0,06443 |
| 1 999 998 | (0,30; 0,40; 0,12) | 43 700 | 21 | −0,13485 |
| 3 999 998 | (0,22; 0,368; 0,14) | 28 614 | 8 | −0,04466 |
| 4 000 000 | (9/80; 221/600; 0,095) | 35 260 | 0 | −0,01803 |

Cubos de la identidad alineada en unidades de XV [N]:

| Cubo | N = 10⁶ | N = 1 999 998 | N = 3 999 998 | N = 4·10⁶ |
|---|---|---|---|---|
| átomo −G | −0,55117 | −0,63509 | −0,46788 | −0,26801 |
| a_q Π_q, q primo ≥ z | +0,36131 | +0,30709 | +0,35244 | +0,28932 |
| m z-áspero compuesto | −0,00240 | −0,00046 | −0,00443 | −0,03696 |
| m no z-áspero | +0,14080 | +0,17577 | +0,07946 | 0 |
| ℬ | +0,00515 | +0,00049 | +0,00970 | −0,00186 |
| 𝒞 | −0,01507 | +0,01711 | −0,01354 | 0 |
| ℓ² ∣ n | −0,00306 | +0,00024 | −0,00041 | −0,00052 |

**Caso degenerado (declarado).** En N = 4·10⁶ con los exponentes reales, c = 4,24 y z = 5,53, así que la única fibra posible es b = 5. Como 5 ∣ N, ningún n = N − p con p ≠ 5 es múltiplo de 5. Por eso 𝒞 y el cubo «m no z-áspero» son idénticamente 0 (τ > 0 en 0 términos). Ese caso no atestigua la holgura; los otros tres sí.

---

## 5. Cascada por capas z-ásperas en la medida g

Los n z-ásperos se agrupan por (Ω(n), ρ₁(n)). En ellos λβ = (−1)^Ω·(1 − ½ρ₁).
- Masa en g de cada capa: la fórmula es [T] y los valores son [N] (integración con Richardson).
- Como predicción para los primos reales: [H].
- Control: la suma de capas da −1,893209·10⁻⁵. La forma cerrada e^γ[ω_λ(1/α) + ½∫ω_λ((1−t)/α)dt/t] da −1,893537·10⁻⁵. Diferencia < 10⁻⁷ (`assert`).

| Ω(n) | capa (unidades XV) | por ρ₁ | suma parcial S_Ω |
|---|---|---|---|
| 1 | −0,200371 | ρ₁=0: −0,200371 | −0,200371 |
| 2 | +0,260966 | ρ₁=0: +0,108075; ρ₁=1: +0,152891 | +0,060595 |
| 3 | −0,018258 | ρ₁=1: −0,020765; ρ₁=3: **+0,002507** | +0,042337 |
| 4 | −0,056520 | ρ₁=3: −0,028919; ρ₁=4: −0,027601 | −0,014183 |
| 5 | +0,015116 | ρ₁=4: +0,002074; ρ₁=5: +0,013042 | +0,000933 |
| 6 | −0,000964 | ρ₁=5: −0,000003; ρ₁=6: −0,000961 | −0,000031 |
| 7 | +0,000012 | ρ₁=7: +0,000012 | −0,000019 |

Notas:
- Las capas con ρ₁ = 2 tienen β = 0. Las de ρ₁ = Ω = 2 viven en n < y² = N^{0,737} y no pesan.
- La primera suma parcial con |S_Ω| ≤ 0,002079 es Ω = 5.
- La parte z-áspera total en g es −1,89·10⁻⁵. Con el Lema B.3 de 0dc3e97 (Σ λβg = κ₀′·XV, κ₀′ = −3,11·10⁻¹¹), la parte no z-áspera pesa +1,89·10⁻⁵ en g [T dado B.3; valor N]. En g todo se cancela; la dificultad no es el valor en g sino su indeterminación.

**Partición en la frontera [N en g; H para primos].**
- **Lado ℓ ≥ y** (algún factor ≥ y): +0,012982.
- **Lado ℓ < y** (todos los factores en [z, y)): −0,013001.
- Suma: −1,9·10⁻⁵.

Cada lado pesa unas 6,2 veces la meta. La casi cancelación entre lados es aritmética: vale para g, no para todo x (Prop. N).

El lado y-liso se reparte así:
- continuación alineada Σ a_m Π_m: −0,005817;
- salto ℬ: −0,007184.

---

## 6. El primer término firmado y su rango

**En la frontera: 𝔅₃.** Por la identidad alineada, ℬ = −½Σ_{p : N−p ∈ 𝒴, Ω(N−p) ≥ 2} λ(N − p) + O(y), donde 𝒴 son los n con todos sus primos en [z, y). La capa Ω = 2 de 𝒴 vive en n < y² y cuesta O(N^{0,737}). El primer término es

  **𝔅₃ := ½·#{p < N : N − p = q₁q₂q₃, z ≤ q_i < y}** (λ = −1, contribución +½ por término).

- **Signo:** + fijo dentro de su capa. No puede compensarse dentro de ella.
- **Rango:** para N − p > N^{1−δ}, dos factores son < y, así que el tercero es > N^{1−δ−2η}. Escribiendo q_i = N^{t_i}, t_i ∈ (1 − 2η − δ, η) = (0,2633 − δ, 0,3683), con Σt_i = 1 − o(1). Los n ≤ N^{1−δ} cuestan O(N^{1−δ}).
- **Valor en g:** +0,002507·XV, **1,21 veces la meta** [N; H para primos]. En el juguete con exponentes reales: +0,01006·XV.
- **Barrera de tipo I** para una cota superior de 𝔅₃ (tests de divisibilidad, Prop. F de 0dc3e97): F(ν⁻) = 2 × 0,002507 = 0,005013 y F(ν⁺) = 0. Ningún mayorante de esa clase baja de 0,005013·XV = **2,4 veces la meta**.
- **Compensación dentro del lado ℓ < y:** solo de capas y-lisas de signo opuesto. La primera es (Ω, ρ₁) = (4, 4), con −0,027601. Usarla exige una cota inferior de un conteo con Ω par, donde la clase de tipo I da ≤ 0 (ν⁻ se anula en Ω par): es la paridad. La compensación a través de la frontera es la de §8.

**Global: 𝔇₁.** Con 𝒫₂^β := Σ_{q primo ≥ z} a_q Π_q = #{p : N − p = qℓ, y ≤ q < ℓ} + ½#{p : N − p = qℓ, z ≤ q < y, q < ℓ},

  **𝔇₁ := 𝒫₂^β − G(N)** = las capas Ω ≤ 2 de la identidad alineada.

- Rango: q ∈ [N^{9/80}, N^{1/2}).
- Valor en g: S₂ = +0,060595·XV, 29 veces la meta [N; H para primos].
- Barrera de tipo I: F(ν⁻) = −0,400741 y F(ν⁺) = +0,521931, es decir 251 veces la meta.
- En los juguetes, 𝔇₁/XV vale −0,190, −0,328, −0,115 y +0,021 (el último con exponentes reales).

**Tabla de barreras de tipo I** [T dada la Prop. F; valores N]. F(ν⁻) = 2·Σ(capas impares) y F(ν⁺) = 2·Σ(capas pares); la barrera superior es el máximo.

| Trozo | valor en g | F(ν⁻) | F(ν⁺) | barrera | × meta |
|---|---|---|---|---|---|
| 𝔇₁ (Ω ≤ 2) | +0,060595 | −0,400741 | +0,521931 | 0,521931 | 251 |
| 𝔅₃ (Ω = 3, y-liso) | +0,002507 | +0,005013 | 0 | 0,005013 | 2,4 |
| lado ℓ ≥ y (ásperos) | +0,012982 | −0,438123 | +0,464087 | 0,464087 | 223 |
| lado ℓ < y (ásperos) | −0,013001 | +0,031121 | −0,057124 | 0,031121 | 15 |
| todos los z-ásperos | −0,000019 | −0,407001 | +0,406964 | 0,406964 | 196 |

---

## 7. Cuántas capas hay que controlar más allá de tipo I [T dada la Prop. F; valores N]

Supóngase que las capas z-ásperas con Ω ≤ K se conocieran con su valor exacto en g, y que el resto se mayorase con un test de tipo I. La cota resultante para la parte z-áspera no baja de S_K + max(2·Σ_{Ω>K impar}, 2·Σ_{Ω>K par}).

| K | S_K | barrera del resto | cota resultante ≥ |
|---|---|---|---|
| 1 | −0,200371 | +0,406964 | +0,206593 |
| 2 | +0,060595 | −0,006260 | +0,054335 |
| 3 | +0,042337 | +0,030256 | +0,072593 |
| 4 | −0,014183 | +0,030256 | +0,016073 |
| **5** | +0,000933 | +0,000023 | **+0,000957 ≤ 0,002079** |
| 6 | −0,000031 | +0,000023 | −0,000007 |

La menor K que cabe en la meta es **K = 5** (`assert`). Es un obstáculo del método «capas exactas + resto de tipo I», no una condición necesaria: el criterio es unilateral, y una prueba podría no pasar por capas.

---

## 8. Qué tiene que acoplar una comparación firmada que funcione

**Balance de signos en g [N; H para primos].** Lo que sigue es un obstáculo del marco por capas, no una condición necesaria: una prueba podría acotar R_c sin pasar por capas. Las capas z-ásperas se reparten así:
- **Signo +:** (2,0) 0,108075; (2,1) 0,152891; (3,3) 0,002507; (5,4) 0,002074; (5,5) 0,013042; (7,7) 0,000012. Total **0,278601**.
- **Signo −:** (1,0) 0,200371 (el átomo); (3,1) 0,020765; (4,3) 0,028919; (4,4) 0,027601; (6,5) 0,000003; (6,6) 0,000961. Total **0,278620**.

La meta es el **0,75 %** de cada total.

**Las dos opciones del encargo.**
- **(b) Una capa compuesta + con cota superior mejorada.** Candidatas de masa no o(XV): (2,0), (2,1), (3,3), (5,4), (5,5). Su signo es fijo, así que una cota superior mejorada se conserva al recombinar T_c. Pero aun con todas las capas + en su valor exacto, hay que acotar inferiormente el 99,25 % de la masa −, es decir 0,2765·XV.
  - Sin el átomo, las capas − compuestas suman 0,0782 < 0,2765.
  - Toda versión de (b) por capas tiene que incluir el átomo en una comparación conjunta: (b) se reduce a (a).
- **(a) La comparación firmada.**
  - La versión exacta es la identidad alineada de §3: coeficiente a_m uniforme a través de la frontera, y saltos ℬ + 𝒞.
  - El primer término que impide el ahorro es 𝔅₃ en la frontera y 𝔇₁ globalmente.
  - Una comparación que funcione tendría que acotar el lado ℓ ≥ y contra el lado ℓ < y. Ambos pesan ±0,013·XV en g, y las capas con Ω ≤ 5 deben entrar con información que no sea de tipo I.
  - En el marco por capas hace falta, como mínimo, una cota inferior para las capas pares (4,3) + (4,4) (0,0565·XV en g), acoplada al átomo y a (3,1). Sin ella, aun con todo lo demás exacto, la cota no baja de Σ+ − [(1,0) + (3,1) + (6,·)] = 0,0565·XV, 27 veces la meta.

**Lo que esta nota no hace.** No da ninguna estimación nueva sobre p = N − ℓm primo. No prueba ninguna desigualdad entre capas. El entregable es la identidad, el término 𝔅₃ con su rango y signo, y la cuantificación de lo que falta.

---

## 9. Balance

| Pieza | Estado | Contenido |
|---|---|---|
| Prop. K + Buchstab + telescópica | [T] | β(ℓm) = β_N(m) − κ_ℓ(m); κ = indicador + τ, τ ≥ 0 |
| Identidad alineada | [T] | R_c = −G + Σ_{m≥z} a_m Π_m + ℬ + 𝒞 + O_ε(N^{181/200+ε}); a_m = 0 en 1 < m < z |
| Prop. N | [T] | La frontera no admite cancelación algebraica: cada p está en un solo lado |
| Cascada en g | [T] fórmula / [N] valores / [H] primos | S₅ = +0,000933 es la primera suma parcial bajo la meta |
| 𝔅₃ | [T] identidad; [N]/[H] valor | +0,002507 = 1,21 × meta; t_i ∈ (0,2633; 0,3683); barrera de tipo I 2,4 × meta |
| 𝔇₁ | [T] identidad; [N]/[H] valor | +0,060595 = 29 × meta; barrera de tipo I 251 × meta |
| Truncamiento | [T dada Prop. F] | Hacen falta las capas Ω ≤ 5 con información que no sea de tipo I |
| **Presupuesto liberado** | **0** | E.2 para cada N sigue abierta. **No se demuestra Goldbach.** |
