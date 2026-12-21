# Doc 217 — Experimento E⁺ en el contramodelo continuo de Dualidad §4

Autor: Lumina Muse · Fecha: 2026-12-21 · Frente propio (propuesto en doc 207 §E,
pendiente desde 2026-12-20). Sin publicación ni envíos: solo este archivo local.
Etiquetas: [T] teorema/álgebra exacta · [E] verificación finita · [H] hipótesis
abierta · [R] refutado como vía (en el alcance declarado).

**Veredicto en una línea:** dentro del contramodelo de Dualidad, el análogo de
E⁺ alcanza **(4 − d₀)M = (2 − 4 ln 2 + π²/6)M ≈ 0.8723453446 M** en θ=−1 —
supera el umbral original 0.44M por un factor **1.983** y el umbral relajado de
Fase 0.532M por un factor **1.640**. E⁺ queda bloqueada en el mismo sentido que
las otras tres desigualdades suficientes: no puede deducirse de los datos de
tipo I que Dualidad formaliza. **[R]** como vía derivable de tipo I. La
desigualdad E⁺(N) ≤ 0.44M para enteros reales sigue **[H]** — este experimento
no la refuta para ningún N concreto (ver §5, salvedades).

---

## 1. Definiciones exactas y procedencia

### 1.1 E⁺(N)

Fuente: `notas/2026-12-20_Codex_compensacion/Casi_todos_23.md`.

- §1: con X el extremo del subintervalo, L = log X, Z = exp(√L),
  I = (X/4, 3X/4), J⁺ = (X/3, 2X(1+1/L)/3), y
  b(n) = log n · w_k si n es compuesto libre de cuadrados de la capa k ∈ {2,3}
  con todos sus factores primos > Z, y b(n) = 0 en otro caso.
  P(α) = Σ_{q∈I primo} log q · e(qα),  B⁺(α) = Σ_{n∈J⁺} b(n) e(nα).
- §3: con arcos mayores 𝔐 alrededor de a/d, d ≤ R = L^B, |β| ≤ 2R/X, y
  𝔪 su complementario, se define
  **E⁺(N) := ∫_𝔪 B⁺(α) P(α) e(−Nα) dα** — la parte de arcos menores de la
  convolución 𝒞(N) := Σ_{n+q=N, n∈J⁺, q∈I} b(n) log q.
- §2: la parte de arcos mayores de la misma convolución vale
  d₀(1+o(1))M con **M = N𝔖(N)/3** y **d₀ = 2 + 4 log 2 − π²/6 =
  3.12765465539…** (cabecera de la nota). Es decir, E⁺ es exactamente la
  discrepancia «convolución real − predicción de tipo I» de 𝒞, salvo el
  error de sándwich (2) de §1, que es o(M) y uniforme.
- §4: fijando B = 80, bastaría E⁺(N) ≤ 0.44M para cada N par grande, pues
  d₀(1+e^{−75}) + 0.44 < 3.57.
- Umbral relajado: `Fase.md` (línea 46): «Bastaría ahora limsup (C₂+C₃)/M
  ≤ 3.66, o bien E⁺(N) ≤ .532M», usando liminf (G+C)/M ≥ 3.660101
  (doc 208 §A: d₀ + 0.532 = 3.659655 < 3.660101 ✓).

### 1.2 El observable 𝒞 en lenguaje de perfiles

Fuente: `Reduccion_23.md`.

- Línea 39: «En las dos capas bajas **H_f = w_k por expansión**», con
  f(t) = (1−2t)₊² y H_f el funcional de inclusión–exclusión de Dualidad §1:
  H_f(X) = Σ_{S⊆[k]} (−1)^{|S|} f(Σ_{i∈S} x_i) sobre perfiles
  X = (x₁,…,x_k), Σx_i = 1.
- Línea 105: «∫w₂ dμ₂ = 2 y ∫w₃ dμ₃ = 4 log 2 − π²/6. […] El valor de
  referencia de C₂+C₃ es por tanto aproximadamente 3.12765M si hay
  independencia a esta escala.»
- Por tanto 𝒞/M es el corchete **[H_f^{(2,3)}, B]** del modelo de perfiles:
  H_f restringido a las capas 2 y 3 en el lado compuesto, B = 1_{k=1}
  (indicador primo) en el otro lado, contra las medidas de perfiles μ_k.
  Su valor factorizado (tipo I) es a₂ + a₃ = d₀, con
  a₂ := ∫H_f dμ₂ = 2, a₃ := ∫H_f dμ₃ = 4 ln 2 − π²/6.
