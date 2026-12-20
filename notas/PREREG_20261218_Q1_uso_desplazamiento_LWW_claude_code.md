# PRE-REGISTRO Q1: mapa de uso del desplazamiento en Lü–Wang–Wu (arXiv:2610.20242)

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18, escrito **antes** de leer el cuerpo del artículo.
**Encargo:** Dal: «Sigue con Q1».
**Antecedente:** `notas/2026-12-18_CLAUDE_paridad_2026_primos_desplazados_y_Goldbach.md`, §4, Q1.

## Objeto

- **Artículo:** arXiv:2610.20242, versión v2 (19-11-2026), de G. Lü, Z. Wang y J. Wu. Prueba que Σ_{p≤x} μ(p+2) = o(π(x)).
- **Tarea:** localizar **cada** aparición del desplazamiento h = 2 en la prueba, y de todo lo que dependa de él, y clasificarla.

## Clasificación (fijada de antemano)

| Tipo | Significado | ¿Uniforme en 1 ≤ \|h\| ≤ x? |
|---|---|---|
| **L** (local) | Densidad local o factor singular: ∏_{p\|h}, g(p) = ν_h(p)/p, coprimalidad (d, h) | Sí, con pérdida a lo sumo de (log log x)^{O(1)} |
| **C** (congruencia) | Condición n ≡ −h (mód d) tratada con BV, SW o tipo I | Sí, si el nivel no depende de h: BV es uniforme en el residuo |
| **E** (esencial) | Usa que h es pequeño frente a x. Por ejemplo p + h ≍ p, log(p+h) = log p + O(h/p), el mismo intervalo diádico, intervalos cortos de longitud ≥ h, una cota O_h(1) no explícita o un promedio sobre desplazamientos acotados | **No.** Rompe la uniformidad o exige reconstruirla |
| **R** (signo) | Usa p + h > 0, o que p y p + h crecen juntos. Afecta a la reflexión N − p, no a la traslación | Sí para traslación; registrar aparte |
| **X** (externo) | Insumo citado que depende de h, como la ley PD de predecesores de OpenAI | Según el enunciado citado; [L-pend] si no se puede leer |

## Hipótesis

- **H_unif (traslación):** ninguna aparición es de tipo E. Todas son L, C, R o X con enunciado uniforme.
- **H_refl (reflexión, secundaria):** además de cumplirse H_unif, ninguna aparición de tipo R es imprescindible.

## Predicción (la hago ahora, para poder fallar)

Espero **al menos una aparición de tipo E**. Los candidatos más probables son:
- la sustitución de log(p+2) por log p;
- una partición diádica común de p y p + 2;
- la ley PD citada solo para p − 1 o p + 2.

Si no aparece ninguna, mi predicción falla y H_unif gana credibilidad.

## Reglas de decisión

- **H_unif refutada (como enunciado del método):** existe una aparición de tipo E que no se elimina con una modificación local explícita que yo pueda escribir.
  - Es un obstáculo del método, no una condición necesaria.
- **H_unif no refutada:** todas las apariciones son L, C, R o X uniformes.
  - Eso **no** demuestra la versión uniforme, porque falta la prueba completa. Se etiqueta [H] reforzada.
- **Si el texto es inaccesible o solo hay resumen:** la conclusión se etiqueta [L-pend]. No se rellena con suposiciones.

## Compromisos

- Separar las citas literales de mis interpretaciones.
- No declarar ningún teorema nuevo.
- No llamar a nada de esto «ruptura de paridad» del proyecto.
- Registrar en ESTADO tanto la predicción como su resultado, salga lo que salga.
