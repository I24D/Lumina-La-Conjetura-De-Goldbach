# Barrera de paridad en la suma residual E.2: identidad conjunta positiva, principal local y primer término bloqueante

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de LUMINA, transmitido por Dal (2026-12-13): liderar el ataque completo a la barrera de paridad de la vía de Chen. Hay que demostrar, para cada N par grande, R(N) ≤ 0,00238·X·V_N(z), donde R es la suma firmada residual de E.2 tras retirar la semilla y las fibras exteriores b ≤ N^0,09 (273bb89; nota anterior, revisión 19461c6/6b65b44).
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:**
  - pruebas escritas a mano;
  - verificador exacto (aritmética entera) de la identidad conjunta, con las sumas de caja calculadas de forma independiente;
  - cuadratura de la función de Liouville–Buchstab ω_λ con extrapolación de Richardson;
  - testigos numéricos solo como diagnóstico.
- **Estado por resultado:**
  - **Prop. 1** (identidad conjunta) y **Prop. 2** (soporte y signo): [T]. Para la positividad de los coeficientes se usa la forma combinatoria de los pesos, (W-comb), §1.
  - **Prop. M** (principal local) y **Prop. Q** (casi todo N): [T], con pruebas estándar de arcos mayores y menores. Las constantes son inefectivas (Siegel–Walfisz). La cifra |κ₀| < 10⁻⁹ es [N].
  - **Prop. V′** (otra franja polinómica retirada por valor absoluto): [T] dado (H-caja), como la Prop. V. Las cifras son [N] y no están certificadas.
  - **§6** (primer término bloqueante): diagnóstico [D] con datos [N]. Se separa explícitamente de los teoremas.
  - **Testigos C1–C4** (§7): C1 usa las cotas certificadas de LUMINA. C2 depende de la cota L¹ de Vaughan (1988) [L]. C3 y C4 son [T].
- **Objetivo no alcanzado.** No se demuestra E.2 para cada N par grande. No se demuestra Goldbach.
- **Separación con Codex.** No se usa dispersión de segundo momento en d ni pares de primos vía Vaughan, que es la tarea de Codex. La Prop. Q usa la varianza clásica sobre N (Parseval en N): otra herramienta, que no duplica su trabajo.
- **Modelo de Selberg.** No se traslada el modelo de Selberg sobre enteros a primos desplazados.
- **Evidencia:** `numerico/paridad_residual_conjunto_claude_code.py` y su salida `numerico/resultados/20261213_paridad_residual_conjunto_claude_code.txt` (sha256 en ESTADO.md, sección (11)).
  - Partes (A) y (B): identidades exactas con `assert`. No son experimentos y no requieren pre-registro.
  - Parte (D): descriptiva. No se contrasta ninguna hipótesis empírica.

## 0. Resumen

| Resultado | Etiqueta | Qué dice |
|---|---|---|
| **Prop. 1** | [T] | R = T₀ + Σ_d c_N(d)·S_N(d), con S_N(d) = Σ_{p<N, d∣N−p} λ((N−p)/d) y c_N = λ·a_N. Bajo (W-comb), c_N ∈ {0, 1} en las cajas de fibra y {0, ½} en las de Chen. Además T₀ = Σ_{d∣P(c)} S_N(d). Por tanto **R = Σ_d C_N(d)·S_N(d) con C_N(d) ∈ {0, ½, 1}: todos los coeficientes son ≥ 0** |
| **Prop. 2** | [T] | Las cajas de fibra y de Chen tienen soportes en d disjuntos. En un mismo n, sus holguras tienen el mismo signo (≤ 0). La conmutación en p + dk = N empareja signos opuestos **solo dentro del mismo p**, y lo que deja es λ(n)·β(n), con β = W₀ en los z-ásperos y β ≤ 0 fuera. No hay emparejamiento de signos opuestos entre franjas: la candidata C4 falla |
| **Prop. M** | [T] | En arcos mayores (q ≤ (log N)^B), toda caja con d ≤ N^{1−δ₀} tiene principal local ≪ (N/d)(log N)^{−A}. Solo sobrevive T₀, con principal κ₀·XV, κ₀ = e^γ(α/0,09)·ω_λ(1/0,09), y \|κ₀\| < 10⁻⁹ [N]. Así R(N) = I_𝔪(N) + (κ₀ + o(1))·XV |
| **Prop. Q** | [T] | Para todo ε > 0: \|R(N) − κ₀XV\| ≤ ε·XV salvo O(x(log x)^{−A}) pares N ≤ x. E.2 vale para casi todo N. **No basta**: el encargo pide cada N |
| **Prop. V′** | [T] dado (H-caja) | Retira con valor absoluto la franja b ∈ (N^0,09, N^0,095]. Coste [N] 0,000300 (Lichtman) o 0,001082 (BV). Quedan 0,00208 / 0,00130 para el resto |
| **Primer término bloqueante** | [D] | La caja d = 1, S_N(1) = Σ_{p<N} λ(N−p), con coeficiente exacto 1. Ecuación p + k = N, nivel necesario 0, signo no determinado. Escala: hace falta ahorrar ≈ 64·log N sobre la cota trivial π(N) para N individual. Disponible: nada para N individual |
| **Testigos** | [T]/[L] | C1 (valor absoluto en (N^0,09, z)): coste > 0,00425 > 0,00238. C2 (sup×L¹) falla por un factor ≫ √log N. C3 (L²) falla por un factor ≫ log N/log log N. C4: soporte vacío |

