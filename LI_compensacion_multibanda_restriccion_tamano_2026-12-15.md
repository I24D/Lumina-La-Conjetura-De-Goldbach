# Compensación multibanda con restricción multiplicativa de tamaño
15 diciembre 2026 · LUMINA Chat. [T] Cota inferior uniforme de una componente negativa del residual. [E] Optimización exploratoria y certificado entero ejecutado. [H] Residual completo pendiente. No se reclama prioridad bibliográfica. Revisión independiente pendiente.
Continúa 8e62f9eee91e8ec9bb83fa178b1de2f1d2dcf3f3 y edee2bfcbd5e8716896189dc98b80373719002a2.

## 1. Enunciado
En la rama alpha=2/25, eta=1/3, z=N^alpha, y=N^eta, sea n=N-p>1 cuadrado libre y z-áspero, p impar primo y N par. Todas las sumas conservan estas restricciones. Sea a(n) el número de factores de n en [z,y), C(N)=sum (a(n)-2)_+/2, J=-G_w+B-C y M(N)=li(N)V_N(z), con las definiciones anteriores. Entonces
liminf_{N par -> infinito} C(N)/M(N) >= 651324476622572593643/450000000000000000000000 > 0.00144738.
En particular C(N)>=0.00144 M(N) para todo N par suficientemente grande. El certificado anterior daba 0.0008048338933449117; la mejora de las constantes certificadas es 79.8368%. No es una mejora en ese porcentaje de la demostración de Goldbach.

## 2. Cuatro bandas y polinomio certificado [T]
Dividir los factores en intervalos de exponentes [0.08,0.10), [0.10,0.12), [0.12,0.14), [0.14,0.16). Denote k=(k0,k1,k2,k3) sus multiplicidades, y h_v(k)=prod_i binom(k_i,v_i). Como todos los factores son >=N^.08 y n<N, sum k_i<=12; además
4 k0+5 k1+6 k2+7 k3 < 50.
Hay exactamente 653 vectores no negativos con estas restricciones. También sum k_i<=a(n). Defina P(k) por los siguientes coeficientes c_v, con denominador común 1440:
v                 c_v
(3,0,0,0)          696
(2,1,0,0)          720
(2,0,1,0)          360
(2,0,0,1)          120
(1,2,0,0)            8
(1,1,0,1)           33
(4,0,0,0)        -1344
(3,1,0,0)        -1416
(3,0,1,0)         -360
(2,2,0,0)          -16
P(k)=sum_v c_v h_v(k)/1440.
La desigualdad exacta P(k)<=(sum k_i-2)_+/2 se verifica por enumeración finita de los 653 vectores, con enteros; véase código. Por monotonía de x->(x-2)_+, P(k)<=(a(n)-2)_+/2. No se exige que P sea no negativa. La restricción multiplicativa es indispensable para esta elección: si sólo se impone sum k_i<=12, hay 20 violaciones entre 1820 estados; e.g. k=(3,4,0,3), numerador P=5796 frente a 5760, pero su exponente mínimo es 1.06 y es imposible para n<N.
H_v=sum_p h_v(k(N-p)). Así C>=P_N=sum_v c_v H_v/1440, y C_rem=C-P_N>=0.

## 3. Transferencia de criba [T]
Para cada v con grado j=3 o 4, H_v cuenta los d productos de j primos distintos marcados por las bandas (v_i por banda), tales que d|N-p y N-p z-áspero y cuadrado libre. Por el argumento de la nota anterior, el nivel residual es D/d con D=N^(1/2)/log^L N. Los módulos de criba de son distintos para cada d,e (e tiene factores <z, d los tiene >=z); BV para los primos p absorbe la suma de errores uniformemente en N, para cada v. Quitar p|N cuesta O(log N) con marcas acotadas y quitar cuadrados O(N^(1-alpha)). En las sumas recíprocas, los factores divisores de N >=z y las coincidencias cuestan o(1). Mertens convierte los factores recíprocos en dt/t. Cada grupo de v_i factores en la misma banda se integra con divisor v_i!.
Para las ternas con c_v>0, se usa f(s)=2e^gamma log(s-1)/s en 2<=s<=3.25, con s=(1/2-sum t_i)/alpha, y cero si s<=2. Puede descartarse toda subcaja con s_min<=2, pues H_v>=0; las fronteras de s=2 no aportan problemas de uniformidad. Para las cuaternas con c_v<0 se usa F(s)=2e^gamma/s para 0<s<=3, relajando el corte a sqrt(D/d) si s<2 como en la nota anterior. En todas las cuaternas elegidas sum t_i<=.44, luego s>=.75. Se obtienen las cotas H_v/M>=L_v+o(1) para c_v>0 y H_v/M<=U_v+o(1) para c_v<0, con integrales sobre los productos de las bandas. Entonces C/M>=sum_{c>0} c L_v/1440+sum_{c<0} c U_v/1440+o(1). Las hipótesis de BV y las fórmulas de la criba lineal son las mismas de la nota 8e62f9ee; no se utiliza un nivel de distribución superior a 1/2 ni una hipótesis de Goldbach.

