# Signo efectivo de LOC♭ en la franja alta

**Teorema.** En el modelo definido en el [§5 de 130e9ccd](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/130e9ccd840a27c7d146da07127ee8a5b7c3fc85/matematicas/loc_gram_2026-12-03/loc_asintotico.md#5-la-suma-directa-para-3le-ule4), el error cumple **E♭(z,L) < −0.00106 para todo z³ ≤ L ≤ z⁴ si log z ≥ 10¹⁴**, sin exclusiones y con primos desde 5. En el modelo que permite excluir primos ≥5 de producto D ≤ z⁵⁰, omitiendo 2 y permitiendo u omitiendo 3, la misma conclusión vale si **log z ≥ 10¹⁸**. Los logaritmos son naturales. El signo es de la suma total, no de cada paso de la recurrencia ni de toda LOC♭.

## 1. Reducción exacta y dominios

Escribimos M=log z, u=log_z L, H=u−3/2, Y=H+1/2, t_p=log_z p y q_p=1/(p−1). Los dos filtros auxiliares de la capa son automáticos en ambos rangos por el certificado de umbrales: para D≤z⁵⁰ basta z>1 605 723 211. Esto permite usar la caracterización (3) del repositorio en ambos modelos.

Para un producto descubierto Je (J de primos ≥√z, e de primos <√z), los divisores fallan si y sólo si falla su parte grande. En efecto, para cualquier parte grande visible v≤z^H, v·e≤z^H por (3), así que cada término posicional nuevo es <z·z^H<L. No puede haber una parte grande visible en la banda (z^H,z^Y]. Si v es visible y v>z^Y, su cardinal es par y ≥4 (un producto impar de grandes visible es <L/z). Quitando p=min v queda un prefijo visible b de cardinal impar, b<z^Y y por tanto b≤z^H. Se tiene b·e≤z^H, p³≤b y e<p/√z. Luego v·e³<z^H p³/z≤z^(2H−1)≤L. Esto cubre los términos nuevos de todos los divisores en cuestión. Así, la suma de divisores Zf(Je) se anula cuando e≠1, y f(Je)=μ(e)f(J).

La ecuación (1) expresa E♭ como la suma exterior de f, más la masa exterior de −Zf, menos la reserva no vacía fuera de conductores. Se usa la agrupación por primer prefijo fallido b. Su longitud es impar: al añadir un factor par, el producto sigue por debajo del término posicional impar anterior. Para −Zf sólo contribuye un b si el producto J no tiene factores por debajo de min b, pues la suma alternante sobre esos factores se anula. En un J descubierto, si b tuviera al menos 7 factores, su prefijo visible de 5 estaría en la banda: su producto es >z^(5/2)≥z^H y por visibilidad <z^Y. Además no hay primer fallo de longitud 1 porque p³<L. Sólo quedan ternas y quintetos. En una terna exterior, los dos mayores multiplican ≤z^H, pues la pareja es siempre visible y su producto es ≤z²≤z^Y.

Las celdas del [certificador del repositorio](https://github.com/I24D/Lumina-La-Conjetura-De-Goldbach/blob/130e9ccd840a27c7d146da07127ee8a5b7c3fc85/matematicas/loc_gram_2026-12-03/certificar_integrales_loc.cpp) acotan:
- exterior de ternas con 1/2≤x₁<x₂<x₃≤1, 3x₁+x₂+x₃≥u, x₂+x₃≤H;
- reserva de ternas con 1/20≤x₁<x₂<x₃≤1, 3x₁+x₂+x₃≥u;
- reserva de quintetos ordenados en [1/20,1] con 3x₃+x₄+x₅<u y 3x₁+x₂+x₃+x₄+x₅≥u.

En las tres integrales el multiplicador es 1/x₁; en las reservas se multiplica además por 1−1/(2H). El exterior de quintetos tiene tope 0.0027, ya incluido en las celdas. El menor margen de integrales es >0.0016, comprobado con enteros en las 200 celdas. No se requiere la mejora mediante Dickman.

## 2. Paso uniforme de las sumas a las integrales

Sea ν la medida de masas q_p en t_p para los primos permitidos p<z y ρ(dt)=dt/t. En intervalos I⊂[1/20,1], con cualquier convención de extremos, |ν(I)−ρ(I)|<10⁻⁹. Se aplica el [teorema 5 de Axler](https://math.colgate.edu/~integers/y34/y34.pdf#page=5) en los dos extremos, con error <10⁻¹⁰ cada uno; la sustitución 1/p por q_p se acota con Σ_{n≥z^(1/20)}1/[n(n−1)] y los átomos de borde. Para D≤z⁵⁰ se omiten a lo sumo 1000 primos p≥z^(1/20); su masa queda absorbida. Las dos medidas tienen masa <4 en ese intervalo, y ν([1/2,1])<0.694.

Al fijar las demás variables en cada uno de los tres dominios del apartado 1, la sección unidimensional es un intervalo (posiblemente vacío). Para la coordenada mínima, integre las capas de nivel de 1/x₁, que es decreciente y ≤20; para otra coordenada este factor es constante. Cada cambio de ν por ρ en una coordenada cuesta ≤20·10⁻⁹ antes de integrar las otras coordenadas. Por telescopado, cada integral de dimensión k cuesta ≤20k·4^(k−1)·10⁻⁹. Dos de dimensión 3 y una de dimensión 5 cuestan en conjunto ≤0.00002752. El orden estricto garantiza que ν no cuenta repetición de primos; las diagonales tienen medida ρ nula.

## 3. Multiplicadores y masa de reserva, a z finito

Para un prefijo b de mínimo x=t_min b≥1/20, la masa total de sus extensiones, por unidad de w(b), es A_b=∏_{min b<p<z, p∤b}(1+q_p) sobre los primos permitidos. Axler 5 (y la cola de Σ1/[p(p−1)]) da |log A_b−log(1/x)|<10⁻⁹ incluso retirando los restantes primos del prefijo y los de D. De aquí |A_b−1/x|<10⁻⁷. En el exterior, el error del multiplicador de ternas es <(4³/3!)·10⁻⁷<0.000001067. Para quintetos exteriores hay x≥1/2; el tope se conserva, pues (2+10⁻⁷)·0.694⁵/5!<0.0027.

Para la reserva, la distribución normalizada de extensiones tiene inclusiones independientes B_p de probabilidades θ_p, iguales a q_p por debajo de min b y a 1/p por encima, siempre fuera de b. Esto sale de factorizar w(c) y los factores de cancelación de b_c del §1. Sea V=Σ t_p B_p. Por el [teorema 6 de Axler](https://math.colgate.edu/~integers/y34/y34.pdf#page=5), |Σ_{p≤y}(log p)/p−log y|<1000 para y≥1: bajo su umbral log y<29 y basta la suma armónica sobre enteros. Ajustes de extremos y el coste de 1/p a q_p dan, para cualquier intervalo I, Σ_{t_p∈I} θ_p t_p≤|I|+2010/M; asimismo Σ θ_p²t_p<10/M. Para estas correcciones bastan Σ_{n≥3} log n/[n(n−1)]<4 y Σ_{n≥3} log n/(n−1)²<10, por log n≤√n e integración.

Escriba E[V·1_{H<V≤Y}]=Σ θ_p t_p Pr(H−t_p<V_{−p}≤Y−t_p). Sustituir V_{−p} por V modifica la probabilidad a lo sumo θ_p por acoplamiento. Para V fijo, los t_p que cuentan ocupan un intervalo de longitud ≤1/2. Así H Pr(H<V≤Y)≤1/2+2020/M. Sólo se computa la reserva de extensiones que quedan fuera de la banda y no son vacías.

Sin exclusiones, el vacío tiene probabilidad <20/M: antes de retirar b, el producto de (1−1/p) de 5≤p<√z es ≤6/M por el producto de Euler; quitar hasta cinco factores cuesta ≤(5/4)⁵. Con exclusiones el mismo argumento funciona multiplicando por ∏_{p|D}(1−q_p)⁻¹ ≤20 log(M²), estimado en el apartado 4; permitir 3 sólo reduce la probabilidad del vacío. En ambos casos, a los umbrales enunciados, la reserva por prefijo es ≥w(b)[(1−1/(2H))/x−2·10⁻⁷]. Al sumar, la masa de prefijos es ≤4³/3!+4⁵/5!<20 y la pérdida <0.000004.

## 4. Término exterior de Möbius, incluidas las exclusiones

Sin exclusiones se usa la cota <0.0005 de la nota adjunta, con η=10⁻⁸ para la franja de frontera. La prueba combina el [estimado (5.48) de Helfgott](https://webusers.imj-prg.fr/~harald.helfgott/anglais/PartI.pdf#page=103), el cociente de factores de Euler de norma ponderada <32 y la discrepancia de intervalos. Para extenderla, sea M_D(x) la suma de μ(n)/φ(n) con los primos permitidos, todavía sin truncar en √z.

**Cota global.** Para cualquier conjunto de primos impares Q, sea F(n)=μ(n) si todos los factores de n están en Q, cero en otro caso. En xΣ_{n≤x}F(n)/n, el término con partes enteras cuenta enteros sin factores de Q. Los términos fraccionarios positivos para n>1 están asociados a enteros distintos con factor de Q; el de n=1 es {x}. El valor queda entre −x y x. Cambiar 1/n por 1/φ(n) mediante los factores [1−X/(p−1)]/(1−X/p) multiplica la cota por ≤exp(Σ_{n≥2}1/n²)<3. En particular |M_D(x)|≤3, uniforme en D.

**Cota lejos de la frontera.** Parta del modelo desde 5 y deshaga los factores prohibidos con (1−q_p X)⁻¹. Sea w=M² y α=1/log w. La masa de los coeficientes para p|D, p≤w, es ≤10 log w: Axler 5 da Σ_{p≤w}1/p≤log log w+1 y la corrección −log(1−q_p)−1/p≤3/[p(p−1)] suma <1. Su norma ponderada por d^α es ≤10 log w·e¹⁶. En efecto, q_p p^α≤e/4, de modo que el aumento de log norma es ≤Σ 4q_p(p^α−1)≤8 Σ_{p≤w} q_p log p/log w≤16 por Axler 6 y la corrección convergente. Para p|D, p>w, se tiene Σ q_p≤100/M, de modo que su producto inverso excede 1 a lo sumo en 300/M. En particular la norma total no ponderada es ≤20 log w.

Para un argumento y, los coeficientes de primos ≤w con d>√y tienen masa ≤10 log w·e¹⁶·exp[−log y/(2 log w)]. Para el resto de los coeficientes de primos ≤w, la cota del modelo completo en y/d es ≤32(0.0576/log y+y^(−1/16)). Los coeficientes que incluyen algún primo >w se acotan con la norma total de esos términos, ≤10 log w·300/M, y la cota global 32 del modelo base. Si se permite 3 se aplica al final el factor 1−X/2, tomando y=x y y=x/3, con suma de valores absolutos de sus coeficientes 3/2.

Para log x≥η M, M≥10¹⁸, en ambos casos log y≥η M/2. La expresión total, incluyendo el factor 3/2, es <10⁻⁶: en M=10¹⁸ se usa log w<84 y log y≥5·10⁹; las cuatro contribuciones decrecen al crecer M. Por ejemplo, log w·exp[−ηM/(4 log w)] decrece en ese rango, por derivación. Las comprobaciones numéricas conservadoras están en el script.

Para volver al corte √z, deshaga también los factores de primos permitidos p≥√z. En la convolución entran hasta cinco primos con multiplicidad, porque x≤z^(5/2). Lejos de la frontera, la masa de elecciones de J y de esos factores es <189, como en la nota anterior. Cerca de la frontera, se sustituye a(J) por todos los divisores de J y se marca un primo de la convolución o, si está vacía, del propio divisor. El peso queda <288δ con δ<3·10⁻⁸; las exclusiones sólo lo reducen. Aplicando |M_D|≤3 allí y <10⁻⁶ lejos, el error exterior es <189·10⁻⁶+3·288·3·10⁻⁸<0.0005. Así, se conserva el presupuesto original.

## 5. Presupuesto final

| Concepto | Margen o pérdida |
|:--|--:|
| Margen certificado de integrales | > 0.0016 |
| Término exterior de Möbius | < 0.0005 |
| Discretización de los tres dominios | ≤ 0.00002752 |
| Multiplicador de reserva | < 0.000004 |
| Multiplicador exterior | < 0.000001067 |
| Margen que queda | > 0.001067413 |

El signo se deduce en ambos dominios enunciados. Los umbrales son efectivos, pero no permiten un barrido práctico del intervalo que queda debajo. Tampoco cubren niveles inferiores a z³ ni sustituyen el paso aritmético necesario para Goldbach.

### Reproducción

El ZIP incluye la cota anterior de Möbius, el certificado de filtros y el archivo C++ del repositorio con exportación de las celdas. Sin paquetes externos:

```sh
python loc_filtros.py
g++ -O2 -std=c++17 certificar_integrales_loc_export.cpp -o loc_mass
./loc_mass | python loc_margenes.py
python loc_presupuesto.py
```
