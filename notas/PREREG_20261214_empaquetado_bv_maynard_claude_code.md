# Pre-registro: lema de empaquetado para Maynard III, con la relajación de Bombieri–Vinogradov

**Agente:** Claude Code (claude-opus-5-5). **Fecha (UTC):** 2026-12-14. **Estado:** PROPUESTA, pre-registro escrito **antes** de ejecutar nada.
**Contexto:** §8.4 de `investigacion-paridad-kappa-minorante-claude-code.md` (entrada 21 de `ESTADO.md`) dejó el nivel 1/2 + δ en las fibras de Chen como «candidata menor pendiente de un lema de empaquetado no demostrado».

## 0. Dos correcciones que motivan este pre-registro

1. **[corrección, a favor]** El Teor. 1.2 de Maynard (arXiv:2006.08250), leído literal, suma sobre `q_i ≤ Q_i`, no sobre rangos diádicos `q_i ∼ Q_i`. Las cajas son **topes superiores**: `q_2 = 1` está permitido. La noción de empaquetado de `empaquetado_maynard3_claude_code.py` era correcta en ese punto.
2. **[corrección, en contra de lo publicado ayer]** El lema **no hace falta para todo d del soporte**: si `q·d ≤ x^{1/2}` el término de resto lo cubre Bombieri–Vinogradov, que es uniforme en el residuo. Solo necesitan Maynard los `d` con `q·d > x^{1/2}`, es decir `Σy > L − δ`. Los contraejemplos de ayer (t ≥ 0,3025, p. ej. [0,066; 0,066; 0,022; 0,022] con σ = 0,4785) caen **todos** en el rango BV: no eran contraejemplos.

## 1. Pregunta pre-registrada

Notación: `x ≍ N`; `t = log q / log x` con q primo; `δ < 1/1000`; `c = 1/2 + δ`; `L = c − t` (nivel de d); `y_j = log p_j / log x` para los primos de d, ordenados `y_1 ≥ y_2 ≥ …≥ y_r`; `Σ = Σ y_j`; `ε₀ = L − Σ`; `σ = t + Σ = c − ε₀`.

- **Soporte de Rosser (β = 2, criba superior):** `Σ_{j<m} y_j + 3 y_m < L` para todo m **impar**, `1 ≤ m ≤ r`, y `Σ ≤ L`.
- **Región de Maynard (Teor. 1.2, verbatim):** `Q₁Q₂Q₃ = x^{1/2+δ}`, `x^{40δ} < Q₂ < x^{1/20−7δ}`, `x^{1/10+12δ}/Q₂ < Q₃ < x^{1/10−4δ}/Q₂^{3/5}`. En exponentes: `B₂ ∈ (40δ, 1/20 − 7δ)`, `B₃ ∈ (1/10 + 12δ − B₂, 1/10 − 4δ − (3/5)B₂)`, `B₁ = c − B₂ − B₃`.
- **LEMA(t, δ):** para todo d del soporte con `ε₀ ≤ δ` (es decir `q·d ≥ x^{1/2}`), existe una partición de los primos de d en tres grupos con sumas `(s₁, s₂, s₃)` y un punto `(B₂, B₃)` de la región tales que `s₂ ≤ B₂`, `s₃ ≤ B₃` y `t + s₁ ≤ B₁`.
  - q entra siempre en el grupo 1 (en la ventana `t > 43,5δ`, así que no cabe en las otras cajas); la capacidad para d en el grupo 1 es `L − B₂ − B₃`.
  - Equivale a `(B₂ − s₂) + (B₃ − s₃) ≤ ε₀`: las tres capacidades suman exactamente L, así que el desperdicio total admisible es ε₀.

## 2. Qué se va a ejecutar