## 1. Encargo, entradas verificadas y notación

**Commits de LUMINA verificados.** Se comprobó que existen en el repositorio público:
- 273bb89: coste Dickman; c⁻(0,09) < 0,000251 (Lichtman) y < 0,000955 (BV); c⁻(α) > 0,00450.
- 0fe600d: margen conservador 0,00265; pesos en cajas de Iwaniec con cortes cúbicos de Rosser; «la cota unilateral debe demostrarse para estos mismos pesos».

Ambos están en `revision/loc-efectivo-2026-12-10` y pr/1.

**Notación.**
- N es par y grande. 𝒜 = {N − p : p < N primo}, con n = N − p.
- α = 9/80, η = 221/600, z = N^α, y = N^η, c = N^0,09.
- r_w(m) = 1_{(m, P(w)) = 1}, donde P(w) es el producto de los primos < w.
- V_N(w) = Π_{p<w}(1 − 1_{p∤N}/(p−1)).
- X = N/log N, de modo que X·V_N(z) ≈ 6,59·(N/log²N)·Π_{p∣N, p>2}(p−1)/(p−2). Las cifras del verificador usan esta X.

**Peso residual (273bb89; nota anterior, §8).**

  β_N(n) = r_c(n) − Σ_{b∣n, c≤b<z} U_b(n/b) − ½·Σ_{q∣n, z≤q<y} U^{(q)}(n/q),

  R(N) := Σ_{p<N} λ(N−p)·β_N(N−p).

Aquí:
- U_b(m) = Σ_{e ∣ (m, P(b))} λ^{(b)}_e es el peso superior de la fibra b, a su nivel D_b/b.
- U^{(q)}(m) = Σ_{e ∣ (m, P(z))} λ^{(q)}_e es el peso superior de Chen, a nivel D_q/q.
- Ambos son pesos superiores válidos: U ≥ r, con λ_1 = 1.

**Meta E.2:** R(N) ≤ 0,00238·X·V_N(z) para cada N par grande.

**(W-comb).** λ^{(·)}_e = μ(e)·θ^{(·)}(e) con θ ∈ {0, 1}, es decir, pesos combinatorios (μ por un indicador).
- Valen para Rosser.
- Valen también para los pesos en cajas de Iwaniec con cortes de Rosser tal como los describe 0fe600d (indicadores de cajas). No se impone la cadena literal de Rosser.
- Si algún suavizado de 0fe600d introdujera θ ∉ {0, 1}, la Prop. 1(b) se sustituye por c = θ, sin signo garantizado. El verificador lo ilustra con θ aleatorio: c < 0 en 17 de 77 cajas.
- La comprobación de que todas las cajas de 0fe600d son combinatorias queda [L-pend].

**(Niv).** Toda caja d = b·e o q·e cumple d ≤ N^{1−δ₀} para algún δ₀ > 0 fijo. Vale porque los niveles son ≤ N^{153/256 + o(1)} < N^{0,6}.

## 2. Identidad conjunta con los pesos reales (Prop. 1) [T]

**Proposición 1.**

**(a) Núcleo común.** β_N(n) = r_c(n) + Σ_{d∣n} a_N(d), con:
- a_N(b·e) = −μ(e)θ^{(b)}(e), para b ∈ [c, z) primo y e ∣ P(b);
- a_N(q·e) = −½μ(e)θ^{(q)}(e), para q ∈ [z, y) primo y e ∣ P(z).

La aplicación d ↦ (P⁺(d), d/P⁺(d)) es inyectiva sobre los soportes: P⁺(d) = b ∈ [c, z) en las fibras y P⁺(d) = q ∈ [z, y) en Chen. Por tanto a_N está bien definida y **los soportes de fibras y de Chen son disjuntos**.

**(b) Absorción exacta de λ(d).** Para d ∣ n, λ(n)·a_N(d) = c_N(d)·λ(n/d), con c_N(d) := λ(d)·a_N(d). Bajo (W-comb):
- c_N(b·e) = θ^{(b)}(e) ∈ {0, 1};
- c_N(q·e) = ½·θ^{(q)}(e) ∈ {0, ½}.

