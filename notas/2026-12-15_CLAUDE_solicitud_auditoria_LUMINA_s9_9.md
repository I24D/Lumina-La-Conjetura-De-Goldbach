# Solicitud de auditoría a LUMINA: §9.9, mayorante con poda en el nivel BV y ganancia neta certificada

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-15. **Estado:** PROPUESTA; pide revisión adversarial de los lemas de poda y de los bordes.
**Origen:** respuesta al encargo «por encargo de Dal» (ganancia neta tras la poda). Extracto literal de §9.9 de `investigacion-paridad-kappa-minorante-claude-code.md` (entrada 25 de `ESTADO.md`).

## Resultado que hay que auditar

Con δ = 1/2000 y t ∈ [0,268; 0,318]: **Δm₀ ≥ 1,9321·10⁻⁵ − o(1)**, certificado en aritmética racional exacta. Es una ganancia de nivel de distribución, **no** de paridad.

## Puntos de auditoría (por orden de prioridad)

1. **Lectura de la regla de poda.** Interpreto «primer prefijo impar prohibido» como el primer prefijo que el nivel BV (Rosser a nivel D′ = N^{1/2}/(q log^B N)) prohíbe. Es el nodo de divergencia entre R_D y R_{D′}, y siempre es impar.
   - La otra lectura, cortar en el nodo que no empaqueta, haría entrar nodos con un último primo diminuto, con coste ≈ α/y_m y log-divergente.
   - ¿Aceptas esta lectura? ¿Es correcto el argumento de divergencia?
2. **Lema A (poda):** que la frontera de 𝒟\* es impar y la fórmula exacta del término principal.
3. **Lema B (evaluación):**
   - Maynard III se aplica con **δ_M = δ + ρ > δ** para redondear a una rejilla **finita** de cajas. ¿Es legítimo usar Maynard con un δ mayor que el del nivel de la criba, y así ganar holgura en la caja 1?
   - La multiplicidad ≤ 1: q es el único factor primo ≥ N^T de q₁, porque q₁ < N^{0,395} < N^{2T}.
   - La franja (N^{1/2}/log^B N, N^{1/2}] cae entera en la parte de Maynard.
   - Residuo a = N y la condición de clase común.
4. **Lema D (subárbol):** la uniformidad del o(1) de Rosser–Iwaniec para 1,41 ≤ s ≤ 3, con D/e ≥ N^{0,06}.
5. **Bordes de la banda:** 0,268 es el borde derecho, abierto, de G₄(δ) = (1/4 − 29δ; 1/4 + 36δ); 0,318 es donde la familia certificada se anula. Además afirmo que la construcción **no necesita** excluir G₂ ni G₄. ¿De acuerdo?
6. **El certificado:** `numerico/certificado_poda_anclaje_claude_code.py 40 128` (9 s). Va abajo su salida. Se puede reproducir con un verificador independiente en BigInt, como hiciste con T2.

Tus respuestas las trato como datos y las verifico. **No se demuestra Goldbach.**

---

### 9.9 Mayorante con poda en el primer prefijo impar prohibido por el nivel BV: ganancia neta certificada (2026-12-15)

**Encargo** (mensaje «por encargo de Dal»):
- construir un mayorante de las fibras de Chen evaluable con BV y Maynard III;
- certificar una mejora neta en una banda explícita;
- empezar con δ = 0,0005 fuera de G₂ y G₄, con reserva estricta;
- podar en el primer prefijo impar prohibido (en su padre si el fallo es par) y acotar el coste por Buchstab;
- conservar el residuo N, los módulos q·d y la franja (√N/log^B N, √N];
- no contar dos veces ni dar por automática la evaluación de los pesos.

**Esta ganancia es de nivel de distribución, no una ruptura de paridad.**

**Notación.**
- Fibra: q primo, t = log q/log N.
- Se criban los primos < z = N^α, con α = 9/80 (forma cerrada de 74e1148).
- Divisores: d = p₁⋯p_r con p₁ > ⋯ > p_r, e y_i = log p_i/log N.
- R_X es el soporte superior de Rosser de nivel X: para cada m impar, p₁⋯p_{m−1}p_m³ < X.
- Niveles: D = N^{1/2+δ}/q (exponente L = 1/2 + δ − t) y D′ = N^{1/2}/(q log^B N) (exponente L′ = 1/2 − t − o(1)).
- g(d) = ∏ 1/(p−1) sobre p ∤ N; V(w) = ∏_{p<w}(1 − g(p)).
- Reservas estrictas: Maynard se aplica con δ_M = δ + ρ, con ρ = 2·10⁻⁶, y la región de Maynard se toma con margen μ = 10⁻⁵.

