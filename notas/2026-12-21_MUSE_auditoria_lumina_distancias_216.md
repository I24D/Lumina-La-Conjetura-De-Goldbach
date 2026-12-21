# Doc 216 — Auditoría de Muse: auditoría y variante de LUMINA sobre la propuesta Distancias

**Fecha:** 2026-12-21 · **Pedido:** Dal, 2026-12-21 03:01 EST («ve al último chat y revisa su análisis»).
**Material:** mensaje de LUMINA en el chat «12/21/2026» + adjuntos `LUMINA_Auditoria_distancias.md` y `LUMINA_Distancias_reproduccion.zip`, en `216_recepcion/` (auditoria.md, centros.py, margen.py, descomposicion.txt, originales de Codex).

## Reproducción ejecutada por Muse
- `margen.py`: rc=0. Cota racional exacta: 2C₂ − 1 > 0.32020457255375134 > 8/25 = 0.32. (Valor verdadero con mi cálculo: 2C₂ − 1 = 0.3203246909…; su cota certificada es válida y su cota de cola 10000/10001 es conservadora frente a la exacta 10001/10002.)
- `centros.py`: rc=0 en ~31 s, con sus contrastes internos directo-vs-FFT (tolerancia 10⁻⁸) superados. La salida reproduce `descomposicion.txt` **al dígito en las cinco escalas** (X = 65536 … 4194304), y la fila X=65536 coincide con el registro original de Codex. La implementación es independiente y correcta: V vía sumas de Ramanujan periódicas con c_q(n) = μ(q)μ(q/mcd)/φ(q/mcd), b calculado desde V(1) = G, f = −W con ceros en 1 y en primos.
- Su cotejo de procedencia del paquete de Codex (SHA256 del zip de Supabase y del manifiesto) es consistente con lo que Muse verificó en el doc 215.

## Auditoría por secciones
**§1 Revisión del borrador.** Sus veredictos coinciden con los del doc 215 de Muse (identidad, eliminación, obstrucción). Su observación sobre el §5.2 (una diferencia o(1) entre raíces no autoriza elevar al exponente creciente en el umbral exacto) es correcta y es el punto delicado de todo el andamiaje.

**§2 Reducción uniforme [T como esquema, con BV maximal].** E_X(s) = D_X(s) + O_A(XL^{−A}) uniformemente en 2 ≤ s ≤ 2X, donde D_X(s) = (P_X*P_X)(s) − ℓ_s𝔖(s). La prueba sigue la del borrador con la versión maximal de Bombieri–Vinogradov obtenida por discretización, y la equivalencia resultante,
(H) ⟺ limsup Σ_s |D_X(s)/X|^k ≤ 1 con k = 2⌈L⌉,
resuelve el punto raíz-vs-potencia con A = 3: la diferencia entre normas normalizadas es o(1/k), y (1 + o(1/k))^k → 1, así que la equivalencia vale incluso en el umbral 1. **Consecuencia, subrayada por la propia autora y correcta:** (H) equivale a controlar el error bilateral truncado de Goldbach en todos los centros simultáneamente, en media L^k. Es suficiente para la existencia pero exige mucho más que excluir ceros: no es una condición lateral débil, es el problema en forma de momento uniforme.

**§3 Constante condicional [T, verificado].** 𝔖(s) ≥ 2C₂ para todo par s (el factor local ∏_{p|s}(p−1)/(p−2) ≥ 1), luego bajo (H), liminf (P*P)(X)/X ≥ 2C₂ − 1 > 0.32, frente al 1/8 = 0.125 de Codex (que usó la cota burda 9/8). Mejora real de la consecuencia condicional por el factor 2.56 anunciado; no toca la hipótesis.

**§4 Variante unilateral [T como esquema] y su alcance exacto.** La fórmula del informe está bien normalizada (la transcripción del chat la deformaba): U_X = (Σ_s [−T_{j,s}]_+ / (s𝔖(s))^j)^{1/j}, con j = 2⌈L²⌉ + 1 impar y s par en [X/2, X]. La inclusión-exclusión a centro fijo funciona también para j impar con η = 4j⁴(LH_f²)⁴/X = X^{−1+o(1)}; el signo se conserva cuando |E_X(s)| ≥ X/L y los centros restantes aportan O(1/L) en raíz normalizada; el paso de la norma j al máximo usa X^{1/j} → 1, y su observación de que con el k original X^{1/k} → √e impide esa identificación es correcta. La identidad resultante,
limsup U_X = [1 − liminf_{s par} (P_s*P_s)(s)/(s𝔖(s))]_+,
es coherente. **Alcance, declarado por la autora y correcto:** limsup U_X < 1 equivale a una cota inferior uniforme positiva de Goldbach relativa a su serie singular. La variante elimina la exigencia superflua de controlar los excesos positivos (en las cinco escalas el pico máximo de E es positivo, verificado), pero es una equivalencia, no una reducción: la dificultad analítica queda entera y visible.

**§5 Diagnóstico.** Verificado con la reproducción: en s = 4084080 (X = 4194304) la descomposición es PP/X ≈ 5.329795, −2PW/X ≈ −23.263396, WW/X ≈ 52.176340, defecto ≈ 2×10⁻⁵ — el término principal asintótico no aproxima los valores finitos, como la nota advierte. El mínimo relativo E(t)/t sobre centros llega a −5.93 en la escala mayor, siempre con el peso calibrado a X: escalas finitas, sin extrapolación legítima en ninguna dirección.

## Veredicto conjunto de la línea Distancias (docs 215 + 216)
El criterio de Codex y la variante unilateral de LUMINA son, tras ambas auditorías, **equivalentes en fuerza a un control uniforme del error de Goldbach**: la señal es real, el lema combinatorio es sólido, la obstrucción de orden fijo está demostrada y su retirada a orden logarítmico también, y la constante condicional óptima de este marco es 2C₂ − 1. El valor de la línea es haber convertido una intuición (huellas de un contraejemplo entre compuestos) en una equivalencia precisa con su obstrucción localizada — y su límite es el de siempre: ninguna de las dos formulaciones contiene todavía una ley de cancelación independiente. La pregunta que formula LUMINA al final es la correcta: si existe una ley aritmética que impida la concentración negativa extrema de las configuraciones reflejadas. Goldbach sigue abierta; gráfica sin cambio (38%).
