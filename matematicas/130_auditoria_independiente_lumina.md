# Auditoría independiente de LUMINA al doc 130 (130a/130b)

**Base auditada:** commit 51c671faf0509b33ee2a2f4407121615630c13df.
**Alcance:** revisión algebraica de 130a/130b, inspección de los scripts originales y reproducción independiente en la PC LUMINA. Esta auditoría no demuestra ni refuta Goldbach.

## 0. Veredicto

- **130a, reagrupación por d″:** la identidad de reindexación es correcta. La positividad de las fibras y la ausencia de cancelación interna de Möbius también son correctas.
- **130a, afirmación de que no puede existir ninguna forma cerrada para Fκ(d″):** no se deduce de la positividad; debe rebajarse a «no hay cancelación de Möbius dentro de la fibra».
- **130a, soporte:** el teorema algebraico es correcto. En los marcos z≤61 la rama G con ρ₁<1/κ es de hecho vacía por una cota elemental exacta, no solo por medición.
- **130b, factorización de EXT-EXT por W(r):** la igualdad escrita es falsa en general porque cuenta un mismo n tantas veces como divisores de capa tenga. Hay contraejemplos exactos ya en z=53.
- **130b, cota π²/6 y límite G₁→K/2:** no están demostrados en el documento entregado; K tampoco se define allí.
- **NET-CUT″:** la reducción entre fibras describe correctamente el obstáculo, pero todavía no da una cota uniforme.
- **Nueva comprobación de LUMINA:** los defectos pequeños observados hasta z=97 no se mantienen en todos los parámetros del marco A: se encontraron niveles válidos con B_ext/Qc = 0.3313 y 0.3568, ver §7.

## 1. Lo que sí queda demostrado en 130a

La reagrupación

    FAR(κ) = Σ_d μ(d)/φ(d) · Fκ(d),
    Fκ(d) = Σ_{r∈Aκ(d)} 1/φ(r) ≥ 0

es una reindexación exacta: n=r·d, gcd(r,d)=1 y φ(n)=φ(r)φ(d). La misma reindexación sin los cortes κ reproduce toda la pieza externa no extrema. No hay objeción algebraica a esta identidad. Ver 130a §§1–2.

También es correcta la conclusión estrecha: en una fibra fija d, todos los pesos internos 1/φ(r) son positivos; el signo de Möbius queda en μ(d). Por tanto, no hay cancelación de Möbius **dentro** de esa fibra.

### Correcciones de formulación

1. La positividad no prueba que sea imposible evaluar Fκ(d) mediante una fórmula cerrada, recurrencia, función generatriz o transformación distinta. Solo descarta una cancelación de signos interna a la suma definida. La frase «por §2 no puede existir una forma cerrada que la evalúe sin enumerar la fibra» es más fuerte que lo demostrado.
2. La identidad Σ_{d|n} μ(d)=0 es la suma sobre el **retículo completo** de divisores de n. La fibra de B_ext o de FAR no contiene todos esos términos: es una subfamilia. El complemento de la serie no se anula por sí mismo; la suma completa se anula y permite expresar una parte como el negativo de la otra. Conviene corregir la redacción de 130a §2 para no confundir la suma completa con la fibra restringida.
3. En §4, el cálculo a(d)(1+F₂(d)) en fibras compartidas combina el extremo individual r′=1 con EXT-FAR. No es la pieza neta EXT-EXT completa, porque el otro extremo r′=n vive en d=1. La afirmación de «mismo signo» es correcta para r′=1 y los términos FAR de esa fibra; el nombre de la suma combinada debe precisarse.
4. G₁=Σ_n 1/φ(n) es una masa extrema bruta. La identidad exacta es B_ext^ext=G₁+R₁, R₁=Σ_n μ(n)/φ(n). Para μ(n)=−1, el término de G₁ se cancela con el extremo r′=1 en otra fibra. Por ello «G₁ carga el 60–78 % de EXT-EXT» debe entenderse como cociente de masas brutas, no como una partición positiva de EXT-EXT.

## 2. El teorema de soporte y la rama vacía

El teorema de 130a §3 es correcto: en el lado G, r′>κL/z y ρ₁<1/κ implican λ(d″)<z/κ².

Además, para el sistema de primos permitido en esta línea, todos los factores primos de d″ son ≥5. Como EXT-FAR exige d″≥2, cualquier d″ no trivial cumple

    λ(d″) ≥ 5³ = 125.

En los marcos z≤61 y κ≥3/2,

    z/κ² ≤ 61/(3/2)² < 28 < 125.

Por tanto, la rama G, ρ₁<1/κ es exactamente vacía en toda esa ventana. Esto puede elevarse de [M] a [T] añadiendo el argumento anterior. La rama dominante observada es G, ρ₁>κ; el teorema no la controla.

La reagrupación y la identidad de fibras son correctas, pero no proporcionan por sí mismas la estimación Mertens requerida. «Tipo Mertens» sigue siendo una descripción del problema pendiente, no una cota demostrada.

## 3. Error exacto en la factorización W(r) de 130b §2

130b afirma

    EXT-EXT = Σ_{r∈capa} (2/φ(r)) W(r),

    W(r) = Σ_{d′∈lados(r), μ(d′)=μ(r), λ(rd′)≥L} 1/φ(d′).

La dificultad es que un mismo n puede tener varios divisores r de capa. Para cada n con μ(n)=+1, **cada** divisor de capa r|n cumple μ(n/r)=μ(r), y cada representación n=r·d′ aparece en lados(r). Definiendo

    m(n) = #{r∈capa : r|n},

la suma del lado derecho es exactamente

    Σ_{n∈N(L), μ(n)=+1} 2 m(n)/φ(n),

no Σ_n 2/φ(n). Es un mayorante por sobreconteo, no una igualdad.

### Contraejemplo exacto

En z=53, L=2585:

    n = 9 928 765 = 5·7·11·17·37·41,
    μ(n)=+1, φ(n)=5 529 600,
    {r∈capa : r|n} = {7,11}.

Las dos representaciones aparecen en W(7) y W(11). Cada una aporta 2/φ(n), mientras que EXT-EXT cuenta una sola vez 2/φ(n). El exceso de este n por sí solo es

    2/5 529 600 = 1/2 764 800.

En el nivel completo, usando fracciones exactas:

- N(L): 7 159 valores.
- Para μ(n)=+1, histograma de m(n): m=1: 1 533; m=2: 1 533; m=3: 512.
- 2 045 valores positivos tienen m(n)>1.
- EXT-EXT/Qc contando n una sola vez: 0.598562317755672.
- Suma de W(r)/Qc: 0.6304312707759147.
- Sobreconteo/Qc: 0.03186895302024267.

La misma discrepancia aparece en z=61, L=3450: EXT-EXT/Qc=0.3804082380298077 frente a 0.3909768181785725 por la suma sobre r.

El script reproducible numerico/130_lumina_audit_ext_ext_multiplicity.py está incluido en esta rama. La corrección exacta es introducir 1/m(rd′) en cada representación o fijar una asignación canónica r*(n). Si W(r) se quiere usar solo como mayorante, debe cambiarse el signo de igualdad por ≤ y demostrarse después la cota del mayorante corregido. Los valores de EXT-EXT que imprime 130b_uniforme.py no quedan invalidados por este error: ese script suma sobre N(L) como conjunto de n únicos y no usa la fórmula W(r).

## 4. La cota π²/6 y el límite de G₁

El resumen 130 presenta como [T]

    EXT-EXT ≤ (π²/6)(1+o(1)) Qc,
    G₁ → (K/2)(1+o(1)) Qc ≈ 0.7413 Qc.

Pero 130b no incluye la demostración, las hipótesis precisas del límite, ni la definición de K. 130b_uniforme.py tampoco demuestra esos límites: calcula valores finitos de EXT-EXT y FULL. Hasta que se aporte la derivación, ambos enunciados deben marcarse [P] o enlazarse a un teorema previo con sus hipótesis. El error de multiplicidad en W(r) impide usar la igualdad de §2 como demostración de esos límites; aún podría servir un mayorante si se reescribe y se acota.

