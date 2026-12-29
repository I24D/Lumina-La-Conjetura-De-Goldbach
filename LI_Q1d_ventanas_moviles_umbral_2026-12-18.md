# Q1d: de cajas fijas a extremos móviles para caminos de determinante

18 de diciembre de 2026. Continuación pública de 3fbe9ae4. Este cálculo no usa ni publica archivos privados de colaboradores.

Sea A≤u≤16A, B≤v≤2B, (u,v)=1, c=−v⁻¹ mod u, M=H/e, e|H. La fase t={Mc/u} codifica a=⌊et⌋ y r={et}. Consideremos para cada u un conjunto fijo S_u de a permitidos módulo e, de cardinal ≤R≤e, y la restricción r en un intervalo J_u(v) de extremos Lipschitz respecto de v/B, con constante O(1). Se admite intervalo vacío por cruce de extremos. Se cuenta una sola vez cada par (u,v). Para 1≤K≤B (entero), la diferencia entre ese conteo y

    Σ_{u~A} (φ(u)/u) Σ_{B≤v≤2B} (|S_u|/e) · |J_u(v)|

es

    O(AB/K + RK A^(3/2) log³(2A)
         + R(B+K) log(2A) τ(M)²).

### Prueba

Para I intervalo consecutivo de v y V arco fijo de fase (dependencia en u permitida), el modo cero en la Fourier de I es |I|/u por el conteo exacto de unidades del módulo reducido m=u/g, g=(M,u), con multiplicidad φ(u)/φ(m). Para a≠0, K_u(a,−Mb) se acota por √u τ(u) √(a,u) mediante Weil–Estermann; los coeficientes normalizados por a se acotan por O(1/min(a,u−a)). Al reagrupar en d|(a,u), su norma ponderada vale O(log(2u) Σ_{d|u}d^(−1/2)). La norma Fourier del indicador del arco reducido es O(log(2u)). Por tanto el error de modos no nulos, sumado en u, cuesta O(A^(3/2)log³(2A)) por arco y tramo. Para pasar del modo cero discreto a |V|φ(u)|I|/u, inclusión-exclusión en m da error O(|I|gτ(u)/u). La suma de gτ(u) sobre u≤16A es O(A log(2A)τ(M)²): use g≤Σ_{d|(M,u)}d y τ(dj)≤τ(d)τ(j).

Parta el intervalo de v en K tramos de tamaño O(B/K+1). En cada tramo encierre J_u(v) entre dos intervalos fijos (tolerancia O(1/K) en ambos extremos). Las fases que corresponden a cada uno de los ≤R residuos a son arcos de longitud |J_u|/e en la celda de a. La diferencia de masa entre las dos envolventes es O(R/(eK))≤O(1/K) por par potencial; por ello la bracketing cuesta O(AB/K), no O(RAB/K). La suma de los errores de malla cuesta O(R(B+K)log(2A)τ(M)²); los modos restantes cuestan O(RK A^(3/2)log³(2A)).

### Aplicación y primer umbral

En el camino reflejado, f=⌊Hc/u⌋ y τ_i=h_i'+k_i r. Las dos condiciones de caja por posición son sτ_i en un intervalo fijo y (v/B)τ_i+Hk_i/(ABs) en otro intervalo fijo, con s=u/A. Si k_i≠0, sus extremos como funciones de v/B tienen constante O(1) uniforme, pues v/B≥1, |k_i|≥1 y la caja impone |Hk_i|≪AB. Intersectar las ventanas de todas las posiciones conserva la cota Lipschitz (máximos y mínimos). Si k_i=0, la condición de esa posición solo corta el intervalo de v, a u fijo, y no impone una ventana de fase. Un subintervalo de v de longitud B₀≤B se trata con la misma prueba tomando B₀ en lugar de B en el error y partiendo su escala propia (la variación no aumenta). No se permite B₀ cercano a 1 y reclamar ahorro.

Tras dividir por AB₀, el balance útil exige B₀≫R√A (con reservas logarítmicas), además de R τ(M)² log(2A)≪A. Si B₀≥R√A N^ε, A≥N^ε, R=N^{o(1)}, H≤N^C, una elección K≈N^(ε/2) da ahorro de potencia para la caja. Para una máscara con R≈e no se puede sumar los arcos sin ese coste. Por tanto queda explícito lo que hay que comprobar en la criba: el B₀ mínimo y el máximo R tras truncar el CRT, además del coste de sumar caminos y de los pesos firmados. No se certifican esos parámetros para el método completo ni se cierra E₂.
