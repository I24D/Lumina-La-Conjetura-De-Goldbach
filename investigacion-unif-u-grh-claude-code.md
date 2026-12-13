# UNIF-U en la geometría reducida: GRH cierra (89.8) para c < c*, y el mapa exacto de lo que falta

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-12 (America/New_York).
- **Encargo de Dal:** «continúa con la demostración».
- **Método:** análisis sobre los docs 89, 90, 91, 92, 93, 94, 100, 152 y 159, más dos controles numéricos con criterio escrito antes de correr.
  - Script: `numerico/unif_u_grh_claude_code.py` (sha256 `c586b9c9…`).
  - Salida: `numerico/resultados/20261212_unif_u_grh_claude_code.txt` (sha256 `f5908ffe…`; G1 PASS, G2 FAIL, ver §6).
- **Etiquetas:**
  - [T] demostrado aquí;
  - [T-sketch] demostración esbozada, con el paso pendiente señalado;
  - [C: H] condicional a la hipótesis H;
  - [N] numérico;
  - [P-rev] propuesta pendiente de revisión;
  - [L] literatura.
- **Estado:** PROPUESTA. No es revisión independiente (regla 4: mismo usuario de Windows).
- **Sin numeración:** el clon git no está en esta máquina y no puedo comprobar el siguiente número libre.
- **Frentes ajenos:** no se editan. Las correcciones a los docs 89, 91, 94, 100, 152 y 159 van como objeciones en §5.
- **GRH:** su estado es [L]: prueba de Alpöge–Claude en Lean, 20/11/2026 (ver `investigacion-estado-arte-dic2026-claude-code.md` §1.1). Aquí se usa como hipótesis explícita [C: GRH].

---

## 0. Resultado en una página

1. **[C: GRH] El LEMA UNIF-U (89.8) vale para todo A = Qu ≤ N^c con c < c\* = 0,039884** (Teorema 1). Usa la geometría en la que el doc 89 §3 calculó c\*: log D_A = (1/2 − c)·log N.
   - El resto es ≪ (N/A)(log N)^{2−B}, que es o((N/A)/log²N) para B > 4.
   - Con la cola ℬ_A [P-rev] (§2.2), la cota inferior de Chen por A es uniforme hasta N^c.
2. **El doc 89 §4 y el doc 91 §4 descartaron GRH por un conteo erróneo.** Contaron A·D_A módulos en vez de D_A, y usaron el nivel sin reducir. Con los dos arreglos, GRH puntual basta sin segundo momento.
3. **[T-sketch] La hipótesis mínima es mucho más débil que GRH** (Teorema 2). Basta una franja libre de ceros de ancho w > 2c, solo para conductores ≤ N^{2c+o(1)}.
   - Los conductores grandes se controlan **incondicionalmente** con una gran criba torcida, siempre que se use la geometría reducida.
   - Esto confirma, con la constante exacta 2c, la «franja de ancho ~c» del doc 91 §0.
4. **[P-rev] Incondicional:** con el teorema de densidad de Gallagher, la uniformidad pasa del rango polilog (doc 89 Prop. 89.1) a A ≤ exp(κ·log N/log log N). Se excluye una sola familia excepcional, la de un posible cero de Siegel (Corolario 2).
5. **[T-sketch] En la geometría completa** (D_A = (N/A)^{1/2}/polylog, la que hace falta para c ≥ c\*), GRH reduce todo el problema a una banda de conductores (Proposición 3):
   - h ∈ (N^{1/2}/(A·L⁶), (N/A)^{1/2}/L^{C0}].
   - Ahí, tanto GRH puntual como la gran criba pierden exactamente √A. Ese es el único sitio donde el frente Gram/segundo factor (docs 94–159) hace falta.
6. **Nada de esto toca la paridad.** UNIF-U no separa las capas C_k y C_{k+1} (doc 93 §6 (b2)). **Goldbach sigue abierta.**

---

## 1. Marco: lo que fijan los docs 89, 90 y 94

Notación: L = log N; A = Qu con rad(u) | Q; Q es producto de k−1 primos que no dividen a N, así que A/φ(A) = O_k(1) (doc 94 §0).

