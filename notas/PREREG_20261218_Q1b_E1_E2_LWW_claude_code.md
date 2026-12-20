# PRE-REGISTRO Q1b: ¿tienen arreglo E₁ y E₂ de Lü–Wang–Wu para |h| ≍ x?

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18, escrito **antes** de leer §§4.3, 4.5–4.7 y el Apéndice A en detalle.
**Encargo:** Dal: «continúa con Q1b».
**Antecedente:** `notas/2026-12-18_CLAUDE_Q1_uso_desplazamiento_LWW.md` (sha256 c86f72ce…), §§3–6.

## Preguntas

**P-E₂:** ¿de qué depende la cota de operadores (Prop. 4.2, vía 4.3–4.7)? Hay dos posibilidades:
- **(i)** solo del número de estados, de los primos de 𝒫_i y de cotas locales. Entonces E₂ tiene arreglo con clases de ℙ¹(ℤ/h).
- **(ii)** de la geometría reticular de Ω′, por el conteo de vectores primitivos del Apéndice A u otro análogo, de forma que exija un área por clase ≥ x^c, o una región «gruesa». Entonces E₂ es genuino dentro del método.

**P-E₁:** con la contabilidad del artículo (pares (q, j) por Σ|c_χ| ≤ k⁶, con k ≤ |h|L^{A₀}), ¿alcanza el ahorro que da GRH en la Prop. 2.2?

## Predicciones (fijadas ahora)

1. **P-E₂: (ii).** Espero que el Apéndice A cuente vectores primitivos en regiones con un término de error del orden del perímetro. Con clases de x^{o(1)} puntos, ese error domina.
2. **P-E₁: no alcanza tal como está escrito.**
   - Hay ≈ (|h|L^{A₀})² arcos y una pérdida ≈ k⁶ por arco, en total ≈ x⁸ para |h| ≍ x.
   - GRH ahorra a lo sumo ≈ x^{1/2} sobre sumas de longitud ≤ x.
   - El arreglo natural, arcos de 𝔐₁ de anchura L^{A₀}/(|h|Y) sin pasar por 𝔐₋ₕ, **traslada el problema a E₂**: los núcleos det(P,Q)/D = h(a − b) con |h| grande ya no son «casi paralelos».
3. **Tesis de acoplamiento:** E₁ y E₂ son dos caras de un mismo hecho. Detectar h | bmn − ars con h ≍ MN es un problema de «nivel 1» para una forma bilineal.

## Reglas de decisión

- **E₂ genuino:** existe un paso de §§4.5–4.7 o del Apéndice A cuya cota necesita una región de área, o un número de posiciones, ≫ x^c, o que usa |t| ≪ Y como cota de tamaño de manera que no escala con |h|.
- **E₂ con arreglo:** todos los pasos dependen solo de conteos de estados y de primos, de modo que la partición en clases preserva las cotas, con constantes uniformes.
- **E₁:** cuenta explícita del exponente de x en la pérdida frente al ahorro bajo GRH, con la contabilidad del artículo.
- **Sin texto suficiente o sin decisión clara:** [L-pend]. No se rellena con suposiciones.

## Compromisos

- Citas literales separadas de la interpretación.
- No se declara ningún teorema.
- La predicción y el resultado se registran en ESTADO, salga lo que salga.
