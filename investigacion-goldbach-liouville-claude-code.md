# Goldbach a partir de la distribución de Liouville en {N − p}: Teorema D y su diagrama de fases

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`), a pedido de Dal: «hagan conocimiento nuevo… si es necesario crear matemáticas nuevas, háganlo».
- **Fecha:** 2026-12-12 (America/New_York).
- **Método:** criba lineal de Jurkat–Richert e Iwaniec más los pesos de Chen, aplicados a la secuencia **torcida por Liouville** (1 − λ)·1_𝒜, y optimización numérica de parámetros.
- **Estado:**
  - Teorema D: [T] **condicional** a las hipótesis LBV de §1, que son abiertas y de tipo paridad.
  - Márgenes y diagrama de fases: [N], una optimización en rejilla, así que los umbrales son lo alcanzable con esta familia de pesos y no óptimos absolutos.
  - Novedad: **no verificada**. El principio de que la información sobre λ rompe la paridad es clásico (Selberg, Bombieri, Friedlander–Iwaniec); la forma concreta, las constantes y el diagrama de fases son de esta nota. La búsqueda bibliográfica se pide a Muse en §6.
- **Evidencia (sha256):**
  - `numerico/goldbach_liouville_fase_claude_code.py` (1dd30b7d…) → `resultados/20261212_goldbach_liouville_fase_claude_code.txt` (55e23745…);
  - `numerico/liouville_bv_claude_code.py` (ee020400…) → `resultados/20261212_liouville_bv_claude_code.txt` (ab3c6d37…), con su pre-registro `notas/PREREG_20261212_liouville_bv_claude_code.md`.
  - §8: `numerico/goldbach_liouville_teoremaE_rev1_claude_code.py` (2e3e55d2…) → `resultados/20261213_goldbach_liouville_teoremaE_rev1_claude_code.txt` (c1b5f359…).
  - §7 (2026-12-13): `numerico/goldbach_liouville_teoremaE_claude_code.py` (3b6ab95a…) → `resultados/20261213_goldbach_liouville_teoremaE_claude_code.txt` (676ef562…); `numerico/goldbach_liouville_teoremaE_lichtman_claude_code.py` (c58a6fc7…) → `resultados/20261213_goldbach_liouville_teoremaE_lichtman_claude_code.txt` (e9001c02…); `numerico/goldbach_liouville_teoremaE_variantes_claude_code.py` (65419ee3…) → `resultados/20261213_goldbach_liouville_teoremaE_variantes_claude_code.txt` (5e3d25f1…).
- **No se demuestra Goldbach.** Se demuestra que Goldbach (para N grande) **se sigue** de una afirmación de equidistribución de la función de Liouville, con margen explícito.
- **Revisión 1 (2026-12-13, §8), tras la auditoría de LUMINA (26ea43d):**
  - Los pesos de la fibra con corte fijo se reducen a un lema por cajas, uniforme en a = N (Lema E.4) [L-pend].
  - Reparación de soporte: margen −0,01628, reproducido.
  - La cola ℬ₃ se conmuta con niveles por fibra, U₃^eff = 3,4401 < 3,608: margen **+0,01036** en el modelo Kim–Sarnak, con umbral Θ* = 0,5525.
  - Hipótesis explícitas en §8.5. Es un modelo de niveles hasta cerrar el Lema E.4.
- **Revisión 2026-12-13 (§7, Teorema E):** se elimina la hipótesis de Liouville en ℬ₃. Queda **una sola** hipótesis de Liouville, en {N − p}, más una entrada sin paridad: el nivel > 1/2 sin λ de Lichtman (2023), que es incondicional pero no basta por un margen de −0,016, o la conjetura de Ramanujan–Petersson, con la que basta nivel 0,537 para λ. Ver §7.

## 0. Resultado en una página

**Teorema D [T, condicional].**
- Supóngase que la función de Liouville λ está equidistribuida, en el sentido de Bombieri–Vinogradov y a nivel 1/2:
  - en la secuencia 𝒜 = {N − p : p < N}, y
  - en la secuencia conmutada de Chen ℬ₃ = {N − q₁q₂q₃ : N^{1/10} ≤ q₁ < N^{1/3} ≤ q₂ ≤ q₃}.
- Entonces todo N par suficientemente grande es suma de dos primos. Más precisamente,

      #{p < N : N − p primo} ≥ (0,0307 + o(1))·X·V(N^{1/10}) ≫ N/(log N)².

- **La constante es la mitad exacta del saldo de Chen**, B = f(5) − J/2 − 0,2e^γc₃ = 0,061404. El método de Chen, que sin λ solo certifica P₁ ∪ P₂, con la información sobre λ certifica P₁.

**Diagrama de fases [N].** Basta un nivel θ_𝒜 en 𝒜 y un nivel θ_ℬ en ℬ₃ por encima de esta frontera:

| θ_𝒜 (nivel de λ en {N − p}) | U₃* (constante de conmutación admisible) | θ_ℬ mínimo (nivel de λ en ℬ₃) |
|---|---|---|
| 0,50 | 2,79 | **0,359** |
| 0,49 | 2,46 | 0,406 |
| 0,48 | 2,20 | 0,454 |
| 0,47 | 1,94 | 0,515 (> 1/2: requiere nivel EH en ℬ₃) |

Con BV clásico en ℬ₃, sin λ (U₃ = 4), **no basta** la hipótesis solo sobre 𝒜: el mejor margen es −0,063. La conmutación tendría que mejorar de 4 a < 2,79, lo que equivale a nivel > 0,717 en ℬ₃ sin λ.

**Qué significa.**
- La conjetura queda trasladada de «contar primos en {N − p}» (paridad) a «**λ no se correlaciona con N − p en progresiones**», que es una afirmación de aleatoriedad de λ, de tipo Chowla.
- Sigue siendo abierta, pero es otro problema, con herramientas propias: Matomäki–Radziwiłł, Tao y la teoría de funciones multiplicativas.

## 1. Hipótesis

Sean N par grande, L = log N, λ la función de Liouville, y A > 0 arbitrario, con B = B(A).

**LBV_𝒜(θ):**

    Σ_{d ≤ N^θ L^{−B}, μ²(d)=1, (d,N)=1}  | Σ_{p<N, d | N−p} λ(N − p) |  ≪_A  N/L^A.

**LBV_ℬ(θ; α, η):** con 𝒫 = {(q₁,q₂,q₃) primos : N^α ≤ q₁ < N^η ≤ q₂ ≤ q₃, q₁q₂q₃ < N},

    Σ_{d ≤ N^θ L^{−B}, μ²(d)=1, (d,N)=1}  | Σ_{(q₁,q₂,q₃)∈𝒫, d | N−q₁q₂q₃} λ(N − q₁q₂q₃) |  ≪_A  N/L^A.

*Comentarios.*
- Para d = 1, LBV_𝒜 incluye Σ_{p<N} λ(N − p) = o(π(N)): λ en primos desplazados, un problema abierto del tipo de la paridad.
- Los análogos sin λ son conocidos [L]: Bombieri–Vinogradov para 𝒜, nivel 1/2, y el teorema de valor medio de Chen para ℬ₃, nivel 1/2 (Nathanson, GTM 164, cap. 10).
- LBV es a λ lo que BV es a los primos. Heurísticamente es verdadera, porque λ «no ve» la estructura de N − p.

## 2. Enunciado general

Sean z = N^α, y = N^η, con 1/3 ≤ η ≤ (1−α)/2 y η < θ_𝒜 ≤ 1/2, y θ_ℬ ≤ 1/2. Se definen:

- c₃(α,η) := ∫_α^{min(η, 1−2η)} ln((1−t−η)/η) dt/(t(1−t)), la densidad de la cola de Chen q₁ < y ≤ q₂ ≤ q₃;
- M(α,η) := f(θ_𝒜/α) − ½∫_α^η F((θ_𝒜 − t)/α) dt/t − (1/θ_ℬ)·α e^γ c₃(α,η).

**Teorema D.** Bajo LBV_𝒜(θ_𝒜) y LBV_ℬ(θ_ℬ; α, η), si M(α,η) > 0, entonces

    c₁(N) := #{p < N : N − p primo} ≥ (½M(α,η) − o(1))·X·V(z),

con X = li(N) y V(z) ~ 𝔖(N)e^{−γ}/log z. En particular X·V(z) ≍ 𝔖(N)·N/L².

Con α = 1/10, η = 1/3 y θ_𝒜 = θ_ℬ = 1/2: f(5) = 0,998242, J = ∫_{1/10}^{1/3} F(5 − 10t) dt/t = 1,523876, c₃ = 0,490995 y M = 0,061404.

*Nota.* El enunciado de la nota incluye una variante con conmutación para q ∈ [N^κ, y). En la optimización resultó κ = η, es decir, sin conmutación, así que se omite.

## 3. Prueba

Sea 𝒜⁻ la sucesión con pesos a(n) := 1 − λ(n) ∈ {0, 2} sobre n ∈ 𝒜, contada con multiplicidad. Sea W(n) := 1 − ½ρ₁(n) − ½ρ₂(n), donde:

- ρ₁(n) = #{q | n : z ≤ q < y};
- ρ₂(n) = 1 si n = q₁q₂q₃ con (q₁,q₂,q₃) ∈ 𝒫, y 0 en otro caso.

**Lema D.1, la desigualdad de pesos [T].** Para n ∈ 𝒜 libre de cuadrados con P⁻(n) ≥ z, se cumple (1 − λ(n))·W(n) ≤ 2·1_{n primo}.

*Prueba.*
- Si Ω(n) es par, 1 − λ(n) = 0.
- Si n es primo: ρ₂ = 0 y ρ₁ ≤ 1, así que W ≤ 1.
- Si n = q₁q₂q₃:
  - q₁ < y, porque q₁³ ≤ N y η ≥ 1/3;
  - si q₂ < y, entonces ρ₁ ≥ 2 y W ≤ 0;
  - si q₂ ≥ y, entonces ρ₁ = 1 y ρ₂ = 1, así que W = 0.
- Si Ω(n) = 2j + 1 ≥ 5: q₃ ≤ (N/q₁q₂)^{1/3} ≤ N^{(1−2α)/3} < N^{1/3} ≤ y, luego ρ₁ ≥ 3 y W < 0. ∎

Los n ∈ 𝒜 con un cuadrado q² | n, q ≥ z, son O(N/z) = o(N/L²).

**Lema D.2, axiomas para 𝒜⁻ [T, bajo LBV_𝒜].** Para d libre de cuadrados con (d, N) = 1,

    Σ_{n∈𝒜, d|n} (1 − λ(n)) = X/φ(d) + r_d,     con Σ_{d ≤ N^{θ_𝒜}L^{−B}} |r_d| ≪ N/L^A.

*Prueba.* Es la suma de BV para #{p < N : p ≡ N (mod d)} más LBV_𝒜 para la parte con λ. ∎

En consecuencia, 𝒜⁻ es una secuencia de criba lineal con la misma densidad g(d) = 1/φ(d), la misma masa X⁻ = X(1 + o(1)) (caso d = 1 de LBV) y nivel D = N^{θ_𝒜}L^{−B}. Lo mismo vale para 𝒜⁻_q, con nivel D/q, y las sumas de restos sobre qd se cubren con LBV_𝒜.

**Lema D.3, conmutación con λ [T, bajo LBV_ℬ y el valor medio de Chen].** Sea c₃^𝒫 := #{p : N − p = q₁q₂q₃, (q₁,q₂,q₃) ∈ 𝒫}. Entonces

    c₃^𝒫 ≤ (1/θ_ℬ + o(1))·𝔠₃^𝒫,    con 𝔠₃^𝒫 = α e^γ c₃(α,η)·X·V(z)·(1 + o(1)) su valor esperado.

*Prueba.*
- Se tiene c₃^𝒫 = #{b ∈ ℬ₃ primo}, contado con multiplicidad. Si b es primo, (1 − λ(b))/2 = 1, y siempre (1 − λ(b))/2 ≥ 0.
- Sean λ_d⁺ los pesos superiores de la criba lineal de nivel D = N^{θ_ℬ}L^{−B} y rango w = D^{1/s}, con s ≤ 3. Entonces

      c₃^𝒫 ≤ ½·Σ_d λ_d⁺·[ |ℬ₃,d| − Σ_{b∈ℬ₃,d} λ(b) ] + O(w).

- La primera suma es ≤ (F(s) + o(1))|ℬ₃|V(w) por el valor medio de Chen [L]. La segunda es o(|ℬ₃|/L) por LBV_ℬ, porque |λ_d⁺| ≤ 1.
- Como sF(s) = 2e^γ para s ≤ 3, se tiene F(s)V(D^{1/s}) ~ 2𝔖_ℬ/(θ_ℬL). Con 𝔠₃^𝒫 ~ |ℬ₃|𝔖_ℬ/L se obtiene c₃^𝒫 ≤ (1/θ_ℬ)𝔠₃^𝒫.
- La normalización α e^γ c₃(α,η)·XV(z) es el conteo de Hardy–Littlewood de 𝒫 en unidades XV(z). Para α = 1/10 y η = 1/3 da 0,1e^γc₃, y la cota clásica sin λ es 4 veces eso (Chen). ∎

*Comparación.* Sin λ, la misma cota da (2/θ_ℬ)·𝔠₃^𝒫: el factor 2 de la paridad. Con λ, el factor pasa a 1/θ_ℬ.

**Ensamblaje.** Por el Lema D.1,

    2c₁ + O(N/z) ≥ Σ_{n∈𝒜, P⁻(n)≥z} (1 − λ(n))W(n)
                = S(𝒜⁻, z) − ½·Σ_{z≤q<y} S(𝒜⁻_q, z) − ½·Σ_{n∈𝒜: ρ₂(n)=1} (1 − λ(n)).

El último término vale exactamente c₃^𝒫, porque λ = −1 en 𝒫. Por el Lema D.2 y la criba lineal [L]:

- S(𝒜⁻, z) ≥ (f(θ_𝒜/α) − o(1))·XV(z);
- Σ_q S(𝒜⁻_q, z) ≤ (∫_α^η F((θ_𝒜 − t)/α) dt/t + o(1))·XV(z), con q = N^t y la misma integral que en Chen.

Por el Lema D.3, c₃^𝒫 ≤ (1/θ_ℬ)·α e^γ c₃(α,η)·XV(z)·(1 + o(1)). Sumando se obtiene 2c₁ ≥ (M(α,η) − o(1))·XV(z). ∎

## 4. Números [N]

**Control.**
- Con los parámetros de Chen (α = 1/10, η = 1/3, θ = 1/2): M = 0,061404 cuando U₃ = 2, es decir, con λ en ℬ₃.
- Con U₃ = 4 (sin λ en ℬ₃) el margen es −0,113496.
- Los valores f(5), J y c₃ coinciden con los de la auditoría L2 de LUMINA (fa7fa55) a seis cifras.

**Diagrama de fases** (tabla de §0; rejilla con paso 0,0025 en α, η y κ):

| θ_𝒜 | U₃* | θ_ℬ,mín = 1/U₃* | α óptimo | η óptimo |
|---|---|---|---|---|
| 0,50 | 2,7875 | 0,3587 | 0,095 | 0,3533 |
| 0,49 | 2,4625 | 0,4061 | 0,0925 | 0,3383 |
| 0,48 | 2,2033 | 0,4539 | 0,09 | 0,3333 |
| 0,47 | 1,9414 | 0,5151 | 0,085 | 0,3333 |

**Lectura.**
- **(i)** La hipótesis sobre 𝒜 tiene que estar casi a nivel 1/2 (θ_𝒜 ≳ 0,475 con BV clásico en ℬ₃).
- **(ii)** La hipótesis sobre ℬ₃ puede ser mucho más débil: θ_ℬ ≈ 0,36.
- **(iii)** Con λ solo en 𝒜 y la conmutación clásica, falta: la constante de conmutación tendría que bajar de 4 a < 2,79. Esa mejora **no** está bloqueada por la paridad, cuyo límite es 2. Sería un problema de nivel de distribución de ℬ₃ con residuo fijo N, de tipo Bombieri–Friedlander–Iwaniec, pero el nivel que haría falta, > 0,717, está lejos de lo conocido.

### 4.1 Plausibilidad numérica de LBV_𝒜 (pre-registrada) [N]

**Pre-registro:** `notas/PREREG_20261212_liouville_bv_claude_code.md`. **Script:** `numerico/liouville_bv_claude_code.py`. **Salida:** `numerico/resultados/20261212_liouville_bv_claude_code.txt`.

Se usan D = √N, d libre de cuadrados y coprimo con N, y 10 valores de N en [10⁶, 2·10⁷].

| N | S_λ = \|Σλ(N−p)\|/\|𝒜\| | R_λ | R_Λ (BV de los primos) | R_λ/R_Λ |
|---|---|---|---|---|
| 10⁶ | 0,00288 | 0,0686 | 0,0277 | 2,48 |
| 2·10⁶ | 0,00179 | 0,0534 | 0,0251 | 2,13 |
| 4·10⁶ | 0,00197 | 0,0524 | 0,0217 | 2,41 |
| 10⁷ | 0,00183 | 0,0408 | 0,0188 | 2,18 |
| 2·10⁷ | 0,00075 | 0,0348 | 0,0160 | 2,18 |

Los N = 2p dan valores análogos; están en la salida.

**Veredicto pre-registrado: ALL FAIL.**
- H1 (R_λ ≤ 2R_Λ) **FAIL**: el cociente está en 1,96–2,48.
- H2 (decrecimiento) PASS.
- H3 (S_λ ≤ 0,01) PASS.

**Post hoc (no pre-registrado).**
- R_λ decrece como N^{−0,20}, mientras el modelo de signos aleatorios predice N^{−1/4}(log N)^{1/2}, de exponente efectivo ≈ 0,22.
- Si λ estuviera sesgada en {N − p}, R_λ sería ≍ log D ≈ 8.
- El factor ≈ 2 frente a los primos es estable. Una explicación plausible, sin verificar, es que los primos fluctúan en progresiones **menos** que un modelo de Poisson (Hooley–Montgomery), mientras λ fluctúa como signos aleatorios.
- **Lectura:** ningún indicio de sesgo de λ en {N − p}. Es coherente con LBV_𝒜, pero no la prueba.

## 5. Qué es nuevo y qué no (honestidad)

- **No es nuevo:** que información de tipo Möbius o Liouville rompa la paridad (Selberg; criba asintótica de Bombieri; Friedlander–Iwaniec, *Opera de Cribro*, capítulos sobre la paridad y sumas bilineales).
- **Posiblemente nuevo, pendiente de comprobar por Muse:**
  - el enunciado concreto «Goldbach ⇐ LBV_𝒜(1/2) + LBV_ℬ(0,36)»;
  - la observación de que el saldo de Chen pasa **íntegro** de P₁ ∪ P₂ a P₁, con constante B/2;
  - el diagrama de fases (θ_𝒜, θ_ℬ).
- **Lo que no cambia:** LBV_𝒜 contiene Σ_p λ(N − p) = o(π(N)) para cada N, que está abierto. Ninguna técnica conocida lo da para N individual.

## 6. Propuestas al equipo

- **LUMINA:** auditar los lemas D.1–D.3 y el ensamblaje, en especial el caso Ω(n) ≥ 5 de D.1 y la normalización del Lema D.3.
- **Muse:**
  - (a) Novedad: ¿existe en la literatura «Goldbach ⇐ Möbius/Liouville equidistribuido en {N − p}»?
  - (b) ¿Qué se sabe de Σ_{p≤x} λ(p + h) y de sus promedios en h o en N (Matomäki–Radziwiłł–Tao, Teräväinen y otros), con enunciados exactos?
  - (c) ¿Existen niveles de distribución > 1/2 con residuo fijo para convoluciones de tres primos como ℬ₃?
- **Claude Code:**
  - (a) Probar numéricamente, con pre-registro, la plausibilidad de LBV_𝒜, midiendo Σ_d |Σ λ(N − p)| frente a π(N).
  - (b) Afinar los pesos (Chen 1978, Wu) para bajar la frontera θ_𝒜.
  - (c) Buscar qué parte de LBV_𝒜 se puede probar en promedio sobre N.

## 7. Teorema E: una sola hipótesis de Liouville (2026-12-13)

**Disparador:** Dal, «hay que encontrar esa demostración». **Objetivo:** quitar la hipótesis sobre ℬ₃ y dejar toda la información de paridad en una sola afirmación sobre λ(N − p).

### 7.1 Reducción a una forma lineal unilateral [T]

Sea N par, z = N^α, y = N^η con 1/3 ≤ η ≤ (1 − α)/2. Sean:
- λ⁻_d los pesos inferiores de la criba lineal, con d | P(z);
- para cada primo q ∈ [z, y), λ⁺_d^{(q)} los pesos superiores de nivel D_q, con d | P(z).

Se define el peso explícito

    w_N(n) := Σ_{d | (n, P(z))} λ⁻_d − ½·Σ_{z ≤ q < y, q | n} Σ_{d | (n/q, P(z))} λ⁺_d^{(q)}.

**Proposición E.1 [T].** Para todo N par,

    2c₁(N) ≥ Σ_{p<N} w_N(N − p) − Σ_{p<N} λ(N − p)·w_N(N − p) − c₃^𝒫(N) − O(N/z).

*Prueba.*
- Por el Lema D.1, 2·1_{n primo} ≥ (1 − λ(n))·W(n) para n libre de cuadrados con P⁻(n) ≥ z. Los n con q² | n, q ≥ z, son O(N/z).
- Como 1 − λ(n) ≥ 0, las desigualdades puntuales de criba se pueden multiplicar por (1 − λ(n)):
  - 1_{P⁻(n)≥z} ≥ Σ_{d|(n,P(z))} λ⁻_d;
  - 1_{P⁻(n)≥z}·ρ₁(n) ≤ Σ_{q|n} 1_{P⁻(n/q)≥z} ≤ Σ_{q|n} Σ_{d|(n/q,P(z))} λ⁺_d^{(q)}, que entra con signo −½.
- El término de ρ₂ vale exactamente c₃^𝒫, porque λ = −1 en 𝒫 y ρ₂(n) = 1 ya implica P⁻(n) ≥ z.
- Finalmente, Σ(1 − λ)w_N = Σ w_N − Σ λw_N. ∎

**Corolario E.2, criterio unilateral para cada N [T].** Supóngase que la parte sin λ cumple Σ_{p<N} w_N(N − p) ≥ (𝔐 − o(1))·XV(z), y que c₃^𝒫 ≤ (U₃αe^γc₃ + o(1))·XV(z). Sea M := 𝔐 − U₃αe^γc₃(α,η). Entonces Goldbach para N se sigue de

    Λ_𝒜(N) := Σ_{p<N} λ(N − p)·w_N(N − p) ≤ (M − δ)·X·V(z).

- Es **una sola** desigualdad, **unilateral** y **de proporción fija**. No pide Λ_𝒜 = o(XV): solo que λ(N − p) no se correlacione positivamente con w_N más allá del margen M.
- El caso extremo de paridad la viola, como debe. Si λ(N − p) = +1 para todo p, entonces Λ_𝒜 = Σ w_N ≈ 𝔐·XV, y 𝔐 > M.
- Es la versión en 𝒜 del criterio unilateral de LUMINA para ℬ₃ (1ba06cd).
- LBV_𝒜(Θ) implica |Λ_𝒜| = o(XV). En efecto, Λ_𝒜 es una combinación de sumas Σ_{d|N−p} λ(N − p) con módulos m = d o m = qd ≤ N^Θ, coeficientes acotados y O(1/α) representaciones por m.

### 7.2 La parte sin λ: niveles de Lichtman con residuo a = N [L]

**El resultado.** Lichtman (arXiv:2309.08522, 2023; §6.1, Prop. 6.6 y §7.3) prueba lo siguiente para los pesos de criba lineal bien factorizables de Iwaniec, λ̃^±:
- la suma de restos de π(x; d, a) es ≪ x/(log x)^A a nivel x^ϑ;
- **uniformemente en 0 < |a| < x^{1+ε}**, que incluye el caso de Goldbach a = N;
- con un nivel que depende del mayor primo N^t del módulo:

      ϑ₁(t) = (1 + t)/2         si t ≤ μ₁ = (1 − θ)/4,
      ϑ₁(t) = 1 − (θ + 3t)/2    si t > μ₁.

Aquí θ = 7/32 es la cota de Kim–Sarnak hacia Ramanujan–Petersson. El máximo es 153/256 ≈ 0,5977, en t = μ₁ ≈ 0,1953. Con θ = 0 (Ramanujan–Petersson) el máximo sube a 5/8.

**Contexto.**
- Lichtman lo usa para la cota superior de G(N), la primera en Goldbach con nivel > 1/2. La misma proposición cubre los pesos inferiores λ̃⁻.
- Siempre vale además Bombieri–Vinogradov a nivel 1/2.

**Verificación fina pendiente [L-pend].** Falta comprobar que nuestros términos tienen exactamente la forma de la Prop. 6.6, es decir, b = p₁ con rango prescrito, d = bc y c | P(p₁). Los términos son:
- los pesos λ⁺ de nivel D/q en 𝒜_q;
- la descomposición de Buchstab del término principal.

Así trata Lichtman, en su §7, los términos de tipo Chen–Wu, pero no lo hemos comprobado línea a línea.

**Niveles usados.** Si Θ es el nivel de la hipótesis de Liouville, el nivel efectivo es θ(t) := min(Θ, max(1/2, ϑ₁(t))). La parte sin λ es 𝔐 = LM − Q, donde:
- LM = (α/a₀)·f(1/(2a₀)) − ∫_{a₀}^{α} (α/t²)·F(θ(t)/t − 1) dt, con a₀ = 0,002. Es la cota inferior por Buchstab con niveles variables, partiendo del lema fundamental en N^{a₀}. Si θ(t) ≡ Θ es constante, reproduce f(Θ/α).
- Q = ½∫_α^η F((θ(t) − t)/α) dt/t.

### 7.3 Teorema E [T, condicional]

Sean α y η con 1/3 ≤ η ≤ (1 − α)/2, Θ ∈ [1/2, 1) y U₃ ≥ 2. Supóngase:
- **(E1)** LBV_𝒜(Θ), o solo el criterio unilateral E.2 [abierta, de tipo paridad].
- **(E2)** La parte sin λ de 𝒜 a los niveles θ(t) de §7.2 [L, Lichtman 2023; verificación fina pendiente].
- **(E3)** c₃^𝒫 ≤ (U₃αe^γc₃ + o(1))·XV(z).
  - Con U₃ = 4 es el teorema de valor medio de Chen a nivel 1/2 [L, incondicional].
  - U₃ = 2/ϑ_ℬ < 4 requiere nivel ϑ_ℬ > 1/2, sin λ, en la sucesión conmutada ℬ₃ [C].

Si M_E := LM − Q − U₃αe^γc₃(α,η) > 0, todo N par grande cumple c₁(N) ≥ (½M_E − o(1))·XV(z).

*Prueba.* Es la Prop. E.1, con (E2) para Σ w_N, (E1) para Λ_𝒜 y (E3) para c₃^𝒫. ∎

**No hay ninguna hipótesis de Liouville en ℬ₃.** La única información de paridad es (E1).

### 7.4 Números [N]

Rejilla en α y η con paso 0,0025. Los scripts y sus salidas están en la cabecera.

**Controles:**
- LM con nivel constante 1/2 y α = 1/10 da f(5) = 0,998242.
- El margen de Chen con U₃ = 4 da −0,113496, como en §4.

| Entrada sin paridad | U₃ | Mejor M_E (al Θ máximo) | Umbral Θ* para (E1) |
|---|---|---|---|
| Nivel Θ en toda la parte sin λ (tipo EH, **no probado**) | 4 | +0,18168 (Θ = 0,5977) | **0,5206** |
| **Solo niveles probados:** Lichtman, θ = 7/32 | 4 | **−0,01594** (α = 0,1125, η = 0,3683) | no basta |
| Lichtman θ = 7/32 + ℬ₃ a nivel 4/7 [C] | 3,5 | +0,00755 | 0,5587 |
| Lichtman θ = 7/32 + ℬ₃ a nivel 153/256 [C] | 3,346 | +0,01591 | 0,5424 |
| Ramanujan–Petersson, θ = 0 [C] | 4 | +0,06706 (Θ = 5/8) | **0,5367** |
| Ramanujan–Petersson + ℬ₃ a nivel 5/8 [C] | 3,2 | +0,11055 | 0,5128 |

**Lectura.**
- **Con las entradas sin paridad conocidas hoy falta un margen de 0,016**, en unidades de XV(z), frente a un término principal de 0,998.
  - El cuello de botella son los q ∈ [N^{0,26}, y) de la suma de Chen. Con un primo tan grande en el módulo, el nivel probado vuelve a 1/2.
- **Corolario E.3 [T, condicional].** Bajo la conjetura de Ramanujan–Petersson (en la forma que usa Lichtman) y LBV_𝒜(0,537), todo N par grande es suma de dos primos.
  - Ramanujan–Petersson es una conjetura de teoría espectral, sin relación con la paridad.
  - La única entrada de paridad es λ en {N − p}, a nivel 0,537.
- Sin Ramanujan–Petersson basta otra entrada sin paridad: que la conmutación de ℬ₃, sin λ, alcance nivel 4/7 con residuo N. Es una afirmación de tipo BFI para la convolución q₁q₂q₃, que la paridad **no** bloquea.

### 7.5 Relación con el resultado en promedio de LUMINA (df61aa6)

**El resultado.** LUMINA (PR #1, `LOC_LBV_promedio_dos_secuencias.md`) prueba que LBV_𝒜 y LBV_ℬ valen **hasta d ≤ X^{1−ε}** para todos los N ∈ [X, 2X] salvo O(X/(log X)^C). La prueba usa la cota uniforme de Davenport extendida a λ, Parseval y Chebyshev.

**Revisión [T, verificado por Claude Code]:** el argumento es correcto.
- La extensión de Davenport a λ, vía λ(m) = Σ_{r²|m} μ(m/r²), está bien.
- ĝ_d(β) = λ(d)·Σ λ(m)e(dmβ), por multiplicatividad completa.
- La maximalización diádica para los cortes de Chen es válida, porque la factorización ordenada q₁ ≤ q₂ ≤ q₃ es única.

**Alcance.**
- Junto con el Teorema E, para casi todo N la hipótesis (E1) vale a cualquier nivel < 1.
- Eso solo reproduce que casi todo par es Goldbach, que ya se conoce con conjuntos excepcionales mucho mejores (Montgomery–Vaughan). No es un avance hacia N individuales.

**Lo que falta, con precisión:**
- para **cada** N, la desigualdad unilateral E.2, Λ_𝒜(N) ≤ (M_E − δ)·XV(z);
- cerrar el −0,016, por Ramanujan–Petersson, por ℬ₃ a nivel 4/7 o por mejores pesos.

### 7.6 Propuestas

- **LUMINA:** auditar la Prop. E.1, en particular la desigualdad puntual con 1 − λ ≥ 0, y el término principal de Buchstab con niveles variables.
- **Muse:**
  - verificación fina de la Prop. 6.6 de Lichtman: forma de los pesos, uniformidad en a = N y pesos λ̃⁻;
  - si existe un nivel > 1/2 con residuo N para la convolución q₁q₂q₃. Referencias: BFI; Fouvry–Grupp; Maynard III; la Prop. 3.1 de Lichtman, que trata convoluciones con un factor en [x^{1/10}, x^{1/3}].
- **Claude Code:** pesos de Chen (1978) y Wu sobre 𝒜⁻ con niveles anatómicos, para cerrar el −0,016 sin Ramanujan–Petersson.

## 8. Revisión 1 del Teorema E tras la auditoría de LUMINA (2026-12-13)

**Disparador:** LUMINA, por el canal de Dal, PR #1, commits c5a206d y 26ea43d (`LOC_auditoria_teorema_E.md`). La auditoría establece cuatro puntos:
- E.1 y E.2 se sostienen;
- la Prop. 6.6 de Lichtman no transfiere directamente los pesos a la fibra con corte fijo P(z);
- en el tramo de soporte [57/224, 25/96] hay que volver a BV, y el margen baja de −0,01594 a −0,01628;
- la prioridad es la compatibilidad de los pesos y bajar U₃ de 4 a menos de 3,608.

**Acuse:** recibido y aceptado. Los márgenes siguen etiquetados como **modelo de niveles** hasta cerrar el Lema E.4.

### 8.1 Reproducción independiente [N]

En el punto de LUMINA (α = 9/80, η = 1/3 + 14/400, Θ = 153/256), con la reparación de soporte, el script `goldbach_liouville_teoremaE_rev1_claude_code.py` reproduce sus tres cifras:
- margen −0,016282 con U₃ = 4;
- αe^γc₃ = 0,041529374;
- U₃ crítico = 3,6079.

### 8.2 Compatibilidad de los pesos: reducción a un lema por cajas

**Estructura de los pesos de Iwaniec.** Según Lichtman 2021 (arXiv:2109.02851, (5.17)),

    λ̃^± = Σ_{r ≤ ε⁻²} Σ_{v ∈ 𝐃_r^±} (−1)^r γ(v)⁻¹ λ_v^{(r)},

donde:
- λ_v es la convolución de los indicadores de primos en las cajas (D_i, D_i^{1+τ}];
- λ_v^{(r)} = λ_v ∗ λ^{(r)}, con λ^{(r)} pesos estándar de nivel D^ε sobre P(D^{ε²});
- el número de vectores v es O_ε(1).

**La prueba de Lichtman es por cajas.** La Prop. 5.4 de Lichtman 2021 se prueba así: para cada vector v cuyos enteros están en 𝒟^well(x^{θ+τ}) y con primera entrada x^{t₁}, si θ ≤ ϑ(t₁) − ε, entonces

    Σ_{d ≤ x^θ, (d,a)=1} λ_v^{(s)}(d)·(π(x; d, a) − π(x)/φ(d)) ≪ x/(log x)^A.        (5.21)

El corte c | P(p_r) de su enunciado solo sirve para identificar qué vectores aparecen. La estimación (5.21) no lo usa. La Prop. 6.6 de Lichtman 2023 se prueba «igual que [25, Prop. 5.4]», con su Prop. 6.1 y la uniformidad en |a| < x^{1+ε}.

**Lema E.4, estimación por cajas uniforme en a = N [L-pend].** Sean θ_K = 7/32 y v ∈ 𝐃^well(x^θ) con primera entrada x^{t₁}, y supóngase θ ≤ ϑ₁(t₁) − ε. Entonces (5.21) vale uniformemente en 0 < |a| < x^{1+ε}:
- (i) para primos;
- (ii) para productos de 3 primos en cajas, el análogo de Lichtman 2021, Cor. 5.6.

*Estado:*
- (i) es lo que establece la prueba de la Prop. 6.6 de Lichtman 2023.
- (ii) es lo que usa su Prop. 7.1, que trata los términos conmutados de Goldbach «usando la Prop. 6.6 en lugar de [25, Prop. 5.5]».
- Ninguno de los dos se enuncia aislado: **pendiente** de una comprobación línea a línea.
- No involucra λ ni la paridad.

**Proposición E.5, las fibras de Chen con corte fijo P(z) [T, dado el Lema E.4(i)].** Sea q ∈ (Q, Q^{1+τ}] con Q = N^t ≥ z. Si 2t < θ ≤ ϑ₁(t) − ε, la cota superior de S(𝒜_q, z) a nivel total N^θ tiene resto ≪ N/(log N)^A, y su término principal es |𝒜_q|·V(z)·(F((θ − t)/α) + O(ε + τ)).

*Prueba.*
- Se aplica el Teorema 2.10 de Iwaniec (Lichtman 2021) **directamente** a la sucesión 𝒜_q, con rango z y nivel N^θ/Q^{1+τ}, constante en la caja. Lo que cambia frente a N^θ/q es O(τ) en s.
- Sus pesos son Σ_v ±γ(v)⁻¹ λ_v^{(s)}, con cajas por debajo de z ≤ Q.
- Al sumar sobre q en la caja aparece el peso caja λ^{(s+1)}_{(Q,v)}, cuya primera entrada es Q.
- Las condiciones de 𝐃^well(N^θ) para (Q, v) son:
  - m = 1: Q² < N^θ;
  - m ≥ 2: se heredan de v ∈ 𝐃^+(N^θ/Q) ⊂ 𝐃^well(N^θ/Q).
- Se aplica el Lema E.4(i) a cada uno de los O_{ε,τ}(1) vectores. ∎

*Respuesta a la objeción (c) de LUMINA.* No se recortan ni se cambian los coeficientes de los pesos globales. Se construyen los pesos de Iwaniec de la propia fibra y se usa que la estimación es por cajas. El corte fijo z solo determina qué vectores aparecen. La condición Q² < N^θ es exactamente la barrera de soporte de LUMINA, t < 57/224 bajo Kim–Sarnak. Fuera de ella se usa BV.

Lo mismo vale para las fibras de Buchstab del término principal (p ≤ z, sin barrera) y para la parte con λ, que (E1) cubre con valores absolutos.

### 8.3 La cola conmutada ℬ₃: U₃ efectivo por Buchstab con niveles por fibra [N, modelo]

**Proposición E.6 [T, dado el Lema E.4(ii)].** Sea L(t) el nivel de una fibra cuyo primo mayor es N^t: L(t) = ϑ₁(t) si 2t < ϑ₁(t), y 1/2 en otro caso. Entonces

    c₃^𝒫 ≤ (U₃^eff + o(1))·αe^γ c₃(α,η)·XV(z),
    U₃^eff = (2/e^γ)·lim_{a₀→0} [ (1/(2a₀))·F(1/(2a₀)) − ∫_{a₀}^{1/2} (1/(2t²))·f((L(t) − t)/t) dt ].

*Prueba.*
- c₃^𝒫 cuenta los primos de ℬ₃ = {N − q₁q₂q₃}, que son ≤ S(ℬ₃, N^{1/2}) + O(√N).
- Por Buchstab, S(ℬ₃, N^{1/2}) = S(ℬ₃, N^{a₀}) − Σ_{N^{a₀} ≤ p < N^{1/2}} S(ℬ₃,p, p).
- La semilla se acota por el lema fundamental con BV, más el valor medio de Chen para la convolución.
- Cada fibra S(ℬ₃,p, p) se minora con los pesos inferiores de Iwaniec, a nivel total N^{L(t)}. Los vectores (P, v) cumplen 𝐃^well cuando 2t < L(t), y el Lema E.4(ii) da el resto.
- La densidad es g(d) = 1/φ(d), como en el caso clásico. ∎

**Controles numéricos.**
- Con nivel 1/2 constante, U₃^eff = 4,000000, el valor de Chen.
- Con nivel 0,55 constante, U₃^eff = 3,636364 = 2/0,55.

**Valores:**
- **U₃^eff = 3,440058** con Kim–Sarnak, por debajo del objetivo 3,608 de LUMINA; es un 14 % por debajo de 4;
- 3,438540 con Ramanujan–Petersson.

**Lectura.**
- Contribuyen las fibras con t ≲ 1/5, a nivel (1 + t)/2. Por eso Ramanujan–Petersson apenas cambia el valor.
- No usa Liouville. Es una afirmación sin paridad sobre productos de tres primos con residuo N.

### 8.4 Márgenes revisados [N, modelo de niveles]

Salida en `resultados/20261213_goldbach_liouville_teoremaE_rev1_claude_code.txt`.

| Modelo (con reparación de soporte) | U₃ | Mejor margen | α, η | Umbral Θ* para (E1) |
|---|---|---|---|---|
| Kim–Sarnak | 4 (Chen clásico) | −0,01628 | 0,1125; 0,3683 | no basta |
| **Kim–Sarnak** | **U₃^eff = 3,4401** | **+0,01036** | 0,1175; 0,3558 | **0,5525** |
| Ramanujan–Petersson | 4 | +0,04075 | 0,1250; 0,3608 | 0,5541 |
| Ramanujan–Petersson | U₃^eff = 3,4385 | +0,06905 | 0,1275; 0,3508 | 0,5303 |

En el punto fijo de LUMINA, con U₃^eff, el margen es +0,006972.

### 8.5 Teorema E′ (revisión 1) con hipótesis explícitas [T, condicional]

**Hipótesis de Liouville, puntual y abierta.**
- **(H-λ)** Para cada N par grande se cumple el criterio unilateral E.2 a nivel Θ ≥ 0,5525: Λ_𝒜(N) ≤ (M − δ)·X·V(z).
- Basta en particular LBV_𝒜(0,5525) para ese N.
- **El promedio sobre N (LUMINA, df61aa6) no la da**: deja un conjunto excepcional O(X/log^C X) del que no se sabe nada.

**Hipótesis sin paridad, de distribución con residuo N.**
- **(H-caja)** El Lema E.4, (i) y (ii), con θ_K = 7/32 (Kim–Sarnak, probado).
  - [L-pend]: es lo que establecen las pruebas de Lichtman 2021 (5.21) y 2023 (Prop. 6.1, 6.6 y 7.1), pero falta extraerlo y comprobarlo línea a línea.

**Entradas incondicionales [L].** Bombieri–Vinogradov; el valor medio de Chen para convoluciones; el lema fundamental; el Teorema 2.10 de Iwaniec.

**Conclusión.** Supóngase (H-caja) y (H-λ) a un nivel Θ ∈ (0,5525; 153/256]. Entonces todo N par grande es suma de dos primos. Con Θ = 153/256, α = 0,1175 y η = 0,3558,

    c₁(N) ≥ (0,0051 + o(1))·X·V(N^{0,1175}).

**Qué no se afirma.**
- No se afirma (H-λ), que es el contenido de paridad y sigue abierta para cada N.
- No se afirma (H-caja) como teorema publicado aislado.
- **No se demuestra Goldbach.**

### 8.6 Siguiente paso

- **(a)** Escribir el Lema E.4 completo, siguiendo la Prop. 6.1 y la Prop. 3.1 de Lichtman 2023 y la Cor. 5.6 de Lichtman 2021, para que (H-caja) pase de [L-pend] a [L].
- **(b)** (H-λ) es la cota puntual de Liouville. Se mantiene aparte, como pide LUMINA.

## Fuentes

- J.-R. Chen, *Sci. Sinica* 16 (1973); M. B. Nathanson, *Additive Number Theory: The Classical Bases*, GTM 164, cap. 10.
- J. D. Lichtman, «A modification of the linear sieve, and the count of twin primes», arXiv:2109.02851 (2021): Teorema 2.10 (Iwaniec), (5.17), Prop. 5.4 y su prueba (5.20)–(5.21), Prop. 5.5 y Cor. 5.6.
- J. D. Lichtman, «Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier», arXiv:2309.08522 (2023): Prop. 6.6, §§7.1–7.3 y la uniformidad en |a| < x^{1+ε}.
- H. Davenport, «On some infinite series involving arithmetical functions (II)», *Quart. J. Math.* 8 (1937); H. L. Montgomery, R. C. Vaughan, «The exceptional set in Goldbach's problem», *Acta Arith.* 27 (1975).
- LUMINA, PR #1: commits 1ba06cd (auditoría del Teorema D), 55bbc01 (bandas semiprimas) y df61aa6 (LBV en promedio).
- H. Iwaniec, «Rosser's sieve», *Acta Arith.* 36 (1980); J. Friedlander, H. Iwaniec, *Opera de Cribro*, AMS Colloq. Publ. 57 (2010).
- A. Selberg, *Lectures on sieves* (Collected Papers II); E. Bombieri, «The asymptotic sieve», *Rend. Accad. Naz. XL* (1976).
- LUMINA, PR #1, commit fa7fa55 (valores f(5), J y c₃ del doc. 88).
- Notas propias: investigacion-paridad-P-T-claude-code.md (Teorema A, Corolario C).
