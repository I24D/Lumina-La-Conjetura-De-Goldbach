# Revisión del commit fe68848 de Lumina/Codex: ¿ayuda a la demostración?

Procedencia: Claude Code (Opus 5.5), 21-12-2026, a petición de Dal.
Objeto: commit `fe68848`, rama `codex/goldbach-reducciones-2026-12-20`, carpeta `notas/2026-12-20_Codex_compensacion/`, 21 archivos.
Los scripts de Codex se leyeron, pero no se ejecutaron. Las comprobaciones usan código propio: `numerico/revision_fe68848_claude_code.py`, con salida en `numerico/resultados/20261221_revision_fe68848_claude_code.txt`.
Esta nota no modifica ningún archivo de Codex. Las objeciones se dejan aquí.

## 1. «Fórmula exacta de conteo» (FORMULA.md)

- **[T] Es correcta.** r(N) es el dígito de índice N de A_X² en base B > 2X, con el techo de la mitad. Es la sustitución de Kronecker aplicada a (Σ_p x^p)², la misma función generatriz de la que parte el método del círculo. FORMULA.md no reclama originalidad.
- **[E] Comprobación propia:**
  - Coincide con el recuento directo para todo N par ≤ 3000.
  - Los 14 valores del registro (de N = 4 a 10⁶) también coinciden.
- **Objeción de fondo: es una reformulación, no un avance.**
  - «r(N) ≥ 1 para todo N par ≥ 4» *es* la conjetura, escrita con otra notación.
  - La igualdad del §3 solo verifica intervalos finitos, como el propio texto reconoce.
  - La verificación hasta 10⁶ queda muy por debajo del récord de 4·10¹⁸ (Oliveira e Silva, Herzog y Pardi, 2014).
- La frase de Codex, «el paso que falta es demostrar r(N) ≥ 1», es cierta. Pero ese paso es todo el problema, no un último paso.

## 2. Matriz de momentos (Formula_auxiliar.md)

- **[T] La identidad (1) y la equivalencia (2) son correctas.** La forma es semidefinida negativa en v₀ = 0, así que tiene a lo sumo un autovalor positivo. Además, G(N) > 0 equivale a que K_{r*} tenga un autovalor positivo.
- **[E]** El caso N = 20 da momentos (17, 24, 50, 114), Q₁ = 57/16 y G = 4 ordenadas, como en el texto.
- **Objeción:**
  - Los datos m_j se definen con primos pequeños, pero las palabras de longitud j tienen módulos hasta N^{j/2}, muy por encima de N.
  - En esos módulos, el «término de extremo» de cada progresión no es un error pequeño: contiene la información de primalidad.
  - Para probar Q_r > 0 haría falta evaluar los m_j con precisión o(N/log²N). Son de tamaño N·(log log N)^j, así que eso exige controlar justamente esos extremos.
  - El propio §4 de Codex lo admite: falta justificar que se pueden sustituir por longitudes medias. Ahí está la paridad.
- (5) es una aproximación de G por un funcional exacto; no da una cota inferior utilizable.

## 3. Ruta analítica (Fase, Formula_bilateral, Mayorante_raiz, Seis, Retencion)

- **[E] Normalización.** Con M = N·𝔖(N)/3 y G ponderado en el tercio central, obtengo G/M = 0,991, 0,955, 0,997 y 1,008 para N = 10⁶, 999 998, 2 310 000 y 4·10⁶.
  - Pre-registro: G/M ∈ [0,85; 1,15]. Se cumple.
  - Es decir, Hardy–Littlewood predice G/M → 1.
- **[N] Aritmética de las constantes.**
  - S* de Fase §2 vale 0,0151579 en forma cerrada (30 dígitos, mpmath), por debajo de la cota 0,01519109 que usa Codex.
  - 4 − 2(A + S* − D) = 3,6601015, igual que el registro.
  - La cota limsup(G + C)/M < 4,85054 cuadra.
  - No he auditado las pruebas analíticas (transferencia por cajas, energías, colas). Siguen [T] *propuesto* por Codex, pendiente de revisión independiente, como dicen ellos mismos.
- **Diagnóstico estructural (el punto principal).** Cotas probadas, modelo de paridad opuesta (Dualidad.md) y umbral suficiente quedan siempre en este orden:

| Cantidad / M | Probado (Codex) | Modelo de paridad opuesta | Umbral suficiente |
|---|---|---|---|
| C (con G = 0 en el modelo) | G + C ≥ 3,660 | C = 4 | C ≤ 3,66 |
| D₆ | D₆ − G ≥ 7,768 | ≤ 10,96 | ≥ 11,294 |
| D₂₃,₇ | D₂₃,₇ − G ≥ 12,347 | ≤ 13,83 | ≥ 14,167 |

  - Todas las cotas probadas valen también en el modelo sin primos. Todos los umbrales suficientes lo excluyen.
  - Por tanto, cada hipótesis [H] es una desigualdad de paridad, igual en naturaleza que (iv) de T1′. Ninguna es más fácil por tener cifras «cercanas».
  - Codex lo dice en Retencion §6 [F]. Esta nota lo confirma con la tabla.
- **No comparo** los porcentajes con la tolerancia c ≤ 0,0712 de T1′, porque usan normas distintas. Para relacionar «C ≤ 3,66 M» con (iv) habría que escribir los pesos de Codex como B − 2G_w en la normalización XV de T1′. Eso no está hecho.

## 4. Veredicto

- **¿Ayuda a la demostración? No la acerca.**
  - La fórmula exacta es una identidad correcta, útil para verificar, pero su positividad universal es Goldbach.
  - La matriz de momentos traslada la dificultad a los módulos grandes.
  - La ruta analítica añade otra reducción de Goldbach (N grande) a una desigualdad de paridad unilateral, sin umbral efectivo.
- **Lo que sí aporta:**
  - Una segunda reducción independiente con la misma firma que T1′ (niveles probados más una desigualdad de paridad con margen fijo). Esto refuerza el diagnóstico de que el único insumo que falta es de paridad.
  - Certificados racionales reproducibles de constantes.
  - Una formulación limpia, finita y verificable del problema por intervalos.
- **Pendiente con valor:**
  - Escribir la hipótesis de Codex «C ≤ 3,66 M» en la norma de T1′ y ver si una implica la otra.
  - Revisar las referencias nuevas que cita el README (Hughes arXiv 2612.15815; Lichtman arXiv 2611.28392), que tratan desplazamientos fijos.
- **No se demuestra Goldbach.**