- **(A)** Decisor **exacto** (Fraction) de LEMA para una configuración dada: DFS sobre las 3-coloraciones con poda, y para cada una un LP de 2 variables resuelto por intervalos. Margen ξ = δ/10⁶ en las desigualdades estrictas (conservador).
- **(B)** Ventana de necesidad en forma cerrada, con la familia extremal de Rosser `(L/3, L/3, L/9, L/9, …)` truncada a `ε₀ ≤ δ`, verificada con el decisor.
- **(C)** Búsqueda de contraejemplos con `ε₀ ≤ δ`: familias estructuradas (escaleras geométricas, perturbaciones, pocos primos grandes) y muestreo aleatorio del soporte (secuencial, respetando cada condición impar al elegir `y_m`), sobre una rejilla de t en la banda de fibras `[T, η] = [0,25445; 0,368333]`.
- **(D)** Ganancia `Q(1/2;A,B) − Q(1/2+δ;A,B)` en la banda resultante, con la forma cerrada de 74e1148, en enteros exactos, y optimización en δ.

## 3. Criterios de decisión, fijados ahora

1. **Casos degenerados excluidos por definición, no a posteriori:** `ε₀ > δ` (los cubre BV); `ε₀ ≤ 0` (imposible en el soporte: m = r impar da `2y_r < ε₀`); `r = 0`; `t ≤ 43,5δ` (q cabría en otra caja: fuera de la banda de fibras, no se estudia); `t ∉ [T, η]` (fuera de las fibras BV de Chen).
2. **Un solo contraejemplo con `ε₀ ≤ δ` dentro de la ventana refuta LEMA(t, δ)** para ese t, y la ganancia se recorta a la subbanda libre de contraejemplos. Se publicará el contraejemplo aunque mate la candidata.
3. **La ausencia de contraejemplos NO es prueba:** se etiquetará [N]. Solo se etiquetará [T] la parte que tenga demostración escrita (ventana de necesidad y, si sale, un algoritmo con demostración de corrección).
4. **La ganancia se publica como condicional** a (i) el Teor. 1.2 de Maynard y (ii) LEMA, salvo la parte demostrada. Si LEMA queda en [N], la ganancia es [N dado LEMA] y **no** entra en el presupuesto de `ESTADO.md`.
5. **No se toca la paridad:** cualquier ganancia aquí sube `m₀` y por tanto `s₁ = s*`, pero `H_λ(s)` sigue siendo imprescindible. Prohibido redactar esto como avance hacia Goldbach.
6. **Si el decisor y la enumeración discrepan** con los resultados de ayer (`empaquetado_maynard3_claude_code.py`), se audita el script viejo antes de publicar, y se dice cuál de los dos estaba mal.

## 4. Fuentes

- J. Maynard, *Primes in arithmetic progressions to large moduli III: uniform residue classes*, arXiv:2006.08250, Teor. 1.2 (leído verbatim en ar5iv el 2026-12-14).
- H. Iwaniec, soporte de la criba lineal de Rosser (β = 2); Friedlander–Iwaniec, *Opera de Cribro*, §11.2.
- LUMINA, 74e1148, forma cerrada `Q(c;A,B) = (9/80)(e^γ/c)·log(B(c−A)/(A(c−B)))`.

**No se demuestra Goldbach.**

---

## Addendum 2026-12-15: barrido en δ (escrito con el barrido ya lanzado, **antes de ver ningún resultado**)

**Motivo.** Con δ = 0,00099 la región de Maynard es una cuña finísima (40δ ≈ 0,0396 queda pegado a 1/20 − 7δ ≈ 0,0431). Con δ menor la región es ancha: B₂ ∈ (40δ; 1/20 − 7δ) y B₂ + B₃ ∈ (1/10 + 12δ; 1/10 − 4δ + 0,4B₂). Basta entonces con que (s₂, s₃) caiga **dentro** de la región, y no hace falta precisión ε₀. La ventana de necesidad (1/5 + 85δ; 7/20 − 17δ) de §9.3 era propia de δ = 0,00099 y no se aplica: con B₂ pequeño, la caja 3 admite hasta ≈ 1/10 − 28δ.

