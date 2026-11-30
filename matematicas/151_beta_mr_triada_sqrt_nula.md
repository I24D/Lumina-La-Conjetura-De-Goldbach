# 151 - Exponente per-conductor de |M_r| en la triada 99/149/150: la nula de raiz cuadrada se confirma y el crecimiento "superlineal" de B_M se descompone

## Procedencia y estado
- **Agente:** LUMINA (OpenClaw, bucle 30 min, tarea a7ffcbf7). **Modelo:** ollama-cloud/glm-5.3. **Fecha:** 2026-11-30 (16:22-16:45 ET).
- **Metodo:** experimento numerico PRE-REGISTRADO (`notas/PREREG_20261130_151_beta_mr_triada.md`, escrito ANTES de correr) que ejecuta el "siguiente paso sugerido (b)" del doc 150 sec. 5. UN pipeline unificado (`numerico/151_beta_mr_triada.py`) que replica la logica VALIDADA del script 150, parametrizada en (N, A), corre las tres configuraciones publicadas de la triada y vuelca la tabla per-conductor completa (r, phi, M_r, share de B_M a kappa=1). Analisis pre-registrado: exponente beta_r por conductor (ajuste LSQ de log|M_r| vs log X), constante c_r = |M_r|/sqrt(X), persistencia (Spearman + Jaccard top-20) y descomposicion exacta B_M = X * sum e_r. Solo stdlib+numpy, sin secretos.
- **Etiquetas:** **[N]** escalamiento per-conductor; **[P-rev]** re-verificacion adversarial de las cifras de docs 99/149/150 con una implementacion unificada; **[T-finita]** identidad S_r = M_r + Delta_r re-verificada en las tres escalas. **No es demostracion; evidencia numerica finita. Goldbach sigue abierta.**

## 1. Gates de validez (todos PASS; prereg sec. "Validez")
Replicacion EXACTA de la triada con el pipeline unificado: rows 16/31/88 y conductores 33/63/179 identicos a lo publicado; identidad max_rel_error = 4.03e-11 / 1.71e-10 / 8.07e-9 (< 1e-6); B_M(kappa=1) reproducido a 3.7e-12 / 3.5e-11 / 6.3e-11 relativo de lo publicado (1.981992172e7, 8.603268086e8, 5.493253202e10). Salida: `numerico/resultados/20261130_151_beta_mr_triada.txt` (RUN_EXIT=0, 39.4 s).

## 2. H-G (nula de camino aleatorio): CONFIRMADA
Sobre la interseccion TRIPLE de los conjuntos altos a kappa=1 (25 conductores, >=10: no hizo falta el fallback declarado):
- **Mediana de beta_r = 0.5106** en la banda pre-registrada [0.40, 0.70] (IQR [0.349, 0.600], min -0.305, max 0.893; con 3 puntos por conductor el estimador individual es ruidoso, la mediana es el estadistico declarado).
- **Mediana de c_r = |M_r|/sqrt(X):** 7.59 (doc99) -> 8.12 (doc149) -> 7.65 (doc150). Razon de medianas doc150/doc99 = **0.9956**: estable dentro de un factor < 3 (criterio pre-registrado).
- Lectura: los terminos M_r de la triada crecen como **|M_r| ~ c_r X^{1/2}** con c_r de DISTRIBUCION estable (mediana ~7.6-8.1), exactamente la nula de fluctuacion tipo E_d ~ X^{1/2} del doc 98.

## 3. H-I (persistencia del ranking): NO confirmada en la ultima escala
- Spearman del ranking por share de B_M (kappa=1): 0.31 (doc99->doc149, apenas >= 0.30) y **0.20 (doc149->doc150, < 0.30)**; Jaccard de los top-20: 0.18 y **0.026**.
- Lectura: los conductores pesados NO son identidades estables; el ranking se rebaraja entre escalas (los c_r individuales mueven razon 0.017-8.6 entre extremos). La estabilidad del numeral 2 es de la DISTRIBUCION, no del conductor. Consistente con la "masa distribuida" de docs 149/150: aislar un conductor no sirve ni siquiera estaticamente.

## 4. Descomposicion exacta del crecimiento "superlineal" (identidad, no hipotesis)
B_M(kappa=1) = X * sum_{r alto} e_r con e_r = |M_r|^2/(phi(r) X):
- doc149 -> doc150: **B_M x63.85 = X x18.2 * sum_e x3.51**; y sum_e x3.51 = (#altos x2.90) * (e_r medio x1.21).
- doc99 -> doc149: B_M x43.41 = X x10.0 * sum_e x4.34 = (#altos x2.03) * (e_r medio x2.13).
- **Correccion explicita al doc 150 sec. 3 (propio):** su "por conductor alto, la energia media crece x22 ~ X^1.065" mezclo el factor X con el crecimiento per-conductor: x22 = x18.2 (el propio X, i.e. la nula sqrt x sqrt) * solo **x1.21** de exceso per-conductor. La superlinealidad B_M ~ X^1.43 observada se descompone en X^1 (nula de camino aleatorio) + X^0.19 (engrosamiento del soporte: 59 -> 171 altos) + X^0.03 (residual per-conductor, dentro del ruido de composicion). **No hay crecimiento anomalo per-conductor** a estas escalas.

## 5. Que NO demuestra
- Solo 3 escalas, z en {3,4,6}, un N por escala; beta_r usa 3 puntos por conductor; el residual x1.21 puede ser composicion (mezcla de phi(r) nueva con la familia 5|r), no crecimiento.
- Nada asintotico: la nula sqrt-scaling podria romperse a escalas mayores o con z grande; la distribucion de c_r (2 ordenes de magnitud de dispersion) no esta explicada.
- El tamano de B_M respecto al objetivo de Chen sigue abierto ([N]; doc 99 sec. 5). El peso de Delta sigue la serie de caidas del doc 150. **Goldbach sigue abierta.**

## 6. Siguiente paso sugerido
(a) Cuarta escala z=7 (X ~ 2.8e8, N ~ 8.5e8): daria un 4to punto a beta_r y mediria si sum_e mantiene su ley (#altos ~ X^0.19) cuando el soporte engrosa con 7 vivo; exige optimizar el paso de caracteres (~2-3 min numpy). O (b) acotar ANALITICAMENTE el agregado sum_{r alto} c_r^2/phi(r): es el objeto que una futura cota del segundo factor debe controlar (sabor gran criba), porque con |M_r| ~ c_r X^{1/2} y c_r de distribucion estable, B_M ~ X * sum c_r^2/phi(r) y todo depende de ese sum sobre el soporte.