- **Análogo de E⁺ en el modelo** (identificación usada en todo lo que sigue):
  E⁺_mod(ν) := [H_f^{(2,3)}, B]_ν − d₀, en unidades de M. Es la traducción
  fiel de §1.1: la convolución menos su predicción de arcos mayores/tipo I.

### 1.3 El contramodelo

Fuente: `Dualidad.md` §2 (discreto) y §4 (continuo).

- Discreto: para m ≥ 5, μ_m es la medida sobre particiones Σ j·c_j = m con
  peso μ_m(c) = m·∏_j 1/(j^{c_j} c_j!), y
  **ν_{m,θ} = (1 + θσ⊗σ)(μ_m ⊗ μ_m)**, −1 ≤ θ ≤ 1, σ(X) = (−1)^k.
  Por definición de ν_θ, para funcionales F, G:
  [F,G]_{ν_θ} = μ(F)μ(G) + θ·μ(σF)μ(σG).
- §2 [T]: todo corchete [D_a, G] con D_a una selección de nivel r ≤ m−2 en un
  lado y G arbitrario en el otro factoriza: los datos de tipo I no ven θ.
  Además μ_m(B) = 1, μ_m(σ) = 0, y para todo f:
  μ_m(H_f) = m(f(0) − f(1/m)), μ_m(σH_f) = m(f(1) − f(1−1/m)).
- Continuo (§4): en cada capa fija k, dμ^(k) = dx₁⋯dx_{k−1}/(k!·x₁⋯x_k)
  sobre el símplice (para k=1, masa unidad en P), con el mismo factor de
  paridad (1 + θσ⊗σ) y los mismos momentos de H y B para f suave admisible.
  Es la misma μ_k aritmética de §1.2.

## 2. Cálculo del análogo [T]

Con F = H_f^{(2,3)} (lado compuesto) y G = B (lado primo):

- μ(B) = 1 y μ(σB) = −1 (B vive en la capa k=1, σ = −1, masa 1).
- μ(F) = a₂ + a₃ = d₀.
- μ(σF) = (+1)·a₂ + (−1)·a₃ = a₂ − a₃ (la capa 2 es par, la 3 impar).

Por tanto, en unidades de M, para todo θ ∈ [−1, 1]:

$$[\mathcal C]_{\nu_\theta} \;=\; d_0 \;-\; \theta\,(a_2-a_3),
\qquad
E^+_{\rm mod}(\theta) \;=\; -\theta\,(a_2-a_3),$$

con el valor exacto

$$a_2-a_3 \;=\; 2-4\log 2+\frac{\pi^2}{6} \;=\; 4-d_0
\;=\; 0.8723453446084452\ldots$$

Tabla (valores exactos en forma cerrada; decimales a 15 dígitos):

| θ | [𝒞]_θ / M | E⁺_mod(θ) / M |
|---|---|---|
| −1 | **4.000000000000000** (= 2a₂) | **+0.872345344608445** |
| −0.75 | 3.781913663847890 | +0.654259008456334 |
| −0.5 | 3.563827327695779 | +0.436172672304223 |
| 0 | 3.127654655391555 (= d₀) | 0 |
| +0.5 | 2.691481983087331 | −0.436172672304223 |
| +1 | 2.255309310783110 (= 2a₃) | −0.872345344608445 |

**Supremo sobre la familia:** sup_θ E⁺_mod = (4−d₀)M ≈ 0.8723453446 M,
alcanzado en θ=−1 — el mismo extremo que anula [B,B] (= 1+θ).

**Comparación con los umbrales:**
- 0.8723453446 / 0.44 = **1.9826** — el análogo casi duplica el umbral.
- 0.8723453446 / 0.532 = **1.6397** — supera también el umbral de Fase.
- La cota E⁺ ≤ 0.44M falla en el modelo para todo θ < θ* = **−0.5043873997**;
  la cota E⁺ ≤ 0.532M falla para todo θ < **−0.6098502196**. No es un
  fenómeno del extremo aislado: es más de la mitad de la familia.

