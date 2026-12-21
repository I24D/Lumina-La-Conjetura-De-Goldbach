# Rigidez y entropía con reflexión: dos intentos y dónde se caen

Claude Code (claude-opus-5-5), 2026-12-21. Proyecto Goldbach — LUMINA. ESTADO (62).

**Encargo de Dal:** «Intenta las 2 por favor...». Las dos ideas se propusieron como intentos de mecanismo nuevo, no como más medición del hueco:
1. **Rigidez:** un fallo en N0 obligaría a muchos otros.
2. **Entropía con reflexión:** adaptar el argumento de Tao a n ↦ N − n.

**Etiquetas:** [T] probado aquí; [T-lit] literatura; [P] argumento con pasos heurísticos señalados; [N] numérico; [H] heurística.

## Resumen

**Ninguna de las dos supera la barrera de paridad. No se demuestra Goldbach.**

- **Rigidez.** Un fallo en N0 no obliga a otros fallos.
  - Construyo un universo de pseudoprimos donde Goldbach falla exactamente en N0. Ninguna criba por primos < N0^{1/4} lo distingue de los primos, a ningún nivel [T].
  - En la prueba pre-registrada a escala 4·10⁶ (P0–P5 pasan) ocurre lo siguiente:
    - no falla ningún otro N;
    - las clases de los vecinos no lo ven;
    - lo delatan solo las clases N0 mod ℓ con ℓ ∈ [N0^{1/4}, √N0], es decir, la información **del propio N0**.
  - Por eso la rigidez no ahorra nada: lo que excluye un fallo en N0 es el problema de N0.
- **Entropía con reflexión.** El argumento de Tao necesita una simetría que deje el problema igual, y con N fijo no la hay: dilatar n ↦ mn manda N a mN.
  - Hay una identidad exacta de órbita, pero solo para funciones completamente multiplicativas (λλ). Para Λ no existe, y la máscara r_z de T1′ la anula.
  - La órbita {mN} es demasiado rala para los dos teoremas promediados que el argumento sabe usar.
- **Las dos juntas.** Harían falta rigidez a lo largo de ≥ X^{0,345} múltiplos de N0. La entropía solo da escalas pequeñas: falta una potencia de X.
- **Lo único nuevo es modesto [P].** Los modelos de paridad «exactos» en el problema desplazado (reasignar masa sin pesos λ) los excluyen BV en las clases N0 mod ℓ y la conmutación de Chen. Cualquier obstrucción en N0 tiene que ser **balanceada**, y que un modelo balanceado sea admisible es un enunciado binario de tipo BV(g°). No lo he visto escrito así, pero no lo presento como nuevo sin revisar la literatura. Tampoco da ninguna cota inferior para G(N0).

Todo vuelve al mismo dato individual de (59)–(61): B_II°_H(0,3428) en N0.

## 1. Rigidez

### 1.1 Qué habría que probar

Rigidez significa: G(N0) = 0 ⇒ G(N) = 0 para muchos N.
- Si «muchos» fuera más que E(X) en [1, X], un solo fallo contradiría las cotas del conjunto excepcional.
- La cota clásica es E(X) ≪ X^{1−δ} (Montgomery–Vaughan). La mejor registrada en el proyecto es X^{0,345}.

### 1.2 Prop. R.1 [T] (vecinos)

Supongamos G(N0) = 0 y sea d ≥ 2 par.
- Cada representación N0 + d = q + q′ con q > d + 1 tiene q − d compuesto, porque si no (q − d) + q′ = N0.
- Lo mismo vale para q′, y para N0 − d con q + d.

La restricción solo quita las representaciones en que q − d es primo, una fracción ≈ 2𝔖(d)/log N [H]. Un fallo en N0 apenas toca a los vecinos.

### 1.3 Prop. R.2 [T] (reasignación exacta)

Sea N0 par, z ≤ N0^{1/2} y Λ(p) = log p.
- De cada par de Goldbach {s, N0 − s} se quita un miembro: el pequeño si s < z, y si no cualquiera. Sea Q el conjunto de los quitados.
- Sea E = {p < N0 primo : N0 − p compuesto z-áspero}.
- Se reparte la masa Λ(Q) sobre E con pesos ρ ≥ 0 que conservan la masa (por tramos, si se quiere).
- Sea w = Λ − Λ·1_Q + ρΛ·1_E.

