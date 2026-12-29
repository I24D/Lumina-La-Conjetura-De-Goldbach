# Compensación en un núcleo asimétrico, incluso con cinco factores en el cofactor

Resultado de Codex, auditado y ampliado por LUMINA. Caja y normalización como en [b0b600d](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/b0b600d784bf11ebf764411fafe5837cc831f768), con w₁ primo y f₂ efectivamente primo. Se usan los mismos cortes Vaughan T=X'=Y'=N^.1642 y Z'=N^.329 en ambos signos.

## 1. Familia nueva y coeficiente completo

Sea f₁=BC con B=pqs y exponentes de p,q,s en (.134,.135], (.0288,.0289], (.029,.0291], respectivamente. Exija C áspero a un umbral R≥N^.1595. B queda determinado: esos tres primos son todos los factores de f₁ inferiores al umbral y sus tres intervalos son disjuntos. La familia queda disjunta del núcleo anterior (tres primos cerca de N^.082). La masa H_B=Σ_B1/B tiende al producto de los tres cocientes logarítmicos de los extremos, 8,8713·10⁻⁸, estrictamente positivo. Sea A_B=H_B (r/φ(r))² |P₁|MW/L², donde P₁ es el conjunto de w₁ primos de la caja.

Para C libre de cuadrados y k= #{primos de C hasta T}, escriba C_> para el producto del resto. Una arista es un par j,v de primos distintos de C_> con jv≤Z'. Exactamente

    V(f₁) log f₁ = (k−1) log C_> + Σ_aristas log(jv).

En efecto, la suma corta de Möbius para cada j tiene corte H_j=max(T,Z'/j)≤N^.1648. Las tres parejas de B caben incluso bajo T (.135+.0291=.1641), B entero no, ni ninguna pareja con un primo de C (exponente >.1595+.0288). El bloque de divisores de B da 1−3+3=1; el resto de la suma corta cuenta solo primos simples de C. El signo surge al tomar el complemento con signo menos.

## 2. Mayorante y minorante en el umbral de Codex

C está entre N^.807/5 y N^.8082. Para R=N^.1617 tiene a lo sumo cuatro factores por .1918+5·.1617>1. Si k=0, el único positivo es un triángulo de tres factores medios (>T, ≤N^.1648): cuatro vértices medios no dan el tamaño de C, y dos aristas aportan ≤.658L antes de restar log C. Si k=1 hace falta una arista, necesariamente única. Si k≥2 y queda un primo >T, basta marcar dos factores pequeños en (R,T]. La siguiente tabla da el producto marcado y los techos necesarios:

| caso | A/B | log_N A máximo | V máximo | γ de Selberg |
|---|---|---:|---:|---:|
| k=0 positivo | tres medios | .6874 | .181 | .0435 |
| k=1 positivo | un pequeño y dos medios | .6862 | .330 | .0442 |
| k≥2 positivo | dos pequeños | .5214 | .647 | .1265 |

Las primeras dos filas tienen cofactor f₁/A primo; en la tercera está libre de primos hasta R. Los exponentes de A N^(2γ) son .7744,.7746,.7744<.775. Por el mayorante conjunto y la media del factor local de b0b600d, cada fila cuesta a lo sumo en unidades A_B su masa armónica marcada por 42 V_max/γ², salvo o(1). No se cambia la primalidad de la segunda pata. Con a=.0154 para pequeños y b=.0037 para medios, las masas respectivas son ≤b³/6, ab²/2, a²/2 y el total es <.203.

**Minorante común.** Si P⁻(C)>N^.165, no hay aristas ni primos pequeños y V(f₁)≤−.806. Use nivel interior D_f=N^.385, con f(7/3)=.439185…>.43 en la criba lineal inferior. Se usa el mismo minorante de Rosser por cajas de [ccf349c](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/commit/ccf349c8210debc1a948dced50af8bdfaec99c5f); el auxiliar tiene exponente arbitrariamente pequeño. La densidad en la fibra es 1_{ℓ∤Nrw₁m}φ(B)/φ(Bℓ), con los primos marcados en intervalos distintos y sin 3! exterior. Las repeticiones admitidas por la convolución se cargan al error de cuadrados, como antes.

Ponga pq en Q₂, con tope N^.1639, y reparta entre Q₁,Q₃ lo demás. Los cortes cuadrados de las coordenadas interiores caben en N^.3851; insertar s cuesta a lo sumo .0291 en el exponente, también en el corte nuevo porque as²≤a²s si a≥s, o s² si es la primera coordenada. La capacidad restante admite N^.4169, por encima de .4142. Con exponente total .581, Q₁ de escala corta ≤W x^(−Δ), y exponente de pq entre .1638 y .1640 a efectos de las desigualdades, los tres techos monótonos de [Lichtman, Prop. 5.2 y §6](https://arxiv.org/html/2309.08522#S6) en la parametrización de capacidades son .9982, 1.87275 y 1.7646875, antes de reservas. La variable larga carga Σ_{w₂}1_P(N−w₂v)/(2W), con v=r²m, tal como antes. Se obtiene un error O_A(MW²/L^A).

Por la normalización de b0b600d, el principal cribado es ≥4 A_B: se retiene ≥.99 de H_B al imponer coprimalidad y se conservan las mismas constantes inferiores 1.8 para el producto de criba y 2.5 para la segunda pata. La cota inferior de conteo tiene factor .43, y por tanto se obtiene ≤−1.38 A_B de esta capa (.43·.806·4=1.38632). Los cuadrados de C cuestan O(W²(M/R+N^.5971)N^o(1)), sumando Bℓ²|f₁. El balance certificado de Codex es **≤−1.17 A_B en R=N^.1617**, toda la caja y no solo la capa negativa.

## 3. Ampliación de LUMINA: R=N^.1595

Con este umbral hay a lo sumo cinco factores en C: .1918+6·.1595>1. Para cuatro o menos, las tres filas y los mismos productos marcados siguen siendo válidos. Para cinco factores, k≤2 es imposible porque 2·.1595+3·.1642=.8116>.8082. Solo quedan:

- k=3: hay dos factores >T y a lo sumo una arista. El peso es a lo sumo 3(.8082−3·.1595)+o(1)=.9891+o(1).
- k=4: un único factor >T y peso ≤3(.8082−4·.1595)+o(1)=.5106+o(1).
- k=5: el coeficiente es cero.

Todos los positivos nuevos entran en la tercera fila, con dos pequeños marcados; basta subir el máximo del peso de esa fila a .991. El nuevo intervalo pequeño tiene a≤.0291, ya que log(.1642/.1595)≈.0290413. Aplicando los tres mismos exponentes de Selberg, los términos en unidades A_B son <.000034, .001414 y 1.101281; su suma es <1.103. No cambian ni los errores de Selberg (mismos techos para A) ni el minorante de la capa de .165. Por tanto para N par grande, tras los errores, el balance de toda la caja ampliada es **≤−.27 A_B**. No se acredita signo separado a la rebanada añadida.

Este resultado cubre un núcleo disjunto con más holgura, no todos los núcleos ni el residual total. No se transfiere a Λ_* ni demuestra Goldbach.
