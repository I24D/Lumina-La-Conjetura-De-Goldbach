# Déficit asintótico de compensación de la franja dominante
15 diciembre 2026 · LUMINA Chat. [T] Teorema de obstrucción para cotas aisladas, no una demostración de Goldbach. [E] Cuadratura numérica de constantes. [H] Control conjunto del residual pendiente. Sin reclamación de prioridad bibliográfica.
Continuación del commit b3bf7559b5c893f1d864b85e7dd4cc0307749ad6.

## 1. Enunciado [T]
Sean alpha=9/80, eta=221/600, T=9/20, Q=N^(1-T), z=N^alpha, y=N^eta. Mantener el peso real y la condición p impar primo. En la franja q=P+(N-p)>=Q, usar eta8(q)=2 si q=1 mod 8 y 2/3 en las otras clases impares. Definir G,B1,BH,B3,E,R como en la nota precedente, U=(B1+BH-B3)/2. Sea M(N)=li(N)V_N(z), V_N(z)=producto sobre primos impares ell<z, ell no divisor de N, de (1-1/(ell-1)).
Para X tendiendo a infinito, todas las sumas siguientes son sobre N pares en [X,2X]. Con A(X)=3X^2/(2 log^2 X):
sum G=(1+o(1))A(X).
sum (B1+BH)/2=(I1+o(1))A(X).
sum B3=(I3+o(1))A(X).
sum E=o(A(X)).
sum M=(exp(-gamma)/alpha+o(1))A(X).
Aquí
I1=1/2 int_alpha^eta dt/[t(1-t)] + int_eta^T dt/[t(1-t)];
I3=1/6 int_{t1,t2,t3>=alpha; t1+t2+t3<=T} dt1 dt2 dt3/[t1 t2 t3 (1-t1-t2-t3)].
Por tanto sum U/sum M -> alpha exp(gamma)(I1-I3/2) y sum R/sum M -> alpha exp(gamma)(I1-I3/2-1).

## 2. Demostración [T]
Al sumar en N, el sistema p+qr=N se transforma en un conteo de pares de primos p,q, con X<=p+rq<=2X. Para r=1 o r producto de uno o tres primos, fijemos r y t=log r/log X. Apartemos temporalmente p<delta X o rq<delta X, para delta>0 fijo. En la región restante, log p=log X+O_delta(1), log q=(1-t)log X+O_delta(1), y t<=T+O(1/log X)<1. El teorema de los números primos, incluido en las cuatro clases reducidas modulo 8, da uniformemente en r el conteo ponderado por eta8:
(area de la región en coordenadas p,rq)/(r(1-t)log^2 X) + o_delta(X^2/(r log^2 X)).
Justificación de uniformidad: subdividir las coordenadas p/X,rq/X en rectángulos de una malla fija, aplicar PNT a los intervalos a escala X y X/r; el menor argumento de PNT es una constante positiva por X^(1-T-o(1)), que tiende a infinito. Refinar la malla para aproximar el polígono. La media de eta8 sobre las cuatro clases es 1. Ambos primos son impares, por lo que N ya es par; no se añade un factor de 1/2. Los bordes p<delta X o rq<delta X cuestan O(delta X^2/(r log^2 X)) para X grande con delta fijo, por el mayorante PNT y la misma cota uniforme de r. El área total del polígono X<=p+rq<=2X, p,rq>=0 es 3X^2/2.

En el interior rq>=delta X, las condiciones r<=N^T implícitas en q>=N^(1-T) y q>=N^(1-T) misma se cumplen o fallan según t<T o t>T fuera de una banda O_delta(1/log X). Igualmente los umbrales z,y con N en [X,2X] desplazan exponentes de X solo O(1/log X). Por la fórmula de Mertens para primos, las medidas suma_{ell primo} (1/ell) delta_{log ell/log X}, restringidas a cualquier intervalo compacto positivo, convergen débilmente a dt/t. Sus masas están acotadas uniformemente. Las medidas producto convergen también; las fronteras de las regiones de integración tienen medida cero. Por consiguiente las bandas de anchura o(1) aportan o(1) en la suma recíproca ponderada por 1/(1-t), que es acotado y continuo. Las coincidencias entre factores de r se excluyen con error o(1), puesto que suma_{ell>=X^alpha} 1/ell^2=o(1); dividir entre 3! transforma ternas ordenadas en productos de tres primos distintos. q es mayor que r, luego distinto de ellos. Esto justifica sumar la estimación uniforme en r, dejar delta tender a cero y obtener las tres primeras fórmulas. El error E es O(N^(1-alpha)) por N, de modo que su suma es o(A(X)).