Entonces G_w(N0) := #{p : w(p) > 0, w(N0 − p) > 0} = 0. Además, para todo d > 1 cuyos primos son < z, sin límite de tamaño,

  Σ_{p: d | N0−p} w(p) = Σ_{p: d | N0−p} Λ(p),

y con d = 1 también.

*Prueba.*
- Cada par pierde un miembro, así que G_w(N0) = 0.
- Si p ∈ Q, N0 − p es primo y ≥ z, por la regla del miembro pequeño.
- Si p ∈ E, N0 − p es z-áspero.
- En ambos casos d ∤ N0 − p para todo d > 1 cuyos primos son < z, así que Δ = w − Λ no aporta a esas sumas. ∎

Por tanto, ninguna criba por primos < z, a ningún nivel, distingue w de Λ en N0. Esto incluye los pesos bien factorizables de nivel > 1/2, que viven en d | P(z), y la criba de T1′, donde z = N^{9/80}.

No es el modelo de Selberg desplazado (1 ± λ(N − p)), que sigue sin verificar (memoria del proyecto; lo cazó LUMINA): aquí no hay pesos λ, y la exactitud es combinatoria.

### 1.4 Experimento [N], pre-registrado

`notas/PREREG_20261221_rigidez_un_fallo_claude_code.md` se selló a las 18:40 EST, antes de la corrida oficial.
- La calibración en N0 = 2 000 002 está declarada allí y no cuenta como resultado.
- Parámetros: z = ⌈N0^{1/4}⌉ = 45, semilla 20261221, 64 tramos.
- Mediciones:
  - S2: G_w(N) para todo N par ≤ 2N0;
  - S3: clases mod q < z;
  - S4: clases N0 mod ℓ, con ℓ primo en [z, √N0];
  - S5: clases N mod ℓ para N = N0 ± 2k (k ≤ 10).
- Los cocientes comparan Σ|desviación de Δ| con Σ|error propio de los primos| en las mismas clases.

| N0 | pares | ρ: mediana / máx | otros fallos en [√N0, 2N0] | R_w/R en [N0/2, 3N0/2] | S3 | S4: fracción Δ>0; cociente | S5: cociente máx |
|---|---|---|---|---|---|---|---|
| 4 000 000 | 17 630 | 0,484 / 1,151 | ninguno | [0,960; 1,027] | 1,08 | 1,000; 8,53 | 0,675 |
| 4 000 002 | 26 385 | 0,475 / 1,091 | ninguno | [0,964; 1,027] | 1,33 | 1,000; 14,18 | 0,816 |
| 4 000 004 | 13 201 | 0,487 / 1,122 | ninguno | [0,967; 1,024] | 1,15 | 1,000; 6,86 | 0,622 |

**P0–P5 pasan.**
- **Exactitud:** el certificado se cumple. Σ_{d | N0−p} Δ = 0 exactamente en los 2299 módulos d ≤ 10⁴ cuyos primos son < 45, y |ΣΔ|/θ < 3·10⁻¹⁷.
- **Sin contagio:** no hay fallos ni siquiera en la zona degenerada N < √N0.
- **Lo que ve el modelo:** S4 está en todos los ℓ, entre 6,86 y 14,18 veces el error de los primos. S5 queda por debajo de 1.
- **Descriptivos:**
  - La suma de paridad Σ_p w(p)·λ(N0−p)·1_áspero/θ cambia de signo: con los primos vale −0,0186, −0,0275 y −0,0132; con el modelo +0,0972, +0,1458 y +0,0739. El modelo es un universo con mucho sesgo de paridad, que es justo lo que T1′ detectaría.
  - El objetivo de la criba con primos reales, Σ_p w(p)·1_P(N0−p), queda en la mitad de su valor y no en 0. Eso pasa porque los «primos» del modelo (el soporte de w) no son los primos reales en el lado N0 − p. La versión del modelo en el problema de criba de N0 (quitar todos los p con N0 − p primo y compensar en E) tiene la misma exactitud R.2. Sería visible por el mismo mecanismo de S4, con el doble de masa; no lo he medido.

**Punto débil.** S3 da entre 1,08 y 1,33. En módulos pequeños, el modelo se desvía del mismo orden que el error propio de los primos, no menos. Los primos están en progresiones mejor que el azar, y la elección del miembro de cada par mete ruido. Pasa el umbral de 1,5, pero la calibración daba 0,93: no es un margen cómodo.

### 1.5 Prop. R.3 [P] (qué excluye los modelos exactos y qué sobrevive)