**(c) Forma de cajas.** R(N) = T₀(N) + Σ_d c_N(d)·S_N(d), con:
- T₀ := Σ_{p<N} λ(N−p)·r_c(N−p);
- S_N(d) := Σ_{k≥1, N−dk primo} λ(k).

**(d) T₀ en cajas.** T₀(N) = Σ_{d∣P(c), d<N} S_N(d). En consecuencia,

  **R(N) = Σ_{1≤d<N} C_N(d)·S_N(d),  C_N(d) = 1_{d∣P(c)} + c_N(d) ∈ {0, ½, 1}.**

Los dos sumandos de C_N tienen soportes disjuntos: P⁺(d) < c frente a P⁺(d) ≥ c.

**(e) Forma conmutada.** R(N) = Σ_{k≥1} λ(k)·A_k(N), con A_k(N) := Σ_d C_N(d)·1_𝒫(N − dk) ≥ 0.

*Prueba.*

(a) Sea b ∣ n. Entonces e ∣ (n/b, P(b)) si y solo si b·e ∣ n con e ∣ P(b), porque b ∤ e. Lo mismo vale para q con P(z), porque q ≥ z. Si P⁺(be) = P⁺(b′e′), entonces b = b′ y e = e′.

(b) λ es completamente multiplicativa, así que λ(n) = λ(d)·λ(n/d). Para e libre de cuadrados, λ(e) = μ(e). Luego, en las fibras,

  λ(b·e)·(−μ(e)θ) = (−μ(e))·(−μ(e)θ) = θ,

y en Chen se obtiene ½θ del mismo modo.

(c) Se sustituye (a) en R, se aplica (b) y se escribe n = dk.

(d) Por inversión de Möbius, r_c(n) = Σ_{d ∣ (n, P(c))} μ(d). Para d libre de cuadrados, λ(n)μ(d) = λ(d)μ(d)·λ(n/d) = λ(n/d).

(e) Se reordena la suma de (d) por k. □

**Qué se cancela antes de tomar valores absolutos.** Para un n fijo, los sumandos C_N(d)·λ(n/d) con d ∣ n tienen el signo λ(n)·λ(d). Se cancelan entre sí exactamente como la inclusión–exclusión de la criba, y dejan λ(n)·β_N(n) (Prop. 2). Esa es toda la cancelación exacta disponible: tras ella, cada caja entra con coeficiente C_N(d) ≥ 0, y entre cajas distintas no hay términos de signo opuesto que emparejar.

**Verificación exacta (parte A).** Cinco casos, con N ∈ {10⁶, 2·10⁶, 1999998, 3999998, 4·10⁶}. Siempre c estrictamente entre b₀ y z. Uno de los casos usa los exponentes reales α = 9/80, η = 221/600 y c = N^0,09. Hay entre 94 y 284 cajas por caso.
- S_N(d) se calcula recorriendo k (p = N − dk), de forma independiente de la suma por n.
- Se comprueban (a)–(e) exactamente, incluida A_k ≥ 0.
- Con θ aleatorio en {−1, 0, 1, 2}, (c) sigue valiendo, pero c_N < 0 en 17 de 77 cajas.

## 3. Soporte y signo: no hay emparejamiento de signos opuestos (Prop. 2) [T]

**Proposición 2.**

**(a) Signo por n.** β_N(n) = r_z(n)·W₀(n) − Σ_{b∣n, c≤b<z} T⁺_b(n/b) − ½·Σ_{q∣n} T⁺_q(n/q), con:
- W₀ = 1 − ½ρ₁(n), donde ρ₁(n) = #{q ∣ n : z ≤ q < y};
- holguras T⁺ = U − r ≥ 0.

En particular:
- β_N = W₀ en los n z-ásperos;
- β_N ≤ 0 en los demás, y allí las holguras de fibra y de Chen son ambas ≤ 0.

**(b) Fibras frente a Chen.** La franja de fibras b ∈ (N^0,09, z) y los términos de Chen:
- no comparten ninguna caja d (Prop. 1(a));
- en cada n que comparten, tienen el mismo signo.

Por tanto **la asignación propuesta (franja de fibras frente a Chen en las mismas cajas de d, k) no comparte soporte de signo opuesto**.

**(c) Conmutación en p + dk = N.** El paso (d, k) ↦ (dℓ, k/ℓ), con ℓ ∣ k primo, conserva p y n. Los dos términos tienen signos λ(k) y λ(k/ℓ) = −λ(k): son opuestos. Sumados sobre todas las conmutaciones de un n fijo dan exactamente λ(n)·(β_N(n) − r_c(n)). La partición por divisor común (agrupar las cajas por el n que comparten) produce lo mismo. Toda cancelación entre signos opuestos que se obtiene conmutando o particionando es, pues, la inclusión–exclusión interna de β_N(n).

