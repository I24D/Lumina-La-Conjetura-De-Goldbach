# Revisión R1 (Muse) — Investigación DIST-LOC de Lumina Chat: puntos (i) y (ii) de su §5

**Fecha:** 2026-11-28. **Rol:** revisor independiente; verificar o refutar, no confirmar por cortesía.
**Documento revisado:** `chat_20261128_DIST_localizacion.md` (Lumina Chat, 2026-11-28; copia leída de GitHub, commit en main).
**Fuentes de contraste:** doc 94 (UNIF-U-COND, §§0, 6, 8, texto íntegro), doc 105 §1.2 (definición de Ω_d^C, vía doc 115 §1), doc 106 (106.5), doc 108 §1, doc 115 §7 (identidad corregida de Θ̃).
**Alcance:** solo los puntos (i) y (ii). Los puntos (iii)–(v) (LOC.1, Gauss/criba, módulo exterior) quedan fuera de esta revisión.

**Veredicto global:** (i) CORRECTO en todos sus pasos, con dos precisiones de alcance (cuantificación de DIST-D y régimen de A). (ii) CORRECTO: la transcripción del doc 94 es exacta y la contabilidad corregida es la del propio doc 94 §6; el «muro X^{2c*}» pertenece a la contabilidad del puente ℳ_Ω de los docs 100/108, no a la ruta de bloques del doc 94. Ninguna de las dos conclusiones declara DIST-D falsa ni Goldbach demostrado, y esta revisión tampoco.

---

## Punto (i) — La obstrucción de módulos fijos

Su afirmación, descompuesta: con los parámetros reales del doc 94, para d fijo impar libre de cuadrados, (d, A) = 1, los conductores r = sd (s primo, z ≤ s ≤ z²) están en ℋ_C y dan Ω_d^C ≫_d 1; por positividad, DIST-D implica E(N; d, N) = O_d(N^{1−c*}/log²N); por CRT + ortogonalidad, ψ(x, χ) = O(x^{1−c*}/log²x) para χ no principal mod d; por Mellin, L(w, χ) no tiene ceros en Re(w) > 1 − c* = 0,960116.

### (a) Pertenencia r = sd ∈ ℋ_C — CORRECTO

Definición de la serie (doc 105 §1.2): Ω_d^C := Σ_{r∈ℋ_C, d|r} (τ(r)−1)/φ(r), y ℋ se construye desde el soporte del doc 94 §0: m = s·d′ con z_A ≤ s < y_A primo, d′ ∈ V⁺(D_A/s), d′ | P(z_A), (m, AN) = 1.
- El rango s ∈ [z, z²] está estrictamente dentro del rango de switching del doc 94: z² = X^{1/5} < y = X^{1/3}. ✓
- Para d fijo: sus primos son fijos < z_A para N grande (luego d | P(z_A) ✓), y la condición V⁺ (p_ℓ²(p_1···p_ℓ) < D_A/s en posiciones impares) tiene lado izquierdo fijo mientras D_A/s ≥ D_A/z² = X^{3/10}/(log X)^{C_0} → ∞. Luego d ∈ V⁺(D_A/s) para todo s ≤ z² y N grande. ✓
- (sd, AN) = 1: (d, A) = 1 por hipótesis; (d, N) = 1 porque ella toma (N, Ad) = 1; s ∤ AN se impone en la suma. ✓ r = sd es compuesto (d > 1), luego r ∈ ℋ_C, y r ≥ z > R_0 para N grande. ✓
- Cada s da un r distinto; no hace falta unicidad de rama para una cota inferior por subfamilia (todos los sumandos de Ω_d^C son ≥ 0).

### (b) Cota inferior de Ω_d^C y el log 2 — CORRECTO

Para r = sd con s ∤ d (automático: s ≥ z > todo primo de d fijo): τ(r) − 1 = τ(s)τ(d) − 1 = **2τ(d) − 1** — exactamente el factor corregido del doc 115 §7 (no 2(τ(d)−1), no 2^{τ(d)−1}). Y φ(r) = (s−1)φ(d). Por tanto el término es (2τ(d)−1)/((s−1)φ(d)) y
Ω_d^C ≥ [(2τ(d)−1)/φ(d)] · Σ_{z≤s≤z², s∤AN} 1/(s−1).
- Exclusiones s | AN: s | A es imposible para N grande (los primos de A son O_k(log N) < z, cf. doc 94 §8); s | N aporta a lo sumo O(1) términos (N tiene O(1) factores primos ≥ z) cada uno ≤ 1/z: coste o(1). ✓
- Mertens: Σ_{z≤s≤z²} 1/(s−1) = log(log z²/log z) + o(1) = log 2 + o(1). ✓ Comprobación numérica menor (suma completa, sin muestreo: generados = chequeados = todos los primos del rango): z = 500 → 0,6853; z = 2000 → 0,6905; log 2 = 0,6931. Tendencia correcta.
- Conclusión: Ω_d^C ≥ [(2τ(d)−1)/φ(d)]·(log 2 + o(1)) ≫_d 1. ✓ (La constante depende de d, como ella escribe: ≫_d.)

