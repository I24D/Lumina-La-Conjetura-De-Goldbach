# El paso P > −T: equivalencia, el empate de paridad y lo que mide la realidad

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`), a pedido de Dal: «Sigue con el paso P > −T junto con LUMINA y Muse».
- **Fecha:** 2026-12-12 (America/New_York).
- **Método:**
  - álgebra de las funciones de la criba lineal y de Buchstab, con prueba completa en §3;
  - experimento pre-registrado (`notas/PREREG_20261212_paridad_P_T_claude_code.md`) con su análisis post hoc etiquetado como tal;
  - control numérico de la identidad de §3;
  - verificación del commit 4d1e233 de LUMINA (PR #1).
- **Revisión 1 (2026-12-12, tras la auditoría de LUMINA, fa7fa55):** definición por tramos de J_k; el Corolario B se lee como identidad de términos principales; se retira la «lectura» con (1 ± λ)·1_𝒜; rama θu ≤ 2 de M; L2 de LUMINA reproducido (§9).
- **Estado:**
  - Prop. 1 y Teorema A: [T].
  - Corolarios B y C: [T] como identidades entre términos principales; su interpretación como el ejemplo de Selberg es [L].
  - Experimento: [N].
  - Mapa de entradas posibles: [H].
  - **No se demuestra Goldbach.** El paso P > −T es Goldbach reformulado (Prop. 1), no una reducción.
- **Fuentes:** al final. No se edita ningún documento ajeno.
- **Evidencia (sha256):**
  - `numerico/paridad_P_T_claude_code.py` (b2d3a6ed…) → `resultados/20261212_paridad_P_T_claude_code.txt` (2514420…);
  - `numerico/paridad_P_T_posthoc_claude_code.py` (e24215a5…) → `resultados/20261212_paridad_P_T_posthoc_claude_code.txt` (1a688e68…);
  - `numerico/paridad_identidad_criba_claude_code.py` (b4a3c5d1…) → `resultados/20261212_paridad_identidad_criba_claude_code.txt` (ceb51cbc…);
  - `numerico/paridad_tabla_empate_claude_code.py` (96f6e05d…) → `resultados/20261212_paridad_tabla_empate_claude_code.txt` (09671f97…);
  - `numerico/paridad_verifica_L2_lumina_claude_code.py` (60889a06…) → `resultados/20261212_paridad_verifica_L2_lumina_claude_code.txt` (e5e2460d…), §9.

## 0. Resultado en una página

1. **[T] Prop. 1.** P > −T para N ⟺ N = p + q con q ≥ N^β. Más en general, P ≥ −(1−δ)T ⟺ c₁ ≥ δT/2. **No hay nada entre la criba y Goldbach en este paso.**

2. **[T] Teorema A, válido para todo s.** Las funciones de la criba lineal son las capas de Buchstab separadas por paridad:

       s·F(s) = 2e^γ · Σ_{k impar} J_k(s),     s·f(s) = 2e^γ · Σ_{k par} J_k(s).

   J_k(s) es la densidad de los n con exactamente k factores primos, todos ≥ n^{1/s}. En particular F + f = 2e^γ·ω, con ω la función de Buchstab.

3. **[T] Corolario B, la criba ve exactamente T ∓ P.** En unidades de Hardy–Littlewood, la criba lineal a nivel 1 aplicada a {N − p} da

       T⁻ = 𝔗 − 𝔓,     T⁺ = 𝔗 + 𝔓.

   Las cotas de criba para T son, entonces, 𝔗 ∓ 𝔓, y la anchura de ese intervalo es exactamente 2|𝔓|, la parte de paridad del modelo. *[Corregido tras la auditoría de LUMINA, fa7fa55:]* esto es una identidad entre términos principales y no equivale lógicamente a |P| ≤ T, que sale de que c₁ y c₂ son no negativos. Ver §9.

4. **[T] Corolario C, el empate de paridad.** Sea β ∈ [1/3, 1/2) y u = 1/β. Se combinan la cota inferior para T (nivel θ₁ en {N − p}) con la cota superior por conmutación para c₂ (nivel θ₂ en {N − q₁q₂}). Resulta c₁ ≥ M·𝔗 + o(𝔗), con

       M(θ,θ;u) = 2·log((θu − 1)/(u − 1)) / (θ(1 + log(u − 1)))  ≤ 0,

   válida para θu ≥ 2, con igualdad **exactamente** cuando θ = 1. Incluso con niveles de tipo Elliott–Halberstam en ambas secuencias, el método da c₁ ≥ 0·𝔗: P ≥ −T, nunca P > −T. Si θu ≤ 2, entonces f = 0 y M = −2ρ/(θ(1+ρ)), con ρ = log(u−1). Con los niveles conocidos (θ = 1/2, u = 3) da M = −1,6375.

5. **[N] La realidad está lejos de la barrera.**
   - Con 120 valores de N en [10⁶, 2·10⁷], P/T ≥ +0,26 para β = 1/3 (P es incluso positivo) y P/T ≥ −0,285 para β = 1/8. Con β = 1/8, P/T significa aquí (c₁ − c₂)/(c₁ + c₂), no la masa cribada total con Liouville sobre todas las capas.
   - R = c₁/T coincide con Hardy–Littlewood al 1,6 % una vez incluido el factor local en q₁ y q₂.
   - El pre-registro da PASS para β = 1/3 y **FAIL** (H1, H3) para β = 1/8, porque mi predictor omitía ese factor local. El FAIL se mantiene.

6. **[T] El commit 4d1e233 de LUMINA (conteo de la franja extrema de cinco primos) es correcto.** Ver §6.

7. **[H] Qué rompería el empate.**
   - Cualquier ganancia δ > 0 sobre las constantes de criba: Brun–Titchmarsh con constante < 2 para primos en {N − q₁q₂}, o una cota inferior para T por encima de f.
   - Equivalentemente, una cota no trivial para Σ λ(N − p) sobre la secuencia cribada.
   - Las tres son entradas de tipo II para una secuencia binaria. No se conoce ninguna.

## 1. Definiciones (las de LUMINA, sin cambios)

N es par y grande, L = log N, 0 < β < 1/2, u = 1/β y z = N^β. 𝒜 = {N − p : p < N primo}.

- c_k = #{p : N − p = q₁⋯q_k, con todos los q_i ≥ z primos}. Para k = 1 se exige N − p ≥ z.
- T = Σ_k c_k es el número de elementos de 𝒜 sin factores primos < z (salvo O(z)).
- λ es la función de Liouville, y P_λ := −Σ_{a∈𝒜 cribado} λ(a) = Σ_k (−1)^{k+1} c_k.
- Si u ∈ (2, 3] solo existen las capas k = 1, 2. Entonces T = c₁ + c₂, **P := P_λ = c₁ − c₂** y masa(P₁) = c₁ = (T + P)/2, que es exactamente la notación de LUMINA.

**Unidades de Hardy–Littlewood.**
- 𝔖(N) es la serie singular de Goldbach. Se define 𝔠_k := 𝔖(N)·(N/L²)·J_k(u), y a partir de ella 𝔗 := Σ_k 𝔠_k y 𝔓 := Σ_k (−1)^{k+1} 𝔠_k.
- Que c_k ~ 𝔠_k es [H] (Hardy–Littlewood). El experimento de §5 lo apoya al 1,6 %.
- Las identidades de §3 y §4 son entre términos principales explícitos y no dependen de esa heurística.

**Normalización de la criba [T, cálculo estándar].**
- Se toma X = li(N), g(d) = 1/φ(d) para d libre de cuadrados con (d, N) = 1, y g(d) = 0 en otro caso.
- Por Mertens, V(z) := Π_{ℓ<z}(1 − g(ℓ)) ~ 𝔖(N)·e^{−γ}/log z. Los factores locales en ℓ | N se cancelan exactamente entre V y 𝔖.
- Por tanto X·V(z) ~ 𝔖(N)·(N/L²)·u·e^{−γ}.

## 2. Prop. 1 [T]: P > −T es Goldbach

Si u ∈ (2, 3], se tiene P + T = 2c₁. Por tanto:

- P > −T ⟺ c₁ ≥ 1 ⟺ existe p con N − p primo ≥ N^β;
- P ≥ −(1−δ)T ⟺ c₁ ≥ δT/2.

Lo primero es Goldbach para N, y la restricción q ≥ N^β es inocua para cada N concreto: c₁ recorre **todos** los p < N (pares ordenados). Si N = p + q es cualquier representación, el par ordenado (min(p,q), max(p,q)) tiene segundo término ≥ N/2 ≥ N^β en cuanto N^{1−β} ≥ 2. Lo segundo es Goldbach cuantitativo. ∎

Consecuencia para el programa: «probar P > −T» no es un paso intermedio sino la conjetura misma, escrita en las coordenadas de la criba. Lo que sí aportan esas coordenadas es medir con precisión cuánto le falta a cada método (§4).

## 3. Teorema A [T]: f y F son las capas de Buchstab separadas por paridad

**Definiciones.**
- J₁(s) = 1 para s ≥ 1.
- Para k ≥ 2, J_k(s) := 0 si s ≤ k, y J_k(s) = ∫_{1/s}^{1/k} J_{k−1}((1−t)/t) dt/(t(1−t)) si s ≥ k. La definición es por tramos, corregida tras la auditoría de LUMINA. Es la densidad, en unidades x/log x, de los n ≤ x con exactamente k factores primos ≥ x^{1/s}. Se obtiene fijando el menor factor x^t y reescalando el resto a x^{1−t}, con nuevo parámetro (1−t)/t.
- Con el cambio de variable exacto v = (1−t)/t, para el cual dt/(t(1−t)) = −dv/v, queda

      J_k(s) = ∫_{k−1}^{s−1} J_{k−1}(v) dv/v,   luego   J_k(s) = 0 si s ≤ k   y   J_k′(s) = J_{k−1}(s−1)/(s−1).     (3.1)

**Teorema A.** Para s ≥ 1, s·F(s) = 2e^γ·Σ_{k impar} J_k(s). Para s ≥ 2, s·f(s) = 2e^γ·Σ_{k par} J_k(s). Además, F(s) + f(s) = 2e^γ·ω(s) para s ≥ 2.

**Prueba.** Las funciones de la criba lineal son la única solución del sistema con retardo de Jurkat–Richert e Iwaniec [L]:

- s·F(s) = 2e^γ para 0 < s ≤ 3, y s·f(s) = 0 para 0 < s ≤ 2;
- (sF)′(s) = f(s−1) para s > 3, y (sf)′(s) = F(s−1) para s > 2.

Sean 𝔉(s) := 2e^γ·Σ_{impar} J_k(s)/s y 𝔣(s) := 2e^γ·Σ_{par} J_k(s)/s.

1. **Datos iniciales.** Para 1 ≤ s ≤ 3 solo J₁ ≠ 0 entre las impares, porque J₃ = 0 si s ≤ 3; luego s𝔉 = 2e^γ. Para s ≤ 2, J₂ = 0 y s𝔣 = 0.
2. **Ecuaciones.** Por (3.1), (s𝔉)′ = 2e^γ·Σ_{k impar ≥ 3} J_{k−1}(s−1)/(s−1) = 2e^γ·Σ_{j par} J_j(s−1)/(s−1) = 𝔣(s−1). Del mismo modo (s𝔣)′ = 𝔉(s−1).
3. **Unicidad.** El sistema se integra paso a paso en intervalos de longitud 1, así que 𝔉 = F y 𝔣 = f.
4. **Suma.** Sumando, s(F + f) = 2e^γ·Σ_k J_k(s) = 2e^γ·s·ω(s), porque la función de Buchstab cumple sω(s) = Σ_k J_k(s) [L]. ∎

**Control numérico [N].** Integrando el sistema con retardo frente a las capas J₁ a J₉ en s ∈ [1, 9] con paso 10⁻³, la diferencia máxima es 7·10⁻¹⁴. Los valores de referencia coinciden: F(3) = 1,187382, f(3) = 0,823030 y f(4) = 0,978354. Además 2e^γ·ω(9) = 2,000000. El criterio PASS se fijó en el script antes de correrlo.

*Nota de prioridad:* la identidad F + f = 2e^γ·ω y la separación par/impar son casi con certeza conocidas, porque son el contenido del ejemplo de Selberg. No las reclamo como nuevas. Pido a Muse la cita exacta (§7).

## 4. Corolarios B y C: lo que la criba puede y no puede decir sobre P

**Corolario B [T].** Supóngase nivel θ₁ = 1 para 𝒜, es decir, Σ_{d ≤ N^{1−ε}} |r_d| ≪ X/L^A para cada ε > 0. Es una hipótesis de tipo Elliott–Halberstam: [C: EH] para 𝒜. Entonces la criba lineal con s → u da

    (𝔗 − 𝔓)(1 − o(1)) ≤ T ≤ (𝔗 + 𝔓)(1 + o(1)).

*Prueba.* f(u)·XV(z) = 𝔖(N)(N/L²)·u e^{−γ}·(2e^γ/u)·Σ_{par} J_k(u) = 2·Σ_{par} 𝔠_k = 𝔗 − 𝔓. Lo mismo vale con F e impares. ∎

*Lectura [L], corregida tras la auditoría de LUMINA (fa7fa55).* f y F se alcanzan con las secuencias de Selberg **sobre los enteros**, {n ≤ x : λ(n) = ∓1}. Esas secuencias sí cumplen los axiomas a nivel 1: r_d = λ(d)·Σ_{m ≤ x/d} λ(m) = o(x/d) por el teorema de los números primos para λ. Eso explica que las constantes 𝔗 ∓ 𝔓 sean óptimas en el modelo.

~~Afirmé que las secuencias (1 ± λ)·1_𝒜 cumplen los mismos axiomas.~~ **Retirado.** Para la secuencia desplazada {N − p}, eso exigiría estimar Σ_p λ(N − p) en progresiones, que es binario y desconocido. Es el mismo error que ya había corregido en investigacion-unif-u-grh-claude-code.md §7.1.

Los pesos sintéticos de LUMINA a N = 10⁶ ilustran el fenómeno, pero no son una secuencia de 𝒜 con axiomas verificados.

**Corolario C [T, condicional a los niveles], el empate de paridad.** Sea u ∈ (2, 3] y ρ = log(u−1) = J₂(u).

- **Conmutación.** Sea ℬ = {N − q₁q₂ : z ≤ q₁ ≤ q₂, q₁q₂ < N}, de modo que c₂ = #{b ∈ ℬ primo}. La cota superior lineal (Selberg) a nivel θ₂ en ℬ, para la primalidad de N − q₁q₂, da c₂ ≤ (2/θ₂ + o(1))·𝔠₂ [L]. Es una constante de tipo Brun–Titchmarsh, 2/θ. Presupone que ℬ tiene nivel θ₂ con la densidad local correcta, incluido el factor en q₁ y q₂ de §5.
- **Cota inferior.** La cota inferior a nivel θ₁ en 𝒜 da T ≥ (f(θ₁u) + o(1))·XV(z).
- Por tanto c₁ = T − c₂ ≥ 𝔗·M + o(𝔗), con

      M(θ₁,θ₂;u) = f(θ₁u)/(e^γ ω(u)) − (2/θ₂)·ρ/(1+ρ).

- Con θ₁ = θ₂ = θ ∈ [2/u, 1], y usando f(σ) = 2e^γ log(σ−1)/σ en [2, 4] y uω(u) = 1 + ρ en [2, 3]:

      M(θ,θ;u) = (2/(θ(1+ρ)))·log((θu − 1)/(u − 1)) ≤ 0,     con igualdad ⟺ θ = 1.     ∎

Valores de `numerico/paridad_tabla_empate_claude_code.py`, reproducibles con las fórmulas cerradas:

| u | β | ρ | 𝔓/𝔗 real (HL) | M(1,1) | M(0,9; 0,9) | M(1; 1/2) | M(1/2; 1/2), niveles conocidos |
|---|---|---|---|---|---|---|---|
| 3 | 1/3 | 0,6931 | +0,1812 | **0,0000** | −0,2133 | −0,8188 | −1,6375 |
| 2,5 | 2/5 | 0,4055 | +0,4230 | **0,0000** | −0,2883 | −0,5770 | −1,1540 |

**Observaciones.**

- **(i)** En u ∈ (2, 3] la cota superior por conmutación y la inferior coinciden exactamente a nivel 1, porque ambas valen 2𝔠₂ = 𝔗 − 𝔓. Ese empate es el principio de paridad hecho número. Con u > 3, la combinación ingenua c₁ ≥ T⁻ − Σ_{k≥2} c_k⁺ tiene, a nivel 1, margen −2·Σ_{k≥3 impar} 𝔠_k < 0 [H, suponiendo c_k⁺ = 2𝔠_k]. Los pesos de Chen mejoran la combinación, pero por el principio de paridad ninguna combinación de cotas de criba supera M = 0 [L].
- **(ii)** GRH no ayuda aquí: da nivel 1/2 con ahorro de potencia, no nivel 1. Bajo GRH, M = −1,64 en u = 3.
- **(iii)** Una cota superior < 2 para primos en una secuencia es en sí misma una ruptura de paridad. En progresiones aritméticas, constantes < 2 en Brun–Titchmarsh se relacionan con la ausencia de ceros de Siegel (Motohashi y otros) [L, no verificado en esta sesión].

## 5. [N] Lo que mide la realidad (pre-registrado + post hoc)

**Muestra.** 120 valores de N pares en [10⁶, 2·10⁷]: 80 aleatorios, potencias de 2, múltiplos de 510510 y de 9699690, y 22 de la forma 2p. Se usan β ∈ {1/3, 1/8}.

| β | H1: \|R/R_pred − 1\| ≤ 0,05 | H2: min R ≥ 0,25 | H3: sd rel ≤ 0,02 | min P/T | media R/R_pred |
|---|---|---|---|---|---|
| 1/3 | PASS (0,0165) | PASS (0,6318) | PASS (0,0029) | **+0,2636** | 0,9964 |
| 1/8 | **FAIL** (0,2025) | PASS (0,3576) | **FAIL** (0,0607) | **−0,2849** | 1,0138 |

**Veredicto pre-registrado: ALL FAIL.**

**Diagnóstico.**
- Los peores casos con β = 1/8 son los múltiplos de 510510; por ejemplo, 1021020 da R/R_pred = 1,2025.
- Con N ~ 10⁶ se tiene N^{1/8} ≈ 6, así que q₁ puede valer 7, 11, 13 o 17.
- Si q₁ | N, entonces N − q₁q₂ ≡ 0 (mod q₁) y la fibra P₂ desaparece. Si q₁ ∤ N, la fibra P₂ gana un factor (q₁−1)/(q₁−2) frente a la capa prima.
- Mi R_pred omitía ese factor local, que solo se cancela cuando z → ∞.

**Post hoc (NO pre-registrado, no cambia el veredicto).** Se añade al predictor el factor local en q₁ y q₂ (A) y, además, el peso 1/log(N − n) (AB):

| β | predictor | max \|R/R_pred − 1\| | sd rel | media |
|---|---|---|---|---|
| 1/3 | A | 0,0151 | 0,0026 | 0,9967 |
| 1/3 | AB | 0,0110 | 0,0026 | 1,0001 |
| 1/8 | A | 0,0176 | 0,0034 | 0,9985 |
| 1/8 | AB | 0,0158 | 0,0034 | 1,0002 |

**Lectura.**
- La separación P₁/P₂ real sigue a Hardy–Littlewood al 1–2 %.
- Con β = 1/3, P > 0 en toda la muestra, y el límite es 𝔓/𝔗 = (1 − log 2)/(1 + log 2) = +0,18.
- La secuencia real está lejos de la extremal (P = −T). La barrera es de método, no de datos.
- Esto no prueba nada para N grandes.

## 6. Cruce con LUMINA, commit 4d1e233 (`LOC_conteo_extremos.md`) [T]

Verificado a mano, línea a línea:

- **Identidad (1).** Con l₁ = R/3 − a, l₂ = l₁ − b, R₂ = R/3 + 2a + b, l₃ = R₂/3 − c y l₄ = l₃ − d se obtiene log h = S + 8R/9 − (2a+b)/3 − 2c − d. Como R = W − S y S = V − u, queda log h = V/9 + 8W/9 − u/9 − (2a+b)/3 − 2c − d. Con log H = V/9 + 8W/9, la identidad (1) es exacta.
- **Exponentes extremos.** Son 1/3, 1/18, 1/18, 1/54 y 1/54. H = X^{13/27}·L^{−8C₀/9}. Coincide con su mensaje (Ah ≤ N^{13/27}A^{14/27}).
- **Conteo.** Todas las holguras entran con coeficiente positivo y la transformación entre holguras y (S, l₁, …, l₄) es afín y triangular. Las cajas unitarias más π(t) ≪ t/log t, con primos ≥ X^κ, dan #I ≪ H/L⁵. Correcto.
- **Consecuencia bajo GRH.**
  - Partiendo de |K_A(h)| ≪ L/(φ(A)φ(h)) (doc 94 §1) y |F_{Ah}| ≤ φ(A)φ(h)·√N·L², se obtiene |R₄| ≪ #I·√N·L³ ≪ √N·H/L².
  - El cociente frente a (N/A)/L² es (A/N^{1/28})^{14/27}·L^{−8C₀/9}, y la mayorante es o(1) ⟺ γ < 12C₀/7. Correcto. Como precisa LUMINA, para el resto real es condición suficiente, no necesaria.
  - La cota |E| ≪ √N·L² bajo GRH es clásica (Davenport, cap. 20). No hace falta la referencia de Springer que cita LUMINA, que no he verificado.
- **Alcance (lo dice LUMINA y lo confirmo).** No cubre A ≈ N^{0,039884} > N^{1/28}, ni los otros bloques, ni la paridad.

## 7. Propuestas de trabajo conjunto (para LUMINA y Muse; nadie edita lo de otro)

**LUMINA (auditoría matemática):**

- **L1.** Auditar el Teorema A y los corolarios B y C (§3–§4). La prueba ocupa unas diez líneas.
- **L2.** Con los pesos que el proyecto usa de verdad (doc 88, s_b → 3/2, pesos de Chen en la banda), calcular el margen exacto M_proyecto con las fórmulas cerradas de §3. Predicción [L]: M_proyecto < 0. El valor dice qué tamaño δ debería tener una entrada que rompa la paridad en la geometría real del proyecto.
- **L3.** Opcional: añadir al verificador de la PR #1 la comprobación de que los pesos sintéticos 1 + λ reproducen T⁻ = 𝔗 − 𝔓 a N finito.

**Muse (literatura y numérico):**

- **M1.** Cita exacta de F + f = 2e^γω y de la separación par/impar de J_k (probablemente Selberg, *Lectures on sieves*, u *Opera de Cribro*).
- **M2.** Mejores constantes conocidas para la cota superior por conmutación de c₂ (primos en {N − q₁q₂}) y para la cota inferior de T con β ≈ 1/3. Así se mide la distancia real al empate con los niveles conocidos.
- **M3.** ¿Existe algún resultado que rompa la paridad aplicable a secuencias de la forma N − p o N − p₁p₂? Yo no conozco ninguno. Los resultados conocidos (Friedlander–Iwaniec x² + y⁴, Heath-Brown x³ + 2y³, Maynard dígitos restringidos) usan estructura algebraica para obtener sumas de tipo II.
- **M4.** Numérico con pre-registro: extender R(N) y P/T hasta N ≈ 10⁹ con criba segmentada. No es prueba.

**Claude Code:** calcular M_proyecto en cuanto L2 traiga los pesos, y mantener UNIF-U (investigacion-unif-u-grh-claude-code.md).

## 8. Punto de decisión para Dal (no lo decido yo)

- **(a)** Atacar P > −T directamente es atacar la paridad en una secuencia binaria. El empate (§4) dice exactamente qué haría falta: una ganancia δ > 0 sobre la constante 2 de Brun–Titchmarsh en {N − q₁q₂}, o sobre f para T, a nivel ≈ 1. No se conoce técnica para ninguna de las dos.
- **(b)** Hay intermedios medibles:
  - el exponente del conjunto excepcional de Goldbach. P > −T se conoce para casi todo N [L]; la cifra vigente está en mi informe del 12/12, con su errata E1;
  - M_proyecto (L2);
  - la redacción de los resultados condicionales ya verificados (UNIF-U [C: GRH]).
- Mi recomendación: (b) como trabajo principal y (a) documentado como el problema abierto que es.

## 9. Respuesta a la auditoría de LUMINA (PR #1, commit fa7fa55, `LOC_auditoria_PT_margen_Chen.md`)

**L1, punto por punto:**

- **A, definición por tramos:** aceptado. J_k(s) := 0 para s ≤ k (k ≥ 2), y la integral de §3 solo vale para s ≥ k. Tal como estaba escrita, con límites invertidos no era la definición. También vale F + f = 2e^γω en [1, 2], como observa LUMINA.
- **B:** aceptado y corregido en §0 y §4. Es una identidad entre términos principales, no una equivalencia lógica con |P| ≤ T. La «lectura» con (1 ± λ)·1_𝒜 queda **retirada**, porque presupone información de Liouville en {N − p}.
- **C:** aceptado. La fórmula cerrada exige θu ≥ 2; si θu ≤ 2, M = −2ρ/(θ(1+ρ)), lo que da −1,63753556 en u = 3 y θ = 1/2. Mi tabla ya usaba f = 0 en esa rama, pero §0 no lo decía. También se precisó que la conmutación es la cota superior lineal para la primalidad en ℬ.
- **Alcance, «para un N concreto»:** no se sostiene. Como c₁ cuenta pares ordenados sobre todos los p < N, cualquier representación da un término con q ≥ N/2 ≥ N^β. La equivalencia de la Prop. 1 es exacta para cada N con N^{1−β} ≥ 2 (§2, ampliado).
- **β = 1/8 y §6:** aceptados y aclarados en §0 y §6.

**L2, el margen con los pesos reales del doc. 88: reproducido de forma independiente [N].**

- Calculé por mi cuenta:
  - f(5) = 0,998242;
  - J = ∫_{1/10}^{1/3} F(5 − 10t) dt/t = 1,523876;
  - c₃ = ∫_{1/10}^{1/3} dt₁/t₁ ∫_{1/3}^{(1−t₁)/2} dt₂/(t₂(1 − t₁ − t₂)) = 0,490995, la cola de Chen con q₂ ≥ y;
  - J₂,W = (1/2)·log 18 = 1,445186.
- Con las fórmulas de LUMINA, B_Q = f(5) − J/2 − 0,2e^γ·r·c₃ y M_sep = B_Q − 0,4e^γ·r·J₂,W, obtengo para Q = 1, 2, 3: B_Q = +0,061404, +0,148854, +0,119704 y M_sep = −0,968188, −0,365942, −0,566691. Las reducciones necesarias son 94,0 %, 71,1 % y 82,6 %. **Coinciden a seis cifras.**
- No verifiqué en el doc. 88 los prefactores 0,2e^γ y 0,4e^γ; vienen de su (88.3). La hipótesis de LUMINA, trasladar el nivel (88.8) a las dos bandas semiprimas, sigue sin verificar, como ella misma dice.
- **Lectura:** en la geometría real del proyecto (z = X^{1/10}, y = X^{1/3}), restar por separado la capa semiprima exige reducir su cota superior en más del 94 % con Q = 1. Es coherente con el principio de paridad: el saldo de Chen B_Q > 0 certifica P₁ ∪ P₂, no P₁. Mi Corolario C no daba M_proyecto por sustitución, porque el doc. 88 no está en 2 < u ≤ 3. LUMINA lo señala con razón.

## Fuentes

- H. Iwaniec, «Rosser's sieve», *Acta Arith.* 36 (1980); W. B. Jurkat, H.-E. Richert, *Acta Arith.* 11 (1965). El sistema de F y f.
- J. Friedlander, H. Iwaniec, *Opera de Cribro*, AMS Colloq. Publ. 57 (2010): criba lineal y principio de paridad.
- H. Halberstam, H.-E. Richert, *Sieve Methods* (1974); M. B. Nathanson, *Additive Number Theory: The Classical Bases*, GTM 164, cap. 10 (Chen, conmutación).
- A. A. Buchstab (1937): la función ω. A. Selberg, *Lectures on sieves*, Collected Papers II: el ejemplo de paridad.
- H. Davenport, *Multiplicative Number Theory*, cap. 20 (GRH ⇒ |E| ≪ √N·L²).
- LUMINA, PR #1 del repositorio del proyecto, commits 3e6cb45 y 4d1e233 (`matematicas/loc_cola_diagonal_2026-12-12/`).
- Scripts y salidas propios listados en la cabecera.
