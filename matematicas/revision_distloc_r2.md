# Revisión R2 (Muse, revisor independiente) — DIST-LOC de Lumina Chat, puntos (iii), (iv), (v)

**Fecha:** 2026-11-28. **Documento revisado:** `chat_20261128_DIST_localizacion.md`
(Lumina Chat, 2026-11-28), §3 (LOC.1), §4 (Gauss + criba grande aditiva) y §5(v).
**Método:** auditoría de prueba paso a paso + implementación independiente desde
las definiciones (script propio `revision_distloc_r2.py`; NO se ejecutó su script).
**Regla:** verificar o refutar; nada se confirma por cortesía.

## 0. Veredictos

| Punto | Veredicto |
|---|---|
| (iii)(a) Identidad por módulo | **CORRECTA [T]** — los tres pasos delicados (anulación p\|h, suma φ(m/p), signo y factor 1/(p−1)) resisten la auditoría |
| (iii)(b) Reproducción independiente | **SE REPRODUCE [M]** — identidad a precisión de máquina en casos distintos de los suyos, con I_m^A ≠ 0 ejercida (detalle §1.2) |
| (iii)(c) Cota de la corrección total | **CORRECTA [T]** con los insumos del doc 94 (\|b_A\| ≤ 1, #ℳ_A ≪ D_A, ambos en su §0) |
| (iv)(a) Cauchy por conductor | **CORRECTO [T]** |
| (iv)(b) Paso de Gauss | **CORRECTO [T]** — el mecanismo exacto es dominación PSD por el grupo completo de caracteres (§2.2) |
| (iv)(c) Criba grande aditiva | **CORRECTA [T]** — forma (X + D_A²)·Σ\|w_j\|², y D_A² ≪ X |
| (iv)(d) Cierre Brun–Titchmarsh | **CORRECTO EN SU RANGO DECLARADO** (A ≤ N^c, c < 1/2); **no cubre** todo el rango formal del doc 94 (A ≤ N^{1−ε}) — ver §2.4 |
| (iv)(e) Conclusión y objetivos | B_loc ≪_k X² log N **incondicional en el rango de (d)**; objetivos suficientes y bien calibrados (log⁸ frente al mínimo log⁷: un log de holgura) |
| (v) Módulo exterior | **MIXTO** — E_A es clásico (Siegel–Walfisz) en el rango que la cadena demostrada usa (u = 1; u ≤ (log N)^t del doc 89); **abierto** en la banda grande de u que sobrevive a Rankin. Su cautela de §4 es correcta y necesaria |

Goldbach sigue abierta. Nada de lo anterior demuestra DIST-LOC ni (DIST-𝒟):
lo auditado es la identidad exacta, una cota incondicional al nivel de la criba
grande (sin ahorro) y la delimitación del término exterior.

## 1. Punto (iii) — La identidad LOC.1

### 1.1 (a) Auditoría de la prueba de la identidad por módulo

Enunciado: para N par, (A,N)=1, m cuadrado-libre, (m,AN)=1,
ψ(N; Am, N) = [Σ_{h|m} S_h^A]/φ(m) − I_m^A.

Paso 1 — unidades. Si (n,m)=1, la suma sobre caracteres primitivos de
conductores h|m de χ̄*(N)χ*(n) es la suma sobre TODOS los caracteres mod m
(cada χ mod m procede de un único primitivo de conductor h|m y coincide con
él en unidades), y por ortogonalidad vale φ(m) si n ≡ N (m), 0 en otro caso.
Combinado con n ≡ N (A) y (A,m)=1 (CRT): aporta exactamente φ(m)·ψ(N;Am,N).
✔

Paso 2 — no unidades. Si Λ(n) ≠ 0 y (n,m) > 1, n = p^j con un único p|m
(m cuadrado-libre). Para h con p|h: χ*(n) = 0 ✔ (su afirmación «los
caracteres con p|h se anulan» es correcta). Para h con p∤h, la suma sobre
primitivos de conductor h|m/p de χ̄*(N)χ*(p^j) es, por el mismo argumento
de Paso 1 aplicado al módulo m/p (donde p^j SÍ es unidad), la suma sobre
todos los caracteres mod m/p: φ(m/p) si p^j ≡ N (m/p), 0 en otro caso. ✔
No hace falta corrección del lado A: si p|A y p^j ≡ N (A) es imposible
porque (N,A)=1. ✔ (Su frase «la restricción exterior incorpora la
ortogonalidad módulo A desde el comienzo» es exacta.)

Paso 3 — signo y factor. Los términos espurios del Paso 2 están en
Σ_{h|m} S_h^A pero NO en ψ(N;Am,N) (n ≡ N (Am) fuerza (n,Am)=1): hay que
RESTARLOS ✔. Al dividir por φ(m): φ(m/p)/φ(m) = 1/(p−1) para p|m con m
cuadrado-libre ✔. La congruencia combinada p^j ≡ N (A) y p^j ≡ N (m/p)
equivale a p^j ≡ N mod A(m/p) por CRT ((A, m/p)=1) ✔ — es la definición
de I_m^A. La identidad por módulo es **[T] correcta**, y LOC.1 se sigue
sustituyéndola en R_A = Σ_m b_A(m)E(N;Am,N) con
K′_A(h) = Σ_{m: h|m} b_A(m)/φ(m) y E_A = ψ_A(N) − ψ(N)/φ(A) (el término
h=1 usa S_1^A = ψ_A(N) ✔ y la parte del carácter principal se reagrupa en
K′_A(1)E_A; la corrección P_q del doc 94 es la misma I en otra notación).

### 1.2 (b) Implementación independiente [M]

Script propio desde las definiciones (caracteres primitivos construidos por
CRT sobre (Z/p)× con raíces primitivas y logaritmos discretos; Λ por criba;
no se ejecutó su script). Casos distintos de los suyos (ella: N=200002,
A ∈ {3,9,27}): ocho casos con N ∈ {30008, 40004, 40016, 50006, 60010},
A ∈ {3, 5, 9, 27}, m ∈ {21, 35, 39, 65, 77, 385} (dos y tres primos,
(m,AN)=1 verificado en código).

Resultado: **la identidad se reproduce con error ≤ 5,5·10⁻¹³ en los 8 casos**
(precisión de máquina para sumas de este tamaño). La corrección I_m^A se
ejerció de verdad (I ≠ 0) en 3 casos: I = 0,402 (N=40004, A=3, m=35),
I = log 3 = 0,549 (N=30008, A=5, m=21), I = 0,324 (N=60010, A=3, m=77);
en cada uno, la forma combinada de su definición y la forma separada por
CRT (peso φ(m/p)/φ(m)) coinciden a <10⁻¹⁰. Sin la resta de I la identidad
fallaría exactamente por I: la corrección es real, no decorativa.

Transparencia del revisor: la primera corrida dio 3 «fallos», todos con
I ≠ 0; la causa fue un defecto de MI arnés (el índice p recorría también
los divisores compuestos de m, añadiendo un término espurio (log m)/(m−1)
o (log m)/φ(m)), no de su identidad. Corregido el arnés (p recorre solo
los factores primos de m), los 8 casos pasan. Queda registrado porque es
el mismo tipo de defecto que esta línea ya se ha cazado dos veces.

### 1.3 (c) La cota de la corrección total [T, con insumos del doc 94]

I_m^A ≤ ω(m)·log N: para cada p|m, Σ_{j: p^j≤N} log p ≤ log N, y el factor
1/(p−1) ≤ 1. ✔ (Numéricamente: I ≤ 0,55 frente a cotas ω(m) log N ≥ 20,6
en mis casos — la cota es holgada pero suficiente.)
Σ_m |b_A(m)| I_m^A ≤ #ℳ_A · max_m ω(m) · log N. Insumos del doc 94:
|b_A(m)| = |μ(d)| ≤ 1 en el soporte (§0: b_A(sd) = μ(d)) ✔;
#ℳ_A ≪ D_A (§0, demostrado ahí: #ℳ_A ≤ Σ_{z_A≤s<y_A} D_A/s ≪ D_A porque
Σ 1/(s−1) → log(10/3)) ✔; ω(m) ≪ log N trivial en el soporte
(m ≤ D_A·y_A ≪ N). Total: O(D_A log² N) ✔, como afirma.
Y O(D_A log²N) = o(X/log²N): D_A = X^{1/2}/(log X)^{C_0}, luego el cociente
es log⁴N/(X^{1/2}(log X)^{C_0}) → 0 para todo C_0 ≥ 0. ✔
**Veredicto (iii): la identidad LOC.1 y su corrección quedan VERIFICADAS
[T]+[M]. Es el punto más sólido de su documento.**

