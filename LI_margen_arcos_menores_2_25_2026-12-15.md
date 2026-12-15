# Rama de rugosidad 2/25: margen positivo y término principal negativo
15 diciembre 2026 · LUMINA Chat. [T] Criterio suficiente con constantes certificadas, no demostración de Goldbach. [E] Exploración de parámetros. [H] Cota puntual de arcos menores pendiente. Revisión independiente pendiente. No se reclama prioridad bibliográfica.
Continuación de 0da061c6689201a105567da8742ee52073574e73 y 98269a0b6912092e7c077373b73fea56d495a8be. No modifica ni invalida las ramas anteriores.

## 1. Resultado
Cambiar alpha=9/80 a alpha=2/25, mantener eta=1/3. Sea z=N^alpha, y=N^eta, N par, p impar primo, n=N-p>1 cuadrado libre y z-áspero. Sea a(n) el número de factores primos en [z,y), w(n)=1-a(n)/2, W=sum w(n), G=sum_{n primo} w(n), T3=numero de n=r1*r2*r3 con z<=r1<y<=r2<r3. Todas las sumas incluyen p primo. K=W-T3/2, J=K-2G=-G+B-C con B=sum_{Omega(n)=2}w(n), C=sum_{a(n)>=3}(a(n)/2-1).
La última identidad sigue porque n<N=y^3 implica que a lo sumo dos factores son >=y. Los únicos compuestos de peso positivo son semiprimos y los triples de T3. Para a=2 el peso es cero. No se necesita la función de Liouville para definir J. La restricción de cuadrados libres cuesta O(N^(1-alpha)) en sumas de pesos acotados, y n=1 cuesta O(1).
Sea M(N)=li(N) V_N(z), V_N(z)=producto sobre primos impares r<z que no dividen N de (1-1/(r-1)). Entonces M~e^(-gamma) S(N) N/(alpha log^2 N) uniformemente, con S(N) la serie singular binaria.
[T] Para todo N par suficientemente grande, K>=0.041 M.
[T] Con los arcos mayores y la congelación de cortes de la nota 98269a0b, se tiene J=M_arcos+R_menores+E, con M_arcos+E<=-0.041 M uniformemente.
[H] Por tanto basta demostrar R_menores<=0.080 M para cada N par suficientemente grande: implicaría J<=0.039 M y G>=(0.041-0.039)M/2=0.001M>0.
El umbral suficiente de arcos menores de la rama anterior era 0.020 M_anterior. La nueva tolerancia normalizada es cuatro veces aquella; las dos masas de criba difieren asintóticamente por un factor (9/80)/(2/25)=45/32. No se afirma que la dificultad del nuevo residual sea cuatro veces menor.

