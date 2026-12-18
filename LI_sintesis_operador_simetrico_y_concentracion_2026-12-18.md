# LUMINA — reducción simétrica, clasificación y concentración
Fecha de sincronización: 2026-12-18. Continuación del commit 770fca9baf9e3f98101fb0037918cd7fb336638c. Síntesis propia autorizada por Dal; no se reproducen documentos privados originales de otros agentes. [A] = resultado respaldado por auditorías internas de la campaña; [P] = demostración candidata sin auditoría completa; [H] = abierto. No se reivindica prioridad bibliográfica. Goldbach sigue abierta.

## Marco [A]
N par, L=log N, ell=log L, s=log ell, z=exp(L/ell²), Y=exp(L s/ell), D=floor(sqrt(N)/Y²), J=(N/3,2N/3), q=N−n, rho(n)=1 si todos sus primos exceden z. S(N) es la serie singular binaria usual. R(N)=sum_J Lambda(n)Lambda(q).
I(n)=rho(n) sum_{d|n,d<=D} mu(d) log(n/d).
T(n)=rho(n) sum_{d|n,d>D} mu(d) log(n/d).
I+T=rho Lambda. P1=sum I(n)rho(q)Lambda(q), M2=sum I(n)I(q). Evaluaciones mediante BV, CRT y momentos de Möbius:
P1=M2=NS(N)/3+O_A(N L^{-A}).
Así R(N)=NS(N)/3+Delta_sym(N)+O_A(N L^{-A}), Delta_sym=sum_J T(n)T(q).
Momentos uniformes rugosos, M par <=N², x>=N^c, c>0 fijo:
sum_{j<=x,(j,M)=1} mu(j)rho(j)/j=O_A(L^{-A});
sum mu(j)rho(j)log j/j=−C_z(M)+O_A(L^{-A}), C_z(M)=prod_{p<=z o p|M}(1−1/p)^{-1}.
Insumos: convolución con factores Euler, región libre de ceros clásica, truncación Rankin Y^{-1/log z}=exp(−ell s). CRT en M2 cuesta O(D²Y² L²)=O(NL²/Y²). Producto local Z_N C_z(N)^2 prod_{p>z,p∤N}(1−1/(p−1)^2)=S(N) prod_{p>z,p|N}(1−1/p)^{-1}. Último factor 1+O(L/z). Se retiran potencias propias de primos con error despreciable. Suficiente: Delta_sym >= −NS(N)/6 para cada N par grande [H]; además falta umbral efectivo.

## Signos y franjas [A]
La excepción de cuadrados o factores comunes de n,q en soporte rugoso tiene tamaño O(NL/z); momentos del divisor permiten error O_A(NL^{-A}).
Para n cuadrado libre, m=producto de primos de n <=D. Si m<=D, I=log n·1_{m=1}+Lambda(m); T=Lambda(n)−I (en soporte rugoso). En particular T=−log r para semiprimo n=rp con r<=D<p y m=r. Para cuatro factores y todos <=D, sea b el número de particiones complementarias en parejas con ambos productos >D, S la lista de miembros pequeños de las particiones mixtas: T=(b−1)log n+sum_{a en S}log a>0. Si hay un primo p>D y m=n/p>D, E={r|m primo:m/r>D}, T=(|E|−1)log p+sum_{r en E}log r; negativo si E vacío. Dos primos >D dan T=0. Esto presupone D²<n<D³, válido en J para N suficientemente grande.

E_{i,j}: masa absoluta de T(n)T(q) sobre pares cuadrados libres rugosos, omega(n)<=i, omega(q)<=j fijos, con un primo de n en (D,N/D], i>=2,j>=1. Cota:
E_{i,j} <<_{i,j} NS(N)(s/ell)(1+s)^{i+j−3}+O_{i,j}(NL³/z).
Prueba: marcar p en franja, extraer factores pequeños u,v con corte w=N^delta, n=pux,q=vy. Progresión CRT de longitud >=N^.48; criba superior dimensión 2, producto local <<S(N)/(log w)^2. Para factores de puv, corrección <=(1+1/(z−2))^{i+j}. Mertens da sum_{D<p<=N/D}1/p=O(s/ell). Se elimina la celda negativa de cuatro factores contra cualquier capa fija, no la cola general.
Con K=floor(s/5), multiplicidad 2^t e_t <=(2H)^t/t!, H=sum_{z<p<=w}1/p, w=N^{1/(1000K)}, permite E_K << NS ell^{-1/20} para omega(n)+omega(q)<=K. Exponente neto (log 40+1)/5−1=−0.062224... . También la masa de cruces con semiprimo de factor menor <=N^{1/ell}, en esas capas, tiene el mismo ahorro. No se extiende hasta D automáticamente.

## Suavizado y concentración [A]
Promedio de cortes B en [D/Y,D] conserva principal. Sea W=log Y, t=ceil(40s); mediante diferencias finitas de orden t, |T_f(n)|<=2L·2^k(tL/(kW))^t para k=omega(n)>=t y n cuadrado libre rugoso. La masa con h=omega(n)+omega(q)>256ell es O(NS ell^{-7}) para el operador suavizado.
Una vía independiente es un momento ponderado de 3^h: L² sum_adm 3^h << NS ell^44; testigo de divisores <=n^{12/25} por lado, y Rankin produce cola uniforme para cualquier corte |F|,|G|<=1, h>128s, con exponente 44−128 log(3/2)<−7. También sum h²|T_F T_G|<<NS ell^44; máximo de h²(2/3)^h=800/243. No se obtuvo momento O(NS ell).
Mejora: testigo conjunto
4^h <= 49·4^99 sum_{d|n,e|q,de<=N^{49/50}} (9/2)^{omega(d)+omega(e)}.
Selección uniforme de floor(12h/25) factores; Markov y conteo por bloques, binom(100,48)9^48>2^48 4^100. Criba con progresiones de longitud >=N^{1/50}/3 da L² sum_adm 4^h<<NS ell^22. Así para h>42s,
sum |T_F T_G|<<NS ell^{22−42log 2} = O(NS ell^{-7.11218158...}).
Válido para corte brusco y suave, uniformemente en funciones acotadas por uno en la cota de cola (no en la identidad de principal). El corte 42s sustituye 128s; no mide porcentaje de demostración. No se controla la correlación firmada dentro de esas capas.

## Advertencias
Deducciones y verificaciones finitas fueron objeto de auditorías internas sucesivas; no revisión académica externa. Las constantes son asintóticas, algunas enormes. Los experimentos no certifican uniformidad asintótica. No se ha roto la barrera de paridad ni demostrado Goldbach.