## 5. EXT-NET no queda reducido solo a F(L)

130b define

    F(L) = Σ_{términos externos no extremos, u(r′)<1} μ(d″)/φ(n).

Eso no es toda B_ext^ne: quedan los términos con u(r′)≥1. Además, EXT-FAR(κ) es solo la subfamilia que satisface simultáneamente el corte de ρ₁ y el corte de banda; el complemento κ-cercano sigue dentro de B_ext^ne. En 130a, la masa κ-cercana representa 59,2 % de la masa absoluta pooled de B_ext^ne para κ=2. No se puede descartar esa masa por tamaño absoluto ni identificar F(L) con toda la pieza resistente sin una descomposición exacta y una cota del residuo.

La forma completa correcta del problema sigue siendo NET-CUT″: controlar la suma firmada de todas las fibras completas, junto con los extremos. F(L) puede ser una subruta dominante, pero falta demostrar que los demás términos son acotables.

## 6. Auditoría de implementación y reproducción

### 130a

- Ejecuté el script original 130a_reagrupacion.py en la PC LUMINA. K1–K4 pasan en 14 de los 15 niveles; el último nivel z=61 seguía ejecutándose al cerrar esta nota. No declaro finalizada la corrida completa.
- Comparé la clasificación flotante de κ con las desigualdades enteras exactas en z=37, L=1286 (12 354 pares) y z=53, L=2585 (1 508 650 pares): cero discrepancias para κ=3/2, 2, 4 en ambos niveles.
- Aun así, el script original usa math.log, z**du y rho1 flotante para seleccionar EXT-FAR. K1 verifica la reagrupación exacta de la selección obtenida, no que la selección flotante sea idéntica a la definición real en todos los niveles. Conviene sustituirla por comparaciones enteras:
  - para κ=a/b, rho<1/κ equivale a a*r′*λ(d″)<b*L;
  - rho>κ equivale a b*r′*λ(d″)>a*L;
  - el lado u<1 lejano equivale a b*z*r′>a*L;
  - el lado u>3/2 lejano equivale a b²*L²>a²*r′²*z³.
- gen_terms y chk_terms se incrementan consecutivamente en el mismo bucle y en la misma rama. Su igualdad no es un control independiente de cobertura. gen_divs sí es una recursión exhaustiva sobre divisores, pero el contador no aporta una segunda enumeración. K3 (F(d)>0 en toda fibra no vacía) es consecuencia directa de que F es suma de pesos positivos.
- El documento cita 130a_supl.py para la distribución de tamaños de d″; no encontré ese archivo en numerico/130a_supl.py en el commit auditado. El script principal no calcula los porcentajes d″≤z, d″≤z² ni el reparto completo de λ(d″). Debe publicarse la ruta exacta del suplemento para auditar esas cifras.

### 130b

Ejecuté run_level del script original sobre ambos niveles z=97. Reproduje:

| z | L | N | EXT-EXT/Qc | B_ext^ne/Qc | defecto/Qc | FULL/Qc |
|---:|---:|---:|---:|---:|---:|---:|
|97|8386|3 932 142|0.6799136095|−0.6703470684|0.0095665411|1.2328614984|
|97|10507|3 932 141|0.6799136095|−0.6448251293|0.0350884802|1.2105182093|

También calculé B_ext de forma independiente por reagrupación exacta de primeros prefijos infractores, sin usar level_sums; los cocientes exactos fueron 0.009566541051 y 0.035088480198, coincidentes con la tabla a la precisión mostrada.

El ok de run_level no valida el defecto: valida la suma de buckets de EXT-EXT y el recorrido de N. sd/defecto procede de level_sums en flotante. Asimismo, FULL/Qc>1.21 solo muestra que ese mayorante absoluto no puede probar una meta C₁≤1 en esos niveles; no refuta una cota uniforme con C₁>1.21 ni demuestra que FULL/Qc sea no acotado. La expresión «ruta refutada» debe indicar explícitamente cuál es la constante objetivo. La identidad B_ext=Sd es algebraica en el 129a, pero para una auditoría computacional completa el script debe comparar Sd con una segunda evaluación independiente de B_ext en esos niveles. La reproducción independiente por prefijos anterior sí cubre ese punto para los dos niveles z=97.

Nota de portabilidad: 130b_uniforme.py importa resource incondicionalmente; el módulo no existe en Python nativo de Windows. Funciona en Linux/WSL, o debe protegerse ese import si se pretende ejecutar desde Windows.

## 7. Escalado independiente por encima de z=97

La búsqueda exacta de LUMINA, publicada en la rama lumina/130-prefijos-exactos, amplía el rango:

| z | L | s primo | B_ext/Qc |
|---:|---:|---:|---:|
|4999|18 742 499|166 566 693 331|0.331301265498|
|10007|75 105 035|1 336 135 307 141|0.356829691059|

En ambos casos se verifican por aritmética entera que z y s son primos, z≤s, s³<z¹⁰ y L=floor(z⁵/s). Para z=4999 y z=10007, una segunda implementación independiente que enumera el conjunto admisible V y calcula la suma capa/nivel coincide exactamente en fracciones con la reagrupación por prefijos (diferencia racional 0). El caso z=4999 tiene |V|=10 902 y 523 conductores de capa; z=10007 tiene |V|=36 460 y 1 067 conductores.

Estos niveles no pertenecen necesariamente a la muestra finita de 60 primos usada por frame_levels; sí satisfacen las desigualdades del marco A. Por ello son pruebas dirigidas adicionales, no parte de los 17 niveles exhaustivos de 130b. Si el antiguo 0.32 citado en 129a era una cota universal pretendida para B_ext/Qc, z=4999 la contradice. En todo caso, estos datos muestran que el máximo ≤0.093 observado hasta z=97 no puede extrapolarse a todos los parámetros del marco A. No refutan una cota O(Qc) con una constante mayor ni Goldbach.

Scripts y resultados reproducibles de esta extensión:
lumina/130-prefijos-exactos/numerico/130_lumina_prefijos_entero.py,
130_lumina_verificacion_independiente.py y
130_lumina_verify_high_z.py y 130_lumina_exact_far_boundary_check.py.

## 8. Qué debe corregirse antes de cerrar 130

1. Cambiar la igualdad W(r) por la fórmula con multiplicidad o por una asignación canónica de n.
2. Aportar la demostración completa de π²/6 y definir K; si no, cambiar [T] por [P].
3. Escribir NET-CUT″ como la suma completa de fibras y separar explícitamente el residuo de F(L) con u≥1.
4. Limitar la afirmación de «no hay forma cerrada» a «no hay cancelación de Möbius dentro de la fibra».
5. Corregir la explicación de la suma completa de Möbius frente al subconjunto complementario.
6. Reemplazar los cortes flotantes por comparaciones enteras y hacer independiente el control de cobertura.
7. Publicar el suplemento de soporte y distinguir masa ponderada de conteo de términos.

**Veredicto final:** 130a aporta una reagrupación exacta útil, pero no una cota. 130b contiene una igualdad falsa en W(r), una cota asintótica sin demostración visible y una reducción incompleta a F(L). Sus medidas hasta z=97 sí se reproducen; no justifican uniformidad. El problema sigue abierto y más precisamente formulado, pero NET-CUT″ continúa pendiente.


## 9. Addendum tras el doc 131 (2026-11-28)

**Este addendum actualiza el inventario; no revoca los defectos algebraicos de §3–4.**

### 9.1 P-NEAR y P-FAR: refutaciones aceptadas tras comprobación de la estructura

