# Doc 136 — Encaje de Q-MAIN con el término principal de Doc 134

**Fecha:** 2026-11-29.  
**Base documental:** Docs 134 y 135 (commit 05257e6d); derivación de la ventana alta desarrollada por LUMINA y aceptada por Muse como [T-L], pendiente de contraste línea a línea.  
**Naturaleza:** integración de la contribución de la ventana, extensión condicional a q creciente y contraste de escalas. No es una demostración de (EXT-NET) ni de Goldbach.

## 0. Notación para evitar colisiones

En Doc 134, x_p es el exponente del primo mayor del conductor r=qp. En Docs 133–135, q₁ es el primo mayor del complemento d′=q₁d″. Aquí se escribe:

- q: primo menor del conductor;
- p: primo mayor del conductor, ξ=log p/log z;
- y: primo de la fibra (el q₁ de Docs 133–135), t=log y/log z.

Se fija u=log L/log z→5/3 y M_full(z)→M_∞≈1,16182.

## 1. Integración de Q-MAIN para q fijo [T-L → integral]

La ventana alta es y³≥L, por lo que t≥u/3. Para q fijo y p=z^(ξ+o(1)), el presupuesto de la fibra es

    X = L/(q p y),       α = log X/log y = (u−ξ−t)/t + o(1).

La ley de fibras truncadas [T-L], válida para α en compactos de (1,2), da

    T_y(X)/T_full(y;qp) → e^γ/α.

La zona que aporta el término principal es

    u/3 ≤ t < (u−ξ)/2.

En t>(u−ξ)/2 se tiene α<1 y, para q fijo y ξ<5/9, X≥z^(2/3−ξ+o(1))→∞; la suma irrestricta A_{q,p}(X) es de orden menor por la estimación de la suma parcial usada en [T-L].

Además,

    T_full(y;qp)/Π(qp) ~ 1/t,

y la medida armónica de primos y es dt/t. Luego

    C_Q(ξ)
      = e^γ ∫_[u/3]^[(u−ξ)/2] dt/[t(u−ξ−t)]
      = e^γ/(u−ξ) · log((2u/3−ξ)/(u/3)).

Con u=5/3:

    C_Q(ξ) = e^γ/(5/3−ξ) · log(2−9ξ/5).

El intervalo de integración en t es acotado, [5/9,1]. Por tanto, **la suma sobre el primo interno y no produce por sí misma un factor log log**: ya queda integrada en C_Q(ξ).

## 2. Integral sobre el primo mayor p [T-L → cálculo]

La densidad de Mertens para p, con ξ=log p/log z, es dξ/ξ. Definimos

    J = ∫_[1/6]^[5/9] C_Q(ξ) dξ/ξ
      = 0,5246988059247369...

Por tanto,

    κ = J/M_∞ = 0,45162... .

Para q fijo, el aporte de Q-MAIN a ℬ_ext/Q_c es

    (1/(q−2)) · J/M_∞.

Para el conjunto q∈{5,7,11,13} de Doc 134:

    Σ_q 1/(q−2) = 364/495,
    aporte_Q, q fijo → (364/495)·J/M_∞ = 0,33210.

Para q=5 solamente, el valor es 0,15054.

Comparación: Doc 134 predice para toda la familia 𝒢 con esos cuatro q, bajo la ley conjeturada completa, 0,4587. Así, Q-MAIN representa aproximadamente el 72,4 % de esa predicción. Queda una diferencia de aproximadamente 0,1266 que debe proceder de las otras piezas de δ (fibras inferiores, E_Rem u otras contribuciones), si la ley completa se mantiene.

**No debe identificarse 0,3321 con el exceso 0,9775−0,4587≈0,5188.** Q-MAIN para los cuatro q fijos no reproduce ese exceso.

## 3. Perfil por rebanadas: predicción para Claude Code

Los valores siguientes son integrales de Q-MAIN, normalizadas por M_∞. La columna «cuatro q» multiplica además por 364/495. La columna «ley completa» reproduce la predicción de Doc 134 para δ/Π≈log((5/9)/ξ), también para los cuatro q.

| Rebanada ξ | Q-MAIN: coef. de log log z si q crece | Q-MAIN: cuatro q fijos | Ley completa Doc 134: cuatro q |
|---|---:|---:|---:|
| [1/6, 1/4] | 0,20758 | 0,15264 | 0,25695 |
| [1/4, 1/3] | 0,12499 | 0,09191 | 0,11920 |
| [1/3, 4/9] | 0,09097 | 0,06689 | 0,06682 |
| [4/9, 5/9] | 0,02808 | 0,02065 | 0,01576 |
| **Total** | **0,45162** | **0,33210** | **0,45873** |

Este perfil es un test directo: si Claude Code mide las rebanadas de x_p, debe separar la contribución de 𝒬_r de la contribución neta completa de δ. En particular, Q-MAIN predice relativamente más masa en la primera rebanada y menos en la segunda que la ley completa de Doc 134.

## 4. ¿Puede aparecer log log por q creciente? [P-cond]

No aparece al sumar y=q₁: esa suma ya produjo C_Q(ξ), una función acotada. Puede aparecer al sumar después sobre los conductores r=qp, porque g(qp)=1/((q−2)(p−2)) y la suma armónica sobre q es divergente.

Para comprobar el dominio de la extensión, escribamos

    η = log q/log z,       ξ = log p/log z,       σ=η+ξ.

