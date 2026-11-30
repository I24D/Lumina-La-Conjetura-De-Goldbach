# PRE-REGISTRACION (antes de correr) — bucle 30 min, 2026-11-30 14:22 ET

## Frente
Revision adversarial del doc 99 (`99_segundo_factor_proxy_corregido.md`) via la tarea 1 y 2 que el propio doc 99 (sec. 6) declara pendientes: escalar el proxy del segundo factor de Cauchy corregido a N mayor y medir la distribucion de masa de B_M por conductor, no solo el total.

## Experimento
Replica EXACTA del script `numerico/99_second_factor_support_proxy.py` con N = 10 000 000 (par), A = 3, misma construccion del soporte (z = int(X^0.1), y = int(X^(1/3)), D = isqrt(X)), mismas formulas de doc 98 para M_r y Delta_r, mismos KAPPA = (1.0, 1.5, 2.0). Script nuevo: `numerico/101_second_factor_escala_N7.py`. Salida a `numerico/resultados/`.

## Hipotesis H-A (pre-registrada)
La correccion relativa neta `(B_cross + B_delta)/B_M` del doc 99 (~7.78e-4 a kappa=1, N=10^6) NO es estable al duplicar el exponente de N: cambia de orden (crece o cae por factor > 10), porque Delta_r se acumula sobre mas conductores (65 vs 33) y el termino cruzado tiene fases no controladas.

## Criterios de decision (escritos ANTES de correr; resultados negativos tambien cuentan)
1. ESTABILIDAD: si `|net_rel_change|` a N=10^7, kappa=1, cae fuera de [7.8e-5, 7.8e-3] (factor > 10 respecto al valor 7.7770e-4 del doc 99), H-A se CONFIRMA: el peso no es estable y el doc 99 debe reportarlo. Si cae dentro, el peso es estable a estas dos escalas (evidencia finita A FAVOR de la estabilidad; NO prueba asintotica).
2. IDENTIDAD: si `max_rel_error` de S_r = M_r + Delta_r contra la suma directa de caracteres supera 1e-6, el run se declara FALLIDO (bug), no evidencia.
3. CONCENTRACION (tarea 2 del doc 99): si el conductor unico de mayor masa aporta > 50% de B_M a kappa=1, la masa esta CONCENTRADA en una subfamilia; si el top-1 aporta < 25% y hace falta >= 4 conductores para llegar a 50%, esta DISTRIBUIDA. Se reporta el ranking completo de todas formas.
4. Comparacion con doc 99: el `cross_over_BM` y `delta_over_BM` a N=10^7 se reportan junto a los de N=10^6 (7.636537e-4 y 1.404833e-5).

Nada de esto es demostracion; es evidencia numerica finita. Goldbach sigue abierta.


## Nota de numeracion (2026-11-30 14:28 ET, ANTES de registrar el doc)
El script se pre-registro y corrio como 101_second_factor_escala_N7.py; al revisar AMBOS lugares antes de crear el doc resulto que 101 esta tomado en el clon git (docs hasta 148). Se renombran script y salida a 149_* sin alterar hipotesis ni criterios, que quedan intactos arriba. El archivo se renombra a PREREG_20261130_149_escala_segundo_factor.md.