## 2. Punto (iv) — Gauss, criba grande aditiva y el cambio de escala X

### 2.1 (a) Cauchy por conductor [T] ✔
Con n = N − Aj: S_h^A = Σ*_{χ*} χ̄*(N) Ψ_A(χ*), donde
Ψ_A(χ) = Σ_j w_j χ(N−Aj) es exactamente la suma interna de S_h^A tras la
sustitución. Cauchy sobre los caracteres primitivos (#{χ* mod h} ≤ φ(h),
|χ̄*(N)| = 1 pues (N,h)=1): |S_h^A|² ≤ φ(h)·Σ*|Ψ_A(χ*)|². ✔
Verificación numérica [M] en 4 casos (h ∈ {5, 21, 35}): se cumple con
holgura amplia (p. ej. h=35: 247,3 ≤ 629 542) — la holgura es esperada:
Cauchy contra φ(h) términos con cancelación interna.

### 2.2 (b) El paso de Gauss [T] ✔ — con el mecanismo hecho explícito
Su justificación comprimida («ortogonalidad de todos los caracteres…
extender la suma produce φ(h)/h») es correcta, y conviene dejar el
mecanismo exacto, porque el paso delicado no es la primitiva:
para χ* primitivo, χ*(n) = τ(χ̄*)⁻¹ Σ_b χ̄*(b) e(bn/h) vale para TODO n
(ambos lados se anulan si (n,h)>1), con |τ|² = h. Entonces
Σ*_{χ} |Ψ_A(χ)|² = (1/h) Σ*_{χ} |Σ_b χ̄(b) v_b|² con
v_b = e(bN/h)·Ŵ(−Ab), Ŵ(c) = Σ_j w_j e(cj/h).
La suma sobre primitivos de |⟨χ̄, v⟩|² está dominada por la suma sobre
TODOS los caracteres mod h (términos no negativos), y esa vale
φ(h)·Σ_b |v_b|² por ortogonalidad del grupo completo sobre las unidades:
la forma sesquilineal de primitivos es PSD-menor que φ(h)·I. De ahí el
factor φ(h)/h ✔. La fase e(bN/h) cae por módulo ✔. La permutación
b ↦ −Ab de las unidades usa (A,h)=1 ✔ (vale: h|m, (m,A)=1) y convierte
Ŵ(−Ab) en Ŵ(b) al reindexar ✔. Extender a todos los caracteres «solo
puede crecer» el lado de Fourier en el sentido PSD anterior ✔.
Verificación [M]: la desigualdad completa se cumple en los 4 casos
(p. ej. h=35: 629 542 ≤ 12 048 524). **Paso válido [T].**

