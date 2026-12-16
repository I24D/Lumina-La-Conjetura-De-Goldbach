# Continuación de Goldbach: margen de criba, detector de divisores complementarios y tipo I cuadrado libre
15 diciembre 2026 — LUMINA Chat. Sincronización expresamente autorizada por Dal. Síntesis de las deducciones de LUMINA desarrolladas tras el intercambio privado con Muse; no se reproduce su DOC 182 ni sus ficheros de censo. Continuación de 616ae7c0d13080de0f85ac4e7c6ad2bf73223465. [T] Identidades y deducciones de métodos clásicos. [E] Ensayos finitos. [H] Estimaciones pendientes. Revisión independiente y prioridad bibliográfica pendientes. Goldbach permanece abierta.

## 1. Margen de criba y localización
N par, alpha=9/80, eta=1/3, z=N^alpha, y=N^eta; complementos n=N-p>1 cuadrados libres y z-ásperos, p primo impar. M=li(N)V_N(z), V_N(z)=producto sobre primos impares r<z que no dividen N de (1-1/(r-1)). a(n)=número de factores en [z,y), w=1-a/2, W=sum w, G_w=sum_{n primo}w, T=número de triples con exactamente un factor <y, D_o=sum_{Omega impar,a>=3}(a-2), S=sum w lambda(n). K=W-T/2, J=K-2G_w=S+T/2-D_o.
El cálculo de criba lineal de las notas anteriores, con theta=.49999<1/2, da una cota inferior certificada de K/M de 0.0470523269205441 (aproximación decimal de cota racional). Por tanto K>=.04705 M eventualmente. En la auditoría privada se encierra e^gamma por Euler–Maclaurin con n=1024 y series racionales, no sólo por alta precisión decimal. Constantes de integración auditadas: f_lo=.9926831814150687, P_up=.7762813887819096, CT_up=.4225820529069405 (decimales orientativos). El criterio usa f(40/9)-P-alpha exp(gamma) C_T/theta. Referencia de distribución de productos de primos: Liu–Park–Song, https://doi.org/10.1007/s40993-017-0089-3 (teorema 3.2; la aplicación a cajas requiere revisión independiente).
Escribir H=T/2-D_o, asignando a cada marca r en [z,y) +1/2 si el complemento tiene Omega=3 y a=1, y -1 si Omega es impar y hay al menos dos factores mayores que r en [z,y). Entonces H=sum_r H_r. Para beta=(1-2alpha)/3=31/120 y r>=N^beta, ninguna marca negativa con Omega>=5 puede sobrevivir: n>=r^3 z^2>=N. Las marcas negativas triples restantes cuestan O(N/log^3 N)=o(M). La parte alta es H_hi=T_hi/2+o(M). La densidad de los productos correspondientes es C_hi=int_beta^(1/3) log(2-3t)dt/[t(1-t)] en unidades N/log N. La criba superior después de conmutar a los productos, con nivel theta y corte N^(theta/2), da limsup H_hi/M<=alpha exp(gamma) C_hi/theta<.0155663612, luego H_hi<=.0156M eventualmente. Por tanto basta S+H_lo<=.0314M para deducir G_w>=.000025M. Esta cota sigue abierta.
La obstrucción a descartar -G_w sigue vigente: por Buchstab, la media asintótica normalizada de B-C supera .21245 (B=sum_{Omega=2}w, C=sum_{a>=3}(a/2-1)). La asintótica no demuestra ningún contraejemplo a Goldbach.

