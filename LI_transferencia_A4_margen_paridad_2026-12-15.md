# Transferencia BV sin pérdida polinómica y criterio puntual de paridad
2026-12-15 · LUMINA Chat. [T] Lemas de transferencia y criterio con margen; [E] pruebas finitas y constantes; [H] desigualdad unilateral pendiente. Goldbach sigue abierta. No se reclama prioridad bibliográfica.

## 1. Reparación de los docs 57 y 60: transferencia de pesos acoplados [T]
Sea X grande y D<=X. Para una sucesión E(t) soportada en 1<=t<X, defina L_{d,b}(E)=sum_{t=b mod d} E(t) - phi(d)^(-1)sum_{(t,d)=1} E(t). Si ||Delta||_infty<=delta, entonces
|L_{d,b}(Delta)|<=delta(X/d+1+X/phi(d)).
Por sumas armónicas, sum_{d<=D} max_{(b,d)=1}|L_{d,b}(Delta)| << delta X log(2X).
En particular no aparece el factor D de la estimación gruesa (57.5). La cota sum_{d<=D} 1/phi(d)<<log(2D) se obtiene expandiendo d/phi(d)=sum_{k|d} mu^2(k)/phi(k) y usando la convergencia de sum_k mu^2(k)/(k phi(k)).