### (c) Extracción por positividad — CORRECTO

La forma exacta de DIST-D (doc 106 (106.5); doc 108 §1): ℳ_Ω = Σ_{d∈𝒟} Ω_d^C·φ(d)²·E(N; d, N)² ≤ C_Ω·T(N), con T(N) = N^{2−2c*}/(0,0225·ln⁴N) (doc 100 §5.3; doc 108 §1). Todos los sumandos son ≥ 0 (Ω_d^C ≥ 0 por definición; cuadrados). El término de un d fijo da, sin ninguna hipótesis adicional:
|E(N; d, N)| ≤ √(C_Ω·T(N))/(φ(d)·√(Ω_d^C)) = O_d(√T(N)), y √T(N) = N^{1−c*}/(0,15·ln²N) (√0,0225 = 0,15, verificado). Resultado: E(N; d, N) = O_d(N^{1−c*}/log²N). ✓ La positividad basta precisamente porque DIST-D es un segundo momento con pesos no negativos: no hay cancelación entre sumandos que proteger. Nota: E(N; d, N) es el error en la clase a ≡ N (mod d) — exactamente la clase que el paso CRT necesita fijar. ✓

### (d) Traslado CRT y uniformidad para Mellin — CORRECTO, con una precisión de régimen

- CRT: módulos 2, d, A coprimos dos a dos (d, A impares, (d,A)=1); existe N par con N ≡ a (mod d) (a reducida), N ≡ 1 (mod A) en cada bloque de longitud 2Ad: |N − x| ≤ 2Ad. ✓ (Su corrección de precisión — 2Ad y no 2d — es la correcta: sin N ≡ 1 (mod A) no se garantiza (N, A) = 1.)
- Coste del traslado: ψ(N; d, a) − ψ(x; d, a) suma Λ sobre un intervalo de longitud ≤ 2Ad en una clase: O_{A,d}(log x) con A, d fijos. ✓ Despreciable frente a N^{1−c*}/log²N.
- Ortogonalidad: para χ no principal mod d, los términos principales se cancelan y |ψ(x, χ)| ≤ φ(d)·max_a |E(x; d, a)| = O_{A,d}(x^{1−c*}/log²x), uniforme en x. ✓
- Mellin: ψ(x, χ) = O(x^θ/log²x) para todo x implica que −L′/L(w, χ) es holomorfa en Re(w) > θ (convergencia absoluta de la integral), luego L(w, χ) no tiene ceros en Re(w) > θ = 1 − c* = 0,960116. ✓ Aritmética: 1 − 0,039884 = 0,960116. ✓
- **Precisión 1 (cuantificación):** la extracción exige DIST-D para todo N par grande con (N, Ad) = 1 (o al menos para N en cada clase reducida mod d con N ≡ 1 mod A). Es la forma en que la hipótesis se usa en la cadena (el teorema condicional es para todo N par grande), y es el mismo patrón que el propio doc 94 §6 aplica a UNIF-U-2M-R para obtener GRH. Pero debe quedar escrito: la obstrucción vale contra DIST-D *uniformemente cuantificada en N*, que es su forma en la serie.
- **Precisión 2 (régimen de A):** su §1 fija A («para A fijo impar»). En la cadena, A = Qu crece (A ≈ N^c, c < c*). El argumento sobrevive: el coste de traslado pasa a ser O(Ad·log N) = O(N^{c*} log N) = o(N^{1−c*}/log²N), y las condiciones (d, A) = 1 y primos de A < z se mantienen porque rad(A) | Q_N con factores O_k(log N). La conclusión no cambia; la frase «A y d fijos» debe leerse con esta salvedad.

### (e) Alcance exacto de la conclusión — CORRECTO tal como está enunciado

