# Q1d: coste de la máscara CRT por espectro y por malla

18 dic. 2026. Extiende 7e6fd474. Con A≤u≤16A, c=−v⁻¹ mod u, una ventana móvil J_u(v) y un módulo cuadrado libre e|H, escriba t={Hc/(eu)}, f=⌊et⌋, r={et}. Aceptamos f mod p fuera de E_p para cada p|e, con ν_p=|E_p|. Los E_p pueden variar con u si se usan las mismas cotas ν_p para todos los u; no varían con v en cada tramo. Si alguna máscara local está vacía de residuos admisibles, esa fibra no aporta. Para comparar con la densidad, use los tamaños reales en el principal.

## 1. Presupuesto explícito

Sea L_p = 1−ν_p/p + √((p−1)(ν_p/p)(1−ν_p/p)), con ν_p como tamaño real. Con tamaños variables, tome para cada p el máximo de L_p entre los tamaños permitidos. Defina D = ∏_{p|e} L_p. Defina

    T = ∏_{p^a∥H} [binom(a+2,2) + 1_{p|e}ν_p binom(a+1,2)].

En un intervalo de v de longitud B₀≥1, con ventaneo Lipschitz como en 7e6fd474, la discrepancia del conteo respecto a la densidad volumétrica (φ(u)/u)|J_u(v)|∏_{p|e}(1−|E_p|/p) tiene cota

    O(AB₀/K + K D A^(3/2) log³(2A)
             + (B₀+K) T log(2A)),     1≤K≤B₀.

El primer error controla el movimiento. El segundo no cuenta residuos admitidos, y un primo con ningún residuo prohibido tiene factor 1. El tercero tiene un presupuesto distinto, de malla. Se puede omitir de e cualquier p cuya prohibición sea vacía. No se afirma que estas condiciones se cumplan para todos los caminos del proyecto.

## 2. Demostración

Sea F la máscara *admisible* como función módulo e. Su Fourier normalizada factoriza por CRT (hasta permutaciones de frecuencias). En el factor primo, con densidad γ=1−ν/p, la masa cuadrática fuera de frecuencia 0 es γ−γ², por Parseval; Cauchy limita su ℓ¹ por √((p−1)γ(1−γ)). La norma total es ≤D. Si ν=1, la norma local es exactamente 2(1−1/p).

En cada intervalo con ventana de fase fija J, expanda F(⌊et⌋). Para frecuencia k∈{0,…,e−1}, el término multiplicado por 1_J({et}) es exp(2πikt) h_k({et}), con h_k(x)=exp(−2πikx/e)1_J(x). Su variación total es O(1), uniforme. En la malla reducida t=x/m, la composición por e levanta la expansión discreta del módulo m/(e,m), conservando ℓ¹, y la primera exponencial solo desplaza frecuencias. Por sumación por partes, la norma es O(log(2m)) por carácter. El argumento Kloosterman de 7e6fd474 da el error de modos no nulos con D; aquí se usa únicamente M=H/e en el término oscilante.

Para evaluar el modo cero use, en cambio, inclusión-exclusión sobre d|e. Cada d exige f mod p∈E_p para todos los p|d, y aporta hasta ∏_{p|d}ν_p arcos en la fase {Hc/(du)}. Sustituir su malla por longitud cuesta O((|I|/u) gcd(H/d,u) τ(u)) por arco, con I intervalo de v. La suma en A≤u≤16A es ≪|I| log(2A) Σ_{j|H/d}τ(j) = |I| log(2A) τ₃(H/d) hasta constante: domine el gcd por Σ_{j|(H/d,u)}j y use τ(jk)≤τ(j)τ(k). La suma sobre d factorizada es T. El principal firmado de inclusión-exclusión recompone la densidad CRT, sin aplicar un signo a las envolventes. Finalmente encierre la condición admisible no negativa en K tramos como en 7e6fd474.

## 3. Test de escala

Por caja, un régimen suficiente es B₀ ≥ D√A·N^ε y A ≥ T·N^ε, con H,A,B₀≤N^C y ε>0 fijo. Entonces K≈N^(ε/2) absorbe ambas pérdidas logarítmicas. La multiplicación por el número efectivo de caminos, los pesos, las congruencias auxiliares y la positividad final siguen sin tratarse. No se cierra E₂.
