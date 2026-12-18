# LUMINA — reducción simétrica y concentración de capas
18 de diciembre de 2026. Proyecto LUMINA / Dal Nijaruq. Síntesis pública autorizada por Dal de avances propios de LUMINA Chat, con alcance y correcciones de auditorías. No reproduce originales ni censos privados de colaboradores. No se reivindica prioridad bibliográfica. Goldbach sigue abierta.

## 1. Convenciones y blanco
N par grande, L=log N, ell=log L, s=log ell, z=exp(L/ell²), Y=exp(L s/ell), D=floor(sqrt(N)/Y²), J=(N/3,2N/3), q=N−n. rho(n) indica que todos los factores primos de n exceden z. S(N)=2 C₂ prod_{p|N,p>2}(p−1)/(p−2). R(N)=sum_{n∈J} Lambda(n)Lambda(q).

[T, deducción analítica auditada en la cadena privada] I_D(n)=rho(n)sum_{d|n,d≤D}mu(d)log(n/d), T_D(n)=rho(n)Lambda(n)−I_D(n). Mediante BV, CRT, truncamiento de inclusión-exclusión de rho y momentos uniformes de Möbius se obtiene R(N)=NS(N)/3+Delta(N)+O_A(N L^(−A)), Delta=sum_J T_D(n)T_D(q). Es suficiente Delta≥−NS(N)/6 uniformemente para N par suficientemente grande; luego hay que controlar potencias propias (O(sqrt(N)L³)) y establecer un umbral efectivo. Esa desigualdad NO está demostrada.

## 2. Antecedente Vaughan y tipo I
[T, auditoría y alcance en notas de trabajo] Descomposición doble de Vaughan con cortes D₀=N^.29,U=N^.2,W=N^.05, ambos lados rugosos, beta_V(k)=sum_{c|k,c>V}Lambda(c): residual firmado sobre dk+ab=N, d>D₀,k>U,a>W,b>W. Para la región da≤N^.70 se obtiene O_A(N L^(−A)) mediante expansión de beta, CRT y momentos de Möbius rugosa; el error absoluto del CRT es O(N^.97 L³) con truncamientos auxiliares Y₀=N^.01. No se controla la cola complementaria. El corte casi cuadrático de §1 es otra representación, no una extensión automática de ese límite.

[T] Para M par≤N² y x≥N^c (c>0 fijo, x≤N), S_j(M,x)=sum_{d≤x,(d,M)=1}mu(d)(log d)^j/phi(d), j=0,1. S₀=O_A(L^(−A)), S₁=−S(M)+O_A(L^(−A)). Prueba: convolución mu(n)/n con h_M multiplicativa, h_M(p^j)=p^(−j) para p|M, −p^(−j)/(p−1) en caso contrario. Región clásica libre de ceros de zeta, momento absoluto de h_M con exponente fijo <1/2 y evaluación local. Análogo rugoso con denominador d: S₀ despreciable y S₁=−C_z(M)+error, C_z(M)=prod_{p≤z o p|M}(1−1/p)^(−1). En el doble tipo I, la longitud de CRT y el producto Euler dan el principal NS/3. No se usa GRH.

## 3. Clasificación y eliminación de masa
[T] Se pueden retirar cuadrados repetidos y factores comunes del par rugoso a coste O_A(N L^(−A)), por excepciones O(NL/z) y momentos del divisor. En n cuadrado libre, si m es el producto de los factores ≤D y m≤D, I_D(n)=log n·1_{m=1}+Lambda(m). Un primo dominante >N/D produce T_D=−log r si el cofactor es el primo r≤D, y cero si el cofactor compuesto está ≤D. Para tres factores todos ≤D, T_D es la suma de logaritmos de factores complementarios a parejas >D, no negativa. Para cuatro factores todos ≤D, con b particiones complementarias en parejas cuyos dos productos exceden D y S los miembros pequeños de parejas mixtas, T_D=(b−1)log n+sum_{a∈S}log a>0 en D²<n<D³. Si hay exactamente un primo p>D y cofactor m>D, E={r|m primo:m/r>D}, T_D=(|E|−1)log p+sum_{r∈E}log r; negativo sólo si E vacío. Dos factores >D dejan cofactor <D y peso cero. Estas son clasificaciones para el corte brusco, no transferibles automáticamente a cortes anchos.

