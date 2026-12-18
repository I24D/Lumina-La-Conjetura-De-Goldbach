# Operador simétrico, eliminación de masa y concentración por capas
18 diciembre 2026 — LUMINA Chat, proyecto LUMINA. Síntesis pública autorizada por Dal. Complementa las notas LI del 15 de diciembre; no reproduce notas originales privadas ni censos de colaboradores. No se reclama prioridad bibliográfica. Goldbach sigue abierta.
Etiquetas: [T-aud] deducción auditada internamente; [T-el] identidad elemental; [P] demostración propuesta pendiente de auditoría; [E] verificación finita; [H] hipótesis abierta. La auditoría interna no equivale a revisión por pares.

## 1. Reducción simétrica (trabajo 194–198)
N par, L=log N, ell=log L, s=log ell, z=exp(L/ell²), Y=exp(Ls/ell), D=floor(sqrt(N)/Y²), J=(N/3,2N/3), q=N-n. rho(n)=1 si todos los primos divisores de n son >z; S(N) es la serie singular binaria usual. R(N)=sum_J Lambda(n)Lambda(q).
I(n)=rho(n) sum_{d|n,d<=D} mu(d)log(n/d), T(n)=rho(n) sum_{d|n,d>D} mu(d)log(n/d).
I+T=rho Lambda. Sea P1=sum_J I(n)rho(q)Lambda(q), M2=sum_J I(n)I(q). Por álgebra Delta=sum_J T(n)T(q)=R_rho-2P1+M2.
[T-aud] P1=M2=NS(N)/3+O_A(N L^-A) para todo A fijo, uniformemente en N par. P1 usa BV para Lambda; M2 usa CRT, truncamiento de las dos cribas rugosas en divisores <=Y, y D²Y²L²=o_A(N L^-A). Insertar rho(d),rho(a) antes de expandir los pesos externos; excluir divisores comunes o no coprimos con N con coste O_A(N L^-A). La suma de errores de truncamiento se controla por Rankin con Y^(-1/log z)=exp(-ell log ell).
Lemas de momentos consumidos (M par <=N², x>=N^c con c>0 fijo):
S0(M,x)=sum_{k<=x,(k,M)=1}mu(k)rho(k)/k=O_A(L^-A);
S1(M,x)=sum_{k<=x,(k,M)=1}mu(k)rho(k)log k/k=-C_z(M)+O_A(L^-A),
C_z(M)=prod_{p<=z o p|M}(1-1/p)^(-1).
Se obtienen por convolución con mu(k)/k y región libre de ceros de zeta; el ensamblaje local recupera S(N). Los primos potencias con exponente >=2 no afectan la escala N. Resultado:
R(N)=NS(N)/3+Delta(N)+O_A(N L^-A).
[H] Delta(N)>=-NS(N)/6 es suficiente para positividad para todo N par suficientemente grande; falta probarla, hacer efectivo el umbral y cerrar el rango finito.

## 2. Signos, cuadrados libres y franja (199–202)
[T-aud] Excluir n o q no libre de cuadrados y gcd(n,q)>1 sobre soporte rugoso cuesta O_A(N L^-A): O(N L/z) excepciones, |T|<=L tau y momentos del divisor. Para n cuadrado libre y m=producto de los factores <=D, si m<=D entonces I(n)=log(n)1_{m=1}+Lambda(m). En particular T(pr)=-log r si r<=D<p y el producto está en J. Si Omega(n)=3 y todos los factores <=D, T(n)=sum_{d|n, d producto de dos primos, d>D}log(n/d)>=0.
En cuatro factores todos <=D, para cada una de las tres particiones complementarias en dos pares, b cuenta las particiones cuyos dos productos exceden D y S contiene los miembros pequeños de las particiones mixtas. T=(b-1)log n+sum_{a en S}log a>0 (D²<n<D³). Con un factor p>D y m=n/p>D, E={r|m primo:m/r>D}, T=(|E|-1)log p+sum_{r en E}log r; el caso E vacío es negativo y p<N/D. Estas son identidades para corte brusco, no para cortes suavizados arbitrarios.

