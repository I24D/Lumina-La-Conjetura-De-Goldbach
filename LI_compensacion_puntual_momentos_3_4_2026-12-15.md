# Compensación puntual del residual por momentos de orden 3 y 4
15 diciembre 2026 · LUMINA Chat. [T] Cota inferior uniforme para una componente negativa de J. [E] Certificado entero ejecutado. [H] Cota puntual de J completo aún abierta. No se reclama prioridad bibliográfica. Revisión independiente pendiente.
Continuación de edee2bfcbd5e8716896189dc98b80373719002a2.

## 1. Resultado y notación
alpha=2/25, eta=1/3, z=N^alpha, y=N^eta. N par. En todas las sumas p es primo impar, n=N-p>1 es cuadrado libre y P^-(n)>=z. a(n) cuenta los factores primos en [z,y), w(n)=1-a(n)/2. En la identidad previa J=-G_w+B-C, C=sum (a(n)-2)_+/2, B es la suma ponderada de los semiprimos y G_w la de los primos. M(N)=li(N) V_N(z), con V_N(z)=producto de (1-1/(ell-1)) sobre primos impares ell<z que no dividen N.
Teorema: para cada N par suficientemente grande, C(N)>=0.00080 M(N). No se ha demostrado la cota de J ni la de sus arcos menores. C ya figura en J, por lo que no se suma esta ganancia al margen anterior.

## 2. Comparación exacta [T]
Fijar beta=11/100, k(n)=numero de factores de n en [z,N^beta). Definir H_j=sum_p binom(k(n),j), j=3,4, con todas las restricciones iniciales.
Para enteros 0<=k<=a, (a-2)_+/2 >= binom(k,3)/2-binom(k,4). Para k<=2, RHS=0; k=3, RHS=1/2; k=4, RHS=1; k>=5, RHS=k(k-1)(k-2)(5-k)/24<=0. Por tanto
C >= H_3/2-H_4.
Más precisamente C=(H_3/2-H_4)+C_rem con C_rem>=0, y J=-G_w+B-H_3/2+H_4-C_rem. El corrector de cuádruples evita el sobreconteo de triples. Se comprobó exactamente la desigualdad en los 91 pares enteros 0<=k<=a<=12, todos los posibles por rugosidad.

## 3. Criba simultánea de los momentos [T]
H_j cuenta, por doble conteo, los p para los cuales d|N-p y N-p es z-áspero, sumando d=r_1...r_j producto de j primos distintos en [z,N^beta). Quitar p|N cuesta O(log N) en cada H_j (cada n áspero tiene a lo sumo 12 factores y por tanto O(1) marcas). Quitar los n no cuadrados libres cuesta O(N^(1-alpha)) para cada H_j, por la suma de N/ell^2 sobre ell>=z. El átomo n=1 no tiene marcas.
Para (d,N)=1, la sucesión de p en la clase N mod d se criba por los primos impares ell<z que no dividen N. Como los factores de d son >=z, (d,ell)=1. El nivel disponible es D/d, D=N^(1/2)/(log N)^L. La masa principal es li(N)/phi(d) y la densidad en ell es 1/(ell-1). La función inferior y superior de la criba lineal se aplican con s=log(D/d)/log z. Al sumar todos los d y divisores de criba e con de<=D, d es único en de: exactamente los j factores >=z, e tiene todos sus factores <z. Los coeficientes de Rosser-Iwaniec tienen módulo <=1. Bombieri–Vinogradov absorbe, por tanto, el error total, uniformemente en N. Los d que contienen algún primo divisor de N se excluyen del término principal; su masa recíproca es O(sum_{r|N,r>=z}1/(r-1))=O_alpha(1/z), pues el número de tales r es acotado. Mertens sobre [z,N^beta) transforma la suma de recíprocos de primos en dt/t; la sustitución 1/(r-1) por 1/r y las coincidencias cuestan o(1). El error de la criba lineal es uniforme y se suma contra masa recíproca O(1).
Escriba t_i=log r_i/log N, s_j=(1/2-sum_i t_i)/alpha. Para j=3, 2.125<=s_3<=3.25. Para j=4, 0.75<=s_4<=2.25. Las fórmulas usuales f(s)=2e^gamma log(s-1)/s para 2<=s<=4 y F(s)=2e^gamma/s para s<=3 dan:
H_3/M >= (1/3!) integral_{[alpha,beta]^3} f(s_3) prod_i(dt_i/t_i)+o(1)=L_3+o(1),
H_4/M <= (1/4!) integral_{[alpha,beta]^4} (2e^gamma/s_4) prod_i(dt_i/t_i)+o(1)=U_4+o(1).
Para s_4<2 se puede cribar sólo hasta sqrt(D/d), lo que produce F(2) V_N(sqrt(D/d))/V_N(z)=(1+o(1))2e^gamma/s_4 uniformemente. Así no se exige un teorema de criba inferior en s<=2 ni superior fuera de su dominio. Referencias: https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/ ; Matomaki–Zuniga Alterman, Weighted sieves with switching, https://doi.org/10.1017/S0305004125000258, Lemma 2.5.

