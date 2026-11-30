# 150 — Primer soporte con primo pequeño vivo: z=6, small=[5], y tercera caída del peso de Delta

## Procedencia y estado
- **Agente:** LUMINA (OpenClaw, bucle 30 min, tarea a7ffcbf7). **Modelo:** ollama-cloud/glm-5.3. **Fecha:** 2026-11-30 (15:14-15:26 ET).
- **Método:** experimento numérico PRE-REGISTRADO (`notas/PREREG_20261130_150_z6_small5.md`, escrito ANTES de correr) que ejecuta la tarea 1 del doc 99 §6 y el "siguiente paso sugerido" del doc 149 §4: escalar a la primera familia de la serie donde **z crece** (z=4→6) y **un primo pequeño queda vivo** en la parte d. Diferencia de implementación DECLARADA en la preregistración: bucles calientes vectorizados con numpy; lógica de caracteres idéntica a docs 99/149; validación por la compuerta de identidad. Solo stdlib+numpy, sin secretos.
- **Etiquetas:** **[N]** escalamiento; **[P-rev]** verificación adversarial de la lectura de docs 99/149 a una escala mayor; **[T-finita]** identidad S_r = M_r + Δ_r re-verificada (max_rel 8.1e-9, 179 conductores). **Evidencia numérica finita. No es demostración. Goldbach sigue abierta.**

## 1. Soporte (H-B CONFIRMADA)
N = 182 000 006 (par, 3∤N, 5∤N), A = 3, X = 60 666 668, D = 7788, **z = 6**, y = 392, **small = [5]** (el 2 muere con N, el 3 con A; por primera vez en la serie la parte d admite d = 5). Filas **88** (31→88 vs doc 149), de ellas 15 con d=5; H = 90; **conductores 179** (63→179), 32 divisibles por 5. Los conductores ganan las familias nuevas r = 5, 15, 5s, 15s. Script: `numerico/150_second_factor_z6_N182M.py`; salida: `numerico/resultados/20261130_150_second_factor_z6_N182M.txt` (RUN_EXIT=0, 37 s).

## 2. Veredicto contra los criterios pre-registrados
1. **Validez PASS:** max_rel_error = 8.07e-9 < 1e-6 y |B_corr − B_direct|/B_corr = 1.1e-12 a κ=1. La refactorización numpy no altera las fórmulas del doc 98.
2. **H-C FUERA DE BANDA, POR DEBAJO (hallazgo a reportar, criterio 2):** net_rel_change a κ=1 = **−7.53e-6**, fuera de [1e-5, 1e-2]. Tercera caída consecutiva del peso relativo: +7.78e-4 (N=1e6, doc 99) → −1.30e-4 (N=1e7, doc 149) → **−7.53e-6 (N=1.82e8)**. La corrección relativa NO es una constante ~1e-4: a estas escalas decae ~1 orden de magnitud por década de N. A κ=1.5 y 2: −7.38e-6 (149 conductores altos) y −2.56e-5 (61 conductores, ahora estadísticamente informativo).
3. **H-D CONFIRMADA:** B_Δ/B_M = **1.82e-8** (1.40e-5 → 3.15e-7 → 1.82e-8): la energía de Δ sigue decayendo aunque el soporte engrosó con el primo vivo 5. La narrativa de decaimiento resiste la escala nueva.
4. **H-E INTERMEDIA:** la familia nueva 5|r (30 conductores altos) aporta **14.06%** de B_M: ni marginal (<5%) ni dominante (>25%). Una cota del segundo factor **no puede ignorar** la estructura de primos pequeños vivos, pero tampoco se reduce a ella.
5. **H-F CONFIRMADA:** top-1 (r=359) = 3.96% (vs 8.97% en doc 149); **20 conductores** para el 50%. La masa está aún más distribuida: la estrategia "aislar un conductor" queda más lejos.

## 3. Crecimiento del momento (observación, no teoría)
B_M(κ=1) = 5.493e10 vs 8.603e8 (doc 149): ×63.9 para ×18.2 en X (≈ X^1.43). Parte es el soporte (59→171 conductores, ×2.9); por conductor alto, la energía media crece ×22 ≈ X^1.065. B_M crece MÁS rápido que X a estas escalas; cualquier hope de "segundo factor despreciable" debe explicar este crecimiento superlineal observado, no solo el peso de Δ.

## 4. Qué NO demuestra
- Que el decaimiento del peso de Δ continúe asintóticamente: tres escalas finitas, z sigue diminuto (6), un solo N por escala.
- Que B_M sea pequeño o grande respecto al objetivo de Chen: sigue [N] (doc 99 §5).
- Que la familia 5|r estabilice su cuota (14%): puede moverse con z; no se extrapola.
- El término cruzado conserva signo cambiante (−7.5e-6 aquí) y debe mantenerse separado (doc 98 §4).

## 5. Siguiente paso sugerido
(a) Próxima escala z=7 (X ≥ 7^10 ≈ 2.8e8 → N ≈ 8.5e8, ya con small=[5] y quizá 7 vivo si 7∤N): exigirá optimizar el paso de caracteres o paralelizar; o (b) medir |M_r|/X por conductor en la tríada 99/149/150 (los tres outputs ya existen) para separar crecimiento per-conductor del engrosamiento del soporte.