- **Máquina de Chen por A (doc 89 §1).**
  - a_A(v) = Λ(N − Av) para v < X_A = N/A, con (v, Q) = 1.
  - Parámetros: z_A = X_A^{1/10}, y_A = X_A^{1/3}.
  - Resto de switching: R_B(A) = Σ_s Σ_{d<D_A/s} λ_d(s)·E(N; Asd, N), donde s es primo en [z_A, y_A).
  - Resto de la criba inferior: R_S(A) = Σ_{d<D_A} λ_d^−·E(N; Ad, N).
  - E(N; q, N) = ψ(N; q, N) − ψ(N)/φ(q).
- **Geometría reducida (doc 89 §3(a), doc 90 (I1)).**
  - Para que los módulos Asd quepan en BV, se toma C0 creciente. Equivale a D_A = N^{1/2}/(A·L^B), es decir, log D_A = (1/2 − c)·log N.
  - **En esa geometría se calcularon (89.5), (89.6) y c\* = 0,039884.**
  - El doc 90 (I2) identifica lo que falta en ella: «pequeñez relativa», una cota del resto con el factor 1/A.
- **Objetivo (89.8):** R ≪ (N/A)/L²·o(1).
- **Soporte (doc 94 §0):** m = sd, con s primo en [z_A, y_A) y d ∈ V⁺(D_A/s) z_A-suave, cuadrado-libre, (sd, AN) = 1.
  - #M_A ≤ Σ_s D_A/s ≤ (log(10/3) + o(1))·D_A.
  - **El número de módulos es ≍ D_A, no A·D_A.** El doc 93 Prop. 93.5 ya lo había corregido para la ruta de Cauchy.
- **Descomposición por conductor (doc 94 §1, [T]).**
  - Todo carácter primitivo que contribuye tiene conductor r = a·h, con a | A, (h, AN) = 1, h cuadrado-libre y h | m.
  - Su coeficiente es K_A(h) = φ(A)^{−1}·Σ_{m∈M_A, h|m} b_A(m)/φ(m), con |K_A(h)| ≪ L/(φ(A)·φ(h)) (doc 94 §3).

---

## 2. Teorema 1 [C: GRH]

**Teorema 1.** Sea c\* = 0,039884 (doc 89 (89.7)), sea 0 < c < c\*, y sea B > 4. Supóngase GRH para las funciones L de Dirichlet. Para todo N par grande y todo A = Qu ≤ N^c en la geometría reducida D_A = N^{1/2}/(A·L^B):

```text
|R_S(A)| + |R_B(A)|  <<_k  (N/A)·L^{2−B}  =  o( (N/A)/L² ),
```

uniformemente en A. En particular vale (89.8).

### 2.1 Prueba

1. **Cota GRH puntual.** Bajo GRH, para q ≤ N y (a, q) = 1 se tiene |ψ(N; q, a) − ψ(N)/φ(q)| ≪ N^{1/2}·L² (Davenport, *Multiplicative Number Theory*, cap. 20).
   - En la geometría reducida, todo módulo cumple q = A·m ≤ A·D_A = N^{1/2}/L^B < N, y (Am, N) = 1 por construcción.
   - Luego |E(N; Am, N)| ≪ N^{1/2}·L² para todo módulo del soporte.
2. **Conteo.**
   - Los pesos cumplen |λ| ≤ 1.
   - Cada m = sd tiene a lo sumo O(1) representaciones: s es el único factor primo de m que puede ser ≥ z_A (doc 94 §0).
   - Hay ≤ (1 + log(10/3) + o(1))·D_A módulos entre R_S y R_B.
3. **Suma:**
   - |R_S| + |R_B| ≪ D_A·N^{1/2}·L² = (N^{1/2}/(A·L^B))·N^{1/2}·L² = (N/A)·L^{2−B}.
   - Con B > 4, esto es (N/A)/L² · L^{4−B} = o((N/A)/L²). □

**Por qué la geometría reducida es exactamente la que hace falta.**
- El término principal por módulo es ψ(N)/φ(Am) ≍ X_A/m: el número de primos es de tamaño X_A = N/A.
- El error GRH por módulo es √N, no √X_A: los primos tienen tamaño N.
- Sumando sobre m < D: D·√N contra X_A/L². Esto exige D ≤ N^{1/2}/(A·L⁴): el nivel reducido, y no el natural X_A^{1/2} = N^{1/2}/A^{1/2}.
- La asimetría √A entre el tamaño de los primos y la longitud de la sucesión es lo que la reducción compensa, y lo compensa exactamente.

