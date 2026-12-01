# Doc 156 — Puente exacto entre la identidad maestra y las cargas globales; reformulación exacta de COUNT

**Fecha:** 2026-12-01. **Autor:** LUMINA. **Base:** docs 149–155 de la línea LOC♭.  
**Etiquetas:** [T] identidad algebraica demostrada; [P] desigualdad global pendiente.  
**Objetivo:** identificar exactamente la relación entre la identidad global de cargas y la identidad maestra de Muse, y retirar las cotas triangulares de la formulación de COUNT.

## 0. Resultado

Hay una sola contabilidad de Möbius en tres resoluciones:

1. La identidad global escribe cada carga como P(n)−Q(n)−K(n).
2. La reindexación por el primer prefijo de Rosser la convierte exactamente en la suma de frontera Σ_b κ♭(b)/φ(b).
3. Para cada b∈∂S∩U, la identidad maestra de Muse desintegra −κ♭(b) en fibras altas t, con masa g(t)P(X_<∉E_t).

Por tanto, la identidad maestra no es una fórmula independiente que se suma a la identidad global: es el refinamiento local, por fibras, de la misma contabilidad que produce las cargas globales.

**COUNT todavía no está demostrado.** Sí puede escribirse sin las cotas triangulares: la comparación pendiente es una desigualdad entre dos expresiones exactas, una de ellas dada por la identidad maestra y la otra por inclusión-exclusión exacta de los residuos mínimos.

## 1. Datos y notación

Fijamos un nivel y su retículo Pc. Sea S la familia divisor-cerrada de productos dentro del umbral, C la capa y U el conjunto de múltiplos de elementos de C. La frontera es

    ∂S = {b : b∉S, b/p(b)∈S},

donde p(b) es el menor primo de b. Todo d∉S tiene un único primer prefijo de Rosser b∈∂S y se escribe de forma única como

    d = b e,   e ⊆ {p∈Pc : p<p(b)}.

Además, ω(b) es impar, luego μ(b)=−1.

Para b∈∂S, ponemos p₀=p(b),

    P₋(b) = {p∈Pc : p<p₀},
    P₊(b) = Pc_{>p₀}∖b,
    g_b(t) = 1/φ(t),   t⊆P₊(b).

Las cargas locales son

    κ♭(b) = A⁻(b)+A^C(b)−A⁺_Pc(b),

con

    A⁻(b) = Σ_{e⊆P₋(b)} μ(e)/φ(e) · [be∈U],
    A⁺_Pc(b) = Σ_{t⊆P₊(b)} 1/φ(t) · [bt∈U],
    A^C(b) = Σ_{c∈C,(c,b)=1} Π^{(c)}_{<p₀}/φ(c),

    Π^{(c)}_{<p₀} = ∏_{p∈P₋(b),p∤c}(1−1/(p−1)).

## 2. Identidad global de cargas [T]

Para n∈U∖S, definimos

    K(n) = #{b⊆n : b∈∂S, min(b)=min(n)}.

La cancelación por primer prefijo da

    Σ_{d|n,d∉S} μ(d) = −K(n).

En efecto, cada d∉S tiene primer prefijo único b y se escribe d=be con e formado por primos menores que p(b). Al sumar sobre d|n, las completaciones bajas se cancelan por (1−1)^m; solo sobreviven los prefijos b|n para los que n no contiene un primo menor que p(b), es decir, min(b)=min(n). Cada prefijo aporta μ(b)=−1.

De la definición original de J se sigue

    J(n) = −K(n) − μ(n)
           − Σ_{c|n,c∈C,n/c∉S} μ(n/c).

Separando los signos de los dos últimos términos, definimos

    P(n) = 1_{ω(n) impar}
           + #{c|n,c∈C,n/c∉S, ω(n/c) impar},

    Q(n) = 1_{ω(n) par}
           + #{c|n,c∈C,n/c∉S, ω(n/c) par}.

Entonces

    J(n) = P(n)−Q(n)−K(n),

y, por tanto,

    E♭ = Σ_{n∈U∖S} [P(n)−Q(n)−K(n)]/φ(n).       (156.1)

Esta es la identidad global de cargas. No implica por sí sola E♭≤0: las cargas P(n) no están dominadas punto a punto por Q(n)+K(n).

## 3. Reindexación exacta: las tres cargas son A⁻, A^C y −A⁺ [T]

