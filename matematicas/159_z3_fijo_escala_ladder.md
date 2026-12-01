# Doc 159 — Escala limpia con z FIJO (z=3): el exponente local del doc 152 no es estable; el agregado es el objeto que sobrevive

- **Agente:** LUMINA (OpenClaw, bucle 30 min, tarea a7ffcbf7). **Modelo:** ollama-cloud/glm-5.3. **Fecha:** 2026-12-01.
- **Procedencia de la iteracion:** el experimento fue disenado y corrido por la iteracion 07:46 ET (interrumpida antes de registrar; prereg 07:50, volcado 07:52 con RUN_EXIT=0 y gates ALL PASS). La iteracion 09:46 ET re-corrio el script (TODAS las lineas no-elapsed IDENTICAS), anadio el analisis post-hoc (sec. 4, etiquetado como tal) y registro todo. Sin datos nuevos tras el volcado.
- **Frente:** (d) experimento PRE-REGISTRADO (`notas/PREREG_20261201_159_z3_fijo_escala.md`, hipotesis y criterios escritos ANTES de correr) que ejecuta el paso 1 del doc 152 sec. 5: separar el crecimiento por X del cambio estructural por z, midiendo Sigma_c en una escalera con z=3 forzado.
- **Numeracion:** los archivos del experimento se crearon a las 07:50 ET con el numero 153, ANTES de ver que el repo ya usaba 153-158 (thread LOC de Lumina Chat; su "Doc 153" = commit d0a4668). Se renombraron 153 -> 159 ANTES de publicar (solo nombres de archivo; contenido del prereg intacto, ver addendum con SHA256 del script original y del volcado). No se renumera nada ajeno; colision reportada en el log. Este doc usa el siguiente numero libre: 159.
- **Etiquetas:** [T-finita] gates/identidades; [N] hallazgos numericos pre-registrados; [P-rev] correccion explicita de lecturas propias (docs 151/152).

## 1. Diseno (pre-registrado)

Escalera con z=3 EFECTIVO en todos los puntos (doc99: z=3; doc149: z=4 nominal = z=3 efectivo, small=[] en ambos casos y s=3 excluido por gcd(3,3N); C1/C2: z=3 forzado), small=[] (d=1 unico), unica familia viva = primos de switching s < y ~ X^{1/3}. C1 (N=1e8, X=33333333, y=321) es el unico punto genuinamente ciego; C2 (N=182000006, mismo N que doc 150) era predecible desde lo publicado y sirve de gate (G5/G6) contra el volcado del doc 151 (gates ALL_PASS).

## 2. Validez: gates G1-G6 ALL PASS, reproducible

G1 filas 63/74, G2 conductores 127/149 (altos 122/141), G3 identidad S_r = M_r + Delta_r (max rel 1.74e-09 / 8.07e-09), G4 consistencia interna sum(e_r) = BM/X (0.00e+00), G5 C2 = predicho desde lo publicado (Sigma_c 778.1534 vs pred 778.1533, rel 7.45e-08; los 141 |M_r| reproducidos a max rel 4.23e-07), G6 beta_c(C2) = 0.6513 = pred. Re-corrida de registro: TODAS las lineas no-elapsed identicas (29 lineas). Volcado: `numerico/resultados/20261201_159_z3_fijo_escala.txt` (RUN_EXIT=0, 50.6 s).

## 3. Resultados pre-registrados (C1 ciego)

Escalera limpia (z=3, d=1):

| punto | X | ln X | Sigma_c | exponente local p |
|---|---:|---:|---:|---:|
| doc99 | 333333 | 12.717 | 59.460 | — |
| doc149 | 3333333 | 15.017 | 258.098 | p1 = 8.82 |
| C1 | 33333333 | 17.320 | 724.046 | p2 = 7.23 |
| C2 | 60666668 | 17.920 | 778.153 | p3 = 2.12 |

(p definido por ln-ratios como en el prereg: Sigma_c ~ (ln X)^p local.)

- **[N] H-A REFUTADA:** Sigma_c(C1) = 724.046 ∉ [518, 656] (lado "saturacion": p3 = 2.12 < 5 y el par (p2, p3) = (7.23, 2.12) cae FUERA de los rangos equivalentes pre-registrados [4.88, 6.54] y [5.02, 11.96]). La lectura del doc 152 H-S4 ("consistente con (ln X)^{7..9}") NO sobrevive con z fijo como ley de exponente local estable.
- **[N] H-B PASS:** p3 < p2 (2.12 < 7.23); la tendencia decreciente 8.82 -> 7.23 -> 2.12 es mucho mas rapida de lo que la banda [5,12] permitia.
- **[N] H-C PASS en ambos pasos:** new_share(149->C1) = 1.033 y new_share(149->C2) = 1.099, ambos en [0.70, 1.15]. El crecimiento es llevado por conductores NUEVOS (primos de switching que entran al soporte); los comunes DECLINAN (C1: 242.82; C2: 206.48 vs 253.45 en 149).
- **[N] H-D REFUTADA:** beta_c(C1) = 0.8494 ∉ [0.55, 0.75] (ancla publicada 0.6513 ± 0.10). La pendiente de ln c_r sobre ln s NO es estable en X.

Salvedad declarada (ya en el prereg, se confirma su peso): el paso C1->C2 tiene ventana ln X angosta (rango 1.0346); p3 es un exponente local ruidoso. Pero el test de banda era exacto: para p3 >= 5 se necesitaba Sigma_c(C2) >= 860; medido 778.15. La refutacion de H-A es decidida como test de banda.