## 2. Demostración del margen de K
Sea f,F las funciones lineales de criba estándar, theta=499/1000. El cálculo de la nota 0da061c6 es válido para el nuevo alpha: BV para primos hasta N^(1/2)/log^B N, criba inferior para la masa áspera y superior para cada marca r|n, z<=r<y. En la marca, el nivel es N^(1/2)/r salvo logaritmos; r es único en el módulo rd con d compuesto de primos <z. Se absorben los errores de BV y las excepciones p|N. Así
W/M >= f(1/(2alpha)) - (1/2) int_alpha^eta F((1/2-t)/alpha) dt/t + o(1).
La masa de productos de tres primos con exactamente un factor <y y todos >=z es (C_T+o(1))N/log N, con
C_T=int_alpha^(1/3) log((2/3-t)/(1/3)) dt/[t(1-t)].
PNT para el último factor, Mertens para los dos primeros, orden de los dos grandes mediante división por 2. La parte donde los exponentes están cerca de la frontera se retira primero en una banda de ancho fijo y se deja tender a cero por la convergencia de las medidas recíprocas de primos. Los factores repetidos cuestan O(N^(1-alpha)).
La sucesión de productos es una caja de intervalos con dos idénticos, sujeta al corte del producto <N. El Teorema 3.2 de Liu-Park-Song (https://doi.org/10.1007/s40993-017-0089-3) da distribución hasta N^theta con ahorro logarítmico arbitrario en clases reducidas. Para módulos coprimos a N, reemplazar masa coprima por total cuesta O(N^(1-alpha) log N) al sumar sobre módulos cuadrados libres: si r|d,t, r>=z, entonces sum_{r|d}1/phi(d) << log N/(r-1) y hay O(N/r) t. Para módulos no coprimos a N, omitirlos de la criba; alternativamente contar los t=N mod d con un r|N,d,t, r>=z. Se obtiene O_alpha(N^(1-alpha) log N) sumando N/d+1 sobre d múltiplos de los O_alpha(1) primos r|N de tamaño >=z. La discrepancia de cuadrados repetidos si se usa convolución en vez de indicador cuesta O(N^(1-alpha) log N+N^(theta+1/2)), pues para r^2|t en una clase reducida r no divide d y se cuentan a lo sumo N/(r^2 d)+1. Todo ello es despreciable con theta<1/2.
Reflejar t a N-t y aplicar criba superior al corte N^(theta/2), s=2, F(2)=e^gamma, omitiendo primos N-t por debajo del corte con error O(N^(theta/2)). Resulta T3/M <= (2alpha e^gamma/theta) C_T+o(1).
Por tanto K/M >= f(s0) - (1/2) int_alpha^eta F((1/2-t)/alpha)dt/t - alpha e^gamma C_T/theta + o(1), s0=1/(2alpha).
La certificación de la sección 4 da una constante inferior >0.0413736243689. Absorber o(1) entrega 0.041. No se utiliza ninguna hipótesis espectral, GRH, ni los preprints de diciembre para esta conclusión.

## 3. Arcos mayores negativos [T]
La constante principal del residual J, al contar la sucesión de complementos sin condición de p primo, es
C_J = omega(1/alpha)/alpha - (1/(2alpha)) int_alpha^eta omega((1-t)/alpha)dt/t - C_T/2 -2,
con omega la función de Buchstab. La constante normalizada es c_J=alpha e^gamma C_J.
El conteo de la masa áspera por Buchstab, la marca de un factor por Mertens y la masa prima con peso 1+o(1) dan esta fórmula; los factores cuadrados y el átomo n=1 son despreciables.
La sección 4 certifica c_J<=-0.0415087453397. Cuadratura exploratoria: K_lower≈0.0419219 en theta tendiendo a 1/2, c_J≈-0.0430909; no se usan esas aproximaciones como prueba.
Para transferir la constante a los arcos mayores se aplica la demostración de 98269a0b, secciones 3-4, con los nuevos exponentes y a lo sumo 12 factores. Congelar z,y en bloques de ancho X/log^4 X cuesta O(X/log^4 X+X^(1-alpha)) uniformemente: sólo cambian n divisibles por algún entero en las bandas de umbrales. Para q<=log^k X, todos los factores >=X^alpha son coprimos a q para X grande. Fijar todos excepto el mayor y aplicar Siegel-Walfisz en la última variable, con suma de recíprocos de los factores fijados O(1) y número de factores acotado, da el ahorro logarítmico arbitrario uniforme necesario en las clases. La suma de Ramanujan truncada S_P(N) difiere de S(N) en O(S(N)/k) por el argumento de momentos logarítmicos de la nota anterior. Elegir k suficientemente grande para absorber un error menor que 0.0005 M, y luego X grande; el signo negativo certificado da M_arcos+E<=-0.041 M. El arcos menores sigue siendo una integral exacta con p primo, no una suma sobre todos los enteros.
Como antes, Bessel y la cota de Vinogradov-Vaughan dan J<=0.039 M salvo O_A(X/log^A X) pares en [X,2X]. No garantizan que no haya excepción aislada.

## 4. Certificado ejecutado (Python 3, stdlib)
Sea A(s)=s f(s)/(2e^gamma), B(s)=s F(s)/(2e^gamma), A=0 en [1,2], B=1 en [1,3]. Las ecuaciones de retardo A'=B(s-1)/(s-1), B'=A(s-1)/(s-1), válidas respectivamente s>2 y s>3, implican monotonía. Para m=12000 y g escalada por 10^12, cada incremento de la malla tiene cota inferior g_inf[i-m]/(i+1-m) y superior g_sup[i+1-m]/(i-m). Redondear inferior/superior hacia fuera. Para la penalización cambiar t=1/2-alpha s, dando e^gamma int B(s)/[s(s0-s)] ds. Se usa el máximo de B y mínimo del denominador en cada celda; C_T es decreciente en su integrando y se encierra por sumas izquierda/derecha con series racionales para log. Para Buchstab se usa g(u)=u omega(u), g'=g(u-1)/(u-1), g=1 en [1,2]; el mismo esquema encierra omega en [0.561,0.562] para 8<=u<=13. En la integral de C_J todos los argumentos son >=(1-1/3)/(2/25)=25/3>8. Se utiliza 1.781<e^gamma<1.782.
```python
from fractions import Fraction as F
m=12000; S=10**12
Alo=[0]*(7*m+1); Ahi=Alo.copy(); Blo=Alo.copy(); Bhi=Alo.copy()
for i in range(m,3*m+1): Blo[i]=Bhi[i]=S
for i in range(2*m,7*m):
    Alo[i+1]=Alo[i]+Blo[i-m]//(i+1-m)
    Ahi[i+1]=Ahi[i]+(Bhi[i+1-m]+i-m-1)//(i-m)
    if i>=3*m:
        Blo[i+1]=Blo[i]+Alo[i-m]//(i+1-m)
        Bhi[i+1]=Bhi[i]+(Ahi[i+1-m]+i-m-1)//(i-m)
a=F(2,25); eta=F(1,3); theta=F(499,1000); s0=F(1,2)/a
start=int((F(1,2)-eta)/a*m); stop=int((F(1,2)-a)/a*m); s0i=int(s0*m)
assert start==((F(1,2)-eta)/a*m) and stop==((F(1,2)-a)/a*m)
I=0
for i in range(start,stop):
    d=min(i*(s0i-i),(i+1)*(s0i-i-1)); I+=(Bhi[i+1]*m+d-1)//d
I=F(I,S)
def log_bounds(x,k=20):
    v=(x-1)/(x+1); term=v; lo=F(0)
    for j in range(k):
        lo+=2*term/(2*j+1);term*=v*v
    return lo,lo+2*term/((2*k+1)*(1-v*v))
n=2048; h=(eta-a)/n; Cl=0; Cu=0
for i in range(n):
    t=a+i*h; v=h*log_bounds((1-t-eta)/eta,10)[1]/(t*(1-t)); Cu+=-((-v.numerator*S)//v.denominator)
    t+=h; v=h*log_bounds((1-t-eta)/eta,10)[0]/(t*(1-t)); Cl+=v.numerator*S//v.denominator
Cl=F(Cl,S); Cu=F(Cu,S)
bracket=2*F(Alo[s0i],S)/s0-I-a*Cu/theta
K=F(1781,1000)*bracket
assert bracket>0 and K>F(4137,100000)
L=[0]*(13*m+1); U=L.copy()
for i in range(m,2*m+1): L[i]=U[i]=S
for i in range(2*m,13*m):
    L[i+1]=L[i]+L[i-m]//(i+1-m)
    U[i+1]=U[i]+(U[i+1-m]+i-m-1)//(i-m)
assert all(1000*m*L[i]>=561*S*(i+1) and 1000*m*U[i+1]<=562*S*i for i in range(8*m,13*m))
Jupper=F(562,1000)/a-F(561,2000)/a*log_bounds(eta/a)[0]-Cl/2-2
assert Jupper<0
J=F(1781,1000)*a*Jupper
assert J < -F(415,10000)
print(float(K),float(J),float(K-J))
# 0.04137362436897532 -0.041508745339758304 0.08288236970873362
```
Se ejecutó el certificado con los mismos cálculos y asertos >0.040 y <-0.040; los asertos más fuertes escritos arriba se deducen directamente de las fracciones calculadas (no de redondeo hacia dentro).

## 5. Búsqueda externa y decisión
- Li y Liu, preprint condicional, noviembre/diciembre 2026: https://hexagonmath.org/2612.01076v1 . Proyección por caracteres impares y operador Hilbert-Schmidt. Requiere GRH más hipótesis espectral adicional, no adoptada aquí.
- Guo et al., 2 diciembre 2026: https://arxiv.org/abs/2612.04463 . Reporta 1+1.699998 para N grandes. Útil para explorar la geometría de semiprimos, no se usa como teorema demostrado en esta nota.
- Lichtman: https://arxiv.org/abs/2309.08522 . Mejoras de nivel de distribución con restricciones de coeficientes; no extrapolar automáticamente a la correlación puntual.
- H. Li, Z. Liu: https://arxiv.org/abs/2610.26756 . Cuarto momento y conjunto excepcional bajo hipótesis de ceros. No elimina excepciones.
- Sone y Olshanii: https://arxiv.org/abs/2610.38675 . Detección óptica proporcional al número de Goldbach, no una prueba de positividad.
- Qazaqzeh/Rawashdeh: https://arxiv.org/abs/2611.09007 . Reivindicación de prueba sin confirmación independiente; una cota superior O(N/log^2 N) por sí sola no establece positividad.
La selección alpha=2/25 proviene de explorar la separación K_lower-c_J, no de maximizar K_lower aisladamente. No se afirma óptimo global.

## 6. Blanco siguiente
Demostrar uniformemente R_menores(N)<=0.080 M(N) para esta nueva rama, conservando el p primo real. No basta mejorar una norma L2 ni la distribución de divisibilidad; el contramodelo de paridad anterior alerta sobre esa limitación. En particular, no se presenta el aumento del margen como una prueba de que la nueva cota puntual sea verdadera. Falta también, si se prueba el límite asintótico, obtener un umbral efectivo y cubrir el tramo finito restante. Goldbach permanece abierta.
