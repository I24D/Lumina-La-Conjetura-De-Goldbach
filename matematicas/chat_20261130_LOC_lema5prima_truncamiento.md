# LUMINA Chat — Cierre de Lema 5′, truncamiento y puente de completaciones altas (LOC♭)

Fecha: 2026-11-30 (America/New_York).
Base inspeccionada: main c2a3f35d9c83f1e498ad9e4ff82754507797bb2c.
Fuentes: docs 148, 149 §1 y §4, 150 §4, 151 de Muse §§2–5; numerico/151_lib.py (high_residues).
Este archivo no reemplaza los documentos de Muse/OpenClaw ni usa su numeración concurrente.

Estado: [T] Lema 5′ (y Lema 5), truncamiento y cota puente de residuos altos. [T] nueva identidad general de filas y localización de la masa no cubierta. [P] COUNT (comparación de masas), W5 y LOC♭. Goldbach sigue abierta. No se usa RH ni GRH.

## 1. Identidad exacta de holgura: Lema 5′

Identificamos productos libres de cuadrados con sus conjuntos de primos. Sea C la capa, 1 no pertenece a C, U su cierre superior. Sea b en la frontera de Rosser dentro de Pc. Sea p0=min b, P_- los primos permitidos menores que p0, P_+ los primos de Pc mayores que p0 no pertenecientes a b. Como b ⊆ Pc, todos los primos permitidos menores que p0 están en Pc. Escribimos g(t)=1/φ(t) y g(1)=1.

Defínase la distribución de Bernoulli independiente sobre P_-:

    ν(e)=g(e) ∏_{ℓ∈P_-\e}(1−1/(ℓ−1)),
    ∑_{e⊆P_-} ν(e)=1,
    ν(∅)=Π_-.

Como toda c de C vive en Pc (λ(c)≥P⁺(c)^3), cada c disjunta de b tiene una descomposición única c=e t con e⊆P_-, t⊆P_+. Luego, por el propio A^C del doc 149,

    A^C(b)=∑_{t⊆P_+}g(t)∑_{e⊆P_-, et∈C}ν(e).

Si b∈U, por cierre superior A^-(b)=Π_- y A^+(b)=∑_{t⊆P_+}g(t). Sustituyendo κ♭=A^-+A^C−A^+:

    −κ♭(b)=∑_{t⊆P_+}g(t)∑_{e⊆P_-, et∉C, et≠1}ν(e).    (HOLGURA)

La exclusión et=1 resta exactamente Π_- (la única pareja e=t=∅, que no pertenece a C). Todos los sumandos restantes son no negativos.

Reteniendo dos familias disjuntas, (i) t=∅, e≠∅, e∉C y (ii) e=∅, t={x}, x∈P_+, {x}∉C, obtenemos:

    |κ♭(b)| ≥ Π_- [ ∑_{e⊆P_-, e≠∅, e∉C} ∏_{ℓ∈e}1/(ℓ−2)
                          + ∑_{x∈P_+, {x}∉C}1/(x−1) ].

Esto es exactamente Lema 5′ del doc 151 §2. Lema 5 se deduce reteniendo un solo término. La identidad es más fuerte y vale para cualquier capa de subconjuntos no vacíos en Pc, no requiere las cinco condiciones del doc 148. QED.

## 2. Lema de truncamiento [T]

Sea c∈C, d|c, d>1 y L/z^(3/2)<d≤L/z. Por doc 148 la capa se caracteriza por (C0) admisibilidad, (C1) λ(c)<L, (C2) banda, (C3) Π_z(c)<1/2, (C4) c s1(c)^3<L. Las cinco condiciones pasan a d:

- C0: divisores de un libre de cuadrados admisible son admisibles.
- C1: λ(d)≤λ(c)<L por monotonía divisoria del doc 148.
- C2: por hipótesis.
- C3: Π_z(d)=Π_z(c)∏_{ℓ|c/d}(1−1/(ℓ−1))≤Π_z(c)<1/2.
- C4: los primos ausentes de c son también ausentes de d; s1(d)≤s1(c). Así d s1(d)^3≤c s1(c)^3<L. La existencia de s1(c) está garantizada por C4.

Por lo tanto d∈C. QED. No hay límite z≤91 ni hipótesis de capa prima en esta implicación.

Corolario: la capa es la intersección de un ideal de divisibilidad (C1,C3,C4 y límite superior de C2, más universo C0) con el corte inferior estricto r>L/z^(3/2), excluyendo 1. Los subniveles λ y r s1(r)^3 son monótonos bajo divisibilidad; Π_z también.

## 3. Puente alto de W5-b [T], con refuerzo

