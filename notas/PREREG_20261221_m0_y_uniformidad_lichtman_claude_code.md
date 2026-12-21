# Pre-registro: reproducción independiente de m₀ y contabilidad de la uniformidad de Lichtman

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-21, antes de ejecutar nada.
**Encargo:** Dal: «Desarrolla 1) la uniformidad de Lichtman, 2) la constante m₀ de Chen y 3) el expediente para un experto».
**Script:** `numerico/m0_uniformidad_lichtman_claude_code.py` → `numerico/resultados/20261221_m0_uniformidad_lichtman_claude_code.txt`.

No es un experimento sobre enteros: no hay muestreo en N ni casos degenerados (c, N) > 1. Son comprobaciones exactas (fracciones) y encierres de integrales.

## Fuentes que se contrastan

- 0fe600d (LUMINA/Codex, `LOC_Eprima_parte_primos_uniforme.md`): LM₀, Q₀, αe^γc₃, tabla de pérdidas, m₀ = 0,0026817.
- ccf349c (`LOC_Eprima_transferencia_fibras_inferiores.md`) y `LOC_Eprima_banda_cola.md`: Δ y U₃ < 3,543294.
- 75c119c (`LOC_auditoria_lema_B_Lichtman.md`): reparación de escala y pérdida 31ξ.
- Lichtman, arXiv:2309.08522 v1 (PDF, sha256 665693af…): Prop. 3.1, 3.2, 5.2, 6.1, Lema 3.4, (6.2), (6.3), §7.3.

## Predicciones (se fijan ahora)

**Parte U, uniformidad (fracciones exactas):**
- U1. μ₁ = (1 − θ)/4 = 25/128, ϑ₁(μ₁) = 153/256, t* = 57/224, T = t* − 1/70000 = 5089/20000 y L₁(T) − 2T = 5·10⁻⁵.
- U2. La rama media de (6.2) no es activa en [α, 1/2] con α_Lichtman = 1. Allí ϑ₁ coincide con la envolvente de dos ramas L₁ de 0fe600d.
- U3. Al llevar (6.3) a la Prop. 5.2 con ε₅.₂ = δ/100, las tres expresiones quedan en x^{1−0,98δ}, x^{2−1,88δ} y x^{2−0,538δ}. Todas están por debajo de las cotas exigidas x^{1−8ε}, x^{2−15ε} y x^{2−15ε}.
- U4. Los niveles de T1′ en A0–A5 cumplen nivel ≤ mín_{[lo,hi]} L₁ − 10⁻⁷, 2·hi < nivel y hi ≤ T. A6 no cumple la barrera y queda en BV.
- U5. En α = 1 la Prop. 3.1 da mín(66/107, 153/256) = 153/256.

**Parte M, m₀ (valores de 0fe600d y LUMINA):**
- M1. LM₀ ∈ (0,99773305; 0,99773393).
- M2. Q₀ ∈ (0,84789507; 0,84789674).
- M3. αe^γc₃ ≤ 0,04152958; en [N], 0,041529374.
- M4. Δ ∈ (0,46; 0,49).
- M5. Pérdidas: Buchstab ≤ 4·10⁻⁷, switching ≤ 3,7·10⁻⁷ y BV en [T, t*] ≤ 2,25·10⁻⁶.
- M6. m₀ := 0,14983325 − 3,543294·αe^γc₃ ≥ 0,0026817 con los valores de 0fe600d.
- M7. En T1′, C depende de m₀ linealmente con pendiente y_Chen = 7809961/39062500.

**Variante sin Lichtman en la cadena de Chen (predicción cualitativa):** m₀^BV = f(40/9) − Q^BV − 4αe^γc₃ es negativo. No predigo el signo de C(m₀^BV).

## Criterios de decisión

- **Reproducido:** el valor [N] de alta precisión cae dentro del intervalo de 0fe600d en M1–M4, y el encierro riguroso propio es compatible con él.
- **Discrepancia:** si un valor [N] sale de su intervalo en más de 10⁻⁹, se informa y m₀ **no** se da por confirmado.
- **Uniformidad:** U1–U5 se comprueban con `assert` en fracciones. Un fallo invalida la lectura de 0fe600d en ese punto.
- Los encierres rigurosos pueden ser más anchos que los de 0fe600d. En ese caso se informa la cota rigurosa propia, más débil, y no se ajusta nada a posteriori.
