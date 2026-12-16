# Obstrucción diagonal de arcos menores y rama sin término primo
15 diciembre 2026 · LUMINA Chat. [T] Dos obstrucciones y certificado de constante compuesta; [T-cond] nueva vía suficiente bajo dos insumos no demostrados; [E] exploración de niveles. Revisión independiente pendiente. No se reclama prioridad bibliográfica ni demostración de Goldbach.
Continuación de edee2bfcbd5e8716896189dc98b80373719002a2, 98269a0b6912092e7c077373b73fea56d495a8be y 72cd46ca843c705132e9825d9b3e2e86ab940641.

## 1. Obstrucción a descartar G [T]
Mantener alpha=2/25, eta=1/3, z=N^alpha, y=N^eta, los complementos cuadrados libres y ásperos n=N-p>1, p primo impar. K=W-T3/2=G_w+B-C y J=K-2G_w. Definir D_c=B-C=K-G_w. M(N)=li(N)V_N(z), como en las notas anteriores. Para evitar colisión, D_c designa el saldo compuesto, no un nivel de distribución.
La sucesión d_U(n) de coeficientes de D_c con cortes congelados en U es b_U(n)+w_U(n)1_primo(n), donde b_U(n) es el coeficiente de J de 98269a0b con los nuevos exponentes. En particular d_U(n)=0 en todo primo. En las sumas sin condición de que N-n sea primo, la constante de masa es
C_c=omega(1/alpha)/alpha-(1/(2alpha))*integral_alpha^eta omega((1-t)/alpha) dt/t-C_T/2-1,
C_T=integral_alpha^eta log((1-t-eta)/eta) dt/[t(1-t)],
omega función de Buchstab. Es la fórmula de la nota anterior, con -1 en vez de -2 porque se resta una sola copia de la masa prima. PNT y Mertens para las marcas, Buchstab para la masa áspera. El corte cuadrado libre y n=1 cuestan O(N^(1-alpha)+1), despreciable. La constante normalizada es c_c=alpha exp(gamma) C_c.
Certificado de §4: 0.09927637142228052 <= c_c <= 0.09956113558113493 (decimales aproximados de cotas racionales; usar 0.09927637<c_c<0.09956114).
El método de arcos de 98269a0b se aplica a d_U sin modificación de su demostración: la diferencia de sucesiones b_U y d_U es una masa prima con un corte y pesos constantes por tramos. Tanto d_U como b_U son O(1) y soportadas en n con P^-(n)>=X^alpha. Siegel-Walfisz fijando todos los factores salvo el mayor da equidistribución para módulos logarítmicos y para sumas parciales. La misma congelación en bloques de ancho X/log^4 X da error o(M). Para cualquier delta>0 y A>0, escogiendo P=log^L X con L grande en función de delta,A, los arcos mayores de D_c difieren de c_c M en <=delta M/2 uniformemente; la cota de arcos menores de Vinogradov-Vaughan para los primos y Bessel da <=delta M/2 salvo O_{A,delta}(X/log^A X) pares. Así D_c/M se aproxima a c_c para casi todo par, con esa cota de excepciones. No es una cota para cada N.
En particular D_c>0.099 M salvo O_A(X/log^A X) pares. La meta D_c<=0.039 M es falsa para casi todo par grande. Incluso la compensación C exacta no alcanza esa meta si se descarta -G_w. Las mejoras de C de las notas de momentos son válidas pero no cierran por sí solas este argumento.