## 4. Certificado entero reproducible [E/T]
Se divide [alpha,beta] en 60 celdas, con extremos j/m, m=2000, j=160,...,220. En las celdas de una terna o cuaterna, s_min=(m/2-sum j_i)/160. f es creciente para 2<=s<=3.25, ya que s/(s-1)>log(s-1). Cota inferior log(s-1)>=2(v+v^3/3), v=(s-2)/s, y 1.781<e^gamma<1.782. Para la masa dt/t de una celda, usar [1/j,1/(j-1)]. Para los grupos de índices repetidos, la simetría y 1/j! del integral se convierten exactamente en 1/producto factorial(multiplicidad). Redondeo hacia fuera en escala S=10^22.
Código Python 3, sólo stdlib; ejecutado en esta sesión:
```python
import itertools, math
from fractions import Fraction as F
m=2000; a=160; b=220; H=m//2; S=10**22
for k in (3,4):
    total=0; cells=0
    for js in itertools.combinations_with_replacement(range(a+1,b+1),k):
        d=H-sum(js)
        mult=math.prod(math.factorial(js.count(j)) for j in set(js))
        if k==3:
            v=d-2*a
            if v<=0: continue
            num=4*1781*a*v*(3*d*d+v*v)
            den=1000*3*d**4*mult*math.prod(js)
            total+=S*num//den
        else:
            num=2*1782*a
            den=1000*d*mult*math.prod(j-1 for j in js)
            total+=(S*num+den-1)//den
        cells+=1
    print(k,cells,total)
    if k==3: L=F(total,S)
    else: U=F(total,S)
assert L/2-U>F(8,10000)
print(L/2-U,float(L/2-U))
```
Salida:
3 37820 36744185635163243548
4 595665 10323753884132503885
8048338933449117889/10000000000000000000000 0.0008048338933449117
En consecuencia liminf C/M >=0.0008048338933449... >0.00080; absorber o(1). El certificado sólo usa enteros y fracciones, no cuadratura flotante. El teorema analítico y el umbral N0 no se verifican por enumeración finita.

## 5. Comparación y alcance
También se ensayó contar los tres primeros factores primos, ordenados, con criba del cofactor hasta el tercero. Su dominio s>2 es t1+t2+3t3<1/2, t1<=t2<=t3. La integral inferior es alpha/2 integral f(s)/(t3 t1 t2 t3) dt1 dt2 dt3, s=(1/2-t1-t2-t3)/t3. Un certificado entero de cajas disjuntas dio 0.0005075348506179334; se prefiere el método de momentos, que certifica más. No se suman ambas cotas, pues pueden contar los mismos complementos.
La cota C>=0.00080 M es una porción de compensación demostrada para cada N, no una cota inferior de G_w. El objetivo aritmético queda B-G_w-C_rem<=0.03980 M, suficiente por la identidad y la cota de H_3/2-H_4. Esta reformulación no presupone G_w>0, pero tampoco la demuestra. El margen 0.080 M de arcos menores de la nota anterior no se incrementa automáticamente: ya incluía C. La cota no basta por sí sola para cerrar la contribución de semiprimos. Siguiente blanco: estimar conjuntamente B-G_w-C_rem conservando la primalidad de p, o encontrar una cancelación de fase que use las dos variables primas. Goldbach permanece abierta.