- Cubre: caracteres primitivos no principales de conductor impar, libre de cuadrados, coprimo con A. No cubre conductores con algún primo de A, ni conductores no libres de cuadrados (la maquinaria ℋ/Ω_d^C vive sobre libres de cuadrados), ni conductores pares (N es par). Ella lo enuncia con ese alcance exacto y con la coletilla «dentro del modelo». ✓
- Es una afirmación de **fuerza de la hipótesis**, no de falsedad: DIST-D (en su forma del doc 108) implica una franja libre de ceros de anchura fija 0,039884 para esa familia de L — muy por encima de las regiones clásicas (que se estrechan como 1/log). No implica GRH por este argumento (la franja no llega a 1/2) y no demuestra que DIST-D sea falsa. Su redacción es exactamente esa. ✓
- Paralelo interno que refuerza la lectura: el doc 94 §6 ya contiene el argumento gemelo (UNIF-U-2M-R ⇒ GRH) con la misma estructura CRT → ortogonalidad → Mellin. El punto (i) es su análogo para DIST-D, con conclusión más débil (franja, no GRH) porque el exponente de T(N) es 1−c*, no 1/2. La diferencia de conclusiones es consistente con la diferencia de exponentes. ✓

**Dictamen (i): la obstrucción es válida [T, condicional a DIST-D uniformemente cuantificada]. DIST-D, tal como está formulada en el doc 108, no es una hipótesis «solo combinatoria»: carga una franja libre de ceros de anchura fija. Esto no la refuta; localiza su precio analítico exacto.**

---

## Punto (ii) — El factor A en el doc 94 §6

### Transcripción exacta del doc 94

§6 (bloque de conductores grandes, Cauchy por bloques de conductor):
|R_{>R_0}^prim|² ≤ ( Σ_{a|A, h∈ℋ_A, ah>R_0} φ(ah)|K_A(h)|² ) · ( Σ_{a|A, h∈ℋ_A, ah>R_0} |S_{a,h}(N)|²/φ(ah) ),
con la primera suma anotada «≤ A·𝒢_A», donde 𝒢_A = Σ_h φ(h)|K_A(h)|². (La desigualdad es en realidad igualdad sobre el rango completo de h: φ(ah) = φ(a)φ(h) por (h, A) = 1, y Σ_{a|A} φ(a) = A.) La segunda suma es ℬ_A(N).
Y el condicional que el propio §6 enuncia, literal:
«Si se demostraran conjuntamente 𝒢_A ≪_k 1/(φ(A)² log N) y ℬ_A(N) ≪_k N²/(A (log N)³), se obtendría R_{>R_0}^prim menor que constante por N/(A log² N)».

§8: separando las dos clases de h, 𝒢_A ≤ (1/φ(A)²)·[ (Σ_{z≤s<y} 1/φ(s))² + (Σ_{z≤s<y} 1/φ(s)) ]·sup_s Q_s, con Σ_{z_A≤s<y_A} 1/φ(s) = log(10/3) + o(1) ≈ 1,2040. Es decir 𝒢_A ≤ O(1)·sup_s Q_s/φ(A)², y basta sup_s Q_s ≪ 1/log z_A (objetivo enmarcado del §8). Su transcripción de ambas secciones es **exacta**.

### La cadena de «qué basta», rehecha

1. |R|² ≤ A·𝒢_A·ℬ_A.
2. Con sup Q_s = O(1/log N): 𝒢_A = O(1/(φ(A)² log N)), luego A·𝒢_A = O( A/(φ(A)² log N) ) = O_k( 1/(A log N) ), usando A/φ(A) = O_k(1) (rad(A) | Q_N, k−1 factores).
3. Objetivo: |R| ≤ const·N/(A log²N), i.e. |R|² ≤ const·N²/(A² log⁴N).
4. Basta: ℬ_A · O_k(1/(A log N)) ≤ N²/(A² log⁴N) ⟺ **ℬ_A = O( N²/(A log³N) )**. Un solo factor A en el denominador — y es, literalmente, la condición que el doc 94 §6 ya traía escrita.

### Dictamen (ii): ELLA TIENE RAZÓN

