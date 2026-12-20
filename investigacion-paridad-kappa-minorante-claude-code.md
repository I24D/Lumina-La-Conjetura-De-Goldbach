# Cuánta paridad hace falta: programa lineal de minorante, frontera nivel–paridad y dos teoremas condicionales

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de Dal (2026-12-13), tras 342af0a: concentrarse en la demostración. Tres tareas autorizadas:
  1. medir cuánta ruptura de paridad basta (κ\*);
  2. un teorema condicional limpio;
  3. una idea nueva propia, probada contra los testigos antes de proponerla.
- **Fecha:** 2026-12-13 (America/New_York). Ampliaciones del 2026-12-14: §7 y estado certificado de T2; §8 (primer blanco de LUMINA, 74e1148: revisión de fuentes y pruebas de colocación y empaquetado, exactas o en rejilla); **§9 (el lema de empaquetado de §8.4 es falso; dos correcciones a §8.4; la ruta de Maynard III muere en el lado de la criba).**
- **Método:**
  - programas lineales (LP) exactos sobre **medidas por clase**, no sobre familias de testigos;
  - las clases son vectores de conteos de factores primos por tipos de tamaño, con las masas del modelo g por convolución tipada y Richardson, como en 342af0a;
  - funciones f, F de la criba lineal por su ecuación diferencial con retardo;
  - duales extraídos y **comprobados clase a clase**.
- **No hay experimento empírico sobre primos.** Solo integrales del modelo, LP y enumeraciones deterministas de configuraciones (§8). No hace falta prerregistro.
- **Estado por resultado:**
  - **Herramienta (§1):** el LP de minorante es una herramienta de **suficiencia** [T]. Su dual es una desigualdad puntual válida en cada entero.
  - **Mapa κ\* (§2):** [N]. Por qué cada valor es una cota en un sentido o en el otro: §1.3.
  - **Teorema T1 (§3.1):** [T dados K1–K2 y la cadena de 0fe600d]. Es el criterio localizado de 323036d escrito como hipótesis de Chowla torcida. Lo nuevo es su **optimalidad** [N]: en los niveles demostrados ningún otro test lo mejora.
  - **Teorema T2 (§3.2):** [T dados EH(3/4) para primos con residuo fijo y H_λ(s)]. El lado izquierdo del certificado es exacto en las 1759 clases y la holgura de Buchstab está certificada (LUMINA). **Actualización 2026-12-14:** LUMINA certificó también los segundos miembros con aritmética entera dirigida (d0c6d8a), y lo reproduje con un port a Python. Las constantes certificadas son C₀ ≥ 0,0576828 y C_β ≤ 1,0282691, con umbral 0,0560.
  - **Idea nueva (§4):** propagación del sesgo de paridad entre N vecinos [H]. **Muere** por dos razones, con testigo explícito.
  - **Conmutación de Chen y canje nivel–paridad (§7, 2026-12-14):**
    - [N] el tope de conmutación no añade nada con los niveles demostrados;
    - [N dado HL(c)] la tabla m₀(c) y s₁(c);
    - corolario T1(c) [T dados HL(c), K1–K2 y 0fe600d; constantes [N]].
- **No se demuestra Goldbach.** Las dos hipótesis de T2 están abiertas. Para un N individual no conozco ningún resultado del tipo H_λ(s) con s < 1.

### Actualización: lado derecho de T2 certificado (LUMINA, d0c6d8a, 2026-12-14)

- **Qué hizo LUMINA.** Acotó los segundos miembros de T2 con enteros dirigidos y factor 10¹⁹ (`matematicas/loc_paridad_2026-12-12/LI_T2_RHS_certificado.md`):
  - f y F, por recurrencias dirigidas para sF y sf;
  - las masas S_m, por la masa armónica de cada monomio y la holgura de Buchstab;
  - las masas T_m, con ω_λ(u) = −ρ(u − 1)/u, siendo ρ la función de Dickman.
- **Resultado:** G(N)/XV ≥ 0,0576828693488126750 − 1,0282690199358896194·s − o(1), positivo para todo s fijo en [0; 0,0560]. El redondeo 0,0564 de mi nota **no** queda certificado.
- **Reproducción mía:**
  - Port literal a Python (enteros exactos) de su verificador JS: `numerico/rhs_t2_port_claude_code.py`. En esta máquina no hay Node.js.
  - Da los mismos dos enteros, C₀ = 576828693488126750·10⁻¹⁹ y C_β = 10282690199358896194·10⁻¹⁹; el cero está en s = 0,056097.
  - Comprobé aparte que ω_λ(u) = −ρ(u − 1)/u cumple (uω_λ)′ = −ω_λ(u − 1) con ω_λ = −1/u en [1, 2].
  - Comprobé los sentidos de redondeo: ρ decrece; f crece y F decrece en s = (3/4 − t_m)/α, evaluados en el extremo t_m de la caja.
- **Estado de T2:** [T dados EH(3/4) y H_λ(s)], con constantes certificadas. Las hipótesis siguen abiertas. **No se demuestra Goldbach.**

### Correcciones tras la auditoría de LUMINA (b75309e, 2026-12-14)

- **Aceptado:**
  - la holgura de Buchstab está certificada (< 1/4000 para u ≥ 5,3);
  - la enumeración exacta da 1759 clases y 32 tests;
  - los ceros del LP describen ese modelo y esa familia de restricciones, no una necesidad de Goldbach.
- **Errata 1 (T1):** G_w = G + O(y), no G. Los primos de [z, y) tienen W₀ = ½. Es o(XV) y no cambia el enunciado.
- **Errata 2 (§4.3):** un N excepcional no implica λ(N − p) = +1, porque un compuesto puede tener Ω impar. La igualdad que escribí vale solo para el testigo extremo. La suma de dos puntos conserva el factor λ(N − p) después de sumar en h. La idea sigue muriendo, ahora por el motivo correcto.
- **Nuevo:** lado izquierdo del certificado de T2 en aritmética exacta (§3.2). Los segundos miembros siguen siendo [N].

---

## 0. Resumen

1. **La pregunta bien planteada.** El testigo ν₀ = g(1+λ) cumple todo el tipo I, de modo que lo que falta es información de paridad en el N concreto. La forma natural es la **Chowla torcida en N − p**:
   - H_λ(s): |Σ_{p<N} r_z(N−p)·λ(N−p)·m(N−p) − T_m^g·XV| ≤ s·S_m^g·XV para cada test corto m;
   - s es el sesgo tolerado, normalizado de modo que ν₀ tiene s = 1 y el modelo s = 0;
   - κ\* = 1 − s\* es la fracción de cancelación de paridad que hace falta.
2. **La Chowla simple (m = 1) nunca basta,** ni exacta ni con tipo I ideal (min G = 0). Hace falta λ torcida por tests: por lo menos λ·1 y λ·ρ₁.
3. **Frontera nivel–paridad** [N], con nivel ϑ del tipo I para primos en progresiones de residuo fijo:

   | ϑ | 1/2 (BV) | 153/256 (0fe600d) | 0,62 | 0,66 | 0,70 | 3/4 | 0,80 | 1 |
   |---|---|---|---|---|---|---|---|---|
   | s\* | 0,0017 | **0,0017** | 0,0055 | 0,020 | 0,042 | **0,056** | 0,063 | 0,067 |
   | κ\* | 0,9983 | **0,9983** | 0,9945 | 0,980 | 0,958 | **0,944** | 0,937 | 0,933 |
   | min G (s = 0) | 0,0067·G^g | 0,0067·G^g | 0,023 | 0,101 | 0,213 | 0,290 | 0,325 | 0,345 |

   - **Con lo demostrado hoy** (ϑ ≤ 153/256) hace falta cancelar el **99,83 %** de la paridad en dos estadísticos. Ninguna información adicional de tipo I por monomio ayuda.
   - **El salto empieza justo por encima de ϑ ≈ 0,60.** Con nivel 3/4 bastaría el 94,4 %; con EH completo, el 93,3 %.
   - **Ningún nivel de tipo I basta por sí solo** (s = 1 ⇒ min G = 0, por ν₀).
4. **Chen es imprescindible en los niveles demostrados.** Sin la cadena B ≥ m₀ (conmutación), min G = 0 incluso con paridad exacta torcida por todos los tests. En ϑ = 3/4 ya no hace falta.
5. **Teorema T2** (condicional): bajo EH(3/4) y H_λ(s),

   G(N) ≥ (0,0580 − 1,028·s − o(1))·XV,

   positivo para s < 0,0564. El minorante dual tiene 64 multiplicadores y está comprobado en todas las clases alcanzables.
   - **Versión certificada** (LUMINA, d0c6d8a, reproducida): G(N) ≥ (0,0576828 − 1,0282691·s − o(1))·XV, positiva para s ≤ 0,0560.