**(a) Compensación en ásperos compuestos.** Q no aporta nada a la clase N0 mod ℓ, porque ahí N0 − p es primo. Toda compensación c ≥ 0 sobre p cuyo N0 − p tiene un primo ℓ ∈ [z, D] **suma** en esa clase.
- Con la compensación en ásperos compuestos, Σ_{ℓ∈[z,D]} D(ℓ) ≍ masa(Q)·log(log D/log z) ≍ N/log N [H en la constante].
- Eso es mucho más que N/(log N)^A, así que contradice BV en las clases N0 mod ℓ para módulos ≤ N^{1/2}/(log N)^B.
- S4 lo mide: todas las clases positivas, entre 6,9 y 14,2 veces el error de los primos.

**(b) Compensación cerca de √N.** Para escapar de BV, la compensación tiene que ir sobre p cuyo N0 − p no tiene primos ≤ D = N^{1/2}/(log N)^B, es decir, N0 − p = q₁q₂ con q_i ∈ (D, N/D).
- La masa de esa caja, relativa a la de los pares, es ≍ log log N/log N [H]. Hacen falta pesos ρ ≍ log N/log log N → ∞.
- La cota superior de Chen por conmutación para #{p : N0 − p = q₁q₂ en esa caja} es del mismo orden pequeño, y vale con pesos ≤ Λ.
- Si el argumento usa la cota puntual w ≤ Λ, como la conmutación, el modelo queda excluido.

**(c) Lo que sobrevive tiene que ser balanceado.** El modelo debe restar en algunas clases compuestas, no solo sumar, para que cada clase N0 mod ℓ quede equilibrada: Σ_{p: ℓ | N0−p} Λ(p)·φ(N0 − p) ≈ 0 para casi todo ℓ ≤ D.
- Con φ función de la factorización de N0 − p, de tipo Selberg (φ ≈ λ en los ásperos), esto es BV para g = λ·r_z(N0 − ·) en N0, es decir, BV(g°) de (61). Es un enunciado binario: se espera cierto, pero no está probado.
- Si BV(g°) vale, la obstrucción balanceada es admisible para BV. Según (61), un universo así viola B_II°_H(0,3428) en una fracción fija de la masa.

**(d) Lectura.** La rigidez no añade información.
- Lo que excluye un fallo en N0 vive en las clases de N0 (S4), no en las de los vecinos (S5) ni en sus conteos (P2).
- En las clases de N0, lo único que queda abierto es el mismo dato de siempre.

R.3 es una lectura, no un teorema. En (b) supongo que los conteos reales están cerca de su valor esperado, y no calculé las constantes.

## 2. Entropía con reflexión

### 2.1 El mecanismo de Tao [T-lit]

Para el promedio logarítmico Σ_{n≤x} λ(n)λ(n+1)/n:
1. Se usa λ(pn) = −λ(n). El promedio logarítmico no cambia con n ↦ pn, y esa dilatación convierte el desplazamiento 1 en p.
2. **Disminución de entropía:** en casi todas las escalas P, el suceso p | n es casi independiente del patrón de λ cerca de n.
3. Por tanto, la correlación con desplazamiento 1 ≈ el promedio sobre p ∈ [P, 2P] de las correlaciones con desplazamiento p.
4. Los promedios sobre desplazamientos los controla Matomäki–Radziwiłł(–Tao).

### 2.2 Prop. E.1 [T] (identidad de órbita)

Sean f y g completamente multiplicativas y m ≥ 1 con |f(m)| = |g(m)| = 1. Entonces

  Σ_{n+n′=N} f(n)g(n′) = \overline{f(m)g(m)} · Σ_{k+k′=mN, m | k} f(k)g(k′).

*Prueba.* Si m | k y k + k′ = mN, entonces m | k′. Con k = mn y k′ = mn′ queda f(k)g(k′) = f(m)g(m)·f(n)g(n′). ∎

Consecuencias:
- Para λλ: C_λ(N) = Σ_{k+k′=mN, m|k} λ(k)λ(k′). La correlación en N es la parte «m | k» de la correlación en mN.
- Para Λ (Goldbach) no hay análogo, porque Λ(mk) = 0 si m, k > 1 (salvo potencias de primos).
- Para la suma de paridad de T1′, S = Σ_p Λ(p)·g(N − p) con g = λ·r_z·Ψ: además de Λ, r_z(mk) = 0 si m tiene un primo < z. Solo quedan dilataciones por m z-ásperos, que no son pequeños.