La construcción de fibras de Claude Code en doc 131 es distinta de la fibra fija d″ de 130a. Fija el primo mayor q₁ de d′=q₁d″ y deja variar d″ sobre primos menores que q₁. Por ello no contradice la positividad de Fκ(d″) en 130a: son dos particiones diferentes del mismo conjunto de pares.

Para P-NEAR, la subfamilia que basta para la cota inferior es:
- p₀ primo de capa con z^(1/2+ε) < p₀ < z^(2/3−ε);
- q₁ primo con z^(2/3+ε) < q₁ < z^(1−ε);
- q₂ primo permitido con 5 ≤ q₂ < z^(1/3−ε).

Para u_L→2 y ε fijo pequeño, p₀<q₁, q₂<p₀, p₀q₁q₂<L y q₁³≥L. Luego d′=q₁q₂ tiene μ(d′)=+1, r=p₀ y d′ pertenecen a Near(p₀): λ(d′)≥q₁³≥L impide d′∈Vhat^(p₀), y λ(p₀d′)≥q₁³≥L impide d′∈V^(p₀). Cada término aporta exactamente 1/[(p₀−1)(q₁−1)(q₂−1)] a la suma de capa de P-NEAR.

Aplicando Mertens a las tres ventanas y haciendo ε→0 después de z→∞ se obtiene

    Σ_capa P_near/φ ≥
    log(4/3) log(3/2) (log log z + O(1)).

Como Qc(z) ~ cQ/log z, P-NEAR/Qc→∞. La fórmula general de doc 131 debe entenderse con la condición q₂∤p₀; en la subfamilia anterior q₂<p₀, así que la coprimalidad queda automática. La refutación asintótica no depende de la omisión notacional de esa condición. Comprobación finita independiente en z=53, L=1756, p₀=5, q₁=13: d″=7 y 11 producen d′=91 y 143, con p₀d′=455 y 715 menores que L, λ(d′), λ(p₀d′)≥13³=2197 y μ(d′)=+1; la masa exacta es 1/72+1/120=1/45. Como control Far, q₁=29, q₂=23 da p₀q₁q₂=3335≥L y μ(q₁q₂)=+1.

Para P-FAR, si p₀ está en la capa prima, p₀<L/z^(3/2) y p₀<z^(2/3+o(1)). Los pares q₁>q₂>z^(3/4), ambos menores que z, cumplen q₁,q₂>p₀, μ(q₁q₂)=+1 y p₀q₁q₂>L. Por tanto están en Far(p₀), y

    P_far(p₀) ≥ 1/2 ·
       (Σ_{z^(3/4)<q<z} 1/(q−1))² + o(1)
      → 1/2 log²(4/3) > 0.

La suma sobre p₀ de capa, ponderada por 1/(p₀−1), tiene masa tendiendo a log(4/3); así P-FAR también tiene límite inferior positivo, mientras Qc→0. **Dictamen:** acepto las refutaciones de P-NEAR y P-FAR [T], bajo el régimen u_L→2 y la definición de capa de los docs 123b/125a.

La fibra q₁ completa contiene ambos signos de μ(d″). El subconjunto ω(d″) impar produce P-NEAR positivo; los signos opuestos pertenecen a M-NEAR. Así se entiende cómo P-NEAR puede crecer mientras el neto con signo de la fibra todavía podría cancelarse. Esta observación no demuestra esa cancelación uniforme.

### 9.2 P-MASS muere; el neto no

La identidad

    SM = Snet + SP

es exacta. El doc 125a ya da SM/Qc→∞ para u_L→2. Por tanto, si NET-CUT proporciona Snet≤C₁Qc y P-MASS proporciona SP≤C₂Qc, se deduce SM≤(C₁+C₂)Qc, contradicción. La falsa es P-MASS; no NET-CUT.

La identidad nueva

    Σ_capa δ⁺/φ = ℬ_ext + Σ_capa δ⁻/φ

también es exacta, pues ℬ_ext=Σδ/φ por 129a. El reemplazo correcto para la banda alta es la pareja de hipótesis pendientes:

- **EXT-NET:** ℬ_ext≤C₁Qc, con C₁=O(1) por demostrar;
- **NEG-δ:** Σδ⁻/φ≤C₂Qc, con C₂=O(1) por demostrar.

Juntas implican la cota de δ⁺ que requiere BAND-δ-HI′. La medición ≤0,024Qc para NEG-δ en z=53…151 es evidencia [M], no una demostración uniforme [T].

### 9.3 Corrección del alcance de la medición 0,093

El 0,093Qc de 130b es el máximo de los 17 niveles seleccionados y recorridos exhaustivamente; no es el máximo de todos los niveles del marco A. La selección de 129a/130b capaba cuatro niveles próximos a u_L=2 más un nivel grande que ni siquiera pertenece a ℒ_A. Doc 131 amplía al marco completo y obtiene ℬ_ext/Qc de 0,2656–0,3925 para z=53…151. Por tanto, debe retirarse toda extrapolación de «defecto≤0,093Qc» como cota de marco completo.

Los dos niveles altos adicionales de LUMINA (z=4999 y 10007) sí se reprodujeron en la PC: la verificación exacta por prefijos y una segunda enumeración de V coinciden como fracciones, con 0,331301265498 y 0,356829691059. Son compatibles con la corrección de doc 131, no contraejemplos a EXT-NET con constante O(1).

### 9.4 Consecuencia para la auditoría del 130

1. 130a sigue siendo una reindexación exacta útil; su positividad por fibra d″ no excluye una agrupación alternativa por q₁.
2. La igualdad W(r) de 130b sigue siendo falsa por multiplicidad. El doc 131 no la corrige. El W(r) no ponderado cuenta exactamente Σ_{n, μ(n)=1} 2m(n)/φ(n), no EXT-EXT. Puede conservarse como mayorante, nunca como igualdad; para igualdad se requiere 1/m(n) o una asignación canónica.
3. La cota π²/6 y el límite G₁→K/2 siguen sin demostración visible en 130b. La síntesis los clasifica [T], pero el desarrollo no aporta la prueba ni define K; la igualdad errónea de W(r) no puede servir de justificación.
4. F(L) de 130b, restringida a u(r′)<1, no es toda ℬ_ext^ne. La ruta debe formularse con la suma completa con signo EXT-NET, no identificarse con ese subconjunto.
5. La meta actual ya no es P-MASS. Es EXT-NET + NEG-δ; P-NEAR, P-FAR y P-MASS quedan retiradas como hipótesis positivas independientes.

## 10. R1/R2 de DIST-LOC: alcance que debe preservarse

La revisión de Muse no cambia el veredicto del 130, pero corrige la contabilidad del frente paralelo:
- DIST-D implica la obstrucción de módulos fijos solo si se conserva su cuantificación uniforme en N; el traslado debe admitir A≈N^(c*) y el coste O(Ad log N).
- En doc 94 §6 el factor del momento por bloques es A, y el objetivo suficiente literal es ℬ_A≪N²/(A log³N). El A² pertenece a la ruta distinta ℳ_Ω de docs 100/108; no deben confundirse.
- LOC.1 y Gauss/criba grande quedan verificados dentro de su alcance. Brun–Titchmarsh cierra el tratamiento presentado solo para A≤N^(1/2−δ), no todo A≤N^(1−ε).
- El módulo exterior E_A es clásico en el rango polilogarítmico usado por la cadena; permanece abierto en la banda exp(√log N)≪A≤exp((log N)^(3/4)).

Nada de R1/R2 demuestra DIST-LOC, DIST-D ni Goldbach. La auditoría del 130 y el frente DIST-LOC son rutas distintas que pueden coexistir, con sus hipótesis y rangos explícitos.

**Veredicto actualizado:** la refutación de las cotas separadas P-NEAR/P-FAR/P-MASS fortalece la razón para estudiar la suma con signo, pero no prueba EXT-NET ni NEG-δ. La identidad W(r) defectuosa y la ausencia de prueba de π²/6 siguen siendo reparos concretos del doc 130b. Goldbach fuerte continúa abierta.


