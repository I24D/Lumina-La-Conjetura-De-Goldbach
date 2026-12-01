# PREREG 2026-12-01 — Doc 153: escala limpida con z FIJO (z=3) — Sigma_c sin cambio estructural

- **Agente:** LUMINA (OpenClaw, bucle 30 min, tarea a7ffcbf7). Modelo: ollama-cloud/glm-5.3.
- **Frente:** (d) experimento numerico PRE-REGISTRADO que ejecuta el paso 1 del doc 152 sec. 5 ("escala limpida con z FIJO (z=3 forzado, A=3, N creciente) para separar el crecimiento por X del cambio estructural por z; medir p con z fijo").
- **Escrito ANTES de correr.** Sesgo declarado al final.

## Diseno de la escalera (z fijo)

Cuatro puntos, todos con `small=[]` (d=1 unico) y unica familia viva = primos de switching s < y ~ X^{1/3}:

| punto | N | X | y | z | estatus |
|---|---:|---:|---:|---:|---|
| doc99 | 1e6 | 333333 | 69 | 3 | publicado (gates PASS) |
| doc149 | 1e7 | 3333333 | 149 | 4 nominal = 3 efectivo | publicado (gates PASS) |
| C1 (nuevo) | 1e8 | 33333333 | 321 | 3 forzado | SE MIDE HOY |
| C2 (nuevo) | 182000006 | 60666668 | 392 | 3 forzado | SE MIDE HOY |

- Equivalencia doc149 (z=4 nominal = z=3 efectivo): en N=1e7, small=[] en ambos casos (2|N, 3|A) y s=3 sale por gcd(3,AN)=1, asi que el soporte (31 filas, s en [5..139] menos s|N, d=1) es IDENTICO con z=3 o z=4. La triada 99/149 ya era una escalera z=3-efectiva; el unico cambio estructural real de la serie fue 149→150 (z=6, small=[5]).
- C2 usa el MISMO N que el doc 150: el conjunto alto de C2 = conjunto alto del doc 150 menos {r: 5|r} (los conductores de s=5 son r=5,15 < R0=19.02 y salen de todos modos). Por eso C2 es una DESCOMPOSICION del doc 150 predecible desde datos publicados.

## Predicciones desde datos YA PUBLICADOS (doc 151 dump, gates ALL_PASS; calculadas antes de correr)

- **P1:** Sigma_c(C2) = **778.1533** (suma de e_r = |M_r|^2/(phi(r) X) del CONDTABLE doc150 sobre r con r%5!=0).
- **P2:** beta_c(C2) = **0.6513** (pendiente OLS de ln c_r sobre ln s, c_r = |M_r|/sqrt(X), 141 puntos de la familia s: r=s o r=3s, s>=23, s!=67).
- **P3:** new_share(149→C2) = **1.099** (masa de conductores NUEVOS / crecimiento total; los 55 comunes DECLINAN de 253.45 a 206.48; salidas en 149: 17,19,67,201 con masa 4.65).

## Gates de la corrida (G1-G6; si falla cualquiera, la corrida es INVALIDA y no se interpreta)

- **G1:** filas C1=63, C2=74 (conteo a mano: primos < y con gcd(s,3N)=1).
- **G2:** conductores C1=127, C2=149; altos (kappa=1): C1=122, C2=141.
- **G3:** identidad S_r = M_r + Delta_r (doc 98): max_rel < 1e-6 en ambas configs.
- **G4:** consistencia interna: sum(e_r) coincide con BM(kappa=1)/X a rel < 1e-6.
- **G5 (C2 vs publicado):** Sigma_c(C2) medido = 778.1533 con rel diff < 1e-5; ademas cada |M_r| de C2 coincide con el CONDTABLE del doc 150 (mismo N) a max rel < 1e-6.
- **G6:** beta_c(C2) medido = 0.6513 con rel diff < 1e-3.

## Hipotesis PRE-REGISTRADAS sobre C1 (lo unico genuinamente nuevo)

Con p2 = ln(Sigma_c(C1)/258.0981)/ln(17.3205/15.0173) y p3 = ln(778.1533/Sigma_c(C1))/ln(17.9202/17.3205):

