# Doc 158 — A⁻ y la identidad maestra comparten exactamente los mismos átomos de probabilidad

**Fecha:** 2026-12-01. **Autor:** LUMINA. **Línea:** LOC♭ / COUNT.  
**Etiquetas:** [T] identidades algebraicas; [M] verificación exacta finita; [P] COUNT uniforme pendiente.

## 0. Resultado central

La conexión entre la identidad de cargas y la identidad maestra es aún más precisa que la reindexación del doc 156:

**La suma alternante A⁻ de cada frontera positiva es una combinación lineal entera de los mismos átomos probabilísticos P(X_<=e) que aparecen en la identidad maestra de Muse.**

La igualdad clave es

    M_b(m) := Σ_{m⊆e⊆P₋(b)} μ(e)/φ(e)
             = (−1)^ω(m) P(X_<=m).                 (158.1)

Por inclusión-exclusión, para b∉U:

    A⁻(b) = Σ_{m≠∅} c_b(m) P(X_<=m),              (158.2)

con coeficientes enteros c_b(m), explícitos abajo.

En cambio, para b∈U, la identidad maestra es una suma de átomos ausentes:

    −κ♭(b) = Σ_{t⊆P₊(b)} g_b(t)
                 Σ_{e∉E_{b,t}} P(X_<=e).           (158.3)

Así, las cargas positivas y negativas no viven en espacios de medida distintos: ambas son combinaciones de los mismos átomos. COUNT puede atacarse como una comparación ponderada de esos átomos. **Todavía no se ha encontrado el emparejamiento o la cancelación global que demuestre COUNT para todo nivel.**

## 1. Los átomos de Muse

Fijemos b∈∂S, p₀=p(b), y

    P₋(b) = {p∈Pc : p<p₀},
    Π_b   = ∏_{p∈P₋(b)} (1−1/(p−1)).

Sea X_< el subconjunto aleatorio independiente de Muse, con P(p∈X_<)=1/(p−1). Para todo m⊆P₋(b),

    π_b(m) := P(X_<=m)
      = ∏_{p∈m}1/(p−1)
        · ∏_{p∈P₋(b)∖m}(p−2)/(p−1)
      = Π_b · ∏_{p∈m}1/(p−2).                     (158.4)

Estos son los átomos elementales de la identidad maestra.

## 2. La cola de Möbius es un átomo con signo [T]

Para m⊆P₋(b), definamos la cola de Möbius

    M_b(m) = Σ_{m⊆e⊆P₋(b)} μ(e)/φ(e).

Escribiendo e=m∪f y factorizando la suma sobre f:

    M_b(m)
      = μ(m)/φ(m)
        · ∏_{p∈P₋(b)∖m}(1−1/(p−1)).

Como μ(m)=(−1)^ω(m) y φ(m)=∏_{p∈m}(p−1), al comparar con (158.4) obtenemos

    ┌──────────────────────────────────────────┐
    │ M_b(m) = (−1)^ω(m) π_b(m).                │
    └──────────────────────────────────────────┘

No es una cota ni una aproximación. Es una identidad exacta para cada átomo m.

Esta es la conexión microscópica entre las cargas globales de Möbius y la medida probabilística de Muse: cada cola de la suma alternante es exactamente un átomo de X_<, con el signo de la paridad de m.

## 3. Atomización exacta de A⁻ [T]

Supongamos b∉U. Sean R₋(b) los residuos mínimos no vacíos

    ρ = c∖b ⊆ P₋(b),   c∈C,

minimales respecto de inclusión. Entonces

    be∈U  ⇔  existe ρ∈R₋(b) con ρ⊆e,

y

    A⁻(b)
      = Σ_{e⊆P₋(b), ∃ρ∈R₋(b):ρ⊆e} μ(e)/φ(e).

Aplicando inclusión-exclusión a la unión de los conos superiores:

    A⁻(b)
      = Σ_{∅≠I⊆R₋(b)}
           (−1)^{|I|+1} M_b(∪_{ρ∈I}ρ).

Por (158.1),

    A⁻(b)
      = Σ_{∅≠I⊆R₋(b)}
           (−1)^{|I|+1+ω(∪I)} π_b(∪I).             (158.5)

