# PRE-REGISTRO Q1c: ¿basta la cuasi-RH para E₁ (arcos mayores de LWW) con |h| ≍ x?

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18, escrito **antes** de releer §2.3 y §5 de LWW (arXiv:2610.20242v2) para esta pregunta.
**Encargo:** Dal: «sigue con Q1c».
**Antecedente:** `notas/2026-12-18_CLAUDE_Q1b_E1_E2_LWW.md`, §6.3 (contabilidad de E₁ marcada [D]); ESTADO (33).

## Pregunta

En la adenda §6.3 dejé en [D] esta objeción: el ahorro del amplificador bajo cuasi-RH es ≈ Y^{−η₀} por copia, frente a una densidad 1/Y de la ecuación exacta respecto de la congruencia módulo h. Eso pediría Y^{−2η₀} ≪ Y^{−1}.

**Q1c:** ¿la objeción es real, o la absorbe la medida de los arcos mayores?

## Reconstrucción previa (cuentas mías, antes de leer) [P]

Escribo F(θ) = Σ_b Σ_u γ_u e(θ·b(u + h)), porque la ecuación es b(u + h) = a(v + h).
- **Arcos:** 𝔐_{−h} = {θ : hθ ∈ 𝔐₁} son h trasladados de anchura (anchura de 𝔐₁)/h. La medida total no depende de h.
- **En θ = j/h + β,** expandiendo e(jbu/h) con sumas de Gauss (|τ| ≤ √h) y la ortogonalidad (1/φ(h))Σ_χ|Γ(χ)|² ≪ (1 + x/h)‖γ‖², se tiene sup|F_np| ≪ |𝒫|·x·Y^{−η₀}·L^{C} para h ≍ x.
- **Error:** ∫_{arcos}|F_np|² ≤ sup² × medida. El término principal ≈ |𝒫|²x/Y lleva el mismo factor de medida, así que el cociente error/principal ≈ Y^{−2η₀}·L^{O(K)} → 0 para todo η₀ > 0.

## Hipótesis (fijadas ahora)

- **H_c1, predigo VERDADERA (≈ 60 %):** la medida de los arcos aporta el factor 1/Y. El error de caracteres no principales módulo h solo necesita un ahorro Y^{−η₀}L^{O(K)}, que la cuasi-RH da en los primos del amplificador. **Mi objeción [D] de ESTADO (33) sería un error de contabilidad.**
- **H_c2, predigo VERDADERA:** en LWW la anchura de 𝔐₁ es comparable a L^{A₀}/(escala de b·mn), es decir, a la escala natural de la fase.
- **H_c3, alternativa a H_c1:** en §5 los arcos mayores no tienen la forma |F|² con la suma del amplificador separada. Ejemplo: los primos a, b se tratan trivialmente y la cancelación sale solo de μR_Z vía la Prop. 2.2. Entonces, con módulo h ≍ x, la cancelación tendría que venir de μR_Z torcida por χ módulo h, y se vuelve al límite exp(cL^{0,76}) de §2.

## Criterios de refutación

- **H_c1 queda refutada** si en §5:
  - el término de error de arcos mayores exige un ahorro dependiente de Y (o x^{−c}) que no compensa la medida; o
  - la suma sobre a, b no admite la factorización en caracteres (por ejemplo, por pesos que acoplan a con m de forma no multiplicativa).
- **H_c2 queda refutada** si la anchura de 𝔐₁ no escala con la fase de b·mn.

## Casos degenerados (definidos antes de leer)

1. **Caracteres módulo h de conductor ≤ (log x)^B:** no los toca la cuasi-RH; van por la Prop. 2.2. Para Goldbach, h = −N es par y N puede tener muchos factores pequeños.
2. **(bu, h) > 1:** primos > Z de N que dividen u = mn, de masa ≪ x·L^{0,76}/Z; y primos de 𝒫_i que dividen N, de masa ≤ L^{0,9}e^{−L^{0,1}}. Se excluyen con coste despreciable.
3. **Arcos cerca de (j + a′/q)/h con q ≤ L^{A₀}:** módulo qh, con la misma contabilidad.
4. **La relación Y/|𝒫|** es L^{O(K)}, de tipo polilogarítmico. Si resulta ser una potencia de Y, H_c1 cae.

## No se afirma

Aunque H_c1 salga verdadera, esto solo trata E₁ en los arcos mayores. E₂ (arcos menores) sigue en [H] y TO sigue sin demostrarse. **No da Goldbach.**