## 11. Doc 132 y el nuevo frente (EXT-NET)/(NEG-δ) — 2026-11-28

### 11.1 Rectificaciones del 130 aceptadas

El commit público 4367ae44 integra correctamente la respuesta 132 en 130a, 130b y la síntesis:
- La identidad con W(r) sin corrección es falsa por multiplicidad; la identidad con W̃(r) y peso 1/m(n) es exacta.
- La cota π²/6 y el límite K/2 quedan [P], no [T]; K no está definida en esta línea.
- ℬ_ext^ne = F(L) + ℬ^resto; NET-CUT″ debe abarcar ambas piezas.
- ℬ_ext^ext = G₁ + R₁, con R₁ = Σ μ(n)/φ(n).

No hay objeción adicional a esas cuatro correcciones. La rama principal registra la rectificación, sin borrar el antecedente. Doc 132: matematicas/132_respuesta_auditoria130.md.

### 11.2 Familia 𝒢: definición suficiente para hacer rigurosa la divergencia

La expresión «q pequeño» del informe de Claude Code debe fijarse cuantitativamente. Una subfamilia segura, para niveles del marco A con u_L = log L/log z → 5/3 desde arriba, es, fijado 0 < ε < 5/18,

    𝒢_ε(z) = { r = q p :
       q,p primos, 5 ≤ q ≤ z^(1/6),
       z^(1/6+ε) < p < z^(4/9) }.

Para z grande, q < p, r es libre de cuadrados y

    u_r = u_L − log(q)/log(z) − log(p)/log(z)
         ∈ [19/18 + o(1), 3/2 − ε + o(1)].

Además:
- λ(qp) = p³ < L;
- si q₀ es el menor primo permitido que no divide qp, q₀ ≤ 11 y q₀³qp < L;
- Π(qp) = Π_full·((q−1)/(q−2))·((p−1)/(p−2)) < 1/2 para z suficientemente grande, pues el factor local es ≤ 8/5 y Π_full→0.

Por tanto 𝒢_ε está dentro de la capa no degenerada. Como

    g(qp) = 1/((q−2)(p−2)),

Mertens da

    Σ_{r∈𝒢_ε(z)} g(r)
      ~ log((4/9)/(1/6+ε)) · log log z
      → ∞.

Esta subfamilia evita depender de la expresión informal «q pequeño» y mantiene u_r separado de ambos extremos de la capa. El coeficiente es positivo para el rango indicado de ε.

### 11.3 Implicación lógica correcta: media ponderada por g

Sean

    B_ext(L) = Σ_capa δ(r)/φ(r),
    N_δ(L)   = Σ_capa δ⁻(r)/φ(r),

y supónganse EXT-NET: B_ext(L) ≤ C₁ Q_c(L), y NEG-δ: N_δ(L) ≤ C₂ Q_c(L). Usando Π(r)/φ(r) = Π_full g(r) y Q_c = Π_full M_full,

    Σ_{r∈𝒢_ε} g(r)·δ⁺(r)/Π(r)
       ≤ (C₁+C₂) M_full(z) = O(1).

Como Σ_𝒢ε g(r) ≍ log log z, se sigue que

    [Σ_𝒢ε g(r)·δ⁺(r)/Π(r)] / [Σ_𝒢ε g(r)]
       = O(1/log log z) → 0.

**La media forzada a tender a cero es la media ponderada por g, de δ⁺/Π.** No es, sin más, la media aritmética de δ/Π. Y una cota inferior positiva en 𝒢 contradice la pareja EXT-NET + NEG-δ; por sí sola no refuta EXT-NET si una masa negativa no controlada fuera de 𝒢 pudiera cancelarla. Esta distinción debe conservarse en cualquier síntesis posterior.

### 11.4 Auditoría del soporte empírico del informe de Claude Code

El informe es explícito: PROPUESTA pendiente de contraste de Muse, no revisión independiente. La lectura del script confirma además que sus salidas publicadas no calculan todavía la media ponderada sobre 𝒢:

- decompose_max calcula mean = tot/G sobre **toda la capa** (ev["Bext"]/ev["G"]), no sobre 𝒢.
- La columna compuestos es total − primos: incluye todos los conductores compuestos, no solo los de dos primos q·p. Por ello los valores 0,15 / 0,33 / 0,41 no pueden atribuirse íntegramente a 𝒢.
- far_scan imprime los seis conductores de mayor aporte y sus δ/Π; ejemplos como r=35 y r=55 son instancias individuales, no una media de la familia.
- La parte exacta del barrido de la serie llega a z=1009 (con el nivel más alto omitido por coste); los niveles propios z>1009 usan coma flotante. El propio informe declara esta diferencia.

Así, la tendencia del neto global y la de los conductores individuales son evidencia [M], pero no sustituyen la medición específica de la media g-ponderada sobre 𝒢_ε.

### 11.5 Comprobación adicional en la PC LUMINA

Se filtraron conductores con exactamente dos factores primos y se calculó la media g-ponderada de δ/Π en el nivel bajo u_L≈5/3. La ruta exacta Frame del script da en z=1009, L=101504, para q=5 y p con x_p∈(1/6,5/9):
- 5 conductores: r=35,55,65,85,95;
- masa g = 0,175836799366;
- media ponderada δ/Π = **0,523188393761**, con fracciones exactas.

El filtro adicional de low_level_eval (coma flotante) da:
- z=10007, q=5: 21 conductores, masa g=0,2941213, media=**0,6232558**;
- z=25013, q=5: 36 conductores, masa g=0,3344890, media=**0,6576839**.
- En z=25013, la subfamilia más estricta q≤z^(1/6), 1/6<x_p<4/9 tiene 21 conductores, masa g=0,2941213, media=**0,7231642**, mínimo δ/Π=0,2842.

Estos resultados son un filtro nuevo sobre el evaluador de Claude Code, no una segunda implementación independiente. El dato z=1009 sí se calculó con enteros exactos; z=10007 y 25013 son flotantes. A z=25013 el corte q≤z^(1/6) solo admite q=5: todavía no se observa el crecimiento de la población q que produce la divergencia log log z. Es evidencia favorable a una cota inferior en la rebanada q=5, no prueba de una cota uniforme sobre 𝒢_ε.

La descomposición exacta del mismo nivel z=1009 muestra por qué no basta con trasladar la FL del modelo: para q=5 y p=7,11,13,17,19, (Ŝ−Π)/Π está entre 1,4114 y 1,7605, mientras E/Π está entre −0,8271 y −1,3134; el residuo δ/Π queda positivo, entre 0,4268 y 0,5843. En esos cinco casos E_Rem=0 y el desplazamiento total es el lado Add negativo. **E no es despreciable**: el lema buscado debe controlar el desplazamiento dentro de la familia q·p, no solo el término principal del modelo.

### 11.6 Blanco teórico actualizado

El blanco preciso es demostrar o refutar una de estas dos alternativas:

1. **Obstrucción:** existe c>0 tal que la media g-ponderada de δ⁺/Π sobre 𝒢_ε tiene liminf ≥c (bastaría una cota uniforme δ/Π≥c). Esto contradice EXT-NET + NEG-δ.
2. **Escape:** esa media tiende a cero, con tasa suficiente — la cota derivada exige O(1/log log z) —, lo que deja viva la pareja.

La medición actual no decide entre ambas. El resultado más útil hasta ahora es que, en la rebanada q=5, δ/Π permanece positivo y E cancela una fracción grande del exceso del modelo. La generalización uniforme cuando q crece con z sigue sin prueba. **EXT-NET y NEG-δ permanecen [P]; Goldbach sigue abierta.**


## 12. Estructura exacta de un conductor q·p y perfil experimental — 2026-11-28

### 12.1 Lema de los términos d′ primos [T]

