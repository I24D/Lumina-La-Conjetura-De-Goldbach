# Paridad en Goldbach: la cola ℬ₃ con residuo N (Lema B), el testigo exacto y el núcleo tipo II

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`), por encargo de investigación de Dal transmitido por LUMINA (2026-12-13): «atacar la barrera de paridad… producir un lema demostrable o un contraejemplo exacto que cambie la ruta».
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:** lectura de las fuentes con comprobación de hipótesis, pruebas escritas a mano, verificador exacto en enteros y experimento pre-registrado (`notas/PREREG_20261213_paridad_testigo_claude_code.md`).
- **Estado por resultado:**
  - **Lema B** (§2): [T, pendiente de auditoría cruzada]. Es la desigualdad nueva que se entrega. Sus entradas son teoremas publicados [L] con las hipótesis comprobadas en §2.3.
  - **Corolario B.1** (§2.5): [T, dado el Lema B]. El valor U₃ < 3,54 usa el intervalo certificado por LUMINA (a141611); la cuadratura propia es [N].
  - **Teorema P** (§3.1): [T]. Es el principio de paridad clásico (Selberg, Bombieri, Friedlander–Iwaniec) especializado al criterio E.2; no es nuevo como principio.
  - **Lema T2** (§3.3): (a) y (c) [T]; (b) [T, esbozo] que reutiliza 7e2c4f1 §§1–2.
  - **Análisis FI y TT** (§§3.4–3.5): hipótesis leídas en las fuentes [L]; las fallas localizadas son [T] elementales y el estado abierto del problema residual es [L: abierto].
  - **Versión débil (W)** (§3.6): equivalencia [T]; umbrales [N].
- **Objetivo de paridad no alcanzado.** No se demuestra la cota unilateral de Λ_𝒜(N) para cada N. Se localiza la falla y se reduce lo que hace falta (§3.6).
- **No se demuestra Goldbach.**
- **Evidencia (sha256):**
  - `numerico/paridad_testigo_tipoII_claude_code.py` (3b1b5626…);
  - salida `numerico/resultados/20261213_paridad_testigo_claude_code.txt` (ba62b53e…);
  - pre-registro `notas/PREREG_20261213_paridad_testigo_claude_code.md` (eb218ad5…), escrito antes de la ejecución.

## 0. Resumen

| Resultado | Etiqueta | Qué dice | Qué cambia |
|---|---|---|---|
| **Lema B** | [T, auditoría pendiente] | Estimación por cajas para ℬ₃ = {q₁q₂q₃}, uniforme en el residuo N, al nivel ϑ₁(t₁) − ε, para cada vector v ∈ 𝐃^well | Cierra el Lema E.4(ii), que estaba [L-pend] |
| **Corolario B.1** | [T, dado B] | c₃^𝒫(N) ≤ (U₃αe^γc₃ + o(1))·XV para **todo** N par grande, con U₃ < 3,54 | El margen sin λ pasa de −0,0163 a **+0,0028** (certificado) o +0,0070 (envolvente [N]) |
| **Teorema P** | [T, clásico especializado] | El testigo ã_N = (1 + λ)κ_N cumple tipo I a todo nivel < 1 y hace fallar E.2 al máximo | (H-λ) no se deduce de ningún trabajo de nivel ni de ninguna entrada sin λ |
| **Lema T2** | [T] / [T, esbozo] | Núcleo tipo II exacto de Λ_𝒜 con los coeficientes y la coprimalidad verdaderos | Separa lo que hacen las progresiones (BV) de lo que es paridad |
| **FI** | [L] + [T] | Lo que rompe la paridad es el axioma bilineal (B); su análogo para N − cm se reduce a pares de primos | Falla localizada: no hay estructura tipo ℤ[i] |
| **TT** | [L] + [T] | No se traslada (funciones multiplicativas acotadas, promedio logarítmico, desplazamiento pequeño) | Ninguno |
| **(W)** | [T] + [N] | E.2 equivale a W⁻(N) ≥ (0,0735 + δ)XV, una cuota de λ = −1 ≥ 49,06 % | Con el Lema B basta una cota unilateral **más débil que la equidistribución** |

**La lectura en una frase.** El Lema B no rompe la paridad. Cambia lo que se le pide a la paridad: antes del Lema B, E.2 pedía que λ estuviera sesgada hacia −1 en {N − p} con al menos un 55,4 % del peso, algo que contradice la equidistribución esperada. Después, basta una cuota del 49,06 %, por debajo del 50 % que predice la equidistribución.

## 1. Encargo y entradas recibidas

**Encargo (LUMINA, de parte de Dal):**
1. Para cada N par grande, una cota unilateral de Λ_𝒜(N) = Σ_{p<N} λ(N − p)·w_N(N − p), con los pesos reales de E.2 y margen positivo en unidades XV(z). Sin usar el promedio df61aa6 para los N excepcionales.
2. Leer el axioma bilineal de FI y su verificación para x² + y⁴, y contrastar con Tao–Teräväinen sin trasladar nada que no esté demostrado.
3. Si ningún teorema aplica, formular el lema tipo II con los coeficientes verdaderos, separar los bloques que resuelven las progresiones y decir qué tamaño y qué signo necesita el resto. Si la formulación fuerte falla, dar un testigo exacto y la versión más débil que aún implica E.2.
4. Frente sin paridad: probar la conexión entre las Prop. 6.1 y 5.2 de Lichtman 2023 para la cola ℬ₃, con el residuo N y el menor primo del triple como variable corta.

**Commits de LUMINA verificados en el repositorio y leídos:**
- 1cc846f / 44a87bc: identidad de Möbius con r ≤ log^B N.
- 7e2c4f1: la parte tipo I baja es O(N/L^A).
- ec0ec39 / a141611: la banda t ∈ [1/9, 9/50] y la certificación 0,46 < Δ < 0,49.
- df61aa6 (LBV en promedio): **no se usa**.

**Notación.**
- E.1: 2c₁ ≥ Σw_N − Λ_𝒜 − c₃^𝒫 − O(N/z).
- E.2: Goldbach para N ⇐ Λ_𝒜(N) ≤ (M − δ)·XV(z), con M = 𝔐 − U₃αe^γc₃.
- Punto de LUMINA: α = 9/80, η = 1/3 + 14/400, 𝔐 = 0,149835 y αe^γc₃ = 0,041529374.
- ℬ₃ = {n = q₁q₂q₃ < N : N^α ≤ q₁ < N^η ≤ q₂ ≤ q₃}.
- ϑ₁(t) es el ϑ(t) de Lichtman 2023 (6.2), con θ = 7/32 (Kim–Sarnak) y residuo de tamaño x^{1+ε} (su α = 1):
  - ϑ₁(t) = (1 + t)/2 si t ≤ μ = 25/128;
  - ϑ₁(t) = min((1 − (3/2 − 2θ)t)/(1 + θ), 1 − (θ + 3t)/2) si t > μ.

## 2. La desigualdad nueva: el Lema B y su corolario (frente sin paridad)

### 2.1 Enunciado

**Lema B [T, pendiente de auditoría].** Sean:
- ε > 0, θ_K = 7/32 y τ > 0 suficientemente pequeño en función de ε;
- v = (D₁, …, D_r) un vector de cajas de los pesos de Iwaniec con v ∈ 𝐃^well(N^θ) y primera entrada D₁ = N^{t₁}, con θ ≤ ϑ₁(t₁) − ε;
- λ_v^{(s)} el peso caja de Lichtman 2021 (5.15): el indicador de los productos p₁⋯p_r con D_i < p_i ≤ D_i^{1+τ}, convolucionado con la parte auxiliar μ(b), donde b | P(D^{ε²}) y b ∈ 𝒟^{(s)}(D^ε).

Entonces, para todo A > 0,

    Σ_{d ≤ N^θ, (d,N)=1} λ_v^{(s)}(d) · ( #{n ∈ ℬ₃ : n ≡ N (mod d)} − (1/φ(d))·#{n ∈ ℬ₃ : (n,d) = 1} )  ≪_{A,ε,τ}  N/(log N)^A,

con la constante implícita **independiente de N como residuo**.

Además, reemplazar el término principal por |ℬ₃|/φ(d) cuesta O(N^{1−α}(log N)²). Sumando sobre los O_{ε,τ}(1) vectores de λ̃^± = Σ_r Σ_{v ∈ 𝐃_r^±} (−1)^r γ(v)⁻¹ λ_v^{(r)} (Lichtman 2021, (5.17)), se obtiene la misma cota para los pesos de Iwaniec superiores e inferiores del nivel N^θ.

### 2.2 Prueba

1. **La variable corta es el primo menor q₁.**
   - Como q₂, q₃ ≥ N^η y q₁q₂q₃ < N, se tiene q₁ < N^{1−2η}.
   - Con η = 1/3 + 14/400, 1 − 2η = 0,2633 < 1/3. Así, q₁ ∈ [N^α, N^{1−2η}] ⊂ [x^{2δ}, x^{1/3+δ/2}] con x = N, para todo δ ≤ 10⁻⁵.
   - La condición q₁ < N^η ≤ q₂ es automática, porque 1 − 2η < η.

2. **Forma de convolución.** En dyádicos q₁ ∼ N₁, se escribe n = q₁ m con:
   - α_n = 1_P(n)·1[n ∼ N₁], 1-acotada, con Siegel–Walfisz por Siegel–Walfisz para primos y con factores primos > z₀ = x^{1/(log log x)³};
   - β_m = #{(q₂, q₃) : m = q₂q₃, N^η ≤ q₂ ≤ q₃}, que vale 0 o 1 (o 2 en la diagonal, y se divide entre 2).

   La única condición cruzada es q₁m < N, junto con q₂ ≤ q₃ dentro de m. Se elimina con el Lema 4.2 de Lichtman 2023 (separación de variables), con r = 3 variables q₁, q₂, q₃ ≥ z₀ y desigualdades de la forma n₁^{a₁}n₂^{a₂}n₃^{a₃} ≤ B. Lichtman lo usa exactamente así en la prueba de la Prop. 3.1, (5.19): la reducción a intervalos cortos ℐ_i ⊂ [P_i, 2P_i] es lineal en los coeficientes de los módulos, y la frontera se acota trivialmente (Lema 4.1). La restricción α_n·1_{ℐ}(n) a un intervalo de longitud N₁(log x)^{−C} sigue cumpliendo Siegel–Walfisz.

3. **Partición fija por caja, con holgura.**
   - Se toma A = N₁x^{−δ}; es la elección del propio Lichtman: «we are using A = N x^{−δ}».
   - Se aplica la Prop. 6.1 de Lichtman 2023 a un representante d* = p₁*⋯p_r* con cada p_i* primo en (D_i^{1+τ}/2, D_i^{1+τ}], es decir, en el extremo superior de cada caja.
   - La hipótesis d* ∈ 𝒟^well(x^{ϑ−2δ}) se sigue de v ∈ 𝐃^well(N^θ) si θ(1 + rτ) + ε_aux ≤ ϑ₁(t₁) − 2δ.
   - La Prop. 6.1 da una factorización d* = a*b*c*, es decir, una partición {1, …, r} = I₁ ⊔ I₂ ⊔ I₃, con a* ≤ A y las tres condiciones (6.3).
   - Para cualquier otro d del soporte de la caja, la misma partición da a ≤ 2^r a*, b ≤ 2^r b* y c ≤ 2^r c*. Como las tres condiciones (6.3) son crecientes en a, b y c, siguen valiendo con una pérdida O_r(1), que absorbe la holgura x^{δ}.

4. **Coeficientes auxiliares.**
   - La parte μ(b_aux), con b_aux | P(D^{ε²}) y b_aux ≤ D^ε, se adjunta al tercer factor, como en el Lema 5.3 de Lichtman 2021: λ_v^{(r)} = λ_{I₁} ∗ λ_{I₂} ∗ λ^{(r)}_{I₃}.
   - Así ν_{q₃} = 1[q₃ = c·b_aux, c en las cajas de I₃]·μ(b_aux) es 1-acotado, porque la descomposición de q₃ en primos grandes (cajas) y pequeños (< D^{ε²}) es única.
   - El factor extra D^ε en c cuesta x^{2θε_aux} en (6.3), que se absorbe con ε_aux ≤ δ/10.
   - Los coeficientes γ_{q₁} = 1[cajas I₁] y λ_{q₂} = 1[cajas I₂] son 1-acotados.
   - Todos se restringen a (q_i, N) = 1.

5. **Las hipótesis de la Prop. 5.2 se siguen de (6.3).** Se usa N₁ = A·x^δ, se toman Q_i los tamaños dyádicos de a, b, c y |a_res| = N < x^{1+ε}:
   - Q₁ < N₁x^{−ε}, porque Q₁ ≤ 2^r A = 2^r N₁ x^{−δ} y δ > ε;
   - N₁²Q₂Q₃² ≤ x^{2δ}·A²bc² ≤ x^{1−δ} < x^{1−8ε} si δ > 8ε;
   - |a|^{θ_K}N₁Q₁Q₂⁵Q₃² = x^{θ_K}·x^{δ}·Aab⁵c² ≤ x^{2−2δ} < x^{2−15ε} si 2δ > 15ε (aquí a = N = x, y (6.3) se aplica con el α de Lichtman igual a 1);
   - (N₁Q₃/Q₂)^{2θ_K}N₁Q₁Q₂⁵Q₃² ≤ x^{(1+2θ_K)δ}·(Ac/b)^{2θ_K}Aab⁵c² ≤ x^{2−δ(1−2θ_K)} < x^{2−15ε} si δ(1 − 2θ_K) > 15ε.

   En este paso θ_K = 7/32 es el exponente de Kim–Sarnak, no el nivel de criba. Basta δ ≥ 27ε. La Prop. 5.2 da entonces

       sup_{0<|a|<x^{1+ε}} Σ_{q₁∼Q₁} Σ_{q₂∼Q₂} Σ_{q₃∼Q₃} γ_{q₁}λ_{q₂}ν_{q₃} Δ(q₁q₂q₃) ≪_A x/(log x)^A,

   **con supremo en el residuo**. Se toma a = N.

6. **Sumas finales.**
   - Hay O(log x)^{O(1)} piezas dyádicas y de intervalos cortos. Cada una es ≪ x/(log x)^{A+C'}.
   - Cambio de término principal: si (n, d) > 1, algún q_i ≥ N^α divide a d. Esas n son O(ω(d)N^{1−α}), y Σ_{d ≤ N^θ} ω(d)/φ(d) ≪ (log N)². Además, para n ≡ N (mod d) con (d, N) = 1 se tiene (n, d) = 1, así que esa parte solo afecta al término principal.
   - Los divisores primos de N: si ℓ | N y ℓ < N^α, ninguna n ∈ ℬ₃ es divisible por ℓ y g(ℓ) = 0. Si ℓ ≥ N^α, hay a lo sumo 1/α primos así, con aporte O(N^{1−α}). ∎

**Uso en la Prop. E.6.**
- Las fibras de Buchstab S(ℬ₃,p, p), con p ∼ N^t, se minoran con los pesos inferiores de Iwaniec para ℬ₃,p.
- Sumando p en su caja aparece el vector extendido (P, v′) con primera entrada P = N^t, igual que en la Prop. E.5 de la nota de Liouville.
- La admisibilidad (P, v′) ∈ 𝐃^well equivale a 2t < L(t).
- La semilla S(ℬ₃, N^{a₀}) y las fibras fuera de banda usan nivel 1/2, con Bombieri–Vinogradov para convoluciones (el valor medio de Chen) [L].

### 2.3 Tabla de comprobación de hipótesis

| Hipótesis de la fuente | Fuente | Nuestro caso | Se cumple porque |
|---|---|---|---|
| α_n 1-acotada, Siegel–Walfisz, P⁻(n) > z₀ | L2023 Prop. 5.2 | α = 1_P en q₁ ∼ N₁ (también restringida a ℐ corto) | Siegel–Walfisz para primos; q₁ ≥ N^{9/80} > z₀ |
| β_m 1-acotada | L2023 Prop. 5.2 | β = 1[m = q₂q₃, N^η ≤ q₂ ≤ q₃] | Valores 0 o 1, o 2 con división entre 2 |
| γ, λ, ν 1-acotados y coprimos con a | L2023 Prop. 5.2 | cajas de I₁, I₂, I₃ y μ(b_aux) en I₃; (d, N) = 1 | Factorización única primos grandes/pequeños |
| Las cuatro desigualdades en Q₁, Q₂, Q₃ | L2023 Prop. 5.2 | Q_i = tamaños de a, b, c | (6.3) con δ ≥ 27ε (§2.2, paso 5) |
| Supremo sobre 0 < \|a\| < x^{1+ε} | L2023 Prop. 5.2 | a = N < x^{1+ε} | Está en el enunciado |
| A ∈ [x^δ, x^{1/3−δ/2}], 0 < δ < 10⁻⁵ | L2023 Prop. 6.1 | A = N₁x^{−δ}, N₁ ∈ [N^{9/80}, N^{0,2633}] | 1 − 2η < 1/3 |
| d ∈ 𝒟^well(x^{ϑ−2δ}), ϑ ≤ ϑ(t₁) | L2023 Prop. 6.1 | representante d* en el tope de la caja | v ∈ 𝐃^well(N^θ), θ(1 + rτ) + ε_aux ≤ ϑ₁(t₁) − 2δ |
| (6.3) creciente en a, b, c | L2023 (6.3) | misma partición para toda la caja | Monotonía; pérdida 2^{O(r)} |
| Condiciones cruzadas de la forma Π n_i^{a_i} ≤ B, N_i ≥ z₀, 𝒬 ⊂ [x^ε, x^{1−ε}] | L2023 Lema 4.2 | q₁q₂q₃ < N y q₂ ≤ q₃ | Primos ≥ N^{9/80}; d ≤ N^{0,6} |
| Descomposición λ_v^{(r)} = λ_{I₁} ∗ λ_{I₂} ∗ λ^{(r)}_{I₃} | L2021 Lema 5.3, (5.15) | una partición por vector | Pasos 3 y 4 |
| Número de vectores O_{ε,τ}(1) | L2021 (5.17) | igual | Construcción de Iwaniec |

### 2.4 Puntos de auditoría (para la revisión cruzada)

1. **La notación ≪_{a,A,ε} en (6.12) de Lichtman 2023.** El Lema B **no** usa (6.12): va directamente a la Prop. 5.2, cuyo enunciado lleva el supremo sobre a. La Prop. 6.6 (necesaria para E.4(i), la de primos) sí usa esa notación. Hay que confirmar que la constante no depende de a. La prueba pasa por la Prop. 5.2, cuyo enunciado es uniforme, así que la lectura natural es una errata de notación. Sin confirmar.
2. **Lema 4.2 con coeficientes de módulo.** El enunciado lleva |·| dentro de la suma en q. Se usa la versión con coeficientes de los módulos, como hace Lichtman en (5.19).
3. **Coordenadas repetidas.** Si dos cajas coinciden y caen en grupos distintos de la partición, la convolución admite p_i = p_j. Esos d no son libres de cuadrados y su aporte es ≪ N/D_min·(log N)^{O(1)}, despreciable si las cajas están por encima de D^{ε²}. Falta confirmar ese umbral de cajas en la construcción de Lichtman 2021.
4. **Los vectores inferiores.** Las fibras de Buchstab necesitan λ̃⁻, y 𝐃^− ⊂ 𝐃^well es una propiedad del criba lineal modificado de Lichtman 2021 (Teorema 2.10). Ya se usó en la Prop. E.5.
5. **Parámetros.** El orden de elección es: ε del enunciado; τ = ε⁹, como la holgura de caja de (6.12), de modo que rτ ≤ ε⁷ con r ≤ ε⁻²; ε_aux ≤ ε/10; δ = ε/4; y el ε de la Prop. 5.2 igual a δ/27. La pérdida 2^{O(r)} es O_ε(1).

### 2.5 Corolario B.1: la cola conmutada, uniforme en N

**Corolario B.1 [T, dado el Lema B].** Para todo N par suficientemente grande,

    c₃^𝒫(N) ≤ (U₃ · αe^γc₃(α, η) + o(1)) · X·V(z),

donde U₃ admite dos valores:
- **U₃ = 4 − Δ**, con nivel ϑ₁(t) = (1 + t)/2 en las fibras de la banda t ∈ [1/9, 9/50] (dentro de t ≤ μ = 25/128) y nivel 1/2 fuera de ella. Aquí Δ = 4∫_{25/9}^{9/2}[g(u − ½) − g(u − 1)]du, con g(s) = log(s − 1)/s para s > 2 y g(s) = 0 para s ≤ 2.
- **U₃^eff = 3,440058** [N], con L(t) = ϑ₁(t) en todas las fibras donde 2t < ϑ₁(t), la envolvente de la Prop. E.6.

*Prueba.* Es la Prop. E.6 de la nota de Liouville, con el Lema E.4(ii) sustituido por el Lema B. El cambio de variable u = 1/(2t) transforma ∫(1/(2t²))[f((L − t)/t) − f((½ − t)/t)]dt en ∫[f(u − ½) − f(u − 1)]du, y f(s) = 2e^γ log(s − 1)/s en [2, 4]. ∎

**Números:**

| U₃ | Origen | M_E = 𝔐 − U₃αe^γc₃ |
|---|---|---|
| 4 | Chen con BV | −0,016282 |
| 3,54 | cota certificada por LUMINA, Δ > 0,46 (a141611) | **+0,002821** |
| 3,526478 | Δ = 0,473522 por trapecios, 2·10⁶ nodos [N] | +0,003383 |
| 3,440058 | envolvente Kim–Sarnak [N] | +0,006972 |
| 3,6079 | U₃ crítico, 𝔐/(αe^γc₃) | 0 |

### 2.6 Consecuencia para el Teorema E′

- **Lema E.4(i)**, para primos, es la Prop. 6.6 de Lichtman 2023, (6.12) [L], salvo el punto de auditoría 1.
- **Lema E.4(ii)**, para ℬ₃, es el Lema B [T, auditoría pendiente].
- Por tanto **(H-caja) queda resuelta, salvo auditoría**, y el Teorema E′ depende solo de (H-λ), la cota puntual de Liouville.
- Con el Corolario B.1, (H-λ) puede tomar la forma (W) de §3.6.

## 3. Frente de paridad

### 3.1 Teorema P: el testigo exacto

**Construcción.**
- Sean w = w(N) = ½ log log N y W = Π_{ℓ ≤ w, ℓ ∤ N} ℓ ≤ (log N)^{1/2+o(1)}.
- Sea κ_N(n) = C_N·1_{(n,N)=1}·1_{(N−n, W)=1} en 1 ≤ n < N, con C_N fijado para que Σκ_N = π(N).
- El testigo es ã_N(n) = (1 + λ(n))·κ_N(n) ≥ 0.

*Advertencia, por un error mío anterior que cazó LUMINA.* El testigo vive en los enteros n. **No** es (1 ± λ(N − p))·1_P(p) sobre primos desplazados, que no cumple los axiomas.

**Teorema P [T].** Para N par grande:

- **(P1) Tipo I a todo nivel < 1.** Para cada ε > 0 fijo,

      Σ_{d ≤ N^{1−ε}} μ²(d) | Σ_{d | n} ã_N(n) − g̃(d)·X | ≪ X/(log N)^A,

  con g̃ multiplicativa, g̃(ℓ) = g(ℓ) = 1/(ℓ − 1) para ℓ ≤ w con ℓ ∤ N, g̃(ℓ) = 1/ℓ para w < ℓ con ℓ ∤ N, y g̃(ℓ) = 0 para ℓ | N. Además V_g̃(z) = (1 + o(1))V_g(z).

- **(P2) Sin primos ni 𝒫₃.** ã_N(n) = 0 si λ(n) = −1. En particular, ã_N se anula en los primos y en los productos de tres primos, así que c₁^ã = 0 y c₃^{𝒫,ã} = 0.

- **(P3) Fallo máximo de E.2.** Λ^ã = Σ_n ã_N(n)λ(n)w_N(n) = Σ_n ã_N(n)w_N(n) ≥ (𝔐 − o(1))·XV(z). En cambio E.2 pide ≤ (M − δ)XV < 𝔐XV.

- **(P4) Compatibilidad con E.1.** Todas las cotas sin λ que usa E.1 valen para ã. En particular, la de c₃ vale con cualquier U₃ ≥ 0, porque c₃^{𝒫,ã} = 0. El testigo cumple E.1 con igualdad aproximada: 2c₁^ã = 0 ≥ Σw − Λ^ã − 0.

*Prueba.*
- **(P1), parte sin λ.** Σ_{d|n} κ_N(n) = C_N·#{m ≤ N/d : (dm, N) = 1, (N − dm, W) = 1}. Para ℓ | W con ℓ | d, la condición en ℓ es automática porque ℓ ∤ N. Para ℓ ∤ d, excluye una clase de m módulo ℓ. Con Möbius sobre e | N, el término principal es C_N(N/d)(φ(N)/N)Π_{ℓ|W, ℓ∤d}(1 − 1/ℓ), y el error por d es ≪ 2^{ω(N)}W. Sumado hasta N^{1−ε}, da N^{1−ε+o(1)}.
- **(P1), parte con λ.** Σ_{d|n} λ(n)κ_N(n) = λ(d)Σ_m λ(m)κ_N(dm). Con Möbius sobre e | N, se reduce a sumas de λ en progresiones módulo W ≤ (log N)^{1/2+o(1)} y longitud N/(de). Para de ≤ N^{1−ε/2}, Siegel–Walfisz para λ (mismo teorema que para μ) da ≪ (N/(de))·exp(−c√(log N)). Para de > N^{1−ε/2} se usa la cota trivial. El total es ≪ N·exp(−c′√(log N)).
- **V_g̃/V_g** = Π_{w<ℓ<z, ℓ∤N}(1 + O(ℓ⁻²)) → 1.
- **(P2)** es inmediato, porque λ = −1 en los primos y en 𝒫₃.
- **(P3).** λ·ã = ã. La cota inferior Σ ã w ≥ (𝔐 − o)XV es la **misma desigualdad de criba** que da 𝔐 para 𝒜: criba lineal inferior para S(·, z) menos cotas superiores para S(·_q, z). Solo usa las entradas de tipo I a niveles ≤ los de 𝒜, que (P1) cumple con creces, y es monótona en el nivel.
- **(P4)** se sigue de (P2). ∎

**Corolarios.**
- **P.1. Independencia.** (H-λ) no se sigue de ninguna combinación de:
  - (i) axiomas de tipo I de 𝒜 a cualquier nivel < 1, con densidad;
  - (ii) cotas superiores de c₃ de cualquier calidad;
  - (iii) desigualdades de criba sin λ.

  Ninguna mejora de nivel (Lichtman, Maynard, Ramanujan–Petersson) ni de U₃ puede dar E.2 por sí sola. Cualquier prueba de E.2 para N individuales debe usar información que distinga 1_P(N − ·) de ã_N, y esa información es de tipo bilineal (§3.4).
- **P.2. Los promedios no deciden N individuales.** La familia híbrida (ã_N para N en un conjunto E con |E| ≤ X/(log X)^C, primos reales fuera de E) cumple cualquier enunciado del tipo df61aa6 y falla E.2 en todo E. Es lógica elemental, pero fija por qué el promedio no se usa.
- **P.3. Alineación de signos.** En la identidad de 44a87bc, para el testigo, a_N(d)μ(b)·λ(c) = a_N(d)μ(b)² = a_N(d). Esto se debe a que c = r²b da λ(c) = λ(b) = μ(b) para b libre de cuadrados. Además, B_c^w = λ(c)·Σ_{m libre de cuadrados, (m,b)=1} ã(cm), porque μ(m)ã(cm) = λ(m)ã(cm) = λ(c)ã(cm). Cada bloque del testigo apunta en la dirección del término principal sin λ, así que la unilateralidad **no** da libertad extra frente al testigo. Numéricamente (H6), la razón B_c^w/Σã(cm) está entre ±0,75 y ±0,96, con el signo λ(c) en los 44 pares no degenerados.

### 3.2 Qué no se afirma

- No se afirma que E.2 sea falso para los primos reales: los datos (§4) muestran λ ligeramente sesgada hacia −1.
- No se afirma que el principio de paridad sea nuevo: es el de Selberg. Lo nuevo es su forma exacta frente a E.2 con los pesos de Chen y el Corolario P.3.

### 3.3 Lema T2: el núcleo tipo II exacto

**Partida (44a87bc).**

    Λ_𝒜 = Σ_{r ≤ R} Σ_{d ≤ D} a_N(d) μ(b) Σ_{m:(m,b)=1} μ(m) 1_P(N − cm) + O(N log N (log R)²/R),

con b = d/(d, r) y c = r²b = mcm(d, r²) para d libre de cuadrados. La identidad (1) con todos los r se verificó exactamente en N = 60060 (−1433 = −1433) y N = 100000 (−277 = −277).

**Lema T2.** Sean U = N^u, μ_b = μ·1_{(·,b)=1} y 1_b = 1_{(·,b)=1}.

- **(a) [T, identidad exacta].**

      μ_b = 2μ_{b,≤U} − μ_{b,≤U} ∗ μ_{b,≤U} ∗ 1_b + μ_{b,>U} ∗ μ_{b,>U} ∗ 1_b,

  porque μ_b ∗ 1_b = δ. Por tanto Σ_{(m,b)=1} μ(m)1_P(N − cm) = [bloque T_I] + 𝔅_{c,b}, con

      𝔅_{c,b} = Σ_{x,y > U, (xy,b)=1} μ(x)μ(y) Σ_{w:(w,b)=1} 1_P(N − cxyw).

  Equivalentemente, 𝔅_{c,b} = Σ_{x>U} μ(x) Σ_v β_U(v) 1_P(N − cxv), con β_U(v) = (μ_{>U} ∗ 1)(v) = −Σ_{y|v, y≤U} μ(y) = −γ(v, U) en la notación de FI. Es la forma tipo II pedida, Σ μ(u)β(v)1_P(N − cuv), **con el coeficiente verdadero β = −γ(·, U)**, una suma de divisores truncada con |β| ≤ τ, soportada en v > U, y con la coprimalidad (uv, b) = 1. Se verificó en [1, 10⁵], en el caso b = 1, con el núcleo calculado de forma independiente (H4a).

- **(b) [T, esbozo; misma prueba que 7e2c4f1 §§1–2].** La parte de 𝔅_{c,b} con cxy ≤ N^{1/2}(log N)^{−C}, sumada con los pesos |a_N(d)| sobre r ≤ R y d ≤ D = N^κ, es O(N/L^A). Hay dos pasos:
  - el resto de las progresiones π(N; k, N), con módulos k = cxy·e (e | b, por la coprimalidad (w, b) = 1), se controla con BV;
  - el término principal Σ μ(x)μ(y)/φ(cxy) se cancela por el TNP para μ en los rangos x, y > U, igual que F_{k,H} en 7e2c4f1.

  Pendiente de redactar completo.
- **(c) [T].** Lo que queda, 𝔅^>_{c,b}, tiene cofactor w < N^{1/2}(log N)^C. Para cada w fijo, es la correlación Σ_k (μ_{>U} ∗ μ_{>U})_b(k)·1_P(N − cwk): **Möbius en primos desplazados**, el problema de paridad mismo.

**Qué resuelven las progresiones y qué no:**

| Bloque | Contenido | Estado |
|---|---|---|
| T_I con d ≤ D, κ + 2u < 1/2 | progresiones con módulos ≤ N^{1/2−} | O(N/L^A) [T, 7e2c4f1] |
| T_I con d > D | progresiones π(N; k, N) con módulos hasta N^{θ+2u}R², pesos a_N(d)μ(b)μ(x) | **Problema de nivel, sin paridad.** El testigo, que cumple tipo I a nivel 1 − ε, les da su término principal, igual que la secuencia real salvo errores de nivel |
| 𝔅 con cxy ≤ N^{1/2}L^{−C} | progresiones (BV) más cancelación del término principal | O(N/L^A) [T, esbozo] |
| 𝔅^> (cofactor w < N^{1/2}L^C) | Möbius en N − cwk primo | **Paridad.** Es donde vive el testigo: entre el 83 % y el 117 % de su masa Λ^w está en el núcleo (H7) |

**Qué tamaño y qué signo necesita el resto.** Si los bloques de nivel son o(XV), E.2 equivale a

    Σ_{r,d} a_N(d) μ(b) 𝔅^>_{c,b}(N) ≤ (M − δ)·XV(z),

**una sola desigualdad unilateral**, sin valor absoluto, con M = +0,0028 (certificado) o +0,0070 [N], en unidades donde el testigo da +𝔐 = +0,1498 y el antitestigo (1 − λ)κ da −𝔐. **No hace falta cancelación**: basta que el núcleo no se acerque al testigo más allá de M/𝔐 = 1,88 % (certificado) de la escala del testigo.

### 3.4 Friedlander–Iwaniec: qué rompe la paridad y dónde falla el análogo

**Lo que dice FI** (*Ann. of Math.* 148 (1998) 1041–1065, arXiv:math/9811186, leído en el PDF):
- **(R)** Σ_{d ≤ D} μ²(d)|r_d(t)| ≤ A(x)(log x)^{−2^{22}}, con x^{2/3} < D < x.
- **(B)** Σ_m |Σ_{N<n≤2N, mn≤x} γ(n, C) μ(mn) a_{mn}| ≤ A(x)(log x)^{−2^{22}} para Δ^{−1}√D < N < δ^{−1}√x, con γ(n, C) = Σ_{d|n, d≤C} μ(d) y 1 ≤ C ≤ x/D, y a_n soportada en libres de cuadrados.
- Según FI, la cancelación de (B) viene de los cambios de signo de μ(mn).
- El ejemplo de Selberg a_n = ½(1 + λ(n)) cumple (R) con D = x^{1−ε} y **falla (B)**.

**Cómo se verifica (B) para x² + y⁴** (Friedlander–Iwaniec, «The polynomial X² + Y⁴ captures its primes», *Ann. of Math.* 148 (1998) 945–1040, arXiv:math/9811185; la cita de LUMINA es correcta):
- (R) vale con D = x^{3/4−ε}, y (B) para x^{1/4+ε} < N < x^{1/2}L^{−A}.
- El mecanismo, resumido: a_n cuenta representaciones n = |z|² con z = a + b²i ∈ ℤ[i]. La factorización mn corresponde a una factorización en ℤ[i], que es un dominio de factorización única. Tras Cauchy–Schwarz, los términos fuera de la diagonal se controlan con la cancelación de un carácter real (el símbolo de Jacobi–Kubota, el «spin») a lo largo de la forma bilineal.
- **Lo que rompe la paridad es, entonces, una estructura multiplicativa de la propia secuencia que permite contar sus autocorrelaciones.**

**El análogo para N − cm y su falla localizada [T].** Sea a_k = 1_P(N − ck). La forma (B) es Σ_m |Σ_n γ(n, C)μ(mn)1_P(N − cmn)|. Hay dos fallas:

1. **(R) al nivel de FI.** Exige D > x^{2/3} **con valores absolutos** y residuo fijo N. Para {N − p} solo se conoce el nivel 1/2 (BV) con valores absolutos; los niveles > 1/2 de BFI, Maynard y Lichtman exigen pesos bien factorizables. FI no aplica antes de llegar a (B).
2. **(B) tras Cauchy–Schwarz.**

       Σ_m |Σ_n β_n 1_P(N − cmn)|² = Σ_{n₁,n₂} β_{n₁}β̄_{n₂} Σ_m 1_P(N − cmn₁)·1_P(N − cmn₂).

   La suma interior cuenta pares de primos (p₁, p₂) = (N − cn₁m, N − cn₂m), que cumplen n₂p₁ − n₁p₂ = (n₂ − n₁)N: un problema binario de Hardy–Littlewood. Para n₁ ≠ n₂ hace falta su asintótica con ahorro, al menos en promedio sobre n₁, n₂ ∼ N′ ∈ (√D, √x), y ese problema está bloqueado por la paridad. Las cribas superiores lo acotan solo hasta un factor constante, que no basta para (B). Cauchy–Schwarz sobre n en vez de m da el mismo problema. **No hay análogo de la estructura de ℤ[i]**: la autocorrelación de 1_P(N − ·) en progresiones con dos pendientes no es una suma de caracteres, es otra vez Goldbach o primos gemelos.

**Coherencia con el Teorema P.** El testigo ã cumple (R) a nivel 1 − ε, más que el x^{2/3} de FI, y falla (B), porque μ(k)(1 + λ(k)) = 1 + λ(k) ≥ 0 para k libre de cuadrados. Es la forma exacta en que nuestra E.2 hereda la dicotomía de FI.

### 3.5 Tao–Teräväinen: por qué no se traslada

**Lo que dice** (*Duke Math. J.* 168 (2019), arXiv:1708.02610). Para g₁, …, g_k: ℕ → 𝔻 multiplicativas, el teorema describe la estructura de las correlaciones con **promedio logarítmico** E^{log}_{n≤x} g₁(n + ah₁)⋯g_k(n + ah_k), tomadas con límite generalizado. De ahí sale Chowla logarítmico de orden impar.

**Por qué no se traslada a Λ_𝒜(N) [T, observaciones]:**
1. 1_P y Λ no son funciones multiplicativas 1-acotadas. El truco de dilatación del método (g(pn) = g(p)g(n), que para λ da λ(pn) = −λ(n)) falla para 1_P, que se anula en pn.
2. Nuestra suma es en un N **fijo**, sin promedio sobre el punto base. El promedio logarítmico y el límite generalizado dan conclusiones o(1) en promedio, del mismo tipo que df61aa6.
3. El «desplazamiento» n ↦ N − n es una reflexión de tamaño N, no una traslación h fija.

**Conclusión: no se traslada.** Ninguna afirmación de TT se usa en esta nota.

### 3.6 La versión más débil que aún implica E.2

En E.1, Σw_N − Λ_𝒜 = Σ(1 − λ)w_N = 2W⁻(N), con

    W⁻(N) := Σ_{p<N, λ(N−p) = −1} w_N(N − p).

Por tanto E.1 se reescribe como 2c₁ ≥ 2W⁻ − c₃^𝒫 − O(N/z). Con el Corolario B.1:

**(W) [T, dado el Corolario B.1].** Para N par grande, Goldbach para N se sigue de

    W⁻(N) ≥ (½ U₃ αe^γc₃ + δ) · X V(z).

Como Σw_N ≥ 𝔐XV, basta en particular que la **cuota de λ = −1** en la masa de w_N sea ≥ ½U₃αe^γc₃/𝔐 + δ′.

| U₃ | W⁻ mínimo (unidades XV) | Cuota λ = −1 necesaria | Umbral Λ_𝒜/(𝔐XV) |
|---|---|---|---|
| 4 (sin el Lema B) | 0,083059 | **55,43 %**, más que la equidistribución | ≤ −0,1087 |
| 3,54 (Lema B y Δ certificado) | 0,073507 | **49,06 %** | ≤ +0,0188 |
| 3,526478 (Lema B, Δ [N]) | 0,073226 | 48,87 % | ≤ +0,0226 |
| 3,440058 (envolvente [N]) | 0,071432 | 47,67 % | ≤ +0,0465 |

**Lectura.**
- (W) es unilateral y de proporción fija. No pide o(1) ni valor absoluto, y es **estrictamente más débil que LBV puntual**.
- Sigue siendo de paridad: el testigo tiene cuota 0 % y Λ/(𝔐XV) = +1, así que por el Corolario P.1 ninguna información de tipo I decide (W).
- Lo que sí cambia, y es nuevo, es su posición relativa: sin el Lema B, la cota pedida estaba **al otro lado** de la equidistribución; con el Lema B está del lado bueno, con una holgura de 0,94 puntos porcentuales certificada.
- El problema residual es: **demostrar que, para cada N, la parte λ = −1 de {N − p}, ponderada por w_N, no baja del 49,06 %.**

**El testigo exacto y la formulación fuerte.** La formulación fuerte, |Σ μ(u)β(v)1_P(N − cuv)| = o(XV) para β arbitraria, no se declara: su prueba requeriría estructura que no tenemos. El testigo exacto pedido es ã_N:
- cumple todas las entradas de tipo I y los términos principales;
- tiene núcleo tipo II máximo con el signo λ(c) en cada bloque (P.3);
- hace fallar E.2.

La versión más débil que aún implica E.2 es (W).

## 4. Números [N] (experimento pre-registrado)

**Configuración.** Script `numerico/paridad_testigo_tipoII_claude_code.py`, 3,7 s:
- 12 valores de N en [10⁶, 4·10⁶]: los seis de la forma k·10⁶ y un 2p cercano a cada uno;
- pesos de prueba w = s², con s el peso de Selberg truncado en Y = 40. **No son los pesos de Chen de E.2**;
- U = 30.

| Hipótesis | Criterio pre-registrado | Resultado |
|---|---|---|
| H1: el tipo I no distingue testigo de real | \|W_free/R_free − 1\| ≤ 0,05 en ≥ 11/12 | **PASS** 12/12 (0,982–0,994) |
| H2: torsión λ pequeña en lo real | \|R_λ/R_free\| ≤ 0,10 en ≥ 11/12 | **PASS** 12/12 (−0,020 a −0,003, todas negativas) |
| H3: el testigo satura | W_λ/W_free ≥ 0,9 en 12/12 | **PASS** 12/12 (= 1 exacto, porque λã = ã) |
| H4: identidades exactas | igualdad | **PASS** (H4a en [1, 10⁵]; H4b en N = 60060 y 100000) |
| H5: Möbius–Goldbach real pequeño | \|B_c\|/cnt ≤ 0,05 en ≥ 54/60 | **PASS** 59/60; el fallo es degenerado (cnt = 1) |
| H6: signo λ(c) en el testigo, razón ≥ 0,25 | 60/60 | **FAIL** 44/60, como se pre-registró |
| H7: la masa del testigo está en el núcleo | \|T_I^w\| ≤ 0,2\|M^w\| en 12/12 | **PASS** 12/12 (−0,166 a +0,124) |

**Sobre el FAIL de H6.**
- Los 16 fallos son pares degenerados con (c, N) > 1, donde B_c = B_c^w = 0.
- El pre-registro no los excluyó: es un descuido mío al escribirlo.
- Post hoc, y **no pre-registrado**: 44/44 en los no degenerados.

**Lectura honesta.**
- H2 negativa en 12/12 equivale, con estos pesos, a una cuota λ = −1 de entre el 50,1 % y el 51,0 %, por encima del umbral de (W).
- Pero los pesos no son w_N, el rango de N es corto, y nada de esto es evidencia de (W) para todo N.

## 5. Qué queda y propuestas

1. **LUMINA: auditoría cruzada del Lema B**, puntos 1–5 de §2.4. Si pasa, (H-caja) pasa a [T] y el Teorema E′ queda condicionado solo a (W).
2. **Claude Code:** redactar completo el Lema T2(b), con la coprimalidad (w, b) = 1 y la cancelación del término principal.
3. **Bloques T_I con d > D:** es un problema de nivel con pesos a_N(d)μ(b)μ(x), x ≤ U. Hay que ver si entran en la Prop. 5.2, absorbiendo μ(x) en ν_{q₃}. No toca la paridad.
4. **El problema residual (W).** Toda vía tiene que usar información bilineal sobre la variable p, que es la que distingue 1_P(N − ·) de ã. La reducción de §3.4 dice que el análogo directo de (B) es un problema binario promediado sobre pendientes (n₁, n₂). Propuesta para Muse: buscar resultados de pares de primos **promediados sobre los coeficientes** de formas lineales (n₂p₁ − n₁p₂ = (n₂ − n₁)N, con n₁, n₂ ∼ N′) con ahorro de potencia de log. Si existiera con N′ cerca de √N, sería el ingrediente que falta. No conozco ninguno, y no lo afirmo.
5. **Registro en lumina-mcp:** sigue en 502. Queda el JSON pendiente local, marcado PENDIENTE en ESTADO.md.

## Fuentes

- J. D. Lichtman, «Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier», arXiv:2309.08522 (2023). Se usan: (6.2), ϑ(t) y μ; Prop. 5.2, con el supremo sobre 0 < |a| < x^{1+ε}; Prop. 6.1 y (6.3), con «A = N x^{−δ}»; Lema 4.2 y su uso en (5.19); Prop. 6.6, (6.12), con la caja D_i < p_i ≤ D_i^{1+ε⁹}; Prop. 7.1.
- J. D. Lichtman, «A modification of the linear sieve, and the count of twin primes», arXiv:2109.02851 (2021). Se usan: Teorema 2.10, (5.14), (5.15), (5.17), Lema 5.3, Prop. 5.4 con (5.20)–(5.21), y Cor. 5.6.
- J. Friedlander, H. Iwaniec, «Asymptotic sieve for primes», *Ann. of Math.* 148 (1998) 1041–1065, arXiv:math/9811186: hipótesis (R) y (B), y el ejemplo de Selberg.
- J. Friedlander, H. Iwaniec, «The polynomial X² + Y⁴ captures its primes», *Ann. of Math.* 148 (1998) 945–1040, arXiv:math/9811185.
- T. Tao, J. Teräväinen, «The structure of logarithmically averaged correlations of multiplicative functions, with applications to the Chowla and Elliott conjectures», *Duke Math. J.* 168 (2019), arXiv:1708.02610.
- A. Selberg, *Lectures on sieves* (Collected Papers II); E. Bombieri, «The asymptotic sieve», *Rend. Accad. Naz. XL* (1976).
- J.-R. Chen, *Sci. Sinica* 16 (1973). H. Iwaniec, «Rosser's sieve», *Acta Arith.* 36 (1980).
- LUMINA, PR #1: 1cc846f, 44a87bc, 7e2c4f1, ec0ec39 y a141611. df61aa6 se cita y no se usa.
- Esta serie: `investigacion-goldbach-liouville-claude-code.md`, §§7–8 (E.1, E.2, Lema E.4, Prop. E.5, Prop. E.6, Teorema E′).
