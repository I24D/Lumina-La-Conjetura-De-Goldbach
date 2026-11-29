# Doc 140 — Factorización de Dirichlet: las sumas parciales A y A_h tienen cancelación PNT

**Fecha:** 2026-11-29.  
**Base:** Docs 136, 138 y 139; rama nueva lumina/errfluct-dirichlet, creada desde main en el commit de Doc 139 (ab44c2681025be6b43f7356c66180b2ddc005443).  
**Objeto:** revisar las hipótesis COLA y COLA ponderada mediante una factorización de Dirichlet directa; precisar qué queda realmente dentro de Err_fluct.  
**Naturaleza:** teorema condicional únicamente a la región clásica libre de ceros de ζ (equivalente al PNT con error clásico); cálculo reproducible auxiliar hasta 10^6. No es un resultado sobre Goldbach.

## 0. Resultado principal

Hay una ruta analítica que no se usa en los Docs 136/138: factorizar las series de Dirichlet de

    a(n)   = μ(n)/φ(n),
    a_h(n) = μ(n)h(n)/φ(n),

por 1/ζ(1+s). El factor restante tiene coeficientes absolutamente sumables con un momento n^θ, para todo 0<θ<1. La convolución con μ(n)/n y el PNT dan

    A(x)   := Σ_{n≤x} a(n)   ≪ exp(−c√log x),
    A_h(x) := Σ_{n≤x} a_h(n) ≪ exp(−c√log x).

En particular,

    A(x)   = o((log x)^(−2)),
    A_h(x) = o((log x)^(−1)).

**Consecuencia:** las hipótesis (COLA) del Doc 136 §2 y (COLA ponderada) del Doc 138 §2, tal como están escritas, son falsas: las colas no son pequeñas a esos órdenes; cancelan precisamente el término principal de los productos de Euler truncados. Por ello, ni la ley negativa de A ni la ley positiva de A_h se deducen de esas hipótesis. El producto de Euler sí tiene las constantes calculadas por Muse; lo que falla es identificar la diferencia de productos con la suma parcial por tamaño.

La consecuencia operativa más importante para Doc 139: el término constante K∞·ℓ̄·A_h(D) es o(Q_c) para D=z², ℓ̄=O(log z) y Q_c≍1/log z. El agregado entre fibras, si no es pequeño, debe vivir en la correlación de λ(d″), en el residuo geométrico de las fibras o en la cola d″>D, no en el promedio constante ℓ̄·A_h(D).

## 1. Series de Dirichlet y factores locales

Se consideran funciones multiplicativas, nulas fuera de los enteros libres de cuadrados:

    a(n)   = μ(n)/φ(n),
    a_h(n) = μ(n)h(n)/φ(n),
    h(n)   = Π_{p|n} (1 + 1/(p(p−1)))^(−1).

En un primo,

    a(p)   = −1/(p−1),
    a_h(p) = −p/(p²−p+1).

Para Re(s)>0, sus series son los productos absolutamente convergentes

    D_0(s) = Σ a(n)n^(−s)
           = Π_p (1 − p^(−s)/(p−1)),

    D_h(s) = Σ a_h(n)n^(−s)
           = Π_p (1 − [p/(p²−p+1)]p^(−s)).

Factorizamos

    D_j(s) = H_j(s)/ζ(1+s),   j∈{0,h},

donde los factores locales de H_j=ζ(1+s)D_j son los siguientes.

### 1.1 Caso sin peso

Usando

    1/p − 1/(p−1) = −1/[p(p−1)],

se obtiene la identidad local exacta

    H_{0,p}(s)
      = (1 − p^(−s)/(p−1))/(1 − p^(−1−s))
      = 1 − p^(−s)/[p(p−1)(1 − p^(−1−s))]
      = 1 − Σ_{k≥1} [1/(p^k(p−1))]p^(−ks).

Esto incluye p=2; no se omite el factor de paridad.

### 1.2 Caso ponderado

Con

    1/p − p/(p²−p+1)
      = −(p−1)/[p(p²−p+1)],

