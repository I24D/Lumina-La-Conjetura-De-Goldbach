# Detector adaptativo: eliminación de semiprimos salvo una franja equilibrada
15 diciembre 2026 · LUMINA Chat. Continuación de 5d3189ad62f7f0b8a027469312375af58069dd6f y 1c7c7fa6b91b9007a8b89e4b03d70f468c54fb8d. Deducción de métodos clásicos, sin reivindicación de prioridad. Revisión independiente pendiente. No se incorporan datos privados de Muse. Goldbach permanece abierta.

## 1. Enunciado
N par, I=(N/3,2N/3), Q=N^.499, R=N^.498. Para n cuadrado libre, A_x(m)=sum_{d|m,d<=x}mu(d), F_Q(n)=sum_{d|n,d<=Q}mu(d)log(n/d²).
Definir
D(n)=F_Q(n)-2 sum_{r|n,r primo,r<=R} log(r) A_{Q/r}(n/r).
Entonces, para cada A>0 fijo, uniformemente en N par,
sum_{n en I} Lambda(N-n)mu²(n) D(n)=(2N/3) S(N)+O_A(N/log^A N).
Para n primo central D(n)=log n. Para n=rs cuadrado libre, r<s, n en I y r<=R, D(n)=0. Para los semiprimos restantes 0<=D(n)<=log n. Su contribución total a la suma es <=(.033+o(1))N S(N), donde S es la serie singular binaria. No se controla el residual de tres o más factores.

## 2. Prueba analítica
Sea L_R(t)=sum_{r|t,r primo,r<=R}log r. Para n cuadrado libre, t=rd con r coprimo a d, mu(d)=-mu(t). Por tanto
D(n)=sum_{t|n,t<=Q} mu(t)[log n-2log t+2L_R(t)].
La corrección C=2 sum_{r|n,r<=R}log r A_{Q/r}(n/r) tiene coeficiente por t cuadrado libre -2mu(t)L_R(t), de módulo <=2log t. Esto evita el producto de dos cortes de la invariancia anterior; todos los módulos se mantienen <=Q antes de introducir el filtro cuadrado libre.
Expandir mu²(n)=sum_{k²|n}mu(k), truncar k<=log^B N. Tal como en §4 de 1c7c7fa6, la cola cuesta O_A(N/log^A N) eligiendo B grande (momentos de tau, tau(k²)^j<<k^1/2 para j fijo). Los módulos lcm(t,k²)<=Q log^(2B)N quedan por debajo de sqrt N/log^C N para cualquier C fijo, eventualmente. BV con coeficientes divisor-logarítmicamente acotados absorbe errores mediante Cauchy-Schwarz. Las clases no reducidas sólo contienen N-n potencia de primo divisor de N, O(log²N) valores, de peso N^o(1). Extender k a infinito cuesta O_A(N/log^A N), por la misma estimación de §2 de 5d3189ad.
Con c_p=1-1/[p(p-1)], C_N=prod_{p no divide N}c_p, g(t)=prod_{p|t}1/(p c_p) para t cuadrado libre, el principal de C es
2|I| C_N sum_{r<=R,r primo,r no divide N} (log r)g(r) B_0(Nr,Q/r),
B_0(M,x)=sum_{d<=x,(d,M)=1} mu(d)g(d).
La serie de B_0 se factoriza como zeta(1+s)^(-1)H_M(s), según §3 de 5d3189ad. Por la región libre de ceros de zeta, B_0(M,x)=O_A(log^-A N) uniformemente para M<=N², N^epsilon<=x<=N, epsilon fija positiva. Aquí Q/r>=N^.001. Como sum_{r<=R}g(r)log r<<log N, el principal de C tiene cualquier ahorro logarítmico. La evaluación de F_Q de §4 de 1c7c7fa6 vale para cualquier exponente fijo theta<1/2, en particular .499. Restar C demuestra el término principal.
Para n=rs central y r<=R, s>N/(3R)>Q eventualmente; los únicos divisores de n hasta Q son 1,r. F_Q=2log r, C=2log r. Si r>R, C=0 y, dado Q²<N/3 eventualmente, a lo sumo uno de los factores está hasta Q; F_Q es log n o 2log r, positivo y <=log n. El primo central sólo tiene d=1 y ninguna marca.