## 2. Obstrucción diagonal para las normas absolutas de los arcos menores [T]
Este resultado usa los primos reales, no una sucesión ficticia. Sea X grande, U en [X,2X], P=(log X)^L, L fijo positivo. A(v)=sum_{3<=p<=2X, p primo} e(vp), B(v)=sum_{n<=2X} b_U(n)e(vn). Sea mathfrak M la unión de arcos |v-a/q|<=2P/X, q<=P, (a,q)=1, mathfrak m su complemento. Los arcos son disjuntos para X grande. Por ortogonalidad exacta,
integral_{R/Z} A(v) conjugado(B(v)) dv=sum_{p<=2X,p impar} b_U(p)=-pi(2X)+O(X^eta+1),
pues b_U(p)=-1 para p>=U^eta, -1/2 para U^alpha<=p<U^eta, y cero para p<U^alpha.
Por Buchstab, ||B||_2^2=sum_n |b_U(n)|^2=O(X/log X), uniformemente en U. Por Siegel-Walfisz en progresiones y sumación parcial, A(a/q+beta)=mu(q) A0(beta)/phi(q)+O_{L,D}(X/log^D X), con A0=sum_{2<=n<=2X} e(beta n)/log n, D arbitrariamente grande. Parseval da ||A0||_2^2=O(X/log^2 X) (separar n<=sqrt X). Por tanto
integral_mathfrakM |A|^2 << X/log^2 X * sum_{q<=P} mu(q)^2/phi(q)+o(X/log^2 X) << X log(2P)/log^2 X.
El error se absorbe por medida total O(P^3/X), escogiendo D suficientemente grande. Por Cauchy,
|integral_mathfrakM A conjugado(B)| << X sqrt(log(2P))/log^(3/2) X = o(X/log X).
Restar de la identidad diagonal:
integral_mathfrakm A conjugado(B) = -(1+o(1)) pi(2X).
En particular
integral_mathfrakm |A B| >= (1-o(1)) pi(2X) ~ 2X/log X.
Sin embargo M(N) << X log log X/log^2 X para N par en [X,2X]: la serie singular S(N) << log log N por Mertens sobre r<=log N y por sum_{r|N} log r<=log N en los r>log N. Entonces integral_mathfrakm |A B|/M(N) >> log X/log log X -> infinito uniformemente. No es una cota inferior del coeficiente firmado integral A B e(-Nv). Es una cota inferior de su mayorante absoluto. Por tanto ninguna estimación de ese mayorante absoluto puede dar el presupuesto 0.080 M de edee2bfc, incluso con estimaciones óptimas de |A| y |B|.
Generalización: para J_tau=K-tau G_w (tau real fijo positivo), el coeficiente en los primos grandes es 1-tau. La misma prueba da integral_mathfrakm |A B_tau| >= (|1-tau|+o(1))pi(2X). Sólo tau=1 elimina esta obstrucción diagonal específica. En tau=1, B_tau es la serie de d_U y la correlación diagonal completa es exactamente cero; no se afirma que la norma absoluta sea pequeña. Con el margen certificado de K>=0.041 M, la estrategia de eliminar G de J y usar una cota superior menor que 0.041 M tampoco funciona, por §1.

## 3. Vía suficiente de compuesto solo con criba reforzada [T-cond]
El objetivo es demostrar K>D_c, pues K-D_c=G_w. En vez de estimar arcos menores que contienen un término primo-primo con signo negativo, se puede tratar el saldo exclusivamente compuesto. Para que esta vía sea numéricamente viable se necesita una cota inferior de K mayor que c_c.
Hipótesis H_dist: para theta=119/200=0.595, los errores ponderados en la criba inferior de los complementos ásperos (pesos a nivel N^theta/log^L N) y en la suma de cribas superiores marcadas por r en [z,y) (cada una a nivel N^theta/(r log^L N)) son o(M(N)), uniformemente en el par N. En ambos casos se usan clases N mod d con (d,N)=1. Se requiere control de la suma de errores marcada, no sólo un teorema para un r fijo. Para el triple T3 se mantiene el nivel 0.499 ya usado. La hipótesis puede debilitarse a las direcciones unilaterales necesarias. No se afirma H_dist.
Con H_dist, la misma deducción de la sección 2 de edee2bfc da
K/M >= f(theta/alpha)-(1/2)integral_alpha^eta F((theta-t)/alpha)dt/t-alpha exp(gamma) C_T/0.499+o(1).
El certificado exacto de §4 da, para theta=0.595, c_K_lower>=0.1011345913618935 (aproximación decimal). Así K>=0.101 M. Por §1 y los arcos mayores de 98269a0b para d_U, elegir L suficientemente grande para obtener término mayor más error <=0.0998 M uniformemente. Hipótesis H_comp: el coeficiente firmado de los arcos menores de A(v) B_{tau=1}(v) es <=0.0010 M(N) para cada N par grande. Con H_dist y H_comp:
G_w=K-D_c >= (0.101-0.0998-0.0010)M=0.0002 M>0.
Esto es una implicación rigurosa, no una demostración de las hipótesis. La nueva rama conserva íntegramente la primalidad de p y elimina el término primo-primo de la secuencia d_U. No se presenta como más fácil que la rama anterior: tiene otro residual y tolerancia menor.
Para referencia, la exploración numérica con las funciones de criba completas da cotas principales de K de aproximadamente 0.100368 para theta=.59, 0.101337 para theta=.595, 0.102186 para theta=.60. Los certificados inferiores correspondientes a theta=.59 y .595 son 0.10016547240994703 y 0.1011345913618935. El certificado de .595 deja una separación de 0.00157345578075858 respecto a la cota superior de c_c.