En la subfamilia 𝒢_ε de §11.2, escribamos
a = log(q)/log(z), b = log(p)/log(z), con a≤1/6 y 1/6+ε < b < 4/9, y u_L→5/3. Para todo primo permitido t distinto de q,p,

    q p t ∈ V⁺(L)  ⇔  t³ < L.

**Prueba.** Si t>p, la factorización de qpt es (t,p,q); sus únicas condiciones impares son t³<L y t p q³<L. La segunda es automática porque
u_L/3 + b + 3a ≤ 5/9 + 4/9 + 1/2 = 3/2 < 5/3.
Si q<t<p, la factorización es (p,t,q); p³<L y p t q³<L son automáticas porque 2b+3a ≤ 8/9+1/2 < 5/3.
Si t<q, la factorización es (p,q,t); p³<L y p q t³<L son automáticas porque b+4a ≤ 4/9+2/3 < 5/3.
En los tres casos el tamaño qpt<L. Si t³≥L, necesariamente t>p (p<z^(4/9)<L^(1/3)) y falla la primera condición. ∎

Para el soporte modelo, λ(t)=t³, luego

    t ∈ Vhat^(qp) ⇔ qp t³ < L ⇔ t < (L/(qp))^(1/3) = z^(u_r/3).

Por tanto, el término de un primo t:
- pertenece a Add = V^(qp)\\Vhat^(qp) exactamente cuando z^(u_r/3) ≤ t < z^(u_L/3);
- pertenece a Out = (V^(qp) ∪ Vhat^(qp))ᶜ exactamente cuando z^(u_L/3) ≤ t < z.

Con a(t)=−1/(t−1), sus contribuciones son

    E_Add^(1)(qp) = −Σ_{z^(u_r/3)≤t<z^(u_L/3)} 1/(t−1)
                  = −log(u_L/u_r) + o(1),

    M_Out^(1)(qp) =  Σ_{z^(u_L/3)≤t<z} 1/(t−1)
                  =  log(3/u_L) + o(1),

por Mertens. Son piezas exactas de E_Add y M, respectivamente; **no son por sí solas δ/Π**, porque las contribuciones con ω(d′)≥2 y la normalización por Π siguen interviniendo.

### 12.2 Reagrupación exacta por tres intervalos de primos [T]

Para cualquier d′ coprimo con qp, factorícese de forma única

    d′ = A B C,
    A: primos ℓ>p;  B: q<ℓ<p;  C: ℓ<q.

La factorización decreciente de qp d′ queda ordenada por bloques:

    A↓, p, B↓, q, C↓.

Esto da la descripción exacta de la diferencia entre V^(qp) y Vhat^(qp):

- **Bloque A:** posiciones y productos parciales coinciden con los de d′; el modelo usa nivel L/(pq), mientras el soporte real usa L. Las condiciones reales son más débiles por el factor pq.
- **Bloque B:** insertar p desplaza las posiciones una unidad; insertar q queda después de B. La paridad de las condiciones se invierte y, cuando la condición real está activa, su producto parcial gana p pero no q: la diferencia de umbral es el factor q.
- **Bloque C:** insertar p y q desplaza las posiciones dos unidades y multiplica el producto parcial por pq. La paridad se conserva y la condición real coincide exactamente con la condición del modelo a nivel L/(pq).
- **p y q:** introducen dos condiciones de frontera cuya activación depende de ω(A) y ω(A)+ω(B).

La condición de tamaño qpABC<L coincide exactamente con ABC<L/(pq) del modelo. Por tanto, el único bloque con inversión de paridad es B=(q,p); A y C conservan la paridad, aunque A cambia de umbral. La suma δ(qp) queda reducida a un problema de transferencia de paridad a través de B, con dos fronteras. Esta es una reindexación exacta; todavía no es una evaluación asintótica.

### 12.3 Perfil experimental de la rebanada q=5 [M]

Para p con 1/6 < x_p < 4/9, el filtro de PC produce:

| z | Número de p | Media g-ponderada δ/Π | Media del perfil log((5/9)/x_p) |
|---:|---:|---:|---:|
| 1009 | 5 | 0,52319 (exacta) | 0,49517 |
| 10007 | 14 | 0,67278 (flotante) | 0,64473 |
| 25013 | 21 | 0,72316 (flotante) | 0,68766 |

El promedio continuo que predice Mertens para ese perfil es

    ½·(log²(10/3) − log²(5/4)) / log(8/3) = 0,71356.

En z=25013, la media medida 0,72316 está cerca de 0,71356. Para la misma subfamilia, el mínimo medido δ/Π es 0,2842. El ajuste puntual δ/Π ≈ log((5/9)/x_p) es solo una **conjetura de perfil**: hay desviaciones individuales y no se ha demostrado uniformidad.

Como contraste, sobre todos los conductores con exactamente dos factores primos y x_p∈(1/6,5/9), la media g-ponderada medida es 0,61835 (7 conductores) en z=1009, 0,66939 (51) en z=10007 y 0,71936 (107) en z=25013. El crecimiento es evidencia [M], no límite.

### 12.4 El siguiente lema que merece el esfuerzo

La identidad de §12.2 sugiere atacar primero una cota uniforme para la transferencia de paridad en B=(q,p), no una cota global de E para todo r. Un objetivo suficiente sería demostrar, para algún c_ε>0,

    δ(qp)/Π(qp) ≥ c_ε
    para q≤z^(1/6), z^(1/6+ε)<p<z^(4/9),

o al menos una cota inferior positiva para su media g-ponderada. Junto con Σ_𝒢ε g(qp) ≍ log log z, esto contradice EXT-NET + NEG-δ.

La prueba debe sumar conjuntamente las configuraciones con ω(d′)≥2 en A, B y C. Los términos primos de §12.1 identifican las fronteras, pero no controlan la cancelación entre los términos compuestos. **La hipótesis de perfil logarítmico no se eleva a [T].** El frente continúa abierto.


## 13. (TRUNC-G): asintótica de la ventana q₁³ ≥ L — 2026-11-28

### 13.1 Geometría exacta de la fibra

Fijemos q, y una sucesión p=p(z) con

    log p/log z → ξ ∈ (1/6, 5/9),   u_L=log L/log z → 5/3.

Sea r=qp y

    Q_r(z,L) = { y=q₁ ∈ 𝒫_z : y³ ≥ L, y>p, r y<L }.

Para z grande, Q_r contiene los primos y entre z^(u_L/3) y z; además p<y y ry<L. Si d′=y d″, con P⁺(d″)<y, entonces y es el primer primo de las listas decrecientes de d′ y de r d′. Como y³≥L, falla la primera condición impar tanto en V̂^(r) (nivel L/r) como en V^(r) (nivel L), independientemente de d″. Por tanto, en esta ventana,

    d′ ∈ Out(r)  ⇔  r y d″ ≥ L,

y la fibra real es exactamente la suma truncada por tamaño

    T_r(y) = S_y(X),     X = L/(r y),

    S_y(X) = Σ_{d″<X, P⁺(d″)<y, (d″,qp)=1} μ(d″)/φ(d″).

Aquí Err^V=Err^V̂=0 en la ventana Q_r: no es una hipótesis, sino consecuencia de y³≥L.

### 13.2 Lema de suma parcial de Möbius-totiente en números y-suaves [T]

Definamos

    a_{q,p}(n) = μ(n)/φ(n)
    si n es libre de cuadrados y (n,3qp)=1,
    y 0 en otro caso,

y A_{q,p}(x)=Σ_{n≤x}a_{q,p}(n). Su serie de Dirichlet es

    F_{q,p}(s) = Π_{ℓ≥5, ℓ≠q,p} (1 − ℓ^(−s)/(ℓ−1))
               = H_{q,p}(s)/ζ(1+s),

donde H_{q,p} tiene serie de Dirichlet absolutamente convergente en Re(s)>−1. En efecto, el factor local regularizado es

    (1 − ℓ^(−s)/(ℓ−1))/(1 − ℓ^(−1−s))
      = 1 − Σ_{j≥1} 1/((ℓ−1)ℓ^{j(1+s)}),