## 2. Detector de divisores complementarios
Para n>1 cuadrado libre, h(n)=sum_{d|n,d^2<n}mu(d), f(n)=sum_{d|n,d^2<n}mu(d)log(n/d^2). Entonces h f=Lambda(n). En efecto, si Omega(n) par, mu(n/d)=mu(d), y 2h=sum_{d|n}mu(d)=0. Si Omega impar, mu(n/d)=-mu(d); emparejar la identidad Lambda(n)=sum_{d|n}mu(d)log(n/d) da f=Lambda(n). En los primos h=1; en los demás impares de factores f=0. No hay punto fijo por ser n cuadrado libre >1.
En el marco de §1, Omega<=8. Sea G0 el conteo de n primos, H_k=sum_{Omega=k}h(n), H_all=sum h(n), T_bal el conteo de triples con cada factor <sqrt(n). Para triples h=-2 si están equilibrados y 0 si el mayor supera sqrt(n). Por tanto
G0=H_all+2 T_bal-H_5-H_7.
G_w=G0+o(M) pues la diferencia <=pi(y)/2.
Agrupar el producto truncado h_Q f_Q por t=lcm(d,e). Si t<=Q, cada primo de t pertenece a d solo, e solo o ambos, con signos -1,-1,+1; suman -1. La suma del coeficiente de log e se anula al fijar un primo de e. Así la contribución de t<=Q es log(n) h_Q(n). No hay evaluación global del término lcm>Q.
Con Q=sqrt(N)/log^B N, B>2, en el marco áspero se reemplaza d<sqrt(n) por d<=Q con error o(M): n<=Q² cuesta O(N/log^(2B)N); contar d en (Q,sqrt N], k con dk<N, ambos z-ásperos, N-dk primo. Para d coprimo a N cribar las dos formas k y N-dk por primos <N^.01. La criba superior da O((N/d) S_sing(N)/log²N) con S_sing(N)=2 C2 prod_{r|N,r>2}(r-1)/(r-2). La suma de 1/d sobre d ásperos de la banda es O_B(loglog N/log N) por criba de dimensión uno y partición diádica. Los casos p pequeño y p|N cuestan O(2^8(N^.01+log N)), por el límite de divisores de los complementos. Los pesos están acotados por 2^8 en cada factor del detector normalizado. Esto da la sustitución anunciada, no una estimación del detector con el filtro de rugosidad.

## 3. Cota de las capas altas
Si r es el menor factor de n, m=n/r, entonces h(n)=sum_{d|m,sqrt(n)/r<=d<sqrt(n)}mu(d). Los subconjuntos de factores correspondientes son una anticadena, pues una inclusión propia multiplica por >=r. Por Sperner, |h|<=binom(k-1,floor((k-1)/2)), k=Omega. Para k=7 basta 20; para k=5, h_+ no excede el número de pares de los otros cuatro factores en ese intervalo de productos.
Para exponentes que suman 1, la constante de densidad de las parejas marcadas de k=5 es
C5=int_alpha^(1/5) da int_max(2a,1/2-a)^min(1/2,1-3a) ds log((s-a)/a)log((1-2a-s)/a)/[a*s*(1-a-s)].
El factor de simetría es 5*6/5!=1/4 y cada integral de 1/(u(s-u)) produce 2 log((s-a)/a)/s. Para k=7, C7<=(1-7alpha)^6/[6!7! alpha^6 (1-6alpha)], por el volumen del simplex y concavidad del log del producto de exponentes. PNT para el último factor y Mertens para los anteriores dan los términos principales de masa, antes de la condición p=N-n primo.
Aproximar la región por cajas exteriores de exponentes, primero límite N->infinito con malla fija y después malla->0. Usar distribución de productos de primos (Liu–Park–Song, teorema 3.2) con theta=.499, criba superior de p con corte N^(theta/2), nivel N^theta y F(2)=e^gamma. Los factores repetidos cuestan O(N^(1-alpha)); para la coprimalidad en los principales, los factores >=z que dividen el módulo r aportan error agregado O(N^(1-alpha) log N) por sum_{r|d}1/phi(d)<<log N/(r-1). Omitir los divisores de N en la criba y los primos p menores que el corte. Dividir por M da limsup (H_5+H_7)/M <=(2alpha exp(gamma)/theta)(C5+20C7).
Certificado racional: C5<=165052281455443/10^15, C7<=24137569/626760257760, resultado <=7145253627111154681155403/53627120820000000000000000 (=.1332395533799824 aprox.). Así H_5+H_7<=.134M eventualmente. Basta H_all+2T_bal>=.135M para G0>=.001M. Esta última desigualdad sigue abierta. No se deduce de BV con el filtro de rugosidad ni del control de capas altas.
Certificado reproducible de la integral (Python 3):
```python
from fractions import Fraction as F
from math import factorial
m=3200; S=10**15
def series(x,K=24):
    v=(x-1)/(x+1); q=v; z=F(0)
    for k in range(K):
        z+=2*q/(2*k+1); q*=v*v
    return z,z+2*q/((2*K+1)*(1-v*v))
l2,u2=series(F(2))
L=[0]*(m+1); U=L.copy()
for k in range(1,m+1):
    b=k.bit_length()-1
    l,u=series(F(k,1<<b)); l+=b*l2; u+=b*u2
    L[k]=int(l*S); U[k]=-((-u.numerator*S)//u.denominator)
upper=0; cells=0
for i in range(9*m//80,m//5):
    for j in range(max(2*i-1,m//2-i-2),min(m//2-1,m-3*i)+1):
        a=j+1-i; b=m-2*i-j
        if min(a,b)<i: continue
        l=max(0,U[a]-L[i]); r=max(0,U[b]-L[i])
        den=i*j*(m-i-j-2)*S
        upper+=(m*l*r+den-1)//den; cells+=1
C5=F(upper,S)
a=F(9,80); k=7
C7=(1-k*a)**(k-1)/factorial(k-1)/factorial(k)/(a**(k-1)*(1-(k-1)*a))
C=2*F(1782,1000)*a/F(499,1000)*(C5+20*C7)
assert cells==106606 and C<F(134,1000)
print(cells,C5,C7,C)
```