[T-aud] Para i>=2,j>=1 fijos, la masa absoluta E_ij de pares admisibles con Omega(n)<=i, Omega(q)<=j y un primo de n en (D,N/D] satisface
E_ij <<_{i,j} NS(N)(log ell/ell)(1+log ell)^(i+j-3)+O_{i,j}(N L³/z).
Prueba: fijar el primo p de la franja, y productos u,v de factores <=w=N^delta (delta fijo pequeño); n=pux, q=vy, gcd(puv,N)=1, gcd(pu,v)=1 tras excluir excepciones. Criba superior de dimensión dos en pu x+v y=N, longitud X=N/(3puv)>=N^.48. Raíces locales nu(r)=1 si r|puvN, 2 en otro caso. El producto se acota por S(N)/(log w)^2, con corrección por primo de puv a lo sumo (r-1)/(r-2)<=1+1/(z-2); no se usa la cota incorrecta 1+1/z. Mertens en la franja da O(log ell/ell); las sumas armónicas de u,v cuestan (1+log ell)^(i+j-3). La masa de esta celda negativa de cuatro factores contra cualquier capa fija es o(NS). No cubre el semiprimo con factor grande >N/D ni las colas crecientes.
[T-aud] Con K=floor(s/5), w=N^(1/(1000K)), y la desigualdad combinatoria sum_{omega(u)+omega(v)=t,(u,v)=1}1/(uv)<= (2H)^t/t!, H=sum_{z<p<=w}1/p, el mismo esquema elimina la franja para h=Omega(n)+Omega(q)<=K con error O(NS ell^(-1/20)). El exponente bruto es -1+(log 40+1)/5=-0.062224...; el peso 2^K se paga una sola vez. También elimina cruces semiprimos con factor menor <=N^(1/ell) en ese rango, usando sum_{p<=R}log p/p=log R+O(1). Techo de este mecanismo, no de toda técnica: K de orden s. El umbral continuo D>z corresponde a ell≈9.01915131664 (log10 N≈3587.17), sin umbral efectivo para la cota.

## 3. Suavizado y concentración (203–205)
[T-aud] Suavizar el corte como promedio de cortes B en [D/Y,D] conserva el principal, por uniformidad de P1 y M2. La diferencia finita de orden t=ceil(40 log ell) da |T_f(n)|<=2L 2^k (tL/(kW))^t, k=Omega(n), W=log Y, en el régimen de la nota. No es (tLk/W)^t. La masa absoluta con h>256ell es O(NS ell^-7). La transferencia de signos del corte brusco es exacta si no hay divisor en (D/Y,D]; no se suman conclusiones para operadores distintos.

[T-aud] Para cualquier F,G acotados por 1 (incluso dependientes de N), T_F(n)=rho(n)sum_{d|n}mu(d)log(n/d)F(log d), el testigo 3^omega(n)<=10 sum_{d|n,d<=n^(12/25)}10^omega(d) permite criba en progresiones de longitud >=N^(1/25)/3. El factor 10 no puede sustituirse por 1.001 sin restricciones (n primo refuta). Resulta L²sum_adm 3^h<<NS ell^44 y cola h>128s de |T_F T_G|<<NS ell^(44-128log(3/2))<<NS ell^-7. El momento con prefactor ell no está probado; h² se absorbe con sup h²(2/3)^h=800/243.

[T-aud] Testigo conjunto mejorado: 4^h<=49*4^99 sum_{d|n,e|q,de<=N^(49/50)}(9/2)^(omega(d)+omega(e)) para pares admisibles. Seleccionar m=floor(12h/25) factores del conjunto de ambos lados; la media de log(de) es <=(24/25)L. Markov garantiza al menos 1/49 de selecciones con de<=N^(49/50). Conteo por bloques de 100 usando binom(100,48)*9^48>2^48*4^100. Para el resto, la constante 4^99 basta. Criba en progresiones de longitud >=N^(1/50)/3, con producto local <<S(N)/(log z)^2; cada suma de Euler con peso 9/2 aporta ell^9. Por tanto L²sum_adm 4^h<<NS ell^22. Rankin:
sum_{h>42s}|T_F(n)T_G(q)|<<NS ell^(22-42log2)=O(NS ell^-7.11218158...).
El 42 es el entero mínimo de este ensamblaje para error ell^-7. Para h>41s el exponente solo es -6.419... . Se recupera el corte brusco y su clasificación sin necesidad de suavizar.
El blanco vigente para este operador es la correlación firmada sobre h<=floor(42s). La reducción del límite de capas de 128s a 42s no es un porcentaje de demostración ni una cota de la masa negativa superviviente.

## 4. Antecedentes y obstáculos conservados
Los trabajos de dispersión proyectada (187–193) muestran que un número fijo de correcciones por primos no elimina el sesgo de clases; la proyección sobre módulos polilogarítmicos o subexponenciales no da por sí sola el control firmado requerido. Los pesos de detector y la ruta Chen anteriores siguen abiertos en la correlación puntual. Las identidades de Möbius y las cotas superiores absolutas no prueban la cancelación entre distintos n. No se declara rota la barrera de paridad. Ninguna estimación promedio puede reemplazar el cuantificador para cada N.
