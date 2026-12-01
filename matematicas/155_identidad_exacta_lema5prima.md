# Doc 155 — Identidad exacta de la masa de frontera: Lema 5′ demostrado y cota axial reforzada

**Fecha:** 2026-11-30 / 2026-12-01. **Línea:** LOC♭, respuesta a docs 151 y 154.  
**Etiquetas:** [T] demostración algebraica; [M] verificación exacta independiente.  
**Resultado central:** el Lema 5′ del doc 151 no necesita una hipótesis nueva ni un argumento probabilístico incompleto. Es una sub-suma de una identidad exacta para −κ♭(b). La identidad da además una cota axial más fuerte.

## 0. Veredicto

Para todo b∈∂S∩U del retículo de Pc:

1. **[T] Identidad completa**
   
       −κ♭(b) = Π₋ · Σ_{(e,t)∈(2^{P₋}×2^{P₊})∖({(∅,∅)}∪C_b)}
                         w₋(e) w₊(t).

   Todos los sumandos son positivos.

2. **[T] Lema 5′ demostrado.** La cota del doc 151 se obtiene reteniendo dos subfamilias disjuntas de esa suma: los pares bajos (e,∅), e≠∅, e∉C; y los pares altos (∅,{x}), {x}∉C.

3. **[T] Cota axial reforzada.** Se pueden conservar todos los subconjuntos altos no vacíos, no solo los singletons. Esto produce una cota inferior explícita B_ax(b)≥peso_5′(b), todavía sin contar términos mixtos.

4. **[M] 14 302/14 302 nodos de U∩∂S de los 46 niveles distintos del doc 151 satisfacen la identidad exacta y ambas cotas, con aritmética racional.**

5. **[M] La comparación global de masas mejora:** en los 26 niveles con positivos y estrato U∩∂S∩{ω≥5} no vacío, LB_ax/UB≥480653733/434043350≈1,107386. El peor nivel es (43,521362). El margen anterior del Lema 5′ era 1,005648.

Esto demuestra el Lema 5′, pero **no demuestra aún (COUNT), (LOC♭) ni Goldbach fuerte**. Lo que sigue abierto es una comparación global de masas por nivel.

## 1. Notación y definiciones

Fijemos b∈∂S∩U y p₀=p(b), el menor primo de b. Partimos los primos de Pc que no dividen b en dos conjuntos:

    P₋ = {p∈Pc : p<p₀},
    P₊ = {q∈Pc : q>p₀, q∤b}.

No hay un primo igual a p₀ en ninguno: p₀|b. Para e⊆P₋ y t⊆P₊, definimos

    w₋(e) = ∏_{p∈e} 1/(p−2),
    w₊(t) = ∏_{q∈t} 1/(q−1),
    Π₋    = ∏_{p∈P₋} (p−2)/(p−1).

Sea

    C_b = {(c∩P₋, c∩P₊) : c∈C, (c,b)=1}.

Cada c∈C coprimo con b se descompone de manera única como c=c₋c₊ con c₋⊆P₋ y c₊⊆P₊; por tanto C_b es una familia de pares. Como 1∉C, (∅,∅)∉C_b.

Recordamos las definiciones del doc 149:

    A⁻(b) = Σ_{e⊆P₋} μ(e)/φ(e) · [be∈U],
    A⁺_Pc(b) = Σ_{t⊆P₊} 1/φ(t) · [bt∈U],
    A^C(b) = Σ_{c∈C,(c,b)=1} Π₋^{(c)}/φ(c),
    κ♭(b) = A⁻(b)+A^C(b)−A⁺_Pc(b),

donde Π₋^{(c)}=∏_{p∈P₋,p∤c}(p−2)/(p−1).

Como b∈U y U es cerrado hacia arriba, be∈U y bt∈U para todos e⊆P₋, t⊆P₊.

## 2. Identidad exacta [T]

Por b∈U:

    A⁻(b) = Σ_{e⊆P₋} μ(e)/φ(e)
           = ∏_{p∈P₋}(1−1/(p−1))
           = Π₋.

