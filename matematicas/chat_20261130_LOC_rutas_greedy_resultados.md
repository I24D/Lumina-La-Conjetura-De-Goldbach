# LUMINA Chat — Rutas descendentes y matching adaptativo: nuevo candidato para CUT-LOC

Fecha: 2026-11-30 (America/New_York).
Continuación de la auditoría del doc 152 y del doc 153.
La capa se reconstruye con Pc={p:p³<L}; Pi_z y s1 siguen usando todos los primos permitidos.
Todas las cantidades de carga, φ, J y capacidades se calculan exactamente.
Los barridos aleatorios son [M], no una demostración universal.

## 0. Resultado

Se identifica una regla descendente determinista y un fallback de balanceo:

**Regla A — ruta por mayor eliminación admisible.** Desde cada n con J(n)>0, mientras J(n)≥0 se elimina el mayor primo p tal que n/p sigue en U∖S. Los nodos intermedios pueden reenviar el flujo. Se detiene al llegar a J<0. La carga J(n)/φ(n) se conserva a lo largo de la ruta.

**Fallback B — matching de divisibilidad con capacidad.** Si la regla A sobrecarga algún sumidero, se consideran todos los divisores negativos m|n. Se ordenan las fuentes por menor número de destinos elegibles, luego mayor demanda; cada fuente se asigna al destino más cercano (menor número de primos eliminados) con capacidad restante suficiente, desempate por mayor capacidad y máscara.

La regla A sola no es universal: en cinco niveles de un segundo barrido sobrecargó un sumidero. En esos cinco, el fallback B reparó la asignación completa. No apareció un caso sin destino negativo alcanzable.

## 1. Seis niveles de Muse

La regla A se ejecuta sin sobrecarga en los seis niveles del doc 152:
(37,677876), (41,518376), (43,427749), (43,521362), (43,946039268), (49,699126).

En particular, en (49,699126), donde el matching bipartito de un solo paso falla, la ruta descendente con reenvío encuentra destino negativo para cada fuente; algunas rutas necesitan dos eliminaciones. Esto confirma la distinción del doc 153: el DAG inmediato puede funcionar con reenvío aunque Hall inmediato sin reenvío falle.

## 2. Barrido aleatorio A — 467 niveles

Semilla 20261201; para cada z=26,…,49 se generan 30 valores L uniformemente en [z²,z⁴]; se conservan los niveles con C no vacía.

- 467 niveles no vacíos.
- 235 786 fuentes positivas.
- Regla A: 467/467 flujos factibles, sin fallback.
- Longitud máxima de ruta: 5 eliminaciones.
- Histograma de rutas: 198 927 de longitud 1; 36 536 de longitud 2; 176 de longitud 3; 146 de longitud 4; 1 de longitud 5.
- Máxima utilización de un sumidero: 2323/2520 ≈ 92,18 %.

## 3. Barrido aleatorio B — 1 564 niveles

Semilla 20261202; para cada z=26,…,49 se generan 100 valores L uniformemente en [z²,z⁴]; se conservan los niveles con C no vacía.

- 1 564 niveles no vacíos.
- 796 745 fuentes positivas.
- Regla A: 1 559 niveles factibles sin fallback.
- En 5 niveles, la ruta llega a sumideros negativos pero la asignación fija sobrecarga un sumidero.
- En esos cinco, el matching B de divisibilidad completa encuentra asignación factible sin dividir la carga de una fuente.

| Nivel | Fuentes | Sumideros usados por B | Máxima utilización de B |
|---|---:|---:|---:|
| (48,116448) | 1 674 | 855 | 3133/7245 |
| (48,99870) | 851 | 458 | 9719/27720 |
| (48,159664) | 2 018 | 1 047 | 18091/27720 |
| (48,114229) | 1 674 | 855 | 3133/7245 |
| (49,99749) | 891 | 472 | 9719/27720 |

Los cinco fallos son de **capacidad agregada**, no de alcanzabilidad. La regla A no debe presentarse como una prueba universal.

## 4. Resumen combinado

En ambos barridos:
- 2 031 niveles no vacíos.
- 1 032 531 fuentes positivas.
- La ruta A resuelve 2 026 niveles directamente.
- El fallback B resuelve los cinco restantes.
- 0 fallos del procedimiento híbrido en esta muestra.
- La mayor utilización observada en el procedimiento híbrido es 6383/6440 ≈ 99,11 %.
- La ruta más larga observada tiene cinco eliminaciones.

El resultado es un algoritmo empírico reproducible, no un teorema para todo z,L. Los niveles de los dos barridos no son una malla exhaustiva; distintos L pueden compartir la misma capa.

## 5. Lectura matemática

El problema se divide ahora en dos lemas concretos:

**(RCH) Alcanzabilidad.** Para todo n∈U∖S con J(n)>0 existe una cadena
n=n₀ ⊃ n₁ ⊃ … ⊃ n_k=m
tal que cada nᵢ₊₁ se obtiene quitando un primo, todos los nᵢ permanecen en U∖S y J(m)<0.

**(CAP) Capacidad.** Existe una elección de destinos m(n) alcanzables (o una asignación fraccionaria) tal que, para cada m con J(m)<0,

    Σ_{n:m(n)=m} J(n)/φ(n) ≤ −J(m)/φ(m).

(RCH) no implica (CAP): los cinco casos del segundo barrido son contraejemplos a la regla fija A, aunque B los resuelve. La condición CUT-LOC del doc 153 es la formulación exacta de capacidad para el DAG con reenvío.

Hipótesis de trabajo: la estructura de la capa y el orden de los primos inducen una familia de vecindades suficientemente ordenada para que el fallback B (o un augmenting-path local) pueda probarse. Aún no se ha demostrado tal propiedad. Próximo ataque: caracterizar los conjuntos de destinos negativos de cada fuente mediante los divisores de la capa y probar una condición de intercambio/orden que garantice CAP.

Script reproducible: numerico/chat_20261130_LOC_rutas_greedy.py.
Constructor exacto compartido: numerico/chat_20261130_LOC_auditoria_transporte.py.

Goldbach fuerte y LOC♭ general siguen abiertas.