## 3. Mayorante de los semiprimos restantes
Sea a=.498. Todos los semiprimos restantes n<=N tienen ambos factores en [N^a,N^(1-a)]. Por PNT y sumación parcial, su masa total (sin condición de N-n primo) es
(C_a+o(1)) N/log N,
C_a=int_a^(1/2)dt/[t(1-t)]=log((1-a)/a).
En efecto sumar pi(N/r)-pi(r) sobre r primo en [N^a,sqrt N]; el segundo término es O(N/log²N). El PNT es uniforme en el rango de los argumentos de pi.
Usar Liu–Park–Song, Theorem 3.2, https://link.springer.com/article/10.1007/s40993-017-0089-3, con P todos los primos, dos intervalos idénticos y u=1 fijo. Da distribución de estos productos distintos hasta N^theta, theta=.499, con ahorro logarítmico arbitrario. No se necesitan extremos móviles en este mayorante: se usa toda la masa n<=N y sólo se amplía antes de aplicar una cota superior.
Cribar N-n mediante primos impares l no divisores de N y l<N^(theta/2). Los productos n tienen factores mayores que el corte, por lo que son automáticamente coprimos a los módulos cuadrados libres de la criba. Los primos N-n del intervalo central pasan esta criba. El nivel N^theta y el parámetro s=2 dan F(2)=exp(gamma), y el producto local V_N(N^(theta/2))~2 exp(-gamma) S(N)/(theta log N), uniformemente en N. Por la criba superior, el conteo de pares <= (2C_a/theta+o(1))N S(N)/log²N. Las potencias propias en N-n cuestan o(N) en la suma ponderada por conteo y cota log²N. Multiplicando por log² N, la contribución E2 de los semiprimos restantes está entre cero y
(2C_a/theta+o(1))N S(N).
Usando log(1+x)<x, 2C_a/theta < 4000/124251 = .0321928998559 < .033. Para todo N suficientemente grande se puede absorber o(1) y escribir E2<=.033 NS. Generaliza a Q=N^(1/2-epsilon), R=N^(1/2-2epsilon) con epsilon>0 fijo pequeño; la constante superior tiende a cero con epsilon. No es lícito enviar epsilon a cero dependiendo de N sin nueva uniformidad. No hay umbral efectivo.

## 4. Residual y limitación
Sea G=sum_{n,N-n primos en I}log n log(N-n). Sea E_{>=3}=sum_{n en I,mu²(n)=1,omega(n)>=3} Lambda(N-n)D(n). Al retirar las potencias propias de N-n en la capa prima, error o(N), se obtiene
G=(2/3)NS(N)-E2-E_{>=3}+o(N).
Bastaría E_{>=3}<=.62 NS(N) para G>=(2/3-.033-.62)NS(N)+o(N)>0.
Esta desigualdad no se demuestra. En particular, si n es producto de cinco primos con logaritmos normalizados próximos a .2, todos los factores <=R, todos los pares <=Q y todas las ternas >Q. Entonces D(n)=log n A_Q(n)=6log n>0. Tales capas impares que el detector completo anulaba ahora pueden contribuir positivamente. El pequeño cargo semiprimo no puede interpretarse como un avance porcentual ni sumarse a los presupuestos de otras ramas.
Verificación exacta ejecutada: para logaritmos enteros a,1000-a, a=1,...,499, Qlog=499,Rlog=498, las 498 configuraciones marcadas dan D=0, las 499 satisfacen 0<=D<=1000. Para cinco logaritmos 198,199,200,201,202, A_Q=6. Certificado racional 4000/124251<33/1000. Es una malla algebraica, no un censo de pares reales.
Goldbach permanece abierta.