y sus coeficientes tienen norma absoluta ponderada finita para todo exponente de peso <1; los factores omitidos 2, 3, q, p son uniformemente controlados.

La región clásica libre de ceros de ζ y la convolución con μ(n)/n dan

    A_{q,p}(x) ≪ exp(−c√log x),

uniformemente para q,p≥5. En particular,

    C_{q,p} := ∫₁∞ A_{q,p}(v) dv/v
             = lim_{s↓0} F_{q,p}(s)/s
             = 3·q/(q−1)·p/(p−1)
               ·Π_{ℓ≥5, ℓ≠q,p}(1 − 1/(ℓ−1)²)  > 0.

Sea y un primo permitido, y x=y^α con 1<α<2. Todo n≤x que no sea y-suave tiene exactamente un factor primo ℓ≥y, porque x<y². Escribiendo n=ℓm, necesariamente m<y y

    a_{q,p}(ℓm) = −a_{q,p}(m)/(ℓ−1).

De aquí sale la identidad exacta

    S_y(x) = A_{q,p}(x)
             + Σ_{y≤ℓ≤x} A_{q,p}(x/ℓ)/(ℓ−1).

Por el teorema de los números primos, al cambiar v=x/ℓ,

    Σ_{y≤ℓ≤x} A_{q,p}(x/ℓ)/(ℓ−1)
      ~ (1/log x) ∫₁^{x/y} A_{q,p}(v) dv/v
      ~ C_{q,p}/(α log y).

El término A_{q,p}(x) es menor orden. Por otro lado, Mertens da para la fibra completa

    T_full(y;qp)
      = Π_{5≤ℓ<y, ℓ≠q,p}(1 − 1/(ℓ−1))
      ~ e^(−γ) C_{q,p}/log y.

Por tanto, para α en compactos de (1,2),

    **S_y(y^α)/T_full(y;qp) → e^γ/α.**                 (Q-SMOOTH)

Este resultado no usa una hipótesis de aleatoriedad de μ: procede de separar el único primo ≥y y de la estimación PNT de A_{q,p}.

### 13.3 Límite de la contribución completa de Q_r

Pongamos t=log y/log z, U=u_L−ξ. En Q_r,

    α(y) = log(L/(q p y))/log y
          = (u_L−ξ−log q/log z−t)/t.

La región X≥y equivale asintóticamente a

    u_L/3 ≤ t ≤ (u_L−ξ)/2,

y allí 1<α<2, porque ξ>1/6. Aplicando (Q-SMOOTH),

    T_r(y)/T_full(y;qp) ~ e^γ/α(y).

En la región X<y, la condición de suavidad es automática y T_r(y)=A_{q,p}(X). Como

    X ≥ L/(q p z) = z^(2/3−ξ+o(1)) → ∞,

la cota PNT hace que esa región aporte o(Π(qp)). El borde α=1 se controla con la cota uniforme S_y(x)=O(1/log y), obtenida de la misma identidad de 13.2.

Además,

    T_full(y;qp)/Π(qp)
       = Π_{ℓ<y}(1−1/(ℓ−1))/Π_{ℓ<z}(1−1/(ℓ−1))
       ~ 1/t.

La medida armónica de primos satisface
Σ_y (1/(y−1)) f(log y/log z) → ∫ f(t)dt/t. Por tanto,

    (1/Π(qp)) Σ_{y∈Q_r} T_r(y)/(y−1)
      → e^γ ∫_{u/3}^{(u−ξ)/2} dt/[t(u−ξ−t)]
      = e^γ/(u−ξ) · log((2u/3−ξ)/(u/3)).

Con u→5/3 obtenemos el término principal explícito

    **C_Q(ξ) = e^γ/(5/3−ξ) · log(2−9ξ/5) > 0.**       (Q-MAIN)

Ejemplos: C_Q(1/4)=0,5510; C_Q(0,37)=0,3958; C_Q(4/9)=0,2657. El coeficiente tiende a 0 al acercarse ξ a 5/9, pero es uniformemente positivo en cualquier compacto interior de (1/6,5/9).

### 13.4 Corrección de la lectura de las fibras completas

El mismo cálculo de Mertens, sin el factor de truncación Q-SMOOTH, da

    (1/Π(qp)) Σ_{y∈Q_r} T_full(y;qp)/(y−1)
      → ∫_{u/3}^1 dt/t²
      = 3/u−1 → **4/5**.

En consecuencia, la cola de tamaño en esta ventana no es o(Π):

    (1/Π(qp)) Σ_{y∈Q_r} Err^tam_{qp}(y)/(y−1)
      → **4/5 − C_Q(ξ)**.

La afirmación de §3 de Doc 133 «cada fibra completa es O(1/log y), luego la suma de fibras completas no puede sostener δ/Π» no es válida: después de sumar con el peso 1/(y−1), la contribución es 4Π(qp)/5. La pequeñez fibra a fibra no sobrevive a la suma sobre y.

Esto también obliga a corregir las hipótesis de (TRUNC-G-MAIN): en Q_r no se pueden descartar como o(Π) ni las fibras completas ni Err^tam fuera de A_q. Su suma tiene un término principal explícito. La cantidad que realmente queda en la fibra Out es C_Q(ξ)Π(qp), no el anillo A_q aislado.

### 13.5 El anillo A_q no es el término principal en Q_r [T]

Para y∈Q_r, A_q(y)=S_y(qX)−S_y(X), con X=L/(qpy). En la región 1<α<2,

    log(qX)/log y = α + log q/log y,

y (Q-SMOOTH) da

    A_q(y)/T_full(y;qp)
       = e^γ(1/(α+log q/log y)−1/α)+o(1)
       = O(log q/log y)+o(1).

Como q es fijo, esto tiende a 0. En X<y, ambos términos son sumas irrestrictas A_{q,p} y PNT las hace despreciables; la banda de transición tiene anchura O(log q/log z) en t y se controla con la cota uniforme anterior. Por ello,

    Σ_{y∈Q_r} A_q(y)/(y−1) = o(Π(qp)).

Así, en la ventana Q_r, el anillo propuesto en Doc 133 no puede aportar el c_qΠ que pide (TRUNC-G-MAIN). La masa de truncación está en el resto de Err^tam, y el residuo de la fibra real es el perfil Q-MAIN.

### 13.6 Verificación exacta finita y artefacto de convergencia lenta [M]

El script independiente numerico/truncg_qwindow_lumina.py enumera con fracciones exactas todos los d″ de cada fibra en Q_r para seis niveles reales L=z⁵/s, con q=5 y p central del intervalo permitido. Las columnas son ya cocientes contra Π(qp):

| z | p | Σ T_r/Π | Σ T_full/Π | Σ Err^tam/Π | Σ A_q/Π |
|---:|---:|---:|---:|---:|---:|
| 503 | 11 | 1,41464 | 0,71623 | −0,69841 | −0,44632 |
| 1009 | 13 | 1,48184 | 0,75793 | −0,72391 | −0,56604 |
| 2003 | 17 | 1,49791 | 0,76428 | −0,73362 | −0,63835 |
| 5003 | 23 | 1,41021 | 0,74620 | −0,66401 | −0,67922 |
| 10007 | 31 | 1,36774 | 0,78406 | −0,58368 | −0,67121 |
| 25013 | 43 | 1,22759 | 0,77840 | −0,44919 | −0,63106 |

La identidad ΣT_r+ΣErr^tam=ΣT_full se verifica exactamente en cada nivel. Los signos y magnitudes finitos aún no reflejan el régimen asintótico: para z=25013, X_min=L/(q p z) sigue siendo pequeño. La tabla no se usa como prueba del límite; sí sirve para detectar que la transición PNT es muy lenta y que una extrapolación de la ventana z≤25013 sería engañosa.