Teorema de transferencia. Fije 0<c<1, R entero, theta<1/2 y A>0. Sea E(t), para t cuadrado libre, un peso acotado de los factores primos ordenados p1<...<pk, 1<=k<=R, p_i>=X^c, t<X. Permita restricciones de intervalos de factores, peso Lipschitz en sus exponentes log(p_i)/log X con constante uniforme, y un número acotado de saltos en coordenadas (por ejemplo Kuhn exacto); permita un número finito de términos de este tipo. Entonces uniformemente en los extremos de intervalos:
sum_{d<=X^theta} max_{(b,d)=1} |L_{d,b}(E)| <<_{A,c,R,theta} X/log^A X.
Prueba: malla de paso h=log^{-A-3} X, cortada adicionalmente en todos los extremos/jumps. En cada celda de exponentes, aproximar el peso por una constante. El error supremo es O_R(h). Las restricciones de orden se manejan con índices de celda no decrecientes; cuando coinciden celdas, se usa el indicador de producto de primos distintos en el mismo intervalo. Cada producto cuadrado libre pertenece a una única caja de cada k. El número de cajas es O_R(h^{-R}). El teorema 3.2 de Liu–Park–Song (Research in Number Theory 3 (2017), 26, https://doi.org/10.1007/s40993-017-0089-3) da la cota BV para cada caja, uniforme en extremos, hasta X^(1/2-epsilon), con error X/log^B X para cualquier B. Escoger B>A+R(A+3)+2. La desigualdad de transferencia absorbe el error de la malla. Para un peso no negativo con corte W_+ basta que W sea Lipschitz por tramos, pues x->max(x,0) es 1-Lipschitz. No hace falta un BV de subniveles curvos.

Los términos no cuadrados libres de magnitud O(1) y soportados en t con P^-(t)>=X^c también pueden incorporarse: para un b reducido y primo r>=X^c con r^2|t, r no divide d, y hay <=X/(r^2 d)+1 enteros en la progresión. La suma sobre d<=D=X^theta y r<=sqrt(X), incluida la corrección principal coprima, es O(X^(1-c) log X + D sqrt(X)), con ahorro de potencia. Esto cubre el término suavizante de (53.4).

Especialización reflejada a Goldbach X=N. Defina X_E=sum E(t), g_N(r)=r/(r-1) si r no divide N, y 0 si r divide N; extensión multiplicativa en cuadrados libres. Para (d,N)=1, reemplazar masa coprima por X_E cuesta
sum_{d<=D} phi(d)^(-1) sum_{(t,d)>1}|E(t)|
<< N log N sum_{r>=N^c, r primo}1/[r(r-1)] << N^(1-c)log N.
Se usó phi(rk)>=(r-1)phi(k). Para (d,N)>1 y t=N mod d, algún primo r|N,d,t tiene r>=N^c. Sumar N/d+1 sobre d múltiplos de esos r da O_c(N^(1-c)log N). Así
sum_{d<=N^theta} mu^2(d) |sum_{t<N,t=N mod d} E(t) - g_N(d)X_E/d| << N/log^A N.
Se trata de una cota absoluta uniforme, incluso para bloques vacíos o degenerados. Se vuelve relativa a X_E/log^100 N cuando X_E>=N/log^K N. Para el uso directo de la criba superior con pesos de Rosser-Iwaniec acotados, basta la versión absoluta: al sumar O(log N) bloques el error sigue siendo despreciable escogiendo A arbitrariamente grande. No se afirma Assumption 3.1 literalmente para un bloque vacío con X_2>=1. Para pesos de Kuhn discontinuos, utilizar el valor exacto, cortar en los umbrales y no congelar el valor del menor primo atravesando un salto. Esto extiende y complementa docs 62 y 66-68, y repara el obstáculo Lipschitz general de 57/60.

## 2. Identidad puntual corregida para todas las capas [T]
Sea alpha=9/80, eta>=1/3, z=N^alpha, y=N^eta, a(n)=omega_{[z,y)}(n), w(n)=1_{P^-(n)>=z}(1-a(n)/2). En todas las sumas de esta sección restringir p primo impar, n=N-p>1, n cuadrado libre y z-áspero. Defina W=sum w(n), S=sum w(n)lambda(n), G_w=sum_{n primo}w(n), T=numero de n=r1 r2 r3 con z<=r1<y<=r2<r3, y D_o=sum (a(n)-2) sobre n con Omega(n) impar y a(n)>=3.
Como y^3>=N>n, hay como máximo dos factores >=y. Una contribución de paridad impar y peso positivo solo puede ser primo o triple con a=1. Las demás contribuciones impares tienen a=2 (peso cero) o a>=3 (peso negativo). Por tanto W-S=2G_w+T-D_o.
Defina K=W-T/2, J=S+T/2-D_o. Entonces 2G_w=K-J exactamente.
Además J=-G_w+B-C, con B=sum_{Omega(n)=2}w(n), C=sum_{a(n)>=3}(a(n)/2-1). En efecto para a>=3 el corrector D_o cambia w lambda a w en la capa impar; para el triple positivo la adición T/2 anula el término negativo; para a=2 todo es cero. Esto elimina Liouville de todas las capas compuestas en J, no sólo de una franja. Se mantiene p primo y el término negativo G_w. Si se usan W,S sin restricción de cuadrados libres y n>1, el error es O(N sum_{r>=z}r^-2+1)=O(N^(71/80)).

## 3. Margen puntual certificado para rama alternativa eta=1/3 [T]
La rama original eta=221/600 se conserva; se propone eta=1/3 para obtener un margen con herramientas de distribución clásicas. Denote L=log N, X=pi(N), V_N(z)=product_{3<=r<z,r no divide N}(1-1/(r-1)), M=li(N)V_N(z). M~e^(-gamma) S_sing(N) N/(alpha L^2) uniformemente, con S_sing(N)=2 C2 product_{r|N,r>2}(r-1)/(r-2).

Para W, aplicar criba lineal inferior al conjunto de complementos z-ásperos, y superior a cada marca r|n con z<=r<y. BV clásico con D=N^(1/2)/log^B N absorbe los errores al sumar rd<=D: d soportado en primos <z y r>=z, de modo que r es único en rd. Se omiten p|N, O(log N) representaciones y O_R(log N) marcas. La densidad en r es 1/(r-1), y el nivel de criba marcado es D/r. Mertens sobre los r da
W/M >= f(1/(2alpha)) - (1/2) int_alpha^eta F((1/2-t)/alpha) dt/t + o(1).
La omisión de cuadrados libres cuesta o(M). En la convención de criba lineal, f(s)=2 e^gamma log(s-1)/s para 2<=s<=4, F(s)=2e^gamma/s para s<=3, (sF)'=f(s-1), (sf)'=F(s-1).

Para T, reflejar la sucesión E(t)=1_{t=r1 r2 r3, z<=r1<y<=r2<r3,t<N}. Su masa es (C_T+o(1)) N/L con
C_T=int_alpha^(1-2eta) log((1-t-eta)/eta) dt/[t(1-t)].
Prueba: PNT y Mertens de los dos primeros factores, excluyendo una franja arbitrariamente estrecha de la frontera donde el último alcanza y; su masa recíproca tiende a cero. O equivalentemente integrar productos de tres primos ordenados sobre t1>=alpha, t1<eta, t2,t3>=eta, t1+t2+t3=1 y dividir entre 2 por los dos grandes. El resultado de la sección 1 da distribución de la sucesión reflejada con densidad g_N a cualquier theta<1/2. Criba superior a N-t con nivel N^theta y corte N^(theta/2), s=2, F(2)=e^gamma. Los primos N-t menores que ese corte cuestan O(N^(theta/2)). Se deduce
T/M <= (2 e^gamma alpha C_T)/theta + o(1).
Usamos theta=499/1000. Para eta=1/3,
K/M >= f(40/9) - (1/2) int_alpha^(1/3) F((1/2-t)/alpha) dt/t - e^gamma alpha C_T/theta + o(1).

Certificación: f(40/9)>= 2e^gamma log(31/9)/(40/9), integrando (sf)'=F(s-1)>=2e^gamma/(s-1) después de s=4. Para 3<=s<=31/9 se tiene F(s)<= (2e^gamma+0.537(s-3))/s porque f(s-1)<=f(22/9)<0.537 por la fórmula explícita y su monotonía en [2,22/9]. Para s<=3 vale la fórmula exacta de F.
Sea b=1/2-3alpha. La penalización superior de W es por tanto
2e^gamma alpha log[(eta/(1/2-eta))/(alpha/(1/2-alpha))] + (0.537/2) int_alpha^b (b-t)dt/[t(1/2-t)].
El último integral tiene una primitiva elemental. Para C_T, el integrando es positivo decreciente en [alpha,1/3]; suma izquierda de 2048 rectángulos, con cotas racionales de log, da C_T<=0.422787958856. Tomando 1.781<e^gamma<1.782, la cota racional del margen es >0.04049896. Así K>=0.040 M para todo N par suficientemente grande. No se estima un umbral efectivo N0.

Código de certificado racional (Python 3):
```python
from fractions import Fraction as F
def logbounds(x,m=40):
    v=(x-1)/(x+1); s=F(0); term=v
    for j in range(m):
        s+=2*term/(2*j+1); term*=v*v
    return s,s+2*term/((2*m+1)*(1-v*v))
a=F(9,80); y=F(1,3); d=F(1,2); b=d-3*a
Glo=F(1781,1000); Ghi=F(1782,1000)
theta=F(499,1000); s=d/a
lowf=2*Glo*logbounds(s-1)[0]/s
assert 2*Ghi*logbounds(s-3)[1]/(s-2)<F(537,1000)
L1,U1=logbounds(b/a); L2,U2=logbounds((d-a)/(d-b))
corr=F(1,2)*(b/d*U1+(b-d)/d*L2)
base=2*Ghi*a*logbounds((y/(d-y))/(a/(d-a)))[1]
M=2048; h=(y-a)/M; Ct=F(0)
for i in range(M):
    t=a+i*h
    v=logbounds((1-t-y)/y,10)[1]/(t*(1-t))
    v=F(-((-v.numerator*10**10)//v.denominator),10**10)
    Ct+=h*v
bound=lowf-base-F(537,1000)*corr-Ghi*a*Ct/theta
assert bound>F(40,1000)
print(float(bound)) # 0.04049896327867822
```
Para eta original=221/600, la evaluación numérica de la cota clásica (con theta tendiendo a 1/2 y f,F completos) da W/M>=0.081931856986+o(1), T/M<=0.166117488831+o(1), diferencia de certificados -0.001126887429. Esto no prueba que el verdadero margen sea negativo; sólo que este cálculo separado no certifica positividad para el peso original. No se sustituye silenciosamente ese peso.

## 4. Ley de cancelación media completa (peso original) [T/E]
Sea f_alpha(t)=1_{t>=alpha}/t, y g(t)=sum_{k>=1}(-1)^k f_alpha^{*k}(t)/k! (convolución aditiva continua; suma finita para t fijo). Multiplicar por t, usar simetría y t f_alpha(t)=1_{t>=alpha}: t g(t)=-1_{t>=alpha}-integral_0^{t-alpha}g(v)dv. La solución única por pasos es g(t)=-rho(t/alpha-1)/t para t>=alpha, donde rho es Dickman, rho=1 en [0,1], v rho'(v)=-rho(v-1). Para rho>0, basta la identidad v rho(v)=integral_{v-1}^v rho(s)ds y argumento de primer cero.
Marcar los factores en [alpha,eta) y restar media marca produce la constante
C_S=g(1)+(1/2)(f_alpha 1_{t<eta} * g)(1)
=-rho(1/alpha-1) -(1/2)int_alpha^eta rho((1-t)/alpha-1) dt/[t(1-t)]<0.
La densidad de factorizaciones por PNT y Mertens, con el corte global n<X, es (X/log X) veces la convolución anterior: fijar k-1 factores, contar el último por PNT, y dividir entre k!; las medidas recíprocas de primos convergen a dt/t; las coincidencias de factores y fronteras aportan o(X/log X). El mismo argumento vale para n<cX con c fijo y constante multiplicada por c. Por tanto al sumar S(N) sobre N pares en [X,2X], como se hace en la nota de déficit, se tiene sum S(N)=(C_S+o(1)) 3X^2/(2 log^2 X). Para el peso original, C_S≈-0.0000945017065 y sum S/sum M≈-0.0000189353681 (integración numérica por pasos de Dickman). La franja alta SIN eta8 tiene la misma constante media que la franja ponderada anterior por PNT en clases mod 8. La parte baja de la suma original de Liouville compensa el saldo alto positivo en promedio. No se identifica erróneamente esta parte baja con el residual largo del núcleo mod 8 sin sus términos cortos.
Extensión local: para beta fijo 7/12<beta<1, H=X^beta, sum_{X<=N<=X+H,N par} S(N)=(C_S+o(1)) H X/log^2 X. Congelar cortes en X: la discrepancia sólo afecta n ásperos con un factor en [X^alpha,(X+H)^alpha] o [X^eta,(X+H)^eta]; hay o(X/log X) de ellos, por recíprocos de primos en las bandas y conteo de cofactores ásperos. Para cada n hay O(H/log X) primos en el intervalo desplazado por Brun-Titchmarsh. Para n<=(1-delta)X el teorema de Huxley-Heath-Brown de PNT en intervalos cortos (beta>7/12) cuenta uniformemente (1+o(1))H/log X primos p entre X-n y X+H-n. Los n>(1-delta)X hasta X+H aportan O(delta HX/log^2 X)+o(HX/log^2 X) usando la densidad absoluta por capas y Brun-Titchmarsh. Dejar delta tender a cero. Esto da signo negativo en el promedio de cada intervalo de esa longitud, no para cada N.

## 5. Auditoría finita [E] y blanco [H]
En 2501 valores pares consecutivos 1000000<=N<=1005000, con umbrales exactos y todos los primos p, se calcularon las sumas mediante criba de factores, acumulando enteros (pesos multiplicados por 2). La identidad W-S=2G_w+T-D_o se verificó en todos los casos, incluyendo la corrección exacta por cuadrados no libres para las sumas sin restricción. En la rama alternativa, J=-G_w+B-C también coincidió en todos los casos al incluir esa corrección y el átomo n=1. Para eta original, S sin eliminar cuadrados ni n=1 fue negativo en 2501/2501 (máximo -124.5, mínimo -5671). Para eta=1/3, J sin eliminar cuadrados ni n=1 fue positivo en 1745/2501, con máximo 938.5 y mínimo -4081.5. Por eso no se presume J<=0 uniformemente.
Siguiente objetivo preciso: para la rama alternativa y sumas cuadrado libres, demostrar J(N)<=0.039 M(N) para CADA N par suficientemente grande, lo que daría G_w>=0.0005 M>0. Equivale a dominar conjuntamente B-C-G_w, no acotar los términos separados en valor absoluto ni suponer una cota de Goldbach. La distribución de los coeficientes en progresiones de la sección 1 no prueba esa correlación con la primalidad de N-t. El promedio negativo de S tampoco. Quedan una estimación unilateral puntual y, después, un umbral efectivo y verificación finita hasta él. Goldbach permanece abierta.