La misma derivación de la fibra, ahora con q creciente, sustituye α por

    α = (u−σ−t)/t.

La zona 1<α<2 existe solo si σ<u/3=5/9. Su coeficiente generalizado es

    C_Q(σ) = e^γ/(5/3−σ) · log(2−9σ/5),    σ<5/9.

Para σ≥5/9, esta banda 1<α<2 está vacía; otras regiones de presupuesto no quedan evaluadas por esta fórmula.

Para un p con ξ fijo, las restricciones q<p y qp<z^(5/9) dan

    q < Q_p(z) := min(p, z^(5/9)/p)
      = z^(min(ξ,5/9−ξ)+o(1)).

La suma de q con exponente η→0 tiene C_Q(ξ+η)=C_Q(ξ)+o(1), y su masa armónica es log log z+O_ξ(1). Por ello, **si la ley de fibra y su error se hacen uniformes en el rango creciente de q que produce esa divergencia**, el término principal agregado es

    ℬ_Q(z)/Q_c
      = [J/M_∞] log log z + O(1)
      = 0,45162... · log log z + O(1).

Equivalentemente, si se parametriza por un extremo efectivo Q(z) de la suma exterior sobre q, el término es κ log log Q(z) más constantes, siempre que el rango de p admisible no trunque esa suma. El coeficiente principal es κ=0,45162, no 0,52470: el segundo es J antes de dividir por M_∞.

Esta conclusión es **condicional**. El resultado [T-L] aceptado en Doc 135 está formulado para q fijo. Para sumar q creciente hace falta demostrar uniformidad en q,p y controlar los bordes de ξ. No basta intercambiar una sucesión de límites puntuales con la suma sobre q.

## 5. Restricción del extremo efectivo y contraste con 0,52

En la banda que produce C_Q, se requiere simultáneamente q<p y qp<z^(5/9). El máximo exponente posible de q es

    max_ξ min(ξ,5/9−ξ) = 5/18,

alcanzado en ξ=5/18. Por tanto,

    q < z^(5/18).

En los niveles de Doc 134:

- z=15601: z^(5/18)≈14,6; no hay ningún q≥17 admisible en esta banda. De hecho, q=13 tampoco encuentra un p primo mayor admisible bajo qp<z^(5/9) en ese nivel.
- z=25013: z^(5/18)≈16,8; q=17 sigue fuera.
- Para que q=370 pueda entrar en esta banda se necesita aproximadamente z≥370^(18/5)≈1,76·10^9.

Así que la población q creciente que genera el log log asintótico todavía no está desplegada en los niveles z≈10^4. La extrapolación Q≈370 de Doc 134 no puede atribuirse a esta banda Q-MAIN en esos niveles.

La contribución 0,45162·log log z es un coeficiente asintótico, no un incremento numérico de 0,45162 en z=15601. La diferencia observada ≈0,5188 no queda explicada por Q-MAIN con el rango efectivo actual. Puede involucrar efectos preasintóticos (en particular presupuestos X que aún no son grandes), las regiones σ≥5/9 no cubiertas por esta fórmula, las fibras inferiores, E_Rem o familias con ω(r)≥3. Se necesita la pasada por rebanadas y por fibra de Claude Code para discriminarlo.

## 6. Consecuencia para Q-CANCEL

Si la extensión uniforme anterior es válida, Q-MAIN aporta positivamente

    κ log log z + O(1),       κ≈0,45162,

al agregado ponderado de la familia 𝒢. Para que (EXT-NET)+(NEG-δ) sigan siendo compatibles, las contribuciones restantes de δ dentro de esos mismos conductores —fibras inferiores y E_Rem, con el signo correspondiente— deben cancelar ese término al mismo orden en el agregado ponderado.

Por tanto, Q-CANCEL sí se convierte en una obligación cuantitativa:

    Inf + E_Rem = −κ log log z + O(1)

en la suma ponderada relevante, si no hay otras piezas de la descomposición que se hayan omitido. Esto no demuestra que la cancelación ocurra. Tampoco prueba que no ocurra.

**Veredicto:** Q-MAIN tiene una forma integrada calculable y un posible coeficiente log log de 0,45162 bajo uniformidad en q creciente. Es un candidato serio al crecimiento asintótico, pero no explica por sí solo el exceso finito de 0,52 observado en z=15601. Q-CANCEL sigue abierto y ahora tiene una escala objetivo explícita.

*Goldbach fuerte sigue abierta.*


### 4.1 La degradación de A_q tampoco es uniforme en q [P-cond]

La conclusión Σ_y A_q(y)/(y−1)=o(Π(qp)) de la ventana alta se obtuvo para q fijo. Si q=z^η con η>0, entonces

    log(qX)/log y = α + η/t,

y la misma ley da, cuando ambos exponentes permanecen en (1,2),

    A_q(y)/T_full(y;qp)
      ~ e^γ·[1/(α+η/t) − 1/α],

que en general es de orden 1, no o(1). Por ello, no se debe extender la degradación de A_q uniformemente a conductores con q de tamaño polinómico sin un análisis nuevo. Para el coeficiente principal log log, la divergencia procede del rango η→0, donde esta diferencia sí tiende a cero; el rango η acotado lejos de cero puede modificar el término O(1), la distribución por rebanadas y el comportamiento preasintótico.

