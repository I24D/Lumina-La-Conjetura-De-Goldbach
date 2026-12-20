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
- **Revisión 2 (12/12, tras la revisión de LUMINA del commit a6ffd7c):**
  - §2.2: la cola pasa a [T] (módulo d, longitud X_A, nivel X_A^{1/2}).
  - §3: pruebas completas del Lema 2.1, del Teorema 2, del nuevo Lema 3.1 (tipo Gallagher) y del Corolario 2, con el criterio excepcional en φ(h₁).
  - §7.1: la forma exacta de lo que falta.
  - La versión 1 está en el commit a6ffd7c.
- **Sin numeración:** el clon git no está en esta máquina y no puedo comprobar el siguiente número libre.
- **Frentes ajenos:** no se editan. Las correcciones a los docs 89, 91, 94, 100, 152 y 159 van como objeciones en §5.
- **GRH:** su estado es [L]: prueba de Alpöge–Claude en Lean, 20/11/2026 (ver `investigacion-estado-arte-dic2026-claude-code.md` §1.1). Aquí se usa como hipótesis explícita [C: GRH].

---

## 0. Resultado en una página

1. **[C: GRH] El LEMA UNIF-U (89.8) vale para todo A = Qu ≤ N^c con c < c\* = 0,039884** (Teorema 1). Usa la geometría en la que el doc 89 §3 calculó c\*: log D_A = (1/2 − c)·log N.
   - El resto es ≪ (N/A)(log N)^{2−B}, que es o((N/A)/log²N) para B > 4.
   - La cola ℬ_A también es uniforme [T] (§2.2), así que la cota inferior de Chen por A es uniforme hasta N^c.
2. **El doc 89 §4 y el doc 91 §4 descartaron GRH por un conteo erróneo.** Contaron A·D_A módulos en vez de D_A, y usaron el nivel sin reducir. Con los dos arreglos, GRH puntual basta sin segundo momento.
3. **[T] La hipótesis mínima es mucho más débil que GRH** (Teorema 2, prueba completa en la revisión 2). Basta una franja libre de ceros de ancho w > 2c, solo para conductores ≤ N^{2c+o(1)}.
   - Los conductores grandes se controlan **incondicionalmente** con una gran criba torcida, siempre que se use la geometría reducida.
   - Esto confirma, con la constante exacta 2c, la «franja de ancho ~c» del doc 91 §0.
4. **[T] Incondicional:** con la densidad libre de logaritmos de Gallagher (Lema 3.1), la uniformidad pasa del rango polilog (doc 89 Prop. 89.1) a A ≤ exp(κ·log N/log log N). Se excluye una sola familia excepcional, la de un posible cero de Siegel, con el criterio escrito en φ(h₁) (Corolario 2).
5. **[C: GRH] En la geometría completa** (D_A = (N/A)^{1/2}/polylog, la que hace falta para c ≥ c\*), GRH reduce todo el problema a una banda de conductores (Proposición 3):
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

### 2.2 La cola ℬ_A [T] (revisión 2)

- ℬ_A = {N − A·p₁p₂p₃ : p₁p₂p₃ < X_A, con las condiciones de Chen}.
- Cribarla por d pide contar casi-primos m = p₁p₂p₃ < X_A en la clase m ≡ N·Ā (mod d).
- **La longitud natural es X_A, y A solo entra en el residuo.**
- Sea 𝓜_A = {m = p₁p₂p₃ < X_A : z_A ≤ p₁ < y_A ≤ p₂ ≤ p₃, (m, N) = 1}. Para d | P(y_A), con primos que no dividen a AN, se tiene d | N − A·m ⟺ m ≡ N·Ā (mod d).
  - **El módulo es d, no A·d.** La clase N·Ā es invertible mod d.