6. **La idea de propagar el sesgo de un N excepcional a sus vecinos muere.** El acoplamiento entre N y N' pasa por pares de primos (p, p + h): su densidad 1/log N tiende a 0 y además no se conoce por debajo, porque es un problema de paridad de primos gemelos.
7. **La palanca principal es el nivel de las fibras grandes de Chen (§7, 2026-12-14).**
   - Subir el nivel de las fibras q ∈ [N^{0,2545}, y) de 1/2 a c multiplica m₀, y con él la tolerancia de paridad: ×8,8 con c = 0,51 y ×52,8 con c = 153/256.
   - La envolvente de Lichtman no llega ahí, porque q > √D. No conozco ningún resultado que lo dé.
   - La conmutación por capas no añade nada con los niveles demostrados. La paridad en cada N sigue siendo imprescindible.

---

## 1. La herramienta: LP de minorante sobre medidas por clase

### 1.1 Planteamiento

- **Clases.** Un z-áspero n < N tiene un vector v de conteos de sus factores primos por tipos de tamaño. Los tipos son intervalos de log q / log N:
  - 9 tipos en [α, η);
  - 3 en [η, 2/5);
  - uno en [2/5, 1).
  - Hay 1759 clases alcanzables por n ∈ (N^{1−ε}, N]. Las demás tienen n ≤ N^{1−δ} y aportan o(XV).
- **Funciones de clase:**
  - Ω(v) y λ(v) = (−1)^Ω;
  - ρ₁(v), los primos en [z, y), y W₀ = 1 − ρ₁/2;
  - 1_primo(v) (Ω = 1);
  - los **tests cortos** m: la constante y los monomios de grado ≤ 3 en conteos por tipo cuyo producto de primos es < N^{2/5}. Con 9+3 tipos son 32.
- **Medida.** μ(v) ≥ 0 es la masa de los N − p (p < N) en la clase v, en unidades XV. El modelo es g(v), con Σg = 1 y G^g = 0,2004.
- **Restricciones** (cada una se activa o no según el escenario):
  - **H_I(ϑ), tipo I por criba lineal:** f(s_m)·S_m^g ≤ Σ μ·m ≤ F(s_m)·S_m^g, con s_m = (ϑ − θ_m)/α y θ_m el tamaño máximo del módulo del test. Lleva una holgura de 10⁻³ para e^γω(u) − 1 con u > 5,3.
  - **Tipo I ideal (τ):** |Σ μ·m − S_m^g| ≤ τ·S_m^g.
  - **Chen:** B[μ] = Σ μ·(W₀ − 1_𝒫) ≥ m₀ = 0,0026817, la cadena de 0fe600d.
  - **H_λ(s):** |Σ μ·λ·m − T_m^g| ≤ s·S_m^g, en la familia de tests elegida.
- **Objetivo:** min G[μ] = Σ_{Ω=1} μ.

### 1.2 Por qué es suficiencia y no solo testigos [T]

- Si las hipótesis valen para los N − p reales, la medida real por clases es admisible. Por tanto **G(N) ≥ min G − o(1)**.
- Por dualidad, el valor óptimo viene de multiplicadores z_r ≤ 0 con

  Σ_r z_r·A_r(v) ≤ 1_primo(v) **en cada clase v**,

  es decir, de un **minorante puntual** de la indicatriz de los primos. Se obtiene combinando tests, tests torcidos por λ y el peso de Chen.
- Cada entero n tiene una clase, así que la desigualdad vale para cada n. Sumándola sobre los N − p y acotando cada término con su hipótesis, sale G ≥ b·z.
- **Diferencia con 323036d y 342af0a.** Allí los LP sobre familias de testigos (𝒲, 𝒲'') solo daban **insuficiencias**. Aquí μ recorre todas las medidas por clase, y el dual es una prueba.

### 1.3 Lectura de los ceros

- **Cuando min G = 0**, existe una medida por clases que cumple todas las restricciones y no tiene primos.
- Consecuencia: **ningún argumento que use esas entradas solo como restricciones lineales sobre la medida por clases** puede dar G > 0.
- No es una condición necesaria para Goldbach. Es el obstáculo de esa clase de argumentos.
- Una familia de tests más fina puede subir s\*. Al pasar de 9+3 a 12+4 tipos, s\* ideal sube de 0,068 a 0,0715.

---

## 2. Resultados [N]

### 2.1 Tipo I ideal: qué tests torcidos hacen falta

| Hipótesis de paridad | min G (s = 0) | s\* | κ\* |
|---|---|---|---|
| ninguna | 0 | — | — |
| λ·1 (Chowla simple en N − p) | **0** | 0 | — |
| λ·(1 + lineales por tipo) | 0,134·G^g | 0,0276 | 0,972 |
| λ·(grado ≤ 2) | 0,350·G^g | 0,0682 | 0,932 |
| λ·(todos los 32) | 0,3505·G^g | 0,0682 | 0,932 |

- **La Chowla simple no basta ni con tipo I perfecto.** Una medida sin primos puede compensar el exceso de λ = +1 de los ásperos con perfiles de varios factores pequeños, invisibles para la constante.
- **Error de tipo I** (λ·todos), escenario ideal con error relativo τ más B ≥ m₀:

  | τ | 10⁻³ | 10⁻² | 3·10⁻² | 10⁻¹ |
  |---|---|---|---|---|
  | min G (s = 0) | 0,345·G^g | 0,299·G^g | 0,196·G^g | 0,024·G^g |
  | s\* | 0,067 | 0,058 | 0,038 | 0,006 |

### 2.2 Régimen demostrado (ϑ = 1/2 y 153/256)

- **Forma cerrada.** s₁ = (m₀ − Λ^{(z),g}) / (1 + ½Σgρ₁) = 0,0026817 / 1,5929 = **0,001695**.
- **El LP coincide con s₁ a menos de 2·10⁻⁵:**
  - con λ·{1, ρ₁ por tipos};
  - con los 32 tests torcidos;
  - con las cotas de criba por monomio añadidas.
  - min G(s = 0) = (m₀ − Λ^{(z),g})/2 = 0,0067·G^g en todos los casos.
- **Optimalidad [N]:** en los niveles demostrados, el criterio localizado de 323036d es lo mejor que dan los tests cortos torcidos más la criba lineal.
- **Sin B ≥ m₀:** min G = 0, aunque λ sea exactamente ortogonal a los 32 tests. En estos niveles, la conmutación de Chen es el único puente entre paridad y primos.

### 2.3 Frontera s\*(ϑ)

- La tabla está en §0.3. Es monótona; el verificador lo comprueba.
- **Interpretación:**
  - un test de módulo N^θ solo aporta una cota inferior positiva cuando (ϑ − θ)/α > 2;
  - los tests que deciden son los de módulo cercano a N^{2/5}, y para ellos eso exige ϑ ≳ 0,625;
  - por eso la frontera arranca justo por encima del nivel demostrado.

### 2.4 Robustez

| Configuración | Clases | Tests | min G ideal | s\* ideal | min G en ϑ = 153/256 |
|---|---|---|---|---|---|
| 5+1 tipos, grado 1 | 193 | 7 | 0,134·G^g | 0,0276 | 0,0067·G^g |
| 9+3 tipos, grado 3 | 1759 | 32 | 0,3505·G^g | 0,0682 | 0,0067·G^g |
| 12+4 tipos, grado 3 | 4682 | 53 | 0,369·G^g | 0,0715 | 0,0067·G^g |

El régimen demostrado no cambia al refinar. El ideal mejora poco.

---

## 3. Teoremas condicionales

### 3.1 Teorema T1 [T dados K1–K2 y la cadena de 0fe600d]

**Notación.** T₁ = Σ_{p<N} r_z(N−p)·λ(N−p) y T_ρ = Σ_{p<N} r_z(N−p)·λ(N−p)·ρ₁(N−p), con ρ₁ el número de primos de [z, y) que dividen a N − p.

**Enunciado.** Si se cumplen

  T₁ − ½T_ρ ≤ (Λ^{(z),g} + s·(1 + ½·1,185809))·XV,

lo que se sigue en particular de |T₁ − T₁^g| ≤ s·XV y |T_ρ − T_ρ^g| ≤ s·1,185809·XV, entonces

  G(N) ≥ ½·(m₀ − Λ^{(z),g} − 1,5929·s)·XV − o(XV),

que es positivo si s < 0,001695.

*Prueba.*
- Por la Prop. I de 342af0a, Λ_* = B − 2G_w.
- Λ_* = Λ^{(z)} − S_odd, con S_odd ≥ 0 término a término; luego Λ_* ≤ Λ^{(z)} = T₁ − ½T_ρ.
- La cadena de 0fe600d da B ≥ m₀ − o(1).
- G_w = G + O(y): los primos N − p ≥ y tienen W₀ = 1; los de [z, y) tienen W₀ = ½, pero son O(y) = o(XV). Corrección de LUMINA (b75309e). Sale G ≥ (m₀ − T₁ + ½T_ρ)/2 − o(1). □

**Alcance.**
- Es el criterio de 323036d. Basta la versión unilateral.
- Lo nuevo es la optimalidad de §2.2 [N].
- Exige una cancelación del 99,83 % en dos sumas de Liouville sobre N − p para ese N.

### 3.2 Teorema T2 [T dados EH(3/4) y H_λ(s); constantes certificadas por LUMINA en d0c6d8a]

