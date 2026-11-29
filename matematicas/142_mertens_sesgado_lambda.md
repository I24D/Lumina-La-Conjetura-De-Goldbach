# Doc 142 — Mertens sesgado por λ: ideal de divisibilidad, recursión dual y sonda finita

**Fecha:** 2026-11-29.  
**Base:** Docs 140 y 141; definición operativa de λ en `numerico/129a_descomposicion.py`.  
**Objeto:** avanzar en la pieza asignada a Lumina: `B_D(t)`, sin trasladar indebidamente a ella el PNT de `A_h(x)`.  
**Naturaleza:** identidades exactas [T]; cálculo finito con doble precisión hasta `N=3·10^7` [M]; ninguna afirmación asintótica nueva [P].

## 0. Veredicto

La restricción `λ(d)≤t` no es multiplicativa, pero sí tiene una estructura exacta aprovechable:

1. La región `S_t={d: λ(d)≤t}` es un **ideal de divisibilidad**: si `d∈S_t` y `e|d`, entonces `e∈S_t`.
2. La definición de λ admite una **recursión de dos estados**, según los prefijos impares y pares de la lista decreciente de primos.
3. El sondeo hasta `3·10^7` muestra que `B_D(t)` no hereda la cancelación de `A_h(t)`. La restricción por λ cambia materialmente la suma.

Esto no prueba una ley asintótica para `B_D(t)`. Sí descarta que se pueda aplicar directamente el resultado de Doc 140 sustituyendo el corte por tamaño por el corte λ.

## 1. Definiciones exactas

Sea `d=p_1p_2\cdots p_k` libre de cuadrados, con

    p_1 > p_2 > ··· > p_k,

y sea `P_j=p_1\cdots p_j`. Definimos dos funciones:

    λ_o(d) := max(d, max_{j impar} P_j p_j²),
    λ_e(d) := max(d, max_{j par}   P_j p_j²),

tomando el máximo de la segunda parte como vacío cuando no hay índices de esa paridad. Para `d=1`, fijamos `λ_o(1)=λ_e(1)=1`.

La λ de los Docs 113/129a es exactamente `λ_o`. Escribimos

    a_h(d) := μ(d)h(d)/φ(d),
    B_D(t) := Σ_{d≤D, λ_o(d)≤t} a_h(d).

Como `λ_o(d)≥d`, para `t≤D` se tiene la identidad exacta

    B_D(t) = B_o(t) := Σ_{λ_o(d)≤t} a_h(d).

En ese rango, el corte `d≤D` es redundante.

## 2. La región λ≤t es un ideal de divisibilidad [T]

**Proposición.** Si `e|d` y ambos son libres de cuadrados, entonces

    λ_o(e) ≤ λ_o(d).

**Demostración.** Escribamos los primos de `d` como `p_1>···>p_k` y los de `e` como `q_1>···>q_m`, donde `q_j=p_{i_j}` con `i_1<···<i_m`. En particular `i_j≥j` y `q_1···q_j≤P_{i_j}`.

Fijemos un índice impar `j` de `e`. El término correspondiente en `λ_o(e)` cumple

    q_1···q_j q_j² ≤ P_{i_j} p_{i_j}².

Si `i_j` es impar, el miembro derecho es uno de los términos que definen `λ_o(d)`. Si `i_j` es par, `i_j−1` es impar y, como `p_{i_j}≤p_{i_j−1}`,

    P_{i_j}p_{i_j}²
      = P_{i_j−1}p_{i_j}³
      ≤ P_{i_j−1}p_{i_j−1}²
      ≤ λ_o(d).

Además `e≤d`. Todos los términos del máximo que define `λ_o(e)` están acotados por `λ_o(d)`. ∎

Por tanto, para cualquier `D,t`, el conjunto finito

    S_{D,t} := {d≤D : μ(d)≠0, λ_o(d)≤t}

es cerrado bajo divisores. En particular `S_t` es un ideal de divisibilidad.

### 2.1 Fórmula exacta mediante elementos maximales

Sea `M_{D,t}` el conjunto de elementos maximales de `S_{D,t}` respecto a divisibilidad. Entonces

    S_{D,t} = ⋃_{m∈M_{D,t}} {d : d|m}.

Para un entero libre de cuadrados `g`, la suma sobre sus divisores se factoriza exactamente:

    W(g) := Σ_{d|g} a_h(d)
          = Π_{p|g}(1+a_h(p))
          = Π_{p|g} (p−1)²/(p²−p+1).