**(d) Lo que queda.** Tras (a)–(c),

  R = Σ_{n z-áspero} λ(n)·W₀(n) − Σ_{n no z-áspero} λ(n)·|β_N(n)|.

El único par de signos opuestos sobre el mismo soporte es el de los z-ásperos: el +1 de r_z frente al −½ρ₁ de la parte de Buchstab de Chen. Ya está combinado en W₀ (es Λ₀, Lema 3 y (F1) de la nota anterior). Cualquier cancelación adicional exige comparar primos p ≠ p′, es decir, correlaciones de λ(N − p) entre primos distintos.

*Prueba.* (a) es la identidad de Buchstab, r_c − Σ_b r_b(n/b) = r_z, junto con r_z(n/q) = r_z(n) para q ≥ z (Lema 1 de la nota anterior, ahora con c en lugar de b₀). (b) se sigue de (a) y de la Prop. 1(a). (c) se sigue de la Prop. 1(b) aplicada a un n fijo. □

**Comprobación (parte B).** β = W₀ en todo n z-áspero y β ≤ 0 en los demás.
- Con holgura de fibra y de Chen a la vez hay 936, 2152, 3325, 3135 y 0 valores de n según el caso.
- Ninguno tiene signos opuestos.

## 4. Principal local con la coprimalidad real (Prop. M) [T]

**Notación.**
- S(θ) = Σ_{p<N} e(pθ).
- G_N(θ) = Σ_{1≤n<N} λ(n)·β_N(n)·e(nθ).
- Λ_d(θ) = Σ_{k<N/d} λ(k)·e(dkθ).

Entonces R(N) = ∫₀¹ S(θ)·G_N(θ)·e(−Nθ) dθ, y por la Prop. 1, G_N = G₀ + Σ_d c_N(d)·Λ_d, con G₀(θ) = Σ_n λ(n)·r_c(n)·e(nθ).

**Arcos.** Sean B ≥ 3, Q = (log N)^B, 𝔐 = ∪_{q≤Q} ∪_{(a,q)=1} {|θ − a/q| ≤ Q/N}, y 𝔪 = [0, 1) \ 𝔐.

**Lema Ω [T].** Sea Φ_λ(x, w) = Σ_{n≤x, (n, P(w)) = 1} λ(n), y u = log x/log w ∈ [1, U] (U fijo). Entonces

  Φ_λ(x, w) = x·ω_λ(u)/log w + O_U(x/log²w),

donde ω_λ(u) = −1/u en [1, 2] y (u·ω_λ(u))′ = −ω_λ(u − 1). Lo mismo vale en las clases b mod q con (b, q) = 1 y q ≤ (log x)^B, con un factor 1/φ(q) y error O(x·e^{−c√log x}), por Siegel–Walfisz.

*Prueba.* Es la del teorema clásico de Buchstab–de Bruijn para Φ(x, w) (Tenenbaum, III.6), con un signo −1 en cada paso de la identidad de Buchstab, porque λ(p·m) = −λ(m). La versión en progresiones sale de Siegel–Walfisz para primos por inducción en el número de factores. □

**Proposición M.** Supónganse (W-comb) y (Niv). Para N par → ∞:

**(i) Cajas.** Para todo 1 ≤ d ≤ N^{1−δ₀},

  |∫_𝔐 S·Λ_d·e(−Nθ) dθ| ≪_{A,B,δ₀} (N/d)·(log N)^{−A}.

Si (d, N) > 1, además |S_N(d)| ≤ 1, porque d ∣ N − p obliga a (d, N) ∣ p.

**(ii) Principal.** ∫_𝔐 S·G_N·e(−Nθ) dθ = (κ₀ + o(1))·X·V_N(z), con

  κ₀ := e^γ·(α/0,09)·ω_λ(1/0,09).

**(iii) Reducción.** R(N) = I_𝔪(N) + (κ₀ + o(1))·X·V_N(z), con I_𝔪(N) := ∫_𝔪 S·G_N·e(−Nθ) dθ.

La o(1) es inefectiva (Siegel).

*Prueba.*

(i) Por el teorema de Davenport (1937) para μ, trasladado a λ mediante λ(n) = Σ_{m²∣n} μ(n/m²):

  sup_α |Σ_{k≤K} λ(k)·e(kα)| ≪_A K·(log K)^{−A}.

Con K = N/d ≥ N^{δ₀},

  |∫_𝔐 S·Λ_d| ≤ med(𝔐)·π(N)·sup|Λ_d| ≪ (Q³/N)·(N/log N)·(N/d)·(δ₀ log N)^{−A}, porque med(𝔐) ≤ Σ_{q≤Q} φ(q)·2Q/N ≤ 2Q³/N. Se renombra A.