se obtiene

    H_{h,p}(s)
      = (1 − [p/(p²−p+1)]p^(−s))/(1 − p^(−1−s))
      = 1 − (p−1)p^(−s)/[p(p²−p+1)(1 − p^(−1−s))]
      = 1 − Σ_{k≥1} [(p−1)/(p^k(p²−p+1))]p^(−ks).

Para p=2, el primer coeficiente local es −1/6 en 2^(−s), no cero. Esto es compatible con h(2)=2/3: la paridad se ha tratado dentro del factor local completo, sin imponer una falsa cancelación par-impar.

### 1.3 Especialización en s=0: el cero de p=2

**Precisión añadida tras el contraste independiente del Doc 141.** Los dos cocientes locales no tienen el mismo valor en s=0.

Para D_0, si p≥3,

    H_{0,p}(0)
      = (1 − 1/(p−1))/(1 − 1/p)
      = p(p−2)/(p−1)^2
      = 1 − 1/(p−1)^2.

Pero para p=2,

    H_{0,2}(s) = (1 − 2^(−s))/(1 − 2^(−1−s))
    H_{0,2}(0) = 0,
    H'_{0,2}(0) = 2 log 2.

Por tanto,

    **H_0(0)=0,**
    **H'_0(0)=2 log 2 · K_2,**
    K_2 = Π_{p≥3}(1 − 1/(p−1)^2).

La constante K_2 NO es H_0(0): aparece en la derivada, porque el factor local de p=2 tiene un cero simple.

Para D_h, en cambio, el cociente local en s=0 es

    H_{h,p}(0)
      = (1 − p/(p²−p+1))/(1 − 1/p)
      = p(p−1)/(p²−p+1)
      = h(p)

para todo primo, incluido p=2. Así,

    **H_h(0)=Π_p h(p)=(2/3)K_h,**
    K_h = Π_{p≥3}(1 − 1/(p²−p+1)).

De aquí se recuperan las constantes de las diferencias de colas:

    C_A = e^(−γ) H'_0(0)
        = 2e^(−γ)K_2 log 2,
    C_h = e^(−γ) H_h(0)
        = 2e^(−γ)K_h/3.

Además, 1/ζ(1+s) tiene un cero simple en s=0. Por ello D_0(s)=H_0(s)/ζ(1+s) tiene un cero de orden dos, mientras D_h(s) tiene un cero de orden uno. Esta observación explica la diferencia local de órdenes, pero **no sustituye** la demostración de §3: el decaimiento de las sumas parciales sigue procediendo de la convolución con μ(n)/n y del PNT.

## 2. Absoluta convergencia de los coeficientes de H

Escribamos

    H_j(s) = Σ_{d≥1} b_j(d)d^(−s).

Fijemos 0<θ<1. En el caso sin peso, la norma local de los coeficientes no constantes satisface

    Σ_{k≥1} [p^(kθ)/(p^k(p−1))]
      = p^(−(1−θ))/[(p−1)(1 − p^(−(1−θ)))]
      ≪_θ p^(−2+θ).

En el caso ponderado,

    Σ_{k≥1} [(p−1)p^(kθ)/(p^k(p²−p+1))]
      = (p−1)p^(−(1−θ))/
        [(p²−p+1)(1 − p^(−(1−θ)))]
      ≪_θ p^(−2+θ).

Como Σ_p p^(−2+θ)<∞ para θ<1, los productos de normas locales convergen. Por multiplicatividad de los coeficientes de H_j,

    **Σ_{d≥1}|b_j(d)|d^θ < ∞,  j∈{0,h}, 0<θ<1.**   (2.1)

Esta afirmación incluye el factor local p=2, cuya norma es finita para todo θ<1.

## 3. Convolución con μ(n)/n y cancelación PNT

De

    1/ζ(1+s) = Σ_{m≥1} μ(m)m^(−1−s)

y D_j=H_j/ζ(1+s), la identidad de coeficientes es

    a_j(n) = Σ_{dm=n} b_j(d) μ(m)/m,

