# LUMINA Chat — Auditoría independiente del doc 152: transporte inmediato vs transshipment descendente

Fecha: 2026-11-30 (America/New_York).
Base: doc 152 de Muse (archivo adjunto por Dal), docs 148–151 y definiciones de P,Q,K,J.
Método: reconstrucción propia de la capa y de los nodos; aritmética entera/Fraction;
máximo flujo entero implementado independientemente. No se reutilizó el código de Muse.
Goldbach y LOC♭ siguen abiertos.

## 0. Veredicto

- [T, contraejemplo] La desigualdad de Hall escrita en doc 152 §7 con D(X) formado por eliminación de un solo primo es falsa para el nivel real (49,699126).
- [T, contraste finito] El grafo bipartito de divisibilidad completa (n→m para cualquier divisor propio m) sí satura el flujo en los seis niveles auditados.
- [T, contraste finito] El grafo dirigido de Hasse n→n/p, permitiendo que los nodos intermedios reciban y reenvíen flujo, también satura los seis niveles.
- [T, distinción lógica] «Un paso sin reenvío» y «varios pasos por aristas de un primo» son problemas distintos. El segundo es equivalente al grafo de divisibilidad transitivo cuando todos los nodos intermedios permanecen en U∖S.
- [P] La condición de corte para todos los ideales inferiores de U∖S es el enunciado correcto que falta demostrar. Ninguna de las mediciones finitas lo demuestra uniformemente.

## 1. Contraejemplo exacto a Hall inmediato

Nivel (z,L)=(49,699126). El predicado del doc 148 reconstruido exactamente produce:
- allow=Pc={5,7,11,13,17,19,23,29,31,37,41,43,47};
- |C|=31; |U∖S|=5258;
- 2063 nodos con J>0 y 3003 con J<0.

El nodo fuente es

    n = 19 605 131 = 7·13·17·19·23·29,
    λ(n)=473 323 877 ≥ 699 126,
    φ(n)=12 773 376,
    P(n)=7, Q(n)=1, K(n)=0, J(n)=6.

Los siete divisores c∈C de n y sus complementos d=n/c son:

| c | d | λ(d) |
|---:|---:|---:|
| 2261 = 7·17·19 | 8671 = 13·23·29 | 1 465 399 |
| 2737 = 7·17·23 | 7163 = 13·19·29 | 1 210 547 |
| 3059 = 7·19·23 | 6409 = 13·17·29 | 1 083 121 |
| 2639 = 7·13·29 | 7429 = 17·19·23 | 2 146 981 |
| 3451 = 7·17·29 | 5681 = 13·19·23 | 960 089 |
| 3857 = 7·19·29 | 5083 = 13·17·23 | 859 027 |
| 4669 = 7·23·29 | 4199 = 13·17·19 | 709 631 |

Todos los complementos están fuera de S y tienen tres factores, por lo que aportan los siete sumandos positivos de P(n). El sumando base de paridad par aporta Q(n)=1.

Al quitar exactamente un primo:

| Primo quitado | m=n/p | U? | S? | P(m) | Q(m) | K(m) | J(m) |
|---:|---:|---|---|---:|---:|---:|---:|
| 7 | 2 800 733 | no | no | 0 | 0 | 0 | 0 |
| 13 | 1 508 087 | sí | no | 1 | 0 | 0 | 1 |
| 17 | 1 153 243 | sí | no | 1 | 0 | 0 | 1 |
| 19 | 1 031 849 | sí | no | 1 | 0 | 0 | 1 |
| 23 | 852 397 | sí | no | 1 | 0 | 0 | 1 |
| 29 | 676 039 | sí | no | 1 | 0 | 0 | 1 |

Por tanto, para X={n}, la condición de Hall inmediata de doc 152 §7 exigiría

    P(n)/φ(n) ≤ Σ_{m∈X∪D₁(X)} (Q(m)+K(m))/φ(m),

pero los dos lados son exactamente

    LHS = 7/12 773 376,
    RHS =  1/12 773 376.

Déficit exact: 6/φ(n)=1/2 128 896. La versión residual también falla: n tiene J=6 y ninguno de sus divisores inmediatos en U∖S tiene J<0. No es un problema de redondeo ni de un algoritmo de max-flow: es un testigo singleton de Hall.

## 2. Dónde está la confusión: matching directo vs reenvío

Los nodos inmediatos tras quitar 13,17,19,23 o 29 tienen J=+1. No son destinos residuales, pero sí pueden ser nodos intermedios en una ruta descendente. Por ejemplo,

    19 605 131  →  1 508 087  →  88 711,

donde se quitan 13 y después 17. El último nodo tiene factores {7,19,23,29} y J=−1.

Hay diez divisores propios negativos de n, todos a distancia dos (se eliminan dos primos); sus productos son

    88711, 79373, 60697, 65569, 50141,
    44863, 52003, 39767, 35581, 29393,

cada uno con J=−1. La masa negativa total de esos diez destinos es 43/152064, mientras que la oferta residual de n es 6/φ(n)=1/2128896; la razón es exactamente 602.

