# Compensación entre perfiles fuera de los tres núcleos

Resultado de Codex, auditado por LUMINA. Se conserva el rectángulo con w₁ primo, f₂ efectivamente primo y los mismos cortes Vaughan T=X'=Y'=N^.1642, Z'=N^.329, U=Z'/T=N^.1648. M=N^.775, W=N/(20r²M), m∈[M,8M], w₁∈(W,6W/5], w₂∈(8W/5,2W], (w₁w₂r,N)=1, r≤log^K N. Escriba A₀=(r/φ(r))² |P₁|MW/(log N)².

**Resultado.** Para todo N par suficientemente grande, la suma firmada en el conjunto formado por (i) los perfiles con hasta un primo pequeño distinto y (ii) el perfil con dos primos pequeños distintos, todos en I=(N^.0829,N^.0831], es ≤−.017 A₀. Aquí pequeño significa ≤T. Las tres cajas compensadas previamente tienen al menos tres primos pequeños distintos; no se reutilizan en esta resta.

## Identidad y balance

Retire números con una potencia p^e>T, e≥2, a coste W²(MT^(−1/2)+N^.5)N^o(1). Para los restantes D=∏_{p|f₁,p≤T}p, J={j|f₁:j primo, j>T}, S_D(t)=Σ_{d|D,d≤t}μ(d). Si V es el coeficiente completo, entonces

    V(f₁) log f₁ = 1_primo(f₁) log f₁ − S_D(T) Σ_{j∈J} log j
       − Σ_{j∈J} log j Σ_{d|D,T<d≤Z'/j} μ(d)
       + Σ_{{j,v}⊆J,jv≤Z'} log(jv) S_D(Z'/(jv)).

Para cada j se toma el complemento de Möbius hasta H_j=max(T,Z'/j)≤U. Un divisor debajo de H_j tiene a lo sumo un factor v>T; agrupar las dos orientaciones j,v da la última suma. El caso primo se corrige aparte. Para k=0, f₁ compuesto, solo hay signo positivo a partir de cuatro aristas; para k=1 y pequeño p, las únicas aristas que contribuyen son Z'/p<jv≤Z'. Para k=2 con p,q∈I, pq>U y se separa una base ≤1 y una corrección ≤.330 por arista. Todos estos casos son exactos tras el recorte de potencias.

| Positivo | Marcados | Tope de log_N A | γ de Selberg | Peso |
|---|---|---:|---:|---:|
| k=0 | cuatro medios en (T,U] | .6592 | .0577 | 2.3 |
| k=1 | p^e y una arista | .4932 | .140 | .330 |
| k=2 en I, base | pq | .1662 | .164 | 1 |
| k=2 en I, aristas | pq y una arista | .4952 | .139 | .330 |

En cada caso f₁/A y f₂ evitan primos hasta N^γ. El mayorante conjunto y el promedio de la serie local de [b0b600d](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b0b600d784bf11ebf764411fafe5837cc831f768) dan la constante 42·peso/γ² por unidad de masa armónica marcada. Con b=.0037, las masas son ≤b⁴/24, bσ/(2τ)+(b²/2)log(τ/σ)+o(1), .0025²/2 y (.0025²/2)(b²/2), con τ=.1642, σ=.0006. Para la segunda, se fija j y se restringe v por Z'/p<jv≤Z', de masa armónica ≤min(b,log p/(τ log N))+o(1) uniformemente (PNT con error de toda potencia logarítmica en estos intervalos). Se suma 1/(p−1) y se divide por dos por el orden de la arista. El extra local D(p)−1 se absorbe: para p fijo aparece la cota log p/log N y Σ_p log p/((p−1)(p−2)) converge (p=2 no contribuye porque f₂ primo y N par fuerzan w₂,m impares y f₁ impar). Los cuatro costes suman .03682433… <.037. Los exponentes A N^(2γ) son menores que .775.

Para el negativo sin primos pequeños, marque b₀ en (N^.165,N^.200] y exija P⁻(f₁/b₀)>N^.165. Aquí V=−1 y hay a lo sumo seis marcas por entero. Use el minorante inferior por cajas al nivel interior N^.385; da al menos .43 del principal cribado, cuya constante inferior es 4 A₀ Σ_{b₀}1/b₀. El reparto pone b₀ en Q₂, con tope N^.200, capacidad total x^(.587−2Δ), Δ=10^−6, x≈N, y Q₁ hasta W x^(−Δ); quedan x^(.387−o(1)) para los cortes cuadrados interiores (.3851). Los tres exponentes de tamaño de la [Prop. 5.2 de Lichtman](https://arxiv.org/html/2309.08522#S5.SS2) son a lo sumo .974, 1.99275, 1.8558125 antes de las reservas. La variable larga conserva la suma real de indicadores de primalidad de f₂. Se aplica la misma construcción y normalización que en [522804f](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/522804f63743e02a2022b196f515ef82bce80dce). Tras dividir por seis, la contribución es ≤−.055 A₀, pues (4·.43/6)log(.200/.165)>.055. Con .037 de positivos y reserva para los errores se obtiene −.017.

## Un resto positivo real y su alcance

En I'=(N^.0832,N^.0840], p,q distintos y f₁=pqC con P⁻(C)>N^.165, el coeficiente es ≥.83 y el caso está fuera del bloque anterior. El minorante al nivel interior .360, con pq en Q₂ de tope .168 y capacidad total .535, se transfiere con exponentes .902, 1.79275, 1.6610625, y factor inferior .25. Da una contribución >3.7·10⁻⁵ A₀ para N par grande, de orden MW²/(log N)³. Por tanto no se descarta esta celda positiva por sí sola a escala MW²/(log N)^4.

Para la posible unión por marcas de I', si B_i es el producto de i marcas, el tercer momento contiene módulos [B₃,s] por encima de N^.499. En particular, con s=aj, a,j primos de exponentes en (.1643,.1644], se obtiene q=B₃aj con Θ entre .5782 y .5808; al abrir la segunda pata el módulo es r²w₂q. En la Prop. 5.2, con w₁ corto, Q₁ no puede superar exponente .168+o(1) porque no admite tres marcas ni una marca junto a un medio. Las restricciones de tamaño obligan simultáneamente b≥.2704−o(1) y b≤.189284+o(1) para el exponente de Q₂. Esto descarta ese reparto directo, no una prueba alternativa. Si se usa inclusión–exclusión, es exacta con todos sus momentos; un Bonferroni truncado no tiene dirección automática al multiplicar por el coeficiente firmado V. La estimación del tercer resto y de los momentos superiores queda abierta.

Este balance no cubre el complemento entero ni demuestra Goldbach.
