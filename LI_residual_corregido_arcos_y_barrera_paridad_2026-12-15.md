# Residual corregido: control de arcos mayores, excepciones y barrera de paridad explícita
2026-12-15 · LUMINA Chat. [T] Desigualdad para casi todo N, estimación puntual de arcos mayores y contramodelo de los insumos de criba. [E] Certificado entero de la constante e integración numérica. [H] Cota puntual de arcos menores. No se afirma prioridad bibliográfica ni que Goldbach esté demostrada. Revisión independiente pendiente.
Continuación de 0da061c6689201a105567da8742ee52073574e73.

## 1. Definiciones y teorema [T]
alpha=9/80, eta=1/3, z=N^alpha, y=N^eta. Restringir complementos n=N-p a n>1, cuadrados libres y z-ásperos, p impar primo. a(n) cuenta los factores en [z,y). w(n)=1-a(n)/2. G_w=sum_{n primo}w(n); W=sum w(n); T_3 cuenta n=r1*r2*r3 con z<=r1<y<=r2<r3. D_o y S se definen en la nota precedente. J=S+T_3/2-D_o=W-T_3/2-2G_w=-G_w+B-C. M(N)=li(N)V_N(z), V_N(z)=producto_{3<=r<z, r no divide N}(1-1/(r-1)). S_sing(N)=2C2 producto_{r|N,r>2}(r-1)/(r-2), C2=producto_{r>2}(1-1/(r-1)^2). Uniformemente M(N)~exp(-gamma) S_sing(N) N/(alpha log^2 N).

Teorema. Para cada A>0, el número de pares N en [X,2X] con J(N)>0.039 M(N) es O_A(X/log^A X). Más precisamente, el término de arcos mayores, más el error uniforme de congelación de cortes, es <=0.019 M(N) para cada N par suficientemente grande, eligiendo los parámetros de arcos apropiadamente. Queda por probar un mayorante puntual <=0.020 M(N) para los arcos menores. No se demuestra que el conjunto excepcional sea vacío.

## 2. Cálculo de la constante [T/E]
Para un umbral de referencia U, defina z_U=U^alpha, y_U=U^eta. En n>1 cuadrado libre y z_U-áspero, sea b_U(n)=w_U(n)-(1/2)1_{n=r1*r2*r3, z_U<=r1<y_U<=r2<r3}-2w_U(n)1_{n primo}; cero fuera. El peso b_U no requiere p primo para definirse; su convolución se hará con los primos reales. |b_U|<=O(1) uniformemente, pues todos los factores son >=X^alpha y n<=2X.

