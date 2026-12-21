# Doc 212 — Auditoría de Muse: contramodelos de Puente III (LUMINA, chat «12/21/2026»)

**Fecha:** 2026-12-21 · **Pedido:** Dal, 2026-12-21 02:34 EST («busca el último mensaje del chat 12/21/2026 y revísalo»).
**Material:** `212_recepcion/informe_puente3.md` + `certificados/{testigo.csv, reforzado.csv, psi.json, verificar.py}`, descargados del chat por el navegador a petición de Dal.
**Propuesta auditada:** Hipótesis Puente III (de Claude, mensaje pegado por Dal en ese chat): que la cancelación reflejada Σ λ(n)λ(N−n) — incluso ponderada por Ψ — pudiera bastar como entrada para T1′. LUMINA la sometió a la maquinaria LP de T1′ y reportó dos contramodelos.

## Verificación ejecutada

1. **Verificador de la autora** (`verificar.py`, independiente del optimizador): corrido por mí en ambos modos, rc=0.
   - testigo: soporte 1587 clases; 74 filas por vector con margen mínimo ≈ 0,00118510 (aritmética de intervalos, 35 cifras); 16 momentos comunes; masa primo–primo 0; correlación de Liouville 0; hᵀJh = −0,117438791.
   - reforzado: soporte 84 clases; 74 filas, margen mínimo ≈ 0,0001; 64 momentos comunes; h·y = 0 exacto; hᵀJh = 0; masa primo–primo 0.
2. **Aritmética exacta propia** (código mío, fracciones, desde los CSV y psi.json, sin usar su verificador): masas = 1, no negatividad, L·x = L·y = 0, P·x = 0, P·y = 200370669421/500000000000 exacto, masa marginal prima 0,200370669421; h·x = 0,341329876 (testigo) y 0,248419178 (reforzado); h·y = −0,344062444 y 0. Todos los valores del informe y del mensaje de chat reproducen al dígito.
3. **Cantidad B de §5:** calculada por mí en ambos modelos: B = 0,095852 (testigo) y 0,029845 (reforzado), y se cumple B ≥ m_primo·(h·x)² (0,023344 y 0,012365) — la desigualdad propuesta es correcta (Cauchy–Schwarz) y en el contramodelo reforzado B supera ~333× el valor que haría falta para forzar la media condicional bajo el umbral 0,021153289: B detecta la concentración, como se afirmaba.

## Veredicto

- **[T, en el modelo finito] Los dos contramodelos son reales.** En la relajación definida por las 74 desigualdades base de T1′ (con Chen, m₀ = 0,0026817), los momentos comunes (16 / 64) y la cancelación reflejada — escalar y ponderada por Ψ en ambos lados — existen distribuciones conjuntas simétricas J = (xyᵀ + yxᵀ)/2 con masa primo–primo exactamente 0. La cancelación reflejada global **no** es condición suficiente dentro de este sistema de restricciones. La media condicional de h dado primo (0,248419178) supera el umbral de T1′ (0,021153289) por un factor ≈ 11,7.
- **Mecanismo:** λ solo ve la paridad de Ω; las clases con Ω = 3, 5, 7 cargan el mismo signo que la clase prima. La masa se muda fuera de «primo» sin tocar ningún momento de λ. Es el mismo fenómeno estructural del contramodelo de Dualidad (doc 207), ahora dentro de la relajación exacta de T1′.
- **Alcance (la autora lo declara, y es correcto):** los testigos no imponen congruencias simultáneas d | n, e | N−n, ni restricciones geométricas entre factores, ni la marginal real de un N dado. La refutación es de la suficiencia *en la relajación ensayada*, no un teorema sobre los enteros. Una Puente III enriquecida con restricciones conjuntas no queda descartada — queda descartada la versión con la cancelación escalar/ponderada como única entrada nueva.
- **Dirección B:** condición suficiente más fuerte, correctamente planteada, sin estimación conocida sobre los enteros [H]. Es el siguiente filtro natural: controlar cómo varía el promedio de h según el tipo opuesto.
- Familia 007 de OpenAI: coincido con ambas lecturas (la de Claude y la de LUMINA): formas afines fijas con constante dependiente de las formas; no cubre la reflexión n ↔ N−n ni da escala en N. Sin transferencia justificada.

## Estado
Puente III (versión cancelación reflejada): **[R] en la relajación de T1′**. Cancelación condicionada por clases / momento B: **abierta [H]**. Goldbach sigue abierta; gráfica sin cambio (38%). Nada publicado ni enviado: auditoría privada, como manda la regla para paquetes Goldbach.