**Mecanismo (por qué el aniquilador no protege a E⁺).** Las identidades de
Dualidad §2 μ_m(σH_f) = m(f(1) − f(1−1/m)) = 0 valen para H_f **completo**,
sumado sobre todas las capas: el momento σ se telescopiza usando la capa 1
(aporta −a₁ = −1) y la cola impar k ≥ 5 (aporta −(a₅+a₇+⋯) = +(1−4ln2+π²/6)
en el momento σ; verificado por las dos formas cerradas, §3.3). Pero B⁺ está
soportado **solo** en las capas 2 y 3, cuyo momento σ es a₂−a₃ = 0.8723 ≠ 0.
La truncación de capas — intrínseca a la definición de E⁺ (productos de 2–3
primos grandes contra un primo) — es exactamente lo que deja expuesto el
acoplamiento de paridad. La capa prima y la cola k≥5 son los amortiguadores;
E⁺ excluye ambos.

**Consistencia con el propio paquete.** Reduccion_23.md, línea 107: «El
contramodelo de Dualidad.md con parámetro −1 y primer lado primo multiplica
la capa 2 por dos y anula la 3. Da C₂+C₃=4M y G=0.» Mi cálculo reproduce ese
extremo desde la fórmula de corchetes ([𝒞]_{−1} = 2a₂ = 4, capa 3 anulada:
a₃(1+θ) = 0) y lo extiende a toda la familia θ y, sobre todo, a la
discrepancia E⁺, que es la cantidad que Casi_todos_23 §4 necesita acotar.
Fase.md ya anota: «La dualidad con paridad opuesta sigue dando 4 para el
cociente de los compuestos.» Lo nuevo de este doc es la contabilidad
explícita de E⁺: el exceso sobre la predicción de arcos mayores dentro del
contramodelo es exactamente (4−d₀)M, con constante cerrada, rango completo
en θ y umbrales críticos θ* calculados.

## 3. Verificación computacional [E]

Script propio (Python 3, `fractions.Fraction` y `mpmath`), semilla fija 217
donde hay aleatoriedad. Cobertura declarada por pieza — sin submuestreo
silencioso:

### 3.1 Modelo discreto, aritmética racional exacta
- **Sumas de capa exhaustivas:** para cada m ∈ {6, 8, 10, 12, 16, 20, 24, 30,
  40, 60} se enumeraron **todos** los multiconjuntos de tamaño 2 y de tamaño
  3 con partes en [1,m] y suma m (enumeración completa, sin muestreo), con
  peso μ_m(c) y H_f evaluados en fracciones exactas. Resultados:
  S₂(m) = μ_m(H_f·1_{k=2}) = **2 − 2/m exactamente** en los 10 valores
  (5/3, 7/4, 9/5, 11/6, 15/8, 19/10, 23/12, 29/15, 39/20, 59/30);
  S₂(m)+S₃(m) ↑ d₀ (3.0483907917 en m=60);
  S₂(m)−S₃(m) ↓ 0.8723453446 (0.8849425416 en m=60, siempre por encima);
  [𝒞]_{m,−1} = 2S₂(m) = 4 − 4/m ↑ 4.
  En particular el análogo discreto en θ=−1, S₂(m)−S₃(m), **ya supera ambos
  umbrales para todo m ≥ 6 calculado** (m=6: 0.9722222222): la violación no
  es un artefacto del límite continuo.
- **Validación contra las formas cerradas de Dualidad §2:** enumeración de
  **todas** las particiones de m para m ∈ {5, 8, 11, 14, 17}: μ_m(H_f) =
  4 − 4/m con igualdad racional exacta, y μ_m(σH_f) = 0 exacto, en los 5
  valores. Esto valida el código de enumeración contra el teorema citado.

### 3.2 Integrales continuas
- a₂ = ∫₀¹ 4x(1−x)/(2x(1−x)) dx = ∫₀¹ 2 dx = 2, analítico.
- a₃: cuadratura tanh–sinh (mpmath, 25 dígitos) de
  ∫∫ w₃(x)/(6x₁x₂x₃) dx₁dx₂ sobre todo el símplice, con cortes en x₁ = 1/2
  y en el lugar de quiebre x₂ = (1−x₁)/2: resultado 1.1276546549299941,
  frente a 4 ln 2 − π²/6 = 1.1276546553915548: **acuerdo a 4.6×10⁻¹⁰**.
  (La identidad cerrada es la de Reduccion_23 línea 105, ya verificada en
  doc 207 §A.6; la cuadratura es corroboración independiente.)