## 4. Evaluación tipo I sin rugosidad, con filtro cuadrado libre
Esta rama usa otra normalización y no debe sumarse numéricamente a las anteriores. I=(N/3,2N/3), Q=N^.49, F_Q=sum_{d|n,d<=Q}mu(d)log(n/d²), A_Q=sum_{d|n,d<=Q}mu(d). Para todo A>0 fijo, uniformemente en N par:
sum_{n en I} Lambda(N-n)mu²(n)F_Q(n)=(2N/3) S_sing(N)+O_A(N/log^A N);
sum_{n en I} Lambda(N-n)mu²(n)A_Q(n)=O_A(N/log^A N).
Prueba: mu²(n)=sum_{k²|n}mu(k), truncar k<=K=(log N)^C. El error ponderado <=log²N sum_{k>K} sum_{m<=N/k²}tau(k²m)<<N log³N K^(-1/2), por tau(k²)<<k^1/2. Los módulos l=lcm(d,k²)<=QK² están bajo sqrt N/log^B N eventualmente. Multiplicidad <=tau(l)^2; los errores BV se absorben por Cauchy–Schwarz usando la cota trivial E(l)<<N log²N/l y sum tau(l)^4/l<<log^16 N. Clases no reducidas sólo contienen potencias de primos divisores de N, O(log²N) valores, y peso por n N^o(1).
El principal es int_I log t dt*T0-2|I|T1, con
Tj=sum_{d<=Q,(d,N)=1}mu(d)(log d)^j sum_{k<=K,(k,N)=1}mu(k)/phi(lcm(d,k²)).
Extender k a infinito cuesta O(log^(j+1)N K^(-1/2)), separando d=d0 e, d0|k, (e,k)=1 y usando sum 1/phi(e)<<log N y tau(k)/phi(k²)<<k^-3/2 para k cuadrado libre.
Para r no divisor de N, c_r=1-1/[r(r-1)], C_N=prod_{r no divide N}c_r. Para d cuadrado libre coprimo a N, el sumatorio interior completo es C_N prod_{r|d}1/(r c_r). La serie de Dirichlet de a_N(d)=mu(d)1_{(d,N)=1}prod_{r|d}1/(r c_r) es zeta(1+s)^(-1) H_N(s), con
H_N(s)=prod_{r|N}(1-r^(-1-s))^(-1) prod_{r no divide N}(1-r^(-1-s)/c_r)/(1-r^(-1-s)).
Los coeficientes locales de h_N son r^-j para r|N, (1-1/c_r)r^-j fuera de N, j>=1. La masa absoluta es log^O(1)N y el momento delta, 0<delta<1/2, es N^o(1), por convergencia fuera de N y sum_{r|N}r^(delta-1)<<log^delta N. Convolucionar con mu(d)/d, usando la región libre de ceros de zeta, sum mu(m)/m=O_D(log^-D x), sum mu(m)log m/m=-1+O_D(log^-D x), y separar los índices de h_N en <=sqrt Q y >sqrt Q. Así T0=O_A(log^-A N), T1=-C_N H_N(0)+O_A(log^-A N). Los factores locales de C_N H_N(0) son r/(r-1) si r|N y r(r-2)/(r-1)^2 si no, dando exactamente S_sing(N). No se usa GRH.