Agrupamos los términos que tienen la misma unión m. Definimos

    c_b(m) =
       (−1)^{ω(m)+1}
       Σ_{∅≠I⊆R₋(b), ∪_{ρ∈I}ρ=m} (−1)^{|I|}.

Entonces

    A⁻(b) = Σ_{m≠∅} c_b(m) π_b(m).                (158.6)

Los coeficientes c_b(m) son enteros. Pueden ser positivos, negativos o tener valor absoluto mayor que uno. No se debe reemplazar esta combinación por una suma de probabilidades sin signo.

Para b∈U, en cambio, todas las completaciones bajas pertenecen a U y

    A⁻(b)=Π_b=π_b(∅).

Así, también en el lado U, A⁻ es un átomo de la misma distribución, ahora el átomo vacío.

## 4. A^C también usa los mismos átomos [T]

Para cualquier b∈∂S, descompongamos cada c∈C coprimo con b en

    c=e t,   e⊆P₋(b),   t⊆P₊(b).

La identidad de los pesos de capa da

    Π^{(c)}_{<p₀}/φ(c) = π_b(e)/φ(t).

Por tanto,

    A^C(b)
      = Σ_{t⊆P₊(b)} 1/φ(t)
          · Σ_{e: et∈C, (et,b)=1} π_b(e).          (158.7)

Y

    A⁺_Pc(b)
      = Σ_{t⊆P₊(b)} 1/φ(t) · [bt∈U].               (158.8)

En consecuencia, toda la carga local puede escribirse en la misma base atómica:

    κ♭(b)
      = Σ_m c_b(m)π_b(m)
        + Σ_t g_b(t)Σ_{e∈E^C_{b,t}}π_b(e)
        − Σ_t g_b(t)[bt∈U],                       (158.9)

para b∉U, donde E^C_{b,t}={e:et∈C y (et,b)=1}. Para b∈U se sustituye la primera suma por π_b(∅).

## 5. La identidad maestra es la suma de átomos ausentes [T]

Para b∈U, Muse incorpora el átomo vacío al evento de la fibra t=∅:

    E_{b,∅} = {∅} ∪ {e: e∈C},
    E_{b,t} = {e: et∈C},  t≠∅,

con la condición de coprimalidad implícita en las partes de Pc disponibles. Como bt∈U para todo t,

    −κ♭(b)
      = Σ_t g_b(t) [1−P(X_<∈E_{b,t})]
      = Σ_t g_b(t) Σ_{e∉E_{b,t}} π_b(e).

Esta es exactamente la identidad maestra de Muse, ahora expresada como una suma de átomos de probabilidad.

La diferencia estructural queda clara:

- En b∈U, el lado negativo suma con coeficiente +1 todos los átomos e que faltan de cada fibra E_{b,t}.
- En b∉U, el término A⁻ es una combinación de átomos con coeficientes enteros c_b(m), generados por las uniones de residuos mínimos.
- A^C suma los átomos que sí completan elementos de C.
- A⁺ resta las fibras cuyo producto bt ya pertenece a U.

## 6. Peso global: el factor que no se puede perder

Al dividir por φ(b) y multiplicar por g_b(t)=1/φ(t), el peso de un átomo es

    π_b(e) g_b(t)/φ(b)
      = 1/φ(bet)
        · ∏_{p∈P₋(b)∖e}(p−2)/(p−1).              (158.10)

El factor final es la probabilidad de que X_< excluya todos los primos bajos que no están en e. Por tanto, una reagrupación por n=bet no puede sustituir este peso por 1/φ(n) sin justificar qué ocurre con ese producto residual.

Este es el punto técnico que conecta la atomización con la identidad global P−Q−K del doc 156. La suma global de cargas cuenta los mismos divisores con sus signos de Möbius; la atomización los expresa como átomos de X_<. Para convertir una en otra hay que conservar el factor de primos bajos omitidos y las multiplicidades c_b(m).

## 7. Verificación exacta en los positivos de los 46 niveles [M]

Se ejecutó numerico/158_verifica_aminus_atomizacion.py en el PC Lumina, reutilizando la maquinaria 149 y aritmética Fraction. En los 46 niveles distintos:

| Verificación | Generados | Chequeados | Resultado |
|---|---:|---:|---:|
| Fronteras con κ♭>0 | 306 | 306 | — |
| A⁻ por atomización (158.6) = A⁻ exacto | 306 | 306 | 0 discrepancias |
| A^C por átomos (158.7) = A^C exacto | 306 | 306 | 0 discrepancias |
| A⁺ por suma directa de fibras altas = A⁺ exacto | 306 | 306 | 0 discrepancias |
| Positivos con A⁺≠0 | — | 306 | **0** |

Estructura de las familias de residuos:

- Total de residuos mínimos contados sobre los 306 positivos: **5 037**.
- Máximo de residuos mínimos en un solo positivo: **91**.
- Máximo de máscaras de unión distintas por positivo: **13 452**; de ellas, hasta **11 026** tienen coeficiente no nulo.
- Entradas de coeficiente: **64 269 positivas**, **72 158 negativas** y **35 105 nulas**.
- Entradas con |c_b(m)|>1: **42 722**.
- Histograma de |c_b(m)|: 0: 35 105; 1: 93 705; 2: 28 937; 3: 9 379; 4: 3 323; 5: 919; 6: 159; 7: 5.
- Máximo |c_b(m)| observado: **7**, pero solo en cinco entradas. En el nivel crítico (43,521362), el máximo observado es **1**.
- Signo de A⁻ entre los 306 positivos: **279 positivos**, **1 negativo** y **26 nulos**.

El cálculo usa programación dinámica sobre máscaras de unión. No enumera las 2^{|R₋(b)|} subfamilias: actualiza directamente el coeficiente de cada unión distinta. Esto permitió verificar exactamente el caso con 91 residuos mínimos.

Ejemplos del nivel (43,521362):

| b | Residuos mínimos | A⁻ exacto | A⁻ atomizado | A^C | A⁺ |
|---:|---|---:|---:|---:|---:|
| 11339 | {143} | 1/192 | 1/192 | 1/3456 | 0 |
| 12673 | {187,143} | 9/1024 | 9/1024 | 1/3072 | 0 |
| 12121 | {143} | 1/192 | 1/192 | 23/48384 | 0 |
| 13547 | {187,143} | 9/1024 | 9/1024 | 43/86016 | 0 |
| 15283 | {143} | 1/192 | 1/192 | 5/9504 | 0 |

Runtime: 34,97 s. Python 3.14.10, NumPy 2.5.5. La copia ejecutada de numerico/149_maquinaria.py tiene SHA-256 C3448A16E1DB1254107354BB9083487DBF6F5E6A7559892FDAA555EE07712206. SHA-256 del driver ejecutado:

    31F0DBEF8688BD1C4C28B2B9D6D27B68DC503269BDA82B06D64DF8D65212B40B

La salida completa se conserva en numerico/158_resultado_atomizacion_aminus.txt.

## 8. Consecuencia para COUNT y siguiente ataque

La comparación COUNT ya puede formularse sobre una única base de átomos:

    lado negativo U5:
       Σ_{b∈N₅} 1/φ(b) · Σ_t g_b(t)
          · Σ_{e∉E_{b,t}} π_b(e),

    lado positivo:
       Σ_{b∈𝒫} 1/φ(b) ·
          [Σ_m c_b(m)π_b(m) + A^C(b) − A⁺_Pc(b)].

En los 306 positivos medidos, A⁺=0. Los coeficientes c_b(m) no son todos 1: alcanzan valor absoluto 7 y contienen signos de ambos tipos. Por eso una inyección simple entre átomos positivos y negativos no está justificada. Hace falta un emparejamiento ponderado que respete:

1. la multiplicidad entera c_b(m);
2. el factor 1/φ(bet) y el producto residual de (158.10);
3. las fibras E_{b,t} que representan los conductores de C;
4. las posibles colisiones de varias uniones de residuos en el mismo átomo m.

La hipótesis de investigación es que el mecanismo HALL-ADD2 puede ser una versión comprimida de este emparejamiento ponderado. Esto es [H], no [T]: los datos muestran coeficientes de multiplicidad hasta 7, así que todavía falta explicar por qué dos extensiones primas bastarían o demostrar que se requiere un radio mayor.

**Veredicto:** la conexión exacta entre cargas y probabilidad queda establecida a nivel de cada átomo. COUNT tiene ahora una formulación combinatoria más fina, pero su desigualdad uniforme sigue [P]. (W5-a), (W5-b), (M3), LOC♭ y Goldbach fuerte permanecen abiertos.