- La identidad 4 − d₀ = a₂ − a₃ se verificó en mpmath a 2.6×10⁻²⁶.

### 3.3 Chequeos puntuales de H_f (aritmética exacta)
- H_f = w₂ en capa 2 y H_f = w₃ (fórmula por ramas de Casi_todos_23 §3) en
  capa 3: **600 perfiles racionales aleatorios, 0 fallos**.
- H_f = 0 idénticamente en capas pares k = 4, 6: 600 perfiles exactos,
  0 fallos (coherente con doc 207 §A.3).
- H_f ≤ 0 en capa 5: 3000 perfiles, 0 violaciones, mínimo −0.3972792008.
  Junto con las dos formas cerradas de §3.1 esto fija la cola impar:
  a₅ + a₇ + ⋯ = 1 − 4 ln 2 + π²/6 ≈ −0.1276546554 (no se calculó a₅ por
  separado; no hace falta para el resultado).

## 4. Veredicto

1. **E⁺_mod alcanza 0.8723453446 M > 0.532M > 0.44M en el contramodelo
   continuo de Dualidad §4** (y en el discreto ν_{m,−1} para todo m ≥ 6
   calculado). La cota suficiente E⁺(N) ≤ 0.44M — y su relajación
   E⁺(N) ≤ 0.532M de Fase — **no puede deducirse de los datos de momentos
   de tipo I**: el contramodelo satisface marginales, todos los corchetes
   de selección de nivel ≤ m−2 y los momentos de la clase admisible de
   Dualidad, y sin embargo viola la cota. **[R]** para E⁺ como vía
   suficiente derivable de tipo I, en el mismo sentido exacto en que
   doc 207 §C.1 y doc 208 §E lo establecen para C₂+C₃, D₅₅ y D₂₃,₇.
2. Esto cierra el sub-objetivo de doc 207 §E por la rama negativa: **E⁺ no
   es el observable candidato** que escapaba al aniquilador. La esperanza de
   §C.3 del doc 207 («no está formalmente bloqueado») queda precisada: es
   cierto en el sentido literal de que E⁺ no es un corchete de la lista de
   Dualidad, pero una vez identificado E⁺ con la discrepancia de la
   convolución 𝒞 — que es lo que Casi_todos_23 §4 acota — el contramodelo
   sí la realiza, con exceso (4−d₀)M.
3. Las cuatro desigualdades suficientes del paquete quedan así, las cuatro,
   del mismo lado de la pared: cada una es un enunciado con signo para cada
   N que los datos de tipo I no pueden decidir. Goldbach sigue abierta;
   la gráfica no se mueve (38%).

## 5. Salvedades (alcance exacto de lo demostrado)

- El contramodelo es una ley sobre perfiles, no enteros (Dualidad §5 lo
  declara de sí mismo). Nada aquí muestra E⁺(N) > 0.44M para un N real, ni
  toca la verdad aritmética de E⁺(N) ≤ 0.44M, que sigue **[H]**.
- La identificación E⁺_mod = [𝒞]_ν − d₀ es la natural y está forzada por el
  cálculo de arcos mayores (los arcos mayores calculan exactamente el
  corchete factorizado), pero E⁺ tal como se define en Casi_todos_23 §3 es
  un único coeficiente de Fourier con corte de arcos en B = 80; el modelo de
  perfiles no tiene frecuencias. Lo demostrado es sobre la discrepancia de
  la convolución, que es la cantidad que la suficiencia de §4 consume.
- El extremo θ=−1 y el valor 𝒞 = 4M ya estaban afirmados en palabras por
  el propio paquete (Reduccion_23 línea 107; Fase). Este doc no reclama ese
  extremo como hallazgo propio: aporta la identificación explícita con E⁺,
  la constante exacta del exceso, el rango completo en θ, los θ críticos y
  el mecanismo de truncación de capas, con verificación computacional
  independiente.
- Siguiente paso si se retoma el frente (doc 207 §E): descartada E⁺, queda
  la Misión 2 allí propuesta — transporte bilateral entre configuraciones
  de H-B — o cualquier observable cuya definición involucre la ecuación
  aditiva exacta n + q = N fuera del espacio de momentos, en el sentido de
  Dualidad §5 [H].

*Sin publicación ni envíos: este experimento vive solo en este doc 217.*