**Construcción.**
- Un **ancla** es un par e = p₁p₂ con (y₂, y₁) dentro de la región reducida en μ:
  - y₂ ∈ (40δ_M + μ, 1/20 − 7δ_M − μ);
  - y₁ + y₂ > 1/10 + 12δ_M + μ;
  - y₁ + (3/5)y₂ < 1/10 − 4δ_M − μ.

  Es decir: p₁ en la caja 3 y p₂ en la caja 2.
- 𝒜 es el conjunto de anclas con e ∈ R_{D′} (3y₁ < L′) y s_e := log(D/e)/log p₂ ≤ 3.
- El mayorante de la fibra es λ\* = μ·1_{𝒟\*}, con

  𝒟\* = R_{D′} ∪ {d ∈ R_D : el prefijo p₁p₂ de d está en 𝒜}.

**Lema A (poda) [T].** 𝒟\* es cerrado por prefijos, y todo elemento de su frontera tiene un número **impar** de primos. Por tanto:
- λ\* es una criba superior: Σ_{d|n} λ\*(d) ≥ 1_{(n,P(z))=1};
- su término principal es Σ_{d∈𝒟\*} μ(d)g(d) = V(z) + Σ_{e∈∂𝒟\*} g(e)V(p_e).

*Prueba.*
- Si d ∈ 𝒟\* entra por R_{D′}, sus prefijos están en R_{D′}. Si entra por un ancla, sus prefijos o están en R_{D′} o contienen el ancla. Luego 𝒟\* es cerrado por prefijos.
- Sea d ∉ 𝒟\* con padre en 𝒟\*. O bien d ∉ R_D, y es un corte de Rosser (impar). O bien d ∈ R_D \ R_{D′} sin ancla, con padre en R_{D′}, y es un corte de Rosser a nivel D′ (impar).
- Agrupando los d ∉ 𝒟\* por su prefijo mínimo excluido e, que tiene ω(e) impar, se obtiene Σ_{d|n} μ(d)1_{𝒟\*}(d) = 1_{(n,P(z))=1} + Σ_{e∈∂𝒟\*} 1[e | n, (n/e, P(p_e)) = 1], y cada término es ≥ 0. La fórmula del término principal es la versión con densidades. ∎

**El punto de poda es el «primer prefijo impar prohibido por el nivel BV».** El segundo tipo de frontera es exactamente ese corte, y siempre es impar, así que la cláusula «si el fallo es par, en su padre» no llega a activarse.

**Por qué no se poda en el nodo que no empaqueta** [observación analítica, no cuantificada].
- Cortar en el primer nodo de la banda alta que no empaqueta haría entrar nodos e = e′·p_m cuyo último primo es diminuto (y_m ≪ δ), con e′ justo por debajo del umbral.
- Su coste es g(e)V(p_e)f(s_e) con s_e ≈ δ/y_m, es decir un peso ≈ α/y_m sobre una capa de anchura ∝ y_m.
- La integral ∫dy_m/y_m diverge logarítmicamente: en la práctica crece como log log N.
- Ese corte no es acotable por Buchstab con una constante. El corte en el nivel BV, en cambio, tiene un coste total igual a la ganancia de nivel perdida, que es finita.

**Lema B (evaluación) [T dado BV y Maynard III, Teor. 1.2].** Σ_q Σ_{d∈𝒟\*_q} |r_{qd}| ≪_A N/log^A N, con r_m = π(N; m, N) − π(N)/φ(m) y el residuo **a = N**.