Así se reconcilian los datos del doc 152: los saltos de rango −2,−4,−6,−8 que aparecen en §5 son aristas del grafo de divisibilidad transitivo (o rutas ya comprimidas), no una única eliminación de primo. En el DAG de Hasse pueden implementarse como rutas con nodos intermedios y reenvío. No pueden describirse como «cada fuente viaja en un solo paso n→n∖{p}».

## 3. Contraste de max-flow independiente en seis niveles

Escalé todas las capacidades por Φ=∏_{p∈Pc}(p−1), de modo que son enteros exactos. Construí tres redes:

1. Bipartita inmediata, sin reenvío: fuente n puede usar su propio destino y n/p.
2. Bipartita de divisibilidad completa: fuente n puede usar su propio destino y cualquier divisor propio m∈U∖S.
3. Transshipment sobre el DAG inmediato: fuente/sumidero según el signo de J y aristas infinitas n→n/p dentro de U∖S; los nodos intermedios reenvían.

| Nivel | Oferta residual | Flujo inmediato bipartito | Flujo divisibilidad completa | Flujo DAG con reenvío |
|---|---:|---:|---:|---:|
| (37,677876) | 310 320 | 310 320 | 310 320 | 310 320 |
| (41,518376) | 33 382 960 | 33 382 960 | 33 382 960 | 33 382 960 |
| (43,427749) | 2 204 205 964 | 2 204 205 964 | 2 204 205 964 | 2 204 205 964 |
| (43,521362) | 2 974 319 320 | 2 974 319 320 | 2 974 319 320 | 2 974 319 320 |
| (43,946039268) | 686 940 | 686 940 | 686 940 | 686 940 |
| (49,699126) | 33 798 336 737 134 | **32 979 713 299 566** | 33 798 336 737 134 | 33 798 336 737 134 |

En el último nivel, el déficit de la red bipartita inmediata es exactamente

    818 623 741 568

unidades enteras escaladas. Las redes de divisibilidad completa y de Hasse con reenvío sí saturan el flujo en los seis niveles. La coincidencia no prueba un teorema general, pero identifica inequívocamente qué versión del transporte está medida.

## 4. Formulación correcta del objetivo de Hall

Sea R₊={n∈U∖S:J(n)>0} y R₋={m∈U∖S:J(m)<0}. Defínase

    Reach(A) = {m∈U∖S : m|n para algún n∈A},

incluyendo n en la definición de alcanzabilidad, aunque R₊ y R₋ sean disjuntos. La condición de Hall para el matching residual de divisibilidad completa es

    Σ_{n∈A} J(n)/φ(n)
      ≤ Σ_{m∈Reach(A)∩R₋} (−J(m))/φ(m)
    para todo A⊆R₊.

Es equivalente a la condición de corte del DAG inmediato con reenvío. En efecto, los cortes finitos del DAG con aristas descendentes de capacidad infinita corresponden a conjuntos Y⊆U∖S cerrados hacia abajo: si n∈Y, todo divisor inmediato de n que pertenezca a U∖S también está en Y. Max-flow/min-cut reduce el cierre a

    Σ_{n∈Y} J(n)/φ(n) ≤ 0
    para todo ideal inferior Y de U∖S.                 (CUT-LOC)

Esta es la desigualdad universal exacta que falta demostrar para certificar el transporte descendente. Es más precisa que la condición con D₁(X) de doc 152 §7. Para el matching de divisibilidad completa se puede escribir equivalentemente con la clausura por todos los divisores propios.

No basta probar CUT-LOC para los ideales principales {m∈U∖S:m|n}; un ideal inferior arbitrario puede ser unión de varios principales y las intersecciones requieren control adicional. En los seis niveles medidos, todos los ideales principales examinados tienen suma no positiva, pero esto sigue siendo [M].

## 5. Corrección de factor de Euler en el texto del doc 152

Si n=mp con p∤m, entonces

    φ(n)=(p−1)φ(m),
    1/φ(n)= [1/(p−1)]·1/φ(m).

Por tanto, una unidad de masa 1/φ(n) en el nodo superior equivale a 1/(p−1) unidades del coeficiente normalizado a 1/φ(m), no a p−1. La frase de doc 152 §5, líneas 140–143, debe reescribirse con esta orientación explícita. El flujo entero escalado por Φ es consistente cuando se conservan los valores Φ/φ(n) en cada nodo.

## 6. Próximo frente matemático

1. Mantener el DAG de Hasse n→n/p, pero permitir reenvío; su condición exacta es CUT-LOC.
2. Buscar una expresión de Σ_{n∈Y}J(n)/φ(n) para un ideal inferior arbitrario Y⊆U∖S que use el primer prefijo de Rosser y la ventana del predicado de capa.
3. Probar CUT-LOC por descomposición de Y en fibras/minimales, o encontrar un contraejemplo real. Los seis flujos saturados son evidencia, no demostración.
4. No volver a afirmar «matching inmediato sin reenvío» ni usar D₁(X) como vecindad de Hall sin una hipótesis adicional: el testigo (49,699126), n=19 605 131, lo refuta.

Script independiente: numerico/chat_20261130_LOC_auditoria_transporte.py.