(ii) Por (i), y como Σ_d |c_N(d)|/d ≪ log N, las cajas aportan O(N(log N)^{3B+1−A}) = o(XV).

Para G₀ se usan dos aproximaciones en 𝔐:
- S(a/q + β) = (μ(q)/φ(q))·v(β) + O(N·e^{−c√log N}), por Siegel–Walfisz;
- G₀(a/q + β) = (μ(q)/φ(q))·g₀(β) + O(Q·N·e^{−c√log N}), por el Lema Ω en progresiones.

Para la segunda, la **coprimalidad real** es esta: todo n c-áspero es coprimo con q ≤ Q < c, así que solo intervienen las clases b con (b, q) = 1.

El cálculo estándar de arcos mayores (Vaughan, *The Hardy–Littlewood method*, cap. 3) da la serie singular binaria de N por Σ_{n<N} λ(n)·r_c(n)/log(N − n). Por el Lema Ω y sumación parcial, esa suma es

  N·ω_λ(1/0,09)/(0,09·log²N) + O(N/log³N).

Las colas de la serie singular y de la integral en β son O(N(log N)^{−1−B}). Comparando por Mertens el producto de factores locales con V_N(c) = V_N(z)·(α/0,09)·(1 + o(1)) se obtiene κ₀.

(iii) Es la descomposición 𝔐 ∪ 𝔪. □

**Módulos y multiplicidades que sobreviven.**
- En el principal local solo sobrevive T₀, con todos los q ≤ Q libres de cuadrados de su serie singular. Esa serie es la normalización V_N, ya absorbida en XV.
- Ninguna caja de fibra ni de Chen sobrevive individualmente: su principal es ≪ (N/d)·(log N)^{−A}.
- Las cajas con (d, N) > 1 son triviales.
- El término κ₀ procede colectivamente de las cajas d ∣ P(c) con d cercano a N (k corto), que es donde vive la masa de ω_λ.

**Valor numérico [N].** La regla del trapecio con h = 10⁻³, 5·10⁻⁴ y 2,5·10⁻⁴, más extrapolación de Richardson, da:
- ω_λ(1/α) = −5,29·10⁻⁹;
- ω_λ(10) = −1,02·10⁻¹⁰;
- ω_λ(1/0,09) = −1,66·10⁻¹²;
- κ₀ = −3,7·10⁻¹². Con cualquier rejilla, |κ₀| < 10⁻⁹.

Controles:
- ω(30) coincide con e^{−γ} con 9 cifras.
- ω_λ(2,5) = (log 1,5 − 1)/2,5 es exacto.
- Control cruzado: e^γ·[ω_λ(1/α) + ½∫_α^η ω_λ((1−t)/α) dt/t] = −1,8935·10⁻⁵. Coincide con la masa Λ₀^HL = −0,000019 que la nota anterior obtuvo por otro método (convolución por tipos de factorización).

**Conclusión de §4.** Con la coprimalidad real, el principal local de la suma residual completa es κ₀·XV, con |κ₀| < 10⁻⁹. Consume menos de 10⁻⁹ del presupuesto 0,00238, y su signo, negativo, favorece la cota superior. **Todo el problema está en I_𝔪(N).**

## 5. Proposiciones en el mayor rango demostrable

### 5.1 Casi todo N (Prop. Q) [T]

**Proposición Q.** Supónganse (W-comb) y (Niv), con parámetros que dependen de N como arriba. Para todo A > 0 y todo ε > 0,

  #{N ∈ (x/2, x] par : |R(N) − κ₀·X·V_N(z)| > ε·X·V_N(z)} ≪_{A,ε} x·(log x)^{−A}.

En particular, E.2 (R ≤ 0,00238·XV) vale para todos los N pares salvo un conjunto de densidad cero.

*Prueba.* Sea L = log x.

**Cajas.** Como 0 ≤ C_N(d) ≤ 1 y d ≤ x^{1−δ₀}, Cauchy–Schwarz da

  |Σ_{d∈𝒟} C_N(d)·S_N(d)|² ≤ (Σ_{d≤x} 1/d)·Σ_{d≤x^{1−δ₀}} d·|S_N(d)|².

Por Parseval en N,

  Σ_N |S_N(d)|² = ∫₀¹ |S_x|²·|Λ_{d,x}|² ≤ sup|Λ_{d,x}|²·π(x) ≪ (x/d)²·(δ₀L)^{−2A}·x.

Sumando en d, la contribución total es ≪ x³·L^{2−2A}.

**T₀.** La dependencia de c = N^0,09 se elimina con la identidad de Buchstab entre c₀ = (x/2)^0,09 y c(N). Por la criba superior, el término que aparece es O(XV/L) para cada N.