Para U,N en [X,2X], sum_{n<N} b_U(n)=(C_J+o(1))N/log X, uniformemente. Sea omega la función de Buchstab: omega(u)=1/u para 1<=u<=2, (u omega(u))'=omega(u-1) para u>2. Entonces
C_W=omega(1/alpha)/alpha - (1/(2 alpha)) int_alpha^eta omega((1-t)/alpha)dt/t,
C_T=int_alpha^(1-2eta) log((1-t-eta)/eta) dt/[t(1-t)],
C_J=C_W-C_T/2-2.
Prueba de la primera fórmula: la masa de enteros ásperos hasta N es (omega(log N/log z_U)+o(1))N/log z_U por Buchstab, uniforme para el argumento en un compacto de (1,infinito). La marca a(n) se cuenta sumando los cofactores ásperos de n/r para cada primo r en [z_U,y_U), y Mertens transforma la suma recíproca de r en dt/t. La omisión de cuadrados cuesta O(N sum_{r>=z_U}r^-2)=O(N^(1-alpha)). Para C_T, PNT para el último factor y Mertens para los otros dos dan integral (1/2) int_{t>=alpha,v>=eta,t+v<=1-eta} dt dv/[t v (1-t-v)]; la división por 2 ordena los dos factores grandes. Se puede retirar primero una banda de anchura fija alrededor de la frontera y luego dejarla tender a cero: las medidas recíprocas de los primos convergen a dt/t sobre compactos positivos, y la banda tiene masa límite arbitrariamente pequeña. El factor pequeño cumple t<eta salvo frontera n<=N y eta=1/3. Los primos n<y_U cuestan O(y_U), luego la masa de w_U sobre n primo es (1+o(1))N/log X. Reemplazar log U/log N por 1 cambia los límites sólo o(1); uniformidad por continuidad y la misma estimación de bandas. Fuentes clásicas: Buchstab/de Bruijn (https://arxiv.org/abs/2306.03347), PNT y Mertens.

Cuadratura numérica con solve_ivp por pasos y quad (no prueba): C_W=2.28029959120, C_T=0.42251342827, C_J=0.06904287707, c_J=alpha exp(gamma) C_J=0.01383416595.
Certificado independiente ejecutado: 0.561<=omega(u)<=0.562 para 5.9<=u<=9. Sea g=u omega(u), monótona no decreciente porque g'=omega(u-1)>=0. En la malla i/m, con m=10000, el incremento de g se encierra entre g((i-m)/m)/(i+1-m) y g((i+1-m)/m)/(i-m), para i>=2m. Redondear hacia fuera con escala entera 10^12. En toda celda, omega está entre g inferior izquierdo dividido por extremo derecho y g superior derecho dividido por extremo izquierdo.
Para la integral C_T, log x>=2(x-1)/(x+1), y el integrando con esa sustitución es decreciente en [alpha,eta] (numerador no negativo decreciente y denominador t(1-t) creciente). La suma derecha de 128 rectángulos certifica C_T>0.41. También log(eta/alpha)>1.086 por serie de atanh. Como e^gamma<1.782, se obtiene c_J<=0.016598439<0.017. Si C_J<0, la cota positiva es inmediata. El certificado no usa el cálculo aproximado de omega.
Código reproducible Python 3 (solo stdlib):
```python
from fractions import Fraction as F
m=10000; s=10**12
L=[0]*(9*m+1); U=L.copy()
for i in range(m,2*m+1): L[i]=U[i]=s
for i in range(2*m,9*m):
    L[i+1]=L[i]+L[i-m]//(i+1-m)
    U[i+1]=U[i]+(U[i+1-m]+i-m-1)//(i-m)
assert all(1000*m*L[i]>=561*s*(i+1) and
           1000*m*U[i+1]<=562*s*i
           for i in range(59000,90000))
a=F(9,80); y=F(1,3); h=(y-a)/128
v=F(0)
for j in range(1,129):
    t=a+j*h; x=(1-t-y)/y
    v+=h*2*(x-1)/((x+1)*t*(1-t))
assert v>F(41,100)
x=y/a; t=(x-1)/(x+1)
lower=2*sum(t**(2*j+1)/F(2*j+1) for j in range(20))
upper=lower+2*t**41/(41*(1-t*t))
assert F(1086,1000)<lower<=upper<F(1087,1000)
Jupper=F(562,1000)/a-F(561,2000)*F(1086,1000)/a-F(41,200)-2
assert Jupper*a*F(1782,1000)<F(17,1000)
print(float(v), float(Jupper*a*F(1782,1000)))
# 0.4129303306675969 0.016598439
```

## 3. Congelación uniforme [T]
Escriba L=log X; dividir [X,2X] en O(L^4) subintervalos de longitud <=X/L^4. U es el extremo izquierdo del bloque de N. Sustituir z_N,y_N por z_U,y_U en J. Solo pueden cambiar complementos n que tengan algún factor primo en una de las dos bandas [U^a,(U+X/L^4)^a], a=alpha o eta. Contando incluso todos los posibles factores enteros de esas bandas, el número de n<=2X afectados es O(X/L^4+X^(1-alpha)). Los pesos y sus diferencias están uniformemente acotados. Así J(N)=sum_{p+n=N}b_U(n)+E(N), con |E(N)|=O(X/L^4+X^(1-alpha))=o(M(N)) para cada N par. En b_U se usa siempre la definición W-T/2-2G, sin aplicar la clasificación de paridad con umbrales congelados fuera de su dominio.

## 4. Arcos mayores y serie singular [T]
A(v)=sum_{3<=p<=2X, p primo} e(vp), B_U(v)=sum_{1<n<=2X}b_U(n)e(vn), A0(v)=sum_{2<=m<=2X} e(vm)/log m, e(t)=exp(2pi i t). Orthogonalidad exacta: J(N)-E(N)=int_{R/Z} A(v)B_U(v)e(-Nv)dv.
Sea P=L^K con K fijo que se elige grande. Arcos mayores, disjuntos para X grande: |v-a/q|<=2P/X, q<=P, (a,q)=1. Su complemento son arcos menores. Sea M_U(N) y R_U(N) la contribución integral de esas dos regiones, respectivamente.

Para cualquier D>0, uniformemente en q<=P, |beta|<=2P/X y U:
A(a/q+beta)=mu(q)/phi(q) A0(beta)+O_{D,K}(X/L^D),
B_U(a/q+beta)=mu(q)/phi(q) B_U(beta)+O_{D,K}(X/L^D).
La primera es Siegel-Walfisz y sumación parcial; los primos divisores de q cuestan O(log q). La segunda requiere la equidistribución de b_U: fijar todos los factores primos ordenados menos el mayor, cuyo producto es r (r=1 para un solo primo). El mayor factor l está en un intervalo o una unión de a lo sumo dos intervalos con extremos dependientes de r, del corte acumulativo x y de y_U; el coeficiente b_U es constante por intervalo. Como l>=X^alpha y los módulos q<=L^K, Siegel-Walfisz con cualquier ahorro logarítmico se aplica a cada intervalo de l. Todos los factores de r son coprimos a q. El error por r es O(X/(r L^D')) para cualquier D'. La suma de 1/r sobre productos de hasta 7 factores primos >=X^alpha es O(1) por Mertens. Esto prueba equidistribución acumulativa con error X/L^D' en cada clase reducida uniformemente en x<=2X y U. Sumar las fases sobre las clases da mu(q) y aplicar sumación parcial en beta; las pérdidas q y 1+X|beta| son absorbibles escogiendo D' mayor. No se aplica SW a la correlación binaria; solo a una variable prima con el resto fijado. Fuente SW: https://kskedlaya.org/ant/chapter-11.html.

Sumar los arcos mayores y tomar D arbitrariamente grande:
M_U(N)=S_P(N) int_{|beta|<=2P/X} A0(beta) B_U(beta)e(-N beta) dbeta + O(X/L^D),
S_P(N)=sum_{q<=P} mu^2(q)c_q(N)/phi(q)^2, c_q suma de Ramanujan.
En la integral se extiende beta a todo R/Z: A0(beta)<<1/||beta|| por sumación de Abel de coeficientes monótonos, así su norma L2 fuera de |beta|<=2P/X es O(sqrt(X/P)); Parseval da ||B_U||_2=O(sqrt X). El error es O(X/sqrt P), antes de multiplicar por |S_P|<=sum_{q<=P}1/phi(q)<<log(2P), y es o(X/L^2) eligiendo K grande.
La integral completa es exactamente sum_{1<n<=N-2} b_U(n)/log(N-n). Los términos N-n<X/L^5 cuestan O(X/L^5) por acotación de b_U. En el resto log(N-n)=L+O(log L). La masa absoluta de b_U hasta 2X es O(X/L) por Buchstab (o contar capas). Así la integral es (C_J+o(1)) N/L^2 uniformemente.

Control uniforme de la cola de la serie singular, no solo en promedio. Para q cuadrado libre, h_N(q)=|c_q(N)|/phi(q)^2 es multiplicativa con h_N(p)=1/(p-1) si p|N, y 1/(p-1)^2 si p no divide N. Para N par, sum_{q sf} h_N(q)=producto_p(1+h_N(p))<=C S_sing(N) con C absoluto: los factores en p|N coinciden y el cociente restante producto_{p>2}(1+(p-1)^-2)/(1-(p-1)^-2) converge. Además
(sum_{q sf} h_N(q) log q)/(sum_{q sf} h_N(q))
=sum_p h_N(p)/(1+h_N(p)) log p
<=sum_{p|N} log p/p+O(1)<<log log X.
Para la última cota separar p<=log(2X), aplicar Mertens, y p>log(2X), usar sum_{p|N}log p<=log N. Por Markov,
|S_sing(N)-S_P(N)|<=sum_{q>P,sf} h_N(q)<<S_sing(N) log log X/log P<<S_sing(N)/K.
Por la constante certificada c_J<0.017, la relación M(N)~exp(-gamma) S_sing(N)N/(alpha L^2), y el control uniforme de cola, elegir K suficientemente grande y luego X grande para obtener M_U(N)+E(N)<=0.019 M(N). Esta desigualdad vale para CADA N par del bloque, no presupone una cota inferior de Goldbach. Un cambio de K para aumentar el ahorro en arcos menores no perjudica esta cota para X suficientemente grande.

## 5. Arcos menores: teorema de excepciones [T]
Por Dirichlet, cada v de los arcos menores tiene aproximante reducido a/q con P<q<=X/P (con redondeos y factor 2 en la anchura) y |v-a/q|<=q^-2. La estimación de Vinogradov-Vaughan
|sum_{n<=x} Lambda(n)e(vn)| << (x/sqrt q+x^(4/5)+sqrt(x q)) log^C(2x)
y sumación parcial, retirando potencias primas y el intervalo inicial x<X/L^D', dan sup_m |A(v)| << X/L^D para cualquier D fijo si K se elige suficientemente grande. Referencia: https://openmaths.org/courses/NT-DIRL/NT-DIRL-14.html, Thm. 4.1.
Por Bessel/Parseval en R/Z:
sum_{N entero}|R_U(N)|^2 <= int_m |A(v)|^2 |B_U(v)|^2 dv << X^3/L^(2D).
Por tanto los N de un bloque donde |R_U(N)|>X/L^3 son O(X/L^(2D-6)). Sumar los O(L^4) bloques, escoger D en función de A, y recordar M(N)>>X/L^2 para N par. Fuera de O_A(X/L^A) excepciones, el residual es o(M) y J(N)<=0.039M(N). Se obtiene incluso J(N)<=0.020M(N) para X suficientemente grande en el mismo sentido (con K mayor para la cota uniforme de arcos). Esto no es una prueba para cada N ni mejora por sí solo los mejores teoremas de excepción de Goldbach; el resultado se refiere específicamente al residual corregido.
Blanco exacto [H]: demostrar R_U(N)<=0.020 M(N) para cada par suficientemente grande. La norma L2 no elimina una excepción aislada; una aplicación ingenua de Cauchy a cada coeficiente pierde la escala N/log^2 N.

## 6. Contramodelo explícito de paridad para los insumos de criba [T]
No se reemplazan los primos reales en las secciones 1-5. Aquí se construye una sucesión ficticia para mostrar qué insumos solos son insuficientes.
Para N=2^k, defina en impares n>1, n<N,
f(n)=producto_{r|n}(r-1)/(r-2), C=producto_{r>2}(1+1/(r(r-2)))=1/C2,
a_N(n)=2 pi(N)/(CN) f(n)(1+lambda(n)), cero en otro caso.
Es no negativa y asigna masa cero a TODO n primo y a toda familia con Omega impar, en particular T_3. Para cada theta<1 y A>0 satisface
sum_{d<=N^theta} mu^2(d) |sum_{d|n}a_N(n) - pi(N) g_N(d)/d| << pi(N)/log^A N,
g_N(d)/d=1/phi(d) para d impar y 0 para d par.
Prueba: h(r)=1/(r-2) para r primo impar, h(k) multiplicativa sobre cuadrados libres impares y cero en otro caso, h(1)=1. Entonces f(n)=sum_{k|n}h(k), h(k)<=tau_3(k)/k, sum_{k<=t}h(k)<<log^3(2t), sum_{k>t}h(k)/k<<log^3(2t)/t, f(d)<<log^3 N. Para d impar cuadrado libre y T=N/d, f(dm)=f(d)sum_{k|m,(k,d)=1}h(k).
La parte sin lambda de la suma sobre m impar hasta T vale
f(d) T/2 producto_{r>2,r no divide d}(1+1/(r(r-2)))+O(f(d)log^3(2N))
=CN/(2phi(d))+O(f(d)log^3(2N)).
La igualdad de factores sigue de [(r-1)/(r-2)]/[r(1+1/(r(r-2)))]=1/(r-1). Para la parte con lambda, por completa multiplicatividad es
f(d)lambda(d)sum_{k<=T,(k,2d)=1} h(k)lambda(k) sum_{j<=T/k, j impar}lambda(j).
El PNT con ahorro logarítmico arbitrario para la suma de Liouville (también restringida a impares) permite, para k<=sqrt T, O(T/log^D N) antes de f(d), porque T>=N^(1-theta) y sum h(k)/k converge. Para k>sqrt T la cota trivial es O(sqrt T log^3 N). Sumar sobre d<=N^theta usando sum 1/d<<log N, sum d^-1/2<<N^(theta/2), f(d)<<log^3 N. Los errores polinomiales N^theta log^6 N y N^((1+theta)/2)log^6 N tienen ahorro de potencia; D arbitrariamente grande absorbe los logaritmos. Multiplicar por 2pi(N)/(CN) y eliminar n=1 y los extremos exactos (los errores de redondeo ya se absorben). Para d par ambas partes cero. Esto prueba la afirmación. La cota para sum lambda es consecuencia clásica del PNT para Möbius via lambda(n)=sum_{a^2 b=n}mu(b); la restricción impar se obtiene de L_odd(x)=L(x)+L(x/2).

En la sucesión ficticia y con las mismas restricciones de rugosidad y cuadrados libres, J_model=W_model porque G_w=T_3=0 y lambda=1 en su soporte. El peso f(n)=1+O(N^-alpha) en los n ásperos con n<N (a lo sumo 8 factores). Así
J_model/M(N) -> alpha exp(gamma) (C_W+C_S),
donde C_W se calculó antes y C_S es la constante firmada sin condición p primo:
C_S=-rho(1/alpha-1)-(1/2)int_alpha^eta rho((1-t)/alpha-1) dt/[t(1-t)].
Aquí rho es Dickman; derivación: con l(t)=1_{t>=alpha}/t, g(t)=sum_{j>=1}(-1)^j l^{*j}(t)/j! cumple t g(t)=-1_{t>=alpha}-int_0^{t-alpha} g(v)dv y por la ecuación de Dickman g(t)=-rho(t/alpha-1)/t. La densidad de cada capa de productos se obtiene por PNT y Mertens como en sección 2; marcar el factor en [alpha,eta) multiplica la convolución por -l_{[alpha,eta)}, y al restar media marca sale la fórmula indicada. Como rho decrece, u rho(u)=int_{u-1}^u rho(v)dv da rho(u)<=1/floor(u)!; los argumentos en la integral son >=4 y el primero >=7. Por tanto C_S>=-1/7! - (1/48)log(71/18)>-0.030. Con el certificado 0.561<=omega<=0.562 y log(eta/alpha)<1.087 se obtiene C_W>2.27, luego C_W+C_S>2.24 y J_model/M>0.4 en el límite. La masa de cuadrados no libres eliminados es despreciable (f(n) acotado por log^3 N, conteo O(N^(1-alpha))).
Conclusión: las densidades divisibles de la sucesión original, incluso con nivel fijo arbitrario theta<1, más cualquier cota superior no negativa de T_3, no fuerzan J<=0.039 M. El contramodelo viola esa desigualdad pero NO es una sucesión de complementos de primos reales y no refuta la desigualdad real. Identifica la necesidad de explotar información extra sobre la correlación aditiva y no solamente mejorar el nivel de distribución de divisibilidad.

## 7. Estado
[T] Cota certificada de la constante c_J<0.017, arcos mayores uniformes con error de cortes <=0.019 M, y control del conjunto de incumplidores del criterio por O_A(X/log^A X). [T] Contramodelo de paridad para insumos restringidos de criba. [H] Cota unilateral uniforme de arcos menores; no se ha obtenido. No se reclaman novedades bibliográficas ni mejora del récord de conjuntos excepcionales de Goldbach. Se sigue conservando p primo en el teorema real; el modelo de la sección 6 es exclusivamente una obstrucción lógica. Goldbach permanece abierta.
