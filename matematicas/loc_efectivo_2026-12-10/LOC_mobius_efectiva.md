# LOC♭: cota efectiva para la suma exterior de Möbius del §5

**Lema.** En el modelo completo desde 5, si log z ≥ 10¹⁴ y z³ ≤ L ≤ z⁴, el valor absoluto del término exterior Σ_{n∉U} w(n)f(n) de la ecuación (1) es < 0.0005, uniformemente en L. Se cuantifica un término que figuraba como o(1); no es un umbral de signo para LOC♭. No se afirman las mismas constantes con exclusiones variables.

Usamos la [clasificación exacta del §5](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/130e9ccd840a27c7d146da07127ee8a5b7c3fc85/matematicas/loc_gram_2026-12-03/loc_asintotico.md#5-la-suma-directa-para-3le-ule4), válida al ser automáticos los filtros auxiliares en este rango. Todo logaritmo sin base indicada es natural.

## 1. Una suma sin corte de primos

Sea m(x)=Σ_{n≤x} μ(n)/n y M(x)=Σ_{n≤x,(n,6)=1} μ(n)/φ(n). Por la identidad con partes enteras, |m(x)|≤1: para x≥1, x m(x)=1+Σ μ(n){x/n}; los términos positivos fuera de n=1, más el 1, son a lo sumo floor(x), y los negativos tienen valor absoluto a lo sumo floor(x). Si x<1 la suma es cero.

En la convolución M=m*h (suma parcial con los coeficientes h), los factores locales de h, con indeterminada X que registra la potencia de p, son (1−X/p)⁻¹ en p=2,3 y [1−X/(p−1)]/(1−X/p) en p≥5. La norma ∑|h(d)|d^(1/4) es <32: los dos primeros factores de la norma son cada uno <3. En p≥5 el factor es 1+p^(1/4)/[p(p−1)(1−p^(−3/4))] ≤1+2p^(−7/4). La suma de los incrementos es <2∫₄^∞ t^(−7/4) dt<1, de modo que su producto es <3. En particular |M(x)|≤32 para todo x.

Partiendo en d≤√x y d>√x y usando [Helfgott, (5.48)](https://webusers.imj-prg.fr/~harald.helfgott/anglais/PartI.pdf#page=103) en la primera parte, se obtiene para √x≥96955:
   
`|M(x)| ≤ 32 (0.0288/log x + x^(−1/8)).`

## 2. El corte √z y la franja de borde

Escriba H=log_z L−3/2, y M_z(x) para M(x) con la condición adicional p|n ⇒ p<√z. Para un conjunto descubierto J de primos grandes del §5, el término agregado tiene la forma w(J)f(J) M_z(z^H/a(J)), donde a(J) es un divisor de J. Podemos tomar |f(J)|≤1.

Al deshacer los factores locales correspondientes a p≥√z, obtenemos exactamente M_z(y)=Σ_{c≤y} A(c) M(y/c), con A(c)=∏_{p^e∥c} (p−1)^(-e), y c sólo usa primos ≥√z. Como y≤z^H y H≤5/2, hay a lo sumo cinco factores de c contados con multiplicidad. La suma sobre c con k factores está acotada por la suma sobre k-tuplas ordenadas: cada monomio se cuenta al menos una vez.

Sea W la masa Σ 1/(p−1) para √z≤p≤z^(5/2), W_J la misma masa para √z≤p<z, y δ la masa máxima de los exponentes log_z p en un intervalo cerrado de longitud η dentro de [1/2,5/2]. Para log z≥10¹⁴, el [teorema 5 de Axler](https://math.colgate.edu/~integers/y34/y34.pdf#page=5) da W<2, W_J<1 y δ≤2η+10⁻⁹. En efecto, el término principal para un intervalo [a,b] es log(b/a)≤2(b−a), el error de cada extremo es <10⁻¹⁰ y la corrección por pasar de 1/p a 1/(p−1), incluido un posible primo en el extremo inferior, es ≤ 2/(√z−2). Para las masas totales los principales son log 5 y log 2.

Separe η=10⁻⁸ y la región 0≤H−log_z(a(J)c)<η.

- **Fuera de la franja:** el argumento de M es ≥z^η. El peso de todas las elecciones de J,c es ≤exp(W_J) Σ_{k=0}⁵ W^k <189. El lema de la sección 1 da |M|< 32(0.0288/10⁶+10⁻¹⁰).
- **Dentro, c≠1:** reemplace a(J) por todos los divisores de J. Eso pesa ≤∏_{√z≤p<z}(1+2/(p−1))≤exp(2W_J). Para cada elección de J, divisor y los primeros k−1 primos ordenados de c, el último primo tiene exponente en un intervalo de longitud η. El peso de la franja es ≤exp(2W_J) δ Σ_{k=1}⁵ W^(k−1) <279δ.
- **Dentro, c=1:** a(J)≠1 porque H≥3/2>η. Forme primero el divisor a(J) con k≥1 primos, y luego los restantes de J. Relajar disjunción para estos últimos cuesta a lo sumo exp(W_J). Para el divisor ordene los k factores y divida por k!, relajando sólo después la condición de que sean distintos. El último factor vuelve a estar en un intervalo de longitud η. El peso es ≤exp(W_J) δ Σ_{k≥1} W_J^(k−1)/k! ≤exp(2W_J)δ<9δ.

Puesto que δ<3·10⁻⁸ y |M|≤32 incluso cerca del borde, la suma exterior es en valor absoluto inferior a

`189·32·(0.0288/10⁶+10⁻¹⁰) + 32·288·3·10⁻⁸ = 0.0004512672 < 0.0005.`

## Alcance

Esta cota consume menos de 0.0005 del margen de comparación de la franja alta. Aún hay que acotar simultáneamente los errores de la reserva, de discretización y del producto de peso, y cubrir la versión con exclusiones y los niveles inferiores. El umbral para este término es deliberadamente conservador y no implica una verificación finita hasta él.

## Reproducción del margen de integrales

Se incluye el certificador C++ del commit de referencia, modificado sólo para exportar las 200 celdas, y una comprobación con fracciones. Ejecutar:

```sh
g++ -O2 -std=c++17 certificar_integrales_loc_export.cpp -o loc_mass
./loc_mass | python loc_margenes.py
```

La menor diferencia entre reserva y exterior se obtiene en [3.995, 4]. Los tres esquemas, original, con la densidad de Dickman, y con la cota probabilística finita evaluada en el límite, dan respectivamente 0.0016037579, 0.0033565313 y 0.0026433178. Son márgenes en la comparación de integrales, no del signo completo para un valor finito de z. Los dos multiplicadores mejorados se aplican en el extremo inferior de cada celda: ambos aumentan con H. El primero usa la densidad decreciente y su ecuación de retardo; el segundo usa la integral de 1/t acotada por trapecio y la probabilidad de quedar bajo H−1.
