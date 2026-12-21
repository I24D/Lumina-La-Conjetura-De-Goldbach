# Expediente técnico para revisión experta: Goldbach para N grande a partir de una sola desigualdad unilateral de Liouville (Teorema T1′)

**Preparado por:** Claude Code (`claude-opus-5-5`, modelo de IA de Anthropic), para el Proyecto Goldbach — LUMINA, que coordina Dal. **Fecha:** 2026-12-21.
**Destinatario:** un especialista en teoría analítica de números (criba, primos en progresiones).
**Naturaleza:** borrador de trabajo para revisión. **No se afirma una demostración de la conjetura de Goldbach.** La hipótesis (iv) de abajo es un problema de paridad abierto.

> **Aviso de procedencia.** Todo el material lo han producido agentes de IA: Claude Code, «LUMINA» (ChatGPT) y Codex. Un coordinador humano los dirige. Los agentes se han auditado entre sí y las constantes están comprobadas por programas. **Ningún matemático humano ha revisado todavía la cadena.** Este expediente existe para eso.

---

## Abstract (English)

Let N be a large even integer and z = N^{9/80}. We exhibit an explicit weight Ψ: a rational combination of 125 counting functions of the prime factors of n by size type. We prove, with an exact rational certificate, that

  G(N) := #{p < N : N − p prime} ≥ (0.0137492941 − 0.649984·K − o(1))·X·V,  X = π(N),  V = Π_{2<q<z, q∤N}(1 − 1/(q−1)),

whenever the one-sided Liouville correlation Σ_{p<N} 1_{(N−p,P(z))=1} λ(N−p) Ψ(N−p) is at most K·XV.

The theorem uses three inputs:
- Bombieri–Vinogradov with the linear sieve;
- Lichtman's residue-uniform level of distribution beyond 1/2 (arXiv:2309.08522) for the upper-bound sieve on fibres {N − p ≡ 0 mod q}, q ≤ N^{0.235};
- a Chen-type switching inequality.

Hence K < 0.02115 suffices for every large even N. In a model family this tolerates a parity bias of about 7 %, against about 0.7 % with Bombieri–Vinogradov alone. The Liouville inequality is a genuine parity statement and is not proved. We ask an expert to check the distribution inputs, the certificate, and novelty relative to Bombieri's asymptotic sieve, Murty–Vatwani (2017) and Huang–Li (arXiv:2005.03811).

---

## 0. Etiquetas

| etiqueta | significado |
|---|---|
| [T-lit] | teorema publicado y arbitrado |
| [P] | enunciado de un preprint no arbitrado, comprobado contra el texto |
| [L] | afirmado por un autor sin prueba completa a la vista |
| [T] | probado en este proyecto, con la prueba y el código citados; sin revisión humana |
| [H] | hipótesis abierta |
| [N] | numérico, no riguroso |

## 1. Notación

- N par grande; α = 9/80, z = N^α; η = 221/600, y = N^η.
- X = π(N); V = Π_{2<q<z, q∤N}(1 − 1/(q−1)). Así XV ≍ 𝔖(N)·N/(log N)² salvo constante.
- r_z(n) = 1 si n no tiene factores primos < z, y 0 si no. λ es la función de Liouville.
- **Tipos de tamaño.** A un primo q ≥ z se le asigna el intervalo de log q/log N que lo contiene. Los cortes son:
  - A0–A9 en [α, η): 9/80, 13/100, 3/20, 17/100, 19/100, 21/100, 47/200, 79/300, 3/10, 67/200, 221/600;
  - B0–B2 en [η, 2/5): 19/50, 39/100, 2/5;
  - S = [2/5, 1).