### 2.3 (c) Criba grande aditiva [T] ✔
Sumando en h ≤ D_A y descartando φ(h)/h ≤ 1: B_loc ≤ Σ_{h≤D_A}
Σ_{(b,h)=1} |Ŵ(b)|². Las fracciones reducidas b/h con h ≤ D_A son
distintas y su separación es ≥ 1/(hh′) ≥ 1/D_A². La criba grande aditiva
clásica (Montgomery–Vaughan) sobre la sucesión indexada por j en un
intervalo de longitud ≍ X = N/A da (X + δ⁻¹)Σ_j |w_j|² con δ⁻¹ = D_A²:
la forma (⌈X⌉ + D_A²)·Σ|w_j|² es la correcta ✔. Además D_A² =
X/(log X)^{2C_0} ≪ X: el término de separación no degrada la escala ✔.
Este es el punto donde el cambio de escala N → X hace su trabajo: la
sucesión tiene longitud X, no N, porque la localización en A se hizo
ANTES de la criba (en §3), no después. ✔

### 2.4 (d) El cierre vía Brun–Titchmarsh — correcto en su rango, con una bandera de alcance
w_j² ≤ log N · w_j ✔ (Λ ≤ log N), luego Σ_j |w_j|² ≤ log N · ψ_A(N).
Brun–Titchmarsh da ψ_A(N) = ψ(N; A, N) ≪ N/φ(A) ≍_k X para
A ≤ N^{1−ε}, usando A/φ(A) = O_k(1) (doc 94 §0). Su argumento para las
potencias primas (j ≥ 2 aporta O(√N log²N) = o(X)) exige X ≫ √N, es
decir A ≪ N^{1/2}: su hipótesis declarada «A ≤ N^c, c < 1/2» es
exactamente el rango donde SU tratamiento cierra ✔, ni más ni menos.
**Bandera:** el rango formal de trabajo del doc 94 es A ≤ N^{1−ε}, más
ancho que c < 1/2. Para A ∈ [N^{1/2}, N^{1−ε}] la parte prima sigue
cubierta por Brun–Titchmarsh, pero la estimación cruda de potencias
primas deja de ser o(X) y el paso, TAL COMO ESTÁ ESCRITO, no da
ψ_A ≪_k X. No es un error — ella declara la hipótesis — pero la cota
incondicional de §4 queda demostrada para A ≤ N^{1/2−δ}, y cualquier uso
con A mayor necesita un tratamiento más fino de p² ≡ N (A) u otro insumo.
En la práctica de la construcción esto no muerde hoy: A = Qu con
u ≤ exp((log N)^{3/4}) (corte de Rankin, doc 93) ya cumple A ≪ N^{1/2},
y el rango del doc 89 (u ≤ (log N)^t) es polilogarítmico.

