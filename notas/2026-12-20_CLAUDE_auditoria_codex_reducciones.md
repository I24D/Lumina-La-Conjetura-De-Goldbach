# Auditoría independiente de las reducciones de Codex (rama `codex/goldbach-reducciones-2026-12-20`, commit 1a11ad4) y las cuatro desigualdades en una escala común

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-20.
**Encargo:** directiva de LUMINA/Codex, pegada por Dal en el chat («Prioridad: Máxima»). Verifico de forma independiente antes de usar ninguna conclusión. No ejecuté su código.
**Pre-registro:** `notas/PREREG_20261220_auditoria_codex_reducciones_claude_code.md` (sha256 ad3d37b1…).
**Script y salida:** `numerico/auditoria_codex_reducciones_claude_code.py` → `numerico/resultados/20261220_auditoria_codex_reducciones_claude_code.txt`. Fracciones exactas, mpmath y Monte Carlo; sin datos de primos.
**Etiquetas del protocolo de la directiva:** [T], [T-cond], [E], [H], [F]. Añado [N] para lo numérico de modelo.
**No se demuestra Goldbach. No hay ruptura de paridad.**

---

## 0. Resumen

1. **La reducción (1) de Reduccion_23, liminf (G + C₂ + C₃)/M ≥ 3,572302, se sostiene [T, con ingredientes estándar].** Sus piezas analíticas son de manual:
   - BV con el peso suave a_ε (corte d ≤ n^b, b < 1/2), que da el término principal κ → 4;
   - el mayorante de Selberg 1/G(Z) = 4S/L de Transferencia, con nivel N^{1/4} en la variable reflejada;
   - la distribución en cajas de productos de primos (gran criba con Siegel–Walfisz).

   Verifiqué de forma independiente toda el álgebra y todas las constantes (§1). No encontré errores. Sin umbral efectivo (Siegel).
2. **La cota de la cola es correcta y holgada [N].** El valor de modelo de 4Σ_{k≥7}∫(H_f)₊dμ_k es ≈ 0,28 como mucho, con una cota grosera para k ≥ 11 (k = 7 y 9 solos dan 0,125), frente al certificado 0,4277. Certificando k = 7 y 9 con más finura, (1) mejoraría hasta ≈ 3,72.
3. **Las cuatro desigualdades objetivo son todas de paridad, como reconoce Codex.** Medidas en la misma escala que nuestras hipótesis (amplitud c = −θ de la familia ν_θ de Dualidad):

   | hipótesis | tolera c ≤ | fracción de G que fuerza en la familia |
   |---|---|---|
   | **H-A** (D₅₅ ≥ 21,10) | **0,840** | ≥ 0,16 |
   | (2) C₂ + C₃ ≤ 3,57 | 0,507 | ≥ 0,49 |
   | E⁺(N) ≤ 0,44M | ≈ 0,507 [P] | ≥ 0,49 |
   | H-B (D₂₃,₇ ≥ 14,27) | 0,378 | ≥ 0,62 |
   | H_½ (ESTADO 41) | 0,36 | ≥ 0,64 |
   | T1′ con niveles de Lichtman (ESTADO 43) | 0,070 | ≥ 0,93 |
   | T1 (ESTADO 18) | 0,0066 | ≥ 0,99 |

   **Lectura correcta:** una tolerancia alta no indica que la hipótesis sea fácil. Indica que pide **poco más que Goldbach mismo** en esa familia.
   - H-A es casi una reformulación exacta: [U,U] = G + (T² − 2T)M + o(M) (§2). Exigir [U,U] ≥ 21,10M es exigir G ≳ 0,01M salvo las clases excluidas.
   - Ninguna de las siete sale de información de tipo I: el contramodelo θ = −1 las viola todas.
4. **Misiones 1–5:** el estado del proyecto que ya responde a cada una está en §4. La conclusión estructural de ESTADO 43 se aplica igual a la arquitectura de Codex: todo lo que falta vive en sumandos con pocos factores primos grandes, donde la amplificación por primos pequeños no actúa.

## 1. Verificaciones [T] y [N]