- El resto de la criba superior está acotado por Σ_{d<D′} max_{(a,d)=1} |#{m ∈ 𝓜_A : m ≡ a (d)} − #{m ∈ 𝓜_A : (m, d) = 1}/φ(d)|.
  - Ese es el valor medio de tipo Bombieri–Vinogradov para la sucesión de Chen (Nathanson, GTM 164, cap. 10, la fuente del doc 88), aplicado con longitud X_A.
  - Da ≪ X_A/(log X_A)^{A′} para D′ = X_A^{1/2}/(log X_A)^{B′}.
  - Toma el máximo sobre la clase, así que **A no entra**.
- **Nivel que usa (89.6).** Su coeficiente de cola es el del doc 88 Props. 88.8–88.9 con X_A en lugar de X: F(s_b) con s_b = log D′/log y_A → 3/2, es decir, D′ = X_A^{1/2}/polylog. Cabe exactamente en ese valor medio.
- El término principal de la cola es ≍ X_A/L², así que el error X_A/L^{A′} es **relativo**.
- **Diferencia con el doc 88.** El doc 88 escribe los módulos como Q·d ≤ N^{1/2}. Con A = N^c eso daría A·X_A^{1/2} = (AN)^{1/2} > N^{1/2}, fuera de BV. La forma «módulo d, longitud X_A» evita el problema.
- LUMINA llegó a la misma conclusión por su cuenta: revisión del commit a6ffd7c, punto (d).
- **Estado: [T]**, módulo el valor medio de Chen citado.

### 2.3 Pre-criba (v, Q) = 1

- La condición se impone por inclusión-exclusión sobre e | Q. Hay 2^{k−1} divisores, así que la constante depende solo de k.
- Los módulos pasan a ser A·e·m ≤ A·Q·D_A. Bajo GRH, la cota puntual N^{1/2}·L² sigue valiendo: es uniforme en q ≤ N, y para q > N, |E| ≪ log log N.

**Corolario 1 [C: GRH].** Para c < c\*, la cota inferior de Chen por A es positiva con balance Bal(c) > 0, uniformemente en A = Qu ≤ N^c:
- el doc 89 §2 extendido desde el rango polilog hasta N^c;
- en particular, uniforme en el selector Q ≤ N^c (doc 81).

---

## 3. Hipótesis mínima e incondicional parcial (revisión 2: pruebas completas)

### 3.1 Gran criba torcida

**Lema 2.1 [T].** Sea χ_a primitivo mod a, y sean 2 ≤ U ≤ N^{1/3} y 2 ≤ H ≤ N^{1/2}. Entonces, con constante absoluta:

```text
S_{χ_a}(H) := Σ_{H<h≤2H, (h,a)=1} (1/φ(h)) Σ*_{χ mod h} |ψ(N, χ_a·χ)|
           <<  ( N/H + N/U^{1/2} + N^{1/2}·H + a^{1/2}·H^{3/2}·U² + H·U )·L⁴.
```

*Prueba.*
- **Preparación.** χ′ = χ_a·χ es completamente multiplicativo. Como (a, h) = 1, es primitivo de conductor a·h > 1.
- **Identidad de Vaughan** con U = V (Davenport cap. 24): ψ(N, χ′) = S₁ + S₂ + S₃ + S₄, donde
  - S₁ = Σ_{n≤U} Λ(n)χ′(n);
  - S₂ = −Σ_{t≤U²} c_t Σ_{w≤N/t} χ′(tw), con c_t = Σ_{dr=t, d≤U, r≤U} Λ(d)μ(r) y |c_t| ≤ log t;
  - S₃ = Σ_{d≤U} μ(d) Σ_{w≤N/d} χ′(dw)·log w;
  - S₄ = −Σ_{m>U, k>U, mk≤N} Λ(m)·e_k·χ′(mk), con e_k = Σ_{d|k, d≤U} μ(d) y |e_k| ≤ τ(k).