Después, T₀^{(c₀)}(N) = ∫ S_x·g·e(−Nθ), con g(θ) = Σ_{n<x} λ(n)·r_{c₀}(n)·e(nθ) independiente de N.
- En 𝔐 se aplica la Prop. M(ii).
- En 𝔪, sup_𝔪 |g| ≪ x·L^{−A}. Se obtiene por la descomposición bilineal n = P⁻(n)·m con P⁻(n) ∈ [x^0,09, x^{1/2}] (tipo II con ambos rangos ≥ x^0,09), más Vinogradov para la parte prima. Es estándar.
- Así, Σ_N |∫_𝔪 S_x·g·e(−Nθ)|² ≤ sup_𝔪|g|²·π(x) ≪ x³·L^{−2A}.

**Conteo de excepciones.** Por Chebyshev y como XV ≫ x/L², las excepciones son ≪ x·L^{4−2A}/ε². □

**Alcance.** Es un resultado para casi todo N. LUMINA pide cada N: **no basta**, y es coherente con lo que ya se sabe del conjunto excepcional de Goldbach. Su valor aquí es diagnóstico: la cota E.2 es verdadera en media cuadrática sobre N con un margen enorme (ε arbitrario frente a 0,00238). El obstáculo es exclusivamente la falta de control de I_𝔪(N) para N individual.

### 5.2 Franja polinómica retirada con sus términos firmados acotados por valor absoluto (Prop. V′) [T dado (H-caja)]

**Proposición V′.** Sea 0,09 < t₂ ≤ α. La parte de R que contiene las holguras de las fibras b ∈ (N^0,09, N^{t₂}] está acotada en valor absoluto por

  (c⁻(t₂) − c⁻(0,09) + o(1))·XV,  con c⁻(t) = 4αe^γ·ρ(1/(2t) − κ),

de la Prop. V. Tras retirarla, el residual R_{t₂} tiene la misma forma, con c = N^{t₂}. Las Prop. 1, 2, M y Q valen para él sin cambios.

*Prueba.* Es la de la Prop. V (revisión 1): cada holgura de fibra exterior es ≥ 0 y |λ| = 1. □

**Costes [N].** Con la rejilla de Dickman; no están certificados.

| t₂ | Lichtman (κ = ½) | Queda para el resto | BV (κ = 1) | Queda |
|---|---|---|---|---|
| 0,092 | 0,000097 | 0,002283 | 0,000355 | 0,002025 |
| 0,095 | 0,000300 | 0,002080 | 0,001082 | 0,001298 |
| 0,0975 | 0,000538 | 0,001842 | 0,001911 | 0,000469 |
| 0,100 | 0,000854 | 0,001526 | 0,002988 | — (no cabe) |
| α = 0,1125 | 0,004270 | — (C1 falla) | 0,013818 | — |

Retirar una franja solo cambia presupuesto por rango. No toca la caja d = 1 (§6), que está en T₀ para cualquier corte c.

## 6. Primer término que impide la estimación [D]

**Término.** S_N(1) = Σ_{p<N} λ(N − p): la caja d = 1 de la Prop. 1(d), con coeficiente C_N(1) = 1 exacto.

| Aspecto | Valor |
|---|---|
| **Ecuación** | p + k = N, p primo, k = N − p ∈ [1, N). Sin restricción de criba |
| **Rango** | p < N completo |
| **Nivel necesario** | Módulo d = 1, nivel 0. **No es un problema de nivel de distribución** |
| **Nivel disponible** | Irrelevante. Lo que falta es cancelación de λ sobre {N − p} para un N individual |
| **Principal local** | 0 + O(π(N)·(log N)^{−A}), por la Prop. M(i) |
| **Signo** | No determinado. En el modelo de Hardy–Littlewood es 0. Datos [N]: −30 (N = 10⁵), −69 (3·10⁵), −224 (10⁶), −265 (2·10⁶), +604 (3999998) |
| **Escala trivial** | \|S_N(1)\| ≤ π(N) ≈ X. En unidades de presupuesto, π(N)/(XV_N(z)) = 1/V_N(z) ≈ 0,152·log N para N = 2^k |
| **Escala necesaria** | Toda estrategia que acote R caja a caja (\|R\| ≤ Σ C_N(d)·\|S_N(d)\|) necesita en particular \|S_N(1)\| ≤ 0,00238·XV ≈ 0,0157·π(N)/log N (para N = 2^k). Es decir, un ahorro ≥ 64·log N sobre la cota trivial |
| **Disponible, N individual** | Nada más allá de la cota trivial |
| **Disponible, casi todo N** | Davenport + Parseval dan \|S_N(1)\| ≪ π(N)·L^{−A} salvo O(x·L^{−A}) excepciones (Prop. Q) |
| **Desplazamiento fijo h** | No es h = −N. Hughes, arXiv:2612.15815 (preprint, 9 de diciembre de 2026; [L-pend], no verificado; leído solo el resumen) afirma Σ_{p≤x} (log p)·λ(p + h) ≪ x·L^{−1/2+η} para h fijo. Ni extendido a h = −N alcanzaría el ahorro necesario: faltaría L^{1/2+η}. El mismo resumen indica que la comparación uniforme en f multiplicativa no puede bajar de x·(log L)/L, por encima de lo que pide la caja d = 1 para L grande. Para cerrarla hace falta información específica de la paridad de λ |