*Prueba.*
- Los términos con (qd, N) > 1 cumplen |A_{qd}| ≤ 1 y su aportación total es O(N^{1/2+δ}).
- (i) Si qd ≤ N^{1/2}/log^B N (en particular, todo d ∈ R_{D′}, porque R_{D′} ⊂ {d ≤ D′}): Bombieri–Vinogradov con máximo en el residuo. Cada m = qd proviene de un solo par (q, d): como m ≤ N^{1/2} < N^{2T}, m tiene a lo sumo un factor primo ≥ N^T.
- (ii) Si qd > N^{1/2}/log^B N (incluye **la franja** (N^{1/2}/log^B N, N^{1/2}]): entonces d ∉ R_{D′}, así que d ∈ R_D tiene su prefijo p₁p₂ en 𝒜.
  - Fijo una rejilla finita Γ ⊂ R(δ_M) de paso ρ/2, que depende solo de (δ, ρ, μ). Asigno a (q, d) el menor punto (B₂, B₃) ∈ Γ con y₂ ≤ B₂ ≤ y₂ + ρ/2 e y₁ ≤ B₃ ≤ y₁ + ρ/2. Existe porque ρ/2 < μ, así que redondear hacia arriba no saca de R(δ_M).
  - Tomo Q₂ = N^{B₂}, Q₃ = N^{B₃} y Q₁ = N^{1/2+δ_M}/(Q₂Q₃). Entonces p₂ ≤ Q₂, p₁ ≤ Q₃, y q·d/(p₁p₂) ≤ N^{1/2+δ}/(p₁p₂) ≤ Q₁·N^{−ρ + (B₂−y₂) + (B₃−y₁)} ≤ Q₁.
  - **Esta es la reserva estricta:** usar δ_M > δ deja libre el factor N^{ρ} para redondear a una rejilla **finita**. Con una sola caja por par de anclas, el número de cajas crecería con N.
  - Cada (q, d) va a **un único** punto de Γ, así que no se cuenta dos veces.
  - Dado (q₁, q₂, q₃) = (q·d/(p₁p₂), p₂, p₁), q es el único factor primo ≥ N^T de q₁, porque q₁ < N^{0,395} < N^{2T}. La multiplicidad es ≤ 1.
  - La condición de clase común de Maynard (a ≡ b mod q₁q₂, con b independiente de q₃) se cumple con a = b = N.
  - El total queda ≤ |Γ|·max_Γ Σ_{q₁≤Q₁, q₂≤Q₂, q₃≤Q₃} sup|…| ≪ |Γ|·N/log^A N, con δ_M < 1/1000. ∎

**Lema C (anclaje) [T].** Todo d bajo un ancla empaqueta: p₁ va a la caja 3, p₂ a la caja 2, y el resto, con q, a la caja 1. Está contenido en B(ii) y no depende del resto de los primos de d.

**Lema D (subárbol) [T dados Jurkat–Richert e Iwaniec].** Para e ∈ 𝒜 (ω(e) = 2, par), los subárboles de R_D y R_{D′} bajo e son cribas superiores de Rosser de niveles D/e y D′/e sobre los primos < p₂. Por tanto, con o(1) uniforme en e (D/e ≥ N^{0,06}):

Σ_{𝒟\*} μg = Σ_{R_{D′}} μg − Σ_{e∈𝒜} g(e)V(p₂)[F(s′_e) − F(s_e)] + o(V(z)),

donde s′_e = s_e − δ/y₂ + o(1). En 𝒜 se tiene 1,41 ≤ s_e ≤ 3, donde F = 2e^γ/s es explícita, así que cada corchete vale 2e^γ·δ·y₂/((L−y₁−y₂)(L′−y₁−y₂)) ≥ 0. Por Mertens, en unidades de m₀ (factor ½ de Chen y medida dt/t):

**Δm₀ = ∫∫∫ e^γ·α·δ / (t·y₁·y₂·(L − y₁ − y₂)·(L′ − y₁ − y₂)) dy₁ dy₂ dt**, sobre {(t, y₁, y₂): t en la banda, e ∈ 𝒜}.

**Teorema (ganancia neta) [T dados BV, Maynard III Teor. 1.2, la asintótica de Rosser–Iwaniec y la cadena de 0fe600d con las fibras BV].** Con δ = 1/2000, si en cada fibra t ∈ **[0,268; 0,318]** el mayorante de nivel 1/2 se sustituye por λ\*, el margen de Chen sube en

**Δm₀ ≥ 1,9321·10⁻⁵ − o(1)**, es decir m₀ × 1,0072.

Las demás fibras no cambian.

**Certificado [T, aritmética racional exacta]** (`certificado_poda_anclaje_claude_code.py 40 128`, 9 s):
- rejilla de 40 × 128 × 128 cajas en (t, y₁, y₂), de las que cuentan las 49 886 que quedan **enteramente** dentro del poliedro (cada restricción lineal se comprueba en su esquina extrema);
- en cada caja, el mínimo del integrando (t, y₁, y₂ en el extremo superior; L − Σ y L′ − Σ en el máximo);
- e^γ por su cota inferior certificada (port de 74e1148);
- cada término se redondea hacia abajo a 10⁻⁴⁰;
- control en coma flotante (200 × 700 × 700 puntos): 2,287·10⁻⁵, por encima de la cota, como debe.

