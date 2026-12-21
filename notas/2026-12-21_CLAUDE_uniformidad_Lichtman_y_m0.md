# Uniformidad de Lichtman en a = N y constante m₀ de Chen: comprobación línea a línea y reproducción independiente

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-21. **Encargo:** Dal: «Desarrolla 1) la uniformidad de Lichtman, 2) la constante m₀ de Chen y 3) el expediente para un experto». El expediente va en nota aparte.
**Estado:** etiquetas en cada punto. **No se demuestra Goldbach. La paridad sigue abierta.**

**Archivos** (sha256 en ESTADO 48):
- pre-registro: `notas/PREREG_20261221_m0_y_uniformidad_lichtman_claude_code.md`, escrito antes de ejecutar;
- `numerico/m0_uniformidad_lichtman_claude_code.py` → `numerico/resultados/20261221_m0_uniformidad_lichtman_claude_code.txt` (≈ 5 s, 2¹⁴ paneles).

**Fuentes leídas:**
- Lichtman, arXiv:2309.08522, la única versión (v1, 30-08-2023). Texto extraído del PDF; sha256 del PDF 665693af46aee2d743e0a1f61c6e35464dc8113e3083b9f3546bfa7de98c55b5. El PDF no se guarda en el proyecto.
- Del repositorio, rama `revision/loc-efectivo-2026-12-10`, todos de LUMINA:
  - 0fe600d (`LOC_Eprima_parte_primos_uniforme.md`, resultado de Codex);
  - ccf349c (`LOC_Eprima_transferencia_fibras_inferiores.md`);
  - 75c119c (`LOC_auditoria_lema_B_Lichtman.md`);
  - `LOC_Eprima_banda_cola.md`.

---

## 1. Uniformidad de Lichtman en el residuo a = N

### 1.1 Qué dice el artículo, comprobado en el texto del PDF

| Enunciado (v1) | Residuo | Lectura |
|---|---|---|
| Teor. 1.7, (1.7) | sup sobre 0 < \|a\| < x^{1+ε}, nivel (5 − θ)/8 − ε | uniforme; pesos triplemente bien factorizables |
| Prop. 3.1 | sup sobre 0 < \|a\| < x^α, nivel mín((5−4θ)/(8−6θ), (5−αθ)/8) − 50ε | uniforme |
| Prop. 3.2 | sup sobre a ≠ 0 | uniforme (cota de Weil + lema fundamental; el autor señala que la cota de Weil admite el supremo en el residuo) |
| Lema 3.4 | residuo b cualquiera; error O_A(t/(q(log x)^A)) | la constante no depende de b |
| Lema 5.1, Prop. 5.2 | sup sobre 0 < \|a\| < x^{1+ε}; condición a^θ·N·Q₁Q₂⁵Q₃² < x^{2−15ε}; coeficientes con (q_i, a) = 1 | uniforme |
| Prop. 6.1 y (6.2)–(6.3) | no interviene a; el tamaño del residuo entra como x^{αθ} | combinatoria pura |
| Prop. 6.6, (6.12) | «≪_{a,A,ε}» | **literalmente con a fijo** |
| §2 (fin) y §7.3 | el autor obtiene G(a) ≲ 3,40·Π_a(a) con residuo a = x, es decir α = 1; ϑ₁(t) = (1+t)/2 si t ≤ 25/128, 1 − (θ+3t)/2 si no | el autor aplica a = x |

- **La ec. (6.12) es más débil de lo que el propio Teorema 1.2 necesita.** Su prueba se remite a Lichtman 2021, Prop. 5.4, que es de residuo fijo (a = −2), «con un nivel actualizado».
- **El proyecto no usa (6.12).** Usa la transferencia directa de 0fe600d: pesos por cajas de Iwaniec, factorización de la Prop. 6.1 y estimación de la Prop. 5.2, con la Prop. 3.2 y el Lema 3.4 en los casos de factor largo. Todos estos enunciados llevan el supremo en a.

### 1.2 Contabilidad de 0fe600d, rehecha en fracciones exactas (parte U del script)

- **U1:** μ₁ = 25/128, ϑ₁(μ₁) = 153/256 y t* = 57/224. Además T = 5089/20000 = t* − 1/70000 y L₁(T) − 2T = 1/20000. **[T]**
- **U2:** la rama media de (6.2), (1 − (3/2 − 2θ)t)/(1 + θ), no es activa en [α, 1/2]. Allí ϑ₁ coincide con la envolvente de dos ramas de 0fe600d. **[T]**
- **U3:** al llevar (6.3) a la Prop. 5.2 con ε₅.₂ = δ/100, N₅.₂ ≤ A·x^δ, Q₃ ≤ c·x^{δ/100} y |N|^θ ≤ x^θ·x^{δ/10}, las expresiones quedan así **[T]**:
  - N²Q₂Q₃² ≤ x^{1−0,98δ} < x^{1−8ε};
  - a^θ·N·Q₁Q₂⁵Q₃² ≤ x^{2−1,88δ} < x^{2−15ε};
  - (NQ₃/Q₂)^{2θ}·N·Q₁Q₂⁵Q₃² ≤ x^{2−0,538125δ} < x^{2−15ε}. 0fe600d escribe «0,53δ», una errata menor sin efecto. La potencia de Q₂ es 5 − 2θ > 0, así que basta acotar por Q₂ ≤ b.
  - Q₁ ≤ A = N₅.₂·x^{−δ} < N₅.₂·x^{−ε}, y A ∈ [x^δ, x^{1/3−3δ/4}] ⊂ [x^δ, x^{1/3−δ/2}], que es el rango de la Prop. 6.1.