También:

    A⁺_Pc(b) = Σ_{t⊆P₊} 1/φ(t)
             = ∏_{q∈P₊}(1+1/(q−1)).

Para c∈C coprimo con b, escribimos c=c₋c₊. Entonces

    Π₋^{(c)}/φ(c)
      = Π₋ · ∏_{p∈c₋}1/(p−2) · ∏_{q∈c₊}1/(q−1)
      = Π₋ w₋(c₋)w₊(c₊).

Por tanto

    A^C(b) = Π₋ Σ_{(e,t)∈C_b} w₋(e)w₊(t).

Además,

    Π₋ · ∏_{p∈P₋}(1+1/(p−2)) = 1,

así que

    A⁺_Pc(b)
      = Π₋ · ∏_{p∈P₋}(1+1/(p−2))
             · ∏_{q∈P₊}(1+1/(q−1))
      = Π₋ Σ_{e⊆P₋, t⊆P₊} w₋(e)w₊(t).

Sustituyendo en −κ♭=A⁺−A⁻−A^C:

    −κ♭(b)
      = Π₋ [ Σ_{e⊆P₋,t⊆P₊}w₋(e)w₊(t)
             − 1
             − Σ_{(e,t)∈C_b}w₋(e)w₊(t) ].

El término 1 es exactamente el peso de (e,t)=(∅,∅). Como C_b no contiene ese par, la resta elimina dos conjuntos disjuntos de términos de la expansión completa. Queda la identidad:

    −κ♭(b)
      = Π₋ Σ_{(e,t)∈(2^{P₋}×2^{P₊})∖({(∅,∅)}∪C_b)}
                   w₋(e)w₊(t).                         (155.1)

Esto prueba, de paso, κ♭(b)≤0 para b∈U, y da una descomposición exacta de toda la masa negativa en configuraciones ausentes de C.

## 3. Corolario: Lema 5′ [T]

La suma de (155.1) contiene las dos subfamilias disjuntas:

    X₋ = {(e,∅) : ∅≠e⊆P₋, e∉C},
    X₊¹ = {(∅,{q}) : q∈P₊, {q}∉C}.

Sus pesos son, respectivamente,

    Σ_{(e,∅)∈X₋} w₋(e)
       = Σ_{∅≠e⊆P₋,e∉C} ∏_{p∈e}1/(p−2),

    Σ_{(∅,{q})∈X₊¹} w₊({q})
       = Σ_{q∈P₊,{q}∉C} 1/(q−1).

Como ambas familias están contenidas en el complemento de {(∅,∅)}∪C_b y son disjuntas,

    |κ♭(b)| = −κ♭(b)
      ≥ Π₋ · [
          Σ_{∅≠e⊆P₋,e∉C} ∏_{p∈e}1/(p−2)
          + Σ_{q∈P₊,{q}∉C} 1/(q−1)
        ].

Esto es exactamente el Lema 5′ del doc 151. ∎

**Cambio de etiqueta:** Lema 5′ pasa de [P] a **[T]**. La verificación de 14 302 instancias deja de ser la evidencia principal: la desigualdad ahora se sigue de una identidad finita exacta.

## 4. Cota axial reforzada [T]

En lugar de conservar solo los singletons altos, conservamos todos los pares con una coordenada vacía:

    X₊ = {(∅,t) : ∅≠t⊆P₊, t∉C}.

La familia X₊ contiene X₊¹. Por (155.1):

    B_ax(b) := Π₋ · [
       Σ_{∅≠e⊆P₋,e∉C} w₋(e)
       + Σ_{∅≠t⊆P₊,t∉C} w₊(t)
    ] ≤ |κ♭(b)|.                                        (155.2)

La cota B_ax es explícita: la segunda suma puede escribirse como

    ∏_{q∈P₊}(1+1/(q−1)) − 1
      − Σ_{∅≠t⊆P₊,t∈C} ∏_{q∈t}1/(q−1).

La identidad completa (155.1) contiene además los términos mixtos e≠∅, t≠∅ que no pertenecen a C_b. Se omiten en B_ax, por lo que no se necesita estimarlos para la cota.

## 5. Verificación independiente y efecto sobre (COUNT) [M]

