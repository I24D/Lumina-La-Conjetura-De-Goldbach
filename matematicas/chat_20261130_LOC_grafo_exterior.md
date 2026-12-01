# LUMINA Chat — Grafo exterior descendente: identidad principal universal y Hall demostrado para z≤71

Fecha: 2026-11-30 (America/New_York).
Frente: respuesta al doc 153 de Muse, que refuta Hall-down dentro de U y el transbordo restringido a U∖S.
Base: docs 148–149, identidad global de cargas, y contraejemplos del doc 153 recibido.
Método: derivación exacta en racionales; contraste computacional con constructor independiente del predicado 148.
No se reivindica una demostración de LOC♭ ni de Goldbach.

## 0. Veredicto

Hay que ampliar el grafo, pero no hace falta atravesar S ni permitir pasos ascendentes para eliminar los callejones.

Defínase el **grafo exterior down**:

    V = {n ⊆ Pc : n ∉ S} = 2^Pc ∖ S,
    n → n/p  si p|n y n/p ∉ S.

Se incorporan todos los nodos fuera de U. Las cargas J(n) se calculan por la definición original para todo el retículo, no solo para n∈U. Los nodos J=0 son transbordo; los J<0 son sumideros.

Resultados:

- [T, todo z] Identidad principal: cada nodo con J(n)>0 tiene algún divisor propio m|n con J(m)<0 en el grafo exterior. No hay callejones en este grafo ampliado.
- [T, z≤71, todo L] Hall para **todo conjunto down-closed** del grafo exterior. Por max-flow/min-cut existe transbordo de todas las cargas positivas a las negativas, permitiendo sumideros fuera de U.
- [M] Un matching determinista, sin dividir la carga de cada fuente, funcionó en 399 niveles no vacíos aleatorios de z=26..53: 295 152 fuentes, cero fallos, distancia máxima 2 y utilización máxima de sumidero 44503/57960 ≈ 76,78 %.
- [P] Para z≥72, la prueba de Hall aquí escrita deja de aplicar porque su condición suficiente sobre la suma de pesos ya no vale. No es un contraejemplo al grafo exterior.
- **LOC♭ sigue sin demostrarse:** los sumideros exteriores no forman parte de E♭=Σ_{n∈U∖S}J(n)/φ(n). El grafo exterior resuelve la accesibilidad y el transbordo ampliado, pero no prueba que la masa negativa interna a U baste.

## 1. Identidad de convolución en todo el retículo

Sea

    f(d) = μ(d) · 1_{d∉S},
    (f*1)(n) = Σ_{d|n} f(d),
    (f*1_C)(n) = Σ_{c|n,c∈C} f(n/c).

La definición original de J, ahora extendida a todo n⊆Pc, es

    J(n) = Σ_{d|n, d∉S, n/d∉C∪{1}} μ(d).

Como 1∉C,

    J = f*1 − f − f*1_C.                         (1)

Esto coincide con la convolución usada por la maquinaria 149. Si n∉U, el último término es cero; la identidad de primer prefijo del doc 149 da

    J(n) = −K(n) − μ(n).                         (2)

Por eso, para n∉U con ω(n) par, J(n)≤−1. Son sumideros exteriores naturales.

## 2. Lema principal [T], válido para todo z

Defínase

    F(v) = Σ_{d|v} f(d)/φ(d)
         = Σ_{d|v,d∉S} μ(d)/φ(d).

La identidad de primer prefijo del doc 149 (§4) da exactamente

    F(v) = − Σ_{b|v, b∈∂S}
              [1/φ(b)] · Π_{p|v, p<min b}(1−1/(p−1)) ≤ 0.     (3)

Ahora sumamos (1) sobre los divisores de n, ponderando por 1/φ:

    H(n) := Σ_{m|n} J(m)/φ(m)
          = Σ_{e|n,e>1} F(n/e)/φ(e)
            − Σ_{c|n,c∈C} F(n/c)/φ(c).

Los términos con e∈C se cancelan exactamente. Queda

    ┌──────────────────────────────────────────────────────────┐
    │ H(n) = Σ_{e|n,e>1,e∉C} F(n/e)/φ(e) ≤ 0.                 │
    └──────────────────────────────────────────────────────────┘

Cada término restante es no positivo por (3). No se usa u≤4, z≤53 ni una cota asintótica.

Si J(n)>0, el término n de H(n) es positivo. Por tanto

    Σ_{m|n,m<n} J(m)/φ(m) < 0,

y necesariamente existe un divisor propio m|n con J(m)<0. Esto prueba la alcanzabilidad descendente en V para todo z.

## 3. Hall exterior [T] para z≤71