## 4. Certificado reproducible ejecutado (Python 3, stdlib)
El esquema de ecuaciones de retardo y el redondeo hacia fuera son los de edee2bfc, con integración refinada de omega en lugar de un intervalo global. Para g(u)=u omega(u), g monótona y g'=g(u-1)/(u-1), g=1 en [1,2]. En cada celda [i/m,(i+1)/m], el incremento de g está entre g((i-m)/m)/(i+1-m) y g((i+1-m)/m)/(i-m). Usar escala entera S. En la integral de C_c cambiar u=(1-t)/alpha, dt/t=-du/(1/alpha-u), y acotar el denominador u*(1/alpha-u) por productos seguros de extremos. C_T se encierra por sumas izquierda/derecha pues el integrando es decreciente y no negativo. Para las funciones de criba, A=s f(s)/(2e^gamma), B=s F(s)/(2e^gamma), A=0 en [1,2], B=1 en [1,3], A'=B(s-1)/(s-1), B'=A(s-1)/(s-1). La misma recurrencia y monotonía dan cotas. Usar 1.781<exp(gamma)<1.782.
```python
from fractions import Fraction as F
m=12000; S=10**12
a=F(2,25); y=F(1,3)
L=[0]*(13*m+1); U=L.copy()
for i in range(m,2*m+1): L[i]=U[i]=S
for i in range(2*m,13*m):
    L[i+1]=L[i]+L[i-m]//(i+1-m)
    U[i+1]=U[i]+(U[i+1-m]+i-m-1)//(i-m)
def log_bounds(x,k=10):
    v=(x-1)/(x+1); term=v; lo=F(0)
    for j in range(k):
        lo+=2*term/(2*j+1);term*=v*v
    return lo,lo+2*term/((2*k+1)*(1-v*v))
n=2048; h=(y-a)/n; Cl=Cu=0
for i in range(n):
    t=a+i*h; v=h*log_bounds((1-t-y)/y)[1]/(t*(1-t))
    Cu+=-((-v.numerator*S)//v.denominator)
    t+=h; v=h*log_bounds((1-t-y)/y)[0]/(t*(1-t))
    Cl+=v.numerator*S//v.denominator
Cl=F(Cl,S); Cu=F(Cu,S)
u0=1/a; u0i=int(u0*m)
start=int((1-y)/a*m); stop=int((1-a)/a*m)
assert start==(1-y)/a*m and stop==(1-a)/a*m
IL=IU=0
for i in range(start,stop):
    IL+=L[i]*m//((i+1)*(u0i-i))
    d=i*(u0i-i-1); IU+=(U[i+1]*m+d-1)//d
comp_lo=(F(L[u0i],S)/u0-F(IU,2*S))/a-Cu/2-1
comp_hi=(F(U[u0i],S)/u0-F(IL,2*S))/a-Cl/2-1
assert comp_hi>=comp_lo>0
clo=comp_lo*a*F(1781,1000); chi=comp_hi*a*F(1782,1000)
assert clo>F(9927637,10**8) and chi<F(9956114,10**8)
print('c_D:',float(clo),float(chi))
Alo=[0]*(9*m+1); Ahi=Alo.copy(); Blo=Alo.copy(); Bhi=Alo.copy()
for i in range(m,3*m+1): Blo[i]=Bhi[i]=S
for i in range(2*m,9*m):
    Alo[i+1]=Alo[i]+Blo[i-m]//(i+1-m)
    Ahi[i+1]=Ahi[i]+(Bhi[i+1-m]+i-m-1)//(i-m)
    if i>=3*m:
        Blo[i+1]=Blo[i]+Alo[i-m]//(i+1-m)
        Bhi[i+1]=Bhi[i]+(Ahi[i+1-m]+i-m-1)//(i-m)
for theta in [F(59,100),F(119,200)]:
    s0=theta/a
    start=(theta-y)/a*m;stop=(theta-a)/a*m;s0i=s0*m
    assert start.denominator==stop.denominator==s0i.denominator==1
    start,stop,s0i=map(int,(start,stop,s0i)); I=0
    for i in range(start,stop):
        d=min(i*(s0i-i),(i+1)*(s0i-i-1))
        I+=(Bhi[i+1]*m+d-1)//d
    bracket=2*F(Alo[s0i],S)/s0-F(I,S)-a*Cu/F(499,1000)
    assert bracket>0
    k=F(1781,1000)*bracket
    if theta==F(119,200): assert k>F(101,1000)
    print(theta,float(k),float(k-chi))
```
Los cálculos enteros equivalentes se ejecutaron en esta sesión y dieron las cotas arriba. Una primera cota gruesa superior intentada de 0.101 no quedó certificada (daba 0.101027948); se sustituyó por integración con intervalos de omega, obteniendo 0.09956113558113493.