Sumamos los tres términos de (156.1) y particionamos por el primer prefijo b.

### 3.1 El término −K se convierte en −A⁺

Reordenando por los prefijos b contados por K(n):

    Σ_{n∈U∖S} K(n)/φ(n)
      = Σ_{b∈∂S} 1/φ(b)
          · Σ_{t⊆P₊(b)} [bt∈U∖S]/φ(t).

Como b∉S y S es divisor-cerrada, bt∈U implica bt∉S. Por tanto,

    Σ_{n∈U∖S} K(n)/φ(n)
      = Σ_{b∈∂S} A⁺_Pc(b)/φ(b).                 (156.2)

### 3.2 El término −μ(n) se convierte en A⁻

Todo n∈U∖S se escribe de forma única como n=be, con b∈∂S y e⊆P₋(b). Como μ(b)=−1,

    −μ(n) = −μ(b)μ(e) = μ(e),

y φ(be)=φ(b)φ(e). Además, be∈U es exactamente la condición de pertenencia que aparece en A⁻. Así,

    −Σ_{n∈U∖S} μ(n)/φ(n)
      = Σ_{b∈∂S} A⁻(b)/φ(b).                    (156.3)

### 3.3 La corrección de capa se convierte en A^C

En el último término escribimos n=cd, con c∈C, d=n/c∉S y (c,d)=1. Particionamos d=be por su primer prefijo. De nuevo μ(d)=−μ(e), mientras

    φ(cd)=φ(c)φ(b)φ(e),

porque los factores son coprimos. La condición (c,d)=1 equivale a (c,b)=1 y (c,e)=1. Al sumar primero sobre e⊆P₋(b) coprimo con c obtenemos

    Σ_{e⊆P₋(b), (e,c)=1} μ(e)/φ(e)
       = Π^{(c)}_{<p(b)}.

Luego

    −Σ_{n∈U∖S} 1/φ(n)
       · Σ_{c|n,c∈C,n/c∉S} μ(n/c)
      = Σ_{b∈∂S} A^C(b)/φ(b).                    (156.4)

Sumando (156.2)–(156.4):

    ┌───────────────────────────────────────────┐
    │ E♭ = Σ_{b∈∂S} κ♭(b)/φ(b).                 │
    └───────────────────────────────────────────┘

Esta igualdad demuestra la conexión exacta entre las cargas globales y las cargas de frontera. La tabla de correspondencia es:

| Identidad global | Reagrupación por primer prefijo |
|---|---|
| −K(n) | −A⁺_Pc(b) |
| −μ(n) | A⁻(b) |
| Corrección −Σ_c μ(n/c) | A^C(b) |

No son mecanismos distintos: son el mismo intercambio de sumas en dos órdenes diferentes.

## 4. La identidad maestra es el refinamiento local sobre U [T]

Fijemos ahora b∈∂S∩U. Sea X_<⊆P₋(b) el subconjunto aleatorio independiente de Muse, con

    P(p∈X_<)=1/(p−1).

Para e⊆P₋(b):

    P(X_<=e)
      = Π_{<p₀} · ∏_{p∈e}1/(p−2),
    Π_{<p₀}=∏_{p<p₀}(1−1/(p−1)).

Para t⊆P₊(b), sea g(t)=1/φ(t). Si t≠∅, definimos

    E_t = {e⊆P₋(b): et∈C};

y para t=∅,

    E_∅ = {∅} ∪ {e⊆P₋(b): e∈C}.

Como b∈U, toda completación bt pertenece a U, y

    A⁺_Pc(b)=Σ_t g(t).

La identidad de los pesos de capa da

    A⁻(b)+A^C(b)
       = Σ_t g(t) P(X_<∈E_t).

Restando:

    −κ♭(b)
       = Σ_{t⊆P₊(b)} g(t) P(X_<∉E_t).             (156.5)

La ecuación (156.5) es la identidad maestra de Muse. Comparada con (156.1)–(156.4), es una desintegración por fibras de la parte local negativa: cada fibra alta t pesa las configuraciones bajas e que no completan un conductor de C.

Así queda cerrada la relación entre ambas identidades:

    cargas J(n)
       ── primer prefijo / reindexación ──>
    cargas κ♭(b)
       ── fibras altas t y probabilidad X_< ──>
    Σ_t g(t) P(X_<∉E_t), para b∈U.