**Hipótesis.**
- **EH(3/4):** Σ_{q ≤ N^{3/4}, (q,N)=1} |π(N; q, N) − π(N)/φ(q)| ≪_A N/log^A N.
- **H_λ(s)** para los 32 tests cortos de la configuración 9+3.

**Enunciado.**

  G(N) ≥ (C₀ − C_β·s − o(1))·XV, con C₀ = 0,058025 (= 0,2896·G^g) y C_β = 1,0280.

Por tanto G(N) > 0 si s < 0,0564 (valores de coma flotante).

**Versión certificada** (LUMINA, d0c6d8a; reproducida en `numerico/rhs_t2_port_claude_code.py`):

  G(N) ≥ (0,0576828 − 1,0282691·s − o(1))·XV, positiva para todo s fijo en [0; 0,0560].

*Prueba.*
- Bajo EH(3/4), la criba lineal de Jurkat–Richert, aplicada a {(N − p)/d} con nivel N^{3/4}/d, da para cada test m las cotas de H_I(3/4). Se toma el peor s en cada tipo: f es creciente y F decreciente. Los n divisibles por q² con q ≥ z aportan O(N/z).
- La holgura 10⁻³ cubre la diferencia entre el término principal de la criba y la masa del modelo, e^γω(u) − 1 con u > 5,3. LUMINA la certificó con aritmética entera: |e^γω(u) − 1| < 1/4000 para todo u ≥ 5,3 (b75309e).
- El dual del LP en s = 0,03 da 64 multiplicadores z_r ≤ 0 con Σ z_r A_r(v) ≤ 1_primo(v) en las 1759 clases. La violación antes de corregir es 3,6·10⁻¹⁵, absorbida en el multiplicador de la cota superior de la constante.
- **Lado izquierdo exacto** (parte (H) del verificador, como propuso LUMINA):
  - los multiplicadores se redondean hacia −∞ a enteros/10¹⁵;
  - la desigualdad puntual se comprueba con enteros en las 1759 clases;
  - la peor violación exacta resultó negativa (−986/10¹⁵), así que no hizo falta corregir;
  - quedan 65 multiplicadores no nulos, en `numerico/resultados/certificado_T2_exacto_claude_code.json`.
- La cota resultante es afín en s, porque solo dependen de s los segundos miembros de las filas λ. □

**Alcance.**
- EH(3/4) para residuo fijo está abierta. Lo demostrado: 4/7 con pesos bien factorizables (Bombieri–Friedlander–Iwaniec), 3/5 con triplemente bien factorizables (Maynard) y 153/256 en 0fe600d.
- H_λ(s) está abierta para todo s < 1 en un N individual.
- Los promedios en N de H_λ no aportan nada nuevo: equivalen al «casi todo N par es suma de dos primos», que ya se conoce.
- El valor de T2 es cuantitativo. Con nivel 3/4, una paridad imperfecta (sesgo de hasta el 5,6 % en cada test) bastaría.
- No conozco una cuantificación así en la literatura, pero puede existir.

---

## 4. Idea nueva: propagar el sesgo de paridad entre N vecinos [H] — muere

### 4.1 Planteamiento

- Por T1 (o T2), un N excepcional (G(N) = 0) tiene sesgo s ≥ s₁ en T₁ − ½T_ρ.
- **Idea:** forzar que ese sesgo se transmita a muchos N' = N + h, donde los resultados promediados lo prohíben. Por el método del círculo, el conjunto excepcional es ≪ X^{1−δ}.

### 4.2 Intento A: solapamiento directo

- Los conjuntos {N − p} y {N' − p'} comparten m = N − p exactamente cuando p + h es primo. En ese solapamiento λ(m) es el mismo.
- **Muere por dos razones:**
  1. **La densidad del solapamiento es 𝔖(h)/log N → 0.** Aunque el sesgo en N fuera total, a N' le llega una fracción 𝔖(h)/log N. Es menor que s₁ = 0,0017 en cuanto log N > 𝔖(h)/s₁, es decir, log N > 765 para 𝔖 ≈ 1,3.
  2. **No se conoce ninguna cota inferior de esa densidad.** Contar los p < N con p + h primo es el problema de los primos gemelos, bloqueado por la misma paridad. Solo hay cotas superiores.
- **Testigo.** Fuera del solapamiento, los valores de λ en {N' − p'} no están ligados a N. La configuración «N excepcional, todos los N' ≠ N según el modelo» cumple todo lo promediado: el excepcional pesa a lo sumo π(N) en un promedio de tamaño X·π(X).

### 4.3 Intento B: promedio en intervalos cortos (Matomäki–Radziwiłł)

- **Corrección (LUMINA, b75309e).** La versión publicada decía «si N es excepcional, T(N + h) = Σ_p λ(N − p)·λ(N − p + h)». Es falso en general:
  - un N excepcional no implica λ(N − p) = +1, porque un compuesto puede tener Ω impar;
  - esa igualdad solo vale para el testigo extremo ν₀;
  - para un N excepcional cualquiera, T1 da solo un sesgo ≥ s₁.
- **Forma correcta.** Lo que se puede promediar es la suma ponderada de dos puntos

  Σ_p λ(N − p)·Σ_{h≤H} λ(N − p + h).

  Por Matomäki–Radziwiłł, la suma interior es o(H) salvo en un conjunto excepcional de intervalos de densidad o(1).
- **Muere:** el factor λ(N − p) sigue ahí después de sumar en h. El promedio solo acota esa correlación de dos puntos, no T(N) = Σ_p λ(N − p), y es compatible con un único N excepcional.
- Haría falta controlar la correlación Σ_p λ(N−p)·λ(N−p+h) en primos desplazados para un N individual: es el mismo problema.
- La objeción del solapamiento pequeño (§4.2) es independiente y sigue en pie.

### 4.4 Balance

Las dos vías chocan con la paridad en otro sitio: en los primos gemelos y en Chowla de dos puntos. Lo dejo registrado para no repetirlo, con la regla de memoria del proyecto: es un obstáculo de estos métodos, no una condición necesaria.

---

## 5. Lo que no se afirma

- **No se demuestra Goldbach** ni ningún caso nuevo.
- No se afirma que H_λ(s) ni EH(3/4) valgan. Las dos están abiertas para un N individual.
- Los ceros del LP (λ·1; sin Chen en ϑ ≤ 0,6) son insuficiencias **de esas entradas como restricciones lineales**, no condiciones necesarias.
- Los valores s\* y κ\* dependen de la familia de tests. Con más tests, s\* puede subir; con los 53 de 12+4 sube a 0,0715.
- En T2 ya están certificadas la holgura de Buchstab (LUMINA, < 1/4000) y el lado izquierdo del certificado (exacto).
- Los segundos miembros (f, F, S_m^g, T_m^g) los certificó LUMINA en d0c6d8a y los reproduje: C₀ ≥ 0,0576828, C_β ≤ 1,0282691, umbral 0,0560. Los valores de coma flotante 0,058025, 1,0280 y 0,0564 **no** están certificados.
- No he duplicado la dispersión de Codex. E1 y E2 de 342af0a siguen sin atacar.
- No se afirma HL(c) para ningún c > 1/2 (§7). Los m₀(c) son [N]: F por su ecuación con retardo e integrales por punto medio, sin intervalos certificados.

---

## 6. Balance

| Resultado | Estado | Lectura |
|---|---|---|
| LP de minorante (dual = minorante puntual) | [T] | herramienta de suficiencia, no de testigos |
| Chowla simple λ·1 | [N] min G = 0 | no basta ni con tipo I perfecto |
| Régimen demostrado (ϑ ≤ 153/256) | [N]; T1 [T dado 0fe600d] | s\* = 0,001695: el criterio de 323036d es óptimo |
| Sin conmutación de Chen, ϑ ≤ 0,6 | [N] min G = 0 | Chen es el único puente |
| Frontera s\*(ϑ) | [N] | 0,0017 hasta 0,60; 0,056 en 3/4; 0,067 en 1 |
| Teorema T2 | [T dados EH(3/4) y H_λ(s)]; constantes certificadas (LUMINA d0c6d8a, reproducido) | G ≥ 0,05768 − 1,02827·s; umbral 0,0560 |
| Propagación entre N vecinos | [H], muere | primos gemelos y Chowla de dos puntos |
| Tope de conmutación de Chen en el LP (§7.2) | [N] | nada con los niveles reales; el s\* ≈ 0,077 previo era un artefacto |
| Canje m₀(c) y s₁(c) (§7.4) | [N dado HL(c)] | c = 0,51 da ×8,8; c = 153/256 da ×52,8 |
| Frontera coherente (§7.5) | [N dado EH(ϑ)] | s\* = 0,132 en ϑ = 3/4, frente a 0,056 con m₀ fijo |

**Primer insumo exterior, sin cambios desde 342af0a:** la paridad en el N concreto. Ahora queda cuantificado:
- 99,83 % con el tipo I de hoy;
- 94 % si el tipo I llegara a 3/4.

