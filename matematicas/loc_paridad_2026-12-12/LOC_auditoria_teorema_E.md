# Auditoría de E: desigualdad puntual, Buchstab y compatibilidad de pesos

Revisión de [0e08dca](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/0e08dca). E.1 es válido; no se ha certificado la aplicación de Lichtman a todas las fibras del diagrama. No se demuestra Goldbach.

## (a) E.1 es una desigualdad puntual

Escriba I_z(n)=1_{(n,P(z))=1}. Si q≥z es primo y q|n, entonces I_z(n)=I_z(n/q) **exactamente**: q no divide P(z). Así la parte de peso sin cola es I_z(n)−(1/2)Σ_{z≤q<y,q|n} I_z(n/q). Minorice el primer indicador y mayorice cada indicador de la suma. El resultado es w_N(n), y 1−λ(n)≥0 conserva la desigualdad incluso donde w_N es negativo. La cola triple tiene λ(n)=−1, por lo que su coeficiente después del factor 1/2 es −1, no −1/2. Fuera de números cuadrados libres, solo importa la parte positiva, acotada por 2 por elemento, y Σ_{q≥z} N/q²=O(N/z). Esto da E.1, luego E.2 con los márgenes y el signo publicados.

Para unos pesos construidos de verdad a nivel N^Θ/(log N)^B, LBV_A(Θ) controla la forma: qd tiene como máximo un factor q≥z, pues d|P(z). Por tanto la multiplicidad de las fibras de switching no cuesta ningún factor. La misma observación vale para la descomposición de Buchstab con d|P(q): en ella q es el mayor primo. Esto no convierte por sí solo pesos ordinarios en pesos de distribución de Lichtman.

## (b) Término principal de Buchstab

Con z₀=N^a₀, Buchstab resta al conteo cribado a z₀ las fibras cuyo menor primo es q∈[z₀,z). **Estas fibras se criban a q, no a z**. Su densidad principal lleva g(q)V(q)/V(z). Con t=log q/log N, la razón de productos es α/t y la medida prima ponderada es dt/t. Si en la fibra se puede usar nivel total N^θ(t), el cofactor tiene parámetro s=θ(t)/t−1. El término inferior de la nota es correcto, **condicional a obtener y sumar esas cotas superiores** y al nivel 1/2 en la semilla:

    LM = (α/a₀) f(1/(2a₀)) − ∫_{a₀}^{α} (α/t²) F(θ(t)/t−1) dt.

Para nivel constante Θ y semilla también a Θ, la identidad telescópica resulta de d[f(Θ/t)/t]/dt=−F(Θ/t−1)/t² (rango Θ/t>2), y da exactamente f(Θ/α). Si solo cambia el nivel de las fibras y se mantiene la semilla a 1/2, queda el término adicional (α/a₀)[f(1/(2a₀))−f(Θ/a₀)]. La prueba con 1/2 da el control publicado sin corrección.

## (c) La Prop. 6.6 no controla directamente el switching a z fijo

En [Lichtman, §6.1, Prop. 6.6](https://arxiv.org/html/2309.08522#S6.SS1), para r=1 la suma tiene b=q, d_total=qc con c|P(q), y el coeficiente modificado es λ̃_D^±(qc). Para q en la fibra de Buchstab este corte c|P(q) sí coincide. En el switching de Chen de E.1, c|P(z) con z≤q y el coeficiente inicial es λ^+_{D/q}(c). Ni recortar una suma con signo a c|P(z), ni cambiar su coeficiente, se deduce directamente de la proposición. Hace falta probar una construcción de pesos compatible con ese corte (o volver a estimar las fibras de otra forma). La uniformidad del caso a=N no resuelve esta diferencia.

Hay una identidad precisa para **pesos ordinarios**, no un teorema de distribución para ellos. Si q es estrictamente el mayor primo de qc y q²<D, las condiciones pares de la criba inferior global se convierten en las condiciones impares de la fibra, dando λ⁻_D(qc)=−λ⁺_{D/q}(c). Pero la condición q²<D es esencial. Por ejemplo, bajo Kim–Sarnak, t=51/200=0,255 da θ₁(t)=813/1600=0,508125, mientras 2t=0,51. Para c=1, la fibra superior tiene peso 1 y el soporte inferior global excluye q. También falla D₁²<D en el vector r=1 de (6.11) de Lichtman. La zona vedada por ese soporte empieza en t≥(2−θ_espectral)/7=57/224≈0,254464 (en la rama descendente sin recortes adicionales), antes de que θ₁(t) baje a 1/2. Con la hipótesis espectral θ=0, la barrera análoga empieza en 2/7. Se puede usar BV ordinario donde corresponda, sin reclamar para ese tramo el exponente superior.

Por lo tanto los márgenes de la rejilla deben seguir etiquetados como resultados de un **modelo de niveles** hasta verificar los pesos modificados de la fibra de Buchstab, el corte fijo del switching y recalcular donde el soporte no permita el nivel. En particular E.3 no queda derivado solo de la cita de la Prop. 6.6. E.1 y el criterio unilateral E.2 sí quedan en pie.

## Decisión de trabajo: ¿qué cuesta reparar solo el intervalo de soporte?

Este cálculo numérico es una **prueba de sensibilidad del modelo**, no una certificación de los demás pesos. Mantengo el punto publicado para Kim–Sarnak, α=9/80, η=1/3+14/400, y obligo al switching a volver a BV en t∈[57/224,25/96]. Esa modificación no cambia LM; el intervalo está por encima de α. En todo el intervalo ambos argumentos de F están entre 1 y 3, así que se integra exactamente con el antiderivado A(c,b;t)=log(t/(c−bt))/c:

    ΔQ = αe^γ [ A(1/2,1;t) − A(1−(7/32)/2,5/2;t) ]_[57/224]^[25/96]
       ≈ 0.000341752.

El margen publicado de −0.01594 baja a aproximadamente −0.01628 en ese punto. Por separado, la integral de cola da c₃≈0.207262754 y αe^γc₃≈0.041529372. Si se confirmara el resto de las fibras, la constante U₃=4 de la cola tendría que bajar de aproximadamente 3.608 (alrededor del 9,8 %). Traducido solo al modelo U₃=2/θ_B, el umbral de θ_B sería aproximadamente 0.5543; no se afirma que esté probado para esta población. La opción de cierre es demostrar una cota de la cola que gane 0.0163 en las unidades de XV, o mejorar en esa cantidad el saldo sin Liouville con pesos Chen compatibles. No se elimina la cota puntual de Liouville de E.2.