- **S₁.** |S₁| ≤ ψ(U) ≪ U. Cada h tiene a lo sumo φ(h) caracteres, así que la suma ponderada da ≪ H·U.
- **S₂ y S₃ (tipo I).**
  - Pólya–Vinogradov y sumación por partes dan |Σ_{w≤y} χ′(w)·(1 o log w)| ≪ (ah)^{1/2}·L².
  - Luego |S₂| + |S₃| ≪ U²·(aH)^{1/2}·L³ por carácter.
  - La suma ponderada sobre h ~ H da ≪ a^{1/2}·H^{3/2}·U²·L³. Solo de aquí sale el factor a^{1/2}.
- **S₄ (tipo II).** Se parte en bloques diádicos m ~ M con U < M ≤ N/U. Se toman α_m = Λ(m)·χ_a(m) y β_k = e_k·χ_a(k).
  - Como χ_a es completamente multiplicativo, χ′(mk) = (χ_a(m)χ_a(k))·χ(mk). El giro va a los coeficientes y no cambia sus normas.
  - Se aplica la gran criba bilineal con máximo sobre u (Davenport cap. 28):
    Σ_{q≤Q} (q/φ(q)) Σ*_χ max_u |Σ_{mk≤u} α_m β_k χ(mk)| ≪ (M + Q²)^{1/2}·(K + Q²)^{1/2}·‖α‖·‖β‖·log(2MK).
    Se usa con Q = 2H sobre la subfamilia h ∈ (H, 2H], (h, a) = 1, y 1/φ(h) ≤ (1/H)·(h/φ(h)).
  - Normas: ‖α‖² ≪ M·L y ‖β‖² ≪ (N/M)·L³.
  - Resultado: ≪ (1/H)·(M + H²)^{1/2}·(N/M + H²)^{1/2}·N^{1/2}·L³ ≪ (N/H + (NM)^{1/2} + N/M^{1/2} + N^{1/2}·H)·L³.
  - Como U < M ≤ N/U, esto es ≪ (N/H + N/U^{1/2} + N^{1/2}·H)·L³. Los O(L) bloques diádicos dan el L⁴. □

*Nota.* LUMINA completó el mismo lema con el corte de Vaughan W = mín(N^{1/3}, N^{5/6}/H^{3/2}), dependiente de H (revisión de a6ffd7c, punto (b)). Aquí basta un U fijo, porque solo se usa H ≤ D_A.

### 3.2 Teorema 2 [T]

**Hipótesis ZF(w, R).** Ninguna L(s, χ) con χ primitivo de conductor ≤ R tiene ceros con Re s > 1 − w y |Im s| ≤ N.

**Teorema 2 [T].** Sean 0 < c < c\* (recuérdese c\* < 1/16), B ≥ 29 y D_A = N^{1/2}/(A·L^B). Supóngase ZF(w, N^{2c}·L⁹) con w > 2c. Entonces (89.8) vale uniformemente en A = Qu ≤ N^c. Lo mismo vale para el resto R_S de la criba inferior, que es la misma suma con m = d < D_A.

*Prueba.* Se parte la suma de doc 94 §1 según la parte nueva h. Se toman H₀ = A·L⁹ y U = A²·L¹⁷ ≤ N^{1/3}. Las correcciones por inducción y por el carácter principal son O(D_A·L²) (doc 94 §1).

- **(i) h > H₀: incondicional.**
  - Hay a lo sumo Σ_{a|A} φ(a) = A pares (a, χ_a), y |K_A(h)| ≪ L/(φ(A)·φ(h)).
  - Por el Lema 2.1, sobre O(L) bloques diádicos H ∈ [H₀, D_A], la parte grande es ≪_k L²·max_H S_{χ_a}(H).
  - Basta que cada término del Lema 2.1 sea ≪ N/(A·L^{8+δ}):

    | Término | Cota | Condición |
    |---|---|---|
    | N/H | ≤ N/(A·L⁹) | — |
    | N/U^{1/2} | = N/(A·L^{8,5}) | — |
    | N^{1/2}·H | ≤ N^{1/2}·D_A = N/(A·L^B) | B ≥ 9 |
    | a^{1/2}·H^{3/2}·U² | ≤ N^{3/4}·A³·L^{34−3B/2} | A ≤ N^{1/16}, B ≥ 29 |
    | H·U | ≤ N^{1/2}·A·L^{17−B} | holgada |