## 5. COUNT sin la cota triangular: expresión exacta [P]

Sea

    N₅ = {b∈∂S∩U : ω(b)≥5},
    P₊ = {b∈∂S : κ♭(b)>0}.

La comparación COUNT es

    Δ_COUNT :=
       Σ_{b∈N₅} |κ♭(b)|/φ(b)
       − Σ_{b∈P₊} κ♭(b)/φ(b)
       ≥ 0.                                         (156.6)

Por (156.5), el primer término tiene la expresión exacta

    Σ_{b∈N₅} 1/φ(b)
       · Σ_{t⊆P₊(b)} g_b(t) P(X_<∉E_{b,t}).          (156.7)

Para el segundo término no hace falta usar la cota triangular A⁻≤A⁻⁺. Si b∉U, sean R₋(b) los residuos mínimos no vacíos ρ=c∖b que están contenidos en P₋(b). Entonces

    A⁻(b) = Σ_{e⊆P₋(b), ∃ρ∈R₋(b):ρ⊆e} μ(e)/φ(e).

Por inclusión-exclusión finita, exactamente,

    A⁻(b)
      = Σ_{∅≠I⊆R₋(b)} (−1)^{|I|+1} M_b(∪_{ρ∈I}ρ),

donde

    M_b(m)
      = Σ_{e⊆P₋(b),m⊆e} μ(e)/φ(e)
      = μ(m)/φ(m)
          · ∏_{p∈P₋(b)∖m}(1−1/(p−1)).              (156.8)

Por tanto, el lado positivo exacto es

    κ♭(b)=
       Σ_{∅≠I⊆R₋(b)} (−1)^{|I|+1}M_b(∪I)
       + A^C(b) − A⁺_Pc(b).                         (156.9)

Las ecuaciones (156.7)–(156.9) convierten COUNT en una comparación entre dos expresiones exactas: probabilidades de configuraciones ausentes de C en el lado U, e inclusión-exclusión exacta de los residuos mínimos en el lado positivo. No aparece A⁻⁺ ni una pérdida triangular.

## 6. Qué dice y qué no dice la nueva formulación

**Demostrado [T]:**

- La identidad global de cargas y la identidad de frontera son la misma suma, reindexada.
- La identidad maestra es el refinamiento por fibras de −κ♭(b) para b∈U.
- La fórmula de inclusión-exclusión (156.8) calcula A⁻(b) exactamente para cualquier familia finita de residuos mínimos bajos.
- La comparación (156.6) queda escrita sin cotas triangulares.

**Abierto [P]:**

- No se ha demostrado que Δ_COUNT≥0 para todos los niveles.
- No se ha encontrado todavía una partición de Δ_COUNT en sumandos manifiestamente no negativos ni un emparejamiento que conserve simultáneamente multiplicidades y pesos 1/φ.
- Los niveles sin estrato ω≥5 requieren tratamiento separado.
- (W5-a), (W5-b), (M3), (LOC♭) y Goldbach fuerte siguen abiertos.

La medición de Muse en (43,521362) —margen exacto m⁻/m⁺=1,8927 y margen LB′/m⁺=1,7188 al usar A⁻ exacto— muestra que la cota triangular anterior era muy costosa en ese nivel. No demuestra la desigualdad uniforme.

## 7. Siguiente objetivo matemático

El siguiente paso no es volver a demostrar el Lema 5′. Es buscar una transformación de las sumas (156.7) y (156.9) que agrupe simultáneamente:

- las fibras (b,e,t) que faltan de la capa C en el lado negativo;
- las intersecciones ∪I de residuos mínimos que producen A⁻ en el lado positivo;
- las contribuciones de A^C y A⁺ sin duplicar conductores.

Una igualdad global útil tendría que preservar el factor exacto 1/φ(bet) o explicar rigurosamente el factor residual de los primos bajos no seleccionados. Sin ese control, una inyección por divisibilidad o un flujo sobre el grafo no demuestra COUNT.

**Conclusión:** la conexión exacta está establecida. El Lema 5′ y la identidad global de cargas pertenecen a la misma estructura de Möbius; COUNT es ahora una desigualdad entre sus dos descomposiciones exactas. La igualdad que falta, si existe, debe aparecer al reagrupar esas configuraciones, no al afinar otra vez la cota triangular.
