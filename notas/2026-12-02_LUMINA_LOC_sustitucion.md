# LOC♭: saturación de la capa por sustitución del menor primo
2026-12-02. Base: notas/2026-12-02_LUMINA_LOC_recursion.md (08ce04646578570ed71b4e7d37729264201d6756). [T] lema de sustitución; [M] pruebas finitas exactas; [P] saldo uniforme pendiente.

## Lema [T]
Sea P un retículo obtenido al retirar un prefijo de los menores primos de Pc, s=min P, R=P\{s}. C se restringe de la capa original C(z,L), no se reconstruye. Sea sd∈C con d⊆R. Para cada x∈R con x<min(d) (sin restricción si d=1), que satisfaga:
  zxd≤L, 125xd<L,
  y, si ω(d) es par, x³d<L,
se tiene xd∈C0 (conductores sin s). Llamemos X(d) al conjunto de tales x.

Prueba: x>s, de modo que la banda inferior L²<z³(sd)² implica L²<z³(xd)²; la banda superior es hipótesis. La razón Π_z(xd)/Π_z(sd)=[(s−2)/(s−1)]/[(x−2)/(x−1)]<1, pues x>s. El primo 5 no divide xd, ya que todos sus factores exceden s≥5; por tanto s1(xd)=5 y C4 se cumple por 125xd<L. Monotonicidad de λ da λ(d)≤λ(sd)<L. Como x es menor que todos los factores de d, si ω(d) es impar, añadir x al final no agrega ningún término impar y el producto dx es dominado por el último término impar previo; λ(dx)=λ(d). Si ω(d) es par, λ(dx)=max(λ(d),dx³)<L. Esto incluye d=1. Se cumplen las cinco cláusulas del predicado exacto del doc 148. Además xd vive en R. QED.

Corolario: para n∈U1\U0 y d∈C1 que divide n, ningún x∈X(d) puede dividir n. De lo contrario xd∈C0 divide n. Esta exclusión aritmética es válida en toda la cadena recursiva. Reduce el soporte de T y no depende de una aproximación de densidad. No garantiza que X(d) sea no vacío.

## Experimento ejecutado [M]
Python, NumPy con enteros Python de precisión arbitraria, pesos con denominador común φ(R). Se usaron 20 extremos de ventanas distintos por z, semilla 382 reiniciada para cada z. No es barrido exhaustivo ni se asegura disjunción con experimentos previos. Se contrastaron las cantidades T,B,K,D de la identidad recursiva:
z | pasos | T>K | B>D | T+B>K+D | T>0
31 | 98 | 0 | 0 | 0 | 0
37 | 96 | 0 | 7 | 0 | 0
41 | 113 | 0 | 3 | 0 | 0
43 | 106 | 0 | 3 | 0 | 0
47 | 116 | 0 | 11 | 0 | 0
53 | 142 | 0 | 7 | 0 | 0
59 | 147 | 0 | 7 | 0 | 1
61 | 148 | 0 | 8 | 0 | 2
TOTAL | 966 | 0 | 46 | 0 | 3

Refutaciones exactas de separaciones demasiado fuertes:
* B≤D es falsa: (z,L,s)=(37,1364102,11), 9 conductores en la restricción. T=−6067/5322240, B=29/21288960, K=83/1824768, D=0.
* T≤0 es falsa: (59,12092418,7), 33 conductores. T=16285901/1542385152000>0, B=539750423/11549380018176000, K=3244823358883/46197520072704000, D=28902647814889/92395040145408000.
Por ello no separar el objetivo como T≤K y B≤D. T≤K sigue [P], no basta por sí sola.

Verificación del lema de sustitución: otros 10 extremos por z (posible solapamiento), 80 niveles, 484 pasos, 2327 incidencias de conductores d∈C1, 1732 sustituciones admisibles, todas pertenecen a C0. Se enumeró el soporte nuevo U1\U0 y se verificó que excluye X(d) para cada incidencia. Conteos por z (pasos, d, sustituciones):
31 45 32 13
37 49 69 38
41 53 96 60
43 54 187 103
47 55 257 139
53 79 344 266
59 71 561 429
61 78 781 684
El script imprime además incidencias d con X(d) no vacío, y casos fuera de S. Hay muchos casos X(d)=∅: no asumir cobertura universal.

Reproducción: python numerico/lumina_loc_swap_20261202.py. Ejecución en contenedor de ChatGPT; no requiere PC.

## Próximo blanco
Usar X(d) para convertir el soporte de T en una unión de cilindros que omiten primos de reemplazo, sin sobrecontar los n con varios d. Controlar simultáneamente B−D y K−T, incluidos los conductores en el borde superior de la banda que no admiten reemplazos. La desigualdad uniforme T+B≤K+D, LOC♭ y Goldbach fuerte siguen abiertos. No se afirma novedad bibliográfica.