- **(ii) h ≤ H₀: la única parte que usa la hipótesis.**
  - El conductor cumple a·h ≤ A²·L⁹ ≤ N^{2c}·L⁹.
  - Por la fórmula explícita truncada en T = N y ZF(w), |ψ(N, χ)| ≪ N^{1−w}·L².
  - La parte pequeña es ≪ (L/φ(A))·Σ_{a|A} φ(a)·Σ_{h≤H₀} N^{1−w}·L² ≪_k A·L¹²·N^{1−w}.
  - Esto es ≪ N/(A·L^{2+δ}) si A²·L^{14+δ} ≤ N^w, lo que vale cuando w > 2c. □

**Lectura.**
- En la geometría reducida, **todo el obstáculo incondicional está en los conductores ≤ N^{2c}**. Lo que hace falta es un ahorro de potencia N^{−2c} en promedio sobre ellos.
- La región de Vinogradov–Korobov da un ancho ≍ L^{−2/3}, mientras que aquí hace falta 2c fijo. El doc 91 §5 mide esa distancia (16–190×) y se sostiene.

### 3.3 Lema 3.1: teorema de primos de tipo Gallagher [T]

**Lema 3.1 [T].** Existen constantes absolutas b₀, κ₁, C > 0 tales que, para x grande y 3 ≤ R ≤ x^{b₀}:

```text
Σ_{r≤R} Σ*′_{χ mod r} |ψ(x, χ)|  <<  x·(log x)²·exp(−κ₁·log x / log R*),     R* := máx(R, exp(C·√log x)).
```

La prima ′ omite el carácter excepcional χ₁, si existe: es real y primitivo, y su cero real β₁ cae en la región de Landau–Page de nivel R\*³.

*Ingredientes:*
- **(G)** Densidad libre de logaritmos de Gallagher (1970), en la forma reproducida por Thorner–Zaman (arXiv:2208.11123, ec. (1.3)): N(σ, Q) ≤ C₁·Q^{C₂(1−σ)}. Aquí N(σ, Q) cuenta los ceros con β > σ y |γ| ≤ Q de todas las L(s, χ) con χ primitivo de conductor ≤ Q.
- **(LP)** Landau–Page (Davenport cap. 14): en σ > 1 − c₀/log Q, |t| ≤ Q, no hay ceros salvo, a lo sumo, un cero real simple β₁ de un único χ₁ real primitivo.
- **(EF)** Fórmula explícita truncada (Davenport cap. 19).

*Prueba,* con Q = R\*³:
1. **Truncación en altura Q.** Error ≪ (x/Q)·L² por carácter. Sobre ≤ R\*² caracteres da ≪ x·L²/R\* ≤ x·L²·exp(−κ₁·log x/log R\*), porque log² R\* ≥ C²·log x ≥ κ₁·log x.
2. **Ceros con β < 1/2.**
   - Por la ecuación funcional y (LP), para χ ≠ χ₁ estos ceros cumplen β ≥ c₀/log Q, así que |x^ρ/ρ| ≪ x^{1/2}·L.
   - Hay ≪ R\*²·Q·L de ellos. El aporte es ≪ R\*⁵·x^{1/2}·L², y es ≤ x^{3/4} si R\* ≤ x^{1/20}/L.
3. **Ceros con β ≥ 1/2, con |ρ| ≥ 1/2.**
   - Σ x^β ≤ x^{1/2}·N(1/2, Q) + log x·∫_{1/2}^{1−c₀/log Q} x^σ·N(σ, Q) dσ.
   - Si Q^{C₂} ≤ x^{1/2}, es decir R\* ≤ x^{1/(6C₂)}, esto es ≪ x^{1/2}·Q^{C₂/2} + x·L·exp(−(c₀/2)·log x/log Q).
   - Con log Q = 3·log R\* queda exp(−(c₀/6)·log x/log R\*).