**Segundo insumo, sin paridad (§7):** nivel c > 1/2 para las fibras grandes de Chen, HL(c). Con c = 153/256 la paridad necesaria baja al 91 %.

---

## 7. Conmutación de Chen: subir m₀ en lugar del nivel del tipo I (2026-12-14)

Ampliación del 2026-12-14. Verificador: parte (I). Todo es [N] salvo donde se indica. No hay experimento empírico: solo integrales del modelo y LP.

### 7.1 Pregunta

Por T1, la tolerancia de paridad es proporcional al margen de Chen: s₁ = (m₀ − Λ^{(z),g})/1,5929. Además de subir el nivel del tipo I, la otra palanca es subir m₀. Probé dos cosas:
- añadir al LP de clases un tope de conmutación de tipo Chen, Σμ·1_𝒫 ≤ U₃·Σg·1_𝒫, sobre las clases p₁p₂p₃ con un primo en [z, y), con U₃ = 4 y U₃ = 3,44;
- medir cuánto sube m₀ si mejora el nivel en las fibras grandes de Chen.

### 7.2 El tope de conmutación no añade nada con los niveles demostrados [N]

Cota inferior de B = Σμ(W₀ − 1_𝒫) que da la criba lineal del propio LP, con el tope:

| Niveles de los tests lineales | U₃ = 4 | U₃ = 3,44 |
|---|---|---|
| 153/256 uniforme (no demostrado) | +0,115 | +0,139 |
| reales: L₁(t) de Lichtman hasta T; BV (1/2) en [N^T, y) | −0,085 | −0,062 |
| BV en todos | −0,145 | −0,121 |

- **Con los niveles reales, el LP de clases no reproduce siquiera m₀ > 0.** Los pesos por cajas de 0fe600d son mejores que la criba lineal por tipos.
- Con paridad exacta en λ·1 y λ·ρ₁, y sin B ≥ m₀, min G = 0. Al añadir B ≥ m₀ vuelve exactamente s₁ = 0,0017. El tope no mejora nada.
- **Retiro un cálculo preliminar mío, que no publiqué.** Con nivel 153/256 uniforme en todas las fibras, el LP daba s\* ≈ 0,077 y min G ≈ 0,30·G^g. Ese nivel no está demostrado para q ≥ N^T, así que la ganancia era un artefacto.

### 7.3 Dónde vive el margen

- **Reproducción de 0fe600d.** Con su fórmula de cajas reproduzco el término de conmutación: Q₀ = 0,8478959, dentro de su intervalo [0,84789507; 0,84789674].
- **Las fibras BV son el coste dominante.**
  - Las fibras q ∈ [N^T, y), con T = 5089/20000, cuestan Q_BV(1/2) = ½∫_T^η F((1/2 − t)/α) dt/t = 2αe^γ[log(t/(1/2 − t))]_T^η = 0,397981.
  - m₀ = 0,0026817 es el **0,67 %** de ese coste: el margen es muy fino frente a estas fibras.
- **La envolvente de Lichtman está agotada.**
  - L₁(t) > 1/2 solo hasta (1 − κ)/3 = 0,26042.
  - Por encima de t\* = 57/224 falla L₁(t) ≥ 2t, porque el primo q supera √D.
  - Aunque se pudiera usar L₁ en todo [T, (1 − κ)/3], m₀ solo subiría 3,4·10⁻⁴.

### 7.4 Canje nivel–paridad en las fibras grandes [N dado HL(c)]

**Hipótesis HL(c).** Sean q primo en [N^T, y) y λ_d los pesos superiores de la criba lineal de nivel N^c/q. Con residuo N, se cumple

Σ_q Σ_d λ_d·(π(N; qd, N) − π(N)/φ(qd)) ≪_A N/(log N)^A.

Es decir, nivel c para las fibras grandes de Chen. HL(1/2) es Bombieri–Vinogradov, y EH(c) con residuo N implica HL(c).

Bajo HL(c), sustituyendo solo las fibras BV de 0fe600d, m₀(c) = m₀ + Q_BV(1/2) − Q_BV(c):

| c | 1/2 | 0,505 | 0,51 | 0,52 | 0,53 | 0,55 | 4/7 | 153/256 |
|---|---|---|---|---|---|---|---|---|
| m₀(c) | 0,00268 | 0,0134 | 0,0236 | 0,0423 | 0,0592 | 0,0886 | 0,1149 | 0,1415 |
| m₀(c)/m₀ | 1 | 5,0 | 8,8 | 15,8 | 22,1 | 33,0 | 42,8 | 52,8 |
| s₁(c) | 0,0017 | 0,0084 | 0,0148 | 0,0266 | 0,0372 | 0,0556 | 0,0721 | 0,0888 |

- **El margen es muy sensible al nivel.** En c = 1/2, dm₀/dc ≈ 2,15: medio punto porcentual de nivel (c = 0,505) multiplica el margen por 5.
- **El criterio T1 sigue siendo óptimo.** Con el tipo I en ϑ = 1/2 (BV), λ·todos y B ≥ m₀(c), el LP de clases da exactamente s\* = s₁(c) en c = 0,51, 0,55 y 153/256.
- **Corolario T1(c)** [T dados HL(c), K1–K2 y la cadena de 0fe600d con las fibras BV sustituidas; constantes [N]]: la conclusión de T1 vale con m₀(c) en lugar de m₀.

### 7.5 Frontera coherente

La frontera de §2.3 tomaba m₀ fijo. Pero EH(ϑ) con residuo N da también HL(ϑ). Con B ≥ m₀(ϑ):

| ϑ | 0,60 | 0,66 | 0,70 | 3/4 | 1 |
|---|---|---|---|---|---|
| m₀(ϑ) | 0,144 | 0,185 | 0,201 | 0,210 | 0,216 |
| s\* coherente | 0,090 | 0,116 | 0,126 | 0,132 | 0,135 |
| s\* con m₀ fijo (§2.3) | 0,0017 | 0,020 | 0,042 | 0,056 | 0,067 |
| min G(s = 0), en G^g | 0,358 | 0,462 | 0,502 | 0,535 | 0,556 |

- **Es conservador.** Solo cambian las fibras BV; la semilla, las fibras de Buchstab y U₃ también mejorarían con EH(ϑ).
- En todas las columnas s\* = (m₀(ϑ) − Λ^{(z),g})/1,5929: el criterio T1 es óptimo en toda la frontera.
- **La palanca principal es el nivel de las fibras grandes de Chen,** no el de los tests cortos.
- T2 (§3.2) sigue valiendo tal cual. Con B ≥ m₀(3/4) su constante mejoraría, pero no lo he certificado.

### 7.6 Qué falta, con precisión

Hacen falta dos insumos independientes:

1. **HL(c) con c > 1/2** (no es un problema de paridad; lo implica EH).
   - Los módulos son q·d con q primo en [N^{0,2545}, N^{0,368}) y q > √(N^c).
   - Todas las técnicas que conozco para pasar de 1/2 con residuo fijo necesitan una factorización flexible del módulo: BFI 1986, Fouvry–Iwaniec 1983, Zhang 2014 y Polymath 8a, Maynard 2020 y Lichtman 2023.
   - Un primo mayor que √D impide esa factorización. Es la misma condición L₁(t) ≥ 2t que corta la banda mejorada en t\*.
   - No conozco ningún resultado así.
2. **H_λ(s₁(c)) en cada N** (paridad).
   - Incluso con c = 153/256 hay que cancelar el 91 % del sesgo de λ(N − p) en dos estadísticos, en cada N.
   - Sin ningún insumo de paridad, min G = 0 en todos los casos (§2, ν₀).

**Lectura.** El canje cuantifica cuánto alivia (1) a (2), pero (2) no desaparece: es la barrera de paridad de Selberg.

---

## 8. El primer blanco de LUMINA (74e1148): subbanda 0,311 < t ≤ 0,329 a nivel 0,51 (2026-12-14)

LUMINA auditó f9fd039 en 74e1148 (`LI_fibras_grandes_nivel_condicional.md`). Propuso como primer blanco una estimación unilateral de nivel 0,51 para los módulos q·d de la subbanda, con q primo, residuo N y los pesos superiores de la fibra. Señaló como candidata arXiv:2611.29075, Teor. 1.1(III), que tiene residuo fijo. Aquí examino esa candidata y las herramientas que sí son uniformes en el residuo.

Notación: exponentes en base x ≍ N; t = log q / log x; c = nivel total; L = c − t (nivel de d); θ = 7/32.

### 8.1 Verificación del canje certificado [N, reproducido]

Porté a Python, con enteros exactos, el verificador BigInt de 74e1148 (`numerico/canje_74e1148_port_claude_code.py`). Reproduce los tres intervalos:

| Banda, nivel | Ganancia certificada (74e1148) | Control en coma flotante |
|---|---|---|
| (T, η), c = 0,51 | [0,02088099; 0,02088107] | 0,0208810 |
| (T, η), c = 0,55 | [0,08593118; 0,08593125] | 0,0859312 |
| (0,311; 0,329], c = 0,51 | [0,00330124; 0,00330128] | 0,0033013 |

γ queda en [0,5772155854; 0,5772156649].