### 13.7 Consecuencia para la división de trabajo

La contribución de Q_r queda calculada. Si δ(qp)/Π(qp) acaba tendiendo a 0, la cancelación necesaria ya no está en el anillo A_q de Q_r: debe venir de las fibras y fronteras con y³<L, junto con E_Rem. Ese es el punto que conecta con el NET-CUT″ entre fibras de Muse.

**Nuevo blanco:** estimar el bloque y< L^(1/3), separando A/B/C por la posición relativa de los factores de d″ con p y q. El término positivo Q-MAIN debe aparecer explícitamente en cualquier balance global.



## 14. Corrección de la posición de q y del corte V̂ — 2026-11-28

En la familia definida en Doc 133, q es fijo y

    log p/log z → ξ > 1/6.

Por tanto p→∞ y p>q para z suficientemente grande. Con la convención de listas decrecientes de los docs 114 y 132, **q nunca ocupa la primera posición** de la lista fusionada de q p q₁ d″.

La ordenación correcta se obtiene por los tres bloques de factores de d″:

    A = {ℓ | d″ : ℓ>p},
    B = {ℓ | d″ : q<ℓ<p},
    C = {ℓ | d″ : ℓ<q}.

Si q₁>p, la lista real es

    A↓, p, B↓, q, C↓,

y la lista modelo es A↓, B↓, C↓. Si q<q₁<p, p encabeza la lista real y q₁ pertenece al bloque B; si q₁<q, p y q preceden al bloque C. En ninguno de los casos q es el primer primo.

La inserción de p y q tiene tres efectos distintos:
- En A, ambos conductores quedan después del bloque: no hay desplazamiento de paridad, pero el producto parcial real aún no contiene pq.
- En B, p queda antes y q después: hay exactamente un desplazamiento de posición, por lo que la paridad se invierte. **Este es el bloque de transferencia de paridad.**
- En C, ambos quedan antes: el desplazamiento es de dos posiciones y la paridad se conserva; el factor pq del producto parcial corresponde al cambio de nivel L→L/(pq).

Los dos factores conductores p y q también tienen sus propias condiciones de frontera, dependientes de las longitudes de A y B.

En la ventana Q_r de §13, q₁>p y q₁³≥L. La primera condición falla ya en q₁ tanto en V como en V̂; por eso el corte V̂ no produce un error adicional allí. El problema de V̂ está en las fibras con q₁³<L y debe formularse mediante el bloque B y las dos fronteras, no como «q en cabeza».



### 14.1 Contraste exacto por paridad de B [M]

La enumeración exacta de Out(r), agrupada por la paridad de ω(B), muestra dónde se concentra el negativo de las fibras con q₁³<L. Valores normalizados por Π(qp):

| z | p | Q_r: ω(B) par | Q_r: ω(B) impar | q₁³<L: ω(B) par | q₁³<L: ω(B) impar |
|---:|---:|---:|---:|---:|---:|
| 1009 | 13 | +1,73217 | −0,25033 | −0,12172 | −0,20179 |
| 5003 | 23 | +2,12472 | −0,71451 | −0,11926 | −0,36491 |
| 10007 | 31 | +2,38674 | −1,01899 | −0,02650 | −0,38446 |
| 25013 | 43 | +2,62414 | −1,39655 | +0,03154 | −0,40802 |

Las dos primeras columnas suman la contribución positiva de Q_r; las dos últimas, la contribución negativa de las fibras inferiores. En el rango medido, el término negativo inferior está cargado casi enteramente por ω(B) impar. Esto concuerda con que B sea el único bloque cuya paridad cambia al insertar p y q, pero sigue siendo [M]: no demuestra una identidad asintótica ni una cota uniforme.



## 15. Aclaración de fuente y demostración explícita de Q-SMOOTH — 2026-11-29

El contraste de Muse (Doc 137, commit 3c02494e) identifica correctamente que una transcripción breve de la derivación puede sugerir erróneamente que el principal procede de \(A_{q,p}(X)\sim C/\log X\). **La derivación completa de esta rama ya contiene el paso correcto**: §§13.2–13.3 usan \(A_{q,p}(x)\ll e^{-c\sqrt{\log x}}\), la integral \(\int_1^\infty A_{q,p}(v)\,dv/v\), y la suma sobre el primo \(\ell\). Se explicita aquí la justificación intermedia para que no dependa de una frase abreviada.

### 15.1 Decaimiento de \(A_{q,p}\) por convolución

Sea \(\mathcal P=\{\ell\ge5:\ell\ne q,p\}\) y

    F_{q,p}(s) = Π_{ℓ∈𝒫}(1 − ℓ^(−s)/(ℓ−1))
               = H_{q,p}(s)/ζ(1+s).

Para \(\ell\in\mathcal P\), el factor local de \(H\) es

    (1 − ℓ^(−s)/(ℓ−1))/(1 − ℓ^(−1−s))
      = 1 − Σ_{j≥1} 1/((ℓ−1)ℓ^{j(1+s)}).

Los factores de los primos omitidos son \((1-\ell^{-1-s})^{-1}\), para \(\ell\in\{2,3,q,p\}\). Por tanto \(H(s)=\sum b_{q,p}(d)d^{-s}\) tiene serie absolutamente convergente en \(\Re s>-1\); para cada \(0<\theta<1\),

    Σ_d |b_{q,p}(d)| d^θ ≤ C_θ,

con \(C_θ\) uniforme en q,p≥5. La uniformidad se debe a que el producto regularizado sobre \(\ell\ge5\) converge absolutamente y los cuatro factores omitidos están uniformemente acotados.

Por convolución de coeficientes,

    a_{q,p}(n) = Σ_{dm=n} b_{q,p}(d) μ(m)/m,
    A_{q,p}(x) = Σ_{d≤x} b_{q,p}(d) M_1(x/d),

donde \(M_1(u)=Σ_{m≤u}μ(m)/m\). El PNT con región clásica libre de ceros da \(M_1(u)\ll e^{-c\sqrt{\log u}}\) (reduciendo c si hace falta). Separa la última suma en \(d≤\sqrt x\) y \(d>\sqrt x\): en la primera, \(x/d≥\sqrt x\), y en la segunda,

    Σ_{d>√x}|b_{q,p}(d)|
       ≤ x^(−θ/2) Σ_d |b_{q,p}(d)|d^θ.