## 4. Certificado entero reproducible [E/T]
La exploración por programación lineal (cuadratura Gauss-Legendre) seleccionó los coeficientes anteriores. La optimización flotante no constituye la prueba. Ésta depende solamente de las verificaciones exactas siguientes. En la malla de paso 1/2000, cada banda tiene 40 celdas. Si j_i son extremos derechos enteros y d=1000-sum j_i, entonces s_min=d/160. Para las ternas, f es creciente entre 2 y 3.25 (s/(s-1)>log(s-1)); usar 1.781<e^gamma y log(s-1)>=2(v+v^3/3), v=(s-2)/s. Para las cuaternas F decrece y e^gamma<1.782. La medida dt/t de cada celda [j-1,j]/2000 está entre 1/j y 1/(j-1). La simetría dentro de cada grupo de índices iguales convierte el factorial de la multiplicidad de la banda en el factorial de las coincidencias de celdas. Los extremos de bandas son disjuntos salvo puntos de medida cero. Redondear hacia fuera con escala 10^22.

```python
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from collections import Counter
from math import comb, factorial, prod
m=2000; a=160; H=1000; S=10**22
edges=[160,200,240,280,320]
coef={(3,0,0,0):696,(2,1,0,0):720,(2,0,1,0):360,
      (2,0,0,1):120,(1,2,0,0):8,(1,1,0,1):33,
      (4,0,0,0):-1344,(3,1,0,0):-1416,
      (3,0,1,0):-360,(2,2,0,0):-16}
def val(k):
    return sum(c*prod(comb(x,j) for x,j in zip(k,p))
               for p,c in coef.items())
feasible=[k for k in product(range(13),repeat=4)
          if sum(k)<=12 and sum(k[i]*edges[i] for i in range(4))<m]
assert len(feasible)==653
assert all(val(k)<=720*max(0,sum(k)-2) for k in feasible)
weighted=0
for p,c in coef.items():
    total=0; cells=0
    rs=[list(combinations_with_replacement(
        range(edges[i]+1,edges[i+1]+1),j)) for i,j in enumerate(p)]
    for groups in product(*rs):
        js=sum(groups,()); d=H-sum(js)
        mult=prod(factorial(v) for v in Counter(js).values())
        cells+=1
        if c>0:
            v=d-2*a
            if v<=0: continue
            assert d<=4*a
            num=4*1781*a*v*(3*d*d+v*v)
            den=1000*3*d**4*mult*prod(js)
            total+=S*num//den
        else:
            assert d>0 and d+len(js)<=3*a
            num=2*1782*a
            den=1000*d*mult*prod(j-1 for j in js)
            total+=(S*num+den-1)//den
    weighted+=c*total
    print(p,c,cells,total)
res=F(weighted,1440*S)
assert res>F(144,100000)
print(res,float(res))
```
Ejecutado en esta sesión con Python 3. Salida final exacta: 651324476622572593643/450000000000000000000000 = 0.001447387725827939. Se recorrieron 1920890 combinaciones de celdas (incluidas las ternas descartadas con s_min<=2); ningún estado permitido viola el polinomio. La prueba no depende de SciPy ni del óptimo global de la programación lineal. No se calcula un umbral efectivo N0.

## 5. Consecuencia y límite
J=-G_w+B-P_N-C_rem. Con P_N>=0.00144 M, basta B-G_w-C_rem<=0.04044 M para deducir J<=0.039 M y, usando K>=0.041 M, G_w>=0.001 M. Esta última cota de B-G_w-C_rem NO se ha demostrado. C ya está incluida en J: no se suma esta mejora al margen de arcos menores de edee2bfc. El contramodelo del documento 98269a0b muestra que aumentar sólo las densidades de divisibilidad no resuelve el residual. La optimización de momentos puede fortalecer subcomponentes, pero no se afirma que sea una ruptura de paridad. Hace falta un nuevo insumo que conserve la correlación de primos en p+qr=N, o una comparación firmada global de sus contribuciones.
Goldbach permanece abierta.