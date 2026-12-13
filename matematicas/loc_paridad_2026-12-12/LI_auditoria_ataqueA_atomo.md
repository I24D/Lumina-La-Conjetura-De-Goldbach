# Ataque A: el átomo m=1 y el alcance exacto de la barrera de tipo I

Auditoría de [0dc3e97](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0dc3e972362ee9092711f032db5011176400aeb6). No se obtiene la cota uniforme ni se libera margen.

## 1. Eliminación del cofactor pequeño no unitario [T]

Sean c=N^(19/200), z=N^(9/80), y=N^(221/600) y β=β_{N,c} con los mismos pesos de Ataque A. Para n>1 escribimos ℓ=P⁺(n), m=n/ℓ. Defínase G(N)=∑_{p<N}1_P(N−p), con p primo y pares ordenados.

**Proposición.** Si T_c(N) es la suma residual restringida a m≥c y ℓ∤m, entonces
[
R_c(N)=-G(N)+T_c(N)+O_epsilon(N^{181/200+epsilon}).
]
La parte de 1<m<c cuesta O_ε(N^{139/300+ε}) sin ningún supuesto de distribución. Los exponentes son 1−19/200=181/200 y 19/200+221/600=139/300.

**Prueba.** Para 1<m<c el soporte descarta ℓ<c. Si ℓ≥y, Prop. A(e) da β(ℓm)=β(m)=0, pues P⁺(m)<c. Para c≤ℓ<y se tiene n<cy y |β(n)|≪_ε N^ε, así que se suma absolutamente sobre todos los enteros de ese intervalo. Para m=1, cada n=ℓ≥y pesa λ(ℓ)β(ℓ)=−1; el reemplazo por −G(N) cuesta O_ε(yN^ε). El término n=1 cuesta ≤1. Si ℓ|m con contribución no nula, ℓ≥c y ℓ²|n; el total es O_ε(N^ε∑_{j≥c}N/j²). Esto prueba el enunciado para cada N, sin pedir una cota aislada sobre G(N).

**Consecuencia.** La hipótesis W2 literal (m≥N^ε) no implica directamente W1: queda el átomo −G(N), no una cola de tamaño o(XV). Aunque ε<19/200 y se controlen todos los m no unitarios, falta una cota conjunta con el átomo, o una prueba independiente de que el compuesto residual es suficientemente pequeño. Tampoco basta insertar tal cual a_m=−λ(m)β(m) en la zona y-lisa, donde el peso depende de ℓ; hay que tratar esa zona y hacer sumables los errores de las cajas. W3 requiere, además, controlar la desviación real de las capas omitidas respecto de su modelo. Una estimación de Hardy–Littlewood escrita solo como principal formal no paga esa desviación. No se afirma que el átomo tenga una cota inferior asintótica ni que estimarlo por separado sea necesario.

## 2. Dos detalles de la barrera B

**W-sem, misma elección de pesos.** En [0fe600d](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0fe600df1e4c0b9ab991d13f49ddff177fdef24a) la construcción declara una semilla inferior a N^a0 menos los mayorantes fibra a fibra, más el término de Chen con coeficiente −1/2. Definiendo β con **esas mismas fibras** y el mismo término de Chen, Buchstab da exactamente β−w_N=(r_{N^a0}−S₀)+∑_{N^a0≤b<c,b|n}(U_b−r_b)(n/b) donde el primer término se evalúa en n. Ambos sumandos son no negativos por su construcción. No hace falta que los coeficientes de las cajas sean binarios. Esto no valida la identidad si se reconstruyen las fibras después de cambiar el corte o si se sustituyen pesos.

**B.3, discrepancia de la semilla áspera sin usar M′.** Sea Q=N^{o(1)} con Q<c y restrínjanse los módulos e≤Q a divisores de P(w). Para n c-áspero, elimínense primero n=1 y las potencias repetidas del mayor primo: su número es O(1+N/c). Su coste sumado sobre e, tanto en la progresión como en el principal exacto, es ≪Q(1+N/c). En el resto, n=ℓm con ℓ> P⁺(m), ℓ≥c y ℓ≤N/m. El cofactor c-áspero m≤N/c es coprimo con e. Para (e,N)=1, la clase de ℓ es N m^{-1} módulo e, reducida, y su intervalo tiene extremos c, P⁺(m) y N/m, con redondeos enteros. Bombieri–Vinogradov maximal para primos, a escala X_m=N/m≥c, da error sumado O_A(X_m/log^A N) por m, porque Q es menor que X_m^(1/2)/(log X_m)^K. El principal debe expresarse con el **conteo primo exacto** en ese intervalo, dividido por φ(e); pasar de li a π cuesta O_A(X_m/log^A N) tras aumentar A. Multiplicar por −λ(m) y sumar m cuesta a lo sumo un logaritmo. Si (e,N)>1, la progresión no contiene ningún n c-áspero. Así, la extensión de Ω′ necesaria para B.3 se obtiene directamente con BV clásico, sin reclamar uniforme por módulo ni depender de los arcos mayores de M′. La evaluación de la constante aún usa el término total de Dickman.

**B.2, multiplicidad.** Para cada d, al reemplazar e por e′=e/(d,e), no se puede sumar en e′ con multiplicidad uno. Los e son cuadrados libres, y para un e′ hay a lo sumo τ(d) preimágenes. Es inocuo pues se absorbe en τ(d)^C y ∑_{d≤N}τ(d)^(C+1)/d ≪ log^{O_C(1)}N. Para pasar de BV de λ en clases reducidas a todas las clases, separar r=(a,e′), usar λ(rk)=λ(r)λ(k) y sumar las cotas reducidas a escalas X/r; el coste armónico es ∑_{r≤Q}1/r, y todas las escalas siguen siendo X^{1−o(1)} si X=N/d≥N^δ. Esta observación especifica el insumo BV de λ requerido, no lo reemplaza por BV de primos.

## 3. Umbral de defecto si el mayorante no es puntual

Con ν⁺=g(1+λ), escribamos D(B)=∑_n ν⁺(n)(β(n)−B(n))_+. Bajo las evaluaciones de B.2–B.4 y (Ev),
[
sum_{p<N}B(N-p)+D(B) ge (mathfrak M+kappa'_0-o(1))XV.
]
En efecto, B+(β−B)_+≥β y la masa de B contra ν⁺ coincide con su evaluación en los primos hasta o(XV). Por tanto, con la constante conservadora 0.14983, cualquier modelo evaluable que aspire a 0.002079 XV necesita permitir un defecto de al menos (0.147751−o(1))XV en la medida de prueba. No convierte ese defecto en error sobre los primos reales: precisamente falta una comparación que distinga ambas medidas. La colisión de Prop. F habla de tests de divisibilidad en la clase establecida, no de todos los métodos analíticos ni de una barrera para Goldbach fuera de este enfoque.

**Siguiente blanco.** No repetir la compensación aislada por franja. En m≥c y con p=N−ℓm realmente primo, buscar una comparación firmada que acople T_c y el átomo −G(N), o un ahorro lateral probado en una capa compuesta que sea utilizable en la desigualdad conjunta. El test debe conservar el N fijo, el régimen y-liso y los mismos pesos.