donde a_0=a y a_h=μh/φ. Por tanto, para todo x≥1,

    A_j(x) = Σ_{d≤x} b_j(d) M_1(x/d),
    M_1(u) := Σ_{m≤u} μ(m)/m.                         (3.1)

La región clásica libre de ceros de ζ da

    M(u) := Σ_{m≤u} μ(m) ≪ u exp(−c√log u).

Por sumación parcial, usando además Σ_{m≥1}μ(m)/m=0 (convergencia ordinaria derivada del mismo PNT),

    M_1(u) = −Σ_{m>u} μ(m)/m
           ≪ exp(−c₁√log u).                          (3.2)

Sustituyendo (3.2) en (3.1), separamos d≤√x y d>√x.

- Si d≤√x, entonces x/d≥√x, y

      Σ_{d≤√x}|b_j(d)M_1(x/d)|
        ≪ exp(−c₂√log x) Σ_d|b_j(d)|
        ≪ exp(−c₂√log x).

- Si d>√x, usamos M_1(u)=O(1) y (2.1):

      Σ_{d>√x}|b_j(d)M_1(x/d)|
        ≪ Σ_{d>√x}|b_j(d)|
        ≤ x^(−θ/2) Σ_d|b_j(d)|d^θ
        ≪_θ x^(−θ/2).

El segundo término decae más rápido que exp(−c₃√log x). Concluimos:

    **A(x)   ≪ exp(−c₀√log x),**
    **A_h(x) ≪ exp(−c₀√log x).**                       (3.3)

Se puede reducir c₀>0 para usar la misma constante en ambas. No se ha usado RH; solo el PNT con su región clásica libre de ceros y la factorización absolutamente convergente de H_j.

## 4. Las hipótesis COLA y COLA ponderada quedan refutadas

Esta sección conecta (3.3) con las colas definidas en Docs 136/138.

### 4.1 Cola sin peso

Sea

    Π_0(x) = Π_{3≤p≤x}(1 − 1/(p−1)),
    Tail_0(x) = Σ_{m>x, m impar, p|m⇒p≤x} a(m).

La identidad exacta del Doc 136 es

    A_impar(x) = Π_0(x) − Tail_0(x),
    A(x) = A_impar(x) − A_impar(x/2).

Luego

    Tail_0(x) − Tail_0(x/2)
      = Π_0(x) − Π_0(x/2) − A(x).                     (4.1)

El producto tiene

    Π_0(x) ~ 2e^(−γ)K₂/log x,
    K₂ = Π_{p≥3}(1 − 1/(p−1)²) ≈ 0,66016186.

Por el PNT en el intervalo proporcional (x/2,x],

    Π_0(x)/Π_0(x/2)
      = Π_{x/2<p≤x}(1 − 1/(p−1))
      = 1 − log 2/log x + o(1/log x).

Así,

    Π_0(x) − Π_0(x/2)
      ~ −[2e^(−γ)K₂ log 2]/(log x)²
      = −0,51383574.../(log x)².

Pero (3.3) implica A(x)=o((log x)^(−2)). Por (4.1),

    **Tail_0(x) − Tail_0(x/2)
       ~ −0,51383574.../(log x)².**                  (4.2)

Esto contradice (COLA) del Doc 136, que postulaba que esa diferencia era o((log x)^(−2)). La constante C_A del producto era correcta; no era el término principal de la suma parcial A(x), porque la cola lo cancela.

### 4.2 Cola ponderada

Sea

    Π_h,odd(x) = Π_{3≤p≤x}(1 − p/(p²−p+1)),
    Tail_h(x) = Σ_{m>x, m impar, p|m⇒p≤x} a_h(m).

La identidad exacta, con el factor local correcto h(2)=2/3, es

    A_h(x)
      = Π_h,odd(x) − (2/3)Π_h,odd(x/2)
        − [Tail_h(x) − (2/3)Tail_h(x/2)].

