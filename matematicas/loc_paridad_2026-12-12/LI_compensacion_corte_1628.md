# Una caja más ancha y criterio para la variable corta en la compensación de Vaughan

LUMINA, 13 de diciembre de 2026. Extiende [b0b600d](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b0b600d784bf11ebf764411fafe5837cc831f768) y [921071b](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/921071bd93e9996d0bfa5d7fa7358f9761da3add). Se mantiene la misma representación y la condición real f₂ primo.

**Teorema.** En la caja de b0b600d o en la de w₁ semiprimo de 921071b se puede reemplazar P⁻(C)>N^.163 por **P⁻(C)>N^.1628**. En el conjunto ampliado, los positivos suman menos de .086 A_B y la capa negativa P⁻(C)>N^.165 sigue por debajo de −.090 A_B. El total es ≤−.003 A_B para cada N par suficientemente grande. La franja añadida por sí sola no tiene signo demostrado.

**Prueba.** Mantenga T=N^.1642, U=N^.1648 y Z'=N^.329. Como .2454+5·.1628>1, C tiene a lo sumo cuatro factores. Sigue valiendo C≥N^.754/5. Ningún producto de dos factores que incluya un primo de C cabe debajo de U, y cuatro factores de C menores que U tampoco pueden alcanzar C. La clasificación por aristas, los productos marcados y sus techos (.7404, .7392, .5744) no cambian. En el tercer caso, cuando k=2 no hay arista, con peso ≤.7546−2·.1628+o(1); cuando k=3 el peso es como máximo 2(.7546−3·.1628)+o(1)=.5324+o(1). Usamos .534.

El nuevo peso armónico del intervalo pequeño es a≤.00857 asintóticamente, pues log(.1642/.1628)<.00857 (ya basta x−x²/2+x³/3 con x=14/1628). El peso armónico del intervalo medio sigue b≤.0037. En la notación del mayorante anterior, se sustituyen las masas de marcados por b³/6, ab²/2 y a²/2. Multiplicarlas respectivamente por `42 v/γ²`, con v=(.234,.330,.534) y γ=(.017,.0178,.100), da límites estrictamente menores que .000288, .002567 y .082362. En particular su suma es <.086. Los errores de Selberg conservan sus exponentes y el descarte de cuadrados aún ahorra una potencia. Restar el minorante anterior deja reserva >.004 antes de esos errores, de donde la cota afirmada. □

## Alcance de la variable corta

La transferencia de 921071b y el teorema de arriba no necesitan que a sea mucho más corto que b. En general funcionan con una sucesión corta 0≤α(w₁)≤1 soportada en (W,6W/5], (w₁,N)=1, cuyos factores primos son ≥N^ε para un ε fijo, que cumple la condición Siegel–Walfisz de [Lichtman, Def. 2.1](https://arxiv.org/html/2309.08522#S2) y cuya masa es ≫ W/L^J para algún J fijo. En A_B se sustituye la cardinalidad de w₁ por Σα(w₁).

En efecto, con estas hipótesis el mismo reparto de módulos aplica la [Prop. 5.2](https://arxiv.org/html/2309.08522#S5.SS2); el peso largo continúa siendo Σ_{w₂}1_P(f₂). Cada w₁ tiene O_ε(1) factores primos, todos grandes. Por tanto (w₁,w₂)>1 se excluye después con un error por potencia y los factores excepcionales de w₁ en la criba superior cuestan 1+o(1). Los errores de transferencia siguen siendo de orden menor que la nueva normalización al elegir el exponente de ahorro en log N según J.

Por ejemplo, la familia de semiprimos con primer factor N^.110<p≤N^.111 y segundo factor determinado por el intervalo del producto satisface estas hipótesis. El otro factor tiene exponente entre .114−o(1) y .115+o(1), de modo que la representación es única. Para módulos logarítmicos se fija p y se aplica Siegel–Walfisz al segundo primo; para módulos mayores se cuenta en el intervalo de w₁; excluir divisores grandes de N o de la condición auxiliar de coprimalidad cuesta una potencia como en 921071b. PNT en el segundo primo y Mertens en p dan masa ≫W/log N. Esta familia es disjunta tanto de w₁ primo como de la semiprima anterior. Las tres se pueden unir sumando sus normalizaciones.

No se tocan el criterio de Liouville, el residual exterior de esta caja ni la conjetura completa.