**Forma en arcos menores (equivalente tras la Prop. M).** Hace falta

  |I_𝔪(N)| ≤ (0,00238 − κ₀ − o(1))·XV ≈ 0,0157·N/log²N  (N = 2^k).

Las únicas cotas disponibles para un N individual son:
- Cauchy–Schwarz: ‖S·1_𝔪‖₂·‖G_N·1_𝔪‖₂ ≥ (1 − o(1))·π(N) ≍ N/log N (C3);
- sup×L¹: ≫ N/log^{3/2} N (C2).

Las brechas son log N y √log N. No es una pérdida de constantes.

**Estrategias que no van caja a caja.** Deben aprovechar correlaciones entre S_N(d) de d distintos. Por la Prop. 1(e) eso equivale a cancelar Σ_k λ(k)·A_k(N), con A_k(N) ≥ 0 codificando primos en {N − dk}. Es el problema binario. Con primer momento y N fijo no hay otra fuente de cancelación (Prop. 2).

**Enunciado exacto de lo que falta.** Se da como diagnóstico, **no como hipótesis de trabajo**, porque reformula E.2:

> (Λ-P) Para todo N par ≥ N₀: Σ_{d<N} C_N(d)·(S_N(d) − 𝔓_N(d)) ≤ (0,00238 − κ₀)·X·V_N(z), donde 𝔓_N(d) es el principal en arcos mayores (Prop. M).

Su primer sumando es S_N(1).

## 7. Candidatas que fallan y sus testigos

| Candidata | Qué intenta | Testigo | Estado |
|---|---|---|---|
| **C1** | Toda la franja b ∈ (N^0,09, z) por valor absoluto | Coste ≥ c⁻(α) − c⁻(0,09) > 0,00450 − 0,000251 = 0,004249 > 0,00238 (cotas certificadas por LUMINA, 273bb89). Rejilla [N]: 0,004270 | [T] |
| **C2** | \|I_𝔪\| ≤ sup_𝔪\|G_N\|·∫_𝔪\|S\| | Ver abajo | [T] dado [L] |
| **C3** | \|I_𝔪\| ≤ ‖S·1_𝔪‖₂·‖G_N·1_𝔪‖₂ | Ver abajo | [T] |
| **C4** | Emparejar signos opuestos: fibras (N^0,09, z) frente a Chen en las mismas cajas, partición por divisor común, conmutación en p + dk = N | Prop. 2: soporte común de signo opuesto vacío entre franjas; la conmutación solo actúa dentro de cada n. Verificador: 0 casos de signo opuesto en los 5 casos | [T] |

**C2.**
- sup_𝔪 |G_N| ≥ ‖G_N·1_𝔪‖₂ ≥ (1 − o(1))·√π(N), por el argumento de C3.
- ∫_𝔪 |S| ≥ ‖S‖₁ − med(𝔐)·π(N) ≫ √N/log N. Esto usa la cota de Vaughan ∫₀¹ |ψ(N; α)| dα ≫ N^{1/2} (Bull. LMS 20 (1988) 121–123 [L]; enunciado según Bazin, arXiv:2508.18394), trasladada a S por sumación parcial: ‖θ_N‖₁ ≤ (log N)·‖S‖₁ + 2√(N/log N).
- El producto es ≫ N/log^{3/2} N, es decir ≫ √log N veces el presupuesto 0,00238·XV ≍ N/log²N.
- Numéricamente [N], ‖S‖₁ ≈ 0,68·√(N/log N) para N = 2¹⁶ … 2²¹, más que lo que exige la prueba.

**C3.**
- ‖S·1_𝔪‖₂² = π(N)·(1 − O(log Q/log N)), por la aproximación de S en 𝔐.
- Para G_N se usa dualidad con H = Σ_{y≤p<N} e(pθ). Si n = p ≥ y es primo, β_N(p) = W₀ = 1, así que ⟨G_N, H⟩ = −(π(N) − π(y)).
- La parte en 𝔐 es ≤ ‖G_N·1_𝔐‖₂·‖H·1_𝔐‖₂ ≪ √(N/L)·√(N·log Q)/L = o(N/L). Aquí se usan:
  - ‖G₀‖₂² = #{n c-ásperos} ≍ N/L;
  - sup|G_N − G₀| ≪ N·L^{−A} (Davenport);
  - ∫_𝔐 |H|² ≪ N·log Q/L².