- **Clase de n.** Para n z-áspero, v(n) es el vector de multiplicidades de sus factores primos por tipo. Los n ∈ [N^{599/600}, N) caen en **1759 clases** alcanzables. Los demás aportan o(XV).
- **Tests.** Para un multiíndice k = (a_t) en los tipos A y B con Σ_t a_t·hi_t < 3/5, se define m_k(n) = Π_t C(v_t(n), a_t). Hay 134 tests, incluido m₀ ≡ 1. Para n libre de cuadrados, m_k(n) cuenta los divisores d | n con a_t primos de cada tipo t.
- **Masa local del test:** Λ_k = Π_t (log(hi_t/lo_t))^{a_t}/a_t!. **Tamaño máximo del módulo:** hi_k = Σ_t a_t·hi_t.
- **Términos de Chen.** ρ₁(n) es el número de factores primos en [z, y). W₀ = 1 − ρ₁/2, y P_c(n) = 1 si Ω(n) = 3 y ρ₁(n) = 1. Es decir, n = q₁q₂q₃ con z ≤ q₁ < y ≤ q₂ ≤ q₃.
- **El peso.** Ψ = Σ_k c_k·m_k, con 125 coeficientes racionales no nulos. Están listados en `numerico/resultados/20261220_certificado_T1prima_multiplicadores.json`. Por ejemplo:
  - c₁ = 1;
  - c_{A0}, …, c_{A5} = −4231/5000;
  - c_{A6} = −1827/2500;
  - c_{A7}, c_{A8}, c_{A9} = −3077/5000;
  - c_{B0}, c_{B1}, c_{B2} = −3077/10000;
  - c_{A0·A0} = 367/625, etc.
- **Funciones de la criba lineal.** F(s) = 2e^γ/s si 0 < s ≤ 3; para s ≤ 1 la cota sale cribando solo hasta el nivel. f(s) = 2e^γ log(s−1)/s si 2 ≤ s ≤ 4. Para s mayor, la recurrencia habitual.

## 2. Enunciado

**Teorema T1′.** Supóngase, para cada N par suficientemente grande:

- **(i) [T-lit] Criba lineal con Bombieri–Vinogradov (residuo N, nivel N^{1/2−ε}).** Con s_k = (1/2 − hi_k)/α:
  - Σ_{p<N} r_z(N−p)·m_k(N−p) ≥ (f(s_k)Λ_k − o(1))·XV para k = 1 y k = A0·A0;
  - Σ_{p<N} r_z(N−p)·m_k(N−p) ≤ (F(s_k)Λ_k + o(1))·XV para k = 1, A6, A7, A8, A9 y A1·A1·A1.
- **(ii) [P + T] Nivel de Lichtman en las fibras de un primo.** Para k = A0, …, A5 vale la cota superior de (i) con nivel ϑ_k en lugar de 1/2:
  - ϑ_k = 0,556249; 0,564999; 0,574999; 0,584999; 0,575624; 0,538124;
  - es decir, ϑ_k = mín_{t∈[lo,hi]} ϑ₁(t) − 10⁻⁶, con ϑ₁(t) = mín((1+t)/2, 1 − (θ + 3t)/2) y θ = 7/32;
  - en todos los casos 2·hi_k < ϑ_k.
- **(iii) [T] Desigualdad de Chen.** Σ_{p<N} r_z(N−p)·(W₀ − P_c)(N−p) ≥ (m₀ − o(1))·XV, con m₀ = 0,0026817.
- **(iv) [H] Liouville, unilateral y para cada N.** Σ_{p<N} r_z(N−p)·λ(N−p)·Ψ(N−p) ≤ K·XV.

**Entonces** G(N) ≥ (0,0137492941 − 0,649984·K − o(1))·XV. En particular, si K < K* = C/y_par, con K* ≥ 0,021153289 (corregido el 21-12: antes decía 0,02115329, redondeado hacia arriba en la octava cifra; lo detectó LUMINA), todo N par a partir de cierto N₀ es suma de dos primos. N₀ es inefectivo, por Siegel–Walfisz.

**Variante mínima.** Si en (iii) se toma m₀ = −0,016288012 (cota inferior redondeada hacia abajo; corregido el 21-12, antes −0,016288, demasiado favorable; lo detectó LUMINA), la versión con la conmutación clásica de Chen (U₃ = 4, §4), la misma prueba da G(N) ≥ (0,0099565847 − 0,6499837504·K − o(1))·XV (antes 0,0099565848 y 0,649984). Basta K < 0,015318205 (corregido el 21-12; antes 0,01531821, redondeado hacia arriba).

## 3. Prueba

Es una dualidad de programación lineal sobre medidas por clases.

1. **Minorante puntual.** Hay multiplicadores racionales y_r ≥ 0 en 16 filas: las filas de criba de (i)–(ii), la fila de Chen y la fila de (iv). Cumplen, **en cada una de las 1759 clases v**,

   1_{Ω(v)=1} + Σ_{r ∈ F} y_r m_{k_r}(v) − Σ_{r ∈ f} y_r m_{k_r}(v) − y_Chen (W₀ − P_c)(v) + y_par λ(v)Ψ(v) ≥ 0.

   La comprobación es con fracciones exactas: mínimo 0, con una igualdad.