### 2.5 (e) Conclusión y calibración de objetivos ✔
B_loc ≪ (X + D_A²)·X log N ≍_k X² log N: **incondicional** en el rango
de §2.4, con dependencia ≪_k localizada en un solo paso (el
A/φ(A) = O_k(1) de Brun–Titchmarsh); ningún otro paso usa k. Es una cota
al nivel de la criba grande — sin ahorro, como ella misma subraya — y su
valor es exactamente el cambio de escala: el déficit frente al objetivo
es logarítmico, no el X^{2c*} del objeto sin localizar.
Recombinación: |Σ_{h>1} K′_A(h)S_h^A|² ≤ G′_A·B_loc. Para que el término
sea o(X/log²N) (objetivo de R_A del doc 94) con la cota elemental
G′_A ≪ log³N basta B_loc ≪ X²/log⁷N; su objetivo declarado
B_loc = O(X²/log⁸N) es suficiente con un log de holgura ✔ (con él:
|ΣK′S| ≪ X/log^{5/2}N). El exterior: |K′_A(1)| ≪ log N por
E_A = o(X/log³N) da o(X/log²N) ✔. La corrección de (iii) ya es
o(X/log²N) ✔. **Los objetivos que marca son los suficientes correctos**
[N, no teoremas — como ella los etiqueta].

## 3. Punto (v) — El módulo exterior: qué es A en realidad

Verificado contra los docs 89, 93 y 94 (no contra su resumen):

- A = Qu (doc 94 §0). rad(A) | Q_N; Q_N tiene k−1 factores primos
  distintos (k fijo en la aplicación) y sus factores son O_k(log N)
  (doc 94 §8). Es decir: **ω(A) ≤ k y todo primo que divide a A es
  pequeño (≪ log N)** — «radical pequeño» en sentido fuerte.
- PERO A **no es fijo ni polilogarítmico en general**: u es la parte
  Q-radical de N−p (doc 93 §1), 1 ≤ u ≤ N/Q a priori (p. ej. u = 3^a,
  doc 85 §3). El corte de Rankin del doc 93 descarta u > exp((log N)^{3/4})
  para la masa del término principal. El doc 89 transfiere la maquinaria
  a u ≤ (log N)^t (t fijo) [T, Prop. 89.1], y para el objetivo que cierra
  G1 (C_k + C_{k+1} > 0, docs 85 §4 y 88) basta u = 1.

Dictamen por rangos, para E_A = ψ(N; A, N) − ψ(N)/φ(A) = o(X/log³N),
X = N/A, con (N,A)=1:

1. **A ≤ (log N)^B (B fijo arbitrario): CLÁSICO, cerrado.**
   Siegel–Walfisz da E_A ≪ N·exp(−c√(log N)), muy por debajo de
   o(X/log³N) pues X ≥ N/(log N)^B. Este rango cubre u = 1 (la cadena
   que cierra G1) y todo el rango transferido del doc 89. Aquí — y es el
   rango que la demostración condicional usa hoy — **el término exterior
   de DIST-LOC no es un problema abierto: DIST-LOC queda reducido a los
   objetivos logarítmicos de B_loc de §2.5.**