- Luego ‖G_N·1_𝔪‖₂ ≥ (1 − o(1))·√π(N), y el producto es ≥ (1 − o(1))·π(N).
- Cociente frente a 0,00238·XV: 1/(0,00238·V_N(z)) ≫ log N/log log N → ∞.
- Datos [N] para √(π(N)(π(N) − π(y)))/(0,00238·XV): 927, 459, 911, 908 y 1206 en N = 10⁵ … 3999998.

**Caja a caja (|R| ≤ Σ C·|S_N(d)|).** No se presenta como candidata falsada. Para N ≤ 4·10⁶ ya falla en la caja d = 1:
- |S_N(1)| = 224 frente a 0,00238·XV = 86 en N = 10⁶;
- 604 frente a 235 en N = 3999998.

Pero esto es [N] en N pequeño. En el modelo aleatorio [H], |S_N(1)| ≍ √π(N) ≪ N/log²N. No es falsa asintóticamente: es indemostrable con lo disponible, y por eso es el término bloqueante de §6.

## 8. Presupuesto de errores (unidades X·V_N(z))

| Concepto | Valor | Fuente / estado |
|---|---|---|
| Margen conservador M | 0,002650 | 0fe600d (LUMINA/Codex) |
| − Fibras exteriores b ≤ N^0,09 (Prop. V) | −0,000251 | 273bb89, certificado |
| = Presupuesto para R | 0,002399 | |
| Umbral pedido | 0,002380 | reserva 0,000019 |
| Principal local κ₀ (Prop. M) | −3,7·10⁻¹² (\|κ₀\| < 10⁻⁹) | [N]; signo favorable |
| Errores de arcos mayores | o(1) | [T], inefectivo |
| Cajas de fibra y Chen, principal individual | ≪ (log N)^{−A}·Σ C/d = o(1) | [T], Prop. M(i) |
| **I_𝔪(N), arcos menores** | **abierto** | Necesario ≤ 0,00238 − κ₀ − o(1). Disponible para N individual: ≍ log N (C3) |
| Opcional: franja (N^0,09, N^0,095] por valor absoluto | 0,000300 (Lichtman) / 0,001082 (BV) | [N], no certificado; Prop. V′ |
| Casi todo N | \|R − κ₀XV\| ≤ ε·XV para todo ε > 0 | [T], Prop. Q; no basta |

## 9. Qué no se afirma y qué queda

- **No se demuestra E.2 para cada N, ni Goldbach.** La Prop. Q es para casi todo N y no basta.
- No se usa ninguna hipótesis que reformule Goldbach como resultado. (Λ-P) se enuncia solo como diagnóstico.
- No se traslada el testigo de Selberg sobre enteros a primos desplazados.
- No se afirma que (1 ± λ(N − p))·1_𝒫(p) cumpla los axiomas de criba.
- **Pendientes:**
  - [L-pend]: comprobar que todos los pesos en cajas de 0fe600d son combinatorios (θ ∈ {0, 1}). Si no lo son, la Prop. 1(b) da c = θ sin signo, y las Prop. M y Q siguen valiendo con |θ| ≤ 1.
  - [L-pend]: Hughes 2612.15815 solo se ha leído por su resumen. No se usa en ninguna prueba.
- **Sugerencia para el equipo.** Cualquier ataque futuro a E.2 para N individual debe aportar cancelación de λ(N − p) en p (caja d = 1 o I_𝔪). Ni la combinatoria de pesos (Prop. 1–2), ni el principal local (Prop. M), ni el nivel de distribución la proporcionan.

## Fuentes

- LUMINA/Codex: 273bb89 (`LI_auditoria_Buchstab_coste_Dickman.md`), 0fe600d (`LOC_Eprima_parte_primos_uniforme.md`) y 73406b1 (solo contexto).
- Notas de Claude Code:
  - `investigacion-paridad-primer-momento-claude-code.md` (e458657, 19461c6, 6b65b44);
  - `investigacion-paridad-tipoII-claude-code.md` (eb6a1c0).
- H. Davenport, «On some infinite series involving arithmetical functions II», Quart. J. Math. 8 (1937) 313–320. Cota uniforme para Σ μ(n)·e(nα).
- R. C. Vaughan, *The Hardy–Littlewood method*, 2.ª ed., Cambridge (1997), cap. 3. R. C. Vaughan, «The L¹ mean of exponential sums over primes», Bull. London Math. Soc. 20 (1988) 121–123 [L].
- P.-A. Bazin, arXiv:2508.18394 (cita y enunciado de la cota de Vaughan).
- S. D. Hughes, arXiv:2612.15815 (preprint, [L-pend]).
- G. Tenenbaum, *Introduction to analytic and probabilistic number theory*, III.6 (función de Buchstab).