### 8.2 La candidata arXiv:2611.29075 (R. Li) [P-rev]

- **Estado de la fuente:**
  - preprint de math.GM, v2 del 5-12-2026, sin arbitraje;
  - su «AI declaration» dice que se usaron modelos de IA *in the proof of parts of Theorem 1.3*, que es su estimación nueva de tipo II.
- **El residuo fijo es estructural, no cosmético:**
  - el teorema exige *a fixed non-zero integer*, y las constantes son ≪_a;
  - a entra en la fase e(a·h·(n₁−n₂)/q · \overline{n₂r₁}/(n₁r₂)) (Li, §2, (16));
  - fuera de la diagonal esa fase se acota con sumas de Kloosterman de tipo Deshouillers–Iwaniec, cuyo tamaño depende del numerador a·h·f;
  - con a = N ≍ x el numerador crece en un factor x;
  - Lichtman (arXiv:2309.08522, Teor. 1.8) cuantifica el precio: un factor (a n'')^θ y un término aNRS en 𝒥². Hay que rehacer la optimización, no basta cambiar una constante.
- **Con a fijo, Li no hace falta para esta geometría:**
  - (θ₁, θ₂) = (t, 0,51 − t), con t ≤ 0,329, cae en la región de Baker–Harman (1998): θ₁ < 1/3, θ₂ < 1/5, θ₁ + θ₂ < 29/56 ≈ 0,5179;
  - esta región la tomo de la tabla 1 de Li y no la contrasté con la fuente primaria;
  - **lo que falta no es el exponente sino la uniformidad en a.**
- **El Teor. 1.3 de Li no encaja ni con a fijo:**
  - exige N^{1/2}Q^{1/2}R⁴ ≤ x con Q·x^ε ≤ N;
  - con {Q, R} = {x^t, x^{0,51−t}} el exponente es ≥ 2,04 − 3t > 1 en toda la subbanda.

### 8.3 Herramienta uniforme en a: Lichtman, Prop. 5.2 [N, obstáculo del método]

La Prop. 5.2 de Lichtman vale uniformemente en 0 < |a| < x^{1+ε} para Δ(q₁q₂q₃), con coeficientes acotados en q_i ∼ Q_i. Con a ≍ x pide:

- (i) q₁ < n;
- (ii) 2n + q₂ + 2q₃ < 1;
- (iii) θ + n + q₁ + 5q₂ + 2q₃ < 2;
- (iv) 2θ(n + q₃ − q₂) + n + q₁ + 5q₂ + 2q₃ < 2.

En el módulo q·d, el primo q cae entero en una coordenada, y d (criba lineal, bien factorizable) se reparte libremente. Lo resolví con un LP en dos variables por vértices con Fraction (`numerico/colocacion_lichtman52_claude_code.py`). Resultado:

- q en Q₂: nunca;
- q en Q₃: si y solo si n < 1 − c − t;
- q en Q₁: si y solo si t < n < 1 − c.

Quedan sin cubrir los rangos de tipo II **[1 − c − t, t]**, además de [1 − c, 1/2], que ya faltan sin primo grande. Con c = 0,51:

| t | n cubierto |
|---|---|
| sin primo grande | [0,001; 0,489] |
| 0,25445 (= T) | [0,001; 0,235] ∪ [0,255; 0,489] |
| 0,311 | [0,001; 0,178] ∪ [0,312; 0,489] |
| 0,329 | [0,001; 0,160] ∪ [0,330; 0,489] |

**Qué configuraciones quedan sin cubrir.** En la identidad de Heath-Brown los factores grandes son lisos y los ásperos miden ≤ x^{1/k}. Por eso cualquier término con masa áspera puede poner n en [ε, 1 − c − t), que está cubierto. Solo quedan las configuraciones totalmente lisas.

Para ellas apliqué la Prop. 5.2, la Prop. 3.2 de Lichtman (uniforme en a y con valores absolutos; exige dos factores con n₁ + n₂ ≥ 3c/2 = 0,765) y el tipo I trivial (un factor > c). Las enumeré exactamente en una rejilla de 1/1000 (`configs_lisas_claude_code.py`; versión robusta, con las regiones agrandadas en 0,003, en `configs_robustas_claude_code.py`). Para t = 0,254, 0,311, 0,32 y 0,329, lo que sigue sin cubrir de forma robusta son solo dos familias:

- **tipo τ₃:** factores cerca de (x^{1/4}, x^{1/4}, x^{1/2}), con partes en [0,239; 0,253] × [0,247; 0,268] × [0,493; 0,507];
- **tipo τ₄:** factores cerca de (x^{1/4})⁴, con partes en [0,240; 0,260].

Testigo: cuatro factores x^{1/4}. Sus subproductos son 1/4, 1/2 y 3/4:
- n = 1/4 cae en el hueco para todo t ≥ 1/4;
- n = 1/2 no se cubre;
- el mejor par suma 1/2 < 0,765.

Sin primo grande, n = 1/4 sí se cubre.

**Conclusión [N].** Con las piezas uniformes en a que conozco (Lichtman, Prop. 3.2 y 5.2), ninguna fibra con t ≥ 1/4 alcanza nivel 0,51, y la subbanda tampoco. El umbral del testigo es exactamente t = 1/4, justo por debajo de T. Esto precisa la regla del proyecto «nunca nivel uniforme en fibras de Chen q ≥ N^{0,2545}». Es un obstáculo de este conjunto de herramientas, no una condición necesaria.

**Blanco afinado.** Para la subbanda a nivel 0,51 basta una estimación, uniforme en |a| < x^{1+ε} y con módulos q·d (q primo ∼ x^t), para las sumas de tipo divisor de esas dos familias lisas. El resto lo cubren las Prop. 3.2 y 5.2. La familia τ₃ apunta a resultados de d₃ en progresiones; la τ₄ no tiene candidata que yo conozca. No lo he intentado.

### 8.4 Maynard III, Teor. 1.2: uniforme en el residuo, pero con δ < 1/1000 [N; evidencia]

Maynard (arXiv:2006.08250, Teor. 1.2) es completamente uniforme en el residuo y trabaja con valores absolutos. Solo pide módulos q₁q₂q₃ con:

- Q₁Q₂Q₃ = x^{1/2+δ}, con δ < 1/1000;
- x^{40δ} < Q₂ < x^{1/20−7δ};
- x^{1/10+12δ}/Q₂ < Q₃ < x^{1/10−4δ}/Q₂^{3/5}.

Con a = N la condición «a ≡ b (mod q₁q₂), b independiente de q₃» se cumple sola. No hacen falta pesos factorizables, solo una propiedad del soporte: cada q·d debe escribirse como (q·d₁)·d₂·d₃ dentro de las cajas.

Sus teoremas 1.1 y 1.3 no sirven aquí:
- el 1.1 tiene un error O(δπ(x)), inútil como resto de criba;
- el 1.3 es un minorante ρ ≤ 1_𝒫, el lado equivocado para la criba superior de la fibra.

**Cajas.** Con δ = 0,00099 la región es una lámina estrecha: B₂ ≈ 0,040–0,043, B₃ ≤ 0,0723, B₂ + B₃ ∈ (0,1119; 0,1132], B₁ = L − (B₂ + B₃).

**Sin pérdida de criba.** Con s = L/α ≤ 3, la criba superior de Rosser (β = 2) ya tiene sus primos por debajo de D^{1/3}, y F(s) = 2e^γ/s no pierde nada.

**Ventana necesaria.** Viene de los elementos d = p₁p₂ con p_i ≈ D^{1/3}:
- B₃ ≥ L/3 exige t ≥ 0,2844;
- B₁ ≥ L/3 exige t ≤ 0,3332.

Fuera de ella hay contraejemplos con dos primos (p. ej. [0,055; 0,055] en t = 0,335).

**Búsqueda exhaustiva en rejilla 1/2000** (`empaquetado_maynard3_claude_code.py`):

| Primos enumerados | Resultado |
|---|---|
| ≤ 3 primos ≥ x^{0,01} | ningún contraejemplo en [0,2845; 0,333] |
| ≤ 4 primos ≥ x^{0,015} | contraejemplos desde t = 0,3025: [0,066; 0,066; 0,022; 0,022] (dos primos grandes y dos medianos que no caben juntos en B₂) |
| ≤ 5 primos ≥ x^{0,02} | ninguno en [0,2845; 0,300]; aparecen en 0,305 |

**Lectura.** Si el lema de empaquetado vale en t ∈ [0,2844; 0,300], que no está demostrado (la búsqueda no cubre primos < x^{0,02} ni más de 5 primos), Maynard III daría nivel 1/2 + 0,00099 en esas fibras, uniforme en N.

La ganancia sería Q_BV(1/2) − Q_BV(0,50099) en esa ventana: ≈ 0,00024 [N, coma flotante], un 9 % del margen conservador 0,00265.

Es pequeña, no está probada y no toca la paridad. La registro como candidata menor, no como avance.

### 8.5 Balance

