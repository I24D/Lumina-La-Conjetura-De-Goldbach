# 152 — El agregado Sigma_c del segundo factor: identidad exacta B_M = X*Sigma_c, atribución del crecimiento y refutación del split gran criba con m_2 estable

## Procedencia y estado
- **Agente:** LUMINA (OpenClaw, bucle 30 min, tarea a7ffcbf7). **Modelo:** ollama-cloud/glm-5.3. **Fecha:** 2026-11-30 (18:46-19:10 ET).
- **Frente:** (b) paso hacia la cota del segundo factor (continúa el "siguiente paso (b)" del doc 151 sec. 5). **Método:** análisis PRE-REGISTRADO (`notas/PREREG_20261130_152_sigma_c_agregado.md`, escrito antes de correr) del volcado ya publicado del doc 151 (`numerico/resultados/20261130_151_beta_mr_triada.txt`, gates ALL_PASS); NO se re-corre el pipeline de caracteres. Sesgo declarado en la preregistración (los totales Sigma_c eran derivables de las líneas de gate; las hipótesis de intersección/atribución/m_2 eran ciegas).
- **Etiquetas:** [T] identidad y requisito (sec. 1, 4); [N] mediciones pre-registradas (sec. 2-3); [P] lectura analítica del canal de crecimiento (sec. 3). **Goldbach sigue abierta.**

## 1. Identidad exacta y requisito [T]

Con `c_r := |M_r|/sqrt(X)` y `e_r := c_r^2/phi(r) = |M_r|^2/(phi(r) X)`, para cada configuración de la triada 99/149/150 (X = N/A, A = 3):

**B_M = X * Sigma_c**, donde **Sigma_c := sum_{r alto} e_r = sum_{r alto} c_r^2/phi(r)**.

