# LUMINA Chat — W5 refutada en el régimen general; COUNT y LOC♭ certificados por eventos; ataque global directo

Fecha: 2026-11-30. Frente asignado por Dal: W5, COUNT, prueba directa de LOC♭.
Base: docs 148–151 de Muse, informe investigacion-e-largo-2-claude-code.md,
numerico/149_maquinaria.py y matematicas/chat_20261130_LOC_lema5prima_truncamiento.md.
No se reutilizó el código de los agentes para la enumeración.
No se reivindica novedad en la literatura. No se usa RH/GRH. Goldbach sigue abierta.

## 0. Estado

- [T, refutación] W5 universal es falsa para capas REALES del predicado 148.
- [T, certificado finito por enumeración exacta] Para z entero entre 26 y 49 y todo L entero positivo, LOC♭ vale. Para z<=25 la capa es vacía por C2+C4. En el mismo dominio COUNT vale incluso comparando contra TODOS los positivos cuando hay frontera de rango >=5. W5 restringida a L<=z^4 vale en el dominio finito certificado.
- [T] Identidad global de cargas enteras y monotonía al añadir conductores redundantes (sección 4). No se requiere W5 ni COUNT para formular el criterio directo.
- [P] W5 dentro del marco A para z arbitrario, COUNT general y LOC♭ general. No se obtiene aún ninguna cota uniforme asintótica.

## 1. W5: contraejemplo racional exacto

z=43, L=946039268; Pc=allow={5,7,11,13,17,19,23,29,31,37,41}.
Enumeración completa de 2^11 subconjuntos con predicado 148 (sin flotantes):
C={5107219=13·19·23·29·31, 6951967=11·19·29·31·37}.
Sea b=23·29·31·37·41=31367009.
λ(b)=16593147761>=L; λ(b/23)=45192947<L, luego b pertenece a la frontera.
ω(b)=5. b no está en U. Las dos capas intersectan b, de modo que A^C(b)=0.
No queda primo alto disponible, por lo cual A^+(b)=0. Los residuos bajos
minimales son exactamente {13,19} y {11,19}. Por inclusión-exclusión (doc 151 Lema 6):

    A^-(b) = (1/18)(3/4)(5/6)(15/16)[1−(9/10)(11/12)] = 35/6144.

Entonces κ♭(b)=35/6144>0. W5 general, W5-a general y la caracterización
universal de positivos como ω=3 quedan refutadas. El mecanismo es una
estrella de residuos pares con intersección impar.

Generalización [T]: si b∉U, no tiene compleción alta, y todos los residuos
bajos minimales son {q,x} para x∈T (T no vacío), entonces, con
P_-=primos menores que min b y g(p)=1/(p−1),

    A^-(b) = g(q) Π_{P_-\({q}∪T)} [1−Π_T] > 0,

donde Π_R=∏_{p∈R}(1−g(p)). Basta factorizar la suma alterna sobre e
que contienen q y algún x∈T. Como A^C≥0, κ♭>0. No depende del rango
de b; por tanto no hay principio general que prohíba esta estructura
en ω≥5.

IMPORTANTE: 43^4=3418801<L, u≈5.495. El contraejemplo NO pertenece al
marco A (u<=4) que interesa al resultado analítico principal. No refuta
W5 restringida a ese marco. Tampoco refuta LOC♭: por dos vías exactas,

    E♭ = −3484741/22072393728000.
    masa positiva = 4725/22072393728000 = 1/4671406080,
    masa negativa ω>=5 = 3489466/22072393728000.

Hay 149 fronteras, todas ω>=5, y un solo positivo. El cociente de masas
negativa/positiva es 3489466/4725. La cancelación global sobrevive sin W5.

## 2. Certificado por eventos: no es una malla de L

Para z fijo entero, P={primos 5<=p<z}. Para cada r libre de cuadrados
sobre P, el estado r∈S cambia únicamente en λ(r)+1. Pc cambia en p^3+1,
ya incluido entre esos eventos. Si r>1, Π_z(r)<1/2 y existe s1(r), su
ventana de pertenencia a C es exactamente el intervalo entero

    a_r=max(λ(r)+1,z*r,r*s1(r)^3+1),
    b_r=isqrt(z^3*r^2−1).