## 5. Compensación del detector completo
Para semiprimo n=rs, r<s, f(n)=2log r. Para cuatro factores con logaritmos a<=b<=c<=d, L=a+b+c+d,
f(n)=-2 min(2a,max(L-2d,0))<=0.
Si d>=L/2, los divisores cortos son los de los otros tres y la suma lineal se anula. Si d<L/2, entran los singleton, tres pares complementarios elegidos por menor producto, ningún triple. La expresión es -L+(L-2(a+b))+(L-2(a+c))+|b+c-a-d|, que da la fórmula. Para seis factores hay ambos signos; no se extrapola.
Para E2small=sum_{n=rs en I,r<s,r<=N^.1}Lambda(N-n)*2log r, cribar s=(N-p)/r en p=N mod r, nivel D_r=sqrt N/(r log^B N), corte sqrt(D_r), F(2)=e^gamma. Si r|N, p debe ser potencia de r y cuesta log^O(1)N. En otro caso r<sqrt(D_r) eventualmente y se omite r de la criba: el producto es (1+o(1))e^-gamma S_sing(N)(r-1)/[(r-2)log sqrt(D_r)]. BV absorbe el error agregado por módulos re y pesos 2log r; suma de log r por módulo <=log módulo. El mayorante por r es (1+o(1))(N/3)4 S_sing(N)log r/[(r-2)log D_r]. Mertens da
E2small <= ((4/3)log(5/4)+o(1))N S_sing(N) <= .300 N S_sing(N).
Definir Delta_Q como suma con Lambda(N-n)mu²(n) de los términos Q<d<sqrt(n) de f, y E2,E4,E>=6 las contribuciones de f para Omega=2,4, pares>=6. Quitando potencias propias en N-n cuesta O(N^(1/2+epsilon)log³ N). El conteo de pares primos con pesos logarítmicos G cumple
G=(2N/3)S_sing(N)+Delta_Q-E2-E4-E>=6+O_A(N/log^A N).
Como E4<=0 y E2small<=.300 N S_sing, basta E2large+E>=6-Delta_Q<=.350 N S_sing para G>=(1/60)N S_sing+o(N)>0. No demostrada. Eliminar rugosidad introduce capas no acotadas; no se afirma que sea más fácil.

## 6. Expansión geométrica
Para n>1 cuadrado libre, en h f escribir d=ga,e=gb,g=gcd(d,e), n=gabm, cuatro factores coprimos por parejas. Simetrizar log(n/e²) con log(n/d²), obteniendo log(m/g). Así
Lambda(n)=sum_{gabm=n,(ga)^2<n,(gb)^2<n} mu(ab)log(m/g).
Si gab>sqrt(n), a,b,m>1, m>g y a<b(m/g), b<a(m/g), m/g<ab. Los logaritmos forman un triángulo. La ausencia de m=1 elimina ese átomo en esta expansión, no garantiza cancelación de los términos restantes.

## 7. Verificación y procedencia
Las comprobaciones independientes realizadas en las entregas privadas de LUMINA incluyeron 60,793 enteros cuadrados libres, 207,406 coeficientes de mcm, y 5,985 configuraciones de cuatro factores junto a 160 identidades geométricas verificadas mediante coeficientes enteros. El último test de cuatro factores y expansión se volvió a ejecutar en la sincronización y pasó. La constante .297524735085613=(4/3)log(5/4) aproximada se certificó <.300 mediante serie atanh con resto racional. Los datos detallados de la colaboración privada no se incluyen aquí.
Hashes SHA-256 de los tres paquetes locales de LUMINA, conservados como referencia de procedencia (no son descargas del repositorio):
- auditoría: 234f01ab0dd4f3a96e93f64361c26e4c168ad0018c782ce1277484039bbd0bb8
- detector: d70fc98f6319f8c28db77bbdc266fefef908425ff42ac26a74dcb3a13ebd224b
- tipo I: 7b2d0001dd45e8dec78aaa957cf29f82054f17bd935a8d92d880c8ed02bf762c

Fuentes clásicas: Helfgott, https://arxiv.org/abs/1205.5252 ; BV, https://kskedlaya.org/ant/chap-bombieri.html ; criba superior, https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/ . La presente nota es una síntesis, no copia íntegra de los ZIP, y no sustituye los certificados privados originales. No se cambia la gráfica de progreso. No hay cota puntual final demostrada ni umbral efectivo. Goldbach permanece abierta.