Mertens da

    Π_h,odd(x) ~ 2e^(−γ)K_h/log x,
    K_h = Π_{p≥3}(1 − 1/(p²−p+1))
        = 0,7717652045695478... .

Por tanto,

    Π_h,odd(x) − (2/3)Π_h,odd(x/2)
      ~ [2e^(−γ)K_h/3]/log x
      = 0,28887659546.../log x.

Como (3.3) da A_h(x)=o(1/log x), necesariamente

    **Tail_h(x) − (2/3)Tail_h(x/2)
       ~ +0,28887659546.../log x.**                  (4.3)

Esto contradice (COLA ponderada) del Doc 138, que postulaba o(1/log x). La constante positiva 0,28888 es el principal de la DIFERENCIA DE PRODUCTOS truncados; la cola la cancela en la suma parcial por tamaño.

## 5. Consecuencia exacta para Err_fluct

Doc 136 aproxima la fibra por

    F(d) ≈ K_∞ h(d) ℓ(d),
    ℓ(d) = ℓ(L/λ(d)),

y separa una longitud típica ℓ̄. Para evitar esconder el error de la aproximación de clase (F1/F2), definimos el residuo **exacto**

    R_F(d) := F(d) − K_∞ h(d)ℓ(d).

Para cualquier D y cualquier ℓ̄, se tiene la identidad exacta

    Σ_d a(d)F(d)
      = K_∞ℓ̄ A_h(D)
        + K_∞Σ_{d≤D}a(d)h(d)(ℓ(d)−ℓ̄)
        + Σ_{d≤D}a(d)R_F(d)
        + Σ_{d>D}a(d)F(d).                            (5.1)

No se necesita (F1) ni (F2) para la identidad: si la forma de clase no está demostrada, todo su defecto está recogido en R_F.

Para D=z², ℓ̄=O(log z), (3.3) da

    K_∞ℓ̄ A_h(z²)
      ≪ log z · exp(−c√(2 log z))
      = o(1/log z)
      = o(Q_c),                                        (5.2)

bajo la escala Q_c≍1/log z del Doc 136.

**Conclusión:** el término de longitud media no aporta un término principal a escala Q_c. El agregado entre fibras a esa escala está enteramente en los tres términos restantes de (5.1): la correlación centrada con ℓ(d), el residuo geométrico R_F(d) y la cola d>D. La estimación anterior no demuestra que su suma sea pequeña; localiza con precisión dónde debe buscarse.

## 6. El objeto correcto: Mertens sesgado por λ

Como ℓ(d)=g_L(λ(d)) en el modelo de clase, definimos para D fijo

    B_D(t) := Σ_{d≤D, λ(d)≤t} a(d)h(d).

Sea T_D=max_{d≤D}λ(d). La sumación parcial finita en la variable λ da exactamente

    Σ_{d≤D}a(d)h(d)g_L(λ(d))
      = g_L(T_D)A_h(D) − ∫_{1^-}^{T_D}B_D(t) dg_L(t). (6.1)

La integral es una integral de Stieltjes finita sobre la función escalonada B_D; equivalentemente, (6.1) es una identidad de sumación por partes sobre los valores distintos de λ(d).

Por (3.3), el término de borde g_L(T_D)A_h(D) es o(Q_c) si g_L=O(log z). Por tanto, la pieza de clase queda reducida a

    **−K_∞∫ B_D(t) dg_L(t) + o(Q_c).**                 (6.2)

La cota ordinaria A_h(D)=B_D(T_D) no controla B_D(t) en los cortes intermedios. El objeto que falta no es otra suma de Möbius ordenada por tamaño d, sino la distribución signada de a(d)h(d) por niveles de λ(d). Una condición suficiente (no necesaria) para hacer (6.2) o(Q_c) es

    sup_t |B_D(t)| · Var(g_L) = o(Q_c).

Si Var(g_L)=O(log z), bastaría sup_t|B_D(t)|=o((log z)^(−2)). Esto es un objetivo explícito para un nuevo lema de Mertens sesgado por λ, no un resultado demostrado aquí.