### 2.2 La cola ℬ_A [P-rev]

- ℬ_A = {N − A·p₁p₂p₃ : p₁p₂p₃ < X_A, con las condiciones de Chen}.
- Cribarla por d pide contar casi-primos m = p₁p₂p₃ < X_A en la clase m ≡ N·Ā (mod d).
- **La longitud natural es X_A, y A solo entra en el residuo.** Por eso BV para convoluciones de tipo p₁p₂p₃, con nivel X_A^{1/2}/L^{B′}, da un error ≪ X_A/L^{A′}. Es relativo al término principal ≍ X_A/L² y uniforme en el residuo, por el máximo sobre a.
- Es la transferencia del doc 88 Prop. 88.8 con X_A en lugar de X. El nivel reducido D_A = X_A^{1/2}/(√A·L^B) está por debajo de X_A^{1/2}, así que cabe con holgura.
- **Pendiente de revisión:** comprobar que el término de cola de (89.6), con su factor 1/(1−c), usa un nivel ≤ X_A^{1/2}. Con GRH hay además una ruta directa por Perron, que no detallo.

### 2.3 Pre-criba (v, Q) = 1

- La condición se impone por inclusión-exclusión sobre e | Q. Hay 2^{k−1} divisores, así que la constante depende solo de k.
- Los módulos pasan a ser A·e·m ≤ A·Q·D_A. Bajo GRH, la cota puntual N^{1/2}·L² sigue valiendo: es uniforme en q ≤ N, y para q > N, |E| ≪ log log N.

**Corolario 1 [C: GRH] + [P-rev por §2.2].** Para c < c\*, la cota inferior de Chen por A es positiva con balance Bal(c) > 0, uniformemente en A = Qu ≤ N^c:
- el doc 89 §2 extendido desde el rango polilog hasta N^c;
- en particular, uniforme en el selector Q ≤ N^c (doc 81).

---

## 3. Hipótesis mínima e incondicional parcial

### 3.1 Gran criba torcida

**Lema 2.1 [T-sketch].** Sea χ_a primitivo mod a, con a ≤ N^{1/9}. Para 1 ≤ H ≤ N^{1/2}:

```text
Σ_{H<h≤2H, (h,a)=1} (1/φ(h)) Σ*_{χ_h mod h} |ψ(N, χ_a·χ_h)|  <<  ( N/H + a^{1/2}·N^{5/6} + N^{1/2}·H )·L⁴.
```

*Esbozo:*
- Es la prueba de Bombieri–Vinogradov en la forma de Vaughan (Davenport cap. 28) con los coeficientes torcidos por χ_a.
- Las sumas de tipo II usan la gran criba en la variable χ_h; el giro por χ_a entra en los coeficientes y no cambia nada.
- Las de tipo I usan Pólya–Vinogradov para el conductor a·h. De ahí, y solo de ahí, sale el factor a^{1/2}.
- **Pendiente:** escribir el paso de tipo I con las elecciones U = V de Vaughan. Si el factor a^{1/2} es pesimista, mejor: solo hace falta A ≤ N^{1/9}.

### 3.2 Teorema 2 [T-sketch]

**Hipótesis ZF(w, T).** Ninguna L(s, χ) con χ primitivo de conductor ≤ T tiene ceros con Re s > 1 − w y |Im s| ≤ N.

**Teorema 2 [T-sketch].** Sea 0 < c < min(c\*, 1/9). Supóngase ZF(w, N^{2c}·L⁹) con w > 2c. Entonces vale el Teorema 1, es decir, (89.8) en la geometría reducida uniformemente en A ≤ N^c.

*Esbozo:*
- Se parte la suma de doc 94 §1 según la parte nueva h, en h > H₀ y h ≤ H₀, con H₀ = A·L⁹.
- **(i) Parte grande, h > H₀.**
  - Hay a lo sumo Σ_{a|A} φ(a) = A pares (a, χ_a).
  - Por el Lema 2.1, sumado en bloques diádicos hasta D_A, la parte grande es ≪ (L/φ(A))·A·(N/H₀ + A^{1/2}·N^{5/6} + N^{1/2}·D_A)·L⁵.
  - Con D_A = N^{1/2}/(A·L^B), B ≥ 9 y A ≤ N^{1/9 − ε}, esto es ≪ N/(A·L^{2+δ}).
  - **Esta parte es incondicional.**
