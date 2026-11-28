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

- Ejecuté el script original 130a_reagrupacion.py en la PC LUMINA. K1–K4 pasan en 13 de los 15 niveles; los dos últimos niveles z=61 seguían ejecutándose al cerrar esta nota. No declaro finalizada la corrida completa.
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