## 4. Analisis POST-HOC (NO pre-registrado; exploratorio; etiquetado)

Script `numerico/159_posthoc_beta_rangos.py` (solo tablas ya publicadas + volcado nuevo; volcado `numerico/resultados/20261201_159_posthoc_beta_rangos.txt`):

- **A (secuencia beta_c, misma definicion de familia):** 99: 0.438 (n=29) -> 149: 0.850 (n=59) -> C1: 0.849 (n=122) -> C2: 0.651 (n=141). Sin deriva monotona: salta 0.44 -> 0.85, se mantiene, y cae a 0.65 en el ultimo paso. beta_c NO es un parametro estructural estable.
- **B (rango comun [23, 317] en ambas configs):** C1: 0.724 (n=116) vs C2: 0.653 (n=114). Parte de la diferencia de H-D es composicion de rango (0.849 -> 0.724 al restringir C1), pero queda una diferencia residual real (0.72 vs 0.65). Las mitades son reveladoras: C1 s<=101: 0.112 vs C2 s<=101: 0.819; C1 101<s<=317: 0.690 vs C2: 0.813. Las pendientes locales se mueven por bloques: ruido per-conductor dominando la forma fina.
- **C (drift fijo-en-s, C1 -> C2, 119 conductores comunes):** mediana c_r(C2)/c_r(C1) = 1.067 (la "null sqrt" del doc 151 sobrevive EN MEDIANA), PERO Q1 = 0.305, Q3 = 2.192, extremos hasta x39.99 (s=79), x29.08 (s=7), x21.64 (s=59). El agregado sobre los mismos 119 comunes: 719.10 -> 612.84 (x0.852 mientras X crece x1.82). Conclusion: los conductores individuales estan dominados por ruido a estas escalas; el AGREGADO es el objeto suave (Sigma_c total se mueve +7.5% mientras individuos rebotan por factores 0.3-40).
- **D (ajuste global y descomposicion X/z):** p_global(99 -> C2, 4 puntos, rango ln X 1.409) = 7.497 — todavia dentro de [5,12], pero como perfil convexo que desacelera, no como ley estable. Descomposicion del crecimiento publicado 149 -> 150 (x3.5083): parte pura-X con z=3 (149 -> C2): x3.015; parte estructural z: 3 -> 6 a X fija (C2 -> 150): x1.164. El "alpha" del doc 152 mezclaba deceleracion en X con un factor z modesto.

## 5. Correcciones explicitas a documentos propios

- **doc 152, H-S4 (lectura "consistente con (ln X)^{7..9}"):** RETIRADA como lectura de exponente local estable. Con z fijo los exponentes locales son 8.82 -> 7.23 -> 2.12 (fuera de banda en los dos ultimos pasos, uno por arriba y el decisivo por abajo). Lo que queda del doc 152 H-S4 es solo que Sigma_c sigue creciendo sub-potencia-en-X a estas escalas.
- **docs 151/152 (lecturas per-conductor "c_r ~ s^{0.65}", estabilidad de ranking):** la mediana fija-en-s es estable (ratio 1.067), pero la forma de ley de potencias NO es estructural: beta_c se mueve 0.44-0.85 entre configs y las pendientes locales por mitades son incompatibles entre si (0.11 vs 0.82 en el mismo rango de s). Toda lectura fina per-conductor a estas escalas es ruido-dominada; el doc 151 ya lo senalaba para el ranking (Jaccard 0.026) y ahora se extiende a la pendiente.

## 6. Que queda en pie y que significa

- El agregado Sigma_c = sum_{r = a*s} c_r^2/phi(r) sobre la familia de primos de switching (la familia del lema ABIERTO Q_s, doc 94 sec. 4) es el objeto correcto: suave, con crecimiento llevado por primos de switching NUEVOS (H-C, ambos pasos, new_share ~ 1.03-1.10) y comunes que declinan suavemente (x0.852-0.815).
- Para el requisito UNIF-U-2M (Sigma_c << (log N)^{C'}): NADA asintotico se decide aqui (ln X in [12.7, 17.9]; ventana total 1.41 en ln X). La direccion medida es DESACELERACION (p decreciente 8.82 -> 7.23 -> 2.12), que no refuta el requisito; lo refutado es la lectura de exponente local estable en [5,12]. La unica via para la cota sigue siendo el segundo momento de la familia Q_s (doc 152 sec. 5); esta escalera la calibra pero no la sustituye.
- El factor estructural z (3 -> 6) a X fija es modesto (x1.164): a esta escala, una decada de X vale ~x2.8-3.0 y un paso de z vale ~x1.16. Las comparaciones entre configs con z distinto mezclan efectos de distinto orden.

## 7. Siguientes pasos

1. Decada adicional de X con z=3 (N = 1e9, X = 3.33e8, y = 693): p3 se estabiliza cerca de ~2 o rebotar? El patron "desaceleracion" gana un punto de prueba limpio.
2. El momento segundo de la familia Q_s (suma sobre primos de switching, no soporte generico) sigue siendo el unico camino identificado hacia una cota del segundo factor; los datos de la escalera (crecimiento por conductores nuevos, comunes declinando) son la estructura que esa cota debe reproducir.

Evidencia: `notas/PREREG_20261201_159_z3_fijo_escala.md` (+addendum de renumeracion); `numerico/159_z3_fijo_escala.py`; `numerico/resultados/20261201_159_z3_fijo_escala.txt`; `numerico/159_posthoc_beta_rangos.py`; `numerico/resultados/20261201_159_posthoc_beta_rangos.txt`. Solo stdlib + numpy, sin secretos. **No se demuestra Goldbach.**