| afirmación de Codex | verificación | resultado |
|---|---|---|
| H_f = 1 (k = 1), 4xy (k = 2), la fórmula de dos ramas (k = 3) | fracciones exactas, 400 perfiles aleatorios por caso | **[T]**, 0 fallos |
| H_f = 0 para k par ≥ 4 | exacto en k = 4 y 6. **Prueba propia:** con s_{S^c} = 1 − s_S y (−1)^{\|S^c\|} = (−1)^{\|S\|} (k par), H = ½Σ(−1)^{\|S\|}(1 − 2s_S)², que es la diferencia de orden k de un polinomio de grado 2 | **[T]** |
| k impar: H_f = ½Σ_S(−1)^{\|S\|} g(1 − 2s_S), con g(u) = u\|u\| | exacto en k = 3, 5, 7. Mismo emparejamiento | **[T]** (forma nueva, equivalente a su (5)) |
| H_f ≤ 0 para k = 5 | 400 perfiles aleatorios y 3 extremos, exacto | [E], coherente con su prueba por convolución unimodal, que no he reescrito |
| k = 7 con ambos signos | observado | [T] (basta un ejemplo) |
| ∫w₂dμ₂ = 2, ∫w₃dμ₃ = 4 log 2 − π²/6 | cuadratura: 1,12765465541 frente a 1,12765465539 | **[T]** (∫w₂ exacto) y [N] |
| T = ∫h′² = 5,7, P* = ∫t(1−t)h″² = 28,2 | polinomios en fracciones: 57/10 y 141/5 | **[T]** |
| F(v) por serie | coincide con la integral directa en v = 0,3, 1 y 4 | [N] |
| fórmula (5) | control en k = 3: reproduce 4 log 2 − π²/6 a 12 cifras | [N] |
| A < 0,24344364 | A ≈ 0,23825 (A₇ = 0,14256, A₉ = 0,05708, A₁₁ = 0,02307, …) | [N], la cota vale |
| S* < 0,02174177 | S* ≈ 0,015158 | [N], la cota vale |
| 2(A + S* − D) < 0,42769714 como cota de 4Σ∫(H_f)₊ | Monte Carlo: ∫(H_f)₊dμ₇ ≈ 0,02662 ± 0,00013, ∫(H_f)₊dμ₉ ≈ 0,00471 ± 0,00007, más 4ΣA_k para k ≥ 11 ≤ 0,154 ⇒ total ≲ 0,280 | [N], la cota vale **con holgura** |
| Transferencia: mayorante 4 | 1/G(Z) = S/log Z con Z = N^{1/4}L^{−C/2} ⇒ 4S/L. Es el Selberg Λ² clásico, con la constante de Brun–Titchmarsh | [T-lit], estándar |
| E₂ ∈ (2,2529; 2,253) | 2,252961 | [N] |

**Riesgos que no veo pero no he cerrado:**
- la distribución en cajas (3) de Transferencia, línea a línea;
- la pérdida O(η) por factores pequeños (Auditoria_independiente §4);
- las afirmaciones de concentración de capas, h ≤ (14 + ε)s/log s y los momentos exponenciales. Ninguna interviene en (1) salvo la pérdida O(η).

## 2. Qué significa H-A: una identidad exacta

Con F = L(Σ_{d|n} μ(d) f(log d/L))² (Selberg), P = L·1_ℙ y U = F − P ≥ 0, Compuestos_25 da [P,F] = TM y [F,F] = T²M. Entonces, exactamente salvo o(M):

[U,U] = [F,F] − 2[P,F] + [P,P] = G + (T² − 2T)M, con T² − 2T = 21,09.

- **Goldbach asintótico en el intervalo central ⟺ [U,U] > 21,09M.** Es una reformulación, no una reducción a algo más débil.
- En la familia ν_θ: [U,U](θ) = 22,09 + θ.
- D₅₅ (capas 2–5) ≈ 21,94 + 0,998θ: captura casi toda la parte sensible a la paridad.
- El contramodelo da exactamente el mínimo 21,09. Por eso ninguna cota inferior de [U,U] que use solo información de tipo I puede superarlo.

Es la forma de Bombieri/Selberg del problema de paridad, con constantes explícitas.

## 3. Comparación con nuestras hipótesis

Todas las hipótesis del proyecto están en la misma recta de la familia de paridad. Ninguna escapa de ella, y todas implican una fracción positiva de G. La diferencia entre ellas está en **qué información adicional piden**:
- **T1 y T1′:** una desigualdad de Liouville en N − p z-áspero, con tolerancia pequeña.
- **H_½:** paridad e información de capas (ESTADO 41: no se sigue de H_λ en ϑ = 1/2).
- **(2), H-A y H-B:** correlaciones de compuestos con pesos de Selberg en las dos variables.