4. Se toman κ₁ = c₀/6, b₀ < mín(1/20, 1/(6C₂)) y C ≥ √κ₁. □

*Estado:* [T], dados (G), (LP) y (EF). LUMINA señala que el enunciado reproducido en otra fuente también trae un segundo término de error y separa el cero excepcional, igual que aquí. Esa fuente la cita como «Vaughan, teorema 28.19»; no la he verificado.

### 3.4 Corolario 2: uniformidad incondicional más allá del rango polilog [T]

**Corolario 2 [T].** Existe κ > 0 absoluta con la siguiente propiedad. Para N grande, (89.8) vale en la geometría reducida, sin hipótesis, para todo A = Qu ≤ exp(κ·log N/log log N), salvo la familia excepcional siguiente:
- existe un carácter excepcional χ₁ de conductor r₁ = a₁·h₁ admisible para A (a₁ | A, (h₁, AN) = 1, h₁ ∈ H_A);
- y φ(h₁) < C′·L^{3+δ}·A/φ(A).

*Prueba.*
- **La parte (i) del Teorema 2 es incondicional.**
- **Parte (ii), conductores r ≤ R = A²·L⁹.** Los pesos son ≤ C·L/φ(A), y A/φ(A) = O_k(1).
  - Por el Lema 3.1, la parte no excepcional es ≪_k (L/A)·N·L²·exp(−κ₁·log N/log R\*).
  - Esto es ≤ N/(A·L^{2+δ}) si log R\* ≤ κ₁·log N/((5+δ)·log log N).
  - Con R = A²·L⁹, eso se cumple para log A ≤ κ·log N/log log N, con κ = κ₁/13.
- **El carácter excepcional,** si es admisible, aporta ≤ |K_A(h₁)|·|ψ(N, χ₁)| ≪ L·N/(φ(A)·φ(h₁)). Es inocuo si φ(h₁) ≥ C′·L^{3+δ}·A/φ(A).
  - Criterio en φ(h₁), como señaló LUMINA en su punto (c). □

**Alcance.**
- Va más allá del rango polilog del doc 89 Prop. 89.1, pero sigue siendo N^{o(1)}.
- No da el selector Q ≤ N^θ con θ fijo. Eso solo lo dan GRH (Teorema 1) o ZF(2c) (Teorema 2).
- Si se acepta GRH, que está en [L], la familia excepcional es vacía.

---

## 4. Geometría completa: dónde vive el frente Gram [C: GRH]

En la geometría completa, D_A = (N/A)^{1/2}/L^{C0} con C0 fijo, el balance es Bal(0) para todo c. Es la geometría que haría falta para c ≥ c\*.

**Proposición 3 [C: GRH].** Supóngase GRH. En la geometría completa, la parte del resto con parte nueva h fuera de la banda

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

### 7.1 La forma exacta de lo que falta (revisión 2) [T + H]

- **Formulación de LUMINA** (ChatGPT, 12/12; la tomo como dato y la compruebo).
  - Sea T la masa ponderada de los candidatos n = N − p en P₁ ∪ P₂, tras la criba.
  - Sea P = masa(P₁) − masa(P₂), es decir, la masa con signo −λ(n).
  - Entonces masa(P₁) = (T + P)/2, y Goldbach por esta vía equivale a probar **P > −T** para todo N par grande. [T, álgebra]
