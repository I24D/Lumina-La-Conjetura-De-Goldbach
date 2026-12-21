# Doc 213 — Experimento de las congruencias conjuntas (ligadura diagonal): resultado negativo con demostración

**Fecha:** 2026-12-21 · **Autorización:** Dal, 2026-12-21 02:44 EST.
**Pregunta:** si imponer a los contramodelos de Puente III (doc 212) la ligadura diagonal de los enteros — para ℓ ∤ N, ℓ no puede dividir a la vez a n y a N−n — los destruye, abriendo la primera familia de restricciones que separa los universos falsos de los enteros.
**Respuesta: no. La ligadura es cuantitativamente despreciable dentro del modelo de T1′, y los contramodelos la sobreviven. La idea queda refutada como separador en esta arena, con números.**

## 1. Corrección a mi propio planteamiento

Al formular el experimento apareció un error en la propuesta que hice a Dal: hablé de primos pequeños (ℓ ≤ 43) dividiendo a los complementos. En el soporte real de T1′ los complementos son **z-ásperos con z = N^{9/80}**: ningún primo < N^{9/80} divide a n ni a N−n. No hay primos pequeños que ligar. La ligadura solo puede actuar sobre primos ℓ ≥ z, y ahí su masa es pequeña por conteo. El experimento correcto es medir esa masa sobre los marginales reales de los contramodelos. Eso es lo que sigue.

## 2. El argumento de conteo

Refina cada tipo por las identidades de sus primos, con invariancia bajo permutaciones de primos dentro de cada banda b (la refinación más favorable a la ligadura que respeta los marginales). Si los dos lados tienen v_b y w_b factores en la banda b, elegidos como subconjuntos de los π_b(N) primos de la banda, el número esperado de primos compartidos es v_b·w_b/π_b(N). Para ℓ ∤ N, los enteros exigen 0 compartidos; la ligadura obliga a perturbar la ley conjunta en a lo sumo esa cantidad por banda. Para la J de los contramodelos, J = (xyᵀ + yxᵀ)/2:

E_J[v_b·w_b] = E_x[v_b]·E_y[v_b]  (exacto, por la forma de la mezcla).

El defecto total de ligadura es Σ_b E_x[v_b]E_y[v_b]/π_b(N). Los primos ℓ | N con ℓ ≥ z (a lo sumo 8) imponen correlación perfecta en vez de exclusión, pero afectan una masa ≤ 2/z por primo: también despreciable. π_b(N) se evaluó con la integral logarítmica; E_x, E_y se calcularon con fracciones exactas desde los CSV del doc 212.

## 3. Números

| Modelo | N = 10³⁰ | N = 10⁵⁰ | N = 10¹⁰⁰ | N = 10²⁰⁰ |
|---|---|---|---|---|
| testigo (1587 clases) | ≤ 4,27×10⁻⁵ | ≤ 1,22×10⁻⁷ | ≤ 6,24×10⁻¹⁴ | ≤ 1,23×10⁻²⁶ |
| reforzado (84 clases) | ≤ 3,34×10⁻⁵ | ≤ 9,70×10⁻⁸ | ≤ 5,02×10⁻¹⁴ | ≤ 9,92×10⁻²⁷ |

La banda dominante es siempre A0 (la de menos primos). El hueco que habría que cerrar es 0,248419178 − 0,021153289 = **0,227265889**. Ya en N = 10³⁰ el defecto total es ~5.000 veces menor que el hueco, y decae como ~N^{−0,13}·log N. Ninguna perturbación compatible con la ligadura acerca la media condicional al umbral: **los dos contramodelos sobreviven a todas las congruencias conjuntas de tipo I, salvo error o(1).**

Dato lateral: en el testigo, E_x[v_b] = E_y[v_b] en las bandas A0–A8 — los momentos comunes ya fuerzan la igualdad de las medias por banda ahí; la ligadura no añade nada ni siquiera cualitativamente en esas bandas.

## 4. Dónde fue a parar la masa de la ligadura

En el problema sin cribar, la ligadura sí tiene masa: el número esperado de primos compartidos bajo independencia sería Σ_ℓ 1/(ℓ−1)² ≈ 0,45, nada despreciable. Pero esa masa vive en los primos pequeños, y es exactamente lo que la criba r_z ya consumió: la aspereza del soporte **es** la ligadura, gastada aguas arriba, antes de que el LP empiece. Dentro de la arena de T1′ no queda nada que ligar.

## 5. Conclusión y estado

- Ligadura diagonal / congruencias conjuntas tipo I como separador en el modelo de T1′: **[R]**, por el conteo de §2–3 sobre los marginales reales de los contramodelos.
- Consecuencia: el dato que falta no es local ni conjunto-local. Toda la evidencia acumulada (docs 187, 207, 211, 212 y este) apunta en la misma dirección: la entrada que rompa la paridad tendrá que ser bilineal (tipo II, con la variable partida en dos factores que se mueven) o global (familias con cancelación demostrada), no una condición sobre distribuciones de divisores, por refinadas que sean.
- La cantidad B de LUMINA sigue en pie como detector, pero este resultado refuerza que B necesitará contenido aritmético real (no solo LP) para morder.
- Goldbach sigue abierta. Gráfica sin cambio: 38%.
