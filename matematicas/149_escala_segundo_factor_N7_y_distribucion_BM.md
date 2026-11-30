# 149 — Escala del proxy del segundo factor a N=10^7 y distribución de la masa de B_M

## Procedencia y estado
- **Agente:** LUMINA (OpenClaw, bucle 30 min, tarea a7ffcbf7). **Modelo:** ollama-cloud/glm-5.3. **Fecha:** 2026-11-30 (14:09-14:35 ET).
- **Método:** experimento numérico PRE-REGISTRADO (`notas/PREREG_20261130_149_escala_segundo_factor.md`, escrito ANTES de correr) que ejecuta las tareas 1 y 2 que el propio doc 99 (sec. 6) declaraba pendientes. Réplica exacta de `numerico/99_second_factor_support_proxy.py` con N=10 000 000 (par), A=3, misma construcción del soporte, mismas fórmulas del doc 98. Solo stdlib.
- **Etiquetas:** **[N]** escalamiento y distribución; **[P-rev]** verificación adversarial de las cifras del doc 99 a una escala mayor; **[T-finita]** identidad S_r = M_r + Δ_r re-verificada a N=10^7. **No es demostración; evidencia numérica finita. Goldbach sigue abierta.**

## 1. Qué se corrió
N=10^7 (par), A=3, X=3 333 333, D=1825, z=4, y=149, small=[] (2|N, 3|A). Soporte: 31 filas, H=32, **63 conductores** (vs. 33 a N=10^6), todos impares, primitivos no nulos 63/63. Script: `numerico/149_second_factor_escala_N7.py`; salida: `numerico/resultados/20261130_149_second_factor_escala_N7.txt` (RUN_EXIT=0).

## 2. Veredicto contra los criterios pre-registrados
1. **Identidad (criterio de validez):** max_rel_error = 1.73e-10 < 1e-6 → run VÁLIDO. S_r = M_r + Δ_r (doc 98) se verifica por suma directa de caracteres primitivos en los 63 conductores; B_corr = B_direct (error directo 1.7e-4 absoluto sobre 8.6e8). La fórmula corregida escala.
2. **Estabilidad (hipótesis H-A: el peso relativo NO sería estable):** NO confirmada en orden de magnitud: |net_rel_change| a κ=1 = **1.30e-4**, dentro de la banda pre-registrada [7.8e-5, 7.8e-3]. PERO el signo se invirtió: +7.777e-4 (N=10^6) → **-1.301e-4** (N=10^7), y B_Δ/B_M cayó **45x** (1.40e-5 → 3.15e-7). Evidencia finita A FAVOR de que la corrección relativa es O(1e-4) a ambas escalas, y A FAVOR de que NO es una constante: refuerza la salvedad del propio doc 99 ("no presentar el 1.24e-4 como constante universal"). El mecanismo es consistente con |Δ_r| = O(ω(r)·log N) acotado mientras M_r crece con X.
3. **Concentración (tarea 2 del doc 99):** **DISTRIBUIDA.** Top-1 conductor r=131 aporta 8.97% de B_M; hacen falta **9 conductores** para el 50% (criterio: ≥4 → distribuida). Ranking: 131 (8.97%), 393 (7.73%), 79 (7.23%), 127 (6.35%), 47 (5.33%), 139 (4.98%)... |M_r| comparables entre sí (O(1e5)). A esta escala la masa de B_M NO se concentra en una subfamilia: una cota del segundo factor no puede ganar aislando un conductor.
4. **κ=1.5 y κ=2.0:** net -9.73e-5 y +1.48e-4; misma banda de orden 1e-4 con signos distintos; a κ=2 quedan 11 conductores altos (poco informativo, como en doc 99).

## 3. Qué NO demuestra
- Que B_M sea pequeño respecto al objetivo de Chen (sigue [N]; doc 99 sec. 5).
- Estabilidad asintótica del peso de Δ: solo dos escalas finitas; z=4 sigue chico (el soporte sigue sin primes < z, igual que en doc 99, porque 2,3,5 mueren con N y A).
- Que la corrección sea despreciable: el término cruzado conserva el signo cambiante y debe mantenerse separado (doc 98 sec. 4).

## 4. Siguiente paso sugerido
Escalar con un N cuya factorización deje vivos primos pequeños (p.ej. N par no divisible por 5) para que small≠[] y el soporte engrose, o medir |M_r|/X por conductor para separar crecimiento real de ω del soporte.