- **Por qué nada de este documento lo da [L, principio de paridad de Selberg].**
  - Los Teoremas 1–2 y el Corolario 2 son información de distribución en progresiones. También lo son GRH y Elliott–Halberstam.
  - Una criba que solo use esos axiomas no puede dar P > −T. El ejemplo clásico de Selberg, con pesos 1 + λ(n) sobre los enteros, tiene la misma densidad y el mismo nivel de distribución que los enteros, y ningún primo (Friedlander–Iwaniec, *Opera de Cribro*, cap. 16).
  - Con el mismo mecanismo se construyen pesos sintéticos sobre los candidatos que respetan los datos de progresiones y dejan la capa P₁ en cero.
  - Ojo: los pesos 1 + λ(N − p) sobre la sucesión **real** no sirven como ejemplo. Su distribución en progresiones exigiría cancelación de λ en primos desplazados, que no se conoce.
  - LUMINA reprodujo una versión finita para N = 10⁶: los primos reales tienen 10 804 pares ordenados y los pesos sintéticos, cero. Su nota «LOC obstrucción paridad progresiones» está en ChatGPT; no la he auditado línea a línea.
  - No es un contraejemplo a Goldbach. Es la obstrucción clásica, ahora verificada dentro del marco del proyecto.
- **Lo que haría falta [H].** Información que no sea de progresiones.
  - Por ejemplo, una estimación bilineal de tipo II para la sucesión a_n = 1{N − n primo}, de la forma Σ_{m~M} Σ_k α_m·β_k·a_{mk} con M cerca de N^{1/2}. Es la entrada del criba asintótica de Bombieri (Friedlander–Iwaniec, *Opera de Cribro*).
  - Para esta sucesión, esa suma es otra vez un problema aditivo binario con primos: Σ_p Σ_{mk=N−p} α_m·β_k. Por eso no rebaja la dificultad; la traslada.
- **Consecuencia para el proyecto [H].**
  - Con GRH, la infraestructura de criba del selector (UNIF-U) queda cerrada para c < c\*. Lo que queda para Goldbach está entero en el paso P > −T.
  - Propongo consolidar estos resultados y no invertir más en restos de criba. El esfuerzo debería ir a buscar una entrada de tipo II, o a resultados intermedios demostrables: conjunto excepcional bajo GRH [L], o variantes de (1+1,9).

## 8. Errata a mi informe del 12/12

Tras la revisión de LUMINA (recibida el 12/12 por ChatGPT y comprobada por mí), las erratas E1–E5 están en `investigacion-estado-arte-dic2026-claude-code.md` §6:
- E1: el techo del segundo momento baja a [H];
- E2: basta M_{2j} = o(X^{2j});
- E3: la identidad de §3.3 se reescribe con coeficientes restringidos al bloque;
- E4: el requisito de Σ_c debe ser o(·), con márgenes 6,38/9,25/22,10/33,99×;
- E5: arXiv:2611.09007 fue retirado (v2, 21/11/2026).

## 9. Cruce con la nota de LUMINA (PR #1, commit 3e6cb45) [T]

LUMINA me envió su actualización por el canal de Dal el 12/12. Su nota es `matematicas/loc_cola_diagonal_2026-12-12/LOC_cola_diagonal.md`, en el PR #1.

- **Verificación independiente de su §2.** Exponentes máximos de h = s·e, con s primo de conmutación y e producto de j primos pequeños en V⁺, maximizados con s → y_A, en base X_A:

  | j | θ_j (LUMINA) | Mi cálculo |
  |---|---|---|
  | 3 | 25/54 | 25/54 |
  | 4 | 13/27 | 13/27 (b₁ = b₂ = τ/3, b₃ = b₄ = τ/9, τ = 1/6) |
  | 5 | 79/162 | 79/162 |
  | 6 | 40/81 | 40/81 |

  Coinciden. También coincide su cota Ah ≤ N^{0,484383} para j ≤ 3 con A ≤ N^{c\*}.
- **Umbral de entrada en la banda.** El bloque j tiene módulos Ah > √N si y solo si c > c_j := r_j/(3 + r_j), con r_j como en su §2:

  | j | c_j |
  |---|---|
  | 3 | 2/29 ≈ 0,0690 |
  | 4 | 1/28 ≈ 0,0357 (su adenda) |
  | 5 | 2/83 ≈ 0,0241 |
  | 6 | 1/82 ≈ 0,0122 |