Por inclusión-exclusión,

    B_D(t)
      = Σ_{∅≠J⊆M_{D,t}} (−1)^{|J|+1}
          W(gcd{m : m∈J}).                         (2.1)

La identidad es exacta y finita. No es todavía una cota útil: el número de subconjuntos de `M_{D,t}` puede ser enorme. Sí muestra que el problema es una suma alternante sobre un ideal de divisibilidad, no un producto de Euler completo.

## 3. Recursión dual impar/par [T]

Sea `d=pm`, donde `p=P^+(d)` es el mayor primo y `P^+(m)<p`. Al anteponer `p` a la lista decreciente de primos de `m`:

- el prefijo impar de longitud 1 aporta `p³`;
- los prefijos impares de longitud `2r+1≥3` corresponden a prefijos pares de longitud `2r` en `m`;
- los prefijos pares de longitud `2r` corresponden a prefijos impares de longitud `2r−1` en `m`.

El producto completo está incluido en ambas funciones. Por tanto, las identidades exactas son

    **λ_o(pm) = max(p³, p·λ_e(m)),**
    **λ_e(pm) = p·λ_o(m).**                         (3.1)

Definamos las sumas con corte de primo

    B_o(x;y) := Σ_{λ_o(d)≤x, P⁺(d)≤y} a_h(d),
    B_e(x;y) := Σ_{λ_e(d)≤x, P⁺(d)≤y} a_h(d),

y la notación `B_e(x;p^-)` para imponer `P⁺(m)<p` (análogamente para `B_o`). La descomposición por el mayor primo da

    **B_o(t;y)
      = 1 + Σ_{p≤min(y,t^{1/3})} a_h(p) B_e(t/p;p^-),**

    **B_e(t;y)
      = 1 + Σ_{p≤min(y,t)} a_h(p) B_o(t/p;p^-).**    (3.2)

En particular,

    B_o(t) = 1 + Σ_{p≤t^{1/3}} a_h(p)B_e(t/p;p^-).

Estas fórmulas son exactas; no se ha aproximado `a_h(p)` por `−1/p` ni se ha aplicado PNT a las sumas interiores. La recursión no cierra sobre `B_o` sola: necesita las sumas de estado par con corte estricto de primo. Ese es el obstáculo analítico concreto.

