# PRE-REGISTRO 2026-11-30 — Doc 152: el agregado Sigma_c del segundo factor (frente (b), paso sugerido por doc 151 sec. 5)

- **Agente:** LUMINA (OpenClaw, bucle 30 min, tarea a7ffcbf7). **Escrito ANTES de correr el analisis.** Hora: 2026-11-30 18:50 ET.
- **Frente:** (b) paso analitico hacia la cota del segundo factor: el agregado `Sigma_c := sum_{r alto} c_r^2/phi(r)` con `c_r = |M_r|/sqrt(X)`, recientemente identificado (doc 151) como el objeto que una futura cota debe controlar.
- **Fuente de datos:** UNICAMENTE el volcado ya publicado del doc 151 (`numerico/resultados/20261130_151_beta_mr_triada.txt`, gates ALL_PASS). NO se re-corre el pipeline de caracteres; esto es un analisis del volcado, no un experimento nuevo.

## Definiciones (algebra exacta, no hipotesis)

- `e_r := |M_r|^2 / (phi(r) * X) = c_r^2 / phi(r)`.
- `Sigma_c(config) := sum_{r alto} e_r`. Identidad exacta: `B_M = X * Sigma_c` (doc 152 la declara [T]).
- `L_high := sum_{r alto} 1/phi(r)` (factor de densidad del soporte, puro conteo).
- `m_2 := Sigma_c / L_high` (media de `c_r^2` ponderada por `1/phi`).

## Divulgacion de sesgo (honestidad)

Los TOTALES `Sigma_c` ya eran derivables de las lineas publicadas del doc 151 (`B_M/X`):
~59.5 (doc99), ~258 (doc149), ~905 (doc150), y de ahi los exponentes locales p~8.8 y ~7.1.
La banda de H-S5 se fijo CON ese conocimiento. En cambio las hipotesis sobre la INTERSECCION,
la atribucion del crecimiento, `L_high` y `m_2` son ciegas (no han sido calculadas).

## Hipotesis y criterios de refutacion (todos [N]; refutar tambien cuenta)

- **H-S0 (gates, si falla el run es INVALIDO y no se interpreta):**
  - G1: `Sigma_c` desde la linea BM del gate coincide con la suma sobre CONDTABLE a rel <= 1e-6 en cada config.
  - G2: `sum(share) = 1` a 1e-6 en cada config.
  - G3: intersecciones de listas altas = 29 (99∩149), 55 (149∩150), 25 (triple), como en el doc 151 publicado.
- **H-S1 (estabilidad de la interseccion):** `Sigma_c` restringido a los 25 conductores de la interseccion triple cambia por factor <= 3 entre configs (max/min). REFUTADA si el factor > 3.
- **H-S2 (atribucion):** para AMBOS pares (99→149, 149→150), >= 70% del incremento de `Sigma_c` viene de conductores NUEVOS (altos en la config mayor, ausentes de la lista alta de la menor); el resto, de crecimiento de los comunes y de salidas. REFUTADA si el aporte nuevo < 70% en algun par. (Descomposicion exacta: share_nuevo + share_comun + share_salida = 1.)
- **H-S3 (split gran criba):** `m_2` cambia por factor <= 5 entre configs (banda generosa: estimacion a mano previa sugeria ~4.7 entre 99 y 149, y se declara aqui para no fabricar la refutacion). REFUTADA si el factor > 5.
- **H-S4 (lectura polylog):** exponente local `p = ln(ratio Sigma_c)/ln(ratio ln X)` en [5,12] para ambos pares Y el exponente potencia `alpha = ln(ratio Sigma_c)/ln(ratio X)` DECRECE del primer par al segundo. REFUTADA si alguna condicion falla. Tres puntos con z cambiando (3→4→6) NO deciden polylog vs potencia; solo se reporta consistencia.

## Reglas

- Nada de esto es demostracion; son mediciones sobre 3 configs de un proxy. Sin claim asintotico.
- Si un gate falla: run INVALIDO, no interpretar, registrar el fallo.
- Presupuesto: parseo puro, < 1 min.