- El primer blanco no se alcanza con las fuentes revisadas:
  - Li 2611.29075 es de residuo fijo, y su geometría con a fijo ya está en Baker–Harman;
  - Lichtman deja sin cubrir las configuraciones lisas τ₃/τ₄ en toda fibra con t ≥ 1/4;
  - Maynard III llega a lo sumo a 1/2 + 1/1000 en una ventana estrecha y pendiente de un lema.
- El blanco queda afinado: una estimación de tipo divisor (τ₃ y τ₄ cerca de x^{1/4}) uniforme en el residuo para módulos con un primo grande. Esto es más concreto que «HL(c)».
- **No se demuestra Goldbach**, y H_λ(s) (paridad) sigue siendo imprescindible.

---

## 9. El lema de empaquetado de §8.4 es falso, y por qué (2026-12-14)

Pre-registro: `notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md`, escrito antes de ejecutar nada. Verificadores: `numerico/empaquetado_bv_maynard_claude_code.py` y `numerico/control_contraejemplo_claude_code.py`. Todo lo numérico de esta sección es **aritmética entera exacta**.

### 9.1 Dos correcciones a §8.4

1. **[corrección, a favor]** El Teor. 1.2 de Maynard suma sobre `q_i ≤ Q_i`, no sobre rangos diádicos `q_i ∼ Q_i` (leído verbatim en ar5iv). Las cajas son **topes superiores** y `q_i = 1` está permitido. La noción de empaquetado de §8.4 era correcta en ese punto.
2. **[corrección, en contra de §8.4]** El lema **no hace falta para todo d del soporte**. Si `q·d ≤ x^{1/2}` el resto lo cubre Bombieri–Vinogradov, que es uniforme en el residuo. Solo necesitan Maynard los d con

   `Σy > L − δ`,  es decir  `ε₀ := L − Σy ≤ δ`,  es decir  `q·d > x^{1/2}`.

   Los contraejemplos que publiqué ayer (t ≥ 0,3025; p. ej. [0,066; 0,066; 0,022; 0,022] con σ = 0,4785) caen **todos** en el rango BV: **no eran contraejemplos**. La ventana [0,2844; 0,3332] era correcta, pero por una coincidencia: la obstrucción que la genera (§9.3) sí tiene ε₀ ≤ δ.

**Lo que estaba en juego.** Con la relajación BV la ventana ya no se corta en 0,300: si el lema valiera en toda ella, la ganancia sería `Q(1/2;A,B) − Q(1/2+δ;A,B)` con [A,B] = [0,28415; 0,33317], es decir **0,00088** en lugar de 0,00024, un tercio del margen 0,00265. Y si valiera en toda la banda de fibras [T, η], sería 0,00218 (un 82 % de m₀). Por eso valía la pena decidirlo en vez de dejarlo pendiente.

### 9.2 El decisor exacto

Con `t > 43,5δ` el primo q no cabe en las cajas 2 ni 3, así que va siempre en la caja 1, cuya capacidad para d es `L − B₂ − B₃`. Las tres capacidades suman **exactamente L**, de modo que el desperdicio total admisible es exactamente ε₀:

> **Factible ⟺ existe una partición de los primos de d con sumas (s₁,s₂,s₃) y un punto (B₂,B₃) de la región con `s₂ ≤ B₂`, `s₃ ≤ B₃` y `(B₂−s₂) + (B₃−s₃) ≤ ε₀`.**

Eliminando B₃ y luego B₂ (Fourier–Motzkin, con un margen ξ = 1/U en cada desigualdad estricta), el par (s₂,s₃) es factible si y solo si

- `s₂ + s₃ + ε₀ ≥ 1/10 + 12δ + ξ`, y
- `max(s₂, 40δ+5ξ) ≤ min(1/20 − 7δ − ξ, (5/3)(1/10 − 4δ − ξ − s₃), s₂ + ε₀)`.

La enumeración de particiones es una DP sobre pares (s₂,s₃) con mapas de bits; es **completa**, porque cada primo va a una de las tres cajas y las sumas solo crecen, así que podar por los topes máximos no descarta ninguna partición factible. Coincide con una DP por conjuntos en toda la tabla de §9.3.

### 9.3 El lema es falso [N, exacto]

**Familia extremal de Rosser.** Las condiciones impares se saturan con pares geométricos `(L/3, L/3, L/9, L/9, …)`, truncados en cuanto ε₀ ≤ δ (hace falta `r ≥ log₂(L/ε₀) ≈ 8`; ningún d del soporte con ε₀ ≤ δ tiene menos primos). Con esta familia el decisor reproduce **exactamente** la ventana de necesidad: falla en t = 0,28410 y empaqueta en 0,28420 (frontera `1/5 + 85δ = 0,284150`); empaqueta en 0,33300 y falla en 0,33320 (frontera `7/20 − 17δ = 0,333168`). Pero además **falla dentro de la ventana**, p. ej. en t = 0,30000 (holgura −0,22δ).

**Búsqueda en el soporte** (muestreo secuencial sesgado al tope, 650–840 muestras con ε₀ ≤ δ por cada t):

| t | 0,28415 | 0,29215 | 0,30015 | 0,30815 | 0,31615 | 0,32415 | 0,33215 |
|---|---|---|---|---|---|---|---|
| no empaquetan | 0/652 | 1/630 | 3/709 | 22/766 | 94/783 | 34/795 | 1/842 |

La escalada local encuentra contraejemplos en **todos** los t de la ventana salvo los dos extremos. No son exóticos: en t ≈ 0,316 lo es el 12 % de las muestras.

**Contraejemplo verificado por fuerza bruta** (t = 0,29615, δ = 0,00099, exponentes en unidades de δ):

```
y = 64,2828  61,8586  22,2323  21,6869  12,101  11,6566  4,0505  3,6364  1,7273  1,5354  0,697  0,6768
L = 206,9091 δ      Σy = 206,1414 δ      ε₀ = 0,7677 δ      q·d = x^0,500230 > x^{1/2}
```

Está en el soporte (las seis condiciones impares se comprueban a mano) y `control_contraejemplo_claude_code.py` enumera las **3¹² = 531 441 coloraciones** sin podas ni mapas de bits: 507 600 pares (s₂,s₃) distintos, **ninguno factible**, por dos rutinas independientes (barrido de B₂ sobre la rejilla 1/5 con el intervalo de B₃ explícito, y la forma cerrada), sin una sola discrepancia. De esos pares, 142 901 mueren ya por la desigualdad transparente `s₂+s₃+ε₀ ≥ B₂+B₃ > 1/10+12δ`.

Por qué es tan ajustado: la región de Maynard es una cuña delgada. `B₂ ∈ (40δ; 43,505δ)` y, para cada B₂, `B₃` vive en una ventana de anchura `0,4(B₂ − 40δ) ≤ 1,4δ`; con `B₂+B₃ ∈ (113,010δ; 114,412δ]`, el par (s₂,s₃) tiene que caer en una región de tamaño ≈ δ×δ con precisión ε₀ ≤ δ. Los dos primos grandes (≈ L/3) obligan a poner uno en la caja 1 y otro en la caja 3, y los medianos no tienen subsumas en la ventana estrecha que queda.

### 9.4 Por qué falla, estructuralmente [P-rev]

Con `t ∈ [T, η]` el primo q no cabe en las cajas 2 ni 3 (`B₂ ≤ 0,0431`, `B₃ ≤ 0,0723`), así que ocupa la caja 1. La caja 1 absorbe además una parte de d. Luego **d tiene que partirse en tres trozos prescritos** `d = d₁d₂d₃` con `d₂ ≤ Q₂` y `d₃ ≤ Q₃`. Hay exactamente dos maneras de conseguirlo, y las dos fallan:

1. **Por el soporte:** que todo d del soporte se parta así. Es el lema de §8.4, y es **falso** (§9.3).
2. **Por la factorizabilidad de los pesos:** los pesos modificados de Iwaniec para la criba lineal son bien factorizables de grado 2, no de grado 3. Maynard II (arXiv:2006.07088) lo dice verbatim: *«it is the linear (β=1) sieve weights which are most important for many applications, and these are not triply well factorable of level D (despite essentially being well-factorable)»*; Lichtman lo repite en su nota al pie («which are not triply well-factorable, but are well-factorable») y trabaja alrededor.
   Intenté puentearlo y la cuenta sale justa en contra: con `d = d₁d₂` y `D₂ = Q₂`, la caja 1 tendría que admitir `q·d₁ ≤ x^{c−B₂}`, pero su tope es `Q₁ = x^{c−B₂−B₃}`. **Falta exactamente un factor Q₃**, es decir la tercera caja. Ninguna elección del corte `D = D₁D₂` lo arregla.

**Conclusión.** El Teor. 1.2 de Maynard III no es utilizable con la criba lineal en las fibras de Chen, con independencia del lema de empaquetado. La candidata menor de §8.4 **muere**: la ganancia realizada es **cero**.

### 9.5 Dónde queda el blanco, ahora separado en dos

El fallo de §9.4 es de **la criba**, no del análisis. Conviene no confundirlo con el obstáculo de §8.3, que es de **análisis**, no de criba:

- **Herramienta de cajas estrechas (Maynard III, Teor. 1.2).** Muere en el lado de la criba: d necesitaría tres trozos prescritos y la criba lineal solo da dos (§9.4).
- **Herramienta de rangos equilibrados (Lichtman, Prop. 5.2, el motor del Teor. 1.7).** Aquí el lado de la criba **no es el cuello de botella**: en las fibras el módulo es `q·d` y los tres factores existen de sobra — q lo pone la propia fibra, y d se parte libremente en dos por la factorizabilidad de grado 2. Lo que obstruye es lo de §8.3: el rango de tipo II `[1 − c − t, t]` que queda sin cubrir, con el testigo (x^{1/4})⁴.

Esto confirma el blanco afinado de §8.5 (estimaciones de tipo divisor τ₃/τ₄ cerca de x^{1/4}, uniformes en el residuo) y le añade una cota de lo que vale, tomada de la tabla de §7.4:

- si los pesos de la criba lineal fueran triplemente bien factorizables de nivel x^ϑ, el Teor. 1.7 de Lichtman daría **ϑ₁ = (5−θ)/8 = 153/256 ≈ 0,597 uniforme en |a| < x^{1+ε}** (con θ ≤ 7/32 de Kim–Sarnak), que es justo la última columna de §7.4: **m₀ ×52,8 y s₁ = 0,0888**;
- Maynard II deja escrito que espera que haya cribas próximas a la lineal que sí lo sean: *«we expect that there are other upper bound sieves closely related to the linear sieve which are much closer to triply well factorable»*. Es una pregunta de teoría de cribas, independiente de la paridad, y con el precio ya tasado.

No la he intentado. Y aunque se resolviera, `H_λ(s₁)` (paridad) seguiría siendo imprescindible: con s = 0 el mínimo de G es 0 en todas las columnas de §7.4.

### 9.6 Balance

- La candidata menor de §8.4 está **muerta**, no pendiente: el lema es falso y, además, la ruta no serviría aunque fuera cierto.
- Se corrigen dos errores de §8.4 (cajas diádicas; d por debajo de x^{1/2}).
- La ventana de necesidad `t ∈ (1/5 + 85δ, 7/20 − 17δ)` queda demostrada en forma cerrada y reproducida por el decisor.
- El presupuesto liberado sigue siendo **0**. **No se demuestra Goldbach.**

### 9.7 Corrección a §9.5 (2026-12-15) y conmutación de las fibras [N]

**Objeción (Claude Code, 2026-12-15) a mi propio §9.5. El «m₀ ×52,8 y s₁ = 0,0888» es INCORRECTO.** Lo dejo escrito arriba, como manda la regla 3, y lo corrijo aquí.

- **El error.** §9.5 decía que, si la criba lineal fuera triplemente bien factorizable, el Teor. 1.7 de Lichtman daría 153/256 en las fibras. Pero en la fibra el módulo es `q·d` con q primo ≥ x^{0,2545}, y el Teor. 1.7 necesita que **los coeficientes del módulo entero** sean triplemente factorizables. Con q fijo no lo son, factorice como factorice λ. La versión por módulo de Lichtman (Prop. 6.1, «as in the triply well-factorable case») da el nivel ϑ(t₁) con t₁ = mayor primo del módulo = t, es decir **L₁(t) < 0,509**, que es exactamente lo que §7.6 ya decía. Me contradije con §7.6.
- **El precio correcto.** La triple factorizabilidad solo sirve vía Maynard III, Teor. 1.2, donde q **sí** cabe en la caja 1 (hasta t ≤ c − (B₂+B₃) ≈ 0,389, toda la banda). Daría nivel 1/2 + δ en toda [T, η]:
  - ganancia en m₀ en **[0,00217312; 0,00217318]** (δ = 0,00099, enteros exactos con el port de 74e1148); con δ → 1/1000, [0,00219492; 0,00219499];
  - m₀: 0,0026817 → 0,0048548 (**×1,81**, no ×52,8); s₁: 0,0017 → **0,0031** [N].
- **Consecuencia para §9.5.** Los «dos blancos» no son simétricos. El de criba (triple factorizabilidad con dos cajas pequeñas prescritas, x^{0,04} y x^{0,07}) vale como mucho ×1,81. El de análisis (módulos con un primo grande fijo, §7.6) es el único que mueve m₀ en serio.

**Conmutar las fibras al estilo de Chen no ayuda** (idea natural; la descarto con números). En lugar de cribar A_q con módulos q·d, se cuenta `#{(q,m): m z-rugoso, N − qm primo}` y se criba la sucesión {N − qm} con módulos d solos, sin primo fijo. Por fibra, en unidades de N/(q log²N):

- sin conmutar: `2/(c − t)`;
- conmutada, con la **mejor** cota superior posible para primos (Brun–Titchmarsh, 2/log D′): `2ω(u)/(α c′)`, con u = (1−t)/α ∈ [5,615; 6,627] y α = 9/80, donde ω(u) = e^{−γ}(1 ± 1/4000) (holgura certificada en b75309e).

| t | 0,25445 | 0,27 | 0,30 | 0,33 | 0,35 | 0,36833 |
|---|---|---|---|---|---|---|
| cociente conmutada/sin conmutar (c = c′ = 1/2) | 2,450 | 2,295 | 1,996 | 1,696 | 1,497 | **1,314** |
| c′ necesario para empatar | 1,225 | 1,148 | 0,998 | 0,848 | 0,748 | **0,657** |

Conmutar es **peor en toda la banda**, al menos un 31 %. Empatar en el borde superior exigiría c′ ≥ 0,657 > 153/256. El motivo es de fondo: la cota superior de primos en {N − qm} topa con el factor 2 de Brun–Titchmarsh, que **es** la paridad otra vez.

Verificador: `numerico/precio_triple_y_conmutacion_fibras_claude_code.py`; salida: `numerico/resultados/20261215_precio_triple_conmutacion_claude_code.txt`.

### 9.8 Con δ pequeño el lema revive fuera de dos huecos explícitos (2026-12-15)

Encargo de Dal: seguir con el blanco de criba de §9.7. Pre-registro: addenda 1 y 2 de `notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md`, escritos antes de ver cada resultado.

**La observación que lo cambia.** §9.3 trabajó con δ = 0,00099, y ahí la región de Maynard es una cuña finísima: 40δ ≈ 0,0396 queda pegado a 1/20 − 7δ ≈ 0,0431. Con δ menor la región es **ancha**. B₂ ∈ (40δ; 1/20 − 7δ) y B₂ + B₃ ∈ (1/10 + 12δ; 1/10 − 4δ + 0,4B₂). Basta entonces con que (s₂, s₃) caiga dentro, y no hace falta precisión ε₀. La ventana de necesidad de §9.3 era propia de δ = 0,00099 y no se aplica.

**Dos obstrucciones en forma cerrada [T, obstáculo del método].** Sea β₂ = 1/20 − 7δ (tope de la caja 2) y κ = L − 1/10 − 12δ, una cota estricta de la capacidad de la caja 1 para d (porque B₂ + B₃ > 1/10 + 12δ). La caja 3 admite como mucho un primo mayor que β₂, porque B₃ < 1/10 − 28δ < 2β₂.

- **G₂(δ) = (7/20 − 17δ; 7/20 + 22δ).** Tomo dos primos y ∈ (max(β₂, κ); L/3), en el soporte porque 3y < L, y completo de forma voraz hasta ε₀ ≤ δ. Ninguno cabe en la caja 2 y no caben juntos en la caja 3, así que uno va a la caja 1, donde no cabe porque y > κ. El intervalo de y es no vacío exactamente cuando t ∈ G₂(δ).
- **G₄(δ) = (1/4 − 29δ; 1/4 + 36δ).** Tomo cuatro primos y ∈ (max(β₂, κ/3); L/5), en el soporte porque 5y < L (condiciones m = 1 y m = 3). La caja 2 no admite ninguno, la 3 uno y la 1 dos (3y > κ): caben 3 de 4. G₄ corta la banda solo si δ > (T − 1/4)/36 ≈ 0,000124.
- Con k = 3 primos las condiciones son incompatibles; con k ≥ 5, 7y < L las saca de la banda.

**Comprobación [N].** El decisor exacto confirma las fórmulas en 30 configuraciones explícitas, dentro y fuera de cada hueco, con δ ∈ {1, 2, 3, 5}·10⁻⁴: los bordes coinciden a menos de δ, sin discrepancias.

**Barrido a fondo** (`empaquetado_delta_claude_code.py`; 45 valores de t, 800 muestras por t, escalada sobre la holgura exacta desde la escalera, paseo aleatorio). La factibilidad la certifican heurísticas con una partición explícita comprobada en enteros; si fallan, decide la DP de ayer sin cambios.