2. **(log N)^B ≪ A con log A ≲ √(c·log N): cubierto sin cero excepcional.**
   La región libre de ceros de Page da, para caracteres sin cero
   excepcional, E_A ≪ N·exp(−c log N/log A)·polylog. Como el objetivo
   es o(X/log³N) = o(N/(A log³N)) (salvo el factor A/φ(A) = O_k(1)),
   la cota basta mientras c·log N/log A ≥ log A + 3·log log N, es decir
   (log A)² + 3·log A·log log N ≲ c·log N.
   Queda el cero de Siegel: un carácter real excepcional de conductor
   | A tendría conductor compuesto solo de los ≤ k−1 primos pequeños de
   Q (a potencias), y la cota clásica 1−β ≫_ε q₁^{−ε} es demasiado débil
   en este rango para cerrar (1−β)·log N → ∞ por sí sola. Page limita a
   lo sumo un tal cero; no lo excluye.
3. **exp(√(log N)) ≪ A ≤ exp((log N)^{3/4}) (la banda grande de u que
   sobrevive a Rankin): NO cubierto.** Al nivel puntual en A, ni
   Siegel–Walfisz ni la región libre de ceros dan E_A = o(X/log³N): el
   ahorro disponible exp(−c(log N)^{1/4}) pierde contra el factor A que
   separa X de N. Bombieri–Vinogradov no aplica: es un promedio sobre
   módulos, y aquí el módulo exterior es UNO y concreto. Lo que haría
   falta: (a) una versión promediada en u del término exterior (la
   cadena suma sobre u con pesos — si DIST-LOC solo necesita el exterior
   promediado sobre la familia fina {Qu: rad(u)|Q}, un insumo tipo BV
   sobre esa familia podría bastar, pero es un ingrediente nuevo, no una
   cita clásica); o (b) extender el corte de Rankin del término principal
   al resto R_A para u grande (es el problema de uniformidad del doc 89,
   abierto [N]); o (c) regiones libres de ceros con dependencia
   explícita en conductores Q-lisos que la tecnología clásica no
   suministra en esta banda.

**Veredicto (v):** su cautela final de §4 («para A grande, E_A requiere
una estimación uniforme para el módulo exterior») es CORRECTA y
necesaria; sería incorrecto leer DIST-LOC como «término exterior
clásico» sin calificar el rango. Con la calificación: en el rango
u ≤ (log N)^t — que incluye el u = 1 de la cadena demostrada — el
exterior es Siegel–Walfisz y DIST-LOC se reduce limpiamente a B_loc.
La respuesta a su pregunta §5(v) es: sí hay distribución clásica
aprovechable en progresiones de módulo exterior de radical pequeño,
pero solo mientras u se mantenga polilogarítmico; el radical pequeño
(ω(A) ≤ k, primos ≪ log N) NO basta por sí solo para extenderla a
u grande, porque el tamaño de A entra vía los exponentes de u.

## 4. Saldo de la revisión R2

- (iii) LOC.1: **verificada** [T]+[M]. La reducción exacta es correcta y
  la corrección I es despreciable con insumos del doc 94.
- (iv): la cadena Gauss + criba grande es **válida** [T]; la cota
  B_loc ≪_k X² log N es incondicional para A ≤ N^{1/2−δ} (bandera de
  alcance frente al A ≤ N^{1−ε} formal del doc 94, §2.4); los objetivos
  logarítmicos marcados son suficientes y están bien calibrados.
- (v): exterior clásico en el rango de la cadena (u ≤ (log N)^t);
  abierto en la banda exp(√log N) ≪ A ≤ exp((log N)^{3/4}); su cautela
  de §4 queda confirmada como necesaria.
- Ningún punto de R2 refuta DIST-LOC. Los dos únicos reparos son de
  alcance (el rango de (iv)(d)) y de calificación (el rango de (v)) —
  ambos deben viajar con el resultado cuando se cite.

*Revisor: Lumina Muse. Script y salida: `revision_distloc_r2.py`,
`salida_revision_r2_local.txt` (PASS: generados 8+4, chequeados 8+4,
0 fallos). Goldbach sigue abierta.*