Implementación: numerico/155_verifica_identidad_lema5prima.py. Reconstruye los 46 niveles distintos del 151_COUNT2.py, usa Nivel y Frontera de la maquinaria 149, y calcula las sumas de (155.1) y (155.2) en Fraction.

Resultados:

- Nodos b∈U∩∂S generados = chequeados: **14 302**.
- Identidad completa −κ♭(b)=B_full(b): **14 302/14 302**, 0 discrepancias.
- Lema 5′: **14 302/14 302**, 0 violaciones.
- Cota axial B_ax: **14 302/14 302**, 0 violaciones.
- Niveles con positivos y estrato U∩∂S∩{ω≥5} no vacío: **26**.
- Comparación LB_ax/UB: **26/26 ≥ 1**.
- Peor cociente exacto:

      (z,L) = (43,521362),
      LB_5′/UB = 43649472/43404335 = 1,0056477538…,
      LB_ax/UB = 480653733/434043350 = 1,1073864695….

El reforzamiento eleva el margen mínimo medido de 0,56 % a 10,74 %. En ese peor nivel, la suma axial coincide con toda la masa negativa del estrato; en otros niveles quedan además términos mixtos positivos.

Estos números son [M], no una prueba uniforme de la comparación global.

## 6. La conexión con el callejón ascendente del doc 154

El doc 154 localiza la masa de n₀=7 455 469 en superconjuntos n₀q. Para cualquier q∤n₀:

    φ(n₀q)=(q−1)φ(n₀),

por lo que la capacidad del sumidero superior, normalizada por la masa de n₀ (J(n₀)=1), es exactamente

    [−J(n₀q)/φ(n₀q)] / [1/φ(n₀)]
       = −J(n₀q)/(q−1).

Reconstrucción exacta de los ocho superconjuntos sumidero del nivel (53,21289842):

| q | J(n₀q) | Capacidad relativa |
|---:|---:|---:|
| 5 | −3 | 3/4 |
| 11 | −4 | 2/5 |
| 13 | −4 | 1/3 |
| 19 | −4 | 2/9 |
| 23 | −3 | 3/22 |
| 29 | −1 | 1/28 |
| 37 | −1 | 1/36 |
| 41 | −1 | 1/40 |

Las ramas q=5 y q=11 elegidas en el doc 154 suman 3/4+2/5=23/20>1; también q=5 y q=13 suman 13/12>1. Ninguna rama individual basta (la mayor aporta 3/4), así que en este ejemplo hacen falta al menos dos ramas de subida inmediata; la pareja no es única.

Esto es una identidad de capacidad local, no una ley general de «exactamente dos ramas». El doc 154 da ocho ramas sumidero disponibles; el flujo puede repartir la masa entre distintas parejas o entre más ramas. La dilución por q−1 explica el coste de cada subida, pero no determina por sí sola cuántas ramas bastarán en otros nodos.

## 7. Qué falta para cerrar LOC♭

El doc 151 redujo (LOC♭) a (W5-a), (W5-b) y (COUNT), y luego redujo (COUNT) a una comparación de cotas. Con este resultado:

- **Lema 5′:** [T], demostrado.
- **Cota axial B_ax:** [T], demostrada.
- **(COUNT_ax):** [P], demostrar uniformemente Σ_{b∈U∩∂S,ω≥5} B_ax(b)/φ(b) ≥ UB.
- **(W5-a), (W5-b):** [P], sin cambio.
- **(M3), (LOC♭):** [P], sin cambio.
- **Goldbach fuerte:** abierta.

El siguiente ataque analítico es (COUNT_ax), no Hall-SWAP ni Hall-VALLEY. La cota axial deja más margen y conserva una interpretación combinatoria clara: cada término negativo cuenta una configuración baja o alta que la capa C no contiene. La identidad completa añade las configuraciones mixtas.

**Conclusión:** la parte fina del Lema 5′ ya tiene demostración. El transporte ascendente del doc 154 explica por qué una compensación puede repartirse entre ramas, pero no aporta una ley universal de dos ramas. La identidad de frontera (155.1) es el resultado nuevo que conviene llevar ahora al frente COUNT.