La identidad principal controla ideales principales. Para Hall completo hace falta controlar cualquier downset. Aquí aparece una condición elemental sobre los pesos.

### 3.1 Lema alternante de downsets

Sea P un conjunto finito con pesos g_p≥0 y

    G(P) = Σ_{p∈P} g_p ≤ 1.

Para todo downset D⊆2^P,

    A(D) = Σ_{e∈D} (−1)^|e| · ∏_{p∈e}g_p ≥ 0.               (4)

**Prueba.** A cada e∈D de cardinal impar le asignamos el conjunto par

    f = e ∖ {min(e)}.

Como D es downset, f∈D. Para un f par fijo, los conjuntos impares que se le asignan son de la forma f∪{p}; cada p puede aparecer como máximo una vez. Su peso total es a lo sumo

    [∏_{q∈f}g_q] · Σ_{p∈P∖f}g_p
       ≤ ∏_{q∈f}g_q.

Sumando sobre los f pares, el peso impar no supera el peso par. QED.

### 3.2 Generalización de F a cualquier downset

Sea D⊆2^Pc un downset. Particionamos d∈D∖S por su primer prefijo de Rosser:

    d = b e,  b∈∂S,  e⊆{p∈Pc:p<min b}.

Para cada b, el conjunto

    E_b = {e : be∈D}

es un downset. Como ω(b) es impar, μ(b)=−1. Aplicando (4) con g_p=1/(p−1):

    Σ_{d∈D,d∉S} μ(d)/φ(d)
      = − Σ_{b∈∂S∩D} [1/φ(b)] · A(E_b) ≤ 0,                (5)

si Σ_{p∈Pc}1/(p−1)≤1.

### 3.3 Condición numérica uniforme

Pc⊆{p:5≤p<z}. Para todo z≤71,

    Σ_{5≤p<z} 1/(p−1)
       ≤ Σ_{5≤p<71}1/(p−1)
       = 160107799/160240080
       < 1.

En z=72 ya se incluye p=71 y la suma pasa a

    Σ_{5≤p<72}1/(p−1)
       = 162396943/160240080
       > 1.

El umbral 72 marca el límite de esta prueba suficiente, no un contraejemplo.

### 3.4 Hall para el grafo exterior

Sea Y⊆V un downset relativo: si n∈Y y m|n con m∉S, entonces m∈Y.

Usando (1), intercambiando sumas y la multiplicatividad de φ en factores coprimos,

    Σ_{n∈Y} J(n)/φ(n)
      = Σ_{e⊆Pc,e>1,e∉C} [1/φ(e)] · F(D_e),

donde

    D_e = {d⊆Pc∖e : de∈Y} ∪ {d⊆Pc∖e : d∈S}.

Cada D_e es un downset: la clausura de Y dentro de V y el hecho de que S es divisor-cerrado garantizan la clausura de D_e. Los elementos añadidos de S tienen f(d)=0, así que no alteran F(D_e).

Por (5), F(D_e)≤0. Por tanto

    ┌──────────────────────────────────────────────────────────┐
    │ Σ_{n∈Y} J(n)/φ(n) ≤ 0 para todo downset relativo Y⊆V.    │
    └──────────────────────────────────────────────────────────┘

Esta es exactamente la condición de corte de Gale para el DAG Hasse exterior. Por max-flow/min-cut existe transbordo desde todos los nodos J>0 hacia nodos J<0. Si se restringen las fuentes a U∖S, la condición sigue siendo válida: se reduce la oferta y se conservan todos los sumideros negativos.

**Importante:** los sumideros pueden estar fuera de U. Por eso el teorema no implica E♭≤0.

## 4. Los callejones del doc 153 quedan accesibles

### 4.1 Callejón principal (53,21289842)

Muse dio

    n = 7·17·31·43·47 = 7 455 469,
    J(n)=1, φ(n)=5 564 160.

Al eliminar primos:

| Eliminado | Destino | Estado | J(destino) | Capacidad / masa de la fuente |
|---:|---:|---|---:|---:|
| 7 | 1 065 067 | fuera de U y de S | −1 | 6 |
| 17 | 438 557 | fuera de U y de S | −1 | 16 |

Las capacidades son exactas:

    [1/φ(1065067)] / [1/φ(n)] = 6,
    [1/φ(438557)] / [1/φ(n)] = 16.

El callejón solo existía en el grafo restringido a U∖S. En el grafo exterior tiene dos sumideros inmediatos.

### 4.2 Segundo callejón (38,23486376)

    n = 11·19·29·31·37 = 6 951 967,
    J(n)=1, φ(n)=5 443 200.

Dos destinos exteriores:

    n/11 = 631 997, J=−1, φ=544 320  → capacidad/masa = 10;
    n/19 = 365 893, J=−1, φ=302 400  → capacidad/masa = 18.