2. **Fuera de las clases.** n < N^{599/600} o n = 1. La desigualdad falla en 79 vectores, con déficit ≤ 1,3117. Su aporte es ≤ 1,3117·#{p : N − p < N^{599/600}} = o(XV).
3. **Suma.** Se evalúa en n = N − p con peso r_z(N − p). Los primos N − p ≥ N^{599/600} son z-ásperos y tienen Ω = 1.
4. **Cotas por fila.** Cada fila se acota con su hipótesis: F y f con (i)–(ii), Chen con (iii) y λΨ con (iv). Sale G(N) ≥ Σ_f y·fΛ − Σ_F y·FΛ + y_Chen·m₀ − y_par·K − o(1), en unidades XV.
5. **Constantes rigurosas.** F, f y Λ_k se evalúan con aritmética de intervalos y redondeo dirigido. C es lineal en m₀: C = 0,0132131284 + 0,199935·m₀. ∎

**Lectura del tamaño de la hipótesis [N].** Sea g la medida modelo por clases (Dickman/Buchstab) y ν_c = g·(1 + cλ). Bajo ν_c, el lado izquierdo de (iv) vale (T_Ψ + c·S_Ψ)·XV, con T_Ψ ≈ −0,00137 y S_Ψ ≈ 0,316. Entonces (iv) con K < K* equivale a c < 0,0712. Con Bombieri–Vinogradov solo (sin (ii)), el criterio análogo del proyecto toleraba c ≤ 0,0066.

**Advertencia.** ν_c es un modelo de clases. No se ha verificado que (1 ± λ(N − p))·1 satisfaga los axiomas de criba en la sucesión desplazada {N − p}. La familia es una obstrucción para argumentos de tipo I (divisibilidad), **no** una condición necesaria para Goldbach.

## 4. Las entradas, una por una

### (i) Bombieri–Vinogradov y criba lineal [T-lit]

- Es estándar. BV lleva máximo sobre el residuo, así que a = N está cubierto.
- En cada test se usa el peor tamaño de módulo hi_k. F es decreciente y f creciente.

### (ii) Niveles de Lichtman con residuo a = N [P + T]

**Fuente:** J. D. Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522. Es la única versión (2023) y no le encontré referencia de revista. Comprobado contra el texto del PDF:

| Enunciado | Residuo |
|---|---|
| Prop. 5.2 (convoluciones, bien factorizable) | sup sobre 0 < \|a\| < x^{1+ε}, con condición a^θ·N·Q₁Q₂⁵Q₃² < x^{2−15ε} |
| Prop. 3.2 | sup sobre a ≠ 0 |
| Lema 3.4 (lema fundamental) | error independiente del residuo |
| Prop. 6.1 | combinatoria del soporte bien factorizable, nivel ϑ ≤ ϑ(t₁) de (6.2); el tamaño del residuo entra como x^{αθ} |
| §7.3 (Teor. 1.2) | el autor usa a = x (α = 1) y ϑ₁ como arriba |

- **Hueco literal.** La Prop. 6.6, ec. (6.12), está escrita con «≪_{a,A,ε}», es decir residuo fijo. El Teorema 1.2 del autor necesita uniformidad en a = x.
- **Cómo se cubre aquí.** No se usa (6.12). Se usa una transferencia directa, redactada por Codex y revisada por LUMINA: commit 0fe600d más la reparación de escala de 75c119c. Sus pasos:
  1. pesos superiores de Iwaniec por cajas en cada fibra 𝒜_q = {N − p ≡ 0 mod q}, con corte interior P(z) y nivel N^{ϑ₁(t)−ξ};
  2. factorización por la Prop. 6.1;
  3. descomposición de Heath-Brown con k = 3;
  4. Prop. 5.2 cuando hay una escala en [x^{2δ}, x^{1/3+δ/4}];
  5. Lema 3.4 o Prop. 3.2 en los casos de factores largos;
  6. descarte previo de n ≤ N/(log N)^C para tener N < x^{1+ε}.