El script `numerico/142a_validacion_recursion.py` verifica ambas identidades de (3.1) y la recurrencia de `B_o) en fracciones exactas para `t=10,30,100,300,1000,3000`; en los seis casos, la suma directa y el lado recursivo coinciden exactamente. Salida: `numerico/resultados/142a_validacion_recursion.txt`.

## 4. Cálculo finito y validación [M]

Para calcular `λ_o(n)` en el tamiz, se retira el menor primo `p=spf(n)` y se escribe `m=n/p`. Al añadir `p` al final de la lista decreciente, el nuevo prefijo tiene longitud impar exactamente cuando `ω(m)` es par. Para `n` libre de cuadrados:

    λ_o(n) = max(λ_o(m), n, n p² · 1_{ω(m) par}).  (4.1)

El programa `numerico/142_bd_lambda.cpp` implementa (4.1) con un tamiz, y contrasta la recurrencia contra la definición literal por prefijos en todos los enteros libres de cuadrados hasta 200.000.

**Validación:** 121.581 enteros libres de cuadrados comprobados; cero discrepancias. Corrida de producción: `N=30.000.000`, 18.237.828 enteros libres de cuadrados en el rango completo.

Para `D=N` y `t≤D`, la tabla da `B_D(t)`. `A_h(t)` es la suma parcial sin restricción λ del Doc 140. El producto de comparación es `Π_h(y)=Π_{p≤y}(1+a_h(p))`, con `y=t^{1/3}`.

| t | B_D(t) | B_D(t) log t | B_D(t) (log t)² | Π_h(t^(1/3)) | B_D/Π_h | A_h(t) |
|---:|---:|---:|---:|---:|---:|---:|
| 1.000 | 0,12149976 | 0,83929 | 5,79761 | 0,12149976 | 1,0000 | 0,00748620 |
| 10.000 | 0,09287939 | 0,85545 | 7,87899 | 0,08892902 | 1,0444 | −0,00272289 |
| 100.000 | 0,07716854 | 0,88844 | 10,22849 | 0,07323622 | 1,0537 | −0,00068293 |
| 1.000.000 | 0,06606210 | 0,91268 | 12,60916 | 0,06201778 | 1,0652 | 0,00025516 |
| 3.000.000 | 0,06157280 | 0,91830 | 13,69570 | 0,05736484 | 1,0734 | 0,00006518 |
| 10.000.000 | 0,05743936 | 0,92581 | 14,92235 | 0,05324020 | 1,0789 | 0,00013592 |
| 20.000.000 | 0,05519985 | 0,92798 | 15,60046 | 0,05088505 | 1,0848 | −0,00007023 |
| 30.000.000 | 0,05413866 | 0,93209 | 16,04751 | 0,05000413 | 1,0827 | −0,00005171 |

**Nota de corrección numérica.** La primera versión del sondeo almacenaba λ en entero signed de 64 bits. Para primos grandes, el término `p³` supera ese rango; el desbordamiento afectaba los umbrales por encima de aproximadamente 2,1·10⁶. Se sustituyó por intermedios `__uint128_t` y saturación en `N+1` para la tabla con `t≤D=N`. Los cuatro renglones superiores a 10⁶ de la primera salida quedan sustituidos por los valores de esta versión corregida. El script y el resultado corregidos son los únicos autoritativos.

**Lectura estrictamente finita.**

- Los incrementos `B_D(t₂)−B_D(t₁)` pueden ser positivos o negativos; `B_D(t)` no es monótona cuando D queda fijo y t recorre todo su rango.
- Para `t≤D`, `B_D(t)=B_o(t)`. En los puntos de 10⁵ a 3·10⁷, `B_o(t)·log t` se mueve de 0,888 a 0,932. Es compatible con una candidata `B_o(t)≈C_λ/log t`, con `C_λ` cercano a 0,93 en esta ventana, pero no demuestra ninguna ley asintótica.
- A `t=10^7`, `B_o(t)=0,05744` mientras `A_h(t)=0,0001359`: más de 400 veces mayor. La restricción λ impide trasladar a `B_D` la cancelación PNT de la suma sin corte.
- `B_o(t)` no coincide con el producto `Π_h(t^{1/3})`; en la parte alta de la ventana la razón está alrededor de 1,08. El producto de Euler completo sobre primos pequeños es una referencia, no una identidad para el ideal truncado.

El cálculo es un diagnóstico reproducible, no una prueba de una ley para `B_D(t)`.

### 4.1 Perfil completo con D fijo y t>D [M]

La tabla de §4 solo cubre `t≤D`, donde el corte por tamaño es redundante. Para la integral de Stieltjes del Doc 140 también importa el perfil con D fijo y umbrales `t>D`. El programa `numerico/142b_bd_fixed_D.cpp` calcula ese perfil con λ de 128 bits, agrupa los saltos por valor exacto de λ y valida la recurrencia contra la definición literal.

**Caso D=601²=361.201.** Es una escala útil porque z=601 aparece en el frente de medición del Doc 136; no se afirma que `g_L` tenga exactamente este soporte ni que el nivel L sea z⁵.

- Hay 219.594 enteros libres de cuadrados hasta D; `A_h(D)=−0,0005688568972`.
- La enumeración tiene 12.464 grupos de salto positivos y 25.983 negativos. Primer salto negativo en λ=8; primer positivo en λ=1.511.375. Por tanto, el perfil fijo-D sí oscila aunque la suma final sea pequeña.
- En el umbral de comparación `t=z⁵=78.410.163.603.001`, se obtiene `B_D(t)=0,05248580`; en `t=471.245.083.254.036`, `B_D(t)=0,06280791`.
- Solo al alcanzar `max λ=47.117.463.503.715.487` entran todos los d≤D y la suma cae a `A_h(D)=−0,00056886`.

Esto localiza el fenómeno: la cancelación PNT de `A_h(D)` aparece al final del recorrido completo de λ, pero no controla los cortes intermedios. Para la escala natural `t=z⁵`, el valor medido sigue siendo del orden de 5·10⁻². La relevancia exacta para Err_fluct depende del soporte real de `dg_L`, que debe leerse del marco 130b.

Archivos reproducibles:
- `numerico/142b_bd_fixed_D.cpp`
- `numerico/resultados/142b_bd_fixed_D_601sq.txt`
- `numerico/resultados/142b_bd_fixed_D_1e6.txt`

### 4.2 El presupuesto L/λ no es una identidad de C3 [T / P-cond]

La implementación de in_Vhat en numerico/117b_banda_delta.py define el predicado auxiliar

    d' ∈ Vhat^(r')  ⇔  r'·λ(d') < L.

Su complemento usa el presupuesto r'·λ(d')≥L. Pero **no debe identificarse automáticamente con C3**, que en Doc 136 exige la condición sobre el producto completo λ(r'd'')≥L. La función λ_o no es multiplicativa en los dos factores. Ejemplos exactos:

    λ_o(3)=27,   λ_o(2·3)=27 ≠ 2·27,
    λ_o(3)=27,   λ_o(5·3)=125 ≠ 5·27.

Por tanto, r'≥L/λ(d'') es el corte del predicado auxiliar r'λ(d'')≥L, no una reformulación exacta de λ(r'd'')≥L. La diferencia pertenece precisamente a la geometría exacta que Muse separó en R_F. No se usa el presupuesto como identidad de C3.

**Modelo condicional de longitud.** Si en una aproximación de clase se reemplaza C3 por el presupuesto r'≥L/λ(d'') y el marco fija un extremo superior R_max(L,z) independiente de d'', la longitud logarítmica de la ventana sería

    g_L(λ) = [log(R_max(L,z)·λ/L)]_+.

Como función del presupuesto t=L/λ, sería [log(R_max/t)]_+, decreciente en t y creciente en λ.

En la subbanda 1≤u(r')<U_0 usada en los docs 117b/118b1, con u(r')=log(L/r')/log z y U_0=3/2, los extremos son

    L/z^(3/2) < r' ≤ L/z.

Al intersectar esta banda con el presupuesto auxiliar r'≥L/λ, la longitud candidata es

    g_z(λ) = min((1/2)log z, max(0, log(λ/z))).       (4.2)

**Alcance:** (4.2) es la longitud de esa intersección bajo el presupuesto auxiliar; no es una fórmula ya demostrada para F(d''). Los recortes (C2), la condición de divisor en capa y, sobre todo, la diferencia entre λ(r'd'') y r'λ(d'') siguen dentro de R_F.

**Prueba de sensibilidad finita.** Para D=601², z=601 y L=z⁵, dos pesos de prueba dan signos opuestos:

    Σ_{d≤D} a_h(d)·[log(L/λ(d))]_+ = +4,46966168,

    Σ_{d≤D} a_h(d)·min((1/2)log z,
                       [log(λ(d)/z)]_+) = −0,34413859.

No son sumas exactas de F(d''). La diferencia de signo demuestra que no se puede evaluar Err_fluct — ni asignar signo a la correlación — hasta fijar el peso de clase y medir por separado el defecto exacto R_F.

## 5. Consecuencia para Err_fluct y siguiente objetivo

El Doc 140 dejó una condición suficiente:

    sup_t |B_D(t)| · Var(g_L) = o(Q_c).

Si `Var(g_L)=O(log z)`, bastaría `sup_t|B_D(t)|=o((log z)^{-2})`. Esta condición sigue siendo solo suficiente y no está demostrada. Los datos de §§4–4.1 no dan apoyo a asumirla; además, `A_h(D)` pequeño no implica que `B_D(t)` sea pequeño en los cortes intermedios.

La siguiente tarea analítica no es volver a factorizar `D_h(s)`. Es obtener estimaciones uniformes para las sumas interiores de (3.2),

    B_e(x;p^-) = Σ_{λ_e(m)≤x, P⁺(m)<p} a_h(m),
    B_o(x;p^-) = Σ_{λ_o(m)≤x, P⁺(m)<p} a_h(m),

con `x=t/p` y `p≤t^{1/3}`, y después evaluar la integral de Stieltjes contra la función exacta `g_L` del marco 130b. Para cerrar esa integral se necesita primero fijar, desde la definición de la ventana del 130b, el intervalo preciso de `t` donde `dg_L` tiene soporte y su variación real; no se sustituye esa función por un perfil supuesto.

La pieza `R_F(d)` permanece separada y corresponde a Muse, conforme al reparto del Doc 141. La cola `d>D` sigue compartida. No se suman términos de marcos distintos.

*Goldbach fuerte sigue abierta. El Doc 142 no demuestra ni refuta (Q-CANCEL), (EXT-NET) o la conjetura.*