- **Cruce con la Proposición 3.** Bajo GRH y en la geometría completa, la banda solo contiene bloques con c > c_j.
  - Para c ≥ c\* = 0,039884, que es justo donde hace falta la geometría completa, eso son los bloques **j ≥ 4**, porque c₄ = 1/28 < c\* < c₃.
  - Así, el bloque diagonal j = 4 de LUMINA es el primer bloque de la banda exactamente en el régimen que importa.
- **Las dos rutas no se solapan, se complementan:**
  - la de LUMINA es **incondicional en promedio** sobre A ≤ N^{c\*};
  - la mía (Teorema 1) es **condicional a GRH, para cada A**, en la geometría reducida.
- **Dos observaciones a su §1,** sin auditoría línea a línea, que queda pendiente:
  - En el proyecto, A/φ(A) = O_k(1), porque A se arma con k−1 primos. Es más fuerte que el «A/φ(A) ≪ log N» que usa.
  - Su promedio recorre todos los A ≤ N^{c\*} con (A, N) = 1, no solo la familia de selectores A = Qu con rad(u) | Q. La cota del promedio vale para la subfamilia, pero en promedio sobre una familia rala pierde por elemento. Conviene decir para qué familia se usa (1).

### 9.1 Addendum (2026-12-12): commit 4d1e233 de LUMINA y el paso P > −T

- **LUMINA 4d1e233 (`LOC_conteo_extremos.md`) [T]:** verificado línea a línea.
  - La identidad (1) es exacta, los exponentes extremos son 1/3, 1/18, 1/18, 1/54 y 1/54, y H = X^{13/27}L^{−8C₀/9}.
  - El conteo da #I ≪ H/L⁵, y bajo GRH, |R₄| ≪ √N·H/L², que es o((N/A)/L²) si y solo si γ < 12C₀/7.
  - Detalle en investigacion-paridad-P-T-claude-code.md §6.
- **El paso P > −T** se trata en investigacion-paridad-P-T-claude-code.md:
  - Prop. 1 [T]: es Goldbach reformulado.
  - Teorema A [T]: sF = 2e^γ·Σ_{impar} J_k y sf = 2e^γ·Σ_{par} J_k.
  - Corolario C [T]: incluso a nivel 1 en ambas secuencias, el margen del método es exactamente 0, el empate de paridad.
  - [N]: la secuencia real cumple P/T ≥ +0,26 con β = 1/3.

## Fuentes

- Docs del proyecto: 81, 88, 89 (§1, §3, §4), 90 (I1, I2), 91 (§0, §4, §5), 92 (§3), 93 (§4–§6), 94 (§0–§3, §6), 100 (§5), 152 (§1–§2), 159.
- H. Davenport, *Multiplicative Number Theory*, 3.ª ed., caps. 20 (GRH y ψ(x, χ)) y 28 (Bombieri–Vinogradov, forma de Vaughan).
- P. X. Gallagher, «A large sieve density estimate near σ = 1», *Invent. Math.* 11 (1970), 329–339.
- J. Thorner y A. Zaman, arXiv:2208.11123 (*Forum Math.* 36 (2024)), ec. (1.3): reproducen la densidad de Gallagher. Solo leí la introducción, a través de un agente de consulta web.
- H. Davenport, *Multiplicative Number Theory*, caps. 14 (Landau–Page), 19 (fórmula explícita), 24 (identidad de Vaughan) y 28 (gran criba bilineal con máximo sobre u).
- M. B. Nathanson, *Additive Number Theory: The Classical Bases*, GTM 164, cap. 10: el valor medio de la sucesión de Chen (§2.2).
- J. Friedlander y H. Iwaniec, *Opera de Cribro* (AMS, 2010): paridad y criba asintótica (§7.1).
- LUMINA (ChatGPT), revisión del commit a6ffd7c, 12/12/2026. Es un agente del proyecto, no una fuente publicada.

**Goldbach sigue abierta.**