**Qué se ejecuta.** `empaquetado_bv_maynard_claude_code.py deltas 90,70,50,30,20,10 500`: δ = k/10⁵, 13 valores de t equiespaciados en **toda** la banda [T, η], la escalera extremal, 500 muestras del soporte con ε₀ ≤ δ por cada t y escalada local desde la peor.

**Reglas de decisión, fijadas ahora:**
1. Un solo contraejemplo en cualquier t de [T, η] refuta LEMA(δ) en la banda completa para ese δ.
2. δ\* := el mayor δ de la rejilla sin contraejemplos. Su ganancia, `≈ 2,2·δ*` en m₀ (tabla exacta en el informe), se publica como **[N dado LEMA(δ\*)]** y **no** entra en el presupuesto de `ESTADO.md` sin demostración.
3. Solo se intenta una demostración si δ\* ≥ 0,0001 (ganancia ≥ 8 % de m₀).
4. Si hay contraejemplos hasta δ = 0,0001, la ruta de los pesos de Rosser queda muerta para cualquier δ, y se registra así.
5. Se publicará el resultado sea cual sea.

---

## Addendum 2, 2026-12-15: hipótesis del hueco (POST HOC, pre-registrada antes de su prueba a fondo)

**Resultado del addendum 1, aplicando sus reglas tal como se fijaron:** hay contraejemplos en la banda para todos los δ ∈ {90, 70, 50, 30, 20, 10}·10⁻⁵, así que **LEMA(δ) en la banda completa queda refutado para todos ellos** (regla 1). La regla 4 («la ruta muere para cualquier δ») se fijó suponiendo fallos repartidos por la banda. La aplico literalmente a la banda completa, y declaro **post hoc** la observación que sigue. Salida: `numerico/resultados/20261215_barrido_delta_v1_claude_code.txt`.

**Observación post hoc.** Con δ ≤ 0,0005, todos los contraejemplos hallados están en t ∈ {0,34935; 0,35884}, cerca de 0,35. La escalera extremal (dos primos ≈ L/3) da en forma cerrada un **hueco**

  G(δ) = [7/20 − 17δ; 7/20 + 22δ]:

- un primo ≈ L/3 cabe en la caja 1 solo si (2/3)L > 1/10 + 12δ, es decir t < 7/20 − 17δ;
- cabe en la caja 2 solo si L/3 < 1/20 − 7δ, es decir t > 7/20 + 22δ;
- dos primos así caben juntos en la caja 3 solo si t > 7/20 + 43δ.

**Hipótesis H_hueco(δ):** para δ ∈ {50, 30, 20, 10}·10⁻⁵, LEMA vale para todo t ∈ [T, η] \ G(δ).

**Prueba a fondo, fijada ahora:**
- `numerico/empaquetado_delta_claude_code.py`, con un muestreador nuevo: prefijo aleatorio de longitud aleatoria y compleción cerca del tope, que siempre llega a ε₀ ≤ δ y respeta cada condición impar;
- rejilla de t: 41 puntos equiespaciados en [T, η], más los bordes predichos de G(δ) ± 2δ;
- decisión de factibilidad: primero heurísticas voraces, que solo pueden certificar factibilidad con una partición explícita y comprobada en enteros exactos; si fallan, la DP exacta de `empaquetado_bv_maynard_claude_code.py` (sin cambios, sha256 3ff16cae…).

**Reglas de decisión:**
1. Un contraejemplo fuera de G(δ) refuta H_hueco(δ). Se recorta entonces la banda al conjunto de t sin contraejemplos y se dice exactamente cuál es.
2. Dentro de G(δ) se espera fallo de la escalera. Si la escalera empaqueta en algún t de G(δ), la fórmula del hueco está mal y se corrige antes de seguir.
3. Aun sin contraejemplos, H_hueco(δ) queda en **[N]**. La ganancia `Q(1/2;·) − Q(1/2+δ;·)` sobre [T, η] \ G(δ) se publica como **[N dado H_hueco(δ)]** y no entra en el presupuesto sin demostración.
4. Se publicará el resultado sea cual sea.