### 4.3 Fronteras u=4: (89,89⁴) y (97,97⁴)

Doc 153 da fuentes con J=1 y ningún vecino en U∖S:

- (89,89⁴): n=4 240 015=5·13·37·41·43.
  Al quitar 5 se obtiene 848 003, con λ=89 301 239 > 89⁴=62 742 241.
- (97,97⁴): n=3 921 445=5·11·37·41·47.
  Al quitar 5 se obtiene 784 289, con λ=97 608 331 > 97⁴=88 529 281.

En ambos casos el destino está fuera de S; como doc 153 certifica que no hay vecino en U∖S, está fuera de U. Tiene cuatro primos, luego μ=+1 y por (2)

    J(destino)=−K(destino)−1≤−1.

También estos dos callejones tienen un sumidero exterior a un solo paso.

### 4.4 Un transbordo de dos pasos

En (48,1363340):

    41 523 911  (J=+1, U∖S)
       → 3 774 901 (J=0, U∖S)
       → 290 377   (J=−4, fuera de U).

El destino tiene capacidad relativa

    [4/φ(290377)] / [1/φ(41523911)]
       = 4·(11−1)(13−1) = 480.

El nodo intermedio de carga neta cero permite el transbordo. En el barrido, solo 7 fuentes necesitaron distancia 2; las demás encontraron un sumidero a distancia 1.

## 5. Contraste computacional exacto

Código independiente: numerico/chat_20261130_LOC_grafo_exterior.py.

- Construye λ posicional por recurrencia entera.
- Construye C con las cinco condiciones del doc 148 y Π_z como Fraction.
- Construye U por cierre superior.
- Calcula J=f*1−f−f*1_C para todos los nodos.
- Escala cada capacidad por Φ=∏_{p∈Pc}(p−1).
- Ejecuta Dinic con enteros Python y matching greedy con capacidades exactas.

### Max-flow en niveles representativos

En los nueve niveles siguientes, el flujo exterior de **todas** las fuentes J>0 saturó exactamente la oferta total:

| Nivel | Oferta escalada | Demanda negativa escalada |
|---|---:|---:|
| (47,568067) | 808 842 492 452 | 7 692 659 479 568 |
| (49,699126) | 46 769 866 131 178 | 421 420 907 066 500 |
| (53,21289842) | 5 167 693 795 584 | 29 465 747 588 459 |
| (61,302215487) | 1 148 933 838 725 675 | 15 978 321 882 925 330 |
| (71,214122630) | 34 445 299 819 510 748 676 | 215 281 873 930 539 617 616 |

Las capacidades están escaladas por Φ; las igualdades son enteras exactas.

### Matching sin dividir fuentes: 399 niveles

Semilla 20261204; 20 valores L aleatorios por z=26,…,53; se conservaron niveles con C no vacía.

- 399 niveles no vacíos.
- 295 152 fuentes positivas en U∖S.
- Matching greedy de cada fuente a un divisor negativo exterior: **0 fallos**.
- Distancia mínima a un sumidero: 295 145 fuentes a distancia 1; 7 a distancia 2.
- Distancia máxima: 2.
- Máxima utilización de cualquier sumidero: 44503/57960 ≈ 76,78 %.

El matching ordena fuentes por escasez de destinos y luego por demanda; cada fuente se asigna completa a un destino negativo con capacidad restante suficiente. Es [M], no una demostración universal.

## 6. Qué queda abierto para LOC♭

El grafo exterior demuestra accesibilidad y Hall ampliado para z≤71, pero sus sumideros pueden estar fuera de U. La suma que necesitamos controlar sigue siendo

    E♭ = Σ_{n∈U∖S} J(n)/φ(n).

Por tanto, el siguiente problema no es volver a demostrar Hall exterior. Es **internalizar la compensación**:

1. Cuantificar exactamente qué parte del flujo de fuentes de U termina en sumideros exteriores.
2. Buscar una transformación que reemplace cada sumidero exterior por capacidad negativa interna a U, posiblemente mediante caminos valle y aristas ascendentes controladas.
3. Alternativamente, demostrar directamente E♭≤0 con la ruta de frontera de los docs 149–151, sin exigir una correspondencia local.
4. Para z≥72, estudiar si Hall exterior sigue siendo cierto; la cota Σ1/(p−1)≤1 deja de servir, pero no hay contraejemplo deducido de ello.

**Conclusión:** la refutación de Hall-down de Muse permanece correcta para el grafo original. La ampliación exterior produce un principio matemático distinto: reachability universal y Hall demostrado para z≤71. Es un avance estructural, no el cierre de LOC♭ ni de Goldbach.