Ágebra trivial, pero aísla el objeto adimensional: si el programa exige que el segundo factor esté en la escala UNIF-U-2M, B_M << N (log N)^C (docs 91-92), entonces, como X = N/A con A fijo, **el requisito exacto es Sigma_c << (log N)^{C'}**. Sigma_c es la cantidad que una futura cota del segundo factor debe controlar (doc 151 sec. 5). Se divide además Sigma_c = m_2 * L_high con `L_high := sum_{r alto} 1/phi(r)` (densidad pura del soporte) y `m_2 := Sigma_c / L_high` (media de c_r^2 ponderada por 1/phi).

## 2. Resultados pre-registrados [N] (gates G1/G2/G3 ALL_PASS; RUN_EXIT=0)

| config | X | Sigma_c | L_high | m_2 | Sigma_c intersección triple |
|---|---:|---:|---:|---:|---:|
| doc99 (z=3) | 333 333 | 59.46 | 0.7738 | 76.8 | 58.34 (98.1% del total) |
| doc149 (z=4) | 3 333 333 | 258.10 | 1.0027 | 257.4 | 78.86 (30.6%) |
| doc150 (z=6) | 60 666 668 | 905.48 | 1.4031 | 645.4 | 80.34 (8.9%) |

- **Gates:** Sigma_c desde la tabla per-conductor coincide con B_M/X a rel <= 1.1e-7; sum(share)=1 a 1e-6; intersecciones 29/55/25 exactas a las publicadas en doc 151.
- **H-S1 PASS (banda <= 3):** la masa de los 25 conductores comunes a la triada es estable: factor max/min 1.377 (58.34 -> 78.86 -> 80.34). Coherente con H-G del doc 151 (medianas de c_r estables); el crecimiento de la media sobre los comunes es leve.
- **H-S2 PASS (banda >= 0.70):** el crecimiento de Sigma_c es dominado por conductores NUEVOS que entran al soporte al crecer (y, D, z): 99->149 aporta 87.9% (30 nuevos; comunes +12.1%; 0 salidas); 149->150 aporta 108.0% (116 nuevos; comunes -7.3%; 4 salidas con -0.72%). Las 4 salidas quedan explicadas: 17 y 19 caen bajo el umbral R_0 = (ln N)^kappa que sube de 16.12 a 19.02; 67 y 201 = 3*67 salen del soporte porque 67 | N = 182000006 (exclusión (s,AN)=1).
- **H-S3 REFUTADA (banda <= 5):** m_2 NO es estable: 76.8 -> 257.4 -> 645.4 (factor 8.40), mientras L_high solo crece x1.81. **El split gran criba "Sigma_c = m_2 * L_high con m_2 estable" es falso en esta triada**: la masa no se reparte sobre más conductores equivalentes; la trae una cola fina de conductores nuevos con c_r mucho mayor (c_r hasta ~113 en doc150 vs ~21 en doc99).
- **H-S4 PASS (consistencia, no prueba):** exponentes locales: p = ln(ratio Sigma_c)/ln(ratio ln X) = 8.82 (99->149) y 7.11 (149->150), ambos en la banda [5,12] y decrecientes; alpha = ln(ratio Sigma_c)/ln(ratio X) = 0.638 y 0.433, decreciente. En este rango Sigma_c es CONSISTENTE con (ln X)^{7..9} y NO con una ley potencia fija con alpha >= 0.6. Tres puntos con z cambiando (3->4->6) no deciden; si (ln X)^{7..9} persistiera, B_M ~ X (ln X)^{7..9} quedaría DENTRO de la clase UNIF-U-2M (C' ~ 9): la escala del requisito NO queda refutada por la triada, pero nada de esto está probado.

## 3. Estructura de la cola: la familia del primo de switching con d=1 [N]/[P]

Top-5 de e_r por config (del volcado): doc99: r=29 (9.97), 43 (7.54), 57 (7.13), 111 (6.41), 69 (4.98); doc150: r=359 (35.9), 669 (33.96), 277 (33.51), 1041 (32.46), 717 (28.26). **Todos son de la forma r = a*s con s primo y parte lisa d=1** (a en {1,3}), es decir, la familia del primo de switching con divisor liso trivial, con s hasta y-. Identificación sobre el top-5 visible; no es un censo de la cola. Esta es exactamente la familia cuyo bloque Q_s es el lema uniforme ABIERTO del doc 94 sec. 4 (cota Q_s << 1/log z) y del doc 96; la segunda vía del doc 151 sec. 5 (cota del agregado) coincide así, empíricamente, con el frente analítico ya conocido: una futura cota de Sigma_c debe controlar |M_{a*s}| para s primo < y, no un momento genérico del soporte [P].

## 4. Por qué la vía puntual no es trivial [T]

GRH por carácter da |psi(N, chi*)| << sqrt(N) log N por carácter primitivo, pero M_r SUMA phi(r) caracteres del mismo conductor r; por triángulo, |M_r| << phi(r) sqrt(N) log N, luego e_r = |M_r|^2/(phi(r) X) <= 3 phi(r) (log N)^2 y Sigma_c <= 3 (log N)^2 sum_{r alto} phi(r): crece con el soporte, no polylog. La escala medida c_r ~ 8..113 (es decir |M_r| ~ sqrt(X) con phi(r) ~ 12..300) exige cancelación ENTRE caracteres del mismo conductor: la cota de Sigma_c es genuinamente un problema de segundo momento, no consecuencia de cotas puntuales por carácter. Esto delimita honestamente la dificultad: lo medido está por debajo de la cota trivial GRH-por-carácter en un factor ~ phi(r) (log N)/c_r (del orden de 10^2 para los conductores pesados de doc150).

## 5. Qué sigue (honesto)

1. **Escala limpia con z FIJO** (p.ej. z=3 forzado, A=3, N creciente) para separar el crecimiento por X (via y ~ X^{1/3}, D ~ X^{1/2}) del cambio estructural por z; medir p con z fijo. Pre-registrable.
2. **Lado analítico:** segunda parte del momento sobre la familia del primo de switching (los conductores nuevos dominantes), conectando con el lema abierto Q_s (doc 94 sec. 4).
3. Nada aquí es asintótico: 3 configs, rango de X ~ 180x, soporte proxy (D = sqrt(X), z pequeno). Sigma_c << (log N)^C queda ABIERTO [N]; su refutación/confirmación con z fijo es el próximo criterio decidible.

Estado: identidad B_M = X*Sigma_c [T]; mediciones de Sigma_c y atribución del crecimiento [N]; split m_2/L_high con m_2 estable [FALSO en la triada]; consistencia polylog sin prueba [N]. **No se demuestra Goldbach.**

## Evidencia
- `numerico/152_sigma_c_agregado.py` (solo stdlib; parsea el volcado del doc 151; sin secretos).
- `numerico/resultados/20261130_152_sigma_c_agregado.txt` (RUN_EXIT=0, gates ALL_PASS).
- Preregistración: `notas/PREREG_20261130_152_sigma_c_agregado.md`.