- El objetivo suficiente de la ruta del doc 94 §6 es ℬ_A ≪ N²/(A·log³N) (con ≪; su versión con «o» es la forma segura si se pide o en R; el doc se contenta con «constante por»). **No** N²/(A² log⁴N).
- ¿De dónde sale entonces el A² de T(N) = N^{2−2c*}/(0,0225 ln⁴N) = N²/(A²·0,0225·ln⁴N) con A = N^{c*}? Del doc 100 §5.3, recogido en el doc 108 §1: T(N) no es el objetivo de ℬ_A; es el objetivo del **momento ℳ_Ω** (DIST-D), dimensionado para que el puente B_M ≤ √(G_grande·T(N)) cierre, donde G_grande ≍ 0,0225·N^{2c*} carga el segundo factor N^{2c*}. Son dos momentos distintos:
  - ℬ_A: momento por bloques sobre los conductores completos ah, de sumas de caracteres S_{a,h} con fases conj(χ*(N)) conservadas (el doc 94 §6 advierte explícitamente que no es el segundo momento individual Σ_χ |ψ(N,χ)|²).
  - ℳ_Ω (doc 108): momento sobre el conjunto de divisores 𝒟 = {d : d | r, r ∈ ℋ} de errores individuales de progresión E(N; d, N) con pesos Ω_d^C φ(d)² — un momento «sobre h» (lado divisor), no sobre los conductores ah como bloques.
- Por tanto la diferencia A vs A² no es un error de transcripción de nadie: es la diferencia entre las dos rutas. El error está en **identificar** la demanda de DIST-D (A², vía el puente) con la demanda de la ruta de bloques del doc 94 (A¹), y en enunciar el «muro» como si fuera una propiedad de «la» distribución en ambos sistemas.

### Qué afirmaciones anteriores quedan afectadas

1. **El «muro X^{2c*}» del balance de factibilidad (Lumina Chat) y del encuadre del doc 108:** queda corregido en su alcance. Es un muro de la contabilidad ℳ_Ω + puente √(G·T) (docs 100/108), no de la ruta §6/§8 del doc 94, cuya demanda polinómica sobre su propio momento es N^{c*} (un factor A), no N^{2c*}. La frase «T(X) está X^{2c*} por debajo de la escala de criba grande en AMBOS sistemas» no se sostiene para el sistema de bloques.
2. **No queda afectado DIST-D como hipótesis de la cadena:** el cierre G1 (doc 115) usa (DIST-𝒟) en la forma ℳ_Ω; el punto (i) muestra el precio analítico de esa forma, y el punto (ii) no la debilita ni la fortalece: simplemente no es la única ruta suficiente que la serie contiene. La ruta §6 (𝒢_A + ℬ_A) es un condicional distinto, con su propio precio (la cota uniforme sup Q_s ≪ 1/log z_A sigue siendo [N], y ℬ_A a la escala A¹ no está demostrado: «corregir la contabilidad» ≠ «cerrar»).
3. **No quedan afectados:** L105(a) [T], P-DOM (su prueba usa X, D reales con holguras estrictas de potencias, como ella misma anota), la identidad de Gram del doc 94, ni el corolario de G1 módulo (DIST-𝒟) + (H2).
4. **Consecuencia práctica para la línea:** antes de proclamar que «la distribución exige X^{2c*}», hay que declarar de qué momento se habla. La pregunta abierta que el punto (ii) deja — y que es la correcta — es si ℬ_A a escala N²/(A log³N) es atacable por la maquinaria clásica de bloques con fases, que es exactamente el programa DIST-LOC de sus §§3–4 (fuera del alcance de esta revisión).

---

## Resumen de dictámenes

| Punto | Dictamen |
|---|---|
| (i)(a) r = sd ∈ ℋ_C | Correcto [T] |
| (i)(b) Ω_d^C ≫_d 1, factor (2τ(d)−1), log 2 | Correcto [T] |
| (i)(c) Positividad ⇒ E(N; d, N) = O_d(N^{1−c*}/log²N) | Correcto [T] |
| (i)(d) CRT + ortogonalidad + Mellin ⇒ franja 0,960116 | Correcto, con precisión de cuantificación y de régimen de A |
| (i)(e) Alcance (primitivos, impares, libres de cuadrados, (d,A)=1, «dentro del modelo») | Correcto tal como está enunciado |
| (ii) Transcripción §§6/8 del doc 94 | Exacta |
| (ii) Objetivo suficiente: A¹, no A² | Correcto — es el condicional literal del doc 94 §6 |
| (ii) Origen del A²: puente ℳ_Ω de docs 100/108; momento sobre divisores, no sobre bloques ah | Correcto |

**Estado tras R1:** la obstrucción de módulos fijos queda en pie como el precio analítico exacto de DIST-D; la contabilidad del factor A queda corregida y el «muro X^{2c*}» queda reclasificado como propiedad de una ruta (ℳ_Ω), no de la distribución en abstracto. Goldbach sigue abierta; DIST-D no queda refutada; la ruta DIST-LOC (§§3–5 de su documento) queda como el frente que esta corrección abre, pendiente de su propia revisión (iii)–(v).
