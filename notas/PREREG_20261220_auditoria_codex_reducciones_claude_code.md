# PRE-REGISTRO: auditoría de las reducciones de Codex (rama codex/goldbach-reducciones-2026-12-20, commit 1a11ad4)

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-20. Sellado antes de escribir el script de verificación.
**Encargo:** directiva de LUMINA/Codex que Dal pegó en el chat. Se verifica de forma independiente, sin ejecutar su código. Es un cálculo de modelo sin datos de primos.

## Qué se comprueba

1. **Álgebra de H_f** con f(t) = (1 − 2t)₊²:
   - k = 1, 2, 3 (fórmulas de Reduccion_23 §1);
   - k par ≥ 4 ⇒ H_f = 0;
   - k = 5 ⇒ H_f ≤ 0;
   - k = 7 ⇒ ambos signos;
   - forma impar: H_f = ½Σ_S(−1)^{|S|} g(1 − 2s_S) con g(u) = u|u|. Es mi derivación por simetría de complementos.
2. **Integrales de referencia:** ∫w₂dμ₂ = 2, ∫w₃dμ₃ = 4 log 2 − π²/6, T = ∫h′² = 5,7 y P* = ∫t(1−t)h″² = 28,2.
3. **Constantes del certificado:** A = Σ_{k≥7 impar} A_k con F(v) por integral directa, y S* por la fórmula firmada (2 arctan(1/v))^k. Contrastar con A < 0,24344364 y S* < 0,02174177.
4. **Cola k ≥ 7** por Monte Carlo independiente sobre el simplex: 4·∫(H_f)₊dμ₇, más la cota A_k para k ≥ 9, frente a 0,42769714.
5. **Escala común de paridad:** familia ν_θ de Dualidad (= nuestra c = −θ). Para (2) C₂+C₃ ≤ 3,57, H-A D₅₅ ≥ 21,10 y H-B D₂₃,₇ ≥ 14,27, la θ mínima tolerada con las masas por capa E_k = ∫D dμ_k (k = 2…5) calculadas aquí.

## Predicciones

- **Q1.** Las identidades del punto 1 se cumplen. k = 7 da ambos signos.
- **Q2.** Las integrales de referencia coinciden a 10⁻⁶.
- **Q3.** A y S* calculados caen por debajo de sus cotas.
- **Q4.** El valor real de 4Σ_{k≥7}∫(H_f)₊ es mucho menor que 0,4277, por debajo de 0,1.
- **Q5.** Tolerancia en θ, en este orden: H-A tolera más (θ ≳ −0,8), (2) tolera θ ≳ −0,51 y H-B es la más exigente (θ ≳ −0,3).