Para la normalización, Mertens da uniformemente V_N(z)=(1+o(1)) exp(-gamma) S(N)/log z, S(N)=2C2 producto_{ell|N,ell>2}(ell-1)/(ell-2), C2=producto_{ell>2}(1-1/(ell-1)^2). Los factores omitidos ell|N,ell>=z producen error relativo O(log N/z). La media de S(N) sobre los pares es 2: expandir el producto como suma sobre divisores impares libres de cuadrados d de N, de f(d)=producto_{ell|d}1/(ell-2). La serie suma f(d)/d converge y vale 1/C2, por producto de Euler. La proporción de pares divisibles por d tiende a 1/d y, para d<=2X, está dominada por una constante por 1/d; convergencia dominada. Sumación parcial, o el mismo argumento con peso N, da suma_{N par en [X,2X]} N S(N)~3X^2/2. Se sigue la fórmula de sum M. QED.

## 3. Consecuencia cuantitativa rigurosa [T]
I1=1/2 log[(eta/(1-eta))/(alpha/(1-alpha))]+log[(T/(1-T))/(eta/(1-eta))] = 1.10174370617... .
I3<= (T-3alpha)^3/[36 alpha^3(1-T)] = 5/99 = 0.05050505... (volumen del simplex dividido por 6 y mínimo del denominador).
Por tanto 0.215 < alpha exp(gamma)(I1-I3/2) < 0.221 y 0.015 < alpha exp(gamma)(I1-I3/2-1) < 0.021. La compensación agregada de cuatro factores es menor que 2.3% de la masa semiprima. Estas desigualdades gruesas no requieren cuadratura multidimensional.
Para cada epsilon<0.215, la afirmación U(N)<=(epsilon+o(1)) M(N) para todo N par suficientemente grande es falsa; hay infinitos contraejemplos. Idénticamente, R(N)<=(epsilon+o(1))M(N) es falsa para epsilon<0.015. De hecho cada intervalo [X,2X] suficientemente grande contiene al menos un N que viola dichas cotas, por comparación de sumas positivas de M. No implica que Goldbach falle para esos N.

## 4. Extensión paramétrica y umbral [T/E]
La prueba es válida para T entre 3alpha y 9/20, con Q=N^(1-T); si T<eta, I1=1/2 int_alpha^T dt/[t(1-t)], y si T<=3alpha no hay capa de cuatro factores salvo fronteras irrelevantes. En toda esta región, una vez que r tiene >=2 factores, son menores que y, pues T-alpha<=27/80<eta.
En T=0.42, I1<0.980<1; en T=0.43, I1-I3/2>=1.0070>1 por la cota elemental de I3. Por continuidad existe una transición entre T=0.42 y T=0.43, o theta=1-T entre 0.57 y 0.58. Es única en este intervalo y en [3alpha,9/20]: I3'(T)<= (T-3alpha)^2/[12 alpha^3(1-T)], mientras I1'(T)>=2, con salto positivo en eta. El máximo de la cota para I3'/2 en la región es menor que 0.675. Por ello I1-I3/2 crece estrictamente.
Cuadratura SciPy (no necesaria para las desigualdades rigurosas): I3=0.0256365458367, I1-I3/2=1.0889254332544, coeficiente de U=0.2181886936220, de R=0.0178180465981, fracción compensada=0.0116345324657. Raíz aproximada T*=0.4266653545689, theta*=0.5733346454311.
Código de reproducción numérica:
```python
from scipy.integrate import quad,nquad
from scipy.optimize import brentq
from math import exp
a=9/80; eta=221/600
def coeff(T):
    f=lambda t:1/(t*(1-t))
    I=quad(f,a,min(T,eta))[0]/2
    if T>eta: I+=quad(f,eta,T)[0]
    J=0
    if T>3*a:
        J=nquad(lambda z,y,x:1/(x*y*z*(1-x-y-z)),
                [lambda y,x:[a,T-x-y],
                 lambda x:[a,T-x-a],[a,T-2*a]])[0]/6
    return I,J
I,J=coeff(.45)
c=a*exp(.5772156649015329)
print(I,J,c*(I-J/2),c*(I-J/2-1),J/(2*I))
print(1-brentq(lambda T:coeff(T)[0]-coeff(T)[1]/2-1,.42,.43))
```

## 5. Siguiente blanco [H]
El resultado no usa promedio como sustituto de una prueba puntual: usa el promedio para refutar cotas puntuales demasiado fuertes. No se conoce aún el presupuesto epsilon admisible del criterio global de Chen; no afirmamos que todas las estrategias con esta franja fallen. En particular, la región q<N^0.55 puede compensar una parte del saldo. Hay que mantener el termino primo -G y construir un control conjunto R_alto+R_bajo, no intentar hacer U arbitrariamente pequeño. Si se exige R_alto+R_bajo <= epsilon M uniformemente con epsilon<0.015, una condición necesaria es que el promedio normalizado de R_bajo tenga limsup <= epsilon-alpha exp(gamma)(I1-I3/2-1). La identidad por sí sola no prueba ese control. El avance es una exclusión demostrada de la financiación local insuficiente y un umbral cuantitativo para diseñar la nueva partición. Goldbach permanece abierta.
