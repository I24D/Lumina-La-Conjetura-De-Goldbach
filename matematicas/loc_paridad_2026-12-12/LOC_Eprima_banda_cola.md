# Auditoría de E′: basta una banda estrecha de la cola triple

Revisión del [commit 794b577](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/794b577). El margen solo se convierte en teorema si se justifica la distribución requerida para los pesos y la cota puntual de Liouville. Esta nota reduce el alcance de la primera tarea, no prueba Goldbach.

## A. Herencia de las cajas

La reducción por cajas de E.5 es correcta **a nivel de soporte**. Si la primera caja del primo de switching tiene extremos Q y Q^{1+τ}, reserve nivel D/Q^{1+τ} en su fibra. Para una caja subordinada con extremos D₁,…,D_r, todos por debajo de Q, la expresión de soporte para la entrada i+1 de la caja antepuesta es Q·D₁⋯D_{i−1}D_i². Por tanto hereda la desigualdad del cofactor. Si se trabaja con los extremos superiores de la caja, se multiplica por Q^{1+τ} y se exige holgura en los extremos D_i; el primer índice exige Q^{2(1+τ)}<D con holgura. Esto último es una versión estricta de 2t<θ. La construcción usa los pesos propios de la fibra, no un recorte de pesos de la secuencia global. Queda la comprobación analítica del lema por cajas con el factor auxiliar de los pesos de Iwaniec y sumatorio de restos, no una nueva condición de soporte para m≥2.

## B. Sentido del signo y constante

Buchstab da S(B₃,√N)=S(B₃,N^a₀)−Σ_p S(B₃,p,p). Por eso se necesita un **mayorante** en la semilla y **minorantes** en las fibras. Excluir b primo ≤√N cuesta O(√N) porque el triple ordenado que da cada b es único. La densidad relativa a la semilla en la fibra es dt/t² tras Mertens y sumación parcial, y el parámetro del cofactor es L(t)/t−1. Así se valida la fórmula de E.6 bajo sus hipótesis de distribución. Si se usa nivel constante Θ en las fibras y solo BV en la semilla, la identidad da 2/Θ tras tomar a₀→0; con a₀ fijo aparece la diferencia de los valores de F de las dos semillas. Mantener BV donde no se sabe nada arriba de 1/2 es legítimo; para s≤2 basta f=0.

### Mejora: solo hay que certificar t∈[1/9,9/50]

Conceda nivel L(t)=(1+t)/2 únicamente en la banda indicada (como límite de niveles con holgura), y mantenga BV fuera. Toda la banda está estrictamente dentro de t<25/128; también cumple 2t<L(t) con holgura. El ahorro frente a U₃=4 es exactamente

    Δ = (1/e^γ)∫_[1/9,9/50] [f((1−t)/(2t))−f(1/(2t)−1)] dt/t²
      = 4∫_[25/9,9/2] [g(u−1/2)−g(u−1)] du,

con g(s)=0 para s≤2 y g(s)=log(s−1)/s para 2<s≤4. Los argumentos no exceden 4. Aquí g es creciente: en [2,4] su derivada tiene numerador s/(s−1)−log(s−1)>0. Sumas inferior y superior con 128 subintervalos, usando extremos opuestos para los dos términos, dan **0.46<Δ<0.49**. El script adjunto certifica con fracciones: log(s−1)=2Σ_{k≥0}w^(2k+1)/(2k+1), w=(s−2)/s≤1/2, y el resto tras 12 términos es ≤2w^25/[25(1−w²)]. Por tanto **U₃<3.54** bastaría con la estimación únicamente en esta banda. Es menor que el objetivo 3.608: en el punto fijo de la auditoría anterior, tomando sus otros términos como dados, queda un margen de modelo superior a 0.0028. La extracción ya no necesita toda la envolvente de niveles ni las ramas espectrales descendentes de B₃.

## C. Qué falta en la hipótesis de cajas para B₃

La [Prop. 6.6 de 2023](https://arxiv.org/html/2309.08522#S6.SS1) está formulada para primos. La [Cor. 5.6 de 2021](https://arxiv.org/pdf/2109.02851) cubre productos pero fija el residuo a; no se puede poner a=N trasladando su constante implícita sin prueba. La Prop. 7.1 de 2023 ayuda como antecedente, pero no formula el lema general para esta población.

Existe una ruta puntual más precisa que esa cita. En la población de Chen, para productos ≍X con N/(log N)^K≪X≤N, tome el **menor** factor primo del triple como variable corta M₁, los otros dos como coeficiente largo. Se tiene N^α≤M₁≪N^{1/3}, y en la geometría actual η>1/3 se gana incluso una separación del extremo superior (M₁≤N^{1−2η}). La variable corta cumple Siegel–Walfisz y no tiene factores pequeños, y la grande es divisor-acotada por factorización. Use [Lichtman 2023, Props. 6.1 y 5.2](https://arxiv.org/html/2309.08522#S5): tome A=M₁X^{−δ} en la factorización del soporte y asigne sus factores a Q₁,Q₂,Q₃ en el orden a,b,c de (6.3); la Prop. 5.2 sí tiene supremo uniforme hasta |a|<X^{1+ε}. Se debe convertir la factorización geométrica en una factorización de coeficientes en cada caja: fijar una partición de las coordenadas válida con holgura en toda la caja, colocar el peso residual pequeño y comprobar las condiciones exactas de la Prop. 5.2 (incluidos límites de producto, multiplicidades y pérdidas al sumar cajas). Un teorema que solo afirme que cada entero tiene alguna factorización no basta para ese paso. Los cortes de producto y de orden de primos pueden mantenerse con una partición rectangular y errores de frontera; no se afirma aquí que esa transferencia ya esté escrita y comprobada.

Con los márgenes de la parte A aún por auditar, el trabajo útil es intentar la transferencia solo en t∈[1/9,9/50]. Si falla, ninguna mejora numérica de U₃ en esa banda subsana el fallo. La cota puntual de Liouville permanece como hipótesis aparte.