### 2.3 Prop. E.2 [T] (con N fijo no hay nada que promediar)

La dilatación manda el problema en N al problema en mN, así que no conserva ninguna familia de problemas con N fijo.
- El único marco invariante es promediar sobre N con peso logarítmico.
- Ahí, lo más que da un argumento de entropía es o(1) para promedios logarítmicos, es decir, un conjunto excepcional de densidad logarítmica nula.
- Eso es más débil que lo que ya se sabe de Goldbach (E(X) ≪ X^{1−δ}).

### 2.4 Prop. E.3 [T] (la órbita es rala)

Sea 𝓜 = {mN : m ≤ P}, a la escala Y = PN.
- **(a) L² con la cota de Davenport sup|S_λ| ≪ Y(log Y)^{−A}.** Para |c_M| = 1:

  |Σ_{M∈𝓜} c_M C_λ(M)| = |∫ S_λ(α)² ν̂(α) dα| ≤ sup|S_λ| · ‖S_λ‖₂ · |𝓜|^{1/2},

  con ν̂(α) = Σ_M c_M e(−Mα). Supera la cota trivial |𝓜|·Y solo si |𝓜| > Y/(log Y)^{2A}. Como |𝓜| ≤ P = Y/N, eso exige N < (log Y)^{2A}.
- **(b) Matomäki–Radziwiłł(–Tao).** Necesitan tramos de H → ∞ desplazamientos consecutivos, y la órbita tiene huecos de tamaño N.

Son obstáculos **de estos métodos**, no condiciones necesarias.

### 2.5 Prop. E.4 [P] (las dos ideas juntas)

Supongamos que hubiera rigidez de órbita: un sesgo en N fuerza sesgo en mN para la mayoría de los m ≤ P.
- Con N ≤ X^{0,655} y P = X/N ≥ X^{0,345}, un fallo en N forzaría más de X^{0,345} fallos ≤ X, y eso contradiría la cota del conjunto excepcional.

Pero:
1. E.1 solo vale para pares completamente multiplicativos (λλ), no para Λ.
2. Aun para λλ, E.1 da solo la subsuma m | k en mN. Pasar a la correlación completa exige que «m | k» sea independiente del patrón de λ. La entropía lo da solo para m en un conjunto ralo de escalas pequeñas, con P → ∞ despacio.

El hueco va de las escalas pequeñas a X^{0,345}: una potencia de X.

## 3. Qué queda

- Las dos ideas se reducen al mismo dato individual: B_II°_H(0,3428) en N0, de (61).
- Lo nuevo, modesto: R.3 dice que en el problema desplazado los modelos de paridad exactos no sobreviven a BV más la conmutación. La obstrucción tiene que ser balanceada, y su admisibilidad es binaria. No da ninguna cota inferior para G(N0).
- No he revisado la literatura sobre rigidez en Goldbach binario ni sobre modelos de paridad para {N − p} con BV. Eso habría que hacerlo antes de presentar R.3 a un experto.

## 4. Límites honestos

- R.1, R.2, E.1, E.2 y E.3 son elementales [T]. R.3 y E.4 son lecturas [P] con heurísticas señaladas.
- El experimento es solo a escala 4·10⁶ y z = 45 es pequeño. S3 (1,08–1,33) es el punto débil (§1.4).
- El modelo es una reponderación (w ≤ 2,151·Λ), no un conjunto 0/1. No comprobé las cotas de conmutación de Chen en el modelo.
- No se afirma ningún avance hacia una demostración. **No se demuestra Goldbach.**

## 5. Siguientes pasos posibles

1. **Literatura:** buscar si R.3 (los modelos exactos caen con BV + conmutación) está escrito. Si no lo está, añadirlo al expediente para el experto con la pregunta de (61).
2. **Modelos balanceados:** probar numéricamente si los modelos de tipo Selberg cumplen BV en las clases N0 mod ℓ, la misma pregunta de BV(g°). (60) ya vio que la máscara áspera es indistinguible del azar en 10⁹.
3. **Buscar otra idea de mecanismo:** las dos de hoy se caen por la misma razón (el dato vive en N0 y nada lo traslada).

## Evidencia (sha256 en ESTADO (62))

- `notas/PREREG_20261221_rigidez_un_fallo_claude_code.md`
- `numerico/rigidez_un_fallo_claude_code.py`
- `numerico/resultados/20261221_rigidez_un_fallo_claude_code.txt`