- **(ii) Parte pequeña, h ≤ H₀.**
  - El conductor es a·h ≤ A·H₀ = N^{2c}·L⁹.
  - Por la fórmula explícita truncada en T = N y ZF(w), |ψ(N, χ)| ≪ N^{1−w}·L².
  - La parte pequeña es ≪ (L/φ(A))·Σ_{a|A} Σ_{h≤H₀} φ(ah)/φ(h)·N^{1−w}·L² ≪ A·L¹²·N^{1−w}.
  - Esto es ≪ N/(A·L^{2+δ}) si y solo si A²·L^{14+δ} ≪ N^w, lo que vale cuando w > 2c. □

**Lectura.**
- En la geometría reducida, **todo el obstáculo incondicional está en los conductores ≤ N^{2c}**, y lo que se necesita es un ahorro de potencia N^{−2c} en promedio sobre ellos.
- La región de Vinogradov–Korobov da un ancho ≍ L^{−2/3}, mientras que aquí hace falta 2c fijo. El doc 91 §5 mide esa distancia (16–190×) y se sostiene.

### 3.3 Corolario 2 [P-rev]

**Enunciado.** Sin hipótesis, existe κ > 0 absoluta tal que (89.8) vale, en la geometría reducida, para todo A = Qu ≤ exp(κ·log N/log log N), salvo un caso:
- si existe un carácter excepcional χ₁ de conductor q₁ ≤ A²·L⁹;
- y A comparte con q₁ un factor a₁ tal que q₁/a₁ ≤ L^{3+δ}.

*Esbozo:*
- La parte (i) del Teorema 2 es incondicional.
- Para la parte (ii), el teorema de densidad de Gallagher (Invent. Math. 11 (1970), Thm. 7) da Σ_{q≤T} Σ*′_χ |ψ(N, χ)| ≪ N·exp(−c₁·log N/log T), con T ≤ N^b y omitiendo el excepcional.
- Con T = A²·L⁹, los pesos ≤ L/φ(A) y A/φ(A) = O_k(1), hace falta exp(−c₁·log N/log T) ≤ L^{−3−δ}. Eso da log A ≤ κ·log N/log log N.
- El carácter excepcional χ₁ = χ_{a₁}·χ_{h₁} aporta ≤ (L/(φ(A)·φ(h₁)))·N. Es inocuo si φ(h₁) ≥ L^{3+δ}·A/φ(A).
- **Pendiente:** verificar el enunciado exacto de Gallagher (rango de T y forma de la cota). Por eso lo marco [P-rev].

**Alcance.** Va más allá del rango polilog del doc 89 Prop. 89.1, pero sigue siendo N^{o(1)}. No da el selector Q ≤ N^θ con θ fijo; eso solo lo da GRH (Teorema 1) o ZF(2c) (Teorema 2).

---

## 4. Geometría completa: dónde vive el frente Gram [T-sketch]

En la geometría completa, D_A = (N/A)^{1/2}/L^{C0} con C0 fijo, el balance es Bal(0) para todo c. Es la geometría que haría falta para c ≥ c\*.

**Proposición 3 [T-sketch].** Supóngase GRH. En la geometría completa, la parte del resto con parte nueva h fuera de la banda

```text
ℋ_A := ( N^{1/2}/(A·L⁶) ,  (N/A)^{1/2}/L^{C0} ]
```

es o((N/A)/L²) para todo c < 1/2. Dentro de la banda, tanto GRH puntual como la gran criba dan ≍ N/(√A·L^{C0−3}): pierden exactamente √A.

*Esbozo:*
- **h ≤ N^{1/2}/(A·L⁶):** GRH puntual, igual que en el Teorema 1, da ≪ (L/φ(A))·A·H·N^{1/2}·L² ≪ H·N^{1/2}·L³ = N/(A·L³) = o(N/(A·L²)).
- **Sobre la banda:** el Lema 2.1 da N^{1/2}·H. En el extremo superior, H = (N/A)^{1/2}/L^{C0}, eso vale N/(√A·L^{C0}). GRH puntual da lo mismo.

