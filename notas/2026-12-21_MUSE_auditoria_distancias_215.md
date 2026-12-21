# Doc 215 — Auditoría de Muse: Goldbach mediante distancias distintas entre compuestos (Codex)

**Fecha:** 2026-12-21 · **Material:** commit `0dbadaf`, carpeta `notas/2026-12-21_Codex_distancias/` (Distancias.md, verifica_distancias.py, resultados.txt, SHA256.txt), extraído en `215_recepcion/`. Relay de Dal 2026-12-21 02:52 EST; subida confirmada por Dal 02:55 EST.

## Reproducción
- SHA256.txt coincide exactamente con los tres archivos (Distancias.md, verifica_distancias.py, resultados.txt).
- `python3 -I -B verifica_distancias.py`: rc=0 en ~18 s; la salida es **byte a byte idéntica** a resultados.txt: 31 contrastes exactos entre los dos recuentos independientes de T_k, 2530 identidades de ortogonalidad de períodos, y las tablas de experimentos a todos los dígitos impresos (incluidos norma calibrada 15.213840 y E(X)/X = −3.457921 en X=65536, y ‖(f−u)*(f−u)‖/X = 15.752245).

## Comprobaciones propias de Muse (código independiente)
- ∏_{j≥4}(1−j^{−2}) = 3/4 ✓ (telescopio; 0.75000019 al truncar en 1999).
- 2∏_{p>2}(1−1/(p−1)²) = 1.3203246909… ⇒ 𝔖(X) ≥ 2C₂ ≈ 1.3203 > 9/8 para todo X par; la cota 9/8 de la nota es correcta y holgada. 𝔖(2·3·5·7·11·13) ≈ 5.121.
- G_D = log D + O(1) ✓: G_D − log D ≈ +1.33 estable para D = 10…1000.
- W(p) = log p **exacto** para p > R (diferencia 0.0 en p = 101, 503, 1999 a escala de prueba) y W(1) = 0 exacto, luego f = P − W salvo en los primos ≤ R, como afirma la nota.

## Auditoría por secciones
**§2, identidad (1) [T con insumos estándar].** E(X) = (P*P)(X) − X𝔖(X) + o(X). Es el cálculo clásico de término principal con el mayorante W de dos bandas (sumas de Ramanujan truncadas) y Bombieri–Vinogradov a nivel R = e^{√log X} ≪ X^{1/2}: hay margen de sobra. La cola Σ_{q>Q}|D_X(q)| ≪_A L^{−A} se sostiene (Q^{−1/2} vence al producto corrector e^{o(√L)}). Consecuencia correcta: un contraejemplo par X da (P*P)(X) = 0 y E(X) ≤ −(9/8 − o(1))X. La señal es real.

**§3, lema combinatorio (2) [T como esquema].** La cancelación por circuitos rotos en la inclusión-exclusión sobre los hiperplanos de coincidencia (puntos repetidos, x_i + x_j = s, distancias repetidas) es la técnica estándar y el conteo cierra: familia superviviente de rango r toca u ≤ 4r coordenadas, contribuye ≤ D_s^k X^{−r}(2H²)^{4r}, hay ≤ (4k⁴)^r familias, y la serie geométrica da ρ = 4k⁴(2H²)⁴/X = X^{−1+o(1)}. T_k y M_k coinciden a orden creciente sin pagar exponenciales por relación.

**§4, suficiencia [T-cond correcto].** Bajo (H): |E(X)| ≤ (1+o(1))X < (9/8 − o(1))X, y (1) da liminf (P*P)(X)/X ≥ 9/8 − 1 = 1/8. Aritmética exacta. La variante con umbral 9/8 en la raíz k-ésima también es correcta.

**§5, obstrucción de orden fijo [F verificado en sus pasos clave].** La banda de calibración contamina los múltiplos de primos p ∈ (Q, 2Q]: la media de b(pj) es (2+o(1))√L (verificado el cálculo: (L − G_Q)/(G_R − G_Q) con G_R − G_Q ~ √L/2), luego Σ_{p|n} f(n) = (2+o(1))√L·X/p; por Hölder Σ_a |f̂(a/p)|⁴ ≫ L²X⁴/p³; el argumento de Gram (distancia circular ≥ 1/(4Q²), norma O(X)) pasa a Σ_s E(s)² ≫ L²X³/(Q² log Q), y la media de potencias da (3): M_k/X^k ≥ 2X(cL/(Q√(log Q)))^k, cuyo logaritmo es ≥ (ε/2 + o(1))L para k ≤ (2−ε)√(log X). La obstrucción es genuina, está localizada con precisión y no depende de ningún fallo de Goldbach.

**§5.1–5.2 [T como esquema].** El modelo u aísla la banda: su autoconvolución decae y ‖u*u‖_k/X = o(1) para k ≥ (2+ε)√(log X) — el exponente 1/(2+ε) − 1/2 < 0 es correcto; y max_s |(f*u)(s)| ≪_A XL^{−A} por BV maximal es plausible con los insumos citados. Conclusión honesta de la nota y correcta: la obstrucción identificada se puede retirar a orden logarítmico en la escala de raíces, pero eso **no** controla ‖(f−u)*(f−u)‖_k, y la advertencia raíz-vs-potencia en el umbral 1 está bien puesta (el margen 9/8 es lo que salva la suficiencia).

**§6, adversario de reflexión [T].** Correcto e importante: el peso antisimétrico g con (g*g)(X) = −(4+o(1))X y sup_t |ĝ(t)| ≪ √(X log X) demuestra que (H) **no** se sigue del soporte en compuestos, ni de ausencia de picos de Fourier, ni de cancelación media. (H) es una afirmación sobre la aritmética concreta de W (sus coeficientes de Möbius en ambas orientaciones), no sobre propiedades blandas. La nota lo dice sin disfraz.

**§7, experimentos [E, honestos].** No respaldan (H) a escala finita: norma 15.21 ≫ 1 en X = 65536, y E(X)/X = −3.458 muestra que el error o(X) de (1) domina por completo a esa escala (R = 27, Q = 5 están lejísimos del régimen asintótico). La nota lo advierte expresamente («no usar (1) como fórmula con error despreciable en ese rango»). Nada que objetar; tampoco es refutación de una afirmación asintótica.

## Veredicto
Es la primera propuesta de la noche que **no** es una reformulación de la paridad en el espacio de perfiles: cambia el objeto a momentos de orden creciente de configuraciones con distancias distintas, y su andamiaje (identidad de señal, lema combinatorio, obstrucción localizada y retirada a orden logarítmico, adversario que delimita qué no basta) es matemáticamente serio y en su mayor parte verificable como [T]/[T-cond]. El ingrediente que falta es el de siempre con un disfraz nuevo: (H) exige una **cancelación con signo** en la suma de configuraciones reflejadas que ningún argumento presente produce, y el §6 demuestra que no puede venir de propiedades generales — tiene que venir de la aritmética fina de W. Estado: dirección legítima, obstrucción de orden fijo demostrada, (H) abierta [H]. La novedad bibliográfica no está verificada (la nota tampoco la afirma). Goldbach sigue abierta; gráfica sin cambio (38%).