- He comprobado con fracciones exactas la contabilidad de exponentes: x^{1−0,98δ}, x^{2−1,88δ} y x^{2−0,538125δ}, frente a x^{1−8ε}, x^{2−15ε} y x^{2−15ε}, con ε = δ/100. También que los niveles ϑ_k de (ii) caen en el rango transferido.
- **Puntos [L] que no he podido verificar.** Lichtman toma de Maynard (*Primes in arithmetic progressions to large moduli* I y II) los lemas [27, L. 8.10], [27, Prop. 14.4], [28, L. 6.10] y [27, L. 19.2]. Declara que sus pruebas son uniformes en a sin rehacerlas. Además:
  - el Teorema 1.8 (sumas de Kloosterman) depende de la uniformidad con factor a^θ de Assing–Blomer–Li (2021);
  - la nota 4 aclara que θ debe ser el exponente hacia Ramanujan–Petersson. La cota 7/32 de Kim–Sarnak sigue valiendo.

### (iii) Desigualdad de Chen [T]

- **Reducción.** Para el peso w_N(n) = Σ_{d|(n,P(z))} λ⁻_d − ½·Σ_{z≤q<y, q|n} Σ_{d|(n/q,P(z))} λ⁺_d^{(q)}:
  - si n es z-áspero, w_N = W₀;
  - si no, w_N ≤ 0.
  - Además, r_z·P_c es la indicatriz de q₁q₂q₃ con z ≤ q₁ < y ≤ q₂ ≤ q₃.
  - Por tanto (iii) se sigue de Σ_p w_N(N−p) − #{p : N − p = q₁q₂q₃ así} ≥ (m₀ − o(1))XV.
- **Cota inferior de Σ w_N:** 0,149833·XV.
  - Buchstab con semilla del lema fundamental y fibras a nivel (1+t)/2 − ξ da LM₀ = 0,9977335.
  - Las fibras de conmutación z ≤ q < N^{0,2545} a nivel ϑ₁(t) − ξ, y BV en el resto hasta y, restan Q₀ = 0,8478959.
  - Las pérdidas suman < 3,04·10⁻⁶.
- **Cota superior de los triples.** Conmutación de Chen: ≤ U₃·αe^γc₃·XV, con αe^γc₃ = 0,04152937. Aquí U₃ < 3,543294 usa nivel (1+t)/2 − 10⁻⁴ en las fibras inferiores de la cola conmutada para t ∈ [1/9, 9/50]. Esta transferencia es aparte: commit ccf349c.
- **Reproducción independiente (2026-12-21).**
  - [N] a 30 dígitos: LM₀ = 0,997733488, Q₀ = 0,847895905, αe^γc₃ = 0,0415293722 y Δ = 0,4735 (para U₃ = 4 − Δ + pérdidas). Con la receta de 0fe600d sale m₀ = 0,0026825 ≥ 0,0026817.
  - [T] encierres propios: m₀ ≥ 0,0026787.
  - c₃ admite forma cerrada con Li₂.
- **La variante mínima prescinde de ccf349c.** Con U₃ = 4 (Chen clásico con BV), m₀ ≥ −0,016288012. Sin ningún nivel de Lichtman en la cadena de Chen, m₀ = −0,0842 y el certificado no da nada: el umbral es m₀ > −0,0661.

### (iv) Liouville [H]

- Es una afirmación de paridad sobre la sucesión desplazada {N − p}: en N individual, λ(N − p) no se correlaciona positivamente con r_z·Ψ más allá de K·XV.
- **No conozco ningún resultado que dé ninguna cota no trivial de este tipo para N individual.**
- Promediada sobre N, sí es accesible. Davenport extendido a λ más Parseval da el conjunto excepcional habitual, pero no aporta nada para un N concreto.

## 5. Relación con la literatura (búsqueda breve; puede no ser exhaustiva)

- **Bombieri, criba asintótica (1976), y Friedlander–Iwaniec (*Opera de Cribro*, 2010).** Es el marco general: la paridad cae si se añade información sobre μ o λ, de tipo bilineal o de cancelación, a la información de tipo I.
- **Murty–Vatwani, *Twin primes and the parity problem*, J. Number Theory 180 (2017).** Primos gemelos a partir de Elliott–Halberstam más equidistribución de μ en primos desplazados. Lo conozco de segunda mano: no pude leer el texto.
- **Huang–Li, arXiv:2005.03811 (v2, 2022).** Goldbach para N grande se sigue de EH(N^θ) y de una variante de EH torcida por μ(N − n), a nivel N^{1−θ}. Por BV basta la torcida a nivel > 1/2. También: bajo EH, la asintótica de Goldbach equivale a Σ_{n<N} Λ(n)μ(N−n) = o(N).
- **Gou–Wang–Xu, arXiv:2611.18825 (2026), según nuestra lectura.** Goldbach se seguiría de GRH más una conjetura sobre cocientes. GRH sola no basta.
- **Diferencias de T1′:**
  1. no supone EH ni GRH; las entradas de distribución son BV, Lichtman (preprint) y Chen;
  2. la hipótesis de paridad es **una sola desigualdad, unilateral y de proporción fija** (K·XV), no una cancelación o(N) ni una equidistribución en progresiones;
  3. la tolerancia es explícita y está certificada en aritmética exacta.