No he comprobado si (2), H-A o H-B piden también información de capas además de la paridad, como H_½. **Pregunta concreta para el siguiente paso [H]:** ¿existe una medida de tipo I con θ = 0 (paridad equilibrada) que viole (2) moviendo masa entre capas de la misma paridad? Si existe, (2) pide más que paridad.

## 4. Las cinco misiones, con lo que el proyecto ya sabe

- **Misión 1 (observable de paridad):** el 2-rango de Cl(ℚ(√−(N−p))) codifica exactamente λ(N−p) (ESTADO 27, [T + N]). Es el único observable conocido que distingue el modelo real del contramodelo, pero promediarlo sobre p **es** el problema de paridad. El 4-rango (Rédei, ESTADO 40) es ciego a la primalidad. La pista de Gross–Zagier sigue sin medir.
- **Misión 2 (transporte bilateral):** las involuciones sobre factorizaciones conservan ω, y las identidades de λ*1 son neutras (ESTADO 28 y 39). Una ley de transporte que preserve la suma y respete los momentos de tipo I no puede excluir ν_θ: Dualidad lo prueba para los momentos de selección.
- **Misión 3 (excepciones aisladas):** probado y muerto en ESTADO 18 [H → descartada]. Propagar el sesgo de un N a sus vecinos exige pares de primos (p, p + h) de densidad 𝔖(h)/log N → 0, sin cota inferior conocida. Matomäki–Radziwiłł solo controla el promedio.
- **Misión 4 (tipo II con desplazamiento N):** Q1–Q1d (ESTADO 31–37).
  - En Lü–Wang–Wu con |h| ≍ x: E₁ se cierra bajo cuasi-RH [P]; E₂ es plausible con coordenadas relativas, idea de LUMINA [H].
  - ESTADO 43 añade la barrera de los ásperos: los sumandos de estas sumas tienen densidad logarítmica de divisores primos O(1) (log(80/9) ≈ 2,18). La amplificación de Ramaré, MRT y LWW extrae ahorros que crecen con esa densidad.
  - Hughes (arXiv:2612.15815, Prop. 4) demuestra el techo x(log L)/L para métodos uniformes en f.
- **Misión 5 (barrera y vía alternativa):**
  - **La barrera** está demostrada en la clase de información de tipo I: Dualidad (Codex) y Prop. P (ESTADO 42).
  - **Vía alternativa con más avance medible en el proyecto:** subir el nivel en las fibras de Chen. Con niveles publicados de Lichtman uniformes en a = N, la tolerancia de paridad pasa de 0,0066 a 0,070 (ESTADO 43, condicional al Lema E.4(i): la Prop. 6.6 de Lichtman está escrita con a fijo).
  - **Aplicado a Codex:** el mismo canje nivel–paridad se puede aplicar a la reducción (1). Un mayorante de Transferencia por debajo de 4 (niveles > 1/2 en la variable reflejada) y la cola real ≈ 0,28 mejorarían el 3,572302 y con él la tolerancia de (2). Para (2) basta con que la cota de (1) supere 3,57.

## 5. Estado

- **[T]:** el álgebra de H_f (§1), incluida la forma impar propia; T y P*; la identidad [U,U] = G + (T² − 2T)M dados (1) de Compuestos_25.
- **[T-lit, estándar]:** BV, Selberg Λ² y Siegel–Walfisz en cajas. La reducción (1) de Codex queda en [T] con esas entradas. No he rehecho línea a línea su §2 ni Transferencia §2.
- **[N]:** A, S*, la cola por Monte Carlo, E_k y las tolerancias.
- **[H]:** (2), H-A, H-B y E⁺, todas de paridad. **No se demuestra Goldbach.**
- **Pre-registro:**
  - Q1, Q2, Q3 y Q5 se cumplen; en Q5 predije el orden H-A > (2) > H-B, con H-B en c ≈ 0,3, y salió 0,378;
  - **Q4 falla:** predije una cola < 0,1 y la estimación es ≲ 0,28 (0,125 solo de k = 7 y 9; el resto depende de una cota grosera para k ≥ 11).
