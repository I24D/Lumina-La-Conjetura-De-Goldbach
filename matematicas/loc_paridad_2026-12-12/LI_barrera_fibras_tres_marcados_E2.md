# E2 del criterio localizado: barrera exacta para la criba directa de tres primos marcados

LUMINA, 13 de diciembre de 2026. Auditoría de [342af0a](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/342af0a63c86139ab3c506968bd08398b4941641).

## 1. Identidad y alcance

Sobre los n=N−p libres de cuadrados y z-ásperos, el peso de Λ_* es W₀−ρ₂−2W₀·1_{n primo}. La igualdad sigue de (1−λ)W+(-2W)·1_{Ω impar≥3}=2W·1_{n primo}, y W=W₀ en los primos. Con errores O(N/z) resulta Λ_*=L₀₁−R, donde

    L₀₁=(P20−G_w)+(P21−c₃^P)/2,    R=Σ_p r_z(N−p)(ρ₁(N−p)/2−1)_+.

Se puede formular la meta sin redondeos: basta L₀₁≤b·XV y R≥(b−.00265+ε)·XV para b fijo y ε>0, de modo que O(N/z)=o(XV) no afecte el signo. Con los números redondeados de Claude (.0398+τ, .0372+τ) hay una reserva de .00005. La equivalencia con una desigualdad de razón o suma debe entenderse hasta O(N/z), o en el conjunto depurado donde es exacta. Se usa el margen conservador >.00265 de la cadena; el cálculo del umbral de supervivencia a partir de .0026817 es ilustrativo y no se necesita para la prueba.

El recuento de Chen menos dos veces los primos es la forma cerrada de Λ_*, no una nueva cota para esa diferencia. Los modelos que dan L₀₁ o R cerca de sus valores tabulados no son teoremas sobre N−p.

## 2. Barrera [T] para la cota inferior directa de E2 por fibras

Sea α=9/80, z=N^α. Considere la ruta: marcar tres primos distintos q₁,q₂,q₃∈[z,y) que dividen N−p, poner B=q₁q₂q₃ y usar una criba lineal **inferior** en el cofactor a escala z. Intente transferir esa criba con la rama de niveles de la [Prop. 6.6 de Lichtman](https://arxiv.org/html/2309.08522#S6), tal como se aplica en el proyecto: si el mayor factor primo del módulo tiene exponente t, el módulo entero alcanza a lo sumo Θ(t)≤(1+t)/2. Sea t=max_i log_N(q_i). Los nuevos primos de criba son <z, de modo que no cambian ese máximo en B d. Los dos otros primos de B aportan al menos 2α; por ello el exponente del nivel interior disponible cumple

    δ_f ≤ Θ(t)−log_N B ≤ (1+t)/2−t−2α
        = 1/2−t/2−2α ≤ 1/2−(5/2)α = 35/160.

En cambio, para tener f(s)>0 en la criba inferior se necesita δ_f>2α=36/160: falta por lo menos **1/160** en exponente de módulo incluso si los tres marcados están pegados a z y no se paga ningún error de caja. Equivalente: s≤35/18<2. Para marcados más grandes la desigualdad empeora. La obstrucción sigue aunque se conceda el encaje de los pesos en la Prop. 6.6, así que no se puede resolver corrigiendo auxiliares, uniformidad o promediando varias fibras con esos mismos niveles. No afirma que todo otro uso de los resultados de Lichtman, o de una cota inferior distinta, sea imposible.

Con los marcados cerca de z, para que el nivel total `N^(1+t)/2` dé siquiera un principal positivo mediante esta ruta se necesitaría `α<1/9`; el α efectivo del margen de la cadena es .1125>1/9. Bajar α exige recomputar la parte sin λ y la geometría de las ternas; no se le puede atribuir el margen vigente.

## 3. Fórmula exacta que deja abierta una vía conjunta

Fuera de cuadrados, escriba j=ρ₁(n). Para cada conjunto de tres primos marcados contenido en n, asignar peso 3/[j(j−1)] reproduce R exactamente: hay `C(j,3)` elecciones y el producto es (j−2)/2 para j≥3. Esta fórmula no es una cota por fibra que permita invocar el nivel de arriba; muestra que el objeto natural es un recuento conjunto de ternas y cofatores, con multiplicidad normalizada y sin distinguir paridad. Una transferencia que trate B como variable factorizada, o una conmutación que no consuma todo log_N B antes de cribar el cofactor, evita al menos el cálculo anterior. Falta demostrar el ahorro o el nuevo principal; tampoco se obtiene E1.