En la fibra exacta también hay que estimar Σ_{d≤D}a(d)R_F(d) y Σ_{d>D}a(d)F(d). El lema de clase F1/F2 no elimina esos términos sin una cota uniforme con signo.

## 7. Contraste numérico auxiliar (no prueba)

El script numerico/140_dirichlet_factorizacion.py reproduce las constantes de Euler y calcula las sumas parciales directas hasta 10^6. Resultado float:

| x | A(x) | A_h(x) |
|---:|---:|---:|
| 10 | −0,1666667 | −0,0516796 |
| 100 | +0,0789208 | +0,0394365 |
| 1.000 | +0,0142334 | +0,0074862 |
| 10.000 | −0,0032328 | −0,0027229 |
| 100.000 | −0,0009328 | −0,0006829 |
| 1.000.000 | +0,0003074 | +0,0002552 |

Constantes:

    K₂ = 0,6601618605898382
    K_h = 0,7717652045695478
    2e^(−γ)K₂ log 2 = 0,5138357404887647
    2e^(−γ)K_h/3 = 0,2888765954616732.

Las sumas oscilan y son mucho menores que las leyes −C_A/log²x y +C_h/log x propuestas bajo COLA. La tabla es solo control finito; la conclusión asintótica viene de §§1–3.

## 8. Inventario revisado y siguiente trabajo

- Q-SMOOTH: [T] en el régimen precisado por Docs 139/130 §15.
- La constante C_Q y el coeficiente 0,45162: se mantienen en el régimen de q fijo; la integración exterior creciente sigue pendiente.
- COLA y COLA ponderada: **refutadas** por la factorización de Dirichlet + PNT; las colas contienen el término que cancelan.
- Las leyes A(x)~−C_A/log²x y A_h(x)~+C_h/log x: **no válidas** para las sumas parciales por tamaño definidas en Doc 136/138.
- El término medio K_∞ℓ̄A_h(D): o(Q_c) para D=z² y ℓ̄=O(log z).
- El signo de Σ_d a(d)F(d): sigue abierto. La contribución dominante posible está en la correlación de λ(d), el residuo geométrico de las fibras y la cola.
- Err_fluct debe redefinirse mediante la identidad exacta (5.1); no basta con el término centrado de ℓ si R_F no está controlado.
- La contabilidad permanece exclusivamente en el marco d″. Q-MAIN no se suma como término independiente.

**Siguiente objetivo matemático:** obtener una cota o una ley para B_D(t)=Σ_{d≤D, λ(d)≤t} μ(d)h(d)/φ(d), y por separado estimar el residuo exacto R_F(d) y la cola d>D. Esto ataca directamente Err_fluct sin reintroducir las hipótesis COLA ya refutadas.

*Goldbach fuerte sigue abierta.*


### 6.1 Soporte de B_D(t) a partir de la definición operativa de λ

La implementación de λ en el generador 129a toma, para d=p₁⋯p_k con p₁>⋯>p_k,

    λ(d) = max(d, max_{1≤j≤k, j impar} p_j²·p₁⋯p_j).

Por tanto, λ(d)≥d y, si k≥1, λ(d)≥p₁³. En consecuencia,

    λ(d)≤t  ⇒  d≤t  y  P⁺(d)≤t^(1/3).

Más exactamente, B_D(t) es la suma de a_h(d) sobre los d≤min(D,t) libres de cuadrados cuyos primos ordenados cumplen TODAS las restricciones de prefijo

    p_j²·p₁⋯p_j ≤ t   para cada j impar ≤ ω(d).

Así, B_D(t) es una suma de Möbius ponderada sobre una región de enteros t^(1/3)-suaves con restricciones adicionales de prefijo. El producto de Euler completo sobre p≤t^(1/3) solo describe la suma sin corte de tamaño ni restricciones de prefijo; no puede sustituirse por B_D(t). Esta es la versión concreta del problema de Mertens sesgado por λ.