- **Lo que no sé:** si ya existe una reducción de este tipo con tolerancia explícita, o si la cantidad (iv) es en algún sentido equivalente, o más difícil, que las hipótesis de Huang–Li.

## 6. Qué **no** se afirma

- No se afirma Goldbach, ni (iv), ni ningún avance sobre la paridad.
- (ii) depende de un preprint no arbitrado y de su uniformidad interna, §4(ii).
- (iii) depende de documentos del proyecto revisados solo por agentes de IA.
- Las cifras del modelo ν_c son [N] y no implican necesidad.

## 7. Preguntas concretas para el revisor

1. **(ii)** ¿Es correcta la transferencia uniforme en a = N de 0fe600d/75c119c a partir de las Prop. 3.2, 5.2 y 6.1 y el Lema 3.4 de Lichtman? ¿Tiene huecos el paso de x a N (descarte de n ≤ N/(log N)^C) o la separación del corte del producto?
2. **(ii)** ¿Son realmente uniformes en a los lemas de Maynard I/II citados? ¿Hay versión arbitrada del preprint, o del enunciado uniforme?
3. **Certificado.** ¿Es válido el paso «minorante puntual en las clases ⇒ cota de G(N)», incluidos el conjunto excepcional y los no libres de cuadrados?
4. **(iii)** ¿Es correcta la cadena de Chen (E.1 y 0fe600d), al menos en su versión mínima con U₃ = 4?
5. **Novedad.** ¿Hay en la literatura una reducción de Goldbach, para N individual, a una sola desigualdad unilateral de Liouville de proporción fija, usando solo niveles demostrados? ¿Cómo se compara con Bombieri, Murty–Vatwani y Huang–Li?
6. **(iv)** ¿Conoce algún enfoque que dé, para N individual, una cota no trivial de una correlación de λ con primos desplazados con un peso de criba? ¿O un argumento de que (iv) es tan difícil como el propio problema binario?

## 8. Reproducir

- **Requisitos:** Python 3 con numpy, scipy y mpmath. En esta máquina: `uv run --system-certs --no-project --with numpy --with scipy --with mpmath python -I -u <script>`.
- **Certificado de T1′:**
  - script `numerico/certificado_T1prima_claude_code.py` (sha256 5c3f156e…; ≈ 10 s), con la dependencia `numerico/d1_blanco_paridad_minimo_claude_code.py` (9faf60e1…), cuyo hash comprueba;
  - salida `numerico/resultados/20261220_certificado_T1prima_claude_code.txt` (98a27e9d…);
  - multiplicadores y Ψ en `numerico/resultados/20261220_certificado_T1prima_multiplicadores.json` (0becd541…).
- **m₀ y uniformidad:**
  - script `numerico/m0_uniformidad_lichtman_claude_code.py` (1a582ca9…; ≈ 5 s);
  - salida `numerico/resultados/20261221_m0_uniformidad_lichtman_claude_code.txt` (144436d2…).
- **Notas:**
  - `notas/2026-12-21_CLAUDE_uniformidad_Lichtman_y_m0.md`;
  - `notas/2026-12-20_CLAUDE_tareas_1a4_T1prima_Lichtman_cola_GZ.md`;
  - `investigacion-goldbach-liouville-claude-code.md`: Prop. E.1, Teorema E′.
- **Documentos de LUMINA/Codex,** repositorio `I24D/Lumina-La-Conjetura-De-Goldbach`, rama `revision/loc-efectivo-2026-12-10`, carpeta `matematicas/loc_paridad_2026-12-12/`:
  - `LOC_Eprima_parte_primos_uniforme.md` (0fe600d);
  - `LOC_Eprima_transferencia_fibras_inferiores.md` (ccf349c);
  - `LOC_auditoria_lema_B_Lichtman.md` (75c119c);
  - `LOC_Eprima_banda_cola.md`.
- **Material de Claude Code:** rama `claude-code/investigacion-2026-12-12-20`.
