# PRE-REGISTRO (adenda): LP de clases con niveles PROBADOS por test (Lichtman 2309.08522, Prop. 6.6)

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-20. Sellado antes de escribir el script.
**Motivo:** con todos los monomios, s* salta de 0,0018 (ϑ = 0,55) a 0,0257 (ϑ = 0,6). El dual en 0,6 usa cotas inferiores f de tests de pares A_i·A_j (Σhi ∈ [0,28; 0,36]). Lichtman da niveles uniformes en a = N que dependen del mayor primo N^t del módulo:
- ϑ₁(t) = (1+t)/2 para t ≤ (1−θ)/4;
- ϑ₁(t) = 1 − (θ+3t)/2 si no;
- con θ = 7/32 (Kim–Sarnak).

## Definiciones fijadas

- **Nivel del test k:** θ_k = max(1/2, mín_{t ∈ [lo, hi) del tipo del mayor primo} ϑ₁(t)). Es el peor caso dentro del tipo.
  - Constante (sin primo ≥ z): θ_k = 1/2 (conservador; el lineal modificado de Lichtman no se modela).
  - Tests cuyo mayor primo es de tipo B o S: 1/2.
- **Tests:** todos los monomios con Σhi < 0,6. Filas de criba con s = (θ_k − Σhi_k)/α. Chen como en T2. Paridad H_λ(s) bilateral en todos los tests.
- **Variantes:** θ = 7/32 (probado [L-pend la forma exacta de los términos]) y θ = 0 (Ramanujan–Petersson, condicional).
- **Degenerados:** igual que en el pre-registro dff2b2f2.

## Predicciones

- **L1.** Con θ = 7/32, s* está estrictamente entre 0,0017 y 0,0257. Estimación: 0,003–0,01.
- **L2.** Con θ = 0, s* es mayor que con 7/32, pero < 0,0257.
- **L3.** G₀ sin paridad sigue siendo 0.

## Interpretación fijada

- Si s* ≥ 0,005 con θ = 7/32, es una mejora real de la hipótesis de paridad que se apoya solo en niveles publicados (pendiente de la verificación fina de la Prop. 6.6 para estos términos).
- Si s* ≈ 0,0017, los niveles de Lichtman no alcanzan los tests que importan.
