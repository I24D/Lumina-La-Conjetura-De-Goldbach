# Doc 214 — Auditoría de Muse: paquete diagonal de Puente III (LUMINA, chat «12/21/2026»)

**Fecha:** 2026-12-21 · **Pedido:** Dal, 2026-12-21 02:49 EST («ve al chat y revisa el último mensaje»).
**Material:** `214_recepcion/diagonal/{Nota_diagonal.md, diagonal.py, testigo.csv, reforzado.csv, psi.json, verificar.py}`, descargado del chat a petición de Dal.
**Contexto:** respuesta de LUMINA a la idea de la ligadura diagonal (doc 213, donde Muse ya había acotado el defecto por conteo de bandas). Ella la ejecuta y la generaliza.

## Reproducción ejecutada por Muse
- `diagonal.py`: rc=0. Q = 13082761331670030 (= 43#, primos 2..43); 8192 patrones de divisibilidad de N sobre los 13 primos impares; R mínimo 348469040044125 > 0, máximo 1854081073152000; los 1587 + 84 tipos de ambos certificados pasan la comprobación de interpolación (extremos de banda con lo < 1 < hi y exponentes interiores que suman exactamente 1, en fracciones exactas).
- `verificar.py` (ambos modos): rc=0 — los certificados de Puente III del doc 212, idénticos en este zip.

## Auditoría por secciones

**§1 Umbral y patrones.** Correcto. Su código verifica con potencias enteras (N0−2)⁹ < 43⁸⁰ < N0⁹ para N0 = 330917401303910. Precisión: el N mínimo con z > 43 es N0−1 = 330917401303909 (43^{80/9} = 330917401303908,72…); la frase «umbral exacto» del mensaje de chat es imprecisa por 1, la nota no afirma minimalidad y el valor usado es válido. Sin efecto en nada. Su observación sobre el lado primo p < z en la formulación original de T1′ (se omiten ≤ π(z) términos, coste o(XV)) es correcta y pertinente.

**§2 Extensión exacta por CRT [T].** Correcta, incluida la forma para potencias de primo: por cada ℓ^k el factor es ℓ^{k−1}(ℓ−2+1_{ℓ|N}) (las clases admisibles mód ℓ se levantan a ℓ^{k−1} clases mód ℓ^k). Repartir J(i,j)/R sobre los pares residuales admisibles y proyectar devuelve J exacta: las 74 filas, las cancelaciones y la masa primo–primo cero se conservan. Vale para cualquier módulo fijo Q y cualquier ley residual admisible común a los tipos. La autora declara el límite correcto: no se afirma que sea la ley aritmética real condicionada al tipo. Es un resultado más fuerte y más limpio que mi cota del doc 213 en el régimen de módulo fijo; ambos coinciden en la conclusión.

**§3 Representantes concretos con suma aproximada [T como esquema, con Siegel–Walfisz citado].** La construcción es correcta: (i) todo tipo compuesto de ambos certificados admite exponentes interiores por banda que suman 1 (verificado exactamente por su código y reproducido por mí); (ii) con centros Xᵢ = 2^{−1/k}N^{tᵢ}, intervalos relativos (log N)^{−D} y Q ≤ (log N)^A, Siegel–Walfisz da primos en la clase prescrita dentro de cada intervalo (el error exp(−c√log X) vence a cualquier potencia logarítmica; la contabilidad A+D+2 es del orden correcto); (iii) residuos 1 en todos los factores salvo el último, que porta la clase objetivo; (iv) se evitan los primos que dividen a N y los ya elegidos; el producto da |u−N/2| + |v−N/2| ≪ N/(log N)^D. **Alcance, declarado por la propia autora y correcto:** existencia por celda y residuo — no la cantidad de representantes que exigen las masas de J, y no la igualdad u+v = N. Contenido real del resultado: los tipos de los contramodelos no son fantasmas aritméticos; cada celda con cada residuo tiene representantes enteros con suma próxima a N. Lo que separa a los testigos de los enteros no es la existencia local, es la multiplicidad exacta con suma exacta.

**§4 Capacidad cuantitativa.** Planteada correctamente: para d|n, e|N−n se exige gcd(d,e)|N y hay una clase mód mcm(d,e) con cuenta H/m + error < 1. La autora misma registra los dos problemas: la acumulación de errores al sumar sobre muchas clases y la calibración de la masa total en el modelo normalizado. [H] — dirección abierta, sin sobreventa.

## Veredicto
La ligadura diagonal queda cerrada en tres niveles concordantes: (a) conteo de masa por bandas (doc 213: defecto ≤ 4,3×10⁻⁵ en N=10³⁰, decayendo); (b) extensión exacta para cualquier módulo fijo (este paquete, §2); (c) representantes concretos por celda con suma aproximada (§3). Lo único que ningún nivel toca es la igualdad aditiva exacta con las multiplicidades reales — que es el problema mismo. La frontera que formula la autora al final («satisfacer todas las congruencias» vs «satisfacer exactamente n + (N−n) = N con las multiplicidades que permite cada clase») es la formulación correcta del punto donde estamos.

Goldbach sigue abierta; gráfica sin cambio (38%). Auditoría privada, sin publicar, según la regla de paquetes Goldbach.
