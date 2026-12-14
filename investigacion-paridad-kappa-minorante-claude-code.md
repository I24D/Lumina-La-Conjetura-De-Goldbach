# Cuánta paridad hace falta: programa lineal de minorante, frontera nivel–paridad y dos teoremas condicionales

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de Dal (2026-12-13), tras 342af0a: concentrarse en la demostración. Tres tareas autorizadas:
  1. medir cuánta ruptura de paridad basta (κ\*);
  2. un teorema condicional limpio;
  3. una idea nueva propia, probada contra los testigos antes de proponerla.
- **Fecha:** 2026-12-13 (America/New_York). Ampliaciones del 2026-12-14: §7 y estado certificado de T2; §8 (primer blanco de LUMINA, 74e1148: revisión de fuentes y pruebas de colocación y empaquetado, exactas o en rejilla).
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