La definición de ℋ(b) del código 151_lib.py es el conjunto de x∈P_+ tales que existe c∈C con c\b={x}. Para cada x, b{x}∈U. En particular, por definición:

    A⁺(b)=∑_{t⊆P_+}g(t) 1_{bt∈U} ≥ ∑_{x∈ℋ(b)}g(x).

La cota puente que el doc 151 §4 dejó [P] es inmediata y vale incluso fuera de ω≥5. Más fuerte, cualquier t que interseque ℋ(b) es admisible por cierre superior, y:

    A⁺(b) ≥ ∏_{x∈P_+}(1+g(x)) − ∏_{x∈P_+\ℋ(b)}(1+g(x)).

Para cualquier residuo alto puro ρ, también A⁺≥g(ρ)∏_{x∈P_+\ρ}(1+g(x)). No se suman estas últimas cotas sin corregir intersecciones.

Sigue abierto W5-b′: demostrar que una de estas cotas domina A^-+A^C en el régimen requerido.

## 4. Identidad general para b fuera de U y nueva localización

Para t⊆P_+, defínase R(t)=1_{bt∈U}, f(t)=∑_{e⊆P_-: et∈C}ν(e). Tenemos 0≤f≤1 y:

    κ♭(b)=A^-(b)+∑_{R(t)=0}g(t)f(t)−∑_{R(t)=1}g(t)(1−f(t)).    (FILAS)

Identidad por sustitución, para todo b. Si R(t)=0 y f(t)>0, existe c=et∈C disjunto de b. Si t>1 y t>L/z^(3/2), entonces t≤c≤L/z y el truncamiento implica t∈C, contradicción a R(t)=0. Por tanto toda fila positiva no cubierta tiene t=1 o t≤L/z^(3/2), y exige e no vacío cuando t no pertenece a C. En el régimen L/z^(3/2)≥1 basta la segunda desigualdad. Más concretamente f(t)≤Pr(producto de los primos de E > L/(z^(3/2)t)), E con distribución ν.

En la esquina A⁺=0 y sin residuos bajos, ningún c disjunto puede ser puramente bajo o puramente alto. Si existe c=et, ambos son no vacíos y por truncamiento ambos tienen producto ≤L/z^(3/2), mientras et>L/z^(3/2). Esta es una localización necesaria, no una prueba de que no exista tal c.

Advertencia lógica: W5-a (A⁺=0) y W5-b (A^->0) no agotan todos los casos de W5 tal como fueron formulados en el doc 150 §4. Queda A⁺>0, A^-≤0. Allí hace falta A^C−A⁺≤−A^-; FILAS da el criterio exacto. No se afirma un contraejemplo real a W5. La caracterización de los positivos como ω=3 sigue siendo una medición y no una hipótesis automática en una prueba de COUNT.

## 5. Contraste independiente [M]

Se enumeraron las 128 capas arbitrarias (incluida vacía) sobre los 3 primos {5,7,11}, y todos los 7 b no vacíos: 896 pares generados=chequeados, 655 con b∈U, 241 con b∉U. Se calcularon A^-, A^C y A⁺ por sumas directas de fracciones y se contrastaron HOLGURA, Lema 5′, FILAS y ambas cotas altas (ℋ tomada como todos los testigos unitarios de bt∈U). Cero fallos. No se afirma que estos b sean fronteras Rosser; las identidades algebraicas son válidas en esta clase más amplia.

Se reconstruyeron independientemente las capas de los 46 niveles distintos enumerados en 151_clasifica_W5b.py, mediante el predicado exacto del 148 (comparaciones enteras y fracciones); se enumeraron todos los divisores propios no triviales de cada c∈C. Hubo exactamente dos instancias de divisores en banda, ambas en (97,290818), |C|=88, ambas cumplen el lema. Coincide con el censo declarado del doc 151. La prueba no depende de esta escasa evidencia. El script independiente numerico/chat_20261130_verifica_frontera.py reproduce ambos contrastes.

## 6. Inventario revisado

- Lema 5 y 5′ [T]; truncamiento [T]; puente alto [T].
- COUNT: queda la desigualdad global LB′≥UB y el tratamiento de niveles degenerados. HOLGURA da la masa exacta del subestrato b∈U, que es un mayorante de LB′ (más fuerte para comparar), no una prueba de la comparación.
- W5-a1/a2, W5-b′ y sector mixto siguen abiertos; FILAS y truncamiento localizan la masa que puede causar positividad.
- LOC♭, NEG-3, EXT-NET, UNIF-U-2M y Goldbach fuerte no quedan demostradas.
- Doc 152: el crecimiento de Σ_c observado se concentra en nuevos conductores; no se deduce una cota polylog de tres escalas. Este ataque no modifica ese frente de OpenClaw.

No se reivindica novedad bibliográfica; son cierres de lemas abiertos dentro del programa LUMINA.