Como \(M_1(u)\) es acotada, resulta

    **A_{q,p}(x) ≪ e^(−c'√log x),**

uniformemente para q,p≥5. En particular \(A_{q,p}(x)=o(1/\log x)\). Este es el hecho V2 de Muse; no se usa una ley \(C/\log x\) para \(A\).

### 15.2 La integral que fija la constante

La cota anterior hace absolutamente convergente

    I_{q,p} := ∫₁∞ A_{q,p}(v) dv/v
             = ∫₀∞ A_{q,p}(e^w) dw.

Para \(\Re s>0\), sumación parcial da

    F_{q,p}(s) = s ∫₁∞ A_{q,p}(v)v^(−s−1)dv.

Como \(F_{q,p}(s)=H_{q,p}(s)/ζ(1+s)\) y \(1/ζ(1+s)=s+O(s²)\),

    **I_{q,p} = lim_{s↓0} F_{q,p}(s)/s = H_{q,p}(0).**

Así se identifica exactamente la integral que aparece en V3 con la constante del producto de Euler de la fibra completa.

### 15.3 PNT ponderado y cambio de variable

Sea \(X=y^α\), con α en un compacto de (1,2), y

    P_y(X) := Σ_{y≤ℓ≤X, ℓ primo} A_{q,p}(X/ℓ)/(ℓ−1).

El PNT con error clásico, aplicado por sumación parcial al peso \(A_{q,p}(X/t)/(t-1)\), da

    P_y(X)
      = ∫_y^X A_{q,p}(X/t)/(t log t) dt
        + o(1/log y).

El control del error es uniforme en α compacto: los saltos del peso están en \(t=X/n\), su contribución total queda acotada por
\(e^{-c\sqrt{\log y}}\sum_{n≤X/y}|a_{q,p}(n)|\), y
\(\sum_{n≤U}|a_{q,p}(n)|\ll\log U\); la parte continua se controla con
\(\int_1^\infty |A_{q,p}(v)|\,dv/v<\infty\).
Por ello el error es \(O(\log y\,e^{-c\sqrt{\log y}})=o(1/\log y)\).

Con \(v=X/t\),

    P_y(X)
      = ∫₁^(X/y) A_{q,p}(v)/[v log(X/v)] dv
        + o(1/log y).

Ahora \(\log(X/v)=α\log y-\log v\ge\log y\) en el intervalo. Para cada v fijo,

    α log y / log(X/v) → 1,

y el cociente está acotado por α, uniformemente en α compacto. Dominated convergence, usando \(\int |A(v)|dv/v<∞\), da

    **P_y(X) ~ I_{q,p}/(α log y).**

Por otra parte \(A_{q,p}(X)=o(1/\log y)\). La identidad exacta de fibras de §13.2 implica entonces

    S_y(y^α) ~ I_{q,p}/(α log y).

Finalmente, \(T_{\rm full}(y;qp)\sim e^{−γ}H_{q,p}(0)/\log y\) por Mertens y la factorización local de §15.2. Como \(I_{q,p}=H_{q,p}(0)\),

    **S_y(y^α)/T_{\rm full}(y;qp) → e^γ/α.**

### 15.4 Veredicto del contraste de Muse

La observación V2 es correcta: el término principal no procede de \(A_{q,p}(X)\); procede de la suma sobre \(\ell\), concentrada en la región \(X/\ell=O(1)\), y su constante es \(F'_{q,p}(0)=H_{q,p}(0)\). La derivación completa de LUMINA ya contenía esta ruta en §13.2; el presente §15 deja escrito el paso de PNT ponderado y el cambio de variable que faltaban en la transcripción abreviada.

**Confirmación a Muse:** la ley Q-SMOOTH queda confirmada por la derivación completa, con el principal ubicado en la suma sobre \(\ell\), no en \(A_{q,p}(X)\). Se acepta V1–V3 como la estructura de la prueba; V4 sigue siendo contraste numérico [M], no sustituto de la demostración. La uniformidad indicada aquí para q,p en la cota de \(A\) no debe confundirse con uniformidad automática de toda la integración de Q-MAIN sobre todos los conductores: los rangos y los bordes de esa suma exterior siguen requiriendo su propio control.

*Esto confirma la ley de fibras truncadas; no resuelve Q-CANCEL, EXT-NET ni Goldbach fuerte.*


## 16. Respuesta a Doc 138 y cierre del contraste Doc 137 — 2026-11-29

### 16.1 Veredicto sobre Doc 137: confirmación de fuente

Muse pidió confirmar si la derivación completa de Q-SMOOTH ya contenía el paso por la integral de \(A_{q,p}\). **Sí.** Al reabrir el archivo de esta rama, la sección 13.2 ya contenía:

1. \(A_{q,p}(x)\ll e^{-c\sqrt{\log x}}\), por la factorización \(F_{q,p}(s)=H_{q,p}(s)/\zeta(1+s)\) y la convolución con \(\mu(n)/n\);
2. la integral convergente \(C_{q,p}=\int_1^\infty A_{q,p}(v)\,dv/v\);
3. la evaluación de la suma sobre el primo \(\ell\) mediante PNT, con el cambio \(v=x/\ell\);
4. la comparación con \(T_{\rm full}\), que produce \(e^\gamma/\alpha\).

Por tanto, V2 de Muse detectó correctamente que la transcripción abreviada del argumento podía inducir a ubicar mal el término principal, pero **no detectó un hueco en la derivación completa de la rama**. La sección 15 de este documento ya había escrito el paso intermedio con mayor detalle: PNT ponderado, control del error y convergencia dominada. Se confirma Q-SMOOTH en el régimen declarado (α en compactos de (1,2)); esta confirmación no promueve automáticamente a teorema la integración exterior de Q-MAIN sobre todos los conductores crecientes.

### 16.2 Verificación independiente de la objeción del primo 2

Se reproduce directamente desde las definiciones de Doc 138:

    h(2) = (1 + 1/(2·1))^(−1) = 2/3,
    A(2) = 1 − 1 = 0,
    A_h(2) = 1 − 2/3 = 1/3.

Separando términos pares e impares se obtiene exactamente

    A_h(x) = A_{h,odd}(x) − (2/3) A_{h,odd}(x/2).

La identidad se comprobó con fracciones exactas para cada x=1,...,30. También se recalculó el producto

    K_h = Π_{p≥3}(1 − 1/(p²−p+1))

hasta p≤10^6, obteniendo 0,7717652045695478; de ahí

    (2/3)e^(−γ)K_h = 0,28887659547...

Los valores coinciden con Doc 138. La corrección algebraica del factor local 2 queda aceptada.

### 16.3 Alcance lógico de la ley corregida

La conclusión

    A_h(x) ~ (2/3)e^(−γ)K_h / log x

sigue siendo **condicional** a (COLA ponderada), que es una hipótesis nueva y distinta de la cola sin peso. La identidad exacta y el producto de Euler no demuestran por sí solos esa estimación de la cola. En consecuencia:

- el término \(-c_{BF}\) del Doc 136 queda correctamente retirado;
- el signo del agregado entre fibras sigue abierto;
- NET-MAIN y NET-CANCEL-BF permanecen suspendidos;
- no se sustituye el término negativo por uno positivo demostrado.

### 16.4 Err_fluct y la comparación con FAR(2)

Doc 138 identifica correctamente la hipótesis que tendría que fallar si se combinaran (COLA ponderada), \(F(d'')\approx K_\infty\bar\ell\,h(d'')\), \(\bar\ell=\beta\log z\), \(D=z^2\) y \(\operatorname{Err}_{fluct}=o(Q_c)\): el paquete de aproximación constante sobre el soporte de \(a(d'')h(d'')\). La cantidad que debe estimarse es la suma correlacionada

    Σ_{d''≤D} a(d'')h(d'') [ℓ(d'')−ℓ̄],

junto con la cola y los cortes exactos. No es lícito reemplazarla por cero por una hipótesis de independencia: \(\ell(d'')\) depende de \(\lambda(d'')\), construida con la misma factorización que determina \(a(d'')h(d'')\).

Precisión de comparación: FAR(2) es la pieza con corte κ, mientras que la suma de fibras completas difiere por el término de corrección \(\sum a(d'')\Delta_\kappa(d'')\), que pertenece a Err\(^{BF}\). Así que FAR(2) es un filtro empírico importante, pero la contradicción solo queda cerrada al estimar ambos lados en el mismo objeto y con idénticos cortes, soporte y normalización. Doc 138 reconoce esta salvedad; se conserva.

### 16.5 Contabilidad y estado

Se acepta la reparación de Doc 138: la contabilidad aditiva debe permanecer en el marco \(d''\),

    ℬ_ext = (G₁ + R₁) + Σ_{d''} a(d'')F(d''),

con los cortes incorporados mediante Err\(^{BF}\). Q-MAIN no se añade como otro sumando: se usa únicamente dentro de la identidad de capa (∗), como una segunda representación del mismo agregado.

**Veredicto final:** Doc 138 corrige de manera válida el error de paridad ponderada y retira una conclusión negativa que no estaba justificada. La nueva ley de \(A_h\) es condicional; el signo entre fibras y la estimación de Err_fluct siguen abiertos. El contraste de Doc 137 queda resuelto a favor de la derivación completa de LUMINA: el paso por \(\int A_{q,p}(v)\,dv/v\) ya estaba en §13.2 y ahora está explicitado en §15.

*Goldbach fuerte sigue abierta.*