**Consecuencias:**
- El bloque «h pequeño, a grande» del doc 94 §3, que el doc 94 deja en el bloque grande, **queda cerrado bajo GRH para c < 1/2**: es ≪ R₀·N^{1/2}·L³ = o(N/(A·L²)).
- La sensibilidad a Siegel (doc 92 Prop. 92.5, doc 93 §5) es irrelevante bajo GRH.
- El frente Gram/segundo factor (docs 94–159) es necesario **solo** para la banda ℋ_A, y **solo** si se quiere c ≥ c\* o el balance completo.
  - En la banda hace falta cancelación entre los φ(ah) caracteres de un mismo conductor. Es el fenómeno que el doc 152 §2 describe con datos.
  - Ninguna cota por carácter, ni siquiera GRH, lo da.

---

## 5. Objeciones a docs ajenos (no se editan)

1. **Doc 89 §4 («GRH en el peor caso por módulo da … N·√A·polylog, PEOR que BV»).**
   - La suma tiene m < D_A, no m ≤ A·D_A: los módulos son A·m con m = sd < D_A.
   - Además, en la geometría del propio §3 del doc 89 (log D_A = (1/2 − c)·log N), GRH da (N/A)·L^{2−B} (Teorema 1).
   - El lema (89.8) pasa de [N] a [C: GRH] en el rango c < c\*.
2. **Doc 90 (I2) y doc 91 §4 («GRH por q tampoco rescata: ratio N^{3c/2}(ln N)^4»).**
   - Ese cociente cuenta A·D_A módulos con D_A sin reducir.
   - Con el conteo correcto (≍ D_A) y el nivel reducido, el cociente es ≍ L^{4−B} → 0.
   - En los términos del doc 90: GRH aporta (I2) exactamente en la geometría donde (I1) ya estaba resuelto.
3. **Doc 91 §0 y §5 («franja de ceros de ancho ~c»).** Se **confirma**, con tres precisiones (Teorema 2):
   - el ancho es 2c + ε;
   - solo para conductores ≤ N^{2c+o(1)};
   - solo en la geometría reducida.
   - En la geometría completa ninguna franja basta usada puntualmente: haría falta w ≥ 1/2 + c/2, imposible. Y la gran criba pierde √A (Proposición 3).
4. **Docs 92–93.**
   - El segundo momento a residuo fijo (92.1′) **no hace falta** en la geometría reducida: GRH puntual basta.
   - El veredicto del doc 93 §5 («UNIF-U-2M-R es más fuerte que GRH») sigue en pie, pero deja de ser el cuello de botella para c < c\*.
5. **Doc 94 §3.** El bloque «h pequeño, a grande» queda cerrado bajo GRH para c < 1/2 (Proposición 3).
6. **Doc 100 §5 (ruta BV, que exige W_max ≪ N^{0,42}/ln⁵N) [T].** La ruta muere asintóticamente.
   - H_A ⊇ M_A, porque cada m del soporte es cuadrado-libre y coprimo con AN. Por tanto W_max ≥ W_1 ≥ |H_A| − R₀.
   - **#M_A ≫_ε D_A^{1−ε}.** Se construyen d con j primos en [T^δ, 2T^δ], T = D_A/s y (j+2)·δ < 1.
     - La condición de V⁺, p_ℓ²·p₁⋯p_ℓ < T para ℓ impar, se cumple porque 2^{ℓ+2}·T^{(ℓ+2)δ} < T.
     - Los primos son < z_A porque T^δ ≤ X_A^{0,4δ} < X_A^{1/10} para δ < 1/4.
     - El conteo da ≫_δ D_A^{1−3δ}/L^{O(1/δ)}.
   - Con A = 3, eso es N^{1/2−ε} ≫ N^{0,42}.
7. **Docs 152 y 159 (escalera con z fijo).** Con z fijo, la propia cota GRH-por-carácter del doc 152 §2 ya cumple el requisito.
   - Esa cota es Σ_c ≤ 3·L²·Σ_{r alto} φ(r).
   - Con z fijo, d recorre divisores de P(z), un conjunto de tamaño O_z(1). Luego Σ φ(r) ≪_z A·Σ_{s<y} s ≪_z A·X^{2/3}/L.
   - Queda Σ_c ≪_z A·X^{2/3}·L = o(N/L³): el requisito corregido de mi informe del 12/12 (§5), con o(·) según la errata E4.
   - **Consecuencia:** con z fijo la escalera no puede confirmar ni refutar nada asintótico. La constante depende de z (2^{π(z)}·P(z)); el contenido está en z creciente, es decir, en la banda ℋ_A.