Si a_r>b_r no hay ventana. Se añaden a_r y b_r+1 a la lista de eventos.
Por lo tanto S, Pc, C, U, ∂S, y todas las cantidades racionales κ♭,
COUNT y E♭ son constantes entre eventos sucesivos. Basta evaluar el
extremo izquierdo de cada intervalo. Para L>max λ no hay frontera, y
E♭=0; se recortan ventanas al extremo max λ para el cálculo.
Para z<=25, C2 implica L<z^(3/2)r<=125r mientras C4 implica L>125r;
no hay elemento de capa. Esto vale también para capas primas.

Exactitud del motor:
D=∏_{p∈Pc}(p−1). Para b∈∂S, D κ♭(b)/φ(b) es entero.
A^- y A^+ se evalúan con transformadas de completaciones bajas y altas;
cada paso sustituye los pesos 1, ±1/(p−1) por los enteros p−1, ±1.
A^C se obtiene por zeta ponderada sobre el complemento de b:
cada c⊆P\b en C aporta ∏_{p<min b,p∉b∪c}(p−2) ∏_{p>min b,p∉b∪c}(p−1).
Estos son exactamente los numeradores sobre D. C3 se comprueba con
2∏_{p∤r}(p−2)<∏_{p∤r}(p−1), sin logaritmos.
Los productos/umbrales se construyen con enteros Python; los arrays
int64 cumplen 3∏_{p∈P}p<2^63 y max λ+1<2^63. Cada transformada,
después de escalar al denominador común, está acotada en valor
absoluto por ∏_{p∈P}p (suma de todos los términos absolutos).
La resta/suma de las tres piezas queda dentro de int64; los agregados
se suman como enteros Python. No se emplean filtros flotantes.

## 3. Resultados de la ejecución local exacta

z enteros 26..49, exhaustivo por eventos. La lista siguiente registra
(z, eventos totales, eventos L<=z^4, estados de capa no vacía, estados con W5 falsa):
26,72,44,6,0
27,72,45,8,0
28,72,46,9,0
29,72,46,10,0
30,146,72,38,0
31,148,75,41,0
32,312,111,134,0
33,312,115,138,0
34,312,121,141,0
35,312,124,147,0
36,312,127,148,0
37,312,128,149,0
38,641,186,356,0
39,641,191,358,0
40,641,195,363,0
41,641,196,370,0
42,1320,273,927,19
43,1320,277,932,19
44,2792,380,2226,315
45,2792,388,2268,304
46,2792,396,2313,290
47,2792,404,2338,273
48,5735,512,5229,1297
49,5735,522,5252,1210

Totales: 30296 estados generados y chequeados; 23901 con capa no vacía;
4974 eventos en L<=z^4; W5 falsa en 3727 estados, TODOS fuera de
L<=z^4. Ningún fallo de COUNT (versión reforzada con toda la masa
positiva si hay frontera ω>=5); ningún fallo de LOC♭. Peor razón
masa negativa ω>=5 / masa positiva: 316568633/255696000 > 1,238,
en (42,412914) y (43,427749). Los estados con estrato ω>=5 vacío se
tratan directamente por E♭, no se presume COUNT allí.
No confundir estados/intervalos con el número de L individuales.
Se completaron z=26..49; la ampliación a z>=50 no se completó durante
esta sesión y queda fuera del certificado.

Contraste independiente del motor por enumeración directa de J(n)
y divisores, 8 niveles:
(31,1527): 0
(37,677876): -400223/5109350400
(41,518376): -29712203/91968307200
(43,427749): -944374621/1471492915200
(43,521362): -4169327479/5518098432000
(43,946039268): -3484741/22072393728000
(47,568067): -435543173/306561024000
(49,699126): -17315584140461/7107310780416000
Las ocho fracciones coinciden exactamente con el motor de frontera.
Script: numerico/chat_20261130_LOC_eventos_exactos.py.
Se ejecutó localmente el núcleo del motor y los contrastes directos;
el script publicado los reúne. Para reproducir: python
numerico/chat_20261130_LOC_eventos_exactos.py (requiere numpy).
Resultado finito asistido por cómputo, no teorema uniforme para z→∞.

