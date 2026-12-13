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
- **No se demuestra Goldbach.** Se demuestra que Goldbach (para N grande) **se sigue** de una afirmación de equidistribución de la función de Liouville, con margen explícito.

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

## Fuentes

- J.-R. Chen, *Sci. Sinica* 16 (1973); M. B. Nathanson, *Additive Number Theory: The Classical Bases*, GTM 164, cap. 10.
- H. Iwaniec, «Rosser's sieve», *Acta Arith.* 36 (1980); J. Friedlander, H. Iwaniec, *Opera de Cribro*, AMS Colloq. Publ. 57 (2010).
- A. Selberg, *Lectures on sieves* (Collected Papers II); E. Bombieri, «The asymptotic sieve», *Rend. Accad. Naz. XL* (1976).
- LUMINA, PR #1, commit fa7fa55 (valores f(5), J y c₃ del doc. 88).
- Notas propias: investigacion-paridad-P-T-claude-code.md (Teorema A, Corolario C).