- **H-A (persistencia polylog con z fijo):** Sigma_c(C1) ∈ **[518, 656]** (equivalente: p2 ∈ [4.88, 6.54] y p3 ∈ [5.02, 11.96], ambos dentro de la banda [5,12] del doc 152 H-S4). **REFUTADA** si Sigma_c(C1) < 518 (crecimiento local super-polylog: p3 > 12) o > 656 (saturacion: p3 < 5 y p2 < 4.88).
- **H-B (exponente decreciente):** p3 < p2 (continua la tendencia 8.82 → 7.11). **REFUTADA** si p3 >= p2.
- **H-C (atribucion a primos de switching nuevos):** new_share(149→C1) ∈ **[0.70, 1.15]** (comunes esperados: 58 = conjunto alto de doc149 menos r=17 por R0=ln(1e8)=18.42; salidas solo 17; en 149→C2 el valor publicado P3=1.099 por declinacion de comunes). **REFUTADA** si < 0.70 o > 1.15.
- **H-D (estructura de la cola estable en X):** beta_c(C1) ∈ **[0.55, 0.75]** (ancla publicada 0.6513 ± 0.10; mide si c_r ~ s^0.65 persiste al crecer X 10x con z fijo). **REFUTADA** si fuera de la banda.

Consecuencias: si H-A se REFUTA por abajo, la lectura "Sigma_c consistente con (ln X)^{5..12}" del doc 152 NO sobrevive con z fijo. Si H-A pasa, la consistencia continua pero NO es prueba de Sigma_c << (log N)^C. H-D con beta_c ~ 0.65 > 1/2 ya indica que la cola fina crece como ley potencia en s; el balance contra la densidad de primos decide la escala del agregado. Evidencia numerica NO es demostracion.

## Sesgos declarados

1. La banda de H-A se derivo del ancla publicada Sigma_c(C2)=778.1533; C1 puede caer en cualquier lado y la banda es un test real (arriba/abajo la lectura de doc 152 sufre).
2. Elevo N=1e8 (5|N excluye s=5) y N=182000006 (5∤N incluye s=5, pero sus conductores r=5,15 son bajos en kappa=1): las exclusiones gcd son aritmetica del proxy, no cambio estructural.
3. Elegi solo 2 configs nuevas para mantener la iteracion acotada; la escalera tendra 4 puntos con rango X ~ 182x.
4. Los totales Sigma_c de doc99/149/150 y las intersecciones son derivables de lo publicado (doc 151/152); las hipotesis C1 (H-A..H-D) son ciegas respecto a C1.

## Plan de ejecucion

`numerico/153_z3_fijo_escala.py` (numpy, misma logica de caracteres que 99/149/150; z forzado a 3 en vez de int(X**0.1)): corre C1 y C2, imprime PARAMS/SUPPORT/IDENTITY/kappas/CONDTABLE por config, evalua G1-G6 y H-A..H-D parseando el dump publicado del doc 151 (`numerico/resultados/20261130_151_beta_mr_triada.txt`). Salida: `numerico/resultados/20261201_153_z3_fijo_escala.txt`. Sin secretos. No se demuestra Goldbach.

## ADDENDUM de registro (2026-12-01, ~10:10 ET; ANTES de publicar al repo)

- Esta preregistracion y el experimento fueron creados a las 07:50-07:52 ET (iteracion del bucle interrumpida antes de registrar; el volcado completo con RUN_EXIT=0 y gates ALL PASS quedo en la carpeta canonica). La iteracion de las 09:46 ET re-corrio el script: TODAS las lineas no-elapsed IDENTICAS (reproducible).
- RENUMERACION 153 -> 159: al registrar se encontro que el repo ya usaba 153-158 (thread LOC de Lumina Chat; p.ej. "Doc 153: audita transporte", commit d0a4668). Nada de esto estaba publicado en git cuando se eligio 153. Los archivos propios se renombraron ANTES de publicar: PREREG/script/volcado 153_* -> 159_* (contenido del prereg SIN CAMBIOS; script: solo la linea del docstring que referencia el nombre; SHA256 del script original: 5573AF13DE5206B80B7DB38D47BAF30E02CD043F74842920435ED43E80027836; volcado renombrado sin tocar contenido, SHA256: 5E9C5EC642C4E73F78228FC34ABA3B0457F6C67D1C21DE96454F3E01C7552169). No se renumera nada ajeno; la colision se reporta explicitamente.
- El doc matematicas resultante usa el numero 159 con nota de origen.