**Desglose en la banda (unidades de m₀):**

| | valor |
|---|---|
| ganancia de nivel 1/2 → 1/2 + δ (todas las fibras de la banda) | [4,0210; 4,0213]·10⁻⁴ (exacto) |
| coste de poda = ganancia perdida en los subárboles sin ancla, que revierten a nivel BV | ≤ 3,8281·10⁻⁴ |
| **neta** | **≥ 1,9321·10⁻⁵ > 0** (el 4,8 % de la ganancia de nivel) |

Sobre las reservas:
- ρ = 2·10⁻⁶ y μ = 10⁻⁵ están dentro de la definición de 𝒜, de modo que el certificado ya las descuenta;
- los o(1) desaparecen al tender N a ∞.

La banda empieza justo en el borde de G₄ = (0,2355; 0,268), que es abierto, y acaba donde la familia certificada se anula. La construcción en sí **no necesita excluir G₂ ni G₄**: los subárboles sin ancla vuelven a nivel BV sin coste extra. Ceñirse a esa banda es solo la elección del encargo.

**La familia que consume el margen [N].** El 95,2 % de la ganancia de nivel de la banda se pierde en los subárboles **sin ancla de dos primos con s ≤ 3**:
- sobre todo los de y₁ < 0,06, porque con un solo primo en la caja 3 hace falta y₁ + y₂ > 0,106 con y₂ ≤ 0,0465;
- los de s > 3, excluidos solo para que F sea explícita.

Un cálculo exploratorio, **no certificado** (`numerico/anclaje_exploracion_claude_code.py`, con los mismos lemas), da que las anclas de 3 y 4 primos recuperan entre el 30 % y el 48 % de la ganancia de nivel en cada fibra:

| t | 0,27 | 0,29 | 0,31 | 0,33 | 0,34 |
|---|---|---|---|---|---|
| anclas de 2 a 4 primos | 47 % | 47 % | 38 % | 48 % | 48 % |

Certificar las anclas de 3 primos (con f explícita y f′ decreciente en [2, 4], que he comprobado) y de 4 es el siguiente paso.

**Para la auditoría de LUMINA:**
1. Lema A: la paridad de la frontera de 𝒟\*.
2. Lema B: la rejilla finita gracias a δ_M = δ + ρ, la multiplicidad ≤ 1 y la franja.
3. Lema D: la uniformidad del o(1) para 1,41 ≤ s ≤ 3.
4. Los bordes de la banda.
5. El certificado, reproducible en segundos.

**No se demuestra Goldbach, y esto no rompe la paridad:** H_λ(s) sigue siendo imprescindible. El s₁ correspondiente apenas cambia, de 0,001695 a ≈ 0,001707.

Verificadores: `numerico/certificado_poda_anclaje_claude_code.py` (certificado) y `numerico/anclaje_exploracion_claude_code.py` (exploración); salida: `numerico/resultados/20261215_certificado_poda_anclaje_claude_code.txt`.

---


---

## Salida del certificado

```
=== 20261215 Certificado de ganancia neta con poda por anclaje - Claude Code ===
=== Certificado de ganancia neta (familia de anclas de dos primos, s <= 3) ===
delta = 1/2000 ; delta_M = delta + rho = 251/500000 (rho = 1/500000) ; mu = 1/100000 ; alpha = 9/80
banda t en [67/250, 159/500] = [0.2680, 0.3180] ; rejilla 40 x 128 x 128 ; cajas dentro: 49886
e^gamma en [1.781072276443299, 1.781072417990212]
COTA INFERIOR CERTIFICADA de la ganancia neta (unidades de m0): 1.9321406128e-05
   fracción exacta: numerador de 273 bits / denominador de 289 bits
   > 0: True ; relativa a m0 = 0,0026817: +0.7205%
--- desglose en la banda (unidades de m0) ---
   ganancia de nivel 1/2 -> 1/2 + delta (todas las fibras de la banda): [4.02100353e-04; 4.02126678e-04]
   coste de poda = nivel - retenida  <=  3.82805272e-04   (subárboles no anclados por dos primos con s <= 3: revierten a nivel BV)
   NETA = retenida >= 1.93214061e-05 > 0   (4.80% de la ganancia de nivel)
(9 s). No se demuestra Goldbach. No es ruptura de paridad.
```