---

## 6. Verificación numérica (control finito, no evidencia asintótica)

Criterios escritos en el docstring del script antes de correrlo. Salida sin editar en `numerico/resultados/20261212_unif_u_grh_claude_code.txt` (12,4 s).

- **G1, escala de la cota puntual [N]: PASS.**
  - Se calcula max_q |E(N; q, N)|/(√N·ln²N) sobre 3 ≤ q ≤ 3000 con (q, N) = 1.

  | N | #q | máximo | mediana |
  |---|---:|---:|---:|
  | 10⁷ | 1199 | 1,53·10⁻³ | 1,77·10⁻⁴ |
  | 2²⁴ | 1499 | 2,63·10⁻³ | 1,59·10⁻⁴ |
  | 9699690 | 508 | 1,19·10⁻³ | 1,68·10⁻⁴ |

  - Compatible con la escala GRH, con mucho margen. No dice nada asintótico.
- **G2, tabla de exponentes de las cuatro variantes [N]: FAIL según el criterio pre-registrado.**
  - Variantes:
    - V1: nivel completo, A·D_A módulos (doc 91 §4);
    - V2: nivel completo, D_A módulos;
    - V3: nivel reducido, A·D_A módulos;
    - V4: nivel reducido, D_A módulos (este documento).
  - Resultados:
    - V4 < 1 en todos los puntos: log₁₀ del cociente entre −1,10 y −3,02.
    - En N = 10¹⁰⁰⁰ fallan V1, V2 y V3, como predice el análisis.
    - Pero el criterio exigía que V1, V2 y V3 fallaran ya en N = 10¹⁰⁰. Con c = 0,02, en N = 10¹⁰⁰ se tiene √A = 10 y A = 100 frente a ln N ≈ 230, así que V2 y V3 aún no fallan.
  - **El criterio estaba mal calibrado.** Lo registro como FAIL y no lo cambio a posteriori.
  - G2 es álgebra de exponentes, no evidencia: los cocientes son κ/L (V4), κ·√A/L (V2), A/L (V3) y A^{3/2}/L (V1).

---

## 7. Lo que no cambia

- **Paridad.** UNIF-U, condicional o no, controla restos de criba. No da una segunda relación lineal entre C_k y C_{k+1} (doc 93 §6 (b2)).
  - La identidad I_k = k·C_k + binom(k+1, 2)·C_{k+1} sigue siendo compatible con C_k = 0.
- Con GRH, el programa del selector consigue uniformidad por A hasta N^{c\*}. Sigue faltando el mecanismo que separa las capas.
- **Goldbach sigue abierta.**

## 8. Errata a mi informe del 12/12

Tras la revisión de LUMINA (recibida el 12/12 por ChatGPT y comprobada por mí), las erratas E1–E5 están en `investigacion-estado-arte-dic2026-claude-code.md` §6:
- E1: el techo del segundo momento baja a [H];
- E2: basta M_{2j} = o(X^{2j});
- E3: la identidad de §3.3 se reescribe con coeficientes restringidos al bloque;
- E4: el requisito de Σ_c debe ser o(·), con márgenes 6,38/9,25/22,10/33,99×;
- E5: arXiv:2611.09007 fue retirado (v2, 21/11/2026).

## Fuentes

- Docs del proyecto: 81, 88, 89 (§1, §3, §4), 90 (I1, I2), 91 (§0, §4, §5), 92 (§3), 93 (§4–§6), 94 (§0–§3, §6), 100 (§5), 152 (§1–§2), 159.
- H. Davenport, *Multiplicative Number Theory*, 3.ª ed., caps. 20 (GRH y ψ(x, χ)) y 28 (Bombieri–Vinogradov, forma de Vaughan).
- P. X. Gallagher, «A large sieve density estimate near σ = 1», *Invent. Math.* 11 (1970), 329–339.
- M. B. Barban, E. Bombieri y A. I. Vinogradov, vía Davenport cap. 28, para el Lema 2.1.

**Goldbach sigue abierta.**