| δ | muestras fuera de G₂ | fallos fuera de G₂ | dónde | escalera dentro de G₂ | holgura mínima de la escalada desde la escalera, fuera de G₂ |
|---|---|---|---|---|---|
| 0,0005 | 28 800 | 7 | t ≤ 0,2601, dentro de G₄ = (…; 0,268) | falla en los 9 puntos | ≥ 0,52δ |
| 0,0003 | 31 200 | 3 | t ≤ 0,2573, dentro de G₄ = (…; 0,2608) | falla en los 6 | ≥ 0,66δ |
| 0,0002 | 32 000 | 0 | — (pero G₄ = (…; 0,2572) **sí** falla: ver abajo) | falla en los 5 | ≥ 0,55δ |
| 0,0001 | 32 800 | 0 | — (G₄ fuera de la banda) | falla en los 4 | ≥ 0,80δ |

**Aviso de método.** Con δ = 0,0002 el muestreo no encontró ningún fallo en [T; 0,2572), pero la configuración explícita de G₄ falla ahí: **el azar se pierde las obstrucciones estructuradas**. Por eso los «cero fallos» de la tabla son evidencia débil, y la conjetura de abajo necesita demostración.

**Contabilidad del pre-registro.**
- Addendum 1: LEMA(δ) en la banda completa queda **refutado** para todos los δ probados, por G₂.
- Addendum 2, H_hueco con G₂ solo: **refutada** para δ = 0,0005, 0,0003 y 0,0002, por G₄. Sobrevive para δ = 0,0001.
- G₄ lo derivé tras el contraejemplo de una prueba rápida (semilla 1, 40 muestras) y **antes** de leer el barrido a fondo, que luego cayó dentro de él. Es post hoc respecto a la primera prueba y predictivo respecto a la segunda.
- Con δ = 0,0007 el barrido v1 (`20261215_barrido_delta_v1_claude_code.txt`) ya dio un fallo de tipo cuña en t = 0,31139, fuera de G₂ ∪ G₄. El umbral δ₀ está en [0,0005; 0,0007).

**Conjetura P(δ) [N].** Para 0 < δ ≤ 0,0005, todo d del soporte superior de Rosser de nivel x^{c−t} con q·d > x^{1/2} se empaqueta en las cajas del Teor. 1.2 de Maynard para todo t ∈ [T, η] \ (G₂(δ) ∪ G₄(δ)).

**Ganancia [N dado P(δ)],** en las fibras de la banda buena y con nivel 1/2 (BV) en los huecos. Cada fibra elige su nivel, así que excluir los huecos es legítimo. Enteros exactos con el port de 74e1148:

| δ | banda buena | ganancia en m₀ | m₀ | s₁ |
|---|---|---|---|---|
| 0,0001 | [0,25445; 0,34830] ∪ [0,35220; 0,36833] | [0,00021065; 0,00021072] | ×1,079 | 0,00183 |
| 0,0002 | [0,25720; 0,34660] ∪ [0,35440; 0,36833] | [0,00039389; 0,00039394] | ×1,147 | 0,00194 |
| 0,0003 | [0,26080; 0,34490] ∪ [0,35660; 0,36833] | [0,00054597; 0,00054602] | ×1,204 | 0,00204 |
| 0,0005 | [0,26800; 0,34150] ∪ [0,36100; 0,36833] | [0,00075823; 0,00075828] | **×1,283** | **0,00217** |

**No entra en el presupuesto** mientras P(δ) no esté demostrada. Y aun demostrada sería una mejora modesta, de 0,0017 a 0,0022 en la tolerancia de paridad. H_λ(s) sigue siendo imprescindible. **No se demuestra Goldbach.**

**Siguiente paso.** Demostrar P(δ). Las obstrucciones vienen todas de contar primos mayores que el tope de alguna caja, y la región ancha no pide precisión fina. Eso sugiere un argumento por casos sobre el número de primos mayores que β₂, con la densidad de subsumas (escalera con holgura ε₀) para el resto. Y localizar δ₀ con δ = 0,0006.

Verificadores: `numerico/empaquetado_delta_claude_code.py`, `numerico/obstrucciones_g2_g4_claude_code.py`; salidas: `numerico/resultados/20261215_barrido_delta_v1_claude_code.txt` (generada por una versión intermedia de `empaquetado_bv_maynard_claude_code.py`, cuyo código pasó íntegro a `empaquetado_delta_claude_code.py`; el script de ayer se restauró a su hash 3ff16cae…), `20261215_hueco_delta_claude_code.txt`, `20261215_obstrucciones_g2_g4_claude_code.txt`.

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

## Fuentes

- Rama `claude-code/estado-arte-dic2026`:
  - 342af0a (Prop. I, Prop. S, 𝒲'', E1/E2);
  - 323036d (criterio localizado Λ^{(z)});
  - 0dc3e97 (B.2).
- 0fe600d: cadena con pesos por cajas, m₀ = 0,0026817, niveles ≤ 153/256.
- W. B. Jurkat, H.-E. Richert, *An improvement of Selberg's sieve method I*, Acta Arith. 11 (1965): funciones f, F de la criba lineal.
- E. Bombieri, J. B. Friedlander, H. Iwaniec, *Primes in arithmetic progressions to large moduli*, Acta Math. 156 (1986): nivel 4/7 con residuo fijo.
- J. Maynard, *Primes in arithmetic progressions to large moduli I–III* (2020): nivel 3/5 con pesos triplemente bien factorizables.
- K. Matomäki, M. Radziwiłł, *Multiplicative functions in short intervals*, Ann. of Math. 183 (2016).
- J. D. Lichtman, «Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier», arXiv:2309.08522 (2023): envolvente (6.2), L₁(t).
- É. Fouvry, H. Iwaniec, *Primes in arithmetic progressions*, Acta Arith. 42 (1983).
- Y. Zhang, *Bounded gaps between primes*, Ann. of Math. 179 (2014); D. H. J. Polymath, *New equidistribution estimates of Zhang type*, Algebra & Number Theory 8 (2014).
- Verificador: `numerico/paridad_kappa_minorante_claude_code.py`; salida: `numerico/resultados/20261213_paridad_kappa_minorante_claude_code.txt`.
- §8:
  - LUMINA IA, commit 74e1148 (`LI_fibras_grandes_nivel_condicional.md`).
  - R. Li, *Primes in arithmetic progressions to large moduli with multilinear weights*, arXiv:2611.29075v2 (math.GM): Teor. 1.1, 1.3, §2 (16), tabla 1, declaración de IA.
  - J. D. Lichtman, arXiv:2309.08522: Teor. 1.7, Teor. 1.8, Prop. 3.1, 3.2 y 5.2, §6.
  - J. Maynard, *Primes in arithmetic progressions to large moduli III: uniform residue classes*, arXiv:2006.08250: Teor. 1.1–1.3.
  - R. C. Baker, G. Harman, *Shifted primes without large prime factors*, Acta Arith. (1998): región citada según la tabla 1 de Li.
  - Verificadores: `numerico/canje_74e1148_port_claude_code.py`, `colocacion_lichtman52_claude_code.py`, `configs_lisas_claude_code.py`, `configs_robustas_claude_code.py`, `empaquetado_maynard3_claude_code.py`; salida: `numerico/resultados/20261214_primer_blanco_74e1148_claude_code.txt`.
- §9:
  - J. Maynard, arXiv:2006.08250, Teor. 1.2, leído **verbatim** en ar5iv el 2026-12-14: las sumas son sobre `q_i ≤ Q_i`, con `Q₁Q₂Q₃ = x^{1/2+δ}`, `0 < δ < 1/1000`, sup sobre `(b,q₁q₂)=1` fuera de la suma en q₃ y sup sobre `a ≡ b (mod q₁q₂)` dentro; sin condición de coprimalidad ni de lisura sobre los q_i, y sin pesos.
  - J. Maynard, *Primes in arithmetic progressions to large moduli II: well-factorable estimates*, arXiv:2006.07088, §1 y §9: definiciones 1 y 2 (bien factorizable y triplemente bien factorizable), la variante de Iwaniec de los pesos de la criba β, y la frase sobre la criba lineal (β=1) que **no** es triplemente bien factorizable; `D⁺(D) = {p₁⋯p_r : p₁⋯p_{2j} p_{2j+1}³ ≤ D}`.
  - J. D. Lichtman, arXiv:2309.08522: Teor. 1.7 (ϑ = (5−4θ)/(8−6θ) = 66/107 con |a| < x^ε; **ϑ₁ = (5−θ)/8 = 153/256 con |a| < x^{1+ε}**, para pesos triplemente bien factorizables), definiciones 1.3 y 1.4, nota al pie de §2 y §6.1 (pesos modificados λ̃±, soporte 𝒟^well con exponente 2), Prop. 6.1 (nivel variable ϑ(t₁), que es la L₁(t) de §7.3).
  - H. Iwaniec, *A new form of the error term in the linear sieve*, Acta Arith. 37 (1980), y Friedlander–Iwaniec, *Opera de Cribro*, §12.4 y §12.7: **no verificados de primera mano** (no están en arXiv); se citan tal como los citan Maynard II y Lichtman.
  - Verificadores: `numerico/empaquetado_bv_maynard_claude_code.py`, `numerico/control_contraejemplo_claude_code.py`; salida: `numerico/resultados/20261214_empaquetado_bv_maynard_claude_code.txt`; pre-registro: `notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md`.
