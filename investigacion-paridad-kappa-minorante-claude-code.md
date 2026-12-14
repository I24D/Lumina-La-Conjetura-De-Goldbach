# Cuánta paridad hace falta: programa lineal de minorante, frontera nivel–paridad y dos teoremas condicionales

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`).
- **Encargo:** de Dal (2026-12-13), tras 342af0a: concentrarse en la demostración. Tres tareas autorizadas:
  1. medir cuánta ruptura de paridad basta (κ\*);
  2. un teorema condicional limpio;
  3. una idea nueva propia, probada contra los testigos antes de proponerla.
- **Fecha:** 2026-12-13 (America/New_York).
- **Método:**
  - programas lineales (LP) exactos sobre **medidas por clase**, no sobre familias de testigos;
  - las clases son vectores de conteos de factores primos por tipos de tamaño, con las masas del modelo g por convolución tipada y Richardson, como en 342af0a;
  - funciones f, F de la criba lineal por su ecuación diferencial con retardo;
  - duales extraídos y **comprobados clase a clase**.
- **No hay experimento empírico sobre primos.** Solo integrales del modelo y LP. No hace falta prerregistro.
- **Estado por resultado:**
  - **Herramienta (§1):** el LP de minorante es una herramienta de **suficiencia** [T]. Su dual es una desigualdad puntual válida en cada entero.
  - **Mapa κ\* (§2):** [N]. Por qué cada valor es una cota en un sentido o en el otro: §1.3.
  - **Teorema T1 (§3.1):** [T dados K1–K2 y la cadena de 0fe600d]. Es el criterio localizado de 323036d escrito como hipótesis de Chowla torcida. Lo nuevo es su **optimalidad** [N]: en los niveles demostrados ningún otro test lo mejora.
  - **Teorema T2 (§3.2):** [T dados EH(3/4) para primos con residuo fijo y H_λ(s)]. El lado izquierdo del certificado es exacto en las 1759 clases y la holgura de Buchstab está certificada (LUMINA). Los segundos miembros, y con ellos las constantes, siguen siendo [N].
  - **Idea nueva (§4):** propagación del sesgo de paridad entre N vecinos [H]. **Muere** por dos razones, con testigo explícito.
- **No se demuestra Goldbach.** Las dos hipótesis de T2 están abiertas. Para un N individual no conozco ningún resultado del tipo H_λ(s) con s < 1.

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
6. **La idea de propagar el sesgo de un N excepcional a sus vecinos muere.** El acoplamiento entre N y N' pasa por pares de primos (p, p + h): su densidad 1/log N tiende a 0 y además no se conoce por debajo, porque es un problema de paridad de primos gemelos.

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

### 3.2 Teorema T2 [T dados EH(3/4) y H_λ(s); constantes [N]]

**Hipótesis.**
- **EH(3/4):** Σ_{q ≤ N^{3/4}, (q,N)=1} |π(N; q, N) − π(N)/φ(q)| ≪_A N/log^A N.
- **H_λ(s)** para los 32 tests cortos de la configuración 9+3.

**Enunciado.**

  G(N) ≥ (C₀ − C_β·s − o(1))·XV, con C₀ = 0,058025 (= 0,2896·G^g) y C_β = 1,0280.

Por tanto G(N) > 0 si s < 0,0564.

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
- Siguen numéricos [N] los segundos miembros: f, F y las masas S_m^g, T_m^g de los 32 tests. Por eso C₀ = 0,058025, C_β = 1,0280 y el umbral 0,0564 no están certificados.
- LUMINA propone encerrarlos integrando directamente en dimensión ≤ 3 con e^γω y e^γω_λ del cofactor.
- No he duplicado la dispersión de Codex. E1 y E2 de 342af0a siguen sin atacar.

---

## 6. Balance

| Resultado | Estado | Lectura |
|---|---|---|
| LP de minorante (dual = minorante puntual) | [T] | herramienta de suficiencia, no de testigos |
| Chowla simple λ·1 | [N] min G = 0 | no basta ni con tipo I perfecto |
| Régimen demostrado (ϑ ≤ 153/256) | [N]; T1 [T dado 0fe600d] | s\* = 0,001695: el criterio de 323036d es óptimo |
| Sin conmutación de Chen, ϑ ≤ 0,6 | [N] min G = 0 | Chen es el único puente |
| Frontera s\*(ϑ) | [N] | 0,0017 hasta 0,60; 0,056 en 3/4; 0,067 en 1 |
| Teorema T2 | [T dados EH(3/4) y H_λ(s)]; constantes [N] | G ≥ 0,058 − 1,028·s; certificado en 1759 clases |
| Propagación entre N vecinos | [H], muere | primos gemelos y Chowla de dos puntos |

**Primer insumo exterior, sin cambios desde 342af0a:** la paridad en el N concreto. Ahora queda cuantificado:
- 99,83 % con el tipo I de hoy;
- 94 % si el tipo I llegara a 3/4.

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
- Verificador: `numerico/paridad_kappa_minorante_claude_code.py`; salida: `numerico/resultados/20261213_paridad_kappa_minorante_claude_code.txt`.