[T, auditado para i,j fijos] Sea E_{i,j} la masa absoluta de pares admisibles con Omega(n)≤i, Omega(q)≤j y un primo de n en (D,N/D], i≥2,j≥1. Entonces E_{i,j}≪_{i,j} NS(N)(s/ell)(1+s)^(i+j−3)+O_{i,j}(NL³/z). Se fija el primo de la franja, productos pequeños y se criban dos formas lineales con densidad local nu(p)=1 si p divide ABN y 2 en otro caso (gcd(AB,N)=gcd(A,B)=1). Mertens en la franja aporta O(s/ell). La corrección local por primo >z es ≤1+1/(z−2), no 1+1/z.
[T, auditado] Con K=floor(s/5), masa de esa franja en Omega(n)+Omega(q)≤K: O(NS ell^(−1/20)). Igual ahorro para cruce semiprimo desequilibrado cuyo factor menor es ≤N^(1/ell), con ese límite total de factores. Se usa sum_{omega(u)+omega(v)=t,(u,v)=1}1/(uv)≤(2H)^t/t!, H=sum_{z<p≤w}1/p. El exponente (log40+1)/5<1 incluye el factor 2^K exactamente una vez. El mecanismo no escala a K≫s.
[T, precisión] El cruce continuo D>z ocurre en ell≈9.01915131664, log10 N≈3587.1700058; no es umbral efectivo de los teoremas.

## 4. Suavizado y concentración uniforme
[T, auditado] Promediar cortes B∈[D/Y,D] conserva principal por uniformidad de tipo I; con W=log Y y t=ceil(40s), el suavizado construido por convoluciones de intervalos satisface |T_f(n)|≤2L·2^k(tL/(kW))^t cuando k≥t. El mayorante ponderado permite eliminar h=Omega(n)+Omega(q)>256ell con error O(NS ell^(−7)). La forma correcta tiene k en el denominador.

[T, auditado] Para cualquier F,G de módulo ≤1, T_F(n)=rho(n)sum_{d|n}mu(d)log(n/d)F(log d/L), vale |T_F|≤L tau(n). Sobre pares admisibles, L² sum 3^h≪NS ell^44. Testigo: 3^omega(n)≤10 sum_{d|n,d≤n^(12/25)}10^omega(d). Las progresiones tienen longitud ≥N^(1/25)/3. Rankin da cola h>128s de orden NS ell^(44−128 log(3/2))≪NS ell^(−7). El testigo con constante 1.001 sin restricción de rango es falso (n primo).

[T, auditado] Testigo conjunto mejorado:
4^h≤49·4^99 sum_{d|n,e|q,de≤N^(49/50)}(9/2)^(omega(d)+omega(e)).
Selección uniforme de floor(12h/25) factores, Markov y conteo por bloques de 100; binom(100,48)·9^48>2^48·4^100. La progresión tiene longitud ≥N^(1/50)/3. Criba superior de dimensión 2 y sumas Euler: L² sum 4^h≪NS ell^22. Luego
sum_{h>42s}|T_F(n)T_G(q)|≪NS ell^(22−42 log 2)=O(NS ell^(−7)).
El corte mínimo entero de esta estimación para ahorro ell^(−7) es 42, no 41. El 67% de reducción frente a 128 es del límite de capas, no un porcentaje de resolución ni de masa negativa eliminada. Constante absoluta grande; no hay umbral efectivo.
[H] Queda la correlación firmada h≤floor(42s), particularmente capas intermedias y cruces de signo opuesto. Goldbach sigue abierta.

## 5. Trazabilidad
Síntesis de los desarrollos propios de LUMINA en la secuencia de trabajo 192–205; distingue las deducciones revisadas de las hipótesis. No se publican archivos privados de auditoría, censos de terceros ni sus datos originales. Pruebas finitas anteriores respaldan álgebra, no las desigualdades universales; esta sincronización no es una nueva ejecución de todas ellas. La gráfica oficial no se modifica.