- **U4:** en T1′, los niveles de A0–A5 son mín(ϑ₁(lo), ϑ₁(hi)) − 10⁻⁶. Cumplen nivel ≤ mín L₁ − 10⁻⁷ (el ξ de 0fe600d), 2·hi < nivel y hi ≤ 47/200 < T. Por tanto están **dentro** de lo que 0fe600d transfiere: fibras z ≤ p < N^T con corte interior Z = z. El tipo A6 no cumple la barrera y queda en BV. **[T]**
- **U5:** en α = 1, la Prop. 3.1 da mín(66/107, 153/256) = 153/256. **[T]**

### 1.3 Lo que queda como afirmación del autor [L]

- **Lemas tomados de Maynard I/II** que Lichtman declara uniformes en a sin rehacer la prueba:
  - Lema 4.2 = [27, Lema 8.10];
  - Lema 4.5 = [27, Prop. 14.4]; el autor dice que es uniforme incluso más de lo necesario;
  - Lema 4.7 = [28, Lema 6.10]; según el autor solo usa Cauchy–Schwarz, un mayorante suave y la cota de Weil;
  - [27, Lema 19.2]; según el autor es totalmente uniforme (partición suave de la unidad y lema fundamental).
- **Sí probados en el artículo:**
  - el lema que sigue a [27, Lema 14.5]: da la modificación de Bézout;
  - el Lema 4.6, que impone |a| < x^{1+ε}.
- **Teorema 1.8:** la suma quintilineal de Kloosterman es uniforme en a con factor a^θ, siguiendo a Assing–Blomer–Li (Adv. Math. 393, 2021).
- **Nota 4:** con |a| < x^{1+ε}, θ es el exponente hacia Ramanujan–Petersson, más general que el de Selberg. La cota θ ≤ 7/32 de Kim–Sarnak sigue valiendo.
- **El artículo es un preprint.** Solo hay una versión en arXiv (2023) y no encontré referencia de revista.

### 1.4 Estado nuevo de la entrada (ii) de T1′

- **Antes (ESTADO 47):** [L, afirmado por el autor y necesario para su Teor. 1.2].
- **Ahora:** **[T dados los enunciados uniformes de Lichtman v1 (Prop. 3.2, Prop. 5.2, Prop. 6.1 y Lema 3.4) y la transferencia de 0fe600d, con la reparación de escala de 75c119c].** La contabilidad está comprobada aquí. Quedan como [L] los puntos de §1.3, y la fuente es un preprint no arbitrado.
- **Corrección propia.** En ESTADO 47 traté (ii) como apoyada solo en la afirmación del autor. Omití que 0fe600d (LUMINA/Codex, 13-12-2026) ya contenía la transferencia uniforme con a = N para estos mismos pesos. Queda corregido.

## 2. La constante m₀ de Chen

### 2.1 Normalización: es la misma [T]

- En 0fe600d, X = |𝒜| = #{ℓ < N primo, ℓ ∤ N} y V_N(z) = Π_{p<z}(1 − 1_{p∤N}/(p−1)). En T1′, X = π(N) y V = Π_{q<z, q∤N}(1 − 1/(q−1)).
  - La diferencia en X es O(log N), que va al o(1).
  - Las V coinciden, porque 2 | N.
- **El aviso de ESTADO 47 queda cerrado.** El factor S₁^g(1 + 10⁻³) pertenecía a las filas de criba de T2. 0fe600d calcula LM, Q y c₃ directamente con f, F y la función de Dickman, en unidades XV_N(z).

### 2.2 La fila de Chen de T1′ es la desigualdad de 0fe600d [T]

- **Pesos.** Para el peso de E.1, w_N(n) = Σ_{d|(n,P(z))} λ⁻_d − ½·Σ_{z≤q<y, q|n} Σ_{d|(n/q,P(z))} λ⁺_d^{(q)}:
  - si n es z-áspero, w_N(n) = 1 − ½ρ₁(n) = W₀(n);
  - si no, Σλ⁻ ≤ 0 y Σλ⁺ ≥ 0, así que w_N(n) ≤ 0.
  - Por tanto **w_N ≤ r_z·W₀ en cada n**.