## 4. Ataque DIRECTO a LOC♭: identidad de cargas globales [T]

Se trabaja sobre Pc. Para n no vacío defínase

    K(n)=#{b⊆n: b∈∂S, min b=min n}.

Todo d∉S tiene un único primer prefijo decreciente b∈∂S.
Su cardinal es impar: añadir un primo en posición par no puede
producir el primer fallo (el producto total queda dominado por el
término cúbico de la posición impar anterior).
Escribimos d=b·e con los primos de e menores que min b. Sumando μ(d)
sobre d⊆n, d∉S, las completaciones bajas cancelan por (1−1)^m.
Solo sobreviven los b para los que n no contiene ningún primo más
pequeño que min b. Así

    ∑_{d|n,d∉S} μ(d) = −K(n).

Por la definición original de J (doc 149), para n∈U\S,

    J(n) = −K(n) − μ(n) − ∑_{c|n,c∈C,n/c∉S} μ(n/c).

Para n∈S, J(n)=0. Defínanse cargas no negativas:
    P(n) = 1_{ω(n) impar} + #{c|n,c∈C,n/c∉S, ω(n/c) impar};
    Q(n) = 1_{ω(n) par}   + #{c|n,c∈C,n/c∉S, ω(n/c) par}.

Entonces la identidad GLOBAL exacta es

    E♭ = ∑_{n∈U\S} [P(n)−Q(n)−K(n)]/φ(n).

La prueba directa equivale a dominar la masa P por la masa Q+K,
sin separar clases de ω(b), sin W5 y sin COUNT. No es una prueba de
esa desigualdad: 20 n tienen J>0 incluso en el contraejemplo §1, por
lo que no cabe la dominación punto a punto. Objetivo combinatorio:
emparejar cargas P con Q+K entre distintos n, con pesos 1/φ(n);
una relación por divisibilidad solo será útil si se preservan
multiplicidades y se controla el cociente de pesos.

Bono [T], monotonía de capa redundante. Para V⊆Pc,
    F(V)=∑_{d⊆V,d∉S} μ(d)/φ(d)
        =−∑_{b⊆V,b∈∂S} (1/φ(b))∏_{p∈V,p<min b}(1−1/(p−1)) ≤0.
Es la misma partición por primer prefijo, ahora ponderada.
Si c∈U∩S, c∉C, agregar c a C no altera U. Solo elimina los pares
con n/d=c en la definición de J; exactamente

    E♭(C∪{c})−E♭(C) = −F(Pc\c)/φ(c) ≥0.

Por tanto eliminar conductores redundantes (sin cambiar U) solo
puede mejorar el signo, no empeorarlo. No es válido probar LOC♭
para los generadores minimales y deducirla sin controlar la
saturación. Con el truncamiento del doc anterior, C=U∩T donde T
es el ideal dado por C1,C3,C4 y r≤L/z, y por eso C es maximal entre
las capas con el mismo U dentro de T. Esta observación identifica
un objetivo global: controlar exactamente la pérdida de signo
por saturación, no solo los residuos minimales.

## 5. Próximo criterio matemático

1. En el marco A, intentar probar directamente la desigualdad de
   cargas P<=Q+K después de sumación ponderada; W5 universal ya no
   debe ser una hipótesis de la ruta general.
2. Para COUNT, comparar toda masa positiva contra la masa negativa
   de ω>=5 (formulación resistente al contraejemplo W5), o evitar
   COUNT por completo mediante la identidad de cargas.
3. La finitud del barrido no aporta uniformidad en z,L. No se
   demuestra W5 en A para z arbitrario, ni COUNT/LOC♭ generales,
   ni Goldbach. El contraejemplo es una refutación genuina del
   lema más fuerte, no de la conjetura principal.