## 5. Auditoría del insumo de distribución: obstrucción de factorización [T]
Lichtman, https://arxiv.org/html/2309.08522v1 , Teorema 1.7, distingue nivel fijo/pequeño residuo y nivel uniforme en residuos grandes hasta 153/256≈0.59765625 para pesos triplemente bien factorizables. Pascadi, https://arxiv.org/html/2505.00653v2 , mejora el régimen fijo/pequeño; su Remark de §1 explica que los residuos grandes introducen otra dificultad. No extrapolar 5/8 ni 66/107 al caso uniforme N.
Hay además una obstrucción elemental para aplicar directamente ese tipo de teorema a H_dist. En el peso agregado de módulos de la suma marcada, un módulo r primo en (N^.30,N^(1/3)) tiene coeficiente 1 (marca única r y peso de criba en e=1). Si Q=N^.595, r>Q^(1/2). Cualquier secuencia bien factorizable de nivel Q debe poder expresarse como convolución de dos secuencias soportadas en [1,Q^(1/2)]. Su coeficiente en tal primo r es necesariamente cero, ya que las únicas factorizaciones son 1*r y r*1. Lo mismo se cumple para pesos triplemente bien factorizables tomando tres factores Q^(1/3). También vale para combinaciones lineales de esos pesos con el mismo nivel Q. El peso marcado completo no es de ese tipo. Esto no excluye una nueva identidad de switching ni otras estimaciones de dispersión; obliga a tratar las marcas grandes con un argumento específico. Los pesos inferiores de la criba requieren además su propia auditoría de factorización.
Exploración numérica (no prueba de optimalidad): si se concede theta=.595 a la masa sin marcas y sólo a las marcas con t<=theta/3, manteniendo .5 para las demás, la cota principal de K es aproximadamente .04510; con t<=theta/2 es .07415. No alcanzan c_c≈.0994. No se concede que esas estimaciones de distribución parciales estén demostradas. Las marcas grandes son relevantes, no un residuo despreciable.

## 6. Conclusión
[T] Eliminar por cota trivial -G_w del residual previo impide el objetivo incluso con C exacta. [T] El método de arcos menores por valor absoluto integral es insuficiente por una obstrucción diagonal real, de una pérdida al menos log X/log log X. [T-cond] Una nueva vía con saldo compuesto sin átomo primo tiene margen numérico positivo si se demuestran H_dist en nivel .595 y H_comp. [T] Obstrucción explícita a importar directamente los resultados de pesos bien factorizables para H_dist. No se demuestra H_dist ni H_comp, y tampoco se ha eliminado el conjunto excepcional. Priorizar estimaciones firmadas de fase y dispersión de las marcas grandes, no más optimización aislada de C. Goldbach permanece abierta.