- **Términos de tres primos.** r_z·P_c = 1_{Ω=3, ρ₁=1} es exactamente la indicatriz de 𝒫 = {q₁q₂q₃ : z ≤ q₁ < y ≤ q₂ ≤ q₃}.
- **Conclusión:** Σ_p r_z(W₀ − P_c)(N−p) ≥ Σ_p w_N(N−p) − c₃^𝒫 ≥ (m₀ − o(1))·XV.

### 2.3 Reproducción independiente (partes N y T del script)

| magnitud | 0fe600d / LUMINA | [N], 30 dígitos | [T] propio (iv, 2¹⁴ paneles) |
|---|---|---|---|
| LM₀ | (0,99773305; 0,99773393) | 0,997733488348 | [0,997731750; 0,997735227] |
| Q₀ | (0,84789507; 0,84789674) | 0,847895905456 | [0,847892578; 0,847899233] |
| αe^γc₃ | < 0,04152958 | 0,0415293722078 | 0,0415293722078 (forma cerrada con Li₂, anchura 10⁻²⁴) |
| Δ (banda [1/9, 9/50]) | (0,46; 0,49) | 0,473521650 | [0,473431; 0,473612] |
| pérdida, Buchstab | ≤ 4·10⁻⁷ | 5,4·10⁻⁹ | — |
| pérdida, switching | ≤ 3,7·10⁻⁷ | 3,627·10⁻⁷ | — |
| pérdida, BV en [T, t*] | ≤ 2,25·10⁻⁶ | 2,2457·10⁻⁶ | — |
| **m₀** | **0,0026817** | **0,0026825** (receta de 0fe600d) | **≥ 0,0026787** |

- **Pre-registro:** M1–M6 se cumplen. La cota rigurosa propia es algo más débil por la anchura de las sumas de extremos, como estaba previsto.
- **c₃ en forma cerrada [T, nuevo].** Con A = 1 − η:
  - c₃ = [log A·log t − Li₂(t/A)]_α^{1−2η} + [½log²w + Li₂(η/w)]_{1−(1−2η)}^{1−α} − log η·[log(t/(1−t))]_α^{1−2η};
  - coincide con la cuadratura a 10⁻²⁰.
- **Mejora disponible [T, misma cadena].** 0fe600d usó Δ > 0,46. Con el Δ real (≥ 0,47343) queda U₃ < 3,52986 y **m₀ ≥ 0,0032365**, un 21 % más.

### 2.4 Sensibilidad de T1′ a m₀ [T]

- El certificado es lineal en m₀: **C(m₀) = 0,0132131284 + y_Chen·m₀**, con y_Chen = 7809961/39062500 ≈ 0,19994.
- Además K*(m₀) = C(m₀)/y_par, con y_par = 101559961/156250000 ≈ 0,64998375. Los K* van redondeados hacia abajo (corregido el 21-12: antes se redondeaban al más cercano, y varios quedaban hasta 10⁻⁸ por encima; lo detectó LUMINA). La tolerancia c se lee en el modelo ν_c [N].

| m₀ | C(m₀) | K* | c tolerado [N] |
|---|---|---|---|
| 0,0026817 (certificado de T1′) | 0,0137492941 | 0,021153289 | 0,0712 |
| ≥ 0,0026787 (cota propia) | 0,0137486947 | 0,021152366 | 0,0712 |
| 0,00265 (margen conservador de LUMINA) | 0,0137429562 | 0,021143538 | 0,0711 |
| ≥ 0,0032365 (Δ real) | 0,0138602238 | 0,021323954 | 0,0717 |
| 0 | 0,0132131284 | 0,020328398 | 0,0686 |
| **≥ −0,016288012 (sin la cola triple de Lichtman, U₃ = 4)** | **0,0099565847** | **0,015318205** | **0,0527** |
| −0,08419 (sin Lichtman en Chen; solo BV) | −0,0036 | — | **no da nada** |

- **Umbral:** C(m₀) > 0 ⇔ m₀ > −0,066087.
- **Variante mínima de T1′ [T, nueva].** Sin la transferencia de la cola triple (ccf349c, Lema E.4(ii)), Chen clásico con U₃ = 4 basta. El certificado sigue dando G(N) > 0 si K < 0,015318205, con tolerancia c ≤ 0,053. **Lichtman solo entra entonces por la sucesión de primos {N − p}:**
  - en las fibras de las filas (ii);
  - en la parte de primos de 0fe600d, con las fibras de Buchstab y de switching.
- Sin ningún nivel de Lichtman en la cadena de Chen, m₀^BV = −0,0842 < −0,0661 y el certificado no sirve.

## 3. Qué queda

- La paridad, en la forma de la desigualdad (iv) de T1′ para cada N. **Sigue abierta. No se demuestra Goldbach.**
- La lectura independiente, por especialistas, de los puntos [L] de §1.3 y de la transferencia de 0fe600d. Va al expediente.
- Quizá reoptimizar el LP de T1′ con m₀ = −0,0163 (variante mínima): K* solo puede mejorar. No hecho.
